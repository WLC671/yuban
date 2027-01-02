# -*- coding: utf-8 -*-
"""生成软著（软件著作权）申请材料：
   - release/软件著作权/百语匣V2.2-源程序.pdf   （60 页：前 30 页 + 后 30 页，每页 52 行）
   - release/软件著作权/百语匣V2.2-软件说明书.pdf
   - release/软件著作权/软著申请信息.md
运行：python scripts/make_copyright_pack.py
"""
import os, html, subprocess, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'release', '软件著作权')
TMP = os.path.join(ROOT, '.tmp', 'copyright')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

APP_NAME = '百语匣多语言学习软件'
VER = 'V2.2'
VERSION = '2.2'
TOTAL_PAGES = 60
LINES_PER_PAGE = 52
WRAP_WIDTH = 104

FILES = [
    ("main.py", "Windows 桌面端启动器（Chrome/Edge --app 模式、单实例、用户数据目录）"),
    ("build_app.py", "构建脚本：注入课程/语言/工具/词典/音频数据，生成桌面版、管理员版、移动端 HTML"),
    ("app_template.html", "前端主程序：界面、课程、测验、工具、百语匣翻译、存档与设置（HTML/CSS/JS）"),
    ("translate_data.py", "从课程语料抽取离线翻译词典（6447 条）"),
    ("curriculum.py", "核心课程语料：81 门语言 / 89 门课程的词/词组/语法/句子卡片与单元结构"),
    ("world_langs.py", "世界语言课程数据扩展"),
    ("side_courses.py", "补充语言课程数据"),
    ("new_langs.py", "新增语言课程数据"),
    ("units_ext.py", "各语言单元扩展数据"),
    ("activity_ext.py", "活动语言与扩展课程内容"),
    ("grammar_ladder.py", "语法台阶数据"),
    ("tools_data.py", "工具箱辅助数据（假名、音标、拼音等）"),
    ("lang_names.py", "各语言的本地化名称"),
    ("brand_names.py", "各界面语言的品牌名（百语匣 / Yubox / ビャクゴヾウ 及各语言本地构词）"),
    ("hanyin_data.py", "汉音汉语（唐代中古音）课程数据：字表、Baxter 拟音、韩文汉字音与 10 个活动单元"),
    ("voicebank.py", "尾音声库：统一韩语声库与阿伊努语自设声库，按语言分派朗读文本"),
    ("hanyin_ko.py", "汉音汉语：中古音 Baxter 拟音 → 韩文谚文转写（按声母清浊送气与韵尾声调）"),
    ("scripts/verify_voicebank.py", "尾音声库自动质检脚本（文本、时长、响度、基频与声库间隔）"),
    ("i18n_data.py", "界面文案数据（基础语种）"),
    ("i18n_fr_ru.py", "法语/俄语界面文案"),
    ("i18n_th_eo.py", "泰语/世界语界面文案"),
    ("i18n_v2.py", "扩展界面文案（多语种）"),
    ("i18n_more.py", "更多小语种界面文案"),
    ("i18n_v21.py", "2.1/2.2 新增界面文案（含百语匣翻译）"),
    ("gen_audio.py", "发音音频生成（edge-tts + 重编码）"),
    ("make_installer.py", "NSIS 安装包构建脚本"),
    ("make_fonts.py", "内嵌字体生成"),
    ("make_pinyin.py", "拼音注音数据生成"),
    ("make_ico.py", "ICO 图标生成"),
    ("icon_tool.py", "应用图标处理工具"),
]

def disp_width(s):
    w = 0
    for ch in s:
        ea = unicodedata.east_asian_width(ch)
        w += 2 if ea in ('W', 'F') else 1
    return w

def wrap_line(line):
    """按显示宽度折行，返回折行后的若干段"""
    line = line.replace('\t', '    ').rstrip('\r')
    if not line:
        return ['']
    out, cur, w = [], '', 0
    for ch in line:
        cw = 2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1
        if w + cw > WRAP_WIDTH and cur:
            out.append(cur); cur, w = '', 0
        cur += ch; w += cw
    if cur:
        out.append(cur)
    return out or ['']

