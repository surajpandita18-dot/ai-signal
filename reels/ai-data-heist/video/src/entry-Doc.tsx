import React from 'react';
import { registerRoot, Composition, AbsoluteFill } from 'remotion';
import { DURATION, FPS, W, H, Backdrop, Vignette, FontFace, useT } from './kit';
// Black bridges cover the few frames between one section's hard cut and the next chapter card.
const BRIDGES = [[180.1, 180.4], [344.85, 345.0], [464.0, 464.3]];
const Bridge: React.FC = () => { const t = useT(); return BRIDGES.some(([a, b]) => t >= a && t < b) ? <AbsoluteFill style={{ background: '#050506' }} /> : null; };
import { S1 } from './sections/S1';
import { S2 } from './sections/S2';
import { S3 } from './sections/S3';
import { S4 } from './sections/S4';
const Doc: React.FC = () => <AbsoluteFill><FontFace /><Backdrop /><S1 /><S2 /><S3 /><S4 /><Bridge /><Vignette /></AbsoluteFill>;
registerRoot(() => <Composition id="Doc" component={Doc} durationInFrames={DURATION} fps={FPS} width={W} height={H} />);
