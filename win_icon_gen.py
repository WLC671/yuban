# -*- coding: utf-8 -*-
"""Windows 桌面版动态图标生成器：按「图标文字(母语) + 主题色」生成多尺寸 .ico。

复刻前端 iconDataURL() 的 canvas 绘制：
  * 两色线性渐变（左上 -> 右下），颜色取 win_icon_data.icon_color_of(color)；
  * 圆角半径 = 0.36 * size（3.1 修订 6：由 0.235 磨圆到 0.36，与前端 iconDataURL 一致）；
  * 白色文字居中，字号约 0.48*size，若超宽则等比缩到 maxW=0.76*size；
  * 顶部加一层上下高光（与前端一致，可选）。

产出：单文件 .ico，内嵌 16/20/24/32/40/48/64/128/256 九个尺寸（PNG-in-ICO），
Windows 任务栏 / 标题栏 / 桌面快捷方式都能取到最接近的清晰尺寸。
"""
import io
import os
import struct

from PIL import Image, ImageChops, ImageDraw, ImageFont

from win_icon_data import icon_color_of, icon_text_of

SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]

# 画布留白比例：Windows 应用图标一般四周留一圈边距，
# 满幅贴边会显得比旁边的图标大一圈（「贴图比标签大」）。
PAD_RATIO = 0.06

# —— 阿拉伯文连写整形（纯 Python，无第三方依赖）——
# 阿拉伯文是 RTL 连写文字；Pillow 默认按 LTR 渲染，会方向颠倒 + 字母断开。
# 这里把逻辑顺序的阿拉伯字母转成「视觉顺序的 presentation forms」，直接给 Pillow 渲染。
# 连接规则：连接字母在词中间连前连后(medial)，词首连后(initial)，词尾连前(final)，
#           孤立(isolated)；非连接字母（و ا د ذ ر ز…）只连前不连后。
# (isolated, initial, medial, final)
_AR_FORMS = {
    '\u0627': ('\uFE8D', '\uFE8D', '\uFE8D', '\uFE8E'),  # alef（非连接）
    '\u0628': ('\uFE8F', '\uFE91', '\uFE92', '\uFE90'),  # beh
    '\u062A': ('\uFE95', '\uFE97', '\uFE98', '\uFE96'),  # teh
    '\u062B': ('\uFE99', '\uFE9B', '\uFE9C', '\uFE9A'),  # theh
    '\u062C': ('\uFE9D', '\uFE9F', '\uFEA0', '\uFE9E'),  # jeem
    '\u062D': ('\uFEA1', '\uFEA3', '\uFEA4', '\uFEA2'),  # hah
    '\u062E': ('\uFEA5', '\uFEA7', '\uFEA8', '\uFEA6'),  # khah
    '\u062F': ('\uFEA9', '\uFEA9', '\uFEA9', '\uFEAA'),  # dal（非连接）
    '\u0630': ('\uFEAB', '\uFEAB', '\uFEAB', '\uFEAC'),  # thal（非连接）
    '\u0631': ('\uFEAD', '\uFEAD', '\uFEAD', '\uFEAE'),  # reh（非连接）
    '\u0632': ('\uFEAF', '\uFEAF', '\uFEAF', '\uFEB0'),  # zain（非连接）
    '\u0633': ('\uFEB1', '\uFEB3', '\uFEB4', '\uFEB2'),  # seen
    '\u0634': ('\uFEB5', '\uFEB7', '\uFEB8', '\uFEB6'),  # sheen
    '\u0635': ('\uFEB9', '\uFEBB', '\uFEBC', '\uFEBA'),  # sad
    '\u0636': ('\uFEBD', '\uFEBF', '\uFEC0', '\uFEBE'),  # dad
    '\u0637': ('\uFEC1', '\uFEC3', '\uFEC4', '\uFEC2'),  # tah
    '\u0638': ('\uFEC5', '\uFEC7', '\uFEC8', '\uFEC6'),  # zah
    '\u0639': ('\uFEC9', '\uFECB', '\uFECC', '\uFECA'),  # ain
    '\u063A': ('\uFECD', '\uFECF', '\uFED0', '\uFECE'),  # ghain
    '\u0641': ('\uFED1', '\uFED3', '\uFED4', '\uFED2'),  # feh
    '\u0642': ('\uFED5', '\uFED7', '\uFED8', '\uFED6'),  # qaf
    '\u0643': ('\uFED9', '\uFEDB', '\uFEDC', '\uFEDA'),  # kaf
    '\u0644': ('\uFEDD', '\uFEDF', '\uFEE0', '\uFEDE'),  # lam
    '\u0645': ('\uFEE1', '\uFEE3', '\uFEE4', '\uFEE2'),  # meem
    '\u0646': ('\uFEE5', '\uFEE7', '\uFEE8', '\uFEE6'),  # noon
    '\u0647': ('\uFEE9', '\uFEEB', '\uFEEC', '\uFEEA'),  # heh
    '\u0648': ('\uFEED', '\uFEED', '\uFEED', '\uFEEE'),  # waw（非连接）
    '\u064A': ('\uFEF1', '\uFEF3', '\uFEF4', '\uFEF2'),  # yeh
    '\u06CC': ('\uFBFC', '\uFBFD', '\uFBFE', '\uFBFF'),  # 波斯 yeh
}

