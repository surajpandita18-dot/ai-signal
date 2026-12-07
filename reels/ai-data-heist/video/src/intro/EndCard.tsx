// END CARD · follows "The door was just… open." (the film hard-cuts to black on that line).
// Calm brand outro on the left half; the right half stays empty for YouTube end-screen elements
// (one video tile + one subscribe circle). Pass debug to see the reserved regions; never render the final with debug on.
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { COL, MONO, Backdrop, Vignette, useT, ease, outE } from '../kit';
import { BRAND, INTER, NEWS, Wordmark, WORDMARK_UNITS, Trail, Compass, swing, Monogram, FilmGrain, useBrandFonts } from './brand';

export type EndCardProps = { dur?: number; debug?: boolean };
export const ENDCARD_DEFAULTS = { dur: 14, debug: false };

/** Reserved YouTube end-screen regions (1920×1080 px). Keep everything else out of them. */
export const END_SCREEN = {
  video: { x: 1000, y: 170, w: 800, h: 450 }, // video element (16:9)
  subscribe: { cx: 1400, cy: 835, r: 125 }, // subscribe circle
};

const lin = (x: number) => x;
const L = 140; // left margin
const CAP = 92;
const WM_W = (WORDMARK_UNITS.w * CAP) / 100;
const TR_Y = 470;
const CMP = { x: L + WM_W - 30, y: TR_Y + 6, r: 28 };

export const EndCard: React.FC<EndCardProps> = (props) => {
  const { dur, debug } = { ...ENDCARD_DEFAULTS, ...props };
  useBrandFonts();
  const t = useT();
  const fadeIn = ease(t, 0, 1.0);
  const fadeOut = ease(t, dur - 0.8, dur);
  const draw = ease(t, 0.5, 2.3, lin);
  const trail = ease(t, 1.9, 2.9, lin);
  const ring = ease(t, 2.6, 3.0);
  const needle = swing(t, 2.85, 200, 90) + (t > 4.5 ? 2 * Math.sin((t - 4.5) * 1.6) : 0);
  const p1 = ease(t, 2.4, 2.95, outE), p2 = ease(t, 2.9, 3.45, outE);
  const nm = ease(t, 3.5, 4.0, outE), rl = ease(t, 3.8, 4.3, outE), ig = ease(t, 4.3, 4.8, outE);
  const push = 1 + 0.03 * ease(t, 0, dur, lin);
  const a = L + 4, b = CMP.x - CMP.r - 10;
  const d = `M${a} ${TR_Y + 4} C ${a + 150} ${TR_Y - 34}, ${a + 260} ${TR_Y + 36}, ${a + 400} ${TR_Y + 2} C ${a + 520} ${TR_Y - 26}, ${a + 600} ${TR_Y + 22}, ${b} ${TR_Y - 4}`;
  return (
    <AbsoluteFill style={{ background: COL.bg }}>
      <Backdrop />
      <AbsoluteFill style={{ transform: `scale(${push})`, transformOrigin: `${L}px 540px` }}>
        <Wordmark p={draw} x={L} y={300} capH={CAP} width={5.8} />
        <Trail d={d} p={trail} gap={18} r={3.2} opacity={0.7} march={Math.max(0, t - 3.2) * 7} />
        <Compass cx={CMP.x} cy={CMP.y} r={CMP.r} ring={ring} angle={needle} />
        <div style={{ position: 'absolute', left: L, top: 540, fontFamily: NEWS, fontStyle: 'italic', fontWeight: 400, fontSize: 58, lineHeight: 1.18, color: BRAND.paper }}>
          <div style={{ opacity: p1, transform: `translateY(${(1 - p1) * 12}px)` }}>I dig into how AI works,</div>
          <div style={{ opacity: p2, transform: `translateY(${(1 - p2) * 12}px)` }}>and who it affects.</div>
        </div>
        <div style={{ position: 'absolute', left: L, top: 772, display: 'flex', alignItems: 'center', gap: 26 }}>
          <div style={{ opacity: nm, transform: `translateY(${(1 - nm) * 10}px)` }}><Monogram size={92} /></div>
          <div>
            <div style={{ opacity: nm, fontFamily: INTER, fontWeight: 600, fontSize: 40, letterSpacing: '0.13em', color: BRAND.paper, whiteSpace: 'nowrap' }}>SURAJ PANDITA</div>
            <div style={{ opacity: rl, fontFamily: INTER, fontWeight: 500, fontSize: 28, letterSpacing: '0.26em', color: 'rgba(237,232,221,0.78)', marginTop: 8, whiteSpace: 'nowrap' }}>AI PRODUCT MANAGER</div>
          </div>
        </div>
        <div style={{ position: 'absolute', left: L, top: 922, opacity: ig * 0.9, fontFamily: INTER, fontWeight: 500, fontSize: 30, letterSpacing: '0.02em', color: COL.grey }}>
          Instagram <span style={{ color: BRAND.paper }}>@thinksafari</span>
        </div>
      </AbsoluteFill>
      {debug && <EndScreenGuides />}
      <Vignette />
      <FilmGrain opacity={0.06} />
      <AbsoluteFill style={{ background: '#000', opacity: Math.max(1 - fadeIn, fadeOut), pointerEvents: 'none' }} />
    </AbsoluteFill>
  );
};

const EndScreenGuides: React.FC = () => {
  const { video: v, subscribe: s } = END_SCREEN;
  const tag: React.CSSProperties = { fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: '#7FD0FF', textTransform: 'uppercase' };
  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      <div style={{ position: 'absolute', left: v.x, top: v.y, width: v.w, height: v.h, border: '3px dashed #7FD0FF', boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'rgba(127,208,255,0.06)' }}>
        <span style={tag}>YouTube · video element</span>
      </div>
      <div style={{ position: 'absolute', left: s.cx - s.r, top: s.cy - s.r, width: s.r * 2, height: s.r * 2, borderRadius: '50%', border: '3px dashed #7FD0FF', boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'rgba(127,208,255,0.06)' }}>
        <span style={{ ...tag, fontSize: 20 }}>subscribe</span>
      </div>
      <div style={{ position: 'absolute', left: 960, top: 0, bottom: 0, width: 2, background: 'rgba(127,208,255,0.35)' }} />
    </AbsoluteFill>
  );
};
