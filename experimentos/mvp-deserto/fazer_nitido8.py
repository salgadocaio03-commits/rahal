"""Rahal: as peças do norte do Sal Branco (Farol Tombado por dentro e Mina Funda), nas duas versões, a pequena e a nítida.

    LINHAS=4 python3 fazer_nitido8.py parede_rosa --amostras=11      # só uma
Nomes, tamanhos e pés estão em docs/design/2026-12-23-desenhos-sal-norte.md: 1 unidade = 1 pixel da versão pequena.
"""
import math
import random

import fazer_nitido5 as P
from mathutils import Vector, noise
from fazer_nitido2 import corrente
from fazer_nitido3 import engrenagem
from fazer_nitido5 import C, an, bl, cv, cx, fs, grupo, malha, monte, peca, r, rocha, suave, tb  # noqa: F401

# quadro (largura, altura, pé x, pé y) e raio de cada uma
for _nome, _q in {'lamparina_farol': (240, 320, 120, 262, 0), 'lamparina_acesa': (240, 320, 120, 262, 0), 'parede_rosa': (524, 330, 262, 270, 0),
                  'farol_dentro': (1260, 610, 630, 410, 0), 'escada_mina': (240, 300, 120, 220, 0), 'escada_sobe': (200, 330, 100, 290, 0), 'escora': (346, 290, 173, 250, 0), 'vagonete_sal': (290, 230, 145, 170, 0)}.items():
    C.PECAS[_nome] = (None, *_q, 1)
fs.COR.update({'rs': '#c8787c', 'rs_e': '#a05664', 'rs_f': '#6c3448', 'rs_c': '#e2a09a', 'rs_b': '#f6d2c2', 'rs_l': '#fff0e4', 'rs_o': '#d88c74', 'veu': '#8a4658', 'pedra_m': '#54464e', 'pedra_me': '#3a3038', 'pedra_mc': '#75646a', 'veio_f': '#40202f',
               'vd': '#5a8c92', 'vd_e': '#38606c', 'vd_c': '#92bcba', 'vd_b': '#d8ece2', 'vd_f': '#24404c', 'lt': '#b88438', 'lt_e': '#84582c', 'lt_c': '#e4bc68', 'fer': '#4e4a50', 'fer_e': '#343038', 'fer_c': '#7c7678', 'ferr': '#8c4c30', 'ver_f': '#8a3c34',
               'fogo1': '#fff6cc', 'fogo2': '#ffd86c', 'fogo3': '#f8a03c', 'luz_a': '#f0c878', 'luz_b': '#ffe9a8', 'luz_e': '#c88c48', 'pau': '#8a6844', 'pau_e': '#5e442e', 'papel': '#e2d4b0', 'fulig': '#2c262c', 'azo': '#40699a',
               'cal': '#cfc6b0', 'cal_c': '#e4dcc8', 'cal_e': '#aaa08c', 'tij': '#94543e', 'tij_e': '#74402f', 'tij_c': '#ac6c50', 'junta': '#5c4a42', 'sl': '#e6dfd4', 'sl_e': '#cdc3ba', 'escuro': '#1c161c', 'fundo1': '#5a4438', 'fundo2': '#3c2c28', 'fundo3': '#241a1c', 'pau_c': '#a88458', 'colchao': '#b8a888', 'colchao_e': '#8a7a62', 'manta': '#6a4a5a', 'carta': '#d8c494', 'cc1': '#a89a88', 'cc2': '#94877a', 'cc3': '#7c7068', 'tt1': '#7e4c3c', 'tt2': '#684034', 'tt3': '#8e5a46', 'jj': '#54423c', 'marca_c': '#6a2a28'})
fs.MANCHAS.update({'pau_m': (0.05, [(0.0, 'pau_e'), (0.4, 'pau')]), 'fer_m': (0.06, [(0.0, 'ferr'), (0.30, 'fer'), (0.75, 'fer_c')]), 'pedra_mm': (0.03, [(0.0, 'pedra_me'), (0.40, 'pedra_m'), (0.70, 'pedra_mc')])})
fs.refaz_paleta()


