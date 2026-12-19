# -*- coding: utf-8 -*-
"""泰语 / 世界语正课，以及阿伊努语活动语言小课包。

正课（th / eo）：20 单元 × 8 课，与原有 9 门语言同规格。
活动语言（ain）：10 单元 × 8 课，只教最常用的说法，不深挖语法。

发音方案（这两门没有微软音库）：
  世界语 eo  -> 俄语音库 + 西里尔转写（音素一一对应，见 eo_cyr）
  阿伊努语 ain -> 日语音库 + 片假名（阿伊努语教材本身就是片假名书写）
"""


def _sym(f, p, sp, zh, en):
    return {"f": f, "p": p, "sp": sp, "d": {"zh": zh, "en": en}}


def _row(data, zhword, enword):
    out = []
    for seg in data.split(","):
        ch, _, nm = seg.partition(":")
        out.append(_sym(ch, nm or ch, ch, zhword + " " + ch, enword + " " + ch))
    return out


# ===== 世界语：拉丁字母 -> 西里尔转写（给俄语音库朗读用）=====
EO_CYR = {
    "a": "а", "b": "б", "c": "ц", "ĉ": "ч", "d": "д", "e": "э", "f": "ф",
    "g": "г", "ĝ": "дж", "h": "х", "ĥ": "х", "i": "и", "j": "й", "ĵ": "ж",
    "k": "к", "l": "л", "m": "м", "n": "н", "o": "о", "p": "п", "r": "р",
    "s": "с", "ŝ": "ш", "t": "т", "u": "у", "ŭ": "ў", "v": "в", "z": "з",
}


def eo_cyr(text):
    out = []
    for ch in text:
        low = ch.lower()
        if low in EO_CYR:
            out.append(EO_CYR[low])
        elif ch in ".,?!'’ ":
            out.append(ch if ch != "’" else "'")
        else:
            out.append(ch)
    return "".join(out)


def E(form, ipa, zh, en):
    """世界语词条：写法、音标、中文、英文；朗读文本用西里尔转写。"""
    return {"f": form, "p": ipa, "sp": eo_cyr(form), "d": {"zh": zh, "en": en}}


def T(form, roman, zh, en, sp=None):
    """泰语词条：泰文、罗马字、中文、英文。"""
    return {"f": form, "p": roman, "sp": sp or form, "d": {"zh": zh, "en": en}}


def A(form, roman, zh, en, sp=None):
    """阿伊努语词条：片假名、罗马字、中文、英文。"""
    return {"f": form, "p": roman, "sp": sp or form, "d": {"zh": zh, "en": en}}


# ===== 世界语字母 =====
def _eo_letters():
    u1 = [E("A", "a", "字母 A，读「啊」", "letter A"),
          E("B", "bo", "字母 B，读「波」", "letter B"),
          E("C", "co", "字母 C，读「措」", "letter C"),
          E("Ĉ", "ĉo", "字母 Ĉ，读「乔」", "letter Ĉ"),
          E("D", "do", "字母 D，读「多」", "letter D"),
          E("E", "e", "字母 E，读「诶」", "letter E"),
          E("F", "fo", "字母 F，读「佛」", "letter F"),
          E("G", "go", "字母 G，读「哥」", "letter G"),
          E("Ĝ", "ĝo", "字母 Ĝ，读「卓」", "letter Ĝ"),
          E("H", "ho", "字母 H，读「呵」", "letter H")]
    u2 = [E("Ĥ", "ĥo", "字母 Ĥ，读「喝」", "letter Ĥ"),
          E("I", "i", "字母 I，读「衣」", "letter I"),
          E("J", "jo", "字母 J，读「哟」", "letter J"),
          E("Ĵ", "ĵo", "字母 Ĵ，读「若」", "letter Ĵ"),
          E("K", "ko", "字母 K，读「科」", "letter K"),
          E("L", "lo", "字母 L，读「勒」", "letter L"),
          E("M", "mo", "字母 M，读「摸」", "letter M"),
          E("N", "no", "字母 N，读「讷」", "letter N"),
          E("O", "o", "字母 O，读「哦」", "letter O"),
          E("P", "po", "字母 P，读「坡」", "letter P")]
    return {"u1": u1, "u2": u2}


