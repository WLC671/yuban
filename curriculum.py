# -*- coding: utf-8 -*-
"""课程生成器：9 门语言 × 20 单元（英语 30 单元）× 8 课，每课 8 张卡片。
单元 1-2 = 文字与发音（字母/假名/谚文/拼音/西里尔）
单元 3-20 = 主题词汇与句型，每单元 10 个概念，课上循环复习。
单元 21-30 = 仅英语：进阶主题（旅行/餐厅/职场/科技/医疗/论述/合约/文化/习语）

五个阶段（初学→大师）把单元平均切块：
  非英语 20 单元 / 5 = 每阶段 4 单元；英语 30 单元 / 5 = 每阶段 6 单元。
"""

LANGS = {
    "zh":  {"autonym": "中文",      "en": "Chinese",   "badge": "中", "locale": "zh-CN", "voice": "zh-CN-XiaoxiaoNeural"},
    "en":  {"autonym": "English",   "en": "English",   "badge": "En", "locale": "en-US", "voice": "en-US-JennyNeural"},
    "ja":  {"autonym": "日本語",    "en": "Japanese",  "badge": "日", "locale": "ja-JP", "voice": "ja-JP-NanamiNeural"},
    "ko":  {"autonym": "한국어",    "en": "Korean",    "badge": "한", "locale": "ko-KR", "voice": "ko-KR-SunHiNeural"},
    "es":  {"autonym": "Español",   "en": "Spanish",   "badge": "Es", "locale": "es-ES", "voice": "es-ES-ElviraNeural"},
    "de":  {"autonym": "Deutsch",   "en": "German",    "badge": "De", "locale": "de-DE", "voice": "de-DE-KatjaNeural"},
    "yue": {"autonym": "粵語",      "en": "Cantonese", "badge": "粵", "locale": "zh-HK", "voice": "ko-KR-SunHiNeural", "pseudo": True},
    "fr":  {"autonym": "Français",  "en": "French",    "badge": "Fr", "locale": "fr-FR", "voice": "fr-FR-DeniseNeural"},
    "ru":  {"autonym": "Русский",   "en": "Russian",   "badge": "Ру", "locale": "ru-RU", "voice": "ru-RU-SvetlanaNeural"},
    "th":  {"autonym": "ไทย",       "en": "Thai",      "badge": "ท", "locale": "th-TH", "voice": "th-TH-PremwadeeNeural"},
    # 世界语没有微软音库：用俄语音库读西里尔转写，音素对应度高
    "eo":  {"autonym": "Esperanto", "en": "Esperanto", "badge": "Eo", "locale": "eo",     "voice": "ru-RU-SvetlanaNeural"},
    # 阿伊努语是活动语言：只开 10 个单元，片假名书写 + 日语朗读
    "ain": {"autonym": "アイヌ語",  "en": "Ainu",      "badge": "ア", "locale": "ja-JP", "voice": "ko-KR-SunHiNeural", "pseudo": True},
}

# 20 个单元主题，6 种界面语言（粤语不是母语，不提供界面文案）
TOPICS = [
    ("文字与发音（一）", "Script & sounds (1)", "文字と発音（1）", "문자와 발음 (1)", "Escritura y sonidos (1)", "Schrift und Laute (1)"),
    ("文字与发音（二）", "Script & sounds (2)", "文字と発音（2）", "문자와 발음 (2)", "Escritura y sonidos (2)", "Schrift und Laute (2)"),
    ("数字", "Numbers", "数字", "숫자", "Números", "Zahlen"),
    ("问候与礼貌", "Greetings & politeness", "あいさつと敬語", "인사와 예절", "Saludos y cortesía", "Begrüßung & Höflichkeit"),
    ("人称与自我介绍", "Pronouns & self-intro", "人称と自己紹介", "인칭과 자기소개", "Pronombres y presentación", "Pronomen & Vorstellung"),
    ("家庭与朋友", "Family & friends", "家族と友達", "가족과 친구", "Familia y amigos", "Familie & Freunde"),
    ("食物与饮料", "Food & drink", "食べ物と飲み物", "음식과 음료", "Comida y bebida", "Essen & Trinken"),
    ("颜色与形状", "Colors & shapes", "色と形", "색과 모양", "Colores y formas", "Farben & Formen"),
    ("时间与日期", "Time & dates", "時間と日付", "시간과 날짜", "Tiempo y fechas", "Zeit & Datum"),
    ("动物与自然", "Animals & nature", "動物と自然", "동물과 자연", "Animales y naturaleza", "Tiere & Natur"),
    ("身体与健康", "Body & health", "体と健康", "몸과 건강", "Cuerpo y salud", "Körper & Gesundheit"),
    ("衣物与购物", "Clothes & shopping", "服と買い物", "옷과 쇼핑", "Ropa y compras", "Kleidung & Einkaufen"),
    ("住家与家具", "Home & furniture", "住まいと家具", "집과 가구", "Casa y muebles", "Wohnen & Möbel"),
    ("学校与工作", "School & work", "学校と仕事", "학교와 직장", "Escuela y trabajo", "Schule & Arbeit"),
    ("交通与出行", "Transport & travel", "交通と旅行", "교통과 여행", "Transporte y viaje", "Verkehr & Reisen"),
    ("天气与季节", "Weather & seasons", "天気と季節", "날씨와 계절", "Clima y estaciones", "Wetter & Jahreszeiten"),
    ("情感与性格", "Feelings & character", "感情と性格", "감정과 성격", "Emociones y carácter", "Gefühle & Charakter"),
    ("常用动词", "Common verbs", "よく使う動詞", "자주 쓰는 동사", "Verbos comunes", "Häufige Verben"),
    ("形容词", "Adjectives", "形容詞", "형용사", "Adjetivos", "Adjektive"),
    ("句型与对话", "Phrases & dialogue", "文型と会話", "문형과 회화", "Frases y diálogo", "Sätze & Dialog"),
    # —— 21-30：仅英语的进阶单元 ——
    ("旅行与住宿", "Travel & accommodation", "旅行と宿泊", "여행과 숙박", "Viajes y alojamiento", "Reisen & Unterkunft"),
    ("餐厅与点餐", "Restaurant & ordering", "レストランと注文", "식당과 주문", "Restaurante y pedidos", "Restaurant & Bestellen"),
    ("城市与方向", "City & directions", "街と道案内", "도시와 길찾기", "Ciudad y direcciones", "Stadt & Wegbeschreibung"),
    ("职场与面试", "Work & interviews", "仕事と面接", "직장과 면접", "Trabajo y entrevistas", "Beruf & Bewerbung"),
    ("科技与网络", "Tech & internet", "テクノロジーとネット", "기술과 인터넷", "Tecnología e internet", "Technik & Internet"),
    ("医疗与急救", "Health & emergencies", "医療と救急", "의료와 응급", "Salud y urgencias", "Gesundheit & Notfall"),
    ("观点与讨论", "Opinions & discussion", "意見と議論", "의견과 토론", "Opiniones y debate", "Meinung & Diskussion"),
    ("金钱与合约", "Money & contracts", "お金と契約", "돈과 계약", "Dinero y contratos", "Geld & Verträge"),
    ("文化与娱乐", "Culture & entertainment", "文化と娯楽", "문화와 오락", "Cultura y ocio", "Kultur & Unterhaltung"),
    ("长句与习语", "Idioms & longer sentences", "慣用句と長文", "관용구와 긴 문장", "Modismos y frases largas", "Redewendungen & lange Sätze"),
]


def K(z, e, j, k, s, d, y, f, r):
    """一种语言的写法: (显示, 注音) ; 日语 (显示, 假名, 罗马字)。"""
    return {
        "zh": z[0] + "|" + z[1], "en": e[0] + "|" + e[1],
        "ja": "|".join(j), "ko": k[0] + "|" + k[1],
        "es": s[0] + "|" + s[1], "de": d[0] + "|" + d[1],
        "yue": y[0] + "|" + y[1], "fr": f[0] + "|" + f[1],
        "ru": r[0] + "|" + r[1],
    }


# ===== 文字与发音符号库 =====
def sym(display, phon, speak, zh, en):
    return {"f": display, "p": phon, "sp": speak, "d": {"zh": zh, "en": en}}


def pairs(data, zhword, enword, speak_self=True):
    """data = 'A:a,B:be' -> 每个字母一张卡。"""
    out = []
    for seg in data.split(","):
        seg = seg.strip()
        if not seg:
            continue
        ch, _, nm = seg.partition(":")
        nm = nm or ch
        out.append(sym(ch, nm, ch if speak_self else nm, zhword + " " + ch, enword + " " + ch))
    return out


def _zh_symbols():
    initials = "b:bō,p:pō,m:mō,f:fō,d:dē,t:tē,n:nē,l:lē,g:gē,k:kē,h:hē,j:jī,q:qī,x:xī,zh:zhī,ch:chī,sh:shī,r:rī,z:zī,c:cī,s:sī"
    u1 = pairs(initials, "声母", "initial")
    finals = "a:ā,o:ō,e:ē,i:yī,u:wū,ü:yū,ai:āi,ei:ēi,ao:áo,ou:ōu,an:ān,en:ēn,ang:āng,eng:ēng,ong:ōng,ia:iā,ie:iē,ua:uā,uo:uō,üe:üē"
    u2 = pairs(finals, "韵母", "final")
    for s in u2:                      # 单个 ü / üe 单独朗读会失败，改成带声母的整音节
        if s["f"] == "ü":
            s["p"] = "yū"
            s["sp"] = "yū"
        elif s["f"] == "üe":
            s["p"] = "üē"
            s["sp"] = "yuē"
    tones = [("ā", "第一声 mā", "媽", "第一声（高平）", "tone 1 (high flat)"),
             ("á", "第二声 má", "麻", "第二声（上升）", "tone 2 (rising)"),
             ("ǎ", "第三声 mǎ", "馬", "第三声（降升）", "tone 3 (dip)"),
             ("à", "第四声 mà", "罵", "第四声（下降）", "tone 4 (falling)")]
    for d, p, sp_, zh, en in tones:
        u2.append(sym(d, p, sp_, zh, en))
    return {"u1": u1, "u2": u2}


def _yue_symbols():
    ini = "b:b,p:p,m:m,f:f,d:d,t:t,n:n,l:l,g:g,k:k,ng:ng,h:h,gw:gw,kw:kw,w:w,z:z,c:c,s:s,j:j"
    u1 = pairs(ini, "粤拼声母", "Jyutping initial")
    fin = "aa:a,a:ɐ,e:ɛ,i:i,o:ɔ,u:u,oe:œ,eo:ɵ,yu:y,ai:ɐi,au:ɐu,ou:ou,ei:ei,iu:iu,ui:uy,aai:aːi,aau:aːu"
    u2 = pairs(fin, "粤拼韵母", "Jyutping final")
    tone = [("1", "si1", "詩", "第一声（高平）", "tone 1 (high flat)"),
            ("2", "si2", "史", "第二声（高升）", "tone 2 (rising)"),
            ("3", "si3", "試", "第三声（中平）", "tone 3 (mid flat)"),
            ("4", "si4", "時", "第四声（低降）", "tone 4 (low falling)"),
            ("5", "si5", "市", "第五声（低升）", "tone 5 (low rising)"),
            ("6", "si6", "事", "第六声（低平）", "tone 6 (low flat)")]
    for d, p, sp_, zh, en in tone:
        u2.append(sym(d, p, sp_, zh, en))
    return {"u1": u1, "u2": u2}


def _en_symbols():
    u1 = pairs("A:ei,B:bi,C:si,D:di,E:i,F:ef,G:ji,H:eitch,I:ai,J:jei,K:kei,L:el,M:em", "字母", "letter")
    u2 = pairs("N:en,O:ou,P:pi,Q:kju,R:ar,S:es,T:ti,U:ju,V:vi,W:dabelju,X:eks,Y:wai,Z:zi", "字母", "letter")
    for dg, ph in [("th", "θ"), ("sh", "ʃ"), ("ch", "tʃ"), ("ph", "f"), ("wh", "w")]:
        u2.append(sym(dg, ph, dg, "字母组合 " + dg, "digraph " + dg))
    return {"u1": u1, "u2": u2}


def _es_symbols():
    u1 = pairs("A:a,B:be,C:ce,D:de,E:e,F:efe,G:ge,H:hache,I:i,J:jota,K:ka,L:ele,M:eme,N:ene,Ñ:eñe", "字母", "letra")
    u2 = pairs("O:o,P:pe,Q:cu,R:erre,S:ese,T:te,U:u,V:uve,W:uve doble,X:equis,Y:ye,Z:zeta", "字母", "letra")
    for dg, ph, note in [("ll", "ʝ", "ll"), ("rr", "r", "rr"), ("ch", "tʃ", "ch")]:
        u2.append(sym(dg, ph, dg, "字母组合 " + dg, "digraph " + dg))
    return {"u1": u1, "u2": u2}


def _de_symbols():
    u1 = pairs("A:a,B:be,C:ce,D:de,E:e,F:ef,G:ge,H:ha,I:i,J:jot,K:ka,L:el,M:em", "字母", "Buchstabe")
    u2 = pairs("N:en,O:o,P:pe,Q:ku,R:er,S:es,T:te,U:u,V:au,W:ve,X:iks,Y:ypsilon,Z:tset,Ä:ä,Ö:ö,Ü:ü,ß:eszett", "字母", "Buchstabe")
    for dg, ph in [("ch", "ç"), ("sch", "ʃ")]:
        u2.append(sym(dg, ph, dg, "字母组合 " + dg, "Buchstabe " + dg))
    return {"u1": u1, "u2": u2}


def _fr_symbols():
    u1 = pairs("A:a,B:be,C:ce,D:de,E:e,F:effe,G:gé,H:ache,I:i,J:ji,K:ka,L:elle,M:emme", "字母", "lettre")
    u2 = pairs("N:enne,O:o,P:pe,Q:ku,R:erre,S:esse,T:te,U:u,V:ve,W:double vé,X:iks,Y:i grec,Z:zède,É:é accent aigu,È:é accent grave,Ê:é circonflexe,Ç:c cédille", "字母", "lettre")
    for dg, ph in [("an", "ɑ̃"), ("on", "ɔ̃"), ("in", "ɛ̃")]:
        u2.append(sym(dg, ph, dg, "鼻化音 " + dg, "nasal " + dg))
    return {"u1": u1, "u2": u2}


def _ru_symbols():
    u1 = pairs("А:а,Б:бэ,В:вэ,Г:гэ,Д:дэ,Е:е,Ё:ё,Ж:жэ,З:зэ,И:и,Й:и краткое,К:ка,Л:эль,М:эм,Н:эн,О:о,П:пэ", "西里尔字母", "Cyrillic letter")
    u2 = pairs("Р:эр,С:эс,Т:тэ,У:у,Ф:эф,Х:ха,Ц:цэ,Ч:че,Ш:ша,Щ:ща,Ъ:твёрдый знак,Ы:ы,Ь:мягкий знак,Э:э,Ю:ю,Я:я", "西里尔字母", "Cyrillic letter")
    return {"u1": u1, "u2": u2}


