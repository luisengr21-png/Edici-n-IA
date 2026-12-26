"""Plan de los 3 shorts del video 8 (vertical 1080×1920, estilo editorial) → src/editorial/rico8_shorts.json
Las escenas siguen la tabla de 03_shorts.md. Los subtítulos van palabra por palabra con el texto del guion
(las palabras que la transcripción no oye, como el susurro final del short 1, toman el tiempo de las vecinas).
Regla: el texto en pantalla no repite lo que dicen los subtítulos en ese momento; donde sale la frase poética en
serif, los subtítulos se apagan para que la frase no se lea dos veces.
Uso: python3 scripts/riqueza_repentina/plan_shorts.py"""
import difflib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import plan as P  # atajos de elementos y mapas del largo
from plan import R, FO, V, BOLETO, BOLETA, cut, photo, pers, imp, serif, note, stamp, arrow, circ, xm, chk, line, path, doodle, paper, L, BAR, strike, REAL
AUD = P.AUD
nz = P.nz

def palabras_guion(n):
    t = open(os.path.join(HERE, 'tts', f'short_0{n}.txt')).read()
    t = re.sub(r'\[[^\]]*\]', ' ', t).replace('…', ' ')
    return t.split()

def alinear(n):
    """Palabras del guion con su tiempo [palabra, inicio, fin]."""
    g = palabras_guion(n)
    w = json.load(open(os.path.join(AUD, f'transcripcion_palabras_short_0{n}.json')))
    # la transcripción no oye el susurro del short 1 y escribe «La siguió» donde la voz dice «Ella siguió»
    w = [['Ella' if (x[0] == 'La' and k + 1 < len(w) and w[k + 1][0].startswith('siguió')) else x[0], x[1], x[2]] for k, x in enumerate(w)]
    a = [nz(x)[0] if nz(x) else '' for x in g]; b = [nz(x[0])[0] if nz(x[0]) else '' for x in w]
    t = [None] * len(g)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size): t[blk.a + k] = (w[blk.b + k][1], w[blk.b + k][2])
    # huecos: reparte el tiempo entre las palabras conocidas de antes y de después
    i = 0
    while i < len(g):
        if t[i] is None:
            j = i
            while j < len(g) and t[j] is None: j += 1
            t0 = t[i - 1][1] if i > 0 else 0.0
            t1 = t[j][0] if j < len(g) else json.load(open(os.path.join(AUD, f'short_0{n}_meta.json')))['duration'] - 0.3
            if i > 0 and j < len(g) and t1 - t0 > 2.0:  # silencio largo (pausa antes del susurro): las palabras van al final
                t0 = t1 - 0.32 * (j - i)
            d = (t1 - t0) / (j - i)
            for k in range(i, j): t[k] = (round(t0 + d * (k - i), 2), round(t0 + d * (k - i + 1) - 0.02, 2))
            i = j
        else: i += 1
    return [[g[k], t[k][0], t[k][1]] for k in range(len(g))]

