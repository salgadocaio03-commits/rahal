"""Rahal: os três bichos únicos da carreira solo (29/12/2026), velhos e enormes. Usam o corpo dos parentes, maiores e marcados.

    python3 bichos6.py avo --amostras=11
"""
import math
import random

import bichos as B
import bichos2 as B2
import bichos3 as B3
from bichos import Vector, anel, bola, caixa, cone, fio, r, tubo, vazio

ANDA, LUTA = B.ANDA, B.LUTA


def lanca_partida(J, x, y, z, inclina, comp=46):
    """uma haste quebrada, cravada há muito tempo: o pelo já cresceu em volta."""
    e = vazio('lan%d' % x, (x, y, z), J['corpo'], (r(inclina[0]), r(inclina[1]), 0))
    fio('has%d' % x, [(0, 0, -6), (0.2, 0.1, comp * 0.4), (0, 0, comp - 6)], 1.3, 'haste', e)
    cone('lasca%d' % x, [(0, 0, comp - 7), (0.6, 0.4, comp - 2), (-0.4, 0.8, comp + 4)], (1.2, 0.8, 0.1), 'haste2', e, 6)
    anel('atad%d' % x, 1.7, 0.8, (0, 0, comp * 0.35), 'pano', e)
    fio('tira%d' % x, [(1.6, 0, comp * 0.35), (5, 1, comp * 0.24), (5.6, 2, comp * 0.06)], 0.8, 'pano', e)


def cicatriz(J, pai, pts, q=0.9):
    fio('cic%d' % int(pts[0][1] * 10 + pts[0][2]), pts, q, 'cicatriz', pai)


# ---------- A Avó: a hiena branca, a mais velha de todos os bandos ----------
def avo(J):
    B.hiena(J)
    c, cb = J['corpo'], J['cabeca']
    lanca_partida(J, 5, -4, 13, (18, 24)); lanca_partida(J, -6, 12, 9, (-26, -30), 34)
    rnd = random.Random(4)
    for k in range(60):          # crina branca comprida, do pescoço à anca
        y = -26 + k * 0.8; x = rnd.uniform(-3, 3)
        cone('cri%d' % k, [(x, y, 13), (x * 1.8, y + 3, 21 + rnd.uniform(-2, 3)), (x * 3, y + 9, 23 + rnd.uniform(-3, 5))], (1.6, 1.1, 0.1), ('pelo_claro', 'crinab')[k % 3 == 0], c, 6)
    for s in (0, 4, 8):
        cicatriz(J, c, [(10.4, -14 + s, 10), (12.4, -12 + s, 3), (11, -10 + s, -4)])
    J['raiz'].scale = (1.85,) * 3


# ---------- Olho-de-névoa: a onça preta do Verde, cega de um olho ----------
def nevoa(J):
    B3.onca(J)
    c, cb = J['corpo'], J['cabeca']
    lanca_partida(J, 7, 16, 11, (-30, 26), 38)
    for s in (0, 5, 10):
        cicatriz(J, c, [(13.6, -20 + s, 12), (16, -17 + s, 3), (14.4, -14 + s, -7)], 1.1)
    cicatriz(J, cb, [(6.2, -11.6, 7.4), (8.2, -11.8, 4.4), (8.8, -9.6, 0.4)], 0.8)
    bola('cego', 2.5, (7.7, -11.6, 3.4), 'nevoa', cb, seg=12)
    rnd = random.Random(8)
    for k in range(26):          # musgo e cipó no lombo: ela dorme onde ninguém pisa
        y = rnd.uniform(-34, 30); x = rnd.uniform(-9, 9)
        bola('mus%d' % k, rnd.uniform(1.6, 3.4), (x, y, 16.4 - abs(x) * 0.28), ('musgo', 'musgo2')[k % 2], c, esc=(1.3, 1.5, 0.5), seg=8)
    for k in range(5):
        y = -24 + k * 12; fio('cip%d' % k, [(-15, y, 4), (0, y + 3, 17.6), (15, y + 1, 2), (17, y + 2, -9)], 0.8, 'musgo2', c)
    J['raiz'].scale = (1.62,) * 3


# ---------- O Cinzento: o fuçador das Cinzas, com brasa nas rachaduras do couro ----------
def cinzento(J):
    B2.fucador(J)
    c, cb = J['corpo'], J['cabeca']
    rnd = random.Random(12)
    for k in range(20):          # placas de cinza endurecida, com o fogo aparecendo por baixo
        s = rnd.choice((-1, 1)); y = rnd.uniform(-30, 32); a = rnd.uniform(20, 80); q = 19
        p = (math.sin(r(a)) * q * s, y, math.cos(r(a)) * q * 1.04)
        bola('bra%d' % k, rnd.uniform(3.6, 5.6), p, 'brasa', c, esc=(1.1, 1.4, 0.6), seg=10)
        bola('pla%d' % k, rnd.uniform(4.0, 5.2), (p[0] * 1.07, p[1] + 1.4, p[2] * 1.07), 'cinza', c, esc=(1.0, 1.2, 0.6), seg=7)
    lanca_partida(J, -9, 4, 16, (-14, -28), 44); lanca_partida(J, 8, -14, 17, (20, 22), 30)
    J['raiz'].scale = (1.8,) * 3


def maior(q, k): return tuple(int(math.ceil(v * k / 2) * 2) for v in q)


EXTRA = {'haste': '#7a5a38', 'haste2': '#d8b47c', 'pano': '#8e2f24', 'cicatriz': '#c98a7c'}
H, O, F = B.BICHOS['hiena'], B.BICHOS['onca'], B.BICHOS['fucador']
B.BICHOS.update({
    'avo': (avo, H[1], (330, 320, 165, 232), ANDA + LUTA, {**H[4], **EXTRA, 'pelo': '#d8cfc0', 'pelo_claro': '#f4eee2', 'crinab': '#ffffff', 'crina': '#8f8276', 'crina2': '#b8aa9a', 'malha': '#8a7a72'}, *H[5:]),
    'nevoa': (nevoa, O[1], (390, 330, 195, 236), ANDA + LUTA, {**O[4], **EXTRA, 'pelo': '#33303e', 'pelo2': '#24212e', 'claro': '#57525f', 'preto2': '#26232e', 'orelha': '#5a4a52', 'nevoa': '#dfeaf0', 'musgo': '#6f8e46', 'musgo2': '#4c6a34', 'olho': '#d8e060'}, *O[5:]),
    'cinzento': (cinzento, F[1], (430, 350, 215, 252), ANDA + LUTA, {**F[4], **EXTRA, 'couro': '#6e686a', 'couro2': '#4a4548', 'cerda': '#8a8284', 'cerda2': '#38343a', 'crina': '#2a262c', 'crina2': '#b8b0b0', 'focinho': '#5a5054', 'orelha': '#6a5c60', 'presa': '#e4d8c0', 'claro': '#a8a0a2', 'cinza': '#9a9498', 'brasa': '#ff7a28'}, *F[5:]),
})

if __name__ == '__main__':
    B.main()
