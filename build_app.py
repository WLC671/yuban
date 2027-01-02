# -*- coding: utf-8 -*-
"""把课程数据、单元主题、语言元数据、音频、i18n 文案注入模板，生成自包含 HTML。"""
import base64
import json
import os

from curriculum import COURSES, LANGS, TOPICS
from i18n_data import UI, UI_LANGS as BASE_LANGS
from i18n_fr_ru import FR, RU, TOPIC_FR, TOPIC_RU
from i18n_th_eo import EO, TH
from i18n_v2 import V2
from i18n_v21 import V21
from i18n_more import MORE
from lang_names import LOCAL_NAMES
from brand_names import BRAND
from proper_nouns import NORM_PROPER as PROPER_NOUNS
from translate_data import build_dict as _build_dict

VERSION = "3.5"

# 之后陆续上线的活动语言（只显示名字，做一门加一门）；夏威夷语已在 2.1 正式上线
ACTIVITY_SOON = ["Kernewek"]

# 2.1 顶栏 logo：随当前目标语言变字样（用该语言自己的文字写品牌字样，如 yuban / 语伴）；图标文字取首字「语」
# 底色沿用选语言界面 .badge.<lang> 的渐变，所以图标和卡片一眼对得上。
LOGOS = {
    "zh": "语", "yue": "語", "en": "yuban", "ja": "ゴバン", "ko": "어반",
    "es": "yuban", "de": "yuban", "fr": "yuban", "ru": "юбан", "th": "ยูบาน",
    "eo": "yuban",
    "ain": "ユバン", "bo": "ཡུ་བན", "mn": "ᠶᠤᠪᠠᠨ", "ug": "يۇبان",
    "za": "yuban", "ii": "yuban", "khb": "yuban", "hea": "yuban", "kmc": "yuban",
    "tji": "yuban",
    "ta": "யுபான்", "bn": "যুবান", "gu": "યુબાન", "mr": "युबान", "ur": "یوبان",
    "vi": "yuban", "ar": "يوبان", "fa": "یوبان", "ha": "yuban", "ckb": "یوبان",
    "ps": "یوبان", "sw": "yuban", "yo": "yuban", "ig": "yuban", "am": "ዩባን",
    "gn": "yuban", "qu": "yuban", "id": "yuban", "fil": "yuban", "jv": "yuban",
    "haw": "yuban",
    # 3.0 新增：方言与盲文
    "sh": "语", "sc": "语", "nan": "语", "hak": "语",
    "teo": "语", "wz": "语", "nt": "语", "brl": "⠽⠥⠃⠁⠝",
    # 3.1 追加：30 门欧洲 / 中亚 / 东南亚 / 原住民语言
    "is": "yuban", "fo": "yuban", "cy": "yuban", "ga": "yuban", "gd": "yuban",
    "eu": "yuban", "ca": "yuban", "gl": "yuban", "sl": "yuban", "lt": "yuban",
    "lv": "yuban", "et": "yuban", "fi": "yuban", "hu": "yuban", "mt": "yuban",
    "kk": "юбан", "ky": "юбан", "tg": "юбан",
    "lo": "ຍູບານ", "km": "យូបាន", "my": "ယူဘန်", "si": "යුබාන්", "ne": "युबान", "dz": "ཡུ་བན",
    "so": "yuban", "zu": "yuban", "xh": "yuban", "nv": "yuban", "ay": "yuban", "mi": "yuban",
}

# 3.4 修订：图标文字变体里的界面语言改取各自品牌名（见 brand_names.py）；
# 方言 / 盲文等非界面语言（sh、sc、nan、hak、teo、wz、nt、brl）保留原值。
for _k, _n in BRAND.items():
    if _k in LOGOS:
        LOGOS[_k] = _n