# ---------- o farol ----------
def lamparina(acesa):
    """A luz do farol: a gaiola de latão com os anéis de vidro, calçada no chão torto, com um lado quebrado por onde se alcança o pavio."""
    rnd = random.Random(811); Z0, Z1, ZM = 96.0, 222.0, 159.0
    V = dict(f='luz_e', e='luz_a', m='luz_b', c='fogo1', b='fogo1', d='luz_a') if acesa else dict(f='vd_f', e='vd_e', m='vd', c='vd_c', b='vd_b', d='vd_e')
    if acesa:      # o fogo dá luz de verdade: clareia o latão por dentro
        for m, forca in (('fogo1', 2.5), ('fogo2', 2.0), ('fogo3', 1.5), ('rs_l', 2.5), ('luz_a', 0.35), ('luz_b', 0.45)):
            n = fs.material(m).node_tree.nodes; b = n[fs.MATS[m]['n']['luz']]; b.inputs['Emission Color'].default_value = b.inputs['Base Color'].default_value; b.inputs['Emission Strength'].default_value = forca
    R = lambda z: 53 * math.sqrt(max(0.05, 1 - ((z - ZM) / 98) ** 2))
    pt = lambda g, z, k=0.0: (math.sin(r(g)) * (R(z) + k), -math.cos(r(g)) * (R(z) + k), z)      # g: 0 é a frente, para a direita sobe
    # calços: o chão do farol é a parede dele, deitada
    for x, y, w, h, g in ((-36, -18, 34, 7, 8), (34, -20, 30, 12, -10), (0, 26, 60, 8, 3), (38, -21, 24, 5, 14)):
        cx((w, 17, h), (x, y, h / 2 + (12 if h == 5 else 0)), 'pau_m', 1, (0, 0, r(g)), 0.6)
    for k, (x, y, z) in enumerate(((-52, -14, 3), (-47, -26, 3), (55, -14, 3), (50, -30, 3))):
        cx((13, 8, 6), (x, y, z), ('ver_f', 'papel')[k % 2], 1, (0, 0, r(25 * k)), 0.7)
    with grupo((0, 0, 11), (0, r(-4), 0)):
        # o pé de ferro: base, caixa da corda, coluna
        for q, h, z, m in ((50, 6, 3, 'fer_m'), (44, 5, 8, 'fer_e'), (38, 5, 13, 'fer_m')):
            tb(q, q - 1.5, h, (0, 0, z), m, lados=40)
        for k in range(12):
            a = r(k * 30 + 12); bl(1.9, (math.sin(a) * 45.6, -math.cos(a) * 45.6, 7), 'fer_c', (1, 1, 0.7), 8)
        cx((46, 40, 46), (0, 0, 38), 'fer_e', 2.5)
        for x in (-22, 22):
            cx((5, 43, 48), (x, 0, 38), 'fer_m', 1)
        cx((50, 44, 5), (0, 0, 62), 'lt', 1.4); cx((50, 44, 3), (0, 0, 16.6), 'lt_e', 1)
        for x, z, q, n, m in ((-8, 44, 11, 14, 'lt'), (9, 33, 7.4, 10, 'lt_c'), (-7, 25, 5, 8, 'lt_e')):      # a máquina que girava a luz
            with grupo((x, -21.6, z), (r(90), 0, r(0))):
                tb(q * 0.86, q * 0.86, 1.6, (0, 0, -0.6), 'lt_e', lados=22); engrenagem(q, 1.7, m, n); tb(2.4, 2.2, 5, (0, 0, 1), 'fer_c', lados=10)
                for i in range(4):
                    cx((q * 1.8, 1.8, 1.4), (0, 0, 0.8), m, 0.4, (0, 0, r(45 * i)))
        cv([(24, -8, 36), (34, -10, 36), (35, -13, 48), (43, -14, 48)], [2, 2, 1.8, 2.4], 'fer_c', 8); bl(3.4, (45, -14, 48), 'pau', (1.5, 1, 1), 10)      # a manivela
        corrente((-30, -10, 60), (-31, -13, 20), 0, 'fer_c', 1.0, 4.2); tb(5.6, 6.4, 15, (-31, -13, 17), 'fer_e', lados=16); an(2.4, 0.8, (-31, -13, 26), 'fer_c', (r(90), 0, 0))      # o contrapeso
        tb(26, 40, 12, (0, 0, 70), 'fer_m', lados=36); tb(46, 48, 6, (0, 0, 79), 'lt', lados=44); an(48, 1.8, (0, 0, 82), 'lt_c'); an(47, 1.4, (0, 0, 76.4), 'lt_e')
        for k in range(18):
            a = r(k * 20); bl(1.5, (math.sin(a) * 48.6, -math.cos(a) * 48.6, 79), 'lt_c', seg=6)
        tb(40, 40, 1.5, (0, 0, 82.4), 'fer_e', lados=36)
        # lá dentro: o tanque, o pavio e o copo de vidro
        tb(13, 11, 17, (0, 0, 91), 'lt', lados=24); an(13, 1.3, (0, 0, 86), 'lt_c'); an(12, 1.2, (0, 0, 98), 'lt_c'); tb(4, 3.4, 8, (0, 0, 105), 'lt_e', lados=14); tb(7, 7, 2.6, (0, 0, 110), 'lt_c', lados=18)
        if acesa:
            bl(38, (0, 12, 158), 'fogo3', (1.05, 0.3, 1.5), 26); bl(29, (3, 0, 146), 'fogo2', (1, 0.3, 1.25), 26)      # o clarão lá dentro
            for q, h, m, x in ((13, 62, 'fogo3', 5), (9.6, 48, 'fogo1', 4), (5, 26, 'rs_l', 4)):
                cv([(x, -14 + q * -0.5, 111), (x + 1, -15 - q * 0.5, 111 + h * 0.3), (x - 1.4, -15 - q * 0.5, 111 + h * 0.66), (x + 2, -15 - q * 0.5, 111 + h)], [q * 0.7, q, q * 0.62, 0.4], m, 12)
        else:
            cx((5, 1.6, 6), (0, 0, 114), 'fulig', 0.5)
            for k in range(6):      # o copo, com um dente quebrado
                a = r(k * 60); cv([(math.sin(a) * 6, -math.cos(a) * 6, 111), (math.sin(a) * 8, -math.cos(a) * 8, 122), (math.sin(a) * 5, -math.cos(a) * 5, 138 - (k == 1) * 9)], [0.7, 0.7, 0.6], 'vd_c', 5)
        # os oito vidros: anéis de cima a baixo, um olho no meio; o da direita da frente quebrou
        for k in range(8):
            g0 = -30 + k * 45; quebrado = k == 1; frente = k in (0, 1, 7, 2, 6)
            for j in range(21):
                z = Z0 + 4 + j * (Z1 - Z0 - 8) / 20; d = abs(z - ZM); a, b = g0 - 20, g0 + 20
                if quebrado:      # sobram uns cacos presos na moldura
                    c = 5.5 + 5.5 * math.sin(j * 1.9) + 3 * math.sin(j * 4.1); faixas = ((a, a + max(1, c)), (b - max(1, 6 + 5 * math.cos(j * 1.3)), b))
                    if d > 47:
                        faixas = ((a, b),)
                else:
                    faixas = ((a, b),)
                for a1, b1 in faixas:
                    if b1 - a1 < 2:
                        continue
                    n = max(2, int((b1 - a1) / 6)); m = V['c'] if j % 2 == 0 else V['e']
                    if d < 27 and not quebrado and frente:
                        m = V['e'] if j % 2 else V['m']
                    cv([pt(a1 + (b1 - a1) * i / n, z, 0.6) for i in range(n + 1)], [2.5 if j % 2 == 0 else 2.2] * (n + 1), m, 7)
                    vv = [pt(a1 + (b1 - a1) * i / n, z + s * 3.0, -1.6) for s in (-1, 1) for i in range(n + 1)]
                    malha(vv, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], V['f'] if d > 27 or quebrado else V['d'])
            if not quebrado:      # o olho de boi
                for q, w, m in ((25, 2.0, V['c']), (20.5, 1.8, V['e']), (16.5, 1.9, V['c']), (12.4, 1.6, V['m'])):
                    cv([pt(g0 + math.degrees(math.cos(r(t * 15)) * q / R(ZM)) * 0.72, ZM + math.sin(r(t * 15)) * q, 2.2) for t in range(25)], [w] * 25, m, 6)
                c = pt(g0, ZM, 1.5)
                with grupo(c, (0, 0, r(g0))):
                    bl(9.4, (0, 0, 0), V['b'], (1, 0.5, 1), 22); bl(3.2, (-3, -4.2, 3), 'fogo1' if acesa else 'rs_l', (1, 0.4, 1.2), 10)
            # as costelas de latão
            g = g0 + 22.5; cv([pt(g, Z0 + (Z1 - Z0) * i / 12, 2.4) for i in range(13)], [2.3] * 13, 'lt', 8)
            for i in range(7):
                bl(1.2, pt(g, Z0 + 8 + i * 18, 4.6), 'lt_c', seg=6)
        for z, q in ((Z0, 3.0), (Z1, 2.8)):
            an(R(z) + 1.6, q, (0, 0, z), 'lt'); an(R(z) + 1.6, 1.2, (0, 0, z + 3), 'lt_c')
        tb(R(Z0) + 1, R(Z0) + 1, 9, (0, 0, 89), 'lt_e', lados=44)
        # o chapéu: cúpula de cobre com fumeiro, uma chapa levantada
        tb(R(Z1) + 3, 27, 13, (0, 0, Z1 + 8), 'lt', lados=40); an(27, 1.5, (0, 0, Z1 + 14.6), 'lt_c'); tb(26, 9, 11, (0, 0, Z1 + 19), 'lt_e', lados=32); tb(8, 8, 11, (0, 0, Z1 + 29), 'fer_e', lados=20); tb(12, 4, 7, (0, 0, Z1 + 37), 'lt', lados=22); bl(3.4, (0, 0, Z1 + 42), 'lt_c')
        for k in range(8):
            a = r(k * 45 + 17); cv([(math.sin(a) * (R(Z1) + 3.4), -math.cos(a) * (R(Z1) + 3.4), Z1 + 2), (math.sin(a) * 27.6, -math.cos(a) * 27.6, Z1 + 14.6), (math.sin(a) * 9.4, -math.cos(a) * 9.4, Z1 + 25)], [1.3, 1.3, 1], 'lt_c', 6)
    # quem ainda cuidou dela: amarra de corda azul, almotolia, fósforo, caderno, cacos
    for k in range(3):
        an(50.4, 1.3, (6.5, 0, 98 + k * 2.5), 'corda', (0, r(-4), 0))
    for q, h in ((0, 30), (1, 22)):
        cv(*suave([(-24 + q * 3, -46, 99), (-23 + q * 8, -51, 98 - h * 0.5), (-26 + q * 9, -50, 98 - h)], [2.4, 2.8, 2.0], 5), 'azo', 6)
    bl(3.6, (-22, -47, 100), 'azo', (1.2, 0.8, 1), 12)
    with grupo((-70, -30, 0)):      # a almotolia de bico comprido
        tb(12, 11, 15, (0, 0, 7.5), 'ver_f', lados=24); tb(11, 3, 9, (0, 0, 19.5), 'ver_f', lados=24); an(11.8, 1, (0, 0, 14.6), 'fer_c'); an(12, 1, (0, 0, 1.4), 'fer_e')
        cv([(0, 0, 23), (-6, -4, 32), (-16, -9, 39), (-21, -11, 39)], [2, 1.6, 1.1, 0.8], 'fer_c', 7); cv(*suave([(10, 0, 17), (18, 0, 19), (18, 0, 8), (11, 0, 5)], [1.4] * 4, 4), 'fer_c', 6)
    with grupo((74, -26, 1), (0, 0, r(-18))):      # o caderno de quem acendia
        cx((25, 19, 2), (0, 0, 1), 'ver_f', 0.6); cx((23, 17, 3), (0, 0, 2.8), 'papel', 0.5); cx((0.8, 17, 3.4), (0, 0, 3), 'pau_e', 0.2)
        for s in (-1, 1):
            for j in range(5):
                cx((8 - (j * 3 + s) % 3, 0.8, 0.4), (5.8 * s, 5.6 - j * 2.8, 4.5), 'fulig', 0.1)
    for k in range(15):
        x, y = 38 + rnd.uniform(-22, 32), -50 + rnd.uniform(-9, 9); q = rnd.uniform(2.6, 6.4); a = rnd.uniform(0, 6.28)
        malha([(math.cos(a + t * 2.1 + rnd.uniform(-0.3, 0.3)) * q, math.sin(a + t * 2.1) * q * 0.8, 1.2 + (t == 0) * q * 0.5) for t in range(3)], [(0, 1, 2)], (V['b'], V['c'], V['e'])[k % 3], (x, y, 0), liso=False)


@peca('lamparina_farol')
def lamparina_farol(): lamparina(False)


@peca('lamparina_acesa')
def lamparina_acesa(): lamparina(True)


# ---------- a mina ----------
def cristal(p, q, rnd, tons=('rs_c', 'rs_b', 'rs', 'rs_l'), tomba=26):
    """O sal cresce em cubos: um grande e os pequenos entrando nele."""
    cx((q, q, q), p, tons[rnd.randrange(3)], q * 0.05, (r(rnd.uniform(-tomba, tomba)), r(rnd.uniform(-tomba, tomba)), rnd.uniform(0, 1.57)))


