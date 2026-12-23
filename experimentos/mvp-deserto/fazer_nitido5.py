"""Rahal: as peças do Verde nas duas versões, a pequena e a nítida (o jeito de montar está em fazer_nitido.py).

    LINHAS=1 python3 fazer_nitido5.py mesa_serra --amostras=11      # só uma
As formas e os quadros vêm de fazer_cenario5.py. As duas versões saem do MESMO modelo, então uma toma o lugar da outra sem pulo:
arte/NOME.png + arte/cenario.json (a que o jogo já procura) e arte/nitido/NOME.png + arte/nitido/cenario.json (o dobro da resolução).
"""
import json
import math
import os
import random
import sys

import fazer_nitido as N
from mathutils import Vector
import fazer_cenario5 as V  # noqa: F401  (registra as 16 peças, os quadros e as cores)
from fazer_nitido import (AQUI, C, D, RAIZ, _n, an, arco, bl, capim, cx, fs, malha, pote, r, racha, tb, tijolos)  # noqa: F401
from fazer_nitido2 import (LETRA, barrica, caixote, corrente, deitadas, escada_mao, grupo, letras, pedrinhas, saco, tabuas)  # noqa: F401
from fazer_nitido3 import engrenagem, rocha  # noqa: F401
from fazer_nitido4 import predio_engolido  # noqa: F401

fs.COR.update({'casca_a': '#7d5f44', 'casca_b': '#654a36', 'casca_c': '#9c7a58', 'casca_f': '#46352a', 'musgo_c': '#86a050', 'musgo_v': '#5f8040', 'cogu': '#c8a070', 'cogu_e': '#9a6e48',
               'palha_1': '#b8a35c', 'palha_2': '#98854a', 'palha_3': '#76673a', 'palha_4': '#cdba78', 'trama': '#8a7844', 'pano_f': '#5c7a4a', 'pano_o': '#c08a3c', 'pano_t': '#a8583c',
               'cabaca': '#f0b048', 'cabaca_c': '#ffe09a', 'ferro_v': '#5a5f58', 'ferro_vc': '#848a80', 'aco': '#b4b8b4', 'aco_c': '#dcdfd8', 'verm_v': '#a8483a', 'verde_farm': '#4a7a64', 'verde_fe': '#345a4c',
               'cruz_d': '#8b9a82', 'creme': '#ddd2ac', 'creme_s': '#b8aa84', 'lona_v': '#8a9668', 'lona_ve': '#6c7850', 'serr': '#dcbc84', 'serr_e': '#c09a62'})
fs.MANCHAS.update({'casca_m': (0.03, [(0.0, 'casca_b'), (0.42, 'casca_a'), (0.66, 'casca_c')]), 'letr_m': (0.06, [(0.0, 'creme_s'), (0.3, 'verde_fe'), (0.42, 'verde_farm')])})
fs.refaz_paleta()
LETRA['C'] = '01111 10000 10000 10000 10000 10000 01111'
PECAS = {}


LOTE = {}    # fios, palhas e cascas: milhares de curvas viram uma malha só por grupo, senão a montagem leva muitos minutos


def peca(nome):
    def deco(f0):
        def f():
            LOTE.clear(); f0()
            for raiz, (v, fc, m) in LOTE.values():
                D.malha(_n(), raiz, v, fc, m)
        q = C.PECAS[nome]
        PECAS[nome] = N.PECAS[nome] = (f, tuple(q[1:5]), q[5])
        return f0
    return deco


def cv(pts, raios, m, lados=7):
    v, f, mt = LOTE.setdefault(RAIZ[0].name, (RAIZ[0], ([], [], [])))[1]; P = [Vector(p) for p in pts]; b = len(v)
    for i, p in enumerate(P):
        d = (P[min(len(P) - 1, i + 1)] - P[max(0, i - 1)]).normalized(); u = d.cross(Vector((0, 1, 0.01))).normalized(); w = d.cross(u)
        for k in range(lados):
            g = k / lados * 6.283; v.append(tuple(p + (u * math.cos(g) + w * math.sin(g)) * raios[i]))
    for i in range(len(P) - 1):
        for k in range(lados):
            q = (k + 1) % lados; f.append((b + i * lados + k, b + i * lados + q, b + (i + 1) * lados + q, b + (i + 1) * lados + k)); mt.append(m)


def suave(pts, raios, n=5):
    """Arredonda o caminho de uma raiz ou galho: devolve mais pontos entre os que foram dados."""
    P = [(*p, q) for p, q in zip(pts, raios)]; P = [P[0]] + P + [P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for k in range(n):
            t = k / n; o.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(4)))
    o.append(P[-1])
    return [p[:3] for p in o], [max(0.3, p[3]) for p in o]


def folhas(copas, n, tam, sem=1, tons=('mata_clara', 'mata', 'mata_escura', 'mata_funda'), miolo=True): D.folhagem(_n(), RAIZ[0], copas, n, tam, sem, tons, miolo)


def monte(x, y, rx, ry, h, m, sem=1):
    """Monte de coisa solta (serragem, terra): escorrido, sem lado de baixo."""
    rnd = random.Random(sem); na, nr = 26, 8; f = [rnd.uniform(0, 6) for _ in range(4)]; v = [(0, 0, h)]
    for j in range(1, nr + 1):
        t = j / nr
        for i in range(na):
            a = i / na * 6.283; b = 1 + 0.07 * math.sin(a * 3 + f[0]) + 0.05 * math.sin(a * 5 + f[1]); v.append((math.cos(a) * rx * t * b, math.sin(a) * ry * t * b, max(0, h * (1 - t) ** 1.25 * (1 + 0.1 * math.sin(a * 4 + f[2] + t * 5)))))
    fc = [(0, 1 + i, 1 + (i + 1) % na) for i in range(na)] + [(1 + (j - 1) * na + i, 1 + j * na + i, 1 + j * na + (i + 1) % na, 1 + (j - 1) * na + (i + 1) % na) for j in range(1, nr) for i in range(na)]
    malha(v, fc, m, (x, y, 0.3))


