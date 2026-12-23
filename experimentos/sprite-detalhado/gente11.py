"""O povo do pano azul, do Mar de Dunas (v64): seis pessoas que nunca param no mesmo lugar.
    python3 gente11.py zaira --amostras=11          (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente11.py zaira --amostras=11 --previa=/tmp/z --so=baixo,direita --colunas=parado,passo3
Ninguém aqui luta. O azul é o mesmo em todos (o pano da tenda); o que muda é quem está dentro dele.
"""
import math
import os
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)
from mathutils import Euler, Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente import franja  # noqa: E402
from gente2 import barba, bracos, chapeu, cone, jeito_calca, jeito_saia, lagarto, pes_lagarto  # noqa: E402
from gente3 import faixa_cintura, oculos_sal  # noqa: E402
from gente4 import CAB, bolsa, escamado, humano, registra, tira  # noqa: E402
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


def tampa(sk, raio, z, mat, ach=0.82):
    """Fecha a saia por cima: de cócoras ela se abre, e sem isto apareceria um buraco na cintura."""
    bola('tampa', raio, (0, 0, z), mat, sk, esc=(1.0, ach, 0.3), seg=26)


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


def sadi(J):        # Sadi: Escamado cor de areia que lê as dunas; túnica clara com as ondas bordadas, manto azul num ombro só, óculos de fenda feitos de osso
    pel, tr, cab = escamado(J, 1.02, 0.9, cab_y=-5, dec=None)
    sk = J['saia'] = vazio('saia', (0, 0, 0), pel)
    pano('tun', 12.4, 18.4, 46, 'camisa', sk, (0, 0, 10), ach=0.8, abre=(0, 30), pregas=8, fundo=1.2, rasgo=1.4, semente=3)
    tampa(sk, 12.2, 9, 'camisa', 0.8)
    for j, z in enumerate((-24, -28.5, -33)):      # as dunas, em três linhas
        fio('dun%d' % j, [em_volta(15.6 + (-24 - z) * 0.11 + 3.1, g, 0.8) + (z + 1.7 * math.sin(r(g * 5 + j * 50)),) for g in range(22, 339, 6)], 0.75, ('azul', 'azul_c', 'ocre')[j], sk)
    faixa_cintura(pel, 13.6, 11, 'azul_e', 8); fio('fxa', [em_volta(14.4, g, 0.8) + (12.4,) for g in range(0, 361, 12)], 0.8, 'corda', pel)
    caixa('fxp', (5, 1.6, 21), (8.4, -11.6, 0), 'azul_e', pel, 0.8, rot=(r(-5), r(-6), 0), dobra=0.8); caixa('fxq', (4, 1.6, 15), (11.4, -10.6, 2), 'azul', pel, 0.8, rot=(r(-5), r(-14), 0), dobra=0.8)
    for k in range(3):      # saquinhos de areia, cada um de uma duna
        bola('are%d' % k, 3.2, (-12.4 + k * 5.4, -11.4 - (k == 1) * 0.8, 3.4 - k * 0.6), ('camisa_clara', 'ocre', 'coral')[k], pel, esc=(0.9, 0.8, 1.15), seg=14); anel('arn%d' % k, 1.6, 0.6, (-12.4 + k * 5.4, -11.4 - (k == 1) * 0.8, 6.8 - k * 0.6), 'corda', pel)
    # o manto: sai do ombro esquerdo, atravessa e cai comprido só de um lado
    mt = J['manto'] = vazio('manto', (0, 1, 45), tr)
    pano('man', 10.6, 20.4, 47, 'azul', mt, ach=0.84, abre=(58, 196), pregas=7, fundo=1.6, rasgo=2.6, semente=6, bico=5)
    barra('man_b', mt, 10.6, 20.4, 47, 0, 0.84, 0.86, pregas=7, fundo=1.6, abre=(58, 196), n=11)
    for k in range(5):
        fio('atr%d' % k, [(-15 + k * 0.5, 3, 44 - k * 2.4), (-8, -9.6 - k * 0.25, 39 - k * 2.7), (2, -10.4 - k * 0.25, 29 - k * 2.6), (12, -7.6, 20 - k * 2.0), (13.6, 2, 17 - k * 1.4)], 2.1, ('azul_c', 'azul', 'azul_c', 'azul', 'azul_e')[k], tr)
    bola('fib', 3.0, (-9.4, -11.4, 38), 'osso', tr, esc=(1.1, 0.5, 1.1), seg=16); fio('fib2', [(-14, -11.8, 36), (-5, -13, 40)], 0.7, 'osso_e', tr)
    bracos(J, 0.86, 'dobrada', mk=1.0, garras='garra')
    for l, _ in LADOS:
        for k in range(4):
            anel('fai_%s%d' % (l, k), 4.5 - k * 0.2, 0.9, (0, 0, -9 - k * 2.2), ('azul_c', 'azul')[k % 2], J['cotovelo_' + l])
    lagarto(J, tr, cab, foc=1.12, crista='nuca', grosso=0.84)
    oculos_sal(cab, z=4.8, y=-9.8, mat='osso', larg=7.8)
    for k in range(5):      # o cordel da previsão: penas e contas penduradas do lado do pescoço
        cone('pena%d' % k, 1.7, 0.2, 9 - k % 2 * 2, ('azul_c', 'osso', 'coral', 'osso', 'azul')[k], cab, (13.4, 4.6 + k * 1.5, -6 - k % 2 * 2), (r(180), r(6), 0), 6); bola('penb%d' % k, 1.1, (13.4, 4.6 + k * 1.5, -4), 'ambar', cab, seg=8)


