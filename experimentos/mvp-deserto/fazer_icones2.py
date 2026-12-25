"""Rahal: os ícones dos itens novos (docs/design/2026-12-23-itens-novos.md), no mesmo processo do fazer_icones.py.

Os itens ainda não estão no itens.js: o tamanho de cada um na mochila fica em NOVOS, aqui.

    python3 experimentos/mvp-deserto/fazer_icones2.py --saida=/tmp/x            # todos, para olhar
    python3 experimentos/mvp-deserto/fazer_icones2.py besta luneta --saida=/tmp/x
Sem --saida, nada é gravado em arte/: os desenhos definitivos só depois do sim do Caio.
"""
import json
import math
import os
import sys

import fazer_icones as fi
from fazer_icones import anel, bola, bpy, caixa, fs, item, r, tubo, vazio, Vector

# id: (largura, altura) na grade; deita: ponta para cima; roupa: gola para cima; pe: visto mais de lado
NOVOS = {
    'funda': (1, 2, ''), 'corrente': (2, 2, ''), 'escudo': (3, 3, 'deita'), 'facasGemeas': (2, 2, 'deita'), 'furador': (1, 3, 'deita'),
    'gadanha': (2, 5, 'deita'), 'soqueira': (1, 1, ''), 'arpao': (2, 5, 'deita'), 'besta': (3, 4, 'deita'), 'zarabatana': (1, 5, 'deita'), 'dardo': (1, 2, 'deita'),
    'boleadeira': (2, 2, ''), 'cajado': (1, 6, 'deita'), 'hasteRaio': (1, 6, 'deita'),
    'panoAzul': (2, 2, 'pe'), 'mascara': (2, 2, 'pe'), 'poncho': (2, 3, 'deita'), 'casacoMuda': (2, 3, 'deita'), 'aventalForja': (2, 3, 'deita'),
    'capaOleado': (2, 3, 'deita'), 'sandaliaDuna': (2, 2, ''), 'botasLastro': (2, 2, 'pe'), 'botasFeltro': (2, 2, 'pe'),
    'armacao': (3, 4, 'pe'), 'odre': (2, 3, 'pe'),
    'luneta': (1, 2, 'deita'), 'pa': (1, 4, 'deita'), 'cordaGancho': (2, 2, ''), 'gazuas': (1, 1, ''), 'algemas': (2, 1, ''), 'amarras': (1, 1, ''), 'lanternaCoberta': (1, 2, 'pe'),
    'florSal': (1, 1, 'pe'), 'muda': (1, 2, 'pe'), 'sinoBordo': (2, 2, 'pe'), 'garrafaOlho': (1, 2, 'pe'), 'chapaTurno': (1, 1, ''), 'cadernoDividas': (1, 1, ''),
    'roupaCriado': (2, 3, 'deita'), 'agulhaLinha': (1, 1, ''), 'tintaAzul': (1, 1, 'pe'), 'chaAcordar': (1, 1, 'pe'),
}
fi.ITENS.update({k: {'w': w, 'h': h, 'cor': None} for k, (w, h, _) in NOVOS.items()})
fi.ARMAS.update(k for k, v in NOVOS.items() if v[2] == 'deita')
fi.EM_PE.update(k for k, v in NOVOS.items() if v[2] == 'pe')
fs.COR.update({
    'indigo': '#2f4f8a', 'indigo_c': '#4f76b4', 'indigo_e': '#1f3560', 'muda_p': '#b6b48a', 'muda_e': '#7e8260', 'cabra': '#a4643c', 'cabra_c': '#d2a06a', 'cabra_e': '#6e3a24',
    'oleado': '#c8982e', 'oleado_e': '#8e6418', 'feltro': '#6a6a72', 'feltro_c': '#8c8c94', 'chumbo': '#5a6068', 'chumbo_c': '#7e868e', 'avental': '#5e3a26', 'avental_c': '#80543a',
    'sal_flor': '#f4f0ea', 'sal_flor_c': '#e2c8d4', 'broto': '#5e9a48', 'broto_c': '#8cc466', 'terra': '#5a3e2a', 'agua_olho': '#7ad0d4', 'vidro_g': '#a8c8bc', 'raio_az': '#8cc8f0',
    'osso_p': '#e0d4b4', 'trilho': '#7a5240', 'papel': '#d8c69c', 'tinta_p': '#1e1a18',
    'criado': '#7f8a90', 'linho': '#e4dcc8', 'linho_s': '#c4b89c', 'cha': '#8a3c1e', 'cha_c': '#b85c2c', 'esmalte': '#c8d0cc', 'linha_v': '#9c2e2a',
})
fs.METAL.update({'chumbo', 'chumbo_c', 'trilho'})
fs.refaz_paleta()


def cone(nome, r1, r2, comp, mat, raiz, pos, rot=(0, 0, 0), lados=8, esc=None, liso=False):
    bpy.ops.mesh.primitive_cone_add(vertices=lados, radius1=r1, radius2=r2, depth=comp)
    o = bpy.context.active_object
    fs._fim(o, nome, mat, raiz, pos, rot, liso=liso)
    if esc:
        o.scale = esc
    return o


def haste(raiz, nome, y0, y1, raio, mat, z=2.0, x=0.0, lados=8):
    """um cabo deitado, de y0 (ponta) a y1 (pé)"""
    tubo(nome, raio, raio, y1 - y0, (x, y1, z), mat, raiz, rot=(r(-90), 0, 0), lados=lados)


def elos(raiz, nome, pts, raio, mat):
    """corrente ou corda: um elo em cada ponto, virado para o próximo"""
    for k in range(len(pts) - 1):
        a, b = Vector(pts[k]), Vector(pts[k + 1])
        an = math.atan2(b.y - a.y, b.x - a.x)
        anel('%s%d' % (nome, k), raio, raio * 0.34, tuple((a + b) / 2), mat, raiz, rot=(r(90) if k % 2 else 0, 0, an), esc=(1.35, 0.8, 1))


