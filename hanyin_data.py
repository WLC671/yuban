# -*- coding: utf-8 -*-
"""汉音汉语（唐代中古汉语）：活动语言，10 单元。

- 卡片 f  = 汉字（繁体）
- 卡片 p  = 中古音拟音（Baxter 1992 体系；X = 上声，H = 去声，入声以 -p/-t/-k 收尾）
- 卡片 sp = 韩文汉字音（仅作参照；朗读不再用它）
- 语音解析：读音已确定（与韩语读音同类）→ 走统一韩语声库，朗读文本由
  hanyin_ko.py 按中古音拟音（p，Baxter）逐音节转成谚文，见 voicebank.py

自称「活的语言」：按活动语言处理，不按死语言只列文献，而是能听、能读、能说常用词与短句。
"""

HANYIN_LANG = {
    "autonym": "汉音汉语", "en": "Hanyin Chinese", "badge": "唐",
    "locale": "zh-CN", "voice": "ko-KR-SunHiNeural", "pseudo": True,
}

HANYIN_META = {
    "units": 10, "stages": 2, "activity": True,
    # 文字1 文字2 数字 问候 / 家庭 食物 动物 身体 动词 句型
    "topics": [0, 1, 2, 3, 5, 6, 9, 10, 17, 19],
}

# 字表：字 -> (中古音 Baxter, 韩文汉字音, 中文释义, 英文释义)
_LEX = {
    # 数字
    "一": ("ʔjit", "일", "一", "one"),
    "二": ("nyijH", "이", "二", "two"),
    "三": ("sam", "삼", "三", "three"),
    "四": ("sijH", "사", "四", "four"),
    "五": ("nguX", "오", "五", "five"),
    "六": ("ljuwk", "육", "六", "six"),
    "七": ("tshit", "칠", "七", "seven"),
    "八": ("peat", "팔", "八", "eight"),
    "九": ("kjuwX", "구", "九", "nine"),
    "十": ("dzyip", "십", "十", "ten"),
    # 问候与礼貌
    "汝": ("nyoX", "여", "你", "you (classical)"),
    "好": ("xawX", "호", "好", "good"),
    "多": ("ta", "다", "多", "many; much"),
    "謝": ("zjaeH", "사", "谢", "thank"),
    "再": ("tsojH", "재", "再", "again"),
    "見": ("kenH", "견", "见", "see"),
    "得": ("tok", "득", "得", "get; obtain"),
    "罪": ("dzwojX", "죄", "罪", "fault; guilt"),
    "不": ("pjut", "불", "不", "not"),
    "客": ("khaek", "객", "客", "guest"),
    "氣": ("khjijH", "기", "气", "breath; air"),
    "早": ("tsawX", "조", "早", "early"),
    "安": ("ʔan", "안", "安", "peace; safe"),
    "晚": ("mjonX", "만", "晚", "late"),
    "歡": ("xwan", "환", "欢", "joyful"),
    "迎": ("ngjaeng", "영", "迎", "welcome"),
    "保": ("pawX", "보", "保", "protect"),
    "重": ("drjowngX", "중", "重", "heavy; value"),
    "慢": ("maenH", "만", "慢", "slow"),
    "走": ("tsuwX", "주", "走", "walk; go"),
    # 家庭与朋友
    "父": ("pjuX", "부", "父亲", "father"),
    "母": ("muwX", "모", "母亲", "mother"),
    "兄": ("xwaeng", "형", "哥哥", "elder brother"),
    "弟": ("dejX", "제", "弟弟", "younger brother"),
    "姊": ("tsijX", "자", "姐姐", "elder sister"),
    "妹": ("mojH", "매", "妹妹", "younger sister"),
    "子": ("tsiX", "자", "儿子；孩子", "son; child"),
    "女": ("nrjoX", "여", "女儿；女子", "daughter; woman"),
    "家": ("kae", "가", "家；家庭", "home; family"),
    "友": ("hjuwX", "우", "朋友", "friend"),
    # 食物与饮料
    "水": ("sywijX", "수", "水", "water"),
    "火": ("xwaX", "화", "火", "fire"),
    "米": ("mejX", "미", "米", "rice"),
    "飯": ("bjonH", "반", "饭", "cooked rice; meal"),
    "茶": ("drae", "다", "茶", "tea"),
    "酒": ("tsjuwX", "주", "酒", "wine"),
    "肉": ("nyuwk", "육", "肉", "meat"),
    "魚": ("ngjo", "어", "鱼", "fish"),
    "菜": ("tshojH", "채", "菜", "vegetable; dish"),
    "果": ("kwaX", "과", "果", "fruit"),
    # 动物与自然
    "馬": ("maeX", "마", "马", "horse"),
    "牛": ("ngjuw", "우", "牛", "cow; ox"),
    "羊": ("yang", "양", "羊", "sheep; goat"),
    "雞": ("kej", "계", "鸡", "chicken"),
    "犬": ("khwenX", "견", "狗", "dog"),
    "鳥": ("tewX", "조", "鸟", "bird"),
    "山": ("srean", "산", "山", "mountain"),
    "川": ("tsyhwen", "천", "河流", "river"),
    "木": ("muwk", "목", "树；木", "tree; wood"),
    "花": ("xwae", "화", "花", "flower"),
    # 身体与健康
    "頭": ("duw", "두", "头", "head"),
    "目": ("mjuwk", "목", "眼睛", "eye"),
    "耳": ("nyiX", "이", "耳朵", "ear"),
    "鼻": ("bjijH", "비", "鼻子", "nose"),
    "口": ("khuwX", "구", "嘴", "mouth"),
    "手": ("syuwX", "수", "手", "hand"),
    "足": ("tsjowk", "족", "脚；足", "foot"),
    "心": ("sim", "심", "心", "heart"),
    "身": ("syin", "신", "身体", "body"),
    "病": ("bjaengH", "병", "病", "illness"),
    # 常用动词
    "食": ("zyik", "식", "吃", "eat"),
    "飲": ("ʔimX", "음", "喝", "drink"),
    "聞": ("mjun", "문", "听；闻", "hear; smell"),
    "言": ("ngjon", "언", "说；话", "speak; words"),
    "行": ("haeng", "행", "走；行", "go; walk"),
    "來": ("loj", "래", "来", "come"),
    "去": ("khjoH", "거", "去", "go"),
    "坐": ("dzwaX", "좌", "坐", "sit"),
    "臥": ("ngwaH", "와", "躺；睡", "lie down; sleep"),
    # 句型与对话
    "我": ("ngaX", "아", "我", "I"),
    "是": ("dzyeX", "시", "是", "to be"),
    "人": ("nyin", "인", "人", "person"),
    "姓": ("sjengH", "성", "姓", "surname"),
    "甚": ("dzyimX", "심", "什么", "what"),
    "麼": ("maX", "마", "（疑问词尾）", "(interrogative suffix)"),
    "愛": ("ʔojH", "애", "爱", "love"),
    "知": ("trje", "지", "知道", "know"),
    "請": ("tshjengX", "청", "请", "please"),
    "幾": ("kjijX", "기", "几；多少", "how many"),
    "錢": ("dzjen", "전", "钱", "coin; money"),
    "今": ("kim", "금", "今", "now; today"),
    "日": ("nyit", "일", "日", "day; sun"),
    "明": ("mjaeng", "명", "明；明天", "bright; next"),
}