def collect_source_lines():
    all_lines, line_file = [], []
    for f, _ in FILES:
        p = os.path.join(ROOT, f)
        if not os.path.exists(p):
            print('  [warn] 源文件不存在:', f)
            continue
        ls = open(p, encoding='utf-8', errors='ignore').read().split('\n')
        if ls and ls[-1] == '':
            ls = ls[:-1]
        for l in ls:
            all_lines.append(l); line_file.append(f)
    return all_lines, line_file

def build_source_pdf():
    raw, _ = collect_source_lines()
    total_raw = len(raw)
    vis = []  # 每条：显示行文本
    for l in raw:
        vis.extend(wrap_line(l))
    total_vis = len(vis)
    half_pages = TOTAL_PAGES // 2
    need = half_pages * LINES_PER_PAGE
    if total_vis < need * 2:
        print('  [warn] 源码不足 60 页，改为全部提交')
        pages = [vis[i:i + LINES_PER_PAGE] for i in range(0, total_vis, LINES_PER_PAGE)]
    else:
        front = vis[:need]
        back = vis[-need:]
        p1 = [front[i:i + LINES_PER_PAGE] for i in range(0, need, LINES_PER_PAGE)]
        p2 = [back[i:i + LINES_PER_PAGE] for i in range(0, need, LINES_PER_PAGE)]
        pages = p1 + p2
    n = len(pages)
    page_html = []
    for i, pg in enumerate(pages, 1):
        body = '\n'.join(html.escape(x) if x else ' ' for x in pg)
        page_html.append(
            f'<div class="page">'
            f'<div class="hd"><span>{APP_NAME} {VER} 源程序</span><span>第 {i} 页 / 共 {n} 页</span></div>'
            f'<pre>{body}</pre></div>'
        )
    doc = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>'
           '@page{size:A4;margin:0}*{box-sizing:border-box}'
           'html,body{margin:0;padding:0;background:#fff;color:#000}'
           '.page{width:210mm;height:297mm;padding:12mm 12mm 10mm;page-break-after:always;overflow:hidden;background:#fff}'
           '.page:last-child{page-break-after:auto}'
           '.hd{display:flex;justify-content:space-between;font-family:"SimSun",serif;font-size:9pt;'
           'border-bottom:1px solid #333;padding-bottom:2.5mm;margin-bottom:3.5mm}'
           'pre{margin:0;font-family:"Consolas","Courier New","SimSun",monospace;font-size:8pt;line-height:1.3;'
           'white-space:pre;letter-spacing:0}'
           '</style></head><body>' + ''.join(page_html) + '</body></html>')
    hp = os.path.join(TMP, 'source.html')
    open(hp, 'w', encoding='utf-8').write(doc)
    out_pdf = os.path.join(OUT, f'{APP_NAME}{VER}-源程序.pdf')
    pdf_from_html(hp, out_pdf)
    print(f'  源程序: {total_raw} 逻辑行 / {total_vis} 显示行 -> {n} 页 -> {out_pdf}')
    return total_raw, n

def pdf_from_html(html_path, pdf_path):
    if os.path.exists(pdf_path):
        os.remove(pdf_path)
    cmd = [CHROME, '--headless=new', '--disable-gpu', '--no-first-run', '--no-pdf-header-footer',
           f'--print-to-pdf={pdf_path}', 'file:///' + html_path.replace('\\', '/')]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(pdf_path):
        print(r.stdout[-800:]); print(r.stderr[-800:])
        raise RuntimeError('PDF 生成失败: ' + pdf_path)
    return pdf_path