HIRA = "あ:a,い:i,う:u,え:e,お:o,か:ka,き:ki,く:ku,け:ke,こ:ko,さ:sa,し:shi,す:su,せ:se,そ:so,た:ta,ち:chi,つ:tsu,て:te,と:to,な:na,に:ni,ぬ:nu,ね:ne,の:no,は:ha,ひ:hi,ふ:fu,へ:he,ほ:ho,ま:ma,み:mi,む:mu,め:me,も:mo,や:ya,ゆ:yu,よ:yo,ら:ra,り:ri,る:ru,れ:re,ろ:ro,わ:wa,を:o,ん:n"
KATA = "ア:a,イ:i,ウ:u,エ:e,オ:o,カ:ka,キ:ki,ク:ku,ケ:ke,コ:ko,サ:sa,シ:shi,ス:su,セ:se,ソ:so,タ:ta,チ:chi,ツ:tsu,テ:te,ト:to,ナ:na,ニ:ni,ヌ:nu,ネ:ne,ノ:no"


def _ja_symbols():
    h = pairs(HIRA, "平假名", "hiragana")
    k = pairs(KATA, "片假名", "katakana")
    return {"u1": h[:25], "u2": h[25:] + k}


def _ko_symbols():
    u1 = pairs("ㄱ:g,ㄴ:n,ㄷ:d,ㄹ:r,ㅁ:m,ㅂ:b,ㅅ:s,ㅇ:ng,ㅈ:j,ㅊ:ch,ㅋ:k,ㅌ:t,ㅍ:p,ㅎ:h", "辅音", "consonant")
    u2 = pairs("ㅏ:a,ㅑ:ya,ㅓ:eo,ㅕ:yeo,ㅗ:o,ㅛ:yo,ㅜ:u,ㅠ:yu,ㅡ:eu,ㅣ:i", "元音", "vowel")
    for syl, ro in [("가", "ga"), ("나", "na"), ("다", "da"), ("라", "ra"), ("마", "ma"), ("바", "ba")]:
        u2.append(sym(syl, ro, syl, "拼读 " + syl, "syllable " + syl))
    return {"u1": u1, "u2": u2}


SYMBOLS = {
    "zh": _zh_symbols(), "yue": _yue_symbols(), "en": _en_symbols(),
    "es": _es_symbols(), "de": _de_symbols(), "fr": _fr_symbols(),
    "ru": _ru_symbols(), "ja": _ja_symbols(), "ko": _ko_symbols(),
}
# 泰语 / 世界语 / 阿伊努语的文字与发音单元
from side_courses import (AIN_SYMBOLS, AIN_UNITS, EO_SYMBOLS, EO_UNITS,
                          TH_SYMBOLS, TH_UNITS)
SYMBOLS["th"] = TH_SYMBOLS
SYMBOLS["eo"] = EO_SYMBOLS
SYMBOLS["ain"] = AIN_SYMBOLS
SIDE_UNITS = {"th": TH_UNITS, "eo": EO_UNITS, "ain": AIN_UNITS}

# ===== 新语言包：藏 / 蒙 / 维（正式语言）+ 壮（活动语言）=====
from new_langs import NEW_LANGS, NEW_META, NEW_SYMBOLS, NEW_UNITS
LANGS.update(NEW_LANGS)
SYMBOLS.update(NEW_SYMBOLS)
SIDE_UNITS.update(NEW_UNITS)

# 活动语言的进阶内容 + 土家语采用 1983 年彭秀模、叶德书等人创制的《土家语拼音方案》
from activity_ext import (ACT_PHRASES, ACT_SENTENCES, ACT_EXTRA_UNITS, ACT_META,
                          TJI_SYMBOLS, TJI_UNITS)
SYMBOLS["tji"] = TJI_SYMBOLS
SIDE_UNITS["tji"] = TJI_UNITS

# ===== 2.1 新增：20 门世界语言 + 夏威夷语（活动语言）=====
from world_langs import (WORLD_LANGS, WORLD_META, WORLD_SYMBOLS, WORLD_UNITS,
                         HAW_LANG, HAW_EXTRA)
LANGS.update(WORLD_LANGS)
LANGS["haw"] = HAW_LANG
SYMBOLS.update(WORLD_SYMBOLS)
SIDE_UNITS.update(WORLD_UNITS)
ACT_EXTRA_UNITS["haw"] = HAW_EXTRA

# ===== 3.0 新增：7 门汉语方言（正式语言）+ 盲文（活动语言）=====
from v3_langs import V3_LANGS, V3_META, V3_SYMBOLS, V3_UNITS
LANGS.update(V3_LANGS)
SYMBOLS.update(V3_SYMBOLS)
SIDE_UNITS.update(V3_UNITS)

# ===== 3.1 追加：30 门欧洲 / 中亚 / 东南亚 / 原住民语言（6 单元，无内嵌音色）=====
from v31_langs import V31_LANGS, V31_META, V31_SYMBOLS, V31_UNITS
LANGS.update(V31_LANGS)
SYMBOLS.update(V31_SYMBOLS)
SIDE_UNITS.update(V31_UNITS)

# ===== 3.5 新增：汉音汉语（唐代中古汉语拟音，活动语言）=====
from hanyin_data import HANYIN_LANG, HANYIN_META, HANYIN_SYMBOLS, HANYIN_UNITS
LANGS["ltc"] = HANYIN_LANG
SYMBOLS["ltc"] = HANYIN_SYMBOLS
SIDE_UNITS["ltc"] = HANYIN_UNITS

# 3.5：汉音汉语读音已确定（与韩语读音同类）→ 走统一韩语声库，不另设声库；
# 朗读文本按中古音拟音由 hanyin_ko.py 转写。只有尾音不确定的语言才自设声库。
from voicebank import VOICEBANK, speak_text
for _lg, _p in VOICEBANK.items():
    if _lg in LANGS:
        LANGS[_lg]["voice"] = _p["voice"]
        LANGS[_lg]["bank"] = _p["name"]

from wenyan_data import WENYAN

# ===== 每单元的"词组 + 语法 + 句子"扩展内容 =====
# 单元 3-20：九门语言通用；21-30：只有英语课程会用到
try:
    from units_ext import EXT, EXT_EN
except ImportError:                                   # 还没写内容时也能跑
    EXT, EXT_EN = {}, {}

from grammar_ladder import ladder, rung_for

KIND_WORD, KIND_PHRASE, KIND_GRAMMAR, KIND_SENTENCE = "w", "p", "g", "s"

# ===== 主题词汇（单元 3-20，每单元 10 个概念）=====
UNITS = {}

UNITS[3] = [  # 数字
    K(("一", "yī"), ("one", "wʌn"), ("いち", "いち", "ichi"), ("하나", "hana"), ("uno", "ˈuno"), ("eins", "aɪns"), ("一", "jat1"), ("un", "œ̃"), ("один", "ɐˈdʲin")),
    K(("二", "èr"), ("two", "tuː"), ("に", "に", "ni"), ("둘", "dul"), ("dos", "dos"), ("zwei", "tsvaɪ"), ("二", "ji6"), ("deux", "dø"), ("два", "dva")),
    K(("三", "sān"), ("three", "θriː"), ("さん", "さん", "san"), ("셋", "set"), ("tres", "tɾes"), ("drei", "dʁaɪ"), ("三", "saam1"), ("trois", "tʁwa"), ("три", "tri")),
    K(("四", "sì"), ("four", "fɔː"), ("よん", "よん", "yon"), ("넷", "net"), ("cuatro", "ˈkwatɾo"), ("vier", "fiːɐ"), ("四", "sei3"), ("quatre", "katʁ"), ("четыре", "tɕɪˈtɨrʲɪ")),
    K(("五", "wǔ"), ("five", "faɪv"), ("ご", "ご", "go"), ("다섯", "daseot"), ("cinco", "ˈθinko"), ("fünf", "fʏnf"), ("五", "ng5"), ("cinq", "sɛ̃k"), ("пять", "pʲatʲ")),
    K(("六", "liù"), ("six", "sɪks"), ("ろく", "ろく", "roku"), ("여섯", "yeoseot"), ("seis", "sejs"), ("sechs", "zɛks"), ("六", "luk6"), ("six", "sis"), ("шесть", "ʂɛstʲ")),
    K(("七", "qī"), ("seven", "ˈsɛvn"), ("なな", "なな", "nana"), ("일곱", "ilgop"), ("siete", "ˈsjete"), ("sieben", "ˈziːbn̩"), ("七", "cat1"), ("sept", "sɛt"), ("семь", "sʲemʲ")),
    K(("八", "bā"), ("eight", "eɪt"), ("はち", "はち", "hachi"), ("여덟", "yeodeol"), ("ocho", "ˈotʃo"), ("acht", "axt"), ("八", "baat3"), ("huit", "ɥit"), ("восемь", "ˈvosʲɪmʲ")),
    K(("九", "jiǔ"), ("nine", "naɪn"), ("きゅう", "きゅう", "kyū"), ("아홉", "ahop"), ("nueve", "ˈnweβe"), ("neun", "nɔʏn"), ("九", "gau2"), ("neuf", "nœf"), ("девять", "ˈdʲevʲɪtʲ")),
    K(("十", "shí"), ("ten", "tɛn"), ("じゅう", "じゅう", "jū"), ("열", "yeol"), ("diez", "djeθ"), ("zehn", "tseːn"), ("十", "sap6"), ("dix", "dis"), ("десять", "ˈdʲesʲɪtʲ")),
]

UNITS[4] = [  # 问候
    K(("你好", "nǐ hǎo"), ("hello", "həˈloʊ"), ("こんにちは", "こんにちは", "konnichiwa"), ("안녕하세요", "annyeonghaseyo"), ("hola", "ˈola"), ("hallo", "haˈloː"), ("你好", "nei5 hou2"), ("bonjour", "bɔ̃ʒuʁ"), ("привет", "prʲɪˈvʲet")),
    K(("早上好", "zǎo shang hǎo"), ("good morning", "ɡʊd ˈmɔːnɪŋ"), ("おはよう", "おはよう", "ohayō"), ("좋은 아침", "joeun achim"), ("buenos días", "ˈbwenos ˈdias"), ("guten Morgen", "ˈɡuːtn̩ ˈmɔʁɡn̩"), ("早晨", "zou2 san4"), ("bonjour", "bɔ̃ʒuʁ"), ("доброе утро", "ˈdobrəjə ˈutrə")),
    K(("晚上好", "wǎn shang hǎo"), ("good evening", "ɡʊd ˈiːvnɪŋ"), ("こんばんは", "こんばんは", "konbanwa"), ("좋은 저녁", "joeun jeonyeok"), ("buenas tardes", "ˈbwenas ˈtaɾðes"), ("guten Abend", "ˈɡuːtn̩ ˈaːbn̩t"), ("晚上好", "maan5 seong6 hou2"), ("bonsoir", "bɔ̃swaʁ"), ("добрый вечер", "ˈdobrɨj ˈvʲetɕɪr")),
    K(("再见", "zài jiàn"), ("goodbye", "ɡʊdˈbaɪ"), ("さようなら", "さようなら", "sayōnara"), ("안녕히 가세요", "annyeonghi gaseyo"), ("adiós", "aˈðjos"), ("auf Wiedersehen", "aʊf ˈviːdɐzeːən"), ("再見", "zoi3 gin3"), ("au revoir", "o ʁəvwaʁ"), ("до свидания", "də svʲɪˈdanʲɪjə")),
    K(("谢谢", "xiè xie"), ("thank you", "θæŋk juː"), ("ありがとう", "ありがとう", "arigatō"), ("감사합니다", "gamsahamnida"), ("gracias", "ˈɡɾaθjas"), ("danke", "ˈdaŋkə"), ("多謝", "do1 ze6"), ("merci", "mɛʁsi"), ("спасибо", "spɐˈsʲibə")),
    K(("请", "qǐng"), ("please", "pliːz"), ("お願いします", "おねがいします", "onegai shimasu"), ("부탁합니다", "butakhamnida"), ("por favor", "poɾ faˈβoɾ"), ("bitte", "ˈbɪtə"), ("請", "ceng2"), ("s'il vous plaît", "sil vu plɛ"), ("пожалуйста", "pɐˈʐaləstə")),
    K(("对不起", "duì bu qǐ"), ("sorry", "ˈsɒri"), ("ごめんなさい", "ごめんなさい", "gomen nasai"), ("죄송합니다", "joesonghamnida"), ("lo siento", "lo ˈsjento"), ("entschuldigung", "ɛntˈʃʊldɪɡʊŋ"), ("對唔住", "deoi3 m4 zyu6"), ("désolé", "dezɔle"), ("извините", "ɪzvʲɪˈnʲitʲɪ")),
    K(("是", "shì"), ("yes", "jɛs"), ("はい", "はい", "hai"), ("네", "ne"), ("sí", "si"), ("ja", "jaː"), ("係", "hai6"), ("oui", "wi"), ("да", "da")),
    K(("不", "bù"), ("no", "noʊ"), ("いいえ", "いいえ", "iie"), ("아니요", "aniyo"), ("no", "no"), ("nein", "naɪn"), ("唔係", "m4 hai6"), ("non", "nɔ̃"), ("нет", "nʲet")),
    K(("没关系", "méi guān xi"), ("it's okay", "ɪts oʊˈkeɪ"), ("大丈夫", "だいじょうぶ", "daijōbu"), ("괜찮아요", "gwaenchanayo"), ("no pasa nada", "no ˈpasa ˈnaða"), ("kein Problem", "kaɪn pʁoˈbleːm"), ("唔緊要", "m4 gan2 jiu3"), ("ce n'est rien", "sə nɛ ʁjɛ̃"), ("ничего страшного", "nʲɪtɕɪˈvo ˈstraʂnəvə")),
]

