import React from 'react';
import { AbsoluteFill, OffthreadVideo, Img, staticFile, useCurrentFrame, interpolate, Easing } from 'remotion';
import T from '../data/timeline.json';

// Tales of Kashmir reel. Everything is driven by data/timeline.json, which data/build.py writes:
//   segs:   talking-head pieces in output time (each gets its own gentle framing, so jump cuts read as cuts)
//   broll:  full-screen photos with a slow Ken Burns move, a place/year label and the photo credit
//   cards:  title / end cards drawn over a photo
//   words:  spoken words in output time, for the subtitles
export const FPS = 30;
export const DURATION = Math.ceil(T.duration * FPS);

const SERIF = '"Instrument Serif", Georgia, serif';
const SANS = '"Avenir Next", "Helvetica Neue", Arial, sans-serif';
const MONO = '"JetBrains Mono", Menlo, monospace';

const FontFace: React.FC = () => (
  <style>{`
    @font-face { font-family: 'Instrument Serif'; font-style: normal; src: url(${staticFile('fonts/instrument-serif-latin-400-normal.woff2')}) format('woff2'); }
    @font-face { font-family: 'Instrument Serif'; font-style: italic; src: url(${staticFile('fonts/instrument-serif-latin-400-italic.woff2')}) format('woff2'); }
  `}</style>
);

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const io = Easing.bezier(0.45, 0, 0.55, 1);

type Seg = { s: number; e: number; zoom: number; y: number };
type Broll = { s: number; e: number; img: string; from: number[]; to: number[]; label?: string | null; credit?: string; tone?: string; fit?: string; fade?: number };
type Card = { s: number; e: number; kind: string; title?: string; kicker?: string; sub?: string };
type Word = { w: string; s: number; e: number; brk?: boolean };

