"""Plan del video 7 «El efecto Pigmalión» en el estilo collage → src/collage/pigmalion.json
Las escenas salen de scripts/pigmalion/collage_rows.py (con los tiempos reales de la voz). Dos escenas que duraban
más de 12 s se parten en dos (13 y 27).
Pedido del creador para este video: jugar más con las texturas y con fuentes de Envato. Por eso casi todos los fondos
son texturas reales (mármol, yeso, cartón, papel escaneado, risografía), hay un grano de impresión neutro encima de
todo, notas de papel, tarjetas con cinta y dos transiciones nuevas (hoja rasgada y círculo que se abre).
Colores de acento (los mismos de los videos 5 y 6): rojo #E63B2E y ámbar #FFB547.
Uso: python3 scripts/pigmalion/collage_plan.py"""
import contextlib, io, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
from fase1_collage import generar
import collage_plan as cp
from collage_plan import *  # noqa: F401,F403
from collage_plan import armar, nz

V = lambda n: f'pigmalion/videos/escena_{n}.mp4'
FO = lambda n: f'pigmalion/fotos/foto_{n}.jpg'
CO = lambda n: f'pigmalion/collage/recorte_{n}.png'
NO = lambda n: f'pigmalion/notas/nota_{n}.png'
TX = lambda n: f'pigmalion/texturas/{n}.jpg'
PINTURA = 'pigmalion/fotos/pintura_001.jpg'; LABER = 'pigmalion/fotos/ilustracion_024.jpg'; GOLEM = 'pigmalion/fotos/ilustracion_035.jpg'
ESTATUA, SILBATO, LUIS, CARLOS, RATA, MAESTRA, EXAMEN = CO('002'), CO('009'), CO('011_a'), CO('011_b'), CO('024'), CO('028'), CO('029')
CREAM = '#f3ead8'; INK = '#1d1b22'; RED = '#e63b2e'; AMB = '#FFB547'

# ── fondos con textura real: nombre → (archivo, claro, capa de color encima, modo de mezcla, cuadrícula) ──
VELO = 'rgba(255,250,242,0.5)'  # velo claro sobre la risografía para que el texto oscuro se lea bien
TEX = {
    'mármol':             (TX('marmol_a'), True, None, None, None),
    'mármol veteado':     (TX('marmol_b'), True, 'rgba(255,255,255,0.25)', 'normal', None),
    'mármol oscuro':      (TX('marmol_b'), False, '#34333d', 'multiply', None),
    'yeso':               (TX('yeso_a'), True, None, None, None),
    'yeso lila':          (TX('yeso_lila'), True, 'rgba(255,255,255,0.18)', 'normal', None),
    'yeso oscuro':        (TX('yeso_b'), False, '#2e2b36', 'multiply', None),
    'barro':              (TX('yeso_barro'), True, None, None, None),
    'acuarela':           (TX('acuarela'), True, 'rgba(255,255,255,0.2)', 'normal', None),
    'papel blanco':       (TX('papel_a'), True, None, None, None),
    'papel cuadriculado': (TX('papel_b'), True, None, None, 'rgba(80,120,190,0.24)'),
    'kraft':              (TX('kraft_a'), True, None, None, None),
    'cartón':             (TX('kraft_carton'), True, None, None, 'rgba(255,255,255,0.32)'),
    'cartón oscuro':      (TX('kraft_carton'), False, '#3a3836', 'multiply', None),
    'pergamino':          (TX('pergamino'), True, None, None, None),
    'riso contorno':      (TX('riso_contorno'), True, VELO, 'normal', None),
    'riso tinta':         (TX('riso_tinta'), True, VELO, 'normal', None),
}
# detrás de «Tú» nunca amarillo ni naranja (regla del creador)
CALIDOS = {'kraft', 'cartón', 'cartón oscuro', 'pergamino', 'barro'}

