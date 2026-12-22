"""Rahal: gente com cara própria. Cada personagem com nome tem corpo, cabeça, cabelo, roupa e objetos só dele.

Usa o mesmo esqueleto, as mesmas poses, a mesma câmera e o mesmo pós-processo do fazer_sprite.py; o que muda é o modelo.
    python3 experimentos/sprite-detalhado/gente.py bento                       # folha inteira em mvp-deserto/arte/gente/
    python3 experimentos/sprite-detalhado/gente.py bento --previa=/tmp/x       # só parado e um passo, para olhar
Opções: --amostras=N (luz), --so=baixo,direita, --colunas=parado,passo1.
O json leva as âncoras do corpo (cabeça, costas, pés) e 'mao': quanto a mão dele fica longe da mão do andarilho em cada
quadro. Com isso o jogo encaixa chapéus e armas, que são desenhados uma vez só, em corpos de tamanhos diferentes.
"""
import json
import math
import os
import random
import sys
import tempfile

import bpy
import bmesh
import numpy as np
from mathutils import Vector
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fazer_sprite as F  # noqa: E402
from fazer_sprite import anel, bola, caixa, tubo, vazio  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'mvp-deserto', 'arte', 'gente')
r = math.radians
LADOS = (('esq', -1), ('dir', 1))
ANDA = ['parado'] + ['passo%d' % i for i in range(1, 9)] + ['agachado', 'caido']   # quem só anda e conversa


# ---------- peças de uso geral ----------
def malha(nome, bm, mat, pai, loc=(0, 0, 0), rot=(0, 0, 0), grossura=0.0, dobra=0.0, liso=True):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    if grossura:
        o.modifiers.new('grossura', 'SOLIDIFY').thickness = grossura
    F._fim(o, nome, mat, pai, loc, rot, liso)
    if dobra:
        F.dobras(o, dobra)
    return o


def pano(nome, r_cima, r_baixo, comp, mat, pai, loc=(0, 0, 0), rot=(0, 0, 0), ach=0.8, pregas=0, fundo=0.0,
         rasgo=0.0, abre=None, bico=0.0, seg=72, semente=1):
    """Pano em volta do corpo: um cone sem tampa que desce de z=0 até -comp. pregas e fundo: quantas dobras e quanto
    elas entram; rasgo: barra irregular; abre=(centro, largura) em graus: abertura (0 = frente); bico: ponta nas costas."""
    rnd = random.Random(semente)
    bm = bmesh.new()
    niveis = 10
    a0, a1 = (abre[0] + abre[1] / 2, abre[0] + 360 - abre[1] / 2) if abre else (0, 360)
    n = seg + 1 if abre else seg
    solto = [rnd.uniform(0, rasgo) for _ in range(n)]
    grade = []
    for i in range(niveis + 1):
        t = i / niveis
        linha = []
        for k in range(n):
            a = r(a0 + (a1 - a0) * k / seg)
            tras = max(0.0, -math.cos(a)) ** 3
            raio = r_cima + (r_baixo - r_cima) * t ** 0.85
            raio += fundo * t * math.cos(pregas * a) if pregas else 0
            z = -(comp + bico * tras - solto[k]) * t
            linha.append(bm.verts.new((math.sin(a) * raio, -math.cos(a) * raio * ach, z)))
        grade.append(linha)
    for i in range(niveis):
        for k in range(n if not abre else n - 1):
            k2 = (k + 1) % n
            bm.faces.new((grade[i][k], grade[i][k2], grade[i + 1][k2], grade[i + 1][k]))
    return malha(nome, bm, mat, pai, loc, rot, 1.3)


def em_volta(raio, graus, ach=1.0):
    a = r(graus)
    return math.sin(a) * raio, -math.cos(a) * raio * ach


def fio(nome, pontos, raio, mat, pai):
    """Corda, colar ou tira redonda passando pelos pontos."""
    cu = bpy.data.curves.new(nome, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth, cu.bevel_resolution = raio, 2
    sp = cu.splines.new('NURBS')
    sp.points.add(len(pontos) - 1)
    for p, q in zip(sp.points, pontos):
        p.co = (*q, 1)
    sp.use_endpoint_u, sp.order_u = True, 3
    o = bpy.data.objects.new(nome, cu)
    o['g'] = F.GRUPO[0] or ''
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(F.material(mat))
    o.parent = pai
    return o


def mechas(cab, mats, semente, raio=13.9, comp=1.0, solto=0.0, voltas=(72, 58, 44, 30, 16, 4), linha=-3.5, frente=True, desce=7.5, fluxo=(0, 0.55, -1)):
    """Cabelo: a calota do couro cabeludo e as mechas por cima. solto: quanto as mechas espetam para fora."""
    rnd = random.Random(semente)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=raio)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < linha - desce * v.co.y / raio], context='VERTS')
    c = malha('calota', bm, mats[0], cab, (0, 0.6, 0.6), grossura=1.6)
    c.scale = (1.0, 0.98, 1.06)
    n = 0
    for lat in voltas:
        q = 25 if lat < 60 else 11
        for k in range(q):
            la, lo = r(lat + rnd.uniform(-5, 5)), r(k / q * 360 + rnd.uniform(-9, 9) + lat)
            d = Vector((math.cos(la) * math.sin(lo), math.cos(la) * math.cos(lo), math.sin(la)))
            if d.z < -0.25 - 0.55 * d.y or (d.y < -0.15 and lat < 45) or (d.y < -0.25 and abs(d.x) > 0.4 and lat < 60):
                continue
            base = Vector(fluxo)
            if d.y < -0.3:
                if not frente:
                    continue
                base = Vector((rnd.choice((-0.7, 0.7)) if solto else 0.7, 0.1, -0.35))
            flui = (base - d * d.dot(base)).normalized()
            flui = (flui + d * solto * rnd.uniform(0.4, 1.3) + Vector((rnd.uniform(-1, 1), 0, 0)) * solto * 0.4).normalized()
            m = bola('mecha%d' % n, 2.5, tuple(d * (raio + 0.6) + flui * 3.2 * comp + Vector((0, 0.6, 0.6))),
                     mats[0] if rnd.random() < 0.6 else mats[1 + n % (len(mats) - 1)], cab,
                     esc=(rnd.uniform(0.5, 0.8), 0.6, rnd.uniform(1.6, 2.6) * comp), seg=10)
            m.rotation_mode = 'QUATERNION'
            m.rotation_quaternion = flui.to_track_quat('Z', 'Y')
            n += 1


def franja(cab, mats, semente, n=15, baixo=5.0, lado=2.5):
    """Mechas da frente, do alto da testa até perto das sobrancelhas, de tamanhos diferentes."""
    rnd = random.Random(semente)
    for k in range(n):
        x = -11.5 + 23 * k / (n - 1) + rnd.uniform(-0.6, 0.6)
        fim = baixo + rnd.uniform(-1.6, 3.0) - abs(x) * 0.12
        x2 = x + lado * rnd.uniform(0.2, 1.2)
        y = lambda v, z: -math.sqrt(max(4, 14.9 ** 2 - v * v - (z * 0.9) ** 2))
        pts = [(x * 0.7, y(x * 0.7, 13), 12.6), (x * 0.95, y(x * 0.95, 9.6) - 0.8, 9.8), (x2, y(x2, fim) - 0.6, fim)]
        fio('franja%d' % k, pts, rnd.uniform(1.0, 1.5), mats[k % len(mats)], cab)


