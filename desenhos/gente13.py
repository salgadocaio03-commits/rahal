"""Rahal: décimo terceiro grupo do elenco com cara própria: a gente nova da Vila na Pedra, nos Cânions, e o Nó-Cego. Mesmo jeito do gente7.py.

    python3 gente13.py firma --amostras=11 | python3 gente13.py lista
"""
import math
import random
import sys

import gente as N
import gente11 as K
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, franja, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, cabelao, chapeu, jeito_calca, jeito_saia  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, bolsa, humano, lenco_cabeca, registra, tira  # noqa: E402
from gente5 import G5, bracadeira, cicatriz, colete_couro, joelheira, mascara, peitoral  # noqa: E402
from gente7 import G7, QA, QB  # noqa: E402


def rolo(nome, pai, loc, raio, voltas=5, mat='corda', mat2='corda_e', rot=(0, 0, 0), grosso=1.3, passo=1.9, achata=(1, 1, 1)):
    """Corda enrolada: várias voltas encostadas, com duas amarras."""
    v = vazio(nome, loc, pai, rot)
    v.scale = achata
    for k in range(voltas):
        anel('%s%d' % (nome, k), raio + 0.5 * math.sin(k * 2.1), grosso, (0, 0, (k - (voltas - 1) / 2) * passo), mat if k % 2 == 0 else mat2, v)
    for s in (-1, 1):
        caixa('%sa%d' % (nome, s), (2.6, 4.2, voltas * passo + 2.4), (s * raio, 0, 0), 'rubra', v, 0.8)
    return v


def firma(J):       # Nhá Firma, dona do bar: larga, avental de couro de cabra, pano no ombro, coque alto com colher de pau, canecas na cintura
    pel, tr, cab = humano(J, 0.94, 1.18, barriga=12, busto=12.5, cano=11)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 15, 24, 47, 'saia', sa, ach=0.82, pregas=12, fundo=1.6); pano('saia_b', 23.2, 24.2, 6, 'rubra', sa, (0, 0, -40), ach=0.82, pregas=12, fundo=1.6)
    pano('ave', 16.4, 22.4, 36, 'couro_c', sa, (0, -1.2, 1), ach=0.86, abre=(180, 236), pregas=4, fundo=0.7)
    caixa('ave_p', (17, 2.2, 19), (0, -14.4, 25), 'couro_c', tr, 1.4, rot=(r(-6), 0, 0), dobra=0.5)
    for s in (-1, 1):
        fio('ave_a%d' % s, [(7 * s, -14.2, 34), (8.4 * s, -9.6, 42), (7 * s, 0, 46)], 1.0, 'couro_escuro', tr)
    caixa('bolso', (13, 1.6, 9), (0, -20.4, -12), 'couro', sa, 0.8, rot=(r(-8), 0, 0))
    faixa_cintura(pel, 17.4, 12, 'rubra_clara', 5)
    for k, (g, m) in enumerate(((66, 'cobre'), (92, 'lata'), (-74, 'cobre'))):      # canecas penduradas
        x, y = em_volta(20.4, g, 0.86); tubo('can%d' % k, 3.6, 3.3, 7, (x, y, 4), m, pel, lados=16); anel('cana%d' % k, 2.1, 0.7, (x + 3.4, y - 1, 4), m, pel, rot=(r(90), 0, 0))
    caixa('panoo', (9.5, 17, 3.6), (-13, 0, 47.4), 'pano_claro', tr, 1.6, rot=(0, r(-10), 0), dobra=0.8)
    caixa('panof', (9, 2.4, 20), (-13, -9.4, 37), 'pano_claro', tr, 1.0, rot=(r(-5), 0, 0), dobra=0.8)
    for k in range(2):
        caixa('panol%d' % k, (9.3, 2.7, 1.8), (-13, -9.7, 30.4 + k * 4), 'turquesa', tr, 0.4)
    bracos(J, 1.18, 'dobrada', mk=1.08)
    rosto(cab, sobr=1.3, sobr_ang=2, boca='sorriso', nariz=1.35, idade=2, queixo=(1.34, 1.04, 0.92))
    for s in (-1, 1):
        bola('boch%d' % s, 3.7, (7.8 * s, -9.8, -4.2), 'pele_rosada', cab, esc=(1, 0.5, 0.86), seg=14); bola('bri%d' % s, 1.7, (14 * s, -2.6, -6), 'turquesa', cab, seg=10)
    mechas(cab, CAB, 201, comp=0.7, solto=0.05, frente=False); franja(cab, CAB, 6, n=13, baixo=9.8, lado=2)
    bola('coq', 8.4, (0, 3.6, 17.4), 'cabelo', cab, esc=(1.1, 1, 0.94), seg=24)
    for k in range(4):
        fio('coqf%d' % k, [em_volta(8.4 - abs(k - 1.5) * 1.1, g) + (13.6 + k * 2.7,) for g in range(0, 361, 30)], 1.2, CAB[k % 3], cab).location = (0, 3.6, 0)
    fio('colher', [(-13, 1, 24), (-4, 3, 19), (9, 5, 13)], 0.95, 'madeira_clara', cab); bola('colherp', 3.3, (-14.4, 0.8, 25), 'madeira_clara', cab, esc=(1.2, 0.5, 1), seg=14)


