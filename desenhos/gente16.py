"""Rahal: décimo sexto grupo do elenco com cara própria: a feira do pano azul (Mar de Dunas) e a gente do Mosteiro (Tempestade), mais
o Falso Guia e a Corisca. Mesmo jeito do gente14.py.

    python3 gente16.py faisco --amostras=11 | python3 gente16.py lista
"""
import math
import random
import sys

from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, cone, jeito_calca, jeito_saia, m_junta  # noqa: E402
from gente3 import faixa_cintura, oculos_sal  # noqa: E402
from gente4 import CAB, bolsa, humano, lenco_cabeca, tira, turbante  # noqa: E402
from gente5 import bracadeira, capuz, cicatriz, colete_couro, corrente, joelheira, mascara, ombreira  # noqa: E402
from gente7 import QA, QB  # noqa: E402
from gente13 import m_bengala, m_caixa, m_cesto, m_luneta, rolo  # noqa: E402
from gente14 import AP, QL, roda  # noqa: E402

rnd = random.Random


def estrelas(pai, n, raio, z0, z1, sem, mat='ouro', ach=0.84):
    q = rnd(sem)
    for k in range(n):
        g, z = q.uniform(0, 360), q.uniform(z0, z1); x, y = em_volta(raio, g, ach); caixa('es%d_%d' % (sem, k), (2.0, 0.8, 2.0), (x, y, z), mat, pai, 0.2, rot=(0, r(45), r(g)))


def habito(tr, pel, J, mat='habito', r1=22, comp=64, faixas=True, abre=(0, 0)):
    """O hábito do Mosteiro: pano pesado até o pé, amarrado com fio de cobre."""
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel); tubo('hab_tampa', 13, 8.4, 4, (0, 0, 2.5), mat, sa, lados=30).scale = (1, 0.86, 1); pano('hab', 13.4, r1, 50, mat, sa, (0, 0, 2), ach=0.86, pregas=8, fundo=1.1)
    if faixas:
        pano('habf', r1 - 1.2, r1 + 0.5, 3, 'cobre', sa, (0, 0, -40), ach=0.86, pregas=8, fundo=1.1)
    fio('cing', [em_volta(14.6, g, 0.86) + (11 + math.sin(r(g * 2)) * 0.6,) for g in range(0, 361, 24)], 1.4, 'cobre', pel); fio('cinp', [(5, -13, 11), (6.4, -14.6, 2), (5, -15, -8)], 1.2, 'cobre', pel); fio('cinq', [(7, -12.6, 11), (9, -14, 4), (8.4, -14.6, -4)], 1.2, 'cobre', pel)


# ---------- o Mar de Dunas: a feira ----------
def faisco(J):      # Faísco: joga com fogo; sem camisa, corrente de brasas girando na mão, calça bufante azul, cabelo chamuscado em pé, tatuagem de sol, sorriso
    pel, tr, cab = humano(J, 1.0, 0.92, cano=4, camisa='pele', com_gola=False, cinto='ouro')
    for l, s in LADOS:
        tubo('buf' + l, 10.6, 11.6, 20, (0, 0, -1), 'azul_p', J['coxa_' + l], lados=24, dobra=0.5); bola('buj' + l, 11.4, (0, 0, 2), 'azul_p', J['joelho_' + l], esc=(1, 1, 0.9), seg=22); anel('bua' + l, 6.6, 1.3, (0, 0, -12), 'ouro', J['joelho_' + l])
    pano('sash', 13.6, 16.4, 11, 'verm', pel, (0, 0, 13), ach=0.84, pregas=7, fundo=0.9); estrelas(pel, 7, 15.6, 4, 11, 2)
    bola('sol', 5.4, (0, -8.4, 32), 'tinta_s', tr, esc=(1, 0.16, 1), seg=18)
    for k in range(8):
        a = k * 45; caixa('sr%d' % k, (1.4, 0.7, 3.6), (math.sin(r(a)) * 8, -8.6, 32 + math.cos(r(a)) * 8), 'tinta_s', tr, 0.2, rot=(0, r(a), 0))
    fio('col', [em_volta(12, g, 0.9) + (42 - 6 * math.cos(r(g)),) for g in range(-150, 151, 25)], 1.0, 'ouro', tr)
    bracos(J, 1.0, 'curta', mat='pele', mk=1.0, fechada=True)
    for l, s in LADOS:
        for k in range(3):
            anel('pul%s%d' % (l, k), 4.5, 0.9, (0, 0, -9 - k * 2.4), 'ouro', J['cotovelo_' + l])
    fo = vazio('fogo', (0, -1, -8), J['punho_dir']); corrente(fo, [(0, 0, 0), (4, -5, -4), (9, -9, -2), (11, -12, 3)], 'ferro', 1.0)
    for k, (x, y, z, q) in enumerate(((11, -13, 4, 5), (12, -13.4, 9, 3.6), (10, -13, 13, 2.2))):
        bola('fg%d' % k, q, (x, y, z), ('fogo', 'fogo_c', 'fogo_c')[k], fo, seg=14)
    rosto(cab, sobr=1.3, sobr_ang=12, boca='sorriso', nariz=1.1, idade=0, queixo=(1.06, 1.0, 0.92)); mechas(cab, CAB, 601, comp=1.4, solto=0.7, frente=False, fluxo=(0, 0.2, 1.2)); franja(cab, CAB, 60, n=11, baixo=9, lado=2)
    q = rnd(6)
    for k in range(9):
        x, y = em_volta(11, k * 40); fio('pf%d' % k, [(x * 0.7, y * 0.7 + 1, 15), (x * 0.95, y * 0.95 + 1, 21 + q.uniform(0, 4))], 1.5, 'fogo', cab)
    anel('arg', 2.8, 0.8, (13.4, -1.4, -7), 'ouro', cab, rot=(r(90), 0, 0))


