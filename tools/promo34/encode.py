# -*- coding: utf-8 -*-
"""把 .tmp/promo34/frames/f_00000..04499.jpg + theme_150.wav 合成为 150.0 秒成片。

用法: python tools/promo34/encode.py [输出 mp4 路径]
"""
import os, subprocess, sys, time
import imageio_ffmpeg

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FF = imageio_ffmpeg.get_ffmpeg_exe()
FRAMES = os.path.join(ROOT, '.tmp', 'promo34', 'frames', 'f_%05d.jpg')
WAV = os.path.join(ROOT, '.tmp', 'promo34', 'theme_150.wav')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, '.tmp', 'promo34', 'yubox-3.4-promo.mp4')

cmd = [
    FF, '-y', '-hide_banner', '-loglevel', 'warning',
    '-framerate', '30', '-start_number', '0', '-i', FRAMES,
    '-i', WAV,
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=lanczos,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p',
    '-profile:v', 'high', '-level', '4.1', '-g', '60', '-bf', '2',
    '-color_range', 'tv', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
    '-af', 'volume=-1.5dB',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
    '-movflags', '+faststart', '-t', '150',
    OUT,
]
t0 = time.time()
print('ffmpeg:', FF, flush=True)
r = subprocess.run(cmd)
print('exit', r.returncode, 'in', round(time.time() - t0, 1), 's', flush=True)
if r.returncode == 0 and os.path.exists(OUT):
    print('size', round(os.path.getsize(OUT) / 1048576, 2), 'MB ->', OUT, flush=True)
sys.exit(r.returncode)
