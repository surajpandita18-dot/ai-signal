// Local helpers for section S1 (built only from kit tokens, so the look stays the Evidence Room).
import React from 'react';
import { useCurrentFrame, spring } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, FPS, fmt, Paper, typed } from '../kit';

/** deterministic 0..1 noise */
export const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

/** absolutely positioned box */
export const At: React.FC<{ x: number; y: number; w?: number; h?: number; children?: React.ReactNode; style?: React.CSSProperties }> =
  ({ x, y, w, h, children, style }) => <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, ...style }}>{children}</div>;

/** Fade in at `at` (with a small rise), fade out at `until`. */
export const In: React.FC<{ at: number; until?: number; dy?: number; dx?: number; dur?: number; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ at, until = 1e9, dy = 18, dx = 0, dur = 0.45, children, style }) => {
    const t = useT();
    if (t < at - 0.01) return null;
    const p = ease(t, at, at + dur, outE);
    const o = 1 - ease(t, until, until + 0.3);
    if (o <= 0) return null;
    return <div style={{ opacity: Math.min(p, o), transform: `translate(${(1 - p) * dx}px, ${(1 - p) * dy}px)`, ...style }}>{children}</div>;
  };

/** spring scale-in (for numbers and punchy labels) */
export const Punch: React.FC<{ at: number; until?: number; from?: number; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ at, until = 1e9, from = 1.25, children, style }) => {
    const t = useT(); const f = useCurrentFrame();
    if (t < at || t > until + 0.3) return null;
    const sp = spring({ frame: f - Math.round(at * FPS), fps: FPS, config: { damping: 16, stiffness: 220 } });
    const o = 1 - ease(t, until, until + 0.3);
    return <div style={{ opacity: Math.min(1, sp * 1.6, o), transform: `scale(${lerp(sp, from, 1)})`, ...style }}>{children}</div>;
  };

/** SourceTag at 22 px (phone-legible), same look as the kit's. */
export const Src: React.FC<{ s: number; e: number; children: React.ReactNode; right?: boolean }> = ({ s, e, children, right }) => {
  const t = useT();
  if (t < s || t > e) return null;
  const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
  return (
    <div style={{ position: 'absolute', left: right ? undefined : 50, right: right ? 50 : undefined, bottom: 40, opacity: a * 0.92, fontFamily: MONO, fontSize: 22, color: COL.grey, letterSpacing: 1, display: 'flex', gap: 12, alignItems: 'center', zIndex: 50, background: 'rgba(14,15,18,0.78)', padding: '8px 16px 8px 14px', borderRadius: 6 }}>
      <span style={{ width: 9, height: 9, borderRadius: 5, background: COL.red, display: 'inline-block' }} />
      SOURCE · {children}
    </div>
  );
};

export const Label: React.FC<{ children: React.ReactNode; color?: string; size?: number; style?: React.CSSProperties }> = ({ children, color = COL.grey, size = 24, style }) => (
  <div style={{ fontFamily: MONO, fontSize: size, letterSpacing: 4, textTransform: 'uppercase', color, ...style }}>{children}</div>
);

/** strike-through line drawn across its child, p 0→1 */
export const Strike: React.FC<{ p: number; color?: string; children: React.ReactNode; thick?: number }> = ({ p, color = COL.red, children, thick = 7 }) => (
  <span style={{ position: 'relative', display: 'inline-block' }}>
    {children}
    <span style={{ position: 'absolute', left: -6, top: '54%', height: thick, width: `calc(${p * 100}% + ${12 * p}px)`, background: color, borderRadius: 3 }} />
  </span>
);

/** underline drawn left→right */
export const Under: React.FC<{ p: number; color?: string; children: React.ReactNode; thick?: number; off?: number }> = ({ p, color = COL.red, children, thick = 6, off = 4 }) => (
  <span style={{ position: 'relative', display: 'inline-block' }}>
    {children}
    <span style={{ position: 'absolute', left: 0, bottom: -off, height: thick, width: `${p * 100}%`, background: color }} />
  </span>
);