def alvina(J):      # Alvina: lê a areia; véu longo azul-noite com estrelas, bacia de areia no colo, dedos pintados, olhos claros, colar de ampulhetas, corcova leve
    pel, tr, cab = humano(J, 0.98, 0.9, busto=7.4, cab_y=-5, saias=(12.6, 22, ((0.84, 'ouro', 2), (0.92, 'ouro', 4)))); estrelas(J['saia'], 26, 18.4, -40, -6, 3)
    pano('veu', 11.8, 23.6, 60, 'noite_p', tr, (0, 0, 47), ach=0.88, abre=(0, 84), pregas=8, fundo=1.6, semente=2); estrelas(tr, 30, 20, 0, 40, 4, ach=0.9)
    for k in range(3):
        x = -5 + k * 5; tubo('am%d' % k, 2.0, 0.6, 3.4, (x, -11.6, 33 - (k == 1) * 2.4), 'vidro', tr, lados=12); tubo('an%d' % k, 0.6, 2.0, 3.4, (x, -11.6, 29.6 - (k == 1) * 2.4), 'areia_c', tr, lados=12)
    bracos(J, 0.94, 'larga', mk=0.94)
    ba = vazio('bacia', (6.6, -9, -5), J['punho_esq']); tubo('bab', 12, 7, 6, (0, 0, 2), 'cobre', ba, lados=28); tubo('baa', 11, 11, 1.4, (0, 0, 2.4), 'areia_c', ba, lados=28)
    for k in range(3):
        anel('bar%d' % k, 3 + k * 2.6, 0.5, (0, 0, 2.6), 'areia_e', ba)
    rosto(cab, sobr=0.9, sobr_ang=2, boca='mansa', nariz=1.1, idade=2, queixo=(1.0, 1.0, 0.88)); mechas(cab, CAB, 611, comp=0.8, solto=0.05, frente=False); cabelao(cab, CAB, 22, 12, 70, 61, solto=0.8)
    pano('cap', 14.0, 17.4, 26, 'noite_p', cab, (0, 1.6, 14), ach=1.0, abre=(0, 96), pregas=5, fundo=0.8); bola('capt', 15.4, (0, 2.6, 6), 'noite_p', cab, esc=(1.02, 1, 0.92), seg=28)
    for k in range(9):
        x, y = em_volta(15.2, -64 + k * 16); bola('mo%d' % k, 1.3, (x, y + 1.4, 8.6 + 1.4 * math.cos(r(k * 45))), 'ouro', cab, seg=8)
    caixa('lua', (4.4, 1, 4.4), (0, -14.4, 11.6), 'ouro', cab, 2, rot=(0, r(45), 0))


def jua(J):         # Cego Juá: toca rabeca; venda azul bordada, casaca comprida de remendo, rabeca de cabaça no ombro, arco na mão, tufos brancos dos lados
    pel, tr, cab = humano(J, 1.04, 0.9, cano=8, cab_y=-4); pano('casc', 13, 20.6, 60, 'remendo_a', tr, (0, 0, 46), ach=0.84, abre=(0, 70), pregas=6, fundo=1.1, rasgo=4, semente=8)
    q = rnd(14)
    for k in range(16):
        g = 48 + q.uniform(0, 264); z = q.uniform(-8, 36); x, y = em_volta(15.4 + (46 - z) * 0.11, g, 0.84); caixa('rm%d' % k, (7, 1.2, 7), (x, y, z), ('azul_p', 'verm', 'areia_c', 'noite_p')[k % 4], tr, 0.6, rot=(0, r(q.uniform(-14, 14)), r(g)))
    bracos(J, 0.92, 'longa', mat='remendo_a', dobra_mat='azul_p', mk=1.0, fechada=True)
    ra = vazio('rabeca', (-9, -13, 42), tr, (r(70), r(-52), r(14))); bola('rac', 7.4, (0, 0, 0), 'cabaca_r', ra, esc=(1, 0.5, 1.1), seg=22); tubo('rab', 1.5, 1.2, 24, (0, 0, 28), 'madeira', ra, lados=10); caixa('ram', (6, 1.2, 1.4), (0, -3.8, -1), 'madeira', ra, 0.3)
    for s in (-1, 1):
        fio('ras%d' % s, [(1 * s, -4, -5), (0.8 * s, -2.4, 26)], 0.35, 'osso', ra)
    ar = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('arv', 0.9, 0.9, 50, (0, 0, 24), 'madeira_clara', ar, lados=8); fio('arc', [(0, 0, 24), (0, -4, 10), (0, -4, -16), (0, 0, -26)], 0.5, 'osso', ar)
    rosto(cab, sobr=1.0, sobr_ang=-16, boca='sorriso', nariz=1.6, idade=3, queixo=(1.0, 1.02, 0.9)); tubo('ven', 13.9, 13.9, 6.6, (0, 0.2, 3.4), 'azul_p', cab, lados=32); fio('vep', [(2, 14, 1), (6, 18, -4), (4, 18, -14)], 2.0, 'azul_p', cab); fio('veb', [em_volta(14.3, g) + (0.4 + math.sin(r(g * 6)) * 1.2,) for g in range(-80, 81, 8)], 0.6, 'ouro', cab)
    mechas(cab, CAB, 621, comp=1.1, solto=0.4, frente=False, voltas=(30, 16, 4)); barba(cab, 7, 0.9, CAB, n=15, volume=7)