def rosto(cab, sobr=1.1, sobr_ang=9, boca='seria', nariz=1.0, olho_z=0.4, idade=0, cor_sobr='cabelo', queixo=(1.15, 1.0, 0.85)):
    """Rosto com pálpebra, branco do olho, íris, nariz com sombra, boca e, com a idade, rugas."""
    bola('cranio', 13, (0, 0, 0), 'pele', cab, esc=(1, 0.95, 1.08), seg=32)
    bola('queixo', 8.5, (0, -4.6, -8.2), 'pele', cab, esc=queixo, seg=24)
    bola('nariz', 1.9, (0, -12.5, -2.6), 'pele', cab, esc=(0.9 * nariz, 1.0 * nariz, 1.35), seg=14)
    caixa('nariz_sombra', (2.8 * nariz, 1, 0.9), (0, -12.9, -4.9), 'pele_funda', cab, 0.2)
    for s in (-1, 1):
        bola('orelha_%d' % s, 3.6, (12.6 * s, 0.8, -1.2), 'pele', cab, esc=(0.45, 0.85, 1.2))
        bola('orelha_dentro_%d' % s, 1.7, (13.9 * s, 0.2, -1.0), 'pele_funda', cab, esc=(0.4, 0.8, 1.2))
        x = 4.7 * s
        caixa('olho_%d' % s, (4.0, 1.0, 2.7), (x, -11.75, olho_z), 'olho_branco', cab, 0.4, rot=(0, 0, r(14 * s)))
        caixa('iris_%d' % s, (2.0, 1.0, 2.7), (x - 0.35 * s, -12.15, olho_z), 'iris', cab, 0.2, rot=(0, 0, r(14 * s)))
        caixa('pupila_%d' % s, (1.0, 0.8, 1.6), (x - 0.35 * s, -12.45, olho_z + 0.2), 'olho', cab, 0.1, rot=(0, 0, r(14 * s)))
        caixa('brilho_%d' % s, (0.6, 0.6, 0.6), (x - 0.75, -12.9, olho_z + 0.8), 'olho_branco', cab, 0)
        caixa('palpebra_%d' % s, (4.6, 0.9, 0.55), (x, -11.8, olho_z - 1.65), 'pele_funda', cab, 0.1, rot=(0, 0, r(14 * s)))
        caixa('cilio_%d' % s, (4.6, 1.0, 0.75), (x, -12.0, olho_z + 1.75), 'pele_funda' if idade else 'olho', cab, 0.2, rot=(0, 0, r(14 * s)))
        caixa('sobr_%d' % s, (5.4, 1.3, 1.1 * sobr), (4.9 * s, -11.9, olho_z + 4.4), cor_sobr, cab, 0.3, rot=(0, r(sobr_ang * s), r(14 * s)))
        if idade:
            caixa('bolsa_olho_%d' % s, (3.6, 0.8, 0.9), (4.9 * s, -11.5, olho_z - 2.6), 'pele_funda', cab, 0.2, rot=(0, r(-8 * s), r(16 * s)))
            caixa('sulco_%d' % s, (0.95, 0.8, 4.2), (4.7 * s, -12.1, -6.0), 'pele_funda', cab, 0.2, rot=(0, r(-22 * s), 0))
            caixa('pe_de_galinha_%d' % s, (2.4, 0.9, 0.9), (9.0 * s, -8.9, olho_z - 0.8), 'pele_funda', cab, 0.2, rot=(0, r(18 * s), r(42 * s)))
    if idade:
        for k, (w, z) in enumerate(((7, 7.2), (5, 8.9))):
            caixa('testa_ruga%d' % k, (w, 0.8, 0.55), (0, -11.6 + k * 0.4, z), 'pele_funda', cab, 0.1)
    if boca == 'seria':
        caixa('boca', (5, 0.9, 1.0), (0, -12.4, -7.8), 'boca', cab, 0.25)
        caixa('labio', (3.2, 0.7, 0.8), (0, -12.5, -9.3), 'pele_funda', cab, 0.2)
    elif boca == 'sorriso':       # aberta, com os dentes de cima
        caixa('boca', (7.2, 0.9, 3.0), (0, -12.3, -8.0), 'boca', cab, 0.8)
        caixa('dentes', (6.0, 0.9, 1.5), (0, -12.75, -7.4), 'olho_branco', cab, 0.3)
        for s in (-1, 1):
            caixa('covinha_%d' % s, (1.0, 0.8, 2.4), (4.7 * s, -11.8, -6.9), 'pele_funda', cab, 0.2, rot=(0, r(-18 * s), 0))
    elif boca == 'mansa':         # sorriso fechado
        caixa('boca', (4.6, 0.9, 1.0), (0, -12.4, -8.0), 'boca', cab, 0.25)
        for s in (-1, 1):
            caixa('boca_canto_%d' % s, (1.6, 0.9, 1.0), (2.9 * s, -12.1, -7.3), 'boca', cab, 0.2)


def mao(lado, s, pun, k=1.0, fechada=False, mat='pele', garras=None):
    caixa('palma_' + lado, (3.8 * k, 6.8 * k, 7.5 * k), (0, -0.4, -3.6 * k), mat, pun, 1.4)
    bola('polegar_' + lado, 1.6 * k, (-1.5 * s * k, -3.8 * k, -3.4 * k), mat, pun, esc=(1, 1, 2.0), rot=(r(20), 0, 0))
    for i in range(4):
        y = (-2.4 + i * 1.65) * k
        if fechada:
            bola('dedo_%s%d' % (lado, i), 1.45 * k, (-1.6 * s * k, y, -7.0 * k), mat, pun, esc=(1.6, 0.85, 1.2))
        else:
            bola('dedo_%s%d' % (lado, i), 1.25 * k, (0.2 * s, y, -8.6 * k), mat, pun, esc=(1, 0.9, 2.2))
        if garras:
            bola('garra_%s%d' % (lado, i), 0.9, (0.2 * s, y, -11.6 * k), garras, pun, esc=(0.9, 0.9, 1.6))


def junta(J, P):
    """O esqueleto, com as medidas da pessoa. Os nomes são os que as poses do fazer_sprite usam."""
    F.COXA, F.CANELA = P.get('coxa', 36.0), P.get('canela', 33.0)
    J['raiz'] = vazio('andarilho', (0, 0, 0))
    pel = J['pelve'] = vazio('pelve', (0, 0, F.TORNOZELO + F.COXA + F.CANELA), J['raiz'])
    tr = J['tronco'] = vazio('tronco', (0, 0, 8), pel)
    J['cabeca'] = vazio('cabeca', (0, P.get('cab_y', 0), P.get('cab_z', 69)), tr)
    for lado, s in LADOS:
        c = J['coxa_' + lado] = vazio('coxa_' + lado, (P.get('quadril', 9) * s, 0, 0), pel)
        jo = J['joelho_' + lado] = vazio('joelho_' + lado, (0, 0, -F.COXA), c)
        J['tornozelo_' + lado] = vazio('tornozelo_' + lado, (0, 0, -F.CANELA), jo)
        o = J['ombro_' + lado] = vazio('ombro_' + lado, (P.get('ombro', 16.5) * s, 0, P.get('ombro_z', 40)), tr)
        co = J['cotovelo_' + lado] = vazio('cotovelo_' + lado, (0, 0, -P.get('braco', 26)), o)
        J['punho_' + lado] = vazio('punho_' + lado, (0, 0, -P.get('antebraco', 21)), co)
    return pel, tr, J['cabeca']


def bota(J, lado, s, mat='bota', k=1.0, cano=13, cadarco=True, dobra=False):
    joe, tor, C = J['joelho_' + lado], J['tornozelo_' + lado], F.CANELA
    tubo('cano_' + lado, 6.2 * k, 5.8 * k, cano, (0, 0, -C + cano), mat, joe, dobra=0.3)
    anel('cano_borda_' + lado, 6.2 * k, 1.1, (0, 0, -C + cano), mat, joe)
    if dobra:
        tubo('cano_dobra_' + lado, 7.4 * k, 6.8 * k, 4.5, (0, 0, -C + cano + 1), mat + '_clara', joe)
    caixa('pe_' + lado, (11.5 * k, 19 * k, 9), (0, -4.5 * k, -4.2), mat, tor, 3.2)
    bola('bico_' + lado, 5.8 * k, (0, -12.5 * k, -4.8), mat, tor, esc=(1, 1.1, 0.75))
    caixa('biqueira_' + lado, (8.5 * k, 1.4, 1.2), (0, -11.0 * k, -0.9), 'sola', tor, 0.3, rot=(r(-24), 0, 0))
    caixa('sola_' + lado, (12.6 * k, 25 * k, 2.8), (0, -6.2 * k, -8.6), 'sola', tor, 1.0)
    caixa('salto_' + lado, (11 * k, 6.5 * k, 1.6), (0, 3.6 * k, -9.0), 'sola', tor, 0.4)
    if cadarco:
        for i in range(max(2, int(cano / 3.2))):
            caixa('cadarco_%s%d' % (lado, i), (5.6 * k, 0.9, 1.0), (0, -6.1 * k, -C + cano - 2 - i * 3), 'cadarco', joe, 0.3, rot=(0, r(18 if i % 2 else -18), 0))
    else:
        for z in (cano - 4, cano - 10):
            anel('tira_%s%d' % (lado, z), 6.4 * k, 0.9, (0, 0, -C + z), 'couro', joe)
            caixa('fivela_%s%d' % (lado, z), (2.6, 1.2, 2.8), (3.6 * k * s, -5.6 * k, -C + z), 'metal', joe, 0.4)


def pontos(nome, a, b, n, mat, pai, tam=(1.5, 0.9, 1.1)):
    """Costura: tracinhos de a até b."""
    a, b = Vector(a), Vector(b)
    for i in range(n):
        caixa('%s%d' % (nome, i), tam, tuple(a.lerp(b, (i + 0.5) / n)), mat, pai, 0.2)


