// Motor del estilo «editorial» (CLAUDE.md, «Estilo de edición», desde el 8.º video). Tipo Vox:
// fondo negro con textura en cada escena, recortes con contorno blanco y sombra dura y corta, fotos con esquinas rectas
// (orilla rasgada, fotocopia o cinta), tipografía con intención (Anton para impactos, DM Serif Display para lo poético,
// Caveat para notas), doodles a mano en blanco/amarillo/naranja, gráficas, mapas y un marcador mecánico.
// Corte directo por defecto; la cámara solo se mueve para seguir algo. El grano es apenas perceptible y va quieto
// (decisión del creador, 8.º video: nada de polvo ni rayones de película encima).
import React from 'react';
import {AbsoluteFill, Freeze, Img, Loop, OffthreadVideo, Sequence, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {clamp, eio, eo, hash, lerp, spr} from './kit';

export const P = {yellow: '#f6d208', red: '#d3121b', black: '#111111', white: '#ffffff', gray: '#777777', orange: '#e65b25', green: '#244a3a', ink: '#111111',
  postit: '#f6d208', kraft: '#c9a46c', aged: '#e9dcc0', paper: '#f2ede2'};
const F = {anton: 'Anton, Impact, sans-serif', serif: '"DM Serif Display", Georgia, serif', hand: 'Caveat, cursive'};
const STICK = 'drop-shadow(4px 0 0 #fff) drop-shadow(-4px 0 0 #fff) drop-shadow(0 4px 0 #fff) drop-shadow(0 -4px 0 #fff) drop-shadow(9px 11px 0 rgba(0,0,0,0.55))';
const HARD = 'drop-shadow(9px 11px 0 rgba(0,0,0,0.5))';

export type El = {k: string; at: number; out?: number; [key: string]: any};
export type Bg = {tex?: string; light?: boolean; video?: string; off?: number; img?: string; dim?: number; blur?: number; fade?: number};
export type Scene = {n: number; start: number; end: number; bg: Bg; tr?: {type: string; dur: number}; cam?: number[]; els: El[]};
export type Plan = {duration: number; audioEnd: number; scenes: Scene[]; fonts?: Record<string, string>; grainOp?: number};

const useWH = () => { const {width, height} = useVideoConfig(); return [width, height] as const; };
const col = (c: string | undefined, light: boolean, dflt?: string) => {
  const v = c ?? dflt ?? 'auto';
  if (v === 'auto') return light ? P.ink : P.white;
  return (P as any)[v] ?? v;
};

export const useFonts = (extra?: Record<string, string>) => {
  const [h] = React.useState(() => delayRender('fuentes editorial'));
  React.useEffect(() => {
    const fs = [
      new FontFace('Anton', `url(${staticFile('canal/fonts/anton-regular.ttf')})`),
      new FontFace('Caveat', `url(${staticFile('canal/fonts/caveat-700.woff2')})`),
      new FontFace('DM Serif Display', `url(${staticFile('canal/fonts/dm-serif-display-400.woff2')})`),
      ...Object.entries(extra ?? {}).map(([fam, src]) => new FontFace(fam, `url(${staticFile(src)})`)),
    ];
    Promise.all(fs.map((f) => f.load().then((x) => document.fonts.add(x)))).then(() => continueRender(h));
  }, [h]);
};

// ───────────── utilidades de forma ─────────────
// Orilla rasgada: polígono con picos irregulares en los cuatro lados (en %), siempre igual para la misma semilla.
const torn = (seed: number, amp = 1.6, n = 26) => {
  const pts: string[] = [];
  const j = (k: number) => hash(seed * 13.7 + k * 3.1) * amp;
  for (let i = 0; i <= n; i++) pts.push(`${(i / n) * 100}% ${j(i)}%`);
  for (let i = 0; i <= n; i++) pts.push(`${100 - j(i + 40)}% ${(i / n) * 100}%`);
  for (let i = n; i >= 0; i--) pts.push(`${(i / n) * 100}% ${100 - j(i + 80)}%`);
  for (let i = n; i >= 0; i--) pts.push(`${j(i + 120)}% ${(i / n) * 100}%`);
  return `polygon(${pts.join(',')})`;
};
// Línea a mano: puntos con un temblor pequeño, como trazo de marcador.
const rough = (pts: number[][], seed: number, amp = 3) => {
  const out: number[][] = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
    const steps = Math.max(2, Math.round(Math.hypot(x2 - x1, y2 - y1) / 40));
    for (let s = 0; s < steps; s++) {
      const t = s / steps;
      out.push([lerp(x1, x2, t) + (hash(seed + i * 7 + s) - 0.5) * amp, lerp(y1, y2, t) + (hash(seed + i * 11 + s + 0.5) - 0.5) * amp]);
    }
  }
  out.push(pts[pts.length - 1]);
  return 'M ' + out.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' L ');
};
const ellipse = (cx: number, cy: number, rx: number, ry: number, seed: number) => {
  const pts: number[][] = [];
  const turns = 1.12, a0 = -2.2 + hash(seed) * 0.6;
  for (let i = 0; i <= 44; i++) {
    const a = a0 + (i / 44) * Math.PI * 2 * turns, r = 1 + (hash(seed + i) - 0.5) * 0.05 + (i / 44) * 0.06;
    pts.push([cx + Math.cos(a) * rx * r, cy + Math.sin(a) * ry * r]);
  }
  return 'M ' + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' L ');
};

// Texto que se escribe de izquierda a derecha. Al terminar NO queda ningún recorte: la letra manuscrita sobresale de su caja
// y un recorte al ras le come el último trazo (error del 8.º video).
const escribe = (wp: number, izq = 5) => (wp >= 1 ? undefined : `inset(-40% ${(1 - wp) * 112 - 12}% -40% -${izq}%)`);

// Entrada y salida de un elemento: devuelve opacidad y transformación.
const motion = (e: El, T: number, seed: number) => {
  const t = T - e.at;
  const kind = e.enter ?? 'pop';
  let op = 1, dx = 0, dy = 0, sc = 1, rot = 0;
  if (t < 0) return null;
  if (kind === 'drop') { const s = spr(T, e.at, 1.8, 0.42); dy = (1 - s) * -380; rot = (1 - s) * (hash(seed) - 0.5) * 30; op = clamp(t / 0.08); }
  else if (kind === 'tape' || kind === 'pop') { const s = spr(T, e.at, 2.6, 0.5); sc = lerp(kind === 'tape' ? 1.08 : 0.7, 1, s); op = clamp(t / 0.1); }
  else if (kind.startsWith('slide')) {
    const s = eo(T, e.at, e.dur ?? 0.55), d = kind.slice(6);
    dx = d === 'l' ? (s - 1) * 1400 : d === 'r' ? (1 - s) * 1400 : 0; dy = d === 'b' ? (1 - s) * 1100 : d === 't' ? (s - 1) * 1100 : 0;
  } else if (kind === 'fade') op = eio(T, e.at, e.dur ?? 0.8);
  else if (kind === 'none') op = 1;
  if (e.out != null && T > e.out) {
    const o = eio(T, e.out, 0.3);
    if (e.exit === 'r') dx += o * 1500; else if (e.exit === 'l') dx -= o * 1500; else if (e.exit === 't') dy -= o * 1200; else op *= 1 - o;
    if (o >= 1) return null;
  }
  // se queda vivo: flota apenas
  if (e.float !== false) { dy += Math.sin(T * 0.9 + seed * 6) * 3.5; rot += Math.sin(T * 0.6 + seed * 3) * 0.35; }
  return {op, tr: `translate(${dx}px, ${dy}px) scale(${sc}) rotate(${rot}deg)`};
};