# ── escenas: (palabra donde empieza, fondo, elementos) ──
TX = lambda k, i=0: f'rico8/texturas/{k}_{i}.jpg'
SH = {
 1: dict(music=('m_small_suggestion', 0.0), cut_before='suerte', scenes=[
     ('en', TX('papel_verde', 1), [
         cut(R('n_bolas'), 0.0, 560, 560, w=1040, enter='none', out='@mujer', exit='fade'),
         photo(REAL('adams'), '@mujer', 540, 500, 960, 680, rot=-2),
         cut(BOLETO, '@lotería', 770, 960, h=260, rot=8, enter='drop'),
         stamp('LA PRIMERA', '@lotería+0.35', 310, 970, size=100, rot=-8)]),
     ('y', TX('papel_negro', 2), [
         cut(BOLETO, 0.0, 480, 330, h=380, rot=-6, enter='none', out='@evelyn', exit='fade'),
         cut(BOLETO, '@volvió', 600, 720, h=380, rot=9, enter='drop', out='@evelyn', exit='fade'),
         photo(REAL('adams'), '@evelyn', 540, 430, 940, 640, rot=2),
         cut(R('n_billetes'), '@cinco', 800, 900, h=440, rot=20, enter='drop'),
         stamp('OTRA VEZ', '@dos', 310, 970, color='yellow', size=110)]),
     ('pero', TX('fieltro_verde', 0), [
         cut(R('028_a'), 0.05, 360, 420, h=680, out='@viajaba', exit='fade'),
         cut(R('028_b'), '@apostar', 750, 900, w=520, rot=-8, out='@viajaba', exit='fade'),
         photo(V('033'), '@viajaba', 540, 430, 980, 640, rot=2, off=3),
         photo(FO('foto_n_tragamonedas'), '@quedaba-0.1', 540, 900, 980, 560, rot=-2, pos='40% 50%', enter='drop')]),
     ('años', TX('papel_negro_arrugado', 2), [
         cut(R('n_billetes'), 0.05, 540, 580, h=960, rot=6, enter='drop', moveAt='@había-0.1', move=[700, -1700], moveDur=1.6, out='@terminó'),
         cut(R('006'), '@terminó', 540, 640, w=960, enter='tape', tape=True)]),
     ('la', TX('papel_envejecido', 1), [
         cut(R('034'), 0.0, 790, 640, h=900, enter='fade'),
         dict(serif('La suerte le tocó la puerta dos veces.', 0.25, 60, 560, 92, 440), caption_off=True, out='@ella'),
         cut(BOLETO, '@apostando', 290, 640, h=260, rot=-7, enter='drop')]),
 ]),
 2: dict(music=('m_mindscape', 0.0), cut_before=None, scenes=[
     ('un', TX('pizarron_verde', 1), [
         photo(REAL('mandel'), 0.0, 540, 420, 960, 680, rot=-2, enter='none'),
         *[cut(BOLETA(i), f'@catorce+{i * 0.1:.2f}', 126 + (i % 7) * 138, 880 + (i // 7) * 170, h=150, rot=(i % 3 - 1) * 5, enter='drop', sobre=True) for i in range(14)]]),
     ('stefan', TX('papel_negro_arrugado', 1), [
         photo(REAL('mandel_periodico'), 0.05, 540, 380, 900, 640, rot=2, out='@si', exit='fade'),
         cut(R('083'), '@cuenta', 540, 900, h=440, out='@si', exit='fade'),
         dict(k='combos', at='@si+0.2', area=[130, 90, 970, 1100], cols=2, rows=9, dur=2.0, win=dict(i=9, at='@ganas'))]),
     ('en', TX('carton', 0), [
         path(0.05, P.contorno(P.VA_R, P.proyecta(P.VA_R, (90, 90, 990, 470))), color='#111111', w=5, dur=0.9, fill='#3a5f8a', fillOp=0.95),
         cut(R('n_socios'), '@juntó', 540, 690, w=880, enter='slide-l'),
         cut(R('043_b'), '@imprimió', 270, 990, h=270, enter='slide-l'),
         *[cut(BOLETA(i), f'@millones+{i * 0.13:.2f}', 560 + i * 88, 1000 - (i % 2) * 12, h=270, rot=-10 + i * 5, enter='slide-r') for i in range(5)],
         *[cut(BOLETA(i), f'@mandó+{i * 0.18:.2f}', x, y, h=130, rot=r, enter='drop', sobre=True) for i, (x, y, r) in enumerate([(420, 380, -8), (600, 260, 6), (760, 370, -5), (260, 420, 9), (860, 250, 4), (600, 420, -10)])]]),
     ('el', TX('papel_verde', 3), [
         cut(R('n_billetes'), 0.05, 540, 470, h=860, rot=8, enter='drop'),
         stamp('PREMIO MAYOR', '@premio', 540, 990, color='yellow', size=130, rot=-5)]),
     ('y', TX('papel_negro', 1), [
         cut(R('051'), 0.05, 600, 340, h=440, enter='drop'),
         cut(BOLETA(0), '@loterías', 540, 850, h=560, rot=-5, enter='drop'),
         stamp('SE ACABÓ', '@reglas', 540, 860, size=170, sobre=True)]),
 ]),
 3: dict(music=('m_not_that_serious', 4.0), cut_before='cerrar', scenes=[
     ('en', TX('pizarron_verde', 1), [
         photo(REAL('campbell_cheque'), 0.0, 540, 360, 980, 560, rot=-2, enter='none'),
         photo(REAL('campbell_mesa'), '@premio', 540, 870, 860, 500, rot=2)]),
     ('y', TX('papel_negro', 3), [
         photo(REAL('campbell_mesa'), 0.0, 540, 590, 980, 960, rot=-1, pos='38% 50%', kb=0.4),
         circ('@guantes', 540, 880, 250, 120, w=14)]),
     ('parece', TX('papel_verde', 2), [
         pers('047', 0.05, 310, 680, 860),
         cut(R('n_billetes'), '@tenía', 810, 620, h=820, rot=6, enter='drop', out='@repente', exit='fade'),
         cut(R('n_chisme'), '@salen', 760, 720, h=780, enter='slide-r')]),
     ('llaman', TX('fotocopia', 3), [
         dict(k='phone', at=0.0, x=540, y=620, h=1040, wr=0.72, tz=1.45, rot=-2, enter='none', title='Primos y tíos', sub='37 participantes', msgs=[
             dict(who='Primo Beto', msg='¿Le entras conmigo?', at='@negocio'), dict(who='Cuñado', msg='Te lo pago el lunes', at='@préstamo'),
             dict(who='Tía Lety', msg='Es urgente, mijo', at='@emergencia'), dict(who='Tía Lety', msg='Otra vez yo…', at='@acaba-0.3')])]),
     ('por', TX('papel_negro_arrugado', 3), [pers('067', 0.1, 540, 640, 900, once=True, len=4)]),
 ]),
}


def build(n):
    sp = SH[n]
    words = alinear(n)
    meta = json.load(open(os.path.join(AUD, f'short_0{n}_meta.json')))
    T = round(meta['duration'] + 0.9, 2)
    toks = [(nz(w)[0] if nz(w) else '', s) for w, s, e in words]
    # inicio de cada escena: la primera vez que aparece su palabra después de la escena anterior
    starts, k = [], 0
    for i, (w0, bg, els) in enumerate(sp['scenes']):
        if i == 0: starts.append(0.0); continue
        while toks[k][0] != w0: k += 1
        starts.append(round(toks[k][1] - 0.1, 2)); k += 1
    scenes, errs, offs = [], [], []
    for i, (w0, bg, els) in enumerate(sp['scenes']):
        st = starts[i]; en = starts[i + 1] if i + 1 < len(starts) else T
        wt = [(t, s) for t, s in toks if st - 0.05 <= s < en]
        def when(v):
            if isinstance(v, (int, float)): return round(st + v, 2)
            m = re.match(r'@([^#+\-]+)(?:#(\d+))?([+\-][\d.]+)?$', v)
            w, occ, adj = nz(m.group(1))[0], int(m.group(2) or 1), float(m.group(3) or 0)
            hits = [s for t, s in wt if t.startswith(w)]
            if len(hits) < occ: errs.append(f'short {n} escena {i + 1}: falta «{m.group(1)}»'); return st
            return round(max(st, hits[occ - 1] + adj), 2)
        out = []
        for e in els:
            e = json.loads(json.dumps(e))
            for f in ('at', 'out', 'grow', 'moveAt'):
                if f in e and not isinstance(e[f], bool): e[f] = when(e[f])
            if e['k'] == 'paper':
                for l in e['lines']:
                    l['at'] = when(l.get('at', 0))
                    if 'hl' in l: l['hl'] = when(l['hl'])
            for q in e.get('msgs', []) + ([e['win']] if e['k'] == 'combos' else []): q['at'] = when(q['at'])
            if e['k'] == 'serif' and e.pop('sync', False):
                e['times'] = [round(e['at'] + j * 0.3, 2) for j in range(len(e['text'].split()))]
            out.append(e)
        scenes.append(dict(n=i + 1, start=st, end=round(en, 2), bg=dict(tex=bg, light=any(x in bg for x in ('carton', 'envejecido'))), els=out))
    if errs: sys.exit('\n'.join(errs))
    # la frase en serif reemplaza a los subtítulos: se toman sus tiempos de la voz
    for sc in scenes:
        for e in sc['els']:
            if e['k'] == 'serif':
                ws = [s for (t, s) in toks if sc['start'] - 0.05 <= s]
                e['times'] = [round(x, 2) for x in ws[:len(e['text'].split())]]
                e['at'] = e['times'][0]
    offs = [[e['at'], e.get('out', sc['end'])] for sc in scenes for e in sc['els'] if e.get('caption_off')]
    caps = [[w, s, e] for w, s, e in words if not any(a - 0.05 <= s < b for a, b in offs)]
    cut_t = None
    if sp['cut_before']:
        w, occ = (sp['cut_before'].split('#') + ['1'])[:2]
        hits = [s for t, s in toks if t.startswith(w)]
        cut_t = round(hits[int(occ) - 1] - 0.45, 2)
    return dict(id=f'Short{n}', duration=T, audioEnd=meta['duration'], scenes=scenes, words=caps,
                music=sp['music'], musicCut=cut_t)


# ── miniaturas de los shorts (1080×1920): un elemento fuerte y 2 a 4 palabras que complementan el título ──
def mini(bg, els):
    for e in els: e['at'] = -6.0; e['float'] = False
    return dict(duration=1, audioEnd=1, scenes=[dict(n=1, start=-6.0, end=10, bg=dict(tex=bg, light='carton' in bg or 'envejecido' in bg), els=els)])
MINIS = {
 # título: «Ganó la lotería DOS veces seguidas… y terminó en una casa rodante»
 'Short1': mini(TX('tinta', 3), [
     photo(REAL('adams'), 0, 540, 420, 980, 680, rot=-2, enter='none'),
     cut(BOLETO, 0, 330, 930, h=330, rot=-9, enter='none'), cut(BOLETO, 0, 750, 960, h=330, rot=8, enter='none'),
     imp('¿Y LA', 0, 70, 1290, 190, color='white'), imp('TERCERA?', 0, 70, 1555, 230, hl='yellow')]),
 # título: «Este hombre se ganó la lotería 14 veces… con matemáticas»
 'Short2': mini(TX('pizarron_verde', 2), [
     photo(REAL('mandel'), 0, 540, 430, 980, 700, rot=-2, enter='none'),
     *[cut(BOLETA(i), 0, 660 + (i % 3) * 140, 900 + (i // 3) * 190, h=230, rot=(i % 3 - 1) * 8, enter='none') for i in range(6)],
     cut(R('083'), 0, 300, 960, h=460, rot=-6, enter='none'),
     imp('CERO', 0, 70, 1335, 210, color='white'), imp('SUERTE', 0, 70, 1615, 250, hl='orange', hlInk='#111111')]),
 # título: «Fue a cobrar la lotería disfrazado… y tenía razón»
 'Short3': mini(TX('fotocopia', 0), [
     photo(REAL('campbell_mesa'), 0, 540, 600, 1000, 1040, rot=-2, pos='38% 50%', enter='none'),
     circ(0, 560, 545, 190, 230, w=18, dur=0.01),
     imp('NADIE', 0, 70, 1285, 210, color='white'), imp('DEBE SABER', 0, 70, 1545, 200, hl='yellow')]),
}


if __name__ == '__main__':
    json.dump(MINIS, open(os.path.join(ROOT, 'src', 'editorial', 'rico8_shorts_mini.json'), 'w'), ensure_ascii=False)
    out = [build(n) for n in (1, 2, 3)]
    json.dump(out, open(os.path.join(ROOT, 'src', 'editorial', 'rico8_shorts.json'), 'w'), ensure_ascii=False)
    from revisar_escenas import minuscula, textos
    mal = [f"{s['id']}: «{t}» empieza con minúscula" for s in out + [dict(v, id=k) for k, v in MINIS.items()] for sc in s['scenes'] for e in sc['els'] for t in textos(e) if minuscula(t)]
    mal += [f"{s['id']} escena {sc['n']}: fondo con manchas o periódico detrás de los subtítulos" for s in out for sc in s['scenes'] if any(x in sc['bg']['tex'] for x in ('periodico', 'tinta'))]
    if mal: sys.exit('\n'.join(mal))
    for s in out: print(s['id'], s['duration'], 's ·', len(s['scenes']), 'escenas ·', len(s['words']), 'palabras con subtítulo · corte de música', s['musicCut'])
