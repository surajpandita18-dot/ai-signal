// S2 · real footage, graded into the Evidence Room look. Sources: Wikimedia Commons + archive.org Prelinger
// (public domain / CC0 / CC BY / CC BY-SA), logged in public/footage/S2/CREDITS.json.
// Footage always sits BEHIND or BESIDE the documents and type: it adds reality, the investigation graphics stay on top.
import React from 'react';
import { AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from 'remotion';
import { FPS, MONO, COL, useT, ease } from '../kit';

const clampOpt = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

export type Grade = { sat?: number; bright?: number; contrast?: number; sepia?: number };
const filterOf = ({ sat = 0.42, bright = 0.6, contrast = 1.12, sepia = 0.08 }: Grade) =>
  `saturate(${sat}) sepia(${sepia}) brightness(${bright}) contrast(${contrast})`;

const src = (file: string) => staticFile(`footage/S2/${file}`);
const isStill = (file: string) => /\.(jpe?g|png)$/i.test(file);

/** Film grain on top of footage, so stills and clips carry the same texture as the backdrop. */
export const Grain: React.FC<{ opacity?: number }> = ({ opacity = 0.09 }) => {
  const f = useCurrentFrame();
  const seed = Math.floor(f / 2) % 8;
  return (
    <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity, mixBlendMode: 'screen', pointerEvents: 'none' }}>
      <filter id={`s2g${seed}`}><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed + 11} /></filter>
      <rect width="100%" height="100%" filter={`url(#s2g${seed})`} />
    </svg>
  );
};

/** A graded clip or still, full frame, visible in [s, e). trim = seconds into the source at s; rate = playback speed.
 *  opacity may be a function of t. mask = CSS mask-image. Stills are detected by extension. */
export const Footage: React.FC<{
  file: string; s: number; e: number; trim?: number; rate?: number; fade?: number; fadeOut?: number; opacity?: number | ((t: number) => number);
  grade?: Grade; push?: number; zoom?: number; origin?: string; objPos?: string; drift?: [number, number]; offset?: [number, number]; blur?: number;
  style?: React.CSSProperties; scrim?: string; mask?: string; grain?: number;
}> = ({ file, s, e, trim = 0, rate = 1, fade = 0.4, fadeOut, opacity = 1, grade = {}, push = 0.05, zoom = 1, origin = '50% 50%', objPos = '50% 50%',
  drift = [0, 0], offset = [0, 0], blur = 0, style, scrim, mask, grain = 0.08 }) => {
  const t = useT();
  if (t < s - 0.04 || t > e + 0.04) return null;
  const fo = fadeOut ?? fade;
  const a = Math.min(fade ? ease(t, s, s + fade) : 1, fo ? 1 - ease(t, e - fo, e) : 1);
  const o = typeof opacity === 'function' ? opacity(t) : opacity;
  const p = interpolate(t, [s, e], [0, 1], clampOpt);
  const z = zoom * (1 + push * p);
  const media: React.CSSProperties = { width: '100%', height: '100%', objectFit: 'cover', objectPosition: objPos, filter: filterOf(grade) + (blur ? ` blur(${blur}px)` : '') };
  const m: React.CSSProperties = mask ? { maskImage: mask, WebkitMaskImage: mask } : {};
  return (
    <AbsoluteFill style={{ opacity: a * o, overflow: 'hidden', ...m, ...style }}>
      <AbsoluteFill style={{ transform: `translate(${offset[0] + drift[0] * p}px, ${offset[1] + drift[1] * p}px) scale(${z})`, transformOrigin: origin }}>
        {isStill(file) ? (
          <Img src={src(file)} style={media} />
        ) : (
          <Sequence from={Math.round(s * FPS)} durationInFrames={Math.max(1, Math.round((e - s) * FPS) + 3)} layout="none">
            <OffthreadVideo src={src(file)} muted trimBefore={Math.round(trim * FPS)} playbackRate={rate} style={media} />
          </Sequence>
        )}
      </AbsoluteFill>
      {/* evidence-room tint: crush toward the backdrop colour */}
      <AbsoluteFill style={{ background: 'rgba(14,15,18,0.18)', mixBlendMode: 'multiply' }} />
      {grain > 0 && <Grain opacity={grain} />}
      {scrim && <AbsoluteFill style={{ background: scrim }} />}
    </AbsoluteFill>
  );
};

