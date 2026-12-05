"""Música y efectos de sonido del video 7 «El efecto Pigmalión», todo de Epidemic Sound.
Usa el mismo programa de los videos 5 y 6 (scripts/dedicas/sonido.py) con la música y los efectos de este video y los
volúmenes que el creador ajustó (la voz va +8 dB en la mezcla de scripts/pigmalion/mux.sh). Los efectos nunca superan
el volumen de la voz.
Efectos nuevos de este video: hoja que se rasga y círculo que se abre (las dos transiciones nuevas), silbato, balón,
máquina de escribir (notas con letra de máquina), cincel sobre piedra (la estatua) y el chillido de la rata.
Uso: python3 scripts/pigmalion/sonido.py [largo|shorts|todo]"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'dedicas'))
import sonido as S

S.SFX = os.path.join(ROOT, 'recursos', 'sfx', 'pigmalion'); S.MUS = os.path.join(ROOT, 'recursos', 'musica', 'pigmalion')
AUD = os.path.join(ROOT, 'audio', '07-el-efecto-pigmalion'); OUT = os.path.join(ROOT, 'out')
S.GOLPE = {'EFECTO PIGMALIÓN', 'EFECTO GÓLEM', 'LO QUE ESPERAS, PASA'}
S.TIERNOS = {'PIGMALIÓN'}
S.EMO_SFX = {'🏀': ('balon', -15, None), '🎲': ('dados', -17, 1.5)}
S.TR.update(rasgado=('rasgado', -15), iris=('iris', -21))
# Revisión del creador (5 dic): el brillo (destello) se repetía mucho y no le gustó → no se usa en este video
S.TIERNOS = set()
_eventos = S.eventos
S.eventos = lambda plan, extra=(): [ev for ev in _eventos(plan, extra) if ev[1] != 'brillo']


def propios(plan):
    """Efectos de los elementos nuevos del motor (notas, brillo de la estatua, círculo, brote, calendario, camino)."""
    ev = []
    for s in plan['scenes']:
        for e in s['els']:
            k, t, src = e['k'], e['at'], e.get('src', '')
            if k == 'note':
                ev.append((t, 'papel', -22, None))
                if e.get('font') == 'type': ev.append((t + 0.35, 'maquina', -21, 1.2))
            elif k == 'cut':
                if 'recorte_009' in src: ev.append((t + 0.1, 'silbato', -24, None))
                elif 'recorte_024' in src: ev.append((t + 0.1, 'raton', -21, None))
                elif 'recorte_002' in src: ev.append((t, 'cincel', -21, None))
            elif k == 'doodle' and e.get('name') == 'ciclo':
                for c in sorted({c for c in (e.get('checks') or []) if c is not None and c > t + 0.05}):
                    ev.append((c, 'marcador', -24, None))
            elif k == 'doodle' and e.get('name') == 'calendario':
                for c in (e.get('checks') or []):
                    if c is not None: ev.append((c, 'marcador', -23, None))
            elif k == 'path': ev.append((t, 'marcador', -22, None))
    return ev


# una pista por parte del guion (inicio de cada parte, en segundos de la voz)
LARGO_CUES = [(0.0, 'm_occurrence', 0.0), (33.1, 'm_curiosity', 0.0), (70.09, 'm_algo_asi', 0.0),
              (167.29, 'm_pitfall', 0.0), (210.3, 'm_lake', 0.0), (253.52, 'm_every_dawn', 0.0)]

if __name__ == '__main__':
    que = sys.argv[1] if len(sys.argv) > 1 else 'todo'
    if que in ('largo', 'todo'):
        plan = json.load(open(os.path.join(ROOT, 'src', 'collage', 'pigmalion.json')))
        voz = os.path.join(AUD, 'largo_narracion_completa.wav'); T = plan['duration']
        esp = [(s['start'], s['end']) for s in plan['scenes'] if s['bg']['type'] == 'espacio']
        amb = [('espacio', a, b + 0.4, -14, (a * 7) % 30) for a, b in esp]
        print('largo')
        S.build_music(LARGO_CUES, T, voz, os.path.join(OUT, 'pigmalion-collage-music.wav'))
        S.build_sfx(plan, T, voz, os.path.join(OUT, 'pigmalion-collage-sfx.wav'), amb, extra=propios(plan))
    if que in ('shorts', 'todo'):
        MUSICA = {'Short1': ('m_occurrence', 0.0), 'Short2': ('m_algo_asi', 0.0), 'Short3': ('m_lake', 0.0)}
        for sh in json.load(open(os.path.join(ROOT, 'src', 'collage', 'pigmalion_shorts.json'))):
            n = sh['id'][-1]; voz = os.path.join(AUD, f'short_0{n}_narracion.wav'); T = sh['duration']
            print(sh['id'])
            nm, off = MUSICA[sh['id']]
            S.build_music([(0.0, nm, off)], T, voz, os.path.join(OUT, f'pigmalion-cshort{n}-music.wav'), tail=1.5)
            esp = [(s['start'], s['end']) for s in sh['scenes'] if s['bg']['type'] == 'espacio']
            amb = [('espacio', a, b + 0.3, -14, 5.0) for a, b in esp]
            S.build_sfx(sh, T, voz, os.path.join(OUT, f'pigmalion-cshort{n}-sfx.wav'), amb, extra=propios(sh))
