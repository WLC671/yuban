# -*- coding: utf-8 -*-
"""阿伊努语（罗马字 / 片假名）→ 韩文谚文转写：按阿伊努语音位（IPA）对应，交给阿伊努自设声库。

阿伊努语的音位与日语、韩语都不同，不能照搬日语假名读音或韩语汉字音：
  * 元音 5 个：/a i u e o/（u 是 [u]，不是日语式的 [ɯ]，也不是韩语的 ㅡ）
  * 辅音：/p t k c[tʃ] m n r[ɾ] s h w j/；没有浊音对立，没有日语的 つ[tsɯ]
  * 「ト゚ / tu」是 /tu/（ㅌ 无送气对立，按平音读 두），不是日语的 つ（츠）
  * 「シ / si」是 [ɕi]，「チ / ci」是 [tʃi]
  * 音节结构 CV，韵尾只能是 /p t k s m n r/（小写假名 ㇷ゚ ㇰ ㇱ ㇳ ㇴ ㇻ 等）

因此这里先把罗马字（或片假名）还原为阿伊努语音位，再映射到最接近的谚文：
  p→ㅂ（平音，词首不送气）、t→ㄷ、k→ㄱ、c→ㅈ、s→ㅅ、h→ㅎ、m→ㅁ、n→ㄴ、r→ㄹ
  韵尾 p/t/k/s/m/n/r → 收音 ㅂ/ㄷ/ㄱ/ㅅ/ㅁ/ㄴ/ㄹ
  半元音 w/j 与元音拼成 와/웨/위/워、야/예/유/요；元音后的 j 读成 이

只用于 TTS 朗读文本，不改界面与卡片上的片假名、罗马字原文。
"""

# 片假名 → 阿伊努语音位罗马字（教材用片假名记阿伊努语，按阿伊努语读法还原）
_KANA = {
    "ア": "a", "イ": "i", "ウ": "u", "エ": "e", "オ": "o",
    "カ": "ka", "キ": "ki", "ク": "ku", "ケ": "ke", "コ": "ko",
    "サ": "sa", "シ": "si", "ス": "su", "セ": "se", "ソ": "so",
    "タ": "ta", "チ": "ci", "ツ": "tu", "テ": "te", "ト": "to",
    "ナ": "na", "ニ": "ni", "ヌ": "nu", "ネ": "ne", "ノ": "no",
    "ハ": "ha", "ヒ": "hi", "フ": "hu", "ヘ": "he", "ホ": "ho",
    "パ": "pa", "ピ": "pi", "プ": "pu", "ペ": "pe", "ポ": "po",
    "マ": "ma", "ミ": "mi", "ム": "mu", "メ": "me", "モ": "mo",
    "ヤ": "ya", "ユ": "yu", "ヨ": "yo",
    "ラ": "ra", "リ": "ri", "ル": "ru", "レ": "re", "ロ": "ro",
    "ワ": "wa", "ヲ": "o", "ン": "n",
    "ト゚": "tu", "ト゜": "tu", "ツ゚": "tu", "ツ゜": "tu", "ヴ": "u", "ヰ": "i", "ヱ": "e",
    "ァ": "a", "ィ": "i", "ゥ": "u", "ェ": "e", "ォ": "o",
    # 小写假名（韵尾）
    "ㇰ": "k", "ㇱ": "s", "ㇳ": "t", "ㇴ": "n", "ㇵ": "h", "ㇶ": "h",
    "ㇷ": "h", "ㇸ": "h", "ㇹ": "h", "ㇺ": "m", "ㇻ": "r", "ㇼ": "r",
    "ㇽ": "r", "ㇾ": "r", "ㇿ": "r", "ㇷ゚": "p", "ッ": "t", "っ": "t",
}

_VOWEL = {"a": "아", "i": "이", "u": "우", "e": "에", "o": "오"}
_ONSET = {"": "", "p": "ㅂ", "t": "ㄷ", "k": "ㄱ", "c": "ㅈ", "s": "ㅅ",
          "h": "ㅎ", "m": "ㅁ", "n": "ㄴ", "r": "ㄹ"}