const extra = (e: El, T: number) => {
  let tr = '';
  if (e.rotAt != null) tr += ` rotate(${lerp(0, e.rotTo ?? -5, eio(T, e.rotAt, 0.4))}deg)`;
  if (e.moveAt != null) { const p = eio(T, e.moveAt, e.moveDur ?? 1); tr += ` translate(${e.move[0] * p}px, ${e.move[1] * p}px)`; }
  if (e.grow != null && e.k !== 'doodle') { const p = e.growDur ? eio(T, e.grow, e.growDur) : spr(T, e.grow, 2.2, 0.45); tr += ` scale(${lerp(e.growFrom ?? 1, e.growTo ?? 1.5, p)})`; }
  if (e.spin) tr += ` rotate(${Math.sin(T * 0.5) * e.spin}deg)`;
  return tr;
};

const Tape: React.FC<{x: number; y: number; w?: number; rot?: number; seed: number; op?: number}> = ({x, y, w = 150, rot = 0, seed, op = 1}) => (
  <div style={{position: 'absolute', left: x - w / 2, top: y - 20, width: w, height: 40, transform: `rotate(${rot + (hash(seed) - 0.5) * 10}deg)`, opacity: op,
    background: 'linear-gradient(180deg, rgba(236,226,196,0.82), rgba(222,210,176,0.78))', boxShadow: '0 1px 0 rgba(0,0,0,0.15)',
    clipPath: 'polygon(0 6%, 4% 0, 8% 8%, 12% 0, 88% 0, 92% 9%, 96% 0, 100% 7%, 100% 94%, 96% 100%, 92% 90%, 88% 100%, 12% 100%, 8% 92%, 4% 100%, 0 93%)'}} />
);

// ───────────── elementos ─────────────
const Cut: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  const m = motion(e, T, seed); if (!m) return null;
  const h = e.h ?? 400;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%, -50%) ${m.tr}${extra(e, T)} rotate(${e.rot ?? 0}deg)`, opacity: m.op}}>
      {e.half ? (
        // boleto que se rompe en dos: cada mitad se separa y gira en «splitAt»
        <div style={{clipPath: e.half === 'l' ? 'polygon(0 0, 52% 0, 47% 30%, 53% 55%, 46% 80%, 50% 100%, 0 100%)' : 'polygon(52% 0, 100% 0, 100% 100%, 50% 100%, 46% 80%, 53% 55%, 47% 30%)',
          transform: `translateX(${(e.half === 'l' ? -1 : 1) * eio(T, e.splitAt ?? 1e9, 0.5) * 70}px) rotate(${(e.half === 'l' ? -1 : 1) * eio(T, e.splitAt ?? 1e9, 0.5) * 9}deg)`}}>
          <Img src={staticFile(e.src)} style={{height: h, display: 'block', filter: HARD}} />
        </div>
      ) : <Img src={staticFile(e.src)} style={{height: e.w ? undefined : h, width: e.w, display: 'block', filter: e.outline === false ? HARD : STICK, transform: e.flip ? 'scaleX(-1)' : undefined}} />}
      {e.tape && <Tape x={(e.tapeX ?? 0.5) * (e.w ?? h * (e.ar ?? 1))} y={-6} seed={seed} op={clamp((T - e.at - 0.12) / 0.08)} />}
    </div>
  );
};

const Photo: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed}) => {
  const m = motion(e, T, seed); if (!m) return null;
  const {w = 800, h = 500} = e;
  const clip = e.torn ? torn(seed + 1, 1.4) : undefined;
  const inner = e.video ? (
    <OffthreadVideo src={staticFile(e.src)} muted startFrom={Math.round((e.off ?? 0) * 30)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
  ) : (
    <Img src={staticFile(e.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: e.pos ?? 'center'}} />
  );
  const zoom = e.kb ? 1 + clamp((T - e.at) / 12) * e.kb : 1;
  return (
    <div style={{position: 'absolute', left: e.x - w / 2, top: e.y - h / 2, width: w, height: h, transform: `${m.tr} rotate(${e.rot ?? 0}deg)`, opacity: m.op, filter: HARD}}>
      <div style={{position: 'absolute', inset: e.torn ? -10 : -9, background: e.border ?? P.paper, clipPath: clip}} />
      <div style={{position: 'absolute', inset: 0, overflow: 'hidden', clipPath: clip, background: '#222'}}>
        <div style={{width: '100%', height: '100%', transform: `scale(${zoom})`, filter: e.copy ? 'grayscale(0.15) contrast(1.35) brightness(1.02)' : undefined}}>{inner}</div>
        {e.copy && <AbsoluteFill style={{backgroundImage: `url(${staticFile('rico8/texturas/grano.png')})`, backgroundSize: '700px', mixBlendMode: 'multiply', opacity: 0.14}} />}
      </div>
      {e.tape !== false && !e.torn && <><Tape x={w * 0.18} y={-4} rot={-14} seed={seed} op={clamp((T - e.at - 0.15) / 0.08)} /><Tape x={w * 0.84} y={h + 2} rot={-12} seed={seed + 2} op={clamp((T - e.at - 0.22) / 0.08)} /></>}
      {e.cover && e.cover.map((c: number[], i: number) => <Tape key={i} x={c[0] * w} y={c[1] * h} w={c[2] * w} rot={c[3] ?? -8} seed={seed + 5 + i} />)}
    </div>
  );
};

const Pers: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  const m = motion(e, T, seed); if (!m) return null;
  const {fps} = useVideoConfig();
  const h = e.h ?? 640;
  const style: React.CSSProperties = {height: h, width: e.w, display: 'block', filter: HARD, transform: e.flip ? 'scaleX(-1)' : undefined};
  let inner: React.ReactNode;
  if (String(e.src).endsWith('.webm')) {
    const len = Math.round((e.len ?? 4) * fps);
    const local = Math.max(0, Math.round((T - e.at) * fps));
    const vid = <OffthreadVideo src={staticFile(e.src)} transparent muted style={{...style, width: e.w ?? h * (e.ar ?? 1)}} />;
    inner = e.once ? (local >= len - 1 ? <Freeze frame={len - 2}>{vid}</Freeze> : vid) : <Loop durationInFrames={len} layout="none">{vid}</Loop>;
    inner = <Sequence from={Math.round(e.at * fps)} layout="none">{inner}</Sequence>;
  } else inner = <Img src={staticFile(e.src)} style={style} />;
  return <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%, -50%) ${m.tr}`, opacity: m.op}}>{inner}</div>;
};

