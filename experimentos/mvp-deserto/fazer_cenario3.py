"""Rahal, mini MVP: peças das Cinzas (v59): o pátio do Forte, a Forja dos Trilhos e a Vila Queimada.

    python3 experimentos/mvp-deserto/fazer_cenario3.py               # todas
    python3 experimentos/mvp-deserto/fazer_cenario3.py fornalha      # só algumas
Saída: arte/<peça>.png e a peça em arte/cenario.json.
"""
import math
import random

import fazer_cenario2 as D

C, fs, r = D.C, D.fs, D.r
caixa, bola, anel, rocha, peca, tubo = D.caixa, D.bola, D.anel, D.rocha, D.peca, D.tubo
D.VELHAS = set(C.PECAS)
fs.COR.update({'ferro': '#5e5a5c', 'cobre': '#a8643a', 'brasa': '#e8702c', 'brasa_clara': '#ffc65a', 'tijolo': '#7a4a3c', 'tijolo_escuro': '#583430', 'trilho': '#7c665c', 'trilho_claro': '#a08a7c', 'lona_f': '#7e4a34', 'colchao': '#8a8070', 'terra_boa': '#4a3428', 'broto': '#7aa84a', 'broto_escuro': '#4e7a34'})
fs.refaz_paleta()


def trilho(nome, raiz, loc, comp, g=0, m='trilho'):
    e = fs.vazio(nome, loc, raiz, (0, 0, r(g)))
    caixa(nome + 'a', (comp, 9, 2.4), (0, 0, 1.2), m, e, 0.5); caixa(nome + 'b', (comp, 2.6, 7), (0, 0, 5.4), m, e, 0.4); caixa(nome + 'c', (comp, 5.2, 3), (0, 0, 9.8), 'trilho_claro', e, 0.8)


@peca('fornalha', 380, 430, 190, 360, 0)
def fornalha(raiz):
    """O alto-forno da Forja: tijolo preto, boca acesa, calha de ferro derretido, chaminé curta."""
    for i in range(7):
        tubo('t%d' % i, 98 - i * 7, 95 - i * 7, 28, (0, 10, 14 + i * 27), 'tijolo' if i % 2 else 'tijolo_escuro', raiz, lados=22)
    for z in (30, 98, 166):
        anel('c%d' % z, 96 - z * 0.26, 4, (0, 10, z), 'ferro_escuro', raiz)
    tubo('ch', 44, 34, 96, (0, 14, 236), 'escoria', raiz, lados=18); anel('chb', 36, 5, (0, 14, 284), 'ferrugem', raiz)
    caixa('boca_m', (92, 30, 78), (0, -76, 40), 'tijolo_escuro', raiz, 8); caixa('boca', (62, 8, 54), (0, -90, 32), 'carvao', raiz, 10)
    caixa('fogo', (52, 6, 40), (0, -92.5, 27), 'brasa', raiz, 9); caixa('fogo2', (34, 5, 24), (0, -95, 20), 'brasa_clara', raiz, 8)
    caixa('calha', (22, 46, 6), (0, -116, 5), 'ferro_escuro', raiz, 2); caixa('calha_f', (13, 45, 5), (0, -117, 7.4), 'brasa_clara', raiz, 2)
    for s in (-1, 1):
        caixa('ct%d' % s, (22, 50, 96), (s * 92, -20, 48), 'tijolo', raiz, 4)
        tubo('cano%d' % s, 9, 9, 120, (s * 96, -6, 132), 'ferrugem', raiz, rot=(0, r(-s * 34), 0), lados=12)
    rnd = random.Random(3)
    for i in range(13):
        rocha('cv%d' % i, rnd.uniform(6, 13), (rnd.choice((-1, 1)) * rnd.uniform(56, 136), rnd.uniform(-112, -74), 5), ('carvao', 'escoria')[i % 2], raiz, (1.2, 1, 0.8), 5, i)


@peca('pilha_trilhos', 330, 190, 165, 140, 0)
def pilha_trilhos(raiz):
    for x in (-84, 84):
        caixa('cal%d' % x, (13, 82, 9), (x, 0, 4.5), 'madeira_escura', raiz, 1)
    for n, (k, z) in enumerate(((6, 9), (5, 20.4), (4, 31.8), (2, 43))):
        for i in range(k):
            trilho('tr%d_%d' % (n, i), raiz, ((i * 7 + n * 11) % 13 - 6, -34 + n * 6 + i * 13.4, z), 252 - (i * 31 + n * 17) % 40, ((i + n) % 3 - 1) * 1.6, 'ferrugem' if (i + n) % 4 == 0 else 'trilho')
    trilho('solto', raiz, (30, -62, 0), 190, 9)