/** Face-shaped placeholder (never a real person): soft silhouette, blurred. */
export const FaceSil: React.FC<{ w: number; h: number; tone?: string; blur?: number }> = ({ w, h, tone = '#5A606C', blur = 6 }) => (
  <div style={{ width: w, height: h, borderRadius: 14, overflow: 'hidden', position: 'relative', background: 'linear-gradient(160deg,#2A2E37,#1B1D23)' }}>
    <svg width={w} height={h} viewBox="0 0 100 120" preserveAspectRatio="xMidYMid slice" style={{ position: 'absolute', inset: 0, filter: `blur(${blur}px)` }}>
      <ellipse cx="50" cy="48" rx="21" ry="26" fill={tone} />
      <path d="M12 125 C 14 90, 32 80, 50 80 C 68 80, 86 90, 88 125 Z" fill={tone} />
    </svg>
  </div>
);

/** grey text bars standing in for document text */
export const Bars: React.FC<{ n: number; seed?: number; h?: number; gap?: number; color?: string; hiIndex?: number; hiP?: number; hiColor?: string }> =
  ({ n, seed = 1, h = 14, gap = 16, color = 'rgba(22,22,26,0.16)', hiIndex = -1, hiP = 0, hiColor = COL.hi }) => (
    <div>
      {Array.from({ length: n }).map((_, i) => {
        const w = i === n - 1 ? 40 + rnd(seed + i) * 25 : 78 + rnd(seed * 3 + i) * 22;
        return (
          <div key={i} style={{ position: 'relative', height: h, width: `${w}%`, background: color, borderRadius: 3, marginBottom: gap }}>
            {i === hiIndex && <div style={{ position: 'absolute', left: -6, top: -8, bottom: -8, width: `calc(${hiP * 100}% + 12px)`, background: hiColor, borderRadius: 3 }} />}
          </div>
        );
      })}
    </div>
  );

/** stroke-draw an svg path, p 0→1 */
export const DrawPath: React.FC<{ d: string; p: number; stroke?: string; width?: number; len?: number }> = ({ d, p, stroke = COL.ink, width = 4, len = 1200 }) => (
  <path d={d} fill="none" stroke={stroke} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
);

/**
 * An endless wall of blurred image thumbnails (SVG pattern, never real images).
 * cell = tile pitch in px at zoom 1. red = list of [col,row] tiles that glow red. focus = zoom centre in screen px.
 */
export const TileWall: React.FC<{ cell?: number; zoom?: number; fx?: number; fy?: number; red?: [number, number][]; redP?: number; dim?: number; scan?: number; id: string; ox?: number; oy?: number }> =
  ({ cell = 78, zoom = 1, fx = 960, fy = 540, red = [], redP = 0, dim = 0, scan = -1, id, ox = 0, oy = 0 }) => {
    const N = 7;
    const g = cell * 0.09;
    const tiles = [];
    for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) {
      const k = r * N + c;
      const hue = rnd(k * 1.7) > 0.8 ? 25 + rnd(k) * 20 : 205 + rnd(k * 2.3) * 40;
      const l = 15 + rnd(k * 3.1) * 16;
      tiles.push(
        <g key={k}>
          <rect x={c * cell} y={r * cell} width={cell - g} height={cell - g} rx={cell * 0.06} fill={`hsl(${hue},${12 + rnd(k * 5) * 14}%,${l}%)`} />
          <circle cx={c * cell + cell * (0.25 + rnd(k * 7) * 0.5)} cy={r * cell + cell * (0.25 + rnd(k * 9) * 0.5)} r={cell * (0.16 + rnd(k * 11) * 0.18)} fill={`hsla(${hue + 20},20%,${l + 18}%,0.55)`} />
        </g>,
      );
    }
    return (
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        <defs>
          <pattern id={`tw-${id}`} width={cell * N} height={cell * N} patternUnits="userSpaceOnUse">{tiles}</pattern>
          <filter id={`tb-${id}`}><feGaussianBlur stdDeviation={Math.max(0.4, 1.2 * zoom * (cell / 78))} /></filter>
          <filter id={`tg-${id}`} x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={cell * 0.25} /></filter>
        </defs>
        <g transform={`translate(${fx} ${fy}) scale(${zoom}) translate(${-fx + ox} ${-fy + oy})`}>
          <rect x={-60000} y={-60000} width={120000} height={120000} fill={`url(#tw-${id})`} filter={`url(#tb-${id})`} opacity={1 - dim * 0.72} />
          {scan >= 0 && <rect x={-60000} y={-60000} width={120000} height={120000} fill="none" />}
          {red.map(([c, r], i) => (
            <g key={i} opacity={redP}>
              <rect x={c * cell - cell * 0.15} y={r * cell - cell * 0.15} width={cell * 1.2} height={cell * 1.2} fill={COL.red} opacity={0.55} filter={`url(#tg-${id})`} />
              <rect x={c * cell} y={r * cell} width={cell - g} height={cell - g} rx={cell * 0.06} fill="#5a2a2d" stroke={COL.red} strokeWidth={Math.max(2, cell * 0.05)} />
              <circle cx={c * cell + cell * 0.45} cy={r * cell + cell * 0.42} r={cell * 0.22} fill="rgba(229,140,140,0.35)" filter={`url(#tb-${id})`} />
            </g>
          ))}
        </g>
        {scan >= 0 && (
          <g>
            <defs>
              <linearGradient id={`sg-${id}`} x1="0" x2="1" y1="0" y2="0">
                <stop offset="0" stopColor={COL.blue} stopOpacity="0" />
                <stop offset="0.85" stopColor={COL.blue} stopOpacity="0.35" />
                <stop offset="1" stopColor={COL.blueSoft} stopOpacity="0.9" />
              </linearGradient>
            </defs>
            <rect x={scan * 2300 - 520} y={0} width={520} height={1080} fill={`url(#sg-${id})`} />
            <rect x={scan * 2300 - 3} y={0} width={3} height={1080} fill={COL.blueSoft} />
          </g>
        )}
      </svg>
    );
  };

