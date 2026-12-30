"""Rahal, carreira solo (29/12/2026): os ícones das roupas únicas, dos troféus dos três bichos grandes e do dente de encaixe.

    python3 experimentos/mvp-deserto/fazer_icones4.py [ids] --saida=/pasta
Com --saida=arte grava em arte/icones e no icones.json.
"""
import json
import math
import os
import sys

import fazer_icones2 as f2
from fazer_icones2 import anel, bola, caixa, cone, cordel, fi, item, r, vazio

tubo = fi.tubo if hasattr(fi, 'tubo') else f2.tubo

NOVOS = {'denteGrande': (1, 1, ''), 'crinaAvo': (2, 2, ''), 'peleNevoa': (2, 2, ''), 'presaCinzento': (1, 3, 'deita'), 'mantoLuas': (2, 3, 'deita'), 'couroVelho': (2, 3, 'deita'),
         'perneira': (2, 2, ''), 'botasVento': (2, 2, ''), 'chapeuSal': (2, 2, '')}
fi.fs.COR.update({'so_marfim': '#ece0c0', 'so_marfim_e': '#b89a68', 'so_branco': '#e4dccb', 'so_cinza': '#b4a994', 'so_noite': '#26304e', 'so_noite_c': '#3c4a74', 'so_preto': '#23222a', 'so_mancha': '#3a3846', 'so_brasa': '#e8702a', 'so_cinzas': '#6a605a',
                  'so_casco': '#a85a3c', 'so_casco_c': '#cc8058', 'so_vento': '#4a6a8a', 'so_vento_c': '#7298b8', 'so_palha': '#d8c088', 'so_palha_c': '#efe0b4', 'so_sal': '#f6f0e4'})
fi.fs.refaz_paleta()
fi.ITENS.update({k: {'w': w, 'h': h, 'cor': None} for k, (w, h, _) in NOVOS.items()})
fi.ARMAS.update(k for k, v in NOVOS.items() if v[2] == 'deita')
# o que é igual a outro item que já ocupa o pé ou a cabeça fica de pé, como eles
for _n, _i in (('botasVento', 'botasFeltro'), ('chapeuSal', 'chapeu')):
    for _g in ('PE', 'DEPE', 'EM_PE'):
        if hasattr(fi, _g) and _i in getattr(fi, _g):
            getattr(fi, _g).add(_n)


def garra(raiz, nome, pts, r0, mat, mat2):
    """Um dente ou presa: anéis que afinam numa curva."""
    n = len(pts)
    for i, (x, y, z) in enumerate(pts):
        k = i / (n - 1)
        bola('%s%d' % (nome, i), r0 * (1 - k) ** 0.75 + 0.35, (x, y, z), mat2 if i < n * 0.22 else mat, raiz, seg=12)


@item('denteGrande')
def dente(raiz):
    pts = [(-8 + 17 * (i / 22) ** 1.5, 12 - 24 * i / 22, 4 + 2 * math.sin(i / 22 * 3.1)) for i in range(23)]
    garra(raiz, 'd', pts, 5.2, 'so_marfim', 'so_marfim_e')
    cordel(raiz, 'fio', [(-12, 13, 5), (-7, 16, 9), (-2, 13, 6)], 1.2, 'arma_couro')


@item('presaCinzento')
def presa(raiz):
    pts = [(9 * math.sin(i / 34 * 2.5), 34 - 68 * i / 34, 4) for i in range(35)]
    garra(raiz, 'p', pts, 6.4, 'so_cinza', 'so_cinzas')
    for k, (x, y) in enumerate(((5, 18), (7.5, 8), (8, -2), (6, 25))):
        caixa('brasa%d' % k, (1.4, 7, 1), (x, y, 9.2 - k * 0.7), 'so_brasa', raiz, 0.4, rot=(0, 0, r(24 - k * 17)))


@item('crinaAvo')
def crina(raiz):
    for k in range(26):
        a = -1.0 + k / 25 * 2.0
        x = 13 * math.sin(a)
        cordel(raiz, 'fio%d' % k, [(x * 0.35, -10, 3 + k % 3), (x * 0.8, 1, 5 + k % 4), (x * 1.15 + (k % 3 - 1) * 1.6, 14 + (k * 7) % 5, 2)], 1.5, ('so_branco', 'so_cinza', 'so_branco')[k % 3])
    for q in range(4):
        anel('laco%d' % q, 5.4, 1.3, (0, -9 + q * 2.0, 4), 'tinta_vermelha', raiz, rot=(r(90), 0, 0), esc=(1, 1, 0.8))
    bola('no', 3.2, (0, -13, 4), 'so_cinza', raiz)


