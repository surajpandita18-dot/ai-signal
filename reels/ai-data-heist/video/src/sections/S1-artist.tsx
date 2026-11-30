// S1 part 2: REC 02 the artist (≈41 → 92.4 s). Slower, held frames, 4–7 s per beat.
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, Shot, Headline, Bold, Kicker, Paper, Stamp, BlurTile, WebCard, Counter, typed } from '../kit';
import { At, In, Punch, Src, Label, Under, Bars, DrawPath, SBar, HL, TileWall, rnd } from './S1-parts';

const SRC_LAPINE = 'Biometric Update, Sept 2022';

// ---------- J · 41–45.4 · her name ----------
const Name: React.FC = () => {
  const t = useT();
  const rev = ease(t, 42.85, 43.7, outE);
  return (
    <Shot s={40.98} e={45.4} fade={0.08} push={0.05} origin="60% 50%">
      <div style={{ position: 'absolute', left: 300, top: 290, width: 380, height: 480, border: `3px dashed ${COL.line}`, borderRadius: 8, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: ease(t, 40.98, 41.2) }}>
        <Label size={22} style={{ textAlign: 'center', lineHeight: 1.6 }}>Not pictured</Label>
      </div>
      <At x={800} y={330}>
        <In at={41.1}><Kicker>Her name online</Kicker></In>
        <div style={{ clipPath: `inset(-20% ${100 - rev * 100}% -20% 0)` }}>
          <Headline size={240} style={{ marginTop: 4 }}>Lapine</Headline>
        </div>
        <In at={44.2}><div style={{ fontFamily: MONO, fontSize: 32, letterSpacing: 6, color: COL.white, marginTop: 18 }}>ARTIST · CALIFORNIA</div></In>
      </At>
      <Src s={42.9} e={45.4}>{SRC_LAPINE}</Src>
    </Shot>
  );
};

// ---------- K · 45.3–56.6 · Have I Been Trained → LAION-5B → 5.85 B links ----------
const Hibt: React.FC = () => {
  const t = useT();
  const up = ease(t, 48.5, 49.3, outE);
  const web = ease(t, 54.5, 55.2, outE);
  return (
    <Shot s={45.3} e={56.65} fade={0.12} push={0.03}>
      {/* the dataset behind the search box */}
      <div style={{ position: 'absolute', inset: 0, opacity: 0.9 * ease(t, 49.2, 50.2) * (1 - ease(t, 54.3, 54.9)) }}>
        <TileWall id="hibt" cell={70} zoom={lerp(ease(t, 49.2, 54.9, (x) => x), 1.18, 1.0)} dim={0.2} />
        <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 48%, rgba(14,15,18,0.86) 22%, rgba(14,15,18,0.2) 100%)' }} />
      </div>
      {/* match cut: same search bar, same place as the cold open */}
      <At x={410} y={lerp(up, 330, 110)} style={{ transform: `scale(${lerp(up, 1, 0.8)})`, transformOrigin: '50% 0' }}>
        <SBar text={typed('haveibeentrained.com', t, 45.45, 22)} caret={t < 48.5} />
      </At>
      <At x={0} y={500} w={1920} style={{ textAlign: 'center', opacity: 1 - up }}>
        <In at={46.9}><Headline size={130}>Have I Been Trained?</Headline></In>
        <In at={47.7}><Label style={{ marginTop: 22 }}>A website · 2022</Label></In>
      </At>
      <At x={0} y={250} w={1920} style={{ textAlign: 'center' }}>
        <In at={49.2}><Label>It let anyone search a dataset called</Label></In>
        <Punch at={50.95}><Bold size={170} style={{ marginTop: 8 }}>LAION-5B</Bold></Punch>
      </At>
      <At x={0} y={455} w={1920} style={{ textAlign: 'center', opacity: ease(t, 52.5, 52.75) }}>
        {t >= 52.1 && <Counter s={52.6} dur={1.4} to={5850000000} size={150} color={COL.white} />}
        <In at={52.2}><Label color={COL.blueSoft} size={28}>Links to images</Label></In>
      </At>
      {/* scraped from the open web */}
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0, opacity: web }}>
        {[0, 1, 2, 3, 4].map((i) => {
          const x = 960 + (i - 2) * 300; const p = ease(t, 54.9 + i * 0.1, 55.6 + i * 0.1);
          return <line key={i} x1={x} y1={800} x2={lerp(p, x, 960)} y2={lerp(p, 800, 700)} stroke={COL.blue} strokeWidth={2} opacity={0.7} />;
        })}
      </svg>
      <div style={{ position: 'absolute', left: 0, top: 800, width: 1920, display: 'flex', justifyContent: 'center', gap: 40, opacity: web, transform: `translateY(${(1 - web) * 40}px)` }}>
        {[1, 2, 3, 4, 5].map((i) => <WebCard key={i} w={260} seed={i} />)}
      </div>
      <At x={0} y={720} w={1920} style={{ textAlign: 'center' }}><In at={54.6}><span style={{ background: COL.bg, padding: '6px 16px' }}><Label color={COL.white} style={{ display: 'inline' }}>Scraped from the open web</Label></span></In></At>
      <Src s={49.4} e={56.6}>LAION, laion.ai/blog/laion-5b · {SRC_LAPINE}</Src>
    </Shot>
  );
};