# ===== 泰语字母 =====
def _th_symbols():
    u1 = _row("ก:ko,ข:kho,ค:kho,ง:ngo,จ:cho,ฉ:cho,ช:cho,ซ:so,ด:do,ต:to",
              "泰语辅音", "Thai consonant")
    u2 = [
        _sym("า", "a", "อา", "长元音 a", "long vowel a"),
        _sym("ิ", "i", "อิ", "短元音 i", "short vowel i"),
        _sym("ี", "ii", "อี", "长元音 i", "long vowel ii"),
        _sym("ุ", "u", "อุ", "短元音 u", "short vowel u"),
        _sym("ู", "uu", "อู", "长元音 u", "long vowel u"),
        _sym("เ", "e", "เอ", "前元音 e", "front vowel e"),
        _sym("แ", "ae", "แอ", "前元音 ae", "front vowel ae"),
        _sym("โ", "o", "โอ", "后元音 o", "back vowel o"),
        _sym("ไ", "ai", "ไอ", "双元音 ai", "diphthong ai"),
        _sym("่", "tone", "อ่า", "声调符号（第一调）", "tone mark (low)"),
    ]
    return {"u1": u1, "u2": u2}


# ===== 阿伊努语假名 =====
def _ain_symbols():
    u1 = _row("ア:a,カ:ka,サ:sa,タ:ta,ナ:na,ハ:ha,マ:ma,ヤ:ya,ラ:ra,ワ:wa",
              "阿伊努语假名", "Ainu kana")
    pairs_ = [("イ", "i", "イ", "元音 i", "vowel i"),
              ("ウ", "u", "ウ", "元音 u", "vowel u"),
              ("エ", "e", "エ", "元音 e", "vowel e"),
              ("オ", "o", "オ", "元音 o", "vowel o"),
              ("ㇰ", "-k", "ク", "小写ㇰ：词尾的 k", "small ㇰ: final -k"),
              ("ㇱ", "-s", "シ", "小写ㇱ：词尾的 s", "small ㇱ: final -s"),
              ("ㇷ", "-h", "フ", "小写ㇷ：词尾的 h", "small ㇷ: final -h"),
              ("ㇻ", "-r", "ル", "小写ㇻ：词尾的 r", "small ㇻ: final -r"),
              ("ㇷ゚", "-p", "プ", "小写ㇷ゚：词尾的 p", "small ㇷ゚: final -p"),
              ("ㇴ", "-n", "ヌ", "小写ㇴ：词尾的 n", "small ㇴ: final -n")]
    u2 = [_sym(f, p, sp, zh, en) for f, p, sp, zh, en in pairs_]
    return {"u1": u1, "u2": u2}


TH_SYMBOLS = _th_symbols()
EO_SYMBOLS = _eo_letters()
AIN_SYMBOLS = _ain_symbols()


# ===== 泰语 20 单元 =====
TH_UNITS = {}

TH_UNITS[3] = [
    T("หนึ่ง", "nueng", "一", "one"), T("สอง", "song", "二", "two"),
    T("สาม", "sam", "三", "three"), T("สี่", "si", "四", "four"),
    T("ห้า", "ha", "五", "five"), T("หก", "hok", "六", "six"),
    T("เจ็ด", "chet", "七", "seven"), T("แปด", "paet", "八", "eight"),
    T("เก้า", "kao", "九", "nine"), T("สิบ", "sip", "十", "ten"),
]

TH_UNITS[4] = [
    T("สวัสดี", "sawatdi", "你好", "hello"),
    T("ขอบคุณ", "khopkhun", "谢谢", "thank you"),
    T("ขอโทษ", "khotot", "对不起", "sorry"),
    T("ใช่", "chai", "是", "yes"),
    T("ไม่", "mai", "不", "no"),
    T("ครับ", "khrap", "敬语尾（男用）", "polite particle (male)"),
    T("ค่ะ", "kha", "敬语尾（女用）", "polite particle (female)"),
    T("ลาก่อน", "la kon", "再见", "goodbye"),
    T("ยินดีที่ได้รู้จัก", "yindi thidai ruchak", "很高兴认识你", "nice to meet you"),
    T("ไม่เป็นไร", "mai pen rai", "没关系", "it's okay"),
]

TH_UNITS[5] = [
    T("ผม", "phom", "我（男用）", "I (male)"),
    T("ฉัน", "chan", "我（通用）", "I"),
    T("คุณ", "khun", "你", "you"),
    T("เขา", "khao", "他 / 她", "he / she"),
    T("เรา", "rao", "我们", "we"),
    T("พวกเขา", "phuak khao", "他们", "they"),
    T("ของฉัน", "khong chan", "我的", "my"),
    T("ชื่อ", "chue", "名字", "name"),
    T("คุณชื่ออะไร", "khun chue arai", "你叫什么名字？", "what's your name?"),
    T("ยินดี", "yindi", "高兴", "glad"),
]