@item('peleNevoa')
def pele(raiz):
    caixa('corpo', (25, 24, 3), (0, 1, 1.5), 'so_preto', raiz, 5, dobra=0.8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            caixa('pata%d%d' % (sx, sy), (7, 12, 2.4), (sx * 13, sy * 11, 1.4), 'so_preto', raiz, 2.6, rot=(0, 0, r(-34 * sx * sy)))
    cordel(raiz, 'cauda', [(0, 13, 2), (5, 18, 2), (12, 17, 2)], 1.8, 'so_preto')
    for k in range(17):
        a = k * 2.4
        q = 2.6 + k * 0.62
        bola('m%d' % k, 1.5, (q * math.cos(a), 1 + q * math.sin(a), 3.2), 'so_mancha', raiz, esc=(1.3, 1, 0.35), seg=8)
    bola('olho', 1.6, (0, -13.4, 3), 'so_marfim', raiz, seg=8)


@item('mantoLuas')
def manto(raiz):
    caixa('pano', (30, 40, 3), (0, 4, 1.6), 'so_noite', raiz, 4, dobra=1.0)
    caixa('ombros', (22, 10, 4), (0, -16, 2.4), 'so_noite_c', raiz, 3, dobra=0.5)
    for s in (-1, 1):
        caixa('prega%d' % s, (2, 34, 1.2), (s * 7, 6, 3.6), 'so_noite_c', raiz, 0.7, rot=(0, 0, r(4 * s)))
        caixa('barra%d' % s, (13, 2, 1.4), (s * 7.2, 23, 3.3), 'so_marfim_e', raiz, 0.5)
        bola('lua%d' % s, 3.2, (s * 4.4, -13, 5.6), 'so_marfim', raiz, esc=(1, 1, 0.45))
    bola('come', 2.6, (5.8, -14, 6.4), 'so_noite_c', raiz, esc=(1, 1, 0.45))
    for k, (x, y) in enumerate(((-10, -2), (-4, 8), (10, 2), (3, 17), (-11, 15), (11, 13), (1, -3))):
        bola('e%d' % k, 0.8, (x, y, 3.6), 'so_sal', raiz, seg=6)


@item('couroVelho')
def couro_velho(raiz):
    caixa('corpo', (24, 32, 3.4), (0, 3, 1.8), 'couro', raiz, 3, dobra=0.7)
    for s in (-1, 1):
        caixa('manga%d' % s, (9, 24, 3), (s * 15, 2, 1.6), 'cabra_e', raiz, 2.6, rot=(0, 0, r(14 * s)))
    for k in range(20):
        a = k / 19
        x = -16 + 32 * a
        bola('pelo%d' % k, 3.6, (x, -14 + abs(x) * 0.28 + (k % 3), 4), 'so_branco' if k % 3 else 'so_cinza', raiz, esc=(0.8, 1.5, 0.7), seg=10)
    for k in range(7):
        x = -9 + k * 3
        cone('dente%d' % k, 1.2, 0.1, 5, 'so_marfim', raiz, (x, -5 - abs(x) * 0.35, 5), (r(-90), 0, 0), 5)
    caixa('costura', (0.9, 24, 1), (0, 7, 3.8), 'so_marfim_e', raiz, 0.2)


@item('perneira')
def perneiras(raiz):
    for s in (-1, 1):
        for k in range(4):
            caixa('gomo%d%d' % (s, k), (10.6 - k * 0.9, 7.6, 5), (s * 7.6, -9.5 + k * 6.6, 3 + (3 - k) * 0.4), 'so_casco_c' if k % 2 else 'so_casco', raiz, 2.2, dobra=0.2)
        bola('joelho%d' % s, 4.0, (s * 7.6, -4, 6.6), 'so_marfim', raiz, esc=(1, 1, 0.55))
        for k in range(2):
            cordel(raiz, 'gancho%d%d' % (s, k), [(s * 12.8, -7 + k * 11, 5), (s * 15.4, -5 + k * 11, 5), (s * 13.6, -2 + k * 11, 5)], 0.8, 'so_marfim_e')


@item('botasVento')
def botas_vento(raiz):
    for x in (-6.4, 6.4):
        tubo('cano%d' % x, 4.6, 5.0, 17, (x, 2, 19), 'so_vento', raiz, lados=14, dobra=0.4)
        bola('pe%d' % x, 5.8, (x, -2.8, 4), 'so_vento', raiz, esc=(0.92, 1.6, 0.72))
        anel('dobra%d' % x, 4.9, 1.3, (x, 2, 19), 'so_vento_c', raiz)
        caixa('sola%d' % x, (9, 18, 1.2), (x, -3, 0.6), 'so_marfim_e', raiz, 0.5)
        s = 1 if x > 0 else -1
        for k in range(4):
            caixa('pena%d%d' % (x, k), (1.2, 2.6, 10 - k * 1.6), (x + s * (5.4 + k * 1.1), 3 + k * 1.4, 10 + k * 1.3), 'so_preto' if k % 2 else 'so_cinza', raiz, 0.5, rot=(r(-22 - k * 8), r(s * 26), 0))
        anel('tira%d' % x, 5.1, 0.7, (x, 2, 7), 'arma_couro', raiz)


@item('chapeuSal')
def chapeu_sal(raiz):
    for k in range(7):
        anel('aba%d' % k, 7.4 + k * 1.5, 1.05, (0, 0, 1.6 - k * 0.12), 'so_palha_c' if k % 2 else 'so_palha', raiz)
    for k in range(6):
        anel('copa%d' % k, 7.2 - k * 0.85 - (k > 3) * 0.9, 1.2, (0, 0, 2.4 + k * 1.6), 'so_palha' if k % 2 else 'so_palha_c', raiz)
    bola('topo', 3.6, (0, 0, 10.6), 'so_palha', raiz, esc=(1, 1, 0.4))
    anel('fita', 7.6, 0.9, (0, 0, 3.6), 'pano_azul', raiz)
    for k in range(9):
        a = k * 0.7 + 0.2
        bola('sal%d' % k, 0.9, (14 * math.cos(a), 14 * math.sin(a), 2.2), 'so_sal', raiz, seg=6)


def main():
    op = {a.split('=')[0][2:]: a.split('=')[1] for a in sys.argv[1:] if a.startswith('--') and '=' in a}
    vale = op['saida'] == 'arte'
    fi.SAIDA = fi.SAIDA if vale else op['saida']
    os.makedirs(fi.SAIDA, exist_ok=True)
    arq = os.path.join(fi.AQUI, 'arte', 'icones.json')
    for i in [a for a in sys.argv[1:] if not a.startswith('-')] or list(NOVOS):
        t = fi.de_um(i)
        if vale:
            info = json.load(open(arq))
            info[i] = t
            json.dump(info, open(arq, 'w'), indent=1)


if __name__ == '__main__':
    main()
