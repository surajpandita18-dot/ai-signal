import React from 'react';
import { AbsoluteFill, Sequence, useCurrentFrame, interpolate, spring } from 'remotion';
import { C, SANS, SERIF, MONO, FontFace, Doodle, clamp01, easeIO, ease } from './ui';
import { WORDS, SCENES, FPS, DURATION, LINES } from './timing';
import { SCENE_COMPONENTS } from './scenes';

export { DURATION };

// ---------- background ----------
const Grid: React.FC = () => {
  const f = useCurrentFrame();
  const cta = SCENES.find((s) => s.id === 'cta')!;
  const g = ease(f, cta.from - 6, cta.from + 14);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{
        backgroundColor: C.bg,
        backgroundImage: `linear-gradient(${C.grid} 1.5px, transparent 1.5px), linear-gradient(90deg, ${C.grid} 1.5px, transparent 1.5px)`,
        backgroundSize: '54px 54px',
      }} />
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(248,248,249,0) 30%, #DCE6FD 78%, #C3D4FB 100%)', opacity: g }} />
    </AbsoluteFill>
  );
};

// ---------- kinetic captions (top) ----------
const Captions: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  let cur = -1;
  for (let i = 0; i < WORDS.length; i++) if (WORDS[i].s <= t + 0.04) cur = i;
  if (cur < 0) return null;
  const cw = WORDS[cur];
  const chunk = WORDS.map((w, i) => ({ ...w, i })).filter((w) => w.line === cw.line && w.chunk === cw.chunk && w.i <= cur);
  const lastInLine = WORDS.filter((w) => w.line === cw.line).slice(-1)[0];
  const isLast = WORDS[WORDS.length - 1] === lastInLine && chunk[chunk.length - 1].i === WORDS.length - 1;
  // fade the chunk out if there is a long silence after it (but keep the final line)
  const out = isLast ? 0 : clamp01((t - (cw.e + 0.9)) / 0.25);
  return (
    <div style={{
      position: 'absolute', top: 250, left: 70, right: 70, minHeight: 150, display: 'flex', flexWrap: 'wrap',
      justifyContent: 'center', alignItems: 'baseline', columnGap: 16, rowGap: 4, opacity: 1 - out, filter: `blur(${out * 8}px)`,
    }}>
      {chunk.map((w) => {
        const p = clamp01((t - w.s) / 0.2);
        const base: React.CSSProperties = {
          display: 'inline-block', opacity: p, filter: `blur(${(1 - p) * 7}px)`, transform: `translateY(${(1 - p) * 10}px)`,
          fontFamily: SANS, fontSize: 56, letterSpacing: -1, lineHeight: 1.25,
        };
        if (w.style === 's') {
          const bp = clamp01((t - w.s) / 0.3);
          return (
            <span key={w.i} style={{ ...base, position: 'relative', padding: '0 10px' }}>
              <span style={{ position: 'absolute', inset: '8px 0 2px 0', background: C.blueSoft, border: `2.5px solid ${C.blue}77`, borderRadius: 8, clipPath: `inset(0 ${100 - bp * 100}% 0 0)` }} />
              <span style={{ position: 'relative', fontFamily: SERIF, fontStyle: 'italic', fontSize: 66, color: '#1D3A8F', letterSpacing: 0 }}>{w.w}</span>
            </span>
          );
        }
        return <span key={w.i} style={{ ...base, fontWeight: w.style === 'b' ? 700 : 500, color: w.style === 'b' ? C.ink : C.grey }}>{w.w}</span>;
      })}
    </div>
  );
};

// ---------- left progress rail with the doodle ----------
export const STEPS: Record<string, string> = {
  why: 'The problem', folder: 'One folder', code: 'Prompt 01', voice: 'voice.md',
  keyline: 'The key line', topic: 'Prompt 02', result: 'Before / after', feedback: 'Feedback',
};
const STEP_IDS = Object.keys(STEPS);
const NSTEP = STEP_IDS.length;
// A real stepper: one dot per step down the left edge. The doodle walks to the current step's dot and stays there,
// so viewers can see how far along they are. The step label sits in a fixed spot above the stage.
const RX = 62; const Y0 = 640; const GAP = 122; const TR = 18; const PILL_Y = 520;
const dotY = (i: number) => Y0 + i * GAP;

