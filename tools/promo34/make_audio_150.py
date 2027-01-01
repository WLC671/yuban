# -*- coding: utf-8 -*-
"""把主题曲母带（104 小节 / 100 BPM / 2.4s 每小节）剪成 150.0 秒成片音轨。

编排（第三版 · 更新篇：全部切在小节线、且小节号均为 4 的倍数 -> 和声都落在 D 和弦上）：
  1. intro   0:00.0-0:09.6   4 小节   八音盒动机 + pad（取前 4 小节）
  2. verse1  0:09.6-0:38.4  12 小节   主歌一（S1 v3.2）
  3. pre     0:38.4-0:57.6   8 小节   导歌（S2 v3.3）
  4. chorus1 0:57.6-1:36.0  16 小节   副歌一（S3 历史地图）
  5. verse2  1:36.0-1:55.2   8 小节   安静段（S4 提速与修订，原第 45-52 小节）
  6. final   1:55.2-2:24.0  12 小节   终副歌（S5 版本长河 · 总账 · 获取，原第 81-92 小节）
  7. outro   2:24.0-2:30.0  2.5 小节 尾奏前 6 秒并淡出
小节合计 4+12+8+16+8+12+2.5 = 62.5 小节 = 150.0 秒
输出: .tmp/promo34/theme_150.wav（48k / 16-bit / 立体声，150.000s）
"""
import os, wave
import numpy as np

SR = 48000
BAR = 2.4
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, '.work-src', 'theme_master.wav')
OUT = os.path.join(ROOT, '.tmp', 'promo34', 'theme_150.wav')

SEGS = [
    ('intro',    0,   4, 'intro'),
    ('verse1',   8,  20, 'verse1'),
    ('pre',     20,  28, 'pre'),
    ('chorus1', 28,  44, 'chorus1'),
    ('verse2',  44,  52, 'verse2'),
    ('final',   80,  92, 'final'),
    ('outro',   96, 98.5, 'outro'),
]
XFADE = 0.03   # 30 ms equal-power crossfade at every splice

with wave.open(SRC, 'rb') as w:
    assert w.getnchannels() == 2 and w.getsampwidth() == 2 and w.getframerate() == SR
    dur_src = w.getnframes() / SR
    pcm = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').reshape(-1, 2).astype(np.float32) / 32768.0

def slice_bars(b0, b1):
    i0 = int(round(b0 * BAR * SR)); i1 = int(round(b1 * BAR * SR))
    assert 0 <= i0 < i1 <= len(pcm), (b0, b1, len(pcm) / SR)
    return pcm[i0:i1].copy()

xf = int(XFADE * SR)
parts = [slice_bars(b0, b1) for _, b0, b1, _ in SEGS]
total = sum(len(p) for p in parts) - xf * (len(parts) - 1)
out = np.zeros((total, 2), np.float32)
pos = 0
for k, p in enumerate(parts):
    if k == 0:
        out[:len(p)] = p; pos = len(p); continue
    # crossfade tail of out with head of p
    start = pos - xf
    t = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    out[start:pos] = out[start:pos] * np.cos(t * np.pi / 2) + p[:xf] * np.sin(t * np.pi / 2)
    out[pos:pos + len(p) - xf] = p[xf:]
    pos += len(p) - xf
assert pos == total

# 目标 150.000s 精确对齐：不足补静音 / 超出裁掉并做尾部淡出
TARGET = int(round(150.0 * SR))
if total < TARGET:
    out = np.vstack([out, np.zeros((TARGET - total, 2), np.float32)])
elif total > TARGET:
    out = out[:TARGET]
# 尾部 4.5 s fade out（等功率曲线，最后 0.3 s 保证到 0），开头 12 ms 极短淡入防爆点
fo = int(4.5 * SR)
out[-fo:] *= (np.linspace(1, 0, fo, dtype=np.float32) ** 1.7)[:, None]
fi = int(0.012 * SR)
out[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)[:, None]
# 峰值归一 0.94
pk = float(np.abs(out).max())
out *= 0.94 / pk
print('total frames', len(out), 'dur', len(out) / SR, 'peak', float(np.abs(out).max()))

# 分段体检
import math
pos_t = 0.0
for name, b0, b1, _ in SEGS:
    d = (b1 - b0) * BAR
    if name == 'outro': d -= 0.03 * 6
    a = int(pos_t * SR); b = min(TARGET, int((pos_t + d) * SR))
    seg = out[a:b].astype(np.float64)
    rms = 20 * math.log10(float(np.sqrt(np.mean(seg ** 2))) + 1e-12)
    print('  %-8s %6.2f-%6.2f  rms %6.2f dB  pk %.3f' % (name, pos_t, pos_t + d, rms, float(np.abs(seg).max())))
    pos_t += d - 0.03

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
print('wrote', OUT, round(os.path.getsize(OUT) / 1048576, 2), 'MB')
