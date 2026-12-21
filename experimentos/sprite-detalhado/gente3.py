"""Rahal: terceiro grupo do elenco com cara própria: a gente das Fendas, a Vila do Trilho, a Lua e a Guilda.

    python3 experimentos/sprite-detalhado/gente3.py osha                    # folha inteira em mvp-deserto/arte/gente/
    python3 experimentos/sprite-detalhado/gente3.py osha --previa=/tmp/x    # só parado e um passo, para olhar
"""
import math
import os
import random
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, BASE, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, junta, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, gola, jeito_calca, jeito_saia, lagarto, m_junta, pernas, pes_lagarto, quadril, saia  # noqa: E402


def faixa_cintura(pai, raio, z, mat, h=5, ach=0.78):
    c = tubo('faixa_c', raio, raio + 0.2, h, (0, 0, z), mat, pai, lados=30, dobra=0.4)
    c.scale = (1, ach, 1)


def oculos_sal(cab, z=5.0, y=-10.5, mat='madeira', larg=8.0):
    """Óculos do sal: duas conchas de madeira com uma fresta fina, para o clarão não entrar."""
    for s in (-1, 1):
        bola('osal_%d' % s, 5.0, (larg * s, y, z), mat, cab, esc=(0.95, 1.0, 0.9), seg=20)
        caixa('osal_f_%d' % s, (6.4, 1.6, 1.1), ((larg + 0.9) * s, y - 4.4, z), 'olho', cab, 0.2, rot=(0, 0, r(26 * s)))
    caixa('osal_p', (larg * 1.4, 2.2, 1.8), (0, y - 1.6, z + 0.4), 'couro_escuro', cab, 0.5)
    an = tubo('osal_t', 13.2, 13.2, 2.4, (0, 1.6, z + 1.2), 'couro_escuro', cab, lados=30)
    an.scale = (1, 1.1, 1)


