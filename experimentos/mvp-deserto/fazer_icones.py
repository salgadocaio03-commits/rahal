"""Rahal, mini MVP: os ícones dos itens (mochila, lojas, chão) feitos em 3D no Blender e virados pixel art.

Mesmo processo do cenário e do andarilho (5 tons por cor, contorno colorido, linhas internas), com a câmera
mais de cima para o item deitado se ler bem. Cada ícone tem o tamanho do item na grade da mochila:
PX pixels por casa (o jogo mostra em dobro, como o resto da arte). O modelo é encaixado no quadro sozinho.

Como rodar (Blender como módulo Python: pip install bpy):
    python3 experimentos/mvp-deserto/fazer_icones.py            # todos
    python3 experimentos/mvp-deserto/fazer_icones.py espada pao  # só alguns
Saída: arte/icones/<item>.png e arte/icones.json (o tamanho de cada um).
"""
import json
import math
import os
import re
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import fazer_cenario as fc  # noqa: E402  (carrega o Blender e as cores do cenário)
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
from PIL import Image  # noqa: E402

fs = fc.fs
r = math.radians
caixa, bola, tubo, anel, vazio = fs.caixa, fs.bola, fs.tubo, fs.anel, fs.vazio
SAIDA = os.path.join(AQUI, 'arte', 'icones')
PX = 20          # pixels por casa da grade

# tamanho na grade e cor do pano de cada item, lidos do itens.js (uma fonte só)
TXT = open(os.path.join(AQUI, 'itens.js'), encoding='utf-8').read()
TXT = TXT[TXT.index('export const ITENS = {'):]
TXT = TXT[:TXT.index('\n};')]
ITENS = {}
for m in re.finditer(r"^\s+(\w+): \{ nome: '([^']+)'(.*?)desc:", TXT, re.M | re.S):
    corpo = m.group(3)
    w = int(re.search(r'\bw: (\d+)', corpo).group(1)); h = int(re.search(r'\bh: (\d+)', corpo).group(1))
    cor = re.search(r"cor: '(#\w+)'", corpo)
    ITENS[m.group(1)] = {'w': w, 'h': h, 'cor': cor.group(1) if cor else None}

ITENS['cunha'] = {'w': 1, 'h': 1, 'cor': None}   # a moeda não é item, mas tem ícone (menus)
fs.COR.update({
    'cobre_moeda': '#c0783e',
    'carne': '#9a3a2e', 'carne_clara': '#c8685a', 'gordura': '#e8d2b8', 'assado': '#7a4222', 'assado_claro': '#a8642e',
    'pao': '#c8904e', 'pao_claro': '#e2b878', 'tamara': '#6a2e3e', 'tamara_clara': '#8e4a56', 'cesto': '#a88a58',
    'cerveja': '#c8902e', 'espuma': '#efe6d0', 'barro_jarro': '#a8683e', 'sopa': '#8a5a2e', 'cuia': '#b89a5a',
    'bolo': '#b07a44', 'vidro_lamp': '#f2e6b8', 'chama': '#ffd860', 'pedra_isca': '#4a4644', 'engrenagem': '#8e8e86',
    'hiena_c': '#a8946a', 'hiena_m': '#5a4630', 'placa_c': '#8e7c62', 'chifre_c': '#d8ccb0',
    # revisão geral: os 15 que ainda usavam o desenho antigo
    'folha': '#6e8a5a', 'folha_clara': '#a3b684', 'pergaminho': '#bfa36c', 'carvao': '#2e2822', 'tinta_x': '#a8382a', 'latao': '#c89a48', 'latao_esc': '#8a6228',
    'bronze': '#a8764a', 'bronze_esc': '#6e4a30', 'capim': '#c2a858', 'capim_claro': '#e0ca80', 'lingote': '#868c92', 'lingote_esc': '#5c6268', 'saco': '#a08a60', 'po': '#38342f',
    'casco_chapa': '#b0aa9c', 'casco_esc': '#6a665e', 'mola': '#4e4c48', 'oleo_lata': '#3e6a5e', 'oleo_faixa': '#d8b45a', 'oleo_po': '#1e1a18', 'trapo_p': '#8a7656', 'lenco_p': '#9a3a2e', 'lenco_m': '#5c1f1a',
    # v56: as riquezas das terras novas
    'salrosa': '#e0a09a', 'salrosa_c': '#f4ccc0', 'salrosa_e': '#a8645e', 'enx': '#d8bc3a', 'enx_c': '#f2e47a', 'enx_e': '#8e7420', 'zinabre': '#5a9a84',
    'raio': '#9ad0d8', 'raio_c': '#e0f6f4', 'raio_e': '#4e8494', 'ceu': '#34343e', 'ceu_c': '#6a6c7c', 'ceu_b': '#c08a5a', 'pluma_c': '#e8dcc4', 'pluma_e': '#8a6a5a', 'ovo_p': '#e2ccaa', 'ovo_m': '#a04a34', 'palha': '#8a6a3e',
    'linha_bordado': '#e8dcc0', 'botao': '#d8c8a0', 'rebite': '#5a5450',
})
for id_, d in ITENS.items():
    if d['cor']:
        fs.COR['pano_' + id_] = d['cor']
fs.MANCHAS.update({'couro_m': (0.09, [(0.0, 'couro'), (0.55, 'arma_couro')])})
fs.refaz_paleta()

FAZ = {}


def item(*ids):
    def deco(f):
        for i in ids:
            FAZ[i] = f
        return f
    return deco


# ---------- armas: deitadas, com a ponta para cima da tela (-Y no Blender é para longe da câmera) ----------
def _lamina(raiz, comp, larg, cabo, mat_cabo, guarda, pomo=True):
    caixa('cabo', (2.8, cabo, 2.8), (0, cabo / 2, 1.6), mat_cabo, raiz, 0.6)
    for k in range(3):
        anel('amarra%d' % k, 1.7, 0.45, (0, 2 + k * cabo / 3.2, 1.6), 'arma_couro', raiz, rot=(r(90), 0, 0))
    if pomo:
        bola('pomo', 2.4, (0, cabo + 1.5, 1.6), 'arma_metal', raiz)
    caixa('guarda', (guarda, 1.8, 2.8), (0, -1, 1.6), 'arma_metal', raiz, 0.5)
    caixa('lamina', (larg, comp, 1.0), (0, -comp / 2 - 2, 1.2), 'arma_metal', raiz, 0.4)
    caixa('fio', (0.6, comp - 3, 1.2), (0, -comp / 2 - 2, 1.9), 'arma_escuro', raiz, 0.2)


@item('faca')
def faca(raiz):
    _lamina(raiz, 15, 3.0, 7, 'arma_escuro', 4.4, pomo=False)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.6, radius2=0, depth=3)
    fs._fim(bpy.context.active_object, 'ponta', 'arma_metal', raiz, (0, -18.5, 1.2), (r(90), 0, 0), liso=False)


@item('espada')
def espada(raiz):
    _lamina(raiz, 44, 3.8, 9, 'arma_couro', 13)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=2.7, radius2=0, depth=5)
    o = bpy.context.active_object
    fs._fim(o, 'ponta', 'arma_metal', raiz, (0, -48.5, 1.2), (r(90), 0, 0), liso=False)
    o.scale = (1, 0.4, 1)


@item('sabre')
def sabre(raiz):
    caixa('cabo', (2.8, 9, 2.8), (0, 4.5, 1.6), 'arma_escuro', raiz, 0.6)
    anel('copo', 4.2, 0.8, (0, -0.5, 1.6), 'arma_metal', raiz, rot=(r(90), 0, 0), esc=(1, 1, 0.6))
    seg = vazio('s0', (0, -2, 1.2), raiz)
    for k in range(5):
        caixa('lam%d' % k, (4.4 - k * 0.5, 10, 1.0), (0, -5, 0), 'arma_metal', seg, 0.3)
        seg = vazio('s%d' % (k + 1), (0, -9.6, 0), seg, (0, 0, r(-7)))


@item('lanca')
def lanca(raiz):
    tubo('haste', 1.7, 1.7, 110, (0, 50, 1.8), 'arma_madeira', raiz, rot=(r(-90), 0, 0), lados=8)
    for k in range(2):
        anel('amarra%d' % k, 2.2, 0.7, (0, -58 + k * 3, 1.8), 'arma_corda', raiz, rot=(r(90), 0, 0))
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=3.8, radius2=0, depth=18)
    o = bpy.context.active_object
    fs._fim(o, 'ponta', 'arma_metal', raiz, (0, -69, 1.8), (r(90), 0, 0), liso=False)
    o.scale = (1, 0.4, 1)
    caixa('pena', (5, 7, 0.6), (0, -60, 4), 'arma_pano', raiz, 0.3, rot=(0, r(30), 0))


