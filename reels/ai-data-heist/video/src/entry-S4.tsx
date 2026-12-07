import React from 'react';
import { registerRoot, Composition, AbsoluteFill } from 'remotion';
import { DURATION, FPS, W, H, Backdrop, Vignette, FontFace } from './kit';
import { S4 } from './sections/S4';
const C: React.FC = () => <AbsoluteFill><FontFace /><Backdrop /><S4 /><Vignette /></AbsoluteFill>;
registerRoot(() => <Composition id="S4" component={C} durationInFrames={DURATION} fps={FPS} width={W} height={H} />);
