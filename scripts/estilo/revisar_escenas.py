"""Revisión automática de las escenas del estilo editorial (CLAUDE.md, «Revisión automática de las escenas»).
Dibuja en pequeño la silueta de cada elemento del plan (textos con su letra real, recortes con su transparencia) y avisa si:
- el fondo se queda solo más de 1 segundo;
- un texto o un sello se sale de la pantalla o queda pegado a la orilla;
- un texto o un sello se encima con otro texto, una foto o un recorte (salvo que el plan diga «sobre=True» a propósito);
- un personaje no cabe completo en la pantalla;
- un texto empieza con minúscula, o se usa una letra que el creador ya descartó;
- hay letras a mano sobre un fondo con manchas, o una foto sobre un fondo de periódico;
- la escena deja vacío un tercio completo de la pantalla con pocos elementos (aviso, no error).
Uso: python3 scripts/estilo/revisar_escenas.py src/editorial/rico8.json"""
import functools, io, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PUB = os.path.join(ROOT, 'public')
Q = 4; W, H = 1920 // Q, 1080 // Q
VACIO = 1.0; MARGEN = 30  # segundos de fondo solo que se permiten; px libres a la orilla para textos
SERIF = 'canal/fonts/dm-serif-display-400.woff2'
VETADAS = ('hespera',)  # letras que el creador pidió no volver a usar
QUIETO = 5.0  # segundos sin que cambie nada (aviso)


def _woff(p):
    from fontTools.ttLib import TTFont
    f = TTFont(p); f.flavor = None; b = io.BytesIO(); f.save(b); return b.getvalue()

@functools.lru_cache(None)
def _raw(fam, serif):
    p = {'anton': 'canal/fonts/anton-regular.ttf', 'hand': 'canal/fonts/caveat-700.woff2', 'serif': serif}[fam]
    p = os.path.join(PUB, p)
    return _woff(p) if p.endswith('.woff2') else open(p, 'rb').read()

@functools.lru_cache(None)
def fuente(fam, size, serif): return ImageFont.truetype(io.BytesIO(_raw(fam, serif)), max(4, int(size)))