def tora(q, L, x, y, z, gira, rnd, corte=True):
    """Tora deitada: casca em sulcos, corte claro com os anéis e uma racha, nó e toco de galho."""
    with grupo((x, y, z), (0, 0, r(gira))):
        tb(q, q * 0.97, L, (0, 0, 0), 'casca_m', (0, r(90), 0), 22)
        for k in range(15):   # as placas da casca, só do lado que aparece
            a = r(rnd.uniform(-150, 100)); u = rnd.uniform(-L / 2 + 4, L / 2 - 26); c = rnd.uniform(18, 52); c = min(c, L / 2 - 3 - u)
            cv([(u + c * t / 4, math.cos(a + 0.04 * math.sin(t * 2)) * -q, math.sin(a + 0.04 * math.sin(t * 2)) * q) for t in range(5)], [0.3, 1.2, 1.5, 1.2, 0.3], ('casca_f', 'casca_b', 'casca_c')[k % 3], 5)
        if corte:
            for s in (-1, 1):
                tb(q * 0.95, q * 0.95, 0.8, (s * (L / 2 + 0.3), 0, 0), 'tora_c', (0, r(90), 0), 22)
                for j in range(1, 6):
                    an(q * (0.16 * j + 0.02), 0.45, (s * (L / 2 + 0.8), rnd.uniform(-0.3, 0.3), 0), 'anel_t', (0, r(90), 0))
                a = rnd.uniform(0, 6)
                cv([(s * (L / 2 + 1), 0, 0), (s * (L / 2 + 1), math.cos(a) * q * 0.9, math.sin(a) * q * 0.9)], [0.3, 1], 'tora_e', 4)
        for k in range(2):
            u = rnd.uniform(-L * 0.36, L * 0.36); a = r(rnd.uniform(-20, 60)); p = (u, -math.cos(a) * q, math.sin(a) * q)
            cv([p, (u + 2, p[1] * 1.22, p[2] * 1.22)], [4, 3], 'casca_b', 9); bl(2.6, (u + 2.2, p[1] * 1.23, p[2] * 1.23), 'tora_c', (1, 1, 1), 8)
        for k in range(5):    # musgo e lasca
            u = rnd.uniform(-L * 0.4, L * 0.4); bl(rnd.uniform(3, 6), (u, -q * 0.4, q * 0.9), ('musgo_c', 'musgo_v')[k % 2], (1.5, 0.8, 0.35), 8)


def tufo(x, y, h, n, rnd, larg=5, mats=('mata', 'mata_clara', 'mata_escura')):
    for i in range(n):
        a, b = rnd.uniform(-larg, larg), rnd.uniform(-2, 2); t = h * rnd.uniform(0.55, 1.1); v = rnd.uniform(-0.5, 0.5)
        cv([(x + a, y + b, 0), (x + a + v * t * 0.3, y + b, t * 0.6), (x + a + v * t, y + b - 1, t)], [1.1, 0.9, 0.15], mats[i % len(mats)], 4)


