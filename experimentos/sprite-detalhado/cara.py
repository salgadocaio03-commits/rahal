"""Rahal: as peças da criação de personagem. O corpo sai do heroi.py (homem, mulher, lagarta, cascob...: corpos sem cabeça);
aqui saem a cabeça, o cabelo, a barba, as cristas, as antenas e os enfeites, cada um na sua folha, e as marcas (cara_marcas.py).

    python3 cara.py mapas homem                 # onde o corpo está em cada quadro (o que fica na frente da cabeça). Uma vez por corpo
    python3 cara.py folhas humano rosto1 cab_moicano_t ...    # as peças de cabeça: arte/heroi/cara/<raça>_<peça>.png
    python3 cara.py retrato humano [peça ...]   # as mesmas peças grandes, de frente, para o menu
    python3 cara.py lista humano

A cabeça é dura: a mesma peça na mesma inclinação dá sempre o mesmo desenho. Então cada peça é desenhada uma vez por inclinação
(umas 450, no lugar de 937 quadros) e cada quadro só diz onde ela cai e o que o braço ou o ombro esconde dela."""
import json
import math
import os
import random
import sys
import tempfile

import heroi as H
from heroi import CAB, F, G, LADOS, N, anel, bola, bpy, caixa, em_volta, fio, r, tubo, vazio
import numpy as np
from mathutils import Matrix
from PIL import Image
from gente import franja, mechas
from gente2 import barba as barba_cheia, cabelao, cone, lagarto

SAIDA = os.path.join(H.SAIDA, 'cara')
MAPAS = os.environ.get("MAPAS", "/tmp/rahal_mapas")
RETRATO = (70, 74, 35, 162)
CORPO = {'humano': 'homem', 'escamado': 'lagarto', 'casco': 'cascoa'}
# cores só das peças daqui: cada uma é uma chave que o jogo troca pela escolhida
EXTRA = {'mecha': '#7a3c9c', 'mecha_clara': '#a264c4', 'raspado': '#8a6a52', 'tinta': '#24384a', 'chifre': '#7e6a52', 'chifre_claro': '#b09a78',
         'enfeite': '#d9a032', 'pluma': '#b03434', 'pluma_clara': '#dc6c50', 'couro_olho': '#33241a', 'sobrancelha': '#4a3020', 'pintura': '#8e2a22', 'mancha': '#2c3a2e', 'labio': '#a8524a'}
BARBA = ('barba', 'barba_clara', 'barba_escura')
EXTRA.update(barba='#6a4a34', barba_clara='#8e6648', barba_escura='#4a3122')


# ---------- humano: rostos ----------
def olhos(c, z=0.4, abre=1.0):
    for s in (-1, 1):
        x = 4.7 * s
        caixa('olho_%d' % s, (4.0, 1.0, 2.7 * abre), (x, -11.75, z), 'olho_branco', c, 0.4, rot=(0, 0, r(14 * s)))
        caixa('iris_%d' % s, (2.0, 1.0, 2.7 * abre), (x - 0.35 * s, -12.15, z), 'iris', c, 0.2, rot=(0, 0, r(14 * s)))
        caixa('pupila_%d' % s, (1.0, 0.8, 1.6), (x - 0.35 * s, -12.45, z + 0.2), 'olho', c, 0.1, rot=(0, 0, r(14 * s)))
        caixa('brilho_%d' % s, (0.6, 0.6, 0.6), (x - 0.75, -12.9, z + 0.8), 'olho_branco', c, 0)
        caixa('palpebra_%d' % s, (4.6, 0.9, 0.55), (x, -11.8, z - 1.65), 'pele_funda', c, 0.1, rot=(0, 0, r(14 * s)))
        caixa('cilio_%d' % s, (4.6, 1.0, 0.75), (x, -12.0, z + 1.75), 'olho', c, 0.2, rot=(0, 0, r(14 * s)))


def cara_h(c, queixo, cq=(0, -4.6, -8.2), rq=8.5, maca=0.0, cova=0.0, cranio=(1, 0.95, 1.08)):
    bola('cranio', 13, (0, 0, 0), 'pele', c, esc=cranio, seg=32)
    bola('queixo', rq, cq, 'pele', c, esc=queixo, seg=26)
    for s in (-1, 1):
        bola('orelha_%d' % s, 3.6, (12.6 * s, 0.8, -1.2), 'pele', c, esc=(0.45, 0.85, 1.2))
        bola('orelha_dentro_%d' % s, 1.7, (13.9 * s, 0.2, -1.0), 'pele_funda', c, esc=(0.4, 0.8, 1.2))
        if maca:
            bola('maca_%d' % s, 3.5 * maca, (7.2 * s, -8.2, -3.4), 'pele', c, esc=(1, 0.7, 0.7))
        if cova:
            caixa('cova_%d' % s, (0.9, 0.9, 5.0), (8.3 * s, -8.8, -6.4), 'pele_funda', c, 0.3, rot=(0, r(-16 * s), r(36 * s)))
    olhos(c)


ROSTOS = {
    'rosto1': lambda c: cara_h(c, (1.0, 1.0, 0.92)),                                            # oval
    'rosto2': lambda c: cara_h(c, (1.24, 1.03, 0.94), maca=0.9),                                # quadrado
    'rosto3': lambda c: cara_h(c, (1.14, 1.0, 0.84), (0, -3.8, -6.6), 9.4, maca=1.05),           # redondo
    'rosto4': lambda c: cara_h(c, (0.84, 1.0, 1.0), (0, -4.6, -8.8), maca=1.0, cova=1),          # fino, de maçã alta
    'rosto5': lambda c: cara_h(c, (0.96, 1.0, 1.16), (0, -4.4, -9.6), cova=1),                   # comprido
    'rosto6': lambda c: cara_h(c, (1.30, 1.06, 1.02), (0, -4.8, -8.6), 8.8, maca=1.1),           # largo, de queixo forte
}
NARIZES = {   # (largura, comprimento, altura, ponta)
    'nariz1': (0.8, 0.9, 1.15, 0), 'nariz2': (1.05, 1.0, 1.35, 0), 'nariz3': (1.55, 1.1, 1.1, 0), 'nariz4': (1.0, 1.7, 1.75, 1), 'nariz5': (1.25, 1.35, 1.5, 2)}


def nariz(c, n):
    larg, comp, alt, tipo = NARIZES[n]
    bola('nariz', 1.9, (0, -12.5, -2.6), 'pele', c, esc=(0.9 * larg, 1.0 * comp, alt), seg=14)
    caixa('nariz_sombra', (2.8 * larg, 1, 0.9), (0, -12.9, -2.6 - 1.75 * alt), 'pele_funda', c, 0.2)
    for s in (-1, 1):
        bola('asa%d' % s, 0.95, (1.5 * larg * s, -12.4, -3.9), 'pele', c, esc=(1, 1, 0.9), seg=8)
    if tipo == 1:      # de gavião: o osso alto
        bola('osso', 1.5, (0, -12.9, -0.6), 'pele', c, esc=(0.75, 1.2, 1.3), seg=12)
    if tipo == 2:      # quebrado: torto para um lado
        bola('torto', 1.4, (0.9, -12.9, -1.0), 'pele', c, esc=(0.9, 1.1, 1.1), seg=12)
        caixa('torto_l', (0.6, 0.8, 2.6), (-0.5, -13.3, -1.2), 'pele_funda', c, 0.2, rot=(0, r(20), 0))


