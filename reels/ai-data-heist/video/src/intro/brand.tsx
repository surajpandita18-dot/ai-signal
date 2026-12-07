// ThinkSafari brand pieces for the Intro and EndCard, built on the Evidence Room kit.
// Hand-drawn THINKSAFARI wordmark (single-stroke ink, drawn on), dotted trail, compass, SP monogram, film grain.
import React, { useEffect, useState } from 'react';
import { AbsoluteFill, continueRender, delayRender, cancelRender, staticFile, useCurrentFrame } from 'remotion';
import { COL, W, H } from '../kit';

export const BRAND = {
  oxblood: '#9C4A2E', // monogram block (brand rule)
  oxbloodInk: '#C8673F', // same hue, lifted so a thin line reads on the near-black room
  paper: COL.paper,
  ink: '#EAE4D6',
};
export const INTER = '"Inter", "Helvetica Neue", Arial, sans-serif';
export const NEWS = '"Newsreader", Georgia, serif';

// ---------- fonts (Inter + Newsreader, SIL OFL, copied into public/fonts/brand) ----------
const FONT_DEFS: [string, string, FontFaceDescriptors][] = [
  ['Inter', 'inter-latin-400-normal.woff2', { weight: '400' }],
  ['Inter', 'inter-latin-500-normal.woff2', { weight: '500' }],
  ['Inter', 'inter-latin-600-normal.woff2', { weight: '600' }],
  ['Newsreader', 'newsreader-latin-wght-normal.woff2', { weight: '200 800', style: 'normal' }],
  ['Newsreader', 'newsreader-latin-wght-italic.woff2', { weight: '200 800', style: 'italic' }],
];
let fontsP: Promise<void> | null = null;
const loadFonts = () => {
  if (!fontsP) {
    fontsP = Promise.all(FONT_DEFS.map(([fam, file, d]) =>
      new FontFace(fam, `url(${staticFile(`fonts/brand/${file}`)}) format('woff2')`, d).load().then((f) => { (document.fonts as any).add(f); }))).then(() => undefined);
  }
  return fontsP;
};
export const useBrandFonts = () => {
  const [h] = useState(() => delayRender('brand fonts'));
  useEffect(() => { loadFonts().then(() => continueRender(h)).catch((e) => cancelRender(e)); }, [h]);
};

// ---------- hand-drawn single-stroke letters (units: cap height 100, y down) ----------
const GLYPH: Record<string, { w: number; s: string[] }> = {
  T: { w: 62, s: ['M-1 3 L63 0', 'M31 1 L32 101'] },
  H: { w: 56, s: ['M0 0 L1 101', 'M56 -1 L55 100', 'M-2 52 L58 49'] },
  I: { w: 0, s: ['M0 -1 L1 101'] },
  N: { w: 58, s: ['M0 101 L0 0 L58 100 L58 -1'] },
  K: { w: 54, s: ['M0 -1 L0 101', 'M54 0 L3 60', 'M19 42 L57 101'] },
  S: { w: 54, s: ['M52 17 C 46 2, 10 -3, 5 22 C 0 46, 53 45, 54 72 C 55 99, 12 106, 0 82'] },
  A: { w: 60, s: ['M0 101 L30 -1 L60 101', 'M11 65 L50 63'] },
  F: { w: 50, s: ['M0 101 L0 0 L51 -1', 'M-1 48 L41 47'] },
  R: { w: 56, s: ['M0 101 L0 0 C 66 -5, 68 55, 1 50', 'M21 50 L58 101'] },
};
const TRACK = 30;

