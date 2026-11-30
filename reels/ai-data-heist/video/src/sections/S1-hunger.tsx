// S1 part 3: REC 03 Chapter 1 "The Hunger" (92.84 → 180.2 s). Building pace, 3–4 s beats, numbers grow.
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, Shot, Headline, Bold, Kicker, Paper, Stamp, BlurTile, WebCard, Counter, ChapterCard, typed } from '../kit';
import { At, In, Punch, Src, Label, Strike, Under, Bars, SBar, HL, QCard, TileWall, tilePos, Ledger, rnd } from './S1-parts';

// ---------- S · 94.75–103.1 · written evidence to the House of Lords ----------
const Lords: React.FC = () => {
  const t = useT();
  const circ = ease(t, 98.6, 99.2);
  return (
    <Shot s={94.75} e={103.1} fade={0.3} push={0.07} origin="50% 72%">
      <div style={{ position: 'absolute', inset: 0, transform: `translateY(${(1 - ease(t, 94.75, 95.5, outE)) * 80}px)` }}>
        <Paper w={1320} h={800} rot={-0.6} y={0} pad={72}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>
            UK PARLIAMENT · <Under p={ease(t, 96.9, 97.6)} color={COL.red} thick={4}>HOUSE OF LORDS</Under> · COMMITTEE
          </div>
          <div style={{ fontFamily: SERIF, fontSize: 92, color: COL.ink, marginTop: 22, lineHeight: 1 }}>Written evidence</div>
          <div style={{ display: 'flex', gap: 40, alignItems: 'center', marginTop: 20 }}>
            <div style={{ fontFamily: SERIF, fontSize: 50, color: COL.ink }}>Submitted by <span style={{ backgroundImage: `linear-gradient(rgba(47,98,233,0.28),rgba(47,98,233,0.28))`, backgroundRepeat: 'no-repeat', backgroundSize: `${ease(t, 100.2, 100.7) * 100}% 80%`, backgroundPosition: '0 70%', padding: '0 6px' }}>OpenAI</span></div>
            <div style={{ position: 'relative', fontFamily: MONO, fontSize: 28, color: COL.ink, letterSpacing: 2 }}>
              PUBLISHED JANUARY 2024
              <svg width={300} height={90} style={{ position: 'absolute', left: 0, top: -26, overflow: 'visible' }}>
                <ellipse cx={272} cy={42} rx={128} ry={36} fill="none" stroke={COL.red} strokeWidth={4} strokeDasharray={760} strokeDashoffset={760 * (1 - circ)} transform="rotate(-3 272 42)" />
              </svg>
            </div>
          </div>
          <div style={{ height: 2, background: 'rgba(22,22,26,0.3)', margin: '34px 0 40px' }} />
          <Bars n={9} seed={41} h={16} gap={20} hiIndex={6} hiP={ease(t, 101.5, 102.4)} />
        </Paper>
      </div>
      <Src s={95.2} e={103.0}>UK Parliament, written evidence LLM0113, Jan 2024</Src>
    </Shot>
  );
};

