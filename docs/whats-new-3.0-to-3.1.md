# Yuban: from 3.0 to 3.1

> **3.0** shipped on 2026-12-20. **3.1** first shipped on 2026-12-21, then went through several rounds of fixes on 12-23 and 12-26 (Revision 1 through 7).
> Every line below is tagged so you can tell which release it belongs to: **`[3.0]`** is 3.0 only, **`[3.1]`** / **`[3.1 rev N]`** is 3.1 only. Untagged text is background.

---

## Part 1 — What 3.0 brought (2026-12-20)

Everything in this part is **`[3.0]`**.

### 50 languages: seven Chinese dialects + Braille

- `[3.0]` Seven Chinese dialects joined as full courses: **Shanghainese, Sichuanese, Hokkien, Hakka, Teochew, Wenzhounese and Nantong**. **Braille** joined as an activity course (UEB letters, digits, punctuation, common words). That took the catalog from 42 to 50 languages.
- `[3.0]` Dialects are written in Chinese characters, with a "pseudo-pronunciation" romanization and Mandarin homophone hints, read aloud by a Mandarin voice — you can start speaking from the first card. Placeholder levels are gone.
- `[3.0]` Braille is shown in Unicode braille, each cell labelled with its dot numbers and reading, so both sighted and visually impaired learners can read and listen.
- `[3.0]` Course volume reached **11,016 levels / 88,128 cards** (20 units × 16 lessons per language).

### Audio and interface

- `[3.0]` Offline audio grew to **5,482 clips (37.9 MB)**.
- `[3.0]` Interface languages: **44**, with **304 strings** each.

### Translation

- `[3.0]` Looking up a word lists **every sense at once**; a whole sentence is matched **as a sentence** instead of being translated word by word; any two languages can be translated in either direction.
- `[3.0]` The bundled offline dictionary grew to **nearly 7,000 entries** taken from course material.

---

## Part 2 — What 3.1 brought (from 2026-12-21, plus revisions up to 12-26)

Everything in this part is **`[3.1]`** or **`[3.1 rev N]`**.

### Languages and content

- `[3.1]` **30 more languages**: Icelandic, Faroese, Welsh, Irish, Scottish Gaelic, Basque, Catalan, Galician, Slovenian, Lithuanian, Latvian, Estonian, Finnish, Hungarian, Maltese, Kazakh, Kyrgyz, Tajik, Lao, Khmer, Burmese, Sinhala, Nepali, Dzongkha, Somali, Zulu, Xhosa, Navajo, Aymara and Māori. The catalog now holds **80 languages, 16,056 levels, 128,448 cards**; interface: 74 languages × 312 strings.
- `[3.1 rev 5]` The two advanced Chinese tiers became **128 distinct Classical Chinese texts** (《夸父逐日》, 《滥竽充数》, 《陈情表》, 《阿房宫赋》, 《游褒禅山记》, 《隆中对》 and more): read the whole passage first (modern translation can be expanded), then study 8 character/word cards. Cards and quizzes are defined in Chinese only.
- `[3.1 rev 5]` A new **Science · Mathematics** section between formal languages and activity languages: grades 1–12 following the PEP textbook sequence, 8 levels × 8 questions per grade — **96 levels, 768 questions**, each with a worked solution, plus a grade-selection page.
- `[3.1 rev 5]` Cantonese, the seven dialects and Ainu are now voiced by a **Korean neural voice** (`ko-KR-SunHiNeural`); 876 clips were regenerated. The target-language page notes that more dialects will follow. Totals: **81 courses (80 languages + Mathematics), 16,152 levels, 129,216 cards**; interface: 74 languages × 326 strings.
- `[3.1 rev 5]` **13 writing-system fonts** (Devanagari, Bengali, Gujarati, Tamil, Sinhala, Thai, Lao, Khmer, Myanmar, Ethiopic, Arabic, Braille/symbols, Cyrillic) are embedded globally, so text renders correctly whatever your native or interface language. Offline dictionary: **9,662 entries**.

### Yuban Translate

- `[3.1]` Translation is no longer a single service: it tries **Baidu → Microsoft Azure → LibreTranslate → MyMemory** in order, skipping any that is unconfigured or failing, and says in the result which one did not work.
- `[3.1]` A new **"Prefer offline dictionary"** switch (marked "not recommended"), plus an explicit notice when you are offline ("no connection — temporarily switched to the offline dictionary") that clears once the network returns.
- `[3.1 rev 2]` Waiting several seconds with no API configured was fixed by short-circuiting to the offline dictionary. **This was later reverted — see the next line.**
- `[3.1 rev 7]` That shortcut made words and sentences outside the dictionary (especially into Japanese, German and other non-Chinese/English targets) come back empty. The original 3.1 chain is restored: dictionary miss → online services (Baidu → Azure → LibreTranslate → MyMemory as the free fallback), with the MyMemory timeout widened from 3 s to 9 s.

