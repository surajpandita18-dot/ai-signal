// S4 part 2: REC 07, Ending (568.0 → 656.2)
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, io, lerp, wordAt as w, Shot, Pop, Headline, Bold, Kicker, SourceTag, Paper, Highlight, Stamp, Door, Counter, SearchBar, BlurTile } from '../kit';
import { At, Rise, Drift, Land, Strike, Rule, TypedMono, Chip, SignPlate, Panel, Row, Toggle, Pointer, Path, CheckPills, WindowSVG, SafeSVG } from './S4-lib';
import { Footage, SCRIM } from './S4-footage';

// ---------- 568.0 Re-hook: So who's getting paid? ----------
const WhoPaid: React.FC = () => {
  const t = useT();
  return (
    <Shot s={568.0} e={569.55} fade={0} push={0.05}>
      <AbsoluteFill style={{ background: '#08090B' }} />
      <Footage file="s4_cash_stacks.mp4" s={568.0} e={569.6} trim={1.7} fade={0} fadeOut={0.1} push={0.06} zoom={1.1} opacity={0.95} grade={{ sat: 0.42, bright: 0.9, contrast: 1.18 }} scrim="radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.62) 0%, rgba(14,15,18,0.35) 60%, rgba(14,15,18,0.7) 100%)" />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ transform: `scale(${lerp(ease(t, 568.0, 568.35, outE), 1.12, 1)})` }}>
          <Headline size={150}>So who’s getting <span style={{ color: COL.green, fontStyle: 'italic' }}>paid?</span></Headline>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// generic post tile (no brand, no faces)
const Post: React.FC<{ seed: number; w?: number }> = ({ seed, w: ww = 250 }) => (
  <div style={{ width: ww, height: ww * 0.78, background: COL.bg2, border: `2px solid ${COL.line}`, borderRadius: 14, padding: 18, boxSizing: 'border-box' }}>
    <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
      <div style={{ width: 34, height: 34, borderRadius: 17, background: `hsl(${(seed * 67) % 360},14%,${34 + (seed * 7) % 14}%)` }} />
      <div style={{ height: 10, width: 90, background: '#3A3D45', borderRadius: 5 }} />
    </div>
    {[88, 70, 80].map((x, i) => <div key={i} style={{ height: 10, width: `${(x + seed * 13) % 40 + 55}%`, background: '#2C2F37', borderRadius: 5, marginTop: 16 }} />)}
  </div>
);

// ---------- 569.6 Your data always had a price → Reddit/Google deal ----------
const Price: React.FC = () => {
  const t = useT();
  const pr = w('price', 570.6);
  const swing = Math.sin((t - pr) * 4) * 10 * Math.exp(-(t - pr) * 1.4);
  return (
    <Shot s={569.6} e={572.35} push={0.06} fade={0}>
      <Drift s={569.6} e={572.6} y={[20, -40]}>
        <At x={110} y={110} w={1700}>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 26 }}>
            {Array.from({ length: 18 }).map((_, i) => <div key={i} style={{ opacity: 0.55 }}><Post seed={i + 3} /></div>)}
          </div>
        </At>
      </Drift>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 50% 50%, rgba(14,15,18,0.92) 25%, rgba(14,15,18,0.3) 75%)' }} />
      <At x={0} y={330} w={1920} style={{ textAlign: 'center' }}>
        <Rise at={569.42}><Headline size={110}>Your data always had a price.</Headline></Rise>{/* QC fix: starts under the re-hook's last frames, so no near-black dip at the 569.6 cut */}
      </At>
      {t >= pr && (
        <At x={830} y={530}>
          <div style={{ transformOrigin: '50% 0%', transform: `rotate(${swing}deg)` }}>
            <div style={{ width: 2, height: 60, background: COL.paper2, marginLeft: 129 }} />
            <div style={{ width: 260, height: 140, background: COL.paper, clipPath: 'polygon(18% 0, 100% 0, 100% 100%, 18% 100%, 0 50%)', display: 'flex', alignItems: 'center', justifyContent: 'center', paddingLeft: 40, boxSizing: 'border-box' }}>
              <span style={{ fontFamily: SANS, fontWeight: 900, fontSize: 80, color: COL.ink }}>$</span>
            </div>
          </div>
        </At>
      )}
    </Shot>
  );
};

