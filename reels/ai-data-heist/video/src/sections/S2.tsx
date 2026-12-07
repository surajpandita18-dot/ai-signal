// Section S2 · REC 04 · Chapter 2 "The Shadow Library" · global 180.2s → 344.9s.
// Uses only ../kit plus local helpers in ./S2-parts. Every visual beat is keyed to a spoken word.
import React from 'react';
import { AbsoluteFill, interpolate } from 'remotion';
import {
  COL, SERIF, SANS, MONO, useT, ease, outE, io, lerp, wordAt, L,
  Kicker, Headline, Bold, SourceTag, Paper, Highlight, Redact, QuoteCard, ChapterCard, Counter, Stamp, BlurTile,
} from '../kit';
import { P, rise, abs, rnd, Shelf, Spine, TorrentPanel, Plate, TextLines, Mark, BooksMini, useSpring, spineColor } from './S2-parts';
import { Footage, FilmGate, PlaceTag, SCRIM } from './S2-footage';

const S0 = 180.2;
const S_END = 344.9;
/** word time: first spoken `word` at/after roughly `near` seconds (falls back to `near`). */
const W = (word: string, near: number) => {
  const v = wordAt(word, near - 0.3);
  return Math.abs(v - near) < 1 ? v : near;
};
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

/**
 * Local Shot (same look as the kit Shot) that CUTS instead of cross-dissolving.
 * Neighbouring shots below overlap by 0.2 s; the cut lands in the middle of that overlap.
 * The incoming shot softens in over ~2 frames on top of the outgoing one (no black frame,
 * no long double exposure of paper over paper). `fin={0}` = a true hard cut.
 */
const Shot: React.FC<{ s: number; e: number; fade?: number; fin?: number; push?: number; origin?: string; children: React.ReactNode; style?: React.CSSProperties; keepEnd?: boolean }> =
  ({ s, e, fin = 0.07, push = 0.04, origin = '50% 50%', children, style, keepEnd }) => {
    const t = useT();
    const S = s + 0.1;
    const E = keepEnd ? e : e - 0.1 + 0.07;
    if (t < S - 0.001 || t >= E) return null;
    const a = fin > 0 ? ease(t, S, S + fin) : 1;
    const z = 1 + push * interpolate(t, [s, e], [0, 1], clamp);
    return <AbsoluteFill style={{ opacity: a, transform: `scale(${z})`, transformOrigin: origin, ...style }}>{children}</AbsoluteFill>;
  };

// ======================================================================
// B · Fair use, explained (183.2 – 197.6)
// ======================================================================
const FairTitle: React.FC = () => {
  const t = useT();
  const a = W('Fair', 183.18);
  const law = W('law', 184.8);
  return (
    <Shot s={183.32} e={185.5} push={0.06}>
      {/* real place under the first line of the chapter: a long corridor of stacks, pushing in toward the vanishing point */}
      <Footage file="s2_img_library_stacks.jpg" s={183.32} e={185.5} fade={0.5} fadeOut={0.15} zoom={1.12} push={0.14} origin="34% 32%" objPos="50% 30%" opacity={0.62}
        grade={{ sat: 0.38, bright: 0.62, contrast: 1.18 }} scrim="radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.78) 0%, rgba(14,15,18,0.5) 45%, rgba(14,15,18,0.86) 100%)" />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ textAlign: 'center' }}>
          <Headline size={210} style={rise(P(t, a, 0.6), 40)}>Fair use</Headline>
          <div style={{ height: 4, width: 640 * P(t, a + 0.4, 0.9), background: COL.paper2, margin: '30px auto 0', opacity: 0.5 }} />
          <div style={{ marginTop: 30, ...rise(P(t, W('rule', 184.18))) }}>
            <Kicker color={COL.paper2} style={{ fontSize: 30, letterSpacing: 6 }}>A rule in American <span style={{ color: P(t, law) > 0.5 ? COL.white : COL.paper2 }}>law</span></Kicker>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const FairCopy: React.FC = () => {
  const t = useT();
  const copy = W('copy', 186.08);
  const without = W('without', 186.94);
  const slide = P(t, copy, 0.9);
  const red = P(t, without, 0.35);
  const page = (label: string, isCopy: boolean) => (
    <div style={{ width: 520, height: 660, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55)', padding: 48, boxSizing: 'border-box',
      outline: isCopy ? `${6 * red}px solid rgba(229,72,77,${red})` : undefined }}>
      <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: COL.inkSoft }}>{label}</div>
      <div style={{ fontFamily: SERIF, fontSize: 52, color: COL.ink, marginTop: 18, lineHeight: 1.05 }}>Someone’s work</div>
      <div style={{ marginTop: 34 }}><TextLines n={12} seed={3} /></div>
    </div>
  );
  return (
    <Shot s={185.3} e={189.15} fade={0.2} push={0.04}>
      <AbsoluteFill>
        <div style={{ ...abs(0, 96, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={84} style={rise(P(t, W('lets', 185.62)))}>
            Copy someone’s work <span style={{ color: COL.red, opacity: red, fontStyle: 'italic' }}>without permission</span>
          </Headline>
        </div>
        <div style={{ ...abs(960 - 260 - 300 * slide, 300 + 0), transform: 'rotate(-1.5deg)' }}>{page('ORIGINAL', false)}</div>
        <div style={{ ...abs(960 - 260 + 300 * slide, 312 + 0), transform: `rotate(${1.5 * slide}deg)`, opacity: slide }}>{page('COPY', true)}</div>
        <div style={{ ...abs(960 + 300 * slide - 230, 820), opacity: red }}>
          <Stamp at={without} text="NO PERMISSION" size={50} rot={-7} />
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const FairRules: React.FC = () => {
  const t = useT();
  const items: [string, number][] = [
    ['Criticism', W('criticism', 189.16)],
    ['Research', W('research', 189.88)],
    ['Making something genuinely new', W('genuinely', 191.22)],
  ];
  const asLong = W('as', 192.62);
  const steal = W('steal', 193.9);
  const hp = ease(t, steal, W('market', 194.78) + 0.4, outE);
  return (
    <Shot s={188.95} e={196.25} fade={0.2} push={0.05} origin="50% 40%">
      <Paper w={1320} h={800} rot={-0.8} pad={70}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>FAIR USE · ALLOWED IN SOME CASES</div>
        <div style={{ marginTop: 40, display: 'flex', flexDirection: 'column', gap: 30 }}>
          {items.map(([label, at], i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 30, ...rise(P(t, at - 0.1), 20) }}>
              <Mark ok p={ease(t, at, at + 0.4)} size={64} />
              <div style={{ fontFamily: SERIF, fontSize: 70, color: COL.ink }}>{label}</div>
            </div>
          ))}
        </div>
        <div style={{ height: 2, background: 'rgba(22,22,26,0.2)', margin: '44px 0 34px', width: `${100 * P(t, asLong, 0.6)}%` }} />
        <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 62, color: COL.ink, ...rise(P(t, asLong), 16) }}>
          …as long as it doesn’t <Highlight p={hp} color="rgba(229,72,77,0.38)">steal the original’s market.</Highlight>
        </div>
      </Paper>
    </Shot>
  );
};

