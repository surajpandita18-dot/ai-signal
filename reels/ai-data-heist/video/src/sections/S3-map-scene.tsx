// S3 · Problem one, part 2: Europe/UK have a form to say no; India does not. (370.95 → 388.05)
import React from 'react';
import { AbsoluteFill, Easing, interpolate } from 'remotion';
import { COL, SERIF, SANS, MONO, useT, ease, outE, lerp, Shot, Pop, Stamp, SourceTag, Highlight, wordAt } from '../kit';
import { DOTS, proj } from './S3-map';
import { CheckIcon, Mono, Serif, paperStyle, clampOpt } from './S3-ui';
import { Footage, PlaceTag } from './S3-footage';

const S = 370.95, E = 388.05;
const fly = Easing.bezier(0.65, 0, 0.25, 1);

const mix = (a: string, b: string, p: number) => {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  return `rgb(${pa.map((v, i) => Math.round(v + (pb[i] - v) * p)).join(',')})`;
};

const cam = (t: number) => {
  const [ex, ey] = proj(17, 51.5);
  const [ix, iy] = proj(79, 22.5);
  const [jx, jy] = proj(88, 22.5);
  if (t < 377.85) {
    const p = interpolate(t, [S, 377.85], [0, 1], clampOpt);
    return { cx: ex + 20 * p, cy: ey, z: lerp(p, 1.12, 1.24) };
  }
  if (t < 380.0) {
    const p = ease(t, 377.85, 380.0, fly);
    return { cx: lerp(p, ex + 20, ix), cy: lerp(p, ey, iy), z: lerp(p, 1.24, 1.3) - 0.6 * Math.sin(Math.PI * p) };
  }
  const p = interpolate(t, [380.0, 384.0], [0, 1], clampOpt);
  const q = ease(t, 383.9, 384.8, outE);
  return { cx: lerp(q, ix, jx + 140), cy: lerp(q, iy, jy), z: lerp(p, 1.3, 1.42) + 0.05 * q };
};