@item('porrete')
def porrete(raiz):
    tubo('corpo', 2.2, 5.8, 42, (0, 21, 5), 'arma_madeira', raiz, rot=(r(-90), 0, 0), lados=10)
    caixa('punho', (5, 9, 5), (0, 16, 4), 'arma_couro', raiz, 1.2)
    for k in range(8):
        an = k * 0.9
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.4, radius2=0, depth=4)
        o = bpy.context.active_object
        d = Vector((math.cos(an), 0, math.sin(an)))
        fs._fim(o, 'cravo%d' % k, 'arma_metal', raiz, (math.cos(an) * 5.8, -14 - k * 1.6, 5 + math.sin(an) * 5.8), d.to_track_quat('Z', 'Y').to_euler(), liso=False)


@item('maca')
def maca(raiz):
    tubo('cabo', 1.9, 2.2, 34, (0, 20, 3), 'arma_madeira', raiz, rot=(r(-90), 0, 0), lados=8)
    caixa('punho', (4.4, 8, 4.4), (0, 15, 3), 'arma_couro', raiz, 1.2)
    bola('cabeca', 7, (0, -18, 7), 'arma_escuro', raiz, seg=14)
    for k in range(10):
        an = k / 10 * 2 * math.pi
        d = Vector((math.cos(an), math.sin(an) * 0.5, math.sin(an) * 0.8 + 0.4)).normalized()
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=1.8, radius2=0, depth=7)
        fs._fim(bpy.context.active_object, 'esp%d' % k, 'arma_metal', raiz, tuple(Vector((0, -18, 7)) + d * 8), d.to_track_quat('Z', 'Y').to_euler(), liso=False)


@item('arco')
def arco(raiz):
    for s in (-1, 1):
        junta = vazio('braco%d' % s, (0, 0, 1.5), raiz, (0, 0, r(90 * s)))
        for k, (comp, curva) in enumerate(((16, 14), (15, 16), (14, 18))):
            tubo('seg%d_%d' % (s, k), 1.6 - k * 0.25, 1.4 - k * 0.25, comp + 1, (0, 0, 0), 'arma_madeira', junta, rot=(r(90), 0, 0), lados=6)
            junta = vazio('j%d_%d' % (s, k), (0, -comp, 0), junta, (0, 0, r(curva * s)))
    caixa('empunhadura', (4, 8, 3.4), (0, 0, 1.5), 'arma_couro', raiz, 0.8)
    caixa('corda', (0.6, 76, 0.6), (12, 0, 1.5), 'arma_corda', raiz, 0)


@item('picareta')
def picareta(raiz):
    tubo('cabo', 1.9, 2.2, 40, (0, 22, 3), 'arma_madeira', raiz, rot=(r(-90), 0, 0), lados=8)
    caixa('amarra', (5.4, 5, 5.4), (0, -16, 3), 'arma_couro', raiz, 0.8)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=3.2, radius2=0.4, depth=11)
        o = bpy.context.active_object
        fs._fim(o, 'ponta%d' % sx, 'arma_metal' if sx > 0 else 'arma_escuro', raiz, (sx * 6, -17 + 2.5, 3), (0, r(90 * sx), r(-14 * sx)), liso=False)
        o.scale = (1, 0.7, 1)


@item('flecha')
def flecha(raiz):
    for k in range(2):
        a = vazio('f%d' % k, ((k - 0.5) * 6, 0, 1.2 + k * 0.4), raiz, (0, 0, r((k - 0.5) * 6)))
        tubo('haste%d' % k, 0.8, 0.8, 50, (0, 25, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=6)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.8, radius2=0, depth=6)
        o = bpy.context.active_object
        fs._fim(o, 'ponta%d' % k, 'arma_metal', a, (0, -28, 0), (r(90), 0, 0), liso=False)
        o.scale = (1, 0.4, 1)
        for s in (-1, 1):
            caixa('pena%d%d' % (k, s), (3.2, 11, 0.6), (s * 1.8, 19, 0), 'tinta_vermelha' if k else 'arma_pano', a, 0.2, rot=(0, r(60 * s), 0))
    anel('atilho', 6.5, 0.8, (0, 6, 2), 'arma_couro', raiz, rot=(r(90), 0, 0), esc=(1, 1, 0.5))


# ---------- roupas: estendidas no chão ----------
def _camisa(raiz, mat, comp=24, manga=17, larg=22, gola='botao_v'):
    caixa('corpo', (larg, comp, 3), (0, 0, 1.5), mat, raiz, 2.5, dobra=0.5)
    for s in (-1, 1):
        caixa('manga%d' % s, (7, manga, 2.6), (s * (larg / 2 + 4.5), -comp / 2 + manga / 2 + 0.5, 1.4), mat, raiz, 2, rot=(0, 0, r(-28 * s)), dobra=0.4)
    caixa('gola', (10, 3, 3.4), (0, -comp / 2 + 1, 2.2), mat, raiz, 1.2)


def _botoes(raiz, n, comp, mat='botao'):
    for k in range(n):
        bola('botao%d' % k, 0.9, (0, -comp / 2 + 5 + k * (comp - 8) / max(1, n - 1), 3.3), mat, raiz, esc=(1, 1, 0.5), seg=8)


@item('jaqueta', 'tunica', 'bata', 'sobretudo', 'manto')
def camisa(raiz, id_):
    m = 'pano_' + id_
    if id_ == 'sobretudo':
        caixa('corpo', (24, 36, 3), (0, 3, 1.5), m, raiz, 2.5, dobra=0.5)
        for s in (-1, 1):
            caixa('manga%d' % s, (7.5, 19, 2.6), (s * 16.5, -7, 1.4), m, raiz, 2, rot=(0, 0, r(-26 * s)), dobra=0.4)
            caixa('lapela%d' % s, (5, 10, 1), (s * 4, -11, 3.2), m, raiz, 1, rot=(0, 0, r(14 * s)))
            caixa('bolso%d' % s, (6, 5, 0.8), (s * 6.5, 8, 3.2), m, raiz, 0.6)
        caixa('cinto', (24.5, 2.4, 3.6), (0, 0, 1.8), 'couro', raiz, 0.5)
        caixa('fivela', (3, 3, 0.8), (0, 0, 3.8), 'arma_metal', raiz, 0.3)
        _botoes(raiz, 4, 30)
        return
    if id_ == 'manto':
        caixa('corpo', (28, 34, 2.6), (0, 3, 1.3), m, raiz, 3, dobra=0.8)
        bola('capuz', 7.5, (0, -15, 3), m, raiz, esc=(1, 0.8, 0.5))
        anel('cordao', 4, 0.5, (0, -10, 3.2), 'arma_corda', raiz, esc=(1, 1, 0.3))
        for k in range(3):
            caixa('faixa%d' % k, (28.4, 1.4, 2.8), (0, 4 + k * 7, 1.4), 'linha_bordado', raiz, 0.3)
        return
    _camisa(raiz, m, comp=28 if id_ == 'tunica' else 24)
    if id_ == 'jaqueta':
        caixa('ziper', (1, 22, 0.8), (0, 0, 3.2), 'arma_metal', raiz, 0.2)
        for s in (-1, 1):
            caixa('bolso%d' % s, (6, 5, 0.8), (s * 6, 4, 3.1), m, raiz, 0.6)
            caixa('aba%d' % s, (6.4, 1.6, 1), (s * 6, 1.6, 3.5), 'arma_escuro', raiz, 0.3)
            caixa('punho%d' % s, (7.4, 2.4, 3), (s * 19.5, 4.5, 1.6), 'arma_escuro', raiz, 0.6, rot=(0, 0, r(-28 * s)))
        caixa('barra', (22.4, 2.4, 3.2), (0, 11, 1.6), 'arma_escuro', raiz, 0.6)
    elif id_ == 'tunica':
        caixa('faixa', (22.5, 3, 3.4), (0, 4, 1.7), 'pano_azul', raiz, 0.8)
        caixa('ponta', (3, 8, 1), (5, 9, 3), 'pano_azul', raiz, 0.5, rot=(0, 0, r(-14)))
    elif id_ == 'bata':
        for s in (-1, 1):
            for k in range(3):
                bola('bord%d%d' % (s, k), 1.0, (s * (15 + k * 1.2), -6 + k * 4.4, 3.2), 'linha_bordado', raiz, esc=(1, 1, 0.4), seg=8)
        for k in range(5):
            bola('peito%d' % k, 0.9, (-4 + k * 2, -8 + (k % 2) * 1.4, 3.3), 'linha_bordado', raiz, esc=(1, 1, 0.4), seg=8)
        _botoes(raiz, 3, 16)


@item('colete')
def colete(raiz):
    for s in (-1, 1):
        caixa('frente%d' % s, (11, 24, 3), (s * 5.8, 0, 1.5), 'pano_colete', raiz, 2, dobra=0.3)
        caixa('cava%d' % s, (5, 6, 3.2), (s * 10, -10, 1.6), 'pano_colete', raiz, 1.5)
        for k in range(3):
            caixa('tira%d%d' % (s, k), (3, 1.6, 0.8), (s * 1.6, -6 + k * 6, 3.3), 'couro', raiz, 0.3)
    for k in range(3):
        bola('fivela%d' % k, 0.9, (0, -6 + k * 6, 3.6), 'arma_metal', raiz, seg=8)
    caixa('costura', (0.6, 24, 0.4), (-9, 0, 3.1), 'arma_corda', raiz, 0)


