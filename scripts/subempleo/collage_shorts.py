"""Los 3 shorts del video 6 «Tienes trabajo… pero estás subempleado» en el estilo collage (1080×1920)
→ src/collage/subempleo_shorts.json (planes) y src/collage/subempleo_shorts_mini.json (miniaturas).

Zona útil: de y=150 a y≈1120; de 1172 a 1420 van los subtítulos palabra por palabra y abajo, los botones de YouTube.
Los subtítulos usan las palabras exactas del guion (scripts/subempleo/tts/short_0N.txt) con los tiempos de la voz.
Se revisa: azul marino máximo 1 por short y nunca seguido, nada amarillo ni naranja detrás de «Tú»,
escenas de al menos 3 s, y textos en pantalla que no repitan lo que dicen los subtítulos en ese momento.
Uso: python3 scripts/subempleo/collage_shorts.py
"""
import difflib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
from collage_plan import *  # noqa: F401,F403
from collage_plan import nz, armar

AUD = os.path.join(ROOT, 'audio', '06-el-subempleo')
V = lambda n: f'subempleo/videos/escena_{n}.mp4'
FO = lambda n: f'subempleo/fotos/foto_{n}.jpg'
CO = lambda n: f'subempleo/collage/{n}'
VOL = CO('recorte_002.png')
CREAM = '#f3ead8'; INK = '#1d1b22'; RED = '#e63b2e'; AMB = '#FFB547'; SOFT_RED = '#ff6b6b'
CX = 540


def hook(text, acc, out):
    return title(text, 0.25, acc=acc, x=CX, y=190, size=100, out=out)


SH = {
 1: dict(nombre='short_01_el-hombre-de-los-volantes', escenas=[
   ('este', 'papel oscuro', dict(els=[hook('¿EMPLEADO?', 'EMPLEADO', '@aún-0.3'), cut(VOL, 0.15, x=CX, y=680, h=820),
       emo('📄', '@trabajo', 860, 480, 110, rot=-20), emo('📄', '@trabajo+0.3', 900, 700, 100, rot=18), emo('🎰', '@mal-0.3', 230, 420, 150, rot=-8)])),
   ('reparte', 'desenfocado', dict(bg_src=V('001'), els=[card(V('001'), 0.1, x=CX, y=480, w=920, h=560, rot=-3),
       doodle('sol', '@sol', 960, 105, 180), cut(CO('recorte_014_b.png'), '@casino', x=330, y=880, h=300, rot=-4),
       emo('❄️', '@aire', 760, 820, 150), cut(CO('recorte_025_a.png'), '@acondicionado', x=820, y=1010, h=200, rot=6)])),
   ('para#2', 'pizarrón azul', dict(els=[chart(0.2, [[160, 360], [330, 420], [500, 400], [660, 600], [820, 640], [940, 860]], color='#ffffff', dur=1.6),
       stamp('¡HURRA!', '@gran+0.3', CX, 1020, color=AMB, rot=-6, size=96), cut(VOL, '@estadísticas', x=900, y=640, h=300)])),
   ('pero', 'papel crema', dict(els=[cut(CO('ilustracion_016.png'), 0.1, x=CX, y=720, h=460), cut(VOL, '@genera', x=CX, y=360, h=330),
       cut(CO('recorte_015.png'), '@nadie', x=880, y=880, h=320, rot=6), emo('💔', '@nombre', 200, 300, 140)])),
   ('tener', 'papel arrugado', dict(els=[cut(CO('recorte_010.png'), 0.1, x=CX, y=760, h=420), doodle('pregunta', '@atiende', 850, 350, 260),
       emo('🏷️', '@necesita-0.3', 220, 380, 150, rot=-10)])),
   ('y#4', 'espacio', dict(cam=0.1, els=[cut(VOL, 0.15, x=CX, y=700, h=640), emo('📏', '@gobierno', 860, 300, 160, rot=-12), xmark('@mide', 860, 300, 120)])),
 ]),
 2: dict(nombre='short_02_tu-trabajo-le-sirve', escenas=[
   ('qué', 'papel crema', dict(els=[hook('¿LE SIRVE A ALGUIEN?', 'ALGUIEN', '@cigarro-0.3'), cut(CO('recorte_017_a.png'), '@cigarro', x=280, y=520, h=320, rot=-6),
       cut(CO('recorte_017_b.png'), '@serie', x=800, y=560, h=260, rot=6), cut(CO('recorte_017_d.png'), '@galletas', x=CX, y=930, h=300, rot=-3)])),
   ('detrás', 'papel oscuro', dict(els=[card(V('018'), 0.1, x=CX, y=560, w=920, h=620, rot=2), emo('👥', '@gente', 860, 230, 150)])),
   ('gente#2', 'pizarrón azul', dict(els=[cut(CO('recorte_015.png'), 0.1, x=CX, y=700, h=640), emo('😶', '@aporta', 220, 320, 150), emo('💵', '@cobra', 860, 300, 150)])),
   ('ojo', 'papel arrugado', dict(els=[card(FO('019'), 0.1, x=CX, y=500, w=920, h=600, rot=-2), cut(CO('recorte_019.png'), '@renta', x=800, y=930, h=260, rot=8),
       doodle('corazon', '@agradece', 230, 950, 180)])),
   ('pero#3', 'espacio', dict(cam=0.08, els=[tu(0.15, x=CX, y=700, s=1.4, pose='stand', mood='look'), emo('✨', '@algo', 860, 330, 130)])),
   ('hacemos', 'rayado', dict(els=[card(V('021'), 0.1, x=CX, y=520, w=920, h=600, rot=2, out='@aunque-0.2'),
       tu('@aunque-0.1', x=420, y=740, s=1.35, pose='handup', mood='happy'), cut(CO('recorte_021.png'), '@aunque+0.2', x=840, y=900, h=300), doodle('corazon', '@pequeñita', 840, 420, 200)])),
 ]),
 3: dict(nombre='short_03_el-truco-de-los-gobiernos', escenas=[
   ('sabes', 'papel oscuro', dict(els=[hook('¿BUENA O MALA?', 'MALA', '@gobiernos+0.8'), card(CO('pintura_023.jpg'), 0.1, x=CX, y=560, w=960, h=620, rot=-2),
       emo('📉', '@desempleo', 300, 900, 220, rot=-6), emo('🛒', '@gobiernos+0.2', 800, 920, 220, rot=6)])),
   ('haciendo', 'rayado', dict(els=[card(V('024'), 0.1, x=CX, y=460, w=920, h=560, rot=-3), cut(CO('recorte_024_a.png'), '@compres', x=800, y=900, h=300, rot=6),
       emo('📈', '@demanda', 230, 880, 150), emo('✅', '@funciona', 860, 230, 150)])),
   ('el#2', 'cuadriculado', dict(els=[emo('⚖️', 0.15, CX, 800, 380), cut(CO('recorte_025_a.png'), '@tragamonedas', x=270, y=430, h=230, rot=-6),
       card(FO('piano'), '@clases', x=810, y=440, w=400, h=280, rot=4), doodle('pregunta', '@hija', CX, 330, 200)])),
   ('el#3', 'pizarrón azul', dict(els=[tu(0.1, x=CX, y=720, s=1.4, pose='handup', mood='happy'), emo('💡', '@truco', 820, 330, 190),
       doodle('corazon', '@llena', 240, 380, 200)])),
   ('así', 'desenfocado', dict(bg_src=V('027_a'), els=[card(V('027_a'), 0.1, x=CX, y=430, w=920, h=560, rot=-3),
       card(FO('028_b'), '@hacer', x=CX, y=820, w=860, h=520, rot=3, frm='bottom'), doodle('corazon', '@mano', 880, 220, 180)])),
 ]),
}

