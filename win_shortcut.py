# -*- coding: utf-8 -*-
"""Windows 快捷方式(.lnk)图标更新 + shell 图标缓存刷新。

用纯 ctypes 调 IShellLinkW COM 接口，零第三方依赖，PyInstaller 打包无负担。

用法：
  update_shortcut_icon(lnk_path, ico_path, ico_index=0)
  刷新：
  notify_shell_assoc_changed()
"""
import ctypes
import os
from ctypes import wintypes

# CLSID_ShellLink = {00021401-0000-0000-C000-000000000046}
CLSID_ShellLink = ctypes.c_char_p(bytes.fromhex("0114020000000000c000000000000046")[::-1].hex().encode() if False else b"")  # placeholder

# 直接用 GUID 结构
class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", ctypes.c_ubyte * 8),
    ]


def _guid(d1, d2, d3, d4_bytes):
    g = GUID()
    g.Data1 = d1
    g.Data2 = d2
    g.Data3 = d3
    g.Data4 = (ctypes.c_ubyte * 8)(*d4_bytes)
    return g


CLSID_ShellLink_GUID = _guid(0x00021401, 0x0000, 0x0000,
                             (0xC0, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x46))
IID_IShellLinkW_GUID = _guid(0x000214F9, 0x0000, 0x0000,
                             (0xC0, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x46))
IID_IPersistFile_GUID = _guid(0x0000010B, 0x0000, 0x0000,
                              (0xC0, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x46))


def update_shortcut_icon(lnk_path, ico_path, ico_index=0):
    """把 lnk_path 指向的快捷方式图标改成 ico_path（第 ico_index 个图）。返回是否成功。"""
    ole32 = ctypes.windll.ole32
    shell32 = ctypes.windll.shell32

    ole32.CoInitialize(None)  # 必须初始化 COM 线程

    psl = ctypes.c_void_p()
    hr = ole32.CoCreateInstance(
        ctypes.byref(CLSID_ShellLink_GUID), None, 1,  # CLSCTX_INPROC_SERVER
        ctypes.byref(IID_IShellLinkW_GUID), ctypes.byref(psl))
    if hr != 0 or not psl:
        return False

    # IShellLinkW 虚表：0=QueryInterface 1=AddRef 2=Release 3=GetPath 4=GetIDList
    #   5=SetIDList 6=GetDescription 7=SetDescription 8=GetWorkingDirectory
    #   9=SetWorkingDirectory 10=GetArguments 11=SetArguments 12=GetHotkey
    #   13=SetHotkey 14=GetShowCmd 15=SetShowCmd 16=GetIconLocation 17=SetIconLocation
    #   18=SetRelativePath 19=Resolve 20=SetPath
    vtable = ctypes.cast(psl, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents

    QueryInterface = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p,
                                        ctypes.POINTER(GUID), ctypes.POINTER(ctypes.c_void_p))(vtable[0])
    AddRef = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(vtable[1])
    Release = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(vtable[2])
    SetIconLocation = ctypes.WINFUNCTYPE(
        ctypes.c_long, ctypes.c_void_p,
        wintypes.LPCWSTR, ctypes.c_int)(vtable[17])

    ok = False

    # 通过 QueryInterface 拿 IPersistFile
    pfile = ctypes.c_void_p()
    if QueryInterface(psl, ctypes.byref(IID_IPersistFile_GUID), ctypes.byref(pfile)) == 0 and pfile:
        pf_vt = ctypes.cast(pfile, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        # IPersistFile: 0=QI 1=AddRef 2=Release 3=GetClassID 4=IsDirty 5=Load 6=Save 7=SaveCompleted 8=GetCurFile
        Load = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p,
                                  wintypes.LPCWSTR, ctypes.c_ulong)(pf_vt[5])
        Save = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p,
                                  wintypes.LPCWSTR, ctypes.c_int)(pf_vt[6])
        pRelease = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(pf_vt[2])

        # 顺序很关键：先 Load 现有 .lnk（读目标路径/参数/工作目录），
        # 再 SetIconLocation 改图标，最后 Save 回写。Load 会重置对象状态，
        # 若先 SetIconLocation 再 Load，图标设置会被清掉。
        lnk_abs = os.path.abspath(lnk_path)
        if Load(pfile, lnk_abs, 2) == 0:  # STGM_READWRITE
            if SetIconLocation(psl, ico_path, ico_index) == 0:
                ok = Save(pfile, lnk_abs, 1) == 0  # fRemember=TRUE
        pRelease(pfile)

    # 释放 psl
    Release(psl)
    ole32.CoUninitialize()
    return ok


