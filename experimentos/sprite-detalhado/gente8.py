"""Gente das Cinzas (v59): o Forte da Ferrugem, a Forja dos Trilhos, a Vila Queimada e o Ferro-velho.
    python3 gente8.py cravo            (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente8.py lista
Quem luta (cravo, soldado) depois passa por repartir.py.
"""
import math
import os
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, fio, franja, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cone, jeito_calca, jeito_saia  # noqa: E402
from gente3 import faixa_cintura, na_mao  # noqa: E402
from gente4 import CAB, bolsa, ferida, humano, lenco_cabeca, registra, tira  # noqa: E402
from gente5 import G5, bracadeira, cicatriz, corrente, em_volta, joelheira, mascara, ombreira  # noqa: E402


def engrenagem(pai, loc, q=3.6, mat='cobre', rot=(90, 0, 0), dentes=8):
    en = vazio('engr' + str(loc[0]), loc, pai, tuple(r(a) for a in rot))
    tubo('eg_c', q, q, 1.6, (0, 0, 0.8), mat, en, lados=18)
    tubo('eg_f', q * 0.42, q * 0.42, 1.9, (0, 0, 1.0), 'couro_escuro', en, lados=12)
    for k in range(dentes):
        a = r(k * 360 / dentes)
        caixa('eg_d%d' % k, (q * 0.46, q * 0.46, 1.4), (q * 1.1 * math.cos(a), q * 1.1 * math.sin(a), 0), mat, en, 0.2, rot=(0, 0, a))
    return en


def cravo(J):       # o Tenente: sobretudo cor de sangue seco até o tornozelo, gola alta de cravos de trilho, meia cara de ferro
    pel, tr, cab = humano(J, 1.1, 1.08, cano=20)
    caixa('sb', (28.4, 18, 36), (0, 0, 24), 'casaco', tr, 7.4, dobra=0.5)
    mt = J['manto'] = vazio('manto', (0, 0, 11), pel)
    pano('sobre', 15.2, 24, 62, 'casaco', mt, ach=0.76, abre=(0, 30), pregas=8, fundo=1.2)
    pano('sobre_b', 23.4, 24.4, 4, 'casaco_claro', mt, (0, 0, -57), ach=0.76, abre=(0, 30), pregas=8, fundo=1.2)
    for s in (-1, 1):
        caixa('lap%d' % s, (6, 2, 20), (5.6 * s, -9.4, 35), 'casaco_claro', tr, 0.8, rot=(0, r(-14 * s), 0))
        for k in range(4):
            bola('bt%d%d' % (s, k), 1.3, (5.0 * s, -10.0, 27 - k * 6), 'ferro_claro', tr, seg=8)
    pano('gola', 13.4, 9.4, 11, 'casaco', tr, (0, 1.4, 58), ach=0.86, abre=(0, 50), pregas=1, fundo=0)
    for k in range(9):      # os cravos do trilho, um por linha tomada
        x, y = em_volta(13.2, 100 + k * 20, 0.86)
        cone('crv%d' % k, 1.5, 0.5, 13, 'ferro', tr, (x, y + 1.4, 58), (r(-10), 0, 0), 6)
        bola('crv_c%d' % k, 1.9, (x, y + 0.4, 64.6), 'ferro_claro', tr, esc=(1, 1, 0.5), seg=8)
    faixa_cintura(pel, 15.6, 12, 'couro_escuro', 6)
    engrenagem(pel, (0, -12.4, 11), 4.4)
    tira(tr, 'couro_escuro', 1, 9.8)
    for k in range(3):      # as chaves do Forte
        tubo('chv%d' % k, 0.6, 0.6, 9, (14 + k, -7 + k * 2, 4 - k), 'ferro_claro', pel, rot=(0, r(10 * k - 8), 0), lados=8)
    bracos(J, 1.06, 'longa', mat='casaco', dobra_mat='casaco_claro', mk=1.12, fechada=True)
    ombreira(J, 'dir', 'ferro', 10.6, 3, 2)
    ombreira(J, 'esq', 'cobre', 8.6, 2)
    bracadeira(J, 'esq', 'ferro', raio=6.2)
    rosto(cab, sobr=1.5, sobr_ang=17, boca='seria', nariz=1.2, idade=1, queixo=(1.16, 1.0, 1.0))
    cicatriz(cab, 5.4, 3, -14, 13)
    bola('meia', 13.2, (-0.2, -1.4, -4.6), 'ferro', cab, esc=(1.03, 1.02, 0.72), seg=28)      # o queixo de ferro, rebitado
    for k in range(5):
        caixa('mei_f%d' % k, (1.2, 1.4, 5.4), (-6 + k * 3, -14.2 + abs(k - 2) * 0.9, -7), 'couro_escuro', cab, 0.4)
    for s in (-1, 1):
        bola('mei_r%d' % s, 1.4, (11.4 * s, -7.2, -1.6), 'ferro_claro', cab, seg=8)
    mechas(cab, CAB, 77, comp=0.34, solto=0.0, frente=False)
    franja(cab, CAB, 7, n=11, baixo=2.4, lado=7)
    bola('quepe', 14.6, (0, 1.6, 8), 'casaco', cab, esc=(1.04, 1.04, 0.62), seg=28)
    pano('quepe_a', 14.4, 15.4, 4, 'couro_escuro', cab, (0, 1, 9), ach=1.0, pregas=1, fundo=0)
    caixa('pala', (18, 9, 1.8), (0, -15, 7), 'couro_escuro', cab, 0.8, rot=(r(14), 0, 0))
    engrenagem(cab, (0, -14.6, 12.4), 2.8, 'ferro_claro')


