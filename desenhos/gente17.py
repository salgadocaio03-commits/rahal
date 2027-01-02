"""Rahal: décimo sétimo grupo do elenco com cara própria: os três caminhos (29/12/2026). Quem conduz a sua caravana, a escolta, o
concorrente, quem trabalha na base, os quatro mestres dos duelos e a gente da roda de aposta. Mesmo jeito do gente16.py.

    python3 gente17.py juvenal --amostras=11 | python3 gente17.py lista
"""
import math
import random
import sys

import gente11 as K  # noqa: F401
from gente import ANDA, LADOS, F, anel, bola, caixa, em_volta, fio, franja, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, bolsa, humano, lenco_cabeca, tira, turbante  # noqa: E402
from gente5 import bracadeira, capuz, cicatriz, colete_couro, corrente, joelheira, mascara, ombreira, peitoral  # noqa: E402
from gente7 import QA, QB  # noqa: E402
from gente13 import m_bengala, m_caixa, rolo  # noqa: E402
from gente14 import AP, QL, roda  # noqa: E402

rnd = random.Random


# ---------- quem conduz a sua caravana ----------
def juvenal(J):     # Juvenal Duas-Trouxas: duas trouxas amarradas no ombro, chapéu de aba quebrada, colete remendado, varinha de tocar bicho, bigodão
    pel, tr, cab = humano(J, 1.02, 1.0, cano=12); colete_couro(tr, 'couro_c', 1.0, 2)
    for l, s in LADOS:
        t = vazio('tx' + l, (13 * s, 9, 30), tr); bola('txb' + l, 9.6, (0, 0, 0), ('lona', 'tecido_v')[s > 0], t, esc=(1, 0.86, 1.1), seg=22); fio('txn' + l, [(-5, -3, 9), (0, 0, 13), (5, -3, 9)], 2, ('lona', 'tecido_v')[s > 0], t); anel('txc' + l, 9.2, 1.0, (0, 0, 1), 'corda', t, rot=(r(8), 0, 0))
    fio('pau', [(-24, 9, 46), (0, 8, 47), (24, 9, 46)], 1.8, 'madeira', tr); bolsa(pel, -15, 'couro_escuro')
    bracos(J, 1.0, 'curta', mk=1.05, fechada=True)
    v = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('vrc', 0.8, 1.1, 74, (0, 0, 63), 'madeira_clara', v, lados=8); fio('vrf', [(0, 0, 62), (3, -3, 58), (2, -5, 50)], 0.7, 'verm', v)
    rosto(cab, sobr=1.5, sobr_ang=-4, boca='sorriso', nariz=1.35, idade=2, queixo=(1.14, 1.0, 0.92)); mechas(cab, CAB, 701, comp=0.8, solto=0.15, frente=False)
    for s in (-1, 1):
        fio('bg%d' % s, [(0.6 * s, -13.8, -8), (5 * s, -13.4, -9), (9 * s, -11.6, -7), (11 * s, -10, -4)], 1.7, 'cabelo', cab)
    chapeu(cab, 'chapeu', 'verm', aba=24, copa=(12.4, 14.4, 11), cai=7, onda=3.2, ang=8)


def mariana(J):     # Mariana do Laço: laço enrolado no corpo, poncho curto listrado, trança grossa, chapéu nas costas, luva, bota alta
    pel, tr, cab = humano(J, 1.04, 0.94, busto=9.6, cano=20, cinto='couro')
    mt = J['manto'] = vazio('manto', (0, 1.0, 46), tr); pano('pon', 11, 19, 25, 'tecido_v', mt, ach=0.9, pregas=7, fundo=1.0)
    for k, m in enumerate(('areia_p', 'verm', 'areia_p')):
        pano('pf%d' % k, 15.8 + k * 1.1, 16.2 + k * 1.1, 2.0, m, mt, (0, 0, -12 - k * 4), ach=0.9, pregas=7, fundo=1.0)
    rolo('laco', tr, (-13, -6, 14), 8.4, 5, rot=(r(90), r(12), 0)); fio('laca', [(-13, -7, 6), (-10, -10, -4), (-14, -8, -10)], 1.2, 'corda', pel)
    bracos(J, 0.98, 'longa', mk=1.08)
    for l, s in LADOS:
        bracadeira(J, l, 'couro_escuro')
    c = vazio('chc', (0, 14, 36), tr, (r(78), 0, 0)); anel('cha', 11, 5.6, (0, 0, 0), 'chapeu', c, rot=(0, 0, 0)); bola('chb', 9, (0, 0, 2), 'chapeu', c, esc=(1, 1, 0.9), seg=20)
    rosto(cab, sobr=1.2, sobr_ang=8, boca='mansa', nariz=1.0, idade=0, queixo=(1.0, 1.0, 0.88)); mechas(cab, CAB, 711, comp=0.9, solto=0.12, frente=False); franja(cab, CAB, 71, n=13, baixo=8, lado=5)
    for k in range(10):
        bola('tr%d' % k, 4.4 - k * 0.22, (11 + math.sin(k) * 0.8, -3 - k * 0.5, -9 - k * 3.6), CAB[k % 3], cab, esc=(1.1, 1, 0.9), seg=12)
    anel('trf', 2.4, 1.0, (11, -8, -44), 'verm', cab)