// ---------- L · 56.6–64.5 · the 2013 photos, a medical record ----------
const Record: React.FC = () => {
  const t = useT();
  const flash = Math.max(0, 1 - Math.abs(t - 61.6) / 0.18) * 0.7;
  const row = (label: string, at: number, val: React.ReactNode) => (
    <In at={at}>
      <div style={{ borderTop: '2px solid rgba(22,22,26,0.18)', padding: '16px 0 20px' }}>
        <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 3, color: COL.inkSoft }}>{label}</div>
        <div style={{ fontFamily: SERIF, fontSize: 56, color: COL.ink, marginTop: 4 }}>{val}</div>
      </div>
    </In>
  );
  return (
    <Shot s={56.6} e={64.5} fade={0.3} push={0.045} origin="30% 50%">
      <Paper w={1560} h={840} rot={-0.8} pad={64}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>CLINICAL PHOTOGRAPHY · PATIENT RECORD</div>
        <div style={{ height: 2, background: 'rgba(22,22,26,0.3)', margin: '18px 0 36px' }} />
        <div style={{ display: 'flex', gap: 60 }}>
          <div style={{ display: 'flex', gap: 28, position: 'relative' }}>
            {[3, 11].map((sd, i) => (
              <div key={sd} style={{ position: 'relative', transform: `translateY(${(1 - ease(t, 56.8 + i * 0.25, 57.4 + i * 0.25, outE)) * 30}px)`, opacity: ease(t, 56.8 + i * 0.25, 57.3 + i * 0.25) }}>
                <BlurTile w={320} h={420} hue={350} seed={sd} />
                <div style={{ position: 'absolute', inset: 0, background: '#fff', opacity: flash, borderRadius: 10 }} />
                {/* camera brackets */}
                {t > 61.4 && [0, 1, 2, 3].map((k) => (
                  <div key={k} style={{ position: 'absolute', width: 40, height: 40, left: k % 2 ? undefined : -12, right: k % 2 ? -12 : undefined, top: k < 2 ? -12 : undefined, bottom: k < 2 ? undefined : -12,
                    borderColor: COL.red, borderStyle: 'solid', borderWidth: `${k < 2 ? 5 : 0}px ${k % 2 ? 5 : 0}px ${k < 2 ? 0 : 5}px ${k % 2 ? 0 : 5}px` }} />
                ))}
              </div>
            ))}
            <div style={{ position: 'absolute', left: 0, right: 0, bottom: -52, textAlign: 'center', fontFamily: MONO, fontSize: 22, color: COL.inkSoft, letterSpacing: 3 }}>BLURRED · PRIVATE MEDICAL PHOTOS</div>
          </div>
          <div style={{ flex: 1, position: 'relative' }}>
            {row('Date', 57.2, <span style={{ opacity: 0.25 }}>__ / __ /</span>)}
            {row('Condition', 59.8, typed('Rare genetic condition', t, 59.85, 26))}
            {row('Photographed by', 61.2, 'Her doctor')}
            {row('Purpose', 63.1, 'Part of her treatment')}
            <div style={{ position: 'absolute', left: 230, top: -14 }}><Stamp at={57.95} text="2013" rot={-6} size={70} /></div>
          </div>
        </div>
      </Paper>
      <Src s={57.0} e={64.4}>{SRC_LAPINE}</Src>
    </Shot>
  );
};

