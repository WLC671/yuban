# -*- coding: utf-8 -*-
"""单元 3-20 的扩展内容：每个单元 +4 个词、+2 个词组、+2 个句子。

设计原则（也是这次改版的核心）：
  · 词组只用本单元或更早的词组成，学完立刻能拼出一句人话；
  · 句子普遍 3~6 个词块，给前端"拼句"练习当素材，词块顺序就是正确语序；
  · 汉语、日语、粤语不分词，所以显式给出词块（S 里传列表），其余语种按空格切。

这里重新定义 K/S，是为了不跟 curriculum 形成循环导入（curriculum 反过来要 import 本模块）。
"""


def K(z, e, j, k, s, d, y, f, r):
    """九语词条：(写法, 注音)；日语是 (写法, 假名, 罗马字)。"""
    return {
        "zh": z[0] + "|" + z[1], "en": e[0] + "|" + e[1],
        "ja": "|".join(j), "ko": k[0] + "|" + k[1],
        "es": s[0] + "|" + s[1], "de": d[0] + "|" + d[1],
        "yue": y[0] + "|" + y[1], "fr": f[0] + "|" + f[1],
        "ru": r[0] + "|" + r[1],
    }


def _flat(v):
    return "".join(v) if isinstance(v, (list, tuple)) else v


def S(z, e, j, k, s, d, y, f, r):
    """句子：传列表的语言（汉语/日语/粤语）会保留词块，供拼句用。"""
    out, cols = {}, (("zh", z), ("en", e), ("ja", j), ("ko", k), ("es", s),
                     ("de", d), ("yue", y), ("fr", f), ("ru", r))
    for code, v in cols:
        out[code] = _flat(v)
        if isinstance(v, (list, tuple)):
            out[code + "_toks"] = list(v)
    out["d"] = {"zh": _flat(z), "en": _flat(e)}
    return out


EXT = {}

EXT[3] = {  # 数字
    "w": [
        K(("零", "líng"), ("zero", "ˈzɪəroʊ"), ("ゼロ", "ゼロ", "zero"), ("영", "yeong"), ("cero", "ˈθeɾo"), ("null", "nʊl"), ("零", "ling4"), ("zéro", "zeʁo"), ("ноль", "nolʲ")),
        K(("百", "bǎi"), ("hundred", "ˈhʌndrəd"), ("百", "ひゃく", "hyaku"), ("백", "baek"), ("cien", "θjen"), ("hundert", "ˈhʊndɐt"), ("百", "baak3"), ("cent", "sɑ̃"), ("сто", "sto")),
        K(("千", "qiān"), ("thousand", "ˈθaʊznd"), ("千", "せん", "sen"), ("천", "cheon"), ("mil", "mil"), ("tausend", "ˈtaʊzn̩t"), ("千", "cin1"), ("mille", "mil"), ("тысяча", "ˈtɨsʲɪtɕə")),
        K(("半", "bàn"), ("half", "hɑːf"), ("半分", "はんぶん", "hanbun"), ("반", "ban"), ("medio", "ˈmeðjo"), ("halb", "halp"), ("半", "bun3"), ("demi", "dəmi"), ("половина", "pəlɐˈvʲinə")),
    ],
    "p": [
        K(("多少个？", "duō shao ge"), ("how many", "haʊ ˈmɛni"), ("いくつ", "いくつ", "ikutsu"), ("몇 개", "myeot gae"), ("cuántos", "ˈkwantos"), ("wie viele", "viː ˈfiːlə"), ("几多个？", "gei2 do1 go3"), ("combien", "kɔ̃bjɛ̃"), ("сколько", "ˈskolʲkə")),
        K(("我有两个", "wǒ yǒu liǎng ge"), ("I have two", "aɪ hæv tuː"), ("二つある", "ふたつある", "futatsu aru"), ("두 개 있어요", "du gae isseoyo"), ("tengo dos", "ˈteŋgo ðos"), ("ich habe zwei", "ɪç ˈhaːbə tsvaɪ"), ("我有两个", "ngo5 jau5 loeng5 go3"), ("j'en ai deux", "ʒɑ̃n e dø"), ("у меня два", "ʊ mʲɪˈnʲa dva")),
    ],
    "s": [
        S(["我", "有", "两本", "书"], "I have two books", ["私", "は", "本", "を", "二冊", "持って", "います"], "책이 두 권 있어요", "Tengo dos libros", "Ich habe zwei Bücher", ["我", "有", "两本", "书"], "J'ai deux livres", "У меня две книги"),
        S(["这里", "有", "多少", "人？"], "How many people are here?", ["ここ", "に", "何人", "います", "か？"], "여기 몇 명 있어요?", "¿Cuántas personas hay aquí?", "Wie viele Leute sind hier?", ["呢度", "有", "几多", "人？"], "Combien de personnes ici ?", "Сколько здесь людей?"),
    ],
}

EXT[4] = {  # 问候与礼貌
    "w": [
        K(("晚安", "wǎn ān"), ("good night", "ɡʊd naɪt"), ("おやすみ", "おやすみ", "oyasumi"), ("안녕히 주무세요", "annyeonghi jumuseyo"), ("buenas noches", "ˈbwenas ˈnotʃes"), ("gute Nacht", "ˈɡuːtə naxt"), ("晚安", "maan5 on1"), ("bonne nuit", "bɔn nɥi"), ("спокойной ночи", "spɐˈkojnəj ˈnotɕɪ")),
        K(("欢迎", "huān yíng"), ("welcome", "ˈwɛlkəm"), ("ようこそ", "ようこそ", "yōkoso"), ("환영합니다", "hwanyeonghamnida"), ("bienvenido", "bjembeˈniðo"), ("willkommen", "vɪlˈkɔmən"), ("歡迎", "fun1 jing4"), ("bienvenue", "bjɛ̃vny"), ("добро пожаловать", "dɐˈbro pɐˈʐaləvətʲ")),
        K(("干杯", "gān bēi"), ("cheers", "tʃɪəz"), ("乾杯", "かんぱい", "kanpai"), ("건배", "geonbae"), ("salud", "saˈluð"), ("Prost", "pʁoːst"), ("飲杯", "jam2 bui1"), ("santé", "sɑ̃te"), ("за здоровье", "zə zdɐˈrovʲjə")),
        K(("保重", "bǎo zhòng"), ("take care", "teɪk kɛə"), ("お大事に", "おだいじに", "odaiji ni"), ("몸조심하세요", "momjosimhaseyo"), ("cuídate", "ˈkwiðate"), ("mach's gut", "maxs ɡuːt"), ("保重", "bou2 zung6"), ("prends soin de toi", "pʁɑ̃ swɛ̃ də twa"), ("береги себя", "bʲɪrʲɪˈɡʲi sʲɪˈbʲa")),
    ],
    "p": [
        K(("谢谢你的帮助", "xiè xie nǐ de bāng zhù"), ("thanks for your help", "θæŋks fɔː jɔː hɛlp"), ("助けてくれてありがとう", "たすけてくれてありがとう", "tasukete kurete arigatō"), ("도와주셔서 감사합니다", "dowajusyeoseo gamsahamnida"), ("gracias por tu ayuda", "ˈɡɾaθjas poɾ tu aˈʝuða"), ("danke für deine Hilfe", "ˈdaŋkə fyːɐ ˈdaɪnə ˈhɪlfə"), ("多谢你帮手", "do1 ze6 nei5 bong1 sau2"), ("merci pour ton aide", "mɛʁsi puʁ tɔ̃n ɛd"), ("спасибо за помощь", "spɐˈsʲibə zə ˈpomətɕ")),
        K(("不客气", "bú kè qi"), ("you're welcome", "jɔː ˈwɛlkəm"), ("どういたしまして", "どういたしまして", "dō itashimashite"), ("천만에요", "cheonmaneyo"), ("de nada", "de ˈnaða"), ("gern geschehen", "ɡɛʁn ɡəˈʃeːən"), ("唔使客气", "m4 sai2 haak3 hei3"), ("je vous en prie", "ʒə vu zɑ̃ pʁi"), ("не за что", "nʲɪ ˈza ʂtə")),
    ],
    "s": [
        S(["谢谢", "，", "再见", "！"], "Thank you, goodbye!", ["ありがとう", "、", "さようなら"], "감사합니다, 안녕히 가세요", "¡Gracias, adiós!", "Danke, auf Wiedersehen!", ["多谢", "，", "再见", "！"], "Merci, au revoir !", "Спасибо, до свидания!"),
        S(["请", "再", "说", "一次", "。"], "Please say that again.", ["もう一度", "言って", "ください"], "다시 말해 주세요", "Repítelo, por favor", "Bitte sag das noch einmal", ["请", "再", "讲", "一次", "。"], "Répétez, s'il vous plaît", "Повторите, пожалуйста"),
    ],
}

