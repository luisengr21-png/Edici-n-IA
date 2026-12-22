"""Guion técnico (02) y lista de recursos (06) en el estilo editorial (CLAUDE.md, «Estilo de edición», desde el 8.º video).

Cada video define sus escenas en scripts/<video>/editorial_rows.py y llama a generar(...).

En el archivo de escenas:
  S('SECCIÓN …')                                   → empieza una sección del guion
  M('nombre de la pista', 'búsqueda en Epidemic', 'por qué entra aquí')
                                                   → cambio de música desde la escena siguiente
  R(frase, fondo, qué se ve,
    rec=[recursos del creador], yo=[lo que hago yo], txt=[(texto, tipo)],
    comp='dónde va lo principal', meta='metáfora visual (si la hay)',
    color=('color extra', 'por qué entra'), entra=('transición', 'por qué'),
    son=['efectos de sonido'], mark='⚡'|'🪝')
  E = {'palabras clave': ('título en Envato', 'enlace')}   → enlaces directos de Envato

Recursos del creador:
  ('recorte', qué es, palabras clave[, apodo])    → recorte_NNN.png  (PNG sin fondo)
  ('pintura', …)                                  → pintura_NNN.jpg  (dominio público)
  ('foto', …)                                     → foto_NNN.jpg
  ('video', …)                                    → escena_NNN.mp4
  ('personaje', pose y gesto, formato[, apodo])   → personaje_NNN.png | .gif | _1.png y _2.png
       formato: 'imagen' (PNG fijo), 'gif' (en bucle, con fondo transparente) o 'poses' (2 poses)
  '=@apodo'                                       → reutiliza uno pedido antes en este video
Tipos de texto: 'impacto' (condensada gruesa), 'poético' (serif editorial), 'nota' (manuscrita), 'sello'.
"""
import json, os, re, sys, difflib, unicodedata
from collections import Counter

FONDOS = {
    # clave: (descripción, color base, ¿trae un color fuera de la paleta?)
    'papel negro': ('Papel negro con fibras', 'negro', False),
    'papel negro arrugado': ('Papel negro arrugado', 'negro', False),
    'fotocopia': ('Fotocopia gastada: negro con grano y manchas grises', 'negro y gris', False),
    'tinta': ('Manchas de tinta sobre papel negro', 'negro', False),
    'periódico': ('Periódico viejo con una capa oscura encima', 'gris', False),
    'papel verde': ('Papel verde con textura', 'verde', False),
    'fieltro verde': ('Fieltro verde de mesa de juego', 'verde', False),
    'pizarrón verde': ('Pizarrón verde con restos de gis', 'verde', False),
    'cartón': ('Cartón corrugado', 'kraft', True),
    'papel envejecido': ('Papel envejecido de archivo', 'papel envejecido', True),
    'pintura': ('Pintura antigua de fondo (con una capa oscura)', 'el color de la pintura', True),
    'video oscuro': ('Clip de stock desenfocado, con capa negra encima', 'negro', False),
}
EXT = {'recorte': 'png', 'pintura': 'jpg', 'foto': 'jpg', 'video': 'mp4'}
BASE = {'recorte': 'recorte', 'pintura': 'pintura', 'foto': 'foto', 'video': 'escena', 'personaje': 'personaje'}
TIPO_TXT = {'impacto': 'condensada', 'poético': 'serif', 'nota': 'manuscrita', 'sello': 'sello'}
FORMATO = {'imagen': 'imagen fija (PNG sin fondo)', 'gif': 'GIF o video corto en bucle, con fondo transparente',
           'poses': 'dos poses en PNG sin fondo (la escena pasa de una a otra)'}
EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B06\u2194-\u21FF]')
NO_PANTALLA = ['emoji', 'esquinas redondeadas', 'sombra suave', 'centrad', 'degradado morado', 'brillo', 'destello', 'corazón']


def norm(s):
    s = unicodedata.normalize('NFC', s.lower())
    s = re.sub(r'[^\wáéíóúüñ\s]', ' ', s)
    return s.split()


def leer_guion(ent):
    t = open(os.path.join(ent, '01_guion_largo.md')).read().split('## Conteo')[0]
    parts = re.split(r'\n## (SECCIÓN[^\n]*)\n', t)
    clean, words = [], []
    for i in range(1, len(parts), 2):
        for line in parts[i + 1].split('\n'):
            if not line.strip() or line.startswith('>') or line.strip() == '---':
                continue
            line = re.sub(r'\[ÉNFASIS: ([^\]]*)\]', r'\1', line)
            line = re.sub(r'\[[^\]]*\]', ' ', line).replace('✒️', ' ')
            clean.extend(line.split())
            words.extend(norm(line))
    return clean, words


