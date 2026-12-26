"""Rahal: décimo quarto grupo do elenco com cara própria: a gente de Beira-Funda, a aldeia em cima do Lago fundo, no Verde, mais o
Sangrador e quem luta pela Folha. Mesmo jeito do gente13.py.

    python3 gente14.py piaba --amostras=11 | python3 gente14.py lista
"""
import math
import random
import sys

import gente as N
import gente11 as K
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia, m_junta  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, bolsa, humano, lenco_cabeca, registra, tira  # noqa: E402
from gente5 import G5, bracadeira, capuz, cicatriz, colete_couro, joelheira, mascara  # noqa: E402
from gente7 import G7, QA, QB  # noqa: E402
from gente13 import G13, m_bengala, m_caixa, m_cesto, m_luneta, rolo  # noqa: E402

QL = (220, 256, 110, 222)      # quem luta


def folha(nome, pai, loc, rot=(0, 0, 0), tam=6, mat='folha', larg=0.42):
    """Uma folha: lâmina chata com a nervura clara."""
    v = vazio(nome, loc, pai, rot)
    bola(nome + 'l', tam, (0, 0, -tam), mat, v, esc=(larg, 0.12, 1), seg=14)
    caixa(nome + 'n', (0.7, 1.2, tam * 1.7), (0, -0.4, -tam), 'folha_c', v, 0.2)
    return v


def peixe(nome, pai, loc, tam=6, rot=(0, 0, 0), mat='prata_p'):
    v = vazio(nome, loc, pai, rot)
    bola(nome + 'c', tam, (0, 0, 0), mat, v, esc=(0.34, 0.6, 1), seg=16); bola(nome + 'b', tam * 0.8, (0, -tam * 0.2, 0), 'branco_p', v, esc=(0.3, 0.5, 0.9), seg=14)
    caixa(nome + 'r', (1.0, tam * 0.9, tam * 0.5), (0, 0, -tam * 1.15), mat, v, 0.4); bola(nome + 'o', tam * 0.16, (tam * 0.3, -tam * 0.2, tam * 0.6), 'olho', v, seg=8)
    return v


def rede(nome, pai, z0, z1, raio, graus, mat='rede', ach=0.86, n=9):
    """Rede de pesca enrolada no corpo: linhas cruzadas."""
    a, b = graus
    for k in range(n):
        for s in (-1, 1):
            pts = []
            for i in range(7):
                t = i / 6; g = a + (b - a) * ((k + (t if s > 0 else 1 - t) * 1.6) / (n + 0.6)); x, y = em_volta(raio, g, ach); pts.append((x, y, z0 + (z1 - z0) * t))
            fio('%s%d%d' % (nome, k, s), pts, 0.55, mat, pai)


def piaba(J):       # Dona Piaba: redonda e baixa, touca de escama, avental de pele de peixe, colar de guelra, concha na mão, saia molhada na barra
    pel, tr, cab = humano(J, 0.86, 1.24, barriga=11, busto=13, saias=(15.6, 25, ((0.72, 'molhado', 12),)))
    pano('ave', 17, 23.4, 38, 'escama', J['saia'], (0, -1.4, 4), ach=0.86, abre=(180, 226), pregas=4, fundo=0.8)
    for i in range(5):          # as escamas do avental
        for k in range(6 - i % 2):
            bola('esa%d%d' % (i, k), 2.5, (-9.4 + k * 3.8 + (i % 2) * 1.9, -19.4 - i * 0.7, -4 - i * 5), ('escama_c', 'escama')[(i + k) % 2], J['saia'], esc=(1, 0.3, 1), seg=10)
    faixa_cintura(pel, 18, 13, 'laranja', 5); peixe('pxc', pel, (17.6, -5, 4), 6.4)
    bracos(J, 1.14, 'dobrada', mk=1.06, fechada=True)
    co = vazio('concha', (0, -1, -5), J['punho_dir']); fio('coc', [(0, 0, 12), (0, 0, -16)], 1.0, 'madeira_clara', co); bola('cob', 4.0, (0, -1.6, -18), 'madeira', co, esc=(1, 1, 0.6), seg=16)
    fio('col', [em_volta(12.4, g, 0.9) + (43 - 5 * math.cos(r(g)),) for g in range(-150, 151, 25)], 0.8, 'corda', tr)
    for k in range(7):
        cone('dnt%d' % k, 1.4, 0.2, 5, 'osso', tr, (-9 + k * 3, -12.6 - 1.8 * math.sin(math.pi * k / 6), 38 - 3 * math.sin(math.pi * k / 6)), (r(180), 0, 0), 6)
    rosto(cab, sobr=1.1, sobr_ang=-6, boca='sorriso', nariz=1.2, idade=1, queixo=(1.4, 1.04, 0.9))
    for s in (-1, 1):
        bola('boch%d' % s, 4.0, (8 * s, -9.6, -4), 'pele_rosada', cab, esc=(1, 0.5, 0.86), seg=14); anel('arg%d' % s, 2.8, 0.7, (13.4 * s, -1.4, -6.4), 'cobre', cab, rot=(r(90), 0, 0))
    mechas(cab, CAB, 301, comp=0.6, solto=0.05, frente=False); franja(cab, CAB, 31, n=13, baixo=8.6, lado=-4)
    bola('touca', 14.6, (0, 2.4, 5), 'escama', cab, esc=(1.02, 1, 0.94), seg=28)
    for i in range(4):
        for k in range(11):
            g = -100 + k * 20 + (i % 2) * 10; q = 14.8 * math.cos(r(8 + i * 18)); x, y = em_volta(q, g); bola('tes%d%d' % (i, k), 2.4, (x, y + 2.4, 5 + 14.6 * math.sin(r(8 + i * 18)) * 0.94), ('escama_c', 'escama')[(i + k) % 2], cab, esc=(1, 1, 0.6), seg=8)
    for s in (-1, 1):
        folha('tba%d' % s, cab, (3 * s, 16, 12), (r(-30), r(-26 * s), 0), 6, 'laranja')


