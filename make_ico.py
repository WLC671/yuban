# -*- coding: utf-8 -*-
"""把 bg.png + fg.png 合成多尺寸 Windows .ico。

3.1 修订：旧版只内嵌一张 256×256 PNG，Windows 把任务栏/开始栏图标缩到
16/20/24/32/48 等小尺寸时没有高质量重采样，导致任务栏图标发糊。
现在用 Pillow 的 LANCZOS 高质量重采样，一次性内嵌
16/20/24/32/40/48/64/128/256 共 9 个尺寸（PNG-in-ICO），Windows 直接取
最接近的尺寸显示，小尺寸也清晰锐利。
"""
import struct
import io
from icon_tool import read_png

SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
# 3.1 修订 6：主图标边角由 0.235 磨圆到 0.36（「边角圆了，Bug 就圆了」），
# 与前端 iconDataURL / win_icon_gen 的圆角比例保持一致。
ROUND_RATIO = 0.36


def round_corners(im, ratio=ROUND_RATIO, ss=4):
    """给主图标加抗锯齿圆角遮罩（4 倍超采样后 LANCZOS 缩回），四角变透明。"""
    from PIL import Image, ImageDraw
    w, h = im.size
    big = Image.new("L", (w * ss, h * ss), 0)
    d = ImageDraw.Draw(big)
    d.rounded_rectangle([0, 0, w * ss - 1, h * ss - 1],
                        radius=int(round(min(w, h) * ss * ratio)), fill=255)
    mask = big.resize((w, h), Image.LANCZOS)
    out = im.copy()
    out.putalpha(mask)
    return out


def to_rgba(w, h, ch, px):
    out = bytearray(w * h * 4)
    for i in range(w * h):
        s = i * ch
        d = i * 4
        out[d] = px[s]
        out[d + 1] = px[s + 1] if ch >= 3 else px[s]
        out[d + 2] = px[s + 2] if ch >= 3 else px[s]
        out[d + 3] = px[s + 3] if ch == 4 else 255
    return out


def compose(bg_path, fg_path):
    """合成 bg + fg 为一张 RGBA 原始像素（源图 512×512）。"""
    bw, bh, bch, bpx = read_png(bg_path)
    fw, fh, fch, fpx = read_png(fg_path)
    assert (bw, bh) == (fw, fh), "两张源图尺寸需一致"
    bg = to_rgba(bw, bh, bch, bpx)
    fg = to_rgba(fw, fh, fch, fpx)
    out = bytearray(bg)
    for i in range(bw * bh):
        a = fg[i * 4 + 3]
        if a == 0:
            continue
        aa = a / 255.0
        for k in range(3):
            out[i * 4 + k] = int(fg[i * 4 + k] * aa + bg[i * 4 + k] * (1 - aa) + 0.5)
        out[i * 4 + 3] = 255
    return bw, bh, bytes(out)


def png_bytes(w, h, rgba):
    """把 RGBA 原始像素编码为 PNG 字节流（用 Pillow）。"""
    from PIL import Image
    im = Image.frombytes("RGBA", (w, h), rgba)
    buf = io.BytesIO()
    im.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def main():
    bw, bh, rgba = compose("mobile/icon/bg.png", "mobile/icon/fg.png")

    from PIL import Image
    master = round_corners(Image.frombytes("RGBA", (bw, bh), rgba))

    images = []
    for s in SIZES:
        if s == master.width and s == master.height:
            im = master
        else:
            # LANCZOS 高质量重采样，避免任务栏小图标发糊；
            # 在预乘 alpha 空间缩放，透明圆角边缘不会起白晕
            im = master.convert("RGBa").resize((s, s), Image.LANCZOS).convert("RGBA")
        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=True)
        png = buf.getvalue()
        if s == 256:
            open("icon256.png", "wb").write(png)
        images.append((s, png))

    # 组装 ICO：ICONDIR + 每个尺寸一个 ICONDIRENTRY + 各自的 PNG 数据
    count = len(images)
    ico = struct.pack("<HHH", 0, 1, count)
    offset = 6 + count * 16
    for s, png in images:
        b = s if s < 256 else 0  # ICO 头里尺寸 256 记作 0
        ico += struct.pack("<BBBBHHII", b, b, 0, 0, 1, 32, len(png), offset)
        offset += len(png)
    for s, png in images:
        ico += png

    open("icon.ico", "wb").write(ico)
    print("icon.ico 已生成 %d 字节，内嵌 %d 个尺寸：%s"
          % (len(ico), count, ", ".join(str(s) for s in SIZES)))


if __name__ == "__main__":
    main()