@peca('parede_rosa')
def parede_rosa():
    """A parede do fundo da Mina Funda: o sal em camadas, cortado a picareta, com um veio aberto em cubos e as contas de alguém riscadas."""
    rnd = random.Random(823); nx, nz, W = 300, 170, 222.0
    alto = lambda x: (226 + 13 * noise.noise(Vector((x * 0.018, 3.1, 0))) + 7 * noise.noise(Vector((x * 0.07, 1.1, 5)))) * (1 - 0.30 * max(0, (abs(x) - 168) / 54) ** 2)
    beira = lambda t: W * (1 + 0.035 * math.sin(t * 9) + 0.03 * math.sin(t * 23 + 1) - 0.07 * t)
    oco = lambda x, z: max(0.0, 1 - ((x + 52) / 68) ** 2 - ((z - 74) / 76) ** 2)      # onde mais se cavou
    def camada(x, z): return z + 13 * noise.noise(Vector((x * 0.009, 0, 2))) + x * 0.07 + 3.2 * noise.noise(Vector((x * 0.04, z * 0.03, 7)))
    def frente(x, z):
        p = Vector((x, 0, z)); lasca = noise.cell(Vector((x * 0.043 + 0.6 * noise.noise(p * 0.03), z * 0.055 + 0.5 * noise.noise(p * 0.03 + Vector((5, 5, 5))), 1.0)))
        c = camada(x, z); deg = 3.2 * math.sin(c * 0.21) + 2.4 * math.sin(c * 0.083 + 1)
        return -30 - 9 * noise.noise(p * 0.012) - 5 * noise.noise(p * 0.04) - 5.5 * lasca - deg - 13 * max(0, 1 - z / 40) ** 1.6 + 30 * oco(x, z) ** 0.6 + 26 * max(0, (abs(x) - 176) / 46) ** 2 + 12 * max(0, (z - 180) / 50) ** 2
    vs, info = [], []
    for i in range(nx + 1):
        for j in range(nz + 1):
            t = j / nz; x = (2 * i / nx - 1) * beira(t); z = t * alto(x); vs.append((x, frente(x, z), z)); info.append((x, z, camada(x, z), t))
    TOM = [(0, 'rs_f'), (9, 'rs_e'), (22, 'rs'), (39, 'rs_c'), (45, 'rs'), (60, 'rs_o'), (66, 'rs'), (86, 'veu'), (91, 'rs_e'), (104, 'rs'), (122, 'rs_c'), (134, 'rs_b'), (138, 'rs_c'), (146, 'rs'), (163, 'rs_e'), (171, 'rs_o'), (177, 'rs_e'), (190, 'rs_f'), (197, 'pedra_mm')]
    fc, mt = [], []
    for i in range(nx):
        for j in range(nz):
            a = i * (nz + 1) + j; fc.append((a, a + nz + 1, a + nz + 2, a + 1)); x, z, c, t = info[a]; m = TOM[0][1]
            for lim, tom in TOM:
                if c >= lim:
                    m = tom
            if abs(x) > 196 + 9 * noise.noise(Vector((z * 0.05, x * 0.05, 3))):
                m = 'pedra_mm'
            elif oco(x, z) > 0.55 and m in ('rs_f', 'veu', 'rs_e', 'rs'):
                m = {'rs_f': 'rs_e', 'veu': 'rs_e', 'rs_e': 'rs', 'rs': 'rs_c'}[m]      # recém-cavado, mais claro
            mt.append(m)
    malha(vs, fc, mt)
    topo = [(-W, 26, 0), (W, 26, 0)]      # o que fecha por trás
    malha([(x, frente(x, alto(x)) + dy, alto(x) - dz) for x in range(-200, 201, 10) for dy, dz in ((0, 0), (34, 5))], [(k * 2, k * 2 + 2, k * 2 + 3, k * 2 + 1) for k in range(40)], 'pedra_mm'); del topo
    # a rocha escura em cima e dos lados
    def pedra(q, p, larg=1.2):      # bloco de quina, meio rachado
        cx((q * larg, q * 0.9, q), p, 'pedra_mm', q * 0.09, (r(rnd.uniform(-16, 16)), r(rnd.uniform(-24, 24)), r(rnd.uniform(-30, 30))), q * 0.05)
        for k in range(2):      # lasca por cima, para a pedra não ficar lisa
            w = q * rnd.uniform(0.35, 0.6); cx((w * larg, w * 0.7, w), (p[0] + rnd.uniform(-0.32, 0.32) * q, p[1] - q * 0.3, p[2] + rnd.uniform(-0.3, 0.3) * q), 'pedra_mm', w * 0.08, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-30, 30)), r(rnd.uniform(-35, 35))), 0.8)
    x = -205
    while x < 205:
        q = rnd.choice((24, 34, 46, 38, 28)); pedra(q, (x + q * 0.4, rnd.uniform(-20, -4), alto(x + q * 0.4) - q * rnd.uniform(0.1, 0.36)), rnd.uniform(1.0, 1.5)); x += q * 0.78
    for e in (-1, 1):
        z = 4
        while z < 205:
            q = rnd.choice((26, 40, 32, 48)); pedra(q, (e * (beira(z / 230) - 6 - q * rnd.uniform(-0.1, 0.35)), rnd.uniform(-24, -6), z + q * 0.35), rnd.uniform(0.8, 1.1)); z += q * 0.8
    for x, z, q in ((-176, 186, 40), (150, 196, 44), (182, 28, 42), (-186, 14, 36), (188, 176, 38)):      # umas entram no sal
        pedra(q, (x, frente(x, z) + q * 0.22, z))
    # marcas de picareta: riscos curtos, em leque, como o braço faz
    for k in range(120):
        x = -52 + rnd.gauss(0, 34); z = 74 + rnd.gauss(0, 34)
        if oco(x, z) < 0.08 or z < 14:
            continue
        c = rnd.uniform(7, 14); g = r(rnd.uniform(12, 36) * (1 if x > -52 else -1)); y = frente(x, z); a, b = (x, y - 0.5, z), (x + math.sin(g) * c, frente(x + math.sin(g) * c, z + math.cos(g) * c) - 0.5, z + math.cos(g) * c)
        cv([a, tuple((Vector(a) + Vector(b)) / 2 + Vector((0, 0.4, 0))), b], [1.5, 1.1, 0.3], ('rs_f', 'veu', 'rs_e')[k % 3], 5); cv([(a[0] + 1.7, a[1], a[2]), (b[0] + 1.3, b[1], b[2])], [0.6, 0.2], 'rs_b', 4)
    # rachaduras
    for x0, z0, n, g in ((-150, 196, 9, -70), (30, 200, 8, -115), (176, 150, 8, -100), (-118, 60, 5, 150)):
        pts = []; x, z = x0, z0
        for k in range(n):
            pts.append((x, frente(x, z) - 0.4, max(6, z))); b = r(g + rnd.uniform(-48, 48)); x += math.cos(b) * 13; z += math.sin(b) * 13
        cv(pts, [1.7 - 1.3 * k / n for k in range(n)], 'rs_f', 5)
    # o veio aberto: um buraco escuro cheio de cubos
    vx, vz = 104, 96; yv = frente(vx, vz)
    n = 40; anel = [(vx + math.cos(k / n * 6.283) * (39 + 5 * math.sin(k * 1.3)), vz + math.sin(k / n * 6.283) * (50 + 6 * math.sin(k * 0.9 + 2)) + math.cos(k / n * 6.283) * 12) for k in range(n)]
    malha([(vx, yv - 2, vz)] + [(x, frente(x, z) - 2.2, z) for x, z in anel], [(0, 1 + k, 1 + (k + 1) % n) for k in range(n)], 'veio_f')
    for k in range(78):
        a = rnd.uniform(0, 6.283); d = 0.62 + 0.4 * rnd.random(); x = vx + math.cos(a) * 41 * d; z = vz + math.sin(a) * 52 * d + math.cos(a) * 12 * d; q = (17 - 10 * d) * rnd.uniform(0.6, 1.15) if d > 0.34 else rnd.uniform(9, 14)
        cristal((x, min(frente(x, z), yv + 3) - 2 - (1 - abs(d - 0.7)) * 4, z), q, rnd, ('rs_c', 'rs', 'rs_b') if d > 0.45 else ('rs_b', 'rs_c', 'rs_c'))
    for x, z, q in ((92, 66, 25), (120, 88, 22), (94, 110, 20), (116, 126, 17), (78, 90, 14), (106, 50, 13)):
        cristal((x, yv - 8, z), q, rnd, ('rs_c', 'rs_o', 'rs_b'), 24)
    for x, z in ((-168, 120), (-22, 178), (168, 52), (18, 30), (-182, 48), (56, 168)):      # cubinhos soltos na parede
        for k in range(9):
            xx, zz = x + rnd.gauss(0, 7), max(4, z + rnd.gauss(0, 6)); cristal((xx, frente(xx, zz) - 0.6, zz), rnd.uniform(3, 9), rnd)
    # as contas de quem ficou: riscos de cinco em cinco, que param no meio
    def risco(a, b, w):
        y = min(frente(a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8) for i in range(9)) - 1.2; cv([(a[0], y, a[1]), (b[0], y, b[1])], [w, w * 0.7], 'rs_l', 5)
    for k in range(6):
        linha, col = divmod(k, 3); x0 = -166 + col * 30; z0 = 152 - linha * 25
        for j in range(4 if k < 5 else 2):
            risco((x0 + j * 5.4, z0 + (j % 2) * 1.6), (x0 + 1 + j * 5.4, z0 + 16), 1.3)
        if k < 5:
            risco((x0 - 3.5, z0 + 2), (x0 + 20, z0 + 14), 1.3)
    # a picareta que ficou cravada, com um pano
    x, z = -30, 104; y = frente(x, z); p = Vector((x, y - 11, z + 2)); q = p + Vector((42, -30, -52)); cv([p + (p - q) * 0.12, p, q], [2.6, 2.5, 2.9], 'pau', 9)
    cv(*suave([p + Vector((-9, 20, 3)), p + Vector((-3, 6, 5)), p + Vector((3, -8, 3)), p + Vector((7, -20, -6))], [1.0, 3.2, 3.2, 0.9], 6), 'fer_c', 8); an(4, 1.6, tuple(p), 'fer', (r(40), r(40), 0))
    for k in range(3):
        an(3.4, 1.4, tuple(p + (q - p) * (0.72 + k * 0.05)), 'pau_e', (r(30), r(-38), 0))
    # o prego com a lamparina apagada de alguém
    x, z = 26, 122; y = frente(x, z); cv([(x, y + 4, z), (x, y - 9, z + 2)], [1.5, 1.3], 'fer_c', 6); an(6, 0.8, (x, y - 8, z - 4), 'fer_c', (r(90), 0, 0))
    tb(6, 6.6, 5, (x, y - 8, z - 26), 'fer', lados=16); tb(5, 5, 12, (x, y - 8, z - 17.6), 'fulig', lados=14); tb(6.6, 2.4, 5, (x, y - 8, z - 10), 'fer', lados=16)
    for k in range(4):
        a = r(45 + k * 90); cv([(x + math.cos(a) * 6, y - 8 + math.sin(a) * 6, z - 24), (x + math.cos(a) * 6, y - 8 + math.sin(a) * 6, z - 12)], [0.7, 0.7], 'fer_c', 5)
    # o que caiu no pé
    monte(-58, -50, 82, 19, 17, 'rs', 5); monte(-86, -56, 38, 13, 9, 'rs_c', 2); monte(96, -52, 60, 15, 12, 'rs_c', 7)
    for k in range(95):
        x = rnd.choice((-58, -58, 98, 10)) + rnd.gauss(0, 44); x = max(-188, min(196, x)); q = rnd.uniform(3, 13) * (0.7 if k % 3 else 1); y = -49 - rnd.uniform(0, 20)
        cristal((x, y, q * 0.36 + max(0, 12 * (1 - abs(x + 58) / 70)) * (y > -58)), q, rnd, ('rs', 'rs_c', 'rs_b') if k % 4 else ('rs_e', 'rs', 'pedra_mc'), 14)