# ---------- Ferreiro Bento: largo, braço de marreta, avental de couro queimado, martelo no ombro ----------
def bento(J):
    pel, tr, cab = junta(J, dict(coxa=34.0, canela=31.0, quadril=10.5, ombro=22.5, ombro_z=39, cab_z=66.5))
    # calça grossa e cinto largo
    caixa('quadril', (32, 21, 15), (0, 0, 1), 'calca', pel, 6, dobra=0.6)
    c = tubo('cinto', 17.6, 17.6, 5.2, (0, 0, 10.4), 'couro_escuro', pel, lados=32)
    c.scale = (1, 0.72, 1)
    for lado, s in LADOS:
        cx, jo = J['coxa_' + lado], J['joelho_' + lado]
        tubo('coxa_' + lado, 10.4, 8.2, F.COXA + 2, (0, 0, 1), 'calca', cx, dobra=0.9)
        bola('joelho_' + lado, 8.2, (0, -0.3, 0), 'calca', jo)
        tubo('canela_' + lado, 8.0, 7.2, F.CANELA - 10, (0, 0, 0), 'calca', jo, dobra=0.8)
        caixa('joelheira_' + lado, (9.5, 2.4, 10), (0, -7.4, -0.5), 'couro_escuro', jo, 1.4)
        pontos('jcost_' + lado, (-3.8, -8.8, 3.4), (3.8, -8.8, 3.4), 3, 'costura', jo)
        bota(J, lado, s, k=1.12, cano=14, cadarco=False)
    # tronco de barril, camisa aberta no peito, suspensório de couro nas costas
    caixa('camisa', (40, 24, 39), (0, 0.5, 26), 'camisa', tr, 10, dobra=1.0)
    bola('barriga', 16, (0, -2.5, 16), 'camisa', tr, esc=(1.12, 0.78, 0.85))
    bola('trapezio', 15, (0, 2, 43), 'camisa', tr, esc=(1.2, 0.72, 0.5))
    caixa('peito', (11, 2.4, 11), (0, -11.6, 41), 'pele', tr, 2.4)
    bola('peito_pelo', 3.4, (0, -13.2, 39), 'pele_funda', tr, esc=(1.1, 0.4, 1.2))
    for s in (-1, 1):
        caixa('gola_%d' % s, (5, 2.4, 13), (6.6 * s, -12.0, 42), 'camisa_clara', tr, 1.0, rot=(0, r(-20 * s), 0))
    fio('cordao', [(-6, -10, 47), (-3.6, -13.6, 42), (0, -14.4, 39.5), (3.6, -13.6, 42), (6, -10, 47)], 0.55, 'couro_escuro', tr)
    caixa('pingente', (2.4, 1.2, 3.2), (0, -14.8, 38.0), 'metal', tr, 0.4)
    tubo('pescoco', 7.6, 8.4, 10, (0, 0.5, 54), 'pele', tr)
    # avental: peitilho, saia que acompanha a perna, bolso com ferramentas, remendo e queimados
    caixa('av_peito', (27, 3.2, 24), (0, -14.4, 23), 'avental', tr, 1.2, dobra=0.4)
    pontos('av_cost_t', (-11.5, -16.2, 33.4), (11.5, -16.2, 33.4), 8, 'costura', tr)
    for s in (-1, 1):
        caixa('av_alca_%d' % s, (3.8, 1.8, 16), (9.4 * s, -12.4, 40), 'couro_escuro', tr, 0.5, rot=(r(-14), r(7 * s), 0))
        caixa('av_fivela_%d' % s, (4.8, 1.8, 3.6), (10.2 * s, -15.6, 33.0), 'metal', tr, 0.5)
        caixa('av_costas_%d' % s, (3.8, 1.8, 42), (0, 13.4, 28), 'couro_escuro', tr, 0.5, rot=(0, r(32 * s), 0))
        caixa('av_ombro_%d' % s, (3.8, 22, 1.8), (10.5 * s, 0.5, 47.4), 'couro_escuro', tr, 0.5)
    caixa('av_x', (6, 2.4, 6), (0, 14.4, 28), 'couro_escuro', tr, 1.6)
    av = J['avental'] = vazio('avental', (0, -13.2, 9), pel)
    caixa('av_saia', (32, 3.2, 45), (0, -1.6, -17), 'avental', av, 1.4, dobra=0.7)
    for s in (-1, 1):
        caixa('av_lado_%d' % s, (3, 11, 34), (16.6 * s, 4.6, -16), 'avental', av, 1.2, rot=(0, 0, r(-12 * s)), dobra=0.5)
    pontos('av_cost_b', (-14, -3.6, -37), (14, -3.6, -37), 9, 'costura', av)
    caixa('av_bolso', (16, 2.4, 11), (-4, -4.0, -11), 'avental_claro', av, 1.0)
    pontos('av_bolso_cost', (-11, -5.4, -6.4), (3, -5.4, -6.4), 5, 'costura', av)
    tubo('tenaz_a', 0.9, 0.9, 11, (-8, -4.4, 0.5), 'metal', av, rot=(0, r(10), 0), lados=8)
    tubo('tenaz_b', 0.9, 0.9, 11, (-5.4, -4.4, 0.5), 'metal', av, rot=(0, r(-10), 0), lados=8)
    tubo('cinzel', 1.4, 1.0, 9, (0.4, -4.4, -1.0), 'madeira', av, lados=8)
    caixa('av_remendo', (8, 1.4, 8), (9, -3.6, -26), 'couro_escuro', av, 0.6, rot=(0, r(9), 0))
    pontos('av_rem_c', (6, -4.6, -22.8), (12, -4.6, -22), 3, 'costura', av)
    for k, (x, z, q) in enumerate(((-10, -30, 2.4), (-6.5, -32, 1.2), (11, -12, 1.5))):
        bola('queimado_%d' % k, q, (x, -3.2, z), 'fuligem', av, esc=(1.3, 0.25, 0.9))
    bola('queimado_p', 1.7, (6, -16.0, 21), 'fuligem', tr, esc=(1.3, 0.25, 1.0))
    # braços de ferreiro: manga arregaçada, antebraço grosso, munhequeira e fuligem
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('ombro_' + lado, 10.0, (-1.2 * s, 0, -1), 'camisa', om, esc=(1, 1, 1.05))
        tubo('manga_' + lado, 9.6, 8.6, 19, (0, 0, 0), 'camisa', om, dobra=0.8)
        anel('manga_volta_' + lado, 7.8, 2.0, (0, 0, -19), 'camisa_clara', om)
        anel('manga_volta2_' + lado, 7.6, 1.4, (0, 0, -21.6), 'camisa', om)
        tubo('braco_' + lado, 7.0, 6.2, 12, (0, 0, -16), 'pele', om)
        bola('cotovelo_' + lado, 6.4, (0, 0, 0), 'pele', co)
        bola('muque_' + lado, 6.9, (0, -0.4, -6), 'pele', co, esc=(1, 1.05, 1.35))
        tubo('antebraco_' + lado, 6.2, 4.6, 21, (0, 0, 0), 'pele', co)
        tubo('munhequeira_' + lado, 5.9, 5.3, 7, (0, 0, -12.5), 'couro_escuro', co)
        anel('munheq_tira_' + lado, 5.9, 0.7, (0, 0, -16), 'metal', co)
        bola('fuligem_' + lado, 2.4, (5.6 * s, -3.0, -6), 'fuligem', co, esc=(0.5, 1, 1.4))
        mao(lado, s, pu, 1.28, fechada=True)
    # martelo na mão direita, apoiado no ombro
    mt = vazio('martelo', (0, -1, -5), J['punho_dir'], (r(78), 0, r(4)))
    mt.scale = (1.2, 1.2, 1.12)
    tubo('mart_cabo', 1.7, 1.9, 33, (0, 0, 25), 'madeira', mt, lados=10)
    for z in (-3, -6):
        anel('mart_pega%d' % z, 1.9, 0.6, (0, 0, z), 'couro_escuro', mt)
    caixa('mart_cabeca', (9, 17, 9), (0, 0, 27), 'metal', mt, 1.4)
    caixa('mart_face', (10, 3.4, 10), (0, -8.2, 27), 'metal', mt, 0.8)
    caixa('mart_cinta', (9.6, 4, 9.6), (0, 1, 27), 'ferro_escuro', mt, 0.4)
    # cabeça: mandíbula larga, cabelo preto desgrenhado, barba cheia, cicatriz no supercílio
    rosto(cab, sobr=1.7, sobr_ang=-10, nariz=1.3, queixo=(1.32, 1.02, 0.95))
    bola('barba', 9.3, (0, -4.7, -9.4), 'cabelo', cab, esc=(1.3, 1.0, 0.8), seg=26)
    rnd = random.Random(5)
    for k in range(17):
        a = -100 + k * 12.5
        x, y = em_volta(11.6, a, 1.0)
        m = bola('barba_m%d' % k, 2.2, (x, y - 2.0, -10.4 - 3.6 * math.cos(r(a)) + rnd.uniform(-0.8, 0.8)), 'cabelo' if k % 3 else 'cabelo_claro', cab, esc=(0.8, 0.8, 1.9), rot=(r(-14), 0, 0), seg=10)
    for s in (-1, 1):
        caixa('bigode_%d' % s, (5.2, 1.8, 2.0), (2.7 * s, -13.1, -6.2), 'cabelo', cab, 0.7, rot=(0, r(20 * s), r(10 * s)))
        caixa('costeleta_%d' % s, (2.0, 5, 11), (12.4 * s, -2.4, -1.6), 'cabelo', cab, 0.7)
    caixa('boca2', (3.6, 1.2, 1.2), (0, -14.1, -8.4), 'boca', cab, 0.3)
    caixa('cicatriz', (1.0, 0.9, 5.4), (7.0, -11.6, 4.4), 'pele_clara', cab, 0.2, rot=(0, r(14), r(24)))
    mechas(cab, ('cabelo', 'cabelo_claro', 'cabelo_escuro'), 8, comp=1.18, solto=0.42)
    franja(cab, ('cabelo', 'cabelo_claro', 'cabelo', 'cabelo_escuro'), 4)


