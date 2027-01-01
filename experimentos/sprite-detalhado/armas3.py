"""Rahal: as armas dos itens novos (docs/design/2026-12-23-itens-novos.md) na mão, no molde do armas2.py.

    python3 experimentos/sprite-detalhado/armas3.py escudo,corrente,costas             # em mvp-deserto/arte/armas/
    python3 experimentos/sprite-detalhado/armas3.py corrente --so=baixo --colunas=golpe2 --previa=/tmp/x
O escudo vai no antebraço esquerdo e aparece também parado, andando e correndo. A corrente muda de forma a cada quadro.
'costas' é a peça guardada nas costas (folha extras2: não mexe na extras de hoje).
"""
import math
import os
import sys
import tempfile

import bpy  # noqa: F401
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armas2 as A  # noqa: E402
import gente as N  # noqa: E402
import heroi as H  # noqa: E402
from gente import F, anel, bola, caixa, fio, r, tubo, vazio  # noqa: E402
from gente2 import cone  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

LAMINA = F.QUADROS_CLASSE['lamina']
COLUNAS = {
    'escudo': [q for q in F.QUADROS if not q.startswith('arco')],
    'corrente': LAMINA,
    'soqueira': LAMINA, 'facasGemeas': LAMINA, 'furador': F.QUADROS_CLASSE['lanca'], 'arpao': F.QUADROS_CLASSE['lanca'],
    'funda': F.QUADROS_CLASSE['clava'], 'pa': F.QUADROS_CLASSE['clava'], 'zarabatana': F.QUADROS_CLASSE['arco'],
    'boleadeira': F.QUADROS_CLASSE['clava'], 'hasteRaio': F.QUADROS_CLASSE['lanca'],
    'arcoLongo': F.QUADROS_CLASSE['arco'], 'besta': ['arco1', 'arco2', 'agachado'], 'cintoFacas': ['golpe1'],
    'costas4': ['costas_arcoChifre', 'costas_arcoCipo', 'costas_arcoMola', 'costas_arcoMastro', 'costas_arcoOsso', 'costas_arcoEspinha', 'costas_arcoRaio'],
    'costas3': ['costas_arcoLongo', 'costas_besta'],
    'costas': ['costas_escudo', 'costas_corrente', 'costas_arpao', 'costas_zarabatana', 'costas_pa', 'voa_arpao', 'voa_boleadeira', 'presa_boleadeira', 'costas_hasteRaio', 'fincada_hasteRaio'],
}
COLUNAS.update({k: F.QUADROS_CLASSE['arco'] for k in ('arcoChifre', 'arcoCipo', 'arcoMola', 'arcoMastro', 'arcoOsso', 'arcoEspinha', 'arcoRaio')})
NOVAS = {'arma_escotilha': '#8a4a30', 'arma_escot_clara': '#ac6a44', 'arma_escot_funda': '#5e2e20', 'arma_tinta': '#d8c69c',
         'arma_latao': '#c08a3a', 'arma_latao_claro': '#e0b45c', 'arma_trilho': '#7a5240', 'arma_pedra': '#8f877a', 'arma_canico': '#a8924e', 'arma_canico_claro': '#ccb878',
         'arma_folha': '#5e9a48', 'arma_indigo': '#4f76b4', 'arma_cabo_claro': '#a8845a', 'arma_terra': '#5a3e2a', 'arma_cobre': '#b0683a', 'arma_zinabre': '#5a9a86', 'arma_raio': '#cfe8ff'}


# ---------- escudo de escotilha ----------
def escudo(a):
    """A tampa de uma escotilha: chapa pintada, aro de ferro com parafusos e o volante no meio. +Z é a frente."""
    tubo('es_disco', 18.6, 19.4, 2.6, (0, 0, 1.6), 'arma_escotilha', a, lados=36)
    bola('es_barriga', 15.4, (0, 0, 1.0), 'arma_escotilha', a, esc=(1, 1, 0.2), seg=32)
    anel('es_aro', 18.8, 1.9, (0, 0, 0.6), 'arma_metal', a)
    anel('es_vinco', 13.2, 0.7, (0, 0, 2.2), 'arma_escot_funda', a)
    for k in range(12):
        x, y = math.cos(r(k * 30 + 15)) * 16.1, math.sin(r(k * 30 + 15)) * 16.1
        bola('es_p%d' % k, 1.15, (x, y, 1.9), 'arma_metal', a, seg=8)
    anel('es_vol', 7.0, 1.15, (0, 0, 6.2), 'arma_fio', a)
    for k in range(3):
        caixa('es_raio%d' % k, (13.4, 1.7, 1.5), (0, 0, 6.0), 'arma_metal', a, 0.4, rot=(0, 0, r(k * 60 + 15)))
    tubo('es_eixo', 2.0, 2.6, 4.0, (0, 0, 6.0), 'arma_ferro', a, lados=12)
    bola('es_cubo', 2.4, (0, 0, 6.6), 'arma_ouro', a, esc=(1, 1, 0.7), seg=12)
    for k, (x, y, w, g) in enumerate(((-9.5, 8.2, 7, 42), (10.4, -6.2, 5, 60), (6.8, 10.4, 4, -30))):
        caixa('es_risco%d' % k, (w, 1.0, 0.6), (x, y, 2.9), 'arma_metal', a, 0.2, rot=(0, 0, r(g)))         # pancadas que já levou
    for k in range(3):
        caixa('es_num%d' % k, (1.5, 4.4, 0.6), (-4 + k * 2.6 - 0.2, -10.6, 3.0), 'arma_tinta', a, 0.2)           # a marca do navio
    for k, (x, y, q) in enumerate(((13.6, 3.4, 2.6), (-12.8, -5.4, 3.0), (3, 13.6, 2.2))):
        bola('es_fer%d' % k, q, (x, y, 1.6), 'arma_ferrugem', a, esc=(1, 0.7, 0.42), seg=12)
    # por trás: duas travessas de madeira e as tiras do braço
    for s in (-1, 1):
        caixa('es_trav%d' % s, (30, 4.0, 1.8), (0, 7.6 * s, -1.0), 'arma_madeira', a, 0.5)
        caixa('es_tira%d' % s, (3.4, 12, 1.6), (6.4 * s, 0, -4.4), 'arma_couro', a, 0.6)


