# -*- coding: utf-8 -*-
"""活动语言的进阶内容：词组、句子、语法台阶，以及土家语 1983 年拉丁字母方案。

素材来源（都尽量选能查到出处的写法，不凭印象造）：
  · 土家语：1983 年由彭秀模、叶德书等人创制的土家文（拉丁字母拼音方案，
    至今仍是教材与辞书采用的规范写法）；声调表与第二课词汇取自《土家语课本》第一册，
    声母例字取自维基词典《附录:土家语拼音方案》，音系参考龙山县志/《土家语语法》；
    声调字母 x=55(高平) r=21(低降) v=53(高降) f=35(中升)，标在韵母后面。
  · 壮语：标准壮文（1957 年拉丁方案），日常句用常见说法。
  · 苗语（黔东）：沿用《贵州民族语言学习简本》苗语中部方言词表，
    用已核对过的词（wil 我、mongx 你、nongx gad 吃饭、hek eb 喝水 等）组句。
  · 侗语：1958 年拉丁侗文，用 nyac/yaoc/maoh、jil kgoux、lao 等常用词组句。
  · 阿伊努语：沿用片假名＋罗马字，不硬造句子。

所有条目都只给"文字 + 拉丁转写 + 中文/英文释义"，没有语音（微软没有音色）。
"""


def W(f, zh, en, p=None, sp=None):
    """词/词组：f 是写法，p 是注音（拼音文字可省略），sp 是朗读文本（无音色时仅占位）。"""
    return {"f": f, "p": p if p is not None else f, "sp": sp if sp is not None else f,
            "d": {"zh": zh, "en": en}}


# ============= 土家语（1983 年彭秀模、叶德书等人创制的土家语拼音方案） =============
# 声母 21 个、韵母按课本顺序；声调字母 x r v f 跟在韵母后
TJI_SYMBOLS = {
    "u1": [W(x, "土家语声母 " + x, "Tujia initial " + x) for x in
           ["b", "p", "m", "d", "t", "l", "g", "k", "ng", "h", "hx",
            "j", "q", "n", "x", "z", "c", "s", "r", "y", "w"]],
    "u2": [W(x, "土家语韵母 " + x, "Tujia final " + x) for x in
           ["a", "o", "e", "i", "u", "ai", "ei", "ui", "ao", "ou",
            "iu", "ie", "ia", "io", "an", "en", "in", "uai", "uan", "un", "ong", "ua"]],
}


def _tji(f, zh, en):
    return W(f, zh, en)


# 声调表（课本第一课）：x 高平 55、r 低降 21、v 高降 53、f 中升 35
_TJI_TONES = [
    _tji("dax", "滴（高平调 55）", "drip (high level, 55)"),
    _tji("dar", "下（低降调 21）", "down (low falling, 21)"),
    _tji("dav", "只（高降调 53）", "a head of livestock (high falling, 53)"),
    _tji("daf", "穿（中升调 35）", "wear (rising, 35)"),
    _tji("rax", "飞（高平调 55）", "fly (high level, 55)"),
    _tji("rar", "鸡（低降调 21）", "chicken (low falling, 21)"),
    _tji("rav", "扇（高降调 53）", "fan (high falling, 53)"),
    _tji("raf", "溅（中升调 35）", "splash (rising, 35)"),
    _tji("tax", "接（高平调 55）", "receive (high level, 55)"),
    _tji("tar", "浮（低降调 21）", "float (low falling, 21)"),
    _tji("tav", "织（高降调 53）", "weave (high falling, 53)"),
    _tji("taf", "烤（中升调 35）", "roast (rising, 35)"),
]

# 拼音方案声母例字（维基词典《附录:土家语拼音方案》）
_TJI_INITIAL_WORDS = [
    _tji("bav", "看", "look at"),
    _tji("pox", "放", "put / release"),
    _tji("mor", "猫", "cat"),
    _tji("lav", "路", "road"),
    _tji("gar", "乌鸦", "crow"),
    _tji("kax", "过", "pass / cross"),
    _tji("ngaf", "我", "I"),
    _tji("har", "打", "hit"),
    _tji("hxaf", "写", "write"),
    _tji("jier", "喊", "shout"),
    _tji("qief", "踢", "kick"),
    _tji("nix", "找", "look for"),
    _tji("xief", "有", "have"),
    _tji("zav", "拿", "take"),
    _tji("cav", "纺车", "spinning wheel"),
    _tji("sav", "冷", "cold"),
    _tji("yir", "见", "see / meet"),
    _tji("wuf", "牛", "cow / ox"),
]

