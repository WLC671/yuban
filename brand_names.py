# -*- coding: utf-8 -*-
"""3.4 修订：各界面语言的品牌名（每个语言一个自己的名字）。

命名思路沿用中文「百语匣」= 百语 + 匣、英文 Yubox = 语(Yu) + box：
  · 中文：百语匣（繁体 百語匣）
  · 英文：Yubox（英语用 box 代替"匣子"，只有英语这样用）
  · 日文：ビャクゴヾウ（「百語匣」的日语音读写法）
  · 其余每个语言：用该语言自己的「语言 + 匣 / 盒 / 箱」说法构词，
    不用英文 box —— 例如：
      德语 Sprache + Kasten = Sprachkasten（语言匣）
      法语 langue + coffret = Languecoffret（语言匣）
      俄语 язык + -тека  = Языкотека（语言库/匣，biblioteka 同源 -тека 本义就是"匣"）
      韩语 언어 + 함(函)   = 언어함
      泰语 กล่อง(盒) + ภาษา(语) = กล่องภาษา

build_app.py 会把这里每个名字写进 UI_BY_LANG[lang]["appName"]，
并把 appFull 的品牌前缀换成这个名字（" · 从零到会"那半段保留各语言原译）。
app_template.html 的顶栏徽标、浏览器标题、关于页都读 appName/appFull，
因此一处改完，所有界面语言一起生效。
"""

