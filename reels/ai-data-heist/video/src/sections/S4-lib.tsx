// Local primitives for section S4 (Courtroom + Ending). Built only from kit tokens.
import React from 'react';
import { AbsoluteFill, interpolate, interpolateColors, useCurrentFrame, spring } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, FPS, typed } from '../kit';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/** Absolutely positioned box. */
export const At: React.FC<{ x: number; y: number; w?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, w, children, style }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, ...style }}>{children}</div>
);

/** Fade in at `at` (and out at `until`), with a small rise. No spring bounce: for quiet beats. */
export const Rise: React.FC<{ at: number; until?: number; dy?: number; dur?: number; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ at, until = 1e9, dy = 18, dur = 0.45, children, style }) => {
    const t = useT();
    if (t < at - 0.01 || t > until + dur) return null;
    const p = ease(t, at, at + dur, outE);
    const o = 1 - ease(t, until, until + dur);
    return <div style={{ opacity: Math.min(p, o), transform: `translateY(${(1 - p) * dy}px)`, ...style }}>{children}</div>;
  };

/** Slow parallax drift of a layer over [s,e]. */
export const Drift: React.FC<{ s: number; e: number; x?: [number, number]; y?: [number, number]; r?: [number, number]; sc?: [number, number]; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ s, e, x = [0, 0], y = [0, 0], r = [0, 0], sc = [1, 1], children, style }) => {
    const t = useT();
    const p = interpolate(t, [s, e], [0, 1], clamp);
    return (
      <AbsoluteFill style={{ transform: `translate(${lerp(p, x[0], x[1])}px, ${lerp(p, y[0], y[1])}px) rotate(${lerp(p, r[0], r[1])}deg) scale(${lerp(p, sc[0], sc[1])})`, ...style }}>
        {children}
      </AbsoluteFill>
    );
  };

/** Spring scale-in for a whole element (used for slips of paper landing). */
export const Land: React.FC<{ at: number; from?: number; rot?: number; dx?: number; dy?: number; children: React.ReactNode; style?: React.CSSProperties }> =
  ({ at, from = 1.08, rot = 0, dx = 0, dy = 40, children, style }) => {
    const t = useT(); const f = useCurrentFrame();
    if (t < at) return null;
    const sp = spring({ frame: f - Math.round(at * FPS), fps: FPS, config: { damping: 20, stiffness: 120 } });
    return (
      <div style={{ opacity: Math.min(1, sp * 1.4), transform: `translate(${(1 - sp) * dx}px, ${(1 - sp) * dy}px) scale(${lerp(sp, from, 1)}) rotate(${rot}deg)`, ...style }}>
        {children}
      </div>
    );
  };

/** Red line that strikes through, p 0→1. */
export const Strike: React.FC<{ p: number; color?: string; thick?: number; top?: string }> = ({ p, color = COL.red, thick = 10, top = '52%' }) => (
  <div style={{ position: 'absolute', left: -12, top, height: thick, width: `calc(${p * 100}% + ${24 * p}px)`, background: color, borderRadius: thick / 2 }} />
);

/** Thin rule drawn left→right. */
export const Rule: React.FC<{ p: number; w: number; color?: string; h?: number; style?: React.CSSProperties }> = ({ p, w, color = COL.red, h = 4, style }) => (
  <div style={{ width: w * p, height: h, background: color, ...style }} />
);

/** On/off switch. on: 0 (off) → 1 (on). */
export const Toggle: React.FC<{ on: number; s?: number }> = ({ on, s = 1 }) => {
  const w = 132 * s, h = 72 * s, k = 58 * s;
  return (
    <div style={{ width: w, height: h, borderRadius: h / 2, background: interpolateColors(on, [0, 1], ['#3A3D45', COL.blue]), position: 'relative', flexShrink: 0 }}>
      <div style={{ position: 'absolute', top: (h - k) / 2, left: (h - k) / 2 + on * (w - h), width: k, height: k, borderRadius: k / 2, background: COL.white, boxShadow: '0 2px 6px rgba(0,0,0,0.4)' }} />
    </div>
  );
};