def sume(J):        # Sumé: acha o rumo sem mapa; pano azul no rosto e na cabeça, vara com fitas, sapato de cesto para areia, corda com nós, pele queimada, olhos claros
    pel, tr, cab = humano(J, 1.08, 0.9, cano=3, cinto='couro', cab_y=-2); pano('tun', 13, 18.6, 40, 'areia_t', tr, (0, 0, 46), ach=0.84, pregas=6, fundo=0.9, rasgo=3, semente=4); pano('tub', 18, 18.8, 2.6, 'azul_p', tr, (0, 0, 9), ach=0.84, pregas=6, fundo=0.9)
    faixa_cintura(pel, 16, 12, 'azul_p', 4); J['manto'] = mt = vazio('manto', (0, 1.6, 46), tr); pano('cap', 11.6, 20, 44, 'azul_p', mt, ach=0.86, abre=(-20, 200), pregas=6, fundo=1.4, rasgo=4, semente=6)
    tira(tr, 'couro_c', -1, 10); rolo('rol', pel, (14.4, 2, 0), 6.4, 4, rot=(0, r(96), 0), grosso=1.0, passo=1.6)
    for l, s in LADOS:
        for k in range(5):
            anel('pf%s%d' % (l, k), 6.2 - k * 0.12, 1.2, (0, 0, -13 - k * 3), 'pano_claro', J['joelho_' + l], rot=(r(8 * (-1) ** k), 0, 0))
        tz = J['tornozelo_' + l]; anel('ces' + l, 9.6, 1.4, (0, -4, -9), 'palha', tz, esc=(0.86, 1.3, 1))
        for k in range(3):
            caixa('cev%s%d' % (l, k), (15, 1.2, 1), (0, -10 + k * 6, -9), 'palha_escura', tz, 0.3)
    bracos(J, 0.94, 'dobrada', mk=1.0, fechada=True)
    for l, s in LADOS:
        bracadeira(J, l, 'couro_c')
    rosto(cab, sobr=1.4, sobr_ang=8, boca='nada', nariz=1.0, idade=1); mechas(cab, CAB, 631, comp=0.9, solto=0.2, frente=False); mascara(cab, 'azul_p'); turbante(cab, 'azul_p', 'areia_t')
    fio('ps', [(-8, 10, 6), (-13, 12, -4), (-12, 11, -20)], 2.4, 'azul_p', cab); fio('pen', [(6, -12, 13), (9, -13, 22), (12, -11, 28)], 0.7, 'osso', cab); bola('pel', 3, (11, -11.6, 25), 'osso', cab, esc=(0.4, 0.2, 1.6), seg=10)


def falso(J):       # O Falso Guia: elegante demais para o deserto; casaca clara, quatro bússolas penduradas (cada uma aponta para um lado), estacas nas costas, sorriso, sombrinha fechada
    pel, tr, cab = humano(J, 1.1, 0.92, cano=16, cinto='couro_escuro'); pano('cas', 13.2, 20.4, 58, 'marfim', tr, (0, 0, 46), ach=0.84, abre=(0, 74), pregas=5, fundo=0.8, semente=2); pano('casb', 19.8, 20.6, 3, 'vinho', tr, (0, 0, -9), ach=0.84, abre=(0, 74), pregas=5, fundo=0.8)
    colete_couro(tr, 'vinho', 0.9, 3); lx = caixa('lax', (6, 2.4, 9), (0, -10.6, 38), 'noite_p', tr, 1.6)
    for k, a in enumerate((20, 130, 250, 320)):
        x = -9 + k * 6; z = 23 - (k % 2) * 4; tubo('bu%d' % k, 3.0, 3.0, 1.8, (x, -13.4, z), 'latao', tr, rot=(r(90), 0, 0), lados=18); tubo('bf%d' % k, 2.4, 2.4, 2.0, (x, -13.6, z), 'pano_claro', tr, rot=(r(90), 0, 0), lados=18); caixa('ba%d' % k, (0.8, 0.8, 3.6), (x, -15.8, z), 'verm', tr, 0.2, rot=(0, r(a), 0)); fio('bc%d' % k, [(x, -13.4, z + 3), (x * 0.7, -10, 36)], 0.5, 'latao', tr)
    for k in range(4):
        e = vazio('est%d' % k, (-4 + k * 2.6, 13, 28), tr, (0, r(24 + k * 5), 0)); caixa('esp%d' % k, (2.4, 2.4, 60), (0, 0, 0), 'madeira_clara', e, 0.5); caixa('esf%d' % k, (3.2, 3.2, 5), (0, 0, 25), ('azul_p', 'verm')[k % 2], e, 0.5)
    tira(tr, 'couro_escuro', 1, 12.4); bracos(J, 0.94, 'longa', mat='marfim', dobra_mat='vinho', mk=0.98, fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 4.7, 4.2, 6, (0, 0, -14), 'pano_claro', J['cotovelo_' + l], lados=16)
    rosto(cab, sobr=1.1, sobr_ang=14, boca='sorriso', nariz=1.2, idade=1, queixo=(0.96, 1.02, 0.92)); mechas(cab, CAB, 641, comp=0.8, solto=0.02, frente=False); franja(cab, CAB, 64, n=13, baixo=9.4, lado=8); caixa('bgl', (9, 1.6, 1.6), (0, -13.4, -6.2), 'cabelo', cab, 0.5)
    for s in (-1, 1):
        fio('bgp%d' % s, [(4 * s, -13.6, -6), (7.4 * s, -13, -5), (8.4 * s, -12.6, -2.4)], 0.8, 'cabelo', cab)
    chapeu(cab, 'marfim', 'vinho', aba=23, copa=(11.4, 13.6, 9), cai=3, pregas=2, onda=1.6, z=9.6, ang=-10)