# ---------- a serraria ----------
@peca('mesa_serra')
def mesa_serra():
    """A serra grande com a tora pela metade: bancada com trilho, motor velho com correia, toldo remendado e serragem no chão."""
    rnd = random.Random(501)
    monte(-34, -56, 78, 34, 34, 'serr', 9); monte(-88, -52, 40, 22, 17, 'serr_e', 3); monte(10, -62, 42, 20, 14, 'serr', 5)
    # cavaletes: pés cruzados e travessas
    for x in (-124, -40, 46, 128):
        for y in (-35, 35):
            cx((11, 11, 68), (x, y, 34), 'tora_e', 1.4, (r(-3 if y > 0 else 3), 0, 0), 0.6); cx((15, 15, 4), (x, y * 1.03, 2), 'tabua_e', 0.8)
        cx((7, 66, 7), (x, 0, 20), 'tabua_e', 0.8)
    for x0, x1 in ((-124, -40), (46, 128)):
        for s in (-1, 1):
            cx((math.hypot(x1 - x0, 44), 3, 6), ((x0 + x1) / 2, -42 + (s > 0) * 2, 34), 'tabua', 0.6, (0, r(s * 27), 0), 0.3)
    cx((290, 5, 12), (0, -43, 64), 'tabua_e', 1); cx((290, 5, 12), (0, 43, 64), 'tabua_e', 1)
    for k in range(9):   # o tampo, tábua por tábua, com a fenda da serra no meio
        y = -39 + k * 9.8
        for a, b in (((-148, -88), (20, 148)) if k == 3 else ((-148, 148),)):
            cx((b - a + rnd.uniform(-5, 3), 9.2, 5), ((a + b) / 2, y, 71 + rnd.uniform(-0.6, 0.6)), ('tabua', 'tora', 'tabua', 'tora_e')[(k * 5) % 4], 0.7, (0, 0, r(rnd.uniform(-0.4, 0.4))), 0.5)
    for x in (-140, -90, 60, 140):
        for y in (-38, 38):
            bl(1.3, (x, y, 74.4), 'ferro_vc', seg=6)
    # o trilho e o carrinho que empurra a tora
    for y in (-14, 30):
        cx((178, 2.6, 4), (58, y, 76), 'ferro_v', 0.4); cx((178, 1, 1.2), (58, y - 1, 78.4), 'aco', 0.2)
    for x in (30, 116):
        cx((20, 52, 5), (x, 8, 80), 'verm_v', 1)
        for y in (-14, 30):
            tb(5, 5, 4, (x, y - 3, 79), 'ferro_v', (r(90), 0, 0), 14)
        cv([(x, -20, 82), (x, -22, 98), (x, -17, 112), (x, -8, 118)], [2, 2, 1.8, 0.8], 'ferro_v', 7)
    tora(23, 172, 76, 8, 105, 0, rnd)
    cx((74, 1.6, 40), (-18, -8, 104), 'tora_c', 0.5)            # a face já serrada, clara
    for k in range(6):
        cv([(-54 + t * 12, -9, 88 + k * 6.4 + math.sin(t + k) * 1.1) for t in range(7)], [0.5] * 7, 'anel_t', 4)
    # o disco
    with grupo((-34, -13, 86), (r(90), 0, 0)):
        tb(50, 50, 2.4, (0, 0, 0), 'aco', lados=48)
        for q, m in ((45, 'aco_c'), (30, 'ferro_vc')):
            an(q, 0.6, (0, 0, 1.3), m)
        for k in range(30):
            a = k / 30 * 6.283; malha([(math.cos(a) * 49, math.sin(a) * 49, 1.1), (math.cos(a + 0.19) * 49, math.sin(a + 0.19) * 49, 1.1), (math.cos(a + 0.02) * 58, math.sin(a + 0.02) * 58, 0.4), (math.cos(a) * 49, math.sin(a) * 49, -1.1), (math.cos(a + 0.19) * 49, math.sin(a + 0.19) * 49, -1.1)],
                                      [(0, 1, 2), (3, 2, 4), (0, 2, 3), (1, 4, 2)], 'aco_c', liso=False)
        for k in range(4):
            a = k * 1.57 + 0.5; tb(4, 4, 3, (math.cos(a) * 26, math.sin(a) * 26, 0.2), 'ferro_v', lados=12)
        tb(12, 12, 6, (0, 0, 2), 'ferro_v', lados=20); tb(6, 6, 6, (0, 0, 6), 'latao', lados=6)
    cv([(-90, -13, 100), (-84, -13, 128), (-62, -13, 146), (-34, -13, 149), (-12, -13, 142)], [2.6] * 5, 'verm_v', 8)   # o guarda-lâmina, torto
    # o motor: tambor de ferro, volante e a correia que atravessa por baixo
    with grupo((-168, 6, 0)):
        for y in (-22, 22):
            cx((58, 8, 8), (0, y, 5), 'tora_e', 1, dobra=0.5)
        cx((44, 44, 30), (0, 0, 24), 'verde_farm', 2.4); tb(17, 17, 46, (0, 0, 48), 'verde_fe', (0, r(90), 0), 20)
        for k in range(7):
            an(17.4, 1.3, (-18 + k * 6, 0, 48), 'ferro_v', (0, r(90), 0))
        cv([(-14, 8, 62), (-14, 8, 88), (-20, 8, 100)], [3.6, 3.6, 4.2], 'ferrugem', 9); an(4.4, 1, (-20, 8, 100), 'ferro_v', (0, r(-30), 0))
        tb(6, 6, 9, (12, -4, 68), 'latao', lados=12)
        with grupo((4, -28, 40), (r(90), 0, 0)):
            an(25, 3.4, (0, 0, 0), 'ferro_v'); tb(6, 6, 9, (0, 0, 0), 'ferro_vc', lados=12)
            for k in range(5):
                cx((46, 3.4, 3), (0, 0, 0), 'ferro_v', 0.4, (0, 0, r(k * 72)))
        cx((10, 1.2, 14), (8, -23, 24), 'creme', 0.4)
    for z0, z1 in ((64, 97), (16, 76)):
        cv([(-164, -31, z0), (-120, -25, (z0 * 2 + z1) / 3), (-34, -19, z1)], [1.7] * 3, 'carvao', 5)
    # toldo de lona remendada em quatro varas
    for x, y, h in ((-6, 48, 168), (160, 48, 164), (-6, -2, 0), (160, -40, 146)):
        if h:
            cv([(x, y, 0), (x + 2, y, h * 0.5), (x - 1, y, h)], [3.4, 3, 2.4], 'tora_e', 8); an(3.4, 0.9, (x - 1, y, h - 5), 'corda_v')
    nx, ny = 26, 14
    v = [(-14 + 182 * i / nx, 52 - 58 * j / ny, 166 - 5 * j / ny - 7 * math.sin(i / nx * math.pi) * math.sin(j / ny * math.pi) + 0.9 * math.sin(i * 1.3 + j)) for j in range(ny + 1) for i in range(nx + 1)]
    f = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    malha(v, f, ['lona_ve' if (i // 4) % 2 else 'lona_v' for j in range(ny) for i in range(nx)])
    for x, y, m in ((40, 22, 'pano_o'), (112, 12, 'pano_t')):
        cx((22, 15, 0.8), (x, y, 166 - 4.5 - (52 - y) / 11), m, 0.3, (r(5), 0, r(8)))
    for i in range(22):   # a barra rasgada da frente
        cx((8, 1, rnd.uniform(5, 12)), (-10 + i * 8.3, -6.6, 157), 'lona_ve' if (int(i * 8.3 / 28)) % 2 else 'lona_v', 0.3, (0, 0, r(rnd.uniform(-5, 5))))
    cv([(160, -40, 146), (166, -20, 152), (168, -6, 160)], [0.8] * 3, 'corda_v', 5)
    # em volta: tábuas serradas, machado, serrote pendurado, lascas
    for k in range(6):
        cx((104 - k * 3, 26, 4), (118 + rnd.uniform(-3, 3), -70, 3 + k * 4.6), 'tora_c' if k % 2 else 'serr', 0.6, (0, 0, r(rnd.uniform(-2.5, 2.5))), 0.4)
    tb(19, 17, 24, (-140, -74, 12), 'casca_m', lados=18); tb(16, 16, 1, (-140, -74, 24.2), 'tora_c', lados=18)
    for q in (4, 8, 12):
        an(q, 0.4, (-140, -74, 24.8), 'anel_t')
    cv([(-138, -74, 28), (-122, -78, 48), (-112, -80, 62)], [1.8, 1.7, 2], 'tabua', 7); malha([(-145, -73, 34), (-134, -76, 40), (-131, -76, 28), (-146, -74, 23)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'aco', liso=False)
    cx((52, 0.8, 9), (96, -47, 52), 'aco', 0.3, (0, r(5), 0)); cx((13, 2.6, 13), (126, -47, 50), 'verm_v', 1.4, (0, r(5), 0))
    for i in range(70):
        x, y = rnd.uniform(-150, 160), rnd.uniform(-98, -50); cx((rnd.uniform(3, 9), rnd.uniform(1.5, 3), 1), (x, y, 1 + max(0, 12 - abs(x + 30) * 0.2)), ('serr', 'tora_c', 'serr_e')[i % 3], 0.2, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3))
    for x, y in ((-196, -30), (-182, -44), (186, -44), (178, 0), (60, -92), (-60, -96)):
        tufo(x, y, 13, 9, rnd)


# ---------- a Cidade engolida ----------
def entrada(x, larg, alt, rnd, F=-75):
    """Vão escuro com batente gasto, a folha da porta caída para dentro, o mato aberto a facão e degraus."""
    cx((larg, 8, alt), (x, F - 1, alt / 2), 'porta_escura', 0.6)
    for s in (-1, 1):
        for k in range(int(alt / 12) + 1):
            cx((11 + rnd.uniform(-1.4, 1.4), 13, 11.3), (x + s * (larg / 2 + 4), F - 3, 6 + k * 12), rnd.choice(('ruina', 'ruina', 'ruina_m', 'ruina_escura')), 1, dobra=0.4)
    cx((larg + 28, 15, 11), (x, F - 3, alt + 9), 'ruina', 1.4, (0, r(-1.2), 0), 0.8); cx((larg + 34, 18, 4), (x, F - 4, alt + 16), 'ruina_escura', 0.8)
    with grupo((x + larg * 0.16, F - 6, alt * 0.47), (0, r(9), 0)):     # a folha que ficou, torta
        tabuas(-larg * 0.27, larg * 0.27, 0, -alt * 0.46, alt * 0.44, rnd, 6, ('tabua', 'tabua_e', 'tora_e'), 2.2)
        for z in (-alt * 0.3, alt * 0.28):
            cx((larg * 0.52, 1.6, 5), (0, -1.6, z), 'tabua_e', 0.4)
        an(2.6, 0.6, (-larg * 0.2, -2.6, 0), 'latao', (r(90), 0, 0))
    for k in range(3):
        cx((larg + 34 - k * 9, 15, 5), (x + rnd.uniform(-1, 1), F - 25 + k * 7, 2.5 + k * 4.4), ('ruina_escura', 'ruina', 'ruina_m')[k], 1, dobra=0.6)
    for i in range(16):
        cv([(x + rnd.uniform(-larg * 0.6, larg * 0.6), F - rnd.uniform(27, 36), 0.8), (x + rnd.uniform(-larg * 0.6, larg * 0.6), F - rnd.uniform(30, 40), 1.2)], [0.8, 0.3], ('mata', 'mata_escura', 'palha_2')[i % 3], 4)


@peca('predio_farmacia')
def predio_farmacia():
    """A farmácia: letreiro verde com a cruz, vitrine quebrada com vidros de remédio, toldo rasgado e balança enferrujada."""
    predio_engolido(((1, 2),), (-46, 46))
    rnd = random.Random(502); F = -75
    entrada(0, 58, 104, rnd)
    # letreiro caído de um lado
    with grupo((2, F - 11, 143), (0, r(-4), 0)):
        cx((178, 6, 32), (0, 0, 0), 'letr_m', 1.4, dobra=0.5)
        for z in (-15.4, 15.4):
            cx((182, 8, 2.6), (0, 0, z), 'creme_s', 0.5)
        for s in (-1, 1):
            cx((2.6, 8, 33), (s * 90, 0, 0), 'creme_s', 0.5)
        letras('FARMA   IA', 21, -3.6, 0, 2.55, 'creme')
        with grupo((-70, -4, 0), (0, r(0), 0)):
            tb(12.5, 12.5, 2, (0, 0, 0), 'creme', (r(90), 0, 0), 24); cx((5.4, 2, 17), (0, -1.6, 0), 'verm_v', 0.4); cx((17, 2.4, 5.4), (0, -1.6, 0), 'verm_v', 0.4)
        with grupo((48, -6, -2), (0, r(17), 0)):   # a letra que soltou de um prego
            letras('C', 0, 0, 0, 2.55, 'creme')
        for i in range(7):   # ferrugem escorrida
            x = rnd.uniform(-86, 86); cx((1.6, 1, rnd.uniform(6, 15)), (x, -3.4, rnd.uniform(-9, 6)), 'ferrugem', 0.3)
    corrente((86, F - 11, 156), (92, F - 6, 178), 0, g=0.9); corrente((-84, F - 11, 170), (-86, F - 6, 178), 0, g=0.9)
    # cruz de ferro saindo da parede, com o vidro que sobrou
    cv([(118, F, 206), (118, F - 26, 206)], [1.6, 1.6], 'ferro_v', 7)
    with grupo((118, F - 26, 194), (0, r(7), 0)):
        for w, h in ((9, 28), (28, 9)):
            cx((w + 3, 6, h + 3), (0, 0, 0), 'ferro_v', 1)
        for w, h in ((9, 28), (28, 9)):
            cx((w - 1, 7.4 + (w > h) * 0.4, h - 1), (0, 0, 0), 'verm_v', 0.6)
        cx((6, 8.2, 8), (0, 0, 9), 'creme', 0.4)
    # as duas vitrines, no térreo, uma de cada lado da porta
    for s, x in ((-1, -80), (1, 80)):
        cx((66, 9, 62), (x, F - 2, 53), 'verde_fe', 1.2); cx((58, 9, 54), (x, F - 3, 53), 'porta_escura', 0.6)
        for z in (31, 54):
            cx((58, 7, 2.4), (x, F - 6, z), 'tabua', 0.4, (0, r(rnd.uniform(-1.5, 1.5) if z < 40 else s * 5), 0))
        for z0 in (32, 55):
            for i in range(8):
                if rnd.random() < 0.3:
                    continue
                u = x - 24 + i * 6.8; h = rnd.uniform(6, 13); q = rnd.uniform(1.9, 2.9); m = ('frasco_a', 'frasco_b', 'frasco_c', 'creme', 'azulejo')[rnd.randrange(5)]; z = z0 + 1 + (s * 5 / 57.3 * (x - u) if z0 > 40 else 0)
                tb(q, q, h, (u, F - 8.6, z + h / 2), m, lados=10); tb(q * 0.45, q * 0.45, 2.4, (u, F - 8.6, z + h + 1), m, lados=8); bl(q * 0.6, (u, F - 8.6, z + h + 2.6), 'tabua_e', seg=6)
                cx((q * 1.5, 0.8, h * 0.35), (u, F - 8.6 - q, z + h * 0.42), 'creme', 0.2)
        for w, h, a, b in ((66, 4, 0, 30), (66, 4, 0, -30), (4, 62, 31, 0), (4, 62, -31, 0)):
            cx((w, 5, h), (x + a, F - 9, 53 + b), 'verde_farm', 0.8)
        for i in range(9):   # o vidro que ficou preso na moldura
            u = x + rnd.uniform(-28, 28); c = rnd.choice((-1, 1)); z = 53 + c * 28; malha([(u - 5, F - 10.4, z), (u + 6, F - 10.4, z), (u + rnd.uniform(-4, 4), F - 10.4, z - c * rnd.uniform(8, 18))], [(0, 1, 2), (2, 1, 0)], ('vidro', 'vidro_raio')[i % 2], liso=False)
        # toldinho listrado em farrapos
        for i in range(11):
            u = x - 33 + i * 6.6; L = rnd.uniform(15, 25)
            if (i + s) % 7 == 3:
                L = 8
            cx((6.4, L, 1.4), (u, F - 8 - L * 0.42, 96 - L * 0.24), 'creme' if i % 2 else 'verde_farm', 0.3, (r(28), 0, 0), 0.6)
        cv([(x - 36, F - 6, 101), (x + 36, F - 6, 101)], [1.6, 1.6], 'ferro_v', 7)
        for q in (-34, 34):
            cv([(x + q, F - 6, 100), (x + q, F - 27, 88)], [1, 1], 'ferro_v', 5)
    # do lado de fora: a balança de pesar gente, caixotes de remédio, frascos quebrados
    with grupo((52, F - 34, 0), (0, 0, r(-12))):
        cx((26, 24, 5), (0, 0, 2.5), 'ferro_v', 1.4); cx((22, 18, 1.4), (0, -2, 5.6), 'ferrugem', 0.4); tb(2.6, 2.2, 52, (0, 9, 30), 'verm_v', lados=10)
        tb(11, 11, 5, (0, 7, 60), 'verm_v', (r(90), 0, 0), 22); tb(9, 9, 1, (0, 4, 60), 'creme', (r(90), 0, 0), 22); cx((0.9, 1, 7.4), (2, 3.2, 62.6), 'carvao', 0.1, (0, r(35), 0)); an(10.4, 1, (0, 4.6, 60), 'latao', (r(90), 0, 0))
        for k in range(8):
            a = k * 0.785; cx((0.7, 0.8, 2), (math.cos(a) * 7.4, 3.3, 60 + math.sin(a) * 7.4), 'carvao', 0.1, (0, -a + 1.57, 0))
    caixote(-62, F - 30, 0, 22, 14); caixote(-84, F - 26, 0, 18, -8, 'tora_c', 'tabua')
    cx((8, 0.8, 2.6), (-62, F - 43, 11), 'verm_v', 0.1, (0, 0, r(14))); cx((2.6, 0.8, 8), (-62, F - 43, 11), 'verm_v', 0.1, (0, 0, r(14)))
    for x, m in ((-66, 'frasco_a'), (-59, 'frasco_b'), (-84, 'frasco_c')):
        z = 22 if x > -80 else 18; tb(2.6, 2.6, 8, (x, F - 32, z + 4), m, lados=10); tb(1.2, 1.2, 3, (x, F - 32, z + 9), 'tabua_e', lados=8)
    for i in range(18):
        x = rnd.uniform(-110, 110); malha([(0, 0, 0), (rnd.uniform(3, 6), 0, 1), (rnd.uniform(0, 3), -3, 2.4)], [(0, 1, 2), (2, 1, 0)], ('vidro_raio', 'frasco_a', 'vidro')[i % 3], (x, F - rnd.uniform(24, 46), 0.8), liso=False)
    # a caixa do alto: propaganda desbotada, tijolo à mostra e um respiro
    T = -54
    for w, h in ((17, 46), (46, 17)):
        cx((w, 1 + (w > h) * 0.2, h), (-92, T - 0.4, 306), 'cruz_d', 0.3)
    an(31, 1.3, (-92, T - 0.6, 306), 'cruz_d', (r(90), 0, 0))
    for a in ((-30, 324, 4, 3), (-116, 282, 2, 2), (-52, 286, 2, 3)):
        tijolos(*a, T, rnd, lim=(-126, -14))
    racha(-44, 334, T, rnd, 'ruina_escura', 7); racha(-108, 330, T, rnd, 'ruina_escura', 5)
    cx((122, 84, 5), (-70, 6, 339), 'ruina_m', 1.4, (0, r(4), 0), 0.8)
    # a mata que voltou por cima do que foi mexido
    copas = [(-98 + math.sin(k) * 5, F - 14, 166 - k * 11, 11 - k * 0.5, 0.85) for k in range(9)] + [(100 - k * 8, F - 14, 163 + k * 2, 8, 0.7) for k in range(3)] + [(-46 - k * 10, F - 14, 160 + math.sin(k) * 2, 9, 0.7) for k in range(6)]
    copas += [(x, F - 20, 6, rnd.uniform(9, 14), 0.8) for x in (-122, -108, 104, 118, 128)]
    copas += [(-22 - k * 13, T - 4, 340 - k * 1 + math.sin(k) * 3, 13 - k, 0.7) for k in range(5)] + [(-16 + math.sin(k) * 3, T - 5, 336 - k * 11, 12 - k, 0.8) for k in range(5)]
    folhas(copas, 560, 6.4, 12)
    for x, y in ((-40, F - 40), (30, F - 46), (90, F - 44), (-104, F - 40), (124, F - 34)):
        tufo(x, y, 13, 9, rnd)


# ---------- a árvore dos da Folha ----------
def cabaca(x, y, z, rnd, fio=20):
    """Luz de cabaça furada, pendurada."""
    cv([(x, y, z + fio), (x + 0.6, y, z + 8)], [0.7, 0.7], 'corda_v', 5); bl(7, (x, y, z), 'cabaca', (1, 1, 1.05), 14); bl(4, (x, y, z + 7), 'cabaca', seg=10)
    for a in (-2.2, -1.57, -0.9):
        for c in (-2.6, 1.2):
            bl(1.4, (x + math.cos(a) * 6.6, y + math.sin(a) * 6.6, z + c), 'cabaca_c', seg=6)
    an(3.4, 0.8, (x, y, z + 5), 'corda_v')


def casa_folha(x, y, z, q, sem, pano):
    """Casa redonda de palha na sua plataforma: esteio, assoalho, corda, parede trançada, telhado em camadas."""
    rnd = random.Random(sem); y1 = y + 8; qp = q * 0.62
    for k in range(7):    # mãos-francesas por baixo, puxando para o tronco
        a = 3.4 + k * 0.42; cv([(x + math.cos(a) * q * 0.86, y + math.sin(a) * q * 0.86, z - 4), (x + math.cos(a) * q * 0.35, y + math.sin(a) * q * 0.3 + 10, z - 46)], [3.4, 4.2], 'casca_b', 7)
    tb(q * 0.98, q, 5, (x, y, z - 2), 'tabua_e', lados=36)
    n = int(q * 2 / 7.4)
    for i in range(n):    # assoalho em tábuas que passam um pouco da borda
        u = -q + (i + 0.5) * 2 * q / n; c = math.sqrt(max(0, q * q - u * u)) + rnd.uniform(0, 4); cx((2 * q / n - 0.7, 2 * c, 4), (x + u, y, z + 3), ('tabua', 'tora', 'tabua', 'tabua_e')[rnd.randrange(4)], 0.6, dobra=0.4)
        cx((2 * q / n - 1, 2, 5), (x + u, y - c, z + 1.4), 'tabua_e', 0.4)
    m = 15
    for j in range(m):
        a = j / m * 6.283 + 0.2; px, py = x + math.cos(a) * q * 0.95, y + math.sin(a) * q * 0.95; cv([(px, py, z), (px + rnd.uniform(-1, 1), py, z + 27)], [2, 1.7], 'casca_c' if j % 2 else 'casca_a', 7); an(2.4, 0.7, (px, py, z + 23), 'corda_v')
        b = a + 6.283 / m; ex, ey = x + math.cos(b) * q * 0.95, y + math.sin(b) * q * 0.95
        for h, cai in ((23, 4), (13, 3)):
            cv([(px + (ex - px) * t / 4, py + (ey - py) * t / 4, z + h - cai * math.sin(t / 4 * math.pi)) for t in range(5)], [0.9] * 5, 'corda_v', 5)
    H = 56
    tb(qp, qp * 0.97, H, (x, y1, z + 5 + H / 2), 'palha_3', lados=32)
    nr = int(qp * 1.15)   # a parede: varas em pé e trança
    for i in range(nr):
        a = 3.3 + i / nr * 5.9 - 0.25
        if abs((a - 4.712)) < 0.27:
            continue
        cv([(x + math.cos(a) * qp, y1 + math.sin(a) * qp, z + 5), (x + math.cos(a) * qp * 0.98, y1 + math.sin(a) * qp * 0.98, z + 5 + H)], [1.5, 1.3], ('palha_2', 'palha_1', 'trama')[i % 3], 5)
    for k, zz in enumerate((12, 26, 40, 54)):
        for s in (-1, 1):
            cv([(x + math.cos(a) * (qp + 1.6), y1 + math.sin(a) * (qp + 1.6), z + 5 + zz) for a in [4.712 + s * (0.3 + t * 0.24) for t in range(7)]], [1.4] * 7, 'casca_c' if k % 2 else 'trama', 5)
    w = qp * 0.27     # a porta: vão morno, batente e cortina
    arco(w * 2 + 7, 47, 5, (x, y1 - qp - 0.6, z + 5), 'casca_a'); arco(w * 2, 42, 7, (x, y1 - qp - 0.8, z + 5), 'luz_q'); arco(w * 1.6, 30, 8, (x, y1 - qp - 0.8, z + 5), 'porta_escura')
    for i in range(5):
        cx((w * 0.36, 1, 30 + (i % 2) * 3), (x - w + 1 + i * w * 0.3, y1 - qp - 5.4 - (i % 2) * 0.7, z + 30), pano if i % 2 else 'creme', 0.3, (0, r(-2 - i * 2), 0), 0.5)
    for s in (-1, 1):     # janelinha redonda
        a = 4.712 + s * 0.78; px, py = x + math.cos(a) * (qp + 1), y1 + math.sin(a) * (qp + 1)
        if qp > 38:
            tb(6.4, 6.4, 2, (px, py, z + 38), 'luz_q', (r(90), 0, a + 1.57), 14); an(6.6, 1.3, (px, py, z + 38), 'casca_a', (r(90), 0, a + 1.57))
    zt = z + 5 + H - 6; qt = q * 1.0; ht = q * 0.98     # o telhado: camadas de palha, uma por cima da outra
    tb(qt * 0.95, 4, ht, (x, y1, zt + ht / 2 + 2), 'palha_3', lados=32)
    cam = 6
    for c in range(cam):
        t0 = c / cam; R0 = qt * (1.04 - t0 * 0.98); z0 = zt + ht * t0; comp = ht / cam * 1.9; nn = max(9, int(R0 * 1.25))
        for i in range(nn):
            a = 3.0 + i / nn * 6.283 + rnd.uniform(-0.02, 0.02)
            if math.sin(a) > 0.5:
                continue
            j = rnd.uniform(-2.5, 2.5); dr = qt * 0.98 / ht * comp
            cv([(x + math.cos(a) * (R0 + 2), y1 + math.sin(a) * (R0 + 2), z0 - 5 + j), (x + math.cos(a) * (R0 - dr * 0.45), y1 + math.sin(a) * (R0 - dr * 0.45), z0 + comp * 0.5 + 2), (x + math.cos(a) * max(1, R0 - dr), y1 + math.sin(a) * max(1, R0 - dr), z0 + comp)], [1.1, 2.6, 1.4], ('palha_1', 'palha_2', 'palha_4', 'palha_1', 'palha_3')[rnd.randrange(5)], 4)
    an(qt * 0.2, 1.4, (x, y1, zt + ht * 0.84), 'corda_v'); cv([(x, y1, zt + ht - 4), (x + 1, y1, zt + ht + 16)], [3, 0.8], 'casca_c', 6)
    malha([(0, 0, 0), (13, 0, 3), (17, 0, 9), (12, 0, 11), (3, 0, 8)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 'pano_f', (x + 1, y1, zt + ht + 5), liso=False)
    for k in range(4):    # folhas que nascem no telhado
        a = rnd.uniform(3.5, 5.9); t = rnd.uniform(0.15, 0.6); R0 = qt * (1.04 - t); bl(rnd.uniform(3, 6), (x + math.cos(a) * R0, y1 + math.sin(a) * R0, zt + ht * t + 3), ('musgo_c', 'musgo_v')[k % 2], (1.3, 1, 0.5), 8)
    cabaca(x + q * 0.74, y - q * 0.62, z + 34, rnd); cv([(x + q * 0.6, y1 - q * 0.6, zt), (x + q * 0.74, y - q * 0.62, z + 54)], [0.8, 0.8], 'corda_v', 5)
    pote(x - q * 0.62, y - q * 0.5, 15, 6.4, 'barro_v', 'creme', z + 5); pote(x - q * 0.42, y - q * 0.68, 10, 4.6, 'jarro', None, z + 5)


def ponte(a, b, rnd, cai=26):
    """Ponte de tábua e corda, com a rede do lado."""
    L = math.dist(a, b); n = max(8, int(L / 9.5)); d = [(b[i] - a[i]) for i in range(3)]; g = math.atan2(d[1], d[0])
    P = lambda t: (a[0] + d[0] * t, a[1] + d[1] * t, a[2] + d[2] * t - math.sin(t * math.pi) * cai)
    for j in range(n):
        t = (j + 0.5) / n; p = P(t); q = P(t + 0.01); inc = -math.atan2(q[2] - p[2], math.hypot(q[0] - p[0], q[1] - p[1]))
        if rnd.random() > 0.05:
            cx((L / n * 0.8, 32 + rnd.uniform(-3, 3), 3.4), p, ('tabua', 'tora', 'tabua_e')[rnd.randrange(3)], 0.6, (0, inc, g + r(rnd.uniform(-3, 3))), 0.4)
    px, py = -math.sin(g) * 16, math.cos(g) * 16
    for s in (-1, 1):
        for h, q in ((0, 1.5), (13, 1), (25, 1.8)):
            cv([(P(t / 12)[0] + px * s, P(t / 12)[1] + py * s, P(t / 12)[2] + h) for t in range(13)], [q] * 13, 'corda_v', 5)
        for t in range(1, n, 2):
            p, q = P(t / n), P((t + 1) / n); cv([(p[0] + px * s, p[1] + py * s, p[2]), (q[0] + px * s, q[1] + py * s, q[2] + 25)], [0.7, 0.7], 'corda_v', 4)


def cipo(x, y, z, L, rnd, flor=False):
    n = max(5, int(L / 22)); f = rnd.uniform(0, 6)
    P = [(x + math.sin(k * 0.7 + f) * 6, y + math.cos(k * 0.5 + f) * 3, z - L * k / n) for k in range(n + 1)]
    cv(P, [2.6 - 1.4 * k / n for k in range(n + 1)], ('mata_escura', 'casca_f')[rnd.random() < 0.4], 5)
    folhas([(p[0], p[1] - 1, p[2], rnd.uniform(6, 10), 0.9) for p in P], 420, 7, int(x) % 97, miolo=False)
    if flor:
        for p in P[1::2]:
            bl(2.6, (p[0] + 3, p[1] - 7, p[2]), 'flor', (1, 0.7, 1), 7)


@peca('arvore_mae')
def arvore_mae():
    """A Trepadeira: a árvore mais velha do Verde, crescida em volta de uma torre. No alto, as casas dos da Folha e as pontes entre elas."""
    fs.CAM_D = 1300
    rnd = random.Random(503)
    # a torre engolida: um pedaço de parede com janela ainda aparece entre as raízes
    for j in range(13):
        for i in range(9):
            a = 4.0 + i * 0.19 + (j % 2) * 0.09; R = 92 - j * 1.2
            if j > 9 and rnd.random() < 0.45 or abs(a - 4.75) < 0.2 and 4 < j < 10:
                continue
            cx((17, 9, 12.4), (math.cos(a) * R, math.sin(a) * R * 0.95, 34 + j * 13.4), rnd.choice(('ruina', 'ruina', 'ruina_m', 'ruina_escura')), 1.6, (0, 0, a + 1.571), 0.7)
    with grupo((3.4, -92, 86), (0, 0, 0)):
        arco(37, 74, 8, (0, 2, 0), 'ruina_escura'); arco(26, 66, 10, (0, 0, 2), 'porta_escura'); cx((40, 15, 5), (0, -2, -1), 'ruina', 1)
        for x in (-6, 4):
            cx((1.8, 2, 54), (x, -5, 30), 'ferrugem', 0.3)
    # o tronco
    eixo = [(0, 0, 0), (-8, 4, 160), (10, 0, 340), (-6, 6, 520), (20, 0, 700), (6, 20, 900)]; raio = [104, 82, 74, 68, 52, 22]
    def T(z):
        i = min(4, max(0, sum(z >= p[2] for p in eixo) - 1)); a, b = eixo[i], eixo[i + 1]; t = (z - a[2]) / (b[2] - a[2]); t = max(0, min(1, t))
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, raio[i] + (raio[i + 1] - raio[i]) * t
    cv([(T(z)[0], T(z)[1], z) for z in range(0, 901, 50)], [T(z)[2] for z in range(0, 901, 50)], 'casca_m', 28)
    for i in range(64):   # a casca: fitas que sobem torcendo
        a0 = 3.0 + rnd.random() * 3.5; z0 = rnd.uniform(60, 560); L = rnd.uniform(90, 260); n = 9; m = ('casca_f', 'casca_b', 'casca_c', 'casca_c', 'casca_b')[i % 5]; tw = 0.0016
        P, Q = [], []
        for k in range(n):
            z = min(700, z0 + L * k / (n - 1)); x, y, R = T(z); a = a0 + (z - z0) * tw + 0.05 * math.sin(k * 1.3 + i); P.append((x + math.cos(a) * R * 0.99, y + math.sin(a) * R * 0.99, z)); Q.append(max(0.5, (6.6 if m == 'casca_c' else 4.6) * math.sin((k + 0.4) / (n - 0.2) * math.pi)))
        if any(p[2] < 250 and abs(p[0] - 3) < 46 for p in P):
            continue
        cv(P, Q, m, 6)
    # as raízes em pé, feito tábua, e as que abraçam a torre
    for i in range(17):
        a = i / 17 * 6.283 + rnd.uniform(-0.12, 0.12)
        if abs(a - 4.712) < 0.24:
            continue
        L = rnd.uniform(170, 250); ca, sa = math.cos(a), math.sin(a) * 0.6; h = rnd.uniform(130, 230); g = rnd.uniform(-0.18, 0.18); m = ('casca_m', 'casca_b', 'casca_a')[i % 3]
        P = [(ca * 74, sa * 88, h), (ca * 100, sa * 116, h * 0.5), (math.cos(a + g * 0.5) * L * 0.72, math.sin(a + g * 0.5) * 0.6 * L * 0.72, 26), (math.cos(a + g) * L, math.sin(a + g) * 0.6 * L, 3)]
        cv(*suave(P, [15, 23, 15, 4]), m, 12)
        cv(*suave([(p[0], p[1] - (6 if k < 3 else 1), p[2] + (16, 20, 13, 3)[k]) for k, p in enumerate(P)], [2, 5, 4, 1]), 'casca_c', 6)
        if i % 2:
            cv([P[2], (P[2][0] * 1.15 + 20 * (1 if ca > 0 else -1), P[2][1] - 10, 10), (P[2][0] * 1.32 + 24 * (1 if ca > 0 else -1), P[2][1] - 14, 1)], [9, 6, 2], 'casca_b', 7)
        for k in range(3):
            t = rnd.uniform(0.2, 0.9); bl(rnd.uniform(7, 13), (P[1][0] + (P[2][0] - P[1][0]) * t, P[1][1] + (P[2][1] - P[1][1]) * t - 6, P[1][2] + (P[2][2] - P[1][2]) * t + 14), ('musgo_c', 'musgo_v')[k % 2], (1.4, 1, 0.45), 9)
    for x0, s in ((-52, 1), (56, -1), (-30, 1)):   # raiz aérea por cima das pedras
        W = [(x0 * 0.9, -62, 330), (x0 + s * 13, -92, 232), (x0 - s * 7, -101, 146), (x0 + s * 5, -110, 64), (x0 - s * 22, -140, 2)]
        cv(*suave(W, [5, 11, 9, 11, 4]), 'casca_m', 11); cv(*suave([(a - 3, b - 8, c + 3) for a, b, c in W], [1, 3.4, 2.6, 3.4, 1]), 'casca_c', 6)
        cv(*suave([W[3], (x0 + s * 26, -132, 24), (x0 + s * 34, -150, 1)], [8, 6, 2]), 'casca_b', 8)
    for i in range(12):   # orelhas-de-pau em escada
        a = 3.75 + (i % 2) * 0.12 + i * 0.012; z = 236 + i * 19; x, y, R = T(z); q = rnd.uniform(8, 14)
        for dz, m, c in ((0, 'cogu_e', 1), (2.6, 'cogu', 0.92)):
            tb(q * c, q * c * 0.9, 3, (x + math.cos(a) * R, y + math.sin(a) * R, z + dz), m, lados=14)
    hera = []
    for i in range(9):     # a hera que sobe pelo tronco
        a = 3.3 + i * 0.34 + rnd.uniform(-0.1, 0.1); z0 = rnd.uniform(150, 420)
        for k in range(rnd.randrange(6, 13)):
            z = z0 + k * 12; x, y, R = T(z); b = a + math.sin(k * 0.6 + i) * 0.13; hera.append((x + math.cos(b) * R, y + math.sin(b) * R - 2, z, rnd.uniform(7, 14) * (1 - k / 22), 0.95))
    folhas(hera, 420, 8, 77, miolo=False)
    # a galharia
    galhos = [(-420, -40, 640), (420, -20, 690), (-250, -90, 830), (260, -80, 860), (0, 40, 960), (-460, 20, 800), (460, 30, 850)]
    for i, (x, y, z) in enumerate(galhos):
        P = [(0, 0, 480 + i * 24), (x * 0.22, y * 0.3, 520 + i * 27), (x * 0.45, y * 0.5, 565 + i * 32), (x * 0.75, y * 0.8, (565 + i * 32) * 0.4 + z * 0.6), (x, y, z)]; cv(P, [44, 34, 27, 19, 9], 'casca_m', 14)
        for k in range(5):
            f = k * 0.5 - 1.2; cv([(p[0], p[1] - math.cos(f) * q, p[2] + math.sin(f) * q) for p, q in zip(P, (43, 34, 27, 19, 9))], [2, 3.4, 3, 2, 0.8], ('casca_c', 'casca_f', 'casca_b')[k % 3], 5)
        for k in range(3):
            a, b = P[2 + k // 2], P[min(4, 2 + k // 2 + 1)]; f = (0, 0.5, 0.2)[k]; bx, by, bz = (a[n] + (b[n] - a[n]) * f for n in range(3)); s = 1 if x > 0 else -1
            cv(*suave([(bx, by, bz), (bx + s * 22, by - 12, bz + 34), (bx + s * 40, by - 16, bz + 80), (bx + s * 52, by - 8, bz + 135)], [12, 10, 7, 3]), 'casca_b', 9)
    # a copa de trás
    copas = []
    for x, y, z in galhos:
        for _ in range(6):
            copas.append((max(-480, min(480, x + rnd.uniform(-115, 115))), y + rnd.uniform(10, 100), z + rnd.uniform(0, 115), rnd.uniform(56, 96), 0.72))
    for i in range(18):
        a = i / 18 * 6.283; copas.append((math.cos(a) * 325 * rnd.uniform(0.45, 1), 70 + math.sin(a) * 90, 890 + rnd.uniform(-50, 120), rnd.uniform(70, 112), 0.74))
    folhas(copas, 170, 21, 9)
    # as casas e as pontes, cada casa em cima de um galho que sai do tronco
    for x, y, z in ((-205, -120, 372), (214, -112, 448), (-40, -138, 596), (372, -60, 660), (-392, -60, 600)):
        x0, y0, R = T(z - 96); s = 1 if x > 0 else -1; P = [(x0, y0 - R * 0.4, z - 112), (x * 0.5, y * 0.75, z - 74), (x - s * 12, y, z - 30), (x + s * 26, y - 6, z - 14)]
        cv(*suave(P, [30, 21, 15, 7]), 'casca_m', 12); cv(*suave([(a, b - 13, c + 7) for a, b, c in P], [2, 4, 3, 1]), 'casca_c', 6)
    casa_folha(-205, -120, 372, 84, 1, 'pano_t'); casa_folha(214, -112, 448, 78, 2, 'pano_o'); casa_folha(-40, -138, 596, 70, 3, 'pano_f'); casa_folha(372, -60, 660, 58, 4, 'pano_t'); casa_folha(-392, -60, 600, 60, 5, 'pano_o')
    ponte((-128, -140, 376), (142, -130, 452), rnd); ponte((172, -150, 458), (24, -160, 600), rnd, 14); ponte((-104, -146, 600), (-336, -78, 604), rnd); ponte((280, -112, 456), (332, -84, 662), rnd, 10)
    # vida: roldana com cesto, roupa no varal, ervas secando, um banco de corda
    cv([(-262, -176, 400), (-296, -196, 404)], [3.4, 2.8], 'casca_a', 7); tb(6, 6, 4, (-296, -196, 398), 'tora_c', (r(90), 0, 0), 14); cv([(-296, -196, 392), (-296, -196, 232)], [1, 1], 'corda_v', 5)
    tb(12, 16, 18, (-296, -196, 216), 'trama', lados=18)
    for z in (209, 216, 224):
        an(14 + (z - 209) * 0.18, 1.3, (-296, -196, z), 'palha_4')
    for k in range(5):
        bl(4.4, (-296 + (k - 2) * 4.6, -199 + (k % 2) * 4, 227), ('frasco_b', 'verm_v', 'musgo_c')[k % 3], seg=8)
    varal = lambda u: (290 + 84 * u, -122 + 4 * u, 516 - 12 * math.sin(u * math.pi))     # do guarda-corpo até a corda que desce da casa do alto
    cv([varal(k / 8) for k in range(9)], [0.9] * 9, 'corda_v', 5); cv([varal(1), (375, -112, 656)], [1, 1], 'corda_v', 5); bl(1.8, varal(1), 'corda_v', seg=8)
    for k, m in enumerate(('pano_c', 'pano_t', 'pano_f', 'creme')):
        x, y, z = varal(0.17 + k * 0.215); h = 21 + k % 2 * 5; cx((14, 1.4, h), (x, y - 0.6, z - h / 2 + 0.6), m, 0.5, (0, r(3 - k * 2), 0), 1)
        for q in (-4.6, 4.6):
            cx((1.3, 2.6, 3.6), (x + q, y - 0.8, z), 'tora_c', 0.2)
    for x, z in ((-250, 424), (-160, 424), (250, 498)):
        cv([(x, -188, z), (x, -190, z - 14)], [0.8, 0.8], 'corda_v', 4); folhas([(x, -190, z - 20, 7, 1.3)], 500, 6, 3, ('palha_1', 'musgo_c', 'mata_escura', 'mata_funda'))
    # a copa da frente: só nas pontas e por cima, para as casas aparecerem
    frente = []
    for x, y, z, q in ((-468, -80, 742, 66), (-420, -100, 800, 74), (-330, -120, 806, 60), (-240, -130, 850, 72), (-150, -130, 900, 66), (-40, -120, 930, 78), (80, -120, 926, 70), (180, -130, 880, 74), (280, -120, 850, 64), (380, -110, 846, 74), (470, -80, 820, 76), (516, -60, 760, 54), (-510, -50, 690, 48), (510, -60, 700, 46)):
        frente.append((x, y, z, q, 0.74)); frente.append((x + rnd.uniform(-50, 50), y - 14, z - rnd.uniform(20, 44), q * 0.55, 0.8))
    folhas(frente, 190, 19, 10)
    for i in range(24):
        x = -540 + i * 47 + rnd.uniform(-14, 14); L = rnd.uniform(120, 340) * (0.6 if abs(x) < 330 else 1)
        if min(abs(x - c) for c in (-205, 214, -40, 372, -392)) < 44:
            continue
        alto = 130 if abs(x) < 330 else 0; cipo(x, -96 + rnd.uniform(-14, 8), 740 + alto + rnd.uniform(-40, 60 - alto * 0.4), L + alto, rnd, i % 4 == 0)
    for x, y, z, L in ((-60, -153, 344, 34), (78, -149, 372, 40), (-220, -128, 536, 40), (98, -160, 468, 62)):   # penduradas nas pontes
        cabaca(x, y, z, rnd, L)
    # o pé: samambaia, cogumelo, pedra caída da torre, flor
    for i in range(30):
        a = rnd.uniform(3.0, 6.4); R = rnd.uniform(150, 262); x, y = math.cos(a) * R, math.sin(a) * R * 0.62 - 8
        if abs(x) < 34:
            continue
        if i % 3 == 0:
            for k in range(9):   # samambaia
                b = k / 9 * 6.283; q = rnd.uniform(20, 32); cv([(x, y, 2), (x + math.cos(b) * q * 0.6, y + math.sin(b) * q * 0.4, q * 0.8), (x + math.cos(b) * q * 1.2, y + math.sin(b) * q * 0.8, q * 0.5)], [1.4, 3.4, 0.4], ('mata', 'mata_clara', 'mata_escura')[k % 3], 4)
        elif i % 3 == 1:
            tufo(x, y, 26, 12, rnd, 9)
        else:
            rocha(rnd.uniform(9, 17), (x, y, 4), ('ruina', 'ruina_escura', 'pedra_l')[i % 9 // 3], (1.3, 1, 0.75), i)
    for x, y in ((-96, -146), (-88, -152), (-104, -154), (120, -150), (128, -156)):
        h = rnd.uniform(8, 15); tb(2.6, 2, h, (x, y, h / 2), 'creme', lados=9); bl(6.4, (x, y, h), 'verm_v', (1, 1, 0.6), 12)
        for k in range(4):
            bl(1.2, (x + math.cos(k * 1.7) * 4, y + math.sin(k * 1.7) * 4 - 1, h + 2.6), 'creme', seg=6)


# ---------- desenhar as duas versões ----------
def main():
    nomes = [a for a in sys.argv[1:] if not a.startswith('--')] or list(PECAS)
    fora = next((a[8:] for a in sys.argv if a.startswith('--saida=')), None)     # prova: grava noutra pasta
    for nome in nomes:
        for dens, pasta in ((1, os.path.join(AQUI, 'arte')), (2, os.path.join(AQUI, 'arte', 'nitido'))):
            if '--so%d' % (3 - dens) in sys.argv:
                continue
            N.DENS, N.SAIDA = dens, os.path.join(fora, str(dens)) if fora else pasta
            N.desenha(nome)


if __name__ == '__main__':
    main()