UNITS[5] = [  # 人称与自我介绍
    K(("我", "wǒ"), ("I", "aɪ"), ("私", "わたし", "watashi"), ("나", "na"), ("yo", "ʝo"), ("ich", "ɪç"), ("我", "ngo5"), ("je", "ʒə"), ("я", "ja")),
    K(("你", "nǐ"), ("you", "juː"), ("あなた", "あなた", "anata"), ("당신", "dangsin"), ("tú", "tu"), ("du", "duː"), ("你", "nei5"), ("tu", "ty"), ("ты", "tɨ")),
    K(("他", "tā"), ("he", "hiː"), ("彼", "かれ", "kare"), ("그", "geu"), ("él", "el"), ("er", "eːɐ"), ("佢", "keoi5"), ("il", "il"), ("он", "on")),
    K(("她", "tā"), ("she", "ʃiː"), ("彼女", "かのじょ", "kanojo"), ("그녀", "geunyeo"), ("ella", "ˈeʝa"), ("sie", "ziː"), ("佢", "keoi5"), ("elle", "ɛl"), ("она", "ɐˈna")),
    K(("我们", "wǒ men"), ("we", "wiː"), ("私たち", "わたしたち", "watashitachi"), ("우리", "uri"), ("nosotros", "noˈsotɾos"), ("wir", "viːɐ"), ("我哋", "ngo5 dei6"), ("nous", "nu"), ("мы", "mɨ")),
    K(("他们", "tā men"), ("they", "ðeɪ"), ("彼ら", "かれら", "karera"), ("그들", "geudeul"), ("ellos", "ˈeʝos"), ("sie", "ziː"), ("佢哋", "keoi5 dei6"), ("ils", "il"), ("они", "ɐˈnʲi")),
    K(("我的", "wǒ de"), ("my", "maɪ"), ("私の", "わたしの", "watashi no"), ("나의", "naui"), ("mi", "mi"), ("mein", "maɪn"), ("我嘅", "ngo5 ge3"), ("mon", "mɔ̃"), ("мой", "moj")),
    K(("名字", "míng zi"), ("name", "neɪm"), ("名前", "なまえ", "namae"), ("이름", "ireum"), ("nombre", "ˈnom.bɾe"), ("Name", "ˈnaːmə"), ("名", "meng2"), ("nom", "nɔ̃"), ("имя", "ˈimʲə")),
    K(("你叫什么名字？", "nǐ jiào shén me míng zi"), ("What's your name?", "wʌts jɔː neɪm"), ("お名前は何ですか？", "おなまえはなんですか", "onamae wa nan desu ka"), ("이름이 뭐예요?", "ireumi mwoyeyo"), ("¿Cómo te llamas?", "ˈkomo te ˈʝamas"), ("Wie heißt du?", "viː haɪst duː"), ("你叫咩名？", "nei5 giu3 me1 meng2"), ("Comment tu t'appelles ?", "kɔmɑ̃ ty tapɛl"), ("Как тебя зовут?", "kak tʲɪˈbʲa zɐˈvut")),
    K(("很高兴认识你", "hěn gāo xìng rèn shi nǐ"), ("nice to meet you", "naɪs tuː miːt juː"), ("はじめまして", "はじめまして", "hajimemashite"), ("만나서 반갑습니다", "mannaseo bangapseumnida"), ("mucho gusto", "ˈmutʃo ˈɡusto"), ("freut mich", "fʁɔʏt mɪç"), ("好高興識到你", "hou2 gou1 hing3 sik1 dou3 nei5"), ("enchanté", "ɑ̃ʃɑ̃te"), ("очень приятно", "ˈotɕɪnʲ prʲɪˈjatnə")),
]

UNITS[6] = [  # 家庭与朋友
    K(("妈妈", "mā ma"), ("mother", "ˈmʌðɐ"), ("母", "はは", "haha"), ("어머니", "eomeoni"), ("madre", "ˈmaðɾe"), ("Mutter", "ˈmʊtɐ"), ("媽媽", "maa4 maa1"), ("mère", "mɛʁ"), ("мать", "matʲ")),
    K(("爸爸", "bà ba"), ("father", "ˈfɑːðɐ"), ("父", "ちち", "chichi"), ("아버지", "abeoji"), ("padre", "ˈpaðɾe"), ("Vater", "ˈfaːtɐ"), ("爸爸", "baa4 baa1"), ("père", "pɛʁ"), ("отец", "ɐˈtʲets")),
    K(("家庭", "jiā tíng"), ("family", "ˈfæməli"), ("家族", "かぞく", "kazoku"), ("가족", "gajok"), ("familia", "faˈmilia"), ("Familie", "faˈmiːliə"), ("家庭", "gaa1 ting4"), ("famille", "famij"), ("семья", "sʲɪˈmʲja")),
    K(("朋友", "péng you"), ("friend", "frɛnd"), ("友達", "ともだち", "tomodachi"), ("친구", "chingu"), ("amigo", "aˈmiɣo"), ("Freund", "fʁɔʏnt"), ("朋友", "pang4 jau5"), ("ami", "ami"), ("друг", "druk")),
    K(("哥哥", "gē ge"), ("older brother", "ˈoʊldɐ ˈbɹʌðɐ"), ("兄", "あに", "ani"), ("형", "hyeong"), ("hermano mayor", "eɾˈmano maˈʝoɾ"), ("älterer Bruder", "ˈɛltəʁɐ ˈbʁuːdɐ"), ("哥哥", "go1 go1"), ("frère aîné", "fʁɛʁ ɛne"), ("старший брат", "ˈstarʂɨj brat")),
    K(("姐姐", "jiě jie"), ("older sister", "ˈoʊldɐ ˈsɪstɐ"), ("姉", "あね", "ane"), ("누나", "nuna"), ("hermana mayor", "eɾˈmana maˈʝoɾ"), ("ältere Schwester", "ˈɛltəʁə ˈʃvɛstɐ"), ("姐姐", "ze2 ze1"), ("sœur aînée", "sœʁ ɛne"), ("старшая сестра", "ˈstarʂəjə sʲɪˈstra")),
    K(("儿子", "ér zi"), ("son", "sʌn"), ("息子", "むすこ", "musuko"), ("아들", "adeul"), ("hijo", "ˈiɣo"), ("Sohn", "zoːn"), ("仔", "zai2"), ("fils", "fis"), ("сын", "sɨn")),
    K(("女儿", "nǚ ér"), ("daughter", "ˈdɔːtɐ"), ("娘", "むすめ", "musume"), ("딸", "ttal"), ("hija", "ˈiɣa"), ("Tochter", "ˈtɔxtɐ"), ("女", "neoi5"), ("fille", "fij"), ("дочь", "dotɕ")),
    K(("孩子", "hái zi"), ("child", "tʃaɪld"), ("子供", "こども", "kodomo"), ("아이", "ai"), ("niño", "ˈniɲo"), ("Kind", "kɪnt"), ("細路", "sai3 lou6"), ("enfant", "ɑ̃fɑ̃"), ("ребёнок", "rʲɪˈbʲonək")),
    K(("父母", "fù mǔ"), ("parents", "ˈpɛəɹənts"), ("両親", "りょうしん", "ryōshin"), ("부모", "bumo"), ("padres", "ˈpaðɾes"), ("Eltern", "ˈɛltɐn"), ("父母", "fu6 mou5"), ("parents", "paʁɑ̃"), ("родители", "rɐˈdʲitʲɪlʲɪ")),
]

UNITS[7] = [  # 食物与饮料
    K(("水", "shuǐ"), ("water", "ˈwɔːtɐ"), ("水", "みず", "mizu"), ("물", "mul"), ("agua", "ˈaɣwa"), ("Wasser", "ˈvasɐ"), ("水", "seoi2"), ("eau", "o"), ("вода", "vɐˈda")),
    K(("面包", "miàn bāo"), ("bread", "brɛd"), ("パン", "パン", "pan"), ("빵", "ppang"), ("pan", "pan"), ("Brot", "bʁoːt"), ("麵包", "min6 baau1"), ("pain", "pɛ̃"), ("хлеб", "xlʲep")),
    K(("米饭", "mǐ fàn"), ("rice", "raɪs"), ("ご飯", "ごはん", "gohan"), ("밥", "bap"), ("arroz", "aˈroθ"), ("Reis", "ʁaɪs"), ("飯", "faan6"), ("riz", "ʁi"), ("рис", "rʲis")),
    K(("肉", "ròu"), ("meat", "miːt"), ("肉", "にく", "niku"), ("고기", "gogi"), ("carne", "ˈkaɾne"), ("Fleisch", "flaɪʃ"), ("肉", "juk6"), ("viande", "vjɑ̃d"), ("мясо", "ˈmʲasə")),
    K(("鱼", "yú"), ("fish", "fɪʃ"), ("魚", "さかな", "sakana"), ("생선", "saengseon"), ("pescado", "pesˈkaðo"), ("Fisch", "fɪʃ"), ("魚", "jyu2"), ("poisson", "pwasɔ̃"), ("рыба", "ˈrɨbə")),
    K(("鸡蛋", "jī dàn"), ("egg", "ɛɡ"), ("卵", "たまご", "tamago"), ("달걀", "dalgyal"), ("huevo", "ˈweβo"), ("Ei", "aɪ"), ("雞蛋", "gai1 daan6"), ("œuf", "œf"), ("яйцо", "jɪjˈtso")),
    K(("牛奶", "niú nǎi"), ("milk", "mɪlk"), ("牛乳", "ぎゅうにゅう", "gyūnyū"), ("우유", "uyu"), ("leche", "ˈletʃe"), ("Milch", "mɪlç"), ("牛奶", "ngau4 naai5"), ("lait", "lɛ"), ("молоко", "məlɐˈko")),
    K(("茶", "chá"), ("tea", "tiː"), ("お茶", "おちゃ", "ocha"), ("차", "cha"), ("té", "te"), ("Tee", "teː"), ("茶", "caa4"), ("thé", "te"), ("чай", "tɕaj")),
    K(("咖啡", "kā fēi"), ("coffee", "ˈkɒfi"), ("コーヒー", "コーヒー", "kōhī"), ("커피", "keopi"), ("café", "kaˈfe"), ("Kaffee", "ˈkafe"), ("咖啡", "gaa3 fe1"), ("café", "kafe"), ("кофе", "ˈkofʲɪ")),
    K(("水果", "shuǐ guǒ"), ("fruit", "fruːt"), ("果物", "くだもの", "kudamono"), ("과일", "gwail"), ("fruta", "ˈfɾuta"), ("Obst", "oːpst"), ("生果", "sang1 gwo2"), ("fruit", "fʁɥi"), ("фрукт", "frukt")),
]

UNITS[8] = [  # 颜色与形状
    K(("红色", "hóng sè"), ("red", "rɛd"), ("赤", "あか", "aka"), ("빨강", "ppalgang"), ("rojo", "ˈroxo"), ("rot", "ʁoːt"), ("紅色", "hung4 sik1"), ("rouge", "ʁuʒ"), ("красный", "ˈkrasnɨj")),
    K(("蓝色", "lán sè"), ("blue", "bluː"), ("青", "あお", "ao"), ("파랑", "parang"), ("azul", "aˈθul"), ("blau", "blaʊ"), ("藍色", "laam4 sik1"), ("bleu", "blø"), ("синий", "ˈsʲinʲɪj")),
    K(("绿色", "lǜ sè"), ("green", "ɡɹiːn"), ("緑", "みどり", "midori"), ("초록", "chorok"), ("verde", "ˈbeɾðe"), ("grün", "ɡʁyːn"), ("綠色", "luk6 sik1"), ("vert", "vɛʁ"), ("зелёный", "zʲɪˈlʲonɨj")),
    K(("黄色", "huáng sè"), ("yellow", "ˈjɛloʊ"), ("黄色", "きいろ", "kiiro"), ("노랑", "norang"), ("amarillo", "amaˈɾiʎo"), ("gelb", "ɡɛlp"), ("黃色", "wong4 sik1"), ("jaune", "ʒon"), ("жёлтый", "ˈʐoltɨj")),
    K(("黑色", "hēi sè"), ("black", "blæk"), ("黒", "くろ", "kuro"), ("검정", "geomjeong"), ("negro", "ˈneɣɾo"), ("schwarz", "ʃvaʁts"), ("黑色", "hak1 sik1"), ("noir", "nwaʁ"), ("чёрный", "ˈtɕɵrnɨj")),
    K(("白色", "bái sè"), ("white", "waɪt"), ("白", "しろ", "shiro"), ("하양", "hayang"), ("blanco", "ˈblaŋko"), ("weiß", "vaɪs"), ("白色", "baak6 sik1"), ("blanc", "blɑ̃"), ("белый", "ˈbʲelɨj")),
    K(("圆形", "yuán xíng"), ("circle", "ˈsɜːkl"), ("丸", "まる", "maru"), ("원", "won"), ("círculo", "ˈθiɾkulo"), ("Kreis", "kʁaɪs"), ("圓形", "jyun4 jing4"), ("cercle", "sɛʁkl"), ("круг", "kruk")),
    K(("方形", "fāng xíng"), ("square", "skwɛə"), ("四角", "しかく", "shikaku"), ("네모", "nemo"), ("cuadrado", "kwaˈðɾaðo"), ("Quadrat", "kvaˈdʁaːt"), ("方形", "fong1 jing4"), ("carré", "kaʁe"), ("квадрат", "kvɐˈdrat")),
    K(("星", "xīng"), ("star", "stɑː"), ("星", "ほし", "hoshi"), ("별", "byeol"), ("estrella", "esˈtɾeʎa"), ("Stern", "ʃtɛʁn"), ("星", "sing1"), ("étoile", "etwal"), ("звезда", "zvʲɪzˈda")),
    K(("心", "xīn"), ("heart", "hɑːt"), ("心", "こころ", "kokoro"), ("심장", "simjang"), ("corazón", "koɾaˈθon"), ("Herz", "hɛʁts"), ("心", "sam1"), ("cœur", "kœʁ"), ("сердце", "ˈsʲɛrtsə")),
]

UNITS[9] = [  # 时间与日期
    K(("今天", "jīn tiān"), ("today", "təˈdeɪ"), ("今日", "きょう", "kyō"), ("오늘", "oneul"), ("hoy", "oi"), ("heute", "ˈhɔʏtə"), ("今日", "gam1 jat6"), ("aujourd'hui", "oʒuʁdɥi"), ("сегодня", "sʲɪˈvodnʲə")),
    K(("明天", "míng tiān"), ("tomorrow", "təˈmɒroʊ"), ("明日", "あした", "ashita"), ("내일", "naeil"), ("mañana", "maˈɲana"), ("morgen", "ˈmɔʁɡn̩"), ("聽日", "ting1 jat6"), ("demain", "dəmɛ̃"), ("завтра", "ˈzaftrə")),
    K(("昨天", "zuó tiān"), ("yesterday", "ˈjɛstədeɪ"), ("昨日", "きのう", "kinō"), ("어제", "eoje"), ("ayer", "aˈʝeɾ"), ("gestern", "ˈɡɛstɐn"), ("昨日", "kam4 jat6"), ("hier", "jɛʁ"), ("вчера", "ftɕɪˈra")),
    K(("现在", "xiàn zài"), ("now", "naʊ"), ("今", "いま", "ima"), ("지금", "jigeum"), ("ahora", "aˈoɾa"), ("jetzt", "jɛtst"), ("而家", "ji4 gaa1"), ("maintenant", "mɛ̃tnɑ̃"), ("сейчас", "sʲɪjˈtɕas")),
    K(("小时", "xiǎo shí"), ("hour", "aʊə"), ("時間", "じかん", "jikan"), ("시간", "sigan"), ("hora", "ˈoɾa"), ("Stunde", "ˈʃtʊndə"), ("鐘", "zung1"), ("heure", "œʁ"), ("час", "tɕas")),
    K(("分钟", "fēn zhōng"), ("minute", "ˈmɪnɪt"), ("分", "ふん", "fun"), ("분", "bun"), ("minuto", "miˈnuto"), ("Minute", "miˈnuːtə"), ("分鐘", "fan1 zung1"), ("minute", "minyt"), ("минута", "mʲɪˈnutə")),
    K(("天", "tiān"), ("day", "deɪ"), ("日", "ひ", "hi"), ("날", "nal"), ("día", "ˈdia"), ("Tag", "taːk"), ("日", "jat6"), ("jour", "ʒuʁ"), ("день", "dʲenʲ")),
    K(("星期", "xīng qī"), ("week", "wiːk"), ("週", "しゅう", "shū"), ("주", "ju"), ("semana", "seˈmana"), ("Woche", "ˈvɔxə"), ("星期", "sing1 kei4"), ("semaine", "səmɛn"), ("неделя", "nʲɪˈdʲelʲə")),
    K(("月", "yuè"), ("month", "mʌnθ"), ("月", "つき", "tsuki"), ("달", "dal"), ("mes", "mes"), ("Monat", "ˈmoːnat"), ("月", "jyut6"), ("mois", "mwa"), ("месяц", "ˈmʲesʲɪts")),
    K(("年", "nián"), ("year", "jɪə"), ("年", "とし", "toshi"), ("해", "hae"), ("año", "ˈaɲo"), ("Jahr", "jaːɐ"), ("年", "nin4"), ("an", "ɑ̃"), ("год", "ɡot")),
]

