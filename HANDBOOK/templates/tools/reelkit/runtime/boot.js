// reelkit page runtime. Page contract (same as Lemo-Opuscar's): window.READY, window.render(t) (may be async), window.DUR.
// Extra: window.boxes(t) -> every key box of that frame (label, component, font px); with ?measure=1 nothing is rasterised.
// Reads the resolved timeline the Python side writes (build/resolved.json: style + lines + cameras + scenes, all times numeric;
// component times are scene-local seconds, camera times are absolute).
import { W, H, clamp, evalParams, keyed, ease, win, lerp } from './core.js';
import { REG } from './components/index.js';

const Q = new URLSearchParams(location.search);
const MEASURE = !!Q.get('measure'), SCALE = MEASURE ? 1 / 1080 : +(Q.get('scale') || 1);   // measure: a 1x2 px canvas, draw calls cost ~nothing
const RT = await (await fetch(Q.get('tl') || '/reel/build/resolved.json')).json();
const S = RT.style;

// ---------------------------------------------------------------- fonts (style.fonts.faces)
const faces = (S.fonts && S.fonts.faces) || [];
await Promise.all(faces.map(async f => {
  if (!f.file) return;                                         // system font (e.g. Futura): nothing to load
  const url = f.file.startsWith('reel:') ? '/reel/' + f.file.slice(5) : '/kit/fonts/' + f.file;
  const ff = new FontFace(f.family, `url(${url})`, { weight: String(f.weight || 400), style: f.style || 'normal' });
  await ff.load(); document.fonts.add(ff);
}));
await document.fonts.ready;

// ---------------------------------------------------------------- canvas (preview renders at SCALE with the same coordinates)
const cv = document.getElementById('c'); cv.width = Math.round(W * SCALE); cv.height = Math.round(H * SCALE);
const ctx = cv.getContext('2d');
const rawSet = ctx.setTransform.bind(ctx);
ctx.setTransform = function (a, b, c, d, e, f) {
  if (typeof a === 'object') { const m = a; return rawSet(m.a * SCALE, m.b * SCALE, m.c * SCALE, m.d * SCALE, m.e * SCALE, m.f * SCALE); }
  return rawSet(a * SCALE, b * SCALE, c * SCALE, d * SCALE, e * SCALE, f * SCALE);
};
ctx.resetTransform = () => rawSet(SCALE, 0, 0, SCALE, 0, 0);

// ---------------------------------------------------------------- images and footage frames (loaded on demand; render() waits and redraws)
const IMG = new Map(), pending = new Set();
function img(src) {
  if (!src) return null;
  const url = src.startsWith('/') || src.startsWith('http') ? src : '/reel/' + src;
  let e = IMG.get(url);
  if (!e) {
    const im = new Image(); e = { im, ok: false }; IMG.set(url, e);
    const p = new Promise(r => { im.onload = () => { e.ok = true; r(); }; im.onerror = () => { e.err = true; console.error('image missing: ' + url); r(); }; });
    im.src = url; pending.add(p); p.then(() => pending.delete(p));
  }
  return e.ok ? e.im : null;
}
const MEDIA = RT.media || {};                                 // id -> {dir, n, fps, w, h} (frames extracted by the build)
function frame(id, sec) {
  const m = MEDIA[id]; if (!m) return null;
  const k = clamp(Math.round(sec * m.fps), 0, m.n - 1);
  return img(`${m.dir}/f_${String(k + 1).padStart(5, '0')}.jpg`);
}
// keep memory bounded on long renders
function trimCache() { if (IMG.size > 400) { let n = IMG.size - 300; for (const k of IMG.keys()) { if (n-- <= 0) break; if (k.includes('/f_')) IMG.delete(k); } } }