const Reddit: React.FC = () => {
  const t = useT();
  const yr = w('2024', 572);
  const rd = w('Reddit', 573);
  const m = w('60', 575.3);
  const year = w('year', 576.8);
  const tr = w('train', 577.7);
  const news = w('News', 580);
  return (
    <Shot s={572.35} e={582.7} push={0.04} origin="40% 50%" fade={0.2}>
      <Footage file="s4_press_print.mp4" s={news - 0.35} e={582.75} trim={1} fade={0.45} push={0.08} grade={{ sat: 0.4, bright: 0.6 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.9) 0%, rgba(14,15,18,0.75) 50%, rgba(14,15,18,0.4) 80%, rgba(14,15,18,0.55) 100%)" />
      <Drift s={572.3} e={582.7} x={[30, -40]}>
        <Paper w={1180} h={800} rot={-1} x={-230} y={20} pad={70}>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>
            <span>AI LICENSING DEAL</span><span>{t >= yr ? '2024' : ''}</span>
          </div>
          <Rise at={rd}><div style={{ fontFamily: SERIF, fontSize: 100, lineHeight: 1, marginTop: 40, color: COL.ink }}>Reddit <span style={{ fontStyle: 'italic', color: COL.inkSoft }}>→</span> Google</div></Rise>
          <div style={{ marginTop: 44, opacity: t >= w('about', 575) ? 1 : 0 }}>
            <div style={{ fontFamily: MONO, fontSize: 28, color: COL.inkSoft, letterSpacing: 3 }}>ABOUT</div>
            <div style={{ display: 'flex', alignItems: 'baseline', gap: 24 }}>
              <Counter s={m - 0.25} dur={0.9} to={60} prefix="$" size={150} color={COL.ink} />
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 90, color: COL.ink, opacity: ease(t, m - 0.25, m + 0.05) }}>million</div>{/* QC fix: unit shows with the roll, so no bare "$48" mid-roll */}
            </div>
          </div>
          <Rise at={year - 0.1}><div style={{ fontFamily: MONO, fontSize: 30, color: COL.ink, letterSpacing: 2 }}>A YEAR · REPORTEDLY</div></Rise>
          <Rise at={tr}><div style={{ fontFamily: SANS, fontSize: 44, color: COL.ink, marginTop: 34 }}>to train AI on its <Highlight p={ease(t, tr + 0.8, tr + 1.4)}>users’ posts</Highlight></div></Rise>
        </Paper>
      </Drift>
      <div style={{ position: 'absolute', left: 1430, top: 210, opacity: 1 - ease(t, news - 0.2, news + 0.3) }}>
        <Rise at={rd + 0.3}><div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.blueSoft, marginBottom: 20 }}>USERS’ POSTS</div></Rise>
        {[0, 1, 2].map((i) => (
          <Rise key={i} at={rd + 0.45 + i * 0.25}>
            <div style={{ marginBottom: 22, transform: `translateX(${-ease(t, tr, tr + 1.2, outE) * 60 * (i + 1)}px)`, opacity: 1 - 0.5 * ease(t, tr, tr + 1.2) }}><Post seed={i + 11} w={340} /></div>
          </Rise>
        ))}
      </div>
      <Drift s={news} e={582.7} y={[0, -30]}>
        {[0, 1, 2, 3].map((i) => (
          <At key={i} x={1290 + i * 34} y={190 + i * 120}>
            <Land at={news + i * 0.22} rot={-4 + i * 3} dx={200} dy={0}>
              <div style={{ width: 460, height: 300, background: COL.paper, boxShadow: '0 24px 60px rgba(0,0,0,0.55)', padding: 30, boxSizing: 'border-box' }}>
                <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 2, color: COL.inkSoft }}>LICENSING AGREEMENT</div>
                <div style={{ fontFamily: SERIF, fontSize: 40, color: COL.ink, marginTop: 10 }}>News publisher</div>
                {[80, 64].map((x, j) => <div key={j} style={{ height: 10, width: `${x}%`, background: 'rgba(22,22,26,0.18)', marginTop: 16, borderRadius: 4 }} />)}
                <svg width="200" height="50" style={{ marginTop: 20 }}><path d="M5 35 C 30 5, 45 45, 70 22 S 110 10, 130 30 S 170 20, 195 18" fill="none" stroke={COL.blue} strokeWidth="3" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ease(t, news + i * 0.22 + 0.3, news + i * 0.22 + 1)} /></svg>
              </div>
            </Land>
          </At>
        ))}
      </Drift>
      <SourceTag s={572.3} e={news}>Reuters, Feb 2024 (reported)</SourceTag>
      <SourceTag s={news} e={582.7}>Reuters, Feb 2024 · publisher deals with AI firms, 2023–24</SourceTag>
    </Shot>
  );
};

