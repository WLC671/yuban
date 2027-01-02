#!/usr/bin/env python3
"""把 website/ 构建成可发布到 WorkBuddy 云服务的精简站点 website-cloud/。

为什么单独构建（而不是直接发布 website/）：
1. website/downloads/ 有当前版安装包（3.5 为 3 个共约 218 MB：安装包 / 管理员破解版安装包 / APK；PyInstaller exe + APK，文件本身已压缩，
   再压也省不下空间），云发布必然超限。云站点不托管安装包：下载按钮改写为
   GitHub Releases 附件直链（点击即开始下载，不跳版本页）。
2. assets/audio/companion-of-languages.m4a 与 try/audio/theme.m4a 是同一首主题曲
   （SHA-256 相同，272 kbps AAC，各 8.12 MB），云副本重编码为 128 kbps AAC。
3. try/index.html 里 443 个 @font-face 用 base64 内嵌（21.3 MB 文本），抽成
   try/fonts/ 下的独立字体文件，HTML 从约 54 MB 降到约 49 MB，字体按需加载。

用法：python tools/build_cloud_site.py       （幂等，可反复跑；只写 website-cloud/）
"""
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "website"
OUT = ROOT / "website-cloud"
RELEASE_TAG = "v3.5"
GH_REPO = "WLC671/yubox"

def mb(n: int) -> float:
    return round(n / 1_000_000, 2)

def die(msg: str) -> None:
    print("ERROR:", msg, file=sys.stderr)
    sys.exit(1)

def ffmpeg_exe() -> str:
    try:
        import imageio_ffmpeg  # type: ignore
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:  # pragma: no cover
        exe = shutil.which("ffmpeg")
        if not exe:
            die("找不到 ffmpeg（需要 imageio_ffmpeg 或 PATH 里的 ffmpeg）")
        return exe

def transcode_aac(src: Path, dst: Path, bitrate: str = "128k") -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg_exe(), "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(src), "-vn", "-c:a", "aac", "-b:a", bitrate,
        "-movflags", "+faststart", "-f", "ipod", str(dst),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        die(f"ffmpeg 转码失败 {src.name}: {r.stderr.strip()[:300]}")
    print(f"  transcode {src.name}: {mb(src.stat().st_size)} MB -> {mb(dst.stat().st_size)} MB ({bitrate})")