EXT[5] = {  # 人称与自我介绍
    "w": [
        K(("您", "nín"), ("you (polite)", "juː pəˈlaɪt"), ("あなた", "あなた", "anata"), ("당신", "dangsin"), ("usted", "usˈteð"), ("Sie", "ziː"), ("你", "nei5"), ("vous", "vu"), ("Вы", "vɨ")),
        K(("谁", "shéi"), ("who", "huː"), ("誰", "だれ", "dare"), ("누구", "nugu"), ("quién", "kjen"), ("wer", "veːɐ"), ("边个", "bin1 go3"), ("qui", "ki"), ("кто", "kto")),
        K(("什么", "shén me"), ("what", "wʌt"), ("何", "なに", "nani"), ("무엇", "mueot"), ("qué", "ke"), ("was", "vas"), ("咩", "me1"), ("quoi", "kwa"), ("что", "ʂto")),
        K(("大家", "dà jiā"), ("everyone", "ˈɛvriwʌn"), ("みんな", "みんな", "minna"), ("여러분", "yeoreobun"), ("todos", "ˈtoðos"), ("alle", "ˈalə"), ("大家", "daai6 gaa1"), ("tout le monde", "tu lə mɔ̃d"), ("все", "fsʲe")),
    ],
    "p": [
        K(("我叫……", "wǒ jiào"), ("my name is", "maɪ neɪm ɪz"), ("私は…といいます", "わたしは…といいます", "watashi wa … to iimasu"), ("제 이름은 …입니다", "je ireumeun …imnida"), ("me llamo", "me ˈʝamo"), ("ich heiße", "ɪç ˈhaɪsə"), ("我叫……", "ngo5 giu3"), ("je m'appelle", "ʒə mapɛl"), ("меня зовут", "mʲɪˈnʲa zɐˈvut")),
        K(("你呢？", "nǐ ne"), ("and you?", "ænd juː"), ("あなたは？", "あなたは", "anata wa"), ("당신은요?", "dangsineunyo"), ("¿y tú?", "i tu"), ("und du?", "ʊnt duː"), ("你呢？", "nei5 ne1"), ("et toi ?", "e twa"), ("а ты?", "a tɨ")),
    ],
    "s": [
        S(["我", "叫", "小王", "，", "你", "呢？"], "My name is Wang. And you?", ["私", "は", "王", "です", "。", "あなた", "は？"], "저는 왕입니다. 당신은요?", "Me llamo Wang. ¿Y tú?", "Ich heiße Wang. Und du?", ["我", "叫", "小王", "，", "你", "呢？"], "Je m'appelle Wang. Et toi ?", "Меня зовут Ван. А ты?"),
        S(["他", "是", "我", "的", "朋友", "。"], "He is my friend.", ["彼", "は", "私", "の", "友達", "です"], "그는 제 친구입니다", "Él es mi amigo", "Er ist mein Freund", ["佢", "係", "我", "朋友", "。"], "C'est mon ami", "Он мой друг"),
    ],
}

EXT[6] = {  # 家庭与朋友
    "w": [
        K(("爷爷", "yé ye"), ("grandfather", "ˈɡrænfɑːðə"), ("おじいさん", "おじいさん", "ojīsan"), ("할아버지", "harabeoji"), ("abuelo", "aˈβwelo"), ("Großvater", "ˈɡʁoːsfaːtɐ"), ("爺爺", "je4 je4"), ("grand-père", "ɡʁɑ̃pɛʁ"), ("дедушка", "ˈdʲedʊʂkə")),
        K(("奶奶", "nǎi nai"), ("grandmother", "ˈɡrænmʌðə"), ("おばあさん", "おばあさん", "obāsan"), ("할머니", "halmeoni"), ("abuela", "aˈβwela"), ("Großmutter", "ˈɡʁoːsmʊtɐ"), ("嫲嫲", "maa4 maa4"), ("grand-mère", "ɡʁɑ̃mɛʁ"), ("бабушка", "ˈbabʊʂkə")),
        K(("弟弟", "dì di"), ("younger brother", "ˈjʌŋɡə ˈbrʌðə"), ("弟", "おとうと", "otōto"), ("남동생", "namdongsaeng"), ("hermano menor", "eɾˈmano meˈnoɾ"), ("jüngerer Bruder", "ˈjʏŋəʁɐ ˈbʁuːdɐ"), ("细佬", "sai3 lou2"), ("frère cadet", "fʁɛʁ kadɛ"), ("младший брат", "ˈmlatʂɨj brat")),
        K(("妹妹", "mèi mei"), ("younger sister", "ˈjʌŋɡə ˈsɪstə"), ("妹", "いもうと", "imōto"), ("여동생", "yeodongsaeng"), ("hermana menor", "eɾˈmana meˈnoɾ"), ("jüngere Schwester", "ˈjʏŋəʁə ˈʃvɛstɐ"), ("妹妹", "mui4 mui4"), ("sœur cadette", "sœʁ kadɛt"), ("младшая сестра", "ˈmlatʂəjə sʲɪˈstra")),
    ],
    "p": [
        K(("我家有四口人", "wǒ jiā yǒu sì kǒu rén"), ("there are four of us", "ðɛə ɑː fɔː ɒv ʌs"), ("家族は四人です", "かぞくはよにんです", "kazoku wa yo-nin desu"), ("우리 가족은 네 명입니다", "uri gajogeun ne myeongimnida"), ("somos cuatro en casa", "ˈsomos ˈkwatɾo en ˈkasa"), ("wir sind vier zu Hause", "viːɐ zɪnt fiːɐ tsuː ˈhaʊzə"), ("我屋企有四个人", "ngo5 uk1 kei2 jau5 sei3 go3 jan4"), ("nous sommes quatre", "nu sɔm katʁ"), ("нас четверо", "nas ˈtɕetvʲɪrə")),
        K(("这是我的家人", "zhè shì wǒ de jiā rén"), ("this is my family", "ðɪs ɪz maɪ ˈfæməli"), ("これは私の家族です", "これはわたしのかぞくです", "kore wa watashi no kazoku desu"), ("이건 제 가족입니다", "igeon je gajogimnida"), ("esta es mi familia", "ˈesta es mi faˈmilia"), ("das ist meine Familie", "das ɪst ˈmaɪnə faˈmiːliə"), ("呢个系我家人", "ni1 go3 hai6 ngo5 gaa1 jan4"), ("voici ma famille", "vwasi ma famij"), ("это моя семья", "ˈɛtə mɐˈja sʲɪˈmʲja")),
    ],
    "s": [
        S(["我", "有", "一个", "弟弟", "和", "一个", "妹妹", "。"], "I have a younger brother and a younger sister.", ["弟", "と", "妹", "が", "います"], "남동생과 여동생이 있어요", "Tengo un hermano y una hermana menores", "Ich habe einen Bruder und eine Schwester", ["我", "有", "一个", "细佬", "同", "一个", "妹妹", "。"], "J'ai un frère et une sœur cadets", "У меня есть младший брат и младшая сестра"),
        S(["我", "奶奶", "做饭", "很", "好吃", "。"], "My grandmother cooks very well.", ["祖母", "の", "料理", "は", "おいしい", "です"], "할머니 요리가 맛있어요", "Mi abuela cocina muy bien", "Meine Großmutter kocht gut", ["我", "嫲嫲", "煮饭", "好好", "食", "。"], "Ma grand-mère cuisine très bien", "Моя бабушка вкусно готовит"),
    ],
}

EXT[7] = {  # 食物与饮料
    "w": [
        K(("面条", "miàn tiáo"), ("noodles", "ˈnuːdlz"), ("麺", "めん", "men"), ("국수", "guksu"), ("fideos", "ˈfiðjos"), ("Nudeln", "ˈnuːdl̩n"), ("面", "min6"), ("nouilles", "nuj"), ("лапша", "lɐpˈʂa")),
        K(("汤", "tāng"), ("soup", "suːp"), ("スープ", "スープ", "sūpu"), ("수프", "supeu"), ("sopa", "ˈsopa"), ("Suppe", "ˈzʊpə"), ("汤", "tong1"), ("soupe", "sup"), ("суп", "sup")),
        K(("糖", "táng"), ("sugar", "ˈʃʊɡə"), ("砂糖", "さとう", "satō"), ("설탕", "seoltang"), ("azúcar", "aˈθukaɾ"), ("Zucker", "ˈtsʊkɐ"), ("糖", "tong4"), ("sucre", "sykʁ"), ("сахар", "ˈsaxər")),
        K(("盐", "yán"), ("salt", "sɔːlt"), ("塩", "しお", "shio"), ("소금", "sogeum"), ("sal", "sal"), ("Salz", "zalts"), ("盐", "jim4"), ("sel", "sɛl"), ("соль", "solʲ")),
    ],
    "p": [
        K(("一杯水", "yì bēi shuǐ"), ("a glass of water", "ə ɡlɑːs ɒv ˈwɔːtə"), ("水一杯", "みずいっぱい", "mizu ippai"), ("물 한 잔", "mul han jan"), ("un vaso de agua", "um ˈbaso ðe ˈaɣwa"), ("ein Glas Wasser", "aɪn ɡlaːs ˈvasɐ"), ("一杯水", "jat1 bui1 seoi2"), ("un verre d'eau", "œ̃ vɛʁ do"), ("стакан воды", "stɐˈkan vɐˈdɨ")),
        K(("我不吃肉", "wǒ bù chī ròu"), ("I don't eat meat", "aɪ doʊnt iːt miːt"), ("肉を食べません", "にくをたべません", "niku o tabemasen"), ("고기를 안 먹어요", "gogireul an meogeoyo"), ("no como carne", "no ˈkomo ˈkaɾne"), ("ich esse kein Fleisch", "ɪç ˈɛsə kaɪn flaɪʃ"), ("我唔食肉", "ngo5 m4 sik6 juk6"), ("je ne mange pas de viande", "ʒə nə mɑ̃ʒ pa də vjɑ̃d"), ("я не ем мясо", "ja nʲɛ jɛm ˈmʲasə")),
    ],
    "s": [
        S(["我", "想", "喝", "一杯", "茶", "。"], "I'd like a cup of tea.", ["お茶", "を", "一杯", "ください"], "차 한 잔 주세요", "Quiero un té", "Ich möchte einen Tee", ["我", "想", "饮", "杯", "茶", "。"], "Je voudrais un thé", "Я хочу чашку чая"),
        S(["这个", "汤", "有点", "咸", "。"], "This soup is a bit salty.", ["この", "スープ", "は", "少し", "塩辛い", "です"], "이 수프는 좀 짜요", "Esta sopa está un poco salada", "Diese Suppe ist etwas salzig", ["呢个", "汤", "有啲", "咸", "。"], "Cette soupe est un peu salée", "Этот суп немного солёный"),
    ],
}