def m_sadi(J, a, q):      # uma mão estendida, de palma para baixo, sentindo o vento; a outra no cinto
    braco(J, 'dir', -46 - a * 4, 24, -34, 22); braco(J, 'esq', -6 + a * 8, 14, -62, 0, -26)


def mirra(J):       # Mirra: carrega a água; cântaro de barro enorme nas costas preso numa rede, lenço, saia presa na cintura, canecas de cobre, braço forte
    pel, tr, cab = humano(J, 0.94, 1.04, busto=9.8, cano=11, saias=None, cadarco=False, com_gola=False)
    sk = J['saia'] = vazio('saia', (0, 0, 0), pel)
    pano('sa', 14.4, 21.4, 50, 'saia', sk, (0, 0, 9), ach=0.82, pregas=10, fundo=1.7, rasgo=1.2, semente=7)
    tampa(sk, 14.2, 8, 'saia')
    barra('sab', sk, 14.4, 21.4, 50, 9, 0.82, 0.86, 'bordado', 'ocre', 10, 1.7, n=28)
    pano('avn', 14.8, 20.6, 33, 'azul', sk, (0, 0, 10), ach=0.84, abre=(150, 150), pregas=6, fundo=1.1, rasgo=1.5, semente=9)      # o pano azul por cima, amarrado de lado
    barra('avb', sk, 14.8, 20.6, 33, 10, 0.84, 0.84, 'bordado', 'azul_c', 6, 1.1, abre=(150, 150), n=14)
    faixa_cintura(pel, 15.4, 12.6, 'ocre', 6)
    for k in range(4):      # as canecas penduradas
        g = (-64, -44, 40, 62)[k]; x, y = em_volta(16.8, g, 0.84); cn = vazio('cn%d' % k, (x, y - 1.2, 5.4), pel, (r(8), 0, r(g)))
        tubo('can%d' % k, 3.1, 2.5, 6.0, (0, 0, 0), 'cobre', cn, lados=16); anel('caa%d' % k, 1.8, 0.6, (3.6, 0, -3), 'cobre', cn, rot=(r(90), 0, 0)); tubo('cac%d' % k, 0.5, 0.5, 5, (0, 0, 4.6), 'corda', cn, lados=6)
    # o cântaro
    ca = vazio('cantaro', (0, 21.5, 30), tr, (r(-4), 0, 0))
    bola('cat', 17.6, (0, 0, 0), 'barro', ca, esc=(1.0, 0.92, 1.24), seg=36); tubo('cap', 6.8, 9.6, 9, (0, 0, 28), 'barro', ca, lados=26); anel('cab', 7.6, 2.0, (0, 0, 28.5), 'barro_c', ca)
    bola('cro', 5.8, (0, 0, 30.6), 'madeira', ca, esc=(1, 1, 0.6), seg=18)
    for s in (-1, 1):
        fio('caz%d' % s, [(8 * s, 0, 25), (14.6 * s, 0, 24), (16.6 * s, 0, 15), (14.4 * s, 0, 8)], 1.9, 'barro_c', ca)
    for z in (7.5, 11):
        fio('cai%d' % z, [(math.cos(r(g)) * 17.6, math.sin(r(g)) * 16.2, z + 0.9 * math.sin(r(g * 9))) for g in range(0, 361, 6)], 0.8, 'azul', ca)
    for k in range(10):     # a rede de corda azul
        for q in (-1, 1):
            fio('red%d%d' % (k, q), [(math.cos(r(k * 36 + q * u * 5.2)) * 18.0 * math.cos(r(-78 + u * 12.4)) ** 0.85, math.sin(r(k * 36 + q * u * 5.2)) * 16.6 * math.cos(r(-78 + u * 12.4)) ** 0.85, math.sin(r(-78 + u * 12.4)) * 22.2) for u in range(7)], 0.75, 'azul_c', ca)
    for s in (-1, 1):       # as alças largas no ombro
        fio('alc%d' % s, [(9.6 * s, 14, 10), (12.4 * s, 2, 6), (11.4 * s, -9.4, 22), (9.8 * s, -11.6, 33), (9.4 * s, -6, 45), (9.4 * s, 6, 47.5), (8.4 * s, 14, 42)], 2.2, 'couro', tr)
    fio('alp', [(-10, -12.8, 31), (0, -15.4, 30), (10, -12.8, 31)], 1.2, 'corda', tr)
    pano('gol', 6.2, 12.0, 6, 'camisa_clara', tr, (0, -1, 47), ach=0.86, pregas=7, fundo=0.8, bico=2)
    bracos(J, 0.96, 'dobrada', mk=1.0, fechada=True)
    for k in range(4):
        anel('bra%d' % k, 4.7, 0.8, (0, 0, -13.6 - k * 1.7), ('cobre', 'latao')[k % 2], J['cotovelo_esq'])
    cc = J['concha'] = vazio('concha', (0, -3, -6), J['punho_dir'])       # a concha de cabo comprido
    fio('coc', [(0, 0, 13), (0, 0, -6), (0, -0.4, -21), (0, -2, -25)], 1.0, 'cobre', cc); bola('cob', 4.6, (0, -4, -27.4), 'cobre', cc, esc=(1, 1, 0.72), seg=18); bola('coa', 3.8, (0, -4, -25.4), 'agua', cc, esc=(1, 1, 0.25), seg=16); anel('cog', 1.5, 0.6, (0, 0, 14), 'cobre', cc, rot=(0, r(90), 0))
    rosto(cab, sobr=1.15, sobr_ang=7, boca='mansa', nariz=1.15, queixo=(1.02, 1.0, 0.86))
    # o lenço: azul, dobrado na testa, com o nó na nuca e o pano caindo atrás
    bola('len', 15.4, (0, 4.2, 7.2), 'azul', cab, esc=(0.98, 1.0, 0.8), seg=30)
    for j in range(3):
        fio('lef%d' % j, [(lambda p: (p[0], p[1] + 2.0, 8.0 + j * 2.6 - abs(a) * 0.05))(em_volta(15.4 - j * 0.6, a, 1.0)) for a in range(-124, 125, 8)], 1.7, ('ocre', 'azul_c', 'azul')[j], cab)
    for k in range(5):      # as dobras que correm para trás
        x = -9 + k * 4.5; fio('ldo%d' % k, [(x * 1.05, -7.6 + abs(x) * 0.3, 15.6 - abs(x) * 0.2), (x * 1.0, 3, 20.0 - x * x * 0.045), (x * 0.7, 13, 16.4), (x * 0.3, 18.2, 6)], 0.8, ('azul_c', 'azul_e')[k % 2], cab)
    pano('lep', 9.4, 15.6, 25, 'azul', cab, (0, 3.4, 5), ach=0.9, abre=(0, 206), pregas=7, fundo=1.3, rasgo=1.6, semente=4)
    barra('leb', cab, 9.4, 15.6, 25, 5, 0.9, 0.84, 'bordado', 'ocre', 7, 1.3, abre=(0, 206), n=9)
    bola('len2', 3.4, (0, 18.4, 5), 'ocre', cab, esc=(1.3, 0.8, 1), seg=14)
    for k in range(7):      # moedinhas na testa
        x, y = em_volta(16.6, -48 + k * 16, 1.0); tubo('moe%d' % k, 1.4, 1.4, 0.7, (x, y + 2.0, 6.6 - abs(k - 3) * 0.2), 'latao', cab, rot=(r(84), 0, r(-48 + k * 16)), lados=12)
    for s in (-1, 1):
        anel('brm%d' % s, 2.9, 0.7, (12.8 * s, -1.4, -7.2), 'latao', cab, rot=(r(90), 0, r(20 * s)))
    fio('tra', [(-8, 10, -6), (-11.4, 4, -13), (-12, -2.6, -22), (-10.4, -4.6, -32)], 2.5, 'cabelo', cab); anel('trn', 2.7, 1.0, (-10.6, -4.4, -30), 'coral', cab)