# 新增文案：key -> [zh, en, ja, ko, es, de]（fr/ru 见 i18n_fr_ru）
EXTRA = {
    "continueLearning": [
        "继续学习", "Continue learning", "学習を続ける", "계속 학습하기",
        "Seguir aprendiendo", "Weiterlernen"],
    "levelCards":   ["{n} 张卡片", "{n} cards", "{n} 枚のカード", "{n}장 카드",
                     "{n} tarjetas", "{n} Karten"],
    "lessonWord":   ["第 {n} 课", "Lesson {n}", "第 {n} 課", "{n}과", "Lección {n}", "Lektion {n}"],
    "toastNativeKeep": [
        "母语已换成 {lang}，界面和当前课程都已切换，学习进度全部保留",
        "Native language set to {lang}. Interface and course kept, all progress saved",
        "母語を {lang} に変更しました。画面もコースもそのまま、進捗は保持されます",
        "모국어를 {lang}(으)로 변경했습니다. 화면과 코스는 유지되고 진도는 보존됩니다",
        "Idioma nativo: {lang}. Interfaz y curso mantenidos, progreso guardado",
        "Muttersprache: {lang}. Oberfläche und Kurs bleiben, Fortschritt gespeichert"],
    "toastNativeConflict": [
        "{lang} 现在是你的母语。这门课的进度已完整保留，请选一门新的目标语言",
        "{lang} is now your native language. Its progress is saved — pick a new course",
        "{lang} が母語になりました。このコースの進捗は保存済みです。新しいコースを選んでください",
        "{lang}이(가) 모국어가 되었습니다. 진도는 저장되었습니다. 새 코스를 선택하세요",
        "Ahora {lang} es tu lengua nativa. El progreso está guardado: elige otro curso",
        "{lang} ist jetzt deine Muttersprache. Fortschritt gespeichert — wähle einen neuen Kurs"],
    "goalCards":    ["{n} 张/天", "{n}/day", "{n} 枚/日", "{n}장/일",
                     "{n}/día", "{n}/Tag"],

    # —— 阶段（初学→大师）——
    "stageQ":       ["你大概是什么水平？", "What level are you at?", "今のレベルはどのくらいですか？",
                     "현재 수준은 어느 정도인가요?", "¿Cuál es tu nivel actual?",
                     "Auf welchem Niveau bist du?"],
    "stageSub":     ["选一个起点，各阶段独立记进度，之后随时能换",
                     "Pick a starting point. Each stage keeps its own progress, and you can switch anytime.",
                     "開始地点を選んでください。段階ごとに進捗を保存し、いつでも変更できます。",
                     "시작 지점을 고르세요. 단계별로 진도가 따로 저장되고 언제든 바꿀 수 있습니다.",
                     "Elige un punto de partida. Cada etapa guarda su propio progreso y puedes cambiarla cuando quieras.",
                     "Wähle einen Einstieg. Jede Stufe speichert ihren eigenen Fortschritt, wechseln jederzeit möglich."],
    "stage1":       ["初学", "Beginner", "入門", "입문", "Principiante", "Anfänger"],
    "stage2":       ["略懂", "Elementary", "初級", "초급", "Elemental", "Grundlagen"],
    "stage3":       ["老手", "Intermediate", "中級", "중급", "Intermedio", "Mittelstufe"],
    "stage4":       ["高手", "Advanced", "上級", "고급", "Avanzado", "Fortgeschritten"],
    "stage5":       ["大师", "Master", "達人", "달인", "Maestro", "Meister"],
    "stageDesc1":   ["从字母和发音起步，一关一关打基础",
                     "Start with the alphabet and sounds, building basics level by level",
                     "文字と発音から始め、一関ずつ基礎を固めます",
                     "문자와 발음부터 시작해 한 관씩 기초를 쌓습니다",
                     "Empieza con el alfabeto y los sonidos, base por base",
                     "Beginne mit Alphabet und Lauten, Grundlage für Grundlage"],
    "stageDesc2":   ["日常高频词：家人、食物、颜色、时间",
                     "Everyday high-frequency words: family, food, colors, time",
                     "日常でよく使う語彙：家族・食べ物・色・時間",
                     "일상 고빈도 어휘: 가족, 음식, 색, 시간",
                     "Palabras cotidianas: familia, comida, colores, tiempo",
                     "Alltagswortschatz: Familie, Essen, Farben, Zeit"],
    "stageDesc3":   ["能聊身边的事：身体、购物、住家、出行",
                     "Talk about your surroundings: body, shopping, home, transport",
                     "身近な話題：体・買い物・住まい・移動",
                     "주변 이야기: 몸, 쇼핑, 집, 이동",
                     "Habla de tu entorno: cuerpo, compras, casa, transporte",
                     "Über den Alltag sprechen: Körper, Einkaufen, Wohnen, Verkehr"],
    "stageDesc4":   ["表达感受与观点，应付工作和突发状况",
                     "Express feelings and opinions, handle work and surprises",
                     "感情と意見を伝え、仕事や急な出来事に対応",
                     "감정과 의견을 표현하고 일과 돌발 상황을 처리",
                     "Expresa emociones y opiniones, resuelve trabajo e imprevistos",
                     "Gefühle und Meinungen ausdrücken, Arbeit und Unerwartetes meistern"],
    "stageDesc5":   ["长句、习语与地道表达，接近母语者",
                     "Long sentences, idioms and natural phrasing — near-native",
                     "長文・慣用句・自然な言い回しで母語話者に近づく",
                     "긴 문장, 관용구, 자연스러운 표현으로 원어민에 가까워지기",
                     "Frases largas, modismos y expresiones naturales, casi nativo",
                     "Lange Sätze, Redewendungen und natürlicher Ausdruck — fast muttersprachlich"],
    "stageUnits":   ["单元 {a}–{b}", "Units {a}–{b}", "ユニット {a}–{b}", "유닛 {a}–{b}",
                     "Unidades {a}–{b}", "Einheiten {a}–{b}"],
    "stageRange":   ["{s} 阶段 · {u} 单元", "{s} stages · {u} units", "{s} 段階 · {u} ユニット",
                     "{s}단계 · {u}유닛", "{s} etapas · {u} unidades", "{s} Stufen · {u} Einheiten"],
    "changeStage":  ["切换阶段", "Change stage", "段階を変更", "단계 변경", "Cambiar etapa", "Stufe wechseln"],
    "stageCurrent": ["当前阶段", "Current stage", "現在の段階", "현재 단계", "Etapa actual", "Aktuelle Stufe"],
    "stageDone":    ["已学 {n}/{t} 关", "{n}/{t} levels done", "{n}/{t} 関クリア", "{n}/{t}관 완료",
                     "{n}/{t} niveles hechos", "{n}/{t} Stufen geschafft"],
    "stageNew":     ["从这个阶段开始", "Start here", "ここから開始", "여기서 시작",
                     "Empezar aquí", "Hier starten"],
    "toastStage":   ["已切换到「{stage}」，接着这里的进度学",
                     "Switched to {stage} — resuming its progress",
                     "「{stage}」に切り替えました。この段階の続きから再開します",
                     "{stage}(으)로 바꿨습니다. 이 단계 진도부터 이어집니다",
                     "Cambiado a {stage}: sigue su progreso",
                     "Zu {stage} gewechselt — Fortschritt wird fortgesetzt"],
    "stageCleared": ["这个阶段全部通关了", "Stage cleared!", "この段階を全クリア！",
                     "이 단계를 모두 통과했습니다!", "¡Etapa completada!", "Diese Stufe ist geschafft!"],
    "stageClearedSub": ["换到下一个阶段接着学，或留下复习",
                        "Move to the next stage, or stay and review",
                        "次の段階へ進むか、ここで復習しましょう",
                        "다음 단계로 넘어가거나 여기서 복습하세요",
                        "Pasa a la siguiente etapa o repasa aquí",
                        "Zur nächsten Stufe wechseln oder hier wiederholen"],
    "nextStage":    ["进入「{stage}」阶段", "Go to {stage}", "「{stage}」へ進む",
                     "{stage} 단계로", "Ir a {stage}", "Zu {stage}"],
    "resetStage":   ["重置本阶段进度（{stage}）", "Reset this stage's progress ({stage})",
                     "この段階の進捗をリセット（{stage}）", "이 단계 진도 초기화 ({stage})",
                     "Reiniciar el progreso de esta etapa ({stage})",
                     "Fortschritt dieser Stufe zurücksetzen ({stage})"],
    "resetStageDesc": ["只清空当前阶段的解锁和成绩，其他阶段不动",
                       "Only clears this stage's unlocks and scores; other stages untouched",
                       "現在の段階の解除と成績だけ消します。他の段階はそのまま",
                       "현재 단계의 해제와 점수만 지웁니다. 다른 단계는 그대로",
                       "Solo borra esta etapa; las demás no cambian",
                       "Löscht nur diese Stufe; andere bleiben unberührt"],

    # —— 活动语言 / 管理员版 ——
    "activitySection": ["活动语言（限时小课包）", "Event languages (limited packs)",
                        "イベント言語（期間限定ミニコース）", "이벤트 언어 (한정 미니 코스)",
                        "Lenguas de evento (packs limitados)", "Event-Sprachen (kleine Pakete)"],
    "activityNote": ["只开一个小课包，挑最常用的说法，学完能聊上两句",
                     "A small pack of the most useful phrases — enough to chat a little",
                     "小さな課だけ。よく使う言い方に絞って、学び終えれば少し話せます",
                     "작은 코스만. 가장 자주 쓰는 표현만 골라 배우면 간단히 대화할 수 있습니다",
                     "Solo 10 unidades con lo más usado: suficiente para conversar un poco",
                     "Nur 10 Einheiten mit dem Wichtigsten — genug für ein kleines Gespräch"],
    "activityTag":  ["活动", "Event", "イベント", "이벤트", "Evento", "Event"],
    "activityStageDesc": ["后半段的常用词：食物、动物、身体、动作、打招呼",
                          "The rest of the everyday words: food, animals, body, actions, greetings",
                          "残りの常用語：食べ物・動物・体・動作・あいさつ",
                          "나머지 일상 단어: 음식, 동물, 몸, 동작, 인사",
                          "El resto de palabras básicas: comida, animales, cuerpo, acciones, saludos",
                          "Die übrigen Alltagswörter: Essen, Tiere, Körper, Handlungen, Begrüßung"],
    "comingSoon":   ["更多活动语言陆续更新：", "More event languages coming:",
                     "イベント言語は順次追加：", "이벤트 언어는 계속 추가됩니다:",
                     "Más lenguas de evento muy pronto:", "Weitere Event-Sprachen folgen:"],
    "adminTag":     ["管理员版", "Admin", "管理者版", "관리자판", "Versión admin", "Admin-Version"],
    "adminSection": ["管理员功能", "Admin tools", "管理者機能", "관리자 기능",
                     "Herramientas de admin", "Admin-Werkzeuge"],
    "adminUnlockAll": ["一键全部通关", "Unlock everything", "すべてクリアにする",
                       "전부 클리어", "Desbloquear todo", "Alles freischalten"],
    "adminUnlockDesc": ["破解版：任何关卡都能直接进，测验一律判及格",
                        "Unlocked build: every level opens directly and every quiz passes",
                        "解除版：どの関も直接入れ、クイズは必ず合格",
                        "해제판: 모든 관에 바로 입장하고 퀴즈는 무조건 통과",
                        "Versión desbloqueada: cualquier nivel se abre y todo test aprueba",
                        "Freigeschaltete Version: jede Stufe direkt zugänglich, jeder Test bestanden"],

    # —— 新词 / 复习标记 ——
    "newWord":      ["新词", "New", "新しい語", "새 단어", "Nueva", "Neu"],
    "reviewTag":    ["复习", "Review", "復習", "복습", "Repaso", "Wiederholung"],
    "newRev":       ["{a} 新 · {b} 复习", "{a} new · {b} review", "新{a}・復習{b}",
                     "새 {a} · 복습 {b}", "{a} nuevas · {b} repaso",
                     "{a} neu · {b} Wiederholung"],
    "reviewWrong":  ["复习错题（{n}）", "Review mistakes ({n})", "間違いを復習（{n}）",
                     "오답 복습 ({n})", "Repasar errores ({n})", "Fehler wiederholen ({n})"],
    "reviewNothing": ["还没有需要复习的词，先去闯几关",
                      "Nothing to review yet — clear a few levels first",
                      "復習する語はまだありません。まず関を進めよう",
                      "아직 복습할 단어가 없습니다. 먼저 관을 진행하세요",
                      "Aún no hay nada que repasar: avanza algunos niveles",
                      "Noch nichts zu wiederholen – mach erst ein paar Stufen"],
    "passedNoQuiz": ["这关已通关，不用再测验", "Already cleared — no quiz needed",
                     "この関は合格済み、クイズは不要", "이미 통과한 관이라 퀴즈는 필요 없습니다",
                     "Nivel superado: no hace falta repetir el test",
                     "Bereits bestanden – kein Test nötig"],
    "requiz":       ["再测一次（冲星）", "Retake quiz (farm stars)", "もう一度テスト（星ねらい）",
                     "다시 테스트 (별 노리기)", "Repetir test (por estrellas)",
                     "Test wiederholen (für Sterne)"],
    "reviewLeft":   ["还剩 {n} 个错题待复习", "{n} mistakes left to review",
                     "復習待ちの誤りは残り {n} 個", "복습할 오답 {n}개 남음",
                     "Quedan {n} errores por repasar", "Noch {n} Fehler zu wiederholen"],
    "reviewClearAll": ["错题都清干净了", "All mistakes cleared", "誤りはすべて解消",
                       "오답을 모두 정리했습니다", "Todos los errores resueltos",
                       "Alle Fehler abgehakt"],

    # —— 卡片类型（词 / 词组 / 语法 / 句子）与拼句题 ——
    "kindWord":     ["词", "Word", "単語", "단어", "Palabra", "Wort"],
    "kindPhrase":   ["词组", "Phrase", "熟語", "구", "Frase", "Wendung"],
    "kindGrammar":  ["语法", "Grammar", "文法", "문법", "Gramática", "Grammatik"],
    "kindSentence": ["句子", "Sentence", "文", "문장", "Oración", "Satz"],
    "gExample":     ["例句", "Example", "例文", "예문", "Ejemplo", "Beispiel"],
    "qOrder":       ["把词块排成一句话", "Build the sentence", "語を並べて文を作る",
                     "단어를 배열해 문장 만들기", "Ordena la frase", "Satz bauen"],
    "qOrderHint":   ["点词块，按顺序拼出来", "Tap the words in order", "語を順番にタップ",
                     "단어를 순서대로 탭하세요", "Toca las palabras en orden",
                     "Wörter der Reihe nach tippen"],
    "qCheck":       ["检查", "Check", "確認", "확인", "Comprobar", "Prüfen"],

    # —— 存档导出 / 导入 ——
    "dataSection":  ["存档与数据", "Save data", "セーブデータ", "저장 데이터",
                     "Datos y guardado", "Daten & Sicherung"],
    "exportSave":   ["导出存档", "Export save", "セーブを書き出す", "세이브 내보내기",
                     "Exportar partida", "Spielstand exportieren"],
    "exportSaveDesc": ["生成一段存档码，复制走就能在别的设备恢复进度",
                       "Generates a code — copy it to restore this progress on another device",
                       "セーブコードを作ります。コピーすれば別の端末で復元できます",
                       "세이브 코드를 만들어 두면 다른 기기에서 복원할 수 있습니다",
                       "Genera un código; cópialo y recupera el progreso en otro dispositivo",
                       "Erzeugt einen Code – kopiert holt er den Fortschritt auf andere Geräte"],
    "importSave":   ["导入存档", "Import save", "セーブを読み込む", "세이브 가져오기",
                     "Importar partida", "Spielstand importieren"],
    "importSaveDesc": ["粘贴存档码，用它覆盖当前的进度",
                       "Paste a save code to overwrite the current progress",
                       "セーブコードを貼り付けて現在の進捗を上書きします",
                       "세이브 코드를 붙여 넣어 현재 진행도를 덮어씁니다",
                       "Pega un código para sobrescribir el progreso actual",
                       "Code einfügen und den aktuellen Fortschritt überschreiben"],
    "copyCode":     ["复制", "Copy", "コピー", "복사", "Copiar", "Kopieren"],
    "copied":       ["已复制", "Copied", "コピーしました", "복사했습니다", "Copiado", "Kopiert"],
    "importBad":    ["存档码无效，请确认复制完整", "Invalid save code — check it was copied in full",
                     "セーブコードが無効です。全体をコピーしたか確認を",
                     "세이브 코드가 올바르지 않습니다. 전체를 복사했는지 확인하세요",
                     "Código inválido: comprueba que lo copiaste entero",
                     "Ungültiger Code – prüfe, ob alles kopiert wurde"],
    "importOk":     ["存档已导入", "Save imported", "セーブを読み込みました", "세이브를 가져왔습니다",
                     "Partida importada", "Spielstand importiert"],
    "importConfirm": ["导入会覆盖当前的全部进度，确定继续吗",
                      "Importing will overwrite all current progress. Continue?",
                      "読み込むと現在の進捗はすべて上書きされます。続けますか",
                      "가져오면 현재 진행도가 모두 덮어써집니다. 계속할까요",
                      "Importar sobrescribirá todo el progreso. ¿Continuar?",
                      "Importieren überschreibt den gesamten Fortschritt. Fortfahren?"],
    # —— 3.1 修订：理科·数学 / 文言文深研 / 方言说明 ——
    "scienceTag":   ["理科", "Science", "理科", "이과", "Ciencias", "Naturwissenschaften"],
    "scienceSection": ["数学 · 物理 · 化学 · 生物",
                       "Maths · Physics · Chemistry · Biology",
                       "数学・物理・化学・生物",
                       "수학 · 물리 · 화학 · 생물",
                       "Matemáticas · Física · Química · Biología",
                       "Mathematik · Physik · Chemie · Biologie"],
    "scienceNote":  ["数学（小学—高中）· 物理 / 化学 / 生物（初中）：按人教版教材编排",
                     "Math (Grades 1–12), Physics / Chemistry / Biology (junior high): based on PEP textbooks",
                     "数学（小 1〜高 3）・物理／化学／生物（中学校）：人教版教材に沿って編成",
                     "수학(초1~고3) · 물리/화학/생물(중학): 인민교육판 교재에 맞춰 구성",
                     "Matemáticas (1.º primaria–3.º bachillerato), Física / Química / Biología (ESO): según libros PEP",
                     "Mathematik (Klasse 1–12), Physik / Chemie / Biologie (Sek I): nach PEP-Lehrbüchern"],
    "mathName":     ["数学", "Mathematics", "数学", "수학", "Matemáticas", "Mathematik"],
    "mathRange":    ["人教版 · 12 个年级", "PEP edition · 12 grades", "人教版・12 学年",
                     "인민교육판 · 12개 학년", "Edición PEP · 12 cursos", "PEP-Ausgabe · 12 Schulstufen"],
    "mathStageQ":   ["选择年级", "Choose your grade", "学年を選ぶ", "학년 선택",
                     "Elige tu curso", "Wähle deine Klassenstufe"],
    "mathStageSub": ["按人教版教材编排：小学一年级到高中三年级，共 12 个阶段",
                     "Based on the PEP textbooks: Grade 1 to Senior 3, 12 stages in all",
                     "人教版教材に沿った小学 1 年から高校 3 年までの 12 段階",
                     "인민교육판 교재에 따른 초등 1학년부터 고등 3학년까지 12단계",
                     "Según los libros PEP: de 1.º de primaria a 3.º de bachillerato, 12 cursos",
                     "Nach den PEP-Lehrbüchern: Klasse 1 bis Oberstufe 3, insgesamt 12 Stufen"],
    "moreDialectsSoon": ["以后会陆续出现更多方言",
                         "More dialects will be added over time",
                         "今後も方言を順次追加していきます",
                         "앞으로 더 많은 방언이 계속 추가됩니다",
                         "Más adelante se irán añadiendo más dialectos",
                         "Weitere Dialekte folgen nach und nach"],
    "wyReadHint":   ["先通读整篇文言文，再从中抽字词卡来学",
                     "Read the whole classical passage first, then study word cards drawn from it",
                     "まず文語文を全文読み、そこから抜き出した語句カードで学びます",
                     "먼저 문언문 전체를 읽고, 거기서 뽑은 어휘 카드로 학습합니다",
                     "Primero lee el texto clásico completo y luego estudia las tarjetas extraídas",
                     "Lies zuerst den ganzen klassischen Text und lerne dann die entnommenen Wortkarten"],
    "wyStart":      ["读完了，开始抽卡 →", "Finished reading — start cards →",
                     "読み終わった、カード開始 →", "다 읽었어요, 카드 시작 →",
                     "Terminé de leer — empezar tarjetas →", "Fertig gelesen — Karten starten →"],
    "wyTransLabel": ["现代文译文", "Modern translation", "現代語訳", "현대어 번역", "Traducción moderna", "Neuzeitliche Übersetzung"],
    "wyCardTag":    ["文言字词", "Classical word", "文語の語句", "문언 어휘", "Palabra clásica", "Klassisches Wort"],
    "wyCardsCount": ["文言抽卡 · 8 张", "Classical cards · 8", "文語カード・8 枚", "문언 카드 · 8장", "Tarjetas clásicas · 8", "Klassische Karten · 8"],
    "mathCardTag":  ["数学", "Math", "数学", "수학", "Matemáticas", "Mathe"],

    # —— 3.2：理科扩科（物理 / 化学 / 生物）+ 活动理科（小学科学 / 地理）——
    "phyName":      ["物理", "Physics", "物理", "물리", "Física", "Physik"],
    "phyRange":     ["人教版 · 初中 3 学段", "PEP · 3 junior stages", "人教版・中学 3 段階",
                     "인민교육판 · 중학 3단계", "PEP · 3 cursos de ESO", "PEP · 3 Stufen Sekundarstufe"],
    "phyTag":       ["物理", "Physics", "物理", "물리", "Física", "Physik"],
    "chemName":     ["化学", "Chemistry", "化学", "화학", "Química", "Chemie"],
    "chemRange":    ["人教版 · 初中 2 学段", "PEP · 2 junior stages", "人教版・中学 2 段階",
                     "인민교육판 · 중학 2단계", "PEP · 2 cursos de ESO", "PEP · 2 Stufen Sekundarstufe"],
    "chemTag":      ["化学", "Chemistry", "化学", "화학", "Química", "Chemie"],
    "bioName":      ["生物", "Biology", "生物", "생물", "Biología", "Biologie"],
    "bioRange":     ["人教版 · 初中 4 学段", "PEP · 4 junior stages", "人教版・中学 4 段階",
                     "인민교육판 · 중학 4단계", "PEP · 4 cursos de ESO", "PEP · 4 Stufen Sekundarstufe"],
    "bioTag":       ["生物", "Biology", "生物", "생물", "Biología", "Biologie"],
    "sciName":      ["小学科学", "Primary Science", "小学校理科", "초등 과학",
                     "Ciencia de primaria", "Naturwissenschaft (Grundschule)"],
    "sciRange":     ["小学 1–6 年级 · 6 学段", "Grades 1–6 · 6 stages", "小学 1〜6 年・6 段階",
                     "초등 1~6학년 · 6단계", "1.º–6.º de primaria · 6 cursos", "Klasse 1–6 · 6 Stufen"],
    "sciTag":       ["小学科学", "Primary Science", "小学校理科", "초등 과학", "Ciencia de primaria", "Sachkunde"],
    "geoName":      ["地理", "Geography", "地理", "지리", "Geografía", "Geografie"],
    "geoRange":     ["看风景懂原理 · 2 个主题", "Scenery & why · 2 themes", "風景としくみ・2 テーマ",
                     "풍경과 원리 · 2테마", "Paisajes y por qué · 2 temas", "Landschaften & warum · 2 Themen"],
    "geoTag":       ["地理", "Geography", "地理", "지리", "Geografía", "Geografie"],
    "sciStageQ":    ["选择学段", "Choose a stage", "段階を選ぶ", "단계 선택", "Elige una etapa", "Stufe wählen"],
    "sciStageSub":  ["按人教版教材编排，选一个学段开始，各学段独立记进度",
                     "Based on the PEP textbooks. Pick a stage to start; each keeps its own progress",
                     "人教版教材に沿って構成。段階を選んで開始、段階ごとに進捗を保存",
                     "인민교육판 교재에 맞춰 구성. 단계를 골라 시작하고 단계별로 진도를 저장",
                     "Según los libros PEP. Elige una etapa para empezar; cada una guarda su progreso",
                     "Nach den PEP-Lehrbüchern. Wähle eine Stufe; jede speichert ihren Fortschritt"],
    "actSciTag":    ["活动", "Event", "イベント", "이벤트", "Evento", "Event"],
    "actSciSection": ["活动理科", "Science Activities", "活動理科", "활동 이과", "Ciencias activas", "Naturwissenschaft zum Einstieg"],
    "actSciNote":   ["小学科学 · 地理：给理化生打底，看风景懂原理，轻松入门",
                     "Primary Science · Geography: a friendly start for physics, chemistry and biology — learn by scenery and why",
                     "小学校理科・地理：理科の土台づくり。風景からしくみを学ぶ入門",
                     "초등 과학 · 지리: 이과의 기초를 쌓고 풍경으로 원리를 배우는 입문",
                     "Ciencia de primaria · Geografía: una base amable para física, química y biología",
                     "Naturwissenschaft (Grundschule) · Geografie: ein sanfter Einstieg in Physik, Chemie und Biologie"],

    # —— 3.2：编程课（Python / C++，两门平级独立课程）——
    "codeTag":      ["编程", "Coding", "プログラミング", "코딩", "Programación", "Programmieren"],
    "codeSection":  ["编程 · Python · C++", "Coding · Python · C++", "プログラミング・Python・C++",
                     "코딩 · Python · C++", "Programación · Python · C++", "Programmieren · Python · C++"],
    "codeNote":     ["两门独立的编程课：各学各的，互不从属。点「练习」打开空白编译器自由写代码。",
                     "Two separate coding courses — independent of each other. Tap Practice to open the blank compiler.",
                     "2つの独立したプログラミングコース。それぞれ独立。練習で空のコンパイラを開いて自由に書けます。",
                     "서로 독립된 두 코딩 과정. 연습을 눌러 빈 컴파일러를 열고 자유롭게 작성하세요.",
                     "Dos cursos de programación independientes. Toca Practicar para abrir el compilador en blanco.",
                     "Zwei eigenständige Programmierkurse. Tippe Üben, um den leeren Compiler zu öffnen."],
    "codePractice": ["练习", "Practice", "練習", "연습", "Practicar", "Üben"],
    "pyName":       ["Python", "Python", "Python", "Python", "Python", "Python"],
    "pyRange":      ["入门 · 2 学段", "Basics · 2 stages", "入門・2 段階", "입문 · 2단계", "Básico · 2 cursos", "Grundlagen · 2 Stufen"],
    "pyTag":        ["Python", "Python", "Python", "Python", "Python", "Python"],
    "cppName":      ["C++", "C++", "C++", "C++", "C++", "C++"],
    "cppRange":     ["入门 · 2 学段", "Basics · 2 stages", "入門・2 段階", "입문 · 2단계", "Básico · 2 cursos", "Grundlagen · 2 Stufen"],
    "cppTag":       ["C++", "C++", "C++", "C++", "C++", "C++"],
    "codeStageQ":   ["选择阶段", "Choose a stage", "段階を選ぶ", "단계 선택", "Elige una etapa", "Stufe wählen"],
    "codeStageSub": ["基础 → 进阶，选一个阶段开始，各阶段独立记进度",
                     "Basics → Advanced. Pick a stage to start; each keeps its own progress",
                     "基礎→応用。段階を選んで開始、段階ごとに進捗を保存",
                     "기초 → 심화. 단계를 골라 시작하고 단계별로 진도를 저장",
                     "Básico → Avanzado. Elige una etapa; cada una guarda su progreso",
                     "Grundlagen → Fortgeschritten. Wähle eine Stufe; jede speichert ihren Fortschritt"],

    # —— 3.2：编译器（百语匣翻译旁边）——
    "compilerTitle": ["编译器", "Compiler", "コンパイラ", "컴파일러", "Compilador", "Compiler"],
    "compilerSub":  ["打开即空白编辑区，自由写代码、点运行：支持 Python 与 C++ 入门语法",
                     "A blank editor that's yours to fill — write and run Python or C++ basics",
                     "開くとまっさらな編集エリア。自由にコードを書いて実行：Python と C++ の基本文法に対応",
                     "열면 빈 편집기. 자유롭게 코드를 쓰고 실행: Python과 C++ 기본 문법 지원",
                     "Un editor en blanco para ti: escribe y ejecuta Python o C++ básico",
                     "Ein leerer Editor für dich – schreibe und starte Python- oder C++-Grundlagen"],
    "compilerRun":  ["运行", "Run", "実行", "실행", "Ejecutar", "Ausführen"],
    "compilerReset": ["清空", "Clear", "クリア", "비우기", "Limpiar", "Leeren"],
    "compilerOut":  ["输出", "Output", "出力", "출력", "Salida", "Ausgabe"],
    "compilerLang": ["语言", "Language", "言語", "언어", "Idioma", "Sprache"],
    "compilerHelp": ["帮助", "Help", "ヘルプ", "도움말", "Ayuda", "Hilfe"],
    "compilerHelpTitle": ["示例与语法提示", "Examples & syntax tips", "例と文法のヒント", "예제 및 문법 팁", "Ejemplos y consejos de sintaxis", "Beispiele & Syntax-Tipps"],
    "compilerPlaceholder": ["在这里自由编写代码…", "Write your code here freely…", "ここに自由にコードを書いてください…", "여기에 자유롭게 코드를 작성하세요…", "Escribe tu código aquí…", "Schreibe hier deinen Code…"],
    "compilerLesson": ["小课", "Mini lessons", "ミニレッスン", "미니 레슨", "Lecciones", "Lektionen"],
    "compilerHint": ["支持入门基础语法（变量、运算、判断、循环、列表/数组、函数），出错会提示第几行。",
                     "Supports the basics (variables, maths, if, loops, lists/arrays, functions); errors show the line number.",
                     "基本文法のみ対応（変数・計算・条件分岐・繰り返し・リスト／配列・関数）。エラーは行番号付き。",
                     "기본 문법만 지원(변수, 연산, 조건문, 반복문, 리스트/배열, 함수). 오류는 줄 번호로 표시.",
                     "Soporta lo básico (variables, cálculo, if, bucles, listas/matrices, funciones); los errores muestran la línea.",
                     "Unterstützt die Grundlagen (Variablen, Rechnen, if, Schleifen, Listen/Arrays, Funktionen); Fehler nennen die Zeile."],
    "compilerEmpty": ["还没有输出，改一改代码再点「运行」。",
                      "No output yet — edit the code and press Run.",
                      "まだ出力がありません。コードを変えて「実行」を押してください。",
                      "아직 출력이 없습니다. 코드를 고치고 '실행'을 누르세요.",
                      "Aún no hay salida: edita el código y pulsa Ejecutar.",
                      "Noch keine Ausgabe – Code ändern und „Ausführen“ drücken."],
    "compilerNote": ["语法由应用自带的迷你解释器执行，完全离线，不联网。",
                     "Runs on a built-in mini interpreter — fully offline, nothing leaves your device.",
                     "アプリ内蔵のミニインタプリタで実行。完全オフラインで通信しません。",
                     "앱 내장 미니 인터프리터로 실행. 완전 오프라인이며 통신하지 않습니다.",
                     "Se ejecuta en un mini intérprete integrado, totalmente sin conexión.",
                     "Läuft in einem eingebauten Mini-Interpreter – völlig offline."],
    "compilerNoOut": ["（程序运行结束，没有输出）",
                      "(Program finished with no output)",
                      "（プログラムは終了しましたが、出力はありません）",
                      "(프로그램이 끝났지만 출력이 없습니다)",
                      "(El programa terminó sin salida)",
                      "(Programm beendet, keine Ausgabe)"],

    # —— 3.2：主题曲播放（设置 → 关于）——
    "themeMusicLabel": ["主题曲", "Theme song", "テーマ曲", "테마곡", "Tema musical", "Titellied"],
    "themeMusicDesc": ["《Companion of Languages》（语言的伴侣）· 4 分 09 秒纯音乐 · 进入学习卡片时自动降低音量",
                       "“Companion of Languages” · 4:09 instrumental · lowers automatically when you open study cards",
                       "「Companion of Languages」・4 分 09 秒のインストゥルメンタル・学習カードを開くと自動で音量を下げます",
                       "《Companion of Languages》· 4분 09초 연주곡 · 학습 카드를 열면 자동으로 볼륨이 줄어듭니다",
                       "«Companion of Languages» · 4:09 instrumental · baja el volumen al abrir las tarjetas",
                       "„Companion of Languages“ · 4:09 Instrumental · leiser, sobald Lernkarten geöffnet sind"],
    "themeMusicPlay": ["播放主题曲", "Play theme song", "テーマ曲を再生", "테마곡 재생", "Reproducir tema", "Titellied abspielen"],
    "themeMusicPause": ["暂停主题曲", "Pause theme song", "テーマ曲を一時停止", "테마곡 일시정지", "Pausar tema", "Titellied pausieren"],
    "themeMusicFail": ["浏览器暂时不允许播放，请再点一次", "The browser blocked playback — tap again",
                       "ブラウザが再生を止めました。もう一度押してください", "브라우저가 재생을 막았습니다. 다시 눌러 주세요",
                       "El navegador bloqueó la reproducción: pulsa otra vez", "Der Browser hat die Wiedergabe blockiert – noch einmal drücken"],
    "saveNote":     ["进度存在本机；换设备或卸载重装前，先导出一份",
                     "Progress is stored on this device — export before switching devices or reinstalling",
                     "進捗は端末内に保存されます。機種変更や再インストールの前に書き出しておくと安心",
                     "진행도는 이 기기에 저장됩니다. 기기 변경이나 재설치 전에 내보내 두세요",
                     "El progreso se guarda aquí: expórtalo antes de cambiar de equipo o reinstalar",
                     "Fortschritt liegt lokal – vor Gerätewechsel oder Neuinstallation exportieren"],
    # —— 3.4：历史地图（工具页新标签）——
    "tabHistory":   ["历史地图", "History map", "歴史地図", "역사 지도", "Mapa histórico", "Geschichtskarte"],
    "histSub":      ["拖动下方时间轴或点 ▶ 播放，看四千年政权分合与疆域伸缩（夏 — 2027）",
                     "Drag the timeline or press play to watch four millennia of rising and falling powers (Xia — 2027)",
                     "下のタイムラインを動かすか再生して、四千年の政権興亡と版図の変遷を見る（夏 — 2027）",
                     "아래 시간축을 움직이거나 재생하여 4천 년 권력 흥망과 영토 변화 보기 (하 — 2027)",
                     "Arrastra la línea de tiempo o pulsa reproducir para ver cuatro milenios de potencias (Xia — 2027)",
                     "Zeitleiste ziehen oder abspielen: vier Jahrtausende Reiche und Grenzen (Xia — 2027)"],
    "histLegCap":   ["都城", "Capital", "都城", "수도", "Capital", "Hauptstadt"],
    "histLegOld":   ["古海岸 · 古湖沼", "Palaeo-coast & lakes", "古海岸・古湖沼", "옛 해안·호소", "Paleocostas y lagos", "Alte Küsten & Seen"],
    "histLegWater": ["今水系", "Rivers & lakes", "現在の水系", "현재 수계", "Ríos y lagos actuales", "Heutige Gewässer"],
    "histLegLand":  ["今陆地（未纳入）", "Modern land (not held)", "現在の陸地（版図外）", "현재 육지(판도 밖)", "Tierra actual (fuera)", "Heutiges Land (außerhalb)"],
    "histLegSea":   ["今海域", "Modern sea", "現在の海域", "현재 해역", "Mar actual", "Heutiges Meer"],
    "histPols":     ["政权与部族", "Powers & peoples", "政権と部族", "정권과 부족", "Poderes y pueblos", "Reiche & Völker"],
    "histRoleM":    ["主政权", "Main power", "主政権", "주요 정권", "Potencia principal", "Hauptmacht"],
    "histRoleR":    ["并立政权", "Rival state", "並立政権", "병립 정권", "Estado rival", "Nebenstaat"],
    "histRoleP":    ["藩属 · 羁縻", "Vassal / protectorate", "藩属・羈縻", "번속·기미", "Vasallo / protectorado", "Vasall / Protektorat"],
    "histRoleN":    ["周边 · 部族", "Neighbour / people", "周辺・部族", "주변·부족", "Vecino / pueblo", "Nachbar / Volk"],
    "histCap":      ["都城", "Capital", "都城", "수도", "Capital", "Hauptstadt"],
    "histEv":       ["大事记", "Key events", "主な出来事", "주요 사건", "Hechos clave", "Ereignisse"],
    "histDrag":     ["拖动时间轴", "Drag the timeline", "タイムラインをドラッグ", "시간축 드래그", "Arrastra la línea de tiempo", "Zeitleiste ziehen"],
    "histPlay":     ["自动播放", "Play", "自動再生", "자동 재생", "Reproducir", "Abspielen"],
    "histNote":     ["底图山影为今地貌（公开高程数据）；河道、湖沼与古海岸按各期代表年份切换（历代黄河故道、云梦泽、洪泽湖、古长江口等）；疆域按今地级单元着色，各政权独立分色、不透明填色配同色系国界；历代疆域与周边政权均为教学示意，非标准历史地图。",
                     "Terrain shading shows present-day relief (open elevation data); rivers, lakes and palaeo-coastlines switch with each period's reference year (historical Yellow River courses, Yunmeng marshes, Hongze Lake, old Yangtze estuary). Territories are coloured by today's prefecture-level units, each power with its own opaque colour and matching border; historical extents and neighbouring powers are schematic for study only.",
                     "地形は現在の起伏（公開標高データ）、河道・湖沼・古海岸は各期の代表年で切り替え（歴代黄河河道、雲夢沢、洪沢湖、古長江口など）。版図は現在の地級単位で着色し、各政権に独自の不透明色と同系色の国界を与えています。学習用の概略図であり、標準的な歴史地図ではありません。",
                     "지형은 현재의 기복(공개 표고 데이터)이며, 하천·호소·옛 해안은 각 시기 대표 연도에 따라 전환됩니다(역대 황허 하도, 윈멍택, 훙쩌호, 옛 창강 하구 등). 영토는 현재 지급 단위로 착색하며, 각 정권에 독립된 불투명 색과 같은 계열의 국경선을 적용했습니다. 학습용 개략도입니다.",
                     "El relieve muestra la topografía actual (datos abiertos de elevación); ríos, lagos y paleocostas cambian según el año de cada periodo (cursos históricos del río Amarillo, marismas de Yunmeng, lago Hongze, antiguo estuario del Yangtsé). Los territorios se colorean por unidades prefecturales actuales, con color opaco propio y frontera del mismo tono para cada potencia; son esquemas para el estudio.",
                     "Die Geländeschattierung zeigt das heutige Relief (offene Höhendaten); Flüsse, Seen und alte Küstenlinien wechseln mit dem Bezugsjahr der Epoche (historische Gelbe-Fluss-Läufe, Yunmeng-Sümpfe, Hongze-See, altes Jangtse-Delta). Gebiete sind nach heutigen Präfekturen gefärbt, jede Macht mit eigener deckender Farbe und passender Grenze; historische Ausdehnungen und Nachbarreiche sind Lernskizzen."],
}