// ---------- M · 64.5–68.6 · the consent form ----------
const SIG = 'M10 60 C 30 10, 50 10, 45 50 S 70 80, 90 30 S 120 20, 125 55 C 130 75, 150 40, 170 35 S 200 60, 230 40 L 260 45';
const Consent: React.FC = () => {
  const t = useT();
  return (
    <Shot s={64.45} e={68.6} fade={0.25} push={0.06} origin="50% 62%">
      <Paper w={1180} h={900} rot={1.2} pad={70}>
        <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 4, color: COL.inkSoft }}>PATIENT CONSENT FORM</div>
        <div style={{ fontFamily: SERIF, fontSize: 70, color: COL.ink, margin: '14px 0 34px' }}>Consent to clinical photography</div>
        <Bars n={4} seed={21} />
        <div style={{ fontFamily: SERIF, fontSize: 56, color: COL.ink, margin: '30px 0 34px' }}>
          Purpose: <HL p={ease(t, 67.4, 68.0)}>for my medical file.</HL>
        </div>
        <Bars n={2} seed={33} />
        <div style={{ display: 'flex', alignItems: 'flex-end', gap: 40, marginTop: 40 }}>
          <div>
            <svg width={300} height={90} viewBox="0 0 280 90"><DrawPath d={SIG} p={ease(t, 64.8, 65.7)} stroke="#1d2a6b" width={4} len={900} /></svg>
            <div style={{ width: 360, height: 2, background: COL.ink }} />
            <div style={{ fontFamily: MONO, fontSize: 22, color: COL.inkSoft, marginTop: 8, letterSpacing: 2 }}>PATIENT SIGNATURE</div>
          </div>
          <div style={{ marginBottom: 30 }}><In at={65.25}><Label color={COL.red} size={26}>Signed</Label></In></div>
        </div>
      </Paper>
      <Src s={64.6} e={68.5}>{SRC_LAPINE} · form re-typeset, not the original</Src>
    </Shot>
  );
};