export const MapScene: React.FC = () => {
  const t = useT();
  if (t < S - 0.05 || t > E + 0.05) return null;
  const { cx, cy, z } = cam(t);
  const sx = (wx: number) => (wx - cx) * z + 960;
  const sy = (wy: number) => (wy - cy) * z + 540;
  const ptS = (lon: number, lat: number) => { const [x, y] = proj(lon, lat); return [sx(x), sy(y)]; };

  const tEU = wordAt('europe', 371) ; // 371.59
  const tUK = wordAt('uk', 371.5); // 372.29
  const tIN = wordAt('india', 377.8); // 378.11
  const dim = 1 - 0.55 * ease(t, 384.0, 384.6);
  const R = 6.4;
  const dots = DOTS.map((d, i) => {
    const X = sx(d.x), Y = sy(d.y);
    if (X < -20 || X > 1940 || Y < -20 || Y > 1100) return null;
    let fill = '#2A2D34';
    let r = R;
    if (d.kind === 'eu') {
      const p = ease(t, tEU - 0.1 + d.d / 2600, tEU + 0.35 + d.d / 2600);
      fill = mix('#2A2D34', '#2FAE6B', p);
      r = R * (1 + 0.15 * p);
    } else if (d.kind === 'uk') {
      const p = ease(t, tUK - 0.05, tUK + 0.4);
      fill = mix('#2A2D34', '#2FAE6B', p);
      r = R * (1 + 0.15 * p);
    } else if (d.kind === 'in') {
      const p = ease(t, tIN - 0.1 + d.d / 3000, tIN + 0.35 + d.d / 3000);
      fill = mix('#2A2D34', '#9A9EA6', p);
    }
    return <circle key={i} cx={d.x} cy={d.y} r={r} fill={fill} />;
  });

  // labels
  const [euX, euY] = ptS(14, 49.5);
  const [ukX, ukY] = ptS(-2.5, 54.5);
  const [inX, inY] = ptS(79, 21.5);
  const flyOut = 1 - ease(t, 377.6, 377.95);
  const tRight = wordAt('right', 374); // 374.53
  const tForm = wordAt('form', 376.5); // 376.91
  const tNo = wordAt('no', 377.3); // 377.55
  const tNoForm = 382.83;
  const tCover = wordAt('cover', 385); // 385.59
  const tYourself = wordAt('yourself', 387); // 387.47

  return (
    <Shot s={S} e={E} fade={0.3} push={0}>
      {/* real places under the dot map: the EU flag, the Parliament that wrote the law, then India */}
      <Footage file="s3_eu_flag_bw.mp4" s={S} e={tRight - 0.1} trim={0} fade={0.45} opacity={0.75} zoom={1.1} push={0.06} drift={[40, 0]}
        grade={{ sat: 0, bright: 0.62, contrast: 1.25, sepia: 0.06 }} scrim="radial-gradient(ellipse at 40% 45%, rgba(14,15,18,0.15) 0%, rgba(14,15,18,0.6) 100%)" />
      <Footage file="s3_eu_parliament_strasbourg.mp4" s={tRight - 0.55} e={377.95} trim={0.3} fade={0.45} opacity={0.5} zoom={1.08} push={0.05} drift={[-50, 0]}
        grade={{ sat: 0.35, bright: 0.55, contrast: 1.15 }} scrim="linear-gradient(90deg, rgba(14,15,18,0.35) 0%, rgba(14,15,18,0.4) 55%, rgba(14,15,18,0.8) 100%)" />
      <Footage file="s3_india_station_phones.mp4" s={378.75} e={384.2} trim={0.5} fade={0.5} opacity={0.5} zoom={1.08} push={0.06} drift={[-40, 0]}
        grade={{ sat: 0.42, bright: 0.55, contrast: 1.12 }} scrim="radial-gradient(ellipse at 45% 55%, rgba(14,15,18,0.3) 0%, rgba(14,15,18,0.8) 100%)" />
      <Footage file="s3_india_rickshaw_pov.mp4" s={383.85} e={E + 0.05} trim={0} fade={0.45} opacity={0.62} zoom={1.05} push={0.06}
        grade={{ sat: 0.4, bright: 0.55, contrast: 1.12 }} scrim="linear-gradient(90deg, rgba(14,15,18,0.4) 0%, rgba(14,15,18,0.55) 45%, rgba(14,15,18,0.85) 100%)" />
      <AbsoluteFill style={{ opacity: dim }}>
        <svg width={1920} height={1080} style={{ position: 'absolute', inset: 0 }}>
          <g transform={`translate(960 540) scale(${z}) translate(${-cx} ${-cy})`}>{dots}</g>
        </svg>
      </AbsoluteFill>

      {/* Europe labels */}
      <div style={{ position: 'absolute', left: 0, top: 0, opacity: flyOut }}>
        <Pop at={tEU} style={{ position: 'absolute', left: euX, top: euY }}>
          <div style={{ fontFamily: MONO, fontSize: 30, letterSpacing: 6, color: COL.white, background: 'rgba(14,15,18,0.7)', padding: '6px 14px' }}>EUROPE</div>
        </Pop>
        <Pop at={tUK} style={{ position: 'absolute', left: ukX - 70, top: ukY - 90 }}>
          <div style={{ fontFamily: MONO, fontSize: 30, letterSpacing: 6, color: COL.white, background: 'rgba(14,15,18,0.7)', padding: '6px 14px' }}>UK</div>
        </Pop>
      </div>
      <div style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, opacity: flyOut }}>
        <Pop at={tRight - 0.1} style={{ position: 'absolute', left: 1230, top: 180 }}>
          <div style={{ background: 'rgba(22,24,29,0.92)', border: `2px solid ${COL.green}`, borderRadius: 14, padding: '26px 36px', display: 'flex', gap: 22, alignItems: 'center' }}>
            <CheckIcon size={60} p={ease(t, tRight, tRight + 0.5)} />
            <div>
              <Mono size={22} color={COL.grey}>Data-protection law</Mono>
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 52, color: COL.white, marginTop: 6 }}>Right to object</div>
            </div>
          </div>
        </Pop>
        <Pop at={tForm - 0.15} style={{ position: 'absolute', left: 1290, top: 440 }}>
          <div style={{ ...paperStyle, width: 470, padding: '34px 40px', transform: 'rotate(1.5deg)' }}>
            <Mono size={22} color={COL.inkSoft}>Objection form</Mono>
            {[0.9, 0.7].map((w, i) => <div key={i} style={{ height: 14, width: `${w * 100}%`, background: '#CFC8B8', borderRadius: 7, marginTop: 22 }} />)}
            <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginTop: 30 }}>
              <div style={{ width: 52, height: 52, border: `4px solid ${COL.ink}`, borderRadius: 8, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                <svg width="40" height="40" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke={COL.green} strokeWidth="3.4" strokeLinecap="round" strokeDasharray="22" strokeDashoffset={22 * (1 - ease(t, tNo - 0.05, tNo + 0.3))} /></svg>
              </div>
              <div style={{ fontFamily: SERIF, fontSize: 64, color: COL.ink }}>No.</div>
            </div>
          </div>
        </Pop>
      </div>

      {/* India labels */}
      <Pop at={tIN + 0.2} until={383.9} style={{ position: 'absolute', left: inX - 700, top: inY - 120 }}>
        <div style={{ textAlign: 'right', width: 480, background: 'rgba(14,15,18,0.78)', padding: '18px 26px', borderRadius: 10 }}>
          <div style={{ fontFamily: MONO, fontSize: 34, letterSpacing: 8, color: COL.white }}>INDIA</div>
          <Pop at={wordAt('biggest', 378.5) - 0.1}><Serif size={44} italic color={COL.paper2} style={{ marginTop: 8 }}>Meta’s biggest market</Serif></Pop>
          <Pop at={wordAt('wire', 381.5) - 0.15}><Mono size={24} color={COL.grey} style={{ marginTop: 14 }}>Reporting · The Wire</Mono></Pop>
        </div>
      </Pop>
      {/* the missing form */}
      <Pop at={tNoForm - 0.6} until={383.62} style={{ position: 'absolute', left: 1300, top: 330 }}>
        <div style={{ width: 470, height: 300, border: `3px dashed ${COL.grey}`, borderRadius: 6, background: 'rgba(14,15,18,0.88)', padding: '34px 40px', boxSizing: 'border-box', opacity: 0.85 }}>
          <Mono size={22} color={COL.grey}>Objection form</Mono>
          <div style={{ fontFamily: SERIF, fontSize: 54, color: COL.grey, marginTop: 40 }}>—</div>
        </div>
        <div style={{ position: 'absolute', left: 60, top: 100, whiteSpace: 'nowrap' }}><Stamp at={tNoForm + 0.15} text="NO FORM" size={72} rot={-7} /></div>
      </Pop>

      {/* India's law: paper card */}
      {t > 383.9 && (
        <div style={{ position: 'absolute', left: 1010 + 900 * (1 - ease(t, 383.95, 384.6, outE)), top: 230, width: 820 }}>
          <div style={{ ...paperStyle, padding: '54px 60px', transform: 'rotate(-1deg)' }}>
            <Mono size={22} color={COL.inkSoft}>India · data-protection law</Mono>
            <div style={{ fontFamily: SERIF, fontSize: 58, lineHeight: 1.16, color: COL.ink, marginTop: 28 }}>
              Personal data you’ve <Highlight p={ease(t, tYourself - 0.6, tYourself + 0.2)}>made public yourself</Highlight>
            </div>
            <div style={{ height: 2, background: '#CFC8B8', margin: '34px 0 28px' }} />
            <Pop at={tCover - 0.1}>
              <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 84, color: COL.red, letterSpacing: -1 }}>Not covered.</div>
            </Pop>
          </div>
        </div>
      )}

      <div style={{ position: 'absolute', left: 0, bottom: 0, width: 1920, height: 1080, background: 'radial-gradient(ellipse 900px 220px at 0% 100%, rgba(14,15,18,0.96) 0%, rgba(14,15,18,0.85) 45%, rgba(14,15,18,0) 100%)' }} />
      <SourceTag s={S + 0.2} e={377.8}>META, APR 2025 · EU/UK RIGHT TO OBJECT</SourceTag>
      <SourceTag s={378.0} e={E - 0.05}>THE WIRE, AUG 2026</SourceTag>
      <PlaceTag s={tRight - 0.3} e={377.8}>EUROPEAN PARLIAMENT · STRASBOURG</PlaceTag>
    </Shot>
  );
};
