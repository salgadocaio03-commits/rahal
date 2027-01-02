"""Rahal: as construções nítidas das regiões: cânions, Cinzas, Forte e rua de zinco (o jeito de montar está em fazer_nitido.py).

    LINHAS=1 python3 fazer_nitido3.py fornalha --amostras=11     # só uma
Saída: arte/nitido/. NÃO troca nada do que o jogo usa.
"""
import math
import random

import fazer_nitido as N
from fazer_nitido import (C, D, RAIZ, _n, an, arco, bl, capim, cv, cx, folha_ripa, fs, lampiao, malha, ondulada, pano, peca,  # noqa: F401
                          pedras_do_pe, pote, r, racha, roupa, tb, tijolos, vaso, vigas)
from fazer_nitido2 import (MAD, agua, areia, barrica, caixote, corrente, deitadas, escada_mao, grupo, letras, pedrinhas, pneu, saco,  # noqa: F401
                           tabuas, tambor, telhas)

fs.COR.update({'fogo': '#e8702c', 'fogo_c': '#ffc65a', 'tijolo_p': '#7a4a3c', 'tijolo_pe': '#583430', 'fuligem': '#463c3a', 'ferro': '#5e5a5c'})
fs.MANCHAS.update({
    'cinza_m': (0.05, [(0.0, 'escoria'), (0.33, 'cinza'), (0.5, 'cinza_clara'), (0.72, 'marmore_sombra')]),
    'ch_esc': (0.06, [(0.0, 'ferrugem'), (0.34, 'escoria'), (0.6, 'ferro')]),
    'ch_verm': (0.06, [(0.0, 'ferrugem'), (0.34, 'ferrugem_clara'), (0.42, 'tinta_vermelha')]),
})
fs.refaz_paleta()


def rocha(q, loc, m, esc=(1.3, 1, 0.8), sem=1): D.rocha(_n(), q, loc, m, RAIZ[0], esc, 4, sem)


def fiadas(xc, yc, z0, z1, raio, rnd, h=8, w=14, mats=('tijolo_p', 'tijolo_p', 'tijolo_pe'), falta=0.02, esp=6, ate=0.45):
    """Parede redonda de tijolo: raio(z) diz a largura. Só a parte que a câmera vê."""
    n = int((z1 - z0) / h)
    for j in range(n):
        z = z0 + (j + 0.5) * h; R = raio(z); k = max(8, int(6.283 * R / w))
        for i in range(k):
            a = (i + (j % 2) * 0.5) / k * 6.283
            if math.sin(a) > ate or rnd.random() < falta:
                continue
            q = R - esp / 2 + rnd.uniform(-0.5, 0.9)
            cx((6.283 * R / k - 0.7, esp, h - 0.8), (xc + math.cos(a) * q, yc + math.sin(a) * q, z), rnd.choice(mats), 0.9, (0, 0, a + math.pi / 2))


def arame(x0, x1, y, z, rnd, q=5.5):
    """Arame farpado em rolo."""
    n = int((x1 - x0) / 1.5)
    cv([(x0 + (x1 - x0) * i / n, y + math.sin(i * 0.62) * q, z + math.cos(i * 0.62) * q) for i in range(n + 1)], [0.5] * (n + 1), 'ferro', 4)
    for i in range(0, n, 5):
        x = x0 + (x1 - x0) * i / n; cx((2.6, 0.6, 0.6), (x, y + math.sin(i * 0.62) * q, z + math.cos(i * 0.62) * q), 'metal', 0.1, (0, r(rnd.uniform(-60, 60)), 0))


def engrenagem(R, g, m, dentes=12, m2=None):
    """No chão do grupo, virada para cima."""
    an(R, g, (0, 0, 0), m)
    for k in range(dentes):
        a = k / dentes * 6.283; cx((g * 1.9, g * 1.4, g * 1.5), (math.cos(a) * (R + g * 1.3), math.sin(a) * (R + g * 1.3), 0), m2 or m, 0.8, (0, 0, a))


