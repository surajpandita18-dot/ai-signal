// S4 part 1: REC 06, Chapter 4 "The Courtroom" (464.1 → 568.0)
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, wordAt as w, Shot, Pop, Headline, Bold, Kicker, SourceTag, Paper, Highlight, Stamp, Door, WebCard, ChapterCard } from '../kit';
import { At, Rise, Drift, Land, Strike, Rule, TypedMono, CourtSVG, Chip, ScrapeHUD, SignPlate } from './S4-lib';
import { Footage, SCRIM, PlaceTag, Print } from './S4-footage';

const SRC_CASE = 'Delhi High Court · CS(COMM) 1028/2024';
const SRC_ORDER = 'Delhi HC order, 24 Jul 2026 · Cyril Amarchand blog';

// ---------- 464.1 Chapter card ----------
const Chapter: React.FC = () => <ChapterCard s={464.1} e={466.8} num="04" title="The Courtroom" />;

// ---------- 466.5 The case (court + Nov 2024) ----------
const CaseOpen: React.FC = () => {
  const t = useT();
  const nov = w('November', 468);
  return (
    <Shot s={466.5} e={470.5} push={0.05} origin="70% 50%" fade={0.2}>
      <Footage file="s4_delhi_aerial.mp4" s={466.45} e={470.6} trim={1} fade={0.25} push={0.1} zoom={1.08} drift={[-40, 0]} grade={{ sat: 0.45, bright: 1.0, contrast: 1.18 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.88) 0%, rgba(14,15,18,0.6) 36%, rgba(14,15,18,0.12) 66%, rgba(14,15,18,0.3) 100%)" />
      <Drift s={466.5} e={470.5} x={[30, -20]}>
        <At x={900} y={250}><div style={{ opacity: 0.9 }}><CourtSVG p={ease(t, 466.6, 469.6, outE)} w={880} /></div></At>
      </Drift>
      <At x={150} y={300} w={760}>
        <Rise at={466.6}><Kicker>New Delhi · High Court</Kicker></Rise>
        <Rise at={466.9}><Headline size={92} style={{ marginTop: 24 }}>The case that matters most for India</Headline></Rise>
        <Pop at={nov} style={{ marginTop: 46 }}>
          <Bold size={84} color={COL.white}>Nov 2024</Bold>
          <Rule p={ease(t, nov, nov + 0.6, outE)} w={330} style={{ marginTop: 14 }} />
        </Pop>
      </At>
      <SourceTag s={nov} e={470.5}>{SRC_CASE}</SourceTag>
      <PlaceTag s={466.7} e={470.5}>NEW DELHI · AERIAL</PlaceTag>
    </Shot>
  );
};

// ---------- 470.1 Case caption: ANI v. OpenAI + claim ----------
const Caption: React.FC = () => {
  const t = useT();
  const ani = w('ANI', 470);
  const sued = w('sued', 472);
  const claim = w('ANI', 474);
  const perm = w('without', 476.5);
  return (
    <Shot s={470.15} e={478.2} push={0.05} origin="40% 45%">
      <Footage file="s4_newspapers_india.mp4" s={470.15} e={478.25} trim={0.5} push={0.06} opacity={0.95} grade={{ sat: 0.42, bright: 0.78 }} scrim={SCRIM.frame} />
      <Drift s={470.15} e={478.2} x={[40, -50]} y={[10, -10]}>
        <Paper w={1080} h={780} rot={-1.2} x={-250} y={10} pad={64}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>IN THE HIGH COURT OF DELHI AT NEW DELHI</div>
          <div style={{ fontFamily: MONO, fontSize: 34, fontWeight: 700, marginTop: 16, color: COL.ink }}>CS(COMM) 1028/2024</div>
          <div style={{ height: 2, background: 'rgba(22,22,26,0.2)', margin: '30px 0 40px' }} />
          <Rise at={ani}><div style={{ fontFamily: SERIF, fontSize: 110, lineHeight: 1 }}>ANI</div></Rise>
          <Rise at={ani + 0.35}><div style={{ fontFamily: SANS, fontSize: 40, color: COL.inkSoft, marginTop: 10 }}>one of India’s biggest news agencies</div></Rise>
          <Pop at={sued}><div style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 64, color: COL.red, margin: '26px 0 14px' }}>sued</div></Pop>
          <Rise at={sued + 0.1}><div style={{ fontFamily: SERIF, fontSize: 110, lineHeight: 1 }}>OpenAI</div></Rise>
        </Paper>
        <At x={1060} y={300}>
          <Land at={claim} rot={2.2} dx={120} dy={0}>
            <div style={{ width: 720, background: COL.white, padding: '44px 50px', boxShadow: '0 30px 70px rgba(0,0,0,0.6)', borderLeft: `12px solid ${COL.red}`, boxSizing: 'border-box' }}>
              <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.red }}>ANI’S CLAIM</div>
              <div style={{ fontFamily: SERIF, fontSize: 60, lineHeight: 1.15, color: COL.ink, marginTop: 18 }}>
                ChatGPT was trained on its reporting <Highlight p={ease(t, perm, perm + 0.6)}>without permission.</Highlight>
              </div>
            </div>
          </Land>
        </At>
      </Drift>
      <SourceTag s={470.15} e={478.2}>{SRC_CASE}</SourceTag>
    </Shot>
  );
};

