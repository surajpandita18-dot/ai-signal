import React from 'react';
import { registerRoot, Composition, AbsoluteFill } from 'remotion';
import { DURATION, FPS, W, H, Backdrop, Vignette, FontFace } from './kit';
import { S1 } from './sections/S1';
const C: React.FC = () => <AbsoluteFill><FontFace /><Backdrop /><S1 /><Vignette /></AbsoluteFill>;
registerRoot(() => <Composition id="S1" component={C} durationInFrames={DURATION} fps={FPS} width={W} height={H} />);