@item('placas', 'brigantina')
def placas(raiz, id_):
    if id_ == 'brigantina':
        _camisa(raiz, 'pano_brigantina', comp=26, manga=8, larg=24)
        for y in range(5):
            for x in range(4):
                bola('reb%d%d' % (x, y), 0.8, (-7.5 + x * 5, -8 + y * 4.4, 3.3), 'rebite', raiz, esc=(1, 1, 0.5), seg=8)
        return
    for k in range(4):
        caixa('chapa%d' % k, (22 - abs(k - 1.5) * 2, 6.8, 2.4), (0, -9 + k * 6.2, 1.6 + k * 0.3), 'metal', raiz, 0.6, rot=(r(-6), 0, 0))
        for s in (-1, 1):
            bola('reb%d%d' % (k, s), 0.9, (s * 8, -9 + k * 6.2, 3.4 + k * 0.3), 'arma_escuro', raiz, seg=8)
    for s in (-1, 1):
        caixa('ombro%d' % s, (8, 7, 3), (s * 13, -11, 2.4), 'metal', raiz, 1.4, rot=(0, r(20 * s), 0))
        caixa('alca%d' % s, (3, 8, 1), (s * 6, -14, 3.6), 'couro', raiz, 0.4)


@item('calca', 'grevas', 'bombacha', 'calcaAzul')
def calca(raiz, id_):
    m = 'pano_' + id_ if id_ != 'grevas' else 'couro'
    largo = 1.35 if id_ == 'bombacha' else 1.0
    caixa('cos', (20, 5, 3), (0, -15, 1.6), m, raiz, 1.4)
    for s in (-1, 1):
        caixa('perna%d' % s, (8.5 * largo, 28, 2.8), (s * 5.4 * largo, 2, 1.4), m, raiz, 2, rot=(0, 0, r(5 * s)), dobra=0.5 if id_ == 'bombacha' else 0.3)
        if id_ == 'grevas':
            caixa('chapa%d' % s, (8, 13, 2), (s * 5.8, 8, 3.4), 'metal', raiz, 0.8, rot=(0, 0, r(5 * s)))
            for k in range(2):
                caixa('tira%d%d' % (s, k), (9, 1.6, 1), (s * 5.8, 3 + k * 9, 4.4), 'couro', raiz, 0.3, rot=(0, 0, r(5 * s)))
        if id_ == 'bombacha':
            caixa('punho%d' % s, (9, 2.4, 3.4), (s * 7.6, 15.5, 1.7), 'linha_bordado', raiz, 0.6)
    if id_ != 'grevas':
        caixa('cinto', (20.4, 2.2, 3.6), (0, -15, 1.9), 'couro', raiz, 0.4)
        caixa('fivela', (3, 2.6, 0.8), (0, -15, 3.8), 'arma_metal', raiz, 0.3)


def _bota(raiz, x, mat, cano):
    caixa('sola%d' % x, (7.6, 15, 2.2), (x, -2, 1.1), 'sola', raiz, 1)
    caixa('pe%d' % x, (7, 13, 6), (x, -2.5, 4.5), mat, raiz, 2.5)
    tubo('cano%d' % x, 3.6, 3.8, cano, (x, 3, 6 + cano), mat, raiz, lados=12)
    anel('boca%d' % x, 3.6, 0.7, (x, 3, 6 + cano), 'sola', raiz)
    if cano < 12:
        for k in range(3):
            caixa('cadarco%d%d' % (x, k), (5, 0.8, 0.6), (x, -5 + k * 2.4, 7.5 + k * 0.6), 'cadarco', raiz, 0)


@item('botas', 'botasCano', 'sandalias')
def botas(raiz, id_):
    for x in (-5, 5):
        if id_ == 'sandalias':
            caixa('sola%d' % x, (7, 16, 1.8), (x, 0, 0.9), 'pano_sandalias', raiz, 1.4)
            for k in range(2):
                caixa('tira%d%d' % (x, k), (7.4, 1.8, 1.4), (x, -4 + k * 6, 2.4), 'couro', raiz, 0.6)
            anel('dedo%d' % x, 1.4, 0.5, (x - 1, -5.5, 2), 'couro', raiz)
        else:
            _bota(raiz, x, 'pano_' + id_, 16 if id_ == 'botasCano' else 8)
            if id_ == 'botasCano':
                caixa('fivela%d' % x, (4, 1.4, 1), (x, 0.5, 16), 'arma_metal', raiz, 0.3)


# ---------- o que vai na cabeça ----------
@item('chapeu')
def chapeu(raiz):
    tubo('copa', 13, 12.4, 9, (0, 0, 10), 'arma_chapeu', raiz, lados=24, dobra=0.3)
    bola('topo', 13, (0, 0, 10), 'arma_chapeu', raiz, esc=(1, 1, 0.28), seg=22)
    anel('fita', 12.8, 1.2, (0, 0, 2.6), 'arma_fita', raiz)
    tubo('aba', 21, 21, 1.4, (0, 0, 1.4), 'arma_chapeu', raiz, lados=32)
    caixa('pena', (2, 9, 0.6), (11, -3, 5), 'tinta_vermelha', raiz, 0.3, rot=(r(20), r(-30), r(20)))


@item('lenco')
def lenco(raiz):
    caixa('pano', (24, 24, 1.4), (0, 0, 0.7), 'tinta_vermelha', raiz, 2, rot=(0, 0, r(45)), dobra=0.5)
    for k in range(5):
        bola('bola%d' % k, 1.1, (-8 + k * 4, (k % 2) * 3 - 1, 1.6), 'linha_bordado', raiz, esc=(1, 1, 0.4), seg=8)
    caixa('dobra', (20, 3, 2.2), (0, 6, 1.4), 'tinta_vermelha', raiz, 1.2, rot=(0, 0, r(8)))


@item('capacete')
def capacete(raiz):
    fs.cupula('casco', 15, (0, 0, 0), 'arma_ferrugem', raiz, 0, 0)
    anel('borda', 14.4, 1.4, (0, 0, 0.8), 'arma_metal', raiz)
    caixa('crista', (2.4, 24, 3), (0, 0, 15), 'arma_metal', raiz, 0.8, rot=(r(0), 0, 0))
    for k in range(6):
        an = r(k * 60 + 30)
        bola('reb%d' % k, 1.1, (math.sin(an) * 13.6, math.cos(an) * 13.6, 3.2), 'arma_escuro', raiz, seg=8)


@item('turbante')
def turbante(raiz):
    fs.cupula('base', 11, (0, 0, 0), 'arma_pano', raiz, 2, 2)
    for k in range(3):
        anel('volta%d' % k, 10.5 - k * 1.6, 1.9, (0, 0, 2 + k * 2.8), 'pano_azul' if k == 1 else 'arma_pano', raiz, rot=(r(8 * (k - 1)), 0, 0))
    caixa('ponta', (5, 14, 1.4), (6, 12, 1), 'pano_azul', raiz, 1, rot=(0, 0, r(-20)), dobra=0.4)


@item('capuz')
def capuz(raiz):
    fs.cupula('casco', 12, (0, 0, 0), 'pano_manto', raiz, -2, -8)
    anel('borda', 9, 1.4, (0, -5, 3), 'pano_roxo', raiz, rot=(r(-60), 0, 0))
    caixa('ombros', (28, 14, 3), (0, 4, 1.5), 'pano_manto', raiz, 2.5, dobra=0.5)


@item('oculos')
def oculos(raiz):
    anel('tira', 11, 1.1, (0, 2, 1.2), 'couro', raiz, esc=(1, 0.55, 1))
    for sx in (-1, 1):
        tubo('aro%d' % sx, 4.6, 4.6, 3.4, (sx * 5.8, -5, 3.6), 'metal', raiz, lados=16)
        tubo('lente%d' % sx, 3.6, 3.6, 0.8, (sx * 5.8, -5, 4.0), 'agua', raiz, lados=16)
    caixa('ponte', (3, 1.6, 1.4), (0, -5, 2.8), 'metal', raiz, 0.4)