EXT[8] = {  # 颜色与形状
    "w": [
        K(("粉色", "fěn sè"), ("pink", "pɪŋk"), ("ピンク", "ピンク", "pinku"), ("분홍색", "bunhongsaek"), ("rosa", "ˈrosa"), ("rosa", "ˈʁoːza"), ("粉红色", "fan2 hung4 sik1"), ("rose", "ʁoz"), ("розовый", "ˈrozəvɨj")),
        K(("橙色", "chéng sè"), ("orange", "ˈɒrɪndʒ"), ("オレンジ", "オレンジ", "orenji"), ("주황색", "juhwangsaek"), ("naranja", "naˈɾaŋxa"), ("orange", "oˈʁaŋʒə"), ("橙色", "caang2 sik1"), ("orange", "ɔʁɑ̃ʒ"), ("оранжевый", "ɐˈranʐɨvɨj")),
        K(("灰色", "huī sè"), ("gray", "ɡreɪ"), ("灰色", "はいいろ", "haiiro"), ("회색", "hoesaek"), ("gris", "ɡɾis"), ("grau", "ɡʁaʊ"), ("灰色", "fui1 sik1"), ("gris", "ɡʁi"), ("серый", "ˈsʲerɨj")),
        K(("棕色", "zōng sè"), ("brown", "braʊn"), ("茶色", "ちゃいろ", "chairo"), ("갈색", "galsaek"), ("marrón", "maˈron"), ("braun", "bʁaʊn"), ("啡色", "fe1 sik1"), ("marron", "maʁɔ̃"), ("коричневый", "kɐˈrʲitɕnʲɪvɨj")),
    ],
    "p": [
        K(("什么颜色？", "shén me yán sè"), ("what color?", "wʌt ˈkʌlə"), ("何色？", "なにいろ", "nani iro"), ("무슨 색?", "museun saek"), ("¿de qué color?", "de ke koˈloɾ"), ("welche Farbe?", "ˈvɛlçə ˈfaʁbə"), ("咩颜色？", "me1 ngaan4 sik1"), ("de quelle couleur ?", "də kɛl kulœʁ"), ("какого цвета?", "kɐˈkovə ˈtsvʲetə")),
        K(("我喜欢蓝色", "wǒ xǐ huan lán sè"), ("I like blue", "aɪ laɪk bluː"), ("青が好きです", "あおがすきです", "ao ga suki desu"), ("파란색을 좋아해요", "paransaekeul joahaeyo"), ("me gusta el azul", "me ˈɡusta el aˈθul"), ("ich mag Blau", "ɪç maːk blaʊ"), ("我钟意蓝色", "ngo5 zung1 ji3 laam4 sik1"), ("j'aime le bleu", "ʒɛm lə blø"), ("мне нравится синий", "mnʲe ˈnravʲɪtsə ˈsʲinʲɪj")),
    ],
    "s": [
        S(["这件", "衣服", "是", "红色", "的", "。"], "This shirt is red.", ["この", "服", "は", "赤い", "です"], "이 옷은 빨간색이에요", "Esta camisa es roja", "Dieses Hemd ist rot", ["呢件", "衫", "系", "红色", "嘅", "。"], "Cette chemise est rouge", "Эта рубашка красная"),
        S(["我", "的", "包", "是", "黑色", "，", "你", "的", "呢？"], "My bag is black, and yours?", ["私", "の", "かばん", "は", "黒", "です", "。", "あなた", "は？"], "제 가방은 검정색인데, 당신은요?", "Mi bolso es negro, ¿y el tuyo?", "Meine Tasche ist schwarz, und deine?", ["我", "个", "袋", "系", "黑色", "，", "你", "嘅", "呢？"], "Mon sac est noir, et le tien ?", "Моя сумка чёрная, а твоя?"),
    ],
}

EXT[9] = {  # 时间与日期
    "w": [
        K(("上午", "shàng wǔ"), ("morning", "ˈmɔːnɪŋ"), ("午前", "ごぜん", "gozen"), ("오전", "ojeon"), ("la mañana", "la maˈɲana"), ("Vormittag", "ˈfoːɐmɪtaːk"), ("上午", "soeng6 ng5"), ("matin", "matɛ̃"), ("утро", "ˈutrə")),
        K(("下午", "xià wǔ"), ("afternoon", "ˌɑːftəˈnuːn"), ("午後", "ごご", "gogo"), ("오후", "ohu"), ("la tarde", "la ˈtaɾðe"), ("Nachmittag", "ˈnaːxmitaːk"), ("下午", "haa6 ng5"), ("après-midi", "apʁɛmidi"), ("день", "dʲenʲ")),
        K(("晚上", "wǎn shang"), ("evening", "ˈiːvnɪŋ"), ("夜", "よる", "yoru"), ("저녁", "jeonyeok"), ("la noche", "la ˈnotʃe"), ("Abend", "ˈaːbn̩t"), ("夜晚", "je6 maan5"), ("soir", "swaʁ"), ("вечер", "ˈvʲetɕɪr")),
        K(("周末", "zhōu mò"), ("weekend", "ˌwiːkˈɛnd"), ("週末", "しゅうまつ", "shūmatsu"), ("주말", "jumal"), ("fin de semana", "fin de seˈmana"), ("Wochenende", "ˈvɔxənɛndə"), ("周末", "zau1 mut6"), ("week-end", "wikɛnd"), ("выходные", "vɨxɐdˈnɨjə")),
    ],
    "p": [
        K(("几点了？", "jǐ diǎn le"), ("what time is it?", "wʌt taɪm ɪz ɪt"), ("何時ですか", "なんじですか", "nanji desu ka"), ("몇 시예요?", "myeot siyeyo"), ("¿qué hora es?", "ke ˈoɾa es"), ("wie viel Uhr ist es?", "viː fiːl uːɐ ɪst ɛs"), ("几点？", "gei2 dim2"), ("quelle heure est-il ?", "kɛl œʁ ɛ til"), ("который час?", "kɐˈtorɨj tɕas")),
        K(("明天早上", "míng tiān zǎo shang"), ("tomorrow morning", "təˈmɒroʊ ˈmɔːnɪŋ"), ("明日の朝", "あしたのあさ", "ashita no asa"), ("내일 아침", "naeil achim"), ("mañana por la mañana", "maˈɲana poɾ la maˈɲana"), ("morgen früh", "ˈmɔʁɡn̩ fʁyː"), ("听朝", "ting1 ziu1"), ("demain matin", "dəmɛ̃ matɛ̃"), ("завтра утром", "ˈzaftrə ˈutrəm")),
    ],
    "s": [
        S(["现在", "三点半", "。"], "It's half past three.", ["今", "、", "三時半", "です"], "지금 세 시 반이에요", "Son las tres y media", "Es ist halb vier", ["而家", "三点半", "。"], "Il est trois heures et demie", "Сейчас полчетвёртого"),
        S(["周末", "我", "有空", "。"], "I'm free on the weekend.", ["週末", "は", "暇", "です"], "주말에 시간이 있어요", "El fin de semana estoy libre", "Am Wochenende habe ich Zeit", ["周末", "我", "有空", "。"], "Je suis libre le week-end", "На выходных я свободен"),
    ],
}

