"""Rahal: quem perdeu uma perna e não tem em que se apoiar. As poses de se arrastar (rasteja0 parado, 1 a 6 andando), de golpear
do chão (rastejag1 e 2) e de ir nas costas de alguém (levado0).

    python3 heroi.py andarilho --rasteja         # arte/heroi/andarilho_<camada>_rasteja.png (roupa nova precisa desta também)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gente import F, LADOS, r  # noqa: E402

QUADROS = ['rasteja%d' % i for i in range(7)] + ['rastejag1', 'rastejag2', 'levado0']


def pose(J, q):
    def gira(no, x=0.0, y=0.0, z=0.0):
        J[no].rotation_euler = (r(x), r(y), r(z))
    J['pelve'].location.x = J['pelve'].location.y = 0
    for l, _ in LADOS:
        gira('punho_' + l)
    if q == 'levado0':      # a cavalo nas costas: as pernas abraçam a cintura, os braços vão por cima dos ombros
        J['pelve'].location.z, J['pelve'].location.y = 92, 21
        gira('pelve', 6); gira('tronco', 12); gira('cabeca', -12, 0, 10)
        for l, s in LADOS:
            gira('coxa_' + l, -62, 21 * -s); gira('joelho_' + l, 58); gira('tornozelo_' + l, 24)
            gira('ombro_' + l, -72, 9 * s); gira('cotovelo_' + l, -34)
        return
    golpe = q.startswith('rastejag')
    n = 0 if golpe else int(q[7:])
    f = 2 * math.pi * (n - 1) / 6 if n else 0
    a = math.cos(f) if n else 0.35      # 1: o braço direito lá na frente; -1: o esquerdo
    J['pelve'].location.z, J['pelve'].location.y = 11 + (1.2 * abs(math.sin(f)) if n else 0), 26
    gira('pelve', 80, 0, 5 * a)
    gira('tronco', -10 if golpe else -5, 0, -9 * a)
    gira('cabeca', -58, 0, 5 * a)
    for l, s in LADOS:
        k = a * s                       # o quanto este braço está na frente
        gira('ombro_' + l, -118 - 34 * k, (20 - 8 * k) * -s)
        gira('cotovelo_' + l, -58 + 44 * k)
        gira('coxa_' + l, 5 - 10 * max(0, -k), (9 + 9 * max(0, -k)) * -s)
        gira('joelho_' + l, 10 + 34 * max(0, -k))
        gira('tornozelo_' + l, 48)
    if golpe:                           # apoiado no cotovelo esquerdo, a mão direita corta rente ao chão
        v = q.endswith('2')
        gira('pelve', 76, 0, 8 if v else -8); gira('tronco', -16, 0, 20 if v else -18); gira('cabeca', -58, 0, 0)
        gira('ombro_dir', -150 if v else -96, 22 if v else -44); gira('cotovelo_dir', -12 if v else -74)
        gira('ombro_esq', -96, 26); gira('cotovelo_esq', -84)


def cauda(J, q):
    if 'cauda' in J:
        n = int(q[-1]) if q.startswith('rasteja') and q[7:].isdigit() else 0
        J['cauda'].rotation_euler = (r(-120 if q == 'levado0' else -188), 0, r(12 * math.sin(2 * math.pi * (n - 1) / 6) if n else 6))