// ---------- N · 68.6–73.5 · the empty office ----------
const Office: React.FC = () => {
  const t = useT();
  const drawer = ease(t, 71.3, 71.8, outE);
  const out = ease(t, 71.7, 73.0, (x) => x * x);
  const st = { stroke: COL.grey, strokeWidth: 3, fill: 'none', opacity: 0.6 } as const;
  return (
    <Shot s={68.55} e={73.5} fade={0.25} push={0.05} origin="70% 55%">
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        <polygon points="880,200 1160,200 1300,880 760,880" fill="rgba(244,241,234,0.035)" />
        <rect x={880} y={200} width={280} height={240} {...st} />
        <line x1={1020} y1={200} x2={1020} y2={440} {...st} /><line x1={880} y1={320} x2={1160} y2={320} {...st} />
        <line x1={0} y1={880} x2={1920} y2={880} {...st} opacity={0.35} />
        {/* desk */}
        <rect x={700} y={620} width={480} height={20} {...st} />
        <line x1={720} y1={640} x2={720} y2={880} {...st} /><line x1={1160} y1={640} x2={1160} y2={880} {...st} />
        <rect x={1010} y={640} width={150} height={160} {...st} />
        {/* lamp, off */}
        <line x1={760} y1={620} x2={790} y2={520} {...st} /><line x1={790} y1={520} x2={850} y2={540} {...st} /><path d="M830 525 L 880 545 L 862 572 Z" {...st} />
        {/* empty chair */}
        <path d="M880 880 L 890 720 L 1000 720 L 1010 880 M 885 720 L 880 600 L 1000 600 L 1000 720" {...st} />
        {/* filing cabinet */}
        <rect x={1340} y={400} width={260} height={480} {...st} />
        <rect x={1360} y={430} width={220} height={130} {...st} />
        <rect x={1360} y={730} width={220} height={130} {...st} />
        <g transform={`translate(${drawer * 70} ${drawer * 18})`}>
          <rect x={1360} y={580} width={220} height={130} fill={COL.bg} stroke={COL.grey} strokeWidth={3} opacity={1} />
          <line x1={1440} y1={640} x2={1500} y2={640} stroke={COL.grey} strokeWidth={4} />
        </g>
        {[0, 1, 2].map((k) => <line key={k} x1={1440} y1={495 + k * 300} x2={1500} y2={495 + k * 300} stroke={COL.grey} strokeWidth={4} opacity={k === 1 ? 0 : 0.6} />)}
        {/* dust in the light */}
        {Array.from({ length: 18 }).map((_, i) => (
          <circle key={i} cx={900 + rnd(i) * 300 + Math.sin(t * 0.5 + i) * 14} cy={260 + ((rnd(i * 3) * 600 + t * 9 * (0.5 + rnd(i))) % 600)} r={1.6 + rnd(i * 5) * 1.6} fill={COL.white} opacity={0.25} />
        ))}
      </svg>
      {/* the folder leaves the practice */}
      {t > 71.5 && (
        <div style={{ position: 'absolute', left: 1400 + out * 700, top: 560 - ease(t, 71.5, 71.9, outE) * 70, width: 180, height: 120, background: '#D2C193', borderRadius: 4, transform: `rotate(${-4 + out * 14}deg)`, boxShadow: '0 12px 30px rgba(0,0,0,0.5)' }}>
          <div style={{ position: 'absolute', left: 10, top: -18, width: 70, height: 22, background: '#C9B98F', borderRadius: '6px 6px 0 0' }} />
        </div>
      )}
      <At x={140} y={180} w={560}>
        <In at={68.75}><Kicker>Her doctor died in</Kicker></In>
        <In at={69.5}><Headline size={190}>2018</Headline></In>
        <In at={70.45}>
          <Label color={COL.red} style={{ marginTop: 50 }}>Her belief</Label>
          <div style={{ fontFamily: SERIF, fontSize: 58, color: COL.white, lineHeight: 1.12, marginTop: 12 }}>The photos left his practice after that.</div>
        </In>
      </At>
      <Src s={68.7} e={73.4}>{SRC_LAPINE}</Src>
    </Shot>
  );
};

