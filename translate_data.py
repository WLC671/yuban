# -*- coding: utf-8 -*-
"""百语匣翻译 · 离线词典数据（v3.0：一词多义全保留）。

从课程语料里抽取每门语言的「原文 -> 释义」对照表，供翻译页离线查词/短语/句子用。
语料来源：curriculum.COURSES[lang].levels[*].items[*]，每条卡片带
  f  (目标语原文)  p (转写)  sp (朗读文本)  d {zh, en} (释义)  k (w词/p词组/g语法/s句子)

产出结构（注入前端 __DICT__）：
  {
    "<lang>": {
      "zh": "<中文名>", "en": "<英文名>", "autonym": "<自名>",
      "entries": [ [f, [[zh, en], [zh2, en2], ...], k], ... ]
      # 同一写法（归一化后相同）的多个义项全部保留，供「一词多义」与「成句选义」使用
    }, ...
  }

说明：语法卡 f 为空（只有语法说明），不进入词典；词/词组/句子都进。
"""
import json
import os

from curriculum import COURSES, LANGS


def _norm(s):
    return (s or "").strip().lower()


def build_dict():
    out = {}
    for lang, course in COURSES.items():
        if course.get("science"):
            continue                      # 理科·数学不进翻译词典
        meta = LANGS.get(lang, {})
        by_f = {}
        for lv in course.get("levels", []):
            for it in lv.get("items", []):
                f = (it.get("f") or "").strip()
                if not f:
                    continue  # 语法卡无原文
                k = it.get("k") or "w"
                d = it.get("d") or {}
                zh = (d.get("zh") or "").strip()
                en = (d.get("en") or "").strip()
                if not zh and not en:
                    continue
                key = _norm(f)
                rec = by_f.setdefault(key, {"f": f, "k": k, "senses": []})
                pair = [zh, en]
                if pair not in rec["senses"]:
                    rec["senses"].append(pair)
        entries = [[rec["f"], rec["senses"], rec["k"]] for rec in by_f.values()]
        # 稳定排序：按原文
        entries.sort(key=lambda e: e[0])
        out[lang] = {
            "zh": meta.get("names", {}).get("zh") or meta.get("zh") or "",
            "en": meta.get("en", ""),
            "autonym": meta.get("autonym", ""),
            "entries": entries,
        }
    return out


def main():
    d = build_dict()
    total = sum(len(v["entries"]) for v in d.values())
    senses = sum(len(e[1]) for v in d.values() for e in v["entries"])
    print("语言数", len(d), "词典条目总数", total, "义项总数", senses)
    with open("dict_data.json", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
    print("已写入 dict_data.json, %.2f MB" % (os.path.getsize("dict_data.json") / 1048576))


if __name__ == "__main__":
    main()
