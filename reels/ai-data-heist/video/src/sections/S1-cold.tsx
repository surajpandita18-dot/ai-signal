// S1 part 1: REC 01 cold open (0 → ~41 s). Fast cuts, 2–4 s per beat.
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, Shot, Headline, Bold, Kicker, Paper, Stamp, Door, BlurTile, typed } from '../kit';
import { At, In, Punch, Src, Label, Strike, Under, FaceSil, TileWall, tilePos, SBar, CourtSheet, rnd } from './S1-parts';
import { Foot, SCRIM, PlaceTag } from './S1-footage';

// ---------- A · 0–5.5 · the upload ----------
const Upload: React.FC = () => {
  const t = useT();
  const up = ease(t, 2.95, 4.5);
  const fly = ease(t, 4.6, 5.25, outE);
  const chip = ease(t, 5.0, 5.3);
  const text = t < 2.72 ? typed('search by image', t, 0.75, 17) : up < 1 ? `uploading… ${Math.round(up * 100)}%` : 'photo uploaded';
  // card centre (790, 700) → chip centre (546, 382)
  const cx = lerp(fly, 0, 546 - 790), cy = lerp(fly, 0, 382 - 700), sc = lerp(fly, 1, 0.2);
  return (
    <Shot s={0} e={5.55} fade={0} push={0.06} origin="50% 45%">
      <AbsoluteFill style={{ alignItems: 'center' }}>
        <div style={{ position: 'absolute', top: 210, fontFamily: MONO, fontSize: 34, letterSpacing: 12, color: COL.grey }}>{typed('SEPTEMBER 2022', t, 0.25, 22)}</div>
        <At x={410} y={330}><SBar text={text} chip={chip} /></At>
        {t >= 2.45 && fly < 1 && (
          <div style={{ position: 'absolute', left: 790 - 160, top: 700 - 190, transform: `translate(${cx}px,${cy}px) scale(${sc})`, opacity: Math.min(ease(t, 2.45, 2.8), 1 - ease(t, 5.0, 5.25)) }}>
            <FaceSil w={320} h={380} blur={8} />
            <div style={{ position: 'absolute', left: 0, right: 0, top: 380 * (0.1 + 0.8 * ((t * 0.9) % 1)), height: 3, background: COL.blueSoft, opacity: 0.8 * (1 - fly) }} />
          </div>
        )}
        <At x={1010} y={590} style={{ opacity: 1 - fly }}>
          <In at={3.3}><Label>Upload</Label></In>
          <In at={3.7}><div style={{ fontFamily: SERIF, fontSize: 72, color: COL.white, marginTop: 10 }}>A photo of her own face</div></In>
          <In at={2.95}><div style={{ marginTop: 26, width: 460, height: 8, background: COL.bg2, borderRadius: 4 }}><div style={{ width: `${up * 100}%`, height: 8, background: COL.blue, borderRadius: 4 }} /></div></In>
        </At>
        <At x={450} y={480} style={{ opacity: ease(t, 0.5, 1.0) * (1 - ease(t, 2.4, 2.7)) }}>
          <Label>An artist · a website · her own photo</Label>
        </At>
      </AbsoluteFill>
    </Shot>
  );
};

