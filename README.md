<div align="center">
  <img src="icon256.png" width="112" alt="语伴 Yuban">
  <h1>语伴 · Yuban</h1>
  <p><strong>从零到会 —— 一个装进单文件 HTML 的 80 语言 + 理科 6 科学习应用</strong></p>
  <p>
    <a href="https://github.com/WLC671/yuban/releases/tag/v3.2"><img src="docs/media/badges/version.svg" alt="Version 3.2" height="26"></a>
    <a href="LICENSE"><img src="docs/media/badges/license.svg" alt="MIT License" height="26"></a>
    <img src="docs/media/badges/langs.svg" alt="80 Languages" height="26">
    <img src="docs/media/badges/audio.svg" alt="5482 Audio Clips" height="26">
    <img src="docs/media/badges/offline.svg" alt="Offline First" height="26">
  </p>
  <p>
    <a href="https://github.com/WLC671/yuban">GitHub</a> ·
    <a href="https://gitee.com/wlc_flies/yuban">Gitee 镜像</a> ·
    <a href="https://github.com/WLC671/yuban/releases">下载</a> ·
    <a href="https://github.com/WLC671/yuban/issues">反馈 / 评论区</a> ·
    <a href="CHANGELOG.md">更新日志</a>
  </p>
</div>

> **语伴**是一款**离线优先**的多语言学习应用：80 门语言课程、理科 6 科（数学 / 物理 / 化学 / 生物 / 小学科学 / 地理）、文言文深研、离线可用的小编译器、74 种界面语言、发音与字体全部打包进一个可自包含运行的 HTML；Windows、Android、iOS、HarmonyOS 都只是它的「外壳」。
>
> 📦 所有安装包都在 [**Releases**](https://github.com/WLC671/yuban/releases)（Gitee 镜像：[gitee.com/wlc_flies/yuban/releases](https://gitee.com/wlc_flies/yuban/releases)）。
>
> 💬 **用过就来留两句** → [GitHub Issues](https://github.com/WLC671/yuban/issues) / [Gitee 评论区](https://gitee.com/wlc_flies/yuban/issues)
>
> 🆕 当前最新为 **v3.2（2026-12-27）**：**理科栏扩成四科**（数学 / 物理 / 化学 / 生物）、新增**活动理科**栏（小学科学 / 地理，位置在活动语言下面）、顶栏语伴翻译旁新增**编译器**（9 节小课 + 内置迷你 Python 解释器，离线可跑）、设置 → 关于新增**主题曲播放**（播放主题曲、**进入学习卡片时音量自动减小**）。同时包含 v3.1 全部内容（2K 宣传片、图标边角 0.36 磨圆、128 篇文言文深研、方言韩语神经语音库与 13 套文字体系字体）。详见 [CHANGELOG.md](CHANGELOG.md)。

![语伴 3.1 课程地图](docs/media/desktop-map.jpg)

## 📑 目录

- [✨ 功能亮点](#-功能亮点)
- [📦 下载安装](#-下载安装)
- [🎬 宣传视频](#-宣传视频)
- [📱 界面预览](#-界面预览)
- [🚀 快速开始](#-快速开始)
- [🗂 项目结构](#-项目结构)
- [🧠 技术架构](#-技术架构)
- [🔐 数据与隐私](#-数据与隐私)
- [💬 反馈与贡献](#-反馈与贡献)
- [🙏 致谢](#-致谢)
- [📄 License](#-license)

## ✨ 功能亮点

- **80 门语言课程**：英语、日语、韩语、法语、德语、西班牙语、俄语、泰语、越南语、阿拉伯语、波斯语、泰米尔语、孟加拉语、乌尔都语、印尼语、菲律宾语、斯瓦希里语、阿姆哈拉语、克丘亚语……以及藏语、维吾尔语、蒙古语、壮语、彝语、土家语、阿伊努语、夏威夷语、世界语等少数与濒危语言；3.0 起新增**上海话、四川话、闽南话、客家话、潮汕话、温州话、南通话** 7 门方言，以及**盲文**（活动语言）；3.1 再追加 **30 门**：冰岛语、法罗语、威尔士语、爱尔兰语、苏格兰盖尔语、巴斯克语、加泰罗尼亚语、加利西亚语、斯洛文尼亚语、立陶宛语、拉脱维亚语、爱沙尼亚语、芬兰语、匈牙利语、马耳他语、哈萨克语、吉尔吉斯语、塔吉克语、老挝语、柬埔寨语、缅甸语、僧伽罗语、尼泊尔语、宗卡语、索马里语、祖鲁语、科萨语、纳瓦霍语、艾马拉语、毛利语。
- **从零到会的阶梯**：主干语言按 CEFR 设 **6 个主阶段**（A1 初学 → C2 大师），其余语言按语料规模设 2–4 个主阶段，每门语言再加 **2 档深研**（「上帝」「上帝以上」）；80 门语言共 **16,056 关、128,448 个学习卡位**，加上理科 6 科 **232 关、1,856 卡位**（数学 96 / 物理 24 / 化学 16 / 生物 32 / 小学科学 48 / 地理 16），全库合计 **16,288 关、130,304 个卡位**。
- **中文深研 · 文言文（3.1 修订 5）**：中文母语深研两档（「上帝」「上帝以上」共 128 关）仍叫「中文」，但学的是**文言文**——128 关对应 **128 篇互不重复**的篇目（《夸父逐日》《滥竽充数》《世无良猫》《陈情表》《阿房宫赋》《游褒禅山记》《隆中对》等，按篇幅由短到长）。每关**先通读整篇**（标题、朝代作者、原文，可展开现代文译文），读完再抽 **8 张文言字词卡**（附原句语境）；卡片与测验**一律中文释义**，不随界面语言切成英文；不显示「新词 / 复习」标签，错题不进错题本，结果页不出现「复习」入口。
- **理科四科（3.2）**：目标语言选择页在正式语言与活动语言**中间**单列「**理科**」栏（独立成块），3.2 起从数学扩成四科，全部按**人教版教材**编排、每题带答案解析，各有独立的「选择学段」页：
  - **数学**（3.1）**12 个学段 → 96 关 768 题**（小学一年级 → 高中三年级）：小一「1~20 的认识 / 20 以内进位加 / 退位减 / 人民币与找规律」，初一「有理数 / 整式 / 一元一次方程 / 相交线平行线 / 实数 / 坐标系」，高三「集合逻辑与不等式 / 函数与导数 / 三角与解三角形 / 数列 / 立体几何与空间向量 / 解析几何 / 概率统计 / 压轴综合」；
  - **物理**（3.2）八上 / 八下 / 九全 **3 学段 → 24 关 192 题**；
  - **化学**（3.2）九上 / 九下 **2 学段 → 16 关 128 题**（化学式统一 Unicode 下标：H₂O、CO₂、Ca(OH)₂）；
  - **生物**（3.2）七上 / 七下 / 八上 / 八下 **4 学段 → 32 关 256 题**。
- **活动理科（3.2，位置在活动语言下面）**：在「活动语言」区块下方再开一栏「**活动理科**」，给理化生打底、也照顾不擅长理科的入门者：
  - **小学科学**：小学 1–6 年级 **6 学段 → 48 关 384 题**（物质、生命、地球与宇宙、简单机械与电）；
  - **地理**：2 个主题（「大地风景」「天空与水」）**→ 16 关 128 题**，看风景、懂原理。
- **方言与盲文都能学**：方言用汉字书写，按「伪发音」标注罗马字与谐音，跟着读就能开口；3.1 修订 5 起方言与阿伊努语改用覆盖音素更广的**韩语神经语音库**（`ko-KR-SunHiNeural`，阿伊努语片假名先转写成近似谚文再朗读）；目标语言页注明「**以后会陆续出现更多方言**」，不把方言标注成其他国家的语言；盲文以 Unicode 点字呈现，每个点字标注点号与读法。
- **卡片式学习 + 测验闭环**：每关一组学习卡片（语法 / 句型 / 短语），点喇叭听标准发音，学完进入小测验（看词选义、看义选词、词序重组）；答错自动进错题本，复习只抽错过的词。（文言文深研关走「先读整篇、再抽卡」流程，不设复习。）
- **编译器（3.2，顶栏语伴翻译旁）**：点顶栏「**编译器**」进入编程页——**9 节小课**（你好 Python / 变量 / 数字与运算 / 字符串 / if·elif·else / for 与 while / 列表 / 函数 def / 综合 · 99 乘法表），每课带示例与要点提示；自带**迷你 Python 子集解释器**（纯前端、零依赖、完全离线），只覆盖入门教学用得到的语法（变量、运算、判断、循环、列表、函数、递归），**不神通广大**（不支持 import / 类 / 字典 / 异常 / 文件 / 网络）；中文报错并提示第几行、括号没合上、缺少冒号、缩进不对、未定义变量、除零等；`Tab` 缩进 4 格、回车自动续缩进、`Ctrl/Cmd+Enter` 运行，只刷新输出区不重绘整页，代码存本机，手机端 390px 实测无横向溢出。
- **主题曲播放（3.2，设置 → 关于）**：设置 → **关于** 新增「主题曲」一行（《Companion of Languages》4 分 09 秒纯音乐），可**播放 / 暂停**；**进入学习卡片（study / quiz）时音量自动从 0.55 平滑压低到 0.16**，回到地图 / 选课页恢复 0.55，在卡片里打开设置面板会回升到 0.55 方便试听；桌面版主题曲以 data URI 内嵌（单文件仍自包含），手机版是独立文件 `audio/theme.m4a`。
- **语伴翻译（3.1 多服务版）**：离线词典直译 → 反向词典 → 在线服务按 **百度 → 微软 Azure → LibreTranslate → MyMemory** 依次接力，某家没配或报错自动换下一家；查单词时一词多义一次列全，整句按句精准匹配，任意两门语言都能互译。内置离线词典 **9,662 条**；设置里还有「优先使用离线词典」开关（标注**不推荐**）与断网时的明确提示。
- **5,482 段本地语音（约 38.7 MB）**：桌面版内嵌、移动端独立 mp3，不联网也能跟读；内置日语五十音图、中文拼音表、英语 IPA 音标表、字母表四套工具。
- **历史地图（3.4，工具页新标签）**：夏 — 2027 共 **22 期**政权分合与疆域伸缩，按 **441 个地级单元**（含台港澳）逐格着色；各政权独立配色、不透明填色 + 同色系不透明国界，周边政权与部族（匈奴、吐蕃、回鹘、高句丽、日本、朝鲜……）分角色上色；**沧海桑田**——河湖、古海岸按各期年代开关（历代黄河故道、云梦泽、洪泽湖、古黄河三角洲等），今地貌以山影层叠；可拖动时间轴 / 自动播放，浅深主题与窄屏自适应，纯离线 SVG、不发声。
- **74 种界面语言**：361 条界面文案 × 74 种语言翻译（新增 30 门语言先走英文底稿；文言文、理科 6 科、活动理科、编译器与主题曲等新文案补齐中英日韩西德六语、其余语言回退英文），母语与界面语言自由切换。
- **多文字体系字体全局内嵌（3.1 修订 5）**：天城文、孟加拉文、古吉拉特文、泰米尔文、僧伽罗文、泰文、老挝文、高棉文、缅甸文、埃塞俄比亚文、阿拉伯文、盲文与符号、西里尔文 **13 套 Noto 字体切片**随包内嵌（按实际用字筛块，只增约 1 MB），全局挂在 `body`、界面字体栈与图标 canvas 上——**不管母语或界面语言选什么，这些文字都能正常显示**。
- **应用图标双选项（3.1 修订；修订 6 边角磨圆到 0.36）**：
  - **图标外形**：圆角方块边角半径由 0.235 磨圆到 **0.36 倍边长**（前端 canvas、Windows 动态图标、`icon.ico` / `icon256.png` 与 Android 启动器图标一致）；
  - **图标文字（母语）**：候选扩至 **83 项**——默认「语伴」，以及繁體「語伴」、新加坡华语和全部 80 门语言的写法（如 `yuban / ゴバン / 어반 / юбан / يوبان / ยูบาน / யுபான் / যুবান / ཡུ་བན / ዩባን` 等）；外部图标（任务栏 / 桌面 / favicon）**只渲染首字符**（「语」「ゴ」「어」…），**文字始终白色，不跟随主题色**；
  - **图标主题色**：默认品牌紫 + **47 种语言渐变**（共 48 套配色）；换色后外部图标与应用内主色（`--primary / --primary2 / --grad2 / --soft`，即按钮、进度条、选中态与浅底标签）一起联动，深色主题自动提亮 22%，可一键还原默认紫；
  - **Android 真实切换桌面图标**：`MainActivity` 注入 `YubanIcon` 原生桥，通过 `PackageManager.setComponentEnabledSetting` 在 **528 个 `activity-alias`（11 种文字 × 48 套配色）**间切换，桌面启动器图标会真实更新（这 11 种文字为默认 + 英 / 日 / 韩 / 俄 / 阿 / 泰 / 泰米尔 / 孟加拉 / 藏 / 阿姆哈拉；其他文字写法在 Android 桌面回退为默认「语伴」字样，配色仍然生效）；
  - 设置页顶部有「当前外部图标预览卡」，改之前就能看到外面显示成什么样。
- **界面优化**：设置 · 个性化 增加图标预览卡；选语言页卡片副标题桌面端固定单行、手机端保留换行，3.1 新增的 30 门语言带「新」标记；设计稿见 [语伴 3.1 UI 优化稿（腾讯 Ardot）](https://ardot.tencent.com/file/761200296542767)。
- **外观与无障碍**：浅色 / 深色 / 跟随系统三档主题，5 套背景，多档字号；4 套开源中文字体子集（霞鹜文楷、思源宋体、马善政楷书、站酷快乐体）+ 藏 / 彝 / 蒙 / 新傣仂 4 套少数字体 + 13 套多文字体系字体。
- **数据留在本地**：学习进度存 `localStorage`（桌面端落在独立的浏览器配置目录），支持导出 / 导入存档码跨设备迁移；在线翻译的密钥也只存本机。安装、覆盖升级、卸载都不会碰到学习数据。

## 📦 下载安装

所有可执行产物都放在 Releases，不占用 Git 历史；完整更新内容见 [CHANGELOG.md](CHANGELOG.md)。

| 版本 | 平台 | GitHub 下载 | Gitee 镜像 |
| :--- | :--- | :--- | :--- |
| **v3.2（当前最新 · 12-27）** | Windows 10/11 · Android 7.0+ | [前往 v3.2](https://github.com/WLC671/yuban/releases/tag/v3.2) | [前往 v3.2](https://gitee.com/wlc_flies/yuban/releases/tag/v3.2) |
| v3.1（12-26 修订 7） | Windows 10/11 · Android 7.0+ | [前往 v3.1](https://github.com/WLC671/yuban/releases/tag/v3.1) | [前往 v3.1](https://gitee.com/wlc_flies/yuban/releases/tag/v3.1) |
| v2.2 | Windows 10/11 · Android 7.0+ | [前往 v2.2](https://github.com/WLC671/yuban/releases/tag/v2.2) | [前往 v2.2](https://gitee.com/wlc_flies/yuban/releases/tag/v2.2) |
| v2.1 | Windows 10/11 · Android 7.0+ | [前往 v2.1](https://github.com/WLC671/yuban/releases/tag/v2.1) | [前往 v2.1](https://gitee.com/wlc_flies/yuban/releases/tag/v2.1) |
| v2.0 | Android 7.0+ | [前往 v2.0](https://github.com/WLC671/yuban/releases/tag/v2.0) | [前往 v2.0](https://gitee.com/wlc_flies/yuban/releases/tag/v2.0) |

**v3.2 附件（12-27 打包）**

| 附件 | 大小 | 说明 |
| :--- | :---: | :--- |
| `语伴-3.2-安装包.exe` | 69.3 MB | Windows 安装向导（普通版，免管理员权限，可选桌面快捷方式） |
| `语伴-从零到会.exe` | 69.4 MB | Windows 免安装绿色版，双击即用（主题曲已内嵌，单文件自包含） |
| `语伴-管理员版-3.2-安装包.exe` | 69.3 MB | Windows 管理员版安装包（全解锁调试版，存档独立） |
| `语伴-管理员破解版.exe` | 69.4 MB | Windows 管理员版绿色版 |
| `语伴-3.2.apk` | 66.0 MB | Android 7.0+（鸿蒙 4.x 及以下同样可装），`versionCode 16` / `versionName 3.2`，与 3.1 同签名可覆盖安装 |

> v3.1 的附件（`语伴-3.1-安装包.exe` 60.9 MB、`语伴-3.1.apk` 57.8 MB、`yuban-3.1-promo.mp4` 62.3 MB 等）仍保留在 [v3.1 发行版](https://github.com/WLC671/yuban/releases/tag/v3.1) 中。

**怎么选**

- **Windows 新手**：下载 `语伴-3.2-安装包.exe`，双击按向导安装（默认装到 `%LOCALAPPDATA%\Programs\Yuban`，免管理员权限）。
- **Windows 免安装**：下载 `语伴-从零到会.exe`，放哪都能双击运行；`管理员版 / 管理员破解版` 是全解锁调试版，存档独立（`.yuban-admin`）。
- **Android**：下载 `语伴-3.2.apk` 直接安装；覆盖安装自动保留进度。
- 每个附件的 SHA-256 校验值都写在对应发行版的说明里。

> 更早的 v1.0 – v1.4 是最初一天的连续迭代（9 → 21 门语言、APK `versionCode 1–5`）。当时还没有 Windows 安装包（安装向导从 v2.1 才提供），只有免安装单文件 EXE 和 APK。v1.2 / v1.3 / v1.4 的 APK 已找回并归档，其 Windows EXE 与 v1.0 / v1.1 的产物未能找回；版本要点见 [CHANGELOG.md](CHANGELOG.md)。

## 🎬 宣传视频

[![语伴 3.1 宣传片](docs/media/promo-cover-3.1.jpg)](docs/media/yuban-3.1-promo.mp4)

> 点击封面观看 [语伴 3.1 宣传片 · 2K 重制版](docs/media/yuban-3.1-promo.mp4)（**2560×1440 · 2 分 30 秒 · 30 fps · 全新原创配乐**，纯字幕无旁白；全部画面取自重建后的 3.1 真实界面 2× 像素密度采集，含 83 种图标文字 / 48 套配色逐切与 Windows、Android 真机演示）

> 🎵 **应用主题曲《Companion of Languages》**（中文名《语言的伴侣》，即 Yuban 的字面之意）：**4 分 09 秒纯音乐完整版**，D 大调 100 BPM，九段曲式（前奏 → 主歌 → 导歌 → 副歌 → 主歌二 → 副歌二 → 桥段 → 终副歌 → 尾奏），前奏与尾奏用八音盒奏出副歌主题动机；全曲由代码逐样本合成，无外部采样、无音效人声，AAC 256 kbps · 48 kHz 立体声 · 8.1 MB → [docs/media/companion-of-languages.m4a](docs/media/companion-of-languages.m4a)
>
> 🎧 **3.2 起它也是应用内主题曲**：**设置 → 关于 → 主题曲** 可播放 / 暂停；**进入学习卡片（学习卡片页 / 测验页）时音量自动减小**（0.55 → 0.16，平滑过渡），回到地图 / 选课页恢复；在卡片里打开设置面板会回升到 0.55 方便试听。桌面版内嵌进单文件，手机版随包放 `audio/theme.m4a`。

## 📱 界面预览

| 桌面端 | 手机端 |
| :---: | :---: |
| ![课程地图](docs/media/desktop-map.jpg) | ![手机学习地图](docs/media/mobile-map.jpg) |
| **课程地图**：目标语言横幅 + 关卡网格 | **学习地图**：手机端自适应布局 |
| ![语伴翻译](docs/media/desktop-translate.jpg) | ![手机翻译](docs/media/mobile-translate.jpg) |
| **语伴翻译**：`teenager → 青少年` | **手机端翻译**：同一套四级翻译链路 |
| ![学习卡片](docs/media/desktop-lesson.jpg) | ![手机深色主题](docs/media/mobile-dark.jpg) |
| **学习卡片**：语法 + 例句 + 标准发音 | **深色主题**：夜间学习更护眼 |
| ![阶段选择](docs/media/desktop-levels.jpg) | ![手机母语选择](docs/media/mobile-languages.jpg) |
| **阶段选择**：按 CEFR 找到你的起点 | **母语选择**：74 种界面语言 |
| ![设置 · 个性化](docs/media/desktop-settings.jpg) | ![学习工具](docs/media/desktop-tools.jpg) |
| **设置**：主题、字体与图标双选项 | **学习工具**：五十音 / 拼音 / IPA / 字母表 |

## 🚀 快速开始

### 环境要求

- Python 3.10+（运行 `build_app.py` 生成网页只需标准库）
- 现代 Chromium 内核浏览器（Chrome / Edge）
- 可选：`edge-tts`、`miniaudio`、`lameenc`（重新生成语音时需要）
- 可选：`pyinstaller`（Windows 打包）、NSIS（制作安装包）、Node.js 18+ 与 JDK 21（Android / iOS）

> 仓库只提交**源码与素材**：生成的 `language-learning.html`、`audio_small/`、`audio_data.json`、`fonts/slices/` 等都在 `.gitignore` 中，可按下面步骤一键重建。

### 1. 生成并运行桌面版（零安装体验）

```bash
git clone https://github.com/WLC671/yuban.git
cd yuban

# ① 下载字体切片（访问 Google Fonts，需联网）
python make_fonts.py          # 4 套中文字体切片 → fonts/slices/
python make_script_fonts.py   # 13 套文字体系切片 → fonts/scripts/（约 1.4 MB）

# ② 生成 5482 段语音（需联网调用 Edge TTS；已有 audio_data.json 可跳过）
pip install edge-tts miniaudio lameenc
python gen_audio.py           # 生成 → 压缩 → 组装 audio_data.json

# ③ 构建自包含 HTML（约 90 MB）
python build_app.py            # → language-learning.html
# python build_app.py --admin  # → 管理员 / 全解锁版，用于调试课程
```

双击 `language-learning.html`，或用 `python main.py` 以 Chrome/Edge 独立窗口启动。

> 文言文深研关不配音（`audio_jobs()` 会跳过 `wy` 卡）；方言与阿伊努语由韩语音色 `ko-KR-SunHiNeural` 朗读，阿伊努语先经 `ain_ko.py` 把片假名转成近似谚文。

### 2. 打包 Windows 安装包

```bash
pyinstaller -F -w -n "语伴-从零到会" --icon icon.ico ^
  --add-data "language-learning.html;." main.py
python make_installer.py --nsis "C:\Program Files (x86)\NSIS\makensis.exe"
```

安装包默认装到 `%LOCALAPPDATA%\Programs\Yuban`（免管理员权限），可选创建桌面快捷方式；存档独立存放在 `%USERPROFILE%\.yuban\browser`。

### 3. 构建 Android APK

```bash
python build_app.py --mobile   # 生成 mobile/www/（index.html + 5482 个 mp3）
cd mobile
npm install
npx cap sync android
cd android
./gradlew assembleRelease
# 用你自己的 keystore 签名：
# apksigner sign --ks your-release.jks --out 语伴-release.apk app/build/outputs/apk/release/app-release-unsigned.apk
```

> 图标资源由 `node tools/gen_android_icons.js` 用无头 Chrome 生成（11 种文字 × 48 套配色），同时写出 528 个 `activity-alias` 到 `AndroidManifest.xml`；`IconAliases.java` 保存别名对照表。仓库**不包含任何签名密钥**，请使用自己的 keystore 并妥善保管，否则无法覆盖升级。

### 4. iOS 与 HarmonyOS

- **iOS**：`mobile/ios/` 为 Capacitor Xcode 工程；在 macOS 上 `npm install && npx cap sync ios`，再用 Xcode Archive。详见 [docs/发布-iOS.md](docs/发布-iOS.md)。
- **HarmonyOS NEXT**：`harmony/` 为 ArkTS Web 壳工程；先 `python scripts/sync_harmony.py` 同步网页资源，再用 DevEco Studio 编译签名。详见 [docs/发布-鸿蒙.md](docs/发布-鸿蒙.md)。
- **鸿蒙 4.x 及以下**：可直接安装 Android APK。

## 🗂 项目结构

```
.
├── app_template.html        # 单页应用模板：界面 / 逻辑 / 样式（约 3300 行，含迷你 Python 解释器与主题曲控制）
├── build_app.py             # 构建脚本：注入课程、音频、文案、字体 → 自包含 HTML
├── curriculum.py            # 课程骨架、深研关卡生成与音频任务（末尾注入理科 6 科课程）
├── wenyan_data.py           # 中文深研 128 篇文言文题库（原文 / 译文 / 字词注解）
├── math_data.py             # 人教版数学 12 学段 96 关题库（带答案解析）
├── sci_common.py            # 理科课程生成工厂（学段/关卡/卡片结构 + aid 唯一性自检）
├── physics_data.py          # 人教版物理 3 学段 24 关 192 题
├── chemistry_data.py        # 人教版化学 2 学段 16 关 128 题
├── biology_data.py          # 人教版生物 4 学段 32 关 256 题
├── primary_science_data.py  # 小学科学 6 学段 48 关 384 题（活动理科）
├── geography_data.py        # 地理 2 主题 16 关 128 题（活动理科 · 看风景懂原理）
├── ain_ko.py                # 阿伊努语片假名 → 谚文近似转写（供韩语音色朗读）
├── units_ext.py / side_courses.py / activity_ext.py / grammar_ladder.py
│   new_langs.py / world_langs.py / lang_names.py / v3_langs.py
│   v31_langs.py / v31_data_a.py / v31_data_b.py / v31_data_c.py
│                            # 80 门语言的课程内容、语法阶梯、活动课与语言元数据
├── i18n_data.py / i18n_fr_ru.py / i18n_th_eo.py / i18n_more.py
│   i18n_v2.py / i18n_v21.py # 74 种界面语言文案（每种 361 条）
├── translate_data.py        # 离线词典（9,662 条课程语料词条）
├── tools_data.py            # 五十音 / 拼音 / IPA / 字母表数据
├── history_data.py         # 3.4 历史地图：22 期（夏—2027）政权 / 城邑 / 大事记数据与 441 单元归属（as）
├── gen_cities.py / gen_hydro.py / gen_relief.py / gen_world_map.py
│                           # 3.4 历史地图数据管线：441 地级单元 → history_cities.json、河湖古海岸 → history_hydro.json、
│                           #     今地貌山影 → assets/history/relief_*.webp、世界国界 → history_world.json
├── gen_audio.py             # Edge TTS 批量生成 + 压缩 5482 段语音
├── make_fonts.py            # 下载并切片 4 套开源中文字体
├── make_script_fonts.py     # 下载 13 套 Noto 文字体系字体切片（→ fonts/scripts/）
├── make_pinyin.py / make_ico.py / icon_tool.py / win_icon_gen.py / win_icon_data.py
├── main.py                  # Windows 启动器（Chrome/Edge --app 独立窗口）
├── make_installer.py        # NSIS 安装包脚本（正式版 / 管理版）
├── fonts/  backgrounds/     # 字体（4 套中文源字体 + 4 套少数字体 + scripts 切片）与界面背景
├── mobile/                  # Capacitor 工程（Android / iOS）
│   ├── android/…/MainActivity.java       # YubanIcon 原生桥（切换桌面图标）
│   ├── android/…/YubanIconBridge.java    # JS ↔ 原生 setIcon(lang, color)
│   ├── android/…/IconAliases.java        # 528 个别名对照表（11 种文字 × 48 套配色）
│   └── android/…/res/mipmap-*            # 图标资源（生成后提交）
├── harmony/                 # HarmonyOS NEXT ArkTS 工程
├── scripts/                 # 鸿蒙资源同步、软著材料生成等工具
├── tools/                   # gen_android_icons.js（图标 / 别名生成）、quantize_android_icons.py、publish_gitee.py
├── docs/                    # 多端发布指南、界面截图与宣传素材
├── .gitee/ / .github/       # Issue 模板
├── LICENSE                  # MIT
└── README.md
```

## 🧠 技术架构

- **零依赖单文件**：`build_app.py` 将课程数据、界面文案、音频（base64）、主题曲（桌面端 base64 内嵌 / 手机端 `audio/theme.m4a`）、字体子集与背景图全部注入 `app_template.html`，产物是一个约 **101.9 MB** 的 `language-learning.html`（手机版 HTML 52.4 MB + 独立音频），双击即用、无需服务器。
- **多端同源**：`--mobile` 模式把音频导出为独立 mp3 并输出到 `mobile/www/`；Android 用 Capacitor 7 包装，iOS 用 WKWebView，鸿蒙用 ArkWeb 组件，业务代码零改动。
- **文言文深研（3.1 修订 5）**：`curriculum.build()` 为中文深研 128 关逐关分配 `WENYAN` 篇目，关卡带 `wy:{t,a,x,y}`（标题 / 朝代作者 / 原文 / 译文），卡片带 `wy:1` 与原句语境 `ctx`；`screenStudy()` 在抽卡前先渲染整篇阅读页（可展开译文），读完点「读完了，开始抽卡 →」再进入 8 张字词卡。`defOf()` / `noteOf()` 对带 `wy` 的卡片**强制返回中文**（不看界面语言）；文言关卡不写错题本、不显示复习标签，`finishQuiz()` 跳过「复习」入口；`audio_jobs()` 跳过 `wy` 卡片。
- **理科 6 科（3.1 起数学；3.2 扩为数学 / 物理 / 化学 / 生物 + 活动理科 小学科学 / 地理）**：课程都由 `sci_common.build_science_course()` 生成（`science:true`，活动理科再加 `activity:true`；带 `grades` 学段、`levels` 关卡与 `nameKey/rangeKey/tagKey` 文案键，`aid = "<科>_<学段>_<关>_<卡>"` 唯一），不进入 `LANGS` / `NATIVE_LANGS` / 界面语言候选 / 离线词典；选择页按 `science && !activity` 渲染「理科」栏（数学 / 物理 / 化学 / 生物，位于正式语言与活动语言之间），按 `science && activity` 在活动语言**下方**渲染「活动理科」栏；`pick-sci` 后进入学段选择页，地图 / 学习 / 测验 / 结果复用语言课程同一套流程，`stageName()` / `langLabel()` / `courseRange()` 统一读 `nameKey / rangeKey`，`screenMathStage()` 用 `tagKey / stageQKey / stageSubKey` 渲染年级简称与提示。
- **编译器（3.2）**：`app_template.html` 内自带约 400 行的**迷你 Python 子集解释器** `pyRun(source)`——词法（缩进 INDENT/DEDENT、字符串转义、数字、下划线/中文变量名、半角标点检查）→ 递归下降语法（`if/elif/else`、`while`、`for…in`、`def/return/break/continue/pass`、赋值与复合赋值、下标赋值、调用 / 属性 / 下标 / 列表与括号）→ 树遍历求值（`Env` 作用域链、函数作用域与递归、步数上限 40 万、调用深度 120、`range` 上限 10 万、输出上限 3000 行），错误对象带行号由 `pyRun` 统一格式化为中文提示。`PY_LESSONS` 是 9 节小课，`screenCompiler()` 渲染小课 chips、讲解、编辑器 `textarea#cmpEditor` 与输出 `<pre id="cmpOut">`；`runCompiler()` 只更新输出区而不整页重绘，编辑器支持 `Tab` 缩进、回车自动续缩进、`Ctrl/Cmd+Enter` 运行，代码存 `localStorage['yuban_pycode']`。
- **主题曲（3.2）**：`build_app.py` 读 `docs/media/companion-of-languages.m4a`，桌面端注入 `THEME_AUDIO`（`data:audio/mp4;base64,…`）、手机端复制到 `audio/theme.m4a`；前端 `themeEl()` 懒创建 `Audio` 并 `loop`，`THEME_VOL=0.55`、`THEME_DUCK=0.16`，`themeDuckWanted()` 只在 `view==='study' || view==='quiz'` 且设置面板未打开时为真；`applyThemeVolume()` 用 40 ms 定时器做 22% 步进的线性插值淡入淡出，每次 `render()` 后调用。设置 → 关于 里的按钮按 `themePlaying` 在「播放 / 暂停主题曲」间切换。
- **方言语音（3.1 修订 5）**：`LANGS` 中粤语与 7 门方言的 `voice` 为 `ko-KR-SunHiNeural`（`pseudo:true`）；阿伊努语由 `ain_ko.ain_to_hangul()` 把片假名转写成近似谚文后再送 TTS，解决片假名直接朗读失败的问题。
- **字体管线（3.1 修订 5）**：`make_fonts.py` 取中文字体切片、`make_script_fonts.py` 取 13 套 Noto 文字体系切片；`build_app.py` 按模板与课程实际出现的字符（`_used`）筛块并拼出 `@font-face`（带 `unicode-range`），字族 `Yuban Script Deva/Beng/Gujr/Taml/Sinh/Thai/Laoo/Khmr/Mymr/Ethi/Arab/Brai/Cyrl` 全局挂在 `body`、`--font-ui` / `FONT_FALLBACK` 与图标 canvas 字体栈上。
- **翻译链路**：`trDo()` 按 词典直译 → 反向词典 → 在线服务（百度 → Azure → LibreTranslate → MyMemory，逐家 `step()` 尝试、记录首条失败原因并提示）→ 释义兜底 依次尝试；百度走 JSONP（其接口无 CORS），Azure / LibreTranslate / MyMemory 走 `fetch`。离线优先开关打开时只查内置词典；`navigator.onLine` 为假时直接切离线词典并在界面说明。一个联网服务都没配时，词典未命中仍会走 MyMemory 免费兜底（超时 9 秒），普通词句照常返回译文。
- **离线优先**：无网络时课程、卡片、发音、五十音 / 拼音 / 音标工具均可使用；仅「在线翻译」需要联网，且只发送用户主动输入的待译文本。
- **应用图标与主题色**：`iconDataURL(lang, color, size)` 用 canvas 现画渐变圆角方块 + 白色首字符（文字取自 `LOGOS`，按 `measureText` 自动缩字号），`ICON_TEXTS` 提供 83 项文字候选；`applyAccent()` 把所选主题色写进 `--primary / --primary2 / --grad2 / --soft` 让应用内主色联动（深色主题提亮 22%）。桌面端写入 `<link rel="icon">` 与 `apple-touch-icon`；Android 端 `MainActivity` 注入 `YubanIcon` 原生桥，`setIcon(lang, color)` 通过 `PackageManager.setComponentEnabledSetting` 在 528 个启动器 `activity-alias`（11 种文字 × 48 套配色）之间切换；图标资源由 `tools/gen_android_icons.js` 用无头 Chrome 渲染（字形与应用内一致），旧式图标经 `tools/quantize_android_icons.py` 量化为调色板 PNG（14.6 MB → 1.2 MB）。
- **兼容与迁移**：旧存档的 `appIcon` 字段自动迁移为 `iconColor`；没有原生桥的浏览器 / 桌面版自动跳过桥调用；首屏桥尚未注入时 900 ms 后重试，回到前台时再次同步。

## 🔐 数据与隐私

- 所有学习进度仅保存在本机（`localStorage` / `%USERPROFILE%\.yuban\browser`），不上传任何服务器。
- 在线翻译仅将你主动输入并点击翻译的文本发送给在线翻译服务（百度 / Azure / LibreTranslate / MyMemory）；一个服务都没配时，词典未命中会使用 MyMemory 公共接口兜底，离线词典已命中的内容不会出网。
- 各服务的 AppID / 密钥 / 区域 / 自建地址只存在本机 `localStorage`，不写入导出存档、不发送到其他地方。
- 仓库不包含任何密钥、签名证书、用户数据或统计 SDK。

## 💬 反馈与贡献

**这个仓库的 Issue 就是评论区**，不用发邮件：

| 想做什么 | GitHub | Gitee |
| :--- | :--- | :--- |
| ⭐ **写评价 / 打分 / 提建议** | [新建「使用体验 / 评价」](https://github.com/WLC671/yuban/issues/new?template=feedback.md) | [新建评价](https://gitee.com/wlc_flies/yuban/issues/new?template=feedback.md) |
| 🐞 **报告问题（报错、闪退、翻译或发音不对）** | [新建「问题反馈」](https://github.com/WLC671/yuban/issues/new?template=bug.md) | [新建问题](https://gitee.com/wlc_flies/yuban/issues/new?template=bug.md) |
| 📖 **看看别人怎么说** | [全部 Issue](https://github.com/WLC671/yuban/issues) | [全部 Issue](https://gitee.com/wlc_flies/yuban/issues) |

欢迎提 Pull Request：课程内容、译文修正、图标与 UI 细节、文档改进都可以。提交前请先看 [CHANGELOG.md](CHANGELOG.md) 或在 Releases 确认自己用的是最新版，避免重复提到已经修好的问题。

## 🙏 致谢

- 字体：霞鹜文楷、思源宋体、马善政楷书、站酷快乐体，以及 Noto Serif Tibetan、Noto Sans Yi、Noto Sans Mongolian、Noto Sans New Tai Lue、Noto Sans Devanagari / Bengali / Gujarati / Tamil / Sinhala / Thai / Lao / Khmer / Myanmar / Ethiopic / Arabic / Symbols 2 /（西里尔）等，均遵循各自原始开源许可（SIL OFL 等），本项目仅内嵌按需子集；如涉及版权问题请联系删除。
- 文言文语料：篇目与注解整理自开源古文语料，仅用于教学与字词释义展示。
- 在线翻译：MyMemory 公共翻译接口、百度翻译开放平台、微软 Azure AI Translator、LibreTranslate。
- 语音合成：Edge TTS。
- UI 设计稿：[腾讯 Ardot · 语伴 3.1 UI 优化稿](https://ardot.tencent.com/file/761200296542767)。

## 📄 License

[MIT](LICENSE) © 2026 WLC671

---

<details>
<summary><b>English</b></summary>

**Yuban (LingoPal)** is an offline-first language learning app that packs **80 language courses** (including 7 Chinese dialects, Braille, and 30 newly added languages such as Icelandic, Welsh, Finnish, Kazakh, Lao, Khmer, Burmese, Dzongkha and Māori), **74 UI languages**, **5,482 pronunciation clips**, a **9,662-entry offline dictionary**, and **13 Noto script families** (Devanagari, Bengali, Gujarati, Tamil, Sinhala, Thai, Lao, Khmer, Myanmar, Ethiopic, Arabic, Braille & Symbols, Cyrillic) into a single self-contained HTML file (~90.5 MB), with a multi-provider translation stack (Baidu / Azure / LibreTranslate / MyMemory).

v3.1 revision 5 adds **Classical Chinese deep-dive courses** (128 non-repeating classical passages: read the full text with a modern translation first, then study 8 vocabulary cards drawn from it — all explanations in Chinese, no review tags), a **STEM · Mathematics track** (PEP curriculum, 12 grades from primary 1 to senior 3, 96 levels / 768 questions with solutions) as its own section between formal and activity languages, a **Korean neural voice** (`ko-KR-SunHiNeural`) for Chinese dialects and Ainu (katakana is transliterated to Hangul approximations first), and global multi-script font embedding so every script renders regardless of the chosen native or UI language. The library totals **81 courses · 16,152 levels · 129,216 cards**.

v3.2 expands the STEM section to **four subjects** (Mathematics, Physics, Chemistry, Biology — PEP textbooks, 232 levels in total) and adds a **Science Activities** section right below the activity languages (Primary Science grades 1–6 and Geography: 16 levels, scenery first, principles second). A built-in **mini Python compiler** (9 micro-lessons, an offline pure-JS subset interpreter — no imports, classes, dicts, exceptions, files or network) sits next to the translator in the top bar, and the **theme song** (Companion of Languages) can be played from Settings → About, automatically **ducking from 0.55 to 0.16 while study/quiz cards are open**. The library totals **86 courses · 16,288 levels · 130,304 cards**; the Android APK is `versionCode 16`.

v3.1 splits the app icon into two independent choices — icon text (83 candidate renderings, externally showing only the first character, always white) and theme colour (48 palettes: brand purple + 47 language gradients that also re-theme the in-app accent, light and dark) — with real Android launcher-icon switching via 528 `activity-alias` entries (11 scripts × 48 colours) and a `YubanIcon` JS bridge. It ships as a Windows desktop app (PyInstaller + NSIS installer), an Android APK (Capacitor 7, `versionCode 15`), with iOS and HarmonyOS NEXT project skeletons. Progress is stored locally and can be exported/imported as a save code.

Built with pure Python standard library for the web bundle; no runtime dependencies. Licensed under MIT.

**Links**: [GitHub](https://github.com/WLC671/yuban) · [Gitee mirror](https://gitee.com/wlc_flies/yuban) · [Releases](https://github.com/WLC671/yuban/releases) · [Issues](https://github.com/WLC671/yuban/issues)

</details>