def m_mirra(J, a, q):      # uma mão na alça, a outra com a concha
    braco(J, 'esq', -40 + a * 3, 6, -112, 0, -8); braco(J, 'dir', -14 - a * 8, 13, -54)


def uba(J):         # Ubá: cuida da Dondoca e da Preguiça; largo, barba cheia, chapéu de palha mordido, avental de couro, laço no ombro, escova, sineta e capim
    pel, tr, cab = humano(J, 0.9, 1.16, barriga=13.4, cano=17, cadarco=False)
    caixa('ave', (22, 2.4, 25), (0, -14.4, 19), 'couro', tr, 2.0, rot=(r(-3), 0, 0), dobra=0.7); caixa('ave2', (15, 2.2, 13), (0, -11.4, 36), 'couro', tr, 1.6, rot=(r(-14), 0, 0), dobra=0.5)
    pano('ave3', 17.8, 20.4, 29, 'couro', pel, (0, 0, 10), ach=0.86, abre=(180, 206), pregas=6, fundo=0.8, rasgo=1.6, semente=5)
    caixa('bol', (11, 2, 9), (5, -16.0, 14), 'couro_c', tr, 1.2, dobra=0.4); tubo('cen', 1.5, 0.8, 12, (3, -16.6, 25), 'laranja', tr, rot=(0, r(10), 0), lados=12)      # cenoura no bolso
    for k in range(4):
        fio('cef%d' % k, [(3.4, -16.6, 24), (3.6 + (k - 1.5) * 1.6, -17, 30 + k % 2 * 2)], 0.7, 'folha', tr)
    for s in (-1, 1):
        caixa('sus%d' % s, (3.6, 2, 17), (7.4 * s, -9.8, 41), 'couro', tr, 0.6, rot=(r(-24), r(6 * s), 0)); caixa('sut%d' % s, (3.6, 2, 38), (5.4 * s, 10.4, 27), 'couro', tr, 0.6, rot=(0, r(13 * s), 0))
    faixa_cintura(pel, 17.0, 11, 'azul', 6, 0.9)
    es = vazio('escova', (17.6, -3, 5), pel, (r(6), r(-8), 0)); caixa('esc', (4, 11, 4.4), (0, 0, 0), 'madeira', es, 1.4); [caixa('esp%d' % k, (3.2, 1.4, 4.4), (0, -4.4 + k * 2.2, -4), 'osso', es, 0.3) for k in range(5)]
    si = vazio('sineta', (-17.6, -5, 6), pel); tubo('sic', 0.5, 0.5, 7, (0, 0, 3), 'corda', si, lados=6); tubo('sib', 2.2, 4.4, 7, (0, 0, -3.4), 'latao', si, lados=18); bola('sig', 1.4, (0, 0, -11), 'latao', si, seg=8)
    for k in range(5):      # o laço de corda azul e branca, atravessado
        fio('lac%d' % k, [(math.sin(r(g)) * (19 + k * 0.6) * 0.9 - 1, -math.cos(r(g)) * (15.6 + k * 0.5) + 0.5, 25 + math.sin(r(g)) * -22 + (k - 2) * 1.7) for g in range(0, 361, 12)], 1.25, ('corda', 'azul_c', 'corda', 'bordado', 'corda')[k], tr)
    bracos(J, 1.1, 'dobrada', mk=1.14, fechada=True)
    for l, _ in LADOS:
        tubo('pun_' + l, 5.6, 4.6, 9, (0, 0, -10), 'couro', J['cotovelo_' + l], lados=18); anel('puf_' + l, 5.3, 0.7, (0, 0, -12), 'corda', J['cotovelo_' + l])
    ma = J['capim'] = vazio('capim', (0, -3, -7), J['punho_esq'])      # o molho de capim seco
    for k in range(22):
        g = k * 2.4; e = 1 + (k % 5) * 0.9; fio('cap%d' % k, [(math.cos(g) * e * 0.4, math.sin(g) * e * 0.4, 14 - k % 3 * 2), (0, 0, 0), (math.cos(g) * e, math.sin(g) * e, -12), (math.cos(g) * e * 2.0, math.sin(g) * e * 2.0, -22 - k % 4 * 2)], 0.85, ('palha', 'palha_escura', 'folha')[k % 3 if k % 6 else 2], ma)
    anel('capa', 2.6, 1.1, (0, 0, -2), 'azul', ma)
    rosto(cab, sobr=1.7, sobr_ang=5, boca='nada', nariz=1.7, idade=1)
    mechas(cab, CAB, 71, comp=0.9, solto=0.2, frente=False)
    barba(cab, comp=15, larg=1.26, n=21, semente=8, volume=10.0)
    for s in (-1, 1):      # a barba termina em duas pontas presas
        bola('bap%d' % s, 3.2, (4.4 * s, -10.4, -24), 'cabelo', cab, esc=(0.9, 0.8, 1.7), seg=12); anel('baa%d' % s, 2.4, 1.0, (4.4 * s, -10.4, -23), 'azul_c', cab)
    chapeu(cab, 'palha', 'azul', 24.5, (11.4, 14.0, 10), 3, 3, 2.0, 11.0, -11)
    for q in (16.5, 19.5, 22.4):      # a trama da palha
        fio('trm%d' % q, [em_volta(q + 1.0 * math.cos(3 * r(g)), g, 0.95) + (1.9 - (q - 13.4) * 0.3 + 0.5,) for g in range(0, 361, 8)], 0.55, 'palha_escura', J_ch(cab))