// Texto de impacto (Anton): entra de golpe, se escribe o se destapa. Con «hl» va sobre una franja amarilla.
const Impact: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  const t = T - e.at; if (t < 0) return null;
  if (e.out != null && T > e.out + 0.3) return null;
  const outO = e.out != null && T > e.out ? 1 - eio(T, e.out, 0.3) : 1;
  const size = e.size ?? 120;
  const anim = e.enter ?? 'slam';
  let text: string = e.text, sc = 1, op = 1, clipR = 0;
  if (anim === 'type') text = e.text.slice(0, Math.ceil(clamp(t / (e.dur ?? Math.max(0.35, e.text.length * 0.045))) * e.text.length));
  else if (anim === 'slam') { const s = spr(T, e.at, 3, 0.55); sc = lerp(1.35, 1, s); op = clamp(t / 0.07); }
  else if (anim === 'wipe') clipR = 100 - eo(T, e.at, e.dur ?? 0.45) * 100;
  const align = e.align ?? 'left';
  const tx = align === 'left' ? '0' : align === 'right' ? '-100%' : '-50%';
  const color = e.hl ? (e.hlInk ?? P.ink) : col(e.color, light);
  const hlP = e.hl ? eo(T, e.at, 0.3) : 0;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(${tx}, -50%) rotate(${e.rot ?? 0}deg) scale(${sc})`, transformOrigin: align, opacity: op * outO,
      clipPath: clipR ? `inset(-20% ${clipR}% -20% -5%)` : undefined}}>
      {e.hl && <div style={{position: 'absolute', left: -size * 0.14, right: -size * 0.14, top: '-13%', bottom: '-7%', background: (P as any)[e.hl] ?? e.hl, transformOrigin: 'left', transform: `scaleX(${hlP}) skewX(-4deg)`}} />}
      <div style={{position: 'relative', fontFamily: F.anton, fontSize: size, lineHeight: e.lh ?? 1.02, color, whiteSpace: e.maxW ? 'normal' : 'pre', width: e.maxW, textAlign: align as any, letterSpacing: 0.5,
        textShadow: e.hl || light ? undefined : '4px 5px 0 rgba(0,0,0,0.55)'}}>
        {e.acc ? text.split(' ').map((w, i) => <span key={i} style={{color: e.acc.includes(w) ? col(e.accColor ?? 'yellow', light) : undefined}}>{w}{' '}</span>) : text}
      </div>
    </div>
  );
};

// Frase poética (serif): aparece palabra por palabra, despacio.
const Serif: React.FC<{e: El; T: number; light: boolean}> = ({e, T, light}) => {
  if (T < e.at) return null;
  if (e.out != null && T > e.out + 0.4) return null;
  const outO = e.out != null && T > e.out ? 1 - eio(T, e.out, 0.4) : 1;
  const words: string[] = e.text.split(' ');
  const per = e.per ?? 0.28;
  const align = e.align ?? 'left';
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, width: e.maxW ?? 900, transform: `translate(${align === 'left' ? '0' : align === 'right' ? '-100%' : '-50%'}, -50%)`, opacity: outO,
      fontFamily: F.serif, fontSize: e.size ?? 76, lineHeight: 1.18, color: col(e.color, light), textAlign: align as any, fontStyle: e.italic ? 'italic' : undefined}}>
      {words.map((w, i) => {
        const wt = (e.times && e.times[i] != null) ? e.times[i] : e.at + i * per;
        const p = eo(T, wt, 0.5);
        return <span key={i} style={{opacity: p, display: 'inline-block', transform: `translateY(${(1 - p) * 14}px)`, marginRight: '0.26em', color: e.acc && e.acc.includes(w) ? col(e.accColor ?? 'yellow', light) : undefined}}>{w}</span>;
      })}
    </div>
  );
};

// Nota a mano (Caveat): sola o sobre un papelito de color pegado con cinta. Se escribe de izquierda a derecha.
const Note: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  const m = motion({...e, enter: e.paper ? (e.enter ?? 'drop') : 'none'}, T, seed); if (!m) return null;
  const t = T - e.at - (e.paper ? 0.25 : 0);
  const n = e.text.length;
  const wp = clamp(t / (e.dur ?? Math.max(0.4, n * 0.035)));
  const size = e.size ?? 64;
  const paperC = e.paper ? (P as any)[e.paper] ?? e.paper : null;
  const ink = paperC ? (e.color ? col(e.color, true) : P.ink) : col(e.color, light, 'auto');
  const align = e.align ?? 'left';
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(${align === 'left' ? '0' : align === 'right' ? '-100%' : '-50%'}, -50%) ${m.tr} rotate(${e.rot ?? -2}deg)`, opacity: m.op}}>
      {paperC && <div style={{position: 'absolute', inset: `-${size * 0.32}px -${size * 0.45}px`, background: paperC, filter: HARD, clipPath: e.torn ? torn(seed, 2.2, 14) : undefined}} />}
      {paperC && <Tape x={size * 0.9} y={-size * 0.4} w={size * 2} rot={-10} seed={seed} />}
      <div style={{position: 'relative', fontFamily: F.hand, fontSize: size, lineHeight: 1.05, color: ink, whiteSpace: e.maxW ? 'normal' : 'pre', width: e.maxW, textAlign: align as any,
        clipPath: escribe(wp), textShadow: paperC || light ? undefined : '3px 3px 0 rgba(0,0,0,0.5)'}}>{e.text}</div>
    </div>
  );
};