/** Mouse pointer with a click ring at time `click`. */
export const Pointer: React.FC<{ x: number; y: number; click?: number }> = ({ x, y, click = -1 }) => {
  const t = useT();
  const r = click > 0 ? ease(t, click, click + 0.45, outE) : 0;
  const show = click > 0 && t >= click && t < click + 0.5;
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: 0, height: 0 }}>
      {show && <div style={{ position: 'absolute', left: -40 * r, top: -40 * r, width: 80 * r, height: 80 * r, borderRadius: '50%', border: `3px solid ${COL.blueSoft}`, opacity: 1 - r }} />}
      <svg width="44" height="56" viewBox="0 0 22 28" style={{ position: 'absolute', left: -4, top: -2, filter: 'drop-shadow(0 3px 4px rgba(0,0,0,0.5))' }}>
        <path d="M2 2 L2 22 L7.5 17 L11 26 L14.5 24.5 L11 16 L18 16 Z" fill={COL.white} stroke={COL.ink} strokeWidth="1.4" strokeLinejoin="round" />
      </svg>
    </div>
  );
};

/** Typed mono block (multi-line). */
export const TypedMono: React.FC<{ text: string; t0: number; cps?: number; size?: number; color?: string; caret?: boolean }> =
  ({ text, t0, cps = 22, size = 40, color = COL.white, caret = true }) => {
    const t = useT();
    const shown = typed(text, t, t0, cps);
    const blink = Math.floor(t * 2) % 2 === 0;
    return (
      <div style={{ fontFamily: MONO, fontSize: size, color, whiteSpace: 'pre', lineHeight: 1.45 }}>
        {shown}{caret && <span style={{ opacity: blink ? 1 : 0, color: COL.blueSoft }}>▍</span>}
      </div>
    );
  };

/** Generic court building, drawn in line. p = draw progress. No real building. */
export const CourtSVG: React.FC<{ p: number; w?: number; color?: string }> = ({ p, w = 900, color = COL.paper2 }) => {
  const cols = [0, 1, 2, 3, 4, 5].map((i) => 130 + i * 128);
  const d = (s: string, k: number) => (
    <path key={s} d={s} pathLength={1} fill="none" stroke={color} strokeWidth={3} strokeDasharray={1} strokeDashoffset={1 - ease(p, k * 0.08, k * 0.08 + 0.55)} strokeLinejoin="round" />
  );
  return (
    <svg width={w} height={w * 0.62} viewBox="0 0 900 560">
      {d('M60 170 L450 40 L840 170 Z', 0)}
      {d('M150 150 L450 62 L750 150', 1)}
      {d('M40 170 H860 V212 H40 Z', 1)}
      {cols.map((x, i) => d(`M${x} 228 V468 M${x + 44} 228 V468 M${x - 6} 228 H${x + 50} M${x - 6} 468 H${x + 50}`, 2 + i * 0.3))}
      {d('M20 470 H880 V496 H20 Z', 3)}
      {d('M0 496 H900 V526 H0 Z', 3.5)}
      {d('M430 120 A20 20 0 1 0 470 120 A20 20 0 1 0 430 120', 4)}
    </svg>
  );
};

/** A closed window, drawn in line. */
export const WindowSVG: React.FC<{ p: number; size?: number }> = ({ p, size = 360 }) => {
  const d = (s: string, k: number) => <path d={s} pathLength={1} fill="none" stroke={COL.paper2} strokeWidth={4} strokeDasharray={1} strokeDashoffset={1 - ease(p, k * 0.15, k * 0.15 + 0.6)} />;
  return (
    <svg width={size} height={size} viewBox="0 0 200 200">
      {d('M20 20 H180 V180 H20 Z', 0)}{d('M100 20 V180 M20 100 H180', 1)}{d('M10 186 H190', 2)}
      <rect x="24" y="24" width="72" height="72" fill="rgba(127,160,245,0.08)" /><rect x="104" y="104" width="72" height="72" fill="rgba(127,160,245,0.08)" />
    </svg>
  );
};

