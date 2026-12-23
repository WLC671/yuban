# -*- coding: utf-8 -*-
"""3.1 追加语言 A 组（10 门）：冰岛语、法罗语、威尔士语、爱尔兰语、苏格兰盖尔语、
巴斯克语、加泰罗尼亚语、加利西亚语、斯洛文尼亚语、立陶宛语。

格式："f|p|zh|en" 用 ; 分隔；u1/u2 为文字单元（f|p），u3-u6 为
数字 / 问候 / 家庭 / 食物 四个实用单元。ladder 为该语言 6 级语法阶梯（中文, 英文）。
"""

SPECS_A = [
    ("is", "Íslenska", "Icelandic", "冰岛语", "Í", "is-IS"),
    ("fo", "Føroyskt", "Faroese", "法罗语", "F", "fo-FO"),
    ("cy", "Cymraeg", "Welsh", "威尔士语", "C", "cy-GB"),
    ("ga", "Gaeilge", "Irish", "爱尔兰语", "G", "ga-IE"),
    ("gd", "Gàidhlig", "Scottish Gaelic", "苏格兰盖尔语", "G", "gd-GB"),
    ("eu", "Euskara", "Basque", "巴斯克语", "E", "eu-ES"),
    ("ca", "Català", "Catalan", "加泰罗尼亚语", "C", "ca-ES"),
    ("gl", "Galego", "Galician", "加利西亚语", "G", "gl-ES"),
    ("sl", "Slovenščina", "Slovenian", "斯洛文尼亚语", "S", "sl-SI"),
    ("lt", "Lietuvių", "Lithuanian", "立陶宛语", "L", "lt-LT"),
]

DATA_A = {}

DATA_A["is"] = {
    "u1": "a|a; á|á; b|b; d|d; ð|ð; e|e; é|é; f|f; g|g; h|h; i|i; í|í; j|j",
    "u2": "k|k; l|l; m|m; n|n; o|o; ó|ó; p|p; r|r; s|s; t|t; ú|ú; v|v; þ|þ; æ|æ",
    "u3": "einn|einn|一|one; tveir|tveir|二|two; þrír|þrír|三|three; fjórir|fjórir|四|four; fimm|fimm|五|five; sex|sex|六|six; sjö|sjö|七|seven; átta|átta|八|eight; níu|níu|九|nine; tíu|tíu|十|ten",
    "u4": "halló|halló|你好|hello; góðan daginn|góðan daginn|早上好|good morning; takk|takk|谢谢|thank you; já|já|是|yes; nei|nei|不|no; fyrirgefðu|fyrirgefðu|对不起|sorry; bless|bless|再见|goodbye; hvað segirðu?|hvað segirðu|你好吗？|how are you?",
    "u5": "mamma|mamma|妈妈|mother; pabbi|pabbi|爸爸|father; bróðir|bróðir|哥哥|brother; systir|systir|姐姐|sister; sonur|sonur|儿子|son; dóttir|dóttir|女儿|daughter; barn|barn|孩子|child; vinur|vinur|朋友|friend; fjölskylda|fjölskylda|家庭|family",
    "u6": "vatn|vatn|水|water; hrísgrjón|hrísgrjón|米饭|rice; mjólk|mjólk|牛奶|milk; te|te|茶|tea; ávöxtur|ávöxtur|水果|fruit; kjöt|kjöt|肉|meat; fiskur|fiskur|鱼|fish; egg|egg|鸡蛋|egg; brauð|brauð|面包|bread",
    "ladder": [
        ("冰岛语基本语序是「主语＋动词＋宾语」，动词随主语的数和人称变化：Ég tala íslensku. 我说冰岛语。",
         "Icelandic word order is subject + verb + object. The verb changes with the number and person of the subject."),
        ("名词有主格、宾格、与格、属格四种格，词尾随格变化：hestur（主格） / hesti（与格）。",
         "Nouns have four cases — nominative, accusative, dative, genitive — shown by endings: hestur / hesti."),
        ("否定用 ekki 放在动词后：Ég tala ekki íslensku. 我不说冰岛语。",
         "Negate by placing ekki after the verb: Ég tala ekki íslensku."),
        ("一般疑问句只改语序、动词提前，句末用问号：Talar þú íslensku? 你说冰岛语吗？",
         "Yes-no questions move the verb to the front without adding a question word."),
        ("定指概念常靠冠词后缀表达：hesturinn 那匹马；不定冠词 einn 放在名词前。",
         "Definiteness is usually marked by an article suffix: hesturinn 'the horse'."),
        ("形容词要跟名词在性、数、格上一致：góður maður（阳性） / gott barn（中性）。",
         "Adjectives agree with the noun in gender, number and case: góður maður, gott barn."),
    ],
}