// ---------- 582.5 The money is real, just not going to the people ----------
const Flow: React.FC = () => {
  const t = useT();
  const real = w('real', 583);
  const not = w('not', 583.9);
  const ppl = w('people', 585);
  const users = Array.from({ length: 8 }).map((_, i) => 260 + i * 200);
  const money = Array.from({ length: 10 }).map((_, i) => ((t - 582.5) * 0.8 + i / 10) % 1);
  const data = Array.from({ length: 16 }).map((_, i) => ((t - 582.5) * 0.6 + i / 16) % 1);
  const ret = ease(t, not, not + 0.8, outE);
  const grey = ease(t, ppl, ppl + 0.5);
  return (
    <Shot s={582.45} e={586.5} push={0.04}>
      <Footage file="s4_typing_laptop.mp4" s={582.45} e={586.55} trim={1} push={0.06} objPos="50% 75%" opacity={(tt) => lerp(ease(tt, ppl - 0.6, ppl + 0.2), 0.55, 0.9)}
        grade={{ sat: 0.38, bright: 0.6 }} mask="linear-gradient(0deg, black 0%, black 30%, transparent 62%)" scrim="linear-gradient(0deg, rgba(14,15,18,0.55) 0%, rgba(14,15,18,0.35) 30%, rgba(14,15,18,0.6) 60%)" />
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        {/* data up from users to Reddit */}
        {data.map((ph, i) => { const ux = users[i % 8]; return <circle key={'d' + i} cx={lerp(ph, ux, 620)} cy={lerp(ph, 820, 330)} r={7} fill={COL.blue} opacity={0.75 * Math.sin(Math.PI * ph)} />; })}
        {/* money between companies */}
        {t > real - 0.3 && money.map((ph, i) => <circle key={'m' + i} cx={lerp(ph, 1300, 620)} cy={250 + Math.sin(ph * Math.PI) * -40} r={12} fill={COL.green} opacity={Math.sin(Math.PI * ph)} />)}
        {/* would-be return path to the people */}
        <path d="M1300 330 C 1500 520, 1500 640, 1380 800" fill="none" stroke={COL.green} strokeWidth={5} strokeDasharray="14 12" opacity={0.8} pathLength={1} style={{ strokeDasharray: `${ret} 1` }} />
      </svg>
      <At x={420} y={200}><div style={{ width: 400, textAlign: 'center', padding: '28px 0', border: `3px solid ${COL.white}`, borderRadius: 14, background: COL.bg2 }}><Bold size={56}>Reddit</Bold></div></At>
      <At x={1100} y={200}><div style={{ width: 400, textAlign: 'center', padding: '28px 0', border: `3px solid ${COL.white}`, borderRadius: 14, background: COL.bg2 }}><Bold size={56}>Google</Bold></div></At>
      <At x={250} y={560}><Rise at={582.6}><div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 2, color: COL.blueSoft }}>THEIR POSTS ↑</div></Rise></At>
      <At x={760} y={120} w={400} style={{ textAlign: 'center' }}><Rise at={real}><div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 44, color: COL.green }}>The money is real.</div></Rise></At>
      {users.map((ux, i) => (
        <div key={i} style={{ position: 'absolute', left: ux - 50, top: 810, width: 100, height: 100, borderRadius: 50, background: `hsl(${(i * 53) % 360},${lerp(grey, 14, 0)}%,${30 + (i % 3) * 6}%)`, border: `3px solid ${COL.line}` }} />
      ))}
      <At x={160} y={950} w={1600} style={{ textAlign: 'center' }}><Rise at={ppl - 0.3}><div style={{ fontFamily: SANS, fontSize: 40, color: COL.white }}>the people who wrote the posts</div></Rise></At>
      {ret > 0.9 && <At x={1395} y={660}><Pop at={not + 0.7}><div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 110, color: COL.red, lineHeight: 1 }}>✕</div></Pop></At>}
      <At x={1470} y={440} w={340}><Rise at={not + 0.4}><div style={{ fontFamily: SERIF, fontSize: 60, fontStyle: 'italic', color: COL.red, lineHeight: 1.05 }}>not to most of them</div></Rise></At>
      <SourceTag s={582.45} e={586.5}>Reuters, Feb 2024 (reported)</SourceTag>
    </Shot>
  );
};

// ---------- 586.3 Lapine: takedown → LAION: we only store links ----------
const Lapine: React.FC = () => {
  const t = useT();
  const down = w('taken', 587.6);
  const ans = 588.66; // "LAION's" (transcript misheard)
  const links = w('links', 590.3);
  const ask = 590.84;
  const linkP = ease(t, links, links + 0.8, outE);
  return (
    <Shot s={586.25} e={592.9} push={0.04} origin="30% 50%">
      <At x={160} y={170} w={700}>
        <Rise at={586.3}><Headline size={140}>Lapine</Headline></Rise>
        <Rise at={587.0}><div style={{ fontFamily: SANS, fontSize: 40, color: COL.white, marginTop: 20 }}>wanted her photos <span style={{ color: COL.red, fontWeight: 700 }}>taken down.</span></div></Rise>
        <div style={{ display: 'flex', gap: 26, marginTop: 50 }}>
          {[1, 2].map((s) => (
            <div key={s} style={{ position: 'relative' }}>
              <div style={{ opacity: 1 - 0.75 * linkP }}><BlurTile w={300} h={300} seed={s + 6} red={ease(t, down, down + 0.4)} /></div>
              <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: linkP }}>
                <div style={{ fontFamily: MONO, fontSize: 24, color: COL.blueSoft, textAlign: 'center', lineHeight: 1.5 }}>only a link<br />→ host site</div>
              </div>
            </div>
          ))}
        </div>
        <Rise at={587.0}><div style={{ fontFamily: MONO, fontSize: 22, color: COL.grey, marginTop: 18, letterSpacing: 2 }}>PLACEHOLDERS · NOT HER PHOTOS</div></Rise>
      </At>
      <At x={1000} y={260}>
        <Land at={ans} rot={1.4} dx={140} dy={0}>
          <div style={{ width: 780, minHeight: 420, background: COL.paper, padding: '54px 60px', boxSizing: 'border-box', boxShadow: '0 30px 80px rgba(0,0,0,0.6)' }}>
            <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>LAION’S ANSWER (PARAPHRASED)</div>
            <div style={{ fontFamily: SERIF, fontSize: 76, lineHeight: 1.1, color: COL.ink, marginTop: 26 }}>
              <Rise at={w('we', 589.4)} dy={8}>We only store <Highlight p={ease(t, links, links + 0.5)}>links.</Highlight></Rise>
              <Rise at={ask} dy={8}><span style={{ color: COL.inkSoft }}>Ask the website that hosts them.</span></Rise>
            </div>
          </div>
        </Land>
      </At>
      <SourceTag s={586.25} e={592.9}>Biometric Update, Sept 2022 · LAION</SourceTag>
    </Shot>
  );
};

