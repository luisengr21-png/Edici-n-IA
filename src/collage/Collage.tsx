// Motor del estilo «collage» (ver CLAUDE.md). Dibuja un video a partir de un plan JSON:
// escenas con fondo, transición de entrada y elementos que entran y salen en tiempos de la voz.
// Elementos: tarjetas (foto o clip con marco blanco), recortes tipo estampa, el personaje «Tú», notas a mano,
// marcador, titulares, sellos, trazos (flechas, círculos, tachones), gráficas, listas, globos y dibujitos.
import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {renderEl} from '../burnout/elements';
import {clamp, eio, eo, hash, lerp, spr} from '../burnout/kit';

export const F = {anton: 'Anton, Impact, sans-serif', hand: 'Caveat, cursive', marker: '"Permanent Marker", cursive', emoji: '"Noto Color Emoji", sans-serif'};
// Fuentes extra por video (desde el 7.º, de Envato): el plan dice cuáles cargar y cada texto elige la suya con «font».
const FK: Record<string, string> = {anton: F.anton, hand: F.hand, marker: F.marker, serif: 'Hespera, Georgia, serif', stamp: 'Rubbero, Anton, sans-serif',
  type: 'Confidend, "Courier New", monospace', chalk: 'Chalkboy, Caveat, cursive', cut: 'Colada, Anton, sans-serif'};
const FSCALE: Record<string, number> = {hand: 1.32, marker: 1.12, serif: 1.0, type: 0.9, chalk: 1.1, cut: 1.0, stamp: 1.0, anton: 1.0};
export const C = {char: '#26252b', navy: '#14213d', cream: '#f3ead8', paper: '#fffdf6', red: '#e63b2e', green: '#1fbf7a', yellow: '#ffc93c', ink: '#1d1b22', blue: '#2b3a67'};
const STICKER = 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 18px 22px rgba(0,0,0,0.45))';

export type El = {k: string; at: number; out?: number; [key: string]: any};
export type Bg = {type: string; src?: string; video?: boolean; off?: number; tint?: string; tex?: boolean; blend?: string; grid?: string};
export type Scene = {n: number; start: number; end: number; bg: Bg; tr: {type: string; dur: number}; els: El[]; light: boolean; cam?: number};
export type Plan = {duration: number; audioEnd: number; scenes: Scene[]; fonts?: Record<string, string>; grain?: {src: string; op?: number; size?: number}};

// Tamaño del cuadro: 1920×1080 en el video largo, 1080×1920 en los shorts.
const useWH = () => { const {width, height} = useVideoConfig(); return [width, height] as const; };

export const useFonts = (extra?: Record<string, string>) => {
  const [h] = React.useState(() => delayRender('fuentes collage'));
  React.useEffect(() => {
    const fs = [
      new FontFace('Anton', `url(${staticFile('canal/fonts/anton-regular.ttf')})`),
      new FontFace('Caveat', `url(${staticFile('canal/fonts/caveat-700.woff2')})`),
      new FontFace('Permanent Marker', `url(${staticFile('canal/fonts/permanent-marker-400.woff2')})`),
      ...Object.entries(extra ?? {}).map(([fam, src]) => new FontFace(fam, `url(${staticFile(src)})`)),
    ];
    Promise.all(fs.map((f) => f.load().then((x) => document.fonts.add(x)))).then(() => continueRender(h));
  }, [h]);
};

// ───────────────────────── FONDOS ─────────────────────────
const Paper: React.FC<{color: string; id: string; grid?: string; lines?: string; crumple?: boolean}> = ({color, id, grid, lines, crumple}) => {
  const [VW, VH] = useWH();
  return (
  <AbsoluteFill style={{background: color}}>
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0}}>
      <filter id={`n${id}`}>
        <feTurbulence type="fractalNoise" baseFrequency={crumple ? 0.006 : 0.9} numOctaves={crumple ? 4 : 2} seed={(hash(id.length * 7) * 50) | 0} />
        {crumple ? (
          <feDiffuseLighting lightingColor="#fff" surfaceScale={3}>
            <feDistantLight azimuth={225} elevation={55} />
          </feDiffuseLighting>
        ) : (
          <feColorMatrix type="saturate" values="0" />
        )}
      </filter>
      <rect width={VW} height={VH} filter={`url(#n${id})`} opacity={crumple ? 0.35 : 0.13} style={{mixBlendMode: 'multiply'}} />
    </svg>
    {grid && <AbsoluteFill style={{backgroundImage: `linear-gradient(${grid} 1.5px, transparent 1.5px), linear-gradient(90deg, ${grid} 1.5px, transparent 1.5px)`, backgroundSize: '54px 54px'}} />}
    {lines && (
      <AbsoluteFill style={{backgroundImage: `linear-gradient(${lines} 2px, transparent 2px)`, backgroundSize: '100% 64px', backgroundPosition: '0 40px'}}>
        <div style={{position: 'absolute', left: 190, top: 0, bottom: 0, width: 3, background: 'rgba(230,59,46,0.45)'}} />
      </AbsoluteFill>
    )}
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.32) 100%)'}} />
  </AbsoluteFill>
);
};

const Stars: React.FC<{t: number}> = ({t}) => {
  const [VW, VH] = useWH();
  return (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 40%, #151827 0%, #07070b 75%)'}}>
    {Array.from({length: 170}).map((_, k) => {
      const tw = 0.5 + 0.5 * Math.sin(t * (1 + hash(k) * 2) + k);
      return <div key={k} style={{position: 'absolute', left: hash(k * 3.1) * VW, top: hash(k * 7.7) * VH, width: 1 + hash(k) * 3, height: 1 + hash(k) * 3, borderRadius: 3, background: '#fff', opacity: 0.22 + 0.6 * tw}} />;
    })}
  </AbsoluteFill>
  );
};

const Media: React.FC<{src: string; video?: boolean; off?: number; fit?: 'cover' | 'contain'; pos?: string}> = ({src, video, off = 0.4, fit = 'cover', pos}) => {
  const {fps} = useVideoConfig();
  const st: React.CSSProperties = {width: '100%', height: '100%', objectFit: fit, objectPosition: pos ?? '50% 50%'};
  return video ? <OffthreadVideo src={staticFile(src)} startFrom={Math.round(off * fps)} muted style={st} /> : <Img src={staticFile(src)} style={st} />;
};