// ---------- U · 109.25–113.4 · "Impossible." re-hook ----------
const Impossible: React.FC = () => {
  const t = useT();
  const again = ease(t, 112.2, 112.45, outE);
  return (
    <Shot s={109.25} e={113.42} fade={0.06} push={0.05}>
      <AbsoluteFill style={{ alignItems: 'center' }}>
        <div style={{ position: 'absolute', top: 230, transform: `scale(${1 + 0.08 * again})` }}>
          <Punch at={109.3} from={1.15}><Headline size={250}><Under p={again} color={COL.red} thick={10} off={2}>Impossible.</Under></Headline></Punch>
        </div>
        <div style={{ position: 'absolute', top: 650, display: 'flex', gap: 90 }}>
          <In at={110.3}><Bold size={80} color={COL.grey}><Strike p={ease(t, 110.7, 111.0)}>Not hard.</Strike></Bold></In>
          <In at={111.25}><Bold size={80} color={COL.grey}><Strike p={ease(t, 111.6, 111.95)}>Not expensive.</Strike></Bold></In>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ---------- V · 113.35–122.95 · a model learns by reading ----------
const WALL = (() => {
  const out: { x: number; y: number; d: number; i: number }[] = [];
  for (let r = 0; r < 10; r++) for (let c = 0; c < 14; c++) {
    const dx = (c - 6.5) * 300, dy = (r - 4.5) * 250;
    if (Math.abs(dx) < 450 && Math.abs(dy) < 380) continue;
    out.push({ x: 960 + dx - 135, y: 560 + dy - 90, d: rnd(r * 14 + c + 0.5), i: r * 14 + c });
  }
  return out;
})();
const Reading: React.FC = () => {
  const t = useT();
  const node = { x: 960, y: 560 };
  const pull = ease(t, 118.0, 120.2, outE);
  const z = lerp(pull, 1, 0.42);
  const tau = (t - 113.4) * 0.3 + Math.max(0, t - 116.0) * 0.5;
  const count = Math.floor(lerp(ease(t, 114.2, 118.0), 8, 56));
  const skill = ease(t, 116.2, 118.0);
  const pulse = 1 + 0.03 * Math.sin(t * 6);
  return (
    <Shot s={113.35} e={122.95} fade={0.2} push={0.0}>
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${z})`, transformOrigin: `${node.x}px ${node.y}px` }}>
        {/* the wall of everything public (revealed by the pull-back) */}
        {WALL.map((w) => {
          const at = 118.3 + w.d * 2.6;
          const a = ease(t, at, at + 0.5);
          const lit = ease(t, at + 0.4, at + 0.9);
          return <div key={w.i} style={{ position: 'absolute', left: w.x, top: w.y, opacity: a, borderRadius: 10, boxShadow: `0 0 0 3px rgba(47,98,233,${0.9 * lit}), 0 0 40px rgba(47,98,233,${0.25 * lit})` }}><WebCard w={270} seed={w.i + 3} /></div>;
        })}
        {/* pages streaming in from every direction */}
        {Array.from({ length: count }).map((_, i) => {
          const ph = (tau + rnd(i * 7)) % 1;
          const ang = rnd(i * 3) * Math.PI * 2;
          const R = 1150 + rnd(i * 5) * 300;
          const x = lerp(ph, node.x + Math.cos(ang) * R, node.x);
          const y = lerp(ph, node.y + Math.sin(ang) * R * 0.75, node.y);
          const s = lerp(ph, 1.1, 0.3);
          return <div key={i} style={{ position: 'absolute', left: x - 32 * s, top: y - 42 * s, width: 64 * s, height: 84 * s, background: COL.paper, opacity: Math.min(1, (1 - ph) * 5, ph * 6) * 0.9, borderRadius: 3, transform: `rotate(${(rnd(i) - 0.5) * 40 + ph * 90}deg)`, boxShadow: '0 6px 16px rgba(0,0,0,0.4)' }} />;
        })}
        {/* the model */}
        <div style={{ position: 'absolute', left: node.x - 150, top: node.y - 150, width: 300, height: 300, borderRadius: 150, border: `4px solid ${COL.blue}`, background: `radial-gradient(circle, rgba(47,98,233,${0.25 + 0.35 * skill}), rgba(14,15,18,0.9) 70%)`, transform: `scale(${pulse * (1 + 0.12 * skill)})`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 0 ${60 + 120 * skill}px rgba(47,98,233,${0.25 + 0.3 * skill})`, opacity: ease(t, 113.9, 114.4) }}>
          <Label color={COL.white} size={30} style={{ opacity: 1 - ease(t, 118.0, 118.5) }}>AI model</Label>
        </div>
        <At x={node.x - 220} y={node.y + 200} w={440} style={{ textAlign: 'center', opacity: 1 - ease(t, 117.9, 118.4) }}>
          <In at={114.9}><Label size={26}>Learns by reading</Label></In>
          <In at={116.0}>
            <div style={{ marginTop: 22, height: 14, background: COL.bg2, borderRadius: 7, border: `1px solid ${COL.line}` }}><div style={{ width: `${skill * 100}%`, height: '100%', background: COL.blue, borderRadius: 7 }} /></div>
            <Label size={24} color={COL.blueSoft} style={{ marginTop: 12 }}>More reading → better model</Label>
          </In>
        </At>
      </div>
      <At x={0} y={node.y + 150 * z * 1.15 + 40} w={1920} style={{ textAlign: 'center' }}>
        <In at={118.4}><span style={{ background: 'rgba(14,15,18,0.9)', padding: '8px 18px', borderRadius: 6 }}><Label color={COL.white} size={26} style={{ display: 'inline' }}>AI model</Label></span></In>
      </At>
      <At x={120} y={110}><In at={113.4} until={117.8}><Kicker color={COL.white}>Here’s why</Kicker></In></At>
      <At x={0} y={90} w={1920} style={{ textAlign: 'center' }}>
        <In at={118.3}><span style={{ background: 'rgba(14,15,18,0.9)', padding: '8px 18px' }}><Kicker color={COL.white} style={{ display: 'inline' }}>So the companies read…</Kicker></span></In>
        <In at={121.0} dy={24}><span style={{ display: 'inline-block', background: 'rgba(14,15,18,0.92)', padding: '6px 34px 16px', marginTop: 14, borderRadius: 8 }}><Headline size={120}>basically everything public.</Headline></span></In>
      </At>
    </Shot>
  );
};