# 20 个单元主题文案
for i, row in enumerate(TOPICS, start=1):
    EXTRA["topic%d" % i] = list(row)

UI_BY_LANG = {lang: {k: vals[i] for k, vals in UI.items()} for i, lang in enumerate(BASE_LANGS)}
for k, vals in EXTRA.items():
    for i, lang in enumerate(BASE_LANGS):
        UI_BY_LANG[lang][k] = vals[i]

# 追加法语 / 俄语 / 泰语 / 世界语
UI_BY_LANG["fr"] = dict(FR)
UI_BY_LANG["ru"] = dict(RU)
UI_BY_LANG["th"] = dict(TH)
UI_BY_LANG["eo"] = dict(EO)
for lang, topics in (("fr", TOPIC_FR), ("ru", TOPIC_RU)):
    for i, name in enumerate(topics, start=1):
        UI_BY_LANG[lang]["topic%d" % i] = name

# v2.0 新增/改写文案（工具页、两栏设置、个性化、关于）
for _lang, _rows in V2.items():
    if _lang in UI_BY_LANG:
        UI_BY_LANG[_lang].update(_rows)

# v2.1 新增文案：特级大师 / 上帝 / 上帝以上，深研与母语深研说明
for _lang, _rows in V21.items():
    if _lang in UI_BY_LANG:
        UI_BY_LANG[_lang].update(_rows)