TH_UNITS[6] = [
    T("แม่", "mae", "妈妈", "mother"), T("พ่อ", "pho", "爸爸", "father"),
    T("ครอบครัว", "khropkhrua", "家庭", "family"),
    T("เพื่อน", "phuean", "朋友", "friend"),
    T("พี่ชาย", "phichai", "哥哥", "older brother"),
    T("พี่สาว", "phisao", "姐姐", "older sister"),
    T("ลูกชาย", "lukchai", "儿子", "son"),
    T("ลูกสาว", "luksao", "女儿", "daughter"),
    T("เด็ก", "dek", "孩子", "child"),
    T("พ่อแม่", "pho mae", "父母", "parents"),
]

TH_UNITS[7] = [
    T("น้ำ", "nam", "水", "water"), T("ขนมปัง", "khanompang", "面包", "bread"),
    T("ข้าว", "khao", "米饭", "rice"), T("เนื้อ", "nuea", "肉", "meat"),
    T("ปลา", "pla", "鱼", "fish"), T("ไข่", "khai", "鸡蛋", "egg"),
    T("นม", "nom", "牛奶", "milk"), T("ชา", "cha", "茶", "tea"),
    T("กาแฟ", "kafae", "咖啡", "coffee"), T("ผลไม้", "phonlamai", "水果", "fruit"),
]

TH_UNITS[8] = [
    T("แดง", "daeng", "红色", "red"), T("น้ำเงิน", "nam ngoen", "蓝色", "blue"),
    T("เขียว", "khiao", "绿色", "green"), T("เหลือง", "lueang", "黄色", "yellow"),
    T("ดำ", "dam", "黑色", "black"), T("ขาว", "khao", "白色", "white"),
    T("วงกลม", "wongklom", "圆形", "circle"),
    T("สี่เหลี่ยม", "silian", "方形", "square"),
    T("ดาว", "dao", "星", "star"), T("หัวใจ", "huachai", "心", "heart"),
]

TH_UNITS[9] = [
    T("วันนี้", "wanni", "今天", "today"), T("พรุ่งนี้", "phrungni", "明天", "tomorrow"),
    T("เมื่อวาน", "mueawan", "昨天", "yesterday"), T("ตอนนี้", "tonni", "现在", "now"),
    T("ชั่วโมง", "chuamong", "小时", "hour"), T("นาที", "nathi", "分钟", "minute"),
    T("วัน", "wan", "天", "day"), T("สัปดาห์", "sapda", "星期", "week"),
    T("เดือน", "duean", "月", "month"), T("ปี", "pi", "年", "year"),
]

TH_UNITS[10] = [
    T("หมา", "ma", "狗", "dog"), T("แมว", "maeo", "猫", "cat"),
    T("นก", "nok", "鸟", "bird"), T("ม้า", "ma", "马", "horse"),
    T("วัว", "wua", "牛", "cow"), T("ต้นไม้", "tonmai", "树", "tree"),
    T("ดอกไม้", "dokmai", "花", "flower"),
    T("พระอาทิตย์", "phra-athit", "太阳", "sun"),
    T("พระจันทร์", "phrachan", "月亮", "moon"),
    T("ภูเขา", "phukhao", "山", "mountain"),
]

TH_UNITS[11] = [
    T("หัว", "hua", "头", "head"), T("ตา", "ta", "眼睛", "eye"),
    T("หู", "hu", "耳朵", "ear"), T("จมูก", "chamuk", "鼻子", "nose"),
    T("ปาก", "pak", "嘴", "mouth"), T("มือ", "mue", "手", "hand"),
    T("เท้า", "thao", "脚", "foot"), T("หมอ", "mo", "医生", "doctor"),
    T("สุขภาพ", "sukkhaphap", "健康", "health"), T("ป่วย", "puai", "生病", "sick"),
]

TH_UNITS[12] = [
    T("เสื้อ", "suea", "衣服", "clothes"), T("กางเกง", "kangkeng", "裤子", "trousers"),
    T("รองเท้า", "rongthao", "鞋子", "shoes"), T("หมวก", "muak", "帽子", "hat"),
    T("กระเป๋า", "krapao", "包", "bag"), T("เงิน", "ngoen", "钱", "money"),
    T("ราคา", "rakha", "价格", "price"), T("ถูก", "thuk", "便宜", "cheap"),
    T("แพง", "phaeng", "贵", "expensive"), T("ซื้อ", "sue", "买", "to buy"),
]

