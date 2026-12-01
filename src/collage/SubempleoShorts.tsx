// Shorts del video 6 «Tienes trabajo… pero estás subempleado» en el estilo collage (vertical), con subtítulos palabra por palabra.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {CollageTrack, Plan} from './Collage';
import {Captions} from '../dedicas/Shorts';
import shorts from './subempleo_shorts.json';
import minis from './subempleo_shorts_mini.json';

type ShortPlan = Plan & {id: string; words: [string, number, number][]};
export const subempleoCollageShorts = shorts as unknown as ShortPlan[];

export const SubempleoCollageShort: React.FC<{id: string; noCaps?: boolean}> = ({id, noCaps}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sh = subempleoCollageShorts.find((s) => s.id === id)!;
  return (
    <AbsoluteFill>
      <CollageTrack plan={sh} />
      {!noCaps && <Captions words={sh.words} T={frame / fps} />}
    </AbsoluteFill>
  );
};

export const SubempleoCollageMini: React.FC<{n: number}> = ({n}) => <CollageTrack plan={(minis as any)[`Short${n}`] as Plan} />;
