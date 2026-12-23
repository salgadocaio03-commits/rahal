"""Rahal, mini MVP: peças da Arca e da Baía Seca (v60): as naves empilhadas, a praça, a casa de cura, os banhos e Os de Baixo.

    python3 experimentos/mvp-deserto/fazer_cenario4.py               # todas
    python3 experimentos/mvp-deserto/fazer_cenario4.py fonte         # só algumas
Saída: arte/<peça>.png e a peça em arte/cenario.json.
"""
import math
import random

import fazer_cenario2 as D

C, fs, r = D.C, D.fs, D.r
caixa, bola, anel, rocha, peca, tubo, malha = D.caixa, D.bola, D.anel, D.rocha, D.peca, D.tubo, D.malha
D.VELHAS = set(C.PECAS)
fs.COR.update({'ferro': '#5e5a5c', 'cobre': '#a8643a', 'agua_viva': '#5ab0c4', 'espuma': '#d8f0f0', 'casco_b': '#d6cebc', 'casco_s': '#a89e8c', 'casco_f': '#7e7468', 'zinco_a': '#8e9294', 'zinco_b': '#747a7e', 'zinco_f': '#8a5c3e', 'janela': '#f4c868',
               'janela_f': '#3a4250', 'folha': '#6a9648', 'folha_e': '#48703a', 'folha_c': '#94bc60', 'flor_a': '#c8485a', 'flor_b': '#ece0f0', 'lencol': '#eee8dc', 'lencol_s': '#c8d4d8', 'azulejo': '#4a86a0', 'azulejo_c': '#8ec0cc', 'pano_r': '#b05844', 'pano_a': '#4e7a94', 'pano_o': '#c89a4a', 'couro_p': '#6a4a34'})
fs.refaz_paleta()


