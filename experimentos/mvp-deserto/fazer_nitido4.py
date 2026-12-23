"""Rahal: as construções nítidas da Arca, das terras distantes e as ruínas (o jeito de montar está em fazer_nitido.py).

    LINHAS=1 python3 fazer_nitido4.py fonte --amostras=11     # só uma
Nas peças de forma complicada (farol, mina, navio, prédio, máquina) a forma é a da peça antiga e o detalhe entra por cima.
Saída: arte/nitido/. NÃO troca nada do que o jogo usa.
"""
import math
import random

import fazer_nitido as N
from fazer_nitido import (C, D, RAIZ, _n, an, arco, bl, capim, cv, cx, fs, lampiao, malha, ondulada, pano, peca,  # noqa: F401
                          pote, r, racha, roupa, tb, tijolos, vaso)
from fazer_nitido2 import (MAD, agua, areia, barrica, caixote, corrente, deitadas, escada_mao, grupo, letras, pedrinhas, pneu, saco,  # noqa: F401
                           tabuas, tambor)
from fazer_nitido3 import engrenagem, fiadas, rocha

fs.COR.update({'casco_b': '#d6cebc', 'casco_s': '#a89e8c', 'casco_f': '#7e7468', 'janela': '#f4c868', 'janela_f': '#3a4250', 'folha': '#6a9648', 'folha_e': '#48703a', 'folha_c': '#94bc60',
               'flor_a': '#c8485a', 'flor_b': '#ece0f0', 'agua_viva': '#5ab0c4', 'espuma': '#d8f0f0', 'azulejo': '#4a86a0', 'azulejo_c': '#8ec0cc', 'azul_e': '#305672', 'marmore_m': '#d8d0bc', 'ouro_e': '#96702c'})
fs.refaz_paleta()
BRANCO = ('marmore', 'marmore', 'marmore_m', 'marmore', 'marmore_sombra')


# ---------- peças de mármore ----------
def blocos(x0, x1, y, z0, z1, rnd, h=14, w=30, mats=BRANCO, fora=None, esp=3):
    """Parede de pedra cortada, em fiadas desencontradas. fora(x, z) diz onde não vai."""
    n = max(1, round((z1 - z0) / h)); h = (z1 - z0) / n
    for j in range(n):
        x = x0 - (w * 0.5 if j % 2 else 0); z = z0 + (j + 0.5) * h
        while x < x1 - 1:
            a, b = max(x, x0), min(x + w, x1); x += w
            if b - a < 3 or (fora and fora((a + b) / 2, z)):
                continue
            cx((b - a - 0.8, esp, h - 0.8), ((a + b) / 2, y - esp / 2 + 0.6 - rnd.uniform(0, 0.5), z), rnd.choice(mats), 0.8)


def cupula(x, y, z, q, ach=0.9, m='tinta_azul', gomos=12, alto=1.0):
    """Cúpula azul em gomos com nervura de ouro e a ponta."""
    bl(q, (x, y, z), m, (1, 1, ach), 28)
    for k in range(gomos):
        a = -math.pi * (k + 0.5) / gomos if gomos < 8 else k / gomos * 6.283
        if math.sin(a) > 0.35:
            continue
        cv([(x + math.cos(a) * q * 1.01 * math.cos(t * 0.157), y + math.sin(a) * q * 1.01 * math.cos(t * 0.157), z + q * ach * 1.01 * math.sin(t * 0.157)) for t in range(11)], [q * 0.028 + 0.5] * 11, 'ouro', 5)
        b = a + 3.1416 / gomos
        for t in (2, 4, 6):   # escama de azulejo claro
            c = math.cos(t * 0.157); bl(q * 0.05, (x + math.cos(b) * q * c, y + math.sin(b) * q * c, z + q * ach * math.sin(t * 0.157)), 'azulejo_c', (1, 1, 0.8), 6)
    an(q, q * 0.06 + 0.6, (x, y, z), 'ouro'); an(q * 0.97, q * 0.05 + 0.4, (x, y, z - q * 0.12), 'marmore')
    t = z + q * ach
    tb(q * 0.16, q * 0.1, q * 0.2, (x, y, t + q * 0.06), 'ouro', lados=10); tb(1.6, 0.6, 26 * alto, (x, y, t + 14 * alto), 'ouro', lados=6); bl(3.6 * alto, (x, y, t + 13 * alto), 'ouro', seg=10); bl(2 * alto, (x, y, t + 21 * alto), 'ouro', seg=8)


def sol(x, y, z, q, m='ouro', raios=12):
    bl(q, (x, y, z), m, (1, 0.35, 1), 18); an(q * 0.72, q * 0.07, (x, y - q * 0.28, z), 'ouro_e', (r(90), 0, 0))
    for k in range(raios):
        a = k / raios * 6.283; c = q * (1.62 if k % 2 == 0 else 1.4)
        cv([(x + math.cos(a) * q * 1.08, y, z + math.sin(a) * q * 1.08), (x + math.cos(a) * c, y, z + math.sin(a) * c)], [q * 0.12, q * 0.03], m, 5)


def estandarte(x, y, z1, z0, w):
    """Pano comprido azul com o sol, barra de ouro e franja."""
    cv([(x - w * 0.62, y, z1), (x + w * 0.62, y, z1)], [1.5, 1.5], 'ouro', 7)
    for s in (-1, 1):
        bl(2.4, (x + s * w * 0.64, y, z1), 'ouro', seg=8)
    n = 7
    for i in range(n):
        cx((w / n + 0.3, 1.4, z1 - z0), (x - w / 2 + (i + 0.5) * w / n, y - 0.7 * math.sin(i * 1.9), (z0 + z1) / 2), 'tinta_azul' if i % 3 else 'azul_e', 0.4)
        cv([(x - w / 2 + (i + 0.5) * w / n, y, z0), (x - w / 2 + (i + 0.5) * w / n, y, z0 - 5)], [1, 0.4], 'ouro', 4)
    for z in (z0 + 4, z1 - 5):
        cx((w, 2.6, 2.4), (x, y - 1, z), 'ouro', 0.3)
    sol(x, y - 2, z0 + (z1 - z0) * 0.62, w * 0.2, raios=10)


def hera(x, y, z, comp, rnd, larg=5):
    """Planta que cai de um vaso ou de um terraço."""
    for k in range(int(comp / 3)):
        bl(rnd.uniform(1.8, 3.2), (x + math.sin(k * 0.9 + x) * larg * 0.5 + rnd.uniform(-larg, larg) * 0.5, y - rnd.uniform(0, 1.6), z - k * 3), ('folha', 'folha_e', 'folha_c', 'folha')[k % 4], (1.2, 0.6, 0.9), 6)
        if k % 5 == 2:
            bl(1.5, (x + rnd.uniform(-larg, larg) * 0.5, y - 2.4, z - k * 3), ('flor_a', 'flor_b')[k % 2], seg=6)


@peca('muro_branco')
def muro_branco():
    """Um lance da muralha da Arca: pedra cortada, faixa de azulejo e ouro, estandartes e as torrinhas de cúpula azul."""
    rnd = random.Random(113)
    cx((460, 54, 188), (0, 2, 94), 'marmore_m', 2, dobra=0.4)
    blocos(-200, 200, -26, 16, 136, rnd, 15, 33)
    cx((400, 8, 16), (0, -28, 8), 'marmore_sombra', 2, dobra=0.5); cx((400, 5, 3), (0, -30, 17), 'marmore', 0.8)
    # faixa: ouro, azulejo em losango, ouro
    cx((404, 6, 22), (0, -27, 150), 'azulejo', 0.8)
    for z in (138, 162):
        cx((406, 9, 4), (0, -28, z), 'ouro', 0.8)
    for i in range(33):
        x = -192 + i * 12; cx((6.4, 1.6, 6.4), (x, -30.6, 150), 'marmore' if i % 2 else 'azulejo_c', 0.4, (0, r(45), 0)); cx((2.6, 2, 2.6), (x, -31.4, 150), 'ouro', 0.2, (0, r(45), 0))
    blocos(-200, 200, -26, 165, 186, rnd, 10.5, 25); cx((408, 62, 5), (0, 0, 188), 'marmore', 1.2)
    # ameias com chapéu
    for i in range(9):
        x = -204 + i * 51
        if abs(x) > 190:
            continue
        cx((30, 56, 20), (x, 0, 200), 'marmore', 1.4); cx((26, 2, 14), (x, -28.6, 199), 'marmore_m', 0.8); cx((34, 60, 4), (x, 0, 212), 'marmore', 1); malha([(x - 15, -29, 214), (x + 15, -29, 214), (x, -14, 220), (x - 15, 28, 214), (x + 15, 28, 214)], [(0, 1, 2), (0, 2, 3), (1, 4, 2)], 'azulejo', liso=False)
        cx((5, 2, 9), (x, -30, 199), 'janela_f', 0.4)
    # pilastras com base e capitel, estandarte entre elas
    for i in range(5):
        x = -184 + i * 92
        if abs(x) > 180:
            continue
        cx((19, 12, 118), (x, -34, 76), 'marmore', 1.4)
        for s in (-4.4, 0, 4.4):
            cx((1.5, 1.6, 98), (x + s, -40.4, 76), 'marmore_sombra', 0.4)
        cx((27, 18, 12), (x, -35, 6), 'marmore_sombra', 1.4, dobra=0.5); cx((23, 16, 6), (x, -35, 15), 'marmore', 1.2); cx((25, 17, 8), (x, -35, 131), 'marmore', 1.2); cx((22, 15, 3), (x, -35, 125), 'ouro', 0.6)
    for x in (-46, 46):
        estandarte(x, -34, 126, 52, 34)
    for x in (-138, 138):   # seteiras com grade
        arco(24, 44, 6, (x, -28, 62), 'marmore_sombra'); arco(17, 38, 5, (x, -30, 64), 'janela_f')
        for q in (-4, 0, 4):
            tb(0.9, 0.9, 34, (x + q, -33.4, 81), 'ouro', lados=6)
        cx((30, 8, 4), (x, -31, 61), 'marmore', 0.8)
    for x, w in ((-104, 5), (18, 4), (112, 5), (-12, 3)):   # água de chuva antiga que marcou a pedra
        cx((w, 0.8, rnd.uniform(16, 34)), (x, -29.3, 122), 'marmore_sombra', 0.4)
    # as torrinhas: uma metade de cada lance; juntas, uma por cima da outra
    for s in (-1, 1):
        x = 0; rt = random.Random(5)
        with grupo((s * 235, 0, 0), (0, 0, 0)):   # 235: o passo do muro no jogo é 470, e a torre de um cai em cima da do vizinho
            RAIZ[0].scale = (0.86, 0.86, 1)
            tb(43, 39, 236, (x, -4, 118), 'marmore_m', lados=30)
            fiadas(x, -4, 14, 192, lambda z: 44.4 - 0.017 * z, rt, 14.8, 24, BRANCO, 0, 5, 0.3); fiadas(x, -4, 206, 236, lambda z: 41.6, rt, 10, 20, BRANCO, 0, 5, 0.3)
            an(45, 5, (x, -4, 6), 'marmore_sombra', esc=(1, 1, 1.6)); an(42.6, 4, (x, -4, 199), 'azulejo', esc=(1, 1, 1.6))
            for z in (191, 207):
                an(43, 2, (x, -4, z), 'ouro')
            for k in range(9):
                a = -math.pi * (k + 0.5) / 9; bl(2.4, (x + math.cos(a) * 46.6, -4 + math.sin(a) * 46.6, 199), 'marmore', seg=8)
            for z in (62, 132):
                arco(17, 34, 6, (x, -47, z), 'marmore_sombra'); arco(11, 29, 5, (x, -49, z + 2), 'janela')
                cx((1.4, 2, 26), (x, -52, z + 15), 'ouro', 0.3); cx((11, 2, 1.4), (x, -52, z + 14), 'ouro', 0.3); cx((22, 7, 3.4), (x, -48, z - 1), 'marmore', 0.8)
            cupula(x, -4, 236, 38, 0.8)


