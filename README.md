<div align="center">
  <img src="icon256.png" width="112" alt="语伴 Yuban">
  <h1>语伴 · Yuban</h1>
  <p><strong>从零到会 —— 一个装进单文件 HTML 的 80 语言学习应用</strong></p>
  <p>
    <img src="docs/media/badges/version.svg" alt="Version 3.1" height="26">
    <img src="docs/media/badges/license.svg" alt="MIT License" height="26">
    <img src="docs/media/badges/langs.svg" alt="80 Languages" height="26">
    <img src="docs/media/badges/audio.svg" alt="5482 Audio Clips" height="26">
    <img src="docs/media/badges/offline.svg" alt="Offline First" height="26">
  </p>
</div>

> **语伴**是一款**离线优先**的多语言学习应用：课程、文案、发音与字体全部打包进一个可自包含运行的 HTML；Windows、Android、iOS、HarmonyOS 都只是它的「外壳」。
>
> 💬 **用过就来评论区说两句** → [写评价 / 看评价](https://gitee.com/wlc_flies/yuban/issues)

![语伴 3.1 课程地图](docs/media/desktop-map.jpg)

## ✨ 功能亮点

- **80 门语言课程**：英语、日语、韩语、法语、德语、西班牙语、俄语、泰语、越南语、阿拉伯语、波斯语、泰米尔语、孟加拉语、乌尔都语、印尼语、菲律宾语、斯瓦希里语、阿姆哈拉语、克丘亚语……以及藏语、维吾尔语、蒙古语、壮语、彝语、土家语、阿伊努语、夏威夷语、世界语等少数与濒危语言；3.0 起新增**上海话、四川话、闽南话、客家话、潮汕话、温州话、南通话** 7 门方言，以及**盲文**（活动语言）；3.1 修订再追加 **30 门**：冰岛语、法罗语、威尔士语、爱尔兰语、苏格兰盖尔语、巴斯克语、加泰罗尼亚语、加利西亚语、斯洛文尼亚语、立陶宛语、拉脱维亚语、爱沙尼亚语、芬兰语、匈牙利语、马耳他语、哈萨克语、吉尔吉斯语、塔吉克语、老挝语、柬埔寨语、缅甸语、僧伽罗语、尼泊尔语、宗卡语、索马里语、祖鲁语、科萨语、纳瓦霍语、艾马拉语、毛利语。
- **从零到会的阶梯**：按 CEFR 分为 6 个主阶段（A1 初学 → C2 大师），再加 2 档深研；全库共 **16,056 关、128,448 个学习卡位**（每门 20 单元 × 16 课）。
- **方言与盲文都能学**：方言用汉字书写，按「伪发音」标注罗马字与普通话谐音，跟着读就能开口；盲文以 Unicode 点字呈现，每个点字标注点号与读法。
- **卡片式学习 + 测验闭环**：每关一组学习卡片（语法 / 句型 / 短语），点喇叭听标准发音，学完进入小测验（看词选义、看义选词、词序重组）；答错自动进错题本，复习只抽错过的词。
- **语伴翻译（3.1 多服务版）**：离线词典直译 → 反向词典 → 在线服务按 **百度 → 微软 Azure → LibreTranslate → MyMemory** 依次接力，某家没配或报错自动换下一家；查单词时一词多义一次列全，整句按句精准匹配，任意两门语言都能互译。设置里还有「优先使用离线词典」开关（标注**不推荐**）与断网时的明确提示。
- **5482 段本地语音（约 38 MB）**：桌面版内嵌、移动端独立 mp3，不联网也能跟读；内置日语五十音图、中文拼音表、英语 IPA 音标表、字母表四套工具。
- **74 种界面语言**：312 条界面文案 × 74 种语言翻译（新增 30 门语言先走英文底稿），母语与界面语言自由切换。
- **界面优化**：设置 · 个性化 增加图标预览卡；选语言页卡片副标题固定单行、不再被挤成两行，新增的 30 门语言带「新」标记；设计稿见 [语伴 3.1 UI 优化稿（腾讯 Ardot）](https://ardot.tencent.com/file/761200296542767)。
- **外观与无障碍**：浅色 / 深色 / 跟随系统三档主题，5 套背景，多档字号，霞鹜文楷等 4 套中文字体子集 + 藏 / 彝 / 蒙 / 新傣仂 4 套少数字体；3.1 修订起**应用图标拆成两个独立选项** —— ①「图标文字（母语）」：让「语伴」用 11 种文字写法出现在图标上，白字不跟颜色变；②「图标主题色」：47 种语言渐变任选，默认品牌紫，换色时外面的图标（favicon / 桌面图标）与应用内主色（按钮、进度、选中态、浅底）一起联动。Android 端通过原生 `YubanIcon` 桥切换 `activity-alias`，桌面/任务栏图标会真实跟着变；设置页顶部新增「当前外部图标预览卡」，选之前就能看到效果。
- **数据留在本地**：学习进度存 `localStorage`（桌面端落在独立的浏览器配置目录），支持导出 / 导入存档码跨设备迁移；在线翻译的密钥也只存本机。安装、覆盖升级、卸载都不会碰到学习数据。

## 📦 下载安装

所有可执行产物都放在 [**Releases**](https://gitee.com/wlc_flies/yuban/releases)，不占用 Git 历史；完整更新内容见 [CHANGELOG.md](CHANGELOG.md)。

| 版本 | 平台 | 下载入口 |
| :--- | :--- | :--- |
| **v3.1（当前最新）** | Windows 10/11 · Android 7.0+ | [前往 v3.1 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v3.1) |
| v2.2 | Windows 10/11 · Android 7.0+ | [前往 v2.2 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v2.2) |
| v2.1 | Windows 10/11 · Android 7.0+ | [前往 v2.1 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v2.1) |
| v2.0 | Android 7.0+ | [前往 v2.0 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v2.0) |

**怎么选**

- **Windows 新手**：下载 `语伴-3.1-安装包.exe`，双击按向导安装（免管理员权限，可选创建桌面快捷方式）。
- **Windows 免安装**：下载 `语伴-从零到会.exe`，放哪都能双击运行；`管理员版 / 管理员破解版` 是全解锁调试版，存档独立（`.yuban-admin`）。
- **Android**：下载 `语伴-3.1.apk` 直接安装；与 2.x / 3.0 同签名，覆盖安装自动保留进度（鸿蒙 4.x 及以下同样可装）。
- 每个附件的 SHA-256 校验值都写在对应发行版的说明里。

> 更早的 v1.0 – v1.4 是最初一天的连续迭代（9 → 21 门语言、APK `versionCode 1–5`）。当时还没有 Windows 安装包（安装向导从 v2.1 才提供），只有免安装单文件 EXE 和 APK。v1.2 / v1.3 / v1.4 的 APK 已找回并归档，其 Windows EXE 与 v1.0 / v1.1 的产物未能找回；版本要点见 [CHANGELOG.md](CHANGELOG.md)、归档文件见各版本发行版。

## 💬 用户反馈（评论区）

用过语伴的话，欢迎留一句评价。**这个仓库的 Issue 就是评论区**：用 Gitee 账号（微信 / QQ 都能登录）就能发言，不用另外注册，也不用发邮件。

| 想做什么 | 去哪 |
| :--- | :--- |
| ⭐ **写评价 / 打分 / 提建议** | [新建「使用体验 / 评价」](https://gitee.com/wlc_flies/yuban/issues/new?template=feedback.md)（模板会自动带上打分、版本、使用感受） |
| 🐞 **报告问题（报错、闪退、翻译或发音不对）** | [新建「问题反馈」](https://gitee.com/wlc_flies/yuban/issues/new?template=bug.md) |
| 📖 **看看别人怎么说** | [全部 Issue](https://gitee.com/wlc_flies/yuban/issues) —— 也可以在别人的帖子里直接回复补充 |

> 反馈前建议先看 [CHANGELOG.md](CHANGELOG.md) 或在 [Releases](https://gitee.com/wlc_flies/yuban/releases) 确认自己用的是最新版，避免重复提到已经修好的问题。

## 🎬 宣传视频

[![语伴 3.1 宣传片](docs/media/promo-cover-3.1.jpg)](docs/media/yuban-3.1-promo.mp4)

> 点击封面观看 [语伴 3.1 宣传片 · 3.0 + 3.1 融合版](docs/media/yuban-3.1-promo.mp4)（2 分 30 秒 · 1080p 原片在 Releases 附件里 · 全部画面取自 3.1 真实界面截屏与操作录屏）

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

## 🚀 快速开始

### 环境要求

- Python 3.10+（运行 `build_app.py` 生成网页只需标准库）
- 现代 Chromium 内核浏览器（Chrome / Edge）
- 可选：`edge-tts`、`miniaudio`、`lameenc`（重新生成语音时需要）
- 可选：`pyinstaller`（Windows 打包）、NSIS（制作安装包）、Node.js 18+ 与 JDK 21（Android / iOS）

> 仓库只提交**源码与素材**：生成的 `language-learning.html`、`audio_small/`、`audio_data.json`、`fonts/slices/` 等都在 `.gitignore` 中，可按下面步骤一键重建。

### 1. 生成并运行桌面版（零安装体验）

```bash
# ① 下载字体切片（访问 Google Fonts，需联网）
python make_fonts.py

# ② 生成 5482 段语音（需联网调用 Edge TTS；已有 audio_data.json 可跳过）
pip install edge-tts miniaudio lameenc
python gen_audio.py

# ③ 构建自包含 HTML（约 87 MB）
python build_app.py            # → language-learning.html
# python build_app.py --admin  # → 管理员 / 全解锁版，用于调试课程
```

双击 `language-learning.html`，或用 `python main.py` 以 Chrome/Edge 独立窗口启动。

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

> 仓库**不包含任何签名密钥**。请使用自己的 keystore 并妥善保管，否则无法覆盖升级。

### 4. iOS 与 HarmonyOS

- **iOS**：`mobile/ios/` 为 Capacitor Xcode 工程；在 macOS 上 `npm install && npx cap sync ios`，再用 Xcode Archive。详见 [docs/发布-iOS.md](docs/发布-iOS.md)。
- **HarmonyOS NEXT**：`harmony/` 为 ArkTS Web 壳工程；先 `python scripts/sync_harmony.py` 同步网页资源，再用 DevEco Studio 编译签名。详见 [docs/发布-鸿蒙.md](docs/发布-鸿蒙.md)。
- **鸿蒙 4.x 及以下**：可直接安装 Android APK。

## 🗂 项目结构

```
.
├── app_template.html        # 单页应用模板：界面 / 逻辑 / 样式（约 2470 行）
├── build_app.py             # 构建脚本：注入课程、音频、文案、字体 → 自包含 HTML
├── curriculum.py            # 课程骨架与音频任务
├── units_ext.py / side_courses.py / activity_ext.py / grammar_ladder.py
│   new_langs.py / world_langs.py / lang_names.py / v3_langs.py
│   v31_langs.py / v31_data_a.py / v31_data_b.py / v31_data_c.py
│                            # 80 门语言的课程内容、语法阶梯、活动课与语言元数据
├── i18n_data.py / i18n_fr_ru.py / i18n_th_eo.py / i18n_more.py
│   i18n_v2.py / i18n_v21.py # 74 种界面语言文案（每种 312 条）
├── translate_data.py        # 离线词典（近 7000 条课程语料词条）
├── tools_data.py            # 五十音 / 拼音 / IPA / 字母表数据
├── gen_audio.py             # Edge TTS 批量生成 + 压缩 5482 段语音
├── make_fonts.py            # 下载并切片开源中文字体
├── make_pinyin.py / make_ico.py / icon_tool.py
├── main.py                  # Windows 启动器（Chrome/Edge --app 独立窗口）
├── make_installer.py        # NSIS 安装包脚本（正式版 / 管理版）
├── fonts/  backgrounds/     # 字体与界面背景素材
├── mobile/                  # Capacitor 工程（Android / iOS；Android 启动器图标别名由 tools/gen_android_icons.js 生成）
├── harmony/                 # HarmonyOS NEXT ArkTS 工程
├── scripts/                 # 鸿蒙资源同步、软著材料生成等工具
├── tools/                   # 图标生成、Gitee 发布等脚本（gen_android_icons.js / publish_gitee.py）
├── docs/                    # 多端发布指南与宣传素材
├── LICENSE                  # MIT
└── README.md
```

## 🧠 技术架构

- **零依赖单文件**：`build_app.py` 将课程数据、界面文案、音频（base64）、字体子集与背景图全部注入 `app_template.html`，产物是一个约 87 MB 的 `language-learning.html`，双击即用、无需服务器。
- **多端同源**：`--mobile` 模式把音频导出为独立 mp3 并输出到 `mobile/www/`；Android 用 Capacitor 7 包装，iOS 用 WKWebView，鸿蒙用 ArkWeb 组件，业务代码零改动。
- **翻译链路**：`trDo()` 按 词典直译 → 反向词典 → 在线服务（百度 → Azure → LibreTranslate → MyMemory，逐家 `step()` 尝试、记录首条失败原因并提示）→ 释义兜底 依次尝试；百度走 JSONP（其接口无 CORS），Azure / LibreTranslate / MyMemory 走 `fetch`。离线优先开关打开时只查内置词典；`navigator.onLine` 为假时直接切离线词典并在界面说明。
- **离线优先**：无网络时课程、卡片、发音、五十音 / 拼音 / 音标工具均可使用；仅「在线翻译」需要联网，且只发送用户主动输入的待译文本。
- **应用图标**：`iconDataURL(lang,color,size)` 用 canvas 现画渐变圆角方块 + 白色文字（文字取自 `LOGOS`，自动缩字号适配），`applyAccent()` 把所选主题色写进 `--primary / --primary2 / --grad2 / --soft` 让应用内主色联动。桌面端写入 `<link rel="icon">` 与 `apple-touch-icon`；Android 端 `MainActivity` 注入 `YubanIcon` 原生桥，`setIcon(lang,color)` 通过 `PackageManager.setComponentEnabledSetting` 在 528 个启动器 `activity-alias`（11 种文字 × 48 种颜色）之间切换，图标资源由 `tools/gen_android_icons.js` 用无头 Chrome 渲染（字形与应用内一致）。

## 🔐 数据与隐私

- 所有学习进度仅保存在本机（`localStorage` / `%USERPROFILE%\.yuban\browser`），不上传任何服务器。
- 在线翻译仅将你主动输入并点击翻译的文本发送给你配置的翻译服务（百度 / Azure / LibreTranslate / MyMemory）；一个都不配时只走免费的 MyMemory，或打开「优先使用离线词典」完全不出网。
- 各服务的 AppID / 密钥 / 区域 / 自建地址只存在本机 `localStorage`，不写入导出存档、不发送到其他地方。
- 仓库不包含任何密钥、签名证书、用户数据或统计 SDK。

## 🙏 致谢

- 字体：Noto Serif Tibetan、Noto Sans Yi、Noto Sans Mongolian、Noto Sans New Tai Lue、霞鹜文楷等，均遵循各自原始开源许可（SIL OFL 等），本项目仅内嵌按需子集；如涉及版权问题请联系删除。
- 在线翻译：MyMemory 公共翻译接口、百度翻译开放平台、微软 Azure AI Translator、LibreTranslate。
- 语音合成：Edge TTS。

## 📄 License

[MIT](LICENSE) © 2026 WLC671

---

<details>
<summary><b>English</b></summary>

**Yuban (LingoPal)** is an offline-first language learning app that packs **80 language courses** (including 7 Chinese dialects and Braille), **74 UI languages**, **5,482 pronunciation clips**, and a **~7,000-entry offline dictionary** into a single self-contained HTML file, with a multi-provider translation stack (Baidu / Azure / LibreTranslate / MyMemory). v3.1 splits the app icon into two independent choices — icon text (native script) and theme colour (47 language gradients that also re-theme the in-app accent), with real Android launcher-icon switching via activity-alias. It ships as a Windows desktop app (PyInstaller + NSIS installer), Android APK (Capacitor 7), with iOS and HarmonyOS NEXT project skeletons. Progress is stored locally and can be exported/imported as a save code. Built with pure Python standard library for the web bundle; no runtime dependencies. Licensed under MIT.

</details>
