"""Prepara los recursos del video 8 para la edición → public/rico8/ (no se sube al repositorio: tiene licencia).
- Recortes: les quito el fondo con BiRefNet (scripts/estilo/quitar_fondo.py) y los dejo en PNG de 1400 px o menos.
  A la impresora (recorte_043_b) le tapo el logo y el nombre del modelo con el color de su carcasa.
- Fotos y pinturas: JPG de 1920 px o menos.
- Videos: H.264 1920×1080 a 30 cuadros, sin audio, de 20 s o menos.
- Personaje: los PNG sin fondo y los .webm con fondo transparente, tal cual.
- Texturas: 1920×1080, ya oscurecidas o invertidas para que el texto blanco se lea (fondo negro como base).
- Polvo y grano para la capa de encima de todo.
Uso: python3 scripts/riqueza_repentina/preparar_recursos.py <birefnet.onnx>"""
import glob, os, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'recursos', 'riqueza_repentina'); OUT = os.path.join(ROOT, 'public', 'rico8')
T = os.path.join(SRC, 'TEXTURAS')
for d in ('recortes', 'fotos', 'videos', 'personaje', 'texturas', 'fonts'):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)


def cover(im, w=1920, h=1080):
    return ImageOps.fit(im.convert('RGB'), (w, h), Image.LANCZOS)


# ── texturas: nombre → [(archivo, tratamiento)] ──
def oscuro(f):  # deja el papel negro como está, un poco más oscuro
    return ImageEnhance.Brightness(cover(Image.open(f))).enhance(0.9)
def tinta(f):  # manchas grises sobre blanco → manchas claras sobre negro
    a = np.asarray(ImageOps.grayscale(cover(Image.open(f))), np.float32)
    v = 17 + (255 - a) * 0.42
    return Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).convert('RGB')
def periodico(f):  # periódico con capa oscura y menos color
    im = ImageEnhance.Color(cover(Image.open(f))).enhance(0.55)
    return ImageEnhance.Brightness(im).enhance(0.34)
def fieltro(f):  # fieltro verde de mesa, oscurecido hacia el verde de la paleta
    a = np.asarray(cover(Image.open(f)), np.float32) * np.array([0.75, 0.62, 0.72])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def claro(f):  # papel envejecido y cartón: se quedan claros (ahí el texto va en negro)
    return ImageEnhance.Brightness(cover(Image.open(f))).enhance(0.95)
def verde(f):
    return ImageEnhance.Brightness(cover(Image.open(f))).enhance(0.85)

TEX = {
    'papel_negro': [(f'{T}/textura_01_papel_negro/JPG/{n:02d}.jpg', oscuro) for n in (1, 3, 5, 7)],
    'papel_negro_arrugado': [(f'{T}/textura_02_papel_negro_arrugado/File/{n}.jpg', oscuro) for n in (1, 2, 4, 6)],
    'fotocopia': [(f, oscuro) for f in sorted(glob.glob(f'{T}/textura_03_fotocopia/Assets/*'))[1:5]],
    'tinta': [(f'{T}/textura_04_manchas_tinta/Stains-Splashes-Handcrafted-Textures/Black & White/{n}.jpg', tinta) for n in (1, 5, 9, 14)],
    'periodico': [(f'{T}/textura_07_periodico/{n:02d}.jpg', periodico) for n in (1, 2, 4, 9)],
    'papel_verde': [(f'{T}/textura_05_papel_verde_doblado/Dark Green Folded {n}.jpg', verde) for n in (1, 2, 3, 4)],
    'fieltro_verde': [(f'{T}/textura_10_fieltro/colored_Felt ({n}).jpg', fieltro) for n in (16, 18)],
    'pizarron_verde': [(f, verde) for f in sorted(glob.glob(f'{T}/textura_09_pizarron/*.jpeg'))[:4]],
    'carton': [(f'{T}/textura_08_carton/Cardboard-Textures/JPG/{n}.jpg', claro) for n in (1, 3, 4)],
    'papel_envejecido': [(f'{T}/textura_06_papel_envejecido/Aged_paper ({n}).jpg', claro) for n in (2, 5, 8)],
}