DATA_A["fo"] = {
    "u1": "a|a; á|á; b|b; d|d; ð|ð; e|e; f|f; g|g; h|h; i|i; í|í; j|j; k|k",
    "u2": "l|l; m|m; n|n; o|o; ó|ó; p|p; r|r; s|s; t|t; u|u; ú|ú; v|v; ø|ø",
    "u3": "ein|ein|一|one; tveir|tveir|二|two; tríggir|tríggir|三|three; fýra|fýra|四|four; fimm|fimm|五|five; seks|seks|六|six; sjey|sjey|七|seven; átta|átta|八|eight; níggju|níggju|九|nine; tíggju|tíggju|十|ten",
    "u4": "halló|halló|你好|hello; góðan dag|góðan dag|早上好|good morning; takk|takk|谢谢|thank you; ja|ja|是|yes; nei|nei|不|no; orsaka|orsaka|对不起|sorry; farvæl|farvæl|再见|goodbye; hvussu hevur tú tað?|hvussu hevur tú tað|你好吗？|how are you?",
    "u5": "mamma|mamma|妈妈|mother; pabbi|pabbi|爸爸|father; bróðir|bróðir|哥哥|brother; systir|systir|姐姐|sister; sonur|sonur|儿子|son; dóttir|dóttir|女儿|daughter; barn|barn|孩子|child; vinur|vinur|朋友|friend; familja|familja|家庭|family",
    "u6": "vatn|vatn|水|water; rís|rís|米饭|rice; mjólk|mjólk|牛奶|milk; te|te|茶|tea; frukt|frukt|水果|fruit; kjøt|kjøt|肉|meat; fiskur|fiskur|鱼|fish; egg|egg|鸡蛋|egg; breyð|breyð|面包|bread",
    "ladder": [
        ("法罗语语序是「主语＋动词＋宾语」，动词按人称变位：Eg drekki vatn. 我喝水。",
         "Faroese word order is subject + verb + object; verbs are conjugated for person: Eg drekki vatn."),
        ("名词分阳、阴、中性，并有主格、宾格、与格、属格：ein bók（阴） / ein bátur（阳）。",
         "Nouns have masculine, feminine and neuter gender and four cases: ein bók, ein bátur."),
        ("否定词 ikki 放在动词后：Eg drekki ikki kaffi. 我不喝咖啡。",
         "Put ikki after the verb to negate: Eg drekki ikki kaffi."),
        ("疑问句把动词提到主语前：Drekki tú vatn? 你喝水吗？",
         "Form questions by moving the verb before the subject: Drekki tú vatn?"),
        ("定指用后置冠词 -in / -ið / -ni：bókin 那本书；形容词要随名词变格。",
         "Definiteness uses a suffixed article (-in, -ið); adjectives agree in gender, number and case."),
        ("属格放在被修饰词之后，也可用 hjá 表示所属：bókin hjá mær 我的书。",
         "Possession can follow the head noun or use hjá: bókin hjá mær."),
    ],
}

