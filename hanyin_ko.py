# -*- coding: utf-8 -*-
"""汉音汉语（唐代中古音）→ 韩文谚文近似转写：交给韩语声库朗读。

卡片上的 p 是 Baxter（1992）中古音拟音；这里按「声母 + 韵母 + 韵尾」逐音节
转成谚文，再由韩语神经声库读出，接近唐代读书音在韩语里的听感：

  * 全清（帮 p / 端 t / 见 k …）→ 平音 ㅂ / ㄷ / ㄱ
  * 次清（滂 ph / 透 th / 溪 kh …）→ 送气 ㅍ / ㅌ / ㅋ
  * 全浊（并 b / 定 d / 群 g …）→ 紧音 ㅃ / ㄸ / ㄲ
  * 鼻音、边音、擦音按发音部位对应 ㅁ / ㄴ / ㄹ / ㅅ / ㅎ
  * 入声 -p / -t / -k 与 -m / -n / -ng 保留为收音 ㅂ / ㄷ / ㄱ / ㅁ / ㄴ / ㅇ
  * 上声 X、去声 H 只作调类标记，韩语声库用句调近似，不另造音节

只用于 TTS 朗读文本，不改卡片上显示的汉字与拟音。
"""

# 声母（按 Baxter 拼写，长前缀优先）
_INIT = [
    ("tsyh", "ㅊ"), ("tsh", "ㅊ"), ("dzy", "ㅉ"), ("tsy", "ㅈ"),
    ("dr", "ㄸ"), ("tr", "ㄷ"), ("nr", "ㄴ"), ("ny", "ㄴ"),
    ("sy", "ㅅ"), ("ng", "ㅇ"), ("kh", "ㅋ"), ("ph", "ㅍ"),
    ("th", "ㅌ"), ("ts", "ㅈ"), ("dz", "ㅉ"), ("p", "ㅂ"),
    ("b", "ㅃ"), ("m", "ㅁ"), ("t", "ㄷ"), ("d", "ㄸ"),
    ("n", "ㄴ"), ("l", "ㄹ"), ("k", "ㄱ"), ("g", "ㄲ"),
    ("x", "ㅎ"), ("h", "ㅎ"), ("z", "ㅅ"), ("s", "ㅅ"),
    ("y", "ㅇ"), ("ʔ", "ㅇ"),
]

# 韵母（去掉声调 X / H 后）→ 以 ㅇ 起头的谚文；多音节写作多个谚文
_FINAL = {
    "a": "아", "ae": "애", "aek": "액", "aen": "앤", "aeng": "앵",
    "am": "암", "an": "안", "ang": "앙", "aw": "아우",
    "e": "에", "eat": "앳", "ej": "에이", "en": "엔", "eng": "엥", "ew": "에우",
    "i": "이", "ij": "이", "im": "임", "in": "인", "ip": "입", "it": "잇",
    "jae": "애", "jaeng": "앵", "je": "에", "jen": "언", "jeng": "엥",
    "jij": "이", "jit": "잇",
    "jo": "어", "jon": "언", "jowk": "욱", "jowng": "웅",
    "ju": "우", "jun": "운", "jut": "울", "juw": "우", "juwk": "욱",
    "o": "어", "oj": "애", "ok": "억", "rean": "안",
    "u": "우", "uw": "우", "uwk": "욱",
    "wa": "와", "wae": "와", "waeng": "앵", "wan": "완", "wen": "엔",
    "wij": "위", "woj": "외", "yik": "익",
}

_INIT_ORDER = ["ㄱ", "ㄲ", "ㄴ", "ㄷ", "ㄸ", "ㄹ", "ㅁ", "ㅂ", "ㅃ", "ㅅ",
               "ㅆ", "ㅇ", "ㅈ", "ㅉ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]


def _combine(lead, hangul):
    """把韵母首音节（以 ㅇ 为初声）换成 lead；后续音节原样保留。"""
    code = ord(hangul[0])
    if not (0xAC00 <= code <= 0xD7A3):
        return hangul
    li = _INIT_ORDER.index(lead)
    first = chr(0xAC00 + li * 588 + (code - 0xAC00) % 588)
    return first + hangul[1:]


def one_syllable(baxter):
    """一个 Baxter 音节 → 谚文；无法识别时返回空串。"""
    s = str(baxter or "").strip()
    if not s:
        return ""
    base = s[:-1] if s[-1] in "XH" else s
    lead = None
    for ini, jamo in _INIT:
        if base.startswith(ini) and len(base) > len(ini):
            lead, rest = jamo, base[len(ini):]
            break
    if lead is None:
        return ""
    # y / w 开头的喻母、云母：y 后没有韵母时按 ㅇ 处理
    tail = _FINAL.get(rest)
    if tail is None:
        return ""
    return _combine(lead, tail)


def baxter_to_hangul(text):
    """Baxter 拟音串（音节间用空格分隔）→ 韩文谚文朗读文本（连写，不加停顿）。"""
    out = []
    for tok in str(text or "").split():
        h = one_syllable(tok)
        if h:
            out.append(h)
    return "".join(out)


# 声母 / 韵目代表字本身的汉音（Baxter）。单元 1 的字母卡只写单个声母（p、ph、
# 并 b…），要读出来的得是这个字的中古音：帮 pang、滂 phang、并 bengX…
_CHAR_BAXTER = {
    "帮": "pang", "滂": "phang", "并": "bjengX", "明": "mjaeng",
    "端": "twan", "透": "thuwH", "定": "dengH", "泥": "nej",
    "来": "loj", "见": "kenH",
    "歌": "ka", "麻": "mae", "之": "tsyi", "模": "mu", "寒": "han",
    "唐": "dang", "平": "bjaeng", "上": "dzyangX", "去": "khjoH", "入": "nyip",
}


def ltc_reading(form, p):
    """汉音汉语卡片朗读文本：按中古音拟音 p（Baxter）转谚文。

    多音节词（p 为空格分隔的 Baxter）直接逐音节转写；单元 1 的声母卡 p 只是
    单个声母（p / ph / b…），按该字母代表字的中古音读（帮 pang → 방）。
    """
    h = baxter_to_hangul(p)
    if h:
        return h
    f = str(form or "").strip()
    if f in _CHAR_BAXTER:
        return baxter_to_hangul(_CHAR_BAXTER[f])
    return ""


if __name__ == "__main__":
    for t in ("p", "ph", "b", "m", "t", "th", "d", "n", "l", "k"):
        pass
    for t in ("pang", "phang", "bengX", "mjaeng", "twan", "thuwH", "dengH",
              "nej", "loj", "kenH", "ka", "mae", "tsyi", "mu", "han", "dang",
              "bjaeng", "dzyangX", "khjoH", "nyip", "ʔjit", "nyijH", "sam",
              "sijH", "nguX", "ljuwk", "tshit", "peat", "kjuwX", "dzyip"):
        print("%-8s -> %s" % (t, one_syllable(t)))