PARTIR = {13: ('lo', 'papel blanco'), 27: ('lo', 'yeso lila')}
FONDO = {1: 'mármol', 2: 'yeso lila', 4: 'mármol oscuro', 5: 'acuarela', 6: 'papel cuadriculado', 8: 'yeso oscuro',
         9: 'riso contorno', 11: 'kraft', 13: 'cartón', 14: 'mármol oscuro', 15: 'pergamino', 17: 'yeso', 18: 'riso tinta',
         19: 'yeso oscuro', 20: 'papel cuadriculado', 23: 'mármol veteado', 25: 'cartón oscuro', 27: 'acuarela', 28: 'pergamino',
         30: 'mármol oscuro', 32: 'kraft', 34: 'mármol', 35: 'barro', 36: 'yeso', 39: 'papel blanco', 41: 'riso tinta',
         42: 'cartón oscuro'}


def st(text, at, x, y, color=RED, rot=-8, size=100, **kw):
    """Sello de goma con la fuente Rubbero (tinta gastada)."""
    return dict(stamp(text, at, x, y, color=color, rot=rot, size=size), font='stamp', **kw)


def note(n, at, x, y, w, text='', font='hand', size=60, rot=-3, out=None, **kw):
    """Nota de papel (hoja arrancada, etiqueta, foto con cinta…) que cae y se escribe encima."""
    e = dict(k='note', src=NO(n), at=at, x=x, y=y, w=w, text=text, font=font, size=size, rot=rot, **kw)
    if out is not None: e['out'] = out
    return e


def cut2(src, at, **kw):
    """Recorte con brillo que lo barre (shine)."""
    shine = kw.pop('shine', None)
    e = cut(src, at, **kw)
    if shine is not None: e['shine'] = shine
    return e


def card2(src, at, **kw):
    """Tarjeta con extras: cinta (tape), polaroid con leyenda (caption), borde rasgado (torn)."""
    extra = {k: kw.pop(k) for k in ('tape', 'caption', 'capFont', 'torn', 'paper') if k in kw}
    return dict(card(src, at, **kw), **extra)


