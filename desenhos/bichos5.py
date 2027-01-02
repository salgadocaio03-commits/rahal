"""Rahal: os bichos de carga das cinco regiões (26/12/2026; veja bichos.py e bichos2.py).

    python3 bichos5.py capivarao mulaferro cascolargo pisaleve lanudo --amostras=11
"""
import math
import random

import bichos as B
import bichos2 as B2
from bichos import Pele, anel, bola, caixa, cone, fio, pelos, r, tubo, vazio
from bichos2 import dedos, fardos

ANDA = B.ANDA


# ---------- Capivarão (Verde): do tamanho de um boi, calmo, cestos de cipó, flores na cabeça e um passarinho na testa ----------
def capivarao(J):
    B2.quatro(J, dict(nome='capivarao', alt=62, pele='pelo', passo=15, corre=30, sobe=9, bal=0.8,
        tronco=[(0, -56, 3, 13, 17), (0, -44, 2, 25, 29), (0, -16, 3, 29, 32), (0, 14, 3, 30, 33), (0, 40, 0, 25, 27), (0, 55, -5, 15, 17), (0, 61, -8, 5, 7)],
        pelos=((520, 'pelo', dict(comp=6, grosso=1.6, solta=0.25)), (240, 'pelo2', dict(comp=6.4, grosso=1.5, ang=(-70, 70), solta=0.28)), (130, 'claro', dict(comp=6, grosso=1.6, ang=(130, 230)))),
        pesc_em=(0, -44, 8), pescoco=[(0, 10, -3, 20, 24), (0, -8, 2, 19, 21), (0, -22, 9, 17, 18)], pelos_pesc=((170, 'pelo', dict(comp=6, grosso=1.6)), (70, 'pelo2', dict(comp=6, grosso=1.5))),
        cab_em=(0, -22, 12), cabeca=[(0, 12, 0, 9, 11), (0, 2, 2.4, 16, 16), (0, -13, 1.4, 16.2, 16), (0, -29, -1, 15, 15.6), (0, -38, -2.4, 13, 13.6), (0, -41.6, -2.8, 9, 10)],
        focinho=[(0, -29, -1.8, 15.2, 15.2), (0, -38.6, -2.8, 13.2, 13.6), (0, -42.4, -3, 9, 10)], mand_em=(0, -15, -12), mand=(22, 9.4, 4.4), olho_em=(14.2, -10, 10, 2.5),
        orelha=((11, 5, 14.6), (-26, 40, 20), 5, 9, 2.2), cauda_em=(0, 57, -5), cauda=((5, 3.4, 2.4, 'pelo', 0),), cauda_ang=(40, 0),
        perna_f=((14.6, -37, -10), (28, 23, 9), ((12, 7), (6.6, 5.2), (5, 4.7)), -39, -4, 1), perna_t=((15, 37, -12), (25, 23, 14), ((14.6, 7), (6.6, 4.8), (4.7, 4.7)), 42, 22, -1),
        pe=dedos(3, 4, 6.6, 'pata', garra=0.5), deitado=30))
    c, cb, rnd = J['corpo'], J['cabeca'], random.Random(4)
    for s in (-1, 1):
        bola('nar%d' % s, 2.2, (5.2 * s, -43.4, 5), 'preto', cb, esc=(1.2, 0.6, 0.8)); cone('dc%d' % s, [(1.8 * s, -38, -10.6), (1.8 * s, -38.6, -18)], (1.9, 1.2), 'dente', cb, 6)
    for k in range(9):          # coroa de flor-da-noite e folha
        a = (k - 4) * 0.36; x, y, z = 15.4 * math.sin(a), 5 + 2 * math.cos(a), 6 + 12.6 * math.cos(a)
        bola('fl%d' % k, 3.6 if k % 2 else 2.8, (x, y, z), ('folha', 'flor', 'folha', 'manta2')[k % 4], cb, esc=(1, 0.8, 0.8), seg=10)
    bola('pas', 4.2, (2, -6, 20.4), 'passaro', cb, esc=(0.8, 1.15, 0.9), seg=14); bola('pasc', 2.9, (2, -10, 24), 'passaro', cb, seg=12); cone('pasb', [(2, -12.4, 24), (2, -16, 23.4)], (1.1, 0.2), 'manta2', cb, 6); cone('pasr', [(2, -2, 20), (2, 6, 22)], (2, 0.8), 'preto', cb, 6)
    fardos(J, 32, 60, y=0, z=0, rolo=True, curto=0.72)
    for s in (-1, 1):           # cipó com folha pendurado nos cestos
        for k in range(10):
            bola('cip%d%d' % (s, k), 3.0, (s * (42 + rnd.uniform(-1, 1)), -24 + k * 5.4, 12 - 5 * abs(math.sin(k * 0.7))), 'folha', c, esc=(0.5, 1, 1), seg=8)


