"""Rahal: décimo quinto grupo do elenco com cara própria: a gente da Vila Queimada (Cinzas) e do Porto Seco (Baía Seca), mais o
Desmanchador e o Craca. Mesmo jeito do gente14.py.

    python3 gente15.py olinda --amostras=11 | python3 gente15.py lista
"""
import math
import random
import sys

import gente11 as K  # noqa: F401
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, mechas, pano, r, rosto, tubo, vazio  # noqa: E402,F401
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia, m_junta  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, bolsa, humano, lenco_cabeca, tira  # noqa: E402
from gente5 import bracadeira, capuz, cicatriz, colete_couro, corrente, joelheira, mascara, ombreira, peitoral  # noqa: E402
from gente7 import QA, QB  # noqa: E402
from gente13 import m_bengala, m_caixa, m_cesto, m_luneta, rolo  # noqa: E402
from gente14 import AP, QL, peixe, rede, roda  # noqa: E402

rnd = random.Random


def cinza_em(pai, n, raio, z0, z1, sem, mat='cinza', ach=0.8):
    """Manchas de cinza na roupa."""
    q = rnd(sem)
    for k in range(n):
        g, z = q.uniform(0, 360), q.uniform(z0, z1); x, y = em_volta(raio, g, ach); bola('cz%d_%d' % (sem, k), q.uniform(1.3, 3.0), (x, y, z), mat, pai, esc=(1, 0.5, 0.8), seg=8)


# ---------- As Cinzas: a Vila Queimada ----------
def olinda(J):      # Olinda: padeira; braço de quem amassa, touca branca queimada na ponta, pá de forno comprida, farinha até o cotovelo, avental xadrez
    pel, tr, cab = humano(J, 0.96, 1.12, barriga=8, busto=11.4, saias=(14.6, 22.6, ((0.86, 'cinza', 6),)))
    pano('ave', 15.8, 21.6, 42, 'pano_claro', J['saia'], (0, -1.3, 4), ach=0.86, abre=(180, 214), pregas=5, fundo=0.9)
    for k in range(4):
        pano('avx%d' % k, 16.6 + k * 1.3, 16.8 + k * 1.3, 1.8, 'brasa_e', J['saia'], (0, -1.5, -2 - k * 9), ach=0.86, abre=(180, 216), pregas=5, fundo=0.9)
    caixa('avp', (16, 2, 18), (0, -13.6, 26), 'pano_claro', tr, 1.2, rot=(r(-6), 0, 0)); faixa_cintura(pel, 16.6, 13, 'brasa_e', 4)
    bracos(J, 1.1, 'curta', mk=1.12, fechada=True)
    for l, s in LADOS:
        tubo('far' + l, 5.6, 4.6, 12, (0, 0, -5), 'pano_claro', J['cotovelo_' + l], lados=18)
    p = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('pac', 1.3, 1.4, 132, (0, 0, 50), 'madeira_clara', p, lados=10); bola('pap', 9, (0, 0, 58), 'madeira', p, esc=(1, 0.2, 1.25), seg=20); bola('pao', 5, (0, -2.4, 60), 'pao', p, esc=(1.2, 0.6, 0.8), seg=16)
    rosto(cab, sobr=1.2, sobr_ang=-6, boca='sorriso', nariz=1.15, idade=1, queixo=(1.26, 1.02, 0.9))
    for s in (-1, 1):
        bola('boch%d' % s, 3.8, (7.8 * s, -9.8, -4), 'pele_rosada', cab, esc=(1, 0.5, 0.86), seg=14)
    mechas(cab, CAB, 401, comp=0.7, solto=0.1, frente=False); franja(cab, CAB, 41, n=13, baixo=8.6, lado=4)
    tubo('tof', 14.6, 14.8, 5, (0, 0.6, 9.4), 'pano_claro', cab, lados=32); bola('tot', 15.6, (0, 2.4, 14.6), 'pano_claro', cab, esc=(1.04, 1, 0.62), seg=28); bola('toq', 6.4, (8, 6, 20), 'cinza', cab, esc=(1.2, 1, 0.5), seg=16)


def benedito(J):    # Benedito Sineiro: alto e magro, surdo de um lado, colete com sininhos, corda de sino enrolada no corpo, badalo de ferro nas costas, barba branca queimada
    pel, tr, cab = humano(J, 1.1, 0.94, cab_y=-3); colete_couro(tr, 'azul_f', 0.98, 0)
    fio('cda', [(-9, -9, 44), (0, -11, 34), (10, -9, 20), (6, 9.6, 14), (-6, 10.4, 28), (-9, 8, 42)], 2.2, 'corda', tr); fio('cda2', [(-10.4, -8, 40), (-2, -11.4, 29), (9, -9.6, 14), (6, 10.4, 10), (-7, 11, 23), (-10, 8, 38)], 2.2, 'corda_e', tr)
    for k in range(6):
        x = -9.6 + k * 3.8; tubo('sn%d' % k, 2.6, 1.0, 4.6, (x, -13.4, 9 + (k % 2) * 1.6), 'latao', pel, lados=14); bola('sb%d' % k, 0.9, (x, -13.4, 4 + (k % 2) * 1.6), 'ferro', pel, seg=8)
    b = vazio('badalo', (2, 12, 32), tr, (0, r(28), 0)); tubo('bdc', 1.8, 2.4, 40, (0, 0, 18), 'ferro', b, lados=12); bola('bdb', 6.4, (0, 0, -24), 'ferro', b, esc=(1, 1, 1.2), seg=18); anel('bda', 3.6, 1.2, (0, 0, 21), 'ferro_claro', b, rot=(r(90), 0, 0))
    bracos(J, 0.96, 'longa', mk=1.04)
    rosto(cab, sobr=1.8, sobr_ang=-10, boca='mansa', nariz=1.6, idade=3, queixo=(1.0, 1.02, 1.0)); mechas(cab, CAB, 411, comp=0.9, solto=0.2, frente=False, voltas=(30, 16, 4)); barba(cab, 12, 1.0, CAB, n=19); bola('bqm', 3.4, (0, -14.4, -22), 'fuligem', cab, seg=12)
    tubo('orf', 5.0, 5.0, 3, (13.6, 0.6, -1), 'pano_sujo', cab, rot=(0, r(90), 0), lados=16); fio('orc', [em_volta(14.8, g, 1) + (1 + 9 * math.cos(r(g - 180)) * 0.5,) for g in range(60, 301, 24)], 1.0, 'pano_sujo', cab)
    bola('gor', 14.6, (0, 2, 8), 'azul_f', cab, esc=(1.02, 1, 0.66), seg=26); anel('gob', 14.6, 1.6, (0, 1.4, 7), 'latao', cab)


def ferrao(J):      # Ferrão: soldado que largou o Forte; farda sem a insígnia, um braço de placa e o outro nu, manto de cobertor, elmo pendurado na cintura, olho de quem não dorme
    pel, tr, cab = humano(J, 1.02, 1.12, cano=18, cinto='ferro'); peitoral(tr, 'ferrugem_p', 1.04); caixa('ins', (9, 1.2, 9), (4, -11, 32), 'ferro_claro', tr, 1.0, rot=(0, r(45), 0)); caixa('inr', (10, 1.4, 1.6), (4, -11.6, 32), 'fuligem', tr, 0.4, rot=(0, r(38), 0))
    J['manto'] = mt = vazio('manto', (0, 1.6, 46), tr); pano('cob', 12, 21, 58, 'cobertor', mt, ach=0.86, abre=(0, 176), pregas=7, fundo=1.6, rasgo=6, semente=5); pano('cobl', 17.4, 18, 3, 'pano_claro', mt, (0, 0, -36), ach=0.88, abre=(0, 176), pregas=7, fundo=1.4)
    bracos(J, 1.1, 'curta', mk=1.08, fechada=True); ombreira(J, 'dir', 'ferrugem_p', 9, 3); bracadeira(J, 'dir', 'ferrugem_p')
    for l, s in LADOS:
        joelheira(J, l, 'ferrugem_p')
    h = vazio('elmo', (-17, -3, -2), pel, (r(10), r(-16), 0)); bola('elb', 8.4, (0, 0, 0), 'ferro', h, esc=(1, 1, 0.86), seg=22); anel('ela', 8.8, 1.2, (0, 0, -2.6), 'ferrugem_p', h); caixa('elc', (1.6, 14, 4), (0, 0, 7), 'ferrugem_p', h, 0.4)
    rosto(cab, sobr=1.6, sobr_ang=2, boca='seria', nariz=1.2, idade=1, queixo=(1.24, 1.02, 0.96)); cicatriz(cab, 5, 4, -16, 12); mechas(cab, CAB, 421, comp=0.6, solto=0.02, frente=False); franja(cab, CAB, 42, n=13, baixo=9.6, lado=2); barba(cab, 2, 1.12, CAB, n=17, volume=8.2, bigode=False)
    for s in (-1, 1):
        caixa('olh%d' % s, (4.4, 0.9, 1.6), (4.9 * s, -11.9, -2.6), 'cinza', cab, 0.3, rot=(0, r(-8 * s), r(14 * s)))


