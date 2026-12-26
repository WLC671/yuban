/* 3.1 修订：生成 Android 启动器图标资源 + 别名清单 + IconAliases.java
 *
 * 桌面图标 = 11 种「图标文字（母语）」× 48 种「主题色」（默认品牌紫 + 47 种语言渐变）。
 * 每个组合对应一个 activity-alias（AndroidManifest 的 ICON_ALIASES 区块），
 * 页面调用 window.YubanIcon.setIcon(lang,color) 时由原生端切换别名。
 *
 * 图标字形不走 Windows 字体，而是用无头 Chrome 打开已构建的 language-learning.html，
 * 复用页面内嵌字体和 canvas 画法（iconDataURL / __fg），保证外部图标和设置页预览一模一样。
 *
 * 用法：先 python build_app.py，再 node tools/gen_android_icons.js
 */
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
const RES = path.join(ROOT, 'mobile', 'android', 'app', 'src', 'main', 'res');
const JAVA_DIR = path.join(ROOT, 'mobile', 'android', 'app', 'src', 'main', 'java', 'com', 'yuban', 'lingopal');
const MANIFEST = path.join(ROOT, 'mobile', 'android', 'app', 'src', 'main', 'AndroidManifest.xml');
const PAGE = 'file:///' + ROOT.replace(/\\/g, '/') + '/language-learning.html';
const PORT = 18571;
const CHROME = ['C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(p => fs.existsSync(p));
const DENS = [['mdpi', 108], ['hdpi', 162], ['xhdpi', 216], ['xxhdpi', 324], ['xxxhdpi', 432]];
const PKG = 'com.yuban.lingopal';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const mkdirp = d => fs.mkdirSync(d, { recursive: true });
const put = (p, data) => { mkdirp(path.dirname(p)); fs.writeFileSync(p, data); };

function clean(dir, re) {
  if (!fs.existsSync(dir)) return 0;
  let n = 0;
  for (const f of fs.readdirSync(dir)) if (re.test(f)) { fs.unlinkSync(path.join(dir, f)); n++; }
  return n;
}
const aliasName = (ti, ci) => 'Icon_t' + ti + (ci < 0 ? '_d' : '_c' + ci);
const resName = (ti, ci) => 'ic_l_t' + ti + (ci < 0 ? '_d' : '_c' + ci);

(async () => {
  if (!CHROME) throw new Error('找不到 Chrome');
  if (!fs.existsSync(path.join(ROOT, 'language-learning.html'))) throw new Error('先运行 python build_app.py');
  const prof = path.join(ROOT, '.tmp', 'icon-gen-prof-' + Date.now());
  mkdirp(prof);
  const chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
    '--allow-file-access-from-files', '--force-device-scale-factor=1', '--window-size=1200,800',
    `--remote-debugging-port=${PORT}`, `--user-data-dir=${prof}`, 'about:blank'], { stdio: 'ignore' });
  let up = false;
  for (let i = 0; i < 100; i++) { try { await fetch(`http://127.0.0.1:${PORT}/json/version`); up = true; break; } catch (e) { await sleep(250); } }
  if (!up) throw new Error('chrome not up');
  const page = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0; const pending = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
  await new Promise(r => ws.onopen = r);
  const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, m => res(m.result || m)); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async expr => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails).slice(0, 800));
    return r.result ? r.result.value : undefined;
  };
  await send('Runtime.enable');
  await send('Page.navigate', { url: PAGE });
  for (let i = 0; i < 120; i++) {
    const ok = await ev('typeof iconDataURL==="function" && typeof iconColorList==="function" && typeof ICON_TEXTS!=="undefined"').catch(() => false);
    if (ok) break; await sleep(500);
  }
  await sleep(800);

  const meta = JSON.parse(await ev(`JSON.stringify({
    texts: ICON_TEXTS.slice(),
    textsOf: Object.fromEntries(ICON_TEXTS.map(c => [c, c ? iconTextOf(c) : '语伴'])),
    colors: iconColorList(),
    gradOf: Object.fromEntries(Object.keys(ICON_COLORS).map(k => [k, ICON_COLORS[k].join(',')]))
  })`));
  // Android 桌面只内嵌 11 种文字（× 48 套配色 = 528 个别名；与下列表 / IconAliases 一致）。
  // 3.1 修订 4 把设置里的「图标文字」扩到 83 项后 ICON_TEXTS 变长，这里必须固定取 Android 子集，
  // 其余文字写法在 Android 桌面回退为默认「语伴」，否则会生成 3900+ 个别名。
  const ANDROID_TEXTS = ['', 'en', 'ja', 'ko', 'ru', 'ar', 'th', 'ta', 'bn', 'bo', 'am'];
  const TEXTS = ANDROID_TEXTS.filter(c => Object.prototype.hasOwnProperty.call(meta.textsOf, c));
  if (TEXTS.length !== ANDROID_TEXTS.length) throw new Error('页面缺少 Android 图标文字: ' + ANDROID_TEXTS.filter(c => !TEXTS.includes(c)));
  const COLORS = meta.colors;
  const gradList = COLORS.map(c => meta.gradOf[c]);
  console.log('texts', TEXTS.length, 'colors', COLORS.length);

  // 清理旧生成物
  let removed = 0;
  removed += clean(path.join(RES, 'mipmap-anydpi-v26'), /^ic_l_t/);
  removed += clean(path.join(RES, 'mipmap-xxhdpi'), /^ic_l_t/);
  removed += clean(path.join(RES, 'drawable'), /^ic_bg_[cd]/);
  for (const [d] of DENS) removed += clean(path.join(RES, 'drawable-' + d), /^ic_fg_t/);
  console.log('cleaned', removed);

  /* —— 自适应图标前景：透明底 + 白色文字，画在 108dp 画布的中央安全区里 —— */
  await ev(`window.__fg = function(txt, S){
    txt = Array.from(txt)[0] || txt;   // 图标只显示第一个字符（日语「ゴ」等）
    const c = document.createElement('canvas'); c.width = S; c.height = S;
    const x = c.getContext('2d');
    x.clearRect(0, 0, S, S);
    x.fillStyle = '#ffffff'; x.textAlign = 'center'; x.textBaseline = 'middle';
    const fam = '"Yuban Yi","Yuban Tai Lue","Yuban Tibetan",' + FONT_FALLBACK;
    let fs = S * 0.32;
    x.font = '800 ' + fs + 'px ' + fam;
    const maxW = S * 0.50;
    for (let i = 0; i < 8; i++) {
      const w = x.measureText(txt).width;
      if (w <= maxW || w <= 0) break;
      fs = Math.max(S * 0.10, fs * maxW / w);
      x.font = '800 ' + fs + 'px ' + fam;
    }
    x.fillText(txt, S / 2, S * 0.53);
    return c.toDataURL('image/png');
  }; 1`);
  for (let ti = 0; ti < TEXTS.length; ti++) {
    const txt = meta.textsOf[TEXTS[ti]];
    for (const [d, S] of DENS) {
      const url = await ev(`window.__fg(${JSON.stringify(txt)}, ${S})`);
      put(path.join(RES, 'drawable-' + d, 'ic_fg_t' + ti + '.png'), Buffer.from(url.split(',')[1], 'base64'));
    }
  }
  console.log('foregrounds done', TEXTS.length * DENS.length);

  /* —— 自适应图标背景：默认紫三色渐变 + 47 种语言双色渐变 —— */
  const bgXml = (start, end, center) => `<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient android:angle="315"${center ? ` android:centerColor="${center}"` : ''} android:startColor="${start}" android:endColor="${end}" android:type="linear" />
</shape>
`;
  put(path.join(RES, 'drawable', 'ic_bg_d.xml'), bgXml('#6366F1', '#A855F7', '#8B5CF6'));
  for (let ci = 0; ci < COLORS.length; ci++) {
    const [a, b] = meta.gradOf[COLORS[ci]].split(',');
    put(path.join(RES, 'drawable', 'ic_bg_c' + ci + '.xml'), bgXml(a, b));
  }

  /* —— 每个（文字 × 颜色）组合：自适应图标 XML（API 26+）+ 旧式 PNG（API 23-25） —— */
  const combos = [];
  for (let ti = 0; ti < TEXTS.length; ti++) for (let ci = -1; ci < COLORS.length; ci++) {
    if (ti === 0 && ci < 0) continue; // 默认组合 = IconDefault，沿用原有 ic_launcher
    combos.push([ti, ci]);
  }
  for (const [ti, ci] of combos) {
    const n = resName(ti, ci);
    const xml = `<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/${ci < 0 ? 'ic_bg_d' : 'ic_bg_c' + ci}" />
    <foreground android:drawable="@drawable/ic_fg_t${ti}" />
</adaptive-icon>
`;
    put(path.join(RES, 'mipmap-anydpi-v26', n + '.xml'), xml);
  }
  const CHUNK = 40;
  for (let i = 0; i < combos.length; i += CHUNK) {
    const chunk = combos.slice(i, i + CHUNK);
    const pairs = chunk.map(([ti, ci]) => [TEXTS[ti], ci < 0 ? '' : COLORS[ci]]);
    const urls = JSON.parse(await ev(`JSON.stringify(${JSON.stringify(pairs)}.map(p => iconDataURL(p[0], p[1], 144)))`));
    urls.forEach((u, k) => {
      const [ti, ci] = chunk[k];
      put(path.join(RES, 'mipmap-xxhdpi', resName(ti, ci) + '.png'), Buffer.from(u.split(',')[1], 'base64'));
    });
    process.stdout.write('.');
  }
  console.log('\ncombos', combos.length);

  /* —— AndroidManifest：别名清单 —— */
  const aliasXml = combos.map(([ti, ci]) => {
    const n = resName(ti, ci);
    return `        <activity-alias
            android:name=".${aliasName(ti, ci)}"
            android:enabled="false"
            android:exported="true"
            android:icon="@mipmap/${n}"
            android:roundIcon="@mipmap/${n}"
            android:label="@string/app_name"
            android:targetActivity=".MainActivity">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity-alias>`;
  }).join('\n');
  let mf = fs.readFileSync(MANIFEST, 'utf8');
  const a = mf.indexOf('<!-- ICON_ALIASES:BEGIN'), b = mf.indexOf('<!-- ICON_ALIASES:END -->');
  if (a < 0 || b < 0 || b < a) throw new Error('AndroidManifest 缺少 ICON_ALIASES 标记');
  const lineEnd = mf.indexOf('\n', a);
  mf = mf.slice(0, lineEnd + 1) + aliasXml + '\n        ' + mf.slice(b);
  fs.writeFileSync(MANIFEST, mf);

  /* —— IconAliases.java —— */
  const jstr = s => JSON.stringify(s);
  const codes = Object.keys(meta.gradOf);
  const colorIdx = codes.map(c => { const g = meta.gradOf[c]; const k = gradList.indexOf(g); return k; });
  const java = `package ${PKG};

/**
 * 3.1 修订：图标组合 → 启动器 activity-alias 映射。
 * 由 tools/gen_android_icons.js 自动生成，请勿手改。
 */
final class IconAliases {

    private IconAliases() {}

    static final String PKG = "${PKG}.";
    static final String DEFAULT_ALIAS = PKG + "IconDefault";

    /** 图标文字代码（与页面 ICON_TEXTS 一致，下标即 t 编号） */
    private static final String[] TEXT_CODES = {${TEXTS.map(jstr).join(', ')}};

    /** 语言主题色代码（ICON_COLORS 的全部键）以及对应的渐变编号（-1 = 默认紫） */
    private static final String[] COLOR_CODES = {${codes.map(jstr).join(', ')}};
    private static final int[] COLOR_INDEX = {${colorIdx.join(', ')}};

    static String aliasFor(String lang, String color) {
        int ti = 0;
        if (lang != null && !lang.isEmpty()) {
            for (int i = 0; i < TEXT_CODES.length; i++) {
                if (TEXT_CODES[i].equals(lang)) { ti = i; break; }
            }
        }
        int ci = -1;
        if (color != null && !color.isEmpty()) {
            for (int i = 0; i < COLOR_CODES.length; i++) {
                if (COLOR_CODES[i].equals(color)) { ci = COLOR_INDEX[i]; break; }
            }
        }
        if (ti == 0 && ci < 0) return DEFAULT_ALIAS;
        return PKG + "Icon_t" + ti + (ci < 0 ? "_d" : "_c" + ci);
    }
}
`;
  put(path.join(JAVA_DIR, 'IconAliases.java'), java);
  console.log('java written, colors mapped:', colorIdx.filter(x => x >= 0).length, '/', colorIdx.length);

  ws.close();
  chrome.kill();
  process.exit(0);
})().catch(e => { console.error('FAIL', e); process.exit(1); });