def cordel(raiz, nome, pts, raio, mat):
    for k in range(len(pts) - 1):
        a, b = Vector(pts[k]), Vector(pts[k + 1])
        d = b - a
        cone('%s%d' % (nome, k), raio, raio, d.length * 1.12, mat, raiz, tuple((a + b) / 2), d.to_track_quat('Z', 'Y').to_euler(), 7, liso=True)


def roda(cx, cy, raio, g0, g1, n, z=2.0, ey=1.0):
    return [(cx + math.cos(r(g0 + (g1 - g0) * k / n)) * raio, cy + math.sin(r(g0 + (g1 - g0) * k / n)) * raio * ey, z) for k in range(n + 1)]


# ---------- armas ----------
@item('funda')
def funda(raiz):
    cordel(raiz, 'a', [(-3, 20, 1), (-6, 10, 1), (-3, 0, 1), (-5, -8, 1)], 1.0, 'arma_corda')
    cordel(raiz, 'b', [(4, 18, 1), (6, 8, 1), (4, 0, 1), (5, -8, 1)], 1.0, 'arma_corda')
    bola('bolsa', 7, (0, -11, 1.6), 'couro', raiz, esc=(1, 0.75, 0.35))
    bola('pedra', 4.6, (0, -11, 5), 'pedra_isca', raiz, esc=(1.1, 0.95, 0.9), seg=9)
    anel('dedo', 2.4, 0.8, (-3, 21, 1), 'arma_corda', raiz)


@item('corrente')
def corrente(raiz):
    elos(raiz, 'e', roda(0, 0, 13, 200, -110, 13) + roda(-1, 2, 7, 250, 40, 5, 3.4), 2.9, 'arma_metal')
    anel('grilheta', 7.0, 1.9, (-13, 13, 3), 'arma_ferrugem', raiz, rot=(r(14), 0, 0))
    caixa('fecho', (6, 4, 4.6), (-13, 5.6, 3), 'arma_escuro', raiz, 0.8)
    anel('partido', 2.8, 1.0, (15, -14, 2), 'arma_metal', raiz, rot=(0, r(40), 0))


@item('escudo')
def escudo(raiz):
    tubo('disco', 27, 28, 3.4, (0, 0, 3.4), 'arma_ferrugem', raiz, lados=32)
    anel('borda', 27, 2.6, (0, 0, 3.2), 'metal', raiz)
    anel('dentro', 17, 1.1, (0, 0, 3.8), 'arma_escuro', raiz)
    for k in range(12):
        bola('reb%d' % k, 1.5, (math.cos(r(k * 30)) * 22.4, math.sin(r(k * 30)) * 22.4, 3.8), 'arma_metal', raiz, seg=8)
    anel('volante', 9, 1.6, (0, 0, 7.4), 'metal', raiz)
    for k in range(3):
        caixa('raio%d' % k, (18, 2.2, 2), (0, 0, 7.2), 'metal', raiz, 0.6, rot=(0, 0, r(k * 60 + 15)))
    bola('cubo', 3.6, (0, 0, 7.6), 'latao', raiz, esc=(1, 1, 0.7))
    caixa('tinta', (15, 3, 0.8), (-10, 14, 3.7), 'papel', raiz, 0.2, rot=(0, 0, r(40)))


@item('facasGemeas')
def facas_gemeas(raiz):
    for s in (-1, 1):
        g = vazio('g%d' % s, (s * 3, 6, 0.6 + (s > 0) * 2.4), raiz, (0, 0, r(26 * s)))
        haste(g, 'cabo', 0, 10, 1.9, 'cabra_e')
        for k in range(3):
            anel('am%d' % k, 2.1, 0.5, (0, 2 + k * 3, 2), 'indigo_c' if k == 1 else 'arma_corda', g, rot=(r(90), 0, 0))
        anel('argola', 2.8, 0.9, (0, 13, 2), 'latao', g)
        caixa('g', (8, 2, 3), (0, -1, 2), 'latao', g, 0.5)
        seg = vazio('s0', (0, -2, 1.6), g)
        for k in range(4):
            caixa('l%d' % k, (4.6 - k * 0.8, 6.6, 1.1), (0, -3, 0), 'arma_metal', seg, 0.3)
            seg = vazio('s%d' % (k + 1), (0, -5.9, 0), seg, (0, 0, r(13 * s)))


@item('furador')
def furador(raiz):
    haste(raiz, 'cabo', 0, 13, 2.6, 'arma_couro')
    for k in range(4):
        anel('v%d' % k, 2.7, 0.6, (0, 2 + k * 3, 2), 'arma_corda', raiz, rot=(r(90), 0, 0))
    caixa('batente', (11, 3.4, 5), (0, -1.4, 2), 'trilho', raiz, 0.8)
    cone('prego', 3.2, 0.3, 34, 'arma_metal', raiz, (0, -20, 2), (r(90), r(45), 0), 4)
    bola('pomo', 3.2, (0, 14.5, 2), 'trilho', raiz)


@item('gadanha')
def gadanha(raiz):
    haste(raiz, 'cabo', -44, 48, 2.0, 'arma_madeira', x=8)
    for y in (4, 26):
        caixa('pega%d' % y, (9, 2.6, 2.8), (4, y, 3), 'arma_couro', raiz, 0.8)
    for k in range(4):
        anel('c%d' % k, 2.5, 0.7, (8, -40 + k * 2.6, 2), 'arma_corda', raiz, rot=(r(90), 0, 0))
    seg = vazio('s0', (10, -43, 2.4), raiz, (0, 0, r(70)))
    for k in range(6):
        caixa('l%d' % k, (6.4 - k * 0.9, 7.6, 1.2), (0, -3.6, 0), 'arma_metal', seg, 0.3)
        caixa('sal%d' % k, (1.4, 7.4, 1.7), (2.6 - k * 0.4, -3.6, 0), 'sal_flor', seg, 0.2)
        seg = vazio('s%d' % (k + 1), (0, -7, 0), seg, (0, 0, r(-15)))




