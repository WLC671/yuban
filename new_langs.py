# -*- coding: utf-8 -*-
"""新增语言包：藏语 / 蒙古语 / 维吾尔语（正式语言），壮语（活动语言）。

关于发音的实情（宁可说清楚，也不拿错音糊弄）：
  · 蒙古语有真音色（mn-MN-YesuiNeural），显示西里尔蒙古文，朗读直接用它；
  · 藏语、维吾尔语、壮语在微软音库里没有音色，硬借别的语言会把音读错，
    所以这几门**不生成音频**：卡片显示罗马字（威利转写 / ULY / 壮文），
    发音按钮自动隐藏，等以后有真人录音再补。

每门语言先上线 6 个单元：文字与发音（两关）+ 数字、问候、家庭、食物。
内容会按批往后加，加单元只要往 UNITS 里补键，其余逻辑不用动。
"""

# 表格风格：f=正字法写法，p=罗马字/转写，zh/en=释义，sp=送进 TTS 的文本（可空）
def T(f, p, zh, en=None, sp=None):
    return {"f": f, "p": p, "sp": sp, "d": {"zh": zh, "en": en or zh}}


NEW_LANGS = {
    "bo": {"autonym": "བོད་ཡིག", "en": "Tibetan", "badge": "藏",
           "locale": "bo", "voice": None},
    "mn": {"autonym": "ᠮᠣᠩᠭᠣᠯ", "en": "Mongolian", "names": {"zh": "蒙古语"},
           "badge": "蒙", "locale": "mn-MN", "voice": "mn-MN-YesuiNeural", "vert": True},
    "ug": {"autonym": "ئۇيغۇرچە", "en": "Uyghur", "badge": "维",
           "locale": "ug-CN", "voice": None, "rtl": True},
    "za": {"autonym": "Vahcuengh", "en": "Zhuang", "badge": "壮",
           "locale": "za", "voice": None},
}

# 单元数 / 阶段数 / 是否活动语言 / 用哪几个主题
NEW_META = {
    "bo": {"units": 6, "stages": 2, "topics": [0, 1, 2, 3, 5, 6]},
    "mn": {"units": 6, "stages": 2, "topics": [0, 1, 2, 3, 5, 6]},
    "ug": {"units": 6, "stages": 2, "topics": [0, 1, 2, 3, 5, 6]},
    "za": {"units": 6, "stages": 2, "activity": True, "topics": [0, 1, 2, 3, 5, 6]},
}

# ===== 藏语 =====
BO_SYMBOLS = {
    "u1": [T(f, w, "藏文字母 " + f, "Tibetan letter " + w) for f, w in [
        ("ཀ", "ka"), ("ཁ", "kha"), ("ག", "ga"), ("ང", "nga"), ("ཅ", "ca"),
        ("ཆ", "cha"), ("ཇ", "ja"), ("ཉ", "nya"), ("ཏ", "ta"), ("ཐ", "tha"),
        ("ད", "da"), ("ན", "na"), ("པ", "pa"), ("ཕ", "pha"), ("བ", "ba"),
        ("མ", "ma"), ("ཙ", "tsa"), ("ཚ", "tsha"), ("ཛ", "dza"), ("ཝ", "wa"),
        ("ཞ", "zha"), ("ཟ", "za"), ("འ", "'a"), ("ཡ", "ya"), ("ར", "ra"),
        ("ལ", "la"), ("ཤ", "sha"), ("ས", "sa"), ("ཧ", "ha"), ("ཨ", "a")]],
    "u2": [T("ི", "i", "元音符号 i", "vowel sign i"),
           T("ུ", "u", "元音符号 u", "vowel sign u"),
           T("ེ", "e", "元音符号 e", "vowel sign e"),
           T("ོ", "o", "元音符号 o", "vowel sign o"),
           T("་", "tshek", "音节分隔点", "syllable dot"),
           T("༡", "1", "数字 1", "digit 1"), T("༢", "2", "数字 2", "digit 2"),
           T("༣", "3", "数字 3", "digit 3"), T("༤", "4", "数字 4", "digit 4"),
           T("༥", "5", "数字 5", "digit 5"), T("༦", "6", "数字 6", "digit 6"),
           T("༧", "7", "数字 7", "digit 7"), T("༨", "8", "数字 8", "digit 8"),
           T("༩", "9", "数字 9", "digit 9"), T("༠", "0", "数字 0", "digit 0")],
}