def texturas():
    for k, lst in TEX.items():
        for i, (f, fn) in enumerate(lst):
            o = os.path.join(OUT, 'texturas', f'{k}_{i}.jpg')
            if not os.path.exists(o):
                fn(f).save(o, quality=86)
        print('textura', k, len(lst))
    # polvo y rayones (fondo negro con motas claras): se pone encima de todo con mezcla «screen»
    for i, n in enumerate((4, 9, 13)):
        o = os.path.join(OUT, 'texturas', f'polvo_{i}.jpg')
        if not os.path.exists(o):
            im = cover(Image.open(f'{T}/textura_11_polvo_rayones/Vintage dust ({n}).jpg'))
            ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1).convert('RGB').save(o, quality=85)
    # orillas rasgadas (PNG con transparencia)
    for i, f in enumerate(sorted(glob.glob(f'{T}/textura_13_orillas_rasgadas/*/PNG/*.png'))[:4]):
        shutil.copy(f, os.path.join(OUT, 'texturas', f'rasgado_{i}.png'))


def fotos():
    for f in sorted(glob.glob(f'{SRC}/FOTOS/*_original.*') + glob.glob(f'{SRC}/PINTURAS/*_original.*')):
        name = os.path.basename(f).replace('_original', '').rsplit('.', 1)[0] + '.jpg'
        im = Image.open(f).convert('RGB'); im.thumbnail((1920, 1920)); im.save(os.path.join(OUT, 'fotos', name), quality=88)
    # la pintura rupestre va como foto con orilla rasgada (es una piedra: no se recorta)
    im = Image.open(f'{SRC}/RECORTES/recorte_015_b_original.jpg').convert('RGB'); im.thumbnail((1600, 1600))
    im.save(os.path.join(OUT, 'fotos', 'recorte_015_b.jpg'), quality=88)
    print('fotos listas')


def videos():
    for f in sorted(glob.glob(f'{SRC}/VIDEOS/*_original.*')):
        name = os.path.basename(f).split('_original')[0] + '.mp4'
        o = os.path.join(OUT, 'videos', name)
        if os.path.exists(o): continue
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-t', '20', '-an', '-vf', 'scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p',
                        '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-movflags', '+faststart', o], check=True)
        print('video', name)


def personaje():
    for f in glob.glob(f'{SRC}/PERSONAJE/personaje_*'):
        b = os.path.basename(f)
        if '_original' in b or b.endswith('_base_original.png'): continue
        shutil.copy(f, os.path.join(OUT, 'personaje', b))
    salto()
    print('personaje listo')


def salto():
    """personaje_008: en la animación original las piernas salen cortadas al bajar. Se usan solo los cuadros con el
    cuerpo completo (de ida y vuelta) y el brinco se hace aquí, dentro de un lienzo más alto donde siempre cabe entero."""
    f = f'{SRC}/PERSONAJE/personaje_008.webm'; W, H, FPS = 1284, 716, 24
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    q = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 4)
    n = 0
    while n < len(q) and q[n][-6:, :, 3].max() < 20: n += 1  # hasta el primer cuadro que toca la orilla de abajo
    q = q[:n]; xs = np.nonzero(q[:, :, :, 3].max(axis=(0, 1)) > 20)[0]; x0, x1 = max(0, xs.min() - 20), min(W, xs.max() + 20); x1 -= (x1 - x0) % 2
    ida = list(range(n)) + list(range(n - 2, 0, -1)); alto, per, total = 150, 0.75, 6.0  # brinco de 150 px cada 0.75 s
    HH = H + alto; out = []
    for i in range(int(total * FPS)):
        fase = (i / FPS % per) / per; y = int(alto * (1 - 4 * fase * (1 - fase)))  # parábola: arriba a la mitad
        c = np.zeros((HH, x1 - x0, 4), np.uint8); c[y:y + H] = q[ida[i % len(ida)]][:, x0:x1]; out.append(c)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{x1 - x0}x{HH}', '-r', str(FPS), '-i', '-', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p',
                          '-crf', '18', '-b:v', '0', '-auto-alt-ref', '0', os.path.join(OUT, 'personaje', 'personaje_008.webm')], stdin=subprocess.PIPE)
    p.communicate(np.stack(out).tobytes()); print('salto', n, 'cuadros completos ·', x1 - x0, 'x', HH)


def recortes(modelo):
    tmp = os.path.join(OUT, 'recortes', '_tmp')
    pend = [f for f in sorted(glob.glob(f'{SRC}/RECORTES/*_original.jpg'))
            if '015_b' not in f and not any(x in f for x in ('n_moneda', 'n_boletas')) and not os.path.exists(os.path.join(OUT, 'recortes', os.path.basename(f).replace('_original.jpg', '.png')))]
    if pend:
        subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'estilo', 'quitar_fondo.py'), modelo, tmp, *pend], check=True)
    for f in glob.glob(os.path.join(tmp, '*.png')):
        name = os.path.basename(f).replace('_original', '')
        im = Image.open(f)
        if name == 'recorte_043_b.png':  # tapa el logo y el nombre del modelo de la impresora
            src = Image.open(f'{SRC}/RECORTES/recorte_043_b_original.jpg').convert('RGB')
            im = tapar_logo(src, im)
        im.thumbnail((1400, 1400)); im.save(os.path.join(OUT, 'recortes', name))
        os.remove(f)
    if os.path.isdir(tmp): os.rmdir(tmp)
    print('recortes', len(glob.glob(os.path.join(OUT, 'recortes', '*.png'))))


