"""Rahal: quarto grupo do elenco com cara própria: os presos das Correntes, os Filhos do Sal, quem ocupa os lugares vazios
e os mestres das caravanas.

    python3 experimentos/sprite-detalhado/gente4.py nair                    # folha inteira em mvp-deserto/arte/gente/
    python3 experimentos/sprite-detalhado/gente4.py nair --previa=/tmp/x    # só parado e um passo, para olhar
"""
import math
import os
import random  # noqa: F401
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, BASE, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, junta, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, gola, jeito_calca, jeito_saia, lagarto, m_junta, pernas, pes_lagarto, quadril, saia  # noqa: E402
from gente3 import faixa_cintura, na_mao, oculos_sal  # noqa: E402

CAB = ('cabelo', 'cabelo_claro', 'cabelo_escuro')


# ---------- peças que mais de um usa ----------
def humano(J, alt=1.0, larg=1.0, barriga=0, busto=0, cano=14, bk=1.0, cinto='couro_escuro', cab_y=0, cadarco=True, saias=None, dec=(8, 11), com_gola=True, camisa='camisa'):
    """Corpo de gente: alt estica as pernas, larg alarga o tronco. saias: (raio de cima, raio da barra, faixas)."""
    pel, tr, cab = junta(J, dict(coxa=36 * alt, canela=33 * alt, quadril=8.6 * larg, ombro=16.2 * larg, ombro_z=38.5, cab_z=66.5, cab_y=cab_y))
    if saias:
        saia(J, saias[0], saias[1], 0.82, 11, 1.4, faixas=saias[2] if len(saias) > 2 else (), rasgo=saias[3] if len(saias) > 3 else 0)
    else:
        quadril(J, 24 * larg, 15 * larg, cinto)
        pernas(J, larg ** 0.7, bk=bk, cano=cano, cadarco=cadarco)
    caixa('camisa', (25 * larg, 15.5 * larg, 36), (0, 0, 25), camisa, tr, 7 * larg, dobra=0.9)
    if barriga:
        bola('barriga', barriga, (0, -3, 13), camisa, tr, esc=(1.15, 0.86, 0.85))
    if busto:
        bola('busto', busto, (0, -4.6, 30), camisa, tr, esc=(1.24, 0.75, 0.7))
    if com_gola:
        gola(tr, 5.4 * larg, 41, y=-8.2 * larg, decote=dec)
    tubo('pescoco', 4.9 * larg ** 0.6, 5.5 * larg ** 0.6, 11, (0, 0.4, 53), 'pele', tr)
    return pel, tr, cab


