"""Rahal: as outras 13 peças do Verde, nas duas versões (as três primeiras e o jeito de montar estão em fazer_nitido5.py).

    LINHAS=1 python3 fazer_nitido6.py pilha_toras --amostras=11      # só uma, a pequena e a nítida
"""
import math
import random

import fazer_nitido5 as P
from fazer_nitido5 import (LETRA, RAIZ, _n, an, arco, bl, caixote, casa_folha, cipo, cv, cx, engrenagem, entrada, folhas, fs, grupo, letras, malha, monte, peca,  # noqa: F401
                           pote, predio_engolido, r, racha, rocha, suave, tabuas, tb, tijolos, tora, tufo)

LETRA['H'] = '10001 10001 10001 11111 10001 10001 10001'
fs.COR.update({'azinh': '#6a9a80', 'latao_c': '#e6c070', 'latao_e': '#94703a', 'veludo_e': '#64262a', 'veludo_c': '#b04a44', 'hotel_a': '#2c4a62', 'lencol': '#e4dcc4', 'mala_a': '#8a5a34', 'mala_b': '#5a6a4a', 'mala_c': '#7a3e34',
               'lodo': '#4a4632', 'lodo_c': '#6a6244', 'pant_e': '#3c5a30', 'pant': '#54783a', 'pant_c': '#769448', 'nenufar': '#7aa84a', 'sapo': '#8ab04a', 'capim_s': '#b4a860', 'broto': '#a4cc5c', 'sal_t': '#f0ece0', 'pena': '#4a86b4', 'corda_n': '#d0bc84', 'brasao': '#d8b05a'})
fs.MANCHAS.update({'latao_m': (0.05, [(0.0, 'azinh'), (0.34, 'latao_e'), (0.42, 'latao')]), 'hotel_m': (0.06, [(0.0, 'letreiro'), (0.4, 'hotel_a')]), 'pedra_m': (0.06, [(0.0, 'musgo_v'), (0.33, 'pedra_le'), (0.46, 'pedra_l')])})
fs.refaz_paleta()
VERDES = ('mata', 'mata_clara', 'mata_escura', 'mata', 'mata_funda')


def samambaia(x, y, q, rnd, n=9):
    for k in range(n):
        b = k / n * 6.283 + rnd.uniform(-0.2, 0.2); c = q * rnd.uniform(0.8, 1.15)
        cv([(x, y, 2), (x + math.cos(b) * c * 0.6, y + math.sin(b) * c * 0.4, c * 0.8), (x + math.cos(b) * c * 1.2, y + math.sin(b) * c * 0.8, c * 0.45)], [1.2, 3, 0.3], VERDES[k % 3], 4)


def manometro(x, y, z, q, gira=30):
    tb(q, q, q * 0.5, (x, y, z), 'latao', (r(90), 0, 0), 22); tb(q * 0.82, q * 0.82, 0.8, (x, y - q * 0.28, z), 'creme', (r(90), 0, 0), 22); an(q * 0.92, q * 0.1, (x, y - q * 0.28, z), 'latao_e', (r(90), 0, 0))
    for k in range(7):
        a = r(-30 + k * 40); cx((q * 0.08, 0.8, q * 0.22), (x + math.cos(a) * q * 0.62, y - q * 0.28 - 0.5, z + math.sin(a) * q * 0.62), 'carvao', 0.1, (0, r(90) - a, 0))
    cx((q * 0.1, 0.9, q * 0.7), (x + math.sin(r(gira)) * q * 0.28, y - q * 0.28 - 0.8, z + math.cos(r(gira)) * q * 0.28), 'verm_v', 0.1, (0, r(gira), 0)); bl(q * 0.12, (x, y - q * 0.28 - 1, z), 'carvao', seg=8)


def volante(x, y, z, q, m='verm_v', gira=0, raios=5):
    """Roda de abrir e fechar, virada para a frente."""
    with grupo((x, y, z), (r(90), 0, 0)):
        an(q, q * 0.13, (0, 0, 0), m); tb(q * 0.22, q * 0.22, q * 0.3, (0, 0, 0), 'ferro_v', lados=14)
        for k in range(raios):
            a = r(gira + k * 360 / raios); cv([(math.cos(a) * q * 0.15, math.sin(a) * q * 0.15, 0), (math.cos(a) * q * 0.55, math.sin(a) * q * 0.55, 1), (math.cos(a) * q, math.sin(a) * q, 0)], [q * 0.1, q * 0.07, q * 0.09], m, 7)


def cano(pts, q, m='latao_m', juntas=()):
    cv(*suave(pts, [q] * len(pts), 4), m, 16)
    for (x, y, z), rot in juntas:
        tb(q * 1.3, q * 1.3, q * 0.5, (x, y, z), 'latao_e', rot, 18)
        for k in range(8):
            a = k * 0.785; v = P.Vector((math.cos(a) * q * 1.18, math.sin(a) * q * 1.18, q * 0.3)); v.rotate(P.N.Euler(rot)); bl(1.3, (x + v.x, y + v.y, z + v.z), 'latao_c', seg=6)


def frasco(x, y, z, h, q, m, tipo, rnd):
    if tipo == 0:
        tb(q, q, h, (x, y, z + h / 2), m, lados=14); tb(q, q * 0.4, h * 0.18, (x, y, z + h * 1.09), m, lados=14); tb(q * 0.38, q * 0.38, h * 0.2, (x, y, z + h * 1.26), m, lados=10); tb(q * 0.45, q * 0.45, 2.4, (x, y, z + h * 1.4), 'tabua', lados=8)
    elif tipo == 1:   # redondo
        bl(q * 1.15, (x, y, z + q * 1.05), m, (1, 1, 1), 16); tb(q * 0.36, q * 0.3, h * 0.5, (x, y, z + q * 2.2), m, lados=10); tb(q * 0.42, q * 0.42, 2.4, (x, y, z + q * 2.2 + h * 0.28), 'tabua', lados=8)
    elif tipo == 2:   # pote de louça com tampa
        tb(q * 0.9, q * 1.1, h * 0.75, (x, y, z + h * 0.38), 'creme', lados=16); tb(q * 1.15, q * 0.8, h * 0.18, (x, y, z + h * 0.84), 'creme_s', lados=16); bl(q * 0.28, (x, y, z + h), m, seg=8); an(q * 1.02, 0.6, (x, y, z + h * 0.62), m)
    else:             # quadrado
        cx((q * 1.7, q * 1.5, h), (x, y, z + h / 2), m, 1); tb(q * 0.4, q * 0.4, h * 0.25, (x, y, z + h * 1.1), m, lados=10); tb(q * 0.5, q * 0.5, 2, (x, y, z + h * 1.25), 'tabua_e', lados=8)
    if tipo in (0, 3):
        cx((q * 1.3, 0.8, h * 0.4), (x, y - q * (1.0 if tipo == 0 else 0.78), z + h * 0.45), 'creme', 0.2); cx((q * 0.8, 0.8, 0.9), (x, y - q * (1.0 if tipo == 0 else 0.78) - 0.3, z + h * 0.5), 'carvao', 0.1)