UNITS[10] = [  # 动物与自然
    K(("狗", "gǒu"), ("dog", "dɒɡ"), ("犬", "いぬ", "inu"), ("개", "gae"), ("perro", "ˈpero"), ("Hund", "hʊnt"), ("狗", "gau2"), ("chien", "ʃjɛ̃"), ("собака", "sɐˈbakə")),
    K(("猫", "māo"), ("cat", "kæt"), ("猫", "ねこ", "neko"), ("고양이", "goyangi"), ("gato", "ˈɡato"), ("Katze", "ˈkatsə"), ("貓", "maau1"), ("chat", "ʃa"), ("кошка", "ˈkoʂkə")),
    K(("鸟", "niǎo"), ("bird", "bɜːd"), ("鳥", "とり", "tori"), ("새", "sae"), ("pájaro", "ˈpaxaɾo"), ("Vogel", "ˈfoːɡl̩"), ("雀", "zoek3"), ("oiseau", "wazo"), ("птица", "ˈptʲitsə")),
    K(("马", "mǎ"), ("horse", "hɔːs"), ("馬", "うま", "uma"), ("말", "mal"), ("caballo", "kaˈβaʎo"), ("Pferd", "pfeːɐt"), ("馬", "maa5"), ("cheval", "ʃəval"), ("лошадь", "ˈloʂətʲ")),
    K(("牛", "niú"), ("cow", "kaʊ"), ("牛", "うし", "ushi"), ("소", "so"), ("vaca", "ˈbaka"), ("Kuh", "kuː"), ("牛", "ngau4"), ("vache", "vaʃ"), ("корова", "kɐˈrovə")),
    K(("树", "shù"), ("tree", "triː"), ("木", "き", "ki"), ("나무", "namu"), ("árbol", "ˈaɾβol"), ("Baum", "baʊm"), ("樹", "syu6"), ("arbre", "aʁbʁ"), ("дерево", "ˈdʲerʲɪvə")),
    K(("花", "huā"), ("flower", "ˈflaʊə"), ("花", "はな", "hana"), ("꽃", "kkot"), ("flor", "floɾ"), ("Blume", "ˈbluːmə"), ("花", "faa1"), ("fleur", "flœʁ"), ("цветок", "tsʲvʲɪˈtok")),
    K(("太阳", "tài yáng"), ("sun", "sʌn"), ("太陽", "たいよう", "taiyō"), ("해", "hae"), ("sol", "sol"), ("Sonne", "ˈzɔnə"), ("太陽", "taai3 joeng4"), ("soleil", "sɔlɛj"), ("солнце", "ˈsontsə")),
    K(("月亮", "yuè liang"), ("moon", "muːn"), ("月", "つき", "tsuki"), ("달", "dal"), ("luna", "ˈluna"), ("Mond", "moːnt"), ("月亮", "jyut6 loeng6"), ("lune", "lyn"), ("луна", "luˈna")),
    K(("山", "shān"), ("mountain", "ˈmaʊntɪn"), ("山", "やま", "yama"), ("산", "san"), ("montaña", "monˈtaɲa"), ("Berg", "bɛʁk"), ("山", "saan1"), ("montagne", "mɔ̃taɲ"), ("гора", "ɡɐˈra")),
]

UNITS[11] = [  # 身体与健康
    K(("头", "tóu"), ("head", "hɛd"), ("頭", "あたま", "atama"), ("머리", "meori"), ("cabeza", "kaˈβeθa"), ("Kopf", "kɔpf"), ("頭", "tau4"), ("tête", "tɛt"), ("голова", "ɡəlɐˈva")),
    K(("眼睛", "yǎn jing"), ("eye", "aɪ"), ("目", "め", "me"), ("눈", "nun"), ("ojo", "ˈoxo"), ("Auge", "ˈaʊɡə"), ("眼", "ngaan5"), ("œil", "œj"), ("глаз", "ɡlas")),
    K(("耳朵", "ěr duo"), ("ear", "ɪə"), ("耳", "みみ", "mimi"), ("귀", "gwi"), ("oreja", "oˈɾexa"), ("Ohr", "oːɐ"), ("耳", "ji5"), ("oreille", "ɔʁɛj"), ("ухо", "ˈuxə")),
    K(("鼻子", "bí zi"), ("nose", "noʊz"), ("鼻", "はな", "hana"), ("코", "ko"), ("nariz", "naˈɾiθ"), ("Nase", "ˈnaːzə"), ("鼻", "bei6"), ("nez", "ne"), ("нос", "nos")),
    K(("嘴", "zuǐ"), ("mouth", "maʊθ"), ("口", "くち", "kuchi"), ("입", "ip"), ("boca", "ˈboka"), ("Mund", "mʊnt"), ("嘴", "zeoi2"), ("bouche", "buʃ"), ("рот", "rot")),
    K(("手", "shǒu"), ("hand", "hænd"), ("手", "て", "te"), ("손", "son"), ("mano", "ˈmano"), ("Hand", "hant"), ("手", "sau2"), ("main", "mɛ̃"), ("рука", "rʊˈka")),
    K(("脚", "jiǎo"), ("foot", "fʊt"), ("足", "あし", "ashi"), ("발", "bal"), ("pie", "pje"), ("Fuß", "fuːs"), ("腳", "goek3"), ("pied", "pje"), ("нога", "nɐˈɡa")),
    K(("医生", "yī shēng"), ("doctor", "ˈdɒktə"), ("医者", "いしゃ", "isha"), ("의사", "uisa"), ("médico", "ˈmeðiko"), ("Arzt", "aːtst"), ("醫生", "ji1 sang1"), ("médecin", "medsɛ̃"), ("врач", "vratɕ")),
    K(("健康", "jiàn kāng"), ("healthy", "ˈhɛlθi"), ("健康", "けんこう", "kenkō"), ("건강", "geongang"), ("sano", "ˈsano"), ("gesund", "ɡəˈzʊnt"), ("健康", "gin6 hong1"), ("sain", "sɛ̃"), ("здоровый", "zdɐˈrovɨj")),
    K(("生病", "shēng bìng"), ("sick", "sɪk"), ("病気", "びょうき", "byōki"), ("아픈", "apeun"), ("enfermo", "emˈfeɾmo"), ("krank", "kʁaŋk"), ("病", "beng6"), ("malade", "malad"), ("больной", "bɐlʲˈnoj")),
]

UNITS[12] = [  # 衣物与购物
    K(("衣服", "yī fu"), ("clothes", "kloʊðz"), ("服", "ふく", "fuku"), ("옷", "ot"), ("ropa", "ˈropa"), ("Kleidung", "ˈklaɪdʊŋ"), ("衫", "saam1"), ("vêtements", "vɛtmɑ̃"), ("одежда", "ɐˈdʲeʐdə")),
    K(("衬衫", "chèn shān"), ("shirt", "ʃɜːt"), ("シャツ", "シャツ", "shatsu"), ("셔츠", "syeocheu"), ("camisa", "kaˈmisa"), ("Hemd", "hɛmt"), ("恤衫", "seot1 saam1"), ("chemise", "ʃəmiz"), ("рубашка", "rʊˈbaʂkə")),
    K(("鞋子", "xié zi"), ("shoes", "ʃuːz"), ("靴", "くつ", "kutsu"), ("신발", "sinbal"), ("zapatos", "θaˈpatos"), ("Schuhe", "ˈʃuːə"), ("鞋", "haai4"), ("chaussures", "ʃosyʁ"), ("обувь", "ˈobʊfʲ")),
    K(("帽子", "mào zi"), ("hat", "hæt"), ("帽子", "ぼうし", "bōshi"), ("모자", "moja"), ("sombrero", "somˈbɾeɾo"), ("Hut", "huːt"), ("帽", "mou6"), ("chapeau", "ʃapo"), ("шляпа", "ˈʂlʲapə")),
    K(("包", "bāo"), ("bag", "bæɡ"), ("かばん", "かばん", "kaban"), ("가방", "gabang"), ("bolso", "ˈbolso"), ("Tasche", "ˈtaʃə"), ("袋", "doi2"), ("sac", "sak"), ("сумка", "ˈsumkə")),
    K(("钱", "qián"), ("money", "ˈmʌni"), ("お金", "おかね", "okane"), ("돈", "don"), ("dinero", "diˈneɾo"), ("Geld", "ɡɛlt"), ("錢", "cin2"), ("argent", "aʁʒɑ̃"), ("деньги", "ˈdʲenʲɡʲɪ")),
    K(("价格", "jià gé"), ("price", "praɪs"), ("値段", "ねだん", "nedan"), ("가격", "gagyeok"), ("precio", "ˈpɾeθjo"), ("Preis", "pʁaɪs"), ("價錢", "gaa3 cin2"), ("prix", "pʁi"), ("цена", "tsʲɪˈna")),
    K(("便宜", "pián yi"), ("cheap", "tʃiːp"), ("安い", "やすい", "yasui"), ("싼", "ssan"), ("barato", "baˈɾato"), ("billig", "ˈbɪlɪç"), ("平", "peng4"), ("bon marché", "bɔ̃ maʁʃe"), ("дешёвый", "dʲɪˈʂovɨj")),
    K(("贵", "guì"), ("expensive", "ɪkˈspɛnsɪv"), ("高い", "たかい", "takai"), ("비싼", "bissan"), ("caro", "ˈkaɾo"), ("teuer", "ˈtɔʏɐ"), ("貴", "gwai3"), ("cher", "ʃɛʁ"), ("дорогой", "dərɐˈɡoj")),
    K(("买", "mǎi"), ("to buy", "tuː baɪ"), ("買う", "かう", "kau"), ("사다", "sada"), ("comprar", "komˈpɾaɾ"), ("kaufen", "ˈkaʊfn̩"), ("買", "maai5"), ("acheter", "aʃte"), ("покупать", "pəkʊˈpatʲ")),
]

UNITS[13] = [  # 住家与家具
    K(("房子", "fáng zi"), ("house", "haʊs"), ("家", "いえ", "ie"), ("집", "jip"), ("casa", "ˈkasa"), ("Haus", "haʊs"), ("屋", "uk1"), ("maison", "mɛzɔ̃"), ("дом", "dom")),
    K(("房间", "fáng jiān"), ("room", "ruːm"), ("部屋", "へや", "heya"), ("방", "bang"), ("habitación", "aβitaˈθjon"), ("Zimmer", "ˈtsɪmɐ"), ("房", "fong2"), ("chambre", "ʃɑ̃bʁ"), ("комната", "ˈkomnətə")),
    K(("门", "mén"), ("door", "dɔː"), ("ドア", "ドア", "doa"), ("문", "mun"), ("puerta", "ˈpweɾta"), ("Tür", "tyːɐ"), ("門", "mun4"), ("porte", "pɔʁt"), ("дверь", "dvʲerʲ")),
    K(("窗户", "chuāng hu"), ("window", "ˈwɪndoʊ"), ("窓", "まど", "mado"), ("창문", "changmun"), ("ventana", "benˈtana"), ("Fenster", "ˈfɛnstɐ"), ("窗", "coeng1"), ("fenêtre", "fənɛtʁ"), ("окно", "ɐkˈno")),
    K(("桌子", "zhuō zi"), ("table", "ˈteɪbl"), ("テーブル", "テーブル", "tēburu"), ("테이블", "teibeul"), ("mesa", "ˈmesa"), ("Tisch", "tɪʃ"), ("枱", "toi2"), ("table", "tabl"), ("стол", "stol")),
    K(("椅子", "yǐ zi"), ("chair", "tʃɛə"), ("椅子", "いす", "isu"), ("의자", "uija"), ("silla", "ˈsiʎa"), ("Stuhl", "ʃtuːl"), ("凳", "dang3"), ("chaise", "ʃɛz"), ("стул", "stul")),
    K(("床", "chuáng"), ("bed", "bɛd"), ("ベッド", "ベッド", "beddo"), ("침대", "chimdae"), ("cama", "ˈkama"), ("Bett", "bɛt"), ("床", "cong4"), ("lit", "li"), ("кровать", "krɐˈvatʲ")),
    K(("厨房", "chú fáng"), ("kitchen", "ˈkɪtʃɪn"), ("台所", "だいどころ", "daidokoro"), ("부엌", "bueok"), ("cocina", "koˈθina"), ("Küche", "ˈkʏçə"), ("廚房", "ceoi4 fong2"), ("cuisine", "kɥizin"), ("кухня", "ˈkuxnʲə")),
    K(("卫生间", "wèi shēng jiān"), ("bathroom", "ˈbɑːθruːm"), ("お手洗い", "おてあらい", "otearai"), ("화장실", "hwajangsil"), ("baño", "ˈbaɲo"), ("Badezimmer", "ˈbaːdətsɪmɐ"), ("廁所", "ci3 so2"), ("toilettes", "twalɛt"), ("ванная", "ˈvanːəjə")),
    K(("钥匙", "yào shi"), ("key", "kiː"), ("鍵", "かぎ", "kagi"), ("열쇠", "yeolsoe"), ("llave", "ˈʎaβe"), ("Schlüssel", "ˈʃlʏsl̩"), ("鎖匙", "so2 si4"), ("clé", "kle"), ("ключ", "klʲutɕ")),
]