DATA_A["cy"] = {
    "u1": "a|a; b|b; c|c; ch|ch; d|d; dd|dd; e|e; f|f; ff|ff; g|g; ng|ng; h|h; i|i",
    "u2": "l|l; ll|ll; m|m; n|n; o|o; p|p; ph|ph; r|r; rh|rh; s|s; t|t; th|th; w|w",
    "u3": "un|un|一|one; dau|dau|二|two; tri|tri|三|three; pedwar|pedwar|四|four; pump|pump|五|five; chwech|chwech|六|six; saith|saith|七|seven; wyth|wyth|八|eight; naw|naw|九|nine; deg|deg|十|ten",
    "u4": "helo|helo|你好|hello; bore da|bore da|早上好|good morning; diolch|diolch|谢谢|thank you; ie|ie|是|yes; na|na|不|no; mae'n ddrwg gen i|mae'n ddrwg gen i|对不起|sorry; hwyl fawr|hwyl fawr|再见|goodbye; sut wyt ti?|sut wyt ti|你好吗？|how are you?",
    "u5": "mam|mam|妈妈|mother; tad|tad|爸爸|father; brawd|brawd|哥哥|brother; chwaer|chwaer|姐姐|sister; mab|mab|儿子|son; merch|merch|女儿|daughter; plentyn|plentyn|孩子|child; ffrind|ffrind|朋友|friend; teulu|teulu|家庭|family",
    "u6": "dŵr|dŵr|水|water; reis|reis|米饭|rice; llaeth|llaeth|牛奶|milk; te|te|茶|tea; ffrwyth|ffrwyth|水果|fruit; cig|cig|肉|meat; pysgodyn|pysgodyn|鱼|fish; wy|wy|鸡蛋|egg; bara|bara|面包|bread",
    "ladder": [
        ("威尔士语基本语序是「动词＋主语＋宾语」：Dw i'n yfed dŵr. 我喝水。",
         "Welsh basic order is verb + subject + object: Dw i'n yfed dŵr."),
        ("动词用「bod（是/在）的变位 + yn + 动词名词」表达现在时：Dw i'n dysgu. 我在学习。",
         "Present tense uses a form of bod + yn + verbal noun: Dw i'n dysgu."),
        ("否定现在时用 dw i ddim yn：Dw i ddim yn yfed. 我不喝。",
         "Negate the present with ddim: Dw i ddim yn yfed."),
        ("疑问句把 bod 的变位提到句首：Wyt ti'n yfed? 你在喝吗？",
         "Yes-no questions put the verb at the front: Wyt ti'n yfed?"),
        ("名词有阴、阳性，形容词一般放在名词后并随性、数变化：y bara bach / y ferch fach。",
         "Nouns have masculine and feminine gender; adjectives normally follow the noun and agree in gender and number."),
        ("领属用「人称代词 + 所属结构 + o」：fy llyfr i 我的书，dy lyfr di 你的书。",
         "Possession uses a pronoun plus o: fy llyfr i, dy lyfr di."),
    ],
}

