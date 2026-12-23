# -*- coding: utf-8 -*-
"""把 tools/gen_android_icons.js 生成的旧式启动器图标（mipmap-xxhdpi/ic_l_t*.png）量化为 64 色调色板 PNG。

gen_android_icons.js 通过 Chrome canvas 直接导出 RGBA PNG，每张约 28 KB，527 张接近 15 MB；
量化后每张约 2–3 KB（保留透明圆角），APK 体积明显回落，视觉上与原图几乎无差别。
需要带 Pillow 的 Python 解释器：python tools/quantize_android_icons.py
"""
import io
import os
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("需要 Pillow：pip install pillow")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "mobile", "android", "app", "src", "main", "res", "mipmap-xxhdpi")


def main():
    files = sorted(f for f in os.listdir(D) if f.startswith("ic_l_t") and f.endswith(".png"))
    before = after = 0
    for f in files:
        p = os.path.join(D, f)
        sz = os.path.getsize(p)
        im = Image.open(p).convert("RGBA")
        q = im.quantize(colors=64, method=Image.FASTOCTREE, dither=Image.Dither.NONE)
        buf = io.BytesIO()
        q.save(buf, "PNG", optimize=True)
        data = buf.getvalue()
        before += sz
        if len(data) < sz:
            with open(p, "wb") as fp:
                fp.write(data)
            after += len(data)
        else:
            after += sz
    print("quantized %d files: %.2f MB -> %.2f MB" % (len(files), before / 1048576.0, after / 1048576.0))


if __name__ == "__main__":
    main()
