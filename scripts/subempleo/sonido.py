"""Música y efectos de sonido del video 6 «Tienes trabajo… pero estás subempleado», todo de Epidemic Sound.
Usa el mismo programa del video 5 (scripts/dedicas/sonido.py) con la música y los efectos de este video y los
volúmenes que el creador ajustó en el video 5 (fiesta, proyector, brillos y efectos del post-it más bajos; la voz
va +8 dB en la mezcla de scripts/subempleo/mux.sh). Los efectos nunca superan el volumen de la voz.
Uso: python3 scripts/subempleo/sonido.py [largo|shorts|todo]"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'dedicas'))
import sonido as S

S.SFX = os.path.join(ROOT, 'recursos', 'sfx', 'subempleo'); S.MUS = os.path.join(ROOT, 'recursos', 'musica', 'subempleo')
AUD = os.path.join(ROOT, 'audio', '06-el-subempleo'); OUT = os.path.join(ROOT, 'out')
S.GOLPE = {'SUBEMPLEO', 'MUCHÍSIMA', '«ESTIMULAR LA DEMANDA»', 'ÍNDICE DE SUBEMPLEO', '¿EMPLEO O SUBEMPLEO?'}
S.TIERNOS = {'LA DEMANDA CORRECTA'}
S.EMO_SFX = {'🎰': ('tragamonedas', -18, 1.6), '🚨': ('sirena', -20, 2.0), '🎉': ('fiesta_corneta', -18, 1.4),
             '💵': ('caja', -16, None), '🎊': ('brillo', -24.5, 2.0)}

# una pista por parte del guion (inicio de cada parte, en segundos de la voz)
LARGO_CUES = [(0.0, 'm_ducere', 0.0), (29.23, 'm_radar_focus', 8.0), (51.24, 'm_quartet_pizzicato', 0.0),
              (130.38, 'm_fade', 0.0), (155.04, 'm_vestige', 0.0), (198.97, 'm_sunrise', 0.0)]

if __name__ == '__main__':
    que = sys.argv[1] if len(sys.argv) > 1 else 'todo'
    if que in ('largo', 'todo'):
        plan = json.load(open(os.path.join(ROOT, 'src', 'collage', 'subempleo.json')))
        voz = os.path.join(AUD, 'largo_narracion_completa.wav'); T = plan['duration']
        esp = [(s['start'], s['end']) for s in plan['scenes'] if s['bg']['type'] == 'espacio']
        amb = [('trafico', 0.0, 13.6, -22, 2.0)] + [('espacio', a, b + 0.4, -14, (a * 7) % 30) for a, b in esp]
        print('largo')
        S.build_music(LARGO_CUES, T, voz, os.path.join(OUT, 'subempleo-collage-music.wav'))
        S.build_sfx(plan, T, voz, os.path.join(OUT, 'subempleo-collage-sfx.wav'), amb)
    if que in ('shorts', 'todo'):
        MUSICA = {'Short1': ('m_ducere', 0.0), 'Short2': ('m_fade', 0.0), 'Short3': ('m_vestige', 6.0)}
        for sh in json.load(open(os.path.join(ROOT, 'src', 'collage', 'subempleo_shorts.json'))):
            n = sh['id'][-1]; voz = os.path.join(AUD, f'short_0{n}_narracion.wav'); T = sh['duration']
            print(sh['id'])
            nm, off = MUSICA[sh['id']]
            S.build_music([(0.0, nm, off)], T, voz, os.path.join(OUT, f'subempleo-cshort{n}-music.wav'), tail=1.5)
            esp = [(s['start'], s['end']) for s in sh['scenes'] if s['bg']['type'] == 'espacio']
            amb = [('espacio', a, b + 0.3, -14, 5.0) for a, b in esp]
            if n == '1': amb.append(('trafico', 5.6, 11.2, -22, 4.0))
            S.build_sfx(sh, T, voz, os.path.join(OUT, f'subempleo-cshort{n}-sfx.wav'), amb)
