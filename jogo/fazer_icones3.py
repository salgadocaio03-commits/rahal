"""Rahal, v85: os ícones das armas de longe novas (arco longo, cinto de facas, flechas de ferro e de fogo; a besta já estava no fazer_icones2).

    python3 jogo/fazer_icones3.py [ids] --saida=/pasta
Com --saida=arte grava em arte/icones e no icones.json.
"""
import json
import os
import sys

import fazer_icones2 as f2
from fazer_icones2 import anel, bola, caixa, cone, cordel, fi, haste, item, r, vazio

NOVOS = {'arco': (2, 4, 'deita'), 'arcoLongo': (2, 6, 'deita'), 'cintoFacas': (2, 2, ''), 'facaArr': (1, 2, 'deita'), 'flechaFerro': (1, 2, 'deita'), 'flechaFogo': (1, 2, 'deita'),
         'arcoChifre': (2, 4, 'deita'), 'arcoCipo': (2, 5, 'deita'), 'arcoMola': (2, 4, 'deita'), 'arcoMastro': (2, 5, 'deita'), 'arcoOsso': (2, 4, 'deita'), 'arcoEspinha': (2, 6, 'deita'), 'arcoRaio': (2, 5, 'deita')}
fi.fs.COR.update({'ba_canico': '#a8924e', 'ba_canico_c': '#ccb878', 'ba_folha': '#5e9a48', 'ba_mastro': '#8a4a30', 'ba_cabo': '#a8845a', 'ba_cobre': '#b0683a', 'ba_latao': '#e0b45c', 'ba_zin': '#5a9a86', 'ba_vidro': '#cfe8ff'})
fi.fs.refaz_paleta()
fi.ITENS.update({k: {'w': w, 'h': h, 'cor': None} for k, (w, h, _) in NOVOS.items()})
fi.ARMAS.update(k for k, v in NOVOS.items() if v[2] == 'deita')


@item('arcoLongo')
def arco_longo(raiz):
    pts = [(9, -58, 2), (4, -50, 2), (-4, -36, 2), (-9, -18, 2), (-10, 0, 2), (-9, 18, 2), (-4, 36, 2), (4, 50, 2), (9, 58, 2)]
    cordel(raiz, 'arco', pts, 2.3, 'cabra_c')
    cordel(raiz, 'dorso', [(x - 1.2, y, 3.6) for x, y, _ in pts[2:7]], 1.1, 'madeira')
    for s in (-1, 1):
        cordel(raiz, 'ponta%d' % s, [(4, 50 * s, 2.4), (10, 60 * s, 2.4)], 1.7, 'osso_p')
        for k in range(3):
            anel('am%d%d' % (s, k), 2.9, 0.7, (-6 + k * 0.7, (28 + k * 2) * s, 2), 'arma_corda', raiz, rot=(r(90), 0, 0))
    caixa('punho', (6.2, 15, 6), (-10, 0, 2.4), 'arma_couro', raiz, 1.8)
    cordel(raiz, 'corda', [(8, -55, 2), (8, 55, 2)], 0.8, 'arma_corda')


# os arcos de bioma: (meia altura, barriga, volta da ponta, grossura, cor, cor da ponta, punho)
BIO = {
    'arco': (37, 14, 5, 3.0, 'arma_madeira', 'arma_escuro', 'arma_couro'),   # o curto, de sempre: o desenho antigo saía com poucos pontos e sumia na mochila
    'arcoChifre': (37, 15, 9, 3.6, 'osso_p', 'arma_escuro', 'arma_couro'), 'arcoCipo': (46, 15, 0, 2.4, 'ba_canico', 'ba_canico_c', 'ba_folha'),
    'arcoMola': (37, 11, 0, 3.0, 'trilho', 'arma_metal', 'arma_escuro'), 'arcoMastro': (47, 12, 0, 3.0, 'ba_mastro', 'ba_cabo', 'arma_corda'),
    'arcoOsso': (37, 15, 6, 2.8, 'osso_p', 'osso_p', 'indigo_c'), 'arcoEspinha': (56, 15, 0, 2.8, 'osso_p', 'sal_flor', 'arma_couro'),
    'arcoRaio': (46, 15, 7, 2.6, 'ba_cobre', 'ba_latao', 'arma_escuro'),
}