# 课本第二课词汇 + 数词（la35→lax 等，按 1983 方案标调）
_TJI_KIN = [
    _tji("arbav", "爸爸", "father"),
    _tji("arniev", "妈妈", "mother"),
    _tji("axmax", "婆婆（祖母）", "grandmother"),
    _tji("anxngair", "弟弟", "younger brother"),
    _tji("ov", "蛇", "snake"),
    _tji("ev", "猴子", "monkey"),
    _tji("av", "喂", "feed"),
    _tji("ar", "取", "fetch"),
    _tji("or", "背篓", "back basket"),
    _tji("rar", "鸡", "chicken"),
    _tji("mor", "猫", "cat"),
    _tji("wuf", "牛", "cow / ox"),
]

_TJI_NUM = [
    _tji("lax", "一", "one"), _tji("niex", "二", "two"), _tji("sox", "三", "three"),
    _tji("zex", "四", "four"), _tji("ongx", "五", "five"), _tji("or", "六", "six"),
    _tji("nier", "七", "seven"), _tji("jer", "八", "eight"), _tji("kex", "九", "nine"),
    _tji("xeif", "十", "ten"), _tji("lax pux", "一个", "one (with classifier)"),
]

TJI_UNITS = {
    3: _TJI_TONES,
    4: _TJI_INITIAL_WORDS,
    5: _TJI_KIN,
    6: _TJI_NUM,
    7: [
        _tji("bav", "看", "look"), _tji("zav", "拿", "take"), _tji("har", "打", "hit"),
        _tji("hxaf", "写", "write"), _tji("jier", "喊", "shout"), _tji("qief", "踢", "kick"),
        _tji("nix", "找", "look for"), _tji("xief", "有", "have"), _tji("pox", "放", "put"),
        _tji("kax", "过", "pass"),
    ],
    8: [
        _tji("ngaf", "我", "I"), _tji("nif", "你", "you"), _tji("kof", "他", "he / she"),
        _tji("ov", "背（动词）", "carry on the back"), _tji("ngaf bav", "我看", "I look"),
        _tji("lax pux", "一个", "one"),
    ],
}

# 金句：妈妈背弟弟（课本第二课原句）
TJI_SENTENCE = _tji("arniev anxngair ov", "妈妈背弟弟。", "Mother carries little brother on her back.")


# ======================= 各活动语言的词组 / 句子 / 新单元 =======================
def P(f, zh, en, p=None):
    return W(f, zh, en, p=p)


ACT_PHRASES = {
    "ain": {
        5: [P("アイヌ クル", "阿伊努人", "Ainu person", p="aynu kur")],
        10: [P("タン クル", "这个人", "this person", p="tan kur")],
    },
    "za": {
        5: [P("boh meh", "父母", "parents"), P("baengzyoux ndei", "好朋友", "good friend"),
            P("ranz gou", "我家", "my home")],
        7: [P("bae ranz", "回家", "go home"), P("youq ranz", "在家", "at home")],
        8: [P("hag saw", "读书、学习", "study")],
    },
    "hea": {
        5: [P("bad mais", "父母", "parents"), P("bed ut", "兄弟", "brothers"),
            P("ad dod", "姐妹", "sisters")],
        6: [P("gad vob", "饭菜", "rice and vegetables")],
    },
    "kmc": {
        5: [P("bux neix", "父母", "parents"), P("jaix nongx", "兄弟姐妹", "siblings")],
        8: [P("bail yanc", "回家", "go home")],
    },
    "tji": {
        5: [P("arbav arniev", "爸爸妈妈", "father and mother")],
        6: [P("lax pux", "一个", "one (with classifier)")],
        8: [P("ngaf bav", "我看", "I look")],
    },
}

