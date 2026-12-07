// INTRO · ThinkSafari brand open (plays after the cold open's "Here's what I found.", before "Her name online is Lapine.").
// Three beats, all timed from props (seconds from the start of this component):
//   nameAt  · "I'm Suraj Pandita, an AI product manager."      → his portrait develops (warm B&W, grain, push-in) + small-caps name card + SP monogram
//   brandAt · "On ThinkSafari, I dig into how AI actually works…" → THINKSAFARI is drawn in ink, a dotted trail runs to a field compass
//   photoAt · "This one starts with a photo."                    → the needle swings left, the page clears, an empty dashed photo frame is drawn
// The last frame matches the first frame of the story scene (S1-artist "Name"): same dashed frame at (300, 290, 380×480), scale 1.
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame } from 'remotion';
import { COL, MONO, W, Backdrop, Vignette, useT, ease, outE, lerp } from '../kit';
import { BRAND, INTER, NEWS, Wordmark, WORDMARK_UNITS, Trail, Compass, swing, Monogram, FilmGrain, InkLine, handStroke, useBrandFonts } from './brand';

export type IntroProps = { dur?: number; nameAt?: number; brandAt?: number; photoAt?: number };
export const INTRO_DEFAULTS = { dur: 9.5, nameAt: 0.6, brandAt: 3.4, photoAt: 7.6 };

const lin = (x: number) => x;
const BG = (a: number) => `rgba(14,15,18,${a})`;

// ---------- beat 1 · portrait ----------
const Portrait: React.FC<{ nameAt: number; brandAt: number }> = ({ nameAt, brandAt }) => {
  const t = useT(); const f = useCurrentFrame();
  const dev = ease(t, nameAt - 0.35, nameAt + 1.3, outE); // the print "develops"
  const out = ease(t, brandAt - 0.15, brandAt + 0.8);
  if (dev <= 0 || out >= 1) return null;
  const push = 1.0 + 0.07 * ease(t, nameAt - 0.35, brandAt + 0.8, lin);
  const flicker = 1 + 0.018 * Math.sin(f * 1.7) * Math.sin(f * 0.37 + 1);
  const mask = 'linear-gradient(90deg, transparent 0%, rgba(0,0,0,0.25) 12%, rgba(0,0,0,0.8) 30%, #000 44%)';
  const maskB = 'linear-gradient(0deg, transparent 0%, rgba(0,0,0,0.5) 10%, #000 30%, #000 86%, rgba(0,0,0,0.7) 100%)';
  return (
    <div style={{ position: 'absolute', left: 900, top: 0, width: 1020, height: 1080, overflow: 'hidden', opacity: dev * (1 - out), transform: `translateX(${out * 70}px)`, WebkitMaskImage: mask, maskImage: mask }}>
      <div style={{ position: 'absolute', inset: 0, WebkitMaskImage: maskB, maskImage: maskB }}>
        <Img src={staticFile('brand/suraj_portrait_graded.jpg')}
          style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 30%', transform: `scale(${push}) translate(${Math.sin(f * 0.9) * 0.4}px, 0)`, transformOrigin: '60% 42%',
            filter: `brightness(${(0.35 + 0.72 * dev) * flicker}) contrast(1.04) blur(${(1 - dev) * 6}px)` }} />
      </div>
    </div>
  );
};