def arco_bioma(raiz, nome):
    alto, barriga, volta, gr, cor, corp, punho = BIO[nome]
    def pt(t):                       # t de -1 a 1: a curva do arco, com a ponta virada para fora quando tem volta
        x = -barriga * 0.75 + barriga * 1.35 * abs(t) ** 1.8
        if volta and abs(t) > 0.8:
            x -= volta * ((abs(t) - 0.8) / 0.2) ** 1.5
        return (x, t * alto, 2)
    cordel(raiz, 'arco', [pt(k / 8) for k in range(-8, 9)], gr, cor)
    for s in (-1, 1):
        cordel(raiz, 'ponta%d' % s, [pt(s * k / 20) for k in (15, 17, 18.5, 20)], gr * 0.8, corp)
        for k in range(2, 8):
            x, y, z = pt(s * k / 10)
            if nome == 'arcoChifre' and k < 7:
                anel('v%d%d' % (s, k), gr + 0.4, 0.7, (x, y, 2), 'arma_couro' if k < 4 else 'cabra_c', raiz, rot=(r(90), 0, r(-18 * s)))
            if nome == 'arco' and k in (3, 7):
                anel('v%d%d' % (s, k), gr + 0.6, 1.1, (x, y, 2), 'arma_corda', raiz, rot=(r(90), 0, 0))
            if nome == 'arcoCipo':
                anel('v%d%d' % (s, k), gr + 0.4, 0.8, (x, y, 2), 'ba_canico_c', raiz, rot=(r(90), 0, r(25)))
                if k in (3, 5, 7):
                    bola('f%d%d' % (s, k), 4, (x - 4, y, 4), 'ba_folha', raiz, esc=(1.2, 0.7, 0.4), rot=(0, 0, r(30 * s)), seg=8)
            if nome == 'arcoMola' and k in (3, 5, 7):
                caixa('g%d%d' % (s, k), (gr * 3.1, 3.4, 6), (x, y, 2), 'arma_escuro', raiz, 0.5)
            if nome == 'arcoMastro' and k in (3, 4, 5, 7):
                anel('v%d%d' % (s, k), gr + 0.6, 1.2, (x, y, 2), 'latao' if k == 7 else 'arma_corda', raiz, rot=(r(90), 0, 0))
            if nome == 'arcoOsso' and k in (2, 4, 6):
                bola('n%d%d' % (s, k), gr + 1.3, (x, y, 2.4), 'osso_p', raiz, seg=10)
                anel('v%d%d' % (s, k), gr + 0.5, 1.0, (x, y + 3.4 * s, 2.4), 'indigo_c', raiz, rot=(r(90), 0, 0))
            if nome == 'arcoEspinha':
                cone('e%d%d' % (s, k), 1.5, 0.1, 8, 'sal_flor', raiz, (x - 5, y, 2.4), (0, r(-90), r(-14 * s)), 5)
            if nome == 'arcoRaio':
                for q in range(2):
                    anel('v%d%d%d' % (s, k, q), gr + 0.4, 0.7, (x, y + q * 2.3, 2), 'ba_zin' if (k + q) % 4 == 0 else 'ba_latao', raiz, rot=(r(90), 0, r(10)))
        if nome == 'arcoMola':
            cordel(raiz, 'mola%d' % s, [(pt(s * k / 10)[0] - 3.4, pt(s * k / 10)[1], 2.6) for k in (1, 3, 5, 6)], 1.7, 'arma_metal')
        if nome == 'arcoRaio':
            bola('iso%d' % s, 3, pt(s), 'ba_vidro', raiz, seg=10)
    caixa('punho', (gr * 2 + 2, 13, 6), pt(0), punho, raiz, 1.6)
    a, b = pt(-0.94), pt(0.94)
    cordel(raiz, 'corda', [a, b], 0.8, 'arma_corda')


for _n in BIO:
    item(_n)(lambda raiz, n=_n: arco_bioma(raiz, n))


def faca(raiz, nome, x, y, z, giro, comp=1.0):
    a = vazio(nome, (x, y, z), raiz, (0, 0, r(giro)))
    caixa(nome + 'l', (5.4, 20 * comp, 1.3), (0, -9 * comp, 0), 'arma_metal', a, 0.3)
    c = cone(nome + 'p', 3.8, 0.1, 9, 'arma_metal', a, (0, -23.5 * comp, 0), (r(90), 0, 0), 4)
    c.scale = (1, 0.25, 1)
    caixa(nome + 'c', (3.4, 13, 2.2), (0, 7, 0), 'arma_escuro', a, 0.5)
    anel(nome + 'a', 2.7, 0.9, (0, 16, 0), 'arma_metal', a)
    return a


