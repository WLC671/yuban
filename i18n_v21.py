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


# ===== 百语匣翻译（机翻）文案 =====
_TR = {
    "translateTitle": ["百语匣翻译", "Yuban Translate", "百語匣翻訳", "어반 번역", "Yuban Traducir", "Yuban Übersetzen", "Yuban Traduire", "Юбан-перевод", "ยูบาน แปล", "Yuban-Traduko"],
    "translateSub": ["在 50 门语言之间互译单字词、词组和句子", "Translate words, phrases and sentences across 50 languages", "50言語間で単語・フレーズ・文を相互翻訳", "50개 언어 간 단어·구·문장 양방향 번역", "Traduce palabras, frases y oraciones entre 50 idiomas", "Wörter, Wendungen und Sätze zwischen 50 Sprachen übersetzen", "Traduire mots, expressions et phrases entre 50 langues", "Перевод слов, фраз и предложений между 50 языками", "แปลคำ วลี และประโยคระหว่าง 50 ภาษา", "Traduku vortojn, esprimojn kaj frazojn inter 50 lingvoj"],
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
    "translateApiOff": ["词典未收录，且在线翻译暂时不可用（请检查网络）", "Not in the dictionary, and online translation is unavailable (check your connection)", "辞書に無く、オンライン翻訳も利用できません（ネット接続をご確認ください）", "사전에 없고 온라인 번역도 사용할 수 없습니다(네트워크를 확인하세요)", "No está en el diccionario y la traducción en línea no está disponible (comprueba la conexión)", "Nicht im Wörterbuch, und die Online-Übersetzung ist nicht verfügbar (Verbindung prüfen)", "Absent du dictionnaire et traduction en ligne indisponible (vérifiez la connexion)", "Нет в словаре, и онлайн-перевод недоступен (проверьте подключение)", "ไม่มีในพจนานุกรม และการแปลออนไลน์ใช้ไม่ได้ (ตรวจสอบการเชื่อมต่อ)", "Mankas en vortaro, kaj reta traduko ne disponeblas (kontrolu konekton)"],
    "bdLabel": ["百度翻译（可选）", "Baidu Translate (optional)", "百度翻訳（任意）", "바이두 번역(선택)", "Baidu Translate (opcional)", "Baidu Translate (optional)", "Baidu Traduction (facultatif)", "Baidu Translate (необязательно)", "Baidu Translate (ไม่บังคับ)", "Baidu Translate (nedeviga)"],
    "bdDesc": ["在百度翻译开放平台开通「通用翻译」后填入 AppID 与密钥；标准版每月免费 5 万字。", "Create a general-API app on the Baidu Translate platform and paste its AppID and key; the standard tier includes 50,000 characters a month free.", "百度翻訳オープンプラットフォームで「汎用翻訳」を開通し、AppID とキーを入力します。標準版は毎月 5 万字まで無料。", "바이두 번역 오픈 플랫폼에서 '일반 번역'을 개통한 뒤 AppID와 키를 입력하세요. 표준판은 월 5만 자까지 무료입니다.", "Abre la API general en la plataforma de Baidu Translate e introduce el AppID y la clave; el nivel estándar incluye 50.000 caracteres al mes gratis.", "Aktiviere die allgemeine API der Baidu-Translate-Plattform und trage AppID und Schlüssel ein; der Standardtarif enthält 50.000 Zeichen pro Monat gratis.", "Activez l'API générale sur la plateforme Baidu Traduction et saisissez l'AppID et la clé ; l'offre standard comprend 50 000 caractères par mois.", "Подключите общий API на платформе Baidu Translate и укажите AppID и ключ; тариф Standard — 50 000 символов в месяц бесплатно.", "เปิดใช้ 'การแปลทั่วไป' ในแพลตฟอร์ม Baidu Translate แล้วใส่ AppID และคีย์ แผนมาตรฐานให้ 50,000 ตัวอักษรต่อเดือนฟรี", "Aktivigu la ĝeneralan API ĉe la Baidu Translate-platformo kaj enigu AppID-on kaj ŝlosilon; la norma plano inkluzivas 50 000 signojn monate senpage."],
    "bdKey": ["密钥", "Key", "キー", "키", "Clave", "Schlüssel", "Clé", "Ключ", "คีย์", "Ŝlosilo"],
    "bdTest": ["测试连接", "Test", "接続テスト", "연결 테스트", "Probar", "Testen", "Tester", "Проверить", "ทดสอบ", "Testi"],
    "bdTesting": ["测试中…", "Testing…", "テスト中…", "테스트 중…", "Probando…", "Teste…", "Test en cours…", "Проверка…", "กำลังทดสอบ…", "Testante…"],
    "bdTestOk": ["连接成功：{r}", "Works: {r}", "接続成功：{r}", "연결 성공: {r}", "Conexión correcta: {r}", "Verbindung OK: {r}", "Connexion réussie : {r}", "Успешно: {r}", "เชื่อมต่อสำเร็จ: {r}", "Funkcias: {r}"],
    "bdTestFail": ["失败：{e}", "Failed: {e}", "失敗：{e}", "실패: {e}", "Error: {e}", "Fehler: {e}", "Échec : {e}", "Ошибка: {e}", "ล้มเหลว: {e}", "Malsukcesis: {e}"],
    "bdBad": ["百度翻译未生效：{e}，已改用备用翻译", "Baidu translation failed ({e}); using the fallback", "百度翻訳が使えないため（{e}）予備の翻訳に切替", "바이두 번역이 작동하지 않아({e}) 예비 번역으로 전환", "La traducción de Baidu falló ({e}); se usa la alternativa", "Baidu-Übersetzung fehlgeschlagen ({e}); Ersatz wird genutzt", "La traduction Baidu a échoué ({e}) ; traduction de secours utilisée", "Перевод через Baidu не сработал ({e}); используется запасной вариант", "การแปล Baidu ล้มเหลว ({e}) จึงใช้การแปลสำรอง", "Baidu-traduko malsukcesis ({e}); oni uzas rezervan tradukon"],
    "translateHint": ["离线词典 + 在线翻译 · 双向互译 · 免语法讲解", "Offline dictionary + online · bidirectional · no grammar", "オフライン辞書+オンライン・双方向・文法説明なし", "오프라인 사전+온라인·양방향·문법 설명 없음", "Diccionario offline + online · bidireccional · sin gramática", "Offline-Wörterbuch + online · bidirektional · ohne Grammatik", "Dictionnaire hors ligne + en ligne · bidirectionnel · sans grammaire", "Офлайн-словарь + онлайн · двусторонний · без грамматики", "พจนานุกรมออฟไลน์+ออนไลน์·สองทาง·ไม่มีไวยากรณ์", "Senreta vortaro + reta · dudirekta · sen gramatiko"],
    "setTranslate": ["翻译", "Translate", "翻訳", "번역", "Traducir", "Übersetzen", "Traduire", "Перевод", "แปลภาษา", "Traduki"],
    "trOfflineLabel": ["优先使用离线词典", "Prefer offline dictionary", "オフライン辞書を優先", "오프라인 사전 우선", "Preferir diccionario sin conexión", "Offline-Wörterbuch bevorzugen", "Privilégier le dictionnaire hors ligne", "Приоритет офлайн-словаря", "เลือกใช้พจนานุกรมออฟไลน์ก่อน", "Preferi malretan vortaron"],
    "trNotRec": ["不推荐", "Not recommended", "非推奨", "권장하지 않음", "No recomendado", "Nicht empfohlen", "Non recommandé", "Не рекомендуется", "ไม่แนะนำ", "Ne rekomendata"],
    "trOfflineDesc": ["不再联网翻译，只查内置词典；词典未收录的词会直接查不到。", "No online lookup — only the built-in dictionary; words outside it will not be translated.", "オンライン翻訳は行わず、内蔵辞書のみを使います。収録外の語は翻訳できません。", "온라인 번역을 쓰지 않고 내장 사전만 사용합니다. 사전에 없는 단어는 번역되지 않습니다.", "Sin traducción en línea: solo el diccionario integrado; las palabras que no contiene no se traducirán.", "Keine Online-Übersetzung, nur das eingebaute Wörterbuch; nicht enthaltene Wörter werden nicht übersetzt.", "Pas de traduction en ligne : uniquement le dictionnaire intégré ; les mots absents ne seront pas traduits.", "Без онлайн-перевода — только встроенный словарь; слова вне словаря перевести не получится.", "ไม่แปลออนไลน์ ใช้เฉพาะพจนานุกรมในแอป คำที่ไม่มีจะแปลไม่ได้", "Sen reta tradukado — nur la enkonstruita vortaro; vortoj mankantaj restos netradukitaj."],
    "trOffNet": ["当前无网络连接，已临时切换至离线词典", "No network connection — switched to the offline dictionary for now", "ネット接続がないため、一時的にオフライン辞書に切り替えました", "네트워크에 연결되어 있지 않아 일시적으로 오프라인 사전으로 전환했습니다", "Sin conexión de red: se ha cambiado temporalmente al diccionario sin conexión", "Keine Netzwerkverbindung – vorübergehend auf das Offline-Wörterbuch umgeschaltet", "Pas de connexion réseau : passage temporaire au dictionnaire hors ligne", "Нет подключения к сети — временно используется офлайн-словарь", "ไม่มีการเชื่อมต่อเครือข่าย เปลี่ยนไปใช้พจนานุกรมออฟไลน์ชั่วคราว", "Mankas retkonekto — provizore uziĝas la malreta vortaro"],
    "trOffPref": ["已开启离线优先，本次未联网查询", "Offline-first is on — no online lookup was made", "オフライン優先がオンのため、オンライン検索は行いませんでした", "오프라인 우선이 켜져 있어 온라인 조회를 하지 않았습니다", "Prioridad sin conexión activada: no se consultó en línea", "Offline zuerst ist an – keine Online-Abfrage", "Priorité hors ligne activée : aucune recherche en ligne", "Включён приоритет офлайна — онлайн-запрос не выполнялся", "เปิดใช้โหมดออฟไลน์ก่อน จึงไม่ได้ค้นหาออนไลน์", "Malreta prioritato estas ŝaltita — neniu reta serĉo farita"],
    "trServices": ["联网翻译服务（可选，按顺序自动选用）", "Online translation services (optional, tried in order)", "オンライン翻訳サービス（任意・順に自動で試行）", "온라인 번역 서비스(선택, 순서대로 자동 시도)", "Servicios de traducción en línea (opcional, en orden)", "Online-Übersetzungsdienste (optional, in Reihenfolge)", "Services de traduction en ligne (facultatif, essayés dans l'ordre)", "Онлайн-сервисы перевода (необязательно, по порядку)", "บริการแปลออนไลน์ (ไม่บังคับ ลองตามลำดับ)", "Retaj tradukservoj (nedevigaj, laŭvicaj)"],
    "trServicesDesc": ["词典未命中时，按 百度 → 微软 Azure → LibreTranslate → MyMemory 依次尝试，没配置或出错的自动跳过；都不填时只用免费的 MyMemory。密钥只保存在本机存档里。", "On a dictionary miss, tries Baidu → Microsoft Azure → LibreTranslate → MyMemory in turn, skipping any unset or failing service. With nothing filled in, only the free MyMemory is used. Keys stay in your local save only.", "辞書に無い語は 百度 → Microsoft Azure → LibreTranslate → MyMemory の順に試し、未設定や失敗は自動で飛ばします。何も入力しなければ無料の MyMemory のみ。キーはこの端末の保存データにのみ保存されます。", "사전에 없는 단어는 바이두 → Microsoft Azure → LibreTranslate → MyMemory 순서로 시도하며, 설정되지 않았거나 오류가 나면 자동으로 건너뜁니다. 아무것도 입력하지 않으면 무료 MyMemory만 사용합니다. 키는 이 기기의 저장 데이터에만 보관됩니다.", "Si no está en el diccionario, se prueba en orden Baidu → Microsoft Azure → LibreTranslate → MyMemory, saltando los no configurados o con error. Sin nada relleno solo se usa MyMemory (gratis). Las claves solo se guardan localmente.", "Bei einem Trefferfehler im Wörterbuch: Baidu → Microsoft Azure → LibreTranslate → MyMemory der Reihe nach, nicht eingerichtete oder fehlerhafte werden übersprungen. Ohne Eingaben nur das kostenlose MyMemory. Schlüssel bleiben nur im lokalen Speicher.", "En cas d'absence du dictionnaire : Baidu → Microsoft Azure → LibreTranslate → MyMemory dans l'ordre, les services non configurés ou en erreur sont ignorés. Sans rien saisir, seul MyMemory (gratuit) est utilisé. Les clés restent dans la sauvegarde locale.", "Если слова нет в словаре: 百度 → Microsoft Azure → LibreTranslate → MyMemory по очереди, ненастроенные или с ошибкой пропускаются. Если ничего не заполнено — только бесплатный MyMemory. Ключи хранятся только локально.", "หากไม่มีในพจนานุกรม จะลองตามลำดับ 百度 → Microsoft Azure → LibreTranslate → MyMemory ข้ามตัวที่ไม่ได้ตั้งค่าหรือผิดพลาด ถ้าไม่กรอกอะไรเลยจะใช้ MyMemory ฟรีเท่านั้น คีย์เก็บไว้ในข้อมูลบันทึกของเครื่องนี้เท่านั้น", "Se la vorto mankas en la vortaro, oni provas laŭorde: Baidu → Microsoft Azure → LibreTranslate → MyMemory, preterlasante neagorditajn aŭ erarajn. Sen enigo uziĝas nur la senpaga MyMemory. Ŝlosiloj restas nur en loka konservado."],
    "azLabel": ["微软 Azure 翻译（可选）", "Microsoft Azure Translator (optional)", "Microsoft Azure Translator（任意）", "Microsoft Azure Translator(선택)", "Microsoft Azure Translator (opcional)", "Microsoft Azure Translator (optional)", "Microsoft Azure Translator (facultatif)", "Microsoft Azure Translator (необязательно)", "Microsoft Azure Translator (ไม่บังคับ)", "Microsoft Azure Translator (nedeviga)"],
    "azDesc": ["在 Azure 门户创建「AI 翻译」资源，把密钥和区域填在这里；F0 免费层每月 200 万字符，覆盖 130 多种语言。", "Create a Translator resource in the Azure portal and paste its key and region here; the F0 free tier covers 2M characters a month and 130+ languages.", "Azure ポータルで Translator リソースを作成し、キーと地域をここに入力します。F0 無料枠は月 200 万文字・130 以上の言語に対応。", "Azure 포털에서 Translator 리소스를 만든 뒤 키와 지역을 여기에 입력하세요. F0 무료 등급은 월 200만 자, 130개 이상 언어를 지원합니다.", "Crea un recurso Translator en Azure Portal e introduce aquí la clave y la región; el nivel gratuito F0 cubre 2 millones de caracteres al mes y más de 130 idiomas.", "Erstelle im Azure-Portal eine Translator-Ressource und trage Schlüssel und Region hier ein; das kostenlose F0-Kontingent umfasst 2 Mio. Zeichen pro Monat und 130+ Sprachen.", "Créez une ressource Translator dans le portail Azure et saisissez ici la clé et la région ; l'offre gratuite F0 couvre 2 millions de caractères par mois et plus de 130 langues.", "Создайте ресурс Translator на портале Azure и укажите здесь ключ и регион; бесплатный уровень F0 — 2 млн символов в месяц и 130+ языков.", "สร้างทรัพยากร Translator ในพอร์ทัล Azure แล้วใส่คีย์และภูมิภาคที่นี่ ชั้นฟรี F0 รองรับ 2 ล้านตัวอักษรต่อเดือนและกว่า 130 ภาษา", "Kreu Translator-rimedon en la Azure-portalo kaj enigu ŝlosilon kaj regionon ĉi tie; la senpaga F0-nivelo kovras 2 milionojn da signoj monate kaj 130+ lingvojn."],
    "azKey": ["密钥", "Key", "キー", "키", "Clave", "Schlüssel", "Clé", "Ключ", "คีย์", "Ŝlosilo"],
    "azRegion": ["区域，如 eastasia", "Region, e.g. eastasia", "地域（例: eastasia）", "지역(예: eastasia)", "Región, p. ej. eastasia", "Region, z. B. eastasia", "Région, p. ex. eastasia", "Регион, напр. eastasia", "ภูมิภาค เช่น eastasia", "Regiono, ekz. eastasia"],
    "libreLabel": ["LibreTranslate（自建，可选）", "LibreTranslate (self-hosted, optional)", "LibreTranslate（自前、任意）", "LibreTranslate(자체 호스팅, 선택)", "LibreTranslate (propio, opcional)", "LibreTranslate (selbst gehostet, optional)", "LibreTranslate (auto-hébergé, facultatif)", "LibreTranslate (свой сервер, необязательно)", "LibreTranslate (โฮสต์เอง, ไม่บังคับ)", "LibreTranslate (memhejmigita, nedeviga)"],
    "libreDesc": ["填入自托管的 LibreTranslate 地址，请求发到 /translate；公共实例多有限流，建议自建（Docker 一行即可）。", "Enter your own LibreTranslate address; requests go to /translate. Public instances are usually rate-limited, so self-hosting is recommended (one Docker command).", "自前の LibreTranslate のアドレスを入力します（/translate に送信）。公開インスタンスは制限が多いため自前をおすすめします（Docker 1 行）。", "직접 호스팅한 LibreTranslate 주소를 입력하세요(/translate로 전송). 공개 인스턴스는 대개 제한이 있어 자체 호스팅을 권장합니다(Docker 한 줄).", "Introduce tu dirección de LibreTranslate; las peticiones van a /translate. Las instancias públicas suelen estar limitadas, así que se recomienda alojarlo tú (una línea de Docker).", "Gib deine eigene LibreTranslate-Adresse ein; Anfragen gehen an /translate. Öffentliche Instanzen sind meist limitiert – Selbsthosting empfohlen (eine Docker-Zeile).", "Saisissez l'adresse de votre LibreTranslate ; les requêtes vont vers /translate. Les instances publiques sont souvent limitées, l'auto-hébergement est conseillé (une ligne Docker).", "Укажите адрес своего LibreTranslate; запросы идут на /translate. Публичные экземпляры обычно ограничены, лучше поднять свой (одна строка Docker).", "ใส่ที่อยู่ LibreTranslate ของคุณเอง คำขอจะส่งไปที่ /translate อินสแตนซ์สาธารณะมักจำกัด แนะนำโฮสต์เอง (Docker บรรทัดเดียว)", "Enigu vian propran LibreTranslate-adreson; petoj iras al /translate. Publikaj instaloj kutime estas limigitaj, do memhejmigo rekomendatas (unu linio da Docker)."],
    "libreUrl": ["服务器地址，如 https://translate.example.com", "Server URL, e.g. https://translate.example.com", "サーバーURL（例 https://translate.example.com）", "서버 주소(예 https://translate.example.com)", "Dirección del servidor, p. ej. https://translate.example.com", "Server-URL, z. B. https://translate.example.com", "URL du serveur, p. ex. https://translate.example.com", "Адрес сервера, напр. https://translate.example.com", "ที่อยู่เซิร์ฟเวอร์ เช่น https://translate.example.com", "Servila URL, ekz. https://translate.example.com"],
    "libreKey": ["API Key（可选）", "API key (optional)", "APIキー（任意）", "API 키(선택)", "Clave API (opcional)", "API-Schlüssel (optional)", "Clé API (facultatif)", "API-ключ (необязательно)", "API Key (ไม่บังคับ)", "API-ŝlosilo (nedeviga)"],
    "myLabel": ["MyMemory 免费翻译（无需配置，最后兜底）", "MyMemory free translation (no setup, last resort)", "MyMemory 無料翻訳（設定不要・最後の予備）", "MyMemory 무료 번역(설정 불필요, 최종 대비)", "MyMemory traducción gratuita (sin configurar, último recurso)", "MyMemory kostenlose Übersetzung (ohne Einrichtung, letzte Reserve)", "MyMemory traduction gratuite (sans configuration, dernier recours)", "Бесплатный MyMemory (без настройки, последний резерв)", "MyMemory แปลฟรี (ไม่ต้องตั้งค่า ตัวสำรองสุดท้าย)", "MyMemory senpaga tradukado (sen agordo, lasta rezervo)"],
    "myDesc": ["公共免费接口，匿名每天约 5000 字，无需任何密钥；质量一般，只在前面的服务都不可用时使用。", "Free public API, about 5,000 characters a day anonymously, no key needed; quality is basic and it is used only when the services above are unavailable.", "無料の公開API。匿名で1日約5000文字、キー不要。品質は標準的で、上のサービスがすべて使えないときのみ使用します。", "무료 공개 API로 익명 하루 약 5000자, 키가 필요 없습니다. 품질은 보통이며 위 서비스가 모두 불가능할 때만 사용합니다.", "API pública gratuita, unos 5000 caracteres al día de forma anónima y sin clave; calidad básica, solo se usa si los servicios anteriores no están disponibles.", "Kostenlose öffentliche API, anonym etwa 5.000 Zeichen pro Tag, kein Schlüssel nötig; einfache Qualität, wird nur genutzt, wenn die Dienste oben nicht verfügbar sind.", "API publique gratuite, environ 5 000 caractères par jour en anonyme, sans clé ; qualité basique, utilisée seulement si les services ci-dessus sont indisponibles.", "Бесплатный публичный API: около 5000 символов в день анонимно, без ключа; качество базовое, используется только если сервисы выше недоступны.", "API สาธารณะฟรี ประมาณ 5,000 ตัวอักษรต่อวันแบบไม่ระบุตัวตน ไม่ต้องใช้คีย์ คุณภาพพื้นฐาน ใช้เมื่อบริการด้านบนใช้ไม่ได้เท่านั้น", "Senpaga publika API, ĉirkaŭ 5000 signoj tage anonime, sen ŝlosilo; baza kvalito, uziĝas nur kiam la servoj supraj ne disponeblas."],
    "trBad": ["{n}未生效：{e}，已改用备用翻译", "{n} failed ({e}); using the fallback", "{n} が使えないため（{e}）予備の翻訳に切替", "{n}이(가) 작동하지 않아({e}) 예비 번역으로 전환", "{n} falló ({e}); se usa la alternativa", "{n} fehlgeschlagen ({e}); Ersatz wird genutzt", "{n} a échoué ({e}) ; traduction de secours utilisée", "{n} не сработал ({e}); используется резервный вариант", "{n} ล้มเหลว ({e}) จึงใช้การแปลสำรอง", "{n} malsukcesis ({e}); uziĝas rezerva traduko"],
    "bdName": ["百度翻译", "Baidu", "百度翻訳", "바이두", "Baidu", "Baidu", "Baidu", "Baidu", "Baidu", "Baidu"],
    "azName": ["微软 Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure", "Microsoft Azure"],
    "iconLabel": ["应用图标", "App icon", "アプリアイコン", "앱 아이콘", "Icono de la app", "App-Symbol", "Icône de l'application", "Значок приложения", "ไอคอนแอป", "Aplikacia ikono"],
    "iconDesc": ["选择显示在窗口、任务栏和浏览器标签上的图标，配色取自各门语言的徽章主题色；默认是百语匣原图标。", "Pick the icon shown in the window, taskbar and browser tab. Colours come from each language's badge; the default is the original Yuban icon.", "ウィンドウ・タスクバー・ブラウザタブに表示されるアイコンを選べます。色は各言語のバッジのテーマ色から。既定は元の百語匣アイコンです。", "창, 작업 표시줄, 브라우저 탭에 표시되는 아이콘을 고릅니다. 색상은 각 언어 배지의 테마색이며 기본값은 원래의 Yuban 아이콘입니다.", "Elige el icono que se muestra en la ventana, la barra de tareas y la pestaña del navegador; los colores salen del distintivo de cada idioma. Por defecto, el icono original de Yuban.", "Wähle das Symbol für Fenster, Taskleiste und Browser-Tab; die Farben stammen vom Sprach-Badge. Standard ist das ursprüngliche Yuban-Symbol.", "Choisissez l'icône affichée dans la fenêtre, la barre des tâches et l'onglet du navigateur ; les couleurs viennent du badge de chaque langue. Par défaut, l'icône d'origine de Yuban.", "Выберите значок для окна, панели задач и вкладки браузера; цвета берутся из значка языка. По умолчанию — исходный значок Yuban.", "เลือกไอคอนที่แสดงในหน้าต่าง แถบงาน และแท็บเบราว์เซอร์ สีมาจากสีประจำภาษานั้น ค่าเริ่มต้นคือไอคอน Yuban เดิม", "Elektu la ikonon montratan en fenestro, taskobreto kaj retfoliaro; la koloroj venas el la insigno de ĉiu lingvo. Defaŭlte estas la origina Yuban-ikono."],
    "iconDefault": ["默认", "Default", "既定", "기본", "Predeterminado", "Standard", "Par défaut", "По умолчанию", "ค่าเริ่มต้น", "Defaŭlta"],
    "iconTextLabel": ["图标文字（母语）", "Icon text (native language)", "アイコンの文字（母語）", "아이콘 글자(모국어)", "Texto del icono (idioma)", "Symboltext (Muttersprache)", "Texte de l'icône (langue)", "Текст значка (язык)", "ข้อความบนไอคอน (ภาษาแม่)", "Ikona teksto (denaska lingvo)"],
    "iconTextDesc": ["让「百语匣」用不同语言的写法出现在图标上，不改主题色", "Shows the name in another language's script on the icon, keeping the theme colour", "「百語匣」を別の言語の表記でアイコンに表示（テーマ色はそのまま）", "'어반'을 다른 언어 표기로 아이콘에 표시(테마 색 유지)", "Muestra «yuban» en la escritura de otro idioma sin cambiar el color", "Zeigt den Namen in der Schrift einer anderen Sprache, Farbe bleibt", "Affiche le nom dans l'écriture d'une autre langue, couleur inchangée", "Показывает название письменностью другого языка, цвет не меняется", "แสดงชื่อในอักษรของภาษาอื่นโดยไม่เปลี่ยนสีธีม", "Montras la nomon en skribo de alia lingvo, koloro restas"],
    "iconColorLabel": ["图标主题色", "Icon colour", "アイコンのテーマ色", "아이콘 테마색", "Color del icono", "Symbolfarbe", "Couleur de l'icône", "Цвет значка", "สีธีมของไอคอน", "Ikona koloro"],
    "iconColorDesc": ["选一门语言的主题色：外面的图标和应用内主色一起变，默认是品牌紫", "Pick a language colour: the external icon and the app's accent colour change together; default is brand purple", "言語のテーマ色を選択。外のアイコンとアプリ内のメインカラーが一緒に変わります（既定はブランド紫）", "언어 테마색을 선택하세요. 바깥 아이콘과 앱 안의 주 색상이 함께 바뀌며 기본은 브랜드 보라색입니다", "Elige el color de un idioma: cambian el icono externo y el color principal de la app; por defecto, morado de marca", "Wähle eine Sprachfarbe: Außensymbol und Akzentfarbe der App ändern sich gemeinsam; Standard ist Markenlila", "Choisissez la couleur d'une langue : l'icône externe et la couleur principale de l'app changent ensemble ; par défaut, violet de marque", "Выберите цвет языка: внешний значок и основной цвет приложения меняются вместе; по умолчанию — фирменный фиолетовый", "เลือกสีประจำภาษา ทั้งไอคอนด้านนอกและสีหลักในแอปจะเปลี่ยนตาม ค่าเริ่มต้นคือม่วงประจำแบรนด์", "Elektu lingvan koloron: la ekstera ikono kaj la ĉefa koloro de la apo ŝanĝiĝas kune; defaŭlte estas la marka viola"],
    "iconColorDefault": ["默认紫", "Purple", "既定の紫", "기본 보라", "Morado", "Lila", "Violet", "Фиолетовый", "ม่วงเริ่มต้น", "Viola"],
    "iconPreview": ["当前外部图标预览", "Current external icon preview", "現在の外部アイコンピュー", "현재 외부 아이콘 미리보기", "Vista previa del icono externo", "Vorschau des externen Symbols", "Aperçu de l'icône externe", "Предпросмотр внешнего значка", "ตัวอย่างไอคอนภายนอกปัจจุบัน", "Nuna antaŭrigardo de ekstera ikono"],
    "iconPreviewNote": ["换主题色时，应用内主色与选中态一起变；图标文字保持白色，不跟颜色走。", "Changing the colour also updates the in-app accent and selection states; the icon text stays white.", "テーマ色を変えるとアプリ内のメインカラーと選択状態も一緒に変わります。アイコンの文字は白のままです。", "테마색을 바꾸면 앱 안의 주 색상과 선택 상태도 함께 바뀝니다. 아이콘 글자는 흰색을 유지합니다.", "Al cambiar el color también cambian el color principal y la selección de la app; el texto del icono sigue en blanco.", "Mit der Farbe ändern sich auch Akzentfarbe und Auswahlzustände der App; der Symboltext bleibt weiß.", "Changer la couleur modifie aussi la couleur principale et les états sélectionnés de l'app ; le texte de l'icône reste blanc.", "При смене цвета меняются основной цвет и выделение в приложении; текст значка остаётся белым.", "เมื่อเปลี่ยนสี สีหลักและการเลือกในแอปจะเปลี่ยนตาม ข้อความบนไอคอนยังเป็นสีขาว", "Ŝanĝi la koloron ankaŭ ŝanĝas la ĉefan koloron kaj selektostatojn de la apo; la ikona teksto restas blanka."],
    "newTag": ["新", "New", "新着", "신규", "Nuevo", "Neu", "Nouveau", "Новое", "ใหม่", "Nova"],
}
_V21_KEYS = ["zh", "en", "ja", "ko", "es", "de", "fr", "ru", "th", "eo"]
for _i, _k in enumerate(_V21_KEYS):
    for _key, _arr in _TR.items():
        V21.setdefault(_k, {})[_key] = _arr[_i]