// Sello de goma: cae de golpe, girado. Tinta firme sobre una placa del color contrario, para que siempre se lea.
const Stamp: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, light}) => {
  const t = T - e.at; if (t < 0) return null;
  if (e.out != null && T > e.out + 0.3) return null;
  const outO = e.out != null && T > e.out ? 1 - eio(T, e.out, 0.3) : 1;
  const s = spr(T, e.at, 3.2, 0.6);
  const c = col(e.color ?? 'orange', light);
  const size = e.size ?? 96;
  const placa = e.plate ?? (light ? '#fbf6ea' : '#141414');
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%, -50%) rotate(${e.rot ?? -8}deg) scale(${lerp(1.7, 1, s)})`, opacity: clamp(t / 0.05) * outO}}>
      <div style={{background: placa, padding: size * 0.1, boxShadow: '10px 12px 0 rgba(0,0,0,0.5)'}}>
        <div style={{border: `${size * 0.085}px solid ${c}`, padding: size * 0.05}}>
          <div style={{border: `${size * 0.028}px solid ${c}`, padding: `${size * 0.03}px ${size * 0.2}px`, fontFamily: F.anton, fontSize: size, lineHeight: 1.12, color: c, whiteSpace: 'pre', letterSpacing: 2}}>{e.text}</div>
        </div>
      </div>
    </div>
  );
};

// Trazos a mano (SVG): flecha, círculo, subrayado, tachón, X, palomita, camino libre.
const Stroke: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  const [VW, VH] = useWH();
  if (T < e.at) return null;
  if (e.out != null && T > e.out + 0.3) return null;
  const outO = e.out != null && T > e.out ? 1 - eio(T, e.out, 0.3) : 1;
  const c = col(e.color ?? (e.k === 'x' ? 'red' : 'yellow'), light);
  const w = e.w ?? 9;
  const p = eio(T, e.at, e.dur ?? (e.k === 'circle' ? 0.55 : e.k === 'path' ? 0.9 : 0.35));
  const paths: string[] = [];
  if (e.k === 'arrow') {
    const {x1, y1, x2, y2} = e; const bend = e.bend ?? 0.2;
    const mx = (x1 + x2) / 2 - (y2 - y1) * bend, my = (y1 + y2) / 2 + (x2 - x1) * bend;
    paths.push(`M ${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}`);
    const a = Math.atan2(y2 - my, x2 - mx), L = 34;
    paths.push(`M ${x2 - L * Math.cos(a - 0.45)} ${y2 - L * Math.sin(a - 0.45)} L ${x2} ${y2} L ${x2 - L * Math.cos(a + 0.45)} ${y2 - L * Math.sin(a + 0.45)}`);
  } else if (e.k === 'circle') paths.push(ellipse(e.x, e.y, e.rx, e.ry, seed));
  else if (e.k === 'underline' || e.k === 'strike') paths.push(rough([[e.x1, e.y1], [e.x2, e.y2]], seed, 4));
  else if (e.k === 'x') { const s = (e.size ?? 120) / 2; paths.push(rough([[e.x - s, e.y - s], [e.x + s, e.y + s]], seed, 5), rough([[e.x + s, e.y - s], [e.x - s, e.y + s]], seed + 3, 5)); }
  else if (e.k === 'check') { const s = (e.size ?? 120) / 2; paths.push(rough([[e.x - s, e.y], [e.x - s * 0.25, e.y + s * 0.7], [e.x + s, e.y - s * 0.8]], seed, 3)); }
  else if (e.k === 'path') (Array.isArray(e.d) ? e.d : [e.d]).forEach((d: string) => paths.push(d));
  else if (e.k === 'line') paths.push(rough(e.pts, seed, e.rough ?? 3));
  const n = paths.length;
  return (
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0, overflow: 'visible', opacity: outO, filter: light ? undefined : 'drop-shadow(3px 4px 0 rgba(0,0,0,0.45))'}}>
      {e.k === 'x' && paths.map((d, i) => <path key={`b${i}`} d={d} fill="none" stroke="#fff" strokeWidth={w + 12} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - clamp(p * n - i)} opacity={p * n - i > 0 ? 1 : 0} />)}
      {paths.map((d, i) => {
        const pi = clamp(p * n - i);
        return <path key={i} d={d} fill={e.fill ?? 'none'} fillOpacity={(e.fillOp ?? 1) * clamp((pi - 0.55) / 0.45)} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - pi} opacity={e.op ?? 1} />;
      })}
    </svg>
  );
};

// Gráfica de líneas: cada serie se dibuja; con etiqueta al final.
const Chart: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  const [VW, VH] = useWH();
  if (T < e.at) return null;
  return (
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0, overflow: 'visible', filter: 'drop-shadow(3px 4px 0 rgba(0,0,0,0.45))'}}>
      {e.axis && <path d={rough([[e.axis[0], e.axis[1]], [e.axis[0], e.axis[3]], [e.axis[2], e.axis[3]]], seed, 2)} stroke={col('gray', light)} strokeWidth={5} fill="none" strokeLinecap="round" />}
      {e.series.map((s: any, i: number) => {
        const t0 = s.at ?? e.at;
        const p = eio(T, t0, s.dur ?? 1.4);
        if (T < t0) return null;
        const last = s.pts[s.pts.length - 1];
        return (
          <g key={i}>
            <path d={rough(s.pts, seed + i * 9, 2)} stroke={col(s.color, light)} strokeWidth={s.w ?? 10} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />
            {p >= 1 && <circle cx={last[0]} cy={last[1]} r={13} fill={col(s.color, light)} />}
            {s.label && <text x={s.tx ?? last[0] + (s.lx ?? 24)} y={s.ty ?? last[1] + (s.ly ?? 10)} fontFamily={F.hand} fontSize={s.size ?? 54} fill={col(s.color, light)} opacity={eo(T, t0 + (s.dur ?? 1.4), 0.3)}>{s.label}</text>}
          </g>
        );
      })}
    </svg>
  );
};

// Barras que crecen desde una base.
const Bars: React.FC<{e: El; T: number; light: boolean}> = ({e, T, light}) => {
  if (T < e.at) return null;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.base, width: 0, height: 0}}>
      <div style={{position: 'absolute', left: -30, width: e.bars.length * (e.bw + e.gap) + 30, top: 0, height: 6, background: col('gray', light)}} />
      {e.bars.map((b: any, i: number) => {
        const t0 = b.at ?? e.at + i * 0.5;
        const p = eo(T, t0, b.dur ?? 0.9);
        return (
          <div key={i}>
            <div style={{position: 'absolute', left: i * (e.bw + e.gap), bottom: 0, width: e.bw, height: b.h * p, background: col(b.color, light), boxShadow: '8px 0 0 rgba(0,0,0,0.35)'}} />
            {b.label && <div style={{position: 'absolute', left: i * (e.bw + e.gap) + e.bw / 2, top: 18, transform: 'translateX(-50%) rotate(-2deg)', fontFamily: F.hand, fontSize: b.size ?? 52, color: col(b.lc, light), whiteSpace: 'pre', opacity: clamp((T - t0) / 0.3)}}>{b.label}</div>}
          </div>
        );
      })}
    </div>
  );
};

// Marcador mecánico de estadio (el hilo del Melate imaginario): cada dígito es una placa que gira.
const fmtMoney = (v: number) => '$' + Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
const Counter: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  const m = motion({...e, enter: e.enter ?? 'drop', float: false}, T, seed); if (!m) return null;
  const p = e.to != null ? eio(T, e.at + (e.delay ?? 0.6), e.dur ?? 1.5) : 0;
  const v = e.to != null ? lerp(e.from, e.to, p) : e.from;
  const s = fmtMoney(v).padStart(fmtMoney(e.from).length, ' ');
  const cw = (e.size ?? 90) * 0.62, ch = (e.size ?? 90) * 1.25;
  const hot = e.hot && p >= 1;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%, -50%) ${m.tr} rotate(${e.rot ?? 0}deg)`, opacity: m.op}}>
      <div style={{background: '#1b1b1b', padding: '22px 26px 18px', border: '6px solid #2c2c2c', boxShadow: '12px 14px 0 rgba(0,0,0,0.6)'}}>
        {e.label && <div style={{fontFamily: F.anton, fontSize: (e.size ?? 90) * 0.32, color: P.gray, letterSpacing: 6, marginBottom: 10}}>{e.label}</div>}
        <div style={{display: 'flex', gap: 6}}>
          {s.split('').map((c, i) => {
            const flip = e.to != null && p > 0 && p < 1 ? Math.abs(Math.sin((v / Math.pow(10, Math.max(0, s.length - i - 1))) * Math.PI)) : 1;
            const isD = /\d/.test(c), plaza = /\d/.test(fmtMoney(e.from)[i] ?? '');
            return (
              <div key={i} style={{width: isD || plaza ? cw : cw * 0.55, height: ch, background: isD ? '#262626' : 'transparent', position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'center',
                fontFamily: F.anton, fontSize: e.size ?? 90, color: hot ? P.orange : P.yellow, transform: `scaleY(${isD ? 0.55 + 0.45 * flip : 1})`}}>
                {c}
                {isD && <div style={{position: 'absolute', left: 0, right: 0, top: '50%', height: 3, background: '#0b0b0b'}} />}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};

// Papel con contenido: ficha de archivo, estado de cuenta, titular de periódico, etiqueta de expediente, credencial…
const Paper: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  const m = motion({...e, enter: e.enter ?? 'tape'}, T, seed); if (!m) return null;
  const {w = 640, h = 400} = e;
  const bg = (P as any)[e.paper ?? 'aged'] ?? e.paper;
  return (
    <div style={{position: 'absolute', left: e.x - w / 2, top: e.y - h / 2, width: w, height: h, transform: `${m.tr} rotate(${e.rot ?? 0}deg)`, opacity: m.op, filter: HARD}}>
      <div style={{position: 'absolute', inset: 0, background: bg, clipPath: e.torn ? torn(seed, 1.5) : undefined}}>
        <AbsoluteFill style={{backgroundImage: `url(${staticFile('rico8/texturas/grano.png')})`, backgroundSize: '600px', mixBlendMode: 'multiply', opacity: 0.1}} />
        {e.rule && <div style={{position: 'absolute', left: 0, right: 0, top: e.rule, height: 4, background: P.orange, opacity: 0.8}} />}
        {(e.lines ?? []).map((l: any, i: number) => {
          const t0 = l.at ?? e.at + 0.2 + i * 0.25;
          if (T < t0) return null;
          const n = String(l.text ?? '').length;
          const wp = l.bar ? eo(T, t0, 0.4) : clamp((T - t0) / Math.max(0.3, n * (l.font === 'hand' ? 0.035 : 0.03)));
          if (l.bar) return <div key={i} style={{position: 'absolute', left: l.x, top: l.y, width: l.w * wp, height: l.h ?? 14, background: l.color ?? 'rgba(17,17,17,0.28)'}} />;
          return (
            <div key={i} style={{position: 'absolute', left: l.x, top: l.y, width: l.maxW, fontFamily: (F as any)[l.font ?? 'anton'], fontSize: l.size ?? 48, lineHeight: 1.05, color: (P as any)[l.color] ?? l.color ?? P.ink,
              whiteSpace: l.maxW ? 'normal' : 'pre', clipPath: escribe(wp, 2), letterSpacing: l.font === 'anton' || !l.font ? 1 : 0}}>
              {l.hl && <span style={{position: 'absolute', left: -6, right: -6, top: '20%', bottom: '8%', background: P.yellow, opacity: 0.85, transformOrigin: 'left', transform: `scaleX(${eo(T, l.hl, 0.35)})`, zIndex: -1}} />}
              {l.text}
            </div>
          );
        })}
      </div>
      {e.tape !== false && <Tape x={w / 2} y={-6} w={170} seed={seed} op={clamp((T - e.at - 0.12) / 0.08)} />}
    </div>
  );
};

// Bolitas de gis: muchas grises y una sola amarilla (la probabilidad).
const Dots: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  if (T < e.at) return null;
  const r = e.r ?? 9;
  if (e.pts) {
    const pts: number[][] = e.pts;
    const shown = Math.floor(pts.length * eo(T, e.at, e.dur ?? 1.6));
    return (
      <>
        {pts.slice(0, shown).map((p, i) => <div key={i} style={{position: 'absolute', left: p[0], top: p[1], width: r * 2, height: r * 2, borderRadius: '50%', background: e.fill ?? 'rgba(255,255,255,0.6)', transform: 'translate(-50%, -50%)'}} />)}
        {e.one && T > e.one.at && <div style={{position: 'absolute', left: e.one.x, top: e.one.y, width: 34, height: 34, borderRadius: '50%', background: P.yellow,
          transform: `translate(-50%, -50%) scale(${spr(T, e.one.at, 3, 0.5)})`, boxShadow: '0 0 0 6px #111, 4px 5px 0 6px rgba(0,0,0,0.5)'}} />}
      </>
    );
  }
  const [x0, y0, x1, y1] = e.area;
  const n = e.n ?? 400;
  const shown = Math.floor(n * eo(T, e.at, e.dur ?? 1.6));
  return (
    <>
      {Array.from({length: shown}).map((_, i) => (
        <div key={i} style={{position: 'absolute', left: lerp(x0, x1, hash(seed + i * 1.37)), top: lerp(y0, y1, hash(seed + i * 2.71)), width: r * 2, height: r * 2, borderRadius: '50%',
          border: `3px solid rgba(255,255,255,${0.35 + hash(i) * 0.3})`, transform: 'translate(-50%, -50%)'}} />
      ))}
      {e.one && T > e.one.at && <div style={{position: 'absolute', left: e.one.x, top: e.one.y, width: r * 2.6, height: r * 2.6, borderRadius: '50%', background: P.yellow,
        transform: `translate(-50%, -50%) scale(${spr(T, e.one.at, 3, 0.5)})`, boxShadow: '4px 5px 0 rgba(0,0,0,0.5)'}} />}
    </>
  );
};

// Calendario dibujado: casillas que se llenan (boletos pegados o tachones).
const Calendar: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  const m = motion({...e, enter: e.enter ?? 'tape'}, T, seed); if (!m) return null;
  const {cols = 7, rows = 4, cw = 96, ch = 86} = e;
  const ink = col(e.color, light);
  const marks = e.marks ?? [];
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%, -50%) ${m.tr} rotate(${e.rot ?? 0}deg)`, opacity: m.op}}>
      {e.title && <div style={{fontFamily: F.anton, fontSize: 54, color: ink, marginBottom: 12, letterSpacing: 2}}>{e.title}</div>}
      <div style={{display: 'grid', gridTemplateColumns: `repeat(${cols}, ${cw}px)`, gridTemplateRows: `repeat(${rows}, ${ch}px)`, border: `4px solid ${ink}`}}>
        {Array.from({length: cols * rows}).map((_, i) => {
          const mk = marks.find((x: any) => x.i === i);
          const p = mk ? eo(T, mk.at, 0.25) : 0;
          return (
            <div key={i} style={{border: `2px solid ${ink}`, opacity: 0.95, position: 'relative'}}>
              <div style={{position: 'absolute', left: 6, top: 2, fontFamily: F.hand, fontSize: 26, color: ink, opacity: 0.6}}>{i + 1}</div>
              {mk && mk.src && p > 0 && <Img src={staticFile(mk.src)} style={{position: 'absolute', left: '12%', top: '22%', width: '76%', transform: `rotate(${(hash(i) - 0.5) * 16}deg) scale(${lerp(1.4, 1, p)})`, opacity: p}} />}
              {mk && !mk.src && p > 0 && (
                <svg width={cw} height={ch} style={{position: 'absolute', inset: 0}}>
                  <path d={`M 12 12 L ${cw - 12} ${ch - 12} M ${cw - 12} 12 L 12 ${ch - 12}`} stroke={col(mk.color ?? 'orange', light)} strokeWidth={7} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} fill="none" />
                </svg>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

// Doodles propios (sin emojis): dibujos de línea en una caja de 200×200 que se trazan solos.
const DOODLES: Record<string, string[]> = {
  house: ['M 30 100 L 100 35 L 170 100', 'M 48 88 L 48 175 L 152 175 L 152 88', 'M 85 175 L 85 125 L 115 125 L 115 175', 'M 125 60 L 125 30 L 145 30 L 145 78'],
  badge: ['M 45 40 L 155 40 L 155 175 L 45 175 Z', 'M 80 25 L 120 25 L 120 50 L 80 50 Z', 'M 100 75 m -22 0 a 22 22 0 1 0 44 0 a 22 22 0 1 0 -44 0', 'M 65 130 L 135 130', 'M 65 150 L 120 150'],
  bill: ['M 15 55 L 185 55 L 185 145 L 15 145 Z', 'M 100 100 m -28 0 a 28 28 0 1 0 56 0 a 28 28 0 1 0 -56 0', 'M 100 84 L 100 116', 'M 30 70 L 50 70', 'M 150 130 L 170 130'],
  eye: ['M 15 100 Q 100 25 185 100 Q 100 175 15 100 Z', 'M 100 100 m -26 0 a 26 26 0 1 0 52 0 a 26 26 0 1 0 -52 0', 'M 100 100 m -9 0 a 9 9 0 1 0 18 0 a 9 9 0 1 0 -18 0'],
  sun: ['M 100 100 m -40 0 a 40 40 0 1 0 80 0 a 40 40 0 1 0 -80 0', 'M 100 30 L 100 10', 'M 100 170 L 100 190', 'M 30 100 L 10 100', 'M 170 100 L 190 100', 'M 50 50 L 36 36', 'M 150 150 L 164 164', 'M 150 50 L 164 36', 'M 50 150 L 36 164'],
  sprout: ['M 100 190 Q 96 140 100 95', 'M 100 120 Q 60 115 45 80 Q 85 78 100 120', 'M 100 100 Q 130 70 165 72 Q 150 108 100 100'],
  roof: ['M 10 120 L 100 40 L 190 120', 'M 30 120 L 170 120'],
  target: ['M 100 100 m -90 0 a 90 90 0 1 0 180 0 a 90 90 0 1 0 -180 0', 'M 100 100 m -60 0 a 60 60 0 1 0 120 0 a 60 60 0 1 0 -120 0', 'M 100 100 m -30 0 a 30 30 0 1 0 60 0 a 30 30 0 1 0 -60 0', 'M 100 100 m -6 0 a 6 6 0 1 0 12 0 a 6 6 0 1 0 -12 0'],
  button: ['M 10 60 L 190 60 L 190 140 L 10 140 Z'],
  weight: ['M 55 70 L 145 70 L 175 180 L 25 180 Z', 'M 80 70 Q 100 30 120 70'],
  door: ['M 50 15 L 150 15 L 150 190 L 50 190 Z', 'M 130 105 m -6 0 a 6 6 0 1 0 12 0 a 6 6 0 1 0 -12 0'],
  rope: ['M 10 60 L 10 190', 'M 190 60 L 190 190', 'M 10 70 Q 100 150 190 70'],
  cape: ['M 70 20 Q 100 35 130 20 Q 175 110 190 190 Q 100 165 10 190 Q 25 110 70 20 Z'],
  glove: ['M 60 190 L 60 110 L 45 70 Q 40 55 55 58 L 70 90 L 70 30 Q 72 18 84 22 L 88 80 L 92 18 Q 100 8 108 20 L 108 80 L 116 26 Q 126 18 132 30 L 126 90 L 142 60 Q 155 55 156 70 L 140 120 L 140 190'],
  chat: ['M 20 30 L 180 30 L 180 130 L 80 130 L 45 165 L 50 130 L 20 130 Z', 'M 45 62 L 150 62', 'M 45 95 L 120 95'],
  question: ['M 60 65 Q 60 15 105 15 Q 150 15 150 60 Q 150 92 105 105 L 105 140', 'M 105 175 m -6 0 a 6 6 0 1 0 12 0 a 6 6 0 1 0 -12 0'],
  one: ['M 60 50 L 110 15 L 110 190', 'M 65 190 L 155 190'],
  gift: ['M 30 80 L 170 80 L 170 185 L 30 185 Z', 'M 20 55 L 180 55 L 180 80 L 20 80 Z', 'M 100 55 L 100 185', 'M 100 55 Q 60 10 55 45 Q 70 55 100 55 Q 140 10 145 45 Q 130 55 100 55'],
  ribbon: ['M 20 100 L 180 100', 'M 100 100 Q 60 50 60 90 Q 70 105 100 100 Q 140 50 140 90 Q 130 105 100 100', 'M 100 100 L 75 160', 'M 100 100 L 125 160'],
  taximeter: ['M 25 50 L 175 50 L 175 160 L 25 160 Z', 'M 45 75 L 155 75 L 155 115 L 45 115 Z', 'M 60 140 L 90 140', 'M 110 140 L 140 140', 'M 90 50 L 90 30 L 110 30 L 110 50'],
  timeline: ['M 0 100 L 200 100'],
  zigzag: ['M 10 30 L 60 80 L 90 60 L 140 130 L 160 115 L 195 185'],
};
const Doodle: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  const m = motion({...e, enter: 'none', float: e.float ?? true}, T, seed); if (!m) return null;
  const s = (e.size ?? 220) / 200;
  const ps = DOODLES[e.name] ?? [];
  const p = eio(T, e.at, e.dur ?? 0.8);
  const grow = e.grow ? spr(T, e.grow, 2.2, 0.45) * (e.growTo ?? 2) + 1 - spr(T, e.grow, 2.2, 0.45) : 1;
  const c = col(e.color ?? 'white', light);
  return (
    <svg width={200 * s} height={200 * s} viewBox="0 0 200 200" style={{position: 'absolute', left: e.x - 100 * s, top: e.y - 100 * s, overflow: 'visible', opacity: m.op,
      transform: `${m.tr}${e.moveAt != null ? ` translate(${e.move[0] * eio(T, e.moveAt, e.moveDur ?? 1)}px, ${e.move[1] * eio(T, e.moveAt, e.moveDur ?? 1)}px)` : ''} rotate(${e.rot ?? 0}deg) scale(${grow})`, transformOrigin: e.origin ?? '50% 100%', filter: light ? undefined : 'drop-shadow(3px 4px 0 rgba(0,0,0,0.45))'}}>
      {ps.map((d, i) => {
        const pi = clamp(p * ps.length - i);
        return <path key={i} d={d} fill={e.fill && p >= 1 && i === 0 ? e.fill : 'none'} stroke={c} strokeWidth={(e.w ?? 8) / s} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - pi} />;
      })}
      {e.label && <text x={100} y={112} textAnchor="middle" fontFamily={F.anton} fontSize={e.labelSize ?? 40} fill={col(e.labelColor ?? e.color ?? 'white', light)} opacity={clamp((T - e.at - 0.6) / 0.3)}>{e.label}</text>}
    </svg>
  );
};

// Caída: gráfica trabajada (cuadrícula, escala, área rellena, línea quebrada, punto que avanza y flecha al final).
const Crash: React.FC<{e: El; T: number; light: boolean}> = ({e, T}) => {
  const [VW, VH] = useWH();
  if (T < e.at) return null;
  const [x0, y0, x1, y1] = e.box as number[];
  const pts = (e.pts as number[][]).map(([a, b]) => [lerp(x0, x1, a), lerp(y0, y1, b)]);
  const g = eo(T, e.at, 0.5), p = eio(T, e.at + 0.25, e.dur ?? 2.2) * (pts.length - 1);
  const k = Math.min(pts.length - 2, Math.floor(p)), fr = p - k;
  const tip = [lerp(pts[k][0], pts[k + 1][0], fr), lerp(pts[k][1], pts[k + 1][1], fr)];
  const vis = [...pts.slice(0, k + 1), tip];
  const d = 'M ' + vis.map((q) => `${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(' L ');
  const c = P.orange, zero = lerp(y0, y1, e.zero ?? 0.8);
  const ang = (Math.atan2(pts[k + 1][1] - pts[k][1], pts[k + 1][0] - pts[k][0]) * 180) / Math.PI;
  return (
    <svg width={VW} height={VH} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
      <defs><linearGradient id="caida" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={c} stopOpacity="0.55" /><stop offset="1" stopColor={c} stopOpacity="0.06" /></linearGradient></defs>
      {Array.from({length: 13}).map((_, i) => <line key={'v' + i} x1={lerp(x0, x1, i / 12)} x2={lerp(x0, x1, i / 12)} y1={y1} y2={lerp(y1, y0, g)} stroke="#fff" strokeOpacity={0.13} strokeWidth={2} />)}
      {(e.ticks as [number, string][]).map(([v, txt], i) => (
        <g key={'h' + i} opacity={g}>
          <line x1={x0} x2={lerp(x0, x1, g)} y1={lerp(y0, y1, v)} y2={lerp(y0, y1, v)} stroke="#fff" strokeOpacity={v === (e.zero ?? 0.8) ? 0.75 : 0.22} strokeWidth={v === (e.zero ?? 0.8) ? 5 : 2} />
          <text x={x0 - 18} y={lerp(y0, y1, v) + 13} textAnchor="end" fontFamily={F.anton} fontSize={36} fill="#cfcfcf">{txt}</text>
        </g>
      ))}
      <path d={`${d} L ${tip[0]} ${zero} L ${pts[0][0]} ${zero} Z`} fill="url(#caida)" />
      <path d={d} fill="none" stroke="#000" strokeOpacity={0.5} strokeWidth={20} strokeLinejoin="round" strokeLinecap="round" transform="translate(6 8)" />
      <path d={d} fill="none" stroke={c} strokeWidth={16} strokeLinejoin="round" strokeLinecap="round" />
      {vis.slice(0, -1).map((q, i) => <circle key={i} cx={q[0]} cy={q[1]} r={11} fill="#111" stroke={c} strokeWidth={6} />)}
      <g transform={`translate(${tip[0]} ${tip[1]}) rotate(${ang})`}><path d="M -30 -42 L 46 0 L -30 42 L -14 0 Z" fill={c} stroke="#111" strokeWidth={5} strokeLinejoin="round" /></g>
    </svg>
  );
};