// ---------- W · 122.9–131.0 · Common Crawl tower ----------
const Crawl: React.FC = () => {
  const t = useT();
  const total = 70;
  const nf = lerp(ease(t, 123.1, 130.9, (x) => x), 0, total);
  const n = Math.floor(nf);
  const sh = 26;
  const cam = Math.max(0, n * sh - 520);
  return (
    <Shot s={122.9} e={131.02} fade={0.2} push={0.04} origin="60% 60%">
      <div style={{ position: 'absolute', left: 900, top: 0, width: 480, height: 1080, transform: `translateY(${cam}px)` }}>
        {Array.from({ length: Math.min(n + 1, total) }).map((_, i) => {
          const drop = i === n ? (1 - (nf - n)) * 120 : 0;
          return (
            <div key={i} style={{ position: 'absolute', left: (rnd(i) - 0.5) * 30, top: 900 - (i + 1) * sh - drop, width: 480, height: sh - 5, background: i % 9 === 0 ? '#20232B' : COL.bg2, border: `1.5px solid ${i >= n - 2 ? COL.blueSoft : COL.line}`, borderRadius: 4, display: 'flex', alignItems: 'center', gap: 6, padding: '0 10px', boxSizing: 'border-box', opacity: i === n ? nf - n : 1 }}>
              {[0, 1, 2].map((k) => <div key={k} style={{ width: 7, height: 7, borderRadius: 4, background: '#3A3D45' }} />)}
              <div style={{ marginLeft: 10, height: 6, width: `${40 + rnd(i * 5) * 50}%`, background: '#2C2F37', borderRadius: 3 }} />
            </div>
          );
        })}
      </div>
      <At x={130} y={170} w={720}>
        <In at={123.15}><Kicker>A nonprofit</Kicker></In>
        <In at={123.9}><Headline size={130} style={{ marginTop: 6 }}>Common Crawl</Headline></In>
        <In at={125.2}><div style={{ display: 'flex', alignItems: 'baseline', gap: 20, marginTop: 30 }}><Label size={26}>Copying the open web since</Label><Bold size={72}>2008</Bold></div></In>
        <In at={128.7}>
          <div style={{ marginTop: 50 }}><Counter s={128.8} dur={1.1} to={300000000000} suffix="+" size={92} /></div>
          <Label size={28} color={COL.blueSoft}>Web pages</Label>
        </In>
        <div style={{ marginTop: 34 }}><Stamp at={129.9} text="FREE TO DOWNLOAD" color={COL.blueSoft} rot={-4} size={46} /></div>
      </At>
      <Src s={123.6} e={130.95}>Common Crawl, commoncrawl.org</Src>
    </Shot>
  );
};

