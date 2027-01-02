# -*- coding: utf-8 -*-
"""生成 Windows 安装包（NSIS）：正式版 / 管理员破解版。

数据安全约定（2.1 起执行包安装）：
  * 程序装到用户目录（默认 %LOCALAPPDATA%\\Programs\\Yuban），不需要管理员权限；
  * 学习存档由程序存放在 %USERPROFILE%\\.yuban\\browser（管理员版 .yuban-admin\\browser），
    与安装目录完全分离。安装、覆盖升级、卸载都不会碰到这两个目录；
  * 升级时沿用旧注册表里的安装目录，原地覆盖 EXE（运行中的旧 EXE 先改名成 .old 再替换），
    不整目录删除，不清理用户配置；
  * 卸载器只删自己的 EXE、快捷方式、开始菜单项和注册表卸载项，保留学习数据。

用法：python make_installer.py [--nsis <makensis.exe 路径>]
依赖：dist/ 下已有两个最新版 EXE；NSIS 便携版解压在 .tmp/nsis/nsis-3.10/。
"""
import os
import shutil
import subprocess
import sys

VERSION = "3.5"
ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
STAGE = os.path.join(ROOT, ".tmp", "nsis_stage")
OUT = os.path.join(ROOT, ".tmp", "nsis_out")

# id, 显示名, 安装后的 EXE 名, 源 EXE, 默认安装子目录, 注册表键, 数据目录提示, 输出安装包名
APPS = [
    dict(
        id="normal",
        display="百语匣",
        exe="百语匣.exe",
        src=os.path.join(DIST, "百语匣-从零到会.exe"),
        subdir="Yuban",
        regkey="Yuban",
        uninst="Yuban",
        datadir=r"%USERPROFILE%\.yuban",
        out=os.path.join(DIST, "百语匣-%s-安装包.exe" % VERSION),
        run_desc="现在启动百语匣",
        shortcut="百语匣",
    ),
    dict(
        id="admin",
        display="百语匣 · 管理员版",
        exe="百语匣-管理员破解版.exe",
        src=os.path.join(DIST, "百语匣-管理员破解版.exe"),
        subdir="YubanAdmin",
        regkey="YubanAdmin",
        uninst="YubanAdmin",
        datadir=r"%USERPROFILE%\.yuban-admin",
        out=os.path.join(DIST, "百语匣-管理员版-%s-安装包.exe" % VERSION),
        run_desc="现在启动百语匣 · 管理员版",
        shortcut="百语匣 · 管理员版",
    ),
]

