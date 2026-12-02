"""Plan del video 6 «Tienes trabajo… pero estás subempleado» en el estilo collage → src/collage/subempleo.json
Las escenas salen de scripts/subempleo/collage_rows.py (con los tiempos reales de la voz). Tres escenas que duraban
más de 12 s con el mismo fondo se parten en dos (14, 17 y 25), y tres cambian de fondo para no poner «Tú» sobre
papel crema (26 y 33) o para que la pintura vertical se vea completa como tarjeta (13).
Colores de acento (elegidos por el creador): rojo #E63B2E y ámbar #FFB547, como en el video 5.
Uso: python3 scripts/subempleo/collage_plan.py"""
import contextlib, io, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
from fase1_collage import generar
from collage_plan import *  # noqa: F401,F403
from collage_plan import armar, nz

V = lambda n: f'subempleo/videos/escena_{n}.mp4'
FO = lambda n: f'subempleo/fotos/foto_{n}.jpg'
CO = lambda n: f'subempleo/collage/{n}'
VOL = CO('recorte_002.png')
CREAM = '#f3ead8'; INK = '#1d1b22'; RED = '#e63b2e'; AMB = '#FFB547'; SOFT_RED = '#ff6b6b'

# escenas que se parten: n → (palabra donde empieza la segunda parte, fondo de la segunda parte)
PARTIR = {14: ('él', 'papel arrugado'), 17: ('anuncios', 'papel oscuro'), 25: ('por', 'pizarrón azul')}
FONDO = {2: 'desenfocado', 8: 'pizarrón azul', 13: 'papel oscuro', 26: 'rayado', 33: 'pizarrón azul'}  # 2 y 8: revisión del creador (2 dic)