@item('soqueira')
def soqueira(raiz):
    for k in range(4):
        anel('d%d' % k, 3.0, 1.2, (-8.4 + k * 5.6, -2 - (k in (1, 2)) * 1.4, 2), 'latao', raiz)
        cone('p%d' % k, 1.8, 0.2, 5, 'arma_metal', raiz, (-8.4 + k * 5.6, -8 - (k in (1, 2)) * 1.4, 2), (r(90), 0, 0), 6)
    caixa('palma', (20, 4.4, 3.4), (0, 5, 2), 'couro', raiz, 1.4)


@item('arpao')
def arpao(raiz):
    haste(raiz, 'cabo', -26, 48, 2.1, 'arma_madeira', x=-4)
    cone('ponta', 4.4, 0.2, 17, 'arma_metal', raiz, (-4, -40, 2), (r(90), 0, 0), 4, esc=(1, 0.45, 1))
    haste(raiz, 'ferro', -34, -24, 1.6, 'arma_escuro', x=-4)
    for s in (-1, 1):
        cone('farpa%d' % s, 1.8, 0.1, 11, 'arma_metal', raiz, (-4 + s * 4.4, -30, 2), (r(90 + 180), 0, r(24 * s)), 4)
    for k in range(4):
        anel('rolo%d' % k, 8.4 - k * 0.5, 1.2, (7, 20 - k * 0.8, 2 + k * 1.7), 'arma_corda', raiz, esc=(1, 1.15, 1))
    cordel(raiz, 'c', [(6, 11, 3), (9, 0, 2), (3, -12, 2), (-3, -22, 3)], 1.0, 'arma_corda')


@item('besta')
def besta(raiz):
    caixa('coronha', (5.4, 50, 6), (0, 12, 4), 'madeira', raiz, 1.6)
    caixa('ombro', (8, 13, 7), (0, 35, 4), 'madeira', raiz, 2)
    caixa('trilho', (2.4, 40, 1.6), (0, 4, 7.4), 'arma_escuro', raiz, 0.3)
    for s in (-1, 1):
        seg = vazio('a%d' % s, (s * 2, -13, 5), raiz, (0, 0, r(-14 * s)))
        for k in range(4):
            caixa('arco%d%d' % (s, k), (7.4, 3.6 - k * 0.4, 2.8), (s * 3.4, 0, 0), 'arma_metal', seg, 0.6)
            seg = vazio('a%d%d' % (s, k), (s * 6.6, 0, 0), seg, (0, 0, r(15 * s)))
        cordel(raiz, 'corda%d' % s, [(s * 24.5, 1.5, 6.6), (0, 13, 8.4)], 0.8, 'arma_corda')
    anel('estribo', 5, 1.2, (0, -21, 4), 'arma_escuro', raiz, esc=(1, 1.1, 1))
    haste(raiz, 'virote', -14, 12, 0.9, 'arma_corda', z=9.4)
    cone('vp', 2.0, 0.1, 6, 'arma_metal', raiz, (0, -17, 9.4), (r(90), 0, 0), 4)
    caixa('gatilho', (1.8, 9, 2), (4.4, 20, 4), 'arma_metal', raiz, 0.4, rot=(0, 0, r(20)))


@item('zarabatana')
def zarabatana(raiz):
    haste(raiz, 'cano', -46, 46, 2.3, 'capim')
    for y in (-30, -12, 8, 27):
        anel('no%d' % y, 2.7, 0.8, (0, y, 2), 'capim_claro', raiz, rot=(r(90), 0, 0))
    cone('boca', 4.4, 2.4, 7, 'cabra_e', raiz, (0, 46, 2), (r(90), 0, 0), 10, liso=True)
    for k in range(3):
        caixa('folha%d' % k, (2.6, 10, 0.8), (3 + k, -18 + k * 3, 3), 'broto' if k % 2 else 'broto_c', raiz, 0.3, rot=(0, r(10), r(24 + 18 * k)))
    for k in range(2):
        haste(raiz, 'dardo%d' % k, 12, 25, 0.6, 'arma_escuro', z=5, x=-1.4 + k * 2.4)
        bola('pluma%d' % k, 1.7, (-1.4 + k * 2.4, 25, 5), 'tinta_vermelha', raiz, seg=8)


@item('dardo')
def dardo(raiz):
    for k, (x, g) in enumerate(((-3.4, 7), (0.4, 0), (4.2, -8))):
        v = vazio('d%d' % k, (x, 0, 2 + k), raiz, (0, 0, r(g)))
        haste(v, 'pau%d' % k, -17, 9, 0.8, 'arma_escuro')
        cone('ponta%d' % k, 0.9, 0.1, 6, 'arma_metal', v, (0, -17, 2), (r(90), 0, 0), 8)
        bola('pluma%d' % k, 2.6, (0, 11, 2), 'tinta_vermelha', v, esc=(1, 1.7, 1), seg=10)


@item('boleadeira')
def boleadeira(raiz):
    for k, (x, y) in enumerate(((-12, -9), (13, -10), (1, 14))):
        cordel(raiz, 'c%d' % k, [(0, -1, 1.4), (x * 0.5 + (4 if k == 2 else 0), y * 0.45 + 3, 1.4), (x * 0.9, y * 0.9, 2.4)], 1.0, 'arma_couro')
        bola('b%d' % k, 5.4, (x, y, 4.4), 'pedra_isca', raiz, seg=14)
        for g in (0, 90):
            anel('t%d%d' % (k, g), 5.4, 0.8, (x, y, 4.4), 'arma_couro', raiz, rot=(r(70), 0, r(g + 30)))
    anel('no', 2.2, 1.1, (0, -1, 1.6), 'arma_couro', raiz)


