"""Rahal: as roupas dos itens novos (docs/design/2026-12-23-itens-novos.md), nas três raças. O heroi.py chama veste().

    python3 experimentos/sprite-detalhado/heroi.py andarilho --camadas=poncho            # a camada, em mvp-deserto/arte/heroi/
Cor: 'camisa', 'camisa_clara' e 'camisa_escura' são tingidas pela cor do item no jogo; as outras ficam como estão.
"""
import math
import random

import bmesh
import bpy

from gente2 import cone
from gente import LADOS, F, anel, bola, caixa, em_volta, fio, pano, r, tubo

NOVAS = ['poncho', 'muda', 'criado', 'botasFeltro', 'armacao', 'mascara', 'panoAzul', 'sandaliaDuna', 'botasLastro', 'odre']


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


def muda(J, k):
    """Casaco de muda das Fendas: pele de escama que caiu sozinha, costurada em fileiras que descem como telha. Gola em
    pé, presilhas de osso, manga até o cotovelo com braçadeira."""
    G('muda')
    tr = J['tronco']
    caixa('mu_base', (29.6 * k, 18.6 * k, 40), (0, 0, 26.6), 'camisa_escura', tr, 7.2)
    for fila in range(8):                      # de baixo para cima: cada fileira cobre a raiz da de baixo
        z, n = 6.5 + fila * 5.2, 17
        for q in range(n):
            g = (q + 0.5 * (fila % 2)) * 360 / n
            if abs((g + 180) % 360 - 180) < 9:
                continue
            x, y = em_volta(15.4 * k, g, 0.66)
            m = 'camisa_clara' if (q * 5 + fila * 3) % 7 == 0 else 'camisa_escura' if (q + fila * 2) % 5 == 0 else 'camisa'
            bola('mu_e%d_%d' % (fila, q), 3.7, (x, y, z), m, tr, esc=(0.95, 0.34, 1.06), rot=(r(-14), 0, r(g)), seg=10)
    for s in (-1, 1):
        caixa('mu_vista%d' % s, (2.6, 1.8, 37), (2.0 * s, -10.6 * k, 26), 'camisa_clara', tr, 0.7)
        caixa('mu_gola%d' % s, (7.4, 14, 7.6), (5.6 * s, 0.2, 47.6), 'camisa_clara', tr, 2.0, rot=(r(-8), r(-12 * s), 0))
    for q in range(4):                         # presilhas de osso com laço de couro
        z = 13 + q * 8.4
        caixa('mu_osso%d' % q, (8.6, 2.2, 2.5), (0, -13.0 * k, z), 'osso', tr, 0.8, rot=(0, r(6 if q % 2 else -6), 0))
        for s in (-1, 1):
            anel('mu_l%d%d' % (q, s), 1.7, 0.5, (1.5 * s, -12.8 * k, z), 'couro', tr, rot=(0, r(90), 0))
    for lado, s in LADOS:
        om, co = J['ombro_' + lado], J['cotovelo_' + lado]
        bola('mu_o_' + lado, 7.6 * k, (-0.2 * s, 0, -1), 'camisa', om)
        tubo('mu_m_' + lado, 7.2 * k, 6.7 * k, 25, (0, 0, 0), 'camisa_escura', om, lados=20)
        for fila in range(5):
            for q in range(9):
                g = (q + 0.5 * (fila % 2)) * 40
                x, y = em_volta((7.3 - fila * 0.12) * k, g)
                m = 'camisa_clara' if (q * 2 + fila * 3) % 7 == 0 else 'camisa_escura' if (q + fila) % 5 == 0 else 'camisa'
                bola('mu_s%s%d_%d' % (lado, fila, q), 3.2, (x, y, -1.5 - (4 - fila) * 5), m, om, esc=(0.95, 0.34, 1.05), rot=(r(-12), 0, r(g)), seg=8)
        bola('mu_c_' + lado, 6.4 * k, (0, 0, 0), 'camisa', co)
        tubo('mu_a_' + lado, 6.2 * k, 5.4 * k, 14, (0, 0, 0), 'camisa', co, lados=20, dobra=0.4)
        for q, z in enumerate((-5, -9, -13)):
            anel('mu_f%s%d' % (lado, q), 6.0 * k - q * 0.25, 0.75, (0, 0, z), 'couro', co)