TH_UNITS[13] = [
    T("บ้าน", "ban", "房子", "house"), T("ห้อง", "hong", "房间", "room"),
    T("ประตู", "pratu", "门", "door"),
    T("หน้าต่าง", "na ta tang", "窗户", "window"),
    T("โต๊ะ", "to", "桌子", "table"), T("เก้าอี้", "kao-i", "椅子", "chair"),
    T("เตียง", "tiang", "床", "bed"),
    T("ห้องครัว", "hongkhrua", "厨房", "kitchen"),
    T("ห้องน้ำ", "hongnam", "卫生间", "bathroom"),
    T("กุญแจ", "kunjae", "钥匙", "key"),
]

TH_UNITS[14] = [
    T("โรงเรียน", "rongrian", "学校", "school"), T("ครู", "khru", "老师", "teacher"),
    T("นักเรียน", "nakrian", "学生", "student"), T("หนังสือ", "nangsue", "书", "book"),
    T("ปากกา", "pakka", "笔", "pen"),
    T("คอมพิวเตอร์", "khomphiutoe", "电脑", "computer"),
    T("งาน", "ngan", "工作", "job"),
    T("สำนักงาน", "samnakngan", "办公室", "office"),
    T("เรียน", "rian", "学习", "to learn"),
    T("ทำงาน", "thamngan", "上班", "to work"),
]

TH_UNITS[15] = [
    T("รถ", "rot", "汽车", "car"), T("รถบัส", "rotbat", "公交车", "bus"),
    T("รถไฟ", "rotfai", "火车", "train"),
    T("เครื่องบิน", "khueangbin", "飞机", "airplane"),
    T("จักรยาน", "jakkayan", "自行车", "bicycle"), T("ตั๋ว", "tua", "票", "ticket"),
    T("ถนน", "thanon", "路", "road"), T("สถานี", "sathani", "车站", "station"),
    T("ไป", "pai", "去", "to go"), T("ไกล", "klai", "远", "far"),
]

TH_UNITS[16] = [
    T("อากาศ", "akat", "天气", "weather"), T("ฝน", "fon", "雨", "rain"),
    T("หิมะ", "hima", "雪", "snow"), T("ลม", "lom", "风", "wind"),
    T("ร้อน", "ron", "热", "hot"), T("หนาว", "nao", "冷", "cold"),
    T("ฤดูใบไม้ผลิ", "ruedu baimai phli", "春天", "spring"),
    T("ฤดูร้อน", "ruedu ron", "夏天", "summer"),
    T("ฤดูใบไม้ร่วง", "ruedu baimai ruang", "秋天", "autumn"),
    T("ฤดูหนาว", "ruedu nao", "冬天", "winter"),
]

TH_UNITS[17] = [
    T("มีความสุข", "mi khwam suk", "高兴", "happy"),
    T("เศร้า", "sao", "难过", "sad"), T("เหนื่อย", "nueai", "累", "tired"),
    T("โกรธ", "krot", "生气", "angry"), T("กลัว", "klua", "害怕", "afraid"),
    T("ความรัก", "khwam rak", "爱", "love"), T("ชอบ", "chop", "喜欢", "to like"),
    T("หัวเราะ", "hua ro", "笑", "to laugh"),
    T("ร้องไห้", "rong hai", "哭", "to cry"),
    T("รู้สึก", "ru sue", "感觉", "to feel"),
]

TH_UNITS[18] = [
    T("กิน", "kin", "吃", "to eat"), T("ดื่ม", "duem", "喝", "to drink"),
    T("นอน", "non", "睡觉", "to sleep"), T("พูด", "phut", "说", "to speak"),
    T("ฟัง", "fang", "听", "to listen"), T("ดู", "du", "看", "to see"),
    T("เดิน", "doen", "走", "to walk"), T("วิ่ง", "wing", "跑", "to run"),
    T("เขียน", "khian", "写", "to write"), T("อ่าน", "an", "读", "to read"),
]

TH_UNITS[19] = [
    T("ใหญ่", "yai", "大", "big"), T("เล็ก", "lek", "小", "small"),
    T("ดี", "di", "好", "good"), T("แย่", "yae", "坏", "bad"),
    T("ใหม่", "mai", "新", "new"), T("เก่า", "kao", "旧", "old"),
    T("เร็ว", "reo", "快", "fast"), T("ช้า", "cha", "慢", "slow"),
    T("สวย", "suai", "美", "beautiful"), T("ง่าย", "ngai", "容易", "easy"),
]