NORMAL = {'parado': (-0.86, -0.5, 0.10), 'passo': (-0.86, -0.5, 0.10), 'corre': (-0.88, -0.46, 0.08), 'bloqueio': (-0.14, -1, -0.02),
          'dano': (-0.9, -0.3, 0.3), 'agachado': (-0.55, -0.82, 0.14), 'forte1': (-1, -0.12, 0.12), 'rola': (-1, -0.2, 0.1), 'caido': (-0.42, -1, 0.05)}
GOLPE = (-0.62, -0.78, 0.10)


def poe_escudo(J, a, q):
    n = Vector(NORMAL.get(q.rstrip('12345678'), NORMAL.get(q, GOLPE))).normalized()
    cot, raiz = J['cotovelo_esq'], J['raiz']
    p = raiz.matrix_world.inverted() @ (cot.matrix_world @ Vector((0, 0, {'bloqueio': -17, 'forte1': 0}.get(q, -12))))
    if q == 'bloqueio':
        p += Vector((5, 0, 0))          # preso no antebraço erguido: cobre a mão, o ombro e o queixo
    if q == 'forte1':
        p += Vector((-1, -5, -11))      # o braço sobe e o escudo desce para o cotovelo: o rosto fica livre
    z = n
    x = Vector((0, 0, 1)).cross(z).normalized()
    a.matrix_basis = Matrix.Translation(p + n * (13 if q == 'agachado' else 10 if q.startswith('corre') else 7.5)) @ Matrix((x, z.cross(x), z)).transposed().to_4x4()


# ---------- corrente quebrada ----------
ELOS, PASSO = 13, 4.7
# por onde a corrente passa, a partir da mão (x: lado direito dele, -y: frente, z: cima); atrasada em relação ao golpe
CURVA = {
    'golpe1': [(0, 0, 0), (5, 9, 5), (10, 24, 3), (12, 36, -10), (10, 40, -26)],
    'golpe2': [(0, 0, 0), (11, -9, 3), (20, -26, 2), (18, -46, -2), (4, -60, -7)],
    'golpe3': [(0, 0, 0), (-4, -15, -1), (-18, -29, -4), (-38, -30, -10), (-54, -18, -18)],
    'golpe4': [(0, 0, 0), (-3, -7, -12), (-9, -12, -28), (-18, -14, -44), (-34, -12, -52)],
    'corteb1': [(0, 0, 0), (-11, -2, 2), (-26, 8, 0), (-36, 22, -10), (-38, 30, -26)],
    'corteb2': [(0, 0, 0), (-9, -12, 3), (-13, -30, 2), (-4, -48, -2), (12, -58, -7)],
    'corteb3': [(0, 0, 0), (8, -12, 0), (26, -22, -4), (46, -16, -10), (58, 0, -18)],
    'forte1': [(0, 0, 0), (5, 5, 12), (15, 14, 15), (25, 24, 5), (30, 30, -14)],
    'forte2': [(0, 0, 0), (0, -10, 13), (0, -28, 16), (0, -46, 4), (0, -54, -18)],
    'forte3': [(0, 0, 0), (1, -12, -6), (3, -24, -22), (1, -40, -34), (-8, -56, -36)],
    'bloqueio': [(0, 0, 0), (4, -5, -8), (7, -5, -24), (6, -2, -42), (4, 2, -60)],
}


def corrente(a):
    for k in range(ELOS):
        g = vazio('co_e%d' % k, (0, 0, 0), a)
        o = anel('co_elo%d' % k, 1.95, 0.85, (0, 0, 0), 'arma_metal' if k % 4 else 'arma_ferrugem', g, rot=(r(90), 0, 0), esc=(1, 1.65, 1))
        o.rotation_euler = (r(90), 0, 0) if k % 2 else (r(90), 0, r(90))
    g = vazio('co_ponta', (0, 0, 0), a)               # a grilheta partida: o que pesa na pancada
    for k in range(9):                                 # um aro grosso com uma falta
        an = r(-128 + k * 32)
        caixa('co_g%d' % k, (3.6, 3.9, 3.4), (math.sin(an) * 5.6, 0, -6.2 + math.cos(an) * 5.6), 'arma_ferrugem' if k % 3 else 'arma_escuro', g, 0.7, rot=(0, an, 0))
    caixa('co_fecho', (4.4, 5.2, 4.2), (0, 0, -0.8), 'arma_ferro', g, 0.7)
    bola('co_reb', 1.0, (0, -3.0, -0.8), 'arma_fio', g, seg=8)
    m = vazio('co_mao', (0, 0, 0), a)                  # duas voltas no punho e o resto pendurado
    for k in range(3):
        anel('co_v%d' % k, 4.3, 1.05, (0, 0, 2.2 - k * 2.3), 'arma_metal' if k != 1 else 'arma_ferro', m, rot=(r(8 - 8 * k), r(6 * k), 0), esc=(0.92, 1.12, 1))


