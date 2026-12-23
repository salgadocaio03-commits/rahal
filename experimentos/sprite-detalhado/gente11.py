"""O povo do pano azul, do Mar de Dunas (v64): seis pessoas que nunca param no mesmo lugar.
    python3 gente11.py zaira --amostras=11          (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente11.py zaira --amostras=11 --previa=/tmp/z --so=baixo,direita --colunas=parado,passo3
Ninguém aqui luta. O azul é o mesmo em todos (o pano da tenda); o que muda é quem está dentro dele.
"""
import math
import os
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)
from mathutils import Euler, Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import bracos, jeito_saia  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, humano, registra  # noqa: E402
from gente5 import G5  # noqa: E402


def barra(nome, pai, r0, r1, comp, z, ach, t, mat='bordado', mat2='azul_c', pregas=0, fundo=0.0, abre=None, n=26, semente=1):
    """Bordado na barra de um pano: uma tira clara e losangos por cima, acompanhando as dobras."""
    a0, a1 = (abre[0] + abre[1] / 2 + 3, abre[0] + 360 - abre[1] / 2 - 3) if abre else (0, 360)
    q = r0 + (r1 - r0) * t ** 0.85 + 0.5
    for j, (dz, rr) in enumerate(((0, 0.75), (-6.4, 0.75))):
        pts = []
        for k in range(73):
            g = a0 + (a1 - a0) * k / 72; x, y = em_volta(q + rr + fundo * t * math.cos(pregas * r(g)), g, ach); pts.append((x, y, z - comp * t + dz))
        fio('%s_l%d' % (nome, j), pts, 0.62, mat, pai)
    for k in range(n):
        g = a0 + (a1 - a0) * (k + 0.5) / n; x, y = em_volta(q + 1.0 + fundo * t * math.cos(pregas * r(g)), g, ach)
        caixa('%s_d%d' % (nome, k), (2.5, 1.2, 2.5), (x, y, z - comp * t - 3.2), mat if k % 2 else mat2, pai, 0.2, rot=(0, r(45), r(g)))


def franjas(nome, pai, raio, z, comp, ach, n, mat, de=0, ate=360, pregas=0, fundo=0.0):
    for k in range(n):
        g = de + (ate - de) * (k + 0.5) / n; x, y = em_volta(raio + fundo * math.cos(pregas * r(g)), g, ach)
        tubo('%s%d' % (nome, k), 0.8, 0.5, comp * (0.85 + 0.3 * ((k * 7) % 5) / 5), (x, y, z), mat, pai, lados=6)


