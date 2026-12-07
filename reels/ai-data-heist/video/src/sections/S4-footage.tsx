// S4 · real footage, graded into the Evidence Room look. Clips and stills are Pexels / Wikimedia Commons / LOC (see public/footage/S4/CREDITS.json).
// Footage always sits BEHIND the documents and type: it adds reality, the investigation graphics stay on top.
import React from 'react';
import { AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, staticFile } from 'remotion';
import { FPS, MONO, COL, useT, ease } from '../kit';

const clampOpt = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

export type Grade = { sat?: number; bright?: number; contrast?: number; sepia?: number };
const filterOf = ({ sat = 0.42, bright = 0.6, contrast = 1.12, sepia = 0.08 }: Grade) =>
  `saturate(${sat}) sepia(${sepia}) brightness(${bright}) contrast(${contrast})`;

/** A graded clip (or still) visible in [s, e). trim = seconds into the source at s; rate = playback speed.
 *  opacity can be a number or a function of t. mask = CSS mask-image (e.g. to keep footage to one band). */
export const Footage: React.FC<{
  file: string; s: number; e: number; trim?: number; rate?: number; fade?: number; fadeOut?: number; opacity?: number | ((t: number) => number);
  grade?: Grade; push?: number; zoom?: number; origin?: string; objPos?: string; drift?: [number, number]; offset?: [number, number]; blur?: number;
  still?: boolean; style?: React.CSSProperties; scrim?: string; mask?: string;
}> = ({ file, s, e, trim = 0, rate = 1, fade = 0.4, fadeOut, opacity = 1, grade = {}, push = 0.05, zoom = 1, origin = '50% 50%', objPos = '50% 50%',
  drift = [0, 0], offset = [0, 0], blur = 0, still, style, scrim, mask }) => {
  const t = useT();
  if (t < s - 0.04 || t > e + 0.04) return null;
  const fo = fadeOut ?? fade;
  const a = Math.min(fade ? ease(t, s, s + fade) : 1, fo ? 1 - ease(t, e - fo, e) : 1);
  const o = typeof opacity === 'function' ? opacity(t) : opacity;
  const p = interpolate(t, [s, e], [0, 1], clampOpt);
  const z = zoom * (1 + push * p);
  const media: React.CSSProperties = { width: '100%', height: '100%', objectFit: 'cover', objectPosition: objPos, filter: filterOf(grade) + (blur ? ` blur(${blur}px)` : '') };
  const from = Math.round(s * FPS);
  const m: React.CSSProperties = mask ? { maskImage: mask, WebkitMaskImage: mask } : {};
  return (
    <AbsoluteFill style={{ opacity: a * o, overflow: 'hidden', ...m, ...style }}>
      <AbsoluteFill style={{ transform: `translate(${offset[0] + drift[0] * p}px, ${offset[1] + drift[1] * p}px) scale(${z})`, transformOrigin: origin }}>
        {still ? (
          <Img src={staticFile(`footage/S4/${file}`)} style={media} />
        ) : (
          <Sequence from={from} durationInFrames={Math.max(1, Math.round((e - s) * FPS) + 3)} layout="none">
            <OffthreadVideo src={staticFile(`footage/S4/${file}`)} muted trimBefore={Math.round(trim * FPS)} playbackRate={rate} style={media} />
          </Sequence>
        )}
      </AbsoluteFill>
      {/* evidence-room tint: crush toward the backdrop colour */}
      <AbsoluteFill style={{ background: 'rgba(14,15,18,0.18)', mixBlendMode: 'multiply' }} />
      {scrim && <AbsoluteFill style={{ background: scrim }} />}
    </AbsoluteFill>
  );
};

/** Dark scrims so type stays readable over footage. */
export const SCRIM = {
  left: 'linear-gradient(90deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.78) 38%, rgba(14,15,18,0.25) 75%, rgba(14,15,18,0.45) 100%)',
  right: 'linear-gradient(270deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.72) 40%, rgba(14,15,18,0.2) 80%)',
  bottom: 'linear-gradient(0deg, rgba(14,15,18,0.95) 0%, rgba(14,15,18,0.6) 35%, rgba(14,15,18,0.1) 70%)',
  even: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.45) 0%, rgba(14,15,18,0.85) 100%)',
  heavy: 'rgba(14,15,18,0.62)',
  frame: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.05) 30%, rgba(14,15,18,0.62) 100%)',
};

/** Small mono place / photo-credit line (bottom-right). */
export const PlaceTag: React.FC<{ s: number; e: number; children: React.ReactNode; right?: number; bottom?: number; size?: number }> =
  ({ s, e, children, right = 64, bottom = 54, size = 19 }) => {
    const t = useT();
    if (t < s || t > e) return null;
    const a = Math.min(ease(t, s, s + 0.3), 1 - ease(t, e - 0.3, e));
    return (
      <div style={{ position: 'absolute', right, bottom, opacity: a * 0.85, fontFamily: MONO, fontSize: size, color: COL.grey, letterSpacing: 1, textAlign: 'right', textShadow: '0 1px 6px rgba(0,0,0,0.8)' }}>
        {children}
      </div>
    );
  };

/** A photo print inside a paper card (object-fit cover, graded). */
export const Print: React.FC<{ file: string; w: number; h: number; still?: boolean; s?: number; e?: number; trim?: number; objPos?: string; grade?: Grade; zoom?: number }> =
  ({ file, w, h, still = true, s = 0, e = 0, trim = 0, objPos = '50% 50%', grade = { sat: 0.5, bright: 0.78, contrast: 1.1, sepia: 0.12 }, zoom = 1 }) => {
    const media: React.CSSProperties = { width: '100%', height: '100%', objectFit: 'cover', objectPosition: objPos, filter: filterOf(grade), transform: `scale(${zoom})` };
    return (
      <div style={{ width: w, height: h, overflow: 'hidden', position: 'relative', background: '#222' }}>
        {still ? <Img src={staticFile(`footage/S4/${file}`)} style={media} /> : (
          <Sequence from={Math.round(s * FPS)} durationInFrames={Math.max(1, Math.round((e - s) * FPS) + 3)} layout="none">
            <OffthreadVideo src={staticFile(`footage/S4/${file}`)} muted trimBefore={Math.round(trim * FPS)} style={media} />
          </Sequence>
        )}
        <div style={{ position: 'absolute', inset: 0, boxShadow: 'inset 0 0 40px rgba(0,0,0,0.45)' }} />
      </div>
    );
  };