# ---------- humano: cabelos. Cada um devolve nada; quem fica embaixo do chapéu ('b') e quem some com ele ('t') é decidido pela altura ----------
def costeletas(c, comp=8.4):
    for s in (-1, 1):
        caixa('costeleta_%d' % s, (1.7, 3.8, comp), (12.3 * s, -2.0, 3.6 - comp / 2), 'cabelo', c, 0.6)


def nuca(c, comp=1.0, sem=3, raio=13.0):
    rnd = random.Random(sem)
    for k in range(9):
        a = 180 + (k - 4) * 21
        x, y = em_volta(raio, a)
        fio('nuca%d' % k, [(x, y + 0.6, 1), (x * 1.04, y * 1.02 + 0.8, 1 - 7 * comp), (x * 0.94 + rnd.uniform(-1, 1), y * 0.98 + 1.4, 1 - 12.4 * comp - (k % 3) * 1.6)], 1.7, CAB[k % 3], c)


def couro(c, mat='raspado', rr=13.5):
    bola('couro', rr, (0, 0.9, 1.6), mat, c, esc=(1, 1, 1.02), seg=32)
    # a linha da testa e das têmporas: o rosto fica de fora
    o = bpy.data.objects['couro']
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -1.5 and v.co.z < 7.4 - (3.4 if abs(v.co.x) > 9 else 0) or v.co.z < -3.6 - 0.34 * v.co.y], context='VERTS')
    bm.to_mesh(o.data); bm.free()


def c_raspado(c): couro(c)
def c_curto(c): mechas(c, CAB, 3, raio=13.2, comp=0.62, solto=0.04, frente=False); costeletas(c, 6)
def c_revolto(c): costeletas(c); nuca(c); mechas(c, CAB, 14, raio=13.4, comp=1.0, solto=0.12); franja(c, CAB, 12, n=13, baixo=8.4, lado=4.5)
def c_espetado(c): costeletas(c, 7); mechas(c, CAB, 22, raio=13.5, comp=1.25, solto=0.75); franja(c, CAB, 9, baixo=6.2, lado=-3)


def c_penteado(c):       # para trás, com brilho
    costeletas(c, 6); mechas(c, CAB, 14, raio=13.3, comp=1.15, solto=0.0, fluxo=(0, 1, -0.1)); nuca(c, 0.8)
    for k in range(13):
        x = -10.8 + k * 1.8
        fio('pent%d' % k, [(x, -math.sqrt(max(9, 13.4 ** 2 - x * x)) + 0.6, 8.2 - abs(x) * 0.14), (x * 0.94, -5, 15.6 - abs(x) * 0.34), (x * 0.9, 5, 15.2 - abs(x) * 0.34), (x * 0.9, 12.6, 6)], 1.35, CAB[k % 3], c)


def c_topete(c):
    mechas(c, CAB, 3, raio=13.2, comp=0.62, solto=0.03, frente=False); costeletas(c, 9)
    for k in range(13):
        x = -9.6 + k * 1.6
        h = 7.4 - abs(x) * 0.34
        fio('top%d' % k, [(x, -11.2, 8.8), (x * 1.06 + 1, -14.6, 12 + h), (x * 1.0 + 2.2, -8.4, 15.6 + h), (x * 0.9 + 1.6, 1.4, 14.8)], 2.1, CAB[k % 3], c)


def c_moicano(c):
    couro(c)
    for k in range(13):
        a = r(-50 + k * 15)
        cone('mo%d' % k, 3.0, 0.5, 12 - abs(k - 4) * 0.7, ('mecha', 'mecha_clara', 'mecha')[k % 3], c, (0, 1 + math.sin(a) * 14.0, 1.5 + math.cos(a) * 14.0), (-a, 0, 0), 7, True)


def crespo(c, rr, alto, n, sem):
    rnd = random.Random(sem)
    bola('cresp', rr, (0, 4.6, alto), 'cabelo', c, esc=(1.12, 1.0, 1.0), seg=30)
    for k in range(n):
        la, lo = math.asin(rnd.uniform(-0.35, 1)), rnd.uniform(0, 6.283)
        d = (math.cos(la) * math.sin(lo), -math.cos(la) * math.cos(lo), math.sin(la))
        if d[1] < -0.3 and d[2] < 0.12:
            continue
        bola('cr%d' % k, rnd.uniform(2.1, 3.1), (d[0] * (rr + 2.0), 4.6 + d[1] * (rr + 0.2), alto + d[2] * rr), CAB[k % 3], c, seg=8)


def c_black(c): crespo(c, 15.4, 7.0, 170, 4)
def c_crespinho(c): crespo(c, 12.6, 3.6, 150, 6); costeletas(c, 6)


def c_dreads(c):
    mechas(c, CAB, 14, raio=13.3, comp=0.8, solto=0.0, frente=False); rnd = random.Random(9)
    for k in range(22):
        g = 74 + 212 * k / 21
        x, y = em_volta(13.2, g)
        fio('dr%d' % k, [(x * 0.45, y * 0.45, 14.6), (x * 1.02, y * 1.02 + 0.6, 6), (x * 1.14, y * 1.1 + 0.6, -8), (x * 1.1 + rnd.uniform(-1.6, 1.6), y * 1.1 + 1, -24 - rnd.uniform(0, 7))], 2.0, CAB[k % 3], c)
        if k % 4 == 1:
            anel('drc%d' % k, 2.0, 0.9, (x * 1.13, y * 1.1 + 0.8, -15), 'enfeite', c)


def trancado(c, nome, ini, fim, n, g):
    for k in range(n):
        p = tuple(a + (b - a) * k / n + (0.9 * (-1) ** k if i == 0 else 0) for i, (a, b) in enumerate(zip(ini, fim)))
        bola('%s%d' % (nome, k), g * (1 - 0.35 * k / n), p, CAB[k % 3], c, esc=(1.1, 1, 0.85), seg=14)
    anel(nome + '_an', g * 0.72, 0.9, fim, 'enfeite', c)


def c_trancas(c):
    mechas(c, CAB, 14, raio=13.3, comp=1.0, solto=0.0, frente=False)
    for s in (-1, 1):
        fio('rep%d' % s, [(0.6 * s, -13.0, 9.6), (6.5 * s, -11.6, 9.4), (12 * s, -5, 4)], 2.2, CAB[1], c)
        trancado(c, 'tr%d' % s, (13 * s, -3, -4), (11 * s, -11, -36), 12, 3.6)


def c_tranca(c):         # uma só, nas costas
    mechas(c, CAB, 14, raio=13.3, comp=1.1, solto=0.0, fluxo=(0, 1, -0.3)); costeletas(c, 6)
    trancado(c, 'tra', (0, 13.5, -2), (0, 15.5, -42), 14, 4.4)


