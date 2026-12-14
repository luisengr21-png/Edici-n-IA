"""Los 3 shorts del video 7 «El efecto Pigmalión» en el estilo collage (1080×1920), con las mismas texturas y fuentes
del largo → src/collage/pigmalion_shorts.json (planes) y src/collage/pigmalion_shorts_mini.json (miniaturas).

Zona útil: de y=150 a y≈1120; de 1172 a 1420 van los subtítulos palabra por palabra y abajo, los botones de YouTube.
Los subtítulos usan las palabras exactas del guion (scripts/pigmalion/tts/short_0N.txt) con los tiempos de la voz.
Se revisa: azul marino máximo 1 por short y nunca seguido, nada amarillo ni naranja detrás de «Tú»,
escenas de al menos 3 s, y textos en pantalla que no repitan lo que dicen los subtítulos en ese momento.
Uso: python3 scripts/pigmalion/collage_shorts.py
"""
import difflib, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
import collage_plan as cp
from collage_plan import *  # noqa: F401,F403
from collage_plan import nz, armar
_spec = importlib.util.spec_from_file_location('plan_pigmalion', os.path.join(HERE, 'collage_plan.py'))
PP = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(PP)
TEX, CALIDOS, texturas, st, note, cut2, card2 = PP.TEX, PP.CALIDOS, PP.texturas, PP.st, PP.note, PP.cut2, PP.card2
ESTATUA, SILBATO, LUIS, CARLOS, RATA, MAESTRA = PP.ESTATUA, PP.SILBATO, PP.LUIS, PP.CARLOS, PP.RATA, PP.MAESTRA
PINTURA, LABER, V, FO = PP.PINTURA, PP.LABER, PP.V, PP.FO
cp.LIGHT |= {k for k, v in TEX.items() if v[1]}
cp.TR_DUR.update(rasgado=0.6, iris=0.55)
cp.TR_CYCLE = ['slide', 'rasgado', 'whip', 'up', 'iris', 'page', 'zoom', 'flash']
FONTS = {'Hespera': 'pigmalion/fonts/hespera.otf', 'Rubbero': 'pigmalion/fonts/rubbero.otf', 'Confidend': 'pigmalion/fonts/confidend.otf',
         'Chalkboy': 'pigmalion/fonts/chalkboy.woff2', 'Colada': 'pigmalion/fonts/colada.woff2'}
GRAIN = {'src': 'pigmalion/texturas/grano.jpg', 'op': 0.18}

AUD = os.path.join(ROOT, 'audio', '07-el-efecto-pigmalion')
CREAM = '#f3ead8'; INK = '#1d1b22'; RED = '#e63b2e'; AMB = '#FFB547'
CX = 540


def hook(text, acc, out, size=96):
    return title(text, 0.25, acc=acc, x=CX, y=190, size=size, out=out)