# ---------- Cânions ----------
@peca('casa_rocha')
def casa_rocha():
    """Casa cavada no paredão: fachada de barro pintada, porta de tábua, janelas de ripa, e lá em cima os vãos antigos na pedra."""
    rnd = random.Random(97); F = -60
    D.falesia('g', RAIZ[0], 350, 150, 236, 31, 0, 26, 0.12, racha=0.08, topo=0.08)
    cx((200, 20, 120), (0, -50, 60), 'reboco_m', 4, dobra=1.2)
    pedras_do_pe(-100, 100, F, rnd, pula=((-66, -14),))
    for a in ((-86, 34, 5, 3), (4, 92, 4, 3), (90, 100, 4, 3), (18, 30, 5, 4), (-88, 98, 3, 3)):
        tijolos(*a, F, rnd, lim=(-98, 98))
    for x, z in ((-10, 112), (56, 60), (-78, 84)):
        racha(x, z, F, rnd)
    # faixa pintada de triângulos, como as da Vila na Pedra
    for i in range(20):
        x = -94 + i * 9.9
        if -72 < x < -8 or rnd.random() < 0.12:
            continue
        malha([(x - 4.2, F - 0.7, 104), (x + 4.2, F - 0.7, 104), (x, F - 0.7, 111)], [(0, 1, 2)], ('rubra', 'tinta_azul', 'rubra_escura')[i % 3], liso=False)
    cx((58, 1, 1.6), (48, F - 0.4, 101), 'rubra_escura', 0.3)
    # beiral: verga lavrada, pontas de viga e varas
    cx((214, 26, 8), (0, -54, 124), 'madeira_escura', 1, dobra=0.5)
    vigas([-92 + i * 26 for i in range(8)], F - 6, 122, rnd)
    for i in range(34):
        cv([(-104 + i * 6.3, -38, 130), (-104 + i * 6.3 + rnd.uniform(-1, 1), -74 - rnd.uniform(0, 7), 128.6)], [1.6, 1.3], ('galho', 'palha_e', 'casca')[i % 3], 6)
    cv([(-108, -70, 130.6), (0, -71, 130.2), (108, -70, 130.6)], [1.2] * 3, 'corda', 5)
    # porta com batente e tábuas, pano vermelho de sombra
    px = -40
    cx((42, 3, 84), (px, F - 0.4, 42), 'porta_escura', 0.4)
    for s in (-1, 1):
        cx((6, 7, 88), (px + s * 24, F - 2, 44), 'madeira_escura', 1, dobra=0.4)
    cx((64, 9, 7), (px, F - 3, 91), 'madeira', 1.4, dobra=0.6)
    with grupo((px - 18, F - 3, 0), (0, 0, r(-24))):
        tabuas(0, 30, 0, 1, 81, rnd, 7.4, ('madeira', 'galho', 'casca')); cx((30, 1.8, 5), (15, -2, 18), 'madeira_escura', 0.6); cx((30, 1.8, 5), (15, -2, 62), 'madeira_escura', 0.6); an(2.6, 0.7, (25, -3, 40), 'ferro_escuro', (r(80), 0, 0))
    cx((60, 20, 5), (px, F - 10, 2.5), 'pedra', 2, dobra=1); cx((48, 14, 4), (px + 2, F - 24, 1.6), 'pedra_escura', 2, dobra=1)
    pano(px - 30, px + 30, F - 42, F - 2, 105, 4, ['toldo', 'toldo', 'ocre'], 6.6, 14)
    for i in range(10):
        cx((4.6, 1.2, 5 + i % 3), (px - 27 + i * 6, F - 42, 88), ('toldo', 'ocre')[i % 3 == 2], 0.8)
    for s in (-1, 1):
        cv([(px + s * 30, F - 41, 0), (px + s * 29, F - 41, 45), (px + s * 30, F - 41, 92)], [1.8, 1.7, 1.5], 'galho', 8)
    # duas janelas com ripa e floreira
    for x in (38, 74):
        cx((24, 2, 26), (x, F - 0.8, 74), 'porta_escura' if x == 38 else 'luz_l', 0.4); cx((31, 6, 4), (x, F - 2.5, 89), 'madeira_escura', 0.8); cx((31, 8, 3.6), (x, F - 4, 59.4), 'madeira', 0.8)
        for i in range(3):
            tb(0.8, 0.8, 26, (x - 6.5 + i * 6.5, F - 2.4, 74), 'madeira_escura', lados=6)
        folha_ripa(x + (-15 if x == 38 else 15), F - 4, 74, 9, 28, 22 if x == 38 else -22, 'rubra', 'rubra_escura')
    vaso(34, F - 6, 61, 3.8, rnd, 'flor'); vaso(43, F - 6, 61, 3.4, rnd, 'folha'); vaso(74, F - 6, 61, 4, rnd, 'babosa')
    lampiao(-4, F, 66)
    for i in range(10):
        bl(2.4, (12 + (i % 2) * 3 - 1.5, F - 3, 98 - i * 3), 'pimenta', (0.75, 0.75, 1.4), 8)
    # nos altos do paredão: dois vãos antigos, um com luz, escada de corda e plantas nas fendas
    for x, y, z, m in ((-84, -58, 172, 'porta_escura'), (70, -60, 178, 'luz_l')):
        with grupo((x, y, z)):
            arco(30, 38, 10, (0, 1, 0), 'rubra_escura'); arco(22, 32, 6, (0, -2.6, 1), m); cx((34, 9, 4), (0, -3, 0), 'rubra_clara', 1.2, dobra=1)
            cx((1.6, 2, 26), (0, -6, 14), 'madeira_escura', 0.3); cx((22, 2, 1.6), (0, -6, 17), 'madeira_escura', 0.3)
    for s in (-1, 1):
        cv([(-84 + s * 6, -64, 172), (-84 + s * 6.4, -76, 150), (-84 + s * 6, -80, 134)], [0.8] * 3, 'corda', 5)
    for k in range(5):
        cx((14, 2, 1.8), (-84, -66 - k * 3, 167 - k * 7.4), 'galho', 0.5, (0, r(k % 3 - 1), 0))
    for x, y, z in ((-140, -30, 118), (128, -38, 146), (12, -56, 150), (-30, -40, 206), (148, -10, 84)):
        for k in range(9):
            a = rnd.uniform(3.2, 6.2); d = rnd.uniform(6, 13)
            cv([(x, y, z), (x + math.cos(a) * d * 0.6, y + math.sin(a) * d * 0.5, z + rnd.uniform(3, 8)), (x + math.cos(a) * d, y + math.sin(a) * d, z - rnd.uniform(-3, 7))], [1.2, 1.1, 0.2], ('folha_escura', 'cacto', 'musgo')[k % 3], 5)
    # na frente: potes, tear, banco, lenha, capim
    pote(23, -78, 20, 8); pote(38, -76, 14, 6, faixa='azul_c'); pote(97, -77, 23, 9)
    cx((40, 11, 3.4), (66, -77, 15), 'madeira', 0.8, dobra=0.5)
    for x in (51, 81):
        cx((4, 9, 14), (x, -77, 7), 'madeira_escura', 0.7)
    bl(4, (58, -77, 20), 'ocre', (1, 1, 0.9), 12); cx((14, 11, 1.4), (74, -78, 17.4), 'pano_roxo', 0.4, dobra=0.4)
    for i in range(7):
        tb(2.8, 2.8, 24, (-84 + (i % 4) * 6 + (i // 4) * 3, -72, 3 + (i // 4) * 5), ('galho', 'casca', 'madeira_escura')[i % 3], (r(90), 0, 0), 9)
    capim(((-100, -72), (-12, 20), (84, 100)), F, 26, rnd); pedrinhas((-120, 130), -92, -74, 9, rnd, ('rubra', 'rubra_escura', 'rubra_clara'))


# ---------- As Cinzas ----------
@peca('casa_queimada')
def casa_queimada():
    """Casa que pegou fogo: paredes quebradas com o tijolo à mostra, vigas viradas carvão, e o que sobrou de quem morava ali."""
    rnd = random.Random(12); a, b, g = 'cinza_m', 'marmore_sombra', 'fuligem'
    D.ruina('fundo', RAIZ[0], (-116, 66), (116, 66), [118, 122, 108, 112, 84, 70, 76, 52, 58, 40, 30], 16, a, b, g)
    D.ruina('esq', RAIZ[0], (-116, -66), (-116, 66), [58, 66, 60, 84, 96, 112, 118], 16, a, b, g)
    D.ruina('dir', RAIZ[0], (116, -66), (116, 66), [20, 26, 44, 36, 48, 34, 30], 16, a, b, g)
    D.ruina('fr1', RAIZ[0], (-116, -66), (-34, -66), [58, 64, 50, 56, 34, 18], 16, a, b, g)
    D.ruina('fr2', RAIZ[0], (28, -66), (116, -66), [26, 38, 30, 34, 20], 16, a, b, g)
    def tij(x0, x1, y, z, linhas, m=('tijolo_p', 'tijolo_pe', 'escoria')):
        for j in range(linhas):
            n = int((x1 - x0) / 10.6); fal = abs(j - linhas // 2)
            for i in range(fal // 2, n - fal // 2 - (rnd.random() < 0.4)):
                cx((9.4, 2, 4.8), (x0 + (i + 0.5) * 10.6 + (j % 2) * 5, y - 0.7, z + j * 5.8), rnd.choice(m), 0.7)
    tij(-104, -66, -74, 26, 5); tij(44, 80, -74, 10, 3); tij(-98, -62, 58, 84, 4); tij(-24, 20, 58, 26, 5); tij(40, 74, 58, 20, 4)
    for x0, x1, y, h in ((-112, -40, -66, (58, 64, 50, 56, 40)), (-104, 96, 66, (120, 114, 108, 90, 70, 72, 56, 50, 40, 32))):   # tijolo solto na quebra
        for i in range(int((x1 - x0) / 13)):
            t = i * 13 / (x1 - x0) * (len(h) - 1); k = int(t); z = h[k] + (h[min(k + 1, len(h) - 1)] - h[k]) * (t - k)
            if rnd.random() < 0.7:
                cx((9.6, 13, 5), (x0 + i * 13 + 5, y, z - 1), rnd.choice(('tijolo_p', 'escoria', 'cinza_clara')), 0.9, (0, r(rnd.uniform(-14, 14)), r(rnd.uniform(-9, 9))))
    # janela queimada, com o batente em carvão e a fuligem que subiu
    cx((34, 18, 30), (-56, 66, 74), 'carvao', 1)
    for s in (-1, 1):
        cx((5, 6, 36), (-56 + s * 18, 57, 74), 'fuligem', 0.8, (0, r(s * 3), 0), 0.6)
    cx((44, 7, 5), (-56, 56.6, 91), 'fuligem', 0.8, (0, r(-5), 0), 0.6)
    for i in range(7):
        cx((5.6, 1, 9 + rnd.uniform(0, 13)), (-73 + i * 5.6, 57.4, 97 + (i % 3) * 2), 'fuligem', 1.4)
    cx((214, 116, 3), (0, 0, 1.5), 'fuligem', 1, dobra=1)
    for i in range(70):   # cinza clara e brasa morta no chão
        rocha(rnd.uniform(1.4, 4), (rnd.uniform(-104, 104), rnd.uniform(-54, 52), 3.4), rnd.choice(('cinza', 'cinza_clara', 'carvao', 'escoria')), (1.6, 1.2, 0.5), i % 9)
    # vigas caídas, com casca de carvão quebrada
    for i in range(6):
        x = -92 + i * 35; comp = 128 - (i % 3) * 14; inc = r(-46 - i * 5); tor = r(rnd.uniform(-16, 16))
        with grupo((x + 4, 12 - (i % 2) * 12, 44 - i * 4), (inc, tor, 0)):
            tb(6, 4.6, comp, (0, 0, 0), 'carvao' if i % 3 else 'fuligem', lados=9)
            for k in range(16):
                a1 = rnd.uniform(0, 6.28); z = rnd.uniform(-comp / 2 + 4, comp / 2 - 4); cx((4, 1.6, 6), (math.cos(a1) * 5.2, math.sin(a1) * 5.2, z), rnd.choice(('fuligem', 'carvao', 'escoria')), 0.5, (0, 0, a1 + 1.57))
            for k in range(3):
                cv([(0, 0, comp / 2 - 2), (rnd.uniform(-3, 3), rnd.uniform(-3, 3), comp / 2 + rnd.uniform(4, 9))], [2, 0.3], 'carvao', 5)
    for x, y, w, gz, gy in ((-40, -22, 60, 20, 6), (56, -30, 52, -34, -8), (8, 30, 66, 8, 4)):
        cx((w, 5, 3), (x, y, 9), 'carvao', 0.7, (0, r(gy), r(gz)), 0.5)
    # o que sobrou: cama de ferro, panela, moldura, boneca, porta caída
    with grupo((66, 18, 3)):
        for s in (-1, 1):
            cv([(s * 17, 22, 0), (s * 17, 22, 26), (0, 22, 33), (-s * 0.1, 22, 33)], [1.1] * 4, 'ferro', 6); cv([(s * 17, -22, 0), (s * 17, -22, 17)], [1.1] * 2, 'ferro', 6); cv([(s * 17, 22, 11), (s * 17, -22, 10)], [1.1] * 2, 'ferro', 6)
        for k in range(4):
            cv([(-10 + k * 6.6, 22, 11), (-10 + k * 6.6, 22, 30)], [0.7] * 2, 'ferro', 5)
        for k in range(6):
            cv([(-17, -18 + k * 7.6, 11), (0, -18 + k * 7.6, 8), (17, -18 + k * 7.6, 11)], [0.6] * 3, 'ferro', 5)
        cx((13, 9, 2), (-6, 12, 12), 'marmore_sombra', 0.8, (0, 0, r(14)), 1)
    bl(7, (-70, -30, 7), 'ferro', (1, 1, 0.7), 14); an(6.6, 1, (-70, -30, 10.4), 'metal'); tb(5.6, 5.6, 0.8, (-70, -30, 10.4), 'carvao', lados=14)
    with grupo((-6, -82, 3), (r(8), r(-4), r(-13))):   # a porta, no chão da entrada
        for i in range(5):
            cx((7, 56 - (i * 13) % 9, 2.4), (-15 + i * 7.4, 0, 0), ('carvao', 'fuligem', 'escoria')[i % 3], 0.6, dobra=0.5)
        for y in (-18, 18):
            cx((36, 5, 2), (0, y, 2), 'fuligem', 0.6)
        an(2.4, 0.7, (12, 0, 2.4), 'metal')
    for i in range(16):
        rocha(rnd.uniform(5, 11), (rnd.uniform(-100, 100), rnd.uniform(-52, 40), 5), rnd.choice(('cinza_clara', 'escoria', 'carvao', 'cinza')), sem=i)
    for i in range(12):
        x = rnd.uniform(-130, 140); y = rnd.uniform(-98, -78)
        if i % 2:
            cx((9.6, 6, 5), (x, y, 2.4), rnd.choice(('tijolo_p', 'tijolo_pe', 'cinza_clara')), 0.9, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3))
        else:
            rocha(rnd.uniform(4, 9), (x, y, 3), rnd.choice(('cinza_clara', 'marmore_sombra', 'escoria')), sem=40 + i)
    for k in range(3):   # um broto verde
        cv([(98, -80, 0), (98 + (k - 1) * 2, -81, 6), (98 + (k - 1) * 6, -83, 9)], [0.9, 1.1, 0.2], 'folha_palmeira', 5)


@peca('chamine')
def chamine():
    """Chaminé de tijolo, com cintas de ferro, escada de grampo e a boca quebrada e preta."""
    rnd = random.Random(101)
    def R(z): return 41 - 0.0665 * z
    tb(39, 21, 292, (0, 0, 146), 'tijolo_pe', lados=30)
    tons = ('telha', 'telha', 'tijolo_p', 'tijolo_e', 'ferrugem')
    fiadas(0, 0, 18, 196, R, rnd, 8.4, 13, tons, 0.025, 5, 0.3); fiadas(0, 0, 196, 288, R, rnd, 8.4, 11, ('telha', 'tijolo_pe', 'escoria', 'tijolo_p'), 0.04, 5, 0.3)
    # base quadrada com portinhola
    cx((92, 44, 18), (0, -21, 9), 'pedra_escura', 2.4, dobra=1.2)
    for i in range(7):
        cx((12, 5, 8), (-39 + i * 13, -43, 5), rnd.choice(('pedra', 'pedra_escura')), 1.8, dobra=0.8); cx((12, 5, 7), (-33 + i * 13 - 6 * (i == 6), -43, 13), rnd.choice(('pedra', 'pedra_escura')), 1.8, dobra=0.8)
    arco(28, 36, 7, (0, -40, 14), 'tijolo_e'); arco(20, 30, 5, (0, -43, 15), 'ferro_escuro')
    for z in (22, 34):
        cx((21, 1.6, 2.6), (0, -46.4, z), 'ferrugem', 0.4); bl(1.2, (-8, -47, z), 'metal', seg=6); bl(1.2, (8, -47, z), 'metal', seg=6)
    an(2.4, 0.7, (6, -47, 28), 'metal', (r(80), 0, 0))
    for i in range(6):
        cx((3, 1, 5 + i % 3 * 3), (-8 + i * 3.4, -42, 49 + (i % 3)), 'fuligem', 0.8)
    # cintas com parafuso
    for z in (74, 132, 190, 246):
        an(R(z) + 0.8, 2, (0, 0, z), 'ferrugem', esc=(1, 1, 1.5)); cx((9, 5, 7), (-9 + z * 0.09, -R(z) - 1.4, z), 'ferrugem_clara', 0.8)
        for s in (-1, 1):
            bl(1.1, (-9 + z * 0.09 + s * 2.6, -R(z) - 4.4, z), 'ferro_escuro', seg=6)
    # escada de grampo
    a = -1.05
    for k in range(27):
        z = 26 + k * 9.6
        if k in (9, 18):
            continue
        q = R(z); x, y = math.cos(a) * q, math.sin(a) * q; tx, ty = -math.sin(a) * 6, math.cos(a) * 6; nx, ny = math.cos(a) * 5, math.sin(a) * 5
        cv([(x - tx, y - ty, z), (x - tx + nx, y - ty + ny, z), (x + tx + nx, y + ty + ny, z), (x + tx, y + ty, z)], [0.9] * 4, 'metal' if k % 4 else 'ferrugem', 5)
    # boca quebrada: tijolos soltos, buraco escuro, fuligem escorrida
    for i in range(16):
        g = i / 16 * 6.283; alto = (13, 9, 3, 0, 5, 11, 14, 8, 2, 0, 4, 9, 12, 14, 10, 12)[i]
        for j in range(int(alto // 6) + 1):
            cx((8, 5, 6.4), (math.cos(g) * 20, math.sin(g) * 20, 291 + j * 6.8), rnd.choice(('tijolo_pe', 'fuligem', 'telha')), 0.9, (0, 0, g + 1.57))
    tb(17, 17, 1, (0, 0, 293), 'carvao', lados=20)
    for i in range(11):
        g = rnd.uniform(3.4, 6.0); z = rnd.uniform(262, 284); w = rnd.uniform(3, 6)
        cx((w, 1, rnd.uniform(10, 30)), (math.cos(g) * (R(z) + 1), math.sin(g) * (R(z) + 1), z), 'fuligem', 0.8, (0, 0, g + 1.57))
    racha(14, 172, -29, rnd, 'carvao', 7)
    # entulho no pé
    rocha(15, (-34, -46, 6), 'telha', (1.3, 1, 0.8), 2)
    for i in range(13):
        cx((11, 6, 5.6), (rnd.uniform(-58, 56), -50 - rnd.uniform(0, 16), 2.6), rnd.choice(('telha', 'tijolo_p', 'tijolo_pe', 'fuligem')), 0.9, (r(rnd.uniform(-25, 25)), r(rnd.uniform(-25, 25)), rnd.random() * 3))
    capim(((-46, 46),), -44, 12, rnd)


@peca('fornalha')
def fornalha():
    """O alto-forno da Forja: tijolo preto em fiadas, cintas, canos de ar, relógio de pressão e a calha de ferro derretido."""
    rnd = random.Random(103); Y = 10
    def R(z): return 99 - 0.262 * z
    tb(95, 47, 190, (0, Y, 95), 'tijolo_pe', lados=40)
    fiadas(0, Y, 2, 188, R, rnd, 9, 16, ('tijolo_p', 'tijolo_pe', 'tijolo_p', 'telha', 'fuligem'), 0.02, 6, 0.3)
    for z in (34, 82, 130, 176):
        an(R(z) + 0.6, 3, (0, Y, z), 'ferro_escuro', esc=(1, 1, 1.5))
        for k in range(15):
            a = -math.pi * (k + 0.5) / 15; bl(1.5, (math.cos(a) * (R(z) + 3.6), Y + math.sin(a) * (R(z) + 3.6), z), 'ferro', seg=8)
    for k in range(5):   # tirantes em pé
        a = -math.pi * (k + 0.5) / 5
        if k == 2:
            continue
        cv([(math.cos(a) * (R(4) + 2), Y + math.sin(a) * (R(4) + 2), 4), (math.cos(a) * (R(186) + 2), Y + math.sin(a) * (R(186) + 2), 186)], [2.6, 2.2], 'ferro_escuro', 6)
    # chaminé de chapa com rebites e fogo no alto
    tb(48, 44, 8, (0, 14, 190), 'ferro_escuro', lados=30)
    tb(44, 34, 96, (0, 14, 236), 'ch_esc', lados=30)
    for z, q in ((206, 43), (236, 39.6), (264, 36.4)):
        an(q, 1.6, (0, 14, z), 'ferrugem')
        for k in range(12):
            a = -math.pi * (k + 0.5) / 12; bl(1, (math.cos(a) * (q + 1.6), 14 + math.sin(a) * (q + 1.6), z), 'metal', seg=6)
    an(35, 4.4, (0, 14, 284), 'ferrugem'); tb(31, 31, 1, (0, 14, 282), 'fogo', lados=26)
    for i in range(9):
        a = i * 2.4; q = 6 + i * 2.4; bl(4, (math.cos(a) * q, 14 + math.sin(a) * q, 283), ('fogo_c', 'fogo', 'carvao')[i % 3], (1.3, 1.3, 0.6), 8)
    # boca: arco de tijolo, grade de ferro erguida e o fogo
    cx((94, 30, 74), (0, -76, 37), 'tijolo_pe', 5, dobra=0.8)
    for j in range(8):
        for i in range(7):
            x = -42 + i * 14 + (j % 2) * 7 - 3
            if abs(x) < 34 and j < 7 or abs(x) > 42:
                continue
            cx((13, 3, 8), (x, -91.6, 5 + j * 9.2), rnd.choice(('tijolo_p', 'tijolo_pe', 'telha')), 0.9)
    arco(70, 68, 6, (0, -91, 0), 'telha')
    for i in range(13):
        a = math.pi * (i + 0.5) / 13; cx((7.4, 4, 9), (math.cos(a) * 35, -94, 33 + math.sin(a) * 35), ('tijolo_e', 'telha', 'tijolo_p')[i % 3], 0.9, (0, -a + 1.57, 0))
    arco(58, 60, 4, (0, -94, 0), 'carvao'); arco(52, 54, 3, (0, -95, 1), 'fogo'); arco(38, 41, 3, (0, -96, 1), 'fogo_c')
    for i in range(9):
        bl(rnd.uniform(4, 6.6), (-22 + i * 5.6, -98, 4 + (i * 5) % 6), ('carvao', 'fogo', 'escoria')[i % 3], (1.2, 0.8, 0.9), 8)
    cx((62, 3, 13), (0, -98, 53), 'ferro_escuro', 0.8)
    for i in range(7):
        cx((3, 3, 12), (-24 + i * 8, -98.6, 42), 'ferro_escuro', 0.6)
    for s in (-1, 1):
        cx((5, 5, 66), (s * 33, -97, 33), 'ferro_escuro', 0.8); corrente((s * 27, -99, 60), (s * 27, -96, 82))
    # a calha, com o ferro correndo, e a forma no fim
    cx((24, 34, 7), (0, -109, 4), 'ferro_escuro', 1.6, dobra=0.5); cx((13, 34, 5), (0, -109.4, 7.2), 'fogo', 1.6); cx((7, 34, 5), (0, -109.6, 8), 'fogo_c', 1.6)
    cx((36, 15, 6), (0, -126, 3), 'escoria', 1.4, dobra=0.6); cx((28, 9, 3), (0, -126, 5.6), 'fogo_c', 1.4)
    # contrafortes, canos de ar, válvula e o relógio
    for s in (-1, 1):
        cx((22, 50, 92), (s * 92, -20, 46), 'tijolo_pe', 3, dobra=0.8)
        for j in range(9):
            for i in range(2):
                cx((10, 3, 9), (s * 92 - 5.4 + i * 10.8, -45.4, 7 + j * 10), rnd.choice(('tijolo_p', 'tijolo_pe', 'telha')), 0.9)
        cx((27, 55, 6), (s * 92, -20, 95), 'pedra_escura', 1.6, dobra=0.8)
        cv([(s * 126, -8, 92), (s * 104, -8, 122), (s * 84, -6, 151), (s * 56, -2, 168)], [9, 9, 9, 9], 'ch_fer', 14)
        for x, y, z in ((s * 126, -8, 92), (s * 94, -7, 137), (s * 60, -3, 166)):
            an(10, 2, (x, y, z), 'ferro_escuro', (0, r(-s * 36), 0))
    an(8, 1.6, (-104, -20, 122), 'pimenta', (r(90), 0, 0)); tb(1.6, 1.6, 9, (-104, -16, 122), 'ferro_escuro', (r(90), 0, 0), 6)
    for k in range(3):
        cx((15, 1.6, 2), (-104, -20, 122), 'pimenta', 0.3, (0, r(k * 60), 0))
    tb(10, 10, 4, (44, -72, 100), 'ocre', (r(80), 0, 0), 20); tb(8, 8, 4.6, (44, -72.6, 100), 'reboco_branco', (r(80), 0, 0), 20); cx((1.4, 1, 8), (46, -75.6, 102), 'pimenta', 0.2, (0, r(38), 0))
    cv([(44, -68, 90), (44, -72, 76), (56, -72, 66)], [1.6] * 3, 'ocre', 7)
    # passarela com escada, lá em cima
    for i in range(9):
        a = -2.7 + i * 0.29; q = R(146) + 8; cx((19, 13, 2.4), (math.cos(a) * q, Y + math.sin(a) * q, 146), ('madeira', 'madeira_escura', 'galho')[i % 3], 0.6, (0, 0, a + 1.57))
        if i % 2 == 0:
            q += 6; tb(1, 1, 18, (math.cos(a) * q, Y + math.sin(a) * q, 156), 'ferro', lados=6)
    cv([(math.cos(-2.75 + i * 0.12) * (R(146) + 14), Y + math.sin(-2.75 + i * 0.12) * (R(146) + 14), 165) for i in range(21)], [1] * 21, 'ferro', 5)
    escada_mao(-50, -98, -58, 0, 148, 15, 'ferro', 'metal')
    # carvão, pás, barras prontas e o carrinho
    for s in (-1, 1):
        for i in range(24):
            q = rnd.uniform(4, 10); d = rnd.uniform(0, 1); x = s * (106 + rnd.uniform(-26, 26) * (1 - d * 0.5))
            rocha(q, (x, -88 + rnd.uniform(-18, 10), 3 + d * 11), ('carvao', 'escoria', 'carvao', 'fuligem')[i % 4], (1.2, 1, 0.8), i % 9)
    cv([(82, -104, 2), (74, -92, 54)], [1.3, 1.2], 'madeira', 6); cx((11, 2, 14), (83, -106, 7), 'ferro', 1, (r(-14), r(-8), 0)); cx((8, 2, 2), (73.6, -91.6, 55), 'madeira', 0.5)
    for i in range(6):
        cx((30, 6, 5), (-88 + (i // 3) * 3, -112 + (i % 3) * 7 - (i // 3) * 3, 2.6 + (i // 3) * 5.6), ('ferro', 'metal', 'ferro')[i % 3], 1, (0, 0, r(4)))
    lampiao(-92, -46, 70)


# ---------- o Forte da Ferrugem ----------
def _chapa_do_forte(x, y, h, m, inc, k, rnd, base=0):
    """Cada folha da muralha veio de um lugar: chapa lisa com rebite, folha ondulada, tábua de vagão, porta de carro."""
    with grupo((x, y, 0), (0, r(inc), 0)):
        z = base + (h - base) / 2; q = h - base; tipo = k % 5
        cx((44, 6, q), (0, 1.5, z), 'ch_esc', 1)
        if tipo in (0, 3):
            ondulada(45, q, (0, -4, z), m, 500 + k, passo=6.4, amp=1.6)
        elif tipo == 1:
            n = int(q // 34) + 1
            for j in range(n):
                cx((45, 7, q / n - 1), (0, 0, base + (j + 0.5) * q / n), m, 0.8, dobra=1)
                for s in (-1, 1):
                    for i in range(6):
                        bl(1.2, (-19 + i * 7.6, -4.4, base + (j + 0.5) * q / n + s * (q / n / 2 - 3.4)), 'ferro_escuro', seg=6)
        elif tipo == 2:
            tabuas(-22, 22, -1.6, base, h, rnd, 7.4, ('madeira_escura', 'casca_escura', 'madeira', 'casca_escura'), 4, 7)
            for j in (0.18, 0.62):
                cx((44, 2, 6), (0, -5, base + q * j), 'ferro_escuro', 0.5)
        else:
            cx((45, 7, q), (0, 0, z), m, 1, dobra=1.4)
            if base == 0:
                cx((36, 3, 44), (0, -3.6, q * 0.46), 'ch_verm' if k % 2 else 'ch_lata', 4); cx((29, 3.4, 17), (0, -4.6, q * 0.46 + 9), 'carvao', 3); cx((8, 2, 2), (10, -6, q * 0.46 - 5), 'metal', 0.6)
            for i in range(9):
                bl(1.2, (rnd.choice((-20, 20)), -4.4, base + 6 + i * (q - 12) / 9), 'ferro_escuro', seg=6)
        for i in range(3):   # solda e ferrugem escorrida
            cx((rnd.uniform(1.4, 2.6), 1, rnd.uniform(10, 26)), (rnd.uniform(-18, 18), -5.6 if tipo in (0, 3) else -4, base + q * rnd.uniform(0.5, 0.9)), 'ferrugem', 0.5) if tipo in (1, 4) else None


def _muro_ferro(rombo):
    rnd = random.Random(2); r2 = random.Random(107); topo = []
    for i in range(11):
        x, h = -215 + i * 43, rnd.uniform(150, 184)
        dy, m, inc = rnd.uniform(-5, 5), rnd.choice(('ch_fer', 'ch_fer', 'ch_fer', 'ch_esc', 'ch_zinco')), rnd.uniform(-2, 2)
        b = 62 if rombo and i in (6, 7) else 0
        _chapa_do_forte(x, dy, h - 6 + b * 0, m, inc, i + (3 if rombo else 0), r2, b); topo.append((x, h - 6))
    cx((474, 5, 140), (0, 8, 80 if not rombo else 132), 'fuligem', 1) if not rombo else None
    # trilhos de trem atravessados, com talas
    trechos = [(128, -240, 240)] + ([(50, -240, 11), (50, 119, 240)] if rombo else [(50, -240, 240)])
    for z, x0, x1 in trechos:
        cx((x1 - x0, 5, 12), ((x0 + x1) / 2, -9, z), 'ferro_escuro', 0.8); cx((x1 - x0, 8, 3.4), ((x0 + x1) / 2, -10, z + 5.4), 'ferro', 0.8); cx((x1 - x0, 9, 2.6), ((x0 + x1) / 2, -10, z - 5.6), 'ferrugem', 0.6)
        x = x0 + 14
        while x < x1 - 8:
            cx((13, 3, 9), (x, -14, z), 'ferrugem', 0.6)
            for s in (-1, 1):
                bl(1.4, (x + s * 4, -16, z), 'metal', seg=6)
            x += 58
    # pontas de ferro no alto e arame em rolo
    for i, (x, h) in enumerate(topo):
        for q in (-13, 2, 15):
            if (i * 3 + q) % 4:
                cv([(x + q, 0, h - 4), (x + q + (i % 3 - 1) * 2, -2, h + 9), (x + q + (i % 3 - 1) * 4, -4, h + 17)], [1.4, 1.2, 0.2], 'ferro', 5)
    arame(-238, -52 if not rombo else 238, -4, 186, r2); arame(52, 238, -4, 186, r2) if not rombo else None
    return r2


@peca('muro_forte')
def muro_forte():
    """Um lance da muralha do Forte: chapa de vagão, folha ondulada e porta de carro, estacas na base e a torre de vigia no meio."""
    rnd = _muro_ferro(False)
    for i in range(9):   # estacas
        x = -208 + i * 52
        cv([(x, -22, 0), (x + 1, -36, 48), (x, -50, 92)], [6.8, 5, 0.4], 'madeira_escura' if i % 2 else 'casca_escura', 8); an(5.8, 1, (x + 0.8, -34, 42), 'corda', (r(16), 0, 0))
    for i in range(16):   # sacos de areia
        x = -120 + (i % 9) * 15 + (i // 9) * 7.5 + (230 if i % 9 > 4 else 0) - 60 * 0; bl(1, (x if abs(x) > 40 else x + 90, -36, 4 + (i // 9) * 7), 'lona_e' if i % 3 else 'lona_tenda', (9, 6, 4.6), 12)
    # torre: chapas rebitadas, janela acesa, varanda e telhado
    cx((88, 68, 208), (0, 26, 104), 'ch_fer', 2, dobra=1)
    for j in range(6):
        for i in range(2):
            cx((43, 3, 33), (-22 + i * 44, -8.6, 18 + j * 35), ('ch_fer', 'ch_esc', 'ch_fer', 'ch_zinco', 'ch_fer', 'ch_fer', 'ch_esc')[(j * 2 + i) % 7], 0.8, dobra=0.8)
            for s in (-1, 1):
                for q in range(6):
                    bl(1.1, (-22 + i * 44 + s * 19, -10.6, 5 + j * 35 + q * 5.4), 'ferro_escuro', seg=6)
    for s in (-1, 1):
        cx((7, 7, 212), (s * 45, -7, 106), 'ferrugem', 0.8, dobra=0.4)
    cx((52, 5, 24), (0, -11, 184), 'ferro_escuro', 1); cx((44, 5, 16), (0, -12.4, 184), 'luz_l', 0.6)
    for q in (-11, 0, 11):
        cx((3, 3, 18), (q, -15, 184), 'ferro_escuro', 0.4)
    cx((62, 16, 3), (0, -18, 170), 'ch_esc', 0.6)
    for s in (-1, 1):
        cx((3, 14, 3), (s * 26, -16, 163), 'ferrugem', 0.4, (r(-36), 0, 0))
    cx((30, 1.6, 58), (0, -11.6, 100), 'tinta_vermelha', 0.8, dobra=1.2)   # o pano vermelho com a engrenagem
    with grupo((0, -13, 104), (r(90), 0, 0)):
        engrenagem(8, 1.9, 'toldo2', 8)
    for i in range(6):
        cx((4.6, 1.4, 7), (-12.5 + i * 5, -11.8, 68 - (i * 3) % 4), 'tinta_vermelha', 0.4)
    cx((36, 3, 3), (0, -12, 130), 'madeira_escura', 0.6)
    agua(114, 0, 26, 220, 92, 8, ('ch_fer', 'ch_fer', 'ch_esc', 'ch_fer', 'ch_lata'), 51, 2, 23)
    cx((112, 3, 5), (0, -20, 212), 'madeira_escura', 0.6)
    pneu(-34, 34, 230, 9, (r(8), 0, 0)); rocha(7, (28, 10, 226), 'pedra_escura', sem=3)
    tb(0.9, 0.7, 46, (44, 60, 248), 'metal', lados=5); an(3, 0.6, (44, 60, 262), 'metal', (r(90), 0, 0))
    with grupo((36, -24, 196), (r(24), 0, r(-16))):   # holofote
        tb(9, 6, 11, (0, 4, 0), 'ferro_escuro', (r(-90), 0, 0), 16); tb(8, 8, 1.4, (0, -2, 0), 'luz_l', (r(90), 0, 0), 16); an(8.6, 1, (0, -2, 0), 'ferro', (r(90), 0, 0))


@peca('muro_rombo')
def muro_rombo():
    """O mesmo muro, com uma chapa solta na base: dá para passar de quatro."""
    rnd = _muro_ferro(True)
    cx((86, 5, 62), (65, 6, 31), 'carvao', 1)
    for i in range(7):   # a borda rasgada do buraco
        x = 28 + i * 12.6; malha([(x - 6, -6, 64), (x + 6, -6, 64), (x + rnd.uniform(-4, 4), -9, 54 - (i * 5) % 8)], [(0, 1, 2)], 'ch_fer' if i % 2 else 'ferrugem', liso=False)
    for s, z in ((-1, 16), (-1, 40), (1, 30)):
        malha([(65 + s * 45, -6, z - 7), (65 + s * 45, -6, z + 7), (65 + s * 34, -9, z)], [(0, 1, 2)], 'ferrugem', liso=False)
    with grupo((124, -22, 27), (r(-24), r(17), r(12))):   # a chapa, pendurada num rebite só
        ondulada(44, 64, (0, 0, 0), 'ch_fer', 611, passo=6.4, amp=1.8, falha=9); cx((40, 1.6, 4), (0, -2.6, 22), 'ferrugem_clara', 0.4)
        for i in range(4):
            bl(1.3, (-15 + i * 10, -4, 22), 'ferro_escuro', seg=6)
    for i in range(3):   # marcas de quem já passou: pano rasgado, risco de giz, terra cavada
        cx((1.4, 0.8, 11), (8 + i * 4, -15.4, 78), 'toldo2', 0.2, (0, r(9), 0))
    cv([(33, -10, 58), (32, -13, 47), (35, -12, 38)], [2.4, 1.9, 0.4], 'pano_azul', 6)
    for i in range(16):
        rocha(rnd.uniform(3, 9), (14 + i * 7, -20 - (i * 7) % 17, 3), ('escoria', 'cinza', 'carvao', 'ferrugem')[i % 4], (1.4, 1, 0.55), i)
    for i in range(7):
        x = -208 + i * 32
        cv([(x, -22, 0), (x + 1, -34, 42), (x, -46, 80)], [6, 4.4, 0.4], 'madeira_escura' if i % 2 else 'casca_escura', 8)
    capim(((-230, 0), (150, 230)), -12, 16, rnd)


@peca('portao_forte')
def portao_forte():
    """O portão do Forte: duas torres de chapa rebitada, folhas de ferro com trilho atravessado e a engrenagem em cima."""
    rnd = random.Random(109)
    for s in (-1, 1):
        x = s * 170
        cx((98, 88, 256), (x, 0, 128), 'ch_esc', 2, dobra=1)
        for j in range(7):
            for i in range(2):
                cx((48, 4, 34.4), (x - 24.5 + i * 49, -44.4, 19 + j * 36), ('ch_fer', 'ch_fer', 'ch_esc', 'ch_fer', 'ch_zinco', 'ch_fer', 'ch_fer', 'ch_verm', 'ch_fer')[(j * 3 + i * 4 + s) % 9], 0.8, dobra=0.9)
                for q in range(6):
                    for t in (-1, 1):
                        bl(1.3, (x - 24.5 + i * 49 + t * 21.4, -47, 5.6 + j * 36 + q * 5.4), 'ferro_escuro', seg=6)
                    if q < 5:
                        bl(1.3, (x - 40.6 + i * 49 + q * 8, -47, 33 + j * 36), 'ferro_escuro', seg=6)
        for t in (-1, 1):
            cx((8, 8, 258), (x + t * 49, -42, 129), 'ferrugem', 0.9, dobra=0.5)
        # faixa vermelha com a engrenagem
        cx((52, 4, 4), (x, -50, 221), 'madeira_escura', 0.7)
        cx((44, 2, 96), (x, -49.4, 172), 'tinta_vermelha', 0.8, dobra=1.6); cx((44, 2.6, 4), (x, -49.8, 212), 'ocre', 0.4); cx((44, 2.6, 4), (x, -49.8, 134), 'ocre', 0.4)
        for i in range(7):
            cx((5.4, 1.6, 8 + (i * 3) % 5), (x - 18.6 + i * 6.2, -49.4, 121), 'tinta_vermelha', 0.6)
        with grupo((x, -52, 176), (r(90), 0, 0)):
            engrenagem(11, 2.6, 'toldo2', 9); bl(3.4, (0, 0, 0), 'toldo2', (1, 1, 0.4), 10)
        # janela de tiro acesa, guarda-corpo e telhado
        cx((64, 5, 21), (x, -46, 240), 'ferro_escuro', 1); cx((56, 5, 13), (x, -47.6, 240), 'luz_l', 0.6)
        for q in (-18, -6, 6, 18):
            cx((3, 3, 15), (x + q, -50.4, 240), 'ferro_escuro', 0.4)
        agua(124, x, 0, 266, 110, 7, ('ch_fer', 'ch_fer', 'ch_esc', 'ch_fer', 'ch_lata', 'ch_fer'), 60 + s, 2, 25)
        cx((122, 3, 5), (x, -55, 257), 'madeira_escura', 0.6)
        rocha(8, (x - 30, -18, 272), 'pedra_escura', sem=4); rocha(6, (x + 32, 22, 277), 'pedra', sem=5)
        lampiao(x - s * 40, -46, 92)
        for i in range(11):   # sacos de areia no pé
            a = i % 6; b2 = i // 6; bl(1, (x - 40 + a * 16 + b2 * 8, -56, 5 + b2 * 8), ('lona_e', 'lona_tenda')[i % 3 == 0], (10, 7, 5), 12)
    # folhas do portão
    for s in (-1, 1):
        for i in range(5):
            x = s * (11 + i * 23.4); cx((22.6, 8, 174 - (i * 7) % 5), (x, -9, 87), 'ch_esc' if i % 2 else 'ferro_escuro', 0.8, dobra=0.7)
            for z in range(9):
                bl(1.1, (x - 8, -13.6, 12 + z * 19), 'ferro', seg=6)
        for z in (34, 88, 142):
            cx((118, 5, 11), (s * 59, -15, z), 'ch_fer', 0.7, dobra=0.5); cx((118, 7, 3), (s * 59, -16, z + 5), 'ferrugem_clara', 0.6)
            for i in range(7):
                bl(1.7, (s * (9 + i * 16.6), -19.6, z - 1), 'metal', seg=8)
        cv([(s * 4, -20, 60), (s * 112, -20, 124)], [2.4, 2.4], 'ferrugem', 7)
        an(8, 2, (s * 17, -22, 96), 'ferro', (r(84), 0, 0)); tb(3.4, 3.4, 5, (s * 17, -20, 104), 'ferrugem', (r(90), 0, 0), 10)
        for z in (24, 88, 152):
            tb(4.6, 4.6, 17, (s * 117, -17, z), 'ferro', lados=12)
    cx((60, 6, 9), (0, -23, 76), 'madeira_escura', 0.9, dobra=0.5); corrente((-17, -26, 88), (17, -26, 88), 9, g=1.2, passo=4.4); cx((9, 5, 9), (0, -27, 77), 'ocre', 1.4); an(3, 1, (0, -27, 83), 'metal', (r(90), 0, 0))
    # verga, pontas de ferro e a engrenagem grande
    cx((250, 56, 32), (0, 0, 196), 'ch_fer', 1.6, dobra=1)
    for i in range(5):
        cx((48, 4, 28), (-98 + i * 49, -29, 196), ('ch_fer', 'ch_esc', 'ch_fer', 'ch_zinco', 'ch_fer')[i], 0.8, dobra=0.8)
        for q in range(5):
            for t in (-1, 1):
                bl(1.2, (-116 + i * 49 + q * 9, -31.6, 196 + t * 11), 'ferro_escuro', seg=6)
    for i in range(17):
        x = -112 + i * 14
        if abs(x) > 44:
            cv([(x, -10, 210), (x, -13, 224), (x, -16, 236)], [2, 1.7, 0.2], 'ferro', 6)
    arame(-116, -46, -4, 222, rnd, 6); arame(46, 116, -4, 222, rnd, 6)
    with grupo((0, -36, 226), (r(82), 0, 0)):
        engrenagem(33, 7, 'ferrugem', 14, 'ferrugem_clara'); an(33, 2, (0, 0, 6.4), 'ferrugem_clara')
        for k in range(4):
            cx((60, 6, 5), (0, 0, 0), 'ferrugem', 0.8, (0, 0, r(k * 45)))
        tb(10, 10, 12, (0, 0, 2), 'ferro_escuro', lados=18); bl(5, (0, 0, 8), 'metal', (1, 1, 0.5), 12)
        for k in range(8):
            bl(1.8, (math.cos(k * 0.785) * 33, math.sin(k * 0.785) * 33, 7), 'ferro_escuro', seg=8)
    for s in (-1, 1):
        cv([(s * 40, -34, 214), (s * 78, -36, 236), (s * 116, -42, 246)], [0.8] * 3, 'ferro_escuro', 5)
    # crânio na verga, marcas de roda no chão
    bl(6, (0, -48, 200), 'osso', (0.95, 0.8, 1), 14); cx((7, 5, 4), (0, -49, 194), 'osso', 1.4)
    for s in (-1, 1):
        bl(1.7, (s * 2.4, -52.6, 200), 'porta_escura', seg=8)
    pedrinhas((-120, 120), -62, -26, 12, rnd, ('escoria', 'cinza', 'ferrugem'))


# ---------- a rua de zinco ----------
def barraco(sem, andares, panos):
    """Barraco empilhado: cada andar mais torto, folha de zinco de todo lado, varandinha com roupa e luz na janela."""
    rnd = random.Random(sem); z = 0
    Z = ('ch_zinco', 'ch_zinco', 'ch_fer', 'ch_lata', 'ch_zinco', 'azul_m')
    for n, (xc, w, h, d, inc) in enumerate(andares):
        F = -d / 2
        with grupo((xc, n * 5, z), (0, r(inc), r(-inc * 0.7))):
            cx((w - 6, d - 4, h - 4), (0, 1, h / 2 - 2), 'ch_esc', 1)
            q = max(3, round(w / 24)); lw = w / q
            for i in range(q):   # parede: folha de zinco ou tábua
                x = -w / 2 + (i + 0.5) * lw; hh = h - rnd.uniform(0, 7)
                if (i + n + sem) % 5 == 3:
                    tabuas(x - lw / 2, x + lw / 2, F - 1, 0, hh, rnd, 7, ('madeira', 'casca', 'madeira_escura', 'galho'))
                else:
                    ondulada(lw + 2.4, hh, (x, F - 1 - (i % 2) * 1.4, hh / 2), Z[(i * 2 + n + sem) % 6], sem * 50 + n * 12 + i, (0, r(rnd.uniform(-1.4, 1.4)), 0), falha=5)
                for zz in (8, hh - 8):
                    bl(0.9, (x + rnd.uniform(-7, 7), F - 4, zz), 'ferro_escuro', seg=6)
            for s in (-1, 1):
                cx((5, 6, h), (s * w / 2, F, h / 2), 'madeira_escura', 0.8, dobra=0.5)
                for i in range(int(d // 22)):
                    ondulada(23, h - 5, (s * (w / 2 + 1), F + 12 + i * 21, h / 2), Z[(i + n) % 6], sem * 70 + n * 9 + i + (s > 0) * 30, (0, 0, r(90 * s)))
            # telhado torto de folhas, com peso em cima
            agua(w + 14, 0, -4, h + 5, d + 30, 7, ('ch_zinco', 'ch_fer', 'ch_zinco', 'ch_lata', 'ch_fer', 'zinco_e'), sem * 3 + n, 2, 24, 2.4)
            cx((w + 10, 3, 4), (0, F - 17, h - 3), 'madeira', 0.6, dobra=0.5)
            for i in range(3):
                x = rnd.uniform(-w / 2 + 8, w / 2 - 8); rocha(rnd.uniform(4, 7), (x, F + rnd.uniform(-6, 10), h + 7), ('pedra', 'pedra_escura')[i % 2], sem=i)
            if n == 0:
                px = -w * 0.2   # porta com pano no lugar da folha
                cx((40, 3, 80), (px, F - 4.4, 40), 'porta_escura', 0.4)
                for s in (-1, 1):
                    cx((5, 6, 84), (px + s * 21, F - 5, 42), 'madeira', 0.8, dobra=0.5)
                cx((54, 7, 6), (px, F - 6, 85), 'madeira_escura', 0.9, dobra=0.5)
                for i in range(7):
                    cv([(px - 15 + i * 5, F - 7, 81), (px - 14 + i * 5, F - 8, 50), (px - 16 + i * 5.4 + i * 0.4, F - 8 + (i % 2), 24 + (i * 5) % 7)], [2.8, 3, 3.2], panos[0] if i % 3 else panos[1], 7)
                cx((46, 14, 3), (px, F - 14, 1.6), 'madeira', 0.7, dobra=0.5)
            jx = w * (0.24 if n == 0 else (-0.2, 0.22)[(n + sem) % 2]); jz = h * 0.56; ac = (n + sem) % 2 == 0
            cx((38, 4, 30), (jx, F - 4.6, jz), 'madeira_escura', 0.9); cx((32, 4, 24), (jx, F - 5.8, jz), 'luz_l' if ac else 'vidro', 0.6)
            cx((2, 3, 24), (jx, F - 7.6, jz), 'madeira', 0.3); cx((32, 3, 2), (jx, F - 7.6, jz + 3), 'madeira', 0.3)
            cx((11, 1.4, 21), (jx - 10, F - 7, jz), panos[2], 1.4, dobra=1)
            if not ac:
                cx((1.6, 1, 14), (jx + 9, F - 8, jz), 'vidro_raio2', 0.3, (0, r(24), 0))
            cx((40, 9, 3), (jx, F - 7, jz - 16.4), 'madeira', 0.7)
            for i in range(2):   # plantas em lata
                x = jx + 4 + i * 11; tb(3, 3, 6, (x, F - 9, jz - 12), ('ch_verm', 'azul_c')[i], lados=10)
                for k in range(6):
                    cv([(x, F - 9, jz - 9), (x + (k - 2.5) * 1.6, F - 10, jz - 3), (x + (k - 2.5) * 3, F - 11, jz - 4 + k % 2 * 3)], [0.9, 1, 0.2], ('folha_palmeira', 'folha_escura')[k % 2], 4)
            if n:   # varandinha com guarda-corpo de sobra e o varal
                vw = w * 0.72
                for i in range(int(vw // 7)):
                    cx((6.6, 26 + rnd.uniform(-2, 2), 3), (-vw / 2 + 3.5 + i * 7, F - 15, 2), rnd.choice(MAD), 0.6)
                cx((vw, 3, 5), (0, F - 27, 0), 'madeira_escura', 0.7)
                for i in range(int(vw // 11) + 1):
                    if i != 3:
                        cx((2, 2, 22), (-vw / 2 + i * 11, F - 26, 13), 'madeira', 0.4, (0, r(rnd.uniform(-4, 4)), 0))
                cv([(-vw / 2 - 2, F - 27, 23), (0, F - 27, 24), (vw / 2 + 2, F - 27, 22.4)], [1.5] * 3, 'galho', 7)
                zv = h * 0.86; fio = [(-w * 0.44 + i * w * 0.088, F - 28, zv - math.sin(i / 10 * math.pi) * 5) for i in range(11)]
                cv(fio, [0.6] * 11, 'corda', 4)
                for s in (-1, 1):
                    cv([(s * w * 0.44, F - 27, 0), (s * w * 0.44, F - 28, zv + 3)], [1.4, 1.2], 'galho', 6)
                for i in range(5):
                    p = fio[1 + i * 2]; roupa(p[0], p[1], p[2], (13, 9, 16, 10, 12)[(i + sem) % 5], (22, 27, 17, 24, 19)[(i * 2 + n) % 5], ('toldo', 'roupa_b', 'roupa_z', 'ocre', 'verde_v')[(i + sem + n) % 5], i)
        z += h + 5
    return z


@peca('barraco1')
def barraco1():
    z = barraco(4, [(-4, 236, 116, 104, 0), (-18, 180, 96, 92, -1.6), (2, 122, 80, 78, 2)], ('azul_c', 'roupa_z', 'toldo')); rnd = random.Random(4)
    tambor(-8, 8, z + 4, 38, 26, 'azul_m', 'azul_c'); cv([(18, 0, z + 14), (38, -12, z + 8), (42, -30, z - 20)], [2, 2, 2], 'zinco', 7)
    tb(5, 5, 60, (46, 0, z + 30), 'ch_fer', lados=12); tb(8.4, 1.6, 7, (46, 0, z + 64), 'ferrugem', lados=12)
    tb(0.9, 0.7, 50, (-44, 10, z + 24), 'metal', lados=5)
    for i, w in enumerate((26, 20, 14)):
        tb(0.6, 0.6, w, (-44, 10, z + 46 - i * 6), 'metal', (0, r(90), 0), 5)
    escada_mao(134, -54, -46, 0, 126, 24, 'galho', 'madeira')
    cv([(-120, -40, 118), (-80, -70, 104), (0, -76, 98), (60, -72, 106), (120, -40, 116)], [0.6] * 5, 'ferro_escuro', 4)
    pote(-112, -66, 16, 7); pneu(100, -70, 5, 12); pneu(101, -69, 13, 11); caixote(22, -70, 0, 20, 8); capim(((-118, -90), (10, 110)), -54, 20, rnd)


@peca('barraco2')
def barraco2():
    z = barraco(9, [(0, 256, 110, 96, 0), (19, 154, 88, 86, 1.8)], ('toldo', 'pimenta', 'ocre')); rnd = random.Random(9)
    # o puxado de lona amarela da frente
    pano(-122, 2, -112, -44, 97, 6, ['tinta_am', 'tinta_am', 'toldo2'], 8.6, 16)
    for i in range(14):
        cx((8, 1.3, 7 + i % 3 * 2), (-118 + i * 8.9, -112, 77 - i % 3), 'tinta_am' if i % 3 != 2 else 'toldo2', 1)
    cx((17, 13, 0.8), (-34, -86, 87), 'azul_c', 0.3, (r(13), 0, r(12)))
    for s in (-1, 1):
        cv([(-60 + s * 58, -110, 0), (-60 + s * 57, -110, 40), (-60 + s * 58, -110, 82)], [2.4, 2.2, 1.9], 'galho', 8)
    # banca de conserto embaixo da lona: mesa, bacia, ferramentas, banquinho
    cx((46, 17, 3), (-92, -84, 24), 'madeira', 0.7, dobra=0.4)
    for x in (-112, -72):
        cx((3.4, 14, 23), (x, -84, 11.6), 'madeira_escura', 0.6)
    tb(8, 10, 5, (-100, -84, 28), 'zinco', lados=16); tb(9, 9, 0.6, (-100, -84, 30), 'azul_c', lados=16); caixote(-80, -84, 25.4, 9, 12); tb(7, 7, 2, (-34, -98, 15), 'madeira', lados=14)
    for k in range(3):
        cv([(-34, -98, 14), (-34 + math.cos(k * 2.1) * 6, -98 + math.sin(k * 2.1) * 6, 0)], [1, 1], 'madeira_escura', 5)
    rocha(14, (92, -80, 9), 'pedra', (1, 1, 0.8), 2); tambor(118, -64, 0, 30, 11, 'ch_verm', 'tinta_vermelha'); pote(56, -66, 15, 6)
    tb(5, 5, 44, (-20, 10, z + 20), 'ch_fer', lados=12); tb(8.4, 1.6, 7, (-20, 10, z + 46), 'ferrugem', lados=12)
    an(15, 1.2, (66, 14, z + 22), 'zinco', (r(62), 0, r(20))); bl(14, (66, 15, z + 22), 'zinco', (1, 0.3, 1), 18); tb(1, 1, 20, (66, 18, z + 9), 'ferro_escuro', lados=6)
    for i in range(5):   # telha solta e pneus no puxado de baixo
        rocha(5, (-112 + i * 8, -22 + (i * 7) % 9, 123), 'pedra_escura', sem=i)
    pneu(-92, -14, 124, 10, (r(7), 0, 0)); capim(((-126, -110), (30, 126)), -50, 22, rnd)


@peca('barraco3')
def barraco3():
    z = barraco(17, [(-3, 212, 112, 100, 0), (13, 172, 92, 74, -1.4)], ('ocre', 'tinta_am', 'toldo')); rnd = random.Random(17)
    # quatro tambores de água na lateral, com tábua e caneca
    for k in range(4):
        tambor(118 + (k % 2) * 3, -56 + k * 11, 0, 40 + (k % 2) * 3, 14, ('ch_fer', 'azul_m')[k % 2], ('ferrugem_clara', 'azul_c')[k % 2])
    tb(12.6, 12.6, 0.8, (118, -56, 40.6), 'azul_c', lados=20); cx((9, 1.4, 0.7), (116, -58, 41.4), 'vidro_raio2', 0.2); cv([(108, -62, 41), (112, -58, 45), (120, -54, 46)], [1, 1, 1], 'galho', 6)
    cv([(96, -34, 104), (108, -44, 96), (113, -50, 60), (115, -54, 44)], [2.2] * 4, 'zinco', 7)
    tb(5, 5, 48, (60, 10, z + 22), 'ch_fer', lados=12); tb(8.4, 1.6, 7, (60, 10, z + 50), 'ferrugem', lados=12); an(5.6, 0.9, (60, 10, z + 30), 'ferro_escuro')
    cx((44, 30, 2), (-30, 6, z + 13), 'zinco', 0.6, (r(24), 0, r(-6)))
    for i in range(4):
        for j in range(3):
            y = -9.4 + j * 9.4; cx((9.4, 8.3, 1), (-30 + (-15.6 + i * 10.4), 6 + y * 0.91 + (i - 1.5) * -1.1, z + 14.6 + y * 0.41), 'painel', 0.3, (r(24), 0, r(-6)))
    saco(-92, -62, 0, 11, 'pano'); saco(-78, -68, 0, 9, 'lona_tenda'); caixote(14, -64, 0, 19, -9); pote(36, -62, 13, 5.4); capim(((-104, -60), (4, 100)), -52, 22, rnd)


if __name__ == '__main__':
    N.main()