_ONSET_ORDER = ["ㄱ", "ㄲ", "ㄴ", "ㄷ", "ㄸ", "ㄹ", "ㅁ", "ㅂ", "ㅃ", "ㅅ",
                "ㅆ", "ㅇ", "ㅈ", "ㅉ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]
# 收音在「初声—中声—终声」索引里的位置
_JONG = {"": 0, "k": 1, "n": 4, "t": 7, "r": 8, "m": 16, "p": 17, "s": 19, "ng": 21}

# 元音（含 w / j 半元音）→ 中声
_V = {
    "a": "아", "i": "이", "u": "우", "e": "에", "o": "오",
    "wa": "와", "wi": "위", "we": "웨", "wo": "워",
    "ya": "야", "yi": "이", "yu": "유", "ye": "예", "yo": "요",
}


def _syl(onset, vowel, coda=""):
    """拼一个谚文音节：onset 为 ㄱ/ㄴ/… 或 ''（ㅇ），vowel 为 a/i/u/e/o/wa…"""
    v = _V.get(vowel)
    if v is None:
        return ""
    c = _ONSET_ORDER.index(onset) if onset else 11
    j = _JONG[coda]
    # 中声在 v 里的位置由 v 本身决定（借 _V 反查）
    jung = _JUNG[v]
    return chr(0xAC00 + c * 588 + jung * 28 + j)


# _V 值 → 中声索引
_JUNG = {"아": 0, "애": 1, "야": 2, "얘": 3, "어": 4, "에": 5, "여": 6, "예": 7,
         "오": 8, "와": 9, "왜": 10, "외": 11, "요": 12, "우": 13, "워": 14,
         "웨": 15, "위": 16, "유": 17, "으": 18, "의": 19, "이": 20}


def _kana_to_roman(text):
    s = str(text or "")
    out, i = [], 0
    while i < len(s):
        if s[i:i + 2] in _KANA:
            out.append(_KANA[s[i:i + 2]])
            i += 2
        elif s[i] in _KANA:
            out.append(_KANA[s[i]])
            i += 1
        elif s[i] == "ー":
            i += 1
        else:
            out.append(" ")
            i += 1
    return "".join(out)


def _parse_onset(cluster):
    """辅音丛拆成 (前一音节的韵尾, 本音节的声母)。"""
    # 二合辅音 ch / sh / ts 作为单辅音（均只出现在音节首）
    if cluster in ("ch", "sh", "ts"):
        return "", {"ch": "c", "sh": "s", "ts": "t"}[cluster]
    if cluster.startswith("ch"):
        return "", "c"
    if cluster.startswith("sh"):
        return "", "s"
    if len(cluster) <= 1:
        return "", cluster
    # 多辅音：前面的作韵尾，最后一个作声母
    return cluster[:-1], cluster[-1]


def roman_to_hangul(text):
    """阿伊努语罗马字 → 谚文近似读音（按 IPA 音位对应）。"""
    s = str(text or "").strip().lower()
    if not s:
        return ""
    s = s.replace("’", "'")
    out, i, n = [], 0, len(s)
    buf = []
    while i < n:
        ch = s[i]
        if ch in " \t\u3000,.;:!?，。！？":
            i += 1
            continue
        if ch == "-":
            i += 1
            continue
        if ch in "aeiouy":
            # 元音（y 在词尾或辅音前表示 j 韵尾 → 이）
            j = i
            if ch == "y":
                # y 在元音前是声母，单独处理
                if i + 1 < n and s[i + 1] in "aeiou":
                    cluster = "".join(buf); buf = []
                    _, onset = _parse_onset(cluster)
                    out.append(_syl("ㅇ", "y" + s[i + 1]))
                    i += 2
                    continue
                # y 在元音后/词尾：读 이
                if out:
                    out.append("이")
                    i += 1
                    continue
                out.append("이"); i += 1; continue
            # 找元音前的辅音丛（可能含 w / y 半元音）
            cluster = "".join(buf); buf = []
            prev_coda, onset_r = _parse_onset(cluster)
            if prev_coda:
                # 挂到上一音节（如果已有音节）
                if out:
                    last = out[-1]
                    code = ord(last[-1])
                    if 0xAC00 <= code <= 0xD7A3 and (code - 0xAC00) % 28 == 0:
                        base = code - (code - 0xAC00) % 28
                        out[-1] = last[:-1] + chr(base + _JONG.get(prev_coda, 0))
                    else:
                        out.append("으")
                else:
                    out.append(_syl("ㅇ", "u", prev_coda))
            vowel = ch
            # 半元音组合：wa/wi/we/wo, ya/yu/ye/yo
            if onset_r == "w":
                vowel = "w" + ch
                onset = "ㅇ"
            elif onset_r == "y":
                vowel = "y" + ch
                onset = "ㅇ"
            else:
                onset = _ONSET.get(onset_r, "")
            if vowel not in _V:
                vowel = ch
            out.append(_syl(onset, vowel))
            i += 1
            continue
        buf.append(ch)
        i += 1
    # 词尾辅音丛
    if buf:
        cluster = "".join(buf)
        prev_coda, last_r = _parse_onset(cluster) if len(cluster) > 1 else ("", cluster)
        coda = prev_coda + last_r
        # 词尾所有辅音都尝试作韵尾（只取第一个可作韵尾的）
        c = coda[0] if coda else ""
        if out:
            last = out[-1]
            code = ord(last[-1])
            if 0xAC00 <= code <= 0xD7A3 and (code - 0xAC00) % 28 == 0 and c in _JONG:
                base = code - (code - 0xAC00) % 28
                out[-1] = last[:-1] + chr(base + _JONG[c])
    return " ".join("".join(out).split())


def katakana_to_hangul(text):
    return roman_to_hangul(_kana_to_roman(text))


def ain_to_hangul(text):
    """兼容入口：片假名或罗马字都可，统一按阿伊努语音位转写。"""
    t = str(text or "")
    if any(ch in _KANA for ch in t):
        return katakana_to_hangul(t)
    return roman_to_hangul(t)


def ain_reading(form, roman, sp=None):
    """阿伊努语卡片朗读文本：优先按罗马字音位（p 字段）转写。

    p 是阿伊努语音位记音（如 sine / tup / ashikne），比片假名更贴近音标；
    片假名只给写法（如「ト゚」看不出词尾 -p），所以词条以 p 为准。
    单元 1/2 的「小写假名」符号卡 p 写作 "-k"、"-p" 这类纯韵尾，本身不能成
    音节，这时回到片假名写法（ク / プ…）按音位读。
    """
    r = str(roman or "").strip().lower()
    if r and not r.startswith("-") and any(c in "aeiou" for c in r):
        return roman_to_hangul(r)
    return katakana_to_hangul(sp or form or "")


if __name__ == "__main__":
    for w in ("sine", "tup", "ashikne", "irankarapte", "pirka", "aynu", "kur",
              "wakka", "chep", "mosir", "chironnup", "pet", "nupuri", "atuy",
              "chup", "sik", "kisar", "char", "arpa", "itak", "apkas", "iwanke ya"):
        print("%-14s -> %s" % (w, roman_to_hangul(w)))
    print("kana:", katakana_to_hangul("シネ"), katakana_to_hangul("ト゚"), katakana_to_hangul("プ"))
