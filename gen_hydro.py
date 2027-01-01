# -*- coding: utf-8 -*-
"""生成历史地图的「山川水系 · 沧海桑田」数据。

数据来源：
  - Natural Earth 10m rivers / lakes（公有领域）→ 现代河网与湖泊骨架；
  - 先秦—近现代的黄河故道、古湖沼、古海岸线为按史书记载手绘的示意多边形/折线
    （禹贡故道、王景故道、北宋北流、夺淮故道、1855 铜瓦厢改道；云梦泽、巨野泽、
     大陆泽、雷夏泽、荥泽、孟诸泽；渤海湾、长江口—苏北、珠江口、台江内海）。
  - 每条要素带 a（出现年）/ v（消失年），前端按当前朝代年份开关，即「沧海桑田」。

输出 history_hydro.json，全部坐标为与本应用地图一致的投影坐标（SVG viewBox 1479×1218）。
"""
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "history_hydro.json"

K = 21.0
LON0, LAT0 = 62.0, 58.0
COS = math.cos(math.radians(35.0))
EPS_LINE = 0.55
EPS_POLY = 0.55
MIN_LAKE_AREA = 1.0
BBOX = (60.5, -2.0, 149.0, 59.5)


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


def line_path(pts):
    if len(pts) < 2:
        return ""
    return "M" + " ".join("%.1f %.1f" % proj(lon, lat) for lon, lat in pts)


def poly_path(ring):
    if len(ring) < 3:
        return ""
    pr = [proj(lon, lat) for lon, lat in ring]
    pr = dp(pr + [pr[0]], EPS_POLY)
    if len(pr) < 4:
        return ""
    return "M" + " ".join("%.1f %.1f" % p for p in pr[:-1]) + "Z"


def blob(cx, cy, rx, ry, n=16, seed=1):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 0.82 + rnd.random() * 0.36
        pts.append((cx + math.cos(t) * rx * k, cy + math.sin(t) * ry * k))
    return pts


def bbox_hit(pts):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return not (max(xs) < BBOX[0] or min(xs) > BBOX[2] or max(ys) < BBOX[1] or min(ys) > BBOX[3])


def geoms(g):
    if not g:
        return []
    t = g["type"]
    if t == "LineString":
        return [g["coordinates"]]
    if t == "MultiLineString":
        return g["coordinates"]
    if t == "Polygon":
        return [g["coordinates"][0]]
    if t == "MultiPolygon":
        return [p[0] for p in g["coordinates"]]
    return []


RIVERS = []


def add_line(ring, rank, a=None, v=None):
    if len(ring) < 2 or not bbox_hit(ring):
        return
    d = line_path(ring)
    if d:
        RIVERS.append({"k": rank, "a": a, "v": v, "d": d})


def base_rivers():
    r = json.load(open(ROOT / ".tmp/geo/ne_10m_rivers.geojson", encoding="utf-8"))
    for f in r["features"]:
        p = f["properties"]
        rk = p.get("scalerank")
        if rk is None or rk > 7:
            continue
        name = (p.get("name") or "")
        # 黄河干流另按历代故道手绘，避免现代河道同时叠出
        if name == "Huang":
            continue
        for line in geoms(f.get("geometry")):
            if len(line) < 2 or not bbox_hit(line):
                continue
            pr = [proj(lon, lat) for lon, lat in line]
            if len(pr) < 2:
                continue
            # 先投影简化，再转回经纬度写路径（简化在像素域更准）
            simp = dp(pr, EPS_LINE)
            if len(simp) < 2:
                continue
            RIVERS.append({"k": int(rk), "a": None, "v": None,
                           "d": "M" + " ".join("%.1f %.1f" % q for q in simp)})