def tonico(J):      # Tonico da Corda: braço de quem puxa peso o dia todo, sem manga, luvas grossas, rolos de corda, sino no peito
    pel, tr, cab = humano(J, 1.0, 1.1, cano=13, cinto='couro')
    colete_couro(tr, 'couro_c', 1.06, 2)
    faixa_cintura(pel, 15.6, 12, 'turquesa', 6)
    rolo('rol', tr, (0, 0.6, 27), 21, 5, rot=(0, r(52), 0), achata=(1, 0.56, 1))
    rolo('rop', pel, (17.6, 0, -2), 7.4, 4, rot=(0, r(84), 0), grosso=1.1, passo=1.7)
    ro = vazio('roldana', (-16.6, -4, 1), pel, (0, r(6), r(20)))
    tubo('rod', 6.2, 6.2, 3.2, (0, 0, 0), 'madeira_clara', ro, rot=(r(90), 0, 0), lados=22); tubo('roe', 1.8, 1.8, 4.8, (0, 0, 0), 'ferro', ro, rot=(r(90), 0, 0), lados=12)
    anel('ror', 6.2, 0.8, (0, 0, 0), 'ferro', ro, rot=(r(90), 0, 0)); fio('rog', [(0, 0, 6), (0, 0, 10), (3, 0, 12), (2, 0, 14.6)], 1.0, 'ferro', ro)
    bracos(J, 1.2, 'curta', mk=1.24, mat='camisa', dobra_mat='camisa_clara', fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 6.6, 5.6, 9, (0, 0, -13.4), 'couro', J['cotovelo_' + l], lados=20); anel('lub' + l, 6.6, 1.0, (0, 0, -9.4), 'couro_escuro', J['cotovelo_' + l]); joelheira(J, l, 'couro')
    fio('ape', [(-6, -9, 42), (0, -12.6, 34), (6, -9, 42)], 0.8, 'corda', tr); tubo('sino', 4.0, 1.6, 6, (0, -13.4, 31), 'latao', tr, lados=18); bola('sinob', 1.3, (0, -13.6, 27.6), 'ferro', tr, seg=10)
    rosto(cab, sobr=1.7, sobr_ang=4, boca='sorriso', nariz=1.4, idade=2, queixo=(1.3, 1.04, 1.0))
    bola('raspa', 14.0, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30)
    tubo('fita', 14.6, 14.6, 4.6, (0, 0.4, 6.8), 'rubra', cab, lados=32); bola('fitan', 2.6, (0, 15.4, 6.4), 'rubra', cab, seg=12)
    for s in (-1, 1):
        fio('fitp%d' % s, [(0, 15.6, 6), (3 * s, 17.4, 0), (4.4 * s, 16.6, -8)], 1.6, 'rubra_clara', cab)
    for s in (-1, 1):      # bigode de guidão
        fio('big%d' % s, [(0.6 * s, -14.8, -5), (5 * s, -14.4, -6.2), (9.4 * s, -11.8, -5.4), (11.4 * s, -10.2, -2.4)], 1.5, 'cabelo', cab)


def _mineiro(J, larg, alt):
    pel, tr, cab = humano(J, alt, larg, cano=13, cinto='couro_escuro')
    for l, s in LADOS:
        joelheira(J, l, 'couro')
        for k in range(2):
            bola('po%s%d' % (l, k), 2.7, ((k * 2 - 1) * 2, -5.6, -9 - k * 7), 'azinhavre', J['coxa_' + l], esc=(1.2, 0.4, 0.9), seg=10)
    return pel, tr, cab


def _capacete(cab, mat, lado=0):
    bola('capa', 16.8, (0, 0.8, 4.2), mat, cab, esc=(1, 1.02, 0.88), seg=30); tubo('capb', 19.2, 19.6, 2.0, (0, -0.4, 5.8), mat, cab, lados=32)
    fio('capc', [(0, -15.6, 9), (0, -9, 16.6), (0, 1, 19.2), (0, 12, 14.4), (0, 17, 7)], 1.3, 'ferro', cab)
    la = vazio('lamp', (4 * lado, -16.6, 11.4), cab, (r(-10), 0, 0)); tubo('lamc', 4.0, 3.4, 4.6, (0, 0, 0), 'latao', la, rot=(r(90), 0, 0), lados=18); bola('lamv', 3.0, (0, -2.6, 0), 'chama_clara', la, esc=(1, 0.5, 1), seg=14); tubo('lamt', 1.1, 1.1, 3, (0, 0.4, 4.2), 'latao', la, lados=10)


def damiao(J):      # Damião, o irmão mais velho: comprido e curvado, capacete amassado de cobre, cesto de minério nas costas, barba curta com azinhavre
    pel, tr, cab = _mineiro(J, 0.98, 1.06)
    tira(tr, 'couro', 1, 9.6); tira(tr, 'couro', -1, 9.6)
    ce = vazio('cesto', (0, 15.4, 24), tr); tubo('cesc', 12.6, 9.6, 27, (0, 0, 13.5), 'palha', ce, lados=22)
    for k in range(5):
        anel('cesa%d' % k, 10.0 + k * 0.68, 0.9, (0, 0, -11 + k * 5.8), ('palha_escura', 'palha')[k % 2], ce)
    rnd = random.Random(7)
    for k in range(13):
        g = k * 77; x, y = em_volta(rnd.uniform(1, 8.4), g); q = rnd.uniform(3.4, 5.6)
        caixa('min%d' % k, (q, q, q), (x, y, 13.4 + rnd.uniform(-1, 3)), ('cobre', 'rubra', 'azinhavre')[k % 3], ce, q * 0.2, rot=(k, k * 0.7, k * 1.3))
    bracos(J, 1.04, 'dobrada', mk=1.08, fechada=True)
    pk = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); fio('pkc', [(0, 0, 20), (0, 0, -84)], 1.7, 'madeira', pk)
    fio('pkf', [(0, -15, 14), (0, -8, 18.6), (0, 0, 20), (0, 8, 18.6), (0, 14, 14.6)], 2.0, 'ferro_claro', pk); bola('pkm', 3.2, (0, 0, 19.8), 'ferro', pk, seg=12)
    rosto(cab, sobr=1.5, sobr_ang=-8, boca='mansa', nariz=1.5, idade=3, queixo=(1.0, 1.0, 1.0))
    mechas(cab, CAB, 211, comp=0.8, solto=0.05, frente=False, voltas=(16, 4), linha=-6); barba(cab, 5, 1.05, CAB, n=19, volume=8.4)
    _capacete(cab, 'cobre', 0)


