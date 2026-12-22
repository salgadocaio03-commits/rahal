"""Gente da rua: os oito moradores que andam pelo Ponto Final (cada um com um ofício que se vê na roupa)
e o carregador ferido das caravanas. Mesmo jeito de usar do gente5.py:
    python3 gente6.py padeira            (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente6.py lista
"""
import math
import os
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, fio, franja, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia, lagarto  # noqa: E402
from gente3 import faixa_cintura, na_mao  # noqa: E402
from gente4 import CAB, ESC, bolsa, escamado, ferida, humano, lenco_cabeca, registra, tira, turbante  # noqa: E402
from gente5 import G5, bracadeira, colete_couro, mascara  # noqa: E402


def ferreiro(J):        # morador 1: braço de bigorna, avental de couro queimado, careca com suíças, martelo no cinto
    pel, tr, cab = humano(J, 0.98, 1.16, barriga=6, cano=13, cadarco=False)
    caixa('av', (21, 2.6, 24), (0, -13.4, 20), 'couro', tr, 1.4, dobra=0.5)
    for s in (-1, 1):
        caixa('av_a%d' % s, (3, 1.8, 18), (7.8 * s, -10.4, 38), 'couro_escuro', tr, 0.5, rot=(r(-18), r(5 * s), 0))
    av = J['avental'] = vazio('avental', (0, -12.8, 9), pel)
    caixa('av_s', (25, 2.4, 27), (0, -1.4, -10), 'couro', av, 1.4, dobra=0.6)
    for k in range(4):
        caixa('queim%d' % k, (3.4 - k % 2, 1, 2.6), (-7 + k * 4.6, -3, -4 - (k * 7) % 15), 'couro_escuro', av, 0.4, rot=(0, r(k * 30), 0))
    faixa_cintura(pel, 16, 11, 'couro_escuro', 5)
    mr = vazio('martelo', (17, -2, 6), pel, (r(6), r(-6), 0))
    tubo('mar_c', 1.2, 1.3, 22, (0, 0, -2), 'madeira', mr, lados=9)
    caixa('mar_h', (6, 11, 6), (0, 0, 3), 'metal', mr, 1.0)
    bracos(J, 1.2, 'curta', mk=1.14, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, raio=6.2)
    rosto(cab, sobr=1.6, sobr_ang=8, boca='seria', nariz=1.4, idade=1, queixo=(1.24, 1.02, 0.92))
    barba(cab, 1.6, 1.16, CAB, n=17, volume=7.6, bigode=True)
    for s in (-1, 1):
        for k in range(5):
            bola('sui%d%d' % (s, k), 2.6, (12.6 * s, -4 + k * 1.6, 1 - k * 1.4), CAB[k % 3], cab, esc=(0.6, 1, 1.4), seg=10)


def tecela(J):          # morador 2: a tecelã, saia de retalhos, novelos na cintura, coque com duas agulhas
    pel, tr, cab = humano(J, 0.97, 0.94, busto=9.4, cano=12)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 12.4, 21, 48, 'saia', sa, (0, 0, 0), ach=0.8, pregas=11, fundo=1.5)
    for k in range(9):
        a = r(-80 + k * 20)
        z = -12 - (k * 11) % 20
        rr = 14.2 + (11 - z) * 0.17
        caixa('ret%d' % k, (7, 1.6, 7), (math.sin(a) * rr, -math.cos(a) * rr * 0.82, z - 11), ('fita', 'pano_claro', 'azul')[k % 3], sa, 0.6, rot=(r(-9), r(k * 23), a))
    faixa_cintura(pel, 13.4, 12, 'fita', 5)
    for k, (x, m) in enumerate(((-13, 'azul'), (-9.4, 'ouro'), (13.4, 'pano_claro'))):
        bola('nov%d' % k, 4.4, (x, -8 + k, 5 - k), m, pel, seg=16)
        anel('nov_a%d' % k, 4.3, 0.5, (x, -8 + k, 5 - k), 'fita', pel, rot=(r(50), r(k * 40), 0))
    pano('xale', 9.4, 17, 17, 'xale', tr, (0, 0, 50), ach=0.78, abre=(0, 40), pregas=8, fundo=0.9)
    bracos(J, 0.92, 'dobrada', mk=0.92)
    rosto(cab, sobr=0.95, sobr_ang=2, boca='mansa', nariz=0.95, queixo=(1.0, 0.98, 0.86))
    mechas(cab, CAB, 141, comp=0.66, solto=0.08, frente=False)
    franja(cab, CAB, 7, n=11, baixo=8.4, lado=5)
    bola('coque', 7.6, (0, 9, 13), 'cabelo', cab, esc=(1, 1, 0.9), seg=18)
    for s in (-1, 1):
        fio('agu%d' % s, [(-10 * s, 8, 20), (10 * s, 10, 8)], 0.7, 'madeira_clara', cab)
        bola('agu_b%d' % s, 1.5, (-10 * s, 8, 20), 'fita', cab, seg=10)