@item('cintoFacas')
def cinto(raiz):
    cordel(raiz, 'cinto', [(-19, 13, 3), (-9, 17, 4), (4, 17, 4), (19, 12, 3)], 3.4, 'arma_couro')
    caixa('fivela', (6, 8, 3), (17, 13, 5.4), 'arma_metal', raiz, 0.7)
    for k, x in enumerate((-13, -2, 9)):
        caixa('bainha%d' % k, (8, 20, 4), (x, 3, 4), 'cabra_e', raiz, 1.2)
        a = vazio('fk%d' % k, (x, 1, 6), raiz)
        caixa('fl%d' % k, (5, 15, 1.4), (0, -14, 0), 'arma_metal', a, 0.3)
        c = cone('fp%d' % k, 3.5, 0.1, 6, 'arma_metal', a, (0, -23, 0), (r(90), 0, 0), 4)
        c.scale = (1, 0.25, 1)
        caixa('fc%d' % k, (3, 9, 2.4), (0, 16, 0), 'arma_escuro', a, 0.5)
        anel('fa%d' % k, 2.2, 0.8, (0, 22, 0), 'arma_metal', a)


@item('facaArr')
def faca_arr(raiz):
    faca(raiz, 'f1', -4.5, 3, 2, -8)
    faca(raiz, 'f2', 4.5, 6, 4, 9)
    cordel(raiz, 'fita', [(6, 23, 5), (9, 27, 5), (5, 31, 5)], 1.1, 'tinta_vermelha')


def flechas(raiz, ponta):
    for k in range(2):
        a = vazio('f%d' % k, ((k - 0.5) * 7, 0, 1.2 + k * 0.4), raiz, (0, 0, r((k - 0.5) * 6)))
        haste(a, 'h%d' % k, -20, 25, 0.95, 'arma_madeira', z=0)
        ponta(a, k)
        for s in (-1, 1):
            caixa('pena%d%d' % (k, s), (3.2, 11, 0.6), (s * 1.8, 19, 0), 'arma_escuro' if k else 'arma_pano', a, 0.2, rot=(0, r(60 * s), 0))
    anel('atilho', 6.5, 0.8, (0, 6, 2), 'arma_couro', raiz, rot=(r(90), 0, 0), esc=(1, 1, 0.5))


@item('flechaFerro')
def flecha_ferro(raiz):
    def ponta(a, k):
        cone('p%d' % k, 3.0, 0.1, 15, 'chumbo_c', a, (0, -28, 0), (r(90), 0, 0), 4)
        anel('pa%d' % k, 2.0, 0.9, (0, -20, 0), 'arma_metal', a, rot=(r(90), 0, 0))
    flechas(raiz, ponta)


@item('flechaFogo')
def flecha_fogo(raiz):
    def ponta(a, k):
        bola('b%d' % k, 4.6, (0, -23, 0), 'arma_pano', a, esc=(0.9, 1.25, 0.8), seg=12)
        for q in range(3):
            anel('bt%d%d' % (k, q), 4.0, 0.8, (0, -26 + q * 3, 0), 'arma_escuro', a, rot=(r(90), 0, r(12)), esc=(1, 1, 0.85))
        cone('p%d' % k, 1.7, 0.1, 6, 'arma_metal', a, (0, -31, 0), (r(90), 0, 0), 4)
        bola('br%d' % k, 1.8, (1.5, -25, 3.2), 'tinta_vermelha', a, seg=8)
        bola('bo%d' % k, 1.3, (-1.2, -21.5, 3.4), 'oleado', a, seg=8)
    flechas(raiz, ponta)


def main():
    op = {a.split('=')[0][2:]: a.split('=')[1] for a in sys.argv[1:] if a.startswith('--') and '=' in a}
    vale = op['saida'] == 'arte'
    fi.SAIDA = fi.SAIDA if vale else op['saida']
    os.makedirs(fi.SAIDA, exist_ok=True)
    arq = os.path.join(fi.AQUI, 'arte', 'icones.json')
    for i in [a for a in sys.argv[1:] if not a.startswith('-')] or list(NOVOS) + ['besta']:
        t = fi.de_um(i)
        if vale:
            info = json.load(open(arq))
            info[i] = t
            json.dump(info, open(arq, 'w'), indent=1)


if __name__ == '__main__':
    main()
