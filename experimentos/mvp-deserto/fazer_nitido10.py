"""Rahal: as construções das cinco regiões vivas (26/12/2026), nas duas versões, a pequena e a nítida (o jeito está em fazer_nitido5.py).

    LINHAS=4 python3 fazer_nitido10.py palafita --amostras=11      # só uma
"""
import math
import random

import fazer_nitido5 as P
from fazer_nitido import malha, arco, folha_ripa, lampiao, pano, pedras_do_pe, tijolos, vaso, vigas  # noqa: F401
from fazer_nitido2 import MAD, barrica, caixote, corrente, deitadas, escada_mao, grupo, letras, pedrinhas, saco, tabuas  # noqa: F401
from fazer_nitido5 import C, D, RAIZ, an, bl, capim, cv, cx, fs, monte, peca, pote, r, rocha, suave, tb, tufo  # noqa: F401

_TAM = {'palafita': (420, 420, 210, 330, 0), 'canoa': (300, 150, 150, 96, 0), 'mesa_remedio': (260, 230, 130, 180, 0), 'cama_hospital': (260, 190, 130, 140, 0),
               'casa_cinza': (400, 410, 200, 300, 0), 'forno_vila': (400, 380, 200, 310, 0), 'ima': (380, 430, 190, 340, 0),
               'porao_casco': (600, 430, 300, 330, 0), 'guindaste': (560, 540, 280, 450, 0), 'casco_navio': (520, 360, 260, 280, 0), 'cano': (420, 170, 210, 110, 0), 'lastro': (260, 270, 130, 210, 0),
               'barraca_feira': (360, 340, 180, 280, 0), 'poste_lanterna': (240, 340, 120, 300, 0),
               'casa_monge': (380, 380, 190, 300, 0), 'antena': (300, 600, 150, 520, 0), 'radio_vigilia': (260, 260, 130, 200, 0), 'porta_maquina': (460, 440, 230, 350, 0), 'gerador': (340, 340, 170, 270, 0)}
for _n, _q in _TAM.items():
    C.PECAS[_n] = (None, *_q, 1)
fs.COR.update({'breu_f': '#241616', 'calor': '#f0a848', 'calor_c': '#ffdc90', 'calor_e': '#a85a2c', 'cobre_p': '#c07040', 'cobre_pc': '#e8a470', 'cobre_pe': '#844428', 'turq': '#3e9a94', 'turq_e': '#2c6e70',
               'pal_a': '#d8b468', 'pal_b': '#b08a48', 'palv_a': '#a89a52', 'palv_b': '#7c7a40', 'palv_e': '#54582e', 'aco_v': '#6c6a70', 'aco_vc': '#9a989c', 'aco_ve': '#444248',
               'cin_a': '#6e5c58', 'cin_b': '#584848', 'cin_c': '#8a7670', 'telha_n': '#b8543a', 'telha_ne': '#8c3a2c', 'cal_n': '#d8c8b4', 'cal_ne': '#b8a490',
               'nau_a': '#4a6470', 'nau_b': '#5e7c86', 'nau_e': '#33464e', 'nau_f': '#8c4a34', 'nau_fc': '#b4643e', 'vela_n': '#e8dcc0', 'vela_ne': '#c4b490',
               'azn': '#2e6fae', 'azn_c': '#4a90c8', 'azn_e': '#1e4a7e', 'lant_v': '#e85c3a', 'lant_a': '#f4c04a',
               'mon_a': '#6e6884', 'mon_b': '#565070', 'mon_c': '#8c86a2', 'raio_c': '#bfe8ff', 'ima_v': '#a83a34', 'ima_vc': '#cc5a48', 'ima_e': '#742824', 'hos_a': '#a8b8b0', 'hos_b': '#7e948c'})
fs.refaz_paleta()


def telhado(x0, x1, z0, z1, frente, fundo, mats, passo=7.4, camadas=4, rnd=None, solto=3.0, grosso=1.5):
    """Telhado de palha: feixes em camadas, da cumeeira até a beira da frente."""
    for c in range(camadas):
        a, b = c / camadas, (c + 1.25) / camadas
        for i in range(int((x1 - x0) / passo * 2)):
            x = x0 + i * passo / 2 + rnd.uniform(-1, 1); y0, y1 = frente * a, frente * min(1.06, b); za, zb = z1 + (z0 - z1) * a, z1 + (z0 - z1) * min(1.06, b)
            cv([(x, y0, za + 3), (x + rnd.uniform(-2, 2), (y0 + y1) / 2, (za + zb) / 2 + 4), (x + rnd.uniform(-3, 3), y1 - rnd.uniform(0, solto), zb - rnd.uniform(0, solto))], [grosso * 1.3, grosso * 1.2, 0.5], mats[(i + c) % len(mats)], 5)
    malha([(x0, 0, z1), (x1, 0, z1), (x1, frente, z0), (x0, frente, z0), (x0, fundo, z0), (x1, fundo, z0)], [(0, 1, 2, 3), (0, 4, 5, 1), (0, 3, 4), (1, 5, 2)], mats[-1])


def telhas(x0, x1, z0, z1, frente, rnd, mats, larg=11, filas=7):
    """Água de telha de barro: capa meia-cana, fila por cima de fila."""
    n = int((x1 - x0) / larg)
    for j in range(filas):
        t, u = j / filas, (j + 1.18) / filas
        for i in range(n + 1):
            x = x0 + i * (x1 - x0) / n; k = 1.5 if rnd.random() < 0.06 else 0; m = mats[rnd.randrange(len(mats))]; e = rnd.uniform(-0.8, 0.8)
            cv([(x + e, frente * t, z1 + (z0 - z1) * t + 1), (x + e + k, frente * u, z1 + (z0 - z1) * u + 3.6), (x + e + k, frente * u - 0.2, z1 + (z0 - z1) * u + 2)], [larg * 0.44, larg * 0.56, larg * 0.3], m, 9)


def janela(x, F, z, w, h, luz='calor', moldura='madeira_escura'):
    cx((w + 7, 4, h + 7), (x, F - 0.4, z), moldura, 1, dobra=0.4); cx((w, 2, h), (x, F - 2.4, z), luz, 0.4); cx((1.6, 2, h), (x, F - 3.4, z), moldura, 0.3); cx((w, 2, 1.6), (x, F - 3.4, z), moldura, 0.3); cx((w + 12, 7, 3.4), (x, F - 3, z - h / 2 - 4), 'madeira', 0.8)


def varal_luz(p, q, cede, n, mats=('lant_a', 'lant_v'), tam=4.0):
    pts = [tuple(p[j] + (q[j] - p[j]) * t / n - (cede * math.sin(t / n * math.pi) if j == 2 else 0) for j in range(3)) for t in range(n + 1)]
    cv(pts, [0.6] * len(pts), 'corda', 4)
    for i, (x, y, z) in enumerate(pts[1:-1]):
        bl(tam, (x, y, z - tam - 2), mats[i % len(mats)], (0.86, 0.86, 1.1), 12); tb(tam * 0.5, tam * 0.5, 1.6, (x, y, z - 1.4), 'madeira_escura', lados=8)