/** A closed safe, drawn in line. */
export const SafeSVG: React.FC<{ p: number; size?: number }> = ({ p, size = 360 }) => {
  const d = (s: string, k: number) => <path d={s} pathLength={1} fill="none" stroke={COL.paper2} strokeWidth={4} strokeDasharray={1} strokeDashoffset={1 - ease(p, k * 0.15, k * 0.15 + 0.6)} />;
  return (
    <svg width={size} height={size} viewBox="0 0 200 200">
      {d('M20 24 H180 V176 H20 Z', 0)}{d('M36 40 H164 V160 H36 Z', 1)}
      {d('M100 70 A30 30 0 1 1 99.9 70', 2)}{d('M100 82 V118 M82 100 H118', 3)}{d('M150 88 V112', 3)}{d('M34 176 V190 M166 176 V190', 2)}
    </svg>
  );
};

/** Mono label pill. */
export const Chip: React.FC<{ children: React.ReactNode; color?: string; bg?: string; size?: number; style?: React.CSSProperties }> =
  ({ children, color = COL.white, bg = 'rgba(244,241,234,0.06)', size = 24, style }) => (
    <div style={{ display: 'inline-flex', alignItems: 'center', gap: 10, padding: '10px 20px', borderRadius: 999, border: `2px solid ${color}`, background: bg, color, fontFamily: MONO, fontSize: size, letterSpacing: 2, textTransform: 'uppercase', ...style }}>{children}</div>
  );

/** The scrape counter motif, top-right. Freezes red at `freeze`. Category-only: no invented totals. */
export const ScrapeHUD: React.FC<{ s: number; e: number; freeze: number }> = ({ s, e, freeze }) => {
  const t = useT();
  if (t < s || t > e) return null;
  const a = Math.min(ease(t, s, s + 0.4), 1 - ease(t, e - 0.4, e));
  const fz = ease(t, freeze, freeze + 0.25);
  const live = t < freeze;
  const blink = live ? (Math.floor(t * 2.5) % 2 === 0 ? 1 : 0.25) : 1;
  const c = interpolateColors(fz, [0, 1], [COL.grey, COL.red]);
  const cats = ['PAGES', 'IMAGES', 'BOOKS', 'VIDEOS'];
  const tick = live ? Math.floor(t * 3) % 4 : -1;
  return (
    <div style={{ position: 'absolute', right: 64, top: 52, opacity: a, fontFamily: MONO, fontSize: 22, letterSpacing: 2, color: c, textAlign: 'right', border: `2px solid ${interpolateColors(fz, [0, 1], ['rgba(138,143,152,0.35)', COL.red])}`, padding: '12px 18px', borderRadius: 6, background: 'rgba(14,15,18,0.6)' }}>
      <div style={{ display: 'flex', gap: 10, alignItems: 'center', justifyContent: 'flex-end' }}>
        <span style={{ width: 12, height: 12, borderRadius: 6, background: COL.red, opacity: blink, display: 'inline-block' }} />
        {fz > 0.5 ? 'FROZEN · COURT RULING' : 'SCRAPED SO FAR'}
      </div>
      <div style={{ marginTop: 8, display: 'flex', gap: 14, justifyContent: 'flex-end' }}>
        {cats.map((k, i) => <span key={k} style={{ color: fz > 0.5 ? COL.red : i === tick ? COL.white : COL.grey }}>{k}</span>)}
      </div>
    </div>
  );
};

