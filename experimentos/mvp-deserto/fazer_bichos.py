"""Rahal, mini MVP: bichos pequenos do deserto feitos em 3D no Blender e convertidos em pixel art.

Mesmo processo do andarilho e do cenário (mesma câmera, luz, 5 tons por cor, contorno colorido).
Hoje: o calango, um lagarto que corre em rajadas. 8 direções; quadros: parado, corre1..4.

Como rodar (Blender como módulo Python: pip install bpy):
    python3 experimentos/mvp-deserto/fazer_bichos.py
Saída: arte/calango.png e arte/calango.json (quadro, pés, colunas e linhas, como a folha do andarilho).
"""
import json
import math
import os
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import fazer_cenario as fc  # noqa: E402  (carrega o Blender e as cores do cenário)
fs = fc.fs
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

r = math.radians
fs.COR.update({'calango': '#9c7a4e', 'calango_escuro': '#5e4630', 'calango_barriga': '#d4b88a', 'calango_olho': '#141010'})
fs.MANCHAS['calango_pele'] = (0.35, [(0.0, 'calango_escuro'), (0.42, 'calango'), (0.7, 'calango')])
fs.refaz_paleta()
caixa, bola, tubo, vazio = fs.caixa, fs.bola, fs.tubo, fs.vazio

FW, FH, OX, OY = 100, 60, 50, 42
COLUNAS = ['parado', 'corre1', 'corre2', 'corre3', 'corre4']
DIRS = fs.DIRS


def calango():
    """Lagarto de uns 40 pixels: corpo achatado, cabeça em cunha, cauda em segmentos, quatro patas abertas."""
    J = {}
    raiz = J['raiz'] = vazio('calango', (0, 0, 0))
    corpo = J['corpo'] = vazio('corpo', (0, 0, 4.5), raiz)
    bola('tronco', 6, (0, 0, 0), 'calango_pele', corpo, esc=(0.75, 1.6, 0.45))
    bola('barriga', 5, (0, 0, -1.2), 'calango_barriga', corpo, esc=(0.7, 1.4, 0.3))
    cab = J['cabeca'] = vazio('cabeca', (0, -9.5, 0.6), corpo)
    bola('cranio', 3.4, (0, -1.5, 0), 'calango_pele', cab, esc=(0.85, 1.5, 0.6))
    for s in (-1, 1):
        bola('olho%d' % s, 0.8, (2.0 * s, -1.6, 1.2), 'calango_olho', cab)
    seg = vazio('cauda0', (0, 9, 0), corpo)
    J['cauda'] = []
    for k in range(5):
        J['cauda'].append(seg)
        bola('cauda%d' % k, 2.6 - k * 0.45, (0, 2.4, -0.4 - k * 0.2), 'calango_pele' if k % 2 else 'calango_escuro', seg, esc=(0.8, 1.6, 0.6))
        seg = vazio('cauda%d_' % (k + 1), (0, 4.8, 0), seg)
    J['patas'] = []
    for nome, (x, y) in (('fe', (-1, -5)), ('fd', (1, -5)), ('te', (-1, 5)), ('td', (1, 5))):
        p = vazio('pata_' + nome, (x * 3.8, y, -0.5), corpo)
        tubo('coxa_' + nome, 1.1, 0.9, 5, (0, 0, 0), 'calango', p, rot=(0, r(-90 * x), 0), lados=6)
        bola('pe_' + nome, 1.2, (x * 5.2, 0, -1.2), 'calango_escuro', p, esc=(1.2, 1.0, 0.5))
        J['patas'].append((p, x, y))
    return J


def pose(J, q):
    """parado: patas abertas e cauda em S. corre: diagonais alternadas (como lagarto de verdade) e cauda balançando."""
    k = 0 if q == 'parado' else int(q[5:])
    fase = (k - 1) / 4 * 2 * math.pi
    for p, x, y in J['patas']:
        lado = 1 if (x < 0) == (y < 0) else -1       # pares diagonais juntos
        a = 0 if q == 'parado' else math.sin(fase) * 32 * lado
        p.rotation_euler = (0, 0, r(a * (-1 if y > 0 else 1)))
        p.location.z = -0.5 + (0 if q == 'parado' else max(0, math.sin(fase) * lado) * 1.4)
    J['corpo'].rotation_euler = (0, 0, r(0 if q == 'parado' else math.sin(fase) * 9))
    for i, sgm in enumerate(J['cauda']):
        onda = math.sin(fase - i * 0.9) * (14 if q != 'parado' else 0) + (10 * math.sin(i * 1.3) if q == 'parado' else 0)
        sgm.rotation_euler = (0, 0, r(onda))
    J['cabeca'].rotation_euler = (r(-6 if q == 'parado' else 0), 0, r(0 if q == 'parado' else -math.sin(fase) * 6))


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fs.MATS.clear(); fs.DOBRA = None; fc.ROCHA = None
    fs.FW, fs.FH, fs.OX, fs.OY = FW, FH, OX, OY
    J = calango()
    J['raiz'].scale = (1.15, 1.15, 1.15)
    fs.cena()
    tmp = tempfile.mkdtemp(prefix='rahal_bicho_')
    folha = np.zeros((FH * len(DIRS), FW * len(COLUNAS), 4), np.uint8)
    for li, (dn, ang) in enumerate(DIRS):
        J['raiz'].rotation_euler = (0, 0, r(ang))
        for ci, q in enumerate(COLUNAS):
            pose(J, q)
            bpy.context.view_layer.update()
            b = os.path.join(tmp, '%s_%s' % (dn, q))
            for qual in ('luz', 'cor', 'prof'):
                fs.render('%s_%s.png' % (b, qual), qual)
            folha[li * FH:(li + 1) * FH, ci * FW:(ci + 1) * FW] = fs.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
        print('pronto:', dn, flush=True)
    Image.fromarray(folha).save(os.path.join(fc.ARTE, 'calango.png'))
    with open(os.path.join(fc.ARTE, 'calango.json'), 'w') as f:
        json.dump({'quadro': [FW, FH], 'pes': [OX, OY], 'colunas': COLUNAS, 'linhas': [d[0] for d in DIRS]}, f)
    print('calango salvo')


if __name__ == '__main__':
    main()