// ---------- 592.7 Already learned: no undo button ----------
const NoUndo: React.FC = () => {
  const t = useT();
  const model = w('model', 593.3);
  const undo = w('undo', 595.8);
  const absorb = ease(t, 592.8, model + 0.8, io);
  const click = 595.6;
  const press = t > click && t < click + 0.2 ? 0.96 : 1;
  const shake = t > click + 0.1 && t < click + 0.5 ? Math.sin((t - click) * 60) * 6 * (1 - ease(t, click + 0.1, click + 0.5)) : 0;
  const grid = Array.from({ length: 9 * 7 });
  return (
    <Shot s={592.65} e={596.85} push={0.05}>
      <At x={160} y={230}><Rise at={592.7}><Kicker>A model that has already learned from them</Kicker></Rise></At>
      {/* model as a grid of weights; tiles shrink into it */}
      <At x={230} y={360}>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(9, 48px)', gap: 18 }}>
          {grid.map((_, i) => {
            const lit = ((i * 37) % 63) / 63 < absorb * 0.6;
            return <div key={i} style={{ width: 48, height: 48, borderRadius: 24, background: lit ? 'rgba(229,72,77,0.75)' : '#2C2F37' }} />;
          })}
        </div>
      </At>
      {[0, 1].map((i) => (
        <At key={i} x={lerp(absorb, 120 + i * 140, 470)} y={lerp(absorb, 840, 580)}>
          <div style={{ transform: `scale(${lerp(absorb, 0.6, 0.05)})`, transformOrigin: '0 0', opacity: 1 - absorb }}><BlurTile w={220} h={220} seed={i + 7} red={1} /></div>
        </At>
      ))}
      <At x={1120} y={390}>
        <div style={{ transform: `translateX(${shake}px) scale(${press})` }}>
          <div style={{ width: 520, height: 150, borderRadius: 24, border: `3px solid #3A3D45`, background: '#1B1D23', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 24, opacity: 0.7 }}>
            <span style={{ fontFamily: SANS, fontSize: 70, color: COL.grey }}>↶</span>
            <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 60, color: COL.grey }}>Undo</span>
          </div>
        </div>
        <Pointer x={lerp(ease(t, 593.6, click - 0.05, io), 640, 330)} y={lerp(ease(t, 593.6, click - 0.05, io), 420, 90)} click={click} />
      </At>
      <At x={1060} y={660} w={760}><Pop at={w('There', 595)}><Headline size={92}>There’s no <span style={{ fontStyle: 'italic', color: COL.red }}>undo</span> button.</Headline></Pop></At>
    </Shot>
  );
};

// ---------- 596.6 Three checks, two minutes ----------
const ThreeChecks: React.FC = () => {
  const t = useT();
  const three = w('three', 598.3);
  const two = w('two', 599);
  const items = ['ChatGPT', 'YouTube Studio', 'Instagram'];
  return (
    <Shot s={596.6} e={600.1} push={0.05}>
      <At x={160} y={250}><Rise at={596.65}><Kicker color={COL.blueSoft}>What you can actually do</Kicker></Rise></At>
      {/* QC fix: "So here's what you can actually do" no longer plays over an empty frame */}
      <At x={160} y={330} w={860} style={{ opacity: 1 - ease(t, three - 0.25, three) }}>
        <Rise at={596.75}><Headline size={110}>Here’s what you can <span style={{ fontStyle: 'italic', color: COL.blueSoft }}>actually</span> do.</Headline></Rise>
      </At>
      <At x={160} y={330} w={900}>
        <Pop at={three}><Headline size={130}>Three checks.</Headline></Pop>
        <Pop at={two}><Headline size={130} italic color={COL.grey}>Two minutes.</Headline></Pop>
      </At>
      <At x={1080} y={330} w={700}>
        {items.map((it, i) => (
          <Rise key={it} at={597.0 + 0.3 * i}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 30, padding: '26px 34px', marginBottom: 22, border: `2px solid ${COL.line}`, borderRadius: 16, background: COL.bg2 }}>
              <div style={{ width: 54, height: 54, borderRadius: 10, border: `4px solid ${COL.blueSoft}` }} />
              <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 48, color: COL.white }}><span style={{ fontFamily: MONO, color: COL.blueSoft, marginRight: 18 }}>{i + 1}</span>{it}</div>
            </div>
          </Rise>
        ))}
        <Rise at={two}><div style={{ fontFamily: MONO, fontSize: 40, color: COL.white, marginTop: 20 }}>⏱ 2:00</div></Rise>
      </At>
    </Shot>
  );
};