TH_UNITS[20] = [
    T("สบายดีไหม", "sabai di mai", "你好吗？", "how are you?"),
    T("สบายดี", "sabai di", "我很好", "I'm fine"),
    T("นี่คืออะไร", "ni khue arai", "这是什么？", "what is this?"),
    T("ห้องน้ำอยู่ที่ไหน", "hongnam yu thinai", "洗手间在哪里？", "where is the toilet?"),
    T("เท่าไหร่", "thaorai", "多少钱？", "how much is it?"),
    T("ไม่เข้าใจ", "mai khaochai", "我不明白", "I don't understand"),
    T("พูดช้าๆ", "phut cha cha", "请说慢一点", "please speak slowly"),
    T("เจอกันพรุ่งนี้", "choe kan phrungni", "明天见", "see you tomorrow"),
    T("ช่วยฉันได้ไหม", "chuai chan dai mai", "你能帮我吗？", "can you help me?"),
    T("ฉันชอบเรียนภาษา", "chan chop rian phasa", "我喜欢学语言", "I love learning languages"),
]


# ===== 世界语 20 单元 =====
EO_UNITS = {}

EO_UNITS[3] = [
    E("unu", "ˈunu", "一", "one"), E("du", "du", "二", "two"),
    E("tri", "tri", "三", "three"), E("kvar", "kvar", "四", "four"),
    E("kvin", "kvin", "五", "five"), E("ses", "ses", "六", "six"),
    E("sep", "sep", "七", "seven"), E("ok", "ok", "八", "eight"),
    E("naŭ", "naw", "九", "nine"), E("dek", "dek", "十", "ten"),
]

EO_UNITS[4] = [
    E("saluton", "saˈluton", "你好", "hello"),
    E("dankon", "ˈdankon", "谢谢", "thank you"),
    E("bonan matenon", "ˈbonan maˈtenon", "早上好", "good morning"),
    E("bonan vesperon", "ˈbonan vesˈperon", "晚上好", "good evening"),
    E("ĝis revido", "dʒis reˈvido", "再见", "goodbye"),
    E("jes", "jes", "是", "yes"), E("ne", "ne", "不", "no"),
    E("pardonon", "parˈdonon", "对不起", "sorry"),
    E("bonvolu", "bonˈvolu", "请", "please"),
    E("ne gravas", "ne ˈɡravas", "没关系", "it's okay"),
]

EO_UNITS[5] = [
    E("mi", "mi", "我", "I"), E("vi", "vi", "你", "you"),
    E("li", "li", "他", "he"), E("ŝi", "ʃi", "她", "she"),
    E("ni", "ni", "我们", "we"), E("ili", "ˈili", "他们", "they"),
    E("mia", "ˈmia", "我的", "my"), E("nomo", "ˈnomo", "名字", "name"),
    E("Kiel vi nomiĝas?", "kiel vi noˈmidʒas", "你叫什么名字？", "what's your name?"),
    E("agrable", "aˈɡrable", "很高兴", "nice (to meet)"),
]

EO_UNITS[6] = [
    E("patrino", "paˈtrino", "妈妈", "mother"),
    E("patro", "ˈpatro", "爸爸", "father"),
    E("familio", "famiˈlio", "家庭", "family"),
    E("amiko", "aˈmiko", "朋友", "friend"),
    E("frato", "ˈfrato", "兄弟", "brother"),
    E("fratino", "fraˈtino", "姐妹", "sister"),
    E("filo", "ˈfilo", "儿子", "son"), E("filino", "fiˈlino", "女儿", "daughter"),
    E("infano", "inˈfano", "孩子", "child"),
    E("gepatroj", "ɡeˈpatroj", "父母", "parents"),
]

EO_UNITS[7] = [
    E("akvo", "ˈakvo", "水", "water"), E("pano", "ˈpano", "面包", "bread"),
    E("rizo", "ˈrizo", "米饭", "rice"), E("viando", "viˈando", "肉", "meat"),
    E("fiŝo", "ˈfiʃo", "鱼", "fish"), E("ovo", "ˈovo", "鸡蛋", "egg"),
    E("lakto", "ˈlakto", "牛奶", "milk"), E("teo", "ˈteo", "茶", "tea"),
    E("kafo", "ˈkafo", "咖啡", "coffee"), E("frukto", "ˈfrukto", "水果", "fruit"),
]

EO_UNITS[8] = [
    E("ruĝa", "ˈrudʒa", "红色", "red"), E("blua", "ˈblua", "蓝色", "blue"),
    E("verda", "ˈverda", "绿色", "green"), E("flava", "ˈflava", "黄色", "yellow"),
    E("nigra", "ˈniɡra", "黑色", "black"), E("blanka", "ˈblanka", "白色", "white"),
    E("rondo", "ˈrondo", "圆形", "circle"),
    E("kvadrato", "kvaˈdrato", "方形", "square"),
    E("stelo", "ˈstelo", "星", "star"), E("koro", "ˈkoro", "心", "heart"),
]