def nave(nome, raiz, x, y, z, L, larg, alt, proa, sem, tons=('casco_b', 'casco_s', 'casco_f'), ouro=True):
    """Um casco inteiro visto de lado: proa para um dos lados (proa = 1 ou -1), fileiras de janelas acesas."""
    rnd = random.Random(sem)
    e = fs.vazio(nome, (x, y, z), raiz, (0, r(rnd.uniform(-1.6, 1.6)), 0))
    NX, NZ = 48, 8
    def ponto(i, k, lado):
        u = i / NX * 2 - 1; t = k / NZ; f = max(0.0, u)
        w = larg * max(0.0, 1 - abs(u) ** (3 if u > 0 else 7)) ** 0.7 * (0.55 + 0.45 * t ** 0.5)
        return ((u * L + 50 * f ** 3 * t) * proa, lado * w, t * (alt + alt * 0.34 * f ** 2.2))
    for lado in (-1, 1):
        v, f, m = [], [], []
        for i in range(NX + 1):
            v += [ponto(i, k, lado) for k in range(NZ + 1)]
        for i in range(NX):
            for k in range(NZ):
                a = i * (NZ + 1) + k; q = (a, a + NZ + 1, a + NZ + 2, a + 1); f.append(q if (lado < 0) == (proa > 0) else q[::-1])
                p = (i // 5 * 7 + k // 2 * 5 + sem) % 11
                m.append('ouro' if ouro and k == NZ - 1 else tons[2] if k == 0 or p == 3 else tons[1] if p in (1, 6, 8) else tons[0])
        malha('cst%d' % lado, e, v, f, m)
    v, f, m = [], [], []
    for i in range(NX + 1):
        q = ponto(i, NZ, 1); v += [(q[0], -q[1], q[2] - 3), (q[0], q[1], q[2] - 3)]
    for i in range(NX):
        a = i * 2; q = (a, a + 2, a + 3, a + 1); f.append(q if proa > 0 else q[::-1]); m.append(tons[1])
    malha('conves', e, v, f, m)
    for k in (3, 5):
        for i in range(4, NX - 6, 3):
            if rnd.random() < 0.2: continue
            q = ponto(i, k, -1)
            tubo('vg%d_%d' % (k, i), 5, 5, 4, (q[0], q[1] - 1, q[2]), 'janela' if rnd.random() < 0.62 else 'janela_f', e, rot=(r(90), 0, 0), lados=10)
            anel('va%d_%d' % (k, i), 5.8, 1.3, (q[0], q[1] - 2.2, q[2]), 'ouro' if ouro else 'ferro', e, rot=(r(90), 0, 0))
    return e


@peca('arca_naves', 1700, 1060, 850, 880, 0)
def arca_naves(raiz):
    """A Arca: cinco naves empilhadas que viraram palácio. Pontes, torres, terraços com jardim e a cúpula no alto."""
    fs.CAM_D = 1000      # a peça é alta: a câmera sai de perto para não cortar a cúpula
    nave('n1', raiz, -150, 0, 0, 560, 130, 150, -1, 3); nave('n2', raiz, 230, 40, 20, 470, 120, 150, 1, 8)
    nave('n3', raiz, 40, 30, 190, 520, 116, 140, 1, 14); nave('n4', raiz, -120, 40, 350, 400, 100, 126, -1, 21); nave('n5', raiz, 90, 50, 494, 290, 84, 108, 1, 30)
    rnd = random.Random(4)
    # os suportes e os remendos entre uma e outra
    for i in range(13):
        x = -560 + i * 92; tubo('sp%d' % i, 11, 13, 210, (x, -54 + (i % 3) * 16, 100), 'casco_f' if i % 2 else 'casco_s', raiz, lados=10)
    for i in range(9):
        x = -390 + i * 98; tubo('sq%d' % i, 9, 9, 180, (x, -46, 270), 'casco_s', raiz, rot=(0, r((-1) ** i * 13), 0), lados=10)
    # as torres com cúpula azul
    for k, (x, z, h, q) in enumerate(((-520, 110, 250, 40), (560, 130, 300, 44), (-330, 300, 260, 34), (400, 300, 250, 34), (-20, 560, 190, 54))):
        tubo('tr%d' % k, q, q * 0.88, h, (x, 6, z + h / 2), 'marmore', raiz, lados=20); anel('ta%d' % k, q * 0.94, 5, (x, 6, z + h - 26), 'ouro', raiz)
        bola('tc%d' % k, q * 0.96, (x, 6, z + h), 'tinta_azul', raiz, esc=(1, 1, 0.92)); tubo('tp%d' % k, 3, 1, 50, (x, 6, z + h + q + 16), 'ouro', raiz, lados=8); bola('tb%d' % k, 6, (x, 6, z + h + q + 42), 'ouro', raiz)
        for a in range(3):
            for b in range(int(h // 62)):
                caixa('tj%d_%d%d' % (k, a, b), (10, 4, 20), (x - q * 0.5 + a * q * 0.5, 6 - q * (0.99 if a == 1 else 0.86), z + 40 + b * 56), 'janela' if (a + b + k) % 3 else 'janela_f', raiz, 3)
    # terraços com verde caindo
    for k, (x, y, z, w) in enumerate(((-300, -112, 158, 250), (190, -106, 172, 280), (330, -84, 336, 210), (-190, -78, 480, 210), (70, -62, 610, 170))):
        caixa('te%d' % k, (w, 60, 12), (x, y, z), 'marmore', raiz, 2); caixa('tf%d' % k, (w + 6, 6, 8), (x, y - 31, z + 6), 'ouro', raiz, 1)
        for i in range(int(w // 17)):
            q = rnd.uniform(9, 17); bola('tv%d_%d' % (k, i), q, (x - w / 2 + 10 + i * 17, y - 18 + rnd.uniform(-8, 8), z + 14 + rnd.uniform(0, 8)), ('folha', 'folha_e', 'folha_c')[(i + k) % 3], raiz, esc=(1.1, 0.8, 0.9), seg=8)
            if i % 3 == 0:
                for j in range(4): bola('tw%d_%d_%d' % (k, i, j), 7 - j, (x - w / 2 + 10 + i * 17, y - 33, z - 2 - j * 11), 'folha' if j % 2 else 'folha_e', raiz, esc=(1, 0.5, 1.2), seg=8)
    # a escadaria e a porta grande, que não abre
    for i in range(9):
        caixa('es%d' % i, (300 - i * 9, 20, 9), (0, -250 + i * 15, 4.5 + i * 8), 'marmore' if i % 2 else 'marmore_sombra', raiz, 1)
    caixa('pt_m', (190, 26, 210), (0, -122, 150), 'marmore', raiz, 5); caixa('pt', (110, 8, 160), (0, -137, 140), 'tinta_azul', raiz, 3)
    for z in (90, 140, 190): caixa('pb%d' % z, (114, 5, 7), (0, -142, z), 'ouro', raiz, 1)
    bola('psol', 24, (0, -138, 236), 'ouro', raiz, esc=(1, 0.3, 1)); caixa('pr', (4, 6, 160), (0, -142, 140), 'ouro', raiz, 1)
    # panos compridos com o sol
    for s in (-1, 1):
        caixa('pano%d' % s, (46, 4, 190), (s * 150, -136, 170), 'tinta_azul', raiz, 1.5, dobra=1.4); caixa('panb%d' % s, (46, 5, 9), (s * 150, -137, 78), 'ouro', raiz, 1); bola('pans%d' % s, 14, (s * 150, -139, 200), 'ouro', raiz, esc=(1, 0.3, 1))


@peca('fonte', 520, 420, 260, 290, 0)
def fonte(raiz):
    """A fonte da praça: três bacias de mármore e a água que ninguém de fora pode beber."""
    tubo('base', 176, 170, 26, (0, 0, 13), 'marmore', raiz, lados=40); anel('bo', 168, 9, (0, 0, 28), 'marmore', raiz); anel('bo2', 173, 3, (0, 0, 20), 'ouro', raiz)
    tubo('ag', 160, 160, 3, (0, 0, 28), 'agua_viva', raiz, lados=40)
    for k, q in enumerate((60, 98, 136)): anel('on%d' % k, q, 1.6, (0, 0, 30), 'espuma', raiz)
    tubo('p1', 26, 20, 70, (0, 0, 58), 'marmore', raiz, lados=18); tubo('b1', 40, 92, 20, (0, 0, 96), 'marmore', raiz, lados=30); tubo('a1', 82, 82, 3, (0, 0, 106), 'agua_viva', raiz, lados=30); anel('o1', 90, 4, (0, 0, 106), 'ouro', raiz)
    tubo('p2', 15, 12, 54, (0, 0, 132), 'marmore', raiz, lados=16); tubo('b2', 20, 48, 14, (0, 0, 162), 'marmore', raiz, lados=26); tubo('a2', 42, 42, 3, (0, 0, 169), 'agua_viva', raiz, lados=26)
    bola('t', 15, (0, 0, 184), 'ouro', raiz); tubo('jato', 4, 7, 26, (0, 0, 206), 'espuma', raiz, lados=8)
    for i in range(18):
        a = i * math.pi / 9; x, y = math.cos(a), math.sin(a)
        for j in range(5):
            t = j / 4; tubo('q%d_%d' % (i, j), 3.4, 2.6, 20, (x * (92 + 16 * t), y * (92 + 16 * t), 100 - 72 * t ** 1.4), 'espuma' if (i + j) % 3 == 0 else 'agua_viva', raiz, lados=6)
        if i % 2 == 0:
            for j in range(3): tubo('w%d_%d' % (i, j), 2.4, 2, 17, (x * (48 + 7 * j), y * (48 + 7 * j), 160 - 17 * j), 'agua_viva' if j % 2 else 'espuma', raiz, lados=6)


@peca('jardim', 330, 210, 165, 150, 0)
def jardim(raiz):       # canteiro de pedra branca com flor de verdade: água jogada fora, para quem vem de baixo
    rnd = random.Random(12)
    caixa('t', (240, 86, 16), (0, 0, 8), 'marmore', raiz, 3); caixa('t2', (246, 92, 5), (0, 0, 17), 'marmore_sombra', raiz, 1.5); caixa('te', (222, 70, 5), (0, 0, 20), 'terra_boa' if 'terra_boa' in fs.COR else 'madeira_escura', raiz, 1)
    for i in range(34):
        x, y, q = rnd.uniform(-100, 100), rnd.uniform(-26, 26), rnd.uniform(10, 19); bola('f%d' % i, q, (x, y, 25 + rnd.uniform(0, 12)), ('folha', 'folha_e', 'folha_c')[i % 3], raiz, esc=(1.1, 1, 0.9), seg=8)
    for i in range(30):
        x, y = rnd.uniform(-104, 104), rnd.uniform(-36, 10); bola('g%d' % i, rnd.uniform(4, 6), (x, y, 44 + rnd.uniform(-8, 6)), ('flor_a', 'flor_b', 'ouro')[i % 3], raiz, seg=8)


@peca('estatua', 210, 360, 105, 300, 0)
def estatua(raiz):      # a mulher de proa de uma nave, posta num pedestal. O rosto gastou
    caixa('b1', (110, 70, 22), (0, 0, 11), 'marmore_sombra', raiz, 3); caixa('b2', (88, 54, 50), (0, 0, 46), 'marmore', raiz, 3); caixa('pl', (50, 4, 20), (0, -28, 48), 'ouro', raiz, 1)
    tubo('sa', 40, 17, 96, (0, 0, 118), 'marmore', raiz, lados=14)
    for k in range(7): caixa('pr%d' % k, (4, 5, 88), (-27 + k * 9, -24 + abs(k - 3) * 5, 112), 'marmore_sombra', raiz, 1.5, rot=(r(-14), 0, 0))
    caixa('to', (40, 25, 50), (0, 0, 188), 'marmore', raiz, 9); tubo('pe', 7, 7, 16, (0, 0, 216), 'marmore', raiz, lados=12); bola('ca', 15, (0, -1, 234), 'marmore', raiz, esc=(0.95, 1, 1.15)); bola('cb', 17, (0, 7, 236), 'marmore_sombra', raiz, esc=(1, 0.9, 1.2))
    for s in (-1, 1): tubo('br%d' % s, 6.5, 5.5, 66, (s * 27, -14, 180), 'marmore', raiz, rot=(r(-36), r(s * 16), 0), lados=10)
    tubo('jarro', 9, 14, 34, (0, -40, 158), 'ouro', raiz, lados=14)


@peca('banco_branco', 220, 130, 110, 90, 0)
def banco_branco(raiz):
    caixa('a', (150, 34, 9), (0, 0, 32), 'marmore', raiz, 3); caixa('e', (150, 8, 30), (0, 16, 54), 'marmore', raiz, 3); caixa('o', (152, 9, 4), (0, 16, 68), 'ouro', raiz, 1)
    for s in (-1, 1): caixa('p%d' % s, (16, 30, 28), (s * 56, 0, 14), 'marmore_sombra', raiz, 3)


@peca('poste_ouro', 110, 300, 55, 260, 18)
def poste_ouro(raiz):
    tubo('b', 15, 11, 16, (0, 0, 8), 'marmore', raiz, lados=14); tubo('h', 4.5, 4, 168, (0, 0, 98), 'ouro', raiz, lados=10); bola('n', 7, (0, 0, 60), 'ouro', raiz)
    for s in (-1, 1): D.curvo('br%d' % s, raiz, [(0, 0, 164), (s * 14, 0, 176), (s * 25, 0, 168)], [2.4, 2.4, 2.2], ('ouro',), 7); bola('l%d' % s, 10, (s * 26, 0, 156), 'janela', raiz, esc=(1, 1, 1.15)); tubo('c%d' % s, 11, 4, 7, (s * 26, 0, 169), 'ouro', raiz, lados=12)
    bola('l', 13, (0, 0, 194), 'janela', raiz, esc=(1, 1, 1.2)); tubo('c', 14, 3, 10, (0, 0, 212), 'ouro', raiz, lados=12)


def _barraco(raiz, sem, andares):
    rnd = random.Random(sem); z = 0; x0 = 0; Z = ('zinco_a', 'zinco_b', 'zinco_f', 'zinco_a', 'vento_escuro')
    for n, (w, h, d) in enumerate(andares):
        x0 += rnd.uniform(-22, 22) if n else 0; e = fs.vazio('an%d' % n, (x0, n * 5, z), raiz, (0, r(rnd.uniform(-2.4, 2.4) if n else 0), r(rnd.uniform(-2, 2) if n else 0)))
        q = int(w // 22)
        for i in range(q): caixa('ch%d' % i, (w / q + 1, 7, h - rnd.uniform(0, 9)), (-w / 2 + (i + 0.5) * w / q, -d / 2 + rnd.uniform(-1.6, 1.6), h / 2), Z[rnd.randrange(5)], e, 0.8, rot=(0, r(rnd.uniform(-1.4, 1.4)), 0), dobra=0.8)
        caixa('corpo', (w - 6, d - 6, h - 4), (0, 0, h / 2 - 2), 'zinco_b', e, 1)
        for s in (-1, 1): caixa('ld%d' % s, (6, d, h - 3), (s * w / 2, 0, h / 2), Z[(n + s) % 5], e, 0.8)
        for i in range(q): caixa('tl%d' % i, (w / q + 9, d + 30, 5), (-w / 2 + (i + 0.5) * w / q, -4, h + 3 + (i % 2) * 2.4), Z[(i * 2 + n + sem) % 5], e, 0.8, rot=(r(7), 0, r(rnd.uniform(-2, 2))))
        if n == 0:
            caixa('po', (38, 4, 78), (-w * 0.2, -d / 2 - 5, 39), 'porta_escura', e, 1); caixa('pn', (36, 4, 56), (-w * 0.2 + 2, -d / 2 - 8, 50), ('pano_r', 'pano_a', 'pano_o')[sem % 3], e, 2, dobra=2.4)
        jx = w * (0.24 if n == 0 else (-0.2, 0.22)[(n + sem) % 2]); caixa('ja', (34, 4, 25), (jx, -d / 2 - 5, h * 0.56), 'janela' if (n + sem) % 2 == 0 else 'janela_f', e, 1)
        for s in (-1, 1): caixa('jm%d' % s, (4, 5, 31), (jx + s * 18, -d / 2 - 6, h * 0.56), 'madeira', e, 0.8)
        if n:       # a varandinha com roupa no varal
            caixa('va', (w * 0.7, 26, 5), (0, -d / 2 - 14, 2), 'madeira', e, 1); tubo('vr', 1.4, 1.4, w * 0.8, (0, -d / 2 - 27, h * 0.8), 'corda', e, rot=(0, r(90), 0), lados=6)
            for i in range(4): caixa('rp%d' % i, (15, 2, rnd.uniform(18, 30)), (-w * 0.28 + i * w * 0.19, -d / 2 - 27.5, h * 0.8 - 13), ('pano_r', 'lencol', 'pano_a', 'pano_o')[(i + sem) % 4], e, 1, dobra=2)
        z += h + 5
    return x0, z


@peca('barraco1', 380, 470, 190, 390, 0)
def barraco1(raiz):
    x, z = _barraco(raiz, 4, [(230, 104, 116), (176, 92, 96), (118, 78, 80)])
    tubo('cx', 27, 27, 38, (x - 10, 8, z + 22), 'pano_a', raiz, lados=18); tubo('cn', 5, 5, 60, (x + 44, 0, z + 26), 'zinco_f', raiz, lados=8)
    for k in range(9): caixa('dg%d' % k, (26, 3, 4), (134, -48, 12 + k * 13), 'madeira', raiz, 0.6)
    for s in (-1, 1): tubo('es%d' % s, 2.4, 2.4, 126, (134 + s * 12, -48, 63), 'madeira_escura', raiz, lados=6)


@peca('barraco2', 360, 370, 180, 290, 0)
def barraco2(raiz):
    x, z = _barraco(raiz, 9, [(250, 96, 110), (150, 86, 88)])
    caixa('td', (120, 70, 4), (-60, -76, 84), 'pano_o', raiz, 1.4, rot=(r(16), 0, 0), dobra=3)
    for s in (-1, 1): tubo('tp%d' % s, 3, 3, 76, (-60 + s * 54, -108, 38), 'madeira', raiz, lados=7)
    rocha('pn', 15, (90, -78, 10), 'ferro', raiz, (1, 1, 0.8), 5, 2)


@peca('barraco3', 340, 350, 170, 270, 0)
def barraco3(raiz):
    x, z = _barraco(raiz, 17, [(200, 100, 112), (166, 74, 92)])
    for k in range(4): tubo('br%d' % k, 15, 15, 40, (118, -48 + k * 9, 20 + (k % 2) * 3), ('zinco_f', 'pano_a')[k % 2], raiz, lados=14)


@peca('carro_agua', 420, 330, 210, 260, 0)
def carro_agua(raiz):
    """O carro da água do Império: um tonel branco deitado, com torneira de ouro e um sol pintado."""
    caixa('ch', (250, 74, 12), (0, 0, 46), 'casco_f', raiz, 2)
    t = fs.vazio('tn', (0, 0, 102), raiz, (0, r(90), 0)); tubo('t', 54, 54, 214, (0, 0, 0), 'marmore', t, lados=30)
    for z in (-96, -34, 34, 96): anel('a%d' % z, 55, 3.4, (0, 0, z), 'ouro', t)
    bola('sol', 24, (0, -53, 104), 'ouro', raiz, esc=(1, 0.24, 1)); tubo('bo', 17, 17, 12, (0, 0, 160), 'ouro', raiz, lados=16)
    for x in (-78, 78):
        for y in (-42, 42):
            tubo('rd%d%d' % (x, y), 36, 36, 9, (x, y, 36), 'madeira_escura', raiz, rot=(r(90), 0, 0), lados=24); anel('ra%d%d' % (x, y), 35, 4, (x, y + (-3 if y < 0 else 3), 36), 'ouro', raiz, rot=(r(90), 0, 0)); tubo('rc%d%d' % (x, y), 8, 8, 14, (x, y, 36), 'ouro', raiz, rot=(r(90), 0, 0), lados=12)
    tubo('tq', 4, 4, 24, (128, -14, 66), 'ouro', raiz, rot=(0, r(90), 0), lados=10); tubo('tb', 4, 3.4, 12, (138, -14, 60), 'ouro', raiz, lados=8)
    tubo('bl', 17, 20, 26, (142, -18, 13), 'ferro', raiz, lados=16); tubo('ba', 18, 18, 2, (142, -18, 25), 'agua_viva', raiz, lados=16)
    for s in (-1, 1): tubo('vr%d' % s, 4, 4, 84, (-160, s * 24, 42), 'madeira', raiz, rot=(0, r(82), 0), lados=8)


@peca('leito', 260, 200, 130, 140, 0)
def leito(raiz):        # a cama da casa de cura: lençol esticado e um braço de metal com lâmpada
    for x in (-74, 74):
        for y in (-26, 26): tubo('p%d%d' % (x, y), 3, 3, 40, (x, y, 20), 'metal', raiz, lados=8)
    caixa('c', (172, 64, 14), (0, 0, 42), 'lencol', raiz, 5); caixa('l', (112, 67, 9), (30, 0, 48), 'lencol_s', raiz, 4, dobra=0.8); caixa('t', (34, 46, 11), (-62, 0, 54), 'lencol', raiz, 5)
    tubo('h', 2.6, 2.6, 92, (-92, 24, 46), 'metal', raiz, lados=8); D.curvo('br', raiz, [(-92, 24, 90), (-78, 14, 108), (-50, 2, 106)], [2.4, 2.4, 2.4], ('metal',), 7); tubo('lm', 14, 6, 11, (-48, 0, 100), 'ouro', raiz, lados=14); bola('lz', 8, (-48, 0, 95), 'janela', raiz)


@peca('tanque', 440, 300, 220, 200, 0)
def tanque(raiz):       # o banho: azulejo azul, água quente até a borda
    caixa('b', (330, 150, 40), (0, 0, 20), 'azulejo', raiz, 6); caixa('b2', (338, 158, 8), (0, 0, 42), 'marmore', raiz, 3); caixa('a', (296, 118, 5), (0, 0, 45), 'agua_viva', raiz, 4)
    for i in range(16): caixa('z%d' % i, (11, 3, 11), (-155 + i * 20.6, -76, 22), 'azulejo_c' if i % 2 else 'ouro', raiz, 0.6, rot=(0, r(45), 0))
    for i in range(20): a = i * 2.4; bola('e%d' % i, 5 + i % 4 * 2, (math.cos(a) * (30 + i * 4.4), math.sin(a) * (10 + i * 1.8), 48), 'espuma', raiz, esc=(1, 1, 0.5), seg=10)
    tubo('tq', 6, 6, 40, (0, 72, 62), 'ouro', raiz, lados=10); D.curvo('tb', raiz, [(0, 72, 82), (0, 60, 92), (0, 44, 82)], [5, 5, 4.4], ('ouro',), 8); tubo('fio', 3, 3, 30, (0, 44, 64), 'espuma', raiz, lados=7)
    caixa('to', (44, 30, 9), (134, -56, 50), 'lencol', raiz, 3, dobra=0.8)


@peca('vitrine', 330, 220, 165, 170, 0)
def vitrine(raiz):      # a banca da Galeria: seda enrolada, frascos e uma almofada com uma pérola só
    caixa('b', (230, 62, 48), (0, 0, 24), 'marmore', raiz, 3); caixa('b2', (238, 70, 6), (0, 0, 50), 'ouro', raiz, 1.6); caixa('pn', (112, 72, 4), (0, -1, 54), 'tinta_azul', raiz, 1.4)
    for k in range(5): tubo('sd%d' % k, 9, 9, 50, (-92 + k * 13, 0, 62 + (k % 2) * 9), ('pano_r', 'flor_b', 'pano_o', 'pano_a', 'flor_a')[k], raiz, rot=(r(90), 0, 0), lados=14)
    caixa('al', (30, 26, 9), (0, -8, 60), 'flor_a', raiz, 4); bola('pe', 6, (0, -8, 68), 'marmore', raiz)
    for k in range(6):
        h = 15 + (k * 7) % 12; tubo('fr%d' % k, 6, 5, h, (48 + k * 12, -8 + (k % 2) * 16, 53 + h / 2), ('agua_viva', 'ouro', 'flor_b')[k % 3], raiz, lados=12); bola('fb%d' % k, 3.4, (48 + k * 12, -8 + (k % 2) * 16, 56 + h), 'ouro', raiz)


@peca('palmeira_vaso', 230, 330, 115, 280, 0)
def palmeira_vaso(raiz):
    tubo('v', 24, 34, 44, (0, 0, 22), 'marmore', raiz, lados=20); anel('va', 33, 4, (0, 0, 43), 'ouro', raiz); tubo('t', 9, 6, 130, (0, 0, 106), 'casca' if 'casca' in fs.COR else 'madeira', raiz, lados=10)
    for k in range(9): anel('n%d' % k, 9 - k * 0.3, 1.8, (0, 0, 52 + k * 13), 'madeira_escura', raiz)
    for i in range(11):
        a = i * 2 * math.pi / 11
        for j in range(7):
            t = j / 6; q = 14 + 62 * t; caixa('f%d_%d' % (i, j), (15, 20 - 15 * t, 3), (math.cos(a) * q, math.sin(a) * q * 0.9, 176 + 26 * math.sin(t * 2.4) - 30 * t * t), ('folha', 'folha_c', 'folha_e')[(i + j) % 3], raiz, 0.8, rot=(0, r(-18 + 58 * t), a))


if __name__ == '__main__':
    D.main()
