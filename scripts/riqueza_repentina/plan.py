"""Plan de edición del video 8 «¿Y si te haces rico de golpe?» en el estilo editorial → src/editorial/rico8.json
Las 98 escenas salen de scripts/riqueza_repentina/editorial_rows.py, con los tiempos reales de la voz.
Aquí va, escena por escena, qué entra, dónde y en qué palabra de la narración ('@palabra').
Tiempos: número = segundos desde que empieza la escena · '@palabra' (primera vez en la escena) · '@palabra#2' · '@palabra+0.3'.
Uso: python3 scripts/riqueza_repentina/plan.py"""
import contextlib, io, json, math, os, re, subprocess, sys, unicodedata
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
from fase1_editorial import generar
PUB = os.path.join(ROOT, 'public')
AUD = os.path.join(ROOT, 'audio', '08-si-te-haces-rico-de-golpe')

def nz(s): return re.findall(r'[\wáéíóúüñ]+', unicodedata.normalize('NFC', s.lower()))

# ── recursos ──
R = lambda n: f'rico8/recortes/recorte_{n}.png'
FO = lambda n: f'rico8/fotos/{n}.jpg'
V = lambda n: f'rico8/videos/escena_{n}.mp4'
PE = lambda n: f'rico8/personaje/personaje_{n}'
BOLETO = R('001')

def ar(src):
    """Proporción ancho/alto de una imagen o video de public/."""
    f = os.path.join(PUB, src)
    if f.endswith(('.webm', '.mp4')):
        w, h = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], text=True).strip().split(',')
        return int(w) / int(h)
    if not os.path.exists(f): return 1.0
    w, h = Image.open(f).size
    return w / h

# ── atajos para describir elementos ──
def cut(src, at=0.1, x=960, y=540, h=None, w=None, rot=0, enter='drop', **kw):
    e = dict(k='cut', src=src, at=at, x=x, y=y, rot=rot, enter=enter, ar=round(ar(src), 3), **kw)
    if w: e['w'] = w
    else: e['h'] = h or 400
    return e
def photo(src, at=0.1, x=960, y=540, w=900, h=560, rot=-2, enter='tape', **kw):
    return dict(k='photo', src=src, video=src.endswith('.mp4'), at=at, x=x, y=y, w=w, h=h, rot=rot, enter=enter, **kw)
def pers(n, at=0.1, x=960, y=560, h=860, enter='pop', **kw):
    src = PE(n) + ('.webm' if n in ('008', '020', '067', '097') else '.png')
    return dict(k='pers', src=src, at=at, x=x, y=y, h=h, ar=round(ar(src), 3), enter=enter, **kw)
def imp(text, at, x, y, size=120, align='left', **kw): return dict(k='impact', text=text, at=at, x=x, y=y, size=size, align=align, **kw)
def serif(text, at, x, y, size=84, maxW=950, **kw): return dict(k='serif', text=text, at=at, x=x, y=y, size=size, maxW=maxW, sync=True, **kw)
def note(text, at, x, y, size=72, **kw): return dict(k='note', text=text, at=at, x=x, y=y, size=size, **kw)
def stamp(text, at, x, y, color='orange', rot=-8, size=110, **kw): return dict(k='stamp', text=text, at=at, x=x, y=y, color=color, rot=rot, size=size, **kw)
def arrow(at, x1, y1, x2, y2, color='yellow', bend=0.2, **kw): return dict(k='arrow', at=at, x1=x1, y1=y1, x2=x2, y2=y2, color=color, bend=bend, **kw)
def circ(at, x, y, rx, ry, color='yellow', **kw): return dict(k='circle', at=at, x=x, y=y, rx=rx, ry=ry, color=color, **kw)
def und(at, x1, y1, x2, y2, color='yellow', w=10, **kw): return dict(k='underline', at=at, x1=x1, y1=y1, x2=x2, y2=y2, color=color, w=w, **kw)
def strike(at, x1, y1, x2, y2, color='orange', w=12, **kw): return dict(k='strike', at=at, x1=x1, y1=y1, x2=x2, y2=y2, color=color, w=w, **kw)
def xm(at, x, y, size=160, **kw): return dict(k='x', at=at, x=x, y=y, size=size, w=14, **kw)
def chk(at, x, y, size=160, color='yellow', **kw): return dict(k='check', at=at, x=x, y=y, size=size, color=color, w=16, **kw)
def line(at, pts, color='yellow', w=10, **kw): return dict(k='line', at=at, pts=pts, color=color, w=w, **kw)
def path(at, d, color='white', w=6, **kw): return dict(k='path', at=at, d=d, color=color, w=w, **kw)
def doodle(name, at, x, y, size=220, **kw): return dict(k='doodle', name=name, at=at, x=x, y=y, size=size, **kw)
def paper(at, x, y, w, h, lines, paper='aged', rot=-2, **kw): return dict(k='paper', at=at, x=x, y=y, w=w, h=h, lines=lines, paper=paper, rot=rot, **kw)
def counter(at, x, y, frm=150_000_000, to=None, size=110, **kw):
    e = dict(k='counter', at=at, x=x, y=y, **{'from': frm}, size=size, label='MELATE · TU PREMIO', **kw)
    if to is not None: e['to'] = to
    return e
def L(text, at, x, y, size=48, font='anton', **kw): return dict(text=text, at=at, x=x, y=y, size=size, font=font, **kw)
def BAR(at, x, y, w, h=14, **kw): return dict(bar=True, at=at, x=x, y=y, w=w, h=h, **kw)

def ficha(at, x, y, w, h, titulo, lineas, rot=-3, paper_='aged'):
    """Ficha de archivo: etiqueta arriba, línea naranja y renglones escritos."""
    ls = [L(titulo, at, 40, 26, 34, color='#777777')]
    for i, (t, a, font, size) in enumerate(lineas):
        ls.append(L(t, a, 40, 92 + i * (size * 1.25 + 14), size, font))
    return paper(at, x, y, w, h, ls, paper=paper_, rot=rot, rule=74)

def credencial(at, x=1350, y=540):
    w, h = 620, 400
    return paper(at, x, y, w, h, [L('IDENTIFICACIÓN', at, 290, 34, 40, color='#777777'), BAR(at, 40, 110, 220, 250, color='#2a2a2a'),
                                   BAR(at + 0.2, 290, 130, 280), BAR(at + 0.3, 290, 180, 220), BAR(at + 0.4, 290, 230, 250), BAR(at + 0.5, 290, 300, 160)], paper='paper', rot=3)