DATA_A["ga"] = {
    "u1": "a|a; b|b; c|c; d|d; e|e; f|f; g|g; h|h; i|i; l|l; m|m; n|n; o|o",
    "u2": "p|p; r|r; s|s; t|t; u|u; á|á; é|é; í|í; ó|ó; ú|ú; bh|bh; ch|ch; gh|gh",
    "u3": "aon|aon|一|one; dó|dó|二|two; trí|trí|三|three; ceathair|ceathair|四|four; cúig|cúig|五|five; sé|sé|六|six; seacht|seacht|七|seven; ocht|ocht|八|eight; naoi|naoi|九|nine; deich|deich|十|ten",
    "u4": "dia duit|dia duit|你好|hello; maidin mhaith|maidin mhaith|早上好|good morning; go raibh maith agat|go raibh maith agat|谢谢|thank you; tá|tá|是|yes; níl|níl|不|no; tá brón orm|tá brón orm|对不起|sorry; slán|slán|再见|goodbye; conas atá tú?|conas atá tú|你好吗？|how are you?",
    "u5": "máthair|máthair|妈妈|mother; athair|athair|爸爸|father; deartháir|deartháir|哥哥/弟弟|brother; deirfiúr|deirfiúr|姐姐/妹妹|sister; mac|mac|儿子|son; iníon|iníon|女儿|daughter; páiste|páiste|孩子|child; cara|cara|朋友|friend; teaghlach|teaghlach|家庭|family",
    "u6": "uisce|uisce|水|water; rís|rís|米饭|rice; bainne|bainne|牛奶|milk; tae|tae|茶|tea; toradh|toradh|水果|fruit; feoil|feoil|肉|meat; iasc|iasc|鱼|fish; ubh|ubh|鸡蛋|egg; arán|arán|面包|bread",
    "ladder": [
        ("爱尔兰语基本语序是「动词＋主语＋宾语」，动词在句首：Ólann sé uisce. 他喝水。",
         "Irish word order is verb + subject + object; the verb comes first: Ólann sé uisce."),
        ("「是/在」用 bí：tá mé（我在/我是），否定用 níl，疑问用 an bhfuil?",
         "The verb bí means 'to be': tá mé; negative níl; question an bhfuil?"),
        ("许多常用时态用「ag + 动词名词」表示进行：Tá mé ag ól. 我在喝。",
         "The progressive uses ag + verbal noun: Tá mé ag ól."),
        ("名词有两种格，并在定冠词后可能发生词首辅音变化（séimhiú 弱化、urú 鼻音化）：an fear / an fhir。",
         "Nouns have two cases and initial consonant mutations after the article: an fear, an fhir."),
        ("介词与代词合并成一个词：agam 在我身上，agat 在你身上，leis 和他一起。",
         "Prepositions fuse with pronouns: agam, agat, leis."),
        ("疑问句在动词前加 an / an bhfuil，特殊疑问句用 cé / cad / cathain 开头。",
         "Yes-no questions add an before the verb; question words like cé, cad, cathain come first."),
    ],
}

DATA_A["gd"] = {
    "u1": "a|a; b|b; c|c; d|d; e|e; f|f; g|g; h|h; i|i; l|l; m|m; n|n; o|o",
    "u2": "p|p; r|r; s|s; t|t; u|u; à|à; è|è; ì|ì; ò|ò; ù|ù; bh|bh; ch|ch; gh|gh",
    "u3": "aon|aon|一|one; dhà|dhà|二|two; trì|trì|三|three; ceithir|ceithir|四|four; còig|còig|五|five; sia|sia|六|six; seachd|seachd|七|seven; ochd|ochd|八|eight; naoi|naoi|九|nine; deich|deich|十|ten",
    "u4": "halò|halò|你好|hello; madainn mhath|madainn mhath|早上好|good morning; tapadh leat|tapadh leat|谢谢|thank you; tha|tha|是|yes; chan eil|chan eil|不|no; tha mi duilich|tha mi duilich|对不起|sorry; mar sin leat|mar sin leat|再见|goodbye; ciamar a tha thu?|ciamar a tha thu|你好吗？|how are you?",
    "u5": "màthair|màthair|妈妈|mother; athair|athair|爸爸|father; bràthair|bràthair|哥哥/弟弟|brother; piuthar|piuthar|姐姐/妹妹|sister; mac|mac|儿子|son; nighean|nighean|女儿|daughter; pàiste|pàiste|孩子|child; caraid|caraid|朋友|friend; teaghlach|teaghlach|家庭|family",
    "u6": "uisge|uisge|水|water; rus|rus|米饭|rice; bainne|bainne|牛奶|milk; tì|tì|茶|tea; meas|meas|水果|fruit; feòil|feòil|肉|meat; iasg|iasg|鱼|fish; ugh|ugh|鸡蛋|egg; aran|aran|面包|bread",
    "ladder": [
        ("苏格兰盖尔语基本语序是「动词＋主语＋宾语」，动词在句首：Dh'òl e uisge. 他喝水。",
         "Scottish Gaelic word order is verb + subject + object; the verb comes first."),
        ("「是/在」用 bi 的现在时 tha（肯定） / chan eil（否定） / bheil（疑问）。",
         "The verb 'to be' is tha (positive), chan eil (negative), bheil (question)."),
        ("名词有主格与属格，阳性和阴性会影响冠词与形容词：an duine / na h-ùbhlan。",
         "Nouns have nominative and genitive forms; gender affects the article and adjective."),
        ("形容词多放在名词后，且要随名词的性、数变化：taigh mòr 大房子。",
         "Adjectives usually follow the noun and agree in gender and number."),
        ("属格放在被修饰词后，或用人称所有格：mo thaigh 我的房子，do thaigh 你的房子。",
         "Possession follows the head noun or uses possessive pronouns: mo thaigh, do thaigh."),
        ("疑问句把动词提到主语前并触发词首变化：An robh thu? 你在吗？",
         "Questions move the verb to the front and cause initial mutations: An robh thu?"),
    ],
}

