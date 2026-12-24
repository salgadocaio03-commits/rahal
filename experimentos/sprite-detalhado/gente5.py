"""Rahal: quem luta, com cara própria: mercenários, guardas, Correntes, bandidos, procurados, chefes e o Casco selvagem.
Estes têm todos os quadros (golpes, bloqueio, rolamento, caído). A arma é desenhada pelo jogo, por cima da mão.

    python3 experimentos/sprite-detalhado/gente5.py brasa                    # folha inteira em mvp-deserto/arte/gente/
    python3 experimentos/sprite-detalhado/gente5.py brasa --previa=/tmp/x    # só parado e um passo, para olhar
"""
import math
import os
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia, lagarto  # noqa: E402
from gente3 import faixa_cintura, na_mao  # noqa: E402
from gente4 import GERAL, CAB, CORES as CORES4, ESC, bolsa, escamado, ferida, humano, lenco_cabeca, registra, tira, turbante  # noqa: E402,F401


# ---------- peças de quem briga ----------
def ombreira(J, lado, mat='ferro', q=8.4, abas=2, espinhos=0):
    s = 1 if lado == 'dir' else -1
    om = J['ombro_' + lado]
    for k in range(abas):
        bola('ombreira_%s%d' % (lado, k), q - k * 0.7, (1.4 * s, 0, 1.6 - k * 5), mat, om, esc=(0.92, 1.12, 0.72), seg=22)
        anel('ombreira_a_%s%d' % (lado, k), q * 0.86, 0.7, (1.4 * s, 0, -1.4 - k * 5), mat + '_claro' if mat == 'ferro' else mat, om, esc=(0.94, 1.14, 1))
    for k in range(espinhos):
        cone('omb_e_%s%d' % (lado, k), 1.7, 0.2, 8, 'ferro_claro', om, (4.0 * s, -4 + k * 4.4, 6.4), (0, r(38 * s), 0), 8)


def bracadeira(J, lado, mat='couro', fiv=True, raio=5.4, z=-5, h=12):
    co = J['cotovelo_' + lado]
    tubo('brac_' + lado, raio + 0.5, raio - 0.7, h, (0, 0, z), mat, co, lados=18)
    if fiv:
        for k in (0, 1):
            anel('brac_f_%s%d' % (lado, k), raio + 0.2, 0.8, (0, 0, z - 3 - k * (h - 6)), 'couro_escuro' if mat != 'couro_escuro' else 'couro', co)


def joelheira(J, lado, mat='ferro'):
    bola('joel_' + lado, 7.2, (0, -3.4, 0), mat, J['joelho_' + lado], esc=(0.96, 0.8, 1.0))
    caixa('grev_' + lado, (11, 4.4, 17), (0, -6.6, -12), mat, J['joelho_' + lado], 1.6)
    for z in (-7, -17):
        anel('grev_t_%s%d' % (lado, z), 7.0, 0.8, (0, 0, z), 'couro_escuro', J['joelho_' + lado])


def colete_couro(tr, mat='couro', l=1.0, tiras=3, alt=33):
    caixa('colete', (26.6 * l, 17 * l, alt), (0, 0, 23), mat, tr, 7 * l, dobra=0.6)
    caixa('colete_ab', (3.4, 1.8, alt - 5), (0, -8.6 * l, 24), 'camisa', tr, 0.6)
    for k in range(tiras):
        z = 13 + k * 8.4
        caixa('col_t%d' % k, (12, 1.6, 2.2), (0, -9.4 * l, z), 'couro_escuro', tr, 0.4)
        caixa('col_f%d' % k, (3, 2, 3.2), (2.6, -9.8 * l, z), 'metal', tr, 0.4)
    for s in (-1, 1):
        pontos('col_p%d' % s, (9.6 * s, -8.9 * l, 11), (9.6 * s, -8.9 * l, 34), 6, 'costura', tr)


def peitoral(tr, mat='ferro', l=1.0, barriga=0):
    caixa('peitoral', (27 * l, 18 * l, 27), (0, 0, 29), mat, tr, 8 * l)
    caixa('peit_v', (1.4, 1.4, 22), (0, -9.6 * l, 29), mat + '_claro' if mat == 'ferro' else mat, tr, 0.5)
    for k in range(3):
        z = 14.6 - k * 5
        caixa('peit_l%d' % k, ((25 - k) * l, (17 + barriga * 1.6) * l, 5.6), (0, -barriga * 0.3, z), mat, tr, 3.6 * l)
        for s in (-1, 1):
            bola('peit_r%d%d' % (s, k), 1.0, (9.4 * l * s, (-8.4 - barriga * 1.0) * l, z), 'metal', tr, seg=8)
    for s in (-1, 1):
        caixa('peit_a%d' % s, (4, 1.8, 13), (8.4 * l * s, -8.4 * l, 42), 'couro_escuro', tr, 0.5, rot=(r(-12), 0, 0))
        for k in range(3):
            bola('peit_b%d%d' % (s, k), 1.0, (10.6 * l * s, -8.8 * l, 22 + k * 7), 'metal', tr, seg=8)


def mascara(cab, mat='lenco', baixo=9):
    """Pano no rosto, do nariz para baixo, com a ponta caída no peito."""
    bola('masc', 12.4, (0, -1.2, -6.2), mat, cab, esc=(1.07, 1.06, 0.78), seg=28)
    anel('masc_b', 12.8, 0.9, (0, -0.9, -2.6), mat + '_claro', cab, esc=(1.02, 1.02, 1))
    cone('masc_p', 7.4, 1.0, baixo + 6, mat, cab, (0, -8.4, -13), (r(184), 0, 0), 14, True)
    for k in range(3):
        caixa('masc_d%d' % k, (8 - k * 2, 1.0, 0.8), (0, -13.4 + k * 0.4, -6.4 - k * 2.6), mat + '_claro', cab, 0.3, rot=(0, r(8 - k * 7), 0))


def capuz(cab, tr, mat='capuz', claro='capuz_claro', ombros=17, aberto=False):
    bola('capuz', 15.6, (0, 6.4 if aberto else 2.4, 1.6), mat, cab, esc=(0.98, 1.04, 1.04), seg=30)
    a = anel('capuz_b', 13.4 if aberto else 12.6, 2.0, (0, -4.6 if aberto else -7.4, 1.0), claro, cab, rot=(r(80), 0, 0), esc=(0.98, 1.16, 1))
    if not aberto:
        caixa('capuz_f', (18.6, 8, 21), (0, -8.8, 0), 'pele_funda', cab, 6)      # o escuro lá dentro
    pano('capuz_o', 7.6, ombros, 15, mat, tr, (0, 0, 52), ach=0.86, pregas=7, fundo=0.9)
    pano('capuz_ob', ombros - 0.4, ombros + 0.5, 2.2, claro, tr, (0, 0, 38.6), ach=0.8, pregas=7, fundo=0.9)
    return a


def corrente(pai, pts, mat='metal', q=1.6):
    for i, ((x, y, z), (x2, y2, z2)) in enumerate(zip(pts, pts[1:])):
        n = max(1, round(math.dist((x, y, z), (x2, y2, z2)) / 3.0))
        for k in range(n):
            t = k / n
            anel('elo%d_%d' % (i, k), q, 0.62, (x + (x2 - x) * t, y + (y2 - y) * t, z + (z2 - z) * t), mat, pai, rot=(r(90 * (k % 2)), r(70), 0), esc=(1.25, 0.8, 1))


def cicatriz(cab, x=-5, z=0, ang=20, w=12):
    caixa('cic', (1.3, 1.0, w), (x, -12.3, z), 'pele_clara', cab, 0.3, rot=(0, r(ang), r(14 if x > 0 else -14)))
    for k in (-1, 0, 1):
        caixa('cic_%d' % k, (3.4, 0.8, 0.7), (x + k * 1.2, -12.6, z + k * w * 0.27), 'pele_clara', cab, 0.2, rot=(0, r(ang * 0.6), r(14 if x > 0 else -14)))


def moicano(cab, alto=11, mats=CAB):
    for k in range(11):
        a = r(-34 + k * 15)
        cone('moi%d' % k, 3.0, 0.6, alto - abs(k - 4) * 0.7, mats[k % 3], cab, (0, 1 + math.sin(a) * 15, 1 + math.cos(a) * 15), (-a, 0, 0), 7).scale = (0.8, 1.5, 1)
    bola('raspado', 13.3, (0, 2.6, 2.4), 'raspado', cab, esc=(1, 0.95, 1.06), seg=28)


# ---------- mercenários do bar ----------
def ravi(J):            # comprido, xale de listras no ombro, trança fina, brincos: o lanceiro vaidoso
    pel, tr, cab = humano(J, 1.1, 0.92, cano=19)
    caixa('col', (24, 15.6, 30), (0, 0, 24), 'couro', tr, 6, dobra=0.6)
    caixa('col_v', (7, 1.8, 27), (0, -7.6, 26), 'camisa', tr, 1.0)
    faixa_cintura(pel, 13.4, 12, 'fita', 6)
    caixa('fx_p', (5, 1.8, 24), (-9, -7.6, -3), 'fita', pel, 0.7, rot=(0, r(7), 0), dobra=0.7)
    pano('xale', 8, 18, 22, 'xale', tr, (-1.6, 0, 48), ach=0.8, abre=(-64, 96), pregas=6, fundo=1.0, bico=8)
    pano('xale_b', 16.4, 17.4, 2.6, 'ouro', tr, (-1.6, 0, 31), ach=0.8, abre=(-64, 96), pregas=6, fundo=1.0)
    bracos(J, 0.88, 'dobrada', mk=1.0, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, raio=4.8)
    rosto(cab, sobr=1.1, sobr_ang=-8, boca='mansa', nariz=1.05, queixo=(1.0, 1, 0.9))
    mechas(cab, CAB, 41, comp=1.0, solto=0.2, frente=False)
    franja(cab, CAB, 6, n=10, baixo=8, lado=5)
    for k in range(9):
        bola('tr%d' % k, 2.7 - k * 0.13, (5 + k * 0.6, 13.8 + math.sin(k) * 0.7, 1 - k * 4), CAB[k % 3], cab, seg=12)
    anel('tr_a', 2.0, 0.8, (10, 14, -34), 'ouro', cab)
    for s in (-1, 1):
        anel('brinco%d' % s, 2.4, 0.6, (13.8 * s, -0.6, -6.6), 'ouro', cab, rot=(0, r(90), 0))
    b = tubo('testeira', 13.7, 13.9, 2.8, (0, 0, 7.6), 'fita', cab, lados=30)
    b.rotation_euler = (r(8), 0, 0)
    for k in range(12):
        x, y = em_volta(11.0, -70 + k * 12.7)
        bola('cav%d' % k, 1.2, (x * 0.62, y - 1.6, -10.8 - math.cos(k) * 0.4), 'cabelo', cab, seg=8)


def brita(J):           # muralha: ombros largos, peitoral de chapa, escudo redondo no braço esquerdo, cabelo raspado dos lados
    pel, tr, cab = humano(J, 0.96, 1.28, busto=10, cano=17)
    peitoral(tr, 'ferro', 1.31)
    faixa_cintura(pel, 17.4, 11, 'couro_escuro', 6)
    for k in range(5):
        caixa('tira_s%d' % k, (6.4, 2.2, 15), ((k - 2) * 6.6, -10.6 + abs(k - 2) * 1.6, -2), 'couro', pel, 0.8, rot=(r(-6), 0, 0))
    bracos(J, 1.16, 'curta', mk=1.12, fechada=True)
    for l in ('esq', 'dir'):
        ombreira(J, l, 'ferro', 9.6)
        bracadeira(J, l, 'couro_escuro', raio=6.2)
        joelheira(J, l)
    es = vazio('escudo', (-7.6, -1.5, -11), J['cotovelo_esq'], (0, r(-90), 0))
    tubo('esc', 17.4, 18, 2.6, (0, 0, 1.2), 'madeira', es, lados=32)
    anel('esc_a', 17.6, 1.5, (0, 0, 1.6), 'ferro', es)
    for k in range(8):
        a = r(k * 45)
        bola('esc_p%d' % k, 1.3, (15 * math.cos(a), 15 * math.sin(a), 1.9), 'metal', es, seg=8)
    caixa('esc_f', (29, 4.6, 1.2), (0, 0, 1.6), 'fita', es, 0.4)
    bola('esc_u', 5.2, (0, 0, 1.4), 'ferro_claro', es, esc=(1, 1, 0.72))
    rosto(cab, sobr=1.35, sobr_ang=15, boca='seria', nariz=1.2, queixo=(1.22, 1, 0.94))
    cicatriz(cab, 5.4, 1, -14, 13)
    bola('raspado', 13.3, (0, 2.6, 2.4), 'raspado', cab, esc=(1, 0.95, 1.05), seg=28)
    mechas(cab, CAB, 8, comp=1.0, solto=0.3, voltas=(9, 5), frente=False)
    franja(cab, CAB, 4, n=9, baixo=8.2, lado=6)
    bola('coque', 5.4, (0, 13, 11), 'cabelo', cab)
    anel('coque_a', 4.0, 1.0, (0, 10.4, 9.8), 'fita', cab, rot=(r(50), 0, 0))