// ---------- X · 130.95–141.25 · LAION: 185 years ----------
const Laion: React.FC = () => {
  const t = useT();
  const cell = 90;
  const L = [10, 5] as [number, number];
  const zIn = lerp(ease(t, 130.95, 138.2, (x) => x), 1.55, 1.25);
  const zo = ease(t, 138.2, 140.2, (x) => x * x * (3 - 2 * x));
  const zoom = zIn * Math.pow(0.07 / 1.25, zo);
  const fx = 940, fy = 490;
  const lp = tilePos(L[0], L[1], cell, zoom, fx, fy);
  const hopN = t < 135.85 ? -1 : Math.min(2, Math.floor(t - 135.85));
  const hops = [[12, 4], [13, 6], [11, 7]];
  const hp = hopN >= 0 ? tilePos(hops[hopN][0], hops[hopN][1], cell, zoom, fx, fy) : null;
  const yrs = ease(t, 139.8, 140.2);
  return (
    <Shot s={130.95} e={141.28} fade={0.15} push={0}>
      <TileWall id="laion" cell={cell} zoom={zoom} fx={fx} fy={fy} red={[L]} redP={ease(t, 134.2, 134.5)} dim={0.15 + 0.55 * yrs} />
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0) 35%, rgba(14,15,18,0.8) 100%)' }} />
      {hp && t < 138.3 && <div style={{ position: 'absolute', left: hp.x - cell * zoom * 0.5, top: hp.y - cell * zoom * 0.5, width: cell * zoom * 0.95, height: cell * zoom * 0.95, border: `4px solid ${COL.white}`, borderRadius: 6, boxShadow: '0 0 30px rgba(255,255,255,0.4)' }} />}
      {t > 134.2 && t < 138.4 && (
        <At x={lp.x + 75} y={lp.y - 50} style={{ opacity: 1 - ease(t, 138.0, 138.4) }}>
          <div style={{ background: 'rgba(14,15,18,0.88)', padding: '12px 20px', borderRadius: 8 }}>
            <Headline size={64}>Lapine</Headline>
            <Label size={22} color={COL.red}>Found herself here</Label>
          </div>
        </At>
      )}
      <At x={110} y={110} style={{ opacity: 1 - ease(t, 138.2, 138.6) }}>
        <div style={{ background: 'rgba(14,15,18,0.88)', padding: '18px 26px', borderRadius: 10 }}>
          <In at={131.6}><Kicker>For images</Kicker></In>
          <In at={132.75}><Bold size={96} style={{ marginTop: 8 }}>LAION-5B</Bold></In>
        </div>
      </At>
      <At x={0} y={900} w={1920} style={{ textAlign: 'center', opacity: ease(t, 135.7, 136.0) * (1 - ease(t, 139.6, 139.9)) }}>
        <span style={{ background: 'rgba(14,15,18,0.9)', padding: '14px 28px', borderRadius: 10, fontFamily: MONO, fontSize: 30, letterSpacing: 4, color: COL.white }}>
          1 PICTURE · 1 SECOND{t > 138.25 ? ' · NO SLEEP' : ''}
        </span>
      </At>
      {t > 139.75 && (
        <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
          <Punch at={139.8} from={1.3}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 50 }}>
              <svg width={170} height={170} viewBox="-50 -50 100 100">
                <circle r={44} fill="none" stroke={COL.white} strokeWidth={5} />
                <line x1={0} y1={0} x2={0} y2={-30} stroke={COL.white} strokeWidth={5} strokeLinecap="round" transform={`rotate(${(t - 139.8) * 720})`} />
                <line x1={0} y1={0} x2={0} y2={-20} stroke={COL.red} strokeWidth={5} strokeLinecap="round" transform={`rotate(${(t - 139.8) * 60})`} />
              </svg>
              <div>
                <Bold size={210} style={{ letterSpacing: -6 }}>185 years</Bold>
                <Label size={28}>To see every picture once</Label>
              </div>
            </div>
          </Punch>
        </AbsoluteFill>
      )}
      <Src s={131.6} e={141.2}>LAION-5B, 5.85 B images × 1 s ≈ 185 years</Src>
    </Shot>
  );
};