S = {
 # ── SECCIÓN 0 · Gancho: «La estatua que cobró vida» ──
 1: dict(cam=0.05, els=[card2(PINTURA, 0.1, x=1240, y=540, w=540, h=616, rot=3, frm='top', tape=True),
              txt('title', 'PIGMALIÓN', '@pigmalión', x=560, y=360, size=130, font='serif', color=INK, rot=-2),
              hand('El escultor', '@escultor', 520, 560, 80), arrow('@escultor+0.3', 700, 600, 940, 560),
              hand('Se enamoró de ella', '@enamoró', 520, 780, 70, color=RED)]),
 2: dict(els=[cut(ESTATUA, 0.1, x=620, y=560, h=900), emo('👀', '@miraba', 870, 180, 100),
              bubble('¿Cómo amaneciste?', '@hablaba', 1380, 280, 66),
              note('05', '@como', 1340, 760, 820, text='Como si estuviera viva', size=60, ty=0.45, tw=0.82)]),
 3: dict(cam=0.08, els=[cut(ESTATUA, 0.2, x=760, y=560, h=860), hand('Creyó tanto en ella…', '@creyó', 1380, 300, 76, color=CREAM),
              marker('¡Cobró vida!', '@vida', 1380, 780, 100, color=AMB, rot=-5)]),
 4: dict(els=[cut(ESTATUA, 0.05, x=420, y=580, h=720, rot=-4), emo('🧠', '@psicología', 1260, 330, 200),
              hand('Psicología', '@psicología+0.2', 1260, 600, 110, color=CREAM), underline('@nombre', 1020, 660, 1500, 668, color=AMB),
              hand('…todos los días', '@algo', 1260, 860, 70, color=AMB)]),
 5: dict(els=[tu(0.1, x=540, y=640, s=1.3, pose='stand', mood='look'), emo('💭', '@esperan', 820, 240, 190),
              arrow('@convirtiéndote', 860, 520, 1120, 560, color=INK),
              st('PARA BIEN', '@bien', 1400, 380, color='#1f8a55', rot=-8, size=110), emo('👍', '@bien+0.2', 1760, 270, 120),
              st('PARA MAL', '@mal', 1400, 760, color=RED, rot=6, size=110), emo('👎', '@mal+0.2', 1760, 870, 120)]),

 # ── SECCIÓN 1 · «Un círculo que se alimenta solo» ──
 6: dict(els=[title('EFECTO PIGMALIÓN', '@efecto', acc='PIGMALIÓN', y=200, size=130),
              colorchart('@espera', [[620, 860], [800, 820], [980, 760], [1160, 660], [1340, 540], [1520, 420]]),
              marker('¡Rindes más!', '@rendir', 1500, 880, 78, rot=-5)]),
 7: dict(els=[doodle('ciclo', '@círculo', 960, 590, 520, checks=['@cambia', '@cambia#2', None, None], color=AMB),
              circle('@círculo', 960, 590, 230, 230, color='rgba(243,234,216,0.35)'),
              hand('1. Lo que crees', '@uno', 960, 270, 76, font='chalk', color=CREAM),
              hand('2. Cómo la tratas', '@dos', 1480, 590, 76, font='chalk', color=CREAM)]),
 8: dict(els=[doodle('ciclo', 0.05, 960, 590, 520, checks=[0.05, 0.05, '@cambia', '@confirma'], color=AMB),
              hand('1. Lo que crees', 0.05, 960, 270, 68, font='chalk', color=CREAM, speed=200),
              hand('2. Cómo la tratas', 0.05, 1480, 590, 68, font='chalk', color=CREAM, speed=200),
              hand('3. Lo que cree de sí', '@tres', 960, 910, 68, font='chalk', color=AMB),
              hand('4. Cómo actúa', '@actúa', 440, 590, 68, font='chalk', color=AMB), emo('🔁', '@principio', 1640, 200, 130)]),
 9: dict(els=[doodle('ciclo', 0.05, 960, 470, 520, checks=[0.05] * 4, spin=50, accel=70, color=RED, out='@veamos-0.2'),
              hand('Una, y otra, y otra vez', '@otra', 960, 880, 84, out='@veamos-0.2'),
              emo('💭', '@ejemplo', 960, 480, 300), marker('Tus creencias', '@creencias', 960, 860, 84)]),

 # ── SECCIÓN 2 · «El entrenador que ya sabía» ──
 10: dict(bg_src=V('010'), bg_off=1, els=[card(V('010'), 0.1, x=1200, y=460, w=1040, h=585, rot=-2, off=1),
               tu('@entrenador', x=420, y=640, s=1.25, pose='stand', mood='happy'),
               cut(SILBATO, '@entrenador+0.4', x=660, y=560, h=140, rot=20), emo('🏀', '@baloncesto', 1720, 170, 120),
               note('10', '@primer', 1560, 820, 320, text='Día 1', font='type', size=84, rot=3, ty=0.55)]),
 11: dict(els=[cut(LUIS, 0.05, x=520, y=600, h=760), hand('Luis', 0.3, 520, 150, 96),
               emo('⭐', '@famoso', 790, 260, 110),
               cut(CARLOS, '@carlos', x=1240, y=600, h=760), hand('Carlos', '@carlos+0.2', 1240, 150, 96),
               note('01', '@molesto', 1680, 720, 380, text='El molesto de la secundaria', font='marker', size=44, rot=6, ty=0.4, tw=0.78, color=RED)]),
 12: dict(els=[cut(LUIS, 0.05, x=560, y=560, h=700), cut(CARLOS, 0.05, x=1360, y=560, h=700),
               st('CRACK', '@decidiste', 560, 860, color=AMB, rot=-10, size=120), st('PROBLEMA', '@esperar', 1360, 860, color=RED, rot=8, size=110)]),
 13: dict(els=[card2(V('013'), 0.1, x=800, y=490, w=1060, h=596, rot=-3, tape=True, off=0.5),
               hand('Creencias → acciones', '@acciones', 800, 960, 70),
               cut(LUIS, '@luis', x=1600, y=640, h=600), emo('😊', '@alegra', 1600, 230, 140)]),
 '13b': dict(els=[cut(LUIS, 0.05, x=460, y=620, h=720),
                  lista(0.15, [dict(text='Dar más', at='@dar'), dict(text='Entrenar más fuerte', at='@fuerte'), dict(text='Una hora extra', at='@hora')],
                        x=1160, y=470, w=740, title='PLAN PARA LUIS', rot=2) | {'postit': True},
                  doodle('cronometro', '@hora', 1700, 200, 200, run=1.5), marker('¡Así se mejora!', '@explicas', 1180, 930, 80, rot=-4)]),
 14: dict(els=[cut(CARLOS, 0.1, x=1500, y=740, h=380), doodle('lluvia', '@apenas', 1500, 400, 340, rain=300), emo('😞', '@apenas+0.4', 1690, 610, 110),
               emo('🏀', '@anota', 1120, 420, 110), hand('…casi nada', '@casi', 700, 470, 100, color=CREAM),
               doodle('cronometro', '@tiempo', 700, 760, 200, run=1), xmark('@extra', 700, 760, 170)]),
 15: dict(els=[cut(CARLOS, 0.05, x=700, y=600, h=740), xmark('@equivoca', 700, 400, 200),
               cut(SILBATO, '@molesta-0.3', x=1380, y=620, h=280, rot=12), emo('😠', '@molesta', 1500, 340, 170),
               hand('Un poquito', '@poquito', 1380, 880, 80)]),
 16: dict(cam=0.08, els=[hand('Acciones → creencias', 0.3, 960, 300, 76, color=AMB, out='@luis-0.2'),
               cut(LUIS, '@luis', x=960, y=560, h=740), emo('🤝', '@valoras', 1340, 300, 150),
               emo('💪', '@bien', 600, 300, 130), hand('Cree en sí mismo', '@empieza', 960, 980, 80, color=CREAM)]),
 17: dict(els=[cut(CARLOS, 0.05, x=760, y=640, h=720), doodle('lluvia', '@paciencia', 760, 190, 360, rain=330), emo('😞', '@paciencia+0.4', 1060, 330, 120),
               hand('Deja de creer', '@deja', 1420, 560, 100)]),
 18: dict(els=[card(V('018'), 0.1, x=880, y=500, w=1120, h=630, rot=2, frm='left'), emo('😄', '@disfruta', 1660, 200, 140),
               doodle('casillas', '@falta', 1640, 880, 300, checks=['@falta+0.2', '@entrenamiento', '@partidos']),
               st('100 %', '@todo', 1560, 560, color=RED, rot=-10, size=120)]),
 19: dict(els=[card2(V('019'), 0.1, x=780, y=490, w=1060, h=596, rot=-2, torn=True),
               emo('😞', '@menos', 1580, 220, 130),
               doodle('calendario', '@faltar-0.5', 1580, 620, 380, checks=['@faltar', '@faltar+0.3', None, '@algunos', None, '@entrenamientos', '@entrenamientos+0.3']),
               marker('Faltó', '@entrenamientos', 1580, 930, 90, rot=-8)]),
 20: dict(els=[hand('Luis', '@luis', 560, 200, 90),
               colorchart('@mejora', [[260, 800], [420, 770], [580, 690], [740, 560], [900, 380]]),
               hand('Carlos', '@carlos', 1400, 200, 90),
               chart('@carlos+0.3', [[1060, 640], [1220, 650], [1380, 640], [1540, 660], [1700, 680]], color=INK),
               emo('📉', '@menos', 1720, 860, 130)]),
 21: dict(bg_src=V('010'), bg_off=9, els=[tu(0.05, x=600, y=640, s=1.3, pose='handup', mood='happy'),
               bubble('¡Lo sabía!', 0.2, 1080, 230, 80), st('BUEN OJO', '@buen', 1340, 600, color=AMB, rot=-8, size=130)]),
 22: dict(cam=0.06, els=[hand('Buen ojo', 0.1, 960, 200, 96, color=CREAM), strike('@no', 790, 210, 1130, 196),
               doodle('ciclo', '@círculo', 960, 600, 460, checks=['@círculo'] * 4, spin=25, color=AMB),
               cut(CARLOS, '@carlos', x=960, y=600, h=220), marker('Era el círculo', '@círculo+0.2', 960, 950, 84, color=AMB)]),

 # ── SECCIÓN 3 · «Las ratas listas» ──
 23: dict(els=[emo('🤨', 0.1, 320, 240, 150, out='@estudiado'),
               card2(FO('023'), '@estudiado', x=1340, y=470, w=820, h=543, rot=3, tape=True),
               note('13', '@psicólogo', 480, 500, 460, text='Psicólogo\nHarvard', font='type', size=86, rot=-4, ty=0.45),
               title('EFECTO ROSENTHAL', '@llama', acc='ROSENTHAL', y=940, size=110)]),
 24: dict(els=[hand('Primeros experimentos', 0.2, 520, 170, 70, font='chalk', color=CREAM),
               card(LABER, '@entrenar', x=1180, y=520, w=980, h=553, rot=-2),
               cut(RATA, '@ratas', x=420, y=700, h=280), hand('Laberinto', '@recorrieran', 1180, 960, 76, font='chalk', color=CREAM)]),
 25: dict(els=[cut(RATA, 0.1, x=560, y=560, h=360), hand('Criadas para eso', '@criadas', 560, 150, 70, color=CREAM),
               emo('🎓', '@inteligentes', 560, 330, 130), st('INTELIGENTES', '@inteligentes+0.1', 560, 840, color=AMB, rot=-8, size=90),
               cut(RATA, '@otra', x=1360, y=560, h=360, flip=True), st('TORPES', '@torpes', 1360, 840, color=RED, rot=8, size=110)]),
 26: dict(els=[cut(RATA, 0.2, x=620, y=560, h=380), cut(RATA, 0.2, x=1300, y=560, h=380, flip=True),
               doodle('igual', '@iguales', 960, 560, 240, color=AMB)]),
 27: dict(els=[card(LABER, 0.1, x=960, y=500, w=1200, h=676, rot=1),
               cut(RATA, '@inteligentes', x=400, y=820, h=200),
               path('@aprendieron', 'M 470 300 L 700 300 L 700 520 L 940 520 L 940 340 L 1200 340 L 1200 660 L 1460 660', color=RED, w=12, dur=1.8),
               marker('¡Mucho mejor!', '@mucho', 1480, 960, 80, rot=-4)]),
 '27b': dict(els=[doodle('ciclo', 0.1, 700, 540, 460, checks=[0.1, 0.3, 0.5, 0.7], spin=30, color=RED),
                  cut(RATA, 0.3, x=700, y=560, h=170), hand('Incluso a unas ratas', '@incluso', 1380, 540, 88)]),

 # ── SECCIÓN 4 · «Los alumnos que florecieron» ──
 28: dict(els=[card2(FO('028'), 0.1, x=800, y=470, w=900, h=600, rot=-3, caption='Escuela primaria', capFont='type'),
               cut(MAESTRA, '@escuela', x=1520, y=720, h=640),
               note('10', '@junto', 1560, 210, 420, text='Lenore\nJacobson', font='type', size=62, rot=4, ty=0.55, tw=0.92)]),
 29: dict(els=[cut(EXAMEN, 0.1, x=600, y=560, h=660, rot=-6),
               hand('Prueba de inteligencia', 0.2, 1340, 340, 72, font='chalk', color=CREAM),
               doodle('casillas', '@prueba', 1340, 680, 360, checks=['@alumnos', '@hicieron', '@prueba+0.3'])]),
 30: dict(els=[cut(MAESTRA, 0.1, x=460, y=600, h=760),
               lista('@niños', [dict(text='Ana', at='@niños+0.2'), dict(text='Pedro', at='@niños+0.4', mark='star', markAt='@florecer'),
                                dict(text='Sofía', at='@clase'), dict(text='Diego', at='@clase+0.2', mark='star', markAt='@florecer+0.3')],
                     x=1180, y=460, w=620, title='LISTA DE CLASE', rot=2),
               st('¡FLORECERÁN!', '@talento', 1200, 920, color=AMB, rot=-6, size=100)]),
 31: dict(bg_src=FO('028'), els=[marker('¡Era mentira!', 0.05, 960, 170, 100, color=AMB),
               emo('🎲', '@eligieron', 700, 440, 170, rot=-15), emo('🎲', '@eligieron+0.25', 940, 540, 150, rot=20),
               st('AL AZAR', '@azar', 840, 780, color=RED, rot=-8, size=120), hand('Alumnos promedio', '@promedio', 1440, 480, 90, color=CREAM)]),
 32: dict(els=[card2(FO('032'), 0.1, x=700, y=470, w=960, h=640, rot=-3, tape=True),
               hand('+ Puntos', '@puntaje', 1520, 190, 90),
               colorchart('@subido', [[1280, 700], [1400, 650], [1520, 560], [1640, 440], [1760, 320]]),
               doodle('brote', '@pequeños', 1520, 880, 240, run=1.6)]),
 33: dict(cam=0.08, els=[cut(MAESTRA, 0.2, x=700, y=580, h=760), hand('Clases especiales', 0.3, 1360, 280, 76, color=CREAM),
               strike('@especiales+0.3', 1120, 290, 1600, 276), emo('💭', '@esperaba', 1360, 560, 170),
               hand('Solo cambió lo que esperaba', '@cambió', 1360, 860, 66, color=AMB)]),

 # ── SECCIÓN 5 · Cierre: «¿Quién te está esculpiendo?» ──
 34: dict(els=[note('10', 0.1, 400, 300, 400, text='Conclusión', font='type', size=72, rot=-5, ty=0.55),
               doodle('ciclo', '@esperamos', 1080, 440, 480, checks=['@esperamos', '@actuamos', '@forma', '@probabilidades'], color=RED),
               title('LO QUE ESPERAS, PASA', '@pasar-0.2', acc='PASA', y=920, size=120)]),
 35: dict(els=[doodle('ciclo', 0.1, 600, 500, 440, checks=[0.1] * 4, spin=-45, color=INK, out='@bajas-0.2'),
               dict(chart('@bajas', [[300, 330], [460, 400], [620, 520], [780, 650], [940, 760]], color=INK), out='@gólem-0.3'),
               cut(CARLOS, '@moldean', x=1450, y=520, h=620), emo('📉', '@moldean+0.4', 1700, 220, 130),
               title('EFECTO GÓLEM', '@gólem', acc='GÓLEM', x=760, y=900, size=130, box=INK)]),
 36: dict(els=[st('¡BUENA NOTICIA!', 0.1, 960, 170, color=RED, rot=-5, size=100),
               doodle('ciclo', '@círculo', 640, 600, 440, checks=['@círculo'] * 4, spin=35, color=RED),
               emo('🔍', '@ves', 980, 360, 170),
               note('13', '@creencia', 1420, 600, 440, text='Su creencia,\nno tu destino', font='hand', size=60, rot=4, ty=0.45)]),
 37: dict(bg_src=FO('037'), els=[card(FO('037'), 0.05, x=960, y=520, w=1080, h=720, rot=-2, frm='bottom'),
               emo('🙌', '@bueno', 1580, 230, 160)]),
 38: dict(els=[tu(0.05, x=600, y=640, s=1.3, pose='stand', mood='happy'), cut(SILBATO, '@entrenador-0.3', x=830, y=560, h=140, rot=20),
               marker('Tú también eres entrenador', '@también', 1380, 520, 80, w=760, color=AMB)]),
 39: dict(els=[card2(FO('039_a'), '@hijo', x=400, y=420, w=600, h=400, rot=-4, frm='left', caption='Tu hijo'),
               card2(FO('039_b'), '@pareja', x=980, y=500, w=600, h=400, rot=3, frm='top', caption='Tu pareja'),
               card2(FO('039_c'), '@equipo', x=1540, y=420, w=600, h=400, rot=-2, caption='Tu equipo'),
               emo('😅', '@mal-0.4', 980, 940, 170)]),
 40: dict(cam=0.08, els=[cut(ESTATUA, 0.2, x=700, y=560, h=840),
               hand('De piedra a persona', '@piedra', 1340, 230, 70, font='serif', color=CREAM),
               emo('🌱', '@imagínate', 1340, 500, 170), hand('Imagínate con alguien vivo', '@imagínate+0.3', 1340, 800, 76, color=CREAM)]),
 41: dict(els=[title('¿Y TÚ?', 0.1, x=960, y=190, size=150, font='cut'),
               cut(LUIS, '@luis', x=430, y=640, h=640), cut(CARLOS, '@carlos', x=1490, y=640, h=640),
               doodle('pregunta', '@crees', 960, 600, 300), marker('¿Se puede escapar?', '@escapar', 960, 960, 76),
               emo('💬', '@comentarios', 1740, 230, 150)]),
 42: dict(els=[emo('📱', 0.1, 520, 560, 280),
               emo('🫂', '@necesita', 1140, 800, 150), emo('📤', '@mándale', 900, 380, 150), arrow('@mándale', 700, 460, 1120, 330, color=AMB),
               st('SU PIGMALIÓN', '@pigmalión', 1300, 680, color=AMB, rot=-8, size=110)]),
 43: dict(bg_src=V('010'), bg_off=12, els=[tu(0.05, x=520, y=620, s=1.05, pose='wave', mood='happy'),
               emo('🔔', '@suscríbete', 240, 240, 150), marker('Suscríbete', '@suscríbete', 520, 920, 84, color=RED),
               hand('Grandes cosas', '@grandes', 780, 200, 84, color=CREAM)]),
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


def texturas(plan):
    """Convierte los fondos con nombre de textura en fondos de imagen real."""
    for sc in plan['scenes']:
        f = sc['bg']['type']
        if f in TEX:
            src, light, tint, blend, grid = TEX[f]
            sc['bg'].update(tex=True, src=src)
            if tint: sc['bg'].update(tint=tint, blend=blend)
            if grid: sc['bg']['grid'] = grid
            sc['light'] = light
        if f == 'desenfocado':
            sc['bg']['tint'] = 'rgba(60,30,90,0.35)'
    return plan


if __name__ == '__main__':
    cp.LIGHT |= {k for k, v in TEX.items() if v[1]}
    cp.TR_DUR.update(rasgado=0.6, iris=0.55)
    cp.TR_CYCLE = ['slide', 'rasgado', 'whip', 'up', 'iris', 'page', 'zoom', 'flash']
    ent = os.path.join(ROOT, 'entregas', '07-el-efecto-pigmalion')
    keep = {f: open(os.path.join(ent, f)).read() for f in ('02_guion_tecnico.md', '06_recursos.md')}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            scenes = generar(ent, os.path.join(HERE, 'collage_rows.py'),
                             os.path.join(ROOT, 'audio', '07-el-efecto-pigmalion', 'transcripcion_palabras_largo.json'), 'El efecto Pigmalión')
    finally:  # el guion técnico y la lista de recursos de la Fase 1 no se tocan
        for f, v in keep.items(): open(os.path.join(ent, f), 'w').write(v)
    scenes, keys = partir(scenes)
    spec = {s['n']: S[k] for s, k in zip(scenes, keys)}
    fondos = [s['fondo'] for s in scenes]
    for a, b in zip(fondos, fondos[1:]):
        assert TEX.get(a, (a,))[0] != TEX.get(b, (b,))[0], f'misma textura seguida: {a} → {b}'
    navy = sum(f == 'pizarrón azul' for f in fondos)
    assert navy <= len(fondos) // 6, f'demasiado azul marino: {navy}'
    for s, k in zip(scenes, keys):
        if any(e.get('k') == 'tu' for e in S[k]['els']):
            assert s['fondo'] not in CALIDOS, f'escena {s["n"]}: «Tú» sobre un fondo cálido ({s["fondo"]})'
    largos = [(k, round(s['end'] - s['start'], 1)) for s, k in zip(scenes, keys) if s['end'] - s['start'] > 12.5]
    meta = json.load(open(os.path.join(ROOT, 'audio', '07-el-efecto-pigmalion', 'largo_meta.json')))
    plan = texturas(armar(scenes, spec, meta['duration']))
    plan['fonts'] = {'Hespera': 'pigmalion/fonts/hespera.otf', 'Rubbero': 'pigmalion/fonts/rubbero.otf',
                     'Confidend': 'pigmalion/fonts/confidend.otf', 'Chalkboy': 'pigmalion/fonts/chalkboy.woff2',
                     'Colada': 'pigmalion/fonts/colada.woff2'}
    plan['grain'] = {'src': 'pigmalion/texturas/grano.jpg', 'op': 0.18}
    json.dump(plan, open(os.path.join(ROOT, 'src', 'collage', 'pigmalion.json'), 'w'), ensure_ascii=False)
    from collections import Counter
    print('escenas', len(plan['scenes']), '· duración', plan['duration'], 's · azul marino', navy, '· escenas de más de 12.5 s:', largos)
    print('transiciones:', Counter(s['tr']['type'] for s in plan['scenes']).most_common())