@item('cajado')
def cajado(raiz):
    haste(raiz, 'pau', -50, 56, 2.0, 'arma_madeira')
    for k, (x, y, z) in enumerate(((0, -52, 2), (2, -57, 2), (6.4, -58, 2), (8.4, -54, 2))):
        bola('volta%d' % k, 2.7, (x, y, z), 'arma_madeira', raiz)
    for k in range(4):
        anel('am%d' % k, 2.4, 0.7, (0, -36 + k * 2.4, 2), 'pano_roxo', raiz, rot=(r(90), 0, 0))
    bola('guizo', 2.6, (6, -48, 2), 'latao', raiz)
    tubo('ponteira', 2.6, 1.6, 8, (0, 54, 2), 'arma_escuro', raiz, rot=(r(-90), 0, 0), lados=8)


@item('hasteRaio')
def haste_raio(raiz):
    haste(raiz, 'pau', -40, 56, 1.9, 'cobre_moeda')
    for y in range(-34, 50, 12):
        anel('v%d' % y, 2.3, 0.7, (0, y, 2), 'zinabre', raiz, rot=(r(90), 0, 0))
    for s in (-1, 0, 1):
        cone('dente%d' % s, 1.7, 0.1, 20 - abs(s) * 5, 'arma_metal', raiz, (s * 5, -51 + abs(s) * 3, 2), (r(90), 0, 0), 5)
    caixa('trave', (13, 3, 3), (0, -40, 2), 'latao', raiz, 0.6)
    for k, (x, y) in enumerate(((3, -28), (-3, -22), (3, -16))):
        caixa('fagulha%d' % k, (8, 1.8, 1.6), (0, y, 4.6), 'raio_c', raiz, 0.2, rot=(0, 0, r(40 if k % 2 else -40)))


# ---------- roupas ----------
@item('panoAzul')
def pano_azul(raiz):
    bola('cabeca', 13, (0, 1, 13), 'indigo', raiz, esc=(1, 1, 1.02))
    for k in range(4):
        anel('volta%d' % k, 12.6 - k * 0.8, 2.6, (0, 0.4, 13 + k * 3.4), 'indigo_c' if k % 2 else 'indigo', raiz, rot=(r(10 - k * 6), r(6 * (-1) ** k), 0))
    caixa('fresta', (17, 5, 4), (0, -10.6, 14), 'olho', raiz, 1.6)
    caixa('veu', (21, 7, 13), (0, -8.4, 5), 'indigo_c', raiz, 3, rot=(r(-8), 0, 0), dobra=0.6)
    caixa('ponta', (9, 4, 21), (12, -2, 5), 'indigo_e', raiz, 1.6, rot=(0, r(-10), 0), dobra=0.5)
    caixa('ombro', (32, 17, 6), (0, 2, -2), 'indigo', raiz, 3, dobra=0.7)


@item('mascara')
def mascara(raiz):
    bola('casca', 13, (0, 0, 13), 'cabra_e', raiz, esc=(1, 0.8, 1.05))
    for s in (-1, 1):
        tubo('aro%d' % s, 5, 5, 4, (5.6 * s, -9.6, 17), 'arma_metal', raiz, rot=(r(90), 0, 0), lados=16)
        tubo('lente%d' % s, 3.8, 3.8, 1.4, (5.6 * s, -12.9, 17), 'raio', raiz, rot=(r(90), 0, 0), lados=16)
        tubo('filtro%d' % s, 5.6, 5.0, 7, (8.6 * s, -8, 5), 'arma_escuro', raiz, rot=(r(72), 0, r(28 * s)), lados=14)
        anel('fa%d' % s, 5.2, 0.9, (8.9 * s, -9, 4.8), 'latao', raiz, rot=(r(72), 0, r(28 * s)))
    bola('bico', 5, (0, -9, 8), 'cabra_e', raiz, esc=(0.9, 1.1, 1.0))
    for k in range(3):
        caixa('gr%d' % k, (4.6, 1.2, 0.9), (0, -14.6, 6 + k * 2), 'arma_metal', raiz, 0.2)
    anel('tira', 13.2, 1.3, (0, 1, 18), 'couro', raiz, esc=(1, 0.85, 1))


@item('poncho')
def poncho(raiz):
    caixa('pano', (34, 42, 2.4), (0, 0, 1.4), 'cabra', raiz, 3, dobra=0.8)
    for k, (y, m) in enumerate(((-13, 'cabra_c'), (-9, 'cabra_e'), (9, 'cabra_e'), (13, 'cabra_c'))):
        caixa('faixa%d' % k, (34.4, 2.4, 2.8), (0, y, 1.5), m, raiz, 0.5)
    for k in range(5):
        caixa('los%d' % k, (4.4, 4.4, 2.9), (-12 + k * 6, 4, 1.5), 'cabra_c', raiz, 0.4, rot=(0, 0, r(45)))
    anel('gola', 5.4, 1.7, (0, -3, 3), 'cabra_e', raiz, esc=(1.15, 0.7, 1))
    caixa('racha', (9, 5, 3), (0, -3, 1.7), 'olho', raiz, 1.4)
    for k in range(9):
        caixa('franja%d' % k, (1.6, 6, 1.2), (-15 + k * 3.8, 23, 1), 'cabra_c', raiz, 0.4)


@item('casacoMuda')
def casaco_muda(raiz):
    fi._camisa(raiz, 'muda_p', comp=34, manga=15, larg=24)
    for y in range(8):
        for x in range(5):
            bola('esc%d%d' % (x, y), 2.7, (-9.6 + x * 4.8 + (y % 2) * 1.6 - 0.8, -10 + y * 3.6, 3.0), 'muda_e' if (x + y) % 3 == 0 else 'muda_p', raiz, esc=(1, 1.1, 0.45), seg=8)
    caixa('abre', (1.4, 30, 1.6), (0, 3, 4), 'olho', raiz, 0.3)
    for k in range(4):
        caixa('osso%d' % k, (5, 1.6, 1.4), (0, -7 + k * 6, 5), 'osso_p', raiz, 0.5)