# ---------- O Verde ----------
@peca('palafita')
def palafita():
    """Casa de Beira-Funda: estacas na água, parede de vara trançada, telhado de palha em camadas, rede, peixe secando, lampião."""
    rnd = random.Random(401); F = -58
    for x in (-128, -66, 0, 66, 128):       # estacas com lodo no pé
        for y in (-92, -30, 34):
            tb(5.4, 4.6, 46, (x, y, 23), 'madeira_escura', lados=10); tb(5.9, 5.7, 15, (x, y, 8), 'palv_e', lados=10); an(7.4, 1.1, (x, y, 1), 'agua_c', esc=(1.2, 1, 1))
    deitadas(-144, 144, -100, 40, 49, rnd, 9); cx((290, 146, 6), (0, -28, 47), 'madeira_escura', 1)
    for k in range(20):                      # as tábuas do tablado, em pé para a frente
        cx((13.4, 148, 4), (-138 + k * 14.5, -29 + rnd.uniform(-3, 2), 51), MAD[k % len(MAD)], 0.8, dobra=0.4)
    cx((226, 74, 92), (0, -18, 98), 'palv_e', 3)
    for k in range(38):                      # parede de vara, com amarra
        x = -112 + k * 6.05
        if -24 < x < 22: continue
        cv([(x, F + 1, 53), (x + rnd.uniform(-1, 1), F - 1, 96), (x + rnd.uniform(-1, 1), F + 1, 143)], [2.7, 2.8, 2.4], ('galho', 'pal_b', 'casca', 'palv_a')[k % 4], 6)
    for z in (72, 118):
        for a, b in ((-114, -26), (24, 114)): cv([(a, F - 3.4, z), ((a + b) / 2, F - 4.4, z - 1), (b, F - 3.4, z)], [1.5] * 3, 'corda', 5)
    cx((44, 3, 86), (-2, F + 2, 95), 'breu_f', 0.4); cx((38, 2, 52), (-2, F + 0.6, 82), 'calor_e', 0.4)      # a porta, com esteira meio erguida
    for s in (-1, 1): cx((7, 9, 92), (-2 + s * 26, F - 3, 97), 'madeira_escura', 1.2, dobra=0.5)
    pano(-24, 20, F - 7, F - 4, 138, 0, ['pal_a', 'pal_b'], 5, 34); janela(-74, F - 3, 98, 30, 26); janela(72, F - 3, 98, 30, 26, 'calor_c')
    telhado(-142, 142, 150, 222, -92, 60, ('pal_a', 'pal_b', 'palv_a', 'pal_b', 'palv_b'), 8, 5, rnd, 6)
    cv([(-146, 0, 226), (0, -2, 222), (146, 0, 227)], [5, 4.4, 5], 'palv_b', 8)
    for k in range(14):
        x = -132 + k * 20; cv([(x, -10, 214), (x + 3, 0, 231), (x - 3, 9, 216)], [1.5, 1.6, 1.4], 'corda', 5)
    # escada, corrimão, rede e peixes
    escada_mao(-2, -104, -128, 50, 0, 26)
    for s in (-1, 1):
        for x in (40, 88, 138): tb(2.8, 2.6, 32, (s * x, -98, 68), 'galho', lados=8)
        cv([(s * 40, -98, 82), (s * 88, -99, 79), (s * 140, -98, 82)], [1.8] * 3, 'corda', 6)
    for i in range(8):
        for j in range(5): cv([(-134 + i * 11, -101, 82 - j * 7 - 3 * math.sin(i / 7 * 3.14)), (-124 + i * 11, -102, 75 - j * 7 - 3 * math.sin((i + 1) / 7 * 3.14))], [0.6, 0.6], 'corda', 4); cv([(-124 + i * 11, -101, 82 - j * 7 - 3 * math.sin((i + 1) / 7 * 3.14)), (-134 + i * 11, -102, 75 - j * 7 - 3 * math.sin(i / 7 * 3.14))], [0.6, 0.6], 'corda', 4)
    for k in range(5):
        x = 52 + k * 17; bl(4.4, (x, -101, 66), ('aco_vc', 'turq')[k % 2], (0.6, 0.5, 2), 12); malha([(x - 4, -101, 54), (x + 4, -101, 54), (x, -101, 60)], [(0, 1, 2)], 'aco_v')
    lampiao(34, F - 3, 118); pote(112, -82, 22, 9, 'jarro', 'turq', 53); barrica(-120, -80, 53, 26, 11); saco(94, -80, 53, 9, 'pano'); vaso(-104, -92, 53, 5, rnd, 'flor')
    for x, z in ((-140, 138), (134, 136), (-96, 128)):      # cipó caindo do telhado
        for k in range(5): cv([(x + k * 3, -93, z + 14), (x + k * 3 + 2, -95, z + 2 - k * 4)], [1.2, 0.3], ('folha', 'folha_c')[k % 2], 4)


@peca('canoa')
def canoa():
    """Canoa de tronco cavado, com remo, rede e cesto."""
    rnd = random.Random(402); n = 22; v, f = [], []
    for i in range(n + 1):
        t = i / n; x = -122 + 244 * t; w = 27 * math.sin(math.pi * t) ** 0.55 + 0.4; s = 15 * abs(2 * t - 1) ** 3
        for y, z in ((-w, 27 + s), (-w * 0.92, 10 + s), (0, 2 + s * 1.2), (w * 0.92, 10 + s), (w, 27 + s), (w * 0.8, 26 + s), (0, 9 + s), (-w * 0.8, 26 + s)): v.append((x, y, z))
    for i in range(n):
        for k in range(8): a = i * 8 + k; b = i * 8 + (k + 1) % 8; f.append((a, b, b + 8, a + 8))
    malha(v, f, ['madeira'] * len(f)); an(1, 0.3, (0, 0, 2), 'madeira')
    for k in range(9): x = -96 + k * 24; w = 27 * math.sin(math.pi * (x + 122) / 244) ** 0.55; cv([(x, -w * 1.02, 26), (x + 9, -w * 1.03, 14)], [0.9, 0.4], 'madeira_escura', 4)
    for x in (-58, 6, 64): cx((9, 46, 3.4), (x, 0, 25), 'madeira_escura', 0.8)
    cv([(-88, 8, 30), (30, -8, 36), (74, -16, 38)], [1.7, 1.7, 1.7], 'galho', 7); bl(1, (90, -18, 38), 'madeira', (19, 5, 1.8), 14)
    for k in range(16): bl(rnd.uniform(4, 7), (rnd.uniform(16, 52), rnd.uniform(-9, 9), 26 + rnd.uniform(0, 5)), ('corda', 'trama')[k % 2], (1.3, 1, 0.5), 8)
    tb(9, 11, 15, (-28, 0, 26), 'pal_b', lados=14); an(11, 1.4, (-28, 0, 33), 'pal_a'); bl(8, (-28, 0, 33), 'aco_vc', (1, 1, 0.4)); an(92, 1.4, (0, 0, 1.4), 'agua_c', esc=(1.35, 0.42, 1))


@peca('mesa_remedio')
def mesa_remedio():
    """A mesa do Mestre Cumbuca: pilão, frascos, folhas penduradas, fogareiro com cumbuca fervendo."""
    rnd = random.Random(403)
    for x in (-84, 84):
        for y in (-22, 22): cx((8, 8, 44), (x, y, 22), 'madeira_escura', 1.2, dobra=0.5)
    for k in range(6): cx((190, 9.4, 5), (0, -25 + k * 10, 46), MAD[k % len(MAD)], 1, dobra=0.5)
    cx((176, 4, 7), (0, -26, 30), 'madeira', 1)
    for x in (-88, 88): cv([(x, 22, 48), (x, 23, 92), (x * 0.98, 22, 140)], [3.4, 3, 2.6], 'galho', 8)
    cv([(-96, 22, 138), (0, 22, 133), (96, 22, 139)], [2.4, 2.2, 2.4], 'galho', 8); cx((168, 16, 4), (0, 18, 86), 'madeira', 1, dobra=0.5)
    for k in range(9):                        # feixes de folha e flor pendurados
        x = -80 + k * 20
        for j in range(9): a = rnd.uniform(-0.5, 0.5); cv([(x, 20, 132), (x + a * 12, 14 + rnd.uniform(-4, 4), 118), (x + a * 22, 14, 102 + rnd.uniform(-4, 6))], [0.8, 1.7, 0.3], (('folha', 'folha_c', 'folha_e'), ('flor_a', 'folha', 'flor_c'), ('pal_a', 'pal_b', 'pal_a'))[k % 3][j % 3], 4)
    for k in range(9):
        x = -70 + k * 17; h = rnd.uniform(9, 16); m = ('frasco_a', 'frasco_b', 'frasco_c', 'garrafa_verde', 'garrafa_ambar')[k % 5]; tb(4.6, 4.2, h, (x, 12, 88 + h / 2), m, lados=12); tb(1.8, 1.8, 4, (x, 12, 90 + h), 'casca', lados=8)
    tb(9, 13, 18, (-52, -6, 57), 'madeira', lados=18); tb(10.6, 10.6, 1, (-52, -6, 66.4), 'folha', lados=18); cv([(-52, -6, 62), (-42, -10, 84)], [3.4, 2.4], 'madeira_escura', 9)
    tb(14, 11, 10, (48, -4, 54), 'barro', lados=18); bl(8, (48, -4, 58), 'brasa', (1, 1, 0.4)); bl(14, (48, -4, 70), 'cabaca', (1, 1, 0.72), 18); tb(11, 11, 1.2, (48, -4, 77), 'verde_v', lados=18)
    for k in range(4): bl(2.4, (44 + k * 3, -8 + k * 2, 78), 'verde_fe' if k % 2 else 'espuma', seg=8)
    for k, x in enumerate((-20, -6, 8)): bl(6, (x, -14, 50), ('flor_c', 'folha_e', 'turq')[k], (1.2, 0.8, 0.5), 10)
    saco(-96, -30, 0, 11, 'pano'); pote(96, -30, 24, 10, 'jarro', 'turq'); pote(18, 6, 15, 6, 'barro', None, 48)