// ---------- 477.9 The ruling: REFUSED. For now. ----------
const Ruling: React.FC = () => {
  const t = useT();
  const jul = w('July', 477.8);
  const ref = w('refused', 481);
  const now = w('now', 483);
  const dim = ease(t, now, now + 0.6);
  return (
    <Shot s={477.9} e={484.55} push={0.06} origin="50% 40%">
      <Footage file="s4_order_writing.mp4" s={477.9} e={484.6} trim={1} push={0.08} opacity={0.95} grade={{ sat: 0.42, bright: 0.85 }} scrim={SCRIM.frame} />
      <Drift s={477.9} e={484.55} y={[20, -20]} r={[0.4, -0.2]}>
        <Paper w={1240} h={820} rot={0.8} y={30} pad={70} style={{ filter: `saturate(${1 - 0.4 * dim})` }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>
            <span>ORDER · CS(COMM) 1028/2024</span>
            <span style={{ color: COL.ink }}>{t >= jul ? '24 JULY 2026' : ''}</span>
          </div>
          {/* QC fix: on "July" the date lands big in the empty body; the headline waits for "court" */}
          <div style={{ position: 'absolute', left: 70, top: 150, opacity: Math.min(ease(t, jul, jul + 0.25), 1 - ease(t, w('court', 479.5) - 0.15, w('court', 479.5) + 0.2)) }}>
            <Bold size={150} color={COL.ink}>July 2026</Bold>
            <Rule p={ease(t, jul + 0.1, jul + 0.8, outE)} w={560} style={{ marginTop: 14 }} />
            {[88, 76, 92, 64, 82].map((ww, i) => <div key={i} style={{ height: 16, width: 1000 * ww / 100, background: 'rgba(22,22,26,0.12)', borderRadius: 5, marginTop: i ? 30 : 60 }} />)}
          </div>
          <Rise at={w('court', 479.5) - 0.05}><div style={{ fontFamily: SERIF, fontSize: 96, marginTop: 40, lineHeight: 1 }}>The court’s first answer</div></Rise>
          <Rise at={w('first', 480)}>
            <div style={{ fontFamily: SANS, fontSize: 44, marginTop: 44, color: COL.ink, lineHeight: 1.3 }}>
              ANI’s request: an order to stop OpenAI<br /><span style={{ color: COL.inkSoft }}>while the case is heard (interim injunction)</span>
            </div>
          </Rise>
          <div style={{ position: 'absolute', left: 560, top: 470 }}><Stamp at={ref} text="REFUSED" size={110} rot={-9} /></div>
          <div style={{ position: 'absolute', left: 120, top: 640, opacity: ease(t, now, now + 0.4) }}>
            <span style={{ fontFamily: SERIF, fontStyle: 'italic', fontSize: 84, color: COL.red }}>…for now.</span>
          </div>
        </Paper>
      </Drift>
      <SourceTag s={477.9} e={484.55}>{SRC_ORDER}</SourceTag>
    </Shot>
  );
};

// ---------- 484.3 Fair use vs fair dealing ----------
const FairDealing: React.FC = () => {
  const t = useT();
  const fu = w('fair', 485);
  const nar = w('narrower', 486.2);
  const fd = w('fair', 487.1);
  const list = w('list', 488.5);
  const res = w('research', 490);
  const narrowP = ease(t, nar, nar + 0.8, outE);
  const items = ['Private use, including research', 'Criticism or review', 'Reporting current events'];
  return (
    <Shot s={484.3} e={491.75} push={0.04}>
      <Drift s={484.3} e={491.75} x={[0, -60]}>
        <At x={160} y={330} w={760}>
          <Rise at={484.35}><Kicker>United States has</Kicker></Rise>
          <div style={{ position: 'relative', display: 'inline-block', marginTop: 22, opacity: lerp(ease(t, fd, fd + 0.5), 1, 0.4) }}>
            <Bold size={130}>FAIR USE</Bold>
            <Strike p={ease(t, fu + 0.1, fu + 0.5, outE)} thick={12} />
          </div>
          <Pop at={fu + 0.25}><div style={{ fontFamily: SANS, fontSize: 44, color: COL.red, marginTop: 20, fontWeight: 700 }}>India doesn’t.</div></Pop>
        </At>
        <At x={1000} y={290} w={800}>
          <Rise at={nar}><Kicker color={COL.blueSoft}>India has something narrower</Kicker></Rise>
          <div style={{ marginTop: 26, position: 'relative', width: lerp(narrowP, 800, 700), borderLeft: `4px solid ${COL.blueSoft}`, borderRight: `4px solid ${COL.blueSoft}`, padding: '20px 36px', boxSizing: 'border-box', opacity: ease(t, nar, nar + 0.3) }}>
            <div style={{ fontFamily: SERIF, fontSize: 104, lineHeight: 1, opacity: ease(t, fd, fd + 0.35), color: COL.white }}>Fair dealing</div>
            <div style={{ marginTop: 26 }}>
              {items.map((it, i) => (
                <Rise key={i} at={list + i * 0.35}>
                  <div style={{ fontFamily: SANS, fontSize: 40, color: COL.white, padding: '10px 0', display: 'flex', gap: 18 }}>
                    <span style={{ fontFamily: MONO, fontSize: 26, color: COL.grey, marginTop: 10 }}>{['(i)', '(ii)', '(iii)'][i]}</span>
                    {i === 0 ? <span>Private use, including <Highlight p={ease(t, res, res + 0.5)}><span style={{ color: t > res ? COL.ink : COL.white }}>research</span></Highlight></span> : it}
                  </div>
                </Rise>
              ))}
            </div>
          </div>
        </At>
      </Drift>
      <SourceTag s={485} e={491.75}>Copyright Act, 1957 · s.52(1)(a)</SourceTag>
    </Shot>
  );
};

// ---------- 491.5 First look: looked like fair dealing for research ----------
const FirstLook: React.FC = () => {
  const t = useT();
  const cp = w('copying', 493);
  const fd = w('fair', 495.5);
  const clips = [0, 1, 2];
  return (
    <Shot s={491.5} e={497.0} push={0.05} origin="55% 50%">
      <Footage file="s4_courtroom_empty_philadelphia.jpg" still s={491.5} e={497.05} push={0.1} drift={[30, 0]} opacity={0.95} blur={1.5} grade={{ sat: 0.4, bright: 0.72 }} scrim={SCRIM.frame} />
      <Drift s={491.5} e={497} x={[-30, 30]}>
        {clips.map((i) => {
          const p = ease(t, cp + i * 0.12, cp + 1.2 + i * 0.12, outE);
          return (
            <Paper key={i} w={420} h={260} pad={30} rot={-6 + i * 5} x={lerp(p, -760, -470) + i * 26} y={-210 + i * 70} style={{ opacity: 0.55 + 0.45 * ease(t, 491.6, 492.2) }}>
              <div style={{ fontFamily: MONO, fontSize: 22, letterSpacing: 2, color: COL.inkSoft }}>ANI · REPORT</div>
              {[90, 70, 84, 60].map((ww, j) => <div key={j} style={{ height: 12, width: `${ww}%`, background: 'rgba(22,22,26,0.18)', marginTop: 18, borderRadius: 4 }} />)}
            </Paper>
          );
        })}
      </Drift>
      <Paper w={1120} h={470} rot={-0.6} x={190} y={40} pad={70}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>THE JUDGE · ON A FIRST LOOK (PRIMA FACIE)</div>
        <div style={{ fontFamily: SERIF, fontSize: 70, lineHeight: 1.16, marginTop: 30, color: COL.ink }}>
          <Rise at={cp} dy={8}>Copying ANI’s articles to train ChatGPT</Rise>
          <Rise at={495.1} dy={8}>looked like <Highlight p={ease(t, fd, fd + 0.8)}>fair dealing for research.</Highlight></Rise>
        </div>
        <Rise at={495.3}><div style={{ fontFamily: SANS, fontSize: 30, color: COL.inkSoft, marginTop: 30 }}>Paraphrase of the order · s.52(1)(a)(i)</div></Rise>
      </Paper>
      <SourceTag s={491.5} e={497}>{SRC_ORDER}</SourceTag>
    </Shot>
  );
};

// ---------- 496.8 Re-hook: "the line every Indian creator should hear" (punch-in, desaturate) ----------
const TheLine: React.FC = () => {
  const t = useT();
  const line = w('line', 497.5);
  const lit = ease(t, line, line + 0.5);
  const rows = [92, 84, 96, 70, 88, 94, 64, 86];
  const target = 4;
  return (
    <Shot s={496.78} e={499.45} fade={0} push={0.05} origin="40% 58%">
      <AbsoluteFill style={{ background: COL.bg }} />
      <AbsoluteFill style={{ transform: 'scale(1.12)', filter: 'grayscale(0.85) contrast(1.1)' }}>
        <Paper w={1300} h={1000} rot={-0.6} y={40} pad={90}>
          <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft, marginBottom: 30 }}>ORDER · 24.07.2026 · CONTINUED</div>
          {rows.map((ww, i) => (
            <div key={i} style={{ position: 'relative', height: 26, width: `${ww}%`, background: i === target ? `rgba(22,22,26,${lerp(lit, 0.2, 0.75)})` : `rgba(22,22,26,${lerp(lit, 0.18, 0.07)})`, marginBottom: 52, borderRadius: 4 }}>
              {i === target && <div style={{ position: 'absolute', left: -48, top: -18, width: 14, height: 62, borderLeft: `6px solid ${COL.red}`, borderTop: `6px solid ${COL.red}`, borderBottom: `6px solid ${COL.red}`, opacity: lit }} />}
            </div>
          ))}
        </Paper>
      </AbsoluteFill>
      <At x={0} y={860} w={1920} style={{ textAlign: 'center' }}>
        <Rise at={w('every', 497.7)}><div style={{ display: 'inline-block', background: 'rgba(14,15,18,0.88)', padding: '18px 40px' }}><Headline size={72}>The line every <span style={{ color: COL.red }}>Indian creator</span> should hear.</Headline></div></Rise>
      </At>
    </Shot>
  );
};

