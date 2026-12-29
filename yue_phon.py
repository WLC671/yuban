# -*- coding: utf-8 -*-
"""粤语粤拼（Jyutping）→ 韩文谚文近似转写：交给韩语语音库（ko-KR）朗读。

只用于 TTS 朗读文本，不改变界面/卡片上的粤拼原文。

为什么：粤语没有微软本语音库，伪音用 ko-KR-SunHiNeural。若把粤拼的
单个拉丁字母（如「m」「b」）直接送韩语库，会被读成**字母名**（/eim/、
/bi/），而不是音素 /m/、/p/。解决办法是把粤拼转成**含元音的谚文音节**，
让韩语库读出对应音素。
"""

# 粤拼声母 → 韩文音节（带元音 으/우，让辅音发出音素而非字母名）
INITIAL = {
    "b": "브",   # /p/ 不送气清音（韩语 ㅂ 词首即不送气）
    "p": "프",   # /pʰ/ 送气
    "m": "므",   # /m/
    "f": "프",   # /f/（韩语无 f，用 프 近似）
    "d": "드",   # /t/
    "t": "트",   # /tʰ/
    "n": "느",   # /n/
    "l": "르",   # /l/
    "g": "그",   # /k/
    "k": "크",   # /kʰ/
    "ng": "응",  # /ŋ/
    "h": "흐",   # /h/
    "gw": "궈",  # /kʷ/
    "kw": "쿼",  # /kʷʰ/
    "w": "우",   # /w/
    "z": "즈",   # /ts/
    "c": "츠",   # /tsʰ/
    "s": "스",   # /s/
    "j": "이",   # /j/
}

# 粤拼韵母 → 韩文音节
FINAL = {
    "aa": "아",   # /aː/
    "a": "어",    # /ɐ/
    "e": "에",    # /ɛ/
    "i": "이",    # /i/
    "o": "오",    # /ɔ/
    "u": "우",    # /u/
    "oe": "외",   # /œ/
    "eo": "어",   # /ɵ/
    "yu": "위",   # /y/
    "ai": "아이", # /ɐi/
    "au": "아우", # /ɐu/
    "ou": "오우", # /ou/
    "ei": "에이", # /ei/
    "iu": "이우", # /iu/
    "ui": "우이", # /uy/
    "aai": "아이", # /aːi/
    "aau": "아우", # /aːu/
}

# 优先匹配更长的键（aai/aau 在 ai/au 之前、ng/gw/kw 在 g/k/w 之前）
_INITIAL_KEYS = sorted(INITIAL.keys(), key=len, reverse=True)
_FINAL_KEYS = sorted(FINAL.keys(), key=len, reverse=True)


def yue_to_hangul(text):
    """把粤拼文本转成韩文谚文。

    只处理「纯粤拼拉丁字母 + 声调数字 + 空格/标点」的文本（字母表单元）。
    含汉字等非拉丁字符的词句卡片原样返回，交给韩语库按汉字音朗读。
    """
    s = str(text or "").strip()
    if not s:
        return s
    # 含汉字（CJK 统一表意文字）或非拉丁字母的文本：不做转写，原样返回
    for ch in s:
        o = ord(ch)
        if 0x4E00 <= o <= 0x9FFF or 0x3000 <= o <= 0x30FF or 0xAC00 <= o <= 0xD7AF:
            return s
    out = []
    i, n = 0, len(s)
    while i < n:
        ch = s[i]
        if ch in " 　,，.。!！?？;；:：'’":
            out.append(" ")
            i += 1
            continue
        matched = False
        # 先试声母（含 ng/gw/kw 等多字母）
        for k in _INITIAL_KEYS:
            if s.startswith(k, i):
                out.append(INITIAL[k])
                i += len(k)
                matched = True
                break
        if matched:
            continue
        # 再试韵母（含 aai/aau/aa 等多字母）
        for k in _FINAL_KEYS:
            if s.startswith(k, i):
                out.append(FINAL[k])
                i += len(k)
                matched = True
                break
        if matched:
            continue
        # 无法识别（如声调数字）：原样保留一个字符
        out.append(ch)
        i += 1
    res = "".join(out).strip()
    # 去掉多余空格
    res = " ".join(p for p in res.split() if p)
    return res or str(text or "")


if __name__ == "__main__":
    for w in ["b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "ng", "h",
              "gw", "kw", "w", "z", "c", "s", "j",
              "aa", "a", "e", "i", "o", "u", "oe", "eo", "yu",
              "ai", "au", "ou", "ei", "iu", "ui", "aai", "aau"]:
        print("%-4s -> %s" % (w, yue_to_hangul(w)))
