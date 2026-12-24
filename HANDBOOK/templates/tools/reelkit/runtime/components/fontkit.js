// fontkit: kit-owned faces under their own family names, loaded once for every reel (top-level await, before the first frame).
// Separate names ('RK Inter', 'RK Serif', 'RK Mono') so a style's own 'Inter' faces are never changed by these.
//   RK Inter 700/800/900 (Inter, OFL) · RK Serif italic 400 (Instrument Serif, OFL) · RK Mono 400/700 (JetBrains Mono, OFL)
const FACES = [
  ['RK Inter', 'inter-latin-700-normal.woff2', 700], ['RK Inter', 'inter-latin-800-normal.woff2', 800], ['RK Inter', 'inter-latin-900-normal.woff2', 900],
  ['RK Inter', 'inter-latin-500-normal.woff2', 500],
  ['RK Serif', 'instrument-serif-latin-400-italic.woff2', 400, 'italic'],
  ['RK Mono', 'JetBrainsMono-Regular.ttf', 400], ['RK Mono', 'JetBrainsMono-Bold.ttf', 700],
];
if (typeof FontFace !== 'undefined' && typeof document !== 'undefined') {
  await Promise.all(FACES.map(async ([fam, file, w, st]) => {
    try { const ff = new FontFace(fam, `url(/kit/fonts/${file})`, { weight: String(w), style: st || 'normal' }); await ff.load(); document.fonts.add(ff); }
    catch (e) { console.warn('fontkit: ' + file + ' not loaded'); }
  }));
}
export const SANS = (px, w = 700) => `${w} ${px}px 'RK Inter', Inter, 'Helvetica Neue', Arial, sans-serif`;
export const SERIF = px => `italic 400 ${px}px 'RK Serif', 'Instrument Serif', Georgia, serif`;
export const MONO = (px, w = 400) => `${w} ${px}px 'RK Mono', 'JetBrains Mono', Menlo, monospace`;
