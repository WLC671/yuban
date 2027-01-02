#!/usr/bin/env python3
"""百语匣 —— 把成品发布为 GitHub 发行版（Releases）。

用法（在仓库根目录）：

    python tools/publish_github.py --dry-run     # 只检查产物与说明，不调用接口
    python tools/publish_github.py               # 发布 ORDER 里的版本（建 tag + 发行版 + 传附件）
    python tools/publish_github.py --tag v3.5    # 只发布 v3.5（3 个附件：安装包 / 管理员破解版安装包 / APK）
    python tools/publish_github.py --update-notes   # 发行版已存在时用 CHANGELOG 覆盖说明
    python tools/publish_github.py --replace        # 同名附件大小不符时删掉重传
    python tools/publish_github.py --prune          # 删掉不在清单里的旧附件（例如改名前的旧附件名）

令牌（只需其一，按顺序找）：
  1. 环境变量 GITHUB_TOKEN
  2. 本机文件 ~/.github_token（一行，不要引号 / 空格 / 前缀）
用细粒度令牌（fine-grained PAT）时：仓库选 WLC671/yuban，权限只需「Contents: Read and write」。

脚本做四件事：
  1. 按 VERSION_SPECS 找齐该版本在本机的产物（release/发行版产物/ 里的归档件）；
  2. 调 GitHub REST API 建发行版（说明取自 CHANGELOG.en.md —— GitHub 一律英文；Gitee 的中文说明在
     CHANGELOG.md，由 tools/publish_gitee.py 读取；tag 指向 main 的当前提交）；
  3. 上传附件到 uploads.github.com（同名已存在则跳过），打印每个附件的 SHA-256；
  4. 回读发行版逐个比对附件的 size 与 digest（sha256），不一致时以非零码退出。

约定：二进制只放在 Release 附件里，不进 Git 历史；单个附件上限 2 GB。
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
UPLOADS = "https://uploads.github.com"
OWNER = "WLC671"
REPO = "yubox"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 每个版本要上传的附件：(本机路径, 平台说明)。路径相对仓库根目录。
VERSION_SPECS = {
    "v3.5": [
        ("release/发行版产物/百语匣-3.5-安装包.exe", "Yubox-3.5-Setup.exe", "Windows 10/11 x64 — NSIS installer, per-user"),
        ("release/发行版产物/百语匣-管理员版-3.5-安装包.exe", "Yubox-Admin-3.5-Setup.exe", "Windows 10/11 x64 — admin (unlocked) NSIS installer"),
        ("release/发行版产物/百语匣-3.5.apk", "Yubox-3.5.apk", "Android 7.0+ — versionCode 19 / versionName 3.5"),
    ],
    "v3.4": [
        ("release/发行版产物/百语匣-3.4-安装包.exe", "Yubox-3.4-Setup.exe", "Windows 10/11 x64 — NSIS installer, per-user"),
        ("release/发行版产物/百语匣-管理员版-3.4-安装包.exe", "Yubox-Admin-3.4-Setup.exe", "Windows 10/11 x64 — admin (unlocked) NSIS installer"),
        ("release/发行版产物/百语匣-从零到会.exe", "Yubox-3.4-Portable.exe", "Windows 10/11 x64 — portable single file"),
        ("release/发行版产物/百语匣-管理员破解版.exe", "Yubox-Admin-3.4-Portable.exe", "Windows 10/11 x64 — admin (unlocked) portable single file"),
        ("release/发行版产物/百语匣-3.4.apk", "Yubox-3.4.apk", "Android 7.0+ — versionCode 18 / versionName 3.4"),
    ],
}
ORDER = ["v3.4", "v3.5"]
# GitHub 发行版标题用英文品牌名 Yubox（与附件名一致；旧名「语伴 / Yuban」只在历史归档里出现；日文名 ビャクゴヾウ）
BRAND = {"v3.4": "Yubox", "v3.5": "Yubox"}


def die(msg):
    print("✗ " + msg, file=sys.stderr)
    sys.exit(1)


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def human(n):
    return "%.1f MB" % (n / 1048576.0)


def changelog_notes(tag):
    """GitHub 发行版说明一律英文：从 CHANGELOG.en.md 取 `## vX.Y` 到下一个 `## ` 之间的正文。
    （中文说明在 CHANGELOG.md，只给 Gitee 用；不要回退去读它。）"""
    path = os.path.join(ROOT, "CHANGELOG.en.md")
    if not os.path.exists(path):
        return ""
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^##\s+%s[^\n]*\n(.*?)(?=^##\s|\Z)" % re.escape(tag), text, re.S | re.M)
    if not m:
        return ""
    body = m.group(1).strip()
    # 末尾若只剩附件表（### Assets），去掉它，由 attach_table() 重新生成，避免重复
    k = body.find("\n### Assets")
    if k != -1:
        body = body[:k].rstrip()
    return body


def attach_table(assets):
    """发行版说明末尾的附件表（英文）：GitHub 附件名只接受 ASCII，附件名用英文名（Yubox-*），原中文文件名放表格里对照。"""
    rows = [
        "",
        "---",
        "### Assets",
        "",
        "GitHub asset names accept ASCII only, so they use the English product name `Yubox` (Chinese 百语匣 · Japanese ビャクゴヾウ); the original file names are listed for reference.",
        "",
        "| GitHub asset | Original file | Platform |",
        "| --- | --- | --- |",
    ]
    for path, name, plat in assets:
        rows.append("| `%s` | %s | %s |" % (name, os.path.basename(path), plat))
    return "\n".join(rows)


def token_from_env():
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    if tok:
        return tok
    path = os.path.join(os.path.expanduser("~"), ".github_token")
    if os.path.exists(path):
        lines = [ln.strip() for ln in open(path, encoding="utf-8").read().splitlines() if ln.strip()]
        return lines[0] if lines else ""
    return ""


def api(method, path, token, payload=None, timeout=60, retries=3):
    """调用 api.github.com，返回 (status, data)。网络类错误按指数退避重试。"""
    url = path if path.startswith("http") else API + path
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": "Bearer " + token,
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "yuban-publish-github",
    }
    body = None
    if payload is not None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=utf-8"
    last = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read()
                return r.status, (json.loads(raw) if raw else {})
        except urllib.error.HTTPError as e:
            raw = e.read()
            try:
                data = json.loads(raw)
            except Exception:
                data = {"message": raw[:400].decode("utf-8", "replace")}
            if e.code >= 500 and attempt + 1 < retries:
                last = (e.code, data)
                time.sleep(2 + attempt * 2)
                continue
            return e.code, data
        except Exception as e:
            last = (0, {"message": str(e)})
            if attempt + 1 < retries:
                time.sleep(2 + attempt * 2)
                continue
            break
    return last or (0, {"message": "unknown"})


def upload_asset(token, upload_url, path, asset_name, label="", retries=3):
    """把单个文件 POST 到发行版的 upload_url，返回附件对象。
    asset_name 必须是 ASCII（GitHub 会剥掉中文等非 ASCII 字符，中文名放 label）。"""
    size = os.path.getsize(path)
    url = upload_url.split("{")[0] + "?name=" + urllib.parse.quote(asset_name)
    if label:
        url += "&label=" + urllib.parse.quote(label)
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": "Bearer " + token,
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "yuban-publish-github",
        "Content-Type": "application/octet-stream",
        "Content-Length": str(size),
    }
    last = None
    for attempt in range(retries):
        with open(path, "rb") as f:
            req = urllib.request.Request(url, data=f, method="POST", headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=1800) as r:
                    return json.loads(r.read() or b"{}")
            except urllib.error.HTTPError as e:
                raw = e.read()
                last = "HTTP %s %s" % (e.code, raw[:300].decode("utf-8", "replace"))
                if e.code >= 500 and attempt + 1 < retries:
                    time.sleep(3 + attempt * 3)
                    continue
                break
            except Exception as e:
                last = str(e)
                if attempt + 1 < retries:
                    time.sleep(3 + attempt * 3)
                    continue
                break
    die("上传 %s 失败：%s" % (asset_name, last))


def verify(release, assets):
    """回读发行版：逐个附件比对 size 与 digest(sha256)。全部一致返回 True。"""
    ok = True
    have = {a["name"]: a for a in release.get("assets", [])}
    for path, name, _ in assets:
        local_size = os.path.getsize(path)
        local_sha = sha256_file(path)
        a = have.get(name)
        if not a:
            print("  ✗ 缺少附件 %s" % name)
            ok = False
            continue
        got_size = a.get("size")
        got_digest = (a.get("digest") or "")
        if got_digest.startswith("sha256:"):
            got_digest = got_digest[len("sha256:"):]
        size_ok = got_size == local_size
        digest_ok = (got_digest == local_sha) if got_digest else None
        state = "OK" if size_ok and digest_ok is not False else "BAD"
        if state != "OK":
            ok = False
        print("  %s %-42s %10s 本地 %s  digest=%s" % (
            "✓" if state == "OK" else "✗", name, human(got_size), human(local_size),
            "一致" if digest_ok else ("不一致" if digest_ok is False else "接口未返回")))
    return ok


def publish(tag, token, dry_run=False, update_notes=False, replace=False, prune=False):
    root_rel = VERSION_SPECS[tag]
    assets = [(os.path.join(ROOT, p), name, plat) for p, name, plat in root_rel]
    notes = changelog_notes(tag)
    if notes:
        notes = notes.rstrip() + "\n" + attach_table(assets)
    brand = BRAND.get(tag, "百语匣")

    if not notes:
        die("CHANGELOG.en.md 里没有 %s 的英文说明（GitHub 发行版说明用英文，Gitee 才用 CHANGELOG.md）" % tag)
    if len(notes) > 125000:
        die("%s 的说明超过 GitHub 的 125000 字符上限" % tag)

    missing = [p for p, _, _ in assets if not os.path.exists(p)]
    if dry_run:
        print("· %s：%d 个附件，说明 %d 字" % (tag, len(assets), len(notes)))
        for p, name, plat in assets:
            if not os.path.exists(p):
                print("    %-36s %-44s %-34s 缺失 %s" % (name, os.path.basename(p), plat, p))
            else:
                print("    %-36s %-44s %-34s %s  sha256 %s…" % (
                    name, os.path.basename(p), plat, human(os.path.getsize(p)), sha256_file(p)[:16]))
        return 0
    if missing:
        die("%s 缺少产物：%s" % (tag, ", ".join(os.path.relpath(p, ROOT) for p in missing)))

    code, rel = api("GET", "/repos/%s/%s/releases/tags/%s" % (OWNER, REPO, tag), token)
    if code == 200 and isinstance(rel, dict) and rel.get("id"):
        print("· 发行版 %s 已存在（id %s）" % (tag, rel["id"]))
        if update_notes:
            code, upd = api("PATCH", "/repos/%s/%s/releases/%s" % (OWNER, REPO, rel["id"]), token, {
                "name": "%s %s" % (brand, tag.lstrip("v")),
                "body": notes,
                "prerelease": False,
                "make_latest": "true",
            })
            if code == 200:
                rel = upd
                print("  ✓ 已用 CHANGELOG 覆盖说明")
            else:
                print("  ! 更新说明失败：%s %s" % (code, (upd or {}).get("message")))
    elif code == 404:
        code, rel = api("POST", "/repos/%s/%s/releases" % (OWNER, REPO), token, {
            "tag_name": tag,
            "target_commitish": "main",
            "name": "%s %s" % (brand, tag.lstrip("v")),
            "body": notes,
            "draft": False,
            "prerelease": False,
            "make_latest": "true",
        })
        if code not in (200, 201):
            die("建发行版 %s 失败：%s %s" % (tag, code, (rel or {}).get("message")))
        print("✓ 已创建发行版 %s（tag %s，id %s）" % (tag, rel.get("tag_name", tag), rel.get("id")))
    else:
        die("查询发行版 %s 失败：%s %s" % (tag, code, (rel or {}).get("message")))

    release_id = rel.get("id")
    upload_url = rel.get("upload_url")
    if not release_id or not upload_url:
        die("发行版 %s 没有拿到 id/upload_url，无法上传附件" % tag)

    have = {a["name"]: a for a in rel.get("assets", [])}
    expect = {name for _, name, _ in assets}
    for a in list(rel.get("assets", [])):
        if a.get("name") not in expect:
            if prune:
                code, _ = api("DELETE", "/repos/%s/%s/releases/assets/%s" % (OWNER, REPO, a["id"]), token)
                if code not in (200, 204):
                    die("删除旧附件 %s 失败：%s" % (a.get("name"), code))
                print("  · 已删除不在清单里的旧附件 %r（大小 %s）" % (a.get("name"), a.get("size")))
            else:
                print("  ! 发现不在清单里的旧附件 %r（大小 %s）" % (a.get("name"), a.get("size")))
    for path, name, plat in assets:
        size = os.path.getsize(path)
        digest = sha256_file(path)
        label = plat
        cur = have.get(name)
        if cur is not None:
            if cur.get("size") == size:
                print("  · 已存在且大小一致，跳过 %s" % name)
                continue
            if not replace:
                die("附件 %s 已存在但大小不符（远端 %s / 本地 %s）；加 --replace 删除后重传" % (
                    name, cur.get("size"), size))
            code, _ = api("DELETE", "/repos/%s/%s/releases/assets/%s" % (OWNER, REPO, cur["id"]), token)
            if code not in (200, 204):
                die("删除旧附件 %s 失败：%s" % (name, code))
            print("  · 已删除大小不符的旧附件 %s，重新上传" % name)
        print("  上传 %s（%s，%s）…" % (name, human(size), plat))
        att = upload_asset(token, upload_url, path, name, label)
        print("    ✓ %s" % (att.get("browser_download_url") or att.get("url") or "uploaded"))
        print("      sha256 %s" % digest)

    code, rel2 = api("GET", "/repos/%s/%s/releases/%s" % (OWNER, REPO, release_id), token)
    if code != 200:
        die("回读发行版失败：%s" % code)
    print("· 回读校验附件 size 与 digest（sha256）：")
    ok = verify(rel2, assets)
    print("→ %s" % (rel2.get("html_url") or "https://github.com/%s/%s/releases/tag/%s" % (OWNER, REPO, tag)))
    return 0 if ok else 2


def main():
    ap = argparse.ArgumentParser(description="把百语匣成品发布为 GitHub 发行版")
    ap.add_argument("--tag", action="append", choices=ORDER, help="只发布指定版本，可多次传入（默认 %s）" % ",".join(ORDER))
    ap.add_argument("--dry-run", action="store_true", help="只检查产物与说明，不调用接口")
    ap.add_argument("--update-notes", action="store_true", help="发行版已存在时用 CHANGELOG 覆盖说明")
    ap.add_argument("--replace", action="store_true", help="同名附件大小不符时删除后重传")
    ap.add_argument("--prune", action="store_true", help="删除不在 VERSION_SPECS 清单里的旧附件")
    a = ap.parse_args()

    tags = a.tag or ORDER
    if a.dry_run:
        for t in tags:
            publish(t, None, dry_run=True)
        return

    token = token_from_env()
    if not token:
        die("未找到令牌：请设环境变量 GITHUB_TOKEN，或把令牌写进 ~/.github_token（一行）")

    rc = 0
    for t in tags:
        rc = max(rc, publish(t, token, update_notes=a.update_notes, replace=a.replace, prune=a.prune))
    sys.exit(rc)


if __name__ == "__main__":
    main()
