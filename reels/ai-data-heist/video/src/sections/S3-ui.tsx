// S3 helper primitives, built only from kit tokens.
import React from 'react';
import { COL, SANS, MONO, SERIF } from '../kit';

export const clampOpt = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/** deterministic pseudo-random in [0,1) */
export const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

export const LockIcon: React.FC<{ size?: number; color?: string }> = ({ size = 44, color = COL.grey }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <rect x="4.5" y="10.5" width="15" height="11" rx="2" fill="none" stroke={color} strokeWidth="2" />
    <path d="M8 10.5V7.5a4 4 0 0 1 8 0v3" fill="none" stroke={color} strokeWidth="2" />
    <circle cx="12" cy="16" r="1.6" fill={color} />
  </svg>
);
export const CheckIcon: React.FC<{ size?: number; color?: string; p?: number }> = ({ size = 44, color = COL.green, p = 1 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <circle cx="12" cy="12" r="10.5" fill="none" stroke={color} strokeWidth="2" />
    <path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke={color} strokeWidth="2.4" strokeLinecap="round" strokeDasharray="16" strokeDashoffset={16 * (1 - p)} />
  </svg>
);
export const CrossIcon: React.FC<{ size?: number; color?: string }> = ({ size = 44, color = COL.red }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <circle cx="12" cy="12" r="10.5" fill="none" stroke={color} strokeWidth="2" />
    <path d="M8 8l8 8M16 8l-8 8" stroke={color} strokeWidth="2.4" strokeLinecap="round" />
  </svg>
);
export const PlayIcon: React.FC<{ size?: number }> = ({ size = 34 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <circle cx="12" cy="12" r="11" fill="rgba(14,15,18,0.55)" />
    <path d="M10 8l6 4-6 4z" fill={COL.white} />
  </svg>
);
export const GlobeIcon: React.FC<{ size?: number; color?: string }> = ({ size = 26, color = COL.white }) => (
  <svg width={size} height={size} viewBox="0 0 24 24">
    <circle cx="12" cy="12" r="9.5" fill="none" stroke={color} strokeWidth="1.8" />
    <ellipse cx="12" cy="12" rx="4" ry="9.5" fill="none" stroke={color} strokeWidth="1.6" />
    <line x1="2.5" y1="12" x2="21.5" y2="12" stroke={color} strokeWidth="1.6" />
  </svg>
);

/** iOS-style switch. on: 0 → 1 */
export const Toggle: React.FC<{ on: number; w?: number; color?: string }> = ({ on, w = 110, color = COL.blue }) => {
  const h = w * 0.58;
  return (
    <div style={{ width: w, height: h, borderRadius: h / 2, background: on > 0.5 ? color : '#3A3D45', position: 'relative', transition: 'none', flexShrink: 0,
      boxShadow: on > 0.5 ? `0 0 ${30 * on}px rgba(47,98,233,${0.55 * on})` : 'none' }}>
      <div style={{ position: 'absolute', top: h * 0.08, left: h * 0.08 + (w - h) * on, width: h * 0.84, height: h * 0.84, borderRadius: h, background: COL.white, boxShadow: '0 2px 6px rgba(0,0,0,0.4)' }} />
    </div>
  );
};

/** A generic phone (no brand). */
export const Phone: React.FC<{ w?: number; h?: number; children?: React.ReactNode; style?: React.CSSProperties }> = ({ w = 420, h = 860, children, style }) => (
  <div style={{ width: w, height: h, borderRadius: 64, background: '#0A0B0D', border: '3px solid #2E3139', boxShadow: '0 40px 100px rgba(0,0,0,0.6)', padding: 14, boxSizing: 'border-box', position: 'relative', ...style }}>
    <div style={{ width: '100%', height: '100%', borderRadius: 52, overflow: 'hidden', background: '#121418', position: 'relative' }}>
      {children}
      <div style={{ position: 'absolute', top: 14, left: '50%', width: 110, height: 30, borderRadius: 16, background: '#000', transform: 'translateX(-50%)' }} />
    </div>
  </div>
);

/** paper card styled like the kit Paper, but positioned by the parent */
export const paperStyle: React.CSSProperties = {
  background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55), 0 2px 0 rgba(255,255,255,0.4) inset', color: COL.ink, fontFamily: SANS, boxSizing: 'border-box',
};

export const Pill: React.FC<{ children: React.ReactNode; color?: string; bg?: string; size?: number; style?: React.CSSProperties }> = ({ children, color = COL.white, bg = COL.bg2, size = 40, style }) => (
  <div style={{ display: 'inline-flex', alignItems: 'center', gap: 14, padding: '14px 30px', borderRadius: 999, background: bg, border: `2px solid ${COL.line}`, fontFamily: SANS, fontWeight: 700, fontSize: size, color, ...style }}>{children}</div>
);

export const Mono: React.FC<{ children: React.ReactNode; size?: number; color?: string; style?: React.CSSProperties }> = ({ children, size = 24, color = COL.grey, style }) => (
  <div style={{ fontFamily: MONO, fontSize: size, letterSpacing: 3, textTransform: 'uppercase', color, ...style }}>{children}</div>
);

export const Serif: React.FC<{ children: React.ReactNode; size?: number; color?: string; italic?: boolean; style?: React.CSSProperties }> = ({ children, size = 64, color = COL.white, italic, style }) => (
  <div style={{ fontFamily: SERIF, fontSize: size, lineHeight: 1.08, color, fontStyle: italic ? 'italic' : 'normal', letterSpacing: -0.5, ...style }}>{children}</div>
);