def soldado(J):     # soldado das Cinzas: máscara de filtro com olhos redondos, capa de lona suja de fuligem, bandoleira de ferro
    pel, tr, cab = humano(J, 1.02, 1.1, cano=18)
    caixa('cs', (28.4, 18, 35), (0, 0, 24), 'casaco', tr, 7.2, dobra=0.8)
    pano('cs_b', 14.4, 18.4, 21, 'casaco', pel, (0, 0, 11), ach=0.76, abre=(0, 24), pregas=7, fundo=0.9, rasgo=4, semente=4)
    caixa('plc', (19, 4, 21), (0, -9.4, 30), 'ferro', tr, 2.4)
    for s in (-1, 1):
        for k in range(2):
            bola('plc_r%d%d' % (s, k), 1.2, (7.4 * s, -11.8, 23 + k * 14), 'ferro_claro', tr, seg=8)
    engrenagem(tr, (0, -11.6, 31), 4.4)
    pano('capa', 9.4, 19.6, 26, 'lona', tr, (0, 0, 52), ach=0.82, abre=(0, 44), pregas=8, fundo=1.2, rasgo=6, semente=12)
    faixa_cintura(pel, 15.4, 11, 'couro_escuro', 5)
    bolsa(pel, -15, 'couro', 0.9)
    bracos(J, 1.04, 'longa', mat='casaco', dobra_mat='casaco_claro', mk=1.08, fechada=True)
    ombreira(J, 'dir', 'ferro', 9.4, 3)
    bracadeira(J, 'esq', 'ferro', raio=6.2)
    for l in ('esq', 'dir'):
        joelheira(J, l, 'ferro')
    rosto(cab, sobr=1.2, sobr_ang=10, boca='seria', nariz=1.0)
    bola('msc', 13.8, (0, -0.8, -1.6), 'borracha', cab, esc=(1.02, 1.05, 1.0), seg=30)
    for s in (-1, 1):       # os olhos de vidro
        tubo('ol_a%d' % s, 4.8, 4.4, 4, (5.4 * s, -13.0, 1.6), 'cobre', cab, rot=(r(90), 0, r(12 * s)), lados=20)
        bola('ol_v%d' % s, 3.7, (5.6 * s, -15.0, 1.6), 'vidro', cab, esc=(1, 0.36, 1), seg=16)
    tubo('filtro', 5.2, 4.6, 9, (0, -16.4, -8), 'ferro', cab, rot=(r(74), 0, 0), lados=18)
    for k in range(3):
        anel('flt%d' % k, 5.0 - k * 0.1, 0.7, (0, -14 - k * 2.4, -7.4 - k * 0.7), 'ferro_claro', cab, rot=(r(74), 0, 0))
    fio('tubo', [(3, -17, -10), (9, -13, -20), (14, -4, -28), (13, 8, -34)], 1.6, 'borracha', cab)
    bola('elmo', 15.0, (0, 1.6, 4.4), 'cobre', cab, esc=(1, 1, 0.9), seg=30)
    pano('elmo_aba', 14.4, 19.4, 4.4, 'cobre', cab, (0, 1.0, 8), ach=1.0, pregas=1, fundo=0)
    for k in range(8):
        x, y = em_volta(14.7, -70 + k * 20)
        bola('elm%d' % k, 1.0, (x, y + 1, 9.4), 'ferro_claro', cab, seg=8)