def benzedeira(J):      # morador 3: a mais velha da rua, xale escuro de franja, ramo de ervas na mão, corcunda, contas
    pel, tr, cab = humano(J, 0.9, 1.0, busto=8.6, cab_y=-4, cano=10)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 13, 20, 50, 'saia', sa, (0, 0, 0), ach=0.8, pregas=9, fundo=1.2)
    pano('saia_b', 20, 20.4, 3, 'fita', sa, (0, 0, -47), ach=0.8, pregas=9, fundo=1.2)
    pano('xale', 9.6, 20, 30, 'xale', tr, (0, 0, 51), ach=0.8, abre=(0, 34), pregas=9, fundo=1.0, rasgo=5, semente=9)
    for k in range(9):
        a = r(-62 + k * 15.5)
        bola('conta%d' % k, 1.7, (math.sin(a) * 9.4, -11.6 + abs(k - 4) * 0.7, 40 - math.cos(a) * 8), ('fita', 'ouro', 'pano_claro')[k % 3], tr, seg=10)
    bracos(J, 0.86, 'longa', mk=0.9, fechada=True)
    rm = J['ramo'] = vazio('ramo', (0, -2, -5), J['punho_dir'])
    for k in range(7):
        a = r(-50 + k * 16)
        fio('ramo%d' % k, [(0, 0, -5), (math.sin(a) * 5, -1, 6), (math.sin(a) * 10, -2, 15 + (k % 2) * 3)], 0.7, 'folha', rm)
        for j in range(3):
            bola('fo%d%d' % (k, j), 2.0, (math.sin(a) * (4 + j * 3), -1.6, 5 + j * 5), ('folha', 'folha_clara')[(k + j) % 2], rm, esc=(0.8, 0.5, 1.3), seg=8)
    rosto(cab, sobr=1.1, sobr_ang=-6, boca='mansa', nariz=1.3, idade=3, queixo=(0.98, 1.0, 0.84))
    mechas(cab, CAB, 151, comp=0.7, solto=0.12, frente=False)
    lenco_cabeca(cab, 'lenco')


def aguadeiro(J):       # morador 4: vende água, turbante claro, colete azul, odre grande a tiracolo e canecas penduradas
    pel, tr, cab = humano(J, 1.05, 0.96, cano=12, cadarco=False)
    pano('tun', 13.2, 16.6, 25, 'camisa', pel, (0, 0, 13), ach=0.78, pregas=7, fundo=0.9)
    for s in (-1, 1):
        caixa('col%d' % s, (7.4, 3, 33), (8 * s, -8.0, 28), 'azul', tr, 1.6, rot=(0, r(-3 * s), 0))
        pontos('col_p%d' % s, (5.0 * s, -10, 42), (5.0 * s, -10, 14), 7, 'ouro', tr, tam=(1.2, 0.8, 1.2))
    caixa('col_c', (24, 3, 34), (0, 7.4, 27), 'azul', tr, 1.8)
    faixa_cintura(pel, 13.8, 11.6, 'fita', 6)
    tira(tr, 'couro_escuro', 1)
    bola('odre', 9.4, (17, 6, 10), 'couro', tr, esc=(0.72, 0.9, 1.5), seg=24)
    tubo('odre_b', 2.2, 2.8, 6, (17, 5, 26), 'couro_escuro', tr, lados=12)
    for k in range(3):
        c = vazio('can%d' % k, (-14.6 + k * 1.2, -7 + k * 5.6, 5), pel, (r(k * 8 - 8), r(8), 0))
        tubo('caneca%d' % k, 3.0, 2.6, 6.4, (0, 0, -3), 'metal', c, lados=14)
        anel('asa%d' % k, 2.0, 0.5, (-3.4, 0, -3), 'metal', c, rot=(r(90), 0, 0))
    bracos(J, 0.92, 'dobrada', mk=1.0)
    rosto(cab, sobr=1.2, sobr_ang=-9, boca='sorriso', nariz=1.25)
    barba(cab, 2, 0.9, CAB, n=9, volume=5.6)
    mechas(cab, CAB, 161, comp=0.6, solto=0.05, voltas=(12, 4), frente=False)
    turbante(cab, 'pano_claro', 'branco')