def zita(J):        # Zita: devedora fugida; vestido de saco com número riscado, argola quebrada no tornozelo, trouxa nas costas, turbante de trapo, menina nos olhos
    pel, tr, cab = humano(J, 0.98, 0.88, busto=7.6, saias=(12.4, 17.4, ((0.9, 'cinza', 5),), 5), camisa='saco', com_gola=False)
    J['saia'].name = 'saia'; pano('saq', 13.4, 17.8, 40, 'saco', J['saia'], (0, 0, 2), ach=0.82, pregas=6, fundo=0.8, rasgo=6, semente=3)
    for k, (x, a) in enumerate(((-5, 0), (-1, 0), (4, 90))):      # o número, riscado
        caixa('nu%d' % k, (1.4, 1, 8), (x, -9.4, 32), 'fuligem', tr, 0.2, rot=(0, r(a), 0))
    caixa('nur', (18, 1.2, 1.6), (0, -10, 32), 'brasa_e', tr, 0.4, rot=(0, r(-18), 0)); fio('cin', [em_volta(13.6, g, 0.82) + (12,) for g in range(0, 361, 24)], 1.4, 'corda', pel)
    anel('arg', 5.6, 1.6, (0, 0, -27), 'ferro', J['joelho_esq']); corrente(J['joelho_esq'], [(5, -2, -28), (9, -4, -33)], 'ferro', 1.4)
    t = vazio('trouxa', (0, 13, 28), tr); bola('trb', 10.4, (0, 0, 0), 'cobertor', t, esc=(1.1, 0.86, 1), seg=22); fio('trn', [(-6, -4, 9), (0, 0, 13), (6, -4, 9)], 2.2, 'cobertor', t); fio('tra', [(-7, -22, 12), (0, -23, 2), (8, -22, -10), (9, -4, -6)], 1.5, 'corda', t)
    bracos(J, 0.88, 'curta', mat='saco', dobra_mat='saco', mk=0.94)
    for l, s in LADOS:
        anel('mar' + l, 4.4, 1.3, (0, 0, -16), 'cicat', J['cotovelo_' + l])
    rosto(cab, sobr=1.0, sobr_ang=-12, boca='mansa', nariz=1.0, idade=0, queixo=(1.0, 1.0, 0.86)); mechas(cab, CAB, 431, comp=0.6, solto=0, frente=False, voltas=(16, 4))
    bola('tur', 15, (0, 2, 5.4), 'brasa_e', cab, esc=(1.02, 1, 0.98), seg=28)
    for k in range(5):
        anel('tuv%d' % k, 14.6 - k * 1.2, 2.4, (0, 1.6, 8 + k * 2.6), ('brasa_e', 'cobertor')[k % 2], cab, rot=(r(8 - k * 4), r(10 * (-1) ** k), 0))
    fio('tup', [(8, 10, 12), (15, 12, 6), (14, 10, -6)], 2.4, 'brasa_e', cab)


def caco(J):        # Caco: o marido da Zita; enorme e assustado, camisa rasgada sem manga, corrente ainda na cintura, um sapato de cada cor, mão enfaixada, cabeça raspada
    pel, tr, cab = humano(J, 1.08, 1.24, cano=9, com_gola=False, camisa='saco', cab_y=-5)
    pano('ras', 14.8, 17, 12, 'saco', pel, (0, 0, 14), ach=0.8, pregas=6, fundo=0.8, rasgo=8, semente=11); cinza_em(tr, 16, 15.4, 4, 38, 7, 'fuligem', 0.66)
    corrente(pel, [(-15, -8, 9), (-5, -14, 5), (6, -14, 5), (15, -8, 9)], 'ferro', 1.9); caixa('cad', (7, 3, 8), (0, -15.4, -1), 'ferro', pel, 1.2); fio('cdg', [(-2.4, -15.4, 3), (0, -15.4, 7), (2.4, -15.4, 3)], 1.0, 'ferro_claro', pel)
    bracos(J, 1.26, 'curta', mat='saco', mk=1.22)
    for k in range(5):
        anel('fxm%d' % k, 5.0, 1.4, (0, 0, -9 - k * 2.6), 'bandagem', J['cotovelo_esq'], rot=(r(9 * (-1) ** k), 0, 0))
    caixa('sap', (10.6, 19, 8), (0, -4, -5.6), 'cobertor', J['tornozelo_dir'], 3)
    rosto(cab, sobr=1.6, sobr_ang=-20, boca='seria', nariz=1.5, idade=1, queixo=(1.36, 1.04, 1.04)); bola('rsp', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30); barba(cab, 3, 1.2, CAB, n=17, bigode=False)
    for k in range(3):
        caixa('pnt%d' % k, (3.4, 0.9, 0.9), (7 + k * 0.6, -10.6 + k, 8 - k * 2.4), 'cicat', cab, 0.2, rot=(0, r(30), r(30)))


def cisca(J):       # Vó Cisca: peneira a cinza atrás de prego; curvada, peneira redonda nas mãos, ímã de ferradura no pescoço, saia de couro, três óculos na testa, coque de arame
    pel, tr, cab = humano(J, 0.82, 0.9, busto=7, cab_y=-8, saias=(13, 21, ((0.7, 'couro_escuro', 3), (0.92, 'cinza', 6))))
    pano('mante', 11.4, 19.4, 26, 'cobertor', tr, (0, 0, 46), ach=0.86, abre=(0, 52), pregas=7, fundo=1.2, rasgo=5, semente=8); cinza_em(J['saia'], 15, 17, -40, -14, 9)
    f = [(-5, 0, 0), (-5, 0, 7), (0, 0, 10), (5, 0, 7), (5, 0, 0)]; im = vazio('ima', (0, -13.4, 27), tr, (r(180), 0, 0)); fio('imf', f, 1.9, 'brasa_c', im)
    for s in (-1, 1):
        caixa('imp%d' % s, (4, 3.6, 4), (5 * s, 0, -1), 'ferro_claro', im, 0.5); fio('imc%d' % s, [(3 * s, -12, 35), (8 * s, -7, 44)], 0.7, 'corda', tr)
    for k in range(5):
        tubo('prg%d' % k, 0.5, 0.5, 6, (-6 + k * 3, -14, 31 + (k % 2)), 'ferro', tr, rot=(r(20), r(-40 + k * 22), 0), lados=6)
    bracos(J, 0.88, 'longa', mk=0.94, fechada=True)
    pe = vazio('peneira', (6, -9, -6), J['punho_esq'], (r(64), 0, 0)); tubo('peb', 13, 13, 5, (0, 0, 0), 'madeira_clara', pe, lados=30); tubo('pef', 12, 12, 5.6, (0, 0, 0.2), 'cinza', pe, lados=30)
    rosto(cab, sobr=1.2, sobr_ang=-4, boca='sorriso', nariz=1.8, idade=3, queixo=(0.94, 1.1, 0.84)); mechas(cab, CAB, 451, comp=0.9, solto=0.35, frente=False); franja(cab, CAB, 45, n=11, baixo=10, lado=3)
    for k in range(3):
        for s in (-1, 1):
            anel('oc%d%d' % (k, s), 3.7, 0.9, (4.6 * s, -13.4 + k * 2.4, 8.4 + k * 4.4), ('latao', 'cobre', 'ferro')[k], cab, rot=(r(66 - k * 14), 0, 0)); bola('ov%d%d' % (k, s), 3.1, (4.6 * s, -13 + k * 2.4, 8.4 + k * 4.4), 'vidro', cab, esc=(1, 0.3, 1), seg=12)
    bola('coq', 6.4, (0, 9, 14), 'cabelo', cab, seg=18)
    for k in range(4):
        fio('ar%d' % k, [(0, 9, 14), (-9 + k * 6, 13, 19 + (k % 2) * 3), (-14 + k * 9, 14, 22)], 0.6, 'cobre', cab)