EO_UNITS[9] = [
    E("hodiaŭ", "hoˈdiaw", "今天", "today"),
    E("morgaŭ", "ˈmorɡaw", "明天", "tomorrow"),
    E("hieraŭ", "hiˈeraw", "昨天", "yesterday"),
    E("nun", "nun", "现在", "now"), E("horo", "ˈhoro", "小时", "hour"),
    E("minuto", "miˈnuto", "分钟", "minute"), E("tago", "ˈtaɡo", "天", "day"),
    E("semajno", "seˈmajno", "星期", "week"), E("monato", "moˈnato", "月", "month"),
    E("jaro", "ˈjaro", "年", "year"),
]

EO_UNITS[10] = [
    E("hundo", "ˈhundo", "狗", "dog"), E("kato", "ˈkato", "猫", "cat"),
    E("birdo", "ˈbirdo", "鸟", "bird"), E("ĉevalo", "tʃeˈvalo", "马", "horse"),
    E("bovo", "ˈbovo", "牛", "cow"), E("arbo", "ˈarbo", "树", "tree"),
    E("floro", "ˈfloro", "花", "flower"), E("suno", "ˈsuno", "太阳", "sun"),
    E("luno", "ˈluno", "月亮", "moon"), E("monto", "ˈmonto", "山", "mountain"),
]

EO_UNITS[11] = [
    E("kapo", "ˈkapo", "头", "head"), E("okulo", "oˈkulo", "眼睛", "eye"),
    E("orelo", "oˈrelo", "耳朵", "ear"), E("nazo", "ˈnazo", "鼻子", "nose"),
    E("buŝo", "ˈbuʃo", "嘴", "mouth"), E("mano", "ˈmano", "手", "hand"),
    E("piedo", "piˈedo", "脚", "foot"),
    E("kuracisto", "kuraˈtsisto", "医生", "doctor"),
    E("sana", "ˈsana", "健康", "healthy"),
    E("malsana", "malˈsana", "生病", "sick"),
]

EO_UNITS[12] = [
    E("vesto", "ˈvesto", "衣服", "clothes"),
    E("ĉemizo", "tʃeˈmizo", "衬衫", "shirt"), E("ŝuo", "ˈʃuo", "鞋", "shoe"),
    E("ĉapelo", "tʃaˈpelo", "帽子", "hat"), E("sako", "ˈsako", "包", "bag"),
    E("mono", "ˈmono", "钱", "money"), E("prezo", "ˈprezo", "价格", "price"),
    E("malmultekosta", "malmulteˈkosta", "便宜", "cheap"),
    E("multekosta", "multeˈkosta", "贵", "expensive"),
    E("aĉeti", "aˈtʃeti", "买", "to buy"),
]

EO_UNITS[13] = [
    E("domo", "ˈdomo", "房子", "house"), E("ĉambro", "ˈtʃambro", "房间", "room"),
    E("pordo", "ˈpordo", "门", "door"), E("fenestro", "feˈnestro", "窗户", "window"),
    E("tablo", "ˈtablo", "桌子", "table"), E("seĝo", "ˈsedʒo", "椅子", "chair"),
    E("lito", "ˈlito", "床", "bed"), E("kuirejo", "kuiˈrejo", "厨房", "kitchen"),
    E("banĉambro", "banˈtʃambro", "卫生间", "bathroom"),
    E("ŝlosilo", "ʃloˈsilo", "钥匙", "key"),
]

EO_UNITS[14] = [
    E("lernejo", "lerˈnejo", "学校", "school"),
    E("instruisto", "instruˈisto", "老师", "teacher"),
    E("studento", "stuˈdento", "学生", "student"),
    E("libro", "ˈlibro", "书", "book"), E("plumo", "ˈplumo", "笔", "pen"),
    E("komputilo", "kompuˈtilo", "电脑", "computer"),
    E("laboro", "laˈboro", "工作", "job"), E("oficejo", "ofiˈtsejo", "办公室", "office"),
    E("lerni", "ˈlerni", "学习", "to learn"),
    E("labori", "laˈbori", "上班", "to work"),
]

EO_UNITS[15] = [
    E("aŭto", "ˈawto", "汽车", "car"), E("buso", "ˈbuso", "公交车", "bus"),
    E("trajno", "ˈtrajno", "火车", "train"),
    E("aviadilo", "aviaˈdilo", "飞机", "airplane"),
    E("biciklo", "biˈtsiklo", "自行车", "bicycle"),
    E("bileto", "biˈleto", "票", "ticket"),
    E("strato", "ˈstrato", "路", "street"),
    E("stacidomo", "statsiˈdomo", "车站", "station"),
    E("iri", "ˈiri", "去", "to go"), E("malproksima", "malprokˈsima", "远", "far"),
]