def bitu(J):        # Seu Bitu: velho curvado de barba até o peito, manto de estrada, cajado com sino, odre no lado, turbante gasto
    pel, tr, cab = humano(J, 0.92, 0.96, cano=6, cab_y=-5); mt = J['manto'] = vazio('manto', (0, 2, 46), tr); pano('mn', 12, 20, 62, 'pano_e', mt, ach=0.88, abre=(0, 190), pregas=7, fundo=1.6, rasgo=5, semente=8); pano('mnb', 19.2, 20, 3, 'areia_p', mt, (0, 0, -46), ach=0.9, abre=(0, 190), pregas=7, fundo=1.5)
    o = vazio('odre', (-15, -4, 4), pel, (0, r(14), 0)); bola('odb', 7.2, (0, 0, -3), 'couro', o, esc=(0.8, 0.7, 1.3), seg=18); tubo('odg', 2, 1.6, 5, (0, 0, 7), 'couro_escuro', o, lados=12); tira(tr, 'couro', -1)
    bracos(J, 0.94, 'longa', mk=0.98)
    b = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('cj', 1.5, 1.8, 124, (0, 0, 101), 'madeira', b, lados=10); fio('cjg', [(0, 0, 100), (0, -4, 107), (0, -9, 105), (0, -10, 98)], 1.6, 'madeira', b); tubo('cjs', 3.4, 1.4, 5.4, (0, -10, 93), 'latao', b, lados=14); bola('cjb', 1.1, (0, -10, 90), 'ferro', b, seg=8)
    rosto(cab, sobr=1.8, sobr_ang=-14, boca='mansa', nariz=1.5, idade=3, queixo=(1.0, 1.0, 0.96)); mechas(cab, CAB, 721, comp=0.8, solto=0.2, frente=False); barba(cab, 17, 1.05, CAB, n=21); turbante(cab, 'verm', 'areia_p')


def escolta(J):     # quem você paga para guardar a carga: couro batido, ombreira só de um lado, faixa cor de tijolo, lenço no rosto, elmo de chapa
    pel, tr, cab = humano(J, 1.06, 1.08, cano=17, cinto='couro_escuro'); colete_couro(tr, 'couro_escuro', 1.04, 3); faixa_cintura(pel, 15.6, 11, 'verm', 5); tira(tr, 'couro', 1)
    bracos(J, 1.08, 'curta', mk=1.08, fechada=True); ombreira(J, 'dir', 'ferro', 9, 3)
    for l, s in LADOS:
        bracadeira(J, l, 'couro'); joelheira(J, l, 'ferro')
    rosto(cab, sobr=1.5, sobr_ang=12, boca='seria', nariz=1.2, idade=0, queixo=(1.18, 1.0, 0.92)); mechas(cab, CAB, 731, comp=0.7, solto=0.05, frente=False); mascara(cab, 'verm', 8)
    bola('elm', 15, (0, 1.4, 5.4), 'ferro', cab, esc=(1.03, 1.03, 0.92), seg=30); anel('elb', 15.4, 1.5, (0, 1, 4), 'ferro_claro', cab, rot=(r(-5), 0, 0)); caixa('eln', (3, 2, 8), (0, -14.6, 0), 'ferro_claro', cab, 0.6); caixa('elc', (2, 24, 3), (0, 1, 19), 'couro_escuro', cab, 0.6)


def balbino(J):     # Balbino Meia-Conta: o concorrente; barriga de quem come bem, casaca vinho com botão de ouro, ábaco no peito, bengala de prata, cabelo lambido, um monóculo
    pel, tr, cab = humano(J, 0.98, 1.16, barriga=13, cano=8, cinto='ouro', camisa='creme')
    J['saia'] = sa = vazio('saia', (0, 0, 11), pel); pano('csb', 16.4, 20, 26, 'vinho', sa, (0, 0, 3), ach=0.9, abre=(180, 90), pregas=5, fundo=0.8)
    pano('csc', 14.6, 17.4, 34, 'vinho', tr, (0, 0, 44), ach=0.84, abre=(180, 76), pregas=3, fundo=0.3)
    for k in range(4):
        bola('bt%d' % k, 1.3, (8.6 + k * 0.5, -13.6 - k * 0.3, 32 - k * 6), 'ouro', tr, seg=10)
    q = vazio('abaco', (-2, -16.6, 22), tr, (r(-8), 0, 0)); caixa('ab0', (17, 1.6, 1.6), (0, 0, 5.4), 'madeira', q, 0.4); caixa('ab1', (17, 1.6, 1.6), (0, 0, -5.4), 'madeira', q, 0.4)
    for k in range(5):
        x = -7 + k * 3.5; caixa('av%d' % k, (0.7, 0.8, 11), (x, 0, 0), 'ferro_claro', q, 0.1); bola('ac%d' % k, 1.7, (x, -0.4, (-2.6, 1, 3, -1, 2)[k]), ('verm', 'ouro')[k % 2], q, seg=10)
    fio('abf', [(-8, 1, 5.4), (-9, 8, 21), (9, 8, 21), (8, 1, 5.4)], 0.7, 'ouro', q)
    bracos(J, 1.06, 'longa', mat='vinho', dobra_mat='ouro', mk=1.0)
    b = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('bc', 1.3, 1.3, 78, (0, 0, 18), 'fuligem', b, lados=10); bola('bp', 3.4, (0, 0, 20), 'prata_p', b, seg=16)
    rosto(cab, sobr=1.2, sobr_ang=-16, boca='sorriso', nariz=1.3, idade=1, queixo=(1.3, 1.04, 0.92)); mechas(cab, CAB, 741, comp=0.6, solto=0, frente=False, voltas=(58, 44, 30, 16, 4), fluxo=(0.4, 1, -0.3)); franja(cab, CAB, 74, n=13, baixo=11, lado=9)
    anel('mon', 3.6, 0.7, (5, -13.4, -0.4), 'ouro', cab, rot=(r(90), 0, 0)); fio('mof', [(8.4, -12.6, -1), (10, -9, -12), (8, -6, -20)], 0.5, 'ouro', cab)
    for s in (-1, 1):
        fio('bq%d' % s, [(0.6 * s, -13.9, -8), (4 * s, -13.8, -8.6), (7 * s, -12.8, -6.6)], 1.0, 'cabelo', cab)