# ---------- a mina: escada, escora e vagonete ----------
def prancha(a, b, larg, esp, m, vira=0.0):
    """Tábua ou viga reta de a até b, de qualquer jeito no espaço."""
    a, b = Vector(a), Vector(b); d = b - a; q = d.to_track_quat('Z', 'Y').to_euler()
    with grupo(tuple((a + b) / 2), tuple(q)):
        cx((larg, esp, d.length), (0, 0, 0), m, min(larg, esp) * 0.14, (0, 0, vira), 0.5)


def nos(a, b, n, rnd, y=0.0):      # veios e rachas de uma viga, na face da frente
    a, b = Vector(a), Vector(b)
    for k in range(n):
        t = rnd.uniform(0.03, 0.8); u = t + rnd.uniform(0.06, 0.17); o = rnd.uniform(-5, 5); e = (b - a).normalized().cross(Vector((0, 1, 0))) * o
        cv([a.lerp(b, t) + e + Vector((0, y, 0)), a.lerp(b, (t + u) / 2) + e * 1.1 + Vector((0, y, 0)), a.lerp(b, min(0.98, u)) + e + Vector((0, y, 0))], [0.2, 0.6, 0.2], 'pau_e', 4)


def escada(x, p, q, larg, rnd, quebra=()):
    """Escada de mão entre p e q (y, z): montantes de tronco, degraus amarrados, um ou outro trocado."""
    p, q = Vector((x, *p)), Vector((x, *q)); L = (q - p).length; n = int(L / 19); la = Vector((larg / 2, 0, 0))
    for s in (-1, 1):
        cv([p + la * s, p.lerp(q, 0.35) + la * s * 1.03, p.lerp(q, 0.7) + la * s * 0.97, q + la * s], [4.4, 4.2, 4.0, 3.7], 'pau', 10)
        for k in range(5):
            t = rnd.uniform(0.05, 0.85); a = p.lerp(q, t) + la * s + Vector((rnd.uniform(-2, 2), -4.1, 0)); cv([a, a + (q - p) * 0.07], [0.7, 0.2], 'pau_e', 4)
    for k in range(1, n):
        c = p.lerp(q, k / n) + Vector((0, -2.6, 0)); m = ('pau_c', 'pau', 'pau_c')[k % 3]
        if k in quebra:
            cv([c - la * 1.15, c - la * 0.3 + Vector((0, -2, -5))], [2.9, 1.2], m, 8); cv([c + la * 1.15, c + la * 0.62 + Vector((0, 0, -2))], [2.9, 1.0], m, 8)
        else:
            cv([c - la * 1.16 + Vector((0, 0, rnd.uniform(-1.4, 1.4))), c + la * 1.16], [3.0, 3.0], m, 9)
        for s in (-1, 1):
            for j in (-1, 1):
                a = c + la * s; cv([a + Vector((-5, -3.4, 4 * j)), a + Vector((0, -5, 0)), a + Vector((5, -3.4, -4 * j))], [0.95] * 3, 'corda', 5)


def cubinhos(pts, rnd, q0=3, q1=8):
    for x, y, z, n in pts:
        for _ in range(n):
            q = rnd.uniform(q0, q1); cristal((x + rnd.gauss(0, 8), y + rnd.gauss(0, 4), max(q * 0.4, z + rnd.gauss(0, 2))), q, rnd, ('rs_c', 'rs_b', 'rs'), 16)


@peca('escada_mina')
def escada_mina():
    """A descida: boca quadrada de vigas no chão, o poço forrado de tábua sumindo no escuro e a escada saindo dele, com o sarilho de corda."""
    rnd = random.Random(831); a, b = 62, 50; fundo = -b * 1.1547
    zs = [0, 0.2, 0.42, 0.62, 0.8, 1.0]      # só a parede do fundo aparece; ela escurece até o preto e enche a boca
    for i in range(5):
        cx((a * 2, 2, (zs[i + 1] - zs[i]) * -fundo * 1.0), (0, b, fundo * (zs[i] + zs[i + 1]) / 2), ('fundo1', 'fundo2', 'fundo2', 'fundo3', 'escuro')[i], 0.05)
    for i in range(9):
        cx((1.2, 1, 26 + 8 * (i % 3)), (-a + 14 * i + 5, b - 1.6, -14), 'fundo3', 0.1)
    for s in (-1, 1):      # a moldura
        cx((16, b * 2 + 34, 13), (s * (a + 8), 0, 6), 'pau_m', 1.6, dobra=0.7); nos((s * (a + 8), -b - 16, 13), (s * (a + 8), b + 16, 13), 5, rnd)
        cx((a * 2 + 54, 16, 14), (rnd.uniform(-3, 3), s * (b + 8), 9), 'pau_m', 1.8, (0, 0, r(s * 0.8)), 0.8)
        for x in (-a - 8, a + 8):
            cx((10, 3, 8), (x, s * (b + 8) - 9, 11), 'fer_m', 0.6); bl(1.5, (x, s * (b + 8) - 11, 11), 'fer_c', seg=6)
    nos((-a - 20, -b - 16.4, 9), (a + 20, -b - 16.4, 9), 7, rnd)
    escada(-16, (b - 12, fundo * 0.96), (b - 2, 138), 44, rnd, (5,))
    # o sarilho: dois pés, o rolo e a corda que desce
    for s in (-1, 1):
        for k in (-1, 1):
            prancha((s * 82, k * 26 + 4, 0), (s * 76, 4, 128), 8, 7, 'pau_m')
        cx((9, 40, 6), (s * 80, 4, 46), 'pau', 1, dobra=0.4); an(7, 2, (s * 77, 3, 122), 'fer_m', (0, r(90), 0))
    cv([(-88, 3, 122), (92, 3, 122)], [3, 3], 'fer', 10); tb(9, 9, 78, (30, 3, 122), 'pau', (0, r(90), 0), 18)
    for k in range(11):
        an(10.2 + (k % 2) * 0.7, 1.7, (14 + k * 3.4, 3, 122), ('corda', 'corda', 'pau_c')[k % 3], (0, r(90), r(3)))
    cv([(92, 3, 122), (98, 3, 122), (100, -14, 108), (112, -14, 108)], [2.6, 2.6, 2.4, 3], 'fer_c', 8)
    cv([(34, -8, 120), (34, -9, 60), (33, -8, 20)], [1.5] * 3, 'corda', 6); cv(*suave([(33, -8, 20), (31, -8, 8), (36, -8, 2), (38, -8, 12), (33, -8, 17)], [1.9, 1.9, 1.7, 1.2, 0.8], 5), 'fer_c', 7)      # corda com gancho, sem balde
    # o que ficou: capacete de couro, lamparina caída, sal, corda azul amarrada na escada (a mesma cor do farol)
    with grupo((-88, -66, 0), (r(12), r(-8), 0)):
        bl(12, (0, 0, 2), 'pau_e', (1, 1.1, 0.85), 20); an(12.6, 1.6, (0, 0, 2), 'pau_e'); tb(3.6, 3, 4, (0, -11, 7), 'lt_e', (r(70), 0, 0), 12)
    with grupo((86, -68, 6), (r(90), 0, r(35))):
        tb(6, 6.6, 5, (0, 0, -8), 'fer', lados=16); tb(5, 5, 12, (0, 0, 0), 'fulig', lados=14); tb(6.6, 2.4, 5, (0, 0, 8), 'fer', lados=16); an(5, 0.8, (0, 0, 14), 'fer_c', (r(90), 0, 0))
    cubinhos(((-70, -72, 2, 5), (50, -74, 2, 7), (-92, -20, 2, 4), (94, -20, 2, 4), (0, -72, 2, 5)), rnd)


