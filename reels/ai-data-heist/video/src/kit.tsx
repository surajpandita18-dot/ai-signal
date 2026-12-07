// EVIDENCE ROOM design kit for "The AI Data Heist" (1920x1080, 30 fps).
// Every section imports from here. Do not restyle per section: change the kit instead.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate, Easing, spring, staticFile, Sequence, Audio } from 'remotion';
import TL from './timeline.json';

export const FPS = 30;
export const W = 1920;
export const H = 1080;
export const DURATION = Math.ceil(TL.duration * FPS);

// ---------- tokens ----------
export const COL = {
  bg: '#0E0F12', bg2: '#16181D', paper: '#EDE8DD', paper2: '#E2DCCD', ink: '#16161A', inkSoft: '#4A4A52',
  blue: '#2F62E9', blueSoft: '#7FA0F5', red: '#E5484D', hi: 'rgba(245,213,71,0.72)', green: '#2FAE6B',
  grey: '#8A8F98', line: 'rgba(237,232,221,0.14)', white: '#F4F1EA',
};
export const SERIF = '"Instrument Serif", Georgia, serif';
export const SANS = '"Helvetica Neue", "Avenir Next", Arial, sans-serif';
export const MONO = 'Menlo, "SF Mono", monospace';

// ---------- time helpers ----------
const clampOpt = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const io = Easing.bezier(0.45, 0, 0.55, 1);
export const outE = Easing.bezier(0.16, 1, 0.3, 1);
/** seconds since start of the video */
export const useT = () => useCurrentFrame() / FPS;
/** 0→1 between a and b, eased and clamped */
export const ease = (t: number, a: number, b: number, e = io) => interpolate(t, [a, b], [0, 1], { ...clampOpt, easing: e });
export const lerp = (p: number, a: number, b: number) => a + (b - a) * p;
export const between = (t: number, a: number, b: number) => t >= a && t < b;

type Line = { id: string; sec: number; text: string; s: number; e: number; quote?: boolean };
const LINES = TL.lines as Line[];
const WORDS = TL.words as { w: string; s: number; e: number }[];
/** line by id, e.g. L('r03-04') → {s, e, text}. Ids are listed in timeline.json. */
export const L = (id: string): Line => {
  const l = LINES.find((x) => x.id === id);
  if (!l) throw new Error('unknown line ' + id);
  return l;
};
/** time (s) of the first spoken word matching `word` (case/punctuation-insensitive) at or after `after` seconds. */
export const wordAt = (word: string, after = 0): number => {
  const n = (x: string) => x.toLowerCase().replace(/[^a-z0-9]/g, '');
  const k = n(word);
  const w = WORDS.find((x) => x.s >= after - 0.05 && n(x.w) === k);
  return w ? w.s : after;
};
export const SECTION = (n: number) => (TL.sections as Record<string, { s: number; e: number }>)[String(n)];

// ---------- sound: a one-shot SFX at global second `at` (file in public/sfx) ----------
export const Sfx: React.FC<{ at: number; src: string; vol?: number; dur?: number; from?: number }> = ({ at, src, vol = 0.5, dur = 3, from = 0 }) => (
  <Sequence from={Math.max(0, Math.round(at * FPS))} durationInFrames={Math.round(dur * FPS)} layout="none">
    <Audio src={staticFile(`sfx/${src}`)} volume={vol} startFrom={Math.round(from * FPS)} />
  </Sequence>
);

// ---------- fonts ----------
export const FontFace: React.FC = () => (
  <style>{`
    @font-face { font-family: 'Instrument Serif'; font-style: normal; src: url(${staticFile('fonts/instrument-serif-latin-400-normal.woff2')}) format('woff2'); }
    @font-face { font-family: 'Instrument Serif'; font-style: italic; src: url(${staticFile('fonts/instrument-serif-latin-400-italic.woff2')}) format('woff2'); }
  `}</style>
);