@item('aventalForja')
def avental_forja(raiz):
    caixa('peito', (19, 17, 2.6), (0, -10, 1.6), 'avental', raiz, 2, dobra=0.3)
    caixa('saia', (30, 28, 2.6), (0, 11, 1.6), 'avental', raiz, 2.4, dobra=0.5)
    caixa('cinta', (36, 3.4, 3.4), (0, -1, 2), 'couro', raiz, 0.8)
    caixa('fivela', (6, 4.4, 1.4), (0, -1, 4.2), 'latao', raiz, 0.5)
    for s in (-1, 1):
        caixa('alca%d' % s, (3, 12, 1.6), (s * 7, -21, 1.6), 'couro', raiz, 0.5, rot=(0, 0, r(-16 * s)))
        caixa('bolso%d' % s, (10, 9, 1.4), (s * 7.4, 10, 3.4), 'avental_c', raiz, 0.8)
        for k in range(2):
            bola('reb%d%d' % (s, k), 0.9, (s * 7.4 + (k * 8 - 4), 6.6, 4.4), 'latao', raiz, seg=8)
    for k, (x, y) in enumerate(((-4, -12), (10, 20), (-11, 21), (3, 23))):
        bola('queima%d' % k, 2.0, (x, y, 2.7), 'olho', raiz, esc=(1.2, 0.9, 0.3), seg=8)


@item('capaOleado')
def capa_oleado(raiz):
    fi._camisa(raiz, 'oleado', comp=38, manga=17, larg=27)
    bola('capuz', 7.6, (0, -16, 2.4), 'oleado', raiz, esc=(1.1, 0.8, 0.6))
    bola('fundo', 5.0, (0, -14.4, 4.6), 'oleado_e', raiz, esc=(1.1, 0.8, 0.5))
    caixa('abre', (1.2, 32, 1.4), (0, 6, 4), 'oleado_e', raiz, 0.3)
    for k in range(4):
        caixa('presilha%d' % k, (6, 1.6, 1.4), (0, -5 + k * 7, 4.4), 'arma_escuro', raiz, 0.4)


@item('sandaliaDuna')
def sandalia_duna(raiz):
    for x in (-10, 10):
        tubo('sola%d' % x, 8.4, 8.4, 1.8, (x, 0, 1.8), 'capim', raiz, lados=20).scale = (1, 1.75, 1)
        a = anel('aro%d' % x, 8.4, 1.1, (x, 0, 1.6), 'cabra_e', raiz)
        a.scale = (1, 1.75, 1)
        for k in range(5):
            caixa('tr%d%d' % (x, k), (14.4 - abs(k - 2) * 2.4, 1.2, 0.8), (x, -10 + k * 5, 2.3), 'capim_claro', raiz, 0.3)
        for s in (-1, 1):
            caixa('tira%d%d' % (x, s), (1.8, 11, 1.4), (x + s * 3, -1, 3.6), 'indigo_c', raiz, 0.5, rot=(0, 0, r(32 * s)))


@item('botasLastro')
def botas_lastro(raiz):
    for x in (-7, 7):
        tubo('cano%d' % x, 5, 5.4, 15, (x, 2, 20), 'cabra_e', raiz, lados=14)
        anel('dobra%d' % x, 5, 1.2, (x, 2, 19), 'couro', raiz)
        caixa('pe%d' % x, (11, 18, 7), (x, -3, 6.4), 'couro', raiz, 3)
        caixa('sola%d' % x, (13, 21, 5), (x, -3, 2.4), 'chumbo', raiz, 0.9)
        caixa('bico%d' % x, (11.6, 6, 6), (x, -10.4, 6.6), 'chumbo_c', raiz, 2)
        for z in (11, 16):
            caixa('tira%d%d' % (x, z), (11.4, 11.6, 1.8), (x, 1.6, z), 'arma_escuro', raiz, 0.6)
            caixa('fiv%d%d' % (x, z), (3, 1.4, 2.6), (x, -4.8, z), 'latao', raiz, 0.3)


@item('botasFeltro')
def botas_feltro(raiz):
    for x in (-6, 6):
        tubo('cano%d' % x, 5, 5.2, 15, (x, 2, 18), 'feltro', raiz, lados=14, dobra=0.5)
        bola('pe%d' % x, 6.4, (x, -2.6, 4.4), 'feltro', raiz, esc=(0.95, 1.5, 0.75))
        anel('pelo%d' % x, 5.0, 1.8, (x, 2, 18), 'feltro_c', raiz)
        for k in range(3):
            anel('corda%d%d' % (x, k), 5.5, 0.6, (x, 2, 7 + k * 3.6), 'arma_corda', raiz, rot=(r(10 * (-1) ** k), 0, 0))


@item('armacao')
def armacao(raiz):
    for s in (-1, 1):
        tubo('mastro%d' % s, 1.6, 1.6, 62, (s * 15, 5, 62), 'madeira', raiz, lados=8)
        tubo('pe%d' % s, 1.4, 1.4, 17, (s * 15, 5, 3), 'madeira', raiz, rot=(r(-90), 0, 0), lados=8)
    for z in (4, 24, 44, 60):
        tubo('trave%d' % z, 1.4, 1.4, 34, (-17, 5, z), 'madeira', raiz, rot=(0, r(-90), 0), lados=8)
    caixa('caixote', (26, 15, 17), (0, -4, 12), 'madeira_clara' if 'madeira_clara' in fs.COR else 'capim', raiz, 0.8)
    for z in (7, 13, 18):
        caixa('ripa%d' % z, (26.6, 1, 1.0), (0, -11.8, z), 'arma_madeira', raiz, 0.2)
    caixa('fardo', (28, 15, 14), (0, -3, 28), 'lona_tenda', raiz, 4, dobra=0.7)
    tubo('rolo', 5.6, 5.6, 30, (15, -3, 41), 'cabra', raiz, rot=(0, r(90), 0), lados=14)
    bola('panela', 6, (9, -5, 50), 'arma_escuro', raiz, esc=(1, 1, 0.7))
    for x in (-8, 8):
        caixa('corda%d' % x, (1.4, 17, 44), (x, -3, 23), 'arma_corda', raiz, 0.6)


