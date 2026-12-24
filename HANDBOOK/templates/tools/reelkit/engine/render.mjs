// reelkit render engine: headless Chrome pages -> JPEG frames -> ffmpeg, split across workers, joined losslessly.
// Same approach as Lemo-Opuscar core/render/video.mjs (and it borrows that library's playwright-core + browser flags; no installs).
//   node render.mjs video <reel-dir> --out out/video.mp4 [--fps 30] [--workers 3] [--scale 1] [--every 1]
//   node render.mjs still <reel-dir> --t 0,3.5,12 --out <dir> [--prefix s_] [--scale 1] [--q cover=1]
//   node render.mjs boxes <reel-dir> [--hz 8] --out build/boxes.json -> every key box at 8 Hz, on a 1-px canvas (no raster)
//   video --chunks build/chunks.json --cache build/chunks/<res>: renders only chunks whose hash is not cached, then joins all
// Frames go from Chrome (CDP Page.captureScreenshot, optimizeForSpeed) straight into one ffmpeg per chunk; nothing on disk.
// Each chunk is final quality (the mux only copies the picture): x264 --crf 14 --preset faster, yuv420p, BT.709 matrix and tags
// Full builds take PNG frames (lossless, one RGB->BT.709 rounding: +1 dB PSNR over the old JPEG + double x264 path); drafts take
// JPEG (BT.601 full range, converted). GOP = the chunk (max 3 s). --enc vt uses VideoToolbox (faster, 2 dB worse: not default).
// Encode options: --crf N --preset P --enc x264|vt --vbit 16M (vt) --q 95 (JPEG quality of the frames from Chrome)
// The page is runtime/page.html; it reads <reel-dir>/build/resolved.json (written by reelkit.py).
import fs from 'fs'; import path from 'path'; import http from 'http'; import { spawn, execFileSync } from 'child_process';
import { createRequire } from 'module'; import { fileURLToPath } from 'url';
const LEMO = process.env.LEMO_LIB || '/Users/surajpandita/lemo-opuscar';
const { chromium } = createRequire(path.join(LEMO, 'package.json'))('playwright-core');
const KIT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

const args = process.argv.slice(2), mode = args[0], DIR = path.resolve(args[1] || '');
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
if (!['video', 'still', 'boxes'].includes(mode) || !fs.existsSync(path.join(DIR, 'build', 'resolved.json'))) {
  console.error('usage: node render.mjs video|still|boxes <reel-dir> ... (run reelkit.py first: it writes build/resolved.json)'); process.exit(2);
}
const FPS = +opt('--fps', 30), WK = +opt('--workers', 3), SCALE = +opt('--scale', 1), EVERY = +opt('--every', 1), Q = opt('--q', '');
const DRAFT = SCALE < 1, ENC = opt('--enc', 'x264'), CRF = opt('--crf', DRAFT ? '23' : '14'), PRESET = opt('--preset', DRAFT ? 'veryfast' : 'faster');
const JQ = +opt('--jq', DRAFT ? 85 : 95), CAP = opt('--cap', 'cdp'), FRM = opt('--frame', DRAFT ? 'jpeg' : 'png');   // png: lossless frames, one colour conversion
const MEAS = mode === 'boxes', VW = MEAS ? 1 : Math.round(1080 * SCALE), VH = MEAS ? 2 : Math.round(1920 * SCALE);

