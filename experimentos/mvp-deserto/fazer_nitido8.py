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
for _nome, _q in {'lamparina_farol': (240, 320, 120, 262, 0), 'lamparina_acesa': (240, 320, 120, 262, 0), 'parede_rosa': (500, 330, 250, 270, 0)}.items():
    C.PECAS[_nome] = (None, *_q, 1)
fs.COR.update({'rs': '#c8787c', 'rs_e': '#a05664', 'rs_f': '#6c3448', 'rs_c': '#e2a09a', 'rs_b': '#f6d2c2', 'rs_l': '#fff0e4', 'rs_o': '#d88c74', 'veu': '#8a4658', 'pedra_m': '#54464e', 'pedra_me': '#3a3038', 'pedra_mc': '#75646a', 'veio_f': '#40202f',
               'vd': '#5a8c92', 'vd_e': '#38606c', 'vd_c': '#92bcba', 'vd_b': '#d8ece2', 'vd_f': '#24404c', 'lt': '#b88438', 'lt_e': '#84582c', 'lt_c': '#e4bc68', 'fer': '#4e4a50', 'fer_e': '#343038', 'fer_c': '#7c7678', 'ferr': '#8c4c30', 'ver_f': '#8a3c34',
               'fogo1': '#fff6cc', 'fogo2': '#ffd86c', 'fogo3': '#f8a03c', 'luz_a': '#f0c878', 'luz_b': '#ffe9a8', 'luz_e': '#c88c48', 'pau': '#8a6844', 'pau_e': '#5e442e', 'papel': '#e2d4b0', 'fulig': '#2c262c', 'azo': '#40699a'})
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


if __name__ == '__main__':
    P.main()
