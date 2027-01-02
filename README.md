<div align="center">
  <img src="icon256.png" width="112" alt="百语匣 Yubox">
  <h1>百语匣 · Yubox</h1>
  <p><strong>从零到会 —— 一个装进单文件 HTML 的 81 语言 + 理科 6 科 + 编程 2 门离线学习应用</strong></p>
  <p>
    <a href="https://github.com/WLC671/yubox/releases/tag/v3.5"><img src="docs/media/badges/version.svg" alt="Version 3.5" height="26"></a>
    <a href="LICENSE"><img src="docs/media/badges/license.svg" alt="MIT License" height="26"></a>
    <img src="docs/media/badges/langs.svg" alt="81 Languages" height="26">
    <img src="docs/media/badges/audio.svg" alt="5582 Audio Clips" height="26">
    <img src="docs/media/badges/offline.svg" alt="Offline First" height="26">
  </p>
  <p>
    <a href="https://github.com/WLC671/yubox">GitHub</a> ·
    <a href="https://gitee.com/wlc_flies/yuban">Gitee 镜像</a> ·
    <a href="https://github.com/WLC671/yubox/releases">下载</a> ·
    <a href="https://github.com/WLC671/yubox/issues">反馈 / 评论区</a> ·
    <a href="CHANGELOG.md">更新日志</a>
  </p>
</div>