def pequi(J):           # Escamado miúdo de poncho verde, chapéu furado para a crista, aljava no quadril
    pel, tr, cab = escamado(J, 0.9, 0.86, k=0.9)
    mt = J['manto'] = vazio('manto', (0, 0, 46), tr)
    pano('poncho', 8, 18.6, 28, 'poncho', mt, ach=0.8, pregas=6, fundo=1.2, bico=9)
    for k, (t, m) in enumerate(((0.52, 'fita'), (0.68, 'ouro'), (0.9, 'fita'))):
        rr = 8 + 10.6 * t ** 0.85
        pano('pon_l%d' % k, rr + 0.5, rr + 1.2, 1.9, m, mt, (0, 0, -28 * t), ach=0.8, pregas=6, fundo=1.2 * t, bico=9 * t)
    al = vazio('aljava', (13.4, 5, 8), pel, (r(-14), r(16), 0))
    tubo('alj', 5.0, 4.2, 25, (0, 0, 4), 'couro', al, lados=16)
    anel('alj_a', 5.0, 1.0, (0, 0, 3), 'couro_escuro', al)
    for k in range(5):
        x, y = em_volta(2.6, k * 72)
        tubo('fle%d' % k, 0.6, 0.6, 9, (x, y, 11), 'madeira', al, lados=6)
        caixa('fle_p%d' % k, (0.8, 3.2, 5), (x, y, 11), 'pano_claro' if k % 2 else 'fita', al, 0.2)
    bracos(J, 0.78, 'curta', mk=0.9, fechada=True, garras='garra')
    bracadeira(J, 'esq', 'couro', raio=4.6)
    lagarto(J, tr, cab, foc=0.62, crista='nuca', grosso=0.84)
    ch = chapeu(cab, 'palha', 'fita', aba=21, copa=(9.6, 12.4, 8.6), cai=5, onda=1.4, z=11.4)
    for k in range(3):
        cone('pena%d' % k, 1.8, 0.3, 14 - k * 2, ('fita', 'ouro', 'pano_claro')[k], ch, (11, 3 + k * 2, 11), (r(-24 - k * 10), r(26), 0), 5).scale = (0.4, 1, 1)


# ---------- guardas ----------
def guarda_ferrugem(J):     # capacete de aba com crista de engrenagem, casaco curto cor de ferrugem, ombreira só de um lado
    pel, tr, cab = humano(J, 1.02, 1.08, cano=18)
    caixa('casaco', (28.6, 18, 35), (0, 0, 24), 'casaco', tr, 7.4, dobra=0.7)
    pano('casaco_b', 14.4, 17.4, 17, 'casaco', pel, (0, 0, 11), ach=0.76, abre=(0, 26), pregas=6, fundo=0.8)
    for s in (-1, 1):
        caixa('lapela%d' % s, (5, 1.8, 15), (4.8 * s, -9.4, 36), 'casaco_claro', tr, 0.8, rot=(0, r(-16 * s), 0))
        for k in range(3):
            bola('bot%d%d' % (s, k), 1.2, (3.8 * s, -9.6, 25 - k * 6), 'cobre', tr, seg=8)
    faixa_cintura(pel, 15.6, 11, 'couro_escuro', 5)
    caixa('fivela', (7, 2, 6), (0, -12, 9), 'cobre', pel, 0.8)
    tira(tr, 'couro_escuro', 1, 9.6)
    en = vazio('engr', (-8.6, -10.2, 33), tr, (r(90), 0, 0))          # a engrenagem da Ferrugem no peito
    tubo('engr', 3.6, 3.6, 1.4, (0, 0, 0.7), 'cobre', en, lados=16)
    for k in range(8):
        a = r(k * 45)
        caixa('engr_d%d' % k, (1.6, 1.6, 1.2), (4.0 * math.cos(a), 4.0 * math.sin(a), 0), 'cobre', en, 0.2, rot=(0, 0, a))
    bracos(J, 1.02, 'longa', mat='casaco', dobra_mat='casaco_claro', mk=1.06, fechada=True)
    ombreira(J, 'esq', 'cobre', 9.4, 3)
    bracadeira(J, 'dir', 'couro_escuro', raio=6)
    joelheira(J, 'esq', 'cobre')
    rosto(cab, sobr=1.3, sobr_ang=12, boca='seria', nariz=1.1)
    barba(cab, 3, 1.1, CAB, n=15, volume=8.4)
    bola('elmo', 14.6, (0, 0.8, 3.6), 'cobre', cab, esc=(1, 1, 0.94), seg=32)
    pano('elmo_aba', 14.2, 18.6, 3.2, 'cobre', cab, (0, 0.4, 7), ach=1.0, pregas=1, fundo=0)
    for k in range(5):
        caixa('cris%d' % k, (2.6, 5, 5.4), (0, -7 + k * 4.4, 17.6 - abs(k - 2) ** 2 * 0.7), 'ferro', cab, 0.5, rot=(r((2 - k) * 14), 0, 0))
    for k in range(9):
        x, y = em_volta(14.5, -80 + k * 20)
        bola('elmo_r%d' % k, 1.0, (x, y, 8.6), 'ferro_claro', cab, seg=8)


def guarda_pf(J):       # guarda da cidade: cota azul com a barra branca, elmo cônico com nasal, capa curta
    pel, tr, cab = humano(J, 1.04, 1.04, cano=16)
    pano('tab', 13.6, 17, 33, 'tabardo', pel, (0, 0, 13), ach=0.72, abre=(90, 24), pregas=5, fundo=0.8)
    pano('tab_b', 16.6, 17.4, 3, 'pano_claro', pel, (0, 0, -16), ach=0.72, abre=(90, 24), pregas=5, fundo=0.8)
    caixa('tab_p', (22, 17.6, 32), (0, 0, 25), 'tabardo', tr, 5, dobra=0.4)
    caixa('sol', (9, 1.4, 9), (0, -9.2, 29), 'pano_claro', tr, 4.4)
    bola('sol_c', 2.6, (0, -9.8, 29), 'ouro', tr, esc=(1, 0.4, 1))
    faixa_cintura(pel, 14.6, 12, 'couro_escuro', 4.6)
    mt = J['manto'] = vazio('manto', (0, 7, 45), tr)
    pano('capa', 12, 19, 47, 'capa', mt, (0, -3, 0), ach=0.72, abre=(0, 118), pregas=6, fundo=1.2)
    bracos(J, 0.98, 'longa', mat='malha', dobra_mat='ferro_claro', mk=1.02, fechada=True)
    for l in ('esq', 'dir'):
        ombreira(J, l, 'ferro', 8.4, 1)
        bracadeira(J, l, 'ferro', fiv=False, raio=5.6)
        joelheira(J, l)
    rosto(cab, sobr=1.2, sobr_ang=10, boca='seria', nariz=1.0)
    bola('malha_c', 14.0, (0, 4.6, -2), 'malha', cab, esc=(1.04, 0.98, 1.12), seg=30)
    pano('malha_o', 11, 15.6, 12, 'malha', tr, (0, 0, 51), ach=0.82, pregas=8, fundo=0.6)
    bola('elmo', 14.6, (0, 0.6, 8.4), 'ferro', cab, esc=(1.02, 1.02, 0.72), seg=32)
    cone('elmo_p', 9.6, 0.8, 13, 'ferro', cab, (0, 0.6, 21), (0, 0, 0), 26, True)
    anel('elmo_a', 14.9, 1.3, (0, 0.6, 7.6), 'ferro_claro', cab)
    caixa('nasal', (2.2, 1.6, 9), (0, -14.2, 3.4), 'ferro_claro', cab, 0.6)


def escolta(J):         # escolta da Guilda: azul, turbante com protetor de nuca, faixa amarela, mochila leve de estrada
    pel, tr, cab = humano(J, 1.0, 1.0, cano=19)
    colete_couro(tr, 'couro', 1.02, 2)
    faixa_cintura(pel, 14.6, 12, 'fita', 6)
    caixa('fx_p', (5, 1.8, 19), (8, -8.6, -1), 'fita', pel, 0.7, rot=(0, r(-6), 0), dobra=0.7)
    tira(tr, 'fita', -1, 9.8, 5)
    tubo('rolo', 5.4, 5.4, 27, (13.5, 12.6, 14), 'lona', tr, rot=(0, r(90), 0), lados=18, dobra=0.5)
    for x in (-8, 8):
        anel('rolo_a%d' % x, 5.7, 0.9, (x, 12.6, 14), 'corda', tr, rot=(0, r(90), 0))
    bolsa(pel, -14.4, k=0.9)
    bracos(J, 0.98, 'longa', mk=1.02, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, raio=5.8)
    joelheira(J, 'dir', 'couro')
    rosto(cab, sobr=1.2, sobr_ang=8, boca='seria', nariz=1.1)
    turbante(cab, 'camisa', 'camisa_clara')
    pano('nuca', 13.6, 16, 20, 'camisa', cab, (0, 1, 4), ach=0.95, abre=(0, 70), pregas=6, fundo=0.8)
    bola('emblema', 2.4, (0, -14.4, 11.6), 'ouro', cab, esc=(1.2, 0.5, 1.2))


# ---------- as Correntes ----------
def corrente_a(J):      # o capanga: capuz preto, máscara de ferro sem boca, corrente no peito
    pel, tr, cab = humano(J, 1.02, 1.08, cano=17, com_gola=False)
    colete_couro(tr, 'couro_escuro', 1.06, 0)
    corrente(tr, [(-13, -7, 42), (-6, -10.6, 32), (3, -10.8, 21), (11, -8, 11)], q=2.2)
    faixa_cintura(pel, 15, 11, 'couro_escuro', 5)
    corrente(pel, [(-12, -8, 7), (-5, -11.8, 1), (4, -11.8, 1), (11, -8.4, 7)])
    for k in range(3):
        anel('chaves%d' % k, 1.8, 0.6, (13 + k * 0.6, -6 + k, 1 - k * 2.4), 'cobre', pel, rot=(r(80), r(k * 30), 0))
    bracos(J, 1.04, 'dobrada', mk=1.06, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, 'ferro', fiv=False, raio=5.6)
    ombreira(J, 'dir', 'ferro', 8.8, 2, 3)
    rosto(cab, sobr=1.3, sobr_ang=14)
    capuz(cab, tr)
    bola('mask', 11.6, (0, -3.6, -1.0), 'ferro', cab, esc=(0.98, 1.04, 1.12), seg=28)
    for s in (-1, 1):
        caixa('mask_o%d' % s, (5.4, 2, 2.2), (4.4 * s, -14.4, 1.2), 'olho', cab, 0.5, rot=(0, r(-10 * s), r(16 * s)))
        for k in range(2):
            bola('mask_r%d%d' % (s, k), 0.9, (8.2 * s, -11.4, -4 - k * 4), 'ferro_claro', cab, seg=8)
    caixa('mask_v', (1.4, 1.6, 17), (0, -15.4, -3), 'ferro_claro', cab, 0.5)


def corrente_b(J):      # o outro: gorro de couro, barba curta, avental de carcereiro, argola de chaves, corrente enrolada no braço
    pel, tr, cab = humano(J, 0.95, 1.22, barriga=13, cano=15, cadarco=False)
    av = J['avental'] = vazio('avental', (0, -13.6, 9), pel)
    caixa('av_p', (25, 3, 31), (0, -13.4, 19), 'couro_escuro', tr, 1.4, rot=(r(-5), 0, 0), dobra=0.4)
    for s in (-1, 1):
        caixa('av_al%d' % s, (3, 1.8, 17), (8.6 * s, -9.6, 38), 'couro', tr, 0.5, rot=(r(-20), r(6 * s), 0))
    caixa('av_bols', (13, 1.6, 9), (0, -15.4, 13), 'couro', tr, 0.8)
    caixa('av_s', (27, 2.6, 34), (0, -1.6, -12), 'couro_escuro', av, 1.2, dobra=0.7)
    faixa_cintura(pel, 17.6, 11, 'couro', 5)
    anel('chav', 5.4, 0.9, (14.6, -9, 0), 'metal', pel, rot=(r(90), 0, r(30)))
    for k in range(4):
        caixa('chave%d' % k, (1.4, 1, 6.4), (11.6 + k * 2, -10.4, -7), 'cobre' if k % 2 else 'metal', pel, 0.3, rot=(0, r(-16 + k * 11), 0))
    bracos(J, 1.14, 'curta', mk=1.12, fechada=True)
    for k in range(6):
        anel('enr%d' % k, 5.9 - k * 0.24, 1.1, (0, 0, -3 - k * 2.5), 'metal', J['cotovelo_esq'], rot=(r(14 * (-1) ** k), r(8), 0))
    rosto(cab, sobr=1.6, sobr_ang=16, boca='seria', nariz=1.4, queixo=(1.28, 1, 0.95))
    barba(cab, 4, 1.24, CAB, n=17, volume=9.2, bigode=False)
    bola('gorro', 14.2, (0, 1.2, 3.4), 'capuz', cab, esc=(1, 1, 0.96), seg=30)
    anel('gorro_b', 14.0, 1.4, (0, 0.2, 6.4), 'capuz_claro', cab, rot=(r(7), 0, 0))
    for s in (-1, 1):
        caixa('gorro_o%d' % s, (2.4, 8, 12), (13.2 * s, 0.8, -2), 'capuz', cab, 1.0)


