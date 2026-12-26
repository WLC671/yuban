# -*- coding: utf-8 -*-
"""Windows 桌面版动态图标的数据源：配色表 + 图标文字映射。

与前端保持严格一致：
  * 配色表从 app_template.html 的 `.badge.<lang>` CSS 抽取（和 build_app.py 同款正则），
    每个语言对应一个两色渐变 [起色, 止色]。
  * 图标文字（母语）映射 = LOGOS（build_app.py 里的 LOGOS 字典），空代码 = 默认「语伴」。
  * 默认品牌紫 = ['#6366f1', '#a855f7']（对应前端 ICON_DEFAULT_COLORS）。

本模块只做数据，不依赖 curriculum / i18n 等重型依赖，PyInstaller 打包时也能轻量导入。
"""
import re
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# 默认品牌紫（前端 ICON_DEFAULT_COLORS）
DEFAULT_COLORS = ["#6366f1", "#a855f7"]


# 与 build_app.py 的 LOGOS 完全一致（各语言「语伴 / yuban」的本语言写法）
LOGOS = {
    "zh": "语伴", "yue": "語伴", "en": "yuban", "ja": "ゴバン", "ko": "어반",
    "es": "yuban", "de": "yuban", "fr": "yuban", "ru": "юбан", "th": "ยูบาน",
    "eo": "yuban",
    "ain": "ユバン", "bo": "ཡུ་བན", "mn": "юбан", "ug": "يۇبان",
    "za": "yuban", "ii": "yuban", "khb": "yuban", "hea": "yuban", "kmc": "yuban",
    "tji": "yuban",
    "ta": "யுபான்", "bn": "যুবান", "gu": "યુબાન", "mr": "युबान", "ur": "یوبان",
    "vi": "yuban", "ar": "يوبان", "fa": "یوبان", "ha": "yuban", "ckb": "یوبان",
    "ps": "یوبان", "sw": "yuban", "yo": "yuban", "ig": "yuban", "am": "ዩባን",
    "gn": "yuban", "qu": "yuban", "id": "yuban", "fil": "yuban", "jv": "yuban",
    "haw": "yuban",
    "sh": "语伴", "sc": "语伴", "nan": "语伴", "hak": "语伴",
    "teo": "语伴", "wz": "语伴", "nt": "语伴", "brl": "⠽⠥⠃⠁⠝",
    "is": "yuban", "fo": "yuban", "cy": "yuban", "ga": "yuban", "gd": "yuban",
    "eu": "yuban", "ca": "yuban", "gl": "yuban", "sl": "yuban", "lt": "yuban",
    "lv": "yuban", "et": "yuban", "fi": "yuban", "hu": "yuban", "mt": "yuban",
    "kk": "юбан", "ky": "юбан", "tg": "юбан",
    "lo": "ຍູບານ", "km": "យូបាន", "my": "ယူဘန်", "si": "යුබාන්", "ne": "युबान", "dz": "ཡུ་བན",
    "so": "yuban", "zu": "yuban", "xh": "yuban", "nv": "yuban", "ay": "yuban", "mi": "yuban",
}


# 图标文字（母语）候选：空 = 默认「语伴」；其余覆盖应用内全部语言（含简繁变体）。
ICON_TEXTS = ["", "zh-CN", "zh-TW", "zh-SG"] + [k for k in LOGOS if k != "zh"]

def load_icon_colors():
    """从 app_template.html 抽取 .badge.<lang> 的两色渐变（与 build_app.py 一致）。"""
    tpl_path = os.path.join(ROOT, "app_template.html")
    if not os.path.exists(tpl_path):
        return {}
    tpl = open(tpl_path, encoding="utf-8").read()
    colors = {}
    for m in re.finditer(
        r"\.badge\.([a-z]+),\.brand \.logo\.\1\{background:linear-gradient\(135deg,(#[0-9a-fA-F]+),(#[0-9a-fA-F]+)\);\}",
        tpl):
        colors[m.group(1)] = [m.group(2), m.group(3)]
    return colors