# 3.1：法语/俄语/泰语/世界语等独立文案词典补上新增 key（暂回退英文，避免缺 key 报错）
for _lg in ("fr", "ru", "th", "eo"):
    if _lg in UI_BY_LANG:
        for _k, _v in UI_BY_LANG["en"].items():
            UI_BY_LANG[_lg].setdefault(_k, _v)

# 3.0：母语把中文拆成 简体/繁体/新加坡 三份；方言与盲文不得作为母语。
from v3_langs import V3_NON_NATIVE

ZH_VARIANTS = ["zh-CN", "zh-TW", "zh-SG"]
NATIVE_META = {
    "zh-CN": {"autonym": "简体中文", "en": "Simplified Chinese", "badge": "中"},
    "zh-TW": {"autonym": "繁體中文", "en": "Traditional Chinese", "badge": "繁"},
    "zh-SG": {"autonym": "新加坡华语", "en": "Singaporean Mandarin", "badge": "新"},
}
# 中文三份共用同一门中文课程；方言 / 盲文不可作母语
NATIVE_LANGS = ZH_VARIANTS + [c for c in COURSES if c in LANGS and c != "zh" and c not in V3_NON_NATIVE]
UI_LANGS = list(NATIVE_LANGS)

# 中文三份的界面文案：简体=zh，繁体=简→繁转换（无转换库时回退简体），新加坡=简体
_zh_ui = dict(UI_BY_LANG["zh"])
UI_BY_LANG["zh-CN"] = _zh_ui
UI_BY_LANG["zh-SG"] = dict(_zh_ui)
try:
    import zhconv
    UI_BY_LANG["zh-TW"] = {k: (zhconv.convert(v, "zh-tw") if isinstance(v, str) else v)
                           for k, v in _zh_ui.items()}
    print("繁体中文界面：已用 zhconv 转换")
