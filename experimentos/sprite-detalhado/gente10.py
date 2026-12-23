"""Gente do Verde (v62): Os da Folha, quem mora à beira da água e o bando que derruba o mato.
    python3 gente10.py seiva          (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente10.py lista
Quem luta (serra, serrador_a, serrador_b) depois passa por repartir.py.
"""
import math
import os
import random
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia, lagarto  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, ESC, bolsa, escamado, humano, registra, tira  # noqa: E402
from gente5 import G5, bracadeira, cicatriz, colete_couro, ombreira, peitoral  # noqa: E402

FOLHAS = ('folha', 'folha_e', 'folha_c')


def folhagem(nome, pai, raio, z, n, comp, sem=1, ach=0.8, de=0, ate=360, larg=4.6, abre=14, mats=FOLHAS):
    """Uma volta de folhas penduradas, uma por cima da outra."""
    rnd = random.Random(sem)
    for k in range(n):
        a = de + (ate - de) * (k + 0.5) / n + rnd.uniform(-5, 5)
        x, y = em_volta(raio, a, ach)
        v = vazio('%s_v%d' % (nome, k), (x, y, z + rnd.uniform(-1.4, 1.4)), pai, (r(-abre + rnd.uniform(-5, 5)), 0, r(a)))
        c = comp * rnd.uniform(0.82, 1.16)
        bola('%s%d' % (nome, k), 1, (0, 0, -c / 2), mats[(k + sem) % len(mats)], v, esc=(larg * rnd.uniform(0.85, 1.1), 0.8, c / 2), seg=10)
        caixa('%s_n%d' % (nome, k), (0.6, 1.0, c * 0.8), (0, -0.8, -c / 2), 'folha_c', v, 0.2)


def flor(nome, pai, loc, q=2.4, mat='flor'):
    for k in range(5):
        a = r(k * 72)
        bola('%s%d' % (nome, k), q * 0.62, (loc[0] + q * 0.8 * math.cos(a), loc[1], loc[2] + q * 0.8 * math.sin(a)), mat, pai, esc=(1, 0.5, 1), seg=8)
    bola(nome + 'm', q * 0.5, (loc[0], loc[1] - 0.8, loc[2]), 'miolo', pai, seg=8)


# ---------- Os da Folha ----------
def seiva(J):       # Dona Seiva: a mais velha. Capa inteira de folhas, coroa de galho com flor, cabaças no cinto, pintura verde na testa
    pel, tr, cab = humano(J, 0.94, 0.96, busto=9, cano=0.1, saias=(12.6, 19, ()), cab_y=-3)
    folhagem('sa', pel, 14.6, 4, 15, 26, 3)
    folhagem('sb', pel, 13.4, 13, 13, 17, 5)
    mt = J['manto'] = vazio('manto', (0, 2, 48), tr)
    folhagem('ca', mt, 16.0, -12, 15, 24, 7, de=60, ate=300)
    folhagem('cb', mt, 14.4, -3, 15, 19, 9, de=34, ate=326)
    folhagem('cc', mt, 11.4, 4, 13, 14, 11)
    for k in range(3):
        x, y = em_volta(15, -44 + k * 44, 0.8)
        bola('cab%d' % k, 4.0, (x, y - 2, 5), 'cabaca', pel, seg=16)
        bola('cabt%d' % k, 2.4, (x, y - 2, 10), 'cabaca', pel, seg=12)
        tubo('cabr%d' % k, 1.1, 1.1, 3, (x, y - 2, 14), 'madeira', pel, lados=8)
    bracos(J, 0.88, 'nada', mat='pele', mk=0.98)
    for l in ('esq', 'dir'):
        for k in range(3):
            anel('pul_%s%d' % (l, k), 5.0, 0.9, (0, 0, -9 - k * 2.6), ('cipo', 'miolo', 'folha')[k], J['cotovelo_' + l])
    rosto(cab, sobr=0.9, sobr_ang=-6, boca='mansa', nariz=1.3, idade=2, queixo=(1.0, 0.98, 0.86), cor_sobr='cabelo_claro')
    for s in (-1, 0, 1):
        caixa('pin%d' % s, (1.6, 1.0, 6 - abs(s)), (3.4 * s, -13.6, 6.4), 'pintura', cab, 0.4)
    mechas(cab, CAB, 27, comp=1.1, solto=0.12, frente=False)
    cabelao(cab, CAB, comp=30, n=15, de=74, semente=8, solto=2.2)
    anel('cor', 14.2, 1.5, (0, 0.6, 8.6), 'madeira', cab, rot=(r(6), 0, 0))
    for k in range(9):
        a = r(-100 + k * 25)
        cone('gal%d' % k, 1.2, 0.3, 10 + (k * 7) % 6, 'madeira', cab, (13.6 * math.sin(a), 0.6 - 13.6 * math.cos(a) * 0.96, 11), (r(16) * math.cos(a), r(24) * math.sin(a), 0), 6)
    for k, a in enumerate((-46, -10, 34, 78)):
        x, y = em_volta(15, a, 0.98)
        flor('fl%d' % k, cab, (x, y, 9.4), 2.8, ('flor', 'flor_b')[k % 2])


