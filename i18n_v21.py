# -*- coding: utf-8 -*-
"""2.1 新增文案：特级大师 / 上帝 / 上帝以上三档，以及深研阶段与母语深研说明。

10 种已有完整界面语言（与 V2 相同的 10 种）；其余课程语言沿用英文底稿回退。
"""

V21 = {}

V21["zh"] = {
    "master": "特级大师",
    "masterDesc": "全课程综合复习：语法、长句与高频词块混合出现，查漏补缺",
    "god": "上帝",
    "godDesc": "深研等级一：系统精读全课语法与长难句，相当于高中到大学水平，不只是日常会话",
    "above": "上帝以上",
    "aboveDesc": "深研等级二：最高难度，长句、语法与地道表达综合运用，相当于大学及以上水平",
    "deepTag": "深研",
    "stageGroup": "第 {n} 组",
    "deepStageQ": "选择深研等级",
    "nativeDeep": "母语 · 仅深研",
    "deepOnlyNote": "这是你的母语，只开放「上帝」和「上帝以上」两个深研等级；这里不教日常会话。",
}

V21["en"] = {
    "master": "Grandmaster",
    "masterDesc": "Round-up of the whole course: grammar, long sentences and high-frequency chunks to fill any gaps",
    "god": "God",
    "godDesc": "Deep study I: grammar and long sentences in depth — high-school to university level, not just everyday talk",
    "above": "Above God",
    "aboveDesc": "Deep study II: the toughest tier — long sentences, grammar and idiomatic phrasing at university level and beyond",
    "deepTag": "Deep study",
    "stageGroup": "Set {n}",
    "deepStageQ": "Choose a deep-study tier",
    "nativeDeep": "Native tongue · deep study only",
    "deepOnlyNote": "This is your native language. Only the two deep-study tiers, God and Above God, are open — everyday conversation is not taught here.",
}

V21["ja"] = {
    "master": "グランドマスター",
    "masterDesc": "コース全体の総復習：文法・長文・頻出表現を混ぜて穴を埋める",
    "god": "神",
    "godDesc": "深層研究 I：文法と長文をじっくり読み込む上級編。高校から大学レベルで、日常会話だけではありません",
    "above": "神以上",
    "aboveDesc": "深層研究 II：最難関。長文・文法・自然な言い回しを総合的に使いこなす大学以上レベル",
    "deepTag": "深層研究",
    "stageGroup": "グループ {n}",
    "deepStageQ": "深層研究のレベルを選ぶ",
    "nativeDeep": "母語・深層研究のみ",
    "deepOnlyNote": "これはあなたの母語です。「神」と「神以上」の深層研究だけが開いています。日常会話はここでは学びません。",
}

V21["ko"] = {
    "master": "그랜드마스터",
    "masterDesc": "전체 코스 총정리: 문법·긴 문장·고빈도 표현을 섞어 약점을 보완",
    "god": "신",
    "godDesc": "심화 연구 I: 문법과 긴 문장을 깊이 읽는 과정. 고등학교~대학 수준이며 일상 회화만 다루지 않습니다",
    "above": "신 이상",
    "aboveDesc": "심화 연구 II: 최고 난도. 긴 문장·문법·자연스러운 표현을 종합적으로 구사하는 대학 이상 수준",
    "deepTag": "심화 연구",
    "stageGroup": "그룹 {n}",
    "deepStageQ": "심화 연구 등급 선택",
    "nativeDeep": "모국어 · 심화만",
    "deepOnlyNote": "모국어입니다. '신'과 '신 이상' 두 심화 등급만 열려 있으며 일상 회화는 여기서 배우지 않습니다.",
}

V21["es"] = {
    "master": "Gran maestro",
    "masterDesc": "Repaso integral del curso: gramática, frases largas y bloques frecuentes para cerrar huecos",
    "god": "Dios",
    "godDesc": "Estudio profundo I: gramática y frases largas a fondo, nivel de instituto a universidad, no solo conversación diaria",
    "above": "Más allá de Dios",
    "aboveDesc": "Estudio profundo II: el nivel más alto; frases largas, gramática y expresiones naturales a nivel universitario o superior",
    "deepTag": "Estudio profundo",
    "stageGroup": "Grupo {n}",
    "deepStageQ": "Elige un nivel de estudio profundo",
    "nativeDeep": "Lengua materna · solo estudio profundo",
    "deepOnlyNote": "Esta es tu lengua materna. Solo están abiertos los dos niveles de estudio profundo, Dios y Más allá de Dios; aquí no se enseña conversación diaria.",
}