def nuno(J):        # Nuno, o irmão mais novo: atarracado, sem camisa por baixo do macacão, capacete de ferro virado de lado, marreta no ombro, costas para o irmão
    pel, tr, cab = _mineiro(J, 1.16, 0.9)
    caixa('mac', (22, 3, 21), (0, -9.6, 21), 'calca', tr, 1.8, rot=(r(-4), 0, 0), dobra=0.6); caixa('macb', (9, 1.4, 7), (0, -11.6, 24), 'calca_c', tr, 0.8)
    for s in (-1, 1):
        fio('sus%d' % s, [(8 * s, -10.6, 30), (9.6 * s, -7.4, 42), (8.6 * s, 2, 45), (5 * s, 9.4, 34)], 1.6, 'couro', tr); bola('sub%d' % s, 1.7, (8 * s, -11.8, 30), 'latao', tr, seg=10)
    fio('rasgo', [(-8, -9.8, 12), (-3, -11.4, 14), (3, -11.4, 12.6)], 0.6, 'costura', tr)
    bracos(J, 1.24, 'curta', mat='camisa', dobra_mat='camisa_clara', mk=1.16, fechada=True)
    for k in range(3):
        anel('bnd%d' % k, 5.8, 1.0, (0, 0, -6 - k * 2), 'bandagem', J['cotovelo_esq'])
    ma = vazio('marreta', (19, -3, -8), pel, (r(6), r(-6), 0)); tubo('mrc', 1.5, 1.5, 34, (0, 0, 22), 'madeira', ma, lados=10); caixa('mrh', (8.4, 14, 8.4), (0, 0, 22), 'ferro', ma, 1.4)
    rosto(cab, sobr=1.9, sobr_ang=12, boca='seria', nariz=1.5, idade=1, queixo=(1.34, 1.06, 0.98))
    mechas(cab, CAB, 223, comp=0.7, solto=0.05, frente=False, voltas=(16, 4), linha=-6); cicatriz(cab, 5, -1, -16, 9)
    for s in (-1, 1):
        fio('cos%d' % s, [(13.2 * s, -4, 1), (12.6 * s, -7, -6), (9.6 * s, -10, -10)], 2.0, 'cabelo', cab)
    _capacete(cab, 'ferro_claro', 1.4)


def abilio(J):      # Seu Abílio: junta o dinheiro do pedágio; miúdo, colete bom com corrente, óculos na ponta do nariz, caixa de ferro presa ao braço
    pel, tr, cab = humano(J, 0.92, 0.94, barriga=9, cano=8)
    caixa('col', (24.4, 16.6, 29), (0, 0.2, 23.6), 'casaca', tr, 5, dobra=0.6); caixa('colf', (3.4, 1.4, 25), (0, -9.4, 25), 'camisa_clara', tr, 0.4, rot=(r(-3), 0, 0))
    for k in range(4):
        bola('bot%d' % k, 1.1, (2.8, -10.4 - (1.2 if k in (1, 2) else 0), 15 + k * 5.6), 'latao', tr, seg=10)
    fio('rel', [(3, -12, 21), (7, -12.4, 16.6), (11, -9.2, 21)], 0.7, 'ouro', tr); fio('lac', [(-4, -9.6, 41.4), (0, -11.6, 40), (4, -9.6, 41.4)], 2.0, 'rubra', tr)
    for s in (-1, 1):
        fio('lap%d' % s, [(0, -11.2, 40), (2.2 * s, -12.0, 35.6), (3.4 * s, -11.8, 32)], 1.3, 'rubra', tr)
    bracos(J, 0.92, 'longa', mk=0.94, fechada=True)
    cx = J['caixa'] = vazio('caixa', (0, -2.4, -9), J['punho_esq']); caixa('cxc', (9, 17, 12), (0, 0, 0), 'ferro', cx, 1.0); caixa('cxt', (9.6, 17.6, 3), (0, 0, 6), 'ferro_claro', cx, 0.9); caixa('cxf', (1.6, 4, 5), (5, 0, 2.6), 'latao', cx, 0.6)
    fio('cxa', [(0, -5, 7), (0, -3, 10.4), (0, 3, 10.4), (0, 5, 7)], 0.9, 'ferro_claro', cx); anel('cxr', 5.0, 0.9, (0, 0, -15), 'ferro_claro', J['cotovelo_esq'])
    rosto(cab, sobr=1.4, sobr_ang=-10, boca='seria', nariz=1.3, idade=3, queixo=(0.96, 0.98, 0.82))
    mechas(cab, CAB, 231, comp=0.6, solto=0.05, frente=False, voltas=(16, 4), linha=-6)
    bola('calva', 13.9, (0, 0.8, 1.8), 'pele', cab, esc=(1, 1, 0.98), seg=30)
    for s in (-1, 1):
        for k in range(4):
            bola('tuf%d%d' % (s, k), 4.0 - k * 0.3, (12.6 * s, 0.4 + k * 2.8, 1.6 - k * 1.4), CAB[k % 3], cab, esc=(0.7, 1, 1), seg=12)
        anel('ocu%d' % s, 3.3, 0.6, (4.5 * s, -14.8, -2.2), 'latao', cab, rot=(r(90), 0, 0)); fio('oca%d' % s, [(7.6 * s, -14.2, -2), (12 * s, -8, 0.4), (13.6 * s, -2, 1)], 0.5, 'latao', cab)
    fio('ocp', [(-1.4, -15.6, -2), (0, -16.2, -1.4), (1.4, -15.6, -2)], 0.5, 'latao', cab)
    fio('big', [(-6, -13.0, -7), (0, -14.8, -5.4), (6, -13.0, -7)], 1.3, 'cabelo_claro', cab)


