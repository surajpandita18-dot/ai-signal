import React from 'react';
import { AbsoluteFill } from 'remotion';
import { useT } from '../kit';
import { S4Court } from './S4-court';
import { S4End } from './S4-end';
// Section S4: REC 06 (Chapter 4, The Courtroom) + REC 07 (Ending). Owns global time [464.1, 656.2).
export const S4_START = 464.1;
export const S4_END = 656.2;
export const S4: React.FC = () => {
  const t = useT();
  if (t < S4_START || t >= S4_END) return null;
  return (
    <AbsoluteFill>
      <S4Court />
      <S4End />
    </AbsoluteFill>
  );
};