# 3.1 修订：静态内嵌配色表。冻结的 EXE 里没有 app_template.html，
# 旧版从模板现场抽取会得到空表，导致任何主题色都退回默认紫。
_FALLBACK_COLORS = {
    'zh': ['#f43f5e', '#fb923c'], 'en': ['#6366f1', '#8b5cf6'], 'ja': ['#ec4899', '#f472b6'], 'ko': ['#14b8a6', '#22d3ee'], 'es': ['#f59e0b', '#ef4444'], 'de': ['#334155', '#0ea5e9'],
    'yue': ['#8b5cf6', '#ec4899'], 'fr': ['#2563eb', '#38bdf8'], 'ru': ['#dc2626', '#f59e0b'], 'th': ['#7c3aed', '#f43f5e'], 'eo': ['#059669', '#84cc16'], 'ain': ['#0f766e', '#38bdf8'],
    'bo': ['#b91c1c', '#f59e0b'], 'mn': ['#1d4ed8', '#06b6d4'], 'ug': ['#0d9488', '#22c55e'], 'za': ['#15803d', '#84cc16'], 'ii': ['#7f1d1d', '#dc2626'], 'khb': ['#d97706', '#fbbf24'],
    'hea': ['#7c3aed', '#f43f5e'], 'kmc': ['#0891b2', '#134e4a'], 'tji': ['#78350f', '#a16207'], 'haw': ['#0e7490', '#fb923c'], 'ta': ['#b91c1c', '#f97316'], 'bn': ['#15803d', '#ef4444'],
    'gu': ['#ea580c', '#fbbf24'], 'mr': ['#f97316', '#dc2626'], 'ur': ['#14532d', '#22c55e'], 'vi': ['#dc2626', '#facc15'], 'ar': ['#065f46', '#22c55e'], 'fa': ['#0f766e', '#2dd4bf'],
    'ha': ['#166534', '#4ade80'], 'ckb': ['#dc2626', '#facc15'], 'ps': ['#1f2937', '#22c55e'], 'sw': ['#0284c7', '#22c55e'], 'yo': ['#15803d', '#facc15'], 'ig': ['#15803d', '#fb923c'],
    'am': ['#16a34a', '#eab308'], 'gn': ['#ef4444', '#2563eb'], 'qu': ['#7c3aed', '#f59e0b'], 'id': ['#dc2626', '#f59e0b'], 'fil': ['#1d4ed8', '#ef4444'], 'jv': ['#78350f', '#d97706'],
    'sh': ['#0ea5e9', '#22d3ee'], 'sc': ['#ea580c', '#f97316'], 'nan': ['#059669', '#34d399'], 'hak': ['#16a34a', '#84cc16'], 'teo': ['#0891b2', '#0ea5e9'], 'wz': ['#7c3aed', '#c084fc'],
    'nt': ['#475569', '#94a3b8'], 'brl': ['#1f2937', '#64748b'], 'is': ['#334155', '#0ea5e9'], 'fo': ['#0891b2', '#0ea5e9'], 'cy': ['#b91c1c', '#f97316'], 'ga': ['#059669', '#34d399'],
    'gd': ['#0e7490', '#fb923c'], 'eu': ['#ea580c', '#fbbf24'], 'ca': ['#f59e0b', '#ef4444'], 'gl': ['#2563eb', '#38bdf8'], 'sl': ['#1d4ed8', '#06b6d4'], 'lt': ['#15803d', '#84cc16'],
    'lv': ['#7c3aed', '#c084fc'], 'et': ['#0284c7', '#22c55e'], 'fi': ['#14b8a6', '#22d3ee'], 'hu': ['#16a34a', '#eab308'], 'mt': ['#dc2626', '#f59e0b'], 'kk': ['#0f766e', '#2dd4bf'],
    'ky': ['#7f1d1d', '#dc2626'], 'tg': ['#d97706', '#fbbf24'], 'lo': ['#ea580c', '#f97316'], 'km': ['#0d9488', '#22c55e'], 'my': ['#f97316', '#dc2626'], 'si': ['#f43f5e', '#fb923c'],
    'ne': ['#15803d', '#ef4444'], 'dz': ['#b91c1c', '#f59e0b'], 'so': ['#166534', '#4ade80'], 'zu': ['#15803d', '#facc15'], 'xh': ['#15803d', '#fb923c'], 'nv': ['#78350f', '#d97706'],
    'ay': ['#7c3aed', '#f59e0b'], 'mi': ['#0f766e', '#38bdf8'],
}

# 图标文字（母语）的简繁变体
VARIANT_LOGOS = {"zh-CN": "语伴", "zh-TW": "語伴", "zh-SG": "语伴"}

# 模块加载时一次性算好，供多次调用复用：
# 以静态表为底，源码运行时再用模板里的最新 CSS 覆盖一遍（保证两边永远一致）。
ICON_COLORS = dict(_FALLBACK_COLORS)
ICON_COLORS.update(load_icon_colors())


def icon_color_of(code):
    """图标主题色：code 为空 -> 默认紫，否则取对应语言的渐变两色。"""
    if code and code in ICON_COLORS:
        return ICON_COLORS[code]
    return list(DEFAULT_COLORS)


def icon_text_of(code):
    """图标文字（母语）：code 为空 -> 默认「语伴」，否则取变体或 LOGOS[code]。"""
    if code:
        if code in VARIANT_LOGOS:
            return VARIANT_LOGOS[code]
        if code in LOGOS:
            return LOGOS[code]
    return "语伴"


if __name__ == "__main__":
    print("配色语言数:", len(ICON_COLORS))
    print("示例 zh:", ICON_COLORS.get("zh"), "默认:", DEFAULT_COLORS)
    print("文字 en:", icon_text_of("en"), "空:", icon_text_of(""))