# ---------- quem trabalha na base ----------
def nhafilo(J):     # Nhá Filó: fia e tece; roca nas costas, novelos coloridos no cinto, óculos de aro, xale de listra, dedo com dedal
    pel, tr, cab = humano(J, 0.94, 1.0, busto=9.4, saias=(13.4, 20.4, ((0.6, 'tecido_v', 5), (0.86, 'areia_p', 4)))); pano('xl', 12.4, 19, 22, 'areia_p', tr, (0, 0, 45), ach=0.88, pregas=6, fundo=0.8)
    for k in range(3):
        pano('xf%d' % k, 15.4 + k * 1.2, 15.9 + k * 1.2, 1.7, ('verm', 'tecido_v', 'verm')[k], tr, (0, 0, 36 - k * 4.4), ach=0.88, pregas=6, fundo=0.8)
    for k in range(5):
        x, y = em_volta(16.4, 200 + k * 32, 0.86); bola('nv%d' % k, 4.4, (x, y, 6 - (k % 2) * 2), ('verm', 'azul_p', 'areia_p', 'ouro', 'tecido_v')[k], pel, seg=16); anel('nw%d' % k, 4.2, 0.6, (x, y, 6 - (k % 2) * 2), 'creme', pel, rot=(r(40 * (-1) ** k), r(30), 0))
    q = vazio('roca', (5, 13, 34), tr, (0, r(16), 0)); anel('rc0', 11, 1.3, (0, 0, 4), 'madeira', q, rot=(r(90), 0, 0)); bola('rcm', 2, (0, 0, 4), 'madeira', q, seg=10)
    for k in range(4):
        caixa('rr%d' % k, (0.9, 0.9, 21), (0, 0, 4), 'madeira_clara', q, 0.2, rot=(0, r(k * 45), 0))
    bracos(J, 0.94, 'longa', mk=0.96)
    rosto(cab, sobr=1.1, sobr_ang=-12, boca='mansa', nariz=1.2, idade=2, queixo=(1.04, 1.0, 0.9)); mechas(cab, CAB, 751, comp=0.6, solto=0.05, frente=False); franja(cab, CAB, 75, n=11, baixo=10, lado=2); bola('coq', 7, (0, 11, 13), 'cabelo', cab, seg=20); fio('agu', [(-10, 11, 17), (10, 11, 11)], 0.8, 'ouro', cab)
    for s in (-1, 1):
        anel('oc%d' % s, 3.7, 0.6, (5 * s, -13.6, -0.6), 'latao', cab, rot=(r(90), 0, 0))


def zefa(J):        # Zefa do Tacho: larga, tacho nas costas, avental manchado, colher de pau comprida, lenço amarrado, manga arregaçada, réstia de pimenta
    pel, tr, cab = humano(J, 0.96, 1.2, barriga=10, busto=11.8, saias=(15.4, 23, ((0.88, 'verm', 6),))); pano('av', 16.6, 22, 40, 'creme', J['saia'], (0, -1.3, 4), ach=0.86, abre=(180, 200), pregas=5, fundo=0.8)
    for k, (x, z, q) in enumerate(((-6, -14, 4), (5, -24, 3), (2, -8, 2.4))):
        bola('mc%d' % k, q, (x, -17.6 - abs(z) * 0.12, z), 'verm', J['saia'], esc=(1, 0.2, 0.9), seg=12)
    t = vazio('tacho', (0, 15, 26), tr, (r(80), 0, 0)); tubo('tc', 15, 11, 9, (0, 0, 0), 'cobre', t, lados=32); anel('tca', 15, 1.5, (0, 0, 4.4), 'cobre_c', t)
    for k in range(7):
        cone('pm%d' % k, 1.5, 0.2, 6, 'verm', tr, (12 - k * 0.5, -13, 32 - k * 4), (r(200), r(20 * (-1) ** k), 0))
    bracos(J, 1.14, 'curta', mk=1.12, fechada=True)
    c = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('cl', 1.3, 1.5, 70, (0, 0, 49), 'madeira_clara', c, lados=10); bola('clc', 5.4, (0, 0, 54), 'madeira_clara', c, esc=(1, 0.4, 1.3), seg=16)
    rosto(cab, sobr=1.3, sobr_ang=-4, boca='sorriso', nariz=1.2, idade=1, queixo=(1.3, 1.04, 0.94))
    for s in (-1, 1):
        bola('bc%d' % s, 3.8, (7.6 * s, -9.8, -4), 'pele_rosada', cab, esc=(1, 0.5, 0.86), seg=14)
    mechas(cab, CAB, 761, comp=0.7, solto=0.1, frente=False); lenco_cabeca(cab, 'verm')