def criado(J, k):
    """A roupa de quem serve na Arca: blusa cinza lisa de gola fechada, avental claro até o joelho, faixa e punhos brancos.
    O chaveiro na cintura é o que faz os guardas nem olharem."""
    G('criado')
    tr, pel = J['tronco'], J['pelve']
    caixa('cr_blusa', (30 * k, 18.8 * k, 39), (0, 0, 27), 'camisa', tr, 7.6, dobra=0.7)
    anel('cr_gola', 6.8, 1.9, (0, -0.4, 47.4), 'osso', tr, rot=(r(-8), 0, 0))
    pano('cr_peito', 14.9 * k, 15.3 * k, 27, 'osso', tr, (0, -0.4, 39), ach=0.66, abre=(180, 266))
    for s in (-1, 1):                          # as alças cruzam nas costas
        fio('cr_alca%d' % s, [(8.0 * s, -9.4 * k, 38.6), (8.6 * s, -7.6 * k, 45.6), (8.4 * s, 1, 47.8), (6 * s, 9.8 * k, 42), (-3 * s, 10.4 * k, 28), (-9 * s, 9.6 * k, 14)], 1.35, 'osso', tr)
        bola('cr_bot%d' % s, 1.1, (7.8 * s, -10.6 * k, 36.8), 'ouro', tr, seg=8)
    pano('cr_saia', 14.4 * k, 16.4 * k, 15, 'camisa', pel, (0, 0, 7), ach=0.74, pregas=9, fundo=0.8)
    c = tubo('cr_faixa', 15.4 * k, 15.4 * k, 5.2, (0, 0, 12), 'osso', pel, lados=34)
    c.scale = (1, 0.71, 1)
    pano('cr_av', 15.4 * k, 18.6 * k, 29, 'osso', pel, (0, -0.5, 8), ach=0.76, abre=(180, 236), pregas=6, fundo=0.9)
    pano('cr_avb', 18.1 * k, 18.5 * k, 1.6, 'camisa_clara', pel, (0, -0.7, -16.6), ach=0.76, abre=(180, 236), pregas=6, fundo=0.9)
    caixa('cr_bolso', (13, 1.4, 8), (0, -15.4 * k, -2.5), 'camisa_clara', pel, 0.8, rot=(r(-6), 0, 0))
    bola('cr_no', 2.8, (0, 11.8 * k, 9.4), 'osso', pel, esc=(1.2, 0.7, 0.9))
    for s in (-1, 1):                          # o laço atrás
        bola('cr_lb%d' % s, 4.2, (4.6 * s, 12.0 * k, 10), 'osso', pel, esc=(1.1, 0.4, 0.7), rot=(0, r(18 * s), 0))
        caixa('cr_lp%d' % s, (3.4, 1.1, 14), (2.8 * s, 12.6 * k, 1.6), 'osso', pel, 0.5, rot=(r(5), r(-9 * s), 0))
    anel('cr_chav', 2.6, 0.6, (11.6 * k, -8.4 * k, 6), 'ouro', pel, rot=(r(90), 0, r(40)))
    for q in range(3):
        caixa('cr_ch%d' % q, (1.1, 0.8, 5.4), (10.6 * k + q * 1.3, -9.2 * k + q * 0.8, 1.6), 'ouro', pel, 0.3, rot=(0, r(-10 + 10 * q), 0))
    for lado, s in LADOS:
        om, co, cx = J['ombro_' + lado], J['cotovelo_' + lado], J['coxa_' + lado]
        pano('cr_aba_' + lado, 8.4 * k, 9.4 * k, 15, 'camisa', cx, (0.8 * s, 0, 1), ach=1.02, pregas=6, fundo=0.6)
        pano('cr_avc_' + lado, 9.2 * k, 11.0 * k, 24, 'osso', cx, (0.8 * s, -0.6, -1), ach=1.02, abre=(180, 214), pregas=5, fundo=0.6)
        bola('cr_o_' + lado, 7.4 * k, (-0.2 * s, 0, -1), 'camisa', om)
        tubo('cr_m_' + lado, 7.3 * k, 6.8 * k, 26, (0, 0, 0), 'camisa', om, lados=20, dobra=0.8)
        bola('cr_c_' + lado, 6.5 * k, (0, 0, 0), 'camisa', co)
        tubo('cr_a_' + lado, 6.4 * k, 5.4 * k, 16, (0, 0, 0), 'camisa', co, lados=20, dobra=0.7)
        tubo('cr_p_' + lado, 5.9 * k, 5.7 * k, 4.6, (0, 0, -14), 'osso', co, lados=20)
        bola('cr_pb_' + lado, 0.8, (5.9 * k * s, -1, -16), 'ouro', co, seg=6)