def generar(ent, rows_file, transcript, titulo, nota_recursos='', aprox=False, descargados=None):
    """descargados: {archivo: [título, enlace]} con lo que ya bajé yo de Envato con el conector (se marca ☑ en 06_recursos.md)."""
    descargados = descargados or {}
    clean, words = leer_guion(ent)
    w2c = []
    for ci, c in enumerate(clean):
        w2c.extend([ci] * len(norm(c)))
    # ── tiempos: guion alineado con la transcripción (real o estimada) ──
    aw = json.load(open(transcript))
    hyp, ht = [], []
    for w, s, e in aw:
        for tk in norm(w):
            hyp.append(tk); ht.append(s)
    END = aw[-1][2]
    tw = [None] * len(words)
    for a, b, size in difflib.SequenceMatcher(None, words, hyp, autojunk=False).get_matching_blocks():
        for k in range(size):
            tw[a + k] = ht[b + k]
    known = [i for i, v in enumerate(tw) if v is not None]
    for i in range(len(tw)):
        if tw[i] is None:
            p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
            tw[i] = tw[q] if p is None else (tw[p] + 0.35 * (i - p) if q is None else tw[p] + (tw[q] - tw[p]) * (i - p) / (q - p))

    # ── escenas ──
    ROWS, pend = [], []
    def S(title): ROWS.append(dict(section=title))
    def M(pista, busqueda, razon): pend.append(dict(pista=pista, busqueda=busqueda, razon=razon))
    def R(phrase, fondo, desc, rec=(), yo=(), txt=(), comp='', meta='', color=None, entra=None, son=(), mark=''):
        assert fondo in FONDOS, f'fondo desconocido: {fondo}'
        ROWS.append(dict(phrase=phrase, fondo=fondo, desc=desc, rec=list(rec), yo=list(yo), txt=list(txt), comp=comp,
                         meta=meta, color=color, entra=entra, son=list(son), mark=mark, musica=pend[:]))
        pend.clear()
    ns = dict(S=S, R=R, M=M, E={})
    exec(open(rows_file).read(), ns)
    ENL = ns['E']
    pos = 0
    for r in ROWS:
        if 'section' in r: continue
        p = norm(r['phrase'])
        for k in range(pos, len(words) - len(p) + 1):
            if words[k:k + len(p)] == p:
                r['idx'] = k; pos = k + 1; break
        else:
            sys.exit(f"NO ENCONTRADA en el guion: {r['phrase']}")
    scenes = [r for r in ROWS if 'idx' in r]
    for a, b in zip(scenes, scenes[1:] + [None]):
        a['start'] = 0.0 if a is scenes[0] else max(0.0, tw[a['idx']] - 0.12)
        a['end'] = (tw[b['idx']] - 0.12) if b else END
        a['end_idx'] = b['idx'] if b else len(words)
        a['wt'] = [(words[i], tw[i]) for i in range(a['idx'], a['end_idx'])]  # palabras de la escena con su tiempo (para el plan de edición)

    def fmt(s): return f"{int(s // 60)}:{int(s % 60):02d}"
    def frag(a, b):
        ca = w2c[a]; cb = w2c[b] if b < len(w2c) else len(clean)
        seg = clean[ca:cb]
        return ' '.join(seg if len(seg) <= 26 else seg[:22] + ['…'])

    # ── reglas del estilo: se detiene si algo no se cumple ──
    errs = []
    if not scenes[0]['musica'] and not any(r.get('musica') for r in scenes[:1]):
        errs.append('falta la primera pista de música (M antes de la primera escena)')
    for a, b in zip(scenes, scenes[1:]):
        if a['fondo'] == b['fondo']:
            errs.append(f"misma textura en escenas seguidas «{a['fondo']}»: {a['phrase']} → {b['phrase']}")
        if a['entra'] and b['entra'] and a['entra'][0] == b['entra'][0]:
            errs.append(f"misma transición dos veces seguidas «{b['entra'][0]}»: {b['phrase']}")
    def clave(s): return ' '.join(re.sub(r'[*"«»“”¿?¡!.,:;…·]', ' ', s.lower()).split())
    for s in scenes:
        if not s['comp']:
            errs.append(f"falta la composición: {s['phrase']}")
        if FONDOS[s['fondo']][2] and not s['color']:
            errs.append(f"la textura «{s['fondo']}» trae un color fuera de la paleta y falta la razón: {s['phrase']}")
        if s['color'] and (len(s['color']) != 2 or not s['color'][1]):
            errs.append(f"color extra sin razón: {s['phrase']}")
        if s['entra'] and (len(s['entra']) != 2 or not s['entra'][1]):
            errs.append(f"transición sin razón (por defecto va corte directo): {s['phrase']}")
        pantalla = ' '.join([s['desc'], s['comp'], s['meta']] + s['yo'] + [x for x, _ in s['txt']])
        if EMOJI.search(pantalla):
            errs.append(f"emoji en pantalla: {s['phrase']}")
        for w in NO_PANTALLA:
            if w in pantalla.lower():
                errs.append(f"«{w}» en la escena «{s['phrase']}» (prohibido en la edición)")
        for x, k in s['txt']:
            assert k in TIPO_TXT, f'tipo de texto desconocido: {k}'
        ks = [clave(x) for x, _ in s['txt']]
        nums = [m for x, _ in s['txt'] for m in re.findall(r'\d+', x)]
        if len(ks) != len(set(ks)) or len(nums) != len(set(nums)):
            errs.append(f"texto o número repetido en la escena «{s['phrase']}»")
    pistas = [m['pista'] for s in scenes for m in s['musica']]
    if len(set(pistas)) < 3:
        errs.append(f'pocas pistas de música ({len(set(pistas))}): el video necesita varias, cada una con su razón')
    if errs:
        sys.exit('Reglas del estilo rotas:\n  ' + '\n  '.join(errs))

    # ── nombres de archivo ──
    CAT, ALIAS, ORDEN = {}, {}, []
    for n, r in enumerate(scenes, 1):
        r['n'] = n; r['files'] = []; r['pers'] = []
        cnt = {}
        nuevos = [x for x in r['rec'] if not isinstance(x, str)]
        for x in r['rec']:
            if isinstance(x, str):
                name = ALIAS.get(x[1:], x[1:])
                assert name in CAT, f'escena {n}: el recurso {name} no existe todavía'
                CAT[name]['escenas'].append(n)
                (r['pers'] if CAT[name]['tipo'] == 'personaje' else r['files']).append(name); continue
            kind, desc, kw, alias = (list(x) + ['', ''])[:4]
            same = [y for y in nuevos if y[0] == kind]
            k = cnt.get(kind, 0); cnt[kind] = k + 1
            suf = '' if len(same) == 1 else '_' + 'abcdefgh'[k]
            if kind == 'personaje':
                fm = kw; assert fm in FORMATO, f'formato de personaje desconocido: {fm}'
                name = f"personaje_{n:03d}{suf}" + {'imagen': '.png', 'gif': '.gif', 'poses': '_1.png + _2.png'}[fm]
                CAT[name] = dict(tipo=kind, desc=desc, kw=fm, escenas=[n])
                r['pers'].append(name)
            else:
                name = f"{BASE[kind]}_{n:03d}{suf}.{EXT[kind]}"
                CAT[name] = dict(tipo=kind, desc=desc, kw=kw, escenas=[n])
                r['files'].append(name)
            ORDEN.append(name)
            if alias: ALIAS['@' + alias] = name

    # ── 02_guion_tecnico.md ──
    L = [f'# {titulo} — Guion técnico de edición (estilo editorial)\n']
    L.append(f'**Formato:** 1920×1080 · 30 fps · **{len(scenes)} escenas** · narración {"estimada" if aprox else "real"} **{fmt(END)}** (más 10–15 s de pantalla final)')
    L.append('**Tiempos:** aproximados (todavía no se graba la voz); se ajustan solos con la voz real, sin cambiar los nombres de los archivos.' if aprox else '**Tiempos:** son los reales de la voz ya grabada.')
    L.append('**Estilo:** editorial, tipo Vox (ver CLAUDE.md, «Estilo de edición»): recortes, texturas, tipografía y metáforas visuales. Corte directo salvo que se diga otra cosa.\n')
    L.append('## Leyenda')
    L.append('- **Paleta:** amarillo `#f6d208` (acento y palabra clave) · negro `#111111` (fondo base) · blanco `#ffffff` (texto, contornos, doodles) · gris `#777777` (secundario) · naranja `#e65b25` (alertas, giros, tensión) · verde `#244a3a` (calma, reflexión). Los colores extra llevan su razón en cada escena.')
    L.append('- **Letras:** **condensada** (Anton) para impactos y sellos · **serif** (Hespera) para los momentos poéticos y las citas · **manuscrita** (Caveat) para notas y doodles.')
    L.append('- **Textura:** todas las escenas llevan textura (del paquete de `08_fuentes_y_texturas.md`), nunca la misma dos veces seguidas, y encima de todo va una capa suave de grano y polvo.')
    L.append('- **Recursos tuyos:** `recorte_NNN.png` (PNG sin fondo; el contorno blanco se lo pongo yo), `pintura_NNN.jpg`, `foto_NNN.jpg`, `escena_NNN.mp4` y `personaje_NNN` (ver `06_recursos.md`).')
    L.append('- **Lo hago yo:** textos, sellos, flechas, círculos, subrayados, tachones, doodles, gráficas, mapas y el marcador del Melate.')
    L.append('- **Entrada:** si no dice nada, es corte directo.')
    L.append('- ⚡ = pico de atención · 🪝 = minigancho.\n')
    L.append('---')
    for r in ROWS:
        if 'section' in r:
            L.append(f"\n## {r['section']}\n"); continue
        for m in r['musica']:
            L.append(f"> **Música → {m['pista']}.** Buscar en Epidemic: «{m['busqueda']}». Por qué: {m['razon']}\n")
        des, col, fam = FONDOS[r['fondo']]
        L.append(f"### {r['n']}{(' ' + r['mark']) if r['mark'] else ''} · {fmt(r['start'])}–{fmt(r['end'])} · {r['fondo']}")
        L.append(f"> «{frag(r['idx'], r['end_idx'])}»\n")
        if r['meta']: L.append(f"- **Metáfora:** {r['meta']}")
        L.append(f"- **Composición:** {r['comp']}")
        L.append(f"- **Qué se ve:** {r['desc']}")
        L.append(f"- **Fondo:** {des} · base {col}" + (f" · **color extra: {r['color'][0]}**, porque {r['color'][1]}" if r['color'] else ''))
        if r['files']: L.append('- **Recursos tuyos:** ' + ', '.join(f'`{f}`' for f in r['files']))
        if r['pers']: L.append('- **Personaje:** ' + ', '.join(f'`{f}`' for f in r['pers']))
        if r['yo']: L.append('- **Lo hago yo:** ' + '; '.join(r['yo']))
        if r['txt']: L.append('- **Texto en pantalla:** ' + ' · '.join(f'«{x}» ({TIPO_TXT[k]})' for x, k in r['txt']))
        if r['entra']: L.append(f"- **Entrada:** {r['entra'][0]}, porque {r['entra'][1]}")
        if r['son']: L.append('- **Efectos:** ' + '; '.join(r['son']))
        L.append('')
    open(os.path.join(ent, '02_guion_tecnico.md'), 'w').write('\n'.join(L) + '\n')

    # ── 06_recursos.md ──
    por = {k: [x for x in ORDEN if CAT[x]['tipo'] == k] for k in list(EXT) + ['personaje']}
    def esc(c): return ', '.join(str(e) for e in c['escenas'])
    def enlace(kw):
        if kw in ENL and ENL[kw]:
            t_, u = ENL[kw]; return f'[{t_}]({u})'
        return f'buscar: `{kw}`'
    def tabla(kind, titulo_sec, intro):
        if not por[kind]: return []
        out = [f"\n## {titulo_sec} ({len(por[kind])})\n", intro, '', '| ✓ | Archivo | Qué es | Escena(s) | En Envato |', '|---|---|---|---|---|']
        for x in por[kind]:
            c = CAT[x]
            if x in descargados:
                t_, u = descargados[x]; out.append(f"| ☑ | `{x}` | {c['desc']} | {esc(c)} | " + (f"lo descargué yo: [{t_}]({u})" if u else t_) + " |")
            else:
                out.append(f"| ☐ | `{x}` | {c['desc']} | {esc(c)} | {enlace(c['kw'])} |")
        return out
    Mx = [f'# {titulo} — Recursos que necesito (estilo editorial)\n']
    if nota_recursos: Mx.append(nota_recursos + '\n')
    Mx.append(f'**Envato:** lo que está en Envato lo busco y lo descargo yo con el conector, con la licencia a tu cuenta para el proyecto «{titulo}». Lo que ya bajé está marcado con ☑ y con el enlace a lo que descargué. Tú no tienes que hacer nada con eso.\n')
    Mx.append('**El personaje** lo hago yo con ElevenLabs a partir de tu diseño (tus dibujos de referencia).\n')
    Mx.append('**Lo que me tienes que mandar tú** es solo lo marcado con ☐: lo que no hay en Envato. Donde dice «buscar», te dejo las palabras para encontrarlo.')
    Mx.append('1. Crea una carpeta en Google Drive con las subcarpetas que hagan falta (`PINTURAS`, `FOTOS`, `RECORTES`…).')
    Mx.append('2. Guarda cada archivo con el **nombre exacto** de la lista.')
    Mx.append('3. Compártela como «Cualquier persona con el enlace» y pásame el enlace.\n')
    Mx.append('**Reglas para todo:**')
    Mx.append('- **Recortes:** PNG **sin fondo**, de buena calidad (1000 px o más del lado largo). Si solo lo encuentras con fondo, mándalo así y yo se lo quito. El contorno blanco se lo pongo yo.')
    Mx.append('- **Pinturas:** antiguas y de **dominio público** (de autores que murieron hace más de 70 años). Horizontales, 1920 px o más.')
    Mx.append('- **Fotos y videos:** horizontales, 1920×1080 o más; los videos de 5 a 15 s. Nada de tomas genéricas de relleno: cada una dice algo de la narración.')
    Mx.append('- **Sin logos ni marcas** reales, sin personajes de películas o caricaturas y sin caras de famosos. Personas comunes sí.\n')
    tot = {k: len(v) for k, v in por.items()}
    Mx.append(f"**Total:** {tot['personaje']} apariciones del personaje · {tot['recorte']} recortes · {tot['pintura']} pinturas · {tot['foto']} fotos · {tot['video']} videos. Las fuentes y texturas están en `08_fuentes_y_texturas.md`.")
    Mx.append('\n---')
    if por['personaje']:
        Mx.append(f"\n## 1. Personaje → `PERSONAJE/` ({len(por['personaje'])})\n")
        Mx.append('Es tu diseño; las poses y animaciones las hago yo con ElevenLabs a partir de tus dibujos de referencia. Aquí está la pose, el gesto y el formato de cada aparición para que se vea vivo y con humor. Las imágenes van **sin fondo** y los GIF como video `.webm` con fondo transparente.\n')
        Mx.append('| ✓ | Archivo | Formato | Pose, gesto y humor | Escena(s) |')
        Mx.append('|---|---|---|---|---|')
        for x in por['personaje']:
            c = CAT[x]; hecho = x in descargados
            Mx.append(f"| {'☑' if hecho else '☐'} | `{x}` | {FORMATO[c['kw']]} | {c['desc']}" + (f" ({descargados[x][0]})" if hecho else '') + f" | {esc(c)} |")
    Mx += tabla('recorte', '2. Recortes PNG sin fondo → `RECORTES/`', 'Personas y objetos recortados. Son la base del estilo: se pegan con cinta, caen o se deslizan.')
    Mx += tabla('pintura', '3. Pinturas antiguas (dominio público) → `PINTURAS/`', 'Van de fondo o como recorte, para el humor visual.')
    Mx += tabla('foto', '4. Fotos → `FOTOS/`', 'Van como recorte de papel o fotocopia, pegadas con cinta.')
    Mx += tabla('video', '5. Videos → `VIDEOS/`', 'Pocos y con intención: cada uno muestra algo que la narración necesita.')
    Mx.append('\n---\n')
    Mx.append('## Lo que hago yo (no tienes que mandarlo)')
    Mx.append('- Todos los textos en pantalla, con las tres letras del video.')
    Mx.append('- Los sellos, las flechas, los círculos, los subrayados, los tachones, las X y los doodles con línea blanca o amarilla.')
    Mx.append('- Las gráficas, los mapas, las líneas de tiempo y el marcador del Melate, en estilo motion graphics.')
    Mx.append('- El contorno blanco de los recortes, la cinta adhesiva, las orillas rasgadas y la capa de grano y polvo.')
    Mx.append('- La voz, la música, los efectos y los subtítulos de los shorts.')
    open(os.path.join(ent, '06_recursos.md'), 'w').write('\n'.join(Mx) + '\n')

    print('escenas', len(scenes), '· duración', fmt(END), '· promedio', round(END / len(scenes), 1), 's')
    print('recursos:', tot)
    print('texturas:', Counter(s['fondo'] for s in scenes).most_common())
    print('pistas:', list(dict.fromkeys(pistas)))
    print('transiciones (no corte):', sum(1 for s in scenes if s['entra']))
    print('sin enlace de Envato:', sorted({CAT[x]['kw'] for x in ORDEN if CAT[x]['tipo'] != 'personaje' and not ENL.get(CAT[x]['kw'])}))
    print('escenas de más de 13 s:', [(s['n'], round(s['end'] - s['start'], 1)) for s in scenes if s['end'] - s['start'] > 13])
    print('escenas de menos de 3 s:', [(s['n'], round(s['end'] - s['start'], 1)) for s in scenes if s['end'] - s['start'] < 3])
    return scenes