def oleiro(J):          # morador 5 (Escamado): barro até o cotovelo, pilha de tigelas nas costas, crista curta
    pel, tr, cab = escamado(J, 0.98, 1.02)
    caixa('peito_v', (10, 2.0, 24), (0, -8.4, 28), 'ventre', tr, 1.6)
    colete_couro(tr, 'couro', 0.98, 0)
    faixa_cintura(pel, 13.8, 12, 'fita', 6)
    av = J['avental'] = vazio('avental', (0, -12.0, 8), pel)
    caixa('av_s', (17, 2.2, 23), (0, -1, -9), 'lona', av, 1.2, dobra=0.5)
    for k in range(4):
        bola('mancha%d' % k, 2.6, (-5 + k * 3.4, -2.0, -4 - (k * 5) % 13), 'barro', av, esc=(1.2, 0.3, 0.9), seg=10)
    pl = vazio('pilha', (0, 17, 22), tr)
    for k in range(6):
        cone('tig%d' % k, 10.6 - k * 0.9, 6.0 - k * 0.6, 6, ('barro', 'barro_claro')[k % 2], pl, (0, 0, k * 5.4), (r(180), 0, 0), 24)
        anel('tig_a%d' % k, 10.5 - k * 0.9, 0.8, (0, 0, 3 + k * 5.4), 'azul' if k % 2 else 'pano_claro', pl)
    for s in (-1, 1):
        caixa('alca%d' % s, (3, 1.6, 30), (7.4 * s, -8.8, 31), 'corda', tr, 0.5)
        fio('alca_o%d' % s, [(7.4 * s, -8, 47), (8 * s, 3, 49), (6 * s, 13, 40)], 1.2, 'corda', tr)
    bracos(J, 0.96, 'curta', mk=1.06, garras='garra')
    for lado, s in LADOS:
        bola('barro_%s' % lado, 5.4, (0, 0, -10), 'barro', J['cotovelo_' + lado], esc=(1.04, 1.04, 1.9), seg=18)
    lagarto(J, tr, cab, foc=0.88, crista='espinhos', grosso=1.04)


def cantora(J):         # morador 6: vestido vermelho de barra larga, violão nas costas, cabelo cacheado enorme, flor
    pel, tr, cab = humano(J, 1.0, 0.92, busto=9.6, cano=17)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 12, 23, 40, 'saia', sa, (0, 0, 0), ach=0.8, pregas=12, fundo=2.0)
    pano('babado', 22, 26, 9, 'saia_clara', sa, (0, 0, -36), ach=0.8, pregas=15, fundo=2.0)
    faixa_cintura(pel, 13, 12, 'ouro', 4)
    vi = vazio('violao', (0, 12.6, 24), tr, (0, r(28), 0))
    for z, q in ((-6, 11), (8, 8.6)):
        o = tubo('vio%d' % z, q, q, 6.4, (0, 0, z), 'madeira_clara', vi, lados=28)
        o.rotation_euler = (r(90), 0, 0)
    o = tubo('vio_b', 3.6, 3.6, 0.8, (0, 3.6, 3), 'couro_escuro', vi, lados=20)
    o.rotation_euler = (r(90), 0, 0)
    caixa('vio_c', (4, 2.6, 34), (0, 1.8, 31), 'madeira', vi, 0.6)
    caixa('vio_h', (6.4, 2.4, 9), (0, 1.6, 51), 'couro_escuro', vi, 0.8)
    for k in range(3):
        caixa('vio_l%d' % k, (0.5, 0.6, 54), (-1.2 + k * 1.2, 4.2, 20), 'metal', vi, 0.1)
    tira(tr, 'fita', -1)
    bracos(J, 0.88, 'curta', mk=0.92)
    for k in range(3):
        anel('pul%d' % k, 5.0, 0.8, (0, 0, -13 - k * 2.6), ('ouro', 'azul', 'ouro')[k], J['cotovelo_dir'])
    rosto(cab, sobr=0.95, sobr_ang=-9, boca='sorriso', nariz=1.0, queixo=(1.0, 0.98, 0.86))
    for k in range(58):         # cachos em volta da cabeça toda
        t, a = math.acos(1 - 1.36 * (k + 0.5) / 58), k * 2.39996
        x, y, z = math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)
        if y < -0.28 and z < 0.62:
            continue
        bola('cacho%d' % k, 5.4 + (k % 3) * 0.7, (x * 16, y * 15 + 3, z * 15 + 3), CAB[k % 3], cab, seg=12)
    for k in range(5):
        a = r(k * 72)
        bola('petala%d' % k, 2.6, (15 + math.sin(a) * 1.0, -8.4 + math.cos(a) * 2.6, 9 + math.sin(a) * 2.6), 'flor', cab, seg=10)
    bola('miolo', 1.8, (17, -9, 9), 'ouro', cab, seg=10)


