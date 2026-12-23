"""Rahal, mini MVP: peças do Verde (v62): os prédios que ainda abrem, a árvore dos da Folha, a serraria e o mato alto.

    python3 experimentos/mvp-deserto/fazer_cenario5.py               # todas
    python3 experimentos/mvp-deserto/fazer_cenario5.py mato_alto     # só algumas
Saída: arte/<peça>.png e a peça em arte/cenario.json.
"""
import math
import random

import fazer_cenario2 as D

C, fs, r = D.C, D.fs, D.r
caixa, bola, anel, rocha, peca, tubo, malha, folhagem, curvo, _tufo = D.caixa, D.bola, D.anel, D.rocha, D.peca, D.tubo, D.malha, D.folhagem, None, D._tufo
def curvo(nome, raiz, pts, raios, mats, lados=9): return D.curvo(nome, raiz, pts, raios, (mats,) if isinstance(mats, str) else mats, lados)


D.VELHAS = set(C.PECAS)
fs.COR.update({'agua_parada': '#5e7c3c', 'letreiro': '#3a5a6a', 'letreiro_c': '#d8d0b0', 'cruz': '#b84a3e', 'latao': '#c89a4a', 'luz_q': '#ffd88a', 'tora': '#8a6240', 'tora_c': '#c89a66', 'tora_e': '#5e4230', 'anel_t': '#a87a4c', 'serragem': '#d8b880',
               'lamina': '#a8a8a8', 'dente': '#d4d4d0', 'corda_v': '#b09a66', 'tabua': '#8e6c48', 'tabua_e': '#6a4e34', 'palha_v': '#a89a58', 'palha_e': '#7e743e', 'pedra_l': '#8a8c7c', 'pedra_le': '#64685a', 'barro_v': '#a8623e',
               'agua_viva': '#5ab0c4', 'frasco_a': '#6aa8a0', 'frasco_b': '#c88a4a', 'frasco_c': '#a05a6a', 'pano_v': '#7a8a5a', 'pano_c': '#c8b888', 'tronco': '#7a5a40', 'tronco_c': '#96745a', 'tronco_e': '#563e2e', 'veludo': '#8a3834'})
fs.refaz_paleta()


def porta(raiz, x=0, y=-79, larg=58, alt=104):
    """A entrada: vão escuro, uma folha da porta caída para dentro e o mato aberto a facão em volta."""
    caixa('pv', (larg, 6, alt), (x, y, alt / 2), 'porta_escura', raiz, 1)
    for s in (-1, 1): caixa('pb%d' % s, (9, 12, alt + 8), (x + s * (larg / 2 + 4), y - 2, alt / 2 + 4), 'ruina', raiz, 1.5)
    caixa('pc', (larg + 26, 14, 11), (x, y - 2, alt + 9), 'ruina', raiz, 1.5)
    caixa('pf', (larg * 0.5, 4, alt - 8), (x + larg * 0.2, y - 3, alt / 2 - 3), 'tabua_e', raiz, 1, rot=(0, r(7), 0), dobra=0.8)
    for k in range(3): caixa('pd%d' % k, (larg + 30 - k * 8, 14, 5), (x, y - 22 + k * 7, 2.5 + k * 4), 'ruina_escura' if k % 2 else 'ruina_m', raiz, 1)


@peca('predio_farmacia', 480, 540, 240, 440, 0)
def predio_farmacia(raiz):
    D.predio_engolido(raiz); porta(raiz, 0)
    caixa('lt', (124, 7, 28), (4, -86, 142), 'letreiro', raiz, 2, rot=(0, r(-5), 0)); caixa('lt2', (112, 8, 4), (4, -88, 131), 'letreiro_c', raiz, 1, rot=(0, r(-5), 0))
    caixa('c1', (9, 5, 24), (-34, -92, 145), 'cruz', raiz, 1); caixa('c2', (24, 5, 9), (-34, -92, 145), 'cruz', raiz, 1)
    for k in range(4): caixa('lr%d' % k, (10, 3, 13), (-6 + k * 17, -92, 144 + (k % 2) * 1.5), 'letreiro_c', raiz, 1)


