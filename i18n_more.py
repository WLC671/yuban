# -*- coding: utf-8 -*-
"""新增母语（课程语言 → 界面语言）的补充文案。

2.0 起母语候选 = 全部 21 门课程语言。下面给每种新母语一份「核心界面词」，
build_app 会把它们叠在底稿上：
  · yue（粤语）叠在中文底稿上（粤语书面语，繁体）
  · bo / mn / ug 叠在英文底稿上（藏文、西里尔蒙古文、维吾尔文）
  · 其余课程语言暂时整份回退英文——它们的正字法/术语要母语者校对过才敢上，
    宁可先显示英文，也不摆一堆自己造的词。往后只要在这个文件里补键即可覆盖。
"""

MORE = {}

MORE["yue"] = {
    "appName": "百語匣", "appFull": "百語匣 · 由零到識", "logo": "語",
    "navMap": "課程地圖", "navTools": "工具", "settings": "設定",
    "welcome": "歡迎用 {app}", "targetQ": "想學邊種語言？",
    "levelNum": "第 {n} 關", "stPassed": "已通過", "stCurrent": "而家呢關 · 撳入去",
    "stLocked": "未解鎖", "unitNum": "單元 {n}", "passedLevels": "已通過關卡",
    "continueLearning": "繼續學", "prev": "上一個", "next": "下一個",
    "startQuiz": "我學完喇，開始測驗", "listen": "聽發音", "qCheck": "檢查",
    "nextQ": "下一題", "seeResult": "睇結果", "passTitle": "測驗合格！",
    "failTitle": "差少少啫", "goNext": "入下一關", "retry": "再測一次",
    "backMap": "返地圖", "close": "閂", "ok": "確定", "cancel": "取消",
    "setLang": "語言", "setLook": "個人化", "setStudy": "學習與聲音",
    "setData": "數據", "setAbout": "關於", "done": "完成",
    "fontLabel": "字體", "fontSize": "字體大細",
    "themeLight": "淺色", "themeDark": "深色", "themeSystem": "跟隨系統",
    "kindWord": "詞", "kindPhrase": "詞組", "kindGrammar": "語法",
    "kindSentence": "句子", "reviewWrong": "複習錯題（{n}）",
    "aboutVersion": "版本 {v}", "bgLabel": "背景圖片", "bgNone": "唔用背景",
    "copyCode": "複製", "copied": "已複製", "activityTag": "活動",
    "mapTitle": "{lang} · 學習地圖", "todayGoal": "今日目標",
    "newWord": "新詞", "reviewTag": "複習", "settingsNote":
        "21 門課程語言都可以做母語；換母語只會換介面，學過嘅進度全部保留。",
}

MORE["mn"] = {
    "appName": "Хэлний нөхөр", "appFull": "Хэлний нөхөр · Тэгээс ярих хүртэл", "logo": "Х",
    "navMap": "Хичээлийн зураг", "navTools": "Хэрэгсэл", "settings": "Тохиргоо",
    "welcome": "{app}-д тавтай морил", "targetQ": "Аль хэлийг сурах вэ?",
    "targetSub": "Хэл бүр тэгээс эхэлсэн бүрэн түвшинтэй курстай — нэгийг сонгоорой",
    "levelNum": "{n}-р түвшин", "stPassed": "Тэнцсэн", "stCurrent": "Одоогийн түвшин · дарж орно",
    "stLocked": "Түгжигдсэн", "unitNum": "{n}-р бүлэг", "levelsCount": "{n} түвшин",
    "passedLevels": "Тэнцсэн түвшин", "continueLearning": "Үргэлжлүүлэх",
    "prev": "Өмнөх", "next": "Дараах", "startQuiz": "Сорилт эхлүүлэх",
    "listen": "Сонсох", "qCheck": "Шалгах", "nextQ": "Дараах асуулт",
    "seeResult": "Үр дүн харах", "passTitle": "Сорилт тэнцсэн!", "failTitle": "Бараг боллоо",
    "goNext": "Дараах түвшин", "retry": "Дахин шалгах", "backMap": "Зураг руу буцах",
    "close": "Хаах", "ok": "За", "cancel": "Болих", "setLang": "Хэл",
    "setLook": "Хувийн тохиргоо", "setStudy": "Сургалт ба дуу", "setData": "Өгөгдөл",
    "setAbout": "Тухай", "done": "Бэлэн", "fontLabel": "Фонт", "fontSize": "Фонтын хэмжээ",
    "themeLight": "Цайвар", "themeDark": "Харанхуй", "themeSystem": "Системийн дагуу",
    "kindWord": "Үг", "kindPhrase": "Хэлц", "kindGrammar": "Дүрэм", "kindSentence": "Өгүүлбэр",
    "reviewWrong": "Алдсанаа давтах ({n})", "aboutVersion": "Хувилбар {v}",
    "bgLabel": "Арын зураг", "bgNone": "Арын зураггүй", "copyCode": "Хуулах",
    "copied": "Хуулсан", "activityTag": "Үйл явдал", "newWord": "Шинэ",
    "reviewTag": "Давталт", "mapTitle": "{lang} · Сургалтын зураг", "todayGoal": "Өнөөдрийн зорилго",
    "settingsNote": "Бүх 21 курсын хэлээ эх хэлээрээ сонгож болно; солиход зөвхөн интерфейс солигдож, бүх амжилт хадгалагдана.",
    "nativeStep": "1-р алхам: эх хэлээ сонгоно уу (интерфейсийг тодорхойлж, курст санал болохгүй)",
}