def catador(J):         # morador 7: rapaz de boné virado, macacão de um ombro só, óculos na testa, saco de ferro-velho
    pel, tr, cab = humano(J, 0.94, 0.9, cano=15)
    caixa('mac_p', (18, 2.4, 20), (0, -9.4, 21), 'macacao', tr, 1.2, dobra=0.5)
    caixa('mac_b', (9, 1.6, 7), (0, -11.0, 23), 'macacao_claro', tr, 0.7)
    caixa('mac_a', (3.4, 1.8, 18), (7 * 1, -8.6, 38), 'macacao', tr, 0.5, rot=(r(-13), r(5), 0))
    caixa('mac_c', (3.4, 1.8, 42), (2.0, 8.6, 25), 'macacao', tr, 0.5, rot=(0, r(14), 0))
    fio('mac_s', [(-7, -9, 30), (-12, -7, 18), (-10, -8, 6)], 1.5, 'macacao', tr)      # a alça que caiu
    bolsa(pel, -15, 'lona', 1.3)
    for k in range(3):
        caixa('ferro%d' % k, (2.4, 2.4, 13 - k * 3), (-17 + k * 2.6, -4 + k * 3, 6 + k), ('metal', 'cobre', 'ferro')[k], pel, 0.5, rot=(r(10 * k - 10), r(-14 + k * 11), 0))
    caixa('rem', (8, 1.6, 9), (0, -7.0, -12), 'remendo', J['coxa_dir'], 0.6, rot=(0, r(-10), 0))
    bracos(J, 0.86, 'dobrada', mk=0.96)
    rosto(cab, sobr=1.05, sobr_ang=-9, boca='sorriso', nariz=0.95, queixo=(1.0, 0.98, 0.84))
    mechas(cab, CAB, 171, comp=0.7, solto=0.2, voltas=(26, 14, 4), frente=False)
    franja(cab, CAB, 8, n=8, baixo=7.0, lado=3)
    bola('bone', 14.6, (0, 1.4, 5.6), 'fita', cab, esc=(1.02, 1.02, 0.78), seg=30)
    anel('bone_b', 14.7, 1.1, (0, 1.2, 6.6), 'couro_escuro', cab)
    caixa('pala', (17, 12, 1.8), (0, 19, 5.6), 'fita', cab, 0.8, rot=(r(-14), 0, 0))
    for s in (-1, 1):
        a = anel('oc%d' % s, 3.8, 1.2, (4.8 * s, -13.4, 11.0), 'couro_escuro', cab, rot=(r(68), 0, 0))
        b = tubo('oc_v%d' % s, 3.3, 3.3, 1.0, (4.8 * s, -13.6, 11.0), 'vidro', cab, lados=16)
        b.rotation_euler = (r(68), 0, 0)