# ---------- Mula-de-ferro (Cinzas): chapa rebitada, canela de pistão, lanterna no lugar do focinho, chaminé que fuma ----------
def mulaferro(J):
    B2.quatro(J, dict(nome='mulaferro', alt=88, pele='chapa', passo=20, corre=34, sobe=11, bal=0.3,
        tronco=[(0, -46, 0, 16, 18), (0, -45, 0, 23, 25), (0, -42, 0, 25, 27), (0, 36, 0, 25, 27), (0, 40, 0, 23, 25), (0, 41, 0, 14, 16)],
        pesc_em=(0, -40, 10), pescoco=[(0, 10, -4, 13, 15), (0, -8, 6, 12, 14), (0, -20, 26, 9.4, 10.4), (0, -25, 40, 9, 9.6)],
        cab_em=(0, -26, 42), cabeca=[(0, 10, 0, 8, 9), (0, 8, 0, 11, 12), (0, -10, -1, 10.6, 11.4), (0, -26, -5, 8.4, 9.4), (0, -29, -6, 8, 9), (0, -30, -6, 5, 6)],
        mand_em=(0, -10, -9), mand=(18, 6.4, 3), queixo_cor='ferrugem', olho_em=(9.8, -6, 5, 2.8), orelha=((8, 5, 10), (-10, 26, 10), 3.2, 15, 1.2), orelha_cor='ferrugem',
        cauda_em=(0, 41, 6), cauda=((9, 1.6, 1.6, 'cobre', 0), (9, 1.6, 1.6, 'cobre', 0), (8, 1.4, 2.4, 'preto', 26)), cauda_ang=(24, 6), cauda_pelo=9,
        perna_f=((15, -31, -10), (38, 34, 10), ((12, 8), (4.6, 4.6), (6, 5)), -32, -2, 1), perna_t=((15, 30, -10), (38, 34, 13), ((14, 8), (4.6, 4.6), (6, 5)), 33, 13, -1),
        pe=B2.casco(6.4, 8.6, 'preto'), pernas_cor=('chapa', 'aco', 'ferrugem'), deitado=26))
    c, cb, pe = J['corpo'], J['cabeca'], J['pescoco']
    for k, y in enumerate((-41, -22, -2, 18, 35)):     # cintas de rebite
        o = anel('cin%d' % k, 25.4, 1.8, (0, y, 0), 'ferrugem' if k % 2 else 'chapa2', c, rot=(r(90), 0, 0)); o.scale.y = 1.08
        for j in range(14):
            a = j / 14 * 6.283; bola('reb%d%d' % (k, j), 1.3, (26.8 * math.cos(a), y, 29 * math.sin(a)), 'aco', c, seg=6)
    tubo('porta', 13, 13, 3, (0, -46.6, -2), 'preto', c, rot=(r(90), 0, 0), lados=20)       # a boca da caldeira, com brasa na grade
    bola('fogo', 10, (0, -46, -2), 'brasa', c, esc=(1, 0.36, 1), seg=16)
    for k in range(-2, 3):
        caixa('grd%d' % k, (1.8, 2.4, 21), (k * 4.4, -49.4, -2), 'chapa2', c, 0.4)
    tubo('chamine', 5.6, 4.6, 34, (0, 25, 62), 'chapa2', c, lados=16); anel('chab', 5.8, 1.4, (0, 25, 62), 'cobre', c); tubo('chat', 7.6, 3, 5, (0, 25, 68), 'ferrugem', c, lados=16)
    tubo('farol', 7, 5.4, 7, (0, -31, -5), 'cobre', cb, rot=(r(90), 0, 0), lados=18); bola('luz', 5.4, (0, -34.4, -5), 'luz', cb, esc=(1, 0.5, 1), seg=16)
    for s in (-1, 1):
        fio('cano%d' % s, [(11 * s, 6, -8), (13 * s, -10, 14), (9 * s, -22, 34), (8 * s, -25, 44)], 1.8, 'cobre', pe)
        bola('olh%d' % s, 2.3, (11.2 * s, -7, 5), 'luz', cb, seg=10); anel('olha%d' % s, 3.2, 0.8, (11 * s, -7, 5), 'cobre', cb, rot=(0, r(90), 0))
        for t in 'ft':
            q = J.get('coxa_' + t + ('e' if s < 0 else 'd'))
            if q: anel('jo%s%d' % (t, s), 7, 1.6, (0, 0, -30), 'cobre', q)
    for k in range(9):          # crina de cabo
        cone('cri%d' % k, [(0, -2 - k * 2.4, 14 + k * 4), (4 * (-1) ** k, 5 - k * 2, 18 + k * 4), (7 * (-1) ** k, 8 - k * 2, 10 + k * 4)], (1.6, 1.3, 0.8), ('preto', 'cobre')[k % 3 == 0], pe, 6)
    fardos(J, 28, 44, y=-6, z=2, rolo=False)