BO_UNITS = {
    3: [T("གཅིག", "gcig", "一", "one"), T("གཉིས", "gnyis", "二", "two"),
        T("གསུམ", "gsum", "三", "three"), T("བཞི", "bzhi", "四", "four"),
        T("ལྔ", "lnga", "五", "five"), T("དྲུག", "drug", "六", "six"),
        T("བདུན", "bdun", "七", "seven"), T("བརྒྱད", "brgyad", "八", "eight"),
        T("དགུ", "dgu", "九", "nine"), T("བཅུ", "bcu", "十", "ten")],
    4: [T("བཀྲ་ཤིས་བདེ་ལེགས", "bkra shis bde legs", "你好／吉祥如意", "hello"),
        T("ཐུགས་རྗེ་ཆེ", "thugs rje che", "谢谢", "thank you"),
        T("ག་ལེར་ཕེབས", "ga ler phebs", "再见", "goodbye"),
        T("ལགས", "lags", "是", "yes"), T("མིན", "min", "不是", "no"),
        T("དགོངས་དག", "dgongs dag", "对不起", "sorry"),
        T("སྐུ་གཟུགས་བདེ་པོ", "sku gzugs bde po", "身体好吗", "how are you"),
        T("ང་བདེ་པོ", "nga bde po", "我很好", "I'm fine")],
    5: [T("ཨ་མ", "a ma", "妈妈", "mother"), T("ཨ་ཕ", "a pha", "爸爸", "father"),
        T("བུ", "bu", "儿子", "son"), T("བུ་མོ", "bu mo", "女儿", "daughter"),
        T("ཇོ་ཇོ", "jo jo", "哥哥", "elder brother"),
        T("ཨ་ཅག", "a lcag", "姐姐", "elder sister"),
        T("སྤུན་ཟླ", "spun zla", "亲友", "friend"),
        T("ཁྱིམ", "khyim", "家", "home")],
    6: [T("ཆུ", "chu", "水", "water"), T("ཇ", "ja", "茶", "tea"),
        T("འབྲས", "'bras", "米", "rice"), T("ཤ", "sha", "肉", "meat"),
        T("ཉ", "nya", "鱼", "fish"), T("མར", "mar", "酥油", "butter"),
        T("ཟས", "zas", "食物", "food"), T("ཆང", "chang", "酒", "beer")],
}

# ===== 蒙古语（传统蒙古文竖排；朗读文本仍送西里尔文给 mn-MN 音色）=====
def TM(f, p, zh, en, sp):
    """f=传统蒙古文, p=拉丁转写, sp=送去朗读的西里尔文。"""
    return T(f, p, zh, en, sp=sp)

_MN_U1 = [
    ("ᠠ", "a", "а"), ("ᠡ", "e", "э"), ("ᠢ", "i", "и"), ("ᠣ", "o", "о"),
    ("ᠤ", "u", "у"), ("ᠥ", "ö", "ө"), ("ᠦ", "ü", "ү"), ("ᠧ", "ē", "е"),
    ("ᠨ", "n", "эн"), ("ᠩ", "ng", "анг"), ("ᠪ", "b", "бэ"), ("ᠫ", "p", "пэ"),
    ("ᠬ", "q", "ха"), ("ᠭ", "ɣ", "га"), ("ᠮ", "m", "эм"), ("ᠯ", "l", "эл"),
    ("ᠰ", "s", "эс"), ("ᠱ", "š", "ша"), ("ᠲ", "t", "тэ"), ("ᠳ", "d", "дэ"),
]
_MN_U2 = [
    ("ᠴ", "č", "ча"), ("ᠵ", "ǰ", "жа"), ("ᠶ", "y", "я"), ("ᠷ", "r", "эр"),
    ("ᠸ", "w", "ва"), ("ᠹ", "f", "фа"), ("ᠺ", "k", "ка"), ("ᠾ", "h", "ха"),
    ("ᠿ", "ž", "жа"), ("ᡀ", "lh", "лха"), ("ᡁ", "zh", "жа"), ("ᡂ", "ch", "ча"),
    ("᠂", ",", "таслал"), ("᠃", ".", "цэг"), ("᠅", "⁘", "дөрвөн цэг"),
]
MN_SYMBOLS = {
    "u1": [TM(f, p, "传统蒙古文字母 " + f, "Mongolian letter " + p, sp) for f, p, sp in _MN_U1],
    "u2": [TM(f, p, "传统蒙古文字母 " + f, "Mongolian letter " + p, sp) for f, p, sp in _MN_U2],
}