def anciao(J):          # morador 8 (Escamado): escama clara de velho, manto verde, bengala de osso, óculos de aro
    pel, tr, cab = escamado(J, 0.94, 0.96, cab_y=-6)
    pano('manto_s', 13, 18.6, 44, 'saia', pel, (0, 0, 12), ach=0.78, abre=(0, 26), pregas=8, fundo=1.1)
    pano('xale', 9.8, 19, 27, 'xale', tr, (0, 0, 50), ach=0.8, abre=(0, 40), pregas=8, fundo=0.9)
    pano('xale_b', 18.6, 19.2, 2.6, 'fita', tr, (0, 0, 24.4), ach=0.8, abre=(0, 40), pregas=8, fundo=0.9)
    faixa_cintura(pel, 13.6, 12, 'fita', 5)
    bracos(J, 0.9, 'longa', mk=0.96, fechada=True, garras='garra')
    bg = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir'])
    tubo('beng', 1.5, 1.1, 62, (0, 0, 17), 'osso', bg, lados=10)
    fio('beng_c', [(0, 0, 16), (0, -2, 21), (0, -7, 22), (0, -9, 18)], 1.8, 'osso', bg)
    lagarto(J, tr, cab, foc=0.92, crista='espinhos', grosso=0.92)
    fio('barbicha', [(0, -20, -6), (0, -21, -12), (0, -19, -18)], 1.4, 'pano_claro', cab)


def ferido(J):          # o carregador que sobrou do assalto: braço na tipoia, cabeça enfaixada, camisa rasgada
    pel, tr, cab = humano(J, 0.97, 1.08, cano=12, cadarco=False)
    faixa_cintura(pel, 15, 11, 'corda', 4)
    tira(tr, 'bandagem', -1, larg=4.6)
    bracos(J, 1.06, 'curta', mk=1.06, fechada=True)
    ferida(J['coxa_dir'], 0, 0, -14, h=11, raio=8.0)
    for k in range(3):
        caixa('rasg%d' % k, (5 - k, 1.2, 3), (-4 + k * 5, -10.6, 14 + k * 7), 'sangue', tr, 0.8, rot=(0, r(20 + k * 25), 0))
    rosto(cab, sobr=1.3, sobr_ang=-12, boca='seria', nariz=1.2, queixo=(1.16, 1, 0.9))
    barba(cab, 1.4, 1.0, CAB, n=13, volume=6.4, bigode=False)
    mechas(cab, CAB, 181, comp=0.9, solto=0.24)
    franja(cab, CAB, 9, n=8, baixo=7.6, lado=2)
    b = tubo('faixa', 14.2, 14.4, 6, (0, 0.2, 8.0), 'bandagem', cab, lados=30)
    b.rotation_euler = (r(10), r(8), 0)
    bola('faixa_s', 3.0, (-8, -11.6, 9), 'sangue', cab, esc=(1, 0.5, 0.8), seg=10)