@functools.lru_cache(None)
def silueta(src):
    f = os.path.join(PUB, src)
    if src.endswith('.webm'):
        import subprocess
        b = subprocess.check_output(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-ss', '1', '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'])
        im = Image.open(io.BytesIO(b))
    else: im = Image.open(f)
    a = im.convert('RGBA').getchannel('A'); a.thumbnail((500, 500)); return a.point(lambda v: 255 if v > 60 else 0)


def lineas(text, f, maxw):
    if not maxw: return [text]
    out, cur = [], ''
    for w in text.split(' '):
        n = (cur + ' ' + w).strip()
        if cur and f.getlength(n) > maxw: out.append(cur); cur = w
        else: cur = n
    return out + [cur]

def pega(mask, x, y, rot=0, flip=False):
    """Pone una silueta centrada en (x, y) sobre un lienzo más grande que la pantalla (para saber si se sale)."""
    if flip: mask = mask.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: mask = mask.rotate(-rot, expand=True)
    c = Image.new('L', (W * 3, H * 3)); c.paste(255, (int(W + x / Q - mask.width / 2), int(H + y / Q - mask.height / 2)), mask); return np.asarray(c) > 0

def forma(e, serif):
    k = e['k']; x, y, rot = e.get('x', 0), e.get('y', 0), e.get('rot', 0) or 0
    if k in ('cut', 'pers'):
        s = silueta(e['src']); r = s.width / s.height
        w, h = (e['w'], e['w'] / r) if e.get('w') else (e['h'] * r, e['h'])
        return pega(s.resize((max(1, int(w / Q)), max(1, int(h / Q)))), x, y, rot, e.get('flip'))
    if k in ('photo', 'paper'): return pega(Image.new('L', (int(e['w'] / Q), int(e['h'] / Q)), 255), x, y, rot)
    if k == 'scrap': return pega(Image.new('L', (int(e['size'] * .95 / Q), int(e['size'] * 1.2 / Q)), 255), x, y, rot)
    if k == 'phone': return pega(Image.new('L', (int(e['h'] * e.get('wr', .5) / Q), int(e['h'] / Q)), 255), x, y, rot)
    if k == 'counter':
        f = fuente('anton', e['size'], serif); n = len(f"{e['from']:,}")
        return pega(Image.new('L', (int((n * (e['size'] * .58 + 6) + 60) / Q), int(e['size'] * 1.9 / Q)), 255), x, y)
    if k == 'calendar': return pega(Image.new('L', (int(e['cols'] * e['cw'] / Q), int(e['rows'] * e['ch'] / Q)), 255), x, y)
    if k in ('impact', 'note', 'serif', 'stamp'):
        fam = {'impact': 'anton', 'stamp': 'anton', 'note': 'hand', 'serif': 'serif'}[k]; size = e['size']
        f = fuente(fam, size, serif); ls = lineas(e['text'], f, e.get('maxW'))
        lh = {'impact': e.get('lh', 1.02), 'stamp': 1.5, 'note': 1.05, 'serif': 1.18}[k] * size
        tw = max(f.getlength(l) + (len(l) * .5 if k == 'impact' else 0) for l in ls); w, h = tw, lh * len(ls)
        if k == 'stamp': w += size * .85 + 2 * len(e['text']); h += size * .15
        if k == 'note': w += size * .12
        if k == 'note' and e.get('paper'): w += size * .9; h += size * .64
        if e.get('hl'): w += size * .28
        al = e.get('align', 'left'); bw = e.get('maxW') or tw
        cx = x if k == 'stamp' else x + tw / 2 if al == 'left' else x - tw / 2 if al == 'right' else x
        return pega(Image.new('L', (int(w / Q), int(h / Q)), 255), cx, y, rot if k in ('note', 'stamp') else 0)
    c = Image.new('L', (W * 3, H * 3)); d = ImageDraw.Draw(c); p = lambda a, b: (W + a / Q, H + b / Q)
    if k == 'crash': b = e['box']; d.rectangle([*p(b[0] - 110, b[1]), *p(b[2], b[3])], fill=255)
    elif k == 'combos': b = e['area']; d.rectangle([*p(b[0], b[1]), *p(b[2], b[3])], fill=255)
    elif k == 'dots':
        ps = e.get('pts') or [[e['area'][0] + (i % 20) / 19 * (e['area'][2] - e['area'][0]), e['area'][1] + (i // 20) / 9 * (e['area'][3] - e['area'][1])] for i in range(200)]
        for a, b in ps: q = p(a, b); d.ellipse([q[0] - 2, q[1] - 2, q[0] + 2, q[1] + 2], fill=255)
    elif k == 'bars':
        for i, b in enumerate(e['bars']): X = e['x'] + i * (e['bw'] + e['gap']); d.rectangle([*p(X, e['base'] - b['h']), *p(X + e['bw'], e['base'])], fill=255)
    elif k == 'chart':
        for s in e['series']: d.line([p(*q) for q in s['pts']], fill=255, width=4)
    elif k == 'path':
        for s in (e['d'] if isinstance(e['d'], list) else [e['d']]):
            v = s.replace('M', ' ').replace('L', ' ').replace('Z', ' ').replace('Q', ' ').split()
            q = [p(float(v[i]), float(v[i + 1])) for i in range(0, len(v) - 1, 2)]
            if len(q) > 2: d.polygon(q, fill=255 if e.get('fill') else None, outline=255)
    elif k == 'line': d.line([p(*q) for q in e['pts']], fill=255, width=max(1, int(e['w'] / Q)))
    elif k in ('arrow', 'underline', 'strike'): d.line([p(e['x1'], e['y1']), p(e['x2'], e['y2'])], fill=255, width=3)
    elif k == 'circle': d.ellipse([*p(x - e['rx'], y - e['ry']), *p(x + e['rx'], y + e['ry'])], outline=255, width=3)
    elif k in ('x', 'check', 'doodle'): s = e.get('size', 160) / 2; d.rectangle([*p(x - s, y - s), *p(x + s, y + s)], outline=255, width=2)
    return np.asarray(c) > 0

TEXTO = ('impact', 'note', 'serif', 'stamp'); BULTO = ('cut', 'pers', 'photo', 'paper', 'phone', 'counter', 'calendar', 'combos', 'bars', 'scrap', 'chart')

def textos(e):
    """Todo lo que se lee de un elemento."""
    out = [e[c] for c in ('text', 'label', 'title', 'sub') if isinstance(e.get(c), str)]
    out += [l['text'] for l in e.get('lines', []) if l.get('text')] + [x['label'] for c in ('series', 'bars') for x in e.get(c, []) if isinstance(x, dict) and x.get('label')]
    return out + [m[c] for m in e.get('msgs', []) for c in ('who', 'msg')]

def minuscula(t):
    """¿El texto empieza con minúscula? (se saltan signos como ¿ ¡ « y comillas; un número al inicio no cuenta)"""
    t = t.lstrip('¿¡«»“”"\'(…. '); return bool(t) and t[0].islower()

def revisar(plan):
    serif = SERIF
    err, av = [], []; dentro = np.zeros((H * 3, W * 3), bool); dentro[H:2 * H, W:2 * W] = True
    for f in (plan.get('fonts') or {}):
        if f.lower() in VETADAS: err.append(f'letra descartada por el creador: {f}')
    for s in plan['scenes']:
        n, a, b = s['n'], s['start'], s['end']; vivo = bool(s['bg'].get('video') or s['bg'].get('img')); els = []
        for e in s['els']:
            t0, t1 = e['at'], e['out'] if e.get('out') else b
            if e.get('moveAt') and e['move'][0] and abs(e['move'][0]) <= 900 and not e['move'][1]:  # se recorre dentro de la pantalla
                els.append((e, t0, e['moveAt'], forma(e, serif))); t0, e = e['moveAt'], dict(e, x=e['x'] + e['move'][0])
            elif e.get('moveAt') and (abs(e['move'][0]) > 900 or abs(e['move'][1]) > 900):
                if e['y'] > 1100: t0, e = e['moveAt'] + e.get('moveDur', 1), dict(e, x=e['x'] + e['move'][0], y=e['y'] + e['move'][1])
                else: t1 = min(t1, e['moveAt'] + e.get('moveDur', 1) * .5)
            els.append((e, t0, t1, forma(e, serif)))
        # 1. fondo solo
        t = a
        for t0, t1 in sorted((q[1], q[2]) for q in els if q[0]['k'] not in ('circle', 'underline', 'strike')):
            if t0 - t > VACIO and not vivo: err.append(f'{n}: fondo solo de {t - a:.1f} a {t0 - a:.1f} s')
            t = max(t, t1)
        if min(b, plan['audioEnd']) - t > VACIO and not vivo: err.append(f'{n}: fondo solo al final ({t - a:.1f} s)')
        for t in (t for e in s['els'] for t in textos(e)):
            if minuscula(t): err.append(f'{n}: «{t}» empieza con minúscula')
        # fondo que compite: periódico o tinta detrás de una foto o de letras escritas a mano sin papel
        if any(x in s['bg'].get('tex', '') for x in ('periodico', 'tinta')):
            for e in s['els']:
                if e['k'] == 'note' and not e.get('paper'): err.append(f"{n}: «{e['text']}» va sobre un fondo con manchas o letras; se confunde")
                if e['k'] == 'photo' and 'periodico' in s['bg']['tex']: err.append(f"{n}: foto sobre fondo de periódico; se confunde ({e['src'].split('/')[-1]})")
        for i, (e, t0, t1, m) in enumerate(els):
            # 2. orillas
            if e['k'] in TEXTO:
                ys, xs = np.nonzero(m); x0, x1, y0, y1 = (xs.min() - W) * Q, (xs.max() - W) * Q, (ys.min() - H) * Q, (ys.max() - H) * Q
                if x0 < MARGEN or x1 > 1920 - MARGEN or y0 < MARGEN or y1 > 1080 - MARGEN: err.append(f"{n}: «{e['text']}» pegado a la orilla o fuera (x {x0}–{x1}, y {y0}–{y1})")
                # 3. encimados
                for j, (o, u0, u1, k2) in enumerate(els):
                    if i == j or o['k'] not in TEXTO + BULTO or (o['k'] in TEXTO and j < i) or e.get('sobre') or o.get('sobre') or min(t1, u1) - max(t0, u0) < 0.35: continue
                    c = (m & k2).sum() / m.sum()
                    if c > 0.015: err.append(f"{n}: «{e['text']}» se encima con {o.get('text') or o.get('src', o['k']).split('/')[-1]} ({c * 100:.0f} %)")
            # 4. personaje completo (los de medio cuerpo sí llegan a la orilla de abajo)
            if e['k'] == 'pers':
                f = 1 - (m & dentro).sum() / m.sum()
                if f > 0.004: err.append(f"{n}: el personaje se sale de la pantalla ({f * 100:.1f} %)")
        # 6. escena quieta: nada entra, sale ni cambia en más de QUIETO s (lo que ya se mueve solo no cuenta)
        solo = s['bg'].get('video') or any(e['k'] in ('counter', 'combos', 'dots', 'serif', 'crash') or str(e.get('src', '')).endswith(('.mp4', '.webm')) for e in s['els'])
        if not solo:
            ts = {a, min(b, plan['audioEnd'])}
            for e in s['els']:
                ts |= {e[k] for k in ('at', 'out', 'moveAt', 'grow', 'rotAt', 'splitAt') if isinstance(e.get(k), (int, float)) and e[k] > a}
                for g in ('lines', 'marks', 'msgs', 'bars', 'series'): ts |= {x['at'] for x in e.get(g) or [] if isinstance(x, dict) and isinstance(x.get('at'), (int, float))}
            ts = sorted(x for x in ts if a <= x <= min(b, plan['audioEnd']))
            for x, y in zip(ts, ts[1:]):
                if y - x > QUIETO: av.append(f'{n}: escena quieta {y - x:.1f} s (de {x - a:.1f} a {y - a:.1f} s)')
        # 5. tercios vacíos al final de la escena
        if not vivo and els:
            tot = np.zeros_like(dentro)
            for e, t0, t1, m in els:
                if t1 >= b - 0.6: tot |= m
            v = tot[H:2 * H, W:2 * W]; c = [v[:, i * W // 3:(i + 1) * W // 3].mean() for i in range(3)]
            if min(c) < 0.015: av.append(f"{n}: tercio {'izquierdo central derecho'.split()[c.index(min(c))]} vacío ({'/'.join(f'{x * 100:.0f}' for x in c)} %)")
    return err, av

if __name__ == '__main__':
    err, av = revisar(json.load(open(sys.argv[1])))
    print('AVISOS (composición):', *av, sep='\n  '); print(f'PROBLEMAS: {len(err)}', *err, sep='\n  '); sys.exit(1 if err else 0)