def raspador(J):        # quem raspa o sal: panos claros da cabeça aos pés, óculos de fenda, sal grudado
    pel, tr, cab = humano(J, 1.0, 1.0, cano=18)
    pano('tun', 13.6, 17, 26, 'camisa', pel, (0, 0, 13), ach=0.74, pregas=8, fundo=1.0, rasgo=5, semente=4)
    colete_couro(tr, 'couro', 1.02, 1)
    faixa_cintura(pel, 14.8, 12, 'corda', 4)
    for lado, s in LADOS:
        for k in range(4):
            anel('per_%s%d' % (lado, k), 6.7, 1.2, (0, 0, -5 - k * 3.2), 'bandagem', J['joelho_' + lado], rot=(r(6 * (-1) ** k), 0, 0))
    bracos(J, 0.96, 'longa', mk=1.04, fechada=True)
    for l in ('esq', 'dir'):
        for k in range(4):
            anel('fx_%s%d' % (l, k), 5.6, 1.1, (0, 0, -7 - k * 3), 'bandagem', J['cotovelo_' + l], rot=(r(8 * (-1) ** k), 0, 0))
    rosto(cab, sobr=1.2)
    lenco_cabeca(cab, 'lenco')
    mascara(cab, 'lenco', 8)
    pano('nuca', 13.4, 16.4, 21, 'lenco', cab, (0, 1, 3), ach=0.95, abre=(0, 66), pregas=6, fundo=0.8)
    caixa('ocl', (22, 3, 5.2), (0, -12.4, 0.8), 'madeira', cab, 1.6)
    caixa('ocl_f', (17, 1.4, 1.1), (0, -14.2, 0.8), 'olho', cab, 0.3)
    for k in range(10):
        a = k * 137
        x, y = em_volta(14, a % 160 - 80, 0.75)
        bola('sal%d' % k, 1.3, (x, y - 1.4, 10 + (k * 17) % 30), 'sal', tr, esc=(1.2, 0.5, 0.9), seg=8)


# ---------- o bando ----------
def bandido1(J):        # jaqueta com gola de pelo, lenço vermelho no rosto, cabelo espetado
    pel, tr, cab = humano(J, 1.0, 1.0, cano=15)
    caixa('jaq', (28, 17.4, 33), (0, 0, 24.5), 'casaco', tr, 7, dobra=0.9)
    caixa('jaq_v', (8, 1.8, 30), (0, -8.2, 25), 'camisa', tr, 1.0)
    for k in range(14):
        x, y = em_volta(10.6, 16 + k * 25.2, 0.86)
        bola('pelo%d' % k, 4.0, (x, y, 45.6 - 2.4 * math.cos(r(16 + k * 25.2))), 'pelo' if k % 2 else 'pelo_claro', tr, esc=(1, 1, 0.8), seg=10)
    tira(tr, 'couro_escuro', 1, 9.4)
    faixa_cintura(pel, 14.4, 11, 'couro_escuro', 5)
    caixa('rem', (7, 1.6, 8), (0, -7, -14), 'remendo', J['coxa_dir'], 0.6, rot=(0, r(10), 0))
    bracos(J, 1.0, 'longa', mat='casaco', dobra_mat='pelo', mk=1.0, fechada=True)
    ombreira(J, 'dir', 'ferro', 8.8, 1, 3)
    rosto(cab, sobr=1.35, sobr_ang=18)
    mascara(cab)
    mechas(cab, CAB, 51, comp=1.35, solto=0.7)
    franja(cab, CAB, 9, baixo=5.6, lado=4)


def bandido2(J):        # sem camisa por baixo do colete, moicano, pintura de guerra, ombro com pneu
    pel, tr, cab = humano(J, 1.03, 1.12, camisa='pele', com_gola=False, cano=18, cadarco=False)
    for s in (-1, 1):
        caixa('col%d' % s, (9.6, 18.4, 32), (9.8 * s, 0, 24), 'couro', tr, 4, dobra=0.6)
        bola('peito%d' % s, 5.6, (5 * s, -6.2, 35), 'pele', tr, esc=(1.1, 0.5, 0.8))
        for k in range(3):
            bola('tac%d%d' % (s, k), 1.2, (7.6 * s, -9.6, 14 + k * 8), 'metal', tr, seg=8)
    caixa('col_c', (24, 3, 32), (0, 8, 24), 'couro', tr, 1.4)
    faixa_cintura(pel, 15.4, 12, 'couro_escuro', 6)
    bola('caveira', 3.6, (0, -13, 9), 'osso', pel, esc=(1, 0.7, 1.05))
    for s in (-1, 1):
        bola('cav_o%d' % s, 0.9, (1.3 * s, -15.4, 9.2), 'olho', pel, seg=8)
    pano('saiote', 14.6, 17, 14, 'couro_escuro', pel, (0, 0, 8), ach=0.76, pregas=9, fundo=1.0, rasgo=5, semente=7)
    bracos(J, 1.12, 'nada', mat='pele', mk=1.06, fechada=True)
    for k in range(3):
        anel('pneu%d' % k, 8.0 - k * 0.3, 2.3, (0.6, 0, 1 - k * 3.6), 'borracha', J['ombro_dir'], rot=(0, r(12), 0))
    bracadeira(J, 'esq', 'couro_escuro', raio=5.9)
    for k in range(4):
        x, y = em_volta(6, k * 90 + 45)
        cone('br_e%d' % k, 1.1, 0.2, 5, 'ferro_claro', J['cotovelo_esq'], (x * 1.3, y * 1.3, -10), (r(90) if abs(y) > abs(x) and y < 0 else 0, r(90 if x > 0 else -90), 0), 7)
    rosto(cab, sobr=1.4, sobr_ang=20, boca='seria', nariz=1.15, cor_sobr='cabelo_escuro')
    moicano(cab)
    for s in (-1, 1):
        for k in range(3):
            caixa('pint_%d%d' % (s, k), (1.5, 1.2, 7.4 - k * 1.4), ((3.6 + k * 2.5) * s, -12.2 + k * 1.1, -5 + k * 0.4), 'fita', cab, 0.3, rot=(0, 0, r((12 + k * 14) * s)))
        anel('arg%d' % s, 1.8, 0.6, (13.8 * s, -0.8, -6), 'metal', cab, rot=(0, r(90), 0))


def bandido3(J):        # o que se esconde: manto em trapos com capuz, bandagem na cara, um olho só aparecendo
    pel, tr, cab = humano(J, 0.98, 0.94, cano=13)
    mt = J['manto'] = vazio('manto', (0, 0, 46), tr)
    pano('trapo', 11, 21, 48, 'capuz', mt, ach=0.78, abre=(0, 40), pregas=8, fundo=1.3, rasgo=9, semente=12)
    colete_couro(tr, 'couro', 0.96, 2)
    tira(tr, 'couro_escuro', -1, 9.6)
    for k in range(3):
        caixa('faca%d' % k, (1.8, 1.4, 9), (-5 + k * 4.6, -11.4, 21 + k * 6), 'metal', tr, 0.3, rot=(0, r(20), 0))
        caixa('faca_c%d' % k, (2.4, 1.8, 4.4), (-3.4 + k * 4.6, -11.6, 26.4 + k * 6), 'madeira', tr, 0.4, rot=(0, r(20), 0))
    faixa_cintura(pel, 13.6, 11, 'couro_escuro', 4.6)
    ferida(J['joelho_esq'], 0, 0, -6, raio=7)
    bracos(J, 0.92, 'longa', mk=0.98, fechada=True)
    bracadeira(J, 'esq', raio=5.4)
    capuz(cab, tr, ombros=18.6, aberto=True)
    rosto(cab, sobr=1.2, sobr_ang=16)
    for k in range(4):
        b = tubo('bx%d' % k, 12.7, 12.7, 3.8, (0, -0.4, -4.4 - k * 2.9), 'bandagem', cab, lados=28)
        b.scale, b.rotation_euler = (1, 0.98, 1), (r(5 * (-1) ** k), r(5 * (-1) ** k), 0)
    b = tubo('bx_o', 13.0, 13.0, 4.6, (0, -0.4, 5.4), 'bandagem', cab, lados=28)
    b.rotation_euler = (0, r(-24), 0)
    caixa('bx_s', (4, 1, 3), (5.4, -12.9, 1.6), 'sangue', cab, 0.8)


def dente(J):           # Dente-de-Ferro: careca gigante, queixada de ferro, colar de dentes, peles nos ombros
    pel, tr, cab = humano(J, 1.08, 1.32, barriga=11, camisa='pele', com_gola=False, cano=20, cadarco=False)
    for k in range(18):
        x, y = em_volta(17.5, k * 20, 0.78)
        bola('pele%d' % k, 6.0, (x, y, 43 - 4 * math.cos(r(k * 20)) + (k % 2) * 2), ('pelo', 'pelo_claro', 'pelo_escuro')[k % 3], tr, esc=(1, 1, 1.15), seg=10)
    tira(tr, 'couro_escuro', 1, 13.4, 5)
    for k in range(9):
        a = -56 + k * 14
        x, y = em_volta(13.8, a, 0.92)
        cone('col_d%d' % k, 1.5, 0.2, 5.6, 'osso', tr, (x, y - 1.4, 35.6 - 7 * math.cos(r(a * 1.3))), (r(180), 0, 0), 8, True)
    faixa_cintura(pel, 18.4, 11, 'couro_escuro', 7)
    pano('saiote', 17, 20, 22, 'calca', pel, (0, 0, 8), ach=0.78, pregas=8, fundo=1.2, rasgo=7, semente=3)
    bracos(J, 1.26, 'nada', mat='pele', mk=1.2, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, 'ferro', fiv=False, raio=6.9)
    rosto(cab, sobr=1.7, sobr_ang=18, boca='seria', nariz=1.4, queixo=(1.34, 1.05, 1.0), cor_sobr='cabelo_escuro')
    cicatriz(cab, -6, 5, 16, 14)
    bola('queixada', 10.4, (0, -4.0, -9.4), 'ferro', cab, esc=(1.24, 1.08, 0.72), seg=26)
    for k in range(7):
        x, y = em_volta(12.4, -54 + k * 18, 1.12)
        cone('dente%d' % k, 1.5, 0.3, 4.6, 'ferro_claro', cab, (x, y + 0.6, -4.2), (0, 0, 0), 7, True)
    for s in (-1, 1):
        caixa('q_h%d' % s, (2, 3.4, 12), (13 * s, -1.6, -2.4), 'ferro', cab, 0.7)
        bola('q_r%d' % s, 1.5, (14 * s, -1.6, 2), 'ferro_claro', cab, seg=8)


