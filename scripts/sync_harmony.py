# -*- coding: utf-8 -*-
"""把 mobile/www（index.html + audio/*.mp3）同步到鸿蒙 rawfile 资源目录。

用法：python scripts/sync_harmony.py
效果：harmony/entry/src/main/resources/rawfile/ 下生成 index.html 与 audio/*.mp3，
      DevEco Studio 里直接 Build 即可把网页资源打进 HAP。
以后改了 mobile/www（重新 build_app.py --mobile 后）再跑一次即可。
"""
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WWW = os.path.join(ROOT, "mobile", "www")
RAW = os.path.join(ROOT, "harmony", "entry", "src", "main", "resources", "rawfile")


def main():
    if not os.path.exists(os.path.join(WWW, "index.html")):
        raise SystemExit("未找到 mobile/www/index.html，请先执行：python build_app.py --mobile")
    os.makedirs(os.path.join(RAW, "audio"), exist_ok=True)

    shutil.copyfile(os.path.join(WWW, "index.html"), os.path.join(RAW, "index.html"))

    src_audio = os.path.join(WWW, "audio")
    dst_audio = os.path.join(RAW, "audio")
    want = set(os.listdir(src_audio))
    # 清理已过时的旧音频，避免打进无用的 mp3
    removed = 0
    for name in os.listdir(dst_audio):
        if name not in want:
            os.remove(os.path.join(dst_audio, name))
            removed += 1
    copied = 0
    for name in want:
        s = os.path.join(src_audio, name)
        d = os.path.join(dst_audio, name)
        if not os.path.exists(d) or os.path.getsize(d) != os.path.getsize(s):
            shutil.copyfile(s, d)
            copied += 1
    total = sum(os.path.getsize(os.path.join(dst_audio, n)) for n in want)
    html = os.path.getsize(os.path.join(RAW, "index.html"))
    print("已同步 rawfile：index.html %.1f MB，音频 %d 段 %.1f MB（新拷 %d，清理旧 %d）"
          % (html / 1048576, len(want), total / 1048576, copied, removed))


if __name__ == "__main__":
    main()