# ---------- mochilas ----------
@item('bolsos', 'mochLona', 'mochCouro')
def mochila(raiz, id_):
    mat = {'bolsos': 'pano', 'mochLona': 'lona_tenda', 'mochCouro': 'couro_m'}[id_]
    L, A = {'bolsos': (18, 20), 'mochLona': (22, 28), 'mochCouro': (26, 30)}[id_]
    caixa('saco', (L, 10, A), (0, 0, A / 2), mat, raiz, 3.5, dobra=0.5 if id_ == 'bolsos' else 0.2)
    caixa('aba', (L + 1, 11, A * 0.4), (0, -1, A * 0.82), mat, raiz, 2.5)
    caixa('bolso', (L * 0.6, 3, A * 0.32), (0, -6, A * 0.32), mat, raiz, 1.5)
    for s in (-1, 1):
        caixa('correia%d' % s, (2.4, 1, A * 0.5), (s * L * 0.22, -6.2, A * 0.65), 'couro', raiz, 0.3)
        caixa('fivela%d' % s, (2.8, 1, 2), (s * L * 0.22, -6.6, A * 0.45), 'arma_metal', raiz, 0.2)
    anel('alca', 4, 1, (0, 2, A + 1.5), 'couro', raiz, rot=(r(90), 0, 0))
    if id_ == 'bolsos':
        caixa('remendo', (5, 1, 5), (L * 0.3, -5.4, A * 0.6), 'pano_azul', raiz, 0.5)
    if id_ != 'bolsos':
        tubo('rolo', 4, 4, L + 2, (L / 2 + 1, 0, A + 4), 'rolo', raiz, rot=(0, r(90), 0), lados=12)


# ---------- comida, água e cura ----------
@item('cantil')
def cantil(raiz):
    bola('corpo', 9, (0, 0, 10), 'cantil', raiz, esc=(1, 0.55, 1.15))
    anel('costura', 9.1, 0.6, (0, 0, 10), 'couro', raiz, rot=(r(90), 0, 0), esc=(1, 1, 1.15))
    tubo('gargalo', 2.4, 2.6, 4, (0, 0, 24), 'metal', raiz, lados=10)
    tubo('tampa', 2.8, 2.8, 2.4, (0, 0, 26), 'tampa', raiz, lados=10)
    caixa('alca', (22, 1.4, 1.2), (0, -5.4, 12), 'couro', raiz, 0.3, rot=(0, r(-30), 0))


@item('pao')
def pao(raiz):
    bola('miolo', 9, (0, 0, 4), 'pao', raiz, esc=(1.25, 0.9, 0.55))
    for k in range(3):
        caixa('corte%d' % k, (2, 7, 1), (-5 + k * 5, 0, 8.6), 'pao_claro', raiz, 0.5, rot=(0, 0, r(25)))


@item('carne', 'carneCrua', 'carneAssada', 'carneBicho', 'carneBichoAssada')
def carne(raiz, id_):
    mat = {'carne': 'assado', 'carneCrua': 'carne', 'carneAssada': 'assado', 'carneBicho': 'carne', 'carneBichoAssada': 'assado_claro'}[id_]
    if id_ in ('carneBicho', 'carneBichoAssada'):   # pedaço grande com osso
        bola('peca', 8, (0, 0, 4), mat, raiz, esc=(1.2, 1.0, 0.6))
        tubo('osso', 1.6, 1.6, 6, (12, 0, 4), 'osso', raiz, rot=(0, r(90), 0), lados=8)
        for s in (-1, 1):
            bola('ponta%d' % s, 1.8, (12.5, s * 1.3, 4), 'osso', raiz)
        if id_ == 'carneBicho':
            for k in range(3):
                caixa('gord%d' % k, (9, 1.2, 0.8), (0, -3 + k * 3, 8.6), 'gordura', raiz, 0.3, rot=(0, 0, r(-20)))
        return
    bola('peca', 8, (0, 0, 3.4), mat, raiz, esc=(1.3, 0.85, 0.45))
    if id_ == 'carneCrua':
        for k in range(3):
            caixa('gord%d' % k, (10, 1.2, 0.8), (0, -3 + k * 3, 6.3), 'gordura', raiz, 0.3, rot=(0, 0, r(-20)))
    elif id_ == 'carneAssada':
        for k in range(4):
            caixa('grelha%d' % k, (1.4, 12, 0.8), (-6 + k * 4, 0, 6.6), 'brasa', raiz, 0.3, rot=(0, 0, r(30)))
        tubo('osso', 1.4, 1.4, 10, (10, 0, 3), 'osso', raiz, rot=(0, r(90), 0), lados=8)
        bola('osso_ponta', 2, (15, 0, 3), 'osso', raiz)
    else:
        anel('barbante', 5, 0.5, (0, 0, 3.6), 'arma_corda', raiz, rot=(r(90), 0, 0), esc=(1, 1, 0.7))
        bola('sal1', 0.8, (3, -2, 6.6), 'sal', raiz, seg=8)


@item('tamaras')
def tamaras(raiz):
    tubo('cesto', 11, 9, 6, (0, 0, 6), 'cesto', raiz, lados=18)
    for k, (x, y) in enumerate(((-5, -2), (0, -4), (5, -1), (-2, 3), (4, 4), (0, 0))):
        bola('t%d' % k, 3, (x, y, 7 + (k == 5) * 2), 'tamara' if k % 2 else 'tamara_clara', raiz, esc=(1.4, 0.9, 0.8))


@item('tala')
def tala(raiz):
    for s in (-1, 1):
        caixa('ripa%d' % s, (3, 30, 1.6), (s * 5, 0, 1.5), 'madeira', raiz, 0.4)
    for k in range(3):
        caixa('pano%d' % k, (14, 3, 3), (0, -9 + k * 9, 1.8), 'pano', raiz, 1, dobra=0.3)


@item('trapos')
def trapos(raiz):
    caixa('rolo', (12, 14, 6), (0, 0, 3), 'pano', raiz, 3, dobra=0.6)
    caixa('ponta', (8, 10, 1), (5, 9, 0.8), 'pano', raiz, 1, rot=(0, 0, r(-20)), dobra=0.4)
    caixa('mancha', (4, 3, 0.4), (-2, -2, 6.1), 'tinta_vermelha', raiz, 0.6)


@item('lampiao')
def lampiao(raiz):
    tubo('base', 6, 6.4, 4, (0, 0, 4), 'metal', raiz, lados=14)
    tubo('vidro', 4.6, 4.6, 12, (0, 0, 16), 'vidro_lamp', raiz, lados=14)
    bola('chama', 1.8, (0, -1, 10), 'chama', raiz, esc=(1, 1, 1.6))
    for k in range(4):
        an = r(k * 90 + 45)
        caixa('grade%d' % k, (0.8, 0.8, 12), (math.cos(an) * 4.9, math.sin(an) * 4.9, 10), 'metal', raiz, 0)
    tubo('tampa', 3, 6, 4, (0, 0, 20), 'metal', raiz, lados=14)
    anel('alca', 4.5, 0.6, (0, 0, 24), 'metal', raiz, rot=(r(90), 0, 0))


@item('cerveja')
def cerveja(raiz):
    tubo('caneca', 6, 5.6, 14, (0, 0, 14), 'barro_jarro', raiz, lados=16)
    tubo('liquido', 5.4, 5.4, 1, (0, 0, 13.6), 'cerveja', raiz, lados=16)
    bola('espuma', 5.8, (0, 0, 14), 'espuma', raiz, esc=(1, 1, 0.35))
    anel('asa', 3.6, 1.1, (7, 0, 7), 'barro_jarro', raiz, rot=(r(90), 0, 0))
    anel('aro', 6.1, 0.6, (0, 0, 3), 'arma_escuro', raiz)


@item('moringa')
def moringa(raiz):
    bola('bojo', 9, (0, 0, 10), 'barro_jarro', raiz, esc=(1, 1, 1.05))
    tubo('pescoco', 3, 4, 8, (0, 0, 25), 'barro_jarro', raiz, lados=14)
    anel('boca', 3.2, 0.8, (0, 0, 25), 'barro_jarro', raiz)
    anel('faixa', 9.2, 0.6, (0, 0, 12), 'arma_escuro', raiz)
    for k in range(4):
        bola('gota%d' % k, 0.8, (-5 + k * 3, -8.4, 6 + k % 2 * 3), 'agua', raiz, seg=8)


@item('sopa')
def sopa(raiz):
    bola('cuia', 10, (0, 0, 6), 'cuia', raiz, esc=(1, 1, 0.55))
    tubo('caldo', 8.8, 8.8, 1, (0, 0, 9.6), 'sopa', raiz, lados=20)
    for k in range(5):
        bola('feijao%d' % k, 1.2, (-4 + k * 2, (k % 2) * 3 - 1, 9.8), 'tamara', raiz, esc=(1.3, 1, 0.6), seg=8)
    caixa('colher', (2, 14, 1), (5, -4, 11), 'madeira', raiz, 0.4, rot=(r(-20), 0, r(-30)))


@item('espeto')
def espeto(raiz):
    tubo('palito', 0.8, 0.8, 46, (0, 23, 2), 'madeira', raiz, rot=(r(-90), 0, 0), lados=6)
    for k in range(3):
        bola('pedaco%d' % k, 4.4, (0, -12 + k * 9, 2.4), 'assado' if k % 2 else 'assado_claro', raiz, esc=(1, 0.9, 0.85))


