// Section S3 · REC 05 · Chapter 3 "Your Turn" (global 344.9 → 464.1 s).
import React from 'react';
import { AbsoluteFill, Easing, interpolate } from 'remotion';
import {
  COL, SERIF, SANS, MONO, useT, ease, outE, lerp, wordAt, Shot, Pop, Kicker, Bold, SourceTag, Highlight,
  ChapterCard, Counter, Stamp, SearchBar, BlurTile, typed,
} from '../kit';
import { MapScene } from './S3-map-scene';
import { CheckIcon, CrossIcon, LockIcon, PlayIcon, Toggle, Phone, Pill, Mono, Serif, paperStyle, rnd, clampOpt } from './S3-ui';
import { Footage, SCRIM, PlaceTag } from './S3-footage';

const whip = Easing.bezier(0.7, 0, 0.18, 1);
const SEC_S = 344.9, SEC_E = 464.1;

/** Highlighter for text sitting on the dark backdrop: sweeps word by word. Under the marker the letters are ink,
 *  ahead of it they stay the base colour (an ink copy is clipped to the marker), so no part of a word ever
 *  goes dark-on-dark mid-sweep. p 0→1. */
const InkHi: React.FC<{ text: string; p: number; base?: string }> = ({ text, p, base = COL.white }) => {
  const words = text.split(' ');
  const n = words.length;
  return (
    <>
      {words.map((w, i) => {
        const q = Math.max(0, Math.min(1, p * n - i));
        const cut = `inset(0 ${(100 - q * 100).toFixed(2)}% 0 0)`;
        return (
          <React.Fragment key={i}>
            <span style={{ position: 'relative', display: 'inline-block', padding: '0 6px', margin: '0 -6px', color: base }}>
              {w}
              <span aria-hidden style={{ position: 'absolute', inset: 0, padding: '0 6px', color: COL.ink, whiteSpace: 'nowrap',
                backgroundImage: 'linear-gradient(#F5D547, #F5D547)', backgroundRepeat: 'no-repeat', backgroundSize: '100% 80%', backgroundPosition: '0 65%',
                clipPath: cut, WebkitClipPath: cut }}>{w}</span>
            </span>
            {i < n - 1 ? ' ' : ''}
          </React.Fragment>
        );
      })}
    </>
  );
};

