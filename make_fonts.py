# -*- coding: utf-8 -*-
"""下载几套开源中文字体（Google Fonts 切片版 woff2）到 fonts/slices/。

这些字体会按"课程里实际用到的字符"筛选切片后再内嵌进 HTML，
所以这里一次把整套切片存下来，构建时再挑需要的那些。

用法：python make_fonts.py
"""
import json
import os
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}

# id -> (Google Fonts 家族名, 界面上显示的名称, 英文名)
FAMILIES = {
    "wenkai":  ("LXGW WenKai TC", "霞鹜文楷", "LXGW WenKai"),
    "songti":  ("Noto Serif SC",  "思源宋体", "Noto Serif SC"),
    "mashan":  ("Ma Shan Zheng",  "马善政楷书", "Ma Shan Zheng"),
    "kuaile":  ("ZCOOL KuaiLe",   "站酷快乐体", "ZCOOL KuaiLe"),
}

OUT = os.path.join("fonts", "slices")


def fetch(url, timeout=30):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()


def main():
    meta = {}
    for fid, (gname, zh, en) in FAMILIES.items():
        d = os.path.join(OUT, fid)
        os.makedirs(d, exist_ok=True)
        css_url = "https://fonts.googleapis.com/css2?family=" + gname.replace(" ", "+") + "&display=swap"
        css = fetch(css_url).decode("utf-8")
        blocks = []
        for m in re.finditer(r"@font-face\s*\{([^}]+)\}", css):
            body = m.group(1)
            u = re.search(r"url\((https://[^)]+)\)", body)
            ur = re.search(r"unicode-range:\s*([^;]+);", body)
            w = re.search(r"font-weight:\s*([^;]+);", body)
            if not u:
                continue
            blocks.append({"url": u.group(1), "range": ur.group(1).strip() if ur else "",
                           "weight": w.group(1).strip() if w else "400"})
        print("%s: %d 切片" % (fid, len(blocks)), flush=True)

        def grab(i):
            p = os.path.join(d, "%03d.woff2" % i)
            if not os.path.exists(p) or os.path.getsize(p) == 0:
                open(p, "wb").write(fetch(blocks[i]["url"]))
            return i

        with ThreadPoolExecutor(max_workers=8) as ex:
            list(ex.map(grab, range(len(blocks))))

        meta[fid] = {"zh": zh, "en": en, "css": gname, "weight": blocks[0]["weight"] if blocks else "400",
                     "blocks": [{"file": "%03d.woff2" % i, "range": b["range"]} for i, b in enumerate(blocks)]}
        tot = sum(os.path.getsize(os.path.join(d, "%03d.woff2" % i)) for i in range(len(blocks)))
        print("  %s 共 %.1f MB" % (fid, tot / 1048576), flush=True)

    with open(os.path.join(OUT, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print("完成 → fonts/slices/meta.json")


if __name__ == "__main__":
    main()