DATA_A["eu"] = {
    "u1": "a|a; b|b; d|d; e|e; f|f; g|g; h|h; i|i; j|j; k|k; l|l; m|m; n|n",
    "u2": "ñ|ñ; o|o; p|p; r|r; s|s; t|t; u|u; x|x; z|z; tx|tx; tz|tz; ts|ts; ll|ll",
    "u3": "bat|bat|一|one; bi|bi|二|two; hiru|hiru|三|three; lau|lau|四|four; bost|bost|五|five; sei|sei|六|six; zazpi|zazpi|七|seven; zortzi|zortzi|八|eight; bederatzi|bederatzi|九|nine; hamar|hamar|十|ten",
    "u4": "kaixo|kaixo|你好|hello; egun on|egun on|早上好|good morning; eskerrik asko|eskerrik asko|谢谢|thank you; bai|bai|是|yes; ez|ez|不|no; barkatu|barkatu|对不起|sorry; agur|agur|再见|goodbye; zer moduz?|zer moduz|你好吗？|how are you?",
    "u5": "ama|ama|妈妈|mother; aita|aita|爸爸|father; anaia|anaia|哥哥/弟弟|brother; arreba|arreba|姐姐/妹妹|sister; semea|semea|儿子|son; alaba|alaba|女儿|daughter; haurra|haurra|孩子|child; laguna|laguna|朋友|friend; familia|familia|家庭|family",
    "u6": "ura|ura|水|water; arroza|arroza|米饭|rice; esnea|esnea|牛奶|milk; tea|tea|茶|tea; fruta|fruta|水果|fruit; haragia|haragia|肉|meat; arraina|arraina|鱼|fish; arrautza|arrautza|鸡蛋|egg; ogia|ogia|面包|bread",
    "ladder": [
        ("巴斯克语基本语序是「主语＋宾语＋动词」，助动词跟在主要动词后：Nik ogia jaten dut. 我吃面包。",
         "Basque order is subject + object + verb, with an auxiliary after the main verb: Nik ogia jaten dut."),
        ("名词用后缀表示格：-k 作主语、-a 定指、-ak 复数、-ri 与格（给某人）、-n 方位/时间。",
         "Nouns take case suffixes: -k (ergative subject), -a (definite), -ak (plural), -ri (dative), -n (locative)."),
        ("否定在句末加 ez，并把助动词变成 ba- 形式：Ez dut jaten. 我不吃。",
         "Negation uses ez with a ba- form of the auxiliary: Ez dut jaten."),
        ("疑问句只需在否定/肯定形式上改语调，句末助动词提前：Jaten al duzu? 你吃吗？",
         "Questions use al before the auxiliary: Jaten al duzu?"),
        ("形容词放在名词后，并加 -a 定指：etxe handia 大房子。",
         "Adjectives follow the noun and take the article -a: etxe handia."),
        ("领属用 -ren 或所有格代词 + -a：nire etxea 我的房子。",
         "Possession uses -ren or possessive pronouns plus -a: nire etxea."),
    ],
}