// ---------------------------------------------------------------- static server: /kit/ -> the kit, /reel/ -> the reel dir (127.0.0.1 only)
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.otf': 'font/otf' };
function serve() {
  return new Promise(res => {
    const s = http.createServer((q, r) => {
      let u; try { u = decodeURIComponent(q.url.split('?')[0]); } catch { r.writeHead(400); return r.end(); }
      const [base, rest] = u.startsWith('/kit/') ? [KIT, u.slice(5)] : u.startsWith('/reel/') ? [DIR, u.slice(6)] : [null, null];
      if (!base) { r.writeHead(404); return r.end(); }
      const p = path.resolve(base, rest); if (!p.startsWith(base + path.sep)) { r.writeHead(403); return r.end(); }
      fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); return r.end('not found'); } r.writeHead(200, { 'Content-Type': TYPES[path.extname(p).toLowerCase()] || 'application/octet-stream' }); r.end(d); });
    });
    s.listen(0, '127.0.0.1', () => res(s));
  });
}
const srv = await serve(), PORT = srv.address().port;
const ARGS = [...(process.platform === 'darwin' ? ['--use-angle=metal'] : []), '--enable-gpu', '--ignore-gpu-blocklist', '--font-render-hinting=none', '--force-color-profile=srgb'];
const browsers = new Set();
async function openPage(q = Q) {
  const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROME || undefined, args: ARGS }); browsers.add(browser);
  const page = await browser.newPage({ viewport: { width: VW, height: VH }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error('[pageerror]', e.message); quit(1); });
  page.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text().slice(0, 300)); });
  page.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) console.error('[page] missing', r.status(), r.url()); });
  await page.goto(`http://127.0.0.1:${PORT}/kit/runtime/page.html?${MEAS ? 'measure=1' : 'scale=' + SCALE}${q ? '&' + q : ''}`);
  await page.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  return { browser, page };
}
const CDP = new WeakMap();
async function grabFrame(page) {   // CDP screenshot (optimizeForSpeed) is lighter than page.screenshot; --cap pw keeps the old path
  if (CAP === 'pw') return page.screenshot(FRM === 'png' ? { type: 'png' } : { type: 'jpeg', quality: JQ });
  let s = CDP.get(page); if (!s) { s = await page.context().newCDPSession(page); CDP.set(page, s); }
  const { data } = await s.send('Page.captureScreenshot', FRM === 'png' ? { format: 'png', optimizeForSpeed: true, fromSurface: true }
                                                                      : { format: 'jpeg', quality: JQ, optimizeForSpeed: true, fromSurface: true });
  return Buffer.from(data, 'base64');
}
async function quit(code = 0) { await Promise.all([...browsers].map(b => b.close().catch(() => {}))); srv.close(); process.exit(code); }
const t0 = Date.now(), el = () => ((Date.now() - t0) / 1000).toFixed(1) + 's';

// ---------------------------------------------------------------- still
if (mode === 'still') {
  const out = path.resolve(opt('--out', path.join(DIR, 'out', 'stills'))), prefix = opt('--prefix', 's_'); fs.mkdirSync(out, { recursive: true });
  const times = (opt('--t', '0')).split(',').filter(Boolean);
  const { page } = await openPage();
  const png = opt('--fmt', 'jpg') === 'png';   // --fmt png: lossless reference frames (quality checks)
  for (const ts of times) { await page.evaluate(t => window.render(t), parseFloat(ts)); const f = path.join(out, `${prefix}${ts}.${png ? 'png' : 'jpg'}`); await page.screenshot(png ? { path: f, type: 'png' } : { path: f, type: 'jpeg', quality: 92 }); console.log(f); }
  await quit(0);
}
// ---------------------------------------------------------------- boxes (the check's input: no screenshots, 1x2 px canvas)
if (mode === 'boxes') {
  const hz = +opt('--hz', 8), { page } = await openPage(); const DUR = await page.evaluate(() => window.DUR);
  const ts = []; for (let t = 0; t < DUR; t += 1 / hz) ts.push(t);
  const S = await page.evaluate(ts => window.boxesAll(ts), ts);
  const out = path.resolve(opt('--out', path.join(DIR, 'build', 'boxes.json')));
  fs.writeFileSync(out, JSON.stringify({ hz, dur: DUR, safe: await page.evaluate(() => window.SAFE), samples: S }));
  console.log(`boxes: ${S.length} samples at ${hz} Hz (${el()}) -> ${out}`); await quit(0);
}
// ---------------------------------------------------------------- video (optionally chunked + cached)
const out = path.resolve(opt('--out', path.join(DIR, 'out', 'video.mp4'))); fs.mkdirSync(path.dirname(out), { recursive: true });
const DUR = JSON.parse(fs.readFileSync(path.join(DIR, 'build', 'resolved.json'), 'utf8')).dur;   // no probe page: the duration is in resolved.json
const TOTAL = Math.round(DUR * FPS), OFPS = FPS / EVERY;
const CH = opt('--chunks') ? JSON.parse(fs.readFileSync(opt('--chunks'), 'utf8')).chunks : [{ f0: 0, f1: TOTAL, hash: 'all' + Date.now() }];
const cache = path.resolve(opt('--cache', path.join(path.dirname(out), '.segs-' + process.pid))); fs.mkdirSync(cache, { recursive: true });
const segName = c => c.seg || `${c.hash}_${c.f0}_${c.f1}.mp4`;
// --grade build/grade.json {"graph": <ffmpeg filter_complex from py/grade.py, [0:v] in BT.709 tv -> [out]>, "mask": png}: the film
// grade runs inside each chunk's encode, so it is cached with the chunk (22 Dec 2026; was a separate ~100 s whole-reel pass).
// --ig <file> [--ig-crf 19 --ig-maxrate 12M --ig-bufsize 24M --ig-preset medium]: every chunk is also encoded at IG settings
// from the same frames (one Chrome pass, two x264 outputs) and the IG segments are joined into <file>. A cached chunk with no
// IG segment yet gets one from its master segment (a 3 s transcode, no Chrome).
const GR = opt('--grade') ? JSON.parse(fs.readFileSync(opt('--grade'), 'utf8')) : null;
const IGOUT = opt('--ig') ? path.resolve(opt('--ig')) : null;
const IGV = ['-c:v', 'libx264', '-preset', opt('--ig-preset', 'medium'), '-crf', opt('--ig-crf', '19'), '-maxrate', opt('--ig-maxrate', '12M'),
             '-bufsize', opt('--ig-bufsize', '24M'), '-profile:v', 'high', '-pix_fmt', 'yuv420p'];