@peca('predio_hotel', 480, 540, 240, 440, 0)
def predio_hotel(raiz):
    D.predio_engolido(raiz); porta(raiz, 0, larg=66)
    pano = [caixa('tl%d' % k, (15, 58, 4), (-60 + k * 15, -106, 128 - (k % 2) * 1.5), 'veludo' if k % 2 else 'letreiro_c', raiz, 1, rot=(r(-22), 0, 0), dobra=1) for k in range(9)]
    for s in (-1, 1): tubo('pt%d' % s, 2.4, 2.4, 118, (s * 58, -128, 59), 'latao', raiz, lados=8)
    caixa('lt', (22, 9, 118), (104, -86, 214), 'letreiro', raiz, 2, rot=(0, r(4), 0))     # o letreiro em pé, com a última letra caída
    for k in range(4): caixa('lr%d' % k, (12, 4, 14), (105 - k * 1.2, -92, 256 - k * 26), 'luz_q' if k == 1 else 'letreiro_c', raiz, 1)
    for s in (-1, 1): tubo('vs%d' % s, 11, 14, 22, (s * 78, -112, 11), 'barro_v', raiz); bola('vf%d' % s, 15, (s * 78, -112, 30), 'mata', raiz, esc=(1, 1, 0.8), seg=10)


@peca('predio_bomba', 520, 540, 260, 440, 0)
def predio_bomba(raiz):
    D.predio_engolido(raiz); porta(raiz, -30, larg=72, alt=96)
    curvo('cano', raiz, [(150, -96, 0), (150, -96, 70), (140, -92, 118), (96, -86, 132), (40, -84, 132)], [15, 15, 15, 15, 15], 'latao', 12)
    for z in (26, 74): anel('ca%d' % z, 17, 4, (150, -96, z), 'ruina_escura', raiz)
    anel('vol', 24, 4, (150, -118, 50), 'cruz', raiz, rot=(r(90), 0, 0)); tubo('vo', 4, 4, 24, (150, -108, 50), 'ruina_escura', raiz, rot=(r(90), 0, 0), lados=8)
    for k in range(3): caixa('vr%d' % k, (46, 4, 4), (150, -118, 50), 'cruz', raiz, 1, rot=(0, r(k * 60), 0))
    tubo('poca', 46, 46, 2, (158, -124, 1), 'agua_viva', raiz, lados=24)
    bola('gota', 17, (-30, -88, 124), 'agua_viva', raiz, esc=(1, 0.3, 1.1)); caixa('gp', (54, 6, 48), (-30, -84, 126), 'letreiro', raiz, 3)