DATA_A["ca"] = {
    "u1": "a|a; b|b; c|c; d|d; e|e; f|f; g|g; h|h; i|i; j|j; k|k; l|l; m|m",
    "u2": "n|n; o|o; p|p; q|q; r|r; s|s; t|t; u|u; v|v; x|x; y|y; z|z; ç|ç",
    "u3": "un|un|一|one; dos|dos|二|two; tres|tres|三|three; quatre|quatre|四|four; cinc|cinc|五|five; sis|sis|六|six; set|set|七|seven; vuit|vuit|八|eight; nou|nou|九|nine; deu|deu|十|ten",
    "u4": "hola|hola|你好|hello; bon dia|bon dia|早上好|good morning; gràcies|gràcies|谢谢|thank you; sí|sí|是|yes; no|no|不|no; ho sento|ho sento|对不起|sorry; adéu|adéu|再见|goodbye; com estàs?|com estàs|你好吗？|how are you?",
    "u5": "mare|mare|妈妈|mother; pare|pare|爸爸|father; germà|germà|哥哥/弟弟|brother; germana|germana|姐姐/妹妹|sister; fill|fill|儿子|son; filla|filla|女儿|daughter; nen|nen|孩子|child; amic|amic|朋友|friend; família|família|家庭|family",
    "u6": "aigua|aigua|水|water; arròs|arròs|米饭|rice; llet|llet|牛奶|milk; te|te|茶|tea; fruita|fruita|水果|fruit; carn|carn|肉|meat; peix|peix|鱼|fish; ou|ou|鸡蛋|egg; pa|pa|面包|bread",
    "ladder": [
        ("加泰罗尼亚语基本语序是「主语＋动词＋宾语」，动词按人称变位：Jo bec aigua. 我喝水。",
         "Catalan word order is subject + verb + object; verbs are conjugated for person: Jo bec aigua."),
        ("名词分阴、阳性，常由冠词分辨：el pa 面包（阳）、la llet 牛奶（阴）。",
         "Nouns have masculine and feminine gender, shown by the article: el pa, la llet."),
        ("否定是在动词前加 no：No bec cafè. 我不喝咖啡。",
         "Negate with no before the verb: No bec cafè."),
        ("疑问句一般动词提前或加 que：Vols aigua? 你要水吗？",
         "Yes-no questions usually front the verb or add que: Vols aigua?"),
        ("形容词通常放在名词后并与名词一致：casa gran 大房子。",
         "Adjectives usually follow the noun and agree with it."),
        ("过去时用「haver 的变位 + 过去分词」：He menjat pa. 我吃过面包。",
         "The past uses haver + past participle: He menjat pa."),
    ],
}