MN_UNITS = {
    3: [TM("ᠨᠢᠭᠡ", "nige", "一", "one", "нэг"),
        TM("ᠬᠣᠶᠠᠷ", "qoyar", "二", "two", "хоёр"),
        TM("ᠭᠤᠷᠪᠠ", "ɣurba", "三", "three", "гурав"),
        TM("ᠳᠥᠷᠪᠡ", "dörbe", "四", "four", "дөрөв"),
        TM("ᠲᠠᠪᠤ", "tabu", "五", "five", "тав"),
        TM("ᠵᠢᠷᠭᠤᠭ᠎ᠠ", "ǰirɣuɣ-a", "六", "six", "зургаа"),
        TM("ᠳᠣᠯᠤᠭ᠎ᠠ", "doluɣ-a", "七", "seven", "долоо"),
        TM("ᠨᠠᠢᠮᠠ", "naima", "八", "eight", "найм"),
        TM("ᠶᠢᠰᠦ", "yisü", "九", "nine", "ес"),
        TM("ᠠᠷᠪᠠ", "arba", "十", "ten", "арав")],
    4: [TM("ᠰᠠᠶᠢᠨ ᠪᠠᠶᠢᠨ᠎ᠠ ᠤᠤ", "sayin bayin-a uu", "你好", "hello", "сайн байна уу"),
        TM("ᠪᠠᠶᠠᠷᠯᠠᠯ᠎ᠠ", "bayarlal-a", "谢谢", "thank you", "баярлалаа"),
        TM("ᠪᠠᠶᠠᠷᠲᠠᠢ", "bayartai", "再见", "goodbye", "баяртай"),
        TM("ᠲᠡᠶᠢᠮᠦ", "teyimü", "是", "yes", "тийм"),
        TM("ᠦᠭᠡᠢ", "ügei", "不是", "no", "үгүй"),
        TM("ᠤᠴᠢᠯᠠᠭᠠᠷᠠᠢ", "učilaɣarai", "对不起", "sorry", "уучлаарай"),
        TM("ᠰᠠᠶᠢᠨ ᠤᠤ", "sayin uu", "你好吗", "how are you", "сайн уу"),
        TM("ᠰᠠᠶᠢᠨ", "sayin", "好", "good", "сайн")],
    5: [TM("ᠡᠵᠢ", "eǰi", "妈妈", "mother", "ээж"),
        TM("ᠠᠪᠤ", "abu", "爸爸", "father", "аав"),
        TM("ᠬᠥᠦ", "köü", "儿子", "son", "хүү"),
        TM("ᠣᠬᠢᠨ", "okin", "女儿", "daughter", "охин"),
        TM("ᠠᠬᠠ", "aq-a", "哥哥", "elder brother", "ах"),
        TM("ᠡᠭᠡᠴᠢ", "egeči", "姐姐", "elder sister", "эгч"),
        TM("ᠭᠡᠷ", "ger", "家／蒙古包", "home / yurt", "гэр"),
        TM("ᠨᠠᠶᠢᠵᠠ", "nayiǰa", "朋友", "friend", "найз"),
        TM("ᠭᠡᠷ ᠪᠦᠯᠢ", "ger büli", "家庭", "family", "гэр бүл")],
    6: [TM("ᠤᠰᠤ", "usu", "水", "water", "ус"),
        TM("ᠴᠠᠢ", "čai", "茶", "tea", "цай"),
        TM("ᠪᠤᠳᠠᠭ᠎ᠠ", "budaɣ-a", "米饭", "rice", "будаа"),
        TM("ᠮᠢᠬᠠ", "miq-a", "肉", "meat", "мах"),
        TM("ᠵᠢᠭᠠᠰᠤ", "ǰiɣasu", "鱼", "fish", "загас"),
        TM("ᠰᠦ", "sü", "牛奶", "milk", "сүү"),
        TM("ᠲᠠᠯᠬ᠎ᠠ", "talq-a", "面包", "bread", "талх"),
        TM("ᠳᠠᠪᠤᠰᠤ", "dabusu", "盐", "salt", "давс")],
}

# ===== 维吾尔语（阿拉伯字母，ULY 拉丁转写）=====
UG_SYMBOLS = {
    "u1": [T(f, w, "维吾尔语字母 " + f, "Uyghur letter " + w) for f, w in [
        ("ئا", "a"), ("ب", "b"), ("پ", "p"), ("ت", "t"), ("ج", "j"),
        ("چ", "ch"), ("خ", "x"), ("د", "d"), ("ر", "r"), ("ز", "z"),
        ("ژ", "zh"), ("س", "s"), ("ش", "sh"), ("غ", "gh"), ("ف", "f"),
        ("ق", "q")]],
    "u2": [T(f, w, "维吾尔语字母 " + f, "Uyghur letter " + w) for f, w in [
        ("ك", "k"), ("گ", "g"), ("ڭ", "ng"), ("ل", "l"), ("م", "m"),
        ("ن", "n"), ("ھ", "h"), ("و", "o"), ("ۇ", "u"), ("ۆ", "ö"),
        ("ۈ", "ü"), ("ې", "é"), ("ى", "i"), ("ي", "y"), ("ە", "e")]],
}

