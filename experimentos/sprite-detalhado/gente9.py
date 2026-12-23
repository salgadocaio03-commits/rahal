"""Gente da Arca e da Baía Seca (v60): a Guarda Dourada, a Cidade Branca, o carro da água, o Porto Seco e a nave do Almirante.
    python3 gente9.py dourado          (folha inteira, em mvp-deserto/arte/gente/)
    python3 gente9.py lista
Quem luta (dourado, aurea) depois passa por repartir.py.
"""
import math
import os
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, fio, franja, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia  # noqa: E402
from gente3 import faixa_cintura, na_mao  # noqa: E402
from gente4 import CAB, bolsa, humano, registra, tira, turbante  # noqa: E402
from gente5 import G5, bracadeira, cicatriz, corrente, em_volta, joelheira, ombreira, peitoral  # noqa: E402


def saiote(J, pel, r0, r1, alt, mat, barra=None, pregas=10, fundo=1.3, z=11, ach=0.8, larg=4, **kb):
    sa = J['saia'] = vazio('saia', (0, 0, z), pel)
    pano('saia_p', r0, r1, alt, mat, sa, ach=ach, pregas=pregas, fundo=fundo, **kb)
    if barra:
        pano('saia_b', r1 - 0.4, r1 + 0.4, larg, barra, sa, (0, 0, -alt + larg), ach=ach, pregas=pregas, fundo=fundo, **kb)
    return sa


def sol(pai, loc, q=4.0, n=10, mat='ouro'):     # o sol da Arca, de raios curtos
    s = vazio('sol%d' % int(loc[2] * 7 + loc[1]), loc, pai, (r(90), 0, 0))
    tubo('sl_c', q * 0.62, q * 0.62, 1.6, (0, 0, 0.8), mat, s, lados=20)
    for k in range(n):
        a = r(k * 360 / n)
        caixa('sl_r%d' % k, (q * 0.62, q * 0.2, 1.2), (q * 0.95 * math.cos(a), q * 0.95 * math.sin(a), 0.2), mat, s, 0.2, rot=(0, 0, a))


# ---------- a Guarda ----------
def dourado(J):     # Guarda Dourada: o rosto é uma máscara lisa de ouro, elmo com pluma branca, capa curta de um ombro só
    pel, tr, cab = humano(J, 1.08, 1.04, cano=19)
    pano('sb', 13.8, 18.8, 28, 'branco', pel, (0, 0, 12), ach=0.76, abre=(0, 20), pregas=9, fundo=1.0)
    pano('sb_b', 18.2, 19.0, 3, 'ouro', pel, (0, 0, -13), ach=0.76, abre=(0, 20), pregas=9, fundo=1.0)
    peitoral(tr, 'ouro', 1.02)
    sol(tr, (0, -13.4, 31), 5.0, 10, 'ouro_claro')
    for k in range(4):      # as lâminas da barriga
        caixa('lam%d' % k, (22 - k, 16.4, 3.4), (0, -0.6, 17 - k * 3.6), 'ouro' if k % 2 else 'ouro_escuro', tr, 1.2)
    faixa_cintura(pel, 14.8, 11, 'azul', 5)
    caixa('fx', (7, 1.6, 21), (6, -11.4, 0), 'azul', pel, 0.7, rot=(0, r(-4), 0), dobra=0.5)
    mt = J['manto'] = vazio('manto', (-4, 7, 47), tr)
    pano('capa', 11, 18, 40, 'branco', mt, (0, -3, 0), ach=0.74, abre=(24, 150), pregas=6, fundo=1.2)
    pano('capa_b', 17.4, 18.2, 3, 'azul', mt, (0, -3, -37), ach=0.74, abre=(24, 150), pregas=6, fundo=1.2)
    bracos(J, 0.98, 'longa', mat='branco', dobra_mat='ouro', mk=1.04, fechada=True)
    for l in ('esq', 'dir'):
        ombreira(J, l, 'ouro', 9.4, 3)
        bracadeira(J, l, 'ouro', fiv=False, raio=5.8)
        joelheira(J, l, 'ouro')
    rosto(cab, sobr=0.4, sobr_ang=0, boca='seria', nariz=0.8)
    bola('masc', 13.6, (0, -1.0, -1.4), 'ouro_claro', cab, esc=(1.0, 1.04, 1.06), seg=34)       # a máscara
    for s in (-1, 1):
        caixa('ma_o%d' % s, (5.4, 1.6, 1.8), (5.0 * s, -14.4, 1.4), 'fresta', cab, 0.6, rot=(0, r(-8 * s), r(14 * s)))
        caixa('ma_b%d' % s, (0.9, 1.2, 8), (7.4 * s, -12.6, -6), 'ouro_escuro', cab, 0.3, rot=(0, r(10 * s), r(20 * s)))
    caixa('ma_n', (2.4, 2.6, 8), (0, -15.0, -1.4), 'ouro_claro', cab, 1.0)
    caixa('ma_l', (5, 1.2, 0.9), (0, -14.4, -8.4), 'ouro_escuro', cab, 0.3)
    bola('elmo', 14.8, (0, 1.2, 5.4), 'ouro', cab, esc=(1.02, 1.02, 0.88), seg=32)
    pano('elmo_n', 14.0, 17.4, 13, 'ouro_escuro', cab, (0, 1.6, 3), ach=0.98, abre=(0, 66), pregas=1, fundo=0)
    anel('elmo_a', 15.0, 1.2, (0, 0.8, 7.4), 'ouro_claro', cab)
    for k in range(9):      # a pluma, da testa até a nuca
        a = r(-30 + k * 17)
        bola('pl%d' % k, 4.4 - abs(k - 3) * 0.2, (0, -1 + 17.4 * math.sin(a), 6 + 17.6 * math.cos(a)), 'branco' if k % 3 else 'branco_sombra', cab, esc=(0.62, 1.1, 1.3), seg=12)