type Pt = [number, number];
/** sample an absolute M/L/C path into a dense polyline */
const sample = (d: string): Pt[] => {
  const tok = d.match(/[MLC]|-?\d*\.?\d+/g) || [];
  const pts: Pt[] = [];
  let cx = 0, cy = 0, cmd = '', i = 0;
  while (i < tok.length) {
    if (/[MLC]/.test(tok[i])) cmd = tok[i++];
    if (cmd === 'M') { cx = +tok[i++]; cy = +tok[i++]; pts.push([cx, cy]); }
    else if (cmd === 'L') {
      const x = +tok[i++], y = +tok[i++];
      const n = Math.max(1, Math.ceil(Math.hypot(x - cx, y - cy) / 3));
      for (let k = 1; k <= n; k++) pts.push([cx + (x - cx) * k / n, cy + (y - cy) * k / n]);
      cx = x; cy = y;
    } else if (cmd === 'C') {
      const [x1, y1, x2, y2, x, y] = tok.slice(i, i + 6).map(Number); i += 6;
      const n = 44;
      for (let k = 1; k <= n; k++) {
        const u = k / n, v = 1 - u;
        pts.push([v * v * v * cx + 3 * v * v * u * x1 + 3 * v * u * u * x2 + u * u * u * x, v * v * v * cy + 3 * v * v * u * y1 + 3 * v * u * u * y2 + u * u * u * y]);
      }
      cx = x; cy = y;
    } else i++;
  }
  return pts;
};
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
/** smooth hand tremor */
const wob = (s: number, seed: number) => Math.sin(s * 0.075 + seed) * 0.55 + Math.sin(s * 0.21 + seed * 2.1) * 0.3 + Math.sin(s * 0.47 + seed * 3.7) * 0.15;

export type Stroke = { d: string; pts: Pt[]; len: number };
const strokeOf = (pts: Pt[], seed: number, amp: number): Stroke => {
  let s = 0;
  const out: Pt[] = pts.map((p, k) => {
    if (k > 0) s += Math.hypot(p[0] - pts[k - 1][0], p[1] - pts[k - 1][1]);
    const a = pts[Math.max(0, k - 1)], b = pts[Math.min(pts.length - 1, k + 1)];
    const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1;
    const o = amp * wob(s, seed);
    return [p[0] - (dy / l) * o, p[1] + (dx / l) * o];
  });
  let len = 0;
  for (let k = 1; k < out.length; k++) len += Math.hypot(out[k][0] - out[k - 1][0], out[k][1] - out[k - 1][1]);
  return { d: 'M' + out.map((p) => `${p[0].toFixed(2)} ${p[1].toFixed(2)}`).join(' L'), pts: out, len };
};

const buildWord = (word: string) => {
  const strokes: Stroke[] = [];
  let x = 0;
  [...word].forEach((ch, li) => {
    const g = GLYPH[ch];
    const rot = (rnd(li * 5 + 1) - 0.5) * 3 * Math.PI / 180; // ±1.5° per letter
    const dy = (rnd(li * 7 + 2) - 0.5) * 4; // baseline drift
    const cxl = g.w / 2, cyl = 50;
    g.s.forEach((d, si) => {
      const pts = sample(d).map(([px, py]): Pt => {
        const rx = px - cxl, ry = py - cyl;
        return [x + cxl + rx * Math.cos(rot) - ry * Math.sin(rot), cyl + dy + rx * Math.sin(rot) + ry * Math.cos(rot)];
      });
      strokes.push(strokeOf(pts, li * 3.1 + si * 1.7, 1.15));
    });
    x += g.w + TRACK;
  });
  return { strokes, width: x - TRACK };
};
const WORD = buildWord('THINKSAFARI');
export const WORDMARK_UNITS = { w: WORD.width, h: 100 };

/** point at fraction f along a polyline */
const along = (pts: Pt[], len: number, f: number): Pt => {
  let target = len * f, acc = 0;
  for (let k = 1; k < pts.length; k++) {
    const seg = Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]);
    if (acc + seg >= target) { const u = (target - acc) / (seg || 1); return [pts[k - 1][0] + (pts[k][0] - pts[k - 1][0]) * u, pts[k - 1][1] + (pts[k][1] - pts[k - 1][1]) * u]; }
    acc += seg;
  }
  return pts[pts.length - 1];
};

/** Ink filter: slightly ragged edges, like a felt pen on paper. */
export const InkDefs: React.FC<{ id: string; rough?: number }> = ({ id, rough = 1.6 }) => (
  <defs>
    <filter id={id} x="-5%" y="-10%" width="110%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="2" seed="7" result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={rough} xChannelSelector="R" yChannelSelector="G" />
    </filter>
  </defs>
);