DATA_A["gl"] = {
    "u1": "a|a; b|b; c|c; d|d; e|e; f|f; g|g; h|h; i|i; l|l; m|m; n|n; ñ|ñ",
    "u2": "o|o; p|p; q|q; r|r; s|s; t|t; u|u; v|v; x|x; z|z; ll|ll; ch|ch; nh|nh",
    "u3": "un|un|一|one; dous|dous|二|two; tres|tres|三|three; catro|catro|四|four; cinco|cinco|五|five; seis|seis|六|six; sete|sete|七|seven; oito|oito|八|eight; nove|nove|九|nine; dez|dez|十|ten",
    "u4": "ola|ola|你好|hello; bos días|bos días|早上好|good morning; grazas|grazas|谢谢|thank you; si|si|是|yes; non|non|不|no; sentíntoo|sentíntoo|对不起|sorry; adeus|adeus|再见|goodbye; como estás?|como estás|你好吗？|how are you?",
    "u5": "nai|nai|妈妈|mother; pai|pai|爸爸|father; irmán|irmán|哥哥/弟弟|brother; irmá|irmá|姐姐/妹妹|sister; fillo|fillo|儿子|son; filla|filla|女儿|daughter; neno|neno|孩子|child; amigo|amigo|朋友|friend; familia|familia|家庭|family",
    "u6": "auga|auga|水|water; arroz|arroz|米饭|rice; leite|leite|牛奶|milk; té|té|茶|tea; froita|froita|水果|fruit; carne|carne|肉|meat; peixe|peixe|鱼|fish; ovo|ovo|鸡蛋|egg; pan|pan|面包|bread",
    "ladder": [
        ("加利西亚语基本语序是「主语＋动词＋宾语」：Eu bebo auga. 我喝水。",
         "Galician word order is subject + verb + object: Eu bebo auga."),
        ("名词分阴、阳性并随冠词体现：o pan（阳）、a auga（阴）。",
         "Nouns have masculine and feminine gender shown by the article: o pan, a auga."),
        ("否定在动词前加 non：Non bebo café. 我不喝咖啡。",
         "Negate with non before the verb: Non bebo café."),
        ("疑问句一般靠语调或动词提前：Bebes auga? 你喝水吗？",
         "Questions usually rely on intonation or verb-first order: Bebes auga?"),
        ("形容词放在名词后并保持一致：casa grande 大房子。",
         "Adjectives follow the noun and agree with it: casa grande."),
        ("复合过去时用 ter + 过去分词：Teño comido pan. 我吃过面包。",
         "The compound past uses ter + past participle: Teño comido pan."),
    ],
}

DATA_A["sl"] = {
    "u1": "a|a; b|b; c|c; č|č; d|d; e|e; f|f; g|g; h|h; i|i; j|j; k|k; l|l",
    "u2": "m|m; n|n; o|o; p|p; r|r; s|s; š|š; t|t; u|u; v|v; z|z; ž|ž; nj|nj",
    "u3": "ena|ena|一|one; dva|dva|二|two; tri|tri|三|three; štiri|štiri|四|four; pet|pet|五|five; šest|šest|六|six; sedem|sedem|七|seven; osem|osem|八|eight; devet|devet|九|nine; deset|deset|十|ten",
    "u4": "zdravo|zdravo|你好|hello; dobro jutro|dobro jutro|早上好|good morning; hvala|hvala|谢谢|thank you; ja|ja|是|yes; ne|ne|不|no; oprosti|oprosti|对不起|sorry; nasvidenje|nasvidenje|再见|goodbye; kako si?|kako si|你好吗？|how are you?",
    "u5": "mati|mati|妈妈|mother; oče|oče|爸爸|father; brat|brat|哥哥/弟弟|brother; sestra|sestra|姐姐/妹妹|sister; sin|sin|儿子|son; hči|hči|女儿|daughter; otrok|otrok|孩子|child; prijatelj|prijatelj|朋友|friend; družina|družina|家庭|family",
    "u6": "voda|voda|水|water; riž|riž|米饭|rice; mleko|mleko|牛奶|milk; čaj|čaj|茶|tea; sadje|sadje|水果|fruit; meso|meso|肉|meat; riba|riba|鱼|fish; jajce|jajce|鸡蛋|egg; kruh|kruh|面包|bread",
    "ladder": [
        ("斯洛文尼亚语基本语序是「主语＋动词＋宾语」，动词随人称变位：Jaz pijem vodo. 我喝水。",
         "Slovenian word order is subject + verb + object; verbs conjugate for person: Jaz pijem vodo."),
        ("名词有主格、宾格、与格、属格、方位格、工具格六种格，单复双数都有（双数 dual）：dva brata。",
         "Nouns have six cases and three numbers including dual: dva brata 'two brothers'."),
        ("否定在动词前加 ne：Ne pijem kave. 我不喝咖啡。",
         "Negate by putting ne before the verb: Ne pijem kave."),
        ("疑问句变动词位置或用 ali / a 开头：Ali piješ vodo? 你喝水吗？",
         "Questions use ali/a or verb-first order: Ali piješ vodo?"),
        ("形容词要与名词在性、数、格上一致：velika hiša 大房子。",
         "Adjectives agree with the noun in gender, number and case."),
        ("过去时是「biti 的现在时 + 过去分词」：Sem pil kavo. 我喝过咖啡。",
         "The past tense is the present of biti + past participle: Sem pil kavo."),
    ],
}

