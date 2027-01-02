# -*- coding: utf-8 -*-
"""生成第三版（更新篇 · 62 镜 · 150.0 秒）宣传片舞台 .tmp/promo34/stage.html。

设计：每镜 = 一个 <section class="s" data-t0 data-t1>，默认左文右图；
所有动画由 seek(t) 纯函数按 data-in / data-out / data-anim 驱动（无定时器、无过渡）。
镜头时间见 docs/百语匣-3.4-宣传片大纲.md 第五节。
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, '.tmp', 'promo34', 'stage.html')

# ---------------------------------------------------------------- 工具函数

def esc(s):
    return s


def left(tag, title, sub, chips=None, sz=None, top=140, w=700, chips_gold=(), chips_cyan=(),
         chips_red=(), sub_extra='', title_html=None):
    if sz is None:
        u = sum(1.0 if ord(ch) > 0x2E80 else 0.58 for ch in title.replace('<br>', ''))
        ok = lambda px: u * px * 1.05 + 16 <= w
        sz = 'h1' if ok(82) else ('h2' if ok(64) else ('h3' if ok(52) else 'h4'))
    h = '<div class="left" style="top:%dpx;width:%dpx">' % (top, w)
    if tag:
        h += '<div class="tag" data-in="0.04" data-anim="fade">%s</div>' % tag
    t = title_html if title_html is not None else title
    h += '<h2 class="%s" data-in="0.10" data-anim="up">%s</h2>' % (sz, t)
    if sub:
        h += '<div class="sub" data-in="0.28" data-anim="fade">%s</div>' % sub
    if sub_extra:
        h += sub_extra
    if chips:
        h += '<div class="chips">'
        for i, c in enumerate(chips):
            if isinstance(c, tuple):
                txt, tone = c
            else:
                txt, tone = c, ''
            if i in chips_gold:
                tone = 'gold'
            if i in chips_cyan:
                tone = 'cyan'
            if i in chips_red:
                tone = 'red'
            h += '<span class="chip %s" data-in="%.2f" data-anim="pop">%s</span>' % (tone, 0.45 + i * 0.12, txt)
        h += '</div>'
    h += '</div>'
    return h


def chips(x, y, w, items, di=0.35, step=0.14, tone=None, anim='pop', cls=''):
    """右侧标签组：items 为 str 或 (txt, tone)。"""
    h = '<div class="chips %s" style="position:absolute;left:%dpx;top:%dpx;width:%dpx;margin-top:0">' % (cls, x, y, w)
    for i, c in enumerate(items):
        txt, tn = (c if isinstance(c, tuple) else (c, ''))
        if tone and not tn:
            tn = tone
        h += '<span class="chip %s" data-in="%.2f" data-anim="%s">%s</span>' % (tn, di + i * step, anim, txt)
    h += '</div>'
    return h


def win(img, x, y, H=840, crop=None, di=0.10, anim='up', base=None, marks=None, cls='', W=None, extra=''):
    """截图窗口。crop=(sx,sy,sw,sh,W) 表示裁取源图矩形后显示为 W 宽。marks 为源图坐标框。"""
    b = (' data-base="%s"' % base) if base else ''
    if crop:
        sx, sy, sw, sh, W = crop
        H = round(W * sh / sw)
        s = W / sw
        bg = "background-image:url('shots/%s.jpg');background-size:%.2fpx %.2fpx;background-position:%.2fpx %.2fpx" % (
            img, 1920 * s, 1080 * s, -sx * s, -sy * s)
        mh = ''
        if marks:
            for (mx, my, mw, mhh, mc, ml) in marks:
                mh += '<div class="mk %s" style="left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx"></div>' % (
                    mc, (mx - sx) * s, (my - sy) * s, mw * s, mhh * s)
        return ('<div class="win %s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx" data-in="%.2f" data-anim="%s"%s>'
                '<div class="crop" style="%s"></div>%s</div>' % (cls, x, y, W, H, di, anim, b, bg, mh))
    s = H / 1080.0
    W = round(1020 * s)
    mh = ''
    if marks:
        for (mx, my, mw, mhh, mc, ml) in marks:
            mh += '<div class="mk %s" style="left:%.1fpx;top:%.1fpx;width:%.1fpx;height:%.1fpx">%s</div>' % (
                mc, (mx - 450) * s, my * s, mw * s, mhh * s, ml)
    return ('<div class="win %s" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx" data-in="%.2f" data-anim="%s"%s>'
            '<div class="shot" style="background-image:url(\'shots/%s.jpg\');--s:%.4f"></div>%s</div>' % (
                cls, x, y, W, H, di, anim, b, img, s, mh))


def phone(img, x, y, s=0.9, di=0.35, anim='up'):
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx" data-in="%.2f" data-anim="%s">'
            '<div class="phone" style="transform:scale(%.3f)"><div class="scr">'
            '<div class="pimg" style="background-image:url(\'shots/%s.jpg\')"></div></div></div></div>' % (
                x, y, round(316 * s), round(665 * s), di, anim, s, img))


def phone_cycle(frames, x, y, s=0.9):
    """frames: [(t_in, t_out, img), ...] 同一位置轮换。"""
    h = ''
    for (a, b, img) in frames:
        h += ('<div class="cyc" data-in="%.2f" data-out="%.2f" data-dur="0.12">%s</div>' % (
            a, b, phone(img, x, y, s, di=0.0)))
    return h


def card(x, y, w, head, body=None, tone='', di=0.30, anim='up', big=False, mono=False, extra='', style=''):
    cl = 'card' + (' ' + tone if tone else '') + (' big' if big else '') + (' mono' if mono else '')
    h = '<div class="%s" style="left:%dpx;top:%dpx;width:%dpx;%s" data-in="%.2f" data-anim="%s">%s' % (
        cl, x, y, w, style, di, anim, head)
    if body:
        h += '<span>%s</span>' % body
    if extra:
        h += extra
    return h + '</div>'


def stat(x, y, w, num, unit, lab, frm=0, di=0.30, tone='', dur=0.9):
    h = ('<div class="card stat %s" style="left:%dpx;top:%dpx;width:%dpx" data-in="%.2f" data-anim="up">' % (
        tone, x, y, w, di))
    h += '<div class="num"><span data-cnt="%s" data-from="%s" data-dur="%.2f">%s</span><small>%s</small></div>' % (
        num, frm, dur, num, unit)
    h += '<div class="lab">%s</div></div>' % lab
    return h


def cyc(t_in, t_out, inner, dur=0.25):
    return '<div class="cyc" data-in="%.2f" data-out="%.2f" data-dur="%.2f">%s</div>' % (t_in, t_out, dur, inner)


def caption(x, y, w, txt, cls='cap', di=0.15):
    return '<div class="%s" style="left:%dpx;top:%dpx;width:%dpx" data-in="%.2f" data-anim="fade">%s</div>' % (cls, x, y, w, di, txt)


# ---------------------------------------------------------------- 各镜构建

BUILD = {}


def shot(sid):
    def deco(fn):
        BUILD[sid] = fn
        return fn
    return deco


# ============ S0 片头 0.0–9.6（4 镜 × 2.4s） ============

@shot('s0-1')
def _():
    h = '<div class="tag" style="position:absolute;left:100px;top:84px" data-in="0.05" data-anim="fade">往期 · 3 支宣传片</div>'
    h += '<h2 class="h1" style="position:absolute;left:100px;top:126px;width:1500px" data-in="0.10" data-anim="up">看过这三支片子吗？</h2>'
    h += '<div class="sub" style="position:absolute;left:104px;top:266px;width:1500px" data-in="0.26" data-anim="fade">语伴 2.2 · 3.0 · 3.1，三支都是它</div>'
    xs = [100, 680, 1260]
    for i, (img, lab) in enumerate([('cover_22', '语伴 2.2 · 45 秒'), ('cover_30', '语伴 3.0 · 90 秒'), ('cover_31', '语伴 3.1 · 150 秒 · 2K')]):
        h += ('<div class="cvwrap" style="left:%dpx;top:392px" data-in="%.2f" data-anim="up">'
              '<div class="cv" style="background-image:url(\'shots/%s.jpg\')"></div>'
              '<div class="cvlab">%s</div></div>' % (xs[i], 0.35 + i * 0.22, img, lab))
    return h


@shot('s0-2')
def _():
    h = '<div class="tag" style="position:absolute;left:100px;top:110px" data-in="0.05" data-anim="fade">来路 · v1.0 → v3.1</div>'
    h += '<h2 class="h1" style="position:absolute;left:100px;top:152px;width:1700px" data-in="0.10" data-anim="up">它们都叫「语伴 Yuban」</h2>'
    h += '<div class="sub" style="position:absolute;left:104px;top:292px;width:1600px" data-in="0.26" data-anim="fade">一个 HTML，装下 80 门语言和全部课程</div>'
    h += '<div class="tl" data-in="0.35" data-anim="fade"></div>'
    nodes = [('12-19', 'v2.2', '翻译上线 · 安装包与多端', 300), ('12-20', 'v3.0', '7 种方言 + 盲文 · 11,016 关', 960), ('12-21 · 12-26', 'v3.1', '追加 30 门 → 80 门 · 2K 宣传片', 1620)]
    for i, (date, ver, txt, x) in enumerate(nodes):
        h += ('<div class="tln" style="left:%dpx" data-in="%.2f" data-anim="pop"><i></i>'
              '<div class="tlv">%s</div><div class="tld">%s</div><div class="tlt">%s</div></div>' % (
                  x - 170, 0.62 + i * 0.20, ver, date, txt))
    return h


@shot('s0-3')
def _():
    h = '<div class="iconbox" style="left:150px;top:372px" data-in="0.08" data-anim="pop"><img src="../../icon256.png" alt=""></div>'
    h += '<div class="sub" style="position:absolute;left:392px;top:270px;width:1480px;margin-top:0" data-in="0.14" data-anim="fade">不是新软件——同一枚图标、同一张签名证书、同一份存档</div>'
    h += ('<div class="rename" data-in="0.10" data-anim="fade">'
          '<span class="old" data-in="0.14" data-anim="fade">语伴</span>'
          '<span class="strike" data-in="0.30" data-out="0.95" data-dur="0.25" data-anim="strike"></span>'
          '<span class="arrow" data-in="0.55" data-anim="left">→</span>'
          '<span class="new" data-in="0.70" data-anim="pop">百语匣</span></div>')
    h += '<div class="latin" data-in="0.95" data-anim="up">英文名 <b>Yubox</b>　·　日文名 <b>ビャクゴヾウ</b></div>'
    h += chips(392, 760, 1400, ['图标不变', '证书不变', '存档原地升级', '3.2 起改名'], di=1.18, step=0.16, tone='gold')
    return h


@shot('s0-4')
def _():
    h = left('更新清单 · 3.2 → 3.4', '语伴 3.1 之后，又更新了三次', '三次更新，逐条讲清加了什么、改了什么、边界在哪', top=128)
    rows = [
        ('3.2', '12-27', '更名百语匣 · 理科 6 科 · 编译器 · 主题曲'),
        ('3.3', '12-28', '编程 2 门 · C++ 解释器 · 专有名词 · 检查更新 · 伪音'),
        ('3.4', '01-01', '历史地图 22 期 · 启动提速 · 发音与翻译修订 · 双端一致'),
    ]
    y = 168
    for i, (v, d, t) in enumerate(rows):
        h += ('<div class="rowline" style="left:840px;top:%dpx" data-in="%.2f" data-anim="left">'
              '<span class="ver">%s</span><span class="dt">%s</span><span class="tx">%s</span></div>' % (
                  y + i * 156, 0.30 + i * 0.45, v, d, t))
    return h


# ============ S1 v3.2 9.6–38.4（12 镜 × 2.4s） ============

@shot('s1-1')
def _():
    h = left('v3.2 · 2026-12-27 · 更名', '更名，应用内外一起改',
             '标题、顶栏、欢迎页、设置·关于、安装器显示名、快捷方式、安卓桌面名',
             chips=['应用内', '安装器', '快捷方式', '安卓桌面'], chips_gold=(0,))
    h += win('map_ja', 900, 96, H=880, di=0.12,
             marks=[(470, 4, 330, 74, 'g', '顶栏品牌')])
    h += '<div class="cap" style="left:900px;top:1000px;width:840px" data-in="0.9" data-anim="fade">顶栏品牌统一「百语匣 / 百語匣」，不随目标语言变回旧名</div>'
    return h


@shot('s1-2')
def _():
    h = left('v3.2 · 更名落地', '文件也改姓「百语匣」',
             '同证书重签（f2c78d95…a612c7），覆盖安装不丢存档；3.1 及以前仍称「语伴」',
             chips=['同签名覆盖安装', '安装目录不变'])
    cards = [
        ('百语匣-3.2-安装包.exe', 'Windows 安装向导 · 普通版'),
        ('百语匣-管理员版-3.2-安装包.exe', 'Windows 管理员版安装包'),
        ('百语匣-3.2.apk', 'Android · versionCode 16 / versionName 3.2'),
        ('百语匣-从零到会.exe · 管理员破解版.exe', 'Windows 免安装绿色版'),
    ]
    for i, (a, b) in enumerate(cards):
        h += card(840, 150 + i * 178, 980, a, b, tone='mono' if i < 3 else '', di=0.30 + i * 0.28)
    return h


@shot('s1-3')
def _():
    h = left('v3.2 · 理科', '理科：1 科变 4 科', '全部按人教版编排：数学原有，新增物理 / 化学 / 生物',
             chips=['数学 12 学段 · 96 关 · 768 题（原有）'])
    items = [('物理', '3 学段 · 24 关 · 192 题', '八上 / 八下 / 九全'),
             ('化学', '2 学段 · 16 关 · 128 题', '九上 / 九下 · H₂O · CO₂ · Ca(OH)₂ · SO₄²⁻'),
             ('生物', '4 学段 · 32 关 · 256 题', '七上 ~ 八下')]
    pos = [(840, 150), (1360, 150), (840, 470)]
    hh = 290
    for i, (n, s1, s2) in enumerate(items):
        x, y = pos[i]
        h += card(x, y, 490, n, s1 + '<br>' + s2, tone='gold' if i == 0 else '', di=0.30 + i * 0.34, big=True)
    return h


@shot('s1-4')
def _():
    h = left('v3.2 · 理科', '同一套流程，不发音', '学段 → 地图 → 8 卡 → 8 题测验 → 结果；理科卡不朗读、不进语言列表',
             chips=['学段', '地图', '8 卡', '8 题测验', '结果'])
    for i, (a, b, img) in enumerate([(0.10, 0.95, 'study_phy_3'), (0.85, 1.75, 'study_chem_3'), (1.65, 3.0, 'study_bio_3')]):
        h += cyc(a, b, win(img, 980, 90, H=880, di=0.0, crop=(470, 96, 1000, 520, 880)))
    return h


@shot('s1-5')
def _():
    h = left('v3.2 · 活动理科', '新栏：活动理科', '给不擅长理科的人开智：小学科学 · 地理',
             chips=['小学科学 6 学段 · 48 关 · 384 题', '地理 2 主题 · 16 关 · 128 题'], chips_gold=(0, 1))
    h += win('stage_sci', 840, 120, crop=(470, 120, 1000, 620, 490), di=0.25)
    h += win('stage_geo', 1370, 120, crop=(470, 120, 1000, 620, 490), di=0.55)
    h += card(840, 520, 490, '小学科学', '物质 / 生命 / 地球与宇宙 / 机械与电', di=0.75)
    h += card(1370, 520, 490, '地理', '大地风景 / 天空与水', di=0.90)
    return h


@shot('s1-6')
def _():
    h = left('v3.2 · 活动理科', '只在这一栏，不混进语言', '标 science + activity：不进主语言列表、不进理科栏、不进母语候选',
             chips=['不进语言列表', '不进理科栏', '不进母语候选'], chips_cyan=(2,))
    h += win('target_actsci', 880, 80, H=900, di=0.15)
    return h


@shot('s1-7')
def _():
    h = left('v3.2 · 编译器', '编译器：9 节 Python 小课', '顶栏「百语匣翻译」右侧进入；可随改随跑',
             chips=['9 节小课', '打开即空白', '纯前端离线'])
    lessons = ['你好 Python', '变量', '数字与运算', '字符串', 'if · elif · else', 'for 与 while', '列表', '函数 def', '综合 · 99 乘法表']
    for i, t in enumerate(lessons):
        col = i // 5
        row = i % 5
        h += card(840 + col * 520, 140 + row * 142, 490, '%02d' % (i + 1), t, di=0.28 + i * 0.13, big=True)
    return h


@shot('s1-8')
def _():
    h = left('v3.2 · 编译器', '自带迷你 Python，纯前端离线', '纯前端 · 零依赖 · 离线运行；中文报错指到第几行',
             chips=['括号没合', '缺冒号', '缩进不对', '变量未定义', '除零', '下标越界'])
    h += win('compiler_py', 900, 80, H=720, di=0.12)
    h += ('<div class="errbox" style="left:900px;top:806px;width:900px" data-in="1.35" data-anim="up">'
          '出错了（第 1 行）：这里需要一个冒号「:」（看到的是「换行」）</div>')
    return h


@shot('s1-9')
def _():
    h = left('v3.2 · 边界', '边界也说清：它不是完整 Python',
             '不支持 import / 类 / 字典 / 异常 / 文件 / 网络；步数、调用深度、输出行数有上限，死循环会被拦下')
    items = ['import', '类 class', '字典 dict', '异常 try', '文件 open', '网络 socket']
    for i, t in enumerate(items):
        col = i % 2
        row = i // 2
        h += ('<div class="redcard" style="left:%dpx;top:%dpx" data-in="%.2f" data-anim="pop"><s>%s</s></div>' % (
            850 + col * 505, 190 + row * 190, 0.28 + i * 0.25, t))
    h += '<div class="cap" style="left:850px;top:780px;width:1000px" data-in="1.85" data-anim="fade">步数 / 调用深度 / 输出行数有上限——死循环会被拦下</div>'
    return h


@shot('s1-10')
def _():
    h = left('v3.2 · 编辑器', '写起来顺手，手机也能写', 'Tab = 4 格、回车续缩进、Ctrl+Enter 运行、运行只刷输出区；代码存本机',
             chips=['手机编辑区 200 / 230 px', '按钮 44 px', '390 px 无横向溢出'])
    h += card(840, 150, 400, 'Tab', '缩进 4 格', di=0.28, big=True, mono=True)
    h += card(1260, 150, 400, '⏎', '回车自动续缩进（冒号多缩 4 格）', di=0.42, big=True, mono=True)
    h += card(840, 360, 820, 'Ctrl / Cmd + Enter', '运行；只刷输出区，不重绘整页', di=0.56, big=True, mono=True)
    h += phone('m_cmp', 1626, 110, 0.86, di=0.62)
    h += '<div class="cap" style="left:840px;top:560px;width:800px" data-in="0.85" data-anim="fade">同一份代码，桌面与手机都能写</div>'
    return h


@shot('s1-11')
def _():
    h = left('v3.2 · 主题曲', '主题曲进了应用', '《Companion of Languages》4 分 09 秒 · 播放 / 暂停；进学习卡自动压低 0.55 → 0.16，回地图升回 0.55',
             chips=['桌面内嵌', '手机 audio/theme.m4a', '40 ms 步进'])
    h += win('settings_about', 1000, 80, H=470, di=0.15, crop=(470, 0, 1000, 520, 860))
    svg = ('<svg width="960" height="300" viewBox="0 0 960 300" style="position:absolute;left:900px;top:590px" data-in="0.45" data-anim="fade">'
           '<line x1="40" y1="90" x2="920" y2="90" stroke="rgba(170,150,255,.25)" stroke-width="2"/>'
           '<line x1="40" y1="220" x2="920" y2="220" stroke="rgba(170,150,255,.25)" stroke-width="2"/>'
           '<text x="40" y="72" fill="#b9a8ff" font-size="22" font-family="Segoe UI,sans-serif">0.55  地图 / 选择页</text>'
           '<text x="40" y="262" fill="#9be9ff" font-size="22" font-family="Segoe UI,sans-serif">0.16  学习卡 / 测验</text>'
           '<path d="M40 90 L330 90 L380 220 L700 220 L750 90 L920 90" fill="none" stroke="url(#vg)" stroke-width="8" stroke-linejoin="round" '
           'stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" data-in="0.55" data-dur="1.3" data-anim="draw"/>'
           '<defs><linearGradient id="vg" x1="0" x2="1"><stop offset="0" stop-color="#6d4bff"/><stop offset=".5" stop-color="#a855f7"/><stop offset="1" stop-color="#2dd4bf"/></linearGradient></defs>'
           '</svg>')
    h += svg
    return h


@shot('s1-12')
def _():
    h = left('v3.2 · 结账', '3.2 结账：86 门课程', '80 门语言 + 6 门理科 · 16,288 关 · 130,304 卡位 · 74 种界面语言 × 361 条文案',
             chips=['安卓 versionCode 16 · versionName 3.2', '更名 + 理科 + 编译器 + 主题曲'])
    h += stat(850, 130, 480, 86, '门', '课程 · 80 语言 + 6 理科', frm=81, di=0.28)
    h += stat(1360, 130, 480, 16288, '关', '关卡', frm=16152, di=0.42)
    h += stat(850, 430, 480, 130304, '个', '学习卡位', frm=129216, di=0.56)
    h += stat(1360, 430, 480, 74, '种', '界面语言 × 361 条文案', di=0.70)
    return h


# ============ S2 v3.3 38.4–57.6 ============

@shot('s2-1')
def _():
    h = left('v3.3 · 2026-12-28 · 编程', '两门平级编程课',
             'Python 与 C++ 各自 2 学段（基础 / 进阶）× 8 关 × 8 卡 = 128 卡，合计 256 卡；互不从属、各自记进度',
             chips=['不是谁升级谁', '各记各的进度'])
    h += win('target_code', 860, 80, H=900, di=0.15, crop=(470, 60, 1000, 760, 760))
    h += card(1420, 640, 440, 'Python · 128 卡', '2 学段 × 8 关 × 8 卡', tone='cyan', di=0.9)
    h += card(1420, 840, 440, 'C++ · 128 卡', '2 学段 × 8 关 × 8 卡', tone='gold', di=1.05)
    return h


@shot('s2-2')
def _():
    h = left('v3.3 · 编程', '点卡片学，点「练习」直接写', 'coding: true 从理科栏分出，走与理科同一套流程',
             chips=['卡片主体 → 阶段 → 地图 → 学习', '「练习」→ 空白编译器'], chips_gold=(1,))
    h += win('map_py', 940, 90, H=760, di=0.15)
    h += '<div class="cap" style="left:940px;top:880px;width:840px" data-in="0.9" data-anim="fade">Python 课程地图 · 基础 2 学段 · 进阶 2 学段</div>'
    return h


@shot('s2-3')
def _():
    h = left('v3.3 · 编译器改版', '编译器改版：打开即空白',
             '语言右上角切；「帮助」里有示例与语法提示；自动填充示例已移除；代码按语言分存 yuban_cmp_py / yuban_cmp_cpp',
             chips=['yuban_cmp_py', 'yuban_cmp_cpp'])
    h += cyc(0.10, 1.05, win('cmp_blank', 930, 90, H=860, di=0.0) + caption(930, 975, 800, '打开即空白，只留 placeholder', di=0.2))
    h += cyc(0.95, 3.0, win('cmp_help', 930, 90, H=860, di=0.0) + caption(930, 975, 800, '点「帮助」：示例代码 + 语法提示', di=0.2), dur=0.14)
    return h


@shot('s2-4')
def _():
    h = left('v3.3 · C++ 解释器', '新增完整 C++ 子集解释器',
             '两遍式：词法 → AST → 执行器；中文报错提示行号，与 Python 解释器并行',
             chips=['int', 'double', 'string', 'bool', 'cout / endl', 'if / else-if / else', 'for / while', '数组', '函数', '++ / -- / +=', '#include', 'using namespace'], chips_cyan=(0, 1, 2, 3))
    steps = ['源码', '词法', 'AST', '执行器']
    for i, s in enumerate(steps):
        h += card(850 + i * 250, 180, 220, s, None, di=0.25 + i * 0.22, big=True)
        if i < 3:
            h += '<div class="parrow" style="left:%dpx;top:222px" data-in="%.2f" data-anim="fade">→</div>' % (850 + i * 250 + 224, 0.36 + i * 0.22)
    h += '<div class="cap" style="left:850px;top:330px;width:1000px" data-in="1.2" data-anim="fade">上面 12 条语法全部支持 · 报错指到行号</div>'
    return h


@shot('s2-5')
def _():
    h = left('v3.3 · 实跑', '写得出，跑得动，错在哪行也说得清',
             'C++ 实跑 1+2+…+10 = 55；Python 实跑 hello 0 / 1 / 2；报错带行号',
             chips=['C++ → 55', 'Python → hello 0 / 1 / 2', '报错带行号'], chips_gold=(0,))
    h += win('compiler_cpp', 850, 70, H=560, di=0.18, crop=(470, 60, 1000, 700, 640))
    h += win('compiler_py', 1400, 420, H=520, di=0.55, crop=(470, 60, 1000, 700, 480))
    h += '<div class="errbox" style="left:850px;top:672px;width:540px;font-size:19px" data-in="1.05" data-anim="up">C++ 输出：1+2+...+10 = 55</div>'
    h += '<div class="errbox" style="left:850px;top:740px;width:540px;font-size:19px;border-color:rgba(120,230,180,.6);color:#b6f5d8" data-in="1.28" data-anim="up">报错示例：出错了（第 1 行）：这里需要一个冒号「:」</div>'
    return h


@shot('s2-6')
def _():
    h = left('v3.3 · 专有名词', '专有名词：120 条权威译名',
             'proper_nouns.py 在在线 API 之前先查表（去变音符号匹配），离线就对，不再翻成「塞拉耶佛」',
             chips=['离线即正确', '120 条地名 / 人名 / 机构名'])
    rows = [('Sarajevo', '萨拉热窝'), ('Einstein', '爱因斯坦'), ('Eiffel Tower', '埃菲尔铁塔'), ('New York', '纽约')]
    for i, (a, b) in enumerate(rows):
        h += ('<div class="pair" style="left:850px;top:%dpx;width:560px" data-in="%.2f" data-anim="left">'
              '<span class="q">%s</span><span class="a">→</span><span class="r">%s</span></div>' % (
                  150 + i * 122, 0.28 + i * 0.30, a, b))
    h += win('translate_sarajevo', 1440, 150, H=640, di=0.65, crop=(470, 60, 1000, 760, 440))
    return h


@shot('s2-7')
def _():
    h = left('v3.3 · 语言名', '80 门语言，都有 6 种界面名字',
             'LOCAL_NAMES 从 42 门补到 80 门；中文显示「威尔士语」而不是 Welsh，日语模式显示日文名',
             chips=['zh', 'en', 'ja', 'ko', 'es', 'de'], chips_cyan=(0,))
    h += ('<div class="bigcount" style="left:850px;top:120px" data-in="0.18" data-anim="up">'
          '<span data-cnt="80" data-from="42" data-dur="0.8">42</span><small>门</small></div>')
    h += '<div class="cap" style="left:852px;top:330px;width:900px" data-in="0.42" data-anim="fade">LOCAL_NAMES 42 → 80 · 每门 6 种界面名（zh / en / ja / ko / es / de）</div>'
    h += card(850, 440, 990, '威尔士语', '中文模式', di=0.60, big=True)
    h += card(850, 580, 485, 'Welsh', 'English', di=0.74, big=True)
    h += card(1355, 580, 485, 'ウェールズ語', '日本語', di=0.86, big=True)
    return h


@shot('s2-8')
def _():
    h = left('v3.3 · 检查更新', '检查更新：打开就查',
             '启动约 1.2 秒后自动查一次，同一会话不重复；设置 → 关于可再手动查',
             top=110)
    h += card(850, 120, 480, 'Gitee · 默认（中国）', '启动后自动查 · 已是最新', tone='gold', di=0.20, big=True)
    h += card(1365, 120, 480, 'GitHub · 可选（海外）', '中国不建议，海外建议', di=0.32, big=True)
    h += card(850, 330, 995, '设置 → 关于 → 检查更新', '按语义化版本比较 · 发现新版给下载引导', di=0.46, big=True)
    h += card(850, 540, 995, 'sessionStorage · yuban_upd_checked', '同一次会话只查一次，不重复打扰', di=0.62, mono=True)
    return h


@shot('s2-9')
def _():
    h = left('v3.3 · 伪音', '伪音字母，按音素发声',
             'yue_phon.py：粤拼 → 谚文转写，不再读成字母名 b /biː/', top=100)
    pairs = [('b', '브'), ('p', '프'), ('m', '므'), ('ng', '응'), ('gw', '궈')]
    for i, (a, b) in enumerate(pairs):
        h += ('<div class="phon lg" style="left:%dpx;top:150px" data-in="%.2f" data-anim="pop"><b>%s</b><i>→</i><span>%s</span></div>' % (
            850 + i * 194, 0.18 + i * 0.10, a, b))
    banks = [('CJK 相关', '一律 ko-KR-SunHiNeural', 'cyan'),
             ('非 CJK', '用英语库', ''),
             ('西里尔相关', '用俄语库', '')]
    for i, (k, v, tone) in enumerate(banks):
        h += card(850, 430 + i * 132, 995, k, v, tone=tone, di=0.60 + i * 0.14, big=True)
    return h


# ============ S3 v3.4 历史地图 57.6–96.0（16 镜 × 2.4s） ============

@shot('s3-1')
def _():
    h = left('v3.4 · 2027-01-01 · 历史地图', '3.4 最大更新：历史地图',
             '工具页第 5 个标签——从 4 套工具变成 5 套',
             chips=['五十音', '拼音表', '国际音标', '字母表', '历史地图'], chips_gold=(4,))
    for i, t in enumerate(['五十音', '拼音表', '国际音标', '字母表']):
        h += '<div class="tabdim" style="left:%dpx;top:150px" data-in="%.2f" data-anim="fade">%s</div>' % (860 + i * 250, 0.30 + i * 0.08, t)
    h += '<div class="tabhot" style="left:850px;top:360px" data-in="0.75" data-anim="pop">历史地图</div>'
    h += '<div class="cap" style="left:850px;top:620px;width:1000px" data-in="1.05" data-anim="fade">工具从 4 套变 5 套 · 22 期疆域 · 纯离线 SVG</div>'
    return h


@shot('s3-2')
def _():
    h = left('v3.4 · 历史地图', '22 期，从夏到 2027', '夏 · 商 · 西周 · 春秋 · 战国 · 秦 · 西汉 · 东汉 · 三国 · 西晋 · 东晋十六国 · 南北朝 · 隋 · 唐 · 五代十国 · 北宋 · 南宋 · 元 · 明 · 清 · 民国 · 中华人民共和国',
             chips=['拖时间轴', '点色带', '▶ 自动播放 2.2 秒 / 期'])
    frames = [('hist_spring', '春秋'), ('hist_han', '西汉'), ('hist_tang', '唐'), ('hist_nsong', '北宋'), ('hist_ming', '明'), ('hist_qing', '清'), ('hist_prc', '中华人民共和国')]
    for i, (img, nm) in enumerate(frames):
        a = 0.10 + i * 0.30
        b = a + 0.32 if i < len(frames) - 1 else 3.0
        h += cyc(a, b, win(img, 1000, 80, H=800, di=0.0) + '<div class="mapname" style="left:1000px;top:892px">%s</div>' % nm, dur=0.10)
    return h


@shot('s3-3')
def _():
    h = left('v3.4 · 历史地图', '441 个地级单元，逐格着色', '含台港澳；每个单元一格，不是画一张大概的色块',
             chips=['441 个地级单元', '含台港澳'], chips_gold=(0,))
    h += win('hist_prc', 890, 80, H=860, di=0.15)
    # 21×21 = 441 格
    cols = ['#8b5cf6', '#38bdf8', '#f472b6', '#fbbf24', '#34d399', '#fb7185', '#a78bfa', '#22d3ee']
    cells = ''
    n = 21
    for r in range(n):
        for c in range(n):
            i = r * n + c
            col = cols[(r * 7 + c * 3 + (r * c) % 5) % len(cols)]
            di = 0.55 + (c / n) * 0.9 + (r / n) * 0.15
            cells += '<i style="background:%s;animation:none" data-in="%.2f" data-anim="pop"></i>' % (col, di)
    h += ('<div class="inset" style="left:1580px;top:120px;width:240px"><div class="inset-t">441 格</div>'
          '<div class="grid441" style="grid-template-columns:repeat(21,1fr)">%s</div></div>' % cells)
    return h


@shot('s3-4')
def _():
    h = left('v3.4 · 历史地图', '每个政权，一套自己的颜色', '不透明填色，不是「中国一律蓝」；主题色原则保留（当代以主题紫蓝为主色）',
             chips=['不透明填色', '每政权独立配色', '当代 · 主题紫蓝'])
    for i, (img, nm) in enumerate([('hist_tang', '唐 · 618 — 907'), ('hist_qing', '清 · 1644 — 1912'), ('hist_prc', '中华人民共和国 · 当代')]):
        a = 0.10 + i * 0.70
        b = a + 0.72 if i < 2 else 3.0
        h += cyc(a, b, win(img, 1000, 80, H=800, di=0.0) + '<div class="mapname" style="left:1000px;top:892px">%s</div>' % nm, dur=0.10)
    return h


@shot('s3-5')
def _():
    h = left('v3.4 · 历史地图', '国界，和政权同一个色系',
             '先粗描边、再填色，后画的政权盖住前者外溢的边 → 每段国界都是后画那一方的颜色；无半透明露白、无内部接缝',
             chips=['先粗描边', '再填色', '后画盖前者'])
    h += win('hist_ming', 1400, 80, H=560, di=0.20, crop=(560, 620, 520, 360, 460),
             marks=[(620, 660, 380, 260, 'g', '')])
    h += card(850, 130, 500, '① 先粗描边', '同色系 · 不透明', di=0.30, big=True)
    h += card(850, 300, 500, '② 再填色', '后画盖住前者外溢的边', di=0.70, big=True)
    h += card(850, 470, 500, '③ 每段国界一种颜色', '无露白、无接缝', tone='gold', di=1.10, big=True)
    return h


@shot('s3-6')
def _():
    h = left('v3.4 · 历史地图', '周边政权和部族，一起画上台', 'pol 四种角色：主政权 / 并立政权 / 藩属·羁縻 / 周边·部族；各按角色配色，并列进侧栏')
    roles = [('主政权', '#7c3aed', '当代以主题紫蓝为主色'), ('并立政权', '#d97706', '同一时期并存的政权各自成色'),
             ('藩属 · 羁縻', '#0ea5e9', '藩属、羁縻、都护府'), ('周边 · 部族', '#64748b', '匈奴、吐蕃、契丹、女真…')]
    for i, (nm, col, txt) in enumerate(roles):
        x = 850 + (i % 2) * 510
        y = 150 + (i // 2) * 200
        h += ('<div class="rolecard" style="left:%dpx;top:%dpx" data-in="%.2f" data-anim="up">'
              '<i style="background:%s"></i><b>%s</b><span>%s</span></div>' % (x, y, 0.25 + i * 0.22, col, nm, txt))
    h += '<div class="cap" style="left:850px;top:590px;width:1000px" data-in="1.2" data-anim="fade">角色标签 + 一句说明，一并列入侧栏</div>'
    return h


@shot('s3-7')
def _():
    h = left('v3.4 · 历史地图', '每个时代，周边都是谁',
             '匈奴 · 鲜卑 · 吐蕃 · 回鹘 · 契丹 · 女真 · 高句丽 · 日本 · 朝鲜 · 越南 · 印度与东南亚诸国；外国陆地按国界分国上色')
    frames = [('hist_han', '西汉 · 匈奴'), ('hist_tang', '唐 · 吐蕃 / 回鹘 / 日本'), ('hist_nsong', '北宋 · 契丹 / 西夏'), ('hist_ming', '明 · 女真 / 朝鲜 / 日本')]
    for i, (img, nm) in enumerate(frames):
        a = 0.10 + i * 0.58
        b = a + 0.60 if i < 3 else 3.0
        h += cyc(a, b, win(img, 1000, 80, H=800, di=0.0) + '<div class="mapname" style="left:1000px;top:892px">%s</div>' % nm, dur=0.10)
    return h


@shot('s3-8')
def _():
    h = left('v3.4 · 沧海桑田 ①', '沧海桑田 ①：黄河五道', '禹贡故道 / 王景故道 / 北宋北流 / 夺淮故道 / 现行河道——随每期代表年份开关')
    cols = ['#fbbf24', '#38bdf8', '#f472b6', '#34d399', '#f87171']
    labels = ['禹贡故道', '王景故道', '北宋北流', '夺淮故道', '现行河道']
    paths = ['M120 720 C 260 560, 380 520, 520 470 S 760 300, 940 200 S 1040 120, 1080 60',
             'M150 690 C 300 520, 430 470, 560 420 S 790 270, 960 190 S 1050 120, 1090 60',
             'M180 700 C 330 540, 450 500, 590 450 S 800 300, 960 220 S 1030 150, 1060 80',
             'M140 750 C 300 640, 470 620, 640 560 S 900 420, 1040 300 S 1080 200, 1080 120',
             'M160 740 C 320 620, 520 570, 700 460 S 960 290, 1030 170 S 1050 110, 1050 60']
    svg = ['<svg width="1000" height="820" viewBox="0 0 1180 820" style="position:absolute;left:850px;top:90px">']
    svg.append('<rect x="0" y="0" width="1180" height="820" rx="26" fill="rgba(10,7,30,.55)" stroke="rgba(160,140,255,.28)"/>')
    for i, (p, c, l) in enumerate(zip(paths, cols, labels)):
        svg.append('<path d="%s" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" data-in="%.2f" data-dur="0.42" data-anim="draw"/>' % (p, c, 0.30 + i * 0.38))
        y = 80 + i * 140
        svg.append('<rect x="20" y="%d" width="230" height="46" rx="23" fill="rgba(255,255,255,.08)" stroke="%s" data-in="%.2f" data-anim="fade"/>' % (y, c, 0.36 + i * 0.38))
        svg.append('<text x="40" y="%d" fill="%s" font-size="26" font-weight="700">%d · %s</text>' % (y + 32, c, i + 1, l))
    svg.append('</svg>')
    h += ''.join(svg)
    return h


@shot('s3-9')
def _():
    h = left('v3.4 · 沧海桑田 ②', '沧海桑田 ②：湖海会生会灭',
             '云梦泽 317 年消亡 · 巨野泽 1280 年 · 洪泽湖 1080 年成湖 · 微山湖 · 梁山泊 · 古黄河三角洲 1855 年后成陆 · 古长江口 / 古珠江口 · 台江 1823 年后淤平')
    items = [('云梦泽', '317 年消亡'), ('巨野泽', '1280 年'), ('洪泽湖', '1080 年成湖'), ('微山湖', '成湖'),
             ('梁山泊', '成湖又灭'), ('古黄河三角洲', '1855 年后成陆'), ('古长江口 / 古珠江口', '向海长出'), ('台江', '1823 年后淤平')]
    for i, (a, b) in enumerate(items):
        x = 850 + (i % 2) * 510
        y = 330 + (i // 2) * 140
        h += card(x, y, 490, a, b, di=0.35 + i * 0.18)
    return h


@shot('s3-10')
def _():
    h = left('v3.4 · 山影地貌', '今地貌，用山影叠上去', '公开高程数据生成浅色 / 深色两套底图 + 阴影层；山影层叠在政权色之上',
             chips=['浅色底图', '深色底图', '山影层'])
    h += win('hist_han', 850, 130, crop=(470, 70, 1000, 700, 490), di=0.20)
    h += win('hist_han_dark', 1370, 130, crop=(470, 70, 1000, 700, 490), di=0.45)
    h += '<div class="cap" style="left:850px;top:660px;width:1000px" data-in="0.9" data-anim="fade">浅色 / 深色各一套山影与水色变量 · 同一期西汉</div>'
    return h


@shot('s3-11')
def _():
    h = left('v3.4 · 标注', '标注不打架：五级依次让位', '政权大字 → 都邑红圈 → 部族 → 山川河湖 → 一般城邑；挤不下依次缩小 / 绕点挪位',
             chips=['窄屏 ≤ 860 px 改上下排布'])
    levels = ['① 政权大字', '② 都邑红圈', '③ 部族', '④ 山川河湖', '⑤ 一般城邑']
    sizes = [44, 40, 36, 32, 29]
    for i, t in enumerate(levels):
        h += ('<div class="lvline" style="left:%dpx;top:%dpx;font-size:%dpx" data-in="%.2f" data-anim="left">%s</div>' % (
            850 + i * 30, 150 + i * 124, sizes[i], 0.25 + i * 0.24, t))
    return h


@shot('s3-12')
def _():
    h = left('v3.4 · 主题', '深色、浅色、手机都认', '深浅主题各一套山影与水色变量；手机能拖时间轴、点色带、▶ 自动播放')
    h += win('hist_ming_dark', 850, 70, H=760, di=0.20)
    h += phone_cycle([(0.35, 1.35, 'm_hist_dark'), (1.25, 3.0, 'm_hist_ming')], 1600, 150, 0.9)
    return h


@shot('s3-13')
def _():
    h = left('v3.4 · 侧栏', '侧栏：都城、大事记、谁登场了', '每期列出都城、大事记与政权 / 部族清单；每个政权除主色外还带一句说明', w=760)
    h += win('hist_tang', 850, 60, H=900, di=0.15, marks=[(1128, 190, 330, 830, 'g', '')])
    h += '<div class="cap" style="left:850px;top:984px;width:1000px" data-in="1.0" data-anim="fade">侧栏：都城 · 大事记 · 政权 / 部族（角色标签 + 一句说明）</div>'
    return h


@shot('s3-14')
def _():
    h = left('v3.4 · 禁声 · 离线', '纯离线 SVG，不发出声音', '数据内嵌单文件，不联网；历史地图不朗读、不播音——安静地看版图')
    h += ('<div class="mutebox" style="left:920px;top:180px" data-in="0.25" data-anim="pop">'
          '<svg width="200" height="200" viewBox="0 0 200 200"><path d="M40 80 h34 l44 -36 v112 l-44 -36 h-34 z" fill="#d9ccff"/>'
          '<line x1="34" y1="34" x2="166" y2="166" stroke="#ff6b81" stroke-width="14" stroke-linecap="round" data-in="0.45" data-dur="0.25" data-anim="draw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
          '<b>禁声</b></div>')
    h += '<div class="offline" style="left:1280px;top:420px" data-in="0.95" data-anim="stamp">离线 · 单文件 · 不联网</div>'
    return h


@shot('s3-15')
def _():
    h = left('v3.4 · 数据管线', '五段数据管线，可复现', '22 期考订 → 441 地级单元 → 河湖古海岸 → 山影 → 世界国界')
    steps = [('history_data.py', '22 期考订 · 政权 / 部族 / 大事记'), ('gen_cities.py', '441 个地级单元'), ('gen_hydro.py', '河湖古海岸 · 五条黄河故道'),
             ('gen_relief.py', '山影底图 浅色 / 深色'), ('gen_world_map.py', '世界国界 · 周边分国上色')]
    for i, (a, b) in enumerate(steps):
        h += ('<div class="pipe" style="left:850px;top:%dpx" data-in="%.2f" data-anim="left"><b>%s</b><span>%s</span></div>' % (
            110 + i * 148, 0.25 + i * 0.30, a, b))
    return h


@shot('s3-16')
def _():
    h = left('v3.4 · 历史地图', '夏 → 2027，一镜到底', '22 期 · 441 格 · 5 条黄河故道 · 1 张离线 SVG',
             chips=['22 期', '441 个地级单元', '5 条黄河故道', '1 张离线 SVG'], chips_gold=(0,))
    seq = ['hist_spring', 'hist_warring', 'hist_han', 'hist_han_dark', 'hist_tang', 'hist_tang_dark', 'hist_nsong', 'hist_ming', 'hist_ming_dark', 'hist_qing', 'hist_prc_dark', 'hist_prc']
    for i, img in enumerate(seq):
        a = 0.10 + i * 0.17
        b = a + 0.19 if i < len(seq) - 1 else 3.0
        h += cyc(a, b, win(img, 1000, 80, H=800, di=0.0), dur=0.08)
    h += '<div class="mapname" style="left:1000px;top:892px" data-in="2.05" data-anim="fade">22 / 22 · 中华人民共和国</div>'
    return h


# ============ S4 v3.4 其余 96.0–115.2（8 镜 × 2.4s） ============

@shot('s4-1')
def _():
    h = left('v3.4 · 启动提速', '启动更快：音频表按需解析', '几十 MB 的发音表搬进 script type="application/json"；启动只解析 map / base 索引，第一次点发音才解析全文')
    h += card(850, 150, 1000, '旧版启动', '先把整张 5,482 段发音大表当 JS 字面量解析完' +
              '<div class="bar"><i class="oldbar" style="width:100%"></i></div>', di=0.25)
    h += card(850, 370, 1000, '新版启动', '只读 map / base 索引；首次点发音才 JSON.parse' +
              '<div class="bar"><i class="newbar" style="width:56%"></i></div>', tone='gold', di=0.55)
    h += '<div class="cap" style="left:850px;top:610px;width:1000px" data-in="1.1" data-anim="fade">首屏提前约 0.9 秒出来</div>'
    return h


@shot('s4-2')
def _():
    h = left('v3.4 · 启动提速', '首屏不再背着整张发音表', '页面先出来，发音按需加载；启动链路上没有多余的 JSON 解析',
             chips=['5,482 段发音', '首次点发音才解析', '桌面 / 手机一致'])
    h += ('<div class="codecard" style="left:850px;top:150px;width:1000px" data-in="0.25" data-anim="fade">'
          '<pre data-in="0.30" data-dur="1.2" data-anim="type" data-type="1" data-text="&lt;script type=&quot;application/json&quot; id=&quot;audioPayload&quot;&gt;&#10;{ &quot;map&quot;: {...}, &quot;data&quot;: { ... 5,482 段 ... } }&#10;&lt;/script&gt;"></pre></div>')
    h += '<div class="cap" style="left:850px;top:480px;width:1000px" data-in="1.7" data-anim="fade">启动：只解析 index（map / base）· 点发音：才 JSON.parse 一次</div>'
    return h


@shot('s4-3')
def _():
    h = left('v3.4 · 发音修订 ①', '发音修订：不该出声的，彻底静音', '理科 / 编程 / 文言文一律不朗读；没有发音按钮的卡片也不会被自动朗读；拼音表只留声母 + 合法韵母')
    for i, t in enumerate(['理科', '编程', '文言文']):
        h += ('<div class="mute" style="left:%dpx;top:150px" data-in="%.2f" data-anim="up"><b>%s</b><span>不朗读</span></div>' % (
            850 + i * 345, 0.25 + i * 0.20, t))
    h += card(850, 380, 500, '拼音表清洗', '只保留「声母 + 合法韵母」音节', di=0.85)
    h += ('<div class="bad-item" style="left:1390px;top:380px" data-in="1.15" data-anim="pop"><s>tunwa</s><span>怪音节 · 已清出表</span></div>')
    return h


@shot('s4-4')
def _():
    h = left('v3.4 · 发音修订 ②', '发音修订：按音素读，按目标语写', '字母卡用呼读音（b 读「玻」不读 /biː/）；单个数字词直出目标语写法（四 → 넷 / four），不再被机翻成阿拉伯数字')
    h += ('<div class="pair2" style="left:850px;top:220px" data-in="0.25" data-anim="up"><span class="bad">/biː/ ✕</span><span class="good">「玻」✓</span></div>')
    h += '<div class="cap" style="left:850px;top:156px;width:1000px" data-in="0.15" data-anim="fade">字母卡 b → 音素呼读</div>'
    h += ('<div class="pair2" style="left:850px;top:480px" data-in="0.85" data-anim="up"><span class="bad">4 ✕</span><span class="good">넷 / four ✓</span></div>')
    h += '<div class="cap" style="left:850px;top:416px;width:1000px" data-in="0.75" data-anim="fade">数字卡「四」→ 直出目标语写法</div>'
    return h


@shot('s4-5')
def _():
    h = left('v3.4 · 翻译修订', '翻译修订：三处不再添乱', '蒙古语统一传统蒙古文（Hudum），西里尔按字母转写；过滤 MyMemory 错误提示，不把报错当译文；顶栏品牌统一「百语匣 / 百語匣」')
    rows = [('西里尔蒙文混用', '统一传统蒙古文（Hudum）'), ('接口报错当译文', 'MyMemory 错误提示已过滤'), ('顶栏随目标语变回旧名', '统一「百语匣 / 百語匣」')]
    for i, (a, b) in enumerate(rows):
        h += ('<div class="fixrow" style="left:850px;top:%dpx" data-in="%.2f" data-anim="left"><span class="bad">%s</span><span class="a">→</span><span class="good">%s</span></div>' % (
            150 + i * 170, 0.25 + i * 0.38, a, b))
    return h


@shot('s4-6')
def _():
    h = left('v3.4 · 双端同步', '双端同步发布，升级不丢东西',
             'Windows 安装包 / 管理员版 / 免安装 · Android versionCode 18 / versionName 3.4；同签名覆盖不丢存档；安装器接管旧版「语伴」快捷方式',
             chips=['Windows 10 / 11', 'Android 7.0+'])
    files = [('百语匣-3.4-安装包.exe', '70.0 MB'), ('百语匣-管理员版-3.4-安装包.exe', '70.0 MB'),
             ('百语匣-从零到会.exe', '70.2 MB'), ('百语匣-3.4.apk', '67.2 MB · versionCode 18')]
    for i, (a, b) in enumerate(files):
        h += card(850 + (i % 2) * 510, 130 + (i // 2) * 160, 490, a, b, di=0.25 + i * 0.2)
    h += card(850, 470, 1000, '旧快捷方式自动接管', '语伴.lnk → 百语匣.lnk　·　语伴 · 管理员版.lnk → 百语匣-管理员版.lnk　·　开始菜单旧文件夹清掉重建，卸载一并清理', tone='gold', di=1.15)
    return h


@shot('s4-7')
def _():
    h = left('v3.4 · 双端一致', '双端不是「差不多」，是逐字节相同',
             '同一份 app_template.html 构建；去掉音频后骨架逐字节相同（20,854,325 字节，SHA-256 dea048f6…）；11 个数据块哈希全同；APK 内 index.html 与 mobile/www/index.html 一致')
    h += ('<div class="hashbox" style="left:850px;top:150px;width:1000px" data-in="0.25" data-anim="up">'
          '<div class="big">20,854,325 字节 · 逐字节相同</div><div class="mono">SHA-256  dea048f693d3d0c6…</div></div>')
    for i in range(11):
        h += '<div class="ok" style="left:%dpx;top:%dpx" data-in="%.2f" data-anim="pop">✓</div>' % (860 + i * 88, 420, 0.75 + i * 0.09)
    h += '<div class="cap" style="left:850px;top:540px;width:1000px" data-in="1.0" data-anim="fade">11 个数据块哈希全同 · APK 内 index.html = mobile/www/index.html</div>'
    return h


@shot('s4-8')
def _():
    h = left('v3.4 · 双端一致', '安卓只做两处等价替换', '发音与主题曲放独立 audio/ 文件，不嵌 HTML；图标切换走原生桥 YubanIcon；其余与 Windows 同一份代码',
             chips=['功能完全一致'])
    h += card(850, 150, 760, '① audio/ 独立音频', '5,597 段 mp3 + theme.m4a · 不嵌 HTML，省首屏解析', di=0.28)
    h += card(850, 340, 760, '② 原生桥 YubanIcon', 'Android 图标切换走 PackageManager 组件；Windows 走快捷方式 ICO', di=0.62)
    h += phone('m_map', 1602, 130, 0.86, di=0.80)
    return h


# ============ S5 版本长河 / 总账 / 获取 115.2–144.0（12 镜 × 2.4s） ============

@shot('s5-1')
def _():
    h = left('版本长河', '20 天，13 个版本', '从 9 门语言到 80 门，从 1,440 关到 16,320 关', top=52, w=900)
    h += stat(1250, 40, 290, 80, '门', '语言 9 → 80', frm=9, di=0.55, dur=2.6)
    h += stat(1550, 40, 310, 88, '门', '课程 9 → 88', frm=9, di=0.62, dur=2.6)
    h += stat(1250, 220, 290, 16320, '关', '关卡 1,440 → 16,320', frm=1440, di=0.70, dur=2.8)
    h += stat(1550, 220, 310, 5482, '段', '语音 1,950 → 5,482', frm=1950, di=0.78, dur=2.8)
    return h


@shot('s5-2')
def _():
    h = left('版本长河', '一条折线，从 1,440 关爬到 16,320 关', None, top=52, w=1060)
    return h


@shot('s5-3')
def _():
    h = left('版本长河', '这三点，就是这三次更新', None, top=52, w=900)
    tags = [('v3.2', '更名 · 理科 6 科 · 编译器 · 主题曲'),
            ('v3.3', '编程 2 门 · 专有名词 · 检查更新 · 伪音'),
            ('v3.4', '历史地图 · 启动提速 · 翻译修订 · 双端一致')]
    for i, (v, t) in enumerate(tags):
        h += ('<div class="rowline narrow" style="left:1100px;top:%dpx" data-in="%.2f" data-anim="left"><span class="ver">%s</span><span class="tx">%s</span></div>' % (
            60 + i * 120, 0.45 + i * 0.50, v, t))
    return h


@shot('s5-4')
def _():
    h = left('累计', '累计：80 门语言 · 88 门课程', '16,320 关 · 130,560 卡位 · 5,482 段语音 · 74 种界面语言 · 22 期历史地图 · 441 个地级单元')
    h += stat(850, 130, 480, 80, '门', '语言 9 → 80', frm=9, di=0.28)
    h += stat(1360, 130, 480, 88, '门', '课程 9 → 88', frm=9, di=0.42)
    h += stat(850, 430, 480, 16320, '关', '关卡 1,440 → 16,320', frm=1440, di=0.56)
    h += stat(1360, 430, 480, 130560, '个', '卡位 130,304 → 130,560', frm=130304, di=0.70)
    return h


@shot('s5-5')
def _():
    h = left('更新总账', '三次更新，一张总账', '三条线、一张表，把 3.2 / 3.3 / 3.4 全部收拢', top=100, w=660)
    cols = [('3.2 · 12-27', ['更名百语匣', '理科 4 科 + 活动理科', '编译器 9 课 + Python 子集', '主题曲进应用']),
            ('3.3 · 12-28', ['Python + C++ 编程课', 'C++ 子集解释器', '专有名词 120 条', '语言名 80 × 6', '检查更新', '伪音按音素']),
            ('3.4 · 01-01', ['历史地图 22 期', '启动提速 audioPayload', '发音与翻译 7 修', 'Windows + Android 同步', '双端逐字节一致'])]
    for c, (head, rows) in enumerate(cols):
        x = 800 + c * 360
        h += ('<div class="lcol" style="left:%dpx;top:110px" data-in="%.2f" data-anim="up"><div class="lh">%s</div>' % (x, 0.20 + c * 0.18, head))
        for r, t in enumerate(rows):
            h += '<div class="lr" data-in="%.2f" data-anim="fade">%s</div>' % (0.45 + c * 0.18 + r * 0.12, t)
        h += '</div>'
    return h


@shot('s5-6')
def _():
    h = left('3.1 → 3.4', '从 3.1 到 3.4，变的是这些', '全部免费更新，覆盖安装即可', chips=['免费更新'], chips_gold=(0,))
    rows = [('课程', '81', '88'), ('关卡', '16,152', '16,320'), ('卡位', '129,216', '130,560'), ('历史地图', '—', '22 期 / 441 格 / 5 条故道')]
    for i, (k, a, b) in enumerate(rows):
        h += ('<div class="cmprow" style="left:850px;top:%dpx" data-in="%.2f" data-anim="up"><span class="k">%s</span>'
              '<span class="a">%s</span><span class="ar">→</span><span class="b">%s</span></div>' % (
                  140 + i * 140, 0.25 + i * 0.22, k, a, b))
    return h


@shot('s5-7')
def _():
    h = '<div class="tag" style="position:absolute;left:100px;top:72px" data-in="0.05" data-anim="fade">四支宣传片</div>'
    h += '<h2 class="h2" style="position:absolute;left:100px;top:112px;width:1500px" data-in="0.10" data-anim="up">这是第 4 支宣传片</h2>'
    h += '<div class="sub" style="position:absolute;left:104px;top:212px;width:1500px" data-in="0.26" data-anim="fade">3.1 片讲它「是什么」，这一支讲它「更新了什么」</div>'
    items = [('cover_22', '语伴 2.2 · 45 秒', ''), ('cover_30', '语伴 3.0 · 90 秒', ''), ('cover_31', '语伴 3.1 · 150 秒 · 2K', ''), (None, '百语匣 3.4 · 150 秒', 'new')]
    xs = [96, 552, 1008, 1464]
    for i, (img, lab, tone) in enumerate(items):
        if img:
            inner = '<div class="cv" style="background-image:url(\'shots/%s.jpg\')"></div>' % img
        else:
            inner = '<div class="cv cvnew"><img src="../../icon256.png" alt=""><b>百语匣</b><span>Yubox</span><small>3.4 宣传片 · 2:30</small></div>'
        h += ('<div class="cvwrap sm %s" style="left:%dpx;top:380px" data-in="%.2f" data-anim="up">%s<div class="cvlab">%s</div></div>' % (
            'gold' if tone == 'new' else '', xs[i], 0.22 + i * 0.20, inner, lab))
    return h


@shot('s5-8')
def _():
    h = left('获取', '下载在哪，怎么选', '同一批文件 · 同一组 SHA-256 · 同一张签名证书，两个仓库同时发布',
             top=96, w=680)
    gh = ['Yubox-3.4-Setup.exe', 'Yubox-Admin-3.4-Setup.exe', 'Yubox-3.4-Portable.exe',
          'Yubox-Admin-3.4-Portable.exe', 'Yubox-3.4.apk']
    ge = ['附件配额已被 v1.2–v3.3 占满', 'v3.4 只放源码包 zip / tar.gz', '5 个安装包 → 见 GitHub Releases',
          '逐条写明附件与中文原名对应', 'README 中文说明同步指向 GitHub']
    def repo(x, title, sub, rows, di, mono):
        cl = ' mono' if mono else ''
        body = ''.join('<i>%s</i>' % r for r in rows)
        return ('<div class="repo" style="left:%dpx;top:96px" data-in="%.2f" data-anim="up"><b>%s</b>'
                '<span>%s</span><div class="repolist%s">%s</div></div>' % (x, di, title, sub, cl, body))
    h += repo(790, 'GitHub Releases', 'WLC671/yuban · 英文说明 · 5 个附件', gh, 0.22, True)
    h += repo(1345, 'Gitee Releases', 'wlc_flies/yuban · 中文说明', ge, 0.40, False)
    items = ['Windows 安装包 70.0 MB', '管理员版 70.0 MB', '免安装 70.2 MB', 'Android APK 67.2 MB', '浏览器在线试用']
    for i, t in enumerate(items):
        h += '<div class="dlchip" style="left:%dpx;top:%dpx" data-in="%.2f" data-anim="pop">%s</div>' % (
            790 + (i % 3) * 356, 452 + (i // 3) * 92, 0.62 + i * 0.10, t)
    h += '<div class="cap" style="left:790px;top:660px;width:1100px" data-in="1.05" data-anim="fade">两处同一批文件 · 同一组 SHA-256 · 同一签名证书（f2c78d95…a612c7）</div>'
    return h


@shot('s5-9')
def _():
    h = left('协议', '免费 · 开源 · 离线优先', 'MIT 许可证；学习数据存在本机（.yuban），安装、升级、卸载都不碰')
    for i, t in enumerate(['MIT 许可证', '离线优先', '存档在本机']):
        h += '<div class="stamp" style="left:%dpx;top:250px" data-in="%.2f" data-anim="stamp">%s</div>' % (838 + i * 334, 0.30 + i * 0.25, t)
    return h


@shot('s5-10')
def _():
    h = left('官网', '官网、仓库都在这', '官网可在线试用；GitHub 与 Gitee 双仓库同步发布', top=110, w=700)
    h += ('<div style="position:absolute;left:800px;top:132px;width:1060px;text-align:center" data-in="0.30" data-anim="pop">'
          '<span class="bigpill"><small>官网</small>yuboxlan.app.workbuddy.host</span></div>')
    h += ('<div class="shareline" style="left:800px;top:250px;width:1060px" data-in="0.48" data-anim="fade">'
          '<span class="k">临时官网 · 访问需带分享码</span><span class="v">?sharecode=F4XEPIXSV2</span></div>')
    h += ('<div class="repoline" style="left:800px;top:322px;width:1060px" data-in="0.65" data-anim="fade">'
          '<span class="chip">GitHub · WLC671/yuban</span><span class="chip">Gitee · wlc_flies/yuban</span>'
          '<span class="chip gold">在线试用 · 打开网页就能学</span></div>')
    h += win('site_home', 990, 420, di=0.80, crop=(0, 0, 1920, 1080, 700))
    return h


@shot('s5-11')
def _():
    h = left('名称沿革', '名字换了，来路没换', '3.1 及以前叫「语伴 Yuban」，3.2 起叫「百语匣」（英文 Yubox · 日文 ビャクゴヾウ）；3.4 是第 13 个版本、更名后的第 3 个版本')
    h += ('<div class="namecard" style="left:850px;top:150px" data-in="0.30" data-anim="left"><b>语伴 Yuban</b><span>v1.0 – v3.1 · 12-13 → 12-26</span></div>')
    h += ('<div class="namecard now" style="left:850px;top:330px" data-in="0.65" data-anim="left"><b>百语匣 <em>Yubox</em> <em>ビャクゴヾウ</em></b><span>v3.2 – v3.4 · 12-27 → 01-01 · 第 13 个版本</span></div>')
    h += '<div class="cap" style="left:850px;top:520px;width:1000px" data-in="1.15" data-anim="fade">图标「语」自始至终没变 · 盲文课里「yuban = 语伴」的例词卡保留原样</div>'
    return h


@shot('s5-12')
def _():
    h = left('升级', '升级只做一件事：覆盖安装 3.4', '存档、错题本、设置原样保留；旧版「语伴」快捷方式自动换成「百语匣」',
             chips=['存档', '错题本', '设置'])
    h += '<div class="installbtn" style="left:850px;top:230px" data-in="0.40" data-anim="pop">覆盖安装 3.4</div>'
    h += '<div class="cap" style="left:850px;top:380px;width:1000px" data-in="0.95" data-anim="fade">Windows 安装包 / Android APK 均可直接覆盖；不需要先卸载旧版</div>'
    return h


# ============ S6 落版 144.0–150.0 ============

@shot('s6-1')
def _():
    h = '<div class="endicon" data-in="0.15" data-anim="pop"><img src="../../icon256.png" alt=""></div>'
    h += '<div class="endcn" data-in="0.40" data-anim="up">百语匣</div>'
    h += '<div class="enden" data-in="0.70" data-anim="up">YUBOX　·　ビャクゴヾウ</div>'
    h += '<div class="endtag" data-in="0.95" data-anim="fade">原名 语伴 Yuban　·　从零到会　·　v3.4　·　免费开源</div>'
    h += '<div class="endpill" data-in="1.25" data-anim="pop"><span class="bigpill" style="font-size:42px;padding:18px 42px"><small style="font-size:23px">官网</small>yuboxlan.app.workbuddy.host</span></div>'
    h += '<div class="endshare" data-in="1.42" data-anim="fade"><span class="k">临时官网 · 访问需带分享码</span><span class="v">?sharecode=F4XEPIXSV2</span></div>'
    h += '<div class="endrepo" data-in="1.60" data-anim="fade">GitHub · WLC671/yuban　　·　　Gitee · wlc_flies/yuban　　·　　Windows / Android / 浏览器</div>'
    h += '<div class="endthx" data-in="1.95" data-anim="fade">往期：语伴 2.2 · 3.0 · 3.1——谢谢一路看过来的你</div>'
    h += '<div class="blackout" data-in="4.5" data-dur="1.4" data-anim="fade"></div>'
    return h


# ---------------------------------------------------------------- 时间轴

PLAN = [
    ('s0-1', 2.4), ('s0-2', 2.4), ('s0-3', 2.4), ('s0-4', 2.4),
    ('s1-1', 2.4), ('s1-2', 2.4), ('s1-3', 2.4), ('s1-4', 2.4), ('s1-5', 2.4), ('s1-6', 2.4),
    ('s1-7', 2.4), ('s1-8', 2.4), ('s1-9', 2.4), ('s1-10', 2.4), ('s1-11', 2.4), ('s1-12', 2.4),
    ('s2-1', 2.4), ('s2-2', 2.0), ('s2-3', 2.0), ('s2-4', 2.4), ('s2-5', 2.0), ('s2-6', 2.0),
    ('s2-7', 2.0), ('s2-8', 2.2), ('s2-9', 2.2),
    ('s3-1', 2.4), ('s3-2', 2.4), ('s3-3', 2.4), ('s3-4', 2.4), ('s3-5', 2.4), ('s3-6', 2.4),
    ('s3-7', 2.4), ('s3-8', 2.4), ('s3-9', 2.4), ('s3-10', 2.4), ('s3-11', 2.4), ('s3-12', 2.4),
    ('s3-13', 2.4), ('s3-14', 2.4), ('s3-15', 2.4), ('s3-16', 2.4),
    ('s4-1', 2.4), ('s4-2', 2.4), ('s4-3', 2.4), ('s4-4', 2.4), ('s4-5', 2.4), ('s4-6', 2.4),
    ('s4-7', 2.4), ('s4-8', 2.4),
    ('s5-1', 2.4), ('s5-2', 2.4), ('s5-3', 2.4), ('s5-4', 2.4), ('s5-5', 2.4), ('s5-6', 2.4),
    ('s5-7', 2.4), ('s5-8', 2.4), ('s5-9', 2.4), ('s5-10', 2.4), ('s5-11', 2.4), ('s5-12', 2.4),
    ('s6-1', 6.0),
]

CSS = r"""
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1920px; height: 1080px; overflow: hidden; background: #07051a; }
body { font-family: "Microsoft YaHei", "Segoe UI", "PingFang SC", sans-serif; color: #f4f1ff; -webkit-font-smoothing: antialiased; }
#bg { position: absolute; inset: 0; overflow: hidden;
      background: radial-gradient(1100px 760px at 12% 6%, #2b1a70 0%, rgba(43,26,112,0) 62%),
                  radial-gradient(1000px 860px at 88% 92%, #3b1d72 0%, rgba(59,29,114,0) 64%),
                  linear-gradient(158deg, #0a0720 0%, #120c33 52%, #0a0724 100%); }
#bg .blob { position: absolute; border-radius: 50%; filter: blur(90px); opacity: .55; }
#bg .b1 { width: 620px; height: 620px; background: #6d4bff; left: -160px; top: -120px; }
#bg .b2 { width: 680px; height: 680px; background: #ff5da2; right: -180px; bottom: -200px; opacity: .35; }
#bg .b3 { width: 520px; height: 520px; background: #36d6d0; left: 1050px; top: 640px; opacity: .18; }
#grid { position: absolute; inset: 0; opacity: .14;
        background-image: linear-gradient(rgba(255,255,255,.10) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.10) 1px, transparent 1px);
        background-size: 80px 80px;
        -webkit-mask-image: radial-gradient(1200px 800px at 50% 45%, #000 0%, transparent 78%);
        mask-image: radial-gradient(1200px 800px at 50% 45%, #000 0%, transparent 78%); }
#stage, #layers { position: absolute; inset: 0; }
.s { position: absolute; inset: 0; opacity: 0; visibility: hidden; }
.cyc { position: absolute; inset: 0; opacity: 0; }

.left { position: absolute; left: 100px; top: 140px; width: 700px; }
.tag { display: flex; width: max-content; align-items: center; gap: 10px; font-size: 22px; font-weight: 700; letter-spacing: 3px; color: #b9a8ff; margin-bottom: 14px; }
.tag::before { content: ""; width: 38px; height: 3px; border-radius: 2px; background: linear-gradient(90deg, #8b6cff, #5eead4); }
h2 { font-weight: 900; line-height: 1.14; letter-spacing: 1px; }
h2.h1 { font-size: 82px; } h2.h2 { font-size: 64px; } h2.h3 { font-size: 52px; } h2.h4 { font-size: 42px; }
h2, .txtgrad { background: linear-gradient(100deg, #ffffff 8%, #d9ccff 48%, #9fe9ff 96%); -webkit-background-clip: text; background-clip: text; color: transparent; filter: drop-shadow(0 8px 30px rgba(124,92,255,.35)); }
h2 { display: inline-block; }
.sub { font-size: 25px; line-height: 1.58; color: #cfc8f2; margin-top: 20px; font-weight: 400; }
.chips { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 20px; align-items: flex-start; }
.chip { display: inline-flex; align-items: center; padding: 8px 18px; border-radius: 999px; font-size: 21px; font-weight: 600; white-space: nowrap;
        background: rgba(124,92,255,.16); border: 1px solid rgba(170,150,255,.42); color: #e6e0ff; }
.chip.gold { background: rgba(255,190,90,.14); border-color: rgba(255,200,120,.55); color: #ffe2a8; }
.chip.cyan { background: rgba(70,220,210,.14); border-color: rgba(110,235,225,.5); color: #c6fff8; }
.chip.red { background: rgba(255,90,110,.14); border-color: rgba(255,130,140,.55); color: #ffc9cf; text-decoration: line-through; }

.win { position: absolute; overflow: hidden; border-radius: 18px; background: #fff; transform-origin: center center;
       box-shadow: 0 34px 90px rgba(3,0,20,.62), 0 0 0 1px rgba(255,255,255,.10), 0 0 60px rgba(124,92,255,.18); }
.win .shot { width: 1020px; height: 1080px; background-repeat: no-repeat; background-size: 1920px 1080px; background-position: -450px 0;
             transform-origin: 0 0; transform: scale(var(--s, 1)); }
.win .crop { position: absolute; inset: 0; background-repeat: no-repeat; }
.win .mk { position: absolute; border: 3px solid #ffd98a; border-radius: 12px; box-shadow: 0 0 26px rgba(255,217,138,.6); }
.phone { position: absolute; left: 0; top: 0; width: 316px; height: 665px; border-radius: 42px; background: #1c1638; padding: 8px; transform-origin: 0 0;
         box-shadow: 0 34px 90px rgba(3,0,20,.7), 0 0 0 1px rgba(255,255,255,.14), 0 0 60px rgba(124,92,255,.22); }
.phone .scr { width: 300px; height: 649px; border-radius: 35px; overflow: hidden; background: #fff; }
.phone .pimg { width: 300px; height: 649px; background-size: 300px 649px; background-repeat: no-repeat; background-position: 0 0; }

.card { position: absolute; padding: 18px 22px; border-radius: 18px; background: rgba(124,92,255,.14); border: 1px solid rgba(160,140,255,.38);
        box-shadow: 0 14px 38px rgba(0,0,0,.26); transform-origin: center center; }
.card b { display: block; font-size: 28px; font-weight: 800; color: #fff; line-height: 1.3; }
.card span { display: block; font-size: 20px; color: #c3b9ea; margin-top: 8px; line-height: 1.45; }
.card.big b { font-size: 34px; }
.card.mono b { font-family: Consolas, "Cascadia Mono", monospace; font-size: 28px; word-break: break-all; }
.card.gold { background: rgba(255,190,90,.11); border-color: rgba(255,200,120,.52); }
.card.gold b { color: #ffe2a8; }
.card.cyan { background: rgba(70,220,210,.10); border-color: rgba(110,235,225,.5); }
.card.cyan b { color: #c6fff8; }
.card.stat { padding: 22px 26px; }
.card .num { font-size: 76px; font-weight: 900; line-height: 1; color: #fff; font-family: "Segoe UI", "Microsoft YaHei", sans-serif; text-shadow: 0 0 30px rgba(124,92,255,.5); }
.card .num small { font-size: 30px; font-weight: 700; color: #b9a8ff; margin-left: 8px; }
.card .lab { font-size: 21px; color: #b3a9de; margin-top: 10px; letter-spacing: 1px; }
.card.stat .num span { display: inline; font-size: 72px; font-weight: 900; color: #fff; margin-top: 0; line-height: 1; letter-spacing: 0; }
.card.stat .num small { display: inline; font-size: 28px; font-weight: 700; color: #b9a8ff; margin-left: 8px; }

.lvline { position: absolute; padding: 14px 30px; border-radius: 18px; background: rgba(124,92,255,.14); border: 1px solid rgba(160,140,255,.40);
          font-weight: 800; color: #f1eeff; white-space: nowrap; }

.repoline { position: absolute; display: flex; align-items: center; justify-content: center; gap: 14px; flex-wrap: nowrap; }
.repoline .chip { font-family: "Segoe UI", "Microsoft YaHei", sans-serif; }
.repo i { white-space: nowrap; }

.cap { position: absolute; font-size: 23px; color: #bfb6e8; letter-spacing: 1px; }
.mapname { position: absolute; padding: 10px 26px; border-radius: 14px; background: rgba(10,7,30,.86); border: 1px solid rgba(170,150,255,.45); font-size: 26px; font-weight: 700; color: #fff; }
.errbox { position: absolute; padding: 16px 24px; border-radius: 16px; background: rgba(60,12,26,.92); border: 1px solid rgba(255,120,140,.55); color: #ffc9cf;
          font-family: Consolas, "Microsoft YaHei", monospace; font-size: 22px; box-shadow: 0 18px 50px rgba(0,0,0,.5); }
.redcard { position: absolute; padding: 22px 30px; border-radius: 18px; background: rgba(255,90,110,.12); border: 1px solid rgba(255,130,140,.5); font-size: 38px; font-weight: 800; color: #ffc9cf; min-width: 330px; text-align: center; font-family: Consolas, "Microsoft YaHei", monospace; }
.parrow { position: absolute; font-size: 40px; color: #9be9ff; font-weight: 800; }

.cvwrap { position: absolute; width: 560px; transform-origin: center center; }
.cv { width: 560px; height: 315px; border-radius: 18px; background-size: cover; background-position: center; box-shadow: 0 26px 70px rgba(0,0,0,.6), 0 0 0 1px rgba(255,255,255,.12); }
.cvwrap.gold .cv, .cvwrap.gold .cvnew { box-shadow: 0 26px 70px rgba(0,0,0,.6), 0 0 0 3px #ffd98a, 0 0 60px rgba(255,205,120,.45); }
.cvwrap.sm { width: 420px; }
.cvwrap.sm .cv { width: 420px; height: 236px; }
.cvwrap.sm .cvnew img { width: 58px; height: 58px; border-radius: 16px; }
.cvwrap.sm .cvnew b { font-size: 34px; }
.cvwrap.sm .cvnew span { font-size: 17px; letter-spacing: 6px; }
.cvwrap.sm .cvnew small { font-size: 15px; }
.cvwrap.sm .cvlab { font-size: 21px; margin-top: 10px; }
.cvlab { margin-top: 14px; text-align: center; font-size: 23px; color: #cfc8f2; font-weight: 600; }
.cvnew { background: linear-gradient(150deg, #241560, #3b1d72 55%, #122a52); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; }
.cvnew img { width: 78px; height: 78px; border-radius: 20px; }
.cvnew b { font-size: 40px; font-weight: 900; color: #fff; }
.cvnew span { font-size: 22px; letter-spacing: 8px; color: #b7a6ff; font-weight: 700; }
.cvnew small { font-size: 18px; color: #9b90d6; }

.tl { position: absolute; left: 180px; top: 620px; width: 1560px; height: 4px; border-radius: 2px; background: linear-gradient(90deg, rgba(124,92,255,.2), #7c5cff 20%, #2dd4bf 80%, rgba(45,212,191,.2)); box-shadow: 0 0 30px rgba(124,92,255,.6); }
.tln { position: absolute; top: 560px; width: 340px; text-align: center; }
.tln i { display: block; width: 22px; height: 22px; margin: 50px auto 0; border-radius: 50%; background: #fff; box-shadow: 0 0 0 7px #7c5cff, 0 0 26px rgba(124,92,255,.9); }
.tlv { position: absolute; top: 84px; width: 100%; font-size: 34px; font-weight: 900; color: #fff; font-family: "Segoe UI", sans-serif; }
.tld { position: absolute; top: 132px; width: 100%; font-size: 22px; color: #9be9ff; font-family: "Segoe UI", sans-serif; }
.tlt { position: absolute; top: 166px; width: 100%; font-size: 22px; color: #cfc8f2; }

.iconbox { position: absolute; width: 210px; height: 210px; }
.iconbox img { width: 210px; height: 210px; border-radius: 50px; display: block; box-shadow: 0 0 80px rgba(124,92,255,.8), 0 24px 70px rgba(0,0,0,.5); }
.rename { position: absolute; left: 392px; top: 330px; height: 190px; display: flex; align-items: center; gap: 34px; }
.rename .old { position: relative; font-size: 92px; font-weight: 900; color: #8f84c0; letter-spacing: 6px; }
.rename .strike { position: absolute; left: 2px; top: 102px; width: 196px; height: 8px; border-radius: 4px; background: #ff6b81; transform-origin: 0 50%; box-shadow: 0 0 18px rgba(255,107,129,.8); }
.rename .arrow { font-size: 70px; color: #9be9ff; font-weight: 800; }
.rename .new { font-size: 148px; font-weight: 900; letter-spacing: 10px; line-height: 1;
               background: linear-gradient(100deg, #ffffff 12%, #d6c8ff 52%, #93e6ff 98%); -webkit-background-clip: text; background-clip: text; color: transparent;
               filter: drop-shadow(0 12px 44px rgba(124,92,255,.5)); }
.latin { position: absolute; left: 400px; top: 560px; font-size: 34px; color: #cfc8f2; letter-spacing: 2px; }
.latin b { color: #9be9ff; font-family: "Segoe UI", sans-serif; letter-spacing: 3px; }

.rowline { position: absolute; height: 96px; display: flex; align-items: center; gap: 22px; padding: 0 30px; border-radius: 22px;
           background: rgba(124,92,255,.14); border: 1px solid rgba(160,140,255,.40); width: 1000px; }
.rowline .ver { font-size: 44px; font-weight: 900; color: #ffd98a; font-family: "Segoe UI", sans-serif; min-width: 96px; }
.rowline .dt { font-size: 24px; color: #9be9ff; font-family: "Segoe UI", sans-serif; min-width: 88px; }
.rowline .tx { font-size: 28px; color: #f1eeff; font-weight: 600; }
.rowline.narrow { width: 740px; }
.rowline.narrow .tx { font-size: 25px; }

.grid441 { display: grid; gap: 2px; margin-top: 10px; }
.grid441 i { display: block; width: 8px; height: 8px; border-radius: 2px; }
.inset { position: absolute; padding: 16px; border-radius: 18px; background: rgba(10,7,30,.88); border: 1px solid rgba(170,150,255,.45); box-shadow: 0 20px 60px rgba(0,0,0,.5); }
.inset-t { font-size: 20px; color: #9be9ff; font-weight: 700; letter-spacing: 2px; }

.rolecard { position: absolute; width: 480px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,.05); border: 1px solid rgba(160,140,255,.36); }
.rolecard i { display: inline-block; width: 18px; height: 18px; border-radius: 5px; margin-right: 12px; vertical-align: middle; }
.rolecard b { font-size: 32px; font-weight: 800; color: #fff; }
.rolecard span { display: block; font-size: 21px; color: #bfb6e8; margin-top: 8px; }

.red { color: #ff8f9c; }
.mutebox { position: absolute; width: 300px; text-align: center; padding: 26px 20px; border-radius: 26px; background: rgba(10,7,30,.75); border: 1px solid rgba(255,120,140,.45); }
.mutebox b { display: block; font-size: 52px; font-weight: 900; color: #ffc9cf; letter-spacing: 8px; margin-top: 6px; }
.offline { position: absolute; padding: 20px 38px; border-radius: 20px; border: 3px solid #ffd98a; color: #ffd98a; font-size: 42px; font-weight: 900; letter-spacing: 3px; transform: rotate(-6deg); background: rgba(30,20,4,.55); }

.pipe { position: absolute; width: 990px; height: 118px; padding: 16px 26px; border-radius: 18px; background: rgba(124,92,255,.14); border: 1px solid rgba(160,140,255,.4); }
.pipe b { display: block; font-size: 31px; font-weight: 800; color: #9be9ff; font-family: Consolas, monospace; }
.pipe span { display: block; font-size: 21px; color: #cfc8f2; margin-top: 6px; }

.ph { position: absolute; }
.phon { position: absolute; padding: 18px 22px; border-radius: 20px; background: rgba(124,92,255,.16); border: 1px solid rgba(160,140,255,.45); text-align: center; min-width: 170px; }
.phon b { font-size: 40px; font-weight: 900; color: #9be9ff; font-family: "Segoe UI", sans-serif; }
.phon i { font-size: 30px; color: #cfc8f2; margin: 0 10px; }
.phon span { font-size: 44px; font-weight: 900; color: #fff; }
.phon.lg { padding: 20px 16px; min-width: 158px; }
.phon.lg b { font-size: 44px; }
.phon.lg i { font-size: 30px; margin: 0 6px; }
.phon.lg span { font-size: 50px; }

.tabdim { position: absolute; padding: 16px 26px; border-radius: 16px; font-size: 30px; font-weight: 700; color: #8f86bd; background: rgba(124,92,255,.10); border: 1px solid rgba(160,140,255,.25); }
.tabhot { position: absolute; padding: 26px 50px; border-radius: 24px; font-size: 62px; font-weight: 900; color: #fff; background: linear-gradient(100deg, #6d4bff, #a855f7 55%, #2dd4bf); box-shadow: 0 22px 70px rgba(109,75,255,.6); }

.pair { position: absolute; height: 96px; display: flex; align-items: center; gap: 20px; padding: 0 26px; border-radius: 20px; background: rgba(255,255,255,.06); border: 1px solid rgba(160,140,255,.35); }
.pair .q { font-size: 30px; color: #cfc8f2; font-family: "Segoe UI", sans-serif; min-width: 250px; }
.pair .a { font-size: 34px; color: #9be9ff; }
.pair .r { font-size: 42px; font-weight: 900; color: #fff; letter-spacing: 2px; }
.bigcount { position: absolute; font-size: 190px; font-weight: 900; line-height: 1; color: #fff; font-family: "Segoe UI", "Microsoft YaHei", sans-serif; text-shadow: 0 0 60px rgba(124,92,255,.6); }
.bigcount small { font-size: 50px; color: #b9a8ff; margin-left: 12px; }

.pair2 { position: absolute; display: flex; align-items: center; gap: 40px; padding: 22px 40px; border-radius: 22px; background: rgba(255,255,255,.06); border: 1px solid rgba(160,140,255,.35); }
.pair2 .bad { font-size: 46px; font-weight: 800; color: #ff9aa5; text-decoration: line-through; text-decoration-color: #ff6b81; font-family: Consolas, monospace; }
.pair2 .good { font-size: 56px; font-weight: 900; color: #9ff5c8; }

.bar { margin-top: 14px; height: 16px; border-radius: 8px; background: rgba(255,255,255,.08); overflow: hidden; }
.bar i { display: block; height: 100%; border-radius: 8px; }
.oldbar { background: linear-gradient(90deg, #6b5b9e, #9b7fd4); }
.newbar { background: linear-gradient(90deg, #2dd4bf, #6d4bff); }
.codecard { position: absolute; padding: 26px 30px; border-radius: 20px; background: #0d0a24; border: 1px solid rgba(124,92,255,.5); box-shadow: 0 24px 70px rgba(0,0,0,.55); min-height: 300px; }
.codecard pre { font-family: Consolas, "Cascadia Mono", monospace; font-size: 27px; line-height: 1.65; color: #c6fff8; white-space: pre-wrap; word-break: break-all; }

.mute { position: absolute; width: 310px; padding: 24px 20px; border-radius: 20px; background: rgba(255,90,110,.10); border: 1px solid rgba(255,130,140,.5); text-align: center; }
.mute b { display: block; font-size: 40px; font-weight: 900; color: #ffc9cf; }
.mute span { display: block; font-size: 24px; color: #ff9aa5; margin-top: 8px; text-decoration: line-through; }
.bad-item { position: absolute; padding: 24px 30px; border-radius: 20px; background: rgba(255,90,110,.10); border: 1px solid rgba(255,130,140,.5); }
.bad-item s { display: block; font-size: 40px; font-weight: 800; color: #ff9aa5; font-family: Consolas, monospace; }
.bad-item span { display: block; font-size: 21px; color: #cfc8f2; margin-top: 6px; }

.fixrow { position: absolute; width: 1000px; height: 120px; display: flex; align-items: center; gap: 26px; padding: 0 30px; border-radius: 20px; background: rgba(255,255,255,.06); border: 1px solid rgba(160,140,255,.35); }
.fixrow .bad { font-size: 32px; color: #ff9aa5; text-decoration: line-through; text-decoration-color: #ff6b81; }
.fixrow .a { font-size: 34px; color: #9be9ff; }
.fixrow .good { font-size: 32px; font-weight: 800; color: #9ff5c8; }

.hashbox { position: absolute; padding: 26px 34px; border-radius: 22px; background: rgba(255,255,255,.06); border: 1px solid rgba(160,140,255,.4); }
.hashbox .big { font-size: 46px; font-weight: 900; color: #fff; }
.hashbox .mono { margin-top: 12px; font-size: 26px; color: #9be9ff; font-family: Consolas, monospace; }
.ok { position: absolute; width: 60px; height: 60px; border-radius: 50%; background: rgba(45,212,191,.2); border: 1px solid rgba(110,235,225,.7); color: #9ff5c8; font-size: 32px; font-weight: 900; text-align: center; line-height: 58px; }

.lcol { position: absolute; width: 340px; padding: 22px 20px; border-radius: 20px; background: rgba(255,255,255,.05); border: 1px solid rgba(160,140,255,.38); min-height: 560px; }
.lcol .lh { font-size: 34px; font-weight: 900; color: #ffd98a; font-family: "Segoe UI", sans-serif; padding-bottom: 12px; border-bottom: 1px dashed rgba(160,140,255,.4); margin-bottom: 12px; }
.lcol .lr { font-size: 25px; color: #eee9ff; padding: 11px 0; border-bottom: 1px solid rgba(160,140,255,.16); line-height: 1.35; }

.cmprow { position: absolute; width: 1000px; height: 100px; display: flex; align-items: center; gap: 24px; padding: 0 30px; border-radius: 20px; background: rgba(124,92,255,.13); border: 1px solid rgba(160,140,255,.36); }
.cmprow .k { font-size: 28px; color: #b9a8ff; min-width: 150px; font-weight: 700; }
.cmprow .a { font-size: 36px; color: #a79cd6; font-family: "Segoe UI", sans-serif; text-decoration: line-through; }
.cmprow .ar { font-size: 34px; color: #9be9ff; }
.cmprow .b { font-size: 42px; font-weight: 900; color: #ffd98a; font-family: "Segoe UI", "Microsoft YaHei", sans-serif; }

.repo { position: absolute; width: 520px; padding: 22px 24px; border-radius: 20px; background: rgba(255,255,255,.055); border: 1px solid rgba(160,140,255,.40); }
.repo b { display: block; font-size: 34px; font-weight: 900; color: #fff; font-family: "Segoe UI", sans-serif; }
.repo span { display: block; font-size: 21px; color: #9be9ff; margin: 6px 0 10px; font-family: "Segoe UI", sans-serif; }
.repo i { display: block; font-size: 20px; color: #cfc8f2; font-style: normal; line-height: 1.62; white-space: nowrap; }
.repo .repolist { margin-top: 4px; }
.repo .repolist.mono i { font-family: Consolas, "Cascadia Mono", "Segoe UI", monospace; font-size: 19px; }
.dlchip { position: absolute; padding: 14px 24px; border-radius: 16px; background: rgba(255,190,90,.12); border: 1px solid rgba(255,200,120,.5); color: #ffe2a8; font-size: 24px; font-weight: 700; white-space: nowrap; }

.stamp { position: absolute; padding: 30px 44px; border-radius: 24px; border: 4px solid #ffd98a; color: #ffd98a; font-size: 52px; font-weight: 900; letter-spacing: 4px; background: rgba(30,20,4,.5); transform: rotate(-5deg); }
.bigpill { display: inline-flex; align-items: center; gap: 16px; padding: 22px 46px; border-radius: 999px; font-size: 46px; font-weight: 800; color: #fff; font-family: "Segoe UI", "Microsoft YaHei", sans-serif;
           background: linear-gradient(100deg, #6d4bff, #a855f7 55%, #2dd4bf); box-shadow: 0 18px 60px rgba(109,75,255,.55); }
.bigpill small { font-size: 24px; font-weight: 700; opacity: .9; letter-spacing: 3px; }
.repeline { position: absolute; display: flex; justify-content: center; gap: 16px; flex-wrap: wrap; }

.namecard { position: absolute; width: 1000px; padding: 24px 34px; border-radius: 22px; background: rgba(255,255,255,.055); border: 1px solid rgba(160,140,255,.38); }
.namecard b { display: block; font-size: 46px; font-weight: 900; color: #d6ccff; }
.namecard b em { font-style: normal; color: #9be9ff; font-family: "Segoe UI", sans-serif; letter-spacing: 2px; margin-left: 10px; }
.namecard span { display: block; font-size: 23px; color: #b3a9de; margin-top: 6px; }
.namecard.now { background: rgba(255,190,90,.11); border-color: rgba(255,200,120,.55); }
.namecard.now b { color: #ffe2a8; }

.installbtn { position: absolute; padding: 34px 70px; border-radius: 28px; font-size: 70px; font-weight: 900; color: #fff; letter-spacing: 4px;
              background: linear-gradient(100deg, #6d4bff, #a855f7 55%, #2dd4bf); box-shadow: 0 26px 80px rgba(109,75,255,.6); }

.endicon { position: absolute; left: 900px; top: 120px; width: 120px; height: 120px; }
.endicon img { width: 120px; height: 120px; border-radius: 30px; display: block; box-shadow: 0 0 70px rgba(124,92,255,.75); }
.endcn { position: absolute; left: 0; top: 268px; width: 1920px; text-align: center; font-size: 132px; font-weight: 900; letter-spacing: 16px; line-height: 1;
         background: linear-gradient(100deg, #ffffff 15%, #d6c8ff 55%, #93e6ff 100%); -webkit-background-clip: text; background-clip: text; color: transparent;
         filter: drop-shadow(0 10px 40px rgba(124,92,255,.45)); }
.enden { position: absolute; left: 0; top: 430px; width: 1920px; text-align: center; font-size: 34px; letter-spacing: 12px; color: #b7a6ff; font-weight: 700; font-family: "Segoe UI", "Microsoft YaHei", sans-serif; }
.endtag { position: absolute; left: 0; top: 502px; width: 1920px; text-align: center; font-size: 31px; color: #e9e4ff; letter-spacing: 3px; }
.endpill { position: absolute; left: 0; top: 606px; width: 1920px; text-align: center; }
.endrepo { position: absolute; left: 0; top: 786px; width: 1920px; text-align: center; font-size: 27px; color: #cfc8f2; letter-spacing: 2px; font-family: "Segoe UI", "Microsoft YaHei", sans-serif; }
.shareline { position: absolute; display: flex; align-items: center; justify-content: center; gap: 14px; }
.endshare { position: absolute; left: 0; top: 716px; width: 1920px; display: flex; align-items: center; justify-content: center; gap: 14px; }
.shareline .k, .endshare .k { font-size: 22px; color: #cfc8f2; letter-spacing: 2px; }
.shareline .v, .endshare .v { font-family: Consolas, "Cascadia Mono", "Segoe UI", monospace; font-size: 27px; font-weight: 800; color: #ffe2a8;
          letter-spacing: 1px; padding: 5px 16px; border-radius: 12px; background: rgba(255,190,90,.12); border: 1px solid rgba(255,200,120,.5); }
.endthx { position: absolute; left: 0; top: 872px; width: 1920px; text-align: center; font-size: 25px; color: #9b90d6; letter-spacing: 2px; }
.blackout { position: absolute; inset: 0; background: #05030f; opacity: 0; pointer-events: none; }

/* 版本长河图层 */
#chartLayer { position: absolute; inset: 0; opacity: 0; visibility: hidden; }
#vcap { position: absolute; left: 100px; top: 348px; width: 1400px; font-size: 27px; color: #e7e1ff; height: 44px; }
#vcap b { color: #ffd98a; margin-right: 14px; font-family: "Segoe UI", sans-serif; }
"""

JS = r"""
(function(){
  'use strict';
  var q = function(id){ return document.getElementById(id); };
  var clamp = function(v, a, b){ return Math.max(a === undefined ? 0 : a, Math.min(b === undefined ? 1 : b, v)); };
  var eo = function(x){ x = clamp(x, 0, 1); return 1 - Math.pow(1 - x, 3); };
  var fmt = function(n){ return Math.round(n).toLocaleString('en-US'); };

  /* ---------- 收集所有镜头与动画元素 ---------- */
  var SHOTS = [].slice.call(document.querySelectorAll('section.s')).map(function(el){
    var items = [].slice.call(el.querySelectorAll('[data-in]')).map(function(e){
      return { el: e, din: +e.dataset.in, dout: e.dataset.out !== undefined ? +e.dataset.out : null,
               dur: e.dataset.dur ? +e.dataset.dur : 0.28, anim: e.dataset.anim || 'up',
               base: e.dataset.base || '', cnt: e.dataset.cnt, from: e.dataset.from, type: e.dataset.type,
               text: e.dataset.text, textShown: 0 };
    });
    var counters = [].slice.call(el.querySelectorAll('[data-cnt]')).map(function(c){
      var host = c.closest ? c.closest('[data-in]') : null;
      return { el: c, to: +c.dataset.cnt, from: +(c.dataset.from || 0), dur: +(c.dataset.dur || 0.9), din: host ? +host.dataset.in : 0 };
    });
    return { el: el, t0: +el.dataset.t0, t1: +el.dataset.t1, items: items, counters: counters, on: false };
  });

  function applyItem(it, lt){
    var k = clamp((lt - it.din) / it.dur);
    if(it.anim === 'draw' || it.anim === 'type') { /* 线性更自然 */ } else { k = eo(k); }
    if(it.dout !== null) k *= eo(clamp((it.dout - lt) / 0.12));
    if(it.anim === 'draw'){
      it.el.style.opacity = 1;
      if(it.el.tagName === 'path' || it.el.tagName === 'line') it.el.style.strokeDashoffset = String(1 - k);
      return;
    }
    if(it.anim === 'type'){
      var s = it.text || '';
      var n = Math.round(clamp((lt - it.din) / it.dur) * s.length);
      if(n !== it.textShown){ it.el.textContent = s.slice(0, n); it.textShown = n; }
      it.el.style.opacity = (lt >= it.din) ? 1 : 0;
      return;
    }
    it.el.style.opacity = k;
    var tr = '';
    if(it.anim === 'up') tr = 'translateY(' + ((1 - k) * 26).toFixed(1) + 'px) scale(' + (0.97 + 0.03 * k).toFixed(3) + ')';
    else if(it.anim === 'pop') tr = 'scale(' + (0.55 + 0.45 * k).toFixed(3) + ')';
    else if(it.anim === 'left') tr = 'translateX(' + ((k - 1) * 36).toFixed(1) + 'px)';
    else if(it.anim === 'right') tr = 'translateX(' + ((1 - k) * 36).toFixed(1) + 'px)';
    else if(it.anim === 'stamp') tr = 'scale(' + (1.5 - 0.5 * k).toFixed(3) + ')';
    else if(it.anim === 'strike') tr = 'scaleX(' + k.toFixed(3) + ')';
    if(it.base) tr += ' ' + it.base;
    it.el.style.transform = tr;
    if(it.cnt !== undefined){
      var to = +it.cnt, from = +(it.from || 0);
      it.el.textContent = fmt(from + (to - from) * k);
    }
  }

  /* ---------- 版本长河（S5-1..S5-3 共用图层） ---------- */
  var VERS = [
    ['v1.0','12-13', 9, '首发：9 门语言 · 1,440 关 · 1,950 段语音'],
    ['v1.1','12-13', 9, '五阶段分级 · 首个免安装 EXE'],
    ['v1.2','12-13',12, '泰语 · 世界语 · 阿伊努语 · 进度存档'],
    ['v1.3','12-13',12, '存档加固 · 错题本 · 导出 / 导入码'],
    ['v1.4','12-13',21, '藏蒙维壮 + 彝傣苗侗土家'],
    ['v2.0','12-17',21, '个性化 · 五套背景 · 五套工具页'],
    ['v2.1','12-19',42, '新增 20 门语言 · 8 档阶段 · 首个 Windows 安装包'],
    ['v2.2','12-19',42, '翻译上线：42 种语言任意互译'],
    ['v3.0','12-20',50, '7 种汉语方言 + 盲文 · 11,016 关'],
    ['v3.1','12-21',80, '追加 30 门语言 → 80 门 · 多服务翻译'],
    ['v3.2','12-27',80, '更名百语匣 · 理科 6 科 · 编译器 · 主题曲'],
    ['v3.3','12-28',80, 'Python + C++ 编程课 · C++ 解释器 · 专有名词 · 伪音'],
    ['v3.4','01-01',80, '历史地图 22 期 · 启动提速 · 发音与翻译修订 · 双端一致']
  ];
  var CH = { L: 76, R: 1660, T: 56, B: 372, x: 100, y: 548 };
  var cxs = VERS.map(function(v, i){ return CH.L + i * (CH.R - CH.L) / (VERS.length - 1); });
  var cys = VERS.map(function(v){ return CH.B - (v[2] - 9) / 71 * (CH.B - CH.T); });
  (function(){
    var s = '<svg width="1760" height="470" viewBox="0 0 1760 470">';
    [9, 21, 42, 50, 80].forEach(function(v){
      var y = CH.B - (v - 9) / 71 * (CH.B - CH.T);
      s += '<line x1="' + CH.L + '" y1="' + y + '" x2="' + (CH.R + 30) + '" y2="' + y + '" stroke="rgba(170,150,255,.16)" stroke-width="1"/>';
      s += '<text x="' + (CH.L - 18) + '" y="' + (y + 7) + '" fill="#8f86bd" font-size="20" text-anchor="end" font-family="Segoe UI,sans-serif">' + v + '</text>';
    });
    s += '<line x1="' + CH.L + '" y1="' + CH.B + '" x2="' + (CH.R + 30) + '" y2="' + CH.B + '" stroke="rgba(170,150,255,.35)" stroke-width="2"/>';
    s += '<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6d4bff"/><stop offset=".55" stop-color="#a855f7"/><stop offset="1" stop-color="#2dd4bf"/></linearGradient>' +
         '<filter id="gl"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>';
    s += '<polygon id="area" fill="rgba(124,92,255,.16)" points=""/>';
    s += '<polyline id="line" fill="none" stroke="url(#lg)" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" filter="url(#gl)" points=""/>';
    VERS.forEach(function(v, i){
      s += '<g id="pt' + i + '" opacity="0">' +
           '<circle cx="' + cxs[i] + '" cy="' + cys[i] + '" r="9" fill="#fff" stroke="#7c5cff" stroke-width="4"/>' +
           '<text x="' + cxs[i] + '" y="' + (CH.B + 40) + '" fill="#c9c0ee" font-size="20" text-anchor="middle" font-family="Segoe UI,sans-serif">' + v[0] + '</text>' +
           '<text x="' + cxs[i] + '" y="' + (CH.B + 64) + '" fill="#8f86bd" font-size="16" text-anchor="middle" font-family="Segoe UI,sans-serif">' + v[1] + '</text>' +
           '<text x="' + cxs[i] + '" y="' + (cys[i] - (i >= 10 ? 34 : 20)) + '" fill="#9be9ff" font-size="19" text-anchor="middle" font-weight="700" font-family="Segoe UI,sans-serif">' + v[2] + '</text>' +
           '<circle id="ring' + i + '" cx="' + cxs[i] + '" cy="' + cys[i] + '" r="16" fill="none" stroke="#ffd98a" stroke-width="3" opacity="0"/>' +
           '</g>';
    });
    s += '<text x="10" y="26" fill="#8f86bd" font-size="18" font-family="Segoe UI,sans-serif">语言数</text></svg>';
    q('chart').innerHTML = s;
  })();
  var S5A = __S5A__, S5B = __S5B__;      /* s5-1 起 / s5-3 止（由 PLAN 注入） */
  var V_T0 = S5A + 0.75, V_STEP = 0.22;  /* 第 i 个点点亮时刻 */
  var V_HL = S5A + 4.85;                 /* 三个「本次更新」点点高亮时刻 */
  function updateChart(t){
    var pts = [], n = 0, prog = clamp((t - (V_T0 - 0.3)) / (0.3 + V_STEP * (VERS.length - 1)));
    for(var i = 0; i < VERS.length; i++){
      var rt = V_T0 + i * V_STEP;
      if(t >= rt) n = i + 1;
    }
    /* 折线：只走到已点亮的最后一个点 + 到下一个点的插值 */
    var full = VERS.length - 1;
    var pos = t < V_T0 ? 0 : Math.min(full, (t - V_T0) / V_STEP);
    var seg = Math.floor(pos), fr = pos - seg, px, py;
    if(seg >= full){ px = cxs[full]; py = cys[full]; }
    else { px = cxs[seg] + (cxs[seg + 1] - cxs[seg]) * fr; py = cys[seg] + (cys[seg + 1] - cys[seg]) * fr; }
    for(var j = 0; j <= seg; j++) pts.push(cxs[j] + ',' + cys[j]);
    pts.push(px + ',' + py);
    q('line').setAttribute('points', pts.join(' '));
    q('area').setAttribute('points', CH.L + ',' + CH.B + ' ' + pts.join(' ') + ' ' + px + ',' + CH.B);
    for(var k = 0; k < VERS.length; k++){
      var g = q('pt' + k), rt2 = V_T0 + k * V_STEP;
      var kk = eo(clamp((t - rt2) / 0.18));
      g.setAttribute('opacity', kk.toFixed(3));
      var tr = 'translate(' + cxs[k] + ',' + cys[k] + ') scale(' + (0.5 + 0.5 * kk).toFixed(3) + ') translate(' + (-cxs[k]) + ',' + (-cys[k]) + ')';
      g.setAttribute('transform', tr);
      var ring = q('ring' + k);
      if(k >= 10){
        var kh = eo(clamp((t - (V_HL + (k - 10) * 0.25)) / 0.3));
        ring.setAttribute('opacity', (kh * 0.95).toFixed(2));
        ring.setAttribute('r', (16 + 14 * kh + 3 * Math.sin(t * 4 + k)).toFixed(1));
      } else ring.setAttribute('opacity', 0);
    }
    var cap = q('vcap');
    if(n === 0) cap.innerHTML = '';
    else {
      var v = VERS[n - 1];
      cap.innerHTML = '<b>' + v[0] + ' · ' + v[1] + '</b>' + v[3];
    }
  }
  var chartLayer = q('chartLayer'), chartOn = false;
  function chartVisible(t){
    var on = t >= S5A - 0.2 && t < S5B + 0.15;
    if(on){
      var o = Math.min(clamp((t - (S5A - 0.2)) / 0.15), clamp((S5B + 0.15 - t) / 0.15));
      chartLayer.style.visibility = 'visible'; chartLayer.style.opacity = o;
      updateChart(t);
    } else { chartLayer.style.visibility = 'hidden'; chartLayer.style.opacity = 0; }
  }

  /* ---------- 主时钟 ---------- */
  function seek(t){
    q('blob1').style.transform = 'translate(' + (Math.sin(t * 0.11) * 60) + 'px,' + (Math.cos(t * 0.09) * 40) + 'px)';
    q('blob2').style.transform = 'translate(' + (Math.cos(t * 0.08) * 70) + 'px,' + (Math.sin(t * 0.12) * 50) + 'px)';
    q('blob3').style.transform = 'translate(' + (Math.sin(t * 0.13 + 1) * 50) + 'px,' + (Math.cos(t * 0.1 + 2) * 40) + 'px)';
    for(var i = 0; i < SHOTS.length; i++){
      var s = SHOTS[i];
      var on = t >= s.t0 - 0.15 && t <= s.t1 + 0.05;
      if(!on){ if(s.on){ s.el.style.visibility = 'hidden'; s.el.style.opacity = 0; s.on = false; } continue; }
      if(!s.on){ s.el.style.visibility = 'visible'; s.on = true; }
      var o = Math.min(clamp((t - (s.t0 - 0.15)) / 0.2), clamp((s.t1 + 0.05 - t) / 0.2));
      s.el.style.opacity = o;
      var lt = t - s.t0;
      for(var j = 0; j < s.items.length; j++) applyItem(s.items[j], lt);
      for(var ci = 0; ci < s.counters.length; ci++){
        var ct = s.counters[ci];
        var ck = eo(clamp((lt - ct.din) / ct.dur));
        ct.el.textContent = fmt(ct.from + (ct.to - ct.from) * ck);
      }
    }
    chartVisible(t);
  }
  window.seek = seek;
  window.__SHOTS = SHOTS;
  seek(0);
})();
"""


def main():
    t = 0.0
    parts = []
    idx = 0
    for sid, dur in PLAN:
        t0 = round(t, 3)
        t1 = round(t + dur, 3)
        inner = BUILD[sid]()
        parts.append('<section class="s" id="%s" data-t0="%.3f" data-t1="%.3f">%s</section>' % (sid.replace('-', '_'), t0, t1, inner))
        t = t1
        idx += 1
    assert abs(t - 150.0) < 1e-6, t
    assert idx == 62, idx
    assert len(PLAN) == len(BUILD), set(BUILD) - set(k for k, _ in PLAN)
    s5a = round(sum(d for k, d in PLAN[:[k for k, _ in PLAN].index('s5-1')]), 3)
    s5b = round(sum(d for k, d in PLAN[:[k for k, _ in PLAN].index('s5-3') + 1]), 3)
    js = JS.replace('__S5A__', '%.3f' % s5a).replace('__S5B__', '%.3f' % s5b)
    chart_layer = ('<div id="chartLayer"><div id="vcap"></div><div id="chart" style="position:absolute;left:100px;top:540px"></div></div>')
    html = ('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<title>百语匣 3.4 · 2:30 宣传片舞台（第三版 · 更新篇）</title>\n'
            '<style>' + CSS + '</style>\n</head>\n<body>\n'
            '<div id="bg"><div class="blob b1" id="blob1"></div><div class="blob b2" id="blob2"></div><div class="blob b3" id="blob3"></div><div id="grid"></div></div>\n'
            '<div id="stage">\n' + '\n'.join(parts) + '\n</div>\n<div id="layers">' + chart_layer + '</div>\n'
            '<script>' + js + '</script>\n</body>\n</html>\n')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        f.write(html)
    print('wrote', OUT, len(html), 'bytes;', idx, 'shots')


if __name__ == '__main__':
    main()