const IGH = (await import('crypto')).createHash('sha1').update(IGV.join(' ')).digest('hex').slice(0, 6);
const igName = c => segName(c).replace(/\.mp4$/, `.ig${IGH}.mp4`);
const todo = CH.filter(c => !fs.existsSync(path.join(cache, segName(c))));
const framesOf = c => { const F = []; for (let f = Math.ceil(c.f0 / EVERY) * EVERY; f < c.f1; f += EVERY) F.push(f); return F; };
// greedy balance: biggest chunks first, each to the lightest worker
const load = [...Array(WK)].map(() => ({ n: 0, list: [] }));
for (const c of [...todo].sort((a, b) => (b.f1 - b.f0) - (a.f1 - a.f0))) { const w = load.reduce((m, x) => x.n < m.n ? x : m, load[0]); w.list.push(c); w.n += c.f1 - c.f0; }
let rendered = 0;
// --yield-lock <file> (bench builds): pause between chunks, and every 30 frames, while a live pid is listed in that file
const YL = opt('--yield-lock');
const held = () => { if (!YL) return false; try { return fs.readFileSync(YL, 'utf8').split(/\s+/).filter(Boolean).some(x => { try { process.kill(+x, 0); return true; } catch (e) { return e.code === 'EPERM'; } }); } catch { return false; } };
let yielded = 0;
async function yieldToProd() { while (held()) { if (!yielded) console.log('bench render: production build running, pausing'); yielded += 5; await new Promise(r => setTimeout(r, 5000)); } }
async function encode(page, c) {
  await yieldToProd();
  const F = framesOf(c); if (!F.length) return;
  const tmp = path.join(cache, segName(c) + '.part.mp4');
  const VF = FRM === 'png' ? 'scale=out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p'          // RGB -> BT.709, one rounding
                           : 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p';
  const TAGS = ['-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709'];
  const V = ENC === 'vt' ? ['-c:v', 'h264_videotoolbox', '-b:v', opt('--vbit', '16M'), '-maxrate', '24M', '-bufsize', '24M', '-profile:v', 'high', '-allow_sw', '1']
                         : ['-c:v', 'libx264', '-preset', PRESET, '-crf', CRF, '-profile:v', 'high', '-x264-params', 'keyint=' + Math.max(1, F.length) + ':min-keyint=1'];
  const IN = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(OFPS), '-c:v', FRM === 'png' ? 'png' : 'mjpeg', '-i', '-'];
  const KI = ['-x264-params', 'keyint=' + Math.max(1, F.length) + ':min-keyint=1'];
  const tmpIg = path.join(cache, igName(c) + '.part.mp4');
  let A;
  if (!GR && !IGOUT) A = [...IN, '-vf', VF, ...V, ...TAGS, '-r', String(OFPS), '-f', 'mp4', tmp];
  else {
    // grain: a seed of its own per chunk (from the chunk hash), so the grain never repeats chunk to chunk
    const g = GR ? GR.graph.split('[0:v]').join('[y0]').replace(/noise=([^,;\[]*)/, (m, o) => `noise=${o}:all_seed=${parseInt(c.hash.slice(0, 7), 16) % 2147483647}`) : '';
    let fc = `[0:v]${VF}[y0];` + (GR ? g : '[y0]null[out]');
    const mk = GR && GR.mask && GR.graph.includes('[1:v]') ? ['-loop', '1', '-i', GR.mask] : [];
    if (IGOUT) fc += ';[out]split[vm][vi]';
    A = [...IN, ...mk, '-filter_complex', fc, '-map', IGOUT ? '[vm]' : '[out]', ...V, ...TAGS, '-r', String(OFPS), '-f', 'mp4', tmp];
    if (IGOUT) A.push('-map', '[vi]', ...IGV, ...KI, ...TAGS, '-r', String(OFPS), '-f', 'mp4', tmpIg);
  }
  const ff = spawn('ffmpeg', A, { stdio: ['pipe', 'inherit', 'inherit'] });
  const closed = new Promise(r => ff.on('close', r));
  for (const f of F) {
    await page.evaluate(t => window.render(t), f / FPS);
    const buf = await grabFrame(page);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (++rendered % 90 === 0) console.log(`${rendered} frames  ${el()}`);
    if (YL && rendered % 30 === 0) await yieldToProd();
  }
  ff.stdin.end(); if (await closed !== 0) throw new Error('ffmpeg failed on chunk ' + segName(c));
  if (IGOUT) fs.renameSync(tmpIg, path.join(cache, igName(c)));
  fs.renameSync(tmp, path.join(cache, segName(c)));
}
try {
  await Promise.all(load.filter(w => w.list.length).map(async w => {
    const { browser, page } = await openPage();
    for (const c of w.list) await encode(page, c);
    await browser.close(); browsers.delete(browser);
  }));
  const list = path.join(cache, `list_${process.pid}.txt`);
  fs.writeFileSync(list, CH.filter(c => framesOf(c).length).map(c => `file '${segName(c)}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.basename(list), '-c', 'copy', out + '.part.mp4'], { cwd: cache });
  fs.renameSync(out + '.part.mp4', out); fs.rmSync(list);
  if (IGOUT) {   // IG segments: missing ones (chunks cached before --ig) are transcoded from their master segment
    let tx = 0;
    for (const c of CH.filter(c => framesOf(c).length && !fs.existsSync(path.join(cache, igName(c))))) {
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', segName(c), ...IGV, '-x264-params', 'keyint=' + framesOf(c).length + ':min-keyint=1',
        '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-an', '-f', 'mp4', igName(c) + '.part.mp4'], { cwd: cache });
      fs.renameSync(path.join(cache, igName(c) + '.part.mp4'), path.join(cache, igName(c))); tx++;
    }
    const il = path.join(cache, `list_ig_${process.pid}.txt`);
    fs.writeFileSync(il, CH.filter(c => framesOf(c).length).map(c => `file '${igName(c)}'`).join('\n'));
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.basename(il), '-c', 'copy', IGOUT + '.part.mp4'], { cwd: cache });
    fs.renameSync(IGOUT + '.part.mp4', IGOUT); fs.rmSync(il);   // rename onto the path: never writes into a hardlinked file
    console.log('ig picture', IGOUT, tx ? `(${tx} IG segment(s) transcoded from cached chunks)` : '');
  }
  if (!opt('--cache')) fs.rmSync(cache, { recursive: true, force: true });
} catch (e) { console.error('render stopped:', String(e.message || e).split('\n')[0]); await quit(1); }
console.log('done', out, `${rendered} frames rendered, ${CH.length - todo.length}/${CH.length} chunks from cache`, `${VW}x${VH}@${OFPS}fps`, el());
await quit(0);