def zaira(J):       # a Velha Zaíra: miúda e curva, turbante enorme com a ponta atravessada no peito, trança branca, disco de prata, cajado de costela com nós de pano
    pel, tr, cab = humano(J, 0.84, 0.94, busto=8.4, cab_y=-6, saias=(13.4, 22.4, ()), com_gola=False)
    alt = F.TORNOZELO + F.COXA + F.CANELA + 5
    barra('sb', J['saia'], 13.4, 22.4, alt, 0, 0.8, 0.86, 'azul_e', 'bordado', 11, 1.4, n=30)
    pano('sob', 14.2, 22.6, 44, 'azul', J['saia'], (0, 0, 1), ach=0.82, abre=(0, 46), pregas=9, fundo=1.4, rasgo=1.6, semente=4)   # a sobressaia azul, aberta na frente
    barra('sob_b', J['saia'], 14.2, 22.6, 44, 1, 0.82, 0.8, pregas=9, fundo=1.4, abre=(0, 46), n=20)
    faixa_cintura(pel, 14.6, 13, 'ocre', 7)
    for k in range(3):      # o que ela guarda na cintura: chaves de nada, um saquinho, uma concha
        x, y = em_volta(15.2, (-52, 34, 58)[k], 0.8)
        tubo('pen%d' % k, 0.5, 0.5, 9, (x, y - 0.6, 11), 'corda', pel, lados=6)
        bola('peb%d' % k, (2.8, 3.6, 2.4)[k], (x, y - 0.8, 0.4), ('prata', 'couro', 'osso')[k], pel, esc=(1, 0.7, 1.1), seg=14)
    mt = J['manto'] = vazio('manto', (0, 2, 48), tr)       # a capa de duas camadas
    pano('capa', 11.6, 21.6, 53, 'azul_e', mt, ach=0.84, abre=(0, 78), pregas=9, fundo=1.7, rasgo=2.4, semente=8)
    barra('capa_b', mt, 11.6, 21.6, 53, 0, 0.84, 0.84, pregas=9, fundo=1.7, abre=(0, 78), n=24)
    pano('capa2', 10.4, 19.2, 24, 'azul', mt, (0, 0, 3.4), ach=0.84, abre=(0, 34), pregas=8, fundo=1.2, semente=3)
    franjas('capa2_f', mt, 18.6, -20, 5.4, 0.84, 34, 'bordado', 20, 340, 8, 1.2)
    bracos(J, 0.86, 'larga', mat='azul_e', dobra_mat='bordado', mk=0.92, fechada=True)
    for l, _ in LADOS:
        for k in range(3):
            anel('pul_%s%d' % (l, k), 4.4, 0.8, (0, 0, -16.4 - k * 1.9), ('prata', 'ambar', 'prata')[k], J['cotovelo_' + l])
    # colares: âmbar, prata e o disco grande do peito
    for j, (q, h, n, m) in enumerate(((11.4, 9, 13, 'ambar'), (12.4, 17, 15, 'prata'))):
        for k in range(n):
            u = -1 + 2 * k / (n - 1); bola('col%d_%d' % (j, k), 1.5 if j == 0 else 1.1, (u * 9.4, -q - 2.2 + abs(u) * 3.6, 46 - h * (1 - u * u)), m if k % 3 else 'coral', tr, seg=10)
    tubo('dis', 5.0, 5.0, 1.4, (0, -15.2, 25.4), 'prata', tr, rot=(r(82), 0, 0), lados=26); anel('dis_a', 4.6, 0.6, (0, -16.0, 25.6), 'prata_e', tr, rot=(r(82), 0, 0)); bola('dis_p', 1.7, (0, -16.2, 25.8), 'azul_c', tr, seg=12)
    for k in range(5):
        tubo('dis_f%d' % k, 0.5, 0.5, 4.6, (-3.6 + k * 1.8, -15.4, 21.8 - (2 - abs(k - 2)) * 0.8), 'prata', tr, lados=6)
    # o rosto: vinco fundo, três pontos no queixo e uma linha na testa
    rosto(cab, sobr=1.0, sobr_ang=4, boca='mansa', nariz=1.45, idade=2, queixo=(0.98, 1.04, 0.86), cor_sobr='cabelo_claro')
    for k in range(3):
        caixa('tat%d' % k, (1.2, 0.8, 1.2), (0, -13.3 + k * 0.25, -10.6 - k * 1.9), 'tinta', cab, 0.2)
    for s in (-1, 1):
        for k in range(3):
            caixa('tab%d%d' % (s, k), (1.0, 0.8, 1.0), ((7.2 + k * 1.5) * s, -10.9 + k * 0.9, -4.2 + k * 0.5), 'tinta', cab, 0.2)
        anel('bri%d' % s, 2.6, 0.55, (12.8 * s, -1.4, -6.8), 'prata', cab, rot=(r(90), 0, r(20 * s))); bola('brb%d' % s, 1.3, (12.8 * s, -1.6, -10), 'ambar', cab, seg=10)
    mechas(cab, CAB, 27, comp=0.3, solto=0.0, frente=False, fluxo=(0, 1.0, -0.2))
    for k in range(13):     # a trança branca, do outro lado do cajado, com contas
        x, y, z = -11.4 - math.sin(k * 0.25) * 1.6, -3.4 - k * 0.72, -8 - k * 3.6
        for q in (-1, 1):       # duas mechas que se cruzam
            bola('tra%d%d' % (k, q), 2.5 - k * 0.07, (x + q * 1.3, y + q * 0.5 * (-1) ** k, z - (q > 0) * 1.8), CAB[(k + (q > 0)) % 3], cab, esc=(1.0, 0.95, 1.25), seg=12, rot=(0, r(-34 * q), 0))
        if k in (5, 9, 12):
            anel('trc%d' % k, 2.5, 0.9, (x, y, z - 1.6), 'ambar' if k != 9 else 'prata', cab)
    # o turbante: voltas largas, uma por cima da outra, cada uma torta para um lado
    bola('turb', 15.0, (0, 2.0, 8.6), 'azul', cab, esc=(1.03, 1.0, 0.86), seg=30)
    for k in range(7):
        anel('tur%d' % k, 14.8 - k * 0.55 - max(0, k - 3) * 1.8, 3.1 - k * 0.12, (0.4 * (-1) ** k, 1.8, 8.4 + k * 2.3), ('azul', 'azul_c', 'azul', 'azul_e')[k % 4], cab, rot=(r(5 - k * 3), r((-1) ** k * (10 - k)), 0))
    fio('tur_o', [em_volta(17.0, a, 1.0) + (10.0 + 1.6 * math.sin(r(a * 2)),) for a in range(-110, 111, 11)], 0.7, 'bordado', cab)
    bola('bro', 3.0, (0, -15.8, 13.4), 'prata', cab, esc=(1, 0.5, 1.15), seg=18); bola('bro_p', 1.5, (0, -17.0, 13.4), 'ambar', cab, seg=12)
    # a ponta do turbante: desce por trás e atravessa o peito até o ombro
    pano('pon', 9.6, 15.4, 25, 'azul_c', cab, (0, 2.6, 5), ach=0.92, abre=(0, 210), pregas=7, fundo=1.2, rasgo=2, semente=5)
    for k in range(4):
        fio('pei%d' % k, [(-14 + k * 0.4, 3, 46 - k * 1.8), (-9, -9.6 - k * 0.3, 45.4 - k * 2.1), (0, -12.2 - k * 0.2, 46.4 - k * 2.0), (9, -9.6 - k * 0.3, 48.4 - k * 1.7), (15, 2, 49 - k * 1.4)], 2.0, ('azul_c', 'azul', 'azul_c', 'azul')[k], tr)
    # o cajado: uma costela comprida e curva, com três nós de pano azul e um sininho
    cj = J['bengala'] = vazio('cajado', (0, -3, -6), J['punho_dir'])
    pts = [(3, 0, -89), (1.4, 0, -56), (0, 0, -20), (0, 0, 14), (0.6, 0, 40), (3, 0, 60), (9, 0, 76), (17, 0, 82), (24, 0, 79)]
    fio('caj', pts, 2.2, 'osso', cj); fio('caj2', [(x + 1.0, y - 1.1, z) for x, y, z in pts], 1.0, 'osso_e', cj)
    bola('caj_p', 2.6, (24, 0, 79), 'osso', cj, esc=(1.2, 1, 1), seg=12)
    for k, (x, z, c, g) in enumerate(((0.8, 34, 15, 6), (4.6, 62, 18, 22), (14, 79, 21, 62))):
        for q in range(3):
            anel('no%d%d' % (k, q), 2.7, 1.1, (x + q * 1.6 * math.sin(r(g)), 0, z + q * 1.6 * math.cos(r(g))), ('azul', 'azul_c')[q % 2], cj, rot=(0, r(g), 0))
        for q in range(2):
            caixa('nop%d%d' % (k, q), (4.4, 1.2, c - q * 4), (x + 2.2 + q * 1.8, -1.8 + q * 2.4, z - c / 2 + q * 2), ('azul', 'azul_e')[q], cj, 0.5, rot=(r(6 - q * 12), r(-7 - q * 8), 0), dobra=0.8)
    tubo('sin_c', 0.4, 0.4, 7, (22.6, 0, 78), 'corda', cj, lados=6); cone_sino(cj, (22.6, 0, 68))


