import React from 'react';
import { registerRoot, Composition } from 'remotion';
import { FPS, W, H } from './kit';
import { EndCard, ENDCARD_DEFAULTS, EndCardProps } from './intro/EndCard';
// Props: dur 14 (seconds), debug false (true outlines the YouTube end-screen regions). Duration follows `dur`.
registerRoot(() => (
  <Composition id="EndCard" component={EndCard as React.FC<EndCardProps>} fps={FPS} width={W} height={H}
    durationInFrames={Math.round(ENDCARD_DEFAULTS.dur * FPS)} defaultProps={ENDCARD_DEFAULTS}
    calculateMetadata={({ props }) => ({ durationInFrames: Math.round((props.dur ?? ENDCARD_DEFAULTS.dur) * FPS) })} />
));