@peca('arvore_mae', 1200, 1330, 600, 1180, 0)
def arvore_mae(raiz):
    """A Trepadeira: a árvore mais velha do Verde, crescida em volta de uma torre. No alto, as casas dos da Folha e as pontes entre elas."""
    fs.CAM_D = 1300
    rnd = random.Random(62)
    curvo('tr', raiz, [(0, 0, 0), (-8, 4, 160), (10, 0, 340), (-6, 6, 520), (20, 0, 700)], [120, 88, 76, 72, 56], 'tronco', 18)
    for i in range(14):      # as sapopemas: raiz em pé, feito tábua
        a = i / 14 * 6.283 + rnd.uniform(-0.1, 0.1); L = rnd.uniform(150, 240); ca, sa = math.cos(a), math.sin(a) * 0.62
        curvo('rz%d' % i, raiz, [(ca * 60, sa * 60, rnd.uniform(110, 190)), (ca * 104, sa * 104, 62), (ca * L * 0.8, sa * L * 0.8, 18), (ca * L, sa * L, 2)], [24, 26, 17, 8], ('tronco', 'tronco_e', 'tronco_c')[i % 3], 8)
    for i in range(12):      # os sulcos da casca
        a = i / 12 * 6.283; curvo('su%d' % i, raiz, [(math.cos(a + z / 900) * (84 - z * 0.03), math.sin(a + z / 900) * (80 - z * 0.03), z) for z in range(90, 700, 100)], [8] * 7, 'tronco_e' if i % 2 else 'tronco_c', 6)
    galhos = [(-420, -40, 640), (420, -20, 690), (-250, -90, 830), (260, -80, 860), (0, 40, 960), (-520, 20, 800), (520, 30, 860)]
    for i, (x, y, z) in enumerate(galhos): curvo('gl%d' % i, raiz, [(0, 0, 480 + i * 24), (x * 0.4, y * 0.5, 560 + i * 30), (x, y, z)], [40, 28, 12], 'tronco', 10)
    # as casas de palha, cada uma na sua plataforma
    def casa(k, x, y, z, q):
        tubo('pl%d' % k, q, q, 9, (x, y, z), 'tabua', raiz, lados=20); anel('pa%d' % k, q, 3, (x, y, z + 4), 'tabua_e', raiz)
        for j in range(10): a = j / 10 * 6.283; tubo('pc%d_%d' % (k, j), 1.8, 1.8, 24, (x + math.cos(a) * q * 0.94, y + math.sin(a) * q * 0.94, z + 15), 'tabua_e', raiz, lados=6)
        anel('co%d' % k, q * 0.95, 1.6, (x, y, z + 26), 'corda_v', raiz)
        tubo('ca%d' % k, q * 0.62, q * 0.58, 58, (x, y + 8, z + 33), 'palha_e', raiz, lados=16)
        caixa('cp%d' % k, (q * 0.36, 6, 42), (x, y + 8 - q * 0.6, z + 26), 'porta_escura', raiz, 4); caixa('cl%d' % k, (q * 0.2, 7, 24), (x, y + 6 - q * 0.6, z + 20), 'luz_q', raiz, 3)
        tubo('ct%d' % k, q * 0.96, 5, 62, (x, y + 8, z + 88), 'palha_v', raiz, lados=18)
        for j in range(16): a = j / 16 * 6.283; caixa('cf%d_%d' % (k, j), (6, 4, 22), (x + math.cos(a) * q * 0.88, y + 8 + math.sin(a) * q * 0.88, z + 58), 'palha_e' if j % 2 else 'palha_v', raiz, 1, rot=(r(14 * math.sin(a)), r(-14 * math.cos(a)), a))
        bola('lp%d' % k, 9, (x + q * 0.8, y - q * 0.6, z + 34), 'luz_q', raiz, seg=10)
    casa(0, -205, -120, 372, 84); casa(1, 214, -112, 448, 78); casa(2, -40, -138, 596, 70); casa(3, 372, -60, 660, 58); casa(4, -392, -60, 600, 60)
    def ponte(k, a, b):
        n = 11
        for j in range(n):
            t = (j + 0.5) / n; x, y, z = (a[i] + (b[i] - a[i]) * t for i in range(3)); z -= math.sin(t * math.pi) * 26
            caixa('pt%d_%d' % (k, j), (abs(b[0] - a[0]) / n * 0.8, 34, 5), (x, y, z), 'tabua' if j % 2 else 'tabua_e', raiz, 1)
        for s in (-17, 17): curvo('pr%d_%d' % (k, s), raiz, [(a[0] + (b[0] - a[0]) * t / 6, a[1] + (b[1] - a[1]) * t / 6 + s, a[2] + (b[2] - a[2]) * t / 6 - math.sin(t / 6 * math.pi) * 26 + 26) for t in range(7)], [2] * 7, 'corda_v', 5)
    ponte(0, (-126, -122, 376), (140, -114, 450)); ponte(1, (178, -122, 456), (24, -140, 600)); ponte(2, (-104, -132, 600), (-338, -70, 604)); ponte(3, (268, -100, 456), (330, -70, 660))
    # a copa, aberta na frente para as casas aparecerem
    copas = []
    for x, y, z in galhos:
        for _ in range(5): copas.append((x + rnd.uniform(-110, 110), y + rnd.uniform(-30, 90), z + rnd.uniform(-20, 110), rnd.uniform(66, 104), 0.72))
    for i in range(16): a = i / 16 * 6.283; copas.append((math.cos(a) * 330 * rnd.uniform(0.5, 1), 70 + math.sin(a) * 90, 880 + rnd.uniform(-50, 130), rnd.uniform(80, 120), 0.74))
    folhagem('copa', raiz, copas, 90, 30, 9)
    for i in range(17):      # os cipós que descem
        x = -480 + i * 60 + rnd.uniform(-20, 20); z = 660 + rnd.uniform(-40, 120); L = rnd.uniform(140, 330)
        if abs(x) < 120: continue
        curvo('ci%d' % i, raiz, [(x + math.sin(t * 1.3 + i) * 7, -60 + rnd.uniform(-10, 10), z - L * t / 5) for t in range(6)], [3.4] * 6, 'mata_escura', 6)
        folhagem('cf_%d' % i, raiz, [(x, -62, z - L * t / 7, 12, 0.9) for t in range(8)], 16, 9, i, miolo=False)
    folhagem('pe', raiz, [(math.cos(a / 13 * 6.283) * rnd.uniform(190, 260), math.sin(a / 13 * 6.283) * rnd.uniform(110, 150) - 10, 14, rnd.uniform(22, 38), 0.7) for a in range(13)], 100, 13, 4)