def cone_sino(pai, loc):
    tubo('sino', 1.2, 3.0, 4.6, (loc[0], loc[1], loc[2] + 3), 'latao', pai, lados=16); bola('sin_b', 0.9, (loc[0], loc[1], loc[2] - 2.4), 'latao', pai, seg=8)


G11 = {'azul': '#3c6696', 'azul_e': '#294a72', 'azul_c': '#5f8cba', 'bordado': '#e2d8bc', 'ocre': '#b4763a', 'prata': '#c4c8cc', 'prata_e': '#7c848c', 'ambar': '#e09a34', 'coral': '#c05a44', 'tinta': '#284a78', 'corda': '#b89a68', 'couro': '#7a5236', 'osso': '#ddd2b8', 'osso_e': '#b09c7a', 'latao': '#c89a48'}
CORES = {
    'zaira': {'pele': '#8c5a3e', 'pele_funda': '#5c3624', 'iris': '#5c86a8', 'cabelo': '#d4d0c8', 'cabelo_claro': '#f0ece4', 'cabelo_escuro': '#a8a49c', 'camisa': '#c8b48c', 'camisa_clara': '#e0d0ac', 'saia': '#c4ae84', 'calca': '#a8946c', 'bota': '#6a4a32'},
}
QG = (220, 256, 110, 222)


def apruma(f, nome, tomba=(0, 4)):
    """O que está na mão direita fica em pé no mundo, seja qual for o ângulo do braço."""
    def g(J, q):
        f(J, q); m = Matrix.Identity(3)
        for p in ('tronco', 'ombro_dir', 'cotovelo_dir', 'punho_dir'):
            m = m @ J[p].rotation_euler.to_matrix()
        J[nome].rotation_euler = (m.inverted() @ Euler((r(tomba[0]), r(tomba[1]), 0)).to_matrix()).to_euler() if q != 'caido' else (r(90), 0, 0)      # caída, o cajado fica deitado ao lado
    return g


def m_zaira(J, a, q):      # uma mão no cajado, a outra recolhida na frente do corpo
    braco(J, 'dir', -10 - a * 5, 15, -72); braco(J, 'esq', -10 + a * 3, 2, -86, 0, -32)


NOVOS = {
    'zaira': (zaira, apruma(jeito_saia(9, 0.6, m_zaira), 'bengala'), QG, ANDA),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G11, **v} for k, v in CORES.items()}, {})
    F.METAL.update({'prata', 'prata_e', 'latao'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