// Textura real (mármol, yeso, cartón, papel escaneado, risografía): foto de la textura con un paneo muy lento.
const TexBg: React.FC<{bg: Bg; t: number; d: number; id: string}> = ({bg, t, d, id}) => {
  const k = eio(t, 0, Math.max(d, 1)), a = hash(id.length * 13 + d) * 2 - 1;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#222'}}>
      <AbsoluteFill style={{transform: `scale(${1.08 + 0.05 * k}) translate(${a * 30 * k}px, ${-18 * k}px)`}}><Img src={staticFile(bg.src!)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>
      {bg.tint && <AbsoluteFill style={{background: bg.tint, mixBlendMode: (bg.blend ?? 'multiply') as any}} />}
      {bg.grid && <AbsoluteFill style={{backgroundImage: `linear-gradient(${bg.grid} 1.5px, transparent 1.5px), linear-gradient(90deg, ${bg.grid} 1.5px, transparent 1.5px)`, backgroundSize: '54px 54px'}} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.30) 100%)'}} />
    </AbsoluteFill>
  );
};

const Background: React.FC<{bg: Bg; t: number; d: number; id: string}> = ({bg, t, d, id}) => {
  if (bg.tex) return <TexBg bg={bg} t={t} d={d} id={id} />;
  switch (bg.type) {
    case 'papel oscuro': return <Paper color={C.char} id={id} />;
    case 'papel crema': return <Paper color={C.cream} id={id} />;
    case 'papel arrugado': return <Paper color="#e9e2d2" id={id} crumple />;
    case 'cuadriculado': return <Paper color={C.cream} id={id} grid="rgba(80,120,190,0.22)" crumple />;
    case 'rayado': return <Paper color={C.paper} id={id} lines="rgba(70,110,200,0.28)" />;
    case 'pizarrón azul':
      return (
        <AbsoluteFill>
          <Paper color={C.navy} id={id} />
          <AbsoluteFill style={{backgroundImage: 'linear-gradient(rgba(255,255,255,0.05) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.05) 2px, transparent 2px)', backgroundSize: '120px 120px'}} />
        </AbsoluteFill>
      );
    case 'espacio': return <Stars t={t} />;
    case 'pintura':
      return (
        <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
          <AbsoluteFill style={{transform: `scale(${1.02 + 0.14 * eio(t, 0, Math.max(d, 1))}) translateX(${-30 * (t / Math.max(d, 1))}px)`}}><Media src={bg.src!} /></AbsoluteFill>
          <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 50%, rgba(0,0,0,0.45) 100%)'}} />
        </AbsoluteFill>
      );
    case 'desenfocado':
      return (
        <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
          <AbsoluteFill style={{filter: 'blur(34px) brightness(0.62) saturate(1.1)', transform: 'scale(1.15)'}}><Media src={bg.src!} video={bg.video} off={bg.off} /></AbsoluteFill>
          <AbsoluteFill style={{background: bg.tint ?? 'rgba(60,30,90,0.35)', mixBlendMode: 'multiply'}} />
        </AbsoluteFill>
      );
    default: return <Paper color={C.char} id={id} />;
  }
};

// ───────────────────────── ELEMENTOS ─────────────────────────
const vis = (t: number, e: El) => t >= e.at && (e.out == null || t < e.out + 0.35);
const outK = (t: number, e: El) => (e.out == null ? 1 : 1 - eio(t, e.out, 0.3));

const Card: React.FC<{e: El; t: number}> = ({e, t}) => {
  const p = spr(t, e.at, 1.6, 0.5), o = outK(t, e);
  const from = e.from ?? 'right';
  const dx = from === 'right' ? 1500 : from === 'left' ? -1500 : 0, dy = from === 'top' ? -1000 : from === 'bottom' ? 1000 : 0;
  const fl = Math.sin((t - e.at) * 0.8 + e.x) * 5;
  const w = e.w ?? 900, h = e.h ?? 520;
  const pb = e.caption ? Math.round(h * 0.2) : 14; // polaroid: margen de abajo más grande con una leyenda a mano
  const rad = e.round ? '50%' : e.torn ? 0 : 24;
  // borde de abajo rasgado (como hoja arrancada)
  const torn = e.torn ? `polygon(0 0, 100% 0, 100% 96%, ${Array.from({length: 24}).map((_, k) => `${100 - (k + 0.5) * (100 / 24)}% ${96 + 3.2 * hash(k * 5.3 + w)}%`).join(', ')}, 0 97%)` : undefined;
  const nc = e.caption ? Math.floor(clamp((t - e.at - 0.5) * 22, 0, e.caption.length)) : 0;
  return (
    <div style={{position: 'absolute', left: e.x - w / 2, top: e.y - h / 2, width: w, height: h + (e.caption ? pb - 14 : 0), opacity: o, transform: `translate(${lerp(dx, 0, p)}px, ${lerp(dy, 0, p) + fl + (1 - o) * 60}px) rotate(${(e.rot ?? 0) + (1 - p) * 10}deg) scale(${0.92 + 0.08 * o})`, filter: 'drop-shadow(0 30px 40px rgba(0,0,0,0.45))'}}>
      <div style={{position: 'absolute', inset: 0, background: e.paper ?? '#fff', padding: `14px 14px ${pb}px`, borderRadius: rad, clipPath: torn}}>
        <div style={{width: '100%', height: '100%', borderRadius: e.round ? '50%' : e.torn ? 4 : 14, overflow: 'hidden', position: 'relative'}}>
          <AbsoluteFill style={{transform: `scale(${1.04 + 0.04 * clamp((t - e.at) / 8)})`}}><Media src={e.src} video={e.video} off={e.off} pos={e.pos} fit={e.fit} /></AbsoluteFill>
        </div>
        {e.caption && <div style={{position: 'absolute', left: 0, right: 0, bottom: pb * 0.12, height: pb * 0.8, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FK[e.capFont ?? 'hand'], fontSize: pb * 0.5, color: C.ink}}>{e.caption.slice(0, nc)}</div>}
      </div>
      {e.tape && [[-0.06, -22, -12], [0.82, -22, 10]].map(([fx, fy, r], k) => (
        <div key={k} style={{position: 'absolute', left: `${fx * 100 + 2}%`, top: fy, width: Math.min(180, w * 0.28), height: 52, transform: `rotate(${r}deg)`, background: 'rgba(236,224,190,0.82)', boxShadow: '0 3px 8px rgba(0,0,0,0.18)', backgroundImage: 'repeating-linear-gradient(90deg, rgba(255,255,255,0.18) 0 3px, transparent 3px 9px)', opacity: clamp((t - e.at - 0.35) / 0.15)}} />
      ))}
    </div>
  );
};

