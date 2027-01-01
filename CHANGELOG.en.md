# Changelog (English)

> Installers and APKs live in the [GitHub Releases](https://github.com/WLC671/yuban/releases) (English notes) and [Gitee Releases](https://gitee.com/wlc_flies/yuban/releases) (Chinese notes) — they are never committed to Git history.
> Versions before 3.4 are documented in the Chinese [CHANGELOG.md](CHANGELOG.md).
>
> Product names: **百语匣** (Chinese) · **Yubox** (English) · **ビャクゴヾウ** (Japanese). Versions up to v3.1 used the former name **语伴 / Yuban**; only historical archives keep it.
>
> Repo convention: **GitHub release notes are written in English; Gitee release notes in Chinese** (`tools/publish_github.py` reads this file, `tools/publish_gitee.py` reads `CHANGELOG.md`).

## v3.4 — History map rebuilt · faster startup · pronunciation & translation fixes (2027-01-01)

**History map (new tab in Tools, Xia dynasty through 2027)**

- New **History map** tab in Tools: **22 periods** from the **Xia** dynasty to the present day (Xia / Shang / Western Zhou / Spring and Autumn / Warring States / Qin / Western Han / Eastern Han / Three Kingdoms / Western Jin / Eastern Jin & Sixteen Kingdoms / Northern & Southern dynasties / Sui / Tang / Five Dynasties & Ten Kingdoms / Northern Song / Southern Song / Yuan / Ming / Qing / Republic of China / People's Republic of China). Drag the timeline, tap a period band, or press ▶ to auto-play (2.2 s per period).
- Territory is painted cell by cell over **441 prefecture-level units** (Taiwan, Hong Kong and Macao included): **each regime gets its own colour, filled opaquely, with an opaque border in the same hue** — thick border stroke first, then fill, so the regime drawn later covers the earlier stroke; every border segment shows the colour of the regime on top. No translucent see-through, no seams, and no single "China is always blue"; the theme-colour principle is kept (the present-day PRC remains theme violet-blue).
- **Neighbouring regimes are drawn as well**: `pol` distinguishes four roles — main regime / rival regime / vassal or loose-control / neighbour or tribe — covering Xiongnu, Xianbei, Tibetans, Uyghurs, Khitans, Jurchens, Goguryeo, Japan, Korea, Vietnam, India and Southeast Asian states through the eras, each coloured by role and listed in the sidebar (role tag + one-line note). Foreign land is coloured per country along `ne_50m_admin_0_countries` borders.
- **Changing shores and rivers**: rivers, lakes and ancient coastlines are switched on or off by each period's representative year — the successive Yellow River courses (Yu Gong course / Wang Jing course / Northern Song north-flow / the 1194 capture of the Huai / present course), Yunmeng Marsh (gone by 317), Juye Marsh (1280), Hongze Lake (formed 1080), Weishan Lake, Liangshan Marsh, the old Yellow River delta (land after 1855), the old Yangtze and Pearl River mouths, Taijiang (silted up after 1823) and more appear and vanish with the era. Present-day landforms are layered over the regime colours as a **hillshade** (light and dark base maps plus a shadow layer, generated from public elevation data).
- Labels avoid collisions automatically: regime name → capital (red ring) → tribe → mountain/river labels → ordinary towns; when space runs out they shrink in steps or move around their anchor instead of piling up. Light and dark themes each carry their own hillshade and water colours; narrow screens (≤ 860 px) switch to a stacked layout.
- Fully offline SVG (data embedded in the single HTML file) and **completely silent**; the sidebar lists capitals, key events and the full regime / tribe list. Data pipeline: `history_data.py` (22 periods), `gen_cities.py` (441 units), `gen_hydro.py` (rivers, lakes, ancient coastlines), `gen_relief.py` (hillshade), `gen_world_map.py` (world borders).

**Faster startup**

- The multi-megabyte pronunciation audio table is no longer a JS literal: it is now `<script type="application/json" id="audioPayload">`. Startup parses only `map / base`; the full table is `JSON.parse`d once on the first pronunciation. Launch is noticeably faster.

**Pronunciation and translation fixes**

- **Silent where silence is due**: only language courses with a spoken component may produce sound; science, coding and Classical Chinese are never read aloud, and cards without a play button are never auto-read.
- **Letter cards read by phoneme**: initials, finals and letter cards use their phonetic readings (b reads "bo", not /biː/) instead of letter names.
- **Single-number words are written directly in the target language** (e.g. four → 넷 / four) instead of being machine-translated into digits.
- **Mongolian translations are transliterated into traditional Mongolian script** (Hudum); Cyrillic returned by translation services is converted letter by letter, so scripts are never mixed.
- **MyMemory error messages are filtered out** and never inserted into the result box as if they were translations.
- **Pinyin chart clean-up**: only valid Mandarin syllables (initial + legal final) are kept; oddities such as `tunwa` from `kMandarin` no longer enter the table.
- The top-bar brand consistently reads 百语匣 / 百語匣 instead of reverting to the old name for some interface languages.

**Installers (Windows and Android released together, feature-identical)**

- **Windows**: `百语匣-3.4-安装包.exe` / `百语匣-管理员版-3.4-安装包.exe` (NSIS, per-user install, no admin rights needed) plus the portable single files `百语匣-从零到会.exe` / `百语匣-管理员破解版.exe`. On upgrade the installer **takes over the legacy "语伴" shortcuts**: desktop `语伴.lnk`, `语伴 · 管理员版.lnk` and the old Start-menu folder are removed and recreated as 百语匣, and cleaned up on uninstall, so no dead icons remain.
- **Android**: `百语匣-3.4.apk` (versionCode 18 / versionName 3.4, same signing certificate as 3.0; in-place update keeps your data). **Feature parity with Windows**: both platforms are built from the same `app_template.html`; after stripping the audio payload the page skeletons are byte-identical and every data block (courses, languages, UI strings, tools, the 22 history periods, 441 units, rivers/lakes, hillshade, world borders) hashes the same. Touch-dragging the timeline, tapping period bands, ▶ auto-play and the dark theme were all verified at phone width. Android makes only two platform-conventional substitutions: the 5,482 pronunciation clips and the theme song ship as separate files under `assets/public/audio/` (kept out of the HTML for faster first parse), and icon switching goes through the native `YubanIcon` bridge (the counterpart of the Windows shortcut ICO).
- The APK's `assets/public/index.html` SHA-256 matches `mobile/www/index.html`; signature schemes v1 / v2 / v3 all verify; certificate SHA-256 `f2c78d95…a612c7`.

### Assets

GitHub asset names accept ASCII only, so they use the English product name `Yubox`; the original file names and what each one is are listed below.

| GitHub asset | Original file | Platform |
| --- | --- | --- |
| `Yubox-3.4-Setup.exe` | 百语匣-3.4-安装包.exe | Windows 10/11 x64 — NSIS installer, per-user |
| `Yubox-Admin-3.4-Setup.exe` | 百语匣-管理员版-3.4-安装包.exe | Windows 10/11 x64 — admin (unlocked) NSIS installer |
| `Yubox-3.4-Portable.exe` | 百语匣-从零到会.exe | Windows 10/11 x64 — portable single file |
| `Yubox-Admin-3.4-Portable.exe` | 百语匣-管理员破解版.exe | Windows 10/11 x64 — admin (unlocked) portable single file |
| `Yubox-3.4.apk` | 百语匣-3.4.apk | Android 7.0+ — versionCode 18 / versionName 3.4 |
