"""Rahal: as construções da Vila na Pedra (Cânions), nas duas versões, a pequena e a nítida (o jeito de montar está em fazer_nitido5.py).

    LINHAS=4 python3 fazer_nitido9.py bar_pedra --amostras=11      # só uma
"""
import math
import random

import fazer_nitido5 as P
from fazer_nitido import malha, arco, folha_ripa, lampiao, pano, pedras_do_pe, tijolos, vaso, vigas  # noqa: F401
from fazer_nitido2 import MAD, barrica, caixote, corrente, deitadas, escada_mao, grupo, letras, pedrinhas, saco, tabuas  # noqa: F401
from fazer_nitido5 import C, D, RAIZ, an, bl, capim, cv, cx, fs, peca, pote, r, rocha, suave, tb, tufo  # noqa: F401

# quadro (largura, altura, pé x, pé y) e raio de cada uma: 1 unidade = 1 pixel da versão pequena
for _nome, _q in {'bar_pedra': (560, 460, 280, 356, 0), 'roldana': (480, 470, 240, 370, 0), 'curral': (560, 330, 280, 240, 0), 'mirante_pedra': (300, 500, 150, 428, 0), 'casa_velha': (420, 380, 210, 300, 0)}.items():
    C.PECAS[_nome] = (None, *_q, 1)
fs.COR.update({'breu_f': '#2c1814', 'areia_r': '#d8a074', 'calor': '#f0a848', 'calor_c': '#ffdc90', 'calor_e': '#a85a2c', 'cobre_p': '#c07040', 'cobre_pc': '#e8a470', 'azin': '#5a9a84', 'turq': '#3e9a94', 'turq_e': '#2c6e70',
               'pal_a': '#d8b468', 'pal_b': '#b08a48', 'aco_v': '#6c6a70', 'aco_vc': '#9a989c', 'aco_ve': '#444248'})
fs.refaz_paleta()
FENDA = ('folha_escura', 'cacto', 'musgo')


def mato_na_pedra(l, rnd):
    for x, y, z in l:
        for k in range(9):
            a = rnd.uniform(3.2, 6.2); d = rnd.uniform(6, 13)
            cv([(x, y, z), (x + math.cos(a) * d * 0.6, y + math.sin(a) * d * 0.5, z + rnd.uniform(3, 8)), (x + math.cos(a) * d, y + math.sin(a) * d, z - rnd.uniform(-3, 7))], [1.2, 1.1, 0.2], FENDA[k % 3], 5)


def caneca(x, y, z, q=1.0):
    tb(3 * q, 3 * q, 6 * q, (x, y, z + 3 * q), 'cobre_p', lados=12); an(2 * q, 0.6 * q, (x + 3.4 * q, y - 0.4, z + 3 * q), 'cobre_pc', (r(90), 0, 0)); tb(2.5 * q, 2.5 * q, 0.6, (x, y, z + 6.2 * q), 'pal_a', lados=12)