// ---------------------------------------------------------------- cameras: keys [[absT, {s, fx, fy, tx, ty}, ease]]; before the first key
// the first segment is extrapolated when it is linear (so a seam can run the frame-0 drift backwards)
const IDCAM = { s: 1, fx: 0, fy: 0, tx: 0, ty: 0 };
// Drift floor: every named camera also floats on a slow circle (radius r px, period T s), so it never stops, even on a hold:
// constant speed 2*pi*r/T = 2.4 px/s, about 4 px of travel in any 2 s, enough for the attention gate's freeze check (a camera
// that eased to a stop used to read as a still frame). The offset is 0 at t = 0, so frame 0 and the loop seam are unchanged.
// Timeline "float": false (or style "motion": {"float": false}) turns it off, e.g. for a look that is meant to hold still;
// {"r": 4, "T": 10} tunes it. The timeline wins over the style.
const FLT = (() => { const f = 'float' in RT ? RT.float : S.motion && S.motion.float; return f === false ? { r: 0, T: 8 } : Object.assign({ r: 3, T: 8 }, typeof f === 'object' ? f : {}); })();
function camAt(name, t) {
  const c = camKey(name, t); if (!FLT.r || c === IDCAM) return c;
  const w = 2 * Math.PI * t / FLT.T;
  return { ...c, tx: c.tx + FLT.r * (Math.cos(w) - 1), ty: c.ty + FLT.r * Math.sin(w) };
}
function camKey(name, t) {
  const K = RT.cameras && RT.cameras[name]; if (!K || !K.length) return IDCAM;
  const at = i => K[i][0], v = i => ({ ...IDCAM, ...K[i][1] });
  const mix = (a, b, k) => ({ s: lerp(a.s, b.s, k), fx: lerp(a.fx, b.fx, k), fy: lerp(a.fy, b.fy, k), tx: lerp(a.tx, b.tx, k), ty: lerp(a.ty, b.ty, k) });
  if (t < at(0)) {
    if (K.length > 1 && (K[1][2] || 'lin') === 'lin' && at(1) > at(0)) return mix(v(0), v(1), (t - at(0)) / (at(1) - at(0)));
    return v(0);
  }
  for (let i = 1; i < K.length; i++) if (t < at(i)) return mix(v(i - 1), v(i), ease(K[i][2] || 'eio', (t - at(i - 1)) / Math.max(1e-6, at(i) - at(i - 1))));
  return v(K.length - 1);
}
const applyCam = c => ctx.setTransform(c.s, 0, 0, c.s, c.tx - c.fx * c.s, c.ty - c.fy * c.s);

// ---------------------------------------------------------------- safe-zone guard (key boxes in screen px)
const SAFE = Object.assign({ right: 888, bottom: 1248, top: 240, left: 0, minAlpha: 0.35, minPx: 28 }, S.safe || {});
let KEYS = [];
// key(x, y, w, h, label, px?): a component reports one bounding box of a key item (px = font size for text) in its own
// drawing space; the transform in force maps it to screen px. This is each component's box function: window.boxes(t)
// runs the components on a 1-px canvas (?measure=1), so the check never rasterises the frame.
function key(x, y, w, h, label, px) {
  if (R.guardOff) return;
  const m = ctx.getTransform(), a = ctx.globalAlpha;
  if (a < SAFE.minAlpha) return;
  const P = [[x, y], [x + w, y], [x, y + h], [x + w, y + h]].map(([px_, py]) => [(m.a * px_ + m.c * py + m.e) / SCALE, (m.b * px_ + m.d * py + m.f) / SCALE]);
  const xs = P.map(p => p[0]), ys = P.map(p => p[1]), sc = Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)) / SCALE;
  KEYS.push({ label: String(label).slice(0, 40), scene: R.scene && R.scene.id, comp: R.comp, type: R.compType, overlap: R.overlapOk || false,
    x0: +Math.min(...xs).toFixed(1), y0: +Math.min(...ys).toFixed(1), x1: +Math.max(...xs).toFixed(1), y1: +Math.max(...ys).toFixed(1), a: +a.toFixed(2),
    ...(px ? { px: +(px * sc).toFixed(1) } : {}) });
}