# ---------- a Tempestade: o Mosteiro ----------
def eco(J):         # Irmão Eco: quer responder; hábito curto com fones de cobre, antena nas costas, bobina no braço, olhos que não dormem, cabelo todo em pé da estática
    pel, tr, cab = humano(J, 1.08, 0.86, cab_y=-5, camisa='habito', cano=12); pano('hab', 12.6, 17.6, 32, 'habito', pel, (0, 0, 14), ach=0.84, pregas=6, fundo=1.0, rasgo=3, semente=1); fio('cing', [em_volta(13.8, g, 0.86) + (12,) for g in range(0, 361, 24)], 1.3, 'cobre', pel)
    cx = caixa('rad', (19, 9, 23), (0, 12.6, 28), 'ferrugem_p', tr, 1.8)
    for k in range(3):
        tubo('bt%d' % k, 1.7, 1.7, 1.6, (-5 + k * 5, 17.6, 24), 'latao', tr, rot=(r(90), 0, 0), lados=12)
    tubo('ant', 0.6, 1.1, 56, (6, 14, 92), 'ferro_claro', tr, lados=8)
    for k in range(3):
        caixa('anc%d' % k, (16 - k * 4, 0.9, 0.9), (6, 14, 70 + k * 8), 'cobre', tr, 0.2)
    fio('fo1', [(-9, 12, 36), (-15, 6, 44), (-14, 0, 52)], 0.9, 'cobre', tr)
    bracos(J, 0.86, 'longa', mat='habito', dobra_mat='cobre', mk=1.0)
    for k in range(9):
        anel('bob%d' % k, 6.0, 0.8, (0, 0, -2 - k * 1.6), 'cobre', J['cotovelo_esq'])
    rosto(cab, sobr=1.1, sobr_ang=-14, boca='seria', nariz=1.2, idade=1, queixo=(0.92, 1.0, 0.92)); mechas(cab, CAB, 651, comp=1.5, solto=0.9, frente=False, fluxo=(0, 0, 1.0)); franja(cab, CAB, 65, n=9, baixo=9.4, lado=2)
    for s in (-1, 1):
        tubo('fon%d' % s, 5.4, 5.4, 4.4, (13.4 * s, 0.4, -0.6), 'cobre', cab, rot=(0, r(90), 0), lados=20); tubo('fop%d' % s, 3.4, 3.4, 5, (13.8 * s, 0.4, -0.6), 'habito', cab, rot=(0, r(90), 0), lados=16); caixa('olh%d' % s, (4.6, 0.9, 1.8), (4.9 * s, -11.9, -2.7), 'olheira', cab, 0.3, rot=(0, r(-8 * s), r(14 * s)))
    fio('foa', [(14.6 * math.cos(r(a)), 0.4, 16.6 * math.sin(r(a))) for a in range(8, 173, 15)], 1.4, 'cobre', cab)


def panela(J):      # Irmão Panela: cozinha e toca o sino; redondo, hábito arregaçado, panelas penduradas, concha, tampa de panela feito chapéu, bochecha vermelha
    pel, tr, cab = humano(J, 0.88, 1.24, barriga=14, camisa='habito'); habito(tr, pel, J, r1=24.4); pano('ave', 17.4, 23.6, 40, 'pano_claro', J['saia'], (0, -1.6, 0), ach=0.88, abre=(180, 210), pregas=4, fundo=0.7)
    for k, (g, q, m) in enumerate(((-64, 6.4, 'cobre'), (-100, 5.0, 'ferro'), (66, 5.6, 'ferro'), (104, 6.8, 'cobre'))):
        x, y = em_volta(20.4, g, 0.9); tubo('pn%d' % k, q, q * 0.86, 6.4, (x, y, 1), m, pel, lados=20); anel('pr%d' % k, q, 0.7, (x, y, 1), 'ferro_claro', pel); fio('pc%d' % k, [(x, y, 1), (x * 0.86, y * 0.86, 11)], 0.9, m, pel)
    bracos(J, 1.14, 'dobrada', mat='habito', mk=1.16, fechada=True)
    co = vazio('concha', (0, -1, -5), J['punho_dir']); fio('coc', [(0, 0, 12), (0, 0, -18)], 1.1, 'ferro_claro', co); bola('cob', 4.6, (0, -1.8, -20), 'cobre', co, esc=(1, 1, 0.6), seg=16)
    rosto(cab, sobr=1.4, sobr_ang=-12, boca='sorriso', nariz=1.4, idade=1, queixo=(1.46, 1.06, 0.92))
    for s in (-1, 1):
        bola('boch%d' % s, 4.2, (8 * s, -9.8, -4), 'pele_rosada', cab, esc=(1, 0.5, 0.86), seg=14)
    mechas(cab, CAB, 661, comp=0.7, solto=0.1, frente=False, voltas=(30, 16, 4)); t = vazio('tampa', (0, 1, 10), cab, (r(-8), r(6), 0)); tubo('tpa', 17, 17.6, 2.4, (0, 0, 2), 'cobre', t, lados=32); bola('tpb', 15, (0, 0, 1), 'cobre', t, esc=(1, 1, 0.34), seg=28); tubo('tpc', 2.6, 1.8, 4, (0, 0, 10), 'madeira', t, lados=12)