def J_ch(cab):
    """O chapéu, para pôr coisas em cima dele."""
    return next(o for o in cab.children if o.name.startswith('chapeu'))


def m_uba(J, a, q):
    braco(J, 'esq', -16 + a * 9, 16, -58); braco(J, 'dir', -4 - a * 12, 16, -30)


def tome(J):        # Tomé: o viajante que nunca chegou; casaca fina de outro lugar, gasta e remendada de azul, mala amarrada com corda, uma bota e uma sandália, lenço na cabeça, chapéu-coco nas costas
    pel, tr, cab = humano(J, 1.04, 0.86, cano=15, cab_y=-2)
    caixa('col', (13, 2.0, 25), (0, -7.4, 24), 'ocre', tr, 1.4, dobra=0.5)      # o colete, com um botão só
    for k in range(3):
        bola('cob%d' % k, 1.1, (0, -9.0, 33 - k * 7), 'latao' if k != 1 else 'osso', tr, seg=8)
    fio('rel', [(0, -9.4, 26), (4, -10.4, 20), (8.4, -9.6, 21)], 0.6, 'latao', tr)       # corrente sem relógio
    mt = J['manto'] = vazio('manto', (0, 0.6, 44), tr)
    pano('cas', 10.4, 13.4, 36, 'casaca', mt, ach=0.76, abre=(0, 66), pregas=0, fundo=0, semente=2)
    pano('cau', 13.0, 18.6, 44, 'casaca', mt, (0, 0, -33), ach=0.78, abre=(0, 116), pregas=5, fundo=1.6, rasgo=5.5, semente=4)
    for s in (-1, 1):
        caixa('lap%d' % s, (5.4, 2.0, 21), (7.6 * s, -9.0, 35), 'casaca_c', tr, 1.0, rot=(r(-4), r(-13 * s), 0)); caixa('gol%d' % s, (4.6, 12, 4.6), (7 * s, 0.4, 47), 'casaca_c', tr, 1.2, rot=(0, r(-16 * s), 0))
        for k in range(3):
            bola('cbt%d%d' % (s, k), 1.1, (11.2 * s, -7.4, 22 - k * 6), 'latao', tr, seg=8)
    for x, y, z, w, m, g in ((-13.6, -5.6, 14, 7, 'azul', 12), (14.6, -1, 4, 8, 'azul_c', -10), (-6, 10.6, 24, 9, 'azul', 8), (8, 12.6, -4, 8, 'corda', -14)):      # remendos do pano da tenda
        o = caixa('rmd%d' % (x * 10), (w, 1.6, w), (x, y, z), m, tr, 0.4, rot=(0, r(g), r(math.degrees(math.atan2(x, -y)))))
        for k in range(3):
            caixa('rmp%d%d' % (x * 10, k), (1.0, 2.2, 2.6), (x + (k - 1) * 2.4 * abs(y) / 13, y, z + w / 2), 'bordado', tr, 0.2, rot=(0, 0, r(math.degrees(math.atan2(x, -y)))))
    caixa('joe', (8.6, 1.8, 9), (0, -6.4, 0), 'azul', J['joelho_dir'], 1.0, rot=(0, r(8), 0))
    for k in range(4):      # um pé perdeu a bota: panos enrolados e uma sandália
        anel('fpe%d' % k, 6.5, 1.6, (0, 0, -F.CANELA + 3 + k * 3.6), ('azul_c', 'corda')[k % 2], J['joelho_esq'], rot=(r(5 * (-1) ** k), 0, 0))
    caixa('san', (12.6, 9, 9.4), (0, -5, -4), 'corda', J['tornozelo_esq'], 2.6)
    bracos(J, 0.88, 'longa', mat='casaca', dobra_mat='casaca_c', mk=0.94, fechada=True)
    ml = J['mala'] = vazio('mala', (0, -1, -8), J['punho_esq'])      # a mala que nunca foi desfeita
    fio('mla', [(0, -5, -4), (0, -5, 0), (0, 5, 0), (0, 5, -4)], 1.3, 'couro_escuro', ml)
    caixa('mlc', (10, 32, 23), (0, 0, -16), 'mala', ml, 2.0); caixa('mlt', (10.6, 32.6, 1.4), (0, 0, -10), 'couro_escuro', ml, 0.4)
    for y in (-14, 14):
        for z in (-6.4, -25.6):
            caixa('mlq%d%d' % (y, z), (10.8, 5, 5), (0, y, z), 'latao', ml, 1.0)
    for y in (-6, 7):
        fio('mlx%d' % y, [(6, y, -4), (6, y + 1, -28), (-6, y + 1, -28), (-6, y, -4), (6, y, -4)], 1.0, 'corda', ml)
    for k, (y, z, m) in enumerate(((-9, -20, 'azul_c'), (1, -17, 'coral'), (10.5, -19, 'bordado'))):      # selos de lugares que ninguém conhece
        for s in (-1, 1):
            caixa('sel%d%d' % (k, s), (0.6, 5.6, 4.6), (5.3 * s, y, z), m, ml, 0.4, rot=(r(k * 14 - 12), 0, 0))
    rosto(cab, sobr=1.3, sobr_ang=9, boca='mansa', nariz=1.35, idade=2, queixo=(0.94, 1.02, 0.86))
    mechas(cab, CAB, 81, comp=1.15, solto=0.12, frente=False, linha=-7)
    for s in (-1, 1):      # bigode de ponta virada, que ele ainda cuida
        fio('big%d' % s, [(0.6 * s, -13.8, -6.0), (4 * s, -13.6, -7.4), (7.8 * s, -11.8, -6.8), (9.4 * s, -10.8, -4.0)], 1.45, 'cabelo_claro', cab)
        caixa('cos%d' % s, (2.0, 5, 9), (12.2 * s, -2.4, -3), 'cabelo', cab, 0.7)
    bola('cav', 2.4, (0, -12.2, -13.4), 'cabelo_claro', cab, esc=(0.9, 0.7, 1.7), seg=12)
    ct = vazio('cartola', (3.4, 1.4, 11.0), cab, (r(-8), r(13), 0))      # o que sobrou da cartola: amassada, com a tampa abrindo e uma tira azul
    pano('cta', 11.8, 20.0, 1.6, 'cartola', ct, (0, 0, 1.0), ach=0.95, pregas=2, fundo=1.6); pano('ctb', 11.8, 19.6, 1.6, 'cartola', ct, (0, 0, 0.2), ach=0.95, pregas=2, fundo=1.6)
    tubo('ctc', 11.6, 12.4, 18, (0, 0, 18.6), 'cartola', ct, lados=28, dobra=1.6); tubo('ctf', 12.9, 13.0, 4.6, (0, 0, 5.8), 'azul_c', ct, lados=28)
    tubo('ctt', 11.8, 11.8, 1.4, (-3, 0, 22.6), 'cartola', ct, rot=(0, r(20), 0), lados=28); tubo('cti', 10.4, 10.4, 0.8, (0, 0, 18.9), 'couro_escuro', ct, lados=24)
    fio('ctp', [(12.4, 2, 5), (15, 4, 1), (15.6, 6, -6), (17, 7, -13)], 1.5, 'azul_c', ct)
    for k in range(3):      # o cachecol comprido, azul do povo, por cima da roupa de fora
        anel('cac%d' % k, 7.4 + k * 0.7, 2.4, (0, -0.4, 51.4 - k * 2.6), ('azul', 'azul_c', 'azul')[k], tr, rot=(r(8), 0, 0))
    caixa('cap1', (6, 2, 30), (-6.4, -10.6, 34), 'azul', tr, 1.0, rot=(r(-5), r(6), 0), dobra=0.9); caixa('cap2', (6.2, 2.2, 2.4), (-7.4, -11.8, 24), 'bordado', tr, 0.4, rot=(0, r(6), 0))
    for k in range(5):
        tubo('caf%d' % k, 0.6, 0.4, 5, (-10 + k * 1.3, -12, 19.4), 'bordado', tr, lados=6)


