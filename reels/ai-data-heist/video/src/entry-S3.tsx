import React from 'react';
import { registerRoot, Composition, AbsoluteFill } from 'remotion';
import { DURATION, FPS, W, H, Backdrop, Vignette, FontFace } from './kit';
import { S3 } from './sections/S3';
const C: React.FC = () => <AbsoluteFill><FontFace /><Backdrop /><S3 /><Vignette /></AbsoluteFill>;
registerRoot(() => <Composition id="S3" component={C} durationInFrames={DURATION} fps={FPS} width={W} height={H} />);