def macia(ps, n=60):
    ps = [Vector(p) for p in ps]
    ps = [2 * ps[0] - ps[1]] + ps + [2 * ps[-1] - ps[-2]]
    out = []
    for i in range(1, len(ps) - 2):
        a, b, c, d = ps[i - 1:i + 3]
        for j in range(n // 4):
            t = j / (n // 4)
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [ps[-2]]


def poe_corrente(J, a, q, chao=True, pontos=None, mao=True):
    raiz = J['raiz']
    pun = raiz.matrix_world.inverted() @ J['punho_dir'].matrix_world
    ini = pun @ Vector((0, -1, -5.5)) if mao else Vector((0, 0, 0))
    ps = [ini + p for p in macia(pontos or CURVA[q])]
    if chao:
        for p in ps:
            p.z = max(p.z, 2.4)
    f = {c.name.split('.')[0]: c for c in a.children}
    if mao:
        f['co_mao'].matrix_basis = pun @ Matrix.Translation((0, -0.6, -3.4))
    else:
        f['co_mao'].scale = (0, 0, 0)
    anda, alvo, k, lugar = 0.0, 1.6, 0, []
    for p, s in zip(ps, ps[1:]):
        d = s - p
        while alvo <= anda + d.length and k <= ELOS:
            lugar.append((p + d * ((alvo - anda) / d.length), d.normalized()))
            alvo, k = alvo + PASSO, k + 1
        anda += d.length
    while len(lugar) <= ELOS:                          # a curva acabou antes: segue reto
        p, d = lugar[-1]
        lugar.append((p + d * PASSO, d))
    for i, (p, d) in enumerate(lugar[:ELOS + 1]):
        o = f['co_e%d' % i] if i < ELOS else f['co_ponta']
        o.matrix_basis = Matrix.Translation(p) @ (-d).to_track_quat('Z', 'Y').to_matrix().to_4x4()


# ---------- armas de perto ----------
def cordao(nome, a, y0, y1, n, raio, mat):
    A.cordao(nome, y0, y1, n, raio, mat, a)


def soqueira(a):
    """Um soco de latão: a barra por cima dos dedos, quatro pontas e a tira de couro na palma. No punho direito."""
    caixa('so_barra', (6.2, 9.8, 4.6), (0, -0.2, -8.8), 'arma_latao', a, 1.4)
    for k in range(4):
        y = -3.8 + k * 2.4
        bola('so_no%d' % k, 1.9, (0, y, -11.0), 'arma_latao_claro', a, seg=10)
        cone('so_p%d' % k, 1.25, 0.15, 4.2, 'arma_fio', a, (0, y, -14.0), (r(180), 0, 0), 6)
    caixa('so_couro', (5.4, 8.8, 3.6), (0, -0.3, -4.4), 'arma_couro', a, 1.0)
    anel('so_pulso', 3.9, 1.0, (0, 0, -0.4), 'arma_couro', a)
    caixa('so_fiv', (1.6, 2.4, 2.4), (4.0, 0, -0.4), 'arma_metal', a, 0.4)


def faca_curva(a, p):
    """Uma das facas gêmeas: lâmina que entorta para a frente, cabo de osso com cordão azul e argola no fim."""
    caixa(p + 'cabo', (2.6, 9, 2.9), (0, 2.4, 0), 'arma_osso', a, 0.9)
    for k in range(3):
        anel('%sam%d' % (p, k), 1.9, 0.55, (0, 0.2 + k * 2.2, 0), 'arma_indigo' if k == 1 else 'arma_corda', a, rot=(r(90), 0, 0))
    anel(p + 'arg', 2.2, 0.8, (0, 8.6, 0), 'arma_latao', a, rot=(0, r(90), 0))
    caixa(p + 'gd', (3.4, 1.9, 7.4), (0, -2.6, 0), 'arma_latao', a, 0.6)
    seg = vazio(p + 's0', (0, -3.2, 0), a)
    for k in range(4):
        w = 4.7 - k * 0.8
        caixa('%sl%d' % (p, k), (1.2, 6.8, w), (0, -3.2, 0), 'arma_metal', seg, 0.3)
        caixa('%sf%d' % (p, k), (0.8, 6.9, 0.9), (0, -3.2, -w / 2), 'arma_fio', seg, 0.2)
        seg = vazio('%ss%d' % (p, k + 1), (0, -6.0, 0), seg, (r(13), 0, 0))
    cone(p + 'pt', 1.2, 0.1, 4.4, 'arma_fio', seg, (0, -1.6, 0), (r(90), 0, 0), 4).scale = (0.5, 1, 1)


def furador(a):
    """Um prego de trilho limado, de quatro quinas, com batente de ferro e cabo de couro."""
    tubo('fu_cabo', 1.9, 2.1, 11, (0, 8, 0), 'arma_couro', a, rot=(r(-90), 0, 0), lados=10)
    cordao('fu_c', a, -1, 6, 5, 2.1, 'arma_corda')
    bola('fu_pomo', 2.9, (0, 8.6, 0), 'arma_trilho', a, seg=12)
    caixa('fu_bat', (6.4, 3.2, 8.6), (0, -3.6, 0), 'arma_trilho', a, 0.9)
    caixa('fu_bat2', (4.6, 2.2, 5.0), (0, -5.8, 0), 'arma_ferro', a, 0.6)
    cone('fu_prego', 2.9, 0.15, 27, 'arma_metal', a, (0, -19.8, 0), (r(90), r(45), 0), 4)
    for q in range(2):
        caixa('fu_fio%d' % q, (0.7, 17, 0.7), (0, -15.6, 1.9 - 3.8 * q), 'arma_fio', a, 0.2, rot=(r(5 - 10 * q), 0, 0))


# ---------- de longe ----------
def arpao(a):
    """O arpão da Baía: haste comprida, ferro com duas farpas e o cabo enrolado perto da mão."""
    tubo('ar_haste', 1.7, 1.9, 104, (0, 42, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=8)
    tubo('ar_ferro', 1.5, 1.2, 15, (0, -60, 0), 'arma_ferro', a, rot=(r(-90), 0, 0), lados=8)
    cone('ar_ponta', 4.4, 0.1, 15, 'arma_metal', a, (0, -81, 0), (r(90), 0, 0), 4).scale = (0.45, 1, 1)
    caixa('ar_fio', (0.8, 12, 1.0), (0, -80, 0), 'arma_fio', a, 0.2)
    for s in (-1, 1):
        cone('ar_farpa%d' % s, 1.7, 0.1, 11, 'arma_metal', a, (0, -68.6, 4.4 * s), (r(-90 + 24 * s), 0, 0), 4)
    for k in range(5):
        anel('ar_am%d' % k, 2.3, 0.7, (0, -56 + k * 1.7, 0), 'arma_corda', a, rot=(r(90), 0, 0))
    for y in (36, -20):
        anel('ar_an%d' % y, 2.2, 0.6, (0, y, 0), 'arma_ferro', a, rot=(r(90), 0, 0))


def cabo_do_arpao(a):
    fio('ar_cabo', [(0, -55, -1.6), (1.4, -44, -5), (1.0, -30, -7), (0.6, -17, -4.4), (0, -10, -2.6)], 0.8, 'arma_corda', a)
    for k in range(4):
        anel('ar_rolo%d' % k, 6.4 - k * 0.4, 1.0, (0.6 - k * 0.9, 15 + k * 0.7, -5.6), 'arma_corda' if k % 2 else 'arma_pano', a, rot=(r(8 * k), r(90), 0), esc=(1.2, 1, 1))


def zarabatana(a):
    """Caniço comprido com nós, bocal de couro, folhas e dois dardos presos. O bocal fica em y = 0, a ponta em -Y."""
    tubo('za_cano', 1.6, 1.9, 78, (0, 0, 0), 'arma_canico', a, rot=(r(-90), 0, 0), lados=10)
    for y in (-14, -30, -46, -62, -77):
        anel('za_no%d' % -y, 1.9, 0.6, (0, y, 0), 'arma_canico_claro', a, rot=(r(90), 0, 0))
    cone('za_boca', 1.9, 3.0, 5, 'arma_couro', a, (0, 0.6, 0), (r(-90), 0, 0), 12, True)
    for k in range(4):
        anel('za_am%d' % k, 2.0, 0.6, (0, -34 - k * 1.5, 0), 'arma_corda' if k % 2 else 'arma_verm', a, rot=(r(90), 0, 0))
    for k in range(3):
        caixa('za_folha%d' % k, (1.8, 0.7, 7.6), (1.4 * (k - 1), -41 + k * 1.6, -4.6), 'arma_folha', a, 0.3, rot=(r(16 - 14 * k), r(14 * (k - 1)), 0))
    for k in range(2):
        tubo('za_dardo%d' % k, 0.5, 0.5, 11, (1.6 - 3.2 * k, -20, 2.0), 'arma_escuro', a, rot=(r(-90), 0, 0), lados=6)
        bola('za_pluma%d' % k, 1.4, (1.6 - 3.2 * k, -20, 2.0), 'arma_verm', a, seg=8)


def pa(a):
    """A pá do Seu Lauro: cabo de madeira com pega, folha de ferro gasta com terra na ponta."""
    tubo('pa_cabo', 1.7, 1.9, 44, (0, 14, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=8)
    caixa('pa_pega', (9.4, 2.4, 2.6), (0, 14.6, 0), 'arma_cabo_claro', a, 0.9)
    tubo('pa_colo', 2.4, 2.0, 11, (0, -26, 0), 'arma_ferro', a, rot=(r(-90), 0, 0), lados=10)
    caixa('pa_folha', (13.4, 13, 1.8), (0, -41, 0), 'arma_metal', a, 0.8, rot=(r(-6), 0, 0))
    c = cone('pa_bico', 6.7, 0.8, 8, 'arma_metal', a, (0, -51, 0.6), (r(84), 0, 0), 16)
    c.scale = (1, 0.14, 1)
    caixa('pa_nervo', (2.0, 12, 2.6), (0, -39.4, 0.4), 'arma_ferro', a, 0.6)
    for s in (-1, 1):
        caixa('pa_ombro%d' % s, (5, 1.8, 2.6), (4.2 * s, -34.6, 0), 'arma_ferro', a, 0.5)
        bola('pa_terra%d' % s, 2.2, (3.2 * s, -49 + s, 0.9), 'arma_terra', a, esc=(1.2, 1, 0.5), seg=8)


# a funda: duas tiras da mão até a bolsa (na pancada1 gira por cima da cabeça, na pancada2 uma ponta solta e a pedra já foi)
FUNDA = {
    'pancada1': [(0, 0, 0), (7, 0, 16), (17, -3, 29), (29, -5, 36)],
    'pancada2': [(0, 0, 0), (1, -12, 4), (0, -26, 2), (-2, -38, -6)],
    'pancada3': [(0, 0, 0), (-1, -8, -8), (-3, -13, -20), (-6, -14, -32)],
    'bloqueio': [(0, 0, 0), (2, -2, -9), (3, -2, -20), (3, -1, -30)],
}


def poe_funda(J, a, q):
    for o in list(a.children_recursive):
        bpy.data.objects.remove(o)
    pun = J['raiz'].matrix_world.inverted() @ J['punho_dir'].matrix_world
    ini = pun @ Vector((0, -1, -6))
    ps = [ini + Vector(p) for p in FUNDA[q]]
    d = (ps[-1] - ps[-2]).normalized()
    lado = d.cross(Vector((0, 0, 1))).normalized()
    fim, solta = ps[-1], q == 'pancada2'
    for s in (-1, 1):
        if solta and s > 0:                 # a tira que os dedos largaram balança atrás da bolsa
            pts = [fim + d * 2 + lado * 3, fim + d * 9 + Vector((3, 0, 3)), fim + d * 15 + Vector((8, 0, 0)), fim + d * 20 + Vector((9, 0, -7))]
        else:
            pts = [ps[0], ps[1] + lado * 1.6 * s, ps[2] + lado * 2.6 * s, ps[3] + lado * 3.4 * s]
        fio('fd_t%d' % s, [tuple(p) for p in pts], 0.95, 'arma_corda', a)
    b = vazio('fd_b', (0, 0, 0), a)
    b.matrix_basis = Matrix.Translation(fim + d * 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    bola('fd_bolsa', 5.0, (0, 0, 0), 'arma_couro', b, esc=(1.15, 0.8, 0.6))
    if not solta:
        bola('fd_pedra', 3.7, (0, 0, -1.2 if q != 'pancada1' else 0.4), 'arma_pedra', b, esc=(1.1, 1, 0.95), seg=9)
    p = vazio('fd_p', (0, 0, 0), a)
    p.matrix_basis = pun
    anel('fd_dedo', 3.4, 0.9, (0, -0.4, -6), 'arma_corda', p)


def pedra_amarrada(nome, a, p, raio=4.6):
    bola(nome, raio, p, 'arma_pedra', a, seg=14)
    for g in (0, 90):
        anel('%s_t%d' % (nome, g), raio, 0.45, p, 'arma_indigo', a, rot=(r(70), 0, r(g + 30)))


# boleadeiras: a mão segura o nó e as três pedras giram (onde cada uma está, a partir da mão)
BOLAS = {
    'pancada1': [(26, -8, 30), (-20, 4, 34), (8, 20, 38)],
    'pancada2': [(6, -30, 0), (-9, -36, -6), (1, -42, 6)],
    'pancada3': [(5, -10, -26), (-6, -8, -31), (0, -15, -35)],
    'bloqueio': [(5, -3, -25), (-4, -4, -31), (2, 2, -36)],
}


def poe_boleadeira(J, a, q):
    for o in list(a.children_recursive):
        bpy.data.objects.remove(o)
    pun = J['raiz'].matrix_world.inverted() @ J['punho_dir'].matrix_world
    ini = pun @ Vector((0, -1, -6))
    bola('bo_no', 2.0, tuple(ini), 'arma_indigo', a, seg=8)
    for k, d in enumerate(BOLAS[q]):
        fim = ini + Vector(d)
        meio = ini + Vector(d) * 0.5 + Vector((0, 0, 4 if q in ('pancada1', 'pancada2') else 0))
        fio('bo_c%d' % k, [tuple(ini), tuple(meio), tuple(fim)], 0.9, 'arma_couro', a)
        pedra_amarrada('bo_p%d' % k, a, tuple(fim))


def boleadeira_no_ar(a):
    bola('bv_no', 2.2, (0, 0, 0), 'arma_indigo', a, seg=8)
    for k in range(3):
        g = r(20 + 120 * k)
        fio('bv_c%d' % k, [(0, 0, 0), (math.cos(g + 0.5) * 12, math.sin(g + 0.5) * 12, 1), (math.cos(g) * 24, math.sin(g) * 24, 0)], 0.9, 'arma_couro', a)
        pedra_amarrada('bv_p%d' % k, a, (math.cos(g) * 24, math.sin(g) * 24, 0))


def boleadeira_presa(a):
    """Enrolada nas canelas de quem caiu nela."""
    for k, z in enumerate((-3, 0, 3.4)):
        anel('bp_v%d' % k, 13.6, 0.95, (0, 0, z), 'arma_couro', a, rot=(r(8 - 8 * k), r(7 * k - 7), 0), esc=(1.25, 0.72, 1))
    for k, p in enumerate(((-13, -9, -7), (6, -13, -3), (17, 3, -6))):
        pedra_amarrada('bp_p%d' % k, a, p)


def haste_raio(a):
    """Vara de cobre torcido com zinabre, travessa de latão e três dentes na ponta. Uma lança ruim que chama o raio."""
    tubo('hr_vara', 1.7, 1.9, 122, (0, 42, 0), 'arma_cobre', a, rot=(r(-90), 0, 0), lados=8)
    for k in range(9):
        anel('hr_v%d' % k, 2.1, 0.75, (0, 34 - k * 12, 0), 'arma_zinabre' if k % 3 else 'arma_latao', a, rot=(r(90 + 12 * (-1) ** k), 0, 0))
    caixa('hr_trava', (3, 3, 17), (0, -74, 0), 'arma_latao', a, 0.7)
    for s in (-1, 0, 1):
        cone('hr_d%d' % s, 1.7, 0.1, 21 - abs(s) * 5, 'arma_metal', a, (0, -86 + abs(s) * 3, s * 7), (r(90), 0, 0), 6)
    for s in (-1, 1):
        bola('hr_i%d' % s, 2.2, (0, -74, 9.4 * s), 'arma_latao_claro', a, seg=10)
    fio('hr_fio', [(0, -70, 2), (3, -56, 3), (-2.6, -44, 2), (2.4, -32, 2), (0, -20, 1)], 0.65, 'arma_latao_claro', a)


# ---------- v85: arco longo, besta e facas de arremesso ----------
def arco_longo(a):
    """Arco de corpo inteiro: madeira clara, pontas de chifre viradas para fora, punho enrolado de couro."""
    pontas = []
    for s in (-1, 1):
        j = vazio('al_b%d' % s, (0, 0, 0), a, (r(-90 * s), 0, 0))
        for k, (comp, curva) in enumerate(((17, 13), (16, 15), (15, 16), (9, -34))):
            tubo('al_s%d_%d' % (s, k), 1.75 - k * 0.3, 1.5 - k * 0.3, comp + 1, (0, 0, 0), 'arma_osso' if k == 3 else 'arma_cabo_claro', j, rot=(r(180), 0, 0), lados=8)
            if k in (1, 2):
                for q in (0, 1.6):
                    anel('al_am%d%d%d' % (s, k, q > 0), 1.9 - k * 0.2, 0.5, (0, 0, q + 1), 'arma_corda', j)
            j = vazio('al_j%d_%d' % (s, k), (0, 0, comp), j, (r(curva * s), 0, 0))
            if k == 2:
                pontas.append(j)
    caixa('al_punho', (3.6, 11, 3.6), (0, 0, 0), 'arma_couro', a, 0.8, rot=(r(90), 0, 0))
    for k in range(3):
        anel('al_p%d' % k, 2.5, 0.6, (0, 0, -4 + k * 4), 'arma_escuro', a)
    bpy.context.view_layer.update()
    inv = a.matrix_world.inverted()
    p1, p2 = [inv @ j.matrix_world.translation for j in pontas]
    meio = (p1 + p2) / 2 + Vector((0, 0, 0))
    lado = Vector((0, 0, 1)) if abs((p2 - p1).normalized().z) < 0.5 else Vector((0, 1, 0))
    a['p'] = [*p1, *p2, *meio, *lado]


# v85: um arco por bioma. seg: (comprimento, curva) de cada pedaço do punho à ponta; mats: a cor de cada pedaço
ARCOS = {
    'arcoChifre': dict(seg=((10, 20), (11, 26), (10, 14), (8, -62)), mats=('arma_escuro', 'arma_osso', 'arma_osso', 'arma_escuro'), raio=2.7, fino=0.42, punho='arma_couro'),       # Cânions
    'arcoCipo': dict(seg=((13, 10), (12, 17), (12, 14), (9, 20)), mats=('arma_canico',) * 4, raio=1.5, fino=0.2, punho='arma_folha'),                                              # Verde
    'arcoMola': dict(seg=((12, 6), (12, 14), (11, 20)), mats=('arma_ferro', 'arma_trilho', 'arma_metal'), raio=1.9, fino=0.3, punho='arma_escuro'),                             # Cinzas
    'arcoMastro': dict(seg=((15, 8), (14, 14), (13, 20)), mats=('arma_escotilha', 'arma_cabo_claro', 'arma_escotilha'), raio=2.1, fino=0.35, punho='arma_corda'),                # Baía
    'arcoOsso': dict(seg=((9, 24), (10, 20), (9, 10), (7, -40)), mats=('arma_osso',) * 4, raio=1.9, fino=0.3, punho='arma_indigo'),                                              # Dunas
    'arcoEspinha': dict(seg=((18, 9), (17, 12), (16, 14), (11, 10)), mats=('arma_chapeu_claro', 'arma_osso', 'arma_fio', 'arma_brilho'), raio=1.8, fino=0.34, punho='arma_couro'),  # Sal Branco
    'arcoRaio': dict(seg=((14, 10), (13, 18), (12, 18), (8, -46)), mats=('arma_cobre', 'arma_cobre', 'arma_latao', 'arma_latao_claro'), raio=1.7, fino=0.25, punho='arma_escuro'),  # Tempestade
}


def arco_bioma(a, nome):
    e, pontas = ARCOS[nome], []
    n = len(e['seg'])
    for s in (-1, 1):
        j = vazio('ab_b%d' % s, (0, 0, 0), a, (r(-90 * s), 0, 0))
        for k, (comp, curva) in enumerate(e['seg']):
            ra = e['raio'] - k * e['fino']
            tubo('ab_s%d_%d' % (s, k), ra, max(0.6, ra - e['fino'] * 0.8), comp + 1, (0, 0, 0), e['mats'][k], j, rot=(r(180), 0, 0), lados=8)
            if nome == 'arcoChifre' and k < 3:
                for q in range(3):
                    anel('ab_v%d%d%d' % (s, k, q), ra + 0.25, 0.42, (0, 0, 2 + q * 3.2), 'arma_couro' if k == 0 else 'arma_cabo_claro', j)
            if nome == 'arcoCipo':
                for q in range(2):
                    anel('ab_v%d%d%d' % (s, k, q), ra + 0.4, 0.6, (0, 0, 2 + q * 6), 'arma_canico_claro', j, rot=(r(35), 0, 0))
                if k in (1, 2):
                    for q in (-1, 1):
                        bola('ab_f%d%d%d' % (s, k, q), 2.5, (2.6 * q, -2, 6 + q * 2), 'arma_folha', j, esc=(0.9, 0.35, 1.5), seg=8)
            if nome == 'arcoMola' and k < 2:            # a segunda folha da mola, mais curta, presa por cima
                caixa('ab_m%d%d' % (s, k), (3.4, 1.7, comp * 0.92), (0, -2.0, comp / 2), 'arma_metal' if k == 0 else 'arma_ferrugem', j, 0.3)
                anel('ab_g%d%d' % (s, k), 2.9, 0.8, (0, -0.8, comp - 1), 'arma_escuro', j)
            if nome == 'arcoMastro':
                anel('ab_v%d%d' % (s, k), ra + 0.5, 0.8, (0, 0, comp - 1), 'arma_latao', j)
                if k == 1:
                    for q in range(4):
                        anel('ab_c%d%d' % (s, q), ra + 0.3, 0.5, (0, 0, 2 + q * 1.5), 'arma_corda', j)
            if nome == 'arcoOsso':
                bola('ab_no%d%d' % (s, k), ra + 0.9, (0, 0, 0.5), 'arma_osso', j, seg=10)
                if k in (1, 2):
                    anel('ab_v%d%d' % (s, k), ra + 0.3, 0.7, (0, 0, 5), 'arma_indigo', j)
            if nome == 'arcoEspinha':                    # os espinhos do Nada-sal ficaram para fora
                for q in range(2 if k < 3 else 1):
                    cone('ab_e%d%d%d' % (s, k, q), 1.1, 0.1, 6 - k, 'arma_fio', j, (0, -3.2, 4 + q * 8), (r(66), 0, 0), 5)
            if nome == 'arcoRaio':
                for q in range(int(comp // 3)):
                    anel('ab_v%d%d%d' % (s, k, q), ra + 0.35, 0.4, (0, 0, 1 + q * 3), 'arma_latao_claro' if (q + k) % 3 else 'arma_zinabre', j, rot=(r(14), 0, 0))
            j = vazio('ab_j%d_%d' % (s, k), (0, 0, comp), j, (r(curva * s), 0, 0))
            if k == min(2, n - 1):
                pontas.append(j)
        if nome == 'arcoRaio':
            bola('ab_iso%d' % s, 2.1, (0, 0, 0.4), 'arma_brilho', j, seg=10)
        if nome == 'arcoCipo':
            bola('ab_no%d' % s, 1.9, (0, 0, 0), 'arma_canico_claro', j, seg=8)
    caixa('ab_punho', (3.4, 9, 3.6), (0, 0, 0), e['punho'], a, 0.9)
    for k in (-1, 1):
        anel('ab_pa%d' % k, 2.5, 0.6, (0, 3.6 * k, 0), 'arma_escuro' if e['punho'] != 'arma_escuro' else 'arma_verm', a, rot=(r(90), 0, 0))
    bpy.context.view_layer.update()
    inv = a.matrix_world.inverted()
    p1, p2 = [inv @ j.matrix_world.translation for j in pontas]
    a['p'] = [*p1, *p2]


def poe_arco_longo(J, a, q):
    """Corda reta, ou puxada até a mão direita com a flecha no meio."""
    for o in [o for o in a.children_recursive if o.name.startswith('alc_')]:
        bpy.data.objects.remove(o)
    v = list(a['p'])
    p1, p2 = Vector(v[:3]), Vector(v[3:6])
    bpy.context.view_layer.update()
    inv = a.matrix_world.inverted()
    if q != 'arco1':
        return fio('alc_c', [tuple(p1), tuple(p2)], 0.55, 'arma_corda', a)
    mao = inv @ (J['punho_dir'].matrix_world @ Vector((0, 0, -5)))
    fio('alc_c1', [tuple(p1), tuple(mao)], 0.55, 'arma_corda', a)
    fio('alc_c2', [tuple(mao), tuple(p2)], 0.55, 'arma_corda', a)
    d = -mao.normalized()
    pt = d * 9
    fio('alc_h', [tuple(mao - d * 2), tuple(pt)], 0.85, 'arma_madeira', a)
    cone('alc_pt', 1.9, 0.1, 6, 'arma_fio', a, tuple(pt + d * 3), tuple(d.to_track_quat('Z', 'Y').to_euler()), 4)
    fio('alc_pn', [tuple(mao + d * 1), tuple(mao + d * 8)], 1.7, 'arma_verm', a)


def besta(a):
    """Besta de oficina: coronha de madeira, arco de mola de caminhão, estribo na frente. O ombro fica em y = 6, a frente em -Y."""
    caixa('be_cor', (4.2, 46, 4.6), (0, -20, 0), 'arma_madeira', a, 1.2)
    caixa('be_omb', (5, 13, 8.4), (0, 3, -2), 'arma_cabo_claro', a, 1.8)
    caixa('be_tri', (1.8, 38, 1.4), (0, -21, 2.8), 'arma_escuro', a, 0.3)
    caixa('be_cab', (7, 6, 6), (0, -41, 0), 'arma_ferro', a, 0.9)
    for s in (-1, 1):
        ps = [(0, -42, 1), (8 * s, -42.6, 1), (16 * s, -40, 1), (23 * s, -34.5, 1)]
        fio('be_a%d' % s, ps, 1.75, 'arma_metal', a)
        fio('be_a2%d' % s, [(0, -40.4, 1), (7 * s, -40.6, 1), (12 * s, -39.4, 1)], 1.3, 'arma_trilho', a)
        bola('be_pt%d' % s, 1.9, (23 * s, -34.5, 1), 'arma_ferro', a, seg=10)
        bola('be_reb%d' % s, 1.0, (3.6 * s, -41, 2), 'arma_ouro', a, seg=8)
    anel('be_est', 4.6, 1.0, (0, -48, 0), 'arma_ferro', a, esc=(1, 1.1, 1))
    caixa('be_gat', (1.2, 7, 1.4), (0, -4, -4.6), 'arma_metal', a, 0.3, rot=(r(28), 0, 0))
    bola('be_noz', 1.8, (0, -8, 3.4), 'arma_ouro', a, seg=10)


def poe_besta(J, a, q):
    for o in [o for o in a.children_recursive if o.name.startswith('bec_')]:
        bpy.data.objects.remove(o)
    inv = J['raiz'].matrix_world.inverted()
    e, d = [inv @ (J['punho_' + m].matrix_world @ Vector((0, 0, -5))) for m in ('esq', 'dir')]
    if q == 'agachado':        # arma a corda: a frente da besta apoiada no chão, as duas mãos puxando
        p = (e + d) / 2 + Vector((0, -4, 2))
        eixo = Vector((0, -0.42, -1)).normalized()
    else:
        p = inv @ (J['cabeca'].matrix_world @ Vector((9, -4, -15)))
        eixo = (e - p).normalized()
    a.matrix_basis = Matrix.Translation(p) @ (-eixo).to_track_quat('Y', 'Z').to_matrix().to_4x4()
    y = {'arco1': -9, 'arco2': -33, 'agachado': -20}.get(q, -33)
    for s in (-1, 1):
        fio('bec_%d' % s, [(23 * s, -34.5, 1), (0.6 * s, y, 3.4)], 0.6, 'arma_corda', a)
    if q == 'arco1':
        fio('bec_v', [(0, -10, 4.4), (0, -44, 4.4)], 0.95, 'arma_canico_claro', a)
        cone('bec_p', 2.0, 0.1, 6, 'arma_fio', a, (0, -47, 4.4), (r(90), 0, 0), 4)
        caixa('bec_n', (4.4, 6, 0.8), (0, -14, 4.6), 'arma_verm', a, 0.2)


def faca_arremesso(a):
    """Uma chapa só, sem guarda, argola no fim e uma fita vermelha."""
    caixa('fa_cabo', (1.4, 8, 2.6), (0, 1.5, 0), 'arma_ferro', a, 0.3)
    anel('fa_arg', 1.9, 0.6, (0, 7, 0), 'arma_ferro', a, rot=(0, r(90), 0))
    caixa('fa_lam', (1.1, 11, 4.2), (0, -8, 0), 'arma_metal', a, 0.3)
    caixa('fa_fio', (0.8, 10, 1.0), (0, -8, -2.2), 'arma_fio', a, 0.2)
    c = cone('fa_pt', 2.4, 0.1, 6, 'arma_fio', a, (0, -16, 0), (r(90), 0, 0), 4)
    c.scale = (0.4, 1, 1)
    fio('fa_fita', [(0, 8.4, 0), (1, 12, -2), (-1, 15, -5)], 0.9, 'arma_verm', a)


def costas4(J):
    D = {}
    for nome in ARCOS:
        a = D['costas_' + nome] = vazio('ex4_' + nome, (0, 40, 24), J['tronco'], (r(90), r(28), 0))
        arco_bioma(a, nome)
        poe_arco_longo(J, a, None)
    return D


def costas3(J):
    tr, D = J['tronco'], {}
    a = D['costas_arcoLongo'] = vazio('ex3_al', (0, 44, 22), tr, (r(90), r(28), 0))
    arco_longo(a)
    poe_arco_longo(J, a, None)
    a = D['costas_besta'] = vazio('ex3_be', (0, 30, 54), tr, (r(64), 0, r(24)))
    besta(a)
    for s in (-1, 1):
        fio('bes_%d' % s, [(23 * s, -34.5, 1), (0, -33, 3.4)], 0.6, 'arma_corda', a)
    return D


# ---------- encaixes ----------
def na_mao(nome, J, ang, mao='dir', loc=(0, -1, -6.5)):
    return vazio('arma3_' + nome, loc, J['punho_' + mao], (r(ang), 0, 0))


def poe_zarabatana(J, a, q):
    """Da boca até a mão esquerda, que segura o caniço no meio."""
    inv = J['raiz'].matrix_world.inverted()
    boca = inv @ (J['cabeca'].matrix_world @ Vector((0, -16, -10.5)))
    m = inv @ (J['punho_esq'].matrix_world @ Vector((0, 0, -5)))
    d = (m - boca).normalized()
    a.matrix_basis = Matrix.Translation(boca) @ (-d).to_track_quat('Y', 'Z').to_matrix().to_4x4()


# ---------- nas costas ----------
def costas(J):
    tr, D = J['tronco'], {}
    a = D['costas_escudo'] = vazio('ex2_escudo', (0, 31, 28), tr, (r(-94), 0, 0))
    escudo(a)
    a = D['costas_corrente'] = vazio('ex2_corrente', (0, 0, 0), tr)
    corrente(a)
    volta = [(9, 27, 50), (3, 32, 42), (-6, 33, 30), (-9, 32, 17), (-1, 32, 9), (9, 32, 16), (10, 32.5, 28), (4, 33.6, 34)]
    poe_corrente(J, a, None, False, volta[:7], False)
    for o in [o for o in a.children_recursive if o.name.startswith('co_v')]:
        bpy.data.objects.remove(o)
    a = D['costas_arpao'] = vazio('ex2_arpao', (-2, 31, 18), tr, (r(-90), r(-20), 0))
    arpao(a)
    a = D['costas_zarabatana'] = vazio('ex2_zara', (13, 30, 62), tr, (r(76), 0, r(20)))
    zarabatana(a)
    a = D['costas_pa'] = vazio('ex2_pa', (-6, 31, 15), tr, (r(-90), r(24), 0))
    pa(a)
    a = D['voa_boleadeira'] = vazio('ex2_bv', (0, 0, 60), J['raiz'])
    boleadeira_no_ar(a)
    a = D['presa_boleadeira'] = vazio('ex2_bp', (0, 0, 20), J['raiz'])
    boleadeira_presa(a)
    a = D['costas_hasteRaio'] = vazio('ex2_hr', (-2, 31, 18), tr, (r(-90), r(-20), 0))
    haste_raio(a)
    a = D['fincada_hasteRaio'] = vazio('ex2_hf', (0, 0, 32), J['raiz'], (r(-90), 0, 0))
    haste_raio(a)
    a = D['voa_arpao'] = vazio('ex2_voa', (0, 0, 60), J['raiz'])
    arpao(a)
    return D


def main():
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    quais = sys.argv[1].split(',')
    F.AMOSTRAS[0], F.SS = int(op('amostras', 16)), int(op('ss', 2))
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    armas_cor = {k: v for k, v in F.COR.items() if k.startswith('arma_')}
    N.limpa()
    F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    F.COR.clear()
    F.COR.update({**H.CORES['andarilho'], **armas_cor, **A.NOVAS, **NOVAS})
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.METAL.update({'arma_fio', 'arma_ferro', 'arma_ouro', 'arma_vao'})
    J = {}
    H.G('base')
    H.CORPOS['andarilho'](J)
    H.roupas(J, 'andarilho')
    for o in list(bpy.data.objects):            # quem esconde a arma: o corpo de camisa e calça. A mochila não, senão faltaria um pedaço em quem está sem ela
        if o.get('g') and o['g'] not in ('calca', 'camisa', 'topo'):
            o.hide_render = True
    F.GRUPO[0] = None
    P = {}
    for nome, faz in (('escudo', escudo), ('corrente', corrente), ('zarabatana', zarabatana), ('funda', lambda a: None), ('boleadeira', lambda a: None)):
        if nome in quais:
            P[nome] = vazio('arma3_' + nome, (0, 0, 0), J['raiz'])
            faz(P[nome])
    for nome, faz, ang in (('furador', furador, 80), ('arpao', arpao, 84), ('pa', pa, 48), ('hasteRaio', haste_raio, 84)):
        if nome in quais:
            P[nome] = na_mao(nome, J, ang)
            faz(P[nome])
    if 'arpao' in quais:
        cabo_do_arpao(P['arpao'])
    if 'soqueira' in quais:
        P['soqueira'] = vazio('arma3_soqueira', (0, 0, 0), J['punho_dir'])
        soqueira(P['soqueira'])
    if 'facasGemeas' in quais:
        P['facasGemeas'] = vazio('arma3_gemeas', (0, 0, 0), J['raiz'])
        G2 = []
        for mao, p in (('dir', 'gd_'), ('esq', 'ge_')):
            G2.append(na_mao(p, J, 56, mao))
            faca_curva(G2[-1], p)
    if 'arcoLongo' in quais:
        P['arcoLongo'] = na_mao('arcoLongo', J, 0, 'esq')
        arco_longo(P['arcoLongo'])
    for nome in ARCOS:
        if nome in quais:
            P[nome] = na_mao(nome, J, 0, 'esq')
            arco_bioma(P[nome], nome)
    if 'costas4' in quais:
        P.update(costas4(J))
    if 'besta' in quais:
        P['besta'] = vazio('arma3_besta', (0, 0, 0), J['raiz'])
        besta(P['besta'])
    if 'cintoFacas' in quais:
        P['cintoFacas'] = na_mao('cintoFacas', J, 56)
        faca_arremesso(P['cintoFacas'])
    if 'costas' in quais:
        P.update(costas(J))
    if 'costas3' in quais:
        P.update(costas3(J))
    F.animar(J)
    F.cena()
    # as de cabo comprido passavam da moldura no bloqueio: só elas usam uma maior
    Q = (380, 340, 190, 270) if set(quais) & {'arpao', 'hasteRaio', 'arcoLongo', 'costas3', 'costas4'} | set(quais) & set(ARCOS) else (F.FWA, F.FHA, F.OXA, F.OYA)
    F.enquadra(*Q)
    N.adensa(Q)
    b = os.path.join(tempfile.mkdtemp(prefix='rahal_armas3_'), 'x')
    dentro = lambda *v: [o for x in v for o in x.children_recursive if o.type in ('MESH', 'CURVE')]
    malhas = {k: dentro(*(G2 if k == 'facasGemeas' else [v])) for k, v in P.items()}
    poe = {'escudo': poe_escudo, 'corrente': poe_corrente, 'funda': poe_funda, 'boleadeira': poe_boleadeira, 'zarabatana': poe_zarabatana, 'arcoLongo': poe_arco_longo, 'besta': poe_besta, **{k: poe_arco_longo for k in ARCOS}}

    tapa = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and not o.hide_render and not any(o in l for l in malhas.values())]

    def corpo_some(sim):
        for o in tapa:
            o.hide_render = sim

    def desenha(nome):
        for k, l in malhas.items():
            for o in l:
                o.hide_render = k != nome
        F.recorte(malhas[nome])
        for qual in ('luz', 'cor'):
            F.render('%s_%s.png' % (b, qual), qual, so_armas=True)
        im = F.pixelizar(b + '_luz.png', b + '_cor.png')
        ys, xs = np.nonzero(im[..., 3])
        return None if not len(xs) else (int(xs.min()), int(ys.min()), im[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    for nome in quais:
        agacha = '--agacha' in sys.argv      # só para costas, costas3 e costas4: a pose de cócoras, em extrasNAgacha
        colunas, pecas = [c for c in COLUNAS[nome] if not agacha or c.startswith('costas')], {}
        for dnome, ang in dirs:
            li = [d[0] for d in F.DIRS].index(dnome)
            for ci, q in enumerate(colunas):
                if op('colunas') and q not in op('colunas').split(','):
                    continue
                if q == 'caido' and li:
                    continue      # deitado só tem um desenho
                N.posiciona(J, 'agachado' if agacha else 'parado' if nome.startswith('costas') else q, ang)
                bpy.context.view_layer.update()
                corpo_some(nome.startswith('costas') and q.startswith(('voa', 'fincada')))      # no ar, sozinho: ninguém na frente
                if nome in poe:
                    poe[nome](J, P[nome], q)
                    if nome in ('funda', 'boleadeira', 'arcoLongo', 'besta') or nome in ARCOS:
                        malhas[nome] = dentro(P[nome])
                im = desenha(q if nome.startswith('costas') else nome)
                if im:
                    pecas['%d,%d' % (li, ci)] = im
        N.guarda(pecas, os.path.join(op('previa') or A.SAIDA, {'costas': 'extras2', 'costas3': 'extras3', 'costas4': 'extras4'}.get(nome, nome) + ('Agacha' if agacha else '')), colunas)


if __name__ == '__main__':
    main()
