// S3 · real footage, graded into the Evidence Room look. Clips are Pexels / Wikimedia Commons (see public/footage/S3/CREDITS.json).
import React from 'react';
import { AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, staticFile } from 'remotion';
import { FPS, MONO, COL, useT, ease } from '../kit';
import { clampOpt } from './S3-ui';

export type Grade = { sat?: number; bright?: number; contrast?: number; sepia?: number };
const filterOf = ({ sat = 0.45, bright = 0.62, contrast = 1.12, sepia = 0.08 }: Grade) =>
  `saturate(${sat}) sepia(${sepia}) brightness(${bright}) contrast(${contrast})`;

/** A graded clip (or still) visible in [s, e). trim = seconds into the source at s. push = scale change over the window.
 *  opacity can be a number or a function of t (for crossfades driven by the voice). */
export const Footage: React.FC<{
  file: string; s: number; e: number; trim?: number; fade?: number; opacity?: number | ((t: number) => number);
  grade?: Grade; push?: number; zoom?: number; origin?: string; objPos?: string; drift?: [number, number]; offset?: [number, number]; flip?: boolean; blur?: number;
  still?: boolean; style?: React.CSSProperties; scrim?: string;
}> = ({ file, s, e, trim = 0, fade = 0.4, opacity = 1, grade = {}, push = 0.05, zoom = 1, origin = '50% 50%', objPos = '50% 50%',
  drift = [0, 0], offset = [0, 0], flip, blur = 0, still, style, scrim }) => {
  const t = useT();
  if (t < s - 0.04 || t > e + 0.04) return null;
  const a = Math.min(fade ? ease(t, s, s + fade) : 1, fade ? 1 - ease(t, e - fade, e) : 1);
  const o = typeof opacity === 'function' ? opacity(t) : opacity;
  const p = interpolate(t, [s, e], [0, 1], clampOpt);
  const z = zoom * (1 + push * p);
  const media: React.CSSProperties = { width: '100%', height: '100%', objectFit: 'cover', objectPosition: objPos, filter: filterOf(grade) + (blur ? ` blur(${blur}px)` : '') };
  const from = Math.round(s * FPS);
  return (
    <AbsoluteFill style={{ opacity: a * o, overflow: 'hidden', ...style }}>
      <AbsoluteFill style={{ transform: `translate(${offset[0] + drift[0] * p}px, ${offset[1] + drift[1] * p}px) scale(${z})${flip ? ' scaleX(-1)' : ''}`, transformOrigin: origin }}>
        {still ? (
          <Img src={staticFile(`footage/S3/${file}`)} style={media} />
        ) : (
          <Sequence from={from} durationInFrames={Math.max(1, Math.round((e - s) * FPS) + 3)} layout="none">
            <OffthreadVideo src={staticFile(`footage/S3/${file}`)} muted trimBefore={Math.round(trim * FPS)} style={media} />
          </Sequence>
        )}
      </AbsoluteFill>
      {/* evidence-room tint: crush toward the backdrop colour, keep a cold cast */}
      <AbsoluteFill style={{ background: 'rgba(14,15,18,0.18)', mixBlendMode: 'multiply' }} />
      {scrim && <AbsoluteFill style={{ background: scrim }} />}
    </AbsoluteFill>
  );
};

/** Dark scrims so type stays readable over footage. */
export const SCRIM = {
  left: 'linear-gradient(90deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.78) 38%, rgba(14,15,18,0.25) 75%, rgba(14,15,18,0.45) 100%)',
  right: 'linear-gradient(270deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.7) 40%, rgba(14,15,18,0.2) 80%)',
  bottom: 'linear-gradient(0deg, rgba(14,15,18,0.95) 0%, rgba(14,15,18,0.6) 35%, rgba(14,15,18,0.1) 70%)',
  even: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.45) 0%, rgba(14,15,18,0.82) 100%)',
  heavy: 'rgba(14,15,18,0.62)',
};

/** Small mono location/credit line (bottom-right), for footage that needs a place or an attribution. */
export const PlaceTag: React.FC<{ s: number; e: number; children: React.ReactNode; right?: number; bottom?: number; size?: number }> =
  ({ s, e, children, right = 64, bottom = 52, size = 20 }) => {
    const t = useT();
    if (t < s || t > e) return null;
    const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
    return (
      <div style={{ position: 'absolute', right, bottom, opacity: a * 0.85, fontFamily: MONO, fontSize: size, color: COL.grey, letterSpacing: 1, textAlign: 'right' }}>
        {children}
      </div>
    );
  };