def marilda(J):     # Marilda: quer parar de pagar; alta, meia armadura feita de placa de mina, trança rubra comprida, lança curta, braço enfaixado
    pel, tr, cab = humano(J, 1.06, 1.0, busto=9.4, cano=16)
    pano('fral', 13.4, 17.4, 22, 'couro', pel, (0, 0, 12), ach=0.8, abre=(0, 110), pregas=6, fundo=0.8)
    for k, g in enumerate((-62, -22, 22, 62, 118, -118)):
        x, y = em_volta(16.6, g, 0.84); caixa('plq%d' % k, (9.4, 1.8, 14), (x, y, 1.6), ('cobre', 'ferro')[k % 2], pel, 0.8, rot=(r(-8), 0, r(-g if abs(g) < 90 else 180 - g)))
    peitoral(tr, 'cobre', 1.0); faixa_cintura(pel, 15, 13, 'rubra', 5)
    om = J['ombro_esq']; bola('ombp', 9.6, (1.4, 0, 1.6), 'ferro', om, esc=(1.05, 1, 0.72), seg=22); anel('ombr', 9.4, 1.0, (1.4, 0, -0.8), 'cobre', om)
    bracos(J, 1.0, 'curta', mk=1.0, fechada=True)
    for k in range(5):
        anel('fx%d' % k, 5.2 - k * 0.12, 1.0, (0, 0, -4 - k * 2.1), 'bandagem', J['cotovelo_dir'], rot=(r(6 * (-1) ** k), 0, 0))
    bracadeira(J, 'esq', 'couro')
    la = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('lac', 1.4, 1.5, 146, (0, 0, 62), 'madeira', la, lados=10)
    tubo('lap', 0.2, 3.2, 14, (0, 0, 76), 'ferro_claro', la, lados=4); tubo('lar', 2.2, 2.0, 5, (0, 0, 62), 'cobre', la, lados=12); fio('laf', [(0, 0, 57), (5, 1, 52), (6, 1, 44)], 1.6, 'rubra', la)
    rosto(cab, sobr=1.5, sobr_ang=12, boca='seria', nariz=1.05, idade=1, queixo=(1.08, 1.0, 0.92)); cicatriz(cab, -5, 1, 18, 10)
    mechas(cab, CAB, 241, comp=0.7, solto=0.05, frente=False); franja(cab, CAB, 14, n=13, baixo=8.6, lado=6)
    for k in range(13):      # a trança, por cima do ombro
        t = k / 12; bola('tra%d' % k, 4.3 - t * 1.7, (9 + 4.6 * math.sin(t * 2.4) + (k % 2) * 1.3, 10.4 - 19 * min(1, t * 1.7), -5 - k * 3.3), CAB[k % 3], cab, esc=(1, 1, 0.8), seg=14)
    anel('trn', 2.6, 1.0, (13.6, -8.8, -47), 'cobre', cab)


def rosalvo(J):     # Rosalvo: cria os bodes; colete de lã crespa, barba de bode, chapéu mole com pena, cajado de gancho, mamadeira de couro
    pel, tr, cab = humano(J, 1.0, 1.02, barriga=5, cano=12)
    rnd = random.Random(12)
    pano('las', 14.4, 16.6, 34, 'la', tr, (0, 0, 43), ach=0.8, abre=(0, 64), pregas=5, fundo=0.6)
    for k in range(86):      # lã em cachos
        g = rnd.uniform(34, 326); z = rnd.uniform(10, 42); x, y = em_volta(15.8 + (42 - z) * 0.05, g, 0.82)
        bola('cac%d' % k, rnd.uniform(1.9, 3.1), (x, y, z), ('la_clara', 'la', 'la_clara')[k % 3], tr, seg=9)
    faixa_cintura(pel, 15, 11, 'corda', 4); bolsa(pel, -15.4, 'couro', 1.0)
    bola('mam', 4.4, (13.4, -8, 3), 'couro_c', pel, esc=(0.9, 0.8, 1.3), seg=16); tubo('mamb', 1.4, 0.9, 4, (13.4, -8, 9.6), 'osso', pel, lados=10)
    bracos(J, 1.02, 'dobrada', mk=1.02, fechada=True)
    va = J['bengala'] = vazio('bengala', (0, -1, -5), J['punho_dir']); tubo('vara', 1.4, 1.7, 152, (0, 0, 68), 'madeira', va, lados=10)
    fio('varg', [(0, 0, 67), (0, -1, 74), (0, -6, 78), (0, -11, 74), (0, -11, 68), (0, -8, 66)], 1.6, 'osso', va)
    rosto(cab, sobr=1.8, sobr_ang=-8, boca='sorriso', nariz=1.6, idade=2, queixo=(1.04, 1.0, 0.94))
    mechas(cab, CAB, 251, comp=1.3, solto=0.3, frente=False)
    for k in range(9):       # barbicha
        fio('bbc%d' % k, [((k - 4) * 1.1, -11.6, -10), ((k - 4) * 0.8, -14, -15), ((k - 4) * 0.3, -14.4, -21 - (4 - abs(k - 4)) * 1.4)], 1.3, CAB[k % 3], cab)
    chapeu(cab, 'chapeu', 'turquesa', aba=22, copa=(11.4, 14.2, 10), cai=6, onda=3.2, ang=8)
    fio('pena', [(12, 2, 14), (15, 4, 22), (14, 8, 30)], 1.5, 'rubra_clara', cab)