@item('boloTamara')
def bolo(raiz):
    tubo('fatia', 9, 9, 7, (0, 0, 7), 'bolo', raiz, lados=20)
    tubo('cobertura', 9.2, 9.2, 1.4, (0, 0, 8), 'tamara_clara', raiz, lados=20)
    for k in range(4):
        an = r(k * 90 + 20)
        bola('t%d' % k, 1.8, (math.cos(an) * 5, math.sin(an) * 5, 9), 'tamara', raiz, esc=(1.3, 0.9, 0.7))


# ---------- materiais e outros ----------
@item('cunha')
def cunha(raiz):
    """Cunhas: plaquinhas de cobre com furo no meio, enfiadas num cordão."""
    for k, (x, y, z, a) in enumerate(((-5, 2, 1, 10), (0, 0, 2.6, -8), (5, -2, 4.2, 20), (-1, 6, 1, 40))):
        tubo('moeda%d' % k, 5.4, 5.4, 1.6, (x, y, z), 'cobre_moeda', raiz, rot=(r(8), r(-6), r(a)), lados=6)
        tubo('furo%d' % k, 1.4, 1.4, 1.8, (x, y, z + 0.1), 'arma_escuro', raiz, lados=8)
    anel('cordao', 9, 0.7, (0, 2, 1.4), 'arma_corda', raiz, esc=(1, 0.7, 0.3))


@item('couro')
def couro(raiz):
    caixa('pele', (26, 22, 1.4), (0, 0, 0.7), 'hiena_c', raiz, 3, dobra=0.6)
    for k, (x, y) in enumerate(((-6, -4), (4, 2), (-2, 6), (7, -6), (-8, 5))):
        caixa('mancha%d' % k, (3.4, 2.8, 0.6), (x, y, 1.6), 'hiena_m', raiz, 1)
    for k in range(2):
        caixa('tira%d' % k, (27, 1.4, 1.6), (0, -5 + k * 10, 1.6), 'couro', raiz, 0.4)


@item('placaCouraca')
def placa_couraca(raiz):
    bola('placa', 11, (0, 0, 4), 'placa_c', raiz, esc=(1.2, 1.0, 0.4))
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=4, radius2=0, depth=12)
    fs._fim(bpy.context.active_object, 'espinho', 'chifre_c', raiz, (0, 0, 12), (0, 0, 0), liso=False)

@item('lenha')
def lenha(raiz):
    for k, (x, z, rz) in enumerate(((-4, 3, 8), (4, 3, -6), (0, 8.5, 2))):
        tubo('tora%d' % k, 3.6, 3.6, 30, (x, 15, z), 'madeira', raiz, rot=(r(-90), 0, r(rz)), lados=9)
        bola('corte%d' % k, 3.5, (x - math.sin(r(rz)) * 15, -15, z), 'pao_claro', raiz, esc=(1, 0.2, 1))
    anel('corda', 7, 0.8, (0, 0, 5), 'arma_corda', raiz, rot=(r(90), 0, 0), esc=(1, 1, 0.8))


@item('pederneira')
def pederneira(raiz):
    fc.rocha('pedra', 6, (-3, 0, 4), 'pedra_isca', raiz, (1.2, 1, 0.8), 1.4, 3)
    caixa('aco', (10, 3, 1.6), (5, 3, 2), 'arma_metal', raiz, 0.5, rot=(0, 0, r(-20)))
    anel('argola', 3, 0.7, (10, 5, 2), 'arma_metal', raiz)


@item('ferro')
def ferro(raiz):
    fc.rocha('m1', 9, (0, 0, 6), 'minerio_ferro', raiz, (1.2, 1, 0.9), 2.5, 2)
    fc.rocha('m2', 4, (5, -4, 8), 'ferro_escuro', raiz, (1, 1, 0.8), 1, 4)


@item('cobre')
def cobre(raiz):
    fc.rocha('m1', 8, (0, 0, 5), 'pedra_escura', raiz, (1.2, 1, 0.8), 2, 5)
    for k in range(5):
        an = r(k * 72)
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=2.4, radius2=0.4, depth=8)
        d = Vector((math.cos(an) * 0.5, math.sin(an) * 0.5, 1)).normalized()
        fs._fim(bpy.context.active_object, 'cr%d' % k, 'malaquita_clara' if k % 2 else 'cobre_nativo', raiz,
                (math.cos(an) * 4, math.sin(an) * 3, 11), d.to_track_quat('Z', 'Y').to_euler(), liso=False)


@item('sal')
def sal_bloco(raiz):
    caixa('bloco', (16, 12, 9), (0, 0, 4.5), 'sal_bloco', raiz, 1.2)
    caixa('lasca', (6, 5, 4), (9, -5, 2), 'sal_sombra', raiz, 0.8, rot=(0, 0, r(25)))


@item('ferramentas')
def ferramentas(raiz):
    caixa('caixa', (24, 14, 12), (0, 0, 6), 'tinta_vermelha', raiz, 1.4)
    caixa('tampa', (24.4, 14.4, 2), (0, 0, 12), 'tinta_vermelha', raiz, 0.8)
    caixa('alca', (14, 2, 3), (0, 0, 15), 'metal', raiz, 0.5)
    caixa('trinco', (3, 1, 3), (0, -7.4, 9), 'metal', raiz, 0.3)


@item('engrenagem')
def engrenagem(raiz):
    tubo('disco', 9, 9, 3, (0, 0, 3), 'engrenagem', raiz, lados=24)
    tubo('furo', 3, 3, 3.4, (0, 0, 3.2), 'arma_escuro', raiz, lados=12)
    for k in range(10):
        an = r(k * 36)
        caixa('dente%d' % k, (3, 3.4, 3), (math.cos(an) * 10.4, math.sin(an) * 10.4, 1.5), 'engrenagem', raiz, 0.3, rot=(0, 0, an))


@item('sucata')
def sucata(raiz):
    caixa('chapa', (14, 10, 1.4), (-2, 0, 1), 'ferrugem', raiz, 0.5, rot=(r(8), 0, r(20)))
    tubo('cano', 2, 2, 14, (3, 7, 4), 'metal', raiz, rot=(r(-90), 0, r(-30)), lados=8)
    caixa('lata', (6, 6, 7), (5, -3, 3.5), 'lata', raiz, 1)


@item('fardo')
def fardo(raiz):   # v54: o fardo da Guilda: lona azul, corda cruzada e o selo de chumbo
    caixa('lona', (26, 20, 17), (0, 0, 8.5), 'pano_azul', raiz, 3.5)
    for x in (-7, 7):
        caixa('corda%d' % x, (1.8, 21, 18), (x, 0, 8.5), 'pano', raiz, 0.6)
    caixa('cordaL', (27, 21, 1.8), (0, 0, 9.5), 'pano', raiz, 0.6)
    tubo('selo', 4, 4, 1.6, (0, -11.4, 9.5), 'arma_metal', raiz, rot=(r(90), 0, 0), lados=12)
    caixa('etiqueta', (5, 0.8, 6), (9, -10.8, 4), 'pano', raiz, 0.2, rot=(0, r(12), 0))


# ---------- revisão geral: contrabando, mapas, peças de Casco e o que faltava ----------
@item('bracoCasco', 'pernaCasco')
def peca_casco(raiz, id_):
    perna = id_ == 'pernaCasco'
    bola('junta', 6, (0, 17, 5), 'casco_esc', raiz)
    caixa('cima', (12 if perna else 10, 16, 9), (0, 7, 5), 'casco_chapa', raiz, 2)
    tubo('pistao', 2, 2, 14, (0, -12, 5), 'mola', raiz, rot=(r(90), 0, 0), lados=10)
    for k in range(4):
        tubo('anel%d' % k, 3.6, 3.6, 1.4, (0, -2.4 - k * 2.6, 5), 'casco_esc', raiz, rot=(r(90), 0, 0), lados=12)
    caixa('baixo', (10, 13, 8), (0, -17, 5), 'casco_chapa', raiz, 1.8)
    for x in (-3.4, 3.4):
        bola('reb%d' % x, 1, (x, 11, 9.8), 'rebite', raiz)
        bola('rebb%d' % x, 1, (x, -14, 9.2), 'rebite', raiz)
    if perna:
        caixa('pe', (15, 8, 6), (2.5, -26, 4), 'casco_esc', raiz, 1.6)
    else:
        for x in (-4, 0, 4):
            caixa('dedo%d' % x, (2.8, 8, 4), (x, -26, 4.4), 'casco_esc', raiz, 0.8)


@item('chapaCasco')
def chapa_casco(raiz):
    caixa('chapa', (24, 22, 3), (0, 0, 2), 'casco_chapa', raiz, 1.2)
    caixa('dobra', (24, 5, 4), (0, 9, 4), 'casco_esc', raiz, 1)
    caixa('amassado', (9, 6, 1), (3, -3, 3.6), 'casco_esc', raiz, 0.4, rot=(0, 0, r(24)))
    for x in (-9.5, 9.5):
        for y in (-8.5, 0, 9):
            bola('r%d%d' % (x, y), 1.3, (x, y, 5.8 if y > 5 else 3.8), 'rebite', raiz)