def recorte_periodico(at, x, y, w=360, h=240, rot=0):
    return paper(at, x, y, w, h, [BAR(None, 24, 26, w - 48, 34, color='#111111', dt=0), *[BAR(None, 24, 84 + i * 26, w - 48 - (i % 3) * 30, 12, dt=0.05 * i) for i in range(int((h - 100) / 26))]],
                 paper='#ddd6c6', rot=rot, torn=True, tape=False, enter='tape')

# ── mapas (contornos de dominio público: censo de EE. UU. y Natural Earth) ──
GEO = json.load(open(os.path.join(HERE, 'geo', 'us.json')))
MEX = json.load(open(os.path.join(HERE, 'geo', 'mex.json')))
def polys(feats, names=None):
    out = []
    for f in feats:
        if names and f['properties'].get('name') not in names: continue
        g = f['geometry']
        for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            out.append(p[0])
    return out
def proyecta(rings, box):
    """Ajusta los anillos (lon, lat) a la caja (x0, y0, x1, y1) conservando la forma."""
    lat0 = sum(p[1] for r in rings for p in r) / sum(len(r) for r in rings)
    k = math.cos(math.radians(lat0))
    xs = [p[0] * k for r in rings for p in r]; ys = [-p[1] for r in rings for p in r]
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)))
    ox = x0 + ((x1 - x0) - (max(xs) - min(xs)) * s) / 2 - min(xs) * s
    oy = y0 + ((y1 - y0) - (max(ys) - min(ys)) * s) / 2 - min(ys) * s
    f = lambda lon, lat: (lon * k * s + ox, -lat * s + oy)
    return f
def contorno(rings, f, minlen=6):
    ds = []
    for r in rings:
        pts = [f(*p) for p in r]
        # quita puntos muy juntos para que el trazo sea ligero
        keep = [pts[0]]
        for p in pts[1:]:
            if math.hypot(p[0] - keep[-1][0], p[1] - keep[-1][1]) > 3: keep.append(p)
        if len(keep) >= minlen:
            ds.append('M ' + ' L '.join(f'{x:.0f} {y:.0f}' for x, y in keep) + ' Z')
    return ds
def dentro(x, y, poly):
    c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]; x2, y2 = poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def semitono(rings, f, step):
    ps = [[f(*p) for p in r] for r in rings]
    xs = [p[0] for r in ps for p in r]; ys = [p[1] for r in ps for p in r]
    out = []
    y = min(ys)
    row = 0
    while y < max(ys):
        x = min(xs) + (step / 2 if row % 2 else 0)
        while x < max(xs):
            if any(dentro(x, y, r) for r in ps): out.append([round(x), round(y)])
            x += step
        y += step * 0.87; row += 1
    return out
LOWER48 = [f['properties']['name'] for f in GEO['features'] if f['properties']['name'] not in ('Alaska', 'Hawaii', 'Puerto Rico')]
US_R = [r for r in polys(GEO['features'], LOWER48) if len(r) > 20]
US_F = proyecta(US_R, (130, 200, 1180, 900))
US_PTS = semitono(US_R, US_F, 24)
FL_R = polys(GEO['features'], ['Florida']); FL_F = proyecta(FL_R, (1100, 140, 1760, 960))
FL_PTS = semitono(FL_R, FL_F, 15)
CA_R = polys(GEO['features'], ['California']); CA_F = proyecta(CA_R, (170, 330, 560, 800))
VA_R = polys(GEO['features'], ['Virginia']); VA_F = proyecta(VA_R, (1080, 180, 1800, 640))
MX_R = polys(MEX['features']); MX_F = proyecta(MX_R, (110, 230, 820, 830))
CHIAPAS = MX_F(-92.6, 16.7)
PA = US_F(-77.2, 40.9)  # un punto en el noreste (allá se juega el Powerball igual que en todo el país)

# ── fondos: textura por escena (nunca la misma dos seguidas); claro = el texto va en negro ──
TEXKEY = {'papel negro': 'papel_negro', 'papel negro arrugado': 'papel_negro_arrugado', 'fotocopia': 'fotocopia', 'tinta': 'tinta', 'periódico': 'periodico',
          'papel verde': 'papel_verde', 'fieltro verde': 'fieltro_verde', 'pizarrón verde': 'pizarron_verde', 'cartón': 'carton', 'papel envejecido': 'papel_envejecido'}
NTEX = {'papel_negro': 4, 'papel_negro_arrugado': 4, 'fotocopia': 4, 'tinta': 4, 'periodico': 4, 'papel_verde': 4, 'fieltro_verde': 2, 'pizarron_verde': 4, 'carton': 3, 'papel_envejecido': 3}
LIGHT = {'carton', 'papel_envejecido'}
VIDEO_BG = {8: ('008', 1, 0.55), 33: ('033', 2, 0.6), 37: ('037', 1, 0.6), 61: ('061', 0.5, 0.6), 70: ('061', 8, 0.6), 82: ('082', 2, 0.45)}
PINTURA_BG = {39: 'pintura_039', 46: 'pintura_046', 56: 'pintura_056', 78: 'pintura_046'}
TRANS = {5: ('fade', 1.2), 28: ('hoja', 0.6), 46: ('pagina', 0.7), 56: ('hoja', 0.6), 65: ('pagina', 0.7), 89: ('fade', 1.0)}