// Celular con un chat de verdad: barra de estado, grupo, globos con remitente y «escribiendo…».
const AV = ['#e65b25', '#244a3a', '#8a6d3b', '#5b6f8f', '#a33f3f'];
const Phone: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  const m = motion({...e, enter: e.enter ?? 'slide-b'}, T, seed); if (!m) return null;
  const h = e.h ?? 940, w = h * (e.wr ?? 0.5), u = h / 940, tz = (e.tz ?? 1) * u; // tz: tamaño del texto de los mensajes
  const msgs = (e.msgs as {who: string; msg: string; at: number}[]).filter((q) => T >= q.at);
  const last = e.msgs[e.msgs.length - 1];
  return (
    <div style={{position: 'absolute', left: e.x - w / 2, top: e.y - h / 2, width: w, height: h, transform: `${m.tr} rotate(${e.rot ?? 0}deg)`, opacity: m.op, fontFamily: F.hand}}>
      <div style={{position: 'absolute', inset: 0, borderRadius: 62 * u, background: 'linear-gradient(135deg, #4a4a4a, #151515 30%, #0c0c0c 70%, #3c3c3c)', boxShadow: '16px 18px 0 rgba(0,0,0,0.5)'}} />
      <div style={{position: 'absolute', right: -5 * u, top: 210 * u, width: 6 * u, height: 100 * u, background: '#2b2b2b', borderRadius: 3}} />
      <div style={{position: 'absolute', inset: 15 * u, borderRadius: 48 * u, overflow: 'hidden', background: '#e9dfcf', display: 'flex', flexDirection: 'column'}}>
        <div style={{background: P.green, color: '#fff', padding: `${16 * u}px ${22 * u}px ${16 * u}px`}}>
          <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: F.anton, fontSize: 19 * u, opacity: 0.85, padding: `0 ${10 * u}px`}}><span>11:47</span><span style={{letterSpacing: 2}}>▮▮▮▯</span></div>
          <div style={{position: 'absolute', left: '50%', top: 14 * u, width: 26 * u, height: 26 * u, borderRadius: '50%', background: '#0a0a0a', transform: 'translateX(-50%)'}} />
          <div style={{display: 'flex', alignItems: 'center', gap: 14 * u, marginTop: 16 * u}}>
            <div style={{width: 66 * u, height: 66 * u, position: 'relative'}}>{[0, 1, 2].map((i) => <div key={i} style={{position: 'absolute', left: [0, 28, 14][i] * u, top: [22, 22, 0][i] * u, width: 40 * u, height: 40 * u, borderRadius: '50%', background: AV[i], border: `3px solid ${P.green}`}} />)}</div>
            <div><div style={{fontFamily: F.anton, fontSize: 34 * tz, letterSpacing: 0.5}}>{e.title}</div><div style={{fontSize: 26 * tz, opacity: 0.85, lineHeight: 1}}>{e.sub}</div></div>
          </div>
        </div>
        <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'flex-end', gap: 16 * u, padding: `${18 * u}px ${16 * u}px`}}>
          {msgs.map((q, i) => {
            const s = spr(T, q.at, 2.6, 0.6), c = AV[(q.who.charCodeAt(0) + q.who.length) % AV.length];
            return (
              <div key={i} style={{display: 'flex', alignItems: 'flex-end', gap: 10 * u, transform: `scale(${lerp(0.6, 1, s)})`, transformOrigin: 'left bottom', opacity: clamp((T - q.at) / 0.12)}}>
                <div style={{flex: 'none', width: 50 * u, height: 50 * u, borderRadius: '50%', background: c, color: '#fff', fontFamily: F.anton, fontSize: 26 * u, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{q.who[0]}</div>
                <div style={{background: '#fffdf8', borderRadius: `${20 * u}px ${20 * u}px ${20 * u}px ${4 * u}px`, padding: `${10 * u}px ${18 * u}px ${12 * u}px`, boxShadow: '0 3px 0 rgba(0,0,0,0.16)', maxWidth: w - 130 * u}}>
                  <div style={{fontFamily: F.anton, fontSize: 20 * tz, color: c, letterSpacing: 0.5}}>{q.who}</div>
                  <div style={{fontSize: 36 * tz, lineHeight: 1, color: '#171717'}}>{q.msg}</div>
                </div>
              </div>
            );
          })}
          <div style={{height: 34 * u, display: 'flex', gap: 9 * u, alignItems: 'center', paddingLeft: 64 * u, opacity: T > last.at + 0.6 ? 1 : 0}}>
            {[0, 1, 2].map((i) => <div key={i} style={{width: 14 * u, height: 14 * u, borderRadius: '50%', background: '#7d7365', transform: `translateY(${Math.sin(T * 9 - i * 0.9) * 5 * u}px)`}} />)}
          </div>
        </div>
        <div style={{margin: `0 ${16 * u}px ${20 * u}px`, height: 58 * u, borderRadius: 30 * u, background: '#fffdf8', display: 'flex', alignItems: 'center', paddingLeft: 24 * u, color: '#8d8577', fontSize: 30 * u}}>Escribe un mensaje</div>
      </div>
    </div>
  );
};