# ---------- os outros dois prédios da Cidade engolida ----------
@peca('predio_hotel')
def predio_hotel():
    """O hotel: letreiro em pé, toldo de veludo com postes de latão, tapete, malas largadas e lençóis amarrados numa janela."""
    predio_engolido(((1, 1), (2, 1), (1, 2)), (-52, 52))
    rnd = random.Random(601); F = -75
    entrada(0, 66, 104, rnd)
    # janelas do térreo, em arco, com cortina
    for s, x in ((-1, -82), (1, 80)):
        arco(56, 84, 8, (x, F - 1, 18), 'ruina'); arco(44, 74, 9, (x, F - 1.8, 23), 'porta_escura'); cx((62, 11, 5), (x, F - 4, 18), 'ruina', 1, dobra=0.5)
        for q in (-1, 1):
            cv([(x + q * 18, F - 6.6, 82), (x + q * 19, F - 7, 58), (x + q * 13, F - 7, 46), (x + q * 19, F - 7, 26)], [3.4, 5.5, 3, 5], 'veludo', 8); cv([(x + q * 12, F - 6.8, 86), (x + q * 14, F - 7, 62), (x + q * 13, F - 7.6, 46)], [3, 4, 2.4], 'veludo_c', 7)
            an(3.4, 0.9, (x + q * 14, F - 8, 46), 'latao', (r(70), 0, 0))
        cx((2.4, 3, 74), (x, F - 7.4, 58), 'tabua', 0.4); cx((44, 3, 2.4), (x, F - 7.4, 62), 'tabua', 0.4)
        for q in range(4):
            c = rnd.choice((-1, 1)); u = x + rnd.uniform(-14, 14); z = 60 if c < 0 else 26; malha([(u - 6, F - 6.4, z), (u + 6, F - 6.4, z), (u + rnd.uniform(-5, 5), F - 6.4, z + c * -1 * -rnd.uniform(8, 16))], [(0, 1, 2), (2, 1, 0)], 'vidro_raio', liso=False)
    # o toldo
    n = 14; larg = 138
    for k in range(n):
        x = -larg / 2 + (k + 0.5) * larg / n; m = 'veludo' if k % 2 else 'creme'; L = 56 if k not in (9, 10) else 38 + k
        cx((larg / n + 0.2, L, 2), (x, F - 4 - L * 0.44, 128 - L * 0.21 - 1.2 * math.sin(k * 1.1)), m, 0.4, (r(24), 0, 0), 0.8)
        if L == 56:
            cx((larg / n + 0.2, 1.6, 10), (x, F - 55, 100), m, 0.5); bl(larg / n / 2, (x, F - 55, 95), m, (1, 0.16, 0.6), 12); bl(1.2, (x, F - 56.4, 90), 'latao', seg=6)
    cx((larg + 4, 4, 3), (0, F - 54, 105), 'latao', 0.8)
    for s in (-1, 1):
        x = s * 64; tb(6, 5, 5, (x, F - 54, 2.5), 'latao_e', lados=14); tb(2.3, 2.1, 104, (x, F - 54, 53), 'latao_m', lados=12); an(3, 1, (x, F - 54, 40), 'latao_c'); an(3, 1, (x, F - 54, 96), 'latao_c')
        cv([(x + math.sin(t * 1.5) * 3.4, F - 54 + math.cos(t * 1.5) * 3.4, t * 7) for t in range(11)], [1] * 11, 'mata_escura', 5); folhas([(x + math.sin(t * 1.5) * 3.4, F - 56, t * 7, 5, 0.9) for t in range(0, 11, 2)], 500, 5, 5 + s, miolo=False)
    # tapete vermelho, puído, que desce os degraus
    for y, L, z in ((F - 46, 26, 1.4), (F - 29, 8, 5.8), (F - 22, 8, 10.2), (F - 14, 8, 14.6)):
        cx((40, L, 1.6), (0, y, z), 'veludo', 0.4, dobra=0.6)
        for s in (-1, 1):
            cx((2.6, L, 1.8), (s * 17, y, z + 0.3), 'latao', 0.3)
    for y, z in ((F - 33.4, 3.4), (F - 26, 8), (F - 19, 12.4)):
        cx((40, 1.4, 5), (0, y, z), 'veludo_e', 0.3); cx((42, 1.6, 1), (0, y - 0.4, z - 2), 'latao', 0.3)
    # letreiro em pé, com a última letra pendurada
    x = 112
    for z in (170, 262):
        cx((5, 20, 5), (x, F - 9, z), 'ferro_v', 0.6)
    with grupo((x, F - 20, 216), (0, r(3), 0)):
        cx((32, 9, 134), (0, 0, 0), 'hotel_m', 2, dobra=0.5); cx((35, 7, 138), (0, 2, 0), 'latao_m', 2)
        for k, c in enumerate('HOTE'):
            letras(c, 0, -5.2, 52 - k * 25, 2.9, 'luz_q' if k == 1 else 'creme')
        with grupo((3, -5.6, -47), (0, r(28), 0)):
            letras('L', 0, 0, 0, 2.9, 'creme')
        for k in range(16):
            for s in (-1, 1):
                bl(1.5, (s * 14.6, -4.6, -62 + k * 8.2), 'luz_q' if (k * 3 + s) % 7 == 0 else 'creme_s', seg=6)
        with grupo((0, 0, 74)):   # a coroa
            malha([(-15, -4, 0), (15, -4, 0), (18, -4, 17), (8, -4, 8), (0, -4, 21), (-8, -4, 8), (-18, -4, 17)], [(0, 1, 2, 3, 4, 5, 6)], 'latao', liso=False)
            for a, b in ((-18, 18), (0, 22), (18, 18)):
                bl(2.4, (a, -4, b), 'latao_c', seg=8)
    # lençóis amarrados, de uma janela do alto até o meio da parede
    p = [(-37, F - 15, 228), (-36, F - 17, 214), (-38, F - 15, 190), (-35, F - 15, 166), (-38, F - 15, 141)]
    cv(*suave(p, [2.6, 3.4, 2.9, 3.4, 4.2], 6), 'creme_s', 9)
    for a, b, c, g in ((-36, F - 18, 212, 1), (-38, F - 16, 189, -1), (-35, F - 16, 165, 1)):
        bl(4.2, (a, b, c), 'creme', (1.1, 1, 0.9), 10); cv([(a, b - 2, c), (a + g * 4, b - 3, c - 3), (a + g * 6, b - 3, c - 10)], [1.8, 2.6, 1.4], 'creme', 6)
    # malas largadas e os vasos
    for x, y, w, h, gi, m, z in ((66, F - 28, 38, 25, -6, 'mala_a', 0), (68, F - 27, 30, 17, 5, 'mala_c', 25), (98, F - 25, 22, 32, 8, 'mala_b', 0)):
        with grupo((x, y, z), (0, 0, r(gi))):
            cx((w, 13, h), (0, 0, h / 2), m, 2.4, dobra=0.4)
            for s in (-1, 1):
                cx((3, 13.8, h + 0.6), (s * w * 0.3, 0, h / 2), 'tora_e', 0.5); cx((4, 1, 4), (s * w * 0.3, -7.4, h * 0.6), 'latao', 0.4)
                for q in (2.6, h - 2.6):
                    cx((5, 14, 5), (s * (w / 2 - 2), 0, q), 'latao_e', 0.8)
            cv([(-5, -1, h), (-4, -1, h + 5), (4, -1, h + 5), (5, -1, h)], [1.2] * 4, 'tora_e', 6); cx((8, 0.8, 5), (w * 0.05, -7, h * 0.35), 'creme', 0.2, (0, r(8), 0))
    for s in (-1, 1):
        x, y = s * 49, F - 42
        tb(9, 13, 20, (x, y, 10), 'barro_v', lados=20); an(13, 1.8, (x, y, 20), 'barro_v'); an(11.6, 0.8, (x, y, 12), 'creme'); tb(11.6, 11.6, 1, (x, y, 20), 'lodo', lados=18)
        for k in range(13):
            a = k / 13 * 6.283; q = rnd.uniform(13, 20); cv([(x, y, 20), (x + math.cos(a) * q * 0.5, y + math.sin(a) * q * 0.4, 20 + q * 1.5), (x + math.cos(a) * q, y + math.sin(a) * q * 0.7, 20 + q * 1.1)], [1.1, 3, 0.3], VERDES[k % 3], 4)
    for a in ((-116, 286, 3, 3), (-34, 316, 4, 3)):
        tijolos(*a, -54, rnd, lim=(-126, -14))
    racha(-80, 334, -54, rnd, 'ruina_escura', 8); cx((122, 84, 5), (-70, 6, 339), 'ruina_m', 1.4, (0, r(4), 0), 0.8)
    copas = [(-120 + k * 14, -58, 340 + math.sin(k) * 2, 14 - abs(k - 2), 0.7) for k in range(5)] + [(-118 + math.sin(k) * 4, -59, 334 - k * 11, 13 - k, 0.8) for k in range(5)] + [(124 - k * 7, F - 20, 288 - k * 5, 8, 0.8) for k in range(3)] + [(x, F - 20, 6, rnd.uniform(9, 14), 0.8) for x in (-124, -110, -96, 118, 130)]
    folhas(copas, 560, 6.4, 13)
    for x, y in ((-78, F - 36), (34, F - 60), (-30, F - 60), (124, F - 34), (84, F - 44)):
        tufo(x, y, 13, 9, rnd)