// Nota de papel (hoja arrancada, etiqueta, foto con cinta…) con texto que se escribe encima.
const Note: React.FC<{e: El; t: number}> = ({e, t}) => {
  const p = spr(t, e.at, 1.8, 0.5), o = outK(t, e);
  const text: string = e.text ?? '';
  const n = Math.floor(clamp((t - e.at - 0.35) * (e.speed ?? 22), 0, text.length));
  const font = e.font ?? 'hand';
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, width: e.w ?? 520, opacity: o, transform: `translate(-50%,-50%) translateY(${(1 - p) * -700}px) rotate(${(e.rot ?? -3) + (1 - p) * -14}deg)`, filter: 'drop-shadow(0 18px 24px rgba(0,0,0,0.35))'}}>
      <Img src={staticFile(e.src)} style={{width: '100%', display: 'block'}} />
      {text && <div style={{position: 'absolute', left: `${(e.tx ?? 0.5) * 100}%`, top: `${(e.ty ?? 0.5) * 100}%`, width: `${(e.tw ?? 0.8) * 100}%`, transform: 'translate(-50%,-50%)', textAlign: 'center', fontFamily: FK[font], fontSize: (e.size ?? 60) * (FSCALE[font] ?? 1), color: e.color ?? C.ink, lineHeight: 1.1, whiteSpace: 'pre-wrap'}}>{text.slice(0, n)}<span style={{opacity: 0}}>{text.slice(n)}</span></div>}
    </div>
  );
};

const Cut: React.FC<{e: El; t: number}> = ({e, t}) => {
  const s = spr(t, e.at, 2.2, 0.42) * outK(t, e);
  const fl = Math.sin((t - e.at) * 1.3 + e.x * 0.01) * 6;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%,-50%) translateY(${fl}px) scale(${s * (e.flip ? -1 : 1)}, ${s}) rotate(${(e.rot ?? 0) + Math.sin(t * 1.1 + e.x) * 1.5}deg)`, filter: STICKER}}>
      <Img src={staticFile(e.src)} style={{height: e.h ?? 400, display: 'block'}} />
      {e.shine != null && t > e.shine && t < e.shine + 1.6 && (
        <div style={{position: 'absolute', inset: 0, WebkitMaskImage: `url(${staticFile(e.src)})`, WebkitMaskSize: '100% 100%', background: `linear-gradient(115deg, transparent ${lerp(-40, 110, eio(t, e.shine, 1.5)) - 18}%, rgba(255,246,214,0.95) ${lerp(-40, 110, eio(t, e.shine, 1.5))}%, transparent ${lerp(-40, 110, eio(t, e.shine, 1.5)) + 18}%)`}} />
      )}
      {e.label && <div style={{position: 'absolute', left: `${e.label.fx * 100}%`, top: `${e.label.fy * 100}%`, transform: `translate(-50%,-50%) rotate(${e.label.rot ?? 0}deg)`, fontFamily: F.anton, fontSize: (e.h ?? 400) * (e.label.size ?? 0.18), color: e.label.color ?? C.red, letterSpacing: 6, opacity: clamp((t - (e.label.at ?? e.at + 0.4)) / 0.2)}}>{e.label.text}</div>}
    </div>
  );
};

const Tu: React.FC<{e: El; t: number}> = ({e, t}) => (
  <div style={{position: 'absolute', inset: 0, filter: STICKER, opacity: outK(t, e)}}>
    {renderEl({k: 'person', at: e.at, anim: 'up', float: 3, x: e.x, y: e.y, s: e.s ?? 1.2, pose: e.pose ?? 'stand', mood: e.mood, hold: e.hold, sweat: e.sweat, flip: e.flip} as any, t, 0)}
  </div>
);

const Write: React.FC<{e: El; t: number; light: boolean}> = ({e, t, light}) => {
  const n = Math.floor(clamp((t - e.at) * (e.speed ?? 24), 0, e.text.length));
  const fk: string = e.font ?? (e.k === 'marker' ? 'marker' : 'hand');
  const font = FK[fk];
  const color = e.color ?? (e.k === 'marker' ? C.red : light ? C.ink : C.cream);
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, width: e.w, transform: `translate(-50%,-50%) rotate(${e.rot ?? 0}deg)`, opacity: outK(t, e), fontFamily: font, letterSpacing: fk === 'type' ? 2 : undefined, fontSize: (e.size ?? 72) * (FSCALE[fk] ?? 1), color: e.box ? (e.color ?? C.ink) : color, whiteSpace: e.w ? 'normal' : 'pre', textAlign: 'center', lineHeight: 1.05, ...(e.box ? {background: e.box, padding: '10px 34px 14px', borderRadius: 10, boxShadow: '0 16px 30px rgba(0,0,0,0.4)'} : {})}}>
      {e.text.slice(0, n)}<span style={{opacity: 0}}>{e.text.slice(n)}</span>
    </div>
  );
};

const Title: React.FC<{e: El; t: number; light: boolean}> = ({e, t, light}) => {
  const p = spr(t, e.at, 2, 0.5) * outK(t, e);
  const acc: string = e.acc ?? '';
  const parts = acc && e.text.includes(acc) ? e.text.split(acc) : [e.text];
  const col = e.color ?? (light ? C.ink : '#fff');
  const box = e.box ?? C.red;
  return (
    <div style={{position: 'absolute', left: e.x ?? 960, top: e.y ?? 540, transform: `translate(-50%,-50%) scale(${p}) rotate(${e.rot ?? -2}deg)`, fontFamily: FK[e.font ?? 'anton'], fontSize: e.size ?? 130, color: col, whiteSpace: 'nowrap', letterSpacing: e.font === 'serif' ? 8 : 2, textShadow: light ? 'none' : '0 8px 24px rgba(0,0,0,0.5)'}}>
      {parts.length === 2 ? (
        <>
          {parts[0]}
          <span style={{background: box, color: '#fff', padding: '0 22px', borderRadius: 10, display: 'inline-block', transform: 'rotate(2deg)'}}>{acc}</span>
          {parts[1]}
        </>
      ) : e.text}
    </div>
  );
};

const Stamp: React.FC<{e: El; t: number}> = ({e, t}) => {
  const s = lerp(2.4, 1, eo(t, e.at, 0.14));
  const color = e.color ?? C.red;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%,-50%) rotate(${e.rot ?? -10}deg) scale(${s})`, opacity: clamp((t - e.at) / 0.06) * outK(t, e), border: `9px solid ${color}`, borderRadius: 14, padding: '6px 30px', fontFamily: FK[e.font ?? 'anton'], fontSize: e.size ?? 90, color, letterSpacing: 4, whiteSpace: 'nowrap', background: 'rgba(255,255,255,0.08)', boxShadow: `0 0 30px ${color}44`}}>
      {e.text}
    </div>
  );
};