def vidro(J):       # Irmã Vidro: sopra vidro de raio; avental grosso, cana de soprar com bolha azul na ponta, óculos escuros, lenço, colar de cacos, uma luva só
    pel, tr, cab = humano(J, 1.0, 1.0, busto=8.6, camisa='habito'); habito(tr, pel, J, r1=21); pano('ave', 15.4, 20.2, 38, 'couro_c', J['saia'], (0, -1.4, 0), ach=0.86, abre=(180, 206), pregas=3, fundo=0.5, rasgo=3, semente=4); caixa('avp', (16, 2.2, 20), (0, -11.4, 26), 'couro_c', tr, 1.2, rot=(r(-6), 0, 0))
    for k in range(7):
        x = -9 + k * 3; cone('ca%d' % k, 1.5, 0.2, 6.4 - abs(3 - k) * 0.6, ('raio', 'vidro')[k % 2], tr, (x, -12.4 - 1.8 * math.sin(math.pi * k / 6), 38 - 3 * math.sin(math.pi * k / 6)), (r(180), 0, 0), 5)
    bracos(J, 1.06, 'dobrada', mat='habito', mk=1.04, fechada=True); tubo('luv', 7.0, 5.6, 14, (0, 0, -8), 'couro_escuro', J['cotovelo_dir'], lados=20)
    cn = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('cnt', 1.2, 1.3, 116, (0, 0, 34), 'ferro_claro', cn, lados=10); bola('cnb', 8.4, (0, 0, 42), 'raio', cn, esc=(1, 1, 1.14), seg=22); bola('cnc', 3, (-2.6, -6, 45), 'raio_c', cn, seg=10); bola('cnd', 3.8, (0, 0, 32), 'fogo', cn, seg=12)
    rosto(cab, sobr=1.1, sobr_ang=8, boca='mansa', nariz=1.15, idade=1, queixo=(1.08, 1.0, 0.92)); mechas(cab, CAB, 671, comp=0.7, solto=0, frente=False, voltas=(16, 4)); lenco_cabeca(cab, 'cobre')
    for s in (-1, 1):
        tubo('oc%d' % s, 4.6, 4.2, 5, (5 * s, -10.6, 0.8), 'couro_escuro', cab, rot=(r(90), 0, r(12 * s)), lados=18); bola('ov%d' % s, 3.8, (5.2 * s, -15.2, 0.8), 'vidro_escuro', cab, esc=(1, 0.3, 1), seg=14)
    fio('ot', [em_volta(14.6, g) + (1,) for g in range(24, 337, 24)], 1.2, 'couro_escuro', cab)


def surdo(J):       # Irmão Surdo: o mais velho; miúdo, hábito grande demais, corneta de ouvido enorme de cobre, barba até o joelho amarrada, cajado com sino sem badalo
    pel, tr, cab = humano(J, 0.8, 0.86, cab_y=-8, camisa='habito'); habito(tr, pel, J, r1=21.6); pano('mur', 11.6, 21, 26, 'habito_e', tr, (0, 0, 47), ach=0.86, pregas=8, fundo=1.2, semente=3)
    bracos(J, 0.84, 'larga', mat='habito', mk=0.94, fechada=True)
    cj = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('cjv', 1.4, 1.5, 116, (0, 0, 36), 'madeira', cj, lados=10); fio('cjg', [(0, 0, 36), (0, -3, 43), (0, -9, 44), (0, -12, 40)], 1.4, 'madeira', cj); tubo('cjs', 2.0, 4.8, 8, (0, -12, 39), 'latao', cj, lados=18); anel('cja', 4.8, 0.8, (0, -12, 31), 'ouro', cj)
    rosto(cab, sobr=2.0, sobr_ang=-16, boca='mansa', nariz=1.9, idade=3, queixo=(0.9, 1.04, 0.92), cor_sobr='cabelo_claro'); mechas(cab, CAB, 681, comp=0.9, solto=0.3, frente=False, voltas=(30, 16, 4)); barba(cab, 34, 0.96, CAB, n=19)
    for k in range(3):
        anel('bam%d' % k, 5.4 - k, 1.0, (0, -13.4, -20 - k * 9), 'cobre', cab)
    c = vazio('corneta', (13, -1, 0), cab, (0, r(-108), r(16))); tubo('coa', 1.4, 2.2, 9, (0, 0, 0), 'cobre', c, lados=14); tubo('cob', 2.2, 9.6, 14, (0, 0, -8), 'cobre', c, lados=24); anel('coc', 9.6, 1.0, (0, 0, -22), 'latao', c)


def la(J):          # Irmã Lã: cria lanudos; capa enorme de lã crua, tesoura de tosquia no cinto, cajado curto, gorro com orelha, sardas, filhote no braço
    pel, tr, cab = humano(J, 0.96, 1.08, busto=9, camisa='habito'); habito(tr, pel, J, r1=21.6)
    q = rnd(9); mt = J['manto'] = vazio('manto', (0, 1.4, 46), tr)
    for i in range(6):
        for k in range(15):
            g = 34 + k * 18 + (i % 2) * 9; x, y = em_volta(12.6 + i * 1.9, g, 0.9); bola('lan%d%d' % (i, k), q.uniform(3.8, 5.0), (x, y, 1 - i * 5.6), ('la_c', 'la_c', 'la_e')[(i * 2 + k) % 3], mt, esc=(1.1, 0.8, 0.9), seg=10)
    ts = vazio('tes', (15, -6, 3), pel, (0, r(-10), 0)); caixa('t1', (2.4, 1, 15), (-1.4, 0, -6), 'ferro_claro', ts, 0.4, rot=(0, r(6), 0)); caixa('t2', (2.4, 1, 15), (1.4, 0, -6), 'ferro_claro', ts, 0.4, rot=(0, r(-6), 0)); anel('t3', 3, 0.9, (0, 0, 3.4), 'ferro', ts, rot=(r(90), 0, 0))
    bracos(J, 1.0, 'longa', mat='habito', dobra_mat='la_c', mk=1.0, fechada=True)
    fl = vazio('filhote', (6, -6, 0), J['cotovelo_esq'])
    for k in range(9):
        bola('fl%d' % k, 4.4, (q.uniform(-4, 4), q.uniform(-3, 3), -8 + q.uniform(-4, 4)), ('la_c', 'la_e')[k % 3 == 0], fl, seg=10)
    bola('flc', 3.8, (4, -5, -3), 'fuligem', fl, esc=(0.9, 1.2, 1), seg=14)
    for s in (-1, 1):
        bola('flo%d' % s, 0.8, (4 + 1.8 * s, -9, -2), 'raio', fl, seg=8); bola('fle%d' % s, 1.9, (4 + 3.8 * s, -4, -1.6), 'fuligem', fl, esc=(1.4, 0.6, 0.6), seg=8)
    rosto(cab, sobr=1.2, sobr_ang=-6, boca='sorriso', nariz=1.0, idade=0, queixo=(1.18, 1.0, 0.86))
    for k, (x, z) in enumerate(((-6.4, -2.6), (-4.4, -4), (6.4, -2.6), (4.4, -4), (0, -1), (-7.8, -4.4), (7.8, -4.4))):
        bola('sd%d' % k, 0.62, (x, -12.2 + abs(x) * 0.18, z), 'pele_funda', cab, seg=6)
    mechas(cab, CAB, 691, comp=0.9, solto=0.2, frente=False); franja(cab, CAB, 69, n=13, baixo=7, lado=5); bola('gor', 15.4, (0, 2, 7), 'la_e', cab, esc=(1.02, 1, 0.82), seg=24)
    for k in range(14):
        x, y = em_volta(15, k * 25.7); bola('gob%d' % k, 3.0, (x, y + 1, 6.4), 'la_c', cab, seg=10)
    for s in (-1, 1):
        bola('goo%d' % s, 5, (13.6 * s, 0.6, -4), 'la_e', cab, esc=(0.5, 1, 1.3), seg=14); fio('gof%d' % s, [(13.6 * s, 0, -9), (13.4 * s, -3, -18)], 0.9, 'cobre', cab)