@item('kitReparo')
def kit(raiz):
    caixa('rolo', (30, 13, 3), (0, 0, 1.5), 'couro', raiz, 1.4)
    tubo('chave', 1.4, 1.4, 14, (-8, -6, 4), 'arma_metal', raiz, rot=(r(90), 0, r(8)), lados=8)
    anel('boca', 2.8, 1.1, (-9, 8, 4), 'arma_metal', raiz)
    anel('arame', 4.2, 0.9, (1.5, 0, 4), 'cobre_moeda', raiz)
    anel('arame2', 3, 0.8, (1.5, 0, 5), 'cobre_moeda', raiz)
    caixa('chapinha', (7, 8, 1.2), (10, 0, 3.8), 'casco_chapa', raiz, 0.3, rot=(0, 0, r(-10)))
    for y in (-2.4, 2.4):
        bola('rb%d' % y, 0.9, (10, y, 4.8), 'rebite', raiz)


@item('oleo')
def oleo(raiz):
    tubo('lata', 6.5, 6.5, 15, (0, 0, 15), 'oleo_lata', raiz, lados=18)
    tubo('faixa', 6.8, 6.8, 5, (0, 0, 10), 'oleo_faixa', raiz, lados=18)
    tubo('tampa', 6.9, 6.9, 1, (0, 0, 15.8), 'arma_metal', raiz, lados=18)
    tubo('bico', 0.8, 2, 7, (4, 0, 22), 'arma_metal', raiz, rot=(0, r(18), 0), lados=10)
    bola('gota', 1.5, (-1.5, -6.6, 7.4), 'oleo_po', raiz)


@item('erva')
def erva(raiz):
    for k in range(7):
        a = r(-66 + k * 22)
        bola('f%d' % k, 1, (math.sin(a) * 7, 2 + math.cos(a) * 7, 2 + (k % 2)), 'folha_clara' if k % 2 else 'folha', raiz, (2.1, 6.2, 0.8), rot=(0, 0, -a))
    tubo('cabo', 1.2, 1.6, 9, (0, -9, 2), 'folha', raiz, rot=(r(90), 0, 0), lados=8)
    caixa('laco', (5.4, 2.4, 3.6), (0, -3, 2.2), 'pano', raiz, 0.6)


@item('mapaRabisco', 'mapaGarimpo')
def mapa(raiz, id_):
    rab = id_ == 'mapaRabisco'
    caixa('folha', (28, 22, 0.8), (0, 0, 1), 'pergaminho', raiz, 0.5, dobra=0.3)
    tubo('rolo', 2, 2, 28, (14, 11.5, 2), 'pergaminho', raiz, rot=(0, r(90), 0), lados=12)
    if rab:
        for k, (x, y, w, a) in enumerate([(-8, 4, 8, 20), (-2, 1, 7, -35), (3, -3, 6, 15)]):
            caixa('t%d' % k, (w, 1.1, 0.5), (x, y, 1.7), 'carvao', raiz, 0.1, rot=(0, 0, r(a)))
        for a in (45, -45):
            caixa('x%d' % a, (7, 1.6, 0.6), (8.5, -4.5, 1.8), 'carvao', raiz, 0.1, rot=(0, 0, r(a)))
    else:
        for k, (x, y, c) in enumerate([(-8, 4, 'tinta_x'), (1, -4, 'folha'), (8, 3, 'carvao'), (-6, -5, 'tinta_x')]):
            for a in (45, -45):
                caixa('x%d%d' % (k, a), (5, 1.4, 0.6), (x, y, 1.8), c, raiz, 0.1, rot=(0, 0, r(a)))


@item('chaveEstacao')
def chave(raiz):
    anel('argola', 4.4, 1.5, (0, 8, 2), 'latao', raiz)
    caixa('ancora', (5.4, 1.4, 1.4), (0, 8, 2), 'latao_esc', raiz, 0.3)
    tubo('haste', 1.5, 1.5, 17, (0, -13.5, 2), 'latao', raiz, rot=(r(90), 0, 0), lados=10)
    tubo('colar', 2.3, 2.3, 2, (0, 2, 2), 'latao_esc', raiz, rot=(r(90), 0, 0), lados=10)
    for y, w in ((-12, 6), (-8.4, 4.4)):
        caixa('dente%d' % w, (w, 2.2, 2), (w / 2, y, 2), 'latao', raiz, 0.3)


@item('meiaAncora')
def meia_ancora(raiz):
    anel('olho', 3.6, 1.6, (0, 16, 3), 'bronze', raiz)
    caixa('haste', (4, 28, 4), (0, -1, 3), 'bronze', raiz, 0.8)
    caixa('cepo', (10, 3.2, 3.6), (4, 9, 3), 'bronze_esc', raiz, 0.8)
    for k in range(5):
        a = r(-90 + k * 18)
        caixa('br%d' % k, (4.6, 4, 4), (math.cos(a) * 11, -4 + math.sin(a) * 11, 3), 'bronze', raiz, 0.8, rot=(0, 0, a + r(90)))
    tubo('ponta', 3.6, 0.2, 7, (11, 2, 3), 'bronze', raiz, rot=(r(-90), 0, 0), lados=6)
    caixa('quebra', (2, 7, 4.4), (-2, -13, 3), 'bronze_esc', raiz, 0.2, rot=(0, 0, r(14)))


@item('forragem')
def forragem(raiz):
    caixa('fardo', (15, 25, 11), (0, 0, 5.5), 'capim', raiz, 2.6)
    for k in range(18):
        x, y = (k * 7 % 13) - 6, (k * 11 % 25) - 12
        caixa('p%d' % k, (0.9, 7, 0.9), (x, y, 11.2), 'capim_claro' if k % 3 else 'folha', raiz, 0.1, rot=(0, 0, r((k * 37) % 70 - 35)))
    for y in (-6, 6):
        caixa('corda%d' % y, (15.8, 1.6, 12), (0, y, 5.8), 'couro', raiz, 0.5)


@item('ferroArca')
def lingote(raiz):
    caixa('barra', (14, 29, 5), (0, 0, 2.5), 'lingote_esc', raiz, 1)
    caixa('topo', (10.5, 25, 5), (0, 0, 5), 'lingote', raiz, 1)
    tubo('selo', 4, 4, 1, (0, 2, 8.2), 'lingote_esc', raiz, lados=18)
    caixa('nave', (4.6, 1.4, 1), (0, 1, 8.6), 'linha_bordado', raiz, 0.2)
    caixa('mastro', (1.2, 4, 1), (0, 3, 8.6), 'linha_bordado', raiz, 0.2)


@item('polvora')
def polvora(raiz):
    bola('saco', 8, (0, 0, 7), 'saco', raiz, (1, 0.9, 0.95))
    tubo('gola', 4.6, 3, 4, (0, 0, 17), 'saco', raiz, lados=14)
    anel('corda', 3.2, 0.9, (0, 0, 13.4), 'couro', raiz)
    bola('po', 3.8, (0, 0, 17), 'po', raiz, (1, 1, 0.5))
    bola('mancha', 3, (1, -6.6, 6.6), 'po', raiz, (1, 0.35, 1))
    bola('monte', 3, (8, -5, 1), 'po', raiz, (1, 0.8, 0.5))


@item('tanga')
def tanga(raiz):
    caixa('cos', (18, 4, 5), (0, 0, 13), 'trapo_p', raiz, 1.6, dobra=0.4)
    caixa('frente', (11, 2.4, 13), (0, -1.6, 6.5), 'trapo_p', raiz, 1, dobra=0.6)
    caixa('barra', (6, 1.6, 6), (-6.6, -0.6, 8.6), 'saco', raiz, 0.8, dobra=0.5)
    caixa('barra2', (6, 1.6, 5), (6.6, -0.6, 9), 'saco', raiz, 0.8, dobra=0.5)
    bola('no', 2.4, (7, -2.4, 13), 'saco', raiz)


@item('prova')
def prova(raiz):
    caixa('lenco', (17, 15, 2), (0, 0, 1), 'lenco_p', raiz, 1, rot=(0, 0, r(14)), dobra=0.6)
    caixa('dobra', (12, 7, 2), (-1.5, 2.5, 2.6), 'lenco_p', raiz, 1, rot=(0, 0, r(-12)), dobra=0.5)
    for k, (x, y) in enumerate([(4, -4), (-5, -4.4), (0, -5)]):
        bola('m%d' % k, 1.5 + (k == 0), (x, y, 2.4), 'lenco_m', raiz, (1.2, 1, 0.3))
    for k, (x, y) in enumerate([(-4, 3), (1, 4.4), (3, 1)]):
        bola('b%d' % k, 0.8, (x, y, 3.8), 'linha_bordado', raiz)