/** Template for a check: left = number + app + path; right = settings panel. */
const CheckFrame: React.FC<{ n: number; s: number; e: number; app: string; who?: string; steps: { label: string; at: number }[]; children: React.ReactNode; src: string; srcAt?: number }> =
  ({ n, s, e, app, who, steps, children, src, srcAt }) => (
    <Shot s={s} e={e} push={0.03} fade={0.3}>
      <At x={160} y={220}><CheckPills n={n} /></At>
      <At x={160} y={320} w={760}>
        <Pop at={s + 0.05}><div style={{ display: 'flex', alignItems: 'baseline', gap: 26 }}>
          <Bold size={170} color={COL.blue}>{n}</Bold>
          <Headline size={92}>{app}</Headline>
        </div></Pop>
        {who && <Rise at={s + 0.4}><div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, letterSpacing: 3, marginTop: 6 }}>{who}</div></Rise>}
        <div style={{ marginTop: 44 }}><Path steps={steps} /></div>
      </At>
      <Drift s={s} e={e} y={[16, -16]}>
        <At x={960} y={320} w={820}>{children}</At>
      </Drift>
      <SourceTag s={srcAt ?? s} e={e}>{src}</SourceTag>
    </Shot>
  );

// ---------- 599.9 Check 1: ChatGPT ----------
const Check1: React.FC = () => {
  const t = useT();
  const set = w('settings', 600.7);
  const dc = w('data', 601.2);
  const imp = w('improve', 602.1);
  const off = w('off', 604.8);
  const most = w('most', 607);
  const on = 1 - ease(t, off - 0.15, off + 0.15);
  return (
    <CheckFrame n={1} s={599.86} e={610.2} app="ChatGPT" src="ChatGPT settings, checked Dec 2026" steps={[{ label: 'Settings', at: set }, { label: 'Data controls', at: dc }, { label: '“Improve the model for everyone”', at: imp }]}>
      <Panel w={820} title="Settings · Data controls">
        <Row label="Improve the model for everyone" lit={ease(t, imp, imp + 0.4)} right={<Toggle on={t < imp ? 1 : on} />} sub={t > off ? <span style={{ color: COL.green }}>Off: chats not used for training</span> : <span>&nbsp;</span>} />
        <div style={{ position: 'relative', height: 0 }}><Pointer x={lerp(ease(t, imp + 0.3, off - 0.2, io), 380, 700)} y={lerp(ease(t, imp + 0.3, off - 0.2, io), 120, -80)} click={off - 0.15} /></div>
        <Row label={<span style={{ color: COL.grey }}>Shared links</span>} right={<div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey }}>Manage</div>} />
      </Panel>
      <Rise at={off + 0.2}><div style={{ fontFamily: SANS, fontSize: 40, color: COL.white, marginTop: 40, lineHeight: 1.3 }}>Switch it <b style={{ color: COL.blueSoft }}>off</b> if you don’t want your chats used for training.</div></Rise>
      <Rise at={most}><div style={{ marginTop: 30 }}><Chip color={COL.grey}>Most other chatbots: a similar switch</Chip></div></Rise>
    </CheckFrame>
  );
};

// ---------- 610.0 Check 2: YouTube Studio ----------
const Check2: React.FC = () => {
  const t = useT();
  const set = w('settings', 611.9);
  const ch = w('channels', 612.3);
  const adv = w('advanced', 612.8);
  const tp = w('third', 613.6);
  const def = w('default', 616);
  const cov = w('covers', 617.6);
  const notG = w('not', 619.4);
  const chk = w('check', 621);
  const hover = ease(t, chk, chk + 0.6, io);
  const ring = chk < t ? 0.5 + 0.5 * Math.sin((t - chk) * 6) : 0;
  return (
    <>
    {/* a real camera on a tripod under "if you make YouTube videos"; it recedes once the setting is on screen */}
    <Footage file="s4_video_camera.mp4" s={609.95} e={622.9} trim={0} fade={0.4} fadeOut={0.6} push={0.08} zoom={1.05} offset={[180, 0]}
      opacity={(tt) => lerp(ease(tt, tp, tp + 1.2), 0.85, 0.5)} grade={{ sat: 0.38, bright: 0.72, contrast: 1.15 }} scrim={CHECK_SCRIM} />
    <CheckFrame n={2} s={609.95} e={623.2} app="YouTube Studio" who="IF YOU MAKE YOUTUBE VIDEOS" src="YouTube Studio settings, checked Dec 2026" steps={[{ label: 'Settings', at: set }, { label: 'Channel', at: ch }, { label: 'Advanced settings', at: adv }, { label: '“Third-party training”', at: tp }]}>
      <Panel w={820} title="Settings · Channel · Advanced">
        <Row label="Third-party training" lit={ease(t, tp, tp + 0.4)} right={<div style={{ borderRadius: 40, boxShadow: `0 0 0 ${6 * ring}px rgba(127,160,245,${0.5 * ring})` }}><Toggle on={0} /></div>} sub={t > def ? <span>Default: <b style={{ color: COL.white }}>OFF</b></span> : <span>&nbsp;</span>} />
        <div style={{ position: 'relative', height: 0 }}><Pointer x={lerp(hover, 300, 690)} y={lerp(hover, 140, -90)} /></div>
      </Panel>
      <div style={{ marginTop: 40, display: 'flex', flexDirection: 'column', gap: 20 }}>
        <Rise at={cov}><div style={{ display: 'flex', gap: 20, alignItems: 'center', fontFamily: SANS, fontSize: 40, color: COL.white }}><span style={{ color: COL.green, fontWeight: 900 }}>✓</span> Covers other AI companies</div></Rise>
        <Rise at={notG}><div style={{ display: 'flex', gap: 20, alignItems: 'center', fontFamily: SANS, fontSize: 40, color: COL.white }}><span style={{ color: COL.red, fontWeight: 900 }}>✕</span> Not Google’s own AI</div></Rise>
        <Rise at={chk}><div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 40, color: COL.blueSoft }}>Check nobody switched it on.</div></Rise>
      </div>
    </CheckFrame>
    </>
  );
};