def cumbuca(J):     # Mestre Cumbuca: comprido e torto, bata de fibra, cabaças de todo tamanho penduradas, óculos de casca, cuia na cabeça, ramos no cinto
    pel, tr, cab = humano(J, 1.08, 0.92, cab_y=-4, saias=(12.4, 18.6, ((0.55, 'folha_e', 3), (0.62, 'laranja', 2), (0.9, 'folha_e', 4))))
    pano('manto', 11.6, 19, 34, 'palha', tr, (0, 0, 46), ach=0.84, abre=(0, 40), pregas=14, fundo=1.4, rasgo=6, semente=4)
    for k in range(16):
        g = 24 + k * 20.8; x, y = em_volta(19.4, g, 0.84); fio('frj%d' % k, [(x * 0.96, y * 0.96, 16), (x * 1.04, y * 1.04, 9 - (k * 5) % 6)], 0.8, 'palha_escura', tr)
    for k, (g, z, q, m) in enumerate(((-66, 4, 5.6, 'cabaca'), (-34, 1, 4.0, 'cabaca_e'), (38, 2, 4.6, 'cabaca'), (70, 6, 6.4, 'cabaca_e'), (108, 3, 4.4, 'cabaca'))):
        x, y = em_volta(17.4, g, 0.88); bola('cab%d' % k, q, (x, y, z - 5), m, pel, seg=16); bola('cat%d' % k, q * 0.6, (x, y, z - 5 + q * 1.15), m, pel, seg=12); tubo('caf%d' % k, 0.9, 1.0, 3, (x, y, z + q * 1.6 - 2), 'folha_e', pel, lados=8)
    faixa_cintura(pel, 15, 12, 'laranja', 4)
    for k in range(5):
        folha('ram%d' % k, pel, (-7 + k * 3.4, -13.4, 15), (r(158), r(-20 + k * 10), 0), 6.4, ('folha', 'folha_c')[k % 2])
    bracos(J, 0.92, 'larga', mk=0.96)
    rosto(cab, sobr=1.7, sobr_ang=-12, boca='mansa', nariz=1.7, idade=3, queixo=(0.96, 1.04, 1.04)); barba(cab, 13, 0.92, CAB, n=17, volume=7.4)
    for s in (-1, 1):       # óculos de casca de noz
        anel('ocu%d' % s, 4.0, 1.1, (4.9 * s, -13.0, 0.6), 'cabaca_e', cab, rot=(r(82), 0, r(10 * s))); bola('ocv%d' % s, 3.3, (4.9 * s, -12.6, 0.6), 'vidro', cab, esc=(1, 0.22, 1), seg=14)
    caixa('ocp', (3, 1, 1), (0, -14.2, 1), 'cabaca_e', cab, 0.3); mechas(cab, CAB, 311, comp=0.9, solto=0.2, frente=False, voltas=(16, 4, 30)); cabelao(cab, CAB, 17, 11, 80, 31, solto=2.4)
    b = bola('cuia', 14.8, (0, 1.6, 8.6), 'cabaca', cab, esc=(1.04, 1.02, 0.78), seg=30); anel('cuib', 14.9, 1.0, (0, 1.6, 8.2), 'cabaca_e', cab, esc=(1.04, 1.02, 1))
    for k in range(9):          # desenho a fogo na cuia
        x, y = em_volta(14.9, -80 + k * 20); caixa('cud%d' % k, (3, 1, 3), (x, y + 1.6, 12.4), 'fuligem', cab, 0.3, rot=(r(-26), r(45), r(-80 + k * 20)))
    fio('cuh', [(2, 1, 19), (3, 0, 23), (6, -1, 25)], 1.2, 'folha_e', cab); folha('cuf', cab, (6, -1, 25), (0, r(-70), 0), 5)