@peca('pilha_ferro', 190, 160, 95, 122, 0)
def pilha_ferro(raiz):      # barras de ferro prontas, no estrado, com lona por cima
    caixa('est', (136, 72, 7), (0, 0, 3.5), 'madeira_escura', raiz, 1)
    for z in range(3):
        for i in range(5 - z):
            caixa('b%d_%d' % (z, i), (30, 60, 13), (-52 + z * 13 + i * 26, 0, 14 + z * 13.6), ('ferro', 'trilho_claro', 'metal')[(i + z) % 3], raiz, 4, rot=(0, 0, r((i - 2) * 1.4)))
    caixa('lona', (62, 66, 4), (34, 6, 49), 'lona_f', raiz, 1.6, rot=(0, r(14), 0), dobra=1.6)


@peca('bigorna', 190, 170, 95, 130, 0)
def bigorna(raiz):
    tubo('toco', 28, 24, 32, (-16, 0, 16), 'madeira_escura', raiz, lados=16); anel('tc', 26, 2.6, (-16, 0, 26), 'ferro_escuro', raiz)
    caixa('b1', (26, 20, 9), (-16, 0, 36), 'ferro_escuro', raiz, 3); caixa('b2', (17, 13, 10), (-16, 0, 44), 'ferro', raiz, 3); caixa('b3', (46, 20, 12), (-18, 0, 54), 'ferro', raiz, 2.4)
    tubo('b4', 8.4, 1.4, 27, (18, 0, 55), 'metal', raiz, rot=(0, r(90), 0), lados=14)
    caixa('esp', (34, 4.6, 2.4), (-14, -2, 61.4), 'brasa', raiz, 0.8, rot=(0, 0, r(14)))
    tubo('cocho', 24, 26, 28, (56, 12, 14), 'madeira', raiz, lados=18); tubo('agua', 22, 22, 2, (56, 12, 27), 'agua' if 'agua' in fs.COR else 'metal', raiz, lados=18); anel('cc', 26, 2, (56, 12, 9), 'ferro_escuro', raiz)
    tubo('mc', 2, 2, 42, (-44, -26, 20), 'madeira', raiz, rot=(r(-26), r(14), 0), lados=8); caixa('mm', (12, 22, 12), (-50, -34, 6), 'metal', raiz, 2)


@peca('beliche', 200, 250, 100, 190, 0)
def beliche(raiz):
    for x in (-70, 70):
        for y in (-30, 30):
            tubo('p%d%d' % (x, y), 4, 4, 130, (x, y, 65), 'ferrugem', raiz, lados=8)
    for z in (26, 90):
        caixa('e%d' % z, (142, 62, 5), (0, 0, z), 'ferro_escuro', raiz, 1); caixa('c%d' % z, (134, 58, 11), (0, 0, z + 8), 'colchao', raiz, 4, dobra=1.4)
        caixa('m%d' % z, (78, 61, 8), (26, -1, z + 13), ('lona_f', 'cinza')[z > 50], raiz, 3.4, dobra=2); caixa('t%d' % z, (24, 42, 9), (-52, 0, z + 17), 'marmore_sombra', raiz, 4, dobra=1)
    for z in (30, 52, 74, 96):
        tubo('d%d' % z, 2, 2, 30, (52, -36, z), 'ferrugem', raiz, rot=(0, r(90), 0), lados=8)


@peca('cadeira_ferro', 330, 400, 165, 330, 0)
def cadeira_ferro(raiz):
    """A cadeira do Senhor da Ferrugem: trilhos fincados em leque, engrenagem no encosto, degraus de dormente. Vazia."""
    for i, (w, d) in enumerate(((236, 116), (184, 90), (140, 70))):
        caixa('deg%d' % i, (w, d, 14), (0, -8 + i * 4, 7 + i * 14), ('madeira_escura', 'escoria', 'madeira_escura')[i], raiz, 1.6, dobra=0.6)
    caixa('as', (74, 56, 28), (0, 6, 56), 'ferro_escuro', raiz, 3); caixa('al', (64, 48, 9), (0, 2, 74), 'tinta_vermelha', raiz, 4, dobra=1.4)
    for i in range(9):
        a = (i - 4) * 9
        h = 214 - abs(i - 4) * 17
        e = fs.vazio('tr%d' % i, (0, 34, 52), raiz, (0, r(a), 0))
        caixa('ta%d' % i, (8, 3, h), (0, 0, h / 2), ('trilho', 'ferrugem')[i % 2], e, 0.6); caixa('tb%d' % i, (3, 9, h), (0, -4, h / 2), 'trilho_claro' if i % 2 else 'trilho', e, 0.6)
    anel('eng', 31, 8, (0, 20, 158), 'cobre' if 'cobre' in fs.COR else 'ferrugem_clara', raiz, rot=(r(90), 0, 0))
    for k in range(10):
        a = k * math.pi / 5
        caixa('dn%d' % k, (12, 9, 12), (math.cos(a) * 41, 20, 158 + math.sin(a) * 41), 'ferrugem_clara', raiz, 1.4, rot=(0, -a, 0))
    for s in (-1, 1):
        caixa('br%d' % s, (15, 62, 11), (s * 45, 0, 94), 'trilho', raiz, 2); caixa('bp%d' % s, (11, 11, 40), (s * 45, -24, 70), 'ferro_escuro', raiz, 2)
        bola('bb%d' % s, 8, (s * 45, -30, 101), 'metal', raiz)
        tubo('to%d' % s, 4, 5, 116, (s * 104, -28, 58), 'ferro_escuro', raiz, lados=10); tubo('tc%d' % s, 9, 16, 17, (s * 104, -28, 122), 'ferrugem', raiz, lados=14)
        rocha('tf%d' % s, 10, (s * 104, -28, 134), 'brasa', raiz, (1, 1, 1.3), 5, 4 + s); rocha('tg%d' % s, 6, (s * 104, -31, 141), 'brasa_clara', raiz, (0.9, 0.9, 1.6), 5, 7 + s)