@item('odre')
def odre(raiz):
    bola('bojo', 13, (0, 0, 14), 'cabra', raiz, esc=(1.05, 0.72, 1.15))
    bola('alto', 9, (0, 0, 28), 'cabra', raiz, esc=(1, 0.7, 0.9))
    tubo('gargalo', 2.8, 3.4, 7, (5, -1, 41), 'cabra_e', raiz, rot=(0, r(14), 0), lados=12)
    tubo('rolha', 2.4, 2.4, 4, (6, -1, 44), 'madeira', raiz, rot=(0, r(14), 0), lados=10)
    for k in range(7):
        caixa('ponto%d' % k, (3.4, 1, 1), (-3.4, -9.4 + abs(k - 3) * 0.5, 7 + k * 3.4), 'arma_corda', raiz, 0.3, rot=(0, r(20), 0))
    for s in (-1, 1):
        caixa('alca%d' % s, (3, 2, 34), (s * 10.4, -6, 18), 'indigo', raiz, 0.7, rot=(0, r(-8 * s), 0))
    for k in range(3):
        bola('gota%d' % k, 1.1, (3 + k * 3, -9, 8 + k * 4), 'agua', raiz, seg=8)


# ---------- ferramentas e valiosas ----------
@item('luneta')
def luneta(raiz):
    for k, (y0, y1, q, m) in enumerate(((-21, -5, 5.0, 'latao'), (-5, 8, 4.0, 'cabra_e'), (8, 19, 3.1, 'latao'))):
        haste(raiz, 'cano%d' % k, y0, y1, q, m, z=5, lados=16)
        anel('aro%d' % k, q + 0.3, 0.9, (0, y0 + 1, 5), 'latao_esc', raiz, rot=(r(90), 0, 0))
    tubo('lente', 4.4, 4.4, 1, (0, -21.4, 5), 'raio_c', raiz, rot=(r(90), 0, 0), lados=16)
    anel('olho', 3.2, 0.9, (0, 19, 5), 'arma_escuro', raiz, rot=(r(90), 0, 0))


@item('pa')
def pa(raiz):
    haste(raiz, 'cabo', -12, 38, 1.9, 'arma_madeira')
    caixa('pega', (13, 3.4, 3.6), (0, 39, 2), 'arma_madeira', raiz, 1.2)
    caixa('lamina', (17, 17, 1.6), (0, -21, 2), 'arma_metal', raiz, 1.6)
    cone('bico', 8.4, 1.0, 11, 'arma_metal', raiz, (0, -34, 2), (r(90), 0, 0), 16, esc=(1, 0.1, 1))
    caixa('nervo', (2.4, 16, 2.4), (0, -19, 2.6), 'arma_escuro', raiz, 0.6)
    for s in (-1, 1):
        caixa('ombro%d' % s, (6, 2, 2.6), (s * 5.4, -12.6, 2.6), 'arma_escuro', raiz, 0.5)
        bola('terra%d' % s, 2.6, (s * 4, -29 + s, 3), 'terra', raiz, esc=(1.2, 1, 0.4), seg=8)


@item('cordaGancho')
def corda_gancho(raiz):
    for k in range(4):
        anel('rolo%d' % k, 12 - k * 0.6, 1.8, (0, 4, 1.6 + k * 2.4), 'arma_corda' if k % 2 else 'capim_claro', raiz)
    haste(raiz, 'fuste', -17, 1, 1.5, 'arma_metal', z=11)
    anel('olhal', 2.6, 0.9, (0, 2, 11), 'arma_metal', raiz)
    for g in (-62, 0, 62):
        p = [(0, -15, 11), (math.sin(r(g)) * 5, -20, 11 + (g == 0) * 4), (math.sin(r(g)) * 10, -18, 11 + (g == 0) * 7), (math.sin(r(g)) * 11.4, -12, 11 + (g == 0) * 8)]
        cordel(raiz, 'garra%d' % g, p, 1.3, 'arma_metal')
        cone('pt%d' % g, 1.7, 0.1, 5, 'arma_metal', raiz, (p[-1][0], p[-1][1] + 2, p[-1][2]), (r(-90), 0, 0), 6)


@item('amarras')
def amarras(raiz):
    """Um maço de corda dobrada, amarrado no meio."""
    for k, x in enumerate((-7.5, -2.5, 2.5, 7.5)):
        cordel(raiz, 'volta%d' % k, [(x * 1.5, -15, 3), (x, -6, 6), (x * 0.55, 0, 7), (x, 7, 6), (x * 1.5, 15, 3)], 2.3, 'arma_corda' if k % 2 else 'couro_c' if 'couro_c' in fs.COR else 'madeira')
    cordel(raiz, 'no', [(-7, -1, 9), (0, 0, 11.5), (7, 1, 9)], 3.0, 'arma_escuro')
    cordel(raiz, 'ponta', [(5, 1, 10), (11, 5, 8), (14, 1, 4)], 1.8, 'arma_escuro')


@item('gazuas')
def gazuas(raiz):
    anel('argola', 4.6, 0.9, (0, 7, 1.4), 'latao', raiz)
    for k, g in enumerate((-34, 0, 34)):
        v = vazio('v%d' % k, (0, 4, 1.2 + k * 0.9), raiz, (0, 0, r(g)))
        caixa('h%d' % k, (1.8, 18, 1.2), (0, -9, 0), 'arma_metal', v, 0.3)
        caixa('d%d' % k, (4.4, 1.8, 1.2), (1.6, -17.6 + k, 0), 'arma_metal', v, 0.3)


