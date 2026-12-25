"""Rahal, mini MVP: peças do Vazio (o grande deserto do meio): as rochas que servem de marco, a aguada cheia e seca e a tenda de levar.

    python3 experimentos/mvp-deserto/fazer_cenario6.py               # todas
    python3 experimentos/mvp-deserto/fazer_cenario6.py aguada        # só algumas
Saída: arte/<peça>.png e a peça em arte/cenario.json.
"""
import math
import random

import fazer_cenario2 as D

C, fs, r = D.C, D.fs, D.r
caixa, bola, anel, rocha, peca, tubo, falesia = D.caixa, D.bola, D.anel, D.rocha, D.peca, D.tubo, D.falesia
def curvo(nome, raiz, pts, raios, mats, lados=9): return D.curvo(nome, raiz, pts, raios, (mats,) if isinstance(mats, str) else mats, lados)


D.VELHAS = set(C.PECAS)
fs.COR.update({'oc': '#b8824e', 'oc_c': '#d8a468', 'oc_e': '#8a5a38', 'oc_f': '#6e4630', 'agua_f': '#4a94a0', 'agua_ff': '#2f6f80', 'agua_b': '#a8dcd8', 'barro_u': '#7e5636', 'barro_s': '#c08a58', 'barro_sc': '#dcae78', 'racha': '#8a5c3a',
               'junco': '#8a8a48', 'junco_c': '#b0a45c', 'junco_s': '#c0a060', 'lona_l': '#c8b48a', 'lona_le': '#9a845c', 'lona_f': '#3a2a20', 'vara': '#5e4230', 'corda_l': '#b09a66', 'manta': '#a4523c', 'manta_c': '#d8c090'})
fs.refaz_paleta()
OC = ('oc', 'oc_e', 'oc', 'oc_c', 'oc')


def pes(raiz, sem, larg, n=9):   # o que caiu lá de cima, em volta do pé
    rnd = random.Random(sem)
    for i in range(n):
        s = -1 if i % 2 else 1
        rocha('pp%d' % i, rnd.uniform(9, 24), (s * rnd.uniform(larg * 0.4, larg * 0.62), rnd.uniform(-46, 6), 5), rnd.choice(('oc', 'oc_e', 'oc_c')), raiz, (1.3, 1, 0.8), 5, sem + i)


@peca('marco_mesa', 860, 560, 430, 420, 0)
def marco_mesa(raiz):        # um monte de topo chato, que se vê de longe
    falesia('b', raiz, 560, 250, 120, 61, 0, 0, 0.12, OC, 0.1, 0.05)
    falesia('m', raiz, 420, 190, 170, 62, 10, 16, 0.1, OC, 0.12, 0.12, pe=False).location.z = 104
    falesia('l', raiz, 120, 100, 96, 63, -250, -30, 0.3, OC, 0.08, 0.1); pes(raiz, 4, 600, 13)


@peca('marco_irmas', 760, 720, 380, 590, 0)
def marco_irmas(raiz):       # três agulhas, uma mais baixa que a outra
    for k, (x, y, q, h, s) in enumerate(((-150, 26, 128, 380, 71), (24, 0, 112, 300, 73), (180, 16, 96, 200, 75))):
        falesia('a%d' % k, raiz, q, q * 0.85, h * 0.8, s, x, y, 0.5, OC, 0.1, 0)
        falesia('t%d' % k, raiz, q * 0.76, q * 0.66, h * 0.24, s + 1, x + 4, y, 0.25, OC, 0.1, 0.1, pe=False).location.z = h * 0.77
    pes(raiz, 8, 460, 11)


@peca('marco_janela', 700, 620, 350, 500, 0)
def marco_janela(raiz):      # uma parede com um buraco no meio: o vento passa por dentro
    falesia('e', raiz, 170, 130, 300, 81, -176, 0, 0.12, OC, 0.1, 0.06); falesia('d', raiz, 150, 124, 260, 82, 178, 6, 0.14, OC, 0.1, 0.06)
    falesia('c', raiz, 470, 122, 96, 83, 0, 4, 0.05, OC, 0.09, 0.2, pe=False).location.z = 226
    falesia('p', raiz, 260, 120, 46, 84, 0, 4, 0.1, OC, 0.1, 0.1); pes(raiz, 12, 520, 10)


@peca('marco_dedo', 380, 760, 190, 660, 0)
def marco_dedo(raiz):        # uma coluna só, com uma pedra equilibrada em cima
    falesia('b', raiz, 220, 150, 70, 91, 0, 0, 0.2, OC, 0.1, 0.1); falesia('d', raiz, 116, 98, 300, 92, 0, 4, 0.46, OC, 0.1, 0, pe=False).location.z = 56
    falesia('t', raiz, 170, 124, 84, 93, 12, 4, 0.2, OC, 0.08, 0.16, pe=False).location.z = 348
    pes(raiz, 16, 230, 8)