S = {
 # ── SECCIÓN 0 · El hombre de los volantes ──
 1: dict(els=[card(V('001'), 0.05, x=1000, y=580, w=1160, h=660, rot=-3, frm='left'), hand('11:00 a.m.', 0.35, 280, 200, 110, color=AMB, rot=-6),
              arrow(1.0, 300, 280, 440, 400, color=AMB), doodle('sol', '@calor-0.1', 1800, 170, 220),
              *[path(f'@derrite+{0.18 * k:.2f}', f'M {720 + k * 230} 960 q 25 -35 0 -70 q -25 -35 0 -70 q 25 -35 0 -70', w=9) for k in range(3)]]),
 2: dict(bg_src=V('001'), els=[cut(VOL, 0.15, x=520, y=600, h=800), emo('📄', '@volantes', 900, 520, 120, rot=-20), emo('📄', '@volantes+0.3', 1050, 360, 100, rot=15),
              emo('📄', '@volantes+0.6', 880, 820, 110, rot=-35), bubble('¡Pásele!', '@pásele', 1350, 180, 96),
              emo('❄️', '@aire', 1180, 520, 170), hand('Aire acondicionado', '@aire+0.1', 1180, 700, 70, color=CREAM, rot=-4),
              emo('🎰', '@tragamonedas-0.4', 1660, 500, 190, rot=8), arrow('@tragamonedas-0.2', 1470, 860, 1640, 660), hand('…y tragamonedas', '@tragamonedas', 1400, 920, 64, color=RED, rot=3)]),
 3: dict(els=[hand('Desempleo', 0.1, 420, 210, 96, color=CREAM, rot=-4),
              chart(0.3, [[330, 330], [560, 380], [790, 360], [1020, 520], [1250, 560], [1480, 760], [1650, 800]], color='#ffffff', dur=1.6),
              cut(VOL, '@hombre', x=1720, y=560, h=380), stamp('¡BUENA NOTICIA!', '@excelente+0.2', 960, 900, color=AMB, rot=-6, size=84)]),
 4: dict(els=[dict(lista(0.05, [dict(text='Ana R.', at=0.15), dict(text='Luis M.', at=0.3), dict(text='Carlos P.', at=0.45),
                                 dict(text='Hombre de los volantes', at=0.6, mark='strike', markAt='@ya'), dict(text='Sofía T.', at=0.8)],
                          x=900, y=540, w=900, title='LISTA DE DESEMPLEADOS', rot=-2)),
              marker('¡Ya no!', '@ya+0.5', 1600, 560, 92, rot=-10)]),
 5: dict(cam=0.12, els=[cut(VOL, 0.2, x=960, y=640, h=620), hand('Algo que ningún gobierno mide…', '@algo', 960, 170, 88, color=CREAM),
              underline('@mide', 560, 240, 1360, 252), arrow('@también', 1260, 560, 1390, 760, color=SOFT_RED, bend=-0.3), marker('¿A ti?', '@ti', 1460, 860, 130, color=SOFT_RED, rot=-8)]),
 # ── SECCIÓN 1 · El titular que todos celebran ──
 6: dict(els=[title('BAJÓ EL DESEMPLEO', '@bajó', acc='DESEMPLEO', y=170, size=124), cut(CO('ilustracion_006.png'), '@desempleo', x=640, y=650, h=640),
              hand('…aunque sea poquito', '@poquito-0.3', 1380, 520, 76), emo('🎉', '@fiesta', 1420, 800, 200), emo('🎊', '@fiesta+0.25', 1720, 640, 150)]),
 7: dict(els=[card(V('007'), 0.1, x=760, y=460, w=980, h=560, rot=-3), hand('+ Producción', '@produciendo', 420, 900, 84, color=CREAM, rot=-3),
              card(FO('007'), '@dinero-0.6', x=1330, y=650, w=800, h=520, rot=4, frm='bottom'), hand('+ Dinero', '@bolsillos', 1500, 220, 84, color=CREAM, rot=3)]),
 8: dict(els=[emo('🤔', '@potencial', 1620, 300, 150), doodle('nube', '@complica', 420, 360, 380), cut(CO('recorte_008.png'), '@panorama', x=960, y=820, h=360),
              shade('@oscuro', cover=45, dur=1.4), hand('Más oscuro de lo que nos cuentan', '@oscuro', 960, 180, 76, box=CREAM, color=INK, rot=-2), underline('@cuentan', 500, 250, 1420, 258)]),
 # ── SECCIÓN 2 · Una palabra con otro sentido ──
 9: dict(els=[cut(CO('recorte_009.png'), 0.15, x=620, y=560, h=700), hand('Desempleo = sin trabajo', '@fácil', 1320, 500, 86, rot=-3)]),
 10: dict(els=[title('SUBEMPLEO', '@subempleo', acc='SUBEMPLEO', y=170, size=150), cut(CO('recorte_010.png'), 0.1, x=520, y=650, h=440),
               hand('Menos horas de las que quieres', '@vamos-0.6', 1330, 450, 56), strike('@sentido', 880, 460, 1780, 452),
               marker('Un trabajo que no le sirve a nadie', '@nuevo+0.1', 1330, 760, 64, w=760, rot=-3)]),
 11: dict(els=[cut(CO('recorte_011.png'), 0.1, x=560, y=600, h=520), hand('Tiene trabajo…', '@tener', 1440, 300, 80, color=CREAM, rot=-3),
               arrow('@tener+0.2', 1130, 340, 900, 440, color=CREAM), hand('…pero no ayuda a nadie', '@pero', 1420, 840, 64, color=CREAM, rot=2),
               arrow('@pero+0.2', 1040, 800, 900, 720)]),
 12: dict(bg_src=V('012'), els=[card(V('012'), 0.1, x=960, y=520, w=1100, h=620, rot=-2), doodle('corazon', '@despierta', 1600, 230, 200, out='@satisfecha'),
               emo('⭐', '@deseos', 320, 300, 130, out='@satisfecha'), emo('✨', '@nunca', 1660, 840, 130, out='@satisfecha'), doodle('nube', '@satisfecha', 320, 860, 300)]),
 13: dict(els=[card(CO('pintura_013.jpg'), 0.1, x=960, y=540, w=560, h=700, rot=-2, frm='top'), emo('🚗', '@coche', 400, 380, 150),
               cut(CO('recorte_013_a.png'), '@bolsa', x=560, y=780, h=320, rot=-10), cut(CO('recorte_013_b.png'), '@reloj', x=1420, y=360, h=260, rot=8),
               stamp('+18', '@adultos', 1440, 780, color=RED, rot=-8, size=110), emo('🖱️', '@clic', 1660, 900, 120), marker('¿Y luego?', '@más+0.3', 420, 170, 90, rot=-6)]),
 14: dict(els=[doodle('sol', 0.1, 260, 230, 220), hand('Sol y calle', 0.4, 300, 420, 70), cut(CO('recorte_014_a.png'), '@turistas', x=420, y=740, h=440),
               cut(VOL, '@hombre', x=960, y=600, h=620), cut(CO('recorte_014_b.png'), '@pirámides', x=1560, y=740, h=360), hand('Casino', '@casino', 1560, 470, 90, color=RED),
               emo('❄️', '@aire', 1720, 260, 130), arrow('@meterse', 560, 470, 1420, 520, bend=-0.25)]),
 '14b': dict(els=[cut(VOL, 0.1, x=700, y=600, h=680), emo('💵', '@pagan', 1260, 330, 170), emo('💵', '@pagan+0.2', 1420, 420, 140, rot=12),
                  stamp('EMPLEADO', '@técnicamente+0.3', 1320, 700, color=AMB, rot=-8, size=110)]),
 15: dict(els=[cut(VOL, 0.05, x=520, y=560, h=660), stamp('SUBEMPLEADO', '@subempleado', 1340, 380, color=RED, rot=-10, size=120),
               cut(CO('recorte_015.png'), '@dramáticamente', x=1380, y=780, h=420)]),
 16: dict(els=[cut(CO('ilustracion_016.png'), '@trabajo', x=760, y=680, h=480), cut(VOL, '@genera', x=760, y=330, h=330),
               hand('Dinero: ✓', '@dinero', 1450, 330, 86, color=CREAM), marker('Bienestar: 0', '@bienestar', 1450, 640, 90, color=SOFT_RED),
               circle('@nadie', 1450, 640, 280, 95, color=SOFT_RED)]),
 17: dict(els=[title('EN LA MISMA FILA', '@fila', acc='FILA', y=920, size=100),
               cut(CO('recorte_017_a.png'), '@cigarros', x=300, y=420, h=300, rot=-6), hand('Cigarros', '@cigarros+0.2', 300, 650, 60),
               cut(CO('recorte_017_b.png'), '@series', x=720, y=420, h=240, rot=5), hand('Series', '@series+0.2', 720, 650, 60),
               card(FO('017_a'), '@departamentos', x=1160, y=430, w=380, h=280, rot=-3), hand('Departamentos', '@departamentos+0.2', 1160, 650, 60),
               cut(CO('recorte_017_c.png'), '@ropa', x=1600, y=420, h=300, rot=4), hand('Ropa', '@ropa+0.2', 1600, 650, 60)]),
 '17b': dict(els=[card(FO('017_b'), 0.05, x=420, y=430, w=560, h=380, rot=-3), hand('Anuncios', 0.25, 420, 700, 60, color=CREAM),
                  cut(CO('recorte_017_d.png'), '@galletas', x=980, y=430, h=260, rot=4), hand('Galletas', '@galletas+0.2', 980, 700, 60, color=CREAM),
                  cut(CO('recorte_017_e.png'), '@refrescos', x=1500, y=430, h=420, rot=-4), hand('Refrescos', '@refrescos+0.2', 1500, 700, 60, color=CREAM),
                  marker('¡Y muchos más!', '@sobra', 960, 920, 84, color=AMB, rot=-3)]),
 18: dict(els=[card(V('018'), 0.1, x=760, y=470, w=1050, h=600, rot=2), hand('¿Cuánta gente?', '@cuánta', 1560, 170, 80, rot=-4),
               colorchart('@muchísima', [[1200, 860], [1330, 820], [1460, 740], [1590, 600], [1720, 420]]), title('MUCHÍSIMA', '@muchísima', acc='MUCHÍSIMA', x=760, y=950, size=110),
               emo('📈', '@altísimo', 1790, 900, 150)]),
 # ── SECCIÓN 3 · Lo que esperas en el fondo ──
 19: dict(els=[card(FO('019'), 0.1, x=760, y=500, w=1000, h=640, rot=-2), cut(CO('recorte_019.png'), '@renta', x=1500, y=720, h=280, rot=8),
               hand('Gracias, de verdad', '@agradece', 1450, 330, 80, rot=-3), doodle('corazon', '@verdad', 1760, 190, 150)]),
 20: dict(cam=0.08, els=[tu(0.2, x=960, y=620, s=1.3, pose='stand', mood='look'), doodle('cronometro', '@ocho', 1520, 330, 320, run=1.5),
               hand('Que sirva a alguien', '@hacemos', 960, 950, 84, color=CREAM)]),
 21: dict(els=[card(V('021'), 0.1, x=760, y=480, w=1000, h=600, rot=2), doodle('corazon', '@común', 1560, 240, 210),
               cut(CO('recorte_021.png'), '@diferencia', x=1500, y=720, h=340), hand('Aunque sea pequeñita', '@pequeñita', 760, 950, 72)]),
 22: dict(els=[card(V('022'), 0.1, x=820, y=480, w=1100, h=620, rot=-2), doodle('pregunta', '@para', 1660, 420, 340, color=AMB),
               marker('¿Para qué sirvió?', '@sirvió', 820, 960, 96, color=SOFT_RED, rot=-3)]),
 # ── SECCIÓN 4 · El truco de los gobiernos ──
 23: dict(bg_src=CO('pintura_023.jpg'), els=[hand('En su idioma…', '@idioma', 420, 180, 80, box=CREAM, color=INK, rot=-4),
               emo('📉', '@desempleo', 760, 520, 260, rot=-6), emo('🛒', '@demanda-0.6', 1220, 540, 260, rot=6), title('«ESTIMULAR LA DEMANDA»', '@estimular', acc='DEMANDA', y=950, size=96)]),
 24: dict(els=[card(V('024'), 0.1, x=680, y=460, w=900, h=540, rot=-3), cut(CO('recorte_024_a.png'), '@compre', x=1460, y=330, h=300, rot=5),
               hand('+ Compras', '@compre+0.2', 1460, 540, 76, rot=-3), cut(CO('recorte_024_b.png'), '@contraten', x=1640, y=780, h=420),
               hand('+ Empleos', '@contraten+0.2', 1200, 900, 76, rot=2), emo('✅', '@funciona', 300, 880, 150)]),
 25: dict(els=[hand('¿Buena o mala?', '@buena', 960, 150, 80, rot=-3), emo('⚖️', 0.2, 960, 500, 400),
               cut(CO('recorte_025_a.png'), '@tragamonedas', x=420, y=560, h=300, rot=-6), card(FO('piano'), '@clases', x=1480, y=560, w=520, h=360, rot=4),
               marker('Le da lo mismo', '@mismo+0.2', 960, 900, 90, rot=-3)]),
 '25b': dict(els=[hand('Empleo', 0.15, 560, 420, 110, color=CREAM, rot=-4), doodle('igual', '@subempleo-0.4', 960, 430, 220),
                  hand('Subempleo', '@subempleo', 1380, 420, 110, color=CREAM, rot=3), stamp('NO DISTINGUE', '@distingue', 960, 760, color=RED, rot=-6, size=110)]),
 26: dict(els=[tu(0.1, x=560, y=620, s=1.3, pose='handup', mood='happy'), emo('💡', '@truco', 760, 230, 190),
               title('LA DEMANDA CORRECTA', '@correcta-0.4', acc='CORRECTA', x=1300, y=600, size=96)]),
 27: dict(bg_src=V('027_a'), els=[card(V('027_a'), 0.1, x=700, y=460, w=900, h=540, rot=-3), card(V('027_b'), '@desear', x=1300, y=640, w=820, h=500, rot=3, frm='bottom'),
               doodle('corazon', '@llena', 1660, 210, 180), doodle('corazon', '@importa', 260, 860, 150)]),
 28: dict(els=[card(FO('028_a'), 0.1, x=620, y=450, w=860, h=560, rot=-3), card(FO('028_b'), '@oportunidad', x=1320, y=620, w=860, h=560, rot=3),
               marker('$ + Sentido', '@dinero', 960, 970, 96, color=AMB, rot=-3)]),
 # ── SECCIÓN 5 · El índice que falta ──
 29: dict(els=[emo('📊', '@cifras', 300, 230, 150), card(FO('029'), 0.1, x=960, y=500, w=1100, h=640, rot=-2), stamp('LO PRIMERO', '@primero', 1360, 830, color=RED, rot=-8, size=100)]),
 30: dict(els=[doodle('medidor', 0.2, 960, 680, 820, run=5, to=140), hand('Más ambicioso', '@ambicioso', 1520, 330, 80, rot=4),
               title('ÍNDICE DE SUBEMPLEO', '@mida', acc='SUBEMPLEO', y=170, size=110)]),
 31: dict(cam=0.06, els=[hand('Capital humano', '@capital', 960, 150, 80, color=CREAM), strike('@sea', 620, 158, 1300, 152),
               card(FO('031_a'), '@inteligente', x=420, y=420, w=300, h=300, rot=-4, round=True, frm='left'),
               card(FO('031_b'), '@responsablemente', x=820, y=720, w=300, h=300, rot=3, round=True, frm='bottom'),
               card(FO('031_c'), '@usando', x=1180, y=420, w=300, h=300, rot=-2, round=True, frm='top'),
               card(FO('031_d'), '@humano', x=1560, y=720, w=300, h=300, rot=4, round=True),
               marker('Vidas', '@vidas', 960, 990, 110, color=AMB, rot=-3)]),
 32: dict(els=[cut(VOL, 0.1, x=700, y=600, h=700), emo('👍', '@buena', 1350, 330, 170, out='@alarma-0.5'), emo('🚨', '@alarma-0.4', 1350, 330, 220),
               stamp('ALARMA', '@alarma', 1320, 720, color=RED, rot=-8, size=130)]),
 33: dict(els=[tu(0.1, x=520, y=640, s=1.3, pose='reach', mood='happy'), title('¿EMPLEO O SUBEMPLEO?', '@existiera', acc='SUBEMPLEO', x=1240, y=560, size=88)]),
 34: dict(els=[tu(0.1, x=560, y=600, s=1.05, pose='phone', mood='happy'), emo('💬', '@comentarios', 860, 300, 170),
               emo('🔔', '@suscríbete', 260, 860, 150), marker('Suscríbete', '@suscríbete', 560, 900, 84, color=RED)]),
}