// ---------- O · 73.4–80.6 · public internet, the scraper collects ----------
const CARDS = Array.from({ length: 8 }).map((_, i) => ({ x: 110 + (i % 4) * 440 + (rnd(i) - 0.5) * 60, y: 200 + Math.floor(i / 4) * 340 + (rnd(i * 2) - 0.5) * 50, d: 0.4 + rnd(i * 3) * 0.8 }));
const ORDER = [0, 1, 5, 4, 2, 6, 7, 3];
const Scraper: React.FC = () => {
  const t = useT();
  const cw = 360, chh = cw * 0.66;
  const pos = (i: number) => ({ x: CARDS[i].x + (t - 73.4) * -6 * CARDS[i].d + cw / 2, y: CARDS[i].y + chh / 2 });
  const prog = ease(t, 76.3, 79.0, (x) => x) * (ORDER.length - 1);
  const seg = Math.floor(prog), fr = prog - seg;
  const a = pos(ORDER[Math.min(seg, ORDER.length - 1)]), b = pos(ORDER[Math.min(seg + 1, ORDER.length - 1)]);
  const head = { x: lerp(fr, a.x, b.x), y: lerp(fr, a.y, b.y) };
  const pts = ORDER.slice(0, seg + 1).map((i) => pos(i)).concat([head]);
  const visited = (k: number) => t > 76.3 && ORDER.indexOf(k) <= prog;
  const coll = ease(t, 79.1, 80.1, outE);
  const bin = { x: 1620, y: 930 };
  return (
    <Shot s={73.4} e={80.6} fade={0.2} push={0.04}>
      {CARDS.map((c, i) => {
        const p = pos(i);
        return (
          <div key={i} style={{ position: 'absolute', left: p.x - cw / 2, top: p.y - chh / 2, opacity: ease(t, 73.45 + i * 0.08, 73.9 + i * 0.08), outline: visited(i) ? `2px solid ${COL.blue}` : 'none', borderRadius: 10 }}>
            <WebCard w={cw} seed={i + 2} />
            {i === 5 && (
              <div style={{ position: 'absolute', right: 20, top: 46, display: 'flex', gap: 10, opacity: ease(t, 74.9, 75.3) }}>
                <BlurTile w={78} h={100} hue={350} seed={3} red={0.6} /><BlurTile w={78} h={100} hue={350} seed={11} red={0.6} />
              </div>
            )}
          </div>
        );
      })}
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        {t > 76.3 && <polyline points={pts.map((p) => `${p.x},${p.y}`).join(' ')} fill="none" stroke={COL.blue} strokeWidth={3} opacity={0.85} />}
        {t > 76.3 && (
          <g transform={`translate(${head.x} ${head.y}) rotate(${t * 90})`} opacity={1 - coll}>
            {Array.from({ length: 8 }).map((_, k) => {
              const ang = (k / 8) * Math.PI * 2; const L1 = 30 + Math.sin(t * 14 + k) * 6;
              return <line key={k} x1={0} y1={0} x2={Math.cos(ang) * L1} y2={Math.sin(ang) * L1} stroke={COL.blueSoft} strokeWidth={3} />;
            })}
            <circle r={13} fill={COL.blue} stroke={COL.white} strokeWidth={3} />
          </g>
        )}
        {/* thumbnails pulled into the dataset */}
        {t > 79.0 && CARDS.map((_, i) => {
          const p = pos(i); const q = ease(t, 79.1 + i * 0.05, 79.8 + i * 0.05, outE);
          const red = i === 5;
          return <rect key={i} x={lerp(q, p.x, bin.x) - 18} y={lerp(q, p.y, bin.y) - 18} width={36} height={36} rx={4} fill={red ? COL.red : COL.blueSoft} opacity={0.9 * (1 - ease(t, 79.9 + i * 0.05, 80.2 + i * 0.05))} />;
        })}
      </svg>
      <At x={120} y={80}><In at={74.9}><Kicker color={COL.white}>The public internet</Kicker></In></At>
      {t > 76.4 && <At x={head.x + 34} y={head.y - 70} style={{ opacity: 1 - coll }}><Label color={COL.blueSoft}>Web scraper</Label></At>}
      <div style={{ position: 'absolute', left: bin.x - 170, top: bin.y - 60, width: 340, height: 110, border: `2px solid ${coll > 0 ? COL.blue : COL.line}`, borderRadius: 12, background: 'rgba(14,15,18,0.9)', display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: ease(t, 78.6, 79.1) }}>
        <Label color={COL.white}>Collected</Label>
      </div>
      <Src s={74.9} e={80.5}>{SRC_LAPINE}</Src>
    </Shot>
  );
};