// Trazo a mano: flecha (de x1,y1 a x2,y2 con curva), círculo (elipse), tachón, subrayado o camino libre.
const Stroke: React.FC<{e: El; t: number}> = ({e, t}) => {
  const [VW, VH] = useWH();
  const p = eio(t, e.at, e.dur ?? 0.5);
  let d: string = e.d ?? '';
  let head = '';
  if (e.k === 'arrow') {
    const {x1, y1, x2, y2} = e;
    const bend = e.bend ?? 0.25;
    const mx = (x1 + x2) / 2 - (y2 - y1) * bend, my = (y1 + y2) / 2 + (x2 - x1) * bend;
    d = `M ${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}`;
    const ang = Math.atan2(y2 - my, x2 - mx), L = 34;
    head = `M ${x2 - L * Math.cos(ang - 0.5)} ${y2 - L * Math.sin(ang - 0.5)} L ${x2} ${y2} L ${x2 - L * Math.cos(ang + 0.5)} ${y2 - L * Math.sin(ang + 0.5)}`;
  } else if (e.k === 'circle') {
    const {x, y, rx, ry} = e;
    d = `M ${x + rx} ${y} A ${rx} ${ry} 0 1 1 ${x + rx * 0.98} ${y - ry * 0.2}`;
  } else if (e.k === 'strike' || e.k === 'underline') {
    const {x1, y1, x2, y2} = e;
    d = `M ${x1} ${y1} C ${x1 + (x2 - x1) * 0.3} ${y1 - 8} ${x1 + (x2 - x1) * 0.7} ${y2 + 8} ${x2} ${y2}`;
  }
  const color = e.color ?? C.red;
  const len = e.len ?? 2400;
  return (
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0, overflow: 'visible', opacity: outK(t, e)}}>
      <path d={d} fill="none" stroke={color} strokeWidth={e.w ?? 8} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      {head && p > 0.95 && <path d={head} fill="none" stroke={color} strokeWidth={e.w ?? 8} strokeLinecap="round" strokeLinejoin="round" />}
    </svg>
  );
};

const XMark: React.FC<{e: El; t: number}> = ({e, t}) => {
  const [VW, VH] = useWH();
  const r = e.size ?? 120, p1 = eo(t, e.at, 0.18), p2 = eo(t, e.at + 0.15, 0.18);
  return (
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0, opacity: outK(t, e)}}>
      <path d={`M ${e.x - r} ${e.y - r} L ${e.x - r + 2 * r * p1} ${e.y - r + 2 * r * p1}`} stroke={C.red} strokeWidth={26} strokeLinecap="round" />
      {p2 > 0 && <path d={`M ${e.x + r} ${e.y - r} L ${e.x + r - 2 * r * p2} ${e.y - r + 2 * r * p2}`} stroke={C.red} strokeWidth={26} strokeLinecap="round" />}
    </svg>
  );
};

const Chart: React.FC<{e: El; t: number}> = ({e, t}) => {
  const [VW, VH] = useWH();
  const pts: number[][] = e.pts;
  const dd = 'M ' + pts.map((q) => q.join(' ')).join(' L ');
  const dur = e.dur ?? 1.4;
  const color = e.color ?? '#fff';
  return (
    <div style={{position: 'absolute', inset: 0, opacity: outK(t, e)}}>
      <svg width={VW} height={VH} style={{position: 'absolute', inset: 0}}>
        <path d={dd} fill="none" stroke={color} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={3000} strokeDashoffset={3000 * (1 - eio(t, e.at, dur))} />
      </svg>
      {pts.map((q, k) => (t > e.at + (k / pts.length) * dur ? <div key={k} style={{position: 'absolute', left: q[0] - 13, top: q[1] - 13, width: 26, height: 26, borderRadius: 13, background: color, transform: `scale(${spr(t, e.at + (k / pts.length) * dur, 3, 0.5)})`}} /> : null))}
    </div>
  );
};

// Gráfica a color: línea gruesa que sube, área rellena, ejes dibujados y puntos.
const ColorChart: React.FC<{e: El; t: number}> = ({e, t}) => {
  const [VW, VH] = useWH();
  const pts: number[][] = e.pts; const dur = e.dur ?? 1.6;
  const p = eio(t, e.at, dur);
  const x0 = pts[0][0] - 40, yb = Math.max(...pts.map((q) => q[1])) + 60;
  const dd = 'M ' + pts.map((q) => q.join(' ')).join(' L ');
  const area = dd + ` L ${pts[pts.length - 1][0]} ${yb} L ${pts[0][0]} ${yb} Z`;
  return (
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0, opacity: outK(t, e)}}>
      <defs>
        <linearGradient id="cg" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stopColor="#ffc93c" /><stop offset="1" stopColor="#ff3d6e" /></linearGradient>
        <linearGradient id="ca" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor="#ff3d6e" stopOpacity="0.45" /><stop offset="1" stopColor="#ff3d6e" stopOpacity="0" /></linearGradient>
        <clipPath id="cc"><rect x={x0} y="0" width={(pts[pts.length - 1][0] - x0 + 60) * p} height={VH} /></clipPath>
      </defs>
      <path d={`M ${x0} ${pts[0][1] - 260} L ${x0} ${yb} L ${pts[pts.length - 1][0] + 60} ${yb}`} fill="none" stroke="#f3ead8" strokeWidth="6" strokeLinecap="round" opacity={eo(t, e.at - 0.3, 0.3)} />
      <g clipPath="url(#cc)">
        <path d={area} fill="url(#ca)" />
        <path d={dd} fill="none" stroke="url(#cg)" strokeWidth="14" strokeLinecap="round" strokeLinejoin="round" />
        {pts.map((q, k) => <circle key={k} cx={q[0]} cy={q[1]} r="13" fill="#fff" stroke="#ff3d6e" strokeWidth="6" />)}
      </g>
    </svg>
  );
};