// ---------- B+C · 5.5–12.3 · the search, two matches ----------
const RED: [number, number][] = [[11, 6], [13, 7]];
const Search: React.FC = () => {
  const t = useT();
  const cell = 78;
  const found = 9.72;
  const zOut = lerp(ease(t, 5.5, 9.2, outE), 1.9, 1.0);
  const push = ease(t, 10.3, 12.4, (x) => x);
  const zoom = zOut * lerp(push, 1, 1.9);
  const m1 = { x: 11 * cell + 35, y: 6 * cell + 35 }, m2 = { x: 13 * cell + 35, y: 7 * cell + 35 };
  const fx = lerp(ease(t, 9.8, 11), 960, (m1.x + m2.x) / 2 + 20), fy = lerp(ease(t, 9.8, 11), 540, (m1.y + m2.y) / 2 + 20);
  const scan = t < found ? ((t - 5.6) / 1.35) % 1 : -1;
  const redP = ease(t, found, found + 0.25);
  const dim = ease(t, found, found + 0.5);
  const p1 = tilePos(13, 7, cell, zoom, fx, fy);
  return (
    <Shot s={5.5} e={12.3} fade={0.1} push={0}>
      <TileWall id="cold" cell={cell} zoom={zoom} fx={fx} fy={fy} red={RED} redP={redP} dim={dim} scan={scan} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0) 30%, rgba(14,15,18,0.75) 100%)' }} />
      <At x={560} y={48} style={{ transform: 'scale(0.72)', transformOrigin: '50% 0', opacity: 1 - ease(t, found, found + 0.4) }}>
        <SBar text={typed('searching…', t, 5.62, 20)} chip={1} w={800} />
      </At>
      <At x={0} y={930} w={1920} style={{ textAlign: 'center', opacity: 1 - ease(t, found - 0.2, found) }}>
        <span style={{ background: 'rgba(14,15,18,0.85)', padding: '12px 26px', borderRadius: 8 }}>
          <Label color={COL.white} style={{ display: 'inline' }}>One of the biggest image collections ever built for AI</Label>
        </span>
      </At>
      {t >= 10.1 && (
        <At x={p1.x + 70 * Math.min(zoom, 2.2)} y={p1.y - 30}>
          <Punch at={10.15}><Bold size={64} color={COL.red}>2 matches</Bold></Punch>
          <In at={10.9}><div style={{ fontFamily: SERIF, fontSize: 48, color: COL.white, marginTop: 6 }}>she knew very well</div></In>
        </At>
      )}
    </Shot>
  );
};

// ---------- D · 12.3–18.1 · medical photos ----------
const Medical: React.FC = () => {
  const t = useT();
  const nob = ease(t, 16.6, 17.0);
  return (
    <Shot s={12.25} e={18.1} fade={0.12} push={0.05} origin="35% 50%">
      {/* real archive insert: hands filing papers in a drawer (1947, public domain) behind the folder */}
      <Foot file="archive_file_drawer_1947.mp4" s={12.25} e={18.1} trim={0.2} fade={0.15} push={0.06} zoom={1.05} objPos="50% 40%"
        opacity={(t) => 0.95 - 0.3 * ease(t, 16.5, 17.2)} grade={{ sat: 0.4, bright: 0.8, contrast: 1.15, sepia: 0.14 }}
        scrim="linear-gradient(270deg, rgba(14,15,18,0.92) 0%, rgba(14,15,18,0.72) 42%, rgba(14,15,18,0.1) 75%, rgba(14,15,18,0.3) 100%)" />
      {/* manila patient folder */}
      <div style={{ position: 'absolute', left: 150, top: 190, width: 800, height: 700, transform: 'rotate(-2deg)' }}>
        <div style={{ position: 'absolute', left: 0, top: -46, width: 300, height: 60, background: '#C9B98F', borderRadius: '12px 12px 0 0' }} />
        <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#D8C79C,#C6B486)', borderRadius: 6, boxShadow: '0 30px 80px rgba(0,0,0,0.6)' }} />
        <div style={{ position: 'absolute', left: 26, top: -34, fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: '#4A3F25' }}>PATIENT FILE</div>
        <div style={{ position: 'absolute', left: 70, top: 110, transform: `rotate(-3deg) translateY(${(1 - ease(t, 12.3, 12.8, outE)) * 40}px)` }}><BlurTile w={300} h={380} hue={355} seed={4} red={0.35} /></div>
        <div style={{ position: 'absolute', left: 410, top: 150, transform: `rotate(2.5deg) translateY(${(1 - ease(t, 12.5, 13.0, outE)) * 40}px)` }}><BlurTile w={300} h={380} hue={355} seed={9} red={0.35} /></div>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 34, textAlign: 'center' }}><Label color="#4A3F25" size={22}>Blurred · never shown</Label></div>
      </div>
      <At x={1060} y={250} w={800}>
        <div style={{ opacity: 1 - 0.65 * nob }}>
          <In at={12.32}><Bold size={84} color={COL.white}>Medical photos.</Bold></In>
          <In at={13.64}><div style={{ fontFamily: SERIF, fontSize: 64, color: COL.white, marginTop: 26 }}>Taken by her doctor.</div></In>
          <In at={14.9}><div style={{ fontFamily: SERIF, fontSize: 64, color: COL.white, marginTop: 10 }}>Meant for her medical file.</div></In>
        </div>
        <In at={16.68} dy={30}><Headline size={130} italic style={{ marginTop: 44 }}><Under p={ease(t, 17.0, 17.6)}>Nobody else.</Under></Headline></In>
      </At>
      <Src s={12.4} e={18.0}>Biometric Update, Sept 2022</Src>
    </Shot>
  );
};