Y, O, W = 'yellow', 'orange', 'white'
S = {
 # ── 0 · Gancho ──
 1: dict(cam=[0.05, 0.7, 0.55], els=[
     ficha(0.15, 560, 330, 620, 280, 'FICHA · LOTERÍA', [('Pensilvania · 1988', '@pensilvania', 'hand', 74)]),
     cut(BOLETO, '@lotería', 1400, 560, h=300, rot=8, enter='drop'),
     imp('$16 MILLONES', '@dieciséis', 170, 800, 180, hl=Y)]),
 2: dict(els=[
     paper(0.1, 660, 560, 1000, 860, [L('ESTADO DE CUENTA', 0.1, 60, 50, 66), BAR(0.2, 60, 150, 860, 6, color='#e65b25'),
            *[BAR(0.25 + i * 0.07, 60, 200 + i * 62, 640 - (i % 3) * 90) for i in range(9)], *[BAR(0.3 + i * 0.07, 780, 200 + i * 62, 140) for i in range(9)]], paper='paper', rot=-2),
     imp('saldo: $2.46', '@dos', 1560, 900, 64, color=Y),
     circ('@cuarenta', 1660, 900, 190, 70)]),
 3: dict(els=[
     line(0.1, [[120, 300], [1820, 300]], color='gray', w=4, float=False),
     dict(k='chart', at='@doce', series=[dict(pts=[[180, 230], [620, 280], [980, 560], [1300, 720], [1600, 940]], color=O, dur=1.6, w=12)]),
     imp('-$1 MILLÓN', '@debe', 1800, 180, 150, align='right', color=O),
     cut(R('003'), '@pidieron', 420, 990, w=560, rot=-22, enter='slide-b'),
     cut(R('003'), '@prestado', 980, 1010, w=520, rot=-8, enter='slide-b', flip=True),
     cut(R('003'), '@desconocidos', 1500, 1000, w=520, rot=-26, enter='slide-b')]),
 4: dict(cam=[0.06, 0.6, 0.5], els=[
     cut(R('004'), 0.05, 1150, 500, w=640, rot=-5, enter='slide-l', dur=1.6),
     stamp('PELIGRO', '@matarlo', 1240, 760, rot=-10, size=120)]),
 5: dict(cam=[0.05, 0.3, 0.5], els=[
     imp('William «Bud» Post', '@william', 150, 230, 112),
     cut(R('005'), '@bud', 1480, 600, h=760, enter='fade'),
     serif('Ganar le tomó un segundo. Perderlo, apenas un año.', '@ganar', 150, 600, 86, 900)]),
 6: dict(els=[
     recorte_periodico(0.05, 1500, 260, 420, 300, rot=4),
     cut(BOLETO, '@mujer', 420, 300, h=220, rot=-7, enter='tape'),
     cut(BOLETO, '@dos', 640, 400, h=220, rot=8, enter='drop'),
     note('dos veces', '@veces', 360, 620, 76, paper='postit', rot=-4),
     cut(R('006'), '@casa', 1340, 760, h=420, enter='tape', tape=True)]),
 7: dict(els=[
     credencial(0.1),
     cut(R('007'), '@disfrazado', 1190, 570, w=240, enter='drop'),
     note('disfrazado', '@disfrazado', 220, 560, 110),
     arrow('@cara', 620, 600, 1060, 590, bend=-0.15)]),
 8: dict(els=[
     pers('008', '@boleto', 560, 690, 780),
     counter('@melate', 1380, 290, size=78),
     stamp('¡PREMIO MAYOR!', '@ganar', 1400, 760, color=Y, rot=-8, size=100)]),
 9: dict(els=[
     pers('009_1', 0.1, 1400, 580, 900, out='@compras', exit='fade'),
     pers('009_2', '@compras', 1400, 580, 900, enter='none'),
     doodle('badge', '@renuncias', 400, 300, 230),
     note('renunciar', '@renuncias+0.3', 560, 300, 70),
     xm('@chamba', 400, 300, 220),
     doodle('house', '@casa', 420, 800, 170, grow='@sueños', growTo=1.9),
     note('¿esta semana?', '@semana', 760, 900, 76)]),
 10: dict(els=[
     cut(BOLETO, 0.1, 440, 380, h=260, rot=-8, enter='drop'),
     cut(R('010'), '@instructivo', 560, 680, h=380, rot=5, enter='slide-b'),
     imp('EL INSTRUCTIVO', '@instructivo+0.3', 1000, 820, 140, hl=Y)]),
 11: dict(els=[
     cut(R('011'), 0.1, 1080, 560, h=820, enter='pop', rotAt='@difícil', rotTo=-5),
     note('ganar', '@ganar', 230, 380, 90),
     cut(BOLETO, '@fácil', 830, 600, h=90, rot=-6, enter='drop'),
     doodle('weight', '@difícil', 1340, 640, 170, color=O),
     imp('QUE NO SE VAYA', '@vaya', 1800, 930, 120, align='right', hl=Y)]),
 # ── 1 · Lo que nadie te dice del premio ──
 12: dict(els=[
     cut(R('012'), '@hereda', 560, 620, h=520, rot=-8),
     note('la herencia del tío', '@tío', 1100, 300, 90)]),
 13: dict(els=[
     photo(FO('foto_013'), 0.1, 1240, 520, 1180, 780, rot=-1, copy=True),
     line('@carretera', [[700, 180], [1000, 380], [1300, 520], [1820, 860]], color=Y, w=26, dur=1.2),
     note('el terreno que nadie quería', '@nadie', 110, 880, 64, maxW=480)]),
 14: dict(els=[
     dict(k='dots', at='@números', area=[180, 110, 1800, 740], n=520, r=8, dur=1.4, one=dict(at='@oportunidad', x=1320, y=330)),
     circ('@treinta', 1320, 330, 60, 56, color=Y),
     imp('1 entre 32 millones', '@treinta', 140, 900, 130, acc=['32'])]),
 15: dict(els=[
     line('@tardarías', [[1820, 560], [120, 560]], color=W, w=6, dur=2.6),
     *[line(f'@tardarías+{0.25 + i * 0.25:.2f}', [[1700 - i * 160, 540], [1700 - i * 160, 580]], color=W, w=5) for i in range(10)],
     cut(R('015_a'), '@promedio', 1180, 760, h=300, enter='pop'),
     photo(FO('recorte_015_b'), '@años', 600, 790, 440, 290, rot=3, torn=True, enter='drop'),
     imp('200 mil años', '@años', 140, 260, 150),
     note('ve apartando la fecha', '@apartando', 1180, 300, 72, rot=-3)]),
 16: dict(els=[
     dict(k='dots', at='@estados', pts=US_PTS, r=5, dur=1.2, fill='rgba(255,255,255,0.55)', one=dict(at='@trescientos', x=round(PA[0]), y=round(PA[1]))),
     imp('casi 300 millones', '@trescientos', 1800, 230, 120, align='right')]),
 17: dict(els=[
     pers('017', 0.1, 1360, 560, 920),
     note('en la gloria', '@gloria', 300, 420, 100)]),
 18: dict(cam=[0.05, 0.35, 0.5], els=[
     paper(0.1, 760, 520, 1120, 360, [L('EXPEDIENTE · PSICOLOGÍA', 0.1, 40, 30, 40, color='#777777'),
           L('síndrome de la riqueza repentina', '@síndrome', 40, 110, 96, maxW=1040)], paper='aged', rot=-4, rule=88)]),
 19: dict(els=[
     photo(FO('foto_019'), 0.1, 1270, 480, 1060, 700, rot=2),
     path('@california', contorno(CA_R, CA_F), color=W, w=5, dur=1.2),
     note('California, finales de los 90', '@noventa', 120, 930, 60, maxW=560)]),
 20: dict(els=[
     pers('020', 0.1, 560, 560, 880, len=8),
     *[doodle('eye', f'@ansiedad+{0.3 + i * 0.45:.2f}', x, y, 150) for i, (x, y) in enumerate([(1120, 230), (1620, 300), (1500, 900), (1760, 620)])],
     note('ansiedad', '@ansiedad', 1240, 470, 90),
     note('desconfianza', '@desconfianza', 1260, 640, 90, color=O)]),
 21: dict(els=[
     imp('CULPA', '@culpa', 160, 330, 220, color=O),
     cut(R('021'), '@impostor', 1360, 560, h=560, enter='pop'),
     note('el impostor, con muchos ceros', '@impostor+0.4', 160, 820, 72, maxW=760)]),
 22: dict(els=[
     paper(0.1, 760, 330, 1300, 420, [BAR(0.1, 40, 30, 1220, 40, color='#111111'), L('7 de cada 10 ganadores quiebran', '@siete', 40, 100, 104, maxW=1200),
            *[BAR(0.5 + i * 0.05, 40 + (i % 3) * 410, 330 + (i // 3) * 24, 380, 10) for i in range(6)]], paper='#e6dfcf', rot=-2, torn=True),
     stamp('MITO', '@mito', 1460, 790, rot=-12, size=170)]),
 23: dict(els=[
     path('@florida', contorno(FL_R, FL_F), color=W, w=5, dur=1),
     dict(k='dots', at='@ganadores', pts=FL_PTS, r=4, dur=1.6, fill='rgba(246,210,8,0.8)'),
     note('35 mil ganadores', '@treinta', 140, 300, 96)]),
 24: dict(els=[
     dict(k='chart', at='@premios', axis=[720, 200, 1800, 860], series=[
         dict(pts=[[740, 300], [1000, 520], [1260, 820]], color='gray', dur=1.0, label='premios chicos', size=44, lx=-60, ly=60),
         dict(pts=[[740, 250], [1120, 290], [1460, 450], [1740, 820]], color=Y, at='@grandes', dur=2.0, label='grandes', size=48, lx=-160, ly=70)]),
     imp('BANCARROTA', '@bancarrota', 140, 380, 130, color=O),
     note('solo la retrasaron', '@retrasaron', 140, 700, 76)]),
 25: dict(els=[
     photo(FO('foto_025'), '@suecia', 1300, 500, 1000, 640, rot=2, torn=True),
     note('más contentos', '@contentos', 200, 820, 96)]),
 26: dict(els=[
     cut(R('026'), 0.1, 1360, 680, h=520, rot=-6),
     doodle('bill', '@dinero', 1380, 600, 170, color=Y),
     note('el dinero sí ayuda', '@ayuda', 200, 300, 90),
     circ('@trampas', 1370, 660, 300, 320, color=O)]),
 27: dict(els=[
     counter(0.2, 1300, 520, size=120),
     note('¿qué tan rápido se van?', '@rápido', 160, 880, 84)]),
 # ── 2 · Trampa 1: la mesa de juego ──
 28: dict(els=[
     imp('TRAMPA 1: APOSTAR', 0.3, 1800, 240, 140, align='right', hl=Y, enter='wipe'),
     cut(R('028_a'), '@apostar', 460, 760, h=420),
     cut(R('028_b'), '@casino', 860, 860, w=420, rot=-6)]),
 29: dict(els=[
     dict(k='calendar', at=0.1, x=1260, y=520, cols=7, rows=4, cw=104, ch=96, marks=[dict(i=7 * k, at=f'@boletos+{0.2 + k * 0.4:.2f}', src=BOLETO) for k in range(4)]),
     note('cada semana', '@semana', 170, 850, 90)]),
 30: dict(els=[
     cut(BOLETO, 0.1, 520, 520, h=320, rot=-4, out='@confirma', exit='fade'),
     cut(R('028_b'), '@confirma', 520, 540, w=420, enter='pop'),
     note('la suerte está de su lado', '@suerte', 1020, 560, 84, maxW=760)]),
 31: dict(els=[
     ficha(0.1, 620, 420, 780, 420, 'FICHA · LOTERÍA', [('Evelyn Adams', '@evelyn', 'anton', 100), ('Nueva Jersey · 1985', '@nueva', 'hand', 70)]),
     cut(BOLETO, '@lotería', 1380, 720, h=280, rot=10, enter='tape')]),
 32: dict(els=[
     cut(BOLETO, 0.05, 1300, 480, h=300, rot=-6, enter='none'),
     cut(BOLETO, '@volvió', 1380, 560, h=300, rot=9),
     stamp('OTRA VEZ', '@ganar', 1380, 820, color=Y, rot=-8),
     note('1986', '@siguiente', 180, 250, 100),
     imp('+5 millones de dólares', '@cinco', 160, 580, 110, maxW=760, lh=1.05)]),
 33: dict(els=[
     photo(V('033'), 0.1, 1180, 430, 1040, 585, rot=-2, off=3, out='@casa', exit='fade'),
     note('malos negocios', '@malos', 170, 300, 80, color='orange'),
     note('años después…', '@años', 170, 520, 72),
     cut(R('006'), '@casa', 1180, 760, h=360, enter='tape', tape=True)]),
 34: dict(cam=[0.04, 0.3, 0.5], els=[
     cut(R('034'), 0.1, 1420, 560, h=880, enter='fade'),
     serif('La suerte le tocó la puerta dos veces.', '@suerte', 150, 470, 92, 820)]),
 35: dict(els=[
     cut(R('028_a'), 0.1, 460, 780, h=380, grow='@techo+0.5', growTo=2.4),
     doodle('roof', '@techo', 460, 520, 420, out='@techo+0.9', exit='t', float=False),
     imp('NO TIENE TECHO', '@techo', 1800, 320, 140, align='right')]),
 36: dict(els=[
     cut(R('036_a'), '@casa', 520, 480, w=760),
     note('trámites', '@trámites', 520, 860, 80, paper='postit', rot=-5),
     cut(R('036_b'), '@coche', 1380, 720, w=640),
     note('se revende', '@vender', 1500, 300, 80, paper='postit', rot=4)]),
 37: dict(els=[
     photo(V('037'), 0.1, 1180, 560, 1100, 620, rot=2, off=1),
     note('un pedacito de cada apuesta', '@pedacito', 140, 220, 72, maxW=560),
     arrow('@pedacito+0.6', 420, 380, 840, 640)]),
 38: dict(els=[
     note('medio millón por mano', '@medio', 140, 260, 76, color=W),
     note('× 50 manos por hora', '@mano+0.3', 140, 400, 66, color='#cfd8cf'),
     imp('+2 millones de pesos cada hora', '@dos', 1800, 800, 110, align='right', maxW=980),
     und('@hora', 840, 930, 1800, 930)]),
 39: dict(els=[
     doodle('rope', '@sala', 460, 760, 380, color=Y),
     stamp('SIN LÍMITE', '@límite', 1400, 560, color=Y, size=130)]),
 40: dict(els=[counter(0.1, 1180, 520, to=0, size=120, delay=0.4, dur=2.8, hot=True)]),
 41: dict(els=[
     doodle('question', '@nadie', 1350, 520, 520, w=14, color=Y),
     note('¿nadie?', '@sistema', 220, 860, 100)]),
 42: dict(els=[
     imp('Stefan Mandel', 0.2, 140, 200, 110),
     note('todas las combinaciones', '@todas', 860, 470, 84, color=W),
     circ('@premio', 1190, 480, 400, 110, color=W),
     chk('@seguro', 1600, 800, 180)]),
 43: dict(els=[
     path(0.2, contorno(VA_R, VA_F), color=W, w=5, dur=1.2),
     note('1992', 0.2, 140, 180, 90),
     cut(R('043_a'), '@cientos', 380, 740, h=420),
     cut(R('043_b'), '@imprimió', 800, 790, h=360, rot=3),
     imp('$27 millones de dólares', '@veintisiete', 1800, 900, 100, align='right', hl=Y)]),
 44: dict(els=[
     *[cut(BOLETO, f'@catorce+{i * 0.12:.2f}', 760 + i * 75, 280 + i * 45, h=150, rot=(i % 3 - 1) * 9) for i in range(14)],
     imp('14 veces', '@catorce', 140, 220, 160),
     stamp('REGLAS NUEVAS', '@reglas', 620, 780, size=110)]),
 45: dict(els=[
     pers('045', 0.1, 520, 560, 920),
     note('a la suerte no se le pide dos veces', '@pide', 1000, 820, 76, maxW=820)]),
 # ── 3 · Trampa 2: la fila ──
 46: dict(els=[imp('TRAMPA 2: LA FILA', 0.5, 1800, 170, 130, align='right', hl=Y, enter='wipe')]),
 47: dict(els=[
     pers('047', 0.1, 380, 600, 860),
     cut(R('047_a'), '@compadre', 1000, 620, h=480),
     note('el compadre', '@compadre+0.3', 1000, 230, 80, align='center'),
     cut(R('047_b'), '@tía', 1520, 560, h=520),
     note('la tía de las posadas', '@posadas', 1520, 930, 70, align='center')]),
 48: dict(els=[
     cut(R('048'), '@atrás', 1420, 560, h=880, enter='slide-r'),
     doodle('door', 0.1, 1730, 560, 300, color='gray'),
     imp('LOS ABOGADOS', '@abogados', 160, 540, 160)]),
 49: dict(els=[
     doodle('target', 0.2, 1350, 500, 560, color=W, w=10),
     imp('UN BLANCO', '@blanco', 140, 200, 130),
     cut(R('049'), '@blanco+0.3', 760, 500, w=560, flip=True, enter='slide-l'),
     cut(R('049'), '@demandarte', 1290, 950, w=460, flip=True, rot=-80, enter='slide-b'),
     note('tus ex', '@ex', 200, 880, 100, color=O)]),
 50: dict(els=[
     ficha(0.1, 580, 420, 700, 320, 'FICHA · LOTERÍA', [('Bud Post, otra vez', '@bud', 'hand', 80)], paper_='paper'),
     cut(BOLETO, '@dólares', 1360, 600, h=300, rot=7)]),
 51: dict(els=[
     cut(R('051'), '@demandó', 1400, 760, h=440, enter='drop'),
     paper(0.1, 560, 500, 720, 520, [L('demanda', '@demandó', 60, 80, 84, 'hand'), L('negocios que tronaron', '@tronaron', 60, 230, 80, 'hand', maxW=620)], paper='postit', rot=-3)]),
 52: dict(els=[
     cut(R('012'), 0.1, 520, 640, h=460, rot=-6, enter='none'),
     cut(R('004'), '@hermano', 600, 560, w=520, rot=8, enter='slide-l'),
     note('la herencia', '@herencia', 1300, 280, 96)]),
 53: dict(els=[
     chk('@falló', 1500, 330, 200),
     serif('Bud se salvó. Su dinero, no.', '@bud', 150, 560, 104, 900),
     *[doodle('bill', '@salvó', 1350 + i * 110, 640 + i * 70, 180, color=Y, out=f'@dinero+{i * 0.15:.2f}', exit='r', rot=(i - 1) * 12) for i in range(3)]]),
 54: dict(els=[
     cut(R('048'), 0.1, 800, 540, h=780, enter='none'),
     pers('054', 0.1, 480, 600, 860),
     doodle('taximeter', '@cobran', 1450, 660, 300, color=W),
     imp('$2,500 dólares la hora', '@dos', 1800, 200, 110, align='right')]),
 55: dict(els=[
     dict(k='bars', at='@pleito', x=1100, base=880, bw=220, gap=140, bars=[
         dict(h=300, color='gray', label='la demanda', at='@demanda'), dict(h=640, color=O, label='abogados', at='@abogados')]),
     xm('@demanda+0.5', 1590, 190, 150)]),
 # ── 4 · Trampa 3: presumir ──
 56: dict(els=[imp('TRAMPA 3: PRESUMIR', 0.5, 140, 930, 130, hl=Y, enter='wipe')]),
 57: dict(els=[
     cut(R('036_a'), 0.1, 520, 560, w=720, enter='none'),
     cut(R('036_b'), 0.1, 1360, 780, w=600, enter='none'),
     arrow('@sube', 900, 760, 980, 300, color=O, bend=0.1),
     arrow('@vale', 1700, 640, 1760, 300, color=O, bend=-0.1),
     note('vale más', '@vale', 1380, 230, 90)]),
 58: dict(els=[
     cut(R('058'), 0.1, 520, 560, h=360, enter='pop'),
     cut(R('058'), '@atrae+0.2', 300, 380, h=200, enter='slide-l'),
     cut(R('058'), '@atrae+0.4', 760, 800, h=220, enter='slide-b'),
     cut(R('058'), '@atrae+0.6', 280, 800, h=180, enter='slide-b'),
     note('el dinero atrae más dinero', '@atrae', 980, 300, 80, maxW=820),
     stamp('POBRECITOS', '@pobrecitos', 1350, 760, rot=-10)]),
 59: dict(els=[
     cut(R('059_a'), '@fiestas', 360, 520, h=600, out='@sobre', exit='fade'),
     doodle('gift', '@regalos', 720, 600, 260, color=W, out='@sobre'),
     cut(R('059_b'), '@presumir', 1340, 520, w=920, enter='pop'),
     imp('PRESUMIR', '@presumir', 140, 900, 160, hl=Y)]),
 60: dict(els=[
     ficha(0.1, 580, 420, 820, 440, 'FICHA · LOTERÍA', [('Jack Whittaker', '@jack', 'anton', 100), ('Navidad · 2002', '@navidad', 'hand', 70)]),
     cut(BOLETO, '@powerball', 1400, 520, h=300, rot=6),
     doodle('ribbon', '@navidad', 1400, 520, 320, color=O, float=False),
     imp('+300 millones de dólares', '@trescientos', 1800, 900, 100, align='right')]),
 61: dict(els=[
     photo(V('061'), 0.1, 1180, 470, 1100, 620, rot=-2, off=1),
     note('para que lo vieran', '@vieran', 160, 900, 84)]),
 62: dict(els=[
     imp('medio millón de dólares', '@medio', 140, 230, 110, color=O, maxW=900),
     cut(R('062'), '@maletín', 1400, 760, w=640)]),
 63: dict(els=[
     note('una y otra vez', '@primero', 160, 540, 96),
     *[recorte_periodico(f'@robos+{max(0.0, 0.9 - i * 0.12) * i:.2f}', 1150 + (i % 3) * 210, 280 + (i // 3) * 330 + (i % 2) * 40, 380, 260, rot=(i % 3 - 1) * 7) for i in range(6)]]),
 64: dict(cam=[0.04, 0.3, 0.5], els=[
     cut(BOLETO, 0.1, 1400, 540, h=420, rot=3, half='l', splitAt='@roto', enter='none'),
     cut(BOLETO, 0.1, 1400, 540, h=420, rot=3, half='r', splitAt='@roto', enter='none'),
     serif('«Ojalá hubiéramos roto ese boleto»', '@ojalá', 150, 540, 90, 900)]),
 65: dict(els=[
     cut(R('010'), 0.2, 540, 560, h=620, enter='pop'),
     imp('EL INSTRUCTIVO', '@instructivo', 1800, 540, 150, align='right')]),
 66: dict(els=[
     stamp('AVISO', '@aviso', 420, 260, size=140),
     note('mi comisión es voluntaria', '@comisión', 1800, 860, 84, align='right')]),
 # ── 5 · El instructivo ──
 67: dict(els=[
     imp('PASO 1: CIERRA LA BOCA', 0.1, 140, 520, 120, maxW=640, enter='wipe'),
     pers('067', 0.1, 1350, 600, 760, once=True, len=4)]),
 68: dict(els=[
     cut(R('068'), 0.1, 520, 560, h=760, rot=-6, enter='pop'),
     *[doodle('chat', f'@amigo+{i * 0.35:.2f}', 520, 360 + i * 150, 140, color=W) for i in range(3)],
     xm('@menos', 520, 560, 380),
     note('el grupo de la familia', '@grupo', 1100, 420, 84)]),
 69: dict(els=[
     ficha(0.1, 1300, 420, 900, 300, 'FICHA · LOTERÍA', [('Edwin Castro · California, 2022', '@edwin', 'hand', 66)], rot=3),
     cut(BOLETO, '@premio', 1500, 820, h=240, rot=-6),
     imp('+2 mil millones de dólares', '@dos', 140, 220, 110, maxW=760)]),
 70: dict(els=[
     photo(V('061'), 0.1, 1250, 540, 1000, 600, rot=2, off=8),
     stamp('NOMBRE PÚBLICO', '@público', 560, 520, color=Y, rot=-10, size=100)]),
 71: dict(els=[
     path('@méxico', contorno(MX_R, MX_F), color='ink', w=5, dur=1.4),
     dict(k='dots', at='@chiapas', pts=[[round(CHIAPAS[0]), round(CHIAPAS[1])]], r=14, fill='#e65b25', dur=0.2),
     note('Chiapas, 2020', '@rifa', 160, 170, 80),
     photo(FO('foto_071'), '@kínder', 1360, 500, 820, 560, rot=2),
     imp('20 millones de pesos', '@veinte', 1780, 920, 92, align='right')]),
 72: dict(cam=[0.05, 0.75, 0.75], els=[
     doodle('door', 0.3, 1680, 650, 420, color='gray', float=False),
     cut(R('072'), '@casas', 1450, 860, h=260, enter='drop')]),
 73: dict(els=[
     credencial(0.1),
     cut(R('007'), 0.3, 1190, 570, w=240, enter='none'),
     note('Jamaica, 2019', '@jamaica', 160, 300, 84),
     imp('«A. Campbell»', '@campbell', 160, 560, 120)]),
 74: dict(els=[
     cut(R('007'), 0.05, 560, 300, w=560, enter='none'),
     doodle('cape', '@capa', 560, 700, 460, color=W),
     doodle('glove', '@guantes', 1080, 650, 220, color=W),
     doodle('glove', '@guantes+0.2', 1300, 650, 220, color=W, rot=8),
     note('capa y guantes negros', '@guantes', 1800, 910, 80, align='right')]),
 75: dict(els=[
     cut(R('003'), 0.1, 1280, 600, w=640, enter='slide-r', spin=10),
     doodle('question', '@prestado', 1640, 320, 160, color=Y),
     note('¿alguien le ha pedido prestado?', '@alguien', 140, 380, 80, maxW=660)]),
 76: dict(els=[
     imp('PASO 2: EXPERTOS', 0.1, 140, 500, 130, maxW=700, enter='wipe'),
     cut(R('048'), '@abogado', 1230, 580, h=820, enter='slide-r'),
     cut(R('076'), '@asesor', 1620, 580, h=820, enter='slide-r')]),
 77: dict(els=[
     cut(R('047_a'), 0.1, 560, 560, h=560, enter='pop'),
     xm('@compadre', 560, 560, 400),
     note('no tu compadre el de los seguros', '@compadre', 1060, 820, 72, maxW=760)]),
 78: dict(els=[
     note('décadas de experiencia', '@décadas', 1800, 920, 84, align='right', paper='postit'),
     arrow('@décadas+0.5', 1350, 840, 980, 560)]),
 79: dict(els=[
     imp('PASO 3: FIDEICOMISO', 0.1, 1800, 220, 120, align='right', enter='wipe'),
     cut(R('079'), 0.2, 520, 600, h=640, enter='pop'),
     note('tu nombre', '@nombre', 520, 400, 70, paper='postit', rot=-6, out='@nombre#2', exit='r')]),
 80: dict(els=[
     cut(R('079'), 0.1, 1350, 600, h=640, enter='none'),
     cut(R('051'), '@demandarte', 600, 560, h=360, enter='slide-l', out='@trabajo', exit='l'),
     note('así lo hacen las familias ricas', '@familias', 160, 880, 74)]),
 81: dict(els=[
     imp('PASO 4: PONLO A TRABAJAR', 0.1, 140, 220, 110, maxW=900, enter='wipe'),
     cut(R('081'), '@colchón', 1300, 840, w=820),
     doodle('bill', '@colchón+0.3', 1300, 620, 240, color=Y, grow='@encoge', growTo=0.45, origin='50% 50%'),
     note('inflación', '@inflación', 200, 720, 96, color=O)]),
 82: dict(els=[
     cut(R('028_a'), '@emociona', 520, 640, h=440),
     cut(R('007'), '@casino', 520, 470, w=300, enter='drop'),
     note('el casino disfrazado', '@casino', 1800, 860, 88, align='right')]),
 83: dict(els=[
     imp('PÁGATE UN SUELDO', 0.1, 1800, 200, 120, align='right', enter='wipe'),
     cut(R('083'), 0.2, 480, 720, h=520),
     note('del 2 al 5 % al año', '@dos', 1080, 500, 96, color=W),
     und('@ciento', 1080, 570, 1700, 575)]),
 84: dict(els=[
     cut(R('084'), 0.05, 420, 800, h=440, grow=0.05, growFrom=0.75, growTo=1.0, growDur=2.4),
     note('lo demás sigue creciendo', '@creciendo', 900, 400, 90)]),
 85: dict(els=[
     pers('085', 0.1, 1380, 600, 860),
     imp('de 250 mil a 600 mil al mes', '@doscientos', 140, 280, 100, maxW=820),
     note('para siempre', '@siempre', 200, 800, 96, color=Y)]),
 86: dict(els=[
     imp('PASO 6: DÓNDE VIVIR', 0.1, 1800, 170, 110, align='right', enter='wipe'),
     cut(R('086'), 0.2, 460, 620, h=640, spin=3),
     photo(FO('foto_086'), '@mónaco', 1300, 620, 900, 560, rot=2)]),
 87: dict(els=[
     dict(k='calendar', at=0.1, x=1280, y=520, cols=7, rows=5, cw=100, ch=86, marks=[dict(i=i, at=f'@seis+{i * 0.07:.2f}') for i in range(26)]),
     note('6 meses y 1 día', '@seis', 150, 880, 96)]),
 88: dict(els=[
     cut(R('048'), 0.1, 480, 580, h=820, enter='slide-l'),
     arrow('@regresa', 1600, 360, 760, 220, bend=0.45),
     note('regresa al paso 2', '@regresa', 1800, 820, 90, align='right')]),
 # ── 6 · Cierre ──
 89: dict(els=[
     doodle('one', 0.3, 460, 540, 620, w=16, color=Y),
     note('el verdadero paso', '@verdadero', 1000, 300, 84),
     imp('TENER EL MILLÓN', '@tener', 1000, 680, 140)]),
 90: dict(els=[
     cut(R('090'), 0.2, 1380, 600, h=640, enter='pop'),
     note('la empresa más valiosa', '@valiosa', 160, 420, 84),
     strike('@ahí', 150, 430, 900, 410)]),
 91: dict(els=[
     cut(R('091_a'), '@animación', 500, 640, h=480),
     cut(R('091_b'), '@chiquito', 1300, 740, h=460),
     note('1986', '@compró', 380, 220, 96),
     imp('$10 millones de dólares', '@diez', 1800, 220, 100, align='right')]),
 92: dict(els=[
     dict(k='bars', at='@disney', x=1050, base=880, bw=230, gap=150, bars=[
         dict(h=300, color='gray', label='computadoras', at='@apple'), dict(h=600, color=Y, label='animación', at='@disney')]),
     imp('EL DOBLE', '@doble', 140, 280, 180)]),
 93: dict(els=[
     cut(R('093'), 0.2, 420, 860, h=240, enter='drop'),
     cut(R('093'), '@herencia', 900, 690, h=300, enter='drop'),
     cut(R('093'), '@construyendo', 1400, 500, h=360, enter='drop'),
     doodle('sprout', '@construyendo+0.6', 1400, 210, 220, color=Y),
     note('algo que se construye', '@algo', 150, 300, 84)]),
 94: dict(cam=[0.05, 0.3, 0.5], els=[
     ficha(0.2, 1500, 830, 520, 240, 'FICHA · LOTERÍA', [('Bud Post', 0.4, 'hand', 70)], rot=4),
     doodle('timeline', '@años', 640, 230, 760, color='white'),
     xm('@todo', 980, 230, 120, color='orange'),
     serif('«Era más feliz cuando estaba quebrado»', '@era', 150, 470, 100, 1080)]),
 95: dict(els=[
     note('el dinero', '@dinero', 200, 330, 110),
     strike('@faltó', 180, 340, 640, 320),
     imp('EL INSTRUCTIVO', '@instructivo', 200, 640, 130),
     pers('095', '@instructivo', 1400, 580, 900)]),
 96: dict(els=[
     cut(R('096'), 0.1, 1500, 300, h=360, enter='fade', moveAt='@conservarlos', move=[0, 900], moveDur=2.2),
     doodle('sun', '@conservarlos', 320, 1150, 260, color=Y, moveAt='@conservarlos', move=[0, -850], moveDur=2.2, float=False),
     serif('Conservarlos se hace a la luz del día.', '@conservarlos', 620, 760, 90, 1150)]),
 97: dict(els=[
     pers('097', 0.1, 520, 580, 880, len=8),
     note('¿a quién se lo contarías primero?', '@quién', 1000, 420, 84, maxW=800)]),
 98: dict(els=[
     note('no te deja en bancarrota', '@bancarrota', 160, 360, 88),
     doodle('button', '@suscribirte', 1350, 760, 520, color=W, fill='#e65b25', label='SUSCRÍBETE', labelSize=36, float=False),
     chk('@chiquitas', 1650, 600, 150)]),
}


def build(scenes, audio_end, end_screen=12.0):
    errs, out, cnt = [], [], {}
    prev_tex = None
    for s in scenes:
        n = s['n']; sp = S.get(n)
        if sp is None: errs.append(f'escena {n}: falta su descripción'); continue
        start = s['start']; end = s['end'] if n < len(scenes) else audio_end + end_screen
        wt = s['wt']
        def when(v, field=''):
            if v is None: return None
            if isinstance(v, (int, float)): return round(start + v, 2)
            m = re.match(r'@([^#+\-]+)(?:#(\d+))?([+\-][\d.]+)?$', v)
            if not m: errs.append(f'escena {n}: tiempo raro {v}'); return start
            w, occ, adj = nz(m.group(1))[0], int(m.group(2) or 1), float(m.group(3) or 0)
            hits = [t for tok, t in wt if tok.startswith(w)]
            if len(hits) < occ: errs.append(f'escena {n}: la palabra «{m.group(1)}» no está en la escena ({field})'); return start
            return round(max(start, hits[occ - 1] + adj), 2)
        els = []
        for e in sp['els']:
            e = json.loads(json.dumps(e))
            for f in ('at', 'out', 'rotAt', 'grow', 'splitAt', 'moveAt'):
                if f in e and not (f == 'grow' and e['k'] == 'cut' and isinstance(e[f], (int, float)) and 'growFrom' in e and False):
                    e[f] = when(e[f], f)
            if e['k'] == 'paper':
                for l in e['lines']: l['at'] = round(e['at'] + l.pop('dt'), 2) if 'dt' in l else when(l.get('at', 0), 'línea')
            if e['k'] == 'calendar':
                for mk in e['marks']: mk['at'] = when(mk['at'], 'calendario')
            if e['k'] == 'dots' and 'one' in e: e['one']['at'] = when(e['one']['at'], 'punto')
            if e['k'] in ('chart', 'bars'):
                for x in e.get('series', []) + e.get('bars', []):
                    if 'at' in x: x['at'] = when(x['at'], 'serie')
            if e['k'] == 'serif' and e.pop('sync', False):
                # cada palabra aparece cuando la voz la dice (si no la encuentra, va a su ritmo)
                toks = [(tok, t) for tok, t in wt if t >= e['at'] - 0.05]
                times, k = [], 0
                for wd in e['text'].split(' '):
                    w0 = nz(wd)
                    t = None
                    if w0:
                        for j in range(k, min(k + 4, len(toks))):
                            if toks[j][0] == w0[0]: t = toks[j][1]; k = j + 1; break
                    times.append(t)
                last = e['at']
                for i, t in enumerate(times):
                    if t is None: times[i] = round(last + 0.25, 2)
                    last = times[i]
                e['times'] = times
            els.append(e)
        # textos y números sin repetir en la escena
        texts = [e['text'] for e in els if e.get('text')] + [l['text'] for e in els if e['k'] == 'paper' for l in e['lines'] if l.get('text')] + \
                [b['label'] for e in els if e['k'] == 'bars' for b in e['bars'] if b.get('label')]
        def clave(x): return ' '.join(re.sub(r'[*"«»“”¿?¡!.,:;…·]', ' ', x.lower()).split())
        ks = [clave(x) for x in texts]
        nums = [m for x in texts for m in set(re.findall(r'\d+', x))]
        if len(ks) != len(set(ks)) or len(nums) != len(set(nums)): errs.append(f'escena {n}: texto o número repetido {texts}')
        # fondo
        bg = {}
        if n in VIDEO_BG:
            v, off, dim = VIDEO_BG[n]; bg = dict(video=V(v), off=off, dim=dim, blur=3 if n == 82 else 7); tex = 'video'
        elif n in PINTURA_BG:
            bg = dict(img=FO(PINTURA_BG[n]), dim=0.25); tex = 'pintura'
        else:
            tex = TEXKEY[s['fondo']]
            i = cnt.get(tex, 0); cnt[tex] = i + 1
            bg = dict(tex=f'rico8/texturas/{tex}_{i % NTEX[tex]}.jpg', light=tex in LIGHT)
        if tex == prev_tex and tex not in ('video', 'pintura'): errs.append(f'escena {n}: misma textura que la anterior ({tex})')
        prev_tex = tex
        sc = dict(n=n, start=round(start, 2), end=round(end, 2), bg=bg, els=els)
        if n in TRANS: sc['tr'] = dict(type=TRANS[n][0], dur=TRANS[n][1])
        if 'cam' in sp: sc['cam'] = sp['cam']
        out.append(sc)
    if errs: sys.exit('Plan con problemas:\n  ' + '\n  '.join(errs))
    return dict(duration=round(audio_end + end_screen, 2), audioEnd=round(audio_end, 2), scenes=out,
                fonts={'Hespera': 'rico8/fonts/hespera.otf'})


if __name__ == '__main__':
    ent = os.path.join(ROOT, 'entregas', '08-si-te-haces-rico-de-golpe')
    bajados = json.load(open(os.path.join(HERE, 'descargados_envato.json')))
    with contextlib.redirect_stdout(io.StringIO()):
        scenes = generar(ent, os.path.join(HERE, 'editorial_rows.py'), os.path.join(AUD, 'transcripcion_palabras_largo.json'),
                         '¿Y si te haces rico de golpe?', descargados=bajados,
                         nota_recursos='La mayoría de las cosas son **recortes en PNG sin fondo**; los videos son pocos y con intención. **Ojo con las marcas:** nada de logos de casinos, loterías, bancos o autos (si una foto trae un letrero legible, mejor busca otra).')
    meta = json.load(open(os.path.join(AUD, 'largo_meta.json')))
    plan = build(scenes, meta['duration'])
    os.makedirs(os.path.join(ROOT, 'src', 'editorial'), exist_ok=True)
    json.dump(plan, open(os.path.join(ROOT, 'src', 'editorial', 'rico8.json'), 'w'), ensure_ascii=False)
    largos = [(s['n'], round(s['end'] - s['start'], 1)) for s in plan['scenes'] if s['end'] - s['start'] > 12]
    print('escenas', len(plan['scenes']), '· duración', plan['duration'], 's · escenas de más de 12 s:', largos)