EXT[10] = {  # 动物与自然
    "w": [
        K(("兔子", "tù zi"), ("rabbit", "ˈræbɪt"), ("うさぎ", "うさぎ", "usagi"), ("토끼", "tokki"), ("conejo", "koˈnexo"), ("Kaninchen", "kaˈniːnçən"), ("兔仔", "tou3 zai2"), ("lapin", "lapɛ̃"), ("кролик", "ˈkrolʲɪk")),
        K(("猪", "zhū"), ("pig", "pɪɡ"), ("豚", "ぶた", "buta"), ("돼지", "dwaeji"), ("cerdo", "ˈθeɾðo"), ("Schwein", "ʃvaɪn"), ("猪", "zyu1"), ("cochon", "kɔʃɔ̃"), ("свинья", "svʲɪˈnʲja")),
        K(("羊", "yáng"), ("sheep", "ʃiːp"), ("羊", "ひつじ", "hitsuji"), ("양", "yang"), ("oveja", "oˈβexa"), ("Schaf", "ʃaːf"), ("羊", "joeng4"), ("mouton", "mutɔ̃"), ("овца", "ɐfˈtsa")),
        K(("鸡", "jī"), ("chicken", "ˈtʃɪkɪn"), ("鶏", "にわとり", "niwatori"), ("닭", "dak"), ("pollo", "ˈpoʎo"), ("Huhn", "huːn"), ("鸡", "gai1"), ("poulet", "pulɛ"), ("курица", "ˈkurʲɪtsə")),
    ],
    "p": [
        K(("一只猫", "yì zhī māo"), ("a cat", "ə kæt"), ("猫一匹", "ねこいっぴき", "neko ippiki"), ("고양이 한 마리", "goyangi han mari"), ("un gato", "un ˈɡato"), ("eine Katze", "ˈaɪnə ˈkatsə"), ("一只猫", "jat1 zek3 maau1"), ("un chat", "œ̃ ʃa"), ("одна кошка", "ɐdˈna ˈkoʂkə")),
        K(("在海边", "zài hǎi biān"), ("by the sea", "baɪ ðə siː"), ("海のそば", "うみのそば", "umi no soba"), ("바닷가에", "badatgae"), ("junto al mar", "ˈxunto al maɾ"), ("am Meer", "am meːɐ"), ("海边", "hoi2 bin1"), ("au bord de la mer", "o bɔʁ də la mɛʁ"), ("у моря", "ʊ ˈmorʲə")),
    ],
    "s": [
        S(["我", "养了", "一只", "狗", "。"], "I have a dog.", ["犬", "を", "一匹", "飼って", "います"], "개를 한 마리 키워요", "Tengo un perro", "Ich habe einen Hund", ["我", "养咗", "一只", "狗", "。"], "J'ai un chien", "У меня есть собака"),
        S(["山", "上", "有", "雪", "。"], "There is snow on the mountain.", ["山", "に", "雪", "が", "あります"], "산에 눈이 있어요", "Hay nieve en la montaña", "Auf dem Berg liegt Schnee", ["山", "上", "有", "雪", "。"], "Il y a de la neige sur la montagne", "В горах снег"),
    ],
}

EXT[11] = {  # 身体与健康
    "w": [
        K(("牙", "yá"), ("tooth", "tuːθ"), ("歯", "は", "ha"), ("이", "i"), ("diente", "ˈdjente"), ("Zahn", "tsaːn"), ("牙", "ngaa4"), ("dent", "dɑ̃"), ("зуб", "zup")),
        K(("头发", "tóu fa"), ("hair", "hɛə"), ("髪", "かみ", "kami"), ("머리카락", "meorikarak"), ("pelo", "ˈpelo"), ("Haare", "ˈhaːʁə"), ("头发", "tau4 faat3"), ("cheveux", "ʃəvø"), ("волосы", "ˈvoləsɨ")),
        K(("药", "yào"), ("medicine", "ˈmɛdɪsɪn"), ("薬", "くすり", "kusuri"), ("약", "yak"), ("medicina", "meðiˈθina"), ("Medikament", "medikaˈmɛnt"), ("药", "joek6"), ("médicament", "medikamɑ̃"), ("лекарство", "lʲɪˈkarstvə")),
        K(("医院", "yī yuàn"), ("hospital", "ˈhɒspɪtl"), ("病院", "びょういん", "byōin"), ("병원", "byeongwon"), ("hospital", "ospiˈtal"), ("Krankenhaus", "ˈkʁaŋkn̩haʊs"), ("医院", "ji1 jyun2"), ("hôpital", "ɔpital"), ("больница", "bɐlʲˈnʲitsə")),
    ],
    "p": [
        K(("我头疼", "wǒ tóu téng"), ("my head hurts", "maɪ hɛd hɜːts"), ("頭が痛いです", "あたまがいたいです", "atama ga itai desu"), ("머리가 아파요", "meoriga apayo"), ("me duele la cabeza", "me ˈðwele la kaˈβeθa"), ("ich habe Kopfschmerzen", "ɪç ˈhaːbə ˈkɔpfʃmɛʁtsn̩"), ("我头痛", "ngo5 tau4 tung3"), ("j'ai mal à la tête", "ʒe mal a la tɛt"), ("у меня болит голова", "ʊ mʲɪˈnʲa bɐˈlʲit ɡəlɐˈva")),
        K(("吃药", "chī yào"), ("take medicine", "teɪk ˈmɛdɪsɪn"), ("薬を飲む", "くすりをのむ", "kusuri o nomu"), ("약을 먹다", "yageul meokda"), ("tomar la medicina", "toˈmaɾ la meðiˈθina"), ("Medikamente nehmen", "medikaˈmɛntə ˈneːmən"), ("食药", "sik6 joek6"), ("prendre un médicament", "pʁɑ̃dʁ œ̃ medikamɑ̃"), ("принимать лекарство", "prʲɪnʲɪˈmatʲ lʲɪˈkarstvə")),
    ],
    "s": [
        S(["我", "牙", "疼", "，", "要", "看", "医生", "。"], "My tooth hurts; I need to see a doctor.", ["歯", "が", "痛い", "ので", "、", "医者", "に", "行きます"], "이가 아파서 병원에 가요", "Me duele un diente, tengo que ir al médico", "Mein Zahn tut weh, ich muss zum Arzt", ["我", "牙痛", "，", "要", "睇", "医生", "。"], "J'ai mal aux dents, je dois voir un médecin", "У меня болит зуб, мне нужно к врачу"),
        S(["请", "多", "喝水", "，", "早点", "睡", "。"], "Drink more water and sleep early.", ["水", "を", "たくさん", "飲んで", "、", "早く", "寝て", "ください"], "물을 많이 마시고 일찍 자세요", "Bebe más agua y duerme temprano", "Trink mehr Wasser und schlaf früh", ["饮", "多啲", "水", "，", "早啲", "瞓", "。"], "Bois plus d'eau et couche-toi tôt", "Пей больше воды и ложись раньше"),
    ],
}

EXT[12] = {  # 衣物与购物
    "w": [
        K(("裤子", "kù zi"), ("trousers", "ˈtraʊzəz"), ("ズボン", "ズボン", "zubon"), ("바지", "baji"), ("pantalones", "pantaˈlones"), ("Hose", "ˈhoːzə"), ("裤", "fu3"), ("pantalon", "pɑ̃talɔ̃"), ("брюки", "ˈbrʲʉkʲɪ")),
        K(("裙子", "qún zi"), ("skirt", "skɜːt"), ("スカート", "スカート", "sukāto"), ("치마", "chima"), ("falda", "ˈfalda"), ("Rock", "ʁɔk"), ("裙", "kwan4"), ("jupe", "ʒyp"), ("юбка", "ˈjupkə")),
        K(("眼镜", "yǎn jìng"), ("glasses", "ˈɡlɑːsɪz"), ("眼鏡", "めがね", "megane"), ("안경", "angyeong"), ("gafas", "ˈɡafas"), ("Brille", "ˈbʁɪlə"), ("眼镜", "ngaan5 geng3"), ("lunettes", "lynɛt"), ("очки", "ɐtɕˈkʲi")),
        K(("手表", "shǒu biǎo"), ("watch", "wɒtʃ"), ("腕時計", "うでどけい", "udedokei"), ("손목시계", "sonmoksigye"), ("reloj", "reˈlox"), ("Uhr", "uːɐ"), ("手表", "sau2 biu1"), ("montre", "mɔ̃tʁ"), ("часы", "tɕɪˈsɨ")),
    ],
    "p": [
        K(("太贵了", "tài guì le"), ("too expensive", "tuː ɪkˈspɛnsɪv"), ("高すぎます", "たかすぎます", "takasugimasu"), ("너무 비싸요", "neomu bissayo"), ("es demasiado caro", "es ðemaˈsjaðo ˈkaɾo"), ("zu teuer", "tsuː ˈtɔʏɐ"), ("太贵喇", "taai3 gwai3 laa3"), ("c'est trop cher", "sɛ tʁo ʃɛʁ"), ("слишком дорого", "ˈslʲiʂkəm ˈdorəɡə")),
        K(("可以试穿吗？", "kě yǐ shì chuān ma"), ("can I try it on?", "kæn aɪ traɪ ɪt ɒn"), ("試着できますか", "しちゃくできますか", "shichaku dekimasu ka"), ("입어봐도 돼요?", "ibeobwado dwaeyo"), ("¿puedo probármelo?", "ˈpweðo pɾoˈβaɾmelo"), ("kann ich es anprobieren?", "kan ɪç ɛs ˈanpʁobiːʁən"), ("可唔可以试下？", "ho2 m4 ho2 ji5 si3 haa5"), ("je peux l'essayer ?", "ʒə pø leseje"), ("можно примерить?", "ˈmoʐnə prʲɪˈmʲerʲɪtʲ")),
    ],
    "s": [
        S(["这", "条", "裤子", "多少", "钱", "？"], "How much are these trousers?", ["この", "ズボン", "は", "いくら", "です", "か"], "이 바지 얼마예요?", "¿Cuánto cuestan estos pantalones?", "Wie viel kosten diese Hose?", ["呢", "条", "裤", "几多", "钱", "？"], "Combien coûtent ce pantalon ?", "Сколько стоят эти брюки?"),
        S(["我", "想", "买", "一件", "衬衫", "。"], "I want to buy a shirt.", ["シャツ", "を", "一枚", "買いたい", "です"], "셔츠 한 장 사고 싶어요", "Quiero comprar una camisa", "Ich möchte ein Hemd kaufen", ["我", "想", "买", "一件", "恤衫", "。"], "Je voudrais acheter une chemise", "Я хочу купить рубашку"),
    ],
}