def botas_feltro(J, k, pk):
    """Botas de feltro da Arca: sem salto nem ferro, sola macia, cano mole com pelo na boca e corda enrolada."""
    G('botasFeltro')
    for lado, s in LADOS:
        jo, to = J['joelho_' + lado], J['tornozelo_' + lado]
        ch = -F.CANELA
        tubo('bf_cano_' + lado, 7.0 * k, 6.6 * pk, 19, (0, 0, ch + 19), 'bota', jo, lados=24, dobra=0.9)
        anel('bf_pelo_' + lado, 6.9 * k, 2.1, (0, 0, ch + 19.4), 'bota_clara', jo)
        for q in range(9):
            x, y = em_volta(7.6 * k, q * 40 + 8)
            bola('bf_tufo%s%d' % (lado, q), 1.7, (x, y, ch + 18.6 + (q % 2) * 1.6), 'bota_clara', jo, seg=8)
        for q, z in enumerate((14, 10.4, 6.8, 3.2)):
            anel('bf_corda%s%d' % (lado, q), 6.9 * k, 0.7, (0, 0, ch + z), 'cadarco', jo, rot=(r(9 if q % 2 else -9), r(7 if q % 2 else -7), 0))
        bola('bf_pe_' + lado, 7.2 * pk, (0, -4.6, -4.2), 'bota', to, esc=(0.92, 1.66, 0.78), seg=22)
        bola('bf_calc_' + lado, 6.3 * pk, (0, 2.6, -3.6), 'bota', to, esc=(0.96, 1, 1.0), seg=18)     # calcanhar cheio: a garra do Escamado não fura
        bola('bf_ponta_' + lado, 5.6 * pk, (0, -12.6, -4.0), 'bota', to, esc=(0.98, 1, 0.84))
        for sx in (-1, 1):                     # a emenda pespontada por cima do pé
            fio('bf_c%s%d' % (lado, sx), [(3.4 * sx, 0, 1.8), (3.6 * sx, -7, 1.0), (2.0 * sx, -13.8, 0.4)], 0.55, 'bota_escura', to)
        caixa('bf_sola_' + lado, (12.4 * pk, 23.4 * pk, 2.2), (0, -5.6, -8.8), 'bota_escura', to, 1.0)