def quiteria(J):    # a intendente: larga e baixa, mangas arregaçadas, ábaco de porcas no peito, molho de chaves, lápis na orelha
    pel, tr, cab = humano(J, 0.93, 1.24, barriga=11, busto=11, cano=16)
    caixa('col', (30.8, 19.4, 33), (0, 0, 23.5), 'casaco', tr, 7.6, dobra=0.7)
    bola('col_b', 11.6, (0, -4.0, 14), 'casaco', tr, esc=(1.24, 0.9, 0.9))
    caixa('col_v', (6, 2, 30), (0, -11.0, 26), 'camisa', tr, 1.0)
    engrenagem(tr, (-9.4, -10.6, 37), 3.2)
    faixa_cintura(pel, 18.8, 11, 'couro_escuro', 6)
    ab = vazio('abaco', (6, -15.4, 24), tr, (r(-8), 0, r(-6)))      # o ábaco de porcas e arruelas
    for s in (-1, 1):
        caixa('ab_l%d' % s, (1.8, 2, 17), (9 * s, 0, 0), 'madeira', ab, 0.4)
        caixa('ab_t%d' % s, (20, 2, 1.8), (0, 0, 8 * s), 'madeira', ab, 0.4)
    for k in range(4):
        z = 5 - k * 3.4
        tubo('ab_f%d' % k, 0.35, 0.35, 17, (0, 0, z), 'ferro_claro', ab, rot=(0, r(90), 0), lados=6)
        for j in range(5):
            bola('ab_c%d%d' % (k, j), 1.4, (-7 + j * 2.1 + (6 if j > k else 0), 0, z), ('cobre', 'ferro', 'vermelho', 'ferro_claro')[k], ab, esc=(0.62, 1, 1), seg=8)
    anel('chv_a', 4.6, 0.8, (-17, -7, 6), 'ferro_claro', pel, rot=(r(80), 0, r(30)))
    for k in range(5):
        tubo('chv%d' % k, 0.7, 0.7, 9, (-17 + (k - 2) * 1.4, -8, -1 - (k % 2) * 2), ('cobre', 'ferro_claro')[k % 2], pel, rot=(0, r((k - 2) * 9), 0), lados=8)
    bracos(J, 1.18, 'curta', mat='camisa', mk=1.14, fechada=True)
    rosto(cab, sobr=1.2, sobr_ang=6, boca='seria', nariz=1.2, idade=1, queixo=(1.24, 1.02, 0.95))
    mechas(cab, CAB, 31, comp=0.3, solto=0.02, frente=False)
    franja(cab, CAB, 21, n=12, baixo=3.4, lado=-6)
    for k in range(3):
        bola('coque%d' % k, 7 - k * 1.6, (0, 8 + k * 2, 13 + k * 5), CAB[k % 3], cab, seg=16)
    fio('fita', [em_volta(14.6, a, 1.0) + (7 + 2 * math.cos(r(a)),) for a in range(-180, 181, 24)], 1.4, 'vermelho', cab)
    tubo('lapis', 0.8, 0.8, 13, (13.4, -3, 4), 'chama', cab, rot=(r(76), 0, r(-8)), lados=6)


