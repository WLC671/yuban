# -*- coding: utf-8 -*-
"""纯 Python PNG 读取/缩放/写入（不依赖 Pillow）。
用于把 512x512 的图标源图缩成 Android 各密度 mipmap。
"""
import struct
import zlib


def read_png(path):
    data = open(path, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a png"
    pos, idat = 8, b""
    w = h = ct = None
    while pos < len(data):
        ln = struct.unpack(">I", data[pos:pos + 4])[0]
        typ = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + ln]
        if typ == b"IHDR":
            w, h, bd, ct, comp, filt, inter = struct.unpack(">IIBBBBB", body)
            assert bd == 8, "only 8-bit supported, got %d" % bd
            assert inter == 0, "interlaced not supported"
        elif typ == b"IDAT":
            idat += body
        elif typ == b"IEND":
            break
        pos += 12 + ln
    ch = {0: 1, 2: 3, 4: 2, 6: 4}[ct]
    raw = zlib.decompress(idat)
    stride = w * ch
    out = bytearray(stride * h)
    prev = bytearray(stride)
    i = 0
    for y in range(h):
        f = raw[i]
        i += 1
        line = bytearray(raw[i:i + stride])
        i += stride
        if f == 1:
            for x in range(ch, stride):
                line[x] = (line[x] + line[x - ch]) & 0xFF
        elif f == 2:
            for x in range(stride):
                line[x] = (line[x] + prev[x]) & 0xFF
        elif f == 3:
            for x in range(stride):
                a = line[x - ch] if x >= ch else 0
                line[x] = (line[x] + ((a + prev[x]) >> 1)) & 0xFF
        elif f == 4:
            for x in range(stride):
                a = line[x - ch] if x >= ch else 0
                b = prev[x]
                c = prev[x - ch] if x >= ch else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[x] = (line[x] + pr) & 0xFF
        out[y * stride:(y + 1) * stride] = line
        prev = line
    return w, h, ch, bytes(out)


def write_png(path, w, h, ch, px):
    ct = {1: 0, 2: 4, 3: 2, 4: 6}[ch]
    rows = []
    stride = w * ch
    for y in range(h):
        rows.append(b"\x00" + px[y * stride:(y + 1) * stride])
    raw = b"".join(rows)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, ct, 0, 0, 0))
    out += chunk(b"IDAT", zlib.compress(raw, 9))
    out += chunk(b"IEND", b"")
    open(path, "wb").write(out)


def resize_area(w, h, ch, src, nw, nh):
    """面积平均缩放（缩小时效果干净）。"""
    out = bytearray(nw * nh * ch)
    for y in range(nh):
        sy0 = y * h // nh
        sy1 = max(sy0 + 1, (y + 1) * h // nh)
        for x in range(nw):
            sx0 = x * w // nw
            sx1 = max(sx0 + 1, (x + 1) * w // nw)
            acc = [0] * ch
            n = 0
            for yy in range(sy0, sy1):
                base = yy * w * ch
                for xx in range(sx0, sx1):
                    o = base + xx * ch
                    for c in range(ch):
                        acc[c] += src[o + c]
                    n += 1
            o2 = (y * nw + x) * ch
            for c in range(ch):
                out[o2 + c] = acc[c] // n
    return bytes(out)


def resize(src_path, dst_path, size):
    w, h, ch, px = read_png(src_path)
    if w == size and h == size:
        open(dst_path, "wb").write(open(src_path, "rb").read())
        return
    write_png(dst_path, size, size, ch, resize_area(w, h, ch, px, size, size))