def brasa(J):           # o chefe: cabelo e barba de fogo, peitoral queimado com brasa nas frestas, capa chamuscada
    pel, tr, cab = humano(J, 1.1, 1.26, cano=20, com_gola=False)
    peitoral(tr, 'ferro', 1.3)
    for k, (x, z, a, w) in enumerate(((-7, 34, 30, 10), (-3, 27, -24, 9), (6, 24, 38, 11), (8, 36, -36, 8), (2, 17, 12, 8))):
        caixa('racha%d' % k, (w, 1.4, 1.5), (x, -10.9, z), 'chama', tr, 0.4, rot=(0, r(a), 0))
        caixa('racha_c%d' % k, (w * 0.5, 1.6, 0.7), (x, -11.1, z), 'chama_clara', tr, 0.2, rot=(0, r(a), 0))
    mt = J['manto'] = vazio('manto', (0, 6, 46), tr)
    pano('capa', 14, 24, 72, 'capa', mt, (0, -3, 0), ach=0.72, abre=(0, 108), pregas=8, fundo=1.6, rasgo=11, semente=8)
    pano('capa_q', 22.4, 24.6, 9, 'fuligem', mt, (0, -3, -58), ach=0.72, abre=(0, 108), pregas=8, fundo=1.6, rasgo=8, semente=8)
    faixa_cintura(pel, 17.4, 11, 'couro_escuro', 7)
    bola('fiv', 4.4, (0, -14, 8), 'cobre', pel, esc=(1.1, 0.5, 1))
    pano('saiote', 16, 19, 20, 'couro_escuro', pel, (0, 0, 8), ach=0.76, pregas=8, fundo=1.0, rasgo=5, semente=2)
    bracos(J, 1.18, 'nada', mat='pele', mk=1.16, fechada=True)
    for lado, s in LADOS:
        ombreira(J, lado, 'ferro', 11, 2, 3)
        bracadeira(J, lado, 'ferro', fiv=False, raio=6.8, h=14)
        joelheira(J, lado)
        for k in range(3):
            bola('queim_%s%d' % (lado, k), 2.2, (4.6 * s, -3.4 + k * 2, -8 - k * 5), 'pele_rosada', J['ombro_' + lado], esc=(0.6, 1.2, 1.0), seg=10)
    rosto(cab, sobr=1.8, sobr_ang=22, boca='seria', nariz=1.25, queixo=(1.26, 1.02, 0.95))
    caixa('queimado', (7, 1.4, 13), (8.4, -9.6, 0), 'pele_rosada', cab, 1.8, rot=(0, r(-8), r(36)))
    barba(cab, 14, 1.24, CAB, n=23, volume=9.6)
    mechas(cab, CAB, 61, comp=1.5, solto=0.8, frente=False)
    for k in range(26):                                            # a labareda: mechas que afinam na ponta
        a, b = r(-64 + (k * 47) % 129), r(-30 + (k * 31) % 66)
        c = cone('fogo%d' % k, 3.4, 0.2, 17 + (k % 4) * 2.4, CAB[k % 3], cab, (math.sin(a) * 11, math.sin(b) * 12 + 1.5, 10.5 + math.cos(a) * 6), (-b - r(12), a * 0.62 + r((k % 3 - 1) * 6), 0), 8, True)
        c.scale = (0.8, 0.8, 1)


def capataz(J):         # O Capataz: elmo de sino com viseira, brigantina preta, chicote enrolado, apito, correntes nos ombros
    pel, tr, cab = humano(J, 1.08, 1.38, barriga=14, cano=20, com_gola=False)
    caixa('brig', (36, 23, 35), (0, 0, 24), 'couro_escuro', tr, 9, dobra=0.3)
    bola('brig_b', 15, (0, -3.4, 13.4), 'couro_escuro', tr, esc=(1.16, 0.86, 0.84))
    for i in range(5):
        for j in range(4):
            x, y = em_volta(18.2 + (1.6 if j < 2 else 0), (i - 2) * 24, 0.72)
            bola('reb%d%d' % (i, j), 1.4, (x, y - (3.0 if j < 2 else 0.4), 9 + j * 9), 'cobre', tr, seg=8)
    faixa_cintura(pel, 20.4, 11, 'couro', 8)
    caixa('fiv', (10, 2.4, 9), (0, -17.6, 8), 'cobre', pel, 1.4)
    caixa('fiv2', (5, 1.4, 4), (0, -19, 8), 'couro_escuro', pel, 0.8)
    for k in range(4):
        anel('chic%d' % k, 7.4 - k * 0.8, 1.2, (20 + k * 0.5, -3, 0), 'couro', pel, rot=(r(6 * k), r(84), 0), esc=(1.3, 1, 1))
    mt = J['manto'] = vazio('manto', (0, 0, 10), pel)
    pano('fralda', 18.4, 23, 34, 'casaco', mt, ach=0.78, abre=(0, 36), pregas=8, fundo=1.2)
    bracos(J, 1.3, 'longa', mat='casaco', dobra_mat='cobre', mk=1.2, fechada=True)
    for lado, s in LADOS:
        ombreira(J, lado, 'ferro', 12, 3)
        corrente(tr, [(20 * s, -6, 44), (12 * s, -13.8, 33), (3 * s, -14.6, 29)], q=2.4)
        joelheira(J, lado)
    tubo('apito', 1.8, 1.8, 7, (0, -16.6, 29), 'ouro', tr, lados=12)
    rosto(cab, sobr=1.5)
    bola('elmo', 15.6, (0, 0.4, 3), 'ferro', cab, esc=(1, 1, 1.02), seg=32)
    tubo('elmo_c', 15.6, 16.6, 19, (0, 0.2, 3), 'ferro', cab, lados=32)
    anel('elmo_b', 16.8, 1.5, (0, 0.2, -15.6), 'cobre', cab)
    anel('elmo_m', 16.0, 1.2, (0, 0.2, 3.4), 'cobre', cab)
    caixa('visor', (22, 4, 3.0), (0, -14.8, -0.6), 'olho', cab, 0.8)
    for s in (-1, 1):
        bola('visor_o%d' % s, 1.2, (4.4 * s, -16.9, -0.6), 'chama', cab, esc=(1.5, 0.6, 0.8), seg=10)
        for k in range(4):
            caixa('resp%d%d' % (s, k), (1.4, 2, 6), ((3 + k * 2.6) * s, -15.6 + k * 0.9, -9), 'olho', cab, 0.4)
    tubo('elmo_t', 3.0, 4.6, 6, (0, 0.4, 22.4), 'cobre', cab, lados=16)
    for k in range(7):
        fio('crina%d' % k, [(0, 0, 21), (0, 7 + k, 24 - k * 0.4), ((k - 3) * 1.7, 17 + (k % 3), 10 - k), ((k - 3) * 2.4, 19, -6 - (k % 3) * 3)], 1.7, 'fita' if k % 2 else 'fita_clara', cab)


# ---------- procurados ----------
def cao_velho(J):       # arqueiro velho: pele de hiena com a cabeça de capuz, barba branca, colar de corda
    pel, tr, cab = humano(J, 0.98, 0.9, cab_y=-2.4, cano=16)
    mt = J['manto'] = vazio('manto', (0, 4, 47), tr)
    pano('pele_m', 11, 20, 52, 'pelo', mt, (0, -2, 0), ach=0.76, abre=(0, 96), pregas=7, fundo=1.5, rasgo=8, semente=6)
    for k in range(16):
        a = 100 + (k * 71 + k * k * 13) % 160
        x, y = em_volta(17, a, 0.76)
        bola('pinta%d' % k, 2.0, (x, y + 0.8, -10 - (k * 11) % 36), 'pelo_escuro', mt, esc=(1, 0.6, 1.2), seg=8)
    colete_couro(tr, 'couro', 0.94, 3)
    faixa_cintura(pel, 13.4, 11, 'corda', 4)
    bracos(J, 0.86, 'longa', mk=0.98, fechada=True)
    bracadeira(J, 'esq', raio=5.2)
    rosto(cab, sobr=1.6, sobr_ang=10, boca='seria', nariz=1.35, idade=1)
    barba(cab, 11, 1.08, CAB, n=19, volume=8.4)
    bola('hiena', 15, (0, 2.4, 5), 'pelo', cab, esc=(1.0, 1.06, 0.92), seg=30)
    bola('hi_f', 6.4, (0, -13, 12.4), 'pelo_claro', cab, esc=(0.9, 1.5, 0.7))
    bola('hi_n', 2.2, (0, -22, 13.2), 'olho', cab, esc=(1.1, 0.8, 0.8))
    for s in (-1, 1):
        cone('hi_o%d' % s, 4.4, 1.8, 9, 'pelo_escuro', cab, (9 * s, 3, 19), (r(-10), r(26 * s), 0), 12, True)
        bola('hi_ol%d' % s, 1.5, (5.2 * s, -10.4, 16.8), 'olho', cab, seg=10)
        for k in range(3):
            cone('hi_d%d%d' % (s, k), 1.1, 0.2, 4, 'osso', cab, ((2.4 + k * 1.5) * s, -17 + k * 3.4, 7.4), (r(180), 0, 0), 7, True)
        caixa('hi_p%d' % s, (5, 6, 18), (13.4 * s, 0.8, -4), 'pelo', cab, 2.2, dobra=0.6)


def mao_torta(J):       # canhoto de gancho: a mão esquerda é um gancho, tapa-olho, faixa listrada, sorriso torto
    pel, tr, cab = humano(J, 0.99, 0.95, cano=12, cadarco=False)
    for k in range(5):
        caixa('list%d' % k, (25, 16.2, 2.6), (0, 0, 11 + k * 6.6), 'fita', tr, 5.6)
    for s in (-1, 1):
        caixa('col%d' % s, (7.4, 17.4, 31), (9.8 * s, 0, 25), 'couro_escuro', tr, 3.4, dobra=0.7)
    faixa_cintura(pel, 14, 12, 'ouro', 7)
    caixa('fx_p', (5, 1.8, 21), (-9, -8, -3), 'ouro', pel, 0.7, rot=(0, r(6), 0), dobra=0.7)
    bracos(J, 0.94, 'dobrada', mk=1.0, fechada=True)
    co, pu = J['cotovelo_esq'], J['punho_esq']
    tubo('gan_c', 6.0, 5.4, 12, (0, 0, -11), 'couro', co, lados=18)
    anel('gan_a', 5.8, 1.0, (0, 0, -12), 'metal', co)
    tubo('gan_b', 5.6, 4.8, 9, (0, 0, 1), 'ferro', pu, lados=18)
    fio('gancho', [(0, 0, -6), (0, 0.6, -13), (0, -2.4, -18), (0, -7.4, -18), (0, -9.4, -13.6), (0, -8.4, -11)], 1.7, 'ferro_claro', pu)
    rosto(cab, sobr=1.2, sobr_ang=14, boca='sorriso', nariz=1.3, queixo=(0.96, 1, 0.9))
    caixa('dente_o', (1.6, 1, 1.7), (1.6, -13.2, -7.3), 'ouro', cab, 0.2)
    caixa('tapa', (6.4, 1.4, 5.6), (-4.8, -12.7, 0.6), 'couro_escuro', cab, 1.6, rot=(0, 0, r(-14)))
    fio('tapa_f', [(-13, -2, 4), (-5, -13.2, 3.4), (4, -13.4, 7.6), (12.6, -4, 10)], 0.7, 'couro_escuro', cab)
    mechas(cab, CAB, 71, comp=1.1, solto=0.4, frente=False)
    lenco_cabeca(cab)
    for k in range(3):
        fio('cav%d' % k, [((k - 1) * 1.6, -13, -13), ((k - 1) * 1.2, -14.4, -18), ((k - 1) * 0.5, -13.6, -22)], 1.2, CAB[k], cab)


def viuva(J):           # Viúva do Sal: véu preto rendado, sobretudo longo, cabelo branco, cristal de sal no peito
    pel, tr, cab = humano(J, 1.06, 0.88, busto=8.8, cano=22)
    mt = J['manto'] = vazio('manto', (0, 0, 13), pel)
    pano('sobre', 11.4, 20, 60, 'casaco', mt, ach=0.76, abre=(0, 20), pregas=9, fundo=1.4)
    pano('sobre_b', 19.4, 20.6, 4, 'sal', mt, (0, 0, -54), ach=0.76, abre=(0, 20), pregas=9, fundo=1.4)
    caixa('sob_p', (23.4, 15.2, 34), (0, 0, 25), 'casaco', tr, 6.4, dobra=0.5)
    bola('sob_u', 8.9, (0, -5.0, 30), 'casaco', tr, esc=(1.24, 0.72, 0.7))
    for k in range(5):
        bola('bot%d' % k, 1.2, (0, -8.8 - (3 if k in (2, 3) else 0), 11 + k * 6), 'sal', tr, seg=8)
    cone('cristal', 2.4, 0.6, 7, 'cristal', tr, (0, -12.4, 41), (r(180), 0, 0), 6)
    fio('cordao', [(-6, -6, 49), (0, -11.6, 41), (6, -6, 49)], 0.6, 'metal', tr)
    faixa_cintura(pel, 12, 12, 'couro_escuro', 6)
    bracos(J, 0.82, 'longa', mat='casaco', dobra_mat='sal', mk=0.9, fechada=True)
    rosto(cab, sobr=1.0, sobr_ang=12, boca='seria', nariz=0.9, queixo=(0.96, 0.95, 0.84), cor_sobr='cabelo_escuro')
    cabelao(cab, CAB, 34, n=20, de=56, semente=9)
    mechas(cab, CAB, 13, comp=1.0, solto=0.2, frente=False)
    franja(cab, CAB, 5, n=10, baixo=8, lado=-6)
    ch = chapeu(cab, 'chapeu', 'sal', aba=23, copa=(10.8, 13.4, 8), cai=2.4, onda=0.8, z=12.6)
    pano('veu', 16, 18.6, 17, 'veu', ch, (0, 0, 1), ach=0.95, abre=(0, 52), pregas=9, fundo=0.7)
    for s in (-1, 1):
        for k in range(5):
            bola('ch_f%d%d' % (s, k), 1.8, (13 * s + math.cos(r(k * 72)) * 2.4, -5 + math.sin(r(k * 72)) * 2.4, 5), 'sal', ch, seg=8)