MORE["ug"] = {
    "appName": "تىل ھەمراھى", "appFull": "تىل ھەمراھى · نۆلدىن سۆزلەشكىچە", "logo": "ت",
    "navMap": "خەرىتە", "navTools": "قورال", "settings": "تەڭشەك",
    "welcome": "{app} غا خۇش كەلدىڭىز", "targetQ": "قايسى تىلنى ئۆگىنىسىز؟",
    "targetSub": "ھەر بىر تىلنىڭ نۆلدىن باشلانغان تولۇق دەرسلىكى بار، بىرنى تاللاڭ",
    "levelNum": "{n}-باسقۇچ", "stPassed": "ئۆتتىڭىز", "stCurrent": "ھازىرقى باسقۇچ · كىرىڭ",
    "stLocked": "قۇلۇپلانغان", "unitNum": "{n}-بۆلۈم", "levelsCount": "{n} باسقۇچ",
    "passedLevels": "ئۆتكەن باسقۇچلار", "continueLearning": "داۋاملاشتۇرۇش",
    "prev": "ئالدىنقى", "next": "كېيىنكى", "startQuiz": "سىناقنى باشلاش",
    "listen": "ئاڭلاش", "qCheck": "تەكشۈرۈش", "nextQ": "كېيىنكى سوئال",
    "seeResult": "نەتىجىنى كۆرۈش", "passTitle": "سىناقتىن ئۆتتىڭىز!", "failTitle": "سەللا قالدى",
    "goNext": "كېيىنكى باسقۇچقا", "retry": "قايتا سىناش", "backMap": "خەرىتىگە قايتىش",
    "close": "تاقاش", "ok": "بولىدۇ", "cancel": "بىكار قىلىش", "setLang": "تىل",
    "setLook": "شەخسىيلەشتۈرۈش", "setStudy": "ئۆگىنىش ۋە ئاۋاز", "setData": "سانلىق مەلۇمات",
    "setAbout": "ھەققىدە", "done": "تامام", "fontLabel": "خەت نۇسخىسى", "fontSize": "خەت چوڭلۇقى",
    "themeLight": "يورۇق", "themeDark": "قاراڭغۇ", "themeSystem": "سىستېمىغا ئەگىشىش",
    "kindWord": "سۆز", "kindPhrase": "ئىبارە", "kindGrammar": "گرامماتىكا", "kindSentence": "جۈملە",
    "reviewWrong": "خاتالىقلارنى تەكرارلاش ({n})", "aboutVersion": "نەشرى {v}",
    "bgLabel": "تەگلىك رەسىمى", "bgNone": "تەگلىكسىز", "copyCode": "كۆچۈرۈش",
    "copied": "كۆچۈرۈلدى", "activityTag": "پائالىيەت", "newWord": "يېڭى",
    "reviewTag": "تەكرار", "mapTitle": "{lang} · ئۆگىنىش خەرىتىسى", "todayGoal": "بۈگۈنكى نىشان",
    "settingsNote": "21 خىل دەرس تىلىنىڭ ھەممىسىنى ئانا تىل قىلسا بولىدۇ؛ ئالماشتۇرغاندا پەقەت كۆرۈنمە يۈزى ئۆزگىرىپ، بارلىق ئىلگىرىلەش ساقلىنىدۇ.",
    "nativeStep": "1-قەدەم: ئانا تىلىڭىزنى تاللاڭ (كۆرۈنمە يۈزىنى بەلگىلەيدۇ، دەرس قاتارىدا چىقمايدۇ)",
}

