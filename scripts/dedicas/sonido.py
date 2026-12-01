"""Música de fondo y efectos de sonido de «¿A qué te dedicas?» (estilo collage), todo de Epidemic Sound.

Lee el plan del video (src/collage/dedicas.json) o de los shorts (src/collage/dedicas_shorts.json) y arma dos pistas:
  out/dedicas-<pieza>-music.wav → una pista por capítulo, con fundidos cruzados (el ducking bajo la voz se hace en mux.sh).
  out/dedicas-<pieza>-sfx.wav   → efectos en el momento exacto de cada elemento (sellos, transiciones, pops, marcador,
                                   palomitas, X, brillos, golpes en los titulares fuertes) y ambientes suaves.
Regla del creador: los efectos nunca superan el volumen de la voz. Cada ventana de 0.4 s de efectos se limita a
6 dB por debajo del nivel normal de la voz, y la revisión final lo comprueba.
Revisión del creador (1 dic): fiesta −6 dB, proyector −4 dB, brillos −6.5 dB, papel/marcador/palomitas −5 dB y la voz +8 dB (en mux.sh).
Uso: python3 scripts/dedicas/sonido.py [largo|shorts|todo]
"""
import json, os, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SFX = os.path.join(ROOT, 'recursos', 'sfx', 'dedicas'); MUS = os.path.join(ROOT, 'recursos', 'musica', 'dedicas')
AUD = os.path.join(ROOT, 'audio', '05-a-que-te-dedicas'); OUT = os.path.join(ROOT, 'out')
SR = 48000
W = int(0.4 * SR)  # ventana para comparar efectos contra la voz
MARGEN = 6.0       # dB que los efectos quedan, como mínimo, por debajo de la voz
BASE = -3.0        # ajuste general del volumen de los efectos


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def mavg(x, n):
    """Promedio móvil centrado (rápido, con sumas acumuladas)."""
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)])
    i = np.arange(len(x)); a = np.clip(i - n // 2, 0, len(x)); b = np.clip(i + n - n // 2, 0, len(x))
    return ((c[b] - c[a]) / n).astype(np.float32)

def rms(x): return float(np.sqrt(np.mean(x ** 2) + 1e-12))
def db(g): return 10 ** (g / 20)
def todb(x): return 20 * np.log10(x + 1e-12)

def write(path, buf):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(buf, -1, 1) * 32767).astype(np.int16).tobytes())

_c = {}
def clip(name, kind='hit'):
    """Efecto normalizado: golpes con su ventana más fuerte (50 ms) a −12 dBFS; ambientes con su promedio a −20 dBFS."""
    if (name, kind) in _c: return _c[(name, kind)]
    x = load(os.path.join(SFX, name + '.mp3'))
    if kind == 'hit':
        n = int(0.05 * SR); e = np.sqrt(mavg((x ** 2).mean(1), n))
        x = x * (db(-12) / (e.max() + 1e-9))
    else:
        x = x * (db(-20) / rms(x))
    _c[(name, kind)] = x
    return x

def pop(k):
    """Un solo pop del archivo de 6 pops (rotando entre ellos)."""
    x = clip('pops'); env = np.abs(x).mean(1)
    n = int(0.01 * SR); env = mavg(env, n)
    peaks, last = [], -SR
    for i in np.argsort(-env):
        if env[i] < env.max() * 0.3: break
        if all(abs(i - p) > int(0.09 * SR) for p in peaks): peaks.append(i)
    peaks.sort()
    p = peaks[k % len(peaks)]
    return x[max(0, p - int(0.012 * SR)): p + int(0.13 * SR)]

def place(buf, c, t, gain, dur=None, fin=0.0, fout=0.08):
    a = int(t * SR)
    if a < 0: c = c[-a:]; a = 0
    if dur is not None: c = c[:int(dur * SR)]
    c = c[:max(0, len(buf) - a)].copy()
    if not len(c): return
    if fin > 0:
        f = min(len(c), int(fin * SR)); c[:f] *= np.linspace(0, 1, f)[:, None]
    f = min(len(c), int(fout * SR))
    if f > 0 and dur is not None: c[-f:] *= np.linspace(1, 0, f)[:, None]
    buf[a:a + len(c)] += c * db(gain)