# ---------- Casco-largo (Baía Seca): jabutão de casco baixo e enorme, craca e corda, toldo de vela em cima ----------
def cascolargo(J):
    B2.quatro(J, dict(nome='cascolargo', alt=50, pele='couro', passo=9, corre=15, sobe=7, bal=0.4,
        tronco=[(0, -54, -4, 18, 10), (0, -40, -4, 36, 17), (0, 0, -4, 44, 20), (0, 40, -4, 36, 17), (0, 54, -6, 17, 9)],
        pesc_em=(0, -48, -2), pescoco=[(0, 12, -3, 13, 13), (0, -10, 2, 11.4, 12), (0, -26, 10, 10, 10.4), (0, -34, 16, 9.4, 9.6)],
        cab_em=(0, -34, 18), cabeca=[(0, 10, -1, 8, 8), (0, 1, 1, 12.6, 11), (0, -10, 0.6, 12, 10), (0, -20, -2, 8.4, 7.6), (0, -25, -4, 4, 4.4)],
        focinho=[(0, -13, -1.4, 10.6, 8), (0, -21, -3, 7.6, 6.6), (0, -26.4, -6, 2.4, 3.4)], focinho_cor='chifre', mand_em=(0, -8, -7), mand=(15, 7.6, 3), queixo_cor='couro2', olho_em=(11, -7, 3.6, 2.2),
        cauda_em=(0, 54, -8), cauda=((9, 5, 3, 'couro', 0), (8, 3, 0.8, 'couro2', 0)), cauda_ang=(36, 8),
        perna_f=((33, -32, -6), (22, 17, 8), ((15, 11), (11, 9), (9, 9.4)), -36, -4, 1), perna_t=((32, 32, -6), (21, 17, 9), ((15, 11), (11, 9), (9, 9.4)), 36, 12, -1),
        pe=dedos(4, 4.4, 5.6, 'couro2', garra=0.8), pernas_cor=('couro', 'couro', 'couro2'), deitado=26))
    c, rnd = J['corpo'], random.Random(12)
    casco = Pele([(0, -62, 4, 14, 7), (0, -52, 9, 38, 17), (0, -30, 14, 56, 29), (0, 0, 17, 62, 34), (0, 30, 14, 56, 29), (0, 52, 9, 38, 17), (0, 62, 4, 14, 7)]); casco.faz('casco', 'casco', c, aneis=30, lados=40)
    for k, (y, n) in enumerate(((-34, 5), (-12, 6), (12, 6), (34, 5))):      # as placas
        for j in range(n):
            a = (j - (n - 1) / 2) * 30; t = (y + 62) / 124; p, nn, _ = casco.ponto(t, a)
            o = bola('pl%d%d' % (k, j), 11.4, tuple(p - nn * 7), ('casco2', 'casco3')[(k + j) % 2], c, esc=(1, 1, 0.94), seg=8)
    o = anel('aba', 60, 3.6, (0, 0, 3), 'casco2', c); o.scale.y = 1.02
    for k in range(34):         # craca e coral
        t, a = rnd.uniform(0.1, 0.9), rnd.choice((-1, 1)) * rnd.uniform(48, 88); p, nn, _ = casco.ponto(t, a); s = rnd.uniform(2, 4)
        tubo('crc%d' % k, s, s * 0.5, s * 1.3, tuple(p + nn * s * 0.3), ('craca', 'craca', 'coral')[k % 3], c, rot=(0, r(a * 0.7), 0), lados=8)
    for x in (-34, 34):         # quatro paus e o toldo de vela, que faz sombra
        for y in (-32, 32):
            tubo('pau%d%d' % (x, y), 1.8, 1.5, 88, (x, y, 92), 'madeira', c, lados=8)
    Pele([(0, -43, 92, 40, 1.6), (0, -40, 93, 43, 3), (0, 0, 88, 42, 4), (0, 40, 93, 43, 3), (0, 43, 92, 40, 1.6)]).faz('toldo', 'lona', c, aneis=16, lados=26)
    for k in range(9):
        cone('fra%d' % k, [(-40 + k * 10, -42, 92), (-40 + k * 10, -43, 82)], (4.6, 0.6), ('manta', 'lona')[k % 2], c, 4)
    for k, (x, y, z, w, m) in enumerate(((-18, -14, 53, 25, 'fardo'), (14, -16, 53, 23, 'manta'), (-14, 16, 53, 23, 'manta2'), (17, 15, 53, 26, 'fardo'), (0, 0, 64, 20, 'lona'))):
        caixa('car%d' % k, (w, w * 0.92, 15), (x, y, z), m, c, 3.6, rot=(0, 0, r(k * 13 - 20)), dobra=0.5); caixa('cat%d' % k, (w + 1, 2.2, 15.8), (x, y, z), 'corda', c, 0.5, rot=(0, 0, r(k * 13 - 20)))
    for s in (-1, 1):
        for k in range(3):
            anel('rede%d%d' % (s, k), 7 - k, 1.3, (s * 57, -20 + k * 19, 26), 'corda', c, rot=(0, r(70 * s), 0))
        tubo('lan%d' % s, 3.4, 3.4, 8, (s * 34, -36, 78), 'latao', c, lados=10); bola('lal%d' % s, 2.8, (s * 34, -36, 78), 'luz', c, seg=8)