def c_rabo(c):           # rabo de cavalo
    mechas(c, CAB, 14, raio=13.3, comp=1.1, solto=0.0, fluxo=(0, 1, 0.3))
    anel('rb_an', 3.0, 1.2, (0, 13.6, 8.6), 'enfeite', c, rot=(r(64), 0, 0)); rnd = random.Random(2)
    for k in range(15):
        a = k / 15 * 6.283
        dx, dz = math.cos(a) * 2.4, math.sin(a) * 2.4
        fio('rb%d' % k, [(dx * 0.6, 12.6, 8.6 + dz * 0.6), (dx * 1.2, 19.4, 9.4 + dz), (dx * 1.5, 21.6, -4 + dz), (dx * 0.9 + rnd.uniform(-0.8, 0.8), 18.6, -24 - rnd.uniform(0, 6))], 1.9, CAB[k % 3], c)


def c_coque(c):
    mechas(c, CAB, 14, raio=13.3, comp=1.1, solto=0.0, fluxo=(0, 1, 0.5)); bola('cq', 7.0, (0, 8.5, 16.5), 'cabelo', c, seg=20)
    for k, g in enumerate((20, 80, 140)):
        anel('cqv%d' % k, 6.4, 1.1, (0, 8.5, 16.5), CAB[1 + k % 2], c, rot=(r(g), r(g * 0.6), 0))
    fio('mecha_solta', [(-9.6, -9.6, 9), (-12.6, -8.6, 1), (-11.6, -8.8, -8)], 1.0, 'cabelo_claro', c)


def c_comprido(c): mechas(c, CAB, 14, raio=13.4, comp=1.1, solto=0.02); franja(c, CAB, 5, n=9, baixo=9.4, lado=-6); cabelao(c, CAB, comp=34, n=24, de=68, solto=2.6, grossura=1.9)
def c_chanel(c): mechas(c, CAB, 14, raio=13.5, comp=1.1, solto=0.02); franja(c, CAB, 7, n=15, baixo=6.4, lado=0.6); cabelao(c, CAB, comp=17, n=30, de=62, solto=1.4, grossura=2.1, semente=6)


def c_lado(c):           # metade raspada, metade jogada
    couro(c)
    for k in range(20):
        y = 12 - k * 1.25
        fio('ld%d' % k, [(-2.6, y * 0.9, 15.4 - abs(y) * 0.28), (7, y, 15.2 - abs(y) * 0.30), (14.4, y * 1.0, 5), (13.6, y * 0.9 - 1.0, -7 - k % 3 * 2.4)], 2.0, CAB[k % 3], c)


def c_nago(c):           # tranças rentes, da testa para a nuca
    couro(c)
    for k in range(9):
        x = -10.4 + k * 2.6
        b = math.sqrt(max(6, 14.0 ** 2 - x * x))
        for q in range(15):
            a = r(-52 + q * 11.6)
            bola('ng%d_%d' % (k, q), 1.45, (x * (1 - 0.1 * abs(math.sin(a))), 0.9 + math.sin(a) * b, 1.8 + math.cos(a) * b), CAB[(q + k) % 3], c, esc=(0.95, 1, 1), seg=8)
        if k % 2 == 0:
            trancado(c, 'ngp%d' % k, (x * 0.9, 12.4, -6), (x * 0.9, 13.6, -24), 9, 1.9)


CABELOS = {'raspado': c_raspado, 'curto': c_curto, 'revolto': c_revolto, 'espetado': c_espetado, 'penteado': c_penteado, 'topete': c_topete, 'moicano': c_moicano,
           'black': c_black, 'crespinho': c_crespinho, 'dreads': c_dreads, 'trancas': c_trancas, 'tranca': c_tranca, 'rabo': c_rabo, 'coque': c_coque,
           'comprido': c_comprido, 'chanel': c_chanel, 'lado': c_lado, 'nago': c_nago}


