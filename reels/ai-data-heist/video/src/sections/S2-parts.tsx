// S2 helpers: small, local building blocks for Chapter 2 (The Shadow Library). Built only from kit tokens.
import React from 'react';
import { useCurrentFrame, spring } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, FPS } from '../kit';

/** deterministic pseudo-random 0..1 */
export const rnd = (i: number, k = 1) => {
  const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453;
  return x - Math.floor(x);
};
/** eased 0→1 starting at `a` */
export const P = (t: number, a: number, d = 0.45) => ease(t, a, a + d, outE);
export const rise = (p: number, dy = 30): React.CSSProperties => ({ opacity: p, transform: `translateY(${(1 - p) * dy}px)` });
export const abs = (left: number, top: number, extra: React.CSSProperties = {}): React.CSSProperties => ({ position: 'absolute', left, top, ...extra });

/** spring 0→1 (overshoots a little) from `at` */
export const useSpring = (at: number, damping = 14, stiffness = 170) => {
  const f = useCurrentFrame();
  return spring({ frame: f - Math.round(at * FPS), fps: FPS, config: { damping, stiffness } });
};

// ---------- books ----------
const SPINE = ['#3B2F2A', '#5A2E2E', '#2E3A4F', '#4A4237', '#2F3D35', '#6B5B45', '#3A3346', '#7A3B33', '#BDB29A', '#1F2A3A', '#54463A', '#2B4A5C'];
export const spineColor = (i: number) => SPINE[Math.floor(rnd(i, 3) * SPINE.length)];

export const Spine: React.FC<{ w: number; h: number; i: number; style?: React.CSSProperties }> = ({ w, h, i, style }) => {
  const c = spineColor(i);
  const light = c === '#BDB29A';
  const band = rnd(i, 5) > 0.35;
  return (
    <div style={{ width: w, height: h, position: 'relative', flex: 'none', borderRadius: '3px 3px 1px 1px',
      background: `linear-gradient(90deg, rgba(0,0,0,0.38), rgba(255,255,255,0.07) 32%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.42)), ${c}`,
      boxShadow: 'inset 0 0 0 1px rgba(0,0,0,0.3)', ...style }}>
      {band && h > 60 && (
        <>
          <div style={{ position: 'absolute', left: 0, right: 0, top: h * 0.07, height: Math.max(2, h * 0.012), background: 'rgba(214,180,110,0.55)' }} />
          <div style={{ position: 'absolute', left: 0, right: 0, bottom: h * 0.07, height: Math.max(2, h * 0.012), background: 'rgba(214,180,110,0.55)' }} />
        </>
      )}
      <div style={{ position: 'absolute', left: '50%', top: h * (0.2 + rnd(i, 7) * 0.12), width: Math.max(3, w * 0.16), height: h * (0.28 + rnd(i, 9) * 0.22),
        transform: 'translateX(-50%)', background: light ? 'rgba(22,22,26,0.45)' : 'rgba(237,232,221,0.32)', borderRadius: 2 }} />
    </div>
  );
};

/** A row of spines on a plank. `lift` pulls book `liftIdx` up by that many px. */
export const Shelf: React.FC<{ n: number; seed?: number; hMin?: number; hMax?: number; wMin?: number; wMax?: number; lift?: number; liftIdx?: number; glow?: number }> =
  ({ n, seed = 0, hMin = 300, hMax = 420, wMin = 42, wMax = 86, lift = 0, liftIdx = -1, glow = 0 }) => (
    <div style={{ position: 'relative' }}>
      <div style={{ display: 'flex', alignItems: 'flex-end', gap: 4 }}>
        {Array.from({ length: n }).map((_, k) => {
          const i = k + seed * 101;
          const h = hMin + rnd(i, 2) * (hMax - hMin);
          const w = wMin + rnd(i, 4) * (wMax - wMin);
          const up = k === liftIdx ? lift : 0;
          return <Spine key={k} i={i} w={w} h={h} style={{ transform: `translateY(${-up}px)`, boxShadow: k === liftIdx && glow ? `0 0 ${60 * glow}px rgba(245,213,71,${0.45 * glow}), inset 0 0 0 1px rgba(0,0,0,0.3)` : undefined }} />;
        })}
      </div>
      <div style={{ height: 26, background: 'linear-gradient(180deg, #3A3129, #1E1A16)', boxShadow: '0 20px 40px rgba(0,0,0,0.6)' }} />
    </div>
  );