def moema(J):       # Moema da canoa: ombro de remo, regata listrada, calça enrolada, remo comprido, tatuagem de onda no braço, trança grossa com pena
    pel, tr, cab = humano(J, 1.04, 1.04, busto=8.6, cano=6, cinto='corda')
    for k in range(4):
        caixa('lis%d' % k, (26.6, 16.6, 2.6), (0, 0, 13 + k * 7.4), 'azul_l', tr, 5.4)
    for l, s in LADOS:
        tubo('brc' + l, 8.2, 8.6, 6, (0, 0, -9), 'camisa_clara', J['joelho_' + l], lados=20)
    faixa_cintura(pel, 14.6, 12, 'laranja', 6); fio('fxp', [(8, -13.6, 10), (10, -15, 0), (8, -14.6, -10)], 1.8, 'laranja', pel)
    bracos(J, 1.12, 'curta', mk=1.1, fechada=True)
    for k in range(3):          # as ondas tatuadas
        fio('tat%d' % k, [(-5.6, -1.6, -9 - k * 3), (-4.4, -4, -8 - k * 3), (-2, -5.4, -10 - k * 3), (0.6, -5.6, -8 - k * 3), (3, -4.8, -10 - k * 3)], 0.6, 'tinta_a', J['ombro_esq'])
    re = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('rem', 1.5, 1.6, 128, (0, 0, 40), 'madeira_clara', re, lados=10)
    bola('rep', 8, (0, 0, 52), 'madeira', re, esc=(0.95, 0.2, 1.9), seg=20); caixa('red', (12, 2.2, 3), (0, 0, 50), 'laranja', re, 0.5); caixa('ret', (9, 2, 2.6), (0, 0, -82), 'madeira', re, 0.6)
    rosto(cab, sobr=1.2, sobr_ang=8, boca='sorriso', nariz=1.15, idade=0, queixo=(1.1, 1.0, 0.9))
    mechas(cab, CAB, 321, comp=0.9, solto=0.05, frente=False); franja(cab, CAB, 32, n=14, baixo=7.6, lado=-7)
    fio('fit', [em_volta(14.9, g) + (6.6,) for g in range(0, 361, 24)], 1.0, 'laranja', cab)
    for k in range(12):
        bola('trc%d' % k, 4.4 - k * 0.2, (-10.4 - math.sin(k * 0.3) * 2.4 + (k % 2) * 1.3, 9 - min(k, 5) * 3.2, -3 - k * 3.4), CAB[k % 3], cab, esc=(1.1, 1, 0.8), seg=14)
    anel('trn', 2.6, 1.0, (-12, -7.6, -43), 'laranja', cab); folha('pen', cab, (-13, 6, 8), (r(150), r(-40), 0), 7, 'branco_p', 0.3); folha('pen2', cab, (-13, 7, 6), (r(140), r(-64), 0), 6, 'laranja', 0.3)


def canico(J):      # Caniço: magro feito vara, camisa de folha trançada, chapéu cônico de palha, vara e cordão de peixes nas costas
    pel, tr, cab = humano(J, 1.12, 0.8, cano=4, cinto='corda', cab_y=-2)
    for i in range(5):          # a esteira trançada do colete
        for k in range(6):
            caixa('est%d%d' % (i, k), (4, 1.4, 5.6), (-8.4 + k * 3.4, -7.4, 12 + i * 5.8), ('palha', 'palha_escura')[(i + k) % 2], tr, 0.4); caixa('esc%d%d' % (i, k), (4, 1.4, 5.6), (-8.4 + k * 3.4, 7.4, 12 + i * 5.8), ('palha', 'palha_escura')[(i + k) % 2], tr, 0.4)
    va = vazio('varal', (4, 9.4, 42), tr, (0, r(66), 0)); tubo('vrl', 1.3, 1.6, 64, (0, 0, 32), 'madeira', va, lados=10)
    for k in range(5):
        peixe('px%d' % k, tr, (-22 + k * 10.6, 12.4, 26 + (k % 2) * 2 + (k - 2) * 1.4), 6 - (k % 3) * 0.7, (0, 0, r(90)), ('prata_p', 'escama')[k % 2])
        fio('pxf%d' % k, [(-22 + k * 10.6, 10.6, 41 + (k - 2) * 4.4 - 5), (-22 + k * 10.6, 12, 32 + (k - 2) * 1.4)], 0.5, 'corda', tr)
    bracos(J, 0.84, 'curta', mk=1.0, fechada=True); folha('br', J['ombro_dir'], (5, -3, 2), (0, r(20), 0), 5)
    rosto(cab, sobr=1.0, sobr_ang=-14, boca='mansa', nariz=1.5, idade=1, queixo=(0.9, 1.0, 1.04)); mechas(cab, CAB, 331, comp=1.0, solto=0.2, frente=False, voltas=(30, 16, 4)); barba(cab, 3, 0.86, CAB, n=13, volume=6.6)
    ch = vazio('chapeu', (0, 0.6, 7), cab, (r(-4), r(4), 0)); pano('chc', 0.8, 25, 17, 'palha', ch, (0, 0, 17), ach=1, pregas=0)
    for k in range(5):
        anel('cha%d' % k, 5 + k * 4.8, 0.6, (0, 0, 13.6 - k * 3.1), 'palha_escura', ch)
    folha('chf', ch, (0, -6, 14), (r(60), 0, 0), 7)