@peca('bar_pedra')
def bar_pedra():
    """O bar da Nhá Firma: um vão largo na rocha, balcão aceso lá dentro, telhado de vara na frente, placa com caneca de cobre."""
    rnd = random.Random(301); F = -74
    D.falesia('g', RAIZ[0], 440, 176, 232, 57, 0, 26, 0.12, racha=0.08, topo=0.08)
    cx((286, 26, 118), (0, -58, 59), 'reboco_m', 5, dobra=1.4)
    pedras_do_pe(-143, 143, F, rnd, pula=((-30, 100),))
    for a in ((-136, 28, 4, 4), (-128, 92, 3, 4), (112, 88, 4, 3), (124, 34, 4, 2)):
        tijolos(*a, F, rnd, lim=(-140, 140))
    # o vão aberto: fundo quente, prateleira de garrafa, balcão de tábua com canecas
    cx((128, 3, 88), (36, F + 0.6, 46), 'breu_f', 0.6); cx((118, 2, 62), (36, F - 0.6, 58), 'calor_e', 0.4); cx((92, 1.6, 40), (36, F - 1.6, 64), 'calor', 0.4); cx((46, 1.4, 24), (30, F - 2.4, 68), 'calor_c', 0.4)
    for z in (54, 74):
        cx((108, 4, 2.4), (36, F - 4, z), 'madeira_escura', 0.5)
        for k in range(12):
            x = -12 + k * 8.8 + rnd.uniform(-1, 1); h = rnd.uniform(7, 12); m = ('turq', 'cobre_p', 'pal_a', 'azin', 'rubra')[k % 5]
            tb(2.3, 2.1, h, (x, F - 5, z + 1 + h / 2), m, lados=10); tb(0.9, 0.9, 3.4, (x, F - 5, z + h + 2), m, lados=7)
    tabuas(-24, 96, F - 15, 0, 34, rnd, 9.4, MAD); cx((132, 19, 5), (36, F - 14, 36), 'madeira', 1.4, dobra=0.6); cx((128, 2, 3), (36, F - 17.6, 17), 'madeira_escura', 0.6)
    for x, q in ((-14, 1), (2, 0.9), (52, 1), (82, 1.1)):
        caneca(x, F - 18, 38.4, q)
    barrica(26, F - 8, 38.4, 15, 7.6)
    for s in (-32, 104):
        cx((9, 12, 98), (s, F - 4, 49), 'madeira_escura', 1.4, dobra=0.5)
    cx((152, 13, 10), (36, F - 5, 101), 'madeira', 2, dobra=0.8)
    # a porta, do lado esquerdo, com cortina de conta
    px = -84
    cx((46, 3, 90), (px, F + 0.2, 45), 'porta_escura', 0.4)
    for s in (-1, 1):
        cx((7, 8, 94), (px + s * 26, F - 2, 47), 'madeira_escura', 1, dobra=0.4)
    cx((68, 10, 8), (px, F - 3, 97), 'madeira', 1.6, dobra=0.6)
    for k in range(9):
        x = px - 19 + k * 4.8; n = 9 if 2 < k < 7 else 12
        cv([(x, F - 4, 93), (x + math.sin(k) * 1.6, F - 5, 93 - n * 3), (x + math.sin(k * 2) * 2, F - 5, 93 - n * 6)], [0.5] * 3, 'corda', 4)
        for j in range(n):
            bl(1.5, (x + math.sin(k * 2) * 2 * j / n, F - 5, 90 - j * 6), ('rubra_clara', 'turq', 'pal_a')[(j + k) % 3], seg=7)
    cx((64, 22, 5), (px, F - 11, 2.5), 'pedra', 2, dobra=1)
    # telhado de vara apoiado em quatro forquilhas, com pano listrado e luzinhas
    vigas([-130 + i * 29 for i in range(10)], F - 4, 122, rnd)
    for i in range(50):
        x = -150 + i * 6.1; cv([(x, -58, 130), (x + rnd.uniform(-1.4, 1.4), -112, 122 + rnd.uniform(-1, 1)), (x + rnd.uniform(-1.6, 1.6), -148 - rnd.uniform(0, 9), 115)], [1.8, 1.7, 1.2], ('galho', 'pal_b', 'casca', 'pal_a')[i % 4], 6)
    for y, z in ((-74, 131), (-140, 119)):
        cv([(-154, y, z), (0, y - 1, z - 1), (154, y, z)], [1.6] * 3, 'corda', 5)
    for x in (-142, -46, 54, 146):
        cv([(x + 2, -142, 0), (x - 1, -141, 60), (x, -140, 114)], [3.4, 3, 2.6], 'galho', 9); cv([(x - 1, -141, 92), (x + 9, -141, 112)], [2.2, 1.4], 'galho', 7)
        rocha(6, (x + 3, -145, 2), 'rubra_escura', sem=int(x) + 200)
    pts = [(-142 + t * 24, -146, 104 - 9 * math.sin((t % 4) / 4 * math.pi)) for t in range(13)]
    cv(pts, [0.7] * 13, 'corda', 4)
    for t in (2, 6, 10):
        x, y, z = pts[t]; tb(3, 3.8, 6, (x, y, z - 6), 'calor_c', lados=10); an(3.8, 0.7, (x, y, z - 3), 'ferro_escuro'); an(3, 0.7, (x, y, z - 9), 'ferro_escuro'); tb(3, 0.6, 3, (x, y, z - 1.6), 'ferro_escuro', lados=10)
    for k in range(13):     # bandeirinhas
        x = -136 + k * 22.6
        if abs((k * 22.6) % 96) > 12:
            malha([(x - 5, -149, 112), (x + 5, -149, 112), (x, -149, 101)], [(0, 1, 2)], ('rubra_clara', 'turq', 'pal_a', 'toldo')[k % 4])
    # a placa: tábua pendurada com uma caneca grande de cobre
    with grupo((-6, -152, 92), (0, 0, 0)):
        for s in (-1, 1):
            corrente((s * 20, 0, 24), (s * 20, 0, 9), 0, 'ferro_escuro', 0.7, 3)
        cx((56, 4, 26), (0, 0, -4), 'madeira', 1.6, dobra=0.8); cx((50, 1, 20), (0, -2.4, -4), 'madeira_escura', 1); tb(6.6, 6.6, 13, (-3, -5, -4), 'cobre_p', lados=16); an(4.4, 1.2, (5.4, -5, -4), 'cobre_pc', (r(90), 0, 0)); bl(6, (-3, -5, 3.4), 'calor_c', (1.1, 1, 0.5), 12)
    # mesa de carretel, tamboretes, barricas, potes
    tb(20, 20, 4, (108, -128, 26), 'madeira', lados=24); tb(8, 8, 24, (108, -128, 12), 'madeira_escura', lados=14); tb(16, 16, 3, (108, -128, 2), 'madeira_escura', lados=22); caneca(102, -132, 28); caneca(114, -124, 28, 0.9)
    for x, y in ((78, -136), (138, -122), (10, -112), (48, -110)):
        tb(8, 8, 4, (x, y, 19), 'pal_a', lados=16)
        for k in range(3):
            a = k * 2.1 + 0.5; cv([(x + math.cos(a) * 4, y + math.sin(a) * 4, 18), (x + math.cos(a) * 8, y + math.sin(a) * 8, 0)], [1.5, 1.3], 'galho', 6)
    barrica(-128, -96, 0, 34, 13); barrica(-134, -122, 0, 28, 11); pote(-38, -116, 22, 8.4, faixa='azul_c'); saco(136, -88, 0, 11, 'pano')
    # em cima, na pedra: a janela de quem aluga cama, com luz
    for x, z, m in ((-108, 176, 'calor'), (92, 184, 'breu_f'), (-10, 192, 'calor_c')):
        with grupo((x, -64, z)):
            arco(30, 36, 9, (0, 1, 0), 'rubra_escura'); arco(22, 30, 6, (0, -2.6, 1), m); cx((34, 9, 4), (0, -3, 0), 'rubra_clara', 1.2, dobra=1); cx((1.6, 2, 24), (0, -6, 13), 'madeira_escura', 0.3)
    mato_na_pedra(((-172, -30, 128), (164, -34, 150), (30, -62, 158), (-60, -44, 214), (178, -10, 80)), rnd); capim(((-150, -112), (118, 150)), F - 60, 20, rnd); pedrinhas((-170, 170), -164, -150, 10, rnd, ('rubra', 'rubra_escura', 'rubra_clara'))