// ---------- 499.3 Robots.txt: crawlers, footer opens, ANI hadn't ----------
const Robots: React.FC = () => {
  const t = useT();
  const crawl = w('crawlers', 504);
  const tiny = w('tiny', 505.6);
  const rb = w('robots', 507.4);
  const hadnt = w('ANI', 509);
  const open = ease(t, tiny, tiny + 0.9, outE);
  const ph2 = ease(t, tiny - 0.3, tiny + 0.5, outE); // phase 2: headline out, site rises
  const killP = ease(t, hadnt, hadnt + 0.5, outE);
  const dots = Array.from({ length: 14 }).map((_, i) => {
    const ph = ((t - 500.2) * 0.55 + i / 14) % 1;
    return { x: lerp(ph, 140, 980), y: 420 + ((i * 53) % 260), o: t > 500.2 ? Math.sin(Math.PI * Math.max(0, Math.min(1, ph))) : 0 };
  });
  return (
    <Shot s={499.28} e={510.95} push={0.03}>
      {/* phase 1: real switch lights (crawler traffic) under the crawler dots */}
      <AbsoluteFill style={{ opacity: 1 - ph2 }}>
        <Footage file="s4_crawler_cables.mp4" s={499.28} e={tiny + 0.6} trim={0.5} push={0.08} drift={[-60, 0]} grade={{ sat: 0.3, bright: 0.95, contrast: 1.2 }} scrim="linear-gradient(90deg, rgba(14,15,18,0.9) 0%, rgba(14,15,18,0.62) 40%, rgba(14,15,18,0.15) 75%, rgba(14,15,18,0.35) 100%)" />
        <At x={150} y={200} w={1000}>
          <Rise at={499.4}><Kicker color={COL.red}>The court noted</Kicker></Rise>
          <Rise at={500.0}><Headline size={76} style={{ marginTop: 18 }}>ANI could have told AI crawlers to <span style={{ fontStyle: 'italic' }}>stay out.</span></Headline></Rise>
        </At>
        {dots.map((d, i) => <div key={i} style={{ position: 'absolute', left: d.x, top: d.y, width: 16, height: 16, borderRadius: 8, background: COL.blue, opacity: d.o * 0.9, boxShadow: `0 0 16px ${COL.blue}` }} />)}
        <At x={170} y={760}><Pop at={crawl}><Chip color={COL.blueSoft}>AI crawlers →</Chip></Pop></At>
      </AbsoluteFill>
      {/* generic news website (no brand); rises and opens its footer */}
      <At x={1020} y={lerp(ph2, 420, 170)}>
        <div style={{ width: 760, background: COL.bg2, border: `2px solid ${COL.line}`, borderRadius: 16, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.5)' }}>
          <div style={{ display: 'flex', gap: 10, padding: 20, borderBottom: `2px solid ${COL.line}` }}>{[0, 1, 2].map((i) => <div key={i} style={{ width: 14, height: 14, borderRadius: 7, background: '#3A3D45' }} />)}<div style={{ marginLeft: 20, fontFamily: MONO, fontSize: 22, color: COL.grey }}>a news website</div></div>
          <div style={{ padding: 34 }}>
            <div style={{ height: 30, width: '70%', background: '#3A3D45', borderRadius: 6 }} />
            {[96, 88, 92, 74, 90, 82].map((ww, i) => <div key={i} style={{ height: 14, width: `${ww}%`, background: '#2C2F37', borderRadius: 5, marginTop: 22 }} />)}
          </div>
          <div style={{ padding: '20px 34px', borderTop: `2px solid ${COL.line}`, display: 'flex', gap: 30, fontFamily: MONO, fontSize: 22, color: COL.grey }}><span>About</span><span>Contact</span><span>Privacy</span><span style={{ color: open > 0.1 ? COL.white : COL.grey, borderBottom: open > 0.1 ? `2px solid ${COL.blueSoft}` : 'none' }}>/robots.txt</span></div>
          <div style={{ height: open * 300, overflow: 'hidden', background: '#0B0C0F', borderTop: `2px solid ${COL.line}` }}>
            <div style={{ padding: '30px 40px' }}>
              <div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, marginBottom: 14 }}># the opt-out, if a site uses it:</div>
              <div style={{ position: 'relative', display: 'inline-block', opacity: lerp(killP, 1, 0.4) }}>
                <TypedMono text={'User-agent: GPTBot\nDisallow: /'} t0={rb + 0.1} cps={18} size={46} caret={t < hadnt} />
                {killP > 0 && <><Strike p={killP} top="22%" thick={7} /><Strike p={ease(t, hadnt + 0.15, hadnt + 0.6, outE)} top="70%" thick={7} /></>}
              </div>
            </div>
          </div>
        </div>
      </At>
      {/* phase 2 left column */}
      <At x={160} y={330} w={800}>
        <Rise at={tiny}><div style={{ fontFamily: SANS, fontSize: 48, color: COL.white }}>A tiny file on a website, called</div></Rise>
        <div style={{ opacity: ease(t, rb, rb + 0.3), marginTop: 24 }}>
          <div style={{ fontFamily: MONO, fontSize: 104, color: COL.white, fontWeight: 700 }}>robots.txt</div>
          <Rule p={ease(t, rb, rb + 0.7, outE)} w={640} color={COL.blueSoft} style={{ marginTop: 6 }} />
        </div>
        <Pop at={hadnt} style={{ marginTop: 80 }}><Headline size={130} color={COL.red}>ANI hadn’t.</Headline></Pop>
      </At>
      <SourceTag s={499.28} e={510.95}>{SRC_ORDER}</SourceTag>
    </Shot>
  );
};
// ---------- 510.7 One reason among several + OpenAI had already blocked ANI ----------
const Several: React.FC = () => {
  const t = useT();
  const one = w('one', 510.9);
  const oa = w('OpenAI', 512.5);
  const bl = w('blocked', 516);
  const but = w('But', 518.5);
  const fadeAll = ease(t, but - 0.1, but + 0.5);
  const rows = [86, 72, 90, 64];
  return (
    <Shot s={510.7} e={520.5} push={0.05} origin="50% 50%">
      <AbsoluteFill style={{ opacity: 1 - 0.93 * fadeAll, filter: `blur(${6 * fadeAll}px)`, transform: `scale(${1 - 0.04 * fadeAll})` }}>
        <Drift s={510.7} e={520.5} x={[20, -40]}>
          <Paper w={900} h={720} rot={-1.6} x={-470} y={20} pad={60}>
            <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>WHY NO ORDER TO STOP · REASONS</div>
            <div style={{ marginTop: 34 }}>
              {rows.map((ww, i) => (
                <Rise key={i} at={one + 0.12 * i} dy={6}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 20, marginBottom: 32 }}>
                    <span style={{ fontFamily: MONO, fontSize: 26, color: COL.inkSoft }}>—</span>
                    {i === 2 ? <div style={{ fontFamily: SANS, fontSize: 40, fontWeight: 700, color: COL.ink }}><Highlight p={ease(t, one + 0.5, one + 1.1)}>No crawler opt-out used</Highlight></div>
                      : <div style={{ height: 18, width: ww * 6, background: 'rgba(22,22,26,0.16)', borderRadius: 5 }} />}
                  </div>
                </Rise>
              ))}
            </div>
            <Pop at={w('several', 511.8)}><div style={{ fontFamily: SERIF, fontSize: 62, fontStyle: 'italic', color: COL.red, marginTop: 20 }}>one reason among several</div></Pop>
          </Paper>
        </Drift>
        <Drift s={510.7} e={520.5} x={[-10, 30]}>
          {/* QC fix: card pulled in from the right edge so the global vignette no longer greys out the key claim */}
          <At x={880} y={250}>
            <Land at={oa} rot={1.6} dx={160} dy={0}>
              <div style={{ width: 760, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, padding: '50px 54px', boxSizing: 'border-box', boxShadow: '0 30px 80px rgba(0,0,0,0.6)', position: 'relative' }}>
                <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>OPENAI TO THE COURT · 2024</div>
                <div style={{ fontFamily: SERIF, fontSize: 62, lineHeight: 1.15, color: COL.ink, marginTop: 22 }}>ANI’s site was already blocked from OpenAI’s crawlers.</div>
                <div style={{ fontFamily: MONO, fontSize: 26, color: COL.inkSoft, marginTop: 24 }}>blocklisted since Oct 2024</div>
                <div style={{ position: 'absolute', right: 30, bottom: -120 }}><Stamp at={bl} text="BLOCKED" size={76} rot={-7} /></div>
              </div>
            </Land>
          </At>
        </Drift>
      </AbsoluteFill>
      <Footage file="s4_hallway_dark.mp4" s={but - 0.15} e={520.55} trim={1} fade={0.5} fadeOut={0.3} push={0.12} zoom={1.3} offset={[0, 230]} grade={{ sat: 0.35, bright: 1.25, contrast: 1.15 }} scrim={SCRIM.frame} />
      <At x={0} y={470} w={1920} style={{ textAlign: 'center' }}>
        <Rise at={w('think', 518.6)}><Headline size={84} italic>But think about what it means.</Headline></Rise>
      </At>
      <SourceTag s={510.7} e={519.6}>{SRC_ORDER}</SourceTag>
    </Shot>
  );
};