def tainha(J):      # Tainha: quem corta tora para a serraria; larga de ombro, camisa xadrez, machado nas costas, serragem no cabelo curto, luvas
    pel, tr, cab = humano(J, 0.96, 1.14, busto=9.6, cano=15, cinto='couro')
    for k in range(4):
        caixa('xh%d' % k, (28.8, 17.9, 1.5), (0, 0, 11 + k * 8), 'xadrez', tr, 5.6)
    for k in range(5):
        caixa('xv%d' % k, (1.5, 18.2, 33), (-11 + k * 5.5, 0, 25), 'xadrez', tr, 0.4)
    for s in (-1, 1):
        fio('sus%d' % s, [(6.4 * s, -9.6, 10), (8 * s, -10, 28), (8 * s, -4, 44), (6 * s, 6, 42), (2 * s, 10, 24), (3 * s, 9.6, 10)], 1.5, 'couro_escuro', tr)
    mc = vazio('mach', (3, 11.6, 27), tr, (0, r(-36), 0)); tubo('mcc', 1.5, 1.8, 58, (0, 0, 28), 'madeira_clara', mc, lados=10); caixa('mcf', (15, 2.6, 11), (5, 0, 23), 'ferro', mc, 1.0); caixa('mcg', (3, 2, 14), (12.6, 0, 23), 'ferro_claro', mc, 0.6)
    bracos(J, 1.18, 'dobrada', mk=1.0, fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 6.4, 5.4, 9, (0, 0, -13), 'couro_c', J['cotovelo_' + l], lados=18); joelheira(J, l, 'couro')
    rosto(cab, sobr=1.5, sobr_ang=10, boca='seria', nariz=1.15, idade=1, queixo=(1.2, 1.0, 0.94)); cicatriz(cab, 6, -4, 30, 8)
    mechas(cab, CAB, 341, comp=0.8, solto=0.35, frente=False); franja(cab, CAB, 34, n=14, baixo=8, lado=5)
    lenco = tubo('ltx', 14.8, 14.9, 4, (0, 0.6, 7.4), 'laranja', cab, lados=30); lenco.rotation_euler = (r(-8), 0, 0)
    rnd = random.Random(8)
    for k in range(16):         # serragem
        g, z = rnd.uniform(0, 360), rnd.uniform(6, 13); x, y = em_volta(math.sqrt(max(20, 15.6 ** 2 - z * z)), g); bola('srr%d' % k, 0.9, (x, y + 0.6, z + 2), 'serragem', cab, seg=6)


def garca(J):       # Vó Garça: velhinha de pescoço comprido, xale de rede cinza, coque com agulhas de osso, saia de retalho azul, novelo na mão
    pel, tr, cab = humano(J, 0.9, 0.84, busto=6.6, cab_y=-7, saias=(12.4, 20, ((0.3, 'remendo', 9), (0.62, 'azul_l', 7), (0.88, 'remendo', 5))))
    pano('xale', 11, 22.6, 32, 'xale', tr, (0, 0, 47), ach=0.86, abre=(0, 60), pregas=8, fundo=1.4, rasgo=5, semente=6, bico=9); rede('rd', tr, 44, 18, 21, (40, 320), 'rede', n=15)
    bracos(J, 0.86, 'longa', mk=0.9, fechada=True)
    nv = vazio('novelo', (0, -4, -6), J['punho_esq']); bola('nvb', 6.4, (0, 0, 0), 'corda', nv, seg=20)
    for k in range(7):
        anel('nva%d' % k, 6.4, 0.7, (0, 0, 0), ('corda', 'corda_e')[k % 2], nv, rot=(r(k * 26), r(k * 41), 0))
    fio('nvf', [(0, 0, -6), (3, 0, -14), (-2, 1, -22), (4, 2, -30)], 0.6, 'corda', nv)
    rosto(cab, sobr=0.9, sobr_ang=-10, boca='mansa', nariz=1.7, idade=3, queixo=(0.86, 1.0, 0.84), cor_sobr='cabelo_claro')
    mechas(cab, CAB, 351, comp=0.7, solto=0.0, frente=False); franja(cab, CAB, 35, n=12, baixo=9.4, lado=5); bola('coq', 7.4, (0, 7, 15), 'cabelo', cab, esc=(1, 1, 0.9), seg=20)
    for k in range(3):
        a = -50 + k * 48; tubo('agu%d' % k, 0.5, 0.9, 30, (0, 7, 15), 'osso', cab, rot=(r(20), r(a), 0), lados=8).location = (math.sin(r(a)) * 15, 7, 15 + math.cos(r(a)) * 15)


def pitu(J):        # Pitu: criança de barriga de fora, calção enorme amarrado com cipó, pote de vaga-lumes, cabelo de susto, um chinelo só
    pel, tr, cab = humano(J, 0.62, 0.74, barriga=7, cano=2, cinto='corda', com_gola=False, camisa='pele')
    pano('cal', 11, 14.4, 25, 'azul_l', pel, (0, 0, 9), ach=0.84, pregas=7, fundo=1.0, rasgo=3, semente=3); fio('cip', [em_volta(12, g, 0.84) + (8,) for g in range(0, 361, 30)], 1.3, 'folha_e', pel); fio('cipp', [(3, -11, 8), (5, -13, 2), (4, -13, -6)], 1.0, 'folha_e', pel)
    bola('umb', 1.0, (0, -9.4, 13), 'pele_funda', tr, seg=8); fio('cor', [(-6, -5, 40), (0, -8.8, 32), (6, -5, 40)], 0.7, 'corda', tr); cone('crd', 1.4, 0.2, 5, 'osso', tr, (0, -9, 30.6), (r(180), 0, 0), 7)
    bracos(J, 0.72, 'curta', mat='pele', mk=0.8, fechada=True)
    po = vazio('pote', (0, -2, -9), J['punho_dir']); tubo('pov', 4.6, 5.0, 10, (0, 0, 4), 'vidro', po, lados=18); tubo('pot', 4.4, 4.4, 2.4, (0, 0, 6.4), 'couro', po, lados=18); fio('poa', [(-4, 0, 6), (0, 0, 13), (4, 0, 6)], 0.7, 'corda', po)
    for k, (x, y, z) in enumerate(((-2, -4.6, 1), (2.4, -4.4, -2.4), (0.4, -5, -4), (-2.8, -4, -3.6), (1.6, -4.8, 2.4))):
        bola('vag%d' % k, 1.4, (x, y, z), 'lume', po, seg=8)
    rosto(cab, sobr=1.0, sobr_ang=-4, boca='sorriso', nariz=0.8, idade=0, queixo=(1.1, 0.98, 0.74)); mechas(cab, CAB, 361, comp=1.2, solto=0.8, frente=False); franja(cab, CAB, 36, n=13, baixo=6.4, lado=4)


