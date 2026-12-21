"""Revisa que un guion cumpla las reglas de «Escritura del guion» (CLAUDE.md, desde el 8.º video).

Uso: python3 scripts/estilo/revisar_guion.py entregas/<video>/01_guion_largo.md [otro.md …]

Lee la narración (lo que va después de cada «## SECCIÓN …» hasta «## Conteo», o los bloques que
van debajo de «### Guion» en los shorts), quita las marcas entre corchetes y busca:
  - frases y palabras de la lista de prohibidos;
  - paréntesis, punto y coma y viñetas;
  - porcentajes con decimales;
  - listas de tres elementos cortos («A, B y C»);
  - tres frases o preguntas seguidas que empiezan igual (ritmo idéntico).
Se detiene (código 1) si encuentra algo.
"""
import re, sys, unicodedata

PROHIBIDAS = [
    # aperturas y relleno
    'alguna vez te has preguntado', 'en el mundo actual', 'hoy en día', 'hoy vamos a hablar',
    'en este video vamos a ver', 'en este video te', 'sin más preámbulos', 'antes de empezar',
    'imagina un mundo donde', 'prepárate porque', 'abróchate el cinturón', 'te va a volar la cabeza',
    'quédate hasta el final',
    # muletillas de transición
    'pero eso no es todo', 'aquí viene lo interesante', 'ahora bien', 'dicho esto', 'cabe mencionar',
    'es importante destacar', 'en pocas palabras', 'al final del día', 'la realidad es que', 'spoiler',
    # construcciones gastadas
    'no es solo', 'no es sólo', 'no solo', 'no sólo', 'no se trata de', 'eso lo cambia todo', 'la respuesta te sorprenderá',
    'más de lo que crees',
    # cierres
    'eso es todo por hoy', 'no olvides suscribirte', 'dale like', 'nos vemos en el próximo',
    'espero que te haya gustado', 'cuéntame en los comentarios qué opinas',
]
PALABRAS = ['increíble', 'increíbles', 'revolucionario', 'revolucionaria', 'innovador', 'innovadora',
            'poderoso', 'poderosa', 'fascinante', 'impresionante', 'transformador', 'transformadora',
            'único', 'única', 'clave', 'sumérgete', 'desbloquea', 'potencia', 'viaje']


def narracion(md):
    t = md.split('## Conteo')[0]
    out = []
    if '## SECCIÓN' in t:
        for parte in re.split(r'\n## SECCIÓN[^\n]*\n', t)[1:]:
            out += [l for l in parte.split('\n') if l.strip() and not l.startswith('>') and l.strip() != '---' and not l.startswith('#')]
    for m in re.finditer(r'^### Guion[^\n]*\n((?:>[^\n]*\n?)+)', t, re.M):
        out += [l.lstrip('> ').rstrip() for l in m.group(1).split('\n') if l.strip('> ').strip()]
    return out


def limpia(linea):
    return ' '.join(re.sub(r'\[[^\]]*\]', ' ', linea).split())


def revisar(path):
    errs = []
    lineas = narracion(open(path).read())
    texto = ' '.join(limpia(l) for l in lineas)
    bajo = unicodedata.normalize('NFC', texto.lower())
    for f in PROHIBIDAS:
        if f in bajo:
            errs.append(f'frase prohibida: «{f}»')
    for w in PALABRAS:
        for m in re.finditer(rf'(?<!\w){w}(?!\w)', bajo):
            errs.append(f'palabra prohibida: «{w}» → …{bajo[max(0, m.start() - 30):m.end() + 30]}…')
    for l in lineas:
        raw = limpia(l)
        if re.match(r'^\s*([-*•]|\d+[.)])\s', l):
            errs.append(f'viñeta en la narración: {raw[:60]}')
        if '(' in raw or ')' in raw:
            errs.append(f'paréntesis: {raw[:80]}')
        if ';' in raw:
            errs.append(f'punto y coma: {raw[:80]}')
        for m in re.finditer(r'\d+[.,]\d+\s*%', raw):
            errs.append(f'porcentaje con decimales (redondéalo): {m.group(0)}')
    frases = [f.strip() for f in re.split(r'(?<=[.?!…])\s+', texto) if f.strip()]
    for f in frases:
        for m in re.finditer(r'(?:^|[:,] |\. )((?:\w+ ?){1,3}), ((?:\w+ ?){1,3}),? y ((?:\w+ ?){1,3})(?=[.,?!…]|$)', f):
            errs.append(f'lista de tres con el mismo ritmo: «{m.group(0).strip(" ,.:")}»')
        for m in re.finditer(r'(?:^|[:,] |\. )((?:\w+ ?){1,3}), ((?:\w+ ?){1,3}), ((?:\w+ ?){1,3})(?=[:…])', f):
            errs.append(f'lista de tres con el mismo ritmo: «{m.group(0).strip(" ,.:")}»')
    ART = {'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas'}
    def inicio(f):
        ws = re.sub(r'[¿¡«»"]', '', f).lower().split()
        if not ws: return ''
        return 'artículo' if ws[0] in ART else ws[0]
    for a, b, c in zip(frases, frases[1:], frases[2:]):
        if inicio(a) and inicio(a) == inicio(b) == inicio(c) and max(len(x.split()) for x in (a, b, c)) <= 14:
            errs.append(f'tres frases seguidas que empiezan igual: «{a}» / «{b}» / «{c}»')
        if a.endswith('?') and b.endswith('?') and c.endswith('?') and max(len(x.split()) for x in (a, b, c)) <= 10:
            errs.append(f'tres preguntas cortas seguidas: «{a}» / «{b}» / «{c}»')
    return errs


if __name__ == '__main__':
    total = 0
    for p in sys.argv[1:]:
        errs = revisar(p)
        total += len(errs)
        print(f'{p}: ' + ('sin problemas' if not errs else f'{len(errs)} problema(s)'))
        for e in errs:
            print('  -', e)
    sys.exit(1 if total else 0)