EO_UNITS[16] = [
    E("vetero", "veˈtero", "天气", "weather"), E("pluvo", "ˈpluvo", "雨", "rain"),
    E("neĝo", "ˈnedʒo", "雪", "snow"), E("vento", "ˈvento", "风", "wind"),
    E("varma", "ˈvarma", "热", "hot"), E("malvarma", "malˈvarma", "冷", "cold"),
    E("printempo", "prinˈtempo", "春天", "spring"),
    E("somero", "soˈmero", "夏天", "summer"),
    E("aŭtuno", "awˈtuno", "秋天", "autumn"),
    E("vintro", "ˈvintro", "冬天", "winter"),
]

EO_UNITS[17] = [
    E("feliĉa", "feˈlitʃa", "高兴", "happy"),
    E("malĝoja", "malˈdʒoja", "难过", "sad"),
    E("laca", "ˈlatsa", "累", "tired"), E("kolera", "koˈlera", "生气", "angry"),
    E("timema", "tiˈmema", "害怕", "afraid"), E("amo", "ˈamo", "爱", "love"),
    E("ŝati", "ˈʃati", "喜欢", "to like"), E("ridi", "ˈridi", "笑", "to laugh"),
    E("plori", "ˈplori", "哭", "to cry"), E("senti", "ˈsenti", "感觉", "to feel"),
]

EO_UNITS[18] = [
    E("manĝi", "ˈmandʒi", "吃", "to eat"), E("trinki", "ˈtrinki", "喝", "to drink"),
    E("dormi", "ˈdormi", "睡觉", "to sleep"), E("paroli", "paˈroli", "说", "to speak"),
    E("aŭskulti", "awsˈkulti", "听", "to listen"), E("vidi", "ˈvidi", "看", "to see"),
    E("promeni", "proˈmeni", "走", "to walk"), E("kuri", "ˈkuri", "跑", "to run"),
    E("skribi", "ˈskribi", "写", "to write"), E("legi", "ˈleɡi", "读", "to read"),
]

EO_UNITS[19] = [
    E("granda", "ˈɡranda", "大", "big"), E("malgranda", "malˈɡranda", "小", "small"),
    E("bona", "ˈbona", "好", "good"), E("malbona", "malˈbona", "坏", "bad"),
    E("nova", "ˈnova", "新", "new"), E("malnova", "malˈnova", "旧", "old"),
    E("rapida", "raˈpida", "快", "fast"),
    E("malrapida", "malraˈpida", "慢", "slow"),
    E("bela", "ˈbela", "美", "beautiful"), E("facila", "faˈtsila", "容易", "easy"),
]

EO_UNITS[20] = [
    E("Kiel vi fartas?", "kiel vi ˈfartas", "你好吗？", "how are you?"),
    E("Mi fartas bone", "mi ˈfartas ˈbone", "我很好", "I'm fine"),
    E("Kio estas ĉi tio?", "ˈkio ˈestas tʃi ˈtio", "这是什么？", "what is this?"),
    E("Kie estas la necesejo?", "ˈkie ˈestas la netseˈsejo", "洗手间在哪里？", "where is the toilet?"),
    E("Kiom kostas?", "ˈkiom ˈkostas", "多少钱？", "how much is it?"),
    E("Mi ne komprenas", "mi ne komˈprenas", "我不明白", "I don't understand"),
    E("Bonvolu paroli pli malrapide", "bonˈvolu paˈroli pli malraˈpide", "请说慢一点", "please speak slowly"),
    E("Ĝis morgaŭ", "dʒis ˈmorɡaw", "明天见", "see you tomorrow"),
    E("Ĉu vi povas helpi min?", "tʃu vi ˈpovas ˈhelpi min", "你能帮我吗？", "can you help me?"),
    E("Mi ŝatas lerni lingvojn", "mi ˈʃatas ˈlerni ˈlinɡvojn", "我喜欢学语言", "I love learning languages"),
]


# ===== 阿伊努语：活动语言，10 单元，只教常用说法 =====
AIN_UNITS = {}

AIN_UNITS[3] = [
    A("シネ", "sine", "一", "one"), A("ト゚", "tup", "二", "two"),
    A("レ", "re", "三", "three"), A("イネ", "ine", "四", "four"),
    A("アシㇰネ", "ashikne", "五", "five", sp="アシㇰネ"),
    A("イワン", "iwan", "六", "six"), A("アラワン", "arawan", "七", "seven"),
    A("ト゚ペサン", "tupesan", "八", "eight"),
    A("シネペサン", "sinepesan", "九", "nine"), A("ワン", "wan", "十", "ten"),
]