def aurea(J):       # Capitã Áurea: rosto à mostra, cicatriz de queimado, cabelo raspado, manto azul inteiro e gola de sol
    pel, tr, cab = humano(J, 1.1, 1.02, busto=8.6, cano=21)
    pano('sb', 13.6, 18.4, 31, 'azul', pel, (0, 0, 12), ach=0.76, abre=(0, 36), pregas=8, fundo=1.0)
    pano('sb_b', 17.8, 18.6, 3.4, 'ouro', pel, (0, 0, -16), ach=0.76, abre=(0, 36), pregas=8, fundo=1.0)
    peitoral(tr, 'branco', 1.0)
    for s in (-1, 1):
        caixa('fr%d' % s, (1.8, 2.2, 24), (7.4 * s, -10.6, 28), 'ouro', tr, 0.4, rot=(0, r(-10 * s), 0))
    sol(tr, (0, -13.4, 32), 6.2, 12)
    faixa_cintura(pel, 14.4, 11, 'ouro', 4)
    for k in range(11):     # a gola: um sol de lâminas atrás da cabeça
        a = -75 + k * 15
        caixa('gs%d' % k, (3.0, 1.4, 17 - abs(k - 5) * 0.9), (17 * math.sin(r(a)), 7.4, 57 + 12 * math.cos(r(a))), 'ouro' if k % 2 else 'ouro_claro', tr, 0.5, rot=(0, r(a), 0))
    mt = J['manto'] = vazio('manto', (0, 8, 47), tr)
    pano('capa', 12.6, 23, 72, 'azul', mt, (0, -3, 0), ach=0.74, abre=(0, 116), pregas=9, fundo=1.6)
    pano('capa_b', 22.4, 23.4, 4, 'ouro', mt, (0, -3, -68), ach=0.74, abre=(0, 116), pregas=9, fundo=1.6)
    bracos(J, 0.96, 'longa', mat='branco', dobra_mat='ouro', mk=1.0, fechada=True)
    ombreira(J, 'dir', 'ouro', 11, 4)
    ombreira(J, 'esq', 'ouro', 8.6, 2)
    for l in ('esq', 'dir'):
        bracadeira(J, l, 'ouro', fiv=False, raio=5.8)
        joelheira(J, l, 'ouro')
    rosto(cab, sobr=1.2, sobr_ang=12, boca='seria', nariz=1.1, queixo=(1.0, 1.0, 0.95))
    cicatriz(cab, 6.0, 1, -18, 13)
    cicatriz(cab, 8.4, -3, -8, 9)
    mechas(cab, CAB, 303, comp=0.16, solto=0.0, frente=False)
    for k in range(8):      # uma trança só, no alto, puxada para trás
        bola('trc%d' % k, 3.6 - k * 0.16, (0, -4 + k * 3.4, 15.4 - k * k * 0.42), CAB[k % 3], cab, esc=(1.1, 1, 0.8), seg=12)
    anel('trc_a', 2.8, 0.9, (0, 20.4, -4.4), 'ouro', cab)
    for s in (-1, 1):
        bola('bri%d' % s, 1.6, (13.8 * s, -1.6, -6), 'ouro', cab, seg=10)


# ---------- a Cidade Branca ----------
def alva(J):        # Doutora Alva: avental engomado, luvas até o cotovelo, lente presa na testa, estojo de instrumentos no peito
    pel, tr, cab = humano(J, 0.98, 0.9, busto=9, cano=10)
    saiote(J, pel, 12, 18.6, 58, 'azul_claro', 'azul', 9, 1.2)
    caixa('av', (19, 1.8, 72), (0, -11.6, -2), 'branco', tr, 1.2, dobra=0.4)
    caixa('av_b', (9, 1.4, 9), (5, -12.8, 4), 'branco_sombra', tr, 0.8)
    for k in range(5):
        tubo('ins%d' % k, 0.7, 0.7, 9 + (k * 3) % 5, (-6 + k * 2.8, -13.4, 36), ('metal', 'ouro', 'metal')[k % 3], tr, lados=8)
    caixa('ins_c', (16, 2.4, 6), (0, -12.6, 28), 'couro', tr, 0.8)
    faixa_cintura(pel, 12.6, 12, 'branco_sombra', 4)
    bracos(J, 0.86, 'longa', mat='azul_claro', dobra_mat='branco', mk=0.9, fechada=False, pele='luva')
    for l, s in LADOS:
        tubo('lv_' + l, 5.4, 4.6, 14, (0, 0, -4), 'luva', J['cotovelo_' + l], lados=18)
    rosto(cab, sobr=0.8, sobr_ang=4, boca='seria', nariz=1.0, idade=1, queixo=(0.94, 0.98, 0.9))
    mechas(cab, CAB, 41, comp=0.4, solto=0.0, frente=False, fluxo=(0, 1.0, -0.2))
    franja(cab, CAB, 9, n=13, baixo=3.4, lado=6)
    bola('coque', 6.4, (0, 12.4, 9), 'cabelo', cab, esc=(1, 0.9, 1), seg=20)
    tubo('coq_p', 0.6, 0.6, 24, (12, 13, 11), 'ouro', cab, rot=(0, r(90), r(8)), lados=8)
    fio('ocl', [em_volta(14.4, a, 1.0) + (8.6,) for a in range(-180, 181, 20)], 0.9, 'couro_escuro', cab)
    tubo('lent', 5.0, 4.4, 3.4, (4.4, -13.6, 9.4), 'ouro', cab, rot=(r(78), 0, r(10)), lados=20)
    bola('lent_v', 3.7, (4.6, -15.4, 10.0), 'vidro', cab, esc=(1, 0.4, 1), seg=14)