# 非连接字母：只连前面（自身用 final），后面字母不受它连接
_AR_NONJOINING = set('\u0627\u062F\u0630\u0631\u0632\u0648')


def _shape_arabic(text):
    """把逻辑顺序阿拉伯文转成视觉顺序的 presentation forms。"""
    # 只处理纯阿拉伯文段（这里 LOGOS 都是单个词）
    chars = list(text)
    out = []
    n = len(chars)
    for i, ch in enumerate(chars):
        if ch not in _AR_FORMS:
            out.append(ch)
            continue
        iso, ini, med, fin = _AR_FORMS[ch]
        prev_joins = i > 0 and chars[i - 1] in _AR_FORMS and chars[i - 1] not in _AR_NONJOINING
        next_joins = i < n - 1 and chars[i + 1] in _AR_FORMS
        if ch in _AR_NONJOINING:
            # 非连接：连前不连后
            out.append(fin if prev_joins else iso)
        else:
            if prev_joins and next_joins:
                out.append(med)
            elif prev_joins:
                out.append(fin)
            elif next_joins:
                out.append(ini)
            else:
                out.append(iso)
    return ''.join(out)


_ROOT = os.path.dirname(os.path.abspath(__file__))

# 按文字系统选择字体：11 种图标文字（ICON_TEXTS）各自有明确的书写系统，
# 逐一指定能正确渲染它的字体，避免字形落到 .notdef 方框。
# 顺序 = 优先（存在则用），后面的作为兜底。
_FONT_TABLE = {
    # 汉字「百语匣」「百語匣」
    "zh": [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\simhei.ttf"],
    # 日文假名「ゴバン」「ユバン」
    "ja": [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\meiryo.ttc", r"C:\Windows\Fonts\malgun.ttf"],
    # 韩文「어반」
    "ko": [r"C:\Windows\Fonts\malgun.ttf", r"C:\Windows\Fonts\msyh.ttc"],
    # 西里尔「юбан」
    "ru": [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\segoeui.ttf"],
    # 阿拉伯「يوبان」
    "ar": [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\tahoma.ttf"],
    # 泰文「ยูบาน」
    "th": [r"C:\Windows\Fonts\tahoma.ttf", r"C:\Windows\Fonts\segoeui.ttf"],
    # 泰米尔「யுபான்」
    "ta": [r"C:\Windows\Fonts\Nirmala.ttc"],
    # 孟加拉「যুবান」
    "bn": [r"C:\Windows\Fonts\Nirmala.ttc"],
    # 藏文「ཡུ་བན」（项目自带字体优先，打包后回退到系统 Microsoft Himalaya）
    "bo": [os.path.join(_ROOT, "fonts", "Noto_Serif_Tibetan.ttf"),
           r"C:\Windows\Fonts\himalaya.ttf"],
    # 阿姆哈拉（埃塞俄比亚文）「ዩባን」
    "am": [r"C:\Windows\Fonts\ebrima.ttf", r"C:\Windows\Fonts\ebrimabd.ttf"],
    # 3.1 修订：补齐全部 80 门语言首字符需要的文字系统（梵文/古吉拉特/僧伽罗/老挝/高棉/缅甸/盲文）
    "deva": [r"C:\Windows\Fonts\Nirmala.ttc", r"C:\Windows\Fonts\mangal.ttf"],
    "gujr": [r"C:\Windows\Fonts\Nirmala.ttc"],
    "sinh": [r"C:\Windows\Fonts\Nirmala.ttc"],
    "lao": [r"C:\Windows\Fonts\LeelawUI.ttf", r"C:\Windows\Fonts\NotoSansLao-Regular.ttf"],
    "khmr": [r"C:\Windows\Fonts\LeelawUI.ttf"],
    "mymr": [r"C:\Windows\Fonts\mmrtext.ttf"],
    "brai": [r"C:\Windows\Fonts\seguisym.ttf"],
    # 拉丁 / 默认「yuban」「百语匣」
    "_": [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"],
}

# 文字系统判定（按首个非 ASCII 字符的 Unicode 范围）
def _script_of(text):
    for c in text:
        o = ord(c)
        if o < 128:
            continue
        if 0x3040 <= o <= 0x30FF or 0x31F0 <= o <= 0x31FF:
            return "ja"
        if 0xAC00 <= o <= 0xD7AF or 0x1100 <= o <= 0x11FF:
            return "ko"
        if 0x0400 <= o <= 0x04FF:
            return "ru"
        if 0x0600 <= o <= 0x06FF:
            return "ar"
        if 0x0E00 <= o <= 0x0E7F:
            return "th"
        if 0x0B80 <= o <= 0x0BFF:
            return "ta"
        if 0x0980 <= o <= 0x09FF:
            return "bn"
        if 0x0F00 <= o <= 0x0FFF:
            return "bo"
        if 0x1200 <= o <= 0x137F:
            return "am"
        if 0x0900 <= o <= 0x097F:
            return "deva"
        if 0x0A80 <= o <= 0x0AFF:
            return "gujr"
        if 0x0D80 <= o <= 0x0DFF:
            return "sinh"
        if 0x0E80 <= o <= 0x0EFF:
            return "lao"
        if 0x1780 <= o <= 0x17FF:
            return "khmr"
        if 0x1000 <= o <= 0x109F:
            return "mymr"
        if 0x2800 <= o <= 0x28FF:
            return "brai"
        if 0x4E00 <= o <= 0x9FFF:
            return "zh"
    return "_"


def _pick_font(text):
    """返回能渲染该文字的第一个存在的字体路径，找不到返回 None。"""
    script = _script_of(text)
    candidates = _FONT_TABLE.get(script, _FONT_TABLE["_"])
    for p in candidates:
        if p and os.path.exists(p):
            return p
    for p in _FONT_TABLE["_"]:
        if p and os.path.exists(p):
            return p
    return None


def _hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _mix(c1, c2, t):
    """线性插值两个 RGB 元组。"""
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


def _load_font(px, text):
    path = _pick_font(text)
    if not path:
        return ImageFont.load_default()
    try:
        return ImageFont.truetype(path, px)
    except Exception:
        return ImageFont.load_default()


def render_icon(size, text, c1, c2):
    """按前端 iconDataURL 的观感渲染一张 RGBA 圆角渐变图标（四周留白、透明边干净）。返回 PIL Image。"""
    # 1. 放大 4 倍绘制再缩小，文字边缘更平滑（尤其小尺寸）
    S = size * 4
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pad = int(round(S * PAD_RATIO))
    box = [pad, pad, S - pad - 1, S - pad - 1]
    cw = S - 2 * pad

    # 圆角遮罩（只覆盖圆角方块本身，四周保持透明）
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle(box, radius=int(round(cw * 0.36)), fill=255)

    # 2. 两色渐变背景（左上 -> 右下），只填在圆角遮罩内
    grad = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / (S - 1) if S > 1 else 0
        c = _mix(c1, c2, t)
        gd.line([(0, y), (S, y)], fill=(c[0], c[1], c[2], 255))
    img.paste(grad, (0, 0), mask)

    # 3. 上下高光（前端 sh 渐变：顶部白 .20 -> 中 0 -> 底部黑 .16）
    #    关键：高光必须也乘上圆角遮罩，否则透明角上会残留白色半透明像素
    #    （之前在桌面图标上表现为「边角被磨圆但有一圈白底缺陷、贴图显大」）
    hl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    for y in range(S):
        t = y / (S - 1) if S > 1 else 0
        if t < 0.5:
            a = int(255 * 0.20 * (1 - t / 0.5))
            col = (255, 255, 255, a)
        else:
            a = int(255 * 0.16 * ((t - 0.5) / 0.5))
            col = (0, 0, 0, a)
        hd.line([(0, y), (S, y)], fill=col)
    hl.putalpha(ImageChops.multiply(hl.getchannel("A"), mask))
    img = Image.alpha_composite(img, hl)

    # 4. 白色文字居中（位于圆角方块内，不含四周留白），字号自适应
    draw = ImageDraw.Draw(img)
    fs = int(cw * 0.48)
    max_w = int(cw * 0.76)
    for _ in range(8):
        font = _load_font(fs, text)
        bbox = draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        if w <= max_w or w <= 0:
            break
        fs = max(int(cw * 0.14), int(fs * max_w / w))
    font = _load_font(fs, text)
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    cx = pad + cw / 2.0
    cy = pad + cw * 0.54          # 与前端 fillText 的 0.54*size 基线观感一致
    x = cx - w / 2.0 - bbox[0]
    y = cy - h / 2.0 - bbox[1]
    draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))

    # 5. 缩小回目标尺寸：在「预乘 alpha」空间做 LANCZOS，
    #    避免透明边把白色 RGB 混进来产生白边（旧版就是这里起白晕）
    if size != S:
        img = img.convert("RGBa").resize((size, size), Image.LANCZOS).convert("RGBA")
        # 极小的振铃残留直接清零，保持边角干净
        a = img.getchannel("A").point(lambda v: 0 if v < 4 else v)
        img.putalpha(a)
    return img


def build_ico(text, c1, c2):
    """生成多尺寸 ICO 字节流。"""
    images = []
    for s in SIZES:
        im = render_icon(s, text, c1, c2)
        buf = io.BytesIO()
        im.save(buf, format="PNG", optimize=True)
        images.append((s, buf.getvalue()))

    count = len(images)
    ico = struct.pack("<HHH", 0, 1, count)
    offset = 6 + count * 16
    for s, png in images:
        b = s if s < 256 else 0
        ico += struct.pack("<BBBBHHII", b, b, 0, 0, 1, 32, len(png), offset)
        offset += len(png)
    for s, png in images:
        ico += png
    return ico


def generate(lang, color, out_path):
    """按 (图标文字代码, 主题色代码) 生成 ico 到 out_path。lang/color 可为空。

    图标只显示第一个字符（如 日语「ゴ」而非「ゴバン」），更简洁、小尺寸更清晰。
    """
    text = icon_text_of(lang)
    # 只取首个字符（按 Unicode 码点，正确处理藏文/泰文等复合字符）
    if text:
        text = text[0]
    # 阿拉伯文做连写整形（转视觉顺序 presentation forms）；单字符即 isolated 形
    if _script_of(text) == "ar":
        text = _shape_arabic(text)
    c1, c2 = icon_color_of(color)
    c1, c2 = _hex_rgb(c1), _hex_rgb(c2)
    ico = build_ico(text, c1, c2)
    with open(out_path, "wb") as f:
        f.write(ico)
    return text, [c1, c2], len(ico)


if __name__ == "__main__":
    import sys
    lang = sys.argv[1] if len(sys.argv) > 1 else ""
    color = sys.argv[2] if len(sys.argv) > 2 else ""
    out = sys.argv[3] if len(sys.argv) > 3 else "test_icon.ico"
    text, cols, n = generate(lang, color, out)
    print("生成 %s（文字=%r 颜色=%s）%d 字节" % (out, text, cols, n))