// ---------- Y · 141.2–149.95 · Epoch: text running out ----------
const Epoch: React.FC = () => {
  const t = useT();
  const drain = ease(t, 141.3, 149.9, (x) => x);
  const top = lerp(drain, 0.92, 0.22), bot = lerp(drain, 0.08, 0.78);
  const band = ease(t, 147.9, 149.0);
  const x0 = 880, x1 = 1780, y0 = 2024, y1 = 2034;
  const X = (y: number) => x0 + ((y - y0) / (y1 - y0)) * (x1 - x0);
  return (
    <Shot s={141.2} e={149.98} fade={0.2} push={0.04}>
      {/* hourglass of text */}
      <svg width={700} height={1080} style={{ position: 'absolute', left: 140, top: 0 }}>
        <defs>
          <clipPath id="hgTop"><polygon points="70,170 530,170 300,520" /></clipPath>
          <clipPath id="hgBot"><polygon points="300,560 530,910 70,910" /></clipPath>
        </defs>
        <g clipPath="url(#hgTop)">
          {Array.from({ length: 22 }).map((_, i) => {
            const y = 520 - (i + 1) * 16;
            return y > 520 - 350 * top ? <rect key={i} x={60 + rnd(i) * 30} y={y} width={440 - rnd(i * 3) * 60} height={8} rx={3} fill={COL.paper} opacity={0.75} /> : null;
          })}
        </g>
        <g clipPath="url(#hgBot)">
          {Array.from({ length: 22 }).map((_, i) => {
            const y = 910 - (i + 1) * 16;
            return y > 910 - 350 * bot ? <rect key={i} x={60 + rnd(i + 40) * 30} y={y} width={440} height={8} rx={3} fill={COL.grey} opacity={0.5} /> : null;
          })}
        </g>
        {Array.from({ length: 10 }).map((_, i) => {
          const ph = (t * 1.3 + i / 10) % 1;
          return <rect key={i} x={296} y={520 + ph * (910 - 350 * bot - 520)} width={8} height={5} fill={COL.paper} opacity={0.8} />;
        })}
        <polygon points="70,170 530,170 300,540 530,910 70,910 300,540" fill="none" stroke={COL.white} strokeWidth={4} strokeLinejoin="round" opacity={0.8} />
        <line x1={40} y1={168} x2={560} y2={168} stroke={COL.white} strokeWidth={8} /><line x1={40} y1={912} x2={560} y2={912} stroke={COL.white} strokeWidth={8} />
        <text x={300} y={980} textAnchor="middle" fontFamily={MONO} fontSize={24} letterSpacing={3} fill={COL.grey}>PUBLIC HUMAN TEXT</text>
      </svg>
      <At x={x0} y={290} w={940}>
        <In at={141.35}><Headline size={92}>Still not enough.</Headline></In>
        <In at={143.2}><Label color={COL.red} style={{ marginTop: 40 }}>Epoch AI estimate</Label></In>
        <In at={145.3}><div style={{ fontFamily: SERIF, fontSize: 60, color: COL.white, lineHeight: 1.1, marginTop: 12 }}>The stock of public human text could run out</div></In>
      </At>
      {/* timeline */}
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, opacity: ease(t, 146.6, 147.1) }}>
        <rect x={X(2026)} y={790} width={(X(2032) - X(2026)) * band} height={44} fill={COL.red} opacity={0.75} rx={4} />
        <line x1={x0} y1={850} x2={x1} y2={850} stroke={COL.grey} strokeWidth={3} />
        {Array.from({ length: 11 }).map((_, i) => (
          <g key={i}>
            <line x1={X(y0 + i)} y1={842} x2={X(y0 + i)} y2={858} stroke={COL.grey} strokeWidth={3} />
            {i % 2 === 0 && <text x={X(y0 + i)} y={895} textAnchor="middle" fontFamily={MONO} fontSize={24} fill={COL.grey}>{y0 + i}</text>}
          </g>
        ))}
      </svg>
      <At x={X(2026) - 70} y={700}><Punch at={148.05}><Bold size={60}>2026</Bold></Punch></At>
      <At x={X(2032) - 70} y={700}><Punch at={148.95}><Bold size={60}>2032</Bold></Punch></At>
      <Src s={143.3} e={149.9}>Epoch AI, “Will we run out of data?” (2024)</Src>
    </Shot>
  );
};