DATA_A["lt"] = {
    "u1": "a|a; ą|ą; b|b; c|c; č|č; d|d; e|e; ę|ę; ė|ė; f|f; g|g; h|h; i|i",
    "u2": "į|į; y|y; j|j; k|k; l|l; m|m; n|n; o|o; p|p; r|r; s|s; š|š; u|u",
    "u3": "vienas|vienas|一|one; du|du|二|two; trys|trys|三|three; keturi|keturi|四|four; penki|penki|五|five; šeši|šeši|六|six; septyni|septyni|七|seven; aštuoni|aštuoni|八|eight; devyni|devyni|九|nine; dešimt|dešimt|十|ten",
    "u4": "labas|labas|你好|hello; labas rytas|labas rytas|早上好|good morning; ačiū|ačiū|谢谢|thank you; taip|taip|是|yes; ne|ne|不|no; atsiprašau|atsiprašau|对不起|sorry; viso gero|viso gero|再见|goodbye; kaip sekasi?|kaip sekasi|你好吗？|how are you?",
    "u5": "mama|mama|妈妈|mother; tėtis|tėtis|爸爸|father; brolis|brolis|哥哥/弟弟|brother; sesuo|sesuo|姐姐/妹妹|sister; sūnus|sūnus|儿子|son; duktė|duktė|女儿|daughter; vaikas|vaikas|孩子|child; draugas|draugas|朋友|friend; šeima|šeima|家庭|family",
    "u6": "vanduo|vanduo|水|water; ryžiai|ryžiai|米饭|rice; pienas|pienas|牛奶|milk; arbata|arbata|茶|tea; vaisiai|vaisiai|水果|fruit; mėsa|mėsa|肉|meat; žuvis|žuvis|鱼|fish; kiaušinis|kiaušinis|鸡蛋|egg; duona|duona|面包|bread",
    "ladder": [
        ("立陶宛语基本语序是「主语＋动词＋宾语」，动词随人称变位：Aš geriu vandenį. 我喝水。",
         "Lithuanian word order is subject + verb + object; verbs conjugate for person: Aš geriu vandenį."),
        ("名词分阴、阳性，有七种格（主、属、与、宾、工具、方位、呼格）：namas / namo / namui / namą。",
         "Nouns have two genders and seven cases: namas, namo, namui, namą, and so on."),
        ("否定在动词前加 ne：Aš negeriu kavos. 我不喝咖啡。",
         "Negate by adding ne to the verb: Aš negeriu kavos."),
        ("疑问句一般靠语调，或用 ar 开头：Ar geri vandenį? 你喝水吗？",
         "Questions rely on intonation or start with ar: Ar geri vandenį?"),
        ("形容词要与名词在性、数、格上一致：didelis namas 大房子。",
         "Adjectives agree with the noun in gender, number and case."),
        ("过去时常用过去时词尾 -o / -ė：Aš geriu（现在） vs. Aš gėriau（过去）。",
         "The past tense uses special endings: Aš geriu (present) vs. Aš gėriau (past)."),
    ],
}