@item('algemas')
def algemas(raiz):
    for s in (-1, 1):
        anel('punho%d' % s, 6.4, 1.8, (s * 12, 0, 2), 'arma_metal', raiz)
        caixa('fecho%d' % s, (4.6, 5.4, 4.6), (s * 5.4, 0, 2), 'arma_ferrugem', raiz, 0.8)
    elos(raiz, 'e', [(-4, 0, 3.6), (-1.4, 1, 3.6), (1.4, 0, 3.6), (4, 1, 3.6)], 1.7, 'arma_metal')


@item('lanternaCoberta')
def lanterna_coberta(raiz):
    tubo('base', 8, 9, 4, (0, 0, 4), 'arma_escuro', raiz, lados=16)
    tubo('luz', 6, 6, 15, (0, 0, 19), 'chama', raiz, lados=14)
    for g in (60, 120, 180, 240, 300):
        caixa('folha%d' % g, (8.4, 1.4, 16), (math.sin(r(g)) * 7.2, -math.cos(r(g)) * 7.2, 11.6), 'trilho', raiz, 0.4, rot=(0, 0, r(g)))
    caixa('porta', (8.6, 1.4, 16), (10.2, -9, 11.6), 'trilho', raiz, 0.4, rot=(0, 0, r(80)))
    cone('teto', 9.4, 3, 7, 'arma_escuro', raiz, (0, 0, 23), lados=16, liso=True)
    anel('alca', 6, 0.9, (0, 0, 29), 'arma_metal', raiz, rot=(r(90), 0, 0))


@item('florSal')
def flor_sal(raiz):
    for k in range(9):
        fi._cristal(raiz, 'c%d' % k, 2.4 - (k % 3) * 0.3, 17 - (k % 3) * 3, (0, 0, 1), 'sal_flor' if k % 2 else 'sal_flor_c', 18 + (k % 3) * 22, k * 40 + 10, 5)
    fi._cristal(raiz, 'meio', 2.8, 20, (0, 0, 1), 'sal_flor', 4, 0, 6)
    bola('pe', 7, (0, 0, 0.6), 'salrosa', raiz, esc=(1.2, 1, 0.35), seg=10)


@item('muda')
def muda(raiz):
    cone('vaso', 6, 8.4, 12, 'barro_jarro', raiz, (0, 0, 6), lados=16, liso=True)
    anel('boca', 8.4, 1.3, (0, 0, 12), 'barro_jarro', raiz)
    tubo('terra', 7.4, 7.4, 1.4, (0, 0, 12.8), 'terra', raiz, lados=16)
    cordel(raiz, 'talo', [(0, 0, 12), (1, 0, 19), (-0.6, 0, 26), (0.6, 0, 33)], 0.9, 'arma_madeira')
    for k, (z, g) in enumerate(((19, 20), (22, 200), (25, -40), (28, 150), (31, 60), (34, 260))):
        bola('f%d' % k, 5.0 - k * 0.35, (math.cos(r(g)) * 5, math.sin(r(g)) * 3 - 0.6, z), 'broto_c' if k % 2 else 'broto', raiz, esc=(1.2, 0.7, 0.5), rot=(0, r(-24 * math.cos(r(g))), 0), seg=10)


@item('sinoBordo')
def sino_bordo(raiz):
    cone('saia', 14, 8.4, 17, 'bronze', raiz, (0, 0, 9), lados=24, liso=True)
    bola('topo', 8.6, (0, 0, 17), 'bronze', raiz, esc=(1, 1, 0.8))
    anel('labio', 14, 1.7, (0, 0, 1.4), 'latao', raiz)
    for z, q in ((7, 12.0), (15, 9.4)):
        anel('friso%d' % z, q, 0.8, (0, 0, z), 'latao', raiz)
    anel('argola', 4, 1.4, (0, 0, 27), 'latao', raiz, rot=(r(90), 0, 0))
    for k, (x, z) in enumerate(((-7, 6), (5, 11), (9, 4))):
        bola('zin%d' % k, 2.6, (x, -11 + z * 0.32, z), 'zinabre', raiz, esc=(1.3, 0.4, 0.8), seg=8)
    bola('badalo', 3, (0, -4, -1.4), 'arma_escuro', raiz)


@item('garrafaOlho')
def garrafa_olho(raiz):
    tubo('corpo', 7, 7.4, 20, (0, 0, 20), 'agua_olho', raiz, lados=18)
    bola('ombro', 7, (0, 0, 20), 'vidro_g', raiz, esc=(1, 1, 0.75))
    tubo('gargalo', 2.4, 3, 9, (0, 0, 33), 'vidro_g', raiz, lados=12)
    tubo('rolha', 2.6, 2.4, 4, (0, 0, 36), 'madeira', raiz, lados=10)
    caixa('brilho', (1.6, 1, 13), (-3.6, -6.4, 11), 'raio_c', raiz, 0.5)
    for k in range(3):
        anel('trama%d' % k, 7.7, 0.6, (0, 0, 3 + k * 3), 'arma_corda', raiz)


@item('chapaTurno')
def chapa_turno(raiz):
    tubo('disco', 10, 10, 2, (0, 0, 2), 'latao', raiz, lados=8)
    anel('borda', 9, 0.8, (0, 0, 2.2), 'latao_esc', raiz)
    for k, x in enumerate((-3, 0, 3)):
        caixa('n%d' % k, (1.4, 8, 1), (x, 1, 2.4), 'tinta_p', raiz, 0.2)
    bola('furo', 1.5, (0, 7.6, 2.2), 'olho', raiz, esc=(1, 1, 0.3), seg=8)


