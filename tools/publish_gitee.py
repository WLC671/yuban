#!/usr/bin/env python3
"""语伴 —— 把各版本的成品发布为 Gitee 发行版（Releases）。

用法（在仓库根目录）：

    set GITEE_TOKEN=xxxxxxxx                 # Windows；令牌只放环境变量，不写进任何文件
    python tools/publish_gitee.py            # 发布全部版本
    python tools/publish_gitee.py --only v2.2
    python tools/publish_gitee.py --dry-run  # 只检查文件与说明，不调用接口

不设环境变量直接运行也可以：脚本会提示粘贴令牌（输入不回显）。

脚本做四件事：
  1. 按 VERSION_SPECS 找齐每个版本在本机的产物（安装包 / 免安装版 / APK）；
  2. 用 Gitee OpenAPI 建 tag 与发行版，说明取自 CHANGELOG.md 对应小节；
  3. 上传附件（已存在同名附件则跳过），并打印每个附件的 SHA-256；
  4. 打印发行版地址。

约定：二进制只放在发行版附件里，不进 Git 历史。Gitee 免费账号单附件上限 100 MB、单仓库附件总量 1 GB。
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

BASE = "https://gitee.com/api/v5"
OWNER = "wlc_flies"
REPO = "yuban"

# 每个版本要上传的附件：(本机路径, 平台说明)
# 2.0/2.1/2.2 的产物分别保存在 dist/、dist-android/、release/Windows/（均不入库）。
VERSION_SPECS = {
    "v3.5": [
        ("release/发行版产物/百语匣-3.5-安装包.exe", "Windows 10/11 64 位"),
        ("release/发行版产物/百语匣-管理员版-3.5-安装包.exe", "Windows 10/11 64 位（管理员破解版）"),
        ("release/发行版产物/百语匣-3.5.apk", "Android 7.0+"),
    ],
    "v1.2": [
        ("release/发行版产物/语伴-v1.2.apk", "Android 7.0+（历史归档）"),
    ],
    "v1.3": [
        ("release/发行版产物/语伴-v1.3.apk", "Android 7.0+（历史归档）"),
    ],
    "v1.4": [
        ("release/发行版产物/语伴-v1.4.apk", "Android 7.0+（历史归档）"),
    ],
    "v2.0": [
        ("release/发行版产物/语伴-从零到会-v2.0-免安装.exe", "Windows 10/11 64 位（免安装）"),
        ("release/发行版产物/语伴-管理员破解版-v2.0-免安装.exe", "Windows 10/11 64 位（免安装·管理员版）"),
        ("dist-android/语伴-v2.0.apk", "Android 7.0+"),
    ],
    "v2.1": [
        ("release/Windows/语伴-2.1-安装包.exe", "Windows 10/11 64 位"),
        ("release/Windows/语伴-管理员版-2.1-安装包.exe", "Windows 10/11 64 位（管理员版）"),
        ("release/Windows/语伴-从零到会.exe", "Windows 10/11 64 位（免安装）"),
        ("release/Windows/语伴-管理员破解版.exe", "Windows 10/11 64 位（免安装·管理员版）"),
        ("dist-android/语伴-2.1.apk", "Android 7.0+"),
    ],
    "v2.2": [
        ("dist/语伴-2.2-安装包.exe", "Windows 10/11 64 位"),
        ("dist/语伴-管理员版-2.2-安装包.exe", "Windows 10/11 64 位（管理员版）"),
        ("dist/百语匣-从零到会.exe", "Windows 10/11 64 位（免安装）"),
        ("dist/百语匣-管理员破解版.exe", "Windows 10/11 64 位（免安装·管理员版）"),
        ("dist-android/语伴-2.2.apk", "Android 7.0+"),
    ],
    "v3.1": [
        ("dist/语伴-3.1-安装包.exe", "Windows 10/11 64 位"),
        ("dist/语伴-管理员版-3.1-安装包.exe", "Windows 10/11 64 位（管理员版）"),
        ("dist/百语匣-从零到会.exe", "Windows 10/11 64 位（免安装）"),
        ("dist/百语匣-管理员破解版.exe", "Windows 10/11 64 位（免安装·管理员版）"),
        ("dist-android/语伴-3.1.apk", "Android 7.0+"),
        ("release/宣传素材/语伴3.1-宣传视频.mp4", "宣传片 · 2 分 30 秒 · 1080p（3.0 + 3.1 融合版）"),
    ],
    "v3.2": [
        ("dist/百语匣-3.2-安装包.exe", "Windows 10/11 64 位"),
        ("dist/百语匣-管理员版-3.2-安装包.exe", "Windows 10/11 64 位（管理员版）"),
        ("dist-android/百语匣-3.2.apk", "Android 7.0+"),
    ],
    "v3.3": [
        ("dist/百语匣-3.3-安装包.exe", "Windows 10/11 64 位"),
        ("dist/百语匣-管理员版-3.3-安装包.exe", "Windows 10/11 64 位（管理员版）"),
        ("dist/百语匣-从零到会.exe", "Windows 10/11 64 位（免安装）"),
        ("dist/百语匣-管理员破解版.exe", "Windows 10/11 64 位（免安装·管理员版）"),
        ("dist-android/百语匣-3.3.apk", "Android 7.0+"),
    ],
    "v3.4": [
        ("dist/百语匣-3.4-安装包.exe", "Windows 10/11 64 位"),
        ("dist/百语匣-管理员版-3.4-安装包.exe", "Windows 10/11 64 位（管理员版）"),
        ("dist/百语匣-从零到会.exe", "Windows 10/11 64 位（免安装）"),
        ("dist/百语匣-管理员破解版.exe", "Windows 10/11 64 位（免安装·管理员版）"),
        ("dist-android/百语匣-3.4.apk", "Android 7.0+"),
    ],
}
ORDER = ["v1.2", "v1.3", "v1.4", "v2.0", "v2.1", "v2.2", "v3.1", "v3.2", "v3.3", "v3.4", "v3.5"]

# 发行版标题里的软件名：v3.2 起对外改叫「百语匣」（英文名 Yubox、日文名 ビャクゴヾウ），更早的版本保持历史名称「语伴」
BRAND_DEFAULT = "语伴"
BRAND_OVERRIDE = {"v3.2": "百语匣", "v3.3": "百语匣", "v3.4": "百语匣", "v3.5": "百语匣"}


def brand_of(tag):
    return BRAND_OVERRIDE.get(tag, BRAND_DEFAULT)


def die(msg):
    print("✗ " + msg, file=sys.stderr)
    sys.exit(1)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def human(n):
    return "%.1f MB" % (n / 1048576.0)


def changelog_notes(tag):
    """从 CHANGELOG.md 取 `## vX.Y` 到下一个 `## ` 之间的正文。"""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CHANGELOG.md")
    if not os.path.exists(path):
        return ""
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^##\s+%s[^\n]*\n(.*?)(?=^##\s|\Z)" % re.escape(tag), text, re.S | re.M)
    return m.group(1).strip() if m else ""


def request_json(method, path, token=None, payload=None, timeout=90, retries=3):
    url = BASE + path
    if token:
        sep = "&" if "?" in url else "?"
        url += sep + "access_token=" + urllib.parse.quote(token)
    last = None
    for attempt in range(retries):
        body = None
        req = urllib.request.Request(url, method=method)
        req.add_header("Accept", "application/json")
        req.add_header("User-Agent", "yuban-publish")
        if payload is not None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            req.add_header("Content-Type", "application/json; charset=utf-8")
        req.data = body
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
        except Exception as e:  # 网络抖动，重试
            last = (0, {"message": str(e)})
            if attempt + 1 < retries:
                time.sleep(2 + attempt * 2)
                continue
    return last or (0, {"message": "unknown"})


def upload_attachment(token, release_id, path, retries=3):
    """multipart/form-data 上传单个附件，失败重试。返回附件对象。"""
    name = os.path.basename(path)
    boundary = "----yuban%s" % hashlib.md5(name.encode("utf-8")).hexdigest()[:16]
    with open(path, "rb") as f:
        data = f.read()
    head = (
        "--%s\r\n"
        'Content-Disposition: form-data; name="file"; filename="%s"\r\n'
        "Content-Type: application/octet-stream\r\n\r\n" % (boundary, name)
    ).encode("utf-8")
    tail = ("\r\n--%s--\r\n" % boundary).encode("utf-8")
    body = head + data + tail
    url = "%s/repos/%s/%s/releases/%s/attach_files?access_token=%s" % (
        BASE, OWNER, REPO, release_id, urllib.parse.quote(token))
    last = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body, method="POST")
        req.add_header("Content-Type", "multipart/form-data; boundary=%s" % boundary)
        req.add_header("Content-Length", str(len(body)))
        req.add_header("Accept", "application/json")
        req.add_header("User-Agent", "yuban-publish")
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
    die("上传 %s 失败：%s" % (name, last))


def publish(tag, token, dry_run=False, update_notes=False):
    assets = VERSION_SPECS[tag]
    missing = [p for p, _ in assets if not os.path.exists(p)]
    notes = changelog_notes(tag)
    if dry_run:
        print("· %s：%d 个附件，说明 %d 字" % (tag, len(assets), len(notes)))
        for p, platform in assets:
            state = "缺失" if p in missing else "%s · SHA256 %s…" % (human(os.path.getsize(p)), sha256(p)[:16])
            print("    %-44s %-24s %s" % (os.path.basename(p), platform, state))
        return

    if missing:
        die("%s 缺少产物：%s" % (tag, ", ".join(missing)))
    if not notes:
        die("CHANGELOG.md 里没有 %s 的说明" % tag)

    code, rel = request_json("GET", "/repos/%s/%s/releases/tags/%s" % (OWNER, REPO, tag), token)
    release_id = None
    if code == 200 and isinstance(rel, dict) and rel.get("id"):
        release_id = rel["id"]
        print("· 发行版 %s 已存在（id %s）" % (tag, release_id))
        if update_notes:
            # Gitee 的 PATCH 需要带齐 tag_name / target_commitish / prerelease，缺一个就 400
            code, upd = request_json("PATCH", "/repos/%s/%s/releases/%s" % (OWNER, REPO, release_id),
                                     token, {
                                         "tag_name": tag,
                                         "name": "%s %s" % (brand_of(tag), tag.lstrip("v")),
                                         "body": notes,
                                         "prerelease": False,
                                         "target_commitish": "main",
                                     })
            if code not in (200, 201):
                print("  ! 更新说明失败：%s %s" % (code, (upd or {}).get("message")))
    elif code == 404 or (code == 200 and not rel):
        # Gitee 对不存在的 tag 返回 HTTP 200 + 正文 null，按 404 处理
        code, rel = request_json("POST", "/repos/%s/%s/releases" % (OWNER, REPO), token, {
            "tag_name": tag,
            "name": "%s %s" % (brand_of(tag), tag.lstrip("v")),
            "body": notes,
            "prerelease": False,
            "target_commitish": "main",
        })
        if code not in (200, 201):
            die("建发行版 %s 失败：%s %s" % (tag, code, (rel or {}).get("message")))
        release_id = rel.get("id")
        print("✓ 已创建发行版 %s（tag %s）" % (tag, rel.get("tag_name", tag)))
    else:
        die("查询发行版 %s 失败：%s %s" % (tag, code, (rel or {}).get("message")))

    if not release_id:
        die("发行版 %s 没有拿到 id，无法上传附件" % tag)
    code, existing = request_json("GET", "/repos/%s/%s/releases/%s/attach_files" % (OWNER, REPO, release_id), token)
    have = {a.get("name") for a in existing} if isinstance(existing, list) else set()

    for path, platform in assets:
        name = os.path.basename(path)
        digest = sha256(path)
        size = os.path.getsize(path)
        if name in have:
            print("  · 已存在，跳过 %s" % name)
            continue
        print("  上传 %s（%s，%s）…" % (name, human(size), platform))
        att = upload_attachment(token, release_id, path)
        url = att.get("browser_download_url") or att.get("url") or ""
        print("    ✓ %s\n      SHA256 %s" % (url, digest))

    print("→ https://gitee.com/%s/%s/releases/tag/%s\n" % (OWNER, REPO, tag))


def main():
    ap = argparse.ArgumentParser(description="把各版本成品发布为 Gitee 发行版")
    ap.add_argument("--only", action="append", choices=ORDER, help="只发布指定版本，可多次传入")
    ap.add_argument("--dry-run", action="store_true", help="只检查产物与说明，不调用接口")
    ap.add_argument("--update-notes", action="store_true", help="发行版已存在时用 CHANGELOG 覆盖其说明")
    a = ap.parse_args()

    tags = a.only or ORDER
    if a.dry_run:
        for t in tags:
            publish(t, None, dry_run=True)
        return

    token = os.environ.get("GITEE_TOKEN") or os.environ.get("GITEE_ACCESS_TOKEN")
    if not token:
        try:
            import getpass
            token = getpass.getpass("粘贴 Gitee 私人令牌（输入不回显，回车确认）：").strip()
        except Exception:
            token = ""
    if not token:
        die("未提供令牌。可先 set GITEE_TOKEN=xxx，或运行后按提示粘贴")
    for t in tags:
        publish(t, token, update_notes=a.update_notes)


if __name__ == "__main__":
    main()