def cipo(J):        # Cipó: quem vigia. Escamado novo, verde de nascença, capuz de folhas jogado para trás, corda de cipó, apito de osso
    pel, tr, cab = escamado(J, 0.98, 0.84, camisa='pele', dec=None)
    for k in range(5):
        caixa('ven%d' % k, (12, 2, 5), (0, -7.6, 9 + k * 6), 'ventre', tr, 1.0)
    folhagem('sa', pel, 12.2, 12, 13, 19, 4)
    faixa_cintura(pel, 12.0, 12, 'cipo', 4)
    folhagem('ca', tr, 11.4, 49, 15, 17, 6)
    folhagem('cb', tr, 12.6, 42, 9, 17, 8, de=100, ate=260)
    for k in range(4):      # o rolo de cipó atravessado
        an = anel('rol%d' % k, 17.6 + k * 0.7, 1.2, (0, 0, 27 + k * 0.6), 'cipo' if k % 2 else 'madeira', tr, rot=(0, r(52), 0), esc=(1, 0.66, 1))
        an.name = 'rolo%d' % k
    fio('apf', [(-5, -8.4, 45), (0, -10.6, 34), (5, -8.4, 45)], 0.5, 'cipo', tr)
    tubo('api', 1.5, 1.1, 8, (0, -11.4, 31), 'osso', tr, rot=(0, r(80), 0), lados=10)
    bracos(J, 0.84, 'nada', mat='pele', mk=1.0, garras='garra')
    for l, s in LADOS:
        for k in range(3):
            bola('esb_%s%d' % (l, k), 2.6, (2.4 * s, -1, -2 - k * 5), 'escamas', J['ombro_' + l], esc=(0.7, 1, 0.8))
        bracadeira(J, l, 'cipo', fiv=False, raio=4.4)
    lagarto(J, tr, cab, foc=0.9, crista='nuca', grosso=0.86)
    for s in (-1, 1):
        caixa('pin%d' % s, (1.4, 8, 1.4), (6.4 * s, -13, -2.4), 'pintura', cab, 0.4, rot=(0, 0, r(20 * s)))
    folhagem('to', cab, 7.0, 15.4, 7, 12, 2, de=90, ate=270, abre=60)


