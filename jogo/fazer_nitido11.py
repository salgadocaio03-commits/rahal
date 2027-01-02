"""Rahal: a barbearia de rua (31/12/2026), nas duas versões, a pequena e a nítida (o jeito de montar está em fazer_nitido5.py).

    LINHAS=4 python3 fazer_nitido11.py cadeira_barbeiro --amostras=11
"""
import math
import random

import fazer_nitido5 as P
from fazer_nitido import malha, pano  # noqa: F401
from fazer_nitido2 import MAD, caixote  # noqa: F401
from fazer_nitido5 import C, an, bl, cv, cx, fs, peca, pote, r, tb

for _nome, _q in {'cadeira_barbeiro': (230, 230, 104, 186, 26)}.items():
    C.PECAS[_nome] = (None, *_q, 1)
fs.COR.update({'vidro_e': '#7fa8b0', 'vidro_ec': '#c4dedc', 'couro_b': '#7a3a2c', 'couro_bc': '#a0543c', 'pano_b': '#e0d4ba', 'aco_v': '#6c6a70', 'aco_vc': '#9a989c', 'aco_ve': '#444248', 'listra_r': '#a63c2c', 'listra_a': '#3c5e7a'})
fs.refaz_paleta()


@peca('cadeira_barbeiro')
def cadeira_barbeiro():
    """Uma cadeira de oficina com assento de couro, um espelho rachado num pau e a tina com as navalhas."""
    rnd = random.Random(411)
    # a cadeira: pé de ferro redondo, assento e encosto de couro costurado
    tb(17, 15, 5, (-30, 0, 2.5), 'aco_ve', lados=18); tb(4.4, 4.4, 26, (-30, 0, 16), 'aco_v', lados=12); tb(7, 7, 4, (-30, 0, 27), 'aco_vc', lados=12)
    cx((44, 38, 9), (-30, 0, 33), 'couro_b', 3.4, dobra=1); cx((38, 30, 3), (-30, -2, 38.4), 'couro_bc', 1.4, dobra=0.6)
    cx((42, 8, 50), (-30, 20, 64), 'couro_b', 3.4, (r(-9), 0, 0), 1); cx((34, 2.4, 40), (-30, 15, 64), 'couro_bc', 1, (r(-9), 0, 0), 0.5); cx((24, 7, 12), (-30, 25, 95), 'couro_b', 3, (r(-9), 0, 0), 0.5)
    for s in (-1, 1):
        cv([(-30 + s * 23, 18, 34), (-30 + s * 25, 16, 52), (-30 + s * 25, -14, 53), (-30 + s * 23, -17, 36)], [2, 2, 2.2, 2], 'aco_v', 8); cx((7, 26, 4.4), (-30 + s * 25, 0, 55.5), 'couro_b', 1.6)
    cx((26, 12, 3), (-30, -27, 11), 'aco_v', 0.8); cv([(-30, -2, 13), (-30, -20, 11)], [2, 2], 'aco_ve', 6)
    malha([(-50, 11, 90), (-36, 9, 92), (-37, 8, 60), (-49, 9, 57)], [(0, 1, 2, 3)], 'pano_b')
    # o pau listrado e o espelho rachado
    for k in range(11):
        tb(4.2, 4.2, 12.2, (44, 12, 6 + k * 12), ('pano_b', 'listra_r', 'pano_b', 'listra_a')[k % 4], lados=12)
    bl(6.4, (44, 12, 139), 'aco_vc', seg=10)
    cx((42, 5, 58), (44, 4, 94), 'madeira_escura', 1.6, dobra=0.5); cx((34, 2, 50), (44, 0.6, 94), 'vidro_e', 0.5)
    malha([(29, -0.8, 110), (40, -0.8, 118), (36, -0.8, 84), (29, -0.8, 76)], [(0, 1, 2, 3)], 'vidro_ec'); malha([(50, -0.8, 118), (56, -0.8, 118), (47, -0.8, 72), (42, -0.8, 72)], [(0, 1, 2, 3)], 'vidro_ec')
    cv([(60, -1, 108), (50, -1, 98), (54, -1, 88), (40, -1, 74)], [0.5, 0.9, 0.7, 0.3], 'aco_ve', 5); cv([(50, -1, 98), (38, -1, 102)], [0.7, 0.3], 'aco_ve', 5)
    # o caixote com a bacia e as navalhas
    caixote(66, -12, 0, 30, 26); tb(11, 8, 6, (62, -14, 30), 'aco_vc', lados=16); an(10.4, 1, (62, -14, 33), 'aco_v'); tb(9, 9, 1, (62, -14, 32), 'vidro_ec', lados=16)
    cv([(74, -22, 28), (78, -8, 28)], [1.6, 1.2], 'couro_b', 6); cv([(78, -8, 28), (80, 2, 29)], [1.8, 0.8], 'aco_vc', 6); pote(56, 2, 9, 4, z=27)


if __name__ == '__main__':
    P.main()