def tiaolima(J):    # Tião Lima: ferreiro de fundo de quintal; avental de couro grosso até o joelho, uma manga só, martelo e lima no cinto, óculos na testa, barba chamuscada
    pel, tr, cab = humano(J, 1.04, 1.18, cano=12); pano('avc', 15.4, 18.4, 40, 'couro_escuro', pel, (0, -1, 14), ach=0.84, abre=(180, 190), pregas=2, fundo=0.3); caixa('avp', (19, 2, 24), (0, -11.4, 26), 'couro_escuro', tr, 1.4, rot=(r(-3), 0, 0)); fio('avt', [(-9, -10, 38), (-7, 0, 47), (7, 0, 47), (9, -10, 38)], 1.3, 'couro', tr)
    m = vazio('mart', (15, -8, 4), pel, (r(6), r(8), 0)); tubo('mt', 1.3, 1.3, 26, (0, 0, 6), 'madeira', m, lados=10); caixa('mc', (6, 12, 6), (0, 0, 7), 'ferro', m, 1); caixa('lim', (2.4, 1.2, 24), (-15, -9, -2), 'ferro_claro', pel, 0.4)
    bracos(J, 1.24, 'curta', mk=1.2, fechada=True); bracadeira(J, 'dir', 'couro', True, 6.2)
    for k in range(4):
        caixa('qm%d' % k, (3, 0.8, 1), (0.6 + (k % 2) * 2, -5.6, -5 - k * 3), 'cicat', J['cotovelo_esq'], 0.2, rot=(0, r(30 * (-1) ** k), 0))
    rosto(cab, sobr=1.6, sobr_ang=4, boca='seria', nariz=1.35, idade=1, queixo=(1.24, 1.02, 0.96)); mechas(cab, CAB, 771, comp=0.6, solto=0.05, frente=False); franja(cab, CAB, 77, n=11, baixo=11, lado=1); barba(cab, 7, 1.14, CAB, n=19); bola('bqm', 3.2, (3, -14, -14), 'fuligem', cab, seg=12)
    for s in (-1, 1):
        anel('gg%d' % s, 4.2, 1.3, (5 * s, -12.2, 8), 'latao', cab, rot=(r(72), 0, 0)); bola('gv%d' % s, 3.4, (5 * s, -12.4, 8), 'fuligem', cab, esc=(1, 0.4, 1), seg=12)
    fio('ggt', [em_volta(14.4, g, 1) + (8,) for g in range(30, 331, 30)], 1.3, 'couro_escuro', cab)


def grilo(J):       # Grilo: cata o que o deserto larga; menino crescido, perna fina, cesto maior que ele, rede de catar, joelheira de lata, cabelo espetado
    pel, tr, cab = humano(J, 1.08, 0.82, cano=4, com_gola=False)
    q = vazio('cesto', (0, 15, 28), tr); tubo('cs', 12.4, 9, 30, (0, 0, 0), 'corda', q, lados=26)
    for k in range(5):
        anel('ca%d' % k, 9.4 + k * 0.7, 1.0, (0, 0, -12 + k * 6), 'corda_e', q)
    rn = rnd(7)
    for k in range(9):
        a = k * 41; caixa('su%d' % k, (rn.uniform(3, 8), rn.uniform(1.4, 4), rn.uniform(7, 15)), (math.sin(r(a)) * 6, math.cos(r(a)) * 6, 17 + rn.uniform(0, 5)), ('ferro', 'ferrugem_p', 'cobre', 'madeira_clara')[k % 4], q, 0.6, rot=(r(rn.uniform(-24, 24)), r(rn.uniform(-24, 24)), 0))
    tira(tr, 'couro', 1); tira(tr, 'couro', -1); bracos(J, 0.84, 'curta', mk=0.94)
    for l, s in LADOS:
        joelheira(J, l, 'ferrugem_p')
    h = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('hc', 0.9, 1.1, 92, (0, 0, 75), 'madeira_clara', h, lados=8); fio('hg', [(0, 0, 74), (0, -5, 80), (0, -9, 76), (0, -8, 71)], 1.2, 'ferro', h)
    rosto(cab, sobr=1.1, sobr_ang=-6, boca='sorriso', nariz=0.95, idade=0, queixo=(0.96, 1.0, 0.84)); mechas(cab, CAB, 781, comp=1.1, solto=0.5, frente=False, fluxo=(0, 0.1, 0.9)); franja(cab, CAB, 78, n=11, baixo=8, lado=-3); caixa('crt', (4, 0.9, 1.6), (7, -12, -6), 'bandagem', cab, 0.3, rot=(0, r(20), r(26)))