# ---------- Dona Celeste: miúda, curvada, coque prateado, xale bordado, saia comprida, chaves da Cisterna ----------
def celeste(J):
    pel, tr, cab = junta(J, dict(coxa=27.0, canela=24.0, quadril=7, ombro=12.5, ombro_z=33, cab_z=59, cab_y=-1, braco=22, antebraco=18))
    sa = J['saia'] = vazio('saia', (0, 0, 9), pel)
    alt = F.TORNOZELO + F.COXA + F.CANELA + 9 - 4
    pano('saia', 11.5, 21, alt, 'saia', sa, ach=0.82, pregas=13, fundo=1.5)
    f = tubo('saia_forro', 18.6, 18.6, 0.8, (0, 0, -alt * 0.90), 'saia', sa, lados=36)   # fecha a saia por baixo
    f.scale = (1, 0.82, 1)
    for k, (z, mat) in enumerate(((0.80, 'saia_faixa'), (0.90, 'saia_faixa2'))):   # duas faixas bordadas na barra
        rr = 11.5 + 9.5 * z ** 0.85
        o = pano('saia_faixa%d' % k, rr + 0.5, rr + 1.0, 3.0, mat, sa, (0, 0, -alt * z), ach=0.82, pregas=13, fundo=1.5 * z)
    for k in range(18):                                        # pontinhos do bordado
        x, y = em_volta(21.6, k * 20, 0.82)
        bola('bord%d' % k, 1.0, (x, y, -alt * 0.80 - 1.4), 'ouro', sa, seg=8)
    caixa('avental', (17, 1.8, 30), (0, -14.4, -16), 'pano_claro', sa, 0.8, rot=(r(-9), 0, 0), dobra=0.6)
    caixa('avental_bolso', (9, 1.6, 7), (-2, -16.0, -15), 'pano_sujo', sa, 0.8, rot=(r(-9), 0, 0))
    caixa('avental_rem', (5, 1.4, 5), (4.6, -17.4, -26), 'saia_faixa2', sa, 0.4, rot=(r(-9), r(12), 0))
    c = tubo('faixa', 12.4, 12.4, 4.4, (0, 0, 2.6), 'saia_faixa', sa, lados=28)
    c.scale = (1, 0.8, 1)
    anel('argola', 2.8, 0.7, (10.4, -8.4, -3.4), 'ouro', sa, rot=(r(90), 0, r(20)))
    for k in range(3):                                         # as chaves da Cisterna
        ch = vazio('chave%d' % k, (9.0 + k * 1.6, -9.6 + k * 0.6, -6), sa, (0, r(-14 + k * 14), 0))
        tubo('chave_h%d' % k, 0.8, 0.8, 7, (0, 0, 0), 'metal' if k != 1 else 'ouro', ch, lados=6)
        caixa('chave_d%d' % k, (2.6, 0.9, 1.6), (1.0, 0, -6), 'metal' if k != 1 else 'ouro', ch, 0.2)
    for lado, s in LADOS:
        tubo('perna_' + lado, 5, 3.6, F.CANELA, (0, 0, 0), 'pele', J['joelho_' + lado])
        tubo('coxa_' + lado, 6, 5, F.COXA, (0, 0, 0), 'saia', J['coxa_' + lado])
        to = J['tornozelo_' + lado]
        caixa('pe_' + lado, (8, 15, 5), (0, -3.6, -6), 'pele', to, 2.2)
        caixa('sandalia_' + lado, (9, 17, 2), (0, -4, -8.6), 'sola', to, 0.8)
        for y in (-2, -8):
            caixa('sand_tira_%s%d' % (lado, y), (9, 2.2, 5.2), (0, y, -6), 'couro_escuro', to, 1.2)
    # blusa azul e o corpo miúdo
    caixa('blusa', (23, 15, 33), (0, 0, 21), 'camisa', tr, 6.5, dobra=0.9)
    bola('corcunda', 9, (0, 4.5, 29), 'camisa', tr, esc=(1.05, 0.6, 0.9))
    caixa('decote', (6, 1.6, 7), (0, -7.0, 36), 'pele', tr, 1.6)
    for s in (-1, 1):
        caixa('gola_%d' % s, (3.4, 1.8, 9), (4.4 * s, -7.8, 35), 'camisa_clara', tr, 0.8, rot=(0, r(-22 * s), 0))
    tubo('pescoco', 4.6, 5.0, 11, (0, 0, 47), 'pele', tr)
    for k, (d, z, cor) in enumerate(((7.5, 27.5, 'ouro'), (5.4, 22.0, 'couro_escuro'))):   # colares
        fio('colar%d' % k, [(-d, -4.5, 39), (-d * 0.7, -10.2, 32), (0, -12.4, z), (d * 0.7, -10.2, 32), (d, -4.5, 39)], 0.6, cor, tr)
    tubo('medalha', 2.7, 2.7, 1.2, (0, -13.8, 26.4), 'ouro', tr, rot=(r(90), 0, 0), lados=14)
    caixa('amuleto', (2.2, 1.2, 4), (0, -13.4, 19.6), 'metal', tr, 0.4)
    # xale: pano em volta dos ombros, aberto na frente, bico nas costas, barra, bordado e franja
    xa = vazio('xale', (0, 1.2, 40), tr)
    bola('xale_costas', 12.5, (0, 3.5, -7), 'xale', xa, esc=(1.12, 0.72, 0.85))
    pano('xale', 8.5, 21, 23, 'xale', xa, ach=0.84, abre=(0, 56), bico=15, pregas=9, fundo=0.9)
    pano('xale_barra', 20.4, 21.6, 3.0, 'xale_faixa', xa, (0, 0, -20.2), ach=0.84, abre=(0, 56), pregas=9, fundo=0.9)
    for k in range(26):
        g = 32 + k * (296 / 25)
        x, y = em_volta(21.2, g, 0.84)
        tras = max(0.0, -math.cos(r(g))) ** 3
        tubo('franja%d' % k, 0.8, 0.6, 5.5, (x, y, -23 - 15 * tras), 'xale_faixa' if k % 2 else 'ouro', xa, lados=6)
        if k % 2:
            x, y = em_volta(18.2, g, 0.84)
            caixa('losango%d' % k, (2.3, 2.3, 2.3), (x, y, -14.5 - 8 * tras), 'ouro', xa, 0.2, rot=(r(45), r(45), r(g)))
    bola('broche', 2.2, (0, -11.6, 33.8), 'ouro', tr, esc=(1.2, 0.6, 1.2))
    for s in (-1, 1):       # as pontas do xale cruzadas na frente
        caixa('xale_ponta_%d' % s, (7, 2.0, 15), (4.8 * s, -10.8, 27), 'xale', tr, 0.9, rot=(r(4), r(14 * s), 0), dobra=0.5)
        caixa('xale_ponta_b%d' % s, (7.4, 2.4, 2.4), (6.6 * s, -11.4, 19.6), 'xale_faixa', tr, 0.4, rot=(r(4), r(14 * s), 0))
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('xale_ombro_' + lado, 8.4, (0, 0, -2), 'xale', om, esc=(1, 1.05, 1.2))
        tubo('xale_braco_' + lado, 8.2, 8.8, 13, (0, 0, -3), 'xale', om, dobra=0.5)
        tubo('manga_' + lado, 5.8, 5.8, 23, (0, 0, 0), 'camisa', om, dobra=0.7)
        bola('cotovelo_' + lado, 5.4, (0, 0, 0), 'camisa', co)
        tubo('manga2_' + lado, 5.4, 6.2, 11, (0, 0, 0), 'camisa', co, dobra=0.7)
        anel('punho_barra_' + lado, 5.4, 1.0, (0, 0, -11), 'camisa_clara', co)
        tubo('antebraco_' + lado, 3.4, 2.7, 18, (0, 0, 0), 'pele', co)
        anel('pulseira_' + lado, 3.4, 0.8, (0, 0, -15), 'ouro', co)
        mao(lado, s, pu, 0.86, fechada=True)
    # cabeça: rugas, olhos claros, cabelo prateado puxado para um coque com grampo
    rosto(cab, sobr=0.9, sobr_ang=14, boca='mansa', nariz=1.05, idade=1, queixo=(1.0, 0.98, 0.82))
    for s in (-1, 1):
        bola('bochecha_%d' % s, 3.0, (7.0 * s, -8.6, -4.8), 'pele_rosada', cab, esc=(1, 0.7, 0.75))
        bola('brinco_%d' % s, 1.4, (13.8 * s, -0.6, -6.6), 'ouro', cab)
        fio('fiapo_%d' % s, [(11.6 * s, -5, 6), (13.6 * s, -6, 0), (12.8 * s, -6.6, -7), (14.0 * s, -6.2, -11)], 0.75, 'cabelo', cab)
    mechas(cab, ('cabelo', 'cabelo_escuro', 'cabelo_claro'), 3, raio=13.5, comp=1.0, fluxo=(0, 1.0, 0.0), linha=-1.0, voltas=(50, 30, 12), frente=False)
    for s in (-1, 1):       # repartido no meio, penteado para os lados e para trás, rente à cabeça
        for k in range(9):
            a = r(-50 + k * 11.5)         # onde a mecha sai da risca, da testa até o alto
            p0 = Vector((0.5 * s, math.sin(a) * 13.6, math.cos(a) * 14.4 + 0.6))
            p3 = Vector((13.4 * s, -3 + k * 1.3, 1.5 - k * 0.2))
            m1 = (p0.lerp(p3, 0.35)); m1 = m1.normalized() * 14.7
            m2 = (p0.lerp(p3, 0.72)); m2 = m2.normalized() * 14.5
            fio('repart_%d%d' % (s, k), [tuple(p0), tuple(m1), tuple(m2), tuple(p3)], 1.15, ('cabelo', 'cabelo_claro', 'cabelo_escuro')[k % 3], cab)
    cq = vazio('coque', (0, 15.5, 10), cab)
    bola('coque', 7.2, (0, 0, 0), 'cabelo', cq, esc=(1.05, 0.95, 1), seg=20)
    for k, (g, m) in enumerate(((20, 'cabelo_escuro'), (75, 'cabelo_claro'), (130, 'cabelo_escuro'))):
        anel('coque_v%d' % k, 6.6, 1.1, (0, 0, 0), m, cq, rot=(r(g), r(g * 0.6), 0))
    tubo('grampo', 0.8, 0.8, 21, (10.5, 0, 4), 'madeira', cq, rot=(0, r(72), 0), lados=8)
    bola('grampo_p', 1.7, (10.5, 0, 4), 'ouro', cq)