@peca('portao_arca')
def portao_arca():
    """O portão fechado da Arca: pedra cortada, moldura de azulejo, folhas azuis de almofada e cravo, e o sol de ouro em cima."""
    rnd = random.Random(127); F = -40
    cx((380, 74, 298), (0, 3, 149), 'marmore_m', 3, dobra=0.4)
    blocos(-152, 152, F + 3, 16, 242, rnd, 16, 36, fora=lambda x, z: abs(x) < 98 and z < 232); cx((310, 10, 16), (0, F - 1, 8), 'marmore_sombra', 2, dobra=0.5)
    blocos(-190, 190, F + 3, 258, 298, rnd, 13.5, 30, fora=lambda x, z: abs(x) < 34)
    # moldura em degraus
    for w, h, m, d in ((208, 236, 'marmore', 0), (194, 228, 'azulejo', 2.4), (182, 221, 'ouro', 4)):
        cx((w, 5, h), (0, F - d, h / 2), m, 1.6)
    for s in (-1, 1):
        for k in range(17):
            z = 9 + k * 13; cx((6, 1.6, 6), (s * 94, F - 5.4, z), 'marmore' if k % 2 else 'azulejo_c', 0.4, (0, r(45), 0))
    for k in range(13):
        cx((6, 1.6, 6), (-78 + k * 13, F - 5.4, 224.6), 'marmore' if k % 2 else 'azulejo_c', 0.4, (0, r(45), 0))
    cx((172, 6, 216), (0, F - 5, 108), 'portao', 1)
    for s in (-1, 1):   # folhas
        cx((83, 6, 210), (s * 42.4, F - 7, 105), 'tinta_azul', 1)
        for q in range(2):
            for j in range(4):
                x, z, h = s * (22 + q * 40), (22, 72, 136, 188)[j], (30, 50, 50, 32)[j]
                cx((33, 2, h), (x, F - 10.6, z), 'azul_e', 0.8); cx((27, 2.4, h - 7), (x, F - 11.6, z), 'tinta_azul', 1.4)
                bl(4.4 if j in (1, 2) else 3, (x, F - 13, z), 'ouro', (1, 0.5, 1), 10)
                if j in (1, 2):
                    for k in range(8):
                        a = k * 0.785; cv([(x + math.cos(a) * 5.6, F - 13, z + math.sin(a) * 5.6), (x + math.cos(a) * 10, F - 13, z + math.sin(a) * 13)], [0.9, 0.3], 'ouro', 4)
        for z in (42, 104, 166):
            cx((84, 4, 10), (s * 42.4, F - 12, z), 'ouro', 0.8); cx((84, 5, 2), (s * 42.4, F - 12.4, z - 4.6), 'ouro_e', 0.4)
            for i in range(7):
                bl(2, (s * (7 + i * 12), F - 14.6, z + 0.6), 'marmore', (1, 0.7, 1), 8)
        cx((3, 5, 210), (s * 2.2, F - 11, 105), 'ouro', 0.4)
        an(9, 2.2, (s * 15, F - 17, 94), 'ouro', (r(80), 0, 0)); bl(4.6, (s * 15, F - 15, 103), 'ouro_e', (1, 0.8, 1), 10)
    cx((22, 5, 9), (22, F - 13, 121), 'ouro_e', 0.8); cx((17, 5, 4), (22, F - 14.4, 121), 'janela', 0.4)   # a janelinha do guarda
    # verga, dentes e o sol
    cx((388, 86, 5), (0, 0, 244), 'marmore', 1); cx((386, 84, 10), (0, 0, 251), 'ouro', 1.2); cx((392, 88, 4), (0, 0, 258), 'marmore', 1)
    for i in range(29):
        x = -147 + i * 10.5; cx((5, 6, 6), (x, F - 2, 238), 'marmore', 0.8)
    sol(0, F - 5, 279, 17, raios=16)
    for s in (-1, 1):
        for k in range(4):   # rodinhas de azulejo ao lado do sol
            x = s * (54 + k * 24); bl(8, (x, F - 1.4, 278), 'azulejo', (1, 0.3, 1), 14); bl(5, (x, F - 2.6, 278), 'marmore', (1, 0.4, 1), 12); bl(2.4, (x, F - 4, 278), 'ouro', (1, 0.5, 1), 8)
    for i in range(9):   # ameias
        x = -132 + i * 33; cx((21, 40, 17), (x, -14, 308), 'marmore', 1.6); cx((24, 43, 3.4), (x, -14, 317.6), 'azulejo', 0.8)
    # torres
    for s in (-1, 1):
        x = s * 205; rt = random.Random(9 + s)
        tb(55, 49, 340, (x, -6, 170), 'marmore_m', lados=34); fiadas(x, -6, 16, 272, lambda z: 56.6 - 0.0176 * z, rt, 16, 27, BRANCO, 0, 5, 0.3); fiadas(x, -6, 290, 338, lambda z: 51.4, rt, 12, 23, BRANCO, 0, 5, 0.3)
        an(57, 6, (x, -6, 8), 'marmore_sombra', esc=(1, 1, 1.6)); an(53.4, 5, (x, -6, 281), 'azulejo', esc=(1, 1, 1.5))
        for z in (272, 290):
            an(54, 2.4, (x, -6, z), 'ouro')
        for k in range(11):
            a = -math.pi * (k + 0.5) / 11; bl(2.6, (x + math.cos(a) * 58, -6 + math.sin(a) * 58, 281), 'marmore', seg=8)
        for z, h in ((206, 46), (298, 32)):
            arco(24, h, 6, (x, -59 if z < 290 else -56, z), 'marmore_sombra'); arco(17, h - 6, 5, (x, -61.6 if z < 290 else -58.6, z + 2), 'janela'); y = -65 if z < 290 else -62
            cx((1.6, 2, h - 8), (x, y, z + h / 2 - 2), 'ouro', 0.3); cx((17, 2, 1.6), (x, y, z + h * 0.45), 'ouro', 0.3); cx((30, 9, 4), (x, y + 4, z - 1), 'marmore', 1)
        estandarte(x, -66, 184, 72, 40)
        cv([(x - s * 40, -48, 118), (x - s * 46, -58, 122), (x - s * 46, -58, 116)], [1.6, 1.6, 1.4], 'ouro', 6); tb(5, 6.4, 13, (x - s * 46, -58, 106), 'janela', lados=8); tb(7.4, 1.6, 6, (x - s * 46, -58, 115.6), 'ouro', lados=8); tb(4, 6, 3, (x - s * 46, -58, 98.6), 'ouro', lados=8)
        cupula(x, -6, 340, 47, 0.9, alto=1.2)
        for k in range(4):   # vasos com planta no pé
            pass
        tb(9, 13, 19, (s * 124, -62, 9.6), 'marmore', lados=16); an(13, 1.8, (s * 124, -62, 19), 'ouro'); an(9.6, 1.4, (s * 124, -62, 4), 'marmore_sombra')
        for k in range(26):
            a = rnd.uniform(0, 6.28); q = rnd.uniform(0, 11); bl(rnd.uniform(3, 5.4), (s * 124 + math.cos(a) * q, -62 + math.sin(a) * q * 0.7, 24 + rnd.uniform(0, 17) * (1 - q / 15)), ('folha', 'folha_e', 'folha_c')[k % 3], seg=7)
        for k in range(5):
            bl(1.9, (s * 124 - 8 + k * 4, -71, 26 + (k * 7) % 11), ('flor_a', 'ouro')[k % 2], seg=6)
    for i in range(3):
        cx((206 - i * 12, 12, 4), (0, -74 + i * 9, 2 + i * 3), ('marmore_sombra', 'marmore', 'marmore_m')[i], 1)