AIN_UNITS[4] = [
    A("イランカラプテ", "irankarapte", "你好", "hello"),
    A("イヤイライケレ", "iyairaykere", "谢谢", "thank you"),
    A("イワンケ", "iwanke", "精神好、健康", "to be well"),
    A("エー", "e", "是", "yes"), A("ソモ", "somo", "不", "no"),
    A("ヤ", "ya", "吗（疑问）", "question particle"),
    A("ピㇼカ", "pirka", "好、美", "good, beautiful"),
    A("ウェン", "wen", "坏", "bad"),
    A("オンネ", "onne", "老、上了年纪", "old"),
    A("ポン", "pon", "小", "small"),
]

AIN_UNITS[5] = [
    A("ハポ", "hapo", "妈妈", "mother"), A("ミチ", "mici", "爸爸", "father"),
    A("ポ", "po", "孩子", "child"), A("ヘカチ", "hekachi", "男孩", "boy"),
    A("マッ", "mat", "女孩", "girl"), A("アイヌ", "aynu", "人（阿伊努人）", "human / Ainu"),
    A("クル", "kur", "人", "person"), A("オッカヨ", "okkayo", "男人", "man"),
    A("メノコ", "menoko", "女人", "woman"), A("カムイ", "kamuy", "神、熊", "god / bear"),
]

AIN_UNITS[6] = [
    A("ワッカ", "wakka", "水", "water"), A("アマㇺ", "amam", "米、饭", "rice"),
    A("チェㇷ゚", "chep", "鱼", "fish"), A("アペ", "ape", "火", "fire"),
    A("イペ", "ipe", "吃", "to eat"), A("ク", "ku", "喝", "to drink"),
    A("カㇻ", "kar", "做、造", "to make"),
    A("ニ", "ni", "木头、柴", "tree, wood"), A("ト", "to", "湖", "lake"),
    A("モシㇼ", "mosir", "大地、国土", "land"),
]

AIN_UNITS[7] = [
    A("セタ", "seta", "狗", "dog"), A("ユㇰ", "yuk", "鹿", "deer"),
    A("チロンヌㇷ゚", "chironnup", "狐狸", "fox"),
    A("イセポ", "isepo", "兔子", "rabbit"),
    A("モユㇰ", "moyuk", "狸", "raccoon dog"),
    A("ペッ", "pet", "河", "river"), A("ヌプリ", "nupuri", "山", "mountain"),
    A("アトイ", "atuy", "海", "sea"), A("チュㇷ゚", "chup", "太阳、日", "sun"),
    A("クンネ", "kunne", "黑、夜", "black, night"),
]

AIN_UNITS[8] = [
    A("サㇷ゚", "sap", "头", "head"), A("シㇰ", "sik", "眼睛", "eye"),
    A("キサㇻ", "kisar", "耳朵", "ear"), A("エツ", "etus", "鼻子", "nose"),
    A("チャㇻ", "char", "嘴", "mouth"), A("テㇰ", "tek", "手", "hand"),
    A("ケㇺ", "kem", "脚", "foot"), A("ホニ", "honi", "肚子", "belly"),
]

AIN_UNITS[9] = [
    A("アㇻパ", "arpa", "去", "to go"), A("エㇰ", "ek", "来", "to come"),
    A("モコㇻ", "mokor", "睡", "to sleep"), A("イタㇰ", "itak", "说话", "to speak"),
    A("ヌ", "nu", "听", "to hear"), A("アㇷ゚カㇱ", "apkas", "走", "to walk"),
    A("ネ", "ne", "是（判断）", "to be"),
]

AIN_UNITS[10] = [
    A("クアニ", "kuani", "我", "I"), A("エアニ", "eani", "你", "you"),
    A("タン", "tan", "这", "this"), A("ネア", "nea", "那", "that"),
    A("タンタ", "tanta", "这里", "here"), A("エトㇰ", "etok", "前面、先", "ahead"),
    A("イワンケ ヤ", "iwanke ya", "你好吗？", "how are you?"),
    A("ソモ ピㇼカ", "somo pirka", "不太好", "not good"),
]

SIDE_LANGS = {"th": TH_SYMBOLS, "eo": EO_SYMBOLS, "ain": AIN_SYMBOLS}
SIDE_UNITS = {"th": TH_UNITS, "eo": EO_UNITS, "ain": AIN_UNITS}

if __name__ == "__main__":
    for name, table in (("th", TH_UNITS), ("eo", EO_UNITS), ("ain", AIN_UNITS)):
        units = sorted(table)
        n = sum(len(table[u]) for u in units)
        print("%-4s %d 单元 %d 词条 -> %s" % (name, len(units), n, units))
