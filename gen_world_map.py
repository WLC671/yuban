# -*- coding: utf-8 -*-
"""用 Natural Earth 50m 国界生成历史地图的「周边陆地 / 周边政权」矢量底图。

只取东亚—东南亚—中亚这一取景框内的外国轮廓，中国部分不用这里的数据
（中国国界一律由 DataV 标准省级边界提供，见 gen_history_map.py）。

输出 history_world.json：
  {"w":W,"h":H,
   "land": "<path>",                  # 所有外国陆地拼成一条路径，只填色不描边
   "c": {"MNG": "<path>", "JPN@hok": "<path>", "MNG@w": "<path>", ...}}
投影与 history_data.py / gen_history_map.py 保持一致：等纬缩放（35°N 取 cos）。
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "assets" / "history" / "ne_50m_admin_0_countries.geojson"
OUT = ROOT / "history_world.json"

K = 21.0
LON0, LAT0 = 62.0, 58.0
COS = math.cos(math.radians(35.0))
W = round((148.0 - LON0) * COS * K)
H = round((LAT0 - 0.0) * K)

LON_MIN, LAT_MIN, LON_MAX, LAT_MAX = 60.5, -2.0, 149.0, 59.5
EPS = 0.75      # 简化阈值（像素）
MIN_AREA = 1.6  # 丢掉太小的岛（像素²）

# 中国及台湾：由 DataV 省级边界负责，这里不重复画，免得两套国界打架
SKIP = {"CHN", "TWN", "HKG", "MAC"}


def proj(lon, lat):
    return ((lon - LON0) * COS * K, (LAT0 - lat) * K)


def clip_poly(ring, inside, cut, axis):
    """Sutherland–Hodgman：用一条垂直于 axis 的直线裁多边形（axis 0=经度,1=纬度）。"""
    out = []
    if not ring:
        return out
    prev = ring[-1]
    pv = prev[axis]
    pin = inside(pv)
    for cur in ring:
        cv = cur[axis]
        cin = inside(cv)
        if cin != pin:
            t = (cut - pv) / (cv - pv) if cv != pv else 0.0
            if axis == 0:
                out.append((cut, prev[1] + t * (cur[1] - prev[1])))
            else:
                out.append((prev[0] + t * (cur[0] - prev[0]), cut))
        if cin:
            out.append(cur)
        prev, pv, pin = cur, cv, cin
    return out


def clip_rect(ring):
    r = clip_poly(ring, lambda v: v >= LON_MIN, LON_MIN, 0)
    r = clip_poly(r, lambda v: v <= LON_MAX, LON_MAX, 0)
    r = clip_poly(r, lambda v: v >= LAT_MIN, LAT_MIN, 1)
    r = clip_poly(r, lambda v: v <= LAT_MAX, LAT_MAX, 1)
    return r


def _perp(p, a, b):
    ax, ay = a
    bx, by = b
    px, py = p
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    t = max(0.0, min(1.0, t))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def dp(pts, eps):
    if len(pts) < 4:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        md, mi = 0.0, -1
        for k in range(i + 1, j):
            d = _perp(pts[k], pts[i], pts[j])
            if d > md:
                md, mi = d, k
        if md > eps and mi > 0:
            keep[mi] = True
            stack.append((i, mi))
            stack.append((mi, j))
    return [p for p, k in zip(pts, keep) if k]


def area(pts):
    s = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2.0


def centroid(pts):
    a = 0.0
    cx = cy = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        f = x1 * y2 - x2 * y1
        a += f
        cx += (x1 + x2) * f
        cy += (y1 + y2) * f
    if abs(a) < 1e-9:
        return pts[0]
    return (cx / (3 * a), cy / (3 * a))


def to_path(ring):
    pts = [proj(x, y) for x, y in ring]
    pts = dp(pts, EPS)
    if len(pts) < 4 or area(pts) < MIN_AREA:
        return None
    return "M" + " ".join("%.1f %.1f" % p for p in pts) + "Z"


def rings_of(geom):
    if not geom:
        return []
    if geom["type"] == "Polygon":
        return [geom["coordinates"][0]]
    if geom["type"] == "MultiPolygon":
        return [poly[0] for poly in geom["coordinates"]]
    return []


def main():
    gj = json.load(open(SRC, encoding="utf-8"))
    c = {}
    land = []
    for f in gj["features"]:
        p = f["properties"]
        code = p.get("ADM0_A3") or p.get("ISO_A3")
        if not code or code in SKIP:
            continue
        rings = rings_of(f.get("geometry"))
        if not rings:
            continue
        paths = []
        for ring in rings:
            ring = clip_rect(ring)
            if len(ring) < 4:
                continue
            if code == "JPN":
                lon = sum(x for x, _ in ring) / len(ring)
                lat = sum(y for _, y in ring) / len(ring)
                if lat > 42.0 and lon > 140.0:
                    t = to_path(ring)
                    if t:
                        c.setdefault("JPN@hok", []).append(t)
                    continue
            t = to_path(ring)
            if t:
                paths.append(t)
        if not paths:
            continue
        c[code] = c.get(code, []) + paths
        land.extend(paths)

    # 按经度切分的子区域：蒙古（西=瓦剌 / 东=鞑靼）、俄罗斯（西=金帐汗国）
    def split(code, cut, tag_lo, tag_hi, src_code=None):
        src_code = src_code or code
        for ring in rings_of(next(f for f in gj["features"]
                                  if (f["properties"].get("ADM0_A3") == src_code))["geometry"]):
            ring = clip_rect(ring)
            if len(ring) < 4:
                continue
            lo = clip_poly(ring, lambda v: v <= cut, cut, 0)
            hi = clip_poly(ring, lambda v: v >= cut, cut, 0)
            for r, tag in ((lo, tag_lo), (hi, tag_hi)):
                t = to_path(r)
                if t:
                    c.setdefault(tag, []).append(t)

    split("MNG", 102.0, "MNG@w", "MNG@e")
    split("RUS", 90.0, "RUS@w", "RUS@e")

    out = {
        "w": W, "h": H,
        "land": "".join(land),
        "c": {k: "".join(v) for k, v in sorted(c.items())},
    }
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("W,H =", W, H, " land bytes", len(out["land"]), " countries", len(out["c"]),
          " file", OUT.stat().st_size)


if __name__ == "__main__":
    main()