def dita(J):        # Dita: cozinha e cuida de ferida; magra, idosa, lenço de bolinha, cesto de folhas no braço, colher e tesoura no avental branco
    pel, tr, cab = humano(J, 0.86, 0.86, busto=7.4, cano=8)
    sa = J['saia'] = vazio('saia', (0, 0, 11), pel)
    pano('saia_p', 11.4, 19.6, 44, 'saia', sa, ach=0.82, pregas=11, fundo=1.4); pano('avental', 12.6, 18.4, 34, 'pano_claro', sa, (0, -1, 0.6), ach=0.86, abre=(180, 236), pregas=4, fundo=0.6)
    faixa_cintura(pel, 13.4, 13, 'pano_claro', 5)
    for k in range(3):
        caixa('avb%d' % k, (15, 1.3, 1.8), (0, -15.4 - k * 0.3, -24 - k * 3), 'rubra', sa, 0.3, rot=(r(-8), 0, 0))
    caixa('peip', (13.4, 1.8, 15), (0, -10.4, 27), 'pano_claro', tr, 1.0, rot=(r(-4), 0, 0))
    fio('cru', [(0, -11.8, 31), (0, -12.0, 24)], 1.2, 'rubra', tr); fio('cru2', [(-3.4, -11.8, 27.6), (3.4, -11.8, 27.6)], 1.2, 'rubra', tr)
    pano('xal', 9.8, 17.6, 17, 'xale', tr, (0, 0, 47), ach=0.84, pregas=6, fundo=0.8, bico=3)
    bracos(J, 0.84, 'dobrada', mk=0.88, fechada=True)
    ce = vazio('cesto', (0, 0, -8), J['cotovelo_esq'], (r(94), 0, 0)); tubo('cec', 9.0, 6.4, 10, (0, 0, -6), 'palha', ce, lados=22); anel('ceb', 9.0, 1.0, (0, 0, -6), 'palha_escura', ce); fio('cea', [(-9, 0, -6), (-6.4, 0, 3), (0, 0, 6.4), (6.4, 0, 3), (9, 0, -6)], 0.9, 'palha_escura', ce)
    rnd = random.Random(4)
    for k in range(14):
        g = k * 137; x, y = em_volta(rnd.uniform(1, 6.4), g); bola('fol%d' % k, 2.6, (x, y, -5 + rnd.uniform(0, 2.6)), ('folha', 'folha_c')[k % 2], ce, esc=(1, 0.5, 1.4), seg=9)
    rosto(cab, sobr=1.0, sobr_ang=-8, boca='sorriso', nariz=1.2, idade=3, queixo=(0.94, 0.98, 0.84))
    mechas(cab, CAB, 261, comp=0.5, solto=0.0, frente=False); franja(cab, CAB, 8, n=11, baixo=8.8, lado=-3); lenco_cabeca(cab)
    for k in range(16):      # bolinhas do lenço
        g = 40 + k * 137.5; z = 6 + (k * 7) % 9; q = math.sqrt(max(4, 15.2 ** 2 - (z - 2) ** 2)); x, y = em_volta(q, g); bola('pin%d' % k, 1.2, (x, y + 1, z), 'pano_claro', cab, seg=8)


