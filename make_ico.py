# -*- coding: utf-8 -*-
"""把 bg.png + fg.png 合成一张 256×256 的 PNG，再包成 Windows .ico（PNG-in-ICO）。"""
import struct
import io
from icon_tool import read_png, resize_area, write_png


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


def main():
    bw, bh, bch, bpx = read_png("mobile/icon/bg.png")
    fw, fh, fch, fpx = read_png("mobile/icon/fg.png")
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
    # 缩放到 256
    small = resize_area(bw, bh, 4, out, 256, 256)
    write_png("icon256.png", 256, 256, 4, small)
    png = open("icon256.png", "rb").read()
    ico = struct.pack("<HHH", 0, 1, 1)
    ico += struct.pack("<BBBBHHII", 0, 0, 0, 0, 1, 32, len(png), 22)
    ico += png
    open("icon.ico", "wb").write(ico)
    print("icon.ico 已生成 %d 字节（256×256 PNG 内嵌）" % len(ico))


if __name__ == "__main__":
    main()
