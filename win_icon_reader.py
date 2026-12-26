# -*- coding: utf-8 -*-
"""从 Chrome 的 localStorage（LevelDB 日志）里读出语伴的图标设置。

语伴桌面版用 `--app=file://...` 打开 Chrome/Edge，localStorage 存在
  %USERPROFILE%\\.yuban\\browser\\Default\\Local Storage\\leveldb\\
的 000*.log / *.ldb 文件里（LevelDB 写前日志）。key 形如
  _file://\\x00\\x01yuban_v4  （\\x00\\x01 是 LevelDB 的类型+版本前缀）
值是一段 JSON（state 对象），里面含 iconLang / iconColor 两个字段。

本模块只做「只读提取」，不写、不改数据库；解析失败时静默返回空设置，
让 main.py 回退到默认图标，绝不影响应用正常启动。

3.1 修订：旧版把每个匹配点后 64KB 全部交给正则，第一次匹配到的总是旧记录里的
空值，循环结束时反而把真实设置全部覆盖成空（读出来永远是 ('', '')，启动同步永远
不生效）。现在按「单条记录」解析：只解析 key 后面那一个完整 JSON，按文件/记录
顺序让后写入的覆盖先写入的，并跳过 `yuban_v4_bak` 备份键。
"""
import json
import os
import re

# 存档根目录（正式版；管理员版是 .yuban-admin）
def store_dir(admin=False):
    return os.path.join(os.path.expanduser("~"), ".yuban-admin" if admin else ".yuban")


def _leveldb_dir(admin=False):
    return os.path.join(
        store_dir(admin), "browser", "Default", "Local Storage", "leveldb")


def _candidate_files(admin=False):
    d = _leveldb_dir(admin)
    if not os.path.isdir(d):
        return []
    files = []
    for name in os.listdir(d):
        if name.endswith(".log") or name.endswith(".ldb"):
            files.append(os.path.join(d, name))
    # 日志按编号先后写入；.ldb 是较早的压实表，排在 .log 前面处理
    files.sort(key=lambda p: (p.endswith(".log"), os.path.basename(p)))
    return files


_KEY = b"yuban_v4"
_DECODER = json.JSONDecoder()


def _iter_states(data):
    """按写入顺序产出每一条 `yuban_v4` 记录里的 state dict。

    日志里 key 形如：yuban_v4 \\x?? \\x01 {"native":...,"iconColor":"ja",...}
    只用 json.JSONDecoder.raw_decode 解析紧跟在 key 后的那一个完整 JSON，
    不会把后续记录的字段误当成当前记录。
    """
    pos = 0
    n = len(data)
    while True:
        i = data.find(_KEY, pos)
        if i < 0:
            break
        pos = i + len(_KEY)
        # 跳过 `yuban_v4_bak` 之类的备份键
        if i + len(_KEY) < n and data[i + len(_KEY):i + len(_KEY) + 1] == b"_":
            continue
        j = data.find(b"{", i + len(_KEY), min(n, i + len(_KEY) + 16))
        if j < 0:
            continue
        try:
            text = data[j:j + 1048576].decode("utf-8", "ignore")
            obj, _ = _DECODER.raw_decode(text)
        except Exception:
            continue
        if isinstance(obj, dict) and ("iconLang" in obj or "iconColor" in obj):
            yield obj


def _regex_fallback(data):
    """最后兜底：.ldb 等无法逐条解析时，取文件里最后一次出现的字段。"""
    out = {}
    for key in (b"iconLang", b"iconColor"):
        ms = re.findall(key + rb'"\s*:\s*"([^"]*)"', data)
        if ms:
            out[key.decode()] = ms[-1].decode("utf-8", "replace")
    return out


def read_icon_settings(admin=False):
    """返回 (iconLang, iconColor)；读不到返回 ('', '')。"""
    lang = ""
    color = ""
    for path in _candidate_files(admin):
        try:
            data = open(path, "rb").read()
        except OSError:
            continue
        got = False
        for state in _iter_states(data):
            got = True
            if "iconLang" in state:
                lang = str(state.get("iconLang") or "")
            if "iconColor" in state:
                color = str(state.get("iconColor") or "")
        if not got:
            fb = _regex_fallback(data)
            if "iconLang" in fb:
                lang = fb["iconLang"]
            if "iconColor" in fb:
                color = fb["iconColor"]
    return lang, color


if __name__ == "__main__":
    l, c = read_icon_settings(False)
    print("正式版 iconLang=%r iconColor=%r" % (l, c))
    l2, c2 = read_icon_settings(True)
    print("管理版 iconLang=%r iconColor=%r" % (l2, c2))