NAVY = {'pizarrón azul'}
BEHIND_TU_OK = {'papel oscuro', 'pizarrón azul', 'espacio', 'desenfocado', 'rayado'}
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
        if k == 0: starts.append(0.0); continue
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
    plan = armar(scenes, spec, audio_end, end_screen=0.6)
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
TH = lambda n: f'subempleo/thumbs/escena_{n}.jpg'
MINI = {
 1: ('papel oscuro', [cut(VOL, x=560, y=760, h=1000), emo('🎰', 0, 200, 380, 170, rot=-10), emo('📄', 0, 900, 520, 130, rot=18),
                      title('¿EMPLEO O SUBEMPLEO?', 0, acc='SUBEMPLEO', x=CX, y=1380, size=96, rot=-3)]),
 2: ('papel crema', [cut(CO('recorte_017_a.png'), x=300, y=560, h=380, rot=-8), cut(CO('recorte_017_d.png'), x=780, y=620, h=320, rot=6),
                     cut(CO('recorte_017_b.png'), x=CX, y=950, h=300, rot=-4), xmark(0, CX, 760, 260),
                     title('NADIE LO NECESITA', 0, acc='NADIE', x=CX, y=1370, size=118, rot=-3)]),
 3: ('cuadriculado', [emo('⚖️', 0, CX, 760, 520), cut(CO('recorte_025_a.png'), x=270, y=700, h=330, rot=-6), card(FO('piano'), x=810, y=700, w=440, h=320, rot=4),
                      title('LES DA IGUAL', 0, acc='IGUAL', x=CX, y=1360, size=150, rot=-3)]),
}


def mini(n):
    fondo, els = MINI[n]
    els = [dict(e, at=-5) for e in els]
    return dict(duration=1, audioEnd=1, scenes=[dict(n=1, start=-10, end=10, bg={'type': fondo}, tr={'type': 'dissolve', 'dur': 0.5},
                                                       els=els, light=fondo in ('papel crema', 'papel arrugado', 'cuadriculado', 'rayado'), cam=0)])


if __name__ == '__main__':
    out = [build(n) for n in SH]
    json.dump(out, open(os.path.join(ROOT, 'src', 'collage', 'subempleo_shorts.json'), 'w'), ensure_ascii=False)
    json.dump({f'Short{n}': mini(n) for n in MINI}, open(os.path.join(ROOT, 'src', 'collage', 'subempleo_shorts_mini.json'), 'w'), ensure_ascii=False)