def armacao(J, k):
    """Armação de carga: escada de madeira nas costas com prateleira embaixo, caixote, fardo de lona, rolo e panela."""
    G('armacao')
    tr = J['tronco']
    for s in (-1, 1):
        caixa('af_alca%d' % s, (4.2, 1.8, 30), (8.4 * s, -10.4 * k, 31), 'couro', tr, 0.6, rot=(0, r(4 * s), 0))
        caixa('af_alcao%d' % s, (4.2, 21 * k, 1.8), (8.6 * s, 1, 46.8), 'couro', tr, 0.7)
        caixa('af_fiv%d' % s, (5.2, 2.2, 3.4), (8.0 * s, -11.0 * k, 23), 'metal', tr, 0.5)
        tubo('af_mastro%d' % s, 1.7, 1.7, 80, (14 * s, 12.5, 74), 'madeira', tr, lados=8)
        tubo('af_braco%d' % s, 1.5, 1.5, 20, (14 * s, 12.5, -3), 'madeira', tr, rot=(r(90), 0, 0), lados=8)
        tubo('af_escora%d' % s, 1.1, 1.1, 22, (14 * s, 13, 12), 'madeira', tr, rot=(r(42), 0, 0), lados=8)
    caixa('af_tira', (15, 1.6, 2.6), (0, -11.4 * k, 37), 'couro', tr, 0.4)
    for z in (4, 30, 52, 70):
        tubo('af_trav%d' % z, 1.4, 1.4, 33, (16.5, 12.5, z), 'madeira', tr, rot=(0, r(90), 0), lados=8)
        for s in (-1, 1):
            anel('af_am%d%d' % (z, s), 2.4, 0.7, (14 * s, 12.5, z), 'corda', tr, rot=(r(30), r(40 * s), 0))
    for q in range(4):
        caixa('af_prat%d' % q, (31, 4, 1.6), (0, 15.5 + q * 4.8, -1.6), 'madeira', tr, 0.4)
    caixa('af_caixote', (27, 17, 20), (0, 23.4, 9.6), 'tabua', tr, 0.9)      # caixote de tábuas
    for z in (3.4, 9.6, 15.8):
        caixa('af_ripa%d' % z, (27.6, 17.6, 0.8), (0, 23.4, z), 'madeira', tr, 0.2)
    for s in (-1, 1):
        caixa('af_canto%d' % s, (2.6, 18.2, 20.6), (12.6 * s, 23.4, 9.6), 'madeira', tr, 0.4)
    caixa('af_fardo', (30, 18, 21), (0, 23, 30.6), 'mochila', tr, 6.4, dobra=1.4)
    caixa('af_fardo2', (24, 15, 13), (1.4, 22, 46), 'lona', tr, 4.6, rot=(0, r(5), 0), dobra=1.1)
    tubo('af_rolo', 6.0, 6.0, 35, (17.5, 21.4, 58), 'rolo', tr, rot=(0, r(90), 0), lados=22, dobra=0.7)
    for s in (-1, 1):
        for q in range(3):
            anel('af_re%d%d' % (s, q), 4.8 - q * 1.7, 0.65, (17.6 * s, 21.4, 58), 'lona', tr, rot=(0, r(90), 0))
        fio('af_corda%d' % s, [(8 * s, 12, 0), (8.4 * s, 33, 0), (8.4 * s, 34, 20), (8.4 * s, 33.4, 38), (8 * s, 30, 53), (8 * s, 21, 65), (8 * s, 12, 63)], 1.0, 'corda', tr)
    fio('af_cordah', [(-16, 14, 30), (-15.6, 31, 30.4), (0, 33.6, 29.6), (15.6, 31, 30.4), (16, 14, 30)], 1.0, 'corda', tr)
    tubo('af_panela', 6.6, 5.6, 6.4, (-17, 24, 47), 'ferro', tr, rot=(0, r(-78), 0), lados=20)
    anel('af_panelab', 6.6, 0.8, (-17, 24, 47), 'metal', tr, rot=(0, r(-78), 0))
    tubo('af_cantil', 4.8, 5.0, 13, (18.6, 22, 26), 'cantil', tr, lados=18)
    tubo('af_cantilg', 2, 2.2, 3, (18.6, 22, 28.6), 'metal', tr, lados=12)


