<div align="center">
  <img src="icon256.png" width="112" alt="语伴 Yuban">
  <h1>语伴 · Yuban</h1>
  <p><strong>从零到会 —— 一个装进单文件 HTML 的 42 语言学习应用</strong></p>
  <p>
    <img src="docs/media/badges/version.svg" alt="Version 2.2" height="26">
    <img src="docs/media/badges/license.svg" alt="MIT License" height="26">
    <img src="docs/media/badges/langs.svg" alt="42 Languages" height="26">
    <img src="docs/media/badges/audio.svg" alt="5002 Audio Clips" height="26">
    <img src="docs/media/badges/offline.svg" alt="Offline First" height="26">
  </p>
</div>

> **语伴**是一款**离线优先**的多语言学习应用：课程、文案、发音与字体全部打包进一个可自包含运行的 HTML；Windows、Android、iOS、HarmonyOS 都只是它的「外壳」。
>
> 💬 **用过就来评论区说两句** → [写评价 / 看评价](https://gitee.com/wlc_flies/yuban/issues)

![语伴 2.2 课程地图](docs/media/desktop-map.jpg)

## ✨ 功能亮点

- **42 门语言课程**：英语、日语、韩语、法语、德语、西班牙语、俄语、泰语、越南语、阿拉伯语、波斯语、泰米尔语、孟加拉语、乌尔都语、印尼语、菲律宾语、斯瓦希里语、阿姆哈拉语、克丘亚语……以及藏语、维吾尔语、蒙古语、壮语、彝语、土家语、阿伊努语、夏威夷语、世界语等少数与濒危语言。
- **从零到会的阶梯**：按 CEFR 分为 6 个主阶段（A1 初学 → C2 大师），再加 2 档深研；全库共 **9672 关、77376 个学习卡位**，每门语言 112–480 关不等。
- **卡片式学习 + 测验闭环**：每关一组学习卡片（语法 / 句型 / 短语），点喇叭听标准发音，学完进入小测验（看词选义、看义选词、词序重组）；答错自动进错题本，复习只抽错过的词。
- **语伴翻译（2.2 精准版）**：四级链路 —— 离线词典直译 → 反向词典 → 在线翻译（MyMemory）→ 释义兜底。整条精确匹配，修复了「teenager → 字母 A」等误译；支持 42 种语言双向互译。
- **5002 段本地语音（约 35 MB）**：桌面版内嵌、移动端独立 mp3，不联网也能跟读；内置日语五十音图、中文拼音表、英语 IPA 音标表、字母表四套工具。
- **42 种界面语言**：273 条界面文案 × 42 种语言完整翻译，母语与界面语言自由切换。
- **外观与无障碍**：浅色 / 深色 / 跟随系统三档主题，5 套背景，多档字号，霞鹜文楷等 4 套中文字体子集 + 藏 / 彝 / 蒙 / 新傣仂 4 套少数字体。
- **数据留在本地**：学习进度存 `localStorage`（桌面端落在独立的浏览器配置目录），支持导出 / 导入存档码跨设备迁移；安装、覆盖升级、卸载都不会碰到学习数据。

## 📦 下载安装

所有可执行产物都放在 [**Releases**](https://gitee.com/wlc_flies/yuban/releases)，不占用 Git 历史；完整更新内容见 [CHANGELOG.md](CHANGELOG.md)。

| 版本 | 平台 | 下载入口 |
| :--- | :--- | :--- |
| **v2.2（当前最新）** | Windows 10/11 · Android 7.0+ | [前往 v2.2 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v2.2) |
| v2.1 | Windows 10/11 · Android 7.0+ | [前往 v2.1 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v2.1) |
| v2.0 | Android 7.0+ | [前往 v2.0 下载](https://gitee.com/wlc_flies/yuban/releases/tag/v2.0) |

**怎么选**

- **Windows 新手**：下载 `语伴-2.2-安装包.exe`，双击按向导安装（免管理员权限，可选创建桌面快捷方式）。
- **Windows 免安装**：下载 `语伴-从零到会.exe`，放哪都能双击运行；`管理员版 / 管理员破解版` 是全解锁调试版，存档独立（`.yuban-admin`）。
- **Android**：下载 `语伴-2.2.apk` 直接安装；与旧版同签名，覆盖安装自动保留进度（鸿蒙 4.x 及以下同样可装）。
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

[![语伴 2.2 宣传片](docs/media/promo-cover.jpg)](docs/media/yuban-2.2-promo.mp4)

> 点击封面观看 [语伴 2.2 宣传片](docs/media/yuban-2.2-promo.mp4)（44.9 秒 · 1080p · 全部画面取自 2.2 真实界面截屏与操作录屏）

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
| **阶段选择**：按 CEFR 找到你的起点 | **母语选择**：42 种界面语言 |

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

# ② 生成 5002 段语音（需联网调用 Edge TTS；已有 audio_data.json 可跳过）
pip install edge-tts miniaudio lameenc
python gen_audio.py

# ③ 构建自包含 HTML（约 72 MB）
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
python build_app.py --mobile   # 生成 mobile/www/（index.html + 5002 个 mp3）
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
├── app_template.html        # 单页应用模板：界面 / 逻辑 / 样式（约 1900 行）
├── build_app.py             # 构建脚本：注入课程、音频、文案、字体 → 自包含 HTML
├── curriculum.py            # 课程骨架与音频任务
├── units_ext.py / side_courses.py / activity_ext.py / grammar_ladder.py
│   new_langs.py / world_langs.py / lang_names.py
│                            # 42 门语言的课程内容、语法阶梯、活动课与语言元数据
├── i18n_data.py / i18n_fr_ru.py / i18n_th_eo.py / i18n_more.py
│   i18n_v2.py / i18n_v21.py # 42 种界面语言文案（每种 273 条）
├── translate_data.py        # 离线词典（6447 条）
├── tools_data.py            # 五十音 / 拼音 / IPA / 字母表数据
├── gen_audio.py             # Edge TTS 批量生成 + 压缩 5002 段语音
├── make_fonts.py            # 下载并切片开源中文字体
├── make_pinyin.py / make_ico.py / icon_tool.py
├── main.py                  # Windows 启动器（Chrome/Edge --app 独立窗口）
├── make_installer.py        # NSIS 安装包脚本（正式版 / 管理版）
├── fonts/  backgrounds/     # 字体与界面背景素材
├── mobile/                  # Capacitor 工程（Android / iOS）
├── harmony/                 # HarmonyOS NEXT ArkTS 工程
├── scripts/                 # 鸿蒙资源同步、软著材料生成等工具
├── docs/                    # 多端发布指南与宣传素材
├── LICENSE                  # MIT
└── README.md
```

## 🧠 技术架构

- **零依赖单文件**：`build_app.py` 将课程数据、界面文案、音频（base64）、字体子集与背景图全部注入 `app_template.html`，产物是一个约 72 MB 的 `language-learning.html`，双击即用、无需服务器。
- **多端同源**：`--mobile` 模式把音频导出为独立 mp3 并输出到 `mobile/www/`；Android 用 Capacitor 7 包装，iOS 用 WKWebView，鸿蒙用 ArkWeb 组件，业务代码零改动。
- **翻译链路**：`trDo()` 按 词典直译（仅中/英目标）→ 反向词典 → MyMemory 在线翻译 → 释义兜底 依次尝试；`trOnline()` 只接受与查询完全一致的 `matches`，优先高质量译文，避免子串误匹配。
- **离线优先**：无网络时课程、卡片、发音、五十音 / 拼音 / 音标工具均可使用；仅「在线翻译」需要联网，且只发送用户主动输入的待译文本。
- **版本 2.2 修复**：手机端选择语言失效、电脑端翻译只输入无输出、`teenager` 被误译为「字母 A」、覆盖安装时报「无法打开要写入的文件」，以及阶段进度、深色主题细节等问题。

## 🔐 数据与隐私

- 所有学习进度仅保存在本机（`localStorage` / `%USERPROFILE%\.yuban\browser`），不上传任何服务器。
- 在线翻译仅将你输入并点击翻译的文本发送给 MyMemory 公共接口；离线词典模式完全不出网。
- 仓库不包含任何密钥、签名证书、用户数据或统计 SDK。

## 🙏 致谢

- 字体：Noto Serif Tibetan、Noto Sans Yi、Noto Sans Mongolian、Noto Sans New Tai Lue、霞鹜文楷等，均遵循各自原始开源许可（SIL OFL 等），本项目仅内嵌按需子集；如涉及版权问题请联系删除。
- 在线翻译：MyMemory 公共翻译接口。
- 语音合成：Edge TTS。

## 📄 License

[MIT](LICENSE) © 2026 WLC671

---

<details>
<summary><b>English</b></summary>

**Yuban (LingoPal)** is an offline-first language learning app that packs **42 language courses**, **42 UI languages**, **5,002 pronunciation clips**, and a **6,447-entry offline dictionary** into a single self-contained HTML file. It ships as a Windows desktop app (PyInstaller + NSIS installer), Android APK (Capacitor 7), with iOS and HarmonyOS NEXT project skeletons. Progress is stored locally and can be exported/imported as a save code. Built with pure Python standard library for the web bundle; no runtime dependencies. Licensed under MIT.

</details>