// ---------- P · 80.6–85.9 · nobody asked, the chain ----------
const NODES = ["Doctor's practice", 'Public web', 'Web scraper', 'LAION-5B', 'AI models'];
const Chain: React.FC = () => {
  const t = useT();
  return (
    <Shot s={80.6} e={85.92} fade={0.15} push={0.04}>
      <At x={150} y={130}>
        <In at={80.65}><Headline size={96}>Nobody asked her.</Headline></In>
        <In at={81.9}><Headline size={96} style={{ marginTop: 6 }}>Nobody told her.</Headline></In>
      </At>
      <div style={{ position: 'absolute', left: 80, top: 520, display: 'flex', alignItems: 'center' }}>
        {NODES.map((n, i) => {
          const at = 82.8 + i * 0.17;
          const q = ease(t, 84.4 + i * 0.12, 84.6 + i * 0.12);
          return (
            <React.Fragment key={n}>
              {i > 0 && (
                <svg width={70} height={40} style={{ opacity: ease(t, at - 0.05, at + 0.2) }}>
                  <ellipse cx={24} cy={20} rx={20} ry={11} fill="none" stroke={COL.grey} strokeWidth={4} />
                  <ellipse cx={46} cy={20} rx={20} ry={11} fill="none" stroke={COL.grey} strokeWidth={4} />
                </svg>
              )}
              <div style={{ position: 'relative', width: 290, height: 130, border: `2px solid ${q > 0.5 ? COL.red : COL.line}`, borderRadius: 12, background: COL.bg2, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', opacity: ease(t, at, at + 0.3), transform: `translateY(${(1 - ease(t, at, at + 0.4, outE)) * 30}px)` }}>
                <div style={{ fontFamily: SERIF, fontSize: 44, color: COL.white, lineHeight: 1.05, padding: '0 14px' }}>{n}</div>
                <div style={{ position: 'absolute', top: -26, right: -18, width: 52, height: 52, borderRadius: 26, background: COL.red, color: COL.white, fontFamily: SANS, fontWeight: 800, fontSize: 36, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${q})` }}>?</div>
              </div>
            </React.Fragment>
          );
        })}
      </div>
      <At x={150} y={790} w={1700}>
        <In at={83.1}><div style={{ fontFamily: SERIF, fontSize: 64, color: COL.white }}>Did anyone in this chain <span style={{ color: COL.red }}>break a law?</span></div></In>
        <In at={83.4}><Label style={{ marginTop: 14 }}>Not clear</Label></In>
      </At>
    </Shot>
  );
};

// ---------- Q · 85.9–92.35 · re-hook: hold on to that sentence ----------
const HoldOn: React.FC = () => {
  const t = useT();
  const punch = ease(t, 85.92, 86.1, outE);
  const slow = ease(t, 86.1, 92.35, (x) => x);
  return (
    <Shot s={85.9} e={92.35} fade={0.04} push={0} style={{ transform: `scale(${1 + 0.1 * punch + 0.05 * slow})`, filter: 'saturate(0.85)' }}>
      <Paper w={1560} rot={-1} pad={84}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 4, color: COL.inkSoft }}>REMEMBER THIS SENTENCE</div>
        <div style={{ fontFamily: SERIF, fontSize: 104, color: COL.ink, lineHeight: 1.08, marginTop: 20 }}>
          <HL p={ease(t, 86.3, 87.3)}>It’s not clear anyone in this chain broke a law.</HL>
        </div>
        <div style={{ position: 'absolute', right: 70, top: -34, background: COL.red, color: COL.white, fontFamily: MONO, fontSize: 26, letterSpacing: 4, padding: '12px 22px', transform: `translateY(${(1 - ease(t, 87.4, 87.8, outE)) * -40}px)`, opacity: ease(t, 87.4, 87.7) }}>EXHIBIT A</div>
      </Paper>
      <At x={0} y={790} w={1920} style={{ textAlign: 'center' }}><In at={89.3} dur={0.8}><Label color={COL.grey} size={26}>Returns in chapter 2</Label></In></At>
    </Shot>
  );
};

export const S1Artist: React.FC = () => {
  const t = useT();
  if (t < 40.9 || t > 92.5) return null;
  return (
    <>
      <Name />
      <Hibt />
      <Record />
      <Consent />
      <Office />
      <Scraper />
      <Chain />
      <HoldOn />
    </>
  );
};
