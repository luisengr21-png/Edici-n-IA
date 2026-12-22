import React from 'react';
import {Composition} from 'remotion';
import {Rico8, rico8Plan} from './Rico8';
import {Rico8Short, Rico8ShortMini, rico8Shorts} from './Rico8Shorts';

export const RootEditorial: React.FC = () => (
  <>
    <Composition id="SiTeHacesRicoDeGolpe" component={Rico8} durationInFrames={Math.max(1, Math.round(rico8Plan.duration * 30))} fps={30} width={1920} height={1080} />
    {rico8Shorts.map((s) => (
      <Composition key={s.id} id={`SiTeHacesRicoDeGolpe${s.id}`} component={Rico8Short} defaultProps={{id: s.id}} durationInFrames={Math.round(s.duration * 30)} fps={30} width={1080} height={1920} />
    ))}
    {[1, 2, 3].map((n) => (
      <Composition key={`m${n}`} id={`SiTeHacesRicoDeGolpeMiniaturaShort${n}`} component={Rico8ShortMini} defaultProps={{n}} durationInFrames={1} fps={30} width={1080} height={1920} />
    ))}
  </>
);