// ---------- E · 18.1–22.3 · in a dataset, training generators ----------
const Dataset: React.FC = () => {
  const t = useT();
  const flow = ease(t, 20.1, 20.6);
  const parts = Array.from({ length: 26 }).map((_, i) => {
    const sp = 0.55 + rnd(i) * 0.5;
    const ph = ((t - 20.1) * sp + rnd(i * 3)) % 1;
    const y0 = 260 + rnd(i * 7) * 560;
    const y = lerp(ph, y0, 540 + (rnd(i * 5) - 0.5) * 120);
    const isRed = i === 3 || i === 17;
    return <div key={i} style={{ position: 'absolute', left: lerp(ph, 1060, 1350), top: y, width: isRed ? 22 : 14, height: isRed ? 22 : 14, borderRadius: 3, background: isRed ? COL.red : COL.blueSoft, opacity: flow * Math.min(1, ph * 6, (1 - ph) * 6) }} />;
  });
  return (
    <Shot s={18.05} e={22.35} fade={0.12} push={0.05}>
      <Foot file="cern_aisle.jpg" s={18.05} e={22.35} fade={0.2} push={0.1} zoom={1.0} offset={[330, 0]} origin="50% 50%"
        opacity={(t) => 0.35 + 0.35 * ease(t, 19.2, 20.4)} grade={{ sat: 0.4, bright: 0.5, contrast: 1.2, sepia: 0.05 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.92) 0%, rgba(14,15,18,0.85) 50%, rgba(14,15,18,0.2) 78%, rgba(14,15,18,0.45) 100%)" />
      <At x={120} y={150}><In at={18.12}><Label>A dataset</Label></In></At>
      <div style={{ position: 'absolute', left: 120, top: 200, width: 900, height: 680, overflow: 'hidden', borderRadius: 12, border: `2px solid ${COL.line}` }}>
        <TileWall id="ds" cell={60} zoom={lerp(ease(t, 18.05, 22.3, (x) => x), 1.25, 1.0)} fx={450} fy={340} red={[[6, 5], [8, 6]]} redP={1} dim={0.25} />
      </div>
      {parts}
      <div style={{ position: 'absolute', left: 1360, top: 400, width: 460, height: 280, border: `3px solid ${t > 20.2 ? COL.blue : COL.line}`, borderRadius: 16, background: 'rgba(47,98,233,0.08)', display: 'flex', flexDirection: 'column', justifyContent: 'center', padding: '0 40px', boxSizing: 'border-box', opacity: ease(t, 19.2, 19.7), boxShadow: `0 0 ${80 * flow}px rgba(47,98,233,0.35)` }}>
        <Label color={COL.blueSoft}>Used to train</Label>
        <div style={{ fontFamily: SERIF, fontSize: 64, color: COL.white, lineHeight: 1.05, marginTop: 12 }}>AI image generators</div>
      </div>
      <Src s={18.2} e={22.3}>Biometric Update, Sept 2022 · LAION-5B</Src>
    </Shot>
  );
};

// ---------- F · 22.3–26.8 · a heist? the door ----------
const Heist: React.FC = () => {
  const t = useT();
  const open = ease(t, 23.4, 24.6, outE);
  return (
    <Shot s={22.3} e={26.82} fade={0.1} push={0.05} origin="30% 50%">
      <At x={330} y={225}><Door open={open} h={640} /></At>
      <At x={860} y={250} w={1000}>
        <In at={22.4}><Kicker>It sounds like</Kicker></In>
        <In at={23.45} dy={30}><Headline size={170} style={{ marginTop: 6 }}>a heist.</Headline></In>
        <div style={{ marginTop: 50, fontFamily: SERIF, fontSize: 72, color: COL.white, lineHeight: 1.3 }}>
          <In at={24.2}><Strike p={ease(t, 24.86, 25.25)}>Broken window</Strike></In>
          <In at={25.6}><Strike p={ease(t, 26.4, 26.75)}>Cracked safe</Strike></In>
        </div>
      </At>
    </Shot>
  );
};