except Exception:
    UI_BY_LANG["zh-TW"] = dict(_zh_ui)
    print("警告：未安装 zhconv，繁体界面暂回退简体（pip install zhconv 后重新生成即可）")

for _lang in NATIVE_LANGS:
    if _lang in UI_BY_LANG:
        if _lang in MORE:
            UI_BY_LANG[_lang].update(MORE[_lang])
        continue
    _base = "zh" if _lang == "yue" else "en"
    _d = dict(UI_BY_LANG[_base])
    _d.update(MORE.get(_lang, {}))
    UI_BY_LANG[_lang] = _d

# 3.4 修订：品牌名按界面语言本地化（英文 Yubox / 日文 ビャクゴヾウ / 中文 百语匣，其余各语言自构词）
# appFull 只换品牌前缀，" · 从零到会"那段保留各语言原有译法。
for _lg, _nm in BRAND.items():
    if _lg not in UI_BY_LANG:
        continue
    _row = UI_BY_LANG[_lg]
    _old = _row.get("appName") or ""
    _full = _row.get("appFull") or ""
    _suf = _full[len(_old):] if (_old and _full.startswith(_old)) else ""
    _row["appName"] = _nm
    _row["appFull"] = _nm + _suf

# 3.0：伪发音标记（卡片上「伪音」）。各语言给个短标签，未覆盖的回退英文。
_PSEUDO_TAG = {"zh": "伪音", "zh-CN": "伪音", "zh-TW": "偽音", "zh-SG": "伪音",
               "en": "Approx.", "ja": "近似音", "ko": "근사음", "es": "Aprox.",
               "de": "Näherung", "fr": "Approx.", "ru": "Прибл.", "th": "ประมาณ",
               "eo": "Proks."}