def ilario(J):          # Gordo Ilário: barriga de fora, panela de peitoral, coxa de carne no cinto, elmo pequeno, bochecha
    pel, tr, cab = humano(J, 0.84, 1.5, barriga=22, cano=13, camisa='pele', com_gola=False, cadarco=False)
    bola('umbigo', 1.6, (0, -21.4, 9), 'pele_funda', tr, esc=(1, 0.5, 1.2))
    tubo('panela', 13.4, 12.2, 3.4, (0, -15.6, 31), 'ferro', tr, rot=(r(84), 0, 0), lados=28)
    anel('panela_b', 13.2, 1.2, (0, -16.6, 31), 'ferro_claro', tr, rot=(r(84), 0, 0))
    bola('panela_a', 3.0, (5, -19.4, 34), 'fuligem', tr, esc=(1.2, 0.3, 0.9))
    for s in (-1, 1):
        caixa('pan_t%d' % s, (4, 2, 18), (11 * s, -12, 43), 'couro_escuro', tr, 0.6, rot=(r(-22), r(-24 * s), 0))
        caixa('pan_c%d' % s, (4, 2, 40), (4 * s, 13, 28), 'couro_escuro', tr, 0.6, rot=(0, r(22 * s), 0))
    faixa_cintura(pel, 22, 9, 'corda', 5)
    cx = vazio('coxa_f', (21, -9, 2), pel, (0, r(-10), 0))
    bola('coxa_c', 6.4, (0, 0, 0), 'carne', cx, esc=(0.9, 0.9, 1.3))
    tubo('coxa_o', 1.4, 1.4, 9, (0, 0, -6), 'osso', cx, lados=10)
    bola('coxa_o2', 2.2, (0, 0, -15), 'osso', cx, esc=(1.3, 0.9, 0.8))
    for k in range(3):
        fio('ling%d' % k, [(-21, -8 + k * 3, 5), (-22.5, -8 + k * 3, -3), (-20.5, -8 + k * 3, -9)], 1.8, 'carne', pel)
    bracos(J, 1.34, 'nada', mat='pele', mk=1.16, fechada=True)
    for l in ('esq', 'dir'):
        ombreira(J, l, 'ferro', 9.6, 1)
        bracadeira(J, l, 'couro', raio=7.2)
    rosto(cab, sobr=1.4, sobr_ang=10, boca='sorriso', nariz=1.4, queixo=(1.5, 1.1, 1.0))
    for s in (-1, 1):
        bola('boch%d' % s, 4.6, (7.4 * s, -7.8, -5), 'pele_rosada', cab, esc=(1, 0.75, 0.85))
    bola('papo', 9.6, (0, -3.4, -14), 'pele', cab, esc=(1.35, 1, 0.55))
    franja(cab, CAB, 3, n=9, baixo=7.6, lado=0)
    bola('elmo', 11.6, (0, 1, 8.4), 'ferro', cab, esc=(1.08, 1.08, 0.8), seg=28)
    anel('elmo_a', 12.4, 1.2, (0, 1, 9.4), 'ferro_claro', cab)
    for s in (-1, 1):
        cone('elmo_c%d' % s, 2.8, 0.4, 10, 'osso', cab, (11 * s, 1, 14), (0, r(48 * s), 0), 9, True)


def ze_faisca(J):       # Zé Faísca: magrelo de óculos de solda, cabelo arrepiado de choque, bobina de cobre nas costas, manoplas
    pel, tr, cab = humano(J, 1.04, 0.86, cano=17)
    caixa('jaq', (24.6, 15.8, 32), (0, 0, 24.5), 'casaco', tr, 6, dobra=0.8)
    caixa('jaq_v', (6.4, 1.8, 29), (0, -7.4, 25), 'camisa', tr, 1.0)
    for s in (-1, 1):
        caixa('faix_r%d' % s, (3, 1.8, 26), (6 * s, -8.0, 25), 'ouro', tr, 0.4, rot=(0, r(-4 * s), 0))
    for s in (-1, 1):                                              # as bobinas
        b = vazio('bob%d' % s, (6.6 * s, 13, 33), tr, (0, r(10 * s), 0))
        tubo('bob_n%d' % s, 2.4, 2.4, 30, (0, 0, 13), 'ferro', b, lados=12)
        for k in range(7):
            anel('bob_f%d%d' % (s, k), 4.0, 1.1, (0, 0, -9 + k * 2.8), 'cobre', b)
        bola('bob_t%d' % s, 3.4, (0, 0, 15), 'cobre', b)
        bola('bob_l%d' % s, 1.8, (0, -2.6, 15.8), 'raio', b, seg=10)
    fio('raio', [(-9, 13, 49), (-4, 11, 53), (-1, 13, 49), (3, 11, 53), (9, 13, 49)], 0.8, 'raio', tr)
    faixa_cintura(pel, 12.8, 11, 'couro_escuro', 5)
    bracos(J, 0.86, 'longa', mat='casaco', dobra_mat='ouro', mk=1.16, fechada=True)
    for l in ('esq', 'dir'):
        tubo('luva_' + l, 6.6, 5.4, 12, (0, 0, -10), 'borracha', J['cotovelo_' + l], lados=18)
        joelheira(J, l, 'cobre')
    fio('cabo', [(-9, 12, 26), (-15, 6, 22), (-18, 0, 18)], 1.0, 'borracha', tr)
    rosto(cab, sobr=1.1, sobr_ang=-14, boca='sorriso', nariz=1.2, queixo=(0.94, 0.95, 0.88))
    for s in (-1, 1):
        tubo('ocl%d' % s, 4.7, 5.2, 4, (5.2 * s, -15.6, 1), 'cobre', cab, rot=(r(90), 0, r(8 * s)), lados=18)
        tubo('ocl_v%d' % s, 3.6, 3.6, 1, (5.2 * s, -16, 1), 'raio', cab, rot=(r(90), 0, r(8 * s)), lados=16)
    b = tubo('ocl_t', 13.5, 13.5, 2.4, (0, 0, 2.2), 'couro_escuro', cab, lados=28)
    b.scale = (1, 0.96, 1)
    mechas(cab, CAB, 81, comp=1.0, solto=0.3, frente=False)
    for k in range(30):
        a, q = k * 137.5, 24 + (k * 13) % 66
        d = (math.sin(r(q)) * math.cos(r(a)), math.sin(r(q)) * math.sin(r(a)) * 0.9 + 0.12, math.cos(r(q)))
        if d[1] < -0.6 and d[2] < 0.5:
            continue
        fio('arr%d' % k, [tuple(v * 11 for v in d), tuple(v * 17 for v in d), tuple(v * (22 + k % 4) for v in d)], 1.4, CAB[k % 3], cab)


# ---------- os do mundo que muda ----------
def ticao(J):           # o herdeiro do bando: novo demais para a armadura do Brasa, lenço de cinza, cabelo preto com ponta em brasa
    pel, tr, cab = humano(J, 1.02, 1.04, cano=18, com_gola=False)
    peitoral(tr, 'ferro', 1.08)
    for k, (x, z, a) in enumerate(((-5, 31, 28), (6, 25, -34))):
        caixa('racha%d' % k, (10, 1.4, 1.5), (x, -10.2, z), 'chama', tr, 0.4, rot=(0, r(a), 0))
    mt = J['manto'] = vazio('manto', (0, 6, 46), tr)
    pano('capa', 12, 18, 40, 'capa', mt, (0, -3, 0), ach=0.72, abre=(0, 100), pregas=6, fundo=1.2, rasgo=12, semente=21)
    faixa_cintura(pel, 15, 11, 'fita', 6)
    caixa('fx_p', (5, 1.8, 20), (8, -9, -2), 'fita', pel, 0.7, rot=(0, r(-6), 0), dobra=0.7)
    bracos(J, 0.98, 'dobrada', mk=1.02, fechada=True)
    ombreira(J, 'esq', 'ferro', 11, 2, 3)
    for l in ('esq', 'dir'):
        joelheira(J, l)
    bracadeira(J, 'dir', raio=5.6)
    rosto(cab, sobr=1.4, sobr_ang=20, boca='seria', nariz=1.0)
    mascara(cab, 'lenco', 6)
    mechas(cab, CAB, 91, comp=1.3, solto=0.6, frente=False)
    franja(cab, CAB, 12, baixo=6, lado=-4)
    for k in range(13):                                            # as pontas em brasa
        a, b = r(-58 + (k * 47) % 117), r(-20 + (k * 31) % 58)
        p = (math.sin(a) * 15 + (k % 3 - 1) * 2, math.sin(b) * 17 + 7, 20 + (k % 4) * 1.8)
        fio('ponta%d' % k, [(math.sin(a) * 11, math.sin(b) * 11, 11), (math.sin(a) * 15, math.sin(b) * 15 + 2, 16), p], 1.9, CAB[k % 3], cab)
        bola('brasa%d' % k, 1.8, (p[0], p[1] + 0.3, p[2] + 0.3), 'chama', cab, esc=(0.8, 0.9, 1.3), seg=8)


def herdeiro(cinza, pesado, cabeca):
    def f(J):
        l = 1.18 if pesado else 1.0
        pel, tr, cab = humano(J, 0.98 if pesado else 1.03, l, cano=18, com_gola=False)
        if pesado:
            peitoral(tr, 'ferro', 1.24)
        else:
            colete_couro(tr, 'couro_escuro', 1.02, 3)
        for k, (x, z, a) in enumerate(((-6, 32, -30), (5, 27, 26))):
            caixa('racha%d' % k, (9, 1.4, 1.5), (x, -11.4 if pesado else -9.6, z), 'chama', tr, 0.4, rot=(0, r(a), 0))
        mt = J['manto'] = vazio('manto', (0, 6, 46), tr)
        pano('capa', 12 * l, 17 * l, 34 if pesado else 58, 'capa', mt, (0, -3, 0), ach=0.72, abre=(0, 100), pregas=7, fundo=1.2, rasgo=10, semente=int(cinza * 40))
        faixa_cintura(pel, 15 * l, 11, 'fita', 6)
        bracos(J, 1.0 * l, 'curta' if pesado else 'dobrada', mk=1.04, fechada=True)
        ombreira(J, 'dir', 'ferro', 10 * l ** 0.5, 2, 3)
        if pesado:
            ombreira(J, 'esq', 'ferro', 10, 2, 3)
        for lado in ('esq', 'dir'):
            bracadeira(J, lado, 'ferro' if pesado else 'couro', raio=5.6 * l)
            joelheira(J, lado)
        cabeca(tr, cab)
    return f


def cab_fagulha(tr, cab):      # ela: cabelo de fogo curto de um lado, pintura nos olhos
    rosto(cab, sobr=1.1, sobr_ang=16, boca='seria', nariz=0.95, queixo=(1.0, 0.98, 0.86))
    for s in (-1, 1):
        caixa('pint%d' % s, (6.4, 1.0, 1.6), (5.6 * s, -11.8, -2.6), 'fuligem', cab, 0.5, rot=(0, r(-10 * s), r(16 * s)))
    bola('raspado', 13.3, (0, 2.6, 2.4), 'raspado', cab, esc=(1, 0.95, 1.05), seg=28)
    for k in range(20):
        a, q = r(-70 + k * 16), k / 20
        fio('lado%d' % k, [(3 - 6 * q, -8 + k * 1.0, 14.6), (12, -9 + k * 1.1, 12), (17.4, -8 + k * 1.1, 2 + math.sin(a) * 3), (17, -7 + k * 1.1, -8 - (k % 3) * 2)], 1.9, CAB[k % 3], cab)


def cab_borralho(tr, cab):     # balde de ferro na cabeça, com dois furos e fumaça de cinza
    rosto(cab, sobr=1.3)
    tubo('balde', 14.6, 15.8, 27, (0, 0, 15), 'ferro', cab, lados=30)
    for z in (13.6, 2.4, -10.6):
        anel('bal%d' % z, 14.9 + (15 - z) * 0.04, 0.9, (0, 0, z), 'ferro_claro', cab)
    for s in (-1, 1):
        caixa('furo%d' % s, (5.4, 2.4, 4), (5 * s, -15.0, 0), 'olho', cab, 0.6, rot=(0, r(12 * s), r(16 * s)))
        bola('furo_b%d' % s, 1.1, (5 * s, -16.4, -0.2), 'chama', cab, seg=8)
    for k in range(5):
        caixa('dente%d' % k, (2, 1.6, 5), ((k - 2) * 3.4, -15.6 + abs(k - 2) * 0.5, -8.4), 'pano_claro', cab, 0.3)