def dalvo(J):       # Dalvo Carvoeiro: preto de carvão, sem camisa por baixo do avental de couro, cesto de carvão nas costas, luvões, fole na cintura, dentes muito brancos, lenço na testa
    pel, tr, cab = humano(J, 1.0, 1.16, cano=15, camisa='pele', com_gola=False, cinto='couro_escuro')
    J['avental'] = av = vazio('avental', (0, 0, 11), pel); pano('ave', 15.6, 18.6, 46, 'couro_c', av, (0, -0.8, 0), ach=0.84, abre=(180, 200), pregas=3, fundo=0.6, rasgo=4, semente=6); caixa('avp', (18, 2.2, 24), (0, -9.8, 24), 'couro_c', tr, 1.6)
    for s in (-1, 1):
        fio('ava%d' % s, [(8 * s, -9.4, 34), (9 * s, -6, 43), (3 * s, 8, 42), (-9 * s, 9, 18)], 1.3, 'couro_escuro', tr)
    ce = vazio('cesto', (0, 14, 26), tr); tubo('cec', 11.4, 8.6, 30, (0, 0, 14), 'palha_escura', ce, lados=22)
    for k in range(4):
        anel('ce%d' % k, 11.6 - k * 0.8, 1.0, (0, 0, 12 - k * 7.6), 'madeira', ce)
    q = rnd(4)
    for k in range(15):
        caixa('cv%d' % k, (5.4, 5, 5.4), (q.uniform(-7.4, 7.4), q.uniform(-7, 7), 15 + q.uniform(0, 5)), ('carvao', 'fuligem')[k % 2], ce, 1.0, rot=(q.random() * 3, q.random() * 3, 0))
    for k, (x, y) in enumerate(((3, -8), (-4, -7), (0, 1))):
        bola('bz%d' % k, 1.7, (x, y, 20), 'brasa_c', ce, seg=8)
    bracos(J, 1.16, 'curta', mat='pele', mk=1.0, fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 7.6, 6.0, 13, (0, 0, -9), 'couro_escuro', J['cotovelo_' + l], lados=20)
    fo = vazio('fole', (-17, -4, -1), pel, (0, r(8), 0)); caixa('foa', (4, 11, 15), (-3, 0, 0), 'madeira', fo, 1.4); caixa('fob', (4, 11, 15), (3.4, 0, 0), 'madeira', fo, 1.4); caixa('fom', (5, 9, 12), (0, 0, 0), 'brasa_e', fo, 1.2); tubo('fop', 1.8, 1.0, 9, (0, 0, -8), 'latao', fo, lados=10)
    rosto(cab, sobr=1.4, sobr_ang=2, boca='sorriso', nariz=1.4, idade=0, queixo=(1.22, 1.02, 0.96)); mechas(cab, CAB, 461, comp=0.6, solto=0.1, frente=False); tubo('lct', 14.7, 14.8, 5, (0, 0.6, 7.6), 'brasa_e', cab, lados=30); fio('lcp', [(-3, 15, 7), (-7, 18, 2), (-6, 18, -8)], 1.9, 'brasa_e', cab)


def grauna(J):      # Graúna: saiu da corrente sozinha; braço de ferreiro, marreta curta no cinto, corrente partida enrolada no punho como luva, metade da cabeça raspada, trança com argolas
    pel, tr, cab = humano(J, 1.04, 1.12, busto=9.4, cano=17, cinto='ferro', com_gola=False); colete_couro(tr, 'fuligem', 1.06, 3)
    bracos(J, 1.2, 'curta', mat='pele', mk=1.14, fechada=True)
    for k in range(7):
        anel('cr%d' % k, 5.8 - k * 0.12, 1.3, (0, 0, -3 - k * 2.0), ('ferro_claro', 'ferro')[k % 2], J['cotovelo_dir'], rot=(r(14 * (-1) ** k), r(8), 0))
    corrente(J['cotovelo_dir'], [(5, 0, -4), (8, 2, -12), (6, 3, -20)], 'ferro_claro', 1.5); bracadeira(J, 'esq', 'couro')
    for l, s in LADOS:
        joelheira(J, l, 'ferro'); anel('mrc' + l, 7.8, 1.0, (0, 0, -9), 'cicat', J['ombro_' + l])
    m = vazio('marreta', (17.4, 1, 0), pel, (r(6), r(12), 0)); tubo('mrb', 1.5, 1.6, 26, (0, 0, 5), 'madeira_clara', m, lados=10); caixa('mrf', (8, 15, 8), (0, 0, 6), 'ferro', m, 1.4)
    fio('cla', [(-7, -9, 43), (0, -12, 35), (7, -9, 43)], 0.9, 'corda', tr); anel('clb', 3.4, 1.1, (0, -13, 32), 'ferro_claro', tr, rot=(r(84), 0, 0))
    rosto(cab, sobr=1.5, sobr_ang=12, boca='seria', nariz=1.2, idade=0, queixo=(1.16, 1.02, 0.94)); bola('rsp', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30); cicatriz(cab, -6, 2, -14, 10)
    for i in range(5):       # tranças rentes, de um lado só
        fio('tr%d' % i, [(1 + i * 2.6, -13.4 + i * 1.0, 7.4 - i * 0.6), (2 + i * 3, -6, 14.8 - i * 1.4), (3 + i * 2.8, 5, 15 - i * 1.5), (5 + i * 1.6, 14, 6 - i)], 1.9, CAB[i % 3], cab)
    for k in range(10):
        bola('trc%d' % k, 4.0 - k * 0.2, (9 + (k % 2) * 1.2, 14 - min(k, 4) * 2.2, 3 - k * 3.6), CAB[k % 3], cab, esc=(1.1, 1, 0.8), seg=14)
        if k in (3, 6, 9):
            anel('tra%d' % k, 3.6 - k * 0.16, 0.9, (9.4, 14 - min(k, 4) * 2.2, 1.4 - k * 3.6), 'ferro_claro', cab)


def rebite(J):      # O Desmanchador: um Casco montado de pedaço dos outros; braço de guindaste enorme, três olhos de lente, colar de placas com nome, serra no antebraço, manto de lona
    from heroi import corpo_casco
    pel, tr, cab = corpo_casco(J); F.GRUPO[0] = None
    pano('lona', 13, 23, 60, 'cobertor', tr, (0, 2, 46), ach=0.86, abre=(0, 190), pregas=6, fundo=1.6, rasgo=9, semente=6)
    caixa('pla', (30, 21, 20), (0, 0, 32), 'ferrugem_p', tr, 4)
    for s in (-1, 1):
        for k in range(3):
            bola('rb%d%d' % (s, k), 1.7, (12 * s, -10.8, 25 + k * 7), 'ferro_claro', tr, seg=10)
    for k in range(9):          # as placas de quem ele desmontou
        x, y = em_volta(17, -76 + k * 19, 0.8); caixa('nm%d' % k, (5, 1, 6.6), (x, y - 0.6, 20 - abs(4 - k) * -1.2), ('latao', 'ferro_claro', 'cobre')[k % 3], tr, 0.6, rot=(0, r((k % 3 - 1) * 14), r(-76 + k * 19))); caixa('nn%d' % k, (3, 1.4, 1), (x, y - 1, 21 - abs(4 - k) * -1.2), 'fuligem', tr, 0.2, rot=(0, 0, r(-76 + k * 19)))
    om, co = J['ombro_dir'], J['cotovelo_dir']
    bola('gom', 13, (3, 0, 2), 'brasa_e', om, esc=(1, 1.1, 0.9), seg=24); tubo('gob', 8.6, 7.6, 22, (1, 0, -4), 'brasa_e', om, lados=20); tubo('goa', 9.4, 10.6, 18, (0, 0, -4), 'ferro', co, lados=20)
    for k in range(3):
        a = k * 120; x, y = em_volta(8, a); fio('gar%d' % k, [(x, y, -20), (x * 1.5, y * 1.5, -28), (x * 0.5, y * 0.5, -36)], 2.4, 'ferro_claro', co)
    tubo('pis', 2, 2, 24, (10, 0, -8), 'ferro_claro', om, lados=12)
    sr = vazio('serra', (-4, -8, -9), J['cotovelo_esq'], (r(90), 0, 0)); tubo('srd', 9.6, 9.6, 1.4, (0, 0, 0), 'ferro_claro', sr, lados=30)
    for k in range(14):
        x, y = em_volta(10, k * 25.7); cone('srt%d' % k, 1.6, 0.2, 3.4, 'ferro_claro', sr, (x, y, -0.7), (r(90), 0, r(k * 25.7)), 4)
    for k, (x, z, q) in enumerate(((-5, 2, 4.4), (5.4, 1, 3.2), (1.4, 8.6, 2.6))):
        tubo('lt%d' % k, q + 0.9, q + 0.9, 6, (x, -13, z), 'ferro', cab, rot=(r(90), 0, 0), lados=18); bola('lv%d' % k, q, (x, -16.4, z), 'olho_r', cab, esc=(1, 0.4, 1), seg=14)
    caixa('mdx', (15, 9, 6), (0, -8, -11), 'ferrugem_p', cab, 1.6)
    for k in range(6):
        caixa('dn%d' % k, (1.6, 1.4, 4), (-6 + k * 2.4, -12.8, -8), 'ferro_claro', cab, 0.3)
    fio('ant', [(9, 4, 12), (12, 6, 22), (9, 8, 30)], 0.8, 'ferro', cab); bola('anb', 1.8, (9, 8, 30), 'olho_r', cab, seg=10)


