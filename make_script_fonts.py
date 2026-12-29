# -*- coding: utf-8 -*-
"""下载 Noto Sans 各文字系统的 woff2 切片，供 build_app 按“实际用到的字符”内嵌。

不管用户选什么母语、系统装没装对应文字字体，百语匣里这些语言的文字都能显示。
用法：python make_script_fonts.py
"""
import hashlib
import json
import os
import re
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
OUT = os.path.join("fonts", "scripts")

# id -> (Google Fonts 家族名, 中文名, 英文名)
FAMILIES = {
    "deva":   ("Noto Sans Devanagari", "天城文", "Devanagari"),
    "beng":   ("Noto Sans Bengali",    "孟加拉文", "Bengali"),
    "gujr":   ("Noto Sans Gujarati",   "古吉拉特文", "Gujarati"),
    "taml":   ("Noto Sans Tamil",      "泰米尔文", "Tamil"),
    "sinh":   ("Noto Sans Sinhala",    "僧伽罗文", "Sinhala"),
    "thai":   ("Noto Sans Thai",       "泰文", "Thai"),
    "laoo":   ("Noto Sans Lao",        "老挝文", "Lao"),
    "khmr":   ("Noto Sans Khmer",      "高棉文", "Khmer"),
    "mymr":   ("Noto Sans Myanmar",    "缅甸文", "Myanmar"),
    "ethi":   ("Noto Sans Ethiopic",   "阿姆哈拉文", "Ethiopic"),
    "arab":   ("Noto Sans Arabic",     "阿拉伯文", "Arabic"),
    "brai":   ("Noto Sans Symbols 2",  "盲文与符号", "Braille & Symbols"),
    "cyrl":   ("Noto Sans",            "西里尔文", "Cyrillic"),
}


def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=timeout).read()


def main():
    meta = {}
    for fid, (gname, zh, en) in FAMILIES.items():
        d = os.path.join(OUT, fid)
        os.makedirs(d, exist_ok=True)
        css_url = ("https://fonts.googleapis.com/css2?family="
                   + gname.replace(" ", "+") + "&display=swap")
        css = fetch(css_url).decode("utf-8")
        blocks = []
        for m in re.finditer(r"@font-face\s*\{([^}]+)\}", css):
            body = m.group(1)
            u = re.search(r"url\((https://[^)]+)\)", body)
            ur = re.search(r"unicode-range:\s*([^;]+);", body)
            if not u:
                continue
            blocks.append({"url": u.group(1), "range": ur.group(1).strip() if ur else ""})
        out_blocks = []
        for b in blocks:
            fn = hashlib.md5(b["url"].encode()).hexdigest()[:12] + ".woff2"
            fp = os.path.join(d, fn)
            if not os.path.exists(fp) or os.path.getsize(fp) < 100:
                data = fetch(b["url"])
                with open(fp, "wb") as f:
                    f.write(data)
            out_blocks.append({"file": fn, "range": b["range"]})
        meta[fid] = {"zh": zh, "en": en, "fam": "Yuban Script " + fid.capitalize(),
                     "blocks": out_blocks}
        sz = sum(os.path.getsize(os.path.join(d, b["file"])) for b in out_blocks) / 1024
        print("%-6s %-20s %2d 切片 %8.1f KB" % (fid, gname, len(out_blocks), sz), flush=True)
    with open(os.path.join(OUT, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print("写入 fonts/scripts/meta.json")


if __name__ == "__main__":
    main()
