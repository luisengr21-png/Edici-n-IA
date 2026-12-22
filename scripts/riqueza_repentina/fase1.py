"""Guion técnico (02) y lista de recursos (06) del video 8 en el estilo editorial.
Mientras no hay voz grabada, usa tiempos estimados a partir del guion (velocidad según las marcas y pausas);
cuando exista audio/08-si-te-haces-rico-de-golpe/transcripcion_palabras_largo.json, usa los tiempos reales.
Uso: python3 scripts/riqueza_repentina/fase1.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'estilo'))
from fase1_editorial import generar

ENT = os.path.join(ROOT, 'entregas', '08-si-te-haces-rico-de-golpe')
REAL = os.path.join(ROOT, 'audio', '08-si-te-haces-rico-de-golpe', 'transcripcion_palabras_largo.json')


def estimada(out):
    """Transcripción estimada: 2.45 palabras/s, más rápido o más lento según la marca, y pausas."""
    t = open(os.path.join(ENT, '01_guion_largo.md')).read().split('## Conteo')[0]
    parts = re.split(r'\n## (SECCIÓN[^\n]*)\n', t)
    words, now, rate = [], 0.0, 2.45
    for i in range(1, len(parts), 2):
        for line in parts[i + 1].split('\n'):
            if not line.strip() or line.startswith('>') or line.strip() == '---': continue
            line = re.sub(r'\[ÉNFASIS: ([^\]]*)\]', r'\1', line).replace('✒️', ' ')
            for tok in re.split(r'(\[[^\]]*\])', line):
                if tok.startswith('['):
                    tag = tok[1:-1]
                    if tag == 'PAUSA': now += 0.6
                    elif tag == 'PAUSA LARGA': now += 1.2
                    elif tag == 'MÁS RÁPIDO': rate = 2.85
                    elif tag == 'MÁS LENTO': rate = 2.1
                    elif tag in ('ALEGRE', 'TENSO', 'TRISTE', 'ENOJADO', 'SORPRENDIDO', 'TONO IRÓNICO', 'SUSURRO'): rate = 2.45
                    continue
                for w in tok.split():
                    d = 1 / rate
                    words.append([w, round(now, 2), round(now + d * 0.9, 2)]); now += d
                    if w[-1] in '.?!…': now += 0.3
                    elif w[-1] in ',;:': now += 0.12
            now += 0.4
    # La voz real del canal va a unas 2.46 palabras por segundo contando pausas (video 7): se ajusta a eso.
    f = len(words) / 2.46 / now
    words = [[w, round(s * f, 2), round(e * f, 2)] for w, s, e in words]
    json.dump(words, open(out, 'w'), ensure_ascii=False)
    return out


if __name__ == '__main__':
    aprox = not os.path.exists(REAL)
    tr = estimada(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'riqueza8_estimada.json')) if aprox else REAL
    bajados = json.load(open(os.path.join(HERE, 'descargados_envato.json')))
    generar(ENT, os.path.join(HERE, 'editorial_rows.py'), tr, '¿Y si te haces rico de golpe?', aprox=aprox, descargados=bajados,
            nota_recursos='La mayoría de las cosas son **recortes en PNG sin fondo**; los videos son pocos y con intención. **Ojo con las marcas:** nada de logos de casinos, loterías, bancos o autos (si una foto trae un letrero legible, mejor busca otra).')
