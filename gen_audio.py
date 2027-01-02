# -*- coding: utf-8 -*-
"""为全部词条生成 mp3 发音，带磁盘缓存（可断点续跑），最后组装 audio_data.json。

用法：
  python gen_audio.py                       # 生成全部缺失音频 + 压缩 + 组装
  python gen_audio.py --langs ltc,ain --force   # 只重生成指定语言（覆盖旧缓存）
  python gen_audio.py --compress            # 重新压缩缺失项并组装
  python gen_audio.py --assemble            # 只组装 audio_data.json
"""
import os
import json
import asyncio
import base64
import hashlib
import sys

import edge_tts
from curriculum import LANGS, audio_jobs
from voicebank import opts_for

CACHE = "audio_cache"
SMALL = "audio_small"
os.makedirs(CACHE, exist_ok=True)
JOBS = audio_jobs()


def fname(aid, base=None):
    return os.path.join(base or CACHE, hashlib.md5(aid.encode()).hexdigest() + ".mp3")


def select_jobs(langs=None):
    if not langs:
        return JOBS
    keep = set(langs)
    return [j for j in JOBS if j[2] in keep]


def compress_all(jobs=None, force=False):
    """把 48kbps 原始 mp3 重编码成 24kbps 单声道，体积约减半。"""
    import miniaudio
    import lameenc
    os.makedirs(SMALL, exist_ok=True)
    n = 0
    for aid, text, lang in (jobs if jobs is not None else JOBS):
        src, dst = fname(aid), fname(aid, SMALL)
        if not force and os.path.exists(dst) and os.path.getsize(dst) > 500:
            continue
        if not os.path.exists(src):
            continue
        data = open(src, "rb").read()
        try:
            dec = miniaudio.decode(data, output_format=miniaudio.SampleFormat.SIGNED16,
                                   nchannels=1, sample_rate=24000)
            enc = lameenc.Encoder()
            enc.set_bit_rate(24)
            enc.set_in_sample_rate(24000)
            enc.set_channels(1)
            enc.set_quality(5)
            out = bytes(enc.encode(dec.samples.tobytes()) + enc.flush())
            with open(dst, "wb") as f:
                f.write(out)
            n += 1
        except Exception as e:
            print("压缩失败", aid, e, flush=True)
    print("压缩完成 %d 个" % n, flush=True)


async def one(sem, aid, text, lang, force=False):
    p = fname(aid)
    if not force and os.path.exists(p) and os.path.getsize(p) > 500:
        return 0
    voice, rate, pitch = opts_for(lang, LANGS.get(lang, {}).get("voice"))
    async with sem:
        for attempt in range(3):
            try:
                mp3 = b""
                c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
                async for ch in c.stream():
                    if ch["type"] == "audio":
                        mp3 += ch["data"]
                if len(mp3) > 500:
                    with open(p, "wb") as f:
                        f.write(mp3)
                    return 1
            except Exception:
                await asyncio.sleep(1.5 * (attempt + 1))
    print("FAIL", aid, text, flush=True)
    return -1


async def main(jobs, force=False):
    sem = asyncio.Semaphore(10)
    tasks = [one(sem, aid, text, lang, force) for aid, text, lang in jobs]
    done = new = fail = 0
    for coro in asyncio.as_completed(tasks):
        r = await coro
        done += 1
        if r == 1:
            new += 1
        elif r == -1:
            fail += 1
        if done % 100 == 0 or done == len(jobs):
            print("进度 %d/%d 新生成 %d 失败 %d" % (done, len(jobs), new, fail), flush=True)


def assemble():
    """输出 audio_data.json: {map:{aid:code}, audio:{code:base64}}"""
    mp, au = {}, {}
    total = 0
    use_small = os.path.isdir(SMALL) and len(os.listdir(SMALL)) > len(JOBS) * 0.95
    for i, (aid, text, lang) in enumerate(JOBS):
        p = fname(aid, SMALL if use_small else CACHE)
        if not os.path.exists(p):
            continue
        data = open(p, "rb").read()
        if len(data) < 500:
            continue
        code = "%04d" % i
        mp[aid] = code
        au[code] = base64.b64encode(data).decode()
        total += len(data)
    json.dump({"map": mp, "audio": au}, open("audio_data.json", "w", encoding="utf-8"),
              ensure_ascii=False)
    print("音频组装完成: %d 段, 原始 %.1f MB, base64 %.1f MB"
          % (len(au), total / 1048576, total * 1.34 / 1048576))


if __name__ == "__main__":
    args = sys.argv[1:]
    langs = None
    if "--langs" in args:
        langs = args[args.index("--langs") + 1].split(",")
    force = "--force" in args
    jobs = select_jobs(langs)
    if "--assemble" in args:
        assemble()
    elif "--compress" in args:
        compress_all(jobs, force)
        assemble()
    else:
        if jobs:
            asyncio.run(main(jobs, force))
        compress_all(jobs, force)
        assemble()