def gute(J):        # Gute: vigia do alto da pedra; adolescente, poncho comprido demais, luneta de cobre, apito, cabelo espetado, joelho ralado
    pel, tr, cab = humano(J, 0.78, 0.76, cano=8)
    pano('pon', 7.6, 19.4, 33, 'rubra', tr, (0, 0, 49), ach=0.86, pregas=6, fundo=1.0, bico=7)
    for k, (z, m) in enumerate(((-12, 'la_clara'), (-17, 'turquesa'), (-21, 'la_clara'))):
        a = 9.4 + (19.4 - 7.6) * (-z / 33); pano('pof%d' % k, a, a + 0.9, 2.4, m, tr, (0, 0, 49 + z), ach=0.86, pregas=6, fundo=1.0, bico=7)
    bracos(J, 0.74, 'dobrada', mk=0.8, fechada=True)
    lu = J['luneta'] = vazio('luneta', (0, -2, -4), J['punho_dir'], (r(200), 0, 0))
    for k, (a, h) in enumerate(((2.4, 8), (2.9, 8), (3.5, 8))):
        tubo('lun%d' % k, a, a, h, (0, 0, k * 7 - 6), ('latao', 'couro', 'latao')[k], lu, lados=16); anel('lur%d' % k, a + 0.2, 0.6, (0, 0, k * 7 - 2.4), 'cobre', lu)
    fio('api', [(-5, -8, 45), (0, -14.6, 33), (5, -8, 45)], 0.7, 'corda', tr); tubo('apt', 1.3, 1.3, 5, (0, -15.6, 31), 'latao', tr, rot=(0, r(90), 0), lados=10)
    for l, s in LADOS[:1]:
        for k in range(3):
            anel('jo%d' % k, 5.0, 1.1, (0, 0, -1 - k * 2), 'bandagem', J['joelho_' + l], rot=(r(6 * (-1) ** k), 0, 0))
    rosto(cab, sobr=1.1, sobr_ang=-4, boca='sorriso', nariz=0.8, queixo=(0.98, 0.98, 0.8))
    for s in (-1, 1):
        for k in range(3):
            bola('sar%d%d' % (s, k), 0.55, ((4.4 + k * 1.6) * s, -13.3 + k * 0.5, -3.6 - (k % 2) * 1.2), 'pele_funda', cab, seg=8)
    mechas(cab, CAB, 271, comp=1.0, solto=0.9, frente=False); franja(cab, CAB, 21, n=14, baixo=6, lado=-5)
    for k in range(15):
        g = k * 137.5; x, y = em_volta(9 + (k % 3), g); fio('esp%d' % k, [(x * 0.7, y * 0.7 + 1, 11), (x * 1.05, y * 1.05 + 1, 16), (x * 1.3, y * 1.3 + 2, 19 + (k % 4) * 1.5)], 1.7, CAB[k % 3], cab)
    tubo('tes', 14.7, 14.5, 3.4, (0, 0.3, 7.2), 'turquesa', cab, lados=30)


def cida(J):        # Cida Sete-Nós: faz corda e escala; seca e forte, arreio de corda no corpo com sete nós, rolo no ombro, mosquetões, luva sem dedo, trança curta raspada do lado
    pel, tr, cab = humano(J, 1.02, 0.9, busto=7.8, cano=17, cadarco=True)
    faixa_cintura(pel, 13.6, 11, 'couro', 4)
    for s in (-1, 1):        # o arreio
        fio('arr%d' % s, [(4 * s, -10, 12), (9.4 * s, -9.8, 28), (9.6 * s, -5, 42), (7 * s, 4, 45), (2 * s, 9.8, 34), (0, 9.8, 26)], 1.35, 'corda', tr)
        l = 'esq' if s < 0 else 'dir'
        for k in range(2):
            anel('arc%d%d' % (s, k), 7.4, 1.25, (0, 0, -7 - k * 3), 'corda', J['coxa_' + ('dir' if s > 0 else 'esq')], rot=(r(8), r(10 * s), 0))
    for k in range(7):       # os sete nós, na faixa do peito
        bola('no%d' % k, 1.9, (-9 + k * 3, -10.2 - 1.5 * math.sin(math.pi * k / 6), 25), ('rubra', 'corda')[k % 2], tr, esc=(1, 0.9, 1.2), seg=12)
    fio('nof', [(-10, -9.8, 25), (0, -12, 25), (10, -9.8, 25)], 1.1, 'corda', tr)
    rolo('rol', tr, (-3, 1.4, 27), 19.6, 4, rot=(0, r(-48), 0), mat='corda', mat2='turquesa', grosso=1.2, achata=(1, 0.58, 1))
    for k, g in enumerate((-58, 52, 78)):      # mosquetões e pinos
        x, y = em_volta(15, g, 0.84); anel('mos%d' % k, 2.7, 0.75, (x, y, 7), ('cobre', 'ferro_claro')[k % 2], pel, rot=(r(90), 0, r(g))); tubo('pin%d' % k, 0.5, 1.0, 9, (x + 1.4, y, 1.6), 'ferro_claro', pel, lados=8)
    bracos(J, 0.96, 'curta', mk=0.98, fechada=True)
    for l, s in LADOS:
        tubo('luv' + l, 5.2, 4.8, 6, (0, 0, -14.4), 'couro', J['cotovelo_' + l], lados=18); joelheira(J, l, 'couro')
    rosto(cab, sobr=1.3, sobr_ang=6, boca='sorriso', nariz=1.0, idade=0, queixo=(1.04, 1.0, 0.88))
    bola('raspa', 14.0, (0, 0.9, 1.9), 'raspado', cab, esc=(1, 1, 0.98), seg=30); mechas(cab, CAB, 281, comp=0.8, solto=0.1, frente=False, voltas=(72, 58, 44))
    franja(cab, CAB, 27, n=12, baixo=7, lado=7)
    for k in range(9):
        bola('trc%d' % k, 3.7 - k * 0.2, ((k % 2) * 1.4 - 0.7, 14.6 + k * 0.5, 4 - k * 3.2), CAB[k % 3], cab, esc=(1.1, 1, 0.8), seg=14)
    anel('trn', 2.5, 0.9, (0, 18.6, -25.4), 'turquesa', cab)
    for k in range(3):
        anel('bri%d' % k, 1.7, 0.5, (13.8, -3 + k * 2.4, -2 + k * 2.8), 'cobre', cab, rot=(0, r(90), 0))