// ---------- Z · 149.9–152.45 · the search moves (search-bar motif returns) ----------
const Moves: React.FC = () => {
  const t = useT();
  return (
    <Shot s={149.92} e={152.45} fade={0.12} push={0.06}>
      <At x={0} y={330} w={1920} style={{ textAlign: 'center' }}><In at={150.1}><Kicker>So the search moved</Kicker></In></At>
      <At x={410} y={420}><SBar text={typed('new places', t, 150.9, 14)} /></At>
      <div style={{ position: 'absolute', left: 410, top: 580, display: 'flex', gap: 24 }}>
        {[0, 1, 2, 3].map((i) => <In key={i} at={151.3 + i * 0.12}><BlurTile w={260} h={146} seed={i + 20} hue={0} /></In>)}
      </div>
    </Shot>
  );
};

// ---------- AA · 152.4–159.9 · NYT: a million hours of YouTube ----------
const Nyt: React.FC = () => {
  const t = useT();
  return (
    <Shot s={152.4} e={157.3} fade={0.15} push={0.06} origin="50% 55%">
      <Paper w={1420} rot={0.8} pad={80}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>THE NEW YORK TIMES · REPORTED APRIL 2024</div>
        <div style={{ height: 3, background: COL.ink, margin: '20px 0 30px' }} />
        <div style={{ fontFamily: SERIF, fontSize: 84, color: COL.ink, lineHeight: 1.08 }}>
          OpenAI transcribed <HL p={ease(t, 156.4, 157.2)}>more than a million hours</HL> of YouTube videos to help train <span style={{ whiteSpace: 'nowrap' }}>GPT-4</span>
        </div>
        <div style={{ fontFamily: MONO, fontSize: 22, color: COL.inkSoft, marginTop: 30 }}>Summary re-typeset by us, not the original page</div>
      </Paper>
      <Src s={152.6} e={157.25}>The New York Times, 6 Apr 2024</Src>
    </Shot>
  );
};
const Funnel: React.FC = () => {
  const t = useT();
  const rows = [0, 1, 2, 3];
  return (
    <Shot s={157.25} e={159.92} fade={0.1} push={0.05}>
      {/* continuous conveyor: each thumbnail slides right and fades into the funnel mouth (no loop pops) */}
      {rows.flatMap((r) => [0, 1, 2].map((k) => {
        const span = 900; // travel from x=-260 to x=640, three thumbnails per row, 300 px apart
        const x = -260 + (((t - 157.0) * 300 + k * (span / 3) + r * 110) % span);
        const o = Math.min(1, (x + 260) / 140, (700 - x) / 90);
        if (o <= 0) return null;
        return (
          <div key={`${r}-${k}`} style={{ position: 'absolute', left: x, top: 160 + r * 165, opacity: o }}>
            <BlurTile w={230} h={130} seed={r * 4 + k + 7} hue={0} />
            <div style={{ marginTop: 6, height: 7, width: 230, background: '#3A3D45', borderRadius: 3 }}><div style={{ height: 7, width: `${((t * 0.4 + rnd(r * 5 + k)) % 1) * 100}%`, background: COL.red, borderRadius: 3 }} /></div>
          </div>
        );
      }))}
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        <polygon points="700,150 900,420 900,560 700,830" fill="rgba(47,98,233,0.12)" stroke={COL.blue} strokeWidth={3} />
        {Array.from({ length: 9 }).map((_, i) => {
          const ph = (t * 0.9 + i / 9) % 1;
          return <rect key={i} x={lerp(ph, 920, 1290)} y={470 + (rnd(i) - 0.5) * 60} width={60 + rnd(i * 3) * 50} height={8} rx={3} fill={COL.paper} opacity={Math.min(1, (1 - ph) * 4) * 0.8} />;
        })}
      </svg>
      <div style={{ position: 'absolute', left: 1310, top: 390, width: 500, height: 200, border: `3px solid ${COL.blue}`, borderRadius: 16, background: 'rgba(47,98,233,0.1)', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', boxShadow: `0 0 ${60 * ease(t, 158.9, 159.4)}px rgba(47,98,233,0.5)` }}>
        <Label size={22} color={COL.blueSoft}>Transcripts → training</Label>
        <Bold size={72} style={{ marginTop: 8 }}>GPT-4</Bold>
      </div>
      <At x={0} y={860} w={1920} style={{ textAlign: 'center' }}>
        <span style={{ background: 'rgba(14,15,18,0.9)', padding: '14px 34px 18px', borderRadius: 10, display: 'inline-block' }}>
          <Bold size={84} style={{ marginBottom: 8 }}>1,000,000+ hours</Bold>
          <Label size={24}>of YouTube video, transcribed</Label>
        </span>
      </At>
      <Src s={157.3} e={159.9}>The New York Times, 6 Apr 2024</Src>
    </Shot>
  );
};

// ---------- AB · 159.85–167.95 · Murati on camera ----------
const Weeks: React.FC = () => {
  const t = useT();
  const roll = ease(t, 160.6, 161.1, outE);
  return (
    <Shot s={159.85} e={161.62} fade={0.1} push={0.06}>
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <Kicker>A few weeks earlier</Kicker>
        <div style={{ height: 200, overflow: 'hidden', marginTop: 20 }}>
          <div style={{ transform: `translateY(${-roll * 200}px)` }}>
            <div style={{ height: 200, fontFamily: SANS, fontWeight: 800, fontSize: 180, color: COL.grey, letterSpacing: -4, textAlign: 'center' }}>APR 2024</div>
            <div style={{ height: 200, fontFamily: SANS, fontWeight: 800, fontSize: 180, color: COL.white, letterSpacing: -4, textAlign: 'center' }}>MAR 2024</div>
          </div>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};
const Camera: React.FC = () => {
  const t = useT();
  const rec = t > 164.0;
  const tc = Math.max(0, t - 164.0);
  const corner = (k: number) => ({ position: 'absolute' as const, width: 70, height: 70, left: k % 2 ? undefined : 0, right: k % 2 ? 0 : undefined, top: k < 2 ? 0 : undefined, bottom: k < 2 ? undefined : 0,
    borderColor: COL.white, borderStyle: 'solid', borderWidth: `${k < 2 ? 5 : 0}px ${k % 2 ? 5 : 0}px ${k < 2 ? 0 : 5}px ${k % 2 ? 0 : 5}px` });
  return (
    <Shot s={161.55} e={167.98} fade={0.12} push={0.05}>
      <div style={{ position: 'absolute', left: 300, top: 170, width: 1320, height: 720 }}>
        {[0, 1, 2, 3].map((k) => <div key={k} style={corner(k)} />)}
        <div style={{ position: 'absolute', left: 40, top: 34, display: 'flex', alignItems: 'center', gap: 14, fontFamily: MONO, fontSize: 26, color: COL.white, opacity: rec ? 1 : 0.3 }}>
          <span style={{ width: 18, height: 18, borderRadius: 9, background: COL.red, opacity: rec && Math.floor(t * 2) % 2 === 0 ? 1 : 0.3 }} />REC
          <span style={{ marginLeft: 20, color: COL.grey }}>00:00:{String(Math.floor(tc)).padStart(2, '0')}:{String(Math.floor((tc % 1) * 30)).padStart(2, '0')}</span>
        </div>
        <div style={{ position: 'absolute', right: 40, top: 34 }}><Label size={22}>On camera · interview</Label></div>
        <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', paddingBottom: 90 }}>
          <In at={161.6}><Label color={COL.white} size={28}>OpenAI · then-CTO</Label></In>
          <In at={163.0} dy={24}><Headline size={160} style={{ marginTop: 10 }}>Mira Murati</Headline></In>
        </div>
        <div style={{ position: 'absolute', left: 60, right: 60, bottom: 60 }}>
          <In at={164.8} dy={30}>
            <div style={{ background: 'rgba(14,15,18,0.9)', borderLeft: `6px solid ${COL.red}`, padding: '18px 28px' }}>
              <Label size={22}>The question</Label>
              <div style={{ fontFamily: SERIF, fontSize: 60, color: COL.white, marginTop: 6 }}>Did its video model, <Under p={ease(t, 165.95, 166.3)} color={COL.blue}>Sora</Under>, learn from YouTube?</div>
            </div>
          </In>
        </div>
      </div>
      <Src s={161.7} e={167.9}>Wall Street Journal interview, 13 Mar 2024</Src>
    </Shot>
  );
};

// ---------- AD · 169.85–175.25 · OpenAI's position ----------
const Position: React.FC = () => {
  const t = useT();
  return (
    <Shot s={169.88} e={175.28} fade={0.12} push={0.05}>
      {[2, 1].map((k) => (
        <div key={k} style={{ position: 'absolute', inset: 0, opacity: 0.35 * ease(t, 170.4 + k * 0.3, 171 + k * 0.3), transform: `translate(${k * 26 + (t - 170) * k * 3}px, ${-k * 30}px)` }}>
          <Paper w={1440} h={430} rot={k * 1.4} y={70} />
        </div>
      ))}
      <Paper w={1440} h={430} rot={-0.6} y={70} pad={80}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>OPENAI’S POSITION · ALWAYS THE SAME</div>
        <div style={{ fontFamily: SERIF, fontSize: 96, color: COL.ink, lineHeight: 1.06, marginTop: 26 }}>
          Training on publicly available data is <Under p={ease(t, 174.25, 174.75)} color={COL.blue} thick={8}>fair use.</Under>
        </div>
      </Paper>
      <Src s={170.0} e={175.2}>OpenAI, “OpenAI and journalism”, Jan 2024</Src>
    </Shot>
  );
};

// ---------- AE · 175.2–179.75 · two words: fair use ----------
const TwoWords: React.FC = () => {
  const t = useT();
  const m = ease(t, 175.25, 176.3, outE);
  return (
    <Shot s={175.22} e={179.75} fade={0.08} push={0.08}>
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <In at={175.4}><Kicker color={COL.grey}>Two words</Kicker></In>
        <div style={{ display: 'flex', gap: 60, marginTop: 10 }}>
          <div style={{ transform: `translateX(${(1 - m) * -300}px)`, opacity: m }}><Headline size={300}>Fair</Headline></div>
          <div style={{ transform: `translateX(${(1 - m) * 300}px)`, opacity: m }}><Headline size={300} italic>use</Headline></div>
        </div>
        <div style={{ height: 8, width: 860 * ease(t, 177.8, 178.7, outE), background: COL.red, marginTop: 10 }} />
        <In at={176.9}><Label size={26} style={{ marginTop: 34 }}>17 U.S.C. § 107 · U.S. copyright law</Label></In>
      </AbsoluteFill>
      <Src s={177.0} e={179.7}>U.S. Copyright Act, 17 U.S.C. § 107</Src>
    </Shot>
  );
};

const LEDGER = [
  { at: 129.8, label: 'WEB PAGES', to: 300000000000, suffix: '+' },
  { at: 132.9, label: 'IMAGE LINKS', to: 5850000000 },
  { at: 157.3, label: 'YOUTUBE HOURS', to: 1000000, suffix: '+' },
];

export const S1Hunger: React.FC = () => {
  const t = useT();
  if (t < 92.3 || t >= 180.2) return null;
  return (
    <>
      {t >= 92.33 && t < 92.9 && <AbsoluteFill style={{ background: '#050506' }} />}
      <ChapterCard s={92.84} e={94.8} num="01" title="The Hunger" />
      <Lords />
      <QCard s={103.0} e={109.28} quote="It would be impossible to train today's leading AI models without using copyrighted materials." mark="impossible" markAt={104.3} cps={22}
        who="OpenAI · written evidence" source="UK House of Lords committee, published Jan 2024" />
      <Impossible />
      <Reading />
      <Crawl />
      <Laion />
      <Epoch />
      <Moves />
      <Nyt />
      <Funnel />
      <Weeks />
      <Camera />
      <QCard s={167.92} e={169.92} quote="I'm actually not sure about that." mark="not sure" markAt={168.9} cps={30} size={84}
        who="Mira Murati · then-CTO, OpenAI" source="Wall Street Journal interview, 13 Mar 2024" />
      <Position />
      <TwoWords />
      <Ledger s={129.7} e={159.85} rows={LEDGER} />
      <Ledger s={169.9} e={179.75} rows={LEDGER} />
      {/* hard cut to black at the end of the chapter (S2 opens on its own chapter card) */}
      {t >= 179.75 && <AbsoluteFill style={{ background: '#050506' }} />}
    </>
  );
};