# ---------- Joca: magro, camisa folgada, cabelo espetado, sorriso, tralha pendurada na mochila ----------
def joca(J):
    pel, tr, cab = junta(J, dict(coxa=35.0, canela=32.0, quadril=7.6, ombro=14.6, ombro_z=39, cab_z=68))
    caixa('quadril', (21, 13.5, 14), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
    fio('cinto_corda', [(em_volta(11.4, g, 0.68)[0], em_volta(11.4, g, 0.68)[1], 6.4) for g in range(0, 400, 40)], 1.1, 'corda', pel)
    for z, x in ((1.0, 2.0), (-1.4, 4.4)):
        caixa('corda_ponta%d' % int(x), (1.4, 1.4, 8), (x, -8.6, z), 'corda', pel, 0.4, rot=(0, r(-x * 5), 0))
    for lado, s in LADOS:
        cx, jo = J['coxa_' + lado], J['joelho_' + lado]
        tubo('coxa_' + lado, 7.4, 6.6, F.COXA + 2, (0, 0, 1), 'calca', cx, dobra=1.0)
        bola('joelho_' + lado, 6.7, (0, -0.4, 0), 'calca', jo)
        tubo('canela_' + lado, 6.5, 6.4, F.CANELA - 13, (0, 0, 0), 'calca', jo, dobra=0.9)
        anel('barra_' + lado, 6.0, 1.6, (0, 0, -F.CANELA + 13.5), 'calca_clara', jo)
        bota(J, lado, s, cano=11, dobra=(s < 0))
    caixa('remendo_j', (7.4, 1.8, 8), (0, -6.6, 0.5), 'remendo', J['joelho_dir'], 0.6, rot=(0, r(8), 0))
    pontos('rem_c', (-3, -7.8, 4), (3, -7.8, 4.6), 3, 'costura', J['joelho_dir'])
    pontos('rem_d', (-3, -7.8, -3.4), (3, -7.8, -2.8), 3, 'costura', J['joelho_dir'])
    caixa('bolso_c', (2.6, 9, 10), (6.8, 0, -16), 'remendo', J['coxa_dir'], 0.8)
    # camisa folgada, aberta no peito, por fora da calça
    caixa('camisa', (26, 16, 38), (0, 0, 26), 'camisa', tr, 7, dobra=1.3)
    pano('camisa_barra', 12.6, 15.4, 15, 'camisa', pel, (0, 0, 13), ach=0.7, pregas=7, fundo=0.9, rasgo=2.5, abre=(0, 16))
    caixa('peito', (6.4, 1.8, 13), (0, -7.6, 37.5), 'pele', tr, 1.4)
    for s in (-1, 1):
        caixa('gola_%d' % s, (4.6, 2.2, 11), (4.6 * s, -8.2, 40), 'camisa_clara', tr, 0.9, rot=(0, r(-17 * s), 0))
        caixa('gola_t_%d' % s, (3.4, 12, 4), (6.6 * s, 0, 46), 'camisa_clara', tr, 1.2, rot=(0, r(-16 * s), 0))
    caixa('carcela', (1.8, 1.0, 22), (0.6, -8.6, 19), 'camisa_escura', tr, 0.3)
    for k in range(3):
        bola('botao%d' % k, 0.95, (0.6, -9.2, 27 - k * 7), 'costura', tr, seg=8)
    tubo('pescoco', 4.6, 5.0, 11, (0, 0.5, 54), 'pele', tr)
    fio('cordao', [(-5, -5, 47), (-3, -8.8, 41), (0, -9.6, 36), (3, -8.8, 41), (5, -5, 47)], 0.5, 'couro_escuro', tr)
    bola('dente', 1.1, (0, -10.0, 35.0), 'olho_branco', tr, esc=(0.8, 0.7, 1.7))
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('ombro_' + lado, 6.6, (0, 0, -1), 'camisa', om)
        tubo('manga_' + lado, 6.7, 7.4, 25, (0, 0, 0), 'camisa', om, dobra=1.0)
        anel('manga_volta_' + lado, 6.3, 1.9, (0, 0, -25), 'camisa_clara', om)
        bola('cotovelo_' + lado, 4.0, (0, 0, 0), 'pele', co)
        tubo('antebraco_' + lado, 4.2, 3.1, 21, (0, 0, 0), 'pele', co)
        mao(lado, s, pu, 0.98)
    for k in range(3):      # trapo enrolado no punho
        anel('atadura%d' % k, 3.7, 1.0, (0, 0, -12.5 - k * 2.2), 'pano_claro', J['cotovelo_esq'], rot=(r(8 * (k - 1)), 0, 0))
    # bolsa atravessada: tira do ombro esquerdo ao quadril direito
    caixa('tira_f', (3.6, 1.6, 43), (-0.4, -9.2, 27), 'couro', tr, 0.5, rot=(0, r(33), 0))
    caixa('tira_fiv', (4.8, 2.0, 4.2), (-4.4, -10.0, 33), 'metal', tr, 0.4, rot=(0, r(33), 0))
    bs = vazio('bolsa', (14.2, -4.0, 0), pel, (0, 0, r(24)))
    bs.scale = (1.2, 1.2, 1.2)
    caixa('bolsa', (7.5, 14, 13), (0, 0, 0), 'couro', bs, 2.2, dobra=0.4)
    caixa('bolsa_tampa', (8.4, 14.8, 7), (0.3, 0, 4.4), 'couro_escuro', bs, 1.6)
    caixa('bolsa_fiv', (1.6, 3.2, 3.4), (4.6, 0, 1), 'metal', bs, 0.4)
    # mochila de pano com rolo, corda, panela, lamparina de sachê e saquinhos
    for s in (-1, 1):
        caixa('alca_%d' % s, (3.6, 1.6, 27), (7.6 * s, -8.9, 32), 'lona', tr, 0.5, rot=(0, r(5 * s), 0))
        caixa('alca_o_%d' % s, (3.6, 17, 1.6), (8.0 * s, 0.5, 45.8), 'lona', tr, 0.5)
        caixa('alca_m_%d' % s, (4.6, 2.0, 3.4), (7.2 * s, -9.7, 24), 'metal', tr, 0.4)
    caixa('mochila', (24, 15, 30), (0, 16, 26), 'mochila', tr, 6, dobra=1.2)
    caixa('moch_tampa', (25, 15, 9), (0, 16.4, 39), 'lona', tr, 3.5, rot=(r(-8), 0, 0), dobra=0.6)
    caixa('moch_remendo', (9, 1.8, 9), (-5, 23.8, 20), 'remendo', tr, 0.6, rot=(0, r(-10), 0))
    pontos('moch_rc', (-9, 25, 24), (-1, 25, 25.2), 4, 'costura', tr)
    for s in (-1, 1):
        caixa('moch_tira_%d' % s, (2.4, 1.4, 22), (6.5 * s, 24.4, 28), 'couro_escuro', tr, 0.4)
        caixa('moch_fiv_%d' % s, (3.6, 1.6, 3), (6.5 * s, 25.0, 30), 'metal', tr, 0.3)
    tubo('rolo', 6.4, 6.4, 34, (17, 15, 49), 'rolo', tr, rot=(0, r(90), 0), lados=20, dobra=0.6)
    for x in (-9, 0, 9):
        anel('rolo_a%d' % x, 6.7, 0.9, (x, 15, 49), 'corda', tr, rot=(0, r(90), 0))
    for s in (-1, 1):
        anel('rolo_e%d' % s, 3.6, 0.9, (17.0 * s, 15, 49), 'camisa_escura', tr, rot=(0, r(90), 0))
    pa = vazio('panela', (-14.6, 17, 22), tr, (0, r(-8), 0))    # a panela pendurada do lado
    tubo('panela', 7.0, 6.2, 4.0, (0, 0, 0), 'ferro_escuro', pa, rot=(0, r(90), 0), lados=22)
    anel('panela_b', 7.0, 0.9, (0, 0, 0), 'metal', pa, rot=(0, r(90), 0))
    caixa('panela_c', (1.8, 2.4, 12), (-0.6, 0, 11.5), 'ferro_escuro', pa, 0.6)
    for k, (x, y, z, q) in enumerate(((14.4, 12, 14, 3.6), (14.8, 19, 11, 3.0))):   # saquinhos do outro lado
        fio('sac_f%d' % k, [(12.5, y, z + 13), (x, y, z + 8), (x, y, z + 3)], 0.6, 'corda', tr)
        bola('sac%d' % k, q, (x, y, z), 'pano_claro', tr, esc=(1, 1, 1.25))
        anel('sac_a%d' % k, q * 0.55, 0.8, (x, y, z + q), 'corda', tr)
    for k in range(3):       # corda enrolada atrás
        anel('corda_r%d' % k, 5.8 - k * 0.4, 1.0, (6, 25.4 + k * 0.9, 16), 'corda', tr, rot=(r(90), 0, 0), esc=(1, 1, 1))
    # cabeça
    rosto(cab, sobr=1.3, sobr_ang=12, boca='sorriso', nariz=1.1, queixo=(1.08, 1.0, 0.86))
    caixa('risco', (3.4, 0.9, 1.0), (-7.8, -10.2, -3.6), 'pele_clara', cab, 0.2, rot=(0, r(26), r(-34)))
    for s in (-1, 1):
        caixa('costeleta_%d' % s, (1.8, 4, 8), (12.3 * s, -1.8, 0.4), 'cabelo', cab, 0.6)
    mechas(cab, ('cabelo', 'cabelo_claro', 'cabelo_escuro'), 21, comp=1.2, solto=0.75)
    franja(cab, ('cabelo', 'cabelo_claro', 'cabelo_escuro'), 9, baixo=6.2, lado=-3)
    rnd = random.Random(2)
    for k in range(13):       # o topete e o redemoinho que não assenta
        a, b = rnd.uniform(-60, 60), rnd.uniform(-28, 34)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=2.0, radius2=0.2, depth=9)
        d = Vector((math.sin(r(a)) * 0.8, math.sin(r(b)), 1)).normalized()
        o = malha('topete%d' % k, bm, 'cabelo' if k % 3 else 'cabelo_claro', cab, tuple(d * 16.5))
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = (d + Vector((0.35, -0.2, 0))).to_track_quat('Z', 'Y')