def teo(J):         # Téo: veio procurar o pai; rapaz de roupa de estrada com hábito por cima mal posto, retrato no peito, mala de rádio quebrado, cachecol, tênis furado
    pel, tr, cab = humano(J, 0.96, 0.82, cano=5, cinto='couro'); pano('ob', 12.4, 17.8, 46, 'habito', tr, (0, 0, 46), ach=0.84, abre=(-26, 120), pregas=5, fundo=0.9, rasgo=2, semente=5)
    fio('ref', [(-6, -5, 43), (0, -10.6, 34), (6, -5, 43)], 0.6, 'cobre', tr); caixa('ret', (8.6, 1.6, 10), (0, -11.4, 29), 'latao', tr, 0.8); caixa('ret2', (6.4, 1.8, 7.8), (0, -11.6, 29), 'pano_claro', tr, 0.4); bola('ret3', 1.7, (0, -12.6, 30.4), 'couro', tr, esc=(1, 0.4, 1), seg=10); bola('ret4', 2.6, (0, -12.5, 27), 'couro', tr, esc=(1, 0.4, 0.7), seg=10)
    anel('cac', 8.4, 3.0, (0, -1, 48), 'verm', tr, esc=(1.1, 1, 1)); fio('cap', [(-5, -9, 47), (-8, -11, 38), (-7, -11.6, 27)], 2.6, 'verm', tr)
    bracos(J, 0.84, 'longa', mk=0.96, fechada=True); ma = vazio('mala', (0, 0, -8), J['punho_esq']); caixa('mac', (6, 17, 13), (0, 0, -8), 'couro_c', ma, 1.6); fio('maa', [(0, -4, -2), (0, 0, 1), (0, 4, -2)], 0.9, 'couro_escuro', ma); tubo('mad', 3.4, 3.4, 1, (-3.2, -3, -7), 'latao', ma, rot=(0, r(90), 0), lados=16); fio('maf', [(0, 7, -2), (-2, 9, 3), (2, 10, 6)], 0.6, 'cobre', ma)
    rosto(cab, sobr=1.0, sobr_ang=-16, boca='mansa', nariz=1.0, idade=0, queixo=(0.98, 0.98, 0.84)); mechas(cab, CAB, 701, comp=1.0, solto=0.3, frente=False); franja(cab, CAB, 70, n=15, baixo=5, lado=8)


def pedra(J):       # Irmão Pedra: não fala muito; enorme, hábito sem manga, colar de pedras furadas, cajado de ferro com argola, cabeça raspada com risco de raio, cinto de corda de cobre
    pel, tr, cab = humano(J, 1.14, 1.24, cano=4, camisa='habito', com_gola=False, cinto='couro_escuro', cab_y=-3); pano('hab', 15.4, 20.4, 34, 'habito', pel, (0, 0, 14), ach=0.84, pregas=6, fundo=1.0, rasgo=2, semente=2); pano('habf', 19.6, 20.6, 2.6, 'cobre', pel, (0, 0, -18), ach=0.84, pregas=6, fundo=1.0)
    for k in range(3):
        fio('cn%d' % k, [em_volta(16.4, g, 0.84) + (9 + k * 2.4,) for g in range(0, 361, 24)], 1.4, 'cobre', pel)
    for k in range(9):
        g = -96 + k * 24; x, y = em_volta(14.4, g, 0.9); bola('pc%d' % k, 3.4, (x, y - 0.6, 41 - 6 * math.cos(r(g))), ('pedra_c', 'pedra_e')[k % 2], tr, esc=(1, 0.8, 0.9), seg=7)
    bracos(J, 1.28, 'curta', mat='pele', mk=1.2, fechada=True)
    for l, s in LADOS:
        for k in range(6):
            anel('fx%s%d' % (l, k), 5.2, 1.2, (0, 0, -5 - k * 2.2), 'pano_sujo', J['cotovelo_' + l], rot=(r(8 * (-1) ** k), 0, 0))
        for k in range(5):
            anel('px%s%d' % (l, k), 6.8, 1.2, (0, 0, -12 - k * 2.6), 'pano_sujo', J['joelho_' + l], rot=(r(8 * (-1) ** k), 0, 0))
    rosto(cab, sobr=1.8, sobr_ang=-2, boca='seria', nariz=1.5, idade=1, queixo=(1.34, 1.06, 1.04)); bola('rsp', 13.9, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30); barba(cab, 5, 1.16, CAB, n=17, bigode=False)
    fio('ra', [(6, -10.6, 9.6), (3, -8, 13), (7, -3, 14.6), (3, 3, 15.6), (6, 8, 12)], 0.8, 'raio_c', cab); fio('ra2', [(6, -10.6, 9.6), (9, -10, 4), (7.4, -11.4, -1)], 0.7, 'raio_c', cab)