NSI = r'''Unicode true
!include "MUI2.nsh"
!include "LogicLib.nsh"
!include "FileFunc.nsh"
!include "StrFunc.nsh"
${StrStr}

!define APP_NAME "@DISPLAY@"
!define APP_EXE "@EXE@"
!define APP_VER "@VERSION@"
!define REG_KEY "Software\@REGKEY@"
!define UNINST_KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\@UNINST@"
!define DATA_DIR "@DATADIR@"

Name "${APP_NAME}"
OutFile "@OUTFILE@"
InstallDir "$LOCALAPPDATA\Programs\@SUBDIR@"
InstallDirRegKey HKCU "${REG_KEY}" "InstallDir"
RequestExecutionLevel user
BrandingText "${APP_NAME} ${APP_VER}"
ShowInstDetails show
ShowUninstDetails show

!define MUI_ICON "@ICON@"
!define MUI_UNICON "@ICON@"
!define MUI_ABORTWARNING
!define MUI_WELCOMEPAGE_TITLE "${APP_NAME} ${APP_VER} 安装向导"
!define MUI_WELCOMEPAGE_TEXT "本安装包会把 ${APP_NAME} ${APP_VER} 安装到你的电脑上。$\r$\n$\r$\n$\r$\n学习进度保存在 $\"${DATA_DIR}$\" 里，和程序目录分开存放：$\r$\n  · 覆盖安装 / 升级到新版：原有存档、错题本、成绩全部保留；$\r$\n  · 卸载程序：也只删除程序本身，不删学习数据。$\r$\n$\r$\n如果是旧版本的更新，直接点「下一步」即可，不需要先卸载旧版。"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_RUN "$INSTDIR\${APP_EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "@RUNDESC@"
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

!insertmacro MUI_LANGUAGE "SimpChinese"

Function .onInit
  SetShellVarContext current

  ; 旧版本运行中会锁住同名 EXE，覆盖安装写文件时 NSIS 会弹「无法打开要写入的文件」。
  ; 先检测进程（含已改名成 app.old 的旧实例），提示关闭后再继续安装。
  StrCpy $R9 "0"
  nsExec::ExecToStack 'tasklist /FI "IMAGENAME eq ${APP_EXE}" /NH /FO CSV'
  Pop $0
  Pop $1
  ${StrStr} $2 $1 "${APP_EXE}"
  ${If} $2 != ""
    StrCpy $R9 "1"
  ${EndIf}
  nsExec::ExecToStack 'tasklist /FI "IMAGENAME eq app.old" /NH /FO CSV'
  Pop $0
  Pop $1
  ${StrStr} $2 $1 "app.old"
  ${If} $2 != ""
    StrCpy $R9 "1"
  ${EndIf}

  ${If} $R9 != "1"
    Goto yi_ready
  ${EndIf}

  ${If} ${Silent}
    Goto yi_close
  ${EndIf}
  MessageBox MB_OKCANCEL|MB_ICONEXCLAMATION "检测到 ${APP_NAME} 正在运行。$\r$\n$\r$\n覆盖安装前需要先关闭它，否则程序文件被占用，安装会失败。$\r$\n$\r$\n· 点「确定」：自动关闭 ${APP_NAME} 并继续安装（学习进度已自动保存，不会丢失）$\r$\n· 点「取消」：退出安装，请手动关闭后再运行安装包" IDOK yi_close IDCANCEL yi_abort

yi_close:
  nsExec::ExecToStack 'taskkill /IM "${APP_EXE}" /F /T'
  Pop $0
  Pop $1
  nsExec::ExecToStack 'taskkill /IM "app.old" /F /T'
  Pop $0
  Pop $1
  Sleep 500
  ; 最多再等 2 秒，确认进程已退出
  StrCpy $R8 "0"
  ${Do}
    nsExec::ExecToStack 'tasklist /FI "IMAGENAME eq ${APP_EXE}" /NH /FO CSV'
    Pop $0
    Pop $1
    ${StrStr} $2 $1 "${APP_EXE}"
    ${If} $2 == ""
      ${ExitDo}
    ${EndIf}
    IntOp $R8 $R8 + 1
    ${If} $R8 >= 4
      ${ExitDo}
    ${EndIf}
    Sleep 500
  ${Loop}
  ${If} $2 != ""
    MessageBox MB_OK|MB_ICONSTOP "${APP_NAME} 仍在运行，没能自动关闭。$\r$\n请手动关闭 ${APP_NAME} 的窗口后再运行安装包。" IDOK yi_abort
  ${EndIf}
  Goto yi_ready

yi_abort:
  Abort

yi_ready:
FunctionEnd

Section "!${APP_NAME}" SEC_MAIN
  SectionIn RO
  SetOutPath "$INSTDIR"

  ; —— 覆盖升级：先清掉上次升级遗留的 app.old / uninstall.old.exe，不碰任何用户数据 ——
  ${If} ${FileExists} "$INSTDIR\app.old"
    Delete "$INSTDIR\app.old"
    ${If} ${FileExists} "$INSTDIR\app.old"
      Delete /REBOOTOK "$INSTDIR\app.old"
    ${EndIf}
  ${EndIf}
  ${If} ${FileExists} "$INSTDIR\uninstall.old.exe"
    Delete "$INSTDIR\uninstall.old.exe"
    ${If} ${FileExists} "$INSTDIR\uninstall.old.exe"
      Delete /REBOOTOK "$INSTDIR\uninstall.old.exe"
    ${EndIf}
  ${EndIf}

  ; 旧 EXE 已在 .onInit 关闭：优先直接删除；若仍被占用（如杀毒瞬时锁定）再改名让位
  ${If} ${FileExists} "$INSTDIR\${APP_EXE}"
    ClearErrors
    Delete "$INSTDIR\${APP_EXE}"
    ${If} ${FileExists} "$INSTDIR\${APP_EXE}"
      ClearErrors
      Rename "$INSTDIR\${APP_EXE}" "$INSTDIR\app.old"
      ${IfNot} ${Errors}
        Delete /REBOOTOK "$INSTDIR\app.old"
      ${EndIf}
    ${EndIf}
  ${EndIf}
  ${If} ${FileExists} "$INSTDIR\${APP_EXE}"
    MessageBox MB_OK|MB_ICONSTOP "无法替换程序文件：$\r$\n$INSTDIR\${APP_EXE}$\r$\n$\r$\n请先在任务管理器里结束 ${APP_EXE}，或重启电脑后再运行安装包。"
    Quit
  ${EndIf}
  ${If} ${FileExists} "$INSTDIR\uninstall.exe"
    ClearErrors
    Delete "$INSTDIR\uninstall.exe"
    ${If} ${FileExists} "$INSTDIR\uninstall.exe"
      ClearErrors
      Rename "$INSTDIR\uninstall.exe" "$INSTDIR\uninstall.old.exe"
      ${IfNot} ${Errors}
        Delete /REBOOTOK "$INSTDIR\uninstall.old.exe"
      ${EndIf}
    ${EndIf}
  ${EndIf}

  File "/oname=${APP_EXE}" "@STAGED_EXE@"
  WriteUninstaller "$INSTDIR\uninstall.exe"

  ; —— 3.4：接管「语伴」旧版的快捷方式 ——
  ; 旧版（3.1 及以前）装的是 语伴.exe，快捷方式叫「语伴」/「语伴 · 管理员版」。
  ; 升级时要先把它们清干净，再按原来的习惯补上「百语匣」的快捷方式，不能只留一堆打不开的旧图标。
  ${If} ${FileExists} "$DESKTOP\语伴.lnk"
    Delete "$DESKTOP\语伴.lnk"
    CreateShortcut "$DESKTOP\@SHORTCUT@.lnk" "$INSTDIR\${APP_EXE}" "" "$INSTDIR\${APP_EXE}" 0
  ${EndIf}
  ${If} ${FileExists} "$DESKTOP\语伴 · 管理员版.lnk"
    Delete "$DESKTOP\语伴 · 管理员版.lnk"
    CreateShortcut "$DESKTOP\@SHORTCUT@.lnk" "$INSTDIR\${APP_EXE}" "" "$INSTDIR\${APP_EXE}" 0
  ${EndIf}
  Delete "$DESKTOP\语伴 - 快捷方式.lnk"
  ${If} ${FileExists} "$SMPROGRAMS\语伴"
    RMDir /r "$SMPROGRAMS\语伴"
  ${EndIf}
  ${If} ${FileExists} "$SMPROGRAMS\语伴 · 管理员版"
    RMDir /r "$SMPROGRAMS\语伴 · 管理员版"
  ${EndIf}
  ; 旧版程序文件（升级后已改名为 百语匣.exe / 百语匣-管理员破解版.exe）
  ${If} ${FileExists} "$INSTDIR\语伴.exe"
    Delete "$INSTDIR\语伴.exe"
  ${EndIf}
  ${If} ${FileExists} "$INSTDIR\语伴-管理员破解版.exe"
    Delete "$INSTDIR\语伴-管理员破解版.exe"
  ${EndIf}
  ${If} ${FileExists} "$INSTDIR\语伴-管理员版.exe"
    Delete "$INSTDIR\语伴-管理员版.exe"
  ${EndIf}

  ; 开始菜单快捷方式（始终创建；桌面快捷方式见下方可选组件）
  CreateDirectory "$SMPROGRAMS\${APP_NAME}"
  CreateShortcut "$SMPROGRAMS\${APP_NAME}\${APP_NAME}.lnk" "$INSTDIR\${APP_EXE}" "" "$INSTDIR\${APP_EXE}" 0
  CreateShortcut "$SMPROGRAMS\${APP_NAME}\卸载 ${APP_NAME}.lnk" "$INSTDIR\uninstall.exe"

  ; 自己的安装信息（升级时 InstallDirRegKey 会沿用这里的目录）
  WriteRegStr HKCU "${REG_KEY}" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "${REG_KEY}" "Version" "${APP_VER}"

  ; 控制面板「应用和功能」卸载项
  WriteRegStr HKCU "${UNINST_KEY}" "DisplayName" "${APP_NAME}"
  WriteRegStr HKCU "${UNINST_KEY}" "DisplayVersion" "${APP_VER}"
  WriteRegStr HKCU "${UNINST_KEY}" "Publisher" "${APP_NAME}"
  WriteRegStr HKCU "${UNINST_KEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UNINST_KEY}" "DisplayIcon" "$INSTDIR\${APP_EXE}"
  WriteRegStr HKCU "${UNINST_KEY}" "UninstallString" '"$INSTDIR\uninstall.exe"'
  WriteRegStr HKCU "${UNINST_KEY}" "QuietUninstallString" '"$INSTDIR\uninstall.exe" /S'
  WriteRegDWORD HKCU "${UNINST_KEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UNINST_KEY}" "NoRepair" 1
  ${GetSize} "$INSTDIR" "/S=0K" $0 $1 $2
  IntFmt $0 "0x%08X" $0
  WriteRegDWORD HKCU "${UNINST_KEY}" "EstimatedSize" "$0"
SectionEnd

Section "桌面快捷方式" SEC_DESKTOP
  SectionIn 1
  CreateShortcut "$DESKTOP\@SHORTCUT@.lnk" "$INSTDIR\${APP_EXE}" "" "$INSTDIR\${APP_EXE}" 0
SectionEnd

Section "Uninstall"
  SetShellVarContext current
  ; 只删程序自己的文件与快捷方式；${DATA_DIR} 里的学习数据一律保留
  Delete "$INSTDIR\${APP_EXE}"
  Delete "$INSTDIR\uninstall.exe"
  Delete "$INSTDIR\app.old"
  Delete "$DESKTOP\@SHORTCUT@.lnk"
  Delete "$DESKTOP\语伴.lnk"
  Delete "$DESKTOP\语伴 · 管理员版.lnk"
  RMDir /r "$SMPROGRAMS\语伴"
  RMDir /r "$SMPROGRAMS\语伴 · 管理员版"
  Delete "$INSTDIR\语伴.exe"
  Delete "$INSTDIR\语伴-管理员破解版.exe"
  Delete "$INSTDIR\语伴-管理员版.exe"
  RMDir /r "$SMPROGRAMS\${APP_NAME}"
  ; 目录不递归删，里面若还有别的文件不会误伤
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "${UNINST_KEY}"
  DeleteRegKey HKCU "${REG_KEY}"
SectionEnd
'''