EXT[13] = {  # 住家与家具
    "w": [
        K(("客厅", "kè tīng"), ("living room", "ˈlɪvɪŋ ruːm"), ("居間", "いま", "ima"), ("거실", "geosil"), ("salón", "saˈlon"), ("Wohnzimmer", "ˈvoːntsɪmɐ"), ("客厅", "haak3 teng1"), ("salon", "salɔ̃"), ("гостиная", "ɡɐˈsʲtʲinəjə")),
        K(("阳台", "yáng tái"), ("balcony", "ˈbælkəni"), ("バルコニー", "バルコニー", "barukonī"), ("발코니", "balkoni"), ("balcón", "balˈkon"), ("Balkon", "balˈkɔŋ"), ("露台", "lou6 toi4"), ("balcon", "balkɔ̃"), ("балкон", "bɐlˈkon")),
        K(("灯", "dēng"), ("lamp", "læmp"), ("電気", "でんき", "denki"), ("램프", "raempeu"), ("lámpara", "ˈlampara"), ("Lampe", "ˈlampə"), ("灯", "dang1"), ("lampe", "lɑ̃p"), ("лампа", "ˈlampə")),
        K(("沙发", "shā fā"), ("sofa", "ˈsoʊfə"), ("ソファ", "ソファ", "sofa"), ("소파", "sopa"), ("sofá", "soˈfa"), ("Sofa", "ˈzoːfa"), ("梳化", "so1 faa2"), ("canapé", "kanape"), ("диван", "dʲɪˈvan")),
    ],
    "p": [
        K(("我在家", "wǒ zài jiā"), ("I'm at home", "aɪm ət hoʊm"), ("家にいます", "いえにいます", "ie ni imasu"), ("집에 있어요", "jibe isseoyo"), ("estoy en casa", "esˈtoj en ˈkasa"), ("ich bin zu Hause", "ɪç bɪn tsuː ˈhaʊzə"), ("我喺屋企", "ngo5 hai2 uk1 kei2"), ("je suis à la maison", "ʒə sɥi a la mɛzɔ̃"), ("я дома", "ja ˈdomə")),
        K(("在楼上", "zài lóu shàng"), ("upstairs", "ˌʌpˈstɛəz"), ("二階に", "にかいに", "nikai ni"), ("위층에", "wic heung'e"), ("arriba", "aˈriβa"), ("oben", "ˈoːbn̩"), ("楼上", "lau4 soeng6"), ("à l'étage", "a leˈtaʒ"), ("наверху", "nəvʲɪrˈxu")),
    ],
    "s": [
        S(["客厅", "里", "有", "一张", "沙发", "。"], "There is a sofa in the living room.", ["居間", "に", "ソファ", "が", "あります"], "거실에 소파가 있어요", "Hay un sofá en el salón", "Im Wohnzimmer steht ein Sofa", ["客厅", "有", "张", "梳化", "。"], "Il y a un canapé dans le salon", "В гостиной есть диван"),
        S(["请", "把", "灯", "打开", "。"], "Please turn on the light.", ["電気", "を", "つけて", "ください"], "불을 켜 주세요", "Enciende la luz, por favor", "Mach bitte das Licht an", ["唔该", "开", "灯", "。"], "Allume la lumière, s'il te plaît", "Включи свет, пожалуйста"),
    ],
}

EXT[14] = {  # 学校与工作
    "w": [
        K(("教室", "jiào shì"), ("classroom", "ˈklɑːsruːm"), ("教室", "きょうしつ", "kyōshitsu"), ("교실", "gyosil"), ("aula", "ˈawla"), ("Klassenraum", "ˈklasn̩ʁaʊm"), ("课室", "fo3 sat1"), ("salle de classe", "sal də klas"), ("класс", "klas")),
        K(("作业", "zuò yè"), ("homework", "ˈhoʊmwɜːk"), ("宿題", "しゅくだい", "shukudai"), ("숙제", "sukje"), ("deberes", "deˈβeɾes"), ("Hausaufgaben", "ˈhaʊsʔaʊfɡaːbn̩"), ("功课", "gung1 fo3"), ("devoirs", "dəvwaʁ"), ("домашнее задание", "dɐˈmaʂnʲɪjə zɐˈdanʲɪjə")),
        K(("会议", "huì yì"), ("meeting", "ˈmiːtɪŋ"), ("会議", "かいぎ", "kaigi"), ("회의", "hoeui"), ("reunión", "reˈunjon"), ("Besprechung", "bəˈʃpʁɛçʊŋ"), ("会议", "wui6 ji5"), ("réunion", "ʁeynjɔ̃"), ("совещание", "sɐvʲɪˈɕːanʲɪjə")),
        K(("同事", "tóng shì"), ("colleague", "ˈkɒliːɡ"), ("同僚", "どうりょう", "dōryō"), ("동료", "dongnyo"), ("colega", "koˈleɣa"), ("Kollege", "kɔˈleːɡə"), ("同事", "tung4 si6"), ("collègue", "kɔlɛɡ"), ("коллега", "kɐˈlʲeɡə")),
    ],
    "p": [
        K(("开会", "kāi huì"), ("have a meeting", "hæv ə ˈmiːtɪŋ"), ("会議をする", "かいぎをする", "kaigi o suru"), ("회의하다", "hoeuidada"), ("tener una reunión", "teˈneɾ una reˈunjon"), ("eine Besprechung haben", "ˈaɪnə bəˈʃpʁɛçʊŋ ˈhaːbn̩"), ("开会", "hoi1 wui2"), ("avoir une réunion", "avwaʁ yn ʁeynjɔ̃"), ("проводить совещание", "prəvɐˈdʲitʲ sɐvʲɪˈɕːanʲɪjə")),
        K(("做作业", "zuò zuò yè"), ("do homework", "duː ˈhoʊmwɜːk"), ("宿題をする", "しゅくだいをする", "shukudai o suru"), ("숙제하다", "sukjehada"), ("hacer los deberes", "aˈθeɾ los deˈβeɾes"), ("Hausaufgaben machen", "ˈhaʊsʔaʊfɡaːbn̩ ˈmaxn̩"), ("做功课", "zou6 gung1 fo3"), ("faire ses devoirs", "fɛʁ se dəvwaʁ"), ("делать уроки", "ˈdʲelətʲ ʊˈrokʲɪ")),
    ],
    "s": [
        S(["我", "下午", "有", "一个", "会议", "。"], "I have a meeting this afternoon.", ["午後", "に", "会議", "が", "あります"], "오후에 회의가 있어요", "Tengo una reunión esta tarde", "Ich habe heute Nachmittag eine Besprechung", ["我", "下午", "有", "一个", "会议", "。"], "J'ai une réunion cet après-midi", "После обеда у меня совещание"),
        S(["他", "是", "我", "同事", "。"], "He is my colleague.", ["彼", "は", "私", "の", "同僚", "です"], "그는 제 동료예요", "Él es mi colega", "Er ist mein Kollege", ["佢", "系", "我", "同事", "。"], "C'est mon collègue", "Он мой коллега"),
    ],
}