def tari(J):        # Tari: caçadora. Cabelo curto, uma pluma, saiote de couro, zarabatana nas costas, corpo pintado de barro
    pel, tr, cab = humano(J, 1.06, 0.88, busto=8.4, cano=16, camisa='couro_v')
    folhagem('sa', pel, 13, 11, 13, 22, 14, mats=('couro_v', 'folha_e', 'couro_v'))
    faixa_cintura(pel, 12.6, 12, 'cipo', 4)
    tira(tr, 'couro_escuro', 1, larg=3.0)
    tubo('zar', 1.5, 1.5, 84, (2, 11.6, 32), 'cana', tr, rot=(0, r(-24), 0), lados=10)
    for k in (-26, 0, 26):
        tubo('zan%d' % k, 2.0, 2.0, 3, (2 - k * 0.41, 11.6, 32 + k * 0.91), 'cipo', tr, rot=(0, r(-24), 0), lados=10)
    tubo('car', 3.6, 3.2, 14, (-13.6, 3, 2), 'cana', pel, rot=(r(8), 0, 0), lados=14)
    for k in range(4):
        bola('dar%d' % k, 1.3, (-15 + k * 1.1, 2 + (k % 2) * 2, 10.4), ('flor', 'folha_c')[k % 2], pel, seg=8)
    bracos(J, 0.92, 'nada', mat='pele', mk=0.98)
    for l, s in LADOS:
        for k in range(3):
            anel('bar_%s%d' % (l, k), 5.1, 0.7, (0, 0, -5 - k * 3.4), 'barro', J['ombro_' + l])
        bracadeira(J, l, 'couro_v', raio=4.7)
    rosto(cab, sobr=1.1, sobr_ang=8, boca='seria', nariz=1.0, queixo=(1.0, 1.0, 0.9))
    caixa('pin', (22, 1.6, 3.0), (0, -12.6, -2.6), 'pintura', cab, 0.8)
    mechas(cab, CAB, 63, comp=0.42, solto=0.2, frente=False)
    franja(cab, CAB, 17, n=13, baixo=3.4, lado=-5)
    fio('fai', [em_volta(14.2, a, 1.0) + (6.6,) for a in range(-180, 181, 20)], 1.0, 'cipo', cab)
    bola('plu', 1, (12.4, 5, 17), 'flor', cab, esc=(1.6, 0.7, 11), seg=12)
    bola('plu2', 1, (13.6, 7, 14), 'folha_c', cab, esc=(1.4, 0.7, 8), seg=12)


def broto(J):       # Broto: criança com máscara de casca na testa, saia de folha, joelho ralado, uma perereca no ombro
    pel, tr, cab = humano(J, 0.72, 0.78, cano=0.1, bk=0.86, camisa='pele', com_gola=False)
    folhagem('sa', pel, 11.6, 11, 11, 17, 21)
    faixa_cintura(pel, 11.4, 12, 'cipo', 4)
    folhagem('co', tr, 8.6, 45, 11, 9, 23)
    for k in range(3):
        caixa('ris%d' % k, (12 - k * 2, 1.0, 1.4), (0, -7.0, 32 - k * 4.6), 'barro', tr, 0.4)
    bracos(J, 0.78, 'nada', mat='pele', mk=0.86)
    rosto(cab, sobr=0.8, sobr_ang=-8, boca='sorriso', nariz=0.8, queixo=(0.98, 0.96, 0.8))
    mechas(cab, CAB, 131, comp=1.0, solto=0.34, frente=False)
    franja(cab, CAB, 41, n=13, baixo=5.0, lado=3)
    ms = vazio('ms', (0, -10.4, 14.6), cab, (r(-42), 0, 0))      # a máscara, empurrada para a testa
    bola('mas', 10.4, (0, 0, 0), 'casca', ms, esc=(0.92, 0.34, 1.0), seg=22)
    for s in (-1, 1):
        bola('mao%d' % s, 2.1, (3.8 * s, -3.4, 1.4), 'olho', ms, esc=(1, 0.5, 1.2), seg=10)
        caixa('mar%d' % s, (1.2, 0.9, 6), (5.4 * s, -3.0, -3.6), 'pintura', ms, 0.3)
    caixa('mab', (5, 1.2, 1.6), (0, -3.6, -5), 'olho', ms, 0.5)
    pr = vazio('pr', (0, -1, 3.6), J['ombro_esq'])
    bola('pc', 3.6, (-1, 0, 3), 'folha_c', pr, esc=(1, 1.2, 0.8), seg=14)
    for s in (-1, 1):
        bola('po%d' % s, 1.4, (-1 + 1.9 * s, -2.4, 5.4), 'flor', pr, seg=8)


