// S1 · real footage, graded into the Evidence Room look.
// Clips are Wikimedia Commons / Prelinger Archives (public domain); see public/footage/S1/CREDITS.json.
import React from 'react';
import { AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, staticFile } from 'remotion';
import { FPS, MONO, COL, useT, ease } from '../kit';

const clampOpt = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

export type Grade = { sat?: number; bright?: number; contrast?: number; sepia?: number };
const filterOf = ({ sat = 0.45, bright = 0.6, contrast = 1.12, sepia = 0.08 }: Grade) =>
  `saturate(${sat}) sepia(${sepia}) brightness(${bright}) contrast(${contrast})`;

/** A graded clip or still visible in [s, e). trim = seconds into the source at s. push = scale change across the window.
 *  opacity may be a number or a function of t (for dims driven by the voice). */
export const Foot: React.FC<{
  file: string; s: number; e: number; trim?: number; fade?: number; opacity?: number | ((t: number) => number);
  grade?: Grade; push?: number; zoom?: number; origin?: string; objPos?: string; drift?: [number, number]; offset?: [number, number];
  blur?: number | ((t: number) => number); style?: React.CSSProperties; scrim?: string;
}> = ({ file, s, e, trim = 0, fade = 0.4, opacity = 1, grade = {}, push = 0.05, zoom = 1, origin = '50% 50%', objPos = '50% 50%',
  drift = [0, 0], offset = [0, 0], blur = 0, style, scrim }) => {
  const t = useT();
  if (t < s - 0.04 || t > e + 0.04) return null;
  const a = Math.min(fade ? ease(t, s, s + fade) : 1, fade ? 1 - ease(t, e - fade, e) : 1);
  const o = typeof opacity === 'function' ? opacity(t) : opacity;
  const b = typeof blur === 'function' ? blur(t) : blur;
  const p = interpolate(t, [s, e], [0, 1], clampOpt);
  const z = zoom * (1 + push * p);
  const media: React.CSSProperties = { width: '100%', height: '100%', objectFit: 'cover', objectPosition: objPos, filter: filterOf(grade) + (b > 0.05 ? ` blur(${b}px)` : '') };
  const still = /\.(jpe?g|png)$/i.test(file);
  return (
    <AbsoluteFill style={{ opacity: a * o, overflow: 'hidden', ...style }}>
      <AbsoluteFill style={{ transform: `translate(${offset[0] + drift[0] * p}px, ${offset[1] + drift[1] * p}px) scale(${z})`, transformOrigin: origin }}>
        {still ? (
          <Img src={staticFile(`footage/S1/${file}`)} style={media} />
        ) : (
          <Sequence from={Math.round(s * FPS)} durationInFrames={Math.max(1, Math.round((e - s) * FPS) + 3)} layout="none">
            <OffthreadVideo src={staticFile(`footage/S1/${file}`)} muted trimBefore={Math.round(trim * FPS)} style={media} />
          </Sequence>
        )}
      </AbsoluteFill>
      {/* evidence-room tint: crush toward the backdrop colour with a cold cast */}
      <AbsoluteFill style={{ background: 'rgba(14,15,18,0.2)', mixBlendMode: 'multiply' }} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.55) 100%)' }} />
      {scrim && <AbsoluteFill style={{ background: scrim }} />}
    </AbsoluteFill>
  );
};

/** Dark scrims so type stays readable over footage. */
export const SCRIM = {
  left: 'linear-gradient(90deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.8) 36%, rgba(14,15,18,0.25) 72%, rgba(14,15,18,0.4) 100%)',
  right: 'linear-gradient(270deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.78) 40%, rgba(14,15,18,0.2) 78%, rgba(14,15,18,0.35) 100%)',
  bottom: 'linear-gradient(0deg, rgba(14,15,18,0.95) 0%, rgba(14,15,18,0.6) 35%, rgba(14,15,18,0.1) 70%)',
  even: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.5) 0%, rgba(14,15,18,0.85) 100%)',
  centre: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.85) 18%, rgba(14,15,18,0.35) 70%, rgba(14,15,18,0.6) 100%)',
  heavy: 'rgba(14,15,18,0.62)',
};

/** Small mono place / archive line, bottom-right (the SourceTag owns bottom-left). */
export const PlaceTag: React.FC<{ s: number; e: number; children: React.ReactNode; right?: number; bottom?: number }> =
  ({ s, e, children, right = 50, bottom = 44 }) => {
    const t = useT();
    if (t < s || t > e) return null;
    const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
    return (
      <div style={{ position: 'absolute', right, bottom, opacity: a * 0.88, fontFamily: MONO, fontSize: 20, color: COL.grey, letterSpacing: 2, textTransform: 'uppercase', zIndex: 45, background: 'rgba(14,15,18,0.7)', padding: '6px 12px', borderRadius: 5 }}>
        {children}
      </div>
    );
  };
