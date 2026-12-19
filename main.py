# -*- coding: utf-8 -*-
"""语伴 EXE 启动器：用本机 Chrome / Edge 的应用窗口模式打开内置 HTML 应用。

早期版本用 pywebview（WebView2）。部分电脑上的 WebView2 运行时会崩溃
（msedgewebview2.exe 在 msedge.dll 里 0xc0000005），窗口一片空白。
现在改成调用本机浏览器：
  * Chrome 优先，其次 Edge；
  * --app=file:///... 打开成独立窗口（无地址栏、无标签页）；
  * --user-data-dir 固定到专属配置目录，localStorage 存档关窗不丢；
  * 正式版与管理版各用各的配置目录，互不覆盖。
两者都找不到时退回系统默认浏览器打开。
"""
import os
import subprocess
import sys
import webbrowser

ADMIN_HTML = "language-learning-admin.html"
NORMAL_HTML = "language-learning.html"


def resource_path(rel):
    """兼容 PyInstaller onefile 与源码运行。"""
    if getattr(sys, "frozen", False):
        base = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, rel)


def pick_html():
    """管理员版 / 正式版共用同一份启动器：谁被打包进来就用谁。"""
    for name in (ADMIN_HTML, NORMAL_HTML):
        p = resource_path(name)
        if os.path.exists(p):
            return name, p
    alt = os.path.join(os.path.dirname(sys.executable), NORMAL_HTML)
    if os.path.exists(alt):
        return NORMAL_HTML, alt
    raise SystemExit("找不到 language-learning.html，安装包不完整")


def find_browsers():
    """按优先级返回可用的 Chromium 系浏览器路径。"""
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
    local = os.environ.get("LOCALAPPDATA", "")
    candidates = [
        os.path.join(pf, r"Google\Chrome\Application\chrome.exe"),
        os.path.join(pf86, r"Google\Chrome\Application\chrome.exe"),
        os.path.join(local, r"Google\Chrome\Application\chrome.exe"),
        os.path.join(pf86, r"Microsoft\Edge\Application\msedge.exe"),
        os.path.join(pf, r"Microsoft\Edge\Application\msedge.exe"),
    ]
    out = []
    for p in candidates:
        if p and os.path.exists(p) and p not in out:
            out.append(p)
    return out


HTML_NAME, html_path = pick_html()
IS_ADMIN = HTML_NAME == ADMIN_HTML

# 存档目录：正式版与管理版分开，互不覆盖
store_dir = os.path.join(os.path.expanduser("~"), ".yuban-admin" if IS_ADMIN else ".yuban")
profile_dir = os.path.join(store_dir, "browser")
os.makedirs(profile_dir, exist_ok=True)

url = "file:///" + os.path.abspath(html_path).replace("\\", "/")
title = "语伴 · 管理员版" if IS_ADMIN else "语伴 · 从零到会"

# 把页面标题写进窗口标题：Chromium --app 模式默认用页面 <title>
args_common = [
    "--app=" + url,
    "--user-data-dir=" + profile_dir,
    "--window-size=1100,760",
    "--no-first-run",
    "--no-default-browser-check",
    "--disable-session-crashed-bubble",
    "--hide-crash-restore-bubble",
    "--autoplay-policy=no-user-gesture-required",
    "--disable-background-networking",
    "--disable-component-update",
]

launched = False
for exe in find_browsers():
    try:
        proc = subprocess.Popen([exe] + args_common)
        # 等待应用窗口关闭；浏览器若把请求转交已有实例会很快返回，同样没问题
        try:
            proc.wait()
        except KeyboardInterrupt:
            pass
        launched = True
        break
    except Exception:
        continue

if not launched:
    # 没有任何 Chromium 系浏览器：退回默认浏览器（无应用窗口样式）
    webbrowser.open(url, new=1)