def perolino(J):    # o dono da Galeria: enorme e delicado, túnica de seda malva, bigode encerado, anéis, almofadinha de joias
    pel, tr, cab = humano(J, 0.98, 1.24, barriga=13, cano=10)
    saiote(J, pel, 17, 23.4, 60, 'malva', 'ouro', 11, 1.5)
    caixa('tc', (30, 20, 33), (0, 0, 23.5), 'malva', tr, 8, dobra=0.5)
    pano('est', 11, 21.6, 22, 'branco', tr, (0, 0, 51), ach=0.8, abre=(0, 34), pregas=9, fundo=0.9)
    pano('est_b', 21.0, 22.0, 3, 'ouro', tr, (0, 0, 31), ach=0.8, abre=(0, 34), pregas=9, fundo=0.9)
    for k in range(9):      # o colar de pérolas, em duas voltas
        a = -64 + k * 16
        for v in range(2):
            x, y = em_volta(13 + v * 3, a, 0.86)
            bola('per%d%d' % (k, v), 1.9, (x, y - 1.6, 46 - math.cos(r(a)) * (6 + v * 7)), 'perola', tr, seg=10)
    faixa_cintura(pel, 19.4, 11, 'malva_escura', 7)
    bracos(J, 1.0, 'larga', mat='malva', dobra_mat='ouro', mk=1.0)
    al = J['almofada'] = vazio('almofada', (0, -9, -3), J['punho_esq'], (r(70), 0, 0))
    caixa('alm', (15, 13, 5), (0, 0, 0), 'azul', al, 2.4, dobra=0.8)
    for k, m in enumerate(('ouro', 'vermelho', 'vidro')):
        bola('jo%d' % k, 1.9, (-4 + k * 4, -1 + (k % 2) * 3, 3.4), m, al, seg=10)
    rosto(cab, sobr=0.8, sobr_ang=-10, boca='sorriso', nariz=0.9, idade=1, queixo=(1.26, 1.04, 0.95))
    bola('papada', 8.4, (0, -5, -11), 'pele', cab, esc=(1.3, 0.9, 0.6), seg=20)
    for s in (-1, 1):       # o bigode que dá uma volta
        fio('big%d' % s, [(0.8 * s, -14.6, -5.4), (5 * s, -14.6, -6.4), (9 * s, -12.8, -4.4), (10.4 * s, -12.0, -1.0), (8.6 * s, -12.6, 0.4)], 1.1, 'cabelo', cab)
        anel('br%d' % s, 2.4, 0.7, (14.0 * s, -1.6, -7), 'ouro', cab, rot=(0, r(90), 0))
    mechas(cab, CAB, 17, comp=0.3, solto=0.0, frente=False, fluxo=(0, 1.0, -0.2))
    pano('tq', 11.4, 15.0, 11, 'malva_escura', cab, (0, 1, 19), ach=1.0, pregas=8, fundo=0.7)
    bola('tq_t', 11.6, (0, 1, 18), 'malva', cab, esc=(1, 1, 0.5), seg=22)
    bola('tq_j', 2.6, (0, -13.4, 11.6), 'vermelho', cab, esc=(1, 0.6, 1.2), seg=12)


def jacinta(J):     # quem cuida do jardim: mora embaixo e trabalha em cima. Uniforme branco com o joelho verde, tesourão, flor escondida
    pel, tr, cab = humano(J, 0.93, 0.98, busto=9, cano=15)
    pano('jal', 12.6, 17, 26, 'branco', pel, (0, 0, 13), ach=0.78, abre=(180, 20), pregas=7, fundo=0.9)
    caixa('av', (20, 1.8, 46), (0, -10.4, 14), 'verde', tr, 1.2, dobra=0.6)
    caixa('av_b', (15, 2.4, 9), (0, -11.8, 6), 'verde_claro', tr, 1.0)
    for k in range(3):
        fio('fl%d' % k, [(-4 + k * 4, -13, 8), (-4 + k * 4.4, -13.6, 15 + k)], 0.6, 'verde_claro', tr)
        bola('fl_c%d' % k, 1.9, (-4 + k * 4.4, -13.8, 16 + k), ('vermelho', 'perola', 'malva')[k], tr, seg=10)
    faixa_cintura(pel, 13.4, 12, 'corda', 4)
    for s in (-1, 1):       # o tesourão no quadril
        caixa('ts%d' % s, (2.0, 1.4, 21), (15.4 + s * 1.0, -2, -2), 'metal', pel, 0.4, rot=(r(8), r(5 * s), 0))
        anel('ts_c%d' % s, 2.6, 0.8, (15.4 + s * 2.6, -3, 11), 'couro', pel, rot=(r(90), 0, 0))
    bracos(J, 0.9, 'dobrada', mat='branco', dobra_mat='branco_sombra', mk=0.96)
    for l in ('esq', 'dir'):
        caixa('jv_' + l, (9, 2, 9), (0, -6.6, -1), 'verde', J['joelho_' + l], 2.0)
    rosto(cab, sobr=1.1, sobr_ang=-2, boca='mansa', nariz=1.2, idade=1, queixo=(1.0, 1.0, 0.88))
    mechas(cab, CAB, 88, comp=0.7, solto=0.12, frente=False)
    franja(cab, CAB, 21, n=13, baixo=6.4, lado=-4)
    chapeu(cab, 'palha', 'verde', aba=21, copa=(11.6, 13.4, 9), cai=5, pregas=3, onda=1.2, ang=-6)


