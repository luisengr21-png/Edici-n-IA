"""Une las tomas elegidas en la narración completa y junta sus transcripciones con los tiempos corridos.
# Toma elegida por bloque: la que mejor coincide con el guion; si empatan, la A. Ninguna tiene silencios raros.
Uso: python3 scripts/riqueza_repentina/unir_narracion.py"""
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = os.path.join(ROOT, 'audio', '08-si-te-haces-rico-de-golpe'); T = os.path.join(A, 'tomas')
ELEGIDAS = ['largo_00_gancho_a_A', 'largo_01_gancho_b_A', 'largo_02_premio_a_A', 'largo_03_premio_b_A', 'largo_04_premio_c_A',
            'largo_05_mesa_a_A', 'largo_06_mesa_b_A', 'largo_07_mesa_c_B', 'largo_08_fila_a_A', 'largo_09_fila_b_B',
            'largo_10_presumir_a_A', 'largo_11_presumir_b_A', 'largo_12_instructivo_a_A', 'largo_13_instructivo_b_B',
            'largo_14_instructivo_c_A', 'largo_15_cierre_a_A', 'largo_16_cierre_b_A']
SHORTS = {1: 'short_01_A', 2: 'short_02_A', 3: 'short_03_A'}
SEC = lambda n: n.split('_')[2]
def gap_after(k):
    # aire entre bloques: corto dentro de una sección, más largo al cambiar de sección (ahí entra el corte musical)
    if k >= len(ELEGIDAS) - 1: return 0
    return 0.9 if SEC(ELEGIDAS[k]) != SEC(ELEGIDAS[k + 1]) else 0.35
import re
FIX = {'melati': 'Melate', 'mandell': 'Mandel', 'witaker': 'Whittaker', 'whitaker': 'Whittaker'}  # whisper escribe así los nombres
def fix(w):
    k = re.sub(r'[^\w]', '', w.lower())
    return w.replace(re.sub(r'[^\w]', '', w), FIX[k]) if k in FIX else w
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
os.makedirs(os.path.join(A, 'partes'), exist_ok=True)
words, t0, parts = [], 0.0, []
for k, n in enumerate(ELEGIDAS):
    f = os.path.join(T, n + '.mp3')
    subprocess.run(['cp', f, os.path.join(A, 'partes', n[:-2] + '.mp3')], check=True)
    for w, s, e in json.load(open(f + '.words.json')):
        words.append([fix(w), round(s + t0, 2), round(e + t0, 2)])
    parts.append((n, round(t0, 2)))
    t0 += dur(f) + gap_after(k)
# concatena con silencios
inp, fil = [], ''
for k, n in enumerate(ELEGIDAS):
    inp += ['-i', os.path.join(T, n + '.mp3')]
    fil += f'[{k}]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={gap_after(k)}[a{k}];'
fil += ''.join(f'[a{k}]' for k in range(len(ELEGIDAS))) + f'concat=n={len(ELEGIDAS)}:v=0:a=1[o]'
out = os.path.join(A, 'largo_narracion_completa.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', fil, '-map', '[o]', out], check=True)
D = dur(out)
json.dump(words, open(os.path.join(A, 'transcripcion_palabras_largo.json'), 'w'), ensure_ascii=False)
json.dump(dict(duration=round(D, 2), partes=parts), open(os.path.join(A, 'largo_meta.json'), 'w'), ensure_ascii=False, indent=1)
print('largo', round(D, 2), 's')
for n, s in SHORTS.items():
    f = os.path.join(T, s + '.mp3')
    o = os.path.join(A, f'short_0{n}_narracion.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-ar', '44100', '-ac', '1', o], check=True)
    json.dump([[fix(w), s0, e0] for w, s0, e0 in json.load(open(f + '.words.json'))], open(os.path.join(A, f'transcripcion_palabras_short_0{n}.json'), 'w'), ensure_ascii=False)
    json.dump(dict(duration=round(dur(o), 2), toma=s), open(os.path.join(A, f'short_0{n}_meta.json'), 'w'))
    print('short', n, round(dur(o), 2))