### App icon — from "recolour" to "really changes the desktop icon"

- `[3.1]` Settings → Personalization gains an **App icon** section: pick a themed icon from 50 languages; window, taskbar and favicon all follow.
- `[3.1 rev 1]` The icon splits into **two independent options**: **icon text (native form)** and **icon colour**. The text stays white; there are **48 palettes** (brand purple + 47 language gradients); the in-app accent follows the colour, brightened 22% in dark mode.
- `[3.1 rev 1]` Android gets a `YubanIcon` native bridge and **528 `activity-alias` entries** (11 texts × 48 palettes) so the launcher icon really switches.
- `[3.1 rev 2]` External icons (taskbar, desktop, favicon, preview) show **only the first character** ("语" not "语伴", "ゴ" not "ゴバン"); `icon.ico` extended to nine sizes; the Windows build now updates the desktop/Start-menu shortcut icon at launch.
- `[3.1 rev 3]` Fixed a white fringe at the rounded corners (highlight masked by the rounded shape, premultiplied alpha); 6% padding around the glyph; desktop icon updates **immediately** without a restart; favicon ships as native 16/32/48/64.
- `[3.1 rev 4]` Shortcut icons now truly follow the theme colour; the top-left brand badge follows it too; icon text candidates grow from 11 to **83** (every language's own writing).
- `[3.1 rev 6]` Corner radius rounded from 0.235 to **0.36** across the UI, Windows icons, `icon.ico` / `icon256.png` and Android launcher resources (527 adaptive XML + 527 PNG + 55 foregrounds + 47 backgrounds, 528 aliases kept in sync).

### Promo film

- `[3.1]` A 2:30 "3.0 + 3.1 combined" promo at 1080p (about 8.5 MB).
- `[3.1 rev 6]` Rebuilt from scratch as **2560×1440 (2K) · 30 fps · 150 s**: 4,500 frames rendered individually, H.264 High@5.1 + AAC 192k, 62.3 MB, new cover taken from the final frame. All footage comes from the 3.1 UI recaptured at 2× pixel density; 15 scenes; the icon scene runs **83 text variants (1.0 s → 0.04 s gaps, background unchanged) → 48 palettes (1.2 s → 0.065 s gaps, aurora recolours in sync) → Windows taskbar and Android home screen → the rounded corner**, scored with an original D-major 100 BPM track and 83 + 48 rising click sounds. Subtitles only.

### Fixes in `[3.1 rev 7]`

- `[3.1 rev 7]` Translate returning nothing (see above); the language card subtitle showing "Japanese" instead of "日语" when the native language is Chinese (`uiBase()` fix); the top-bar "Dark" button disappearing after one click (now toggles light ↔ dark directly and always stays visible).
- `[3.1 rev 7]` All builds re-packaged — three HTML targets, Windows EXE/installer, Android APK — still version 3.1 / `versionCode 15`.

---

## At a glance

| | 3.0 (12-20) | 3.1 (12-21 onward, incl. revisions) |
| :--- | :--- | :--- |
| Languages | **50** (42 + 7 dialects + Braille) | **80** (+30); with Mathematics = **81 courses** |
| Levels / cards | 11,016 / 88,128 | 16,152 / 129,216 |
| Offline audio | 5,482 clips (37.9 MB) | same 5,482; 876 re-voiced with a Korean neural voice |
| Interface | 44 languages × 304 strings | 74 languages × 326 strings |
| Translation | sentence match, all senses, ~7,000 entries; one free online fallback | Baidu → Azure → LibreTranslate → MyMemory relay + offline-first switch + offline notice; 9,662 entries; rev 7 restores the fallback with a 9 s timeout |
| App icon | default "语伴" icon | 83 texts + 48 palettes; 528 Android aliases; dynamic Windows icon; 0.36 rounded corners |
| Advanced Chinese | original corpus, 2 tiers | 128 Classical Chinese texts, read-then-cards, Chinese-only glosses |
| Science | — | Mathematics, grades 1–12, 96 levels, 768 questions (PEP sequence) |
| Fonts | 4 Chinese + Tibetan/Yi/Mongolian/New Tai Lue | plus 13 writing-system fonts embedded globally |
| Promo film | 1080p (local archive, 30.5 MB) | rev 6: 2K, 150 s, original score (62.3 MB) |

> Archive note: 3.0 builds were never published as a GitHub Release. Local copies remain at `dist/语伴-3.0-安装包.exe`, `dist/语伴-管理员版-3.0-安装包.exe`, `dist-android/语伴-3.0.apk` and `release/宣传素材/`. The 3.0 source is not in Git history — the first public commit already carries 3.1 code — so 3.0's portable edition cannot be rebuilt. Use 3.1 going forward.