def nobre_a(J):     # Dona Leocádia: vestido de sino branco e ouro, peruca alta feito onda, leque, pescoço de anéis
    pel, tr, cab = humano(J, 1.0, 0.86, busto=8.6, cano=8)
    saiote(J, pel, 11.4, 25, 62, 'branco', 'ouro', 14, 2.0, larg=5)
    pano('sob', 11.8, 20, 34, 'azul_claro', J['saia'], (0, 0, 0), ach=0.8, abre=(0, 40), pregas=10, fundo=1.4)
    caixa('corp', (21, 14, 30), (0, 0, 26), 'azul_claro', tr, 5.4, dobra=0.3)
    for k in range(4):
        pontos('lac%d' % k, (-3.4, -8.0, 16 + k * 6), (3.4, -8.0, 19 + k * 6), 4, 'ouro', tr)
    faixa_cintura(pel, 13.2, 13, 'ouro', 7)
    pano('om', 8.4, 17, 11, 'branco', tr, (0, 0, 47), ach=0.8, pregas=11, fundo=1.0)
    for k in range(4):
        anel('psc%d' % k, 5.2, 0.9, (0, 0.4, 55 + k * 2.2), 'ouro', tr)
    bracos(J, 0.8, 'larga', mat='branco', dobra_mat='ouro', mk=0.84, fechada=True)
    lq = J['leque'] = vazio('leque', (0, -5, -5), J['punho_dir'], (r(-20), 0, 0))
    for k in range(9):
        caixa('lq%d' % k, (3.2, 0.7, 17), (math.sin(r(-52 + k * 13)) * 9, 0, math.cos(r(-52 + k * 13)) * 9), 'perola' if k % 2 else 'malva', lq, 0.2, rot=(0, r(-52 + k * 13), 0))
    rosto(cab, sobr=0.5, sobr_ang=-14, boca='seria', nariz=0.9, idade=1, queixo=(0.88, 0.96, 0.92))
    mechas(cab, CAB, 61, comp=0.5, solto=0.0, frente=False, fluxo=(0, 0.6, 1.0))
    for k in range(5):      # a onda no alto da cabeça
        bola('onda%d' % k, 11.6 - k * 1.5, (1.6 * math.sin(k * 1.4), 2 + k * 0.6, 12 + k * 6.6), CAB[k % 3], cab, esc=(1.05, 0.95, 0.72), seg=22)
    for s in (-1, 1):
        for k in range(3):
            anel('cac%d%d' % (s, k), 2.6, 1.5, (13.2 * s, -1, -3 - k * 4.6), CAB[k % 3], cab)
    fio('fita', [em_volta(12.0, a, 0.95) + (19,) for a in range(-180, 181, 24)], 1.1, 'ouro', cab)
    bola('fit_j', 2.6, (0, -12.6, 19.4), 'azul', cab, esc=(1, 0.6, 1.3), seg=12)


def nobre_b(J):     # Dom Celso: velho alto de casaca azul até o joelho, bengala de osso, cartola curta, monóculo
    pel, tr, cab = humano(J, 1.06, 0.9, cano=17)
    caixa('cc', (24, 16, 35), (0, 0, 24), 'azul', tr, 6.4, dobra=0.4)
    mt = J['manto'] = vazio('manto', (0, 0, 11), pel)
    pano('casaca', 12.8, 18.4, 42, 'azul', mt, ach=0.78, abre=(0, 60), pregas=6, fundo=1.0)
    pano('casaca_b', 18.0, 18.8, 3, 'ouro', mt, (0, 0, -39), ach=0.78, abre=(0, 60), pregas=6, fundo=1.0)
    caixa('col', (10, 2, 30), (0, -8.0, 26), 'branco', tr, 1.2)
    for k in range(5):
        for s in (-1, 1):
            bola('bt%d%d' % (k, s), 1.2, (6.6 * s, -8.8, 14 + k * 6), 'ouro', tr, seg=8)
    for k in range(3):
        pano('jab%d' % k, 3.4, 5.6 - k * 0.5, 5, 'branco', tr, (0, -8.6, 47 - k * 4), ach=0.6, pregas=6, fundo=0.6)
    faixa_cintura(pel, 13, 12, 'ouro', 3)
    bracos(J, 0.88, 'longa', mat='azul', dobra_mat='branco', mk=0.92, fechada=True)
    bg = J['bengala'] = vazio('bengala', (0, 0, -4), J['punho_dir'])
    tubo('beng', 1.3, 1.1, 48, (0, -2, 6), 'couro_escuro', bg, lados=10)
    bola('beng_p', 3.4, (0, -2, 7), 'perola', bg, esc=(1, 1.4, 0.9), seg=14)
    rosto(cab, sobr=1.3, sobr_ang=12, boca='seria', nariz=1.3, idade=2, queixo=(0.92, 1.0, 1.0), cor_sobr='cabelo_claro')
    barba(cab, 7, 0.8, CAB, n=13, semente=8, volume=6.8)
    mechas(cab, CAB, 29, comp=0.7, solto=0.0, frente=False)
    tubo('cart', 12.6, 12.0, 14, (0, 0.6, 22), 'azul', cab, lados=28)
    bola('cart_t', 12.6, (0, 0.6, 22), 'azul', cab, esc=(1, 1, 0.16), seg=24)
    pano('cart_a', 12.0, 18.6, 1.8, 'azul', cab, (0, 0.6, 9.6), ach=0.95, pregas=2, fundo=1.0)
    tubo('cart_f', 12.5, 12.5, 3.4, (0, 0.6, 13), 'ouro', cab, lados=28)
    anel('mon', 3.6, 0.7, (5.2, -14.0, 1.0), 'ouro', cab, rot=(r(90), 0, 0))
    fio('mon_f', [(8.6, -13, 0), (11, -9, -8), (8, -8, -16)], 0.5, 'ouro', cab)