# 手绘黄河历代故道（经纬度，粗略示意）
HUANG = {
    # 禹贡故道：郑州—浚县—濮阳—馆陶—巨鹿—深州—沧州—天津入渤海
    "yugong": ([(113.55, 34.95), (113.95, 35.25), (114.5, 35.55), (115.05, 35.72), (115.45, 36.35),
                (115.45, 36.95), (115.25, 37.35), (115.65, 37.95), (116.35, 38.25), (117.05, 38.55),
                (117.35, 38.95), (117.55, 39.05)], None, 11),
    # 王景故道：濮阳—聊城—济南北—滨州—利津入渤海
    "wangjing": ([(115.05, 35.72), (115.55, 36.1), (116.05, 36.45), (116.65, 36.75), (117.15, 36.95),
                  (117.65, 37.2), (118.05, 37.45), (118.35, 37.7)], 11, 1048),
    # 北宋北流：濮阳—大名—德州—沧州—天津入渤海
    "beiliu": ([(115.05, 35.72), (115.35, 36.25), (115.55, 36.85), (116.05, 37.35), (116.45, 37.95),
               (116.95, 38.35), (117.35, 38.9), (117.55, 39.0)], 1048, 1194),
    # 夺淮故道：开封—商丘—徐州—宿州—泗县—淮安—云梯关入黄海
    "duohuai": ([(114.35, 34.8), (114.85, 34.72), (115.55, 34.45), (116.3, 34.25), (116.95, 34.05),
                 (117.45, 33.85), (117.85, 33.55), (118.35, 33.45), (118.85, 33.5), (119.25, 33.65),
                 (119.75, 33.9), (120.25, 34.15)], 1194, 1855),
    # 1855 铜瓦厢改道至今：兰考—东明—鄄城—梁山—聊城—德州—惠民—滨州—东营—入渤海
    "modern": ([(114.4, 34.82), (114.9, 34.95), (115.2, 35.3), (115.55, 35.65), (115.95, 35.9),
                (116.35, 36.35), (116.75, 36.7), (117.15, 37.0), (117.55, 37.35), (118.05, 37.55),
                (118.45, 37.75), (118.85, 37.85), (119.2, 37.9)], 1855, None),
    # 济水：荥阳—原阳—封丘—菏泽—巨野—曲阜西—济南—淄博北入海
    "ji": ([(113.4, 34.9), (113.95, 35.05), (114.45, 35.2), (115.1, 35.4), (115.75, 35.55), (116.35, 35.85),
            (116.85, 36.35), (117.0, 36.7), (117.35, 36.9), (117.85, 37.05), (118.3, 37.15)], None, 1128),
}
HUANG_RANK = {"yugong": 1, "wangjing": 1, "beiliu": 1, "duohuai": 1, "modern": 1, "ji": 2}

LAKES = []
PALEO = []


def add_lake_poly(ring, name, rank, a=None, v=None, x=None, y=None, label=None):
    d = poly_path(ring)
    if not d:
        return
    if x is None:
        x, y = proj(sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring))
    LAKES.append({"n": name, "k": rank, "a": a, "v": v, "x": round(x, 1), "y": round(y, 1),
                  "d": d, "lb": label})


def base_lakes():
    l = json.load(open(ROOT / ".tmp/geo/ne_10m_lakes.geojson", encoding="utf-8"))
    for f in l["features"]:
        p = f["properties"]
        rk = p.get("scalerank")
        if rk is None or rk > 5:
            continue
        name = p.get("name") or ""
        g = f.get("geometry")
        if not g:
            continue
        rings = geoms(g)
        if not rings:
            continue
        r0 = rings[0]
        if not bbox_hit(r0):
            continue
        pr = [proj(lon, lat) for lon, lat in r0]
        if area(pr) < MIN_LAKE_AREA:
            # 仍想保留的著名小湖
            if name not in ("Dian Chi", "Er Hai", "Juyan Hai", "Bosten Hu"):
                continue
        a = v = None
        lb = None
        if name == "Hongze Hu":
            a, lb = 1194, "洪泽"
        elif name in ("Weishan Hu",):
            a, lb = 1560, "微山湖"
        elif name == "Lop Nur":
            v, lb = 1972, "蒲昌海·罗布泊"
        elif name == "Tai Hu":
            lb = "太湖"
        elif name == "Poyang Hu":
            lb = "彭蠡·鄱阳"
        elif name == "Dongting Hu":
            lb = "洞庭"
        elif name == "Chao Hu":
            lb = "巢湖"
        elif name == "Qinghai Hu":
            lb = "青海"
        elif name == "Dian Chi":
            lb = "滇池"
        elif name == "Er Hai":
            lb = "洱海"
        elif name == "Lake Baikal":
            lb = "北海（贝加尔）"
        elif name == "Bosten Hu":
            lb = "博斯腾湖"
        elif name == "Issyk-Kul":
            lb = "热海（伊塞克）"
        elif name == "Lake Balkhash":
            lb = "夷播海（巴尔喀什）"
        elif name == "Lake Zaysan":
            lb = "斋桑泊"
        elif name == "Juyan Hai":
            lb = "居延泽"
        elif name == "Hulun Nuur":
            lb = "呼伦湖"
        elif name == "Lake Khanka":
            lb = "兴凯湖"
        add_lake_poly(r0, name, int(rk), a, v, label=lb)