UNITS[14] = [  # 学校与工作
    K(("学校", "xué xiào"), ("school", "skuːl"), ("学校", "がっこう", "gakkō"), ("학교", "hakgyo"), ("escuela", "esˈkwela"), ("Schule", "ˈʃuːlə"), ("學校", "hok6 haau6"), ("école", "ekɔl"), ("школа", "ˈʂkolə")),
    K(("老师", "lǎo shī"), ("teacher", "ˈtiːtʃə"), ("先生", "せんせい", "sensei"), ("선생님", "seonsaengnim"), ("maestro", "ˈmaestɾo"), ("Lehrer", "ˈleːʁɐ"), ("老師", "lou5 si1"), ("professeur", "pʁɔfɛsœʁ"), ("учитель", "ʊˈtɕitʲɪlʲ")),
    K(("学生", "xué shēng"), ("student", "ˈstjuːdnt"), ("学生", "がくせい", "gakusei"), ("학생", "haksaeng"), ("estudiante", "esthuˈðjante"), ("Student", "ʃtuˈdɛnt"), ("學生", "hok6 saang1"), ("étudiant", "etydjɑ̃"), ("студент", "stʊˈdʲent")),
    K(("书", "shū"), ("book", "bʊk"), ("本", "ほん", "hon"), ("책", "chaek"), ("libro", "ˈliβɾo"), ("Buch", "buːx"), ("書", "syu1"), ("livre", "livʁ"), ("книга", "ˈknʲiɡə")),
    K(("笔", "bǐ"), ("pen", "pɛn"), ("ペン", "ペン", "pen"), ("펜", "pen"), ("bolígrafo", "boˈliɣɾafo"), ("Stift", "ʃtɪft"), ("筆", "bat1"), ("stylo", "stilo"), ("ручка", "ˈrutɕkə")),
    K(("电脑", "diàn nǎo"), ("computer", "kəmˈpjuːtə"), ("パソコン", "パソコン", "pasokon"), ("컴퓨터", "keompyuteo"), ("ordenador", "oɾðenaˈðoɾ"), ("Computer", "kɔmˈpjuːtɐ"), ("電腦", "din6 nou5"), ("ordinateur", "ɔʁdinatœʁ"), ("компьютер", "kəmˈpjutʲɪr")),
    K(("工作", "gōng zuò"), ("job", "dʒɒb"), ("仕事", "しごと", "shigoto"), ("일", "il"), ("trabajo", "tɾaˈβaxo"), ("Arbeit", "ˈaʁbaɪt"), ("工", "hung1"), ("travail", "tʁavaj"), ("работа", "rɐˈbotə")),
    K(("办公室", "bàn gōng shì"), ("office", "ˈɒfɪs"), ("事務所", "じむしょ", "jimusho"), ("사무실", "samusil"), ("oficina", "ofiˈθina"), ("Büro", "byˈʁoː"), ("寫字樓", "se2 zi6 lau4"), ("bureau", "byʁo"), ("офис", "ˈofʲɪs")),
    K(("学习", "xué xí"), ("to learn", "tuː lɜːn"), ("学ぶ", "まなぶ", "manabu"), ("배우다", "baeuda"), ("aprender", "apɾenˈdeɾ"), ("lernen", "ˈlɛʁnən"), ("學", "hok6"), ("apprendre", "apʁɑ̃dʁ"), ("учиться", "ʊˈtɕitsə")),
    K(("上班", "shàng bān"), ("to work", "tuː wɜːk"), ("働く", "はたらく", "hataraku"), ("일하다", "ilhada"), ("trabajar", "tɾaβaˈxaɾ"), ("arbeiten", "ˈaʁbaɪtn̩"), ("返工", "faan1 gung1"), ("travailler", "tʁavaje"), ("работать", "rɐˈbotətʲ")),
]

UNITS[15] = [  # 交通与出行
    K(("汽车", "qì chē"), ("car", "kɑː"), ("車", "くるま", "kuruma"), ("자동차", "jadongcha"), ("coche", "ˈkotʃe"), ("Auto", "ˈaʊto"), ("車", "ce1"), ("voiture", "vwatyr"), ("машина", "mɐˈʂɨnə")),
    K(("公交车", "gōng jiāo chē"), ("bus", "bʌs"), ("バス", "バス", "basu"), ("버스", "beoseu"), ("autobús", "awtoˈβus"), ("Bus", "bʊs"), ("巴士", "baa1 si2"), ("bus", "bys"), ("автобус", "ɐfˈtobʊs")),
    K(("火车", "huǒ chē"), ("train", "treɪn"), ("電車", "でんしゃ", "densha"), ("기차", "gicha"), ("tren", "tɾen"), ("Zug", "tsuːk"), ("火車", "fo2 ce1"), ("train", "tʁɛ̃"), ("поезд", "ˈpojɪst")),
    K(("飞机", "fēi jī"), ("airplane", "ˈɛəpleɪn"), ("飛行機", "ひこうき", "hikōki"), ("비행기", "bihaenggi"), ("avión", "aˈβjon"), ("Flugzeug", "ˈfluːktsɔʏk"), ("飛機", "fei1 gei1"), ("avion", "avjɔ̃"), ("самолёт", "səmɐˈlʲot")),
    K(("自行车", "zì xíng chē"), ("bicycle", "ˈbaɪsɪkl"), ("自転車", "じてんしゃ", "jitensha"), ("자전거", "jajeongeo"), ("bicicleta", "biθiˈkleta"), ("Fahrrad", "ˈfaːʁat"), ("單車", "daan1 ce1"), ("vélo", "velo"), ("велосипед", "vʲɪləsʲɪˈpʲet")),
    K(("票", "piào"), ("ticket", "ˈtɪkɪt"), ("切符", "きっぷ", "kippu"), ("표", "pyo"), ("billete", "biˈʎete"), ("Fahrkarte", "ˈfaːɐkaʁtə"), ("飛", "fei1"), ("billet", "bilɛ"), ("билет", "bʲɪˈlʲet")),
    K(("路", "lù"), ("road", "roʊd"), ("道", "みち", "michi"), ("길", "gil"), ("carretera", "kareˈteɾa"), ("Straße", "ˈʃtʁaːsə"), ("路", "lou6"), ("route", "ʁut"), ("дорога", "dɐˈroɡə")),
    K(("车站", "chē zhàn"), ("station", "ˈsteɪʃn"), ("駅", "えき", "eki"), ("역", "yeok"), ("estación", "estaˈθjon"), ("Bahnhof", "ˈbaːnhoːf"), ("站", "zaam6"), ("gare", "ɡaʁ"), ("станция", "ˈstantsɨjə")),
    K(("去", "qù"), ("to go", "tuː ɡoʊ"), ("行く", "いく", "iku"), ("가다", "gada"), ("ir", "iɾ"), ("gehen", "ˈɡeːən"), ("去", "heoi3"), ("aller", "ale"), ("идти", "ɪtʲˈtʲi")),
    K(("远", "yuǎn"), ("far", "fɑː"), ("遠い", "とおい", "tōi"), ("먼", "meon"), ("lejos", "ˈlexos"), ("weit", "vaɪt"), ("遠", "jyun5"), ("loin", "lwɛ̃"), ("далеко", "dəlʲɪˈko")),
]

UNITS[16] = [  # 天气与季节
    K(("天气", "tiān qì"), ("weather", "ˈwɛðə"), ("天気", "てんき", "tenki"), ("날씨", "nalssi"), ("tiempo", "ˈtjempo"), ("Wetter", "ˈvɛtɐ"), ("天氣", "tin1 hei3"), ("temps", "tɑ̃"), ("погода", "pɐˈɡodə")),
    K(("雨", "yǔ"), ("rain", "reɪn"), ("雨", "あめ", "ame"), ("비", "bi"), ("lluvia", "ˈʎuβja"), ("Regen", "ˈʁeːɡn̩"), ("雨", "jyu5"), ("pluie", "plɥi"), ("дождь", "doʂtʲ")),
    K(("雪", "xuě"), ("snow", "snoʊ"), ("雪", "ゆき", "yuki"), ("눈", "nun"), ("nieve", "ˈnjeβe"), ("Schnee", "ʃneː"), ("雪", "syut3"), ("neige", "nɛʒ"), ("снег", "sʲnʲek")),
    K(("风", "fēng"), ("wind", "wɪnd"), ("風", "かぜ", "kaze"), ("바람", "baram"), ("viento", "ˈbjento"), ("Wind", "vɪnt"), ("風", "fung1"), ("vent", "vɑ̃"), ("ветер", "ˈvʲetʲɪr")),
    K(("热", "rè"), ("hot", "hɒt"), ("暑い", "あつい", "atsui"), ("더운", "deoun"), ("caliente", "kaˈljente"), ("heiß", "haɪs"), ("熱", "jit6"), ("chaud", "ʃo"), ("горячий", "ɡɐˈrʲatɕɪj")),
    K(("冷", "lěng"), ("cold", "koʊld"), ("寒い", "さむい", "samui"), ("추운", "chuun"), ("frío", "ˈfɾio"), ("kalt", "kalt"), ("凍", "dung3"), ("froid", "fʁwa"), ("холодный", "xɐˈlodnɨj")),
    K(("春天", "chūn tiān"), ("spring", "sprɪŋ"), ("春", "はる", "haru"), ("봄", "bom"), ("primavera", "pɾimaˈβeɾa"), ("Frühling", "ˈfʁyːlɪŋ"), ("春天", "ceon1 tin1"), ("printemps", "pʁɛ̃tɑ̃"), ("весна", "vʲɪsˈna")),
    K(("夏天", "xià tiān"), ("summer", "ˈsʌmə"), ("夏", "なつ", "natsu"), ("여름", "yeoreum"), ("verano", "beˈɾano"), ("Sommer", "ˈzɔmɐ"), ("夏天", "haa6 tin1"), ("été", "ete"), ("лето", "ˈlʲetə")),
    K(("秋天", "qiū tiān"), ("autumn", "ˈɔːtəm"), ("秋", "あき", "aki"), ("가을", "gaeul"), ("otoño", "oˈtoɲo"), ("Herbst", "hɛʁpst"), ("秋天", "cau1 tin1"), ("automne", "otɔn"), ("осень", "ˈosʲɪnʲ")),
    K(("冬天", "dōng tiān"), ("winter", "ˈwɪntə"), ("冬", "ふゆ", "fuyu"), ("겨울", "gyeoul"), ("invierno", "imˈbjeɾno"), ("Winter", "ˈvɪntɐ"), ("冬天", "dung1 tin1"), ("hiver", "ivɛʁ"), ("зима", "zʲɪˈma")),
]

UNITS[17] = [  # 情感与性格
    K(("高兴", "gāo xìng"), ("happy", "ˈhæpi"), ("嬉しい", "うれしい", "ureshii"), ("행복한", "haengbokhan"), ("feliz", "feˈliθ"), ("glücklich", "ˈɡlʏklɪç"), ("開心", "hoi1 sam1"), ("heureux", "øʁø"), ("счастливый", "ɕːɪsˈlʲivɨj")),
    K(("难过", "nán guò"), ("sad", "sæd"), ("悲しい", "かなしい", "kanashii"), ("슬픈", "seulpeun"), ("triste", "ˈtɾiste"), ("traurig", "ˈtʁaʊʁɪç"), ("傷心", "soeng1 sam1"), ("triste", "tʁist"), ("грустный", "ˈɡrusnɨj")),
    K(("累", "lèi"), ("tired", "ˈtaɪəd"), ("疲れた", "つかれた", "tsukareta"), ("피곤한", "pigonhan"), ("cansado", "kanˈsado"), ("müde", "ˈmyːdə"), ("攰", "gui6"), ("fatigué", "fatiɡe"), ("усталый", "ʊˈstalɨj")),
    K(("生气", "shēng qì"), ("angry", "ˈæŋɡri"), ("怒った", "おこった", "okotta"), ("화난", "hwanan"), ("enfadado", "emfaˈðaðo"), ("wütend", "ˈvyːtn̩t"), ("嬲", "nau1"), ("en colère", "ɑ̃ kɔlɛʁ"), ("злой", "zloj")),
    K(("害怕", "hài pà"), ("afraid", "əˈfreɪd"), ("怖い", "こわい", "kowai"), ("무서운", "museoun"), ("asustado", "asusˈtaðo"), ("ängstlich", "ˈɛŋstlɪç"), ("驚", "geng1"), ("effrayé", "efʁɛje"), ("испуганный", "ɪˈspuɡənːɨj")),
    K(("爱", "ài"), ("love", "lʌv"), ("愛", "あい", "ai"), ("사랑", "sarang"), ("amor", "aˈmoɾ"), ("Liebe", "ˈliːbə"), ("愛", "oi3"), ("amour", "amuʁ"), ("любовь", "lʲʊˈbofʲ")),
    K(("喜欢", "xǐ huan"), ("to like", "tuː laɪk"), ("好き", "すき", "suki"), ("좋아하다", "joahada"), ("gustar", "ɡusˈtaɾ"), ("mögen", "ˈmøːɡn̩"), ("鍾意", "zung1 ji3"), ("aimer", "ɛme"), ("нравиться", "ˈnravʲɪtsə")),
    K(("笑", "xiào"), ("to laugh", "tuː lɑːf"), ("笑う", "わらう", "warau"), ("웃다", "utda"), ("reír", "reˈiɾ"), ("lachen", "ˈlaxn̩"), ("笑", "siu3"), ("rire", "ʁiʁ"), ("смеяться", "smʲɪˈjatsə")),
    K(("哭", "kū"), ("to cry", "tuː kraɪ"), ("泣く", "なく", "naku"), ("울다", "ulda"), ("llorar", "ʎoˈɾaɾ"), ("weinen", "ˈvaɪnən"), ("喊", "haam3"), ("pleurer", "plœʁe"), ("плакать", "ˈplakətʲ")),
    K(("感觉", "gǎn jué"), ("to feel", "tuː fiːl"), ("感じる", "かんじる", "kanjiru"), ("느끼다", "neukkida"), ("sentir", "senˈtiɾ"), ("fühlen", "ˈfyːlən"), ("感覺", "gam2 gok3"), ("sentir", "sɑ̃tiʁ"), ("чувствовать", "ˈtɕustvəvətʲ")),
]