for _lg in list(UI_LANGS) + ["zh"]:
    UI_BY_LANG[_lg]["pseudoTag"] = _PSEUDO_TAG.get(_lg, "Approx.")

# —— 完整性守卫：任何语言缺任何 key 立刻报错，避免界面上冒出 key 名 ——
all_keys = set(UI_BY_LANG["zh"])
problems = []
for lang in UI_LANGS:
    if lang not in UI_BY_LANG:
        problems.append("缺少语言 %s" % lang)
        continue
    for k in all_keys:
        v = UI_BY_LANG[lang].get(k)
        if v is None or (isinstance(v, str) and not v.strip()):
            problems.append("%s 缺文案 %s" % (lang, k))
    extra_keys = set(UI_BY_LANG[lang]) - all_keys
    for k in sorted(extra_keys):
        problems.append("%s 多出 key %s（其他语言没有，界面会显示 key 名）" % (lang, k))
if problems:
    raise SystemExit("文案校验失败：\n  " + "\n  ".join(problems[:20]))

with open("app_template.html", encoding="utf-8") as f:
    tpl = f.read()

# —— 音频来源：桌面版内嵌 base64；手机版导出独立 mp3（体积省 1/3、首屏解析快） ——
import sys

MOBILE = "--mobile" in sys.argv
PREVIEW = "--preview" in sys.argv      # 轻量预览版：音频外链，给右侧面板/浏览器快速打开用
ADMIN = "--admin" in sys.argv
if MOBILE or PREVIEW:
    import hashlib
    import shutil
    from curriculum import audio_jobs

    out_dir = os.path.join("mobile", "www") if MOBILE else "preview"
    dst_dir = os.path.join(out_dir, "audio")
    os.makedirs(dst_dir, exist_ok=True)
    mp, au, copied, missing = {}, {}, 0, []
    for aid, text, lang in audio_jobs():
        h = hashlib.md5(aid.encode()).hexdigest()
        src = os.path.join("audio_small", h + ".mp3")
        if not os.path.exists(src):
            missing.append(aid)
            continue
        shutil.copyfile(src, os.path.join(dst_dir, h + ".mp3"))
        mp[aid] = aid
        au[aid] = h + ".mp3"
        copied += 1
    audio = {"map": mp, "audio": au, "base": "audio/"}
    out_path = os.path.join(out_dir, "index.html")
    if missing:
        print("警告：%d 条音频缺失，例如 %s" % (len(missing), missing[:3]))
    audio_bytes = sum(os.path.getsize(os.path.join(dst_dir, v)) for v in au.values())
    # 3.2：主题曲单独作为音频文件放同目录（不塞进 HTML，省体积）
    _theme_src = os.path.join("docs", "media", "companion-of-languages.m4a")
    if os.path.exists(_theme_src):
        shutil.copyfile(_theme_src, os.path.join(dst_dir, "theme.m4a"))
        THEME_AUDIO = "audio/theme.m4a"
    else:
        THEME_AUDIO = ""
        print("警告：缺少主题曲文件 docs/media/companion-of-languages.m4a")