# ---------- humano: barbas ----------
def b_bigode(c, grande=1.0):
    for s in (-1, 1):
        fio('big%d' % s, [(0.3 * s, -13.3, -5.9), (3.4 * s, -13.2, -6.6), (6.6 * s * grande, -11.6, -7.4 - 1.4 * grande), (7.8 * s * grande, -10.6, -6.0 - 2 * grande)], 1.15, BARBA[(s + 1) // 2], c)
def b_cavanhaque(c):
    b_bigode(c, 0.72); rnd = random.Random(2)
    for k in range(13):
        x = -3.8 + k * 0.64
        fio('cav%d' % k, [(x, -12.6, -10.4), (x * 0.9, -13.4, -14.0), (x * 0.5 + rnd.uniform(-0.3, 0.3), -12.4, -18.6 + abs(x) * 0.5)], 0.95, BARBA[k % 3], c)
def b_curta(c): barba_cheia(c, 2.4, 1.06, BARBA, n=19, volume=8.5)
def b_cheia(c): barba_cheia(c, 6.5, 1.12, BARBA, n=21, volume=9.0)
def b_longa(c): barba_cheia(c, 19, 1.12, BARBA, n=23, volume=9.4)
def b_trancada(c):
    barba_cheia(c, 5, 1.1, BARBA, n=19, volume=8.9)
    for s in (-1, 1):
        for k in range(9):
            bola('bt%d%d' % (s, k), 2.1 * (1 - 0.03 * k), (3.0 * s + 0.5 * (-1) ** k, -13.6 + k * 0.12, -15.4 - k * 2.0), BARBA[k % 3], c, esc=(1.1, 1, 0.85), seg=10)
        anel('bta%d' % s, 1.5, 0.8, (3.0 * s, -12.6, -33), 'enfeite', c)
def b_suicas(c):
    b_bigode(c, 1.0); rnd = random.Random(4)
    for s in (-1, 1):
        for k in range(11):
            a = (100 - k * 5.4) * s
            x, y = em_volta(12.4, a)
            fio('su%d%d' % (s, k), [(x, y - 0.6, 2 - k * 0.9), (x * 1.06, y - 1.4, -4 - k * 0.5), (x * 0.96 + rnd.uniform(-0.5, 0.5), y - 1.8, -10.4 - k * 0.25)], 1.35, BARBA[k % 3], c)


BARBAS = {'bigode': b_bigode, 'cavanhaque': b_cavanhaque, 'curta': b_curta, 'cheia': b_cheia, 'longa': b_longa, 'trancada': b_trancada, 'suicas': b_suicas}


# ---------- enfeites de quem tem orelha ----------
def e_brinco(c):
    for s in (-1, 1):
        anel('br%d' % s, 1.9, 0.55, (14.2 * s, 0.2, -7.2), 'enfeite', c, rot=(0, r(90), 0))
def e_pendente(c):
    for s in (-1, 1):
        fio('pd%d' % s, [(14.0 * s, 0.2, -5), (14.2 * s, 0.2, -9)], 0.5, 'enfeite', c); cone('pdc%d' % s, 1.7, 0.3, 4.6, 'enfeite', c, (14.2 * s, 0.2, -11.4), (r(180), 0, 0), 6)
def e_tapa(c):
    bola('tapa', 4.2, (4.9, -10.4, 0.6), 'couro_olho', c, esc=(1.02, 0.62, 0.98), seg=18)
    alt = lambda g: 6.2 - 3.9 * math.cos(r(g - 24))      # encostada no crânio: serve também em quem é careca
    pts = [em_volta(13.0 * math.sqrt(1 - (alt(g) / 14.04) ** 2) + 0.45, g, 0.95) + (alt(g),) for g in range(0, 361, 15)]
    fio('tapa_c', pts, 0.75, 'couro_olho', c)
def e_argola_nariz(c): anel('anr', 1.5, 0.45, (0, -14.2, -5.2), 'enfeite', c, rot=(r(78), 0, 0))


ENF_H = {'brinco': e_brinco, 'pendente': e_pendente, 'tapaolho': e_tapa, 'argolanariz': e_argola_nariz}


# ---------- Escamado ----------
def cabeca_e(c, foc, grosso=0.96, alto=1.0, bico=False):
    antes = set(bpy.data.objects); J2 = {'pelve': vazio('sobra_p', (0, 0, 0))}
    lagarto(J2, vazio('sobra_t', (0, 0, 0)), c, foc=foc, crista=None, grosso=grosso)
    for o in [o for o in bpy.data.objects if o not in antes and o.parent != c]:
        bpy.data.objects.remove(o)
    for s in (-1, 1):
        for k in range(3):
            bola('esc_t%d%d' % (s, k), 2.0, (3.4 * s, -4.6 + k * 4.6, 12.2 + (0.6 if k else 0)), 'escamas', c, esc=(1, 1.2, 0.5), seg=10)
        if bico:
            cone('pres%d' % s, 1.3, 0.2, 5.4, 'garra', c, (5.2 * s, -15.4, -8.6), (r(180), 0, 0), 7, True)
    if alto != 1:
        for o in [o for o in bpy.data.objects if o.parent == c and o.name.startswith(('focinho', 'mandibula', 'boca', 'narina'))]:
            o.matrix_basis = Matrix.Diagonal((alto, 1, 1, 1)) @ o.matrix_basis


FOCINHOS = {'rosto1': lambda c: cabeca_e(c, 0.86), 'rosto2': lambda c: cabeca_e(c, 0.5), 'rosto3': lambda c: cabeca_e(c, 1.3), 'rosto4': lambda c: cabeca_e(c, 0.95, bico=True, alto=1.24)}


def cr_espinhos(c):
    for k in range(9):
        a = r(-26 + k * 18)
        cone('cr%d' % k, 2.5, 0.2, 12.5 - abs(k - 3), 'crista' if k % 2 else 'crista_clara', c, (0, 2 + math.sin(a) * 15.0, 1 + math.cos(a) * 14.6), (-a - r(24), 0, 0), 5)
        if 0 < k < 7:
            for s in (-1, 1):
                cone('crl%d%d' % (k, s), 1.6, 0.2, 6.0, 'crista', c, (4.4 * s, 2 + math.sin(a) * 13.4, 1 + math.cos(a) * 12.8), (-a - r(24), r(20 * s), 0), 4)
def cr_barbatana(c):
    for k in range(9):
        a = r(-40 + k * 19); cone('bt%d' % k, 1.5, 0.2, 19 - abs(k - 3) * 1.8, 'garra', c, (0, 2 + math.sin(a) * 14.0, 1 + math.cos(a) * 13.6), (-a - r(20), 0, 0), 6)
        b = r(-31 + k * 19); o = cone('btm%d' % k, 5.4, 2.4, 14 - abs(k - 3) * 1.4, ('crista', 'crista_clara')[k % 2], c, (0, 2 + math.sin(b) * 13.0, 1 + math.cos(b) * 12.6), (-b - r(20), 0, 0), 4); o.scale = (0.16, 1, 1)
def cr_chifres(c):
    for s in (-1, 1):
        for k in range(8):
            bola('cf%d%d' % (s, k), 4.0 - k * 0.38, (s * (7.0 + k * 1.3), 1.0 + k * 2.4, 11.6 + 6.4 * math.sin(k * 0.36)), ('chifre', 'chifre_claro')[k % 2], c, seg=14)
def cr_carneiro(c):
    for s in (-1, 1):
        for k in range(15):
            a = r(70 - k * 22); rr = 8.0 - k * 0.26
            bola('cn%d%d' % (s, k), 4.2 - k * 0.22, (s * (11.4 + k * 0.42), 5.0 + math.cos(a) * rr, 4.6 + math.sin(a) * rr), ('chifre', 'chifre_claro')[k % 2], c, seg=14)
def cr_lados(c):
    for s in (-1, 1):
        for k in range(6):
            cone('ep%d%d' % (s, k), 1.9, 0.2, 13 - k, ('crista', 'crista_clara')[k % 2], c, (s * (5 + k * 1.3), 5 + k * 1.4, 12 - k * 2.4), (r(-52), r(s * (24 + k * 12)), 0), 6)
def cr_leque(c):
    for s in (-1, 1):
        for k in range(5):
            o = cone('leque_%d%d' % (s, k), 3.2, 0.3, 16 - k * 1.5, 'crista' if k % 2 else 'crista_clara', c, (13.6 * s, 7, 8 - k * 4.4), (r(-52), r((30 + k * 21) * s), 0), 4); o.scale = (1, 0.42, 1)
def cr_placas(c):
    for k in range(7):
        a = r(-16 + k * 21); o = cone('pla%d' % k, 5.0 - abs(k - 3) * 0.4, 2.4, 6.4 - abs(k - 2) * 0.5, 'escamas' if k % 2 else 'crista', c, (0, 2 + math.sin(a) * 14.2, 1 + math.cos(a) * 13.8), (-a - r(14), 0, 0), 5); o.scale = (1.0, 0.55, 1)
def cr_unico(c):
    for k in range(6):
        bola('un%d' % k, 3.6 - k * 0.46, (0, -10.6 - k * 1.5, 9.4 + k * 2.3 + k * k * 0.12), ('chifre', 'chifre_claro')[k % 2], c, seg=14)
    for s in (-1, 1):
        cone('uns%d' % s, 2.2, 0.2, 7, 'chifre', c, (7.4 * s, 2, 12.4), (r(-30), r(24 * s), 0), 7, True)


CRISTAS = {'espinhos': cr_espinhos, 'barbatana': cr_barbatana, 'chifres': cr_chifres, 'carneiro': cr_carneiro, 'lados': cr_lados, 'leque': cr_leque, 'placas': cr_placas, 'unico': cr_unico}


def q_barbatana(c):
    for s in (-1, 1):
        for k in range(4):
            cone('barb_%d%d' % (s, k), 2.6, 0.2, 10 - k * 1.4, 'crista' if k % 2 else 'crista_clara', c, (11.6 * s, 3.4 + k * 1.2, -1 - k * 3.0), (r(-66), r((38 + k * 16) * s), 0), 4).scale = (1, 0.42, 1)
def q_placas(c):
    for s in (-1, 1):
        for k in range(3):
            cone('placa_q%d%d' % (s, k), 2.7 - k * 0.3, 0.3, 6.6 - k, 'garra' if k == 1 else 'escamas', c, (11.2 * s, -3.4 + k * 4.4, -5.4 - k * 0.6), (r(-28 - k * 22), r(118 * s), 0), 5)
def q_barbicha(c):
    for k in range(5):
        for s in (-1, 1) if k else (0,):
            cone('bb%d%d' % (k, s), 1.7, 0.2, 9 - k * 0.9, 'crista' if k % 2 else 'crista_clara', c, (s * (1.2 + k * 1.3), -12.4 + k * 2.6, -15.4 + k * 0.5), (r(168), 0, 0), 5)


QUEIXOS = {'barbatana': q_barbatana, 'placas': q_placas, 'barbicha': q_barbicha}


def e_argolas_e(c):
    for s in (-1, 1):
        for k in range(2):
            anel('ae%d%d' % (s, k), 1.7, 0.55, (10.6 * s, 1.0 + k * 4, 9.6 - k * 1.0), 'enfeite', c, rot=(0, r(70 * s), 0))
def e_tapa_e(c):
    bola('tapa', 5.4, (8.4, -8.8, 4.8), 'couro_olho', c, esc=(0.95, 0.98, 0.95), seg=18)
    pts = []
    for g in range(50, 400, 14):      # encostada no crânio (raio 12,2 esticado, centro em 0, 2, 1)
        z = 6.2 + 2.4 * math.cos(r(g - 40)); q = math.sqrt(1 - ((z - 1) / 11.96) ** 2)
        pts.append((math.sin(r(g)) * (12.44 * q + 0.8), 2 - math.cos(r(g)) * (14.15 * q + 0.8), z))
    fio('tapa_c', pts, 0.75, 'couro_olho', c)


ENF_E = {'argolas': e_argolas_e, 'tapaolho': e_tapa_e}


# ---------- Casco ----------
def elmo(c):
    bola('cranio', 12.6, (0, 0.8, 2.0), 'pele', c, esc=(0.98, 1.0, 1.0), seg=32)
    caixa('queixo', (17, 16, 9), (0, -2.0, -8.2), 'pele', c, 3.4)
    for dx in (-1.3, 0, 1.3):
        fio('faixa_m%d' % (dx * 2), [(dx, 0.8 + math.sin(r(a)) * 12.5, 2.0 + math.cos(r(a)) * 12.5) for a in range(-50, 111, 16)], 0.9, 'chapa', c)
    an = tubo('testeira', 13.2, 13.2, 3.4, (0, 0.6, 7.8), 'chapa', c, lados=32); an.rotation_euler = (r(3), 0, 0)
    for s in (-1, 1):
        tubo('disco_%d' % s, 4.6, 4.6, 3.2, (12.0 * s + (1.6 if s < 0 else -1.6), 0.6, 0.6), 'chapa', c, rot=(0, r(90), 0), lados=20)
        tubo('disco2_%d' % s, 2.6, 2.6, 4.6, (12.0 * s + (2.3 if s < 0 else -2.3), 0.6, 0.6), 'metal', c, rot=(0, r(90), 0), lados=6)
        for k in range(3):
            bola('reb_t%d%d' % (s, k), 0.95, em_volta(13.4, (18 + k * 30) * s) + (6.0,), 'metal', c, seg=8)
        fio('mang_c%d' % s, [(9.5 * s, -6, -8), (12 * s, -1, -11), (8 * s, 5, -13)], 1.1, 'junta_escura', c)


def luz(c, nome, x, z, g=3.1, y=-11.7):
    tubo('olho_' + nome, g, g, 1.8, (x, y, z), 'olho_casco', c, rot=(r(90), 0, 0), lados=18)
    bola('olho_c' + nome, g * 0.48, (x, y - 1.9, z + 0.2), 'olho_casco_claro', c, seg=10)


def v_dois(c):
    elmo(c); caixa('visor', (18, 3.4, 6.2), (0, -10.6, 1.3), 'junta_escura', c, 1.6)
    for s in (-1, 1):
        caixa('visor_l%d' % s, (4, 9, 6.0), (10.4 * s, -6.6, 1.6), 'junta_escura', c, 1.4); luz(c, str(s), 4.5 * s, 1.7)
        caixa('palpebra_%d' % s, (6.4, 2.2, 1.7), (4.8 * s, -12.7, 5.2), 'chapa', c, 0.5, rot=(0, r(9 * s), r(8 * s)))
def v_fenda(c):
    elmo(c); caixa('visor', (20, 3.4, 5.0), (0, -10.6, 1.6), 'junta_escura', c, 1.6); caixa('olho_f', (15.6, 1.6, 2.0), (0, -12.1, 1.7), 'olho_casco', c, 0.7)
    for s in (-1, 1):
        caixa('visor_l%d' % s, (4, 9, 4.8), (10.4 * s, -6.6, 1.6), 'junta_escura', c, 1.4); caixa('olho_fl%d' % s, (1.6, 6.0, 1.8), (12.1 * s, -7.0, 1.7), 'olho_casco', c, 0.5)
    caixa('olho_fc', (5, 1.2, 1.0), (-2.6, -12.9, 1.8), 'olho_casco_claro', c, 0.3); caixa('aba_v', (19, 5, 1.6), (0, -11.2, 5.4), 'chapa', c, 0.6, rot=(r(-8), 0, 0))
def v_um(c):
    elmo(c); tubo('aro', 7.4, 7.4, 4.0, (0, -9.4, 1.4), 'chapa', c, rot=(r(90), 0, 0), lados=26); tubo('aro_d', 5.9, 5.9, 4.4, (0, -9.6, 1.4), 'junta_escura', c, rot=(r(90), 0, 0), lados=24)
    luz(c, 'u', 0, 1.4, 4.5, -12.6)
    for k in range(6):
        bola('aro_r%d' % k, 0.9, (math.cos(r(k * 60 + 30)) * 6.7, -13.6, 1.4 + math.sin(r(k * 60 + 30)) * 6.7), 'metal', c, seg=8)
def v_tres(c):
    elmo(c); caixa('visor', (18, 3.4, 9.0), (0, -10.4, 2.2), 'junta_escura', c, 2.0)
    luz(c, 'g', -4.2, 1.2, 3.7); luz(c, 'a', 3.6, 3.8, 2.0); luz(c, 'b', 4.4, -0.8, 2.0)
    for s in (-1, 1):
        caixa('visor_l%d' % s, (4, 9, 6.0), (10.4 * s, -6.6, 1.6), 'chapa', c, 1.4)


VISORES = {'rosto1': v_dois, 'rosto2': v_fenda, 'rosto3': v_um, 'rosto4': v_tres}


def g_barras(c):
    caixa('grade', (11, 3.0, 6.4), (0, -10.4, -7.4), 'chapa', c, 1.4)
    for i in range(4):
        caixa('grade_%d' % i, (1.2, 1.2, 4.4), (-3.6 + i * 2.4, -12.2, -7.4), 'junta_escura', c, 0.2)
def g_redonda(c):
    tubo('gr', 4.6, 5.2, 4.0, (0, -8.6, -7.4), 'chapa', c, rot=(r(90), 0, 0), lados=20); tubo('gr_d', 3.4, 3.4, 4.5, (0, -8.8, -7.4), 'junta_escura', c, rot=(r(90), 0, 0), lados=18)
    for k in range(3):
        caixa('gr_%d' % k, (6, 0.8, 0.8), (0, -13.3, -9.0 + k * 1.6), 'metal', c, 0.2)
def g_dentes(c):
    caixa('gd', (13, 3.4, 7.0), (0, -10.2, -7.6), 'junta_escura', c, 1.2)
    for i in range(6):
        cone('gdc%d' % i, 1.3, 0.2, 4.2, 'metal', c, (-5 + i * 2.0, -12.4, -5.9), (r(180), 0, 0), 4); cone('gdb%d' % i, 1.3, 0.2, 3.8, 'metal', c, (-4 + i * 1.7, -12.4, -9.9), (0, 0, 0), 4)
def g_mascara(c):
    caixa('gm', (12, 4.0, 8.0), (0, -10.6, -7.6), 'chapa', c, 2.6)
    for s in (-1, 1):
        tubo('gmf%d' % s, 3.0, 3.0, 4.4, (6.6 * s, -9.6, -9.0), 'pele', c, rot=(r(90), 0, r(-26 * s)), lados=16); tubo('gmd%d' % s, 2.0, 2.0, 5.0, (6.7 * s, -9.9, -9.0), 'junta_escura', c, rot=(r(90), 0, r(-26 * s)), lados=14)


GRADES = {'boca1': g_barras, 'boca2': g_redonda, 'boca3': g_dentes, 'boca4': g_mascara}


def t_antena(c):
    tubo('antena', 1.0, 0.7, 10, (8.0, 3.6, 20), 'metal', c, rot=(r(-10), r(12), 0), lados=8); tubo('antena_b', 2.0, 2.4, 3, (7.0, 3.4, 12.6), 'chapa', c, lados=12)
    bola('antena_p', 1.8, (8.0, 3.6, 21), 'olho_casco', c); tubo('chamine', 1.9, 1.9, 7, (-6.4, 6.6, 18), 'cobre', c, rot=(r(-22), 0, 0), lados=14); anel('chamine_b', 2.1, 0.7, (-6.4, 6.6, 18), 'chapa', c, rot=(r(-22), 0, 0))
def t_duas(c):
    for s in (-1, 1):
        tubo('adb%d' % s, 2.0, 2.4, 3, (7.0 * s, 1, 13.0), 'chapa', c, lados=12); fio('ad%d' % s, [(7.0 * s, 1, 13), (9.4 * s, 1.4, 21), (13.4 * s, 3, 29)], 0.85, 'metal', c); bola('adp%d' % s, 1.9, (13.4 * s, 3, 29.4), 'olho_casco', c)
def t_pluma(c):
    tubo('plb', 2.4, 3.0, 4, (0, 2, 18), 'cobre', c)
    for k in range(9):
        a = r(-30 + k * 15); fio('pl%d' % k, [(0, 2, 17), (0, 2 + math.sin(a) * 9, 17 + math.cos(a) * 9), (0, 6 + math.sin(a) * 17, 16 + math.cos(a) * 14)], 1.9, ('pluma', 'pluma_clara')[k % 2], c)
def t_serra(c):
    tubo('sr', 13, 13, 1.4, (0.7, 2, 10), 'metal', c, rot=(0, r(90), 0), lados=26)
    for k in range(13):
        a = r(-78 + k * 16); cone('srd%d' % k, 1.9, 0.2, 4.4, 'metal', c, (0, 2 + math.sin(a) * 14, 10 + math.cos(a) * 14), (-a, 0, 0), 4)
def t_orelhas(c):
    for s in (-1, 1):
        o = cone('or%d' % s, 6.4, 0.6, 17, 'chapa', c, (9 * s, 1, 15), (0, r(20 * s), 0), 4); o.scale = (0.8, 0.4, 1); bola('orl%d' % s, 1.5, (12.4 * s, 1, 24.0), 'olho_casco', c)
def t_chamines(c):
    for s in (-1, 1):
        tubo('ch%d' % s, 2.5, 2.8, 13, (6.4 * s, 7, 24), 'cobre', c, rot=(r(-14), r(6 * s), 0), lados=14); anel('cha%d' % s, 2.7, 0.9, (6.4 * s, 7.2, 23.4), 'chapa', c, rot=(r(-14), 0, 0)); tubo('chd%d' % s, 1.7, 1.7, 0.6, (6.5 * s, 7.2, 24.5), 'junta_escura', c, rot=(r(-14), 0, 0), lados=12)
def t_farol(c):
    tubo('fab', 3.0, 3.6, 4, (0, -3, 17), 'chapa', c, lados=14); tubo('fa', 4.6, 3.8, 7, (0, -8.4, 19.6), 'pele', c, rot=(r(90), 0, 0), lados=20); luz(c, 'farol', 0, 19.6, 3.9, -8.4 - 0.3); anel('faa', 4.6, 0.8, (0, -8.6, 19.6), 'metal', c, rot=(r(90), 0, 0))
def t_engrenagem(c):
    for s in (-1, 1):
        tubo('en%d' % s, 6.0, 6.0, 2.0, (13.6 * s + (1 if s < 0 else -1), 1, 9), 'cobre', c, rot=(0, r(90), 0), lados=22); tubo('enf%d' % s, 2.0, 2.0, 2.8, (13.9 * s + (1.4 if s < 0 else -1.4), 1, 9), 'junta_escura', c, rot=(0, r(90), 0), lados=12)
        for k in range(10):
            a = r(k * 36); caixa('end%d%d' % (s, k), (2.0, 2.2, 2.6), (13.6 * s, 1 + math.sin(a) * 6.8, 9 + math.cos(a) * 6.8), 'cobre', c, 0.3, rot=(-a, 0, 0))


TOPOS = {'antena': t_antena, 'duas': t_duas, 'pluma': t_pluma, 'serra': t_serra, 'orelhas': t_orelhas, 'chamines': t_chamines, 'farol': t_farol, 'engrenagem': t_engrenagem}


def f_fita(c):
    fio('fita', [em_volta(11.9, g) + (10.8 + math.sin(r(g * 3)) * 0.4,) for g in range(0, 361, 18)], 1.3, 'pluma', c)
    for s in (-1, 1):
        fio('fitap%d' % s, [(2 * s, 12, 10), (4.4 * s, 16.4, 5), (3.2 * s + s, 16, -6)], 1.3, ('pluma', 'pluma_clara')[s > 0], c)
def f_corrente(c):
    for k in range(13):
        g = 104 + k * 12.6; x, y = em_volta(13.8, g)
        anel('fc%d' % k, 1.5, 0.5, (x, y, 2 - 5.4 * math.sin(r((g - 104) * 180 / 151))), 'enfeite', c, rot=(r(90) if k % 2 else 0, 0, r(g)))


ENF_C = {'fita': f_fita, 'corrente': f_corrente}

# o que cada raça tem: peça -> quem desenha
def pecas(raca):
    P = {}
    if raca == 'humano':
        P.update(ROSTOS); P.update({n: (lambda c, n=n: nariz(c, n)) for n in NARIZES})
        for k, f in CABELOS.items():
            P['cab_%s_b' % k] = P['cab_%s_t' % k] = f
        P.update({'barba_' + k: f for k, f in BARBAS.items()}); P.update({'enf_' + k: f for k, f in ENF_H.items()})
    elif raca == 'escamado':
        P.update(FOCINHOS); P.update({'cab_%s_t' % k: f for k, f in CRISTAS.items()}); P.update({'barba_' + k: f for k, f in QUEIXOS.items()}); P.update({'enf_' + k: f for k, f in ENF_E.items()})
    else:
        P.update(VISORES); P.update(GRADES); P.update({'cab_%s_t' % k: f for k, f in TOPOS.items()}); P.update({'enf_' + k: f for k, f in ENF_C.items()})
    return P


SO_BAIXO = {'raspado', 'dreads', 'comprido', 'chanel'}      # o chapéu cobre o alto deles sozinho: uma folha só
JUNTO = {'humano': ('nariz2',), 'escamado': (), 'casco': ()}   # o que vai desenhado junto com o rosto no corpo (no retrato é peça à parte)


def centro(o):
    b = [o.matrix_basis @ N.Vector(v) for v in o.bound_box]
    return [(min(p[i] for p in b) + max(p[i] for p in b)) / 2 for i in range(3)], max(p.z for p in b), min(p.z for p in b)


def monta(c, raca, peca):
    """Desenha a peça presa em c; no cabelo, fica só a parte de baixo ou só a de cima do chapéu."""
    antes = set(bpy.data.objects)
    pecas(raca)[peca](c)
    bpy.context.view_layer.update()
    novos = [o for o in bpy.data.objects if o not in antes]
    if peca.startswith('cab_') and raca == 'humano':
        est, parte = peca[4:-2], peca[-1]
        for o in list(novos):
            (x, y, z), alto, baixo = centro(o)
            topo = est not in SO_BAIXO and not o.name.startswith(('calota', 'couro', 'costeleta', 'nuca', 'tr', 'tra', 'ngp', 'mecha_solta')) and alto > 10.5
            if est in ('moicano',) and o.name.startswith('mo'):
                topo = True
            if topo != (parte == 't'):
                novos.remove(o); bpy.data.objects.remove(o); continue
            if est not in ('moicano', 'raspado', 'nago') and o.data.materials[0].name in CAB and not o.name.startswith(('calota', 'cresp', 'couro')):
                g = math.degrees(math.atan2(x, -y))
                if 16 < g < (48 if est in ('lado', 'topete') else 74):      # a mecha de outra cor fica deste lado da testa
                    o.data.materials[0] = F.material('mecha_clara' if o.data.materials[0].name == 'cabelo_claro' else 'mecha')
    for o in novos:
        o['g'] = peca
    return novos


# ---------- cena ----------
def limpa_cores(raca):
    N.limpa(); F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    base = {'humano': 'andarilho'}.get(raca, raca)
    F.COR.clear(); F.COR.update(H.CORES[base]); F.COR.update(EXTRA); F.MANCHAS.clear()
    F.METAL.difference_update({'pele', 'chapa', 'cobre'})
    if raca == 'escamado':
        F.MANCHAS['pele'] = (0.30, [(0.0, 'escamas'), (0.40, 'pele')])
    if raca == 'casco':
        F.MANCHAS['pele'] = (0.16, [(0.0, 'ferrugem_casco'), (0.30, 'pele')]); F.METAL.update({'pele', 'chapa', 'cobre'}); F.SEM_TONS.update({'olho_casco', 'olho_casco_claro'})
    F.METAL.update({'ferro', 'ferro_claro'}); F.refaz_paleta()


def familias(raca):
    """As folhas de poses: (nome, sufixo por quadro, quadros, pose)."""
    import carga as CA
    import cavar as CV
    import ferido as FE
    FE.RACA[0] = FE.RACA_DE.get(raca, 'humano')
    if os.environ.get('RASTEJA'):      # RASTEJA=1: só as poses de quem se arrasta (rasteja.py)
        import rasteja as RA
        return [('rasteja', RA.QUADROS, RA.pose)]
    return [('', QUAD0, POSE0), ('carga', CA.QUADROS, CA.pose), ('cava', CV.QUADROS, CV.pose), ('ferido', FE.QUADROS, FE.pose)]


def mapa_de(corpo, qual=''):
    return os.path.join(MAPAS, corpo + ('_rasteja' if os.environ.get('RASTEJA') else '') + qual + '.npz')


QUAD0, POSE0 = list(F.QUADROS), F.pose


def quadros_de(raca):
    """Cada quadro de cada folha: para onde a cabeça olha e onde ela cai (em pontos do desenho, a partir do pé)."""
    import ferido as FE
    from bpy_extras.object_utils import world_to_camera_view
    out = []
    for fam, qs, pose in familias(raca):
        limpa_cores(raca)
        F.QUADROS, F.pose = qs, pose
        J = {}
        G('base'); N.junta(J, dict(cab_z=73, cab_y=-3) if raca == 'escamado' else {})
        F.animar(J); F.cena(); F.enquadra(*H.QUADRO)
        sc = bpy.context.scene
        for li, (dn, ang) in enumerate(F.DIRS):
            for i, q in enumerate(qs):
                if q == 'caido' and li:
                    continue
                N.posiciona(J, q, ang); bpy.context.view_layer.update()
                m = J['cabeca'].matrix_world
                p = world_to_camera_view(sc, sc.camera, m.translation)
                suf, col = '_' + fam if fam else '', i
                if fam == 'ferido':
                    g = FE.GRUPO[q[:-1]]; suf = '_' + g; col = i - min(k for k, z in enumerate(qs) if FE.GRUPO[z[:-1]] == g)
                out.append(dict(fam=fam, q=q, li=li, suf=suf, k='%d,%d' % (li, col), mao=world_to_camera_view(sc, sc.camera, J['punho_dir'].matrix_world.translation), rot=m.to_quaternion().copy(), x=p.x * F.FW * N.D, y=(1 - p.y) * F.FH * N.D, z=p.z))
    F.QUADROS, F.pose = QUAD0, POSE0
    return out


def agrupa(qs, lim=3.2):
    reps = []
    for t in qs:
        melhor = min(range(len(reps)), key=lambda i: -abs(reps[i].dot(t['rot'])), default=None)
        if melhor is None or 2 * math.degrees(math.acos(min(1, abs(reps[melhor].dot(t['rot']))))) > lim:
            reps.append(t['rot']); melhor = len(reps) - 1
        t['rep'] = melhor
    return reps


def cabide(quadro):
    """Uma cabeça solta no meio da tela: devolve o osso e onde ele cai."""
    from bpy_extras.object_utils import world_to_camera_view
    F.cena(); N.adensa(quadro)
    sc = bpy.context.scene
    c = vazio('cabeca', (0, 0, 0)); c.rotation_mode = 'QUATERNION'
    cam = sc.camera; bpy.context.view_layer.update()
    c.location = cam.matrix_world @ N.Vector((0, 0, -F.CAM_D)); bpy.context.view_layer.update()
    p = world_to_camera_view(sc, cam, c.matrix_world.translation)
    return c, (p.x * F.FW, (1 - p.y) * F.FH, p.z)


def cena_de_cabeca(raca, lista, quadro):
    limpa_cores(raca); c, onde = cabide(quadro); G('base')
    malhas = []
    for p in dict.fromkeys(['rosto1', *JUNTO[raca], *(('boca1',) if raca == 'casco' else ()), *lista]):
        malhas += monta(c, raca, p)
    # o topo do cabelo também fica na frente da parte de baixo, e o contrário: cada uma sai com a outra como buraco
    malhas = N.funde(malhas, lambda o: (o.get('g', ''), ()))
    return c, onde, malhas


def buraco():
    hold = bpy.data.materials.new('_buraco'); hold.use_nodes = True
    nt = hold.node_tree; nt.nodes.clear()
    nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])
    return hold