SH = {
 1: dict(nombre='short_01_lo-que-esperan-de-ti', escenas=[
   ('', 'espacio', dict(cam=0.06, els=[hook('¿QUIÉN TE ESCULPE?', 'ESCULPE', None, size=92),
       cut(ESTATUA, 0.15, x=CX, y=700, h=900), emo('💭', '@convertirte', 860, 420, 130)])),
   ('se', 'mármol', dict(els=[card2(PINTURA, 0.1, x=CX, y=560, w=640, h=731, rot=3, frm='top', tape=True),
       hand('Un mito griego', 0.4, CX, 1030, 104, font='serif', color=INK)])),
   ('lo#2', 'pizarrón azul', dict(els=[doodle('ciclo', 0.05, CX, 640, 760, checks=['@cambia', '@cambia#2', '@cambia#3', '@confirma'], color=AMB),
       circle(0.05, CX, 640, 340, 340, color='rgba(243,234,216,0.35)'),
       hand('1', '@alguien', CX, 230, 96, font='chalk', color=CREAM), hand('2', '@como', 960, 640, 96, font='chalk', color=CREAM),
       hand('3', '@crees', CX, 1060, 96, font='chalk', color=CREAM), hand('4', '@actúas', 120, 640, 96, font='chalk', color=CREAM),
       emo('🔁', '@confirma', 880, 230, 120)])),
   ('y#3', 'yeso lila', dict(els=[doodle('ciclo', 0.05, CX, 560, 640, checks=[0.05] * 4, spin=60, accel=90, color=RED, out='@por-0.2'),
       hand('Una y otra vez', 0.3, CX, 1000, 84, out='@por-0.2'),
       card(FO('037'), '@rodeate', x=CX, y=520, w=900, h=600, rot=-2, out='@espera-0.2'), emo('🙌', '@bueno', 880, 960, 150, out='@espera-0.2'),
       tu('@espera', x=CX, y=760, s=1.45, pose='stand', mood='happy'), emo('💭', '@demás', 860, 330, 130)])),
 ]),
 2: dict(nombre='short_02_el-entrenador-que-ya-sabia', escenas=[
   ('', 'desenfocado', dict(bg_src=V('010'), bg_off=1, els=[hook('¿BUEN OJO?', 'OJO', '@luis-0.3', size=110),
       card(V('010'), 0.1, x=CX, y=560, w=940, h=530, rot=-2, off=1, out='@luis-0.1'), cut(SILBATO, '@entrenador', x=860, y=900, h=170, rot=15, out='@luis-0.1'),
       cut(LUIS, '@luis', x=300, y=700, h=760), emo('⭐', '@crack', 150, 330, 120),
       cut(CARLOS, '@carlos', x=790, y=700, h=760), emo('😒', '@molesto', 950, 330, 120)])),
   ('a#2', 'cartón', dict(els=[card2(V('013'), 0.1, x=CX, y=460, w=940, h=530, rot=-2, tape=True, off=0.5),
       doodle('cronometro', '@tiempo', 880, 900, 220, run=1.5), cut(CARLOS, '@casi', x=280, y=960, h=330), doodle('lluvia', '@casi+0.3', 280, 660, 260, rain=320), emo('😞', '@casi+0.6', 450, 850, 90)])),
   ('luis#3', 'espacio', dict(els=[cut(LUIS, 0.1, x=CX, y=640, h=780, out='@carlos-0.1'), emo('💪', '@creer', 860, 300, 150, out='@carlos-0.1'),
       card2(V('019'), '@carlos', x=CX, y=600, w=940, h=530, rot=2, torn=True)])),
   ('al#2', 'papel cuadriculado', dict(els=[cut(LUIS, 0.1, x=170, y=440, h=280),
       colorchart('@mejoró', [[330, 560], [480, 520], [630, 440], [780, 340], [930, 220]]),
       cut(CARLOS, '@carlos', x=170, y=900, h=280), chart('@carlos+0.3', [[330, 900], [480, 905], [630, 895], [780, 910], [930, 920]], color=INK),
       emo('📉', '@viene', 930, 1060, 110)])),
   ('lo#3', 'mármol oscuro', dict(els=[tu(0.05, x=430, y=780, s=1.4, pose='handup', mood='happy'), cut(SILBATO, 0.3, x=720, y=660, h=150, rot=20),
       st('¡ACERTÉ!', 0.3, CX, 300, color=AMB, rot=-8, size=110), strike('@no+0.1', 330, 300, 750, 285),
       doodle('ciclo', '@esperabas-0.6', 850, 1000, 300, checks=['@esperabas-0.6'] * 4, spin=30, color=AMB)])),
 ]),
 3: dict(nombre='short_03_las-ratas-listas', escenas=[
   ('', 'pizarrón azul', dict(els=[hook('¿LISTAS O NO?', 'LISTAS', None, size=110),
       card(LABER, 0.1, x=CX, y=640, w=960, h=541, rot=-2), cut(RATA, '@ratas', x=250, y=990, h=260)])),
   ('a#2', 'cartón oscuro', dict(els=[cut(RATA, 0.1, x=290, y=560, h=330), emo('🎓', '@inteligentes', 290, 330, 130),
       st('GENIOS', '@inteligentes+0.2', 290, 820, color=AMB, rot=-8, size=90),
       cut(RATA, '@otra', x=790, y=560, h=330, flip=True), st('LENTAS', '@torpes', 790, 820, color=RED, rot=8, size=90),
       doodle('igual', '@todas', CX, 560, 200, color=AMB)])),
   ('y', 'acuarela', dict(els=[card(LABER, 0.1, x=CX, y=560, w=980, h=552, rot=1), cut(RATA, '@inteligentes', x=220, y=920, h=200),
       path('@aprendieron', 'M 150 380 L 330 380 L 330 560 L 530 560 L 530 420 L 740 420 L 740 700 L 930 700', color=RED, w=14, dur=1.6),
       marker('¡Más rápido!', '@aprendieron+0.5', 700, 1020, 84, rot=-4)])),
   ('después', 'pergamino', dict(els=[card(FO('028'), 0.1, x=CX, y=460, w=940, h=627, rot=-3), cut(MAESTRA, '@maestros', x=820, y=900, h=520),
       emo('🎲', '@azar', 250, 880, 150, rot=-15), emo('🎲', '@azar+0.25', 400, 1010, 130, rot=20)])),
   ('y#2', 'kraft', dict(els=[card2(FO('032'), 0.1, x=CX, y=520, w=940, h=627, rot=-2, tape=True), doodle('brote', '@florecieron-0.4', CX, 1000, 300, run=1.4)])),
 ]),
}