ACT_SENTENCES = {
    "ain": {
        5: [W("クアニ アイヌ ク ネ", "我是阿伊努人。", "I am Ainu.", p="kuani aynu ku ne")],
    },
    "za": {
        4: [W("Mwngz ndei.", "你好。", "Hello."), W("Gou ndei.", "我很好。", "I am fine."),
            W("Gou mbouj ndei.", "我不好。", "I am not fine."),
            W("Mwngz ndei ma?", "你好吗？", "How are you?")],
        5: [W("Gou bae ranz.", "我回家。", "I go home."),
            W("Gou gyaez boh meh.", "我爱父母。", "I love my parents.")],
        6: [W("Gou gwn haeux.", "我吃饭。", "I eat rice."),
            W("Gou aeu raemx.", "我要水。", "I want water."),
            W("Mwngz aeu gijmaz?", "你要什么？", "What do you want?")],
        7: [W("Gou bae ranz.", "我回家。", "I go home."),
            W("Mwngz bae gizlawz?", "你去哪里？", "Where are you going?"),
            W("Gou gyaez mwngz.", "我爱你。", "I love you."),
            W("De youq ranz.", "他在家。", "He is at home."),
            W("Gou miz caz.", "我有茶。", "I have tea.")],
        8: [W("Gou hag saw.", "我读书。", "I study."),
            W("Gou bae hagdangz.", "我去学校。", "I go to school."),
            W("Lauxsae youq hagdangz.", "老师在学校。", "The teacher is at school."),
            W("Hagseng miz saw.", "学生有书。", "The student has a book.")],
    },
    "hea": {
        4: [W("Wil niangb vut.", "我很好。", "I am fine."),
            W("Mongx niangb vut?", "你好吗？", "How are you?"),
            W("Bod hfut.", "谢谢。", "Thank you.")],
        5: [W("Wil baib mongx dlob benx dud.", "我送你四本书。", "I give you four books."),
            W("Wil niangb zaid.", "我在家。", "I am at home.")],
        6: [W("Wil nongx gad.", "我吃饭。", "I eat a meal."),
            W("Wil hek eb.", "我喝水。", "I drink water.")],
        8: [W("Wil mongl.", "我去。", "I go."), W("Mongx lol.", "你来。", "You come."),
            W("Wil ax mongl.", "我不去。", "I do not go."),
            W("Wil baib mongx.", "我给你。", "I give it to you.")],
    },
    "kmc": {
        4: [W("Nyac lail.", "你好。", "Hello."), W("Yaoc lail.", "我很好。", "I am fine."),
            W("Yaoc gueec maengx.", "我不高兴。", "I am not happy.")],
        5: [W("Yaoc bail yanc.", "我回家。", "I go home.")],
        6: [W("Yaoc jil kgoux.", "我吃饭。", "I eat rice."),
            W("Nyac jil kgoux.", "你吃饭。", "You eat rice."),
            W("Yaoc jil nanx.", "我吃肉。", "I eat meat.")],
        8: [W("Yaoc bail.", "我去。", "I go."), W("Yaoc mal.", "我来。", "I come."),
            W("Yaoc gueec bail.", "我不去。", "I do not go."),
            W("Yaoc maengx.", "我高兴。", "I am happy.")],
    },
    "tji": {
        5: [W("ngaf rar bav.", "我看鸡。", "I look at the chicken.")],
        7: [W("ngaf wuf bav.", "我看牛。", "I look at the cow."),
            W("nif rar bav.", "你看鸡。", "You look at the chicken.")],
        8: [W("arniev anxngair ov.", "妈妈背弟弟。", "Mother carries little brother on her back."),
            W("ngaf bav.", "我看。", "I look.")],
    },
}

# 新增的进阶单元（只有活动语言有；主课走 units_ext.py）
ACT_EXTRA_UNITS = {
    "za": {
        7: {"w": [W("bae", "去", "go"), W("daeuj", "来", "come"), W("miz", "有", "have"),
                   W("gwn", "吃", "eat"), W("aeu", "要、拿", "want / take"),
                   W("gyaez", "爱", "love"), W("gijmaz", "什么", "what"),
                   W("gizlawz", "哪里", "where"), W("de", "他、她", "he / she"),
                   W("youq", "在", "be at")],
             "p": [], "s": []},
        8: {"w": [W("saw", "书", "book"), W("hag", "学", "study"),
                   W("hagdangz", "学校", "school"), W("lauxsae", "老师", "teacher"),
                   W("hagseng", "学生", "student"), W("cih", "字", "character")],
             "p": [], "s": []},
    },
    "hea": {
        8: {"w": [W("wil", "我", "I"), W("mongx", "你", "you"), W("nenx", "他", "he / she"),
                   W("mongl", "去", "go"), W("lol", "来", "come"),
                   W("niangb", "在、有", "be at / have"), W("baib", "给、送", "give"),
                   W("ait", "做", "do"), W("ax", "不", "not"), W("vut", "好", "good")],
             "p": [], "s": []},
    },
    "kmc": {
        8: {"w": [W("yaoc", "我", "I"), W("nyac", "你", "you"), W("maoh", "他", "he / she"),
                   W("bail", "去", "go"), W("mal", "来", "come"), W("jil", "吃", "eat"),
                   W("maengx", "高兴", "happy"), W("lail", "好", "good"),
                   W("gueec", "不", "not"), W("yanc", "家、房子", "home")],
             "p": [], "s": []},
    },
}

# 活动语言课包的新单元数（比原来多 1-2 个进阶单元）与主题
ACT_META = {
    "za": {"units": 8, "stages": 2, "topics": [0, 1, 2, 3, 5, 6, 17, 13]},
    "hea": {"units": 8, "stages": 2, "topics": [0, 1, 2, 3, 5, 6, 9, 17]},
    "kmc": {"units": 8, "stages": 2, "topics": [0, 1, 2, 3, 5, 6, 12, 17]},
    "tji": {"units": 8, "stages": 2, "topics": [0, 1, 0, 1, 3, 2, 17, 19]},
}