UNITS[18] = [  # 常用动词
    K(("吃", "chī"), ("to eat", "tuː iːt"), ("食べる", "たべる", "taberu"), ("먹다", "meokda"), ("comer", "koˈmeɾ"), ("essen", "ˈɛsn̩"), ("食", "sik6"), ("manger", "mɑ̃ʒe"), ("есть", "jesʲtʲ")),
    K(("喝", "hē"), ("to drink", "tuː drɪŋk"), ("飲む", "のむ", "nomu"), ("마시다", "masida"), ("beber", "beˈβeɾ"), ("trinken", "ˈtʁɪŋkn̩"), ("飲", "jam2"), ("boire", "bwaʁ"), ("пить", "pʲitʲ")),
    K(("睡觉", "shuì jiào"), ("to sleep", "tuː sliːp"), ("寝る", "ねる", "neru"), ("자다", "jada"), ("dormir", "doɾˈmiɾ"), ("schlafen", "ˈʃlaːfn̩"), ("瞓", "fan3"), ("dormir", "dɔʁmiʁ"), ("спать", "spatʲ")),
    K(("说", "shuō"), ("to speak", "tuː spiːk"), ("話す", "はなす", "hanasu"), ("말하다", "malhada"), ("hablar", "aˈβlaɾ"), ("sprechen", "ˈʃpʁɛçn̩"), ("講", "gong2"), ("parler", "paʁle"), ("говорить", "ɡəvɐˈrʲitʲ")),
    K(("听", "tīng"), ("to listen", "tuː ˈlɪsn"), ("聞く", "きく", "kiku"), ("듣다", "deutda"), ("escuchar", "eskutˈtʃaɾ"), ("hören", "ˈhøːʁən"), ("聽", "teng1"), ("écouter", "ekute"), ("слушать", "ˈsluʂətʲ")),
    K(("看", "kàn"), ("to see", "tuː siː"), ("見る", "みる", "miru"), ("보다", "boda"), ("ver", "beɾ"), ("sehen", "ˈzeːən"), ("睇", "tai2"), ("voir", "vwaʁ"), ("видеть", "ˈvʲidʲɪtʲ")),
    K(("走", "zǒu"), ("to walk", "tuː wɔːk"), ("歩く", "あるく", "aruku"), ("걷다", "geotda"), ("caminar", "kamiˈnaɾ"), ("gehen", "ˈɡeːən"), ("行", "haang4"), ("marcher", "maʁʃe"), ("ходить", "xɐˈdʲitʲ")),
    K(("跑", "pǎo"), ("to run", "tuː rʌn"), ("走る", "はしる", "hashiru"), ("달리다", "dallida"), ("correr", "koˈreɾ"), ("rennen", "ˈʁɛnən"), ("跑", "paau2"), ("courir", "kuʁiʁ"), ("бегать", "ˈbʲeɡətʲ")),
    K(("写", "xiě"), ("to write", "tuː raɪt"), ("書く", "かく", "kaku"), ("쓰다", "sseuda"), ("escribir", "eskɾiˈβiɾ"), ("schreiben", "ˈʃʁaɪbn̩"), ("寫", "se2"), ("écrire", "ekʁiʁ"), ("писать", "pʲɪˈsatʲ")),
    K(("读", "dú"), ("to read", "tuː riːd"), ("読む", "よむ", "yomu"), ("읽다", "ikda"), ("leer", "leˈeɾ"), ("lesen", "ˈleːzn̩"), ("讀", "duk6"), ("lire", "liʁ"), ("читать", "tɕɪˈtatʲ")),
]

UNITS[19] = [  # 形容词
    K(("大", "dà"), ("big", "bɪɡ"), ("大きい", "おおきい", "ōkii"), ("큰", "keun"), ("grande", "ˈɡɾande"), ("groß", "ɡʁoːs"), ("大", "daai6"), ("grand", "ɡʁɑ̃"), ("большой", "bɐlʲˈʂoj")),
    K(("小", "xiǎo"), ("small", "smɔːl"), ("小さい", "ちいさい", "chiisai"), ("작은", "jageun"), ("pequeño", "peˈkeɲo"), ("klein", "klaɪn"), ("細", "sai3"), ("petit", "pəti"), ("маленький", "ˈmalʲɪnʲkʲɪj")),
    K(("好", "hǎo"), ("good", "ɡʊd"), ("いい", "いい", "ii"), ("좋은", "joeun"), ("bueno", "ˈbweno"), ("gut", "ɡuːt"), ("好", "hou2"), ("bon", "bɔ̃"), ("хороший", "xɐˈroʂɨj")),
    K(("坏", "huài"), ("bad", "bæd"), ("悪い", "わるい", "warui"), ("나쁜", "nappeun"), ("malo", "ˈmalo"), ("schlecht", "ʃlɛçt"), ("壞", "waai6"), ("mauvais", "movɛ"), ("плохой", "plɐˈxoj")),
    K(("新", "xīn"), ("new", "njuː"), ("新しい", "あたらしい", "atarashii"), ("새로운", "saeroun"), ("nuevo", "ˈnweβo"), ("neu", "nɔʏ"), ("新", "san1"), ("nouveau", "nuvo"), ("новый", "ˈnovɨj")),
    K(("旧", "jiù"), ("old", "oʊld"), ("古い", "ふるい", "furui"), ("오래된", "oraedoen"), ("viejo", "ˈbje.xo"), ("alt", "alt"), ("舊", "gau6"), ("vieux", "vjø"), ("старый", "ˈstarɨj")),
    K(("快", "kuài"), ("fast", "fɑːst"), ("速い", "はやい", "hayai"), ("빠른", "ppareun"), ("rápido", "ˈrapiðo"), ("schnell", "ʃnɛl"), ("快", "faai3"), ("rapide", "ʁapid"), ("быстрый", "ˈbɨstrɨj")),
    K(("慢", "màn"), ("slow", "sloʊ"), ("遅い", "おそい", "osoi"), ("느린", "neurin"), ("lento", "ˈlento"), ("langsam", "ˈlaŋzaːm"), ("慢", "maan6"), ("lent", "lɑ̃"), ("медленный", "ˈmʲedlʲɪnːɨj")),
    K(("美", "měi"), ("beautiful", "ˈbjuːtɪfl"), ("美しい", "うつくしい", "utsukushii"), ("아름다운", "areumdaun"), ("hermoso", "eɾˈmoso"), ("schön", "ʃøːn"), ("靚", "leng3"), ("beau", "bo"), ("красивый", "krɐˈsʲivɨj")),
    K(("容易", "róng yì"), ("easy", "ˈiːzi"), ("簡単", "かんたん", "kantan"), ("쉬운", "swiun"), ("fácil", "ˈfaθil"), ("einfach", "ˈaɪnfax"), ("易", "ji6"), ("facile", "fasil"), ("лёгкий", "ˈlʲɵxʲkʲɪj")),
]

UNITS[20] = [  # 句型与对话
    K(("你好吗？", "nǐ hǎo ma"), ("How are you?", "haʊ ɑː juː"), ("元気ですか？", "げんきですか", "genki desu ka"), ("어떻게 지내세요?", "eotteoke jinaeseyo"), ("¿Cómo estás?", "ˈkomo esˈtas"), ("Wie geht's?", "viː ɡeːts"), ("你好嗎？", "nei5 hou2 maa3"), ("Comment ça va ?", "kɔmɑ̃ sa va"), ("Как дела?", "kak dʲɪˈla")),
    K(("我很好", "wǒ hěn hǎo"), ("I'm fine", "aɪm faɪn"), ("元気です", "げんきです", "genki desu"), ("잘 지내요", "jal jinaeyo"), ("Estoy bien", "esˈtoj ˈbjen"), ("Mir geht's gut", "miːɐ ɡeːts ɡuːt"), ("我幾好", "ngo5 gei2 hou2"), ("Je vais bien", "ʒə vɛ bjɛ̃"), ("У меня всё хорошо", "ʊ mʲɪˈnʲa fsʲo xərɐˈʂo")),
    K(("这是什么？", "zhè shì shén me"), ("What is this?", "wʌt ɪz ðɪs"), ("これは何ですか？", "これはなんですか", "kore wa nan desu ka"), ("이게 뭐예요?", "ige mwoyeyo"), ("¿Qué es esto?", "ke es ˈesto"), ("Was ist das?", "vas ɪst das"), ("呢個係咩？", "ni1 go3 hai6 me1"), ("Qu'est-ce que c'est ?", "kɛs kə sɛ"), ("Что это?", "ʂto ˈɛtə")),
    K(("洗手间在哪里？", "xǐ shǒu jiān zài nǎ lǐ"), ("Where is the toilet?", "wɛə ɪz ðə ˈtɔɪlət"), ("トイレはどこですか？", "トイレはどこですか", "toire wa doko desu ka"), ("화장실이 어디예요?", "hwajangsiri eodiyeyo"), ("¿Dónde está el baño?", "ˈdonde esˈta el ˈbaɲo"), ("Wo ist die Toilette?", "voː ɪst diː toaˈlɛtə"), ("廁所喺邊？", "ci3 so2 hai2 bin1"), ("Où sont les toilettes ?", "u sɔ̃ le twalɛt"), ("Где туалет?", "ɡdʲe tʊɐˈlʲet")),
    K(("多少钱？", "duō shao qián"), ("How much is it?", "haʊ mʌtʃ ɪz ɪt"), ("いくらですか？", "いくらですか", "ikura desu ka"), ("얼마예요?", "eolmayeyo"), ("¿Cuánto cuesta?", "ˈkwanto ˈkwesta"), ("Wie viel kostet das?", "viː fiːl ˈkɔstət das"), ("幾多錢？", "gei2 do1 cin2"), ("Combien ça coûte ?", "kɔ̃bjɛ̃ sa kut"), ("Сколько это стоит?", "ˈskolʲkə ˈɛtə ˈstoɪt")),
    K(("我不明白", "wǒ bù míng bai"), ("I don't understand", "aɪ doʊnt ˌʌndəˈstænd"), ("わかりません", "わかりません", "wakarimasen"), ("이해가 안 돼요", "ihaega an dwaeyo"), ("No entiendo", "no enˈtjendo"), ("Ich verstehe nicht", "ɪç fɛɐˈʃteːə nɪçt"), ("我唔明白", "ngo5 m4 ming4 baak6"), ("Je ne comprends pas", "ʒə nə kɔ̃pʁɑ̃ pa"), ("Я не понимаю", "ja nʲɪ pənʲɪˈmaju")),
    K(("请说慢一点", "qǐng shuō màn yì diǎn"), ("Please speak slowly", "pliːz spiːk ˈsloʊli"), ("ゆっくり話してください", "ゆっくりはなしてください", "yukkuri hanashite kudasai"), ("천천히 말해 주세요", "cheoncheonhi malhae juseyo"), ("Habla más despacio", "ˈaβla mas desˈpaθjo"), ("Bitte langsam sprechen", "ˈbɪtə ˈlaŋzaːm ˈʃpʁɛçn̩"), ("請講慢啲", "ceng2 gong2 maan6 di1"), ("Parlez plus lentement", "paʁle ply lɑ̃tmɑ̃"), ("Говорите помедленнее", "ɡəvɐˈrʲitʲə pəmʲɪdlʲɪnʲɪjə")),
    K(("明天见", "míng tiān jiàn"), ("See you tomorrow", "siː juː təˈmɒroʊ"), ("また明日", "またあした", "mata ashita"), ("내일 봐요", "naeil bwayo"), ("Hasta mañana", "ˈasta maˈɲana"), ("Bis morgen", "bɪs ˈmɔʁɡn̩"), ("聽日見", "ting1 jat6 gin3"), ("À demain", "a dəmɛ̃"), ("До завтра", "də ˈzaftrə")),
    K(("你能帮我吗？", "nǐ néng bāng wǒ ma"), ("Can you help me?", "kæn juː hɛlp miː"), ("手伝ってくれますか？", "てつだってくれますか", "tetsudatte kuremasu ka"), ("도와줄 수 있어요?", "dowajul su isseoyo"), ("¿Puedes ayudarme?", "ˈpwedes aʝuˈðaɾme"), ("Kannst du mir helfen?", "kanst duː miːɐ ˈhɛlfn̩"), ("你可唔可以幫我？", "nei5 ho2 m4 ho2 ji5 bong1 ngo5"), ("Peux-tu m'aider ?", "pø ty mede"), ("Ты можешь мне помочь?", "tɨ ˈmoʐɨʂ mnʲe pɐˈmotɕ")),
    K(("我喜欢学语言", "wǒ xǐ huan xué yǔ yán"), ("I love learning languages", "aɪ lʌv ˈlɜːnɪŋ ˈlæŋɡwɪdʒɪz"), ("言語を学ぶのが好きです", "げんごをまなぶのがすきです", "gengo o manabu no ga suki desu"), ("언어 배우는 걸 좋아해요", "eoneo baeuneun geol joahaeyo"), ("Me encanta aprender idiomas", "me enˈkanta apɾenˈdeɾ iˈdjomas"), ("Ich lerne gern Sprachen", "ɪç ˈlɛʁnə ɡɛʁn ˈʃpʁaːxn̩"), ("我鍾意學語言", "ngo5 zung1 ji3 hok6 jyu5 jin4"), ("J'adore apprendre les langues", "ʒadɔʁ apʁɑ̃dʁ le lɑ̃ɡ"), ("Я люблю учить языки", "ja lʲʊˈblʲu ʊˈtɕitʲ jɪzɨˈkʲi")),
]

# ===== 单元 21-30：仅英语的进阶词汇（其他语言只有 20 单元）=====
def E(word, ipa, zh):
    """英语专属词条：(英文原形, 国际音标, 中文释义)。"""
    return {"zh": zh, "en": word + "|" + ipa}


EXTRA_UNITS = {}

EXTRA_UNITS[21] = [  # 旅行与住宿
    E("passport", "ˈpɑːspɔːt", "护照"),
    E("luggage", "ˈlʌɡɪdʒ", "行李"),
    E("boarding pass", "ˈbɔːdɪŋ pɑːs", "登机牌"),
    E("departure", "dɪˈpɑːtʃə", "出发"),
    E("arrival", "əˈraɪvl", "到达"),
    E("reservation", "ˌrezəˈveɪʃn", "预订"),
    E("reception", "rɪˈsepʃn", "前台"),
    E("double room", "ˈdʌbl ruːm", "双人房"),
    E("checkout", "ˈtʃekaʊt", "退房"),
    E("itinerary", "aɪˈtɪnərəri", "行程"),
]

EXTRA_UNITS[22] = [  # 餐厅与点餐
    E("menu", "ˈmenjuː", "菜单"),
    E("appetizer", "ˈæpɪtaɪzə", "开胃菜"),
    E("main course", "meɪn kɔːs", "主菜"),
    E("dessert", "dɪˈzɜːt", "甜点"),
    E("beverage", "ˈbevərɪdʒ", "饮料"),
    E("bill", "bɪl", "账单"),
    E("tip", "tɪp", "小费"),
    E("spicy", "ˈspaɪsi", "辣的"),
    E("vegetarian", "ˌvedʒəˈteəriən", "素食的"),
    E("takeaway", "ˈteɪkəweɪ", "外卖"),
]

EXTRA_UNITS[23] = [  # 城市与方向
    E("intersection", "ˌɪntəˈsekʃn", "十字路口"),
    E("sidewalk", "ˈsaɪdwɔːk", "人行道"),
    E("subway", "ˈsʌbweɪ", "地铁"),
    E("block", "blɒk", "街区"),
    E("roundabout", "ˈraʊndəbaʊt", "环岛"),
    E("pedestrian", "pəˈdestriən", "行人"),
    E("corner", "ˈkɔːnə", "拐角"),
    E("downtown", "ˌdaʊnˈtaʊn", "市中心"),
    E("neighbourhood", "ˈneɪbəhʊd", "社区"),
    E("landmark", "ˈlændmɑːk", "地标"),
]