# ---------- câmera, encaixe e saída ----------
ELEV_ICONE = 66        # coisas deitadas: quase de cima
EM_PE = {'ovoMae', 'vidroRaio', 'placaCouraca', 'turbante', 'capuz', 'botas', 'botasCano', 'chapeu', 'capacete', 'bolsos', 'mochLona', 'mochCouro', 'cantil', 'lampiao', 'cerveja', 'moringa',
         'ferramentas', 'tamaras', 'sopa', 'boloTamara', 'ferro', 'cobre', 'sal', 'pederneira', 'fardo', 'oleo', 'polvora', 'tanga'}   # em pé: mais de lado
ROUPAS = {'jaqueta', 'tunica', 'bata', 'sobretudo', 'manto', 'colete', 'placas', 'brigantina', 'calca', 'grevas', 'bombacha', 'calcaAzul'}   # a gola para cima
ARMAS = {'faca', 'espada', 'sabre', 'lanca', 'porrete', 'maca', 'picareta', 'flecha'}   # a ponta para cima

# ---------- v56: as riquezas das terras novas ----------
def _cristal(raiz, nome, r1, comp, pos, mat, inclina, giro, lados=6):
    bpy.ops.mesh.primitive_cone_add(vertices=lados, radius1=r1, radius2=r1 * 0.12, depth=comp)
    d = Vector((math.sin(r(inclina)) * math.cos(r(giro)), math.sin(r(inclina)) * math.sin(r(giro)), math.cos(r(inclina))))
    p = Vector(pos) + d * comp * 0.42
    fs._fim(bpy.context.active_object, nome, mat, raiz, tuple(p), d.to_track_quat('Z', 'Y').to_euler(), liso=False)


@item('salRosa')
def sal_rosa(raiz):
    caixa('b1', (13, 11, 9), (-2, 0, 4.5), 'salrosa', raiz, 0.9, rot=(0, 0, r(14)))
    caixa('b2', (9, 8, 8), (4, 3, 11), 'salrosa_c', raiz, 0.8, rot=(r(8), r(12), r(38)))
    caixa('b3', (7, 6, 6), (8, -5, 3), 'salrosa', raiz, 0.7, rot=(0, 0, r(-20)))
    caixa('b4', (4.5, 4, 4), (-8, -8, 2), 'salrosa_c', raiz, 0.5, rot=(0, 0, r(40)))
    caixa('veio', (13.4, 11.4, 1.4), (-2, 0, 3), 'salrosa_e', raiz, 0.2, rot=(0, 0, r(14)))


@item('enxofre')
def enxofre(raiz):
    fc.rocha('base', 8, (0, 0, 4), 'enx_e', raiz, (1.3, 1, 0.6), 1.6, 3)
    for k, (x, y, c, i, g) in enumerate([(0, 0, 13, 4, 0), (-5, 1, 9, 24, 175), (5, 1, 10, 26, 10), (-2, -4, 8, 24, 250), (3, -4, 7, 32, 300), (8, -2, 5, 48, 340)]):
        _cristal(raiz, 'c%d' % k, 3.2 if k < 3 else 2.4, c, (x, y, 5), 'enx_c' if k % 2 else 'enx', i, g, 5)


@item('bronze')
def bronze_navio(raiz):   # lasca de pá de hélice, quebrada, com zinabre
    bola('pa', 1, (0, 0, 5), 'bronze', raiz, (12, 7.5, 2), rot=(r(12), r(-20), r(24)))
    bola('fio', 1, (1, -1.5, 6.4), 'cobre_moeda', raiz, (9, 3.6, 1.3), rot=(r(12), r(-20), r(24)))
    tubo('cubo', 4.4, 5, 7, (-9, -4, 4), 'bronze_esc', raiz, rot=(r(18), 0, 0), lados=16)
    tubo('furo', 2, 2, 7.4, (-9, -4.4, 4.4), 'po', raiz, rot=(r(18), 0, 0), lados=12)
    for k, (x, y, z, t) in enumerate([(3, 2, 7.4, 2.6), (8, 4, 9, 1.8), (-3, 0.6, 6, 1.6), (5, -3, 7.6, 1.3)]):
        bola('z%d' % k, 1, (x, y, z), 'zinabre', raiz, (t, t * 0.8, 0.8), rot=(0, r(-20), 0))


@item('vidroRaio')
def vidro_raio(raiz):   # a raiz de vidro que o raio deixa na areia
    for k, (x, c, i, g, t) in enumerate([(0, 34, 3, 0, 3.4), (-1, 19, 34, 180, 2.4), (1, 21, 28, 0, 2.5), (0, 13, 50, 200, 1.7), (1, 12, 54, 340, 1.7)]):
        _cristal(raiz, 'c%d' % k, t, c, (x, 0, 3 + (k > 2) * 6), 'raio_c' if k in (1, 4) else 'raio', i, g, 6)
    _cristal(raiz, 'nucleo', 1.5, 26, (0.4, -2.6, 5), 'raio_c', 3, 0, 5)
    fc.rocha('areia', 6, (0, 0, 2.4), 'raio_e', raiz, (1.3, 1, 0.55), 1.4, 6)


@item('madreperola')
def madreperola(raiz):
    bola('casco', 1, (0, 0, 3), 'areia_t' if 'areia_t' in fs.COR else 'osso', raiz, (12, 10.5, 4))
    bola('dentro', 1, (0, -0.6, 5), 'raio_c', raiz, (10.4, 8.8, 3))
    for k, (x, y, a, b, c) in enumerate([(-3, 2, 5, 2, 'salrosa_c'), (3, -1, 5.4, 1.7, 'raio'), (-1, -5, 4.6, 1.5, 'salrosa'), (5, 4, 3, 1.4, 'ovo_p')]):
        bola('ir%d' % k, 1, (x, y, 7.4), c, raiz, (a, b, 0.7), rot=(0, 0, r(-22)))
    bola('perola', 2.5, (-4.4, -2.4, 8.4), 'pluma_c', raiz)


@item('madeira')
def madeira_verde(raiz):
    for k, (x, z, g) in enumerate([(-4.6, 3, 2), (4.6, 3, -2), (0, 8, 5)]):
        caixa('t%d' % k, (8.4, 50, 4.6), (x, 0, z), 'madeira' if k != 1 else 'madeira_escura', raiz, 0.7, rot=(0, 0, r(g)))
        for j in range(3):
            caixa('v%d%d' % (k, j), (0.7, 40 - j * 7, 0.3), (x - 2.4 + j * 2.4, 1 - j, z + 2.4), 'madeira_escura' if k != 1 else 'madeira', raiz, 0.1, rot=(0, 0, r(g)))
    for k, (x, y) in enumerate([(3, 22), (6, 19), (-1, 24)]):
        bola('f%d' % k, 1, (x, y, 11), 'folha_clara' if k % 2 else 'folha', raiz, (2, 4.6, 0.8), rot=(0, 0, r(-30 + k * 35)))


@item('remedio')
def casca_amarga(raiz):
    for k, (x, y, g) in enumerate([(-4, 0, 14), (3.4, 1, -10), (0, -2, 34)]):
        tubo('c%d' % k, 3, 2.7, 20, (x, y, 3 + k * 2), 'madeira_escura' if k % 2 else 'madeira', raiz, rot=(r(90), 0, r(g)), lados=12)
        tubo('o%d' % k, 1.7, 1.7, 20.6, (x, y, 3 + k * 2), 'ovo_p', raiz, rot=(r(90), 0, r(g)), lados=10)
    anel('fio', 6.4, 0.9, (0, -1, 4.6), 'palha', raiz, rot=(r(90), 0, r(6)))
    for k, (x, y, g) in enumerate([(7, 7, -40), (-7, 8, 40), (9, 3, -70)]):
        bola('f%d' % k, 1, (x, y, 6), 'folha_clara' if k % 2 else 'folha', raiz, (2, 4.8, 0.8), rot=(0, 0, r(g)))


@item('ferroCeu')
def ferro_ceu(raiz):
    fc.rocha('m', 10, (0, 0, 7), 'ceu', raiz, (1.2, 1, 0.9), 2.2, 9)
    for k, (x, y, z, t) in enumerate([(-4, -8, 9, 2.6), (4, -9, 6, 2), (1, -6, 14, 2.2), (8, -5, 10, 1.7), (-8, -4, 5, 1.6)]):
        bola('cova%d' % k, 1, (x, y, z), 'ceu_c', raiz, (t, 1.2, t * 0.8))
    caixa('corte', (6, 0.8, 1), (3, -9.6, 9.6), 'ceu_b', raiz, 0.2, rot=(0, r(-24), 0))