def corisca(J):     # A Corisca: anda no meio dos raios de propósito; armadura de fio de cobre, para-raios nas costas, metade do cabelo branco em pé, cicatriz de raio, maça de bobina no cinto
    pel, tr, cab = humano(J, 1.06, 1.0, busto=8.4, cano=17, cinto='cobre', com_gola=False); colete_couro(tr, 'borr_a', 1.02, 0)
    for k in range(8):
        fio('ac%d' % k, [em_volta(15 - (k % 2) * 0.2, g, 0.72) + (9 + k * 4.2 + math.sin(r(g * 3)) * 0.7,) for g in range(0, 361, 20)], 1.1, ('cobre', 'cobre_c')[k % 2], tr)
    pano('sai', 14, 18.4, 21, 'borr_a', pel, (0, 0, 13), ach=0.82, abre=(0, 80), pregas=6, fundo=1.2, rasgo=6, semente=8)
    pr = vazio('para', (0, 12, 30), tr, (r(8), r(-10), 0)); tubo('prv', 1.2, 1.7, 74, (0, 0, 54), 'ferro_claro', pr, lados=10); cone('prp', 2.4, 0.2, 10, 'cobre_c', pr, (0, 0, 54), (0, 0, 0), 8); caixa('prc', (12, 7, 17), (0, -1, -4), 'borr_a', pr, 1.6)
    for k in range(4):
        anel('pri%d' % k, 3.4, 1.1, (0, 0, 14 + k * 5), 'pano_claro', pr)
    bracos(J, 1.06, 'curta', mat='borr_a', mk=1.1, fechada=True); ombreira(J, 'dir', 'cobre', 9, 3)
    for l, s in LADOS:
        for k in range(7):
            anel('bo%s%d' % (l, k), 5.5 - k * 0.12, 0.9, (0, 0, -3 - k * 1.8), ('cobre', 'cobre_c')[k % 2], J['cotovelo_' + l])
        joelheira(J, l, 'cobre')
    fio('cr', [(-5.6, -1, -4), (-4, -4.6, -9), (-6, -2, -13), (-3.4, -5, -19)], 0.8, 'cicat', J['ombro_esq'])
    mc = vazio('maca', (17, 0, 1), pel, (r(4), r(12), 0)); tubo('mcv', 1.3, 1.5, 25, (0, 0, 4), 'couro_escuro', mc, lados=10); bola('mcb', 5.6, (0, 0, 7), 'cobre', mc, seg=16)
    for k in range(3):
        anel('mca%d' % k, 5.8 - abs(k - 1), 0.8, (0, 0, 4 + k * 3), 'cobre_c', mc)
    bola('mcr', 2.0, (0, 0, 13.6), 'raio_c', mc, seg=10)
    rosto(cab, sobr=1.5, sobr_ang=16, boca='sorriso', nariz=1.1, idade=0, queixo=(1.06, 1.02, 0.9)); fio('cf', [(7, -10.4, 8), (5.4, -12, 3), (8, -10.8, -1), (5.8, -11.8, -7), (7.4, -9.6, -11)], 0.8, 'cicat', cab); fio('cf2', [(8, -10.8, -1), (10.4, -8.4, -3)], 0.7, 'cicat', cab)
    mechas(cab, CAB, 711, comp=1.5, solto=0.8, frente=False, fluxo=(0.4, 0.2, 0.9)); franja(cab, CAB, 71, n=10, baixo=8.6, lado=6)
    q = rnd(11)
    for k in range(18):
        g = 30 + k * 9; x, y = em_volta(9.6, g); fio('br%d' % k, [(x, y + 1, 11), (x * 1.5, y * 1.5 + 1, 18 + q.uniform(0, 3)), (x * 1.8, y * 1.8 + 1, 25 + q.uniform(0, 5))], 1.4, 'branco_r', cab)


def m_bacia(J, a, q):
    braco(J, 'esq', -16, -8, -74, 0, -24); braco(J, 'dir', -22 + a * 4, -6, -72, 0, -24)


def m_filhote(J, a, q):
    braco(J, 'esq', -12, 4, -86, 0, -26)


def m_rabeca(J, a, q):
    braco(J, 'esq', -46, 20, -96, 0, -16); braco(J, 'dir', -48 + a * 6, -4, -62, 0, 14)


def m_mala(J, a, q):
    braco(J, 'esq', 2 + a * 4, 8, -6)


def m_fogo(J, a, q):
    braco(J, 'dir', -58, 22, -52)