def tira(meus, b, quer_z=True):
    F.recorte(meus)
    for q in ('luz', 'cor', 'prof'):
        F.render('%s_%s.png' % (b, q), q)
    im = F.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
    ys, xs = np.nonzero(im[..., 3])
    if not len(xs):
        return None
    x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
    return x0, y0, im[y0:y1, x0:x1], fundo(b + '_prof.png')[y0:y1, x0:x1]


def fundo(arq):
    """A distância até a câmera de cada ponto do desenho (1e9 onde não há nada)."""
    p = F.ler(arq); S = F.SS
    z = np.where(p[..., 3] > 127, F.de_srgb(p[..., 0]) * 300 + F.CAM_D - 150, 1e9)
    h, w = z.shape[0] // S, z.shape[1] // S
    z = z.reshape(h, S, w, S).min((1, 3))
    vz = z.copy()      # o contorno, que fica um ponto para fora, usa a distância do vizinho
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        vz = np.minimum(vz, np.where(z < 1e8, 1e9, np.roll(z, (dy, dx), (0, 1))))
    return vz


def escolhe(malhas, orig, hold, quem, buracos):
    meus = []
    for o in malhas:
        g = o.get('g', '')
        o.hide_render = not (g in quem or g in buracos)
        o.data.materials[0] = orig[o.name] if g in quem else hold
        if g in quem:
            meus.append(o)
    return meus