# ---------- A Baía Seca: Porto Seco ----------
def estopa(J):      # Mestra Estopa: manda no desmanche; quadrada, macacão com remendo de vela, capacete de sino de mergulho aberto, apito, prancheta de zinco, voz de navio
    pel, tr, cab = humano(J, 0.94, 1.2, busto=11, barriga=7, cano=15, cinto='couro', camisa='camisa')
    caixa('mac', (27, 18.6, 26), (0, 0, 19), 'calca', tr, 7, dobra=0.7)
    for s in (-1, 1):
        fio('alc%d' % s, [(7 * s, -10.6, 30), (9 * s, -9, 42), (6 * s, 8, 42), (6 * s, 10.4, 28)], 2.0, 'calca', tr); bola('bta%d' % s, 1.7, (7 * s, -11.6, 30), 'latao', tr, seg=10)
    caixa('rem', (9, 1.4, 9), (-6, -10, 16), 'vela', tr, 0.6, rot=(0, r(8), 0)); caixa('bol', (12, 1.6, 8), (3, -10.2, 24), 'azul_m', tr, 0.8); fio('api', [(-6, -9, 42), (0, -13, 33), (6, -9, 42)], 0.7, 'corda', tr); tubo('apt', 1.5, 1.5, 6, (0, -13.4, 33), 'latao', tr, rot=(0, r(90), 0), lados=10)
    bracos(J, 1.2, 'dobrada', mk=1.14, fechada=True); pr = vazio('pran', (0, -5, -8), J['punho_esq'], (r(-20), 0, 0)); caixa('prc', (2, 15, 19), (0, 0, 0), 'zinco', pr, 0.6); caixa('prp', (1, 12, 15), (-1.6, 0, -0.6), 'pano_claro', pr, 0.3)
    for l, s in LADOS:
        joelheira(J, l, 'couro_c')
    rosto(cab, sobr=1.6, sobr_ang=8, boca='sorriso', nariz=1.4, idade=1, queixo=(1.34, 1.04, 0.96)); mechas(cab, CAB, 501, comp=0.8, solto=0.1, frente=False, voltas=(30, 16, 4)); franja(cab, CAB, 51, n=12, baixo=7.4, lado=6)
    bola('sin', 17, (0, 2.4, 9.6), 'cobre', cab, esc=(1, 1, 0.84), seg=32); anel('sia', 17, 2.0, (0, 1.6, 6.6), 'latao', cab)
    for k in range(10):
        x, y = em_volta(18.2, k * 36); bola('sir%d' % k, 1.3, (x, y + 1.6, 6.6), 'ferro', cab, seg=8)
    tubo('vsg', 5, 5, 3, (0, -11, 18), 'latao', cab, rot=(r(48), 0, 0), lados=18); bola('vsv', 4, (0, -11.8, 18.8), 'vidro', cab, seg=14)


def cabo(J):        # Cabo: bate ferro no casco do navio; magrelo de braço comprido, regata de marinheiro, cinto de cunhas, malho no ombro, tatuagem de âncora, tapa-olho empoeirado
    pel, tr, cab = humano(J, 1.08, 0.94, cano=12, cinto='couro', com_gola=False)
    for k in range(5):
        caixa('ls%d' % k, (24.4, 15.6, 2.2), (0, 0, 10 + k * 6.6), 'azul_m', tr, 5.6)
    for k in range(5):
        x, y = em_volta(14.6, -70 + k * 35, 0.84); cone('cnh%d' % k, 2.2, 0.4, 9, 'ferro_claro', pel, (x, y, 7), (r(180), 0, 0), 6)
    ml = vazio('malho', (8, 9.6, 36), tr, (0, r(32), 0)); tubo('mlc', 1.6, 1.8, 58, (0, 0, 26), 'madeira_clara', ml, lados=10); tubo('mlf', 5.6, 5.6, 19, (0, 9, 26), 'ferro', ml, rot=(r(90), 0, 0), lados=18)
    bracos(J, 1.0, 'curta', mat='pele', mk=1.12, fechada=True); fio('anc', [(5, -3, -8), (6, -3, -16)], 0.8, 'tinta_a', J['ombro_dir']); fio('anc2', [(4.4, -4, -14), (5.6, -2.6, -17), (5.4, 1, -14)], 0.8, 'tinta_a', J['ombro_dir'])
    rosto(cab, sobr=1.3, sobr_ang=4, boca='sorriso', nariz=1.6, idade=1, queixo=(1.0, 1.04, 1.04)); mechas(cab, CAB, 511, comp=0.7, solto=0.1, frente=False)
    bola('tpo', 3.8, (5, -12.4, 0.6), 'couro_escuro', cab, esc=(1, 0.36, 0.9), seg=14); fio('tpf', [em_volta(14.8, g) + (3 + 5 * math.cos(r(g + 40)),) for g in range(0, 361, 24)], 0.8, 'couro_escuro', cab)
    tubo('gor', 13.4, 14.6, 8, (0, 1, 12), 'azul_m', cab, lados=28); anel('gob', 14.6, 1.7, (0, 1, 6), 'vela', cab); barba(cab, 2, 0.94, CAB, n=15, volume=7, bigode=False)


def sarrafo(J):     # Sarrafo: serra madeira de convés; Escamado azulado e largo, serra comprida nas costas, colete de rede, lascas no ombro, lápis atrás da crista
    from gente4 import escamado
    from gente2 import lagarto
    pel, tr, cab = escamado(J, 0.98, 1.14, camisa='pele', dec=None); lagarto(J, tr, cab, 0.9, 'nuca', grosso=1.08); rede('rd', tr, 44, 12, 15.6, (-168, 168), 'corda', 0.66, 13)
    caixa('ven', (15, 2, 26), (0, -8.4, 22), 'ventre', tr, 3); faixa_cintura(pel, 15.6, 11, 'vela', 7); fio('fxp', [(-9, -13, 9), (-11, -14.4, 0), (-9, -14, -9)], 2.0, 'vela', pel)
    se = vazio('serra', (2, 13, 26), tr, (0, r(40), 0)); caixa('sel', (9, 1.2, 62), (0, 0, 0), 'ferro_claro', se, 0.6)
    for k in range(15):
        cone('sd%d' % k, 1.7, 0.2, 3, 'ferro_claro', se, (-4.6, 0, -28 + k * 4), (0, r(-90), 0), 4)
    for z in (-34, 34):
        tubo('sc%d' % z, 2, 2, 11, (0, 0, z + 5.5 * (1 if z > 0 else 1)), 'madeira', se, lados=12)
    bracos(J, 1.14, 'curta', mat='pele', mk=1.1, garras='garra')
    for l, s in LADOS:
        bracadeira(J, l, 'couro_c')
    tubo('lap', 0.9, 0.9, 15, (12, 2, 10), 'brasa_c', cab, rot=(r(76), 0, r(10)), lados=8)


