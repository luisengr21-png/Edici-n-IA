// Curvas de tiempo del motor editorial (copiadas de src/burnout/kit.tsx para no cargar nada de otros videos).
export const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const easeOut = (t: number) => 1 - Math.pow(1 - t, 3);
export const easeInOut = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const pr = (t: number, t0: number, d = 0.5) => clamp((t - t0) / d);
export const eo = (t: number, t0: number, d = 0.5) => easeOut(pr(t, t0, d));
export const eio = (t: number, t0: number, d = 0.5) => easeInOut(pr(t, t0, d));
export const spr = (t: number, t0: number, freq = 2.2, damp = 0.45) => {
  const x = t - t0;
  if (x <= 0) return 0;
  const w = Math.PI * 2 * freq;
  const wd = w * Math.sqrt(1 - damp * damp);
  return 1 - Math.exp(-damp * w * x) * (Math.cos(wd * x) + ((damp * w) / wd) * Math.sin(wd * x));
};
export const wobble = (t: number, t0: number, amp = 1, freq = 3, damp = 4) => {
  const x = t - t0;
  if (x < 0) return 0;
  return amp * Math.exp(-x * damp) * Math.sin(x * freq * Math.PI * 2);
};
export const hash = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};