UG_UNITS = {
    3: [T("بىر", "bir", "一", "one"), T("ئىككى", "ikki", "二", "two"),
        T("ئۈچ", "üch", "三", "three"), T("تۆت", "töt", "四", "four"),
        T("بەش", "besh", "五", "five"), T("ئالتە", "alte", "六", "six"),
        T("يەتتە", "yette", "七", "seven"), T("سەككىز", "sekkiz", "八", "eight"),
        T("توققۇز", "toqquz", "九", "nine"), T("ئون", "on", "十", "ten")],
    4: [T("ياخشىمۇسىز", "yaxshimusiz", "您好", "hello"),
        T("رەھمەت", "rehmet", "谢谢", "thank you"),
        T("خوش", "xosh", "再见", "goodbye"),
        T("ھەئە", "he'e", "是", "yes"), T("ياق", "yaq", "不", "no"),
        T("كەچۈرۈڭ", "kechürüng", "对不起", "sorry"),
        T("سالام", "salam", "你好", "hi"),
        T("ياخشى", "yaxshi", "好", "good")],
    5: [T("ئانا", "ana", "妈妈", "mother"), T("ئاتا", "ata", "爸爸", "father"),
        T("ئوغۇل", "oghul", "儿子", "son"), T("قىز", "qiz", "女儿", "daughter"),
        T("ئاكا", "aka", "哥哥", "elder brother"),
        T("ئاچا", "acha", "姐姐", "elder sister"),
        T("ئۆي", "öy", "家／房子", "home"),
        T("دوست", "dost", "朋友", "friend")],
    6: [T("سۇ", "su", "水", "water"), T("چاي", "chay", "茶", "tea"),
        T("گۈرۈچ", "gürüch", "大米", "rice"), T("گۆش", "gösh", "肉", "meat"),
        T("بېلىق", "béliq", "鱼", "fish"), T("سۈت", "süt", "牛奶", "milk"),
        T("نان", "nan", "馕", "naan bread"), T("تۇز", "tuz", "盐", "salt")],
}