def find_makensis(argv):
    for i, a in enumerate(argv):
        if a == "--nsis" and i + 1 < len(argv):
            return argv[i + 1]
    for p in (
        os.path.join(ROOT, ".tmp", "nsis", "nsis-3.10", "makensis.exe"),
        os.path.join(ROOT, ".tmp", "nsis", "nsis-3.10", "Bin", "makensis.exe"),
    ):
        if os.path.exists(p):
            return p
    return "makensis"


def build(app, makensis):
    if not os.path.exists(app["src"]):
        raise SystemExit("缺少 EXE：%s（先跑 build_app.py 并用 PyInstaller 打包）" % app["src"])
    work = os.path.join(STAGE, app["id"])
    os.makedirs(work, exist_ok=True)
    staged = os.path.join(work, "app.exe")
    shutil.copyfile(app["src"], staged)
    os.makedirs(OUT, exist_ok=True)
    nsi = os.path.join(work, "installer.nsi")
    text = NSI
    repl = {
        "@DISPLAY@": app["display"],
        "@EXE@": app["exe"],
        "@VERSION@": VERSION,
        "@REGKEY@": app["regkey"],
        "@UNINST@": app["uninst"],
        "@DATADIR@": app["datadir"],
        "@SUBDIR@": app["subdir"],
        "@OUTFILE@": app["out"],
        "@ICON@": os.path.join(ROOT, "icon.ico"),
        "@RUNDESC@": app["run_desc"],
        "@SHORTCUT@": app["shortcut"],
        "@STAGED_EXE@": staged,
    }
    for k, v in repl.items():
        text = text.replace(k, v)
    with open(nsi, "w", encoding="utf-8-sig") as f:
        f.write(text)
    r = subprocess.run([makensis, "/V2", nsi], capture_output=True, text=True)
    sys.stdout.write(r.stdout[-1500:])
    sys.stderr.write(r.stderr[-1500:])
    if r.returncode != 0 or not os.path.exists(app["out"]):
        raise SystemExit("NSIS 编译失败：%s (code %d)" % (app["id"], r.returncode))
    print("生成安装包 %s (%.2f MB)" % (app["out"], os.path.getsize(app["out"]) / 1048576))


if __name__ == "__main__":
    mk = find_makensis(sys.argv[1:])
    print("使用 NSIS:", mk)
    for a in APPS:
        build(a, mk)
