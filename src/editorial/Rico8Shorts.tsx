// Shorts del video 8 (vertical, estilo editorial) con subtítulos palabra por palabra en Anton:
// blanco con contorno negro y la palabra que se dice en amarillo, entre el 61 % y el 68 % de la altura.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {EditorialTrack, P, Plan} from './Editorial';
import shorts from './rico8_shorts.json';

type ShortPlan = Plan & {id: string; words: [string, number, number][]};
export const rico8Shorts = shorts as unknown as ShortPlan[];

// grupos de hasta 3 palabras; se corta antes en un punto o una coma
const grupos = (words: [string, number, number][]) => {
  const g: [string, number, number][][] = [];
  let cur: [string, number, number][] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const gap = i + 1 < words.length ? words[i + 1][1] - w[2] : 9;
    if (cur.length >= 3 || /[.,?!…]$/.test(w[0]) || gap > 0.6) { g.push(cur); cur = []; }
  });
  if (cur.length) g.push(cur);
  return g;
};

export const Captions: React.FC<{words: [string, number, number][]; T: number}> = ({words, T}) => {
  const gs = React.useMemo(() => grupos(words), [words]);
  const k = gs.findIndex((g, i) => T >= g[0][1] - 0.05 && T < (gs[i + 1] ? Math.min(gs[i + 1][0][1] - 0.05, g[g.length - 1][2] + 0.7) : g[g.length - 1][2] + 0.7));
  if (k < 0) return null;
  const g = gs[k];
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: 1240, transform: 'translateY(-50%)', textAlign: 'center', fontFamily: 'Anton, Impact, sans-serif', fontSize: 96, lineHeight: 1.08, letterSpacing: 1}}>
      {g.map(([w, s], i) => (
        <span key={i} style={{color: T >= s - 0.03 ? (T < (g[i + 1]?.[1] ?? 99) ? P.yellow : P.white) : P.white, WebkitTextStroke: '12px #111', paintOrder: 'stroke fill', marginRight: '0.25em', display: 'inline-block'}}>
          {w.replace(/[.,]$/, '')}
        </span>
      ))}
    </div>
  );
};

export const Rico8Short: React.FC<{id: string}> = ({id}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sh = rico8Shorts.find((s) => s.id === id)!;
  return (
    <AbsoluteFill>
      <EditorialTrack plan={sh} />
      <Captions words={sh.words} T={frame / fps} />
    </AbsoluteFill>
  );
};

import minis from './rico8_shorts_mini.json';
export const Rico8ShortMini: React.FC<{n: number}> = ({n}) => <EditorialTrack plan={(minis as any)[`Short${n}`] as Plan} />;
