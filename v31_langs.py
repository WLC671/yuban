# -*- coding: utf-8 -*-
"""3.1 追加：30 门欧洲、中亚、东南亚与少数原住民语言。

每门 6 个单元（与 2.1 世界语言一致）：
  1-2 文字与发音（字母/辅音，附拉丁转写）
  3  数字 1-10
  4  问候与常用礼貌语
  5  家庭与称谓
  6  食物与饮品
没有挂微软音色的语言卡片显示转写、隐藏喇叭（voice=None），与豪萨语、约鲁巴语一致。
"""

from v31_data_a import SPECS_A, DATA_A
from v31_data_b import SPECS_B, DATA_B
from v31_data_c import SPECS_C, DATA_C


def T(f, p, zh, en=None, sp=None):
    return {"f": f, "p": p, "sp": sp if sp is not None else f,
            "d": {"zh": zh, "en": en or zh}}


def _pairs(s):
    out = []
    for part in s.split(";"):
        part = part.strip()
        if not part:
            continue
        x = [t.strip() for t in part.split("|")]
        out.append((x[0], x[1] if len(x) > 1 else ""))
    return out


def _rows(s):
    out = []
    for part in s.split(";"):
        part = part.strip()
        if not part:
            continue
        x = [t.strip() for t in part.split("|")]
        while len(x) < 4:
            x.append(x[-1] if x else "")
        out.append(tuple(x[:4]))
    return out


V31_LANGS = {}
V31_META = {}
V31_SYMBOLS = {}
V31_UNITS = {}
V31_LADDERS = {}

for _code, _autonym, _en, _zh, _badge, _locale in SPECS_A + SPECS_B + SPECS_C:
    _d = {**DATA_A, **DATA_B, **DATA_C}[_code]
    V31_LANGS[_code] = {"autonym": _autonym, "en": _en, "names": {"zh": _zh},
                        "badge": _badge, "locale": _locale, "voice": None}
    V31_META[_code] = {"units": 6, "stages": 2, "topics": [0, 1, 2, 3, 5, 6]}
    V31_SYMBOLS[_code] = {
        "u1": [T(f, p, _zh + "文字 " + f, _en + " letter " + p) for f, p in _pairs(_d["u1"])],
        "u2": [T(f, p, _zh + "文字 " + f, _en + " letter " + p) for f, p in _pairs(_d["u2"])],
    }
    V31_UNITS[_code] = {
        u: [T(f, p, zh, en) for f, p, zh, en in _rows(_d["u" + str(u)])]
        for u in (3, 4, 5, 6)
    }
    V31_LADDERS[_code] = _d["ladder"]


if __name__ == "__main__":
    print("3.1 追加语言", len(V31_LANGS), "门：", ",".join(V31_LANGS))
    for _c, _u in V31_UNITS.items():
        print("  %-3s %-22s 字母 %d+%d  数字 %d  问候 %d  家庭 %d  食物 %d  阶梯 %d 级" % (
            _c, V31_LANGS[_c]["names"]["zh"],
            len(V31_SYMBOLS[_c]["u1"]), len(V31_SYMBOLS[_c]["u2"]),
            len(_u[3]), len(_u[4]), len(_u[5]), len(_u[6]), len(V31_LADDERS[_c])))