/** Scrim for footage under a check: left column (number + path) stays dark, the right shows the hands. */
const CHECK_SCRIM = 'linear-gradient(90deg, rgba(14,15,18,0.94) 0%, rgba(14,15,18,0.86) 40%, rgba(14,15,18,0.5) 70%, rgba(14,15,18,0.62) 100%), linear-gradient(0deg, rgba(14,15,18,0.85) 0%, rgba(14,15,18,0) 22%)';

// ---------- 623.0 Check 3: Instagram ----------
const Check3: React.FC = () => {
  const t = useT();
  const priv = w('private', 624.9);
  const msg = w('messages', 626.8);
  const india = w('India', 628.4);
  const acct = w('account', 629.4);
  const sw = w('switch', 630.9);
  const any = w('anything', 632);
  const fair = w('fair', 634.3);
  const flip = ease(t, acct, acct + 0.3);
  const ph = ease(t, india - 0.2, india + 0.4, outE); // swap claim cards → setting panel
  const ph3 = ease(t, any - 0.1, any + 0.4, outE);
  const typedMsg = 'anything you type here…';
  const lock = <svg width="34" height="40" viewBox="0 0 17 20"><rect x="1.5" y="8" width="14" height="11" rx="2" fill="none" stroke={COL.blueSoft} strokeWidth="2" /><path d="M4.5 8 V5.5 a4 4 0 0 1 8 0 V8" fill="none" stroke={COL.blueSoft} strokeWidth="2" /></svg>;
  const claim = (label: string, at: number) => (
    <Rise at={at}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 26, padding: '28px 34px', marginBottom: 22, background: '#1B1D23', border: `2px solid ${COL.line}`, borderRadius: 18 }}>
        {lock}
        <div>
          <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 44, color: COL.white }}>{label}</div>
          <div style={{ fontFamily: MONO, fontSize: 24, color: COL.green, marginTop: 8, letterSpacing: 1 }}>NOT USED FOR TRAINING · META SAYS</div>
        </div>
      </div>
    </Rise>
  );
  return (
    <>
    {/* real hands, three beats: scrolling a photo grid (private posts) → a phone over a kurta (in India, right now) → typing to Meta AI */}
    <Footage file="s4_phone_grid.mp4" s={622.95} e={india + 0.5} trim={1.5} fade={0.35} fadeOut={0.6} push={0.07} zoom={1.05} objPos="50% 40%" opacity={0.95} grade={{ sat: 0.4, bright: 0.88, contrast: 1.15 }}
      scrim={CHECK_SCRIM} />
    <Footage file="s4_phone_india.mp4" s={india - 0.1} e={any + 0.4} trim={1} fade={0.6} fadeOut={0.6} push={0.06} zoom={1.08} offset={[-120, 0]} opacity={0.85} grade={{ sat: 0.45, bright: 0.8, contrast: 1.15 }}
      scrim={CHECK_SCRIM} />
    <Footage file="s4_typing_laptop.mp4" s={any - 0.2} e={635.95} trim={4} fade={0.6} fadeOut={0.3} push={0.06} opacity={0.75} grade={{ sat: 0.38, bright: 0.62 }}
      scrim={CHECK_SCRIM} />
    <CheckFrame n={3} s={622.95} e={635.95} app="Instagram" src="Meta newsroom, Apr 2025 · The Wire, Aug 2026" steps={[{ label: 'Settings', at: india }, { label: 'Account privacy', at: india + 0.45 }, { label: '“Private account”', at: acct }]}>
      <div style={{ position: 'relative' }}>
        <div style={{ position: 'absolute', left: 0, top: 0, width: 820, opacity: 1 - ph, transform: `translateY(${-ph * 30}px)` }}>
          <Rise at={623.4}><div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, letterSpacing: 3, marginBottom: 20 }}>META SAYS IT DOESN’T TRAIN ON</div></Rise>
          {claim('Private posts', priv)}
          {claim('Private messages with friends', msg)}
        </div>
        <div style={{ position: 'absolute', left: 0, top: 0, width: 820, opacity: ph * (1 - 0.7 * ph3), transform: `translateY(${(1 - ph) * 40 - ph3 * 30}px)` }}>
          <Panel w={820} title="In India, right now">
            <Row label="Private account" lit={ease(t, acct, acct + 0.4)} right={<Toggle on={flip} />} sub={t > sw - 0.6 ? <span style={{ color: COL.blueSoft }}>the closest thing to a switch you have</span> : <span>&nbsp;</span>} />
          </Panel>
        </div>
        <div style={{ position: 'absolute', left: 0, top: 250, width: 820, opacity: ph3 }}>
          <div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, letterSpacing: 3, marginBottom: 14 }}>BUT: A CHAT WITH META AI</div>
          <div style={{ display: 'flex', justifyContent: 'flex-end' }}>
            <div style={{ maxWidth: 680, background: COL.blue, color: COL.white, fontFamily: SANS, fontSize: 42, padding: '24px 34px', borderRadius: '28px 28px 6px 28px' }}>{t > any ? (typedMsg.slice(0, Math.floor((t - any) * 22)) || ' ') : ''}</div>
          </div>
          <div style={{ marginTop: 30, display: 'flex', justifyContent: 'flex-end' }}><Stamp at={fair} text="FAIR GAME" size={70} rot={-6} /></div>
        </div>
      </div>
    </CheckFrame>
    </>
  );
};