V21["de"] = {
    "master": "Großmeister",
    "masterDesc": "Gesamtwiederholung des Kurses: Grammatik, lange Sätze und häufige Wendungen gemischt, um Lücken zu schließen",
    "god": "Gott",
    "godDesc": "Vertiefung I: Grammatik und lange Sätze gründlich lesen — Niveau Oberstufe bis Universität, nicht nur Alltagsgespräche",
    "above": "Über Gott",
    "aboveDesc": "Vertiefung II: die höchste Stufe — lange Sätze, Grammatik und natürlicher Ausdruck auf Universitätsniveau und darüber",
    "deepTag": "Vertiefung",
    "stageGroup": "Gruppe {n}",
    "deepStageQ": "Vertiefungsstufe wählen",
    "nativeDeep": "Muttersprache · nur Vertiefung",
    "deepOnlyNote": "Das ist deine Muttersprache. Offen sind nur die beiden Vertiefungsstufen Gott und Über Gott — Alltagsgespräche werden hier nicht gelehrt.",
}

V21["fr"] = {
    "master": "Grand maître",
    "masterDesc": "Révision globale du cours : grammaire, phrases longues et blocs fréquents pour combler les lacunes",
    "god": "Dieu",
    "godDesc": "Étude approfondie I : grammaire et phrases longues étudiées à fond, niveau lycée à université, pas seulement la conversation quotidienne",
    "above": "Au-delà de Dieu",
    "aboveDesc": "Étude approfondie II : le niveau le plus difficile ; phrases longues, grammaire et tournures naturelles, niveau universitaire et au-delà",
    "deepTag": "Étude approfondie",
    "stageGroup": "Groupe {n}",
    "deepStageQ": "Choisissez un niveau d'étude approfondie",
    "nativeDeep": "Langue maternelle · approfondissement seul",
    "deepOnlyNote": "C'est votre langue maternelle. Seuls les deux niveaux d'étude approfondie, Dieu et Au-delà de Dieu, sont ouverts ; la conversation quotidienne ne s'enseigne pas ici.",
}

V21["ru"] = {
    "master": "Гроссмейстер",
    "masterDesc": "Повторение всего курса: грамматика, длинные фразы и частые обороты вперемешку — закрыть пробелы",
    "god": "Бог",
    "godDesc": "Углублённое изучение I: грамматика и длинные фразы подробно, уровень старшей школы — университета, а не только бытовая речь",
    "above": "Выше Бога",
    "aboveDesc": "Углублённое изучение II: самый высокий уровень — длинные фразы, грамматика и естественные выражения на уровне университета и выше",
    "deepTag": "Углублённое изучение",
    "stageGroup": "Группа {n}",
    "deepStageQ": "Выберите ступень углублённого изучения",
    "nativeDeep": "Родной · только углублённо",
    "deepOnlyNote": "Это ваш родной язык. Открыты только две ступени углублённого изучения — «Бог» и «Выше Бога»; бытовой речи здесь не учат.",
}

V21["th"] = {
    "master": "ปรมาจารย์ขั้นสูง",
    "masterDesc": "ทบทวนทั้งคอร์ส: ไวยากรณ์ ประโยคยาว และวลีที่ใช้บ่อยผสมกันเพื่อปิดช่องว่าง",
    "god": "เทพเจ้า",
    "godDesc": "การศึกษาเชิงลึก I: อ่านไวยากรณ์และประโยคยาวอย่างละเอียด ระดับมัธยมปลายถึงมหาวิทยาลัย ไม่ใช่แค่บทสนทนาประจำวัน",
    "above": "เหนือเทพเจ้า",
    "aboveDesc": "การศึกษาเชิงลึก II: ระดับยากที่สุด ใช้ประโยคยาว ไวยากรณ์ และสำนวนธรรมชาติได้ในระดับมหาวิทยาลัยขึ้นไป",
    "deepTag": "เชิงลึก",
    "stageGroup": "ชุดที่ {n}",
    "deepStageQ": "เลือกระดับการศึกษาเชิงลึก",
    "nativeDeep": "ภาษาหลัก · เฉพาะเชิงลึก",
    "deepOnlyNote": "นี่คือภาษาหลักของคุณ เปิดเฉพาะสองระดับเชิงลึก คือ เทพเจ้า และ เหนือเทพเจ้า เท่านั้น ไม่ได้สอนบทสนทนาประจำวันที่นี่",
}