EXT[15] = {  # 交通与出行
    "w": [
        K(("地铁", "dì tiě"), ("subway", "ˈsʌbweɪ"), ("地下鉄", "ちかてつ", "chikatetsu"), ("지하철", "jihacheol"), ("metro", "ˈmetɾo"), ("U-Bahn", "ˈuːbaːn"), ("地铁", "dei6 tit3"), ("métro", "metʁo"), ("метро", "mʲɪˈtro")),
        K(("出租车", "chū zū chē"), ("taxi", "ˈtæksi"), ("タクシー", "タクシー", "takushī"), ("택시", "taeksi"), ("taxi", "ˈtaksi"), ("Taxi", "ˈtaksi"), ("的士", "dik1 si2"), ("taxi", "taksi"), ("такси", "tɐkˈsʲi")),
        K(("机场", "jī chǎng"), ("airport", "ˈɛəpɔːt"), ("空港", "くうこう", "kūkō"), ("공항", "gonghang"), ("aeropuerto", "aeɾoˈpweɾto"), ("Flughafen", "ˈfluːkhaːfn̩"), ("机场", "gei1 coeng4"), ("aéroport", "aeʁɔpɔʁ"), ("аэропорт", "ɐɛrɐˈport")),
        K(("近", "jìn"), ("near", "nɪə"), ("近い", "ちかい", "chikai"), ("가까운", "gakkaun"), ("cerca", "ˈθeɾka"), ("nah", "naː"), ("近", "kan5"), ("proche", "pʁɔʃ"), ("близко", "ˈblʲiskə")),
    ],
    "p": [
        K(("坐地铁", "zuò dì tiě"), ("take the subway", "teɪk ðə ˈsʌbweɪ"), ("地下鉄に乗る", "ちかてつにのる", "chikatetsu ni noru"), ("지하철을 타다", "jihacheoreul tada"), ("tomar el metro", "toˈmaɾ el ˈmetɾo"), ("U-Bahn fahren", "ˈuːbaːn ˈfaːʁən"), ("搭地铁", "daap3 dei6 tit3"), ("prendre le métro", "pʁɑ̃dʁ lə metʁo"), ("ехать на метро", "ˈjexətʲ nə mʲɪˈtro")),
        K(("去机场", "qù jī chǎng"), ("go to the airport", "ɡoʊ tuː ði ˈɛəpɔːt"), ("空港へ行く", "くうこうへいく", "kūkō e iku"), ("공항에 가다", "gonghange gada"), ("ir al aeropuerto", "iɾ al aeɾoˈpweɾto"), ("zum Flughafen fahren", "tsuːm ˈfluːkhaːfn̩ ˈfaːʁən"), ("去机场", "heoi3 gei1 coeng4"), ("aller à l'aéroport", "ale a laeʁɔpɔʁ"), ("ехать в аэропорт", "ˈjexətʲ v ɐɛrɐˈport")),
    ],
    "s": [
        S(["坐", "地铁", "去", "机场", "要", "多久", "？"], "How long does it take to get to the airport by subway?", ["地下鉄", "で", "空港", "まで", "どのくらい", "かかります", "か"], "지하철로 공항까지 얼마나 걸려요?", "¿Cuánto se tarda al aeropuerto en metro?", "Wie lange dauert es mit der U-Bahn zum Flughafen?", ["搭", "地铁", "去", "机场", "要", "几耐", "？"], "Combien de temps en métro jusqu'à l'aéroport ?", "Сколько ехать на метро до аэропорта?"),
        S(["我", "家", "离", "车站", "很", "近", "。"], "My home is close to the station.", ["家", "は", "駅", "から", "近い", "です"], "우리 집은 역에서 가까워요", "Mi casa está cerca de la estación", "Mein Haus ist nah am Bahnhof", ["我", "屋企", "离", "车站", "好", "近", "。"], "Ma maison est près de la gare", "Мой дом близко к станции"),
    ],
}

EXT[16] = {  # 天气与季节
    "w": [
        K(("晴", "qíng"), ("sunny", "ˈsʌni"), ("晴れ", "はれ", "hare"), ("맑은", "malgeun"), ("soleado", "soleˈaðo"), ("sonnig", "ˈzɔnɪç"), ("晴", "cing4"), ("ensoleillé", "ɑ̃sɔleje"), ("ясно", "ˈjasnə")),
        K(("阴", "yīn"), ("cloudy", "ˈklaʊdi"), ("曇り", "くもり", "kumori"), ("흐린", "heurin"), ("nublado", "nuˈβlaðo"), ("bewölkt", "bəˈvœlkt"), ("阴", "jam1"), ("nuageux", "nɥaʒø"), ("пасмурно", "ˈpasmʊrnə")),
        K(("云", "yún"), ("cloud", "klaʊd"), ("雲", "くも", "kumo"), ("구름", "gureum"), ("nube", "ˈnuβe"), ("Wolke", "ˈvɔlkə"), ("云", "wan4"), ("nuage", "nɥaʒ"), ("облако", "ˈobləkə")),
        K(("温度", "wēn dù"), ("temperature", "ˈtɛmprətʃə"), ("気温", "きおん", "kion"), ("기온", "gion"), ("temperatura", "tempeɾaˈtuɾa"), ("Temperatur", "tɛmpəʁaˈtuːɐ"), ("温度", "wan1 dou6"), ("température", "tɑ̃peʁatyʁ"), ("температура", "tʲɪmpʲɪrɐˈturə")),
    ],
    "p": [
        K(("今天天气很好", "jīn tiān tiān qì hěn hǎo"), ("the weather is nice today", "ðə ˈwɛðər ɪz naɪs təˈdeɪ"), ("今日はいい天気です", "きょうはいいてんきです", "kyō wa ii tenki desu"), ("오늘 날씨가 좋아요", "oneul nalssiga joayo"), ("hoy hace buen tiempo", "oi ˈaθe ˈbwen ˈtjempo"), ("heute ist das Wetter schön", "ˈhɔʏtə ɪst das ˈvɛtɐ ʃøːn"), ("今日天气好好", "gam1 jat6 tin1 hei3 hou2 hou2"), ("il fait beau aujourd'hui", "il fɛ bo oʒuʁdɥi"), ("сегодня хорошая погода", "sʲɪˈvodnʲə xɐˈroʂəjə pɐˈɡodə")),
        K(("下雨了", "xià yǔ le"), ("it's raining", "ɪts ˈreɪnɪŋ"), ("雨が降っています", "あめがふっています", "ame ga futte imasu"), ("비가 와요", "biga wayo"), ("está lloviendo", "esˈta ʎoˈβjendo"), ("es regnet", "ɛs ˈʁeːɡnət"), ("落雨喇", "lok6 jyu5 laa3"), ("il pleut", "il plø"), ("идёт дождь", "ɪˈdʲɵt doʂtʲ")),
    ],
    "s": [
        S(["明天", "会", "下雨", "吗", "？"], "Will it rain tomorrow?", ["明日", "は", "雨", "が", "降ります", "か"], "내일 비가 올까요?", "¿Lloverá mañana?", "Wird es morgen regnen?", ["听日", "会", "唔", "会", "落雨", "？"], "Est-ce qu'il va pleuvoir demain ?", "Завтра будет дождь?"),
        S(["冬天", "很", "冷", "，", "要", "多", "穿", "衣服", "。"], "Winter is cold, wear more clothes.", ["冬", "は", "寒い", "ので", "、", "厚着", "を", "して", "ください"], "겨울은 추워서 옷을 많이 입어야 해요", "En invierno hace frío, ponte más ropa", "Im Winter ist es kalt, zieh dich wärmer an", ["冬天", "好", "冻", "，", "要", "着", "多啲", "衫", "。"], "L'hiver il fait froid, couvre-toi bien", "Зимой холодно, одевайся теплее"),
    ],
}

EXT[17] = {  # 情感与性格
    "w": [
        K(("担心", "dān xīn"), ("to worry", "tuː ˈwʌri"), ("心配する", "しんぱいする", "shinpai suru"), ("걱정하다", "geokjeonghada"), ("preocuparse", "pɾekuˈpaɾse"), ("sich sorgen", "zɪç ˈzɔʁɡn̩"), ("担心", "daam1 sam1"), ("s'inquiéter", "sɛ̃kjete"), ("волноваться", "vəlnɐˈvatsə")),
        K(("惊讶", "jīng yà"), ("surprised", "səˈpraɪzd"), ("驚く", "おどろく", "odoroku"), ("놀라다", "nollada"), ("sorprendido", "soɾpɾenˈdiðo"), ("überrascht", "yːbɐˈʁaʃt"), ("惊讶", "ging1 ngaa6"), ("surpris", "syʁpʁi"), ("удивлённый", "ʊdʲɪvˈlʲɵnːɨj")),
        K(("希望", "xī wàng"), ("to hope", "tuː hoʊp"), ("望む", "のぞむ", "nozomu"), ("바라다", "barada"), ("esperar", "espeˈɾaɾ"), ("hoffen", "ˈhɔfn̩"), ("希望", "hei1 mong6"), ("espérer", "ɛspeʁe"), ("надеяться", "nɐˈdʲejɪtsə")),
        K(("寂寞", "jì mò"), ("lonely", "ˈloʊnli"), ("さびしい", "さびしい", "sabishii"), ("외로운", "oeroun"), ("solo", "ˈsolo"), ("einsam", "ˈaɪnzaːm"), ("寂寞", "zik6 mok6"), ("seul", "sœl"), ("одинокий", "ɐdʲɪˈnokʲɪj")),
    ],
    "p": [
        K(("我没事", "wǒ méi shì"), ("I'm okay", "aɪm oʊˈkeɪ"), ("大丈夫です", "だいじょうぶです", "daijōbu desu"), ("괜찮아요", "gwaenchanayo"), ("estoy bien", "esˈtoj ˈbjen"), ("mir geht's gut", "miːɐ ɡeːts ɡuːt"), ("我冇事", "ngo5 mou5 si6"), ("je vais bien", "ʒə vɛ bjɛ̃"), ("я в порядке", "ja f pɐˈrʲatkʲe")),
        K(("别担心", "bié dān xīn"), ("don't worry", "doʊnt ˈwʌri"), ("心配しないで", "しんぱいしないで", "shinpai shinaide"), ("걱정하지 마세요", "geokjeonghaji maseyo"), ("no te preocupes", "no te pɾeˈokupes"), ("mach dir keine Sorgen", "max diːɐ ˈkaɪnə ˈzɔʁɡn̩"), ("唔使担心", "m4 sai2 daam1 sam1"), ("ne t'inquiète pas", "nə tɛ̃kjɛt pa"), ("не волнуйся", "nʲɪ vɐlˈnujsʲə")),
    ],
    "s": [
        S(["我", "有点", "担心", "明天", "的", "考试", "。"], "I'm a bit worried about tomorrow's exam.", ["明日", "の", "試験", "が", "少し", "心配", "です"], "내일 시험이 좀 걱정돼요", "Estoy un poco preocupado por el examen de mañana", "Ich bin etwas besorgt über die Prüfung morgen", ["我", "有啲", "担心", "听日", "嘅", "考试", "。"], "Je suis un peu inquiet pour l'examen de demain", "Я немного волнуюсь из-за завтрашнего экзамена"),
        S(["见到", "你", "我", "很", "高兴", "。"], "I'm glad to see you.", ["会えて", "うれしい", "です"], "만나서 기뻐요", "Me alegro de verte", "Ich freue mich, dich zu sehen", ["见到", "你", "我", "好", "开心", "。"], "Je suis content de te voir", "Я рад тебя видеть"),
    ],
}