# ---------- fora do muro ----------
def cota(J):        # quem vende a água do Império: colete branco com número, concha de cobre no peito, caderneta, boné de aba dura
    pel, tr, cab = humano(J, 1.0, 1.0, barriga=5, cano=16)
    caixa('col', (27, 17.4, 34), (0, 0, 24), 'branco', tr, 6.6, dobra=0.7)
    caixa('col_v', (9, 2, 31), (0, -8.4, 25), 'camisa', tr, 1.0)
    caixa('num', (7, 1.4, 6), (-8.4, -9.6, 34), 'azul', tr, 0.6)
    tira(tr, 'couro', 1, 9.6)
    tubo('cch', 5.4, 3.4, 5, (4, -11.6, 28), 'cobre', tr, rot=(r(80), 0, 0), lados=18)
    tubo('cch_c', 0.9, 0.9, 20, (8, -11.4, 24), 'cobre', tr, rot=(0, r(36), 0), lados=8)
    faixa_cintura(pel, 14.6, 12, 'couro_escuro', 5)
    for k in range(3):      # as canecas de medir
        tubo('can%d' % k, 3.4 - k * 0.5, 3.0 - k * 0.4, 6.4 - k, (13.4, -6 + k * 6.4, 5), 'metal', pel, lados=14)
    bracos(J, 0.98, 'dobrada', mk=1.0)
    lv = J['livro'] = vazio('livro', (0, -5, -4), J['punho_esq'], (r(70), 0, r(-20)))
    caixa('livro', (3.4, 11, 14), (0, 0, 2), 'azul', lv, 0.7)
    caixa('livro_f', (2.4, 10.4, 13), (0, -0.8, 2), 'branco', lv, 0.2)
    rosto(cab, sobr=1.3, sobr_ang=2, boca='seria', nariz=1.4, idade=1, queixo=(1.12, 1.0, 0.95))
    barba(cab, 2.4, 1.1, CAB, n=15, semente=12, volume=7.6)
    mechas(cab, CAB, 55, comp=0.4, solto=0.05, frente=False)
    bola('bone', 14.6, (0, 1.4, 7.4), 'branco', cab, esc=(1.03, 1.03, 0.6), seg=26)
    tubo('bone_f', 14.6, 14.9, 4, (0, 1, 10), 'azul', cab, lados=30)
    caixa('pala', (17, 9, 1.8), (0, -15.4, 6.4), 'couro_escuro', cab, 0.8, rot=(r(14), 0, 0))
    sol(cab, (0, -15.0, 12), 2.8, 8)


def marola(J):      # Marola, do Porto Seco: desmonta barco com a mão. Macacão de lona, gancho no ombro, tatuagem de onda, rede de cabelo
    pel, tr, cab = humano(J, 1.04, 1.16, busto=11, cano=17, camisa='camisa')
    caixa('mac', (24, 18.6, 24), (0, 0, 18), 'lona', tr, 6, dobra=0.8)
    for s in (-1, 1):
        caixa('alc%d' % s, (4, 19.4, 3), (8.4 * s, 0, 47), 'lona', tr, 1.0)
        caixa('alf%d' % s, (4, 2, 20), (8.4 * s, -9.6, 38), 'lona', tr, 0.8)
        bola('alb%d' % s, 1.7, (8.4 * s, -11, 31), 'cobre', tr, seg=10)
    caixa('bol', (11, 2, 8), (0, -10.4, 23), 'lona_clara', tr, 0.8)
    faixa_cintura(pel, 16, 11, 'corda', 5)
    corrente(tr, [(-12, -9, 47), (-9, -12, 36), (-4, -13, 27), (4, -13, 23), (11, -11, 27)], 'ferro', 1.8)
    bracos(J, 1.12, 'curta', mk=1.14, fechada=True)
    for k in range(3):      # a onda tatuada
        fio('onda%d' % k, [(-5, -3.4, -14 - k * 3), (-2, -5.0, -12 - k * 3), (1.6, -5.2, -15 - k * 3), (4.6, -3.4, -13 - k * 3)], 0.6, 'azul', J['ombro_esq'])
    gch = vazio('gancho', (12, 9, 44), tr, (r(-14), 0, r(16)))      # o gancho de estiva, nas costas
    tubo('gc', 1.8, 1.8, 52, (0, 0, 18), 'madeira', gch, lados=10)
    fio('gc_p', [(0, 0, 18), (0, 0, 26), (5, 0, 30), (10, 0, 27), (10, 0, 21)], 1.7, 'ferro', gch)
    rosto(cab, sobr=1.4, sobr_ang=6, boca='sorriso', nariz=1.3, queixo=(1.16, 1.0, 0.95))
    cicatriz(cab, -6, -4, 40, 7)
    mechas(cab, CAB, 97, comp=0.5, solto=0.02, frente=False)
    franja(cab, CAB, 5, n=11, baixo=5.0, lado=5)
    turbante(cab, 'vermelho', 'vermelho_claro')
    for k in range(9):
        bola('trc%d' % k, 3.4 - k * 0.12, (-8 - k * 0.8, 8 - k * 1.5, -8 - k * 3.6), CAB[k % 3], cab, esc=(1, 1, 0.8), seg=12)