def ancient_lakes():
    # 名称, 中心经度, 中心纬度, 半径经/纬, a, v, 标签
    items = [
        ("Yunmeng", 112.95, 30.2, 0.85, 0.55, None, 317, "云梦泽", 17),
        ("Juye", 116.02, 35.45, 0.36, 0.24, None, 1280, "巨野泽", 18),
        ("Liangshan", 116.0, 35.78, 0.3, 0.2, 900, 1280, "梁山泊", 19),
        ("Dalu", 114.85, 37.25, 0.3, 0.28, None, 1300, "大陆泽", 20),
        ("Leixia", 115.65, 35.33, 0.22, 0.15, None, 700, "雷夏泽", 21),
        ("Yingze", 113.55, 34.9, 0.26, 0.1, None, -300, "荥泽", 22),
        ("Mengzhu", 116.1, 34.55, 0.38, 0.15, None, -200, "孟诸泽", 23),
        ("Juyan", 101.1, 42.0, 0.3, 0.15, None, None, "居延泽", 24),
    ]
    for (_, cx, cy, rx, ry, a, v, label, seed) in items:
        ring = blob(cx, cy, rx, ry, 16, seed)
        add_lake_poly(ring, label, 2, a, v, label=label)


def paleo_seas():
    # 古海岸：把「今为陆地、古为海」的沿海低地按海色盖回去
    def add(name, ring, a=None, v=None, label=None, lx=None, ly=None):
        d = poly_path(ring)
        if d:
            PALEO.append({"n": name, "a": a, "v": v, "d": d,
                          "lb": label, "x": lx, "y": ly})

    # 渤海湾西岸：先秦—东汉（更宽）
    add("Bohai early", [(117.15, 39.05), (117.55, 38.95), (117.95, 38.55), (118.3, 38.0), (118.5, 37.55),
                        (118.9, 37.35), (119.05, 37.6), (118.8, 37.85), (118.45, 38.2), (118.15, 38.55),
                        (117.75, 38.95), (117.45, 39.1)], None, 220)
    # 渤海西岸：东汉—清（新淤陆，较窄）
    add("Bohai mid", [(117.3, 39.0), (117.65, 38.9), (117.95, 38.5), (118.2, 38.05), (118.45, 37.7),
                      (118.75, 37.55), (118.9, 37.75), (118.65, 37.95), (118.4, 38.25), (118.1, 38.6),
                      (117.8, 38.95), (117.55, 39.05)], 220, 1855)
    # 现代黄河三角洲：1855 年以前是海
    add("Yellow delta", [(118.4, 37.55), (118.65, 37.95), (118.95, 38.05), (119.35, 38.0), (119.55, 37.85),
                         (119.45, 37.55), (119.2, 37.38), (118.95, 37.25), (118.7, 37.3), (118.5, 37.4)],
        1855, None, "古黄河口", 119.15, 37.7)
    # 苏北—长江口（先秦—东汉，最大）
    add("Jiangsu early", [(119.9, 33.95), (120.25, 33.55), (120.55, 33.2), (120.8, 32.85), (120.68, 32.5),
                         (120.1, 32.35), (119.75, 32.25), (119.45, 32.2), (119.55, 31.95), (120.15, 31.85),
                         (120.75, 31.75), (121.45, 31.85), (121.7, 32.05), (121.45, 32.35), (121.2, 32.65),
                         (121.05, 32.95), (120.9, 33.25), (120.65, 33.55), (120.45, 33.85), (120.2, 34.2)],
        None, 220)
    add("Shanghai early", [(120.55, 31.85), (121.0, 31.72), (121.4, 31.95), (121.85, 31.78), (121.98, 31.45),
                           (121.92, 31.0), (121.75, 30.82), (121.3, 30.82), (120.95, 31.0), (120.8, 31.35),
                           (120.75, 31.65)], None, 220)
    # 苏北—长江口（东汉—清，淤涨后缩小）
    add("Jiangsu mid", [(120.25, 33.9), (120.55, 33.55), (120.82, 33.2), (121.0, 32.85), (120.95, 32.5),
                        (120.72, 32.35), (121.0, 32.25), (121.45, 32.2), (121.65, 32.1), (121.5, 32.45),
                        (121.3, 32.75), (121.12, 33.05), (120.92, 33.35), (120.7, 33.65), (120.5, 33.95)],
        220, 1855)
    add("Shanghai mid", [(121.2, 31.75), (121.65, 31.7), (121.88, 31.5), (121.9, 31.15), (121.8, 30.92),
                         (121.45, 30.95), (121.28, 31.2), (121.2, 31.5)], 220, 1855, "古长江口", 121.55, 31.45)
    # 珠江三角洲：先秦—宋为海，宋—清缩小
    add("Pearl early", [(113.05, 23.2), (113.35, 23.12), (113.6, 22.95), (113.72, 22.7), (113.62, 22.38),
                        (113.42, 22.18), (113.12, 22.12), (112.9, 22.35), (112.82, 22.75), (112.86, 23.05)],
        None, 1128, "古珠江口", 113.2, 22.62)
    add("Pearl mid", [(113.38, 22.85), (113.62, 22.72), (113.68, 22.45), (113.55, 22.2), (113.3, 22.18),
                      (113.18, 22.38), (113.22, 22.65)], 1128, 1855)
    # 台南台江内海：1823 年淤平
    add("Taijiang", [(120.02, 23.15), (120.3, 23.15), (120.25, 22.98), (120.16, 22.9), (120.0, 22.96)],
        None, 1823)


