import React from 'react';
import { registerRoot, Composition } from 'remotion';
import { FPS, W, H } from './kit';
import { Intro, INTRO_DEFAULTS, IntroProps } from './intro/Intro';
// Props (seconds from the intro start): dur 9.5, nameAt 0.6, brandAt 3.4, photoAt 7.6. Duration follows `dur`.
registerRoot(() => (
  <Composition id="Intro" component={Intro as React.FC<IntroProps>} fps={FPS} width={W} height={H}
    durationInFrames={Math.round(INTRO_DEFAULTS.dur * FPS)} defaultProps={INTRO_DEFAULTS}
    calculateMetadata={({ props }) => ({ durationInFrames: Math.round((props.dur ?? INTRO_DEFAULTS.dur) * FPS) })} />
));