@peca('roldana')
def roldana():
    """A boca da mina de cobre: o buraco calçado de tora, a armação alta com a roda, a gaiola de ferro pendurada e o abrigo do Tonico."""
    rnd = random.Random(302)
    D.falesia('p', RAIZ[0], 150, 110, 120, 77, 146, 40, 0.18, racha=0.08, topo=0.1)
    tb(76, 80, 1.4, (-40, -6, 0.8), 'rubra_escura', lados=30)
    cx((108, 78, 2), (-40, -6, 1.8), 'breu_f', 1)                                    # o buraco
    for s in (-1, 1):
        for k in range(2):
            cx((132, 11, 10), (-40 + rnd.uniform(-2, 2), -6 + s * 44, 5 + k * 9), ('madeira', 'madeira_escura')[k], 2, dobra=0.8); cx((11, 92, 10), (-40 + s * 60, -6, 5 + k * 9), ('madeira_escura', 'madeira')[k], 2, dobra=0.8)
    # quatro pernas de tora, travessas em X, e a roda lá em cima
    T = 232
    for sx in (-1, 1):
        for sy in (-1, 1):
            cv([(-40 + sx * 74, -6 + sy * 48, 0), (-40 + sx * 47, -6 + sy * 28, T * 0.55), (-40 + sx * 26, -6 + sy * 14, T)], [6.6, 5.8, 5], ('madeira', 'galho')[sy > 0], 10)
        cv([(-40 + sx * 66, -52, 26), (-40 + sx * 40, 16, 150)], [2.8, 2.6], 'madeira_escura', 8)
    for a, b in (((-1, 40), (1, 120)), ((1, 40), (-1, 120))):
        cv([(-40 + a[0] * 67, -50, a[1]), (-40 + b[0] * 48, -38, b[1])], [3, 3], 'madeira_escura', 8)
    for z, w in ((128, 104), (178, 80), (T, 66)):
        cx((w, 8, 8), (-40, -36 + z * 0.07, z), 'madeira', 1.4, dobra=0.6); cx((w, 8, 8), (-40, 24 - z * 0.05, z), 'madeira_escura', 1.4)
    with grupo((-40, -14, T + 26), (r(90), 0, r(10))):
        an(33, 3.4, (0, 0, 0), 'aco_v'); an(28.5, 1.4, (0, 0, 0), 'cobre_p'); tb(6, 6, 12, (0, 0, 0), 'aco_ve', lados=16)
        for k in range(8):
            a = k / 8 * 6.283; cv([(math.cos(a) * 5, math.sin(a) * 5, 0), (math.cos(a) * 31, math.sin(a) * 31, 0)], [1.7, 1.5], 'aco_vc', 7)
    for s in (-1, 1):
        cx((9, 9, 34), (-40 + s * 2, -14 + s * 11, T + 14), 'madeira_escura', 1.4)
    # a corda: da roda para a gaiola e da roda para o sarilho
    cv([(-73, -16, T + 26), (-66, -22, 160), (-52, -24, 104)], [1.7] * 3, 'corda', 6); cv([(-8, -12, T + 24), (40, -34, 140), (84, -52, 40)], [1.7] * 3, 'corda', 6)
    with grupo((-52, -24, 16)):
        cx((58, 46, 4), (0, 0, 2), 'aco_ve', 0.8); cx((62, 50, 4), (0, 0, 70), 'aco_v', 1)
        for x in range(-28, 29, 8):
            tb(1.2, 1.2, 68, (x, -23, 36), ('aco_vc', 'aco_v')[x % 16 == 0], lados=7)
        for x in (-28, 28):
            for y in (-8, 8, 23):
                tb(1.2, 1.2, 68, (x, y, 36), 'aco_v', lados=7)
        for z in (22, 46):
            cx((60, 2, 3), (0, -23.6, z), 'aco_v', 0.4)
        cv([(-24, 0, 72), (0, 0, 90), (24, 0, 72)], [2, 2, 2], 'aco_vc', 8); an(4, 1.4, (0, 0, 92), 'aco_vc', (r(90), 0, 0))
    # o sarilho com manivela
    for s in (-1, 1):
        cv([(84 + s * 24, -66, 0), (84 + s * 24, -54, 42)], [4, 3.4], 'madeira', 8); cv([(84 + s * 24, -40, 0), (84 + s * 24, -54, 42)], [4, 3.4], 'madeira_escura', 8)
        tb(14, 14, 3, (84 + s * 17, -54, 40), 'madeira_escura', (0, r(90), 0), 20)
    tb(8, 8, 34, (84, -54, 40), 'madeira', (0, r(90), 0), 18)
    for k in range(11):
        an(9.2, 1.5, (70 + k * 2.8, -54, 40), ('corda', 'pal_b')[k % 2], (0, r(90), 0))
    cv([(110, -54, 40), (120, -54, 40), (120, -62, 54), (130, -62, 54)], [2, 2, 2, 2.4], 'aco_v', 8)
    # o abrigo do Tonico: pano, rede e lampião no pé da rocha
    for x, y, h in ((118, -36, 84), (204, -30, 78)):
        cv([(x, y, 0), (x + 1, y, h)], [2.8, 2.2], 'galho', 8)
    pano(112, 210, -40, 24, 84, 9, ['toldo', 'ocre', 'toldo'], 8, 6)
    cv([(120, -34, 46), (140, -36, 30), (162, -36, 26), (184, -34, 30), (202, -30, 44)], [2, 9, 11, 9, 2], 'turq', 10); cv([(132, -40, 38), (162, -44, 33), (190, -38, 38)], [1.4] * 3, 'pal_a', 6)
    # monte de minério, carrinho, tábua com ferramentas
    for k in range(26):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 34); q = rnd.uniform(5, 10); rocha(q, (-168 + math.cos(a) * d, -26 + math.sin(a) * d * 0.6, max(2, 20 - d * 0.55)), ('rubra', 'cobre_p', 'azin', 'rubra_escura', 'cobre_pc')[k % 5], sem=k + 1)
    caixote(-150, -70, 0, 26, 12); pote(-120, -78, 18, 7)
    for k in range(3):
        cv([(-196 + k * 9, -52, 0), (-190 + k * 9, -44, 52)], [1.4, 1.3], 'galho', 6); cv([(-200 + k * 9, -48, 50), (-190 + k * 9, -45, 54), (-181 + k * 9, -42, 50)], [0.8, 1.9, 0.8], 'aco_vc', 7)
    rolo = (34, -78)
    for k in range(6):
        an(14 - (k % 2), 2, (*rolo, 2.4 + k * 3.2), ('corda', 'pal_b')[k % 2])
    tb(3.4, 1.4, 7, (24, -52, 98), 'cobre_p', lados=12)
    mato_na_pedra(((118, -4, 90), (186, -6, 74)), rnd); pedrinhas((-200, 210), -96, -78, 14, rnd, ('rubra', 'rubra_escura', 'cobre_p', 'azin'))