LABELS = []


def add_label(zh, kind, lon, lat, rot=0, a=None, v=None):
    x, y = proj(lon, lat)
    LABELS.append([zh, kind, round(x, 1), round(y, 1), rot, a, v])


def labels():
    river_labels = [
        ("黄 河", "trunk", 108.35, 40.78, 4, None, None),
        ("黄 河", "trunk", 110.6, 34.7, -70, None, None),
        ("长 江", "trunk", 107.65, 30.15, -24, None, None),
        ("长 江", "trunk", 117.15, 30.58, -22, None, None),
        ("淮 水", "trunk", 116.05, 32.52, -8, None, None),
        ("渭 水", "river", 107.55, 34.34, -5, None, None),
        ("汉 水", "river", 111.15, 32.58, 22, None, None),
        ("汾 水", "river", 111.82, 36.75, -62, None, None),
        ("珠 江", "river", 111.15, 23.42, 10, None, None),
        ("湘 水", "river", 112.78, 27.35, -72, None, None),
        ("赣 江", "river", 115.25, 27.55, -65, None, None),
        ("辽 河", "river", 122.75, 41.85, -58, None, None),
        ("松花江", "river", 128.15, 46.12, -15, None, None),
        ("黑龙江", "river", 127.15, 50.85, 38, None, None),
        ("塔里木河", "river", 83.65, 41.08, -5, None, None),
        ("伊犁河", "river", 79.25, 43.92, -8, None, None),
        ("雅鲁藏布江", "river", 90.25, 29.28, -4, None, None),
        ("澜沧江", "river", 99.28, 25.25, 76, None, None),
        ("怒 江", "river", 98.85, 26.55, 78, None, None),
        ("岷 江", "river", 104.18, 29.05, 47, None, None),
        ("嘉陵江", "river", 105.88, 31.55, 66, None, None),
        ("乌 江", "river", 107.88, 27.62, -40, None, None),
        ("钱塘江", "river", 118.92, 29.64, 26, None, None),
        ("闽 江", "river", 118.35, 26.46, 34, None, None),
        ("沅 水", "river", 110.22, 27.52, -48, None, None),
        ("大渡河", "river", 102.62, 29.28, -8, None, None),
        ("鸭绿江", "river", 126.35, 41.48, -34, None, None),
        ("乌苏里江", "river", 134.15, 46.95, -66, None, None),
        ("额尔齐斯河", "river", 87.15, 47.58, 22, None, None),
        ("锡尔河", "river", 67.45, 43.45, 46, None, None),
        ("阿姆河", "river", 66.9, 37.3, 16, None, None),
        ("恒 河", "river", 81.5, 25.5, -20, None, None),
        ("湄公河", "river", 104.5, 15.5, -70, None, None),
        ("红 河", "river", 103.8, 21.5, 70, None, None),
        ("汉 江", "river", 127.3, 37.5, -55, None, None),
        # 历代黄河故道
        ("河水（禹贡故道）", "trunk", 115.65, 37.35, -48, None, 11),
        ("黄 河（王景故道）", "trunk", 116.55, 36.62, -26, 11, 1048),
        ("黄 河（北宋北流）", "trunk", 116.05, 37.55, -50, 1048, 1194),
        ("黄 河（夺淮故道）", "trunk", 117.55, 34.18, 22, 1194, 1855),
        ("黄 河", "trunk", 116.35, 36.28, -28, 1855, None),
        ("济 水", "river", 117.35, 36.85, -25, None, 1128),
    ]
    for z in river_labels:
        add_label(*z)
    lake_labels = [
        ("洞庭", "lake", 112.78, 29.15, 0, None, None),
        ("彭蠡·鄱阳", "lake", 116.32, 29.18, 0, None, None),
        ("太湖", "lake", 120.22, 31.22, 0, None, None),
        ("巢湖", "lake", 117.58, 31.56, 0, None, None),
        ("青海", "lake", 100.18, 36.88, 0, None, None),
        ("滇池", "lake", 102.68, 24.82, 0, None, None),
        ("北海（贝加尔）", "lake", 107.85, 53.45, -48, None, None),
        ("蒲昌海·罗布泊", "lake", 90.48, 40.08, 0, None, None),
        ("博斯腾湖", "lake", 87.05, 41.97, 0, None, None),
        ("热海（伊塞克）", "lake", 77.22, 42.39, 0, None, None),
        ("夷播海（巴尔喀什）", "lake", 75.95, 46.05, -18, None, None),
        ("斋桑泊", "lake", 83.75, 48.05, -20, None, None),
        ("居延泽", "lake", 101.25, 42.27, 0, None, None),
        ("洪泽", "lake", 118.52, 33.32, 0, 1194, None),
        ("巨野泽", "lake", 116.08, 35.62, 0, None, 1280),
        ("梁山泊", "lake", 116.08, 35.9, 0, 900, 1280),
        ("云梦泽", "lake", 112.98, 30.18, 0, None, 317),
        ("大陆泽", "lake", 114.85, 37.35, 0, None, 1300),
        ("雷夏泽", "lake", 115.65, 35.42, 0, None, 700),
        ("荥泽", "lake", 113.55, 34.98, 0, None, -300),
        ("孟诸泽", "lake", 116.1, 34.6, 0, None, -200),
    ]
    for z in lake_labels:
        add_label(*z)
    geo_labels = [
        ("秦岭", "range", 107.4, 33.62, -2), ("大巴山", "range", 109.6, 31.75, 14),
        ("太行山", "range", 113.4, 35.95, -62), ("燕山", "range", 119.0, 40.55, -4),
        ("阴山", "range", 109.3, 41.3, 0), ("贺兰山", "range", 105.72, 38.85, -78),
        ("祁连山", "range", 97.9, 38.55, 16), ("天山", "range", 80.5, 42.3, -4),
        ("昆仑山", "range", 86.5, 36.1, 0), ("南岭", "range", 112.4, 25.15, -2),
        ("武夷山", "range", 117.95, 27.8, -42), ("大兴安岭", "range", 121.2, 47.5, -72),
        ("长白山", "range", 128.05, 41.92, -36), ("岷山", "range", 103.52, 32.85, -52),
        ("大别山", "range", 115.45, 31.15, 24), ("陇山", "range", 106.28, 35.55, 66),
        ("巫山", "range", 109.95, 30.85, 62), ("葱岭", "range", 73.9, 38.6, -76),
        ("燕然山", "range", 100.3, 47.3, -18), ("外兴安岭", "range", 129.0, 55.15, -6),
        ("阿尔泰山", "range", 89.6, 48.35, 36), ("喜马拉雅山", "range", 86.2, 28.05, 14),
        ("横断山", "range", 99.6, 29.4, 78), ("武陵山", "range", 109.45, 28.85, -51),
        ("吕梁山", "range", 111.15, 37.85, -74), ("中条山", "range", 111.42, 35.22, -24),
        ("泰山", "range", 117.35, 36.2, 0), ("伏牛山", "range", 111.88, 33.68, 22),
        ("恒山", "range", 113.85, 39.48, -14), ("罗霄山", "range", 114.05, 26.85, -70),
        ("大 漠", "desert", 106.5, 43.9, -6), ("塔克拉玛干", "desert", 83.0, 39.2, 0),
    ]
    for zh, kind, lon, lat, rot in geo_labels:
        add_label(zh, kind, lon, lat, rot)


def main():
    base_rivers()
    for key, (pts, a, v) in HUANG.items():
        add_line(pts, HUANG_RANK[key], a, v)
    base_lakes()
    ancient_lakes()
    paleo_seas()
    labels()
    data = {"rivers": RIVERS, "lakes": LAKES, "paleo": PALEO, "labels": LABELS}
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("rivers", len(RIVERS), "lakes", len(LAKES), "paleo", len(PALEO), "labels", len(LABELS),
          "bytes", OUT.stat().st_size)


if __name__ == "__main__":
    main()