def nau(x, y, z, L, larg, alt, proa, sem):
    """Um casco que virou andar de palácio: chapas, linhas, janelas com luz, varandinhas, corrimão de ouro."""
    rnd = random.Random(sem); inc = r(rnd.uniform(-1.4, 1.4))
    with grupo((x, y, z), (0, inc, 0)):
        NX, NZ = 72, 10
        def ponto(i, k, lado=-1, d=0):
            u = i / NX * 2 - 1; t = k / NZ; f = max(0.0, u)
            w = larg * max(0.0, 1 - abs(u) ** (3 if u > 0 else 7)) ** 0.7 * (0.55 + 0.45 * t ** 0.5) + d
            return ((u * L + 50 * f ** 3 * t) * proa, lado * w, t * (alt + alt * 0.34 * f ** 2.2))
        for lado in (-1, 1):
            v, f, m = [], [], []
            for i in range(NX + 1):
                v += [ponto(i, k, lado) for k in range(NZ + 1)]
            for i in range(NX):
                for k in range(NZ):
                    a = i * (NZ + 1) + k; q = (a, a + NZ + 1, a + NZ + 2, a + 1); f.append(q if (lado < 0) == (proa > 0) else q[::-1]); p = (i // 6 * 7 + k // 2 * 5 + sem) % 13
                    m.append('casco_f' if k == 0 or p == 3 else 'casco_s' if p in (1, 6, 8) else 'marmore_m' if p in (4, 10) else 'casco_b')
            malha(v, f, m)
        v, f = [], []
        for i in range(NX + 1):
            q = ponto(i, NZ, 1); v += [(q[0], -q[1], q[2] - 3), (q[0], q[1], q[2] - 3)]
        for i in range(NX):
            q = (i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1); f.append(q if proa > 0 else q[::-1])
        malha(v, f, 'casco_s')
        for i in range(6, NX - 3, 6):   # juntas em pé e rebites
            cv([ponto(i, k, -1, 0.6) for k in range(NZ + 1)], [1] * (NZ + 1), 'casco_f', 5)
            for k in range(1, NZ * 2):
                q = ponto(i + 0.35, k / 2, -1, 0.7); bl(1, q, 'casco_f', seg=5)
        for k in (2, 4, 6, 8):
            cv([ponto(i, k, -1, 0.5) for i in range(0, NX + 1, 2)], [0.8] * (NX // 2 + 1), 'casco_f', 4)
        for k, g, m in ((9.4, 3.2, 'ouro'), (10, 2.2, 'marmore'), (7, 1.6, 'ouro')):
            cv([ponto(i, k, -1, 1) for i in range(0, NX + 1, 2)], [g] * (NX // 2 + 1), m, 7)
        for i in range(3, NX - 1, 2):   # corrimão
            q = ponto(i, NZ, -1, -2); tb(0.9, 0.9, 15, (q[0], q[1], q[2] + 7), 'ouro', lados=5)
        cv([(q[0], q[1], q[2] + 15) for q in (ponto(i, NZ, -1, -2) for i in range(3, NX, 2))], [1.3] * len(range(3, NX, 2)), 'ouro', 6)
        for i in range(6, NX - 10, 5):   # janelas em arco na fila de cima, redondas embaixo
            q = ponto(i, 5.4, -1, 0); luz = rnd.random() < 0.62
            arco(15, 26, 5, (q[0], q[1] + 0.6, q[2] - 6), 'marmore'); arco(10, 21, 4, (q[0], q[1] - 2.4, q[2] - 4), 'janela' if luz else 'janela_f'); cx((1.2, 1.6, 17), (q[0], q[1] - 5, q[2] + 4), 'ouro', 0.2); cx((9, 1.6, 1.2), (q[0], q[1] - 5, q[2] + 5), 'ouro', 0.2)
            if (i // 5 + sem) % 4 == 1:   # varandinha com planta
                cx((25, 13, 3), (q[0], q[1] - 6, q[2] - 8), 'marmore', 0.8)
                for s in range(6):
                    tb(0.7, 0.7, 9, (q[0] - 11 + s * 4.4, q[1] - 11.6, q[2] - 2), 'ouro', lados=5)
                cx((25, 1.6, 1.6), (q[0], q[1] - 11.6, q[2] + 3), 'ouro', 0.4); hera(q[0] - 7, q[1] - 13, q[2] - 5, 24, rnd)
            q = ponto(i + 2.4, 3, -1, 0)
            tb(5.4, 5.4, 3, (q[0], q[1] - 0.6, q[2]), 'janela' if rnd.random() < 0.55 else 'janela_f', (r(90), 0, 0), 14); an(6, 1.4, (q[0], q[1] - 2, q[2]), 'ouro', (r(90), 0, 0))
        for _ in range(int(L / 22)):   # ferrugem que desceu das janelas
            i, k = rnd.uniform(4, NX - 8), rnd.uniform(3, 8); q = ponto(i, k, -1, 0.5); cx((rnd.uniform(1.4, 3), 0.8, rnd.uniform(8, 20)), q, 'casco_f', 0.4)


@peca('arca_naves')
def arca_naves():
    """A Arca: cinco naves empilhadas que viraram palácio, com torres de pedra, terraços de jardim, pontes e a cúpula."""
    fs.CAM_D = 1000; rnd = random.Random(4)
    nau(-150, 0, 0, 560, 130, 150, -1, 3); nau(230, 40, 20, 470, 120, 150, 1, 8); nau(40, 30, 190, 520, 116, 140, 1, 14); nau(-120, 40, 350, 400, 100, 126, -1, 21); nau(90, 50, 494, 290, 84, 108, 1, 30)
    # suportes: colunas de pedra com capitel
    for i in range(13):
        x = -560 + i * 92; y = -54 + (i % 3) * 16
        tb(13, 11, 210, (x, y, 100), 'marmore_m', lados=14)
        for z in (30, 90, 150):
            an(12.4, 1.8, (x, y, z), 'ouro' if z == 90 else 'marmore_sombra')
        an(14, 3, (x, y, 200), 'marmore')
    for i in range(9):
        x = -390 + i * 98
        with grupo((x, -46, 270), (0, r((-1) ** i * 13), 0)):
            tb(9, 9, 180, (0, 0, 0), 'casco_s', lados=10)
            for k in range(6):
                an(9.6, 1.4, (0, 0, -75 + k * 30), 'casco_f')
    # torres
    for k, (x, z, h, q) in enumerate(((-520, 110, 250, 40), (560, 130, 300, 44), (-330, 300, 260, 34), (400, 300, 250, 34), (-20, 560, 190, 54))):
        rt = random.Random(20 + k); q2 = q * 0.12 / h
        tb(q - 1, q * 0.88 - 1, h, (x, 6, z + h / 2), 'marmore_m', lados=30); fiadas(x, 6, z + 4, z + h - 36, lambda zz: q - q2 * (zz - z) + 1, rt, 16, 24, BRANCO, 0, 5, 0.25)
        an(q * 0.95, 6, (x, 6, z + h - 26), 'azulejo', esc=(1, 1, 1.4))
        for zz in (z + h - 36, z + h - 16):
            an(q * 0.95, 2.4, (x, 6, zz), 'ouro')
        cupula(x, 6, z + h, q * 0.96, 0.92, alto=1.5)
        for a in range(3):
            for b in range(int(h // 62)):
                t = -math.pi / 2 + (a - 1) * 0.62; R = q * 0.96
                with grupo((x + math.cos(t) * R, 6 + math.sin(t) * R, z + 26 + b * 56), (0, 0, t + math.pi / 2)):
                    arco(16, 30, 5, (0, 0, 0), 'marmore_sombra'); arco(10, 25, 4, (0, -2.6, 2), 'janela' if (a + b + k) % 3 else 'janela_f'); cx((1.2, 1.6, 22), (0, -5, 13), 'ouro', 0.2); cx((20, 6, 3), (0, -2, -1), 'marmore', 0.6)
        if k in (0, 1):
            estandarte(x, 6 - q - 5, z + h - 44, z + h - 146, q * 0.8)
    # terraços: piso, balaústres, jardim, trepadeira
    for k, (x, y, z, w) in enumerate(((-300, -112, 158, 250), (190, -106, 172, 280), (330, -84, 336, 210), (-190, -78, 480, 210), (70, -62, 610, 170))):
        cx((w, 60, 12), (x, y, z), 'marmore', 2); cx((w + 6, 6, 5), (x, y - 31, z + 3), 'ouro', 0.8); cx((w + 4, 64, 3), (x, y, z - 7), 'marmore_sombra', 0.8)
        for i in range(int(w // 9)):
            bx = x - w / 2 + 5 + i * 9; tb(1.9, 1.5, 12, (bx, y - 28, z + 12), 'marmore', lados=8); bl(2.4, (bx, y - 28, z + 11), 'marmore', seg=7)
        cx((w, 5, 3.4), (x, y - 28, z + 19), 'marmore', 0.8)
        for i in range(5):
            cx((6, 10, 14), (x - w / 2 + (i + 0.5) * w / 5, y - 26, z - 13), 'marmore_sombra', 1.4)
        for i in range(int(w // 17)):   # copas de folha miúda
            bx, by, q = x - w / 2 + 10 + i * 17, y - 8 + rnd.uniform(-9, 6), rnd.uniform(9, 16)
            if i % 4 == 2:   # um arbusto alto, podado
                tb(1.6, 1.4, 16, (bx, by, z + 14), 'madeira_escura', lados=6)
                for j in range(5):
                    bl(10 - j * 1.7, (bx, by, z + 20 + j * 8), ('folha_e', 'folha', 'folha_c')[j % 3], (1, 1, 0.8), 9)
                continue
            for _ in range(20):
                a, d = rnd.uniform(0, 6.28), rnd.uniform(0, q); bl(rnd.uniform(3, 5.4), (bx + math.cos(a) * d, by + math.sin(a) * d * 0.7, z + 12 + (q - d) * 0.9 + rnd.uniform(0, 4)), ('folha', 'folha_e', 'folha_c')[_ % 3], seg=6)
            for _ in range(3):
                bl(1.8, (bx + rnd.uniform(-9, 9), by - q * 0.7, z + 17 + rnd.uniform(0, 9)), ('flor_a', 'flor_b', 'ouro')[_], seg=6)
        for i in range(int(w // 34)):
            hera(x - w / 2 + 16 + i * 34, y - 34, z + 2, rnd.uniform(30, 66), rnd, 9)
    # pontes e escadas entre as naves, com gente que não aparece: roupa, lanterna, bandeirinhas
    for (x0, z0), (x1, z1), y in (((-420, 196), (-250, 330), -98), ((120, 366), (250, 340), -92), ((-60, 505), (60, 604), -76), ((420, 206), (300, 330), -100)):
        n = 13
        for i in range(n):
            t = (i + 0.5) / n; cx((abs(x1 - x0) / n + 1.6, 22, 3), (x0 + (x1 - x0) * t, y, z0 + (z1 - z0) * t - math.sin(t * 3.14) * 6), ('marmore', 'marmore_m')[i % 2], 0.6)
            if i % 2 == 0:
                tb(0.9, 0.9, 13, (x0 + (x1 - x0) * t, y - 11, z0 + (z1 - z0) * t - math.sin(t * 3.14) * 6 + 7), 'ouro', lados=5)
        cv([(x0 + (x1 - x0) * i / 10, y - 11, z0 + (z1 - z0) * i / 10 - math.sin(i * 0.314) * 6 + 14) for i in range(11)], [1.4] * 11, 'ouro', 6)
    for x0, z0, x1, z1 in ((-480, 330, -330, 420), (-300, 520, -70, 640), (20, 690, 180, 600), (400, 520, 230, 600)):
        for i in range(21):
            t = i / 20
            if i < 20:
                a = [(x0 + (x1 - x0) * q, -72, z0 + (z1 - z0) * q - math.sin(q * 3.14) * 20) for q in (t, t + 0.05)]; cv(a, [0.7, 0.7], 'ouro_e', 4)
            if i % 2:
                p = (x0 + (x1 - x0) * t, z0 + (z1 - z0) * t - math.sin(t * 3.14) * 20); malha([(p[0] - 4, -73, p[1]), (p[0] + 4, -73, p[1]), (p[0], -73, p[1] - 10)], [(0, 1, 2)], ('tinta_azul', 'ouro', 'marmore')[i % 3], liso=False)
    # escadaria, tapete, e a porta grande que não abre
    for i in range(18):
        cx((300 - i * 4.5, 10, 4.6), (0, -254 + i * 7.5, 2.2 + i * 4), ('marmore', 'marmore_m')[i % 2], 0.7); cx((66, 10.4, 5), (0, -254.4 + i * 7.5, 2.4 + i * 4), 'tinta_azul', 0.5); cx((3, 10.6, 5.2), (-30, -254.4 + i * 7.5, 2.5 + i * 4), 'ouro', 0.3); cx((3, 10.6, 5.2), (30, -254.4 + i * 7.5, 2.5 + i * 4), 'ouro', 0.3)
    for s in (-1, 1):
        for i in range(5):   # pedestais com lampião
            x, y, z = s * (147 - i * 9), -250 + i * 28, i * 15; cx((15, 15, 26), (x, y, z + 13), 'marmore', 1.2); cx((18, 18, 4), (x, y, z + 27), 'ouro' if i % 2 == 0 else 'marmore', 0.8)
            if i % 2 == 0:
                tb(1.8, 1.4, 24, (x, y, z + 40), 'ouro', lados=7); bl(6, (x, y, z + 57), 'janela', (1, 1, 1.2), 10); tb(7, 1, 5, (x, y, z + 65), 'ouro', lados=8)
            else:
                for k in range(14):
                    a = k * 2.4; bl(4, (x + math.cos(a) * k * 0.6, y + math.sin(a) * k * 0.5, z + 33 + (14 - k)), ('folha', 'folha_c', 'folha_e')[k % 3], seg=6)
    cx((190, 26, 210), (0, -122, 150), 'marmore', 3); blocos(-94, 94, -134, 60, 250, rnd, 16, 32, fora=lambda x, z: abs(x) < 66 and z < 232)
    for w, h, m, d in ((134, 178, 'marmore', 0), (124, 172, 'azulejo', 2), (116, 167, 'ouro', 4)):
        cx((w, 5, h), (0, -136 - d, 58 + h / 2), m, 1.6)
    cx((108, 8, 160), (0, -141, 140), 'tinta_azul', 1.4)
    for s in (-1, 1):
        for j, (z, h) in enumerate(((78, 28), (115, 32), (165, 32), (203, 26))):
            for q in (15, 39):
                cx((20, 2, h), (s * q, -146, z), 'azul_e', 0.7); cx((15, 2, h - 6), (s * q, -147, z), 'tinta_azul', 1); bl(2.6, (s * q, -148.4, z), 'ouro', (1, 0.5, 1), 8)
        an(6, 1.5, (s * 9, -151, 128), 'ouro', (r(80), 0, 0)); estandarte(s * 150, -140, 266, 82, 46)
    for z in (96, 140, 185):
        cx((110, 4, 7), (0, -148, z), 'ouro', 0.8)
        for i in range(9):
            bl(1.7, (-50 + i * 12.5, -150.6, z), 'marmore', seg=7)
    cx((3, 5, 160), (0, -148, 140), 'ouro', 0.4); cx((204, 34, 7), (0, -124, 256), 'ouro', 1); cx((196, 30, 6), (0, -124, 262), 'marmore', 1); sol(0, -142, 243, 11, raios=14)
    for i in range(24):   # areia branca e plantas no pé do casco
        x = rnd.choice((-1, 1)) * rnd.uniform(190, 640); bl(rnd.uniform(4, 9), (x, -120 - rnd.uniform(0, 14), 3), ('folha_e', 'folha', 'folha_c')[i % 3], (1.3, 0.8, 0.8), 7)


@peca('fonte')
def fonte():
    """A fonte da praça: três bacias de mármore com azulejo e ouro, e a água que ninguém de fora pode beber."""
    rnd = random.Random(131)
    tb(179, 179, 5, (0, 0, 2.5), 'marmore_sombra', lados=48); tb(174, 170, 26, (0, 0, 14), 'marmore_m', lados=48)
    for k in range(44):   # painéis da borda: pedra e azulejo
        a = k / 44 * 6.283
        if math.sin(a) > 0.3:
            continue
        x, y = math.cos(a), math.sin(a)
        cx((22, 3, 17), (x * 173.4, y * 173.4, 14), 'marmore' if k % 2 else 'azulejo', 0.8, (0, 0, a + 1.571))
        if k % 2 == 0:
            cx((8, 2, 8), (x * 175.4, y * 175.4, 14), 'marmore', 0.4, (0, r(45), a + 1.571)); cx((3.6, 2, 3.6), (x * 176.4, y * 176.4, 14), 'ouro', 0.3, (0, r(45), a + 1.571))
        else:
            bl(3, (x * 175.4, y * 175.4, 14), 'ouro', (1, 1, 1), 8)
    for k in range(40):   # beirada em pedras
        a = (k + 0.5) / 40 * 6.283; cx((26, 17, 6), (math.cos(a) * 168, math.sin(a) * 168, 28), rnd.choice(BRANCO), 1.4, (0, 0, a + 1.571))
    an(173, 1.8, (0, 0, 24), 'ouro'); an(160, 1.6, (0, 0, 30), 'ouro')
    tb(159, 159, 3, (0, 0, 27), 'agua_viva', lados=48)
    for q, m in ((58, 'espuma'), (74, 'azulejo_c'), (98, 'espuma'), (122, 'azulejo_c'), (142, 'azulejo_c')):   # ondas em pedaços
        for k in range(16):
            a0 = k / 16 * 6.283 + rnd.uniform(0, 0.2); c = rnd.uniform(0.12, 0.28)
            cv([(math.cos(a0 + c * i / 4) * q, math.sin(a0 + c * i / 4) * q, 28.6) for i in range(5)], [0.3, 1.1, 1.3, 1.1, 0.3], m, 4)
    for k in range(15):   # moedas no fundo e pétalas em cima
        a, q = rnd.uniform(3.3, 6.1), rnd.uniform(96, 150); tb(2, 2, 0.8, (math.cos(a) * q, math.sin(a) * q, 28.8), 'ouro', lados=8)
    for k in range(9):
        a, q = rnd.uniform(3.2, 6.2), rnd.uniform(80, 150); bl(2.2, (math.cos(a) * q, math.sin(a) * q, 29.4), ('flor_a', 'flor_b')[k % 2], (1.3, 0.9, 0.4), 6)
    def bacia(z, q0, q1, h, ag):
        tb(q0, q1, h, (0, 0, z), 'marmore', lados=40)
        for k in range(28):   # gomos esculpidos por baixo
            a = k / 28 * 6.283
            if math.sin(a) < 0.3:
                cv([(math.cos(a) * (q0 + 1), math.sin(a) * (q0 + 1), z - h / 2), (math.cos(a) * ((q0 + q1) / 2 + 1.6), math.sin(a) * ((q0 + q1) / 2 + 1.6), z), (math.cos(a) * (q1 + 0.6), math.sin(a) * (q1 + 0.6), z + h / 2 - 1)], [1, 1.8, 2.2], 'marmore_m' if k % 2 else 'marmore_sombra', 5)
        an(q1, 3.4, (0, 0, z + h / 2 + 1), 'marmore'); an(q1 + 1, 1.5, (0, 0, z + h / 2 - 3), 'ouro'); tb(ag, ag, 2, (0, 0, z + h / 2 + 1.4), 'agua_viva', lados=40)
        for k in range(8):
            a0 = k * 0.785; cv([(math.cos(a0 + 0.09 * i) * ag * 0.72, math.sin(a0 + 0.09 * i) * ag * 0.72, z + h / 2 + 2.6) for i in range(5)], [0.3, 1, 1.2, 1, 0.3], 'espuma', 4)
    def fuste(z0, z1, a0, a1):
        tb(a0, a1, z1 - z0, (0, 0, (z0 + z1) / 2), 'marmore_m', lados=20)
        for k in range(16):
            a = k / 16 * 6.283; cv([(math.cos(a) * a0, math.sin(a) * a0, z0), (math.cos(a) * a1, math.sin(a) * a1, z1)], [1.9, 1.5], 'marmore', 5)
    fuste(28, 92, 25, 18); an(27, 4, (0, 0, 31), 'marmore'); an(20, 2.4, (0, 0, 84), 'ouro')
    bacia(96, 36, 92, 22, 86); fuste(107, 157, 15, 11); an(17, 3, (0, 0, 110), 'marmore'); an(12.6, 1.8, (0, 0, 150), 'ouro')
    bacia(162, 18, 48, 15, 43)
    tb(9, 6, 12, (0, 0, 175), 'marmore', lados=14); bl(13, (0, 0, 187), 'ouro', seg=18); an(13, 1.4, (0, 0, 187), 'ouro_e'); tb(3.4, 2, 8, (0, 0, 202), 'ouro', lados=10)
    for k in range(9):   # o jato, abrindo em cima
        a = k / 9 * 6.283; cv([(0, 0, 205), (math.cos(a) * 3, math.sin(a) * 3, 217), (math.cos(a) * 11, math.sin(a) * 11, 218), (math.cos(a) * 19, math.sin(a) * 19, 205), (math.cos(a) * 24, math.sin(a) * 24, 176)], [1.9, 1.7, 1.5, 1.2, 0.8], 'espuma' if k % 2 else 'agua_viva', 5)
    for i in range(26):   # a água que cai de bacia em bacia
        a = i / 26 * 6.283; x, y = math.cos(a), math.sin(a); g = rnd.uniform(1.4, 2.6)
        cv([(x * q, y * q, z) for q, z in ((92, 110), (98, 107), (103, 92), (107, 66), (109, 29))], [g, g, g * 0.9, g * 0.8, g * 0.7], 'espuma' if i % 3 == 0 else 'agua_viva' if i % 3 == 1 else 'azulejo_c', 5)
        bl(3.4, (x * 109, y * 109, 29.4), 'espuma', (1.4, 1.2, 0.6), 7)
        if i % 2 == 0:
            cv([(x * q, y * q, z) for q, z in ((48, 172), (53, 169), (58, 150), (61, 108))], [1.7, 1.7, 1.4, 1], 'espuma' if i % 4 else 'agua_viva', 5); bl(2.4, (x * 61, y * 61, 109), 'espuma', (1.4, 1.2, 0.6), 7)
    for k in range(4):   # quatro bicas de cabeça de peixe na borda da bacia
        a = -2.6 + k * 0.68; x, y = math.cos(a), math.sin(a); bl(6, (x * 93, y * 93, 100), 'ouro', (1, 1, 0.9), 12); bl(1.4, (x * 98 - y * 3, y * 98 + x * 3, 102), 'azul_e', seg=6)


# ---------- terras distantes ----------
@peca('farol')
def farol():
    """O Farol Tombado, com a pintura descascada, a pedra à mostra e o que caiu lá de dentro."""
    D.farol(RAIZ[0]); rnd = random.Random(137)
    fiadas(-262, 10, 2, 48, lambda z: 59.4 - 0.12 * z, rnd, 11.4, 19, BRANCO, 0.05, 4, 0.3); fiadas(-262, 10, 50, 82, lambda z: 53.4 - 0.1 * (z - 50), rnd, 10.6, 17, ('telha', 'telha', 'tijolo_e', 'marmore_sombra'), 0.1, 4, 0.3)
    an(61, 4, (-262, 10, 4), 'ruina', esc=(1, 0.96, 1.4))
    # a porta do farol: batente, folha aberta, degrau
    arco(34, 48, 5, (-262, -50, 8), 'ruina'); arco(25, 42, 4, (-262, -53, 8), 'porta_escura')
    for i in range(9):
        a = math.pi * (i + 0.5) / 9; cx((5.4, 3, 7), (-262 + math.cos(a) * 18, -54, 38 + math.sin(a) * 18), ('ruina', 'marmore', 'ruina_escura')[i % 3], 0.8, (0, -a + 1.57, 0))
    with grupo((-250, -57, 6), (0, 0, r(-52))):
        tabuas(0, 22, 0, 1, 39, rnd, 5.4, ('casco_claro', 'casco', 'madeira')); cx((22, 1.6, 3), (11, -2, 11), 'ferrugem', 0.4); cx((22, 1.6, 3), (11, -2, 30), 'ferrugem', 0.4)
    cx((42, 15, 5), (-262, -62, 2.4), 'ruina_escura', 1.6, dobra=1)
    # a torre caída: emendas, tijolo à mostra, ferrugem, vigas saindo da quebra
    for q, (x0, y0, comp, r0, r1, giro) in enumerate(((-92, -6, 168, 45, 40, -5), (104, 14, 178, 39, 32, 7))):
        with grupo((x0, y0, 26), (0, r(90 + 2 * (1 - 2 * q)), r(giro))):
            for i in range(6):
                R = r0 + (r1 - r0) * i / 5; an(R + 0.3, 1.1, (0, 0, -comp / 2 + comp * i / 5), 'ruina_escura')
            for i in range(11):   # juntas compridas, só do lado que se vê (cima é -x, frente é -y)
                a = 3.14 + i * 0.16; t0 = rnd.uniform(-0.48, 0.1); t1 = t0 + rnd.uniform(0.15, 0.4); f = lambda t: r0 + (r1 - r0) * (t + 0.5) + 0.2
                cv([(math.cos(a) * f(t), math.sin(a) * f(t), comp * t) for t in (t0, (t0 + t1) / 2, t1)], [0.5] * 3, 'ruina_escura', 4)
            for i in range(5):   # reboco caído com o tijolo por baixo
                a = 3.14 + rnd.uniform(0.15, 1.5); t = rnd.uniform(-0.42, 0.42); R = r0 + (r1 - r0) * (t + 0.5)
                for j in range(3):
                    for k in range(3 - abs(j - 1)):
                        b = a + (j - 1) * 0.13; cx((4.4, 1.6, 9), (math.cos(b) * R, math.sin(b) * R, comp * t + (k - 1) * 10 + (j % 2) * 5), ('tijolo_e', 'ruina', 'telha')[(j + k) % 3], 0.6, (0, 0, b + 1.57))
            for i in range(8):   # riscos da tinta que desceu
                a = 3.2 + i * 0.19; t = rnd.uniform(-0.4, 0.4); R = r0 + (r1 - r0) * (t + 0.5) + 0.3; bl(1, (math.cos(a) * R, math.sin(a) * R, comp * t), ('marmore_sombra', 'tijolo_e')[i % 2], (rnd.uniform(1.6, 4), rnd.uniform(1.6, 4), rnd.uniform(5, 12)), 8)
            for i in range(6):
                a = i * 1.05; cv([(math.cos(a) * r0 * 0.86, math.sin(a) * r0 * 0.86, -comp / 2), (math.cos(a) * r0 * 0.9, math.sin(a) * r0 * 0.9, -comp / 2 - rnd.uniform(7, 14))], [1, 0.7], 'ferrugem', 5)
    # lente: anéis de vidro; tela rasgada; corrente
    with grupo((214, 32, 30), (0, r(96), r(12))):
        for i in range(5):
            q = 15 - abs(i - 2) * 2.2; an(q + 0.6, 1.3, (0, 0, 16 + i * 5), 'vidro_raio2' if i % 2 else 'ouro')
        for i in range(8):
            a = i * 0.785; cv([(math.cos(a) * 32 * math.cos(t * 0.3), math.sin(a) * 32 * math.cos(t * 0.3), 50 + 23 * math.sin(t * 0.3)) for t in range(6)], [1.1] * 6, 'ferrugem', 5)
        an(44, 1.6, (0, 0, -18), 'ferrugem'); an(28, 1.4, (0, 0, 48), 'metal'); an(28, 1.4, (0, 0, 4), 'metal')
    for i in range(17):   # tijolos e trapos espalhados
        cx((9, 5.4, 4.4), (rnd.uniform(-230, 240), rnd.uniform(-68, -50), 2.4), ('telha', 'marmore', 'ruina', 'marmore_sombra')[i % 4], 0.8, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3))
    escada_mao(-196, -54, -26, 0, 74, 13, 'madeira', 'galho'); capim(((-330, -200), (-60, 60)), -44, 26, rnd)
    for x in (-14, 194):   # ninho de gaivota do deserto no alto
        for i in range(16):
            a = i * 0.4; cv([(x + math.cos(a) * 8, 6 + math.sin(a) * 6, 68), (x + math.cos(a + 1) * 9, 6 + math.sin(a + 1) * 7, 70 + i % 3)], [0.8, 0.5], ('galho', 'palha_t')[i % 2], 4)
        for i in range(3):
            bl(2.4, (x - 3 + i * 3, 5, 71), 'marmore', (0.9, 0.9, 1.2), 8)


@peca('boca_mina')
def boca_mina():
    """A Mina Funda: o cavalete amarrado, a roda, a escada que some no escuro, e o vagonete de sal rosa."""
    D.boca_mina(RAIZ[0]); rnd = random.Random(139)
    for i in range(9):   # tábuas em volta da boca, gastas
        cx((14, 13, 3), (-60 + i * 15, -40, 25.4), rnd.choice(MAD), 0.7, (0, 0, r(rnd.uniform(-3, 3))), 0.5); cx((14, 13, 3), (-60 + i * 15, 40, 25.4), rnd.choice(MAD), 0.7, (0, 0, r(rnd.uniform(-3, 3))), 0.5)
    for i in range(5):
        for s in (-1, 1):
            cx((13, 12, 3), (s * 68, -24 + i * 12, 25.4), rnd.choice(MAD), 0.7, (0, 0, r(rnd.uniform(-3, 3))), 0.5)
            bl(1, (s * 68, -24 + i * 12, 27.4), 'ferro_escuro', seg=6)
    for i in range(9):
        bl(1, (-60 + i * 15, -40, 27.4), 'ferro_escuro', seg=6)
    for i in range(14):   # tábuas da parede do poço
        cx((8, 2, 12), (-54 + i * 8.4, 32, 19), rnd.choice(('madeira_escura', 'casca_escura', 'madeira')), 0.5)
    for s in (-1, 1):   # escada que desce no escuro
        cv([(-40 + s * 7, 26, 44), (-40 + s * 7, 20, 16)], [1.6, 1.4], 'galho', 6)
    for i in range(4):
        cx((14, 2, 2), (-40, 25 - i * 2, 40 - i * 7), 'madeira', 0.5)
    # cavalete: cordas nas juntas, chapas, parafusos, polias
    for x in (-1, 1):
        for y in (-1, 1):
            for z, m in ((84, 'corda'), (152, 'corda'), (208, 'ferro_escuro')):
                t = (z - 10) / 214; px, py = x * (60 * 0.83 + 11 * (1 - 2 * t)), y * (36 * 0.55 + 16.7 * (1 - 2 * t))
                for q in range(3):
                    an(7.4, 1.1, (px, py, z - 3 + q * 2.6), m)
    for s in (-1, 1):   # xis de travamento na frente
        cv([(-54 * s, -31, 90), (48 * s, -21, 150)], [2.6, 2.4], 'galho', 7)
    an(5, 1, (0, -27, 119), 'corda', (r(80), 0, 0))
    with grupo((0, -8, 222), (r(90), 0, 0)):
        an(34, 1.8, (0, 0, 5), 'ferrugem_clara'); an(34, 1.8, (0, 0, -5), 'ferrugem_clara'); tb(7, 7, 16, (0, 0, 0), 'ferro_escuro', lados=14); bl(3, (0, 0, 9), 'metal', seg=8)
        for k in range(8):
            a = k * 0.785; bl(1.5, (math.cos(a) * 34, math.sin(a) * 34, 6.4), 'metal', seg=6)
    cx((86, 26, 3), (0, 0, 240), 'ch_fer', 0.8, (r(7), 0, r(1))); cx((90, 3, 4), (0, -13, 238), 'madeira_escura', 0.6)
    for k in range(5):
        an(2.6, 0.5, (33, -8, 60 + k * 34), 'corda')
    for z in (34, 48):
        an(15, 1, (33, -8, z), 'ferro_escuro')
    bl(9, (33, -8, 55), 'coral_rosa', (1.3, 1.3, 0.5), 10); lampiao(-52, -34, 96)
    # guincho de mão
    cx((8, 8, 30), (96, -34, 28), 'madeira_escura', 0.8); cx((8, 8, 30), (130, -34, 28), 'madeira_escura', 0.8); tb(6, 6, 34, (113, -34, 40), 'madeira', (0, r(90), 0), 12)
    for k in range(7):
        an(6.8, 1.1, (102 + k * 3.4, -34, 40), 'corda', (0, r(90), 0))
    cv([(113, -34, 46), (70, -20, 130), (32, -10, 254)], [0.9] * 3, 'corda', 4); cv([(134, -34, 40), (140, -34, 40), (141, -42, 32), (148, -42, 32)], [1.4] * 4, 'ferro_escuro', 6)
    # vagonete: rebites, cinta, sal até a borda
    for i in range(8):
        for z in (19, 37):
            bl(1.1, (-192 + i * 7.4, -76.6, z), 'ferro_escuro', seg=6)
    for x in (-184, -148):
        an(8, 1.2, (x, -81, 11), 'metal', (r(90), 0, 0)); bl(2.2, (x, -81.4, 11), 'ferrugem', seg=8)
        for k in range(3):
            cx((14, 1, 1.6), (x, -81, 11), 'metal', 0.2, (0, r(k * 60), 0))
    an(4, 1.2, (-134, -59, 24), 'ferro_escuro', (0, r(90), 0))
    for k in range(34):
        rocha(rnd.uniform(3, 6), (-190 + rnd.uniform(0, 48), -59 + rnd.uniform(-13, 13), 47 + rnd.uniform(0, 6)), ('coral_rosa', 'flor', 'marmore')[k % 3], (1, 1, 0.8), k % 9)
    # cristais de sal nos montes, picaretas, sacos, tabuleta sem letra
    for cx0, cy0, n in ((126, 30, 9), (-140, 36, 8), (170, -20, 6), (-100, 60, 5)):
        for k in range(n):
            x, y = cx0 + rnd.uniform(-34, 34), cy0 + rnd.uniform(-16, 12); h = rnd.uniform(12, 30); a = rnd.uniform(-0.5, 0.5); tb(4.6, 0.8, h, (x, y, 28 + h * 0.3), ('marmore', 'coral_rosa', 'marmore', 'flor')[k % 4], (rnd.uniform(-0.3, 0.3), a, 0), 6)
    for x, a in ((78, 9), (88, -7)):
        cv([(x, -50, 3), (x + a, -42, 46)], [1.6, 1.5], 'madeira', 6); cv([(x + a - 13, -44, 43), (x + a, -42, 47), (x + a + 13, -44, 43)], [0.5, 2, 0.5], 'metal', 6)
    saco(152, -54, 0, 11, 'pano', 'coral_rosa'); saco(170, -48, 0, 10, 'lona_tenda'); barrica(-94, -58, 0, 22, 9)


@peca('maquina_parada')
def maquina_parada():
    """A máquina de antes da Secagem: chapas rebitadas, relógios quebrados, engrenagem dentada e o guindaste com a corrente."""
    D.maquina_parada(RAIZ[0]); rnd = random.Random(149)
    RAIZ[0].location.x -= 11   # a argola do guindaste saía cortada na beirada (na antiga também)
    with grupo((-26, 34, 46), (0, r(7), r(-16))):
        for x in (-78, -22, 26, 74):   # emendas com rebite duplo
            for k in range(20):
                q = 2.6 + k * 0.14; bl(1.3, (x, math.cos(q) * 61, math.sin(q) * -61 if False else math.sin(math.pi - q + 0.6) * 61), 'metal', seg=6)
        for z, m in ((1.9, 'ch_esc'), (2.5, 'ch_verm'), (2.9, 'ch_lata')):   # chapas de remendo
            x = {1.9: -60, 2.5: 20, 2.9: 62}[z]
            with grupo((x, math.cos(z) * 61, math.sin(z) * 61), (r(90 - math.degrees(math.pi - z)) * -1 if False else -(math.pi - z) + r(90) - r(90), 0, 0)):
                cx((30, 2.4, 26), (0, 0, 0), m, 1, dobra=0.6)
                for s in (-1, 1):
                    for t in (-1, 0, 1):
                        bl(1.3, (t * 12, -1.8, s * 10), 'ferro_escuro', seg=6)
        for i, (x, q) in enumerate(((-14, 6), (8, 8), (30, 5))):   # relógios
            a = 2.55; y, z = math.cos(a) * 62, math.sin(a) * 62
            with grupo((x - 2, y, z), (r(56), 0, 0)):
                tb(q + 1.6, q + 1.6, 6, (0, 0, 0), 'ferro_escuro', lados=18); tb(q, q, 1, (0, 0, 3.2), 'reboco_branco', lados=18); an(q + 0.8, 1.1, (0, 0, 3.4), 'ouro'); cx((1.1, q * 1.4, 0.8), (0, 0, 4), 'pimenta', 0.2, (0, 0, r(40 + i * 70)))
    with grupo((-112, -56, 34), (r(68), 0, r(24))):
        an(54, 2.4, (0, 0, 8), 'ferrugem_clara'); an(44, 1.8, (0, 0, 7), 'escoria'); an(13, 2, (0, 0, 10), 'metal'); bl(6, (0, 0, 11), 'ferro_escuro', (1, 1, 0.5), 12)
        for k in range(12):
            a = k * 0.5236; bl(2, (math.cos(a) * 54, math.sin(a) * 54, 9), 'metal', seg=7)
        for k in range(3):
            cx((92, 3, 3), (0, 0, 5), 'ferrugem_clara', 0.6, (0, 0, r(k * 30)))
    with grupo((84, 20, 0), (r(-4), r(24), 0)):
        for x, y in ((-13, -13), (13, -13)):
            for k in range(8):
                z = 6 + k * 31; cx((9, 1.6, 9), (x, y - 4, z), 'ch_fer', 0.5)
                for a in (-2.4, 2.4):
                    bl(0.9, (x + a, y - 5, z + a), 'ferro_escuro', seg=5)
        for k in range(8):
            cx((30, 3, 3), (0, -13, 20 + k * 30), 'ferrugem', 0.5)
        with grupo((4, -8, 242), (r(90), 0, 0)):
            an(20, 2.6, (0, 0, 0), 'ferrugem_clara'); tb(6, 6, 5, (0, 0, 2), 'ferro_escuro', lados=12); bl(2.6, (0, 0, 5), 'metal', seg=8)
        for x, z in ((3, 100), (9, 172)):
            cx((13, 1.2, 16), (x, -19, z), ('toldo', 'pano_azul')[z > 120], 0.4, (0, r(6), 0), 1)
    t = (84 + 252 * math.sin(r(24)) + 18, 10, 252 * math.cos(r(24)))
    corrente((t[0] + 1, 8, t[2] - 8), (t[0], 8, t[2] - 112), 0, 'ferrugem', 1.3, 6); cx((13, 9, 16), (t[0], 10, t[2] - 108), 'ocre', 2, dobra=0.7); an(3.4, 1, (t[0], 5, t[2] - 108), 'ferro_escuro', (r(90), 0, 0))
    # canos, válvula, mangueira na areia, parafusos, um ninho na chaminé
    cv([(-90, -34, 58), (-98, -40, 40), (-60, -56, 14), (-10, -62, 5), (40, -70, 3), (72, -62, 3)], [4.4, 4.4, 4.2, 4, 4, 4.4], 'borracha', 9); an(5.4, 1.4, (72, -62, 3), 'metal', (0, r(90), 0))
    an(9, 1.7, (32, -40, 92), 'pimenta', (r(80), 0, 0)); tb(1.8, 1.8, 14, (32, -34, 92), 'ferro_escuro', (r(90), 0, 0), 6)
    for k in range(3):
        cx((17, 1.6, 2), (32, -40, 92), 'pimenta', 0.3, (0, r(k * 60), 0))
    for i in range(14):
        x, y = rnd.uniform(-60, 170), rnd.uniform(-74, -50); tb(2.6, 2.6, 2, (x, y, 3), ('metal', 'ferrugem')[i % 2], (rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0), 6)
    for i in range(18):
        a = i * 0.7; cv([(-48 + math.cos(a) * 13, 24 + math.sin(a) * 9, 134), (-48 + math.cos(a + 1.2) * 15, 24 + math.sin(a + 1.2) * 11, 137 + i % 3)], [0.9, 0.5], ('galho', 'palha_t', 'palha_e')[i % 3], 4)
    capim(((-80, 60),), -56, 24, rnd)


@peca('cais')
def cais():
    """O cais que ficou alto e seco: tábuas soltas, estacas com craca, cordas, rede pendurada e a caixa de ferro."""
    rnd = random.Random(151)
    for i in range(24):   # tabuado, com as mesmas falhas de antes
        if i // 2 in (4, 9):
            continue
        x = -156 + i * 13.5; g = i // 2
        with grupo((x, rnd.uniform(-2.4, 2.4), 74), (0, r((g % 3) - 1), r((g % 4) - 1.5 + rnd.uniform(-1, 1)))):
            cx((12.6, 96 - rnd.uniform(0, 9), 5), (0, 0, 0), rnd.choice(('madeira', 'casco_claro', 'casco_claro', 'madeira_escura', 'galho')), 0.7, dobra=0.5)
            for y in (-40, 40):
                bl(0.9, (rnd.uniform(-2, 2), y, 2.8), 'ferro_escuro', seg=6)
            cv([(rnd.uniform(-3, 3), -36, 2.7), (rnd.uniform(-3, 3), 0, 2.8), (rnd.uniform(-3, 3), 34, 2.7)], [0.35] * 3, 'casco', 4)
    for y in (-40, 40):
        cv([(-160, y, 67), (0, y, 66), (160, y, 67)], [4.2] * 3, 'casca_escura', 8)
    for i in (4, 9):   # a tábua que caiu, pendurada
        cx((12, 58, 4), (-150 + i * 27, -30, 46), 'casco_claro', 0.7, (r(66), 0, r(8)))
    for x in (-140, -46, 48, 140):
        for y in (-40, 40):
            cv([(x, y, 0), (x + 1, y, 44), (x, y, 88 if y < 0 else 84)], [8.4, 7.6, 6.8], 'madeira_escura', 11); an(8, 1.2, (x, y, 66), 'corda'); an(8, 1.2, (x, y, 63), 'corda')
            tb(6, 6, 1.4, (x, y, 88 if y < 0 else 84), 'casco_claro', lados=11)
            for k in range(18):   # craca até onde a água chegava
                a = rnd.uniform(3.2, 6.2); bl(rnd.uniform(1.2, 2.4), (x + math.cos(a) * 8.4, y + math.sin(a) * 8.4, rnd.uniform(3, 34)), ('coral', 'marmore_sombra', 'coral_rosa')[k % 3], (1, 1, 0.8), 6)
        if x < 140:
            for s in (1, -1):
                cv([(x + 6, -40 - s, 26 if s > 0 else 58), (x + 88, -40 - s, 58 if s > 0 else 26)], [2.4, 2.2], 'madeira', 6)
    an(3.4, 0.9, (1, -42, 42), 'corda', (r(90), 0, 0))
    # cabeço com corda, rede com boias, escada, caixote, lampião, a tabuleta torta
    tb(12, 15, 26, (110, -10, 90), 'ch_fer', lados=18); tb(17, 17, 4, (110, -10, 104), 'ferrugem', lados=18); an(17, 1.4, (110, -10, 104), 'ferrugem_clara')
    for k in range(4):
        an(14.6, 1.9, (110, -10, 83 + k * 3.8), 'corda')
    cv([(98, -18, 86), (84, -36, 78), (80, -50, 66), (80, -52, 30), (78, -58, 3), (62, -64, 2), (50, -56, 2)], [1.9] * 7, 'corda', 7)
    for i in range(12):   # malha da rede
        x = -132 + i * 6; cv([(x, -50, 76), (x + 3, -53, 60), (x - 1 + math.sin(i) * 3, -53, 40 - (i * 5) % 9)], [0.5] * 3, 'corda', 4)
        cv([(x + 6, -50, 76), (x + 1, -53, 60), (x + 5, -53, 42)], [0.5] * 3, 'corda', 4)
    for j in range(4):
        cv([(-133, -53, 70 - j * 8), (-100, -53.6, 66 - j * 8), (-64, -53, 70 - j * 8)], [0.5] * 3, 'corda', 4)
    for i in range(5):
        bl(3.4, (-130 + i * 16, -54, 73 - math.sin(i * 0.8) * 3), ('toldo', 'ocre')[i % 2], (1.2, 1, 1), 10)
    escada_mao(18, -62, -50, 0, 80, 15, 'madeira_escura', 'madeira'); caixote(-20, 12, 77, 21, 8); barrica(66, 16, 77, 22, 9)
    tb(2.2, 1.8, 42, (-150, -36, 98), 'galho', (0, r(-5), 0), 7); lampiao(-150, -34, 100)
    rocha(8, (-90, -58, 3), 'coral', sem=2); pedrinhas((-160, 160), -66, -50, 13, rnd, ('coral', 'marmore_sombra', 'casco'))


@peca('almirante')
def almirante():
    """O Almirante, navio de guerra de lado na lama seca: chapas, rebites, vigias, cordas, bote pendurado e o nome gasto no casco."""
    D.almirante(RAIZ[0]); rnd = random.Random(157); NX, NZ, L = 60, 10, 372
    def ponto(i, k, lado=-1, d=0):
        u = i / NX * 2 - 1; t = k / NZ; proa = max(0.0, u); larg = 78 * max(0.0, 1 - abs(u) ** (2.6 if u > 0 else 5)) ** 0.7 * (0.42 + 0.58 * t ** 0.55) + d
        return (u * L + 34 * proa ** 3 * t, lado * larg, t * (104 + 30 * proa ** 2.2 + 8 * max(0, -u) ** 2))
    def rombo(i, k, f=1.5): return ((i - 21) / 4.6) ** 2 + ((k - 3.6) / 2.7) ** 2 < f
    with grupo((0, 14, 26), (r(13), r(-3.5), r(-3))):
        for i in range(3, NX - 1, 3):   # juntas e rebites
            pts = [ponto(i, k, -1, 0.5) for k in range(NZ + 1) if not rombo(i, k)]
            if len(pts) == NZ + 1:
                cv(pts, [0.9] * len(pts), 'escoria', 4)
            for k in range(1, NZ * 2):
                if not rombo(i, k / 2):
                    bl(1.1, ponto(i + 0.3, k / 2, -1, 0.7), 'carvao' if k > 6 else 'ferrugem', seg=5)
        for k in (3, 6, 9):
            a = [ponto(i, k, -1, 0.5) for i in range(1, 16)]; b = [ponto(i, k, -1, 0.5) for i in range(27, NX)]
            for p in (a, b) if k < 7 else (a + [ponto(i, k, -1, 0.5) for i in range(16, 27)] + b,):
                cv(p, [1] * len(p), 'escoria', 4)
        cv([ponto(i, 10, -1, 1) for i in range(NX + 1)], [2.6] * (NX + 1), 'ferrugem_clara', 7)
        for i in range(31, 55, 4):   # vigias
            q = ponto(i, 7.6, -1, 0.4); an(5, 1.5, q, 'metal', (r(90), 0, 0)); bl(4.6, q, 'vidro', (1, 0.4, 1), 12); cx((1, 0.9, 5), (q[0] - 1, q[1] - 2, q[2]), 'vidro_raio2', 0.2, (0, r(28), 0)); cx((2.4, 0.8, rnd.uniform(9, 20)), (q[0] + 2, q[1] - 0.2, q[2] - 14), 'ferrugem', 0.5)
        for i in (6, 10, 14):
            q = ponto(i, 7.6, -1, 0.4); an(5, 1.5, q, 'metal', (r(90), 0, 0)); bl(4.6, q, 'vidro', (1, 0.4, 1), 12)
        # o nome, em branco gasto
        q = ponto(41, 5, -1, 1); letras('ALMIRANTE', q[0] - 6, q[1] - 2.5, q[2] - 7, 2.3, 'marmore_sombra')
        for i in range(18, 28):   # chapa rasgada na beira do rombo
            a = i * 0.62; ii, kk = 21 + math.cos(a) * 4.9, 3.6 + math.sin(a) * 2.9; q = ponto(ii, kk, -1, 3); cx((13, 1.6, 9), q, ('ch_fer', 'ferrugem', 'escoria')[i % 3], 0.4, (r(rnd.uniform(-34, 24)), r(rnd.uniform(-40, 40)), r(rnd.uniform(-24, 24))), 0.8)
        for x, z in ((-134, 8), (-112, 10), (-92, 6)):
            barrica(x, -46, z, 20, 8)
        # convés: correntes na grade, escotilhas, botes, cordame, janelas com aro
        gr = [ponto((x / L + 1) / 2 * NX, NZ) for x in range(-330, 300, 34)]
        for d in (12, 18):
            cv([(q[0], q[1] + 3, q[2] + d) for q in gr], [0.9] * len(gr), 'metal', 5)
        for k in range(5):
            an(8, 1.2, (-66 + k * 19, -33.6, 166), 'ferro_escuro', (r(90), 0, 0)); cx((1.2, 1, 11), (-68 + k * 19, -34, 166), 'vidro_raio2', 0.2, (0, r(24), 0))
        for j in range(3):
            for i in range(5):
                cx((29, 2, 13), (-110 + i * 30, -40.8, 106 + j * 15), ('ch_zinco', 'ch_esc', 'chapa', 'ch_fer', 'chapa')[(i * 3 + j) % 5], 0.6, dobra=0.5)
        for k in range(5):   # as vigias da ponte, por cima das chapas novas
            tb(6.5, 6.5, 3, (-108 + k * 28, -42.6, 124), 'janela_f', (r(90), 0, 0), 14); an(7, 1.6, (-108 + k * 28, -43.6, 124), 'metal', (r(90), 0, 0))
        for i in range(8):   # telhado da ponte em folhas, com capim seco
            cx((13.4, 84, 2.4), (-75 + i * 13.4, 6, 188), ('ch_fer', 'ch_esc', 'ch_zinco', 'ch_fer')[i % 4], 0.5, dobra=0.6)
        for s in range(5):
            cx((3, 3, 18), (-124 + s * 37, -40, 152), 'metal', 0.4)
        cv([(-124, -40, 161), (-50, -40, 160), (24, -40, 161)], [1.2] * 3, 'metal', 5)
        for i in range(12):   # chaminé: cinta e escada
            with grupo((-150, 8, 158), (0, r(-13), 0)):
                cx((11, 2, 1.8), (6, -27, -48 + i * 8.6), 'metal', 0.4)
        with grupo((-150, 8, 158), (0, r(-13), 0)):
            for z in (-30, 34):
                an(24.4 if z < 0 else 23, 1.6, (0, 0, z), 'escoria')
                for k in range(12):
                    a = -math.pi * (k + 0.5) / 12; bl(1.2, (math.cos(a) * 25.6, math.sin(a) * 25.6, z), 'metal', seg=5)
        for s in (-8, 8):   # canhões com luva e boca
            with grupo((174, 4 + s, 118), (0, r(98), 0)):
                tb(7, 6.4, 30, (0, 0, -34), 'escoria', lados=12); an(5, 1.6, (0, 0, 55), 'ferro_escuro'); tb(3, 3, 1, (0, 0, 57), 'carvao', lados=10)
        an(33, 2.4, (118, 4, 110), 'ferrugem')
        for k in range(12):
            a = -math.pi * (k + 0.5) / 12; bl(1.6, (118 + math.cos(a) * 32, 4 + math.sin(a) * 32, 122), 'metal', seg=6)
        cx((22, 2, 9), (112, -28, 128), 'carvao', 0.8)
        top = (22 + 150 * 0.5 * math.sin(r(12)), 6, 226 + 73)
        for x, y, z in ((-90, -34, 186), (120, -36, 136), (250, -20, 118), (-20, -34, 186)):   # cordame
            cv([top, ((top[0] + x) / 2, (top[1] + y) / 2, (top[2] + z) / 2 - 9), (x, y, z)], [0.9] * 3, 'corda', 4)
        tb(13, 11, 13, (28, 6, 252), 'ch_esc', (0, r(12), 0), 14); an(13.4, 1.4, (30, 6, 259), 'ferrugem', (0, r(12), 0))   # cesto do vigia
        for i in range(6):   # bandeira rasgada
            cx((6, 1, 26 - i * 2.6), (66 + i * 5.6 - 28, 2, 276 - i * 1.4 - 12), 'tinta_azul' if i % 2 else 'azul_e', 0.4, (0, r(4), 0))
        with grupo((52, -56, 118), (r(8), r(12), 0)):   # bote preso por uma corda só
            v, f, m = [], [], []
            for i in range(13):
                u = i / 6 - 1; w = 13 * max(0, 1 - abs(u) ** 2.4) ** 0.6
                v += [(u * 38, math.cos(a) * w, 9 * abs(u) ** 2.5 - math.sin(a) * 13 * max(0.06, 1 - abs(u) ** 4)) for a in (math.pi * k / 6 for k in range(7))]
            for i in range(12):
                for k in range(6):
                    a = i * 7 + k; f.append((a, a + 1, a + 8, a + 7)); m.append(('casco_claro', 'casco', 'toldo2')[k % 3] if k > 3 else ('casco_claro', 'casco')[k % 2])
            malha(v, f, m); cv([v[i * 7 + 6] for i in range(13)], [1.6] * 13, 'casco', 6); cv([(-30, 0, 4), (-26, 26, 34)], [1.1, 1.1], 'corda', 5)
        for k in (0.2, 0.7):
            cx((6, 40, 3), (-30 + k * 150, -40, 100), 'ferrugem', 0.5)
    # lama rachada, âncora, tábuas e escada de corda
    with grupo((300, -98, 8), (r(74), 0, r(-14))):
        tb(3.4, 3, 54, (0, 0, 26), 'escoria', lados=9); an(6, 1.8, (0, 0, 57), 'ferrugem', (r(90), 0, 0)); cv([(-15, 0, 44), (15, 0, 44)], [2.2, 2.2], 'ferrugem', 7); cv([(-26, 0, 18), (-19, 0, 4), (0, 0, -2), (19, 0, 4), (26, 0, 18)], [0.8, 3.2, 4, 3.2, 0.8], 'ferrugem', 9)
    for i in range(16):
        cx((rnd.uniform(9, 24), 1.4, rnd.uniform(6, 11)), (rnd.uniform(-190, 250), rnd.uniform(-106, -86), 3), ('ch_fer', 'casco', 'ch_zinco', 'casco_claro')[i % 4], 0.5, (r(rnd.uniform(60, 85)), 0, rnd.random() * 3), 0.7)
    capim(((-330, -200), (120, 330)), -84, 30, rnd)


@peca('predio_engolido')
def predio_engolido(sacadas=((1, 1), (2, 2), (3, 0)), porta=None):
    """Prédio da cidade velha comido pela mata: janelas com caixilho, tijolo à mostra, sacadas tortas e raiz descendo.
    porta=(x0, x1): os prédios que abrem (fazer_nitido5.py) deixam o térreo e esse vão livres para o que vem por cima."""
    livre = lambda x, z: porta is None or z > 152 or not porta[0] < x < porta[1]
    rnd = random.Random(163); L, P, H = 260, 150, 270; F = -P / 2
    cx((L, P, H), (0, 0, H / 2), 'ruina_m', 4, dobra=1.4); cx((120, P * 0.8, 70), (-70, 6, H + 30), 'ruina', 4, (0, r(4), 0), 3)
    cx((L + 6, 8, 14), (0, F - 1, 7), 'ruina_escura', 1.6, dobra=0.7)
    for z in (100, 180, 262):
        cx((L + 4, 9, 6), (0, F - 1, z), 'ruina', 1.2, dobra=0.6); cx((L + 2, 6, 2), (0, F - 2, z - 4), 'ruina_escura', 0.5)
    for x in (-125, -63, -1, 61, 125):
        cx((10, 6, H - 14), (x, F - 0.6, H / 2 + 4), 'ruina', 1, dobra=0.6)
    for a in ((-116, 24, 5, 2), (110, 118, 5, 2), (-34, 104, 2, 3), (92, 206, 3, 3), (-94, 190, 3, 4), (28, 24, 3, 3)):
        tijolos(*a, F, rnd, lim=(-126, 126))
    for x, z in ((14, 170), (-60, 96), (100, 100), (-110, 250), (60, 250)):
        racha(x, z, F, rnd, 'ruina_escura', 6)
    for i in range(4):
        for k in range(3):
            x, z = -94 + i * 62, 62 + k * 80
            if porta and k == 0:
                continue
            cx((42, 5, 52), (x, F - 0.6, z), 'ruina_escura', 0.8); cx((34, 4, 44), (x, F - 2.4, z), 'porta_escura', 0.5); cx((46, 9, 4), (x, F - 4, z - 27), 'ruina', 0.9, dobra=0.5)
            for q in (0, 1):   # caixilho torto
                if rnd.random() < 0.8:
                    cx((1.8, 2, 44), (x - 5 + q * 11, F - 5, z), 'metal' if q else 'ferrugem', 0.3, (0, r(rnd.uniform(-3, 3)), 0))
            cx((34, 2, 1.8), (x, F - 5, z + 7), 'ferrugem', 0.3, (0, r(rnd.uniform(-3, 3)), 0))
            for q in range(3):   # caco de vidro que ficou
                if rnd.random() < 0.6:
                    s = rnd.choice((-1, 1)); zz = z + rnd.choice((-20, 20)); malha([(x + s * 16, F - 4.8, zz), (x + s * 16, F - 4.8, zz - math.copysign(14, zz - z)), (x + s * rnd.uniform(2, 9), F - 4.8, zz)], [(0, 1, 2), (0, 2, 1)], ('vidro', 'vidro_raio')[q % 2], liso=False)
            if (i, k) in sacadas:   # sacada de ferro
                cx((48, 17, 4), (x, F - 9, z - 26), 'ruina', 1, (0, r((i - 2) * 3), 0), 0.6)
                for q in range(8):
                    if q != 3:
                        tb(0.9, 0.9, 19, (x - 21 + q * 6, F - 16, z - 14), 'ferrugem', lados=5)
                cv([(x - 23, F - 16, z - 5), (x, F - 17, z - 6), (x + 23, F - 16, z - 5)], [1.3] * 3, 'ferrugem', 6)
            if (i, k) in ((0, 2), (2, 0)):
                cv([(x - 13, F - 4, z + 21), (x - 14, F - 5, z), (x - 10, F - 5, z - 17)], [3, 4, 2], 'pano', 6)
    for x, y, h in ((-120, F, 30), (-90, F, 38), (-40, F, 34), (-20, F, 20), (110, F, 14))[4 if porta else 0:]:   # ferro torcido saindo da quebra
        cv([(x, y + 6, H + 30), (x + 2, y + 2, H + 30 + h), (x + rnd.uniform(-7, 7), y - 3, H + 40 + h)], [1.3, 1.1, 0.8], 'ferrugem', 5)
    copas = [(rnd.uniform(-112, 122), rnd.uniform(-50, 40), H + 10, rnd.uniform(28, 42), 0.62) for _ in range(9)]
    for x0, comp in ((-122, 250), (-96, 110), (-32, 80), (34, 140), (72, 50), (104, 226), (126, 180)):
        for k in range(int(comp / 14)):
            copas.append((x0 + math.sin(k * 0.8 + x0) * 9, F - 3, H - 4 - k * 14, max(7, 17 - k * 0.7), 0.8))
    copas += [(-128 + i * 28, F - 8, 8, rnd.uniform(12, 19), 0.7) for i in range(10)]
    copas = [c for c in copas if livre(c[0], c[2])]
    D.folhagem('mata', RAIZ[0], copas, 520, 7, 7)
    for x0 in (-122, -30, 34, 104, 126):   # cipós e raízes grossas
        n = sum(livre(x0, H - k * 22) for k in range(12)) - (5 if porta and x0 == 126 else 0); cv([(x0 + math.sin(k * 0.8 + x0) * 8 + 5, F - 5, H - k * 22) for k in range(n)], [2.6 - k * 0.12 for k in range(n)], 'casca_escura', 6)
    for i in range(26):
        x = rnd.uniform(-124, 128); z = rnd.uniform(40, 250); bl(1.8, (x0 if False else x, F - 9, z), 'flor', (1, 0.7, 1), 6) if min(abs(x - q) for q in (-122, -30, 34, 104, 126)) < 11 and (porta is None or z > 175) else None
    for i in range(12):
        cx((rnd.uniform(7, 17), rnd.uniform(6, 11), rnd.uniform(5, 9)), (rnd.uniform(-130, 130), F - rnd.uniform(16, 30), 4), ('ruina', 'ruina_escura', 'tijolo_e')[i % 3], 1, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3), 0.6)


# ---------- as ruínas: ninguém explica, então nada escrito ----------
def cavado(x, F, z, q, m='pedra_escura'):
    """Desenho antigo gasto na pedra: um redemoinho."""
    cv([(x + math.cos(t * 0.6) * q * t / 14, F, z + math.sin(t * 0.6) * q * t / 14) for t in range(1, 15)], [0.5] * 14, m, 4)


@peca('ruina_porta', 1.6)
def ruina_porta():
    rnd = random.Random(167); M = ('pedra', 'pedra', 'ruina', 'pedra_escura')
    for s in (-1, 1):
        with grupo((s * 30, 0, 0), (0, r(1.5 * s), 0)):
            for k in range(6):   # tambores de pedra, um meio fora do lugar
                cx((16.6 - (k % 2), 18 - (k % 2), 12.4), (rnd.uniform(-0.7, 0.7), rnd.uniform(-0.6, 0.6), 16 + k * 12.6), M[(k + (s > 0)) % 4], 1.6, (0, 0, r(rnd.uniform(-2, 2))), 0.7)
            for k in (1, 3, 4):
                cavado(0, -9.8, 16 + k * 12.6, 4.6)
            for k in range(3):
                bl(1.6, (rnd.uniform(-7, 7), -8, 12 + k * 6), 'musgo', (1.5, 0.7, 0.8), 6)
        cx((24, 26, 10), (s * 30, 0, 5), 'pedra_escura', 2, dobra=0.8); cx((20, 22, 3), (s * 30, 0, 10.6), 'pedra', 1.2)
    with grupo((0, 0, 91), (0, r(2), 0)):
        for k, (x, w) in enumerate(((-30, 29), (0, 30), (30, 27))):
            cx((w, 20, 14.6), (x, 0, 0), M[k], 1.8, (0, 0, r(k - 1)), 0.8)
        for x in range(-38, 40, 7):   # dentinhos gastos
            if x not in (-17, 25):
                cx((3.4, 1.6, 4), (x, -10.4, -3), 'pedra_escura', 0.6)
        cavado(0, -10.6, 3, 5)
    with grupo((-4, 0, 103), (0, r(2), 0)):
        cx((27, 16, 9), (-12, 0, 0), 'pedra_escura', 1.8, dobra=0.7); cx((21, 15, 8), (13, 0, -0.6), 'pedra', 1.8, (0, 0, r(5)), 0.7)
    cx((48, 24, 5), (0, -2, 2.5), 'pedra_escura', 2); bl(1, (0, -7, 4.7), 'pedra', (15, 8, 0.8), 16)   # a soleira gasta de pé
    with grupo((13, -17, 2), (0, 0, r(-58))):
        tabuas(-20, 20, 0, 0, 74, rnd, 6.6, ('madeira_escura', 'casca_escura', 'madeira'), 3, 6)
        for z in (14, 58):
            cx((38, 1.6, 4.4), (0, -2, z), 'ferrugem', 0.5)
            for x in (-15, -5, 5, 15):
                bl(1, (x, -3, z), 'ferro_escuro', seg=6)
        an(3.4, 0.9, (13, -3.4, 36), 'ferro_escuro', (r(84), 0, 0))
    for i in range(7):
        rocha(rnd.uniform(1.6, 4), (rnd.uniform(-52, 52), -18 - rnd.uniform(0, 7), 1.6), M[i % 4], sem=i)
    capim(((-44, -20), (22, 46)), -12, 14, rnd); areia(-36, 10, 38, 22, 9); areia(44, 8, 30, 18, 7)


@peca('ruina_mao', 1.6)
def ruina_mao():
    rnd = random.Random(173)
    bl(1, (0, 0, 28), 'pedra', (38, 17, 40), 26); cx((52, 30, 34), (0, 2, 2), 'pedra', 6)
    bl(1, (24, -10, 34), 'pedra', (15, 9, 24), 16); bl(1, (-24, -10, 26), 'pedra', (12, 8, 20), 16)   # as almofadas da palma
    for k, (x, comp, t) in enumerate(((-29, 40, -14), (-10, 52, -4), (10, 47, 5), (28, 18, 15))):
        sx, cz = math.sin(r(t)), math.cos(r(t))
        with grupo((x, -2, 57), (0, r(t), 0)):   # cada dedo em três ossos, com a dobra marcada
            q = 9.4 if k < 3 else 9
            tb(q, q - 2, comp, (0, 0, comp / 2), 'pedra', lados=20)
            if k < 3:
                for z in (comp * 0.36, comp * 0.68):   # a dobra do dedo, só um risco na frente
                    Q = q - 2 * z / comp + 0.1
                    for dz in (0, 1.7):
                        cv([(math.sin(g) * Q, -math.cos(g) * Q, z + dz - abs(g) * 0.7) for g in (-0.9, -0.5, 0, 0.5, 0.9)], [0.1, 0.35, 0.42, 0.35, 0.1], 'pedra_escura', 4)
            if k < 3:
                bl(q - 2, (0, 0, comp), 'pedra', (1, 1, 1.1), 14)
            else:   # o dedo quebrado
                for j in range(9):
                    a = j * 0.7; rocha(3, (math.cos(a) * 5.4, math.sin(a) * 5.4, comp), ('pedra', 'pedra_escura', 'ruina')[j % 3], (1, 1, 1.2), j)
        bl(9.6, (x, -2, 58), 'pedra', seg=14)
    with grupo((36, -5, 30), (0, r(46), 0)):
        tb(11, 7.6, 46, (0, 0, 22), 'pedra', lados=20); bl(7.7, (0, 0, 45), 'pedra', (1, 1, 1.1), 14)
    def pele(x, z):   # onde fica a frente da palma
        y = 0
        for ex, ey, ez, a, b, c in ((0, 0, 28, 38, 17, 40), (24, -10, 34, 15, 9, 24), (-24, -10, 26, 12, 8, 20)):
            q = 1 - ((x - ex) / a) ** 2 - ((z - ez) / c) ** 2
            if q > 0:
                y = min(y, ey - b * math.sqrt(q))
        return y - 0.1
    for (x0, z0), (x1, z1), (x2, z2) in (((-33, 47), (-6, 36), (27, 54)), ((-31, 36), (0, 30), (20, 20)), ((13, 52), (2, 34), (15, 9))):   # as linhas da mão, gastas
        n = 18; c = [((1 - i / n) ** 2 * x0 + 2 * i / n * (1 - i / n) * x1 + (i / n) ** 2 * x2, (1 - i / n) ** 2 * z0 + 2 * i / n * (1 - i / n) * z1 + (i / n) ** 2 * z2) for i in range(n + 1)]
        cv([(x, pele(x, z), z) for x, z in c], [0.15 + 0.5 * math.sin(i / n * 3.14) for i in range(n + 1)], 'pedra_escura', 5)
    for i in range(26):   # pedra lascada e manchada pelo tempo
        x, z = rnd.uniform(-30, 30), rnd.uniform(14, 58); bl(1, (x, pele(x, z) + 0.5, z), ('pedra_escura', 'ruina')[i % 2], (rnd.uniform(0.8, 2.4), 0.8, rnd.uniform(0.6, 1.6)), 7)
    for k in range(16):
        a = rnd.uniform(3.4, 6); bl(rnd.uniform(1.2, 2.6), (math.cos(a) * 34, math.sin(a) * 15 - 2, rnd.uniform(10, 26)), ('musgo', 'palha_t')[k % 3 == 0], (1.4, 0.7, 0.8), 6)
    rocha(9, (-58, -20, 3), 'pedra_escura', (1.3, 0.9, 0.8), 4)
    with grupo((-46, -34, 6), (0, r(90), r(24))):   # o dedo que caiu
        tb(7.8, 7.2, 14, (0, 0, -8), 'pedra', lados=16); tb(7.2, 6.8, 14, (0, 0, 7), 'pedra', lados=16); an(7.2, 0.7, (0, 0, -0.6), 'pedra_escura'); bl(6.8, (0, 0, 14), 'pedra', seg=14); cx((2, 6, 5), (-6.4, 0, 16), 'ruina', 1.6)
    for i in range(12):
        rocha(rnd.uniform(1.6, 4), (rnd.uniform(-70, 70), -26 - rnd.uniform(0, 14), 1.6), ('pedra', 'pedra_escura', 'ruina')[i % 3], sem=i)
    capim(((-60, 60),), -28, 18, rnd); areia(0, 6, 78, 40, 13)


@peca('ruina_escada', 1.6)
def ruina_escada():
    rnd = random.Random(179); M = ('pedra', 'pedra_escura', 'pedra', 'ruina')
    for k in range(11):
        x, z = -58 + k * 11.5, 5 + k * 8
        cx((17 if k < 10 else 15, 13.6, 4.6), (x + 1, -0.3, z + 2.2), 'pedra' if k % 2 else 'ruina', 1.2, dobra=0.6)   # o piso, gasto no meio
        bl(1, (x - 2, 0.4, z + 4.1), 'pedra_escura' if k % 3 == 0 else 'pedra', (4.6, 3.4, 0.6), 12)
        if k:
            base = 0 if k < 8 else 30 + (k - 8) * 17
            cx((13, 9, max(2, z - 2 - base)), (x, 2, base + max(2, z - 2 - base) / 2), 'pedra_escura', 0.6)
        for j in range(int(z // 7.6) + 1):   # a parede embaixo, em blocos
            zz = z - 4 - j * 7.6
            if zz > -2 and not (k > 7 and zz < 34 + (k - 8) * 17):   # o vão por onde se vê o outro lado
                cx((11.2, 12 - (j % 2) * 0.8, 7.2), (x + (j % 2) * 2 - 1, 0.6, zz), M[(k * 3 + j) % 4], 1.2, (0, 0, r(rnd.uniform(-1.6, 1.6))), 0.6)
    for k in range(5):   # pedras em balanço segurando o alto
        cx((13, 11, 7), (34 + k * 7.4, 1, 46 + k * 9), M[k % 4], 1.6, (0, r(rnd.uniform(-7, 7)), 0), 0.7)
    cx((14, 14, 9), (70, -2, 84), 'pedra', 3, (r(8), r(16), r(12)), 0.8); rocha(3, (76, -4, 78), 'pedra_escura', sem=3)
    for k in (2, 5, 8):   # o que sobrou do corrimão: moirões de pedra
        x, z = -58 + k * 11.5, 9 + k * 8
        cx((5, 5, 19 if k != 5 else 9), (x, 5, z + 9 if k != 5 else z + 4), 'pedra', 1.4, (0, r(3), 0), 0.6)
        if k != 5:
            bl(3.6, (x + 0.5, 5, z + 20), 'pedra', seg=10)
    for x, z, q in ((-24, 13, 3.4), (10, 30, 4), (22, 52, 3)):
        cavado(x, -6.6, z, q)
    cv([(58, -5, 86), (54, -8, 72), (57, -8, 56), (52, -8, 42)], [1.4, 1.2, 1, 0.4], 'folha_escura', 6)
    for k in range(13):
        bl(1.9, (55 + math.sin(k) * 3, -9, 82 - k * 3.2), ('folha_palmeira', 'musgo', 'folha_escura')[k % 3], (1.3, 0.6, 0.8), 6)
    rocha(11, (84, -14, 4), 'pedra_escura', (1.3, 1, 0.8), 6)
    for i in range(12):
        cx((rnd.uniform(4, 9), rnd.uniform(4, 7), rnd.uniform(3, 6)), (rnd.uniform(20, 90), -13 - rnd.uniform(0, 12), 2.4), M[i % 4], 1, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3), 0.6)
    capim(((-64, -30), (0, 60)), -8, 20, rnd); areia(-40, 4, 50, 26, 10); areia(60, 8, 40, 22, 9)


@peca('ruina_sino', 1.6)
def ruina_sino():
    rnd = random.Random(181); M = ('pedra', 'ruina', 'pedra', 'pedra_escura')
    for s in (-1, 1):
        with grupo((s * 45, 0, 0), (0, r(-2 * s), 0)):
            for k in range(7):
                cx((15.6 - (k % 2), 17.6 - (k % 2), 11.4), (rnd.uniform(-0.6, 0.6), rnd.uniform(-0.5, 0.5), 15 + k * 11.8), M[(k + (s > 0)) % 4], 1.6, (0, 0, r(rnd.uniform(-2, 2))), 0.7)
            for k in (2, 4):
                cavado(0, -9.6, 15 + k * 11.8, 4.2)
            for k in range(4):
                bl(1.7, (rnd.uniform(-6, 6), -8.4, 12 + k * 5), 'musgo', (1.4, 0.7, 0.8), 6)
        cx((23, 25, 9), (s * 45, 0, 4.5), 'pedra_escura', 2, dobra=0.8)
        for q in range(3):   # corda que amarra a trave
            an(8.6, 1.1, (s * 45 - 4 + q * 4, 0, 97), 'corda', (0, r(90), 0))
    cv([(-57, 0, 97), (0, 0, 96), (57, 0, 97.4)], [5.8, 5.4, 5.6], 'madeira_escura', 9)
    for k in range(7):
        cv([(-50 + k * 15, -5.4, 96 + k % 3), (-40 + k * 15, -5.6, 95.4 + k % 2)], [0.4, 0.4], 'casca_escura', 4)
    # o sino: perfil de sino mesmo, com faixas, relevo e o verde escorrido
    perf = ((9, 83), (15, 81), (18.4, 76), (20, 66), (21.4, 56), (23.4, 46), (26.6, 38), (30, 32), (31, 29.6), (27, 29.6)); n = 36; v, f, m = [], [], []
    for q, z in perf:
        v += [(math.cos(i / n * 6.283) * q, math.sin(i / n * 6.283) * q, z) for i in range(n)]
    for j in range(len(perf) - 1):
        for i in range(n):
            f.append((j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n)); m.append('malaquita_clara' if (i * 7 + j * 5) % 13 == 0 else 'malaquita')
    malha(v, f, m)
    tb(26, 26, 1, (0, 0, 31), 'porta_escura', lados=24)
    for q, z, g in ((31, 31, 2), (28, 36.4, 0.9), (22, 54, 1.4), (21.6, 57.6, 0.7), (18.6, 76, 1.2)):
        an(q, g, (0, 0, z), 'malaquita_clara')
    for k in range(9):   # relevo gasto em volta
        a = -math.pi * (k + 0.5) / 9; x, y = math.cos(a), math.sin(a); cx((3.6, 1.6, 7), (x * 20.8, y * 20.8, 65), ('ouro_e', 'malaquita_clara')[k % 2], 0.7, (0, 0, a + 1.57)); bl(1.3, (x * 25.4, y * 25.4, 44), 'malaquita_clara', seg=6)
    for x, z, h in ((-9, 48, 13), (6, 43, 9), (13, 50, 12)):
        cx((1.6, 0.8, h), (x, -24.4, z), 'malaquita_clara', 0.4, (r(-14), 0, 0))
    cv([(-7, 0, 83), (-6, 0, 92), (0, 0, 95), (6, 0, 92), (7, 0, 83)], [2.2] * 5, 'malaquita', 8)
    for q in range(4):
        an(7, 1.2, (-4.4 + q * 3, 0, 96), 'corda', (0, r(90), 0))
    racha(9, 74, -20.6, rnd, 'porta_escura', 4)
    for i in range(9):
        rocha(rnd.uniform(1.8, 4.4), (rnd.uniform(-64, 64), -18 - rnd.uniform(0, 8), 1.8), M[i % 4], sem=i)
    capim(((-58, -30), (30, 60)), -12, 15, rnd); areia(0, 8, 70, 30, 8)


if __name__ == '__main__':
    N.main()