def _sym(f, p, sp, zh, en):
    return {"f": f, "p": p, "sp": sp, "d": {"zh": zh, "en": en}}


def _w(form, zh, en=None):
    """按字表拼出词条：f 汉字 / p 中古音 / sp 韩文汉字音。"""
    chars = list(form)
    mc = " ".join(_LEX[c][0] for c in chars)
    ko = "".join(_LEX[c][1] for c in chars)
    return {"f": form, "p": mc, "sp": ko, "d": {"zh": zh, "en": en or zh}}


# ===== 单元 1：声母（三十六字母代表） =====
_u1 = [
    _sym("帮", "p", "바", "帮母：不送气清塞音 /p/", "bang initial: voiceless unaspirated /p/"),
    _sym("滂", "ph", "파", "滂母：送气清塞音 /pʰ/", "pang initial: aspirated /pʰ/"),
    _sym("并", "b", "빠", "并母：全浊塞音 /b/", "bing initial: voiced /b/"),
    _sym("明", "m", "마", "明母：鼻音 /m/", "ming initial: nasal /m/"),
    _sym("端", "t", "다", "端母：齿龈不送气清塞音 /t/", "duan initial: voiceless unaspirated /t/"),
    _sym("透", "th", "타", "透母：齿龈送气清塞音 /tʰ/", "tou initial: aspirated /tʰ/"),
    _sym("定", "d", "따", "定母：全浊塞音 /d/", "ding initial: voiced /d/"),
    _sym("泥", "n", "나", "泥母：鼻音 /n/", "ni initial: nasal /n/"),
    _sym("来", "l", "라", "来母：边音 /l/", "lai initial: lateral /l/"),
    _sym("见", "k", "가", "见母：软腭不送气清塞音 /k/", "jian initial: voiceless unaspirated /k/"),
]

# ===== 单元 2：韵母与四声 =====
_u2 = [
    _sym("歌", "ka", "가", "歌韵 /ɑ/（歌 ka）", "ge rime /ɑ/ (歌 ka)"),
    _sym("麻", "mae", "마", "麻韵 /æ/（麻 mae）", "ma rime /æ/ (麻 mae)"),
    _sym("之", "tsyi", "지", "之韵 /ɨ/（之 tsyi）", "zhi rime /ɨ/ (之 tsyi)"),
    _sym("模", "mu", "모", "模韵 /u/（模 mu）", "mo rime /u/ (模 mu)"),
    _sym("寒", "han", "한", "寒韵 /ɑn/（寒 han）", "han rime /ɑn/ (寒 han)"),
    _sym("唐", "dang", "당", "唐韵 /ɑŋ/（唐 dang）", "tang rime /ɑŋ/ (唐 dang)"),
    _sym("平", "bjaeng", "평", "平声：平直调（平 bjaeng）", "level tone (平 bjaeng)"),
    _sym("上", "dzyangX", "상", "上声：升调（上 dzyangX，X 标上声）", "rising tone (上 dzyangX)"),
    _sym("去", "khjoH", "거", "去声：降调（去 khjoH，H 标去声）", "departing tone (去 khjoH)"),
    _sym("入", "nyip", "입", "入声：短促，收 -p/-t/-k（入 nyip）", "entering tone, -p/-t/-k coda (入 nyip)"),
]