def maresia(J):     # Nhá Maresia: dona do Porão; alta, vestido de vela costurada, colar de garrafinhas, lampião de navio na mão, cabelo grisalho em onda, brinco de bússola
    pel, tr, cab = humano(J, 1.06, 1.0, busto=10.4, saias=(13.6, 23.4, ((0.24, 'corda', 2), (0.5, 'vela_e', 3), (0.76, 'azul_m', 4), (0.9, 'azul_m', 4))), camisa='azul_m')
    pano('ves', 14.4, 20, 26, 'vela', J['saia'], (0, 0, 4), ach=0.84, abre=(20, 60), pregas=7, fundo=1.3, rasgo=3, semente=5); faixa_cintura(pel, 15.4, 13, 'cobre', 4)
    for k in range(5):
        x = -9 + k * 4.5; z = 33 - 4 * math.sin(math.pi * k / 4); tubo('gr%d' % k, 1.6, 1.9, 6, (x, -13.4, z), ('vidro', 'vidro_escuro', 'ambar')[k % 3], tr, lados=12); tubo('gt%d' % k, 0.8, 0.8, 2.6, (x, -13.4, z + 2), 'madeira_clara', tr, lados=8)
    fio('gc', [(-10, -8, 42), (-9, -12.6, 34), (0, -13.4, 31), (9, -12.6, 34), (10, -8, 42)], 0.7, 'corda', tr)
    bracos(J, 0.98, 'larga', mat='azul_m', dobra_mat='vela', mk=0.98, fechada=True)
    la = J['lampiao'] = vazio('lampiao', (0, -1, -7), J['punho_dir']); fio('lma', [(-3, 0, -5), (0, 0, 1), (3, 0, -5)], 0.7, 'latao', la); tubo('lmt', 2.0, 4.6, 3, (0, 0, -4), 'latao', la, lados=16); tubo('lmv', 4.2, 4.2, 10, (0, 0, -7), 'chama_clara', la, lados=16)
    for k in range(3):
        anel('lmg%d' % k, 4.6, 0.6, (0, 0, -8.6 - k * 3.4), 'latao', la)
    tubo('lmb', 4.8, 5.4, 3, (0, 0, -17), 'latao', la, lados=16)
    rosto(cab, sobr=1.1, sobr_ang=10, boca='mansa', nariz=1.2, idade=2, queixo=(1.08, 1.0, 0.94)); mechas(cab, CAB, 531, comp=1.0, solto=0.1, frente=False); franja(cab, CAB, 53, n=14, baixo=7.6, lado=9)
    for k in range(8):          # a onda
        bola('ond%d' % k, 5.8 - k * 0.3, (-9 + k * 1.4 + 2 * math.sin(k * 1.2), 9 + k * 0.5, 9 - k * 5.2), CAB[k % 3], cab, esc=(1.4, 0.9, 0.9), seg=16)
    for s in (-1, 1):
        anel('br%d' % s, 2.8, 0.8, (13.6 * s, -1.4, -8), 'latao', cab, rot=(r(90), 0, 0)); caixa('bra%d' % s, (0.9, 1, 4), (13.6 * s, -1.4, -8), 'brasa_c', cab, 0.2, rot=(0, r(30), 0))


def gaivota(J):     # Gaivota: menina vigia do mastro; capa de pena branca, joelhos ralados, óculos de aviador, binóculo no peito, cabelo claro ao vento, bota grande demais
    pel, tr, cab = humano(J, 0.74, 0.76, cano=17, bk=1.24, cinto='corda')
    mt = J['manto'] = vazio('manto', (0, 1.4, 46), tr); q = rnd(3)
    for i in range(5):
        for k in range(13):
            g = 52 + k * 19.7 + (i % 2) * 8; x, y = em_volta(10 + i * 2.0, g, 0.88); v = vazio('pn%d%d' % (i, k), (x, y, 2 - i * 6.6), mt, (0, 0, r(g))); bola('pl%d%d' % (i, k), q.uniform(5.4, 7), (0, 0, -6), ('pena', 'pena', 'pena_e')[(i + k) % 3], v, esc=(0.44, 0.16, 1), seg=10)
            if i == 4:
                bola('pp%d' % k, 2.6, (0, -0.2, -11), 'fuligem', v, esc=(0.9, 0.4, 1), seg=8)
    fio('bnc', [(-6, -5, 43), (0, -10, 32), (6, -5, 43)], 0.7, 'couro_escuro', tr)
    for s in (-1, 1):
        tubo('bn%d' % s, 2.2, 2.8, 8, (2.6 * s, -11, 31), 'latao', tr, lados=14); caixa('bdg%d' % s, (5.4, 1, 4), (0, -6.8, 0), 'bandagem', J['joelho_' + ('esq' if s < 0 else 'dir')], 0.4, rot=(0, r(20 * s), 0))
    bracos(J, 0.76, 'longa', mk=0.86)
    rosto(cab, sobr=1.0, sobr_ang=4, boca='sorriso', nariz=0.85, idade=0, queixo=(1.06, 0.98, 0.76)); mechas(cab, CAB, 541, comp=1.4, solto=0.55, frente=False, fluxo=(0.8, 0.6, -0.4)); franja(cab, CAB, 54, n=14, baixo=6.4, lado=8)
    for s in (-1, 1):
        anel('oa%d' % s, 4.4, 1.3, (5 * s, -12, 10), 'couro', cab, rot=(r(62), 0, 0)); bola('ov%d' % s, 3.9, (5 * s, -11.8, 10.2), 'vidro', cab, esc=(1, 0.36, 1), seg=14)
    fio('ot', [em_volta(15.2, g) + (8,) for g in range(30, 331, 25)], 1.4, 'couro', cab)


def lastro(J):      # Lastro: cria casco-largo; pesado e calmo, casaco de pescador amarelo-queimado, casco pequeno nas costas feito escudo, cachimbo, barba trançada com conta, galocha
    pel, tr, cab = humano(J, 0.94, 1.26, barriga=12, cano=22, bk=1.1, cinto='corda'); pano('cas', 15.4, 24, 62, 'oleado', tr, (0, 0, 46), ach=0.84, abre=(0, 40), pregas=6, fundo=1.2, semente=3); pano('casb', 23.4, 24.2, 3, 'corda', tr, (0, 0, -13), ach=0.84, abre=(0, 40), pregas=6, fundo=1.2)
    for k in range(4):
        tubo('bt%d' % k, 1.3, 1.3, 5, (6, -16.4 - (3 if k < 2 else 0) * 0.6, 12 + k * 8), 'osso', tr, rot=(0, r(90), 0), lados=8)
    c = vazio('casco', (0, 16.6, 28), tr, (r(8), 0, 0)); bola('csb', 16, (0, 0, 0), 'casco_t', c, esc=(1, 0.46, 1.16), seg=26)
    for k, (x, z) in enumerate(((0, 0), (0, 11), (0, -11), (8.6, 5.4), (-8.6, 5.4), (8.6, -5.4), (-8.6, -5.4))):
        bola('csp%d' % k, 4.6, (x, 5.4 - (abs(x) + abs(z)) * 0.14, z), 'casco_c', c, esc=(1, 0.6, 1), seg=6)
    bracos(J, 1.2, 'longa', mat='oleado', dobra_mat='corda', mk=1.18)
    rosto(cab, sobr=1.8, sobr_ang=-8, boca='mansa', nariz=1.7, idade=2, queixo=(1.36, 1.06, 1.0)); mechas(cab, CAB, 551, comp=0.7, solto=0.05, frente=False, voltas=(16, 4)); barba(cab, 8, 1.24, CAB, n=19)
    for s in (-1, 1):
        for k in range(4):
            bola('bt%d%d' % (s, k), 2.6 - k * 0.3, (3.6 * s, -13, -17 - k * 3.4), CAB[k % 3], cab, seg=10)
        bola('btc%d' % s, 1.8, (3.6 * s, -13.4, -30), 'turquesa', cab, seg=10)
    fio('cac', [(3, -13, -8), (7, -18, -9), (9, -20, -7)], 0.9, 'madeira', cab); tubo('cab', 2.6, 2.2, 5, (9.6, -20.4, -4), 'madeira', cab, lados=12); bola('cav', 1.6, (9.6, -20.4, -3.6), 'brasa_c', cab, seg=8)
    chapeu(cab, 'oleado', 'corda', aba=22, copa=(12, 14.4, 8), cai=9, pregas=0, onda=0.5, z=9, ang=-6)