// Sombra que entra por un lado y oscurece parte de la escena («el lado oscuro»).
const Shade: React.FC<{e: El; t: number}> = ({e, t}) => {
  const p = eio(t, e.at, e.dur ?? 1.2);
  return <AbsoluteFill style={{background: `linear-gradient(90deg, transparent ${100 - (e.cover ?? 55) * p}%, rgba(8,8,14,0.92) ${100 - (e.cover ?? 55) * p + 12}%)`, opacity: outK(t, e)}} />;
};

// Tira de película con varios cuadros que avanza despacio («tu película es mucho más larga»).
const Film: React.FC<{e: El; t: number}> = ({e, t}) => {
  const [VW, VH] = useWH();
  const srcs: string[] = e.srcs; const fw = e.fw ?? 360, fh = e.fh ?? 230, gap = 26;
  const p = spr(t, e.at, 1.4, 0.5), dx = -(t - e.at) * (e.speed ?? 60);
  const W = srcs.length * (fw + gap) * 2;
  return (
    <div style={{position: 'absolute', left: 0, top: e.y - (fh + 80) / 2, width: VW, height: fh + 80, opacity: outK(t, e) * clamp(p * 1.5), transform: `rotate(${e.rot ?? -3}deg) scale(${0.9 + 0.1 * p})`, background: '#111', boxShadow: '0 30px 50px rgba(0,0,0,0.5)', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: dx % (W / 2), top: 0, width: W, height: '100%'}}>
        {Array.from({length: W / 22}).map((_, k) => <div key={'a' + k} style={{position: 'absolute', left: k * 22 + 4, top: 10, width: 12, height: 18, borderRadius: 3, background: '#f3ead8'}} />)}
        {Array.from({length: W / 22}).map((_, k) => <div key={'b' + k} style={{position: 'absolute', left: k * 22 + 4, bottom: 10, width: 12, height: 18, borderRadius: 3, background: '#f3ead8'}} />)}
        {[...srcs, ...srcs].map((s, k) => <Img key={k} src={staticFile(s)} style={{position: 'absolute', left: k * (fw + gap) + 20, top: 40, width: fw, height: fh, objectFit: 'cover', borderRadius: 6}} />)}
      </div>
    </div>
  );
};

// Hoja con una lista escrita a mano; cada renglón puede tacharse o palomearse en su tiempo.
const List: React.FC<{e: El; t: number}> = ({e, t}) => {
  const p = spr(t, e.at, 1.6, 0.5), o = outK(t, e);
  const w = e.w ?? 860, rowH = e.rowH ?? 104;
  const rows: {text: string; at?: number; mark?: string; markAt?: number}[] = e.rows;
  const h = 150 + rows.length * rowH + 40;
  return (
    <div style={{position: 'absolute', left: e.x - w / 2, top: e.y - h / 2, width: w, height: h, opacity: o, backgroundColor: e.postit ? '#ffe55c' : C.paper, boxShadow: e.postit ? '0 26px 40px rgba(0,0,0,0.28), inset 0 -40px 60px rgba(180,140,0,0.12)' : '0 30px 60px rgba(0,0,0,0.3)', transform: `rotate(${(e.rot ?? -2) + (1 - p) * 8}deg) translateY(${(1 - p) * 1000}px)`, backgroundImage: e.postit ? 'linear-gradient(180deg, rgba(255,255,255,0.25) 0%, rgba(255,255,255,0) 40%, rgba(160,120,0,0.12) 100%)' : 'linear-gradient(rgba(70,110,200,0.25) 2px, transparent 2px)', backgroundSize: e.postit ? '100% 100%' : `100% ${rowH}px`, backgroundPosition: e.postit ? '0 0' : '0 46px'}}>
      {e.postit && <div style={{position: 'absolute', left: '50%', top: -26, width: 220, height: 56, transform: 'translateX(-50%) rotate(-3deg)', background: 'rgba(255,255,255,0.55)', boxShadow: '0 2px 6px rgba(0,0,0,0.15)'}} />}
      {e.title && <div style={{position: 'absolute', left: 50, top: 34, fontFamily: F.anton, fontSize: 62, color: C.ink, letterSpacing: 3}}>{e.title}</div>}
      {rows.map((r, k) => {
        const ra = r.at ?? e.at;
        const n = Math.floor(clamp((t - ra) * 26, 0, r.text.length));
        const top = 150 + k * rowH;
        const mp = r.markAt != null ? eio(t, r.markAt, 0.35) : 0;
        return (
          <div key={k} style={{position: 'absolute', left: 90, top, height: rowH, display: 'flex', alignItems: 'center', fontFamily: F.hand, fontSize: 64, color: C.blue}}>
            {r.text.slice(0, n)}
            {r.mark === 'strike' && mp > 0 && <div style={{position: 'absolute', left: -10, top: rowH / 2, width: `${mp * 105}%`, height: 9, background: C.red, borderRadius: 5, transform: 'rotate(-2deg)'}} />}
            {r.mark === 'star' && mp > 0 && <span style={{marginLeft: 22, fontFamily: F.emoji, fontSize: 54, display: 'inline-block', transform: `scale(${spr(t, r.markAt!, 3, 0.5)})`}}>⭐</span>}
            {r.mark === 'check' && mp > 0 && <div style={{position: 'absolute', left: -70, top: rowH / 2 - 40, fontFamily: F.marker, fontSize: 70, color: C.green, transform: `scale(${spr(t, r.markAt!, 3, 0.5)})`}}>✓</div>}
          </div>
        );
      })}
    </div>
  );
};