// ---------- 520.3 The door was open. Nobody put up a sign. (silence beat) ----------
const DoorBeat: React.FC = () => {
  const t = useT();
  const nb = w('Nobody', 521.4);
  return (
    <Shot s={520.2} e={523.2} push={0.05} origin="40% 55%" fade={0.3}>
      <At x={640} y={300}><Rise at={nb - 0.1}><SignPlate w={400} h={230} fill={0} /></Rise></At>
      <At x={640} y={550} w={420}><Rise at={nb + 0.3}><div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.paper2 }}>(NO SIGN)</div></Rise></At>
      <At x={1200} y={330} w={680}>
        <Rise at={520.3}><Headline size={80}>The door was open.</Headline></Rise>
        <Rise at={nb}><Headline size={80} italic color="#BFC3CA" style={{ marginTop: 30, textShadow: '0 2px 18px rgba(0,0,0,0.7)' }}>Nobody put up a sign.</Headline></Rise>
      </At>
    </Shot>
  );
};

/** One continuous take under DoorBeat + Silence: the door swings open, then the empty, dusty room holds through the silence. */
const DoorRoom: React.FC = () => {
  const t = useT();
  const sil = ease(t, 522.8, 523.4);
  return (
    <>
      <Footage file="s4_door_opens.mp4" s={520.2} e={526.5} trim={1.0} fade={0.3} fadeOut={0.1} push={0.1} origin="35% 50%"
        opacity={(tt) => lerp(ease(tt, 522.8, 523.4), 0.95, 0.6)} grade={{ sat: 0.42, bright: 0.7, contrast: 1.15 }} />
      <AbsoluteFill style={{ background: SCRIM.right, opacity: 1 - sil }} />
      <AbsoluteFill style={{ background: 'linear-gradient(90deg, rgba(14,15,18,0.9) 0%, rgba(14,15,18,0.55) 45%, rgba(14,15,18,0.75) 100%)', opacity: t > 522.7 && t < 526.6 ? sil : 0 }} />
    </>
  );
};

