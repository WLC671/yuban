# -*- coding: utf-8 -*-
"""尾音声库（AI neural voice bank）。

3.5 口径（2027-01-02 修订）：
  * 读音已经确定、跟韩语读音同一类的语言 —— 南通话等 7 门汉语方言、粤语、
    汉音汉语 —— 不算「尾音不确定」，统一用**韩语声库**（`ko-KR-SunHiNeural`，
    语速 -8%，不调音高），不单独设声库；它们的朗读文本仍按各自记音：
    方言用原拉丁记音（3.4 做法）、粤语用 Jyutping 转谚文（`yue_phon.py`）、
    汉音汉语按中古音拟音（Baxter）转谚文（`hanyin_ko.py`）。
  * 只有读音跟韩语**不完全一样**的语言（阿伊努语）才自设声库：固定一套神经
    音色 + 语速 / 音高档案，朗读文本按阿伊努语音位（IPA）转写（`ain_ko.py`），
    把它当阿伊努语自己的语言读，不当日语、韩语或汉语。

声库只影响音频合成参数与朗读文本，不改卡片原文与界面显示。
"""

from ain_ko import ain_reading
from hanyin_ko import ltc_reading
from yue_phon import yue_to_hangul

# 统一韩语声库（读音已确定、跟韩语读音同类的语言共用）
UNIFIED_KO_VOICE = "ko-KR-SunHiNeural"
DEFAULT_RATE = "-8%"
DEFAULT_PITCH = "+0Hz"

# 自设声库：只有「尾音不确定」的语言才有自己的档案
# voice: edge-tts neural voice；rate / pitch: 固定韵律参数；name: 声库名
VOICEBANK = {
    # 阿伊努语：按阿伊努语音位（IPA）转写后朗读，声库单独固定一档
    "ain": {"voice": "ko-KR-SunHiNeural", "rate": "-6%", "pitch": "-15Hz",
            "name": "阿伊努语·自设声库 01", "tail": "ko", "ipa": True},
}


def profile(lang):
    """取自设声库档案；没有自设声库的语言返回 None。"""
    return VOICEBANK.get(lang)


def opts_for(lang, default_voice=None):
    """返回 (voice, rate, pitch)。没有自设声库的语言走统一韩语声库参数。"""
    p = VOICEBANK.get(lang)
    if p:
        return p["voice"], p["rate"], p["pitch"]
    return default_voice or UNIFIED_KO_VOICE, DEFAULT_RATE, DEFAULT_PITCH


def speak_text(lang, item):
    """取卡片的朗读文本（item 为卡片字典：f 原文 / p 注音 / sp 读音）。

    * ain：按阿伊努语音位（p 罗马字，缺则片假名）转写
    * ltc：按中古音拟音（p，Baxter）转写；单元 1 的单个声母取字母代表字的中古音
    * yue：3.4 做法，Jyutping 转谚文
    * 其余（含 7 门方言）：3.4 原文，拉丁记音直接交韩语声库
    """
    if isinstance(item, str):
        item = {"f": item, "sp": item, "p": item}
    sp = item.get("sp") or item.get("f") or ""
    if lang == "ain":
        return ain_reading(item.get("f"), item.get("p"), sp)
    if lang == "ltc":
        return ltc_reading(item.get("f"), item.get("p")) or sp
    if lang == "yue":
        return yue_to_hangul(sp)
    return sp