// ---------------------------------------------------------------- B · public by accident / on purpose
const AccidentScene: React.FC = () => {
  const t = useT();
  const s = 347.4, e = 351.4;
  const drift = interpolate(t, [s, e], [50, -50], clampOpt);
  const tAcc = wordAt('accident', 348); // 348.77
  const tOurs = wordAt('ours', 349.5); // 349.95
  const tPur = wordAt('purpose', 350.5); // 350.85
  return (
    <Shot s={s} e={e} fade={0.25} push={0.05}>
      {/* real hands scrolling a real gallery: "ours" */}
      <Footage file="s3_gallery_scroll.mp4" s={s} e={e} trim={0.6} fade={0.3} zoom={1.3} offset={[640, -60]} push={0.06}
        opacity={(x) => 0.38 + 0.4 * ease(x, tOurs - 0.5, tOurs + 0.3)} grade={{ sat: 0.5, bright: 0.6 }}
        style={{ WebkitMaskImage: 'linear-gradient(90deg, transparent 40%, black 62%)', maskImage: 'linear-gradient(90deg, transparent 40%, black 62%)' }}
        scrim="linear-gradient(0deg, rgba(14,15,18,0.85) 0%, rgba(14,15,18,0.35) 45%, rgba(14,15,18,0.55) 100%)" />
      <AbsoluteFill style={{ transform: `translateX(${drift}px)` }}>
        {/* her */}
        <div style={{ position: 'absolute', left: 230, top: 230, width: 460 }}>
          <Kicker>Her photos</Kicker>
          <div style={{ marginTop: 22, position: 'relative' }}>
            <BlurTile w={420} h={420} hue={345} seed={3} />
          </div>
          <Serif size={72} style={{ marginTop: 26 }}>Lapine</Serif>
          <Pop at={tAcc - 0.15}><Serif size={56} italic color={COL.red}>public by accident.</Serif></Pop>
        </div>
        {/* divider */}
        <div style={{ position: 'absolute', left: 860, top: 250, width: 2, height: 620, background: COL.line }} />
        {/* ours */}
        <div style={{ position: 'absolute', left: 990, top: 230, width: 760 }}>
          <Kicker>Ours</Kicker>
          <div style={{ marginTop: 22, display: 'grid', gridTemplateColumns: 'repeat(5, 130px)', gap: 12 }}>
            {Array.from({ length: 15 }).map((_, i) => {
              const at = tOurs - 0.2 + i * 0.045;
              const p = ease(t, at, at + 0.3, outE);
              const slot = ease(t, s + 0.2 + i * 0.03, s + 0.5 + i * 0.03);
              return (
                <div key={i} style={{ position: 'relative', width: 130, height: 130 }}>
                  <div style={{ position: 'absolute', inset: 0, border: `2px dashed ${COL.line}`, borderRadius: 10, opacity: slot * (1 - p) }} />
                  <div style={{ position: 'absolute', inset: 0, opacity: p, transform: `scale(${0.85 + 0.15 * p})` }}><BlurTile w={130} h={130} hue={180 + (i * 37) % 160} seed={i + 5} /></div>
                </div>
              );
            })}
          </div>
          <Pop at={tOurs - 0.1}><Serif size={72} style={{ marginTop: 26 }}>Most of ours</Serif></Pop>
          <Pop at={tPur - 0.15}><Serif size={56} italic color={COL.blueSoft}>public on purpose.</Serif></Pop>
        </div>
      </AbsoluteFill>
      <SourceTag s={s + 0.4} e={e - 0.1}>BIOMETRIC UPDATE, SEPT 2022</SourceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- C · re-hook: "So let's talk about you."
const YouScene: React.FC = () => {
  const t = useT();
  const s = 351.29, e = 353.05;
  const tYou = wordAt('you', 352.5); // 352.69
  const punch = 1 + 0.1 * ease(t, tYou - 0.05, tYou + 0.2, outE);
  return (
    <Shot s={s} e={e} fade={0.05} push={0}>
      <AbsoluteFill style={{ background: '#050506', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ transform: `scale(${punch})`, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 40 }}>
          <SearchBar s={s + 0.15} text="your name" w={1150} cps={11} />
          <Pop at={tYou - 0.1}><Serif size={64} italic color={COL.paper2}>Let’s talk about you.</Serif></Pop>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ---------------------------------------------------------------- problem board: whip-pan between 3 pinned cards
const PROBLEMS = ['Your posts.', 'Your videos.', 'Your chats.'];
const SP = 1260;
const ProblemBoard: React.FC<{ s: number; e: number; idx: number }> = ({ s, e, idx }) => {
  const t = useT();
  if (t < s - 0.05 || t > e + 0.05) return null;
  const pAt = (x: number) => ease(x, s, s + 0.5, whip);
  const camX = lerp(pAt(t), (idx - 1) * SP, idx * SP) + (t - s) * 14;
  const v = Math.abs(pAt(t + 1 / 30) - pAt(t)) * SP;
  const blur = Math.min(60, v * 0.45);
  const fid = `s3whip${idx}`;
  const pins = [-1, 0, 1, 2, 3].map((i) => i * SP);
  return (
    <Shot s={s} e={e} fade={0.06} push={0.05}>
      <svg width="0" height="0" style={{ position: 'absolute' }}>
        <filter id={fid} x="-20%" y="0" width="140%" height="100%"><feGaussianBlur stdDeviation={`${blur.toFixed(2)} 0`} /></filter>
      </svg>
      <AbsoluteFill style={{ filter: blur > 0.6 ? `url(#${fid})` : undefined }}>
        <div style={{ position: 'absolute', left: 960 - camX, top: 0, width: 1, height: 1080 }}>
          {/* thread */}
          <svg width={SP * 6} height={1080} style={{ position: 'absolute', left: -SP * 1.5, top: 0, overflow: 'visible' }}>
            {pins.slice(0, -1).map((x, i) => {
              const x0 = x + SP * 1.5, x1 = pins[i + 1] + SP * 1.5;
              return <path key={i} d={`M ${x0} 316 Q ${(x0 + x1) / 2} 400 ${x1} 316`} stroke={COL.red} strokeWidth={3} fill="none" opacity={0.75} />;
            })}
          </svg>
          {PROBLEMS.map((title, i) => {
            const active = i === idx;
            return (
              <div key={i} style={{ position: 'absolute', left: i * SP - 450, top: 300, width: 900, height: 500, ...paperStyle, padding: '60px 70px',
                transform: `rotate(${[-1.2, 0.9, -0.7][i]}deg)`, opacity: active ? 1 : 0.32 }}>
                <div style={{ position: 'absolute', left: 450 - 14, top: 4, width: 28, height: 28, borderRadius: 14, background: COL.red, boxShadow: '0 4px 8px rgba(0,0,0,0.4)' }} />
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Mono size={28} color={COL.inkSoft}>Problem</Mono>
                  <div style={{ fontFamily: MONO, fontSize: 34, color: COL.ink, letterSpacing: 2 }}>{i + 1} / 3</div>
                </div>
                <div style={{ fontFamily: SERIF, fontSize: 150, color: COL.ink, marginTop: 70, letterSpacing: -2 }}>{title}</div>
                <div style={{ position: 'absolute', left: 70, bottom: 56, display: 'flex', gap: 12 }}>
                  {[0, 1, 2].map((k) => <div key={k} style={{ width: 70, height: 9, borderRadius: 5, background: k <= i ? COL.red : '#CFC8B8' }} />)}
                </div>
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
      <Kicker style={{ position: 'absolute', left: 64, top: 52 }}>Chapter 03 · Your turn</Kicker>
    </Shot>
  );
};

// ---------------------------------------------------------------- E · Instagram since 2014
const FEED_ROWS = 26;
const PostsScene: React.FC = () => {
  const t = useT();
  const s = 354.45, e = 361.95;
  const t2014 = wordAt('2014', 356.5); // 357.15
  const tHol = wordAt('holidays', 357.5); // 357.93
  const tFood = wordAt('food', 358.5); // 358.77
  const tHair = wordAt('terrible', 359.5); // 359.97
  const tAll = wordAt('all', 360.5); // 360.71
  const pScroll = ease(t, s + 0.2, t2014 + 0.1, Easing.bezier(0.3, 0, 0.2, 1));
  const tile = 132, gap = 4;
  const scroll = pScroll * (FEED_ROWS - 5) * (tile + gap);
  const year = Math.round(lerp(pScroll, 2026, 2014));
  const picks = [
    { at: tHol, label: 'holidays', hue: 190, seed: 41, row: FEED_ROWS - 4, col: 0, clip: 's3_beach_photo.mp4', trim: 0.6, pos: '27% 50%' },
    { at: tFood, label: 'food', hue: 20, seed: 42, row: FEED_ROWS - 3, col: 2, clip: 's3_food_photo.mp4', trim: 2.0, pos: '52% 45%' },
    { at: tHair, label: 'that haircut', hue: 285, seed: 43, row: FEED_ROWS - 2, col: 1, clip: '', trim: 0, pos: '' },
  ];
  const PW = 262;
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05} origin="35% 50%">
      {/* real thumbs scrolling a real photo grid, years of it; recedes once the snapshots land */}
      <Footage file="s3_feed_grid_scroll.mp4" s={s} e={e} trim={0.5} fade={0.3} zoom={1.08} push={0.06}
        opacity={(x) => 0.95 - 0.45 * ease(x, tHol - 0.4, tHol + 0.2)} grade={{ sat: 0.45, bright: 0.68 }} offset={[-120, 0]}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.88) 0%, rgba(14,15,18,0.55) 40%, rgba(14,15,18,0.3) 58%, rgba(14,15,18,0.8) 75%)" />
      <div style={{ position: 'absolute', left: 130, top: 120 }}>
        <Kicker>Imagine</Kicker>
        <Serif size={78} style={{ marginTop: 18 }}>You’ve been on Instagram since</Serif>
        <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 210, color: year === 2014 ? COL.white : COL.grey, letterSpacing: -6, lineHeight: 1, marginTop: 6, fontVariantNumeric: 'tabular-nums' }}>{year}</div>
      </div>
      {picks.map((p, i) => (
        <Pop key={i} at={p.at - 0.1} from={60} style={{ position: 'absolute', left: 120 + i * 330, top: 580 }}>
          <div style={{ ...paperStyle, width: PW + 32, padding: '16px 16px 18px', transform: `rotate(${[-4, 2.5, -1.5][i]}deg)` }}>
            {p.clip ? (
              <div style={{ position: 'relative', width: PW, height: PW, overflow: 'hidden', borderRadius: 4, background: '#111' }}>
                <Footage file={p.clip} s={p.at - 0.12} e={e} trim={p.trim} fade={0.15} zoom={1.15} push={0.08} objPos={p.pos} grade={{ sat: 0.58, bright: 0.82, contrast: 1.08, sepia: 0.12 }} />
              </div>
            ) : <BlurTile w={PW} h={PW} hue={p.hue} seed={p.seed} />}
            <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 44, color: COL.ink, marginTop: 10, textAlign: 'center' }}>{p.label}</div>
          </div>
        </Pop>
      ))}
      {/* phone */}
      <div style={{ position: 'absolute', left: 1260, top: 100 }}>
        <Phone w={440} h={880}>
          <div style={{ position: 'absolute', left: 0, top: 0, width: '100%', height: 170, padding: '64px 24px 0', boxSizing: 'border-box', display: 'flex', gap: 18, alignItems: 'center', background: '#121418', zIndex: 2 }}>
            <div style={{ width: 84, height: 84, borderRadius: 42, overflow: 'hidden' }}><BlurTile w={84} h={84} hue={30} seed={9} /></div>
            <div>
              <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 30, color: COL.white }}>@you</div>
              <div style={{ height: 10, width: 160, background: '#2C2F37', borderRadius: 5, marginTop: 12 }} />
            </div>
          </div>
          <div style={{ position: 'absolute', left: 4, top: 174 - scroll, display: 'grid', gridTemplateColumns: `repeat(3, ${tile}px)`, gap }}>
            {Array.from({ length: FEED_ROWS * 3 }).map((_, i) => {
              const row = Math.floor(i / 3), col = i % 3;
              const pick = picks.find((p) => p.row === row && p.col === col);
              const lit = pick ? ease(t, pick.at - 0.1, pick.at + 0.2) : 0;
              return (
                <div key={i} style={{ position: 'relative' }}>
                  <BlurTile w={tile} h={tile} hue={pick ? pick.hue : 160 + (i * 53) % 200} seed={pick ? pick.seed : i + 11} />
                  {lit > 0 && <div style={{ position: 'absolute', inset: 0, border: `4px solid ${COL.hi}`, borderRadius: 10, opacity: lit }} />}
                </div>
              );
            })}
          </div>
        </Phone>
        <div style={{ position: 'absolute', left: -60, top: 380, whiteSpace: 'nowrap' }}><Stamp at={tAll} text="ALL PUBLIC" color={COL.blueSoft} size={76} rot={-9} /></div>
      </div>
    </Shot>
  );
};