EXT[18] = {  # 常用动词
    "w": [
        K(("做饭", "zuò fàn"), ("to cook", "tuː kʊk"), ("料理する", "りょうりする", "ryōri suru"), ("요리하다", "yorihada"), ("cocinar", "koθiˈnaɾ"), ("kochen", "ˈkɔxn̩"), ("煮饭", "zyu2 faan6"), ("cuisiner", "kɥizine"), ("готовить", "ɡɐˈtovʲɪtʲ")),
        K(("洗", "xǐ"), ("to wash", "tuː wɒʃ"), ("洗う", "あらう", "arau"), ("씻다", "ssitda"), ("lavar", "laˈβaɾ"), ("waschen", "ˈvaʃn̩"), ("洗", "sai2"), ("laver", "lave"), ("мыть", "mɨtʲ")),
        K(("等", "děng"), ("to wait", "tuː weɪt"), ("待つ", "まつ", "matsu"), ("기다리다", "gidarida"), ("esperar", "espeˈɾaɾ"), ("warten", "ˈvaʁtn̩"), ("等", "dang2"), ("attendre", "atɑ̃dʁ"), ("ждать", "ʐdatʲ")),
        K(("帮", "bāng"), ("to help", "tuː hɛlp"), ("手伝う", "てつだう", "tetsudau"), ("돕다", "dopda"), ("ayudar", "aʝuˈðaɾ"), ("helfen", "ˈhɛlfn̩"), ("帮", "bong1"), ("aider", "ede"), ("помогать", "pəmɐˈɡatʲ")),
    ],
    "p": [
        K(("等我一下", "děng wǒ yí xià"), ("wait for me", "weɪt fɔː miː"), ("ちょっと待って", "ちょっとまって", "chotto matte"), ("잠깐만 기다려요", "jamkkanman gidaryeoyo"), ("espérame", "esˈpeɾame"), ("warte kurz", "ˈvaʁtə kʊʁts"), ("等我一阵", "dang2 ngo5 jat1 zan6"), ("attends-moi", "atɑ̃ mwa"), ("подожди меня", "pədɐˈʐdʲi mʲɪˈnʲa")),
        K(("帮我一下", "bāng wǒ yí xià"), ("help me", "hɛlp miː"), ("手伝って", "てつだって", "tetsudatte"), ("도와줘", "dowajwo"), ("ayúdame", "aˈʝuðame"), ("hilf mir", "hɪlf miːɐ"), ("帮我手", "bong1 ngo5 sau2"), ("aide-moi", "ɛd mwa"), ("помоги мне", "pəmɐˈɡʲi mnʲe")),
    ],
    "s": [
        S(["我", "在", "做饭", "，", "等", "我", "一下", "。"], "I'm cooking, wait a moment.", ["料理中", "です", "、", "ちょっと", "待って", "ください"], "요리하고 있어요, 잠깐만요", "Estoy cocinando, espera un momento", "Ich koche, warte kurz", ["我", "煮紧", "饭", "，", "等", "我", "一阵", "。"], "Je cuisine, attends un instant", "Я готовлю, подожди немного"),
        S(["你", "能", "帮", "我", "洗碗", "吗", "？"], "Can you help me wash the dishes?", ["皿洗い", "を", "手伝って", "くれます", "か"], "설거지 좀 도와줄 수 있어요?", "¿Puedes ayudarme a lavar los platos?", "Kannst du mir beim Abwasch helfen?", ["你", "可唔可以", "帮", "我", "洗碗", "？"], "Peux-tu m'aider à faire la vaisselle ?", "Можешь помочь мне помыть посуду?"),
    ],
}

EXT[19] = {  # 形容词
    "w": [
        K(("长", "cháng"), ("long", "lɒŋ"), ("長い", "ながい", "nagai"), ("긴", "gin"), ("largo", "ˈlaɾɣo"), ("lang", "laŋ"), ("长", "coeng4"), ("long", "lɔ̃"), ("длинный", "ˈdlʲinːɨj")),
        K(("短", "duǎn"), ("short", "ʃɔːt"), ("短い", "みじかい", "mijikai"), ("짧은", "jjalbeun"), ("corto", "ˈkoɾto"), ("kurz", "kʊʁts"), ("短", "dyun2"), ("court", "kuʁ"), ("короткий", "kɐˈrotkʲɪj")),
        K(("忙", "máng"), ("busy", "ˈbɪzi"), ("忙しい", "いそがしい", "isogashii"), ("바쁜", "bappeun"), ("ocupado", "okuˈpaðo"), ("beschäftigt", "bəˈʃɛftɪçt"), ("忙", "mong4"), ("occupé", "ɔkype"), ("занятой", "zənʲɪˈtoj")),
        K(("干净", "gān jìng"), ("clean", "kliːn"), ("きれい", "きれい", "kirei"), ("깨끗한", "kkaekkeuthan"), ("limpio", "ˈlimpjo"), ("sauber", "ˈzaʊbɐ"), ("干净", "gon1 zeng6"), ("propre", "pʁɔpʁ"), ("чистый", "ˈtɕistɨj")),
    ],
    "p": [
        K(("太慢了", "tài màn le"), ("too slow", "tuː sloʊ"), ("遅すぎます", "おそすぎます", "ososugimasu"), ("너무 느려요", "neomu neuryeoyo"), ("demasiado lento", "ðemaˈsjaðo ˈlento"), ("zu langsam", "tsuː ˈlaŋzaːm"), ("太慢喇", "taai3 maan6 laa3"), ("trop lent", "tʁo lɑ̃"), ("слишком медленно", "ˈslʲiʂkəm ˈmʲedlʲɪnːə")),
        K(("很干净", "hěn gān jìng"), ("very clean", "ˈvɛri kliːn"), ("とてもきれい", "とてもきれい", "totemo kirei"), ("아주 깨끗해요", "aju kkaekkeuthaeyo"), ("muy limpio", "muj ˈlimpjo"), ("sehr sauber", "zeːɐ ˈzaʊbɐ"), ("好干净", "hou2 gon1 zeng6"), ("très propre", "tʁɛ pʁɔpʁ"), ("очень чисто", "ˈotɕɪnʲ ˈtɕistə")),
    ],
    "s": [
        S(["这", "条", "路", "很", "长", "。"], "This road is long.", ["この", "道", "は", "長い", "です"], "이 길은 길어요", "Este camino es largo", "Diese Straße ist lang", ["呢", "条", "路", "好", "长", "。"], "Cette route est longue", "Эта дорога длинная"),
        S(["我", "今天", "很", "忙", "。"], "I'm very busy today.", ["今日", "は", "とても", "忙しい", "です"], "오늘 아주 바빠요", "Hoy estoy muy ocupado", "Ich bin heute sehr beschäftigt", ["我", "今日", "好", "忙", "。"], "Je suis très occupé aujourd'hui", "Сегодня я очень занят"),
    ],
}