@peca('predio_bomba')
def predio_bomba():
    """A casa da bomba: cano grosso de latão que entra na parede, válvula vermelha, relógios de pressão e a poça que não seca."""
    predio_engolido(((3, 2),), (-82, 22))
    rnd = random.Random(602); F = -75
    entrada(-30, 72, 96, rnd)
    # placa com a gota
    with grupo((-30, F - 10, 137), (0, r(2.5), 0)):
        cx((112, 6, 40), (0, 0, 0), 'hotel_m', 2, dobra=0.5); an(1, 0.1, (0, 0, 0), 'latao')
        for z in (-19, 19):
            cx((114, 8, 3), (0, 0, z), 'latao_m', 0.6)
        for s in (-1, 1):
            cx((3, 8, 40), (s * 56, 0, 0), 'latao_m', 0.6)
            for z in (-14, 14):
                bl(1.7, (s * 50, -4, z), 'latao_c', seg=8)
        malha([(-math.sin(a) * 10.5 * (1 - max(0, math.cos(a)) ** 1.4 * 0.75), -3.8, -4 + math.cos(a) * 10 + max(0, math.cos(a)) ** 3 * 8) for a in [k / 32 * 6.283185 for k in range(32)]], [tuple(range(32))], 'agua_viva', liso=False)
        cv([(-5, -4.6, -6), (-4, -4.6, -10), (0, -4.6, -11.6)], [0.9, 1.2, 0.8], 'sal_t', 5)
        for s in (-1, 1):    # ondinhas dos dois lados
            for z in (-7, 0, 7):
                cv([(s * (17 + t * 3.2), -4, z + math.sin(t * 1.6) * 1.8) for t in range(9)], [1.2] * 9, 'creme', 5)
    # vitrô da oficina: as engrenagens paradas lá dentro
    x = 62
    arco(66, 92, 8, (x, F - 1, 14), 'ruina_escura'); arco(56, 84, 9, (x, F - 1.8, 18), 'porta_escura')
    for a, b, R, g, d, m in ((-8, 52, 17, 3.4, 13, 'latao_m'), (15, 76, 9, 2.4, 10, 'ferro_vc'), (13, 31, 7, 2.2, 9, 'ferrugem')):
        with grupo((x + a, F - 7, b), (r(90), 0, 0)):
            engrenagem(R, g, m, d); tb(R * 0.3, R * 0.3, 3, (0, 0, 0), m, lados=14)
            for k in range(4):
                cx((R * 1.9, 2.6, 2.4), (0, 0, 0), m, 0.4, (0, 0, r(k * 45)))
    for u in (-14, 0, 14):
        cx((1.8, 3, 82), (x + u, F - 11.5, 58), 'ferro_v', 0.3)
    for z in (40, 66):
        cx((56, 3, 1.8), (x, F - 11.5, z), 'ferro_v', 0.3)
    cx((74, 12, 5), (x, F - 4, 15), 'ruina', 1, dobra=0.5)
    # o cano grosso: sobe do chão, dobra e entra na parede por cima do vitrô
    cano([(150, F - 24, 0), (150, F - 24, 60), (150, F - 24, 112), (142, F - 23, 134), (118, F - 20, 143), (92, F - 14, 142), (74, F + 2, 140)], 14, 'latao_m', (((150, F - 24, 18), (0, 0, 0)), ((150, F - 24, 96), (0, 0, 0)), ((108, F - 18, 143), (0, r(90), 0))))
    tb(24, 26, 8, (150, F - 24, 4), 'ruina_escura', lados=20)
    volante(150, F - 48, 58, 21, 'verm_v', 12); tb(4, 4, 18, (150, F - 40, 58), 'ferro_v', (r(90), 0, 0), 12); tb(18, 18, 26, (150, F - 24, 58), 'latao_e', lados=20)
    manometro(122, F - 36, 143, 9.5, 48); manometro(104, F - 34, 122, 7.4, -60); cv([(104, F - 24, 122), (106, F - 20, 138)], [1.8, 1.8], 'latao_e', 7)
    cano([(136, F - 18, 30), (120, F - 12, 30), (110, F - 8, 30), (108, F + 2, 30)], 4.6, 'latao')
    # um fio d'água que ainda escapa, e a poça
    v = []; na = 40
    for k in range(na):
        a = k / na * 6.283; b = 1 + 0.1 * math.sin(a * 3 + 1) + 0.06 * math.sin(a * 5); v.append((math.cos(a) * b, math.sin(a) * b, 0))
    for q, m, z in ((44, 'lodo', 0.5), (40, 'agua_viva', 1), (24, 'azulejo_c', 1.4)):
        malha([(a * q + (4 if q == 24 else 0), b * q * 0.62, z) for a, b, c in v], [tuple(range(na))], m, (158, F - 42, 0), liso=False)
    cv(*suave([(158, F - 36, 21), (162, F - 42, 16), (164, F - 45, 2)], [1.6, 1.4, 1.8], 5), 'espuma', 6); an(7, 0.7, (164, F - 45, 2), 'espuma', (0, 0, 0), (1, 0.6, 1)); an(13, 0.5, (164, F - 45, 2), 'espuma', (0, 0, 0), (1, 0.6, 1))
    # no alto: a caixa d'água de tijolo com cinta de ferro
    tb(43, 43, 46, (-72, -8, 362), 'latao_m', lados=36); tb(47, 47, 4, (-72, -8, 341), 'ferro_v', lados=36)
    for z in (350, 366, 382):
        an(43.4, 1.6, (-72, -8, z), 'ferro_v')
    tb(46, 6, 15, (-72, -8, 392), 'ferrugem', lados=30); bl(4, (-72, -8, 401), 'latao', seg=10)
    for k in range(11):
        a = 3.3 + k * 0.28; cx((1.4, 2, 45), (-72 + math.cos(a) * 43, -8 + math.sin(a) * 43, 362), 'latao_e', 0.3, (0, 0, a + 1.57))
    cano([(-30, -46, 352), (-16, -58, 350), (-8, -70, 338), (-8, F - 6, 300), (-8, F - 6, 270)], 5, 'latao_m')
    for a in ((-116, 290, 3, 3), (-44, 300, 3, 3)):
        tijolos(*a, -54, rnd, lim=(-126, -14))
    copas = [(-120 + math.sin(k) * 4, -59, 336 - k * 11, 13 - k, 0.8) for k in range(5)] + [(-112 + k * 9, F - 14, 118 - k * 3, 9, 0.8) for k in range(4)] + [(150 + math.sin(k) * 9, F - 38, 130 - k * 9, 7, 0.8) for k in range(3)] + [(x, F - 20, 6, rnd.uniform(9, 14), 0.8) for x in (-124, -110, -96, 34, 92, 108)]
    folhas(copas, 560, 6.4, 14)
    caixote(-94, F - 28, 0, 20, 12); cv([(-84, F - 42, 1.4), (-66, F - 46, 1.4)], [1.6, 1.6], 'ferro_vc', 7); an(3.4, 1.3, (-63, F - 46, 1.6), 'ferro_vc'); an(3, 1.2, (-87, F - 41, 1.6), 'ferro_vc')
    for x, y in ((-70, F - 36), (18, F - 46), (90, F - 40), (190, F - 20), (120, F - 60), (-120, F - 34)):
        tufo(x, y, 13, 9, rnd)


# ---------- os da Folha ----------
@peca('escada_corda')
def escada_corda():
    """A escada que desce: duas cordas torcidas, degraus amarrados, folhas presas. O alto encosta no guarda-corpo da casa da Trepadeira."""
    rnd = random.Random(603); H = 432
    X = lambda z: math.sin(z / 62) * 3.4; Y = lambda z: -(H - z) * 0.03
    for s in (-1, 1):
        cv([(X(z) + s * 19, Y(z), z) for z in range(6, H + 1, 9)], [2.3] * len(range(6, H + 1, 9)), 'corda_v', 8)
        for f in (0, 3.14):   # a torcida da corda
            cv([(X(z) + s * 19 + math.sin(z * 0.5 + f) * 1.5, Y(z) + math.cos(z * 0.5 + f) * 1.5, z) for z in range(6, H + 1, 2)], [1.3] * len(range(6, H + 1, 2)), 'corda_n' if f else 'corda_v', 5)
        for k in range(5):    # a ponta desfiada
            cv([(X(6) + s * 19, Y(6), 10), (X(6) + s * 19 + rnd.uniform(-5, 5), Y(6) - 2, 0.6)], [1, 0.3], 'corda_n', 4)
        with grupo((X(H) + s * 19, Y(H), H - 1)):
            an(5, 1.9, (0, 0, 4), 'corda_n', (r(90), 0, 0)); bl(3.8, (0, -1, -3), 'corda_n', (1, 1, 0.9), 10)
    cv([(-31, 0, H + 6), (0, -0.5, H + 7), (31, 0, H + 6)], [3.2, 3.6, 3], 'casca_a', 9)
    n = 19
    for k in range(n):
        z = 18 + k * 22; t = r(rnd.uniform(-4, 4)); m = ('tabua', 'casca_c', 'tora')[k % 3]
        with grupo((X(z), Y(z), z), (0, t, 0)):
            cv([(-26, 0, 0), (-8, -0.6, 0.6), (9, 0, -0.4), (26, 0, 0.3)], [2.9, 3.4, 3.2, 2.8], m, 9)
            for s in (-1, 1):
                tb(2.7, 2.7, 0.8, (s * 26.3, 0, 0), 'tora_c', (0, r(90), 0), 10)
                for q in (-2.2, 0, 2.2):
                    an(3.6, 0.9, (s * 19 + q, 0, 0), 'corda_n', (0, r(90), 0))
    folhas([(X(z) + s * 19, Y(z) - 1, z, rnd.uniform(5, 9), 0.9) for z, s in ((60, 1), (120, -1), (128, -1), (205, 1), (214, 1), (290, -1), (350, 1), (358, 1), (410, -1))], 420, 7, 4, miolo=False)
    for z, s in ((124, -1), (210, 1), (354, 1)):
        bl(2.2, (X(z) + s * 21, Y(z) - 6, z + 3), 'flor', (1, 0.7, 1), 8)
    for x, y in ((-30, -8), (26, -4), (8, -16)):
        tufo(x, y, 15, 8, rnd)