// ---------- 523.0 Silence looks like yes ----------
const Silence: React.FC = () => {
  const t = useT();
  const sil = w('silence', 523.8);
  const yes = w('yes', 525.5);
  const lineP = ease(t, 523.1, yes, (x) => x);
  const tickP = ease(t, yes, yes + 0.4, outE);
  return (
    <Shot s={523.0} e={526.7} push={0.05}>
      <At x={160} y={230}><Rise at={523.05}><Kicker>On the internet</Kicker></Rise></At>
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        <line x1={160} y1={640} x2={160 + 1440 * lineP} y2={640} stroke={COL.grey} strokeWidth={4} />
        <path d="M1600 640 L1640 680 L1740 560" fill="none" stroke={COL.green} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - tickP} />
      </svg>
      <At x={160} y={360}><Rise at={sil}><Headline size={170} italic color={COL.grey}>silence</Headline></Rise></At>
      <At x={160} y={700} w={1400}><Rise at={w('starting', 524.4)}><div style={{ fontFamily: SANS, fontSize: 48, color: COL.white }}>is starting to look a lot like</div></Rise></At>
      <At x={1180} y={360}><Pop at={yes}><Headline size={170}>yes.</Headline></Pop></At>
    </Shot>
  );
};

// ---------- 526.5 Re-hook "Here's the twist" (inverted paper flash, punch-in) ----------
const Twist: React.FC = () => {
  const t = useT();
  return (
    <Shot s={526.45} e={527.5} fade={0} push={0.06}>
      <AbsoluteFill style={{ background: COL.paper, alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ transform: `scale(${lerp(ease(t, 526.45, 526.7, outE), 1.15, 1)})`, textAlign: 'center' }}>
          <Kicker color={COL.red} style={{ fontSize: 28, letterSpacing: 8 }}>The twist</Kicker>
          <Headline size={150} color={COL.ink} style={{ marginTop: 16 }}>Here’s the twist.</Headline>
        </div>
      </AbsoluteFill>
    </Shot>
  );
};