else:
    with open("audio_data.json", encoding="utf-8") as f:
        audio = json.load(f)
    out_path = "language-learning-admin.html" if ADMIN else "language-learning.html"
    audio_bytes = sum(len(x) for x in audio["audio"].values())
    # 3.2：桌面端单文件自包含——主题曲以 data URI 内嵌
    _theme_src = os.path.join("docs", "media", "companion-of-languages.m4a")
    if os.path.exists(_theme_src):
        with open(_theme_src, "rb") as _f:
            THEME_AUDIO = "data:audio/mp4;base64," + base64.b64encode(_f.read()).decode()
    else:
        THEME_AUDIO = ""
        print("警告：缺少主题曲文件 docs/media/companion-of-languages.m4a")

# —— 注入工具页 / 字体 / 背景 ——
from tools_data import kana as _kana, ipa as _ipa
import curriculum as _cur

with open("pinyin_chart.json", encoding="utf-8") as _f:
    _pinyin = json.load(_f)

_alpha = {}
for _k, _v in _cur.SYMBOLS.items():
    if _k in ("zh", "ja"):
        continue
    _alpha[_k] = {"zh": LANGS.get(_k, {}).get("autonym", _k),
                  "en": LANGS.get(_k, {}).get("en", _k),
                  "badge": LANGS.get(_k, {}).get("badge", "A"),
                  "u1": [{"f": x["f"], "p": x.get("p", "")} for x in _v.get("u1", [])],
                  "u2": [{"f": x["f"], "p": x.get("p", "")} for x in _v.get("u2", [])]}
TOOLS = {"kana": _kana(), "pinyin": _pinyin, "ipa": _ipa(), "alpha": _alpha}

# 百语匣翻译 · 离线词典（从课程语料抽取，原文 -> 中英释义）
DICT = _build_dict()

# 背景图：用户提供的五张图，转成 jpg 后内嵌
BG = {}
for _bid in ("lake", "oasis", "city", "snow", "court"):
    # 手机端用竖版主题图（backgrounds/m/），桌面端用横版；竖版缺失时回退横版
    _p = "backgrounds/m/bg-%s.jpg" % _bid if MOBILE else "backgrounds/bg-%s.jpg" % _bid
    if MOBILE and not os.path.exists(_p):
        _p = "backgrounds/bg-%s.jpg" % _bid
    if os.path.exists(_p):
        with open(_p, "rb") as _f:
            BG[_bid] = "data:image/jpeg;base64," + base64.b64encode(_f.read()).decode()

# 内嵌少数文字字体：彝文、新傣泐文、藏文、传统蒙古文在 Windows / Android 上经常没有可用字形
FONT_FACES = [
    ("fonts/Noto_Sans_Yi.ttf", "Yuban Yi", "U+A000-A4CF"),
    ("fonts/Noto_Sans_New_Tai_Lue.ttf", "Yuban Tai Lue", "U+1980-19DF"),
    ("fonts/Noto_Serif_Tibetan.ttf", "Yuban Tibetan", "U+0F00-0FFF"),
    ("fonts/NotoSansMongolian.ttf", "Yuban Mongolian", "U+1800-18AF"),
]
faces = []
for _path, _fam, _rng in FONT_FACES:
    if not os.path.exists(_path):
        print("缺字体文件：%s（相应文字会退回系统字体）" % _path)
        continue
    with open(_path, "rb") as _f:
        _b64 = base64.b64encode(_f.read()).decode()
    faces.append("@font-face{font-family:'%s';src:url(data:font/ttf;base64,%s) format('truetype');"
                 "font-display:swap;unicode-range:%s;}" % (_fam, _b64, _rng))


def _parse_ranges(text):
    out = set()
    for part in text.split(","):
        part = part.strip().lower().replace("u+", "")
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-")[:2]
            out.update(range(int(a, 16), int(b, 16) + 1))
        elif "?" in part:
            lo = int(part.replace("?", "0"), 16)
            hi = int(part.replace("?", "f"), 16)
            out.update(range(lo, hi + 1))
        else:
            out.add(int(part, 16))
    return out


# 伪发音语言：没有本语言音色，用普通话谐音朗读（前端标「伪音」）
PSEUDO = [k for k in LANGS if LANGS[k].get("pseudo")]

# 3.1：从模板 CSS 抽取各语言徽章的主题色（应用图标选择用），并内嵌默认品牌图标
import re as _re
_ICON_COLORS = {m.group(1): [m.group(2), m.group(3)] for m in _re.finditer(
    r"\.badge\.([a-z]+),\.brand \.logo\.\1\{background:linear-gradient\(135deg,(#[0-9a-fA-F]+),(#[0-9a-fA-F]+)\);\}", tpl)}