const Rail: React.FC = () => {
  const f = useCurrentFrame();
  const first = SCENES.find((s) => s.id === STEP_IDS[0])!;
  const summary = SCENES.find((s) => s.id === 'summary')!;
  if (f < first.from - 8 || f >= summary.from + 10) return null;
  // index of the latest step scene that has started (holds between steps)
  let stepIdx = 0; let stepFrom = first.from;
  STEP_IDS.forEach((id, i) => { const s = SCENES.find((x) => x.id === id); if (s && f >= s.from) { stepIdx = i; stepFrom = s.from; } });
  const local = f - stepFrom;
  const draw = ease(f, first.from - 8, first.from + 10); // rail draws in on the first step
  const walk = stepIdx > 0 ? easeIO(local, 0, TR) : 1; // walk from the previous dot to this one
  const walking = stepIdx > 0 && local < TR;
  const dy = stepIdx > 0 ? dotY(stepIdx - 1) + (dotY(stepIdx) - dotY(stepIdx - 1)) * walk : dotY(0);
  const bob = walking ? -Math.abs(Math.sin(walk * Math.PI * 2)) * 8 : 0; // little steps while walking
  const ringP = stepIdx > 0 ? clamp01((local - TR + 2) / 14) : clamp01((f - first.from) / 14);
  const pillIn = stepIdx === 0 ? ease(f, first.from, first.from + 10) : 1;
  const swap = stepIdx > 0 ? ease(local, 0, 8) : 1; // old label slides out, new one in
  const fadeOut = 1 - ease(f, summary.from - 4, summary.from + 10);
  const Pill: React.FC<{ i: number; p: number; dir: number }> = ({ i, p, dir }) => (
    <div style={{
      position: 'absolute', left: RX + 34, top: PILL_Y - 22, opacity: p, transform: `translateY(${(1 - p) * 14 * dir}px)`,
      display: 'flex', alignItems: 'center', gap: 10, background: C.blue, color: '#fff', borderRadius: 999,
      padding: '8px 18px 8px 10px', fontFamily: SANS, fontWeight: 700, fontSize: 24, whiteSpace: 'nowrap',
    }}>
      <span style={{ background: 'rgba(255,255,255,0.22)', borderRadius: 999, padding: '2px 10px', fontSize: 20 }}>
        {String(i + 1).padStart(2, '0')}/{String(NSTEP).padStart(2, '0')}
      </span>
      {STEPS[STEP_IDS[i]]}
    </div>
  );
  return (
    <div style={{ position: 'absolute', inset: 0, opacity: fadeOut }}>
      {/* track: grey line through all dots, blue up to the doodle */}
      <div style={{ position: 'absolute', left: RX - 3, top: 0, width: 6, height: Math.min(dotY(NSTEP - 1) + 40, 1920 * draw), background: C.line, borderRadius: 3 }} />
      <div style={{ position: 'absolute', left: RX - 3, top: 0, width: 6, height: Math.min(dy, 1920 * draw), background: C.blue, borderRadius: 3 }} />
      {walking && (
        <div style={{ position: 'absolute', left: RX - 2, top: dotY(stepIdx - 1), height: dy - dotY(stepIdx - 1), borderLeft: `4px dashed ${C.blue}` }} />
      )}
      {STEP_IDS.map((_, i) => {
        const done = i < stepIdx || (i === stepIdx && !walking);
        const appear = ease(f, first.from - 6 + i * 2, first.from + 6 + i * 2);
        return (
          <div key={i} style={{
            position: 'absolute', left: RX - 11, top: dotY(i) - 11, width: 22, height: 22, borderRadius: 22,
            background: done ? C.blue : '#fff', border: `4px solid ${done ? C.blue : C.line}`, opacity: appear,
            transform: `scale(${0.4 + 0.6 * appear})`,
          }} />
        );
      })}
      {ringP > 0 && ringP < 1 && (
        <div style={{ position: 'absolute', left: RX - 22, top: dotY(stepIdx) - 22, width: 44, height: 44, borderRadius: 44, border: `4px solid ${C.blue}`, opacity: 1 - ringP, transform: `scale(${0.6 + ringP * 1.1})` }} />
      )}
      <div style={{ position: 'absolute', left: RX - 34, top: dy - 34 + bob, opacity: draw }}>
        <Doodle size={68} />
      </div>
      {stepIdx > 0 && swap < 1 && <Pill i={stepIdx - 1} p={1 - swap} dir={-1} />}
      <Pill i={stepIdx} p={pillIn * swap} dir={1} />
    </div>
  );
};


