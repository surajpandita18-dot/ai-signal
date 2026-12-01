import React from 'react';
import { registerRoot, Composition, AbsoluteFill, Freeze, Sequence, useCurrentFrame } from 'remotion';
import { Intro } from './intro/Intro';
import { EndCard } from './intro/EndCard';
import { FPS, W, H, Backdrop, Vignette, FontFace, useT } from './kit';
import WARP from './warp.json';
import { S1 } from './sections/S1';
import { S2 } from './sections/S2';
import { S3 } from './sections/S3';
import { S4 } from './sections/S4';
// Final cut: the picture is laid out on the original (old) timeline; this maps every NEW frame to its OLD time
// through warp.json (word-anchored), so re-recorded lines, story pauses and the cut stay in sync without frame duplication.
const P = WARP.points as [number, number][];
const IN = (WARP as any).intro as { start: number; dur: number; nameAt: number; brandAt: number; photoAt: number } | undefined;
const EC = (WARP as any).endcard as { start: number; dur: number } | undefined;
const toOld = (t: number) => {
  if (t <= P[0][0]) return P[0][1];
  for (let i = 0; i < P.length - 1; i++) {
    const [n0, o0] = P[i], [n1, o1] = P[i + 1];
    if (t <= n1) { const u = (t - n0) / (n1 - n0); return o0 + (o1 - o0) * u; }
  }
  return P[P.length - 1][1];
};
const BRIDGES = [[180.1, 180.4], [344.85, 345.0], [464.0, 464.3]];
const Bridge: React.FC = () => { const t = useT(); return BRIDGES.some(([a, b]) => t >= a && t < b) ? <AbsoluteFill style={{ background: '#050506' }} /> : null; };
const OldTimeline: React.FC = () => <><S1 /><S2 /><S3 /><S4 /><Bridge /></>;
const Final: React.FC = () => {
  const f = useCurrentFrame();
  const oldFrame = toOld(f / FPS) * FPS;
  return (
    <AbsoluteFill>
      <FontFace /><Backdrop />
      <Freeze frame={oldFrame}><OldTimeline /></Freeze>
      <Vignette />
      {IN && <Sequence from={Math.round(IN.start * FPS)} durationInFrames={Math.round(IN.dur * FPS)}>
        <AbsoluteFill style={{ background: '#08090c' }} /><Intro dur={IN.dur} nameAt={IN.nameAt} brandAt={IN.brandAt} photoAt={IN.photoAt} />
      </Sequence>}
      {EC && <Sequence from={Math.round(EC.start * FPS)} durationInFrames={Math.round(EC.dur * FPS)}>
        <AbsoluteFill style={{ background: '#08090c' }} /><EndCard dur={EC.dur} debug={false} />
      </Sequence>}
    </AbsoluteFill>
  );
};
registerRoot(() => <Composition id="Final" component={Final} durationInFrames={Math.ceil(WARP.duration * FPS)} fps={FPS} width={W} height={H} />);