def cab_cinza(tr, cab):        # rosto pintado de cinza, capuz de pano claro, olhar de quem não dorme
    capuz(cab, tr, 'capuz', 'capuz_claro', 18, True)
    rosto(cab, sobr=1.0, sobr_ang=10, boca='seria', nariz=1.0, idade=1)
    for s in (-1, 1):
        caixa('risc%d' % s, (1.6, 1, 11), (4.7 * s, -12.6, -6), 'fuligem', cab, 0.4)


def cab_carvao(tr, cab):       # careca de barba preta trançada com brasa na ponta
    rosto(cab, sobr=1.8, sobr_ang=22, boca='seria', nariz=1.35, queixo=(1.26, 1.02, 0.96))
    barba(cab, 9, 1.2, CAB, n=19, volume=9.2)
    for s in (-1, 0, 1):
        for k in range(4):
            bola('tr%d%d' % (s, k), 2.4 - k * 0.2, (4.6 * s, -13.6, -17 - k * 3.4), CAB[k % 3], cab, seg=10)
        bola('tr_b%d' % s, 1.8, (4.6 * s, -13.6, -30.4), 'chama', cab, seg=8)
    for k in range(3):
        caixa('testa%d' % k, (1.8, 1, 9), ((k - 1) * 4.6, -9.6, 11.4), 'fuligem', cab, 0.4, rot=(r(-34), 0, 0))
    for s in (-1, 1):
        anel('arg%d' % s, 2.2, 0.7, (13.8 * s, -0.8, -6), 'ouro', cab, rot=(0, r(90), 0))


def rato(J):            # Rato do Sal: miúdo, curvado, orelhudo, nariz comprido, capa branca de sal e bigodes finos
    pel, tr, cab = humano(J, 0.86, 0.84, cab_y=-4.4, cano=12)
    mt = J['manto'] = vazio('manto', (0, 3, 46), tr)
    pano('capa', 11, 17.6, 44, 'capa', mt, (0, -2, 0), ach=0.78, abre=(0, 60), pregas=8, fundo=1.2, rasgo=8, semente=33)
    colete_couro(tr, 'couro', 0.88, 2)
    faixa_cintura(pel, 12, 11, 'corda', 4)
    for k in range(3):
        bola('saco%d' % k, 3.6, (11 - k * 0.6, -7 + k * 5, 3 - k), 'pano_claro', pel, esc=(1, 1, 1.25), seg=14)
    bracos(J, 0.76, 'longa', mk=1.0, fechada=True)
    rosto(cab, sobr=1.0, sobr_ang=-12, boca='sorriso', nariz=1.9, queixo=(0.82, 0.95, 0.8))
    bola('nar', 2.8, (0, -14.8, -3.4), 'pele_rosada', cab, esc=(1, 1.5, 0.9))
    for s in (-1, 1):
        bola('orel%d' % s, 6.6, (14.4 * s, 1.4, 3.6), 'pele', cab, esc=(1.0, 0.4, 1.15))
        bola('orel_d%d' % s, 4.6, (14.6 * s, -0.4, 3.4), 'pele_rosada', cab, esc=(1.0, 0.3, 1.15))
        for k in range(3):
            fio('vib%d%d' % (s, k), [(2 * s, -14.6, -5), (8 * s, -14, -4.4 - k * 1.6), (13 * s, -12, -3.6 - k * 2.6)], 0.4, 'cabelo_escuro', cab)
    mechas(cab, CAB, 131, comp=0.8, solto=0.2, voltas=(14, 6), frente=False)
    b = tubo('touca', 13.6, 14.4, 6, (0, 0.6, 12), 'lenco', cab, lados=30)
    b.rotation_euler = (r(12), 0, 0)
    bola('touca_t', 13.0, (0, 1.6, 8), 'lenco', cab, esc=(1, 1, 0.7), seg=26)


def riscado(J):         # O Riscado: quem fugiu de você. Cicatrizes no rosto e no peito aberto, cabelo comprido, ombro costurado
    pel, tr, cab = humano(J, 1.03, 1.06, cano=17, com_gola=False)
    caixa('jaq', (28, 17.8, 34), (0, 0, 24.5), 'casaco', tr, 7, dobra=0.8)
    caixa('peito', (12, 2.4, 29), (0, -8.2, 27), 'pele', tr, 1.6)
    for s in (-1, 1):
        caixa('lap%d' % s, (4.6, 2.4, 31), (7.4 * s, -9.2, 27), 'casaco_claro', tr, 1.0, rot=(0, r(-5 * s), 0))
    caixa('risc_p', (2.0, 1.2, 25), (0, -9.9, 27), 'cicat', tr, 0.4, rot=(0, r(26), 0))
    for k in range(4):
        caixa('risc_c%d' % k, (5.4, 1.1, 0.9), (-3.6 + k * 2.4, -10.1, 20 + k * 5), 'costura', tr, 0.2, rot=(0, r(-20), 0))
    faixa_cintura(pel, 14.8, 11, 'couro_escuro', 6)
    for k in range(4):                                             # um risco no couro para cada dia de espera
        caixa('conta%d' % k, (0.9, 1, 5), (-8 + k * 2, -9.6, 7), 'pano_claro', pel, 0.2, rot=(0, r(6), 0))
    bracos(J, 1.02, 'longa', mat='casaco', dobra_mat='casaco_claro', mk=1.04, fechada=True)
    ombreira(J, 'dir', 'couro', 9, 2)
    pontos('omb_c', (-4, -7.6, -4), (-4, -7.6, -14), 5, 'pano_claro', J['ombro_esq'])
    rosto(cab, sobr=1.4, sobr_ang=19, boca='seria', nariz=1.1, queixo=(1.1, 1, 0.92))
    caixa('risco', (2.0, 1.1, 22), (-3.4, -13.0, 0), 'cicat', cab, 0.4, rot=(0, r(30), 0))
    for k in range(4):
        caixa('risco_c%d' % k, (4.4, 1, 0.8), (-7 + k * 2.6, -13.4, -6.4 + k * 4.6), 'costura', cab, 0.2, rot=(0, r(-24), 0))
    caixa('olho_c', (4.2, 1.2, 2.9), (-4.7, -12.7, 0.4), 'olho_cego', cab, 0.8, rot=(0, 0, r(-14)))
    cabelao(cab, CAB, 25, n=17, de=64, semente=31, solto=2.6)
    mechas(cab, CAB, 22, comp=1.1, solto=0.4, frente=False)
    franja(cab, CAB, 8, n=9, baixo=7, lado=7)


# ---------- quem cruza o deserto ----------
def mascate(J):         # o mascate: carrega a loja nas costas, com panelas, panos e um guarda-sol fechado
    pel, tr, cab = humano(J, 0.93, 0.98, cab_y=-3, cano=11, cadarco=False)
    pano('barra', 13.2, 16.4, 17, 'camisa', pel, (0, 0, 13), ach=0.76, pregas=7, fundo=0.9)
    faixa_cintura(pel, 14, 13, 'fita', 6)
    cx = vazio('caixa', (0, 17, 30), tr)
    caixa('cx', (32, 18, 42), (0, 2, 4), 'madeira', cx, 1.6)
    for k, (x, z, m) in enumerate(((-7.6, 16, 'fita'), (7.6, 16, 'azul'), (-7.6, 4, 'ouro'), (7.6, 4, 'xale'), (-7.6, -8, 'azul'), (7.6, -8, 'fita'))):
        caixa('gav%d' % k, (13.4, 2, 10), (x, 11, z), 'madeira_clara', cx, 0.7)
        bola('gav_p%d' % k, 1.4, (x, 12.6, z), 'ouro', cx, seg=8)
        caixa('gav_c%d' % k, (9, 2.2, 2.4), (x, 11.2, z + 5), m, cx, 0.5, dobra=0.4)
    for k, (z, m) in enumerate(((28, 'fita'), (34, 'azul'), (40, 'ouro'))):
        tubo('pano%d' % k, 3.8, 3.8, 34 - k * 4, ((34 - k * 4) / 2, 2, z), m, cx, rot=(0, r(90), 0), lados=16, dobra=0.4)
    tubo('sombr', 3.2, 0.8, 54, (19, 4, 40), 'xale', cx, rot=(0, r(4), 0), lados=12, dobra=0.6)
    for k in range(3):
        tubo('pan%d' % k, 6.4 - k, 5.4 - k, 3, (-18.6, 2 + (k % 2) * 4, 12 - k * 11), ('cobre', 'ferro', 'cobre')[k], cx, rot=(0, r(90), 0), lados=20)
    for s in (-1, 1):
        caixa('alca%d' % s, (4, 1.8, 30), (8 * s, -8.6, 32), 'couro_escuro', tr, 0.6)
        caixa('alca_o%d' % s, (4, 18, 1.8), (8 * s, 0.5, 47), 'couro_escuro', tr, 0.6)
    bracos(J, 0.9, 'larga', mk=0.98)
    rosto(cab, sobr=1.3, sobr_ang=-10, boca='sorriso', nariz=1.5, idade=1)
    barba(cab, 5, 1.05, CAB, n=15, volume=8.2)
    turbante(cab, 'xale', 'pano_claro')


def peregrino(J):       # o peregrino da Torre: hábito cru, capuz fundo, cajado com lanterna, contas roxas
    pel, tr, cab = humano(J, 1.0, 0.94, saias=(13, 20.6, ((0.9, 'fita', 3.0),)))
    faixa_cintura(pel, 13.4, 11, 'corda', 4)
    for k in range(11):
        x, y = em_volta(11.4, -74 + k * 14.8, 0.86)
        bola('conta%d' % k, 1.4, (x, y - 1.6, 40 - 13 * math.cos(r((k - 5) * 16))), 'fita' if k % 3 else 'ouro', tr, seg=8)
    bracos(J, 0.92, 'larga', dobra_mat='fita', mk=0.94, fechada=True)
    cj = J['bengala'] = vazio('cajado', (0, -3, -6), J['punho_dir'])
    tubo('caj', 1.4, 1.6, 112, (0, 0, 46), 'madeira', cj, lados=10)
    fio('caj_g', [(0, 0, 44), (0, -3, 50), (0, -9, 51), (0, -11, 46)], 1.3, 'madeira', cj)
    tubo('caj_l', 3.4, 3.8, 7, (0, -11, 43), 'chama', cj, lados=12)
    for z in (43.6, 36):
        tubo('caj_m%d' % z, 4.4, 4.4, 1.4, (0, -11, z + 0.6), 'metal', cj, lados=12)
    rosto(cab, sobr=1.1, sobr_ang=-4, boca='mansa', nariz=1.1, idade=1)
    capuz(cab, tr, ombros=18, aberto=True)
    bola('selo', 2.4, (0, -13.4, 13), 'fita', cab, esc=(1, 0.5, 1.3))


def fardo(tr, y=17, l=1.0, mat='lona', cor='fita'):
    caixa('fardo', (32 * l, 17, 34), (0, y, 28), mat, tr, 6, dobra=1.1)
    for s in (-1, 1):
        caixa('far_v%d' % s, (2, 18.4, 35), (8.4 * l * s, y, 28), 'corda', tr, 0.6)
        caixa('alca%d' % s, (3.8, 1.8, 30), (8 * s, -8.8, 32), 'couro_escuro', tr, 0.6)
        caixa('alca_o%d' % s, (3.8, 18, 1.8), (8 * s, 0.5, 47), 'couro_escuro', tr, 0.6)
    caixa('far_h', (33.4 * l, 18.4, 2), (0, y, 28), 'corda', tr, 0.6)
    caixa('far_p', (15, 2, 13), (-3, y + 8.4, 36), cor, tr, 0.8, rot=(0, r(8), 0))


def mestre_caravana(J):     # quem guia a caravana sem dono: colete bordado, bigode, rolo de mapa, corneta no cinto
    pel, tr, cab = humano(J, 1.0, 1.06, barriga=11, cano=20)
    for s in (-1, 1):
        caixa('col%d' % s, (9, 18.6, 34), (9.6 * s, 0, 24.5), 'casaco', tr, 4, dobra=0.6)
        for k in range(4):
            caixa('bord%d%d' % (s, k), (2.6, 1.2, 2.6), (6.8 * s, -10.8, 12 + k * 8), 'ouro', tr, 0.2, rot=(0, r(45), 0))
    faixa_cintura(pel, 16, 12, 'fita', 7)
    tubo('mapa', 2.8, 2.8, 30, (-15, -4, 16), 'pano_claro', pel, rot=(r(8), r(12), 0), lados=14)
    cr = vazio('corneta', (15, -5, 4), pel, (r(20), r(20), 0))
    cone('corn', 4.6, 1.2, 17, 'cobre', cr, (0, 0, 0), (r(180), 0, 0), 16, True)
    bracos(J, 1.0, 'larga', dobra_mat='ouro', mk=1.0)
    rosto(cab, sobr=1.4, sobr_ang=6, boca='mansa', nariz=1.3, idade=1)
    for s in (-1, 1):
        fio('big%d' % s, [(0.4 * s, -13.6, -5.8), (4.6 * s, -13.6, -7), (8.6 * s, -11.6, -9), (9.4 * s, -11, -13)], 1.5, 'cabelo', cab)
    mechas(cab, CAB, 101, comp=1.0, solto=0.2, frente=False)
    chapeu(cab, 'chapeu', 'fita', aba=26, copa=(11, 14, 11), cai=3, onda=2.4)