const Bubble: React.FC<{e: El; t: number}> = ({e, t}) => {
  const s = spr(t, e.at, 2.2, 0.45) * outK(t, e);
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%,-50%) scale(${s}) rotate(${e.rot ?? -3}deg)`, background: '#fff', border: `6px solid ${C.ink}`, borderRadius: 56, padding: '20px 54px', fontFamily: F.marker, fontSize: e.size ?? 80, color: C.ink, whiteSpace: 'nowrap', boxShadow: '0 14px 0 rgba(0,0,0,0.15)'}}>
      {e.text}
    </div>
  );
};

const Emo: React.FC<{e: El; t: number}> = ({e, t}) => {
  const s = spr(t, e.at, 2.4, 0.42) * outK(t, e);
  return <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%,-50%) scale(${s}) rotate(${(e.rot ?? 0) + Math.sin(t * 1.6 + e.x) * 4}deg)`, fontFamily: F.emoji, fontSize: e.size ?? 160, lineHeight: 1, filter: STICKER}}>{e.e}</div>;
};

// Dibujitos propios: cronómetro, signo de pregunta, casillas, sol, nube, corazón, puerta con luz, líneas de velocidad.
const Doodle: React.FC<{e: El; t: number; light: boolean}> = ({e, t, light}) => {
  const s = spr(t, e.at, 2.2, 0.45) * outK(t, e) * (1 + (e.grow ?? 0) * eio(t, e.at + 0.3, e.growDur ?? 4));
  const ink = e.color ?? (light ? C.ink : C.cream);
  const z = e.size ?? 220;
  let g: React.ReactNode = null;
  switch (e.name) {
    case 'cronometro': {
      const a = clamp((t - e.at) / (e.run ?? 3)) * 360;
      g = (<g><circle r="80" fill="none" stroke={ink} strokeWidth="10" /><rect x="-14" y="-112" width="28" height="22" rx="6" fill={ink} /><line x1="0" y1="0" x2={70 * Math.sin((a * Math.PI) / 180)} y2={-70 * Math.cos((a * Math.PI) / 180)} stroke={C.red} strokeWidth="9" strokeLinecap="round" /><circle r="9" fill={ink} /></g>);
      break;
    }
    case 'pregunta': g = <text x="0" y="60" textAnchor="middle" fontFamily="Permanent Marker" fontSize="190" fill={e.color ?? C.red}>?</text>; break;
    case 'casillas': {
      const checks: number[] = e.checks ?? [];
      g = (<g>{[0, 1, 2].map((k) => (<g key={k} transform={`translate(${(k - 1) * 120} 0)`}><rect x="-40" y="-40" width="80" height="80" rx="8" fill="none" stroke={ink} strokeWidth="8" />{checks[k] != null && t > checks[k] && <path d="M -26 0 L -6 22 L 30 -26" fill="none" stroke={C.green} strokeWidth="12" strokeLinecap="round" strokeDasharray="120" strokeDashoffset={120 * (1 - eo(t, checks[k], 0.3))} />}</g>))}</g>);
      break;
    }
    case 'sol': g = (<g transform={`rotate(${t * 25})`}>{Array.from({length: 12}).map((_, k) => <line key={k} x1="0" y1="-80" x2="0" y2="-118" stroke={C.yellow} strokeWidth="12" strokeLinecap="round" transform={`rotate(${k * 30})`} />)}<circle r="62" fill={C.yellow} /></g>); break;
    case 'nube': g = (<g><path d="M -90 30 Q -120 -20 -60 -40 Q -40 -100 20 -70 Q 80 -100 100 -30 Q 140 0 100 40 Z" fill="#6b7280" stroke={ink} strokeWidth="6" /><path d="M -10 50 L -30 100 L 0 95 L -20 140" fill="none" stroke={C.yellow} strokeWidth="10" strokeLinecap="round" /></g>); break;
    case 'lluvia': {
      // nube de tormenta más realista (bolitas con degradado y sombra) con gotas que caen sin parar hasta `rain` unidades
      const id = `ll${Math.round(e.x)}_${Math.round(e.y)}`, L = e.rain ?? 260, tt = Math.max(0, t - e.at - 0.25);
      const puffs: [number, number, number][] = [[-75, 10, 52], [-30, -22, 62], [30, -30, 66], [82, 2, 50], [0, 20, 58], [-110, 30, 36], [115, 30, 36]];
      g = (<g><defs><radialGradient id={id} cx="40%" cy="30%" r="75%"><stop offset="0%" stopColor="#c9ced8" /><stop offset="55%" stopColor="#7d8594" /><stop offset="100%" stopColor="#4b5260" /></radialGradient>
        <filter id={`${id}b`} x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2" /></filter></defs>
        <g opacity={clamp(tt * 3)}>{Array.from({length: 26}).map((_, k) => {
          const x = -120 + ((k * 37) % 240), sp = 380 + (k % 5) * 40, ph = (k * 0.137) % 1;
          const y = 40 + (((tt * sp) / L + ph) % 1) * L;
          return <line key={k} x1={x} y1={y} x2={x - 6} y2={y + 26} stroke="#9ec3ff" strokeOpacity={0.85} strokeWidth="5" strokeLinecap="round" />;
        })}</g>
        <ellipse cx="0" cy="58" rx="150" ry="22" fill="rgba(0,0,0,0.18)" filter={`url(#${id}b)`} />
        <g filter={`url(#${id}b)`}>{puffs.map(([x, y, r], k) => <circle key={k} cx={x} cy={y + Math.sin(t * 1.4 + k) * 2} r={r} fill={`url(#${id})`} />)}</g></g>);
      break;
    }
    case 'corazon': g = <path d="M 0 60 C -120 -20 -60 -110 0 -40 C 60 -110 120 -20 0 60 Z" fill={e.color ?? '#ff5d8f'} stroke={ink} strokeWidth="6" transform={`scale(${1 + 0.06 * Math.sin(t * 6)})`} />; break;
    case 'puerta': g = (<g><rect x="-70" y="-110" width="140" height="220" fill="#fff6c9" opacity={0.9} /><rect x="-70" y="-110" width="140" height="220" fill="none" stroke={ink} strokeWidth="8" /><path d={`M -70 -110 L ${-70 + 100 * (1 - eo(t, e.at + 0.4, 1))} -90 L ${-70 + 100 * (1 - eo(t, e.at + 0.4, 1))} 130 L -70 110 Z`} fill="#7a4b2a" stroke={ink} strokeWidth="6" /></g>); break;
    case 'velocidad': g = (<g>{[0, 1, 2, 3].map((k) => <line key={k} x1={-120} y1={-60 + k * 40} x2={60 - k * 20} y2={-60 + k * 40} stroke={ink} strokeWidth="8" strokeLinecap="round" />)}</g>); break;
    case 'igual': g = (<g><line x1="-60" y1="-20" x2="60" y2="-20" stroke={ink} strokeWidth="14" strokeLinecap="round" /><line x1="-60" y1="20" x2="60" y2="20" stroke={ink} strokeWidth="14" strokeLinecap="round" /></g>); break;
    case 'escalera': g = (<g><line x1="-60" y1="-140" x2="-60" y2="140" stroke={ink} strokeWidth="9" /><line x1="60" y1="-140" x2="60" y2="140" stroke={ink} strokeWidth="9" />{[0, 1, 2, 3, 4].map((k) => <line key={k} x1="-60" y1={-110 + k * 55} x2="60" y2={-110 + k * 55} stroke={ink} strokeWidth="9" />)}</g>); break;
    case 'medidor': {
      // medidor con aguja que sube despacio (de la zona verde a la roja)
      const ang = -80 + clamp((t - e.at - 0.4) / (e.run ?? 4)) * (e.to ?? 120);
      g = (<g><path d="M -120 40 A 120 120 0 0 1 120 40" fill="none" stroke={ink} strokeWidth="10" strokeLinecap="round" />
        <path d="M -100 40 A 100 100 0 0 1 -50 -46.6" fill="none" stroke={C.green} strokeWidth="16" /><path d="M -50 -46.6 A 100 100 0 0 1 50 -46.6" fill="none" stroke={C.yellow} strokeWidth="16" /><path d="M 50 -46.6 A 100 100 0 0 1 100 40" fill="none" stroke={C.red} strokeWidth="16" />
        <line x1="0" y1="40" x2={95 * Math.sin((ang * Math.PI) / 180)} y2={40 - 95 * Math.cos((ang * Math.PI) / 180)} stroke={ink} strokeWidth="9" strokeLinecap="round" /><circle cx="0" cy="40" r="13" fill={ink} /></g>);
      break;
    }
    case 'ciclo': {
      // círculo de 4 flechas (el círculo de las expectativas); cada flecha aparece en su tiempo (checks) y el círculo puede girar y acelerar
      const tt = Math.max(0, t - e.at), rot = (e.spin ?? 0) * tt + (e.accel ?? 0) * tt * tt;
      const ck: (number | null)[] = e.checks ?? [e.at, e.at, e.at, e.at];
      g = (<g transform={`rotate(${rot})`}>{[0, 1, 2, 3].map((k) => {
        const a0 = (k * 90 - 80) * Math.PI / 180, a1 = (k * 90 - 10) * Math.PI / 180, R = 100;
        const x0 = R * Math.cos(a0), y0 = R * Math.sin(a0), x1 = R * Math.cos(a1), y1 = R * Math.sin(a1);
        const pk = ck[k] == null ? 0 : eio(t, ck[k]!, 0.45);
        const hx = x1 - 22 * Math.cos(a1 - 1.1), hy = y1 - 22 * Math.sin(a1 - 1.1), gx = x1 - 22 * Math.cos(a1 + 0.5 + Math.PI / 2), gy = y1 - 22 * Math.sin(a1 + 0.5 + Math.PI / 2);
        return (<g key={k} opacity={pk > 0 ? 1 : 0}><path d={`M ${x0} ${y0} A ${R} ${R} 0 0 1 ${x1} ${y1}`} fill="none" stroke={e.color ?? C.red} strokeWidth="11" strokeLinecap="round" strokeDasharray="200" strokeDashoffset={200 * (1 - pk)} />
          {pk > 0.95 && <path d={`M ${hx} ${hy} L ${x1} ${y1} L ${gx} ${gy}`} fill="none" stroke={e.color ?? C.red} strokeWidth="11" strokeLinecap="round" strokeLinejoin="round" />}</g>);
      })}</g>);
      break;
    }
    case 'brote': {
      // brote que crece: tallo que se dibuja y dos hojas que se abren
      const gr = eio(t, e.at + 0.2, e.run ?? 1.6), l1 = spr(t, e.at + (e.run ?? 1.6) * 0.55, 2.4, 0.5), l2 = spr(t, e.at + (e.run ?? 1.6) * 0.8, 2.4, 0.5);
      g = (<g><path d="M -70 110 Q 0 96 70 110" fill="none" stroke="#7a4b2a" strokeWidth="12" strokeLinecap="round" />
        <path d="M 0 108 C -6 60 8 20 0 -60" fill="none" stroke="#3aa35b" strokeWidth="11" strokeLinecap="round" strokeDasharray="190" strokeDashoffset={190 * (1 - gr)} />
        <path d="M 0 -20 C -30 -40 -70 -40 -80 -10 C -50 0 -20 -2 0 -20 Z" fill="#4cc36e" stroke={ink} strokeWidth="5" transform={`scale(${l1})`} style={{transformOrigin: '0px -20px'}} />
        <path d="M 0 -55 C 30 -80 70 -78 82 -48 C 50 -36 22 -38 0 -55 Z" fill="#4cc36e" stroke={ink} strokeWidth="5" transform={`scale(${l2})`} style={{transformOrigin: '0px -55px'}} /></g>);
      break;
    }
    case 'calendario': {
      // calendario con días que se tachan con X roja (checks)
      const ck: (number | null)[] = e.checks ?? [];
      g = (<g><rect x="-130" y="-110" width="260" height="220" rx="14" fill="#fffdf6" stroke={ink} strokeWidth="7" /><rect x="-130" y="-110" width="260" height="48" rx="14" fill={C.red} />
        {Array.from({length: 12}).map((_, k) => { const cx = -95 + (k % 4) * 63, cy = -35 + Math.floor(k / 4) * 50; const c = ck[k];
          return (<g key={k}><rect x={cx - 22} y={cy - 18} width="44" height="36" rx="5" fill="none" stroke="#c9c2b0" strokeWidth="3" />
            {c != null && t > c && <g stroke={C.red} strokeWidth="7" strokeLinecap="round"><line x1={cx - 16} y1={cy - 13} x2={cx - 16 + 32 * eo(t, c, 0.15)} y2={cy - 13 + 26 * eo(t, c, 0.15)} /><line x1={cx + 16} y1={cy - 13} x2={cx + 16 - 32 * eo(t, c + 0.1, 0.15)} y2={cy - 13 + 26 * eo(t, c + 0.1, 0.15)} /></g>}</g>); })}</g>);
      break;
    }
    case 'trebol': g = (<g>{[0, 90, 180, 270].map((r) => <circle key={r} cx={0} cy={-38} r="34" fill="#3aa35b" stroke={ink} strokeWidth="5" transform={`rotate(${r})`} />)}<path d="M 0 0 Q 10 60 -10 110" stroke="#3aa35b" strokeWidth="10" fill="none" /></g>); break;
    default: g = null;
  }
  return (
    <svg width={z} height={z} viewBox="-150 -150 300 300" style={{position: 'absolute', left: e.x - z / 2, top: e.y - z / 2, transform: `scale(${s}) rotate(${e.rot ?? 0}deg)`, overflow: 'visible'}}>{g}</svg>
  );
};

