import React from 'react';
import { registerRoot, Composition, AbsoluteFill } from 'remotion';
import { DURATION, FPS, W, H, Backdrop, Vignette, FontFace, useT, Sfx } from './kit';
// Doc-level SFX on spoken words (stamps, chapter cards and quote cards carry their own in the kit).
const SFX: [number, string, number, number][] = [
  [0.25, 'type.wav', 0.16, 2.6],
  [9.36, 'blip.wav', 0.3, 1.5],
  [23.48, 'creak.wav', 0.32, 3],
  [79.23, 'page.wav', 0.25, 1.2],
  [109.34, 'boom.wav', 0.45, 3],
  [260.63, 'cutter.wav', 0.5, 2.5],
  [300.2, 'boom.wav', 0.4, 3],
  [457.59, 'blip.wav', 0.3, 1.5],
  [520.42, 'creak.wav', 0.35, 3],
  [599.86, 'blip.wav', 0.25, 1.2],
  [609.96, 'blip.wav', 0.25, 1.2],
  [622.97, 'blip.wav', 0.25, 1.2],
  [653.87, 'close.wav', 0.6, 1],
];
const DocSfx: React.FC = () => <>{SFX.map(([at, src, vol, dur], i) => <Sfx key={i} at={at} src={src} vol={vol} dur={dur} />)}</>;
// Black bridges cover the few frames between one section's hard cut and the next chapter card.
const BRIDGES = [[180.1, 180.4], [344.85, 345.0], [464.0, 464.3]];
const Bridge: React.FC = () => { const t = useT(); return BRIDGES.some(([a, b]) => t >= a && t < b) ? <AbsoluteFill style={{ background: '#050506' }} /> : null; };
import { S1 } from './sections/S1';
import { S2 } from './sections/S2';
import { S3 } from './sections/S3';
import { S4 } from './sections/S4';
const Doc: React.FC = () => <AbsoluteFill><FontFace /><Backdrop /><S1 /><S2 /><S3 /><S4 /><Bridge /><Vignette /><DocSfx /></AbsoluteFill>;
registerRoot(() => <Composition id="Doc" component={Doc} durationInFrames={DURATION} fps={FPS} width={W} height={H} />);