def build_manual_pdf():
    manual = r'''
<div class="cover">
  <div class="cv-t">软件说明书</div>
  <div class="cv-s">Software User Manual</div>
  <div class="cv-name">百语匣多语言学习软件</div>
  <div class="cv-ver">版本号：V2.2</div>
  <div class="cv-date">2026 年 12 月</div>
</div>

<h1>1　引言</h1>
<h2>1.1　编写目的</h2>
<p>本说明书用于说明「百语匣多语言学习软件」（以下简称「百语匣」或「本软件」）V2.2 版的功能组成、运行环境、安装与使用方法、技术特点及数据管理方式，供用户、审查人员与维护人员参考。</p>
<h2>1.2　软件概述</h2>
<p>百语匣是一款面向语言学习者的多语言学习软件，以「从零到会」为设计目标，采用卡片式课程、强制测验解锁、拼句练习、双语音频与内置词典翻译相结合的学习方式。软件内置 42 门语言的课程内容、42 种界面语言、5002 段预生成发音音频和 6447 条离线翻译词典，核心数据全部内嵌于程序内部，不依赖后端服务器，断网状态下可完成全部课程学习与离线查词。</p>
<h2>1.3　适用人群</h2>
<p>本软件适用于希望利用碎片时间自主学习外语的普通用户、学生及多语言爱好者，亦适用于对少数民族语言、小语种感兴趣的学习者。</p>

<h1>2　运行环境</h1>
<h2>2.1　硬件环境</h2>
<table>
<tr><th>项目</th><th>最低配置</th><th>推荐配置</th></tr>
<tr><td>处理器</td><td>1GHz 及以上</td><td>2GHz 及以上双核</td></tr>
<tr><td>内存</td><td>1GB</td><td>2GB 及以上</td></tr>
<tr><td>存储空间</td><td>安装包约 40MB，安装后约 200MB</td><td>500MB 以上可用空间</td></tr>
<tr><td>显示</td><td>1024×600 及以上</td><td>1920×1080 及以上</td></tr>
<tr><td>音频</td><td>扬声器或耳机（用于播放发音）</td><td>—</td></tr>
</table>
<h2>2.2　软件环境</h2>
<table>
<tr><th>平台</th><th>要求</th></tr>
<tr><td>Windows</td><td>Windows 10 / 11，安装 Chrome 或 Edge 浏览器（应用以独立窗口方式运行）</td></tr>
<tr><td>Android</td><td>Android 7.0 及以上（minSdk 23，targetSdk 35），包名 com.yuban.lingopal</td></tr>
<tr><td>iOS</td><td>iOS 14 及以上（源码工程位于 mobile/ios，需 iOS 端编译）</td></tr>
<tr><td>HarmonyOS NEXT</td><td>HarmonyOS 5.0 及以上（源码工程位于 harmony/，需 DevEco Studio 编译）</td></tr>
</table>
<h2>2.3　网络与存储</h2>
<p>软件主要功能完全离线可用。仅在「百语匣翻译」模块对未命中离线词典的词语进行在线翻译兜底时访问互联网（MyMemory 公共接口，HTTPS）；不登网络时自动跳过在线兜底。学习数据全部保存在设备本地。</p>

<h1>3　安装、启动与卸载</h1>
<h2>3.1　Windows 安装包安装</h2>
<p>双击运行「百语匣-2.2-安装包.exe」，按向导完成安装。安装向导提供「桌面快捷方式」可选组件（默认勾选）。安装目录为当前用户目录下的 %LOCALAPPDATA%\Programs\Yuban，无需管理员权限。安装完成后可生成开始菜单与桌面快捷方式。覆盖升级时，安装程序会自动检测并关闭正在运行的百语匣程序，替换程序文件，保留全部学习数据。</p>
<h2>3.2　Windows 免安装版</h2>
<p>直接运行「百语匣-从零到会.exe」即可启动，无需安装。程序自动调用 Chrome 或 Edge 的应用窗口模式打开内置学习页面。</p>
<h2>3.3　Android 安装</h2>
<p>将「百语匣-2.2.apk」传入手机后点击安装；系统提示「未知来源/外部来源应用」时选择允许并继续安装即可。覆盖安装要求 versionCode 递增且签名一致（本软件 versionCode 为 12）。</p>
<h2>3.4　首次启动与初始化</h2>
<ol>
<li>首次启动进入母语选择页面，选择界面语言（母语）——母语决定界面文案语言，可选 42 种；</li>
<li>选择要学习的「目标语言」；</li>
<li>选择起点等级（初学、略懂、老手、高手、大师）；</li>
<li>进入课程首页开始学习。界面右上角可随时返回或切换设置。</li>
</ol>
<h2>3.5　卸载</h2>
<p>Windows 可通过「设置 → 应用」或开始菜单的卸载项卸载；Android 在系统设置中卸载。卸载仅移除程序与快捷方式，不删除用户学习存档；如需彻底清除数据，请手动删除存档目录。</p>

<h1>4　主要功能与操作说明</h1>
<h2>4.1　课程结构与进度</h2>
<p>每门语言按阶段与单元组织课程，每个单元 8 张卡片，包含「单词 → 词组 → 语法 → 句子」四层学习弧线；英语另有 30 单元扩展，高级阶段设有深研阶段（语法、长句、词组混排）。学习者的进度按阶段独立保存。</p>
<h2>4.2　卡片学习</h2>
<p>学习界面以卡片形式逐张呈现教学内容：单词卡显示原文与释义，语法卡显示语法要点；点击卡片可翻转查看背面。具备发音的条目可点击喇叭按钮播放音频（5002 段预生成发音）；无发音卡片的语言提示注音/罗马音。支持自动发音与手动发音两种模式。</p>
<h2>4.3　拼句练习</h2>
<p>在句子学习阶段，用户根据提示以词块拼接出目标句子，系统即时判断对错，支持多次尝试与查看答案。</p>
<h2>4.4　强制测验与关卡解锁</h2>
<p>完成本单元卡片学习后进入强制测验，题型为 10 道双向选择题，正确率达到 80% 及以上方可解锁下一单元；未达标需复习错题后重测。</p>
<h2>4.5　复习、星级与打卡</h2>
<p>已学单元可进行复习，系统记录星级评价与连续打卡天数，可设置每日学习目标。</p>
<h2>4.6　百语匣翻译</h2>
<p>点击顶栏「百语匣翻译」进入翻译页面。页面顶部为两个自由语言选择框（源语言、目标语言）与「⇄」互换按钮，支持任意两门上架语言互译（如日语→德语），不限于母语与目标语之间。输入框支持单字、词语、词组与句子。翻译采用四级链路：</p>
<ol>
<li>离线词典整词精确匹配（6447 条词典，仅当目标语言为中文或英文时直接给出词典译文）；</li>
<li>反向词典匹配（输入的是目标语言词条时回译）；</li>
<li>在线翻译兜底（MyMemory 公共翻译接口）；</li>
<li>在线不可用时回退显示词典释义。</li>
</ol>
<p>本模块只输出译文，不做语法讲解。</p>
<h2>4.7　工具箱</h2>
<p>顶栏「工具」按钮进入工具箱，提供假名、音标、拼音等语言学习辅助工具，入口样式与设置按钮一致。</p>
<h2>4.8　设置</h2>
<p>设置页提供：母语切换（切换后学习进度保留）、界面字号、主题背景、发音语速、每日学习目标、存档导出与导入、翻译 API Key 配置等。设置项会自动保存。</p>

<h1>5　数据安全与隐私</h1>
<h2>5.1　数据存储</h2>
<p>学习进度、错题本、星级与设置等数据保存在本机：Windows 位于 %USERPROFILE%\.yuban\browser（管理员版为 .yuban-admin\browser）；Android/iOS/HarmonyOS 位于应用沙箱的本地存储（WebView localStorage）。软件不采集、不上传任何个人学习数据。</p>
<h2>5.2　存档导出与导入</h2>
<p>「设置 → 存档与数据」提供「导出存档码」，当前格式为 YB2- 开头的 Crockford Base32 编码字符串，可用于跨设备、跨平台迁移学习进度；同时兼容旧版 YUBAN1: 存档码的导入。</p>
<h2>5.3　权限说明</h2>
<p>Android 版本仅申请 INTERNET 权限（用于翻译在线兜底），不申请通讯录、短信、定位、相机、存储等敏感权限。</p>

<h1>6　技术特点</h1>
<ol>
<li><strong>纯离线、单文件内核：</strong>课程数据、界面文案、字体、音频、词典全部以 JSON/Base64 内嵌进单个 HTML 应用，各平台仅以一层薄壳承载；Windows 使用 Chrome/Edge 应用窗口，Android 使用 Capacitor WebView，iOS 使用 WKWebView，HarmonyOS 使用 ArkTS Web 组件。</li>
<li><strong>多语言内容体系：</strong>42 门语言课程、42 种界面语言（每种 273 条本地化文案）、5002 段预生成发音音频、6447 条离线词典，支持少数民族语言与传统文字内嵌字体（含竖排蒙古文）。</li>
<li><strong>教学闭环：</strong>词→词组→语法→句子四层弧线、拼句练习、强制测验（≥80%）解锁下一关、错题复习、星级与连续打卡。</li>
<li><strong>百语匣翻译：</strong>离线词典精确匹配 + 反向词典 + 在线翻译 + 释义兜底的四级翻译链路，支持 42 门语言任意两两互译。</li>
<li><strong>数据安全：</strong>程序与存档分离，覆盖安装/升级/卸载不丢学习数据；存档码导出支持跨端迁移。</li>
</ol>

<h1>7　常见问题</h1>
<ul>
<li><strong>升级后学习进度还在吗？</strong> 在。Windows 直接运行新版安装包覆盖升级即可；Android 同签名、递增 versionCode 覆盖安装即可；卸载才会移除程序，卸载前请先导出存档码。</li>
<li><strong>为什么安装时系统提示「未知来源」或「不良应用」？</strong> 因为本软件未在应用商店上架、使用自签名证书，系统将其视为未知来源；确认文件来源可信后选择「继续安装」即可。</li>
<li><strong>没有网络可以学习吗？</strong> 可以。全部课程、发音与离线词典均在本地，仅未收录词的在线翻译需要联网。</li>
<li><strong>发音没有声音？</strong> 请检查设备媒体音量；部分语言无对应合成音色时不显示喇叭按钮，改为注音显示。</li>
</ul>

<h1>8　版本历史</h1>
<p>v1–v3：单词卡、关卡式课程、7 门语言与预生成发音；v4–v6：母语即界面语言、换母语保留进度；v7：Android 版本；v8：五档起点与阶段独立进度；v9–v10：活动语言、管理员版与存档加固；v1.4–v2.0：四层学习弧线、42 种界面语言、工具箱与存档码；v2.1：42 门语言、深研阶段、5002 段音频、Windows 安装包与 iOS/鸿蒙源码；v2.2：新增「百语匣翻译」，桌面快捷方式可选安装，修复事件绑定与词典匹配等问题。</p>
'''

    css = '''
@page{size:A4;margin:18mm 16mm}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#1a1a1a;font-family:"Microsoft YaHei","SimSun",sans-serif;font-size:10.5pt;line-height:1.75}
.cover{height:250mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;page-break-after:always}
.cv-t{font-size:30pt;font-weight:700;letter-spacing:4px}
.cv-s{font-size:12pt;color:#666;margin-top:6px;letter-spacing:2px}
.cv-name{font-size:22pt;font-weight:700;margin-top:40mm}
.cv-ver{font-size:13pt;margin-top:8mm}
.cv-date{font-size:11pt;color:#555;margin-top:26mm}
h1{font-size:16pt;margin:14mm 0 4mm;padding-bottom:2mm;border-bottom:1.5px solid #222;page-break-after:avoid}
h2{font-size:12pt;margin:7mm 0 2.5mm;page-break-after:avoid}
p{margin:2mm 0;text-align:justify}
ol,ul{margin:2mm 0;padding-left:7mm}
li{margin:1.2mm 0}
table{width:100%;border-collapse:collapse;margin:3mm 0;page-break-inside:avoid}
th,td{border:1px solid #999;padding:1.8mm 2.5mm;font-size:9.5pt;text-align:left}
th{background:#f0f0f0}
'''
    doc = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>' + APP_NAME + ' ' + VER + ' 软件说明书</title>'
           '<style>' + css + '</style></head><body>' + manual + '</body></html>')
    hp = os.path.join(TMP, 'manual.html')
    open(hp, 'w', encoding='utf-8').write(doc)
    out_pdf = os.path.join(OUT, f'{APP_NAME}{VER}-软件说明书.pdf')
    pdf_from_html(hp, out_pdf)
    print('  说明书 ->', out_pdf)

