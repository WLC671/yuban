# -*- coding: utf-8 -*-
"""用公开的 Mapzen/AWS Terrain Tiles（Terrarium 编码）生成离线山影底图。

输出（均与历史地图 SVG 同一投影、同一 viewBox 对齐）：
  .tmp/relief_light.webp  浅色主题用（米色纸底 + 山影）
  .tmp/relief_dark.webp   深色主题用（深蓝灰 + 山影）
海洋（高程 <= 0）透明，仅覆盖陆地；文件体积小，直接以 data URI 内嵌进单文件。
"""
import io
import math
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".tmp" / "geo" / "terr"
CACHE.mkdir(parents=True, exist_ok=True)

K = 21.0
LON0, LAT0 = 62.0, 58.0
COS = math.cos(math.radians(35.0))
W = (148.0 - LON0) * COS * K
H = LAT0 * K
Z = 5
N = 2 ** Z
TS = 256
OUT_W = 1240
OUT_H = round(OUT_W * H / W)

LON_MIN, LON_MAX, LAT_MIN, LAT_MAX = 62.0, 148.0, 0.0, 58.0


def merc_x(lon):
    return (lon + 180.0) / 360.0 * N


def merc_y(lat):
    la = math.radians(lat)
    return (1.0 - math.log(math.tan(la) + 1.0 / math.cos(la)) / math.pi) / 2.0 * N


TX0, TX1 = int(merc_x(LON_MIN)), int(merc_x(LON_MAX))
TY0, TY1 = int(merc_y(LAT_MAX)), int(merc_y(LAT_MIN))
print("tiles x", TX0, TX1, "y", TY0, TY1, "count", (TX1 - TX0 + 1) * (TY1 - TY0 + 1))


def tile(tx, ty):
    fp = CACHE / ("%d_%d.png" % (tx, ty))
    if not fp.exists() or fp.stat().st_size < 100:
        url = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png" % (Z, tx, ty)
        for attempt in range(4):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                raw = urllib.request.urlopen(req, timeout=40).read()
                fp.write_bytes(raw)
                break
            except Exception as exc:  # noqa: BLE001
                if attempt == 3:
                    raise
                print("  retry tile", tx, ty, str(exc)[:50])
    im = Image.open(fp).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    return a[..., 0] * 256.0 + a[..., 1] + a[..., 2] / 256.0 - 32768.0