# ---------- Tesh: o vendedor de sal, atarracado, avental claro cheio de pó, balança na cintura, óculos do sal ----------
def tesh(J):
    pel, tr, cab = junta(J, dict(coxa=33, canela=31, quadril=9, ombro=17.5, ombro_z=38, cab_z=73, cab_y=-4))
    caixa('quadril', (26, 17, 14), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
    pes_lagarto(J, k=1.08)
    caixa('camisa', (30, 19, 36), (0, 0, 24), 'camisa', tr, 9, dobra=0.9)
    bola('barriga', 13.4, (0, -3, 12), 'camisa', tr, esc=(1.14, 0.84, 0.85))
    gola(tr, 6.0, 40, y=-9.8, decote=(9, 9), pele='ventre')
    av = J['avental'] = vazio('avental', (0, -11.6, 9), pel)
    caixa('av_peito', (21, 2.4, 24), (0, -13.0, 22), 'pano_claro', tr, 1.2, dobra=0.5, rot=(r(4), 0, 0))
    caixa('av_saia', (25, 2.4, 36), (0, -2.4, -13), 'pano_claro', av, 1.2, dobra=0.8)
    caixa('av_bolso', (15, 1.8, 10), (0, -4.0, -8), 'pano_sujo', av, 0.8)
    for k, (x, z) in enumerate(((-7, -22), (6, -18), (2, -27), (-3, 2))):     # pó de sal batido no pano
        caixa('po%d' % k, (5, 0.8, 4), (x, -3.8, z), 'sal', av, 0.6, rot=(0, r(20 * k), 0))
    for s in (-1, 1):
        caixa('av_alca_%d' % s, (3.2, 1.8, 16), (8.4 * s, -10.6, 37), 'couro', tr, 0.5, rot=(r(-12), r(4 * s), 0))
        caixa('av_cos_%d' % s, (3.2, 1.6, 38), (0, 10.2, 26), 'couro', tr, 0.5, rot=(0, r(30 * s), 0))
    faixa_cintura(pel, 15.4, 12, 'couro_escuro', 4)
    bl = vazio('balanca', (16.4, -4, 3), pel)                                  # balança de prato
    fio('bal_h', [(0, -7, 0), (0, 0, 1.6), (0, 7, 0)], 0.7, 'ouro', bl)
    for s in (-1, 1):
        fio('bal_c%d' % s, [(0, 7 * s, 0), (0, 7 * s, -9)], 0.4, 'ouro', bl)
        tubo('bal_p%d' % s, 3.8, 2.4, 1.6, (0, 7 * s, -9), 'ouro', bl, lados=16)
    sc = vazio('saco', (-15.6, -5, 1), pel)
    bola('saco', 6.2, (0, 0, -5), 'pano_sujo', sc, esc=(0.85, 0.95, 1.15))
    anel('saco_a', 2.6, 0.9, (0, 0, 2), 'corda', sc)
    bola('saco_sal', 2.6, (0, 0, 3), 'sal', sc, esc=(1, 1, 0.6))
    bracos(J, 1.04, 'dobrada', mk=1.08, garras='garra')
    lagarto(J, tr, cab, foc=0.6, crista='nuca', grosso=1.14)
    oculos_sal(cab, z=13.0, y=-7.6, larg=6.6)                                  # levantados na testa


# ---------- Osha: a mais velha. Curvada, manto roxo desbotado, colar de cristais de sal, cajado, escamas pálidas ----------
def osha(J):
    pel, tr, cab = junta(J, dict(coxa=30, canela=28, quadril=7.4, ombro=13.4, ombro_z=36, cab_z=68, cab_y=-9, braco=24, antebraco=21))
    sa, alt = saia(J, 11.5, 18.4, 0.84, 9, 1.4, faixas=((0.78, 'ouro', 1.2), (0.9, 'saia_faixa', 5)), rasgo=2)
    for lado, s in LADOS:
        for q, dx in enumerate((-3.4, 0, 3.4)):
            bola('dedao_%s%d' % (lado, q), 2.4, (dx, -12.4, -7.0), 'pele', J['tornozelo_' + lado], esc=(0.95, 1.6, 0.8))
    caixa('camisa', (22, 15, 33), (0, 0, 22), 'camisa', tr, 6.5, dobra=1.0)
    bola('corcunda', 11, (0, 5, 32), 'manto', tr, esc=(1.15, 0.7, 0.9))
    mt = J['manto'] = vazio('manto', (0, 0.6, 44), tr)
    pano('manto', 11.4, 20.6, 60, 'manto', mt, ach=0.82, abre=(0, 78), pregas=9, fundo=1.5, rasgo=4, semente=6, bico=5)
    pano('manto_b', 19.6, 20.6, 4, 'saia_faixa', mt, (0, 0, -50), ach=0.82, abre=(0, 78), pregas=9, fundo=1.4)
    for k in range(9):                                                        # ondas do mar bordadas nas costas
        g = 100 + k * 20
        x, y = em_volta(19.4, g, 0.82)
        anel('onda%d' % k, 2.6, 0.6, (x, y, -41 - (k % 2) * 3), 'ouro', mt, rot=(r(90), 0, r(g)))
    pano('gola_m', 7.2, 15.2, 11, 'manto_claro', tr, (0, -1, 46), ach=0.86, pregas=8, fundo=1.0)
    cordao = [(em_volta(12.6, a, 0.95)[0], em_volta(12.6, a, 0.95)[1] - 2.6, 41 - 9.5 * math.cos(r(a * 1.15))) for a in range(-70, 71, 14)]
    fio('colar', cordao, 0.7, 'ouro', tr)                                     # três cristais de sal num cordão, o do meio maior
    for k, (a, h) in enumerate(((-28, 6), (0, 10), (28, 6))):
        x, y = em_volta(13.2, a, 0.95)
        cone('cristal%d' % k, 1.9 + h * 0.06, 0.4, h, 'cristal', tr, (x, y - 3.2, 40.5 - 9.5 * math.cos(r(a * 1.15)) - h * 0.5), (r(180), 0, 0), 6)
    bracos(J, 0.84, 'larga', dobra_mat='manto_claro', mk=0.98, fechada=True, garras='garra')
    bg = J['bengala'] = vazio('cajado', (0, -3, -6), J['punho_dir'])
    fio('caj', [(0, 0, 34), (1.6, 0, 18), (-0.8, 0.4, 0), (1.0, 0, -22), (-0.6, 0, -46), (0, 0, -68)], 1.6, 'madeira', bg)
    fio('caj_g', [(0, 0, 34), (-4, 0, 40), (-1, 0, 47), (5, 0, 44), (4, 0, 38)], 1.3, 'madeira', bg)
    cone('caj_sal', 3.0, 0.5, 9, 'cristal', bg, (0.6, 0, 40), (0, r(12), 0), 6)
    for k in range(3):
        fio('caj_f%d' % k, [(0, 0, 31 - k), (2.6 + k, -1, 26), (2 + k * 1.6, -1, 18 - k * 2)], 0.7, ('fita', 'ouro', 'manto_claro')[k], bg)
    lagarto(J, tr, cab, foc=0.86, chifres=True, cilios=False, grosso=0.9)
    for s in (-1, 1):                                                         # barbelas e rugas de quem já trocou muita pele
        for k in range(3):
            fio('barbela_%d%d' % (s, k), [((4 + k * 1.6) * s, -12 + k * 4, -9), ((4.6 + k * 1.8) * s, -12.6 + k * 4, -14 - k), ((4 + k * 1.8) * s, -11.6 + k * 4, -19 + k * 2)], 1.0, 'ventre', cab)
        caixa('ruga_%d' % s, (5, 1.2, 1.0), (8.4 * s, -11.0, 0.2), 'escamas', cab, 0.3, rot=(0, r(-18 * s), r(26 * s)))
        anel('argola_%d' % s, 2.2, 0.6, (11.4 * s, 13, 13.4), 'ouro', cab, rot=(r(30), r(60), 0))
    pano('veu', 10.4, 15.4, 27, 'manto_claro', cab, (0, 4.4, 10.6), ach=0.96, abre=(0, 150), pregas=6, fundo=1.1)
    anel('tiara', 12.6, 1.1, (0, 2.0, 8.4), 'ouro', cab, rot=(r(9), 0, 0), esc=(1, 1.1, 1))
    cone('tiara_s', 1.8, 0.4, 6, 'sal', cab, (0, -11.4, 12.4), (r(12), 0, 0), 6)


# ---------- Rukh, o guia: comprido e magro, panos vermelhos, rosto coberto, óculos do sal, vara de bandeiras nas costas ----------
def rukh(J):
    pel, tr, cab = junta(J, dict(coxa=41, canela=38, quadril=7.6, ombro=15, ombro_z=41, cab_z=79, cab_y=-4))
    caixa('quadril', (21, 14, 14), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
    pes_lagarto(J, k=0.94)
    for lado, s in LADOS:                                                     # faixas de pano nas canelas
        for k in range(5):
            anel('perneira_%s%d' % (lado, k), 5.4 - k * 0.12, 1.2, (0, 0, -15 - k * 3.0), 'pano_claro', J['joelho_' + lado], rot=(r(8 * (k % 2)), 0, 0))
    caixa('camisa', (24, 14.5, 38), (0, 0, 25), 'camisa', tr, 7, dobra=1.0)
    pano('tunica', 12.0, 17.0, 27, 'camisa', pel, (0, 0, 14), ach=0.76, pregas=8, fundo=1.2, abre=(0, 40), rasgo=4)
    faixa_cintura(pel, 13.0, 13, 'fita', 7)
    for k in range(2):
        caixa('faixa_p%d' % k, (4.4, 1.8, 22 - k * 5), (-8 - k * 4, -10.4 + k * 1.6, -2 + k * 2), 'fita' if k else 'fita_clara', pel, 0.7, rot=(r(-4), r(6 + k * 5), 0), dobra=0.6)
    mt = J['manto'] = vazio('manto', (0, 1, 45), tr)
    pano('capa', 11.4, 18.4, 36, 'fita', mt, ach=0.8, abre=(0, 96), pregas=8, fundo=1.5, rasgo=6, semente=8)
    pano('lenco', 7, 14.6, 13, 'fita', tr, (0, -0.8, 50), ach=0.88, pregas=8, fundo=1.2, bico=-4)
    caixa('tira', (3.2, 1.8, 42), (0, -9.4, 25), 'couro', tr, 0.5, rot=(0, r(-32), 0))
    ca = vazio('cantil', (13.8, -3, 2), pel)
    tubo('cantil', 6.0, 6.0, 5, (2.4, 0, 0), 'couro', ca, rot=(0, r(90), 0), lados=20)
    tubo('cantil_g', 1.7, 1.7, 4, (0, 0, 9.2), 'madeira', ca, lados=10)
    vr = vazio('varas', (-6, 10.4, 34), tr, (0, r(-13), 0))                   # as bandeirinhas que marcam o caminho
    for k in range(4):
        x, h = -4 + k * 2.6, 34 + (k * 7) % 12
        tubo('vara%d' % k, 0.7, 0.8, 34 + h, (x, (k % 2) * 1.6, h), 'madeira', vr, lados=8)
        caixa('band%d' % k, (10, 0.9, 7), (x - 5.4, (k % 2) * 1.6, h - 4.4), 'fita' if k % 2 else 'fita_clara', vr, 0.3, rot=(0, r(6 - k * 5), 0), dobra=0.8)
    tubo('aljava', 6.0, 5.2, 26, (0, 0.6, 0), 'couro', vr, lados=18)
    anel('aljava_b', 6.0, 0.9, (0, 0.6, -1), 'couro_escuro', vr)
    bracos(J, 0.88, 'dobrada', mk=1.0, garras='garra')
    lagarto(J, tr, cab, foc=0.8, grosso=0.9)
    oculos_sal(cab, z=4.8, y=-9.8, larg=7.8)
    bola('capuz', 14.0, (0, 4.2, 4.2), 'fita', cab, esc=(1.02, 1.05, 0.98), seg=28)
    for k in range(4):
        anel('capuz_v%d' % k, 13.7 - k * 0.7, 2.2, (0, 2.6 + k * 0.7, 7.6 + k * 2.2), 'fita_clara' if k == 1 else 'fita', cab, rot=(r(12 - k * 4), r(8 - k * 6), 0))
    fio('capuz_c', [(-6, 15, 8), (-11, 20, 0), (-10, 21, -16), (-13, 19, -30)], 2.3, 'fita', cab)


# ---------- Sira, do pouso: jovem, crista de leque, vestido azul-petróleo, cobertor dobrado no braço, pés molhados de sal ----------
def sira(J):
    pel, tr, cab = junta(J, dict(coxa=36, canela=33, quadril=7.4, ombro=12.8, ombro_z=38.5, cab_z=74, cab_y=-4, braco=24, antebraco=21))
    sa, alt = saia(J, 10.8, 18.8, 0.82, 10, 1.6, faixas=((0.62, 'ouro', 1.0), (0.94, 'sal', 3.4)))
    for lado, s in LADOS:
        for q, dx in enumerate((-3.4, 0, 3.4)):
            bola('dedao_%s%d' % (lado, q), 2.4, (dx, -12.4, -7.0), 'pele', J['tornozelo_' + lado], esc=(0.95, 1.6, 0.8))
    caixa('camisa', (20.5, 13.4, 35), (0, 0, 24), 'camisa', tr, 6.2, dobra=0.8)
    caixa('ventre', (7, 2, 13), (0, -6.6, 36), 'ventre', tr, 1.4)
    for s in (-1, 1):
        caixa('decote_%d' % s, (2.4, 2.0, 16), (4.8 * s, -7.0, 36), 'ouro', tr, 0.6, rot=(0, r(-18 * s), 0))
    faixa_cintura(sa, 11.6, 5, 'fita', 8, 0.82)
    for s in (-1, 1):
        fio('laco_%d' % s, [(4 * s, 9.6, 1), (8 * s, 12, -8), (6 * s, 13, -22)], 1.8, 'fita', sa)
    for k in range(4):                                                        # chaves de osso das camas
        ch = vazio('chave%d' % k, (-9.4 + k * 1.7, -9.4, -4), sa, (0, r(12 - k * 8), 0))
        tubo('chv%d' % k, 0.8, 0.8, 8, (0, 0, 0), 'garra', ch, lados=8)
        anel('chv_a%d' % k, 1.6, 0.5, (0, 0, 1), 'garra', ch, rot=(r(90), 0, 0))
    bracos(J, 0.8, 'curta', mk=0.92, fechada=True, garras='garra')
    for k in range(3):
        anel('puls%d' % k, 3.7, 0.7, (0, 0, -8 - k * 2), ('ouro', 'sal', 'fita')[k], J['cotovelo_esq'])
    cb = vazio('cobertor', (0, -15.5, 21), tr)                                # os cobertores dobrados
    for k, m in enumerate(('manta1', 'manta2', 'manta3')):
        caixa('manta%d' % k, (23 - k, 12, 5), (0, 0, k * 5.0), m, cb, 2.2, dobra=0.5)
        caixa('manta_l%d' % k, (3, 12.6, 5.3), (-6 + k * 5, 0, k * 5.0), 'sal' if k != 1 else 'ouro', cb, 1.8)
    lagarto(J, tr, cab, foc=0.62, crista='nuca', cilios=True, grosso=0.84)
    for k in range(5):                                                        # contas penduradas na crista
        bola('conta%d' % k, 1.3, (-13 - k * 0.5, 3 + k * 1.6, -2 - k * 4.4), ('ouro', 'sal', 'fita')[k % 3], cab, seg=10)
    fio('tiara', [(-12, 0, 9), (-7, -8.6, 11.4), (0, -11, 12.4), (7, -8.6, 11.4), (12, 0, 9)], 1.0, 'fita', cab)


# ---------- Velha Joana: miúda e curva, tranças brancas, xale roxo remendado, colher de pau, cesta ----------
def joana(J):
    pel, tr, cab = junta(J, dict(coxa=26, canela=24, quadril=8, ombro=14, ombro_z=33, cab_z=57.5, cab_y=-3, braco=22, antebraco=18))
    sa, alt = saia(J, 14, 22.5, 0.86, 10, 1.4, faixas=((0.88, 'saia_faixa', 5),))
    for k, (g, t) in enumerate(((-34, 0.6), (24, 0.72), (140, 0.55))):
        x, y = em_volta(14 + 8.5 * t ** 0.85 + 0.6, g, 0.86)
        caixa('rem%d' % k, (8, 1.6, 8), (x, y, -alt * t), ('remendo', 'xale', 'saia_faixa')[k], sa, 0.6, rot=(0, r(12), r(g)))
    caixa('camisa', (26, 18, 31), (0, 0, 20), 'camisa', tr, 8.5, dobra=0.9)
    bola('busto', 10, (0, -5, 23), 'camisa', tr, esc=(1.25, 0.8, 0.72))
    bola('cintura', 13.6, (0, 0, 8), 'camisa', pel, esc=(1, 0.86, 0.5))
    bola('corcunda', 9, (0, 5, 29), 'xale', tr, esc=(1.1, 0.7, 0.9))
    pano('xale', 9.4, 21.5, 24, 'xale', tr, (0, 0.6, 41), ach=0.86, abre=(0, 40), pregas=9, fundo=1.0, bico=10)
    pano('xale_b', 20.4, 21.8, 3, 'xale_claro', tr, (0, 0.6, 21), ach=0.86, abre=(0, 40), pregas=9, fundo=1.0)
    caixa('no', (6, 4, 5), (0, -13.4, 30), 'xale_claro', tr, 1.6)
    for s in (-1, 1):
        caixa('no_p%d' % s, (4, 2, 11), (3.4 * s, -13.6, 23), 'xale_claro', tr, 0.8, rot=(0, r(-16 * s), 0), dobra=0.6)
    tubo('pescoco', 4.8, 5.4, 10, (0, -1, 46), 'pele', tr)
    bracos(J, 0.92, 'dobrada', mk=0.9, fechada=True)
    ct = vazio('cesta', (0, 0, -9), J['cotovelo_esq'], (r(88), 0, 0))         # a alça fica no antebraço dobrado
    J['lampiao'] = vazio('colher_v', (0, -2, -5), J['punho_dir'])
    fio('colher', [(0, 0, -5), (0, -1, 8), (0, -1.6, 19)], 1.1, 'madeira', J['lampiao'])
    bola('colher_c', 3.6, (0, -1.8, 22), 'madeira', J['lampiao'], esc=(0.95, 0.5, 1.25))
    anel('cesta_a', 8.4, 1.0, (0, 0, -8), 'madeira', ct, rot=(r(90), 0, r(90)))
    tubo('cesta', 9.6, 7.6, 10, (0, 0, -9), 'palha', ct, lados=22, dobra=0.5)
    anel('cesta_b', 9.6, 1.1, (0, 0, -9), 'madeira', ct)
    for k in range(5):
        x, y = em_volta(4.4, k * 72)
        bola('pao%d' % k, 3.6, (x, y, -8), 'pao' if k % 2 else 'fruta', ct, esc=(1, 1, 0.8))
    rosto(cab, sobr=0.9, sobr_ang=18, boca='mansa', nariz=1.15, idade=1, queixo=(1.12, 1.0, 0.86))
    for s in (-1, 1):
        bola('bochecha_%d' % s, 3.4, (7.2 * s, -8.4, -4.8), 'pele_rosada', cab, esc=(1, 0.7, 0.75))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    mechas(cab, mts, 7, raio=13.6, comp=1.0, fluxo=(0, 1.0, 0.0), linha=-1.0, voltas=(54, 34, 14), frente=False)
    for s in (-1, 1):
        for k in range(4):                                                    # o cabelo repartido que sai de baixo da touca
            fio('risca_%d%d' % (s, k), [((0.6 + k * 0.6) * s, -13.4, 7.6 - k * 0.3), ((5 + k) * s, -12.7, 6.2 - k * 0.9), ((10.6 + k * 0.4) * s, -9.4, 3.4 - k * 1.6)], 1.1, mts[k % 3], cab)
    for s in (-1, 1):                                                         # duas tranças que descem pela frente
        ps = [(12.2 * s, 0, -4), (13.6 * s, -4, -12), (12.4 * s, -10, -21), (10.6 * s, -13.4, -31), (9.8 * s, -14.6, -40)]
        for k in range(9):
            t = k / 8 * (len(ps) - 1)
            i = min(int(t), len(ps) - 2); f = t - i
            p = [ps[i][q] * (1 - f) + ps[i + 1][q] * f for q in range(3)]
            bola('tr_%d%d' % (s, k), 3.1 - k * 0.14, (p[0] + (k % 2 - 0.5) * 1.6, p[1], p[2]), mts[k % 2], cab, esc=(1, 0.9, 1.2), seg=12)
        anel('tr_a%d' % s, 1.9, 0.8, (9.8 * s, -14.6, -42), 'fita', cab)
        fio('tr_p%d' % s, [(9.8 * s, -14.6, -42), (9.6 * s, -14.8, -47)], 1.7, 'cabelo', cab)
    bola('touca', 14.7, (0, 1.6, 4.4), 'lenco', cab, esc=(1, 1, 0.94), seg=28)
    tb = tubo('touca_b', 14.3, 14.9, 3.4, (0, 0.2, 10.2), 'lenco_claro', cab, lados=30)
    tb.rotation_euler = (r(10), 0, 0)
    for s in (-1, 1):
        fio('touca_f%d' % s, [(0, -9.5, 15.4), (7 * s, -4, 17.6), (10 * s, 5, 15.6)], 0.7, 'lenco_claro', cab)


# ---------- Tobias, o guarda-linha: farda azul velha da ferrovia, quepe, bigodão, relógio de bolso, bandeira enrolada ----------
def tobias(J):
    pel, tr, cab = junta(J, dict(coxa=37, canela=34, quadril=8.4, ombro=16.4, ombro_z=40, cab_z=68.5))
    quadril(J, 25, 16)
    pernas(J, 1.0, cano=14)
    for lado, s in LADOS:
        caixa('galao_' + lado, (1.0, 2.6, 30), (7.6 * s, 0, -17), 'ouro_velho', J['coxa_' + lado], 0.3)
    caixa('camisa', (28, 17, 38), (0, 0, 26), 'camisa', tr, 7.5, dobra=0.8)
    pano('casaca', 14.0, 17.4, 24, 'camisa', pel, (0, 0, 13), ach=0.72, pregas=5, fundo=0.7, abre=(0, 30))
    pano('casaca_b', 16.8, 17.5, 2, 'camisa_clara', pel, (0, 0, -9.4), ach=0.72, pregas=5, fundo=0.7, abre=(0, 30))
    faixa_cintura(pel, 14.6, 13, 'couro_escuro', 5, 0.7)
    caixa('fivela', (6, 2, 5), (0, -11.0, 10.6), 'ouro_velho', pel, 0.8)
    for s in (-1, 1):
        for k in range(4):
            bola('bot_%d%d' % (s, k), 1.4, (5.0 * s, -9.6, 38 - k * 6.4), 'ouro_velho', tr, seg=10)
        caixa('ombreira_%d' % s, (9, 13, 2.2), (13.4 * s, 0, 45), 'camisa_clara', tr, 0.9, rot=(0, r(12 * s), 0))
        for k in range(4):
            tubo('omb_f%d%d' % (s, k), 0.6, 0.5, 5, (17.6 * s, -4.5 + k * 3, 44), 'ouro_velho', tr, lados=6)
    caixa('rem_cot', (2, 7, 8), (6.0, 0, 0), 'remendo', J['cotovelo_dir'], 0.8)
    tubo('gola_a', 6.6, 7.4, 6, (0, 0.2, 50), 'camisa_clara', tr, lados=24)
    tubo('pescoco', 5.0, 5.6, 11, (0, 0.4, 54), 'pele', tr)
    fio('corrente', [(5, -9.8, 24), (0, -11.6, 19), (-7, -10.6, 21)], 0.55, 'ouro_velho', tr)
    tubo('relogio', 3.2, 3.2, 1.6, (-8, -10.6, 18), 'ouro_velho', tr, rot=(r(86), 0, 0), lados=18)
    tubo('relogio_v', 2.4, 2.4, 0.8, (-8, -11.6, 18), 'pano_claro', tr, rot=(r(86), 0, 0), lados=16)
    bracos(J, 0.98, 'longa', mk=1.0, fechada=True)
    bd = J['lampiao'] = vazio('bandeira', (0, -3, -6), J['punho_dir'])
    tubo('band_c', 1.1, 1.1, 40, (0, 0, 9), 'madeira', bd, lados=10)
    tubo('band_p', 2.9, 2.3, 21, (0, 0, -7), 'bandeira', bd, lados=12, dobra=0.7)
    for z in (-11, -22):
        anel('band_a%d' % z, 2.9, 0.6, (0, 0, z), 'corda', bd)
    rosto(cab, sobr=1.35, sobr_ang=6, nariz=1.25, idade=1, queixo=(1.06, 0.98, 0.9))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    mechas(cab, mts, 9, comp=0.8, voltas=(30, 16, 4))
    for s in (-1, 1):                                                         # bigodão de pontas viradas
        for k in range(4):
            fio('big_%d%d' % (s, k), [(0.6 * s, -13.8, -4.8 - k * 0.7), (5 * s, -14.4, -7.4 - k * 0.5), (9.8 * s, -11.6, -7.6 - k * 0.3), (12.6 * s, -10.2, -3.6 + k * 0.4)], 1.35 - k * 0.12, mts[k % 3], cab)
        caixa('suica_%d' % s, (2.4, 5, 11), (12.4 * s, -2.6, -2.4), 'cabelo', cab, 0.8)
    qp = vazio('quepe', (0, 0.4, 9.5), cab, (r(-7), 0, 0))
    tubo('qp_b', 14.6, 14.4, 5.4, (0, 0, 5), 'camisa_clara', qp, lados=30)
    tubo('qp_t', 16.6, 14.4, 7, (0, 0, 11.6), 'camisa', qp, lados=30)
    bola('qp_c', 16.4, (0, 0, 11.4), 'camisa', qp, esc=(1, 1, 0.18), seg=26)
    anel('qp_f', 14.6, 0.7, (0, 0, 4.8), 'ouro_velho', qp)
    aba = tubo('qp_aba', 9.6, 10.4, 1.4, (0, -10.8, 1.4), 'couro_escuro', qp, lados=24)
    aba.rotation_euler = (r(16), 0, 0)
    aba.scale = (1.12, 0.8, 1)
    bola('qp_ins', 2.6, (0, -15.6, 7.4), 'ouro_velho', qp, esc=(1, 0.5, 1.1))


# ---------- Lua, a atravessadora: capuz e capa escura, cabelo curto branco de um lado, frascos no peito, luas de prata ----------
def lua(J):
    pel, tr, cab = junta(J, dict(coxa=38, canela=35, quadril=8.0, ombro=14.2, ombro_z=39.5, cab_z=69))
    quadril(J, 23, 14)
    pernas(J, 0.92, cano=25, cadarco=False, bk=0.94)
    caixa('camisa', (22, 13.6, 36), (0, 0, 25), 'camisa', tr, 6.4, dobra=0.7)
    bola('busto', 8.8, (0, -4.4, 30), 'camisa', tr, esc=(1.18, 0.75, 0.7))
    for s in (-1, 1):
        caixa('tira_%d' % s, (3.0, 1.6, 42), (0, -9.0, 26), 'couro', tr, 0.5, rot=(0, r(31 * s), 0))
    for k in range(4):                                                        # frascos e pacotinhos no cinto do peito
        t = -11 + k * 6.6
        tubo('frasco%d' % k, 1.8, 1.8, 6.4, (-t * 0.62, -11.0, 29 + t), ('vinho', 'vidro', 'ouro', 'vidro')[k], tr, lados=12, rot=(0, r(-31), 0))
        bola('rolha%d' % k, 1.4, (-t * 0.62 + 0.2, -11.0, 30.4 + t), 'madeira', tr, seg=10)
    pano('saiote', 12.4, 15.6, 17, 'camisa', pel, (0, 0, 13), ach=0.72, pregas=7, fundo=1.0, abre=(20, 90), rasgo=3)
    fc = vazio('faca', (-13.6, -2, 4), pel, (r(14), r(6), 0))
    caixa('bainha', (2.8, 5, 19), (0, 0, -8), 'couro_escuro', fc, 0.9)
    tubo('punho_f', 1.5, 1.5, 7, (0, 0, 8.6), 'prata', fc, lados=10)
    mt = J['manto'] = vazio('manto', (0, 1.4, 46), tr)
    pano('capa', 11.2, 20.4, 74, 'capa', mt, ach=0.8, abre=(0, 86), pregas=9, fundo=1.7, rasgo=6, semente=5)
    pano('capa_d', 10.8, 19.6, 72, 'capa_dentro', mt, (0, -0.8, 0), ach=0.78, abre=(0, 92), pregas=9, fundo=1.7, semente=5)
    for k in range(7):                                                        # as fases da lua na barra
        g = 80 + k * 33
        x, y = em_volta(19.6, g, 0.8)
        bola('fase%d' % k, 2.0, (x, y, -60), 'prata', mt, esc=(1.0 - 0.24 * abs(k - 3), 0.9, 1), seg=12)
    pano('gola_c', 6.8, 13.6, 10, 'capa', tr, (0, 0.4, 49), ach=0.84, pregas=7, fundo=1.0)
    bola('broche', 2.8, (0, -10.8, 42), 'prata', tr, esc=(1, 0.5, 1))
    bola('broche_v', 2.2, (1.3, -11.6, 42.6), 'capa', tr, esc=(1, 0.5, 1))
    tubo('pescoco', 4.0, 4.4, 11, (0, 0.4, 54), 'pele', tr)
    bracos(J, 0.84, 'longa', mk=0.9, dobra_mat='couro')
    for lado, s in LADOS:
        caixa('luva_' + lado, (6.4, 7.4, 5.4), (0, -0.8, -3), 'couro_escuro', J['punho_' + lado], 1.6)
    rosto(cab, sobr=1.05, sobr_ang=-6, boca='sorriso', nariz=0.86, queixo=(0.94, 0.95, 0.84))
    caixa('cicatriz', (0.9, 0.9, 9), (6.2, -11.8, -1.6), 'pele_funda', cab, 0.2, rot=(0, r(14), r(24)))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    mechas(cab, mts, 13, comp=1.0, solto=0.15)
    franja(cab, mts, 10, n=10, baixo=5.0, lado=8)
    for k in range(7):                                                        # a mecha branca
        fio('branca%d' % k, [(-3 - k * 0.7, -11.6 + k * 0.5, 12), (-9 - k * 0.4, -12 + k * 0.8, 6), (-12 - k * 0.2, -10.6 + k * 1.1, -3 - k % 3), (-10.6, -10.8 + k * 1.0, -12 - k % 4)], 1.25, 'branca' if k % 3 else 'cabelo_claro', cab)
    bola('capuz', 16.0, (0, 5.4, 3.6), 'capa', cab, esc=(1, 0.92, 1.06), seg=30)
    for s in (-1, 1):
        fio('capuz_b%d' % s, [(0, -8.8, 17.4), (9.6 * s, -6.4, 13.0), (14.4 * s, -4.0, 1), (12.8 * s, -4.4, -12), (8 * s, -7.6, -18)], 2.1, 'capa_clara', cab)
        fio('brinco_%d' % s, [(13.6 * s, -4.4, -6), (13.8 * s, -5, -11)], 0.4, 'prata', cab)
        bola('brinco_l%d' % s, 1.7, (13.8 * s, -5.2, -12.4), 'prata', cab, esc=(0.6, 0.6, 1.1))


# ---------- Odete da Guilda: grandona, macacão de lona, luvas grossas, chave inglesa enorme, cabelo raspado e grisalho ----------
def odete(J):
    pel, tr, cab = junta(J, dict(coxa=37, canela=34, quadril=9.6, ombro=19.4, ombro_z=40, cab_z=69.5))
    quadril(J, 29, 18, None)
    pernas(J, 1.14, bk=1.12, cano=17)
    for lado, s in LADOS:
        caixa('joelheira_' + lado, (11, 4.4, 12), (0, -6.4, 0), 'couro', J['joelho_' + lado], 1.8)
        caixa('bolso_c_' + lado, (3, 9, 12), (9.0 * s, 0, -19), 'calca_clara', J['coxa_' + lado], 1.0)
    caixa('camisa', (32, 19, 38), (0, 0, 26), 'camisa', tr, 8.6, dobra=0.9)
    bola('busto', 11, (0, -5, 31), 'camisa', tr, esc=(1.3, 0.76, 0.7))
    caixa('peitilho', (23, 3, 25), (0, -12.4, 22), 'calca', tr, 1.4, dobra=0.4, rot=(r(4), 0, 0))
    caixa('peit_bolso', (13, 2, 9), (0, -14.8, 25), 'calca_clara', tr, 0.8, rot=(r(4), 0, 0))
    tubo('macacao', 15.6, 15.6, 14, (0, 0, 15), 'calca', pel, lados=30, dobra=0.5).scale = (1, 0.72, 1)
    for s in (-1, 1):
        caixa('alca_%d' % s, (4.4, 2.0, 16), (9.0 * s, -10.8, 39), 'calca', tr, 0.6, rot=(r(-13), r(3 * s), 0))
        bola('alca_b%d' % s, 1.9, (9.0 * s, -14.0, 33.6), 'latao', tr, seg=12)
        caixa('alca_o%d' % s, (4.4, 18, 2.0), (9.4 * s, 0, 46), 'calca', tr, 0.6)
        caixa('alca_c%d' % s, (4.4, 2.0, 38), (3.8 * s, 10.4, 28), 'calca', tr, 0.6, rot=(0, r(14 * s), 0))
    tubo('eng', 4.6, 4.6, 1.8, (-1, -16.6, 24.6), 'latao', tr, rot=(r(90), 0, 0), lados=20)   # a engrenagem da Guilda
    for k in range(8):
        a = r(k * 45)
        caixa('eng_d%d' % k, (2.0, 1.6, 2.0), (-1 + math.cos(a) * 5.0, -16.6, 24.6 + math.sin(a) * 5.0), 'latao', tr, 0.2, rot=(0, -a, 0))
    bola('eng_f', 1.8, (-1, -17.8, 24.6), 'graxa', tr, seg=12)
    for k, (x, z, m) in enumerate(((-9, 8, 'graxa'), (8, 13, 'graxa'))):
        caixa('mancha%d' % k, (6, 1.0, 5), (x, -12.6, z), m, tr, 0.8, rot=(0, r(30 * k), 0))
    gola(tr, 6.4, 43, y=-10.4, decote=(8, 6))
    tubo('pescoco', 5.8, 6.6, 11, (0, 0.4, 54), 'pele', tr)
    pano('lenco', 7, 11.6, 7, 'lenco', tr, (0, -0.4, 50), ach=0.9, pregas=7, fundo=0.8, bico=-3)
    bracos(J, 1.12, 'dobrada', mk=1.2, fechada=True)
    for lado, s in LADOS:
        tubo('luva_c_' + lado, 6.6, 5.6, 7, (0, 0, -13), 'couro', J['cotovelo_' + lado], lados=18)
        caixa('luva_' + lado, (8.6, 9.6, 8.4), (0, -1, -5), 'couro', J['punho_' + lado], 2.4)
    ch = J['lampiao'] = vazio('chave', (0, -4, -7), J['punho_dir'])
    caixa('ch_cabo', (3.4, 2.8, 46), (0, 0, -9), 'metal', ch, 0.9)
    caixa('ch_pega', (4.2, 3.6, 12), (0, 0, 6), 'lenco', ch, 1.2)
    caixa('ch_boca', (13, 4.2, 9), (1.4, 0, -34), 'metal', ch, 1.8)
    caixa('ch_vao', (5.4, 4.8, 7), (2.4, 0, -38), 'graxa', ch, 0.4)
    tubo('ch_rosca', 2.2, 2.2, 5, (-3.8, 0, -28), 'latao', ch, lados=12)
    rosto(cab, sobr=1.3, sobr_ang=-3, boca='sorriso', nariz=1.15, idade=1, queixo=(1.16, 1.0, 0.92))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    bola('raspado', 14.0, (0, 2.0, 3.2), 'raspado', cab, esc=(1, 1, 0.98), seg=28)
    for k in range(3):                                                        # topete alto, penteado para trás
        for q in range(7):
            x = -6 + q * 2
            fio('top%d%d' % (k, q), [(x * 0.9, -11.6 + k * 4, 11 + k * 1.6), (x, -11 + k * 5, 17.6 - abs(x) * 0.25), (x * 1.05, -3 + k * 6, 18.6 - abs(x) * 0.3 - k), (x * 1.1, 5 + k * 5, 14.6 - k * 3.4)], 1.7, mts[(k + q) % 3], cab)
    for s in (-1, 1):
        anel('brinco_%d' % s, 2.0, 0.55, (14.0 * s, -0.8, -6.6), 'latao', cab, rot=(0, r(90), 0))
    ol = tubo('oc_t', 14.7, 14.7, 2.6, (0, 0.6, 8.2), 'couro_escuro', cab, lados=30)
    ol.rotation_euler = (r(7), 0, 0)
    for s in (-1, 1):
        tubo('oc_%d' % s, 4.2, 4.6, 3.6, (5.0 * s, -15.4, 9.0), 'latao', cab, rot=(r(80), 0, 0), lados=18)
        tubo('oc_v%d' % s, 3.2, 3.2, 0.9, (5.0 * s, -16.0, 9.1), 'vidro', cab, rot=(r(80), 0, 0), lados=16)


# ---------- cores ----------
CORES = {
    'tesh': {'pele': '#9aa07a', 'escamas': '#717a58', 'ventre': '#d6cfa4', 'olho_reptil': '#e8a838', 'garra': '#e4d8ba', 'crista': '#b06a3a', 'crista_clara': '#d8965a', 'camisa': '#8a5a44', 'camisa_clara': '#a87660', 'calca': '#5a5248',
             'pano_claro': '#d8ceb4', 'pano_sujo': '#b4a888', 'sal': '#f4f0e8', 'ouro': '#d8a440', 'corda': '#c0a470'},
    'osha': {'pele': '#b4ac94', 'bota': '#b4ac94', 'sola': '#5a4a3a', 'escamas': '#8a8270', 'ventre': '#e0d8c0', 'olho_reptil': '#a8d4d8', 'garra': '#8a7a62', 'camisa': '#5a4a70', 'camisa_clara': '#7a6a90', 'saia': '#4c4060', 'saia_faixa': '#8a7a50', 'manto': '#5e4470', 'manto_claro': '#8268a0',
             'sal': '#f0eeea', 'cristal': '#a8dce0', 'ouro': '#d8a440', 'fita': '#b03a34'},
    'rukh': {'pele': '#7a8a6a', 'escamas': '#56664a', 'ventre': '#c8c49a', 'olho_reptil': '#f0b030', 'garra': '#d8ccae', 'camisa': '#c8b48a', 'camisa_clara': '#e0d0a8', 'calca': '#6a5c48', 'fita': '#a8342a', 'fita_clara': '#cc5a42', 'pano_claro': '#d8ccb0'},
    'sira': {'pele': '#a8a472', 'bota': '#a8a472', 'sola': '#5a4a3a', 'escamas': '#827e52', 'ventre': '#e0d8a8', 'olho_reptil': '#f0c040', 'garra': '#e4d8ba', 'crista': '#c0503a', 'crista_clara': '#e08a54', 'camisa': '#26707a', 'camisa_clara': '#4696a0', 'saia': '#26707a', 'fita': '#d8743c',
             'ouro': '#dcaa48', 'sal': '#f0ece2', 'manta1': '#a04a3a', 'manta2': '#4a6a8a', 'manta3': '#c89a50'},
    'joana': {'pele': '#a86e4c', 'pele_funda': '#7a4a32', 'pele_rosada': '#bc7458', 'iris': '#5a6a5a', 'cabelo': '#d8d4cc', 'cabelo_claro': '#f0ece4', 'cabelo_escuro': '#aaa49a', 'camisa': '#a08a5e', 'camisa_clara': '#c0aa7c', 'saia': '#5e5a44', 'saia_faixa': '#9a5a3a',
              'xale': '#6a4a7c', 'xale_claro': '#9070a4', 'remendo': '#3e6a6a', 'bota': '#46301f', 'lenco': '#d0c4a4', 'lenco_claro': '#ece2c6', 'palha': '#c49a54', 'pao': '#c08040', 'fruta': '#8a3a2e', 'fita': '#b03a34'},
    'tobias': {'pele': '#c48c66', 'pele_funda': '#966246', 'iris': '#4a5a3a', 'cabelo': '#7a6450', 'cabelo_claro': '#a08a72', 'cabelo_escuro': '#54443a', 'camisa': '#34486a', 'camisa_clara': '#4e668c', 'calca': '#2e3a50', 'bota': '#32261e', 'ouro_velho': '#c09848',
               'remendo': '#7a6a50', 'pano_claro': '#ece4cc', 'bandeira': '#b8382e', 'corda': '#c4a468'},
    'lua': {'pele': '#8a5a40', 'pele_funda': '#5e3a2a', 'pele_clara': '#b07a58', 'iris': '#8a7ac0', 'cabelo': '#1c1822', 'cabelo_claro': '#3a3444', 'cabelo_escuro': '#121016', 'branca': '#dcd8e4', 'camisa': '#4a3a5e', 'camisa_clara': '#6a5880', 'calca': '#3a3440', 'bota': '#2a2226',
            'capa': '#2c2a40', 'capa_clara': '#4a4868', 'capa_dentro': '#6a2e4a', 'prata': '#c8ccd8', 'vinho': '#a03a44', 'vidro': '#6aa4a0', 'ouro': '#d8a440'},
    'odete': {'pele': '#7e4e36', 'pele_funda': '#573424', 'pele_clara': '#a87050', 'iris': '#3a2414', 'cabelo': '#8a868a', 'cabelo_claro': '#b6b2b4', 'cabelo_escuro': '#5c585c', 'raspado': '#5a4440', 'camisa': '#c8b894', 'camisa_clara': '#e0d2b0', 'calca': '#3e6266', 'calca_clara': '#568084',
              'bota': '#3e2c20', 'latao': '#d0a040', 'graxa': '#2e2a28', 'lenco': '#c8703a', 'vidro': '#8ac0bc'},
}


# ---------- jeitos ----------
def na_mao(f, nome):
    """O que a pessoa de saia segura fica em pé no mundo (cajado, colher)."""
    def g(J, q):
        f(J, q)
        soma = sum(J[p].rotation_euler.x for p in ('tronco', 'ombro_dir', 'cotovelo_dir', 'punho_dir'))
        J[nome].rotation_euler = (-soma, 0, 0) if q != 'caido' else (0, 0, 0)
    return g


def m_osha(J, a, q):
    braco(J, 'dir', -30 - a * 6, 10, -44)


def m_sira(J, a, q):      # os cobertores no colo
    for l in ('esq', 'dir'):
        braco(J, l, -6 + a * 2, 8, -88, 0, -24)


def m_joana(J, a, q):
    braco(J, 'esq', -10, 10, -86, 0, -18)
    braco(J, 'dir', -20 - a * 5, 8, -84)


def m_tobias(J, a, q):
    braco(J, 'dir', -12 - a * 8, 8, -30)
    if q == 'parado':
        braco(J, 'esq', 40, 22, -96, 0, -64)


def m_lua(J, a, q):
    if q == 'parado':
        braco(J, 'dir', 38, 24, -98, 0, -64)
        J['cabeca'].rotation_euler.z = r(8)


def m_odete(J, a, q):
    braco(J, 'dir', -10 - a * 8, 10, -26)


def m_tesh(J, a, q):
    if q == 'parado':
        braco(J, 'esq', -8, 8, -46)
        braco(J, 'dir', -8, 8, -46)


NOVOS = {
    'tesh': (tesh, jeito_calca(3, 0.85, m_tesh), (200, 230, 100, 198), ANDA),
    'osha': (osha, na_mao(jeito_saia(12, 0.6, m_osha), 'bengala'), (200, 226, 100, 194), ANDA),
    'rukh': (rukh, jeito_calca(4, 0.95), (210, 262, 105, 228), ANDA),
    'sira': (sira, jeito_saia(0, 0.7, m_sira), (200, 230, 100, 198), ANDA),
    'joana': (joana, na_mao(jeito_saia(8, 0.6, m_joana), 'lampiao'), (170, 190, 85, 164), ANDA),
    'tobias': (tobias, jeito_calca(1, 0.9, m_tobias), (180, 222, 90, 190), ANDA),
    'lua': (lua, jeito_calca(2, 1.0, m_lua), (180, 220, 90, 190), ANDA),
    'odete': (odete, jeito_calca(2, 0.95, m_odete), (190, 220, 95, 190), ANDA),
}
N.GENTE.clear()
N.GENTE.update(NOVOS)
N.CORES.update({k: {**BASE, **v} for k, v in CORES.items()})
ESC = lambda t=0.40: {'pele': (0.30, [(0.0, 'escamas'), (t, 'pele')])}
N.MANCHAS_DE.update({'tesh': ESC(), 'osha': ESC(0.46), 'rukh': ESC(0.44), 'sira': ESC(0.36)})

if __name__ == '__main__':
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
