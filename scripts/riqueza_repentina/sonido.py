"""Música y efectos del video 8 «¿Y si te haces rico de golpe?», todo de Epidemic Sound.
Usa el mismo programa de los videos 5 a 7 (scripts/dedicas/sonido.py) para colocar los efectos y limitarlos
(siempre 6 dB o más por debajo de la voz). Lo nuevo de este video (reglas desde el 8.º video):
  · la música sigue la estructura: una pista por cambio del guion técnico, con fundidos cortos, y los silencios
    marcados antes de las revelaciones (la música baja casi a cero y regresa);
  · la música queda de 18 a 22 dB por debajo de la voz (el ducking final lo hace mux.sh);
  · efectos de textura sincronizados con cada animación (cinta, papel, marcador, lápiz, sello, gis…) y los propios
    del tema (tómbola, fichas, caja registradora, mazo, obturadores), sin whooshes ni golpes de manual.
Uso: python3 scripts/riqueza_repentina/sonido.py [largo|shorts|todo]"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'dedicas'))
import sonido as S

S.SFX = os.path.join(ROOT, 'recursos', 'sfx', 'rico8'); S.MUS = os.path.join(ROOT, 'recursos', 'musica', 'rico8')
AUD = os.path.join(ROOT, 'audio', '08-si-te-haces-rico-de-golpe'); OUT = os.path.join(ROOT, 'out')
SR = S.SR
MUSICA_REL = -14.0  # nivel de la música respecto a la voz antes del ducking (bajo la voz queda ≈ −20 dB)

# pista por escena donde entra (del guion técnico) → (archivo, desde qué segundo de la pista)
CUES = {1: ('m_nemesis', 0.0), 8: ('m_small_suggestion', 0.0), 17: ('m_rain_show', 0.0), 28: ('m_not_that_serious', 4.0),
        41: ('m_mindscape', 0.0), 46: ('m_college_dropout', 0.0), 50: ('m_nemesis', 38.0), 54: ('m_college_dropout', 34.0),
        60: ('m_never_ever', 0.0), 65: ('m_antelope_stride', 0.0), 71: ('m_sarabande', 0.0), 73: ('m_antelope_stride', 40.0),
        89: ('m_perugia', 0.0)}

# momentos en que la música baja o calla (escena, desde, hasta, dB): el silencio también es recurso
def caidas(sc):
    s = {x['n']: x for x in sc}
    pal = palabras()
    def w(n, word, k=1):
        hits = [t for p, t in pal if s[n]['start'] - 0.05 <= t < s[n]['end'] and p.startswith(word)]
        return hits[k - 1] if len(hits) >= k else s[n]['start']
    return [
        (s[2]['start'] + 0.2, s[3]['start'] - 0.1, -40),       # «dos dólares con cuarenta y seis»: silencio total
        (w(5, 'ganar') - 0.8, w(5, 'ganar') + 0.2, -12),       # pausa antes de la frase de Bud
        (w(34, 'la') - 0.2, s[35]['start'], -14),              # la suerte toca la puerta: casi silencio
        (s[45]['start'] + 2.0, s[46]['start'], -30),           # la música se va apagando
        (s[53]['start'], s[54]['start'], -40),                 # «Bud se salvó. Su dinero, no.»: silencio
        (w(75, 'nadie') - 0.6, w(75, 'nadie') + 0.4, -30),     # silencio corto antes de «nadie sabe»
        (w(94, 'era') - 0.9, w(94, 'era') + 0.1, -18),         # la música se queda en una nota antes de la frase
    ]

_pal = None
def palabras():
    global _pal
    if _pal is None:
        import re
        _pal = [(re.sub(r'[^\wáéíóúüñ]', '', w.lower()), s) for w, s, e in json.load(open(os.path.join(AUD, 'transcripcion_palabras_largo.json')))]
    return _pal


def build_music(sc, total, voz_path, out_path, xf=1.2, tail=4.0):
    buf = np.zeros((int(total * SR) + SR, 2), np.float32)
    voz = S.load(voz_path); v = (voz ** 2).mean(1)
    ve = np.sqrt(S.mavg(v, S.W)); nivel_voz = float(np.median(ve[ve > S.db(-45)]))
    starts = {x['n']: x['start'] for x in sc}
    cues = sorted((max(0.0, starts[n] - 0.15), nm, off) for n, (nm, off) in CUES.items())
    for i, (a, name, off) in enumerate(cues):
        b = cues[i + 1][0] if i + 1 < len(cues) else total
        x = S.load(os.path.join(S.MUS, name + '.mp3'))
        x = x * (nivel_voz * S.db(MUSICA_REL) / S.rms(x[int(5 * SR):int(60 * SR)]))
        i0 = int(off * SR); n = int((b - a + (xf if i + 1 < len(cues) else 0)) * SR)
        seg = x[i0:i0 + n].copy()
        while len(seg) < n:  # si la pista se acaba, vuelve a empezar (con un fundido en la unión)
            f = int(1.0 * SR); seg[-f:] *= np.linspace(1, 0, f)[:, None]
            nxt = x[:n - len(seg)].copy(); nxt[:f] *= np.linspace(0, 1, min(f, len(nxt)))[:, None][:len(nxt[:f])]
            seg = np.concatenate([seg, nxt])
        fi = int((xf if i > 0 else 0.8) * SR); seg[:fi] *= np.linspace(0, 1, fi)[:, None]
        if i + 1 < len(cues):
            fo = int(xf * SR); seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
        S.place(buf, seg, a - (xf / 2 if i > 0 else 0), 0)
    # caídas y silencios con rampas de 0.5 s
    env = np.ones(len(buf), np.float32)
    for t0, t1, g in caidas(sc):
        a, b, r = int(t0 * SR), int(t1 * SR), int(0.5 * SR)
        lo = S.db(g)
        env[a:b] = np.minimum(env[a:b], lo)
        env[max(0, a - r):a] = np.minimum(env[max(0, a - r):a], np.linspace(1, lo, a - max(0, a - r)))
        env[b:b + r] = np.minimum(env[b:b + r], np.linspace(lo, 1, len(env[b:b + r])))
    buf *= env[:, None]
    e = int(total * SR); f = int(tail * SR)
    buf[e - f:e] *= np.linspace(1, 0, f)[:, None]; buf[e:] = 0
    S.write(out_path, buf)
    print(f'  {os.path.basename(out_path)}: {len(cues)} cambios de pista, {len(caidas(sc))} silencios')


# ── efectos: uno por animación importante, sin saturar ──
STROKE = {'arrow', 'circle', 'underline', 'strike', 'x', 'check', 'path', 'line'}
def eventos(plan, extra=()):
    ev = []
    for s in plan['scenes']:
        if s.get('tr') and s['tr']['type'] in ('hoja', 'pagina'): ev.append((s['start'], 'papel', -17, None))
        gis = 'pizarron' in s['bg'].get('tex', '')
        for e in s['els']:
            k, t = e['k'], e['at']
            ent = e.get('enter')
            if k in ('cut', 'photo'):
                if ent == 'tape' or k == 'photo': ev.append((t + 0.12, 'cinta', -21, 0.7))
                elif ent in ('drop', 'slide-l', 'slide-r', 'slide-b'): ev.append((t + 0.05, 'papel', -23, None))
                if k == 'cut' and e.get('half') == 'l' and e.get('splitAt'): ev.append((e['splitAt'], 'rasgar', -15, None))
            elif k == 'paper': ev.append((t, 'papel', -21, None))
            elif k == 'stamp': ev.append((t, 'sello', -13, None))
            elif k == 'note':
                if e.get('paper'): ev.append((t, 'papel', -22, None))
                d = min(1.4, max(0.4, len(e['text']) * 0.035))
                ev.append((t + (0.25 if e.get('paper') else 0), 'gis' if gis else 'lapiz', -23, d))
            elif k in STROKE:
                ev.append((t, 'gis' if gis else 'marcador', -22, min(1.0, e.get('dur', 0.5) + 0.1)))
            elif k == 'chart':
                for se in e['series']: ev.append((se.get('at', t), 'marcador', -23, min(1.6, se.get('dur', 1.4))))
            elif k == 'doodle': ev.append((t, 'gis' if gis else 'lapiz', -24, 0.7))
            elif k == 'counter':
                d0 = t + e.get('delay', 0.6)
                ev.append((t + 0.05, 'papel', -24, None))
                if 'to' in e: ev.append((d0, 'reloj', -19, e.get('dur', 1.5)))
            elif k == 'dots':
                if 'area' in e: ev.append((t, 'gis', -25, 1.2))
                if e.get('one'): ev.append((e['one']['at'], 'click', -21, None))
            elif k == 'calendar':
                for mk in e['marks']: ev.append((mk['at'], 'cinta' if mk.get('src') else 'marcador', -24, 0.35))
            elif k == 'bars':
                for b in e['bars']: ev.append((b.get('at', t), 'click', -23, None))
            elif k == 'crash': ev.append((e.get('at', t), 'marcador', -22, min(2.2, e.get('dur', 2.0))))
            elif k == 'scrap': ev.append((t, 'papel', -24, None))
            elif k == 'combos':
                ev += [(t + i * 0.45, 'papel', -25, None) for i in range(int(e.get('dur', 2) / 0.45))]
                if e.get('win'): ev.append((e['win'] if isinstance(e['win'], (int, float)) else e['win'].get('at', t), 'marcador', -20, 0.5))
            elif k == 'impact' and e.get('hl'): ev.append((t, 'marcador', -25, 0.35))
    ev += list(extra)
    # sin saturar: el mismo efecto no se repite a menos de 0.22 s
    ev.sort(key=lambda x: x[0]); out, last = [], {}
    for x in ev:
        if x[0] - last.get(x[1], -9) >= 0.22: out.append(x); last[x[1]] = x[0]
    return out
S.eventos = eventos


def propios(plan):
    """Efectos del tema, escena por escena (lista de «Efectos» del guion técnico)."""
    s = {x['n']: x for x in plan['scenes']}
    pal = palabras()
    def w(n, word, k=1):
        hits = [t for p, t in pal if s[n]['start'] - 0.05 <= t < s[n]['end'] + 0.5 and p.startswith(word)]
        return hits[k - 1] if len(hits) >= k else s[n]['start']
    def el(n, src_part, field='at'):
        for e in s[n]['els']:
            if src_part in str(e.get('src', '')) or src_part == e.get('name'): return e.get(field, e['at'])
        return s[n]['start']
    ev = [
        (s[8]['start'] + 0.1, 'tombola', -19, 3.0), (w(8, 'ganar') + 0.1, 'caja', -17, 2.0),
        (el(28, 'recorte_028_a'), 'fichas', -18, 1.4), (el(28, 'recorte_028_b'), 'dados', -17, None),
        (el(30, 'recorte_028_b') + 0.05, 'dados', -18, None),
        (w(34, 'puerta') - 0.1, 'toc', -14, None),
        (el(35, 'recorte_028_a', 'grow'), 'fichas', -18, 1.6),
        (s[37]['start'] + 0.3, 'cartas', -20, 2.6),
        (el(37, 'n_crupier') + 0.3, 'fichas', -20, 1.2),
        (w(38, 'hora') + 0.1, 'caja', -19, 1.6),
        (el(43, 'recorte_043_b') + 0.1, 'impresora', -22, 2.6),
        (s[47]['start'] + 0.15, 'timbre', -20, 2.2),
        (el(51, 'recorte_051'), 'mazo', -13, None),
        (w(54, 'cobran'), 'caja', -20, 1.4),
        (el(58, 'recorte_n_moneda'), 'monedas', -18, None),
        *[(s[61]['start'] + d, 'obturador', -18, None) for d in (0.5, 1.2, 1.5, 2.6, 3.4)],
        (el(62, 'recorte_062') + 0.2, 'vidrio', -27, None),
        (s[67]['start'] + 1.0, 'cierre', -16, None),
        *[(q['at'], 'chat', -20, None) for e in s[68]['els'] if e['k'] == 'phone' for q in e['msgs']],
        (el(26, 'ratonera') + 0.25, 'cierre', -17, None), (el(50, 'ratonera') + 0.25, 'cierre', -17, None),
        (el(48, 'recorte_034') + 0.3, 'toc', -17, None),
        *[(s[70]['start'] + d, 'obturador', -19, None) for d in (0.4, 0.9, 1.3)],
        *[(s[73]['start'] + d, 'obturador', -20, None) for d in (0.5, 1.4)],
        (el(79, 'recorte_079'), 'caja_fuerte', -19, 1.6),
        (el(81, 'recorte_081'), 'colchon', -18, None),
        *[(w(83, 'cinco') + d, 'click', -22, None) for d in (0.0, 0.18, 0.36)],
        (el(98, 'button') + 0.8, 'click', -17, None),
    ]
    amb = [('oficina', s[1]['start'], s[2]['start'], -31, 0.0), ('oficina', s[19]['start'], s[20]['start'], -30, 40.0),
           ('puerto', s[25]['start'], s[26]['start'], -27, 10.0), ('casino', s[33]['start'], s[34]['start'], -27, 0.0),
           ('murmullo', s[39]['start'], s[40]['start'], -29, 0.0), ('murmullo', s[46]['start'], s[47]['start'], -27, 20.0),
           ('reloj', s[48]['start'], s[49]['start'], -24, 0.0), ('murmullo', s[78]['start'], s[79]['start'], -30, 35.0),
           ('oficina', s[82]['start'], s[83]['start'], -30, 80.0), ('pajaros', w(96, 'conservarlos'), s[97]['start'], -27, 5.0)]
    return ev, amb


if __name__ == '__main__':
    que = sys.argv[1] if len(sys.argv) > 1 else 'todo'
    os.makedirs(OUT, exist_ok=True)
    if que in ('largo', 'todo'):
        plan = json.load(open(os.path.join(ROOT, 'src', 'editorial', 'rico8.json')))
        voz = os.path.join(AUD, 'largo_narracion_completa.wav'); T = plan['duration']
        print('largo')
        build_music(plan['scenes'], T, voz, os.path.join(OUT, 'rico8-music.wav'))
        ev, amb = propios(plan)
        S.build_sfx(plan, T, voz, os.path.join(OUT, 'rico8-sfx.wav'), amb, extra=ev)
    if que in ('shorts', 'todo'):
        EXTRA = {  # efectos del tema por short (tabla de 03_shorts.md)
            'Short1': lambda sh: [(sh['scenes'][0]['start'] + 0.1, 'tombola', -20, 2.5), (sh['scenes'][4]['start'] + 0.2, 'toc', -16, None)],
            'Short2': lambda sh: [(sh['scenes'][2]['els'][2]['at'] + 0.1, 'impresora', -22, 2.0), (sh['scenes'][3]['els'][0]['at'], 'caja', -19, 1.4),
                                  (sh['scenes'][4]['els'][0]['at'] + 0.15, 'mazo', -13, None)],
            'Short3': lambda sh: [(sh['scenes'][0]['start'] + d, 'obturador', -19, None) for d in (0.3, 0.9, 1.4, 2.6)] +
                                 [(sh['scenes'][2]['start'] + 0.2, 'toc', -15, None), (sh['scenes'][4]['start'] + 1.0, 'cierre', -16, None)] +
                                 [(q['at'], 'chat', -20, None) for q in sh['scenes'][3]['els'][0]['msgs']],
        }
        for sh in json.load(open(os.path.join(ROOT, 'src', 'editorial', 'rico8_shorts.json'))):
            n = sh['id'][-1]; voz = os.path.join(AUD, f'short_0{n}_narracion.wav'); T = sh['duration']
            print(sh['id'])
            nm, off = sh['music']
            buf = np.zeros((int(T * SR) + SR, 2), np.float32)
            v = S.load(voz); ve = np.sqrt(S.mavg((v ** 2).mean(1), S.W)); nv = float(np.median(ve[ve > S.db(-45)]))
            x = S.load(os.path.join(S.MUS, nm + '.mp3')); x = x * (nv * S.db(MUSICA_REL) / S.rms(x[int(5 * SR):int(60 * SR)]))
            seg = x[int(off * SR):int(off * SR) + int(T * SR)].copy()
            f = int(0.6 * SR); seg[:f] *= np.linspace(0, 1, f)[:, None]
            end = sh['musicCut'] or T  # se corta en silencio antes de la última frase, o se va al final
            e = min(len(seg), int(end * SR)); fo = int((0.5 if sh['musicCut'] else 1.5) * SR)
            seg[e - fo:e] *= np.linspace(1, 0, fo)[:, None]; seg[e:] = 0
            S.place(buf, seg, 0, 0)
            S.write(os.path.join(OUT, f'rico8-short{n}-music.wav'), buf)
            S.build_sfx(sh, T, voz, os.path.join(OUT, f'rico8-short{n}-sfx.wav'), (), extra=EXTRA[sh['id']](sh))