def tenaz(J):       # o mestre da Forja: sem camisa debaixo do avental, óculos de solda na testa, tenaz do tamanho dele nas costas
    pel, tr, cab = humano(J, 1.0, 1.26, barriga=8, camisa='pele', com_gola=False, cano=16, cadarco=False)
    caixa('av', (27, 3, 30), (0, -11.8, 23), 'couro', tr, 1.6, dobra=0.5)
    bola('av_b', 9.6, (0, -5.6, 13), 'couro', tr, esc=(1.24, 0.9, 0.9))
    for s in (-1, 1):
        caixa('av_a%d' % s, (3.6, 1.8, 17), (9 * s, -9.4, 42), 'couro_escuro', tr, 0.5, rot=(r(-14), r(7 * s), 0))
        caixa('av_c%d' % s, (3.6, 1.8, 42), (0, 10.4, 28), 'couro_escuro', tr, 0.5, rot=(0, r(32 * s), 0))
    av = J['avental'] = vazio('avental', (0, -11, 9), pel)
    caixa('av_s', (31, 3, 44), (0, -2, -17), 'couro', av, 1.4, dobra=0.7)
    for k in range(6):
        bola('queim%d' % k, 1.6 + k % 3, (-11 + k * 4.4, -3.8, -8 - (k * 11) % 27), 'couro_escuro', av, esc=(1, 0.3, 1.1), seg=10)
    faixa_cintura(pel, 18.4, 10, 'couro_escuro', 6)
    tz = vazio('tenaz', (0, 13, 26), tr, (0, r(34), 0))      # a tenaz
    for s in (-1, 1):
        fio('tz%d' % s, [(3 * s, 0, -36), (2.2 * s, 0, -8), (0, 0, 6), (-5 * s, 0, 15), (-6 * s, 0, 24), (-1.4 * s, 0, 31)], 1.7, 'ferro', tz)
    bola('tz_p', 2.8, (0, -1.4, 6), 'ferro_claro', tz, seg=10)
    bracos(J, 1.24, 'nada', mat='pele', mk=1.3, fechada=True)
    for l, s in LADOS:
        bracadeira(J, l, 'couro_escuro', raio=7.2)
        for k in range(3):
            caixa('qm%s%d' % (l, k), (1.6, 1.2, 5), (2 * s - k * 1.6, -5.6, -5 - k * 5), 'pele_funda', J['ombro_' + l], 0.4, rot=(0, r(30 - k * 26), 0))
    rosto(cab, sobr=1.7, sobr_ang=8, boca='seria', nariz=1.5, idade=2, queixo=(1.24, 1.04, 0.98), cor_sobr='cabelo_claro')
    barba(cab, 12, 1.2, CAB, n=19, volume=9.4)
    for k in range(3):
        anel('br_a%d' % k, 3.4 - k * 0.4, 0.9, (0, -12.6, -15 - k * 4), 'cobre', cab, rot=(r(12), 0, 0))
    bola('careca', 14.2, (0, 0.6, 1.8), 'pele', cab, esc=(0.98, 1, 1), seg=28)
    fio('oc_t', [em_volta(14.8, a, 1.0) + (7,) for a in range(-180, 181, 20)], 1.2, 'couro_escuro', cab)
    for s in (-1, 1):
        tubo('oc%d' % s, 5.0, 4.6, 5, (5.6 * s, -13.0, 8.4), 'cobre', cab, rot=(r(72), 0, r(12 * s)), lados=20)
        bola('oc_v%d' % s, 3.8, (5.9 * s, -15.6, 9.2), 'vidro_solda', cab, esc=(1, 0.4, 1), seg=14)