def no_cego(J):     # Nó-Cego: corta corda de quem está na parede; comprido, cordas cortadas penduradas no corpo todo, máscara de pano com um nó no lugar da boca, um olho leitoso, picareta curta
    pel, tr, cab = humano(J, 1.1, 0.96, cano=15, cab_y=-4)
    pano('cap', 12.4, 22.4, 40, 'capuz', tr, (0, 0, 47), ach=0.84, abre=(0, 236), pregas=8, fundo=1.6, rasgo=8, semente=5)
    pano('trap', 13, 17.4, 24, 'capuz_claro', pel, (0, 0, 12), ach=0.8, pregas=8, fundo=1.2, rasgo=9, semente=8)
    rnd = random.Random(33)
    for k in range(19):      # as cordas das vítimas, cada uma de um tamanho, com a ponta desfiada
        g = -170 + k * 18.4; x, y = em_volta(16.4, g, 0.86); c = rnd.uniform(12, 27); m = ('corda', 'corda_e', 'turquesa', 'corda', 'rubra')[k % 5]
        fio('ct%d' % k, [(x * 0.8, y * 0.8, 13), (x, y, 10), (x * 1.08, y * 1.08, 10 - c * 0.5), (x * 1.06, y * 1.06, 10 - c)], 1.25, m, pel)
        for j in range(3):
            fio('cp%d%d' % (k, j), [(x * 1.06, y * 1.06, 10 - c), (x * 1.1 + (j - 1) * 1.7, y * 1.1, 5.6 - c)], 0.5, m, pel)
    colete_couro(tr, 'couro_escuro', 0.98, 1); fio('lacp', [em_volta(12, g, 0.86) + (43 - 4 * math.cos(r(g)),) for g in range(-180, 181, 24)], 2.0, 'corda_e', tr)
    bola('nof', 3.2, (0, -12.4, 38), 'corda', tr, seg=14)
    bracos(J, 0.98, 'longa', mk=1.04, fechada=True)
    for l, s in LADOS:
        for k in range(5):
            anel('ata%s%d' % (l, k), 5.2 - k * 0.1, 1.0, (0, 0, -3 - k * 2.3), ('corda_e', 'corda')[k % 2], J['cotovelo_' + l], rot=(r(5 * (-1) ** k), 0, 0))
        joelheira(J, l, 'ferro')
    rosto(cab, sobr=1.6, sobr_ang=14, boca='nada', nariz=1.1, idade=1, queixo=(1.0, 1.0, 0.96))
    bola('leite', 2.2, (-4.5, -12.6, 0.5), 'olho_cego', cab, esc=(1, 0.42, 1.05), seg=14); cicatriz(cab, -5, 2, 6, 14)
    mechas(cab, CAB, 291, comp=0.9, solto=0.15, frente=False); franja(cab, CAB, 17, n=12, baixo=6.5, lado=6); mascara(cab, 'lenco', 9)
    bola('nob', 3.7, (0, -15.6, -6.4), 'corda', cab, esc=(1.2, 0.8, 1), seg=16)      # o nó no lugar da boca
    for s in (-1, 1):
        fio('nop%d' % s, [(2 * s, -16, -6.4), (6 * s, -16.4, -9), (7 * s, -14.6, -14)], 1.3, 'corda', cab); fio('nov%d' % s, [(3 * s, -15, -6), (10 * s, -11.6, -4), (14.4 * s, -2, -2)], 1.2, 'corda', cab)
    bola('cpt', 16.6, (0, 2.8, 6.4), 'capuz', cab, esc=(1.02, 0.98, 0.82), seg=30); fio('cpp', [(0, 8, 18), (0, 15, 20), (1, 20, 15)], 3.0, 'capuz', cab)
    N.pano('cpz', 6.4, 18.4, 30, 'capuz', cab, (0, 2.6, 18.4), ach=1.0, abre=(0, 128), pregas=5, fundo=0.7)


def m_bengala(J, a, q):
    braco(J, 'dir', -20 - a * 6, 12, -50)


def m_luneta(J, a, q):
    braco(J, 'dir', -16, 6, -62)


def m_caixa(J, a, q):       # a caixa pesa: braço esticado do lado dela
    braco(J, 'esq', 2 + a * 4, 9, -8)


def m_cesto(J, a, q):
    braco(J, 'esq', -16, 8, -78); braco(J, 'dir', -10 - a * 8, 6, -26)


