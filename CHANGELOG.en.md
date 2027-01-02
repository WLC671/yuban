# Changelog (English)

> Installers and APKs live in the [GitHub Releases](https://github.com/WLC671/yubox/releases) (English notes) and [Gitee Releases](https://gitee.com/wlc_flies/yuban/releases) (Chinese notes) — they are never committed to Git history.
> Versions before 3.4 are documented in the Chinese [CHANGELOG.md](CHANGELOG.md).
>
> Product names: **百语匣** (Chinese) · **Yubox** (English) · **ビャクゴヾウ** (Japanese). Versions up to v3.1 used the former name **语伴 / Yuban**; only historical archives keep it.
>
> Repo convention: **GitHub release notes are written in English; Gitee release notes in Chinese** (`tools/publish_github.py` reads this file, `tools/publish_gitee.py` reads `CHANGELOG.md`).

## v3.5 — Hanyin Chinese · unified Korean bank · Ainu phonemic reading · 25 periods with year-by-year scrubbing · localised brand names (2027-01-02, released)

**Hanyin Chinese (Tang-era Middle Chinese, event course)**

- New **Hanyin Chinese** course (`ltc`, `hanyin_data.py`): Tang-dynasty reading pronunciation taught as a living language — 10 event units over 2 stages, **280 levels / 2,240 cards**. Units 1–2 cover the script and sounds (10 representative initials plus 10 rime / tone symbol cards); units 3–10 cover numbers, greetings and politeness, family and friends, food and drink, animals and nature, body and health, common verbs, and phrases and dialogue, 10 entries each.
- Every card carries **traditional Chinese characters** and a **Baxter (1992) Middle Chinese reconstruction** (rising tone `X`, departing tone `H`, entering tone `-p -t -k`); the Sino-Korean reading is kept for reference only. A 90-plus-character lexicon in `hanyin_data.py` derives the reconstruction automatically.
- The reading is settled and in the same class as Korean → the **unified Korean voice bank** (`ko-KR-SunHiNeural`, rate -8%, no pitch shift) is used. New `hanyin_ko.py` turns the Baxter form syllable by syllable into Hangul: voiceless unaspirated → ㅂ/ㄷ/ㄱ, aspirated → ㅍ/ㅌ/ㅋ, voiced → ㅃ/ㄸ/ㄲ, entering-tone codas kept as -p/-t/-k; unit-1 initial cards read the letter character itself (帮 방 / 滂 팡 / 并 뼁 / 明 맹 / 端 돤 / 透 투 / 定 뗑 / 泥 네이 / 来 래 / 见 겐), so all ten initials are distinct instead of collapsing into one sound.
- Added the missing `.badge.ltc / .brand .logo.ltc` gradient (Tang warm brown → vermilion `#92400e → #ea580c`) so the white 「唐」 badge is legible on any background; `ltc` is now in the icon colour table too.

**Tail voice-bank policy (revised 2027-01-02)**

- Only genuinely uncertain tails are touched: Nantong and the other six dialects, Cantonese and Hanyin Chinese have settled readings that follow Korean phonology, so they are **not** uncertain and all use the **unified Korean bank** `ko-KR-SunHiNeural` (-8% / +0Hz) with no bank of their own. The seven dialects and Cantonese were restored to their exact **v3.4 reading texts and audio**; the interim `roman_ko.py` (treating dialect romanisation as pinyin) and the nine per-language banks are removed.
- Only **Ainu**, whose reading differs from Korean, keeps its own bank (`voicebank.py`, "阿伊努语·自设声库 01", fixed rate / pitch). `ain_ko.py` was rewritten to map katakana / romanisation back to Ainu phonemes (5 vowels, /p t k c s h m n r w j/, codas -p -t -k -s -m -n -r) before Hangul — read by Ainu phonology (ト゚ = /tu/ 둡, プ = /pu/ 부, シ = /si/ 시) as Ainu's own language, not as Japanese kana readings.
- **Existing course content is untouched**: apart from the new Hanyin Chinese (100 clips) and the re-recorded Ainu (96 clips), **5,386 clips are byte-identical to the v3.4 release** (`verify_voicebank.py` asserts this; `same_as_34: diff 0 / missing 0`).
- `scripts/verify_voicebank.py` rewritten: bank ownership (only `ain` has its own bank), reading-text policy, missing / duration / loudness, self-set bank F0 stability (207.8 Hz twice), unified Korean bank F0 (231.9 Hz) and v3.4 byte identity; results in `audio_qc.json` (PASS).
- Total clips remain **5,582** (~39 MB embedded in the desktop build; five Braille punctuation cards still have no clip, as since v3.4).

**History map: 25 periods, year by year, polities come and go**

- Added **Chu–Han** (206–203 BCE), **Xin** (9–23 CE) and **Xuanhan** (23–25 CE), for **25 periods** (Western Han → Xin → Xuanhan → Eastern Han). The timeline now covers **2070 BCE – 2027 CE** one year at a time (4,098 positions); dragging, tapping a band or ▶ auto-play all switch year by year, with rivers, lakes and ancient coastlines shown or hidden by year.
- **Polities now come and go with the year**: each polity may carry an existence range `a` / `v`, and one territory may swap rulers by year via `alt` (the Five Dynasties' central dynasties Later Liang → Later Tang → Later Jin → Later Han → Later Zhou; the Southern Dynasties Song → Qi → Liang → Chen and the Northern Dynasties Wei → Eastern/Western Wei → Northern Qi/Zhou). Later Jin (後金) no longer appears before 1616 in the Ming period, Shenyang becomes the capital in 1625, and Western Xia (1038), Jin (1115), Qara Khitai (1124), the Mongols (1206), Manchukuo (1932) and Xuanhan (23) appear or vanish in their founding / fall years — territory fills, labels, cities and the event list are filtered in step (events only list what had happened by that year). Overlapping hand-over years belong to the later period (23 → Xuanhan, 1644 → Qing, 1949 → PRC).
- Coverage check reports 0 gaps across the whole range (the 24 dynasty boundary years overlap by design).

**UI and brand names**

- Brand names are localised across **75 UI languages** (`brand_names.py`): 百语匣 / 百語匣 in Chinese, Yubox in English, ビャクゴヾウ in Japanese, and language-specific coinages elsewhere (e.g. Thai กล่องภาษา, Russian Языкотека, Arabic صندوق اللغات); only English keeps "box". The "· Zero to Fluent" suffix in `appFull` is preserved per language.
- Programming cards on the course picker are compact: two columns per row on desktop with normal-height buttons (~53 px), single column full width on phones (≤640 px).
- UI languages 74 → **75** (404 strings each); courses 88 → **89**, levels 16,320 → **16,600**, cards 130,560 → **132,800**.

**Packaging and release (2027-01-02, released)**

- Windows: `百语匣-3.5-安装包.exe` (70.3 MB), `百语匣-管理员版-3.5-安装包.exe` (70.3 MB, admin/unlocked), `百语匣-3.5-从零到会.exe` (70.5 MB), `百语匣-3.5-管理员破解版.exe` (70.5 MB).
- Android: `百语匣-3.5.apk` (67.2 MB, `versionCode 19` / `versionName 3.5`, same signing certificate as 3.0; in-place upgrade keeps saves).
- **Release scope**: this release ships **installers and the APK only — no portable single files**. GitHub Releases v3.5 (<https://github.com/WLC671/yubox/releases/tag/v3.5>) carries 3 assets: `Yubox-3.5-Setup.exe`, `Yubox-Admin-3.5-Setup.exe` (admin/unlocked installer) and `Yubox-3.5.apk`; the two portable single files (`百语匣-3.5-从零到会.exe`, `百语匣-3.5-管理员破解版.exe`) stay in the local archive `release/发行版产物/` and `SHA256SUMS.txt` only.
- Website: the download section of `website/index.html` now lists exactly these 3 files (Windows main button, admin/unlocked installer link, Android main button) and the SHA-256 fold drops the two portable rows; `website/downloads/` keeps only the 3 files; `website/try/` is the 3.5 mobile build (same hash as `mobile/www/index.html`); the cloud site was rebuilt and redeployed to <https://yuboxlan.app.workbuddy.host/?sharecode=F4XEPIXSV2>.
- All five artefacts remain archived under `release/发行版产物/` and listed in `SHA256SUMS.txt`; the copyright source pack was regenerated.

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