def nilza(J):       # voltou para a Vila Queimada: xale cinza, mão na terra, uma lata com um broto verde pendurada no peito
    pel, tr, cab = humano(J, 0.93, 0.94, busto=9, cano=12)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 12.4, 20, 47, 'saia', sa, ach=0.8, pregas=10, fundo=1.4, rasgo=4, semente=8)
    pano('saia_b', 19.2, 20.2, 7, 'cinza', sa, (0, 0, -39), ach=0.8, pregas=10, fundo=1.4)
    faixa_cintura(pel, 13, 12, 'corda', 4)
    for k in range(4):      # os saquinhos de semente
        x, y = em_volta(14.6, -64 + k * 42, 0.8)
        bola('sem%d' % k, 3.6, (x, y, 5 - k % 2 * 2), ('couro', 'pano_claro', 'verde_claro', 'couro_escuro')[k], pel, esc=(0.9, 0.8, 1.2), seg=12)
        tubo('sem_a%d' % k, 1.0, 1.7, 3, (x, y, 10 - k % 2 * 2), 'corda', pel, lados=8)
    pano('xale', 9.4, 19.4, 24, 'cinza', tr, (0, 0, 51), ach=0.8, pregas=9, fundo=1.1, rasgo=5, semente=3)
    lt = vazio('lata', (0, -17.4, 25), tr)
    tubo('lt', 5.0, 5.0, 9.4, (0, 0, 0), 'ferro_claro', lt, lados=18)
    tubo('lt_t', 4.5, 4.5, 1, (0, 0, 4.8), 'terra', lt, lados=18)
    fio('broto', [(0, 0, 4), (0.6, 0, 8), (-0.4, 0, 12)], 0.8, 'verde', lt)
    for s, z in ((-1, 9), (1, 11), (-1, 13)):
        bola('fl%d' % z, 2.6, (2.6 * s, -0.4, z), 'verde_claro' if z == 13 else 'verde', lt, esc=(1.2, 0.4, 0.7), seg=12)
    for s in (-1, 1):
        fio('lt_c%d' % s, [(4.6 * s, 0, 4), (8 * s, 7, 18), (6 * s, 14, 27)], 0.7, 'corda', lt)
    bracos(J, 0.9, 'longa', mat='camisa', dobra_mat='camisa_clara', mk=0.98, fechada=True)
    rosto(cab, sobr=1.1, sobr_ang=-6, boca='mansa', nariz=1.1, idade=1, queixo=(1.04, 1.0, 0.92))
    mechas(cab, CAB, 52, comp=0.9, solto=0.06, frente=False)
    franja(cab, CAB, 9, n=12, baixo=6, lado=5)
    lenco_cabeca(cab, 'xale_claro', True, 4)