V21["eo"] = {
    "master": "Grandmajstro",
    "masterDesc": "Tutkursa ripeto: gramatiko, longaj frazoj kaj oftaj esprimoj miksitaj por fermi mankojn",
    "god": "Dio",
    "godDesc": "Profunda studo I: detale legi gramatikon kaj longajn frazojn — niveloj mezlernejo ĝis universitato, ne nur ĉiutaga konverso",
    "above": "Super Dio",
    "aboveDesc": "Profunda studo II: la plej alta nivelo — longaj frazoj, gramatiko kaj naturaj esprimoj je universitata nivelo kaj pli",
    "deepTag": "Profunda studo",
    "stageGroup": "Grupo {n}",
    "deepStageQ": "Elektu profundstudan nivelon",
    "nativeDeep": "Denaska · nur profunda",
    "deepOnlyNote": "Ĉi tio estas via denaska lingvo. Malfermitaj estas nur la du profundstudaj niveloj, Dio kaj Super Dio; ĉiutaga konverso ne estas instruata ĉi tie.",
}


# ===== 语伴翻译（机翻）文案 =====
_TR = {
    "translateTitle": ["语伴翻译", "Yuban Translate", "語伴翻訳", "어반 번역", "Yuban Traducir", "Yuban Übersetzen", "Yuban Traduire", "Юбан-перевод", "ยูบาน แปล", "Yuban-Traduko"],
    "translateSub": ["在 42 门语言之间互译单字词、词组和句子", "Translate words, phrases and sentences across 42 languages", "42言語間で単語・フレーズ・文を相互翻訳", "42개 언어 간 단어·구·문장 양방향 번역", "Traduce palabras, frases y oraciones entre 42 idiomas", "Wörter, Wendungen und Sätze zwischen 42 Sprachen übersetzen", "Traduire mots, expressions et phrases entre 42 langues", "Перевод слов, фраз и предложений между 42 языками", "แปลคำ วลี และประโยคระหว่าง 42 ภาษา", "Traduku vortojn, esprimojn kaj frazojn inter 42 lingvoj"],
    "fromLang": ["源语言", "From", "原文", "원문", "De", "Von", "De", "С", "จาก", "El"],
    "toLang": ["目标语言", "To", "訳文", "번역", "A", "Nach", "Vers", "На", "เป็น", "Al"],
    "swapLangs": ["交换", "Swap", "入れ替え", "바꾸기", "Intercambiar", "Tauschen", "Échanger", "Поменять", "สลับ", "Interŝanĝi"],
    "translateInput": ["输入要翻译的内容…", "Type something to translate…", "翻訳したい内容を入力…", "번역할 내용을 입력…", "Escribe algo para traducir…", "Zu übersetzenden Text eingeben…", "Saisissez le texte à traduire…", "Введите текст для перевода…", "พิมพ์ข้อความที่จะแปล…", "Tajpu tradukendan tekston…"],
    "translateBtn": ["翻译", "Translate", "翻訳", "번역", "Traducir", "Übersetzen", "Traduire", "Перевести", "แปล", "Traduki"],
    "translateResult": ["译文", "Translation", "訳文", "번역 결과", "Traducción", "Übersetzung", "Traduction", "Перевод", "คำแปล", "Traduko"],
    "translateEmpty": ["输入内容后点「翻译」即可", "Type something and tap Translate", "内容を入力して「翻訳」を押してください", "내용을 입력하고 번역을 누르세요", "Escribe algo y pulsa Traducir", "Text eingeben und Übersetzen drücken", "Saisissez un texte puis appuyez sur Traduire", "Введите текст и нажмите «Перевести»", "พิมพ์ข้อความแล้วกดแปล", "Tajpu tekston kaj premu Traduki"],
    "dictSource": ["词典", "Dictionary", "辞書", "사전", "Diccionario", "Wörterbuch", "Dictionnaire", "Словарь", "พจนานุกรม", "Vortaro"],
    "apiSource": ["在线翻译", "Online", "オンライン", "온라인", "En línea", "Online", "En ligne", "Онлайн", "ออนไลน์", "Rete"],
    "translateNoMatch": ["词典里没有这个词，已尝试在线翻译", "Not in dictionary, tried online", "辞書に無いためオンライン翻訳を試しました", "사전에 없어 온라인 번역을 시도했습니다", "No está en el diccionario, se intentó en línea", "Nicht im Wörterbuch, online versucht", "Absent du dictionnaire, traduction en ligne tentée", "Нет в словаре, попробовали онлайн", "ไม่มีในพจนานุกรม จึงลองแปลออนไลน์", "Mankas en vortaro, provis rete"],
    "translateApiOff": ["未配置在线翻译，仅词典可用（如需在线翻译，请在设置里填入 API Key）", "Online translate not configured; dictionary only (add an API key in Settings for online)", "オンライン翻訳未設定のため辞書のみ（オンライン翻訳は設定でAPIキーを入力）", "온라인 번역 미설정, 사전만 사용(온라인은 설정에서 API 키 입력)", "Traducción en línea no configurada; solo diccionario (añade una clave API en Ajustes)", "Online-Übersetzung nicht konfiguriert; nur Wörterbuch (API-Schlüssel in Einstellungen)", "Traduction en ligne non configurée ; dictionnaire seul (ajoutez une clé API dans Réglages)", "Онлайн-перевод не настроен; только словарь (добавьте API-ключ в настройках)", "ยังไม่ตั้งค่าการแปลออนไลน์ ใช้ได้เฉพาะพจนานุกรม (เพิ่ม API Key ในตั้งค่า)", "Reta traduko ne agordita; nur vortaro (aldonu API-ŝlosilon en Agordoj)"],
    "apiKeyLabel": ["翻译 API Key（百度/腾讯通用）", "Translate API key (Baidu/Tencent)", "翻訳APIキー（Baidu/Tencent）", "번역 API 키 (Baidu/Tencent)", "Clave API de traducción (Baidu/Tencent)", "Übersetzungs-API-Schlüssel (Baidu/Tencent)", "Clé API de traduction (Baidu/Tencent)", "API-ключ перевода (Baidu/Tencent)", "API Key แปลภาษา (Baidu/Tencent)", "Traduka API-ŝlosilo (Baidu/Tencent)"],
    "apiKeyDesc": ["填入后可在词典未命中时联网翻译；留空则只用内置词典", "Enables online translation on dictionary miss; leave empty for dictionary only", "辞書に無い時にオンライン翻訳；空なら辞書のみ", "사전에 없을 때 온라인 번역; 비우면 사전만", "Activa la traducción en línea si el diccionario falla; vacío = solo diccionario", "Online-Übersetzung bei Wörterbuch-Lücke; leer = nur Wörterbuch", "Traduction en ligne en cas d'absence du dictionnaire ; vide = dictionnaire seul", "Включает онлайн-перевод при отсутствии в словаре; пусто = только словарь", "เปิดแปลออนไลน์เมื่อไม่มีในพจนานุกรม; เว้นว่าง = พจนานุกรมเท่านั้น", "Ebligas retan tradukon kiam mankas vortaro; malplena = nur vortaro"],
    "translateHint": ["离线词典 + 在线翻译 · 双向互译 · 免语法讲解", "Offline dictionary + online · bidirectional · no grammar", "オフライン辞書+オンライン・双方向・文法説明なし", "오프라인 사전+온라인·양방향·문법 설명 없음", "Diccionario offline + online · bidireccional · sin gramática", "Offline-Wörterbuch + online · bidirektional · ohne Grammatik", "Dictionnaire hors ligne + en ligne · bidirectionnel · sans grammaire", "Офлайн-словарь + онлайн · двусторонний · без грамматики", "พจนานุกรมออฟไลน์+ออนไลน์·สองทาง·ไม่มีไวยากรณ์", "Senreta vortaro + reta · dudirekta · sen gramatiko"],
}
_V21_KEYS = ["zh", "en", "ja", "ko", "es", "de", "fr", "ru", "th", "eo"]
for _i, _k in enumerate(_V21_KEYS):
    for _key, _arr in _TR.items():
        V21.setdefault(_k, {})[_key] = _arr[_i]