// ---------------------------------------------------------------- scenes
const SC = RT.scenes.map((s, i) => ({ fi: 0, fo: 0, ...s, i }));
const BYID = Object.fromEntries(SC.map(s => [s.id, s]));
const R = { ctx, S, W, H, RT, lines: RT.lines, dur: RT.dur, fps: RT.fps || 30, variant: Q.get('v') || 'ig', preview: SCALE < 1, img, frame, key, camAt, applyCam, nodes: {}, wires: {} };

function drawScene(sc, abs, alphaMul = 1) {
  const lt = abs - sc.t0;
  let a = alphaMul * (sc.fi || sc.fo ? win(abs, sc.t0, sc.t1, sc.fi, sc.fo) : 1);
  if (sc.alpha != null) a *= keyed(sc.alpha, lt) ?? 1;
  if (a <= 0.002) return;
  const prev = { scene: R.scene, t: R.t, abs: R.abs, cam: R.cam, guardOff: R.guardOff };
  R.scene = sc; R.t = lt; R.abs = abs; const sg = keyed(sc.guard, lt); R.guardOff = sg === false;
  R.cam = sc.camera ? camAt(sc.camera, abs) : IDCAM;
  R.nodes = {}; R.wires = {};
  const SL = S.slots || {};
  const comps = sc.components.map((c, j) => { const p = evalParams(c.slot && SL[c.slot] ? { ...SL[c.slot], ...c } : c, lt); p.__src = c; p.__j = j; return { c, p }; });
  for (const { p } of comps) if (p.type === 'node' && p.id) R.nodes[p.id] = p;      // pass 1: geometry other parts attach to
  for (const { p } of comps) if (p.type === 'wire' && p.id) R.wires[p.id] = p;
  for (const { p } of comps) {
    const fn = REG[p.type]; if (!fn) throw new Error(`unknown component "${p.type}" in scene ${sc.id}`);
    if (p.only && p.only !== R.variant) continue;
    const ca = (p.alpha ?? 1) * (p.in != null || p.out != null ? win(lt, p.in, p.out, p.fi ?? 0.25, p.fo ?? 0.25) : 1);
    if (ca <= 0.002) continue;
    ctx.save(); ctx.globalAlpha = a * ca;
    if (sc.camera && p.space !== 'screen') applyCam(R.cam); else ctx.setTransform(1, 0, 0, 1, 0, 0);
    R.guardOff = sg === false || p.guard === false; R.comp = `${sc.id}#${p.__j}`; R.compType = p.type; R.overlapOk = p.overlap === 'ok';
    fn(lt, p, R);
    ctx.restore();
  }
  Object.assign(R, prev);
}
// replay other scenes at another clock (the seam helper uses this to land on frame 0)
R.replay = (ids, abs, alpha) => { for (const id of ids) { const sc = BYID[id]; if (sc) drawScene(sc, abs, alpha); } };

function draw(t) {
  KEYS = [];
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none';
  ctx.fillStyle = (S.palette && S.palette.bg) || '#000'; ctx.fillRect(0, 0, W, H);
  const cover = Q.get('cover');
  for (const sc of SC) {
    if (cover) { if (sc.cover) drawScene(sc, sc.t0 + (sc.coverAt || 0)); continue; }
    if (sc.cover) continue;
    if (t >= sc.t0 && t < sc.t1 + (sc.fo || 0)) drawScene(sc, t);
  }
}
window.DUR = RT.dur;
window.render = async t => {
  draw(t);
  for (let k = 0; k < 3 && pending.size; k++) { await Promise.all([...pending]); draw(t); }
  trimCache();
  window.KEYS = KEYS;
};
window.SAFE = SAFE;
window.boxes = async t => { await window.render(t); return KEYS; };
window.boxesAll = async ts => { const out = []; for (const t of ts) { await window.render(t); out.push({ t: +t.toFixed(3), boxes: KEYS }); } return out; };
window.READY = true;