@peca('escada_sobe')
def escada_sobe():
    """A mesma escada vista de baixo: sobe até o buraco escuro no teto da galeria."""
    rnd = random.Random(837)
    escada(0, (-14, 0), (26, 262), 48, rnd, (8,))
    n = 26      # o buraco do teto: rocha em volta, escuro no meio, a ponta da escada some nele
    malha([(0, 20, 262)] + [(math.cos(k / n * 6.283) * 47, 20, 262 + math.sin(k / n * 6.283) * 21) for k in range(n)], [(0, 1 + k, 1 + (k + 1) % n) for k in range(n)], 'escuro')
    malha([(-34, 8, 244), (34, 8, 244), (30, 8, 272), (-30, 8, 272)], [(0, 1, 2, 3)], 'escuro')
    for k in range(17):
        a = k / 17 * 6.283; q = rnd.uniform(17, 28); cx((q * 1.3, q, q), (math.cos(a) * 57, 10 + 8 * math.sin(a), 262 + math.sin(a) * 29), 'pedra_mm', q * 0.1, (r(rnd.uniform(-25, 25)), r(rnd.uniform(-25, 25)), r(rnd.uniform(-30, 30))), 1.0)
    for s in (-1, 1):
        prancha((s * 44, 0, 236), (s * 40, 0, 262), 7, 8, 'pau_m')
    prancha((-56, -4, 238), (56, -4, 236), 10, 11, 'pau_m'); nos((-54, -10, 238), (54, -10, 236), 6, rnd)
    for x, h in ((-30, 34), (36, 22)):      # pontas de corda e o pano azul que marca o caminho de volta
        cv(*suave([(x, -10, 236), (x + 2, -11, 236 - h * 0.5), (x - 1, -10, 236 - h)], [1.2] * 3, 4), 'corda', 5)
    for s, h in ((0, 24), (1, 17)):
        cv(*suave([(25, -13, 97), (28 + s * 6, -15, 92 - h * 0.4), (25 + s * 8, -14, 96 - h)], [2.2, 2.6, 1.8], 5), 'azo', 6)
    for k in range(3):
        an(5, 1.2, (24, -4, 95 + k * 2.4), 'azo')
    for s in (-1, 1):
        cx((15, 13, 9), (s * 27, -18, 4.5), 'pedra_mm', 1.2, (0, 0, r(20 * s)), 1)
    monte(4, -26, 40, 11, 7, 'rs', 4); cubinhos(((-26, -30, 3, 7), (30, -30, 3, 8), (2, -30, 6, 6)), rnd)


@peca('escora')
def escora():
    """O que segura o teto: dois troncos e a viga, com cunhas, tábuas de forro e a pedra pesando em cima. Um pé rachou e foi amarrado."""
    rnd = random.Random(841); H = 178
    for s, tom in ((-1, 3), (1, -5)):
        p, q = Vector((s * 112, 0, 0)), Vector((s * 104 + (s > 0) * 3, 0, H)); m = p.lerp(q, 0.52) + Vector((tom, 0, 0))
        cv(*suave([p, p.lerp(q, 0.25) + Vector((tom * 0.4, 0, 0)), m, q], [14, 13, 12.6, 12], 6), 'pau_m', 18)
        for k in range(17):      # casca e rachas
            z = rnd.uniform(8, H - 34); a = r(rnd.uniform(-70, 70)); c = p.lerp(q, z / H) + Vector((tom * math.sin(z / H * 3.14), 0, 0)); d = rnd.uniform(12, 32)
            cv([c + Vector((math.sin(a) * 13, -math.cos(a) * 13, 0)), c + Vector((math.sin(a) * 13.6 + 0.6, -math.cos(a) * 13.4, d / 2)), c + Vector((math.sin(a) * 12.6, -math.cos(a) * 12.6, d))], [0.3, 1.1, 0.2], ('pau_e', 'pau_c', 'pau_e')[k % 3], 5)
        cx((42, 32, 9), (s * 112, 0, 4.5), 'pau_e', 1.2, (0, 0, r(5 * s)), 0.7)
        for k, (w, z) in enumerate(((34, 5), (26, 5))):      # cunhas entre o tronco e a viga
            cx((w, 24, z), (s * 105, 0, H + 1.5 + k * 4.6), ('pau_c', 'pau')[k], 0.7, (0, r(3 * (-1) ** k), 0), 0.4)
    # o lado que rachou: a fenda, a lasca aberta e três voltas de arame e corda
    cv([(110, -13.6, 60), (106, -14.4, 84), (112, -14.4, 104), (107, -13.4, 128)], [0.4, 2.2, 2.4, 0.4], 'escuro', 5); prancha((99, -11, 70), (90, -15, 116), 5, 3, 'pau_c')
    for z in (66, 71, 76, 112, 117, 122):
        an(14.4, 1.5, (105 + z * 0.01, 0, z), 'corda' if z < 100 else 'fer_c', (r(5), r(4), 0))
    # mão-francesa
    prancha((-100, -4, 128), (-62, -4, H + 6), 10, 10, 'pau_m'); prancha((101, -4, 136), (68, -4, H + 6), 10, 10, 'pau_m')
    # a viga: quadrada, vergada no meio
    n = 14; vs = []
    for i in range(n + 1):
        x = -140 + i * 20; z = H + 20 - 7 * (1 - (x / 140) ** 2); vs += [(x, -14, z - 11), (x, 14, z - 11), (x, 14, z + 11), (x, -14, z + 11)]
    malha(vs, [(i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k) for i in range(n) for k in range(4)] + [(0, 1, 2, 3), (n * 4 + 3, n * 4 + 2, n * 4 + 1, n * 4)], 'pau_m', liso=False)
    for k in range(20):
        x = rnd.uniform(-134, 100); d = rnd.uniform(14, 40); z = H + 20 - 7 * (1 - (x / 140) ** 2) + rnd.uniform(-8, 8); cv([(x, -14.2, z), (x + d / 2, -14.4, z - 0.5), (x + d, -14.2, z + 0.4)], [0.2, 0.8, 0.2], 'pau_e' if k % 3 else 'pau_c', 4)
    for x in (-104, 104):
        cx((9, 31, 26), (x, 0, H + 19), 'fer_m', 0.8); bl(1.8, (x, -16.4, H + 26), 'fer_c', seg=8); bl(1.8, (x, -16.4, H + 12), 'fer_c', seg=8)
    # o forro e a rocha que ele segura
    for k in range(11):
        x = -138 + k * 27 + rnd.uniform(-3, 3); cx((23, 40, 5), (x, rnd.uniform(-5, 5), H + 33 - 5 * (1 - (x / 140) ** 2)), ('pau', 'pau_c', 'pau_e')[k % 3], 0.7, (r(rnd.uniform(-3, 3)), r(rnd.uniform(-3, 3)), r(rnd.uniform(-5, 5))), 0.5)
    for k in range(13):
        q = rnd.uniform(20, 34); cx((q * 1.35, q, q * 0.8), (-138 + k * 23, rnd.uniform(-4, 10), H + 44 + rnd.uniform(-3, 5) - 4 * (k % 2)), 'pedra_mm', q * 0.09, (r(rnd.uniform(-14, 14)), r(rnd.uniform(-18, 18)), r(rnd.uniform(-25, 25))), 1)
    cubinhos(((-40, -10, H + 42, 5), (60, -10, H + 43, 6)), rnd, 4, 9)
    # sinais de gente: o prego com o casaco, a marca das Correntes riscada por cima
    cv([(-108, -12, 134), (-109, -22, 137)], [1.4, 1.2], 'fer_c', 6)
    cv(*suave([(-109, -20, 135), (-112, -22, 118), (-110, -23, 92), (-113, -21, 74)], [2, 7.5, 9.5, 8], 6), 'manta', 14); cv(*suave([(-104, -20, 128), (-98, -23, 108), (-100, -23, 90)], [3, 4.6, 3.8], 5), 'manta', 10)
    for k in range(3):
        an(5.4, 1.4, (-13 + k * 9, -14.6, H + 14), 'ver_f', (r(90), 0, 0))
    cv([(-24, -16, H + 6), (16, -16, H + 23)], [1.2, 0.9], 'rs_l', 5); cv([(-22, -16, H + 22), (15, -16, H + 5)], [0.9, 1.2], 'rs_l', 5)
    for s in (-1, 1):
        monte(s * 116, -20, 30, 11, 8, 'rs_e', 3 + s); cubinhos(((s * 116, -28, 3, 8),), rnd)