# ---------- os quatro mestres dos duelos ----------
def setecortes(J):  # Dona Sete Cortes, da espada: magra e reta, casaco sem manga branco fechado, sete cicatrizes no braço, coque alto branco, faixa preta, olho fechado
    pel, tr, cab = humano(J, 1.1, 0.92, busto=7.4, cano=16, cinto='fuligem', camisa='creme'); J['saia'] = sa = vazio('saia', (0, 0, 11), pel); pano('aba', 14.6, 21, 40, 'creme', sa, (0, 0, 2), ach=0.86, abre=(180, 300), pregas=6, fundo=1.0); faixa_cintura(pel, 15.2, 12, 'fuligem', 8)
    caixa('gl1', (3, 1.4, 34), (-3.4, -9.2, 28), 'fuligem', tr, 0.5, rot=(0, r(14), 0)); caixa('gl2', (3, 1.4, 34), (3.4, -9.0, 28), 'fuligem', tr, 0.5, rot=(0, r(-14), 0)); fio('nof', [(12, -8, 11), (15, -10, 2), (13, -9, -10), (16, -10, -20)], 1.7, 'fuligem', pel)
    bracos(J, 0.94, 'curta', mat='creme', mk=1.0, fechada=True)
    for k in range(7):
        caixa('sc%d' % k, (4.4, 0.9, 0.9), (1.2, -4.4, -2 - k * 2.2), 'cicat', J['cotovelo_dir'], 0.2, rot=(0, r(12 * (-1) ** k), 0))
    rosto(cab, sobr=1.1, sobr_ang=16, boca='seria', nariz=1.1, idade=3, queixo=(0.98, 1.0, 0.94)); cicatriz(cab, -5, 0, -8, 13); mechas(cab, CAB, 791, comp=0.6, solto=0, frente=False, voltas=(58, 44, 30, 16, 4)); franja(cab, CAB, 79, n=13, baixo=11, lado=0); bola('cq', 7.4, (0, 5, 19), 'cabelo', cab, seg=20); anel('cqa', 4.6, 1.4, (0, 4, 14.6), 'fuligem', cab); fio('cqf', [(-11, 5, 22), (11, 5, 17)], 1.0, 'verm', cab)


def calado(J):      # Irmão Calado, da lança: monge enorme de hábito cortado no joelho, peito nu com cordão de contas, boca costurada pintada, cabeça raspada, faixas nos pés
    pel, tr, cab = humano(J, 1.14, 1.2, cano=3, com_gola=False, camisa='pele', cinto='corda'); J['saia'] = sa = vazio('saia', (0, 0, 11), pel); pano('hb', 16.4, 21, 32, 'pano_e', sa, (0, 0, 2), ach=0.84, pregas=7, fundo=1.1, rasgo=4, semente=6); pano('hbd', 12, 17.4, 40, 'pano_e', tr, (0, 0, 46), ach=0.8, abre=(110, 150), pregas=3, fundo=0.4)
    for k in range(17):
        g = -150 + k * 18.7; x, y = em_volta(13.6, g, 0.9); bola('ct%d' % k, 1.9, (x, y - 1.6, 42 - 10 * math.cos(r(g))), ('madeira', 'verm')[k % 4 == 0], tr, seg=10)
    bracos(J, 1.24, 'curta', mat='pele', mk=1.16, fechada=True)
    for l, s in LADOS:
        for k in range(4):
            anel('fm%s%d' % (l, k), 5.0, 1.2, (0, 0, -10 - k * 2.4), 'bandagem', J['cotovelo_' + l], rot=(r(8 * (-1) ** k), 0, 0)); anel('fp%s%d' % (l, k), 6.2, 1.3, (0, 0, -14 - k * 4), 'bandagem', J['joelho_' + l], rot=(r(8 * (-1) ** k), 0, 0))
    rosto(cab, sobr=1.7, sobr_ang=2, boca='seria', nariz=1.4, idade=1, queixo=(1.3, 1.04, 1.02)); bola('rsp', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30)
    for k in range(5):
        caixa('co%d' % k, (0.9, 0.9, 4), (-4 + k * 2, -13.4, -8.6), 'fuligem', cab, 0.2)
    caixa('ptt', (2.6, 0.9, 9), (0, -13.2, 7), 'verm', cab, 0.3, rot=(r(-24), 0, 0))


def bigorna(J):     # Zé Bigorna, do martelo e do machado: atarracado, uma ombreira feita de bigorna, barba trançada ruiva, cinto de campeão de chapa, sem manga, braço tatuado
    pel, tr, cab = humano(J, 0.9, 1.34, barriga=10, cano=16, cinto='ouro', com_gola=False, camisa='couro'); caixa('fv', (15, 3, 13), (0, -15.6, 9), 'ouro', pel, 2.4); bola('fv2', 4, (0, -17, 9), 'verm', pel, esc=(1, 0.4, 1), seg=14)
    bracos(J, 1.4, 'curta', mat='pele', mk=1.3, fechada=True)
    q = vazio('bgo', (0, 0, 4), J['ombro_esq']); caixa('bg1', (17, 15, 6), (-2, 0, 6), 'ferro', q, 1.2); cone('bg2', 4.4, 0.6, 14, 'ferro', q, (-15, 0, 6), (0, r(-90), 0), 12); caixa('bg3', (10, 11, 7), (-2, 0, 0), 'ferro_claro', q, 1.2)
    bracadeira(J, 'dir', 'ferro', False, 7.2); bracadeira(J, 'esq', 'ferro', False, 7.2)
    for k in range(3):
        anel('tt%d' % k, 7.2 - k * 0.1, 0.7, (0, 0, -7 - k * 3), 'tinta_s', J['ombro_dir'])
    rosto(cab, sobr=1.9, sobr_ang=12, boca='seria', nariz=1.6, idade=1, queixo=(1.36, 1.06, 1.0)); bola('rsp', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30); barba(cab, 9, 1.24, CAB, n=21)
    for s in (-1, 1):
        for k in range(6):
            bola('bt%d%d' % (s, k), 3.3 - k * 0.24, (5 * s, -13.6 + k * 0.4, -18 - k * 3.4), CAB[k % 3], cab, seg=12)
        anel('ba%d' % s, 2.0, 0.9, (5 * s, -11.6, -37), 'ouro', cab)