# ---------- quem mora à beira da água ----------
def remanso(J):     # Seu Remanso: o pescador do lago. Chapéu de junco enorme, colete de cortiça, calça arregaçada, peixes no varal do ombro
    pel, tr, cab = humano(J, 0.98, 1.0, barriga=9, cano=0.1, cab_y=-3)
    caixa('col', (27, 17.4, 29), (0, 0, 25), 'cortica', tr, 5, dobra=0.5)
    for s in (-1, 1):
        for k in range(3):
            caixa('cot%d%d' % (s, k), (10, 2.4, 7.4), (6.8 * s, -9.2, 14.6 + k * 9), 'cortica_c', tr, 1.6)
    caixa('coab', (3.0, 2, 28), (0, -9.6, 24), 'camisa', tr, 0.6)
    faixa_cintura(pel, 14, 12, 'corda', 4)
    for l in ('esq', 'dir'):
        tubo('arr_' + l, 7.0, 7.0, 5, (0, 0, -9), 'calca_clara', J['joelho_' + l], lados=16)
        tubo('per_' + l, 4.8, 3.9, 22, (0, 0, -11), 'pele', J['joelho_' + l], lados=14)
    bracos(J, 0.96, 'dobrada', mat='camisa', dobra_mat='camisa_clara', mk=1.04)
    tubo('var', 1.3, 0.6, 96, (5, 11.4, 42), 'cana', tr, rot=(0, r(20), 0), lados=8)      # a vara, nas costas
    for k in range(3):
        tubo('vfi%d' % k, 1.8, 1.8, 2.4, (5 + (k - 1) * 9, 11.4, 42 + (k - 1) * 25), 'corda', tr, rot=(0, r(20), 0), lados=8)
    for k, x in enumerate((-17.4, -13.6, 14.6, 18.2)):      # os peixes do dia, pendurados no cinto
        tubo('lin%d' % k, 0.5, 0.5, 6, (x, -4, 9), 'corda', pel, lados=6)
        bola('pei%d' % k, 1, (x, -4.4, -1), 'peixe' if k % 2 else 'peixe_c', pel, esc=(2.6, 2.0, 8.4), seg=14)
        caixa('rab%d' % k, (5.8, 1.0, 4), (x, -4.4, -10), 'peixe', pel, 0.6)
        bola('peo%d' % k, 0.9, (x + 1.4, -6.0, 4), 'preto', pel, seg=6)
    rosto(cab, sobr=1.5, sobr_ang=-8, boca='sorriso', nariz=1.5, idade=2, queixo=(1.1, 1.0, 0.95), cor_sobr='cabelo_claro')
    barba(cab, 7, 1.0, CAB, n=17, semente=31, volume=7)
    mechas(cab, CAB, 93, comp=0.5, solto=0.1, frente=False)
    pano('jun', 2.4, 27, 13, 'junco', cab, (0, 0, 21), ach=1.0, pregas=18, fundo=0.9)
    anel('jun_a', 15, 1.0, (0, 0, 15.2), 'corda', cab)
    bola('jun_t', 3.2, (0, 0, 21), 'corda', cab, esc=(1, 1, 0.7), seg=12)