// ---------- talking head ----------
const Talk: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const seg = (T.segs as Seg[]).find((s) => t >= s.s && t < s.e) || (T.segs as Seg[])[T.segs.length - 1];
  // a very slow push-in inside each piece keeps the frame alive
  const p = interpolate(t, [seg.s, seg.e], [0, 1], clamp);
  const land = interpolate(t, [seg.s, seg.s + 0.32], [1, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const z = seg.zoom * (1 + 0.025 * p) * (1 + 0.075 * land);
  return (
    <AbsoluteFill style={{ overflow: 'hidden', backgroundColor: '#000' }}>
      <OffthreadVideo src={staticFile('media/talk.mp4')} muted
        style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z}) translateY(${seg.y}px)`, transformOrigin: '50% 30%', filter: `blur(${land * 3}px)` }} />
    </AbsoluteFill>
  );
};

// ---------- photos ----------
const FADE = 0.45;
const Photo: React.FC<{ b: Broll }> = ({ b }) => {
  const f = useCurrentFrame(); const t = f / FPS;
  const fd = b.fade ?? FADE;
  const a = Math.min(interpolate(t, [b.s, b.s + fd], [0, 1], clamp), interpolate(t, [b.e - fd, b.e], [1, 0], clamp));
  const p = interpolate(t, [b.s, b.e], [0, 1], { ...clamp, easing: io });
  const [z0, x0, y0] = b.from; const [z1, x1, y1] = b.to;
  const zin = interpolate(t, [b.s, b.s + fd + 0.1], [1.14, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const zout = interpolate(t, [b.e - fd, b.e], [1, 1.07], { ...clamp, easing: Easing.in(Easing.quad) });
  const z = (z0 + (z1 - z0) * p) * zin * zout; const x = x0 + (x1 - x0) * p; const y = y0 + (y1 - y0) * p;
  const blurT = (zin - 1) * 50 + (zout - 1) * 60;
  const archival = b.tone === 'archival';
  const filter = archival ? 'sepia(0.35) contrast(1.06) brightness(0.98)' : b.tone === 'muted' ? 'saturate(0.45) contrast(1.02) brightness(0.95)' : b.tone === 'family' ? 'sepia(0.15) saturate(0.95) contrast(1.06) brightness(1.02)' : 'saturate(0.92) contrast(1.04) brightness(0.97)';
  const labelIn = interpolate(t, [b.s + 0.5, b.s + 1.1], [0, 1], clamp) * a;
  return (
    <AbsoluteFill style={{ opacity: a, backgroundColor: '#0b0a09', overflow: 'hidden' }}>
      {b.fit === 'contain' && (
        <Img src={staticFile(`img/${b.img}`)} style={{ position: 'absolute', inset: -80, width: 'calc(100% + 160px)', height: 'calc(100% + 160px)', objectFit: 'cover', filter: `${filter} blur(50px) brightness(0.38) saturate(1.2)`, transform: 'scale(1.3)' }} />
      )}
      <Img src={staticFile(`img/${b.img}`)} style={{
        position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: b.fit === 'contain' ? 'contain' : 'cover',
        objectPosition: b.fit?.startsWith('cover:') ? b.fit.slice(6) : '50% 50%',
        transform: `scale(${z}) translate(${x}%, ${y}%)`, filter: `${filter} blur(${blurT}px)`,
      }} />
      {/* warm wash + vignette so every photo sits in the same world as the room */}
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(10,6,3,0.55) 100%)' }} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(0,0,0,0.25) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.55) 100%)' }} />
      {b.label && (
        <div style={{ position: 'absolute', left: 64, top: 230, opacity: labelIn, transform: `translateY(${(1 - labelIn) * 10}px)` }}>
          <div style={{ fontFamily: MONO, fontSize: 29, letterSpacing: 5, color: 'rgba(255,244,228,0.95)', textTransform: 'uppercase', textShadow: '0 2px 12px rgba(0,0,0,0.6)' }}>{b.label}</div>
        </div>
      )}
      {b.credit && (
        <div style={{ position: 'absolute', right: 40, bottom: 40, maxWidth: 700, textAlign: 'right', fontFamily: SANS, fontSize: 17, color: 'rgba(255,255,255,0.55)', opacity: a }}>{b.credit}</div>
      )}
    </AbsoluteFill>
  );
};

// ---------- title / end cards ----------
const CardView: React.FC<{ c: Card }> = ({ c }) => {
  const f = useCurrentFrame(); const t = f / FPS;
  if (c.kind === 'hook') {
    const a = Math.min(interpolate(t, [c.s, c.s + 0.35], [0, 1], clamp), interpolate(t, [c.e - 0.35, c.e], [1, 0], clamp));
    const b2 = interpolate(t, [c.s + 1.6, c.s + 2.1], [0, 1], clamp);
    return (
      <AbsoluteFill style={{ opacity: a }}>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse 95% 26% at 50% 44%, rgba(5,3,2,0.86) 0%, rgba(5,3,2,0.6) 55%, rgba(5,3,2,0) 100%)' }} />
      <div style={{ position: 'absolute', top: 700, left: 60, right: 60, textAlign: 'center' }}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 7, color: 'rgba(255,240,222,0.85)', marginBottom: 18 }}>TALES OF KASHMIR</div>
        <div style={{ fontFamily: SERIF, fontSize: 70, lineHeight: 1.05, color: '#FFF6EA', textShadow: '0 4px 30px rgba(0,0,0,0.8)' }}>{c.title}</div>
        <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 62, lineHeight: 1.1, color: 'rgba(255,236,210,0.95)', opacity: b2, textShadow: '0 4px 30px rgba(0,0,0,0.8)' }}>{c.sub}</div>
      </div>
      </AbsoluteFill>
    );
  }
  if (c.kind === 'quote') {
    const a = Math.min(interpolate(t, [c.s, c.s + 0.6], [0, 1], clamp), interpolate(t, [c.e - 0.45, c.e], [1, 0], clamp));
    const k = interpolate(t, [c.s, c.s + 1.2], [0, 1], { ...clamp, easing: io });
    return (
      <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center', opacity: a, background: 'rgba(6,4,2,0.38)' }}>
        <div style={{ maxWidth: 880, textAlign: 'center', transform: `translateY(${(1 - k) * 16}px)`, marginTop: 120 }}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 6, color: 'rgba(255,240,222,0.85)', textTransform: 'uppercase', marginBottom: 26 }}>{c.kicker}</div>
          <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 64, lineHeight: 1.18, color: '#FFF6EA', textShadow: '0 4px 30px rgba(0,0,0,0.7)' }}>{c.title}</div>
          <div style={{ fontFamily: SANS, fontSize: 24, color: 'rgba(255,240,222,0.7)', marginTop: 26 }}>{c.sub}</div>
        </div>
      </AbsoluteFill>
    );
  }
  const a = Math.min(interpolate(t, [c.s, c.s + 0.7], [0, 1], clamp), interpolate(t, [c.e - 0.5, c.e], [1, 0], clamp));
  const k = interpolate(t, [c.s + 0.2, c.s + 1.0], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center', opacity: a, background: c.kind === 'end' ? 'rgba(8,5,3,0.94)' : 'rgba(8,5,3,0.42)' }}>
      <div style={{ textAlign: 'center', transform: `translateY(${(1 - k) * 18}px)`, marginTop: -60 }}>
        {c.kicker && <div style={{ fontFamily: MONO, fontSize: 26, letterSpacing: 7, color: 'rgba(255,240,220,0.9)', textTransform: 'uppercase', marginBottom: 22 }}>{c.kicker}</div>}
        {c.title && <div style={{ fontFamily: SERIF, fontSize: c.kind === 'end' ? 104 : 150, color: '#FFF6EA', lineHeight: 1, textShadow: '0 6px 40px rgba(0,0,0,0.55)' }}>{c.title}</div>}
        {c.sub && <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 54, color: 'rgba(255,240,222,0.92)', marginTop: 18, textShadow: '0 4px 24px rgba(0,0,0,0.6)' }}>{c.sub}</div>}
      </div>
    </AbsoluteFill>
  );
};

// ---------- opening kicker ----------
const Kicker: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const a = Math.min(interpolate(t, [0.2, 0.9], [0, 1], clamp), interpolate(t, [2.0, 2.6], [1, 0], clamp));
  if (a <= 0) return null;
  return (
    <div style={{ position: 'absolute', top: 200, left: 0, right: 0, textAlign: 'center', opacity: a }}>
      <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 8, color: 'rgba(255,240,222,0.85)', textShadow: '0 2px 14px rgba(0,0,0,0.7)' }}>TALES OF KASHMIR</div>
    </div>
  );
};

// ---------- subtitles: short phrases, word by word ----------
const PHRASES: Word[][] = (() => {
  const out: Word[][] = []; let cur: Word[] = [];
  for (const w of T.words as Word[]) {
    cur.push(w);
    const end = /[.,?!…:;]$/.test(w.w) || w.brk || cur.length >= 6;
    if (end) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur);
  return out;
})();
const Subs: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const card = (T.cards as Card[]).some((c) => (c.kind === 'end' || c.kind === 'quote') && t >= c.s && t < c.e);
  if (card) return null;
  const ph = PHRASES.find((p, i) => t >= p[0].s - 0.05 && t < Math.min(p[p.length - 1].e + 0.6, PHRASES[i + 1] ? PHRASES[i + 1][0].s - 0.05 : 1e9));
  if (!ph) return null;
  return (
    <div style={{ position: 'absolute', left: 90, right: 90, top: 1430, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', columnGap: 14, rowGap: 2 }}>
      {ph.map((w, i) => {
        const p = interpolate(t, [w.s - 0.05, w.s + 0.15], [0, 1], clamp);
        return (
          <span key={i} style={{
            fontFamily: SANS, fontWeight: 600, fontSize: 50, lineHeight: 1.25, color: '#FFF8EE', opacity: 0.25 + 0.75 * p,
            textShadow: '0 2px 18px rgba(0,0,0,0.85), 0 0 4px rgba(0,0,0,0.6)',
          }}>{w.w.replace(/[,.]$/, '')}</span>
        );
      })}
    </div>
  );
};

// ---------- film grain + letterbox-ish edge ----------
const Grain: React.FC = () => {
  const f = useCurrentFrame();
  const seed = (f * 7919) % 997;
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', mixBlendMode: 'overlay', opacity: 0.18 }}>
      <svg width="1080" height="1920">
        <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} /><feColorMatrix type="saturate" values="0" /></filter>
        <rect width="1080" height="1920" filter="url(#g)" />
      </svg>
    </AbsoluteFill>
  );
};

export const Reel: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: '#000' }}>
      <FontFace />
      <Talk />
      {(T.broll as Broll[]).filter((b) => t >= b.s - 0.1 && t < b.e + 0.1).map((b, i) => <Photo key={b.img + b.s} b={b} />)}
      {(T.cards as Card[]).filter((c) => t >= c.s && t < c.e).map((c) => <CardView key={c.s} c={c} />)}
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(0,0,0,0) 64%, rgba(0,0,0,0.42) 74%, rgba(0,0,0,0.42) 82%, rgba(0,0,0,0) 92%)' }} />
      <Subs />
      <Grain />
    </AbsoluteFill>
  );
};