// ---------- G · 26.8–30.8 · courts couldn't agree ----------
const Courts: React.FC = () => {
  const t = useT();
  const a = ease(t, 27.4, 27.9, outE), b = ease(t, 28.1, 28.6, outE);
  return (
    <Shot s={26.8} e={30.85} fade={0.1} push={0.05}>
      {/* real establishing shot: the San Francisco federal courthouse, tilting up the facade */}
      <Foot file="federal_courthouse_sf.jpg" s={26.8} e={30.85} fade={0.12} push={0.08} zoom={1.15} objPos="50% 86%" drift={[0, 120]} origin="50% 80%"
        opacity={(t) => 1 - 0.5 * ease(t, 27.4, 28.2)} blur={(t) => 3 * ease(t, 27.5, 28.4)} grade={{ sat: 0.4, bright: 0.66, contrast: 1.18, sepia: 0.1 }}
        scrim="linear-gradient(180deg, rgba(14,15,18,0.75) 0%, rgba(14,15,18,0.2) 30%, rgba(14,15,18,0.35) 100%)" />
      <PlaceTag s={26.85} e={27.9}>U.S. Courthouse · San Francisco</PlaceTag>
      <div style={{ position: 'absolute', inset: 0, opacity: a, transform: `translateY(${(1 - a) * 160}px)` }}>
        <CourtSheet court="U.S. DISTRICT COURT · N.D. CAL." title="Order · June 2025" seed={3} w={600} h={760} x={-340} y={30} rot={-3} />
      </div>
      <div style={{ position: 'absolute', inset: 0, opacity: b, transform: `translateY(${(1 - b) * 160}px)` }}>
        <CourtSheet court="U.S. COURT OF APPEALS · 3RD CIR." title="Opinion · Sept 2026" seed={8} w={600} h={760} x={340} y={40} rot={2.5} />
      </div>
      <At x={360} y={560}><Stamp at={29.55} text="FAIR USE" color={COL.green} rot={-10} size={76} /></At>
      <At x={1010} y={560}><Stamp at={30.15} text="NOT FAIR USE" color={COL.red} rot={7} size={76} /></At>
      <At x={0} y={64} w={1920} style={{ textAlign: 'center' }}><In at={27.55}><Kicker color={COL.white}>When courts looked at how AI gets trained</Kicker></In></At>
      <Src s={27.6} e={30.8}>Bartz v. Anthropic, Jun 2025 · Thomson Reuters v. Ross, 3d Cir., Sept 2026</Src>
    </Shot>
  );
};

// ---------- H · 30.8–36.3 · three questions ----------
const Questions: React.FC = () => {
  const t = useT();
  const q = [
    { at: 31.55, n: '01', text: <>What exactly was taken?</> },
    { at: 32.85, n: '02', text: <>From whom?</> },
    { at: 34.5, n: '03', text: <>What does it mean if you live in <Under p={ease(t, 35.9, 36.2)} color={COL.blue} thick={7}>India</Under>?</> },
  ];
  return (
    <Shot s={30.8} e={36.3} fade={0.1} push={0.05} origin="20% 50%">
      <div style={{ position: 'absolute', right: -60, top: -120, fontFamily: SERIF, fontSize: 1100, color: COL.white, opacity: 0.045, transform: `translateY(${(t - 30.8) * -12}px)` }}>?</div>
      <At x={210} y={250} w={1600}>
        {q.map((x, i) => {
          const next = q[i + 1]?.at ?? 1e9;
          return (
            <In key={i} at={x.at} dx={-30} dy={0}>
              <div style={{ display: 'flex', alignItems: 'baseline', gap: 36, marginBottom: 56, opacity: t > next ? 0.38 : 1 }}>
                <div style={{ fontFamily: MONO, fontSize: 30, color: COL.red, letterSpacing: 2 }}>{x.n}</div>
                <div style={{ fontFamily: SERIF, fontSize: 92, color: COL.white, lineHeight: 1 }}>{x.text}</div>
              </div>
            </In>
          );
        })}
      </At>
    </Shot>
  );
};