@peca('escada_corda', 130, 500, 65, 470, 0)
def escada_corda(raiz):
    for s in (-1, 1): curvo('c%d' % s, raiz, [(s * 17 + math.sin(t * 0.8) * 3, -t * 2, 440 - t * 54) for t in range(9)], [3] * 9, 'corda_v', 6)
    for k in range(17): caixa('d%d' % k, (44, 8, 5), (math.sin(k * 0.42) * 3, -k, 430 - k * 26), 'tabua' if k % 3 else 'tabua_e', raiz, 1.5, rot=(0, r((-1) ** k * 3), 0))


@peca('pedra_troca', 260, 170, 130, 126, 0)
def pedra_troca(raiz):       # onde se deixa uma coisa e se acha outra
    rocha('p', 50, (0, 0, 14), 'pedra_l', raiz, 5, (1.5, 1.0, 0.44)); tubo('t', 52, 58, 9, (0, 0, 33), 'pedra_le', raiz, lados=18); tubo('tt', 50, 50, 2, (0, 0, 38), 'pedra_l', raiz, lados=18)
    tubo('cu', 13, 20, 12, (-20, -4, 45), 'barro_v', raiz, lados=18); tubo('cu2', 17, 17, 1.5, (-20, -4, 50.5), 'porta_escura', raiz, lados=18)
    for k in range(5): a = k * 1.257; bola('fl%d' % k, 4.4, (24 + math.cos(a) * 7, -8 + math.sin(a) * 6, 41), 'flor', raiz, esc=(1, 1, 0.5), seg=8)
    bola('fm', 3.4, (24, -8, 43), 'luz_q', raiz, seg=8)
    folhagem('m', raiz, [(-68, 4, 10, 16, 0.8), (66, 2, 10, 18, 0.8), (-50, -26, 8, 12, 0.8), (54, -24, 7, 11, 0.8), (0, 34, 22, 24, 0.8)], 90, 9, 6)


@peca('laco', 200, 250, 100, 218, 0)
def laco(raiz):      # armadilha dos serradores: uma vara curvada, a corda e a estaca
    curvo('v', raiz, [(-62, 14, 0), (-60, 12, 90), (-34, 8, 164), (6, 2, 180), (26, 0, 160)], [6, 5, 4, 3, 2.4], 'tora', 8)
    curvo('c', raiz, [(26, 0, 160), (25, 0, 110), (24, -2, 62), (22, -4, 34)], [1.8] * 4, 'corda_v', 5); anel('l', 22, 2, (22, -6, 12), 'corda_v', raiz, rot=(r(64), 0, 0))
    for k, (x, y) in enumerate(((-2, -14), (48, -8), (46, 12))): tubo('e%d' % k, 4.4, 2.4, 34, (x, y, 14), 'tora_e', raiz, rot=(r(k * 7 - 6), r(k * 6 - 6), 0), lados=8)
    _tufo(raiz, 14, 5, 10, 20, 46, ('mata', 'mata_clara', 'mata_escura'))