EXTRA_UNITS[24] = [  # 职场与面试
    E("résumé", "ˈrezjumeɪ", "简历"),
    E("interview", "ˈɪntəvjuː", "面试"),
    E("colleague", "ˈkɒliːɡ", "同事"),
    E("deadline", "ˈdedlaɪn", "截止日期"),
    E("salary", "ˈsæləri", "薪水"),
    E("promotion", "prəˈməʊʃn", "升职"),
    E("overtime", "ˈəʊvətaɪm", "加班"),
    E("remote work", "rɪˈməʊt wɜːk", "远程办公"),
    E("skill", "skɪl", "技能"),
    E("contract", "ˈkɒntrækt", "合同"),
]

EXTRA_UNITS[25] = [  # 科技与网络
    E("screen", "skriːn", "屏幕"),
    E("password", "ˈpɑːswɜːd", "密码"),
    E("download", "ˌdaʊnˈləʊd", "下载"),
    E("upload", "ˌʌpˈləʊd", "上传"),
    E("browser", "ˈbraʊzə", "浏览器"),
    E("algorithm", "ˈælɡərɪðəm", "算法"),
    E("device", "dɪˈvaɪs", "设备"),
    E("wireless", "ˈwaɪələs", "无线的"),
    E("account", "əˈkaʊnt", "账户"),
    E("privacy", "ˈprɪvəsi", "隐私"),
]

EXTRA_UNITS[26] = [  # 医疗与急救
    E("symptom", "ˈsɪmptəm", "症状"),
    E("prescription", "prɪˈskrɪpʃn", "处方"),
    E("pharmacy", "ˈfɑːməsi", "药房"),
    E("allergy", "ˈælədʒi", "过敏"),
    E("surgery", "ˈsɜːdʒəri", "手术"),
    E("emergency", "ɪˈmɜːdʒənsi", "紧急情况"),
    E("ambulance", "ˈæmbjələns", "救护车"),
    E("fever", "ˈfiːvə", "发烧"),
    E("injection", "ɪnˈdʒekʃn", "注射"),
    E("recovery", "rɪˈkʌvəri", "康复"),
]

EXTRA_UNITS[27] = [  # 观点与讨论
    E("opinion", "əˈpɪnjən", "观点"),
    E("agree", "əˈɡriː", "同意"),
    E("disagree", "ˌdɪsəˈɡriː", "不同意"),
    E("however", "haʊˈevə", "然而"),
    E("therefore", "ˈðeəfɔː", "因此"),
    E("argument", "ˈɑːɡjumənt", "论点"),
    E("benefit", "ˈbenɪfɪt", "好处"),
    E("drawback", "ˈdrɔːbæk", "缺点"),
    E("evidence", "ˈevɪdəns", "证据"),
    E("conclusion", "kənˈkluːʒn", "结论"),
]

EXTRA_UNITS[28] = [  # 金钱与合约
    E("budget", "ˈbʌdʒɪt", "预算"),
    E("invoice", "ˈɪnvɔɪs", "发票"),
    E("refund", "ˈriːfʌnd", "退款"),
    E("discount", "ˈdɪskaʊnt", "折扣"),
    E("deposit", "dɪˈpɒzɪt", "押金"),
    E("interest rate", "ˈɪntrəst reɪt", "利率"),
    E("currency", "ˈkʌrənsi", "货币"),
    E("transfer", "ˈtrænsfɜː", "转账"),
    E("clause", "klɔːz", "条款"),
    E("agreement", "əˈɡriːmənt", "协议"),
]

EXTRA_UNITS[29] = [  # 文化与娱乐
    E("exhibition", "ˌeksɪˈbɪʃn", "展览"),
    E("orchestra", "ˈɔːkɪstrə", "管弦乐团"),
    E("documentary", "ˌdɒkjuˈmentri", "纪录片"),
    E("novel", "ˈnɒvl", "小说"),
    E("festival", "ˈfestɪvl", "节日"),
    E("audience", "ˈɔːdiəns", "观众"),
    E("applause", "əˈplɔːz", "掌声"),
    E("tradition", "trəˈdɪʃn", "传统"),
    E("masterpiece", "ˈmɑːstəpiːs", "杰作"),
    E("performance", "pəˈfɔːməns", "演出"),
]

EXTRA_UNITS[30] = [  # 长句与习语
    E("break the ice", "breɪk ði aɪs", "打破僵局"),
    E("once in a while", "wʌns ɪn ə waɪl", "偶尔"),
    E("under the weather", "ˈʌndə ðə ˈweðə", "身体不舒服"),
    E("get the hang of", "ɡet ðə hæŋ ɒv", "掌握窍门"),
    E("on the other hand", "ɒn ði ˈʌðə hænd", "另一方面"),
    E("as soon as possible", "əz suːn əz ˈpɒsəbl", "尽快"),
    E("in the long run", "ɪn ðə lɒŋ rʌn", "从长远看"),
    E("by all means", "baɪ ɔːl miːnz", "当然可以"),
    E("take it for granted", "teɪk ɪt fə ˈɡrɑːntɪd", "视为理所当然"),
    E("That's beside the point", "ðæts bɪˈsaɪd ðə pɔɪnt", "那跑题了"),
]

# ===UNITS_3===

import re

CARDS_PER_LESSON = 8
LESSONS_PER_UNIT = 8
STAGES = 5                      # 初学 / 略懂 / 老手 / 高手 / 大师
DEFAULT_UNITS = 20
KANJI = re.compile(r"[\u4e00-\u9fff]")

# 每门语言的课程规格：单元数、阶段数、活动语言标记、主题顺序
# topics 是 TOPICS 里的下标（0 起），活动语言只挑最常用的话题，不按 1-10 顺序硬套
COURSE_META = {
    "en": {"units": 30},                                     # 英语加厚到 30 单元
    "ain": {
        "units": 10, "stages": 2, "activity": True,
        # 文字1 文字2 数字 问候 / 家庭 食物 动物 身体 动词 句型
        "topics": [0, 1, 2, 3, 5, 6, 9, 10, 17, 19],
    },
}
COURSE_META.update(NEW_META)
COURSE_META.update(ACT_META)
COURSE_META.update(WORLD_META)
COURSE_META.update(V3_META)
COURSE_META.update(V31_META)
COURSE_META["ltc"] = HANYIN_META


def _unit_pool(lang, u, n_units):
    """一个单元的三类素材：(词/字卡, 词组卡, 句子卡)。

    单元 1-2 只发文字与发音，没有词组和句子；活动语言的单元表自带词条。
    """
    if u <= 2 and lang in SYMBOLS:
        raw = SYMBOLS[lang]["u1" if u == 1 else "u2"]
        base = 0 if u == 1 else len(SYMBOLS[lang]["u1"])
        return [_symbol_card(s, lang, base + i) for i, s in enumerate(raw)], [], []
    if lang in SIDE_UNITS:
        table = SIDE_UNITS[lang]
        raw = table.get(u)
        extra = (ACT_EXTRA_UNITS.get(lang) or {}).get(u)
        if raw is None and extra is None:
            raise KeyError("%s 单元 %d 没有课程内容" % (lang, u))

        def _items(x, key="w"):
            if not x:
                return []
            if isinstance(x, dict):
                return list(x.get(key) or [])
            return list(x) if key == "w" else []

        words = _items(raw) + (_items(extra) if extra else [])
        phrase_items = _items(raw, "p") + _items(extra, "p")
        phrase_items += list((ACT_PHRASES.get(lang) or {}).get(u) or [])
        sent_items = _items(raw, "s") + _items(extra, "s")
        sent_items += list((ACT_SENTENCES.get(lang) or {}).get(u) or [])
        w_cards = [_side_card(c, lang, "c" + str(u * 100 + i)) for i, c in enumerate(words)]
        p_cards = [_side_phrase(c, lang, "p" + str(u * 100 + 50 + i))
                   for i, c in enumerate(phrase_items)]
        s_cards = [_side_sentence(c, lang, "x" + str(u * 100 + 50 + i))
                   for i, c in enumerate(sent_items)]
        return w_cards, p_cards, s_cards
    source = UNITS if u in UNITS else EXTRA_UNITS
    if u not in source:
        raise KeyError("单元 %d 没有课程内容" % u)
    if u > DEFAULT_UNITS and lang != "en":
        raise KeyError("单元 %d 仅英语课程提供，%s 不该引用" % (u, lang))
    words = [_concept_card(c, lang, "c" + str(u * 100 + i))
             for i, c in enumerate(source[u])]
    ext = (EXT if u <= DEFAULT_UNITS else EXT_EN).get(u) or {}
    # 扩展词接着原有编号往后排（320、321…），老的 aid 不变，进度和音频缓存都不会失效
    for j, c in enumerate(ext.get("w") or []):
        words.append(_concept_card(c, lang, "c" + str(u * 100 + 20 + j)))
    phrases = [_phrase_card(c, lang, "p" + str(u * 100 + j))
               for j, c in enumerate(ext.get("p") or [])]
    sentences = [_sentence_card(c, lang, "x" + str(u * 100 + j))
                 for j, c in enumerate(ext.get("s") or [])]
    return words, phrases, sentences


def _phrase_card(concept, lang, cid):
    """词组：和词卡同构，只是多一个 kind 标记，前端据此显示"词组"。"""
    card = _concept_card(concept, lang, cid)
    card["k"] = KIND_PHRASE
    return card


def _sentence_card(concept, lang, cid):
    """句子：f 是整句，toks 是拼句用的词块，j=1 表示词块之间要空格（汉语、日语不加）。"""
    raw = concept.get(lang) or concept.get("en") or ""
    toks = concept.get(lang + "_toks")
    if toks:
        f, j = "".join(toks), 0
    else:
        f, j = raw, 1
        toks = raw.split()
    return {
        "k": KIND_SENTENCE, "f": f, "p": "", "sp": f,
        "aid": lang + ":" + cid, "ruby": None,
        "toks": toks, "j": j,
        "d": concept.get("d") or {"zh": raw, "en": raw},
    }


def _grammar_card(lang, u, n_units, example):
    """语法卡：一句说明（中/英）+ 本单元那句例句。自己没有音频，读的是例句的音频。"""
    rows = ladder(lang)
    k = rung_for(lang, u, n_units)
    zh, en = rows[k]
    return {
        "k": KIND_GRAMMAR, "f": "", "p": "", "sp": "",
        "aid": lang + ":g" + str(u), "ruby": None,
        "n": {"zh": zh, "en": en},
        "ex": example["f"], "exa": example["aid"],
        "toks": example["toks"], "j": example["j"],
        "d": {"zh": "", "en": ""},
    }


def _side_card(item, lang, cid):
    """自带 sp（朗读文本）的语言：泰语 / 世界语 / 阿伊努语 / 藏蒙维壮。"""
    card = {
        "f": item["f"], "p": item["p"], "sp": item["sp"] or item["f"],
        "aid": lang + ":" + cid, "ruby": None,
        "d": {"zh": item["d"]["zh"], "en": item["d"]["en"]},
    }
    if LANGS.get(lang, {}).get("rtl"):
        card["rtl"] = 1                      # 维吾尔语从右往左排
    return card


def _side_phrase(item, lang, cid):
    """活动语言的词组卡：结构和词卡一样，只多 k='p'。"""
    card = _side_card(item, lang, cid)
    card["k"] = KIND_PHRASE
    return card


def _side_sentence(item, lang, cid):
    """活动语言的句子卡：按空格切词块，供拼句练习。"""
    f = item["f"]
    toks = f.split()
    card = {
        "k": KIND_SENTENCE, "f": f, "p": "", "sp": f,
        "aid": lang + ":" + cid, "ruby": None,
        "toks": toks, "j": 1,
        "d": {"zh": item["d"]["zh"], "en": item["d"]["en"]},
    }
    if LANGS.get(lang, {}).get("rtl"):
        card["rtl"] = 1
    return card


def _concept_card(concept, lang, cid):
    parts = concept[lang].split("|")
    form = parts[0]
    ruby = None
    if lang == "ja" and len(parts) >= 3:
        kana, p = parts[1], parts[2]
        if kana and kana != form and KANJI.search(form):
            ruby = "<ruby>" + form + "<rt>" + kana + "</rt></ruby>"
    else:
        p = parts[1] if len(parts) > 1 else ""
    return {
        "f": form, "p": p, "sp": form, "aid": lang + ":" + cid, "ruby": ruby,
        "d": {"zh": concept["zh"].split("|")[0], "en": concept["en"].split("|")[0]},
    }


def _symbol_card(item, lang, idx):
    return {
        "f": item["f"], "p": item["p"], "sp": item["sp"],
        "aid": lang + ":s" + str(idx), "ruby": None, "d": item["d"],
    }


def _split_quota(n, lessons=LESSONS_PER_UNIT):
    """把 n 个新词尽量均分到各关；除不尽的余数优先给前面的关。"""
    base, rem = divmod(n, lessons)
    return [base + (1 if l < rem else 0) for l in range(lessons)]


# 一个单元的"弧线"：前两关铺词，第 3 关起词组插进来，第 4 关讲语法并立刻造句
WORD_SLOTS = [(0, 3), (1, 3), (2, 2), (3, 2), (4, 1), (5, 1), (6, 1), (7, 1)]
PHRASE_SLOT = [2, 4]        # 词组落在第 3、5 关
SENTENCE_SLOT = [3, 6, 7]   # 句子落在第 4、7、8 关；第一句紧跟在语法卡后面


def _arc(words, phrases, grammar, sentences, first_full=False):
    """把一单元的新内容排成 8 关：词 → 词组 → 语法 → 句子，一层压一层。

    刻意不"先把词教完再教句子"：第 3 关就出一组词组，第 4 关讲一条语法并马上
    用它造一句，后面每关都是"几个新词 + 一点新结构 + 复习刚学过的"。这样每关
    都能说出一句完整的话，而不是攒到单元末尾才开口。
    """
    plan = [[] for _ in range(LESSONS_PER_UNIT)]
    cap = [CARDS_PER_LESSON] * LESSONS_PER_UNIT      # 每关最多 8 张，先给词组/语法/句子留位
    for i in range(len(phrases)):
        cap[PHRASE_SLOT[min(i, len(PHRASE_SLOT) - 1)]] -= 1
    if grammar:
        cap[SENTENCE_SLOT[0]] -= 1
    for i in range(len(sentences)):
        cap[SENTENCE_SLOT[min(i, len(SENTENCE_SLOT) - 1)]] -= 1

    rest = list(words)
    if first_full and len(rest) > CARDS_PER_LESSON:
        # 每门语言的第一关没有历史可复习，直接铺满 8 张
        plan[0].extend(rest[:CARDS_PER_LESSON])
        del rest[:CARDS_PER_LESSON]

    # 按"已放张数 / 期望权重"最小的关依次塞词：前面的关自然多分几个，后面的关也都有份，
    # 又不会因为字表厚（如日语片假名 46 个）把某一关撑到 11 张。
    weight = dict(WORD_SLOTS[1:] if (first_full and plan[0]) else WORD_SLOTS)
    while rest:
        best = None
        for li in range(LESSONS_PER_UNIT):
            if len(plan[li]) >= cap[li]:
                continue
            ratio = len(plan[li]) / max(1, weight.get(li, 1))
            if best is None or ratio < best[0]:
                best = (ratio, li)
        if best is None:
            break
        plan[best[1]].append(rest.pop(0))

    for i, p in enumerate(phrases):
        plan[PHRASE_SLOT[min(i, len(PHRASE_SLOT) - 1)]].append(p)
    if grammar:
        plan[SENTENCE_SLOT[0]].append(grammar)          # 先讲规则
    for i, s in enumerate(sentences):
        plan[SENTENCE_SLOT[min(i, len(SENTENCE_SLOT) - 1)]].append(s)
    return plan