// ---------- 527.4 Government paper: DPIIT committee, Dec 2025, proposed a deal ----------
const GovPaper: React.FC = () => {
  const t = useT();
  const gov = w('government', 527.8);
  const idea = w('different', 531.2);
  const dec = 532.58; // "December" (transcript misheard the year)
  const com = w('committee', 534);
  const dept = w('department', 536.4);
  const deal = w('deal', 538.5);
  return (
    <Shot s={527.45} e={539.5} push={0.05} origin="45% 50%" fade={0.12}>
      <Footage file="s4_udyog_bhawan.jpg" still s={527.45} e={539.55} fade={0.12} zoom={1.25} offset={[1000, -40]} drift={[-80, 0]} push={0.06} opacity={0.95} grade={{ sat: 0.4, bright: 0.72 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,1) 0%, rgba(14,15,18,0.9) 45%, rgba(14,15,18,0.35) 75%, rgba(14,15,18,0.5) 100%)" />
      <Drift s={527.4} e={539.5} x={[60, -60]} y={[30, -10]} r={[1.5, -0.5]}>
        <Land at={527.4} dy={300} from={1} style={{ position: 'absolute', inset: 0 }}>
          <Paper w={1140} h={880} rot={-1} x={-230} y={20} pad={72}>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>
              <span>GOVERNMENT OF INDIA</span><span>{t >= dec ? '8 DEC 2025' : ''}</span>
            </div>
            <Rise at={gov}><div style={{ fontFamily: MONO, fontSize: 30, letterSpacing: 4, color: COL.ink, marginTop: 40 }}>WORKING PAPER</div></Rise>
            <Rise at={idea}><div style={{ fontFamily: SERIF, fontSize: 96, lineHeight: 1.02, marginTop: 20, color: COL.ink }}>A very different idea</div></Rise>
            <div style={{ height: 2, background: 'rgba(22,22,26,0.2)', margin: '40px 0' }} />
            <Rise at={com}><div style={{ fontFamily: SANS, fontSize: 44, color: COL.ink }}>A committee set up by <b>DPIIT</b></div></Rise>
            <Rise at={dept}><div style={{ fontFamily: SANS, fontSize: 36, color: COL.inkSoft, marginTop: 14 }}>the department that handles copyright</div></Rise>
            <Rise at={w('proposed', 538)}><div style={{ fontFamily: SERIF, fontSize: 72, color: COL.ink, marginTop: 44 }}>Proposed: a deal.</div></Rise>
            <div style={{ position: 'absolute', right: 70, bottom: 150 }}><Stamp at={deal} text="PROPOSAL" color={COL.blue} size={80} rot={-8} /></div>
            {/* placeholder lines while we wait for the idea */}
            <div style={{ opacity: 1 - ease(t, idea, idea + 0.4) }}>
              {[80, 64, 72].map((ww, i) => <div key={i} style={{ height: 16, width: `${ww}%`, background: 'rgba(22,22,26,0.12)', borderRadius: 5, marginTop: i ? 26 : -20 }} />)}
            </div>
          </Paper>
        </Land>
      </Drift>
      {/* QC fix: bigger side caption + a "floated…" beat to carry the 2 s pause before "different" */}
      <At x={1360} y={260} w={500} style={{ opacity: 1 - ease(t, com - 0.2, com + 0.3) }}>
        <Rise at={gov + 0.2}><div style={{ fontFamily: SERIF, fontSize: 84, fontStyle: 'italic', color: COL.white, lineHeight: 1.05 }}>India’s own government</div></Rise>
        <Rise at={w('floated', 528.6)}><div style={{ fontFamily: SANS, fontSize: 44, color: COL.grey, marginTop: 30 }}>had floated<span style={{ opacity: ease(t, 529.4, 529.8) }}>.</span><span style={{ opacity: ease(t, 529.9, 530.3) }}>.</span><span style={{ opacity: ease(t, 530.4, 530.8) }}>.</span></div></Rise>
      </At>
      <SourceTag s={527.6} e={539.5}>DPIIT working paper, 8 Dec 2025 · Business Standard</SourceTag>
      <PlaceTag s={528} e={539.5}>UDYOG BHAWAN, NEW DELHI<br />MINISTRY OF COMMERCE &amp; INDUSTRY<br />PHOTO: PINAKPANI · CC BY-SA 4.0</PlaceTag>
    </Shot>
  );
};

// ---------- 539.3 The deal: train freely, pay royalties into a pool ----------
const Deal: React.FC = () => {
  const t = useT();
  const any = w('any', 541);
  const ask = w('without', 542.4);
  const roy = w('royalties', 545);
  const pool = w('pool', 546);
  const cr = w('creators', 546.3);
  const prop = w('proposal', 548);
  const flowA = ease(t, 540.6, 541.8, outE);
  const flowB = ease(t, roy - 0.1, cr + 0.2, outE);
  const coins = Array.from({ length: 8 }).map((_, i) => {
    const ph = ((t - roy) * 0.7 + i / 8) % 1;
    return t > roy ? ph : -1;
  });
  const box = (label: string, sub: string, color: string, at: number) => (
    <Rise at={at}>
      <div style={{ width: 440, padding: '34px 30px', border: `3px solid ${color}`, borderRadius: 16, background: 'rgba(22,24,29,0.9)', textAlign: 'center' }}>
        <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 46, color: COL.white }}>{label}</div>
        {sub && <div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, marginTop: 12, letterSpacing: 2 }}>{sub}</div>}
      </div>
    </Rise>
  );
  return (
    <Shot s={539.25} e={548.8} push={0.04}>
      <At x={160} y={120}><Rise at={539.3}><Kicker color={COL.blueSoft}>The proposed deal</Kicker></Rise></At>
      <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
        <line x1={620} y1={350} x2={620 + 680 * flowA} y2={350} stroke={COL.blue} strokeWidth={6} />
        <polygon points="1300,350 1278,338 1278,362" fill={COL.blue} opacity={flowA > 0.98 ? 1 : 0} />
        <line x1={400} y1={420} x2={400} y2={420 + 230 * flowB} stroke={COL.green} strokeWidth={6} />
        <line x1={620} y1={720} x2={620 + 680 * ease(t, pool, cr + 0.4, outE)} y2={720} stroke={COL.green} strokeWidth={6} />
        {coins.map((ph, i) => ph >= 0 && <circle key={i} cx={ph < 0.5 ? 400 : 620 + (ph - 0.5) * 2 * 680} cy={ph < 0.5 ? 420 + ph * 2 * 300 : 720} r={10} fill={COL.green} opacity={0.85} />)}
      </svg>
      {/* QC fix: the diagram's empty slots are drawn up front, so the first second is not a lone box */}
      {[[180, 260], [1300, 260], [180, 640], [1300, 640]].map(([x, y], i) => (
        <At key={'slot' + i} x={x} y={y}><div style={{ width: 440, height: i === 1 || i === 2 ? 162 : 126, border: `3px dashed rgba(237,232,221,${0.28 * ease(t, 539.3 + i * 0.12, 539.8 + i * 0.12)})`, borderRadius: 16, boxSizing: 'border-box' }} /></At>
      ))}
      <At x={180} y={260}>{box('AI companies', '', COL.white, 539.4)}</At>
      <At x={1300} y={260}>{box('Any work', 'accessed legally', COL.blueSoft, any)}</At>
      <At x={680} y={250} w={600} style={{ textAlign: 'center' }}><Rise at={540.7}><div style={{ fontFamily: SANS, fontSize: 40, color: COL.white, fontWeight: 700 }}>train on</div></Rise></At>
      <At x={660} y={390} w={640} style={{ textAlign: 'center' }}><Pop at={ask}><Chip color={COL.red} size={30}>without asking first</Chip></Pop></At>
      <At x={180} y={640}>{box('Royalty pool', 'paid by AI companies', COL.green, pool - 0.15)}</At>
      <At x={1300} y={640}>{box('Creators', '', COL.green, cr)}</At>
      <At x={680} y={620} w={600} style={{ textAlign: 'center' }}><Rise at={roy}><div style={{ fontFamily: SANS, fontSize: 40, color: COL.green, fontWeight: 700 }}>pay royalties</div></Rise></At>
      <At x={620} y={860}><Stamp at={prop} text="STILL ONLY A PROPOSAL" size={60} rot={-4} color={COL.red} /></At>
      <SourceTag s={539.25} e={548.8}>DPIIT working paper, 8 Dec 2025 · Business Standard</SourceTag>
    </Shot>
  );
};