const Elem: React.FC<{e: El; t: number; light: boolean}> = ({e, t, light}) => {
  if (!vis(t, e)) return null;
  switch (e.k) {
    case 'card': return <Card e={e} t={t} />;
    case 'note': return <Note e={e} t={t} />;
    case 'cut': return <Cut e={e} t={t} />;
    case 'tu': return <Tu e={e} t={t} />;
    case 'hand': case 'marker': return <Write e={e} t={t} light={light} />;
    case 'title': return <Title e={e} t={t} light={light} />;
    case 'stamp': return <Stamp e={e} t={t} />;
    case 'arrow': case 'circle': case 'strike': case 'underline': case 'path': return <Stroke e={e} t={t} />;
    case 'x': return <XMark e={e} t={t} />;
    case 'chart': return <Chart e={e} t={t} />;
    case 'colorchart': return <ColorChart e={e} t={t} />;
    case 'shade': return <Shade e={e} t={t} />;
    case 'film': return <Film e={e} t={t} />;
    case 'list': return <List e={e} t={t} />;
    case 'bubble': return <Bubble e={e} t={t} />;
    case 'emo': return <Emo e={e} t={t} />;
    case 'doodle': return <Doodle e={e} t={t} light={light} />;
    default: return null;
  }
};

// ───────────────────────── ESCENAS Y TRANSICIONES ─────────────────────────
const SceneView: React.FC<{sc: Scene; T: number}> = ({sc, T}) => {
  const t = T - sc.start, d = sc.end - sc.start;
  const z = 1 + (sc.cam ?? 0.03) * eio(t, 0, d);
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <Background bg={sc.bg} t={t} d={d} id={`s${sc.n}`} />
      <AbsoluteFill style={{transform: `scale(${z})`}}>
        {sc.els.map((e, i) => <Elem key={i} e={e} t={T} light={sc.light} />)}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const trStyle = (type: string, p: number, VW = 1920, VH = 1080): React.CSSProperties => {
  switch (type) {
    case 'slide': return {transform: `translateX(${(1 - p) * VW}px) rotate(${(1 - p) * 3}deg)`, boxShadow: '-40px 0 60px rgba(0,0,0,0.5)'};
    case 'whip': return {transform: `translateX(${(1 - p) * -VW}px)`, filter: `blur(${(1 - p) * 20}px)`};
    case 'up': return {transform: `translateY(${(1 - p) * VH}px)`, boxShadow: '0 -40px 60px rgba(0,0,0,0.5)'};
    case 'page': return {transform: `perspective(2200px) rotateY(${(1 - p) * -95}deg)`, transformOrigin: '0% 50%'};
    case 'zoom': return {transform: `scale(${0.6 + 0.4 * p})`, opacity: p};
    case 'iris': return {clipPath: `circle(${p * 120}% at 50% 50%)`};
    case 'rasgado': {
      // hoja que se rasga: la escena nueva entra por la izquierda con un borde irregular
      const X = p * (VW + 160) - 80, N = 28;
      const edge = Array.from({length: N + 1}).map((_, k) => `${X + (hash(k * 7.1) - 0.5) * 70 + Math.sin(k * 1.7) * 18}px ${(k / N) * VH}px`);
      return {clipPath: `polygon(0 0, ${edge.join(', ')}, 0 ${VH}px)`};
    }
    case 'dissolve': default: return {opacity: p};
  }
};

export const CollageTrack: React.FC<{plan: Plan}> = ({plan}) => {
  useFonts(plan.fonts);
  const frame = useCurrentFrame();
  const {fps, width: VW, height: VH} = useVideoConfig();
  const T = frame / fps;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {plan.scenes.map((sc, i) => {
        const next = plan.scenes[i + 1];
        const until = next ? next.start + next.tr.dur + 0.1 : plan.duration;
        const from = Math.max(0, Math.round(sc.start * fps));
        const dur = Math.max(1, Math.round(until * fps) - from);
        if (frame < from || frame >= from + dur) return null;
        const since = T - sc.start;
        const inTr = i > 0 && since < sc.tr.dur;
        const p = inTr ? eio(since, 0, sc.tr.dur) : 1;
        const flash = sc.tr.type === 'flash' && inTr ? 1 - p : 0;
        return (
          <Sequence key={i} from={from} durationInFrames={dur} layout="none">
            <AbsoluteFill style={inTr && sc.tr.type !== 'flash' ? trStyle(sc.tr.type, p, VW, VH) : undefined}>
              <SceneView sc={sc} T={T} />
              {flash > 0 && <AbsoluteFill style={{background: '#fff', opacity: flash}} />}
            </AbsoluteFill>
          </Sequence>
        );
      })}
      {plan.grain && (
        <AbsoluteFill style={{pointerEvents: 'none', backgroundImage: `url(${staticFile(plan.grain.src)})`, backgroundSize: `${plan.grain.size ?? 1400}px auto`, backgroundPosition: `${Math.round(hash(Math.floor(frame / 3)) * 600)}px ${Math.round(hash(Math.floor(frame / 3) + 0.37) * 400)}px`, mixBlendMode: 'overlay', opacity: plan.grain.op ?? 0.22}} />
      )}
    </AbsoluteFill>
  );
};