const CaseByCase: React.FC = () => {
  const t = useT();
  const j = W('decide', 196.26) - 0.2;
  return (
    <Shot s={196.05} e={197.9} fade={0.2} push={0.05}>
      <AbsoluteFill>
        <div style={{ ...abs(0, 150, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={96} style={rise(P(t, j))}>Judges decide <span style={{ fontStyle: 'italic' }}>case by case.</span></Headline>
        </div>
        <div style={{ ...abs(0, 420, { width: 1920, display: 'flex', justifyContent: 'center', gap: 44 }) }}>
          {[0, 1, 2, 3, 4].map((i) => {
            const p = P(t, j + 0.2 + i * 0.16, 0.4);
            return (
              <div key={i} style={{ width: 250, height: 330, position: 'relative', ...rise(p, 60) }}>
                <div style={{ position: 'absolute', left: 0, top: 0, width: 110, height: 34, background: '#C9B98F', borderRadius: '8px 8px 0 0' }} />
                <div style={{ position: 'absolute', left: 0, top: 28, right: 0, bottom: 0, background: 'linear-gradient(180deg,#D8C99F,#C2B184)', borderRadius: '0 8px 8px 8px', boxShadow: '0 24px 50px rgba(0,0,0,0.5)', padding: 26, boxSizing: 'border-box' }}>
                  <div style={{ fontFamily: MONO, fontSize: 22, color: COL.inkSoft, letterSpacing: 2 }}>CASE {String(i + 1).padStart(2, '0')}</div>
                  <div style={{ fontFamily: SERIF, fontSize: 150, color: 'rgba(22,22,26,0.55)', textAlign: 'center', marginTop: 10 }}>?</div>
                </div>
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// C · AI companies needed books (197.84 – 203.3)
// ======================================================================
const NeededBooks: React.FC = () => {
  const t = useT();
  const s = 197.7, e = 203.65;
  const x = interpolate(t, [s, e], [-60, -520], clamp);
  const words: [string, number][] = [['Long.', W('long', 199.5)], ['Edited.', W('edited', 199.88)], ['Carefully written.', W('carefully', 200.36)]];
  const best = W('best', 201.62) - 0.14;
  const swap = P(t, best, 0.4);
  const lift = ease(t, best, best + 0.7, outE);
  const gateIn = W('long', 199.5) - 0.35;
  return (
    <Shot s={s} e={e} fade={0.2} push={0.04} origin="50% 70%">
      <AbsoluteFill>
        <div style={{ ...abs(140, 110) }}>
          <Headline size={104} style={rise(P(t, W('companies', 198.04)))}>AI companies needed <span style={{ fontStyle: 'italic', color: COL.paper }}>books.</span></Headline>
          <div style={{ position: 'relative', height: 90, marginTop: 26 }}>
            <div style={{ display: 'flex', gap: 34, opacity: 1 - swap }}>
              {words.map(([w, at], i) => (
                <div key={i} style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 70, color: COL.paper2, ...rise(P(t, at), 18) }}>{w}</div>
              ))}
            </div>
            <div style={{ position: 'absolute', top: 0, left: 0, fontFamily: SERIF, fontSize: 70, color: COL.white, ...rise(swap, 18) }}>
              The best <Highlight p={ease(t, best + 0.3, best + 1.0)}>teaching material</Highlight> there is.
            </div>
          </div>
        </div>
        <div style={{ ...abs(x, 560) }}>
          <Shelf n={46} seed={1} hMin={260} hMax={400} lift={70 * lift} liftIdx={17} glow={lift} />
        </div>
        {/* 1947 archive film: an edited manuscript handed over, then set in type: the human work inside a book */}
        <div style={{ ...abs(1262, 84), ...rise(P(t, gateIn, 0.5), 40) }}>
          <FilmGate file="s2_vid_makingbooks_manuscript.mp4" s={gateIn - 0.1} e={e} trim={1.4} w={500} rot={1.6} label="ARCHIVE FILM · 1947" />
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// D · Time and money vs. the shortcut (203.44 – 207.9)
// ======================================================================
const Shortcut: React.FC = () => {
  const t = useT();
  const s = 203.45, e = 208.1;
  const buy = W('buying', 203.62);
  const sc = W('shortcut', 207.02);
  const x0 = 250, x1 = 1670, y0 = 640;
  const pts: string[] = [];
  for (let k = 0; k <= 160; k++) {
    const u = k / 160;
    const x = x0 + (x1 - x0) * u;
    const y = y0 + Math.sin(u * Math.PI * 5) * 210 * Math.sin(u * Math.PI);
    pts.push(`${k === 0 ? 'M' : 'L'}${x.toFixed(1)} ${y.toFixed(1)}`);
  }
  const draw = interpolate(t, [buy, sc], [0, 0.72], { ...clamp, easing: io });
  const red = ease(t, sc, sc + 0.35, outE);
  const tag = (label: string, at: number, x: number, y: number) => (
    <div style={{ ...abs(x, y), ...rise(P(t, at), 16), fontFamily: MONO, fontSize: 28, letterSpacing: 4, color: COL.white, background: COL.bg2, border: `2px solid ${COL.line}`, borderRadius: 30, padding: '10px 24px' }}>{label}</div>
  );
  return (
    <Shot s={s} e={e} fade={0.2} push={0.04}>
      <AbsoluteFill>
        <div style={{ ...abs(0, 100, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={80} style={rise(P(t, W('but', 203.44)))}>Buying millions of books takes <span style={{ fontStyle: 'italic' }}>time and money.</span></Headline>
        </div>
        <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
          <path d={pts.join(' ')} fill="none" stroke={COL.grey} strokeWidth={5} strokeDasharray="2 14" strokeLinecap="round" opacity={0.25} />
          <path d={pts.join(' ')} fill="none" stroke={COL.paper2} strokeWidth={5} pathLength={1} strokeDasharray={`${draw} 1`} strokeLinecap="round" opacity={1 - 0.7 * red} />
          <line x1={x0} y1={y0} x2={x0 + (x1 - x0) * red} y2={y0} stroke={COL.red} strokeWidth={9} strokeLinecap="round" />
          <circle cx={x0} cy={y0} r={16} fill={COL.white} />
          <circle cx={x1} cy={y0} r={16} fill={COL.white} />
        </svg>
        <div style={{ ...abs(x0 - 120, y0 + 40, { width: 240, textAlign: 'center' }) }}><Kicker color={COL.white}>AI company</Kicker></div>
        <div style={{ ...abs(x1 - 140, y0 + 40, { width: 280, textAlign: 'center' }) }}><Kicker color={COL.white}>Millions of books</Kicker></div>
        {tag('TIME', W('time', 205.08), 420, 330)}
        {tag('MONEY', W('money', 205.82) - 0.3, 700, 830)}
        <div style={{ ...abs(0, y0 - 52, { width: 1920, textAlign: 'center' }), opacity: red }}>
          <Bold size={72} color={COL.white} style={{ display: 'inline-block', letterSpacing: 6, background: COL.red, padding: '8px 34px', transform: `scale(${lerp(red, 1.3, 1)})` }}>THE SHORTCUT</Bold>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// E · Pirate libraries (207.96 – 215.4)
// ======================================================================
const PirateLibs: React.FC = () => {
  const t = useT();
  const pl = W('pirate', 207.96);
  const lg = W('libgen', 209.48);
  const b3 = W('books3', 210.7);
  return (
    <Shot s={207.9} e={211.6} fade={0.2} push={0.05}>
      <AbsoluteFill>
        {/* real archive shelving cranked open: rows of hidden files appear (cropped to the left 70%, no person) */}
        <Footage file="s2_vid_archive_shelves.mp4" s={207.9} e={211.6} trim={0.4} fade={0.3} fadeOut={0.15} zoom={1.36} origin="0% 50%" push={0.06} opacity={0.72}
          grade={{ sat: 0.32, bright: 0.58, contrast: 1.2, sepia: 0.1 }}
          scrim="linear-gradient(180deg, rgba(14,15,18,0.82) 0%, rgba(14,15,18,0.55) 40%, rgba(14,15,18,0.5) 65%, rgba(14,15,18,0.85) 100%)" />
        <div style={{ ...abs(0, 170, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={160} italic style={rise(P(t, pl, 0.5), 40)}>Pirate libraries.</Headline>
        </div>
        <div style={{ ...abs(0, 520, { width: 1920, display: 'flex', justifyContent: 'center', gap: 70 }) }}>
          <div style={rise(P(t, lg), 40)}><Plate kicker="Shadow library" name="LibGen" size={116} /></div>
          <div style={rise(P(t, b3), 40)}><Plate kicker="Shadow library" name="Books3" size={116} /></div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const BookWall: React.FC = () => {
  const t = useT();
  const s = 211.4, e = 215.6;
  const mil = W('millions', 211.36);
  const cop = W('copied', 212.02);
  const free = W('free', 213.12);
  const rows = 9, per = 118;
  const fill = interpolate(t, [mil - 0.15, mil + 1.0], [0, rows * per], { ...clamp, easing: outE });
  const dark = ease(t, free - 0.1, free + 0.4);
  const lx = interpolate(t, [free, e], [420, 1500], { ...clamp, easing: io });
  const ly = 470 + Math.sin(t * 1.7) * 60;
  return (
    <Shot s={s} e={e} fade={0.2} push={0.06}>
      <AbsoluteFill>
        <div style={{ ...abs(-20, 20) }}>
          {Array.from({ length: rows }).map((_, r) => (
            <div key={r} style={{ display: 'flex', alignItems: 'flex-end', gap: 2, height: 112, borderBottom: '6px solid #2A231D' }}>
              {Array.from({ length: per }).map((_, c) => {
                const i = r * per + c;
                const ord = c * rows + r; // fills column-wise, left → right
                const on = ord < fill ? 1 : 0;
                return <Spine key={c} i={i + 900} w={12 + rnd(i, 4) * 6} h={70 + rnd(i, 2) * 34} style={{ opacity: on }} />;
              })}
            </div>
          ))}
        </div>
        <AbsoluteFill style={{ background: `radial-gradient(circle at ${lx}px ${ly}px, rgba(5,5,6,0) 0px, rgba(5,5,6,0) 190px, rgba(5,5,6,${0.9 * dark}) 360px)` }} />
        <AbsoluteFill style={{ background: `rgba(5,5,6,${0.45 * (1 - dark)})` }} />
        <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
          <div style={{ textAlign: 'center', opacity: 1 - dark, transform: `scale(${lerp(P(t, mil, 0.5), 1.15, 1)})` }}>
            <Bold size={150} style={{ textShadow: '0 10px 40px rgba(0,0,0,0.9)', opacity: P(t, mil, 0.3) }}>Millions of books</Bold>
            <div style={{ marginTop: 26, display: 'inline-block', background: COL.red, padding: '10px 26px', ...rise(P(t, cop), 14) }}>
              <span style={{ fontFamily: MONO, fontSize: 34, letterSpacing: 4, color: COL.white }}>COPIED WITHOUT PERMISSION</span>
            </div>
          </div>
        </AbsoluteFill>
        <div style={{ ...abs(0, 830, { width: 1920, textAlign: 'center' }), ...rise(P(t, free + 0.1), 20) }}>
          <Headline size={78} style={{ textShadow: '0 6px 30px rgba(0,0,0,1)' }}>Free to anyone who knew <span style={{ fontStyle: 'italic' }}>where to look.</span></Headline>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// F · The Atlantic: Books3, 170,000+ books, LLaMA (215.63 – 226.35)
// ======================================================================
const Atlantic: React.FC = () => {
  const t = useT();
  const s = 215.4, e = 226.9;
  const rev = W('revealed', 217.63);
  const b3 = W('book', 218.35);
  const n = W('170', 219.45);
  const pir = W('pirated', 221.79);
  const used = W('used', 223.05);
  const inc = W('including', 224.61);
  const flow = ease(t, used - 0.2, used + 0.8, outE);
  const intro = P(t, b3 - 0.45, 0.5);
  const dash = -(t * 80) % 40;
  const px = interpolate(t, [s, e], [30, -30], clamp) + lerp(P(t, used - 0.6, 0.8), 380, 0);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        <div style={{ ...abs(0, lerp(intro, 400, 0), { width: 1920, textAlign: 'center' }), opacity: 1 - intro }}>
          {/* rises straight out of the book wall (no empty beat between "where to look" and "In 2023") */}
          <Headline size={124} style={rise(P(t, Math.min(W('2023', 216.23) - 0.3, s + 0.12), 0.45), 30)}>In 2023, <span style={{ fontStyle: 'italic', color: P(t, W('atlantic', 217.29) - 0.1) > 0.5 ? COL.white : 'rgba(244,241,234,0.3)' }}>The Atlantic</span></Headline>
          <Headline size={124} italic color={COL.paper2} style={{ marginTop: 6, ...rise(P(t, rev), 20) }}>revealed…</Headline>
        </div>
        <div style={{ ...abs(130, 92), ...rise(intro) }}>
          <Kicker color={COL.paper2} style={{ fontSize: 28 }}>2023 · The Atlantic reveals</Kicker>
        </div>
        <div style={{ ...abs(150 + px, 190), width: 860, transform: 'rotate(-1.2deg)', ...rise(intro, 60) }}>
          <div style={{ background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55)', padding: '56px 64px', boxSizing: 'border-box', height: 720, position: 'relative' }}>
            <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>DATASET</div>
            <div style={{ fontFamily: SERIF, fontSize: 150, color: COL.ink, lineHeight: 1, marginTop: 6, ...rise(P(t, b3 - 0.1), 20) }}>Books3</div>
            <div style={{ height: 2, background: 'rgba(22,22,26,0.2)', margin: '30px 0 26px' }} />
            <div style={{ opacity: P(t, n - 0.1, 0.3) }}>
              <Counter s={n} dur={1.3} to={170000} suffix="+" size={150} color={COL.ink} />
              <div style={{ fontFamily: SERIF, fontSize: 64, color: COL.ink, marginTop: -6 }}>
                <span style={{ color: P(t, pir) > 0.5 ? COL.red : COL.ink }}>pirated</span> books
              </div>
            </div>
            <div style={{ position: 'absolute', right: 40, bottom: 60 }}>
              <Stamp at={pir} text="PIRATED" size={64} rot={-9} />
            </div>
          </div>
        </div>
        <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
          {[0, 1, 2].map((i) => {
            const y = 470 + i * 70;
            const xEnd = 1010 + (1250 - 1010) * flow;
            return <line key={i} x1={1010} y1={y} x2={xEnd} y2={540} stroke={COL.blue} strokeWidth={5} strokeDasharray="14 10" strokeDashoffset={dash} opacity={flow} />;
          })}
        </svg>
        <div style={{ ...abs(1250, 420), ...rise(flow, 20) }}>
          <div style={{ width: 560, background: COL.bg2, border: `3px solid ${COL.blue}`, borderRadius: 16, padding: '38px 44px', boxSizing: 'border-box', boxShadow: `0 0 ${60 * flow}px rgba(47,98,233,0.35)` }}>
            <Kicker color={COL.blueSoft}>used to train</Kicker>
            <Bold size={96} style={{ marginTop: 8 }}>AI models</Bold>
          </div>
          <div style={{ marginTop: 40, ...rise(P(t, inc), 20) }}>
            <Kicker color={COL.grey}>including</Kicker>
            <div style={{ fontFamily: SERIF, fontSize: 104, color: COL.white, marginTop: 6 }}>
              <Highlight p={ease(t, W('metas', 225.19), W('llama', 225.85) + 0.4)} color="rgba(245,213,71,0.55)">Meta’s LLaMA</Highlight>
            </div>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// G · Authors sued; messages become evidence (227.09 – 231.05)
// ======================================================================
const Sued: React.FC = () => {
  const t = useT();
  const s = 226.7, e = 231.4;
  const sued = W('sued', 227.53);
  const lw = W('lawsuits', 228.57);
  const ev = W('evidence', 230.67) - 0.25;
  const mv = P(t, lw - 0.1, 0.7);
  const bub = P(t, W('internal', 229.29) - 0.1, 0.5);
  const paperize = ease(t, ev, ev + 0.4);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        {/* where the case was filed: the federal courthouse in San Francisco (N.D. Cal.) */}
        <Footage file="s2_img_sf_federal_courthouse.jpg" s={s} e={e} fade={0.25} fadeOut={0.15} zoom={1.1} push={0.08} objPos="50% 40%" drift={[-30, 0]} opacity={0.7} blur={0.6}
          grade={{ sat: 0.35, bright: 0.6, contrast: 1.15 }} scrim={SCRIM.even} />
        <div style={{ ...abs(0, 80, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={92} style={rise(P(t, W('then', 227.09)))}>Then <span style={{ fontStyle: 'italic' }}>authors sued.</span></Headline>
        </div>
        <div style={{ ...abs(lerp(mv, 460, 170), 250), transform: `rotate(${lerp(mv, 0, -1.6)}deg)`, ...rise(P(t, s + 0.15, 0.5), 30) }}>
          <div style={{ width: 1000, height: 640, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55)', padding: '50px 64px', boxSizing: 'border-box', color: COL.ink }}>
            <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, textAlign: 'center', color: COL.inkSoft }}>UNITED STATES DISTRICT COURT<br />NORTHERN DISTRICT OF CALIFORNIA</div>
            <div style={{ display: 'flex', marginTop: 50, gap: 40 }}>
              <div style={{ flex: 1, borderRight: '2px solid rgba(22,22,26,0.3)', paddingRight: 30 }}>
                <div style={{ fontFamily: SERIF, fontSize: 54 }}>Richard Kadrey, et al.,</div>
                <div style={{ fontFamily: MONO, fontSize: 24, marginTop: 6 }}><Highlight p={ease(t, sued - 0.1, sued + 0.5)}>Plaintiffs (authors)</Highlight></div>
                <div style={{ fontFamily: SERIF, fontSize: 48, margin: '22px 0' }}>v.</div>
                <div style={{ fontFamily: SERIF, fontSize: 54 }}>Meta Platforms, Inc.,</div>
                <div style={{ fontFamily: MONO, fontSize: 24, marginTop: 6 }}>Defendant</div>
              </div>
              <div style={{ width: 280, paddingTop: 10 }}>
                <div style={{ fontFamily: MONO, fontSize: 24 }}>COMPLAINT</div>
                <div style={{ marginTop: 30 }}><TextLines n={5} seed={7} /></div>
              </div>
            </div>
          </div>
        </div>
        <div style={{ ...abs(1210, 330), opacity: bub, transform: `translateX(${(1 - bub) * 60}px) rotate(${paperize * 2}deg)` }}>
          <div style={{ width: 520, borderRadius: paperize > 0.5 ? 4 : '28px 28px 28px 6px', padding: '30px 36px', boxSizing: 'border-box',
            background: paperize > 0.5 ? `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})` : '#232631', border: paperize > 0.5 ? 'none' : `2px solid ${COL.line}`, boxShadow: '0 24px 60px rgba(0,0,0,0.5)' }}>
            <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: paperize > 0.5 ? COL.inkSoft : COL.grey }}>INTERNAL MESSAGE</div>
            <div style={{ marginTop: 22 }}><TextLines n={4} seed={2} color={paperize > 0.5 ? 'rgba(22,22,26,0.2)' : 'rgba(237,232,221,0.18)'} h={14} /></div>
          </div>
          <div style={{ marginTop: -24, marginLeft: 120 }}>
            <Stamp at={ev} text="EVIDENCE" size={58} rot={-8} />
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// H · The filing made public in 2025 (231.23 – 237.27)
// ======================================================================
const Filing: React.FC = () => {
  const t = useT();
  const s = 231.2, e = 237.75;
  const pub = W('public', 232.71);
  const law = W('filing', 231.67) + 0.2;
  const showed = W('showed', 234.75) - 0.1;
  const eng = W('engineer', 235.81) - 0.12;
  const y23 = W('2023', 236.71);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.06} origin="50% 55%">
      <Paper w={1240} h={640} rot={0.7} y={40}>
        <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>
          <span>COURT FILING · KADREY v. META</span>
        </div>
        <div style={{ fontFamily: SERIF, fontSize: 64, marginTop: 16, lineHeight: 1.05 }}>Shown by the <Highlight p={ease(t, showed - 0.6, showed + 0.3)}>authors’ lawyers</Highlight></div>
        <div style={{ height: 2, background: 'rgba(22,22,26,0.2)', margin: '26px 0 34px' }} />
        <div style={{ ...rise(P(t, law), 24), background: 'rgba(22,22,26,0.06)', border: '2px solid rgba(22,22,26,0.18)', borderRadius: '24px 24px 24px 6px', padding: '30px 40px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 26, letterSpacing: 2 }}>
            <span style={{ opacity: lerp(P(t, eng), 0.25, 1) }}>FROM: {P(t, eng) > 0.05 ? 'A META ENGINEER' : '██████████'}</span>
            <span style={{ opacity: lerp(P(t, y23), 0.25, 1), background: P(t, y23) > 0.5 ? COL.hi : 'transparent', padding: '0 10px' }}>{P(t, y23) > 0.05 ? 'WRITTEN 2023' : '████'}</span>
          </div>
          <div style={{ marginTop: 26, display: 'flex', flexDirection: 'column', gap: 18 }}>
            <Redact p={ease(t, law + 0.2, law + 0.9)} w={960} h={34} />
            <Redact p={ease(t, law + 0.4, law + 1.1)} w={760} h={34} />
            <Redact p={ease(t, law + 0.6, law + 1.3)} w={520} h={34} />
          </div>
        </div>
      </Paper>
      <div style={{ ...abs(960, 175), whiteSpace: 'nowrap' }}>
        <Stamp at={pub} text="MADE PUBLIC · 2025" size={50} rot={6} />
      </div>
    </Shot>
  );
};

// ======================================================================
// J · Torrent progress; positions (241.17 – 248.23)
// ======================================================================
const Torrent: React.FC = () => {
  const t = useT();
  const s = 240.95, e = 248.6;
  const acc = W('according', 241.17);
  const ahead = W('ahead', 242.59);
  const says = W('says', 244.03) - 0.2;
  const fair = W('fair', 247.57);
  const p = interpolate(t, [acc, fair - 0.4], [0, 1], { ...clamp, easing: Easing2 });
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        {/* where 81.7 TB lands: a real row of server racks, drifting */}
        <Footage file="s2_img_server_row.jpg" s={s} e={e} fade={0.3} fadeOut={0.15} zoom={1.12} push={0.06} drift={[-70, 0]} objPos="50% 45%" opacity={0.6}
          grade={{ sat: 0.25, bright: 0.62, contrast: 1.2, sepia: 0.04 }}
          scrim="linear-gradient(180deg, rgba(14,15,18,0.55) 0%, rgba(14,15,18,0.35) 30%, rgba(14,15,18,0.82) 52%, rgba(14,15,18,0.92) 100%)" />
        <div style={{ ...abs(210, 150), ...rise(P(t, s + 0.1)) }}>
          <TorrentPanel p={p} />
        </div>
        <div style={{ ...abs(210, 560, { width: 1500, display: 'flex' }) }}>
          <div style={{ flex: 1, paddingRight: 60, ...rise(P(t, acc), 24) }}>
            <Kicker color={COL.paper2}>According to the authors</Kicker>
            <Headline size={84} style={{ marginTop: 14 }}>Meta went <span style={{ fontStyle: 'italic', color: P(t, ahead) > 0.5 ? COL.red : COL.white }}>ahead anyway.</span></Headline>
          </div>
          <div style={{ width: 2, background: COL.line, height: 260 * P(t, says, 0.5) }} />
          <div style={{ flex: 1, paddingLeft: 60, ...rise(P(t, says), 24) }}>
            <Kicker color={COL.paper2}>Meta says</Kicker>
            <Headline size={84} style={{ marginTop: 14 }}>Its use was <Highlight p={ease(t, fair, fair + 0.5)} color="rgba(245,213,71,0.45)">fair use.</Highlight></Headline>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// K · Anthropic, 7 million+ pirated books (248.67 – 256.09)
// ======================================================================
const Anthropic7M: React.FC = () => {
  const t = useT();
  const s = 248.4, e = 256.4;
  const only = W('only', 249.41);
  const an = W('anthropic', 250.05);
  const claude = W('claude', 251.31) - 0.2;
  const dl = W('downloaded', 252.17);
  const n = W('7', 253.23);
  const pir = W('pirated', 253.87);
  const judge = W('judge', 255.23) - 0.3;
  const shift = P(t, an - 0.1, 0.6);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        <div style={{ ...abs(0, 80, { width: 1920, textAlign: 'center' }), opacity: 1 - P(t, an - 0.2, 0.4) }}>
          <Headline size={96} style={rise(P(t, s + 0.3))}>Meta wasn’t <span style={{ fontStyle: 'italic', color: P(t, only) > 0.5 ? COL.red : COL.white }}>the only one.</span></Headline>
        </div>
        <div style={{ ...abs(lerp(shift, 700, 130), lerp(shift, 380, 230)), opacity: lerp(shift, 1, 0.38), transform: `scale(${lerp(shift, 1.5, 0.82)})`, transformOrigin: '0 0' }}>
          <Plate kicker="Company" name="Meta" size={120} />
        </div>
        <div style={{ ...abs(700, 210), ...rise(shift, 40) }}>
          <Plate kicker="Company" name="Anthropic" size={130} accent={COL.red} style={{ width: 1000, boxSizing: 'border-box' }} />
          <div style={{ marginTop: 16, ...rise(P(t, claude), 14) }}><Kicker color={COL.grey}>the company that makes Claude</Kicker></div>
        </div>
        <div style={{ ...abs(700, 560), ...rise(P(t, dl), 24) }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 28 }}>
            <svg width="90" height="120" viewBox="0 0 90 120">
              <g transform={`translate(0 ${Math.sin(t * 5) * 5})`}>
                <line x1="45" y1="10" x2="45" y2="76" stroke={COL.blue} strokeWidth="10" strokeLinecap="round" />
                <path d="M18 52 L45 80 L72 52" fill="none" stroke={COL.blue} strokeWidth="10" strokeLinecap="round" strokeLinejoin="round" />
              </g>
              <path d="M8 92 L8 110 L82 110 L82 92" fill="none" stroke={COL.grey} strokeWidth="7" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
            <div style={{ opacity: P(t, n - 0.1, 0.3) }}>
              <Kicker color={COL.blueSoft}>downloaded · more than</Kicker>
              <Counter s={n} dur={1.1} to={7000000} suffix="+" size={160} />
            </div>
          </div>
          <div style={{ fontFamily: SERIF, fontSize: 72, color: COL.white, marginTop: -4, marginLeft: 118, ...rise(P(t, pir), 14) }}>
            <span style={{ color: COL.red }}>pirated</span> books
          </div>
          <div style={{ marginTop: 16, marginLeft: 118, ...rise(P(t, judge), 14) }}>
            <Kicker color={COL.paper2}>— according to the judge in its case</Kicker>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// L · Bought, cut, scanned, thrown away (256.09 – 264.35)
// ======================================================================
const Scanning: React.FC = () => {
  const t = useT();
  const s = 256.2, e = 264.6;
  const later = W('later', 256.09);
  const bought = W('bought', 258.53);
  const cut = W('cut', 260.63);
  const scan = W('scanned', 261.57);
  const threw = W('threw', 263.15);
  const yb = 470; // station baseline top
  // stations appear on their verb (no half-transparent ghosts floating over the footage before then)
  const station = (at: number) => P(t, at - 0.1, 0.35);
  const label = (big: string, small: string, at: number, x: number, w: number, color = COL.white) => (
    <div style={{ ...abs(x, 850, { width: w, textAlign: 'center' }), ...rise(P(t, at), 14) }}>
      <Bold size={46} color={color}>{big}</Bold>
      <div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, letterSpacing: 2, marginTop: 6 }}>{small}</div>
    </div>
  );
  // guillotine
  const drop = ease(t, cut, cut + 0.14, Easing2);
  const bladeY = lerp(drop, 0, 170);
  const fall = Math.max(0, t - (cut + 0.15));
  // pages flying to scanner/server
  const pagesN = 7;
  return (
    <Shot s={s} e={e} fade={0.2} push={0.035}>
      <AbsoluteFill>
        {/* real-footage montage behind the pipeline, cut on each verb: pages turned → used books → the knife → the feeder → the paper heap */}
        <Footage file="s2_vid_book_scanning_gloves.mp4" s={s} e={bought - 0.08} trim={1.2} fade={0.3} fadeOut={0.05} zoom={1.1} push={0.05} objPos="40% 50%" opacity={0.75}
          grade={{ sat: 0.3, bright: 0.56, contrast: 1.2, sepia: 0.12 }} scrim={SCRIM.bands} />
        <Footage file="s2_img_old_book_spines.jpg" s={bought - 0.1} e={cut - 0.12} fade={0.06} fadeOut={0.05} zoom={1.15} push={0.06} drift={[-90, 0]} opacity={0.72}
          grade={{ sat: 0.45, bright: 0.6, contrast: 1.15 }} scrim={SCRIM.bands} />
        <Footage file="s2_vid_makingbooks_bindery.mp4" s={cut - 0.14} e={scan - 0.08} trim={6.75} objPos="50% 28%" fade={0.04} fadeOut={0.05} zoom={1.12} push={0.05} opacity={0.8}
          grade={{ sat: 0, bright: 0.92, contrast: 1.3, sepia: 0.12 }} scrim={SCRIM.bands} />
        <Footage file="s2_vid_sheet_feed_scanner.mp4" s={scan - 0.1} e={threw - 0.08} trim={6.0} fade={0.05} fadeOut={0.05} zoom={1.55} origin="30% 72%" objPos="50% 50%" push={0.06} opacity={0.75}
          grade={{ sat: 0.12, bright: 0.7, contrast: 1.2, sepia: 0.1 }} scrim={SCRIM.bands} />
        <Footage file="s2_img_waste_paper_bales_1973.jpg" s={threw - 0.1} e={e} fade={0.05} fadeOut={0.2} zoom={1.2} push={0.08} objPos="50% 50%" opacity={0.75}
          grade={{ sat: 0.4, bright: 0.62, contrast: 1.18, sepia: 0.2 }} scrim={SCRIM.bands} />
        <div style={{ ...abs(0, 90, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={96} style={{ ...rise(P(t, later)), opacity: Math.min(P(t, later), 1 - P(t, threw - 0.15, 0.25)) }}>Later, it <span style={{ fontStyle: 'italic' }}>changed course.</span></Headline>
        </div>
        {/* on "threw": the headline swaps for the verdict on the paper (kept clear of the source line) */}
        <div style={{ ...abs(0, 112, { width: 1920, textAlign: 'center' }), ...rise(P(t, threw, 0.35), 18) }}>
          <span style={{ fontFamily: MONO, fontSize: 46, letterSpacing: 6, color: COL.white, background: COL.red, padding: '12px 30px' }}>THE PAPER: THROWN AWAY</span>
        </div>
        {/* station 1: used print books */}
        <div style={{ ...abs(170, yb), opacity: station(bought) }}>
          {[0, 1, 2, 3, 4, 5, 6].map((i) => {
            const p = P(t, bought + i * 0.07, 0.4);
            return <div key={i} style={{ width: 330 - (i % 3) * 18, height: 46, marginLeft: (i % 2) * 14, background: `linear-gradient(180deg, rgba(255,255,255,0.08), rgba(0,0,0,0.3)), ${spineColor(i + 40)}`, borderRadius: 4, marginBottom: 4, opacity: p, transform: `translateY(${(1 - p) * -60}px)`, boxShadow: 'inset 0 0 0 1px rgba(0,0,0,0.35)' }} />;
          })}
          <div style={{ ...abs(250, -26), background: '#F5D547', color: COL.ink, fontFamily: MONO, fontSize: 24, fontWeight: 700, padding: '6px 14px', transform: 'rotate(8deg)', opacity: P(t, bought + 0.4) }}>USED</div>
        </div>
        {/* station 2: guillotine */}
        <div style={{ ...abs(690, yb - 80), width: 300, height: 420, opacity: station(cut - 0.3) }}>
          <div style={{ ...abs(0, 0), width: 22, height: 420, background: '#3A3D45' }} />
          <div style={{ ...abs(278, 0), width: 22, height: 420, background: '#3A3D45' }} />
          <div style={{ ...abs(22, 20 + bladeY), width: 256, height: 70, background: 'linear-gradient(180deg,#5A5E68,#9AA0AA)', clipPath: 'polygon(0 0,100% 0,100% 100%,0 70%)' }} />
          <div style={{ ...abs(30, 300), width: 240, height: 90, background: `linear-gradient(180deg, rgba(255,255,255,0.1), rgba(0,0,0,0.3)), ${spineColor(44)}`, borderRadius: 4 }} />
          <div style={{ ...abs(30, 300 + fall * fall * 900), width: 26, height: 90, background: spineColor(45), opacity: t > cut + 0.14 ? Math.max(0, 1 - fall * 1.4) : 0, transform: `rotate(${fall * 120}deg)` }} />
          <div style={{ ...abs(-40, 410), width: 380, height: 12, background: '#2A2D34' }} />
        </div>
        {/* station 3: scanner */}
        <div style={{ ...abs(1130, yb - 20), width: 300, height: 360, opacity: station(scan - 0.2) }}>
          <div style={{ ...abs(40, 20), width: 220, height: 300, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 20px 50px rgba(0,0,0,0.5)', padding: 22, boxSizing: 'border-box' }}>
            <TextLines n={9} seed={5} h={9} gap={14} />
          </div>
          {t > scan - 0.1 && (
            <div style={{ ...abs(20, 20 + ((t - scan) * 520) % 300), width: 260, height: 10, background: COL.blueSoft, boxShadow: `0 0 40px 12px rgba(127,160,245,0.6)` }} />
          )}
        </div>
        {/* pages flying from guillotine into the scanner, then dropping away */}
        {Array.from({ length: pagesN }).map((_, i) => {
          const st = cut + 0.25 + i * 0.22;
          const u = ease(t, st, st + 0.7, io);
          if (t < st) return null;
          const thrown = ease(t, threw + i * 0.05, threw + 0.8 + i * 0.05, Easing2);
          const x = lerp(u, 860, 1180) + i * 6 + thrown * (rnd(i, 3) - 0.5) * 200;
          const y = lerp(u, yb + 140, yb + 20) - Math.sin(u * Math.PI) * 160 + thrown * 700;
          return <div key={i} style={{ ...abs(x, y), width: 140, height: 190, background: COL.paper, boxShadow: '0 10px 30px rgba(0,0,0,0.5)', transform: `rotate(${(1 - u) * (rnd(i, 8) - 0.5) * 60 + thrown * (rnd(i, 9) - 0.5) * 120}deg)`, opacity: u * (1 - ease(t, threw + i * 0.05, threw + 0.45 + i * 0.05)) }} />;
        })}
        {/* station 4: server */}
        <div style={{ ...abs(1560, yb - 20), opacity: station(scan + 0.4) }}>
          <div style={{ width: 230, height: 360, background: '#1A1C22', border: `2px solid ${COL.line}`, borderRadius: 10, padding: 18, boxSizing: 'border-box', display: 'flex', flexDirection: 'column', gap: 12 }}>
            {Array.from({ length: 7 }).map((_, i) => (
              <div key={i} style={{ height: 34, background: '#23262E', borderRadius: 4, display: 'flex', alignItems: 'center', gap: 8, paddingLeft: 12 }}>
                {[0, 1, 2].map((k) => (
                  <div key={k} style={{ width: 9, height: 9, borderRadius: 5, background: COL.blueSoft, opacity: t > scan ? 0.25 + 0.75 * (Math.sin(t * 9 + i * 1.7 + k * 2.3) > 0.2 ? 1 : 0) : 0.15 }} />
                ))}
              </div>
            ))}
          </div>
        </div>
        {/* labels drawn last: the thrown-away pages never pass over them */}
        {label('BOUGHT', 'MILLIONS OF USED PRINT BOOKS', bought, 90, 500)}
        {label('CUT', 'BINDINGS OFF', cut, 590, 500)}
        {label('SCANNED', 'EVERY PAGE', scan, 1030, 500)}
        {label('DIGITISED', '→ AI TRAINING DATA', scan + 0.4, 1425, 500, COL.blueSoft)}
        <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}>
          <line x1={1440} y1={yb + 160} x2={1440 + 110 * P(t, scan + 0.2, 0.5)} y2={yb + 160} stroke={COL.blue} strokeWidth={6} strokeDasharray="12 8" strokeDashoffset={-(t * 60) % 40} />
        </svg>
      </AbsoluteFill>
    </Shot>
  );
};
const Easing2 = (x: number) => x * x; // gravity-ish ease-in

// ======================================================================
// M/N · The June 2025 order, split down the middle (264.35 – 278.75)
// ======================================================================
const Ruling: React.FC = () => {
  const t = useT();
  const s = 264.4, e = 279.05;
  const june = W('june', 265.01);
  const judge = W('judge', 266.35);
  const split = W('split', 268.21);
  const train = W('training', 269.29);
  const fair = W('fair', 272.13);
  const ex = W('exceedingly', 272.69);
  const keep = W('keeping', 275.25);
  const not = W('not', 277.15);
  const line = ease(t, split, split + 0.55, io);
  const sep = ease(t, split + 0.6, split + 1.3, outE);
  const whole = 1 - ease(t, split + 0.55, split + 0.75);
  const content = P(t, train - 0.05, 0.4);
  const rightOn = lerp(P(t, keep - 0.1, 0.4), 0.38, 1);
  const leftOn = lerp(P(t, keep, 0.5), 1, 0.7);
  const halfW = lerp(sep, 500, 840);
  const lx = lerp(sep, 960 - 500, 960 - 840 - 30);
  const rx = lerp(sep, 960, 960 + 30);
  const panel = (x: number, side: 'L' | 'R') => (
    <div style={{ ...abs(x, 200), width: halfW, height: 740, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55)', overflow: 'hidden', padding: '56px 56px', boxSizing: 'border-box', color: COL.ink,
      opacity: side === 'R' ? rightOn : leftOn }}>
      {side === 'L' ? (
        <div style={rise(content, 20)}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>QUESTION 1 · BOUGHT & SCANNED</div>
          <div style={{ fontFamily: SERIF, fontSize: 80, lineHeight: 1.05, marginTop: 20 }}>Training AI on books you bought and scanned</div>
          <div style={{ marginTop: 40, height: 130, whiteSpace: 'nowrap' }}><Stamp at={fair} text="FAIR USE" color={COL.green} size={84} rot={-5} /></div>
          <div style={{ marginTop: 40, fontFamily: SERIF, fontStyle: 'italic', fontSize: 60, ...rise(P(t, ex), 14) }}>
            “<Highlight p={ease(t, ex, ex + 1.0)}>Exceedingly transformative</Highlight>”
          </div>
          <div style={{ fontFamily: MONO, fontSize: 24, color: COL.inkSoft, marginTop: 12, opacity: P(t, ex + 0.4) }}>— JUDGE WILLIAM ALSUP, IN THE ORDER</div>
        </div>
      ) : (
        <div style={rise(content, 20)}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>QUESTION 2 · PIRATED COPIES</div>
          <div style={{ fontFamily: SERIF, fontSize: 80, lineHeight: 1.05, marginTop: 20 }}>Keeping a library of pirated books</div>
          <div style={{ marginTop: 70, whiteSpace: 'nowrap' }}><Stamp at={not} text="NOT FAIR USE" color={COL.red} size={76} rot={-5} /></div>
        </div>
      )}
    </div>
  );
  return (
    <Shot s={s} e={e} fade={0.2} push={0.04}>
      <AbsoluteFill>
        {/* the court that ruled: the order rises over the building, and the building falls away when the order splits */}
        <Footage file="s2_img_sf_federal_courthouse.jpg" s={s} e={split + 1.2} fade={0.25} fadeOut={0.7} zoom={1.25} push={0.07} origin="50% 30%" objPos="50% 25%" drift={[0, 40]}
          opacity={(tt) => lerp(ease(tt, s + 0.4, s + 1.4), 0.85, 0.55)} grade={{ sat: 0.35, bright: 0.62, contrast: 1.15 }} scrim={SCRIM.frame} />
        {whole > 0 && (
          <div style={{ ...abs(460, 200), width: 1000, height: 740, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.55)', padding: '60px 80px', boxSizing: 'border-box', color: COL.ink, opacity: whole, ...rise(P(t, s + 0.45, 0.6), 60) }}>
            <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, textAlign: 'center', color: COL.inkSoft }}>UNITED STATES DISTRICT COURT · N.D. CALIFORNIA</div>
            <div style={{ fontFamily: SERIF, fontSize: 56, textAlign: 'center', marginTop: 30 }}>Bartz v. Anthropic PBC</div>
            <div style={{ fontFamily: SERIF, fontSize: 104, textAlign: 'center', marginTop: 6, lineHeight: 1 }}>Order on Fair Use</div>
            <div style={{ textAlign: 'center', marginTop: 26, fontFamily: MONO, fontSize: 30 }}>
              <Highlight p={ease(t, june, june + 0.6)}>JUNE 23, 2025</Highlight>
            </div>
            <div style={{ textAlign: 'center', marginTop: 16, fontFamily: MONO, fontSize: 24, color: COL.inkSoft, opacity: P(t, judge - 0.1) }}>JUDGE WILLIAM ALSUP</div>
            <div style={{ marginTop: 46 }}><TextLines n={6} seed={11} /></div>
          </div>
        )}
        {whole < 1 && panel(lx, 'L')}
        {whole < 1 && panel(rx, 'R')}
        <div style={{ ...abs(958, 170), width: 5, height: 800 * line, background: COL.red, opacity: 1 - sep * 0.6, boxShadow: '0 0 20px rgba(229,72,77,0.6)' }} />
        <PlaceTag s={s + 0.2} e={split + 0.4}>U.S. DISTRICT COURT, N.D. CAL. · SAN FRANCISCO</PlaceTag>
        {t < split + 1.3 && (
          <div style={{ ...abs(0, 100, { width: 1920, textAlign: 'center' }), opacity: P(t, split - 0.2) * (1 - ease(t, split + 1.4, split + 1.8)) }}>
            <Kicker color={COL.red} style={{ fontSize: 30, letterSpacing: 8 }}>Split down the middle</Kicker>
          </div>
        )}
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// O · Kadrey v. Meta, two days later (278.75 – 292.1)
// ======================================================================
const TwoDays: React.FC = () => {
  const t = useT();
  const s = 278.85, e = 282.75;
  const days = W('days', 279.53);
  const diff = W('different', 280.23);
  const sided = W('sided', 280.95);
  const flip = ease(t, days - 0.1, days + 0.5, outE);
  const tile = (d: string, sub: string, on: number, style: React.CSSProperties) => (
    <div style={{ width: 360, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 24px 60px rgba(0,0,0,0.5)', textAlign: 'center', overflow: 'hidden', ...style }}>
      <div style={{ background: on ? COL.red : '#6A6A72', color: COL.white, fontFamily: MONO, fontSize: 26, letterSpacing: 4, padding: '10px 0' }}>JUNE 2025</div>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 150, color: COL.ink, lineHeight: 1.1 }}>{d}</div>
      <div style={{ fontFamily: MONO, fontSize: 22, color: COL.inkSoft, letterSpacing: 2, paddingBottom: 20 }}>{sub}</div>
    </div>
  );
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        <div style={{ ...abs(0, 120, { width: 1920, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 60 }) }}>
          {tile('23', 'ANTHROPIC RULING', 0, { opacity: lerp(flip, 1, 0.5) })}
          <div style={{ fontFamily: MONO, fontSize: 34, color: COL.red, letterSpacing: 3, opacity: flip }}>+2 DAYS →</div>
          {tile('25', 'META RULING', 1, { opacity: flip, transform: `perspective(1200px) rotateX(${(1 - flip) * 80}deg)`, transformOrigin: '50% 0' })}
        </div>
        <div style={{ ...abs(0, 640, { width: 1920, textAlign: 'center' }) }}>
          <div style={rise(P(t, diff), 20)}><Kicker color={COL.paper2}>Kadrey v. Meta · a different judge: Vince Chhabria</Kicker></div>
          <div style={{ display: 'inline-flex', alignItems: 'center', gap: 28, marginTop: 22, ...rise(P(t, sided), 20) }}>
            <Mark ok p={ease(t, sided + 0.2, sided + 0.7)} size={76} />
            <Headline size={96}>Sided with Meta <span style={{ fontStyle: 'italic' }}>on training.</span></Headline>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const NoHarm: React.FC = () => {
  const t = useT();
  const s = 282.55, e = 286.0;
  const mainly = W('mainly', 282.55);
  const show = W('show', 284.37);
  const draw = ease(t, mainly + 0.4, show, io);
  const pts = Array.from({ length: 40 }).map((_, k) => `${k === 0 ? 'M' : 'L'}${(k / 39) * 980} ${210 + Math.sin(k * 0.7) * 6}`).join(' ');
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        <div style={{ ...abs(0, 100, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={78} style={rise(P(t, mainly))}>Mainly: these authors couldn’t show it <span style={{ fontStyle: 'italic' }}>hurt their book sales.</span></Headline>
        </div>
        <div style={{ ...abs(420, 330), width: 1080, height: 460 }}>
          <div style={{ ...abs(0, 0), width: 3, height: 420, background: COL.grey, opacity: 0.6 }} />
          <div style={{ ...abs(0, 420), width: 1080, height: 3, background: COL.grey, opacity: 0.6 }} />
          <div style={{ ...abs(-70, 0), fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.grey, transform: 'rotate(-90deg) translateX(-300px)', transformOrigin: '0 0' }}>BOOK SALES</div>
          <div style={{ ...abs(960, 440), fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.grey }}>TIME</div>
          <svg width={1000} height={420} style={{ position: 'absolute', left: 30, top: 0 }}>
            <path d={pts} fill="none" stroke={COL.paper2} strokeWidth={5} strokeDasharray="16 12" pathLength={1} opacity={0.9} style={{ clipPath: `inset(0 ${100 - draw * 100}% 0 0)` }} />
          </svg>
          <div style={{ ...abs(250, 60), whiteSpace: 'nowrap' }}>
            <Stamp at={show} text="NO HARM SHOWN" size={80} rot={-6} />
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const NotLegalGeneral: React.FC = () => {
  const t = useT();
  const s = 285.8, e = 290.1;
  const but = W('but', 285.76);
  const legal = W('legal', 288.8);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <Paper w={1460} rot={-0.9} pad={80} y={-10}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>BUT THE SAME JUDGE SAID (PARAPHRASED)</div>
        <div style={{ fontFamily: SERIF, fontSize: 84, lineHeight: 1.1, marginTop: 26, ...rise(P(t, but + 0.2), 16) }}>
          The ruling doesn’t make Meta’s copying <Highlight p={ease(t, legal - 0.1, legal + 0.8)}>legal in general.</Highlight>
        </div>
      </Paper>
    </Shot>
  );
};

const StillFought: React.FC = () => {
  const t = useT();
  const s = 289.9, e = 292.6;
  const tor = W('torrentic', 290.36) - 0.4;
  return (
    <Shot s={s} e={e} fade={0.2} push={0.06}>
      <AbsoluteFill>
        {/* callback to the 81.7 TB beat: the same server row, closer and colder, still humming behind the live bar */}
        <Footage file="s2_img_server_row.jpg" s={s} e={e} fade={0.3} fadeOut={0.12} zoom={1.4} push={0.08} origin="30% 50%" drift={[50, 0]} objPos="50% 50%" opacity={0.6}
          grade={{ sat: 0.18, bright: 0.58, contrast: 1.22, sepia: 0.02 }}
          scrim="linear-gradient(180deg, rgba(14,15,18,0.8) 0%, rgba(14,15,18,0.45) 32%, rgba(14,15,18,0.55) 60%, rgba(14,15,18,0.9) 100%)" />
        <div style={{ ...abs(0, 160, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={92} style={rise(P(t, tor))}>The torrenting part is <span style={{ fontStyle: 'italic', color: COL.red }}>still being fought.</span></Headline>
        </div>
        <div style={{ ...abs(210, 470), ...rise(P(t, tor + 0.2), 24) }}>
          <TorrentPanel p={1} live status="TORRENTING CLAIM · KADREY v. META · STILL IN COURT" />
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// P · Anthropic settles: $1.5 billion (292.76 – 309.3)
// ======================================================================
const Pleased: React.FC = () => {
  const t = useT();
  const s = 292.4, e = 296.5;
  const tr = W('transformative', 295.16);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ width: 1420, background: COL.bg2, borderLeft: `8px solid ${COL.blue}`, padding: '56px 70px', boxSizing: 'border-box', boxShadow: '0 30px 80px rgba(0,0,0,0.5)', ...rise(P(t, s + 0.05, 0.5), 30) }}>
          <Kicker color={COL.blueSoft}>Anthropic’s response · paraphrased</Kicker>
          <Headline size={86} style={{ marginTop: 20 }}>
            Pleased the court found its training <Highlight p={ease(t, tr, tr + 0.7)} color="rgba(127,160,245,0.45)">transformative.</Highlight>
          </Headline>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const NoTrial: React.FC = () => {
  const t = useT();
  const s = 296.3, e = 298.95;
  const wait = W('wait', 296.98);
  const trial = W('trial', 297.48);
  const strike = ease(t, trial + 0.1, trial + 0.45, outE);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.06}>
      {/* the trial that never happened: an empty federal courtroom, pushing slowly toward the empty jury box */}
      <Footage file="s2_img_empty_federal_courtroom.jpg" s={s} e={e} fade={0.35} fadeOut={0.12} zoom={1.12} push={0.09} origin="78% 66%" objPos="50% 50%" opacity={0.82}
        grade={{ sat: 0.3, bright: 0.7, contrast: 1.15, sepia: 0.08 }} scrim="radial-gradient(ellipse at 50% 55%, rgba(14,15,18,0.5) 0%, rgba(14,15,18,0.4) 40%, rgba(14,15,18,0.85) 100%)" />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ textAlign: 'center' }}>
          <Headline size={80} style={rise(P(t, W('but', 296.26)))}>But it didn’t wait…</Headline>
          <div style={{ position: 'relative', display: 'inline-block', marginTop: 50, ...rise(P(t, wait), 24) }}>
            <div style={{ background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, padding: '30px 60px', boxShadow: '0 24px 60px rgba(0,0,0,0.5)', color: COL.ink, textAlign: 'left' }}>
              <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>COURT CALENDAR · BARTZ v. ANTHROPIC</div>
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 96, marginTop: 6 }}>TRIAL <span style={{ fontFamily: SERIF, fontWeight: 400, fontSize: 60 }}>on the pirated library</span></div>
            </div>
            <div style={{ position: 'absolute', left: 30, top: '58%', height: 10, width: `${strike * 94}%`, background: COL.red, transform: 'rotate(-2deg)' }} />
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

const Settlement: React.FC = () => {
  const t = useT();
  const s = 298.75, e = 309.32;
  const agreed = W('agreed', 298.78);
  const pay = W('pay', 299.26);
  const per = W('three', 301.3);
  const half = W('about', 303.66);
  const law = W('lawyers', 305.62) - 0.5;
  const largest = W('largest', 306.78);
  const up = ease(t, law, law + 0.8, io);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.04}>
      <AbsoluteFill>
        {/* real money under the number: new notes being packed (c.1929), then folded twenties for "per book"; gone before "largest recovery" */}
        <Footage file="s2_img_bep_currency_packing.jpg" s={s} e={per - 0.1} fade={0.35} fadeOut={0.08} zoom={1.22} push={0.08} objPos="50% 45%" drift={[40, 0]} opacity={0.55}
          grade={{ sat: 0, bright: 0.7, contrast: 1.2, sepia: 0.15 }} scrim={SCRIM.even} />
        <Footage file="s2_img_us_20_dollar_bills.jpg" s={per - 0.12} e={law + 0.5} fade={0.08} fadeOut={0.6} zoom={1.1} push={0.07} objPos="50% 55%" drift={[-40, 0]} opacity={0.5}
          grade={{ sat: 0.3, bright: 0.58, contrast: 1.15 }} scrim={SCRIM.even} />
        <div style={{ ...abs(0, lerp(up, 230, 120), { width: 1920, textAlign: 'center' }), transform: `scale(${lerp(up, 1, 0.72)})`, transformOrigin: '50% 0' }}>
          <div style={rise(P(t, agreed - 0.1))}><Kicker color={COL.paper2} style={{ fontSize: 28 }}>Anthropic agreed to pay · settlement, Sept 2025</Kicker></div>
          <div style={{ display: 'inline-block', marginTop: 14, opacity: P(t, pay - 0.15, 0.3) }}>
            <Counter s={pay} dur={1.5} to={1500000000} prefix="$" size={200} />
          </div>
        </div>
        <div style={{ ...abs(0, 600, { width: 1920, display: 'flex', justifyContent: 'center', gap: 90, alignItems: 'baseline' }), opacity: 1 - up }}>
          <div style={{ textAlign: 'center', ...rise(P(t, per - 0.1), 20) }}>
            <Bold size={96}>≈ $3,000</Bold>
            <div style={{ fontFamily: SERIF, fontSize: 56, color: COL.paper2, marginTop: 4 }}>per book</div>
          </div>
          <div style={{ fontFamily: SERIF, fontSize: 90, color: COL.grey, opacity: P(t, half - 0.1) }}>×</div>
          <div style={{ textAlign: 'center', ...rise(P(t, half - 0.1), 20) }}>
            <Bold size={96}>~482,000</Bold>
            <div style={{ fontFamily: SERIF, fontSize: 56, color: COL.paper2, marginTop: 4 }}>works · about half a million books</div>
          </div>
        </div>
        <div style={{ ...abs(0, 520, { width: 1920, textAlign: 'center' }) }}>
          <div style={rise(P(t, law + 0.3), 16)}><Kicker color={COL.paper2}>According to the authors’ lawyers</Kicker></div>
          <Headline size={104} style={{ marginTop: 18, ...rise(P(t, largest - 0.1), 24) }}>The largest copyright recovery<br /><span style={{ fontStyle: 'italic' }}>in American history.</span></Headline>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// Q · Re-hook: "Read that again." freeze, desaturate, punch-in (309.3 – 316.86)
// ======================================================================
const ReadAgain: React.FC = () => {
  const t = useT();
  const s = 309.2, e = 316.95;
  const read = W('read', 309.3);
  const legal = W('legal', 313.16);
  const pir = W('pirate', 314.04);
  const wasnt = W('wasnt', 314.74);
  const twice = W('twice', 316.48);
  const I = W('i', 315.38);
  const punch = ease(t, read, read + 0.12);
  const dx = interpolate(t, [I, e], [0, -260], { ...clamp, easing: io });
  const zoom = interpolate(t, [I, e], [0, 0.08], { ...clamp, easing: io });
  const lOn = P(t, W('training', 312.62) - 0.1, 0.4);
  const rOn = P(t, pir - 0.1, 0.4);
  const h1 = ease(t, I + 0.05, I + 0.55);
  const h2 = ease(t, twice - 0.3, twice + 0.3);
  const hp = t < I + 0.7 ? h1 : h2;
  const card = (on: number, kick: string, line: React.ReactNode, big: string, color: string, bigAt: number) => (
    <div style={{ width: 800, height: 600, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 80px rgba(0,0,0,0.6)', padding: 60, boxSizing: 'border-box', color: COL.ink, filter: `grayscale(${1 - on}) brightness(${lerp(on, 0.6, 1)})` }}>
      <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>{kick}</div>
      <div style={{ fontFamily: SERIF, fontSize: 74, lineHeight: 1.06, marginTop: 20 }}>{line}</div>
      <div style={{ marginTop: 50 }}><Stamp at={bigAt} text={big} color={color} size={100} rot={-4} /></div>
    </div>
  );
  return (
    <Shot s={s} e={e} fin={0} push={0}>
      <AbsoluteFill style={{ transform: `scale(${1 + 0.1 * punch + zoom}) translateX(${dx}px)` }}>
        {/* on "I read that part twice" the camera leaves this card: it recedes so the crop reads as focus, not a mistake */}
        <div style={{ ...abs(130, 290), opacity: lerp(ease(t, I, I + 0.6), 1, 0.22) }}>
          {card(lOn, 'TRAINING', <>Training on books bought and scanned</>, 'LEGAL', COL.green, legal)}
        </div>
        <div style={{ ...abs(990, 290) }}>
          {card(rOn, 'THE PIRATE LIBRARY', <><Highlight p={hp}>Keeping the pirated library</Highlight></>, "WASN'T", COL.red, wasnt)}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(14,15,18,0.95) 0%, rgba(14,15,18,0.7) 15%, rgba(14,15,18,0) 24%)' }} />
      <div style={{ ...abs(0, 52, { width: 1920, textAlign: 'center' }) }}>
        <Headline size={84}>Read that <span style={{ fontStyle: 'italic' }}>again.</span></Headline>
        <div style={{ marginTop: 8, opacity: P(t, W('according', 310.82)) }}><Kicker color={COL.paper2}>according to that judge</Kicker></div>
      </div>
    </Shot>
  );
};

// ======================================================================
// R · Two courts went the other way: map strip (316.86 – 328.11)
// ======================================================================
const lonX = (lon: number) => 160 + ((lon + 135) / 165) * 1600;
const latY = (lat: number) => 600 - (lat - 40) * 16;
const CourtMap: React.FC = () => {
  const t = useT();
  const s = 316.75, e = 328.35;
  const two = W('two', 317.58);
  const app = W('appeals', 320.15) - 0.3;
  const mun = W('munich', 323.51) - 0.4;
  const dis = W('disagrees', 327.51) - 0.3;
  const munDet = W('memorized', 325.61) - 0.2;
  const pan = interpolate(t, [s, e], [40, -40], clamp);
  const pins = [
    { lon: -122.4, lat: 37.8, ok: true, at: s + 0.3, city: 'SAN FRANCISCO', court: 'Federal court', date: 'JUN 2025', what: 'AI training on bought books', up: true, res: 'FAIR USE' },
    { lon: -75.2, lat: 40.0, ok: false, at: app, city: 'PHILADELPHIA', court: 'US appeals court', date: 'SEP 2026', what: 'AI legal-research tool', up: false, res: 'NOT FAIR USE' },
    { lon: 11.6, lat: 48.1, ok: false, at: mun, city: 'MUNICH', court: 'Munich court', date: 'NOV 2025', what: 'Memorised song lyrics', up: false, res: 'INFRINGEMENT' },
  ];
  return (
    <Shot s={s} e={e} fade={0.2} push={0.04}>
      <AbsoluteFill>
        {/* each pin lands on a real building: Philadelphia (3rd Cir.), then Munich wide → the Landgericht entrance */}
        <Footage file="s2_img_philadelphia_byrne_courthouse.jpg" s={app - 0.25} e={mun - 0.05} fade={0.45} fadeOut={0.3} zoom={1.1} push={0.06} objPos="50% 30%" drift={[30, 0]} opacity={0.5} blur={1}
          grade={{ sat: 0.35, bright: 0.6, contrast: 1.15 }} scrim={SCRIM.even} />
        <Footage file="s2_img_munich_justizpalast_dusk.jpg" s={mun - 0.35} e={munDet + 0.1} fade={0.4} fadeOut={0.3} zoom={1.1} push={0.06} objPos="50% 55%" drift={[-40, 0]} opacity={0.52} blur={1}
          grade={{ sat: 0.4, bright: 0.62, contrast: 1.15 }} scrim={SCRIM.even} />
        <Footage file="s2_img_munich_landgericht_entrance.jpg" s={munDet - 0.2} e={e} fade={0.35} fadeOut={0.2} zoom={1.25} push={0.08} origin="80% 50%" objPos="50% 50%" opacity={0.5} blur={0.8}
          grade={{ sat: 0.35, bright: 0.62, contrast: 1.15 }} scrim={SCRIM.even} />
        <PlaceTag s={app} e={mun - 0.1}>JAMES A. BYRNE U.S. COURTHOUSE · PHILADELPHIA</PlaceTag>
        <PlaceTag s={mun} e={munDet}>JUSTIZPALAST · MUNICH</PlaceTag>
        <PlaceTag s={munDet} e={e}>LANDGERICHT MÜNCHEN I · MUNICH</PlaceTag>
        <div style={{ ...abs(0, 80, { width: 1920, textAlign: 'center' }) }}>
          <Headline size={88} style={rise(P(t, two - 0.2))}>Two courts have gone <span style={{ fontStyle: 'italic' }}>the other way.</span></Headline>
        </div>
        <div style={{ position: 'absolute', inset: 0, transform: `translateX(${pan}px)` }}>
          <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
            {Array.from({ length: 12 }).map((_, i) => {
              const lon = -135 + i * 15;
              return <line key={i} x1={lonX(lon)} y1={300} x2={lonX(lon)} y2={920} stroke={COL.line} strokeWidth={1.5} />;
            })}
            {[30, 40, 50].map((lat) => <line key={lat} x1={60} y1={latY(lat)} x2={1860} y2={latY(lat)} stroke={COL.line} strokeWidth={1.5} strokeDasharray="4 8" />)}
            {/* "the other way": a route draws from the fair-use ruling to each court that went against it */}
            {[[pins[0], pins[1]], [pins[1], pins[2]]].map(([a, b], i) => {
              const x1 = lonX(a.lon), y1 = latY(a.lat), x2 = lonX(b.lon), y2 = latY(b.lat);
              const cy = Math.min(y1, y2) - 170 - i * 60;
              const p = ease(t, b.at - 0.35, b.at + 0.25);
              return <path key={i} d={`M ${x1} ${y1} Q ${(x1 + x2) / 2} ${cy} ${x2} ${y2}`} fill="none" stroke={COL.red} strokeOpacity={0.55} strokeWidth={3} pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />;
            })}
          </svg>
          <div style={{ ...abs(1060, 780), fontFamily: MONO, fontSize: 26, letterSpacing: 14, color: 'rgba(138,143,152,0.5)' }}>ATLANTIC</div>
          <div style={{ ...abs(110, 735), fontFamily: MONO, fontSize: 26, letterSpacing: 10, color: 'rgba(138,143,152,0.5)' }}>UNITED STATES</div>
          <div style={{ ...abs(lonX(0) - 30, latY(55)), fontFamily: MONO, fontSize: 26, letterSpacing: 14, color: 'rgba(138,143,152,0.5)' }}>EUROPE</div>
          {pins.map((p, i) => {
            const x = lonX(p.lon), y = latY(p.lat);
            const sp = P(t, p.at, 0.45);
            const c = p.ok ? COL.green : COL.red;
            const cardW = 470;
            const cx = Math.min(Math.max(x - cardW / 2, 130), 1790 - cardW);
            return (
              <React.Fragment key={i}>
                <div style={{ ...abs(x - 16, y - 16), width: 32, height: 32, borderRadius: 16, background: c, opacity: sp, transform: `scale(${lerp(sp, 2.2, 1)})`, boxShadow: `0 0 30px ${c}` }} />
                <div style={{ ...abs(x - 1.5, p.up ? y - 70 : y + 16), width: 3, height: 54 * sp, background: c }} />
                <div style={{ ...abs(cx, p.up ? y - 70 - 250 : y + 70), width: cardW, height: 250, boxSizing: 'border-box', background: COL.bg2, border: `2px solid ${c}`, borderRadius: 12, padding: '22px 28px', opacity: sp, transform: `translateY(${(1 - sp) * (p.up ? 20 : -20)}px)` }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24, letterSpacing: 2, color: COL.grey }}><span>{p.city}</span><span>{p.date}</span></div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginTop: 12 }}>
                    <Mark ok={p.ok} p={ease(t, p.at + 0.3, p.at + 0.8)} size={54} />
                    <Bold size={42} color={c}>{p.res}</Bold>
                  </div>
                  <div style={{ fontFamily: SERIF, fontSize: 44, color: COL.white, marginTop: 10, lineHeight: 1.05 }}>{p.what}</div>
                  {i === 2 && <div style={{ fontFamily: MONO, fontSize: 22, color: COL.paper2, marginTop: 6, opacity: P(t, dis) }}>OPENAI DISAGREES</div>}
                </div>
              </React.Fragment>
            );
          })}
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// S · Callback + "which courtroom" (328.11 – 336.55)
// ======================================================================
const Courtroom: React.FC = () => {
  const t = useT();
  const s = 328.15, e = 336.75;
  const rem = W('remember', 328.11);
  const its = W('its', 329.69);
  const so = W('so', 331.87);
  const dep = W('depends', 334.25) - 0.2;
  const quote = 'It’s not clear anyone broke a law.';
  const shown = quote.slice(0, Math.max(0, Math.floor((t - its) * 20)));
  const q = P(t, so - 0.1, 0.6);
  const d = P(t, dep, 0.5);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <AbsoluteFill>
        {/* "which courtroom you're standing in": the three buildings side by side, each lighting up with its chip */}
        {[
          ['s2_img_sf_federal_courthouse.jpg', '50% 35%'],
          ['s2_img_philadelphia_byrne_courthouse.jpg', '50% 30%'],
          ['s2_img_munich_justizpalast_dusk.jpg', '62% 55%'],
        ].map(([f, pos], i) => (
          <Footage key={f} file={f} s={dep + 0.3 + i * 0.25} e={e} fade={0.5} fadeOut={0.2} zoom={1.08} push={0.05} objPos={pos} opacity={0.8}
            grade={{ sat: 0.32, bright: 0.72, contrast: 1.15 }} style={{ left: i * 640 + (i ? 3 : 0), right: 'auto', width: 640 - 3 }}
            scrim="linear-gradient(180deg, rgba(14,15,18,0.88) 0%, rgba(14,15,18,0.5) 30%, rgba(14,15,18,0.45) 70%, rgba(14,15,18,0.8) 100%)" />
        ))}
        <div style={{ ...abs(0, lerp(q, 330, 90), { width: 1920, display: 'flex', flexDirection: 'column', alignItems: 'center' }), transform: `scale(${lerp(q, 1, 0.62)})`, transformOrigin: '50% 0', opacity: lerp(d, 1, 0.5) }}>
          <div style={rise(P(t, rem))}><Kicker color={COL.paper2} style={{ fontSize: 38 }}>Remember that sentence?</Kicker></div>
          <div style={{ marginTop: 30, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, padding: '40px 70px', boxShadow: '0 30px 80px rgba(0,0,0,0.55)', transform: 'rotate(-1deg)', minWidth: 1300, boxSizing: 'border-box', ...rise(P(t, rem + 0.3), 24) }}>
            <div style={{ fontFamily: SERIF, fontSize: 84, color: COL.ink }}>“{shown}{shown.length < quote.length && <span style={{ color: COL.blue }}>|</span>}{shown.length === quote.length ? '”' : ''}</div>
          </div>
        </div>
        <div style={{ ...abs(0, lerp(d, 450, 360), { width: 1920, textAlign: 'center' }) }}>
          <Headline size={lerp(d, 150, 110)} style={rise(q, 30)}>So is AI training <span style={{ fontStyle: 'italic', color: COL.red }}>theft?</span></Headline>
        </div>
        <div style={{ ...abs(0, 560, { width: 1920, textAlign: 'center' }), ...rise(d, 24) }}>
          <Headline size={72} color={COL.paper2}>Right now, it depends which courtroom you’re standing in.</Headline>
          <div style={{ display: 'flex', justifyContent: 'center', gap: 50, marginTop: 50 }}>
            {[['San Francisco', true], ['Philadelphia', false], ['Munich', false]].map(([city, ok], i) => (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 18, background: COL.bg2, border: `2px solid ${ok ? COL.green : COL.red}`, borderRadius: 12, padding: '16px 30px', ...rise(P(t, dep + 0.5 + i * 0.25), 18) }}>
                <Mark ok={ok as boolean} p={ease(t, dep + 0.6 + i * 0.25, dep + 1.0 + i * 0.25)} size={52} />
                <span style={{ fontFamily: SANS, fontWeight: 800, fontSize: 42, color: COL.white }}>{city as string}</span>
              </div>
            ))}
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
// T · Lapine got nothing (336.55 – 344.85). Slow, held. Lapine never pictured.
// ======================================================================
const Lapine: React.FC = () => {
  const t = useT();
  const s = 336.55, e = S_END;
  const name = W('lapine', 336.77);
  const law = W('lawsuit', 337.59) - 0.4;
  const set = W('settlement', 339.93) - 0.6;
  const auth = W('authors', 340.33);
  const three = W('three', 341.91);
  const she = W('she', 343.47);
  const got = W('got', 344.09);
  const row = (k: string, v: string, at: number) => (
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', borderBottom: `2px solid ${COL.line}`, padding: '18px 0', ...rise(P(t, at), 16) }}>
      <span style={{ fontFamily: MONO, fontSize: 28, letterSpacing: 3, color: COL.grey }}>{k}</span>
      <span style={{ fontFamily: SERIF, fontSize: 60, color: COL.white }}>{v}</span>
    </div>
  );
  return (
    <Shot s={s} e={e} push={0.05} keepEnd>
      <AbsoluteFill>
        <div style={{ ...abs(170, 230), opacity: 0.85 }}>
          <BlurTile w={470} h={600} hue={20} seed={3} />
          <div style={{ fontFamily: SERIF, fontSize: 120, color: COL.white, marginTop: -150, marginLeft: 36, textShadow: '0 6px 30px rgba(0,0,0,0.7)', ...rise(P(t, name - 0.1, 0.6), 20) }}>Lapine</div>
        </div>
        <div style={{ ...abs(820, 270), width: 930 }}>
          {row('LAWSUIT', 'None that I could find', law)}
          {row('SETTLEMENT', 'None', set)}
          <div style={{ display: 'flex', marginTop: 60, gap: 40 }}>
            <div style={{ flex: 1, ...rise(P(t, auth), 20) }}>
              <Kicker color={COL.grey}>Authors & publishers</Kicker>
              <Bold size={96} style={{ marginTop: 10, opacity: P(t, three - 0.1) }}>≈ $3,000</Bold>
              <div style={{ fontFamily: SERIF, fontSize: 48, color: COL.paper2, opacity: P(t, three) }}>a book</div>
            </div>
            <div style={{ flex: 1, ...rise(P(t, she), 20) }}>
              <Kicker color={COL.grey}>Lapine</Kicker>
              <Bold size={96} color={COL.red} style={{ marginTop: 10, opacity: P(t, got, 0.25), transform: `scale(${lerp(P(t, got, 0.35), 1.12, 1)})`, transformOrigin: '0 50%' }}>Nothing.</Bold>
            </div>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ======================================================================
export const S2: React.FC = () => {
  const t = useT();
  if (t < S0 || t >= S_END) return null;
  const ch = L('r04-01');
  const q = L('r04-08');
  return (
    <AbsoluteFill>
      <FairTitle />
      <FairCopy />
      <FairRules />
      <CaseByCase />
      <NeededBooks />
      <Shortcut />
      <PirateLibs />
      <BookWall />
      <Atlantic />
      <Sued />
      <Filing />
      <QuoteCard s={q.s - 0.55} e={q.e + 0.4} quote="Torrenting from a corporate laptop doesn’t feel right." mark="doesn’t feel right" who="A Meta engineer · internal message, Apr 2023" source="Shown in the authors’ court filing, made public Feb 2025" size={76} />
      <Torrent />
      <Anthropic7M />
      <Scanning />
      <Ruling />
      <TwoDays />
      <NoHarm />
      <NotLegalGeneral />
      <StillFought />
      <Pleased />
      <NoTrial />
      <Settlement />
      <ReadAgain />
      <CourtMap />
      <Courtroom />
      <Lapine />

      <BooksMini
        windows={[[226.7, 237.5], [241.0, 279.0]]}
        steps={[{ at: W('170', 219.45), to: 170000 }, { at: W('7', 253.23), to: 7000000 }]}
        redAt={W('not', 277.15)}
      />

      <SourceTag s={183.2} e={197.8}>U.S. Copyright Act, 17 U.S.C. § 107</SourceTag>
      <SourceTag s={208.0} e={215.5}>The Atlantic, Aug 2023</SourceTag>
      <SourceTag s={215.6} e={226.8}>The Atlantic (Alex Reisner), Aug 2023</SourceTag>
      <SourceTag s={227.0} e={231.2}>Kadrey v. Meta, N.D. Cal., filed 2023</SourceTag>
      <SourceTag s={231.2} e={241.1}>Authors’ filing, Kadrey v. Meta, public Feb 2025 · TechCrunch</SourceTag>
      <SourceTag s={241.1} e={248.5}>Authors’ filing (81.7 TB is their figure) · TechCrunch, Feb 2025</SourceTag>
      <SourceTag s={248.6} e={264.3}>Bartz v. Anthropic ruling · Fortune, 24 Jun 2025</SourceTag>
      <SourceTag s={264.4} e={278.9}>Bartz v. Anthropic, order of 23 Jun 2025 · NPR</SourceTag>
      <SourceTag s={279.0} e={292.4}>Kadrey v. Meta, N.D. Cal., 25 Jun 2025 · U.S. Copyright Office</SourceTag>
      <SourceTag s={292.6} e={296.35}>Anthropic statement on the 23 Jun 2025 order · NPR</SourceTag>
      <SourceTag s={296.45} e={309.2}>Bartz v. Anthropic settlement, Sept 2025; approved Jul 2026 · The Next Web</SourceTag>
      <SourceTag s={309.4} e={316.8}>Bartz v. Anthropic, order of 23 Jun 2025 · NPR</SourceTag>
      <SourceTag s={316.9} e={336.5}>Thomson Reuters v. Ross, 3rd Cir., Sep 2026 · GEMA v. OpenAI, Munich, Nov 2025</SourceTag>
      <SourceTag s={336.7} e={344.8}>Settlement terms: The Next Web, Jul 2026</SourceTag>

      <ChapterCard s={S0} e={ch.e + 0.8} num="02" title="The Shadow Library" />
    </AbsoluteFill>
  );
};
