# -*- coding: utf-8 -*-
"""3.2：理科各学科共用构建器。

每个学科 = 若干「学段」（人教版册次）→ 每学段 8 关 → 每关 8 张卡。
卡片结构与语言 / 数学课程一致（f 题干、d.zh 答案解析），不发音、不参与界面语言。
grades 形如：
  ("八年级上册", "八上", "学段简介", [
      ("1. 关名", [("题干", "答案与解析"), ...8 条]),
      ...8 关
  ])
"""


def build_science_course(key, name, icon, grades, name_key, range_key, tag_key,
                         stage_q_key=None, stage_sub_key=None, activity=False):
    levels = []
    grades_meta = []
    for si, (gname, gshort, gdesc, lvdefs) in enumerate(grades):
        assert len(lvdefs) == 8, (key, gname, len(lvdefs))
        grades_meta.append({"name": gname, "short": gshort, "desc": gdesc})
        for li, (ltitle, pairs) in enumerate(lvdefs):
            assert len(pairs) == 8, (key, gname, ltitle, len(pairs))
            items = []
            for ci, (q, a) in enumerate(pairs):
                assert q and a, (key, gname, ltitle, ci)
                items.append({
                    "f": q, "p": "", "sp": "", "ruby": None,
                    "aid": "%s:%d_%d_%d" % (key, si, li, ci),
                    "d": {"zh": a, "en": a},
                })
            levels.append({"title": ltitle, "topic": si, "stage": si, "items": items})
    course = {
        "name": name,
        "science": True,
        "subject": name,
        "icon": icon,
        "tagClass": key,
        "nameKey": name_key,
        "rangeKey": range_key,
        "tagKey": tag_key,
        "unitTopics": [g["name"] for g in grades_meta],
        "grades": grades_meta,
        "unitsPerStage": 1,
        "stages": len(grades),
        "deepStages": 0,
        "totalStages": len(grades),
        "activity": bool(activity),
        "levels": levels,
    }
    if stage_q_key:
        course["stageQKey"] = stage_q_key
    if stage_sub_key:
        course["stageSubKey"] = stage_sub_key
    return course


def check_course(key, course, expect_grades=None):
    """自检：学段数、8 关/学段、8 卡/关、aid 唯一。"""
    gl = len(course["grades"])
    if expect_grades is not None:
        assert gl == expect_grades, (key, gl)
    assert len(course["levels"]) == gl * 8, (key, len(course["levels"]))
    seen = set()
    for lv in course["levels"]:
        assert len(lv["items"]) == 8, (key, lv["title"])
        for it in lv["items"]:
            assert it["aid"] not in seen, (key, it["aid"])
            seen.add(it["aid"])
    return True