def dique(J):       # Seu Dique: encanador da rua de zinco; magro, cano dobrado no corpo todo, chave inglesa enorme na mão, manômetro no peito, bigode de escova, joelho de lata
    pel, tr, cab = humano(J, 0.98, 0.9, cano=13, cinto='couro', cab_y=-4); colete_couro(tr, 'zinco', 0.96, 1)
    fio('cn1', [(-12, 6, 4), (-13, 8, 24), (-12, 10, 40), (-4, 12, 46), (4, 12, 40), (6, 11, 20), (12, 9, 8)], 2.3, 'cobre', tr); fio('cn2', [(12, -7, 40), (15, 0, 34), (13, 7, 26), (13, 8, 6)], 1.9, 'azinhavre', tr)
    for k, (x, y, z) in enumerate(((-13, 8, 24), (6, 11, 20), (4, 12, 40), (13, 7, 26))):
        anel('cj%d' % k, 2.9, 1.0, (x, y, z), 'latao', tr)
    tubo('man', 5.6, 5.6, 2.6, (-4, -10, 32), 'latao', tr, rot=(r(90), 0, 0), lados=22); tubo('maf', 4.6, 4.6, 3, (-4, -10.2, 32), 'pano_claro', tr, rot=(r(90), 0, 0), lados=22); caixa('map', (0.9, 1, 4.4), (-3, -13.4, 33.4), 'brasa_c', tr, 0.2, rot=(0, r(38), 0))
    bracos(J, 0.92, 'dobrada', mk=1.0, fechada=True)
    ch = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); caixa('chc', (3.4, 2.4, 66), (0, 0, -30), 'ferro', ch, 0.8); fio('chg', [(-6, 0, 13), (-6.4, 0, 6), (0, 0, 2), (6.4, 0, 6), (6, 0, 13)], 2.8, 'ferro_claro', ch); anel('chr', 3, 1.4, (0, 0, -4), 'latao', ch)
    for l, s in LADOS:
        joelheira(J, l, 'zinco')
    rosto(cab, sobr=1.8, sobr_ang=-4, boca='seria', nariz=1.7, idade=2, queixo=(0.96, 1.0, 0.9)); mechas(cab, CAB, 561, comp=0.8, solto=0.2, frente=False, voltas=(30, 16, 4)); caixa('big', (13, 3, 5), (0, -13.6, -6.6), 'cabelo_claro', cab, 1.4)
    for k in range(9):
        fio('bgf%d' % k, [(-6 + k * 1.5, -14.6, -5), (-6.4 + k * 1.6, -15.4, -10.4)], 0.8, CAB[k % 3], cab)
    bola('bon', 14.6, (0, 2, 6.6), 'azul_m', cab, esc=(1.02, 1, 0.82), seg=26); caixa('boa', (17, 9, 1.8), (0, -15, 8), 'azul_m', cab, 0.8, rot=(r(-10), 0, 0)); tubo('bol', 3.2, 3.2, 3, (0, -12.6, 13), 'latao', cab, rot=(r(70), 0, 0), lados=14); bola('bov', 2.6, (0, -13.8, 13.4), 'chama_clara', cab, seg=10)