def zelador(J):     # Porteiro: um Casco que ainda recebe hóspede. Casaquinha vermelha com galão, chapeuzinho de lado, musgo na junta, molho de chaves
    from heroi import corpo_casco
    pel, tr, cab = corpo_casco(J)
    F.GRUPO[0] = None
    caixa('cas', (29, 21, 33), (0, 0, 25), 'vermelho', tr, 6, dobra=0.5)
    caixa('cas_l', (8, 1.8, 30), (0, -10.8, 25), 'creme', tr, 1.0)
    for s in (-1, 1):
        for k in range(4):
            bola('bot%d%d' % (s, k), 1.5, (6.4 * s, -11.2, 14 + k * 7), 'ouro', tr, seg=10)
            caixa('gal%d%d' % (s, k), (5, 1.0, 1.4), (9.4 * s, -10.9, 14 + k * 7), 'ouro', tr, 0.3)
        caixa('dra%d' % s, (9, 13, 2.6), (15 * s, 0, 42.6), 'ouro', tr, 1.0)
        for k in range(4):
            tubo('fra%d%d' % (s, k), 0.8, 0.8, 5, (19 * s, -4.6 + k * 3, 39.6), 'ouro', tr, lados=6)
    pano('aba', 14.6, 17.4, 15, 'vermelho', pel, (0, 0, 12), ach=0.8, abre=(0, 70), pregas=5, fundo=0.8, rasgo=3, semente=3)
    caixa('gra', (9, 2.4, 4), (0, -11.6, 43), 'preto', tr, 1.2)
    anel('mol', 3.6, 0.8, (15.4, -5, 6), 'ouro', pel, rot=(r(90), 0, 0))
    for k in range(4):
        caixa('cha%d' % k, (1.4, 1.0, 7), (13.4 + k * 1.5, -5.6, 0), ('ouro', 'ferro')[k % 2], pel, 0.3, rot=(0, r(-16 + k * 11), 0))
    for l in ('esq', 'dir'):
        tubo('mng_' + l, 6.6, 7.0, 17, (0, 0, -7), 'vermelho', J['ombro_' + l], lados=18)
        tubo('pnh_' + l, 6.6, 6.6, 4, (0, 0, -11), 'ouro', J['cotovelo_' + l], lados=18)
    ch = vazio('chp', (3.4, -1, 14.6), cab, (0, r(13), 0))
    tubo('chc', 9.4, 9.0, 9, (0, 0, 4), 'vermelho', ch, lados=24)
    anel('cha', 9.5, 1.1, (0, 0, 0.6), 'ouro', ch)
    bola('chb', 1.5, (0, 0, 9), 'ouro', ch, seg=10)
    for k, (x, y, z, p) in enumerate(((-9, 5, 46, tr), (8, 9, 38, tr), (-10, 8, 12, cab), (12, -6, 14, tr), (-13, -4, 8, pel))):
        bola('mus%d' % k, 3.8, (x, y, z), ('folha_e', 'folha')[k % 2], p, esc=(1.2, 0.9, 0.6), seg=10)
    fio('her', [(-12, -6, 6), (-13, -9, 18), (-10, -11, 30), (-13, -8, 42)], 0.8, 'folha_e', tr)
    for k in range(5):
        bola('hef%d' % k, 2.0, (-12 + (k % 2) * 2, -9.6 - (k % 3), 9 + k * 7.4), 'folha', tr, esc=(1.1, 0.5, 0.8), seg=8)


