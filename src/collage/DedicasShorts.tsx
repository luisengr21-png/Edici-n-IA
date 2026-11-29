// Shorts de «¿A qué te dedicas?» en el estilo collage (vertical): el mismo motor del video largo más los subtítulos palabra por palabra.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {CollageTrack, Plan} from './Collage';
import {Captions} from '../dedicas/Shorts';
import shorts from './dedicas_shorts.json';
import minis from './dedicas_shorts_mini.json';

type ShortPlan = Plan & {id: string; words: [string, number, number][]};
export const dedicasCollageShorts = shorts as unknown as ShortPlan[];

export const DedicasCollageShort: React.FC<{id: string; noCaps?: boolean}> = ({id, noCaps}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sh = dedicasCollageShorts.find((s) => s.id === id)!;
  return (
    <AbsoluteFill>
      <CollageTrack plan={sh} />
      {!noCaps && <Captions words={sh.words} T={frame / fps} />}
    </AbsoluteFill>
  );
};

// Miniatura de cada short: un solo cuadro con los elementos ya acomodados.
export const DedicasCollageMini: React.FC<{n: number}> = ({n}) => <CollageTrack plan={(minis as any)[`Short${n}`] as Plan} />;