@peca('vagonete_sal')
def vagonete_sal():
    """O vagonete largado cheio de sal rosa: chapa de ferro amassada, uma roda fora do trilho, pá e luva por cima."""
    rnd = random.Random(853)
    for y in (-30, 30):      # o trilho e os dormentes
        cx((262, 4, 6), (0, y, 9), 'fer_m', 0.6); cx((262, 8, 2), (0, y, 5.6), 'fer_e', 0.3); cx((262, 2.4, 1.4), (0, y - 0.6, 12.4), 'fer_c', 0.3)
    for k in range(6):
        cx((17, 92, 6), (-114 + k * 46 + rnd.uniform(-3, 3), 0, 2.6), 'pau_m', 1, (0, 0, r(rnd.uniform(-5, 5))), 0.6)
        for y in (-34, 34):
            bl(1.7, (-114 + k * 46, y - 3, 7), 'fer_c', seg=6)
    with grupo((4, 0, 1), (r(2.5), r(-3.5), r(3))):
        for y in (-31, 31):
            for x in (-46, 46):
                with grupo((x, y, 25), (r(90), 0, 0)):
                    tb(16, 16, 5, (0, 0, 0), 'fer', lados=28); tb(18.5, 18.5, 1.8, (0, 0, -3 if y < 0 else 3), 'fer_m', lados=28); an(12.6, 1.4, (0, 0, 3), 'fer_c'); tb(4.6, 4, 10, (0, 0, 3), 'fer_c', lados=14)
                    for j in range(5):
                        cx((21, 3, 2), (0, 0, 2.8), 'fer_e', 0.5, (0, 0, r(36 * j)))
        for x in (-46, 46):
            cv([(x, -36, 25), (x, 36, 25)], [3, 3], 'fer_e', 8)
        for y in (-24, 24):
            cx((150, 9, 10), (0, y, 38), 'fer_e', 1)
        for s in (-1, 1):
            cx((8, 56, 11), (s * 74, 0, 38), 'fer_m', 1); an(5.4, 1.8, (s * 82, 0, 38), 'fer_c', (r(90), 0, 0)); an(5, 1.6, (s * 89, 0, 36), 'fer_c')
        # a caçamba: mais larga em cima, com a chapa da frente amassada
        def cac(u, t, s, k=0.0):
            hx, hy = 56 + 22 * t, 26 + 17 * t; amassa = 5 * math.exp(-((u - 0.35) / 0.2) ** 2 - ((t - 0.6) / 0.3) ** 2) if s == 0 else 0; z = 44 + 62 * t
            return {0: ((u * 2 - 1) * hx, -hy + amassa - k, z), 1: ((u * 2 - 1) * hx, hy + k, z), 2: (-hx - k, (u * 2 - 1) * hy, z), 3: (hx + k, (u * 2 - 1) * hy, z)}[s]
        for s in range(4):
            m = 26 if s < 2 else 12; malha([cac(i / m, j / 14, s) for i in range(m + 1) for j in range(15)], [(i * 15 + j, i * 15 + 15 + j, i * 15 + 16 + j, i * 15 + 1 + j) for i in range(m) for j in range(14)], 'fer_m')
            cv([cac(i / 10, 1, s, 0.5) for i in range(11)], [3] * 11, 'fer_c', 8); cv([cac(i / 10, 0.02, s, 0.5) for i in range(11)], [2.2] * 11, 'fer_e', 7)
            for u in ((0.03, 0.34, 0.66, 0.97) if s < 2 else (0.03, 0.5, 0.97)):      # cintas com rebites
                cv([cac(u, j / 8, s, 1) for j in range(9)], [2.5] * 9, 'fer', 6)
                for j in range(1, 6):
                    bl(1.5, cac(u, j / 6, s, 3.2), 'fer_c', seg=6)
        cx((112, 52, 3), (0, 0, 44), 'fer_e', 0.4)
        for k in range(3):      # a marca das Correntes, meio apagada
            p = cac(0.41 + k * 0.085, 0.5, 0, 3.4); an(7, 1.8, p, 'ver_f', (r(106), 0, 0), (1.15, 1, 0.8))
        # a carga
        cx((146, 74, 8), (0, 0, 98), 'rs_e', 1)
        for k in range(150):
            x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1); h = 104 + 22 * max(0, 1 - (x * x + y * y * 0.8)) ** 0.7 - 9 * (rnd.random() if k % 3 else 0); q = rnd.uniform(9, 21) * (1.15 if k % 5 == 0 else 0.85)
            cristal((x * 66, y * 33, h - q * 0.35), q, rnd, ('rs', 'rs_c', 'rs_b') if k % 4 else ('rs_e', 'rs', 'rs_o'), 30)
        prancha((30, -22, 112), (92, -30, 158), 5, 5, 'pau'); prancha((92, -36, 158), (92, -24, 158), 5, 4, 'pau_e')      # a pá cravada
        with grupo((25, -21, 108), (0, r(-38), r(8))):
            cx((26, 21, 2), (-6, 0, 0), 'fer_c', 0.8, dobra=0.6)
        with grupo((-26, -36, 124), (r(38), r(12), r(20))):      # a luva
            bl(6, (0, 0, 0), 'azo', (1.35, 1.1, 0.6), 14)
            for j in range(4):
                cv([(5, -4 + j * 2.6, 0), (13 - abs(j - 1.4) * 1.6, -5 + j * 3.4, -0.6)], [2.2, 1.8], 'azo', 7)
            cv([(0, -5, 0), (4, -10, 0)], [2.1, 1.7], 'azo', 7); cx((7, 12, 7), (-9, 0, 0), 'papel', 1.6)
        cv([(-62, -44, 34), (-66, -48, 62), (-76, -48, 88)], [2.4, 2.2, 2.8], 'fer_c', 8); bl(3.8, (-77, -48, 91), 'marca_c', (1, 1, 1.4), 10)      # o freio
    cx((22, 12, 10), (66, -46, 5), 'pau_e', 1, (0, 0, r(12)), 0.6)      # o calço
    cubinhos(((-96, -50, 2, 8), (30, -56, 2, 11), (104, -48, 2, 6), (-30, -54, 2, 6)), rnd, 4, 11)