/**
 * THINKSAFARI drawn as one continuous pen performance. p: 0 → 1 (pen lifts between strokes are built in).
 * capH = cap height in px. Positioned by its top-left corner (x, y).
 */
export const Wordmark: React.FC<{ p: number; x: number; y: number; capH: number; color?: string; width?: number; nib?: boolean; opacity?: number }> =
  ({ p, x, y, capH, color = BRAND.ink, width = 4.6, nib = true, opacity = 1 }) => {
    const k = capH / 100;
    const LIFT = 14; // pen-lift time, in units of stroke length
    const total = WORD.strokes.reduce((a, s) => a + s.len + LIFT, 0);
    let acc = 0;
    let pen: Pt | null = null;
    const paths = WORD.strokes.map((s, i) => {
      const local = Math.max(0, Math.min(1, (p * total - acc) / s.len));
      if (local > 0 && local < 1) pen = along(s.pts, s.len, local);
      acc += s.len + LIFT;
      if (local <= 0) return null;
      return <path key={i} d={s.d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={s.len + 1} strokeDashoffset={(s.len + 1) * (1 - local)} />;
    });
    const pad = 12;
    return (
      <svg width={(WORD.width + pad * 2) * k} height={(100 + pad * 2) * k} viewBox={`${-pad} ${-pad} ${WORD.width + pad * 2} ${100 + pad * 2}`}
        style={{ position: 'absolute', left: x - pad * k, top: y - pad * k, overflow: 'visible', opacity }}>
        <InkDefs id="wm-ink" />
        {/* soft bleed under the line */}
        <g opacity={0.11} style={{ filter: 'blur(1.4px)' }}>{paths.map((el, i) => el && React.cloneElement(el, { key: 'b' + i, strokeWidth: width * 2.1 }))}</g>
        <g filter="url(#wm-ink)">{paths}</g>
        {nib && pen && <circle cx={pen[0]} cy={pen[1]} r={width * 0.85} fill="#FFFFFF" opacity={0.9} />}
      </svg>
    );
  };

// ---------- a hand path in screen px, drawn with the same pen ----------
export const handStroke = (d: string, seed = 1, amp = 1.4) => strokeOf(sample(d), seed, amp);
export const InkLine: React.FC<{ stroke: Stroke; p: number; color?: string; width?: number }> = ({ stroke, p, color = BRAND.ink, width = 4 }) => (
  <svg width={W} height={H} style={{ position: 'absolute', inset: 0, overflow: 'visible', pointerEvents: 'none' }}>
    <InkDefs id="line-ink" rough={1.4} />
    <path d={stroke.d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" filter="url(#line-ink)"
      strokeDasharray={stroke.len + 1} strokeDashoffset={(stroke.len + 1) * (1 - Math.max(0, Math.min(1, p)))} />
  </svg>
);

/** Dotted trail (footsteps on a map) along a hand path in screen px. p: 0 → 1 reveal. march: shifts dots along the path (px). */
export const Trail: React.FC<{ d: string; p: number; gap?: number; r?: number; color?: string; opacity?: number; march?: number; seed?: number }> =
  ({ d, p, gap = 21, r = 3.6, color = BRAND.ink, opacity = 0.8, march = 0, seed = 4 }) => {
    const s = handStroke(d, seed, 2.2);
    const n = Math.floor(s.len / gap);
    const dots = [];
    for (let i = 0; i <= n; i++) {
      const f0 = (i * gap + (march % gap)) / s.len;
      if (f0 > 1) continue;
      const show = Math.max(0, Math.min(1, (p * s.len - i * gap) / (gap * 1.5)));
      if (show <= 0) continue;
      const [x, y] = along(s.pts, s.len, f0);
      const rr = r * (0.82 + 0.36 * rnd(i + seed * 11));
      dots.push(<circle key={i} cx={x} cy={y} r={rr * Math.min(1, 0.4 + show)} fill={color} opacity={opacity * show * (0.75 + 0.25 * rnd(i * 3 + 1))} />);
    }
    return <svg width={W} height={H} style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}>{dots}</svg>;
  };

/** Small hand-drawn field compass. ring: 0 → 1 draw-on. angle: needle heading in degrees (0 = up, clockwise). */
export const Compass: React.FC<{ cx: number; cy: number; r?: number; ring: number; angle: number; opacity?: number }> =
  ({ cx, cy, r = 34, ring, angle, opacity = 1 }) => {
    const circ = handStroke(`M${cx} ${cy - r} C ${cx + r * 1.36} ${cy - r}, ${cx + r * 1.36} ${cy + r}, ${cx} ${cy + r} C ${cx - r * 1.36} ${cy + r}, ${cx - r * 1.36} ${cy - r}, ${cx + 3} ${cy - r - 2}`, 9, 0.9);
    const tick = (a: number) => { const rad = (a * Math.PI) / 180; return `M${cx + Math.sin(rad) * r * 0.72} ${cy - Math.cos(rad) * r * 0.72} L${cx + Math.sin(rad) * r * 0.9} ${cy - Math.cos(rad) * r * 0.9}`; };
    const nl = r * 0.78, nw = r * 0.2;
    const needleOn = Math.max(0, Math.min(1, (ring - 0.75) / 0.25));
    return (
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0, overflow: 'visible', opacity, pointerEvents: 'none' }}>
        <InkDefs id="cmp-ink" rough={1.2} />
        <g filter="url(#cmp-ink)">
          <path d={circ.d} fill="none" stroke={BRAND.ink} strokeWidth={3.4} strokeLinecap="round" strokeDasharray={circ.len + 1} strokeDashoffset={(circ.len + 1) * (1 - ring)} />
          {[0, 90, 180, 270].map((a) => <path key={a} d={tick(a)} stroke={BRAND.ink} strokeWidth={2.6} strokeLinecap="round" opacity={needleOn} />)}
        </g>
        <g transform={`rotate(${angle} ${cx} ${cy})`} opacity={needleOn}>
          <path d={`M${cx} ${cy - nl} L${cx + nw} ${cy} L${cx - nw} ${cy} Z`} fill={BRAND.oxbloodInk} />
          <path d={`M${cx} ${cy + nl} L${cx + nw} ${cy} L${cx - nw} ${cy} Z`} fill="none" stroke={BRAND.ink} strokeWidth={2.2} strokeLinejoin="round" />
          <circle cx={cx} cy={cy} r={3.4} fill={BRAND.ink} />
        </g>
      </svg>
    );
  };