def barreiro(J):    # Zé do Barreiro: cria capivarão; coberto de barro até o peito, chapelão mole, colar de capim, balde, pé descalço, barriga de contente
    pel, tr, cab = humano(J, 0.94, 1.2, barriga=13, cano=2, cinto='corda')
    rnd = random.Random(12)
    for k in range(26):         # os respingos de barro
        g, z = rnd.uniform(-90, 90), rnd.uniform(4, 34); x, y = em_volta(15.4 + (3 if z < 22 else 0), g, 0.72); bola('brr%d' % k, rnd.uniform(1.4, 3.2), (x, y - 1.2, z), 'barro', tr, esc=(1.1, 0.4, 0.9), seg=8)
    for l, s in LADOS:
        tubo('lam' + l, 7.8, 7.0, 24, (0, 0, -8), 'barro', J['joelho_' + l], lados=20, dobra=0.8); caixa('laf' + l, (10.6, 19, 7.6), (0, -4, -6), 'barro', J['tornozelo_' + l], 3)
    fio('cap', [em_volta(13.6, g, 0.86) + (44 - 6 * math.cos(r(g)),) for g in range(0, 361, 24)], 1.7, 'folha', tr)
    for k in range(9):
        g = -96 + k * 24; x, y = em_volta(14.8, g, 0.86); folha('cpf%d' % k, tr, (x, y, 44 - 6 * math.cos(r(g))), (0, r(g * 0.4), r(g)), 5, ('folha', 'folha_c')[k % 2], 0.3)
    bracos(J, 1.12, 'curta', mk=1.14, fechada=True)
    ba = vazio('balde', (0, 0, -8), J['punho_esq']); tubo('bab', 7.4, 5.8, 13, (0, 0, -3), 'madeira', ba, lados=20); anel('ba1', 7.4, 0.7, (0, 0, -4.4), 'ferro', ba); anel('ba2', 6.4, 0.7, (0, 0, -12), 'ferro', ba); bola('bac', 6.8, (0, 0, -3), 'folha', ba, esc=(1, 1, 0.4), seg=16); fio('baa', [(-7, 0, -4), (0, 0, 6), (7, 0, -4)], 0.8, 'corda', ba)
    rosto(cab, sobr=1.7, sobr_ang=-12, boca='sorriso', nariz=1.7, idade=1, queixo=(1.4, 1.06, 0.96)); mechas(cab, CAB, 371, comp=1.0, solto=0.2, frente=False, voltas=(30, 16, 4)); barba(cab, 5, 1.24, CAB, n=19)
    chapeu(cab, 'palha', 'barro', aba=29, copa=(11, 14.4, 10), cai=9, pregas=3, onda=3.4, ang=4); bola('brt', 3, (6, -13, -1), 'barro', cab, esc=(1.2, 0.4, 0.8), seg=10)