CORES = {
    'firma': {'pele': '#a86a48', 'pele_funda': '#7a4830', 'pele_rosada': '#c07a5c', 'iris': '#4a3018', 'cabelo': '#3a2622', 'cabelo_claro': '#5e423a', 'cabelo_escuro': '#241816', 'camisa': '#c89a4c', 'camisa_clara': '#e4bc70', 'saia': '#5c3a3e', 'calca': '#4a3236', 'bota': '#3e2a20'},
    'tonico': {'pele': '#8a5236', 'pele_funda': '#5e3624', 'raspado': '#5e3a2a', 'cabelo': '#241816', 'cabelo_claro': '#40302a', 'camisa': '#c4b494', 'camisa_clara': '#dccfb2', 'calca': '#4c5660', 'bota': '#443020'},
    'damiao': {'pele': '#b48058', 'pele_funda': '#84563a', 'cabelo': '#6e665e', 'cabelo_claro': '#948a80', 'cabelo_escuro': '#4c4640', 'camisa': '#8c5a44', 'camisa_clara': '#aa755c', 'calca': '#54483e', 'bota': '#3a2a20'},
    'nuno': {'pele': '#b07850', 'pele_funda': '#805034', 'cabelo': '#3c2a22', 'cabelo_claro': '#5c443a', 'cabelo_escuro': '#281c18', 'camisa': '#b8a888', 'camisa_clara': '#d2c4a6', 'calca': '#3e566a', 'calca_c': '#587288', 'bota': '#3a2a20'},
    'abilio': {'pele': '#cc9a74', 'pele_funda': '#9a6a4e', 'iris': '#4a5a5e', 'cabelo': '#a49a90', 'cabelo_claro': '#ccc4ba', 'cabelo_escuro': '#7c746c', 'camisa': '#dcd0b4', 'camisa_clara': '#f0e8d0', 'casaca': '#4a5e4a', 'calca': '#5a4c40', 'bota': '#2e221c'},
    'marilda': {'pele': '#9c6040', 'pele_funda': '#6e402a', 'iris': '#5a7a4a', 'cabelo': '#9a3a22', 'cabelo_claro': '#c25a34', 'cabelo_escuro': '#6c2616', 'camisa': '#54443e', 'camisa_clara': '#746058', 'calca': '#463a38', 'bota': '#30221c'},
    'rosalvo': {'pele': '#b4805a', 'pele_funda': '#84583c', 'iris': '#c8923a', 'cabelo': '#b0a08c', 'cabelo_claro': '#d2c6b2', 'cabelo_escuro': '#867866', 'camisa': '#7a6a4c', 'camisa_clara': '#98866a', 'calca': '#5c4a3a', 'bota': '#44301f', 'chapeu': '#6a4c34'},
    'dita': {'pele': '#7c4a32', 'pele_funda': '#542f20', 'cabelo': '#b8b2aa', 'cabelo_claro': '#dcd8d0', 'cabelo_escuro': '#8c8680', 'camisa': '#6c8a94', 'camisa_clara': '#8eaab2', 'saia': '#8e5a3c', 'xale': '#c48a4a', 'calca': '#5a4636', 'bota': '#4a3426', 'lenco': '#a8402e', 'lenco_claro': '#c85e46'},
    'gute': {'pele': '#c08a60', 'pele_funda': '#8e5c40', 'iris': '#4e7a8a', 'cabelo': '#c8923e', 'cabelo_claro': '#e8bc68', 'cabelo_escuro': '#946424', 'camisa': '#b8a684', 'camisa_clara': '#d0c2a2', 'calca': '#5e5244', 'bota': '#5a3e2a'},
    'cida': {'pele': '#96603e', 'pele_funda': '#6a4028', 'iris': '#6a8a4a', 'raspado': '#5c3e30', 'cabelo': '#2a1c1a', 'cabelo_claro': '#48342e', 'cabelo_escuro': '#1a1010', 'camisa': '#5a7a76', 'camisa_clara': '#7c9c96', 'calca': '#6a5644', 'bota': '#8a5230'},
    'no_cego': {'pele': '#a89080', 'pele_funda': '#786458', 'iris': '#a8702c', 'cabelo': '#4c4644', 'cabelo_claro': '#6c6462', 'cabelo_escuro': '#322c2c', 'camisa': '#4a3a38', 'camisa_clara': '#64504c', 'calca': '#3e3432', 'bota': '#2a201e', 'capuz': '#6e3c30', 'capuz_claro': '#8a5442', 'lenco': '#a8987c', 'lenco_claro': '#c4b496'},
}
G13 = {'corda': '#c8a870', 'corda_e': '#96784a', 'couro_c': '#9a6a42', 'lata': '#8e9290', 'latao': '#c89a48', 'azinhavre': '#5a9a84', 'ferro': '#5c5e66', 'ferro_claro': '#989aa2', 'folha': '#4e7a3e', 'folha_c': '#7aa452', 'ouro': '#dca63c', 'palha': '#d0a858', 'palha_escura': '#a07c3c'}
NOVOS = {
    'firma': (firma, jeito_saia(2, 0.7), QA, ANDA),
    'tonico': (tonico, jeito_calca(4, 0.9), QA, ANDA),
    'damiao': (damiao, K.apruma(jeito_calca(10, 0.85, m_bengala), 'bengala', chao=84, folga=1), QB, ANDA),
    'nuno': (nuno, jeito_calca(4, 0.9), QA, ANDA),
    'abilio': (abilio, jeito_calca(5, 0.8, m_caixa), QA, ANDA),
    'marilda': (marilda, K.apruma(jeito_calca(1, 1.0, m_bengala), 'bengala', chao=84, folga=1), QB, ANDA),
    'rosalvo': (rosalvo, K.apruma(jeito_calca(5, 0.9, m_bengala), 'bengala', chao=84, folga=1), QB, ANDA),
    'dita': (dita, jeito_saia(7, 0.65, m_cesto), QA, ANDA),
    'gute': (gute, jeito_calca(1, 1.1, m_luneta), QA, ANDA),
    'cida': (cida, jeito_calca(2, 1.05), QA, None),       # anda com você: precisa de todos os golpes
    'no_cego': (no_cego, jeito_calca(8, 1.0), (220, 256, 110, 222), None),
}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **G7, **G13, **v} for k, v in CORES.items()}, {})
    F.METAL.update({'cobre', 'ferro', 'ferro_claro', 'latao', 'lata'})
    F.SEM_TONS.update({'chama_clara'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