# ---------- Kesh: Escamado comprido, crista de barbatana, manto rasgado, caneca de cobre ----------
def kesh(J):
    pel, tr, cab = junta(J, dict(coxa=40.0, canela=36.0, quadril=8, ombro=15.5, ombro_z=42, cab_z=79, cab_y=-6))
    caixa('quadril', (22, 14, 14), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
    c = tubo('faixa', 12.6, 12.6, 7, (0, 0, 11), 'faixa', pel, lados=28, dobra=0.5)
    c.scale = (1, 0.7, 1)
    caixa('faixa_ponta', (6, 2, 19), (-6, -9.2, -2), 'faixa', pel, 0.8, rot=(r(3), r(5), 0), dobra=0.6)
    caixa('faixa_barra', (6.4, 2.2, 2.4), (-6.8, -9.8, -10.6), 'crista', pel, 0.3, rot=(0, r(5), 0))
    for lado, s in LADOS:
        cx, jo, to = J['coxa_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        tubo('coxa_' + lado, 7.6, 6.4, F.COXA + 2, (0, 0, 1), 'calca', cx, dobra=0.9)
        bola('joelho_' + lado, 6.6, (0, -0.4, 0), 'calca', jo)
        tubo('canela_c_' + lado, 6.5, 6.6, 17, (0, 0, 0), 'calca', jo, dobra=0.8)
        for k in range(3):
            anel('atilho_%s%d' % (lado, k), 6.0, 0.8, (0, 0, -12 - k * 3), 'corda', jo, rot=(r(10 * (k - 1)), 0, 0))
        tubo('canela_' + lado, 5.0, 3.8, F.CANELA, (0, 0, 0), 'pele', jo)
        for k in range(3):       # escamas grandes na canela
            bola('esc_can_%s%d' % (lado, k), 3.0, (0, -3.2, -21 - k * 4.6), 'escamas', jo, esc=(1.1, 0.5, 0.7))
        caixa('pe_' + lado, (9, 13, 6), (0, -3, -6), 'pele', to, 2.6)
        for k, dx in enumerate((-3.8, 0, 3.8)):
            bola('dedao_%s%d' % (lado, k), 2.5, (dx, -11 - (k == 1) * 1.6, -7.0), 'pele', to, esc=(0.95, 1.9, 0.8))
            bola('unha_%s%d' % (lado, k), 1.3, (dx, -16 - (k == 1) * 1.6, -7.6), 'garra', to, esc=(0.9, 1.7, 0.8))
        bola('espora_' + lado, 1.5, (0, 6, -6), 'garra', to, esc=(0.8, 1.6, 0.8))
    # tronco: camisa aberta mostrando as placas claras do ventre
    caixa('camisa', (28, 17, 40), (0, 0, 26), 'camisa', tr, 7, dobra=1.1)
    caixa('ventre', (9.5, 2.2, 32), (0, -8.2, 28), 'ventre', tr, 1.4)
    for k in range(7):
        caixa('ventre_l%d' % k, (9.0, 1.0, 0.95), (0, -9.4, 15.5 + k * 4.2), 'ventre_fundo', tr, 0.2)
    for s in (-1, 1):
        caixa('aba_%d' % s, (4.4, 2.2, 36), (6.6 * s, -8.8, 26), 'camisa_clara', tr, 0.9, rot=(0, r(-3 * s), 0), dobra=0.4)
        caixa('gola_%d' % s, (4, 13, 6), (8 * s, -1, 46.5), 'camisa_clara', tr, 1.4, rot=(0, r(-18 * s), 0))
    fio('cordao', [(-6, -6, 48), (-3.4, -10.4, 40), (0, -11.4, 34.5), (3.4, -10.4, 40), (6, -6, 48)], 0.6, 'couro_escuro', tr)
    tubo('amuleto', 2.9, 2.9, 1.2, (0, -12.4, 33), 'cobre', tr, rot=(r(90), 0, 0), lados=8)
    bola('amuleto_m', 1.2, (0, -13.8, 33), 'camisa_clara', tr)
    # pescoço comprido, com papada clara
    pc = vazio('pescoco', (0, 0.5, 44), tr, (r(12), 0, 0))
    tubo('pescoco', 6.0, 7.6, 32, (0, 0, 32), 'pele', pc)
    for k in range(5):
        bola('papada%d' % k, 5.2 - k * 0.25, (0, -2.8, 5 + k * 5), 'ventre', pc, esc=(0.95, 0.85, 0.5))
    # manto rasgado preso num ombro
    mt = J['manto'] = vazio('manto', (0, 3.5, 48), tr)
    pano('manto', 11.5, 21, 74, 'manto', mt, ach=0.72, abre=(-10, 158), pregas=8, fundo=1.8, rasgo=15, semente=7)
    pano('manto_gola', 13.0, 15.2, 9, 'manto_claro', mt, (0, -1, 3.6), ach=0.8, abre=(0, 46), pregas=10, fundo=0.8)
    for k, (g, z, q) in enumerate(((150, -44, 7), (205, -26, 8), (232, -52, 6))):
        x, y = em_volta(17.8 + (-z) * 0.05, g, 0.72)
        caixa('manto_rem%d' % k, (q, 1.8, q), (x, y, z), 'faixa' if k != 1 else 'manto_claro', mt, 0.5, rot=(0, r(12), r(g)))
    bola('manto_broche', 2.6, (-8.2, -9.6, 47.5), 'cobre', tr, esc=(1.1, 0.6, 1.1))
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('ombro_' + lado, 6.9, (0, 0, -1), 'camisa', om)
        tubo('manga_' + lado, 6.9, 6.8, 22, (0, 0, 0), 'camisa', om, dobra=0.8)
        anel('manga_volta_' + lado, 6.0, 1.7, (0, 0, -22), 'camisa_clara', om)
        bola('cotovelo_' + lado, 4.4, (0, 0, 0), 'pele', co)
        tubo('antebraco_' + lado, 4.6, 3.4, 21, (0, 0, 0), 'pele', co)
        for k in range(4):
            bm = bmesh.new()
            bmesh.ops.create_cone(bm, cap_ends=True, segments=5, radius1=1.7, radius2=0.2, depth=4.6)
            malha('esp_br_%s%d' % (lado, k), bm, 'crista', co, (0, 4.6, -2 - k * 4), (r(-78), 0, 0), liso=False)
        mao(lado, s, pu, 1.08, fechada=(s > 0), garras=None if s > 0 else 'garra')
    cn = vazio('caneca', (-1, -4.5, -6), J['punho_dir'], (r(80), 0, 0))     # caneca de cobre
    tubo('caneca', 5.0, 4.0, 10, (0, 0, 5.5), 'cobre', cn, lados=18)
    anel('caneca_b', 5.0, 0.8, (0, 0, 5.5), 'cobre_claro', cn)
    tubo('caneca_d', 4.3, 4.3, 0.6, (0, 0, 6.0), 'bebida', cn, lados=18)
    anel('caneca_a', 3.0, 0.8, (0, -5.4, 0.6), 'cobre_claro', cn, rot=(0, r(90), 0))
    # cabeça de lagarto: focinho comprido, sobrolho pesado, olhos amarelos, dentes, barbatana alta
    bola('cranio', 12.4, (0, 2, 1), 'pele', cab, esc=(1.04, 1.18, 0.95), seg=30)
    bola('focinho', 8.4, (0, -11.5, -3.4), 'pele', cab, esc=(0.98, 1.5, 0.72), seg=26)
    bola('mandibula', 7.4, (0, -8.4, -8.4), 'ventre', cab, esc=(1.1, 1.5, 0.48), seg=24)
    caixa('boca', (15, 18, 1.0), (0, -11.4, -6.8), 'boca', cab, 0.4)
    for s in (-1, 1):
        for k in range(3):
            bola('dente_%d%d' % (s, k), 0.95, (7.3 * s - k * 1.0 * s, -11 - k * 4.0, -7.6), 'olho_branco', cab, esc=(0.8, 0.8, 1.5), seg=8)
        bola('narina_%d' % s, 1.1, (2.8 * s, -22.4, -1.4), 'olho', cab)
        bola('orbita_%d' % s, 4.6, (7.8 * s, -7.6, 5.0), 'escamas', cab, esc=(0.95, 1.05, 0.95))
        bola('olho_%d' % s, 3.6, (8.2 * s, -9.6, 5.2), 'olho_reptil', cab, esc=(0.95, 1.0, 0.95))
        caixa('pupila_%d' % s, (1.3, 1.6, 4.6), (9.2 * s, -12.6, 5.2), 'olho', cab, 0.2, rot=(0, 0, r(35 * s)))
        bola('olho_br_%d' % s, 0.6, (8.0 * s, -13.2, 6.6), 'olho_branco', cab, seg=8)
        caixa('palpebra_%d' % s, (7.4, 8, 1.8), (8.4 * s, -7.4, 9.4), 'escamas', cab, 0.9, rot=(r(8), r(-12 * s), 0))
        for k in range(4):       # fileira de escamas do focinho à têmpora
            bola('esc_f_%d%d' % (s, k), 1.7 + k * 0.2, (4.6 * s + k * 1.1 * s, -19 + k * 4.6, 1.0 + k * 0.5), 'escamas', cab, esc=(0.9, 1.2, 0.6), seg=10)
        for k in range(4):       # leque do lado da cabeça
            bm = bmesh.new()
            bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=3.0, radius2=0.3, depth=13 - k * 1.5)
            o = malha('leque_%d%d' % (s, k), bm, 'crista' if k % 2 else 'crista_clara', cab, (14.8 * s, 5 + k * 1.0, 6 - k * 4.8), (r(-40), r((38 + k * 22) * s), 0), liso=False)
            o.scale = (1, 0.45, 1)
    for s in (-1, 1):            # um chifre inteiro, o outro quebrado
        q = 12 if s < 0 else 5
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=9, radius1=2.7, radius2=0.5 if s < 0 else 1.9, depth=q)
        malha('chifre_%d' % s, bm, 'garra', cab, (7.4 * s, 4 + (q - 5) * 0.42, 11.6 + (q - 5) * 0.26), (r(-52), r(12 * s), 0))
    # a barbatana: membrana entre espinhos, da testa até a base do pescoço
    n, alt = 11, []
    bm = bmesh.new()
    base, topo = [], []
    for k in range(n * 2 - 1):
        a = r(-26 + k * 8.2)
        h = 15.5 * math.sin(math.pi * min(1, 0.22 + k / 24)) + 2
        h *= 1.0 if k % 2 == 0 else 0.70
        d = Vector((0, math.sin(a), math.cos(a)))
        o = d * 12.6 + Vector((0, 2, 1))
        incl = Vector((0, 0.45, 0))
        base.append(bm.verts.new(o))
        topo.append(bm.verts.new(o + (d + incl).normalized() * h))
        if k % 2 == 0:
            alt.append((o, o + (d + incl).normalized() * (h + 1)))
    for k in range(len(base) - 1):
        bm.faces.new((base[k], base[k + 1], topo[k + 1], topo[k]))
    malha('barbatana', bm, 'crista_clara', cab, grossura=1.5, liso=False)
    for k, (a, b) in enumerate(alt):
        fio('barb_e%d' % k, [tuple(a), tuple(a.lerp(b, 0.5)), tuple(b)], 1.05, 'crista', cab)
    # cauda comprida saindo por baixo do manto
    jt = J['cauda'] = vazio('cauda0', (0, 8, 0), pel, (r(-138), 0, 0))
    for k, (comp, raio, curva) in enumerate(((17, 6.6, 9), (17, 5.4, 10), (16, 4.2, 13), (15, 3.0, 17), (13, 1.8, 18))):
        tubo('cauda_%d' % k, raio * 0.8, raio, comp + 1.5, (0, 0, comp + 1), 'pele', jt, lados=14)
        anel('cauda_an%d' % k, raio * 0.92, 0.8, (0, 0, comp * 0.5), 'escamas', jt)
        for m in range(2):
            bm = bmesh.new()
            bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=1.7, radius2=0.1, depth=5.4 - k * 0.6)
            malha('cauda_esp%d%d' % (k, m), bm, 'crista', jt, (0, raio * 0.9 + 1, comp * (0.3 + m * 0.45)), (r(-70), 0, 0), liso=False)
        jt = vazio('cauda_j%d' % k, (0, 0, comp), jt, (r(curva), 0, 0))