def jurema(J):      # Jurema Pé-Mole: caça sem ser ouvida; pintura de listra no rosto, capa curta de folha, aljava, cano de pano no pé, cabelo raspado em faixa
    pel, tr, cab = humano(J, 1.02, 0.94, busto=8, cano=2, cinto='couro')
    colete_couro(tr, 'couro_c', 0.98, 2)
    mt = J['manto'] = vazio('manto', (0, 1.6, 46), tr)
    rnd = random.Random(21)
    for i in range(4):
        for k in range(13):
            g = 46 + k * 22.4 + (i % 2) * 10; x, y = em_volta(13 + i * 1.9, g, 0.86); folha('cf%d%d' % (i, k), mt, (x, y, 2 - i * 6.2), (0, 0, r(g)), rnd.uniform(5.6, 7.6), ('folha', 'folha_e', 'folha_c')[(i + k) % 3], 0.5)
    for l, s in LADOS:
        for k in range(5):
            anel('pan%s%d' % (l, k), 6.4 - k * 0.2, 1.4, (0, 0, -12 - k * 3.8), ('pano_sujo', 'bandagem')[k % 2], J['joelho_' + l], rot=(r(7 * (-1) ** k), 0, 0))
        caixa('pem' + l, (9.4, 18, 7), (0, -4, -6.4), 'pano_sujo', J['tornozelo_' + l], 3)
    bracos(J, 0.98, 'curta', mk=1.0, fechada=True)
    for l, s in LADOS:
        bracadeira(J, l, 'couro'); fio('brf' + l, [(5.8 * s, 0, -4), (7.4 * s, 1, -10), (6.8 * s, 2, -15)], 0.8, 'laranja', J['ombro_' + l])
    aj = vazio('aljava', (7, 11, 30), tr, (0, r(24), 0)); tubo('alj', 5, 4.2, 30, (0, 0, 13), 'couro_escuro', aj, lados=18)
    for k in range(4):
        tubo('fl%d' % k, 0.6, 0.6, 12, (-2 + k * 1.4, (k % 2) * 1.6, 22), 'madeira_clara', aj, lados=6); caixa('fp%d' % k, (0.6, 3.4, 5), (-2 + k * 1.4, (k % 2) * 1.6, 21), 'branco_p', aj, 0.2)
    rosto(cab, sobr=1.2, sobr_ang=13, boca='seria', nariz=1.05, idade=0, queixo=(1.04, 1.0, 0.9))
    caixa('pin', (18, 1.0, 2.6), (0, -12.7, -3.4), 'folha_e', cab, 0.4)
    for s in (-1, 1):
        for k in range(2):
            caixa('pi%d%d' % (s, k), (5.4, 0.9, 1.3), (6.6 * s, -11.2 + k * 0.5, -6 - k * 2.4), 'folha_e', cab, 0.3, rot=(0, r(14 * s), r(26 * s)))
    bola('raspa', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30); mechas(cab, CAB, 381, comp=1.1, solto=0.25, frente=False, voltas=(74, 62)); franja(cab, CAB, 38, n=9, baixo=8, lado=3)
    for k in range(8):
        bola('rab%d' % k, 4.2 - k * 0.3, (math.sin(k) * 0.8, 15 + k * 0.9, 9 - k * 3.4), CAB[k % 3], cab, esc=(1.2, 1, 0.9), seg=12)


def sangrador(J):   # O Sangrador: avental de borracha manchado, máscara de bico, óculos redondos verdes, frascos vermelhos no peito, tubo enrolado, mãos enluvadas compridas
    pel, tr, cab = humano(J, 1.14, 0.94, cano=16, cab_y=-6)
    J['avental'] = av = vazio('avental', (0, 0, 10), pel); pano('ave', 14.4, 18.4, 52, 'borr', av, (0, -0.8, 0), ach=0.84, abre=(180, 168), pregas=4, fundo=0.8, rasgo=3, semente=2)
    caixa('avp', (19, 2.2, 24), (0, -9.6, 26), 'borr', tr, 1.4)
    rnd = random.Random(5)
    for k in range(11):
        bola('man%d' % k, rnd.uniform(1.4, 3.4), (rnd.uniform(-8, 8), -10.8, rnd.uniform(14, 36)), 'sangue', tr, esc=(1, 0.24, 1.2), seg=10)
    for k in range(7):
        bola('mav%d' % k, rnd.uniform(1.6, 3.6), (rnd.uniform(-7, 7), -14 - k * 0.3, -6 - k * 5), 'sangue', av, esc=(1, 0.24, 1.3), seg=10)
    casaco = pano('cas', 13.4, 24, 66, 'casaca', tr, (0, 0, 46), ach=0.84, abre=(0, 104), pregas=7, fundo=1.6, rasgo=4, semente=9)
    for k in range(5):          # os frascos
        x = -9 + k * 4.5; z = 30 - abs(k - 2) * -1.0; tubo('frv%d' % k, 1.7, 1.9, 8, (x, -12.4, z), 'sangue_v' if k % 2 == 0 else 'lodo', tr, lados=12); tubo('frt%d' % k, 1.4, 1.4, 2, (x, -12.4, z + 1.8), 'couro_escuro', tr, lados=10)
    caixa('frc', (23, 1.8, 2.4), (0, -11.8, 27), 'couro_escuro', tr, 0.6); rolo('tub', pel, (-15.6, 0, 1), 6, 4, 'sangue_v', 'borr', rot=(0, r(84), 0), grosso=1.0, passo=1.6)
    bracos(J, 0.96, 'longa', mat='casaca', dobra_mat='borr', mk=1.12, fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 6.6, 5.2, 15, (0, 0, -7), 'borr', J['cotovelo_' + l], lados=18); anel('lub' + l, 6.6, 0.9, (0, 0, -7.4), 'sangue', J['cotovelo_' + l])
    rosto(cab, sobr=1.2, sobr_ang=16, boca='nada', nariz=1.0, idade=1); mechas(cab, CAB, 391, comp=1.0, solto=0.1, frente=False); cabelao(cab, CAB, 24, 12, 84, 39, solto=1.6)
    bola('msk', 12.6, (0, -1.4, -4.4), 'couro_m', cab, esc=(1.05, 1.06, 0.86), seg=28); b = cone('bic', 6.2, 1.0, 25, 'couro_m', cab, (0, -11, -5), (r(104), 0, 0), 18, True); anel('bia', 6.6, 0.9, (0, -11.6, -5), 'latao', cab, rot=(r(104), 0, 0))
    for s in (-1, 1):
        anel('oca%d' % s, 4.0, 1.2, (5 * s, -13.2, 1.2), 'latao', cab, rot=(r(84), 0, r(14 * s))); bola('ocv%d' % s, 3.5, (5 * s, -12.6, 1.2), 'lodo', cab, esc=(1, 0.3, 1), seg=14)
    chapeu(cab, 'casaca', 'sangue', aba=22, copa=(12, 13, 9), cai=1, onda=0.6, z=10)