@peca('curral')
def curral():
    """O curral dos bodes: muro baixo de pedra seca, cerca de galho, abrigo de palha encostado e o cocho."""
    rnd = random.Random(303)
    def muro(x0, y0, x1, y1, h, vira=False):
        L = math.hypot(x1 - x0, y1 - y0); n = int(L / 13)
        for j in range(int(h / 9)):
            for i in range(n + 1):
                t = (i + (j % 2) * 0.5) / (n + 0.5); q = rnd.uniform(6.4, 8.6)
                rocha(q, (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + rnd.uniform(-1.4, 1.4), 5 + j * 8.6), ('rubra', 'rubra_clara', 'rubra_escura', 'rubra')[rnd.randrange(4)], (1.25, 1, 0.72), i + j * 31)

    muro(-206, 78, 206, 78, 40); muro(-206, 78, -214, -70, 34); muro(206, 78, 214, -70, 34); muro(-214, -76, -56, -84, 30); muro(74, -84, 214, -76, 30)
    # porteira aberta
    for x in (-50, 68):
        cv([(x, -84, 0), (x + 1, -84, 58)], [4.4, 3.8], 'madeira_escura', 9)
    with grupo((68, -84, 0), (0, 0, r(-118))):
        for z in (12, 28, 44):
            cv([(0, 0, z), (54, 0, z - 1)], [2.4, 2], 'galho', 8); cv([(108, 0, z - 1), (110, 0, z - 1)], [1, 1], 'galho', 5)
        cv([(4, -1, 10), (52, -1, 46)], [2, 1.8], 'madeira', 7); cv([(54, 0, 4), (54, 0, 50)], [2.4, 2.2], 'madeira', 7)
    # abrigo de palha no fundo, à esquerda
    for x, y, h in ((-190, 8, 66), (-112, 4, 62), (-40, 8, 66), (-190, 66, 96), (-112, 68, 98), (-40, 66, 96)):
        cv([(x, y, 0), (x + rnd.uniform(-2, 2), y, h)], [4, 3.2], 'galho', 8)
    cv([(-202, 4, 66), (-30, 4, 66)], [3.2, 3], 'madeira_escura', 8)
    for k in range(210):
        x = -206 + (k % 70) * 2.62 + rnd.uniform(-1, 1); a = k // 70; y0, y1, z0, z1 = ((40, 78, 82, 104), (16, 54, 70, 92), (-14, 28, 58, 80))[a]
        cv([(x, y1, z1), (x + rnd.uniform(-2, 2), (y0 + y1) / 2, (z0 + z1) / 2 + 2), (x + rnd.uniform(-3, 3), y0 - rnd.uniform(0, 7), z0 - rnd.uniform(0, 3))], [1.7, 1.6, 0.6], ('pal_a', 'pal_b', 'palha_1', 'palha_2')[k % 4], 5)
    for k in range(70):
        x, y = rnd.uniform(-186, -44), rnd.uniform(0, 48); a = rnd.uniform(0, 3.1); cv([(x, y, 1), (x + math.cos(a) * 9, y + math.sin(a) * 5, 2.4)], [0.8, 0.3], ('pal_a', 'pal_b')[k % 2], 4)
    # cocho de tronco com água, feixe de capim, balde, cocada de sal e lã na cerca
    cx((84, 26, 16), (116, 30, 9), 'madeira', 5, dobra=1.4); cx((74, 17, 3), (116, 30, 17), 'azul_c', 2); cx((26, 3, 1), (106, 26, 18.8), 'calor_c', 0.4)
    for k in range(60):
        a = rnd.uniform(0, 6.28); cv([(20 + math.cos(a) * 5, 48 + math.sin(a) * 3, 14), (20 + math.cos(a) * 14, 48 + math.sin(a) * 8, rnd.uniform(26, 40))], [1.2, 0.3], ('pal_a', 'palha_1', 'cacto')[k % 3], 4); cv([(20 + math.cos(a) * 5, 48 + math.sin(a) * 3, 14), (20 + math.cos(a) * 12, 48 + math.sin(a) * 7, 0)], [1.2, 0.8], ('pal_b', 'palha_2')[k % 2], 4)
    an(6, 1.5, (20, 48, 14), 'corda'); tb(7, 9, 15, (176, -20, 8), 'madeira', lados=16); an(8.4, 1, (176, -20, 11), 'aco_v'); rocha(9, (58, -30, 6), 'marmore', (1, 1, 1.1), 5)
    for k in range(12):
        bl(rnd.uniform(2.4, 4), (-160 + k * 8 + (150 if k > 6 else 0), -88 + rnd.uniform(-2, 1), 28 + rnd.uniform(0, 6)), 'creme', (1.3, 0.7, 0.8), 8)
    with grupo((-50, -90, 50)):
        cx((40, 3, 18), (-24, 0, 0), 'madeira', 1.2, (0, r(-4), 0), 0.6); cv([(-36, -2.4, -4), (-34, -2.4, 4), (-28, -2.4, 6), (-20, -2.4, 3), (-14, -2.4, 6), (-12, -2.4, -4)], [1.1] * 6, 'rubra_escura', 6)
    for x in (-196, 190, 120):
        tufo(x, -92, 18, 9, rnd, 7, ('musgo_c', 'cacto', 'folha_escura'))
    pedrinhas((-210, 210), -104, -92, 12, rnd, ('rubra', 'rubra_escura', 'rubra_clara'))


