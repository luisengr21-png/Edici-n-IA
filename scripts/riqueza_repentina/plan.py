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
REAL = lambda n: f'rico8/reales/{n}.jpg'   # fotos reales de las personas, empresas y sucesos que se nombran
BUD = 'rico8/reales/bud.png'
BOLETO = R('001')
BOLETA = lambda i: R(f'n_boleta_{i % 3}')   # boletas con números, en tres tintas (no repetir siempre el boleto rojo)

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
def xm(at, x, y, size=160, **kw): return dict(dict(k='x', at=at, x=x, y=y, size=size, w=14), **kw)
def chk(at, x, y, size=160, color='yellow', **kw): return dict(dict(k='check', at=at, x=x, y=y, size=size, color=color, w=16), **kw)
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

def scrap(at, x, y, size, font, paper_, rot, **kw): return dict(k='scrap', at=at, x=x, y=y, size=size, font=font, paper=paper_, rot=rot, **kw)
def instructivo(at, x, y, w, h, rot=2):
    """El instructivo: una hoja en blanco con su título (así lo pidió el creador)."""
    s = round(w * 0.17)
    return paper(at, x, y, w, h, [L('Instructivo', at, round(w * 0.5 - s * 2.13), round(h * 0.08), s), BAR(at, round(w * 0.14), round(h * 0.08 + s * 1.35), round(w * 0.72), 7, color='#e65b25')], paper='#ffffff', rot=rot, enter='drop')

def ficha(at, x, y, w, h, titulo, lineas, rot=-3, paper_='aged'):
    """Ficha de archivo: etiqueta arriba, línea naranja y renglones escritos."""
    ls = [L(titulo, at, 40, 26, 34, color='#777777')]
    for i, (t, a, font, size) in enumerate(lineas):
        ls.append(L(t, a, 40, 92 + i * (size * 1.25 + 14), size, font))
    return paper(at, x, y, w, h, ls, paper=paper_, rot=rot, rule=74)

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
US_R = polys(GEO['features'], LOWER48)  # todos: si se filtran los de pocos puntos, faltan estados y queda un hueco
US_F = proyecta(US_R, (90, 170, 1240, 930))
US_PTS = semitono(US_R, US_F, 24)
FL_R = polys(GEO['features'], ['Florida']); FL_F = proyecta(FL_R, (1180, 130, 1800, 960))
FL_PTS = semitono(FL_R, FL_F, 15)
CA_R = polys(GEO['features'], ['California']); CA_F = proyecta(CA_R, (170, 330, 560, 800))
VA_R = polys(GEO['features'], ['Virginia']); VA_F = proyecta(VA_R, (1000, 130, 1830, 560))
MX_R = polys(MEX['features']); MX_F = proyecta(MX_R, (90, 180, 850, 800))
CHIAPAS = MX_F(-92.6, 16.7)
PA = US_F(-77.2, 40.9)  # un punto en el noreste (allá se juega el Powerball igual que en todo el país)

# ── fondos: textura por escena (nunca la misma dos seguidas); claro = el texto va en negro ──
TEXKEY = {'papel negro': 'papel_negro', 'papel negro arrugado': 'papel_negro_arrugado', 'fotocopia': 'fotocopia', 'tinta': 'tinta', 'periódico': 'periodico',
          'papel verde': 'papel_verde', 'fieltro verde': 'fieltro_verde', 'pizarrón verde': 'pizarron_verde', 'cartón': 'carton', 'papel envejecido': 'papel_envejecido'}
NTEX = {'papel_negro': 4, 'papel_negro_arrugado': 4, 'fotocopia': 4, 'tinta': 4, 'periodico': 4, 'papel_verde': 4, 'fieltro_verde': 2, 'pizarron_verde': 4, 'carton': 3, 'papel_envejecido': 3}
LIGHT = {'carton', 'papel_envejecido'}
VIDEO_BG = {8: ('008', 1, 0.55), 33: ('033', 2, 0.6), 37: ('037', 1, 0.6), 61: ('061', 0.5, 0.6), 70: ('061', 8, 0.6), 82: ('082', 2, 0.45)}
PINTURA_BG = {39: 'foto_n_privado', 46: 'pintura_046', 56: 'pintura_056', 78: 'pintura_046'}
TRANS = {5: ('fade', 1.2), 28: ('hoja', 0.6), 46: ('pagina', 0.7), 56: ('hoja', 0.6), 65: ('pagina', 0.7), 89: ('fade', 1.0)}

FONDO = {6: 'papel_verde_3', 30: 'papel_negro_1', 31: 'papel_verde_1', 49: 'pizarron_verde_3', 60: 'pizarron_verde_0', 69: 'papel_verde_1'}  # textura fija de una escena: lisa detrás de letras a mano y de fotos en blanco y negro