def main():
    rows, cols = TY1 - TY0 + 1, TX1 - TX0 + 1
    mosaic = np.zeros((rows * TS, cols * TS), dtype=np.float32)
    for j in range(rows):
        for i in range(cols):
            tile_el = tile(TX0 + i, TY0 + j)
            mosaic[j * TS:(j + 1) * TS, i * TS:(i + 1) * TS] = tile_el
    print("mosaic", mosaic.shape, "elev min/max", float(mosaic.min()), float(mosaic.max()))

    # 输出像素中心 -> 投影坐标 -> 经纬度 -> 墨卡托瓦片像素
    xs = (np.arange(OUT_W, dtype=np.float64) + 0.5) / OUT_W * W
    ys = (np.arange(OUT_H, dtype=np.float64) + 0.5) / OUT_H * H
    gx, gy = np.meshgrid(xs, ys)
    lon = LON0 + gx / (COS * K)
    lat = LAT0 - gy / K
    mx = ((lon + 180.0) / 360.0 * N - TX0) * TS - 0.5
    my = ((1.0 - np.log(np.tan(np.radians(lat)) + 1.0 / np.cos(np.radians(lat))) / math.pi) / 2.0 * N - TY0) * TS - 0.5
    mx = np.clip(mx, 0, cols * TS - 1.001)
    my = np.clip(my, 0, rows * TS - 1.001)
    x0 = np.floor(mx).astype(np.int32)
    y0 = np.floor(my).astype(np.int32)
    fx = (mx - x0).astype(np.float32)
    fy = (my - y0).astype(np.float32)
    z = (mosaic[y0, x0] * (1 - fx) * (1 - fy) + mosaic[y0, x0 + 1] * fx * (1 - fy)
         + mosaic[y0 + 1, x0] * (1 - fx) * fy + mosaic[y0 + 1, x0 + 1] * fx * fy)

    # 轻微平滑，去掉瓦片级噪点
    zp = np.pad(z, 1, mode="edge")
    zs = (zp[:-2, :-2] + zp[:-2, 1:-1] + zp[:-2, 2:] + zp[1:-1, :-2] + zp[1:-1, 1:-1] + zp[1:-1, 2:]
          + zp[2:, :-2] + zp[2:, 1:-1] + zp[2:, 2:]) / 9.0

    dlon = (W / OUT_W) / (COS * K)
    dlat = (H / OUT_H) / K
    dx_m = dlon * 111320.0 * np.cos(np.radians(lat))
    dy_m = dlat * 110570.0
    dzdx = np.zeros_like(zs)
    dzdy = np.zeros_like(zs)
    dzdx[:, 1:-1] = (zs[:, 2:] - zs[:, :-2]) / (2.0 * dx_m[:, 1:-1])
    dzdy[1:-1, :] = -(zs[2:, :] - zs[:-2, :]) / (2.0 * dy_m)
    norm = np.sqrt(dzdx * dzdx + dzdy * dzdy + 1.0)
    nx, ny, nz = -dzdx / norm, -dzdy / norm, 1.0 / norm
    az, alt = math.radians(315.0), math.radians(48.0)
    lx = math.sin(az) * math.cos(alt)
    ly = math.cos(az) * math.cos(alt)
    lz = math.sin(alt)
    shade = np.clip(nx * lx + ny * ly + nz * lz, 0.0, 1.0)
    # 拉对比
    s = np.clip((shade - 0.16) / 0.60, 0.0, 1.0)

    alpha = np.clip((z - 1.0) / 50.0, 0.0, 1.0)
    alpha = alpha * alpha * (3 - 2 * alpha)

    def ramp(stops, v):
        stops = sorted(stops)
        out = np.zeros(v.shape + (3,), dtype=np.float32)
        for c in range(3):
            xs_ = [p[0] for p in stops]
            cs = [p[1][c] for p in stops]
            out[..., c] = np.interp(v, xs_, cs)
        return out

    def render(stops, mul_lo, mul_hi, name):
        v = np.clip(z, 0, 6200)
        rgb = ramp(stops, v)
        mul = (mul_lo + (mul_hi - mul_lo) * s)[..., None]
        rgb = np.clip(rgb * mul, 0, 255)
        arr = np.dstack([rgb, alpha[..., None] * 255.0]).astype(np.uint8)
        im = Image.fromarray(arr, "RGBA")
        im.save(ROOT / ".tmp" / (name + ".png"))
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=84, method=6)
        fp = ROOT / ".tmp" / (name + ".webp")
        fp.write_bytes(buf.getvalue())
        print(name, "px", im.size, "webp bytes", fp.stat().st_size)

    light = [(0, (235, 228, 213)), (200, (231, 223, 206)), (700, (225, 215, 196)),
             (1600, (217, 204, 182)), (3200, (208, 193, 168)), (4800, (226, 219, 205)),
             (6200, (245, 242, 236))]
    dark = [(0, (44, 60, 86)), (200, (48, 64, 91)), (700, (56, 71, 97)),
            (1600, (68, 82, 105)), (3200, (86, 100, 122)), (4800, (116, 130, 150)),
            (6200, (170, 182, 198))]
    render(light, 0.64, 1.10, "relief_light")
    render(dark, 0.58, 1.30, "relief_dark")

    # 山影层：只有阴影（半透明深色）+ 受光面提亮，盖在政权填色之上，用正片叠底之外的方式显示地形
    sh = np.clip(1.0 - s, 0.0, 1.0)
    a_sh = (sh ** 1.35) * 0.30 * alpha
    a_hi = np.clip((s - 0.78) / 0.22, 0.0, 1.0) * 0.14 * alpha
    arr = np.zeros((OUT_H, OUT_W, 4), dtype=np.float32)
    arr[..., 0] = 34.0
    arr[..., 1] = 26.0
    arr[..., 2] = 16.0
    arr[..., 3] = a_sh * 255.0
    # 受光面用极淡白色叠在上面（覆盖阴影 alpha）
    hi = a_hi > 0.004
    arr[hi, 0] = 255.0
    arr[hi, 1] = 250.0
    arr[hi, 2] = 238.0
    arr[hi, 3] = np.maximum(arr[hi, 3], a_hi[hi] * 255.0)
    im = Image.fromarray(arr.astype(np.uint8), "RGBA")
    im.save(ROOT / ".tmp" / "relief_shade.png")
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=80, method=6)
    fp = ROOT / ".tmp" / "relief_shade.webp"
    fp.write_bytes(buf.getvalue())
    print("relief_shade", "px", im.size, "webp bytes", fp.stat().st_size)


if __name__ == "__main__":
    main()