def mascara(J, k, raca):
    """Máscara de respiro da Vila Queimada: couro escuro, duas lentes redondas e dois filtros de lata. O focinho do
    Escamado pede uma mais comprida."""
    G('mascara')
    cab = J['cabeca']
    fr, z0, foc = {'andarilho': (-11.2, -4.2, 0), 'escamado': (-12.6, -1.4, 9.5), 'casco': (-12.0, -4.0, 0)}[raca]
    lx, lz, ly = {'andarilho': (5.3, 2.4, -13.0), 'escamado': (9.6, 6.2, -10.4), 'casco': (5.6, 2.8, -13.8)}[raca]
    bola('ma_corpo', 9.4, (0, fr + 3.6 - foc * 0.5, z0), 'couro_escuro', cab, esc=(1.16, 0.92 + foc * 0.075, 0.98), seg=26)
    for s in (-1, 1):
        g = 12 * s if raca != 'escamado' else 40 * s
        tubo('ma_aro%d' % s, 4.7, 4.9, 3.0, (lx * s, ly - 1.8, lz), 'metal', cab, rot=(r(-90), 0, r(g)), lados=20)
        tubo('ma_len%d' % s, 3.6, 3.6, 0.9, (lx * s * (1 + foc * 0.035), ly - 4.3, lz), 'lente', cab, rot=(r(-90), 0, r(g)), lados=18)
        bola('ma_bri%d' % s, 0.9, ((lx - 1.2) * s * (1 + foc * 0.035), ly - 5.4, lz + 1.4), 'osso', cab, esc=(1, 0.4, 1), seg=8)
        fx, fy, fz = 7.6 * s, fr - 2.2 - foc * 0.6, z0 - 5.0
        tubo('ma_fil%d' % s, 4.4, 4.8, 6.4, (fx, fy + 1.4, fz), 'ferro', cab, rot=(r(-74), 0, r(30 * s)), lados=18)
        anel('ma_fila%d' % s, 4.6, 0.8, (fx + 2.4 * s, fy - 3.4, fz - 1.4), 'ouro', cab, rot=(r(-74), 0, r(30 * s)))
        tubo('ma_filt%d' % s, 3.6, 3.6, 0.8, (fx + 2.5 * s, fy - 3.6, fz - 1.4), 'couro_escuro', cab, rot=(r(-74), 0, r(30 * s)), lados=14)
    bola('ma_bico', 3.9, (0, fr - 4.6 - foc, z0 - 1.6), 'couro', cab, esc=(1, 1, 0.95))
    for q in range(3):
        caixa('ma_gr%d' % q, (4.8, 1.1, 0.8), (0, fr - 8.2 - foc, z0 - 3.6 + q * 1.9), 'metal', cab, 0.2)
    if raca != 'escamado':
        caixa('ma_ponte', (3.6, 2, 2), (0, ly - 1.6, lz), 'couro', cab, 0.5)
    R, atras, baixa = {'andarilho': (14.6, 0.6, z0 - 2.4), 'escamado': (12.4, 2.2, lz - 5.0), 'casco': (14.2, 0.6, lz - 5.4)}[raca]
    for q, z in enumerate((lz, baixa)):     # duas tiras em volta da cabeça, com fivela atrás
        anel('ma_tira%d' % q, R - q * 1.6, 1.0, (0, atras + q, z + 1), 'couro', cab, rot=(r(-6), 0, 0), esc=(1, 1.0, 1.5))
        caixa('ma_tf%d' % q, (3.6, 1.4, 3.4), (4, R + atras + 0.6 - q * 0.8, z + 2), 'metal', cab, 0.5)