@peca('pedra_troca')
def pedra_troca():
    """Onde se deixa uma coisa e se acha outra: pedra chata gasta, esteira de folha, cuia com sal, flor, pena e um bichinho de madeira."""
    rnd = random.Random(604)
    for k in range(9):
        a = k / 9 * 6.283; rocha(rnd.uniform(15, 24), (math.cos(a) * 58, math.sin(a) * 24, 7), 'pedra_m', (1.5, 1, 0.9), k)
    na = 30; f = [rnd.uniform(0, 6) for _ in range(3)]
    R = lambda a: 1 + 0.05 * math.sin(a * 3 + f[0]) + 0.035 * math.sin(a * 7 + f[1])
    v = [(math.cos(k / na * 6.283) * 80 * R(k / na * 6.283) * c, math.sin(k / na * 6.283) * 40 * R(k / na * 6.283) * c, z) for c, z in ((0.9, 18), (1, 23), (1, 31), (0.96, 34)) for k in range(na)]
    malha(v, [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(3) for i in range(na)] + [tuple(range(3 * na, 4 * na))], 'pedra_m', liso=False)
    # desenho gasto na borda da frente e no tampo
    for x in (-52, -20, 20, 52):
        y = -40 * math.sqrt(max(0.05, 1 - (x / 80) ** 2)) - 1.6
        cv([(x + math.cos(t * 0.7) * t * 0.36, y, 27 + math.sin(t * 0.7) * t * 0.3) for t in range(1, 14)], [0.55] * 13, 'pedra_le', 4)
    an(66, 0.7, (0, 0, 34), 'pedra_le', (0, 0, 0), (1, 0.5, 1)); racha_pts = [(30, 30, 34.4), (36, 14, 34.4), (30, 2, 34.4), (42, -14, 34.4), (40, -30, 34.4)]; cv(racha_pts, [0.4, 1, 0.8, 1, 0.5], 'pedra_le', 4)
    # esteira trançada
    with grupo((0, -2, 34.6), (0, 0, r(-5))):
        for i in range(12):
            for j in range(6):
                cx((7.4, 6.4, 1), (-41 + i * 7.5, -16 + j * 6.5, 0.6 + ((i + j) % 2) * 0.5), ('pano_f', 'musgo_c')[(i + j) % 2] if (j not in (0, 5)) else 'palha_1', 0.3)
        for s in (-1, 1):
            for j in range(12):
                cv([(s * 45, -17 + j * 3, 1), (s * rnd.uniform(49, 53), -17 + j * 3 + rnd.uniform(-1, 1), 0.4)], [0.8, 0.3], 'palha_1', 4)
    # as coisas deixadas
    x, y, z = -24, -4, 36
    tb(8, 14, 10, (x, y, z + 5), 'barro_v', lados=24); an(14, 1.4, (x, y, z + 10), 'barro_v'); an(11.6, 0.8, (x, y - 0.3, z + 6), 'creme'); tb(12.8, 12.8, 1, (x, y, z + 9.6), 'porta_escura', lados=22); bl(11, (x, y, z + 9), 'sal_t', (1, 1, 0.42), 16)
    for k in range(6):    # flor
        a = k * 1.047; bl(4.2, (13 + math.cos(a) * 5.4, -12 + math.sin(a) * 4.8, z + 1.8), 'flor', (1, 1, 0.5), 10)
    bl(3, (13, -12, z + 3.4), 'luz_q', seg=10)
    for a in (2.6, 3.6):
        malha([(0, 0, 0), (math.cos(a) * 9 - 2, math.sin(a) * 9 + 3, 1.4), (math.cos(a) * 17, math.sin(a) * 15, 0.4), (math.cos(a) * 9 + 2, math.sin(a) * 9 - 3, 1.4)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'mata_clara', (12, -11, z + 0.6), liso=False)
    cv([(2, 8, z + 1), (10, 9, z + 2), (22, 7, z + 1.4)], [0.5, 0.7, 0.4], 'creme', 5)    # pena azul
    for s in (-1, 1):
        malha([(6, 9, z + 1.8), (12, 9 + s * 4, z + 2.2), (23, 8 + s * 1.4, z + 1.8), (25, 7, z + 1.6)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'pena' if s > 0 else 'azul_c', liso=False)
    with grupo((34, 3, z), (0, 0, r(-20))):    # capivara de madeira
        cv([(-8, 0, 7), (-2, 0, 8.4), (6, 0, 8), (9, 0, 7)], [3.4, 5.6, 5.2, 3.4], 'tora', 10); cv([(-8, 0, 9), (-13, 0, 10.5), (-17, 0, 9.6)], [3.6, 3.7, 2.7], 'tora', 9)
        for a, b in ((-6, -3), (-6, 3), (6, -3), (6, 3)):
            tb(1.6, 1.8, 5, (a, b, 2.5), 'tora_e', lados=8)
        bl(1.1, (-10, -1.6, 14), 'tora_e', seg=6); bl(0.7, (-14, -3.1, 11.4), 'carvao', seg=6)
    for k in range(9):    # colar de sementes
        a = k * 0.7; bl(1.9, (-2 + math.cos(a) * 7, -13 + math.sin(a) * 4, z + 1.4), ('verm_v', 'carvao', 'creme')[k % 3], seg=8)
    folhas([(-74, 4, 12, 12, 0.8), (72, 6, 12, 14, 0.8), (-40, 34, 26, 15, 0.7), (6, 38, 28, 17, 0.7), (46, 32, 24, 14, 0.7)], 460, 7, 6)
    for x, y in ((-82, -20), (80, -18), (-60, -36), (58, -38), (8, -46)):
        samambaia(x, y, 17, rnd) if abs(x) > 20 else tufo(x, y, 13, 9, rnd)
    for x, y, m in ((-34, -46, 'flor'), (-26, -48, 'creme'), (34, -46, 'flor')):
        cv([(x, y, 0), (x, y, 9)], [0.7, 0.6], 'mata_escura', 4); bl(2.6, (x, y - 1, 10), m, (1, 1, 0.7), 8)


# ---------- a serraria ----------
@peca('laco')
def laco():
    """Armadilha dos serradores: a vara nova vergada, a corda esticada no gatilho e o laço aberto em volta da isca."""
    rnd = random.Random(605)
    p = [(-62, 14, 0), (-63, 13, 60), (-56, 11, 118), (-34, 7, 160), (-4, 3, 178), (20, 1, 172), (30, 0, 158)]
    cv(*suave(p, [6.4, 5.6, 4.8, 4, 3, 2.3, 1.6], 6), 'casca_m', 12)
    for i, t in ((1, 0.2), (2, 0.6), (3, 0.5), (4, 0.4)):    # nós e galhinhos cortados
        a = p[i]; cv([a, (a[0] + 4 + i, a[1] - 5, a[2] + 5)], [2.6, 1.8], 'casca_b', 7); bl(1.9, (a[0] + 4.4 + i, a[1] - 5.6, a[2] + 5.6), 'tora_c', seg=8)
    folhas([(24, 0, 170, 9, 0.8), (6, 1, 182, 8, 0.8), (-46, 8, 146, 8, 0.8)], 460, 8, 3, miolo=False)
    cv(*suave([(28, 0, 160), (28, -1, 120), (27, -2, 74), (26, -4, 40)], [1.5] * 4, 5), 'corda_v', 7)
    cv([(28 + math.sin(z * 0.6) * 1.2, -1 - (160 - z) * 0.02 + math.cos(z * 0.6) * 1.2, z) for z in range(42, 160, 2)], [0.9] * 59, 'corda_n', 4)
    for z in (156, 160, 164):
        an(2.6, 1, (28, 0, z), 'corda_n')
    bl(3, (26, -4, 40), 'corda_n', seg=10)
    # o gatilho entre duas estacas
    for x, y, t in ((10, 0, 3), (44, -2, -4)):
        cv([(x, y, 0), (x + t * 0.3, y, 20), (x + t * 0.5, y, 38)], [3.8, 3.6, 3], 'tora', 9); tb(3, 3, 0.8, (x + t * 0.5, y, 38.4), 'tora_c', lados=10); cx((5, 3, 3), (x + t * 0.4 + (3 if x < 20 else -3), y - 2, 27), 'tora_e', 0.4)
    cv([(6, -4, 27), (26, -5, 28.4), (49, -6, 27)], [2, 2.3, 2], 'casca_c', 8); an(3, 1, (26, -5, 28.4), 'corda_n', (0, r(90), 0))
    # o laço aberto no chão, com um nó corrediço
    lx, ly = 26, -26
    for d, m in ((0, 'corda_v'), (1.1, 'corda_n')):
        cv([(lx + math.cos(k / 26 * 6.283) * (26 + math.sin(k * 1.7) * 0.8), ly + math.sin(k / 26 * 6.283) * 17, 2.4 + d + math.sin(k * 0.9) * 0.7) for k in range(27)], [1.6 - d * 0.6] * 27, m, 6)
    cv([(26, -4, 40), (26, -7, 34), (26, -7.4, 28)], [1.5] * 3, 'corda_v', 7); cv(*suave([(26, -5, 28), (25, -7, 16), (26, -9, 4)], [1.4] * 3, 4), 'corda_v', 6); bl(3, (26, -9.4, 4), 'corda_n', seg=10)
    for a, b, m in ((lx - 5, ly, 'verm_v'), (lx + 4, ly + 2, 'pano_o'), (lx, ly - 5, 'verm_v')):    # a isca
        bl(4.4, (a, b, 4), m, (1, 1, 0.95), 12); cv([(a, b, 8), (a + 1, b, 11)], [0.6, 0.4], 'casca_f', 4)
    malha([(-3, 0, 0), (3, 3, 1), (11, 1, 0.4), (4, -3, 1)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'mata_clara', (lx - 2, ly + 4, 1.2), liso=False)
    for i in range(16):    # folha seca em cima
        a = rnd.uniform(0, 6.283); d = rnd.uniform(16, 34); cx((rnd.uniform(5, 8), 3.6, 0.6), (lx + math.cos(a) * d, ly + math.sin(a) * d * 0.62, 1 + rnd.random()), ('palha_3', 'casca_c', 'pano_o')[i % 3], 0.6, (r(rnd.uniform(-16, 16)), r(rnd.uniform(-16, 16)), rnd.random() * 3), 0.4)
    for x, y, h in ((-74, 4, 34), (-50, 6, 30), (-66, -10, 24), (-36, 10, 26), (62, 8, 30), (72, -2, 22), (-14, 14, 26), (58, -30, 14), (-10, -36, 13), (-40, -22, 16)):
        tufo(x, y, h, 12, rnd, 7)
    samambaia(-58, -4, 24, rnd)


@peca('pilha_toras')
def pilha_toras():
    """Oito toras empilhadas, escoradas por estacas e corrente, com a marca vermelha da Dona Serra."""
    rnd = random.Random(606)
    for x in (-88, 88):
        cv([(x, 74, 4), (x + 2, 0, 4), (x - 1, -86, 4)], [5, 5, 5], 'tora_e', 8)
    for q, L, x, y, z in [(20 + (k % 2), 270 - k * 7, k % 2 * 8 - 4, 56 - k * 39, 27) for k in range(4)] + [(19.5, 252 + k * 5, 4 - k * 6, 37 - k * 39, 60) for k in range(3)] + [(18.5, 240, 2, 16, 92)]:
        tora(q, L, x, y, z, rnd.uniform(3, 5), rnd)
        with grupo((x, y, z), (0, 0, r(4))):    # a marca no corte
            for s in (-1, 1):
                cx((0.8, 2.6, 13), (s * (L / 2 + 1.6), -2, 1), 'verm_v', 0.2, (r(38), 0, 0)); cx((0.8, 2.6, 13), (s * (L / 2 + 1.6), -2, 1), 'verm_v', 0.2, (r(-38), 0, 0))
    for s in (-1, 1):    # estacas da frente, com corda
        x = s * 90; cv([(x, -88, 0), (x + s, -86, 40), (x + s * 2, -84, 84)], [6, 5.6, 4.6], 'casca_b', 10); tb(4.6, 4.6, 1, (x + s * 2, -84, 84.4), 'tora_c', lados=12)
        for z in (60, 64, 68):
            an(6.4, 1.3, (x + s * 1.4, -85, z), 'corda_n')
        cv(*suave([(x + s, -84, 65), (x, -60, 78), (x, -30, 94), (x, 14, 112), (x, 52, 84)], [1.7] * 5, 5), 'corda_v', 7)
    # escada de casca solta, cunha e gancho de virar tora
    for i in range(24):
        x = rnd.uniform(-150, 150); y = rnd.uniform(-104, -88); cx((rnd.uniform(6, 18), rnd.uniform(3, 6), 1.4), (x, y, 1), ('casca_b', 'casca_c', 'serr')[i % 3], 0.5, (r(rnd.uniform(-12, 12)), 0, rnd.random() * 3), 0.6)
    cv([(30, -98, 2), (52, -86, 40), (66, -78, 66)], [2.4, 2.3, 2.6], 'tabua', 8); cv(*suave([(33, -97, 8), (24, -104, 12), (16, -102, 5), (20, -98, 1)], [1.6, 1.8, 1.5, 0.6], 4), 'aco', 7); an(3, 1, (34, -96, 9), 'ferro_v', (r(60), r(20), 0))
    folhas([(-134, 40, 6, 14, 0.7), (140, 34, 6, 14, 0.7), (-60, 20, 112, 7, 0.5)], 460, 7, 7)
    for x, y in ((-146, -60), (150, -56), (-60, -104), (4, -106), (120, -98), (-120, -96)):
        tufo(x, y, 14, 9, rnd)


@peca('toco')
def toco():
    """O que sobrou da árvore: raízes, anéis, a lasca que ficou em pé, um broto novo e as lascas do machado."""
    rnd = random.Random(607); na = 34; f = [rnd.uniform(0, 6) for _ in range(3)]
    R = lambda a: 1 + 0.07 * math.sin(a * 5 + f[0]) + 0.04 * math.sin(a * 9 + f[1])
    cam = ((40, 0), (33, 9), (29, 22), (27.5, 34)); v = [(math.cos(k / na * 6.283) * q * R(k / na * 6.283), math.sin(k / na * 6.283) * q * 0.9 * R(k / na * 6.283), z + (2 * math.sin(k / na * 6.283 + 1) if z == 34 else 0)) for q, z in cam for k in range(na)]
    malha(v, [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(3) for i in range(na)], 'casca_m', liso=False)
    topo = [(a, b, c + 0.2) for a, b, c in v[-na:]]; malha(topo, [tuple(range(na))], 'casca_f', liso=False); malha([(a * 0.9, b * 0.9, c + 0.6) for a, b, c in topo], [tuple(range(na))], 'tora_c', liso=False)
    for c in (0.78, 0.63, 0.49, 0.35, 0.21, 0.09):
        cv([(topo[k % na][0] * c + 2, topo[k % na][1] * c, 35.2 + 2 * math.sin(k / na * 6.283 + 1) * c) for k in range(na + 1)], [0.55] * (na + 1), 'anel_t', 4)
    for a in (0.6, 3.4, 5.2):
        cv([(2, 0, 35.6), (math.cos(a) * 12, math.sin(a) * 11, 35.8), (math.cos(a) * 23, math.sin(a) * 21, 35.8)], [0.3, 0.7, 1.1], 'tora_e', 4)
    for k in range(9):    # a lasca que não se partiu: cunhas largas, coladas umas nas outras
        a = 0.75 + k * 0.17; h = 7 + 15 * math.sin((k + 0.6) / 9 * 3.14) + (k % 3) * 2.6; x, y = math.cos(a) * 24.5, math.sin(a) * 21; q = 3.6; d = rnd.uniform(-1.5, 1.5)
        malha([(-q, 0, 0), (q, 0, 0), (q * 0.7 + d, 0, h * 0.7), (d, 0.4, h), (-q * 0.8 + d, 0, h * 0.55), (0, 3.4, 0)], [(0, 1, 2, 3, 4), (1, 5, 3, 2), (5, 0, 4, 3)], ('tora_c', 'tora', 'casca_f')[k % 3], (x, y, 33), (0, 0, a - 1.57), liso=False)
    for i in range(22):    # sulcos da casca
        a = 3.1 + i * 0.15; cv([(math.cos(a) * q * R(a) * 1.01, math.sin(a) * q * 0.9 * R(a) * 1.01, z) for q, z in cam[:4]], [1.8, 1.5, 1.3, 0.7], ('casca_f', 'casca_c', 'casca_b')[i % 3], 5)
    for i in range(8):
        a = i * 0.785 + 0.3 + rnd.uniform(-0.15, 0.15); L = rnd.uniform(50, 64); g = rnd.uniform(-0.25, 0.25); cv(*suave([(math.cos(a) * 26, math.sin(a) * 22, 17), (math.cos(a) * 40, math.sin(a) * 31, 8), (math.cos(a + g) * L, math.sin(a + g) * L * 0.72, 1)], [9, 6.4, 1.8], 5), 'casca_m', 9)
        cv(*suave([(math.cos(a) * 28, math.sin(a) * 23 - 1, 24), (math.cos(a) * 41, math.sin(a) * 32 - 1, 13), (math.cos(a + g) * L, math.sin(a + g) * L * 0.72, 2)], [1, 2, 0.6], 4), 'casca_c', 5)
    for x, y, h in ((-14, 4, 15), (-17, 5, 11)):    # broto
        cv([(x, y, 34), (x + 1, y, 34 + h)], [0.9, 0.7], 'mata', 5)
        for k in range(4):
            s = 1 if k % 2 else -1; z = 38 + k * 3.4 * h / 15; malha([(0, 0, 0), (s * 4, -1, 3), (s * 9, -1, 3), (s * 5, -1, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'broto' if k > 1 else 'mata_clara', (x + 0.6, y - 0.6, z), liso=False)
    for x, y, z in ((25, -14, 16), (28, -11, 22)):
        tb(6, 5, 2.4, (x, y, z), 'cogu', lados=12)
    for x, y in ((-27, -16), (12, -27)):
        bl(5, (x, y, 14), 'musgo_c', (1.4, 0.8, 0.9), 9)
    for i in range(34):
        a = rnd.uniform(3.2, 6.2); d = rnd.uniform(46, 66); cx((rnd.uniform(4, 9), rnd.uniform(2, 4), 1.2), (math.cos(a) * d, math.sin(a) * d * 0.72, 1), ('serr', 'tora_c', 'serr_e')[i % 3], 0.3, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3))
    for x, y in ((-56, 4), (56, 8), (-42, -36), (46, -34)):
        tufo(x, y, 14, 9, rnd)


# ---------- o mato e a água ----------
@peca('mato_alto')
def mato_alto():
    """Moita larga de capim, da altura do peito: agachado ali, ninguém vê."""
    rnd = random.Random(608)
    dentro = lambda x, y: (x / 165) ** 2 + (y / 50) ** 2 <= 1
    for i in range(620):
        x, y = rnd.uniform(-165, 165), rnd.uniform(-50, 50)
        if not dentro(x, y):
            continue
        h = rnd.uniform(66, 122) * (1 - 0.34 * (abs(x) / 165) ** 2) * (1 - 0.16 * (y < -24)); lx, ly = rnd.gauss(0, 13), rnd.uniform(-9, 5); q = rnd.uniform(1.6, 3)
        fundo = y > 12; m = (('mata_escura', 'mata_funda', 'mata') if fundo else ('mata', 'mata_clara', 'mata_escura', 'mata', 'mata_clara', 'musgo_c'))[i % (3 if fundo else 6)]
        cv([(x, y, 0), (x + lx * 0.2, y + ly * 0.3, h * 0.4), (x + lx * 0.8, y + ly * 0.8, h * 0.8), (max(-192, min(192, x + lx * 1.7)), y + ly, h)], [q, q * 0.95, q * 0.6, 0.15], m, 4)
    for i in range(60):    # folha larga que dobra
        x, y = rnd.uniform(-150, 150), rnd.uniform(-46, 20)
        if not dentro(x, y):
            continue
        h = rnd.uniform(48, 86) * (1 - 0.3 * abs(x) / 165); s = rnd.choice((-1, 1)); L = rnd.uniform(18, 34)
        cv(*suave([(x, y, 0), (x + s * L * 0.2, y - 2, h * 0.7), (x + s * L * 0.7, y - 4, h), (x + s * L * 1.3, y - 6, h * 0.78)], [2.2, 3.8, 3.4, 0.2], 4), ('mata_clara', 'mata', 'musgo_c')[i % 3], 4)
    for i in range(34):    # espiga
        x, y = rnd.uniform(-146, 146), rnd.uniform(-34, 34)
        if not dentro(x, y):
            continue
        h = rnd.uniform(96, 128) * (1 - 0.3 * (abs(x) / 165) ** 2); lx = rnd.uniform(-9, 9); cv([(x, y, 0), (x + lx * 0.4, y, h * 0.6), (x + lx, y, h)], [1.1, 1, 0.8], 'capim_s', 5)
        for k in range(7):
            s = 1 if k % 2 else -1; z = h - 4 + k * 2.7; cv([(x + lx, y, z), (x + lx + s * 3.4, y - 1, z + 4.4)], [1.5, 0.5], 'palha_4' if k % 3 else 'capim_s', 5)
    for i in range(13):
        x = -140 + i * 23 + rnd.uniform(-6, 6); y = -44 * math.sqrt(max(0, 1 - (x / 165) ** 2)) - 2; bl(2.4, (x, y, rnd.uniform(18, 44)), ('flor', 'creme', 'flor')[i % 3], (1, 0.7, 1), 8)
        tufo(x + 9, y, 24, 7, rnd, 8)
    for i in range(40):    # a beira se abre no chão, sem linha reta
        x = -158 + i * 8.1 + rnd.uniform(-3, 3); y = -50 * math.sqrt(max(0, 1 - (x / 165) ** 2)) - rnd.uniform(0, 9); h = rnd.uniform(12, 34)
        for k in range(4):
            cv([(x, y, 0), (x + rnd.uniform(-6, 6), y - 2, h * 0.7), (x + rnd.uniform(-9, 9), y - 3, h * rnd.uniform(1, 1.5))], [2, 1.8, 0.2], ('mata', 'mata_clara', 'mata_escura')[(i + k) % 3], 4)


@peca('poca')
def poca():
    """Água parada: funda e escura no meio, limo na beira, vitória-régia, taboa, bolhas e um sapo que não se mexe."""
    rnd = random.Random(609); na = 64
    R = lambda a: (1 + 0.10 * math.sin(a * 2 + 0.6) + 0.075 * math.sin(a * 3 + 2) + 0.04 * math.sin(a * 5 + 1))
    def lamina(q, m, z, dx=0, dy=0, f=0.0):
        malha([(math.cos(k / na * 6.283) * 134 * q * R(k / na * 6.283 + f) + dx, math.sin(k / na * 6.283) * 60 * q * R(k / na * 6.283 + f) + dy, z) for k in range(na)], [tuple(range(na))], m, liso=False)
    lamina(1.10, 'lodo_c', 0.4); lamina(1.04, 'lodo', 0.7); lamina(0.97, 'pant_c', 1.0); lamina(0.91, 'pant', 1.3); lamina(0.6, 'pant_e', 1.6, 4, 3, 0.3); lamina(0.26, 'mata_funda', 1.9, 10, 5, 0.8)
    for x, y, L in ((-70, 16, 34), (-30, -20, 44), (40, 24, 38), (74, -12, 26), (6, 8, 30), (-96, -6, 20), (52, -28, 30)):    # reflexo parado
        cv([(x, y, 2.1), (x + L * 0.5, y + 0.6, 2.1), (x + L, y, 2.1)], [0.2, 0.9, 0.2], 'pant_c' if L % 4 else 'broto', 4)
    for i in range(60):    # limo e lentilha d'água, juntos na beira
        a = rnd.uniform(0, 6.283); d = rnd.uniform(0.78, 0.95) * R(a); tb(rnd.uniform(1.5, 3.4), 1.5, 0.6, (math.cos(a) * 134 * d, math.sin(a) * 60 * d, 1.9), ('nenufar', 'musgo_c', 'broto')[i % 3], lados=7)
    for i, (x, y, q) in enumerate(((-66, -14, 15), (-42, -26, 11), (-84, 8, 10), (28, -26, 14), (52, -14, 10), (72, 16, 13), (-14, 26, 11), (96, -4, 8), (-34, 4, 8), (14, 30, 8))):
        g = rnd.uniform(0, 6.28); n = 18; pts = [(0, 0, 0)] + [(math.cos(g + 0.22 + k / n * 5.84) * q, math.sin(g + 0.22 + k / n * 5.84) * q * 0.72, 0.6) for k in range(n + 1)]
        malha(pts, [(0, k, k + 1) for k in range(1, n + 1)], ('nenufar', 'mata_clara', 'mata')[i % 3], (x, y, 2.6), liso=False)
        cv([(x + a, y + b, 3.2) for a, b, c in pts[1:]], [0.7] * (n + 1), 'mata_escura', 4)
        for k in range(0, n, 4):
            cv([(x, y, 3), (x + pts[1 + k][0] * 0.85, y + pts[1 + k][1] * 0.85, 3.4)], [0.5, 0.3], 'mata_escura', 4)
    for x, y in ((-66, -14), (72, 16)):    # a flor
        for c, h, q in ((7, 3.6, 4.4), (4, 6, 3.8)):
            for k in range(8):
                a = k * 0.785 + c; bl(q * 0.62, (x + math.cos(a) * c, y + math.sin(a) * c * 0.8, h + 1.4), 'flor' if c > 5 else 'flor_c', (1, 1, 1.1), 8)
        bl(2.6, (x, y, 9), 'luz_q', seg=8)
    x, y = 30, -26    # o sapo
    bl(5.6, (x, y, 7), 'sapo', (1.1, 1, 0.8), 14); bl(4.2, (x - 3, y - 3.4, 8.6), 'sapo', (1.1, 1, 0.8), 12)
    for s in (-1, 1):
        bl(1.7, (x - 3 + s * 2.8, y - 4, 12), 'sapo', seg=8); bl(0.9, (x - 3 + s * 2.8, y - 5.4, 12.2), 'carvao', seg=6); bl(2.8, (x + s * 5, y + 0.6, 5), 'mata', (1, 1.3, 0.8), 8)
    for x, y in ((8, -6), (12, -3), (6, 0), (-8, -32)):
        an(2.2, 0.4, (x, y, 2.4), 'broto', (0, 0, 0), (1, 0.7, 1))
    for i in range(34):    # taboa e capim da beira
        a = rnd.uniform(0, 6.283); d = 1.0 + rnd.uniform(-0.03, 0.08); x, y = math.cos(a) * 134 * d * R(a), math.sin(a) * 60 * d * R(a)
        tufo(x, y, rnd.uniform(16, 30) if y > -20 else rnd.uniform(9, 16), 7, rnd, 6, ('mata', 'mata_escura', 'mata_clara', 'musgo_c'))
        if i % 4 == 0 and y > -8:
            h = rnd.uniform(38, 54); lx = rnd.uniform(-5, 5); cv([(x, y, 0), (x + lx, y, h)], [1, 0.8], 'mata', 5); cv([(x + lx * 0.72, y, h * 0.72), (x + lx * 0.95, y, h * 0.96)], [2.6, 2.4], 'casca_a', 8)
    for i in range(9):
        a = i * 0.7 + 0.2; rocha(rnd.uniform(6, 11), (math.cos(a) * 142 * R(a), math.sin(a) * 64 * R(a), 2), 'pedra_m', (1.4, 1, 0.7), i)
    cv(*suave([(-120, 20, 4), (-92, 14, 8), (-60, 20, 5), (-46, 24, 2)], [5, 6, 4.4, 2.4], 5), 'casca_m', 10); bl(4, (-90, 10, 13), 'musgo_c', (2, 1, 0.5), 9)


# ---------- por dentro ----------
@peca('rede')
def rede():
    """A rede de dormir na casa dos da Folha: trama de corda, manta listrada, travesseiro de palha."""
    rnd = random.Random(610)
    for s in (-1, 1):
        x = s * 112; cv([(x, 4, 0), (x + s * 2, 4, 60), (x + s * 5, 4, 122)], [7.4, 6.4, 5.4], 'casca_m', 12); tb(5.2, 5.2, 1, (x + s * 5, 4, 122.6), 'tora_c', lados=14); tb(12, 10, 6, (x, 4, 3), 'casca_b', lados=16)
        cv([(x, 3, 40), (x - s * 26, 3, 3)], [3.4, 3.8], 'casca_b', 8)
        for z in (100, 103.4, 106.8, 110):
            an(7, 1.5, (x + s * 4, 4, z), 'corda_n')
        cv([(x + s * 4 - s * 6, 0, 105), (s * 88, -2, 92)], [2.2, 2.6], 'corda_v', 8); an(4, 1.4, (s * 87, -2, 91), 'latao', (r(90), 0, 0))
    nx, ny = 34, 12
    def Pt(u, t):    # u de -1 a 1 no comprido, t de -1 a 1 na largura
        w = math.cos(u * 1.45) ** 0.6; return (u * 74, t * 25 * w - 2, 40 + 34 * abs(u) ** 2.2 + 13 * t * t * w)
    v = [Pt(-1 + 2 * i / nx, -1 + 2 * j / ny) for j in range(ny + 1) for i in range(nx + 1)]
    f = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    malha(v, f, [('pano_c', 'pano_c', 'pano_f', 'pano_c', 'pano_o', 'pano_c', 'pano_c', 'pano_t')[(i // 2) % 8] for j in range(ny) for i in range(nx)])
    for t in (-1, -0.5, 0, 0.5, 1):
        cv([Pt(-1 + 2 * i / 20, t) for i in range(21)], [1.3 if abs(t) == 1 else 0.6] * 21, 'corda_n', 5)
    for s in (-1, 1):    # os punhos em leque
        for t in range(-4, 5):
            a = Pt(s * 0.99, t / 4); cv([a, (s * 87, -2, 90)], [0.8, 0.9], 'corda_v', 5)
    for i in range(25):    # franja
        a = Pt(-0.94 + i * 1.88 / 24, -1); cv([a, (a[0] + rnd.uniform(-1, 1), a[1] - 1, a[2] - rnd.uniform(9, 13))], [0.8, 0.4], 'pano_c', 4); bl(1.2, (a[0], a[1] - 1, a[2] - 13), 'pano_t' if i % 2 else 'pano_o', seg=6)
    # travesseiro e manta caída
    with grupo((-46, -3, 62), (0, r(26), 0)):
        cx((26, 30, 8), (0, 0, 0), 'palha_1', 3.4, dobra=1); cx((4, 31, 8.6), (6, 0, 0), 'pano_t', 1.6)
    for k in range(7):
        cx((6.4, 1.6, 33 - abs(k - 3)), (22 + k * 6.2, -27 - math.sin(k) * 0.8, 39 + abs(k + 1) * 0.6), 'pano_f' if k % 2 else 'musgo_c', 0.6, (r(-5), 0, 0), 0.8)
        cx((6.4, 24, 1.8), (22 + k * 6.2, -15, 54 + k * 0.9), 'pano_f' if k % 2 else 'musgo_c', 0.6, (r(14), 0, 0), 0.8)
    pote(80, -18, 17, 7, 'barro_v', 'creme'); tb(17, 17, 1.6, (-58, -26, 0.8), 'trama', lados=24)
    for q in (4, 8, 12, 16):
        an(q, 0.7, (-58, -26, 1.8), 'palha_4')


@peca('quadro_chaves')
def quadro_chaves():
    """O quadro da portaria: um gancho por quarto, cada chave com a sua plaquinha. Falta uma."""
    rnd = random.Random(611); z0 = 60
    cx((176, 7, 92), (0, 1, z0), 'tora_e', 2.4); cx((162, 8, 78), (0, 0, z0), 'veludo', 1, dobra=0.5)
    for s in (-1, 1):
        cx((8, 11, 94), (s * 85, -1, z0), 'tabua', 1.6); cx((178, 11, 8), (0, -1, z0 + s * 43), 'tabua', 1.6)
        for q in (-1, 1):
            tb(4.4, 4.4, 2, (s * 85, -7, z0 + q * 43), 'latao', (r(90), 0, 0), 14); bl(1.8, (s * 85, -8, z0 + q * 43), 'latao_c', seg=8)
    tb(30, 30, 6, (0, 3, z0 + 34), 'tabua', (r(90), 0, 0), 34); tb(6, 6, 2, (0, -5, z0 + 53), 'latao', (r(90), 0, 0), 18)
    for k in (-1, 0, 1):
        malha([(k * 3 - 1.4, -6.4, z0 + 50), (k * 3 + 1.4, -6.4, z0 + 50), (k * 3.6, -6.4, z0 + 57)], [(0, 1, 2), (2, 1, 0)], 'latao_c', liso=False)
    for j in range(3):
        cx((156, 9, 2.4), (0, -0.6, 90 - j * 24.5), 'tora_e', 0.5)
        for i in range(6):
            x, z = -64 + i * 25.6, 90 - j * 24.5
            tb(3, 3, 1.4, (x, -5.4, z), 'latao', (r(90), 0, 0), 12); cv([(x, -5, z), (x, -10, z - 1), (x, -11, z + 2)], [1, 1, 0.8], 'latao_c', 6)
            if (i, j) == (4, 1):    # o gancho vazio, com a marca do pó
                cx((5, 0.4, 14), (x, -4.4, z - 12), 'veludo_e', 0.2); continue
            t = r(rnd.uniform(-7, 7)); m = ('latao', 'latao', 'ferro_vc', 'latao_m')[rnd.randrange(4)]
            with grupo((x, -9.4, z - 1), (0, t, 0)):
                an(3.3, 0.9, (0, 0, -3.2), m, (r(90), 0, 0)); cx((1.8, 1.6, 10), (0, 0, -11), m, 0.4); cx((4, 1.4, 1.6), (2, 0, -15.4), m, 0.2); cx((3, 1.4, 1.5), (1.6, 0, -12.6), m, 0.2)
                cv([(0, -0.6, -5.4), (-3.4, -1, -8)], [0.4, 0.4], 'corda_n', 4); tb(3.4, 3.4, 1, (-5.4, -1, -10.4), ('verm_v', 'hotel_a', 'creme')[j], (r(90), 0, 0), 12); cx((2.4, 0.5, 0.8), (-5.4, -1.8, -10.4), 'latao_c' if j < 2 else 'carvao', 0.1)
    for k in range(6):    # teia no canto
        a = r(-4 - k * 17); cv([(-79, -6, z0 + 38), (-79 + math.cos(a) * 21, -6, z0 + 38 + math.sin(a) * 21)], [0.35, 0.35], 'creme_s', 3)
    for q in (7, 13, 19):
        cv([(-79 + math.cos(r(-4 - k * 17)) * q, -6, z0 + 38 + math.sin(r(-4 - k * 17)) * q) for k in range(6)], [0.3] * 6, 'creme_s', 3)
    folhas([(80 - k * 4, -7, 106 - k * 9, 6.4 - k * 0.5, 0.8) for k in range(6)] + [(74 - k * 9, -6, 106 + math.sin(k) * 2, 5.4, 0.7) for k in range(4)], 560, 5, 3)


@peca('estante_frascos')
def estante_frascos():
    """A estante da farmácia: frascos de todo tipo, gavetinhas, um almofariz, livros molhados e uma prateleira que cedeu."""
    rnd = random.Random(612); CORES = ('frasco_a', 'frasco_b', 'frasco_c', 'azulejo', 'verde_farm', 'pano_o')
    cx((224, 6, 204), (0, 15, 102), 'tora_e', 1)
    for k in range(9):
        cx((24, 2, 198), (-99 + k * 24.8, 11.4, 102), ('tabua_e', 'tora_e')[k % 2], 0.6, dobra=0.3)
    for s in (-1, 1):
        cx((9, 38, 206), (s * 112, 0, 103), 'tabua', 1.6, dobra=0.3); cx((12, 42, 8), (s * 112, 0, 4), 'tabua_e', 1.4)
        for z in (20, 100, 186):
            bl(1.6, (s * 112, -19.4, z), 'latao', seg=8)
    cx((240, 44, 8), (0, 0, 209), 'tabua', 2); cx((232, 40, 4), (0, 0, 203), 'tabua_e', 0.8); arco(64, 32, 6, (0, -20, 205), 'tabua')
    with grupo((0, -24, 221)):
        cx((3.6, 1.6, 11), (0, 0, 0), 'verm_v', 0.3); cx((11, 1.8, 3.6), (0, 0, 0), 'verm_v', 0.3)
    # gavetinhas embaixo
    cx((216, 34, 44), (0, 2, 26), 'tora_e', 1)
    for j in range(2):
        for i in range(7):
            x = -92 + i * 30.7; aberta = (i, j) == (4, 1); y = -26 if aberta else -16
            cx((28, 5 if not aberta else 22, 18), (x, y + (8 if aberta else 0), 15 + j * 21), ('tabua', 'tora')[(i + j) % 2], 1); tb(2.4, 2.4, 2.4, (x, y - 4, 15 + j * 21), 'latao', (r(90), 0, 0), 12); cx((13, 0.8, 5), (x, y - 3, 20 + j * 21), 'creme', 0.2)
    prat = [(56, 0), (104, 0), (152, 4.2)]
    for z, g in prat:
        cx((216, 36, 6), (0, 0, z - 3), 'tabua', 1, (0, r(g), 0), 0.4); cx((216, 2, 7), (0, -18, z - 3), 'tora', 0.8, (0, r(g), 0))
    for k, (z, g) in enumerate(prat):
        x = -98
        while x < 96:
            q = rnd.uniform(4.6, 7.4); h = rnd.uniform(15, 27); x += q
            livre = rnd.random() > 0.17 and not (k == 1 and 12 < x < 58) and not (k == 0 and -102 < x < -52)
            if livre and x < 98:
                zz = z - math.sin(r(g)) * x + 0.4; tipo = rnd.choice((0, 0, 1, 2, 3)); m = rnd.choice(CORES)
                if rnd.random() < 0.09 and x + h < 92:    # tombado
                    with grupo((x, -8, zz + q), (0, r(90), 0)):
                        frasco(0, 0, -h / 2, h, q, m, 0, rnd)
                    x += h * 0.6
                else:
                    if rnd.random() < 0.6:
                        frasco(x + rnd.uniform(-2, 2), 7, zz, h * 1.1, q * 0.9, rnd.choice(CORES), 0, rnd)
                    frasco(x, -7, zz, h, q, m, tipo, rnd)
            x += q + 1.6
    # livros e almofariz
    for i in range(7):
        h = rnd.uniform(24, 33); cx((5.6, 22, h), (16 + i * 6 + (5 if i > 4 else 0), -3, 104 + h / 2), ('mala_c', 'hotel_a', 'mala_b', 'mala_a')[i % 4], 0.8, (0, r(14 if i > 4 else 0), 0)); cx((5.8, 0.8, 2), (16 + i * 6 + (5 if i > 4 else 0), -14.4, 104 + h * 0.7), 'latao', 0.2, (0, r(14 if i > 4 else 0), 0))
    x = -78; tb(8, 13, 14, (x, -5, 63.6), 'creme', lados=20); an(13, 1.5, (x, -5, 71), 'creme_s'); tb(11.6, 11.6, 0.8, (x, -5, 70.6), 'musgo_v', lados=18); cv([(x + 2, -5, 68), (x + 12, -7, 88)], [2.8, 2], 'creme_s', 9); bl(3, (x + 12, -7, 88), 'creme_s', seg=8)
    # em cima e no chão
    frasco(-60, 0, 213, 20, 8, 'frasco_b', 1, rnd); frasco(66, -2, 213, 17, 7, 'frasco_c', 2, rnd); cx((30, 24, 12), (92, 0, 219), 'mala_a', 1.4, (0, 0, r(8)))
    copas = [(108 - k * 2, -19, 208 - k * 11, 11 - k * 0.6, 0.85) for k in range(11)] + [(98 - k * 10, -20, 212 + math.sin(k) * 2, 9, 0.7) for k in range(4)] + [(-108 + math.sin(k) * 3, -18, 8 + k * 11, 10 - k * 0.6, 0.85) for k in range(8)]
    folhas(copas, 540, 6.4, 5)


@peca('bomba_roda')
def bomba_roda():
    """A bomba da cidade velha: caldeira de latão rebitada, roda vermelha parada, relógio, pistão e o cano que ainda está morno."""
    rnd = random.Random(613)
    cx((262, 122, 14), (0, 0, 7), 'pedra_le', 2.4, dobra=0.6)
    for i in range(9):
        for y in (-61,):
            cx((27.6, 4, 12), (-116 + i * 29, y, 7), ('pedra_l', 'pedra_m', 'pedra_le')[i % 3], 1.2, dobra=0.4)
    cx((240, 104, 14), (0, 2, 20), 'ferro_v', 2)
    for x in range(-112, 113, 28):
        bl(2.3, (x, -51, 21), 'ferro_vc', seg=8)
    # a caldeira
    cxx, cy = -52, 6
    tb(56, 56, 108, (cxx, cy, 80), 'latao_m', lados=44); bl(56, (cxx, cy, 133), 'latao_m', (1, 1, 0.5), 32); tb(59, 59, 9, (cxx, cy, 31), 'latao_e', lados=44)
    for z in (52, 92, 130):
        tb(57.4, 57.4, 6, (cxx, cy, z), 'latao_e', lados=44)
        for k in range(19):
            a = 3.1 + k * 0.175; bl(1.7, (cxx + math.cos(a) * 58, cy + math.sin(a) * 58, z), 'latao_c', seg=7)
    for a in (3.75, 5.5):
        for k in range(8):
            z = 58 + k * 9; bl(1.3, (cxx + math.cos(a) * 56.6, cy + math.sin(a) * 56.6, z), 'latao_c', seg=6)
    tb(11, 11, 7, (cxx, cy, 163), 'latao_e', lados=20); cano([(cxx, cy, 162), (cxx, cy, 196), (cxx + 6, cy, 214), (cxx + 26, cy, 220), (cxx + 60, cy, 220), (cxx + 82, cy, 214), (cxx + 88, cy, 194), (cxx + 88, cy, 110), (cxx + 88, cy, 26)], 7.4, 'latao_m', (((cxx, cy, 178), (0, 0, 0)), ((cxx + 44, cy, 220), (0, r(90), 0)), ((cxx + 88, cy, 34), (0, 0, 0))))
    # porta da fornalha e o relógio
    tb(20, 20, 4, (cxx - 4, cy - 56, 68), 'ferro_v', (r(90), 0, 0), 28); tb(16, 16, 3, (cxx - 4, cy - 59, 68), 'ferrugem', (r(90), 0, 0), 26); an(17.6, 1.5, (cxx - 4, cy - 59, 68), 'ferro_vc', (r(90), 0, 0))
    for k in range(4):
        cx((20 - abs(k - 1.5) * 3, 1.4, 2.4), (cxx - 4, cy - 61, 60 + k * 5.4), 'carvao', 0.3)
    cv([(cxx + 8, cy - 61, 68), (cxx + 18, cy - 63, 72)], [1.6, 2], 'latao_c', 7)
    manometro(cxx - 6, cy - 58, 111, 15, 42)
    tb(3.6, 3.6, 40, (cxx + 44, cy - 42, 84), 'frasco_a', lados=12); tb(3.8, 3.8, 14, (cxx + 44, cy - 42, 70), 'agua_viva', lados=12)
    for z in (63, 105):
        tb(5, 5, 4, (cxx + 44, cy - 42, z), 'latao_c', lados=12)
    # a roda grande com eixo, biela e pistão
    R = 84; rx, ry, rz = 74, -34, 114
    for y in (-8, -56):
        cv([(rx - 26, y, 27), (rx, y, rz)], [6, 5], 'ferro_v', 9); cv([(rx + 26, y, 27), (rx, y, rz)], [6, 5], 'ferro_v', 9); tb(12, 12, 8, (rx, y, rz), 'latao_e', (r(90), 0, 0), 20)
    tb(6, 6, 66, (rx, -32, rz), 'ferro_vc', (r(90), 0, 0), 16)
    with grupo((rx, ry, rz), (r(90), 0, 0)):
        an(R, 7.6, (0, 0, 0), 'verm_v'); an(R - 9, 2, (0, 0, 2), 'mala_c'); an(R + 5, 2.4, (0, 0, 3.4), 'ferro_vc'); tb(17, 17, 18, (0, 0, 0), 'ferro_v', lados=22); tb(9, 9, 24, (0, 0, 0), 'latao', lados=18)
        for k in range(8):
            a = r(k * 45 + 9); cv([(math.cos(a) * 14, math.sin(a) * 14, 0), (math.cos(a) * 45, math.sin(a) * 45, 1), (math.cos(a) * (R - 3), math.sin(a) * (R - 3), 0)], [5.4, 3.6, 5.2], 'verm_v', 8)
            bl(2, (math.cos(a) * (R - 3), math.sin(a) * (R - 3), 7), 'ferro_vc', seg=8)
    cv([(rx - 34, -52, rz - 28), (rx + 4, -53, rz + 4)], [4.4, 5], 'aco', 9); cx((9, 9, 60), (rx - 38, -48, 58), 'aco', 1.4); tb(12, 12, 30, (rx - 38, -48, 40), 'latao_m', lados=20); tb(14, 14, 5, (rx - 38, -48, 57), 'latao_e', lados=20)
    # os canos dos lados
    cano([(-104, 8, 62), (-130, 8, 62), (-154, 8, 66), (-162, 8, 86), (-163, 8, 130), (-163, 8, 190), (-163, 8, 252)], 14, 'latao_m', (((-122, 8, 62), (0, r(90), 0)), ((-163, 8, 120), (0, 0, 0)), ((-163, 8, 226), (0, 0, 0)))); tb(20, 20, 7, (-163, 8, 254), 'latao_e', lados=26); tb(16, 16, 1, (-163, 8, 258), 'ferro_v', lados=26)
    volante(-163, -20, 164, 15, 'verm_v', 20); tb(3.4, 3.4, 20, (-163, -10, 164), 'ferro_v', (r(90), 0, 0), 10)
    cano([(158, 10, 0), (158, 10, 40), (152, 10, 62), (130, 10, 68), (104, 10, 68)], 14, 'latao_m', (((158, 10, 24), (0, 0, 0)), ((122, 10, 68), (0, r(90), 0)))); tb(23, 24, 8, (158, 10, 4), 'pedra_le', lados=24)
    # duas alavancas e a placa, sem nada escrito
    for x, t, m in ((-104, 14, 'verm_v'), (-92, -10, 'creme')):
        cv([(x, -50, 27), (x + t, -54, 62)], [2, 1.7], 'ferro_vc', 8); bl(4, (x + t, -54, 64), m, seg=12)
    cx((26, 4, 9), (-98, -51, 30), 'ferro_v', 1)
    # goteira e mato
    na = 34
    for q, m, z in ((30, 'lodo', 0.5), (26, 'agua_viva', 0.9), (13, 'azulejo_c', 1.3)):
        malha([(math.cos(k / na * 6.283) * q * (1.2 + 0.1 * math.sin(k * 0.6)), math.sin(k / na * 6.283) * q * 0.6 * (1 + 0.1 * math.sin(k * 0.9)), z) for k in range(na)], [tuple(range(na))], m, (160, -24, 0), liso=False)
    folhas([(-164 + math.sin(k) * 5, -8, 250 - k * 13, 11 - k * 0.5, 0.85) for k in range(9)] + [(98 + k * 12, -46, 34 - k * 5, 11, 0.75) for k in range(4)] + [(-128 + k * 11, -54, 24 - k * 2, 9, 0.75) for k in range(3)] + [(cxx - 30 + k * 12, cy - 30, 158 + math.sin(k * 1.3) * 3, 9, 0.6) for k in range(4)], 520, 6.6, 5)
    for i in range(5):
        cx((rnd.uniform(8, 14), 9, 6), (rnd.uniform(-130, 120), -72, 3), 'pedra_le', 1, (0, 0, rnd.random() * 3), 0.6)


if __name__ == '__main__':
    P.main()