def main() -> None:
    if not (SRC / "index.html").is_file():
        die(f"源目录缺少 index.html: {SRC}")
    # 只允许清理自己的构建目录
    if OUT.exists():
        assert OUT.parent == ROOT and OUT.name == "website-cloud"
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    t0 = time.time()
    report: dict = {"out": str(OUT), "steps": {}}

    # ---------- 1. assets/（样式、脚本、截图、图标、主题曲） ----------
    (OUT / "assets").mkdir()
    for item in sorted((SRC / "assets").iterdir()):
        if item.name == "audio":
            continue
        dst = OUT / "assets" / item.name
        if item.is_dir():
            shutil.copytree(item, dst)
        else:
            shutil.copy2(item, dst)
    (OUT / "assets" / "audio").mkdir()
    transcode_aac(
        SRC / "assets" / "audio" / "companion-of-languages.m4a",
        OUT / "assets" / "audio" / "companion-of-languages.m4a",
    )

    # ---------- 2. try/audio/：mp3 原样复制，theme.m4a 转码 ----------
    (OUT / "try").mkdir()
    (OUT / "try" / "audio").mkdir()
    n_mp3, b_mp3 = 0, 0
    for item in sorted((SRC / "try" / "audio").iterdir()):
        if not item.is_file():
            continue
        if item.name == "theme.m4a":
            transcode_aac(item, OUT / "try" / "audio" / "theme.m4a")
            continue
        dst = OUT / "try" / "audio" / item.name
        shutil.copy2(item, dst)
        n_mp3 += 1
        b_mp3 += item.stat().st_size
    print(f"  try/audio: {n_mp3} 个 mp3 原样复制（{mb(b_mp3)} MB）+ theme.m4a 转码")
    report["steps"]["try_audio"] = {"mp3_files": n_mp3, "mp3_bytes": b_mp3}

    # ---------- 3. try/index.html：抽出 base64 字体 ----------
    raw = (SRC / "try" / "index.html").read_bytes()
    text = raw.decode("utf-8")
    font_re = re.compile(r"url\(data:font/(woff2|ttf);base64,([A-Za-z0-9+/=]+)\)")
    fonts_dir = OUT / "try" / "fonts"
    fonts_dir.mkdir()
    counter = {"n": 0, "bytes": 0}

    def repl(m: re.Match) -> str:
        ext, b64 = m.group(1), m.group(2)
        counter["n"] += 1
        data = base64.b64decode(b64)
        name = f"f{counter['n']:03d}.{ext}"
        (fonts_dir / name).write_bytes(data)
        counter["bytes"] += len(data)
        return f"url(fonts/{name})"

    new_text = font_re.sub(repl, text)
    assert "data:font/" not in new_text, "仍有内嵌字体没抽干净"
    assert new_text.count("@font-face") == text.count("@font-face"), "@font-face 数量变化"
    (OUT / "try" / "index.html").write_text(new_text, encoding="utf-8", newline="")
    print(
        f"  try/index.html: {mb(len(raw))} MB -> "
        f"{mb((OUT / 'try' / 'index.html').stat().st_size)} MB（抽出 {counter['n']} 个字体，"
        f"{mb(counter['bytes'])} MB）"
    )
    report["steps"]["try_index"] = {
        "src_bytes": len(raw),
        "out_bytes": (OUT / "try" / "index.html").stat().st_size,
        "fonts": counter["n"],
        "font_bytes": counter["bytes"],
    }
    try_mb = round((OUT / "try" / "index.html").stat().st_size / 1_000_000)

    # ---------- 4. index.html：安装包链接改 GitHub 附件直链 + 文案 ----------
    idx = (SRC / "index.html").read_text(encoding="utf-8")
    n_dl = len(re.findall(r'href="downloads/[^"]+"', idx))
    idx = re.sub(
        r'href="downloads/([^"]+)"(?:\s+download="[^"]*")?',
        lambda m: f'href="https://github.com/{GH_REPO}/releases/download/{RELEASE_TAG}/{m.group(1)}"',
        idx,
    )
    assert "downloads/" not in idx, "index.html 仍有 downloads/ 引用"

    old_intro = "安装包由本站直接提供，点击按钮即在浏览器开始下载，不跳转 GitHub。"
    new_intro = (
        "安装包共 3 个、合计约 218 MB（Windows 安装包、管理员破解版安装包、Android APK），由 GitHub Releases 直接托管："
        "点击按钮即开始下载，不跳转版本页。"
    )
    assert old_intro in idx, "找不到下载区引言原文"
    idx = idx.replace(old_intro, new_intro)
    assert idx.count("点击直接下载，不跳转外站 · ") == 2
    idx = idx.replace("点击直接下载，不跳转外站 · ", "点击即开始下载（GitHub Releases 直链） · ")
    assert "第一次打开需要下载约 57 MB" in idx
    idx = idx.replace("第一次打开需要下载约 57 MB", f"第一次打开需要下载约 {try_mb} MB")
    assert '<span class="chip">AAC 256 kbps</span>' in idx
    idx = idx.replace('<span class="chip">AAC 256 kbps</span>', '<span class="chip">AAC 128 kbps</span>')
    (OUT / "index.html").write_text(idx, encoding="utf-8", newline="")
    print(f"  index.html: {n_dl} 个下载链接改写为 GitHub 附件直链")
    report["steps"]["index"] = {"download_links_rewritten": n_dl, "try_mb_claim": try_mb}

    # ---------- 5. try.html：加载提示里的体积数字 ----------
    th = (SRC / "try.html").read_text(encoding="utf-8")
    assert "首次加载约 55 MB" in th
    th = th.replace("首次加载约 55 MB", f"首次加载约 {try_mb} MB")
    (OUT / "try.html").write_text(th, encoding="utf-8", newline="")
    report["steps"]["try_html"] = {"try_mb_claim": try_mb}

    # ---------- 6. 汇总 ----------
    total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    src_total = sum(p.stat().st_size for p in SRC.rglob("*") if p.is_file())
    report["src_bytes"] = src_total
    report["out_bytes"] = total
    report["elapsed_s"] = round(time.time() - t0, 1)
    print(f"源 website/ {mb(src_total)} MB -> 云构建 website-cloud/ {mb(total)} MB（{report['elapsed_s']}s）")
    (ROOT / ".tmp").mkdir(exist_ok=True)
    (ROOT / ".tmp" / "cloud_site_build.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8"
    )

if __name__ == "__main__":
    main()