# 界面语言代号 -> 该语言的品牌名
BRAND = {
    # —— 中文四份（简体 / 繁体 / 新加坡 / 粤语）——
    "zh": "百语匣", "zh-CN": "百语匣", "zh-SG": "百语匣",
    "zh-TW": "百語匣", "yue": "百語匣",
    # —— 已定的三个 ——
    "en": "Yubox",
    "ja": "ビャクゴヾウ",
    # —— 东亚 / 东南亚 ——
    "ko": "언어함",              # 언어(语言) + 함(匣/函)
    "th": "กล่องภาษา",           # กล่อง(盒) + ภาษา(语)
    "vi": "Hộp Ngôn Ngữ",        # Hộp(盒) Ngôn Ngữ(语言)
    "id": "Kotak Bahasa",        # Kotak(盒) Bahasa(语言)
    "fil": "Kahon ng Wika",      # Kahon(盒) ng Wika(语言的)
    "jv": "Kothak Basa",         # Kothak(盒) Basa(语)
    "lo": "ຫີບພາສາ",             # ຫີບ(匣) + ພາສາ(语)
    "km": "ប្រអប់ភាសា",            # ប្រអប់(盒) + ភាសា(语)
    "my": "စကားသေတ္တာ",           # စကား(语) + သေတ္တာ(匣/箱)
    "si": "භාෂා පෙට්ටිය",         # භාෂා(语) + පෙට්ටිය(盒)
    # —— 南亚 ——
    "ta": "மொழிப்பெட்டி",          # மொழி(语) + பெட்டி(盒)
    "bn": "ভাষার আধার",           # ভাষার(语言的) + আধার(容器/匣)
    "gu": "ભાષાપેટી",              # ભાષા(语) + પેટી(盒)
    "mr": "भाषापेटी",              # भाषा(语) + पेटी(盒)
    "ne": "भाषा पेटी",             # भाषा(语) + पेटी(盒)
    "ur": "زبان ڈبہ",              # زبان(语) + ڈبہ(小盒)
    # —— 中东 / 中亚 ——
    "ar": "صندوق اللغات",         # صندوق(匣) + اللغات(语言们)
    "fa": "صندوق زبان",           # صندوق(匣) + زبان(语)
    "ckb": "قوتوی زمان",          # قوتو(盒) + ی زمان(语的)
    "ps": "د ژبو صندوق",          # د ژبو(语言的) + صندوق(匣)
    "kk": "Тіл қорабы",           # Тіл(语) + қорап(盒)
    "ky": "Тил кутусу",           # Тил(语) + куту(盒)
    "tg": "Қуттии забонҳо",       # Қуттӣ(盒) + забонҳо(语言们)
    "mn": "Хэлний хайрцаг",       # Хэл(语) + хайрцаг(匣)
    "bo": "སྐད་སྒམ",              # སྐད(语) + སྒམ(匣)，藏文
    "dz": "སྐད་སྒམ",              # 同上，宗卡语也用藏文书写
    "ug": "تىل قۇتىسى",           # تىل(语) + قۇتا(盒)
    # —— 高加索 / 东欧 / 北欧 ——
    "ru": "Языкотека",            # язык(语) + -тека(匣/库，библиотека 同源)
    "eo": "Lingvujo",             # lingvo(语) + -ujo(容器后缀，本义"匣")
    "sl": "Jezikovni zaboj",      # jezik(语) + zaboj(匣/箱)
    "lt": "Kalbų dėžutė",         # kalbų(语言的) + dėžutė(小盒)
    "lv": "Valodu lādīte",        # valodu(语言的) + lādīte(小匣)
    "et": "Keelte karp",          # keelte(语言的) + karp(盒)
    "fi": "Kielilaatikko",        # kieli(语) + laatikko(盒)
    "hu": "Nyelvdoboz",           # nyelv(语) + doboz(盒)
    "is": "Málskassi",            # mál(语) + skassi(小匣/抽屉)
    "fo": "Máleskja",             # mál(语) + eskja(匣)
    # —— 西欧 / 南欧 ——
    "es": "Lenguacaja",           # lengua(语) + caja(匣)
    "de": "Sprachkasten",         # Sprache(语) + Kasten(匣/箱)
    "fr": "Languecoffret",        # langue(语) + coffret(匣)
    "ca": "Llengüecaixa",         # llengua(语) + caixa(匣)
    "gl": "Caixa das Linguas",    # caixa(匣) + das Linguas(语言的)
    "eu": "Hizkuntzakutxa",       # hizkuntza(语) + kutxa(匣)
    "cy": "Iaithflwch",           # iaith(语) + blwch→flwch(匣)
    "ga": "Cófra Teanga",         # cófra(箱/匣) + teanga(语言的)
    "gd": "Ciste Cànain",         # ciste(箱/匣) + cànain(语言的)
    "mt": "Kaxxa tal-Lingwi",     # Kaxxa(匣) tal-Lingwi(语言的)
    # —— 非洲 ——
    "sw": "Sanduku la Lugha",     # Sanduku(箱) la Lugha(语的)
    "ha": "Akwatin Harshe",       # Akwati(箱) + Harshe(语)
    "yo": "Àpótí Èdè",            # Àpótí(盒) + Èdè(语)
    "ig": "Igbe Asụsụ",           # Igbe(盒) + Asụsụ(语)
    "am": "የቋንቋ ሣጥን",              # የቋንቋ(语言的) + ሣጥን(匣)
    "so": "Sanduuqa Luuqadda",    # Sanduuqa(箱) + Luuqadda(语的)
    "zu": "Ibhokisi Lolimi",      # Ibhokisi(匣，祖鲁语本词拼写) + Lolimi(语的)
    "xh": "Ibhokisi Lolwimi",     # 同上，科萨语拼写
    # —— 大洋洲 / 原住民语言 ——
    "haw": "Pahu ʻŌlelo",         # Pahu(匣/箱) + ʻŌlelo(语)
    "mi": "Pouaka Reo",           # Pouaka(盒) + Reo(语)
    "qu": "Simi Wasi",            # Simi(语) + Wasi(家/屋)
    "gn": "Ñe'ẽ Róga",            # Ñe'ẽ(语) + Róga(家/屋)
    "ay": "Aru Wasi",             # Aru(语) + Wasi(家/屋)
    "nv": "Bizaad Hooghan",       # Bizaad(语) + Hooghan(屋)
    "ain": "イタㇰチセ",           # itak(语) + cise(屋)，阿伊努语片假名
    "za": "Vahhab",               # vah(语) + hab(匣，壮语汉借)
    "ii": "ꉙꅉ",                  # ꉙ(语) + ꅉ(处/所)，彝文
    "khb": "ᦅᧄᦵᦣᦲᧃ",             # ᦅᧄ(语) + ᦵᦣᦲᧃ(屋)，傣泐文
    "hea": "Hmub Zaid",           # Hmub(苗语) + Zaid(家)，黔东苗文
    "kmc": "Gaeml Yanc",          # Gaeml(侗语) + Yanc(家)，侗文
    "tji": "Bizisa Ho",           # Bizisa(土家语) + Ho(盒，土家语汉借)
}

# 不在 BRAND 里的课程语言（方言 / 盲文 / 活动语言）继续用「语」与旧 LOGOS 值