@peca('casa_velha')
def casa_velha():
    """Casa da cidade velha: a mesma rocha cavada, sem ninguém há muito tempo. Reboco caído, vão preto, viga partida, areia na porta."""
    rnd = random.Random(331); F = -60
    D.falesia('g', RAIZ[0], 340, 150, 226, 47, 0, 26, 0.13, racha=0.1, topo=0.1)
    cx((188, 20, 112), (0, -50, 56), 'rubra', 5, dobra=1.8)
    for x, z, w, h in ((-70, 30, 40, 50), (58, 26, 60, 40), (10, 96, 90, 18), (84, 88, 22, 30)):      # o que sobrou do reboco
        cx((w, 3, h), (x, F - 0.4, z), 'reboco_m', 5, dobra=1.6)
    pedras_do_pe(-96, 96, F, rnd, pula=((-66, -10),))
    for a in ((-84, 62, 5, 4), (22, 62, 5, 3), (88, 44, 4, 4), (-20, 100, 6, 2)):
        tijolos(*a, F, rnd, lim=(-96, 96))
    px = -38                                                                  # a porta: só o vão, uma tábua pendurada
    cx((44, 3, 84), (px, F - 0.6, 42), 'porta_escura', 0.4)
    for s_, h in ((-1, 88), (1, 70)):
        cx((6, 7, h), (px + s_ * 25, F - 2, h / 2), 'madeira_escura', 1, dobra=0.4)
    with grupo((px + 2, F - 3, 88), (0, r(9), 0)):
        cx((62, 9, 7), (0, 0, 0), 'madeira_escura', 1.4, dobra=0.6)
    with grupo((px - 16, F - 4, 0), (r(-7), 0, r(-16))):
        tabuas(0, 16, 0, 2, 66, rnd, 7.4, ('madeira_escura', 'galho', 'casca')); cx((17, 1.8, 4), (8, -2, 50), 'madeira_escura', 0.5)
    for x, w in ((36, 24), (74, 22)):                                        # duas janelas cegas
        cx((w, 2, 26), (x, F - 1.8, 72), 'porta_escura', 0.4); cx((w + 8, 6, 4), (x, F - 3, 58.4), 'rubra_escura', 0.8)
    tb(0.9, 0.9, 27, (31, F - 3, 72), 'madeira_escura', lados=6)
    with grupo((82, F - 4, 64), (0, r(38), 0)):
        cx((3, 2, 30), (0, 0, 0), 'galho', 0.5); cx((3, 2, 26), (6, 0, 2), 'galho', 0.5)
    cx((188, 22, 7), (-6, -54, 118), 'madeira_escura', 1, dobra=0.7)        # o beiral que caiu de um lado
    vigas([-88 + i * 27 for i in range(4)], F - 6, 116, rnd)
    for k in range(11):
        x = -96 + k * 8 + rnd.uniform(-2, 2)
        cv([(x, -40, 124), (x + rnd.uniform(-4, 4), -72 - rnd.uniform(0, 9), 121)], [1.5, 1.1], ('galho', 'casca')[k % 2], 6)
    with grupo((66, -78, 0), (0, r(-61), r(14))):
        cx((104, 7, 7), (40, 0, 4), 'madeira_escura', 1.2, dobra=0.8)
    for k in range(6):
        with grupo((44 + k * 11, -84 - (k % 3) * 5, 2), (0, 0, r(rnd.uniform(-50, 50)))):
            cx((26, 3, 1.8), (0, 0, 0), ('galho', 'casca', 'madeira_escura')[k % 3], 0.5)
    pano(px - 24, px + 6, F - 12, F - 3, 92, 26, ['pal_b', 'pal_b', 'reboco_m'], 4.6, 6)      # trapo que ficou no prego
    for x, y, a, b, h in ((px + 4, -74, 46, 17, 13), (54, -76, 40, 13, 9), (-96, -70, 26, 14, 11), (108, -60, 30, 17, 14)):    # areia entrando
        bl(1, (x, y, 0), 'areia_r', (a, b, h), 20)
    pote(-84, -76, 15, 7); an(6, 1.6, (-66, -82, 1.6), 'rubra_clara')
    for x, y, z in ((-86, -58, 168), (66, -60, 174), (4, -62, 186)):       # os vãos de cima, todos apagados
        with grupo((x, y, z)):
            arco(28, 36, 10, (0, 1, 0), 'rubra_escura'); arco(20, 30, 6, (0, -2.6, 1), 'porta_escura'); cx((32, 9, 4), (0, -3, 0), 'rubra_clara', 1.2, dobra=1)
    capim(((-104, -78), (18, 30), (92, 104)), F, 12, rnd); pedrinhas((-120, 126), -96, -74, 16, rnd, ('rubra', 'rubra_escura', 'rubra_clara'))