def write_form_doc(total_raw, pages):
    md = f'''# 百语匣 · 软件著作权（软著）申请信息

> 生成时间：2026-12-19　|　软件全称：{APP_NAME}　|　版本号：{VER}

## 一、软件基本信息（申请表填写）

| 字段 | 填写内容 |
|---|---|
| 软件全称 | {APP_NAME} |
| 软件简称 | 百语匣 |
| 版本号 | {VER} |
| 软件分类 | 应用软件 → 教育软件（或工具软件） |
| 开发方式 | 独立开发 |
| 开发完成日期 | 2026-12-19（按实际首次完成日填写） |
| 发表状态 | 未发表（如果上架应用商店后则按首次发表日期填） |
| 权利取得方式 | 原始取得 |
| 权利范围 | 全部权利 |
| 著作权人 | 【待填：你的姓名】 |
| 身份证号 / 证件号 | 【待填：身份证号】 |
| 联系人 / 电话 / 邮箱 / 地址 | 【待填】 |

## 二、技术信息（申请表填写）

| 字段 | 填写内容 |
|---|---|
| 开发硬件环境 | x86_64 PC，8GB 内存，512GB 硬盘 |
| 运行硬件环境 | PC / 智能手机：1GHz 以上 CPU，1GB 以上内存，200MB 以上可用存储 |
| 开发操作系统 | Windows 10 / 11 |
| 开发工具 | VS Code、Python 3.13、PyInstaller、Android Studio（Gradle 8.11）、NSIS、Capacitor |
| 运行平台 | Windows 10/11、Android 7.0+、iOS 14+、HarmonyOS NEXT |
| 编程语言 | Python、HTML、CSS、JavaScript、Java、ArkTS |
| 源程序量 | {total_raw} 行（25 个源程序文件） |
| 主要功能 | 多语言课程学习、卡片翻转与发音、拼句练习、强制测验解锁、复习与打卡、工具箱、百语匣翻译（42 门语言自由互译）、存档导出导入 |
| 技术特点 | 纯离线单文件 Web 应用；42 门语言课程 / 42 种界面语言 / 5002 段发音音频 / 6447 条离线词典；四级翻译链路；多端统一架构；升级不丢数据 |

## 三、软著申请需提交的材料

1. **源程序文档（PDF）**：`{APP_NAME}{VER}-源程序.pdf`
   - 共 {pages} 页（前 30 页 + 后 30 页），每页 {LINES_PER_PAGE} 行，页眉标注软件名称、版本号与页码
   - 按软件注册权登记要求：源程序总量超过 60 页的，提交前 30 页与后 30 页；每页不少于 50 行
2. **软件说明书（PDF）**：`{APP_NAME}{VER}-软件说明书.pdf`（页数不足 60 页，全部提交）
3. **申请表**：在中国版权保护中心线上填写（字段见上表）
4. **身份证明**：个人申请提供身份证扫描件
5. **费用与周期**：官方免费（普通审查约 40–60 个工作日）；如急用可选第三方电子版权认证（3–10 天）

## 四、源程序文件清单（共 {len(FILES)} 个文件，{total_raw} 行）

| 序号 | 文件 | 职责 |
|---|---|---|
'''
    for i, (f, desc) in enumerate(FILES, 1):
        n = -1
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            n = open(p, encoding='utf-8', errors='ignore').read().count('\n') + 1
        md += f'| {i} | `{f}` | {desc} |\n'
    md += '''
## 五、注意事项

1. 软著名称、APP 备案名称、应用商店名称三者必须保持一致（建议统一用「百语匣」或「百语匣多语言学习软件」）。
2. 申请表中的「开发完成日期」「发表状态」按实际填写；如计划近期上架，可先填「未发表」，上架后不冲突。
3. 源程序与说明书 PDF 均由项目源码自动生成（`scripts/make_copyright_pack.py`），源码改动后可重新生成。
4. 生成日期、页数、行数以实际文件为准。
'''
    p = os.path.join(OUT, '软著申请信息.md')
    open(p, 'w', encoding='utf-8').write(md)
    print('  申请表信息 ->', p)

if __name__ == '__main__':
    total_raw, n_pages = build_source_pdf()
    build_manual_pdf()
    write_form_doc(total_raw, n_pages)
    print('done')