@item('cadernoDividas')
def caderno_dividas(raiz):
    caixa('folhas', (17, 21, 4), (0.6, 0, 2.6), 'papel', raiz, 0.4, rot=(0, 0, r(12)))
    for z in (0.6, 5):
        caixa('capa%d' % z, (18, 22, 1.2), (0, 0, z), 'olho' if z > 1 else 'arma_escuro', raiz, 0.6, rot=(0, 0, r(12)))
    caixa('etiqueta', (9, 6, 0.8), (0, 3, 5.7), 'papel', raiz, 0.3, rot=(0, 0, r(12)))
    caixa('tira', (3, 22.6, 6.4), (5, 1, 2.9), 'arma_ferrugem', raiz, 0.5, rot=(0, 0, r(12)))


@item('roupaCriado')
def roupa_criado(raiz):
    fi._camisa(raiz, 'criado', comp=32, manga=17, larg=24)
    caixa('peito', (17, 13, 2.4), (0, -5, 3.4), 'linho', raiz, 1.4, dobra=0.3)
    caixa('saia', (25, 22, 2.4), (0, 14, 3.4), 'linho', raiz, 2.0, dobra=0.7)
    caixa('faixa', (28, 4, 3.4), (0, 2.6, 3.8), 'linho_s', raiz, 0.9)
    caixa('bolso', (12, 8, 1.4), (0, 14, 5.2), 'linho_s', raiz, 0.8)
    for s in (-1, 1):
        caixa('alca%d' % s, (2.8, 9, 1.8), (s * 6.4, -14, 3.6), 'linho', raiz, 0.5, rot=(0, 0, r(-8 * s)))
        bola('bot%d' % s, 1.0, (s * 6.4, -9.4, 5.2), 'latao', raiz, seg=8)
    anel('gola', 5.4, 1.6, (0, -15.4, 3.4), 'linho', raiz, esc=(1.1, 0.7, 1))
    anel('argola', 2.8, 0.7, (11, 6.6, 6.4), 'latao', raiz)
    for k in range(3):
        caixa('chave%d' % k, (1.3, 6.4, 1.0), (9.6 + k * 1.8, 11.4 - abs(k - 1), 6.4), 'latao', raiz, 0.3, rot=(0, 0, r(12 - 12 * k)))


@item('agulhaLinha')
def agulha_linha(raiz):
    """Uma agulha grossa atravessada e a linha vermelha saindo do furo em voltas."""
    v = vazio('agulha', (0, 0, 5), raiz, (0, 0, r(-45)))
    tubo('corpo', 1.7, 1.7, 22, (0, -10, 0), 'arma_metal', v, rot=(r(90), 0, 0), lados=8)
    cone('ponta', 1.7, 0.1, 7, 'arma_metal', v, (0, -13.4, 0), (r(90), 0, 0), 8)
    anel('olho', 2.7, 1.2, (0, 14, 0), 'arma_metal', v, esc=(0.9, 1.4, 1))
    cordel(raiz, 'linha', [(10, 10, 6), (2, 16, 3), (-10, 12, 2), (-12, 2, 2), (-3, 1, 2), (-4, 9, 2)], 1.7, 'linha_v')


@item('chaAcordar')
def cha_acordar(raiz):
    """Caneca de ágata lascada com chá vermelho forte, folha amarga e vapor."""
    tubo('caneca', 9, 9.4, 15, (0, 0, 15), 'esmalte', raiz, lados=22)
    anel('borda', 9, 1.0, (0, 0, 15), 'indigo', raiz)
    tubo('cha', 8.2, 8.2, 0.9, (0, 0, 15.3), 'cha', raiz, lados=20)
    anel('asa', 4.6, 1.4, (10.6, 0, 8), 'esmalte', raiz, rot=(r(90), 0, 0))
    for k, (x, z) in enumerate(((-4, 4), (3, 10))):
        bola('lasca%d' % k, 1.7, (x, -8.8, z), 'arma_escuro', raiz, esc=(1.3, 0.4, 0.8), seg=8)
    for s in (-1, 1):
        cordel(raiz, 'vapor%d' % s, [(3 * s, 0, 18), (3 * s + 2.4, 0, 22), (3 * s - 1.6, 0, 26), (3 * s + 1, 0, 30)], 0.7, 'linho')


@item('tintaAzul')
def tinta_azul(raiz):
    """Vidro baixo de tinta azul, com a rolha manchada e um pingo escorrendo."""
    tubo('vidro', 9, 9.4, 13, (0, 0, 13), 'indigo', raiz, lados=20)
    bola('ombro', 9, (0, 0, 13), 'indigo_c', raiz, esc=(1, 1, 0.5))
    tubo('gargalo', 4.4, 4.8, 5, (0, 0, 20), 'vidro_g', raiz, lados=14)
    tubo('rolha', 4.4, 4, 5, (0, 0, 24), 'madeira', raiz, lados=12)
    caixa('etiqueta', (9, 1.4, 6), (0, -9, 6), 'papel', raiz, 0.4)
    bola('pingo', 2.2, (5.6, -8, 14), 'indigo_c', raiz, esc=(0.8, 0.5, 2.0), seg=8)
    bola('poca', 5, (7, -5, 0.6), 'indigo_e', raiz, esc=(1.4, 1, 0.2), seg=12)


def main():
    op = {a.split('=')[0][2:]: a.split('=')[1] for a in sys.argv[1:] if a.startswith('--') and '=' in a}
    if 'saida' not in op:
        sys.exit('diga onde gravar: --saida=/tmp/x (os desenhos definitivos esperam o sim do Caio)')
    fi.SAIDA = op['saida']
    os.makedirs(fi.SAIDA, exist_ok=True)
    fi.PX = int(op.get('px', fi.PX))
    for i in [a for a in sys.argv[1:] if not a.startswith('-')] or NOVOS:
        fi.de_um(i)


if __name__ == '__main__':
    main()