// ---------- 548.5 Split screen: PAY CREATORS vs FAIR DEALING ----------
const Split: React.FC = () => {
  const t = useT();
  const pay = w('pay', 550);
  const fd = w('fair', 552);
  const wipe = ease(t, 548.55, 549.1, outE);
  return (
    <Shot s={548.55} e={553.8} push={0.03} fade={0.25}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: 960 * wipe, height: 1080, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})` }} />
      <div style={{ position: 'absolute', left: 958, top: 140, width: 4, height: 800 * ease(t, 548.8, 549.6), background: COL.red }} />
      <At x={120} y={380} w={760}>
        <Rise at={w('government', 549)}><div style={{ fontFamily: MONO, fontSize: 26, letterSpacing: 4, color: COL.inkSoft }}>A GOVERNMENT COMMITTEE SAYS</div></Rise>
        <Pop at={pay}><Bold size={120} color={COL.ink} style={{ marginTop: 30 }}>PAY<br />CREATORS</Bold></Pop>
        <Rise at={pay + 0.4}><div style={{ fontFamily: MONO, fontSize: 24, color: COL.inkSoft, marginTop: 30 }}>DPIIT working paper · Dec 2025</div></Rise>
      </At>
      <At x={1060} y={380} w={760}>
        <Rise at={w('court', 551)}><div style={{ fontFamily: MONO, fontSize: 26, letterSpacing: 4, color: COL.grey }}>THE COURT, SO FAR, SAYS</div></Rise>
        <Pop at={fd}><Headline size={140} style={{ marginTop: 22 }}>Fair<br />dealing</Headline></Pop>
        <Rise at={fd + 0.3}><div style={{ fontFamily: MONO, fontSize: 24, color: COL.grey, marginTop: 30 }}>Delhi HC · Jul 2026</div></Rise>
      </At>
      <SourceTag s={549.2} e={553.8}>DPIIT, Dec 2025 · Delhi HC, 24 Jul 2026</SourceTag>
    </Shot>
  );
};

// ---------- 553.6 ANI has appealed ----------
const Appeal: React.FC = () => {
  const t = useT();
  const ap = w('appealed', 553.8);
  const on = w('goes', 554.7);
  return (
    <Shot s={553.55} e={555.8} push={0.06} origin="45% 45%">
      <Footage file="s4_newspapers_india.mp4" s={553.55} e={555.85} trim={6} fade={0.2} push={0.08} opacity={0.95} grade={{ sat: 0.42, bright: 0.78 }} scrim={SCRIM.frame} />
      <Paper w={1080} h={700} rot={-1.2} x={-160} y={20} pad={64}>
        <div style={{ fontFamily: MONO, fontSize: 24, letterSpacing: 3, color: COL.inkSoft }}>IN THE HIGH COURT OF DELHI · DIVISION BENCH</div>
        <div style={{ fontFamily: MONO, fontSize: 34, fontWeight: 700, marginTop: 16 }}>ANI v. OpenAI · appeal</div>
        <div style={{ height: 2, background: 'rgba(22,22,26,0.2)', margin: '30px 0 40px' }} />
        <div style={{ fontFamily: SERIF, fontSize: 96, lineHeight: 1 }}>ANI has appealed.</div>
        <Rise at={on}><div style={{ fontFamily: SERIF, fontSize: 64, fontStyle: 'italic', color: COL.inkSoft, marginTop: 34 }}>The case goes on →</div></Rise>
      </Paper>
      <At x={1180} y={600}><Stamp at={ap} text="APPEALED" size={90} rot={-10} /></At>
      <SourceTag s={553.55} e={555.8}>MediaNama, Sept 2026</SourceTag>
    </Shot>
  );
};

// ---------- 555.5 NYT v. OpenAI since 2023: no ruling ----------
const NYT: React.FC = () => {
  const t = useT();
  const since = w('since', 558);
  const no = w('no', 559.5);
  const years = [2023, 2024, 2025, 2026];
  const barP = ease(t, since, since + 1.0, outE);
  const blink = Math.floor(t * 2) % 2 === 0;
  return (
    <Shot s={555.5} e={561.6} push={0.05}>
      <Footage file="s4_sdny_moynihan_courthouse.jpg" still s={555.5} e={561.65} objPos="50% 28%" push={0.1} drift={[0, 40]} opacity={0.95} grade={{ sat: 0.35, bright: 0.72, contrast: 1.18 }}
        scrim="linear-gradient(90deg, rgba(14,15,18,0.92) 0%, rgba(14,15,18,0.78) 50%, rgba(14,15,18,0.42) 100%)" />
      <At x={160} y={170} w={1600}>
        <Rise at={555.55}><Kicker>Meanwhile, in America</Kicker></Rise>
        <Rise at={w('New', 556.4)}><Headline size={110} style={{ marginTop: 20 }}>The New York Times <span style={{ fontStyle: 'italic', color: COL.grey }}>v.</span> OpenAI</Headline></Rise>
        <Rise at={w('fighting', 557.3)}><div style={{ fontFamily: MONO, fontSize: 28, color: '#C4C8CF', marginTop: 22, letterSpacing: 2 }}>FILED 27 DEC 2023 · FEDERAL COURT, NEW YORK</div></Rise>
      </At>
      <At x={160} y={560} w={1600}>
        <div style={{ position: 'relative', height: 120 }}>
          <div style={{ position: 'absolute', top: 30, left: 0, width: 1500, height: 4, background: '#3A3D45' }} />
          <div style={{ position: 'absolute', top: 26, left: 0, width: 1500 * barP, height: 12, background: COL.red, borderRadius: 6 }} />
          {years.map((y, i) => (
            <div key={y} style={{ position: 'absolute', left: i * 500 - 10, top: 0, opacity: barP * 4 > i ? 1 : 0.3 }}>
              <div style={{ width: 20, height: 20, borderRadius: 10, background: barP * 3 >= i ? COL.red : '#3A3D45', marginTop: 22 }} />
              <div style={{ fontFamily: MONO, fontSize: 30, color: COL.white, marginTop: 18, marginLeft: -20 }}>{y}</div>
            </div>
          ))}
        </div>
      </At>
      <At x={160} y={780}>
        <Rise at={no - 0.2}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 28 }}>
            <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 48, color: COL.white }}>Ruling on fair use:</div>
            <div style={{ width: 460, height: 80, border: `3px dashed ${COL.grey}`, borderRadius: 10, display: 'flex', alignItems: 'center', padding: '0 24px', boxSizing: 'border-box', fontFamily: MONO, fontSize: 36, color: COL.grey }}>
              <span style={{ opacity: blink ? 1 : 0, color: COL.blueSoft }}>▍</span>&nbsp;none yet
            </div>
          </div>
        </Rise>
      </At>
      <SourceTag s={555.5} e={561.6}>NYT v. OpenAI, filed 27 Dec 2023 · ABA Journal</SourceTag>
      <PlaceTag s={556} e={561.6}>S.D.N.Y. COURTHOUSE, 500 PEARL ST, NEW YORK<br />PHOTO: AJAY_SURESH · CC BY 4.0</PlaceTag>
    </Shot>
  );
};

// ---------- 561.4 The rules are being written: four cities ----------
const Cities: React.FC = () => {
  const t = useT();
  const cards = [
    { city: 'San Francisco', at: w('San', 563.8), cas: 'Bartz v. Anthropic · Kadrey v. Meta', date: 'Jun 2025', img: 's4_sf_federal_courthouse.jpg', pos: '55% 35%', cr: 'Federal courthouse · Marincyclist, CC BY-SA 4.0' },
    { city: 'Philadelphia', at: w('Philadelphia', 564.5), cas: 'Thomson Reuters v. Ross', date: '3rd Circuit · Sept 2026', img: 's4_courtroom_empty_philadelphia.jpg', pos: '50% 60%', cr: 'Byrne Courthouse · C. M. Highsmith / LOC' },
    { city: 'Munich', at: w('Munich', 565.5), cas: 'GEMA v. OpenAI', date: 'Nov 2025', img: 's4_munich_justizpalast.jpg', pos: '62% 55%', cr: 'Justizpalast · M. Falbisoner, CC BY-SA 3.0' },
    { city: 'Delhi', at: w('Delhi', 566), cas: 'ANI v. OpenAI', date: 'Jul 2026 · appeal', img: 's4_delhi_aerial.mp4', pos: '50% 50%', cr: 'New Delhi, aerial · Pexels' },
  ];
  const dl = w('Delhi', 566);
  return (
    <Shot s={561.38} e={568.1} push={0.06} origin="50% 60%">
      {/* the last city is home: the room fills with Delhi as its card lands */}
      <Footage file="s4_delhi_aerial.mp4" s={dl - 0.3} e={568.15} trim={9} fade={0.6} fadeOut={0.25} push={0.08} opacity={0.6} grade={{ sat: 0.38, bright: 0.6 }} scrim={SCRIM.even} />
      <At x={160} y={140} w={1600}>
        <Rise at={561.4}><Headline size={96}>The rules are being written <span style={{ fontStyle: 'italic', color: COL.blueSoft }}>right now.</span></Headline></Rise>
      </At>
      {cards.map((c, i) => (
        <At key={'ph' + i} x={160 + i * 405} y={370}><div style={{ width: 375, height: 580, border: `3px dashed rgba(237,232,221,${0.3 * ease(t, 561.6 + i * 0.25, 562.2 + i * 0.25)})`, borderRadius: 4, boxSizing: 'border-box' }} /></At>
      ))}
      {cards.map((c, i) => {
        const wr = ease(t, c.at + 0.2, c.at + 2.2);
        return (
          <At key={c.city} x={160 + i * 405} y={370}>
            <Land at={c.at} rot={[-1.5, 1, -0.6, 1.4][i]} dy={60}>
              <div style={{ width: 375, height: 580, background: `linear-gradient(180deg, ${COL.paper}, ${COL.paper2})`, boxShadow: '0 30px 70px rgba(0,0,0,0.55)', padding: '16px 16px 30px', boxSizing: 'border-box', borderTop: i === 3 ? `10px solid ${COL.red}` : 'none' }}>
                <Print file={c.img} w={343} h={200} objPos={c.pos} still={i !== 3} s={c.at} e={568.2} trim={4} />
                <div style={{ fontFamily: MONO, fontSize: 14, color: COL.inkSoft, marginTop: 8, letterSpacing: 0.5 }}>{c.cr}</div>
                <div style={{ padding: '0 18px' }}>
                <div style={{ fontFamily: SERIF, fontSize: 58, lineHeight: 1, color: COL.ink, marginTop: 18 }}>{c.city}</div>
                <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 28, color: COL.ink, marginTop: 22, lineHeight: 1.2 }}>{c.cas}</div>
                <div style={{ fontFamily: MONO, fontSize: 22, color: COL.inkSoft, marginTop: 14 }}>{c.date}</div>
                {[90, 76].map((ww, j) => <div key={j} style={{ height: 10, width: `${ww * Math.max(0, Math.min(1, wr * 2 - j))}%`, background: 'rgba(22,22,26,0.28)', borderRadius: 4, marginTop: j ? 18 : 26 }} />)}
                </div>
              </div>
            </Land>
          </At>
        );
      })}
      <SourceTag s={563.9} e={568.1}>N.D. Cal. 2025 · IPWatchdog, Sept 2026 · GEMA, Nov 2025 · Delhi HC</SourceTag>
    </Shot>
  );
};

export const S4Court: React.FC = () => (
  <>
    <CaseOpen /><Caption /><Ruling /><FairDealing /><FirstLook /><TheLine /><Robots /><Several /><DoorRoom /><DoorBeat /><Silence /><Twist /><GovPaper /><Deal /><Split /><Appeal /><NYT /><Cities />
    <ScrapeHUD s={470.2} e={496.8} freeze={wordAt_refused()} />
    <Chapter />
  </>
);
function wordAt_refused() { return w('refused', 481); }