def nina(J):        # Nina Fura-Muro: passa coisa pelo muro; casaco com cem bolsos virado do avesso, corda e gancho, lenço xadrez no pescoço, boina, dente de ouro, luva preta
    pel, tr, cab = humano(J, 1.0, 0.92, busto=7.8, cano=19, cinto='couro'); pano('cas', 13.2, 19.4, 50, 'fuligem', tr, (0, 0, 46), ach=0.84, abre=(0, 58), pregas=5, fundo=0.9, rasgo=3, semente=9)
    q = rnd(17)
    for k in range(18):
        g = 40 + (k % 9) * 35; z = 26 - (k // 9) * 15 + q.uniform(-2, 2); x, y = em_volta(16.6 + (k // 9) * 1.7, g, 0.84); caixa('bs%d' % k, (6, 1.6, 6.6), (x, y, z), ('azul_m', 'brasa_e', 'vela', 'zinco')[k % 4], tr, 0.7, rot=(0, r(q.uniform(-9, 9)), r(g)))
    tira(tr, 'couro_c', 1, 10.4); rolo('rol', pel, (-15.6, 1, -1), 7, 4, rot=(0, r(82), 0), grosso=1.1, passo=1.7); fio('gch', [(-18, -8, -1), (-19, -12, -5), (-17, -13, -9), (-14, -11, -7)], 1.2, 'ferro_claro', pel)
    bracos(J, 0.96, 'longa', mat='fuligem', dobra_mat='brasa_e', mk=1.0, fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 4.8, 4.4, 6, (0, 0, -14), 'carvao', J['cotovelo_' + l], lados=16)
    anel('lnc', 8.4, 3.2, (0, -1, 48), 'brasa_e', tr, esc=(1.1, 1, 1)); caixa('lnp', (9, 2, 11), (4, -10.4, 40), 'brasa_e', tr, 0.8, rot=(0, r(-20), 0))
    rosto(cab, sobr=1.2, sobr_ang=14, boca='sorriso', nariz=1.0, idade=0, queixo=(1.02, 1.0, 0.86)); caixa('dto', (1.6, 1, 1.7), (1.8, -13.2, -7.4), 'latao', cab, 0.2); mechas(cab, CAB, 571, comp=1.1, solto=0.3, frente=False); franja(cab, CAB, 57, n=14, baixo=6.2, lado=9)
    b = vazio('boina', (0, 1, 11), cab, (r(-6), r(16), 0)); bola('bob', 17, (0, 0, 2), 'azul_m', b, esc=(1, 1, 0.4), seg=28); anel('boc', 14, 1.5, (0, 0, -1), 'couro_escuro', b); bola('bon', 1.6, (0, 0, 9), 'azul_m', b, seg=8)


def craca(J):       # O Craca: pirata que nunca viu mar; corpo coberto de craca e coral, meia armadura de casco de navio, mão de âncora, chapéu de três pontas mofado, barba de alga seca
    pel, tr, cab = humano(J, 1.1, 1.24, barriga=7, cano=20, bk=1.1, cinto='couro'); q = rnd(77)
    pano('cas', 15, 25, 64, 'azinhavre_e', tr, (0, 0, 47), ach=0.84, abre=(0, 92), pregas=7, fundo=1.7, rasgo=8, semente=4); peitoral(tr, 'ferrugem_p', 1.08)
    for k in range(30):
        g, z = q.uniform(20, 340), q.uniform(-10, 44); x, y = em_volta(17 + (44 - z) * 0.14, g, 0.84); cone('ck%d' % k, q.uniform(2, 3.6), 1.0, q.uniform(2.4, 4.2), ('craca', 'coral_c')[k % 4 == 0], tr, (x, y, z), (r(90), 0, r(g)), 8)
    faixa_cintura(pel, 17.4, 11, 'brasa_e', 7); corrente(tr, [(-12, -11, 42), (-2, -15, 30), (11, -13, 16)], 'ferro', 2.0)
    bracos(J, 1.18, 'longa', mat='azinhavre_e', dobra_mat='ferrugem_p', mk=1.16, fechada=True); ombreira(J, 'esq', 'ferrugem_p', 10, 2)
    for k in range(7):
        cone('ok%d' % k, 2.6, 0.9, 4, 'craca', J['ombro_esq'], (-6 + (k % 3) * 3 - 3, -5 + k * 1.6, 7 - abs(3 - k)), (r(-30 + k * 9), r(-26), 0), 8)
    a = vazio('ancora', (0, -1, -8), J['punho_esq']); tubo('anh', 1.8, 1.8, 16, (0, 0, 2), 'ferro', a, lados=10); fio('ang', [(-10, 0, -7), (-8, 0, -14), (0, 0, -17), (8, 0, -14), (10, 0, -7)], 2.2, 'ferro', a)
    for s in (-1, 1):
        cone('anp%d' % s, 3.2, 0.3, 6, 'ferro_claro', a, (10 * s, 0, -6), (0, r(-14 * s), 0), 6)
    rosto(cab, sobr=1.9, sobr_ang=16, boca='seria', nariz=1.7, idade=2, queixo=(1.3, 1.04, 1.0)); mechas(cab, CAB, 581, comp=1.1, solto=0.3, frente=False, voltas=(30, 16, 4)); cabelao(cab, CAB, 26, 14, 76, 58, solto=3.4, grossura=1.7); barba(cab, 16, 1.2, CAB, n=21)
    for k in range(7):
        cone('fk%d' % k, 1.9, 0.7, 3, 'craca', cab, (8 + (k % 2) * 2.4, -9 + (k % 3), 6 - k * 2.2), (r(76), 0, r(44)), 7)
    ch = vazio('tri', (0, 0.6, 9.4), cab, (r(-5), 0, 0)); bola('trc', 14.4, (0, 0, 4), 'azinhavre_e', ch, esc=(1, 1, 0.7), seg=26)
    for k in range(3):
        g = 60 + k * 120; x, y = em_volta(14.6, g); caixa('tra%d' % k, (30, 2.6, 11), (x, y, 5), 'azinhavre_e', ch, 1.2, rot=(r(14), 0, r(g))); caixa('trb%d' % k, (30.6, 3, 1.8), (x * 1.06, y * 1.06, 10.6), 'latao', ch, 0.6, rot=(r(14), 0, r(g)))


def fiscal(J):      # O Fiscal da Arca: casaca branca comprida sem uma mancha, faixa azul, chapéu chato de aba dura, óculos de lente azul, livro de contas preso por corrente e a vara de medir água, com marcas
    pel, tr, cab = humano(J, 1.08, 0.88, cano=18)
    pano('fsb', 14.2, 21.4, 40, 'branco_a', pel, (0, 0, 13), ach=0.78, abre=(0, 26), pregas=9, fundo=1.0); pano('fsr', 20.8, 21.8, 3, 'ouro_a', pel, (0, 0, -24), ach=0.78, abre=(0, 26), pregas=9, fundo=1.0)
    caixa('fcp', (21.6, 15, 33), (0, 0, 25), 'branco_a', tr, 5.6, dobra=0.3); caixa('fgv', (2.4, 1.6, 30), (0, -7.9, 25), 'azul_a', tr, 0.5)
    for k in range(4):
        bola('fbt%d' % k, 0.95, (3.6, -8.0, 13 + k * 7), 'ouro_a', tr, seg=10); bola('fbu%d' % k, 0.95, (-3.6, -8.0, 13 + k * 7), 'ouro_a', tr, seg=10)
    pano('fgl', 8.2, 10.6, 6, 'branco_a', tr, (0, 0.4, 49), ach=0.86, abre=(0, 50), pregas=0); tira(tr, 'azul_a')
    faixa_cintura(pel, 13.6, 13, 'azul_a', 5); bracos(J, 0.86, 'longa', mat='branco_a', dobra_mat='azul_a', mk=0.9, fechada=True)
    lv = vazio('livro', (13, -5, 1), pel, (r(6), 0, r(-14))); caixa('lvc', (3.6, 10, 13), (0, 0, -5), 'azul_a', lv, 0.8); caixa('lvp', (2.4, 9.2, 12), (0.2, -0.7, -5), 'papel_a', lv, 0.4); corrente(pel, [(9, -8, 9), (12, -8, 5), (13, -6, 2)], 'ouro_a', 1.3)
    p = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('var', 1.3, 1.3, 96, (0, 0, 60), 'branco_a', p, lados=10); cone('vap', 1.9, 0.5, 6, 'ouro_a', p, (0, 0, -36), (r(180), 0, 0), 8); bola('vat', 2.5, (0, 0, 61), 'ouro_a', p, seg=14)
    for k in range(9):
        tubo('vam%d' % k, 1.7, 1.7, 1.6 if k % 2 else 3.0, (0, 0, -26 + k * 9), 'azul_a', p, lados=10)
    rosto(cab, sobr=1.0, sobr_ang=10, boca='seria', nariz=1.2, idade=1, queixo=(0.92, 0.96, 1.04)); mechas(cab, CAB, 640, comp=0.45, solto=0.05, voltas=(26, 14, 4))
    for s in (-1, 1):
        anel('foa%d' % s, 3.1, 0.6, (4.1 * s, -11.6, 1.6), 'ouro_a', cab, rot=(r(90), 0, 0)); bola('fol%d' % s, 2.7, (4.1 * s, -11.4, 1.6), 'azul_v', cab, esc=(1, 0.35, 1), seg=16)
    ch = vazio('fch', (0, 0.4, 9.6), cab, (r(-4), 0, 0)); tubo('fca', 15.6, 15.6, 1.4, (0, 0, 0), 'branco_a', ch, lados=36); tubo('fcc', 10.2, 11.0, 9, (0, 0, 8.6), 'branco_a', ch, lados=32); bola('fct', 10.2, (0, 0, 8.4), 'branco_a', ch, esc=(1, 1, 0.16), seg=28); tubo('fcf', 11.2, 11.2, 2.6, (0, 0, 3), 'azul_a', ch, lados=32); bola('fcb', 1.8, (0, -11, 3), 'ouro_a', ch, esc=(1, 0.5, 1), seg=14)


def m_peneira(J, a, q):
    braco(J, 'esq', -18, -8, -70, 0, -24); braco(J, 'dir', -18 + a * 3, -8, -74, 0, -24)


def m_lamp(J, a, q):
    braco(J, 'dir', -26 - a * 5, 10, -46)


def m_pran(J, a, q):
    braco(J, 'esq', -16, 6, -76)
    if q == 'parado':
        braco(J, 'dir', 40, 26, -92, 0, -64)


CORES = {
    'olinda': {'pele': '#8a5438', 'pele_funda': '#5e3826', 'pele_rosada': '#ae6e50', 'iris': '#3a2818', 'cabelo': '#2a201e', 'cabelo_claro': '#4a3c36', 'cabelo_escuro': '#1a1412', 'camisa': '#c87a3a', 'camisa_clara': '#e29a58', 'saia': '#7a4a3a', 'bota': '#4a3226'},
    'benedito': {'pele': '#6e4430', 'pele_funda': '#4a2c20', 'iris': '#3a2a1c', 'cabelo': '#c8c2b8', 'cabelo_claro': '#e8e2d8', 'cabelo_escuro': '#968f86', 'camisa': '#b8a888', 'camisa_clara': '#d4c6a6', 'calca': '#5a4c44', 'bota': '#3a2c24'},
    'ferrao': {'pele': '#b88a68', 'pele_funda': '#865e46', 'iris': '#5a6a6e', 'cabelo': '#4a3a30', 'cabelo_claro': '#6a564a', 'cabelo_escuro': '#322620', 'camisa': '#5e4a44', 'camisa_clara': '#7a645c', 'calca': '#4a4644', 'bota': '#2e2624'},
    'zita': {'pele': '#a06a48', 'pele_funda': '#6e4630', 'iris': '#4a3018', 'cabelo': '#201816', 'cabelo_claro': '#3e302c', 'cabelo_escuro': '#120e0e', 'camisa': '#b09870', 'saia': '#8e7a58', 'bota': '#a06a48', 'sola': '#7a5a3a'},
    'caco': {'pele': '#8a5c40', 'pele_funda': '#5e3c2a', 'iris': '#5a4020', 'raspado': '#4e3628', 'cabelo': '#2e2420', 'cabelo_claro': '#4c3e38', 'cabelo_escuro': '#1e1614', 'camisa': '#b09870', 'camisa_clara': '#c8b088', 'calca': '#6a6256', 'bota': '#6a3a2a'},
    'cisca': {'pele': '#b48a6c', 'pele_funda': '#84604a', 'iris': '#5a6a4a', 'cabelo': '#8e8a88', 'cabelo_claro': '#b8b4b0', 'cabelo_escuro': '#646060', 'camisa': '#6a5a54', 'camisa_clara': '#887670', 'saia': '#7a5236', 'bota': '#3a2e28'},
    'dalvo': {'pele': '#5a3a2c', 'pele_funda': '#3a241c', 'iris': '#8a5a2a', 'cabelo': '#1a1514', 'cabelo_claro': '#342a28', 'cabelo_escuro': '#0e0b0b', 'camisa': '#5a3a2c', 'calca': '#4a4448', 'bota': '#2e2422'},
    'grauna': {'pele': '#6a4230', 'pele_funda': '#462a1e', 'iris': '#a87a2c', 'raspado': '#3e2a22', 'cabelo': '#161212', 'cabelo_claro': '#342c2c', 'cabelo_escuro': '#0c0a0a', 'camisa': '#6a4230', 'camisa_clara': '#8a5a44', 'calca': '#6a4a3a', 'bota': '#3a2a24'},
    'rebite': {'pele': '#6e6a66', 'chapa': '#8a7a62', 'ferrugem_casco': '#7a4228', 'junta_escura': '#26221f', 'olho_casco': '#ff5a34', 'olho_casco_claro': '#ffc0a0', 'mostrador': '#c8bca0'},
    'estopa': {'pele': '#a4684a', 'pele_funda': '#744630', 'iris': '#3a5a5a', 'cabelo': '#5a3828', 'cabelo_claro': '#7e5440', 'cabelo_escuro': '#3e261c', 'camisa': '#d8ccac', 'camisa_clara': '#f0e6c8', 'calca': '#4a6470', 'bota': '#4a3428'},
    'cabo': {'pele': '#c08658', 'pele_funda': '#8e5c3c', 'iris': '#4a6a7a', 'cabelo': '#a86a30', 'cabelo_claro': '#c88c4c', 'cabelo_escuro': '#7e4a20', 'camisa': '#e4dcc4', 'camisa_clara': '#f6f0dc', 'calca': '#6a5a44', 'bota': '#3a2c24'},
    'sarrafo': {'pele': '#5a7a84', 'escamas': '#3e5a66', 'ventre': '#c4c8a8', 'olho_reptil': '#f0b83c', 'camisa': '#5a7a84', 'calca': '#7a6448', 'crista': '#c05a3a', 'crista_clara': '#e08a5a', 'bota': '#5a7a84'},
    'maresia': {'pele': '#8e5a40', 'pele_funda': '#643c2a', 'iris': '#4a8a94', 'cabelo': '#8a9096', 'cabelo_claro': '#b8bec2', 'cabelo_escuro': '#626a70', 'camisa': '#2e5468', 'camisa_clara': '#4a748a', 'saia': '#d0c4a0', 'bota': '#3e2e28'},
    'gaivota': {'pele': '#d0a078', 'pele_funda': '#a07254', 'iris': '#4a8aa0', 'cabelo': '#d8b878', 'cabelo_claro': '#f0d8a0', 'cabelo_escuro': '#a88850', 'camisa': '#5a7a8a', 'camisa_clara': '#7c9cac', 'calca': '#7a6a54', 'bota': '#5a3e2c'},
    'lastro': {'pele': '#b07a56', 'pele_funda': '#7e543c', 'iris': '#4a5a5a', 'cabelo': '#6a5a4c', 'cabelo_claro': '#8e7c6c', 'cabelo_escuro': '#4a3e34', 'camisa': '#8a9088', 'camisa_clara': '#aab0a6', 'calca': '#4e5458', 'bota': '#2e3a34'},
    'fiscal': {'pele': '#d0a07c', 'pele_funda': '#9c7050', 'iris': '#4a6a8a', 'cabelo': '#3e302a', 'cabelo_claro': '#5a463c', 'cabelo_escuro': '#281e1a', 'camisa': '#ece6da', 'camisa_clara': '#f6f2ea', 'calca': '#46506a', 'bota': '#e0d6c2'},
    'dique': {'pele': '#b8845e', 'pele_funda': '#865c42', 'iris': '#4a4a3a', 'cabelo': '#9a948c', 'cabelo_claro': '#c0bab0', 'cabelo_escuro': '#706a64', 'camisa': '#a89878', 'camisa_clara': '#c4b494', 'calca': '#4e4e5a', 'bota': '#3a2e28'},
    'nina': {'pele': '#a87450', 'pele_funda': '#784e36', 'iris': '#6a7a3a', 'cabelo': '#3a1e1a', 'cabelo_claro': '#5e342c', 'cabelo_escuro': '#241210', 'camisa': '#c8b890', 'camisa_clara': '#e2d4ae', 'calca': '#4a4a42', 'bota': '#3a261c'},
    'craca': {'pele': '#8a7a68', 'pele_funda': '#5e5246', 'iris': '#c89a3c', 'cabelo': '#4a5a3e', 'cabelo_claro': '#6c7e5a', 'cabelo_escuro': '#323e2a', 'camisa': '#5a4e48', 'camisa_clara': '#766860', 'calca': '#4a3a34', 'bota': '#2e2420'},
}
G15 = {'branco_a': '#ece6da', 'azul_a': '#2f5fae', 'azul_v': '#86c4e8', 'ouro_a': '#d8a63c', 'papel_a': '#e8dcc0', 'cinza': '#9a928c', 'brasa_e': '#a8402a', 'brasa_c': '#f07a30', 'pao': '#c88a4a', 'azul_f': '#3e4a5e', 'ferrugem_p': '#9a5632', 'cobertor': '#6e5a68', 'saco': '#b09870', 'carvao': '#201c1e', 'olho_r': '#ff6a3a', 'vela': '#ddd0ac', 'vela_e': '#a89a78', 'azul_m': '#2e5468',
       'zinco': '#8e9a9e', 'ambar': '#d8902c', 'tinta_a': '#26404e', 'pena': '#eee8da', 'pena_e': '#c4c0b8', 'oleado': '#c8922e', 'casco_t': '#5a6a4a', 'casco_c': '#8e9a62', 'azinhavre_e': '#36605a', 'craca': '#d0c4ac', 'coral_c': '#d87a6a', 'rede': '#c8bc94'}
NOVOS = {
    'olinda': (olinda, AP(jeito_saia(1, 0.7, m_bengala)), QB, ANDA),
    'benedito': (benedito, jeito_calca(4, 0.85), QA, ANDA),
    'ferrao': (ferrao, jeito_calca(2, 1.0), QA, ANDA),
    'zita': (zita, jeito_saia(3, 0.7), QA, ANDA),
    'caco': (caco, jeito_calca(8, 0.9), QA, ANDA),
    'cisca': (cisca, jeito_saia(8, 0.5, m_peneira), QA, ANDA),
    'dalvo': (dalvo, jeito_calca(3, 0.95), QA, ANDA),
    'grauna': (grauna, jeito_calca(3, 1.05), QL, None),
    'rebite': (rebite, jeito_calca(6, 0.9), (230, 262, 115, 226), None),
    'estopa': (estopa, jeito_calca(0, 0.85, m_pran), QA, ANDA),
    'cabo': (cabo, jeito_calca(4, 1.0), QA, ANDA),
    'sarrafo': (sarrafo, jeito_calca(4, 0.9), (220, 256, 110, 222), ANDA),
    'maresia': (maresia, jeito_saia(1, 0.7, m_lamp), QA, ANDA),
    'gaivota': (gaivota, jeito_calca(0, 1.1), QA, ANDA),
    'lastro': (lastro, jeito_calca(1, 0.7), QA, ANDA),
    'dique': (dique, AP(jeito_calca(6, 0.85, m_bengala)), QB, ANDA),
    'fiscal': (fiscal, jeito_calca(0, 0.95, m_bengala), QL, None),
    'nina': (nina, jeito_calca(3, 1.05), QL, None),
    'craca': (craca, jeito_calca(5, 0.9), (230, 262, 115, 226), None),
}

if __name__ == '__main__':
    roda(NOVOS, CORES, G15, {'rebite': {'pele': (0.16, [(0.0, 'ferrugem_casco'), (0.4, 'pele')]), 'chapa': (0.2, [(0.0, 'ferrugem_casco'), (0.4, 'chapa')])}})
