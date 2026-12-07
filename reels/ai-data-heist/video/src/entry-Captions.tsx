import React from 'react';
import { registerRoot, Composition, AbsoluteFill, useCurrentFrame } from 'remotion';
import CAPS from './captions.json';
import WARP from './warp.json';
// Burned-in caption layer (transparent), overlaid on the final picture with ffmpeg.
const FPS = 30;
type Cue = { s: number; e: number; lines: string[] };
const C = CAPS as Cue[];
const Captions: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const c = C.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const a = Math.min(1, (t - c.s) / 0.08, (c.e - t) / 0.08);
  return (
    <AbsoluteFill style={{ justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 92 }}>
      <div style={{ opacity: a, background: 'rgba(8,9,12,0.74)', borderRadius: 10, padding: '8px 20px 10px', maxWidth: 1180, textAlign: 'center',
        fontFamily: '"Helvetica Neue", Arial, sans-serif', fontWeight: 600, fontSize: 40, lineHeight: 1.26, color: '#F4F1EA', letterSpacing: 0.2 }}>
        {c.lines.map((l, i) => <div key={i}>{l}</div>)}
      </div>
    </AbsoluteFill>
  );
};
registerRoot(() => <Composition id="Captions" component={Captions} durationInFrames={Math.ceil(WARP.duration * FPS)} fps={FPS} width={1920} height={1080} />);