def notify_item_changed(path):
    """单条通知：告诉 shell 这个 .lnk 已变更，让它重新取图标。

    SHCNE_UPDATEITEM = 0x00002000，SHCNF_PATHW = 0x0005。
    旧版只发 SHCNE_ASSOCCHANGED，Windows 10/11 下不会让已存在的快捷方式
    重新读取图标（表现为「.lnk 已指向新 ico，但桌面还是旧紫色」）。
    """
    try:
        shell32 = ctypes.windll.shell32
        shell32.SHChangeNotify(0x00002000, 0x0005, ctypes.c_wchar_p(path), None)
    except Exception:
        pass


def notify_shell_assoc_changed():
    """通知 shell 图标缓存失效，强制刷新桌面/任务栏图标。"""
    shell32 = ctypes.windll.shell32
    # SHChangeNotify(0x08000000 /*SHCNE_ASSOCCHANGED*/, 0x0000, NULL, NULL)
    shell32.SHChangeNotify(0x08000000, 0x0000, None, None)


def _known_folder(guid_tuple):
    """用 SHGetKnownFolderPath 获取已知文件夹路径（桌面可能被重定向到 D 盘等）。"""
    d1, d2, d3, d4 = guid_tuple
    g = GUID(d1, d2, d3, (ctypes.c_ubyte * 8)(*d4))
    buf = ctypes.c_wchar_p()
    try:
        hr = ctypes.windll.shell32.SHGetKnownFolderPath(
            ctypes.byref(g), 0, None, ctypes.byref(buf))
        if hr != 0:
            return None
        return buf.value
    finally:
        if buf.value:
            ctypes.windll.ole32.CoTaskMemFree(buf)


# FOLDERID_Desktop = {B4BFCC3A-DB2C-424C-B029-7FE99A87C641}
_DESKTOP = (0xB4BFCC3A, 0xDB2C, 0x424C, (0xB0, 0x29, 0x7F, 0xE9, 0x9A, 0x87, 0xC6, 0x41))
# FOLDERID_Programs = {A77F5D77-2E2B-44C3-A6A2-ABA601054A51}
_PROGRAMS = (0xA77F5D77, 0x2E2B, 0x44C3, (0xA6, 0xA2, 0xAB, 0xA6, 0x01, 0x05, 0x4A, 0x51))


def find_shortcuts(admin=False):
    """返回需要更新的快捷方式路径列表：桌面 + 开始菜单。"""
    import os
    name = "百语匣 · 管理员版" if admin else "百语匣"
    results = []
    # 桌面（用已知文件夹，兼容重定向到 D 盘等）
    desktop = _known_folder(_DESKTOP) or os.path.join(os.path.expanduser("~"), "Desktop")
    if desktop and os.path.isdir(desktop):
        try:
            for f in os.listdir(desktop):
                if f == name + ".lnk" or f.startswith(name + ".lnk"):
                    results.append(os.path.join(desktop, f))
        except OSError:
            pass
    # 开始菜单（当前用户）
    programs = _known_folder(_PROGRAMS) or os.path.join(
        os.path.expanduser("~"), "AppData", "Roaming", "Microsoft", "Windows",
        "Start Menu", "Programs")
    sm = os.path.join(programs, name)
    if os.path.isdir(sm):
        try:
            for f in os.listdir(sm):
                if f.endswith(".lnk") and "卸载" not in f and "uninstall" not in f.lower():
                    results.append(os.path.join(sm, f))
        except OSError:
            pass
    # 任务栏固定（用户手动固定过时才会存在）
    pinned = os.path.join(os.environ.get("APPDATA", ""),
                          "Microsoft", "Internet Explorer", "Quick Launch",
                          "User Pinned", "TaskBar")
    if pinned and os.path.isdir(pinned):
        try:
            for f in os.listdir(pinned):
                if f.endswith(".lnk") and (f == name + ".lnk" or f.startswith(name)):
                    results.append(os.path.join(pinned, f))
        except OSError:
            pass
    return results


if __name__ == "__main__":
    import sys
    print("快捷方式：", find_shortcuts(False))