/** screen position of tile [c,r] for a TileWall with given params (center of tile) */
export const tilePos = (c: number, r: number, cell: number, zoom: number, fx: number, fy: number, ox = 0, oy = 0) => ({
  x: fx + (c * cell + cell * 0.45 - fx + ox) * zoom,
  y: fy + (r * cell + cell * 0.45 - fy + oy) * zoom,
});

/** Top-right running ledger: the recurring "what's been scraped" counter. */
export const Ledger: React.FC<{ s: number; e: number; rows: { at: number; label: string; to: number; suffix?: string; dur?: number }[] }> = ({ s, e, rows }) => {
  const t = useT();
  if (t < s || t > e) return null;
  const a = Math.min(ease(t, s, s + 0.4), 1 - ease(t, e - 0.25, e));
  return (
    <div style={{ position: 'absolute', right: 56, top: 46, opacity: a, background: 'rgba(14,15,18,0.82)', border: `1px solid ${COL.line}`, borderRadius: 10, padding: '16px 22px 10px', minWidth: 470, zIndex: 40 }}>
      <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: COL.red, marginBottom: 8, display: 'flex', alignItems: 'center', gap: 10 }}>
        <span style={{ width: 10, height: 10, borderRadius: 5, background: COL.red, opacity: Math.floor(t * 1.5) % 2 ? 0.35 : 1 }} />SCRAPED SO FAR
      </div>
      {rows.filter((r) => t >= r.at).map((r) => {
        const p = ease(t, r.at, r.at + (r.dur ?? 1.2), outE);
        const fresh = 1 - ease(t, r.at + 1.2, r.at + 2.2);
        return (
          <div key={r.label} style={{ display: 'flex', justifyContent: 'space-between', gap: 24, fontFamily: MONO, fontSize: 24, color: COL.white, padding: '6px 0', borderTop: `1px solid ${COL.line}`, opacity: ease(t, r.at, r.at + 0.25) }}>
            <span style={{ color: COL.grey }}>{r.label}</span>
            <span style={{ fontVariantNumeric: 'tabular-nums', color: fresh > 0.01 ? `rgba(127,160,245,${0.5 + 0.5 * fresh})` : COL.white }}>{fmt(lerp(p, 0, r.to))}{r.suffix ?? ''}</span>
          </div>
        );
      })}
    </div>
  );
};