HANYIN_SYMBOLS = {"u1": _u1, "u2": _u2}

HANYIN_UNITS = {
    3: [  # 数字
        _w("一", "一", "one"), _w("二", "二", "two"), _w("三", "三", "three"),
        _w("四", "四", "four"), _w("五", "五", "five"), _w("六", "六", "six"),
        _w("七", "七", "seven"), _w("八", "八", "eight"), _w("九", "九", "nine"),
        _w("十", "十", "ten"),
    ],
    4: [  # 问候与礼貌
        _w("汝好", "你好", "hello"),
        _w("多謝", "谢谢", "thank you"),
        _w("再見", "再见", "goodbye"),
        _w("得罪", "对不起", "sorry"),
        _w("不客氣", "不客气", "you're welcome"),
        _w("早安", "早安", "good morning"),
        _w("晚安", "晚安", "good night"),
        _w("歡迎", "欢迎", "welcome"),
        _w("保重", "保重", "take care"),
        _w("慢走", "慢走", "take care; goodbye"),
    ],
    5: [  # 家庭与朋友
        _w("父", "父亲", "father"), _w("母", "母亲", "mother"),
        _w("兄", "哥哥", "elder brother"), _w("弟", "弟弟", "younger brother"),
        _w("姊", "姐姐", "elder sister"), _w("妹", "妹妹", "younger sister"),
        _w("子", "儿子；孩子", "son; child"), _w("女", "女儿；女子", "daughter; woman"),
        _w("家", "家；家庭", "home; family"), _w("友", "朋友", "friend"),
    ],
    6: [  # 食物与饮料
        _w("水", "水", "water"), _w("火", "火", "fire"), _w("米", "米", "rice"),
        _w("飯", "饭", "cooked rice; meal"), _w("茶", "茶", "tea"),
        _w("酒", "酒", "wine"), _w("肉", "肉", "meat"), _w("魚", "鱼", "fish"),
        _w("菜", "菜", "vegetable; dish"), _w("果", "果", "fruit"),
    ],
    7: [  # 动物与自然
        _w("馬", "马", "horse"), _w("牛", "牛", "cow; ox"), _w("羊", "羊", "sheep; goat"),
        _w("雞", "鸡", "chicken"), _w("犬", "狗", "dog"), _w("鳥", "鸟", "bird"),
        _w("山", "山", "mountain"), _w("川", "河流", "river"),
        _w("木", "树；木", "tree; wood"), _w("花", "花", "flower"),
    ],
    8: [  # 身体与健康
        _w("頭", "头", "head"), _w("目", "眼睛", "eye"), _w("耳", "耳朵", "ear"),
        _w("鼻", "鼻子", "nose"), _w("口", "嘴", "mouth"), _w("手", "手", "hand"),
        _w("足", "脚；足", "foot"), _w("心", "心", "heart"), _w("身", "身体", "body"),
        _w("病", "病", "illness"),
    ],
    9: [  # 常用动词
        _w("食", "吃", "eat"), _w("飲", "喝", "drink"), _w("見", "看见", "see"),
        _w("聞", "听；闻", "hear; smell"), _w("言", "说；话", "speak; words"),
        _w("行", "走；行", "go; walk"), _w("來", "来", "come"), _w("去", "去", "go"),
        _w("坐", "坐", "sit"), _w("臥", "躺；睡", "lie down; sleep"),
    ],
    10: [  # 句型与对话
        _w("我是人", "我是人", "I am a person"),
        _w("汝姓甚麼", "你姓什么", "what is your surname?"),
        _w("我愛汝", "我爱你", "I love you"),
        _w("我不知", "我不知道", "I don't know"),
        _w("請坐", "请坐", "please sit"),
        _w("幾多錢", "多少钱", "how much is it?"),
        _w("我飲茶", "我喝茶", "I drink tea"),
        _w("汝食飯", "你吃饭", "you eat a meal"),
        _w("今日好", "今天天气好", "the day is fine"),
        _w("明日見", "明天见", "see you tomorrow"),
    ],
}

if __name__ == "__main__":
    for u, items in HANYIN_UNITS.items():
        for it in items:
            for c in it["f"]:
                assert c in _LEX, (u, it["f"], c)
    print("汉音汉语：2 个符号单元（%d + %d 张）+ %d 个主题单元（%d 张）"
          % (len(_u1), len(_u2), len(HANYIN_UNITS),
             sum(len(v) for v in HANYIN_UNITS.values())))
