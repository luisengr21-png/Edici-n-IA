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
from plan import R, FO, V, BOLETO, cut, photo, pers, imp, serif, note, stamp, arrow, circ, xm, chk, line, path, doodle, paper, L, BAR, strike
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
     ('en', TX('fotocopia', 1), [
         photo(V('008'), 0.05, 560, 470, 940, 600, rot=-2, torn=True, copy=True, enter='none'),
         cut(BOLETO, '@lotería', 690, 900, h=250, rot=8, enter='tape', tape=True),
         stamp('LA PRIMERA', '@mujer', 300, 960, size=100, rot=-10)]),
     ('y', TX('papel_negro', 2), [
         cut(BOLETO, 0.0, 340, 430, h=260, rot=-6, enter='none'),
         cut(BOLETO, '@volvió', 420, 520, h=260, rot=11, enter='drop'),
         circ('@ganar', 420, 520, 300, 190),
         stamp('OTRA VEZ', '@ganar+0.3', 380, 850, color='yellow', size=96),
         pers('008', '@evelyn', 700, 1560, 600)]),
     ('pero', TX('fieltro_verde', 0), [
         imp('5 MILLONES', 0.05, 80, 220, 140, hl='yellow'),
         cut(R('028_a'), 0.2, 320, 620, h=380),
         cut(R('028_b'), '@apostar', 560, 800, w=300, rot=-8),
         line('@viajaba', [[640, 380], [760, 560], [700, 640], [880, 860], [820, 940], [990, 1110]], color='orange', w=12),
         strike('@horas', 60, 230, 620, 210)]),
     ('años', TX('tinta', 2), [
         photo(V('033'), 0.05, 540, 440, 940, 560, rot=2, copy=True, off=3),
         cut(R('006'), '@casa', 700, 900, h=330, enter='tape', tape=True),
         arrow('@casa+0.4', 240, 820, 470, 900, bend=-0.3)]),
     ('la', TX('papel_envejecido', 1), [
         cut(R('034'), 0.0, 800, 640, h=900, enter='fade'),
         dict(serif('La suerte le tocó la puerta dos veces.', 0.25, 60, 560, 88, 440), caption_off=True, out='@ella')]),
 ]),
 2: dict(music=('m_mindscape', 0.0), cut_before=None, scenes=[
     ('un', TX('pizarron_verde', 1), [
         imp('14', '@veces+0.5', 60, 560, 560, color='yellow'),
         *[cut(BOLETO, f'@catorce+{i * 0.09:.2f}', 700 + (i % 3) * 110, 200 + i * 62, h=130, rot=(i % 3 - 1) * 10, enter='drop') for i in range(14)]]),
     ('stefan', TX('papel_negro_arrugado', 1), [
         cut(R('083'), 0.1, 330, 880, h=420),
         note('compra todo = ganas', '@cuenta', 90, 260, 70, color='white', out='@si'),
         note('∑ combinaciones', '@sencilla', 560, 520, 62, color='#cfd8cf', out='@si'),
         chk('@seguro', 820, 760, 180)]),
     ('en', TX('carton', 0), [
         path(0.1, P.contorno(P.VA_R, P.proyecta(P.VA_R, (90, 160, 990, 560))), color='ink', w=6, dur=1.0),
         cut(R('043_a'), '@socios', 330, 860, h=380),
         cut(R('043_b'), '@imprimió', 730, 930, h=320, rot=3)]),
     ('el', TX('periodico', 2), [
         paper(0.05, 540, 460, 900, 420, [BAR(0.05, 40, 30, 820, 40, color='#111111'), L('PREMIO MAYOR', 0.25, 40, 100, 120, hl='@fue'),
               *[BAR(0.4 + i * 0.05, 40 + (i % 2) * 420, 270 + (i // 2) * 26, 380, 10) for i in range(6)]], paper='#e6dfcf', rot=-2, torn=True),
         cut(R('058'), '@veintisiete', 790, 900, h=300, enter='drop')]),
     ('y', TX('tinta', 0), [
         cut(R('051'), 0.05, 760, 420, h=420, enter='drop'),
         stamp('SE ACABÓ', '@reglas', 470, 820, size=120)]),
 ]),
 3: dict(music=('m_not_that_serious', 4.0), cut_before='cerrar', scenes=[
     ('en', TX('periodico', 3), [
         photo(V('061'), 0.05, 540, 470, 960, 600, rot=-2, copy=True, off=1),
         stamp('2019', '@película', 300, 920, color='yellow', size=110)]),
     ('y', TX('papel_negro', 3), [
         cut(R('007'), 0.0, 340, 330, w=460, enter='drop'),
         doodle('cape', '@capa', 380, 780, 440, color='white'),
         doodle('glove', '@guantes', 780, 680, 220, color='white'),
         doodle('glove', '@guantes+0.2', 900, 760, 220, color='white', rot=10)]),
     ('parece', TX('papel_verde', 2), [
         cut(R('034'), 0.0, 820, 620, h=880, enter='none'),
         pers('047', 0.3, 470, 720, 760),
         note('primo', '@primos+0.9', 80, 230, 80),
         note('otro primo', '@conocías+0.4', 120, 370, 72),
         note('¿y este?', '@conocías+1.0', 90, 1040, 72, color='yellow')]),
     ('llaman', TX('fotocopia', 3), [
         cut(R('003'), 0.0, 260, 330, w=560, rot=20, enter='slide-l'),
         note('$$$', 0.3, 420, 150, 72, paper='postit', rot=-4),
         cut(R('003'), '@préstamo', 820, 640, w=560, rot=-160, enter='slide-r'),
         note('te lo pago el lunes', '@préstamo+0.3', 470, 470, 58, paper='kraft', rot=3),
         cut(R('003'), '@emergencia', 340, 960, w=560, rot=30, enter='slide-b'),
         note('es urgente', '@emergencia+0.3', 560, 800, 64, paper='postit', rot=-3)]),
     ('por', TX('tinta', 1), [pers('067', 0.1, 420, 760, 760, once=True, len=4)]),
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
            for f in ('at', 'out', 'grow'):
                if f in e and not isinstance(e[f], bool): e[f] = when(e[f])
            if e['k'] == 'paper':
                for l in e['lines']:
                    l['at'] = when(l.get('at', 0))
                    if 'hl' in l: l['hl'] = when(l['hl'])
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
                fonts={'Hespera': 'rico8/fonts/hespera.otf'}, music=sp['music'], musicCut=cut_t)


# ── miniaturas de los shorts (1080×1920): un elemento fuerte y 2 a 4 palabras que complementan el título ──
def mini(bg, els):
    for e in els: e['at'] = -6.0; e['float'] = False
    return dict(duration=1, audioEnd=1, scenes=[dict(n=1, start=-6.0, end=10, bg=dict(tex=bg, light='carton' in bg or 'envejecido' in bg), els=els)],
                fonts={'Hespera': 'rico8/fonts/hespera.otf'})
MINIS = {
 # título: «Ganó la lotería DOS veces seguidas… y terminó en una casa rodante»
 'Short1': mini(TX('tinta', 3), [
     cut(BOLETO, 0, 600, 520, h=380, rot=-9, enter='none'), cut(BOLETO, 0, 690, 700, h=380, rot=12, enter='none', tape=True),
     cut(R('028_b'), 0, 300, 1020, w=360, rot=-12, enter='none'),
     imp('¿Y LA', 0, 70, 1260, 190, color='white'), imp('TERCERA?', 0, 70, 1460, 210, hl='yellow'),
     circ(0, 690, 700, 330, 230, color='orange', dur=0.01)]),
 # título: «Este hombre se ganó la lotería 14 veces… con matemáticas»
 'Short2': mini(TX('pizarron_verde', 2), [
     *[cut(BOLETO, 0, 560 + (i % 3) * 140, 240 + i * 70, h=150, rot=(i % 3 - 1) * 11, enter='none') for i in range(8)],
     cut(R('083'), 0, 330, 640, h=560, rot=-6, enter='none'),
     imp('CERO', 0, 70, 1180, 230, color='white'), imp('SUERTE', 0, 70, 1420, 250, hl='orange', hlInk='#111111'),
     strike(0, 60, 1440, 760, 1400, color='yellow', w=16, dur=0.01)]),
 # título: «Fue a cobrar la lotería disfrazado… y tenía razón»
 'Short3': mini(TX('fotocopia', 0), [
     cut(R('007'), 0, 560, 560, w=820, rot=-6, enter='none'),
     doodle('question', 0, 900, 300, 200, color='yellow', dur=0.01),
     imp('NADIE', 0, 70, 1160, 200, color='white'), imp('DEBE SABER', 0, 70, 1390, 170, hl='yellow')]),
}


if __name__ == '__main__':
    json.dump(MINIS, open(os.path.join(ROOT, 'src', 'editorial', 'rico8_shorts_mini.json'), 'w'), ensure_ascii=False)
    out = [build(n) for n in (1, 2, 3)]
    json.dump(out, open(os.path.join(ROOT, 'src', 'editorial', 'rico8_shorts.json'), 'w'), ensure_ascii=False)
    for s in out: print(s['id'], s['duration'], 's ·', len(s['scenes']), 'escenas ·', len(s['words']), 'palabras con subtítulo · corte de música', s['musicCut'])