def quilha(J):      # Quilha: mora dentro do Almirante. Casaca de oficial velha demais, dragonas soltas, chapéu de bico, luneta, pé de pau
    pel, tr, cab = humano(J, 0.92, 0.94, busto=8, cano=13, cab_y=-3)
    caixa('cs', (25, 16.6, 34), (0, 0, 24), 'casaco', tr, 6.6, dobra=0.9)
    mt = J['manto'] = vazio('manto', (0, 0, 11), pel)
    pano('aba', 13, 19.4, 46, 'casaco', mt, ach=0.78, abre=(0, 54), pregas=7, fundo=1.2, rasgo=6, semente=14)
    caixa('col', (9, 2, 28), (0, -8.4, 26), 'camisa', tr, 1.0)
    for s in (-1, 1):
        for k in range(4):
            bola('bt%d%d' % (s, k), 1.5, (6.8 * s, -9.0, 16 + k * 7), 'ouro' if (k + s) % 4 else 'ferro', tr, seg=8)
        pano('drg%d' % s, 4, 7, 6, 'ouro', tr, (14 * s, 0, 48), ach=0.8, pregas=9, fundo=0.8)
    faixa_cintura(pel, 13.4, 12, 'vermelho', 5)
    fio('medf', [(-9, -9, 42), (-9, -10, 36)], 0.8, 'vermelho', tr)
    bola('med', 2.2, (-9, -10.4, 34), 'ouro', tr, esc=(1, 0.5, 1), seg=12)
    tubo('lun', 2.8, 2.2, 13, (15, -3, 10), 'ouro', pel, rot=(r(14), r(8), 0), lados=14)
    tubo('lun2', 2.2, 2.0, 7, (14, -1.4, 16.6), 'couro', pel, rot=(r(14), r(8), 0), lados=14)
    bracos(J, 0.9, 'longa', mat='casaco', dobra_mat='ouro', mk=0.92, fechada=True)
    rosto(cab, sobr=1.2, sobr_ang=-6, boca='sorriso', nariz=1.4, idade=2, queixo=(1.0, 1.02, 0.95), cor_sobr='cabelo_claro')
    cabelao(cab, CAB, comp=24, n=15, de=74, semente=6, solto=2.8, grossura=1.7)
    mechas(cab, CAB, 13, comp=0.8, solto=0.14, frente=False)
    for s in (-1, 1):       # o chapéu de dois bicos, de lado a lado
        caixa('bic%d' % s, (22, 7, 13), (9.4 * s, -5, 15.4), 'casaco', cab, 3.0, rot=(0, r(20 * s), r(5 * s)))
        caixa('bicb%d' % s, (22, 8, 2.2), (9.8 * s, -5, 20.8), 'ouro', cab, 0.8, rot=(0, r(20 * s), r(5 * s)))
    bola('cop', 13.4, (0, 1.4, 9), 'casaco', cab, esc=(1.02, 1.02, 0.7), seg=26)
    bola('coc', 3.0, (4, -10.4, 16), 'vermelho', cab, esc=(1, 0.5, 1), seg=12)


# ---------- Os de Baixo: vestidos com o que cai do muro ----------
def balde(pai, x, y, z, mat='ferro', k=1.0):
    b = vazio('balde%d' % int(x * 9), (x, y, z), pai)
    tubo('bd', 5.4 * k, 6.8 * k, 12 * k, (0, 0, 0), mat, b, lados=18)
    anel('bd_a', 6.9 * k, 0.8, (0, 0, 0), 'ferro', b)
    fio('bd_f', [(-6.6 * k, 0, 0), (-5 * k, 0, 7 * k), (0, 0, 10 * k), (5 * k, 0, 7 * k), (6.6 * k, 0, 0)], 0.7, 'ferro', b)
    return b


def baixo_a(J):     # Lata: ombreira de lata de conserva, cortina azul de rico virou saia, balde na cabeça por cima do lenço
    pel, tr, cab = humano(J, 0.96, 0.9, busto=9, cano=11)
    saiote(J, pel, 12, 18.8, 46, 'azul', None, 9, 1.4, rasgo=7, semente=4)
    for k in range(5):      # a franja dourada da cortina, só de um lado
        caixa('fr%d' % k, (2.4, 1.2, 5), (8 + k * 2.2, -12 + k * 2.6, -22 - (k % 2) * 2), 'ouro_escuro', pel, 0.4)
    faixa_cintura(pel, 12.8, 12, 'corda', 4)
    bracos(J, 0.84, 'dobrada', mk=0.92)
    for k in range(3):
        tubo('lt%d' % k, 7.6 - k * 0.5, 7.2 - k * 0.5, 4.4, (0, 0, 5 - k * 4.4), ('ferro', 'vermelho', 'ferro')[k], J['ombro_esq'], lados=20)
    caixa('rem', (8, 1.6, 8), (-5, -8.8, 22), 'vermelho_claro', tr, 0.6, rot=(0, r(12), 0))
    pontos('rem_p', (-9, -9.8, 26.4), (-1, -9.8, 26.4), 5, 'branco_sombra', tr)
    rosto(cab, sobr=1.1, sobr_ang=6, boca='seria', nariz=1.1, queixo=(0.96, 1.0, 0.92))
    mechas(cab, CAB, 71, comp=0.9, solto=0.1, frente=False)
    franja(cab, CAB, 31, n=13, baixo=6, lado=3)
    bola('lenco', 14.8, (0, 1.4, 5.4), 'malva', cab, esc=(1.03, 1.03, 0.78), seg=26)
    anel('rodilha', 8.4, 2.6, (0, 0.6, 17.6), 'corda', cab)
    balde(cab, 0, 0.6, 31, 'ferro', 1.35)