# ---------- quem derruba o mato ----------
def serra(J):       # Dona Serra: larga, camisa xadrez, avental de couro grosso, uma lâmina de serra redonda de ombreira, cabelo grisalho em trança
    pel, tr, cab = humano(J, 1.04, 1.16, busto=11, cano=19)
    for k in range(5):
        for lado in (-1, 1):
            caixa('xh%d%d' % (k, lado), (28.4, 1.0, 1.8), (0, 9.2 * lado, 12 + k * 7), 'xadrez', tr, 0.4)
    for k in range(5):
        for lado in (-1, 1):
            caixa('xv%d%d' % (k, lado), (1.8, 1.0, 32), (-11 + k * 5.5, 9.4 * lado, 26), 'xadrez', tr, 0.4)
    caixa('ave', (23, 2.4, 52), (0, -11.8, 8), 'couro', tr, 1.6, dobra=0.6)
    caixa('avb', (15, 2.0, 8), (0, -13.2, 2), 'couro_escuro', tr, 1.0)
    for k in range(3):
        caixa('cun%d' % k, (3, 2.4, 9), (-5 + k * 5, -13.6, 7), 'ferro', tr, 0.5)
    faixa_cintura(pel, 16.6, 12, 'couro_escuro', 5)
    bracos(J, 1.08, 'dobrada', mat='camisa', dobra_mat='camisa_clara', mk=1.12, fechada=True)
    om = J['ombro_dir']     # a serra
    lam = vazio('lam', (4.4, 0, 4), om, (0, r(58), 0))
    tubo('lad', 12.4, 12.4, 1.6, (0, 0, 0), 'ferro', lam, lados=32)
    tubo('lam_c', 4, 4, 3, (0, 0, 0.6), 'couro_escuro', lam, lados=16)
    for k in range(16):
        a = r(k * 22.5)
        caixa('den%d' % k, (3.6, 3.2, 1.4), (13.0 * math.cos(a), 13.0 * math.sin(a), 0), 'ferro_claro', lam, 0.2, rot=(0, 0, a + r(24)))
    bracadeira(J, 'esq', 'couro', raio=6.2)
    bracadeira(J, 'dir', 'couro', raio=6.2)
    rosto(cab, sobr=1.4, sobr_ang=12, boca='seria', nariz=1.3, idade=1, queixo=(1.16, 1.02, 0.95))
    cicatriz(cab, -6.4, -3, 24, 11)
    mechas(cab, CAB, 71, comp=0.36, solto=0.0, frente=False, fluxo=(0, 1.0, -0.2))
    franja(cab, CAB, 23, n=11, baixo=3.0, lado=7)
    for k in range(9):      # a trança, por cima do ombro
        bola('tra%d' % k, 3.6 - k * 0.16, (-11 + k * 0.3, 4 - k * 1.9, -8 - k * 4.0), CAB[k % 3], cab, esc=(1.1, 1, 0.9), seg=12)
    fio('fai', [em_volta(14.4, a, 1.0) + (6.8,) for a in range(-180, 181, 20)], 1.7, 'vermelho', cab)
    tubo('lap', 0.9, 0.9, 11, (14.2, -4, 5), 'miolo', cab, rot=(r(78), 0, r(12)), lados=8)


def serrador_a(J):  # o grande: gorro de lã, barba de serragem, camisa xadrez sem manga, corda no ombro
    pel, tr, cab = humano(J, 1.08, 1.24, barriga=11, cano=20)
    for k in range(5):
        for lado in (-1, 1):
            caixa('xh%d%d' % (k, lado), (30.4, 1.0, 2.2), (0, 9.8 * lado, 12 + k * 7), 'xadrez', tr, 0.4)
    for s in (-1, 1):
        caixa('sus%d' % s, (3.4, 1.8, 40), (8 * s, -11.6, 24), 'couro_escuro', tr, 0.6, rot=(r(-4), 0, 0))
        caixa('sut%d' % s, (3.4, 1.8, 40), (8 * s, 10.6, 24), 'couro_escuro', tr, 0.6)
    faixa_cintura(pel, 17.4, 11, 'couro_escuro', 5)
    for k in range(4):
        anel('cor%d' % k, 18.6 + k * 0.8, 1.5, (0, 0, 27 + k), 'corda' if k % 2 else 'corda_e', tr, rot=(0, r(-50), 0), esc=(1, 0.72, 1))
    bracos(J, 1.18, 'nada', mat='pele', mk=1.2, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, 'couro', raio=6.4)
    rosto(cab, sobr=1.7, sobr_ang=8, boca='seria', nariz=1.6, queixo=(1.2, 1.04, 0.95))
    barba(cab, 12, 1.2, CAB, n=21, semente=44, volume=9.6)
    for k in range(9):
        bola('srg%d' % k, 0.9, (-7 + k * 1.8, -14.6 - (k % 3) * 0.6, -9 - (k * 5) % 9), 'miolo', cab, seg=6)
    mechas(cab, CAB, 57, comp=0.5, solto=0.1, frente=False)
    bola('gor', 15.0, (0, 1.4, 6.6), 'la', cab, esc=(1, 1, 0.84), seg=28)
    anel('gob', 14.4, 2.4, (0, 0.4, 6.0), 'la_c', cab, rot=(r(5), 0, 0))
    bola('gop', 3.6, (0, 2, 20.6), 'la_c', cab, seg=12)