def pano_azul(J, k, raca):
    """O pano azul do povo das Dunas: voltas largas na cabeça, véu no rosto, só os olhos de fora, e a ponta que cai nas
    costas. Substitui o cabelo (a camada 'topo' sai)."""
    G('panoAzul')
    cab, tr = J['cabeca'], J['tronco']
    R, y0, z0 = {'andarilho': (15.4, 0.6, 5.4), 'escamado': (13.6, 1.6, 8.4), 'casco': (16.0, 0.4, 5.6)}[raca]
    bola('pa_topo', R + 0.2, (0, y0 + 0.8, z0 + 4.6), 'indigo', cab, esc=(1.0, 1.03, 0.76), seg=28)
    alto = -1.0 if raca == 'escamado' else 0
    for q in range(3):
        anel('pa_v%d' % q, R - 0.6 - q * q * 0.9, 2.3, (0, y0 + 0.9, z0 + 5.4 + alto + q * 3.0), 'indigo_claro' if q % 2 else 'indigo', cab, rot=(r(-10 + q * 4), r(8 if q % 2 else -8), 0), esc=(1, 1.05, 1.15))
    fio('pa_dobra', [(-R * 0.8, -R * 0.3, z0 + 9), (-R * 0.2, -R * 0.55, z0 + 14.4), (R * 0.5, 0, z0 + 16), (R * 0.75, R * 0.5, z0 + 10)], 1.3, 'indigo_claro', cab)
    foc = 9.5 if raca == 'escamado' else 0
    zv = {'andarilho': -4.6, 'escamado': -0.8, 'casco': -4.6}[raca]
    pano('pa_veu', R - 2.6, R - 2.6, 10, 'indigo_claro', cab, (0, y0 - 0.6 - foc * 0.42, zv), ach=1.04 + foc * 0.036, pregas=7, fundo=0.7)
    bola('pa_nariz', 4.6, (0, -10.6 - foc, zv - 2.4), 'indigo_claro', cab, esc=(1.2, 0.8, 0.85))
    pano('pa_nuca', R - 0.8, R + 1.8, 21, 'indigo', cab, (0, y0 + 0.6, z0 + 5), ach=1.03, abre=(0, 214), pregas=9, fundo=1.5, rasgo=3)
    if raca == 'andarilho':     # forro: ao rolar, a nuca sem cabelo aparecia dentro do pano
        bola('pa_forro', 12.6, (0, y0 + 5.4, -7.5), 'indigo', cab, esc=(1.0, 0.78, 0.95), seg=24)
    for q, (z, rr) in enumerate(((49.4, 10.8), (46.4, 13.6))):     # o que se enrola no pescoço
        anel('pa_g%d' % q, rr * k, 3.0, (0, 0.6, z), 'indigo' if q else 'indigo_claro', tr, rot=(r(-10), r(5 - 10 * q), 0), esc=(1.15, 0.86, 1))
    caixa('pa_ponta', (9.4, 2.2, 30), (7.4, 10.8 * k, 32), 'indigo', tr, 1.0, rot=(r(4), r(-7), 0), dobra=0.9)
    for q, z in enumerate((21, 24.6)):
        caixa('pa_lista%d' % q, (9.8, 2.8, 1.3), (8.8 - q * 0.4, 11.6 * k, z), 'osso', tr, 0.4, rot=(r(4), r(-7), 0))
    for q in range(5):
        fio('pa_fr%d' % q, [(5.4 + q * 2.0, 11.8 * k, 17.6), (5.0 + q * 2.1, 12.2 * k, 13)], 0.6, 'indigo_claro', tr)
    bola('pa_broche', 1.8, (6.4, -11.4 * k, 45.6), 'ouro', tr, seg=10)


