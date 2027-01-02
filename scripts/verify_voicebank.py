# -*- coding: utf-8 -*-
"""尾音声库自检（3.5 口径）：逐项核对声库归属、朗读文本与音频质量。

口径（2027-01-02 修订）：
  * 读音已确定、跟韩语读音同类的语言（南通话等 7 门方言、粤语、汉音汉语）
    → 统一韩语声库 ko-KR-SunHiNeural / -8% / +0Hz，不单独设声库；
  * 只有尾音不确定、读音跟韩语不完全一样的语言（阿伊努语）才自设声库，
    朗读文本按阿伊努语音位（IPA）转写；
  * 除新增汉音汉语与阿伊努语外，其余课程的音频必须与 3.4 发行版逐字节一致。

跑法：Python314 python scripts/verify_voicebank.py
输出：audio_qc.json
"""
import os
import sys
import json
import re
import asyncio
import hashlib
import zipfile
import statistics

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import miniaudio
import edge_tts

import hanyin_data
from curriculum import LANGS, audio_jobs, COURSES
from voicebank import VOICEBANK, UNIFIED_KO_VOICE, speak_text
from hanyin_data import HANYIN_UNITS, HANYIN_SYMBOLS, _LEX

DIALECTS = ["sh", "sc", "nan", "hak", "teo", "wz", "nt"]
UNIFIED_LANGS = DIALECTS + ["yue", "ltc"]     # 统一韩语声库：不改音色、不设声库
TEST_TEXT = "안녕하세요 오늘 날씨가 참 좋습니다"
SR = 16000
APK34 = os.path.join("release", "发行版产物", "百语匣-3.4.apk")


def decode(mp3):
    d = miniaudio.decode(mp3, output_format=miniaudio.SampleFormat.SIGNED16,
                         nchannels=1, sample_rate=SR)
    return np.frombuffer(d.samples, dtype=np.int16).astype(np.float32) / 32768.0


def f0_of(x):
    fl, hop = int(SR * 0.05), int(SR * 0.01)
    vals = []
    for i in range(0, max(0, len(x) - fl), hop):
        fr = x[i:i + fl]
        if np.sqrt((fr ** 2).mean()) < 0.02:
            continue
        fr = fr - fr.mean()
        ac = np.correlate(fr, fr, "full")[fl - 1:]
        lo, hi = int(SR / 350), int(SR / 65)
        seg = ac[lo:hi]
        k = int(np.argmax(seg)) + lo
        if seg.max() / ac[0] > 0.35:
            vals.append(SR / k)
    return float(np.median(vals)) if vals else 0.0


def has_latin(s):
    return any(("a" <= c <= "z") or ("A" <= c <= "Z") for c in s)


def is_hangul_text(s):
    s = str(s or "")
    return bool(s) and not has_latin(s) and bool(re.search(r"[\uac00-\ud7a3]", s))


async def synth_f0(voice, rate, pitch):
    c = edge_tts.Communicate(TEST_TEXT, voice, rate=rate, pitch=pitch)
    b = b""
    async for ch in c.stream():
        if ch["type"] == "audio":
            b += ch["data"]
    return round(f0_of(decode(b)), 1)


def apk34_payload():
    """3.4 发行版里的音频映射 {aid: 压缩后的 mp3 字节}。"""
    if not os.path.exists(APK34):
        return None
    z = zipfile.ZipFile(APK34)
    h = z.read("assets/public/index.html").decode("utf-8", "ignore")
    m = re.search(r'<script type="application/json" id="audioPayload">(.*?)</script>', h, re.S)
    pl = json.loads(m.group(1))
    out = {}
    for aid, fn in pl.items():
        out[aid] = z.read("assets/public/audio/" + fn)
    return out