@peca('muro_rombo', 520, 330, 260, 272, 0)
def muro_rombo(raiz):
    """O mesmo muro do Forte, com uma chapa solta na base: dá para passar de quatro."""
    rnd = random.Random(2)
    for i in range(11):
        x, h = -215 + i * 43, rnd.uniform(150, 184)
        dy, m, inc = rnd.uniform(-5, 5), rnd.choice(('chapa', 'ferrugem', 'chapa', 'escoria', 'metal')), rnd.uniform(-2, 2)
        b = 62 if i in (6, 7) else 0
        caixa('c%d' % i, (45, 8, h - b), (x, dy, 84 + b / 2), m, raiz, 1, rot=(0, r(inc), 0), dobra=1)
    caixa('escuro', (84, 5, 60), (65, 6, 30), 'carvao', raiz, 1)
    caixa('solta', (44, 5, 64), (124, -22, 27), 'ferrugem', raiz, 1, rot=(r(-24), r(17), r(12)), dobra=2)
    caixa('tr128', (480, 8, 12), (0, -10, 128), 'ferro_escuro', raiz, 1); caixa('tr50', (250, 8, 12), (-114, -10, 50), 'ferro_escuro', raiz, 1); caixa('tr51', (118, 8, 12), (178, -10, 50), 'ferro_escuro', raiz, 1)
    for i in range(4):
        rocha('ent%d' % i, 7 + i * 2, (22 + i * 26, -22 - (i % 2) * 10, 4), ('escoria', 'cinza')[i % 2], raiz, (1.3, 1, 0.6), 5, i)


@peca('canteiro', 220, 130, 110, 92, 0)
def canteiro(raiz):     # terra boa num caixilho de tábua queimada: o único verde das Cinzas
    caixa('t', (156, 62, 10), (0, 0, 5), 'terra_boa', raiz, 3, dobra=1.2)
    for s in (-1, 1):
        caixa('l%d' % s, (168, 6, 15), (0, 33 * s, 7), 'madeira_escura', raiz, 1, dobra=0.8); caixa('m%d' % s, (6, 66, 15), (82 * s, 0, 7), 'carvao', raiz, 1, dobra=0.8)
    for i in range(12):
        x, y = -64 + (i % 6) * 25.6, -14 + (i // 6) * 28
        h = 9 + (i * 7) % 11
        tubo('h%d' % i, 1.3, 0.9, h, (x, y, 10 + h / 2), 'broto_escuro', raiz, lados=6)
        for s in (-1, 1):
            bola('f%d%d' % (i, s), 5.2 - (i % 3) * 0.7, (x + 4.6 * s, y - 1, 11 + h), 'broto' if (i + s) % 3 else 'broto_escuro', raiz, esc=(1.2, 0.6, 0.55))


@peca('vagoneta', 230, 200, 115, 150, 0)
def vagoneta(raiz):     # carrinho de trilho cheio de minério
    for y in (-26, 26):
        trilho('tr%d' % y, raiz, (0, y, 0), 190)
    for x in (-58, 0, 58):
        caixa('dm%d' % x, (15, 82, 5), (x, 0, 1), 'madeira_escura', raiz, 1)
    for x in (-34, 34):
        for y in (-26, 26):
            tubo('rd%d%d' % (x, y), 13, 13, 6, (x, y, 23), 'ferro_escuro', raiz, rot=(r(90), 0, 0), lados=16)
    caixa('cx', (112, 58, 46), (0, 0, 54), 'ferrugem', raiz, 3, dobra=1.4)
    for s in (-1, 1):
        caixa('fx%d' % s, (7, 62, 48), (42 * s, 0, 54), 'ferro_escuro', raiz, 1)
    caixa('bd', (120, 66, 7), (0, 0, 78), 'ferro', raiz, 2)
    rnd = random.Random(8)
    for i in range(13):
        rocha('mn%d' % i, rnd.uniform(9, 15), (rnd.uniform(-44, 44), rnd.uniform(-20, 20), 82 + rnd.uniform(0, 9)), ('escoria', 'ferrugem', 'trilho', 'carvao')[i % 4], raiz, (1.2, 1, 0.9), 5, i)


if __name__ == '__main__':
    D.main()