def serrador_b(J):  # o magro: véu de mosquito enrolado no chapéu, casaco comprido encardido, machadinha no cinto, luvas grossas
    pel, tr, cab = humano(J, 1.04, 0.92, cano=21)
    colete_couro(tr, 'lona', 0.96, tiras=2)
    mt = J['manto'] = vazio('manto', (0, 0, 10), pel)
    pano('cas', 13.4, 18.4, 32, 'lona', mt, ach=0.78, abre=(0, 60), pregas=7, fundo=1.1, rasgo=4, semente=6)
    faixa_cintura(pel, 13.6, 12, 'couro_escuro', 5)
    tubo('mac', 1.1, 1.1, 21, (-15, -2, 0), 'madeira', pel, rot=(r(6), 0, 0), lados=8)
    caixa('mal', (1.8, 9, 6), (-15, -5, 9), 'ferro_claro', pel, 0.5)
    bolsa(pel, 14, 'couro_escuro')
    bracos(J, 0.96, 'longa', mat='lona', dobra_mat='couro', mk=1.12, fechada=True, pele='couro')
    ombreira(J, 'esq', 'couro', 8.0, 2)
    rosto(cab, sobr=1.2, sobr_ang=12, boca='seria', nariz=1.4, queixo=(0.96, 1.0, 0.98))
    barba(cab, 3, 1.0, CAB, n=13, semente=12, volume=6.4)
    mechas(cab, CAB, 38, comp=0.8, solto=0.16, frente=False)
    chapeu(cab, 'lona_clara', 'folha_e', aba=22, copa=(12.4, 13.6, 9), cai=4, pregas=3, onda=1.2, ang=3)
    pano('veu', 19.6, 17.6, 25, 'veu', cab, (0, 0.6, 9.2), ach=0.98, abre=(0, 124), pregas=12, fundo=0.8)


G10 = {'folha': '#5a8a40', 'folha_e': '#3e6632', 'folha_c': '#8cb856', 'flor': '#d8584a', 'flor_b': '#e8c0dc', 'miolo': '#e8c868', 'cabaca': '#c08a48', 'madeira': '#6e5036', 'cipo': '#8a7444', 'pintura': '#a8d070', 'osso': '#e8dcc0',
       'cana': '#b8a060', 'barro': '#c8b088', 'couro_v': '#7a5638', 'casca': '#8a6a48', 'cortica': '#a87c50', 'cortica_c': '#c89a68', 'corda': '#b89a68', 'corda_e': '#8e7448', 'calca_clara': '#8a8468', 'peixe': '#7a98a0', 'peixe_c': '#b8ccc8',
       'junco': '#c8b070', 'vermelho': '#a03832', 'creme': '#e4d8bc', 'ouro': '#dcae48', 'preto': '#26201e', 'ferro': '#7a7678', 'ferro_claro': '#b4b0ac', 'xadrez': '#3e2420', 'la': '#8e3a34', 'la_c': '#b86050', 'lona': '#7c7254', 'lona_clara': '#9c9070', 'veu': '#c8ccb0'}