def partir(scenes):
    """Parte las escenas largas en dos y renumera de 1 a N; devuelve también las llaves de S por escena."""
    out, keys = [], []
    for s in scenes:
        n = s['n']; fondo = FONDO.get(n, s['fondo'])
        if n in PARTIR:
            w, f2 = PARTIR[n]
            t = next(x for tok, x in s['wt'] if tok == nz(w)[0])
            t = round(t - 0.12, 2)
            a = dict(s, fondo=fondo, end=t, wt=[(k, x) for k, x in s['wt'] if x < t])
            b = dict(s, fondo=f2, start=t, wt=[(k, x) for k, x in s['wt'] if x >= t])
            out += [a, b]; keys += [n, f'{n}b']
        else:
            out.append(dict(s, fondo=fondo)); keys.append(n)
    for i, s in enumerate(out): s['n'] = i + 1
    return out, keys


if __name__ == '__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        scenes = generar(os.path.join(ROOT, 'entregas', '06-el-subempleo'), os.path.join(HERE, 'collage_rows.py'),
                         os.path.join(ROOT, 'audio', '06-el-subempleo', 'transcripcion_palabras_largo.json'), 'Tienes trabajo… pero estás subempleado',
                         nota_recursos=open(os.path.join(ROOT, 'entregas', '06-el-subempleo', '06_recursos.md')).read().split('\n')[2])
    scenes, keys = partir(scenes)
    spec = {s['n']: S[k] for s, k in zip(scenes, keys)}
    fondos = [s['fondo'] for s in scenes]
    navy = sum(f == 'pizarrón azul' for f in fondos)
    assert navy <= len(fondos) // 6, f'demasiado azul marino: {navy}'
    largos = [(k, round(s['end'] - s['start'], 1)) for s, k in zip(scenes, keys) if s['end'] - s['start'] > 12.5]
    meta = json.load(open(os.path.join(ROOT, 'audio', '06-el-subempleo', 'largo_meta.json')))
    plan = armar(scenes, spec, meta['duration'])
    json.dump(plan, open(os.path.join(ROOT, 'src', 'collage', 'subempleo.json'), 'w'), ensure_ascii=False)
    from collections import Counter
    print('escenas', len(plan['scenes']), '· duración', plan['duration'], 's · azul marino', navy, '· escenas de más de 12.5 s:', largos)
    print('transiciones:', Counter(s['tr']['type'] for s in plan['scenes']).most_common())