// ---------- 635.7 robots.txt: the sign ANI never put up ----------
const SignCallback: React.FC = () => {
  const t = useT();
  const rb = 637.29; // "tiny robots.txt" (merged in transcript)
  const sign = w('sign', 639.1);
  const never = w('never', 641.5);
  const fill = ease(t, rb - 0.2, rb + 0.4, outE);
  const pulse = sign < t ? 1 - ease(t, sign + 0.1, sign + 1.4) : 0;
  return (
    <Shot s={635.65} e={642.85} push={0.06} origin="50% 45%">
      <Footage file="s4_door_opens.mp4" s={635.65} e={642.9} trim={0.6} push={0.08} origin="30% 50%" opacity={0.95} grade={{ sat: 0.42, bright: 0.78, contrast: 1.15 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.15) 0%, rgba(14,15,18,0.35) 40%, rgba(14,15,18,0.7) 100%), linear-gradient(0deg, rgba(14,15,18,0.92) 0%, rgba(14,15,18,0) 35%)" />
      <At x={160} y={80}><Rise at={635.7}><Kicker>If you run a website</Kicker></Rise></At>
      <At x={930} y={300}>
        <div style={{ position: 'relative' }}>
          <SignPlate w={640} h={300} fill={fill}>
            <div style={{ fontFamily: MONO, fontSize: 26, color: COL.inkSoft }}>robots.txt</div>
            <div style={{ marginTop: 14 }}><TypedMono text={'User-agent: GPTBot\nDisallow: /'} t0={rb + 0.2} cps={16} size={46} color={COL.ink} caret={t < sign + 1} /></div>
          </SignPlate>
          {pulse > 0 && <div style={{ position: 'absolute', left: -16, top: -16, width: 672, height: 332, border: `4px solid ${COL.blueSoft}`, borderRadius: 14, opacity: pulse }} />}
        </div>
      </At>
      <At x={0} y={850} w={1920} style={{ textAlign: 'center' }}>
        <Rise at={sign - 0.1}><Headline size={84}>the sign <span style={{ color: COL.red, fontStyle: 'italic' }}>ANI</span> <span style={{ opacity: ease(t, never, never + 0.3) }}>never put up.</span></Headline></Rise>
      </At>
      <SourceTag s={sign} e={642.85}>{'Delhi HC order, 24 Jul 2026'}</SourceTag>
    </Shot>
  );
};
// ---------- 642.6 One last thing (search bar returns) ----------
const LastThing: React.FC = () => (
  <Shot s={642.6} e={643.85} fade={0} push={0.04}>
    <AbsoluteFill style={{ background: '#08090B' }} />
    <At x={410} y={420}><Kicker color={COL.grey} style={{ fontSize: 28, letterSpacing: 8 }}>One last thing</Kicker></At>
    <At x={410} y={500}><SearchBar s={999} text="" /></At>
  </Shot>
);