CORES = {
    'faisco': {'pele': '#8a5234', 'pele_funda': '#5e3622', 'iris': '#c87a2a', 'cabelo': '#6e2a16', 'cabelo_claro': '#a0482a', 'cabelo_escuro': '#481a0e', 'camisa': '#8a5234', 'calca': '#2e5a8a', 'bota': '#8a5a34'},
    'alvina': {'pele': '#9a6e52', 'pele_funda': '#6e4c38', 'iris': '#c8d4dc', 'cabelo': '#d0d0d8', 'cabelo_claro': '#ececf2', 'cabelo_escuro': '#9c9ca8', 'camisa': '#3a3e6e', 'camisa_clara': '#565c92', 'saia': '#2c2e5a', 'bota': '#6a4a34'},
    'jua': {'pele': '#6e4630', 'pele_funda': '#4a2e20', 'iris': '#d8d8d8', 'cabelo': '#dcd8d0', 'cabelo_claro': '#f6f2ea', 'cabelo_escuro': '#aaa49a', 'camisa': '#d8cca8', 'camisa_clara': '#efe4c4', 'calca': '#5e4e3e', 'bota': '#6a4630'},
    'sume': {'pele': '#7e4a30', 'pele_funda': '#54301f', 'iris': '#8ab4c4', 'cabelo': '#1c1616', 'cabelo_claro': '#3a302e', 'cabelo_escuro': '#100c0c', 'camisa': '#d0b484', 'camisa_clara': '#e6cda0', 'calca': '#8a7450', 'bota': '#a87a4a'},
    'falso': {'pele': '#c89a74', 'pele_funda': '#946c4e', 'iris': '#4a6a3a', 'cabelo': '#2a2020', 'cabelo_claro': '#4a3c3a', 'cabelo_escuro': '#1a1414', 'camisa': '#f0e8d4', 'camisa_clara': '#fffaea', 'calca': '#6a5a4a', 'bota': '#4a2a22'},
    'eco': {'pele': '#c09a80', 'pele_funda': '#8c6c58', 'iris': '#4a90b0', 'cabelo': '#8a7a6a', 'cabelo_claro': '#b0a08c', 'cabelo_escuro': '#625648', 'calca': '#4a464e', 'bota': '#3a302c'},
    'panela': {'pele': '#b87c58', 'pele_funda': '#84563e', 'pele_rosada': '#d4806a', 'iris': '#3a2c1c', 'cabelo': '#7a4a2a', 'cabelo_claro': '#a06a42', 'cabelo_escuro': '#54321c', 'saia': '#5a5668', 'bota': '#4a3428'},
    'vidro': {'pele': '#7a4c36', 'pele_funda': '#523226', 'iris': '#3a5a6a', 'cabelo': '#221a1c', 'cabelo_claro': '#403438', 'cabelo_escuro': '#141012', 'saia': '#5a5668', 'bota': '#3e302a'},
    'surdo': {'pele': '#b48e74', 'pele_funda': '#826452', 'iris': '#6a7a8a', 'cabelo': '#d4d2ce', 'cabelo_claro': '#f2f0ea', 'cabelo_escuro': '#a2a09c', 'saia': '#5a5668', 'bota': '#4a3c34'},
    'la': {'pele': '#d09a74', 'pele_funda': '#a06e50', 'iris': '#5a7a3a', 'cabelo': '#b0562a', 'cabelo_claro': '#d47e48', 'cabelo_escuro': '#7e3a1a', 'saia': '#5a5668', 'bota': '#5a4030'},
    'teo': {'pele': '#a06c4c', 'pele_funda': '#6e4834', 'iris': '#3a3020', 'cabelo': '#2a2226', 'cabelo_claro': '#4a4046', 'cabelo_escuro': '#18141a', 'camisa': '#c8a868', 'camisa_clara': '#e2c68a', 'calca': '#4a5a6a', 'bota': '#a85a3a'},
    'pedra': {'pele': '#7e5640', 'pele_funda': '#563a2a', 'iris': '#5a5048', 'raspado': '#5a3e30', 'cabelo': '#3a302c', 'cabelo_claro': '#5a4e48', 'cabelo_escuro': '#261e1c', 'calca': '#4a464e', 'bota': '#7e5640'},
    'corisca': {'pele': '#ac7250', 'pele_funda': '#7a4e36', 'iris': '#6ad0f0', 'cabelo': '#26222e', 'cabelo_claro': '#46404e', 'cabelo_escuro': '#16131c', 'camisa': '#3a3a44', 'camisa_clara': '#565664', 'calca': '#3e3a46', 'bota': '#2a2428'},
}
G16 = {'cobre_claro': '#f0a878', 'calca': '#4a464e', 'camisa': '#5e5a6e', 'camisa_clara': '#7a768a', 'azul_p_claro': '#4a80ba', 'areia_t_claro': '#ecd6aa', 'azul_p': '#2c5c96', 'noite_p': '#262c58', 'ouro': '#e0b040', 'verm': '#b03a2a', 'tinta_s': '#3a2018', 'fogo': '#f08028', 'fogo_c': '#ffd060', 'areia_c': '#e4c488', 'areia_e': '#b08a50', 'areia_t': '#d8bc8a', 'remendo_a': '#8a7454', 'cabaca_r': '#b8742e', 'marfim': '#eadfc4', 'vinho': '#7a2a38',
       'habito': '#5e5a6e', 'habito_e': '#48445a', 'olheira': '#7a5a68', 'raio': '#7ad4f4', 'raio_c': '#d8f6ff', 'la_c': '#e8dcc4', 'la_e': '#b8a688', 'pedra_c': '#9a9690', 'pedra_e': '#6e6a68', 'borr_a': '#33343e', 'cobre_c': '#f0a060', 'branco_r': '#f0f4fa', 'ferrugem_p': '#8a5236'}
NOVOS = {
    'faisco': (faisco, jeito_calca(1, 1.05, m_fogo), QB, ANDA),
    'alvina': (alvina, jeito_saia(6, 0.6, m_bacia), QA, ANDA),
    'jua': (jua, jeito_calca(4, 0.75, m_rabeca), QB, ANDA),
    'sume': (sume, jeito_calca(4, 1.0), QL, None),
    'falso': (falso, jeito_calca(2, 0.95), QL, None),
    'eco': (eco, jeito_calca(7, 0.9), QB, ANDA),
    'panela': (panela, jeito_saia(0, 0.6), QA, ANDA),
    'vidro': (vidro, AP(jeito_saia(2, 0.7, m_bengala)), QB, ANDA),
    'surdo': (surdo, AP(jeito_saia(9, 0.45, m_bengala)), QB, ANDA),
    'la': (la, jeito_saia(1, 0.75, m_filhote), QA, ANDA),
    'teo': (teo, jeito_calca(5, 0.95, m_mala), QA, ANDA),
    'pedra': (pedra, jeito_calca(3, 0.85), QL, None),
    'corisca': (corisca, jeito_calca(4, 1.05), (220, 262, 110, 226), None),
}

if __name__ == '__main__':
    F.SEM_TONS.update({'fogo', 'fogo_c', 'raio_c'}); F.METAL.update({'ouro', 'cobre_c'})
    roda(NOVOS, CORES, G16)
