"""Los 3 shorts de «¿A qué te dedicas?» en el estilo collage (vertical, 1080×1920) → src/collage/dedicas_shorts.json

Cada escena empieza en una palabra de la voz del short y sus elementos se sincronizan con la transcripción real.
Zona útil: de y=150 a y≈1120; de 1172 a 1420 van los subtítulos palabra por palabra y abajo están los botones de YouTube.
Reglas que se revisan (además de las de armar): azul marino máximo 1 de cada 6 escenas y nunca seguido,
nada de amarillo ni naranja detrás de «Tú», escenas de al menos 3.5 s y textos en pantalla que no repiten
lo que dicen los subtítulos en ese momento.
Uso: python3 scripts/dedicas/collage_shorts.py
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
from collage_plan import *  # noqa: F401,F403
from collage_plan import nz, armar

AUD = os.path.join(ROOT, 'audio', '05-a-que-te-dedicas')
V = lambda n: f'dedicas/videos/escena_{n:03d}.mp4'
FO = lambda n: f'dedicas/fotos/foto_{n}.jpg'
CO = lambda n: f'dedicas/collage/{n}'
CREAM = '#f3ead8'
SOFT_RED = '#ff6b6b'
LILA = 'rgba(110,60,170,0.45)'
CX = 540


def hook(text, acc, out):
    """Gancho de arriba (solo en la primera escena), en Anton con la palabra clave en caja de color."""
    return title(text, 0.25, acc=acc, x=CX, y=190, size=104, out=out)


# Cada escena: (palabra donde empieza, fondo, descripción de sus elementos). La primera empieza en 0.
SH = {
 1: dict(nombre='short_01_los-3-segundos', escenas=[
   ('y', 'desenfocado', dict(bg_src=V(2), els=[
       hook('LOS 3 SEGUNDOS', '3', '@tienes-0.25'),
       card(V(2), 0.1, x=CX, y=560, w=900, h=600, rot=-3, frm='bottom'), emo('✨', 1.0, 930, 330, 110), emo('✨', 1.6, 150, 880, 100),
       doodle('cronometro', '@tienes', 800, 960, 460, run=2.2)])),
   ('tres#2', 'papel oscuro', dict(els=[
       card(V(5), 0.1, x=CX, y=400, w=880, h=520, rot=3, frm='right'), emo('👀', '@persona', 880, 170, 160),
       tu('@decida-0.2', x=290, y=850, s=1.15, pose='scratch', mood='worried', sweat=True),
       hand('Evaluando…', '@vale', 760, 880, 86, color=CREAM, rot=-4)])),
   ('dices', 'papel crema', dict(els=[
       card(FO('007'), 0.1, x=CX, y=520, w=860, h=600, rot=-4), stamp('¡INTERESANTE!', '@cirujano+0.3', CX, 900),
       *[doodle('pregunta', f'@preguntas+{0.12 * i:.2f}', x, y, s, color=c) for i, (x, y, s, c) in enumerate(
           [(190, 220, 190, '#e63b2e'), (880, 200, 170, '#2b3a67'), (930, 760, 180, '#e63b2e'), (150, 760, 160, '#2b3a67'), (540, 1060, 150, '#e63b2e')])]])),
   ('dices#2', 'pizarrón azul', dict(els=[
       card(FO('009'), 0.1, x=CX, y=420, w=860, h=560, rot=3, frm='left'), stamp('SIGUIENTE…', '@trabajo+0.2', 600, 700, rot=-10),
       card(V(10), '@repente', x=600, y=820, w=820, h=500, rot=-4, frm='bottom')])),
   ('vivimos', 'rayado', dict(els=[
       card(V(20), 0.1, x=CX, y=470, w=900, h=560, rot=-2, out='@película+0.3'),
       film('@película', ['dedicas/thumbs/escena_001.jpg', FO('022'), 'dedicas/thumbs/escena_090.jpg', 'dedicas/thumbs/escena_091.jpg',
                          'dedicas/thumbs/escena_044.jpg', 'dedicas/thumbs/escena_092.jpg'], y=560, fw=300, fh=200, speed=50),
       circle('@cuadro', 700, 560, 175, 140), arrow('@cuadro+0.2', 900, 900, 760, 680)])),
   ('sabes', 'desenfocado', dict(bg_src=FO('022'), els=[
       doodle('pregunta', 0.15, CX, 560, 300, color=CREAM, out='@mamá-0.3'),
       card(FO('022'), '@mamá-0.3', x=CX, y=500, w=900, h=620, rot=2, frm='bottom', out='@importas-0.3'),
       doodle('corazon', '@mamá+0.3', 880, 220, 200),
       cut(CO('recorte_019_b.png'), '@puesto-0.2', x=820, y=900, h=300, rot=8, out='@importas-0.3'), dict(xmark('@puesto+0.3', 820, 900, 110), out='@importas-0.3'),
       tu('@importas-0.2', x=CX, y=760, s=1.5, pose='hips', mood='happy'), doodle('corazon', '@tú', 840, 360, 240)])),
 ]),
 2: dict(nombre='short_02_ferrari', escenas=[
   ('la', 'papel arrugado', dict(els=[
       hook('NO ES AVARICIA', 'AVARICIA', '@codicioso+0.8'),
       cut(CO('recorte_020.png'), 0.15, x=CX, y=620, h=300), doodle('velocidad', 0.4, 120, 600, 220),
       emo('🤑', '@codicioso-0.4', 760, 940, 230), xmark('@codicioso+0.4', 760, 940, 120)])),
   ('piensa', 'espacio', dict(els=[
       card(V(42), 0.1, x=CX, y=500, w=900, h=560, rot=-2),
       doodle('corazon', '@quieran-0.2', 860, 860, 210, grow=0.4, growDur=2.5), hand('Le falta cariño', '@quieran+0.3', 420, 900, 70, color=CREAM, rot=-4)])),
   ('lo#2', 'papel crema', dict(els=[
       cut(CO('recorte_017.png'), '@gente-0.2', x=300, y=930, h=380), cut(CO('recorte_019_a.png'), '@dinero', x=360, y=290, h=230, rot=-8),
       cut(CO('recorte_020.png'), '@auto', x=600, y=590, h=250, rot=4),
       doodle('pregunta', '@nunca', 880, 270, 230), marker('¿De verdad?', '@nunca+0.3', 760, 960, 84, rot=-5)])),
   ('un#3', 'pizarrón azul', dict(els=[
       card(FO('033'), 0.1, x=CX, y=380, w=820, h=480, rot=-4, frm='left'),
       card(CO('foto_034_centro.jpg'), '@misma-0.3', x=640, y=830, w=380, h=520, rot=4, frm='bottom'), doodle('igual', '@misma', 270, 830, 260, color=CREAM)])),
   ('lo#3', 'papel oscuro', dict(els=[
       dict(cut(CO('recorte_019_b.png'), 0.1, x=CX, y=820, h=420, rot=4, out='@forma-0.2'), label=dict(text='JEFE', fx=0.56, fy=0.64, rot=-12, size=0.2)),
       emo('👁️', '@miren', 210, 400, 220, out='@forma-0.2'), emo('👂', '@escuchen', CX, 300, 220, out='@forma-0.2'),
       emo('👏', '@respeten', 870, 400, 220, out='@forma-0.2'),
       card(FO('039'), '@forma', x=CX, y=560, w=860, h=600, rot=-2, frm='bottom'), emo('✨', '@amor', 900, 250, 120), emo('✨', '@amor+0.3', 170, 900, 100)])),
 ]),
 3: dict(nombre='short_03_meritocracia', escenas=[
   ('si', 'papel oscuro', dict(els=[
       hook('¿TE LO MERECES?', 'MERECES', '@entonces-0.3'),
       cut(CO('ilustracion_033.png'), 0.2, x=CX, y=420, h=460),
       card(V(67), '@abajo-0.3', x=580, y=850, w=800, h=440, rot=3, frm='bottom'), arrow('@abajo', 170, 480, 210, 740, color=SOFT_RED, bend=0.3),
       stamp('¿JUSTO?', '@suyo', 790, 650, color=SOFT_RED, rot=8)])),
   ('esa', 'papel crema', dict(els=[
       card(V(59), 0.1, x=CX, y=470, w=900, h=560, rot=2, out='@inglaterra-0.2'), emo('⚖️', '@trampa', 820, 880, 220, out='@inglaterra-0.2'),
       cut(CO('recorte_mendigo.png'), '@inglaterra', x=330, y=840, h=580), card(FO('diosa_fortuna'), '@desafortunados', x=630, y=320, w=640, h=360, rot=5)])),
   ('hoy', 'pizarrón azul', dict(els=[
       card(FO('perdedores'), 0.1, x=CX, y=470, w=900, h=560, out='@intenta-0.2'), stamp('RECHAZADOS', '@perdedores+0.3', CX, 820, size=96, out='@intenta-0.2'),
       card(V(77), '@intenta', x=CX, y=500, w=900, h=560, rot=3, frm='right'),
       doodle('trebol', '@suerte-0.4', 250, 920, 300), xmark('@suerte', 250, 920, 120), marker('Ajá…', '@suerte+0.4', 720, 940, 120, rot=-6)])),
   ('la#4', 'desenfocado', dict(bg_src=V(87), cam=0.05, els=[
       card(V(87), 0.1, x=CX, y=470, w=900, h=560, rot=-2, out='@así-0.2'), emo('🎲', '@sigue', 860, 840, 170, out='@así-0.2'),
       tu('@así', x=CX, y=760, s=1.5, pose='stand', mood='happy'),
       doodle('corazon', '@ti', 850, 360, 240), doodle('sol', '@mereciera', 230, 330, 240)])),
 ]),
}

NAVY = {'pizarrón azul'}
BEHIND_TU_OK = {'papel oscuro', 'pizarrón azul', 'espacio', 'desenfocado', 'rayado'}


def build(n):
    cfg = SH[n]
    meta = json.load(open(os.path.join(AUD, f'short_0{n}_meta.json')))
    aw = json.load(open(os.path.join(AUD, f'transcripcion_palabras_short_0{n}.json')))
    toks = [(t, s) for w, s, e in aw for t in nz(w)]
    errs = []
    starts = []
    for k, (w, fondo, sp) in enumerate(cfg['escenas']):
        if k == 0:
            starts.append(0.0); continue
        m = re.match(r'([^#]+)(?:#(\d+))?$', w); occ = int(m.group(2) or 1)
        hits = [s for t, s in toks if t == nz(m.group(1))[0]]
        if len(hits) < occ: errs.append(f'short {n}: no encuentro «{w}»'); starts.append(0.0); continue
        starts.append(round(max(0.0, hits[occ - 1] - 0.12), 2))
    audio_end = meta['duration']
    scenes, spec = [], {}
    for k, (w, fondo, sp) in enumerate(cfg['escenas']):
        start = starts[k]; end = starts[k + 1] if k + 1 < len(starts) else audio_end + 0.6
        wt = [(t, s) for t, s in toks if start - 0.05 <= s < end]
        scenes.append(dict(n=k + 1, start=start, end=end, fondo=fondo, wt=wt))
        spec[k + 1] = sp
        if end - start < 3.5: errs.append(f'short {n} escena {k + 1}: dura {end - start:.1f} s (mínimo 3.5)')
        if any(e['k'] == 'tu' for e in sp['els']) and fondo not in BEHIND_TU_OK: errs.append(f'short {n} escena {k + 1}: fondo «{fondo}» detrás de «Tú»')
    fondos = [s['fondo'] for s in scenes]
    if sum(f in NAVY for f in fondos) > max(1, len(fondos) // 6): errs.append(f'short {n}: demasiado azul marino')
    if any(a in NAVY and b in NAVY for a, b in zip(fondos, fondos[1:])): errs.append(f'short {n}: azul marino seguido')
    if errs: sys.exit('Plan con problemas:\n  ' + '\n  '.join(errs))
    plan = armar(scenes, spec, audio_end, end_screen=0.6)
    # Subtítulos: las palabras del guion con sus tiempos (mismos que en la versión anterior de los shorts)
    old = {s['id']: s for s in json.load(open(os.path.join(ROOT, 'src', 'dedicas', 'shorts.json')))}
    plan['words'] = old[f'Short{n}']['words']
    plan['id'] = f'Short{n}'; plan['nombre'] = cfg['nombre']
    # Textos en pantalla que repiten lo que dicen los subtítulos en ese momento (regla del canal)
    def cl(x): return set(nz(x)) - {'el', 'la', 'los', 'las', 'de', 'que', 'a', 'y', 'un', 'una', 'tu', 'te', 'lo', 'le', 'no', 'es'}
    for sc in plan['scenes']:
        for e in sc['els']:
            if not e.get('text'): continue
            t0, t1 = e['at'], min(e.get('out') or sc['end'], sc['end'])
            said = set(t for w, s, _ in plan['words'] if t0 - 1.0 <= s <= t1 for t in nz(w))
            rep = cl(e['text']) & said
            if rep: print(f'  aviso short {n} escena {sc["n"]}: «{e["text"]}» coincide con los subtítulos en {sorted(rep)}')
    print(f'Short{n}', plan['duration'], 's ·', [(s['n'], round(s['end'] - s['start'], 1), s['bg']['type'], s['tr']['type']) for s in plan['scenes']])
    return plan


if __name__ == '__main__':
    out = [build(n) for n in SH]
    json.dump(out, open(os.path.join(ROOT, 'src', 'collage', 'dedicas_shorts.json'), 'w'), ensure_ascii=False)


# ── Miniaturas de los shorts (1080×1920), en el mismo estilo collage: un elemento fuerte y un texto de 2 a 4 palabras ──
TH = lambda n: f'dedicas/thumbs/escena_{n:03d}.jpg'
MINI = {
 1: ('papel oscuro', [card(TH(2), x=CX, y=420, w=880, h=560, rot=-4), emo('✨', 0, 950, 170, 120), emo('✨', 0, 110, 680, 110),
                      doodle('cronometro', 0, 800, 870, 480, run=20), tu(0, x=290, y=930, s=1.25, pose='scratch', mood='worried', sweat=True),
                      title('3 SEGUNDOS', 0, acc='3', x=CX, y=1340, size=190, rot=-3), hand('Para juzgarte', 0, CX, 1540, 120, color=CREAM, rot=-3)]),
 2: ('papel crema', [emo('✨', 0, 900, 330, 130), cut(CO('recorte_020.png'), x=CX, y=620, h=330, rot=-4), xmark(0, CX, 620, 230),
                     doodle('corazon', 0, CX, 1010, 440), emo('✨', 0, 190, 1100, 110),
                     title('NO ES EL AUTO', 0, acc='AUTO', x=CX, y=1370, size=150, rot=-3)]),
 3: ('pizarrón azul', [cut(CO('recorte_mendigo.png'), x=380, y=760, h=780), doodle('trebol', 0, 820, 470, 340), xmark(0, 820, 470, 150),
                       emo('🎲', 0, 840, 900, 200),
                       stamp('¿PERDEDOR?', 0, CX, 1290, color=SOFT_RED, rot=-6, size=150), hand('…o sin suerte', 0, CX, 1500, 130, color=CREAM, rot=-3)]),
}


def mini(n):
    fondo, els = MINI[n]
    els = [dict(e, at=-5) for e in els]
    return dict(duration=1, audioEnd=1, scenes=[dict(n=1, start=-10, end=10, bg={'type': fondo}, tr={'type': 'dissolve', 'dur': 0.5},
                                                       els=els, light=fondo in ('papel crema', 'papel arrugado', 'cuadriculado', 'rayado'), cam=0)])


if __name__ == '__main__':
    json.dump({f'Short{n}': mini(n) for n in MINI}, open(os.path.join(ROOT, 'src', 'collage', 'dedicas_shorts_mini.json'), 'w'), ensure_ascii=False)