# ---------- cores de cada um ----------
BASE = {'olho': '#1a120c', 'olho_branco': '#ece4d2', 'boca': '#7a3a30', 'sola': '#2a1f17', 'metal': '#a4a49c', 'couro': '#7a4c2a', 'couro_escuro': '#4a2e1e',
        'madeira': '#94683c', 'cadarco': '#b4a684', 'costura': '#d2bd8c'}
CORES = {
    'bento': {**BASE, 'pele': '#b87a50', 'pele_funda': '#8c5438', 'pele_clara': '#dca67e', 'iris': '#4a3018', 'cabelo': '#2c221e', 'cabelo_claro': '#463630', 'cabelo_escuro': '#1e1614',
              'camisa': '#5c4a40', 'camisa_clara': '#786256', 'calca': '#46444a', 'bota': '#38281e', 'avental': '#8a5630', 'avental_claro': '#a4703e', 'fuligem': '#3c302a', 'ferro_escuro': '#4c4e54'},
    'celeste': {**BASE, 'pele': '#c08a62', 'pele_funda': '#94603f', 'pele_rosada': '#ca8064', 'iris': '#3e6a8a', 'cabelo': '#c4c0ba', 'cabelo_claro': '#e0ddd6', 'cabelo_escuro': '#94908c',
                'camisa': '#3e6690', 'camisa_clara': '#6a90b4', 'saia': '#6e4a3c', 'saia_faixa': '#a8583a', 'saia_faixa2': '#4e7270', 'pano_claro': '#cdbb94', 'pano_sujo': '#a89670',
                'xale': '#6c3e62', 'xale_faixa': '#a04a4e', 'ouro': '#dca63c'},
    'joca': {**BASE, 'pele': '#c4865a', 'pele_funda': '#985c3e', 'pele_clara': '#e4ae86', 'iris': '#5a3a1c', 'cabelo': '#2a1e1a', 'cabelo_claro': '#4a342a', 'cabelo_escuro': '#1c1412',
             'camisa': '#a04e34', 'camisa_clara': '#c06c48', 'camisa_escura': '#6e3224', 'calca': '#66624e', 'calca_clara': '#8a8468', 'remendo': '#4e6272', 'bota': '#54382a', 'bota_clara': '#86603e',
             'corda': '#bca06a', 'lona': '#5a4a30', 'mochila': '#7c6a42', 'rolo': '#54705e', 'pano_claro': '#d8c8a4', 'ferro_escuro': '#46484e'},
    'kesh': {**BASE, 'pele': '#7c8c48', 'escamas': '#56682f', 'ventre': '#c2b47a', 'ventre_fundo': '#94864e', 'olho_reptil': '#f0c030', 'boca': '#4a221e', 'garra': '#e0d2b2', 'crista': '#b03c22', 'crista_clara': '#e07434',
             'camisa': '#5c7084', 'camisa_clara': '#8298aa', 'calca': '#584638', 'faixa': '#8a5c78', 'corda': '#b89c68', 'manto': '#5e4a56', 'manto_claro': '#7e6672', 'cobre': '#b86a3a', 'cobre_claro': '#dc9258', 'bebida': '#5e2c14'},
}

MANCHAS_DE = {'kesh': {'pele': (0.30, [(0.0, 'escamas'), (0.43, 'pele')])}, 'bento': {'avental': (0.07, [(0.0, 'couro'), (0.38, 'avental')])}}


# ---------- jeito de cada um ficar e andar (por cima das poses do fazer_sprite) ----------
def dobra_pernas(J, k):
    """Passo mais curto: encolhe os ângulos das pernas e acerta a altura do quadril para o pé seguir no chão."""
    alturas = []
    for lado, _ in LADOS:
        a, b = J['coxa_' + lado].rotation_euler.x * k, J['joelho_' + lado].rotation_euler.x * k
        J['coxa_' + lado].rotation_euler.x, J['joelho_' + lado].rotation_euler.x = a, b
        J['tornozelo_' + lado].rotation_euler.x = -(a + b)
        alturas.append(F.COXA * math.cos(a) + F.CANELA * math.cos(a + b))
    J['pelve'].location.z = F.TORNOZELO + max(alturas)


def braco(J, lado, ox, oy, cot, pun=0, oz=0):
    s = -1 if lado == 'esq' else 1
    J['ombro_' + lado].rotation_euler = (r(ox), r(oy * -s), r(oz * s))
    J['cotovelo_' + lado].rotation_euler = (r(cot), 0, 0)
    J['punho_' + lado].rotation_euler = (r(pun), 0, 0)


def em_pe(q):
    return q == 'parado' or q.startswith('passo')


def jeito_bento(J, q):
    if em_pe(q):
        J['tronco'].rotation_euler.x += r(3)
        for lado, _ in LADOS:
            J['ombro_' + lado].rotation_euler.y *= 1.6
        braco(J, 'dir', -26, 8, -122, 0)
        if q == 'parado':
            braco(J, 'esq', 4, 16, -22)
        else:
            dobra_pernas(J, 0.85)
    c = [J['coxa_' + l].rotation_euler.x for l, _ in LADOS]
    J['avental'].rotation_euler = (min(0, min(c)) * (0.85 if q != 'agachado' else 0.9), 0, 0)


def jeito_celeste(J, q):
    F_alt = F.TORNOZELO + F.COXA + F.CANELA
    if q.startswith('passo'):
        dobra_pernas(J, 0.62)
    if em_pe(q):
        J['tronco'].rotation_euler.x += r(15)
        J['cabeca'].rotation_euler.x -= r(11)
        anda = math.sin(2 * math.pi * (int(q[5:]) - 1) / 8) if q != 'parado' else 0
        braco(J, 'esq', -10 + anda * 3, 6, -74, 0, -34)
        braco(J, 'dir', -10 - anda * 3, 6, -74, 0, -34)
    c = [J['coxa_' + l].rotation_euler.x for l, _ in LADOS]
    aberto = max(abs(a) for a in c)
    J['saia'].scale = (1, 1 + 0.55 * min(1, aberto / 0.5), max(0.35, J['pelve'].location.z / F_alt) if q != 'caido' else 1)
    if q == 'agachado':
        J['saia'].scale = (1.35, 2.1, 0.62)
    J['saia'].rotation_euler = (0, 0, J['pelve'].rotation_euler.z)


def jeito_joca(J, q):
    if q == 'parado':            # peso numa perna, mão na alça da mochila
        braco(J, 'esq', 20, 8, -138, 0, -24)
        J['pelve'].rotation_euler.z = r(-5)
        J['cabeca'].rotation_euler.y = r(4)
    elif q.startswith('passo'):
        J['tronco'].rotation_euler.x += r(2)


def jeito_kesh(J, q):
    if em_pe(q):
        J['tronco'].rotation_euler.x += r(5)
        braco(J, 'dir', -22, 4, -78, 8)
        fase = 2 * math.pi * (int(q[5:]) - 1) / 8 if q != 'parado' else 0
        if q != 'parado':
            dobra_pernas(J, 0.9)
        J['cauda'].rotation_euler = (r(-138), 0, r(13 * math.sin(fase)))
        J['manto'].rotation_euler = (r(-3 if q == 'parado' else 4 + 3 * math.cos(2 * fase)), 0, 0)