def grupo_de(raca, p):
    """(o que é desenhado, o que fica de buraco) para a folha p."""
    if p.startswith('rosto'):
        return {p, *JUNTO[raca]}, set()
    b = {'rosto1', *JUNTO[raca]}
    return {p}, b


def folhas(raca, lista):
    F.AMOSTRAS[0], F.SS = 11, 2
    qs = quadros_de(raca); reps = agrupa(qs)
    print(raca, len(qs), 'quadros em', len(reps), 'inclinações', flush=True)
    corpo = np.load(mapa_de(CORPO[raca]))
    c, (ox, oy, oz), malhas = cena_de_cabeca(raca, lista, (180, 180, 90, 150))
    orig, hold, tmp = {o.name: o.data.materials[0] for o in malhas}, buraco(), tempfile.mkdtemp(prefix='rahal_cara_')
    for p in lista:
        meus = escolhe(malhas, orig, hold, *grupo_de(raca, p)); feitos = []
        if not meus:
            print('vazia:', p); continue
        for q in reps:
            c.rotation_quaternion = q
            feitos.append(tira(meus, os.path.join(tmp, 'x')))
        espalha('%s_%s' % (raca, p), qs, feitos, (ox, oy, oz), corpo)


def espalha(nome, qs, feitos, onde, corpo):
    """Leva os desenhos de cada inclinação para os quadros, tirando o que o corpo esconde."""
    (ox, oy, oz), folha = onde, {}
    for t in qs:
        im = feitos[t['rep']]
        if im is None:
            continue
        x0, y0, px, z = im
        dx, dy = round(t['x'] - ox), round(t['y'] - oy)
        fx, fy, esconde = x0 + dx, y0 + dy, None
        chave = '%s|%s|%d' % (t['fam'], t['q'], t['li'])
        if chave in corpo:
            bx, by, bz = corpo[chave + 'x'][0], corpo[chave + 'x'][1], corpo[chave].astype(np.float32)
            h, w = z.shape
            m = np.full((h, w), 1e9, np.float32)
            ya, yb, xa, xb = max(fy, by), min(fy + h, by + bz.shape[0]), max(fx, bx), min(fx + w, bx + bz.shape[1])
            if yb > ya and xb > xa:
                m[ya - fy:yb - fy, xa - fx:xb - fx] = bz[ya - by:yb - by, xa - bx:xb - bx]
                m[m == 0] = 1e9
                esconde = m < z + (t['z'] - oz) - 1.2
        folha.setdefault(t['suf'], []).append((t['k'], t['rep'], fx, fy, px, esconde))
    for suf, l in folha.items():
        grava(os.path.join(SAIDA, nome + suf), l)


