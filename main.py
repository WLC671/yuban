# -*- coding: utf-8 -*-
"""百语匣 EXE 启动器：用本机 Chrome / Edge 的应用窗口模式打开内置 HTML 应用。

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


def apply_icon_settings(lang, color, admin, store=None):
    """按「图标文字(母语) + 主题色」生成 ICO 并更新桌面/开始菜单快捷方式图标。

    两者都为空 = 用户改回了默认图标：把快捷方式的图标指回程序自带图标（还原，不生成）。
    任何一步失败都静默跳过，绝不影响应用本身。
    """
    try:
        import hashlib
        import shutil
        from win_icon_gen import generate
        from win_shortcut import (update_shortcut_icon, notify_shell_assoc_changed,
                                  notify_item_changed, find_shortcuts)

        lang = lang or ""
        color = color or ""
        changed = False

        if not lang and not color:
            # 用户把图标改回了默认：快捷方式不再指向自定义 ico，还原成程序自带图标
            for lnk in find_shortcuts(admin):
                try:
                    if update_shortcut_icon(lnk, "", 0):
                        changed = True
                        notify_item_changed(lnk)
                except Exception:
                    continue
        else:
            if store is None:
                store = os.path.join(os.path.expanduser("~"), ".yuban-admin" if admin else ".yuban")
            os.makedirs(store, exist_ok=True)
            # 每次换一个带内容指纹的文件名：Explorer 的图标缓存按路径记，
            # 路径不变时即使 .lnk 更新、发了通知也可能继续显示旧图标。
            tag = hashlib.md5((lang + "|" + color).encode("utf-8")).hexdigest()[:8]
            ico = os.path.join(store, "app_icon_%s.ico" % tag)
            generate(lang, color, ico)
            # 兼容旧版快捷方式 / 任务栏固定项仍指向 app_icon.ico 的情况
            try:
                shutil.copyfile(ico, os.path.join(store, "app_icon.ico"))
            except Exception:
                pass
            # 清掉更早的版本化图标（保留当前这个）
            try:
                for name in os.listdir(store):
                    if name.startswith("app_icon_") and name.endswith(".ico") and name != os.path.basename(ico):
                        try:
                            os.remove(os.path.join(store, name))
                        except Exception:
                            pass
            except Exception:
                pass

            for lnk in find_shortcuts(admin):
                try:
                    if update_shortcut_icon(lnk, ico, 0):
                        changed = True
                        notify_item_changed(lnk)
                except Exception:
                    continue

        if changed:
            try:
                notify_shell_assoc_changed()
            except Exception:
                pass
        return True
    except Exception:
        return False


def sync_windows_icon(admin):
    """启动时先把快捷方式图标同步成存档里的设置（首次安装 / 手工改过存档时兜底）。"""
    try:
        from win_icon_reader import read_icon_settings

        lang, color = read_icon_settings(admin)
        if not lang and not color:
            return
        apply_icon_settings(lang, color, admin)
    except Exception:
        pass


def start_icon_server(admin):
    """本机回环小服务：应用内一改图标设置，页面立刻请求 /icon?lang=&color=，
    这里就地重生成 ICO + 更新快捷方式，桌面图标即时生效（不必重启应用）。

    只监听 127.0.0.1 的临时端口，端口通过启动参数 ?icp=端口 告诉页面。
    返回 (server, port)；失败返回 (None, 0)，不影响启动。
    """
    try:
        import threading
        import urllib.parse
        from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

        store = os.path.join(os.path.expanduser("~"), ".yuban-admin" if admin else ".yuban")
        lock = threading.Lock()

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                try:
                    u = urllib.parse.urlparse(self.path)
                    if u.path != "/icon":
                        self.send_response(404)
                        self.end_headers()
                        return
                    q = urllib.parse.parse_qs(u.query)
                    lang = (q.get("lang") or [""])[0][:32]
                    color = (q.get("color") or [""])[0][:32]
                    # 只允许语言代码字符，杜绝奇怪输入
                    if not all((ch.isalnum() or ch in "_-") for ch in lang + color):
                        self.send_response(400)
                        self.end_headers()
                        return
                    self.send_response(200)
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.send_header("Cache-Control", "no-store")
                    self.end_headers()

                    def work():
                        with lock:
                            apply_icon_settings(lang, color, admin, store)

                    threading.Thread(target=work, daemon=True).start()
                except Exception:
                    try:
                        self.send_response(500)
                        self.end_headers()
                    except Exception:
                        pass

        srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        return srv, port
    except Exception:
        return None, 0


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


def main():
    global HTML_NAME, html_path, IS_ADMIN, store_dir, profile_dir

    HTML_NAME, html_path = pick_html()
    IS_ADMIN = HTML_NAME == ADMIN_HTML

    # 存档目录：正式版与管理版分开，互不覆盖
    store_dir = os.path.join(os.path.expanduser("~"), ".yuban-admin" if IS_ADMIN else ".yuban")
    profile_dir = os.path.join(store_dir, "browser")
    os.makedirs(profile_dir, exist_ok=True)

    # 3.1 修订：启动前同步桌面图标（读存档 -> 生成 ICO -> 更新快捷方式）
    sync_windows_icon(IS_ADMIN)

    # 本机回环小服务：页面里改了「图标文字/主题色」会立刻回调这里，桌面图标即时更新
    icon_server, icon_port = start_icon_server(IS_ADMIN)

    url = "file:///" + os.path.abspath(html_path).replace("\\", "/")
    if icon_port:
        url += "?icp=%d" % icon_port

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

    # 应用窗口关闭后收掉本机图标回调服务
    try:
        if icon_server:
            icon_server.shutdown()
            icon_server.server_close()
    except Exception:
        pass


if __name__ == "__main__":
    main()