// Pedacito de papel con un signo: cada uno con su letra, color, tamaño y giro.
const Scrap: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  const m = motion({...e, enter: e.enter ?? 'drop'}, T, seed); if (!m) return null;
  const s = e.size ?? 200;
  return (
    <div style={{position: 'absolute', left: e.x, top: e.y, transform: `translate(-50%, -50%) ${m.tr} rotate(${e.rot ?? 0}deg)`, opacity: m.op, filter: HARD}}>
      <div style={{background: (P as any)[e.paper] ?? e.paper, clipPath: torn(seed, 4, 12), width: s * (e.wr ?? 0.95), height: s * 1.2, display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontFamily: (F as any)[e.font ?? 'anton'], fontSize: s, lineHeight: 1, color: e.ink ?? P.ink}}>{e.ch ?? '?'}</div>
    </div>
  );
};

// Pared de boletos con combinaciones: salen uno tras otro hasta llenar el área; uno es el ganador.
const Combos: React.FC<{e: El; T: number; seed: number}> = ({e, T, seed}) => {
  if (T < e.at || (e.out != null && T > e.out + 0.3)) return null;
  const outO = e.out != null && T > e.out ? 1 - eio(T, e.out, 0.3) : 1;
  const [x0, y0, x1, y1] = e.area as number[];
  const {cols = 4, rows = 8, max = 44} = e;
  const cw = (x1 - x0) / cols, ch = (y1 - y0) / rows, n = cols * rows, fs = ch * 0.5;
  return (
    <div style={{opacity: outO}}>
      {Array.from({length: n}).map((_, i) => {
        const t0 = e.at + (i / n) * (e.dur ?? 2.2);
        if (T < t0) return null;
        const nums = new Set<number>();
        for (let k = 0; nums.size < 6; k++) nums.add(1 + Math.floor(hash(seed + i * 17.3 + k * 5.1) * max));
        const win = e.win && i === e.win.i && T >= e.win.at;
        const s = spr(T, t0, 2.8, 0.55) * (win ? 1 + 0.34 * spr(T, e.win.at, 2.2, 0.45) : 1);
        return (
          <div key={i} style={{position: 'absolute', left: x0 + (i % cols) * cw, top: y0 + Math.floor(i / cols) * ch, width: cw - 14, height: ch - 12, zIndex: win ? 5 : 1,
            transform: `rotate(${(hash(seed + i) - 0.5) * 5}deg) scale(${s})`, background: win ? P.yellow : i % 3 ? '#f4ecd9' : '#e6d7b6', boxShadow: '5px 6px 0 rgba(0,0,0,0.4)', borderLeft: `10px solid ${win ? '#111' : P.orange}`,
            display: 'flex', alignItems: 'center', justifyContent: 'space-around', padding: '0 8px', fontFamily: F.anton, fontSize: fs, color: P.ink}}>
            {[...nums].sort((a, b) => a - b).map((v) => <span key={v}>{String(v).padStart(2, '0')}</span>)}
          </div>
        );
      })}
    </div>
  );
};