def tapar_logo(src, cut):
    """Pinta encima del logo (abajo a la izquierda del frente) con el color de la carcasa, en la imagen original,
    y vuelve a aplicar la transparencia del recorte."""
    s = src.copy(); px = np.asarray(s).copy()
    col = px[318:330, 250:330].reshape(-1, 3).mean(0).astype(np.uint8)  # carcasa beige junto al logo
    px[335:378, 120:250] = col
    s = Image.fromarray(px)
    # ubico el recorte dentro de la original: el recorte conserva la escala (≤2400 px) y solo se cortó por su caja
    a = np.asarray(cut.split()[-1])
    W, H = src.size; w, h = cut.size
    best, pos = None, (0, 0)
    g = np.asarray(ImageOps.grayscale(src), np.float32); c = np.asarray(ImageOps.grayscale(cut.convert('RGB')), np.float32)
    for y in range(0, H - h + 1, 2):
        for x in range(0, W - w + 1, 2):
            d = np.abs(g[y:y + h:8, x:x + w:8] - c[::8, ::8])[a[::8, ::8] > 128].mean()
            if best is None or d < best: best, pos = d, (x, y)
    out = s.crop((pos[0], pos[1], pos[0] + w, pos[1] + h)).convert('RGBA'); out.putalpha(cut.split()[-1])
    return out


def reales():
    """Fotos reales de las personas, empresas y sucesos que se nombran (origen de cada una en 06_recursos.md)."""
    S, O = os.path.join(SRC, 'REALES'), os.path.join(OUT, 'reales'); os.makedirs(O, exist_ok=True)
    def sv(im, n): im.convert('RGB').save(os.path.join(O, n + '.jpg'), quality=92)
    op = lambda n: Image.open(os.path.join(S, n))
    sv(op('castro_a.jpg').crop((0, 134, 508, 720)), 'castro')
    sv(ImageOps.autocontrast(ImageOps.grayscale(op('adams.jpg').convert('RGB')), cutoff=1), 'adams')
    sv(op('mandel_c.png'), 'mandel'); sv(op('mandel_d.webp'), 'mandel_periodico')
    sv(op('jack_b.jpg').crop((470, 0, 960, 700)), 'jack')
    for n, o in (('castro_b.jpg', 'castro_pesca'), ('scream_a.jpg', 'campbell_cheque'), ('scream_c.jpg', 'campbell_mesa'), ('avion.jpg', 'avion'), ('luxo.jpg', 'luxo'), ('jobs_b.jpg', 'jobs')):
        sv(op(n), o)
    op('bud_post_recorte.png').save(os.path.join(O, 'bud.png'))
    print('fotos reales', len(os.listdir(O)))


def arreglos():
    """Recortes que el quitafondos no deja bien: la diana (se le hacen huecos en lo blanco) y el sol (llamaradas sobre negro)."""
    from PIL import ImageDraw
    R = os.path.join(OUT, 'recortes')
    o = Image.open(f'{SRC}/RECORTES/recorte_n_diana_original.jpg').convert('RGB'); o.thumbnail((2400, 2400))
    c = Image.open(os.path.join(R, 'recorte_n_diana.png')); W, H = c.size
    m = Image.new('L', (W * 2, H * 2)); dd = ImageDraw.Draw(m); top = H - W  # la argolla de arriba queda fuera del círculo
    dd.ellipse([2, top * 2 + 2, W * 2 - 2, H * 2 - 2], fill=255); m = m.resize((W, H), Image.LANCZOS)
    base = Image.new('RGBA', (W, H), (226, 214, 184, 255)); base.putalpha(m); base.alpha_composite(c); base.save(os.path.join(R, 'recorte_n_diana.png'))
    # El sol con llamaradas: se conserva lo que brilla y el cielo se vuelve transparente (alfa por luminosidad)
    import numpy as np
    s = Image.open(f'{SRC}/RECORTES/recorte_n_sol2_original.jpg').convert('RGB'); s.thumbnail((1920, 1080))
    a = np.asarray(s).astype(float); lum = a.max(axis=2); al = np.clip((lum - 62) / 90, 0, 1)
    H, W = lum.shape; yy, xx = np.mgrid[0:H, 0:W]; cx, r = W * 0.5, W * 0.462  # el disco del sol va siempre macizo
    al = np.maximum(al, np.clip((r - np.hypot(xx - cx, yy - (H * 0.44 + r))) / 6, 0, 1))
    al *= np.clip(np.minimum(xx, W - 1 - xx) / 90, 0, 1)
    Image.fromarray(np.dstack([a, al * 255]).astype('uint8'), 'RGBA').save(os.path.join(R, 'recorte_n_sol.png'))