NAVY = {'pizarrón azul'}
BEHIND_TU_OK = {'papel oscuro', 'pizarrón azul', 'espacio', 'desenfocado', 'rayado'} | (set(TEX) - CALIDOS)
EMO_TAGS = re.compile(r'\[[^\]]*\]')


def palabras(n, aw):
    """Subtítulos: palabras exactas del guion del short con los tiempos de la transcripción."""
    raw = open(os.path.join(HERE, 'tts', f'short_0{n}.txt')).read()
    script = EMO_TAGS.sub(' ', raw).split()
    hyp, he = [], []
    for w, s, e in aw:
        for u in nz(w): hyp.append(u); he.append((s, e))
    sref, sof = [], []
    for i, w in enumerate(script):
        for u in nz(w): sref.append(u); sof.append(i)
    m = difflib.SequenceMatcher(None, sref, hyp, autojunk=False)
    ts = [None] * len(script); te = [None] * len(script)
    for a, b, size in m.get_matching_blocks():
        for j in range(size):
            i = sof[a + j]
            if ts[i] is None: ts[i] = he[b + j][0]
            te[i] = he[b + j][1]
    kn = [i for i in range(len(script)) if ts[i] is not None]
    for i in range(len(script)):  # huecos: se reparten parejo entre las palabras conocidas
        if ts[i] is None:
            p_ = max([q for q in kn if q < i], default=None); q_ = min([q for q in kn if q > i], default=None)
            a0 = te[p_] if p_ is not None else 0.0
            a1 = ts[q_] if q_ is not None else a0 + 0.4 * (i + 1)
            gap = (q_ if q_ is not None else len(script)) - (p_ if p_ is not None else -1)
            j = i - (p_ if p_ is not None else -1)
            ts[i] = a0 + (a1 - a0) * (j - 1) / gap; te[i] = a0 + (a1 - a0) * j / gap
    return [[w, round(ts[i], 2), round(max(te[i], ts[i] + 0.05), 2)] for i, w in enumerate(script)], round(len(kn) / len(script), 2)