// ---------- 643.7 This video is public → words drift into the next model ----------
const Public: React.FC = () => {
  const t = useT();
  const words: [string, number][] = [['This', 643.7], ['video', 644.26], ['is', 644.5], ['public.', 644.68], ['The', 645.0], ['words', 645.46], ['you’re', 645.76], ['hearing', 645.96], ['right', 646.12], ['now…', 646.38]];
  const go = w('could', 646.8);
  const flow = (i: number) => ease(t, go + 0.12 * i, go + 1.6 + 0.12 * i, io);
  return (
    <Shot s={643.67} e={649.7} push={0.04} fade={0.25}>
      {/* the mic this voice is recorded on (a real studio condenser), slowed so its push-in lasts the line */}
      <Footage file="s4_studio_mic.mp4" s={643.67} e={649.75} trim={0} rate={0.67} fade={0.4} fadeOut={0.3} push={0.05} zoom={1.05} offset={[160, 40]}
        opacity={(tt) => lerp(ease(tt, go, go + 1.5), 0.9, 0.55)} grade={{ sat: 0.3, bright: 0.85, contrast: 1.18 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.9) 0%, rgba(14,15,18,0.7) 35%, rgba(14,15,18,0.3) 65%, rgba(14,15,18,0.55) 100%)" />
      <At x={160} y={140}><Pop at={w('public', 644.6)}><Chip color={COL.white}>● Public</Chip></Pop></At>
      <At x={160} y={250}><Rise at={643.7}><SearchBar s={643.7} text="this video" cps={10} w={900} /></Rise></At>
      <At x={1380} y={400}>
        <Rise at={go}>
          <div style={{ width: 380, height: 380, border: `3px dashed ${COL.blueSoft}`, borderRadius: 24, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', background: `rgba(47,98,233,${0.25 * ease(t, go + 1, go + 2.2)})` }}>
            <div style={{ fontFamily: SERIF, fontSize: 64, color: COL.white }}>the next</div>
            <div style={{ fontFamily: SERIF, fontSize: 64, color: COL.white, fontStyle: 'italic' }}>model</div>
          </div>
        </Rise>
      </At>
      <At x={160} y={460} w={1100}>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px 22px' }}>
          {words.map(([wd, at], i) => {
            const f = flow(i);
            const show = t >= at;
            return (
              <span key={i} style={{ position: 'relative', display: 'inline-block', opacity: show ? 1 - ease(f, 0.75, 1) : 0, transform: `translate(${ease(f, 0.25, 1) * (1250 - (i % 5) * 190)}px, ${ease(f, 0.25, 1) * (i < 5 ? 110 : -40)}px) scale(${1 - 0.85 * ease(f, 0, 0.25)})`, transformOrigin: '50% 50%', fontFamily: SERIF, fontSize: 96, color: f > 0.02 ? COL.blueSoft : COL.white }}>{wd}</span>
            );
          })}
        </div>
      </At>
      {Array.from({ length: 18 }).map((_, i) => {
        const ph = ((t - go) * 0.7 + i / 18) % 1;
        if (t < go) return null;
        return <div key={i} style={{ position: 'absolute', left: lerp(ph, 300 + (i % 6) * 140, 1560), top: lerp(ph, 520 + (i % 3) * 110, 590), width: 14, height: 14, borderRadius: 7, background: COL.blue, opacity: Math.sin(Math.PI * ph) * 0.9, boxShadow: `0 0 14px ${COL.blue}` }} />;
      })}
      <At x={160} y={830} w={1200}><Rise at={go}><div style={{ fontFamily: SANS, fontSize: 44, color: COL.white }}>could already be on their way into the next model.</div></Rise></At>
    </Shot>
  );
};

// ---------- 649.5 Nobody broke a window. Nobody cracked a safe. ----------
const Intact: React.FC = () => {
  const t = useT();
  const safe = w('Nobody', 650.5);
  return (
    <Shot s={649.45} e={652.1} push={0.05} fade={0.25}>
      <Footage file="s4_hallway_dark.mp4" s={649.45} e={652.15} trim={5} push={0.1} opacity={0.9} grade={{ sat: 0.35, bright: 1.3, contrast: 1.15 }} scrim={SCRIM.frame} />
      <At x={300} y={190} w={620} style={{ textAlign: 'center' }}>
        <WindowSVG p={ease(t, 649.5, 650.4)} size={440} />
        <Rise at={649.5}><Headline size={72} style={{ marginTop: 30 }}>Nobody broke a window.</Headline></Rise>
      </At>
      <At x={1000} y={190} w={620} style={{ textAlign: 'center' }}>
        <div style={{ opacity: ease(t, safe - 0.1, safe + 0.2) }}><SafeSVG p={ease(t, safe, safe + 0.6)} size={440} /></div>
        <Rise at={safe}><Headline size={72} style={{ marginTop: 30 }}>Nobody cracked a safe.</Headline></Rise>
      </At>
    </Shot>
  );
};

// ---------- 651.9 The door was just… open. Door closes. Hard cut to black. ----------
const FinalDoor: React.FC = () => {
  const t = useT();
  const op = w('open', 653);
  const close = ease(t, 653.95, 654.55, Easingish);
  const door = lerp(close, 0.72, 0);
  if (t >= 654.7) return <AbsoluteFill style={{ background: '#000' }} />; // hard cut to black (deliberate silence, plan §2 "Last line")
  return (
    <Shot s={651.85} e={654.75} push={0.07} fade={0.25} origin="50% 50%">
      <Footage file="s4_door_closes.mp4" s={651.85} e={653.87} trim={0.3} fade={0.25} fadeOut={0} push={0.04} zoom={1.15} origin="50% 40%" grade={{ sat: 0.4, bright: 0.85, contrast: 1.2 }} scrim={SCRIM.bottom} />
      <Footage file="s4_door_closes.mp4" s={653.87} e={654.72} trim={2.32} rate={15} fade={0} fadeOut={0} push={0.01} zoom={1.15 * 1.04} origin="50% 40%" grade={{ sat: 0.4, bright: 0.85, contrast: 1.2 }} scrim={SCRIM.bottom}
        opacity={(tt) => 1 - 0.6 * ease(tt, 654.3, 654.7)} />
      <At x={0} y={830} w={1920} style={{ textAlign: 'center' }}>
        <div style={{ opacity: 1 - ease(t, 653.95, 654.4) }}>
          <Rise at={651.9}><Headline size={84}>The door was just… <span style={{ fontStyle: 'italic', opacity: ease(t, op, op + 0.3) }}>open.</span></Headline></Rise>
        </div>
      </At>
    </Shot>
  );
};
function Easingish(x: number) { return x * x * (3 - 2 * x); }

export const S4End: React.FC = () => (
  <>
    <WhoPaid /><Price /><Reddit /><Flow /><Lapine /><NoUndo /><ThreeChecks /><Check1 /><Check2 /><Check3 /><SignCallback /><LastThing /><Public /><Intact /><FinalDoor />
  </>
);