# ===== 壮语（标准壮文，拉丁字母）=====
ZA_SYMBOLS = {
    "u1": [T(f, f, "壮文字母 " + f.upper(), "Zhuang letter " + f.upper())
           for f in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "k", "l", "m", "n"]],
    "u2": [T(f, f, "壮文字母 " + f.upper(), "Zhuang letter " + f.upper())
           for f in ["o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]],
}

ZA_UNITS = {
    3: [T("it", "it", "一", "one"), T("ngeih", "ngeih", "二", "two"),
        T("sam", "sam", "三", "three"), T("seiq", "seiq", "四", "four"),
        T("haj", "haj", "五", "five"), T("roek", "roek", "六", "six"),
        T("caet", "caet", "七", "seven"), T("bet", "bet", "八", "eight"),
        T("gouj", "gouj", "九", "nine"), T("cib", "cib", "十", "ten")],
    4: [T("mwngz ndei", "mwngz ndei", "你好", "hello"),
        T("docih", "docih", "谢谢", "thank you"),
        T("baiq", "baiq", "再见", "goodbye"),
        T("ndei", "ndei", "好／是", "good / yes"),
        T("mbouj", "mbouj", "不", "no"),
        T("doiq mbouj gvaq", "doiq mbouj gvaq", "对不起", "sorry"),
        T("gou", "gou", "我", "I"), T("mwngz", "mwngz", "你", "you")],
    5: [T("meh", "meh", "妈妈", "mother"), T("boh", "boh", "爸爸", "father"),
        T("lwg", "lwg", "儿子／孩子", "son / child"),
        T("lwgmbwk", "lwgmbwk", "女儿", "daughter"),
        T("beix", "beix", "哥哥／姐姐", "elder sibling"),
        T("nuengx", "nuengx", "弟弟／妹妹", "younger sibling"),
        T("ranz", "ranz", "家", "home"), T("baengzyoux", "baengzyoux", "朋友", "friend")],
    6: [T("raemx", "raemx", "水", "water"), T("caz", "caz", "茶", "tea"),
        T("haeux", "haeux", "米饭", "rice"), T("noh", "noh", "肉", "meat"),
        T("bya", "bya", "鱼", "fish"), T("cij", "cij", "奶", "milk"),
        T("byaek", "byaek", "蔬菜", "vegetable"), T("gyu", "gyu", "盐", "salt")],
}

# 单个字母送进 TTS 常被跳过，补一个能读的音节（"щ" 单独读会失败）
for _s in MN_SYMBOLS["u2"]:
    if _s["f"] == "щ":
        _s["sp"] = "ща"

NEW_SYMBOLS = {"bo": BO_SYMBOLS, "mn": MN_SYMBOLS, "ug": UG_SYMBOLS, "za": ZA_SYMBOLS}
NEW_UNITS = {"bo": BO_UNITS, "mn": MN_UNITS, "ug": UG_UNITS, "za": ZA_UNITS}


# ============================================================
# 第二批：彝语 / 傣语（正式语言）+ 苗语（黔东苗文）/ 侗语 / 土家语（活动语言）
#
# 内容来源（都是能查到出处的实证材料，不靠印象编）：
#   · 彝语：Liangshan 规范彝文音节表（Unicode 音节名 / BabelStone 音节网格）、
#           Wikivoyage《Nuosu 手册》数词表；
#   · 傣语：《新傣泐文》字母（Unicode 名称给出高中低辅音组）、Omniglot 与 MPG 数词表、
#           LangMap 傣仂语核心词；
#   · 苗语（黔东）：《贵州民族语言学习简本》(2015) 苗语中部方言篇；
#   · 侗语：同上侗语篇 + LangMap 南部侗语核心词；
#   · 土家语：《龙山县志》《永顺县志》所记词汇、《贵州民族语言学习简本》同类体例、
#           张家界土家语常用语与 LangMap 土家语核心词。
#
# 这五门同样**不生成音频**：微软音库没有对应的发音人，硬借别的语言读会把音读错。
# 卡片只给正字法 + 罗马字/注音，喇叭按钮不出现；等有真人录音再补。
# 本轮只上"文字 + 数词 + 核心词"的起步包，词组和句子要等母语者校对后再加——
# 编不出可靠的句子就不编，宁可少几关，也不让人学错。
# ============================================================

def _lat(seq, zh, en):
    """拉丁字母/拼音文字：一个字母一张卡。"""
    return [T(x, x, zh + " " + x, en + " " + x) for x in seq.split()]


def _yi(seq):
    """彝文音节：seq = "罗马字 ꀊ, 罗马字 ꀠ …"（音节名取自规范彝文音节表）。"""
    out = []
    for seg in seq.split(","):
        rom, _, gl = seg.strip().partition(" ")
        gl = gl.strip()
        zh, en = "彝语音节 " + rom, "Yi syllable " + rom
        if rom == "a":
            zh, en = "彝语音节 a（零声母）", "Yi syllable a (no initial)"
        elif rom == "nga":
            zh, en = "彝语音节 nga（＝我）", "Yi syllable nga (also means 'I')"
        out.append(T(gl, rom, zh, en))
    return out


# ===== 彝语 ꆈꌠꉙ（凉山规范彝文）=====
II_SYMBOLS = {
    # a 行：先学零声母 + b p bb nb hm m f v，再学 d t … 韵母固定成 a，像汉语拼音先学 a 行
    "u1": _yi("a ꀊ,ba ꀠ,pa ꁁ,bba ꁠ,nba ꁿ,hma ꂚ,ma ꂷ,fa ꃓ,va ꃬ,"
              "da ꄉ,ta ꄣ,dda ꄿ,nda ꅙ,hna ꅲ,na ꆅ,hla ꆠ,la ꇁ,ga ꇤ,ka ꈁ,gga ꈜ"),
    "u2": _yi("mga ꈴ,hxa ꉐ,nga ꉢ,ha ꉳ,wa ꊂ,za ꊖ,ca ꊸ,zza ꋚ,nza ꋶ,"
              "sa ꌒ,ssa ꌳ,zha ꍈ,cha ꍣ,rra ꍽ,nra ꎖ,sha ꎭ,ra ꏈ"),
}

II_UNITS = {
    3: [T("ꋍ", "cyp", "一", "one"), T("ꑍ", "nyip", "二", "two"),
        T("ꌕ", "suo", "三", "three"), T("ꇖ", "ly", "四", "four"),
        T("ꉬ", "nge", "五", "five"), T("ꃘ", "fut", "六", "six"),
        T("ꏃ", "shyp", "七", "seven"), T("ꉆ", "hxit", "八", "eight"),
        T("ꈞ", "ggu", "九", "nine"), T("ꊰ", "ci", "十", "ten"),
        T("ꊯꊪ", "cix zy", "十一", "eleven"), T("ꊰꑋ", "ci nyix", "十二", "twelve"),
        T("ꑍꊏ", "nyip zi", "二十", "twenty"), T("ꌕꊰ", "suo ci", "三十", "thirty"),
        T("ꋍꉐ", "cyp hxa", "一百", "one hundred"),
        T("ꋍꄙ", "cyp dur", "一千", "one thousand")],
}

# ===== 傣语 ᦅᧄᦺᦑᦟᦹᧉ（新傣泐文）=====
def _tl(glyph, rom, cls):
    zh = ("高音字母 " if cls == "h" else "低音字母 ") + rom
    en = ("high-class letter " if cls == "h" else "low-class letter ") + rom
    return T(glyph, rom, zh, en)


KH_SYMBOLS = {
    # 傣泐文的辅音分高、低两组，组别决定声调走向，所以成对学：同一个音记两个字母
    "u1": [_tl(*x) for x in [
        ("ᦀ", "qa", "h"), ("ᦂ", "ka", "h"), ("ᦃ", "xa", "h"), ("ᦄ", "nga", "h"),
        ("ᦅ", "ka", "l"), ("ᦆ", "xa", "l"), ("ᦇ", "nga", "l"),
        ("ᦈ", "tsa", "h"), ("ᦉ", "sa", "h"), ("ᦊ", "ya", "h"),
        ("ᦋ", "tsa", "l"), ("ᦌ", "sa", "l"), ("ᦍ", "ya", "l"),
        ("ᦎ", "ta", "h"), ("ᦏ", "tha", "h"), ("ᦐ", "na", "h"),
        ("ᦑ", "ta", "l"), ("ᦒ", "tha", "l"), ("ᦓ", "na", "l"),
        ("ᦔ", "pa", "h"), ("ᦕ", "pha", "h"), ("ᦖ", "ma", "h")]],
    "u2": [_tl(*x) for x in [
        ("ᦗ", "pa", "l"), ("ᦘ", "pha", "l"), ("ᦙ", "ma", "l"),
        ("ᦚ", "fa", "h"), ("ᦛ", "va", "h"), ("ᦜ", "la", "h"),
        ("ᦝ", "fa", "l"), ("ᦞ", "va", "l"), ("ᦟ", "la", "l"),
        ("ᦠ", "ha", "h"), ("ᦡ", "da", "h"), ("ᦢ", "ba", "h"),
        ("ᦣ", "ha", "l"), ("ᦤ", "da", "l"), ("ᦥ", "ba", "l"),
        ("ᦦ", "kwa", "h"), ("ᦧ", "xwa", "h"), ("ᦨ", "kwa", "l"),
        ("ᦩ", "xwa", "l"), ("ᦪ", "sua", "h"), ("ᦫ", "sua", "l")]],
}

KH_UNITS = {
    3: [T("ᦓᦹᧂᧈ", "nueng", "一", "one"), T("ᦉᦸᧂ", "soang", "二", "two"),
        T("ᦉᦱᧄ", "saam", "三", "three"), T("ᦉᦲᧈ", "sii", "四", "four"),
        T("ᦠᦱᧉ", "haa", "五", "five"), T("ᦷᦠᧅ", "hok", "六", "six"),
        T("ᦵᦈᧆ", "tsed", "七", "seven"), T("ᦶᦔᧆᧈ", "paed", "八", "eight"),
        T("ᦂᧁᧉ", "kaw", "九", "nine"), T("ᦉᦲᧇ", "siib", "十", "ten")],
    4: [T("ᦓᧄᧉ", "nam", "水", "water"), T("ᦺᦝ", "faj", "火", "fire"),
        T("ᦎᦱᦞᧃ", "taavan", "太阳", "sun"), T("ᦵᦡᦲᧃ", "doen", "月亮", "moon"),
        T("ᦡᦱᧁ", "daaw", "星星", "star"), T("ᦚᦳᧃ", "fun", "雨", "rain"),
        T("ᦟᦳᧄ", "lum", "风", "wind"), T("ᦃᧁ", "xaw", "山", "mountain"),
        T("ᦂᦸᦺᦙᧉ", "ko may", "树", "tree"),
        T("ᦶᦙᧈᦓᧄᧉ", "me nam", "河", "river")],
    5: [T("ᦶᦙᧈ", "mae", "妈妈", "mother"), T("ᦗᦸᧈ", "poa", "爸爸", "father"),
        T("ᦅᦳᧃ", "kun", "人", "person"), T("ᦟᦴᧅ", "luuk", "孩子", "child"),
        T("ᦉᦠᦻ", "sahaay", "朋友", "friend"), T("ᦋᦹᧈ", "tsue", "名字", "name"),
        T("ᦎᦱ", "taa", "眼睛", "eye"), T("ᦙᦹ", "mue", "手", "hand")],
}

# ===== 苗语（黔东苗文，Hmub）=====
HEA_SYMBOLS = {
    "u1": _lat("b p m f v d t n l g k ng h x j q y z c s r", "苗文声母", "Miao initial"),
    # 韵母 + 四个不跟声母撞车的附加声母（hm/hn/hny/hl/dl 是清鼻音、清边音）
    "u2": _lat("a e i o u ai", "苗文韵母", "Miao final") +
          _lat("hm hn hny hl dl", "苗文声母", "Miao initial"),
}

HEA_UNITS = {
    3: [T("ib", "ib", "一", "one"), T("ob", "ob", "二", "two"),
        T("bib", "bib", "三", "three"), T("dlob", "dlob", "四", "four"),
        T("zab", "zab", "五", "five"), T("diut", "diut", "六", "six"),
        T("xongs", "xongs", "七", "seven"), T("yaf", "yaf", "八", "eight"),
        T("jex", "jex", "九", "nine"), T("juf", "juf", "十", "ten"),
        T("bat", "bat", "百", "hundred"), T("hsangb", "hsangb", "千", "thousand")],
    4: [T("mongx niangb vut", "mongx niangb vut", "你好", "hello"),
        T("bod hfut", "bod hfut", "谢谢", "thank you"),
        T("mongl dad lol", "mongl dad lol", "再见", "goodbye"),
        T("deid ax qix", "deid ax qix", "对不起", "sorry"),
        T("ax ait xid", "ax ait xid", "没关系", "never mind"),
        T("ghangb hvib", "ghangb hvib", "高兴", "happy"),
        T("nongx gad", "nongx gad", "吃饭", "eat a meal"),
        T("hek eb", "hek eb", "喝水", "drink water")],
    5: [T("bad", "bad", "爸爸", "father"), T("mais", "mais", "妈妈", "mother"),
        T("bed", "bed", "哥哥", "elder brother"), T("ad", "ad", "姐姐", "elder sister"),
        T("ut", "ut", "弟弟", "younger brother"), T("dod", "dod", "妹妹", "younger sister"),
        T("ghet", "ghet", "爷爷", "grandfather"), T("wuk", "wuk", "奶奶", "grandmother"),
        T("bad yut", "bad yut", "叔叔", "uncle"), T("zaid", "zaid", "家／房子", "home")],
    6: [T("gad", "gad", "饭", "cooked rice"), T("vob", "vob", "菜", "vegetables"),
        T("ngix", "ngix", "肉", "meat"), T("nail", "nail", "鱼", "fish"),
        T("jud", "jud", "酒", "wine"), T("eb", "eb", "水", "water"),
        T("dit", "dit", "碗", "bowl"), T("dius", "dius", "筷子", "chopsticks"),
        T("zend naf", "zend naf", "辣椒", "chili"),
        T("gad wangx", "gad wangx", "玉米", "maize")],
    7: [T("hnaib", "hnaib", "太阳", "sun"), T("hlat", "hlat", "月亮", "moon"),
        T("daib ghaib", "daib ghaib", "星星", "star"), T("jent", "jent", "风", "wind"),
        T("nongs", "nongs", "雨", "rain"), T("bok", "bok", "山", "mountain"),
        T("det", "det", "树", "tree"), T("jox eb", "jox eb", "河", "river"),
        T("vib", "vib", "石头", "stone"), T("nangx", "nangx", "草", "grass")],
}

# ===== 侗语（Gaeml，1958 年拉丁侗文）=====
KMC_SYMBOLS = {
    "u1": _lat("b p m f w d t n l g k ng h j q x y z c s r", "侗文声母", "Kam initial"),
    # 侗文的声调靠音节末尾的辅音字母表示，韵母只有这几组，先练韵母
    "u2": _lat("a e i o u aa ee ii oo uu", "侗文韵母", "Kam final"),
}

KMC_UNITS = {
    3: [T("il", "il", "一", "one"), T("yac", "yac", "二", "two"),
        T("samp", "samp", "三", "three"), T("siik", "siik", "四", "four"),
        T("ngox", "ngox", "五", "five"), T("liogc", "liogc", "六", "six"),
        T("sedp", "sedp", "七", "seven"), T("beds", "beds", "八", "eight"),
        T("jus", "jus", "九", "nine"), T("xebc", "xebc", "十", "ten"),
        T("begs", "begs", "百", "hundred"), T("sinp", "sinp", "千", "thousand")],
    4: [T("nyac lail", "nyac lail", "你好", "hello"),
        T("ait lax", "ait lax", "谢谢", "thank you"),
        T("lenc yuh nuv", "lenc yuh nuv", "再见", "goodbye"),
        T("duiv gueec douh", "duiv gueec douh", "对不起", "sorry"),
        T("bix angs jav", "bix angs jav", "别客气", "you're welcome"),
        T("gueec", "gueec", "不", "no / not"),
        T("lail", "lail", "好", "good"),
        T("maengx", "maengx", "高兴", "glad")],
    5: [T("bux", "bux", "爸爸", "father"), T("neix", "neix", "妈妈", "mother"),
        T("jaix banl", "jaix banl", "哥哥", "elder brother"),
        T("jaix miegs", "jaix miegs", "姐姐", "elder sister"),
        T("nongx banl", "nongx banl", "弟弟", "younger brother"),
        T("nongx miegs", "nongx miegs", "妹妹", "younger sister"),
        T("kgongs", "kgongs", "爷爷", "grandfather"), T("sax", "sax", "奶奶", "grandmother"),
        T("ov", "ov", "叔叔", "uncle"), T("dal", "dal", "外公", "grandfather (maternal)")],
    6: [T("kgoux", "kgoux", "饭", "cooked rice"), T("jil kgoux", "jil kgoux", "吃饭", "eat"),
        T("mal", "mal", "菜", "vegetables"), T("nanx", "nanx", "肉", "meat"),
        T("nanx nguk", "nanx nguk", "猪肉", "pork"), T("bal", "bal", "鱼", "fish"),
        T("kuaot", "kuaot", "酒", "wine"), T("naemx", "naemx", "水", "water"),
        T("guangs", "guangs", "碗", "bowl"), T("xoh", "xoh", "筷子", "chopsticks")],
    7: [T("yanc", "yanc", "家／房子", "house"), T("sumx", "sumx", "房间", "room"),
        T("louc", "louc", "鼓楼", "drum tower"),
        T("jiuc wap", "jiuc wap", "花桥／风雨桥", "wind-rain bridge"),
        T("meix", "meix", "木头", "wood"), T("bial", "bial", "石头", "stone"),
        T("jenc", "jenc", "山", "mountain"), T("nyal", "nyal", "河", "river"),
        T("nyangt", "nyangt", "草", "grass"), T("xaih", "xaih", "寨子", "village")],
}

# ===== 土家语（毕兹煞，拉丁记音）=====
TJI_SYMBOLS = {
    "u1": _lat("b p m f d t n l g k h j q x z c s r w y", "土家语声母", "Tujia initial"),
    "u2": _lat("a e i o u ai ei ao ou an en", "土家语韵母", "Tujia final"),
}

TJI_UNITS = {
    # 「七」与「二」同音（都记作 nie），只靠声调区分，写进释义里提醒，不另造拼法
    3: [T("la", "la", "一", "one"), T("nie", "nie", "二（「七」与之同音，靠声调区分）",
                                  "two (homophonous with 'seven')"),
        T("suo", "suo", "三", "three"), T("re", "re", "四", "four"),
        T("ong", "ong", "五", "five"), T("wo", "wo", "六", "six"),
        T("ye", "ye", "八", "eight"),
        T("ge", "ge", "九", "nine"), T("hei", "hei", "十", "ten")],
    4: [T("ni ca", "ni ca", "你好", "hello"),
        T("nga", "nga", "我", "I"), T("ni", "ni", "你", "you"),
        T("ca", "ca", "好", "good"),
        T("nga ca di ca ga", "nga ca di ca ga", "我很好", "I'm fine"),
        T("qing nie yi", "qing nie yi", "再会", "goodbye")],
    5: [T("a ba", "a ba", "爸爸", "father"), T("a niang", "a niang", "妈妈", "mother"),
        T("bi", "bi", "儿子", "son"), T("bi wu", "bi wu", "女儿", "daughter"),
        T("a ke", "a ke", "哥哥", "elder brother"), T("a ai", "a ai", "弟弟", "younger brother"),
        T("a da", "a da", "姐姐", "elder sister"), T("a yong", "a yong", "妹妹", "younger sister"),
        T("pa bu", "pa bu", "爷爷", "grandfather"), T("pa ba", "pa ba", "奶奶", "grandmother")],
    6: [T("ce", "ce", "水", "water"), T("mi", "mi", "火", "fire"),
        T("mef", "mef", "天", "sky"), T("susu", "susu", "月亮", "moon"),
        T("resu", "resu", "风", "wind"), T("meze", "meze", "雨", "rain"),
        T("bar", "bar", "山", "mountain"), T("karmo", "kar mo", "树", "tree"),
        T("za", "za", "鸡", "chicken"), T("ha lie", "ha lie", "狗", "dog")],
}

NEW_LANGS.update({
    # 彝语：凉山规范彝文，音节表齐全，但没有匹配的语音库
    "ii":  {"autonym": "ꆈꌠꉙ", "en": "Nuosu Yi", "badge": "彝",
            "locale": "ii", "voice": None},
    # 傣语：新傣泐文（西双版纳），同样没有语音库
    "khb": {"autonym": "ᦅᧄᦺᦑᦟᦹᧉ", "en": "Tai Lue", "badge": "傣",
            "locale": "khb", "voice": None},
    "hea": {"autonym": "Hmub", "en": "Miao (Qiandong)", "badge": "苗",
            "locale": "hea", "voice": None},
    "kmc": {"autonym": "Gaeml", "en": "Kam (Dong)", "badge": "侗",
            "locale": "kmc", "voice": None},
    "tji": {"autonym": "Bizisa", "en": "Tujia", "badge": "土",
            "locale": "tji", "voice": None},
})

NEW_META.update({
    "ii":  {"units": 3, "stages": 1, "topics": [0, 1, 2]},
    "khb": {"units": 5, "stages": 2, "topics": [0, 1, 2, 9, 5]},
    "hea": {"units": 7, "stages": 2, "activity": True, "topics": [0, 1, 2, 3, 5, 6, 9]},
    "kmc": {"units": 7, "stages": 2, "activity": True, "topics": [0, 1, 2, 3, 5, 6, 12]},
    "tji": {"units": 6, "stages": 2, "activity": True, "topics": [0, 1, 2, 3, 5, 9]},
})

NEW_SYMBOLS.update({"ii": II_SYMBOLS, "khb": KH_SYMBOLS, "hea": HEA_SYMBOLS,
                    "kmc": KMC_SYMBOLS, "tji": TJI_SYMBOLS})
NEW_UNITS.update({"ii": II_UNITS, "khb": KH_UNITS, "hea": HEA_UNITS,
                  "kmc": KMC_UNITS, "tji": TJI_UNITS})