@item('pluma')
def pluma(raiz):
    for k in range(9):
        t = k / 8
        for lado in (-1, 1):
            L = 6.4 * math.sin(math.pi * (0.18 + t * 0.72)) + 0.8
            bola('b%d%d' % (k, lado), 1, (lado * L * 0.52 + math.sin(t * 2) * 1.5, -11 + t * 25, 2), 'pluma_e' if k > 6 or (k == 3 and lado > 0) else 'pluma_c', raiz, (L * 0.62, 1.9, 0.6), rot=(0, 0, r(lado * 38)))
    tubo('raque', 0.5, 0.9, 32, (0.6, -1, 2.8), 'chifre_c', raiz, rot=(r(90), 0, r(-3)), lados=8)


@item('ovoMae')
def ovo_mae(raiz):
    bola('ovo', 1, (0, 0, 13), 'ovo_p', raiz, (10.4, 10.4, 13.4))
    for k in range(13):
        a, z = r(k * 137.5 + 200), 4 + (k * 7.3) % 19
        q = math.sqrt(max(0.02, 1 - ((z - 13) / 13.4) ** 2)) * 10.2
        bola('m%d' % k, 1, (math.cos(a) * q, math.sin(a) * q, z), 'ovo_m', raiz, (1.7, 1.7, 1.4))
    for k in range(9):
        a = k * 40
        caixa('g%d' % k, (15, 1.5, 1.5), (math.cos(r(a)) * 9, math.sin(r(a)) * 9, 1.4 + k % 3), 'palha', raiz, 0.3, rot=(0, r(6 * (k % 3 - 1)), r(a + 78)))


# a base (v63): o martelo e os materiais de construir
@item('martelo')
def martelo(raiz):
    tubo('cabo', 1.9, 1.5, 44, (0, -4, 3), 'madeira', raiz, rot=(r(90), 0, 0), lados=12)
    for y in (-22, -17, -12): anel('fita%d' % y, 2, 0.7, (0, y, 3), 'couro', raiz, rot=(r(90), 0, 0))
    caixa('cab', (15, 8.5, 8.5), (-1.5, 19, 3.4), 'metal', raiz, 1.4); caixa('fac', (3.2, 10.5, 10.5), (-10, 19, 3.4), 'ferro_escuro', raiz, 1)
    for s in (-1, 1): caixa('un%d' % s, (9, 2.6, 4), (9.5, 19 + s * 2.6, 3.4), 'metal', raiz, 0.6, rot=(0, r(14), r(s * 9)))


@item('lona')
def lona(raiz):
    for k in range(4): caixa('d%d' % k, (36 - k, 30 - k, 4), (k * .4, 0, 2.2 + k * 4), 'pano' if k % 2 else 'toldo2', raiz, 1.8, rot=(0, 0, r(k * 2 - 3)), dobra=1.2)
    for x in (-9, 9): caixa('c%d' % x, (1.8, 32, 18.4), (x, 0, 9.2), 'arma_corda', raiz, .6)
    anel('no', 3, 1, (9, -9, 19), 'arma_corda', raiz); caixa('rem', (9, 8, 1), (-1, 8, 18), 'toldo', raiz, .3, rot=(0, 0, r(12)))


@item('pedra')
def pedra(raiz):
    for k, (x, y, z, q) in enumerate(((-6, 3, 5, 8.5), (7, 4, 5, 7.5), (0, -6, 4.4, 7.5), (1, 2, 13, 6.4))): fc.rocha('p%d' % k, q, (x, y, z), 'pedra' if k % 2 else 'pedra_escura', raiz, (1.15, 1, .8), 2, k + 3)


@item('barro')
def barro(raiz):
    for k, (x, y, z) in enumerate(((-6, 5, 3.4), (6, 5, 3.4), (-6, -5, 3.4), (6, -5, 3.4), (0, 1, 9.6))): caixa('t%d' % k, (11, 8.6, 6), (x, y, z), 'barro_jarro' if k % 2 else 'barro', raiz, 1.5, rot=(0, 0, r(k * 5 - 8)), dobra=.8)


@item('chapa')
def chapa(raiz):
    for k in range(2): caixa('c%d' % k, (36, 30, 2.4), (k * 2, k * 2 - 1, 2 + k * 3), 'ferrugem' if k == 0 else 'metal', raiz, .5, rot=(0, r(k * 2), r(k * 6 - 4)), dobra=.7)
    for i in range(4):
        for s in (-1, 1): bola('r%d%d' % (i, s), 1.3, (-12 + i * 9, s * 11 + 1, 6.8), 'ferro_escuro', raiz, seg=8)
    caixa('mc', (12, 5, .6), (6, 0, 6.8), 'ferrugem', raiz, .2, rot=(0, 0, r(20)))


@item('legume')
def legume(raiz):   # três pimentões da horta, amarrados pelo cabo
    for k, (x, y, z, c) in enumerate(((-8, 3, 7, 'tinta_x'), (8, 3, 7, 'latao'), (0, -5, 7.5, 'tinta_x'))):
        bola('p%d' % k, 1, (x, y, z), c, raiz, (6.8, 6.8, 8.4)); tubo('c%d' % k, 1.5, .9, 7, (x + 1, y, z + 10), 'folha', raiz, rot=(0, r(14), 0), lados=8)


@item('couroBom')
def couro_bom(raiz):   # o couro curtido: enrolado, com uma correia
    tubo('ro', 9, 9, 38, (0, 3, 9), 'couro', raiz, rot=(0, r(90), 0), lados=22); tubo('mi', 5.5, 5.5, 38.6, (0, 3, 9), 'arma_corda', raiz, rot=(0, r(90), 0), lados=18); tubo('m2', 3.6, 3.6, 39, (0, 3, 9), 'couro', raiz, rot=(0, r(90), 0), lados=18)
    caixa('ab', (38, 17, 2.4), (0, -8, 1.6), 'couro', raiz, 1, dobra=.8)
    for x in (-10, 10): anel('co%d' % x, 9.4, 1.1, (x, 3, 9), 'arma_corda', raiz, rot=(0, r(90), 0))


def encaixa(raiz, fw, fh, folga=2.5):
    """Escala e centraliza o modelo para ocupar o quadro, com folga para o contorno."""
    sc = bpy.context.scene
    cam = sc.camera
    rot = cam.matrix_world.to_3x3()
    direita, cima = rot @ Vector((1, 0, 0)), rot @ Vector((0, 1, 0))
    for _ in range(4):
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        xs, ys = [], []
        for o in raiz.children_recursive:
            if o.type != 'MESH':
                continue
            oe = o.evaluated_get(dg)
            me = oe.to_mesh()
            M = oe.matrix_world
            for v in me.vertices:
                p = world_to_camera_view(sc, cam, M @ v.co)
                xs.append(p.x); ys.append(p.y)
            oe.to_mesh_clear()
        w, h = (max(xs) - min(xs)) * fw, (max(ys) - min(ys)) * fh
        k = min((fw - 2 * folga) / w, (fh - 2 * folga) / h)
        cx, cy = ((max(xs) + min(xs)) / 2 - 0.5) * fw, ((max(ys) + min(ys)) / 2 - 0.5) * fh
        raiz.location -= direita * cx + cima * cy
        raiz.scale = tuple(s * k for s in raiz.scale)
        raiz.location *= k


def de_um(id_):
    d = ITENS[id_]
    fw, fh = d['w'] * PX, d['h'] * PX
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fs.MATS.clear()
    fs.DOBRA = None
    fc.ROCHA = None
    fs.ELEV = 22 if id_ in ('botas', 'botasCano') else 34 if id_ in EM_PE else ELEV_ICONE
    fs.FW, fs.FH, fs.OX, fs.OY = fw, fh, fw // 2, fh // 2
    raiz = vazio('raiz', (0, 0, 0))
    f = FAZ[id_]
    f(raiz, id_) if f.__code__.co_argcount == 2 else f(raiz)
    if id_ in ARMAS or id_ in ROUPAS:
        raiz.rotation_euler = (0, 0, math.pi)
    if id_ == 'arco':
        raiz.rotation_euler = (0, 0, math.pi / 2)
    fs.cena()
    encaixa(raiz, fw, fh)
    tmp = tempfile.mkdtemp(prefix='rahal_ic_')
    b = os.path.join(tmp, id_)
    for qual in ('luz', 'cor', 'prof'):
        fs.render('%s_%s.png' % (b, qual), qual)
    img = fs.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
    Image.fromarray(img).save(os.path.join(SAIDA, id_ + '.png'))
    print('pronto:', id_, fw, fh, flush=True)
    return [fw, fh]


def main():
    os.makedirs(SAIDA, exist_ok=True)
    pedidos = [a for a in sys.argv[1:] if not a.startswith('-')] or [i for i in ITENS if i in FAZ]
    faltam = [i for i in ITENS if i not in FAZ]
    if faltam:
        print('sem modelo (fica o desenho antigo):', faltam)
    arq = os.path.join(AQUI, 'arte', 'icones.json')
    info = json.load(open(arq)) if os.path.exists(arq) else {}
    for i in pedidos:
        info[i] = de_um(i)
    with open(arq, 'w') as f:
        json.dump(info, f, indent=1)


if __name__ == '__main__':
    main()