def _plan_lessons(new_by_lesson, history, offset):
    """每关先教"本关新内容"，再用"以前学过的东西"补满 8 张。

    复习池 = 跨单元累积的词库 + 本单元前面几关刚教过的内容；语法卡只做阅读卡，
    不进复习池（复习时不该再考一遍说明文）。

    复习采用"间隔重复"：优先取最久没复习的词，避免同一批词在相邻关卡反复出现，
    让课程一步一步往上爬、而不是原地打转。
    """
    plans, learned, taught = [], list(history), []
    known = {c["f"] for c in learned if c["f"]}
    seen_in_unit = set()          # 本单元已经露过面的写法（提前借用的，后面就不算"新"）
    last_seen = {}                # 写法 -> 最近一次复习所在的关卡号（间隔重复用）
    for l, new in enumerate(new_by_lesson):
        cards, used = [], set()
        for c in new:
            if len(cards) >= CARDS_PER_LESSON:
                break
            if c["f"] in used:
                continue
            used.add(c["f"])
            cards.append(dict(c, nw=c["f"] not in seen_in_unit))

        pool = [c for c in learned if c.get("k") != KIND_GRAMMAR and c["f"]]
        pool += [c for c in taught if c.get("k") != KIND_GRAMMAR and c["f"]]
        # 间隔重复：把"最久没复习"的排到前面，先复习它们；刚复习过的词排到后面
        pool.sort(key=lambda c: (last_seen.get(c["f"], -1), c["f"]))
        for cand in pool:
            if len(cards) >= CARDS_PER_LESSON:
                break
            if cand["f"] in used:
                continue
            used.add(cand["f"])
            cards.append(dict(cand, nw=False))
            last_seen[cand["f"]] = l

        # 开头几关词库太薄：从后面的新内容里先借几张（借来的仍算新词）。
        # 每关最多借 2 张——别把后面掏空，否则第一关学完整个单元、后面全是重复复习，
        # 学习者会"原地打转"而不是一步一步往上爬。
        if len(cards) < CARDS_PER_LESSON:
            borrowed = 0
            for later in new_by_lesson[l + 1:]:
                if len(cards) >= CARDS_PER_LESSON or borrowed >= 2:
                    break
                for cand in later:
                    if len(cards) >= CARDS_PER_LESSON or borrowed >= 2:
                        break
                    if cand.get("k") == KIND_GRAMMAR or cand["f"] in used:
                        continue
                    used.add(cand["f"])
                    cards.append(dict(cand, nw=True))
                    borrowed += 1

        # 兜底：仍不足 8 张就重复本关已有卡片（只在极小学员词表里发生）
        j = 0
        while len(cards) < CARDS_PER_LESSON and cards:
            src = cards[j % len(cards)]
            cards.append(dict(src, nw=False))
            j += 1

        for c in cards:
            if c["f"]:
                seen_in_unit.add(c["f"])
            if c["f"] and c["f"] not in known and c.get("k") != KIND_GRAMMAR:
                known.add(c["f"])
                learned.append({kk: vv for kk, vv in c.items() if kk != "nw"})
        taught.extend(c for c in new if c.get("k") != KIND_GRAMMAR)
        plans.append(cards)
    return plans


def _advanced_pools(base_levels):
    """把基础课程里的卡片按类型去重汇总，供特级大师 / 上帝 / 上帝以上三档使用。"""
    by_aid = {}
    for lv in base_levels:
        for c in lv["items"]:
            if c.get("k") == KIND_GRAMMAR:
                by_aid.setdefault(c["aid"], c)      # 语法卡文字在 n 里，f 为空
            elif c.get("f"):
                by_aid.setdefault(c["aid"], c)
    vals = list(by_aid.values())
    grams = [c for c in vals if c.get("k") == KIND_GRAMMAR]
    sents = [c for c in vals if c.get("k") == KIND_SENTENCE]
    phrases = [c for c in vals if c.get("k") == KIND_PHRASE]
    words = [c for c in vals if (c.get("k") or KIND_WORD) == KIND_WORD and c.get("f")]
    # 长句优先（深研读长句），词表从后面的单元往前取
    slong = sorted(sents, key=lambda c: -len(c.get("f", "")))
    words_adv = list(reversed(words))
    by_aid = {}
    for c in vals:
        by_aid.setdefault(c["aid"], c)
    return by_aid, grams, sents, slong, phrases, words_adv


def _take_cards(seq, start, n, used):
    out, L = [], len(seq)
    if not L:
        return out
    i = start
    guard = 0
    while len(out) < n and guard < L * 2 + 4:
        c = seq[i % L]
        i += 1
        guard += 1
        if c["aid"] in used:
            continue
        used.add(c["aid"])
        out.append(c)
    return out


def _make_advanced_level(kind, pools, idx, topic, stage_idx):
    """生成一关深研卡：语法 → 长句 → 词组 → 词，保证一关 8 张且不重复同一 aid。"""
    _, grams, sents, slong, phrases, words = pools
    used, cards = set(), []
    if kind == "master":
        plan = [(grams, 1), (sents, 2), (phrases, 2)]
        fill = [grams, sents, phrases, words]
        off = idx * 3
    elif kind == "god":
        plan = [(grams, 2), (slong, 2), (phrases, 2)]
        fill = [grams, slong, phrases, sents, words]
        off = idx * 5
    else:
        plan = [(grams, 2), (slong, 3), (phrases, 1)]
        fill = [grams, slong, phrases, sents, words]
        off = idx * 7 + 3
    for seq, n in plan:
        cards.extend(_take_cards(seq, off + len(cards), n, used))
    guard = 0
    while len(cards) < CARDS_PER_LESSON and guard < 64:
        seq = fill[guard % len(fill)]
        guard += 1
        got = _take_cards(seq, off + guard, 1, used)
        if got:
            cards.extend(got)
    # 极小词表兜底：允许重复已有卡片补满 8 张
    j = 0
    while len(cards) < CARDS_PER_LESSON and cards:
        cards.append(cards[j % len(cards)])
        j += 1
    return {"title": "", "topic": topic, "stage": stage_idx,
            "deep": True if kind != "master" else None,
            "items": [dict(c, nw=False) for c in cards[:CARDS_PER_LESSON]]}


def _make_wenyan_level(idx, passage, stage_idx):
    """中文深研关：先读整篇文言文，再抽 8 张字词卡（不设复习、每关篇目不同）。"""
    cards = []
    for j, g in enumerate(passage["g"][:CARDS_PER_LESSON]):
        d = g["d"]
        c = {
            "f": g["f"], "p": "", "sp": "",
            "aid": "zh:wy:%d:%d" % (idx, j), "ruby": None,
            "d": {"zh": d, "en": d}, "wy": 1,
        }
        if g.get("ctx"):
            c["ctx"] = g["ctx"]
        cards.append(c)
    return {
        "title": "《%s》" % passage["t"],
        "topic": 0,
        "stage": stage_idx,
        "deep": True,
        "wy": {"t": passage["t"], "a": passage.get("a", ""), "x": passage["x"], "y": passage["y"]},
        "items": cards,
    }


def build():
    courses = {}
    for lang in LANGS:
        meta = COURSE_META.get(lang, {})
        n_units = meta.get("units", DEFAULT_UNITS)
        n_stages = meta.get("stages", STAGES)
        topics = meta.get("topics") or list(range(n_units))
        per = max(1, n_units // n_stages)
        levels = []
        # 复习词库：本语言"主题词汇"跨单元累积，文字单元不进池（免得复习字母）
        learned, seen_f = [], set()
        for u in range(1, n_units + 1):
            stage = min(n_stages - 1, (u - 1) // per)
            topic = topics[u - 1]
            words, phrases, sentences = _unit_pool(lang, u, n_units)
            script_unit = (u <= 2 and lang in SYMBOLS)   # 只有注册了"文字/字母"的语言，前两单元才是文字单元
            if not script_unit and seen_f:
                # 同一个写法不该在两个单元里都当新词教：已在前面单元出现过的略过
                fresh = [c for c in words if c["f"] not in seen_f]
                if len(fresh) >= 6:
                    words = fresh
            if sentences:
                grammar = _grammar_card(lang, u, n_units, sentences[0])
            elif u > 2 and words:
                # 只有词表的语言（藏、蒙、新语言等）也讲一条语法阶梯：用首词当例句
                w0 = words[0]
                grammar = _grammar_card(lang, u, n_units,
                                        {"f": w0["f"], "aid": w0["aid"], "toks": [w0["f"]], "j": 1})
            else:
                grammar = None
            arc = _arc(words, phrases, grammar, sentences, first_full=not learned)
            for l, cards in enumerate(_plan_lessons(arc, learned, offset=u * 5 + len(lang))):
                # 标题优先用新词，没有新词就留空、由前端回退成单元主题
                nw_cards = [c for c in cards if c.get("nw") and c["f"]]
                pick = ([c["f"] for c in nw_cards if c.get("k") in (None, KIND_WORD)][:2]
                        or [c["f"] for c in nw_cards if c.get("k") == KIND_PHRASE][:2])
                levels.append({"title": " · ".join(pick), "topic": topic,
                               "stage": stage, "items": cards})
            # 文字与发音单元（1-2）不进复习池：复习字母没意义，还会把标题挤成 "G · H"
            # 方言没有文字单元，实用词照常进池（一步一步累积）
            if not script_unit:
                for c in words + phrases + sentences:
                    if c["f"] and c["f"] not in seen_f:
                        seen_f.add(c["f"])
                        learned.append(c)
        # —— 2.1：特级大师（普通阶段）+ 上帝 / 上帝以上（各 2 倍长度的深研阶段）——
        L = per * CARDS_PER_LESSON
        reg_stages = n_stages + 1                 # 含特级大师
        total_stages = reg_stages + 2             # 再加 上帝、上帝以上
        total_levels = (reg_stages + 4) * L
        need = max(0, total_levels - len(levels))
        pools = _advanced_pools(levels)
        topics_rot = list(reversed(topics))
        wy_idx = 0
        for i in range(need):
            abs_idx = len(levels)
            stg_idx = min(total_stages - 1, abs_idx // L)
            if stg_idx < reg_stages:
                kind = "master"
            elif stg_idx < reg_stages + 2:
                kind = "god"
            else:
                kind = "above"
            if lang == "zh" and kind in ("god", "above"):
                # 3.1 修订：中文深研（上帝 / 上帝以上）改为文言文：每关一篇不同的完整文言文 + 字词卡
                passage = WENYAN[wy_idx % len(WENYAN)]
                lv = _make_wenyan_level(wy_idx, passage, stg_idx)
                wy_idx += 1
                levels.append(lv)
                continue
            lv = _make_advanced_level(kind, pools, i, topics_rot[i % len(topics_rot)], stg_idx)
            if kind == "master":
                lv.pop("deep", None)
            levels.append(lv)
        courses[lang] = {
            "name": LANGS[lang]["autonym"],
            "unitTopics": topics,
            "unitsPerStage": per,
            "stages": reg_stages,                 # 普通阶段数（含特级大师）
            "deepStages": 2,                      # 末尾两个深研阶段
            "totalStages": total_stages,
            "activity": bool(meta.get("activity")),
            "levels": levels,
        }
    return courses


COURSES = build()

# 理科 · 数学（人教版，小学一年级到高中三年级 12 个阶段）——放在课程列表里，但不属于语言
from math_data import build_math_course
COURSES["math"] = build_math_course()

# 3.2：理科扩科（物理 / 化学 / 生物，初中）+ 活动理科（小学科学 / 地理）——同样不属于语言
from physics_data import build_physics_course
from chemistry_data import build_chemistry_course
from biology_data import build_biology_course
from primary_science_data import build_primary_science_course
from geography_data import build_geography_course
COURSES["phy"] = build_physics_course()
COURSES["chem"] = build_chemistry_course()
COURSES["bio"] = build_biology_course()
COURSES["sci"] = build_primary_science_course()
COURSES["geo"] = build_geography_course()

# 3.2：编程课（Python 与 C++，两门平级的独立课程，互不从属）——同样不属于语言
from coding_data import build_python_course, build_cpp_course
_py = build_python_course()
_cpp = build_cpp_course()
_py["coding"] = True
_py["compilerLang"] = "py"
_cpp["coding"] = True
_cpp["compilerLang"] = "cpp"
COURSES["py"] = _py
COURSES["cpp"] = _cpp


def audio_jobs():
    """返回 [(aid, 朗读文本, 语言)]，同 aid 只出现一次。语法卡没有自己的朗读文本，跳过。"""
    seen, jobs = set(), []
    for lang, course in COURSES.items():
        if not LANGS.get(lang, {}).get("voice"):
            continue                      # 无音色：不生成音频，卡片显示罗马字
        for lv in course["levels"]:
            for it in lv["items"]:
                if it.get("wy"):
                    continue                      # 文言文卡片不配音，突出原文阅读与字词
                text = speak_text(lang, it)     # 3.5：按语言取朗读文本（阿伊努按音位、汉音按中古音、粤语按粤拼）
                text = text or it.get("sp") or it.get("f")
                if not text or it["aid"] in seen:
                    continue
                seen.add(it["aid"])
                jobs.append((it["aid"], text, lang))
    return jobs


if __name__ == "__main__":
    total_cards = 0
    for k, v in COURSES.items():
        n = len(v["levels"])
        c = sum(len(l["items"]) for l in v["levels"])
        total_cards += c
        print("%-4s %-9s %3d 关 / %2d 单元 / %4d 卡位 / %3d 唯一音频"
              % (k, v["name"], n, len(v["unitTopics"]), c,
                 len({it["aid"] for lv in v["levels"] for it in lv["items"]})))
    print("合计 %d 关, %d 卡位, %d 段音频"
          % (sum(len(v["levels"]) for v in COURSES.values()), total_cards, len(audio_jobs())))