def ilda(J):        # A Cega Ilda, da adaga: venda vermelha comprida ao vento, cabelo curto cinza, roupa colada escura, duas bainhas, guizo no tornozelo, pé descalço
    pel, tr, cab = humano(J, 1.0, 0.86, busto=7.2, cano=0, cinto='couro', com_gola=False, camisa='pano_e'); colete_couro(tr, 'fuligem', 0.92, 2); faixa_cintura(pel, 13.2, 11, 'verm', 4)
    for s in (-1, 1):
        q = vazio('bn%d' % s, (13 * s, 3, 4), pel, (r(24), r(10 * s), 0)); tubo('bn1%d' % s, 2.2, 1.2, 17, (0, 0, -6), 'couro_escuro', q, lados=12); tubo('bn2%d' % s, 1.2, 1.2, 7, (0, 0, 6), 'verm', q, lados=10)
    bracos(J, 0.86, 'longa', mat='pano_e', mk=0.96)
    for l, s in LADOS:
        for k in range(5):
            anel('fx%s%d' % (l, k), 4.5, 1.0, (0, 0, -5 - k * 2.4), 'verm' if k % 2 else 'bandagem', J['cotovelo_' + l], rot=(r(8 * (-1) ** k), 0, 0))
    for k in range(6):
        a = k * 60; bola('gz%d' % k, 1.5, (math.sin(r(a)) * 5.6, math.cos(r(a)) * 5.6, -26), 'latao', J['joelho_esq'], seg=10)
    rosto(cab, sobr=1.0, sobr_ang=6, boca='mansa', nariz=1.0, idade=2, queixo=(0.96, 1.0, 0.86)); mechas(cab, CAB, 801, comp=0.8, solto=0.3, frente=False); franja(cab, CAB, 80, n=13, baixo=9, lado=4)
    tubo('vd', 14.7, 14.7, 6, (0, 0.2, 0.2), 'verm', cab, lados=36)
    for s in (-1, 1):
        fio('vp%d' % s, [(3 * s, 14, 0), (6 * s, 19, -5), (5 * s, 22, -14), (9 * s, 25, -22)], 2.0, 'verm', cab)


# ---------- a roda de aposta ----------
def rufino(J):      # Rufino Meia-Lua, dono da roda: magro de casaco comprido remendado de cartaz, cartola amassada, sino de mão, dedos cheios de anel, dente de ouro
    pel, tr, cab = humano(J, 1.12, 0.88, cano=10, cinto='verm'); mt = J['manto'] = vazio('manto', (0, 1.4, 46), tr); pano('cs', 12, 19.4, 78, 'vinho', mt, ach=0.86, abre=(0, 262), pregas=6, fundo=1.3)
    rn = rnd(9)
    for k in range(9):
        g = -110 + k * 27; x, y = em_volta(17.2, g, 0.86); caixa('cz%d' % k, (7, 1.0, 9), (x, y, -14 - (k % 3) * 17), ('creme', 'ouro', 'verm')[k % 3], mt, 0.4, rot=(0, r(rn.uniform(-16, 16)), r(-g)))
    bracos(J, 0.9, 'longa', mat='vinho', dobra_mat='ouro', mk=1.04)
    b = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('snc', 1.3, 1.3, 11, (0, 0, 3), 'madeira', b, lados=10); tubo('sns', 6.4, 2.6, 10, (0, 0, -7), 'latao', b, lados=22); bola('snb', 1.8, (0, 0, -13), 'ferro', b, seg=10)
    rosto(cab, sobr=1.2, sobr_ang=-14, boca='sorriso', nariz=1.5, idade=1, queixo=(0.96, 1.0, 1.0)); bola('dt', 0.8, (2, -13.6, -9.2), 'ouro', cab, seg=8); mechas(cab, CAB, 811, comp=1.0, solto=0.25, frente=False); barba(cab, 5, 0.7, CAB, n=9, bigode=True)
    tubo('cr1', 21, 21, 1.8, (0, 0.6, 8), 'fuligem', cab, rot=(r(4), r(7), 0), lados=34); tubo('cr2', 12.6, 13.8, 20, (2, 0.6, 18), 'fuligem', cab, rot=(0, r(12), 0), lados=30); tubo('cr3', 13.2, 13.4, 4, (0.6, 0.6, 11.4), 'verm', cab, rot=(0, r(9), 0), lados=30)