@peca('cama_hospital')
def cama_hospital():
    """Cama de ferro do hospital alagado: colchão manchado, soro pendurado, musgo."""
    rnd = random.Random(404)
    for x in (-80, 80):
        for y in (-24, 24): tb(2.6, 2.6, 58 if x < 0 else 42, (x, y, 29 if x < 0 else 21), 'hos_a', lados=9); bl(3.6, (x, y, 59 if x < 0 else 43), 'hos_a', seg=10)
        for k in range(5): tb(1.4, 1.4, 26 if x < 0 else 14, (x, -18 + k * 9, 42 if x < 0 else 34), 'hos_b', lados=6)
        cv([(x, -24, 56 if x < 0 else 40), (x, 0, 61 if x < 0 else 44), (x, 24, 56 if x < 0 else 40)], [2.2] * 3, 'hos_a', 7)
    cx((160, 5, 6), (0, -24, 22), 'hos_b', 1); cx((154, 48, 13), (0, 0, 32), 'pano_c', 4, dobra=1.4); cx((34, 40, 9), (-56, 0, 41), 'creme', 4, dobra=1.4)
    pano(-16, 78, -27, 26, 41, 3, ['hos_a', 'hos_a', 'hos_b'], 9, 13)
    for k in range(7): bl(rnd.uniform(4, 8), (rnd.uniform(-70, 70), rnd.uniform(-20, 10), 39), ('musgo_c', 'musgo_v')[k % 2], (1.4, 1, 0.25), 9)
    tb(1.6, 1.6, 104, (-94, 20, 52), 'hos_a', lados=8); cv([(-94, 20, 102), (-80, 18, 106), (-74, 16, 98)], [1.3] * 3, 'hos_a', 6); bl(7, (-74, 16, 88), 'frasco_a', (0.8, 0.6, 1.3)); cv([(-74, 16, 78), (-66, 4, 56), (-52, -6, 42)], [0.7] * 3, 'creme_s', 5)