@peca('mirante_pedra')
def mirante_pedra():
    """A pedra do Gute: uma coluna de rocha com escada, um tablado e um pano de sombra lá em cima, sino e bandeira."""
    rnd = random.Random(304); H = 236
    D.falesia('b', RAIZ[0], 176, 120, 88, 141, 0, 8, 0.24, racha=0.08, topo=0.1); D.falesia('d', RAIZ[0], 122, 92, 176, 142, 4, 12, 0.14, racha=0.09, topo=0.04, pe=False); RAIZ[0].children[-1].location.z = 58
    for s in (-1, 1):
        cv([(-8 + s * 12, -66, 0), (-8 + s * 11.4, -54, 110), (-8 + s * 11, -46, H + 6)], [2.3, 2.1, 2], 'galho', 7)
    for k in range(17):
        t = k / 16; cv([(-22, -65 + t * 19, 9 + t * 224), (6, -65 + t * 19, 9 + t * 224 + rnd.uniform(-1.4, 1.4))], [1.8, 1.7], ('madeira', 'galho')[k % 2], 6)
    for k in range(13):      # o tablado
        cx((10, 86, 4.4), (-60 + k * 10.6, 2, H + rnd.uniform(-0.6, 0.6)), MAD[k % len(MAD)], 0.8, (0, 0, r(rnd.uniform(-1, 1))), 0.4)
    for x in (-56, 62):
        cv([(x, -36, H - 34), (x * 1.06, -40, H - 2)], [3, 3], 'madeira_escura', 7)
    for x, y, h in ((-58, -36, 92), (68, -36, 86), (-58, 40, 104), (68, 40, 100)):
        cv([(x, y, H), (x + rnd.uniform(-2, 2), y, H + h)], [2.8, 2.2], 'galho', 7)
    pano(-68, 78, -44, 44, H + 98, 10, ['toldo', 'turq', 'pal_a'], 9, 8)
    for a, b in (((24, -40), (68, -38)), ((-58, -38), (-24, -40))):
        cv([(a[0], a[1], H + 24), ((a[0] + b[0]) / 2, a[1], H + 21), (b[0], b[1], H + 24)], [1.4] * 3, 'corda', 5)
    tb(6, 2.4, 9, (68, -46, H + 46), 'cobre_p', lados=14); bl(1.8, (68, -46, H + 40), 'aco_ve', seg=8); cv([(68, -40, H + 60), (68, -46, H + 58), (68, -46, H + 50)], [1.4] * 3, 'aco_v', 6)
    cv([(-60, 42, H + 100), (-62, 42, H + 148)], [2, 1.4], 'galho', 7)
    malha([(-62, 41, H + 146), (-62, 41, H + 124), (-30, 39, H + 132), (-22, 41, H + 140)], [(0, 1, 2, 3)], 'rubra')
    caixote(30, 14, H + 2, 22, 14); pote(-34, 18, 16, 6, z=H + 2); capim(((-86, -40), (30, 88)), -56, 18, rnd)
    mato_na_pedra(((-60, -40, 96), (62, -36, 140), (40, -40, 60)), rnd); pedrinhas((-90, 96), -80, -64, 10, rnd, ('rubra', 'rubra_escura', 'rubra_clara'))


if __name__ == '__main__':
    P.main()