def sandalia_duna(J, k, pk):
    """Raquetes de capim trançado: espalham o peso na areia. Tiras azuis até o tornozelo."""
    G('sandaliaDuna')
    for lado, s in LADOS:
        jo, to = J['joelho_' + lado], J['tornozelo_' + lado]
        c = tubo('sn_sola_' + lado, 9.8 * pk, 9.8 * pk, 1.5, (0, -4.8, -7.9), 'capim', to, lados=28)
        c.scale = (1, 1.62, 1)
        anel('sn_aro_' + lado, 9.8 * pk, 1.25, (0, -4.8, -8.4), 'couro', to, esc=(1, 1.62, 1))
        for q in range(7):                     # a trama
            y = -13.8 + q * 3.1
            w = 9.2 * pk * math.sqrt(max(0.1, 1 - ((y + 4.8 + 0) / 15.9) ** 2))
            caixa('sn_tr%s%d' % (lado, q), (2 * w, 1.1, 0.8), (0, y, -7.4), 'capim_claro', to, 0.3)
        for x in (-4.6, 0, 4.6):
            caixa('sn_tl%s%d' % (lado, x), (1.0, 26 - abs(x), 0.8), (x, -4.8, -7.1), 'couro', to, 0.3)
        for q, (y, h) in enumerate(((-8.6, 4.2), (-3.6, 5.6))):
            anel('sn_t%s%d' % (lado, q), 5.0 * pk, 1.2, (0, y, -5.6 + q), 'bota', to, rot=(r(90 - q * 14), 0, 0), esc=(1, h / 5.4, 1.5))
        for q, z in enumerate((0.8, 4.6)):
            anel('sn_c%s%d' % (lado, q), 4.6 * pk + q * 0.4, 1.0, (0, 0.6, -F.CANELA + z + 1), 'bota', jo, rot=(r(10 - 20 * q), r(8 * (-1) ** q), 0), esc=(1, 1.05, 1.3))
        bola('sn_no_' + lado, 1.6, (4.8 * pk * s, -1, -F.CANELA + 3), 'bota_clara', jo, seg=8)


def botas_lastro(J, k, pk):
    """Botas de lastro da Torre: sola de chumbo com dentes, biqueira de chumbo, cano alto e três tiras grossas."""
    G('botasLastro')
    for lado, s in LADOS:
        jo, to = J['joelho_' + lado], J['tornozelo_' + lado]
        ch = -F.CANELA
        tubo('bl_cano_' + lado, 7.4 * k, 6.8 * pk, 23, (0, 0, ch + 23), 'bota', jo, lados=24, dobra=0.3)
        tubo('bl_dobra_' + lado, 8.4 * k, 8.0 * k, 4.6, (0, 0, ch + 24), 'bota_clara', jo, lados=24)
        for q, z in enumerate((4.6, 11, 17)):
            tubo('bl_t%s%d' % (lado, q), 7.9 * k, 7.8 * k, 3.0, (0, 0, ch + z + 1.5), 'bota_escura', jo, lados=24)
            caixa('bl_f%s%d' % (lado, q), (4.2, 1.8, 4.2), (1.6 * s, -7.9 * k, ch + z), 'metal', jo, 0.5)
        caixa('bl_pe_' + lado, (13 * pk, 20 * pk, 9), (0, -4.6, -3.4), 'bota', to, 3.0)
        bola('bl_calc_' + lado, 6.9 * pk, (0, 2.4, -2.8), 'bota', to, esc=(0.96, 1, 1.0), seg=18)     # calcanhar cheio: a garra do Escamado não fura
        bola('bl_bico_' + lado, 7.4 * pk, (0, -13.4, -4.0), 'chumbo', to, esc=(1, 0.92, 0.78), seg=22)
        for sx in (-1, 0, 1):
            bola('bl_r%s%d' % (lado, sx), 1.0, (4 * sx, -17.6 + abs(sx) * 1.6, -0.6 - abs(sx) * 0.6), 'metal', to, seg=8)
        caixa('bl_sola_' + lado, (15.4 * pk, 27 * pk, 5.0), (0, -5.6, -8.0), 'chumbo', to, 1.2)
        caixa('bl_risco_' + lado, (15.8 * pk, 27.4 * pk, 0.9), (0, -5.6, -6.8), 'chumbo_escuro', to, 0.3)
        for q in range(4):
            for sx in (-1, 1):
                caixa('bl_d%s%d%d' % (lado, q, sx), (2.0, 3.6, 3.2), (7.2 * pk * sx, -14.6 + q * 6.2, -9.0), 'chumbo_escuro', to, 0.4)