const NameCard: React.FC<{ nameAt: number; brandAt: number }> = ({ nameAt, brandAt }) => {
  const t = useT();
  const out = ease(t, brandAt - 0.3, brandAt + 0.2);
  if (t < nameAt - 0.05 || out >= 1) return null;
  const mono = ease(t, nameAt, nameAt + 0.5, outE);
  const wipe = ease(t, nameAt + 0.2, nameAt + 0.95, outE);
  const under = ease(t, nameAt + 0.8, nameAt + 1.45);
  const role = ease(t, nameAt + 1.15, nameAt + 1.7, outE);
  const u = handStroke('M150 640 C 330 632, 520 646, 800 634', 3, 1.6);
  return (
    <AbsoluteFill style={{ opacity: 1 - out }}>
      <div style={{ position: 'absolute', left: 150, top: 410, opacity: mono, transform: `translateY(${(1 - mono) * 14}px)` }}><Monogram size={92} /></div>
      <div style={{ position: 'absolute', left: 150, top: 548, clipPath: `inset(-20% ${100 - wipe * 100}% -20% 0)` }}>
        <div style={{ fontFamily: INTER, fontWeight: 600, fontSize: 66, letterSpacing: '0.12em', color: BRAND.paper, whiteSpace: 'nowrap' }}>SURAJ PANDITA</div>
      </div>
      <InkLine stroke={u} p={under} color={BRAND.oxbloodInk} width={5} />
      <div style={{ position: 'absolute', left: 152, top: 672, opacity: role, transform: `translateY(${(1 - role) * 12}px)`, fontFamily: INTER, fontWeight: 500, fontSize: 32, letterSpacing: '0.3em', color: 'rgba(237,232,221,0.78)', whiteSpace: 'nowrap' }}>
        AI PRODUCT MANAGER
      </div>
    </AbsoluteFill>
  );
};

// ---------- beat 2 · the wordmark is drawn ----------
const CAP = 150;
const WM_W = (WORDMARK_UNITS.w * CAP) / 100;
const WM_X = (W - WM_W) / 2;
const WM_Y = 330;
const TR_Y = 590;
const CMP = { x: WM_X + WM_W - 40, y: TR_Y - 6, r: 40 };
const FRAME = { x: 300, y: 290, w: 380, h: 480 }; // = S1-artist "Not pictured" frame
const toFrame = (Math.atan2(FRAME.x + FRAME.w / 2 - CMP.x, -(FRAME.y + FRAME.h / 2 - CMP.y)) * 180) / Math.PI;

const BrandBeat: React.FC<{ brandAt: number; photoAt: number }> = ({ brandAt, photoAt }) => {
  const t = useT();
  if (t < brandAt) return null;
  const out = ease(t, photoAt + 0.05, photoAt + 0.45);
  if (t > photoAt + 0.9) return null;
  // on "photo": the trail runs back to where it started (inside the coming photo frame) while the page clears
  const back = ease(t, photoAt, photoAt + 0.7);
  const draw = ease(t, brandAt + 0.1, brandAt + 1.9, lin);
  const trail = ease(t, brandAt + 1.45, brandAt + 2.55, lin);
  const ring = ease(t, brandAt + 2.3, brandAt + 2.8);
  const settle = swing(t, brandAt + 2.62, 205, 58);
  const angle = t < photoAt - 0.2 ? settle + 1.5 * Math.sin(t * 2.2) : swing(t, photoAt - 0.2, settle, toFrame, 3.2, 8);
  const tag1 = ease(t, brandAt + 1.2, brandAt + 1.75, outE);
  const tag2 = ease(t, brandAt + 2.7, brandAt + 3.25, outE);
  const push = 1 + 0.035 * ease(t, brandAt, photoAt, lin) - 0.035 * ease(t, photoAt + 0.2, photoAt + 0.9);
  const a = WM_X + 6, b = CMP.x - CMP.r - 10;
  const d = `M${a} ${TR_Y + 6} C ${a + 190} ${TR_Y - 48}, ${a + 330} ${TR_Y + 50}, ${a + 500} ${TR_Y + 4} C ${a + 660} ${TR_Y - 36}, ${a + 760} ${TR_Y + 44}, ${a + 900} ${TR_Y + 10} C ${a + 1000} ${TR_Y - 14}, ${b - 70} ${TR_Y - 18}, ${b} ${TR_Y - 6}`;
  return (
    <AbsoluteFill style={{ transform: `scale(${push})`, transformOrigin: '50% 48%' }}>
      <Trail d={d} p={trail * (1 - back)} opacity={0.72 * (1 - ease(t, photoAt + 0.6, photoAt + 0.9))} />
      <AbsoluteFill style={{ opacity: 1 - out, transform: `translateY(${-out * 24}px)` }}>
      <Wordmark p={draw} x={WM_X} y={WM_Y} capH={CAP} width={5.4} />
      <Compass cx={CMP.x} cy={CMP.y} r={CMP.r} ring={ring} angle={angle} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 664, textAlign: 'center', fontFamily: NEWS, fontStyle: 'italic', fontWeight: 400, fontSize: 60, color: BRAND.paper, letterSpacing: '-0.005em' }}>
        <span style={{ opacity: tag1, display: 'inline-block', transform: `translateY(${(1 - tag1) * 12}px)` }}>How AI works,</span>{' '}
        <span style={{ opacity: tag2, display: 'inline-block', transform: `translateY(${(1 - tag2) * 12}px)` }}>and who it affects.</span>
      </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// ---------- beat 3 · "This one starts with a photo." → empty photo frame (match cut into the story) ----------