def build(n):
    cfg = SH[n]
    meta = json.load(open(os.path.join(AUD, f'short_0{n}_meta.json')))
    aw = json.load(open(os.path.join(AUD, f'transcripcion_palabras_short_0{n}.json')))
    toks = [(t, s) for w, s, e in aw for t in nz(w)]
    errs, starts = [], []
    for k, (w, fondo, sp) in enumerate(cfg['escenas']):
        if k == 0: starts.append(0.0); continue  # la primera escena empieza en 0
        m = re.match(r'([^#]+)(?:#(\d+))?$', w); occ = int(m.group(2) or 1)
        hits = [s for t, s in toks if t == nz(m.group(1))[0]]
        if len(hits) < occ: errs.append(f'short {n}: no encuentro «{w}»'); starts.append(0.0); continue
        starts.append(round(max(0.0, hits[occ - 1] - 0.12), 2))
    audio_end = meta['duration']
    scenes, spec = [], {}
    for k, (w, fondo, sp) in enumerate(cfg['escenas']):
        start = starts[k]; end = starts[k + 1] if k + 1 < len(starts) else audio_end + 0.6
        scenes.append(dict(n=k + 1, start=start, end=end, fondo=fondo, wt=[(t, s) for t, s in toks if start - 0.05 <= s < end]))
        spec[k + 1] = sp
        if end - start < 3.0: errs.append(f'short {n} escena {k + 1}: dura {end - start:.1f} s (mínimo 3)')
        if any(e['k'] == 'tu' for e in sp['els']) and fondo not in BEHIND_TU_OK: errs.append(f'short {n} escena {k + 1}: fondo «{fondo}» detrás de «Tú»')
    fondos = [s['fondo'] for s in scenes]
    if sum(f in NAVY for f in fondos) > max(1, len(fondos) // 6): errs.append(f'short {n}: demasiado azul marino')
    if errs: sys.exit('Plan con problemas:\n  ' + '\n  '.join(errs))
    plan = texturas(armar(scenes, spec, audio_end, end_screen=0.6))
    plan['fonts'] = FONTS; plan['grain'] = GRAIN
    plan['words'], cob = palabras(n, aw)
    plan['id'] = f'Short{n}'; plan['nombre'] = cfg['nombre']
    stop = {'el', 'la', 'los', 'las', 'de', 'que', 'a', 'y', 'un', 'una', 'tu', 'te', 'lo', 'le', 'no', 'es', 'o', 'en'}
    for sc in plan['scenes']:
        for e in sc['els']:
            if not e.get('text'): continue
            t0, t1 = e['at'], min(e.get('out') or sc['end'], sc['end'])
            said = set(t for w, s, _ in plan['words'] if t0 - 1.0 <= s <= t1 for t in nz(w))
            rep = (set(nz(e['text'])) - stop) & said
            if rep: print(f'  aviso short {n} escena {sc["n"]}: «{e["text"]}» coincide con los subtítulos en {sorted(rep)}')
    print(f'Short{n}', plan['duration'], 's · subtítulos alineados', cob, '·', [(s['n'], round(s['end'] - s['start'], 1), s['bg']['type'], s['tr']['type']) for s in plan['scenes']])
    return plan


# ── Miniaturas (1080×1920): un elemento fuerte y un texto de 2 a 4 palabras que complementa el título ──
MINI = {
 1: ('pizarrón azul', [cut(ESTATUA, x=CX, y=760, h=1150), emo('🔨', 0, 850, 420, 190, rot=-20),
                title('¿QUIÉN TE ESCULPE?', 0, acc='ESCULPE', x=CX, y=1420, size=104, rot=-3)]),
 2: ('mármol oscuro', [cut(LUIS, x=300, y=760, h=900), cut(CARLOS, x=790, y=760, h=900), emo('⭐', 0, 160, 330, 150), emo('🌧️', 0, 930, 330, 150),
                       title('¿BUEN OJO?', 0, acc='OJO', x=CX, y=1400, size=170, rot=-3)]),
 3: ('cartón oscuro', [card(LABER, x=CX, y=560, w=1000, h=564, rot=-3), cut(RATA, x=CX, y=980, h=420), emo('🎓', 0, CX, 760, 170),
                  title('TODAS IGUALES', 0, acc='IGUALES', x=CX, y=1420, size=130, rot=-3)]),
}


def mini(n):
    fondo, els = MINI[n]
    els = [dict(e, at=-5) for e in els]
    p = dict(duration=1, audioEnd=1, scenes=[dict(n=1, start=-10, end=10, bg={'type': fondo}, tr={'type': 'dissolve', 'dur': 0.5},
                                                   els=els, light=fondo in cp.LIGHT, cam=0)])
    p = texturas(p); p['fonts'] = FONTS; p['grain'] = GRAIN
    return p


if __name__ == '__main__':
    out = [build(n) for n in SH]
    json.dump(out, open(os.path.join(ROOT, 'src', 'collage', 'pigmalion_shorts.json'), 'w'), ensure_ascii=False)
    json.dump({f'Short{n}': mini(n) for n in MINI}, open(os.path.join(ROOT, 'src', 'collage', 'pigmalion_shorts_mini.json'), 'w'), ensure_ascii=False)