def m_tome(J, a, q):      # a mala pesa de um lado; a outra mão segura a lapela
    braco(J, 'esq', 4 + a * 5, 15, -10); braco(J, 'dir', -26 - a * 4, 4, -112, 0, -26)


def nur(J):         # Nur: criança calada; túnica azul de gente grande, dobrada na manga, xale claro tapando a boca, olho enorme, um ossinho amarrado num barbante
    pel, tr, cab = humano(J, 0.66, 0.72, cano=0.1, bk=0.84, com_gola=False, cab_y=-1)
    sk = J['saia'] = vazio('saia', (0, 0, 0), pel)
    pano('tun', 9.4, 16.6, 37, 'azul', sk, (0, 0, 13), ach=0.84, pregas=8, fundo=1.3, rasgo=2.2, semente=5)
    tampa(sk, 9.4, 12.4, 'azul', 0.84); a = tubo('tuc', 10.0, 9.2, 24, (0, 0, 27), 'azul', tr, lados=26); a.scale = (1, 0.86, 1)
    barra('tub', sk, 9.4, 16.6, 37, 13, 0.84, 0.84, 'bordado', 'azul_c', 8, 1.3, n=20)
    for k in range(3):
        fio('cin%d' % k, [em_volta(10.4 + k * 0.25, g, 0.84) + (12.6 - k * 1.9,) for g in range(0, 361, 12)], 1.1, ('corda', 'ocre', 'corda')[k], pel)
    fio('cip', [(6, -9.8, 10), (7, -11.4, 3), (6.4, -12.6, -6)], 1.0, 'corda', pel)
    for l, _ in LADOS:      # tornozeleira de contas, pé no chão
        for k in range(7):
            x, y = em_volta(5.4, k * 51, 1); bola('tor_%s%d' % (l, k), 1.1, (x, y, -F.CANELA + 3.4), ('ambar', 'azul_c', 'coral')[k % 3], J['joelho_' + l], seg=8)
    pano('xal', 7.4, 15.6, 21, 'xale', tr, (0, 0.6, 47), ach=0.86, abre=(26, 8), pregas=8, fundo=1.1, bico=6, rasgo=1.8, semente=3)
    franjas('xaf', tr, 15.8, 26.4, 4.6, 0.86, 26, 'xale_c', 40, 372, 8, 1.1)
    bracos(J, 0.82, 'larga', mat='azul', dobra_mat='azul_c', mk=0.82, fechada=True)
    rosto(cab, sobr=0.75, sobr_ang=12, boca='nada', nariz=0.72, queixo=(0.96, 0.94, 0.78))
    for s in (-1, 1):      # os olhos, maiores que os dos outros
        caixa('olg%d' % s, (5.0, 1.0, 4.2), (4.8 * s, -12.0, 0.6), 'olho_branco', cab, 0.8, rot=(0, 0, r(14 * s))); caixa('irg%d' % s, (3.0, 1.0, 4.0), (4.5 * s, -12.5, 0.6), 'iris', cab, 0.6, rot=(0, 0, r(14 * s)))
        caixa('pug%d' % s, (1.6, 0.8, 2.6), (4.5 * s, -12.9, 0.6), 'olho', cab, 0.3, rot=(0, 0, r(14 * s))); caixa('brg%d' % s, (1.0, 0.8, 1.0), (4.5 * s - 0.7, -13.3, 1.6), 'olho_branco', cab, 0.1); caixa('cig%d' % s, (5.4, 1.1, 0.9), (4.9 * s, -12.3, 2.9), 'olho', cab, 0.2, rot=(0, r(4 * s), r(14 * s)))
    mechas(cab, CAB, 91, comp=1.25, solto=0.42, frente=False)
    franja(cab, CAB, 23, n=13, baixo=7.4, lado=3)
    for k in range(4):      # o xale enrolado até o nariz
        anel('xab%d' % k, 12.4 - k * 0.2, 2.9, (0, -1.4 + k * 0.4, -6.4 - k * 3.0), ('xale', 'xale_c', 'xale', 'xale_e')[k], cab, rot=(r(8 - k * 5), r((-1) ** k * 6), 0))
    caixa('xap', (8, 2.2, 21), (9.4, 10.4, -20), 'xale', cab, 1.0, rot=(r(6), r(-8), 0), dobra=0.9)
    fio('ade', [(-13, -4, 9), (-14.6, -2, 2), (-14.8, -1.6, -5)], 1.3, 'cabelo', cab); bola('adb', 1.7, (-14.8, -1.6, -6.4), 'azul_c', cab, seg=10); bola('adc', 1.3, (-14.8, -1.6, -9), 'ambar', cab, seg=10)
    os_ = J['osso'] = vazio('ossinho', (0, -2, -5), J['punho_dir'])      # o brinquedo: um bicho comprido, feito de vértebras num barbante
    fio('osf', [(0, 0, 0), (0, -1, -9), (1.4, -1, -19), (-1.2, -1, -27)], 0.5, 'corda', os_)
    for k in range(7):
        bola('osv%d' % k, 2.5 - k * 0.24, (1.2 * math.sin(k * 1.1), -1, -8.4 - k * 3.1), 'osso' if k % 2 == 0 else 'osso_e', os_, esc=(1.25, 0.9, 0.7), seg=12)
        cone('ose%d' % k, 0.9, 0.1, 2.6, 'osso', os_, (1.2 * math.sin(k * 1.1) + 2.4, -1, -8.4 - k * 3.1), (0, r(60), 0), 5)


