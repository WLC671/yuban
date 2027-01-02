# -*- coding: utf-8 -*-
"""生成 3.4 宣传片的两张封面（打开前界面 / 视频封面）：
   - 竖版 3:4  1080x1440（抖音封面）
   - 横版 4:3  1440x1080
   内容只有：与视频同源的底色 + 光斑 + 网格、一枚环绕式纹样、百语匣图标。无文字。
   用法：python tools/make_cover.py   (生成后调用无头 Chrome 截图到 release/宣传素材/)
"""
import base64, math, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON = os.path.join(ROOT, "mobile", "ios", "App", "App", "Assets.xcassets",
                    "AppIcon.appiconset", "AppIcon-512@2x.png")
OUT_HTML = os.path.join(ROOT, ".tmp", "cover")
OUT_IMG = os.path.join(ROOT, "release", "宣传素材")


def data_uri(path):
    b = open(path, "rb").read()
    return "data:image/png;base64," + base64.b64encode(b).decode()


def ornament(cx, cy, R, uid):
    """环绕图标的纹样：刻度环 + 三重细环 + 虚线环 + 四向菱形标记。"""
    out = []
    # 主刻度环（外侧）
    n = 72
    r1, r2 = R * 0.895, R * 1.0
    for i in range(n):
        a = math.radians(i * 360.0 / n - 90)
        major = (i % 6 == 0)
        ra = r1 + (0 if major else R * 0.022)
        x1, y1 = cx + ra * math.cos(a), cy + ra * math.sin(a)
        x2, y2 = cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        if major:
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                       f'stroke="rgba(255,216,150,.72)" stroke-width="3" stroke-linecap="round"/>')
        else:
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                       f'stroke="rgba(203,186,255,.34)" stroke-width="1.6" stroke-linecap="round"/>')
    # 三重细环
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.862:.1f}" fill="none" '
               f'stroke="rgba(214,200,255,.46)" stroke-width="2"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.783:.1f}" fill="none" '
               f'stroke="url(#ringgrad-{uid})" stroke-width="3"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.742:.1f}" fill="none" '
               f'stroke="rgba(190,170,255,.42)" stroke-width="2" stroke-dasharray="2 12" stroke-linecap="round"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.655:.1f}" fill="none" '
               f'stroke="rgba(160,140,255,.24)" stroke-width="1.4"/>')
    # 四向菱形标记（落在 0.783 环上）
    rd = R * 0.783
    for i in range(4):
        a = math.radians(i * 90 - 90)
        x, y = cx + rd * math.cos(a), cy + rd * math.sin(a)
        out.append(f'<rect x="{x-7:.1f}" y="{y-7:.1f}" width="14" height="14" '
                   f'transform="rotate(45 {x:.1f} {y:.1f})" fill="#ffd98a"/>')
    # 中心柔光
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.60:.1f}" fill="url(#halo-{uid})"/>')
    return "\n".join(out)


def build(w, h, R, icon_px, radius_pct, uid):
    cx, cy = w / 2.0, h / 2.0
    icon = data_uri(ICON)
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {w}px; height: {h}px; overflow: hidden; }}
body {{
  position: relative;
  background:
    radial-gradient({w*0.58:.0f}px {h*0.40:.0f}px at 12% 6%, #2b1a70 0%, rgba(43,26,112,0) 62%),
    radial-gradient({w*0.52:.0f}px {h*0.46:.0f}px at 88% 92%, #3b1d72 0%, rgba(59,29,114,0) 64%),
    linear-gradient(158deg, #0a0720 0%, #120c33 52%, #0a0724 100%);
}}
.blob {{ position: absolute; border-radius: 50%; filter: blur(90px); }}
.b1 {{ width: {w*0.56:.0f}px; height: {w*0.56:.0f}px; background: #6d4bff; left: {-w*0.16:.0f}px; top: {-w*0.11:.0f}px; opacity: .55; }}
.b2 {{ width: {w*0.60:.0f}px; height: {w*0.60:.0f}px; background: #ff5da2; right: {-w*0.17:.0f}px; bottom: {-h*0.17:.0f}px; opacity: .33; }}
.b3 {{ width: {w*0.48:.0f}px; height: {w*0.48:.0f}px; background: #36d6d0; left: {w*0.56:.0f}px; top: {h*0.60:.0f}px; opacity: .17; }}
#grid {{ position: absolute; inset: 0; opacity: .14;
  background-image: linear-gradient(rgba(255,255,255,.10) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(255,255,255,.10) 1px, transparent 1px);
  background-size: 80px 80px;
  -webkit-mask-image: radial-gradient({w*0.62:.0f}px {h*0.42:.0f}px at 50% 48%, #000 0%, transparent 78%);
          mask-image: radial-gradient({w*0.62:.0f}px {h*0.42:.0f}px at 50% 48%, #000 0%, transparent 78%); }}
#vig {{ position: absolute; inset: 0;
  background: radial-gradient({w*0.75:.0f}px {h*0.62:.0f}px at 50% 50%, rgba(7,5,26,0) 58%, rgba(7,5,26,.52) 100%); }}
svg {{ position: absolute; left: 0; top: 0; }}
.icon {{ position: absolute; left: {cx - icon_px/2:.0f}px; top: {cy - icon_px/2:.0f}px;
  width: {icon_px}px; height: {icon_px}px; border-radius: {radius_pct}%;
  box-shadow: 0 0 130px rgba(124,92,255,.80), 0 34px 100px rgba(0,0,0,.58), 0 0 0 1px rgba(255,255,255,.16); }}
</style></head>
<body>
  <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
  <div id="grid"></div>
  <svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">
    <defs>
      <linearGradient id="ringgrad-{uid}" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="rgba(255,216,150,.85)"/>
        <stop offset=".5" stop-color="rgba(214,200,255,.55)"/>
        <stop offset="1" stop-color="rgba(94,234,212,.65)"/>
      </linearGradient>
      <radialGradient id="halo-{uid}" cx="50%" cy="50%" r="50%">
        <stop offset="0" stop-color="rgba(124,92,255,.42)"/>
        <stop offset=".55" stop-color="rgba(124,92,255,.14)"/>
        <stop offset="1" stop-color="rgba(124,92,255,0)"/>
      </radialGradient>
    </defs>
    {ornament(cx, cy, R, uid)}
  </svg>
  <img class="icon" src="{icon}" alt="">
  <div id="vig"></div>
</body></html>"""


def main():
    os.makedirs(OUT_HTML, exist_ok=True)
    os.makedirs(OUT_IMG, exist_ok=True)
    jobs = [
        ("v", 1080, 1440, 478, 372, 22.5, "百语匣-3.4-封面-竖版3x4.png"),
        ("h", 1440, 1080, 462, 348, 22.5, "百语匣-3.4-封面-横版4x3.png"),
    ]
    chrome = None
    for c in [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]:
        if os.path.exists(c):
            chrome = c
            break
    if not chrome:
        sys.exit("未找到 Chrome / Edge 用于截图")
    for uid, w, h, R, ipx, rad, fname in jobs:
        html = build(w, h, R, ipx, rad, uid)
        hp = os.path.join(OUT_HTML, f"cover_{uid}.html")
        open(hp, "w", encoding="utf-8").write(html)
        png = os.path.join(OUT_HTML, f"cover_{uid}.png")
        cmd = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
               f"--window-size={w},{h}", "--force-device-scale-factor=1",
               "--default-background-color=00000000",
               f"--screenshot={png}", "file:///" + hp.replace("\\", "/")]
        subprocess.run(cmd, check=False, timeout=90,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if not os.path.exists(png):
            sys.exit(f"截图失败：{png}")
        dst = os.path.join(OUT_IMG, fname)
        open(dst, "wb").write(open(png, "rb").read())
        print(f"{fname}  {os.path.getsize(dst)} B  {w}x{h}")


if __name__ == "__main__":
    main()