const PhotoBeat: React.FC<{ photoAt: number; dur: number }> = ({ photoAt, dur }) => {
  const t = useT();
  const k = Math.min(1, Math.max(0.45, (dur - photoAt - 0.15) / 1.65)); // compress if the beat is short
  const s0 = photoAt + 0.45 * k;
  if (t < s0) return null;
  const draw = ease(t, s0, s0 + 0.75 * k, outE);
  const settle = ease(t, s0 + 0.8 * k, s0 + 1.2 * k); // bright ink → the story's quiet dashed frame
  const label = ease(t, s0 + 0.55 * k, s0 + 0.95 * k, outE);
  const { x, y, w, h } = FRAME;
  const per = 2 * (w + h);
  const rect = `M${x + 8} ${y} L${x + w - 8} ${y} Q${x + w} ${y} ${x + w} ${y + 8} L${x + w} ${y + h - 8} Q${x + w} ${y + h} ${x + w - 8} ${y + h} L${x + 8} ${y + h} Q${x} ${y + h} ${x} ${y + h - 8} L${x} ${y + 8} Q${x} ${y} ${x + 8} ${y}`;
  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, opacity: 1 - settle }}>
        <mask id="frame-reveal"><path d={rect} fill="none" stroke="#fff" strokeWidth={12} strokeDasharray={per + 10} strokeDashoffset={(per + 10) * (1 - draw)} /></mask>
        <path d={rect} fill="none" stroke={BRAND.ink} strokeOpacity={0.85} strokeWidth={3} strokeDasharray="9 7" mask="url(#frame-reveal)" />
      </svg>
      {/* identical to S1-artist's first frame */}
      <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, border: `3px dashed ${COL.line}`, borderRadius: 8, boxSizing: 'border-box', opacity: settle }} />
      <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: label }}>
        <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 4, textTransform: 'uppercase', color: COL.grey, textAlign: 'center', lineHeight: 1.6 }}>A photo</div>
      </div>
    </AbsoluteFill>
  );
};

export const Intro: React.FC<IntroProps> = (props) => {
  const { dur, nameAt, brandAt, photoAt } = { ...INTRO_DEFAULTS, ...props };
  useBrandFonts();
  const t = useT();
  const grain = lerp(ease(t, nameAt - 0.3, nameAt + 0.6), 0.05, 0.1) * (1 - 0.5 * ease(t, brandAt, brandAt + 0.8));
  return (
    <AbsoluteFill style={{ background: COL.bg }}>
      <Backdrop />
      <Portrait nameAt={nameAt} brandAt={brandAt} />
      <NameCard nameAt={nameAt} brandAt={brandAt} />
      <BrandBeat brandAt={brandAt} photoAt={photoAt} />
      <PhotoBeat photoAt={photoAt} dur={dur} />
      <Vignette />
      <FilmGrain opacity={grain} />
    </AbsoluteFill>
  );
};