Y, O, W = 'yellow', 'orange', 'white'
S = {
 # ── 0 · Gancho ──
 1: dict(cam=[0.05, 0.7, 0.55], els=[
     ficha(0.05, 640, 330, 900, 380, 'FICHA · LOTERÍA', [('Pensilvania · 1988', '@pensilvania', 'hand', 124)]),
     cut(R('n_bolas'), '@hombre', 1490, 640, w=780, enter='drop', out='@lotería', exit='fade'),
     cut(BOLETO, '@lotería+0.1', 1480, 540, h=400, rot=8, enter='drop'),
     imp('$16 MILLONES', '@dieciséis', 170, 880, 180, hl=Y)]),
 2: dict(els=[
     paper(0.05, 960, 540, 1000, 900, [L('ESTADO DE CUENTA', 0.05, 70, 50, 66), BAR(0.1, 70, 150, 860, 6, color='#e65b25'),
            L('Fecha', 0.15, 70, 180, 34, color='#777777'), L('Concepto', 0.15, 290, 180, 34, color='#777777'), L('Cargo', 0.15, 800, 180, 34, color='#777777'),
            *[x for i in range(7) for x in (BAR(0.2 + i * 0.08, 70, 250 + i * 56, 130), BAR(0.24 + i * 0.08, 290, 250 + i * 56, 420 - (i % 3) * 90), BAR(0.28 + i * 0.08, 800, 250 + i * 56, 130 - (i % 2) * 40))],
            BAR(0.9, 70, 660, 860, 6, color='#111111'), L('Saldo disponible', 1.0, 70, 730, 58), L('$2.46', '@dos', 640, 695, 120, color='#c23f12')], paper='paper', rot=0, tape=False, float=False),
     circ('@cuarenta', 1222, 851, 205, 104, color=O, w=13)]),
 3: dict(els=[
     dict(k='crash', at=0.05, box=[230, 130, 1780, 900], zero=0.72, dur=2.6, ticks=[[0.06, '$16 M'], [0.39, '$8 M'], [0.72, '$0']],
          pts=[[0, 0.10], [0.09, 0.06], [0.18, 0.20], [0.27, 0.17], [0.37, 0.38], [0.46, 0.33], [0.57, 0.55], [0.66, 0.50], [0.78, 0.72], [0.96, 0.90]]),
     imp('-$1 MILLÓN', '@debe', 1780, 220, 160, align='right', color=O),
     cut(R('003'), '@pidieron', 520, 900, w=660, rot=-66, enter='slide-b'),
     cut(R('003'), '@prestado', 860, 940, w=660, rot=-74, enter='slide-b'),
     cut(R('003'), '@desconocidos', 1200, 920, w=660, rot=-62, enter='slide-b')]),
 4: dict(els=[
     cut(BUD, 0.05, 380, 690, h=780, enter='slide-l'),
     cut(R('003'), '@hermano', 890, 960, w=760, rot=-58, enter='slide-b'),
     cut(R('n_billetes'), '@hermano+0.2', 960, 610, h=440, rot=30, enter='drop', sobre=True),
     cut(R('n_sicario'), '@alguien', 1530, 620, h=920, enter='slide-r'),
     arrow('@matarlo', 1290, 330, 640, 330, color=O, bend=0.16, w=16)]),
 5: dict(cam=[0.04, 0.75, 0.5], els=[
     cut(BUD, 0.05, 1440, 640, h=880, enter='slide-r'),
     imp('William «Bud» Post', '@william', 150, 230, 112, sobre=True),
     serif('Ganar le tomó un segundo.', '@ganar', 130, 540, 76, 1010),
     serif('Perderlo, apenas un año.', '@perderlo', 130, 670, 76, 1010)]),
 6: dict(els=[
     cut(BUD, 0.05, 960, 700, h=760, enter='slide-l', moveAt='@mujer-0.6', move=[-630, 0], moveDur=0.7),
     photo(REAL('adams'), '@mujer', 960, 330, 640, 430, rot=-2),
     cut(BOLETO, '@dos', 850, 740, h=210, rot=-8, enter='drop'),
     cut(BOLETO, '@veces', 1060, 830, h=210, rot=7, enter='drop'),
     cut(R('006'), '@casa', 1550, 660, w=640, enter='tape', tape=True)]),
 7: dict(els=[
     photo(REAL('campbell_mesa'), 0.05, 1190, 480, 1120, 720, rot=1),
     photo(REAL('campbell_cheque'), '@disfrazado', 500, 700, 760, 400, rot=-5, enter='drop')]),
 8: dict(els=[
     pers('008', 0.05, 960, 545, 980, len=6),
     stamp('¡PREMIO MAYOR!', '@ganar', 360, 520, color=Y, rot=-8, size=82),
     counter('@melate', 1540, 520, size=58)]),
 9: dict(els=[
     pers('009_1', 0.05, 960, 760, 640, out='@compras', exit='fade'),
     pers('009_2', '@compras', 960, 760, 640, enter='none'),
     cut(R('n_renuncia'), '@renuncias', 345, 690, h=780, enter='slide-l'),
     photo(FO('foto_n_llaves'), '@casa-0.2', 1540, 480, 640, 620, rot=3, pos='30% 50%')]),
 10: dict(els=[
     cut(BOLETO, 0.05, 520, 540, h=380, rot=-8, enter='drop'),
     instructivo('@instructivo-0.5', 1310, 540, 640, 860, rot=3)]),
 11: dict(els=[
     cut(R('n_bolas'), 0.05, 450, 330, w=960, enter='slide-l'),
     cut(R('003'), '@difícil', 1500, 890, w=900, rot=4, flip=True, enter='slide-r'),
     cut(R('n_billetes'), '@difícil+0.2', 1370, 540, h=560, rot=8, enter='drop', moveAt='@vaya', move=[420, -980], moveDur=1.5, sobre=True),
     cut(R('n_dolar'), '@dinero', 1160, 690, w=360, rot=-14, enter='drop', moveAt='@vaya-0.3', move=[-260, -1000], moveDur=1.7, sobre=True),
     cut(R('n_dolar'), '@dinero+0.2', 1590, 700, w=340, rot=20, enter='drop', moveAt='@vaya+0.2', move=[260, -1050], moveDur=1.5, sobre=True)]),
 # ── 1 · Lo que nadie te dice del premio ──
 12: dict(els=[
     cut(R('n_bolas'), 0.05, 960, 440, w=1240, out='@le', exit='fade'),
     xm('@falta', 960, 540, 600, out='@le', w=40),
     cut(R('n_tio'), '@pasa', 520, 610, h=960, enter='slide-l'),
     cut(R('036_a'), '@hereda', 1290, 330, w=1080, enter='tape'),
     cut(R('n_pesos'), '@tío', 1475, 800, w=890, enter='slide-r')]),
 13: dict(els=[
     photo(FO('foto_013'), 0.05, 960, 540, 1400, 900, rot=-1, copy=True),
     line('@carretera', [[-80, 40], [650, 400], [1000, 540], [2000, 1100]], color='#2d2d2d', w=84, dur=1.0, float=False),
     line('@carretera+0.15', [[-80, 40], [650, 400], [1000, 540], [2000, 1100]], color=Y, w=8, dur=1.0, float=False),
     cut(R('n_billetes'), '@justo', 640, 720, h=620, rot=30, enter='drop', sobre=True)]),
 14: dict(els=[
     cut(R('n_bolas'), 0.05, 960, 470, w=1300, out='@pegarle', exit='fade'),
     dict(k='dots', at='@pegarle', area=[180, 110, 1740, 740], n=520, r=8, dur=1.4, one=dict(at='@oportunidad', x=1320, y=330)),
     circ('@treinta', 1320, 330, 60, 56, color=Y),
     imp('1 entre 32 millones', '@treinta', 960, 910, 140, align='center', acc=['32'])]),
 15: dict(els=[
     dict(k='calendar', at=0.05, x=960, y=540, cols=7, rows=4, cw=170, ch=150, out='@tardarías', exit='fade', marks=[dict(i=w * 7 + d, at=f'@tres+{(w * 3 + j) * 0.09:.2f}', src=BOLETO) for w in range(4) for j, d in enumerate((0, 2, 4))]),
     line('@tardarías', [[1800, 540], [120, 540]], color=W, w=8, dur=2.4),
     *[line(f'@tardarías+{0.25 + i * 0.22:.2f}', [[1720 - i * 170, 515], [1720 - i * 170, 565]], color=W, w=6) for i in range(10)],
     note('Hoy', '@tardarías+0.2', 1690, 470, 70, align='center'),
     cut(R('015_a'), '@tardarías+0.15', 1240, 760, h=340, enter='pop'),
     photo(FO('recorte_015_b'), '@promedio', 600, 790, 520, 340, rot=3, torn=True, enter='drop'),
     imp('200 mil años', '@doscientos', 960, 250, 200, align='center', color=Y)]),
 16: dict(els=[
     path(0.05, contorno(US_R, US_F, 3), color='#111111', w=3, dur=0.9, fill='#3a5f8a', fillOp=0.95),
     dict(k='dots', at=1.0, pts=US_PTS, r=6, dur=1.6, fill='#ffffff', one=dict(at='@oportunidad', x=round(PA[0]), y=round(PA[1]))),
     cut(R('n_bolas'), '@powerball', 1590, 830, w=560, enter='slide-r'),
     imp('1 entre casi 300 millones', '@una', 1300, 330, 128, maxW=560, lh=1.1, acc=['300', 'millones'])]),
 17: dict(els=[
     pers('017', 0.05, 960, 560, 940),
     cut(R('n_billetes'), '@tocó', 380, 520, h=760, rot=-6, enter='drop'),
     cut(R('n_billetes'), '@tocó+0.25', 1540, 520, h=760, rot=10, enter='drop', flip=True)]),
 18: dict(cam=[0.05, 0.5, 0.5], els=[
     paper(0.05, 960, 540, 1300, 520, [L('EXPEDIENTE · PSICOLOGÍA', 0.05, 60, 36, 48, color='#777777'),
           *[BAR(0.5 + i * 0.35, 60, 150 + i * 44, 1160 - (i % 3) * 160, 16) for i in range(3)],
           L('Síndrome de la riqueza repentina', '@síndrome', 60, 300, 82, maxW=1220)], paper='aged', rot=-3, rule=108)]),
 19: dict(els=[
     photo(FO('foto_019'), 0.1, 1270, 480, 1060, 700, rot=2, out='@hicieron-0.2', exit='r'),
     cut(R('n_socios'), '@hicieron', 1270, 760, w=1000, enter='slide-r'),
     cut(R('n_billetes'), '@millonarios', 1270, 270, h=460, rot=66, enter='drop'),
     path('@california', contorno(CA_R, CA_F), color=W, w=5, dur=1.2),
     note('California, finales de los 90', '@noventa', 100, 900, 84, maxW=560)]),
 20: dict(els=[
     pers('020', 0.05, 620, 560, 940, len=8),
     cut(R('049'), '@ansiedad', 1540, 300, w=900, rot=-8, enter='slide-r', out='@desconfianza', exit='r'),
     cut(R('049'), '@ansiedad+0.7', 1560, 700, w=900, rot=6, enter='slide-r', out='@desconfianza', exit='r'),
     cut(R('n_chisme'), '@desconfianza', 1400, 590, h=980, enter='slide-b')]),
 21: dict(els=[
     cut(R('n_pesos'), 0.05, 1410, 735, w=1020, enter='slide-r'),
     imp('CULPA', '@culpa', 160, 330, 240, color=O),
     cut(R('021'), '@impostor', 1440, 640, h=560, enter='drop', sobre=True),
     imp('$150,000,000', '@ceros', 160, 760, 120, color=Y)]),
 22: dict(els=[
     paper(0.05, 900, 400, 1560, 600, [BAR(0.05, 40, 40, 1480, 44, color='#111111'), L('7 de cada 10 ganadores quiebran', '@siete', 40, 125, 150, maxW=1460),
            *[BAR(0.5 + i * 0.05, 40 + (i % 3) * 500, 490 + (i // 3) * 28, 460, 12) for i in range(6)]], paper='#e6dfcf', rot=-2, torn=True),
     stamp('MITO', '@mito', 1420, 790, rot=-8, size=220, sobre=True)]),
 23: dict(els=[
     photo(FO('foto_n_quema'), 0.05, 960, 540, 1240, 760, rot=-1, out='@estudio', exit='fade'),
     path('@estudio', contorno(FL_R, FL_F), color='#111111', w=4, dur=0.9, fill='#3a5f8a', fillOp=0.95),
     dict(k='dots', at='@siguió', pts=FL_PTS, r=5, dur=1.8, fill='#f6d208'),
     cut(R('n_socios'), '@siguió', 640, 740, w=980, enter='slide-l'),
     imp('35 mil ganadores', '@treinta', 130, 240, 128)]),
 24: dict(els=[
     dict(k='chart', at=0.05, axis=[760, 180, 1800, 880], series=[
         dict(pts=[[780, 300], [1000, 480], [1270, 830]], at=0.3, color='#bdbdbd', dur=1.2, label='Premios chicos', size=76, tx=795, ty=770),
         dict(pts=[[780, 240], [1150, 285], [1480, 450], [1750, 830]], color=Y, at='@grandes', dur=2.0, label='Premios grandes', size=76, tx=1330, ty=270)]),
     imp('BANCARROTA', '@bancarrota', 110, 400, 118, color=O),
     note('Solo la retrasaron', '@retrasaron', 110, 600, 92)]),
 25: dict(els=[
     photo(FO('foto_025'), 0.05, 960, 440, 1500, 760, rot=1, torn=True, out='@siguieron', exit='fade'),
     cut(R('n_socios'), '@siguieron', 960, 690, w=1240, enter='slide-b', out='@premios', exit='fade'),
     imp('+10 AÑOS', '@durante', 960, 200, 170, align='center', color=Y, out='@premios', exit='fade'),
     photo(FO('foto_n_llaves'), '@premios', 960, 440, 1080, 760, rot=-2),
     note('Más contentos', '@contentos', 960, 955, 130, align='center')]),
 26: dict(els=[
     pers('017', 0.05, 520, 580, 880),
     cut(R('n_billetes'), 0.4, 1380, 540, h=860, rot=6, enter='drop', out='@caigas', exit='fade'),
     cut(R('n_ratonera'), '@caigas', 1360, 560, h=900, enter='drop')]),
 27: dict(els=[
     counter(0.1, 960, 440, size=170),
     note('¿Qué tan rápido se van?', '@rápido', 960, 850, 110, align='center')]),
 # ── 2 · Trampa 1: la mesa de juego ──
 28: dict(els=[
     imp('TRAMPA 1: APOSTAR', 0.3, 1800, 170, 140, align='right', hl=Y, enter='wipe'),
     cut(R('028_a'), 0.7, 500, 660, h=700),
     cut(BOLETO, '@gana', 1360, 690, h=420, rot=6, enter='drop', out='@casino', exit='fade'),
     cut(R('028_b'), '@casino', 1360, 720, w=760, rot=-6)]),
 29: dict(els=[
     dict(k='calendar', at=0.1, x=1220, y=470, cols=7, rows=4, cw=160, ch=160, marks=[dict(i=7 * k, at=f'@boletos+{0.2 + k * 0.4:.2f}', src=BOLETO) for k in range(4)]),
     note('Cada semana', '@semana', 110, 950, 130)]),
 30: dict(els=[
     cut(BOLETO, 0.1, 520, 520, h=320, rot=-4, out='@confirma', exit='fade'),
     cut(R('028_b'), '@confirma', 520, 540, w=420, enter='pop'),
     note('La suerte está de su lado', '@suerte', 980, 560, 130, maxW=760)]),
 31: dict(els=[
     photo(REAL('adams'), 0.05, 1290, 520, 1040, 700, rot=2),
     imp('Evelyn Adams', '@evelyn', 130, 330, 104),
     imp('1985', '@1985', 130, 640, 260, color=Y)]),
 32: dict(els=[
     cut(BOLETO, 0.05, 1330, 400, h=360, rot=-6, enter='none'),
     cut(BOLETO, '@volvió', 1410, 600, h=360, rot=9),
     stamp('OTRA VEZ', '@ganar', 1370, 940, color=Y, rot=-4, size=100),
     imp('1986', '@siguiente', 150, 270, 260, color=Y),
     imp('+5 millones de dólares', '@cinco', 150, 690, 130, maxW=760, lh=1.08)]),
 33: dict(els=[
     photo(V('033'), 0.1, 1180, 430, 1040, 585, rot=-2, off=3, out='@casa', exit='fade'),
     note('Malos negocios', '@malos', 90, 330, 96, color='orange', out='@años-0.15'),
     note('Años después…', '@años', 90, 330, 96),
     cut(R('006'), '@casa', 1180, 760, h=360, enter='tape', tape=True)]),
 34: dict(cam=[0.04, 0.3, 0.5], els=[
     cut(R('034'), 0.1, 1420, 560, h=880, enter='fade'),
     serif('La suerte le tocó la puerta dos veces.', '@suerte', 130, 500, 124, 920)]),
 35: dict(els=[
     cut(R('028_a'), 0.1, 470, 540, h=520, grow='@tiene#2', growTo=2.1, growDur=1.6),
     imp('NO TIENE TECHO', '@techo', 1800, 300, 140, align='right')]),
 36: dict(els=[
     cut(R('036_a'), 0.05, 560, 400, w=940),
     note('Trámites', '@trámites-0.2', 420, 800, 120, paper='postit', rot=-5),
     cut(R('036_b'), '@coche', 1400, 700, w=760),
     note('Se revende', '@volver-0.1', 1300, 250, 120, paper='postit', rot=4)]),
 37: dict(els=[
     photo(V('037'), 0.1, 960, 540, 1360, 800, rot=1, off=1, out='@casino', exit='fade'),
     photo(FO('foto_n_crupier'), '@casino-0.1', 960, 540, 1480, 900, rot=-1, pos='50% 40%'),
     circ('@pedacito', 1345, 485, 175, 150, w=14)]),
 38: dict(els=[
     cut(R('028_a'), 0.05, 1480, 420, h=620, enter='drop'),
     note('Medio millón por mano', '@medio', 140, 260, 100, color=W),
     note('× 50 manos por hora', '@mano+0.3', 140, 420, 84, color='#cfd8cf'),
     imp('+2 millones de pesos cada hora', '@dos', 140, 780, 120, maxW=1100, lh=1.08),
     und('@hora', 140, 930, 600, 930)]),
 39: dict(els=[
     stamp('SIN LÍMITE', '@límite', 1330, 420, color=Y, size=170)]),
 40: dict(els=[counter(0.1, 960, 520, to=0, size=170, delay=0.4, dur=2.8, hot=True)]),
 41: dict(els=[
     cut(R('n_bolas'), 0.05, 960, 520, w=1100, out='@uno', exit='fade'),
     *[scrap('@nadie+%.2f' % (i * 0.28), x, y, s, f, p, r, out='@uno') for i, (x, y, s, f, p, r) in enumerate([(300, 260, 230, 'serif', 'aged', -9), (1640, 250, 260, 'anton', 'postit', 8), (330, 830, 250, 'hand', 'orange', 6), (1610, 830, 210, 'serif', 'white', -7)])],
     photo(REAL('mandel'), '@uno', 960, 440, 1180, 780, rot=1),
     imp('Stefan Mandel', '@stefan', 960, 955, 150, align='center', hl=Y)]),
 42: dict(els=[
     photo(REAL('mandel_periodico'), 0.05, 440, 380, 680, 500, rot=-2),
     cut(R('083'), '@hizo', 440, 850, h=380, rot=-5, enter='slide-b'),
     dict(k='combos', at='@hizo', area=[880, 80, 1820, 1000], cols=2, rows=9, dur=4.2, win=dict(i=9, at='@ganas'))]),
 43: dict(els=[
     path(0.05, contorno(VA_R, VA_F), color='#111111', w=4, dur=0.9, fill='#3a5f8a', fillOp=0.95),
     imp('1992', '@1992', 130, 140, 190, color=Y),
     cut(R('n_socios'), '@juntó', 510, 500, w=860, enter='slide-l'),
     cut(R('043_b'), '@imprimió', 290, 890, h=340, rot=0, enter='slide-b'),
     *[cut(BOLETA(i), f'@millones+{i * 0.13:.2f}', 510 + i * 62, 900 - (i % 2) * 14, h=290, rot=-12 + i * 5, enter='slide-l') for i in range(6)],
     *[cut(BOLETA(i), f'@mandó+{i * 0.22:.2f}', x, y, h=150, rot=r, enter='drop', sobre=True) for i, (x, y, r) in enumerate([(1330, 440, -8), (1480, 330, 6), (1610, 420, -5), (1200, 480, 9), (1690, 300, 4), (1500, 470, -10), (1760, 470, 7)])],
     cut(R('n_billetes'), '@llevó', 1090, 800, h=460, rot=10, enter='drop'),
     imp('$27 millones de dólares', '@veintisiete', 1240, 800, 128, maxW=640, lh=1.1, color=Y)]),
 44: dict(els=[
     photo(REAL('mandel'), 0.05, 470, 400, 740, 540, rot=-2),
     *[cut(BOLETA(i), f'@catorce+{i * 0.12:.2f}', 1000 + i * 54, 170 + i * 34, h=250, rot=(i % 3 - 1) * 9) for i in range(14)],
     imp('14 veces', '@catorce', 130, 850, 170),
     stamp('REGLAS NUEVAS', '@reglas', 1240, 900, size=130, rot=-5)]),
 45: dict(els=[pers('045', 0.05, 960, 560, 960)]),
 # ── 3 · Trampa 2: la fila ──
 46: dict(els=[imp('TRAMPA 2: LA FILA', 0.5, 1800, 170, 130, align='right', hl=Y, enter='wipe')]),
 47: dict(els=[
     pers('047', 0.05, 330, 620, 920),
     cut(R('047_a'), '@compadre', 930, 740, h=680, enter='slide-b'),
     cut(R('047_b'), '@tía', 1690, 260, h=430, enter='drop'),
     cut(R('n_tia'), '@tía+0.15', 1480, 740, h=680, enter='slide-b')]),
 48: dict(els=[
     cut(R('034'), 0.05, 1600, 540, h=1000, enter='none', outline=False),
     cut(R('048'), '@atrás', 1200, 580, h=920, enter='slide-r'),
     cut(R('076'), '@pacientes', 800, 580, h=920, enter='slide-r'),
     cut(R('048'), '@abogados', 380, 580, h=920, enter='slide-r', flip=True)]),
 49: dict(els=[
     cut(R('n_diana'), 0.05, 1250, 540, h=940, enter='pop'),
     cut(R('049'), '@blanco', 440, 330, w=800, rot=12, flip=True, enter='slide-l'),
     cut(R('049'), '@demandarte', 440, 640, w=800, rot=-6, flip=True, enter='slide-l'),
     note('Tus ex', '@empezando+0.3', 250, 900, 150, color=O)]),
 50: dict(els=[
     cut(BUD, 0.05, 960, 640, h=880, enter='slide-r', moveAt='@los', move=[480, 0], moveDur=0.7),
     cut(R('n_dolar'), '@dos', 560, 330, w=720, rot=-6, enter='drop'),
     cut(R('n_dolar'), '@dólares', 680, 620, w=720, rot=7, enter='drop'),
     cut(R('n_ratonera'), '@trampa', 560, 610, h=820, enter='drop', sobre=True)]),
 51: dict(els=[
     cut(R('051'), 0.3, 1430, 540, h=430, enter='drop'),
     paper('@demandó', 480, 290, 780, 270, [L('1.', '@demandó', 50, 52, 130, 'anton', color='#c23f12'), L('Una demanda', '@demandó', 190, 64, 116, 'hand')], paper='postit', rot=-3),
     paper('@familiares', 500, 750, 820, 380, [L('2.', '@familiares', 50, 60, 130, 'anton', color='#c23f12'), L('Negocios que tronaron', '@negocios-0.3', 190, 72, 116, 'hand', maxW=600, lh=1)], paper='kraft', rot=2)]),
 52: dict(els=[
     cut(R('003'), 0.05, 470, 850, w=860, rot=-4, enter='slide-l'),
     cut(R('004'), '@contrató', 640, 650, w=560, rot=-6, enter='drop', sobre=True),
     cut(R('n_billetes'), '@contrató+0.4', 640, 420, h=480, rot=30, enter='drop', sobre=True),
     cut(R('n_sicario'), '@asesino', 1450, 610, h=940, enter='slide-r')]),
 53: dict(els=[
     cut(R('n_sicario'), 0.05, 960, 610, h=940, enter='none', out='@bud', exit='fade'),
     xm('@falló', 960, 560, 620, w=30, out='@bud'),
     cut(BUD, '@bud', 430, 640, h=880, enter='slide-l'),
     chk('@salvó', 780, 220, 180, w=26),
     photo(FO('foto_n_quema'), '@su', 1420, 560, 880, 760, rot=2, pos='45% 50%')]),
 54: dict(els=[
     pers('054', 0.05, 330, 580, 900),
     photo(FO('foto_n_honorarios'), '@puedes-0.2', 1210, 420, 1240, 720, rot=1, pos='50% 60%'),
     imp('$2,500 dólares la hora', '@dos', 1210, 950, 130, align='center', color=Y)]),
 55: dict(els=[
     cut(R('043_a'), 0.05, 330, 700, h=600, enter='slide-b'),
     cut(R('048'), '@abogados', 1620, 560, h=880, enter='slide-r'),
     dict(k='bars', at=0.05, x=690, base=890, bw=240, gap=130, bars=[
         dict(h=250, color='#bdbdbd', label='Te pedían', at='@pleito', size=70), dict(h=690, color=O, label='Abogados', at='@pagando', size=70, dur=1.8)])]),
 # ── 4 · Trampa 3: presumir ──
 56: dict(els=[imp('TRAMPA 3: PRESUMIR', 0.5, 140, 930, 130, hl=Y, enter='wipe'),
     cut(R('n_billetes'), '@gastarlo', 1440, 250, h=640, rot=66, enter='drop')]),
 57: dict(els=[
     cut(R('n_billetes'), 0.1, 960, 540, h=860, rot=66, enter='none', out='@compras', exit='fade'),
     cut(R('036_a'), '@compras', 580, 680, w=960, enter='slide-l'),
     arrow('@sube', 640, 430, 720, 150, color=O, bend=0.1),
     cut(R('036_b'), '@coche-0.3', 1490, 720, w=720, enter='slide-r'),
     arrow('@vale', 1640, 440, 1720, 150, color=O, bend=-0.1),
     note('Vale más', '@vale', 1180, 300, 130)]),
 58: dict(els=[
     cut(R('n_moneda'), 0.05, 520, 560, h=460, enter='pop'),
     cut(R('n_moneda2'), '@atrae+0.2', 210, 300, h=270, enter='slide-l'),
     cut(R('n_moneda2'), '@atrae+0.4', 840, 840, h=300, rot=20, enter='slide-b'),
     cut(R('n_moneda2'), '@atrae+0.6', 220, 850, h=250, rot=-25, enter='slide-b'),
     note('El dinero atrae más dinero', '@atrae', 1000, 280, 90, maxW=880),
     stamp('POBRECITOS', '@pobrecitos', 1440, 680, rot=-8, size=140)]),
 59: dict(els=[
     cut(R('n_billetes'), 0.05, 960, 540, h=900, rot=6, enter='drop', moveAt='@acaba-0.4', move=[700, -1300], moveDur=1.2, out='@las+0.6'),
     cut(R('059_a'), '@fiestas', 480, 540, h=860, out='@sobre', exit='fade'),
     cut(R('n_regalo'), '@regalos', 1220, 580, h=760, out='@sobre', exit='fade'),
     cut(R('059_b'), '@presumir', 1290, 440, w=1160, enter='pop', outline=False),
     imp('PRESUMIR', '@presumir', 140, 930, 170, hl=Y)]),
 60: dict(els=[
     photo(REAL('jack'), 0.05, 410, 540, 580, 830, rot=-2),
     imp('Jack Whittaker', 0.3, 780, 200, 120),
     imp('+300 millones de dólares', '@trescientos', 780, 480, 130, maxW=740, lh=1.1, color=Y),
     cut(R('n_arbol'), '@navidad', 1660, 590, h=850, enter='slide-b'),
     imp('2002', '@2002', 780, 820, 220)]),
 61: dict(els=[
     photo(V('061'), 0.05, 1220, 470, 1160, 660, rot=-1, off=1),
     photo(REAL('jack'), 0.3, 360, 560, 480, 680, rot=-4, enter='drop'),
     cut(R('n_billetes'), '@efectivo', 1500, 760, h=560, rot=40, enter='drop', sobre=True)]),
 62: dict(els=[
     photo(FO('foto_n_patrulla'), 0.05, 1270, 440, 1100, 720, rot=1),
     cut(R('062'), '@maletín', 1330, 800, w=600, enter='drop', sobre=True),
     imp('Medio millón de dólares', '@medio', 130, 420, 120, color=Y, maxW=560, lh=1.1)]),
 63: dict(els=[
     photo(REAL('jack'), 0.05, 960, 500, 560, 780, rot=1),
     cut(R('n_sicario'), '@robos', 330, 660, h=840, enter='slide-l'),
     cut(R('051'), '@demandas', 1570, 320, w=610, enter='slide-r', flip=True),
     photo(FO('foto_n_patrulla'), '@tragedias', 1560, 800, 620, 400, rot=4, enter='drop')]),
 64: dict(cam=[0.04, 0.3, 0.5], els=[
     cut(BOLETO, 0.1, 1360, 540, h=420, rot=3, half='l', splitAt='@roto', enter='none'),
     cut(BOLETO, 0.1, 1360, 540, h=420, rot=3, half='r', splitAt='@roto', enter='none'),
     serif('«Ojalá hubiéramos roto ese boleto»', '@ojalá', 120, 540, 112, 780)]),
 65: dict(els=[
     cut(R('n_billetes'), 0.05, 440, 540, h=900, rot=-8, enter='slide-b'),
     cut(R('n_dolar'), '@escapa', 760, 300, w=460, rot=-12, enter='drop'),
     instructivo('@ahora', 1330, 540, 680, 900, rot=2)]),
 66: dict(els=[
     stamp('AVISO', '@aviso', 480, 300, size=200),
     cut(BOLETO, '@melate', 1310, 500, h=330, rot=-8, enter='drop', sobre=True),
     note('Mi comisión es voluntaria', '@comisión', 130, 680, 130, maxW=800),
     cut(R('003'), '@y', 1430, 760, w=1100, rot=6, flip=True, enter='slide-r')]),
 # ── 5 · El instructivo ──
 67: dict(els=[
     imp('PASO 1: CIERRA LA BOCA', 0.1, 140, 520, 120, maxW=640, enter='wipe'),
     pers('067', 0.1, 1350, 600, 760, once=True, len=4)]),
 68: dict(els=[
     dict(k='phone', at=0.05, x=540, y=545, h=1000, wr=0.66, tz=1.45, rot=-3, title='Primos y tíos', sub='37 participantes', msgs=[
         dict(who='Primo Beto', msg='¿Es cierto lo del boleto?', at='@amigo'), dict(who='Tía Lety', msg='¡Mijo! ¿Ya comiste?', at='@mucho+0.3'),
         dict(who='Cuñado', msg='Te hablo en privado', at='@grupo'), dict(who='Vecina', msg='¿Quién me agrega?', at='@familia'), dict(who='Tío Chuy', msg='Oye, un favorcito…', at='@menos#2')]),
     cut(R('n_chisme'), '@grupo', 1330, 600, h=940, enter='slide-r')]),
 69: dict(els=[
     photo(REAL('castro'), 0.05, 1420, 520, 720, 830, rot=2),
     imp('Edwin Castro', 0.2, 130, 240, 140),
     imp('+2 mil millones de dólares', '@dos', 130, 540, 128, maxW=820, lh=1.1, color=Y),
     imp('2022', '@2022', 130, 850, 130)]),
 70: dict(els=[
     photo(REAL('castro_pesca'), 0.05, 440, 430, 560, 640, rot=-2, pos='56% 40%'),
     photo(V('061'), 0.3, 1270, 480, 1040, 620, rot=2, off=8),
     stamp('NOMBRE PÚBLICO', '@público', 960, 930, color=Y, rot=-3, size=120)]),
 71: dict(els=[
     path(0.05, contorno(MX_R, MX_F), color='#111111', w=4, dur=1.2, fill='#244a3a'),
     dict(k='dots', at='@chiapas', pts=[[round(CHIAPAS[0]), round(CHIAPAS[1])]], r=20, fill='#e65b25', dur=0.2),
     note('Chiapas, 2020', '@chiapas', 130, 890, 110),
     photo(REAL('avion'), '@historias', 1370, 430, 920, 560, rot=-2, out='@kínder', exit='fade'),
     photo(FO('foto_071'), '@kínder', 1370, 430, 920, 600, rot=2),
     imp('20 millones de pesos', '@veinte', 1810, 890, 110, align='right')]),
 72: dict(els=[
     photo(FO('foto_n_casa_oaxaca'), 0.05, 960, 540, 1400, 860, rot=1, out='@grupo', exit='fade'),
     photo(FO('foto_n_armados'), '@grupo-0.1', 960, 540, 1400, 860, rot=-1, enter='drop', out='@tuvieron', exit='fade'),
     photo(FO('foto_n_casa_oaxaca'), '@tuvieron-0.1', 1280, 520, 1080, 760, rot=1, enter='fade', pos='70% 50%'),
     photo(FO('foto_n_camino'), '@tuvieron+0.1', 400, 540, 560, 900, rot=-2, enter='drop'),
     cut(R('072'), '@casas', 1000, 860, h=380, enter='drop', sobre=True)]),
 73: dict(els=[
     photo(REAL('campbell_cheque'), 0.05, 1340, 520, 1060, 660, rot=2),
     photo(REAL('campbell_mesa'), 0.4, 400, 520, 640, 720, rot=-3, pos='38% 60%', enter='drop', out='@2019-0.1', exit='l'),
     note('Jamaica, 2019', '@2019', 110, 360, 124),
     imp('«A. Campbell»', '@campbell', 110, 620, 100)]),
 74: dict(els=[
     photo(REAL('campbell_mesa'), 0.05, 960, 540, 1360, 870, rot=-1, kb=0.5),
     circ('@máscara', 905, 490, 130, 165, w=14)]),
 75: dict(els=[
     cut(R('003'), 0.05, 640, 900, w=1400, rot=-3, enter='slide-l'),
     *[scrap(0.25 + i * 0.27, x, y, s, f, p, r) for i, (x, y, s, f, p, r) in enumerate([
         (960, 500, 320, 'serif', 'postit', -6), (570, 430, 230, 'anton', 'aged', 9), (1370, 460, 250, 'hand', 'orange', -10), (260, 300, 200, 'serif', 'white', 7), (1720, 300, 220, 'anton', 'postit', 11),
         (770, 150, 160, 'hand', 'kraft', -12), (1150, 150, 170, 'anton', 'white', 5), (300, 660, 190, 'hand', 'postit', -8), (1690, 660, 200, 'serif', 'aged', -5), (1440, 140, 140, 'serif', 'kraft', 13), (510, 140, 150, 'anton', 'orange', -4)])]]),
 76: dict(els=[
     imp('PASO 2: EXPERTOS', 0.1, 130, 480, 180, maxW=800, enter='wipe'),
     cut(R('048'), '@rodéate', 1180, 580, h=940, enter='slide-r'),
     cut(R('076'), '@asesor', 1610, 580, h=940, enter='slide-r')]),
 77: dict(els=[
     cut(R('047_a'), 0.05, 960, 680, h=800, enter='slide-b'),
     xm('@compadre', 960, 600, 560, w=28)]),
 78: dict(els=[
     cut(R('n_billetes'), '@cuidar', 330, 640, h=680, enter='drop'),
     note('Décadas de experiencia', '@décadas', 1800, 920, 84, align='right', paper='postit'),
     arrow('@décadas+0.5', 1350, 840, 980, 560)]),
 79: dict(els=[
     imp('PASO 3: FIDEICOMISO', 0.1, 1800, 160, 130, align='right', enter='wipe'),
     cut(R('n_billetes'), 0.2, 660, 660, h=860, rot=66, enter='pop', out='@funciona', exit='fade'),
     cut(R('079'), '@funciona', 700, 640, h=720, enter='pop'),
     cut(R('n_billetes'), '@legal', 560, 770, h=400, rot=66, enter='pop', sobre=True),
     note('Tu nombre', '@nombre', 400, 480, 120, paper='postit', rot=-6, out='@nombre#2', exit='r', sobre=True)]),
 80: dict(els=[
     cut(R('079'), 0.05, 1330, 560, h=740, enter='none'),
     cut(R('051'), '@demandarte', 420, 460, h=340, enter='slide-l', out='@trabajo', exit='l'),
     note('Así lo hacen las familias ricas', '@familias', 130, 560, 110, maxW=620)]),
 81: dict(els=[
     imp('PASO 4: PONLO A TRABAJAR', 0.05, 960, 180, 130, align='center', enter='wipe'),
     cut(R('081'), 0.3, 1080, 800, w=1080, enter='slide-b'),
     cut(R('n_billetes'), '@dinero', 1050, 660, h=760, rot=66, enter='drop', grow='@encoge', growTo=0.45, sobre=True),
     note('Inflación', '@inflación', 130, 560, 130, color=O)]),
 82: dict(els=[
     cut(R('084'), 0.05, 960, 540, h=860, out='@emociona', exit='fade'),
     cut(R('028_a'), '@emociona', 600, 560, h=760),
     cut(R('007'), '@casino', 600, 560, w=600, enter='drop', sobre=True),
     note('El casino disfrazado', '@casino', 1010, 560, 120)]),
 83: dict(els=[
     imp('PÁGATE UN SUELDO', 0.1, 1800, 200, 120, align='right', enter='wipe'),
     cut(R('083'), 0.2, 480, 600, h=760),
     cut(R('n_billetes'), '@sueldo', 1380, 650, h=760, rot=66, enter='drop', grow='@gastar', growTo=0.5, out='@dos', exit='fade'),
     note('Del 2 al 5 % al año', '@dos', 940, 560, 136, color=W),
     und('@ciento', 940, 650, 1760, 655)]),
 84: dict(els=[
     cut(R('084'), 0.05, 480, 580, h=900, grow=0.05, growFrom=0.75, growTo=1.0, growDur=2.4),
     note('Lo demás sigue creciendo', '@demás', 960, 480, 130, maxW=760, dur=0.6)]),
 85: dict(els=[
     pers('085', 0.1, 1380, 600, 860),
     imp('De 250 mil a 600 mil al mes', '@doscientos', 130, 330, 140, maxW=900, lh=1.08),
     note('Para siempre', '@siempre', 130, 760, 150, color=Y)]),
 86: dict(els=[
     imp('PASO 6: DÓNDE VIVIR', 0.1, 1800, 170, 110, align='right', enter='wipe'),
     cut(R('086'), 0.2, 440, 570, h=860, spin=3),
     cut(R('036_a'), '@vivir-0.3', 1300, 600, w=1000, enter='slide-r', out='@mónaco', exit='fade'),
     photo(FO('foto_086'), '@mónaco', 1300, 630, 1040, 660, rot=2)]),
 87: dict(els=[
     dict(k='calendar', at=0.05, x=1320, y=540, cols=7, rows=5, cw=130, ch=130, marks=[dict(i=i, at=f'@seis+{i * 0.07:.2f}') for i in range(26)]),
     note('6 meses y 1 día', '@seis', 110, 540, 120)]),
 88: dict(els=[
     cut(R('086'), 0.05, 560, 560, h=900, spin=3),
     cut(R('072'), '@mudarte', 900, 760, h=560, enter='drop', sobre=True),
     cut(R('048'), '@regresa', 1380, 580, h=920, enter='slide-r'),
     cut(R('076'), '@regresa+0.2', 1670, 580, h=920, enter='slide-r'),
     note('Paso 2', '@paso', 880, 180, 110, paper='postit', rot=-6)]),
 # ── 6 · Cierre ──
 89: dict(els=[
     cut(R('n_uno'), 0.05, 480, 540, h=960, enter='slide-b'),
     note('El verdadero paso', '@verdadero', 880, 270, 110),
     imp('TENER EL MILLÓN', '@tener', 880, 500, 145),
     cut(BOLETA(1), '@no#2', 1330, 830, h=400, rot=-5, enter='slide-b'),
     xm('@lotería', 1330, 830, 330, w=30)]),
 90: dict(els=[
     photo(REAL('jobs'), 0.05, 1430, 540, 660, 920, rot=2),
     cut('rico8/reales/apple.png', '@apple', 560, 300, h=380, enter='pop', outline=False, out='@apple+2.6', exit='fade'),
     imp('La empresa más valiosa', '@valiosa', 130, 720, 88),
     strike('@vino-0.2', 110, 728, 990, 718, w=18)]),
 91: dict(els=[
     cut(R('091_a'), 0.05, 480, 620, h=800, rot=-4, enter='drop', out='@llamaba', exit='fade'),
     cut(R('091_b'), '@chiquito', 960, 740, h=560, out='@llamaba', exit='fade'),
     imp('1986', '@1986', 1780, 270, 220, align='right', hl=Y, out='@llamaba'),
     imp('$10 millones de dólares', '@diez', 1800, 640, 130, align='right', maxW=620, lh=1.1, out='@llamaba'),
     photo(REAL('luxo'), '@llamaba', 960, 540, 1300, 900, rot=1)]),
 92: dict(els=[
     photo(REAL('jobs'), 0.05, 400, 540, 600, 850, rot=-2),
     cut('rico8/reales/disney.png', '@vendió', 1290, 500, w=1000, enter='pop', outline=False, out='@valer', exit='fade'),
     dict(k='bars', at='@valer', x=1010, base=900, bw=290, gap=170, bars=[
         dict(h=350, color='#bdbdbd', label='Las de Apple', at='@valer', size=70), dict(h=700, color=Y, label='Las de Disney', at='@valer+0.2', size=70)]),
     imp('EL DOBLE', '@doble', 790, 330, 170),
     cut('rico8/reales/apple.png', '@apple', 1155, 725, h=190, enter='pop', outline=False, sobre=True)]),
 93: dict(els=[
     cut(R('093'), 0.05, 420, 850, h=280, enter='drop'),
     cut(R('093'), '@herencia', 900, 690, h=340, enter='drop'),
     cut(R('093'), '@construyendo', 1450, 610, h=460, enter='drop'),
     cut(R('084'), '@construyendo+0.6', 1450, 230, h=360, enter='drop', sobre=True),
     note('Algo que se construye', '@algo', 130, 300, 110)]),
 94: dict(els=[
     cut(BUD, 0.05, 430, 640, h=880, enter='slide-l'),
     cut(R('n_billetes'), '@bud', 1290, 540, h=860, rot=8, enter='drop', moveAt='@perderlo', move=[650, -1300], moveDur=1.4, out='@dijo'),
     paper('@frase', 1320, 530, 1060, 660, [L('BUD POST, AÑOS DESPUÉS', '@frase+0.3', 70, 50, 50, color='#cfcfcf')], paper='#141414', rot=-1, torn=True, float=False),
     serif('«Era más feliz cuando estaba quebrado»', '@era', 865, 570, 126, 940, color=W, acc=['feliz', 'quebrado»'], sobre=True)]),
 95: dict(els=[
     cut(BUD, 0.05, 400, 660, h=840, enter='slide-l'),
     cut(R('n_billetes'), '@sobrara', 1260, 540, h=860, rot=8, enter='drop', out='@faltó', exit='fade'),
     instructivo('@faltó+0.2', 1040, 520, 540, 740, rot=-3),
     pers('095', '@tú', 1550, 570, 940)]),
 96: dict(els=[
     cut(R('096'), 0.05, 1480, 420, h=620, enter='none', moveAt='@conservarlos-0.8', move=[0, 1100], moveDur=1.1),
     cut(R('n_billetes'), '@millones', 640, 520, h=780, rot=-8, enter='drop', out='@conservarlos', exit='fade'),
     cut(R('n_sol'), '@conservarlos', 560, 1520, w=1300, enter='none', moveAt='@conservarlos', move=[0, -800], moveDur=2.2, outline=False, float=False),
     serif('Conservarlos se hace a la luz del día.', '@conservarlos', 1230, 470, 102, 640)]),
 97: dict(els=[
     pers('097', 0.1, 520, 580, 880, len=8),
     note('¿A quién se lo contarías primero?', '@quién', 1000, 480, 130, maxW=820)]),
 98: dict(els=[
     note('No te deja en bancarrota', '@bancarrota', 960, 250, 130, align='center'),
     doodle('button', '@suscribirte', 960, 640, 960, color=W, fill='#e65b25', label='SUSCRÍBETE', labelSize=36, float=False),
     chk('@chiquitas', 1560, 520, 200, w=24)]),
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
            if e['k'] == 'phone':
                for mg in e['msgs']: mg['at'] = when(mg['at'], 'mensaje')
            if e['k'] == 'combos' and 'win' in e: e['win']['at'] = when(e['win']['at'], 'ganador')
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
            fijo = FONDO.get(n); tex = fijo.rsplit('_', 1)[0] if fijo else tex
            bg = dict(tex=f'rico8/texturas/{fijo or f"{tex}_{i % NTEX[tex]}"}.jpg', light=tex in LIGHT)
        if tex == prev_tex and tex not in ('video', 'pintura'): errs.append(f'escena {n}: misma textura que la anterior ({tex})')
        prev_tex = tex
        sc = dict(n=n, start=round(start, 2), end=round(end, 2), bg=bg, els=els)
        if n in TRANS: sc['tr'] = dict(type=TRANS[n][0], dur=TRANS[n][1])
        if 'cam' in sp: sc['cam'] = sp['cam']
        out.append(sc)
    if errs: sys.exit('Plan con problemas:\n  ' + '\n  '.join(errs))
    return dict(duration=round(audio_end + end_screen, 2), audioEnd=round(audio_end, 2), scenes=out)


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
    from documentos import documentos
    documentos(plan, ent)  # 02 y 06 quedan iguales a lo que se ve en el video
    largos = [(s['n'], round(s['end'] - s['start'], 1)) for s in plan['scenes'] if s['end'] - s['start'] > 12]
    print('escenas', len(plan['scenes']), '· duración', plan['duration'], 's · escenas de más de 12 s:', largos)
