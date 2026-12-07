import React from 'react';
import { registerRoot, Composition, AbsoluteFill } from 'remotion';
import { DURATION, FPS, W, H, Backdrop, Vignette, FontFace } from './kit';
import { S2 } from './sections/S2';
const C: React.FC = () => <AbsoluteFill><FontFace /><Backdrop /><S2 /><Vignette /></AbsoluteFill>;
registerRoot(() => <Composition id="S2" component={C} durationInFrames={DURATION} fps={FPS} width={W} height={H} />);