def baixo_b(J):     # Seu Chapa: velho corcunda com uma telha de zinco amarrada nas costas (a casa dele), dois galões num pau
    pel, tr, cab = humano(J, 0.96, 0.94, cano=10, cab_y=-5)
    caixa('cs', (25, 16, 32), (0, 0, 24), 'lona', tr, 6.4, dobra=0.9)
    pano('aba', 13, 17, 24, 'lona', pel, (0, 0, 12), ach=0.78, abre=(0, 50), pregas=6, fundo=1.0, rasgo=5, semente=9)
    faixa_cintura(pel, 13.2, 12, 'corda', 4)
    for k in range(7):      # a telha ondulada
        tubo('tel%d' % k, 2.7, 2.7, 56, (-15 + k * 5, 12.6 + (k % 2) * 1.4, 50), 'ferro' if k % 3 else 'cobre', tr, lados=10)
    for s in (-1, 1):
        caixa('co%d' % s, (2.4, 19, 2.4), (9 * s, 1, 44), 'corda', tr, 0.8)
        caixa('cf%d' % s, (2.4, 1.8, 26), (9 * s, -8.8, 32), 'corda', tr, 0.6)
    bracos(J, 0.9, 'longa', mat='lona', dobra_mat='lona_clara', mk=0.98, fechada=True)
    balde(J['punho_dir'], 0, -1, -17, 'azul_claro', 1.0)
    balde(J['punho_esq'], 0, -1, -17, 'vermelho', 1.0)
    rosto(cab, sobr=1.5, sobr_ang=-10, boca='mansa', nariz=1.5, idade=2, queixo=(1.0, 1.0, 0.95), cor_sobr='cabelo_claro')
    barba(cab, 9, 1.05, CAB, n=17, semente=21, volume=8)
    mechas(cab, CAB, 83, comp=0.6, solto=0.14, frente=False)
    chapeu(cab, 'lona_clara', 'cobre', aba=17, copa=(12, 14, 7), cai=6, pregas=4, onda=2.2, ang=4)


def baixo_c(J):     # Tampa: criança com colar de tampinhas, casaca branca de adulto arrastando, uma bota de cada cor
    pel, tr, cab = humano(J, 0.74, 0.8, cano=9, bk=0.86)
    caixa('cs', (23, 15, 28), (0, 0, 20), 'branco_sombra', tr, 6, dobra=0.8)
    mt = J['manto'] = vazio('manto', (0, 0, 10), pel)
    pano('casaca', 12.6, 17.6, 36, 'branco_sombra', mt, ach=0.78, abre=(0, 50), pregas=7, fundo=1.2, rasgo=5, semente=3)
    for s in (-1, 1):
        bola('bt%d' % s, 1.5, (5.6 * s, -8.4, 18), 'ouro', tr, seg=8)
    for k in range(11):     # as tampinhas
        a = -75 + k * 15
        x, y = em_volta(11, a, 0.86)
        tubo('tp%d' % k, 2.0, 2.0, 1.2, (x, y - 1.6, 38 - 7 * math.cos(r(a))), ('vermelho', 'ouro', 'azul_claro', 'verde')[k % 4], tr, rot=(r(80), 0, r(a)), lados=12)
    bracos(J, 0.8, 'dobrada', mat='branco_sombra', dobra_mat='branco', mk=0.84)
    caixa('bv', (9.4, 17, 9), (0, -3, -5), 'vermelho', J['tornozelo_esq'], 2.6)
    rosto(cab, sobr=0.8, sobr_ang=-6, boca='sorriso', nariz=0.8, queixo=(0.98, 0.96, 0.8))
    mechas(cab, CAB, 119, comp=1.0, solto=0.3, frente=False)
    franja(cab, CAB, 13, n=13, baixo=7.4, lado=-3)
    tubo('funil', 9.6, 2.2, 13, (3, 0.6, 21), 'cobre', cab, rot=(0, r(10), 0), lados=22)
    tubo('funil_b', 2.0, 1.6, 7, (5.2, 0.6, 30), 'cobre', cab, rot=(0, r(10), 0), lados=12)


G9 = {'branco': '#ece6da', 'branco_sombra': '#cfc6b4', 'ouro': '#e8bc4a', 'ouro_claro': '#ffe492', 'ouro_escuro': '#b48a38', 'azul': '#2e4a78', 'azul_claro': '#86a8c0', 'malva': '#a07298', 'malva_escura': '#6e4a6c',
      'perola': '#f2ece2', 'vermelho': '#b23a34', 'vermelho_claro': '#cc5a4c', 'vidro': '#a4d4dc', 'fresta': '#221a18', 'luva': '#d8ccb8', 'verde': '#5e8448', 'verde_claro': '#8cb45e', 'palha': '#d8b868', 'cobre': '#b06a40',
      'lona': '#7a6a50', 'lona_clara': '#9a8a6c', 'ferro': '#6a666a', 'madeira': '#7a5a3c'}