def escamado(J, alt=1.0, larg=1.0, barriga=0, k=1.0, saias=None, camisa='camisa', cab_y=-4, dec=(8, 9)):
    pel, tr, cab = junta(J, dict(coxa=36 * alt, canela=34 * alt, quadril=8.4 * larg, ombro=16 * larg, ombro_z=39, cab_z=75, cab_y=cab_y))
    if saias:
        saia(J, saias[0], saias[1], 0.84, 9, 1.4, faixas=saias[2] if len(saias) > 2 else (), rasgo=saias[3] if len(saias) > 3 else 0)
    else:
        caixa('quadril', (24 * larg, 15.5 * larg, 14), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
        pes_lagarto(J, k=k)
    caixa('camisa', (26 * larg, 16 * larg, 37), (0, 0, 24.5), camisa, tr, 8 * larg, dobra=0.9)
    if barriga:
        bola('barriga', barriga, (0, -3, 12), camisa, tr, esc=(1.14, 0.84, 0.85))
    if dec:
        gola(tr, 5.4 * larg, 40, y=-8.4 * larg, decote=dec, pele='ventre')
    return pel, tr, cab


def tira(tr, mat='couro', lado=1, y=9.8, larg=3.4, compr=43):
    """Correia atravessada no peito e nas costas."""
    caixa('tira', (larg, 1.8, compr), (0, -y, 25), mat, tr, 0.5, rot=(0, r(-33 * lado), 0))
    caixa('tira_c', (larg, 1.8, compr), (0, y, 25), mat, tr, 0.5, rot=(0, r(33 * lado), 0))
    caixa('tira_f', (5, 1.6, 4.4), (4 * lado, -y - 1.2, 31), 'metal', tr, 0.5, rot=(0, r(-33 * lado), 0))


def bolsa(pel, x=-15, mat='couro', k=1.0, y=-2):
    caixa('bolsa', (6 * k, 12 * k, 13 * k), (x, y, 0), mat, pel, 1.8)
    caixa('bolsa_t', (6.8 * k, 12.6 * k, 6 * k), (x, y, 5 * k), 'couro_escuro', pel, 1.6)
    caixa('bolsa_f', (1.4, 2.8, 3), (x + (3.6 * k if x > 0 else -3.6 * k), y, 1.6), 'metal', pel, 0.4)


def lenco_cabeca(cab, mat='lenco', no=True, z=3.6):
    bola('lenco', 14.7, (0, 1.4, z), mat, cab, esc=(1, 1, 0.98), seg=30)
    b = tubo('lenco_barra', 14.3, 14.8, 3.0, (0, -0.2, z + 5.8), mat + '_claro', cab, lados=30)
    b.rotation_euler = (r(10), 0, 0)
    if no:
        bola('lenco_n', 2.8, (0, 15.6, 1), mat + '_claro', cab)
        for s in (-1, 1):
            caixa('lenco_no_%d' % s, (5, 2.6, 11), (3.4 * s, 15.6, -5), mat, cab, 1.0, rot=(r(-12), r(-16 * s), 0), dobra=0.6)


def turbante(cab, mat='fita', claro='fita_clara', z=0):
    bola('turb', 14.4, (0, 1.6, 4.4 + z), mat, cab, esc=(1.02, 1.03, 0.95), seg=28)
    for k in range(5):
        anel('turb%d' % k, 14.0 - k * 1.3, 2.5, (0, 1.4, 6.8 + z + k * 2.3), claro if k % 2 else mat, cab, rot=(r(9 - k * 5), r((-1) ** k * 8), 0))


def ferida(pai, x, y, z, mat='bandagem', h=9, raio=5.6):
    for k in range(3):
        anel('band%d%d%d' % (x, z, k), raio, 1.3, (x, y, z - k * h / 3), mat, pai, rot=(r(6 * (k % 2)), r(-5 * k), 0))


# ---------- Sesh: preso novo, magro, camisa em trapos, algemas arrebentadas, crista baixa ----------
def sesh(J):
    pel, tr, cab = escamado(J, 0.98, 0.88, k=0.92)
    pano('trapo', 12.4, 14.6, 13, 'camisa', pel, (0, 0, 13), ach=0.74, pregas=7, fundo=1.0, rasgo=8, semente=2)
    fio('corda_c', [(-11, -7.6, 13), (0, -10, 12), (11, -7.6, 13), (12, 6, 13), (0, 9.4, 13), (-12, 6, 13), (-11, -7.6, 13)], 1.0, 'corda', pel)
    fio('corda_p', [(5, -9.8, 12), (6.4, -11, 5), (5.4, -11, -2)], 0.9, 'corda', pel)
    for k, (x, z) in enumerate(((-6, 20), (5, 14), (7, 31))):
        caixa('rasgo%d' % k, (6, 1.4, 2.2), (x, -7.6, z), 'ventre', tr, 0.5, rot=(0, r(24 - k * 30), 0))
    bracos(J, 0.8, 'curta', mk=0.98, garras='garra')
    for lado, s in LADOS:                                       # as algemas que ele ainda não conseguiu tirar
        co = J['cotovelo_' + lado]
        tubo('algema_' + lado, 5.0, 5.0, 4, (0, 0, -14.5), 'metal', co, lados=16)
        for k in range(3):
            anel('elo_%s%d' % (lado, k), 1.7, 0.6, (2.4 * s, -4.4, -17 - k * 2.8), 'metal', co, rot=(r(90 * (k % 2)), r(90), 0))
    lagarto(J, tr, cab, foc=0.72, crista='nuca', grosso=0.86)
    caixa('marca', (4.4, 1.0, 1.2), (6.4, -11.6, -1.4), 'ventre', cab, 0.3, rot=(0, r(-20), r(30)))


# ---------- Varo: preso velho de guerra, enorme, chifre quebrado, peito enfaixado, coleira de ferro ----------
def varo(J):
    pel, tr, cab = escamado(J, 1.02, 1.28, barriga=13, k=1.2, camisa='pele', dec=None)
    for k in range(4):
        caixa('ventre%d' % k, (16 - k, 2.4, 6), (0, -11.4 - (1.2 if k in (0, 1) else 0), 12 + k * 7), 'ventre', tr, 1.2)
    for k in range(4):                                          # faixas no peito
        b = tubo('faixa%d' % k, 17.4, 17.4, 4.2, (0, 0, 25 + k * 4.4), 'bandagem', tr, lados=30)
        b.scale, b.rotation_euler = (1, 0.72, 1), (r(4 * (-1) ** k), r(7), 0)
    bola('sangue', 3.2, (-7, -12.8, 29), 'sangue', tr, esc=(1.2, 0.3, 0.9))
    faixa_cintura(pel, 17.6, 11, 'couro_escuro', 5)
    pano('tanga', 16.6, 18.6, 22, 'camisa', pel, (0, 0, 9), ach=0.76, pregas=8, fundo=1.2, rasgo=6, semente=5)
    bracos(J, 1.16, 'nada', mat='pele', mk=1.2, garras='garra')
    for lado, s in LADOS:
        for k in range(3):
            bola('esc_o_%s%d' % (lado, k), 4.6 - k * 0.5, (3 * s, -1, 1 - k * 5), 'escamas', J['ombro_' + lado], esc=(0.7, 1.1, 0.8))
        tubo('algema_' + lado, 6.4, 6.2, 5, (0, 0, -13.5), 'metal', J['cotovelo_' + lado], lados=16)
    lagarto(J, tr, cab, foc=1.0, crista='espinhos', chifres=True, grosso=1.24)
    cone('toco', 3.2, 2.4, 6, 'osso', cab, (8.0, 6.4, 13.4), (r(-58), r(16), 0), 9)
    an = tubo('coleira', 9.4, 9.8, 5, (0, -1, 50), 'metal', tr, lados=24)
    an.rotation_euler = (r(12), 0, 0)
    anel('coleira_a', 2.4, 0.8, (0, -11.6, 46), 'metal', tr, rot=(r(90), 0, 0))
    caixa('cic_v', (1.4, 1.0, 9), (-7.6, -12.4, 4), 'ventre', cab, 0.3, rot=(0, r(16), r(-28)))


# ---------- Nila, Filha do Sal: moça das Fendas, vestido cor de mel, contas na crista, cesto de cristais no quadril ----------
def nila(J):
    pel, tr, cab = escamado(J, 0.92, 0.84, saias=(10.6, 17.4, ((0.72, 'fita', 1.6), (0.86, 'sal', 2.6), (0.94, 'fita', 1.6))))
    faixa_cintura(pel, 11.6, 11.6, 'fita', 6, 0.8)
    for k in range(9):
        x, y = em_volta(11.8, -64 + k * 16, 0.8)
        bola('conta%d' % k, 1.3, (x, y - 0.6, 7.6 + 2.0 * math.cos(r((k - 4) * 20))), 'sal' if k % 2 else 'cristal', pel, seg=8)
    pano('ombros', 7.4, 14.4, 11, 'camisa_clara', tr, (0, -0.6, 45), ach=0.84, pregas=9, fundo=1.0)
    bracos(J, 0.76, 'curta', mk=0.86, garras='garra')
    ce = vazio('cesto', (14.6, -4, 9), pel, (0, r(8), 0))
    tubo('cesto', 9.0, 6.4, 10, (0, 0, 4), 'palha', ce, lados=22)
    for z in (3.6, -0.4, -4):
        anel('cesto_a%d' % z, 8.4 + z * 0.24, 0.8, (0, 0, z), 'madeira', ce)
    for k in range(7):
        a = k * 51
        cone('cr%d' % k, 2.2, 0.4, 8 + (k % 3) * 2, 'cristal' if k % 2 else 'sal', ce, (4.4 * math.cos(r(a)), 4.4 * math.sin(r(a)), 7), (r(16 * math.sin(r(a)) * -1), r(16 * math.cos(r(a))), 0), 6)
    lagarto(J, tr, cab, foc=0.6, crista='nuca', cilios=True, grosso=0.8)
    for s in (-1, 1):
        for k in range(3):
            fio('fita_%d%d' % (s, k), [(12 * s, 7, 4 - k * 4), (15 * s, 9, -2 - k * 4), ((14 + k) * s, 9, -12 - k * 3)], 0.7, ('fita', 'sal', 'cristal')[k], cab)
            bola('ct_%d%d' % (s, k), 1.5, ((14 + k) * s, 9, -13 - k * 3), 'sal', cab, seg=8)


# ---------- Oru, Filho do Sal: carregador, camisa azul aberta, canga no ombro com dois baldes de água da gruta ----------
def oru(J):
    pel, tr, cab = escamado(J, 1.0, 1.0)
    caixa('peito_v', (9, 2.0, 24), (0, -8.2, 28), 'ventre', tr, 1.6)
    for s in (-1, 1):
        caixa('aberta_%d' % s, (4, 2.6, 28), (6.4 * s, -8.8, 25), 'camisa_clara', tr, 1.0, rot=(0, r(-5 * s), 0))
    faixa_cintura(pel, 13.8, 12, 'palha', 5)
    for lado, s in LADOS:
        for k in range(3):
            anel('per_%s%d' % (lado, k), 5.5, 1.1, (0, 0, -18 - k * 3), 'palha', J['joelho_' + lado])
    cg = J['canga'] = vazio('canga', (0, 5.6, 46), tr)
    fio('canga', [(-37, 0, -2), (-20, 0, 2), (0, 0, 2.6), (20, 0, 2), (37, 0, -2)], 2.0, 'madeira', cg)
    caixa('canga_p', (18, 7, 3), (0, -1, 1.2), 'pano_claro', cg, 1.2)
    for s in (-1, 1):
        b = vazio('balde_%d' % s, (35 * s, 0, -2), cg)
        for g in (-1, 1):
            fio('bal_c%d%d' % (s, g), [(0, 0, 0), (0, 6.6 * g, -27)], 0.55, 'corda', b)
        tubo('balde%d' % s, 7.4, 6.0, 13, (0, 0, -27), 'madeira', b, lados=18)
        for z in (-29, -36):
            anel('bal_a%d%d' % (s, z), 7.2 + (z + 29) * 0.1, 0.7, (0, 0, z), 'metal', b)
        tubo('agua%d' % s, 6.4, 6.4, 0.8, (0, 0, -27.2 + 0.6), 'agua', b, lados=18)
    bracos(J, 0.94, 'dobrada', mk=1.04, fechada=True, garras='garra')
    lagarto(J, tr, cab, foc=0.8, crista='espinhos', grosso=0.98)
    oculos_sal(cab, z=12.0, y=-7.8, larg=6.6)


# ---------- Nair: cozinheira da parada, forte, lenço florido, avental, concha na mão ----------
def nair(J):
    pel, tr, cab = humano(J, 0.9, 1.1, barriga=12.6, busto=11, saias=(15, 23, ((0.9, 'fita', 3.4),)))
    faixa_cintura(pel, 16.4, 10, 'fita', 6)
    av = J['saia']
    caixa('av_saia', (23, 2, 38), (0, -16.6, -20), 'pano_claro', av, 0.9, rot=(r(-8), 0, 0), dobra=0.8)
    caixa('av_bolso', (13, 1.8, 9), (0, -17.6, -14), 'pano_sujo', av, 0.8, rot=(r(-8), 0, 0))
    caixa('av_molho', (6, 1, 5), (6, -19.6, -27), 'fita', av, 0.8, rot=(r(-8), r(18), 0))
    caixa('av_peito', (18, 2, 19), (0, -11.8, 25), 'pano_claro', tr, 1.0, dobra=0.5)
    for s in (-1, 1):
        caixa('av_a_%d' % s, (2.8, 1.8, 14), (7.4 * s, -10.4, 39), 'pano_claro', tr, 0.4, rot=(r(-14), r(5 * s), 0))
    colher = J['bengala'] = vazio('concha', (0, -4, -6), J['punho_dir'])
    tubo('con_c', 1.0, 1.0, 26, (0, 0, 14), 'madeira', colher, lados=8)
    bola('con_b', 4.0, (0, -1.6, 15), 'metal', colher, esc=(1, 1, 0.75))
    bracos(J, 1.04, 'dobrada', mk=0.98, fechada=True)
    rosto(cab, sobr=1.0, sobr_ang=12, boca='sorriso', nariz=1.15, queixo=(1.24, 1, 0.92))
    for s in (-1, 1):
        bola('boch_%d' % s, 3.4, (7.0 * s, -8.4, -4.6), 'pele_rosada', cab, esc=(1, 0.7, 0.8))
        anel('brinco_%d' % s, 2.2, 0.6, (13.8 * s, -0.8, -7.4), 'ouro', cab, rot=(0, r(90), 0))
    lenco_cabeca(cab)
    for k in range(12):                                         # flores do lenço
        a, q = r(k * 137), 4 + (k * 5) % 9
        x, y = math.cos(a) * q, math.sin(a) * q
        bola('flor%d' % k, 1.5, (x, 1.4 + y, 3.6 + 14.3 * math.sqrt(max(0.05, 1 - (q / 15) ** 2))), 'ouro' if k % 2 else 'pano_claro', cab, esc=(1, 1, 0.6), seg=8)
    for s in (-1, 1):
        fio('mecha_%d' % s, [(8 * s, -11, 8), (12.4 * s, -8.6, 3), (12.8 * s, -7.6, -5)], 1.3, 'cabelo', cab)


# ---------- Seu Onofre: velho magro de chapéu de palha, camisa sem manga, enxada, calça curta e sandália ----------
def onofre(J):
    pel, tr, cab = humano(J, 0.92, 0.9, cab_y=-2.6, cano=6, cadarco=False)
    bola('corcunda', 8, (0, 4.4, 33), 'camisa', tr, esc=(1.1, 0.6, 0.8))
    for s in (-1, 1):
        caixa('susp_%d' % s, (2.6, 1.6, 31), (6.4 * s, -8.8, 25), 'couro', tr, 0.4)
        caixa('susp_c_%d' % s, (2.6, 1.6, 32), (4 * s, 8.6, 25), 'couro', tr, 0.4, rot=(0, r(12 * s), 0))
    caixa('remendo', (7, 1.6, 8), (0, -6.6, 0), 'remendo', J['joelho_dir'], 0.6, rot=(0, r(9), 0))
    pontos('rem_c', (-3, -7.6, 3.6), (3, -7.6, 3.4), 3, 'costura', J['joelho_dir'])
    bracos(J, 0.8, 'curta', mk=0.96, fechada=True)
    en = J['bengala'] = vazio('enxada', (0, -3, -6), J['punho_dir'])
    tubo('enx_c', 1.3, 1.5, 88, (0, 0, 28), 'madeira', en, lados=9)
    caixa('enx_l', (13, 9, 1.8), (0, -5, 27), 'metal', en, 0.6, rot=(r(28), 0, 0))
    tubo('enx_a', 2.2, 2.2, 4, (0, 0, 29), 'metal', en, lados=10)
    rosto(cab, sobr=1.5, sobr_ang=12, boca='mansa', nariz=1.35, idade=1, queixo=(0.98, 0.95, 0.86))
    mechas(cab, CAB, 9, comp=0.9, solto=0.2, voltas=(16, 4), frente=False)
    for s in (-1, 1):
        caixa('big_%d' % s, (6.4, 2, 2.6), (3.2 * s, -13.2, -6.2), 'cabelo_claro', cab, 0.8, rot=(0, r(22 * s), r(10 * s)))
    ch = chapeu(cab, 'palha', 'fita', aba=27, copa=(10.6, 13.8, 10), cai=5, onda=1.0)
    for k in range(4):
        anel('ch_t%d' % k, 15.6 + k * 3.2, 0.45, (0, 0, 1.6 - k * 1.1), 'palha_escura', ch, esc=(1, 0.95, 1))


# ---------- Ruk: Escamado pedreiro, macacão remendado, marreta no cinto, tábua no ombro ----------
def ruk(J):
    pel, tr, cab = escamado(J, 0.96, 1.14, barriga=11, k=1.1)
    caixa('mac_p', (20, 2.6, 21), (0, -11.0, 21), 'calca', tr, 1.2, dobra=0.5)
    caixa('mac_b', (10, 1.8, 7), (0, -12.8, 23), 'calca_clara', tr, 0.7)
    for s in (-1, 1):
        caixa('mac_a_%d' % s, (3.4, 1.8, 15), (7.6 * s, -9.8, 37), 'calca', tr, 0.5, rot=(r(-13), r(5 * s), 0))
        bola('mac_f_%d' % s, 1.7, (7.6 * s, -12.2, 31), 'ouro', tr)
        caixa('mac_c_%d' % s, (3.4, 1.8, 40), (2.6 * s, 9.6, 25), 'calca', tr, 0.5, rot=(0, r(16 * s), 0))
    faixa_cintura(pel, 15.6, 11, 'couro_escuro', 4)
    mr = vazio('marreta', (-16.4, -2, 8), pel, (r(6), r(6), 0))
    tubo('mar_c', 1.2, 1.3, 26, (0, 0, 2), 'madeira', mr, lados=9)
    caixa('mar_h', (6, 11, 6), (0, 0, 3), 'metal', mr, 1.0)
    caixa('rem', (8, 1.6, 9), (0, -7.2, -10), 'remendo', J['coxa_esq'], 0.6, rot=(0, r(12), 0))
    bracos(J, 1.04, 'dobrada', mk=1.12, fechada=True, garras='garra')
    tb = vazio('tabuas', (-15, 0, 50), tr, (0, 0, 0))            # duas tábuas no ombro esquerdo
    caixa('tabua', (9, 74, 2.4), (0, 2, 0), 'madeira', tb, 0.4)
    caixa('tabua2', (8, 66, 2.2), (0.6, 7, 2.6), 'madeira_clara', tb, 0.4, rot=(0, 0, r(2)))
    caixa('tab_pano', (11, 12, 3), (0, 0, -2.4), 'pano_claro', tb, 1.0)
    lagarto(J, tr, cab, foc=0.9, crista='espinhos', grosso=1.1)
    fio('lapis', [(13, -5, 9), (13, 6, 11)], 0.9, 'ouro', cab)


# ---------- Dalva do Lampião: mineira de cabelo curto, xale verde, lampião erguido ----------
def dalva(J):
    pel, tr, cab = humano(J, 0.95, 0.94, busto=8.8, cano=17)
    pano('xale', 8.4, 18.6, 17, 'xale', tr, (0, 0.6, 46), ach=0.82, abre=(0, 40), pregas=8, fundo=1.1, bico=11, rasgo=3)
    pano('xale_b', 18.0, 18.9, 2.4, 'xale_claro', tr, (0, 0.6, 30.6), ach=0.82, abre=(0, 40), pregas=8, fundo=1.1)
    bola('broche', 2.0, (0, -9.6, 42), 'ouro', tr, esc=(1.2, 0.6, 1.2))
    bolsa(pel, 14.6, k=0.86)
    caixa('joelh', (9, 2.4, 9), (0, -6.8, 0), 'couro', J['joelho_esq'], 1.2)
    caixa('joelh2', (9, 2.4, 9), (0, -6.8, 0), 'couro', J['joelho_dir'], 1.2)
    bracos(J, 0.84, 'dobrada', mk=0.92, fechada=True)
    la = J['lampiao'] = vazio('lampiao', (0, -3, -7), J['punho_dir'])
    anel('lam_a', 4.0, 0.7, (0, 0, -3), 'metal', la, rot=(r(90), 0, 0))
    tubo('lam_t', 3.4, 5.4, 4, (0, 0, -6), 'metal', la, lados=16)
    tubo('lam_v', 4.8, 4.8, 9, (0, 0, -10), 'chama', la, lados=16)
    bola('lam_f', 2.8, (0, -3.2, -14.6), 'chama_clara', la, esc=(0.8, 0.8, 1.5))
    for a in range(4):
        x, y = em_volta(5.0, a * 90 + 45)
        tubo('lam_h%d' % a, 0.6, 0.6, 9.4, (x, y, -10), 'metal', la, lados=6)
    tubo('lam_b', 5.6, 6.0, 3.4, (0, 0, -19), 'metal', la, lados=16)
    rosto(cab, sobr=1.15, sobr_ang=6, boca='mansa', nariz=1.0, idade=1)
    mechas(cab, CAB, 14, comp=1.0, solto=0.24)
    franja(cab, CAB, 7, n=12, baixo=6.4, lado=5)
    bola('branca', 2.4, (-6.4, -13.4, 8), 'cabelo_claro', cab, esc=(0.6, 0.6, 2.0), rot=(0, r(20), 0))
    caixa('fuligem', (4.4, 1, 1.8), (7.0, -10.6, -4.0), 'fuligem', cab, 0.5, rot=(0, r(16), r(30)))


# ---------- Jari: Escamado que desmonta a Raspagem, avental de solda, óculos escuros redondos, pé de cabra ----------
def jari(J):
    pel, tr, cab = escamado(J, 1.04, 0.96)
    av = J['avental'] = vazio('avental', (0, -9.6, 9), pel)
    caixa('av_p', (18, 2.6, 23), (0, -10.4, 23), 'avental', tr, 1.2, dobra=0.4)
    caixa('av_s', (22, 2.6, 34), (0, -2.0, -12), 'avental', av, 1.2, dobra=0.7)
    for k, (x, z) in enumerate(((-6, -20), (5, -8), (3, -26))):
        bola('queima%d' % k, 2.2, (x, -3.6, z), 'fuligem', av, esc=(1.3, 0.25, 0.9))
    for s in (-1, 1):
        caixa('av_a_%d' % s, (3, 1.8, 15), (7 * s, -9.0, 38), 'couro_escuro', tr, 0.4, rot=(r(-12), r(4 * s), 0))
        caixa('av_c_%d' % s, (3, 1.8, 38), (0, 9.4, 26), 'couro_escuro', tr, 0.4, rot=(0, r(28 * s), 0))
    faixa_cintura(pel, 13.8, 12, 'couro_escuro', 4)
    for k in range(4):                                          # parafusos e chapas que ele guarda no cinto
        x, y = em_volta(14.0, 60 + k * 22, 0.78)
        anel('arruela%d' % k, 2.6, 0.9, (x, y, 3 - (k % 2) * 3), 'metal' if k % 2 else 'cobre', pel, rot=(r(90), 0, r(60 + k * 22)))
    bracos(J, 0.94, 'longa', mk=1.1, fechada=True, garras='garra')
    for lado, s in LADOS:
        tubo('luva_' + lado, 6.6, 5.4, 11, (0, 0, -11), 'couro', J['cotovelo_' + lado])
    pc = vazio('pecabra', (0, -3, -6), J['punho_dir'], (r(74), 0, 0))
    fio('pec', [(0, 0, -16), (0, 0, 16), (0, 0, 30), (0, -4, 35), (0, -9, 34)], 1.5, 'ferro', pc)
    lagarto(J, tr, cab, foc=0.78, crista='nuca', grosso=0.96)
    for s in (-1, 1):
        tubo('oc_%d' % s, 5.2, 4.6, 5, (8.4 * s, -13.2, 5), 'metal', cab, rot=(r(96), 0, r(30 * s)), lados=18)
        bola('oc_v%d' % s, 4.0, (9.4 * s, -13.6, 5), 'vidro_escuro', cab, esc=(0.9, 0.5, 0.9))
    t = tubo('oc_t', 13.4, 13.4, 2.6, (0, 1.6, 6.4), 'couro_escuro', cab, lados=30)
    t.scale = (1, 1.1, 1)


# ---------- Mestre Ubaldo: dono da caravana do oeste, barrigudo, turbante verde, barba trançada, casaco comprido, livro de contas ----------
def ubaldo(J):
    pel, tr, cab = humano(J, 0.94, 1.26, barriga=17, cano=16, cadarco=False)
    mt = J['manto'] = vazio('manto', (0, 0, 43), tr)
    pano('casaco', 16, 24, 66, 'casaco', mt, ach=0.78, abre=(0, 66), pregas=8, fundo=1.2)
    pano('casaco_b', 23, 24.2, 4, 'ouro', mt, (0, 0, -57), ach=0.78, abre=(0, 66), pregas=8, fundo=1.1)
    for s in (-1, 1):
        caixa('lap_%d' % s, (6, 2.6, 24), (9.4 * s, -12, 33), 'casaco_claro', tr, 1.0, rot=(0, r(-11 * s), 0))
    f = tubo('faixa_b', 19.4, 19.4, 9, (0, -1.4, 15), 'fita', pel, lados=32, dobra=0.5)
    f.scale = (1, 0.86, 1)
    caixa('faixa_p', (6, 2, 20), (10, -16, 0), 'fita', pel, 0.8, rot=(0, r(-6), 0), dobra=0.6)
    bracos(J, 1.14, 'larga', mat='casaco', dobra_mat='ouro', mk=1.04, fechada=True)
    lv = vazio('livro', (0, -5, -5), J['punho_esq'], (r(60), 0, r(16)))
    caixa('livro', (12, 4, 16), (3, 0, 2), 'couro', lv, 0.8)
    caixa('livro_p', (10.6, 3.0, 16.4), (3.8, 0, 2), 'pano_claro', lv, 0.3)
    rosto(cab, sobr=1.6, sobr_ang=8, boca='mansa', nariz=1.4, queixo=(1.32, 1.02, 0.96))
    barba(cab, 9, 1.28, CAB, volume=9.4)
    for s in (-1, 1):                                           # duas tranças na barba com argola de ouro
        for k in range(4):
            bola('tr_%d%d' % (s, k), 2.6 - k * 0.3, (3.2 * s, -14, -18 - k * 3.4), CAB[k % 3], cab, esc=(1, 0.8, 1), seg=12)
        anel('tr_a%d' % s, 1.9, 0.8, (3.2 * s, -14, -30), 'ouro', cab)
    turbante(cab, 'turbante', 'turbante_claro')
    bola('joia', 2.3, (0, -14.2, 12), 'fita', cab, esc=(1, 0.6, 1.3))
    anel('joia_a', 2.6, 0.7, (0, -14.2, 12), 'ouro', cab, rot=(r(90), 0, 0))


# ---------- Mestra Cidália: caravana do sal, alta, poncho listrado, chapéu preto de aba reta, trança grossa, corda no ombro ----------
def cidalia(J):
    pel, tr, cab = humano(J, 1.06, 0.96, busto=8.6, cano=20)
    mt = J['manto'] = vazio('manto', (0, 0, 46), tr)
    pano('poncho', 8, 22, 34, 'poncho', mt, ach=0.8, pregas=6, fundo=1.4, bico=4)
    for k, (t, m) in enumerate(((0.36, 'sal'), (0.48, 'fita'), (0.72, 'sal'), (0.84, 'azul'), (0.95, 'fita'))):
        rr = 8 + 14 * t ** 0.85
        pano('pon_l%d' % k, rr + 0.5, rr + 1.4, 2.4, m, mt, (0, 0, -34 * t), ach=0.8, pregas=6, fundo=1.4 * t)
    for k in range(4):                                          # laço de corda pendurado no ombro
        anel('laco%d' % k, 9.4 - k * 0.5, 1.0, (18.6 + k * 0.6, 0, 28 - k), 'corda', tr, rot=(r(8 * k), r(84), 0), esc=(1.3, 1, 1))
    bolsa(pel, -15.4)
    bracos(J, 0.9, 'longa', mk=0.94)
    rosto(cab, sobr=1.15, sobr_ang=-6, boca='seria', nariz=1.0, idade=1, queixo=(1.0, 0.95, 0.84))
    mechas(cab, CAB, 21, comp=1.1, frente=False)
    franja(cab, CAB, 3, n=8, baixo=8.6, lado=6)
    for k in range(8):                                          # a trança cai pela frente do ombro
        bola('tranca%d' % k, 3.5 - k * 0.2, (-9.4 - (k % 2) * 1.3, -8 - min(k, 3) * 1.6, -8 - k * 4.2), CAB[k % 3], cab, esc=(1, 0.85, 0.95), seg=14)
    anel('tranca_a', 2.2, 0.9, (-10, -13, -40), 'fita', cab)
    ch = chapeu(cab, 'chapeu', 'fita', aba=24, copa=(11.4, 13.6, 10), cai=1.4, onda=0.6)
    tubo('ch_chato', 11.6, 11.6, 1.4, (0, 0, 13.4), 'chapeu', ch, lados=28)


# ---------- Mestre Quirino: caravana do óleo, comprido e curvo, touca de couro com óculos, cachecol, manchas de óleo, funil ----------
def quirino(J):
    pel, tr, cab = humano(J, 1.1, 0.86, cano=18, cab_y=-3)
    caixa('colete', (23, 15.6, 31), (0, 0, 23), 'casaco', tr, 6, dobra=0.8)
    caixa('colete_v', (6, 2, 28), (0, -8.0, 25), 'camisa', tr, 1.0)
    for k in range(4):
        bola('botao%d' % k, 1.1, (4.6, -8.8, 14 + k * 6), 'cobre', tr, seg=8)
    for k, (x, z, q) in enumerate(((-7, 17, 3.4), (-4, 11, 2.0), (8, 28, 2.4))):
        bola('oleo%d' % k, q, (x, -8.2, z), 'oleo', tr, esc=(1.2, 0.3, 1.3))
    bola('oleo_p', 3.6, (0, -7.0, -16), 'oleo', J['coxa_esq'], esc=(1.1, 0.4, 1.7))
    pano('cachecol', 6.4, 12.4, 10, 'fita', tr, (0, -0.6, 51), ach=0.88, pregas=7, fundo=1.1)
    caixa('cach_p', (6.6, 2, 27), (6.4, 9.6, 34), 'fita', tr, 0.9, rot=(r(-5), r(6), 0), dobra=0.8)
    caixa('cach_l', (6.9, 2.3, 2.4), (5.0, 11, 24), 'fita_clara', tr, 0.4, rot=(r(-5), r(6), 0))
    la = vazio('almotolia', (13.4, -3, 4), pel)                 # a lata de óleo de bico comprido
    tubo('alm', 5.2, 6.0, 9, (0, 0, 0), 'cobre', la, lados=18)
    tubo('alm_t', 1.4, 5.0, 5, (0, 0, 5), 'cobre', la, lados=16)
    fio('alm_b', [(0, 0, 4), (2, -6, 8), (3, -13, 14)], 0.8, 'cobre', la)
    bracos(J, 0.84, 'dobrada', mk=1.02)
    rosto(cab, sobr=1.3, sobr_ang=14, boca='seria', nariz=1.5, idade=1, queixo=(0.92, 0.95, 0.94))
    for s in (-1, 1):
        fio('big_%d' % s, [(0.4 * s, -13.6, -5.6), (4 * s, -13.4, -6.6), (7.6 * s, -11.6, -4.4), (9.2 * s, -11, -2.2)], 1.0, 'cabelo', cab)
    bola('touca', 14.3, (0, 1.0, 2.4), 'couro', cab, esc=(1.0, 1.0, 1.0), seg=30)
    tb = tubo('touca_b', 14.0, 14.4, 2.6, (0, 0.6, 8.6), 'couro_escuro', cab, lados=30)
    tb.rotation_euler = (r(14), 0, 0)
    for s in (-1, 1):
        caixa('touca_o_%d' % s, (2.4, 8, 13), (13.2 * s, 0.4, -4), 'couro', cab, 1.0)
        tubo('oc_%d' % s, 4.2, 4.8, 3.6, (5.0 * s, -14.8, 10.6), 'cobre', cab, rot=(r(76), 0, 0), lados=18)
        tubo('oc_v_%d' % s, 3.3, 3.3, 0.9, (5.0 * s, -15.4, 10.7), 'vidro', cab, rot=(r(76), 0, 0), lados=16)
    fio('costura_t', [(0, -12.6, 10), (0, -6, 15.6), (0, 3, 17), (0, 12, 12)], 0.7, 'couro_escuro', cab)


# ---------- Um rosto conhecido: o bandido que você deixou ir. Braço na tipoia, casaco sem as marcas do bando, trouxa nas costas ----------
def poupado(J):
    pel, tr, cab = humano(J, 1.0, 0.94, cano=13)
    pano('casaco', 13.4, 16.4, 34, 'casaco', tr, (0, 0, 44), ach=0.72, abre=(0, 58), pregas=6, fundo=0.9, rasgo=4, semente=9)
    caixa('marca_a', (8, 1.6, 8), (-9, 10.6, 30), 'remendo', tr, 0.6, rot=(0, r(10), r(6)))
    pontos('mar_c', (-12.4, 11.6, 33.6), (-5.6, 11.6, 34.6), 4, 'costura', tr)
    caixa('tipoia', (17, 8, 10), (-5, -10.6, 21), 'bandagem', tr, 3, rot=(0, r(14), 0))      # o braço esquerdo na tipoia
    fio('tip_a', [(-13, -8, 25), (-9, -6, 40), (-2, 1, 48), (6, -5, 41), (4, -11, 27)], 1.3, 'bandagem', tr)
    tr2 = vazio('trouxa', (3, 13, 33), tr)
    bola('trouxa', 10.6, (0, 0, 0), 'pano_claro', tr2, esc=(1.05, 0.82, 0.95))
    bola('trouxa_n', 2.8, (0, -1, 10), 'pano_sujo', tr2)
    for s in (-1, 1):
        cone('trouxa_o%d' % s, 2.6, 0.5, 8, 'pano_claro', tr2, (3.6 * s, -1, 12.4), (0, r(38 * s), 0), 8, True)
    fio('trouxa_c', [(0, -2, 9), (6, -12, 12), (9, -21, 4), (10, -22, -10)], 0.9, 'corda', tr2)
    bracos(J, 0.9, 'longa', mat='casaco', dobra_mat='camisa', mk=1.0)
    rosto(cab, sobr=1.1, sobr_ang=15, boca='mansa', nariz=1.05)
    mechas(cab, CAB, 31, comp=1.15, solto=0.3)
    franja(cab, CAB, 13, n=14, baixo=5.6, lado=-3)
    for k in range(16):                                         # barba por fazer
        a = -80 + k * 10.6
        x, y = em_volta(10.6, a)
        bola('fazer%d' % k, 1.0, (x, y - 1.6, -9.6 - 2.4 * math.cos(r(a))), 'cabelo', cab, esc=(1, 0.7, 1), seg=8)
    caixa('curativo', (6, 1.2, 3.0), (6.6, -11.2, -3.2), 'bandagem', cab, 0.5, rot=(0, r(16), r(28)))


# ---------- cores ----------
PELE = {'pele_rosada': '#c07858', 'pele_clara': '#dca67e'}
GERAL = {**PELE, 'bandagem': '#ddd2b6', 'sangue': '#8a2e22', 'osso': '#d8ccae', 'corda': '#bca06a', 'fuligem': '#352c28', 'ouro': '#d8a440', 'cobre': '#b86a3a', 'sal': '#f0ece2', 'cristal': '#a8dce0',
         'palha': '#d0a858', 'palha_escura': '#a07c3c', 'pano_claro': '#d8ccb0', 'pano_sujo': '#b0a284', 'agua': '#4a9ab0', 'remendo': '#5a6e78', 'chama': '#f0a83c', 'chama_clara': '#ffe6a0', 'ferro': '#54565c',
         'vidro': '#84b8bc', 'vidro_escuro': '#24382e', 'oleo': '#221c1a', 'madeira_clara': '#b48a56', 'garra': '#e4d8ba', 'olho_reptil': '#ecb434', 'crista': '#a8442e', 'crista_clara': '#d87a44', 'ventre': '#cfc494'}
CORES = {
    'sesh': {'pele': '#7a9470', 'escamas': '#566e50', 'ventre': '#c8cca0', 'olho_reptil': '#f0c848', 'camisa': '#8a7850', 'camisa_clara': '#a8966c', 'calca': '#5a4e3c', 'crista': '#6a8a9a', 'crista_clara': '#96b4bc'},
    'varo': {'pele': '#8c7650', 'escamas': '#665236', 'ventre': '#cdb888', 'olho_reptil': '#e88a34', 'camisa': '#5e3a2a', 'camisa_clara': '#7a5240', 'calca': '#4a3e34', 'crista': '#4a3226', 'crista_clara': '#6e4c38', 'garra': '#c8b894'},
    'nila': {'pele': '#98a47a', 'bota': '#98a47a', 'escamas': '#73805a', 'ventre': '#dcd8ae', 'olho_reptil': '#8ad0c8', 'camisa': '#cc9438', 'camisa_clara': '#e4b660', 'saia': '#cc9438', 'fita': '#b8462e', 'crista': '#d8703c', 'crista_clara': '#eca45c', 'sola': '#5a4a3a'},
    'oru': {'pele': '#8a7e5e', 'escamas': '#665c42', 'ventre': '#d0c49a', 'camisa': '#34648a', 'camisa_clara': '#5488ac', 'calca': '#c0ae88', 'crista': '#3a7a8a', 'crista_clara': '#62a4ac'},
    'nair': {'pele': '#8e5a3c', 'pele_funda': '#643c28', 'pele_rosada': '#a86a4a', 'iris': '#3a2414', 'cabelo': '#241a18', 'cabelo_claro': '#40302a', 'cabelo_escuro': '#181210', 'camisa': '#c8783a', 'camisa_clara': '#e09a5a', 'saia': '#4c5e3e', 'fita': '#a83e2c', 'bota': '#4a3222', 'lenco': '#a83e2c', 'lenco_claro': '#cc6444'},
    'onofre': {'pele': '#b07a54', 'pele_funda': '#845236', 'iris': '#5a6a5a', 'cabelo': '#c4beb4', 'cabelo_claro': '#e4ded4', 'cabelo_escuro': '#948e86', 'camisa': '#b4bcae', 'camisa_clara': '#d2d8ca', 'calca': '#6e5a40', 'bota': '#5a3e28', 'fita': '#5a6e8a'},
    'ruk': {'pele': '#6e8a5c', 'escamas': '#4e6640', 'ventre': '#c6c88e', 'camisa': '#c8a45c', 'camisa_clara': '#dec07e', 'calca': '#40586e', 'calca_clara': '#5c7890', 'remendo': '#a8603a', 'crista': '#8a7a3a', 'crista_clara': '#b4a45a'},
    'dalva': {'pele': '#a0694a', 'pele_funda': '#744630', 'iris': '#4a3a1c', 'cabelo': '#4a3a34', 'cabelo_claro': '#c4bcb0', 'cabelo_escuro': '#302420', 'camisa': '#c2b48e', 'camisa_clara': '#dccfac', 'calca': '#4a4844', 'bota': '#38281e', 'xale': '#3e6a52', 'xale_claro': '#649474'},
    'jari': {'pele': '#a4926a', 'escamas': '#7e6e4c', 'ventre': '#dccfa4', 'camisa': '#3a5e5a', 'camisa_clara': '#588480', 'calca': '#4e463c', 'avental': '#7a4a2c', 'crista': '#c8a03c', 'crista_clara': '#e4c46a'},
    'ubaldo': {'pele': '#a8704a', 'pele_funda': '#7a4a30', 'iris': '#3a2614', 'cabelo': '#3a2a24', 'cabelo_claro': '#5e483c', 'cabelo_escuro': '#261a16', 'camisa': '#dccfae', 'camisa_clara': '#f0e6c8', 'calca': '#5a4a3a', 'bota': '#3e2a1e', 'casaco': '#5e3230', 'casaco_claro': '#824c46', 'fita': '#b8602e', 'turbante': '#3e6a4a', 'turbante_claro': '#5e8e66'},
    'cidalia': {'pele': '#bc8058', 'pele_funda': '#8e5638', 'iris': '#4a5a3a', 'cabelo': '#6a3424', 'cabelo_claro': '#94523a', 'cabelo_escuro': '#4a2218', 'camisa': '#dcd0b4', 'camisa_clara': '#f0e6cc', 'calca': '#6a5c48', 'bota': '#4a2e20', 'poncho': '#c0b08c', 'fita': '#b0432e', 'azul': '#3a6480', 'chapeu': '#2e2826'},
    'quirino': {'pele': '#c89470', 'pele_funda': '#9a684a', 'iris': '#3e6a6a', 'cabelo': '#8a4a28', 'cabelo_claro': '#ac6a40', 'cabelo_escuro': '#66341c', 'camisa': '#c4b48e', 'camisa_clara': '#dccfac', 'calca': '#4a4e44', 'bota': '#30261e', 'casaco': '#4e5a4a', 'fita': '#c88a2e', 'fita_clara': '#e4b25a'},
    'poupado': {'pele': '#b87e58', 'pele_funda': '#8a5638', 'iris': '#5a4020', 'cabelo': '#4a3224', 'cabelo_claro': '#6a4c38', 'cabelo_escuro': '#342218', 'camisa': '#a89a78', 'camisa_clara': '#c4b896', 'calca': '#5e5444', 'bota': '#46321f', 'casaco': '#6e5a42', 'casaco_claro': '#8c765a'},
}


# ---------- jeitos ----------
def m_oru(J, a, q):          # as mãos segurando a canga
    for l in ('esq', 'dir'):
        braco(J, l, -14, 44, -112, 0, -10)
    J['canga'].rotation_euler = (0, r(3 * a), 0)


def m_nila(J, a, q):         # abraça o cesto
    braco(J, 'dir', 6, 34, -62, 0, -34)


def m_nair(J, a, q):
    braco(J, 'dir', -20 - a * 5, 8, -84)
    if q == 'parado':
        braco(J, 'esq', 40, 26, -92, 0, -64)


def m_onofre(J, a, q):
    braco(J, 'dir', -28 - a * 8, 12, -42)


def m_ruk(J, a, q):          # segura as tábuas no ombro
    braco(J, 'esq', -46, 10, -118, 0, 0)


def m_dalva(J, a, q):
    braco(J, 'dir', -46 - a * 4, 14, -62)


def m_ubaldo(J, a, q):
    braco(J, 'esq', -12, 10, -86, 0, -24)
    if q == 'parado':
        braco(J, 'dir', -6, 10, -84, 0, -34)


def m_cidalia(J, a, q):
    if q == 'parado':
        braco(J, 'esq', 30, 26, -88, 0, -58)
        J['pelve'].rotation_euler.z = r(5)


def m_poupado(J, a, q):
    braco(J, 'esq', -8, 4, -82, 0, -46)
    braco(J, 'dir', -34, 8, -112)      # segura a trouxa


NOVOS = {
    'sesh': (sesh, jeito_calca(6, 0.95), (200, 236, 100, 204), ANDA),
    'varo': (varo, jeito_calca(5, 0.85), (220, 244, 110, 210), ANDA),
    'nila': (nila, jeito_saia(1, 0.75, m_nila), (200, 224, 100, 192), ANDA),
    'oru': (oru, jeito_calca(4, 0.85, m_oru), (220, 236, 110, 204), ANDA),
    'nair': (nair, na_mao(jeito_saia(1, 0.7, m_nair), 'bengala'), (180, 206, 90, 178), ANDA),
    'onofre': (onofre, jeito_calca(10, 0.7, m_onofre), (190, 216, 95, 188), ANDA),
    'ruk': (ruk, jeito_calca(3, 0.85, m_ruk), (220, 236, 110, 204), ANDA),
    'dalva': (dalva, jeito_calca(2, 0.95, m_dalva), (190, 214, 95, 186), ANDA),
    'jari': (jari, jeito_calca(5, 0.95), (210, 242, 105, 210), ANDA),
    'ubaldo': (ubaldo, jeito_calca(-2, 0.8, m_ubaldo), (190, 218, 95, 188), ANDA),
    'cidalia': (cidalia, jeito_calca(0, 1.0, m_cidalia), (190, 230, 95, 200), ANDA),
    'quirino': (quirino, jeito_calca(8, 0.95), (190, 226, 95, 198), ANDA),
    'poupado': (poupado, jeito_calca(5, 0.95, m_poupado), (190, 216, 95, 188), ANDA),
}
ESC = lambda t=0.40: {'pele': (0.30, [(0.0, 'escamas'), (t, 'pele')])}


def registra(novos, cores, manchas):
    N.GENTE.clear()
    N.GENTE.update(novos)
    N.CORES.update({k: {**BASE, **GERAL, **v} for k, v in cores.items()})
    N.MANCHAS_DE.update(manchas)


if __name__ == '__main__':
    registra(NOVOS, CORES, {k: ESC() for k in ('sesh', 'varo', 'nila', 'oru', 'ruk', 'jari')})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
