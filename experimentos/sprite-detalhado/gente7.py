"""Gente das terras novas (v56): a Vila na Pedra, o Mosteiro dos Peregrinos, Os de Baixo e os dois chefes de bando.
    python3 gente7.py jandira            (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente7.py lista
Quem luta (cobra_estrada, cascalho) depois passa por repartir.py.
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
from gente4 import CAB, ESC, bolsa, escamado, ferida, humano, lenco_cabeca, registra, tira  # noqa: E402
from gente5 import G5, bracadeira, colete_couro, em_volta, joelheira, mascara  # noqa: E402


def pedra(nome, tam, loc, pai, rot=(0, 0, 0), mat='rubra'):
    caixa(nome, tam, loc, mat, pai, min(tam) * 0.34, rot=rot, dobra=0.9)


# ---------- os dois chefes de bando ----------
def cobra_estrada(J):   # cobra o pedágio: guarda-pó comprido, chapéu com couro de cobra, molho de cordões vermelhos no cinto
    pel, tr, cab = humano(J, 1.07, 1.02, cano=20)
    caixa('gp', (28, 17.6, 34), (0, 0, 24.5), 'casaco', tr, 7, dobra=0.6)
    caixa('gp_v', (9, 1.8, 31), (0, -8.4, 25), 'camisa', tr, 1.0)
    for s in (-1, 1):
        caixa('gola%d' % s, (6, 2.2, 12), (6.4 * s, -9.0, 42), 'casaco_claro', tr, 0.8, rot=(r(-10), r(24 * s), 0))
    mt = J['manto'] = vazio('manto', (0, 0, 11), pel)
    pano('guardapo', 15.4, 24, 58, 'casaco', mt, ach=0.76, abre=(0, 38), pregas=8, fundo=1.3, rasgo=5, semente=15)
    faixa_cintura(pel, 15, 12, 'couro_escuro', 5)
    for k in range(7):      # os cordões de quem ainda não pagou
        x, z = -13.4 + (k % 4) * 1.3, 7 - (k % 3) * 1.4
        fio('cord%d' % k, [(x, -9.6 - k * 0.3, z), (x - 1, -11.4, z - 9), (x + (k % 3 - 1) * 2, -11, z - 18 - k)], 0.8, 'vermelho', pel)
    bolsa(pel, 15, 'couro', 0.9)
    bracos(J, 1.0, 'longa', mat='casaco', dobra_mat='casaco_claro', mk=1.02, fechada=True)
    for k in range(3):
        anel('no%d' % k, 5.3, 0.8, (0, 0, -13 - k * 1.7), 'vermelho', J['cotovelo_dir'], rot=(r(7 * (-1) ** k), 0, 0))
    rosto(cab, sobr=1.4, sobr_ang=16, boca='seria', nariz=1.25, idade=1, queixo=(1.1, 1.0, 0.98))
    barba(cab, 1.2, 1.0, CAB, n=9, volume=5.8)
    cabelao(cab, CAB, comp=19, n=13, de=78, solto=1.2)
    ch = chapeu(cab, 'chapeu', 'cobra', aba=24, copa=(12.6, 14.4, 12), cai=3, ang=-11)
    for k in range(9):      # a pele da cobra em volta da copa, com a cabeça na frente
        x, y = em_volta(14.8, -70 + k * 17.5, 1.0)
        caixa('losango%d' % k, (2.6, 1.2, 2.6), (x, y + 0.4, 12.4), 'cobra_clara', cab, 0.3, rot=(0, r(45), math.atan2(x, -y)))
    bola('cobra_c', 3.4, (0, -15.8, 13.0), 'cobra', cab, esc=(0.8, 1.5, 0.62), seg=16)
    for s in (-1, 1):
        bola('cobra_o%d' % s, 0.7, (1.8 * s, -18.4, 14.2), 'ouro', cab, seg=8)


def cascalho(J):        # o dono do Covil: uma parede de gente, placas de pedra rubra amarradas com corda, meia cara de barro
    pel, tr, cab = humano(J, 1.1, 1.36, barriga=9, camisa='pele', com_gola=False, cano=19, cadarco=False)
    pedra('pl_a', (17, 7, 19), (-8.4, -11.4, 32), tr, (r(6), r(8), 0))
    pedra('pl_b', (16, 7, 17), (9.0, -11.6, 33), tr, (r(4), r(-11), 0), 'rubra_clara')
    pedra('pl_c', (20, 7, 14), (0, -13.6, 15), tr, (r(-8), r(5), 0), 'rubra_escura')
    pedra('pl_t', (32, 7, 32), (0, 10, 26), tr, (0, r(3), 0))
    for z in (13, 25, 38):
        fio('am%d' % z, [em_volta(19.4 - abs(z - 25) * 0.05, a, 0.82) + (z + math.sin(a * 0.05) * 1.6,) for a in range(-180, 181, 20)], 1.1, 'corda', tr)
    faixa_cintura(pel, 19.4, 11, 'couro_escuro', 8)
    pano('saiote', 18, 21, 24, 'calca', pel, (0, 0, 8), ach=0.78, pregas=8, fundo=1.2, rasgo=8, semente=21)
    pedra('fiv', (11, 4, 9), (0, -16.4, 7), pel, (0, r(8), 0), 'rubra_clara')
    bracos(J, 1.32, 'nada', mat='pele', mk=1.24, fechada=True)
    for lado, s in LADOS:
        om = J['ombro_' + lado]
        pedra('om_a' + lado, (17, 17, 10), (3.4 * s, 0, 5), om, (r(6), r(20 * s), r(12)), 'rubra' if s > 0 else 'rubra_escura')
        pedra('om_b' + lado, (11, 13, 7), (5.4 * s, -1, 11), om, (r(-8), r(28 * s), r(-14)), 'rubra_clara')
        pedra('punho' + lado, (13, 13, 11), (0, 0, -8), J['cotovelo_' + lado], (0, r(6), r(20)), 'rubra')
        for k in range(2):
            anel('pc%s%d' % (lado, k), 6.9, 0.9, (0, 0, -5 - k * 6), 'corda', J['cotovelo_' + lado])
        pedra('joel' + lado, (12, 6, 11), (0, -6, -1), J['joelho_' + lado], (r(8), 0, r(6)), 'rubra_clara')
    rosto(cab, sobr=1.8, sobr_ang=20, boca='seria', nariz=1.5, queixo=(1.34, 1.05, 1.0))
    barba(cab, 5, 1.26, CAB, n=17, volume=9.4)
    for k in range(3):      # o barro vermelho passado com os dedos
        caixa('barro%d' % k, (2.4, 1.4, 17), (3.4 + k * 3.1, -12.6 + k * 1.3, 1), 'rubra', cab, 0.7, rot=(0, r(-7), r(16 + k * 13)))
    for k in range(5):      # coque raspado dos lados
        bola('crista%d' % k, 5.6 - abs(k - 2) * 0.5, (0, -7 + k * 4.4, 12.6 - (k - 1.6) ** 2 * 0.7), CAB[k % 3], cab, esc=(0.8, 1, 0.9), seg=14)
    bola('coque', 5.4, (0, 14, 9), 'cabelo', cab, seg=16)
    anel('coque_a', 3.6, 1.1, (0, 11.6, 10), 'corda', cab, rot=(r(60), 0, 0))


# ---------- Vila na Pedra ----------
def jandira(J):         # a que troca coisas na Vila: poncho listrado de lã de cabra, brincos de cobre, tranças grossas grisalhas
    pel, tr, cab = humano(J, 0.95, 1.04, busto=10, cano=12)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 13, 21, 47, 'saia', sa, ach=0.8, pregas=10, fundo=1.4)
    pano('saia_b', 20.4, 21.2, 5, 'rubra_clara', sa, (0, 0, -41), ach=0.8, pregas=10, fundo=1.4)
    for k, (m, a, b, h) in enumerate((('la', 9.4, 13, 10), ('rubra', 13, 15.6, 5), ('la_clara', 15.6, 18.6, 8), ('turquesa', 18.6, 19.8, 4), ('la', 19.8, 22.4, 9))):
        pano('pon%d' % k, a, b, h, m, tr, (0, 0, 52 - sum((10, 5, 8, 4, 9)[:k])), ach=0.8, pregas=7, fundo=0.8)
    for k in range(15):
        a = r(-168 + k * 24)
        fio('fr%d' % k, [(math.sin(a) * 22, -math.cos(a) * 17.8, 17), (math.sin(a) * 22.6, -math.cos(a) * 18.4, 11)], 0.8, 'la_clara', tr)
    bracos(J, 0.95, 'dobrada', mk=0.96)
    rosto(cab, sobr=1.1, sobr_ang=0, boca='sorriso', nariz=1.2, idade=2, queixo=(1.1, 1.0, 0.88))
    mechas(cab, CAB, 171, comp=0.6, solto=0.04, frente=False)
    franja(cab, CAB, 4, n=13, baixo=9.6, lado=0)
    for s in (-1, 1):
        for k in range(8):
            bola('tr%d%d' % (s, k), 3.5 - k * 0.14, (13 * s + (k % 2) * 0.8 * s, -4.4 - k * 0.8, -5 - k * 3.7), CAB[k % 3], cab, esc=(1, 1, 0.8), seg=12)
        anel('tr_n%d' % s, 2.6, 0.9, (13.4 * s, -10.6, -33), 'turquesa', cab)
        anel('br%d' % s, 3.0, 0.8, (14.2 * s, -2.4, -9), 'cobre', cab, rot=(0, r(90), 0))
    fio('testa', [em_volta(14.4, a, 0.98) + (8.4,) for a in range(-180, 181, 24)], 0.9, 'cobre', cab)


def tibo(J):            # talha as casas no paredão: pó vermelho até a sobrancelha, óculos na testa, marreta e ponteiros
    pel, tr, cab = humano(J, 0.95, 1.12, barriga=5, cano=13)
    colete_couro(tr, 'couro', 1.06, 1)
    tira(tr, 'couro_escuro', 1, 10.4)
    faixa_cintura(pel, 16, 11, 'couro_escuro', 6)
    for k in range(4):
        tubo('pont%d' % k, 0.9, 1.3, 15, (-12.6 + k * 2.5, -11.4 + k * 0.3, 11), 'metal', pel, lados=8, rot=(r(6), r(k * 5 - 8), 0))
    ma = vazio('marreta', (18, -1, 7), pel, (r(4), r(-8), 0))
    tubo('mr_c', 1.3, 1.4, 24, (0, 0, -1), 'madeira', ma, lados=9)
    caixa('mr_h', (7, 12, 7), (0, 0, 2), 'ferro', ma, 1.2)
    for lado, s in LADOS:
        joelheira(J, lado, 'couro')
        for k in range(3):
            bola('po%s%d' % (lado, k), 2.6, ((k - 1) * 3, -5.6, -7 - k * 6), 'rubra_clara', J['coxa_' + lado], esc=(1.2, 0.4, 0.9), seg=10)
    bracos(J, 1.16, 'dobrada', mk=1.12, fechada=True)
    for l in ('esq', 'dir'):
        bola('po_b' + l, 5.3, (0, 0, -11), 'rubra_clara', J['cotovelo_' + l], esc=(1.02, 1.02, 1.3), seg=18)
    rosto(cab, sobr=1.7, sobr_ang=-6, boca='mansa', nariz=1.5, idade=3, cor_sobr='rubra_clara', queixo=(1.2, 1.02, 0.92))
    barba(cab, 7, 1.16, CAB, n=19, volume=8.8)
    bola('gorro', 14.3, (0, 1.4, 3.8), 'lenco', cab, esc=(1, 1, 0.92), seg=30)
    tubo('gorro_b', 14.2, 14.5, 4.6, (0, 0.3, 7.6), 'lenco_claro', cab, lados=30)
    for s in (-1, 1):
        tubo('ocl%d' % s, 4.7, 4.7, 3.4, (5.4 * s, -12.2, 11.4), 'cobre', cab, rot=(r(78), 0, 0), lados=20)
        bola('ocl_v%d' % s, 3.8, (5.4 * s, -15.0, 11.8), 'vidro', cab, esc=(1, 0.4, 1), seg=16)


def irani(J):           # quem cuida das cabras: jovem, chapéu de palha furado, vara comprida, manta de lã no ombro
    pel, tr, cab = humano(J, 0.86, 0.84, cano=9)
    pano('tun', 11.6, 14.4, 20, 'camisa', pel, (0, 0, 12), ach=0.78, pregas=7, fundo=0.8)
    faixa_cintura(pel, 12, 12, 'rubra', 4)
    caixa('manta', (12, 21, 5), (9, 0, 47), 'la', tr, 2, rot=(0, r(14), 0), dobra=0.8)
    for y, m in ((-10.6, 'la'), (10.4, 'la')):
        caixa('manta%d' % y, (11.6, 3.4, 25), (10, y, 35), m, tr, 1.4, rot=(r(-4 if y < 0 else 4), 0, 0), dobra=0.8)
        for k in range(2):
            caixa('mt_l%d%d' % (y, k), (11.8, 3.8, 2.4), (10, y, 28 + k * 6), 'turquesa' if k else 'rubra', tr, 0.6)
    bolsa(pel, -13, 'couro', 0.8)
    bracos(J, 0.8, 'dobrada', mk=0.86, fechada=True)
    va = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir'])
    tubo('vara', 1.2, 1.6, 104, (0, 0, 52), 'madeira_clara', va, lados=9)
    fio('vara_g', [(0, 0, 51), (0, 0, 56), (0, -4, 60), (0, -8, 57), (0, -7, 52)], 1.3, 'madeira_clara', va)
    anel('chocalho', 1.8, 0.8, (0, -7, 49), 'cobre', va)
    rosto(cab, sobr=1.0, sobr_ang=-4, boca='sorriso', nariz=0.85, queixo=(0.98, 0.98, 0.82))
    mechas(cab, CAB, 181, comp=0.8, solto=0.3, frente=False)
    franja(cab, CAB, 12, n=12, baixo=6.4, lado=5)
    chapeu(cab, 'palha', 'rubra', aba=24, copa=(11, 13.8, 10), cai=2, ang=-10)


# ---------- o Mosteiro dos Peregrinos ----------
def abade(J):           # escuta a Torre: manto roxo até o chão, aro de antenas na cabeça, rádio aberto pendurado no peito
    pel, tr, cab = humano(J, 1.02, 0.96, cano=10)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('manto_p', 13, 21, 62, 'roxo', sa, ach=0.8, pregas=10, fundo=1.6)
    pano('manto_b', 20.4, 21.2, 4, 'cobre', sa, (0, 0, -57), ach=0.8, pregas=10, fundo=1.6)
    caixa('estola', (9, 2, 78), (0, -12.4, -4), 'pano_claro', tr, 0.8, dobra=0.4)
    for k in range(5):      # a onda do rádio bordada na estola
        caixa('onda%d' % k, (6.4 - (k % 2) * 2.8, 1.2, 1.3), (0, -13.9, 4 - k * 8), 'roxo', tr, 0.3)
    pano('pala', 9, 19, 17, 'roxo_claro', tr, (0, 0, 51), ach=0.8, pregas=8, fundo=0.9)
    rd = vazio('radio', (0, -16.4, 29), tr)
    caixa('rd_c', (17, 7, 13), (0, 0, 0), 'madeira', rd, 1.4)
    tubo('rd_f', 4.3, 4.3, 1.6, (-3.4, -3.4, 0), 'pano_claro', rd, rot=(r(90), 0, 0), lados=18)
    for k in range(3):
        bola('rd_v%d' % k, 1.4, (4.6, -4, 3.6 - k * 3.4), ('chama', 'cobre', 'cobre')[k], rd, seg=10)
    for s in (-1, 1):
        fio('rd_a%d' % s, [(8 * s, 0, 5), (10 * s, 6, 17), (7 * s, 16, 22)], 0.9, 'couro_escuro', rd)
    bracos(J, 0.96, 'longa', mat='roxo', dobra_mat='cobre', mk=0.96, fechada=True)
    rosto(cab, sobr=1.2, sobr_ang=-8, boca='mansa', nariz=1.2, idade=2, queixo=(1.0, 1.0, 0.95), cor_sobr='cabelo_claro')
    barba(cab, 17, 0.9, CAB, n=17, volume=7.4)
    anel('aro', 14.6, 1.3, (0, 0.6, 6.6), 'cobre', cab, rot=(r(6), 0, 0))
    for k in range(7):
        x, y = em_volta(14.4, -72 + k * 24, 1.0)
        h = 17 - abs(k - 3) * 3
        tubo('ant%d' % k, 0.6, 0.8, h, (x * 1.05, y * 1.05, 7 + h), 'metal', cab, lados=7)
        bola('ant_b%d' % k, 1.4, (x * 1.05, y * 1.05, 7.6 + h), 'cobre', cab, seg=10)


def novica(J):          # noviça: capuz roxo claro, fones de ouvido enormes, cadernos de tudo o que o rádio disse
    pel, tr, cab = humano(J, 0.92, 0.88, busto=8.6, cano=10)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 12, 18.6, 52, 'roxo_claro', sa, ach=0.8, pregas=9, fundo=1.2)
    faixa_cintura(pel, 12.8, 12, 'corda', 4)
    for k in range(3):
        caixa('cad%d' % k, (3.4, 9.4, 12), (-14.4 - k * 3.4, -2 + k, 3 - k), ('couro', 'pano_claro', 'rubra')[k], pel, 0.7, rot=(0, r(4 * k), 0))
    pano('capa', 9.6, 18.4, 25, 'roxo', tr, (0, 0, 51), ach=0.8, abre=(0, 30), pregas=8, fundo=1.0)
    bracos(J, 0.84, 'longa', mat='roxo_claro', dobra_mat='roxo', mk=0.86, fechada=True)
    rosto(cab, sobr=0.9, sobr_ang=-3, boca='mansa', nariz=0.9, queixo=(0.96, 0.98, 0.84))
    mechas(cab, CAB, 191, comp=0.5, solto=0.05, frente=False)
    franja(cab, CAB, 17, n=13, baixo=8.0, lado=-4)
    pano('capuz_n', 13.6, 16.4, 15, 'roxo', cab, (0, 3, -1), ach=0.95, abre=(0, 70), pregas=6, fundo=0.8)
    for s in (-1, 1):
        tubo('fone%d' % s, 6.4, 6.4, 5, (15.6 * s, 0, 0.4), 'madeira', cab, rot=(0, r(90 * s), 0), lados=20)
        anel('fone_a%d' % s, 5.0, 1.5, (15.8 * s, 0, 0.4), 'cobre', cab, rot=(0, r(90), 0))
    fio('fone_t', [(15 * math.sin(r(a)), 0.4, 1 + 16.4 * math.cos(r(a))) for a in range(-84, 85, 14)], 1.3, 'couro_escuro', cab)
    fio('fone_f', [(-16, -2, -5), (-14, -11, -16), (-7, -13, -30), (-12, -9, -52)], 0.7, 'couro_escuro', cab)


# ---------- Os de Baixo ----------
def zinco(J):           # falsifica passe: Escamado magro, casaco de mil remendos, monóculo de relojoeiro, carimbos no peito
    pel, tr, cab = escamado(J, 0.98, 0.9)
    caixa('cs', (25, 16, 34), (0, 0, 24), 'casaco', tr, 6.4, dobra=0.7)
    caixa('cs_v', (8, 2.0, 31), (0, -7.6, 25), 'camisa', tr, 1)
    ab = J['manto'] = vazio('manto', (0, 0, 10), pel)
    pano('aba', 13.4, 18.6, 36, 'casaco', ab, ach=0.78, abre=(0, 40), pregas=7, fundo=1.0, rasgo=4, semente=6)
    for k, (x, y, z, m) in enumerate(((-8.6, -8.4, 17, 'rubra'), (9, -8.2, 14, 'turquesa'), (10, 7.4, 30, 'la'), (-9, 7.6, 20, 'roxo_claro'), (1, 8.6, 13, 'rubra_clara'))):
        caixa('rem%d' % k, (7.4, 1.6, 7.6), (x, y, z), m, tr, 0.6, rot=(0, r(k * 21 - 30), 0))
        pontos('rem_p%d' % k, (x - 3.4, y + (-1.2 if y < 0 else 1.2), z + 4.4), (x + 3.4, y + (-1.2 if y < 0 else 1.2), z + 4.4), 4, 'pano_claro', tr)
    for k in range(4):      # os carimbos
        tubo('car%d' % k, 1.3, 1.9, 7.4, (-9.6 + k * 1.0, -10.4, 40 - k * 4.4), 'madeira', tr, lados=10, rot=(0, r(66), 0))
    faixa_cintura(pel, 13, 11, 'corda', 4)
    bolsa(pel, 14, 'couro_escuro', 1.05)
    for k in range(3):
        tubo('rolo%d' % k, 1.7, 1.7, 13, (14.4, -5 + k * 3.6, 14), 'pano_claro', pel, lados=12, rot=(r(k * 8 - 8), r(6), 0))
    bracos(J, 0.86, 'longa', mat='casaco', dobra_mat='rubra', mk=0.94, garras='garra')
    lagarto(J, tr, cab, foc=0.94, crista='nuca', grosso=0.9)
    tubo('mono', 4.6, 3.6, 8, (6.6, -9.6, 4.4), 'cobre', cab, rot=(r(84), 0, r(14)), lados=20)
    bola('mono_v', 3.0, (8.2, -17.2, 5.0), 'vidro', cab, esc=(1, 0.4, 1), seg=14)
    fio('mono_t', [(9, -8, 6), (13, 0, 8), (10, 10, 7), (0, 13, 6), (-10, 8, 6), (-11, -3, 6)], 0.9, 'couro_escuro', cab)


G7 = {'rubra': '#b45a38', 'rubra_escura': '#8a3c26', 'rubra_clara': '#cc7a50', 'vermelho': '#c0342c', 'cobra': '#7a8a3e', 'cobra_clara': '#d8c878', 'la': '#b8a486', 'la_clara': '#e6dcc4',
      'turquesa': '#3e9a94', 'cobre': '#c07040', 'vidro': '#8ac0c8', 'roxo': '#54386a', 'roxo_claro': '#7e5e94', 'palha': '#d8b868', 'lenco_claro': '#a08a6a', 'chama': '#f0902c'}
CORES = {
    'cobra_estrada': {'pele': '#a86e48', 'pele_funda': '#784a30', 'iris': '#c8b040', 'cabelo': '#2a2422', 'cabelo_claro': '#484040', 'cabelo_escuro': '#1a1616', 'casaco': '#8a6e4a', 'casaco_claro': '#aa8c62', 'camisa': '#5a2e2a', 'camisa_clara': '#7a4640', 'calca': '#46403a', 'bota': '#30241c', 'chapeu': '#4e3a2a'},
    'cascalho': {'pele': '#8a583c', 'pele_funda': '#603a28', 'iris': '#d8d0c0', 'cabelo': '#201a1a', 'cabelo_claro': '#3e3434', 'cabelo_escuro': '#141010', 'calca': '#5a4436', 'bota': '#38281e'},
    'jandira': {'pele': '#9a6040', 'pele_funda': '#6c402a', 'cabelo': '#8a8480', 'cabelo_claro': '#b4aea8', 'cabelo_escuro': '#625c5a', 'camisa': '#d8c8a8', 'camisa_clara': '#eee2c8', 'saia': '#7a3428', 'calca': '#6c2e24', 'bota': '#442c20'},
    'tibo': {'pele': '#b0785a', 'pele_funda': '#80523c', 'cabelo': '#c8b4a4', 'cabelo_claro': '#e4d4c4', 'cabelo_escuro': '#9c8474', 'camisa': '#6e7e86', 'camisa_clara': '#8e9ea4', 'calca': '#5c5248', 'bota': '#3e3026', 'couro': '#7e5234', 'lenco': '#7e6a50'},
    'irani': {'pele': '#8e5638', 'pele_funda': '#623826', 'cabelo': '#241a18', 'cabelo_claro': '#42322c', 'cabelo_escuro': '#181010', 'camisa': '#e0d0a8', 'camisa_clara': '#f2e6c8', 'calca': '#4e6a72', 'bota': '#5a3e2a'},
    'abade': {'pele': '#c49a7c', 'pele_funda': '#94705a', 'iris': '#b8c8d8', 'cabelo': '#d0ccc8', 'cabelo_claro': '#f0eeea', 'cabelo_escuro': '#a09c98', 'camisa': '#54386a', 'camisa_clara': '#7e5e94', 'calca': '#46305a', 'bota': '#30222a'},
    'novica': {'pele': '#d0a082', 'pele_funda': '#a07258', 'iris': '#5a8a6a', 'cabelo': '#6a3a22', 'cabelo_claro': '#905838', 'cabelo_escuro': '#4a2616', 'camisa': '#7e5e94', 'camisa_clara': '#a084b4', 'calca': '#6a4c7e', 'bota': '#3e2c30'},
    'zinco': {'pele': '#7e8a94', 'escamas': '#586670', 'ventre': '#c8ccc4', 'casaco': '#5e5648', 'casaco_claro': '#7e7462', 'camisa': '#c8b48c', 'camisa_clara': '#e0d0ac', 'calca': '#46423e', 'crista': '#c89a3c', 'crista_clara': '#e8c868'},
}


def m_vara(J, a, q):
    braco(J, 'dir', -30, 6, -58)


def m_junto(J, a, q):       # mãos perto do peito, segurando o rádio (ou o caderno)
    braco(J, 'dir', -30, 6, -80); braco(J, 'esq', -30, -6, -80)


QA, QB = (200, 236, 100, 206), (220, 246, 110, 212)
NOVOS = {
    'cobra_estrada': (cobra_estrada, jeito_calca(3, 0.95), (220, 256, 110, 222), None),
    'cascalho': (cascalho, jeito_calca(4, 0.85), (240, 264, 120, 226), None),
    'jandira': (jandira, jeito_saia(3, 0.7), QA, ANDA),
    'tibo': (tibo, jeito_calca(7, 0.85), QA, ANDA),
    'irani': (irani, na_mao(jeito_calca(2, 1.05, m_vara), 'bengala'), QB, ANDA),
    'abade': (abade, jeito_saia(4, 0.55, m_junto), (200, 246, 100, 212), ANDA),
    'novica': (novica, jeito_saia(2, 0.65), QA, ANDA),
    'zinco': (zinco, jeito_calca(10, 0.95), QB, ANDA),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G7, **v} for k, v in CORES.items()}, {'zinco': ESC(), 'cascalho': {'rubra': (0.12, [(0.0, 'rubra_escura'), (0.36, 'rubra'), (0.72, 'rubra_clara')])}})
    F.METAL.update({'cobre', 'ferro'})
    F.SEM_TONS.update({'chama'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