// ---------- I · 36.2–38.0 · the court cases ----------
const CASES = ['Bartz v. Anthropic', 'Kadrey v. Meta', 'Thomson Reuters v. Ross', 'GEMA v. OpenAI', 'ANI v. OpenAI'];
const Cases: React.FC = () => {
  const t = useT();
  return (
    <Shot s={36.2} e={38.0} fade={0.08} push={0.06}>
      <At x={0} y={110} w={1920} style={{ textAlign: 'center' }}><In at={36.6}><Kicker color={COL.white}>The court cases</Kicker></In></At>
      {CASES.map((c, i) => {
        const p = ease(t, 36.3 + i * 0.13, 36.75 + i * 0.13, outE);
        const x = (i - 2) * 330, rot = (rnd(i + 4) - 0.5) * 8;
        return (
          <div key={c} style={{ position: 'absolute', inset: 0, opacity: p, transform: `translate(${(1 - p) * 200}px, ${(1 - p) * 60 + (i % 2) * 40}px)` }}>
            <Paper w={340} h={460} x={x} y={40} rot={rot} pad={30}>
              <div style={{ fontFamily: MONO, fontSize: 22, color: COL.inkSoft, letterSpacing: 2 }}>CASE FILE</div>
              <div style={{ fontFamily: SERIF, fontSize: 44, color: COL.ink, lineHeight: 1.05, margin: '16px 0 24px', minHeight: 140 }}>{c}</div>
              {Array.from({ length: 6 }).map((_, k) => <div key={k} style={{ height: 11, width: `${60 + rnd(i * 9 + k) * 40}%`, background: 'rgba(22,22,26,0.15)', marginBottom: 14, borderRadius: 3 }} />)}
            </Paper>
          </div>
        );
      })}
      <Src s={36.4} e={38.0}>Court filings, 2023–2026</Src>
    </Shot>
  );
};

// ---------- teaser cards · 38.0–41.0 ----------
const Teasers: React.FC = () => {
  const t = useT();
  return (
    <>
      <Shot s={37.98} e={38.92} fade={0.05} push={0.06}>
        <Paper w={1300} h={330} rot={-1.2}>
          <Label color={COL.inkSoft} size={24}>OpenAI · written evidence · 2024</Label>
          <div style={{ fontFamily: SERIF, fontSize: 180, color: COL.ink, lineHeight: 1, marginTop: 14 }}>
            <span style={{ backgroundImage: `linear-gradient(${COL.hi},${COL.hi})`, backgroundRepeat: 'no-repeat', backgroundSize: `${ease(t, 38.1, 38.5) * 100}% 70%`, backgroundPosition: '0 75%' }}>Impossible.</span>
          </div>
        </Paper>
        <Src s={38.0} e={38.92}>UK House of Lords committee, written evidence, Jan 2024</Src>
      </Shot>
      <Shot s={38.92} e={39.86} fade={0.05} push={0.07}>
        <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
          <Label color={COL.red}>One settlement</Label>
          <Bold size={230} style={{ letterSpacing: -6, marginTop: 10 }}>${lerp(ease(t, 38.95, 39.45, outE), 0.1, 1.5).toFixed(1)} billion</Bold>
        </AbsoluteFill>
        <Src s={38.95} e={39.86}>Bartz v. Anthropic settlement, Sept 2025</Src>
      </Shot>
      <Shot s={39.86} e={41.0} fade={0.05} push={0.06} origin="25% 50%">
        <At x={250} y={270}><Door open={0.7} h={560} /></At>
        <At x={720} y={330} w={1100}>
          <Bold size={124} style={{ lineHeight: 1 }}>They never put up a sign.</Bold>
        </At>
        <Src s={39.9} e={41.0}>ANI v. OpenAI, Delhi High Court, Jul 2026</Src>
      </Shot>
    </>
  );
};

export const S1Cold: React.FC = () => {
  const t = useT();
  if (t > 41.2) return null;
  return (
    <>
      <Upload />
      <Search />
      <Medical />
      <Dataset />
      <Heist />
      <Courts />
      <Questions />
      <Cases />
      <Teasers />
    </>
  );
};
