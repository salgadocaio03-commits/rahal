"""Rahal: as roupas dos itens novos (docs/design/2026-12-23-itens-novos.md), nas três raças. O heroi.py chama veste().

    python3 experimentos/sprite-detalhado/heroi.py andarilho --camadas=poncho            # a camada, em mvp-deserto/arte/heroi/
Cor: 'camisa', 'camisa_clara' e 'camisa_escura' são tingidas pela cor do item no jogo; as outras ficam como estão.
"""
import math
import random

import bmesh
import bpy

from gente import LADOS, F, anel, bola, caixa, fio, pano, r

NOVAS = ['poncho']


def G(cam):
    F.GRUPO[0] = cam


def poncho(J, k):
    """Poncho dos Cânions: um pano só, com a cabeça no meio. Cai do pescoço até o quadril, na frente e atrás, e cada lado
    acompanha o braço. Listras tecidas, losangos no peito, barra com franja."""
    G('poncho')
    tr = J['tronco']
    topo, comp = 49, 45
    # meia largura e meia fundura do pano, da gola (0) à barra (1): abre logo nos ombros e depois cai quase reto
    PERFIL = ((0, 8.2, 7.4), (0.07, 13.4, 9.0), (0.15, 18.6, 10.4), (0.26, 21.8, 12.0), (0.5, 23.6, 14.4), (1, 25.4, 17.6))

    def ponto(t, a, fora=0.0):
        for (t0, x0, y0), (t1, x1, y1) in zip(PERFIL, PERFIL[1:]):
            if t <= t1:
                break
        u = (t - t0) / (t1 - t0)
        dobra = 1 + 0.045 * t * math.cos(9 * a + 0.6) + 0.02 * t * math.cos(4 * a)
        rx, ry = ((x0 + (x1 - x0) * u) * k + fora) * dobra, ((y0 + (y1 - y0) * u) * k + fora) * dobra
        return math.sin(a) * rx, -math.cos(a) * ry, topo - comp * t

    def faixa(nome, t0, t1, mat, fora=0.0):
        """Um pedaço do pano, de t0 a t1 da queda, com as mesmas dobras em todas as listras."""
        bm, n, seg = bmesh.new(), max(2, round((t1 - t0) * 30)), 72
        g = [[bm.verts.new(ponto(t0 + (t1 - t0) * i / n, math.tau * q / seg, fora)) for q in range(seg)] for i in range(n + 1)]
        for i in range(n):
            for q in range(seg):
                bm.faces.new((g[i][q], g[i][(q + 1) % seg], g[i + 1][(q + 1) % seg], g[i + 1][q]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(nome)
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new(nome, me)
        bpy.context.scene.collection.objects.link(o)
        o.modifiers.new('grossura', 'SOLIDIFY').thickness = 0.9
        return F._fim(o, nome, mat, tr, (0, 0, 0), (0, 0, 0))
    faixa('pon', 0.0, 1.0, 'camisa')
    for i, (a, b, m) in enumerate(((0.36, 0.40, 'osso'), (0.43, 0.465, 'camisa_escura'), (0.71, 0.745, 'camisa_escura'), (0.78, 0.83, 'osso'), (0.94, 1.0, 'camisa_escura'))):
        faixa('pon_l%d' % i, a, b, m, 0.45)
    for q, (t0, m) in enumerate(((0.53, 'osso'), (0.585, 'camisa_clara'))):      # o ziguezague tecido entre as listras
        fio('pon_z%d' % q, [ponto(t0 + 0.055 * (i % 2), math.tau * i / 44, 0.5) for i in range(45)], 0.62, m, tr)
    rnd = random.Random(5)
    for q in range(46):      # a franja
        g = r(q * 360 / 46)
        x, y, _ = ponto(1.0, g)
        fio('pon_f%d' % q, [(x, y, topo - comp + 0.6), (x * 1.02, y * 1.02, topo - comp - rnd.uniform(3.4, 5.2))], 0.62, 'osso' if q % 2 else 'camisa_clara', tr)
    anel('pon_gola', 8.2 * k, 1.7, (0, -0.4, 48.8), 'camisa_escura', tr, esc=(1.08, 0.9, 1), rot=(r(-9), 0, 0))
    caixa('pon_racha', (1.5, 1.2, 8), (0, -10.4 * k, 43.4), 'camisa_escura', tr, 0.4, rot=(r(-28), 0, 0))
    for s in (-1, 1):        # o cordão que fecha a racha
        fio('pon_c%d' % s, [(0, -10.4 * k, 43.4), (2.0 * s, -12.0 * k, 39.6), (2.8 * s, -13.6 * k, 34)], 0.6, 'osso', tr)
        bola('pon_cb%d' % s, 1.3, (2.8 * s, -14.2 * k, 33), 'camisa_escura', tr, seg=8)
    for lado, s in LADOS:    # a ponta que cai por cima do braço
        om = J['ombro_' + lado]
        bola('pon_o_' + lado, 7.8 * k, (-1.2 * s, 0, -0.8), 'camisa', om, esc=(1, 1.06, 0.92))
        ra = lambda t: (7.6 + 3.6 * t) * k
        pano('pon_b_' + lado, ra(0), ra(1), 23, 'camisa', om, (0, 0, -1), ach=1.06, pregas=5, fundo=0.7)
        for i, (a, b, m) in enumerate(((0.42, 0.48, 'osso'), (0.54, 0.59, 'camisa_escura'), (0.88, 1.0, 'camisa_escura'))):
            pano('pon_bl%d_%s' % (i, lado), ra(a) + 0.45, ra(b) + 0.45, 23 * (b - a), m, om, (0, 0, -1 - 23 * a), ach=1.06, pregas=5, fundo=0.7 * b)
        for q in range(14):
            g = r(q * 360 / 14)
            x, y = math.sin(g) * ra(1), -math.cos(g) * ra(1) * 1.06
            fio('pon_bf%s%d' % (lado, q), [(x, y, -23.6), (x * 1.02, y * 1.02, -24 - rnd.uniform(2.6, 4.0))], 0.6, 'osso' if q % 2 else 'camisa_clara', om)


def veste(J, raca):
    k = 1.06 if raca == 'casco' else 1.0
    poncho(J, k)
    F.GRUPO[0] = None