def fuligem(J):     # criança: jaqueta de soldado que arrasta, cara preta de fuligem, estilingue no bolso, sapato de cada par
    pel, tr, cab = humano(J, 0.66, 0.74, cano=10)
    caixa('jq', (22, 14.4, 31), (0, 0, 22), 'casaco', tr, 5.6, dobra=0.9)
    pano('jq_b', 11.4, 15.6, 25, 'casaco', pel, (0, 0, 11), ach=0.78, abre=(0, 30), pregas=7, fundo=1.0, rasgo=8, semente=14)
    for k in range(3):
        bola('jq_t%d' % k, 1.3, (2.6, -8.0, 33 - k * 8), 'cobre' if k != 1 else 'ferro', tr, seg=8)
    caixa('jq_r', (7, 1.6, 7), (-6, -7.8, 16), 'xale_claro', tr, 0.5, rot=(0, r(9), 0))
    pontos('jq_rp', (-9, -9, 19.4), (-3, -9, 19.9), 4, 'pano_claro', tr)
    faixa_cintura(pel, 11.6, 12, 'corda', 3)
    fio('est', [(9, -9, 2), (9, -9.4, 9), (6, -9.6, 14)], 1.0, 'madeira', pel)
    fio('est2', [(9, -9.4, 9), (12.4, -9, 14)], 1.0, 'madeira', pel)
    fio('est3', [(6, -9.6, 14), (9, -12, 7), (12.4, -9, 14)], 0.6, 'vermelho', pel)
    bracos(J, 0.86, 'larga', mat='casaco', dobra_mat='casaco_claro', mk=0.8, fechada=True)
    rosto(cab, sobr=0.9, sobr_ang=-4, boca='mansa', nariz=0.8, queixo=(0.96, 0.98, 0.8))
    for k, (x, z, a) in enumerate(((-6, -3, 20), (6.4, -4.6, -30), (1, 7, 80))):
        caixa('ful%d' % k, (4.4, 0.9, 6.4), (x, -12.6 + abs(x) * 0.12, z), 'carvao', cab, 1.0, rot=(0, r(a), 0))
    mechas(cab, CAB, 19, comp=0.46, solto=0.5, frente=True, voltas=(70, 54, 38, 22, 8))
    fio('ocl', [em_volta(14.6, a, 1.0) + (9,) for a in range(-180, 181, 20)], 1.0, 'couro_escuro', cab)
    for s in (-1, 1):
        tubo('ocr%d' % s, 4.0, 3.8, 3.4, (4.8 * s, -13.6, 9.6), 'ferro', cab, rot=(r(76), 0, r(12 * s)), lados=16)
        bola('ocv%d' % s, 3.0, (4.9 * s, -15.2, 10.2), 'vidro', cab, esc=(1, 0.4, 1), seg=12)


