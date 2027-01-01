# -*- coding: utf-8 -*-
"""用 DataV 标准省级 / 地级边界生成「历史地图」的细粒度中国底图。

输出 history_cities.json：
  {"w":W,"h":H,
   "cities":[[adcode,name,provShort,cx,cy,path], ...]}
  - adcode/name 为地级（直辖市为区）单元；台湾/香港/澳门各按一个单元处理。
  - provShort 为所属省级简称（京 津 冀 ... 台 港 澳），用于按省批量归属政权。
  - cx, cy 为该单元最大环的投影质心，path 为按投影坐标拼好的 SVG 路径（含所有小岛）。
  - 台湾、香港、澳门、南海诸岛均来自 DataV 标准边界，不含任何外部地图数据。
"""
import json
import math
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".tmp" / "geo" / "datav"
OUT = ROOT / "history_cities.json"

K = 21.0
LON0, LAT0 = 62.0, 58.0
COS = math.cos(math.radians(35.0))
W = round((148.0 - LON0) * COS * K)
H = round((LAT0 - 0.0) * K)
EPS = 0.72
MIN_AREA = 1.6

SHORT = {
    110000: "京", 120000: "津", 130000: "冀", 140000: "晋", 150000: "蒙",
    210000: "辽", 220000: "吉", 230000: "黑", 310000: "沪", 320000: "苏",
    330000: "浙", 340000: "皖", 350000: "闽", 360000: "赣", 370000: "鲁",
    410000: "豫", 420000: "鄂", 430000: "湘", 440000: "粤", 450000: "桂",
    460000: "琼", 500000: "渝", 510000: "川", 520000: "贵", 530000: "云",
    540000: "藏", 610000: "陕", 620000: "甘", 630000: "青", 640000: "宁",
    650000: "新", 710000: "台", 810000: "港", 820000: "澳",
}
SINGLE = {710000, 810000, 820000}


def fetch(code):
    CACHE.mkdir(parents=True, exist_ok=True)
    fp = CACHE / ("%d_full.json" % code)
    if fp.exists() and fp.stat().st_size > 200:
        return json.loads(fp.read_text(encoding="utf-8"))
    url = "https://geo.datav.aliyun.com/areas_v3/bound/%d_full.json" % code
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            raw = urllib.request.urlopen(req, timeout=40).read()
            fp.write_bytes(raw)
            return json.loads(raw.decode("utf-8"))
        except Exception as exc:  # noqa: BLE001
            if attempt == 3:
                raise
            print("  retry", code, str(exc)[:60])
            time.sleep(1.2 + attempt)
    return None


def short_city(n):
    n = (n or "").strip()
    if not n:
        return n
    n = n.replace("特别行政区", "")
    for suf in ("自治州", "自治县", "林区", "地区", "市", "盟", "区", "省", "县"):
        if n.endswith(suf) and len(n) > len(suf):
            n = n[:-len(suf)]
    for eth in ("布依族", "苗族", "侗族", "藏族", "羌族", "彝族", "土家族", "白族", "傣族", "景颇族",
                "傈僳族", "回族", "蒙古族", "蒙古", "哈萨克", "柯尔克孜", "朝鲜族", "黎族"):
        i = n.find(eth)
        if i > 0:
            n = n[:i]
    return n


def proj(lon, lat):
    return ((lon - LON0) * COS * K, (LAT0 - lat) * K)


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
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        best, idx = 0.0, -1
        for k in range(i + 1, j):
            d = _perp(pts[k], pts[i], pts[j])
            if d > best:
                best, idx = d, k
        if best > eps:
            keep[idx] = True
            stack.append((i, idx))
            stack.append((idx, j))
    return [p for p, k in zip(pts, keep) if k]


def area(ring):
    s = 0.0
    for i, (x, y) in enumerate(ring):
        x2, y2 = ring[(i + 1) % len(ring)]
        s += x * y2 - x2 * y
    return abs(s) / 2.0


def clip_ring_lat(ring):
    """粗略裁掉北纬 0° 以南（地图下边界）的部分，避免路径越界。"""
    out = []
    n = len(ring)
    for i in range(n):
        a = ring[i]
        b = ring[(i + 1) % n]
        ina = a[1] >= 0.0
        inb = b[1] >= 0.0
        if ina:
            out.append(a)
        if ina != inb:
            t = (0.0 - a[1]) / (b[1] - a[1])
            out.append((a[0] + t * (b[0] - a[0]), 0.0))
    return out


def geom_to_paths(geom, min_area=MIN_AREA):
    polys = []
    if geom["type"] == "Polygon":
        polys = [geom["coordinates"]]
    elif geom["type"] == "MultiPolygon":
        polys = geom["coordinates"]
    parts = []
    main = None
    main_area = -1.0
    for poly in polys:
        if not poly:
            continue
        outer = poly[0]
        if len(outer) > 1 and tuple(outer[0]) == tuple(outer[-1]):
            outer = outer[:-1]
        pr = [proj(float(lon), float(lat)) for lon, lat in outer]
        pr = clip_ring_lat(pr)
        if len(pr) < 3:
            continue
        ar = area(pr)
        if ar < min_area:
            continue
        pr = dp(pr + [pr[0]], min(EPS, max(0.05, (ar ** 0.5) / 8.0)))
        if len(pr) < 4:
            continue
        path = "M" + " ".join("%.1f %.1f" % p for p in pr[:-1]) + "Z"
        parts.append(path)
        if ar > main_area:
            main_area = ar
            main = pr[:-1]
    if not parts or not main:
        return None
    sx = sum(p[0] for p in main) / len(main)
    sy = sum(p[1] for p in main) / len(main)
    return "".join(parts), round(sx, 1), round(sy, 1)


def main():
    top = fetch(100000)
    provs = []
    for f in top["features"]:
        p = f["properties"]
        raw_code = str(p.get("adcode") or "")
        if not raw_code.isdigit():
            continue
        code = int(raw_code)
        if code == 100000 or code not in SHORT:
            continue
        provs.append((code, p.get("name") or SHORT[code], f))
    provs.sort()
    cities = []
    for code, pname, pf in provs:
        short = SHORT[code]
        if code in SINGLE:
            r = geom_to_paths(pf["geometry"], 0.04)
            if r:
                cities.append([code, short_city(pname), short, r[1], r[2], r[0]])
            continue
        try:
            data = fetch(code)
        except Exception as exc:  # noqa: BLE001
            print("FAIL", code, pname, exc)
            r = geom_to_paths(pf["geometry"])
            if r:
                cities.append([code, pname, short, r[1], r[2], r[0]])
            continue
        feats = []
        for f in data["features"]:
            p = f["properties"]
            g = f.get("geometry")
            if not g:
                continue
            r = geom_to_paths(g)
            if not r:
                continue
            feats.append([int(p.get("adcode") or 0), short_city(p.get("name") or ""), short, r[1], r[2], r[0]])
        if not feats:
            r = geom_to_paths(pf["geometry"])
            if r:
                feats.append([code, short_city(pname), short, r[1], r[2], r[0]])
        cities.extend(feats)
        print("  %s %s -> %d" % (short, pname, len(feats)))
    out = {"w": W, "h": H, "cities": cities}
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("cities", len(cities), "bytes", OUT.stat().st_size)


if __name__ == "__main__":
    main()