# ---------- o farol por dentro ----------
@peca('farol_dentro')
def farol_dentro():
    """A torre deitada, aberta na frente. O chão de agora era parede: os degraus saem de lado, a mesa pende de um piso que virou divisória.
    Chão livre: x -540..540, y (na imagem) de 100 acima do pé até 150 abaixo. Porta caída em x -400, na frente. A lamparina vai na chapa redonda, x 468."""
    rnd = random.Random(877); X0, X1 = -585, 585; ARC, YB, YF = 120.0, 215.0, -318.0; S1 = YB - YF; S2 = S1 + ARC * 1.5708; S3 = S2 + 112
    def perfil(s):      # (y, z, ny, nz): chão, curva e parede que fecha um pouco por cima
        if s <= S1:
            return YF + s, 5 * max(0, 1 - s / 90) ** 2, 0.0, 1.0
        if s <= S2:
            a = (s - S1) / ARC; return YB + math.sin(a) * ARC, ARC - math.cos(a) * ARC, -math.sin(a), math.cos(a)
        a = (s - S2) / 300; return YB + ARC - 300 * (1 - math.cos(a)), ARC + 300 * math.sin(a), -math.cos(a), -math.sin(a)
    torto = lambda y, z: 0.05 * y + 0.10 * z      # nada ali está no prumo
    def pt(x, s, k=0.0):
        y, z, a, b = perfil(s); return (x + torto(y, z), y + a * k, z + b * k)
    V3 = lambda x, y, k: Vector((x, y, k)); no = lambda *a, e=0.02, w=0.0: noise.noise(V3(a[0] * e, a[1] * e, w))
    VID = 398      # daqui em diante é a sala da luz: vidro e ferro
    JAN = [(-300, 238, 58, 46), (62, 160, 60, 48), (-452, S2 + 26, 44, 54), (-40, S2 + 20, 46, 56), (330, S2 + 22, 42, 54)]      # janelas: x, s, largura, altura
    porta = lambda x, s: abs(x + 400) < 56 and s < 26
    def cel(x, s):      # material e relevo de cada pontinho da casca
        for jx, js, jw, jh in JAN:
            if abs(x - jx) < jw / 2 and abs(s - js) < jh / 2:
                return ('sl_e' if s < S1 and no(x, s, e=0.06, w=9) > -0.12 else 'escuro'), -7.0
        chega = 1.0 * math.exp(-((x + 400) / 105) ** 2 - (s / 150) ** 2) + 0.8 * math.exp(-((x + 560) / 70) ** 2 - ((s - 330) / 150) ** 2) + 0.75 * math.exp(-((x - 560) / 55) ** 2 - ((s - 180) / 170) ** 2) + 0.55 * math.exp(-((x - 130) / 150) ** 2 - ((s - 560) / 34) ** 2)
        monta = chega + 0.35 * no(x, s, e=0.016, w=4) + 0.12 * no(x, s, e=0.07, w=5)
        if monta > 0.42 and s < S2:
            return ('sl' if no(x, s, e=0.03, w=6) > -0.16 else 'sl_e'), 2.0 + 17 * (monta - 0.42)
        if x > VID:
            i, j = int((x - VID) // 47), int(s // 62); q = noise.cell(V3(i + 0.5, j + 0.5, 3.5))
            if q < 0.17:
                return ('sl_e' if s < S1 else 'escuro'), -4.0
            f = ((x - VID) % 47 + (s % 62) * 0.8) % 60; return ('vd_c' if f < 5 or 9 < f < 12 else 'vd_e' if q > 0.62 else 'vd'), -1.0
        c = int(x // 12.5); j = (s + (c % 2) * 15) % 30; i = int((s + (c % 2) * 15) // 30); massa = no(x, s, e=0.009, w=1) + 0.26 * no(x, s, e=0.035, w=2) + 0.10 * no(x, s, e=0.12, w=3) + (0.16 if s > S1 + 40 else -0.10); em = s > S1 + 40 + 9 * no(x, s, e=0.05, w=8)
        gasto = 0.30 * math.exp(-((s - 260) / 120) ** 2)      # por onde se anda, o reboco foi embora
        if massa - gasto > -0.06:
            t = no(x, s, e=0.03, w=7); return (('cal_c' if t > 0.34 else 'cal' if t > -0.3 else 'cal_e') if em else ('cc1' if t > -0.1 else 'cc2' if t > -0.42 else 'cc3')), 1.7
        if x % 12.5 < 1.7 or j < 1.8:
            return ('junta' if em else 'jj'), -0.9
        q = noise.cell(V3(c + 0.5, i + 0.5, 1.5)); return (('tij_e' if q < 0.3 else 'tij' if q < 0.85 else 'tij_c') if em else ('tt2' if q < 0.35 else 'tt1' if q < 0.85 else 'tt3')), 0.6 * q
    PX, PS = 1.7, 1.9; nx, ns = int((X1 - X0) / PX), int(S3 / PS); vs, fc, mt = [], [], []; IDX = {}
    beira = lambda s: (X0 + 20 * no(s, 0, e=0.03, w=2) + 11 * noise.cell(V3(s / 27, 0.5, 0.5)) + 20 * abs(s / S3 - 0.5), X1 - 26 * (2 * abs(s / S3 - 0.45)) ** 2)
    topo = lambda x: S3 - 7 + 6 * noise.cell(V3(x / 23, 0.5, 4.5)) - (26 if x > VID else 0) * 0
    for i in range(nx + 1):
        x = X0 + i * PX
        for j in range(ns + 1):
            s = j * PS; m, k = cel(x, s); a, b = beira(s); IDX[i, j] = len(vs) if a - 2 < x < b + 2 and s < topo(x) else None
            if IDX[i, j] is not None:
                vs.append(pt(x, s, k)); mt.append(m)
    FM = []
    for i in range(nx):
        for j in range(ns):
            q = (IDX[i, j], IDX[i + 1, j], IDX[i + 1, j + 1], IDX[i, j + 1])
            if None not in q:
                fc.append(q); FM.append(mt[q[0]])
    malha(vs, fc, FM)
    arc = lambda x, s0, s1, k=0.0, n=46: [pt(x, s0 + (s1 - s0) * i / n, k) for i in range(n + 1)]
    # a grossura da parede cortada, na frente e em cima
    for k in range(int((X1 - X0) / 25)):
        x = X0 + 14 + k * 25
        if x < VID - 6 and not abs(x + 400) < 66:
            h = rnd.uniform(9, 17); y, z = perfil(0)[:2]; cx((23.6, 22, h), (x + torto(y, z), y - 8, z + h / 2 - 4), ('tij', 'tij_e', 'tij_c', 'cal')[rnd.choice((0, 0, 1, 1, 2, 3))], 1.3, (0, 0, r(rnd.uniform(-2, 2))), 0.6)
        if x < VID - 6:
            y, z = perfil(topo(x))[:2]; h = rnd.uniform(9, 20); cx((23.6, 20, h), (x + torto(y, z), y + 7, z + h / 2 - 5), ('tij', 'tij_e', 'tij_c', 'cal_e')[rnd.choice((0, 0, 1, 1, 2, 3))], 1.3, (0, r(rnd.uniform(-2, 2)), 0), 0.6)
    # aros de ferro que seguravam a torre
    for x in (-505, -345, -185, 215, VID):
        g = 5.4 if x == VID else 3.0; a = arc(x, 4, S3 - 5, g * 0.5); cv(a, [g] * len(a), 'fer_m', 8)
        for i in range(2, 46, 3):
            bl(1.7, tuple(Vector(a[i]) + Vector((0, -1.4, g * 0.9))), 'fer_c', seg=6)
    # as janelas: moldura de pedra; as do chão, com grade; as da parede, pregadas por dentro
    for q, (jx, js, jw, jh) in enumerate(JAN):
        for a, b in (((jx - jw / 2, js - jh / 2), (jx + jw / 2, js - jh / 2)), ((jx - jw / 2, js + jh / 2), (jx + jw / 2, js + jh / 2)), ((jx - jw / 2, js - jh / 2), (jx - jw / 2, js + jh / 2)), ((jx + jw / 2, js - jh / 2), (jx + jw / 2, js + jh / 2))):
            cv([pt(a[0] + (b[0] - a[0]) * i / 6, a[1] + (b[1] - a[1]) * i / 6, 1.8) for i in range(7)], [4.4] * 7, 'cal_c' if q % 2 else 'cal_e', 5)
        if js < S1:
            for k in (0.33, 0.67):
                cv([pt(jx - jw / 2 + jw * k, js - jh / 2 + i * jh / 4, 2) for i in range(5)], [1.6] * 5, 'fer_m', 6)
            cv([pt(jx - jw / 2 + jw * i / 4, js, 2.6) for i in range(5)], [1.6] * 5, 'fer_m', 6)
        else:
            for k in range(3):
                u = js - jh / 2 + jh * (k + 0.5) / 3; prancha(pt(jx - jw / 2 - 11, u + rnd.uniform(-5, 5), 5), pt(jx + jw / 2 + 11, u + rnd.uniform(-5, 5), 5), 11, 2.6, ('pau', 'pau_c', 'pau_e')[k], r(0))
    # a escada em caracol, deitada: na parede os degraus inteiros, de lado; no chão só os tocos
    def degraus(x0, n, ini=0):
        for k in range(ini, n):
            x, s = x0 + k * 11.5, S3 - 20 - k * 27; y, z, a, b = perfil(s)
            if any(abs(x - jx) < jw / 2 + 9 and abs(s - js) < jh / 2 + 12 for jx, js, jw, jh in JAN):
                continue
            h = (50 if s > S1 + 70 else 24 if s > S1 else rnd.choice((4, 6, 9, 3))) * rnd.uniform(0.9, 1.05); ang = math.atan2(a, b)      # a normal, no plano y-z
            with grupo(pt(x, s), (-ang, 0, 0)):
                cx((13 if h > 20 else 9, 25, h), (0, 0, h / 2 - 1), ('cal', 'cal_e', 'cal_c')[k % 3], 1.3, (0, r(rnd.uniform(-3, 3)), 0), 0.6)
                if h > 40:
                    cx((14, 26, 3), (0, 0, h - 1.4), 'cal_e', 0.6); cx((8.6, 9, 3), (0, 3, h * 0.55), 'cal_e', 0.8)
    degraus(-470, 31); degraus(-60, 31); degraus(262, 11)
    for x0 in (-470, -60):      # o corrimão de corda, caído
        P1 = [pt(x0 + k * 11.5, S3 - 20 - k * 27, 52 - 7 * math.sin(k * 1.57 / 2) ** 2) for k in range(9)]; P1.append(tuple(Vector(P1[-1]) + Vector((10, -40, -46)))); cv(*suave(P1, [1.7] * len(P1), 4), 'corda', 6)
    # os pisos de tábua viraram divisória: sobra uma beirada em cima e outra na frente
    for x, lado in ((-182, 1), (218, -1)):
        for k in range(9):
            s = S1 - 62 + k * 38; y, z, a, b = perfil(s); ang = math.atan2(a, b); h = rnd.uniform(30, 62) * (1.25 if k > 4 else 0.9)
            with grupo(pt(x, s), (-ang, 0, 0)):
                cx((9, 35, h), (4 * lado, 0, h / 2 - 1), ('pau', 'pau_c', 'pau_e')[k % 3], 1.0, (0, r(rnd.uniform(-2, 2)), 0), 0.7); cx((13, 9, h * 0.8), (-6 * lado, 6, h * 0.4), 'pau_e', 1.0)
        for k in range(3):
            y, z = perfil(6 + k * 30)[:2]; h = rnd.uniform(8, 17); cx((9, 28, h), (x + torto(y, z) + 4, y, z + h / 2), ('pau', 'pau_e', 'pau_c')[k], 1.0, (0, 0, 0), 0.6)
    # a mesa e a cadeira, ainda pregadas no piso que ficou de pé
    y0 = 262
    with grupo((-162, y0, 132), (0, r(6), 0)):
        for z in (-24, 24):
            for y in (-13, 13):
                cx((44, 4.6, 4.6), (22, y, z), 'pau_e', 0.7)
        cx((6, 38, 62), (46, 0, 0), 'pau_c', 1.0); cx((8, 34, 54), (41, 0, 0), 'pau', 1.0); cx((3, 3.4, 48), (18, -13, 0), 'pau', 0.5)
        cx((2, 16, 12), (50.4, -5, 12), 'carta', 0.3); tb(3.4, 3, 6, (52, -12, -12), 'lt_e', (0, r(90), 0), 14)      # o papel e a caneca que alguém pregou por graça
    with grupo((-162, y0 - 8, 64), (0, r(3), 0)):
        for z in (-10, 10):
            for y in (-9, 9):
                cx((25, 3.6, 3.6), (12, y, z), 'pau_e', 0.6)
        cx((4, 24, 26), (26, 0, 0), 'pau', 0.8)
        for y in (-9, 9):
            cx((28, 3.4, 3.4), (40, y, 12), 'pau_e', 0.6)
        for k in range(3):
            cx((5, 21, 2.4), (34 + k * 8, 0, 12), 'pau_c', 0.5)
    # a porta caída: a folha virou rampa
    with grupo((-398, -296, 17), (r(-3), r(2), r(7))):
        for k in range(6):
            cx((15.6, 92 - 5 * (k % 3), 4), (-42 + k * 16.6, 30, 1), ('pau', 'pau_c', 'pau', 'pau_e')[k % 4], 0.8, (0, 0, r(rnd.uniform(-1, 1))), 0.5)
        for y in (4, 58):
            cx((100, 7, 2), (0, y, 4), 'fer_m', 0.5)
            for k in range(6):
                bl(1.6, (-42 + k * 16.6, y, 5.6), 'fer_c', seg=6)
        an(6, 1.3, (30, 32, 4.4), 'fer_c')
    for s in (-1, 1):
        for k in range(3):
            cx((17, 24, 13), (-416 + s * 66 + rnd.uniform(-2, 2), -323, 8 + k * 12), ('cal', 'cal_e', 'cal_c')[k], 1.6, (0, 0, r(rnd.uniform(-4, 4))), 0.7)
    # o caminho de tábuas que alguém fez, até a luz
    for k in range(24):
        x = -330 + k * 28; y = -92 + 26 * math.sin(k * 0.36)
        if k not in (7, 15, 20) and not any(js < S1 and abs(x - jx) < jw / 2 + 16 and abs(y - YF - js) < jh / 2 + 34 for jx, js, jw, jh in JAN):
            cx((22, rnd.uniform(52, 66), 3.4), (x, y, 3.6), ('pau', 'pau_c', 'pau', 'pau_e')[(k * 7) % 4], 0.8, (0, r(rnd.uniform(-1.5, 1.5)), r(rnd.uniform(-7, 7))), 0.6)
            for d in (-20, 20):
                bl(1.1, (x, y + d, 5.8), 'fer_c', seg=6)
    # a sala da luz: montantes, o parapeito do balcão, a chapa redonda onde vai a lamparina
    for k in range(1, 5):
        a = arc(VID + k * 47 - (4 if k == 4 else 0), 4 + 7 * k * (k > 3), S3 - 5 - 9 * k * (k > 3), 1.5); cv(a, [2.7] * len(a), 'fer_m', 7)
    for j in range(int(S3 // 62) + 1):
        a = [pt(VID + i * 18, max(3, j * 62), 1.5) for i in range(11)]; cv(a, [2.2] * 11, 'fer', 6)
    tb(66, 67, 3.4, (468, -40, 2.6), 'fer_e', lados=48); an(65, 2, (468, -40, 4.4), 'fer_c'); an(47, 1.2, (468, -40, 4.6), 'ferr'); tb(9, 9, 1.4, (468, -40, 4.6), 'escuro', lados=20)
    for k in range(12):
        a = r(k * 30); bl(2.2, (468 + math.cos(a) * 57, -40 + math.sin(a) * 57, 5), 'fer_c', (1, 1, 0.7), 8)
    a = [(572 + torto(*perfil(30 + i * 24)[:2]), perfil(30 + i * 24)[0], perfil(30 + i * 24)[1] + 7) for i in range(27)]; cv(a, [3.4] * 27, 'ver_f', 8)
    # onde alguém dormiu: colchão, manta, caixote com livros, chaleira, a carta na parede
    with grupo((60, 150, 0), (0, 0, r(3))):
        cx((118, 62, 12), (0, 0, 8), 'colchao', 4.5, dobra=2); cx((30, 46, 9), (-41, 2, 17), 'cal_c', 4, dobra=1.5); cx((62, 66, 6), (26, -1, 14), 'manta', 2.6, (0, r(1), 0), 1.6); cx((9, 67, 7), (-4, -1, 15.4), 'azo', 2.4, dobra=1)
        for k in range(8):
            cx((1.4, 0.8, 9), (-52 + k * 15, -31.4, 8), 'colchao_e', 0.2)
    with grupo((150, 176, 0), (0, 0, r(-6))):
        cx((52, 40, 34), (0, 0, 17), 'pau_e', 1.2)
        for k in range(4):
            cx((55, 3, 7), (0, -20.6, 5 + k * 8.4), ('pau', 'pau_c')[k % 2], 0.6, (0, r(rnd.uniform(-1, 1)), 0), 0.4)
        for k, (m, h) in enumerate((('ver_f', 5), ('azo', 4), ('vd_e', 6), ('lt_e', 4))):
            z = 35 + sum((5, 4, 6, 4)[:k]) + h / 2; cx((24 - k, 17, h), (-10, -2, z), m, 0.7, (0, 0, r(9 * (-1) ** k))); cx((22 - k, 1, h * 0.6), (-10, -10.6, z), 'papel', 0.2, (0, 0, r(9 * (-1) ** k)))
        tb(7, 6, 11, (15, -4, 40), 'lt_e', lados=18); bl(6, (15, -4, 45), 'lt', (1, 1, 0.5), 14); cv([(21, -6, 38), (28, -8, 45)], [1.8, 1], 'lt', 7); cv(*suave([(9, -4, 47), (15, -4, 56), (21, -4, 47)], [1] * 3, 5), 'fer_c', 6)
    c = pt(128, S2 + 34, 3)      # a carta dos caminhos: riscos e um ponto para cada farol que havia
    with grupo(c, (r(3), r(5), 0)):
        cx((74, 1.4, 52), (0, 0, 0), 'carta', 0.6, dobra=0.5)
        cv([(-30, -1.6, -14), (-12, -1.6, 2), (8, -1.6, -5), (28, -1.6, 13)], [0.9] * 4, 'ver_f', 5); cv([(-26, -1.6, 17), (-4, -1.6, 12), (10, -1.6, -5), (15, -1.6, -20)], [0.7] * 4, 'pau_e', 5)
        for x, z in ((-30, -14), (8, -5), (28, 13), (-26, 17)):
            bl(2, (x, -1.8, z), 'ver_f', (1, 0.5, 1), 8)
        for x in (-34, 34):
            bl(1.6, (x, -2, 23), 'lt_c', seg=8)
    # latas de óleo, corda azul enrolada, corrente e o balde pendurados a prumo
    for x, y, h, m in ((300, 168, 30, 'ver_f'), (326, 178, 34, 'fer'), (314, 142, 24, 'lt_e')):
        tb(12, 12, h, (x, y, h / 2), m, lados=22); an(12, 1, (x, y, h - 1), 'fer_c'); an(12, 1, (x, y, 2), 'fer_c'); tb(3, 3, 4, (x + 5, y, h + 1), 'fer_c', lados=10)
    for k in range(5):
        an(17 - k * 0.5, 2.3, (-252 + k % 2, 170, 2.6 + k * 3.4), 'azo' if k != 2 else 'corda')
    for x, z1, z2 in ((-262, 226, 128), (190, 226, 150)):
        corrente((x, 262, z1), (x, 262, z2), 0, 'fer_c', 1.1, 4.6)
    tb(11, 9, 18, (-262, 262, 114), 'fer', (r(180), 0, 0), 20); an(11, 1.2, (-262, 262, 123), 'fer_c'); cv([(190, 262, 150), (190, 262, 142), (196, 258, 137), (199, 256, 143)], [2, 2, 1.7, 0.8], 'fer_c', 7)
    # o que desabou no fundo da torre e pelo chão
    for k in range(70):
        lado = k % 3; x = (-560 + abs(rnd.gauss(0, 34)), rnd.uniform(-540, 380), -540 + abs(rnd.gauss(0, 60)))[lado]; y = (rnd.uniform(-240, 260), rnd.choice((rnd.uniform(195, 240), rnd.uniform(-300, -262))), rnd.uniform(60, 250))[lado]; q = rnd.uniform(5, 10) * (1.5 if lado == 0 else 1)
        if abs(x + 400) < 80 and y < -180:
            continue
        cx((q * 2.1, q * 1.25, q), (x, y, q * 0.45 + (5 if lado == 0 else 1) + max(0, y - 205) * 0.12), ('tij', 'tij_e', 'cal', 'tij_c', 'cal_e')[k % 5], 1.1, (r(rnd.uniform(-20, 20)), r(rnd.uniform(-20, 20)), rnd.random() * 3), 0.7)


if __name__ == '__main__':
    P.main()
