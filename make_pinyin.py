# -*- coding: utf-8 -*-
"""把 kMandarin.txt（Unicode 汉字普通话读音，mozillazg/pinyin-data）整理成
「全部读音汇总」表：按声母分组，每个不带调音节列出四个声调，各配一个范字。

输出 pinyin_chart.json：
  {count: 音节数, groups: [{initial, rows: [{y: 不带调音节, s: [四声带调音节], c: [四个范字]}]}]}

范字优先取 GB2312 一级字（按拼音排序，越靠前越常用），找不到再用二级字。
数据文件默认读 .tmp/pinyin.txt（下载命令见文件末尾注释）。
"""
import json
import re
import unicodedata

TONE_MARKS = {"\u0304": 1, "\u0301": 2, "\u030c": 3, "\u0300": 4}
MARK_OF = {1: "\u0304", 2: "\u0301", 3: "\u030c", 4: "\u0300"}


def strip_tone(s):
    """'qiū' -> ('qiu', 1)。"""
    d = unicodedata.normalize("NFD", s)
    tone = 0
    out = []
    for ch in d:
        if ch in TONE_MARKS:
            tone = TONE_MARKS[ch]
        elif ch == "\u0308":          # 分音符：把前面的 u 记成 v，ü 就不会和 u 撞音
            if out and out[-1] == "u":
                out[-1] = "v"
        elif unicodedata.combining(ch):
            continue
        else:
            out.append(ch)
    base = "".join(out).replace("u:", "v").replace("ü", "v").lower()
    return base, tone


def add_tone(base, tone):
    """给不带调音节标上调号（a/o/e 优先，iu 标 u、ui 标 i）。base 用 v 表示 ü。"""
    s = base.replace("v", "ü")
    if tone not in MARK_OF:
        return s
    pos = -1
    for ch in ("a", "o", "e"):
        if ch in s:
            pos = s.index(ch)
            break
    if pos < 0:
        for i in range(len(s) - 1, -1, -1):
            if s[i] in "iuü":
                pos = i
                break
    if pos < 0:
        return s
    # 组合字符加在韵母字母上；ü 的变音符号被调号取代是汉语拼音惯例（ǖǘǚǜ），这里保留 ü 加调号
    return unicodedata.normalize("NFC", s[:pos] + s[pos] + MARK_OF[tone] + s[pos + 1:])


def gb_chars():
    out = []
    for hi in range(0xB0, 0xD8):
        for lo in range(0xA1, 0xFF):
            if hi == 0xD7 and lo > 0xF9:
                break
            try:
                out.append(bytes([hi, lo]).decode("gb2312"))
            except UnicodeDecodeError:
                continue
    return out


# 多音字只取一个主读音：常用字如果同时有多个声调，优先这个表里的（避免"行 xíng"配到 háng）
def main():
    rank = {}
    for i, c in enumerate(gb_chars()):
        rank.setdefault(c, i)

    cands = {}   # (base, tone) -> [(rank, char)]
    anyc = {}    # (base, tone) -> char
    for line in open(".tmp/pinyin.txt", encoding="utf-8"):
        m = re.match(r"U\+([0-9A-F]+):\s+([^\s#]+)", line)
        if not m:
            continue
        ch = chr(int(m.group(1), 16))
        if not (0x4E00 <= ord(ch) <= 0x9FFF):
            continue
        for reading in m.group(2).split(","):
            base, tone = strip_tone(reading)
            if not base or not re.fullmatch(r"[a-z]+", base) or tone == 0:
                continue
            anyc.setdefault((base, tone), ch)
            if ch in rank:
                cands.setdefault((base, tone), []).append((rank[ch], ch))

    def pick(base, tone):
        lst = cands.get((base, tone))
        if lst:
            return sorted(lst)[0][1]
        return anyc.get((base, tone), "")

    # 3.4：只保留合乎普通话拼音的音节（声母 + 合法韵母），避免 kMandarin 里混进的怪音节（如 tunwa）进表
    INITIALS = ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h",
                "j", "q", "x", "r", "z", "c", "s", "y", "w"]
    FINALS = set("""a o e i u v ai ei ui ao ou iu ie ve er an en in un vn ang eng ing ong
        ia iao ian iang iong ua uai uan uang uo ue ueng""".split())
    SPECIAL = {"m", "ng", "n", "hm", "hng", "ê"}     # 叹词/拟声词的成音节写法

    def valid_syllable(base):
        if base in SPECIAL:
            return True
        for ini in INITIALS:
            if base.startswith(ini) and base[len(ini):] in FINALS:
                return True
        return base in FINALS or base in ("yo", "lo", "me", "ne", "dei", "kei", "ei", "o", "e")

    bases = sorted({b for (b, t) in anyc if valid_syllable(b)})
    groups = {}
    for base in bases:
        chars = [pick(base, t) for t in (1, 2, 3, 4)]
        if all(c == "" for c in chars):
            continue
        m = re.match(r"(zh|ch|sh|b|p|m|f|d|t|n|l|g|k|h|j|q|x|r|z|c|s|y|w)", base)
        ini = m.group(1) if m else ""
        groups.setdefault(ini, []).append({
            "y": base,
            "s": [add_tone(base, t) for t in (1, 2, 3, 4)],
            "c": chars,
        })
    order = ["", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h",
             "j", "q", "x", "zh", "ch", "sh", "r", "z", "c", "s", "y", "w"]
    out = [{"initial": k, "rows": sorted(groups[k], key=lambda r: r["y"])}
           for k in order if k in groups]
    total = sum(len(g["rows"]) for g in out)
    with open("pinyin_chart.json", "w", encoding="utf-8") as f:
        json.dump({"count": total, "groups": out}, f, ensure_ascii=False)
    print("音节 %d 组, 行数 %d, 文件 %.0f KB"
          % (len(out), total, len(open("pinyin_chart.json", "rb").read()) / 1024))
    # 抽查
    for g in out:
        if g["initial"] == "b" and len(g["rows"]) > 2:
            print("b:", g["rows"][2])
        if g["initial"] == "zh":
            print("zh:", g["rows"][0])


if __name__ == "__main__":
    main()