def m_nur(J, a, q):      # as duas mãos juntas na frente, segurando o barbante
    braco(J, 'dir', -26 - a * 3, 2, -78, 0, -16); braco(J, 'esq', -24 + a * 3, 2, -84, 0, -26)


G11 = {'azul': '#3c6696', 'azul_e': '#294a72', 'azul_c': '#5f8cba', 'bordado': '#e2d8bc', 'ocre': '#b4763a', 'prata': '#c4c8cc', 'prata_e': '#7c848c', 'ambar': '#e09a34', 'coral': '#c05a44', 'tinta': '#284a78', 'corda': '#b89a68', 'couro': '#7a5236', 'osso': '#ddd2b8', 'osso_e': '#b09c7a', 'latao': '#c89a48', 'cobre': '#b8703c', 'barro': '#b0683e', 'barro_c': '#c98656', 'couro_c': '#946a48', 'laranja': '#d87830', 'folha': '#7c9448', 'palha': '#d4b068', 'palha_escura': '#a07c3c', 'agua': '#5aa8c0',
       'casaca': '#74465a', 'casaca_c': '#94627a', 'cartola': '#3c3240', 'mala': '#8c5c3a', 'xale': '#d8ccb0', 'xale_c': '#ece4cc', 'xale_e': '#b4a684'}