// ---------- global backdrop: near-black, film grain, vignette ----------
export const Backdrop: React.FC = () => {
  const f = useCurrentFrame();
  const seed = Math.floor(f / 2) % 8; // grain changes every 2 frames
  return (
    <AbsoluteFill style={{ background: COL.bg }}>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 45%, rgba(40,44,54,0.55) 0%, rgba(14,15,18,0) 60%)' }} />
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: 0.07, mixBlendMode: 'screen' }}>
        <filter id={`g${seed}`}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} /></filter>
        <rect width="100%" height="100%" filter={`url(#g${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};
export const Vignette: React.FC = () => (
  <AbsoluteFill style={{ pointerEvents: 'none', background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.6) 100%)' }} />
);

// ---------- Shot: a visible window [s,e) with fade and a slow push-in ----------
/** Wrap every scene in a Shot. push = total scale change over the shot (0.04 = 4%). Never hold a frame static > 4 s. */
export const Shot: React.FC<{ s: number; e: number; fade?: number; push?: number; origin?: string; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ s, e, fade = 0.35, push = 0.04, origin = '50% 50%', children, style }) => {
    const t = useT();
    if (t < s - 0.02 || t > e + 0.02) return null;
    const a = Math.min(fade ? ease(t, s, s + fade) : 1, fade ? 1 - ease(t, e - fade, e) : 1);
    const z = 1 + push * interpolate(t, [s, e], [0, 1], clampOpt);
    return <AbsoluteFill style={{ opacity: a, transform: `scale(${z})`, transformOrigin: origin, ...style }}>{children}</AbsoluteFill>;
  };

/** Appear at `at` (spring up) and leave at `until`. */
export const Pop: React.FC<{ at: number; until?: number; from?: number; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ at, until = 1e9, from = 24, children, style }) => {
    const t = useT(); const f = useCurrentFrame();
    if (t < at || t > until + 0.4) return null;
    const sp = spring({ frame: f - Math.round(at * FPS), fps: FPS, config: { damping: 18, stiffness: 160 } });
    const out = ease(t, until, until + 0.35);
    return <div style={{ opacity: Math.min(sp, 1 - out), transform: `translateY(${(1 - sp) * from}px)`, ...style }}>{children}</div>;
  };

// ---------- type ----------
export const Kicker: React.FC<{ children: React.ReactNode; color?: string; style?: React.CSSProperties }> = ({ children, color = COL.grey, style }) => (
  <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, textTransform: 'uppercase', color, ...style }}>{children}</div>
);
/** Big editorial headline (serif). */
export const Headline: React.FC<{ children: React.ReactNode; size?: number; color?: string; italic?: boolean; style?: React.CSSProperties }> =
  ({ children, size = 110, color = COL.white, italic, style }) => (
    <div style={{ fontFamily: SERIF, fontSize: size, lineHeight: 1.02, color, fontStyle: italic ? 'italic' : 'normal', letterSpacing: -1, ...style }}>{children}</div>
  );
/** Bold sans statement, for numbers and labels. */
export const Bold: React.FC<{ children: React.ReactNode; size?: number; color?: string; style?: React.CSSProperties }> =
  ({ children, size = 64, color = COL.white, style }) => (
    <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.05, color, letterSpacing: -1, ...style }}>{children}</div>
  );

/** Source line, bottom-left, always on screen while a claim is shown. */
export const SourceTag: React.FC<{ s: number; e: number; children: React.ReactNode }> = ({ s, e, children }) => {
  const t = useT();
  if (t < s || t > e) return null;
  const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
  return (
    <div style={{ position: 'absolute', left: 64, bottom: 52, opacity: a * 0.9, fontFamily: MONO, fontSize: 23, color: COL.grey, letterSpacing: 1, display: 'flex', gap: 12, alignItems: 'center' }}>
      <span style={{ width: 8, height: 8, borderRadius: 4, background: COL.red, display: 'inline-block' }} />
      SOURCE · {children}
    </div>
  );
};

// ---------- paper ----------
/** A sheet of off-white paper with a soft shadow. Put document text inside. */
export const Paper: React.FC<{ w: number; h?: number; rot?: number; x?: number; y?: number; children?: React.ReactNode; style?: React.CSSProperties; pad?: number }> =
  ({ w, h, rot = 0, x = 0, y = 0, children, style, pad = 56 }) => (
    <div style={{ position: 'absolute', left: '50%', top: '50%', width: w, height: h, transform: `translate(-50%,-50%) translate(${x}px,${y}px) rotate(${rot}deg)`,
      background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55), 0 2px 0 rgba(255,255,255,0.4) inset',
      padding: pad, boxSizing: 'border-box', color: COL.ink, fontFamily: SANS, ...style }}>
      {children}
    </div>
  );
/** Highlighter sweep behind text, progress p 0→1. */
export const Highlight: React.FC<{ p: number; children: React.ReactNode; color?: string }> = ({ p, children, color = COL.hi }) => (
  <span style={{ backgroundImage: `linear-gradient(${color}, ${color})`, backgroundRepeat: 'no-repeat', backgroundSize: `${Math.round(p * 100)}% 78%`, backgroundPosition: '0 70%', padding: '0 4px' }}>{children}</span>
);
/** Black redaction bar that slides across; p 0→1. */
export const Redact: React.FC<{ p: number; w: number; h?: number }> = ({ p, w, h = 34 }) => (
  <span style={{ display: 'inline-block', width: w * p, height: h, background: '#111', verticalAlign: 'middle' }} />
);

/** Typewriter: reveal `text` from t0 at `cps` chars per second. */
export const typed = (text: string, t: number, t0: number, cps = 38) => text.slice(0, Math.max(0, Math.floor((t - t0) * cps)));

// ---------- quote card: paper + typewriter + highlighter on key words ----------
export const QuoteCard: React.FC<{ s: number; e: number; quote: string; who: string; source: string; mark?: string; size?: number }> =
  ({ s, e, quote, who, source, mark, size = 62 }) => {
    const t = useT();
    const shown = typed(quote, t, s + 0.2, Math.max(30, quote.length / Math.max(1.2, (e - s) * 0.7)));
    const hp = ease(t, s + 0.2 + quote.length / 40, s + 0.9 + quote.length / 40);
    const parts = mark && shown.includes(mark) ? shown.split(mark) : null;
    return (
      <Shot s={s} e={e} push={0.03}>
        <Sfx at={s + 0.2} src="type.wav" vol={0.18} dur={Math.min(quote.length / 40 + 0.3, 6)} />
        <Paper w={1380} rot={-0.8} pad={80}>
          <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: COL.inkSoft, marginBottom: 30 }}>{who.toUpperCase()}</div>
          <div style={{ fontFamily: SERIF, fontSize: size, lineHeight: 1.18, color: COL.ink, minHeight: size * 2.4 }}>
            “{parts ? <>{parts[0]}<Highlight p={hp}>{mark}</Highlight>{parts.slice(1).join(mark)}</> : shown}”
          </div>
          <div style={{ fontFamily: MONO, fontSize: 20, color: COL.inkSoft, marginTop: 34 }}>— {source}</div>
        </Paper>
      </Shot>
    );
  };

// ---------- chapter card ----------
export const ChapterCard: React.FC<{ s: number; e: number; num: string; title: string }> = ({ s, e, num, title }) => {
  const t = useT();
  if (t < s || t > e) return t < s ? <Sfx at={s} src="boom.wav" vol={0.5} dur={3.4} /> : null;
  const a = Math.min(ease(t, s, s + 0.25), 1 - ease(t, e - 0.3, e));
  const u = ease(t, s + 0.35, s + 1.1, outE);
  return (
    <AbsoluteFill style={{ background: '#050506', opacity: a, alignItems: 'center', justifyContent: 'center' }}>
      <Sfx at={s} src="boom.wav" vol={0.5} dur={3.4} />
      <div style={{ textAlign: 'center' }}>
        <Kicker color={COL.grey} style={{ fontSize: 26, letterSpacing: 8 }}>CHAPTER {num}</Kicker>
        <Headline size={150} style={{ marginTop: 18 }}>{title}</Headline>
        <div style={{ height: 6, width: 560 * u, background: COL.red, margin: '26px auto 0' }} />
      </div>
    </AbsoluteFill>
  );
};

// ---------- counter ----------
export const fmt = (n: number) => Math.round(n).toLocaleString('en-US');
/** Rolling number from `from` to `to` between s and s+dur. */
export const Counter: React.FC<{ s: number; dur?: number; from?: number; to: number; prefix?: string; suffix?: string; size?: number; color?: string }> =
  ({ s, dur = 1.6, from = 0, to, prefix = '', suffix = '', size = 140, color = COL.white }) => {
    const t = useT();
    const p = ease(t, s, s + dur, outE);
    return <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: size, color, letterSpacing: -3, fontVariantNumeric: 'tabular-nums' }}>{prefix}{fmt(lerp(p, from, to))}{suffix}</div>;
  };

// ---------- stamp ----------
export const Stamp: React.FC<{ at: number; text: string; color?: string; rot?: number; size?: number; style?: React.CSSProperties }> =
  ({ at, text, color = COL.red, rot = -8, size = 84, style }) => {
    const t = useT(); const f = useCurrentFrame();
    if (t < at) return <Sfx at={at + 0.12} src="stamp.wav" vol={0.55} dur={0.5} />;
    const sp = spring({ frame: f - Math.round(at * FPS), fps: FPS, config: { damping: 11, stiffness: 260 } });
    return (
      <div style={{ display: 'inline-block', transform: `rotate(${rot}deg) scale(${2.2 - 1.2 * sp})`, opacity: Math.min(1, sp * 1.5), ...style }}>
        <Sfx at={at + 0.12} src="stamp.wav" vol={0.55} dur={0.5} />
        <div style={{ border: `8px solid ${color}`, borderRadius: 12, padding: '10px 30px', fontFamily: SANS, fontWeight: 900, fontSize: size, color, letterSpacing: 4, mixBlendMode: 'normal' }}>{text}</div>
      </div>
    );
  };

// ---------- search bar ----------
export const SearchBar: React.FC<{ s: number; text: string; w?: number; cps?: number }> = ({ s, text, w = 1100, cps = 14 }) => {
  const t = useT();
  const shown = typed(text, t, s, cps);
  const caret = Math.floor(t * 2) % 2 === 0;
  return (
    <div style={{ width: w, height: 96, borderRadius: 48, background: COL.bg2, border: `2px solid ${COL.line}`, display: 'flex', alignItems: 'center', padding: '0 40px', gap: 24, boxSizing: 'border-box' }}>
      <svg width="34" height="34" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" stroke={COL.grey} strokeWidth="2.4" fill="none" /><line x1="15" y1="15" x2="22" y2="22" stroke={COL.grey} strokeWidth="2.4" /></svg>
      <div style={{ fontFamily: SANS, fontSize: 40, color: COL.white }}>{shown}<span style={{ opacity: caret ? 1 : 0, color: COL.blueSoft }}>|</span></div>
    </div>
  );
};

// ---------- the door (recurring motif). open: 0 closed → 1 wide open ----------
export const Door: React.FC<{ open: number; h?: number; glow?: number }> = ({ open, h = 620, glow = 1 }) => {
  const w = h * 0.5;
  const ang = open * 72; // degrees
  return (
    <div style={{ position: 'relative', width: w, height: h, perspective: 1600 }}>
      {/* light spilling from the open doorway */}
      <div style={{ position: 'absolute', inset: 0, background: `linear-gradient(180deg, rgba(244,241,234,${0.85 * glow * open}), rgba(244,241,234,${0.35 * glow * open}))`, boxShadow: `0 0 ${160 * open}px rgba(244,241,234,${0.35 * glow * open})` }} />
      <div style={{ position: 'absolute', inset: -10, border: `10px solid ${COL.paper2}`, borderBottom: 'none' }} />
      <div style={{ position: 'absolute', inset: 0, transformOrigin: '0% 50%', transform: `rotateY(${-ang}deg)`, background: '#24262C', border: `3px solid ${COL.grey}`, boxSizing: 'border-box' }}>
        <div style={{ position: 'absolute', left: '14%', top: '10%', width: '72%', height: '34%', border: `3px solid #3A3D45` }} />
        <div style={{ position: 'absolute', left: '14%', top: '52%', width: '72%', height: '38%', border: `3px solid #3A3D45` }} />
        <div style={{ position: 'absolute', right: '10%', top: '50%', width: 18, height: 18, borderRadius: 9, background: COL.paper2 }} />
      </div>
    </div>
  );
};