GENTE = {   # quadro (largura, altura, pé x, pé y) e colunas
    'bento': (bento, jeito_bento, (180, 210, 90, 180), ANDA),
    'celeste': (celeste, jeito_celeste, (150, 180, 75, 154), ANDA),
    'joca': (joca, jeito_joca, (180, 212, 90, 184), None),
    'kesh': (kesh, jeito_kesh, (200, 236, 100, 206), ANDA),
}


# ---------- âncoras ----------
def medidas(J, posiciona, cols):
    """Cabeça, costas, pés e mão direita na tela (pixels a partir dos pés), por direção e quadro."""
    from bpy_extras.object_utils import world_to_camera_view
    sc, out = bpy.context.scene, {}
    for dnome, ang in F.DIRS:
        out[dnome] = {}
        for q in cols:
            posiciona(J, q, ang)
            bpy.context.view_layer.update()
            v = out[dnome][q] = {}
            for nome, obj, d in (('cab', 'cabeca', (0, 0, 0)), ('cos', 'tronco', (0, 28, 30)), ('pe', 'tornozelo_esq', (0, -4, -8)),
                                 ('pd', 'tornozelo_dir', (0, -4, -8)), ('mao', 'punho_dir', (0, 0, -5))):
                p = world_to_camera_view(sc, sc.camera, J[obj].matrix_world @ Vector(d))
                v[nome] = [round(p.x * F.FW - F.OX, 1), round((1 - p.y) * F.FH - F.OY, 1)]
    return out


def posiciona(J, q, ang):
    raiz = J['raiz']
    if q == 'caido':
        raiz.rotation_euler, raiz.location = (r(-90), 0, 0), (0, 0, 24)
    elif q.startswith('rola'):
        from mathutils import Euler
        a, c = r((int(q[4:]) - 1) * 90 + 20), 30
        perto = Vector((0, c * math.sin(a), c - c * math.cos(a)))
        perto.rotate(Euler((0, 0, r(ang))))
        raiz.rotation_euler, raiz.location = (a, 0, r(ang)), tuple(perto)
    else:
        raiz.rotation_euler, raiz.location = (0, 0, r(ang)), (0, 0, 0)
    bpy.context.scene.frame_set(F.QUADROS.index(q) + 1)


def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    F.MATS.clear()
    F.DOBRA = None


D = 2          # pixels por unidade: 2 = o dobro da resolução do andarilho (o corpo tem o mesmo tamanho no mundo)
TONS7 = ((0.40, 1.22, 0.075), (0.56, 1.16, 0.055), (0.76, 1.08, 0.028), (1, 1, 0), (1.12, 0.92, -0.018), (1.24, 0.82, -0.034), (1.40, 0.66, -0.05))
LIMIARES7 = (0.30, 0.48, 0.72, 1.02, 1.24, 1.52)


def adensa(quadro):
    F.enquadra(*quadro)
    F.FW, F.FH, F.OX, F.OY = [v * D for v in quadro]
    rd = bpy.context.scene.render
    rd.resolution_x, rd.resolution_y = F.FW * F.SS, F.FH * F.SS


def funde(malhas, chave=lambda o: None):
    """Junta as peças que se mexem juntas (mesmo osso, mesma camada, mesma cor): com menos objetos na cena, cada quadro
    sai bem mais depressa e o desenho é o mesmo."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    # quem tem movimento próprio ou carrega outra peça fica como está
    soltas = [o for o in malhas if o.animation_data or o.children]
    malhas = [o for o in malhas if o not in soltas]
    lotes = {}
    for o in malhas:
        lotes.setdefault((o.parent.name, o.data.materials[0].name, chave(o)), []).append(o)
    novas = []
    for i, ((pai, mat, _), objs) in enumerate(lotes.items()):
        bm = bmesh.new()
        for o in objs:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
            me.transform(o.matrix_parent_inverse @ o.matrix_basis)
            if o.matrix_basis.determinant() < 0:
                me.flip_normals()
            bm.from_mesh(me)
            bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new('lote%d' % i)
        bm.to_mesh(me)
        bm.free()
        n = bpy.data.objects.new(objs[0].name.split('.')[0] + '_l', me)
        me.materials.clear()
        me.materials.append(bpy.data.materials[mat])
        n['g'], n['cobre'] = objs[0].get('g', ''), ','.join((chave(objs[0]) or ('', ()))[1] or ())
        n.parent = bpy.data.objects[pai]
        bpy.context.scene.collection.objects.link(n)
        novas.append(n)
    for o in malhas:
        bpy.data.objects.remove(o)
    print('peças:', len(malhas), '->', len(novas), flush=True)
    return novas + soltas


def guarda(pecas, saida, colunas):
    larg, x, y, alto, pos = 4096 if len(pecas) > 40 else 2048, 0, 0, 0, {}
    for k, (fx, fy, im) in sorted(pecas.items(), key=lambda t: -t[1][2].shape[0]):
        h, w = im.shape[:2]
        if x + w > larg:
            x, y, alto = 0, y + alto + 1, 0
        pos[k] = [x, y, w, h, fx, fy]
        x, alto = x + w + 1, max(alto, h)
    atlas = np.zeros((y + alto, larg, 4), np.uint8)
    for k, (ax, ay, w, h, _, _) in pos.items():
        atlas[ay:ay + h, ax:ax + w] = pecas[k][2]
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    Image.fromarray(atlas).save(saida + '.png', optimize=True)
    info = {'quadros': pos, 'colunas': colunas, 'linhas': [d[0] for d in F.DIRS], 'pes': [F.OX, F.OY], 'dens': D}
    with open(saida + '.json', 'w') as f:
        json.dump(info, f, separators=(',', ':'))
    print('salvo:', saida, atlas.shape, flush=True)


def main():
    global D
    nome = sys.argv[1]
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    faz, jeito, quadro, cols = GENTE[nome]
    cols = cols or F.QUADROS
    previa = op('previa')
    pede = op('colunas').split(',') if op('colunas') else (['parado', 'passo3'] if previa else cols)
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    D = int(op('dens', D))
    F.AMOSTRAS[0], F.SS = int(op('amostras', 16)), int(op('ss', 2))
    # a mão do andarilho em cada quadro (as armas do jogo foram desenhadas para ela)
    limpa()
    J0 = F.montar()
    F.animar(J0)
    F.cena()
    F.enquadra(*quadro)
    ref = medidas(J0, posiciona, cols)
    comprimentos = (F.COXA, F.CANELA)
    limpa()
    F.TONS, F.LIMIARES = TONS7, LIMIARES7
    F.COR.clear()
    F.COR.update(CORES[nome])
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.MANCHAS.update(MANCHAS_DE.get(nome, {}))
    J = {}
    faz(J)
    pose0 = F.pose

    def pose(J, q):
        for n in ('avental', 'saia', 'manto'):
            if n in J:
                J[n].rotation_euler, J[n].scale = (0, 0, 0), (1, 1, 1)
        J['cabeca'].rotation_euler = (0, 0, 0)
        pose0(J, q)
        jeito(J, q)
    F.pose = pose
    F.animar(J)
    F.cena()
    F.enquadra(*quadro)
    anc = medidas(J, posiciona, cols)     # em unidades do mundo, não em pixels do desenho
    adensa(quadro)
    for d in anc:
        for q in cols:
            m, m0 = anc[d][q]['mao'], ref[d][q]['mao']
            anc[d][q]['mao'] = [round(m[0] - m0[0]), round(m[1] - m0[1])]
    funde([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials and not o.hide_render])
    tmp = tempfile.mkdtemp(prefix='rahal_gente_')
    pecas = {}
    for dnome, ang in dirs:
        li = [d[0] for d in F.DIRS].index(dnome)
        for q in pede:
            if q == 'caido' and li:
                continue      # deitado só tem um desenho
            posiciona(J, q, ang)
            b = os.path.join(tmp, '%s_%s' % (dnome, q))
            F.recorte([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and not o.hide_render])
            for qual in ('luz', 'cor', 'prof'):
                F.render('%s_%s.png' % (b, qual), qual)
            im = F.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
            for qual in ('luz', 'cor', 'prof'):
                os.remove('%s_%s.png' % (b, qual))
            ys, xs = np.nonzero(im[..., 3])
            x0, y0 = int(xs.min()), int(ys.min())
            pecas['%d,%d' % (li, cols.index(q))] = (x0, y0, im[y0:ys.max() + 1, x0:xs.max() + 1])
        print('pronto:', nome, dnome, flush=True)
    # cada quadro recortado, arrumado em prateleiras: 'quadros'[linha,coluna] = [x, y, largura, altura, dx, dy]
    larg, x, y, alto, pos = 4096, 0, 0, 0, {}
    for k, (fx, fy, im) in sorted(pecas.items(), key=lambda t: -t[1][2].shape[0]):
        h, w = im.shape[:2]
        if x + w > larg:
            x, y, alto = 0, y + alto + 1, 0
        pos[k] = [x, y, w, h, fx, fy]
        x, alto = x + w + 1, max(alto, h)
    atlas = np.zeros((y + alto, larg, 4), np.uint8)
    for k, (ax, ay, w, h, _, _) in pos.items():
        atlas[ay:ay + h, ax:ax + w] = pecas[k][2]
    saida = previa or os.path.join(SAIDA, nome)
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    Image.fromarray(atlas).save(saida + '.png', optimize=True)
    with open(saida + '.json', 'w') as f:
        json.dump({'quadro': [F.FW, F.FH], 'pes': [F.OX, F.OY], 'dens': D, 'colunas': cols, 'linhas': [d[0] for d in F.DIRS], 'quadros': pos, 'ancoras': anc}, f)
    print('salvo:', saida, atlas.shape)
    if previa:
        return
    from repartir import reparte
    reparte(saida)       # quem luta: um pedaço por tipo de movimento


if __name__ == '__main__':
    main()