> **百语匣（英文名 Yubox、日文名 ビャクゴヾウ，原名「语伴 / Yuban」）** 是一款**离线优先**的多语言学习应用：81 门语言课程（含唐代中古音「汉音汉语」）、理科 6 科（数学 / 物理 / 化学 / 生物 / 小学科学 / 地理）、编程 2 门（Python / C++）、文言文深研、离线可用的小编译器、25 期逐年历史地图、75 种界面语言、发音与字体全部打包进一个可自包含运行的 HTML；Windows、Android、iOS、HarmonyOS 都只是它的「外壳」。**3.2 起应用内外统一改叫「百语匣」**，3.1 及更早的版本与历史归档保留旧名「语伴 / Yuban」；仓库地址、安装目录与存档目录等技术标识仍沿用 `yuban`。
>
> 📦 所有安装包都在 [**Releases**](https://github.com/WLC671/yubox/releases)（Gitee 镜像：[gitee.com/wlc_flies/yuban/releases](https://gitee.com/wlc_flies/yuban/releases)）。GitHub 发行版说明为英文、附件名因接口限制用英文名 `Yubox-*`；Gitee 发行版说明为中文、旧版本附件保留中文原名 `百语匣-*`。**v3.4 与 v3.5 的附件目前只在 GitHub Releases**：Gitee 仓库的附件配额（1 GB）已被 v1.2–v3.3 的历史附件占满，Gitee v3.4 / v3.5 发行版只有说明与 GitHub 下载指引（见下）。**v3.5 起只发布安装包与 APK，不发布免安装单文件**。
>
> 💬 **用过就来留两句** → [GitHub Issues](https://github.com/WLC671/yubox/issues) / [Gitee 评论区](https://gitee.com/wlc_flies/yuban/issues)
>
> 🆕 当前最新为 **v3.5（2027-01-02）**：新增**汉音汉语**（唐代中古音，活动语言 10 单元，汉字 + Baxter 拟音，朗读按中古音拟音转谚文）；**读音已确定、与韩语读音同类的 7 门方言 / 粤语 / 汉音汉语统一走韩语声库**，只有**阿伊努语**这类读音与韩语不完全一样的语言才自设声库、按阿伊努语音位（IPA）转写；**其余课程与 3.4 音频逐字节一致**（5,386 段复核）；**历史地图扩到 25 期**（新增楚汉、新朝、玄汉）并支持**按年逐格拖动**（前 2070 — 2027，共 4,098 个年份挡位），政权、城邑与大事记都随年份增减（明朝 1616 年前不出现后金，五代中原王朝逐年更换）；**品牌名按 75 种界面语言本地化**（英文 Yubox、日文 ビャクゴヾウ、中文 百语匣，其余语言各自构词）；课程选择页的编程卡片改为单行紧凑布局。同时包含 **v3.4** 的历史地图重做、启动提速、发音与翻译修订，以及 **v3.3** 的 Python / C++ 编程课与 C++ 解释器、专有名词精确翻译、自动检查更新。详见 [CHANGELOG.md](CHANGELOG.md)。

![百语匣课程地图](docs/media/desktop-map.jpg)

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

- **81 门语言课程**：英语、日语、韩语、法语、德语、西班牙语、俄语、泰语、越南语、阿拉伯语、波斯语、泰米尔语、孟加拉语、乌尔都语、印尼语、菲律宾语、斯瓦希里语、阿姆哈拉语、克丘亚语……以及藏语、维吾尔语、蒙古语、壮语、彝语、土家语、阿伊努语、夏威夷语、世界语等少数与濒危语言；3.0 起新增**上海话、四川话、闽南话、客家话、潮汕话、温州话、南通话** 7 门方言，以及**盲文**与 3.5 新增的**汉音汉语**（活动语言）；3.1 再追加 **30 门**：冰岛语、法罗语、威尔士语、爱尔兰语、苏格兰盖尔语、巴斯克语、加泰罗尼亚语、加利西亚语、斯洛文尼亚语、立陶宛语、拉脱维亚语、爱沙尼亚语、芬兰语、匈牙利语、马耳他语、哈萨克语、吉尔吉斯语、塔吉克语、老挝语、柬埔寨语、缅甸语、僧伽罗语、尼泊尔语、宗卡语、索马里语、祖鲁语、科萨语、纳瓦霍语、艾马拉语、毛利语。
- **汉音汉语 · 唐代中古音（3.5，活动语言）**：把唐朝读书音当活语言来学，10 个活动单元（文字与发音 2 单元 + 数字 / 问候 / 家庭 / 食物 / 动物与自然 / 身体与健康 / 常用动词 / 句型与对话 8 单元）：每个词条给**繁体汉字**与**中古音 Baxter 拟音**（上声 X / 去声 H / 入声 -p -t -k 标注），另存韩文汉字音作参照；声母 10 个代表、韵母与四声各 10 张符号卡。读音已确定（与韩语读音同类）→ 走统一韩语声库（`ko-KR-SunHiNeural`，语速 -8%，不调音高）；朗读文本由 `hanyin_ko.py` 按 Baxter 拟音逐音节转谚文（帮 방 / 滂 팡 / 并 뼁，分清不送气、送气与全浊，入声保留 -p/-t/-k 收音），`hanyin_data.py` 保存字表与课程数据。
- **尾音声库（3.5）**：读音已经确定、跟韩语读音同一类的语言（7 门汉语方言、粤语、汉音汉语）不算「尾音不确定」，统一走**韩语声库** `ko-KR-SunHiNeural`（-8% / +0Hz），不单独设声库：方言照 3.4 用原拉丁记音直接朗读，粤语继续用 `yue_phon.py` 把 Jyutping 转成谚文音节，汉音汉语用 `hanyin_ko.py` 按中古音转写。只有读音与韩语不完全一样的**阿伊努语**自设声库（`voicebank.py` 里的「阿伊努语·自设声库 01」，固定语速 / 音高），朗读文本由 `ain_ko.py` 按阿伊努语音位（IPA：5 元音，/p t k c s h m n r w j/，词尾 -p -t -k -s -m -n -r）转写，把它当阿伊努语自己的语言读，不当成日语假名读音或韩语汉字音。**除新增汉音汉语与阿伊努语外，其余课程音频与 3.4 发行版逐字节一致（5,386 段复核）**；质检脚本 `scripts/verify_voicebank.py` 核对声库归属、朗读文本、音频缺失 / 时长 / 响度、基频稳定与 3.4 一致性，结果写入 `audio_qc.json`。
- **从零到会的阶梯**：主干语言按 CEFR 设 **6 个主阶段**（A1 初学 → C2 大师），其余语言按语料规模设 2–4 个主阶段，每门语言再加 **2 档深研**（「上帝」「上帝以上」）；81 门语言共 **16,336 关、130,688 个学习卡位**，加上理科 6 科 **232 关、1,856 卡位**（数学 96 / 物理 24 / 化学 16 / 生物 32 / 小学科学 48 / 地理 16）与编程 2 门 **32 关、256 卡位**，全库合计 **89 门课程、16,600 关、132,800 个卡位**。
- **中文深研 · 文言文（3.1 修订 5）**：中文母语深研两档（「上帝」「上帝以上」共 128 关）仍叫「中文」，但学的是**文言文**——128 关对应 **128 篇互不重复**的篇目（《夸父逐日》《滥竽充数》《世无良猫》《陈情表》《阿房宫赋》《游褒禅山记》《隆中对》等，按篇幅由短到长）。每关**先通读整篇**（标题、朝代作者、原文，可展开现代文译文），读完再抽 **8 张文言字词卡**（附原句语境）；卡片与测验**一律中文释义**，不随界面语言切成英文；不显示「新词 / 复习」标签，错题不进错题本，结果页不出现「复习」入口。
- **理科四科（3.2）**：目标语言选择页在正式语言与活动语言**中间**单列「**理科**」栏（独立成块），3.2 起从数学扩成四科，全部按**人教版教材**编排、每题带答案解析，各有独立的「选择学段」页：
  - **数学**（3.1）**12 个学段 → 96 关 768 题**（小学一年级 → 高中三年级）：小一「1~20 的认识 / 20 以内进位加 / 退位减 / 人民币与找规律」，初一「有理数 / 整式 / 一元一次方程 / 相交线平行线 / 实数 / 坐标系」，高三「集合逻辑与不等式 / 函数与导数 / 三角与解三角形 / 数列 / 立体几何与空间向量 / 解析几何 / 概率统计 / 压轴综合」；
  - **物理**（3.2）八上 / 八下 / 九全 **3 学段 → 24 关 192 题**；
  - **化学**（3.2）九上 / 九下 **2 学段 → 16 关 128 题**（化学式统一 Unicode 下标：H₂O、CO₂、Ca(OH)₂）；
  - **生物**（3.2）七上 / 七下 / 八上 / 八下 **4 学段 → 32 关 256 题**。
- **活动理科（3.2，位置在活动语言下面）**：在「活动语言」区块下方再开一栏「**活动理科**」，给理化生打底、也照顾不擅长理科的入门者：
  - **小学科学**：小学 1–6 年级 **6 学段 → 48 关 384 题**（物质、生命、地球与宇宙、简单机械与电）；
  - **地理**：2 个主题（「大地风景」「天空与水」）**→ 16 关 128 题**，看风景、懂原理。
- **编程两门课 · Python 与 C++（3.3）**：目标语言选择页新增独立「**编程**」栏，放 **Python**（`coding_data.py`，key `py`）与 **C++**（key `cpp`）两门**平级独立**的课，各 **2 学段（基础 / 进阶）× 8 关 × 8 卡 = 128 卡**，互不从属、各自记进度；课程卡片带「练习」入口，点它直接切到对应语言并打开空白编译器；点卡片主体则进入阶段选择 → 地图 → 学习流程。
- **方言与盲文都能学**：方言用汉字书写，按「伪发音」标注罗马字与谐音，跟着读就能开口；3.3 起粤语拼音（Jyutping）单字母先转写成含元音的谚文音节（`yue_phon.py`）再合成，读的是**音素**而不是字母名；3.4 起声母 / 韵母 / 字母卡统一按呼读音（如 b 读「玻」）；3.5 起 7 门方言与粤语恢复 3.4 的朗读文本与音频（读音已确定，直接走统一韩语声库），汉音汉语按中古音拟音转写、同样走韩语声库，只有阿伊努语自设声库并按阿伊努语音位转写（见上条），目标语言页注明「**以后会陆续出现更多方言**」，不把方言标注成其他国家的语言；盲文以 Unicode 点字呈现，每个点字标注点号与读法。
- **卡片式学习 + 测验闭环**：每关一组学习卡片（语法 / 句型 / 短语），点喇叭听标准发音，学完进入小测验（看词选义、看义选词、词序重组）；答错自动进错题本，复习只抽错过的词。（文言文深研关走「先读整篇、再抽卡」流程，不设复习。）
- **编译器（3.2 起，3.3 升级双语言）**：点顶栏「**编译器**」进入编程页，右上角可选 **Python** 或 **C++**；自带**迷你 Python 子集解释器**（纯前端、零依赖、完全离线，覆盖变量、运算、判断、循环、列表、函数、递归）与**完整 C++ 子集解释器**（两遍式：词法 → AST → 执行，支持 `int / double / string / bool`、`cout / endl`、`if / else-if / else`、`for / while`、数组、函数、`++ / -- / +=`、`#include / using namespace`）。打开即空白编辑器，点「帮助」展开当前语言的示例与语法提示；中文报错并提示第几行、括号没合上、缺少冒号、缩进不对、未定义变量、除零等；不支持 import / 类 / 字典 / 异常 / 文件 / 网络；`Tab` 缩进 4 格、回车自动续缩进、`Ctrl/Cmd+Enter` 运行，只刷新输出区不重绘整页，代码按语言分存本机（`yuban_cmp_py` / `yuban_cmp_cpp`），手机端 390px 实测无横向溢出。
- **主题曲播放（3.2，设置 → 关于）**：设置 → **关于** 新增「主题曲」一行（《Companion of Languages》4 分 09 秒纯音乐），可**播放 / 暂停**；**进入学习卡片（study / quiz）时音量自动从 0.55 平滑压低到 0.16**，回到地图 / 选课页恢复 0.55，在卡片里打开设置面板会回升到 0.55 方便试听；桌面版主题曲以 data URI 内嵌（单文件仍自包含），手机版是独立文件 `audio/theme.m4a`。
- **百语匣翻译（3.1 多服务版，3.3 起加专有名词表）**：离线词典直译 → 反向词典 → 专有名词表（120 个高频地名 / 人名 / 机构名的权威中文译名，如 `Sarajevo → 萨拉热窝`、`Eiffel Tower → 埃菲尔铁塔`，先查表再走在线接口）→ 在线服务按 **百度 → 微软 Azure → LibreTranslate → MyMemory** 依次接力，某家没配或报错自动换下一家；查单词时一词多义一次列全，整句按句精准匹配，任意两门语言都能互译。内置离线词典 **9,662 条**；设置里还有「优先使用离线词典」开关（标注**不推荐**）与断网时的明确提示。
- **5,582 段本地语音（约 39 MB）**：桌面版内嵌、移动端独立 mp3，不联网也能跟读；内置**日语五十音图、中文拼音表、英语 IPA 音标表、字母表**与**历史地图**五套学习工具。
- **历史地图（3.5 修订，工具页标签）**：夏 — 2027 共 **25 期**（新增**楚汉**、**新朝**与**玄汉**）政权分合与疆域伸缩；政权带存续年段，拖动年份时尚未建立或已灭亡的政权、城邑与大事记不再出现（明 1616 年后方见后金，五代中原王朝柳梁唐晋汉周逐年替换，南北朝南朝宋齐梁陈 / 北朝魏与东西魏、北齐北周逐年替换），按 **441 个地级单元**（含台港澳）逐格着色；各政权独立配色、不透明填色 + 同色系不透明国界，周边政权与部族（匈奴、吐蕃、回鹘、高句丽、日本、朝鲜……）分角色上色并列入侧栏；时间轴**按年逐格**（前 2070 — 2027，共 **4,098** 个年份挡位），拖动年份即可切换当年河湖与古海岸（历代黄河故道、云梦泽、洪泽湖、古黄河三角洲等），今地貌以山影层叠；标注自动避让，浅深主题与窄屏自适应，纯离线 SVG、**不发出任何声音**。
- **发音与翻译修订（3.4）**：只有带语音的语言课程才允许发声——理科 / 编程 / 文言文 / 历史地图一律静音，没有发音按钮的卡片不会被自动朗读；单个数字词直出目标语写法（「四 → 넷 / four」）；蒙古语译文统一转写为**传统蒙古文**，不再混用西里尔蒙文；过滤 MyMemory 的接口报错文案；拼音表只保留合乎普通话拼音的音节（清理 `tunwa` 之类怪音节）。
- **启动更快（3.4）**：几十 MB 的发音音频大表从 JS 字面量改为 `<script type="application/json" id="audioPayload">`，启动时只解析词表映射，**首次点发音才解析音频**。
- **检查更新（3.3）**：每次打开约 1.2 秒后自动检查一次更新（同一会话不重复）；中国用户默认走 **Gitee**，可选 GitHub；设置 → 关于里也可手动「检查更新」，按语义化版本比较并给出下载引导。
- **75 种界面语言**：404 条界面文案 × 75 种语言翻译（新增 30 门语言先走英文底稿；文言文、理科 6 科、活动理科、编程、编译器与主题曲等新文案补齐中英日韩西德六语、其余语言回退英文），母语与界面语言自由切换；81 门语言的本地化语言名（zh / en / ja / ko / es / de 六语）全部补齐；3.5 起 75 种界面语言的**品牌名**也各自本地化（`brand_names.py`，英文 Yubox、日文 ビャクゴヾウ、中文 百语匣，其余语言按「语言 + 匣 / 盒 / 箱 / 屋」各自构词）。
- **多文字体系字体全局内嵌（3.1 修订 5）**：天城文、孟加拉文、古吉拉特文、泰米尔文、僧伽罗文、泰文、老挝文、高棉文、缅甸文、埃塞俄比亚文、阿拉伯文、盲文与符号、西里尔文 **13 套 Noto 字体切片**随包内嵌（按实际用字筛块，只增约 1 MB），全局挂在 `body`、界面字体栈与图标 canvas 上——**不管母语或界面语言选什么，这些文字都能正常显示**。
- **应用图标双选项（3.1 修订；修订 6 边角磨圆到 0.36）**：
  - **图标外形**：圆角方块边角半径由 0.235 磨圆到 **0.36 倍边长**（前端 canvas、Windows 动态图标、`icon.ico` / `icon256.png` 与 Android 启动器图标一致）；
  - **图标文字（母语）**：候选 **83 项**——默认中文「语 / 語」，以及语言课程写法（如 `yuban / ゴバン / 어반 / юбан / يوبان / ยูบาน / யுபான் / যুবান / ཡུ་བན / ዩባን` 等；3.3 改名「百语匣」后**图标与图标上的字保持不变**，仍是紫底「语」字，顶栏品牌字样另由 `BRAND_LOGOS` 渲染）；外部图标（任务栏 / 桌面 / favicon）**只渲染首字符**（「语」「ゴ」「어」…），**文字始终白色，不跟随主题色**；
  - **图标主题色**：默认品牌紫 + **47 种语言渐变**（共 48 套配色）；换色后外部图标与应用内主色（`--primary / --primary2 / --grad2 / --soft`，即按钮、进度条、选中态与浅底标签）一起联动，深色主题自动提亮 22%，可一键还原默认紫；
  - **Android 真实切换桌面图标**：`MainActivity` 注入 `YubanIcon` 原生桥，通过 `PackageManager.setComponentEnabledSetting` 在 **528 个 `activity-alias`（11 种文字 × 48 套配色）**间切换，桌面启动器图标会真实更新（这 11 种文字为默认 + 英 / 日 / 韩 / 俄 / 阿 / 泰 / 泰米尔 / 孟加拉 / 藏 / 阿姆哈拉；其他文字写法在 Android 桌面回退为默认「语」字样，配色仍然生效）；
  - 设置页顶部有「当前外部图标预览卡」，改之前就能看到外面显示成什么样。
- **界面优化**：设置 · 个性化 增加图标预览卡；选语言页卡片副标题桌面端固定单行、手机端保留换行，3.1 新增的 30 门语言带「新」标记；设计稿见 [语伴 3.1 UI 优化稿（腾讯 Ardot）](https://ardot.tencent.com/file/761200296542767)（历史设计稿，沿用旧名）。
- **外观与无障碍**：浅色 / 深色 / 跟随系统三档主题，5 套背景，多档字号；4 套开源中文字体子集（霞鹜文楷、思源宋体、马善政楷书、站酷快乐体）+ 藏 / 彝 / 蒙 / 新傣仂 4 套少数字体 + 13 套多文字体系字体。
- **数据留在本地**：学习进度存 `localStorage`（桌面端落在独立的浏览器配置目录），支持导出 / 导入存档码跨设备迁移；在线翻译的密钥也只存本机。安装、覆盖升级、卸载都不会碰到学习数据。

## 📦 下载安装

所有可执行产物都放在 Releases，不占用 Git 历史；完整更新内容见 [CHANGELOG.md](CHANGELOG.md)。

| 版本 | 平台 | GitHub 下载（英文说明） | Gitee 镜像（中文说明） |
| :--- | :--- | :--- | :--- |
| **v3.5（当前最新 · 2027-01-02，已发布）** | Windows 10/11（安装包）· Android 7.0+ | [前往 v3.5 下载](https://github.com/WLC671/yubox/releases/tag/v3.5) | [v3.5 标签页](https://gitee.com/wlc_flies/yuban/releases/tag/v3.5)（Gitee 无附件，配额已满） |
| v3.4（2027-01-01） | Windows 10/11 · Android 7.0+ | [前往 v3.4 下载](https://github.com/WLC671/yubox/releases/tag/v3.4) | [v3.4 中文说明](https://gitee.com/wlc_flies/yuban/releases/tag/v3.4)（Gitee 无附件，配额已满） |
| v3.3（2026-12-28） | Windows 10/11 · Android 7.0+ | [前往 v3.3](https://github.com/WLC671/yubox/releases/tag/v3.3) | [前往 v3.3](https://gitee.com/wlc_flies/yuban/releases/tag/v3.3) |
| v3.2（2026-12-27） | Windows 10/11 · Android 7.0+ | [前往 v3.2](https://github.com/WLC671/yubox/releases/tag/v3.2) | [前往 v3.2](https://gitee.com/wlc_flies/yuban/releases/tag/v3.2) |
| v3.1（12-26 修订 7） | Windows 10/11 · Android 7.0+ | [前往 v3.1](https://github.com/WLC671/yubox/releases/tag/v3.1) | [前往 v3.1](https://gitee.com/wlc_flies/yuban/releases/tag/v3.1) |
| v2.2 | Windows 10/11 · Android 7.0+ | [前往 v2.2](https://github.com/WLC671/yubox/releases/tag/v2.2) | [前往 v2.2](https://gitee.com/wlc_flies/yuban/releases/tag/v2.2) |
| v2.1 | Windows 10/11 · Android 7.0+ | [前往 v2.1](https://github.com/WLC671/yubox/releases/tag/v2.1) | [前往 v2.1](https://gitee.com/wlc_flies/yuban/releases/tag/v2.1) |
| v2.0 | Android 7.0+ | [前往 v2.0](https://github.com/WLC671/yubox/releases/tag/v2.0) | [前往 v2.0](https://gitee.com/wlc_flies/yuban/releases/tag/v2.0) |

**v3.5 附件（2027-01-02 打包并发布，Windows 与 Android 同步、功能一致；只发布 3 件：安装包 / 管理员破解版安装包 / APK）**

| 中文原名（本地归档） | GitHub 附件名（发布时用） | 大小 | 说明 |
| :--- | :--- | :---: | :--- |
| `百语匣-3.5-安装包.exe` | `Yubox-3.5-Setup.exe` | 70.3 MB | Windows 安装向导（普通版，免管理员权限，可选桌面快捷方式） |
| `百语匣-管理员版-3.5-安装包.exe` | `Yubox-Admin-3.5-Setup.exe` | 70.3 MB | Windows 管理员版安装包（全解锁调试版，存档独立） |
| `百语匣-3.5-从零到会.exe` | —（不发布） | 70.5 MB | Windows 免安装绿色版，**仅本地归档，不上传** |
| `百语匣-3.5-管理员破解版.exe` | —（不发布） | 70.5 MB | Windows 管理员版绿色版，**仅本地归档，不上传** |
| `百语匣-3.5.apk` | `Yubox-3.5.apk` | 67.2 MB | Android 7.0+，`versionCode 19` / `versionName 3.5`，与 3.0 起同一签名可覆盖安装 |

> v3.5 已发布到 [GitHub Releases v3.5](https://github.com/WLC671/yubox/releases/tag/v3.5)（3 个附件：`Yubox-3.5-Setup.exe`、`Yubox-Admin-3.5-Setup.exe`、`Yubox-3.5.apk`）；两个免安装单文件只保留在本地归档 `release/发行版产物/`（与 `SHA256SUMS.txt`），不发布。官网下载区与云站点同步为这 3 个文件（`website/downloads/` 放同名 ASCII 文件，共约 218 MB）；正式官网 <https://www.companionoflanguage.com>（gh-pages）与云站点 <https://yuboxlan.app.workbuddy.host/?sharecode=F4XEPIXSV2> 均已更新到 3.5。

**v3.4 附件（2027-01-01 打包，Windows 与 Android 同步、功能一致）**

| 中文原名（本地归档 / Gitee 旧版） | GitHub 附件（v3.4 实际下载名） | 大小 | 说明 |
| :--- | :--- | :---: | :--- |
| `百语匣-3.4-安装包.exe` | `Yubox-3.4-Setup.exe` | 70.0 MB | Windows 安装向导（普通版，免管理员权限，可选桌面快捷方式） |
| `百语匣-管理员版-3.4-安装包.exe` | `Yubox-Admin-3.4-Setup.exe` | 70.0 MB | Windows 管理员版安装包（全解锁调试版，存档独立） |
| `百语匣-从零到会.exe` | `Yubox-3.4-Portable.exe` | 70.2 MB | Windows 免安装绿色版，双击即用（主题曲、音频均已内嵌，单文件自包含） |
| `百语匣-管理员破解版.exe` | `Yubox-Admin-3.4-Portable.exe` | 70.2 MB | Windows 管理员版绿色版 |
| `百语匣-3.4.apk` | `Yubox-3.4.apk` | 67.2 MB | Android 7.0+（鸿蒙 4.x 及以下同样可装），`versionCode 18` / `versionName 3.4`，与 3.0 起同一签名可覆盖安装 |

> **v3.4 的 5 个附件只在 [GitHub Releases v3.4](https://github.com/WLC671/yubox/releases/tag/v3.4) 提供**（Gitee 仓库附件配额 1 GB 已被 v1.2–v3.3 的历史附件占满，Gitee v3.4 发行版仅保留中文说明与下载指引）。GitHub 的附件接口只接受 ASCII 文件名，所以 GitHub 上附件名只用 ASCII 的英文名 `Yubox-*`（发行版说明里附有原名对照表）；本地归档 `release/发行版产物/` 与 Gitee v3.3 及更早的附件保留中文原名 `百语匣-*` / 旧名 `语伴-*`。
>
> v3.3 的附件（`百语匣-3.3-安装包.exe`、`百语匣-3.3.apk` 等）在 [v3.3 发行版](https://gitee.com/wlc_flies/yuban/releases/tag/v3.3)（Gitee，有附件）与 [GitHub v3.3](https://github.com/WLC671/yubox/releases/tag/v3.3)；v3.1 的附件（`语伴-3.1-安装包.exe`、`语伴-3.1.apk`、`yuban-3.1-promo.mp4` 等）仍保留在 [v3.1 发行版](https://github.com/WLC671/yubox/releases/tag/v3.1) 中。

**怎么选**

- **Windows 新手**：下载安装包（`Yubox-3.5-Setup.exe`，中文原名 `百语匣-3.5-安装包.exe`），双击按向导安装（默认装到 `%LOCALAPPDATA%\Programs\Yuban`，程序名 `百语匣.exe`，免管理员权限）。升级安装会**接管旧版快捷方式**：桌面的 `语伴.lnk` / `语伴 · 管理员版.lnk` 与开始菜单旧文件夹会被清掉并重建为「百语匣」。
- **Windows 管理员破解版**：下载 `Yubox-Admin-3.5-Setup.exe`（中文原名 `百语匣-管理员版-3.5-安装包.exe`，全解锁调试版，存档独立 `.yuban-admin`）。
- **免安装单文件**：v3.5 起不对外发布（`百语匣-3.5-从零到会.exe` / `百语匣-3.5-管理员破解版.exe` 仅本地归档）。
- **Android**：下载 `Yubox-3.5.apk`（中文原名 `百语匣-3.5.apk`）直接安装；覆盖安装自动保留进度。
- 每个附件的 SHA-256 校验值都写在对应发行版的说明里（GitHub 附件另带 GitHub 计算的 `sha256:` 摘要）。

> 更早的 v1.0 – v1.4 是最初一天的连续迭代（9 → 21 门语言、APK `versionCode 1–5`）。当时还没有 Windows 安装包（安装向导从 v2.1 才提供），只有免安装单文件 EXE 和 APK。v1.2 / v1.3 / v1.4 的 APK 已找回并归档，其 Windows EXE 与 v1.0 / v1.1 的产物未能找回；版本要点见 [CHANGELOG.md](CHANGELOG.md)。

## 🎬 宣传视频

[![百语匣 3.4 宣传片](docs/media/promo-cover-3.4.jpg)](docs/media/yubox-3.4-promo.mp4)

> 点击封面观看 [百语匣 3.4 宣传片（第三版 · 更新篇）](docs/media/yubox-3.4-promo.mp4)：**1920×1080 · 2 分 30 秒 · 30 fps · 62 镜 · 主题曲《Companion of Languages》剪辑版配乐**，纯字幕无旁白。这一版不把它当新软件：片头先认领往期三支片子（语伴 2.2 / 3.0 / 3.1），再交代 **语伴 → 百语匣** 的更名（英文名 **Yubox**、日文名 **ビャクゴヾウ**；同一枚「语」字图标、同一张签名证书、同一份存档，覆盖安装即可），然后把 **v3.2 / v3.3 / v3.4 三次更新逐条讲透**——v3.2：理科扩到 6 科 + 活动理科栏、编译器与迷你 Python 解释器（含能力边界）、主题曲进应用；v3.3：编程 2 门（Python / C++）平级、完整 C++ 子集解释器、120 个专有名词精确译名、语言名六语补全、检查更新、伪音按音素朗读；v3.4：历史地图 22 期（441 个地级单元、政权独立配色、黄河五道与湖泊海岸、山影地貌、标注自动避让）、启动提速、发音与翻译修订、Windows / Android 双端一致。收尾是 **20 天 13 个版本（v1.0 → v3.4 版本长河折线）**、GitHub / Gitee 获取指引、名称沿革与落版 **临时官网 yuboxlan.app.workbuddy.host（访问需带分享码 `?sharecode=F4XEPIXSV2`）**。正片（1080p，约 43 MB）归档在 `release/宣传素材/百语匣-3.4-宣传视频.mp4`，分镜大纲与全部数字见 [docs/百语匣-3.4-宣传片大纲.md](docs/百语匣-3.4-宣传片大纲.md)。
>
> 往期：[语伴 3.1 宣传片 · 2K 重制版](docs/media/yuban-3.1-promo.mp4)（2560×1440，片中名称仍是当时的「语伴」）。

> 🎵 **应用主题曲《Companion of Languages》**（中文名《语言的伴侣》，即旧名 Yuban 的字面之意）：**4 分 09 秒纯音乐完整版**，D 大调 100 BPM，九段曲式（前奏 → 主歌 → 导歌 → 副歌 → 主歌二 → 副歌二 → 桥段 → 终副歌 → 尾奏），前奏与尾奏用八音盒奏出副歌主题动机；全曲由代码逐样本合成，无外部采样、无音效人声，AAC 256 kbps · 48 kHz 立体声 · 8.1 MB → [docs/media/companion-of-languages.m4a](docs/media/companion-of-languages.m4a)
>
> 🎧 **3.2 起它也是应用内主题曲**：**设置 → 关于 → 主题曲** 可播放 / 暂停；**进入学习卡片（学习卡片页 / 测验页）时音量自动减小**（0.55 → 0.16，平滑过渡），回到地图 / 选课页恢复；在卡片里打开设置面板会回升到 0.55 方便试听。桌面版内嵌进单文件，手机版随包放 `audio/theme.m4a`。

## 📱 界面预览

| 桌面端 | 手机端 |
| :---: | :---: |
| ![课程地图](docs/media/desktop-map.jpg) | ![手机学习地图](docs/media/mobile-map.jpg) |
| **课程地图**：目标语言横幅 + 关卡网格 | **学习地图**：手机端自适应布局 |
| ![百语匣翻译](docs/media/desktop-translate.jpg) | ![手机翻译](docs/media/mobile-translate.jpg) |
| **百语匣翻译**：`teenager → 青少年` | **手机端翻译**：同一套四级翻译链路 |
| ![学习卡片](docs/media/desktop-lesson.jpg) | ![手机深色主题](docs/media/mobile-dark.jpg) |
| **学习卡片**：语法 + 例句 + 标准发音 | **深色主题**：夜间学习更护眼 |
| ![阶段选择](docs/media/desktop-levels.jpg) | ![手机母语选择](docs/media/mobile-languages.jpg) |
| **阶段选择**：按 CEFR 找到你的起点 | **母语选择**：75 种界面语言 |
| ![设置 · 个性化](docs/media/desktop-settings.jpg) | ![学习工具](docs/media/desktop-tools.jpg) |
| **设置**：主题、字体与图标双选项 | **学习工具**：五十音 / 拼音 / IPA / 字母表 / 历史地图 |

## 🚀 快速开始

### 环境要求

- Python 3.10+（运行 `build_app.py` 生成网页只需标准库）
- 现代 Chromium 内核浏览器（Chrome / Edge）
- 可选：`edge-tts`、`miniaudio`、`lameenc`（重新生成语音时需要）
- 可选：`pyinstaller`（Windows 打包）、NSIS（制作安装包）、Node.js 18+ 与 JDK 21（Android / iOS）

> 仓库只提交**源码与素材**：生成的 `language-learning.html`、`audio_small/`、`audio_data.json`、`fonts/slices/` 等都在 `.gitignore` 中，可按下面步骤一键重建。

### 1. 生成并运行桌面版（零安装体验）

```bash
git clone https://github.com/WLC671/yubox.git
cd yuban

# ① 下载字体切片（访问 Google Fonts，需联网）
python make_fonts.py          # 4 套中文字体切片 → fonts/slices/
python make_script_fonts.py   # 13 套文字体系切片 → fonts/scripts/（约 1.4 MB）

# ② 生成 5582 段语音（需联网调用 Edge TTS；已有 audio_data.json 可跳过）
pip install edge-tts miniaudio lameenc
python gen_audio.py           # 生成 → 压缩 → 组装 audio_data.json

# ③ 构建自包含 HTML（约 103 MB）
python build_app.py            # → language-learning.html（桌面内嵌音频）
# python build_app.py --admin  # → 管理员 / 全解锁版，用于调试课程
# python build_app.py --mobile # → mobile/www/（手机版 HTML 约 54 MB + 独立音频目录）
```

双击 `language-learning.html`，或用 `python main.py` 以 Chrome/Edge 独立窗口启动。

> 文言文深研关不配音（`audio_jobs()` 会跳过 `wy` 卡）；7 门方言、粤语与汉音汉语走统一韩语声库 `ko-KR-SunHiNeural`（-8%，不调音高）：方言照 3.4 直接读拉丁记音，粤语拼音先经 `yue_phon.py` 转写成含元音的谚文音节，汉音汉语经 `hanyin_ko.py` 按 Baxter 拟音转写；阿伊努语走自设声库，由 `ain_ko.py` 按阿伊努语音位把罗马字（缺则片假名）转成谚文。

### 2. 打包 Windows 安装包

```bash
pyinstaller "百语匣-从零到会.spec"          # → dist/百语匣-从零到会.exe（免安装）
pyinstaller "百语匣-管理员破解版.spec"        # → dist/百语匣-管理员破解版.exe
python make_installer.py "C:\Program Files (x86)\NSIS\makensis.exe"
# → dist/百语匣-<版本>-安装包.exe、dist/百语匣-管理员版-<版本>-安装包.exe
```

安装包默认装到 `%LOCALAPPDATA%\Programs\Yuban`（免管理员权限，程序名 `百语匣.exe`），可选创建桌面快捷方式；存档独立存放在 `%USERPROFILE%\.yuban\browser`（管理员版 `.yuban-admin\browser`）。

### 3. 构建 Android APK

```bash
python build_app.py --mobile   # 生成 mobile/www/（index.html + 5,598 个音频文件）
# 把 mobile/www/index.html 与 audio/ 同步到 mobile/android/app/src/main/assets/public/
cd mobile/android
./gradlew assembleRelease
# 用你自己的 keystore 签名：
# apksigner sign --ks your-release.jks --out 百语匣-3.5.apk app/build/outputs/apk/release/app-release-unsigned.apk
```

> 图标资源由 `node tools/gen_android_icons.js` 用无头 Chrome 生成（11 种文字 × 48 套配色），同时写出 528 个 `activity-alias` 到 `AndroidManifest.xml`；`IconAliases.java` 保存别名对照表。仓库**不包含任何签名密钥**，请使用自己的 keystore 并妥善保管，否则无法覆盖升级。

### 4. iOS 与 HarmonyOS

- **iOS**：`mobile/ios/` 为 Capacitor Xcode 工程；在 macOS 上 `npm install && npx cap sync ios`，再用 Xcode Archive。详见 [docs/发布-iOS.md](docs/发布-iOS.md)。
- **HarmonyOS NEXT**：`harmony/` 为 ArkTS Web 壳工程；先 `python scripts/sync_harmony.py` 同步网页资源，再用 DevEco Studio 编译签名。详见 [docs/发布-鸿蒙.md](docs/发布-鸿蒙.md)。
- **鸿蒙 4.x 及以下**：可直接安装 Android APK。

## 🗂 项目结构

```
.
├── app_template.html        # 单页应用模板：界面 / 逻辑 / 样式（含历史地图、Python / C++ 迷你解释器与主题曲控制）
├── build_app.py             # 构建脚本：注入课程、音频、文案、字体 → 自包含 HTML
├── curriculum.py            # 课程骨架、深研关卡生成与音频任务（末尾注入理科 6 科与编程课程）
├── wenyan_data.py           # 中文深研 128 篇文言文题库（原文 / 译文 / 字词注解）
├── math_data.py             # 人教版数学 12 学段 96 关题库（带答案解析）
├── sci_common.py            # 理科课程生成工厂（学段/关卡/卡片结构 + aid 唯一性自检）
├── physics_data.py          # 人教版物理 3 学段 24 关 192 题
├── chemistry_data.py        # 人教版化学 2 学段 16 关 128 题
├── biology_data.py          # 人教版生物 4 学段 32 关 256 题
├── primary_science_data.py  # 小学科学 6 学段 48 关 384 题（活动理科）
├── geography_data.py        # 地理 2 主题 16 关 128 题（活动理科 · 看风景懂原理）
├── coding_data.py           # 3.3 编程课：Python / C++ 各 2 学段 × 8 关 × 8 卡
├── proper_nouns.py          # 3.3 专有名词表：120 个高频地名 / 人名 / 机构名权威中文译名
├── yue_phon.py              # 3.3 粤语拼音（Jyutping）→ 谚文音节转写（按音素朗读）
├── ain_ko.py                # 3.5 阿伊努语罗马字 / 片假名 → 谚文转写（按阿伊努语音位 IPA）
├── hanyin_ko.py             # 3.5 汉音汉语 Baxter 中古音 → 谚文转写（声母清浊送气 / 韵尾声调）
├── units_ext.py / side_courses.py / activity_ext.py / grammar_ladder.py
│   new_langs.py / world_langs.py / lang_names.py / v3_langs.py
│   v31_langs.py / v31_data_a.py / v31_data_b.py / v31_data_c.py
│                            # 80 门语言的课程内容、语法阶梯、活动课与语言元数据
├── i18n_data.py / i18n_fr_ru.py / i18n_th_eo.py / i18n_more.py
│   i18n_v2.py / i18n_v21.py # 75 种界面语言文案（每种 404 条）
├── translate_data.py        # 离线词典（9,662 条课程语料词条）
├── tools_data.py            # 五十音 / 拼音 / IPA / 字母表数据
├── history_data.py          # 3.4 历史地图：25 期（夏—2027，3.5 新增楚汉 / 新朝 / 玄汉，政权带存续年段 a / v 与逐年 alt）政权 / 城邑 / 大事记数据与 441 单元归属（as）
├── gen_cities.py / gen_hydro.py / gen_relief.py / gen_world_map.py
│                           # 3.4 历史地图数据管线：441 地级单元 → history_cities.json、河湖古海岸 → history_hydro.json、
│                           #     今地貌山影 → assets/history/relief_*.webp、世界国界 → history_world.json
├── gen_audio.py             # Edge TTS 批量生成 + 压缩 5582 段语音（按 voicebank 参数）
├── voicebank.py             # 3.5 尾音声库：统一韩语声库 + 阿伊努语自设声库，按语言分派朗读文本
├── hanyin_data.py           # 3.5 汉音汉语（唐代中古音）字表、Baxter 拟音与 10 个活动单元
├── make_fonts.py            # 下载并切片 4 套开源中文字体
├── make_script_fonts.py     # 下载 13 套 Noto 文字体系字体切片（→ fonts/scripts/）
├── make_pinyin.py / make_ico.py / icon_tool.py / win_icon_gen.py / win_icon_data.py
├── main.py                  # Windows 启动器（Chrome/Edge --app 独立窗口）
├── make_installer.py        # NSIS 安装包脚本（正式版 / 管理员版，升级时接管旧版快捷方式）
├── 百语匣-从零到会.spec / 百语匣-管理员破解版.spec   # PyInstaller 打包配置
├── CHANGELOG.md / CHANGELOG.en.md                   # 更新日志（Gitee 用中文说明 / GitHub 用英文说明）
├── fonts/  backgrounds/     # 字体（4 套中文源字体 + 4 套少数字体 + scripts 切片）与界面背景
├── mobile/                  # Capacitor 工程（Android / iOS）
│   ├── android/…/MainActivity.java       # YubanIcon 原生桥（切换桌面图标）
│   ├── android/…/YubanIconBridge.java    # JS ↔ 原生 setIcon(lang, color)
│   ├── android/…/IconAliases.java        # 528 个别名对照表（11 种文字 × 48 套配色）
│   └── android/…/res/mipmap-*            # 图标资源（生成后提交）
├── harmony/                 # HarmonyOS NEXT ArkTS 工程
├── scripts/                 # 鸿蒙资源同步、软著材料生成等工具
├── tools/                   # gen_android_icons.js / quantize_android_icons.py / publish_github.py / publish_gitee.py
├── docs/                    # 多端发布指南、界面截图、宣传素材与徽章
├── .gitee/ / .github/       # Issue 模板
├── LICENSE                  # MIT
└── README.md
```

## 🧠 技术架构

- **零依赖单文件**：`build_app.py` 将课程数据、界面文案、音频、主题曲、字体子集与背景图全部注入 `app_template.html`，桌面端产物是一个约 **103 MB** 的 `language-learning.html`（桌面内嵌全部音频），手机版 HTML 约 **54 MB** + 独立音频目录，双击即用、无需服务器。
- **启动提速（3.4）**：几十 MB 的音频大表以 `<script type="application/json" id="audioPayload">` 注入而不是 JS 字面量；启动时只解析其中的词表映射，**首次点发音才 `JSON.parse` 一次音频数据**，首屏解析量大幅下降。
- **历史地图（3.5 修订）**：`history_data.py` 定义 25 期政权（`pol[{n,r,c,x,y,d,f,a,v,alt}]` + 441 位 base36 地域归属 `as`）与城邑 / 大事记；政权 `a` / `v` 为存续年段（半开区间），`alt` 为同一疆域的逐年替换档（五代中原王朝、南北朝南朝 / 北朝），前端 `hmPolsAt()` 随年份筛出当年在场政权，城邑与大事记同样按年份过滤；`gen_cities.py` 产出地级单元几何与归属，`gen_hydro.py` 产出历代河湖与古海岸并按年份开关，`gen_relief.py` 生成浅 / 深山影与阴影层（`assets/history/relief_*.webp`），`gen_world_map.py` 产出 `ne_50m` 世界国界。前端 `histLayers()` 按图层顺序组装纯 SVG（海 → 陆 → 山影 → 周边政权 → 单元填色 → 古河湖 → 山影叠层 → 今水系 → 城邑 → 水系与地名标注 → 政权大字 → 图例），每个政权独立配色、不透明填色、同色系不透明国界；标注用全局框表 `BX` + 候选缩放 / 绕点避让，窄屏（≤860px）自动上下排布。
- **多端同源**：`--mobile` 模式把音频导出为独立 mp3 并输出到 `mobile/www/`；Android 用 Capacitor 7 包装，iOS 用 WKWebView，鸿蒙用 ArkWeb 组件。两端页面骨架（去音频数据后）逐字节一致，11 个数据块哈希相同，差异只有背景取向、主题曲承载方式与音频基准路径；历史地图的触屏拖动、点色带、▶ 自动播放与深色主题在手机宽度下实测可用。
- **文言文深研（3.1 修订 5）**：`curriculum.build()` 为中文深研 128 关逐关分配 `WENYAN` 篇目，关卡带 `wy:{t,a,x,y}`（标题 / 朝代作者 / 原文 / 译文），卡片带 `wy:1` 与原句语境 `ctx`；`screenStudy()` 在抽卡前先渲染整篇阅读页（可展开译文），读完点「读完了，开始抽卡 →」再进入 8 张字词卡。`defOf()` / `noteOf()` 对带 `wy` 的卡片**强制返回中文**（不看界面语言）；文言关卡不写错题本、不显示复习标签，`finishQuiz()` 跳过「复习」入口；`audio_jobs()` 跳过 `wy` 卡片。
- **理科 6 科 + 编程 2 门（3.1 起数学；3.2 扩为理科四科 + 活动理科；3.3 加编程）**：理科课程由 `sci_common.build_science_course()` 生成（`science:true`，活动理科再加 `activity:true`；带 `grades` 学段、`levels` 关卡与 `nameKey/rangeKey/tagKey` 文案键，`aid = "<科>_<学段>_<关>_<卡>"` 唯一）；编程课程来自 `coding_data.py`（`coding:true`），从理科栏分离后单列「编程」栏，卡片带「练习」入口直通编译器。它们都不进入 `LANGS` / `NATIVE_LANGS` / 界面语言候选 / 离线词典；选择页按 `science && !activity` 渲染「理科」栏（数学 / 物理 / 化学 / 生物，位于正式语言与活动语言之间），按 `science && activity` 在活动语言**下方**渲染「活动理科」栏，按 `coding` 渲染「编程」栏；地图 / 学习 / 测验 / 结果复用语言课程同一套流程。
- **编译器（3.2 起；3.3 双语言）**：`app_template.html` 内自带两个离线解释器——**迷你 Python 子集** `pyRun(source)`（缩进 INDENT/DEDENT 词法 → 递归下降语法 → `Env` 作用域树遍历求值，步数上限 40 万、调用深度 120、`range` 上限 10 万、输出上限 3000 行）与**完整 C++ 子集**（两遍式：词法 → AST → 执行器，支持 `int/double/string/bool`、`cout/endl`、`if/else-if/else`、`for/while`、数组、函数、`++/--/+=`、`#include`/`using namespace` 预处理）。`runCompiler()` 按 `cmpLang` 分派，错误对象带行号由前端统一格式化为中文提示；编辑器支持 `Tab` 缩进、回车自动续缩进、`Ctrl/Cmd+Enter` 运行，只刷新输出区；代码按语言分存 `localStorage['yuban_cmp_py']` / `['yuban_cmp_cpp']`，「帮助」抽屉给出当前语言示例与语法提示。
- **主题曲（3.2）**：`build_app.py` 读 `docs/media/companion-of-languages.m4a`，桌面端注入 `THEME_AUDIO`（`data:audio/mp4;base64,…`）、手机端复制到 `audio/theme.m4a`；前端 `themeEl()` 懒创建 `Audio` 并 `loop`，`THEME_VOL=0.55`、`THEME_DUCK=0.16`，`themeDuckWanted()` 只在 `view==='study' || view==='quiz'` 且设置面板未打开时为真；`applyThemeVolume()` 用 40 ms 定时器做 22% 步进的线性插值淡入淡出，每次 `render()` 后调用。设置 → 关于 里的按钮按 `themePlaying` 在「播放 / 暂停主题曲」间切换。
- **方言语音（3.1 修订 5；3.3 粤拼转写；3.5 口径修订）**：`LANGS` 中粤语与 7 门方言的 `voice` 为 `ko-KR-SunHiNeural`（`pseudo:true`，统一韩语声库，不设独立声库）；方言照 3.4 直接读拉丁记音，粤语单字母由 `yue_phon.py` 的 Jyutping → 谚文音节（含元音）转写，避免被读成字母名；阿伊努语在 `VOICEBANK` 里有自己的声库档案，`ain_ko.ain_reading()` 按阿伊努语音位（IPA）转写后送 TTS；汉音汉语 `ltc` 同属统一韩语声库，朗读文本由 `hanyin_ko.ltc_reading()` 按 Baxter 拟音生成。
- **字体管线（3.1 修订 5）**：`make_fonts.py` 取中文字体切片、`make_script_fonts.py` 取 13 套 Noto 文字体系切片；`build_app.py` 按模板与课程实际出现的字符（`_used`）筛块并拼出 `@font-face`（带 `unicode-range`），字族 `Yuban Script Deva/Beng/Gujr/Taml/Sinh/Thai/Laoo/Khmr/Mymr/Ethi/Arab/Brai/Cyrl` 全局挂在 `body`、`--font-ui` / `FONT_FALLBACK` 与图标 canvas 字体栈上。
- **翻译链路**：`trDo()` 按 词典直译 → 反向词典 → 专有名词表 → 在线服务（百度 → Azure → LibreTranslate → MyMemory，逐家 `step()` 尝试、记录首条失败原因并提示）→ 释义兜底 依次尝试；百度走 JSONP（其接口无 CORS），Azure / LibreTranslate / MyMemory 走 `fetch`。离线优先开关打开时只查内置词典；`navigator.onLine` 为假时直接切离线词典并在界面说明。一个联网服务都没配时，词典未命中仍会走 MyMemory 免费兜底（超时 9 秒），普通词句照常返回译文。
- **离线优先**：无网络时课程、卡片、发音、五十音 / 拼音 / 音标工具均可使用；仅「在线翻译」需要联网，且只发送用户主动输入的待译文本。
- **应用图标与主题色**：`iconDataURL(lang, color, size)` 用 canvas 现画渐变圆角方块 + 白色首字符（文字取自 `LOGOS`，按 `measureText` 自动缩字号），`ICON_TEXTS` 提供 83 项文字候选（默认「语 / 語」）；3.3 改名后图标与图标上的字保持不变，顶栏品牌字样由 `BRAND_LOGOS` 单独提供「百语匣 / 百語匣」。`applyAccent()` 把所选主题色写进 `--primary / --primary2 / --grad2 / --soft` 让应用内主色联动（深色主题提亮 22%）。桌面端写入 `<link rel="icon">` 与 `apple-touch-icon`；Android 端 `MainActivity` 注入 `YubanIcon` 原生桥，`setIcon(lang, color)` 通过 `PackageManager.setComponentEnabledSetting` 在 528 个启动器 `activity-alias`（11 种文字 × 48 套配色）之间切换；图标资源由 `tools/gen_android_icons.js` 用无头 Chrome 渲染（字形与应用内一致），旧式图标经 `tools/quantize_android_icons.py` 量化为调色板 PNG（14.6 MB → 1.2 MB）。
- **兼容与迁移**：旧存档的 `appIcon` 字段自动迁移为 `iconColor`；没有原生桥的浏览器 / 桌面版自动跳过桥调用；首屏桥尚未注入时 900 ms 后重试，回到前台时再次同步。安装器在升级时清理 3.1 及以前的 `语伴.lnk` / 开始菜单旧文件夹并重建「百语匣」快捷方式。

## 🔐 数据与隐私

- 所有学习进度仅保存在本机（`localStorage` / `%USERPROFILE%\.yuban\browser`），不上传任何服务器。
- 在线翻译仅将你主动输入并点击翻译的文本发送给在线翻译服务（百度 / Azure / LibreTranslate / MyMemory）；一个服务都没配时，词典未命中会使用 MyMemory 公共接口兜底，离线词典已命中的内容不会出网。
- 检查更新只向 Gitee（默认）或 GitHub 的发行版接口查询版本号，不携带任何学习数据。
- 各服务的 AppID / 密钥 / 区域 / 自建地址只存在本机 `localStorage`，不写入导出存档、不发送到其他地方。
- 仓库不包含任何密钥、签名证书、用户数据或统计 SDK。

## 💬 反馈与贡献

**这个仓库的 Issue 就是评论区**，不用发邮件：

| 想做什么 | GitHub | Gitee |
| :--- | :--- | :--- |
| ⭐ **写评价 / 打分 / 提建议** | [新建「使用体验 / 评价」](https://github.com/WLC671/yubox/issues/new?template=feedback.md) | [新建评价](https://gitee.com/wlc_flies/yuban/issues/new?template=feedback.md) |
| 🐞 **报告问题（报错、闪退、翻译或发音不对）** | [新建「问题反馈」](https://github.com/WLC671/yubox/issues/new?template=bug.md) | [新建问题](https://gitee.com/wlc_flies/yuban/issues/new?template=bug.md) |
| 📖 **看看别人怎么说** | [全部 Issue](https://github.com/WLC671/yubox/issues) | [全部 Issue](https://gitee.com/wlc_flies/yuban/issues) |

欢迎提 Pull Request：课程内容、译文修正、图标与 UI 细节、文档改进都可以。提交前请先看 [CHANGELOG.md](CHANGELOG.md) 或在 Releases 确认自己用的是最新版，避免重复提到已经修好的问题。

## 🙏 致谢

- 字体：霞鹜文楷、思源宋体、马善政楷书、站酷快乐体，以及 Noto Serif Tibetan、Noto Sans Yi、Noto Sans Mongolian、Noto Sans New Tai Lue、Noto Sans Devanagari / Bengali / Gujarati / Tamil / Sinhala / Thai / Lao / Khmer / Myanmar / Ethiopic / Arabic / Symbols 2 /（西里尔）等，均遵循各自原始开源许可（SIL OFL 等），本项目仅内嵌按需子集；如涉及版权问题请联系删除。
- 文言文语料：篇目与注解整理自开源古文语料，仅用于教学与字词释义展示。
- 历史地图：参考 [jiangshan-map](https://deanchen.me/jiangshan-map/) 的呈现思路自行重做；行政区划几何来自公开数据，世界国界来自 Natural Earth（`ne_50m_admin_0_countries`，公有领域），今地貌高程来自公开 DEM 数据。
- 在线翻译：MyMemory 公共翻译接口、百度翻译开放平台、微软 Azure AI Translator、LibreTranslate。
- 语音合成：Edge TTS。
- UI 设计稿：[腾讯 Ardot · 语伴 3.1 UI 优化稿](https://ardot.tencent.com/file/761200296542767)（历史设计稿，沿用旧名）。

## 📄 License

[MIT](LICENSE) © 2026 WLC671

---

<details>
<summary><b>English</b></summary>

**Yubox (百语匣, Japanese name ビャクゴヾウ, formerly Yuban / 语伴)** is an offline-first language learning app that packs **81 language courses** (including Tang-era Hanyin Chinese and 7 Chinese dialects, Braille, and 30 languages added in 3.1 such as Icelandic, Welsh, Finnish, Kazakh, Lao, Khmer, Burmese, Dzongkha and Māori), **STEM in 6 subjects**, **2 programming courses** (Python and C++), **74 UI languages**, **5,482 pronunciation clips**, a **9,662-entry offline dictionary**, a **22-period history map**, and **13 Noto script families** into a single self-contained HTML file (~103 MB on desktop, ~54 MB + separate audio on mobile). It runs as a Windows desktop app (PyInstaller + NSIS installer) and an Android APK (Capacitor 7), with iOS and HarmonyOS NEXT project skeletons, and uses a multi-provider translation stack (Baidu / Azure / LibreTranslate / MyMemory). Names from v3.1 and earlier, old release archives, the repository URL and the on-disk data folders still use the former name "Yuban / 语伴".

v3.4 (2027-01-01) rebuilds the **History Map** tool (22 periods from the Xia dynasty to 2027, opaque per-regime colours with matching opaque borders, neighbouring regimes and tribes, rivers/lakes and ancient coastlines that appear and vanish by year, hillshade terrain, annotation collision avoidance, fully offline SVG and completely silent) and makes startup faster by moving the audio payload into a lazily parsed JSON script. It also fixes pronunciation and translation: non-spoken courses are fully muted, letter cards read phonemes instead of letter names, Mongolian translations are normalised to traditional Mongolian script, MyMemory error strings are filtered out, and the pinyin table only keeps valid Mandarin syllables.

v3.3 (2026-12-28) adds two parallel programming courses (**Python** and **C++**, 2 stages × 8 levels × 8 cards each) in their own section, a C++ subset interpreter alongside the Python one, a 120-entry proper-noun translation table, an update check on launch (Gitee by default, GitHub optional), phoneme-based Cantonese romanisation, and the **Yubox** rebrand (application, installers and release titles; the icon and its 「语」 glyph stay unchanged).

v3.2 (2026-12-27) expanded STEM to four subjects (Mathematics, Physics, Chemistry, Biology) plus Science Activities (Primary Science, Geography), added the mini Python compiler and the theme song (ducking from 0.55 to 0.16 while study/quiz cards are open). v3.1 added Classical Chinese deep-dive courses (128 passages), the Mathematics track (PEP, 12 grades, 96 levels), the Korean neural voice for dialects and Ainu, multi-script font embedding, an 83-variant icon text option with 48 colour palettes and real Android launcher-icon switching via 528 `activity-alias` entries and a `YubanIcon` bridge.

The library totals **89 courses · 16,600 levels · 132,800 cards**; the latest Android APK is `versionCode 19` / `versionName 3.5`. Version 3.5 adds **Hanyin Chinese** (Tang-era Middle Chinese, 10 event units), fixed per-language AI voice banks for the 9 approximating languages, **24 history periods** with year-by-year scrubbing (-2070 to 2027), and brand-name localisation across 75 UI languages. GitHub releases use English notes and ASCII asset names (`Yubox-*`); **the v3.4 assets are hosted on GitHub only**, because Gitee's 1 GB repository attachment quota is already used by the v1.2–v3.3 archives (the Gitee v3.4 release carries the Chinese notes and a download link to GitHub). Gitee releases keep the original Chinese file names (`百语匣-*`) for older versions. Progress is stored locally and can be exported/imported as a save code.

Built with pure Python standard library for the web bundle; no runtime dependencies. Licensed under MIT.

**Links**: [GitHub](https://github.com/WLC671/yubox) · [Gitee mirror](https://gitee.com/wlc_flies/yuban) · [Releases](https://github.com/WLC671/yubox/releases) · [Issues](https://github.com/WLC671/yubox/issues)

</details>