// ---------- blurred placeholder tile (never show real private images) ----------
export const BlurTile: React.FC<{ w: number; h: number; hue?: number; red?: number; seed?: number }> = ({ w, h, hue = 210, red = 0, seed = 1 }) => (
  <div style={{ width: w, height: h, borderRadius: 10, overflow: 'hidden', position: 'relative', background: `linear-gradient(${(seed * 47) % 360}deg, hsl(${hue + (seed * 23) % 60},18%,${30 + (seed * 7) % 20}%), hsl(${hue + 40},14%,${18 + (seed * 11) % 15}%))`, filter: 'blur(0.5px)' }}>
    <div style={{ position: 'absolute', inset: 0, background: `radial-gradient(circle at ${30 + (seed * 13) % 40}% ${35 + (seed * 17) % 30}%, rgba(255,255,255,0.18), rgba(0,0,0,0) 55%)` }} />
    {red > 0 && <div style={{ position: 'absolute', inset: 0, boxShadow: `inset 0 0 0 ${6 * red}px ${COL.red}`, background: `rgba(229,72,77,${0.25 * red})` }} />}
  </div>
);

/** A generic web page card (no real brand), for "the open web". */
export const WebCard: React.FC<{ w?: number; title?: string; seed?: number }> = ({ w = 360, title = '', seed = 1 }) => (
  <div style={{ width: w, height: w * 0.66, background: COL.bg2, border: `2px solid ${COL.line}`, borderRadius: 10, padding: 18, boxSizing: 'border-box' }}>
    <div style={{ display: 'flex', gap: 6, marginBottom: 14 }}>{[0, 1, 2].map((i) => <div key={i} style={{ width: 10, height: 10, borderRadius: 5, background: '#3A3D45' }} />)}</div>
    {title && <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 20, color: COL.white, marginBottom: 10 }}>{title}</div>}
    {Array.from({ length: 4 }).map((_, i) => <div key={i} style={{ height: 10, width: `${60 + ((seed * (i + 3) * 17) % 40)}%`, background: '#2C2F37', borderRadius: 5, marginBottom: 10 }} />)}
  </div>
);