// ---------------------------------------------------------------- F · what Meta says
const MetaScene: React.FC = () => {
  const t = useT();
  const s = 361.85, e = 371.05;
  const tPub = wordAt('public', 364); // 364.33
  const tFb = wordAt('facebook', 365); // 365.33
  const tIg = wordAt('instagram', 365.5); // 365.87
  const tDoesnt = wordAt("doesn't", 367.2); // 367.47
  const tPriv = wordAt('private', 367.7); // 367.93
  const tMsg = wordAt('messages', 369.3); // 369.53
  const tFam = wordAt('friends', 370); // 370.23
  const pan = interpolate(t, [s, e], [30, -30], clampOpt);
  const dash = -t * 120;
  // opens centred on "what Meta uses", then splits left/right on "doesn't"
  const split = ease(t, tDoesnt - 0.75, tDoesnt - 0.1, Easing.bezier(0.6, 0, 0.2, 1));
  return (
    <Shot s={s} e={e} fade={0.3} push={0.04}>
      {/* the same real gallery from "ours", still scrolling: these are the public posts. Centred under the headline,
          then it slides to the "used" side when the split opens. */}
      <Footage file="s3_gallery_scroll.mp4" s={s} e={tDoesnt + 0.4} trim={3.4} fade={0.5} zoom={1.25} push={0.05}
        offset={[0, 60]} drift={[0, 0]} opacity={(x) => 0.5 - 0.22 * ease(x, tDoesnt - 0.75, tDoesnt - 0.1)}
        grade={{ sat: 0.4, bright: 0.55, contrast: 1.15 }}
        style={{ transform: `translateX(${-470 * split}px)`, WebkitMaskImage: `linear-gradient(90deg, transparent ${4 + 20 * (1 - split)}%, black ${22 + 18 * (1 - split)}%, black ${62 + 12 * (1 - split)}%, transparent ${78 + 14 * (1 - split)}%)`,
          maskImage: `linear-gradient(90deg, transparent ${4 + 20 * (1 - split)}%, black ${22 + 18 * (1 - split)}%, black ${62 + 12 * (1 - split)}%, transparent ${78 + 14 * (1 - split)}%)` }}
        scrim="linear-gradient(0deg, rgba(14,15,18,0.7) 0%, rgba(14,15,18,0.45) 50%, rgba(14,15,18,0.8) 100%)" />
      <AbsoluteFill style={{ transform: `translateX(${pan}px)` }}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 110, textAlign: 'center' }}>
          <Kicker>What Meta says, openly</Kicker>
          <Pop at={s + 0.2}>
            <Serif size={86} style={{ marginTop: 18 }}>It trains its AI on <InkHi text="public posts" p={ease(t, tPub - 0.05, tPub + 0.45)} />.</Serif>
          </Pop>
        </div>
        {/* used */}
        <div style={{ position: 'absolute', left: lerp(split, 590, 130), top: 380, width: 760, transform: `scale(${lerp(split, 1.12, 1)})`, transformOrigin: '50% 0' }}>
          <Pop at={tPub}><Mono size={26} color={COL.blueSoft}>Used for AI training</Mono></Pop>
          <div style={{ display: 'flex', gap: 18, marginTop: 24 }}>
            <Pop at={tFb - 0.1}><Pill>Facebook</Pill></Pop>
            <Pop at={tIg - 0.1}><Pill>Instagram</Pill></Pop>
          </div>
          <div style={{ display: 'flex', gap: 14, marginTop: 40 }}>
            {[0, 1, 2, 3, 4].map((i) => {
              const p = ease(t, s + 0.7 + i * 0.08, s + 1.0 + i * 0.08, outE);
              return <div key={i} style={{ opacity: p }}><BlurTile w={128} h={128} hue={170 + i * 40} seed={60 + i} /></div>;
            })}
          </div>
          <svg width={720} height={120} style={{ display: 'block', opacity: ease(t, tFb, tFb + 0.5) }}>
            {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M ${64 + i * 142} 0 C ${64 + i * 142} 60, 340 50, 340 112`} stroke={COL.blue} strokeWidth={3} fill="none" strokeDasharray="10 12" strokeDashoffset={dash} />)}
          </svg>
          <div style={{ opacity: ease(t, tFb, tFb + 0.5), width: 560, marginLeft: 60, border: `2px solid ${COL.blue}`, borderRadius: 12, padding: '20px 0', textAlign: 'center', background: 'rgba(47,98,233,0.12)', boxShadow: '0 0 40px rgba(47,98,233,0.25)' }}>
            <span style={{ fontFamily: MONO, fontSize: 30, letterSpacing: 4, color: COL.white }}>META AI · TRAINING</span>
          </div>
        </div>
        <div style={{ position: 'absolute', left: 960, top: 400, width: 2, height: 560, background: COL.line, opacity: ease(t, tDoesnt - 0.4, tDoesnt) }} />
        {/* not used */}
        <div style={{ position: 'absolute', left: 1050, top: 380, width: 760 }}>
          <Pop at={tDoesnt - 0.3}><Mono size={26}>Not used, Meta says</Mono></Pop>
          <Pop at={tPriv - 0.1} style={{ marginTop: 28 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 24, padding: '26px 30px', border: `2px solid ${COL.line}`, borderRadius: 14, background: COL.bg2 }}>
              <LockIcon size={56} color={COL.paper2} />
              <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 50, color: COL.white }}>Private posts</div>
            </div>
          </Pop>
          <Pop at={tMsg - 0.3} style={{ marginTop: 22 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 24, padding: '26px 30px', border: `2px solid ${COL.line}`, borderRadius: 14, background: COL.bg2 }}>
              <LockIcon size={56} color={COL.paper2} />
              <div>
                <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 50, color: COL.white }}>Private messages</div>
                <div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 42, color: COL.paper2, marginTop: 4, opacity: ease(t, tFam - 0.2, tFam + 0.2) }}>with friends and family</div>
              </div>
            </div>
          </Pop>
        </div>
      </AbsoluteFill>
      <SourceTag s={s + 0.3} e={e - 0.05}>META, APR 2025</SourceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- I · same app, same photos, different rights
const MiniFeed: React.FC<{ t: number; at: number }> = ({ t, at }) => (
  <div style={{ position: 'absolute', left: 4, top: 120, display: 'grid', gridTemplateColumns: 'repeat(3, 106px)', gap: 4 }}>
    {Array.from({ length: 15 }).map((_, i) => {
      const p = ease(t, at + i * 0.03, at + 0.25 + i * 0.03, outE);
      return <div key={i} style={{ opacity: p }}><BlurTile w={106} h={106} hue={160 + (i * 53) % 200} seed={i + 11} /></div>;
    })}
  </div>
);
const SameAppScene: React.FC = () => {
  const t = useT();
  const s = 388.01, e = 392.55;
  const tPhotos = wordAt('photos', 389); // 389.31
  const tDiff = wordAt('different', 389.5); // 389.75
  const tRights = wordAt('rights', 390.3); // 390.69
  const punch = 1 + 0.05 * ease(t, tRights - 0.05, tRights + 0.25, outE);
  const wash = ease(t, tDiff, tDiff + 0.5);
  return (
    <Shot s={s} e={e} fade={0.1} push={0.03}>
      {/* the two places, side by side: EU flag left, Mumbai traffic right */}
      <Footage file="s3_eu_flag_bw.mp4" s={s} e={e} trim={4.0} fade={0.2} opacity={0.75} zoom={1.1} push={0.05}
        grade={{ sat: 0, bright: 0.55, contrast: 1.2 }} scrim="rgba(14,15,18,0.35)"
        style={{ WebkitMaskImage: 'linear-gradient(90deg, black 0%, black 30%, transparent 52%)', maskImage: 'linear-gradient(90deg, black 0%, black 30%, transparent 52%)' }} />
      <Footage file="s3_india_rickshaw_pov.mp4" s={s} e={e} trim={4.2} fade={0.2} opacity={0.5} zoom={1.1} push={0.05}
        grade={{ sat: 0.4, bright: 0.55, contrast: 1.12 }} scrim="rgba(14,15,18,0.35)"
        style={{ WebkitMaskImage: 'linear-gradient(90deg, transparent 48%, black 70%, black 100%)', maskImage: 'linear-gradient(90deg, transparent 48%, black 70%, black 100%)' }} />
      <AbsoluteFill style={{ background: `linear-gradient(90deg, rgba(47,174,107,${0.1 * wash}) 0%, rgba(14,15,18,0) 50%, rgba(229,72,77,${0.1 * wash}) 100%)` }} />
      <AbsoluteFill style={{ transform: `scale(${punch})` }}>
        {[0, 1].map((k) => (
          <div key={k} style={{ position: 'absolute', left: k === 0 ? 460 : 1100, top: 80, width: 360 }}>
            <Pop at={s + k * 0.12}>
              <Mono size={30} color={COL.white} style={{ textAlign: 'center', letterSpacing: 6 }}>{k === 0 ? 'EU · UK' : 'INDIA'}</Mono>
              <Phone w={360} h={620} style={{ marginTop: 24, borderRadius: 54 }}>
                <div style={{ position: 'absolute', top: 62, left: 20, fontFamily: SANS, fontWeight: 700, fontSize: 26, color: COL.white }}>@you</div>
                <MiniFeed t={t} at={tPhotos - 0.35} />
              </Phone>
            </Pop>
            <Pop at={tDiff + k * 0.35} style={{ marginTop: 34, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16 }}>
              {k === 0 ? <CheckIcon size={52} p={ease(t, tDiff, tDiff + 0.4)} /> : <CrossIcon size={52} />}
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 46, whiteSpace: 'nowrap', color: k === 0 ? COL.green : COL.red }}>{k === 0 ? 'A form to say no' : 'No form'}</div>
            </Pop>
          </div>
        ))}
      </AbsoluteFill>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 470, textAlign: 'center' }}>
        <Pop at={s + 0.05} until={tDiff - 0.2}><Serif size={60} italic color={COL.paper2}>Same app.</Serif></Pop>
      </div>
      <SourceTag s={s + 0.1} e={e - 0.05}>META, APR 2025 · THE WIRE, AUG 2026</SourceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- K · imagine you're a YouTuber
const YouTuberScene: React.FC = () => {
  const t = useT();
  const s = 394.3, e = 397.3;
  const tScr = wordAt('scripting', 395.8); // 396.03
  const tRec = wordAt('recording', 396.2); // 396.37
  const tEd = wordAt('editing', 396.6); // 396.81
  const prog = interpolate(t, [s, e], [0.15, 0.62], clampOpt);
  const cards = [
    { at: tScr, label: 'Scripting', body: <div>{[0.9, 0.75, 0.85, 0.5].map((w, i) => <div key={i} style={{ height: 10, width: `${w * 100}%`, background: '#CFC8B8', borderRadius: 5, marginTop: 14 }} />)}</div> },
    { at: tRec, label: 'Recording', body: (
      <div style={{ display: 'flex', alignItems: 'center', gap: 6, height: 70, marginTop: 6 }}>
        <div style={{ width: 22, height: 22, borderRadius: 11, background: COL.red, marginRight: 10, opacity: Math.floor(t * 3) % 2 ? 1 : 0.4 }} />
        {Array.from({ length: 22 }).map((_, i) => <div key={i} style={{ width: 6, height: 10 + 50 * Math.abs(Math.sin(i * 1.7 + t * 9)), background: COL.inkSoft, borderRadius: 3 }} />)}
      </div>
    ) },
    { at: tEd, label: 'Editing', body: (
      <div style={{ marginTop: 10 }}>
        {[0, 1, 2].map((r) => (
          <div key={r} style={{ display: 'flex', gap: 6, marginTop: 8 }}>
            {[0, 1, 2, 3].map((c) => <div key={c} style={{ height: 16, width: 30 + rnd(r * 7 + c) * 60, background: r === 0 ? COL.blueSoft : r === 1 ? '#B9B2A2' : '#9C9585', borderRadius: 3 }} />)}
          </div>
        ))}
      </div>
    ) },
  ];
  return (
    <Shot s={s} e={e} fade={0.15} push={0.05}>
      <Kicker style={{ position: 'absolute', left: 130, top: 110 }}>Imagine you’re a YouTuber</Kicker>
      <div style={{ position: 'absolute', left: 530, top: 150, width: 860, height: 484, borderRadius: 16, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.5)' }}>
        <div style={{ position: 'absolute', inset: 0, background: '#111' }} />
        <Footage file="s3_creator_desk.mp4" s={s} e={e} trim={1.5} fade={0.2} zoom={1.05} push={0.06} grade={{ sat: 0.55, bright: 0.74, contrast: 1.1 }} />
        <div style={{ position: 'absolute', left: 24, top: 20, display: 'flex', alignItems: 'center', gap: 10, fontFamily: MONO, fontSize: 20, color: COL.white, letterSpacing: 2 }}>
          <div style={{ width: 14, height: 14, borderRadius: 7, background: COL.red, opacity: Math.floor(t * 2.5) % 2 ? 1 : 0.35 }} />REC
        </div>
        <div style={{ position: 'absolute', left: 24, right: 24, bottom: 22, height: 8, borderRadius: 4, background: 'rgba(255,255,255,0.25)' }}>
          <div style={{ width: `${prog * 100}%`, height: '100%', background: COL.red, borderRadius: 4 }} />
        </div>
      </div>
      <div style={{ position: 'absolute', left: 230, top: 690, display: 'flex', gap: 40 }}>
        {cards.map((c, i) => (
          <Pop key={i} at={c.at - 0.4} from={50}>
            <div style={{ ...paperStyle, width: 460, height: 250, padding: '28px 34px', transform: `rotate(${[-2, 1, -1][i]}deg)` }}>
              <Mono size={22} color={COL.inkSoft}>Years of</Mono>
              <div style={{ fontFamily: SERIF, fontSize: 60, color: COL.ink, lineHeight: 1.05 }}>{c.label}</div>
              {c.body}
            </div>
          </Pop>
        ))}
      </div>
    </Shot>
  );
};

// ---------------------------------------------------------------- L1 · Proof News investigation
const ProofScene: React.FC = () => {
  const t = useT();
  const s = 397.21, e = 401.3;
  const tInv = wordAt('investigation', 400.3); // 400.59
  return (
    <Shot s={s} e={e} fade={0.2} push={0.05}>
      <Footage file="s3_edit_timeline.mp4" s={s - 0.1} e={e + 0.1} trim={0.5} fade={0.3} opacity={0.6} push={0.05} drift={[-60, 0]}
        grade={{ sat: 0.35, bright: 0.6 }} scrim={SCRIM.even} />
      <Pop at={s + 0.15} from={80} style={{ position: 'absolute', left: 210, top: 210 }}>
        <div style={{ ...paperStyle, width: 1500, padding: '70px 90px 80px', transform: 'rotate(-0.8deg)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <Mono size={26} color={COL.inkSoft}>Proof News · investigation</Mono>
            <Mono size={26} color={COL.ink}>16 Jul 2024</Mono>
          </div>
          <div style={{ height: 3, background: COL.ink, margin: '26px 0 40px' }} />
          <div style={{ fontFamily: SERIF, fontSize: 96, lineHeight: 1.08, color: COL.ink, letterSpacing: -1 }}>
            Apple, Nvidia, Anthropic used thousands of <Highlight p={ease(t, tInv - 0.1, tInv + 0.6)}>swiped YouTube videos</Highlight> to train AI
          </div>
          <Mono size={22} color={COL.inkSoft} style={{ marginTop: 40 }}>Headline re-typeset</Mono>
        </div>
      </Pop>
      <SourceTag s={s + 0.3} e={e - 0.05}>PROOF NEWS, 16 JUL 2024</SourceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- L2/L3 · subtitles peel off into a dataset; who used it
const SUBS = ['so today we’re going to', '[music]', 'okay so here’s the thing', 'let me show you', 'welcome back', 'don’t forget to', 'what’s up guys', 'and that’s it'];
const DatasetScene: React.FC = () => {
  const t = useT();
  const s = 401.2, e = 412.05;
  const tSub = wordAt('subtitles', 401); // 401.23
  const t170 = wordAt('170', 402.5); // 402.83
  const t48 = wordAt('48', 404.8); // 405.01
  const tData = wordAt('research', 407.2); // 407.43
  const names = [
    { n: 'Apple', at: wordAt('apple', 408.5) },
    { n: 'Nvidia', at: 409.29 },
    { n: 'Anthropic', at: wordAt('anthropic', 409.5) },
    { n: 'Salesforce', at: wordAt('salesforce', 410) },
  ];
  const tUsed = wordAt('used', 410.9); // 411.05
  const cam = 1000 * ease(t, 406.5, 407.6, Easing.bezier(0.6, 0, 0.2, 1)) + (t - s) * 10;
  const thumbs = Array.from({ length: 20 }).map((_, i) => ({ x: 100 + (i % 5) * 194, y: 480 + Math.floor(i / 5) * 117 }));
  const mouth = { x: 1290, y: 690 };
  return (
    <Shot s={s} e={e} fade={0.2} push={0.03}>
      <Footage file="s3_edit_timeline.mp4" s={s} e={406.9} trim={4.4} fade={0.4} opacity={0.42} push={0.03} drift={[-90, 0]}
        grade={{ sat: 0.3, bright: 0.5 }} scrim={SCRIM.even} />
      <Footage file="s3_server_cables.mp4" s={406.3} e={e} trim={1.0} fade={0.6} opacity={0.72} zoom={1.12} drift={[-260, 0]} push={0.05}
        grade={{ sat: 0.2, bright: 0.72, contrast: 1.2, sepia: 0.2 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.55) 0%, rgba(14,15,18,0.35) 50%, rgba(14,15,18,0.8) 100%)" />
      <div style={{ position: 'absolute', left: -cam, top: 0, width: 3200, height: 1080 }}>
        {/* counters */}
        <div style={{ position: 'absolute', left: 100, top: 110 }}>
          <Pop at={t170 - 0.15} style={{ display: 'flex', alignItems: 'baseline', gap: 28 }}>
            <Counter s={t170 - 0.1} dur={1.0} from={0} to={170000} suffix="+" size={120} />
            <Serif size={54} color={COL.paper2}>YouTube videos</Serif>
          </Pop>
          <Pop at={t48 - 0.15} style={{ display: 'flex', alignItems: 'baseline', gap: 28, marginTop: 4 }}>
            <Counter s={t48 - 0.1} dur={0.9} from={0} to={48000} size={120} color={COL.blueSoft} />
            <Serif size={54} color={COL.paper2}>channels</Serif>
          </Pop>
        </div>
        {/* thumbnails */}
        {thumbs.map((p, i) => {
          const a = ease(t, tSub - 0.2 + i * 0.03, tSub + 0.15 + i * 0.03, outE);
          return (
            <div key={i} style={{ position: 'absolute', left: p.x, top: p.y, opacity: a, transform: `scale(${0.9 + 0.1 * a})` }}>
              <BlurTile w={176} h={99} hue={(i * 47) % 360} seed={i + 30} />
              <div style={{ position: 'absolute', left: '50%', top: '50%', transform: 'translate(-50%,-50%)' }}><PlayIcon size={34} /></div>
            </div>
          );
        })}
        {/* funnel */}
        <svg width={700} height={1080} style={{ position: 'absolute', left: 1240, top: 0, opacity: ease(t, 402.4, 403.0) }}>
          <path d={`M 50 470 L 270 640 L 270 740 L 50 910 Z`} fill="rgba(47,98,233,0.10)" stroke={COL.blue} strokeWidth={3} />
          <path d={`M 270 690 L 300 690`} stroke={COL.blue} strokeWidth={3} />
        </svg>
        {/* subtitle strips peeling off and flying into the funnel */}
        {thumbs.flatMap((p, i) => [0].map((k) => {
          if (i % 2 === 1 && i % 5 !== 4) return null;
          const start = tSub + 0.3 + rnd(i + 40) * 1.6;
          const per = 2.2;
          if (t < start) return null;
          const c = ((t - start) / per) % 1;
          const n = Math.floor((t - start) / per);
          if (t > e - 0.4 && c < 0.2) return null;
          const q = Easing.bezier(0.5, 0, 0.8, 1)(c);
          const x0 = p.x + 20, y0 = p.y + 70;
          const x = lerp(q, x0, mouth.x + 140) ;
          const y = lerp(q, y0, mouth.y) - Math.sin(Math.PI * q) * 60;
          const o = Math.min(1, c * 6) * (1 - ease(c, 0.8, 1));
          const txt = SUBS[(i * 3 + k + n) % SUBS.length];
          return (
            <div key={`${i}-${k}`} style={{ position: 'absolute', left: x, top: y, opacity: o, transform: `scale(${1 - 0.5 * q})`, transformOrigin: '0 50%',
              fontFamily: MONO, fontSize: 22, color: COL.white, background: 'rgba(47,98,233,0.85)', padding: '4px 10px', borderRadius: 4, whiteSpace: 'nowrap' }}>{txt}</div>
          );
        }))}
        {/* dataset */}
        <Pop at={tData - 0.2} style={{ position: 'absolute', left: 1550, top: 520 }}>
          <div style={{ width: 440, height: 340, border: `3px solid ${COL.blue}`, borderRadius: 14, background: 'rgba(22,24,29,0.95)', padding: '26px 30px', boxSizing: 'border-box', boxShadow: '0 0 60px rgba(47,98,233,0.25)' }}>
            <Mono size={26} color={COL.white}>Research dataset</Mono>
            {Array.from({ length: 9 }).map((_, i) => {
              const w = 40 + rnd(i + 3) * 55;
              const p = ease(t, tData + i * 0.12, tData + 0.3 + i * 0.12);
              return <div key={i} style={{ height: 10, width: `${w * p}%`, background: i % 3 === 0 ? COL.blueSoft : '#3A3D45', borderRadius: 5, marginTop: 17 }} />;
            })}
          </div>
        </Pop>
        {/* who used it */}
        <svg width={400} height={1080} style={{ position: 'absolute', left: 1990, top: 0 }}>
          {names.map((nm, i) => {
            const y = 270 + i * 140;
            const p = ease(t, nm.at - 0.15, nm.at + 0.25);
            const used = ease(t, tUsed - 0.2, tUsed + 0.2);
            return <path key={i} d={`M 0 690 C 120 690, 80 ${y}, 200 ${y}`} stroke={used > 0 ? COL.red : COL.blue} strokeOpacity={0.6 + 0.4 * used} strokeWidth={3} fill="none" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - p} />;
          })}
        </svg>
        {names.map((nm, i) => (
          <Pop key={i} at={nm.at - 0.1} style={{ position: 'absolute', left: 2210, top: 270 + i * 140 - 44 }}>
            <Bold size={78}>{nm.n}</Bold>
          </Pop>
        ))}
        <div style={{ position: 'absolute', left: 2230, top: 830, whiteSpace: 'nowrap' }}><Stamp at={tUsed - 0.1} text="USED IT" size={70} rot={-6} /></div>
      </div>
      <SourceTag s={s} e={e}>PROOF NEWS, JUL 2024</SourceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- M · names + deleted videos
const ChannelsScene: React.FC = () => {
  const t = useT();
  const s = 412.0, e = 420.6; // holds into the response notes (dissolve, no dip to black)
  const names = [
    { n: 'MrBeast', at: 412.11 },
    { n: 'PewDiePie', at: wordAt('pewdiepie', 413.5) },
    { n: 'Marques Brownlee', at: 414.79 },
  ];
  const t12 = wordAt('12', 416); // 416.37
  const tDel = wordAt('related', 418.3); // "deleted" (transcribed as "related") 418.65
  const part2 = 415.75;
  return (
    <>
      <Shot s={s} e={part2 + 0.15} fade={0.15} push={0.05}>
        <div style={{ position: 'absolute', left: 300, top: 220 }}>
          <div style={{ ...paperStyle, width: 1320, padding: '60px 80px 50px', transform: 'rotate(0.7deg)' }}>
            <Mono size={26} color={COL.inkSoft}>In the dataset</Mono>
            <div style={{ height: 3, background: COL.ink, margin: '22px 0 16px' }} />
            {names.map((nm, i) => (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 40, padding: '18px 0', borderBottom: i < 2 ? '2px solid #CFC8B8' : 'none', opacity: ease(t, nm.at - 0.15, nm.at + 0.1) }}>
                <Mono size={24} color={COL.inkSoft} style={{ width: 160 }}>Channel</Mono>
                <div style={{ fontFamily: SERIF, fontSize: 104, color: COL.ink, lineHeight: 1.05 }}>
                  <Highlight p={ease(t, nm.at, nm.at + 0.45)}>{nm.n}</Highlight>
                </div>
              </div>
            ))}
          </div>
        </div>
      </Shot>
      <Shot s={part2} e={e} fade={0.3} push={0.05}>
        <div style={{ position: 'absolute', left: 80, top: 90, display: 'grid', gridTemplateColumns: 'repeat(7, 238px)', gap: 18 }}>
          {Array.from({ length: 28 }).map((_, i) => {
            const gone = rnd(i + 2) < 0.42;
            const g = gone ? ease(t, t12 + rnd(i) * 0.9, t12 + 0.25 + rnd(i) * 0.9) : 0;
            return (
              <div key={i} style={{ position: 'relative', width: 238, height: 134 + 28 }}>
                <div style={{ position: 'relative', width: 238, height: 134, borderRadius: 10, overflow: 'hidden' }}>
                  <BlurTile w={238} h={134} hue={(i * 61) % 360} seed={i + 70} />
                  <div style={{ position: 'absolute', inset: 0, background: '#0B0C0E', opacity: g, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                    <CrossIcon size={44} color={COL.grey} />
                  </div>
                </div>
                <div style={{ height: 8, marginTop: 10, width: `${55 + rnd(i + 9) * 40}%`, borderRadius: 4, background: COL.blue, opacity: 0.35 + 0.5 * g }} />
              </div>
            );
          })}
        </div>
        <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
          <Pop at={t12 - 0.2} until={419.95}>
            <div style={{ background: 'rgba(14,15,18,0.92)', padding: '40px 80px', borderRadius: 16, border: `2px solid ${COL.line}`, textAlign: 'center' }}>
              <Counter s={t12 - 0.15} dur={0.9} to={12000} suffix="+" size={170} />
              <Serif size={56} color={COL.paper2}>videos <span style={{ color: ease(t, tDel - 0.4, tDel) > 0.5 ? COL.red : COL.grey, fontStyle: 'italic' }}>since deleted</span> from YouTube</Serif>
            </div>
          </Pop>
        </AbsoluteFill>
      </Shot>
      <SourceTag s={s} e={420.3}>PROOF NEWS, JUL 2024</SourceTag>
    </>
  );
};

// ---------------------------------------------------------------- N · responses
const ResponsesScene: React.FC = () => {
  const t = useT();
  const s = 420.2, e = 429.65;
  const tTiny = wordAt('tiny', 423); // 423.54
  const tApple = wordAt('apple', 425.5); // 425.82
  const tPower = wordAt('power', 427.3); // 427.60
  const cam = 1240 * ease(t, tApple - 0.55, tApple + 0.25, Easing.bezier(0.65, 0, 0.25, 1));
  const notes = [
    { who: 'Anthropic said', at: 420.38, body: <>The dataset contained only a <Highlight p={ease(t, tTiny - 0.1, tTiny + 0.5)}>tiny subset</Highlight> of YouTube subtitles.</> },
    { who: 'Apple said', at: tApple - 0.1, body: <>The model trained on it <Highlight p={ease(t, tPower - 0.3, tPower + 0.4)}>doesn’t power</Highlight> Apple Intelligence.</> },
  ];
  return (
    <Shot s={s} e={e} fade={0.2} push={0.04}>
      {/* callback: the creator from "Imagine you're a YouTuber" keeps working behind the companies' statements */}
      <Footage file="s3_creator_desk.mp4" s={s} e={e} trim={2.6} fade={0.5} zoom={1.15} push={0.05} drift={[-140, 0]} blur={1.5}
        opacity={(x) => 0.42 + 0.12 * ease(x, tApple - 0.5, tApple + 0.3)} grade={{ sat: 0.3, bright: 0.5, contrast: 1.15, sepia: 0.12 }}
        scrim="radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.55) 0%, rgba(14,15,18,0.88) 100%)" />
      <div style={{ position: 'absolute', left: -cam, top: 0 }}>
        {notes.map((n, i) => (
          <Pop key={i} at={n.at} until={i === 0 ? tApple - 0.3 : undefined} from={40} style={{ position: 'absolute', left: 380 + i * 1240, top: 330 }}>
            <div style={{ ...paperStyle, width: 1160, padding: '64px 80px', transform: `rotate(${i ? 1 : -1}deg)` }}>
              <Mono size={26} color={COL.inkSoft}>Response · {n.who}</Mono>
              <div style={{ fontFamily: SERIF, fontSize: 76, lineHeight: 1.14, color: COL.ink, marginTop: 30 }}>{n.body}</div>
            </div>
          </Pop>
        ))}
      </div>
      <SourceTag s={s} e={e - 0.1}>PROOF NEWS, JUL 2024</SourceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- P1 · a question becomes data
const QUESTION = 'How do I ask my boss for a raise?';
const ChatScene: React.FC = () => {
  const t = useT();
  const s = 431.45, e = 434.72;
  const tData = wordAt('data', 433.4); // 433.64
  const morph = ease(t, tData - 0.2, tData + 0.05);
  const words = QUESTION.split(' ');
  const win = ease(t, s + 0.25, s + 0.75, outE);
  return (
    <Shot s={s} e={e} fade={0.08} push={0.05}>
      <Kicker style={{ position: 'absolute', left: 130, top: 110 }}>Every question you type</Kicker>
      <div style={{ position: 'absolute', left: 310, top: 200, width: 1300, height: 640, borderRadius: 24, background: 'rgba(22,24,29,0.9)', border: `2px solid ${COL.line}`, boxShadow: '0 30px 80px rgba(0,0,0,0.5)',
        opacity: win, transform: `translateY(${(1 - win) * 70}px) scale(${0.94 + 0.06 * win})` }}>
        <div style={{ height: 80, borderBottom: `2px solid ${COL.line}`, display: 'flex', alignItems: 'center', padding: '0 36px', gap: 12 }}>
          {[0, 1, 2].map((i) => <div key={i} style={{ width: 14, height: 14, borderRadius: 7, background: '#3A3D45' }} />)}
          <Mono size={24} style={{ marginLeft: 20 }}>New chat</Mono>
        </div>
        <div style={{ position: 'absolute', right: 50, top: 150, maxWidth: 900, opacity: 1 - morph, transform: `translateY(${-30 * morph}px)` }}>
          <div style={{ background: COL.blue, color: COL.white, fontFamily: SANS, fontSize: 50, padding: '26px 36px', borderRadius: '30px 30px 6px 30px' }}>
            {typed(QUESTION, t, s + 0.3, 24)}<span style={{ opacity: Math.floor(t * 2) % 2 ? 1 : 0 }}>|</span>
          </div>
        </div>
        <div style={{ position: 'absolute', left: 60, right: 60, top: 170, display: 'flex', flexWrap: 'wrap', gap: 16, justifyContent: 'flex-end' }}>
          {words.map((w, i) => {
            const p = ease(t, tData + 0.02 + i * 0.05, tData + 0.27 + i * 0.05, outE);
            return (
              <div key={i} style={{ opacity: p, transform: `translateY(${(1 - p) * 20}px)`, textAlign: 'center' }}>
                <div style={{ fontFamily: MONO, fontSize: 40, color: COL.white, border: `2px solid ${COL.blue}`, background: 'rgba(47,98,233,0.18)', padding: '10px 18px', borderRadius: 8 }}>{w}</div>
                <div style={{ fontFamily: MONO, fontSize: 22, color: COL.blueSoft, marginTop: 8 }}>{1000 + Math.floor(rnd(i + 5) * 89000)}</div>
              </div>
            );
          })}
        </div>
        <Pop at={tData + 0.2} style={{ position: 'absolute', left: 60, bottom: 60 }}>
          <Serif size={78} italic>is data too.</Serif>
        </Pop>
      </div>
    </Shot>
  );
};

// ---------------------------------------------------------------- P2/P3 · the setting
const SettingScene: React.FC = () => {
  const t = useT();
  const s = 434.6, e = 444.62; // holds "it may be on" ~1.3 s, dissolving into the fork
  const tSet = wordAt('setting', 435.8); // 436.02
  const tChats = wordAt('chats', 439.5); // 439.96
  const tTrain = wordAt('train', 440.6); // 440.84
  const tNever = wordAt('never', 442.4); // 442.66
  const tOn = 443.84;
  const zoom = ease(t, tNever - 0.45, tNever + 0.35, Easing.bezier(0.6, 0, 0.2, 1));
  const tDec = wordAt('decides', 436.5); // 436.76
  // "decides whether": the switch wavers, undecided, through the pause, then settles on "?" until "on"
  const env = ease(t, tDec - 0.05, tDec + 0.3) * (1 - ease(t, tNever - 0.4, tNever));
  const on = t < tOn - 0.05 ? 0.5 + 0.4 * env * Math.sin((t - tDec) * Math.PI * 1.15) : interpolate(t, [tOn - 0.05, tOn + 0.15], [0.5, 1], clampOpt);
  const drift = interpolate(t, [s, tNever], [24, -24], clampOpt) * (1 - zoom);
  const rowGlow = ease(t, tSet - 0.1, tSet + 0.3) * (0.75 + 0.25 * Math.sin((t - tSet) * 4));
  const flow = ease(t, tChats - 0.3, tChats + 0.2);
  const lit = ease(t, tTrain - 0.1, tTrain + 0.3);
  const toggle = { x: 1010, y: 765 }; // focus: the setting row
  // a slow creep toward the setting row while the toggle wavers, so the card never sits still, then the zoom on "never"
  const creep = 0.07 * interpolate(t, [s, tNever - 0.45], [0, 1], clampOpt);
  const Z = (1 + creep) * (1 + 0.5 * zoom);
  const tIt = wordAt('it', 443.3); // 443.3
  return (
    <Shot s={s} e={e} fade={0.2} push={0.03}>
      <AbsoluteFill style={{ transform: `translate(${(960 - toggle.x) * zoom + drift}px, ${(520 - toggle.y) * zoom}px) scale(${Z})`, transformOrigin: `${toggle.x}px ${toggle.y}px` }}>
        <Kicker style={{ position: 'absolute', left: 130, top: 110, opacity: 1 - zoom }}>Most chatbots have a setting</Kicker>
        {/* chats */}
        <div style={{ position: 'absolute', left: 100, top: 540, opacity: 1 - zoom }}>
          {[0, 1, 2].map((i) => (
            <Pop key={i} at={s + 0.1 + i * 0.12} style={{ marginBottom: 18, marginLeft: i % 2 ? 50 : 0 }}>
              <div style={{ width: 250, height: 64, borderRadius: '22px 22px 6px 22px', background: COL.blue, padding: '0 22px', display: 'flex', alignItems: 'center' }}>
                <div style={{ height: 10, width: `${60 + rnd(i) * 30}%`, borderRadius: 5, background: 'rgba(255,255,255,0.6)' }} />
              </div>
            </Pop>
          ))}
          <Mono size={24} style={{ marginTop: 10 }}>Your chats</Mono>
        </div>
        {/* flow lines */}
        <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, opacity: flow * (1 - zoom) }}>
          <path d={`M 420 640 C 520 640, 520 650, 600 650`} stroke={COL.blue} strokeWidth={4} fill="none" strokeDasharray="12 12" strokeDashoffset={-t * 120} />
          <path d={`M 1420 650 C 1480 650, 1480 640, 1530 640`} stroke={COL.blue} strokeWidth={4} fill="none" strokeDasharray="12 12" strokeDashoffset={-t * 120} />
        </svg>
        {/* settings card */}
        <Pop at={s + 0.05} style={{ position: 'absolute', left: 600, top: 290 }}>
          <div style={{ width: 820, background: COL.bg2, border: `2px solid ${COL.line}`, borderRadius: 24, padding: '40px 44px', boxShadow: '0 30px 80px rgba(0,0,0,0.5)' }}>
            <Serif size={64} style={{ opacity: 1 - zoom }}>Settings</Serif>
            {['General', 'Notifications', 'Data controls'].map((r, i) => (
              <div key={i} style={{ fontFamily: SANS, fontSize: 40, color: COL.grey, padding: '18px 0', borderBottom: `2px solid ${COL.line}`, opacity: 1 - zoom }}>{r}</div>
            ))}
            <div style={{ marginTop: 26, display: 'flex', alignItems: 'center', gap: 30, padding: '26px 28px', borderRadius: 16,
              border: `3px solid ${rowGlow > 0.4 ? COL.blueSoft : COL.line}`, background: `rgba(47,98,233,${0.14 * rowGlow})`, boxShadow: `0 0 ${36 * rowGlow}px rgba(47,98,233,${0.3 * rowGlow})` }}>
              <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 40, color: COL.white, lineHeight: 1.15, flex: 1 }}>Use my chats to train future models</div>
              <div style={{ position: 'relative' }}>
                <Toggle on={on} w={120} color={COL.blue} />
                {t < tOn && <div style={{ position: 'absolute', top: 120 * 0.58 * 0.08, left: 120 * 0.58 * 0.08 + (120 - 120 * 0.58) * on, width: 120 * 0.58 * 0.84, height: 120 * 0.58 * 0.84, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 34, color: COL.ink }}>?</div>}
              </div>
            </div>
          </div>
        </Pop>
        {/* future models */}
        <div style={{ position: 'absolute', left: 1530, top: 570, opacity: (0.35 + 0.65 * lit) * (1 - zoom) }}>
          <div style={{ width: 300, padding: '30px 0', textAlign: 'center', border: `3px solid ${COL.blue}`, borderRadius: 14, background: `rgba(47,98,233,${0.15 * lit})`, boxShadow: `0 0 ${50 * lit}px rgba(47,98,233,0.4)` }}>
            <Mono size={24} color={COL.white}>Future</Mono>
            <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 46, color: COL.white }}>models</div>
          </div>
        </div>
      </AbsoluteFill>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 820, textAlign: 'center' }}>
        <Pop at={tNever - 0.2}><Serif size={66} italic>If you’ve never looked…</Serif></Pop>
        <Pop at={tIt - 0.05}><Bold size={84} color={COL.blueSoft} style={{ marginTop: 8 }}>it may be on.</Bold></Pop>
      </div>
    </Shot>
  );
};

// ---------------------------------------------------------------- Q1 · not only training: the fork
const ForkScene: React.FC = () => {
  const t = useT();
  const s = 444.42, e = 447.0;
  const tChats = wordAt('chats', 444.5); // 444.58
  const tOnly = wordAt('only', 445.2); // 445.36
  const tTrain = wordAt('training', 446); // 446.32
  const up = ease(t, tChats - 0.1, tChats + 0.45);
  const down = ease(t, tOnly - 0.05, tOnly + 0.5);
  const court = ease(t, tOnly + 0.3, tOnly + 0.65, outE);
  // after "training", the camera pushes into the court paper, handing over to the NYT order
  const push = ease(t, tTrain + 0.05, e, Easing.bezier(0.5, 0, 0.85, 1));
  const Z = 1 + 0.45 * push;
  return (
    <Shot s={s} e={e} fade={0.15} push={0.03}>
      <AbsoluteFill style={{ transform: `scale(${Z})`, transformOrigin: '1390px 790px' }}>
        <Kicker style={{ position: 'absolute', left: 130, top: 110, opacity: 1 - push }}>Your chats don’t only end up in training</Kicker>
        <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, opacity: 1 - 0.6 * push }}>
          <path d="M 560 560 L 860 560 C 990 560, 990 330, 1120 330" stroke={COL.blue} strokeWidth={6} fill="none" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - up} />
          <path d="M 860 560 C 990 560, 990 790, 1120 790" stroke={COL.red} strokeWidth={6} fill="none" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - down} />
        </svg>
        <div style={{ position: 'absolute', left: 150, top: 430, display: 'flex', flexDirection: 'column', gap: 18, opacity: 1 - 0.6 * push }}>
          {[0, 1, 2].map((i) => (
            <Pop key={i} at={s + i * 0.08} style={{ marginLeft: i % 2 ? 50 : 0 }}>
              <div style={{ width: 340, height: 74, borderRadius: '24px 24px 6px 24px', background: COL.blue, padding: '0 26px', display: 'flex', alignItems: 'center', boxSizing: 'border-box' }}>
                <div style={{ height: 11, width: `${55 + rnd(i + 4) * 35}%`, borderRadius: 6, background: 'rgba(255,255,255,0.6)' }} />
              </div>
            </Pop>
          ))}
        </div>
        {/* training: same box as the previous scene's "Future models" */}
        <div style={{ position: 'absolute', left: 1140, top: 240, opacity: up * (1 - 0.6 * push) }}>
          <div style={{ width: 400, padding: '30px 0', textAlign: 'center', border: `3px solid ${COL.blue}`, borderRadius: 14, background: 'rgba(47,98,233,0.15)', boxShadow: '0 0 50px rgba(47,98,233,0.35)' }}>
            <Mono size={24} color={COL.white}>Training</Mono>
            <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 52, color: COL.white }}>Future models</div>
          </div>
        </div>
        {/* court */}
        <div style={{ position: 'absolute', left: 1140, top: 660, opacity: court, transform: `translateY(${(1 - court) * 40}px) rotate(-1.5deg)` }}>
          <div style={{ ...paperStyle, width: 500, padding: '30px 40px 34px', borderLeft: `10px solid ${COL.red}` }}>
            <Mono size={24} color={COL.red}>Court</Mono>
            <div style={{ fontFamily: SERIF, fontSize: 76, color: COL.ink, lineHeight: 1.05, marginTop: 6 }}>A lawsuit</div>
            {[0.85, 0.6].map((w, i) => <div key={i} style={{ height: 10, width: `${w * 100}%`, background: '#CFC8B8', marginTop: 16, borderRadius: 5 }} />)}
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ---------------------------------------------------------------- Q2/Q3 · NYT v. OpenAI order
const CourtScene: React.FC = () => {
  const t = useT();
  const s = 446.9, e = 457.08;
  const tCase = wordAt('new', 447); // 447.2
  const tJudge = wordAt('judge', 448); // 448.32
  const tHand = wordAt('hand', 449.3); // 449.52
  const t20 = wordAt('20', 449.7); // 449.92
  const tDe = 450.56;
  const tEv = wordAt('evidence', 453.4); // 453.64
  const tFought = wordAt('fought', 454.3); // 454.54
  const tPriv = wordAt('privacy', 456); // 456.5
  const shift = ease(t, tFought - 0.7, tFought - 0.05, Easing.bezier(0.6, 0, 0.2, 1));
  const tPaper = tJudge - 0.4; // establishing shot holds through "In the New York Times case", the order lands on "judge"
  const rise = ease(t, tPaper, tPaper + 0.55, outE);
  return (
    <Shot s={s} e={e} fade={0.2} push={0.02}>
      <Footage file="s3_sdny_moynihan_courthouse.jpg" still s={s} e={e} fade={0.25} zoom={1.12} push={0.14} origin="50% 38%" objPos="50% 40%"
        opacity={(x) => 1 - 0.68 * ease(x, tPaper - 0.1, tPaper + 0.5)} grade={{ sat: 0.35, bright: 0.66, contrast: 1.15, sepia: 0.1 }}
        scrim="linear-gradient(0deg, rgba(14,15,18,0.92) 0%, rgba(14,15,18,0.45) 40%, rgba(14,15,18,0.25) 70%, rgba(14,15,18,0.5) 100%)" />
      {/* lower third over the building */}
      <div style={{ position: 'absolute', left: 130, bottom: 150, opacity: 1 - rise }}>
        <Pop at={s + 0.15}><Kicker color={COL.paper2}>U.S. District Court · Southern District of New York</Kicker></Pop>
        <div style={{ fontFamily: SERIF, fontSize: 104, color: COL.white, lineHeight: 1.05, marginTop: 14, letterSpacing: -1 }}>{typed('New York Times v. OpenAI', t, tCase - 0.05, 34)}</div>
      </div>
      <div style={{ position: 'absolute', left: 260 - 200 * shift, top: 130, transform: `translateY(${(1 - rise) * 900}px) rotate(${-0.8 - 2 * (1 - rise)}deg) scale(${1 - 0.18 * shift})`, transformOrigin: '0 0', opacity: rise > 0 ? 1 : 0 }}>
        <div style={{ ...paperStyle, width: 1400, height: 790, padding: '56px 80px 150px', position: 'relative' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <Mono size={26} color={COL.inkSoft}>The case</Mono>
            <Mono size={26} color={COL.ink}>Court order</Mono>
          </div>
          <div style={{ fontFamily: SERIF, fontSize: 92, color: COL.ink, lineHeight: 1.05, marginTop: 14, letterSpacing: -1 }}>
            {typed('New York Times v. OpenAI', t, tCase - 0.05, 34)}
          </div>
          <div style={{ height: 3, background: COL.ink, margin: '24px 0 30px', width: `${100 * ease(t, tCase + 0.3, tCase + 0.9, outE)}%` }} />
          <Pop at={tJudge - 0.12}><div style={{ fontFamily: SERIF, fontSize: 66, color: COL.ink }}>A judge ordered OpenAI to <Highlight p={ease(t, tHand - 0.1, tHand + 0.4)}>hand over</Highlight></div></Pop>
          <div style={{ opacity: ease(t, t20 - 0.2, t20) }}><Counter s={t20 - 0.15} dur={1.1} to={20000000} size={160} color={COL.ink} /></div>
          <Pop at={tDe - 0.1}><div style={{ fontFamily: SERIF, fontSize: 62, color: COL.ink }}>de-identified ChatGPT conversations</div></Pop>
          <div style={{ position: 'absolute', right: 70, bottom: 36, whiteSpace: 'nowrap' }}><Stamp at={tEv - 0.05} text="AS EVIDENCE" size={60} rot={-5} /></div>
        </div>
      </div>
      {t > tFought - 0.8 && (
        <div style={{ position: 'absolute', left: 1250 + 800 * (1 - shift), top: 400, width: 610 }}>
          <div style={{ background: COL.bg2, borderLeft: `10px solid ${COL.red}`, padding: '40px 44px', boxShadow: '0 30px 80px rgba(0,0,0,0.6)', borderRadius: '0 14px 14px 0' }}>
            <Mono size={24} color={COL.red}>OpenAI’s response</Mono>
            <div style={{ fontFamily: SERIF, fontSize: 64, lineHeight: 1.1, color: COL.white, marginTop: 18 }}>
              Fought the order, citing <span style={{ fontStyle: 'italic', color: ease(t, tPriv - 0.6, tPriv) > 0.5 ? COL.paper : COL.white }}>user privacy</span>.
            </div>
          </div>
        </div>
      )}
      <SourceTag s={s + 0.1} e={e - 0.05}>NYT v. OPENAI · ORDER AFFIRMED JAN 2026</SourceTag>
      <PlaceTag s={s + 0.1} e={e - 0.05} size={17}>PHOTO: KEN LUND, CC BY-SA 2.0, VIA WIKIMEDIA COMMONS</PlaceTag>
    </Shot>
  );
};

// ---------------------------------------------------------------- R · so I checked mine
const CheckedScene: React.FC = () => {
  const t = useT();
  const s = 457.0, e = 463.75;
  const tImp = wordAt('improve', 458); // 458.29
  const tEvery = wordAt('everyone', 458.9); // 459.15
  const tOn = wordAt('on', 459.9); // 459.99
  const tDont = wordAt("don't", 460.4); // 460.59
  const ring = ease(t, tOn - 0.1, tOn + 0.3) * (1 - 0.6 * ease(t, tOn + 0.6, tOn + 1.4));
  const late = 1 + 0.06 * interpolate(t, [tDont, e], [0, 1], clampOpt);
  const tPhone = tImp - 0.35;
  return (
    <Shot s={s} e={e} fade={0.08} push={0.04} origin="70% 50%">
      {/* mirrored so the real phone sits exactly where the settings screen lands */}
      <Footage file="s3_phone_dark_room.mp4" s={s} e={e} trim={1.2} fade={0.12} flip zoom={1.3} offset={[160, -78]} push={0.06}
        opacity={(x) => 1 - 0.7 * ease(x, tPhone, tPhone + 0.5)} grade={{ sat: 0.4, bright: 0.58, contrast: 1.15, sepia: 0.1 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.9) 0%, rgba(14,15,18,0.7) 40%, rgba(14,15,18,0.15) 70%, rgba(14,15,18,0.35) 100%)" />
      <AbsoluteFill style={{ transform: `scale(${late})`, transformOrigin: '1420px 420px' }}>
        <div style={{ position: 'absolute', left: 130, top: 250, width: 940 }}>
          <Kicker>So I checked mine</Kicker>
          <Pop at={tImp - 0.15}>
            <Serif size={90} style={{ marginTop: 26 }}>“<InkHi text="Improve the model for everyone." p={ease(t, tImp - 0.05, tEvery + 0.35, Easing.linear)} />”</Serif>
          </Pop>
          <Pop at={tOn - 0.25}><Bold size={110} color={COL.blueSoft} style={{ marginTop: 40 }}>It was on.</Bold></Pop>
          <Pop at={tDont - 0.1}><Serif size={56} italic color={COL.paper2} style={{ marginTop: 26 }}>I don’t remember ever turning it on.</Serif></Pop>
        </div>
        <Pop at={tPhone} from={120} style={{ position: 'absolute', left: 1180, top: 90 }}>
          <Phone w={480} h={900}>
            <div style={{ position: 'absolute', top: 80, left: 0, right: 0, padding: '0 30px' }}>
              <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 40, color: COL.white }}>‹  Data controls</div>
              <div style={{ marginTop: 40, padding: '26px 24px', borderRadius: 18, background: '#1B1E24', display: 'flex', alignItems: 'center', gap: 20, position: 'relative' }}>
                <div style={{ fontFamily: SANS, fontSize: 38, color: COL.white, lineHeight: 1.18, flex: 1 }}>Improve the model for everyone</div>
                <Toggle on={1} w={104} color={COL.blue} />
                <div style={{ position: 'absolute', inset: -8, borderRadius: 22, border: `4px solid ${COL.hi}`, opacity: ring }} />
              </div>
              {[0.7, 0.5, 0.6].map((w, i) => (
                <div key={i} style={{ marginTop: 22, padding: '30px 24px', borderRadius: 18, background: '#16191E' }}>
                  <div style={{ height: 12, width: `${w * 100}%`, borderRadius: 6, background: '#2C2F37' }} />
                </div>
              ))}
            </div>
          </Phone>
        </Pop>
      </AbsoluteFill>
    </Shot>
  );
};

// ---------------------------------------------------------------- section
export const S3: React.FC = () => {
  const t = useT();
  if (t < SEC_S || t >= SEC_E) return null;
  return (
    <AbsoluteFill>
      <AccidentScene />
      <ChapterCard s={344.91} e={347.81} num="03" title="Your Turn" />
      <YouScene />
      <ProblemBoard s={352.99} e={354.6} idx={0} />
      <PostsScene />
      <MetaScene />
      <MapScene />
      <SameAppScene />
      <ProblemBoard s={392.49} e={394.4} idx={1} />
      <YouTuberScene />
      <ProofScene />
      <DatasetScene />
      <ChannelsScene />
      <ResponsesScene />
      <ProblemBoard s={429.62} e={431.6} idx={2} />
      <Footage file="s3_typing_dark.mp4" s={431.45} e={442.75} trim={0} fade={0.35} push={0.08}
        opacity={(x) => 1 - 0.4 * ease(x, 434.4, 435.2)} grade={{ sat: 0.5, bright: 1.25, contrast: 1.1 }} scrim="radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.2) 0%, rgba(14,15,18,0.6) 100%)" />
      <ChatScene />
      <SettingScene />
      <ForkScene />
      <CourtScene />
      <CheckedScene />
      {t >= 463.75 && <AbsoluteFill style={{ background: '#050506' }} />}
    </AbsoluteFill>
  );
};