def ronda2():
    """Segunda ronda de observaciones: monedas con relieve y boletos de otro estilo (hechos con una foto real de boletas)."""
    from PIL import ImageDraw, ImageFont
    R = os.path.join(OUT, 'recortes'); S = f'{SRC}/RECORTES/recorte_n_'
    for n, (x0, x1, y0, y1) in {'moneda': (369, 1589, 58, 1272), 'moneda2': (590, 1398, 254, 1050)}.items():
        im = Image.open(f'{S}{n}_original.jpg').convert('RGB'); im.thumbnail((2000, 2000)); W, H = im.size
        m = Image.new('L', (W * 2, H * 2)); ImageDraw.Draw(m).ellipse([x0 * 2 + 4, y0 * 2 + 4, x1 * 2 - 4, y1 * 2 - 4], fill=255)
        im.putalpha(m.resize((W, H), Image.LANCZOS)); im = im.crop((x0, y0, x1, y1)); im.thumbnail((1100, 1100)); im.save(os.path.join(R, f'recorte_n_{n}.png'))
    im = Image.open(f'{S}boletas_original.jpg').convert('RGB'); k = im.width / 1500
    im = im.crop(tuple(int(v * k) for v in (820, 80, 1330, 620))).rotate(-0.9, Image.BICUBIC); im.thumbnail((1000, 1000))
    b = im.transform((760, 850), Image.QUAD, (73, 28, 42, 960, 878, 995, 905, 62), Image.BICUBIC)
    d = ImageDraw.Draw(b); w, h = 840, 1090
    d.rectangle([742, 205, 760, 300], fill=(238, 240, 246))
    for i, tono in enumerate((None, 'azul', 'verde')):
        t = Image.new('RGB', (w, h), (240, 241, 246)); t.paste(b, (40, 200)); dd = ImageDraw.Draw(t)
        dd.rectangle([40, 40, w - 40, 175], fill=(214, 62, 42))
        f = ImageFont.truetype(os.path.join(ROOT, 'public', 'canal', 'fonts', 'anton-regular.ttf'), 100)
        dd.text((w / 2, 106), 'LOTERÍA', font=f, fill=(255, 226, 60), anchor='mm')
        if tono:  # la misma boleta en otra tinta
            a = np.asarray(t.convert('HSV')).copy(); hh = a[..., 0].astype(int); rojo = (hh < 22) | (hh > 235)
            a[..., 0] = np.where(rojo, {'azul': 150, 'verde': 100}[tono], a[..., 0]); a[..., 2] = np.where(rojo & (a[..., 1] > 90), a[..., 2] * (0.85 if tono == 'azul' else 0.62), a[..., 2])
            t = Image.fromarray(a, 'HSV').convert('RGB')
        t = t.convert('RGBA'); m = Image.new('L', (w, h), 255); dm = ImageDraw.Draw(m)
        for x in range(0, w, 42):  # orilla picada arriba y abajo
            dm.ellipse([x + 9, -12, x + 33, 12], fill=0); dm.ellipse([x + 9, h - 12, x + 33, h + 12], fill=0)
        t.putalpha(m); t.save(os.path.join(R, f'recorte_n_boleta_{i}.png'))
    # la foto de quienes se van: se queda la señora y la niña de espaldas
    c = Image.open(f'{SRC}/FOTOS/foto_n_camino_original.jpg').convert('RGB'); W, H = c.size
    c = c.crop((0, int(H * 0.03), int(W * 0.68), int(H * 0.88))); c.thumbnail((1920, 1920)); c.save(os.path.join(OUT, 'fotos', 'foto_n_camino.jpg'), quality=90)


if __name__ == '__main__':
    texturas(); fotos(); reales(); personaje(); videos()
    if len(sys.argv) > 1: recortes(sys.argv[1]); arreglos()
    ronda2()