def folheiro(J):    # quem luta pela Folha: coberto de folha da cabeça aos ombros, máscara de casca com dois furos, cipó no braço, saia de fibra
    pel, tr, cab = humano(J, 1.0, 0.98, cano=2, cinto='corda')
    pano('sf', 12.6, 17.6, 25, 'palha_escura', pel, (0, 0, 12), ach=0.82, pregas=13, fundo=1.3, rasgo=9, semente=7)
    rnd = random.Random(44)
    for i in range(3):
        for k in range(17):
            g = k * 21.2 + (i % 2) * 10; x, y = em_volta(13.4 + i * 2, g, 0.86); folha('of%d%d' % (i, k), tr, (x, y, 47 - i * 6.4), (r(6), 0, r(g)), rnd.uniform(6, 8), ('folha', 'folha_e', 'folha_c')[(i * 2 + k) % 3], 0.5)
    bracos(J, 1.0, 'curta', mk=1.02, fechada=True)
    for l, s in LADOS:
        fio('cpo' + l, [em_volta(5.6 - k * 0.12, k * 60) + (-1 - k * 1.1,) for k in range(15)], 0.8, 'folha_e', J['cotovelo_' + l]); fio('cpp' + l, [em_volta(7.2 - k * 0.1, k * 60) + (-2 - k * 1.6,) for k in range(15)], 0.8, 'folha_e', J['joelho_' + l])
    rosto(cab, sobr=1.0, sobr_ang=10, boca='nada', nariz=0.6)
    bola('mas', 13.4, (0, -2.2, -1), 'casca', cab, esc=(0.94, 0.98, 1.12), seg=28)
    for s in (-1, 1):
        bola('olb%d' % s, 2.6, (4.8 * s, -14.2, 1), 'olho', cab, esc=(1.2, 0.5, 0.8), seg=12); bola('oll%d' % s, 0.9, (4.8 * s, -15.2, 1), 'lume', cab, seg=8); caixa('rsc%d' % s, (1.2, 1, 9), (7.4 * s, -13, -6), 'folha_c', cab, 0.3, rot=(0, r(12 * s), 0))
    caixa('rsm', (1.4, 1.2, 11), (0, -15.2, 7), 'laranja', cab, 0.3)
    for k in range(26):
        g = k * 27.7; q = 13.8 if k % 3 else 11; x, y = em_volta(q, g); z = 9 + (k % 3) * 3.6; folha('cg%d' % k, cab, (x, y + 1, z + 3), (r(-20 * math.cos(r(g))), r(-22 * math.sin(r(g))), r(g)), 7.4, ('folha', 'folha_e', 'folha_c')[k % 3], 0.5)
    for k in range(7):
        folha('ct%d' % k, cab, (-6 + k * 2, 2, 15), (r(168), r(-50 + k * 17), 0), 9, ('folha_c', 'folha')[k % 2], 0.34)


def m_balde(J, a, q):
    braco(J, 'esq', 2 + a * 3, 12, -10)


def m_pote(J, a, q):
    braco(J, 'dir', -30, 6, -64)


def m_novelo(J, a, q):
    braco(J, 'esq', -16, 2, -84, 0, -26); braco(J, 'dir', -20 + a * 3, 4, -88, 0, -30)


def m_concha(J, a, q):
    braco(J, 'dir', -14 - a * 6, 10, -66)