/** damped needle swing toward `target` starting at t0 (seconds) */
export const swing = (t: number, t0: number, from: number, target: number, k = 2.6, w = 9) => {
  if (t <= t0) return from;
  const u = t - t0;
  return target + (from - target) * Math.exp(-k * u) * Math.cos(w * u);
};

/** Oxblood SP monogram (brand). size = block edge in px. */
export const Monogram: React.FC<{ size?: number; style?: React.CSSProperties }> = ({ size = 84, style }) => (
  <div style={{ width: size, height: size, background: BRAND.oxblood, borderRadius: size * 0.08, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 10px 30px rgba(0,0,0,0.45)', ...style }}>
    <span style={{ fontFamily: NEWS, fontWeight: 500, fontSize: size * 0.5, color: BRAND.paper, letterSpacing: size * 0.01, lineHeight: 1, transform: `translateY(${size * 0.02}px)` }}>SP</span>
  </div>
);

/** Film grain on top of everything (stronger than the kit backdrop grain, overlay blend). */
export const FilmGrain: React.FC<{ opacity?: number }> = ({ opacity = 0.09 }) => {
  const f = useCurrentFrame();
  const seed = (Math.floor(f / 2) % 12) + 20;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', opacity, mixBlendMode: 'overlay' }}>
      <svg width={W} height={H}>
        <filter id={`fg${seed}`}><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} /><feColorMatrix type="saturate" values="0" /></filter>
        <rect width="100%" height="100%" filter={`url(#fg${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};