def _bacia(raiz, cor, dentro):
    rnd = random.Random(31)
    M = ((0, 0, 128, 0.5), (-108, 12, 70, 0.56), (112, -10, 78, 0.5))
    for k, (x, y, q, a) in enumerate(M): tubo('o%d' % k, q + 34, q + 36, 1, (x, y, 0.5), 'barro_s', raiz, lados=30).scale = (1, a, 1)
    for k, (x, y, q, a) in enumerate(M): tubo('b%d' % k, q + 15, q + 17, 1.4, (x, y, 1.1), cor, raiz, lados=30).scale = (1, a, 1)
    dentro(M, rnd)
    for i in range(9):
        a = i / 9 * 6.283 + rnd.uniform(-.2, .2); rocha('r%d' % i, rnd.uniform(7, 15), (math.cos(a) * 196, math.sin(a) * 84, 4), 'oc' if i % 2 else 'oc_c', raiz, (1.3, 1, 0.7), 5, i)
    return rnd


def _juncos(raiz, rnd, mats, n):
    for i in range(n):
        a = rnd.choice((rnd.uniform(0.5, 1.5), rnd.uniform(2.2, 3.3), rnd.uniform(5.9, 6.5))); x, y = math.cos(a) * rnd.uniform(140, 178), math.sin(a) * rnd.uniform(64, 78); h = rnd.uniform(26, 56)
        curvo('j%d' % i, raiz, [(x, y, 0), (x + 2, y, h * 0.5), (x + rnd.uniform(-12, 12), y, h)], [2.8, 2.2, 0.6], mats[i % len(mats)], 5)


@peca('aguada', 460, 240, 230, 136, 0)
def aguada(raiz):            # um olho de água no meio do nada
    def agua(M, rnd):
        for k, (x, y, q, a) in enumerate(M): tubo('a%d' % k, q, q, 2, (x, y, 1.8), 'agua_f', raiz, lados=30).scale = (1, a, 1)
        for k, (x, y, q, a) in enumerate(M): tubo('f%d' % k, q * 0.66, q * 0.66, 2, (x, y - 3, 2.6), 'agua_ff', raiz, lados=30).scale = (1, a * 0.9, 1)
        for i in range(9): caixa('l%d' % i, (rnd.uniform(16, 44), 2.4, 0.8), (rnd.uniform(-120, 130), rnd.uniform(-34, 34), 4.2), 'agua_b', raiz, 0.3)
    _juncos(raiz, _bacia(raiz, 'barro_u', agua), ('junco', 'junco_c', 'mata'), 44)


@peca('aguada_seca', 460, 240, 230, 136, 0)
def aguada_seca(raiz):       # a mesma, sem água: barro rachado
    def placas(M, rnd):
        for x, y, q, a in M: tubo('s%d' % x, q, q, 1.2, (x, y, 1.6), 'racha', raiz, lados=30).scale = (1, a, 1)
        for j in range(-5, 6):
            for i in range(-13, 14):
                x, y = i * 15 + (j % 2) * 7.5, j * 11.5
                if not any(((x - a) / (q - 5)) ** 2 + ((y - b) / (q * e - 4)) ** 2 < 1 for a, b, q, e in M): continue
                t = tubo('p%d_%d' % (i, j), 7.4, 8, 2.4, (x + rnd.uniform(-2, 2), y + rnd.uniform(-1.5, 1.5), 2.6), ('barro_s', 'barro_sc', 'barro_s')[(i + j) % 3], raiz, rot=(r(rnd.uniform(-7, 7)), r(rnd.uniform(-7, 7)), rnd.uniform(0, 1)), lados=6); t.scale = (1, 0.76, 1)
    _juncos(raiz, _bacia(raiz, 'barro_s', placas), ('junco_s', 'junco_c'), 20)


@peca('tenda_levar', 340, 260, 170, 200, 0)
def tenda_levar(raiz):       # duas varas, uma lona e o chão coberto: cabe nas costas e faz sombra
    caixa('mt', (150, 74, 3), (0, -4, 2), 'manta', raiz, 1, dobra=1)
    for k in (-1, 0, 1): caixa('mf%d' % k, (8, 74, 1), (k * 44, -4, 4), 'manta_c', raiz, 0.4)
    tubo('rl', 9, 9, 60, (-34, 18, 12), 'lona_l', raiz, rot=(0, r(90), 0), lados=12)
    for s in (-1, 1): tubo('v%d' % s, 3, 3, 104, (s * 82, -42, 52), 'vara', raiz, rot=(0, r(-4 * s), 0), lados=8)
    caixa('lo', (184, 104, 3), (0, 2, 68), 'lona_l', raiz, 1, rot=(r(-44), 0, 0), dobra=5)
    caixa('ab', (184, 26, 2.6), (0, -50, 99), 'lona_le', raiz, 1, rot=(r(12), 0, 0), dobra=2)
    for k in range(3): caixa('ce%d' % k, (3, 104, 1), (-60 + k * 60, 1, 70), 'lona_le', raiz, 0.3, rot=(r(-44), 0, 0))
    for s in (-1, 1): curvo('c%d' % s, raiz, [(s * 80, -42, 100), (s * 104, -62, 48), (s * 122, -76, 2)], [1.3] * 3, 'corda_l', 5); tubo('e%d' % s, 3, 2, 14, (s * 122, -76, 5), 'vara', raiz, lados=6)
    for k, x in enumerate((-84, 0, 84)): rocha('pd%d' % k, 9, (x, 42, 4), 'oc_e', raiz, (1.3, 1, 0.8), 5, k)


if __name__ == '__main__':
    D.main()