/** Blank (or filled) sign plate: the "sign" nobody put up. */
export const SignPlate: React.FC<{ w: number; h: number; fill?: number; children?: React.ReactNode }> = ({ w, h, fill = 0, children }) => (
  <div style={{ width: w, height: h, position: 'relative' }}>
    <div style={{ position: 'absolute', inset: 0, border: `3px dashed rgba(237,232,221,${0.45 - 0.45 * fill})`, borderRadius: 8 }} />
    <div style={{ position: 'absolute', inset: 0, borderRadius: 8, background: COL.paper, opacity: fill, boxShadow: `0 20px 60px rgba(0,0,0,0.5)` }} />
    <div style={{ position: 'absolute', inset: 0, padding: 28, boxSizing: 'border-box', opacity: fill }}>{children}</div>
  </div>
);

/** Dark UI panel (generic settings screen recreation, no branding). */
export const Panel: React.FC<{ w: number; children: React.ReactNode; title?: string; style?: React.CSSProperties }> = ({ w, children, title, style }) => (
  <div style={{ width: w, background: '#1B1D23', border: `2px solid ${COL.line}`, borderRadius: 22, boxShadow: '0 30px 80px rgba(0,0,0,0.55)', overflow: 'hidden', ...style }}>
    {title && <div style={{ padding: '22px 34px', borderBottom: `2px solid ${COL.line}`, fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.grey, textTransform: 'uppercase' }}>{title}</div>}
    <div style={{ padding: '10px 34px 22px' }}>{children}</div>
  </div>
);

/** A row in the panel: label + right control. lit 0→1 highlights the row. */
export const Row: React.FC<{ label: React.ReactNode; right?: React.ReactNode; lit?: number; sub?: React.ReactNode; size?: number }> = ({ label, right, lit = 0, sub, size = 42 }) => (
  <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 30, padding: '24px 20px', margin: '8px -20px', borderRadius: 14, background: `rgba(47,98,233,${0.16 * lit})`, boxShadow: `inset 0 0 0 2px rgba(127,160,245,${0.6 * lit})` }}>
    <div>
      <div style={{ fontFamily: SANS, fontSize: size, fontWeight: 600, color: COL.white }}>{label}</div>
      {sub && <div style={{ fontFamily: SANS, fontSize: 30, color: COL.grey, marginTop: 6 }}>{sub}</div>}
    </div>
    {right}
  </div>
);

/** Vertical breadcrumb path; each step lights at its time. */
export const Path: React.FC<{ steps: { label: string; at: number }[]; size?: number }> = ({ steps, size = 44 }) => {
  const t = useT();
  return (
    <div>
      {steps.map((st, i) => {
        const on = ease(t, st.at, st.at + 0.3);
        const next = i < steps.length - 1 ? ease(t, steps[i + 1].at, steps[i + 1].at + 0.3) : 0;
        const last = i === steps.length - 1;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 22, opacity: lerp(on, 0.18, 1), marginBottom: 18 }}>
            <div style={{ width: 18, height: 18, borderRadius: 9, flexShrink: 0, background: on > 0.5 ? (last ? COL.blue : COL.white) : 'transparent', border: `3px solid ${on > 0.5 ? (last ? COL.blue : COL.white) : COL.grey}` }} />
            <div style={{ fontFamily: SANS, fontSize: size, fontWeight: last ? 700 : 500, color: last && on > 0.5 ? COL.blueSoft : lerp(next, 0, 1) > 0.5 ? COL.grey : COL.white }}>{st.label}</div>
          </div>
        );
      })}
    </div>
  );
};

/** Three-step progress pills for the checks. */
export const CheckPills: React.FC<{ n: number }> = ({ n }) => (
  <div style={{ display: 'flex', gap: 14, alignItems: 'center' }}>
    {[1, 2, 3].map((i) => <div key={i} style={{ width: 70, height: 10, borderRadius: 5, background: i <= n ? COL.blue : '#3A3D45' }} />)}
    <div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, letterSpacing: 3, marginLeft: 10 }}>CHECK {n} / 3</div>
  </div>
);

export { clamp, SERIF, SANS, MONO };