def tora(nome, raiz, q, L, loc, rot=0):
    e = fs.vazio(nome, loc, raiz, (0, 0, r(rot)))
    tubo(nome + 't', q, q, L, (0, 0, 0), 'tora', e, rot=(0, r(90), 0), lados=16)
    for s in (-1, 1):
        tubo(nome + 'c%d' % s, q * 0.92, q * 0.92, 1.4, (s * (L / 2 + 0.3), 0, 0), 'tora_c', e, rot=(0, r(90), 0), lados=16)
        for k in (0.62, 0.32): anel(nome + 'a%d_%d' % (s, k * 100), q * k, 1.2, (s * (L / 2 + 1), 0, 0), 'anel_t', e, rot=(0, r(90), 0))
    for k in range(5): caixa(nome + 's%d' % k, (L * 0.8, 1.6, 2), (0, -q * math.cos(k * 0.6 - 1.2), q * math.sin(k * 0.6 - 0.6)), 'tora_e', e, 0.4)


@peca('pilha_toras', 400, 250, 200, 190, 0)
def pilha_toras(raiz):
    for k in range(4): tora('a%d' % k, raiz, 21, 270, (k % 2 * 8 - 4, 56 - k * 39, 21), 4)
    for k in range(3): tora('b%d' % k, raiz, 20, 256, (4 - k * 6, 37 - k * 39, 56), 4)
    tora('c', raiz, 19, 246, (0, 4, 90), 4)
    for s in (-1, 1): tubo('es%d' % s, 6, 5, 78, (s * 92, -84, 38), 'tora_e', raiz, lados=8)


@peca('toco', 170, 120, 85, 92, 28)
def toco(raiz):
    tubo('t', 36, 28, 34, (0, 0, 17), 'tora', raiz, lados=16); tubo('c', 27, 27, 2, (0, 0, 34), 'tora_c', raiz, lados=16)
    for q in (20, 13, 6): anel('a%d' % q, q, 1.4, (0, 0, 35), 'anel_t', raiz)
    for i in range(6): a = i * 1.05; curvo('r%d' % i, raiz, [(math.cos(a) * 28, math.sin(a) * 26, 16), (math.cos(a) * 46, math.sin(a) * 34, 5), (math.cos(a) * 58, math.sin(a) * 42, 1)], [10, 7, 3], 'tora_e', 6)
    rnd = random.Random(2)
    for i in range(16): caixa('l%d' % i, (9, 4, 2), (rnd.uniform(-60, 60), rnd.uniform(-46, -26), 1.4), 'serragem' if i % 3 else 'tora_c', raiz, 0.4, rot=(0, 0, rnd.uniform(0, 3)))


@peca('mesa_serra', 460, 320, 230, 250, 0)
def mesa_serra(raiz):        # a serra grande, com a tora pela metade
    for s in (-1, 1):
        for y in (-34, 34): tubo('p%d%d' % (s, y), 7, 6, 66, (s * 120, y, 33), 'tora_e', raiz, lados=8)
    caixa('m', (290, 88, 9), (0, 0, 70), 'tabua', raiz, 2)
    for k in range(4): caixa('mt%d' % k, (286, 1.4, 2), (0, -33 + k * 22, 75), 'tabua_e', raiz, 0.3)
    tora('t', raiz, 24, 190, (66, 4, 98), 0)
    sr = fs.vazio('sr', (-34, -10, 84), raiz, (r(90), 0, 0)); tubo('d', 52, 52, 3, (0, 0, 0), 'lamina', sr, lados=40); tubo('dc', 12, 12, 7, (0, 0, 0), 'cruz', sr, lados=16)
    for k in range(26): a = k / 26 * 6.283; caixa('dt%d' % k, (11, 8, 3), (math.cos(a) * 54, math.sin(a) * 54, 0), 'dente', sr, 0.4, rot=(0, 0, a + 0.5))
    anel('rd', 36, 5, (-134, -52, 76), 'tora_e', raiz, rot=(r(90), 0, 0))
    for k in range(3): caixa('rr%d' % k, (66, 4, 5), (-134, -52, 76), 'tora', raiz, 1, rot=(0, r(k * 60), 0))
    rocha('sg', 40, (-34, -44, 4), 'serragem', raiz, 9, (1.5, 0.8, 0.45)); tubo('po', 3, 3, 88, (150, 46, 116), 'tora_e', raiz, lados=8); caixa('lo', (150, 96, 4), (84, 26, 162), 'pano_c', raiz, 1, rot=(r(9), 0, 0), dobra=3); tubo('po2', 3, 3, 88, (16, 46, 116), 'tora_e', raiz, lados=8)