CORES = {
    'seiva': {'pele': '#8a5a3e', 'pele_funda': '#603a28', 'iris': '#6a9a50', 'cabelo': '#c4c0b4', 'cabelo_claro': '#e8e4da', 'cabelo_escuro': '#94907f', 'camisa': '#6e5a3c', 'camisa_clara': '#8c7650', 'saia': '#4a5a34', 'calca': '#4a4a34', 'bota': '#5a4430'},
    'cipo': {'pele': '#6a9a52', 'escamas': '#4a7440', 'ventre': '#c8d08c', 'olho_reptil': '#f0b83c', 'camisa': '#6a9a52', 'camisa_clara': '#8cb868', 'calca': '#5a5234', 'crista': '#c86a3c', 'crista_clara': '#e89c58', 'garra': '#3a3428'},
    'tari': {'pele': '#6e4530', 'pele_funda': '#4c2c1e', 'iris': '#c89a40', 'cabelo': '#1e1816', 'cabelo_claro': '#3c302a', 'cabelo_escuro': '#120e0c', 'camisa': '#7a5638', 'camisa_clara': '#96704c', 'calca': '#5a4a30', 'bota': '#4a3a28'},
    'broto': {'pele': '#94603f', 'pele_funda': '#6a402a', 'iris': '#5a8a4a', 'cabelo': '#4a2e1c', 'cabelo_claro': '#6e482e', 'cabelo_escuro': '#321e12', 'camisa': '#94603f', 'camisa_clara': '#b07a54', 'calca': '#5a4a30', 'bota': '#94603f'},
    'remanso': {'pele': '#a8724e', 'pele_funda': '#7a4e34', 'iris': '#4a7a8a', 'cabelo': '#b0aca4', 'cabelo_claro': '#d8d4cc', 'cabelo_escuro': '#84807a', 'camisa': '#d0c8b0', 'camisa_clara': '#e6e0cc', 'calca': '#6a6650', 'bota': '#a8724e'},
    'zelador': {'pele': '#8a8c80', 'chapa': '#a09a84', 'ferrugem_casco': '#7a5236', 'junta_escura': '#2c302a', 'olho_casco': '#f0c060', 'olho_casco_claro': '#fff0c0', 'mostrador': '#d8d4b8'},
    'serra': {'pele': '#b07850', 'pele_funda': '#7e5236', 'iris': '#5a6a4a', 'cabelo': '#8e8a86', 'cabelo_claro': '#b8b4b0', 'cabelo_escuro': '#66625e', 'camisa': '#a8493a', 'camisa_clara': '#c46a54', 'calca': '#4a4a44', 'bota': '#3a2a20'},
    'serrador_a': {'pele': '#c08a66', 'pele_funda': '#8c5e44', 'cabelo': '#7a4424', 'cabelo_claro': '#a0643a', 'cabelo_escuro': '#562c16', 'camisa': '#5a7a5a', 'camisa_clara': '#7a9a78', 'calca': '#5a5046', 'bota': '#3a2a20'},
    'serrador_b': {'pele': '#8e5e42', 'pele_funda': '#64402c', 'cabelo': '#2a221e', 'cabelo_claro': '#463a34', 'cabelo_escuro': '#1a1412', 'camisa': '#a89a78', 'camisa_clara': '#c2b694', 'calca': '#46443a', 'bota': '#33261c'},
}
Q, QA, QG = (240, 264, 120, 226), (200, 236, 100, 206), (220, 256, 110, 222)


def m_abre(J, a, q):        # as mãos abertas, de quem recebe
    braco(J, 'esq', -16, -16, -58); braco(J, 'dir', -16, 16, -58)


def m_porteiro(J, a, q):    # uma mão nas costas, a outra na frente, feito garçom
    braco(J, 'esq', 26, 8, -58); braco(J, 'dir', -20, 4, -84)


NOVOS = {
    'seiva': (seiva, jeito_saia(6, 0.6, m_abre), QG, ANDA),
    'cipo': (cipo, jeito_calca(9, 1.05), QG, ANDA),
    'tari': (tari, jeito_calca(2, 1.0), QG, ANDA),
    'broto': (broto, jeito_calca(2, 1.1), QA, ANDA),
    'remanso': (remanso, jeito_calca(7, 0.75), QG, ANDA),
    'zelador': (zelador, jeito_calca(1, 0.6, m_porteiro), QG, ANDA),
    'serra': (serra, jeito_calca(1, 0.95), Q, None),
    'serrador_a': (serrador_a, jeito_calca(2, 0.9), Q, None),
    'serrador_b': (serrador_b, jeito_calca(3, 0.95), Q, None),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G10, **v} for k, v in CORES.items()}, {'cipo': ESC(), 'zelador': {'pele': (0.16, [(0.0, 'ferrugem_casco'), (0.36, 'pele')]), 'chapa': (0.2, [(0.0, 'ferrugem_casco'), (0.3, 'chapa')])}})
    F.METAL.update({'ouro', 'metal', 'ferro', 'ferro_claro'})
    F.SEM_TONS.update({'olho_casco', 'olho_casco_claro'})
    if sys.argv[1] == 'zelador':
        F.METAL.update({'pele', 'chapa'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