def carregador(J):          # ombro de touro, sem manga, testeira de couro que segura o fardo
    pel, tr, cab = humano(J, 0.95, 1.16, cano=14, cadarco=False)
    fardo(tr, 18, 1.1)
    faixa_cintura(pel, 16, 11, 'corda', 5)
    bracos(J, 1.18, 'curta', mk=1.1, fechada=True)
    for l in ('esq', 'dir'):
        bracadeira(J, l, raio=6.2)
    rosto(cab, sobr=1.3, sobr_ang=8, boca='seria', nariz=1.3, queixo=(1.2, 1, 0.92))
    barba(cab, 2.6, 1.14, CAB, n=15, volume=8.5, bigode=False)
    mechas(cab, CAB, 111, comp=0.8, solto=0.1)
    franja(cab, CAB, 3, n=9, baixo=8.6, lado=0)
    b = tubo('testeira', 13.9, 14.1, 4, (0, 0.2, 9.4), 'couro', cab, lados=30)
    b.rotation_euler = (r(14), 0, 0)


def carregadora(J):         # cesto de palha nas costas, saia de trabalho por cima da calça, trança presa em coroa
    pel, tr, cab = humano(J, 0.96, 0.96, busto=9.2, cano=16)
    pano('sobressaia', 12.6, 16.6, 25, 'fita', pel, (0, 0, 11), ach=0.8, abre=(30, 34), pregas=8, fundo=1.1)
    ce = vazio('cesto', (0, 17, 30), tr)
    tubo('cesto', 14, 10, 34, (0, 0, 16), 'palha', ce, lados=26)
    for z in range(-15, 17, 5):
        anel('ces_a%d' % z, 12 + z * 0.12, 0.8, (0, 0, z), 'palha_escura', ce)
    for k in range(6):
        a = r(k * 60)
        bola('ces_c%d' % k, 4.6, (6.6 * math.cos(a), 6.6 * math.sin(a), 17.4), ('fita', 'pano_claro', 'ouro')[k % 3], ce, seg=12)
    for s in (-1, 1):
        caixa('alca%d' % s, (3.4, 1.8, 30), (7.6 * s, -8.8, 32), 'couro_escuro', tr, 0.6)
        caixa('alca_o%d' % s, (3.4, 18, 1.8), (7.6 * s, 0.5, 47), 'couro_escuro', tr, 0.6)
    bracos(J, 0.94, 'dobrada', mk=0.94, fechada=True)
    rosto(cab, sobr=1.05, sobr_ang=2, boca='mansa', nariz=1.05)
    mechas(cab, CAB, 121, comp=1.0, solto=0.15, frente=False)
    franja(cab, CAB, 6, n=10, baixo=8.4, lado=4)
    for k in range(15):
        a = r(-100 + k * 14.3)
        bola('coroa%d' % k, 3.0, (math.sin(a) * 13.0, -2 + abs(math.sin(a)) * 2, 1 + math.cos(a) * 14.4), CAB[k % 3], cab, seg=12)


def caravaneiro(J):         # Escamado de túnica listrada, fardo pequeno e sininho no pescoço
    pel, tr, cab = escamado(J, 1.0, 1.0)
    pano('tun', 13.4, 17, 28, 'camisa', pel, (0, 0, 13), ach=0.76, pregas=7, fundo=1.0)
    for z in (-6, -11):
        pano('tun%d' % z, 15.6 - z * 0.08, 16.4 - z * 0.08, 2.2, 'fita', pel, (0, 0, z), ach=0.76, pregas=7, fundo=1.0)
    faixa_cintura(pel, 13.8, 12, 'fita', 5)
    fardo(tr, 16, 0.86, 'pano_claro', 'azul')
    bracos(J, 0.94, 'larga', dobra_mat='fita', mk=1.0, fechada=True, garras='garra')
    lagarto(J, tr, cab, foc=0.86, crista='espinhos', grosso=0.98)
    fio('sino_c', [(-7, -5, 47), (0, -11, 41), (7, -5, 47)], 0.9, 'couro_escuro', tr)
    cone('sino', 3.0, 1.2, 5, 'ouro', tr, (0, -12, 36), (0, 0, 0), 14, True)


# ---------- Casco selvagem: máquina sem dono, meio desmontada, um olho queimado, fios soltos, sucata presa no corpo ----------
def selvagem(J):
    from heroi import corpo_casco
    pel, tr, cab = corpo_casco(J)
    F.GRUPO[0] = None
    bola('olho_m', 5.0, (-5.0, -11.6, 0.6), 'junta_escura', cab, esc=(1, 0.6, 1))
    for k in range(5):
        fio('fios%d' % k, [(-6 + k, -8, 13), (-9 + k * 1.6, -13 - k % 2 * 2, 17 + k), (-11 + k * 2.4, -15, 12 - k * 2)], 0.8, ('cobre', 'fita', 'junta_escura')[k % 3], cab)
    caixa('placa_t', (20, 3, 17), (4, -11.6, 30), 'ferrugem_casco', tr, 1.2, rot=(0, r(13), 0))
    caixa('rasgo_t', (7, 3.6, 5), (6, -12.0, 31), 'junta_escura', tr, 1.0, rot=(0, r(24), 0))
    bola('nucleo', 2.6, (6, -13.4, 31), 'olho_casco', tr, seg=12)
    for k in range(3):
        cone('ferro_c%d' % k, 2.0, 0.4, 19 - k * 3, 'ferro', tr, (-10 + k * 8, 12, 38 + k * 2), (r(-34), r(-20 + k * 18), 0), 7)
    ombreira(J, 'dir', 'ferro', 11.4, 1, 3)
    corrente(tr, [(-15, -4, 42), (-10, -13, 28), (-14, -9, 12), (-15, -6, -4)], q=2.2)
    pano('trapo', 14, 16.4, 24, 'capuz', pel, (0, 0, 9), ach=0.8, abre=(0, 60), pregas=7, fundo=1.0, rasgo=12, semente=5)
    for l in ('esq', 'dir'):
        for k in range(3):
            anel('arame_%s%d' % (l, k), 6.2, 0.8, (0, 0, -7 - k * 3), 'cobre', J['cotovelo_' + l], rot=(r(20 * (-1) ** k), 0, 0))


# ---------- cores ----------
G5 = {'pele': '#b07a56', 'pele_funda': '#80503a', 'iris': '#4a3018', 'cabelo': '#2a1e18', 'cabelo_claro': '#48362c', 'cabelo_escuro': '#181210', 'ferro': '#6e7078', 'ferro_claro': '#a4a6ac', 'malha': '#7c7e84', 'borracha': '#2e2c30', 'raspado': '#4a3a32', 'carne': '#a84e3a', 'raio': '#a8ecff', 'cicat': '#d89a86', 'olho_cego': '#cfd4d0', 'sal': '#f0ece2',
      'pelo': '#8a7050', 'pelo_claro': '#b0946c', 'pelo_escuro': '#5a4632', 'capuz': '#34303a', 'capuz_claro': '#524c5a', 'lenco': '#a83a2a', 'lenco_claro': '#cc5a44', 'azul': '#3a6480', 'xale': '#4e7a5e', 'cadarco': '#c8b88e'}