/** Dark scrims so type stays readable over footage. */
export const SCRIM = {
  left: 'linear-gradient(90deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.78) 38%, rgba(14,15,18,0.25) 75%, rgba(14,15,18,0.45) 100%)',
  right: 'linear-gradient(270deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.72) 40%, rgba(14,15,18,0.2) 80%)',
  top: 'linear-gradient(180deg, rgba(14,15,18,0.95) 0%, rgba(14,15,18,0.7) 30%, rgba(14,15,18,0.15) 65%, rgba(14,15,18,0.55) 100%)',
  bottom: 'linear-gradient(0deg, rgba(14,15,18,0.95) 0%, rgba(14,15,18,0.6) 35%, rgba(14,15,18,0.1) 70%)',
  even: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.45) 0%, rgba(14,15,18,0.85) 100%)',
  bands: 'linear-gradient(180deg, rgba(14,15,18,0.92) 0%, rgba(14,15,18,0.45) 22%, rgba(14,15,18,0.12) 42%, rgba(14,15,18,0.35) 66%, rgba(14,15,18,0.95) 82%)',
  heavy: 'rgba(14,15,18,0.62)',
  frame: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.15) 30%, rgba(14,15,18,0.8) 100%)',
};

/** Small mono place line (bottom-right) naming a real building. Not a source line. */
export const PlaceTag: React.FC<{ s: number; e: number; children: React.ReactNode; right?: number; bottom?: number; size?: number }> =
  ({ s, e, children, right = 64, bottom = 96, size = 20 }) => {
    const t = useT();
    if (t < s || t > e) return null;
    const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
    return (
      <div style={{ position: 'absolute', right, bottom, opacity: a * 0.88, fontFamily: MONO, fontSize: size, color: COL.paper2, letterSpacing: 2, textAlign: 'right', textShadow: '0 1px 8px rgba(0,0,0,0.9)', display: 'flex', alignItems: 'center', gap: 10 }}>
        <svg width="14" height="18" viewBox="0 0 14 18"><path d="M7 1 C3.5 1 1 3.6 1 7 C1 11.5 7 17 7 17 C7 17 13 11.5 13 7 C13 3.6 10.5 1 7 1 Z" fill="none" stroke={COL.paper2} strokeWidth="1.6" /><circle cx="7" cy="7" r="2.2" fill={COL.paper2} /></svg>
        {children}
      </div>
    );
  };

/** Archival film inset: a 4:3 gate with sprocket holes, gate weave and flicker. For SD archive footage that must not go full-bleed. */
export const FilmGate: React.FC<{ file: string; s: number; e: number; trim?: number; w: number; rot?: number; label?: string; grade?: Grade; objPos?: string; zoom?: number }> =
  ({ file, s, e, trim = 0, w, rot = 0, label, grade = { sat: 0, bright: 0.86, contrast: 1.22, sepia: 0.14 }, objPos = '50% 50%', zoom = 1.04 }) => {
    const t = useT();
    const f = useCurrentFrame();
    const h = Math.round(w * 0.75);
    const weave = Math.sin(f * 1.7) * 0.8 + Math.sin(f * 0.37) * 0.6;
    const flick = 0.94 + 0.06 * Math.abs(Math.sin(f * 2.3) * Math.cos(f * 0.9));
    const holes = 7;
    const rail = 34;
    return (
      <div style={{ width: w + rail * 2, transform: `rotate(${rot}deg)` }}>
        <div style={{ position: 'relative', width: w + rail * 2, height: h + 28, background: '#08090B', boxShadow: '0 30px 80px rgba(0,0,0,0.65)', borderRadius: 4 }}>
          {[0, 1].map((side) => (
            <div key={side} style={{ position: 'absolute', top: 14, [side ? 'right' : 'left']: 8, height: h, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              {Array.from({ length: holes }).map((_, i) => <div key={i} style={{ width: 18, height: 26, borderRadius: 4, background: '#2A2C31' }} />)}
            </div>
          ))}
          <div style={{ position: 'absolute', left: rail, top: 14, width: w, height: h, overflow: 'hidden', background: '#111', borderRadius: 10 }}>
            <div style={{ position: 'absolute', inset: 0, transform: `translate(${weave}px, ${weave * 0.6}px) scale(${zoom + 0.03 * interpolate(t, [s, e], [0, 1], clampOpt)})`, filter: `brightness(${flick})` }}>
              <Sequence from={Math.round(s * FPS)} durationInFrames={Math.max(1, Math.round((e - s) * FPS) + 3)} layout="none">
                <OffthreadVideo src={src(file)} muted trimBefore={Math.round(trim * FPS)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: objPos, filter: filterOf(grade) }} />
              </Sequence>
            </div>
            <Grain opacity={0.14} />
            <div style={{ position: 'absolute', inset: 0, boxShadow: 'inset 0 0 70px rgba(0,0,0,0.75)', borderRadius: 10 }} />
          </div>
        </div>
        {label && <div style={{ fontFamily: MONO, fontSize: 20, letterSpacing: 3, color: COL.grey, marginTop: 14, textAlign: 'right' }}>{label}</div>}
      </div>
    );
  };