@peca('mato_alto', 420, 250, 210, 214, 0)
def mato_alto(raiz):         # uma moita larga de capim, da altura do peito: agachado ali, ninguém vê
    rnd = random.Random(77)
    for i in range(150):
        x, y = rnd.uniform(-160, 160), rnd.uniform(-46, 46)
        if (x / 165) ** 2 + (y / 50) ** 2 > 1: continue
        h = rnd.uniform(74, 122) * (1 - 0.3 * abs(x) / 165); lx, ly = rnd.uniform(-20, 20), rnd.uniform(-10, 6); m = ('mata', 'mata_clara', 'mata_escura', 'mata', 'mata_funda')[i % 5]
        curvo('k%d' % i, raiz, [(x, y, 0), (x + lx * 0.3, y + ly * 0.3, h * 0.5), (x + lx * 1.5, y + ly, h)], [5.6, 4.4, 0.8], m, 5)
        if i % 9 == 0: bola('f%d' % i, 4.4, (x + lx * 1.5, y + ly, h + 5), 'palha_v', raiz, esc=(0.8, 0.8, 2.2), seg=8)


@peca('poca', 420, 210, 210, 120, 0)
def poca(raiz):              # água parada: verde, com folha boiando
    for k, (x, y, q, a) in enumerate(((0, 0, 104, 0.5), (-86, 8, 58, 0.55), (92, -6, 62, 0.5))): tubo('b%d' % k, q + 9, q + 9, 1.4, (x, y, 0.7), 'pedra_le', raiz, lados=28).scale = (1, a, 1)
    for k, (x, y, q, a) in enumerate(((0, 0, 104, 0.5), (-86, 8, 58, 0.55), (92, -6, 62, 0.5))): tubo('a%d' % k, q, q, 2.4, (x, y, 1.2), 'agua_parada', raiz, lados=28).scale = (1, a, 1)
    rnd = random.Random(8)
    for i in range(13): tubo('v%d' % i, 9 + i % 4, 9 + i % 4, 1.2, (rnd.uniform(-110, 120), rnd.uniform(-34, 34), 3), 'mata_clara' if i % 3 else 'mata', raiz, lados=10).scale = (1, 0.7, 1)
    for i in (2, 7): bola('n%d' % i, 5, (-60 + i * 22, -8 + i * 3, 6), 'flor', raiz, esc=(1, 1, 0.7), seg=8)
    for i in range(26):
        a = rnd.uniform(0, 6.283); x, y = math.cos(a) * rnd.uniform(118, 158), math.sin(a) * rnd.uniform(48, 62); curvo('j%d' % i, raiz, [(x, y, 0), (x + 2, y, 18), (x + rnd.uniform(-9, 9), y, rnd.uniform(26, 44))], [2.6, 2, 0.6], ('mata', 'mata_escura', 'mata_clara')[i % 3], 5)


# ---------- por dentro ----------
@peca('rede', 290, 190, 145, 160, 0)
def rede(raiz):
    for s in (-1, 1): tubo('p%d' % s, 6, 5, 116, (s * 108, 0, 58), 'tora_e', raiz, lados=8)
    for k in range(9):
        y = -20 + k * 5; curvo('f%d' % k, raiz, [(-106, 0, 102), (-66, y * 0.8, 58), (0, y, 36 + abs(y) * 0.5), (66, y * 0.8, 58), (106, 0, 102)], [3, 4.6, 5.4, 4.6, 3], ('pano_c', 'pano_v', 'pano_c', 'veludo')[k % 4], 6)