def odre(J, k):
    """O odre de costas do povo das Dunas: um couro inteiro de cabra cheio de água, costurado, com alças azuis e bica."""
    G('odre')
    tr = J['tronco']
    for s in (-1, 1):
        caixa('od_alca%d' % s, (4.0, 1.8, 30), (8.4 * s, -10.4 * k, 31), 'indigo', tr, 0.6, rot=(0, r(4 * s), 0))
        caixa('od_alcao%d' % s, (4.0, 21 * k, 1.8), (8.6 * s, 1, 46.8), 'indigo', tr, 0.7)
        caixa('od_f%d' % s, (5, 2.2, 3.2), (8.0 * s, -11.0 * k, 22), 'ouro', tr, 0.5)
    caixa('od_tira', (15, 1.6, 2.6), (0, -11.4 * k, 36), 'indigo_claro', tr, 0.4)
    bola('od_bojo', 17, (0, 20, 17), 'cabra', tr, esc=(1.02, 0.70, 1.12), seg=30)
    bola('od_alto', 13, (0, 18.6, 34), 'cabra', tr, esc=(1.05, 0.70, 0.95), seg=26)
    for s in (-1, 1):                          # as patas amarradas viram as argolas
        cone('od_pa%d' % s, 4.2, 2.4, 9, 'cabra', tr, (11.6 * s, 18, 42), (0, r(42 * s), 0), 12, True)
        anel('od_pan%d' % s, 2.8, 0.9, (14 * s, 18, 44.6), 'corda', tr, rot=(0, r(42 * s), 0))
        cone('od_pb%d' % s, 2.2, 4.4, 9, 'cabra', tr, (13 * s, 20, 3), (0, r(-40 * s), 0), 12, True)
        anel('od_pbn%d' % s, 2.8, 0.9, (15 * s, 20, 0.8), 'corda', tr, rot=(0, r(-40 * s), 0))
    tubo('od_garg', 3.6, 4.8, 9, (2, 18, 54), 'cabra_escura', tr, rot=(0, r(8), 0), lados=16)
    anel('od_gan', 4.1, 1.1, (1.6, 18, 49), 'corda', tr, rot=(0, r(8), 0))
    tubo('od_rolha', 3.0, 3.0, 4.4, (2.6, 18, 57.6), 'madeira', tr, rot=(0, r(8), 0), lados=12)
    arco = [(math.sin(r(a)) * 0, 20 + math.cos(r(a)) * 12.2, 17 + math.sin(r(a)) * 19.4) for a in range(-60, 62, 12)]
    fio('od_cost', arco, 0.7, 'cabra_escura', tr)
    for q, p in enumerate(arco[1:-1]):
        caixa('od_pt%d' % q, (5.0, 1.2, 0.9), (p[0], p[1] + 0.3, p[2]), 'corda', tr, 0.3, rot=(0, r(12 if q % 2 else -12), 0))
    for q, z in enumerate((9, 27)):            # as cintas que seguram o peso
        anel('od_ci%d' % q, (17.2, 16.2)[q], 1.35, (0, 19.8, z), 'indigo' if q else 'indigo_claro', tr, esc=(1, 0.71, 1.4))
    tubo('od_bica', 1.6, 1.8, 7, (13, 27, 7), 'metal', tr, rot=(r(-60), 0, r(-40)), lados=10)


def veste(J, raca, so=None):
    """so: as camadas pedidas (montar só elas poupa um minuto por vez); None monta todas."""
    k = 1.06 if raca == 'casco' else 1.0
    pk = 1.05 if raca != 'andarilho' else 1.0
    for nome, faz in (('poncho', lambda: poncho(J, k)), ('muda', lambda: muda(J, k)), ('criado', lambda: criado(J, k)),
                      ('botasFeltro', lambda: botas_feltro(J, k, pk)), ('armacao', lambda: armacao(J, k)), ('mascara', lambda: mascara(J, k, raca)),
                      ('panoAzul', lambda: pano_azul(J, k, raca)), ('sandaliaDuna', lambda: sandalia_duna(J, k, pk)), ('botasLastro', lambda: botas_lastro(J, k, pk)), ('odre', lambda: odre(J, k))):
        if so is None or nome in so:
            faz()
    F.GRUPO[0] = None