_APP_ICON = "data:image/png;base64," + base64.b64encode(open("icon256.png", "rb").read()).decode()
# 3.4：历史地图 —— 22 期政权时间轴 + 441 地级单元 + 历代水系/古海岸 + 今山影 + 世界国界
from history_data import build_history as _build_history
_HISTORY = _build_history()
with open("history_cities.json", encoding="utf-8") as _hf:
    _HCITY = json.load(_hf)
with open("history_hydro.json", encoding="utf-8") as _hf2:
    _HYDRO = json.load(_hf2)
with open("history_world.json", encoding="utf-8") as _wf:
    _WMAP = json.load(_wf)


def _datauri(_path, _mime):
    with open(_path, "rb") as _f:
        return "data:%s;base64,%s" % (_mime, base64.b64encode(_f.read()).decode())


_RELIEF = {"light": _datauri("assets/history/relief_light.webp", "image/webp"),
           "dark": _datauri("assets/history/relief_dark.webp", "image/webp"),
           "shade": _datauri("assets/history/relief_shade.webp", "image/webp")}
# 先替换数据占位符，再按"实际用到的字符"筛字体切片（整套四套字体 11MB，
# 只内嵌用得到的切片，体积小很多）
for _ph, _val in (("__COURSES__", json.dumps(COURSES, ensure_ascii=False)),
                  ("__LANGS__", json.dumps(LANGS, ensure_ascii=False)),
                  ("__LOGOS__", json.dumps(LOGOS, ensure_ascii=False)),
                  ("__LOCAL_NAMES__", json.dumps(LOCAL_NAMES, ensure_ascii=False)),
                  ("__AUDIO__", json.dumps({"map": audio["map"], "base": audio.get("base", "")}, ensure_ascii=False, separators=(",", ":"))),
                  ("__AUDIO_BLOB__", json.dumps(audio["audio"], ensure_ascii=False, separators=(",", ":"))),
                  ("__THEME_AUDIO__", json.dumps(THEME_AUDIO)),
                  ("__UI__", json.dumps(UI_BY_LANG, ensure_ascii=False)),
                  ("__UI_LANGS__", json.dumps(UI_LANGS, ensure_ascii=False)),
                  ("__NATIVE_LANGS__", json.dumps(NATIVE_LANGS, ensure_ascii=False)),
                  ("__NATIVE_META__", json.dumps(NATIVE_META, ensure_ascii=False)),
                  ("__PSEUDO__", json.dumps(PSEUDO, ensure_ascii=False)),
                  ("__ADMIN__", "true" if ADMIN else "false"),
                  ("__SOON__", json.dumps(ACTIVITY_SOON, ensure_ascii=False)),
                  ("__TOOLS__", json.dumps(TOOLS, ensure_ascii=False, separators=(",", ":"))),
                  ("__DICT__", json.dumps(DICT, ensure_ascii=False, separators=(",", ":"))),
                  ("__PROPER_NOUNS__", json.dumps(PROPER_NOUNS, ensure_ascii=False, separators=(",", ":"))),
                  ("__BG__", json.dumps(BG, ensure_ascii=False, separators=(",", ":"))),
                  ("__ICON_COLORS__", json.dumps(_ICON_COLORS, ensure_ascii=False, separators=(",", ":"))),
                  ("__HISTORY__", json.dumps(_HISTORY, ensure_ascii=False, separators=(",", ":"))),
                  ("__HCITY__", json.dumps(_HCITY, ensure_ascii=False, separators=(",", ":"))),
                  ("__HYDRO__", json.dumps(_HYDRO, ensure_ascii=False, separators=(",", ":"))),
                  ("__RELIEF__", json.dumps(_RELIEF, ensure_ascii=False, separators=(",", ":"))),
                  ("__WMAP__", json.dumps(_WMAP, ensure_ascii=False, separators=(",", ":"))),
                  ("__APP_ICON__", json.dumps(_APP_ICON)),
                  ("__VERSION__", VERSION)):
    tpl = tpl.replace(_ph, _val)

_used = {ord(c) for c in tpl if ord(c) > 0x7F}
FONT_META = {}
_meta_path = os.path.join("fonts", "slices", "meta.json")
if os.path.exists(_meta_path):
    with open(_meta_path, encoding="utf-8") as _f:
        _slices = json.load(_f)
    for _fid, _fam in _slices.items():
        _fam_css = "Yuban " + "".join(x.capitalize() for x in _fid)
        _kept = 0
        _bytes = 0
        for _b in _fam["blocks"]:
            _rg = _parse_ranges(_b["range"])
            if not (_rg & _used):
                continue
            _fp = os.path.join("fonts", "slices", _fid, _b["file"])
            if not os.path.exists(_fp):
                continue
            with open(_fp, "rb") as _f:
                _raw = _f.read()
            _kept += 1
            _bytes += len(_raw)
            faces.append("@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');"
                         "font-display:swap;unicode-range:%s;}" % (
                             _fam_css, base64.b64encode(_raw).decode(), _b["range"]))
        FONT_META[_fid] = {"zh": _fam["zh"], "en": _fam["en"], "css": _fam_css,
                           "slices": _kept}
        print("字体 %-8s 保留 %3d/%3d 切片 %.2f MB" % (_fid, _kept, len(_fam["blocks"]), _bytes / 1048576))
# 3.1：更多文字体系的字体（天城/孟加拉/泰米尔/泰/老挝/高棉/缅甸/埃塞/阿拉伯/西里尔/盲文等）
# 不管界面或母语选什么，都全局挂进字体栈，保证这些文字在任何界面语言下都能显示
SCRIPT_FAMS = []
_script_meta_path = os.path.join("fonts", "scripts", "meta.json")
if os.path.exists(_script_meta_path):
    with open(_script_meta_path, encoding="utf-8") as _f:
        _script_slices = json.load(_f)
    for _fid, _fam in _script_slices.items():
        _fam_css = _fam["fam"]
        _kept = 0
        _bytes = 0
        _kept_blocks = []
        for _b in _fam["blocks"]:
            _rg = _parse_ranges(_b["range"])
            if not (_rg & _used):
                continue
            _fp = os.path.join("fonts", "scripts", _fid, _b["file"])
            if not os.path.exists(_fp):
                continue
            with open(_fp, "rb") as _f:
                _raw = _f.read()
            _kept += 1
            _bytes += len(_raw)
            faces.append("@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');"
                         "font-display:swap;unicode-range:%s;}" % (
                             _fam_css, base64.b64encode(_raw).decode(), _b["range"]))
        SCRIPT_FAMS.append(_fam_css)
        _kept_blocks.append(_kept)
        print("文字体系 %-8s 保留 %3d/%3d 切片 %.2f MB" % (_fid, _kept, len(_fam["blocks"]), _bytes / 1048576))
tpl = tpl.replace("__SCRIPT_FAMS__", ",".join('"%s"' % _f for _f in SCRIPT_FAMS))
tpl = tpl.replace("/* __FONT_FACES__ */", "\n".join(faces))
tpl = tpl.replace("__FONTS__", json.dumps(FONT_META, ensure_ascii=False))


os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
with open(out_path, "w", encoding="utf-8") as f:
    f.write(tpl)

size = os.path.getsize(out_path)
lessons = sum(len(v["levels"]) for v in COURSES.values())
slots = sum(len(lv["items"]) for v in COURSES.values() for lv in v["levels"])
print("生成 %s (%s): %.2f MB" % (out_path, "手机版·音频独立文件" if MOBILE else "桌面版·内嵌音频",
                                size / 1048576))
print("课程: %d 门, %d 关, %d 卡位, 每门 %d 单元 × %d 课"
      % (len(COURSES), lessons, slots, len(COURSES["zh"]["unitTopics"]),
         len(COURSES["zh"]["levels"]) // len(COURSES["zh"]["unitTopics"])))
print("音频: %d 段, %.1f MB" % (len(audio["audio"]), audio_bytes / 1048576))
print("界面语言: %d 种 (%s), 每种 %d 条文案"
      % (len(UI_LANGS), ",".join(UI_LANGS), len(UI_BY_LANG["zh"])))
print("母语候选: %s" % ",".join(NATIVE_LANGS))