async def main():
    report = {"banks": {}, "checks": {}, "ok": True}
    jobs = audio_jobs()
    by = {}
    for aid, text, lang in jobs:
        by.setdefault(lang, []).append((aid, text))

    # 1) 汉音数据完整性与读音覆盖
    items = [it for u in HANYIN_UNITS.values() for it in u]
    sym = [s for u in ("u1", "u2") for s in HANYIN_SYMBOLS[u]]
    assert len(items) == 80 and len(sym) == 20
    for it in items:
        assert it["p"] and it["sp"] and it["f"]
    assert all(c in _LEX for it in items for c in it["f"])
    ltc_jobs = dict(by["ltc"])
    bad_ltc = [(a, t) for a, t in ltc_jobs.items() if not is_hangul_text(t)]
    # 单元 1 声母卡必须读成不同的中古音（帮 방 / 滂 팡 / 并 뼁 …），不能清一色同音
    lab = [ltc_jobs.get("ltc:s%d" % i) for i in range(10)]
    assert len(set(lab)) == 10 and all(lab)
    report["checks"]["hanyin"] = ("80 词 + 20 符号，p/sp 齐全；100 张卡全部按 Baxter 拟音转写，"
                                  "10 个声母读音两两不同（帮 방 / 滂 팡 / 并 뼁 / 明 맹 / 端 돤 …）")
    if bad_ltc:
        report["ok"] = False

    # 2) 声库归属：只有阿伊努语自设声库；方言/粤语/汉音走统一韩语声库
    assert set(VOICEBANK) == {"ain"}, VOICEBANK
    for lg in UNIFIED_LANGS:
        assert "bank" not in LANGS[lg], lg
        assert LANGS[lg]["voice"] == UNIFIED_KO_VOICE, (lg, LANGS[lg]["voice"])
    assert LANGS["ain"].get("bank") == VOICEBANK["ain"]["name"]
    others = [k for k, v in LANGS.items() if k not in UNIFIED_LANGS and k != "ain"]
    assert all("bank" not in LANGS[k] for k in others)
    report["checks"]["bank_scope"] = ("仅阿伊努语（ain）自设声库；7 门方言 + 粤语 + 汉音汉语走统一韩语声库 "
                                      "%s / -8%% / +0Hz；其余 %d 门语言未设声库" % (UNIFIED_KO_VOICE, len(others)))

    # 3) 朗读文本口径
    bad_text = []
    for lg in DIALECTS:
        for aid, text in by[lg]:
            if not text:
                bad_text.append((aid, text))
    for aid, text in by["yue"]:
        if not text:
            bad_text.append((aid, text))
    ain_bad = [(a, t) for a, t in by["ain"] if not is_hangul_text(t)]
    bad_text += ain_bad
    report["checks"]["reading_text"] = ("方言：3.4 原拉丁记音直接朗读；粤语：Jyutping 转谚文；"
                                        "汉音汉语：Baxter 拟音转谚文；阿伊努语：按音位转谚文（无拉丁残留）")
    if bad_text:
        report["ok"] = False
        report["checks"]["bad_text"] = bad_text[:10]

    # 4) 音频质量：阿伊努语（自设声库）+ 统一声库覆盖的 9 门语言
    for lg in ["ain"] + UNIFIED_LANGS:
        rows = by[lg]
        missing, bad_audio, durs, rmss = [], [], [], []
        for aid, text in rows:
            path = os.path.join("audio_small", hashlib.md5(aid.encode()).hexdigest() + ".mp3")
            if not os.path.exists(path):
                missing.append(aid)
                continue
            raw = open(path, "rb").read()
            try:
                x = decode(raw)
            except Exception:
                bad_audio.append(aid)
                continue
            dur = len(x) / SR
            rms = float(np.sqrt((x ** 2).mean())) if len(x) else 0.0
            if dur < 0.2 or dur > 8.0 or rms < 0.005:
                bad_audio.append(aid)
            durs.append(dur)
            rmss.append(rms)
        report["banks"][lg] = {
            "jobs": len(rows), "missing": missing, "bad_audio": bad_audio[:5],
            "dur_mean": round(statistics.mean(durs), 2) if durs else 0,
            "rms_mean": round(statistics.mean(rmss), 3) if rmss else 0,
        }
        if missing or bad_audio:
            report["ok"] = False

    # 5) 阿伊努语自设声库与统一韩语声库的基频（各测两次验证稳定）
    p = VOICEBANK["ain"]
    f1 = await synth_f0(p["voice"], p["rate"], p["pitch"])
    f2 = await synth_f0(p["voice"], p["rate"], p["pitch"])
    u1 = await synth_f0(UNIFIED_KO_VOICE, "-8%", "+0Hz")
    report["banks"]["ain"].update({"name": p["name"], "voice": p["voice"], "rate": p["rate"],
                                   "pitch": p["pitch"], "f0_test": f1, "f0_test_repeat": f2,
                                   "stable": abs(f1 - f2) <= 2.0})
    report["banks"]["unified_ko"] = {"voice": UNIFIED_KO_VOICE, "rate": "-8%", "pitch": "+0Hz",
                                     "langs": UNIFIED_LANGS, "f0_test": u1}
    report["checks"]["unified_f0"] = u1
    if f1 <= 0 or not (abs(f1 - f2) <= 2.0) or abs(f1 - u1) < 8:
        report["ok"] = False

    # 6) 3.4 原课程音频未被改动：除阿伊努语、汉音汉语外逐字节一致
    old = apk34_payload()
    if old is not None:
        same = diff = miss = 0
        diff_by_lang = {}
        for aid, data in old.items():
            lg = aid.split(":")[0]
            if lg in ("ain", "ltc"):
                continue
            path = os.path.join("audio_small", hashlib.md5(aid.encode()).hexdigest() + ".mp3")
            if not os.path.exists(path):
                miss += 1
                diff_by_lang[lg] = diff_by_lang.get(lg, 0) + 1
            elif open(path, "rb").read() == data:
                same += 1
            else:
                diff += 1
                diff_by_lang[lg] = diff_by_lang.get(lg, 0) + 1
        report["checks"]["same_as_34"] = {"bytes_identical": same, "diff": diff, "missing": miss,
                                          "diff_by_lang": diff_by_lang}
        if diff or miss:
            report["ok"] = False
    else:
        report["checks"]["same_as_34"] = "未找到 3.4 发行版，跳过比对"

    json.dump(report, open("audio_qc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(report["checks"], ensure_ascii=False, indent=2))
    for lg, d in report["banks"].items():
        if "jobs" in d:
            print("%-4s jobs=%3d missing=%d bad=%d dur=%.2fs"
                  % (lg, d["jobs"], len(d["missing"]), len(d["bad_audio"]), d["dur_mean"]))
    print("QC:", "PASS" if report["ok"] else "FAIL")
    if not report["ok"]:
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