CORES = {
    'ferreiro': {'pele': '#8e5a3c', 'pele_funda': '#643c28', 'cabelo': '#3a3030', 'cabelo_claro': '#5a4e4c', 'cabelo_escuro': '#241c1c', 'camisa': '#8a6a4a', 'camisa_clara': '#aa8862', 'calca': '#4a443e', 'bota': '#33281f', 'couro': '#7a4a2a'},
    'tecela': {'pele': '#c08c66', 'pele_funda': '#8e5e42', 'cabelo': '#3a2a1a', 'cabelo_claro': '#5c4630', 'cabelo_escuro': '#261a10', 'camisa': '#d8c8a4', 'camisa_clara': '#eee0c0', 'saia': '#4e6a5a', 'calca': '#46604f', 'xale': '#a8586a', 'bota': '#4a3424', 'fita': '#c0503a'},
    'benzedeira': {'pele': '#7a5038', 'pele_funda': '#543424', 'cabelo': '#c8c2ba', 'cabelo_claro': '#e2ded8', 'cabelo_escuro': '#9a948c', 'camisa': '#a8743a', 'camisa_clara': '#c89250', 'saia': '#8a4a30', 'calca': '#7c4029', 'xale': '#3e3648', 'lenco': '#d8b860', 'fita': '#c84a3a', 'bota': '#3a2a20'},
    'aguadeiro': {'pele': '#a06a48', 'pele_funda': '#744830', 'cabelo': '#2a1c14', 'cabelo_claro': '#483226', 'cabelo_escuro': '#1a120c', 'camisa': '#dcd0b0', 'camisa_clara': '#f0e8d0', 'calca': '#6e6450', 'bota': '#4e3826', 'azul': '#3a6a8a', 'fita': '#b8542e'},
    'oleiro': {'pele': '#8a9a68', 'escamas': '#62744a', 'ventre': '#d8d2a0', 'camisa': '#c8b894', 'camisa_clara': '#e0d4b4', 'calca': '#6c5c46', 'fita': '#a85a34', 'crista': '#b0583a', 'crista_clara': '#d88452'},
    'cantora': {'pele': '#6e4430', 'pele_funda': '#4a2c1e', 'cabelo': '#2a1814', 'cabelo_claro': '#4a2e24', 'cabelo_escuro': '#1a0e0c', 'camisa': '#b8392e', 'camisa_clara': '#d85a48', 'saia': '#b8392e', 'saia_clara': '#e08a4a', 'calca': '#8a2a22', 'fita': '#e0a030', 'bota': '#42261c'},
    'catador': {'pele': '#cc9a74', 'pele_funda': '#9a6a4c', 'cabelo': '#8a4a24', 'cabelo_claro': '#b06a38', 'cabelo_escuro': '#5e3016', 'camisa': '#c8b080', 'camisa_clara': '#e0cc9e', 'macacao': '#4a6880', 'macacao_claro': '#6888a0', 'calca': '#4a6880', 'fita': '#a8442e', 'bota': '#4a3626'},
    'anciao': {'pele': '#b0a488', 'escamas': '#8a8068', 'ventre': '#e6dec2', 'camisa': '#e0d8c0', 'camisa_clara': '#f2ecda', 'saia': '#5c6a58', 'calca': '#525f4f', 'xale': '#3e5a4c', 'fita': '#c89a3a', 'crista': '#8a9a94', 'crista_clara': '#b8c4bc'},
    'ferido': {'pele': '#a8704c', 'pele_funda': '#784a32', 'cabelo': '#1e1612', 'cabelo_claro': '#3c2e26', 'cabelo_escuro': '#14100c', 'camisa': '#7e6a52', 'camisa_clara': '#9e886c', 'calca': '#4e4638', 'bota': '#3a2a1c'},
}
G6 = {'barro': '#b8683e', 'barro_claro': '#d08a58', 'flor': '#f0c0c8', 'folha': '#5a7a3a', 'folha_clara': '#86a454', 'sangue': '#7e2a20', 'vidro': '#8ac0c8', 'osso': '#dcd2b4', 'cobre': '#b86a3a', 'branco': '#f6f0e2', 'azul': '#3e6a90', 'lona': '#b09a6e'}


def m_ramo(J, a, q):
    braco(J, 'dir', -28, 4, -62)


def m_ferido(J, a, q):      # o braço esquerdo dobrado na tipoia, sem balançar
    braco(J, 'esq', -22, -8, -92)


QA = (200, 236, 100, 206)
NOVOS = {
    'ferreiro': (ferreiro, jeito_calca(4, 0.9), QA, ANDA),
    'tecela': (tecela, jeito_saia(3, 0.7), QA, ANDA),
    'benzedeira': (benzedeira, na_mao(jeito_saia(13, 0.55, m_ramo), 'ramo'), QA, ANDA),
    'aguadeiro': (aguadeiro, jeito_calca(2, 0.95), QA, ANDA),
    'oleiro': (oleiro, jeito_calca(7, 0.9), (220, 246, 110, 212), ANDA),
    'cantora': (cantora, jeito_saia(1, 0.75), QA, ANDA),
    'catador': (catador, jeito_calca(5, 1.0), QA, ANDA),
    'anciao': (anciao, na_mao(jeito_calca(12, 0.6, m_ramo), 'bengala'), (220, 246, 110, 212), ANDA),
    'ferido': (ferido, jeito_calca(8, 0.6, m_ferido), QA, ANDA),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G6, **v} for k, v in CORES.items()}, {'oleiro': ESC(), 'anciao': ESC()})
    F.METAL.update({'cobre', 'ferro'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