MORE["bo"] = {
    "appName": "སྐད་གྲོགས", "appFull": "སྐད་གྲོགས · ཐོག་མ་མེད་པ་ནས་ཤེས་པའི་བར", "logo": "སྐ",
    "navMap": "སློབ་ཚན་གྱི་ས་ཁྲ", "navTools": "ལག་ཆ", "settings": "སྒྲིག་བཀོད",
    "welcome": "{app} ལ་ཕེབས་པར་དགའ་བོ་ཡོད", "targetQ": "སྐད་ཡིག་གང་ཞིག་སློབ་འདོད?",
    "levelNum": "རིམ་པ་ {n}", "stPassed": "བརྒལ་ཟིན", "stCurrent": "ད་ལྟའི་རིམ་པ། ནང་དུ་འཛུལ",
    "stLocked": "སྒོ་མ་ཕྱེས", "unitNum": "སློབ་ཚན་ {n}", "levelsCount": "རིམ་པ་ {n}",
    "passedLevels": "བརྒལ་ཟིན་པའི་རིམ་པ", "continueLearning": "སློབ་སྦྱོང་མུ་མཐུད",
    "prev": "སྔོན་མ", "next": "རྗེས་མ", "startQuiz": "དཔྱད་གཞི་འགོ་འཛུགས",
    "listen": "སྒྲ་ཉན", "qCheck": "ཞིབ་བཤེར", "nextQ": "དྲི་བ་རྗེས་མ",
    "seeResult": "འབྲས་བུར་གཟིགས", "passTitle": "བརྒལ་སོང་།", "failTitle": "ཅུང་ཟད་ཟད་སོང་།",
    "goNext": "རིམ་པ་རྗེས་མར་འཛུལ", "retry": "བསྐྱར་བཤེར", "backMap": "ས་ཁྲར་ལོག",
    "close": "བརྒྱབ", "ok": "ཡིན", "cancel": "མིན", "setLang": "སྐད་ཡིག",
    "setLook": "རང་བཞིན་བཀོད", "setStudy": "སྦྱོང་བརྡར་དང་སྒྲ", "setData": "གནས་ཚུལ",
    "setAbout": "སྐོར", "done": "གྲུབ", "fontLabel": "ཡིག་གཟུགས", "fontSize": "ཡིག་ཆེ་ཆུང",
    "themeLight": "དཀར་པོ", "themeDark": "ནག་པོ", "themeSystem": "རང་བཞིན",
    "kindWord": "ཚིག", "kindPhrase": "ཚིག་སྡེ", "kindGrammar": "བརྡ་སྤྲོད", "kindSentence": "ཚིག་སྦྱོར",
    "reviewWrong": "ནོར་བ་བསྐྱར་སྦྱོང་ ({n})", "aboutVersion": "པར་གཞི་ {v}",
    "bgLabel": "རྒྱབ་ལྗོངས་རིས་མོ", "bgNone": "རྒྱབ་ལྗོངས་མེད", "copyCode": "འདྲ་བཟོ",
    "copied": "འདྲ་བཟོས་ཟིན", "activityTag": "བྱེད་སྒོ", "newWord": "ཚིག་གསར",
    "reviewTag": "བསྐྱར་སྦྱོང", "mapTitle": "{lang} · སློབ་སྦྱོང་གི་ས་ཁྲ", "todayGoal": "དེང་གི་དམིགས་ཚད",
    "settingsNote": "སློབ་ཚན་གྱི་སྐད་ཡིག་ 21 ཆ་ར་མ་སྐད་དུ་བཟོ་ཆོག བརྗེ་ན་མདོངས་ཀ་གི་སྐད་ཡིག་འགྱུར་གྱི་རེད། སྦྱངས་ཟིན་གྱི་ཚང་མ་ཉར་ཡོད།",
    "nativeStep": "གོམ་པ་དང་པོ། མ་སྐད་འདེམས་རོགས (མདོངས་ཀའི་སྐད་ཡིག་འདིས་གཏན་འབེབས་བྱེད་ལ། སློབ་ཚན་དུ་མི་འཚང)",
}