CORES = {
    'zaira': {'pele': '#8c5a3e', 'pele_funda': '#5c3624', 'iris': '#5c86a8', 'cabelo': '#d4d0c8', 'cabelo_claro': '#f0ece4', 'cabelo_escuro': '#a8a49c', 'camisa': '#c8b48c', 'camisa_clara': '#e0d0ac', 'saia': '#c4ae84', 'calca': '#a8946c', 'bota': '#6a4a32'},
    'sadi': {'pele': '#c0a27a', 'escamas': '#96784e', 'ventre': '#e4d6b0', 'olho_reptil': '#6ab0c4', 'camisa': '#d8ccb0', 'camisa_clara': '#ece4cc', 'calca': '#b09a74', 'crista': '#3c6c9c', 'crista_clara': '#74a4cc', 'garra': '#5a4a3c'},
    'mirra': {'pele': '#80523a', 'pele_funda': '#543222', 'iris': '#8a5a2c', 'cabelo': '#241a18', 'cabelo_claro': '#403030', 'cabelo_escuro': '#161012', 'camisa': '#d2b88a', 'camisa_clara': '#ead8b0', 'saia': '#8e4c36', 'calca': '#5e3a2c', 'bota': '#7a5236'},
    'uba': {'pele': '#b07c54', 'pele_funda': '#7e5236', 'iris': '#4e6a3a', 'cabelo': '#7a3e22', 'cabelo_claro': '#a05c34', 'cabelo_escuro': '#562a18', 'camisa': '#66785a', 'camisa_clara': '#869674', 'calca': '#6a5844', 'bota': '#4e3828'},
    'tome': {'pele': '#d8a684', 'pele_funda': '#a86e54', 'iris': '#5a7a8c', 'cabelo': '#8c8680', 'cabelo_claro': '#bab4ac', 'cabelo_escuro': '#66605c', 'camisa': '#dcd4c0', 'camisa_clara': '#f0e8d4', 'calca': '#4e4a58', 'bota': '#3a2c28'},
    'nur': {'pele': '#a06c48', 'pele_funda': '#74482e', 'iris': '#4a90b0', 'cabelo': '#2c2020', 'cabelo_claro': '#4a3834', 'cabelo_escuro': '#1c1414', 'camisa': '#3c6696', 'camisa_clara': '#5f8cba', 'calca': '#345a86', 'bota': '#a06c48', 'sola': '#74482e'},
}
QG = (220, 256, 110, 222)