// ───────────── fondo y escena ─────────────
const Background: React.FC<{bg: Bg; T: number; start: number}> = ({bg, T, start}) => {
  if (bg.video) return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{filter: `blur(${bg.blur ?? 7}px) saturate(0.8)`, transform: 'scale(1.06)'}}>
        <Sequence from={Math.round(start * 30)} layout="none"><OffthreadVideo src={staticFile(bg.video)} muted startFrom={Math.round((bg.off ?? 0) * 30)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Sequence>
      </AbsoluteFill>
      <AbsoluteFill style={{background: `rgba(10,10,10,${bg.dim ?? 0.6})`}} />
      {bg.tex && <AbsoluteFill style={{backgroundImage: `url(${staticFile(bg.tex)})`, backgroundSize: 'cover', mixBlendMode: 'screen', opacity: 0.35}} />}
    </AbsoluteFill>
  );
  if (bg.img) return (
    <AbsoluteFill style={{background: '#000'}}>
      <Img src={staticFile(bg.img)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.02 + clamp((T - start) / 14) * 0.06})`}} />
      <AbsoluteFill style={{background: `rgba(12,10,8,${bg.dim ?? 0.35})`}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 50%, rgba(0,0,0,0.55) 100%)'}} />
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill style={{background: bg.light ? '#d8c7a4' : P.black}}>
      {bg.tex && <Img src={staticFile(bg.tex)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}
      {bg.dim ? <AbsoluteFill style={{background: bg.light ? `rgba(255,250,240,${bg.dim})` : `rgba(10,10,10,${bg.dim})`}} /> : null}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.38) 100%)'}} />
    </AbsoluteFill>
  );
};

const Element: React.FC<{e: El; T: number; seed: number; light: boolean}> = ({e, T, seed, light}) => {
  switch (e.k) {
    case 'cut': return <Cut e={e} T={T} seed={seed} />;
    case 'photo': return <Photo e={e} T={T} seed={seed} light={light} />;
    case 'pers': return <Pers e={e} T={T} seed={seed} />;
    case 'impact': return <Impact e={e} T={T} seed={seed} light={light} />;
    case 'serif': return <Serif e={e} T={T} light={light} />;
    case 'note': return <Note e={e} T={T} seed={seed} light={light} />;
    case 'stamp': return <Stamp e={e} T={T} seed={seed} light={light} />;
    case 'arrow': case 'circle': case 'underline': case 'strike': case 'x': case 'check': case 'path': case 'line':
      return <Stroke e={e} T={T} seed={seed} light={light} />;
    case 'chart': return <Chart e={e} T={T} seed={seed} light={light} />;
    case 'bars': return <Bars e={e} T={T} light={light} />;
    case 'counter': return <Counter e={e} T={T} seed={seed} />;
    case 'paper': return <Paper e={e} T={T} seed={seed} />;
    case 'dots': return <Dots e={e} T={T} seed={seed} />;
    case 'calendar': return <Calendar e={e} T={T} seed={seed} light={light} />;
    case 'crash': return <Crash e={e} T={T} light={light} />;
    case 'phone': return <Phone e={e} T={T} seed={seed} />;
    case 'scrap': return <Scrap e={e} T={T} seed={seed} />;
    case 'combos': return <Combos e={e} T={T} seed={seed} />;
    case 'doodle': return <Doodle e={e} T={T} seed={seed} light={light} />;
    default: return null;
  }
};

export const SceneView: React.FC<{sc: Scene; T: number}> = ({sc, T}) => {
  const light = !!sc.bg.light && !sc.bg.video && !sc.bg.img;
  // cámara: [zoom final, foco x, foco y] — un acercamiento lento hacia lo que importa
  const [z = 0, fx = 0.5, fy = 0.5] = sc.cam ?? [];
  const p = eio(T, sc.start, Math.max(1, sc.end - sc.start));
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <Background bg={sc.bg} T={T} start={sc.start} />
      <AbsoluteFill style={{transform: `scale(${1 + z * p})`, transformOrigin: `${fx * 100}% ${fy * 100}%`}}>
        {sc.els.map((e, i) => <Element key={i} e={e} T={T} seed={sc.n * 10 + i + 0.5} light={light} />)}
      </AbsoluteFill>
      {sc.bg.fade ? <AbsoluteFill style={{background: '#000', opacity: 1 - eio(T, sc.start, sc.bg.fade)}} /> : null}
    </AbsoluteFill>
  );
};

const trStyle = (type: string, p: number, VW: number): React.CSSProperties => {
  if (type === 'hoja') return {transform: `translateX(${(1 - p) * VW}px) rotate(${(1 - p) * 4}deg)`, boxShadow: '-30px 0 40px rgba(0,0,0,0.5)'};
  if (type === 'pagina') return {transform: `perspective(2400px) rotateY(${(1 - p) * -88}deg)`, transformOrigin: 'left center'};
  if (type === 'recorte') return {clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`};
  return {};
};

