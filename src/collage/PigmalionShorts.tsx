// Shorts del video 6 «Tienes trabajo… pero estás subempleado» en el estilo collage (vertical), con subtítulos palabra por palabra.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {CollageTrack, Plan} from './Collage';
import {Captions} from '../dedicas/Shorts';
import shorts from './pigmalion_shorts.json';
import minis from './pigmalion_shorts_mini.json';

type ShortPlan = Plan & {id: string; words: [string, number, number][]};
export const pigmalionCollageShorts = shorts as unknown as ShortPlan[];

export const PigmalionCollageShort: React.FC<{id: string; noCaps?: boolean}> = ({id, noCaps}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sh = pigmalionCollageShorts.find((s) => s.id === id)!;
  return (
    <AbsoluteFill>
      <CollageTrack plan={sh} />
      {!noCaps && <Captions words={sh.words} T={frame / fps} />}
    </AbsoluteFill>
  );
};

export const PigmalionCollageMini: React.FC<{n: number}> = ({n}) => <CollageTrack plan={(minis as any)[`Short${n}`] as Plan} />;