// ---------- torrent-style progress panel (generic, no brand) ----------
export const TorrentPanel: React.FC<{ p: number; w?: number; status?: React.ReactNode; live?: boolean }> = ({ p, w = 1500, status, live }) => {
  const t = useT();
  const pct = Math.round(p * 1000) / 10;
  const stripe = (t * 60) % 40;
  return (
    <div style={{ width: w, background: COL.bg2, border: `2px solid ${COL.line}`, borderRadius: 14, padding: '30px 40px', boxSizing: 'border-box', boxShadow: '0 30px 80px rgba(0,0,0,0.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', fontFamily: MONO, color: COL.grey, fontSize: 24, letterSpacing: 2 }}>
        <span>DOWNLOAD · PEER-TO-PEER (TORRENT)</span>
        <span style={{ color: COL.white, fontSize: 44, fontFamily: SANS, fontWeight: 800, letterSpacing: -1 }}>81.7 TB</span>
      </div>
      <div style={{ marginTop: 22, height: 34, borderRadius: 17, background: '#0B0C0F', overflow: 'hidden', border: `1px solid ${COL.line}` }}>
        <div style={{ width: `${p * 100}%`, height: '100%', background: `repeating-linear-gradient(115deg, ${COL.blue} ${stripe}px, ${COL.blue} ${stripe + 20}px, #3C70F5 ${stripe + 20}px, #3C70F5 ${stripe + 40}px)` }} />
      </div>
      <div style={{ marginTop: 16, display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24, color: COL.grey, letterSpacing: 1 }}>
        <span>{status ?? 'SIZE: THE AUTHORS’ FIGURE, FROM THEIR FILING'}</span>
        <span style={{ color: live ? COL.red : COL.white, display: 'flex', alignItems: 'center', gap: 10 }}>
          {live && <span style={{ width: 14, height: 14, borderRadius: 7, background: COL.red, opacity: 0.5 + 0.5 * Math.abs(Math.sin(t * 4)) }} />}
          {live ? 'LIVE' : `${pct.toFixed(1)}%`}
        </span>
      </div>
    </div>
  );
};

/** Name plate: dark card with a mono kicker and a serif name. Names are plain text, never logos. */
export const Plate: React.FC<{ kicker: string; name: string; size?: number; accent?: string; style?: React.CSSProperties }> = ({ kicker, name, size = 110, accent = COL.red, style }) => (
  <div style={{ background: COL.bg2, borderLeft: `8px solid ${accent}`, padding: '28px 44px 34px', boxShadow: '0 30px 70px rgba(0,0,0,0.5)', ...style }}>
    <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.grey, textTransform: 'uppercase' }}>{kicker}</div>
    <div style={{ fontFamily: SERIF, fontSize: size, color: COL.white, lineHeight: 1.05, marginTop: 8 }}>{name}</div>
  </div>
);

/** grey text lines standing in for document body */
export const TextLines: React.FC<{ n: number; seed?: number; color?: string; h?: number; gap?: number }> = ({ n, seed = 1, color = 'rgba(22,22,26,0.16)', h = 12, gap = 18 }) => (
  <div>
    {Array.from({ length: n }).map((_, i) => (
      <div key={i} style={{ height: h, width: `${i === n - 1 ? 45 : 78 + rnd(i + seed * 13, 6) * 22}%`, background: color, borderRadius: 3, marginBottom: gap }} />
    ))}
  </div>
);

/** check (green) or cross (red) mark, drawn with progress p */
export const Mark: React.FC<{ ok: boolean; p: number; size?: number }> = ({ ok, p, size = 56 }) => (
  <svg width={size} height={size} viewBox="0 0 56 56" style={{ flex: 'none' }}>
    <circle cx="28" cy="28" r="25" fill="none" stroke={ok ? COL.green : COL.red} strokeWidth="4" opacity={Math.min(1, p * 2)} />
    {ok ? (
      <path d="M16 29 L25 38 L41 19" fill="none" stroke={COL.green} strokeWidth="5.5" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p} />
    ) : (
      <path d="M18 18 L38 38 M38 18 L18 38" fill="none" stroke={COL.red} strokeWidth="5.5" strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p} />
    )}
  </svg>
);

/** Small top-right counter (recurring motif): books taken. Turns red and freezes at the ruling. */
export const BooksMini: React.FC<{ windows: [number, number][]; steps: { at: number; to: number }[]; redAt: number }> = ({ windows, steps, redAt }) => {
  const t = useT();
  const win = windows.find(([a, b]) => t >= a && t <= b);
  if (!win) return null;
  const a = Math.min(ease(t, win[0], win[0] + 0.3), 1 - ease(t, win[1] - 0.3, win[1]));
  let v = 0;
  let prev = 0;
  for (const s of steps) {
    const p = ease(t, s.at, s.at + 1.2, outE);
    if (p > 0) v = prev + (s.to - prev) * p;
    prev = s.to;
  }
  const red = t >= redAt;
  return (
    <div style={{ position: 'absolute', right: 64, top: 52, opacity: a, textAlign: 'right' }}>
      <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: red ? COL.red : COL.grey }}>PIRATED BOOKS{red ? ' · FROZEN' : ''}</div>
      <div style={{ fontFamily: MONO, fontSize: 44, color: red ? COL.red : COL.white, fontVariantNumeric: 'tabular-nums', marginTop: 4 }}>{Math.round(v).toLocaleString('en-US')}+</div>
    </div>
  );
};
