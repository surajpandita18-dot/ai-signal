// Computes the diffusion forward process on a real photo, for the v2 slides (illustration, labelled on each slide).
// x_t = sqrt(abar_t) * x0 + sqrt(1 - abar_t) * eps, with DDPM's linear schedule (beta 1e-4 → 0.02, T = 1000; Ho, Jain & Abbeel 2020).
// eps is per-channel Gaussian noise, fixed seed, drawn in 3x3 px blocks so the static reads on a phone.
// Usage: DIFF_PHOTOS=<photos dir> NODE_PATH=node_modules node noise-v2.cjs   → writes <photos dir>/derived/*.jpg (outside the repo)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const PH = process.env.DIFF_PHOTOS; const OUT = path.join(PH, 'derived'); fs.mkdirSync(OUT, { recursive: true });
const src = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(PH, '03-sunrise-hill.jpg')).toString('base64');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const files = await p.evaluate(async (src) => {
    const img = new Image(); img.src = src; await img.decode();
    const IN = 28; const W = img.width - 2 * IN, H = img.height - 2 * IN;   // the source photo has a ~25px black frame: crop it off
    const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); g.drawImage(img, -IN, -IN);
    const x0 = g.getImageData(0, 0, W, H).data;
    // DDPM linear schedule
    const abar = [1]; let a = 1; for (let t = 1; t <= 1000; t++) { const beta = 1e-4 + (0.02 - 1e-4) * (t - 1) / 999; a *= (1 - beta); abar.push(a); }
    // one fixed noise field (same eps for every t, as in training on one sample)
    let s = 20151; const r = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
    const gauss = () => { let u = 0, v = 0; while (!u) u = r(); while (!v) v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
    const B = 3, bw = Math.ceil(W / B), bh = Math.ceil(H / B); const eps = new Float32Array(bw * bh * 3); for (let i = 0; i < eps.length; i++) eps[i] = gauss();
    const E = (x, y, k) => eps[((Math.floor(y / B) * bw) + Math.floor(x / B)) * 3 + k];
    const frame = (t, w = W, h = H) => {
      const o = document.createElement('canvas'); o.width = W; o.height = H; const og = o.getContext('2d'); const d = og.createImageData(W, H);
      const sa = Math.sqrt(abar[t]), sn = Math.sqrt(1 - abar[t]);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4;
        for (let k = 0; k < 3; k++) { const v = sa * (x0[i + k] / 127.5 - 1) + sn * E(x, y, k); d.data[i + k] = Math.max(0, Math.min(255, (v + 1) * 127.5)); }
        d.data[i + 3] = 255; }
      og.putImageData(d, 0, 0);
      if (w === W) return o;
      const sm = document.createElement('canvas'); sm.width = w; sm.height = h; sm.getContext('2d').drawImage(o, 0, 0, w, h); return sm;
    };
    const out = {};
    for (const t of [0, 50, 100, 150, 200, 250, 300, 400, 500, 700, 1000]) out[`sun-t${String(t).padStart(4, '0')}.jpg`] = frame(t).toDataURL('image/jpeg', .92);
    // the noise itself (what the model is asked to guess), shown at the same scale it was added
    { const o = document.createElement('canvas'); o.width = W; o.height = H; const og = o.getContext('2d'); const d = og.createImageData(W, H);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4; for (let k = 0; k < 3; k++) d.data[i + k] = Math.max(0, Math.min(255, (E(x, y, k) * .5 + 1) * 127.5)); d.data[i + 3] = 255; }
      og.putImageData(d, 0, 0); out['noise-eps.jpg'] = o.toDataURL('image/jpeg', .92); }
    // mosaic: every 10th of the 1,000 steps, in clean-up order (t = 1000 → 10; read left→right, top→bottom), 10 × 10, each tile 216 × 147
    { const tw = 216, th = 147; const m = document.createElement('canvas'); m.width = tw * 10; m.height = th * 10; const mg = m.getContext('2d');
      for (let k = 0; k < 100; k++) mg.drawImage(frame(1000 - k * 10, tw, th), (k % 10) * tw, Math.floor(k / 10) * th);
      out['mosaic-t1000-10.jpg'] = m.toDataURL('image/jpeg', .9); }
    out._abar = JSON.stringify({ 50: abar[50], 100: abar[100], 200: abar[200], 300: abar[300], 500: abar[500], 1000: abar[1000] });
    return out;
  }, src);
  for (const [k, v] of Object.entries(files)) { if (k === '_abar') { console.log('abar', v); continue; } fs.writeFileSync(path.join(OUT, k), Buffer.from(v.split(',')[1], 'base64')); }
  await b.close(); console.log('wrote', Object.keys(files).length - 1, 'files to', OUT);
})();