# ---------- Pisa-leve (Dunas): perna de palafita, pé de raquete que não afunda, pelo cor de areia, pano azul e borla ----------
def pisaleve(J):
    def pe(o, s, t):
        bola('raq', 11, (0, -3, -13), 'pata', o, esc=(1, 1.2, 0.26), seg=20); anel('raqa', 10.6, 1.2, (0, -3, -13.4), 'claro', o).scale.y = 1.2
    B2.quatro(J, dict(nome='pisaleve', alt=122, pele='pelo', passo=26, corre=42, sobe=16, bal=0.7,
        tronco=[(0, -36, 0, 8, 10), (0, -30, 1, 14, 18), (0, -10, 2, 16, 20), (0, 10, 2, 15, 18), (0, 26, 0, 12, 14), (0, 34, -4, 5, 7)],
        pelos=((330, 'pelo', dict(comp=4.4, grosso=1.4, solta=0.2)), (110, 'pelo2', dict(comp=5, grosso=1.4, ang=(-50, 50), solta=0.35)), (130, 'claro', dict(comp=5, grosso=1.4, ang=(116, 244), solta=0.3))),
        pesc_em=(0, -30, 5), pescoco=[(0, 7, -3, 9, 12), (0, -8, 6, 7, 9), (0, -18, 26, 5.4, 6.6), (0, -22, 48, 5, 5.8), (0, -25, 62, 5, 5.4)],
        pelos_pesc=((150, 'pelo', dict(comp=4, grosso=1.3)), (90, 'pelo2', dict(comp=8, grosso=1.4, ang=(-26, 26), solta=0.7))),
        cab_em=(0, -25, 64), cabeca=[(0, 9, 0, 4.4, 5), (0, 2, 2, 7.6, 7.4), (0, -6, 1, 7, 6.6), (0, -16, -2, 5, 5.2), (0, -25, -4.6, 4.8, 5), (0, -29, -6, 3, 3.4)],
        focinho_cor='claro', focinho=[(0, -18, -3, 5.2, 5), (0, -26, -5, 5, 5), (0, -30, -6.4, 3, 3.2)], nariz=((0, -30.4, -4), 1.8), mand_em=(0, -8, -4), mand=(17, 4, 2.4), queixo_cor='claro',
        olho_em=(6.7, -6, 4, 2.2), orelha=((6, 4, 7), (-14, 62, 8), 5, 21, 1.4), cauda_em=(0, 34, 2), cauda=((12, 2, 1.8, 'pelo', 14), (9, 2.4, 3.4, 'pelo2', 46)), cauda_ang=(26, -4), cauda_pelo=7,
        perna_f=((8.6, -24, -8), (52, 51, 15), ((8, 4.6), (4.6, 3), (3, 3.2)), -25, -2, 1), perna_t=((8.6, 24, -8), (52, 51, 15), ((10, 4.6), (4.4, 2.8), (2.8, 3)), 27, 12, -1),
        pe=pe, deitado=17))
    c, cb, pes = J['corpo'], J['cabeca'], J['pescoco']
    Pele([(0, -20, 2, 16.6, 20.6), (0, -14, 2, 18, 22), (0, 12, 2, 17.4, 20.8), (0, 19, 1, 15.6, 18.6)]).faz('manta', 'azul', c)
    for k, y in enumerate((-17, -13, 12, 16)):
        o = anel('bar%d' % k, 18.6 - (k > 1) * 0.8, 0.9, (0, y, 2), ('claro', 'manta2')[k % 2], c, rot=(r(90), 0, 0)); o.scale.y = 1.18
    for s in (-1, 1):
        tubo('rol%d' % s, 8.6, 8.6, 34, (24 * s, 0, 9), ('fardo', 'azul2')[s > 0], c, rot=(r(90), 0, 0), lados=18)
        for y in (-10, 10):
            anel('at%d%d' % (s, y), 8.9, 1.1, (24 * s, y, 9), 'corda', c, rot=(r(90), 0, 0))
        for k in range(6):
            y = -15 + k * 6; fio('bf%d%d' % (s, k), [(20 * s, y, -8), (21 * s, y, -17)], 0.8, 'claro', c); bola('bb%d%d' % (s, k), 2, (21 * s, y, -19), ('manta', 'manta2')[k % 2], c, seg=8)
        bola('gui%d' % s, 1.9, (6.6 * s, -14, -2), 'latao', cb, seg=8); fio('red%d' % s, [(6 * s, -14, -2), (7 * s, 0, 1), (4 * s, 9, -2)], 0.8, 'azul', cb)
    tubo('cab', 7, 5, 11, (0, 2, 28), 'fardo_escuro', c, lados=14); tubo('esteira', 5, 5, 42, (21, 2, 36), 'lona', c, rot=(0, r(90), 0), lados=14)
    for k in range(3):
        anel('col%d' % k, 7.6 + k * 1.6, 1, (0, -10 + k * 3, 14 - k * 5), ('azul', 'manta2', 'azul2')[k], pes, rot=(r(50), 0, 0))
    bola('sin', 2.6, (0, -19, 2), 'latao', pes, seg=10)