@peca('quadro_chaves', 230, 150, 115, 118, 0)
def quadro_chaves(raiz):     # o quadro da portaria: um gancho por quarto. Falta uma chave
    caixa('q', (170, 8, 84), (0, 0, 60), 'tabua_e', raiz, 2); caixa('q2', (158, 9, 72), (0, -1, 60), 'veludo', raiz, 1)
    for j in range(3):
        for i in range(6):
            x, z = -64 + i * 25.6, 86 - j * 24; bola('g%d%d' % (i, j), 2.4, (x, -8, z), 'latao', raiz, seg=8)
            if (i, j) == (4, 1): continue
            anel('a%d%d' % (i, j), 3.4, 1.2, (x, -9, z - 5), 'latao', raiz, rot=(r(90), 0, 0)); caixa('c%d%d' % (i, j), (2, 2, 9), (x, -9, z - 12), 'latao', raiz, 0.3)


@peca('estante_frascos', 290, 270, 145, 232, 0)
def estante_frascos(raiz):
    rnd = random.Random(19)
    caixa('f', (220, 8, 196), (0, 14, 98), 'tabua_e', raiz, 1)
    for s in (-1, 1): caixa('l%d' % s, (8, 34, 200), (s * 110, 0, 100), 'tabua', raiz, 1.5)
    for k in range(5): caixa('p%d' % k, (216, 34, 6), (0, 0, 8 + k * 46), 'tabua', raiz, 1, rot=(0, r(5 if k == 3 else 0), 0))
    for k in range(4):
        for i in range(11):
            if rnd.random() < 0.36: continue
            h = rnd.uniform(14, 28); x = -96 + i * 19; tubo('v%d_%d' % (k, i), 7, 6, h, (x, -4, 12 + k * 46 + h / 2), ('frasco_a', 'frasco_b', 'frasco_c', 'letreiro_c')[(i + k) % 4], raiz, lados=10); bola('t%d_%d' % (k, i), 3.6, (x, -4, 15 + k * 46 + h), 'tabua_e', raiz, seg=8)
    folhagem('m', raiz, [(98 - k * 5, -12, 196 - k * 17, 15 - k * 0.5, 0.8) for k in range(9)] + [(-104, -10, 14 + k * 13, 12, 0.8) for k in range(4)], 70, 10, 3)


@peca('bomba_roda', 420, 400, 210, 330, 0)
def bomba_roda(raiz):        # a bomba da cidade velha: roda parada, ponteiro parado, e o cano morno
    caixa('b', (240, 110, 30), (0, 0, 15), 'pedra_le', raiz, 3); tubo('c', 58, 58, 110, (-46, 6, 86), 'latao', raiz, lados=26)
    for z in (44, 86, 128): anel('ca%d' % z, 59, 4, (-46, 6, z), 'ruina_escura', raiz)
    bola('ct', 57, (-46, 6, 141), 'latao', raiz, esc=(1, 1, 0.5))
    anel('r', 88, 9, (72, -30, 118), 'cruz', raiz, rot=(r(90), 0, 0)); tubo('rc', 15, 15, 44, (72, -16, 118), 'ruina_escura', raiz, rot=(r(90), 0, 0), lados=14)
    for k in range(4): caixa('rr%d' % k, (170, 7, 9), (72, -30, 118), 'cruz', raiz, 1.5, rot=(0, r(k * 45 + 9), 0))
    tubo('m', 19, 19, 6, (-46, -56, 122), 'letreiro_c', raiz, rot=(r(90), 0, 0), lados=20); caixa('mp', (2, 3, 15), (-42, -61, 126), 'cruz', raiz, 0.3, rot=(0, r(40), 0))
    curvo('k', raiz, [(-104, 6, 60), (-150, 6, 60), (-164, 6, 100), (-164, 6, 250)], [16] * 4, 'latao', 12); curvo('k2', raiz, [(150, 6, 0), (150, 6, 60), (110, 6, 66)], [16] * 3, 'latao', 12)
    folhagem('m', raiz, [(-164 + k * 3, -10, 230 - k * 22, 15, 0.8) for k in range(8)] + [(100 + k * 14, -40, 20, 16, 0.7) for k in range(4)], 80, 11, 5)


if __name__ == '__main__':
    D.main()