export const EditorialTrack: React.FC<{plan: Plan}> = ({plan}) => {
  useFonts(plan.fonts);
  const frame = useCurrentFrame();
  const {fps, width: VW} = useVideoConfig();
  const T = frame / fps;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {plan.scenes.map((sc, i) => {
        const next = plan.scenes[i + 1];
        const until = next ? next.start + (next.tr && next.tr.type !== 'fade' ? next.tr.dur : 0) + 0.05 : plan.duration;
        const from = Math.max(0, Math.round(sc.start * fps));
        const dur = Math.max(1, Math.round(until * fps) - from);
        if (frame < from || frame >= from + dur) return null;
        const since = T - sc.start;
        const inTr = i > 0 && sc.tr && sc.tr.type !== 'fade' && since < sc.tr.dur;
        const p = inTr ? eio(since, 0, sc.tr!.dur) : 1;
        return (
          <AbsoluteFill key={i} style={inTr ? trStyle(sc.tr!.type, p, VW) : undefined}>
            <SceneView sc={sc.tr?.type === 'fade' ? {...sc, bg: {...sc.bg, fade: sc.tr.dur}} : sc} T={T} />
          </AbsoluteFill>
        );
      })}
      {/* grano muy sutil y quieto: da textura sin parecer película vieja */}
      <AbsoluteFill style={{pointerEvents: 'none', backgroundImage: `url(${staticFile('rico8/texturas/grano.png')})`, backgroundSize: '512px', mixBlendMode: 'overlay', opacity: plan.grainOp ?? 0.06}} />
    </AbsoluteFill>
  );
};