# ---------- Lanudo (Tempestade): nuvem de lã com perna curta, chifre em caracol, sino de cobre, fita dos monges ----------
def lanudo(J):
    B2.quatro(J, dict(nome='lanudo', alt=70, pele='la', passo=14, corre=26, sobe=8, bal=1.1,
        tronco=[(0, -50, 3, 15, 18), (0, -40, 5, 30, 32), (0, -14, 7, 36, 38), (0, 16, 7, 37, 38), (0, 40, 4, 30, 31), (0, 52, -1, 16, 18), (0, 57, -4, 5, 7)],
        pesc_em=(0, -42, 14), pescoco=[(0, 12, -4, 22, 24), (0, -6, 2, 20, 21), (0, -16, 6, 15, 16)],
        cab_em=(0, -20, 6), cabeca=[(0, 9, 1, 8, 9), (0, 0, 2.4, 12, 12), (0, -11, 0, 11, 10.6), (0, -23, -5, 8.4, 8.6), (0, -31, -8.6, 7.4, 7.4), (0, -34.6, -10, 4.6, 5)],
        focinho=[(0, 0, 2.6, 12.3, 12.3), (0, -11, 0, 11.4, 11), (0, -24, -5.4, 8.8, 9), (0, -32, -9.4, 7.4, 7.2), (0, -35.4, -10.6, 4.4, 4.6)], focinho_cor='cara', nariz=((0, -35.6, -7.4), 2.9), mand_em=(0, -11, -7), mand=(21, 6, 3.2), queixo_cor='cara2',
        olho_em=(10.4, -9, 4, 2.4), orelha=((10, 4, 4), (-6, 104, 16), 4.4, 14, 1.6), orelha_cor='cara', cauda_em=(0, 53, 0), cauda=((8, 6, 7, 'la', 0),), cauda_ang=(40, 0),
        perna_f=((16, -30, -20), (26, 24, 9), ((13, 8), (6, 5), (5, 5.4)), -31, -3, 1), perna_t=((16, 32, -20), (26, 22, 14), ((14, 8), (6, 4.8), (4.8, 5.2)), 34, 14, -1),
        pe=B2.casco(6.4, 8, 'casco'), pernas_cor=('la', 'cara', 'cara'), deitado=34))
    c, cb, pe, rnd = J['corpo'], J['cabeca'], J['pescoco'], random.Random(8)

    def novelos(nome, sup, pai, n, t0, t1, ang, a, b):     # a lã em tufos redondos
        ja = []
        for k in range(n * 5):
            p, nn, _ = sup.ponto(rnd.uniform(t0, t1), rnd.uniform(-ang, ang))
            if len(ja) >= n: break
            if any((p - o).length < a * 1.05 for o in ja): continue
            ja.append(p); s = rnd.uniform(a, b); bola('%s%d' % (nome, k), s, tuple(p + nn * s * 0.12), ('la', 'la', 'la2', 'la3')[k % 4], pai, seg=10)
    novelos('nt', J['tr'], c, 150, 0.04, 0.96, 170, 6, 9.4); novelos('np', J['ps'], pe, 52, 0.05, 0.85, 170, 5.4, 7.6); novelos('nc', J['cr'], cb, 16, 0.04, 0.34, 72, 3.6, 5)
    for s in (-1, 1):           # chifre enrolado do lado da cabeça
        pts, ra = [], []
        for k in range(26):
            t = k / 25; a = 1.9 + t * 7.6; q = 12.4 * (1 - t * 0.72); pts.append(((11 + 9 * t) * s, 3 + math.cos(a) * q, 4 + math.sin(a) * q)); ra.append(4.6 * (1 - t) ** 0.7 + 0.5)
        cone('chi%d' % s, pts, ra, 'chifre', cb, 12)
        for k in range(3, 21, 3):
            bola('chn%d%d' % (s, k), ra[k] * 1.07, pts[k], 'chifre2', cb, esc=(1, 0.5, 1), seg=8)
    o = anel('col', 20.6, 2, (0, -11, 0), 'manta', pe, rot=(r(64), 0, 0)); tubo('sino', 6, 2.6, 10, (0, -21, -17), 'cobre', pe, lados=16); bola('bad', 2, (0, -21, -23), 'preto', pe, seg=8)
    fardos(J, 39, 40, y=4, z=10, rolo=True, curto=0.62)
    for k in range(6):          # fitas de reza
        cone('fit%d' % k, [(-30 + k * 12, -11, 50 - abs(k - 2.5) * 3), (-31 + k * 12, -14, 36 - abs(k - 2.5) * 3)], (1.8, 1.5), ('manta', 'manta2', 'azul')[k % 3], c, 4)


