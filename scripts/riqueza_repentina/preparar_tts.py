"""Convierte el guion del video 8 (con marcas de ritmo y emoción) en bloques de texto para ElevenLabs eleven_v4.
Cada sección se parte en bloques de menos de ~1 000 caracteres, para que cada parte tenga su tono.
Uso: python3 scripts/riqueza_repentina/preparar_tts.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
ENT = os.path.join(ROOT, 'entregas', '08-si-te-haces-rico-de-golpe')
TAGS = {'[PAUSA LARGA]': '[long pause]', '[PAUSA]': '[pause]', '[MÁS RÁPIDO]': '[quickly]', '[MÁS LENTO]': '[slowly]',
        '[ALEGRE]': '[warmly]', '[TENSO]': '[dramatically]', '[TRISTE]': '[sad]', '[ENOJADO]': '[annoyed]',
        '[SORPRENDIDO]': '[surprised]', '[TONO IRÓNICO]': '[sarcastic]', '[SUSURRO]': '[whispers]'}
OK = r'\[(pause|long pause|quickly|slowly|warmly|dramatically|sad|annoyed|surprised|sarcastic|whispers|calmly)\]'
def conv(s):
    s = re.sub(r'\s*\[VERIFICAR\]', '', s).replace(' ✒️', '').replace('✒️', '')
    s = re.sub(r'\[ÉNFASIS: ([^\]]*)\]\s*', lambda m: m[1].upper() + ' ', s)
    s = s.replace('CONFIRMA Le confirma', 'Le CONFIRMA')  # el énfasis va sobre la palabra dentro de la frase
    for a, b in TAGS.items(): s = s.replace(a, b)
    assert '[' not in re.sub(OK, '', s), s
    return re.sub(r'\s+', ' ', s).strip()
NOMBRES = ['gancho', 'premio', 'mesa', 'fila', 'presumir', 'instructivo', 'cierre']
t = open(os.path.join(ENT, '01_guion_largo.md')).read().split('## Conteo')[0]
parts = re.split(r'\n## (SECCIÓN[^\n]*)\n', t)
bloques = []
for k, i in enumerate(range(1, len(parts), 2)):
    paras = [conv(l) for l in parts[i + 1].split('\n') if l.strip() and l.strip() != '---' and not l.startswith('>')]
    # cuántos bloques hacen falta y dónde cortar para que queden parejos (sin bloques muy cortos)
    import math
    tot_s = sum(len(x) for x in paras); ng = max(1, math.ceil(tot_s / 1000)); meta = tot_s / ng
    grupos, cur, acc = [], [], 0
    for p in paras:
        if cur and len(grupos) < ng - 1 and acc + len(p) / 2 > meta * (len(grupos) + 1):
            grupos.append(cur); cur = []
        cur.append(p); acc += len(p)
    grupos.append(cur)
    for j, g in enumerate(grupos):
        suf = '' if len(grupos) == 1 else '_' + 'abcdef'[j]
        bloques.append((NOMBRES[k] + suf, g))
out = os.path.join(HERE, 'tts'); os.makedirs(out, exist_ok=True)
tot = 0
for n, (name, paras) in enumerate(bloques):
    # una emoción fuerte no se arrastra al párrafo siguiente si este no trae su propia marca
    res, last = [], None
    for c in paras:
        if last in ('sarcastic', 'annoyed', 'surprised', 'whispers', 'quickly', 'sad', 'dramatically') and not c.startswith('['):
            c = '[calmly] ' + c
        tags = re.findall(OK, c)
        if tags: last = tags[-1]
        res.append(c)
    body = '\n\n'.join(res)
    open(os.path.join(out, f'largo_{n:02d}_{name}.txt'), 'w').write(body + '\n'); tot += len(body)
    print(f'largo_{n:02d}_{name}', len(body))
s = open(os.path.join(ENT, '03_shorts.md')).read()
for n, blk in enumerate(re.findall(r'### Guion\n((?:>.*\n)+)', s), 1):
    b = conv(' '.join(l[1:].strip() for l in blk.strip().split('\n')))
    open(os.path.join(out, f'short_0{n}.txt'), 'w').write(b + '\n'); tot += len(b); print('short', n, len(b))
print('total', tot)
