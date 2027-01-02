"""Rahal: os bichos de carga de cada região (veja bichos.py e bichos2.py).

    python3 bichos4.py bode --amostras=11
"""
import math
import random

import bichos as B
import bichos2 as B2
from bichos import Pele, Vector, anel, bola, caixa, cone, fio, pelos, r, tubo, vazio

ANDA, LUTA = B.ANDA, B.LUTA


# ---------- Bode-de-fenda: chifre em parafuso, saia de pelo comprida, casco largo que agarra na pedra; carga alta e estreita ----------
def bode(J):
    B2.quatro(J, dict(nome='bode', alt=66, pele='pelo', passo=15, corre=29, sobe=12, bal=0.9,
        tronco=[(0, -38, 3, 9, 12), (0, -31, 4, 16, 21), (0, -14, 2, 18, 22), (0, 6, 1, 17.4, 20), (0, 24, 1, 15.6, 17.4), (0, 35, -1, 10.6, 12), (0, 40, -4, 4, 5)],
        pelos=((380, 'pelo', dict(comp=5.6, grosso=1.5, solta=0.3)), (150, 'pelo2', dict(comp=6, grosso=1.5, ang=(-34, 34), solta=0.4)),
               (240, 'claro', dict(comp=12, grosso=1.6, ang=(84, 276), solta=0.25, desce=1.5)), (110, 'pelo', dict(comp=11, grosso=1.6, ang=(76, 284), solta=0.3, desce=1.4))),
        pesc_em=(0, -31, 9), pescoco=[(0, 8, -6, 13, 17), (0, -5, 3, 11.4, 14.6), (0, -14, 16, 8.6, 10.4), (0, -18, 27, 7.4, 8.4)],
        pelos_pesc=((130, 'pelo', dict(comp=5, grosso=1.4)), (190, 'claro', dict(comp=13, grosso=1.5, ang=(110, 250), solta=0.4, desce=1.5))),
        cab_em=(0, -17, 28), cabeca=[(0, 8, 1, 5, 5.8), (0, 1, 2.4, 8.4, 8.2), (0, -6, 0.8, 8.2, 7.8), (0, -15, -4, 6.2, 6.4), (0, -23, -7.4, 5.6, 5.6), (0, -27, -8.8, 3.8, 4)],
        focinho=[(0, -19, -6, 6.0, 5.8), (0, -24, -8, 5.4, 5.0), (0, -27.6, -9.2, 3.6, 3.6)], focinho_cor='claro', nariz=((0, -28, -7), 2.2),
        mand_em=(0, -8, -5.4), mand=(17.6, 4.2, 2.6), queixo_cor='claro', olho_em=(7.4, -7, 3.4, 1.9), orelha=((7.4, 3, 4), (-6, 104, 16), 3.6, 14, 1.3),
        cauda_em=(0, 37, 3), cauda=((7, 2.6, 2.6, 'pelo2', 24), (6, 2.8, 1.8, 'claro', 34)), cauda_ang=(64, 20), cauda_pelo=6,
        perna_f=((9.6, -25, -5), (30, 24, 9), ((10.4, 5.4), (5.2, 3.6), (3.4, 3.4)), -26, -4, 1), perna_t=((9.6, 26, -4), (28, 24, 16), ((13, 5.4), (5.2, 3.2), (3.2, 3.4)), 30, 16, -1),
        pe=B2.casco(4.6, 6.2, 'casco'), pernas_cor=('pelo', 'pelo2', 'claro'), deitado=18, prep=(34, 26), bote=(20, 6), abre=4))
    c, cb, pe, rnd = J['corpo'], J['cabeca'], J['pescoco'], random.Random(6)
    for s in (-1, 1):        # os chifres em parafuso, abertos em V
        eixo = lambda t: Vector(((3.2 + 19 * t) * s, 1 + 15 * t, 7 + 47 * t))
        for fase, m in ((0, 'chifre'), (math.pi, 'chifre2')):
            pts, ra = [], []
            for k in range(31):
                t = k / 30; q, a = 2.5 * (1 - t) + 0.15, t * 4.6 * math.pi * s + fase
                pts.append(tuple(eixo(t) + Vector((math.cos(a) * q, math.sin(a) * q, 0)))); ra.append(3.3 * (1 - t) ** 0.8 + 0.2)
            cone('ch%d%d' % (s, fase > 0), pts, ra, m, cb, 12)
    for k in range(26):      # barba comprida
        x = rnd.uniform(-3, 3)
        cone('barb%d' % k, [(x, -7 - rnd.uniform(0, 7), -2.4), (x * 1.3, -10, -10), (x * 0.7, -8, -21 + rnd.uniform(-2, 6))], (1.7, 1.3, 0.1), ('claro', 'pelo2')[k % 3 == 0], J['mandibula'], 6)
    for k in range(16):      # topete
        x = rnd.uniform(-5, 5); cone('top%d' % k, [(x, 1, 7), (x * 1.2, -7, 9), (x * 1.3, -12.6, 3 + rnd.uniform(-2, 2))], (1.7, 1.4, 0.1), 'pelo2', cb, 6)
    o = anel('col', 12.6, 1.7, (0, -8, 4), 'manta', pe, rot=(r(38), 0, 0)); o.scale.y = 1.16
    tubo('sino', 4.4, 2.0, 7.6, (0, -23, -6), 'latao', pe, lados=16); bola('badalo', 1.5, (0, -23, -10.6), 'preto', pe, seg=8)
    # a carga: manta listrada, armação de pau, dois cestos altos e estreitos bem encostados (ele passa na beirada da pedra)
    Pele([(0, -17, 3, 20, 23.6), (0, -8, 3, 21.4, 25), (0, 12, 2, 20.6, 23.4), (0, 21, 2, 18.6, 21)]).faz('manta', 'manta', c)
    for k, (y, q) in enumerate(((-14, 21.3), (-9, 21.9), (13, 21), (18, 20))):
        o = anel('barra%d' % k, q, 1.0, (0, y, 3), ('manta2', 'azul')[k % 2], c, rot=(r(90), 0, 0)); o.scale.y = 1.13
    for y in (-11, 15):
        for s in (-1, 1):
            fio('arm%d%d' % (y, s), [(23 * s, y, 8), (14 * s, y, 26), (-5 * s, y, 39)], 1.7, 'madeira', c)
    for s in (-1, 1):
        ce = vazio('ce%d' % s, (27.4 * s, 2, 12), c, (0, r(3 * s), 0))
        caixa('cec%d' % s, (12, 30, 34), (0, 0, 0), 'fardo', ce, 3.6, dobra=0.5)
        for k in range(6):
            caixa('cel%d%d' % (s, k), (13, 31, 1.8), (0, 0, -14 + k * 5.6), 'fardo_escuro', ce, 0.8)
        for y in (-8, 8):
            caixa('cet%d%d' % (s, y), (13.8, 2.2, 35), (0, y, 0), 'corda', ce, 0.6)
        for k in range(4):
            bola('cem%d%d' % (s, k), 5.0, (0, -10 + k * 6.6, 17), ('lona', 'manta2', 'lona', 'azul')[k], ce, esc=(1, 0.9, 0.7), seg=14)
    tubo('rolo', 6.4, 6.4, 34, (0, 2, 33), 'lona', c, rot=(r(90), 0, 0), lados=16)
    for y in (-8, 12):
        anel('ata%d' % y, 6.7, 1.1, (0, y, 33), 'corda', c, rot=(r(90), 0, 0))
    for k in range(4):       # corda enrolada na anca
        o = anel('cor%d' % k, 7 - k * 0.4, 1.2, (0, 27.5, 21 + k * 2.1), 'corda', c); o.rotation_euler.x = r(-8)


B.BICHOS.update({
    'bode': (bode, B2.pose_quatro, (260, 290, 130, 214), ANDA + ['dano', 'caido'],
             {**B2.CARGA, 'pelo': '#8c6448', 'pelo2': '#4a342a', 'claro': '#e6d4b4', 'orelha': '#c08a72', 'chifre': '#8a7862', 'chifre2': '#584a3e', 'casco': '#33292a', 'olho': '#e0a83c', 'latao': '#c89a48', 'madeira': '#9a7248', 'azul': '#3e9a94'}, {}),
})

if __name__ == '__main__':
    B.main()