# ---------- As Cinzas ----------
@peca('casa_cinza')
def casa_cinza():
    """Casa da Vila Queimada, refeita: embaixo a pedra preta do incêndio, em cima tábua nova, reboco claro, telha vermelha, forno de pão na lateral."""
    rnd = random.Random(411); F = -62
    cx((240, 104, 62), (0, -10, 31), 'cin_b', 3, dobra=1.4); cx((234, 98, 62), (0, -10, 90), 'cal_n', 3, dobra=1.2)
    for k in range(46):
        x, z = rnd.uniform(-112, 112), rnd.uniform(5, 58)
        if not -46 < x < 6: cx((rnd.uniform(12, 22), 3, rnd.uniform(7, 11)), (x, F - 0.6, z), ('cin_a', 'cin_b', 'cin_c')[k % 3], 1.8, dobra=0.7)
    for k in range(11):                       # a língua de fuligem que ainda sobe pela parede nova
        x = -108 + k * 21.6; cx((rnd.uniform(8, 16), 1.6, rnd.uniform(8, 26)), (x, F + 1.8, 66), 'cin_a', 3)
    for x in (-116, -46, 8, 116): cx((8, 7, 122), (x, F - 1, 61), 'madeira', 1.2, dobra=0.5)
    cx((240, 8, 8), (0, F - 2, 62), 'madeira', 1.2, dobra=0.6); cx((250, 9, 8), (0, F - 3, 120), 'madeira_escura', 1.2, dobra=0.6)
    for s in (-1, 1): cv([(s * 112, F - 3, 66), (s * 84, F - 3, 116)], [3, 3], 'madeira', 6)
    cx((42, 3, 78), (-19, F - 1, 39), 'breu_f', 0.4); tabuas(-39, 2, F - 3, 1, 76, rnd, 7.4, ('tora_c', 'madeira', 'tabua')); cx((36, 2, 5), (-19, F - 5, 22), 'ferro_escuro', 0.6); cx((36, 2, 5), (-19, F - 5, 60), 'ferro_escuro', 0.6); bl(2.2, (-6, F - 6, 40), 'latao', seg=9)
    cx((56, 20, 5), (-19, F - 10, 2.5), 'cin_c', 2, dobra=1); janela(-82, F, 92, 30, 28, 'calor'); janela(58, F, 92, 44, 28, 'calor_c')
    telhas(-134, 134, 116, 182, -94, rnd, ('telha_n', 'telha_n', 'telha_ne', 'rubra'), 11.4, 7); malha([(-134, 0, 180), (134, 0, 180), (134, 58, 118), (-134, 58, 118), (134, -92, 116), (-134, -92, 116)], [(0, 1, 2, 3), (0, 3, 5), (1, 4, 2)], 'telha_ne'); cv([(-138, 0, 184), (0, 0, 182), (138, 0, 184)], [6, 6, 6], 'telha_n', 9)
    cx((30, 26, 66), (82, 10, 200), 'cin_b', 2, dobra=1); cx((36, 32, 7), (82, 10, 234), 'cin_c', 2); tijolos(82, 206, 5, 2, -4, rnd)
    bl(1, (112, -92, 0), 'cal_ne', (40, 30, 48), 22); arco(26, 24, 6, (106, -122, 8), 'cin_b'); arco(18, 18, 5, (106, -124, 9), 'calor'); tb(6, 7, 26, (118, -84, 56), 'cin_a', lados=12)        # o forno de pão
    for k in range(6): cx((22, 5, 5), (62 + (k % 3) * 3, -112 + k * 2, 3 + (k // 3) * 5), ('tora', 'tora_e')[k % 2], 1.6)
    barrica(-104, -86, 0, 32, 13); saco(-78, -88, 0, 11, 'pano_c'); saco(-66, -94, 0, 9, 'pano'); vaso(26, -84, 0, 7, rnd, 'flor', 'barro'); vaso(58, F - 6, 74, 4, rnd, 'flor', 'madeira'); lampiao(16, F - 2, 88)
    cx((38, 3, 14), (58, F - 3.6, 57), 'madeira_escura', 1); letras('PAO', 58, F - 5.6, 52, 1.7, 'cal_n'); cx((4.4, 1.4, 1.5), (58, F - 5.6, 62.6), 'cal_n', 0.4); pedrinhas((-130, 130), -126, -100, 9, rnd, ('cin_a', 'cin_b', 'carvao'))


@peca('forno_vila')
def forno_vila():
    """O forno de aço da vila: torre de tijolo cintada de ferro, boca em brasa, fole grande de couro, calha e lingotes."""
    rnd = random.Random(412)
    for j in range(17):
        q = 66 - j * 2.5; n = max(8, int(q / 4.3)); z = 5 + j * 10.6
        for i in range(n * 2):
            a = i / (n * 2) * 6.283 + (j % 2) * 3.14 / n / 2
            if math.sin(a) > 0.35: continue
            if j < 5 and abs(math.cos(a)) < 0.34 and math.sin(a) < 0: continue
            cx((q * 3.0 / n + 2, 9, 9.6), (math.cos(a) * q, math.sin(a) * q, z), ('tijolo', 'tijolo_e', 'cin_a', 'tijolo_p')[rnd.randrange(4)], 1.4, (0, 0, a + 1.571), 0.5)
    tb(60, 26, 180, (0, 0, 92), 'tijolo_pe', lados=26)
    for z, q in ((58, 57), (112, 44), (164, 32)): an(q, 3, (0, 0, z), 'ferro_escuro'); [bl(3, (math.cos(a) * (q + 2), math.sin(a) * (q + 2), z), 'ferro', seg=8) for a in (3.6, 4.2, 4.8, 5.4, 6)]
    tb(24, 30, 18, (0, 0, 190), 'cin_b', lados=20); tb(20, 20, 2, (0, 0, 200), 'brasa', lados=20); an(28, 3, (0, 0, 199), 'cin_c')
    arco(48, 52, 10, (0, -59, 0), 'cin_b'); arco(36, 43, 8, (0, -62, 0), 'brasa'); arco(24, 31, 8, (0, -64, 0), 'fogo_c')
    for k in range(9): bl(rnd.uniform(4, 7), (rnd.uniform(-16, 16), -68, rnd.uniform(2, 9)), ('carvao', 'brasa', 'carvao')[k % 3], seg=8)
    cx((22, 50, 6), (0, -88, 5), 'cin_a', 1.6, (r(5), 0, 0)); cx((11, 48, 3), (0, -89, 8), 'fogo', 1, (r(5), 0, 0)); cx((38, 22, 7), (0, -118, 3), 'ferro_escuro', 1.4)      # a calha e a forma
    with grupo((-104, -34, 26), (0, r(-8), r(24))):         # o fole
        for s in (-1, 1): cx((82, 46, 4), (0, 0, s * 15 + 4), 'madeira', 2, (0, r(s * 9), 0), 0.6)
        for k in range(6): cx((74 - k * 3, 42, 4), (2, 0, -8 + k * 4.6), ('couro', 'casca_escura')[k % 2], 1.6)
        tb(4, 8, 32, (52, 0, 2), 'ferro_escuro', (0, r(90), 0), 12); cv([(-38, 0, 18), (-62, 0, 40), (-78, 0, 46)], [3, 2.8, 3.4], 'galho', 8)
    for y in (-60, -14): cx((60, 7, 22), (-106, y, 11), 'madeira_escura', 1.4, dobra=0.6)
    for k in range(10): cx((30, 11, 8), (104 + (k % 2) * 3 - (k // 4) * 3, -58 + (k % 4) * 13, 5 + (k // 4) * 9), ('aco_vc', 'aco_v')[k % 2], 1.6, (0, 0, r(rnd.uniform(-5, 5))))
    monte(96, -104, 34, 20, 22, 'carvao', 4); barrica(-66, -92, 0, 30, 12); tb(10, 10, 1, (-66, -92, 31), 'agua_c', lados=18)
    for x, a in ((62, 8), (70, -6)): cv([(x, -90, 0), (x + a, -76, 74)], [1.7, 1.5], 'ferro_escuro', 6); an(5, 1.2, (x + a, -76, 78), 'ferro_escuro', (r(90), 0, 0))
    lampiao(0, -58, 66)


@peca('ima')
def ima():
    """O ímã debaixo do Ferro-velho: ferradura gigante pendurada na trave, bobina de cobre, sucata grudada nas pontas, alavanca."""
    rnd = random.Random(413)
    for s in (-1, 1): cx((18, 26, 262), (s * 138, 0, 131), 'aco_ve', 2, dobra=0.8); cx((40, 46, 12), (s * 138, 0, 6), 'aco_v', 2); cv([(s * 134, -10, 190), (s * 84, -10, 256)], [5, 5], 'aco_v', 7); [bl(3, (s * 138, -14, 24 + k * 30), 'aco_vc', seg=8) for k in range(8)]
    cx((320, 30, 22), (0, 0, 268), 'aco_v', 2, dobra=0.8)
    for s in (-1, 1): corrente((s * 26, 0, 258), (s * 26, 0, 226), 0, 'ferro_escuro', 2, 7)
    pts, q = [], []
    for k in range(25): a = math.pi * k / 24; pts.append((math.cos(a) * 58, 0, 160 + math.sin(a) * 58)); q.append(23)
    pts = [(58, 0, 92)] + pts + [(-58, 0, 92)]; q = [23] + q + [23]; cv(pts, q, 'ima_v', 14); cv([(x, y - 17, z + 6) for x, y, z in pts], [5] * len(pts), 'ima_vc', 7)
    for s in (-1, 1): tb(25, 25, 26, (s * 58, 0, 84), 'aco_vc', lados=20); [an(26, 2.6, (s * 58, 0, 112 + k * 6), 'cobre_p' if k % 2 else 'cobre_pc') for k in range(8)]
    for s in (-1, 1):                         # o que ele já pegou
        for k in range(24):
            x, y, z = s * 58 + rnd.uniform(-27, 27), rnd.uniform(-24, 10), 68 - rnd.uniform(0, 28); g = (r(rnd.uniform(-60, 60)), r(rnd.uniform(-60, 60)), r(rnd.uniform(0, 180)))
            if k % 3 == 0: tb(2, 2, rnd.uniform(16, 32), (x, y, z), ('ferrugem', 'aco_v')[k % 2], g, 7)
            elif k % 3 == 1: cx((rnd.uniform(10, 22), rnd.uniform(8, 14), 2.6), (x, y, z), ('ferrugem', 'ferrugem_clara', 'aco_ve')[k % 3], 0.8, g)
            else: an(rnd.uniform(5, 9), 2, (x, y, z), ('aco_v', 'ferrugem')[k % 2], g)
    cv([(138, -16, 236), (150, -24, 130), (112, -44, 40)], [2.6] * 3, 'cobre_pe', 7); cx((40, 28, 42), (106, -46, 21), 'aco_ve', 2, dobra=0.6); cv([(106, -58, 34), (120, -66, 60)], [2.6, 2.2], 'aco_vc', 7); bl(5, (120, -66, 62), 'ima_v'); bl(3.4, (94, -61, 32), 'calor_c')
    for k in range(16): x = rnd.uniform(-120, 80); cx((rnd.uniform(9, 24), rnd.uniform(8, 16), rnd.uniform(3, 9)), (x, rnd.uniform(-52, -26), 4), ('ferrugem', 'aco_ve', 'ferrugem_clara')[k % 3], 1, (0, r(rnd.uniform(-24, 24)), r(rnd.uniform(0, 180))))


# ---------- A Baía Seca ----------
@peca('porao_casco')
def porao_casco():
    """O Porão: taverna dentro de um casco emborcado. Tábua curva e rebite, porta cortada no costado, vigias acesas, vela de toldo, corda e boia."""
    rnd = random.Random(421); n = 30; H = 176
    v, f, m = [], [], []
    perfil = [(-1, 0), (-0.99, 0.2), (-0.95, 0.42), (-0.86, 0.64), (-0.68, 0.84), (-0.36, 0.97), (0, 1), (0.4, 0.96), (0.8, 0.7), (1, 0)]
    for i in range(n + 1):
        t = i / n; x = -258 + 516 * t; k = max(0.03, math.sin(math.pi * min(1, max(0, 0.04 + t * 0.94))) ** 0.42); alto = H * (0.72 + 0.28 * k) - 24 * t
        for y, z in perfil: v.append((x, y * 82 * k, z * alto * (0.4 + 0.6 * k)))
    for i in range(n):
        for j in range(9): a = i * 10 + j; f.append((a, a + 1, a + 11, a + 10)); m.append(('nau_a', 'nau_b', 'nau_a', 'nau_e', 'nau_f', 'nau_fc', 'nau_f', 'nau_e', 'nau_a')[j] if (i + j * 3) % 11 else 'nau_fc')
    malha(v, f, m, liso=False)
    for j in (1, 2, 3, 4):                    # emendas e rebites
        pts = [(v[i * 10 + j][0], v[i * 10 + j][1] - 1, v[i * 10 + j][2]) for i in range(1, n)]; cv(pts, [1.7] * len(pts), 'nau_e', 5)
        for i in range(2, n - 1): x, y, z = v[i * 10 + j]; bl(2, (x + 6, y - 2, z - 5), 'aco_vc', seg=6)
    cv([(v[i * 10 + 6][0], 0, v[i * 10 + 6][2] + 3) for i in range(1, n)], [5.4] * (n - 1), 'nau_e', 8)                    # a quilha para o céu
    for i in range(26): x = rnd.uniform(-200, 200); tb(4, 2.4, 6, (x, -70 + rnd.uniform(-4, 4), rnd.uniform(96, 124)), 'cal_n', lados=8)
    cx((64, 14, 98), (-20, -82, 49), 'madeira_escura', 2, dobra=0.8); cx((50, 4, 88), (-20, -89, 44), 'breu_f', 0.4); cx((44, 3, 60), (-20, -90, 32), 'calor_e', 0.4); cx((30, 2, 40), (-20, -92, 26), 'calor', 0.4)
    for s in (-1, 1): folha = 0; cx((25, 3, 84), (-20 + s * 40, -96, 43), 'madeira', 1, (0, 0, r(s * 34)), 0.5)
    cx((80, 26, 6), (-20, -100, 3), 'madeira', 1.4, dobra=0.6)
    for x, z in ((-158, 62), (-104, 72), (72, 70), (128, 62), (180, 54)): tb(16, 16, 8, (x, -80, z), 'latao', (r(90), 0, 0), 20); tb(11.4, 11.4, 3, (x, -85.4, z), 'calor' if x != 128 else 'breu_f', (r(90), 0, 0), 20); cx((22, 1.6, 1.8), (x, -87.6, z), 'latao', 0.2)
    pano(-74, 34, -146, -86, 112, 9, ['vela_n', 'vela_n', 'nau_fc'], 13, 15)
    for x in (-70, 30): tb(3.2, 3, 98, (x, -144, 49), 'madeira', lados=9)
    with grupo((60, -112, 108)):              # a placa: um remo e as letras
        cx((92, 5, 24), (22, 0, 0), 'madeira', 2, (0, r(-3), 0), 0.7); letras('PORAO', 22, -3.4, -9, 2.8, 'vela_n'); cx((7, 1.4, 2), (33.4, -3.6, 8.6), 'vela_n', 0.4)
    for x in (52, 114): corrente((x - 8, -112, 119), (x - 8, -92, 138), 0, 'ferro_escuro', 0.9, 4)
    varal_luz((-70, -146, 98), (30, -146, 98), 9, 7, ('lant_a', 'calor_c'), 3.4); varal_luz((114, -112, 92), (216, -62, 82), 12, 6, ('lant_a', 'turq'), 3.4)
    for k in range(3): an(17, 5, (170 + k * 7, -98 - k * 6, 17), ('nau_fc', 'vela_n', 'nau_fc')[k], (r(78), 0, r(12)))
    barrica(-122, -108, 0, 36, 15); barrica(-150, -98, 0, 36, 15); barrica(-136, -100, 36, 30, 13); caixote(76, -112, 0, 28, 14); caixote(100, -104, 0, 22, -10)
    for k in range(4): an(15 - k * 1.4, 2.4, (-196, -92, 3 + k * 4), 'corda')
    capim(((-240, -170), (190, 240)), -88, 16, rnd); pedrinhas((-230, 230), -130, -110, 12, rnd, ('cal_ne', 'vela_ne'))


@peca('guindaste')
def guindaste():
    """O guindaste do desmanche: torre de treliça, lança com cabo e gancho, contrapeso de pedra, cabine com vidro, bandeira."""
    rnd = random.Random(422); T = 300
    cx((150, 92, 16), (0, 0, 8), 'nau_e', 3, dobra=1); cx((130, 76, 12), (0, 0, 22), 'nau_f', 2)
    P4 = [(-36, -26), (36, -26), (36, 26), (-36, 26)]
    for x, y in P4: cv([(x, y, 26), (x * 0.62, y * 0.62, T)], [5, 4], 'nau_fc', 8)
    for k in range(7):
        a, b = 26 + k * 39, 26 + (k + 1) * 39; qa, qb = 1 - 0.38 * k / 7, 1 - 0.38 * (k + 1) / 7
        for i, j in ((0, 1), (1, 2), (3, 0)): p, q = P4[i], P4[j]; cv([(p[0] * qa, p[1] * qa, a), (q[0] * qb, q[1] * qb, b)], [2, 2], 'nau_f', 6); cv([(p[0] * qb, p[1] * qb, b), (q[0] * qb, q[1] * qb, b)], [2.3, 2.3], 'nau_fc', 6)
    cx((66, 50, 10), (0, 0, T + 4), 'nau_e', 2)
    cx((52, 42, 44), (-6, -4, T + 31), 'nau_a', 3, dobra=0.8); cx((42, 3, 26), (-6, -26, T + 36), 'calor_c', 1); cx((2.4, 3, 26), (-6, -28, T + 36), 'nau_e', 0.3); cx((62, 50, 6), (-6, -4, T + 56), 'nau_f', 2)
    A, B0 = (18, 0, T + 24), (220, 0, T + 104)
    for dz in (0, 17): cv([(A[0], A[1] - 6, A[2] + dz), (B0[0], B0[1], B0[2] + dz * 0.3)], [3.4, 2.4], 'nau_fc', 7)
    for k in range(9): t, u = k / 9, (k + 0.6) / 9; cv([(A[0] + 202 * t, -5, A[2] + 80 * t), (A[0] + 202 * u, -5, A[2] + 80 * u + 17 - 12 * u)], [1.6, 1.6], 'nau_f', 5)
    cv([(-88, 0, T + 48), (18, -6, T + 26)], [5, 5], 'nau_f', 8); cx((40, 34, 40), (-94, 0, T + 42), 'cal_ne', 5, dobra=2); [cx((42, 36, 4), (-94, 0, T + 30 + k * 22), 'ferro_escuro', 1) for k in range(2)]
    tb(3.4, 3.4, 40, (4, 0, T + 78), 'nau_e', lados=9); cv([(4, 0, T + 97), (214, 0, T + 106)], [1.2, 1.2], 'ferro_escuro', 5); cv([(4, 0, T + 97), (-90, 0, T + 62)], [1.2, 1.2], 'ferro_escuro', 5); malha([(5, 0, T + 98), (5, 0, T + 116), (38, -3, T + 105)], [(0, 1, 2)], 'lant_v')
    tb(10, 10, 7, (218, 0, T + 100), 'aco_v', (r(90), 0, 0), 16); cv([(224, 0, T + 98), (225, -1, 190), (224, -2, 118)], [1.3] * 3, 'ferro_escuro', 5); cx((14, 12, 20), (224, -2, 110), 'lant_a', 3); cv([(224, -2, 100), (224, -2, 88), (234, -2, 80), (226, -2, 72), (217, -2, 79)], [2.8, 2.8, 2.6, 2.4, 1], 'aco_vc', 8)
    with grupo((212, -10, 44), (0, r(12), r(8))): cx((74, 6, 48), (0, 0, 0), 'nau_a', 2, dobra=1.4); cx((74, 7, 10), (0, -0.6, -18), 'nau_f', 1); [bl(2, (-32 + k * 10, -4, 19), 'aco_vc', seg=6) for k in range(7)]       # a chapa no ar
    for s in (-1, 1): cv([(224, -2, 72), (212 + s * 30, -10, 64 - s * 5)], [1.1, 1.1], 'ferro_escuro', 5)
    escada_mao(-20, -34, -26, 26, 200, 15, 'aco_v', 'aco_v')
    for k in range(9): cx((rnd.uniform(24, 44), 16, 3), (-86 + rnd.uniform(-8, 8), -54 + rnd.uniform(-7, 7), 2 + k * 3), ('nau_a', 'nau_f', 'nau_b')[k % 3], 1, (0, 0, r(rnd.uniform(-16, 16))))


@peca('casco_navio')
def casco_navio():
    """O navio do desmanche: costela à mostra, chapa ainda presa de um lado, marcas de giz onde bater."""
    rnd = random.Random(423)
    for k in range(9):
        x = -206 + k * 51; q = math.sin(math.pi * (k + 1.1) / 10.6) ** 0.5; cv(suave([(x, -70 * q, 4), (x, -92 * q, 60), (x + 4, -84 * q, 132 * q + 20), (x + 6, -70 * q, 186 * q + 8)], [6, 5.6, 5, 3.4], 4)[0], [6 - i * 0.2 for i in range(13)], ('nau_fc', 'nau_f')[k % 2], 8)
        cv(suave([(x, 60 * q, 4), (x, 88 * q, 60), (x + 4, 80 * q, 130 * q + 20), (x + 6, 70 * q, 176 * q)], [5, 5, 4, 3], 4)[0], [5 - i * 0.2 for i in range(13)], 'nau_e', 7)
    cx((452, 26, 14), (0, 0, 7), 'nau_e', 3, dobra=1); [cv([(-212, y * 0.6, z), (0, y, z), (210, y * 0.55, z)], [3.4] * 3, 'nau_f', 7) for y, z in ((-92, 62), (-86, 128))]
    for i in range(4):                        # chapas que faltam tirar
        for j in range(3):
            if (i, j) in ((3, 2), (2, 2), (3, 0)): continue
            x = -178 + i * 51; z = 30 + j * 46
            with grupo((x, -97 + (2 - j) * -1 + abs(i - 1.5) * 5, z), (r((1 - j) * 9), 0, r((1.5 - i) * -5))):
                cx((50, 4, 45), (0, 0, 0), ('nau_a', 'nau_b', 'nau_a')[(i + j) % 3], 1.4, dobra=1.6); [bl(1.9, (sx * 21, -3, sz * 18), 'aco_vc', seg=6) for sx in (-1, 0, 1) for sz in (-1, 1)]; j == 0 and cx((50, 4.6, 12), (0, -0.4, -15), 'nau_f', 1)
                if (i * 2 + j) % 3 == 1: an(9, 1.1, (0, -3.2, 0), 'vela_n', (r(90), 0, 0)); cx((1.6, 1, 22), (0, -3.4, 0), 'vela_n', 0.3, (0, r(40), 0))
    for x, m in ((40, 0), (94, 1), (150, 0)):
        with grupo((x, -118, 3), (r(-82), 0, r(rnd.uniform(-20, 20)))): cx((54, 4, 42), (0, 0, 0), ('nau_b', 'nau_f')[m], 1.4, dobra=2)
    for x in (24, 178): tb(3, 3, 172, (x, -112, 86), 'galho', lados=8)                  # o andaime
    for z in (62, 118): cx((176, 26, 4), (101, -108, z), 'madeira', 1, dobra=0.6)
    escada_mao(60, -128, -114, 0, 64, 15); caixote(-214, -112, 0, 24, 12); barrica(200, -108, 0, 28, 12); cv([(-120, -124, 0), (-112, -112, 40)], [2, 1.7], 'galho', 7); tb(6, 6, 22, (-112, -112, 42), 'aco_v', (0, r(90), 0), 12)
    pedrinhas((-230, 230), -146, -128, 14, rnd, ('nau_f', 'nau_e', 'nau_fc'))


@peca('cano')
def cano():
    """Um lance do cano que leva água para a Arca: ferro pintado de branco e azul, flange, cavalete, um remendo que pinga."""
    rnd = random.Random(424)
    tb(17, 17, 400, (0, 0, 44), 'cal_n', (0, r(90), 0), 22)
    for x in (-176, -60, 60, 176): tb(22, 22, 8, (x, 0, 44), 'azn', (0, r(90), 0), 22); [bl(2.2, (x - 5, math.cos(a) * 19, 44 + math.sin(a) * 19), 'latao', seg=7) for a in (2.4, 3.1, 3.8, 4.5, 5.2)]
    for x in (-118, 118): [cv([(x + s * 6, y * 20, 40), (x + s * 13, y * 32, 0)], [4, 4], 'madeira_escura', 7) for s in (-1, 1) for y in (-1, 1)]; cx((22, 54, 8), (x, 0, 26), 'madeira', 1.6, dobra=0.6)
    cx((36, 6, 26), (4, -16, 46), 'aco_v', 2, dobra=0.6); [an(18.4, 1.4, (x, 0, 44), 'corda', (0, r(90), 0)) for x in (-10, 18)]; tb(10, 10, 4, (-86, -2, 66), 'lant_v', lados=16); tb(2.4, 2.4, 12, (-86, -2, 60), 'latao', lados=8)
    for k in range(4): bl(1.6, (6 + k, -20, 30 - k * 8), 'agua_c', (0.7, 0.7, 1.5), 8)
    bl(1, (8, -26, 0), 'agua', (26, 12, 1.6), 18); [tufo(x, y, 13, 8, rnd, 9, ('folha', 'folha_c', 'folha_e')) for x, y in ((-20, -26), (34, -28), (10, -36))]


@peca('lastro')
def lastro():
    """A roda do lastro do Almirante: leme de bronze num pedestal de ferro, corrente que desce pelo chão."""
    tb(42, 48, 12, (0, 0, 6), 'nau_e', lados=24); tb(14, 22, 74, (0, 0, 46), 'nau_a', lados=18); an(17, 3, (0, 0, 28), 'latao'); an(15, 3, (0, 0, 74), 'latao'); cx((36, 32, 34), (0, 4, 98), 'nau_f', 4, dobra=1)
    with grupo((0, -22, 104), (r(82), 0, 0)):
        an(48, 5, (0, 0, 0), 'latao'); an(36, 2, (0, 0, 0), 'cobre_p'); tb(11, 11, 14, (0, 0, 0), 'cobre_pc', lados=18)
        for k in range(8): a = k / 8 * 6.283; cv([(math.cos(a) * 9, math.sin(a) * 9, 0), (math.cos(a) * 48, math.sin(a) * 48, 0), (math.cos(a) * 64, math.sin(a) * 64, 0)], [3.2, 2.8, 3.4], 'latao', 8); bl(4.4, (math.cos(a) * 65, math.sin(a) * 65, 0), 'madeira_escura', seg=10)
    for s in (-1, 1): corrente((s * 18, 2, 92), (s * 84, -30, 4), 8, 'ferro_escuro', 2.4, 8)
    tb(9, 9, 3, (0, -14, 120), 'calor_c', (r(60), 0, 0), 16); [tb(4, 2.4, 6, (x, y, 14), 'cal_n', lados=8) for x, y in ((-34, -20), (30, -28), (38, 6))]


# ---------- O Mar de Dunas ----------
@peca('barraca_feira')
def barraca_feira():
    """Barraca da feira das duas luas: pano azul com lua bordada, tapete, bandeja, lanterna acesa."""
    rnd = random.Random(431)
    for x in (-116, 116): [cv([(x, y, 0), (x * 0.98, y, h)], [3.4, 2.8], 'madeira', 8) for y, h in ((-74, 118), (44, 150))]
    cv([(-120, 44, 150), (0, 44, 156), (120, 44, 150)], [2.6] * 3, 'madeira', 7)
    pano(-126, 126, -84, 48, 158, 12, ['azn', 'azn', 'azn_c', 'azn_e'], 16, 40); pano(-116, 116, 42, 46, 150, 0, ['azn_e', 'azn'], 13, 132)
    for k in range(17):
        x = -124 + k * 15.5; cv([(x, -85, 118), (x, -87, 107)], [0.9, 0.9], 'vela_n', 5); bl(3, (x, -87, 104), ('lant_v', 'lant_a', 'vela_n')[k % 3], seg=8)
    for x, q in ((-38, 23), (44, 16)): tb(q, q, 1.4, (x, -20, 132), 'vela_n', (r(17), 0, 0), 28); tb(q * 0.84, q * 0.84, 1.4, (x + q * 0.42, -19, 134), 'azn_e', (r(17), 0, 0), 28)      # as duas luas
    for k in range(3): cx((212 - k * 26, 92 - k * 18, 1.6), (0, -30, 1 + k), ('lant_v', 'vela_n', 'azn_e')[k], 0.4)
    cx((176, 40, 5), (0, -40, 34), 'madeira', 1.4, dobra=0.7); [cx((7, 34, 32), (x, -40, 16), 'madeira_escura', 1.2) for x in (-78, 0, 78)]; pano(-88, 88, -64, -58, 37, 0, ['lant_v', 'lant_v', 'lant_a'], 9, 22)
    for k in range(9): x = -72 + k * 18; m = ('cobre_p', 'turq', 'latao', 'frasco_a', 'vela_n')[k % 5]; h = rnd.uniform(7, 15); (tb(5, 4, h, (x, -40, 37 + h / 2), m, lados=14) if k % 2 else bl(6.4, (x, -40, 41), m, (1, 1, 0.8), 14)); k % 3 == 0 and cv([(x, -40, 40), (x, -40, 60)], [1.4, 0.8], m, 7)
    varal_luz((-116, -76, 116), (116, -76, 116), 13, 7); [saco(x, y, 0, q, m) for x, y, q, m in ((-100, -4, 12, 'azn'), (-80, 6, 10, 'vela_n'), (96, 0, 13, 'pal_b'))]; tb(9, 9, 60, (92, -86, 9), 'lant_v', (0, r(90), r(14)), 14); pote(-104, -82, 26, 10, 'jarro', 'azn')


@peca('poste_lanterna')
def poste_lanterna():
    """Poste da feira: haste curva com três lanternas de papel e fita azul."""
    cv(suave([(0, 0, 0), (-3, 0, 90), (0, 0, 190), (26, -2, 238), (58, -4, 236)], [5, 4.2, 3.6, 3, 2], 6)[0], [5 - k * 0.1 for k in range(25)], 'madeira', 9); cv([(0, 0, 196), (-24, -2, 224), (-50, -4, 220)], [3, 2.4, 1.8], 'madeira', 8); [rocha(9, (x, y, 3), 'casca', sem=k + 40) for k, (x, y) in enumerate(((-9, -5), (9, -6), (2, 7)))]
    for x, z, m, q in ((58, 194, 'lant_a', 19), (-50, 184, 'lant_v', 17), (6, 146, 'lant_a', 15)):
        cv([(x, -4, z + 42 if x else z + 30), (x, -5, z + q)], [0.8, 0.8], 'corda', 4); bl(q, (x, -6, z), m, (1, 1, 1.12), 20); [an(q * math.cos(a), 0.7, (x, -6, z + q * 1.12 * math.sin(a)), 'calor_e') for a in (-0.8, -0.3, 0.3, 0.8)]
        [tb(q * 0.42, q * 0.42, 3, (x, -6, z + s * q * 1.08), 'madeira_escura', lados=12) for s in (-1, 1)]; [cv([(x + k * 2, -6, z - q * 1.1), (x + k * 2.6, -7, z - q * 1.1 - 15)], [0.8, 0.5], 'azn', 4) for k in (-1, 0, 1)]
    for k in range(4): cv([(3, -4, 176 - k * 4), (18 + k * 3, -8, 160 - k * 7), (30 + k * 4, -8, 128 - k * 6)], [1.7, 2, 0.6], ('azn', 'azn_c')[k % 2], 5)


# ---------- A Tempestade ----------
@peca('casa_monge')
def casa_monge():
    """Cela dos peregrinos: pedra roxa, cúpula de cobre com para-raio, janela redonda, sino de vento, lã secando."""
    rnd = random.Random(441); F = -74
    tb(104, 96, 112, (0, 0, 56), 'mon_a', lados=30)
    for j in range(10):
        for i in range(17):
            a = 3.14 + (i + (j % 2) * 0.5) / 17 * 3.14; q = 98 + (9 - j) * 0.7
            if abs(math.cos(a)) < 0.27 and j < 8: continue
            cx((17.6, 6, 9.8), (math.cos(a) * q, math.sin(a) * q, 7 + j * 11), ('mon_a', 'mon_b', 'mon_c', 'mon_a')[rnd.randrange(4)], 1.8, (0, 0, a + 1.571), 0.7)
    an(103, 5, (0, 0, 113), 'mon_c'); an(105, 2, (0, 0, 118), 'cobre_p')
    n, nr = 28, 9; v, f, m = [(0, 0, 196)], [], []
    for j in range(1, nr + 1):
        t = j / nr * 1.571
        for i in range(n): a = i / n * 6.283; v.append((math.cos(a) * 102 * math.sin(t), math.sin(a) * 102 * math.sin(t), 118 + 78 * math.cos(t)))
    for i in range(n): f.append((0, 1 + i, 1 + (i + 1) % n)); m.append('cobre_p')
    for j in range(1, nr):
        for i in range(n): f.append((1 + (j - 1) * n + i, 1 + j * n + i, 1 + j * n + (i + 1) % n, 1 + (j - 1) * n + (i + 1) % n)); m.append(('cobre_p', 'cobre_p', 'cobre_pe', 'turq', 'cobre_pc')[(i * 7 + j * 3) % 11 % 5])
    malha(v, f, m, liso=False)
    for i in range(14): a = 3.14 + i / 13 * 3.14; cv([(math.cos(a) * 103 * math.sin(t), math.sin(a) * 103 * math.sin(t), 118 + 79 * math.cos(t)) for t in (0.1, 0.5, 0.9, 1.3, 1.55)], [1.6] * 5, 'cobre_pe', 5)
    tb(7, 3, 16, (0, 0, 204), 'cobre_pc', lados=12); cv([(0, 0, 208), (0, 0, 262)], [2.2, 0.8], 'aco_vc', 7); [an(7 - k * 1.6, 1.1, (0, 0, 222 + k * 12), 'cobre_p') for k in range(3)]; cv([(2, 0, 214), (70, -60, 170), (104, -30, 60), (108, -34, 0)], [1.4] * 4, 'cobre_pc', 5)
    arco(56, 90, 14, (0, -94, 0), 'mon_c'); arco(42, 80, 10, (0, -99, 0), 'breu_f'); arco(38, 76, 5, (0, -104, 0), 'madeira_escura'); [cx((2, 2, 60), (x, -107, 34), 'madeira', 0.3) for x in (-10, 0, 10)]; tb(6, 6, 3, (0, -108, 52), 'calor_c', (r(90), 0, 0), 14); cx((70, 24, 6), (0, -112, 3), 'mon_c', 2, dobra=1)
    for s in (-1, 1): a = 4.712 + s * 0.72; x, y = math.cos(a) * 101, math.sin(a) * 101; tb(15, 15, 6, (x, y, 68), 'cobre_p', (r(90), 0, r(s * 41)), 20); tb(10.6, 10.6, 4, (x * 1.03, y * 1.03, 68), 'calor', (r(90), 0, r(s * 41)), 20)
    for k in range(5): x = -58 + k * 7; cv([(x, -104, 112), (x, -105, 96 - (k % 3) * 5)], [0.6, 0.6], 'corda', 4); tb(2, 2, 14, (x, -105, 88 - (k % 3) * 5), ('cobre_pc', 'raio_c')[k % 2], lados=9)
    cv([(56, -100, 108), (104, -112, 104)], [1, 1], 'corda', 4); tb(3, 3, 104, (106, -112, 52), 'galho', lados=8)
    for k in range(3): [bl(rnd.uniform(6, 9), (68 + k * 14 + rnd.uniform(-4, 4), -110, 96 - j * 8), ('vela_n', 'cal_n')[j % 2], seg=9) for j in range(4)]
    pote(-92, -76, 28, 11, 'barro', 'cobre_pc'); [rocha(rnd.uniform(6, 12), (x, -108, 3), 'mon_b', sem=int(x) + 300) for x in (-70, 56, 84)]; capim(((-120, -84), (110, 140)), -84, 9, rnd)


@peca('antena')
def antena():
    """A antena do Irmão Eco: treliça de sucata e cobre, prato remendado, fios até o chão, vidro de raio na ponta."""
    rnd = random.Random(442); T = 400; P3 = [(-52, -30), (52, -30), (0, 44)]
    for x, y in P3: cv([(x, y, 0), (x * 0.5, y * 0.5, T * 0.5), (x * 0.12, y * 0.12, T)], [5, 4, 2.8], 'aco_v', 8); cx((26, 26, 10), (x, y, 5), 'mon_b', 3, dobra=1)
    for k in range(9):
        a, b = 1 - 0.88 * k / 9, 1 - 0.88 * (k + 1) / 9
        for i, j in ((0, 1), (1, 2), (2, 0)): p, q = P3[i], P3[j]; cv([(p[0] * a, p[1] * a, T * k / 9), (q[0] * b, q[1] * b, T * (k + 1) / 9)], [2, 2], ('cobre_p', 'ferrugem', 'aco_ve')[(k + i) % 3], 6); cv([(p[0] * b, p[1] * b, T * (k + 1) / 9), (q[0] * b, q[1] * b, T * (k + 1) / 9)], [2, 2], 'aco_vc', 6)
    with grupo((0, -26, 286), (r(58), 0, r(14))):       # o prato
        n = 24; v, f, m = [(0, 0, 0)], [], []
        for j in range(1, 6):
            for i in range(n): a = i / n * 6.283; q = j * 14; v.append((math.cos(a) * q, math.sin(a) * q, q * q / 150))
        for i in range(n): f.append((0, 1 + i, 1 + (i + 1) % n)); m.append('cobre_pc')
        for j in range(1, 5):
            for i in range(n): f.append((1 + (j - 1) * n + i, 1 + j * n + i, 1 + j * n + (i + 1) % n, 1 + (j - 1) * n + (i + 1) % n)); m.append(('cobre_p', 'aco_vc', 'cobre_pc', 'ferrugem_clara')[(i // 3 + j) % 4])
        malha(v, f, m, liso=False); an(70, 2.4, (0, 0, 33), 'cobre_pe'); [cv([(math.cos(a) * 60, math.sin(a) * 60, 26), (0, 0, 62)], [1.4, 1.4], 'aco_ve', 5) for a in (0.5, 2.6, 4.7)]; bl(7, (0, 0, 62), 'raio_c', seg=14)
    cv([(0, 0, T), (0, 0, T + 74)], [2.4, 1], 'cobre_pc', 7); [an(15 - k * 3, 1.5, (0, 0, T + 14 + k * 14), 'cobre_p') for k in range(4)]; bl(8, (0, 0, T + 78), 'vidro_raio', (0.8, 0.8, 1.3), 14)
    for s in (-1, 1): cv([(s * 4, -4, T - 20), (s * 60, -26, 210), (s * 122, -40, 0)], [0.9] * 3, 'ferro_escuro', 4); rocha(10, (s * 122, -40, 4), 'mon_b', sem=70 + s)
    cx((46, 26, 34), (66, -48, 17), 'madeira', 2, dobra=0.7); [tb(5, 5, 3, (56 + k * 14, -62, 22), ('latao', 'calor_c')[k % 2], (r(90), 0, 0), 14) for k in range(2)]; cv([(66, -36, 34), (30, -24, 90), (4, -10, 200)], [1.5] * 3, 'cobre_p', 5); escada_mao(-14, -34, -22, 0, 130, 14)


@peca('radio_vigilia')
def radio_vigilia():
    """O rádio da vigília: altar de pedra, caixa de madeira com válvulas acesas, corneta de cobre, velas em volta."""
    rnd = random.Random(443)
    tb(76, 82, 12, (0, 0, 6), 'mon_b', lados=26); tb(60, 64, 20, (0, 0, 22), 'mon_a', lados=26); an(61, 2, (0, 0, 32), 'cobre_p')
    cx((86, 40, 50), (0, 2, 57), 'madeira', 5, dobra=0.8); cx((78, 3, 42), (0, -19, 57), 'madeira_escura', 3); tb(14, 14, 3, (-20, -21, 58), 'calor_c', (r(90), 0, 0), 22); an(14, 1.7, (-20, -22, 58), 'latao', (r(90), 0, 0)); cv([(-20, -24, 58), (-13, -24, 67)], [1, 0.5], 'breu_f', 5)
    for k in range(3): tb(4.6, 4.6, 5, (8 + k * 12, -22, 46), 'latao', (r(90), 0, 0), 14); [cx((30, 2, 2), (20, -21, 60 + j * 5), 'pal_a', 0.4) for j in range(3)]
    for k in range(4): x = -30 + k * 12; tb(4, 4, 11, (x, 0, 88), 'vidro', lados=12); bl(4, (x, 0, 94), 'vidro', seg=12); tb(1.8, 1.8, 8, (x, -1, 88), 'calor', lados=8)
    cv(suave([(28, 4, 82), (34, 4, 112), (24, -2, 136), (0, -14, 146)], [3.4, 4, 5.6, 9], 5)[0], [3.4 + k * 0.4 for k in range(16)], 'cobre_p', 12)
    with grupo((-10, -20, 148), (r(74), 0, r(-20))):
        n = 20; v, f = [], []
        for j in range(7): q = 8 + j * j * 0.86; v += [(math.cos(i / n * 6.283) * q, math.sin(i / n * 6.283) * q, j * 6) for i in range(n)]
        for j in range(6): f += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
        malha(v, f, ['cobre_pc' if k % 3 else 'cobre_p' for k in range(len(f))]); an(39, 1.6, (0, 0, 36), 'cobre_pe')
    for k in range(13): a = 3.0 + k / 12 * 3.4; x, y, h = math.cos(a) * 70, math.sin(a) * 66, rnd.uniform(7, 16); tb(3.4, 3.8, h, (x, y, 12 + h / 2), 'vela_n', lados=10); bl(2.2, (x, y, 14 + h + 2), 'fogo_c', (0.8, 0.8, 1.6), 8)
    cv([(-40, 6, 40), (-80, -10, 14), (-104, -24, 1)], [1.7] * 3, 'cobre_pe', 5)


@peca('porta_maquina')
def porta_maquina():
    """A entrada das Máquinas paradas: costado de ferro meio enterrado, portão redondo entreaberto, trilho de cobre, luz azul lá dentro."""
    rnd = random.Random(444); F = -70
    cx((350, 130, 210), (0, 0, 105), 'aco_ve', 10, dobra=2); cx((300, 118, 40), (10, 4, 226), 'aco_v', 8, dobra=1.4)
    for i in range(6):
        for j in range(4): cx((54, 4, 48), (-146 + i * 58, F + 4 - (i + j) % 2, 28 + j * 51), ('aco_v', 'aco_ve', 'ferrugem', 'aco_v')[(i * 3 + j) % 4], 1.6, dobra=1); [bl(2, (-146 + i * 58 + sx * 22, F, 28 + j * 51 + sz * 19), 'aco_vc', seg=6) for sx in (-1, 1) for sz in (-1, 1)]
    tb(88, 88, 16, (0, F - 4, 88), 'aco_v', (r(90), 0, 0), 34); tb(74, 74, 6, (0, F - 11, 88), 'breu_f', (r(90), 0, 0), 34); an(82, 6, (0, F - 11, 88), 'cobre_p', (r(90), 0, 0)); [bl(4.4, (math.cos(a / 14 * 6.283) * 82, F - 17, 88 + math.sin(a / 14 * 6.283) * 82), 'cobre_pc', seg=9) for a in range(14)]
    tb(42, 42, 2, (-18, F - 14, 84), 'azn_e', (r(90), 0, 0), 28); tb(20, 20, 2, (-18, F - 15, 80), 'raio_c', (r(90), 0, 0), 24)
    with grupo((44, F - 30, 88), (0, 0, r(-52))): tb(72, 72, 10, (0, 0, 0), 'aco_ve', (r(90), 0, 0), 32); an(58, 3, (0, -6, 0), 'aco_vc', (r(90), 0, 0)); an(24, 3.4, (0, -9, 0), 'cobre_p', (r(90), 0, 0)); [cv([(0, -8, 0), (math.cos(a) * 24, -9, math.sin(a) * 24)], [2, 2], 'cobre_p', 6) for a in (0.4, 2.5, 4.6)]
    for s in (-1, 1): cv([(s * 160, F - 6, 200), (s * 170, F - 20, 120), (s * 150, F - 26, 0)], [6, 6, 6], 'cobre_pe', 9); [an(9, 2, (s * 164, F - 14, z), 'aco_vc') for z in (60, 110, 160)]
    for x, h in ((-120, 60), (96, 84)): tb(13, 15, h, (x, 6, 246 + h / 2), 'aco_v', lados=16); an(14, 3, (x, 6, 246 + h), 'cobre_p')
    cv([(20, 0, 246), (20, 0, 330)], [2.4, 1], 'cobre_pc', 7); [an(13 - k * 3, 1.4, (20, 0, 262 + k * 14), 'cobre_p') for k in range(4)]
    [monte(x, -92, a, 26, h, m, k + 8) for k, (x, a, h, m) in enumerate(((-150, 70, 46, 'mon_b'), (160, 60, 34, 'mon_a'), (-70, 44, 14, 'mon_a')))]; [rocha(rnd.uniform(8, 16), (x, -112, 4), 'mon_b', sem=int(x) + 500) for x in (-196, -104, 92, 200)]


@peca('gerador')
def gerador():
    """A máquina de dentro: bobina de cobre entre dois discos, vidro com faísca, painel de ponteiro."""
    rnd = random.Random(445)
    cx((250, 96, 20), (0, 0, 10), 'aco_ve', 3, dobra=1)
    for s in (-1, 1): tb(62, 62, 14, (s * 76, 0, 86), 'aco_v', (0, r(90), 0), 30); an(54, 4, (s * 84, 0, 86), 'cobre_p', (0, r(90), 0)); cx((26, 60, 44), (s * 76, 0, 32), 'aco_ve', 3)
    for k in range(17): an(44, 4.6, (-62 + k * 7.8, 0, 86), ('cobre_p', 'cobre_pc', 'cobre_pe')[k % 3], (0, r(90), 0))
    for k in range(3): x = -46 + k * 46; tb(8, 10, 12, (x, 0, 138), 'aco_v', lados=14); tb(11, 11, 34, (x, 0, 160), 'vidro', lados=16); bl(11, (x, 0, 177), 'vidro', seg=16); cv([(x, -4, 146), (x + 5, -6, 156), (x - 4, -6, 166), (x + 2, -5, 178)], [1.6] * 4, 'raio_c', 5); an(11.6, 1.4, (x, 0, 146), 'cobre_p')
    cx((70, 12, 42), (0, -54, 40), 'madeira_escura', 2, dobra=0.7); [tb(8.4, 8.4, 3, (x, -61, 48), 'vela_n', (r(90), 0, 0), 18) or cv([(x, -63, 48), (x + 4, -63, 54)], [0.8, 0.4], 'lant_v', 4) for x in (-20, 0, 20)]; [bl(3, (-22 + k * 11, -61, 30), ('lant_v', 'lant_a', 'verde_fe')[k % 3], seg=9) for k in range(5)]
    for s in (-1, 1): cv([(s * 84, -10, 30), (s * 118, -40, 14), (s * 140, -66, 2)], [4] * 3, 'cobre_pe', 8)
    cv([(-46, 0, 188), (0, 0, 206), (46, 0, 188)], [2] * 3, 'cobre_p', 6)


MINHAS = [n for n, (f, *_r) in P.PECAS.items() if n in _TAM]

if __name__ == '__main__':
    import sys
    if not [a for a in sys.argv[1:] if not a.startswith('--')]:
        sys.argv += MINHAS
    P.main()