CARGA = {**B2.CARGA, 'azul': '#2e6fae', 'azul2': '#1e4a7e', 'latao': '#c89a48', 'madeira': '#9a7248', 'cobre': '#c4703c', 'luz': '#ffe08a'}
B.BICHOS.update({
    'capivarao': (capivarao, B2.pose_quatro, (330, 300, 165, 236), ANDA + ['dano', 'caido'], {**CARGA, 'pelo': '#9a6a40', 'pelo2': '#6e482c', 'claro': '#c49a68', 'orelha': '#7a5238', 'pata': '#4a3428', 'olho': '#2a1a10', 'focinho': '#6a4a36', 'folha': '#5e8a3c', 'flor': '#e8e4f6', 'passaro': '#e8c03a', 'fardo': '#8a7a3e', 'fardo_escuro': '#5a5228'}, {}),
    'mulaferro': (mulaferro, B2.pose_quatro, (300, 330, 150, 262), ANDA + ['dano', 'caido'], {**CARGA, 'chapa': '#6e6a6c', 'chapa2': '#4a4648', 'ferrugem': '#a4552c', 'aco': '#b4b2b0', 'orelha': '#8a4a2c', 'brasa': '#ff8a30', 'olho': '#ffd070'}, {}),
    'cascolargo': (cascolargo, B2.pose_quatro, (400, 380, 200, 290), ANDA + ['dano', 'caido'], {**CARGA, 'couro': '#7a8468', 'couro2': '#565e4a', 'casco': '#5c4a38', 'casco2': '#80664a', 'casco3': '#947a56', 'chifre': '#a89a70', 'craca': '#d8d0bc', 'coral': '#d0705a', 'olho': '#e0b040', 'lona': '#d8ccb0'}, {}),
    'pisaleve': (pisaleve, B2.pose_quatro, (300, 360, 150, 288), ANDA + ['dano', 'caido'], {**CARGA, 'pelo': '#e0b078', 'pelo2': '#b07c48', 'claro': '#f4e2c0', 'orelha': '#d4967a', 'pata': '#a07850', 'olho': '#3a2414'}, {}),
    'lanudo': (lanudo, B2.pose_quatro, (330, 300, 165, 220), ANDA + ['dano', 'caido'], {**CARGA, 'la': '#e4e0da', 'la2': '#ccc6c4', 'la3': '#f4f2ee', 'cara': '#4e4650', 'cara2': '#6e6470', 'orelha': '#6e6470', 'chifre': '#a89478', 'chifre2': '#7a6650', 'casco': '#2e2a30', 'olho': '#e8c860', 'fardo': '#5e5a78', 'fardo_escuro': '#3e3a54'}, {}),
})

if __name__ == '__main__':
    B.main()