CORES = {
    'ravi': {'pele': '#8a5638', 'pele_funda': '#603824', 'iris': '#3a2414', 'cabelo': '#1e1614', 'cabelo_claro': '#3a2c28', 'cabelo_escuro': '#120e0c', 'camisa': '#d8c49a', 'camisa_clara': '#ecdcb8', 'calca': '#5a3a2e', 'bota': '#3e2a1c', 'fita': '#2e6a72', 'xale': '#a8402e'},
    'brita': {'pele': '#c48a64', 'pele_funda': '#945c40', 'iris': '#4a6a4a', 'cabelo': '#8a3a20', 'cabelo_claro': '#b45a34', 'cabelo_escuro': '#602412', 'raspado': '#94603e', 'camisa': '#4e6040', 'camisa_clara': '#6e8258', 'calca': '#4a4438', 'bota': '#3a281c', 'fita': '#c8a040'},
    'pequi': {'pele': '#94a454', 'escamas': '#6e7e38', 'ventre': '#dcd89c', 'camisa': '#b8a878', 'camisa_clara': '#d4c698', 'calca': '#6a5638', 'poncho': '#40684a', 'fita': '#c84a2e', 'crista': '#d8902e', 'crista_clara': '#f0b85a'},
    'guarda_ferrugem': {'pele': '#b87c54', 'pele_funda': '#8a5438', 'cabelo': '#3a2418', 'cabelo_claro': '#5a3c2a', 'cabelo_escuro': '#241610', 'camisa': '#6a5a48', 'camisa_clara': '#867460', 'casaco': '#9a5226', 'casaco_claro': '#bc7440', 'calca': '#46423a', 'bota': '#30241c', 'cobre': '#b4683a'},
    'guarda_pf': {'pele': '#c08860', 'pele_funda': '#905e42', 'cabelo': '#2a1e1a', 'camisa': '#7c7e84', 'camisa_clara': '#a0a2a8', 'tabardo': '#34587a', 'capa': '#2a4460', 'calca': '#46484a', 'bota': '#34281e'},
    'escolta': {'pele': '#a46c48', 'pele_funda': '#764a30', 'cabelo': '#241812', 'camisa': '#2e4a7a', 'camisa_clara': '#4c6c9e', 'calca': '#7a6a52', 'bota': '#48301e', 'fita': '#d8a83c', 'lona': '#a08c64'},
    'corrente_a': {'pele': '#b08060', 'pele_funda': '#2a2224', 'camisa': '#4a4648', 'camisa_clara': '#666064', 'calca': '#3a3634', 'bota': '#26201e', 'ferro': '#5e6068'},
    'corrente_b': {'pele': '#c08a68', 'pele_funda': '#905e46', 'cabelo': '#2a201e', 'cabelo_claro': '#443632', 'cabelo_escuro': '#1a1412', 'camisa': '#5a5452', 'camisa_clara': '#766e6a', 'calca': '#403c38', 'bota': '#28201c'},
    'raspador': {'pele': '#a8724e', 'pele_funda': '#7a4e36', 'camisa': '#b4aa92', 'camisa_clara': '#d0c8b2', 'calca': '#6e685c', 'bota': '#4a3e34', 'lenco': '#c8bea6', 'lenco_claro': '#e4dcc8', 'couro': '#5a4638'},
    'bandido1': {'pele': '#b47a54', 'pele_funda': '#845038', 'cabelo': '#2a1e18', 'cabelo_claro': '#48362c', 'cabelo_escuro': '#181210', 'camisa': '#a89470', 'camisa_clara': '#c4b08a', 'casaco': '#5e4a38', 'casaco_claro': '#7c6450', 'calca': '#4a4e44', 'bota': '#36281e'},
    'bandido2': {'pele': '#9a6442', 'pele_funda': '#6c422a', 'cabelo': '#b4401e', 'cabelo_claro': '#dc6a34', 'cabelo_escuro': '#7a2610', 'raspado': '#6e4630', 'calca': '#54483c', 'bota': '#2e2420', 'fita': '#3a1c1a'},
    'bandido3': {'pele': '#c08c68', 'pele_funda': '#241c1c', 'camisa': '#7a6e58', 'camisa_clara': '#988a70', 'calca': '#544838', 'bota': '#3a2c20', 'capuz': '#6a5638', 'capuz_claro': '#8a7250'},
    'dente': {'pele': '#b8805c', 'pele_funda': '#86543a', 'cabelo_escuro': '#3a2820', 'calca': '#4e3e34', 'bota': '#30241c', 'pelo': '#6e5c4a', 'pelo_claro': '#948068', 'pelo_escuro': '#463a30'},
    'brasa': {'pele': '#b46e4c', 'pele_funda': '#80442e', 'pele_rosada': '#d08068', 'iris': '#f0902c', 'cabelo': '#d8501c', 'cabelo_claro': '#ffa034', 'cabelo_escuro': '#98260e', 'ferro': '#4a4448', 'ferro_claro': '#7e767a', 'capa': '#6e2418', 'camisa': '#4e302a', 'camisa_clara': '#6c4840', 'calca': '#3a302c', 'bota': '#261e1c', 'fuligem': '#2a2022'},
    'capataz': {'ferro': '#50525c', 'ferro_claro': '#84868e', 'casaco': '#38303a', 'casaco_claro': '#564c58', 'camisa': '#38303a', 'camisa_clara': '#564c58', 'calca': '#302c2e', 'bota': '#221c1c', 'fita': '#8a2424', 'fita_clara': '#b43c34', 'couro_escuro': '#322a28', 'cobre': '#b0743c'},
    'cao_velho': {'pele': '#b88660', 'pele_funda': '#885a40', 'iris': '#8aa0a0', 'cabelo': '#c8c2b6', 'cabelo_claro': '#e8e2d6', 'cabelo_escuro': '#989084', 'camisa': '#6a6450', 'camisa_clara': '#888068', 'calca': '#5a4a38', 'bota': '#3c2c20'},
    'mao_torta': {'pele': '#a87048', 'pele_funda': '#784830', 'cabelo': '#1e1816', 'cabelo_claro': '#3a302c', 'cabelo_escuro': '#141010', 'camisa': '#d8ccb0', 'camisa_clara': '#ece2c8', 'fita': '#8a3034', 'calca': '#3e4a56', 'bota': '#2e221a', 'lenco': '#2e6a5e', 'lenco_claro': '#4e9080', 'ouro': '#d09a34'},
    'viuva': {'pele': '#d8b49a', 'pele_funda': '#a88068', 'iris': '#7ab0b8', 'cabelo': '#d8d4cc', 'cabelo_claro': '#f4f0e8', 'cabelo_escuro': '#a8a29a', 'casaco': '#2e2a34', 'casaco_claro': '#4a4452', 'camisa': '#2e2a34', 'camisa_clara': '#4a4452', 'calca': '#3a3640', 'bota': '#201c20', 'chapeu': '#28242c', 'veu': '#3c3644'},
    'ilario': {'pele': '#d09a74', 'pele_funda': '#a06a4c', 'pele_rosada': '#dc8a70', 'cabelo': '#5a3c24', 'cabelo_claro': '#7a563a', 'cabelo_escuro': '#3e2818', 'calca': '#6a5844', 'bota': '#42301f'},
    'ze_faisca': {'pele': '#c4906a', 'pele_funda': '#946448', 'cabelo': '#d8c054', 'cabelo_claro': '#f4e48c', 'cabelo_escuro': '#a88c30', 'camisa': '#8a8c84', 'camisa_clara': '#a8aaa2', 'casaco': '#3c4a5c', 'casaco_claro': '#5a6a7e', 'calca': '#4a4644', 'bota': '#2c2624', 'ouro': '#e0b030'},
    'ticao': {'pele': '#a06a4a', 'pele_funda': '#70442e', 'iris': '#f0902c', 'cabelo': '#241c20', 'cabelo_claro': '#40343a', 'cabelo_escuro': '#161114', 'ferro': '#565058', 'ferro_claro': '#8a848c', 'capa': '#7a2a1a', 'camisa': '#5a4a44', 'camisa_clara': '#786660', 'calca': '#40383a', 'bota': '#2a2222', 'fita': '#b4461e', 'lenco': '#5e5a5e', 'lenco_claro': '#827e82'},
    'riscado': {'pele': '#b07a56', 'pele_funda': '#80503a', 'iris': '#c8a040', 'cabelo': '#2e2220', 'cabelo_claro': '#4c3a36', 'cabelo_escuro': '#1c1514', 'casaco': '#54282c', 'casaco_claro': '#743e40', 'camisa': '#54282c', 'camisa_clara': '#743e40', 'calca': '#463c36', 'bota': '#2c2220', 'costura': '#241a18'},
    'fagulha': {'pele': '#c08a62', 'pele_funda': '#8e5c40', 'iris': '#e0a030', 'cabelo': '#e0702a', 'cabelo_claro': '#ffb04a', 'cabelo_escuro': '#a0401a', 'raspado': '#8a5a3c', 'camisa': '#7a3428', 'camisa_clara': '#9c5040', 'calca': '#3e3634', 'bota': '#2a2120', 'capa': '#a84a1e', 'fita': '#e0a030'},
    'borralho': {'pele': '#a87450', 'pele_funda': '#784c34', 'camisa': '#5e5650', 'camisa_clara': '#7e746c', 'calca': '#46403c', 'bota': '#2c2624', 'capa': '#4a4240', 'fita': '#a04424', 'ferro': '#62605e', 'ferro_claro': '#94908c'},
    'cinza': {'pele': '#a8a098', 'pele_funda': '#746c66', 'iris': '#c84a2a', 'cabelo': '#8e8a86', 'camisa': '#8a847c', 'camisa_clara': '#a8a298', 'calca': '#5a5450', 'bota': '#38322e', 'capa': '#b0a89c', 'fita': '#6e2c20', 'capuz': '#b0a89c', 'capuz_claro': '#d0c8bc'},
    'carvao': {'pele': '#6a4430', 'pele_funda': '#482c1e', 'iris': '#f0902c', 'cabelo': '#1e1a1c', 'cabelo_claro': '#383236', 'cabelo_escuro': '#121012', 'camisa': '#4a2a22', 'camisa_clara': '#684036', 'calca': '#2e2a2c', 'bota': '#201c1e', 'capa': '#2e2a2e', 'fita': '#d85a20', 'ferro': '#3e3c42', 'ferro_claro': '#6e6c74'},
    'rato': {'pele': '#c89a78', 'pele_funda': '#986a50', 'pele_rosada': '#d88a78', 'iris': '#2a2020', 'cabelo': '#8a7c6a', 'cabelo_claro': '#aca08c', 'cabelo_escuro': '#5a5044', 'camisa': '#7a7060', 'camisa_clara': '#988e7c', 'calca': '#5e5648', 'bota': '#42382c', 'capa': '#d8d0c0', 'lenco': '#d8d0c0'},
    'mascate': {'pele': '#9c6440', 'pele_funda': '#6e442a', 'cabelo': '#6e665e', 'cabelo_claro': '#948c82', 'cabelo_escuro': '#4c4640', 'camisa': '#c89448', 'camisa_clara': '#e0b470', 'calca': '#6a5a48', 'bota': '#4a3424', 'fita': '#a8382e', 'xale': '#6a3e6e'},
    'peregrino': {'pele': '#b48460', 'pele_funda': '#8a5c42', 'cabelo': '#a8a298', 'cabelo_claro': '#ccc6bc', 'camisa': '#c8bca0', 'camisa_clara': '#e0d6bc', 'saia': '#c8bca0', 'calca': '#b8ac90', 'bota': '#6a5038', 'fita': '#7a4e86', 'capuz': '#c8bca0', 'capuz_claro': '#7a4e86'},
    'mestre_caravana': {'pele': '#a46a48', 'pele_funda': '#764830', 'cabelo': '#3a2c24', 'cabelo_claro': '#5a463a', 'cabelo_escuro': '#261c18', 'camisa': '#dccca4', 'camisa_clara': '#f0e4c4', 'casaco': '#8a4a26', 'calca': '#5a4a3a', 'bota': '#3a281c', 'fita': '#2e5a6e', 'chapeu': '#6a4e32'},
    'carregador': {'pele': '#7e4e34', 'pele_funda': '#583422', 'cabelo': '#1c1614', 'cabelo_claro': '#362c28', 'cabelo_escuro': '#120e0d', 'camisa': '#9a8a66', 'camisa_clara': '#b8a882', 'calca': '#4e5648', 'bota': '#3e2c1e', 'lona': '#b09a6e', 'fita': '#a8442e'},
    'carregadora': {'pele': '#b47c58', 'pele_funda': '#86563c', 'cabelo': '#5a2e1c', 'cabelo_claro': '#7e482e', 'cabelo_escuro': '#3c1c10', 'camisa': '#6a5a7e', 'camisa_clara': '#8a7a9e', 'calca': '#5e5444', 'bota': '#44301f', 'fita': '#b07a34'},
    'caravaneiro': {'pele': '#a87c50', 'escamas': '#7e5a38', 'ventre': '#e0cc9a', 'camisa': '#dcc890', 'camisa_clara': '#f0e2b4', 'calca': '#6a5a44', 'fita': '#a84028', 'crista': '#3a6a6a', 'crista_clara': '#5e9490'},
    'selvagem': {'pele': '#6e6a62', 'chapa': '#7e6240', 'ferrugem_casco': '#8a4826', 'junta_escura': '#28242a', 'olho_casco': '#ff5a2a', 'olho_casco_claro': '#ffc890', 'mostrador': '#a89c84', 'olho': '#1e1c1a', 'fita': '#a8342a', 'capuz': '#5a4a3a', 'ferro': '#54545a', 'ferro_claro': '#7e7e84'},
}


def m_peregrino(J, a, q):
    braco(J, 'dir', -38 - a * 6, 12, -56)


def m_mascate(J, a, q):       # segura as alças
    for l in ('esq', 'dir'):
        braco(J, l, 6, 12, -128, 0, -20)


Q = (210, 250, 105, 216)
NOVOS = {
    'ravi': (ravi, jeito_calca(0, 1.0), Q, None),
    'brita': (brita, jeito_calca(3, 0.9), Q, None),
    'pequi': (pequi, jeito_calca(4, 0.95), Q, None),
    'guarda_ferrugem': (guarda_ferrugem, jeito_calca(1, 0.95), Q, None),
    'guarda_pf': (guarda_pf, jeito_calca(0, 0.95), Q, None),
    'escolta': (escolta, jeito_calca(2, 1.0), Q, None),
    'corrente_a': (corrente_a, jeito_calca(5, 0.95), Q, None),
    'corrente_b': (corrente_b, jeito_calca(4, 0.85), Q, None),
    'raspador': (raspador, jeito_calca(8, 0.95), Q, None),
    'bandido1': (bandido1, jeito_calca(7, 1.0), Q, None),
    'bandido2': (bandido2, jeito_calca(4, 1.0), Q, None),
    'bandido3': (bandido3, jeito_calca(11, 0.95), Q, None),
    'dente': (dente, jeito_calca(8, 0.9), Q, None),
    'brasa': (brasa, jeito_calca(3, 0.95), (230, 260, 115, 222), None),
    'capataz': (capataz, jeito_calca(2, 0.85), (240, 264, 120, 226), None),
    'cao_velho': (cao_velho, jeito_calca(9, 0.85), Q, None),
    'mao_torta': (mao_torta, jeito_calca(5, 1.0), Q, None),
    'viuva': (viuva, jeito_calca(0, 0.95), Q, None),
    'ilario': (ilario, jeito_calca(-3, 0.8), Q, None),
    'ze_faisca': (ze_faisca, jeito_calca(9, 1.0), Q, None),
    'ticao': (ticao, jeito_calca(4, 1.0), Q, None),
    'riscado': (riscado, jeito_calca(5, 0.95), Q, None),
    'fagulha': (herdeiro(0.3, False, cab_fagulha), jeito_calca(4, 1.0), Q, None),
    'borralho': (herdeiro(0.5, True, cab_borralho), jeito_calca(2, 0.9), Q, None),
    'cinza': (herdeiro(0.7, False, cab_cinza), jeito_calca(5, 1.0), Q, None),
    'carvao': (herdeiro(0.9, True, cab_carvao), jeito_calca(3, 0.9), Q, None),
    'rato': (rato, jeito_calca(14, 0.9), Q, None),
    'mascate': (mascate, jeito_calca(14, 0.8, m_mascate), (200, 236, 100, 206), ANDA),
    'peregrino': (peregrino, na_mao(jeito_saia(6, 0.7, m_peregrino), 'bengala'), (200, 262, 100, 226), ANDA),
    'mestre_caravana': (mestre_caravana, jeito_calca(1, 0.9), (200, 230, 100, 198), ANDA),
    'carregador': (carregador, jeito_calca(13, 0.85, m_mascate), (200, 230, 100, 198), ANDA),
    'carregadora': (carregadora, jeito_calca(8, 0.9, m_mascate), (200, 230, 100, 198), ANDA),
    'caravaneiro': (caravaneiro, jeito_calca(8, 0.9, m_mascate), (210, 242, 105, 210), ANDA),
    'selvagem': (selvagem, jeito_calca(9, 0.8), Q, None),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **v} for k, v in CORES.items()}, {'pequi': ESC(), 'caravaneiro': ESC(), 'selvagem': {'pele': (0.16, [(0.0, 'ferrugem_casco'), (0.42, 'pele')]), 'chapa': (0.2, [(0.0, 'ferrugem_casco'), (0.36, 'chapa')])}})
    F.METAL.update({'ferro', 'ferro_claro', 'cobre', 'malha'})
    F.SEM_TONS.update({'chama', 'chama_clara', 'raio', 'olho_casco', 'olho_casco_claro'})
    if sys.argv[1] == 'selvagem':
        F.METAL.update({'pele', 'chapa'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