def bed(buf, name, t0, t1, gain, fade=0.8, off=0.0):
    """Ambiente en bucle entre t0 y t1, con entrada y salida suaves."""
    x = clip(name, 'amb'); n = int((t1 - t0) * SR)
    if n <= 0: return
    i0 = int(off * SR) % len(x)
    seg = np.concatenate([x[i0:]] + [x] * (n // len(x) + 1))[:n].copy()
    f = min(n // 2, int(fade * SR))
    seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]
    place(buf, seg, t0, gain)

# títulos que llevan golpe grave (los más fuertes); los demás llevan un pop suave
GOLPE = {'ENGREÍDOS', 'MERITOCRACIA', 'LA TRAMPA', '¿DE QUIÉN ES LA CULPA?'}
TIERNOS = {'UNA FORMA DE AMOR', 'TU MAMÁ'}
EMO_SFX = {}  # efecto propio para ciertos emojis: emoji → (efecto, dB, duración); lo usa el video 6
TR = {'slide': ('papel', -19), 'whip': ('swish', -13), 'up': ('papel', -20), 'page': ('pagina', -12), 'zoom': ('swish', -19), 'flash': ('flash', -15)}


def eventos(plan, extra=()):
    """Lista de (tiempo, nombre, dB, duración) a partir del plan."""
    ev, kp = [], [0]
    def p(t, name, g, dur=None): ev.append((t, name, g, dur))
    def popx(t, g):
        ev.append((t, ('pop', kp[0]), g, None)); kp[0] += 1
    for i, s in enumerate(plan['scenes']):
        if i > 0 and s['tr']['type'] in TR:
            nm, g = TR[s['tr']['type']]; p(s['start'] - 0.05, nm, g)
        for e in s['els']:
            k, t = e['k'], e['at']
            near_tr = i > 0 and abs(t - s['start']) < 0.35
            if k == 'stamp': p(t, 'sello', -6)
            elif k == 'x': p(t, 'error', -12)
            elif k in ('strike', 'underline'): p(t, 'marcador', -22)
            elif k == 'bubble': popx(t, -13)
            elif k == 'title':
                if e['text'] in GOLPE: p(t, 'golpe', -14, 2.6)
                elif e['text'] in TIERNOS: p(t, 'brillo', -22.5, 2.5)
                elif not near_tr: popx(t, -17)
            elif k == 'emo':
                if e['e'] in EMO_SFX: p(t, *EMO_SFX[e['e']])
                elif e['e'] in ('✨', '⭐'): p(t, 'brillo', -24.5, 2.2)
                elif e['e'] == '👏': p(t, 'aplausos', -20, 1.6)
                elif e['e'] == '🔔': p(t, 'campana', -14, 1.8)
                else: popx(t, -16)
            elif k == 'doodle':
                nm = e.get('name')
                if nm == 'pregunta': popx(t, -16)
                elif nm == 'corazon': p(t, 'brillo', -25.5, 2.0)
                elif nm == 'sol': p(t, 'brillo', -25.5, 2.0)
                elif nm == 'cronometro': p(t, 'reloj', -14, min(2.6, e.get('run', 3)))
                elif nm == 'puerta': p(t, 'puerta', -14, 3.0)
                elif nm == 'velocidad': p(t - 0.6, 'auto_pasa', -12, 2.2)
                elif nm == 'casillas':
                    for c in (e.get('checks') or []):
                        if c is not None and c >= t + 0.05: p(c, 'palomita', -15)
                    if not near_tr: popx(t, -19)
                elif nm in ('trebol', 'nube', 'igual', 'escalera'): popx(t, -18)
            elif k == 'list':
                p(t, 'papel', -21)
                for r in e['rows']:
                    if 'markAt' in r: p(r['markAt'], 'marcador' if r.get('mark') == 'strike' else 'palomita', -20 if r.get('mark') == 'strike' else -15)
            elif k in ('card', 'cut', 'tu') and not near_tr: p(t, 'papel', -25)
            elif k == 'shade': p(t, 'golpe', -20, 2.5)
            elif k == 'film': p(t, 'proyector', -22, max(1.0, s['end'] - t))
            elif k == 'colorchart': p(t, 'marcador', -23)
            elif k == 'marker' and not near_tr: p(t, 'marcador', -25)
    ev += list(extra)
    ev.sort(key=lambda x: x[0])
    # no amontonar: si dos golpes cortos caen a menos de 0.12 s, se queda el primero
    out = []
    for x in ev:
        if out and x[0] - out[-1][0] < 0.12 and x[3] is None and out[-1][3] is None: continue
        out.append(x)
    return out


def auto_pasa():
    """Los 2.2 s más fuertes del auto deportivo que pasa."""
    x = clip('auto', 'amb'); n = int(0.1 * SR)
    e = np.sqrt(mavg((x ** 2).mean(1), n)); m = int(np.argmax(e))
    seg = x[max(0, m - int(1.2 * SR)): m + int(1.0 * SR)]
    return seg * (db(-12) / (e.max() + 1e-9))


def build_sfx(plan, total, voz_path, out_path, ambientes=(), extra=()):
    buf = np.zeros((int(total * SR) + SR, 2), np.float32)
    ev = eventos(plan, extra)
    for t, name, g, dur in ev:
        if isinstance(name, tuple): c = pop(name[1])
        elif name == 'auto_pasa': c = auto_pasa()
        elif name in ('proyector', 'reloj', 'aplausos', 'sirena'): c = clip(name, 'amb') * db(8)  # bucles: nivel de golpe suave
        else: c = clip(name)
        place(buf, c, t, g + BASE, dur, fin=0.05 if dur else 0.0, fout=0.3 if dur else 0.08)
    for name, t0, t1, g, off in ambientes:
        bed(buf, name, t0, t1, g + BASE, off=off)
    # ── regla: los efectos nunca por encima de la voz ──
    voz = load(voz_path)[:len(buf)]
    v = np.zeros(len(buf), np.float32); v[:len(voz)] = (voz ** 2).mean(1)
    ve = np.sqrt(mavg(v, W))
    habla = ve[ve > db(-45)]
    nivel_voz = float(np.median(habla))
    techo = nivel_voz * db(-MARGEN)
    hop = int(0.01 * SR); recort = None
    for _ in range(3):  # límite con anticipación: se repite hasta que ninguna ventana pase el techo
        se = np.sqrt(mavg((buf ** 2).mean(1), W))[::hop]
        g = np.minimum(1.0, techo / (se + 1e-9))
        r = W // hop
        gp = np.pad(g, (r, r), constant_values=1.0)
        g = np.lib.stride_tricks.sliding_window_view(gp, 2 * r + 1).min(1)
        k = 5; g = np.convolve(np.pad(g, (k, k), mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
        gain = np.interp(np.arange(len(buf)), np.arange(len(g)) * hop, g).astype(np.float32)
        if recort is None: recort = (gain < 0.98).mean() * 100
        buf *= gain[:, None]
    # tope suave para los golpes muy rápidos (pops, sellos): que no pasen de la mitad del pico de la voz
    c = float(np.abs(voz).max()) * 0.5
    buf = (np.tanh(buf / c) * c).astype(np.float32)
    se2 = np.sqrt(mavg((buf ** 2).mean(1), W))
    write(out_path, buf)
    peor = todb(se2.max()) - todb(nivel_voz)
    print(f'  {os.path.basename(out_path)}: {len(ev)} efectos · efecto más fuerte {peor:+.1f} dB respecto a la voz '
          f'(límite −{MARGEN:.0f} dB) · ventanas recortadas {recort:.1f} %')
    return peor


def build_music(cues, total, voz_path, out_path, rel=-13.0, xf=2.5, tail=4.0):
    """cues: [(inicio, pista, offset)]. Cada pista se iguala en volumen y queda `rel` dB por debajo de la voz (antes del ducking)."""
    buf = np.zeros((int(total * SR) + SR, 2), np.float32)
    voz = load(voz_path); v = (voz ** 2).mean(1)
    ve = np.sqrt(mavg(v, W)); nivel_voz = float(np.median(ve[ve > db(-45)]))
    for i, (a, name, off) in enumerate(cues):
        b = cues[i + 1][0] if i + 1 < len(cues) else total
        x = load(os.path.join(MUS, name + '.mp3'))
        x = x * (nivel_voz * db(rel) / rms(x[int(5 * SR):int(60 * SR)]))
        i0 = int(off * SR); n = int((b - a + (xf if i + 1 < len(cues) else 0)) * SR)
        seg = x[i0:i0 + n].copy()
        if len(seg) < n:  # si la pista se acaba, vuelve a empezar con fundido
            seg = np.concatenate([seg, x[:n - len(seg)]])
        fi = int((xf if i > 0 else 1.5) * SR)
        seg[:fi] *= np.linspace(0, 1, fi)[:, None]
        if i + 1 < len(cues):
            fo = int(xf * SR); seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
        place(buf, seg, a - (xf / 2 if i > 0 else 0), 0)
    e = int(total * SR); f = int(tail * SR)
    buf[e - f:e] *= np.linspace(1, 0, f)[:, None]; buf[e:] = 0
    write(out_path, buf)
    print(f'  {os.path.basename(out_path)}: {len(cues)} pistas')


LARGO_CUES = [(0.0, 'm_breaking_the_safe', 0.0), (97.02, 'm_langtan', 0.0), (146.69, 'm_king_of_thieves', 6.0),
              (204.42, 'm_fragment', 0.0), (293.67, 'm_best_kept_secrets', 0.0)]

if __name__ == '__main__':
    que = sys.argv[1] if len(sys.argv) > 1 else 'todo'
    os.makedirs(OUT, exist_ok=True)
    if que in ('largo', 'todo'):
        plan = json.load(open(os.path.join(ROOT, 'src', 'collage', 'dedicas.json')))
        voz = os.path.join(AUD, 'largo_narracion_completa.wav')
        T = plan['duration']
        esp = [(s['start'], s['end']) for s in plan['scenes'] if s['bg']['type'] == 'espacio']
        amb = [('fiesta', 0.0, 8.9, -18, 3.0), ('fiesta', 359.4, 372.6, -23, 20.0), ('proyector', 62.7, 66.6, -18, 0.0)]
        amb += [('espacio', a, b + 0.4, -14, (a * 7) % 30) for a, b in esp]
        extra = [(300.73 + 0.2, 'dados', -14, None)]
        print('largo')
        build_music(LARGO_CUES, T, voz, os.path.join(OUT, 'dedicas-collage-music.wav'))
        build_sfx(plan, T, voz, os.path.join(OUT, 'dedicas-collage-sfx.wav'), amb, extra)
    if que in ('shorts', 'todo'):
        MUSICA = {'Short1': ('m_breaking_the_safe', 0.0), 'Short2': ('m_langtan', 0.0), 'Short3': ('m_fragment', 8.0)}
        for sh in json.load(open(os.path.join(ROOT, 'src', 'collage', 'dedicas_shorts.json'))):
            n = sh['id'][-1]; voz = os.path.join(AUD, f'short_0{n}_narracion.wav'); T = sh['duration']
            print(sh['id'])
            nm, off = MUSICA[sh['id']]
            build_music([(0.0, nm, off)], T, voz, os.path.join(OUT, f'dedicas-cshort{n}-music.wav'), tail=1.5)
            esp = [(s['start'], s['end']) for s in sh['scenes'] if s['bg']['type'] == 'espacio']
            amb = [('espacio', a, b + 0.3, -14, 5.0) for a, b in esp]
            if n == '1': amb.append(('fiesta', 0.0, 5.0, -22, 3.0))
            build_sfx(sh, T, voz, os.path.join(OUT, f'dedicas-cshort{n}-sfx.wav'), amb)