/** Quote card (same design as kit QuoteCard; source line set at a phone-legible 24 px). */
export const QCard: React.FC<{ s: number; e: number; quote: string; who: string; source: string; mark?: string; size?: number; markAt?: number; cps?: number; rot?: number }> =
  ({ s, e, quote, who, source, mark, size = 66, markAt, cps, rot = -0.8 }) => {
    const t = useT();
    if (t < s - 0.02 || t > e + 0.02) return null;
    const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
    const z = 1 + 0.035 * ease(t, s, e, (x) => x);
    const speed = cps ?? Math.max(30, quote.length / Math.max(1.0, (e - s) * 0.55));
    const shown = typed(quote, t, s + 0.15, speed);
    const done = s + 0.15 + quote.length / speed;
    const hp = ease(t, markAt ?? done, (markAt ?? done) + 0.5);
    const parts = mark && shown.includes(mark) ? shown.split(mark) : null;
    return (
      <div style={{ position: 'absolute', inset: 0, opacity: a, transform: `scale(${z})` }}>
        <Paper w={1420} rot={rot} pad={84}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft, marginBottom: 30 }}>{who.toUpperCase()}</div>
          <div style={{ fontFamily: SERIF, fontSize: size, lineHeight: 1.16, color: COL.ink, minHeight: size * 2.35 }}>
            “{parts ? <>{parts[0]}<HL p={hp}>{mark}</HL>{parts.slice(1).join(mark)}</> : shown}{shown.length === quote.length ? '”' : ''}
          </div>
          <div style={{ fontFamily: MONO, fontSize: 24, color: COL.inkSoft, marginTop: 34 }}>— {source}</div>
        </Paper>
      </div>
    );
  };

export const HL: React.FC<{ p: number; children: React.ReactNode; color?: string }> = ({ p, children, color = COL.hi }) => (
  <span style={{ backgroundImage: `linear-gradient(${color}, ${color})`, backgroundRepeat: 'no-repeat', backgroundSize: `${Math.round(p * 100)}% 78%`, backgroundPosition: '0 70%', padding: '0 4px' }}>{children}</span>
);

/** Custom search bar with an optional image chip (cold open + callbacks). */
export const SBar: React.FC<{ text: string; w?: number; chip?: number; caret?: boolean; dim?: number }> = ({ text, w = 1100, chip = 0, caret = true, dim = 0 }) => {
  const t = useT();
  const blink = Math.floor(t * 2) % 2 === 0;
  return (
    <div style={{ width: w, height: 104, borderRadius: 52, background: COL.bg2, border: `2px solid ${COL.line}`, display: 'flex', alignItems: 'center', padding: '0 40px', gap: 24, boxSizing: 'border-box', boxShadow: '0 20px 60px rgba(0,0,0,0.45)', opacity: 1 - dim }}>
      <svg width="36" height="36" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" stroke={COL.grey} strokeWidth="2.4" fill="none" /><line x1="15" y1="15" x2="22" y2="22" stroke={COL.grey} strokeWidth="2.4" /></svg>
      {chip > 0 && <div style={{ width: 64 * chip, height: 64, overflow: 'hidden', borderRadius: 10, flexShrink: 0 }}><FaceSil w={64} h={64} blur={3} /></div>}
      <div style={{ fontFamily: SANS, fontSize: 42, color: COL.white, whiteSpace: 'nowrap' }}>{text}<span style={{ opacity: caret && blink ? 1 : 0, color: COL.blueSoft }}>|</span></div>
    </div>
  );
};

/** generic court-order sheet, re-typeset (no real document image) */
export const CourtSheet: React.FC<{ court: string; title: string; seed?: number; w?: number; h?: number; x?: number; y?: number; rot?: number; children?: React.ReactNode }> =
  ({ court, title, seed = 1, w = 620, h = 800, x = 0, y = 0, rot = 0, children }) => (
    <Paper w={w} h={h} x={x} y={y} rot={rot} pad={52}>
      <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 2, color: COL.inkSoft, textAlign: 'center' }}>{court}</div>
      <div style={{ height: 2, background: 'rgba(22,22,26,0.3)', margin: '18px 0 22px' }} />
      <div style={{ fontFamily: SERIF, fontSize: 52, textAlign: 'center', color: COL.ink, marginBottom: 30 }}>{title}</div>
      <Bars n={Math.floor((h - 260) / 32)} seed={seed} />
      {children}
    </Paper>
  );

export { typed, COL, SERIF, SANS, MONO };