def mundo(J, no):
    """Onde está a junta no mundo, sem esperar o Blender recalcular a cena."""
    m = Matrix.Identity(4); fila = []
    while no:
        fila.append(no); no = no.parent
    for o in reversed(fila):
        m = m @ Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
    return m


def apruma(f, nome, lado='dir', tomba=(0, 4), chao=None, folga=0.0, caido=(90, 0, 0)):
    """O que está na mão fica em pé no mundo, seja qual for o ângulo do braço. chao: distância da mão até a ponta de baixo, para ela parar no chão."""
    def g(J, q):
        f(J, q); o = J[nome]
        if 'casa' not in o:
            o['casa'] = tuple(o.location)
        o.location = o['casa']; m = Matrix.Identity(3)
        for p in ('tronco', 'ombro_' + lado, 'cotovelo_' + lado, 'punho_' + lado):
            m = m @ J[p].rotation_euler.to_matrix()
        if q == 'caido':      # caída, a coisa fica deitada ao lado
            o.rotation_euler = tuple(r(x) for x in caido); return
        o.rotation_euler = (m.inverted() @ Euler((r(tomba[0]), r(tomba[1]), 0)).to_matrix()).to_euler()
        if chao:
            z = mundo(J, o).translation.z - chao
            if z < folga:      # a mão desceu: ela escorrega pelo cajado, e a ponta não entra no chão
                o.location = Vector(o['casa']) + m.inverted() @ Vector((0, 0, folga - z))
    return g


def m_zaira(J, a, q):      # uma mão no cajado, a outra recolhida na frente do corpo
    braco(J, 'dir', -10 - a * 5, 15, -72); braco(J, 'esq', -10 + a * 3, 2, -86, 0, -32)


NOVOS = {
    'zaira': (zaira, apruma(jeito_saia(9, 0.6, m_zaira), 'bengala', chao=89, folga=1), QG, ANDA),
    'sadi': (sadi, jeito_saia(3, 0.9, m_sadi), QG, ANDA),
    'mirra': (mirra, apruma(jeito_saia(5, 0.8, m_mirra), 'concha'), QG, ANDA),
    'uba': (uba, apruma(jeito_calca(2, 0.85, m_uba), 'capim', 'esq'), QG, ANDA),
    'tome': (tome, apruma(jeito_calca(4, 0.8, m_tome), 'mala', 'esq', chao=29, folga=1), QG, ANDA),
    'nur': (nur, apruma(jeito_saia(2, 0.8, m_nur), 'osso'), QG, ANDA),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G11, **v} for k, v in CORES.items()}, {})
    F.METAL.update({'prata', 'prata_e', 'latao', 'cobre'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