CORES = {
    'piaba': {'pele': '#9a5e3e', 'pele_funda': '#6c3e2a', 'pele_rosada': '#ba7252', 'iris': '#3a2a18', 'cabelo': '#2a2422', 'cabelo_claro': '#4a403c', 'cabelo_escuro': '#1a1616', 'camisa': '#e0d4b0', 'camisa_clara': '#f2ead0', 'saia': '#3e6e74', 'bota': '#7a5236'},
    'cumbuca': {'pele': '#7a4a30', 'pele_funda': '#52301f', 'iris': '#5a8a4a', 'cabelo': '#b0a896', 'cabelo_claro': '#d6cebc', 'cabelo_escuro': '#867e70', 'camisa': '#a87a42', 'camisa_clara': '#c89c60', 'saia': '#8a6236', 'bota': '#5a4028'},
    'moema': {'pele': '#b06e44', 'pele_funda': '#7e4a2e', 'iris': '#2e5a5a', 'cabelo': '#1e1a1e', 'cabelo_claro': '#3c343c', 'cabelo_escuro': '#121014', 'camisa': '#ece2c4', 'camisa_clara': '#fff6dc', 'calca': '#5a4e44', 'bota': '#8a5a38'},
    'canico': {'pele': '#a8683e', 'pele_funda': '#76462a', 'iris': '#4a3a1c', 'cabelo': '#4a382c', 'cabelo_claro': '#6e5644', 'cabelo_escuro': '#30241c', 'camisa': '#8a9a5a', 'camisa_clara': '#a8b878', 'calca': '#6e6048', 'bota': '#8a5a36'},
    'tainha': {'pele': '#c08a62', 'pele_funda': '#8e5e42', 'iris': '#4a6a3a', 'cabelo': '#8a4a24', 'cabelo_claro': '#b06a3a', 'cabelo_escuro': '#5e3018', 'camisa': '#a43e2c', 'camisa_clara': '#c65e44', 'calca': '#4a5260', 'bota': '#5a3a24'},
    'garca': {'pele': '#8e5a40', 'pele_funda': '#64402e', 'iris': '#6a7a8a', 'cabelo': '#dcd8d0', 'cabelo_claro': '#f6f2ea', 'cabelo_escuro': '#aaa69e', 'camisa': '#5a7288', 'camisa_clara': '#7e96aa', 'saia': '#3e5a76', 'xale': '#8a94a0', 'bota': '#4a3a30'},
    'pitu': {'pele': '#8a5234', 'pele_funda': '#5e3622', 'iris': '#2e2014', 'cabelo': '#201814', 'cabelo_claro': '#40322a', 'cabelo_escuro': '#120e0c', 'camisa': '#8a5234', 'calca': '#8a5234', 'bota': '#7a4830'},
    'barreiro': {'pele': '#a06a44', 'pele_funda': '#70462e', 'iris': '#4a3218', 'cabelo': '#5a4030', 'cabelo_claro': '#7e5e48', 'cabelo_escuro': '#3e2c20', 'camisa': '#c0a86a', 'camisa_clara': '#d8c288', 'calca': '#5e5e4a', 'bota': '#6a4a32'},
    'jurema': {'pele': '#90583a', 'pele_funda': '#623a26', 'iris': '#7a9a3a', 'raspado': '#4a3024', 'cabelo': '#1c1614', 'cabelo_claro': '#3a2e2a', 'cabelo_escuro': '#100c0c', 'camisa': '#6a5a40', 'camisa_clara': '#887858', 'calca': '#4e5a3a', 'bota': '#5a4832'},
    'sangrador': {'pele': '#c8b0a0', 'pele_funda': '#90786a', 'iris': '#7a2a22', 'cabelo': '#8a8a84', 'cabelo_claro': '#b0b0a8', 'cabelo_escuro': '#62625e', 'camisa': '#c8c0a8', 'camisa_clara': '#e0dac4', 'calca': '#3a3c42', 'bota': '#26242a'},
    'folheiro': {'pele': '#84563a', 'pele_funda': '#5a3826', 'iris': '#4a6a2a', 'cabelo': '#2a201a', 'cabelo_claro': '#463a30', 'cabelo_escuro': '#1a1410', 'camisa': '#6a5c3e', 'camisa_clara': '#867654', 'calca': '#5a5a3a', 'bota': '#6a4a30'},
}
G14 = {'folha': '#4e8a3a', 'folha_c': '#86b852', 'folha_e': '#2e5e2c', 'escama': '#6a9a9e', 'escama_c': '#a8d0c8', 'molhado': '#28484e', 'laranja': '#d8722c', 'cabaca': '#c89048', 'cabaca_e': '#8a5a28', 'azul_l': '#2e6478', 'tinta_a': '#26404e', 'prata_p': '#a8b8bc', 'branco_p': '#ece6d6',
       'rede': '#c8bc94', 'xadrez': '#3a2422', 'serragem': '#e8c878', 'remendo': '#a86a4a', 'lume': '#e8ff8a', 'barro': '#7a5438', 'borr': '#4e3a30', 'casaca': '#2e3238', 'sangue_v': '#b02a20', 'lodo': '#7ec06a', 'couro_m': '#6a4a30', 'casca': '#8a6a44'}
AP = lambda f: K.apruma(f, 'bengala', chao=84, folga=1)
NOVOS = {
    'piaba': (piaba, jeito_saia(1, 0.65, m_concha), QA, ANDA),
    'cumbuca': (cumbuca, jeito_saia(7, 0.7), QA, ANDA),
    'moema': (moema, AP(jeito_calca(2, 0.95, m_bengala)), QB, ANDA),
    'canico': (canico, jeito_calca(6, 0.95), QB, ANDA),
    'tainha': (tainha, jeito_calca(3, 1.0), QA, ANDA),
    'garca': (garca, jeito_saia(7, 0.5, m_novelo), QA, ANDA),
    'pitu': (pitu, jeito_calca(0, 1.1, m_pote), QA, ANDA),
    'barreiro': (barreiro, jeito_calca(-1, 0.75, m_balde), QA, ANDA),
    'jurema': (jurema, jeito_calca(5, 1.0), QL, None),
    'sangrador': (sangrador, jeito_calca(6, 0.95), QL, None),
    'folheiro': (folheiro, jeito_calca(7, 1.0), QL, None),
}


def roda(novos, cores, comuns, manchas=None):
    registra(novos, {k: {**G5, **G7, **G13, **comuns, **v} for k, v in cores.items()}, manchas or {})
    F.METAL.update({'cobre', 'ferro', 'ferro_claro', 'latao', 'lata'}); F.SEM_TONS.update({'chama_clara', 'lume', 'olho_casco', 'olho_casco_claro', 'olho_r'})
    if sys.argv[1] in (manchas or {}):
        F.METAL.update({'pele', 'chapa'})
    if sys.argv[1] == 'lista':
        print(' '.join(novos))
    else:
        N.main()


if __name__ == '__main__':
    roda(NOVOS, CORES, G14)