# ============================================================
# 第二批进阶单元（9 单元起）：把活动语言从"起步包"扩成主题课
#
# 取材原则不变：
#   · 壮语：标准壮文（1957 拉丁方案），词形参照《壮汉英词典》与壮文入门例词；
#   · 苗语（黔东）：《贵州民族语言学习简本》苗语中部方言篇（2015）逐条原句，
#     连"hlieb/yut/dad/ghangb/hsat/yangx/ax bil"等虚词都取原文例句；
#   · 侗语：1958 年侗文常用词与侗文百科示例句（yaoc/nyac/maoh/nyenc/jangs/
#     nyaoh/wox/liangp 等），只组合原文里出现过的结构；
#   · 土家语：1983 年方案（彭秀模、叶德书等）例词（bav/zav/har/hxaf/jier/
#     qief/nix/xief/pox/kax）按"主语—宾语—动词"排列造句。
# ============================================================

_EXT2 = {
    "za": {
        9: {"w": [W("gyaeuj", "头", "head"), W("da", "眼睛", "eye"),
                  W("rwz", "耳朵", "ear"), W("bak", "嘴", "mouth"),
                  W("heuj", "牙齿", "tooth"), W("fwngz", "手", "hand"),
                  W("din", "脚", "foot"), W("ndang", "身体", "body"),
                  W("sim", "心", "heart"), W("hoz", "脖子、喉咙", "neck / throat")],
            "p": [P("ndang ndei", "身体好", "in good health"),
                  P("fwngz gou", "我的手", "my hand")],
            "s": [W("Ndang gou ndei.", "我身体好。", "I am in good health."),
                  W("Gou miz ob da.", "我有两只眼睛。", "I have two eyes."),
                  W("De rwz ndei.", "他耳朵好。", "He has good ears.")]},
        10: {"w": [W("nding", "红", "red"), W("henj", "黄", "yellow"),
                   W("hau", "白", "white"), W("ndaem", "黑", "black"),
                   W("heu", "绿", "green"), W("lam", "蓝", "blue"),
                   W("hung", "大", "big"), W("iq", "小", "small"),
                   W("sang", "高", "tall / high"), W("daemq", "低", "low")],
             "p": [P("ndei yawj", "好看", "good-looking"),
                   P("mbouj sang", "不高", "not tall")],
             "s": [W("Gou gyaez nding.", "我喜欢红色。", "I like red."),
                   W("Ranz de hung.", "他家很大。", "His house is big."),
                   W("Mwngz mbouj sang.", "你不高。", "You are not tall.")]},
        11: {"w": [W("ngoenz", "天、日", "day"), W("ndwen", "月", "month"),
                   W("bi", "年", "year"), W("ngoenzneix", "今天", "today"),
                   W("ngoenzcog", "明天", "tomorrow"), W("ngoenzlwenz", "昨天", "yesterday"),
                   W("banhaet", "早上", "morning"), W("banringz", "中午", "noon"),
                   W("banhaemh", "晚上", "evening"), W("seiz", "时、时候", "time")],
             "p": [P("haetromh ndei", "早上好", "good morning"),
                   P("banhaemh ndei", "晚上好", "good evening")],
             "s": [W("Gou bae hagdangz banhaet.", "我早上上学。", "I go to school in the morning."),
                   W("Ngoenzcog gou bae ranz.", "明天我回家。", "Tomorrow I go home."),
                   W("Banhaemh gou doeg saw.", "晚上我读书。", "In the evening I read books.")]},
        12: {"w": [W("gaeq", "鸡", "chicken"), W("ma", "狗", "dog"),
                   W("meuz", "猫", "cat"), W("mou", "猪", "pig"),
                   W("vaiz", "水牛", "water buffalo"), W("cwz", "黄牛", "ox"),
                   W("roeg", "鸟", "bird"), W("bya", "鱼", "fish"),
                   W("guk", "老虎", "tiger"), W("lingz", "猴子", "monkey")],
             "p": [P("duz gaeq", "一只鸡", "a chicken"),
                   P("duz ma", "一只狗", "a dog")],
             "s": [W("Ranz gou miz gaeq.", "我家有鸡。", "My family keeps chickens."),
                   W("De gyaez ma.", "他喜欢狗。", "He likes dogs."),
                   W("Mwngz raen roeg ma?", "你看见鸟了吗？", "Do you see the birds?")]},
        13: {"w": [W("buh", "衣服", "clothes"), W("vaq", "裤子", "trousers"),
                   W("haiz", "鞋", "shoes"), W("mauh", "帽子", "hat"),
                   W("baengz", "布", "cloth"), W("ngaenz", "钱", "money"),
                   W("gvi", "贵", "expensive"), W("cawx", "买", "buy"),
                   W("gai", "卖", "sell"), W("cih", "车", "vehicle")],
             "p": [P("buh nding", "红衣服", "red clothes"),
                   P("cawx haiz", "买鞋", "buy shoes")],
             "s": [W("Gou cawx buh.", "我买衣服。", "I buy clothes."),
                   W("Buh nongd gvi ma?", "这件衣服贵吗？", "Is this clothing expensive?"),
                   W("Gou gai haiz.", "我卖鞋。", "I sell shoes.")]},
        14: {"w": [W("roen", "路", "road"), W("daengz", "到", "arrive"),
                   W("hwnj", "上", "ascend"), W("roengz", "下", "descend"),
                   W("haeuj", "进", "enter"), W("ok", "出", "exit"),
                   W("gvaq", "过", "cross / pass"), W("bae", "去", "go"),
                   W("daeuj", "来", "come"), W("byaij", "走", "walk")],
             "p": [P("bae gizlawz", "去哪里", "where to go"),
                   P("gvaq dah", "过河", "cross the river")],
             "s": [W("Gou byaij bae hagdangz.", "我走路去学校。", "I walk to school."),
                   W("Mwngz bae gizlawz?", "你去哪里？", "Where are you going?"),
                   W("Gou daengz ranz lo.", "我到家了。", "I have arrived home.")]},
        15: {"w": [W("mbwn", "天、天空", "sky"), W("ronghndwen", "月亮", "moon"),
                   W("ndaundeiq", "星星", "star"), W("fwn", "雨", "rain"),
                   W("rumz", "风", "wind"), W("ndit", "阳光", "sunshine"),
                   W("bya", "山", "mountain"), W("dah", "河", "river"),
                   W("faex", "树", "tree"), W("va", "花", "flower")],
             "p": [P("fwn hung", "大雨", "heavy rain"),
                   P("bya sang", "高山", "high mountain")],
             "s": [W("Ngoenzneix roengz fwn.", "今天下雨。", "It rains today."),
                   W("Bya nongd sang.", "这座山高。", "This mountain is high."),
                   W("Faex de hung.", "那棵树大。", "That tree is big.")]},
        16: {"w": [W("angq", "高兴", "happy"), W("gyaez", "爱、喜欢", "love"),
                   W("yawj", "看", "look"), W("rox", "知道、会", "know / can"),
                   W("lumz", "忘记", "forget"), W("gangj", "说", "speak"),
                   W("nyi", "听", "hear"), W("raen", "看见", "see"),
                   W("sij", "写", "write"), W("doeg", "读", "read")],
             "p": [P("rox lo", "知道了", "got it"),
                   P("gyaez hag", "爱学习", "love learning")],
             "s": [W("Gou angq.", "我很高兴。", "I am happy."),
                   W("Gou rox gangj Vahcuengh.", "我会说壮语。", "I can speak Zhuang."),
                   W("Mwngz rox sij saw ma?", "你会写字吗？", "Can you write?")]},
    },
    "hea": {
        9: {"w": [W("hfud", "头", "head"), W("ghab dliub hfud", "头发", "hair"),
                  W("hniub mais", "眼睛", "eye"), W("ghab naix", "耳朵", "ear"),
                  W("bod nais", "鼻子", "nose"), W("lot", "嘴巴", "mouth"),
                  W("hmid", "牙齿", "tooth"), W("bil", "手", "hand"),
                  W("lob", "脚", "foot"), W("ghab ghongd", "脖子", "neck")],
            "p": [P("sad bil", "洗手", "wash hands"),
                  P("sad dit", "洗碗", "wash dishes")],
            "s": [W("Wil sad bil.", "我洗手。", "I wash my hands."),
                  W("Nenx ghab dliub hfud dad niox.", "她的头发很长。", "Her hair is long."),
                  W("Mongx hnangd ax hnangd?", "你听见没有？", "Did you hear?")]},
        10: {"w": [W("gheib", "鸡", "chicken"), W("gas", "鸭子", "duck"),
                   W("ngangs", "鹅", "goose"), W("bat", "猪", "pig"),
                   W("dlad", "狗", "dog"), W("liod", "黄牛", "ox"),
                   W("ninx liod", "水牛", "water buffalo"), W("lid", "羊", "sheep"),
                   W("mal", "马", "horse"), W("nail", "鱼", "fish")],
             "p": [P("bad gheib", "公鸡", "rooster"),
                   P("nail eb", "河鱼", "river fish")],
             "s": [W("Nenx zaid yis dail dlad.", "他家养了一条狗。", "His family keeps a dog."),
                   W("Wil nongx nail.", "我吃鱼。", "I eat fish."),
                   W("Laib ongd maix ob dail gas.", "池塘里有两只鸭子。", "There are two ducks in the pond.")]},
        11: {"w": [W("nax", "水稻", "paddy rice"), W("gad mangl", "小麦", "wheat"),
                   W("gad wangx", "玉米", "maize"), W("vob", "菜", "vegetables"),
                   W("vob dlub", "白菜", "Chinese cabbage"), W("vob bangf", "萝卜", "radish"),
                   W("def", "豆", "bean"), W("zend naf", "辣椒", "chili"),
                   W("zend dlenx", "桃子", "peach"), W("zend lil", "杨梅", "bayberry")],
             "p": [P("ib jangb", "一斤", "one jin"),
                   P("ob benx dud", "两本书", "two books")],
             "s": [W("Wil nongx vob.", "我吃菜。", "I eat vegetables."),
                   W("Laib zend lil nongd ghangb wat.", "这杨梅很甜。", "This bayberry is very sweet."),
                   W("Mongx nongx gad ax bil?", "你吃饭了吗？", "Have you eaten?")]},
        12: {"w": [W("hnaib", "太阳、日", "sun / day"), W("hlat", "月亮", "moon"),
                   W("daib ghaib", "星星", "star"), W("ghab waix", "天空", "sky"),
                   W("jent", "风", "wind"), W("nongs", "雨", "rain"),
                   W("hob", "雷", "thunder"), W("bait", "雪、冰", "snow / ice"),
                   W("kib", "热", "hot"), W("seil", "冷", "cold")],
             "p": [P("dax nongs", "下雨", "to rain"),
                   P("dax hnaib", "出太阳", "sun comes out")],
             "s": [W("Hnaib nongd seil wat.", "今天很冷。", "It is very cold today."),
                   W("Hnaib nongd kib wat.", "今天很热。", "It is very hot today."),
                   W("Fangx hlat dax yangx.", "月亮出来了。", "The moon has come out.")]},
        13: {"w": [W("fangx", "黄、亮", "yellow / bright"), W("dlub", "白", "white"),
                   W("dlaib", "黑", "black"), W("nox", "绿", "green"),
                   W("xok", "红", "red"), W("hlieb", "大", "big"),
                   W("yut", "小", "small"), W("dad", "长", "long"),
                   W("vut", "好", "good"), W("ghangb", "甜、香", "sweet / tasty")],
             "p": [P("ghangb hvib", "高兴", "happy"),
                   P("hsat vut", "很好", "very good")],
             "s": [W("Laib ngix bat nongd ghangb wat.", "这猪肉真香。", "This pork smells great."),
                   W("Nenx dlub hmid bongt.", "她的牙齿很白。", "Her teeth are very white."),
                   W("Laib bok nongd hsat hvib.", "这座山很高。", "This mountain is very high.")]},
        14: {"w": [W("duf", "读", "read / study"), W("hmat", "说", "speak"),
                   W("hnangd", "听", "listen"), W("bongf", "看见", "see"),
                   W("gol", "唱、叫", "sing / call"), W("sad", "洗", "wash"),
                   W("bit", "睡", "sleep"), W("fal", "起床", "get up"),
                   W("ed", "要", "want"), W("sux", "会、懂", "can / understand")],
             "p": [P("bit dab", "睡觉", "sleep"),
                   P("gol hxak", "唱歌", "sing songs")],
             "s": [W("Wil duf dud.", "我读书。", "I read books."),
                   W("Nenx sux hmat hseid Diel.", "他会说汉语。", "He can speak Chinese."),
                   W("Mongx ed gheix xid?", "你要什么？", "What do you want?")]},
        15: {"w": [W("hniut", "年", "year"), W("hmangt", "晚上", "night"),
                   W("dongd", "季节", "season"), W("dongd hxed", "春天", "spring"),
                   W("dongd kib", "夏天", "summer"), W("dongd hvent", "秋天", "autumn"),
                   W("dongd seil", "冬天", "winter"), W("niangx", "年、节", "year / festival"),
                   W("hnaib nongd", "今天", "today"), W("hmangt nongd", "今晚", "tonight")],
             "p": [P("nongx niangx", "过年", "celebrate the New Year"),
                   P("xangf xangf lol", "常来", "come often")],
             "s": [W("Hmangt nongd bib mongl yex fangb.", "今晚我们去游方。", "Tonight we go out courting."),
                   W("Nongx niangx nongx mol.", "过年过节。", "We celebrate the festivals."),
                   W("Wil hsat hlib gol hxak.", "我很喜欢唱歌。", "I love singing.")]},
        16: {"w": [W("dios", "是", "be (is)"), W("ax", "不", "not"),
                   W("maix", "有", "have"), W("yangx", "了", "already (particle)"),
                   W("nenk", "一点儿", "a little"), W("hsat", "很、极", "very"),
                   W("ghab bul", "朋友", "friend"), W("naix not", "大家", "everyone"),
                   W("ax bil", "还没有", "not yet"), W("ghax", "就", "then")],
             "p": [P("ib nenk", "一点儿", "a little"),
                   P("ax bil", "还没有", "not yet")],
             "s": [W("Mongx ait bit gheix xid?", "你叫什么名字？", "What is your name?"),
                   W("Nenx dol dios wil ghab bul.", "他们是我的朋友。", "They are my friends."),
                   W("Mongx zaid maix not xus naix?", "你家有几口人？", "How many people are in your family?")]},
    },
    "kmc": {
        9: {"w": [W("nyenc", "人", "person"), W("nouc", "谁", "who"),
                  W("mangc", "什么", "what"), W("jangs", "是", "be (is)"),
                  W("xih", "是", "be (is)"), W("nyaoh", "在、住", "be at / live"),
                  W("daol", "我们", "we"), W("wox", "知道", "know"),
                  W("liangp", "爱、想", "love / want"), W("eiv", "爱", "love")],
            "p": [P("nyenc lail", "好人", "good person"),
                  P("yaoc eiv nyac", "我爱你", "I love you")],
            "s": [W("Nyac jangs nouc?", "你是谁？", "Who are you?"),
                  W("Yaoc meec wox.", "我不知道。", "I don't know."),
                  W("Maoh jangs nyenc lail.", "他是好人。", "He is a good person.")]},
        10: {"w": [W("menl", "天、日", "day"), W("nyanl", "月", "month"),
                   W("nyinc", "年", "year"), W("lail", "好", "good"),
                   W("gueec", "不", "not"), W("bail", "去", "go"),
                   W("mal", "来", "come"), W("maengx", "高兴", "happy"),
                   W("nyaoh", "在", "be at"), W("yanc", "家", "home")],
             "p": [P("bail yanc", "回家", "go home"),
                   P("gueec bail", "不去", "not go")],
             "s": [W("Yaoc bail yanc.", "我回家。", "I go home."),
                   W("Yaoc nyaoh yanc.", "我在家。", "I am at home."),
                   W("Maoh gueec bail.", "他不去。", "He does not go.")]},
        11: {"w": [W("yanc", "房子", "house"), W("xaih", "寨子", "village"),
                   W("louc", "鼓楼", "drum tower"), W("jiuc wap", "风雨桥", "wind-rain bridge"),
                   W("nyal", "河", "river"), W("jenc", "山", "mountain"),
                   W("bial", "石头", "stone"), W("meix", "树、木头", "tree / wood"),
                   W("nyangt", "草", "grass"), W("dih", "地、土地", "land")],
             "p": [P("jiuc wap", "风雨桥", "wind-rain bridge"),
                   P("yanc Gaeml", "侗家木楼", "Kam wooden house")],
             "s": [W("Yanc lail.", "房子好。", "The house is good."),
                   W("Xaih lail.", "寨子好。", "The village is nice."),
                   W("Yaoc bail xaih.", "我去寨子。", "I go to the village.")]},
        12: {"w": [W("jil", "吃", "eat"), W("bail", "去", "go"),
                   W("mal", "来", "come"), W("maengx", "高兴", "happy"),
                   W("lail", "好", "good"), W("gueec", "不", "not"),
                   W("kgoux", "饭", "cooked rice"), W("nanx", "肉", "meat"),
                   W("naemx", "水", "water"), W("kuaot", "酒", "wine")],
             "p": [P("jil kgoux", "吃饭", "eat a meal"),
                   P("jil nanx", "吃肉", "eat meat")],
             "s": [W("Yaoc jil kgoux.", "我吃饭。", "I eat a meal."),
                   W("Maoh jil nanx.", "他吃肉。", "He eats meat."),
                   W("Yaoc gueec maengx.", "我不高兴。", "I am not happy.")]},
    },
    "tji": {
        9: {"w": [W("bav", "看", "look"), W("zav", "拿", "take"),
                  W("har", "打", "hit"), W("hxaf", "写", "write"),
                  W("jier", "喊", "shout"), W("qief", "踢", "kick"),
                  W("nix", "找", "look for"), W("xief", "有", "have"),
                  W("pox", "放", "put"), W("kax", "过", "pass")],
            "p": [P("bav rar", "看鸡", "look at the chicken"),
                  P("bav wuf", "看牛", "look at the cow")],
            "s": [W("ngaf mor bav.", "我看猫。", "I look at the cat."),
                  W("nif wuf bav.", "你看牛。", "You look at the cow."),
                  W("kof rar bav.", "他看鸡。", "He looks at the chicken.")]},
        10: {"w": [W("ngaf", "我", "I"), W("nif", "你", "you"),
                   W("kof", "他", "he / she"), W("arbav", "爸爸", "father"),
                   W("arniev", "妈妈", "mother"), W("axmax", "婆婆", "grandmother"),
                   W("anxngair", "弟弟", "younger brother"), W("rar", "鸡", "chicken"),
                   W("mor", "猫", "cat"), W("wuf", "牛", "cow")],
             "p": [P("ngaf arbav", "我爸爸", "my father"),
                   P("nif arniev", "你妈妈", "your mother")],
             "s": [W("ngaf arbav bav.", "我爸爸看。", "My father looks."),
                   W("arniev anxngair ov.", "妈妈背弟弟。", "Mother carries little brother."),
                   W("kof rar bav.", "他看鸡。", "He looks at the chicken.")]},
        11: {"w": [W("rar", "鸡", "chicken"), W("mor", "猫", "cat"),
                   W("wuf", "牛", "cow"), W("ov", "蛇", "snake"),
                   W("ev", "猴子", "monkey"), W("ce", "水", "water"),
                   W("mi", "火", "fire"), W("mef", "天", "sky"),
                   W("susu", "月亮", "moon"), W("resu", "风", "wind")],
             "p": [],
             "s": [W("ngaf ce xief.", "我有水。", "I have water."),
                   W("mef susu xief.", "天上有月亮。", "There is a moon in the sky."),
                   W("ngaf ev bav.", "我看猴子。", "I look at the monkey.")]},
        12: {"w": [W("dax", "滴（高平调 55）", "drip (tone 55)"),
                   W("dar", "下（低降调 21）", "down (tone 21)"),
                   W("dav", "只（高降调 53）", "a head of livestock (tone 53)"),
                   W("daf", "穿（中升调 35）", "wear (tone 35)"),
                   W("rax", "飞", "fly"), W("rar", "鸡", "chicken"),
                   W("tax", "接", "receive"), W("tar", "浮", "float"),
                   W("tav", "织", "weave"), W("taf", "烤", "roast")],
             "p": [],
             "s": [W("ngaf daf.", "我穿。", "I wear it."),
                   W("rar rax.", "鸡飞。", "The chicken flies."),
                   W("ngaf taf.", "我烤。", "I roast.")]},
        13: {"w": [W("ngaf", "我", "I"), W("nif", "你", "you"),
                   W("kof", "他", "he"), W("bav", "看", "look"),
                   W("hxaf", "写", "write"), W("nix", "找", "look for"),
                   W("jier", "喊", "shout"), W("qief", "踢", "kick"),
                   W("har", "打", "hit"), W("zav", "拿", "take")],
             "p": [],
             "s": [W("nif hxaf.", "你写。", "You write."),
                   W("kof jier.", "他喊。", "He shouts."),
                   W("ngaf nix nif.", "我找你。", "I look for you.")]},
        14: {"w": [W("lax", "一", "one"), W("niex", "二", "two"),
                   W("sox", "三", "three"), W("zex", "四", "four"),
                   W("ongx", "五", "five"), W("ngaf", "我", "I"),
                   W("nif", "你", "you"), W("kof", "他", "he"),
                   W("arbav", "爸爸", "father"), W("arniev", "妈妈", "mother")],
             "p": [P("lax pux", "一个", "one (with classifier)"),
                   P("ngaf arniev", "我妈妈", "my mother")],
             "s": [W("ngaf lax pux xief.", "我有一个。", "I have one."),
                   W("kof wuf bav.", "他看牛。", "He looks at the cow."),
                   W("ngaf arbav arniev bav.", "我爸爸看妈妈。", "My father looks at my mother.")]},
    },
}
for _lang, _units in _EXT2.items():
    ACT_EXTRA_UNITS.setdefault(_lang, {}).update(_units)

# 扩充后的课程规格：单元数、阶段数、话题（TOPICS 下标须与单元数等长）
ACT_META.update({
    "za": {"units": 16, "stages": 3,
           "topics": [0, 1, 2, 3, 5, 6, 17, 13, 10, 8, 9, 10, 11, 14, 15, 19]},
    "hea": {"units": 16, "stages": 3,
            "topics": [0, 1, 2, 3, 5, 6, 9, 17, 10, 11, 12, 15, 8, 16, 13, 19]},
    "kmc": {"units": 12, "stages": 2,
            "topics": [0, 1, 2, 3, 5, 6, 12, 17, 4, 8, 12, 19]},
    "tji": {"units": 14, "stages": 2,
            "topics": [0, 1, 0, 1, 3, 2, 17, 19, 17, 5, 9, 17, 4, 19]},
})