def tamanco(J):     # Tamanco, da roda: gordo e rápido, sem camisa, cinto de sumô de corda, coque, pintura branca no peito, tamanco de madeira
    pel, tr, cab = humano(J, 0.98, 1.36, barriga=16, cano=0, com_gola=False, camisa='pele', cinto='corda'); tubo('cg', 18.4, 18.4, 8, (0, 0, 9), 'corda', pel, lados=34).scale = (1, 0.84, 1)
    for k in range(7):
        g = 140 + k * 13; x, y = em_volta(18, g, 0.86); fio('cp%d' % k, [(x, y, 6), (x * 1.04, y * 1.06, -4), (x, y * 1.04, -12)], 1.4, 'corda_e', pel)
    for k in range(2):
        caixa('pt%d' % k, (3, 1.2, 22), (-6 + k * 12, -14.6, 24), 'creme', tr, 0.5, rot=(r(-10), r(-18 + k * 36), 0))
    bracos(J, 1.36, 'curta', mat='pele', mk=1.2, fechada=True)
    for l, s in LADOS:
        caixa('tm' + l, (11, 21, 4), (0, -4, -8), 'madeira', J['tornozelo_' + l], 1)
        for k in range(3):
            anel('fx%s%d' % (l, k), 5.6, 1.2, (0, 0, -12 - k * 2.6), 'bandagem', J['cotovelo_' + l])
    rosto(cab, sobr=1.4, sobr_ang=10, boca='seria', nariz=1.3, idade=0, queixo=(1.42, 1.06, 0.98))
    for s in (-1, 1):
        bola('bc%d' % s, 4.6, (8 * s, -9, -5), 'pele_rosada', cab, esc=(1, 0.6, 0.9), seg=14)
    mechas(cab, CAB, 821, comp=0.6, solto=0, frente=False, voltas=(58, 44, 30, 16, 4)); bola('cq', 5.6, (0, 5, 17.6), 'cabelo', cab, esc=(1, 1.3, 0.8), seg=18); anel('cqa', 3.4, 1.2, (0, 3, 14), 'corda', cab)


def faisca(J):      # Faísca, da roda: moça de cabelo raspado dos lados e topete vermelho, faixas nas mãos até o cotovelo, calção curto, joelheira, nariz quebrado
    pel, tr, cab = humano(J, 1.08, 0.94, busto=8.2, cano=8, com_gola=False, camisa='fuligem', cinto='ouro'); faixa_cintura(pel, 14.6, 12, 'verm', 8); fio('fz', [(-13, -9, 10), (-15, -10, 0), (-13, -9, -12)], 2.0, 'verm', pel)
    bracos(J, 1.02, 'curta', mat='pele', mk=1.18, fechada=True)
    for l, s in LADOS:
        for k in range(7):
            anel('fx%s%d' % (l, k), 4.9, 1.15, (0, 0, -3 - k * 2.4), 'bandagem', J['cotovelo_' + l], rot=(r(9 * (-1) ** k), 0, 0))
        joelheira(J, l, 'couro_escuro')
    rosto(cab, sobr=1.4, sobr_ang=15, boca='seria', nariz=1.2, idade=0, queixo=(1.1, 1.0, 0.92)); caixa('ncu', (8, 1, 2), (0, -14.4, -3), 'bandagem', cab, 0.4); bola('rsp', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30)
    for k in range(11):
        a = -0.7 + k * 0.2; fio('tp%d' % k, [(math.sin(k * 2.1) * 3, math.sin(a) * 13, math.cos(a) * 13), (math.sin(k * 1.7) * 4, math.sin(a) * 18, math.cos(a) * 20), (math.sin(k) * 4, math.sin(a) * 20 + 4, math.cos(a) * 23)], 2.4 - 0.05 * k, CAB[k % 3], cab)
    caixa('ptl', (2, 0.9, 7), (-7, -11.6, -4), 'verm', cab, 0.3, rot=(0, 0, r(-28)))


def H(pele, funda, iris, cab, claro, esc, **k):
    return {'pele': pele, 'pele_funda': funda, 'iris': iris, 'cabelo': cab, 'cabelo_claro': claro, 'cabelo_escuro': esc, **k}