EXT[20] = {  # 句型与对话
    "w": [
        K(("慢一点", "màn yì diǎn"), ("slower", "ˈsloʊə"), ("ゆっくり", "ゆっくり", "yukkuri"), ("천천히", "cheoncheonhi"), ("más despacio", "mas desˈpaθjo"), ("langsamer", "ˈlaŋzaːmɐ"), ("慢啲", "maan6 di1"), ("plus lentement", "ply lɑ̃tmɑ̃"), ("помедленнее", "pəmʲɪdlʲɪnʲɪjə")),
        K(("我同意", "wǒ tóng yì"), ("I agree", "aɪ əˈɡriː"), ("賛成です", "さんせいです", "sansei desu"), ("동의해요", "donguihaeyo"), ("estoy de acuerdo", "esˈtoj de aˈkweɾðo"), ("ich stimme zu", "ɪç ˈʃtɪmə tsuː"), ("我同意", "ngo5 tung4 ji3"), ("je suis d'accord", "ʒə sɥi dakɔʁ"), ("я согласен", "ja sɐˈɡlasʲɪn")),
        K(("没问题", "méi wèn tí"), ("no problem", "noʊ ˈprɒbləm"), ("問題ない", "もんだいない", "mondai nai"), ("문제 없어요", "munje eopseoyo"), ("no hay problema", "no ai pɾoˈblema"), ("kein Problem", "kaɪn pʁoˈbleːm"), ("冇问题", "mou5 man6 tai4"), ("pas de problème", "pa də pʁɔblɛm"), ("нет проблем", "nʲet prɐˈblʲem")),
        K(("加油", "jiā yóu"), ("go for it", "ɡoʊ fɔː ɪt"), ("頑張って", "がんばって", "ganbatte"), ("힘내세요", "himnaeseyo"), ("ánimo", "ˈanimo"), ("viel Erfolg", "fiːl ɛɐˈfɔlk"), ("加油", "gaa1 jau2"), ("courage", "kuʁaʒ"), ("удачи", "ʊˈdatɕɪ")),
    ],
    "p": [
        K(("我明白了", "wǒ míng bai le"), ("I see", "aɪ siː"), ("わかりました", "わかりました", "wakarimashita"), ("알겠습니다", "algetseumnida"), ("ya entiendo", "ˈʝa enˈtjendo"), ("ich verstehe", "ɪç fɛɐˈʃteːə"), ("我明白喇", "ngo5 ming4 baak6 laa3"), ("je comprends", "ʒə kɔ̃pʁɑ̃"), ("я понял", "ja ˈponʲɪl")),
        K(("什么意思？", "shén me yì si"), ("what does it mean?", "wʌt dʌz ɪt miːn"), ("どういう意味ですか", "どういういみですか", "dō iu imi desu ka"), ("무슨 뜻이에요?", "museun tteusieyo"), ("¿qué significa?", "ke siɣniˈfika"), ("was bedeutet das?", "vas bəˈdɔʏtət das"), ("咩意思？", "me1 ji3 si1"), ("ça veut dire quoi ?", "sa vø diʁ kwa"), ("что это значит?", "ʂto ˈɛtə ˈznatɕɪt")),
    ],
    "s": [
        S(["请", "慢", "一点", "，", "我", "听", "得", "不太", "懂", "。"], "Please slow down, I don't quite understand.", ["ゆっくり", "話して", "ください", "、", "あまり", "分かりません"], "천천히 말해 주세요, 잘 못 알아듣겠어요", "Más despacio, no entiendo bien", "Bitte langsamer, ich verstehe nicht ganz", ["请", "讲", "慢啲", "，", "我", "听", "得", "唔", "太", "明", "。"], "Plus lentement, je ne comprends pas très bien", "Помедленнее, я не совсем понимаю"),
        S(["没", "关系", "，", "我们", "再", "来", "一次", "。"], "It's okay, let's try again.", ["大丈夫", "です", "、", "もう一度", "やりましょう"], "괜찮아요, 다시 해 봐요", "No pasa nada, vamos otra vez", "Kein Problem, wir versuchen es noch einmal", ["唔", "紧要", "，", "我哋", "再", "嚟", "一次", "。"], "Ce n'est rien, on recommence", "Ничего, попробуем ещё раз"),
    ],
}

# ===MORE===



# 单元 21-30 只有英语课程会走到，单独一张表（见文件末尾追加）
EXT_EN = {}


def EW(word, ipa, zh):
    """英语专属词条（单元 21-30 只有英语课程会走到）：显示英文、注音、中文释义。"""
    return {"zh": zh, "en": word + "|" + ipa}


def SE(en, zh):
    """英语专属句子：英文原文 + 中文译文；词块按空格切。"""
    return {"en": en, "d": {"zh": zh, "en": en}}


EXT_EN[21] = {  # 旅行与住宿
    "w": [
        EW("visa", "ˈviːzə", "签证"),
        EW("gate", "ɡeɪt", "登机口"),
        EW("aisle seat", "aɪl siːt", "靠过道的座位"),
        EW("layover", "ˈleɪoʊvə", "中转停留"),
    ],
    "p": [EW("check in", "tʃek ɪn", "办入住 / 值机"),
          EW("book a room", "bʊk ə ruːm", "订一间房")],
    "s": [SE("I'd like to check in.", "我想办入住。"),
          SE("My flight is delayed by two hours.", "我的航班延误了两个小时。")],
}

EXT_EN[22] = {  # 餐厅与点餐
    "w": [
        EW("waiter", "ˈweɪtə", "服务员"),
        EW("fork", "fɔːk", "叉子"),
        EW("napkin", "ˈnæpkɪn", "餐巾"),
        EW("refill", "ˈriːfɪl", "续杯"),
    ],
    "p": [EW("for here", "fɔː hɪə", "在这儿吃"),
          EW("to go", "tə ɡoʊ", "带走")],
    "s": [SE("Could I see the menu, please?", "可以给我看一下菜单吗？"),
          SE("The bill, please.", "请结账。")],
}

EXT_EN[23] = {  # 城市与方向
    "w": [
        EW("avenue", "ˈævənjuː", "大道"),
        EW("traffic light", "ˈtræfɪk laɪt", "红绿灯"),
        EW("crosswalk", "ˈkrɒswɔːk", "人行横道"),
        EW("square", "skwɛə", "广场"),
    ],
    "p": [EW("turn left", "tɜːn left", "左转"),
          EW("go straight", "ɡoʊ streɪt", "直走")],
    "s": [SE("Turn left at the traffic light.", "在红绿灯处左转。"),
          SE("How do I get downtown?", "去市中心怎么走？")],
}

EXT_EN[24] = {  # 职场与面试
    "w": [
        EW("apply", "əˈplaɪ", "申请"),
        EW("manager", "ˈmænɪdʒə", "经理"),
        EW("meeting", "ˈmiːtɪŋ", "会议"),
        EW("report", "rɪˈpɔːt", "报告"),
    ],
    "p": [EW("apply for a job", "əˈplaɪ fər ə dʒɒb", "求职"),
          EW("on time", "ɒn taɪm", "准时")],
    "s": [SE("I have a meeting at ten.", "我十点有个会。"),
          SE("She got a promotion last month.", "她上个月升职了。")],
}

EXT_EN[25] = {  # 科技与网络
    "w": [
        EW("update", "ˌʌpˈdeɪt", "更新"),
        EW("backup", "ˈbækʌp", "备份"),
        EW("link", "lɪŋk", "链接"),
        EW("login", "ˈlɒɡɪn", "登录"),
    ],
    "p": [EW("log in", "lɒɡ ɪn", "登录"),
          EW("sign up", "saɪn ʌp", "注册")],
    "s": [SE("I forgot my password.", "我忘了密码。"),
          SE("Please back up your files.", "请备份你的文件。")],
}

EXT_EN[26] = {  # 医疗与急救
    "w": [
        EW("pain", "peɪn", "疼痛"),
        EW("pill", "pɪl", "药片"),
        EW("appointment", "əˈpɔɪntmənt", "预约"),
        EW("insurance", "ɪnˈʃʊərəns", "保险"),
    ],
    "p": [EW("make an appointment", "meɪk ən əˈpɔɪntmənt", "预约"),
          EW("feel dizzy", "fiːl ˈdɪzi", "头晕")],
    "s": [SE("I'd like to make an appointment.", "我想预约。"),
          SE("I have a fever and a headache.", "我发烧，还头疼。")],
}

EXT_EN[27] = {  # 观点与讨论
    "w": [
        EW("point", "pɔɪnt", "要点"),
        EW("example", "ɪɡˈzɑːmpl", "例子"),
        EW("in my view", "ɪn maɪ vjuː", "在我看来"),
        EW("on the contrary", "ɒn ðə ˈkɒntrəri", "恰恰相反"),
    ],
    "p": [EW("I think that", "aɪ θɪŋk ðæt", "我认为"),
          EW("for example", "fər ɪɡˈzɑːmpl", "例如")],
    "s": [SE("In my opinion, this is the best choice.", "在我看来，这是最好的选择。"),
          SE("However, there are some drawbacks.", "不过，也有一些缺点。")],
}

EXT_EN[28] = {  # 金钱与合约
    "w": [
        EW("cash", "kæʃ", "现金"),
        EW("receipt", "rɪˈsiːt", "收据"),
        EW("tax", "tæks", "税"),
        EW("loan", "loʊn", "贷款"),
    ],
    "p": [EW("pay by card", "peɪ baɪ kɑːd", "刷卡"),
          EW("in cash", "ɪn kæʃ", "用现金")],
    "s": [SE("Can I pay by card?", "可以刷卡吗？"),
          SE("Please keep the receipt.", "请保留收据。")],
}

EXT_EN[29] = {  # 文化与娱乐
    "w": [
        EW("gallery", "ˈɡæləri", "画廊"),
        EW("plot", "plɒt", "情节"),
        EW("review", "rɪˈvjuː", "评论"),
        EW("stage", "steɪdʒ", "舞台"),
    ],
    "p": [EW("take a photo", "teɪk ə ˈfoʊtoʊ", "拍照"),
          EW("worth seeing", "wɜːθ ˈsiːɪŋ", "值得一看")],
    "s": [SE("The exhibition is worth seeing.", "这个展览值得一看。"),
          SE("I read a great novel last week.", "我上周读了一本很棒的小说。")],
}

EXT_EN[30] = {  # 长句与习语
    "w": [
        EW("a piece of cake", "ə piːs əv keɪk", "小菜一碟"),
        EW("hit the road", "hɪt ðə roʊd", "上路、出发"),
        EW("call it a day", "kɔːl ɪt ə deɪ", "今天到此为止"),
        EW("break a leg", "breɪk ə leɡ", "祝你好运"),
    ],
    "p": [EW("as far as I know", "əz fɑːr əz aɪ noʊ", "据我所知"),
          EW("better late than never", "ˈbetə leɪt ðən ˈnevə", "迟做总比不做好")],
    "s": [SE("Don't worry, it's a piece of cake.", "别担心，这不过是小菜一碟。"),
          SE("Let's call it a day.", "今天就到这儿吧。")],
}