def grava(saida, l):
    """Um desenho por inclinação; o quadro em que o corpo esconde um pedaço ganha o dele."""
    dif, ref = {}, {}
    for k, rep, fx, fy, px, esc in l:
        ch = (rep,)
        if esc is not None and (esc & (px[..., 3] > 0)).any():
            px = px.copy(); px[esc] = 0
            ys, xs = np.nonzero(px[..., 3])
            if not len(xs):
                continue
            a, b = int(ys.min()), int(xs.min()); px = px[a:ys.max() + 1, b:xs.max() + 1]; fx, fy = fx + b, fy + a
            ch = (rep, px.tobytes())
        dif.setdefault(ch, px); ref[k] = (ch, fx, fy)
    larg = 512 if sum(p.shape[0] * p.shape[1] for p in dif.values()) < 260000 else 1024
    larg = max(larg, max(p.shape[1] for p in dif.values()) + 1)
    x = y = alto = 0; pos = {}
    for ch, p in sorted(dif.items(), key=lambda t: -t[1].shape[0]):
        h, w = p.shape[:2]
        if x + w > larg:
            x, y, alto = 0, y + alto + 1, 0
        pos[ch] = (x, y, w, h); x, alto = x + w + 1, max(alto, h)
    a = np.zeros((y + alto, larg, 4), np.uint8)
    for ch, (ax, ay, w, h) in pos.items():
        a[ay:ay + h, ax:ax + w] = dif[ch]
    salva_png(a, saida + '.png')
    with open(saida + '.json', 'w') as f:
        json.dump({'quadros': {k: [*pos[ch], fx, fy] for k, (ch, fx, fy) in ref.items()}}, f, separators=(',', ':'))
    print('salvo:', os.path.basename(saida), a.shape, len(dif), 'desenhos', os.path.getsize(saida + '.png') // 1024, 'KB', flush=True)


def salva_png(a, saida):
    a = a.copy(); a[a[..., 3] == 0] = 0; os.makedirs(os.path.dirname(saida), exist_ok=True)
    v = a.view(np.uint32)[..., 0]; u, i = np.unique(v, return_inverse=True)
    if len(u) <= 256:
        cs = u.view(np.uint8).reshape(-1, 4); im = Image.fromarray(i.reshape(v.shape).astype(np.uint8), 'P'); im.putpalette(cs[:, :3].tobytes())
        im.save(saida, optimize=True, transparency=bytes(cs[:, 3]))
    else:
        Image.fromarray(a).save(saida, optimize=True)


if __name__ == '__main__':
    modo, quem, resto = sys.argv[1], sys.argv[2], sys.argv[3:]
    if modo == 'lista':
        print(*pecas(quem))
    elif modo == 'folhas':
        folhas(quem, resto)
    elif modo == 'maos':      # onde a mão da arma cai em cada quadro: quem é mais alto ou mais baixo leva a arma junto
        ox, oy = H.PES if hasattr(H, 'PES') else (240, 416)
        d = {'%d,%s' % (t['li'], t['q']): [round(t['mao'].x * F.FW - ox / N.D), round((1 - t['mao'].y) * F.FH - oy / N.D)] for t in quadros_de(quem)}
        json.dump(d, open(os.path.join(SAIDA, 'maos_%s.json' % quem), 'w'), separators=(',', ':')); print('salvo: maos', len(d), d['0,parado'], d['2,golpe2'])
    elif modo == 'marcas':
        import cara_marcas
        cara_marcas.main(quem, resto)
    else:
        import cara_mapas
        cara_mapas.main(modo, quem, resto)