CORES = {
    'baixo_a': {'pele': '#8e5c40', 'pele_funda': '#64402c', 'cabelo': '#2e2220', 'cabelo_claro': '#4e3c38', 'cabelo_escuro': '#1c1414', 'camisa': '#a89878', 'camisa_clara': '#c4b694', 'saia': '#2e4a78', 'calca': '#4a4038', 'bota': '#4a382a'},
    'baixo_b': {'pele': '#b48a6c', 'pele_funda': '#84604a', 'cabelo': '#a8a09a', 'cabelo_claro': '#cec8c2', 'cabelo_escuro': '#7c7670', 'camisa': '#8e8268', 'camisa_clara': '#aca084', 'calca': '#5a5046', 'bota': '#3c3028'},
    'baixo_c': {'pele': '#7a4c34', 'pele_funda': '#543222', 'iris': '#6a8a50', 'cabelo': '#6a4228', 'cabelo_claro': '#8e603e', 'cabelo_escuro': '#482a18', 'camisa': '#8a9a8c', 'camisa_clara': '#a8b6aa', 'calca': '#6a5a48', 'bota': '#3a4a5a'},
    'dourado': {'pele': '#a87854', 'pele_funda': '#785438', 'camisa': '#ece6da', 'camisa_clara': '#f6f2ea', 'calca': '#46506a', 'bota': '#e0d6c2'},
    'aurea': {'pele': '#7e4e36', 'pele_funda': '#583524', 'iris': '#d8a040', 'cabelo': '#1e1818', 'cabelo_claro': '#3a3030', 'cabelo_escuro': '#120e0e', 'camisa': '#ece6da', 'camisa_clara': '#f6f2ea', 'calca': '#dcd2be', 'bota': '#34302e'},
    'alva': {'pele': '#d8b498', 'pele_funda': '#a88468', 'iris': '#6a8a9a', 'cabelo': '#b8b4b0', 'cabelo_claro': '#dcd8d4', 'cabelo_escuro': '#8a8684', 'camisa': '#86a8c0', 'camisa_clara': '#a8c4d6', 'calca': '#6a8498', 'bota': '#4a4a52'},
    'perolino': {'pele': '#c08a68', 'pele_funda': '#8e6248', 'iris': '#5a3a24', 'cabelo': '#2c2020', 'cabelo_claro': '#4c3a38', 'cabelo_escuro': '#1a1212', 'camisa': '#a07298', 'camisa_clara': '#bc92b4', 'calca': '#6e4a6c', 'bota': '#4a3040'},
    'jacinta': {'pele': '#6e4630', 'pele_funda': '#4c2e20', 'cabelo': '#2a1e1a', 'cabelo_claro': '#463630', 'cabelo_escuro': '#181010', 'camisa': '#ece6da', 'camisa_clara': '#f6f2ea', 'calca': '#d2c8b4', 'bota': '#5a4430'},
    'nobre_a': {'pele': '#e4c4ac', 'pele_funda': '#b89478', 'iris': '#5a7a9a', 'cabelo': '#e8dcc4', 'cabelo_claro': '#f8f2e4', 'cabelo_escuro': '#c4b698', 'camisa': '#ece6da', 'camisa_clara': '#f6f2ea', 'calca': '#dcd2be', 'bota': '#e0d6c2'},
    'nobre_b': {'pele': '#caa084', 'pele_funda': '#987058', 'iris': '#4a5a6a', 'cabelo': '#c8c4be', 'cabelo_claro': '#eae6e0', 'cabelo_escuro': '#96928c', 'camisa': '#ece6da', 'camisa_clara': '#f6f2ea', 'calca': '#dcd2be', 'bota': '#2c2826'},
    'cota': {'pele': '#b07e5c', 'pele_funda': '#80563c', 'cabelo': '#5a3c28', 'cabelo_claro': '#7c5840', 'cabelo_escuro': '#3e281a', 'camisa': '#86a8c0', 'camisa_clara': '#a8c4d6', 'calca': '#46506a', 'bota': '#3a3230'},
    'marola': {'pele': '#8a5638', 'pele_funda': '#5e3824', 'cabelo': '#3a2418', 'cabelo_claro': '#5c3e2c', 'cabelo_escuro': '#26160e', 'camisa': '#c8c0ac', 'camisa_clara': '#e0dac8', 'calca': '#6c5e48', 'bota': '#3e3026'},
    'quilha': {'pele': '#bc8c70', 'pele_funda': '#8a624c', 'iris': '#6aa0a8', 'cabelo': '#d4d0ca', 'cabelo_claro': '#f2f0ec', 'cabelo_escuro': '#a4a09a', 'casaco': '#33506a', 'casaco_claro': '#4e6e88', 'camisa': '#d8ccb0', 'camisa_clara': '#ece2ca', 'calca': '#8a8272', 'bota': '#3a3028'},
}
Q, QA, QG = (240, 264, 120, 226), (200, 236, 100, 206), (220, 256, 110, 222)


def m_almofada(J, a, q):
    braco(J, 'esq', -30, -4, -80); braco(J, 'dir', -18, 10, -70)


def m_leque(J, a, q):       # o leque abana devagar
    braco(J, 'dir', -34 + 5 * math.sin(a), 8, -96); braco(J, 'esq', -8, -10, -30)


def m_bengala(J, a, q):
    braco(J, 'dir', -16, 10, -34); braco(J, 'esq', 18, -8, -60)


def m_livro(J, a, q):
    braco(J, 'esq', -28, -4, -82)


NOVOS = {
    'dourado': (dourado, jeito_calca(-1, 0.95), Q, None),
    'aurea': (aurea, jeito_calca(-2, 0.95), Q, None),
    'alva': (alva, jeito_saia(1, 0.75), QA, ANDA),
    'perolino': (perolino, jeito_saia(-3, 0.6, m_almofada), QG, ANDA),
    'jacinta': (jacinta, jeito_calca(5, 0.85), QA, ANDA),
    'nobre_a': (nobre_a, jeito_saia(-2, 0.6, m_leque), QG, ANDA),
    'nobre_b': (nobre_b, jeito_calca(1, 0.7, m_bengala), QG, ANDA),
    'cota': (cota, jeito_calca(1, 0.85, m_livro), QA, ANDA),
    'marola': (marola, jeito_calca(2, 0.95), QG, ANDA),
    'baixo_a': (baixo_a, jeito_calca(2, 0.9), (200, 264, 100, 226), ANDA),
    'baixo_b': (baixo_b, jeito_calca(14, 0.7), QG, ANDA),
    'baixo_c': (baixo_c, jeito_calca(2, 1.0), QA, ANDA),
    'quilha': (quilha, jeito_calca(7, 0.75), QG, ANDA),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G9, **v} for k, v in CORES.items()}, {})
    F.METAL.update({'cobre', 'ouro', 'ouro_claro', 'ouro_escuro', 'metal', 'ferro'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