// ---------- hand-written nudges in the pauses (data/pace.py adds the pauses) ----------
const NUDGES: Record<string, [string, string]> = {
  code: ['tip', 'copy it from the caption'],
  voice: ['the whole trick', 'one file that knows you'],
  keyline: ['screenshot this', 'this line does the work'],
  result: ['same Claude, same topic', 'only the file changed'],
  summary: ['save this', "you'll want it later"],
};
const Nudges: React.FC = () => {
  const f = useCurrentFrame();
  const i = LINES.findIndex((l, k) => NUDGES[l.scene] && k < LINES.length - 1 && f >= Math.round((l.e + 0.12) * FPS) && f < Math.round((LINES[k + 1].s - 0.1) * FPS));
  if (i < 0) return null;
  const l = LINES[i]; const at = Math.round((l.e + 0.12) * FPS); const end = Math.round((LINES[i + 1].s - 0.1) * FPS);
  const pop = spring({ frame: f - at, fps: FPS, config: { damping: 12, stiffness: 200 } });
  const out = ease(f, end - 6, end);
  const [kick, text] = NUDGES[l.scene];
  return (
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1515, display: 'flex', justifyContent: 'center', opacity: Math.min(pop, 1 - out) }}>
      <div style={{
        transform: `rotate(-2.5deg) scale(${0.7 + 0.3 * pop}) translateY(${out * -12}px)`, background: '#fff', border: `3px solid ${C.blue}`,
        borderRadius: 22, padding: '14px 30px 16px', boxShadow: `6px 7px 0 ${C.blue}`, textAlign: 'center',
      }}>
        <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 2, textTransform: 'uppercase', color: C.blue, fontWeight: 700 }}>{kick}</div>
        <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 54, color: C.ink, lineHeight: 1.1 }}>{text}</div>
      </div>
    </div>
  );
};

// ---------- scene wrapper: enter + exit ----------
const SceneWrap: React.FC<{ dur: number; children: React.ReactNode }> = ({ dur, children }) => {
  const f = useCurrentFrame();
  const out = ease(f, dur - 7, dur);
  return (
    <AbsoluteFill style={{ opacity: 1 - out, filter: `blur(${out * 6}px)`, transform: `translateY(${-out * 40}px)` }}>
      {children}
    </AbsoluteFill>
  );
};

export const Reel: React.FC = () => (
  <AbsoluteFill style={{ fontFamily: SANS }}>
    <FontFace />
    <Grid />
    {SCENES.map((s, i) => {
      const Comp = SCENE_COMPONENTS[s.id];
      const dur = s.to - s.from;
      return (
        <Sequence key={i} from={s.from} durationInFrames={dur}>
          <SceneWrap dur={i === SCENES.length - 1 ? dur + 100 : dur}><Comp idx={i} dur={dur} /></SceneWrap>
        </Sequence>
      );
    })}
    <Rail />
    <Nudges />
    <Captions />
  </AbsoluteFill>
);