CORES = {
    'juvenal': H('#a86a46', '#76482e', '#4a3218', '#3a2a22', '#5c463a', '#241a16', camisa='#c8b48c', camisa_clara='#e0d0ac', calca='#5a4a3a', chapeu='#8a6a42'),
    'mariana': H('#8e5638', '#623a26', '#3a5a3a', '#2a1a16', '#4c342c', '#1a100e', camisa='#b89a70', camisa_clara='#d4ba90', calca='#4a3c34', chapeu='#9a7446', tecido_v='#8a4a34'),
    'bitu': H('#9a6a4c', '#6a4632', '#6a7a8a', '#d6d0c4', '#f2ece0', '#a49e92', camisa='#8a7a60', camisa_clara='#a89878', calca='#5e5040', pano_e='#6a5a44'),
    'escoltasua': H('#a87452', '#784e36', '#4a3a24', '#2a221e', '#483c36', '#1a1412', camisa='#7a6a54', camisa_clara='#988870', calca='#4a4238'),
    'balbino': H('#d0a078', '#9c7250', '#4a5a3a', '#241c1a', '#463a36', '#141010', pele_rosada='#d88a70', calca='#2e2a2c', camisa='#e4d8bc', camisa_clara='#f4ecd8'),
    'nhafilo': H('#94603e', '#68402a', '#3a2a1a', '#b8b0a8', '#dcd6ce', '#88827c', camisa='#6a5a7a', camisa_clara='#8a7a9a', calca='#5a4a6a', saia='#5a4a6a', saia_c='#6e5e80'),
    'zefa': H('#7a4a30', '#523020', '#2e2014', '#1e1816', '#3e3430', '#120e0c', pele_rosada='#a86248', camisa='#c08a4a', camisa_clara='#d8a868', calca='#8a5a34', saia='#8a5a34', saia_c='#a06c40'),
    'tiaolima': H('#8a5a40', '#5e3c2a', '#5a4a2a', '#4a3024', '#6e4c3a', '#2e1e18', camisa='#8a8272', camisa_clara='#a49c8a', calca='#4a443c'),
    'grilo': H('#b07c56', '#7e563c', '#4a6a3a', '#6a4a2a', '#90683e', '#46301c', camisa='#9a9a6a', camisa_clara='#b6b688', calca='#6e5a44'),
    'setecortes': H('#c49a78', '#906c52', '#5a6a72', '#e4e0da', '#fbf8f2', '#b2aea8', calca='#3a3436', camisa='#e6dcc8', camisa_clara='#f6f0e2'),
    'calado': H('#8e5e42', '#623e2c', '#3a2a1c', '#3a2a22', '#584640', '#241a18', raspado='#6e4632', calca='#5e5040', pano_e='#7a5a34', camisa='#8e5e42'),
    'bigorna': H('#c08a68', '#8e6048', '#4a6a7a', '#a84e22', '#cc7038', '#74341a', raspado='#a87454', calca='#4a4038', camisa='#6a4a30', camisa_clara='#84603e'),
    'ilda': H('#a87a5c', '#785440', '#d8d8d0', '#8e8a8c', '#b6b2b4', '#646064', calca='#2e2a30', camisa='#3e3a42', camisa_clara='#56505a', pano_e='#3e3a42'),
    'rufino': H('#b88a66', '#865f46', '#7a5a1c', '#2e2628', '#4e4446', '#1c1618', camisa='#d8c8a0', camisa_clara='#ece0c0', calca='#3a3236'),
    'tamanco': H('#b8845e', '#845a40', '#2e2014', '#1a1614', '#363030', '#0e0c0b', pele_rosada='#cc8468', calca='#6a3a30', camisa='#b8845e'),
    'faisca': H('#9e6a4a', '#6e4632', '#7a8a3a', '#b8321e', '#e05a34', '#7e1e14', raspado='#5a3a2c', calca='#3a3440', camisa='#2e2a30'),
}
G17 = {'verm_claro': '#cc6248', 'tecido_v_claro': '#9a7858', 'bota': '#4a3428', 'saia': '#6a5a4a', 'lona': '#c0a878', 'tecido_v': '#7a5a3c', 'verm': '#b0442e', 'areia_p': '#dcc698', 'pano_e': '#6a5a44', 'creme': '#e6dcc4', 'vinho': '#6e2a34', 'ouro': '#d8a83e', 'azul_p': '#4a6e94', 'fuligem': '#2c282a', 'cobre': '#b06a3c', 'cobre_c': '#d89058', 'corda': '#c0a06a', 'corda_e': '#94784c', 'tinta_s': '#2e4a5a',
       'bandagem': '#ded2ba', 'cicat': '#d8a48c', 'latao': '#c89c48', 'ferrugem_p': '#8a5232', 'prata_p': '#c4ccd4', 'madeira_clara': '#b8925c', 'ferro': '#5e6068', 'ferro_claro': '#9a9ea8', 'couro_escuro': '#4a3222', 'couro_c': '#96683e'}
NOVOS = {
    'juvenal': (juvenal, AP(jeito_calca(2, 0.9, m_bengala)), QB, ANDA),
    'mariana': (mariana, jeito_calca(1, 1.0), QA, ANDA),
    'bitu': (bitu, AP(jeito_calca(8, 0.65, m_bengala)), QB, ANDA),
    'escoltasua': (escolta, jeito_calca(3, 1.0), QL, None),
    'balbino': (balbino, AP(jeito_calca(-2, 0.75, m_bengala)), QA, ANDA),
    'nhafilo': (nhafilo, jeito_saia(5, 0.6), QA, ANDA),
    'zefa': (zefa, AP(jeito_saia(1, 0.65, m_bengala)), QB, ANDA),
    'tiaolima': (tiaolima, jeito_calca(3, 0.9), QA, ANDA),
    'grilo': (grilo, AP(jeito_calca(4, 1.1, m_bengala)), QB, ANDA),
    'setecortes': (setecortes, jeito_calca(1, 0.95), QL, None),
    'calado': (calado, jeito_calca(2, 0.9), (230, 262, 115, 226), None),
    'bigorna': (bigorna, jeito_calca(4, 0.8), (230, 256, 115, 222), None),
    'ilda': (ilda, jeito_calca(5, 1.05), QL, None),
    'rufino': (rufino, AP(jeito_calca(3, 0.9, m_bengala)), QB, ANDA),
    'tamanco': (tamanco, jeito_calca(3, 0.8), (230, 256, 115, 222), None),
    'faisca': (faisca, jeito_calca(4, 1.1), QL, None),
}
if __name__ == '__main__':
    F.METAL.update({'ouro', 'cobre_c', 'prata_p'})
    roda(NOVOS, CORES, G17)