def parafuso(J):    # Casco do Ferro-velho: remendado com peça dos outros, um braço de cada cor, guarda-chuva de chapa, caixa de porcas
    from heroi import corpo_casco
    pel, tr, cab = corpo_casco(J)
    F.GRUPO[0] = None
    caixa('pt', (21, 3, 15), (-2, -11.8, 31), 'azul', tr, 1.2, rot=(0, r(-6), 0))
    engrenagem(tr, (4, -13.4, 33), 4.8, 'cobre')
    for k in range(4):
        bola('pt_r%d' % k, 1.2, (-10 + (k % 2) * 16, -13.6, 26 + (k // 2) * 10), 'ferro_claro', tr, seg=8)
    caixa('cx', (24, 13, 20), (0, 15, 27), 'madeira', tr, 1.2, dobra=0.4)       # a caixa de peças nas costas
    for k in range(3):
        caixa('cx_g%d' % k, (21, 1.6, 5), (0, 22, 20.6 + k * 6.4), 'madeira', tr, 0.5)
        bola('cx_p%d' % k, 1.2, (0, 23.4, 20.6 + k * 6.4), 'cobre', tr, seg=8)
    for k in range(6):
        tubo('vr%d' % k, 1.0, 1.0, 17 + (k * 5) % 9, (-9 + k * 3.6, 15, 44), ('ferro', 'cobre', 'ferro_claro')[k % 3], tr, rot=(r(k * 5 - 12), r(k * 6 - 15), 0), lados=8)
    faixa_cintura(pel, 15.4, 12, 'couro_escuro', 5)
    for k in range(3):
        bola('bl%d' % k, 4.0, em_volta(16, -50 + k * 50, 0.8) + (5,), 'couro', pel, esc=(1, 0.8, 1.2), seg=12)
    anel('br_t', 6.6, 1.6, (0, 0, -6), 'vermelho', J['ombro_dir'])
    caixa('br_c', (9, 9, 15), (0, 0, -9), 'azul', J['cotovelo_dir'], 2.4)
    for k in range(3):
        anel('ar%d' % k, 6.2, 0.8, (0, 0, -5 - k * 3.4), 'cobre', J['cotovelo_esq'], rot=(r(16 * (-1) ** k), 0, 0))
    pano('gch', 2, 23, 9, 'ferro', cab, (0, 0, 26), ach=1.0, pregas=8, fundo=2.0)      # o guarda-sol de chapa preso na cabeça
    tubo('gch_h', 0.9, 0.9, 13, (0, 0, 19), 'ferro_claro', cab, lados=8)
    bola('gch_p', 1.8, (0, 0, 27), 'vermelho', cab, seg=10)
    tubo('lupa', 5.2, 4.4, 5, (5.0, -13.0, 0.6), 'cobre', cab, rot=(r(90), 0, 0), lados=20)
    bola('lupa_v', 3.9, (5.0, -15.8, 0.6), 'vidro', cab, esc=(1, 0.4, 1), seg=14)


def devedor(J):     # quem trabalha na Forja para pagar o que deve: trapo na cabeça, costas de carvão, corrente no tornozelo
    pel, tr, cab = humano(J, 0.98, 0.94, camisa='camisa', cano=0.1, com_gola=False)
    caixa('rsg', (9, 1.8, 11), (5, -8.0, 27), 'pele', tr, 2.0, rot=(0, r(22), 0))
    for k in range(5):
        caixa('crv%d' % k, (5.4, 1.4, 7), (-9 + k * 4.4, (8.0 if k % 2 else -8.2), 14 + (k * 7) % 22), 'carvao', tr, 1.4, rot=(0, r(k * 40), 0))
    faixa_cintura(pel, 13, 11, 'corda', 3)
    bracos(J, 0.98, 'nada', mat='pele', mk=1.0, fechada=True)
    ferida(J['cotovelo_esq'], 0, 0, -5)
    anel('grl', 6.0, 1.7, (0, 0, -22), 'ferro', J['joelho_dir'])
    corrente(J['joelho_dir'], [(-5, -3, -23), (-9, -6, -27), (-13, -2, -30)], 'ferro', 1.7)
    anel('col', 8.0, 1.5, (0, 0, 51), 'ferro', tr, rot=(r(8), 0, 0))
    caixa('num', (6, 1.2, 5), (0, -9.4, 46), 'ferro_claro', tr, 0.4)
    rosto(cab, sobr=1.1, sobr_ang=-9, boca='seria', nariz=1.1, idade=1, queixo=(1.04, 1.0, 0.96))
    barba(cab, 4, 1.05, CAB, n=15, volume=7.0)
    mechas(cab, CAB, 63, comp=0.6, solto=0.2, frente=False)
    lenco_cabeca(cab, 'xale_claro', True, 5)
    for s in (-1, 1):
        caixa('crvr%d' % s, (5, 0.9, 4), (6 * s, -12.0, -4), 'carvao', cab, 1.0, rot=(0, r(24 * s), 0))


G8 = {'vermelho': '#b03a2c', 'cobre': '#a8643a', 'vidro': '#9ac4c0', 'vidro_solda': '#3a5a4a', 'chama': '#f0a03c', 'verde': '#5a8a3c', 'verde_claro': '#8ab854', 'terra': '#4a3628', 'carvao': '#2e2826',
      'cinza': '#8a827c', 'xale_claro': '#b4a89c', 'xale_claro_claro': '#cfc4b8', 'ferro': '#5c5a60', 'ferro_claro': '#928e92', 'madeira': '#7a5a3c', 'pano_claro': '#d8ccb4'}
CORES = {
    'cravo': {'pele': '#b88a6c', 'pele_funda': '#886048', 'pele_clara': '#d8b098', 'iris': '#c8c4b8', 'cabelo': '#3a3432', 'cabelo_claro': '#5c5450', 'cabelo_escuro': '#242020', 'casaco': '#6a2a22', 'casaco_claro': '#8c4030', 'camisa': '#4a4240', 'camisa_clara': '#645a56', 'calca': '#38322e', 'bota': '#241e1c'},
    'soldado': {'pele': '#a87654', 'pele_funda': '#785038', 'casaco': '#7e4a2c', 'casaco_claro': '#9c6440', 'camisa': '#5a4c40', 'camisa_clara': '#766656', 'calca': '#44403a', 'bota': '#2a2420', 'lona': '#6e665c'},
    'quiteria': {'pele': '#8e5a3e', 'pele_funda': '#643c28', 'cabelo': '#2a2020', 'cabelo_claro': '#4a3c3a', 'cabelo_escuro': '#181212', 'casaco': '#96502a', 'casaco_claro': '#b87044', 'camisa': '#d0c0a0', 'camisa_clara': '#e6dabe', 'calca': '#4a443c', 'bota': '#30261e'},
    'tenaz': {'pele': '#a86a48', 'pele_funda': '#74442e', 'cabelo': '#9a9088', 'cabelo_claro': '#c4bab0', 'cabelo_escuro': '#6e6660', 'couro': '#5e4230', 'calca': '#46423e', 'bota': '#2c2420'},
    'nilza': {'pele': '#9c6646', 'pele_funda': '#6e442e', 'cabelo': '#4a3a34', 'cabelo_claro': '#6e5a50', 'cabelo_escuro': '#302420', 'camisa': '#a89880', 'camisa_clara': '#c2b49c', 'saia': '#5e6656', 'calca': '#50584a', 'bota': '#3c3028', 'lenco': '#b4a89c'},
    'fuligem': {'pele': '#8a5c44', 'pele_funda': '#5e3c2c', 'iris': '#6a9a5a', 'cabelo': '#241c1c', 'cabelo_claro': '#403434', 'cabelo_escuro': '#161010', 'casaco': '#8a4e2c', 'casaco_claro': '#a86a42', 'camisa': '#c0b090', 'camisa_clara': '#d8caac', 'calca': '#4e4a42', 'bota': '#3a2e26'},
    'parafuso': {'pele': '#8c867a', 'chapa': '#b08a4c', 'ferrugem_casco': '#8a5230', 'junta_escura': '#302c2c', 'olho_casco': '#6ad0b0', 'olho_casco_claro': '#d0fff0', 'mostrador': '#d8ccb0', 'azul': '#4a7288'},
    'devedor': {'pele': '#a47454', 'pele_funda': '#744e38', 'cabelo': '#3c302a', 'cabelo_claro': '#5c4c42', 'cabelo_escuro': '#281e1a', 'camisa': '#8a7e6c', 'camisa_clara': '#a2967e', 'calca': '#5c5246', 'bota': '#a47454'},
}
Q, QA = (240, 264, 120, 226), (200, 236, 100, 206)


def m_maos(J, a, q):        # a mão na lata do broto
    braco(J, 'dir', -30, 6, -76); braco(J, 'esq', -26, -6, -66)


NOVOS = {
    'cravo': (cravo, jeito_calca(-1, 0.9), Q, None),
    'soldado': (soldado, jeito_calca(1, 0.95), Q, None),
    'quiteria': (quiteria, jeito_calca(-2, 0.75), QA, ANDA),
    'tenaz': (tenaz, jeito_calca(5, 0.8), QA, ANDA),
    'nilza': (nilza, jeito_saia(4, 0.7, m_maos), QA, ANDA),
    'fuligem': (fuligem, jeito_calca(3, 1.15), QA, ANDA),
    'parafuso': (parafuso, jeito_calca(6, 0.8), (220, 256, 110, 222), ANDA),
    'devedor': (devedor, jeito_calca(9, 0.7), QA, ANDA),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G8, **v} for k, v in CORES.items()}, {'parafuso': {'pele': (0.16, [(0.0, 'ferrugem_casco'), (0.36, 'pele')]), 'chapa': (0.2, [(0.0, 'ferrugem_casco'), (0.3, 'chapa')])}})
    F.METAL.update({'cobre', 'ferro', 'ferro_claro'})
    F.SEM_TONS.update({'chama', 'olho_casco', 'olho_casco_claro'})
    if len(sys.argv) > 1 and sys.argv[1] == 'parafuso':
        F.METAL.update({'pele', 'chapa'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
