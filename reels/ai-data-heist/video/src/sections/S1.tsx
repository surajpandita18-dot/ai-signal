import React from 'react';
import { AbsoluteFill } from 'remotion';
import { useT } from '../kit';
import { S1Cold } from './S1-cold';
import { S1Artist } from './S1-artist';
import { S1Hunger } from './S1-hunger';
// Section S1: REC 01–03 (0 → 180.2 s). Cold open, the artist, Chapter 1 "The Hunger".
export const S1: React.FC = () => {
  const t = useT();
  if (t >= 180.2) return null;
  return <AbsoluteFill><S1Cold /><S1Artist /><S1Hunger /></AbsoluteFill>;
};
