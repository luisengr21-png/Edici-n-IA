"""Deja 02_guion_tecnico.md y 06_recursos.md iguales a lo que de verdad se ve en el video corregido.
«Qué se ve», «Recursos» y «Texto en pantalla» salen del plan (rico8.json), no de la propuesta original.
Lo llama plan.py al final."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
U = 'https://app.envato.com/photos/'

# lo que se bajó de Envato para la versión corregida: archivo → (qué es, id)
NUEVOS = {
    'recorte_n_sicario.png': ('Hombre encapuchado con un arma', 'a3d588ed-f15f-4361-89e2-f6199de4b48a'),
    'recorte_n_renuncia.png': ('Hombre que renuncia, con sus cosas en una caja', 'f75e51af-dfa9-4a1d-b290-f28c4f6760da'),
    'foto_n_llaves.jpg': ('Pareja que recibe las llaves de su casa', '943975e8-ff3a-48d6-82e0-02e48a9395c9'),
    'foto_n_privado.jpg': ('Sala privada de un casino', '7281f6a7-6edf-4df4-8726-470ce7619671'),
    'recorte_n_pesos.png': ('Billetes mexicanos', '4841b8ab-4640-49af-aedb-46d2f3f7b742'),
    'recorte_n_tia.png': ('Señora mayor con los brazos abiertos (la tía)', '19a5fd06-d075-4f45-b60b-2bd3ad72795d'),
    'recorte_n_diana.png': ('Tiro al blanco de verdad', '842e29ed-d138-4d95-8a00-49fbe3ce43ed'),
    'recorte_n_dolar.png': ('Billete de un dólar', '72c207ba-5679-4dcc-ba8a-c75555d2a7a8'),
    'foto_n_quema.jpg': ('Dinero que se quema', 'd9caf081-e9c2-4539-999e-944115857f1f'),
    'recorte_n_regalo.png': ('Caja de regalo real', '8ef6c69e-3a4d-4974-9a01-3b4b246a057f'),
    'recorte_n_arbol.png': ('Árbol de Navidad', '5ff7fee9-40b4-4caa-a7ce-7f15010ac890'),
    'recorte_n_celular.png': ('Mano con celular (no se usó: el celular del video lo hice yo)', 'e222d42b-45c6-413d-87f5-b13742f13736'),
    'recorte_n_billetes.png': ('Billetes de cien dólares cayendo', 'cfcdf0b2-8c58-4dff-94ff-10430bfc7f8f'),
    'recorte_n_bolas.png': ('Bolas doradas de lotería', '44d9d7ca-2e16-42e7-a527-09a713bc3dfa'),
    'recorte_n_socios.png': ('Seis socios de pie', 'f771a08d-4507-4f8d-b2db-948806a84adc'),
    'foto_n_casa_sola.jpg': ('Casa de adobe abandonada', '8eec8909-2168-4bcf-813f-56510d89256b'),
    'recorte_n_familia.png': ('Familia de espaldas con maletas', '8dc7a775-135a-4682-a463-9039570112af'),
    'foto_n_armados.jpg': ('Siluetas de un grupo armado', '4c03da7c-0fb2-4049-ae8e-fe9807062d2d'),
    'recorte_n_uno.png': ('Globo dorado con forma de 1', 'fa52291b-2c01-463d-a3b4-a1343a3a6eae'),
    'recorte_n_chisme.png': ('Dos amigas sorprendidas viendo un celular', '220b0d9a-4f6a-4e16-9f70-9fb4225f57d4'),
    'recorte_n_sol.png': ('Sol con llamaradas', '6db4d80d-e820-44c3-807e-7a4f70dcfd50'),
    'recorte_n_sol (primera opción, no se usó)': ('Sol liso', 'a39a179a-7c39-4033-9ac8-0ba43ed7c8f7'),
    'recorte_n_tio.png': ('Señor de rancho (el tío)', '8aef88e3-c99d-4268-9ba7-37de3316d8b1'),
    'recorte_n_ratonera.png': ('Ratonera con dinero', '5df9817d-104a-4d63-8581-25967b0272a6'),
    'foto_n_boletos.jpg': ('Boletos de lotería', '8a8091ba-6256-4c43-8a55-3cfbe52702a4'),
    'foto_n_crupier.jpg': ('Empleado del casino que se lleva unas fichas', '56fbb5fe-cce5-47a8-98c7-dff6c5742e95'),
    'recorte_n_moneda.png': ('Moneda de oro con relieve', '7e095f74-146b-4f6e-bf50-3e6f78cd555b'),
    'recorte_n_moneda2.png': ('Moneda de oro con un águila en relieve', 'f39d686b-0f79-4784-9e25-3db858b70603'),
    'recorte_n_boleta_0.png': ('Boleta con números, tinta roja y amarilla', '356fbefd-528f-4a38-97b9-55bbeeff32d3'),
    'recorte_n_boleta_1.png': ('La misma boleta en azul', '356fbefd-528f-4a38-97b9-55bbeeff32d3'),
    'recorte_n_boleta_2.png': ('La misma boleta en verde', '356fbefd-528f-4a38-97b9-55bbeeff32d3'),
    'foto_n_honorarios.jpg': ('Pago en billetes en el despacho de un abogado', '7796e7b7-a435-4aea-bd14-418310632f45'),
    'foto_n_casa_oaxaca.jpg': ('Casa de colores con la puerta cerrada, Oaxaca, México', '07ba211f-b3f3-4b9a-9a15-7d4254780530'),
    'foto_n_camino.jpg': ('Señora y niña de espaldas que se van por un camino', 'af884845-c938-4378-b103-98c60690fce8'),
    'foto_n_tragamonedas.jpg (short 1)': ('Mujer de espaldas frente a las máquinas del casino', '88f83848-25c7-493c-8530-ac18d21a1d03'),
    'foto_n_patrulla.jpg': ('Patrulla de noche', 'dec541a3-be49-4915-9b5d-cc1baef9b595'),
}
# fotos de personas, empresas y cosas reales: archivo → (qué es, de dónde salió)
REALES = {
    'bud.png': ('William «Bud» Post', 'cuadro de un video de YouTube (rSCAqnMejWw / cWGLEAjQimE). El dueño original de la foto de prensa no está confirmado y la versión a color parece retocada'),
    'adams.jpg': ('Evelyn Adams', 'bnldata.com.br («Reprodução»)'),
    'mandel.jpg': ('Stefan Mandel en su oficina', 'allthatsinteresting.com / thehustle.co'),
    'mandel_periodico.jpg': ('Stefan Mandel, foto de periódico', 'mymodernmet.com / thehustle.co'),
    'jack.jpg': ('Jack Whittaker', 'NBC News (foto de AP)'),
    'campbell_cheque.jpg': ('A. Campbell con su cheque, Jamaica', 'CBS News / Global News (foto de Supreme Ventures)'),
    'campbell_mesa.jpg': ('A. Campbell firmando, Jamaica', 'CBS News / Global News (foto de Supreme Ventures)'),
    'castro.jpg': ('Edwin Castro', 'miniatura de un video de YouTube (nrIZh9ilJZc)'),
    'castro_pesca.jpg': ('Edwin Castro pescando', 'cuadro de un video de YouTube (gE9jXifPYig)'),
    'avion.jpg': ('Avión presidencial de México', 'Wikimedia Commons, Presidencia de la República Mexicana, licencia CC BY 2.0'),
    'luxo.jpg': ('La lamparita de Pixar (escultura en Hong Kong)', 'Wikimedia Commons, «Luxo Jr in Pixar Fest Hong Kong 2021», licencia CC BY-SA 4.0'),
    'jobs.jpg': ('Steve Jobs, 1984', 'Wikimedia Commons, foto de Bernard Gotfryd'),
    'apple.png': ('Logo de Apple', 'Wikimedia Commons (marca registrada)'),
    'disney.png': ('Logo de Disney', 'Wikimedia Commons (marca registrada)'),
}
HAGO = {'paper': 'hoja de papel', 'counter': 'marcador del Melate', 'calendar': 'calendario', 'dots': 'puntos', 'path': 'mapa o camino', 'line': 'línea', 'chart': 'gráfica de líneas',
        'crash': 'gráfica en picada', 'bars': 'barras', 'combos': 'pared de combinaciones', 'phone': 'celular con el chat del grupo', 'scrap': 'signos de interrogación en papelitos', 'arrow': 'flecha',
        'circle': 'círculo a mano', 'underline': 'subrayado', 'strike': 'tachón', 'x': 'X a mano', 'check': 'palomita', 'doodle': 'dibujo a mano'}


def nombres():
    """archivo → qué es (de la lista original, de lo nuevo y de las fotos reales)"""
    src = open(os.path.join(HERE, 'editorial_rows.py')).read(); out = {}
    ori = json.load(open(os.path.join(HERE, 'descargados_envato.json')))
    out.update({k: v[0] for k, v in ori.items() if isinstance(v, list)})
    return out, {**{k: v[0] for k, v in NUEVOS.items()}, **{k: v[0] for k, v in REALES.items()}}


def documentos(plan, ent):
    p2, p6 = os.path.join(ent, '02_guion_tecnico.md'), os.path.join(ent, '06_recursos.md')
    t6 = open(p6).read(); desc = dict(re.findall(r'\| `([\w.]+)` \| ([^|]+?) \|', t6)); _, nue = nombres(); usos = {}
    def que(src):
        b = os.path.basename(src); usos.setdefault(b, set())
        base = re.sub(r'\.(png|jpg|mp4|webm)$', '', b)
        if b in nue: return nue[b].split(' (')[0]
        for k in (b, base + '.png', base + '.jpg', base + '.mp4'):
            if k in desc: return desc[k].split(',')[0].split(' (')[0]
        return 'el personaje' if 'personaje' in b else base
    info = {}
    for s in plan['scenes']:
        ve, rec, tx = [], [], []
        if s['bg'].get('img') or s['bg'].get('video'):
            f = s['bg'].get('img') or s['bg']['video']; usos.setdefault(os.path.basename(f), set()).add(s['n'])
            if 'texturas' not in f: ve.append('de fondo: ' + que(f)); rec.append(os.path.basename(f))
        for e in sorted(s['els'], key=lambda q: q['at']):
            seg = f"{max(0, e['at'] - s['start']):.1f} s"
            if e.get('src') or e['k'] == 'pers':
                f = e.get('src') or (e.get('srcs') or ['personaje'])[0]; d = que(f); b = os.path.basename(f)
                usos.setdefault(b, set()).add(s['n'])
                if b not in rec: rec.append(b)
                if not ve or not ve[-1].startswith(d + ' ('): ve.append(f'{d} ({seg})')
            elif e.get('text'):
                tx.append(f"«{e['text']}» ({dict(impact='condensada', note='manuscrita', serif='serif', stamp='sello')[e['k']]})")
            elif e['k'] in HAGO:
                h = HAGO[e['k']]
                if e['k'] == 'paper' and e.get('lines'): h += ' «' + ' / '.join(l['text'] for l in e['lines'] if l.get('text'))[:90] + '»' if any(l.get('text') for l in e['lines']) else ''
                if not any(v.startswith(h) for v in ve): ve.append(f'{h} ({seg})')
        info[s['n']] = (ve, rec, tx)
    t = open(p2).read(); trozos = re.split(r'(?m)^(?=### \d+ )', t); out = [trozos[0]]
    for b in trozos[1:]:
        n = int(re.match(r'### (\d+)', b).group(1)); ve, rec, tx = info[n]
        b = re.sub(r'(?m)^- \*\*(Metáfora|Composición|Recursos tuyos|Lo hago yo|Texto en pantalla|Efectos):\*\*.*\n', '', b)
        nuevo = '- **Qué se ve, en orden:** ' + ' · '.join(ve) + '\n' + ('- **Archivos:** ' + ', '.join(f'`{r}`' for r in rec) + '\n' if rec else '') + ('- **Texto en pantalla:** ' + ' · '.join(tx) + '\n' if tx else '')
        out.append(re.sub(r'(?m)^- \*\*Qué se ve:\*\*.*\n', lambda m: nuevo, b))
    t = ''.join(out).replace('**Tiempos:**', '**Versión corregida (diciembre 2026):** lo que se ve en cada escena sale del plan final del video, con tus dos rondas de observaciones ya aplicadas (lista en `09_correcciones.md`).\n**Tiempos:**', 1)
    t = t.replace(' y encima de todo va una capa suave de grano y polvo', ' con un grano casi imperceptible y sin polvo')
    open(p2, 'w').write(t)
    esc = lambda f: ', '.join(map(str, sorted(usos.get(f, [])))) or '—'
    L = ['\n## Fotos reales (versión corregida)', '', 'Las pediste para que se vea a la persona, la empresa o el avión de verdad. No son de Envato: cada una tiene dueño, y aquí queda de dónde salió.', '',
         '| Archivo | Qué es | De dónde salió | Escena(s) |', '|---|---|---|---|', *[f'| `{k}` | {a} | {b} | {esc(k)} |' for k, (a, b) in REALES.items()],
         '', '## Recursos nuevos de Envato (versión corregida)', '', 'Descargados por mí con el conector, con la licencia del proyecto «¿Y si te haces rico de golpe?».', '',
         '| ✓ | Archivo | Qué es | En Envato | Escena(s) |', '|---|---|---|---|---|', *[f'| ☑ | `{k}` | {a} | [abrir]({U}{i}) | {esc(k)} |' for k, (a, i) in NUEVOS.items()], '',
         '**Ya no se usan en el largo:** ' + ', '.join(f'`{k}`' for k in sorted(desc) if k.startswith('recorte') and not usos.get(k) and not usos.get(k.replace('.png', '.jpg'))) + '.']
    t6 = t6.replace('sin personajes de películas o caricaturas y sin caras de famosos. Personas comunes sí.', 'sin personajes de películas o caricaturas, salvo las fotos reales que pidió el creador (sección «Fotos reales»).')
    open(p6, 'w').write(t6.rstrip() + '\n' + '\n'.join(L) + '\n')
