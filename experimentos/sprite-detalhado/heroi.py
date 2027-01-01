"""Rahal: os três protagonistas (Humano, Escamado e Casco) com o dobro dos pixels, em camadas.

O corpo sem roupa é a camada 'base'; cada peça que se veste é uma camada à parte, e 'topo' é o que um chapéu esconde
(mechas altas, crista, antena). O esqueleto e as poses são os do fazer_sprite.py, então as armas encaixam na mão.

    python3 experimentos/sprite-detalhado/heroi.py andarilho                     # tudo, em mvp-deserto/arte/heroi/
    python3 experimentos/sprite-detalhado/heroi.py andarilho --camadas=base,calca
    python3 experimentos/sprite-detalhado/heroi.py andarilho --junta=base,topo,calca,botas --previa=/tmp/x   # vestido, para olhar
"""
import json
import math
import os
import random
import sys
import tempfile

import bpy  # noqa: F401  (antes do bmesh)
import numpy as np
from mathutils import Vector
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import BASE, LADOS, F, anel, bola, caixa, em_volta, fio, franja, junta, mao, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402
from gente2 import cone, lagarto  # noqa: E402
from gente4 import CAB  # noqa: E402
import roupas2  # noqa: E402
import roupas3  # noqa: E402

SAIDA = os.path.join(F.AQUI, '..', 'mvp-deserto', 'arte', 'heroi')
CAMADAS = ['base', 'topo', 'trapo', 'calca', 'grevas', 'botas', 'botasAltas', 'sandalia', 'camisa', 'colete', 'jaqueta', 'placas', 'tunica', 'sobretudo', 'mochila',
           'marca_rosto', 'marca_tronco', 'marca_braco', 'marca_perna_e', 'marca_perna_d', *roupas2.NOVAS, *roupas3.NOVAS]      # v61: o que cada queda deixa no corpo


def G(cam):
    F.GRUPO[0] = None if cam == 'base' else cam


# ---------- os corpos ----------
def corpo_humano(J, joca=False):
    pel, tr, cab = junta(J, {})
    # tronco: costelas, peito, barriga marcada, clavículas e as costas
    caixa('quadril_nu', (22.5, 13.5, 14), (0, 0, 2), 'pele', pel, 5)
    caixa('torso', (25, 14.5, 25), (0, 0, 32.5), 'pele', tr, 7)
    caixa('cintura', (21.5, 12.8, 26), (0, 0.2, 17), 'pele', tr, 6)
    bola('trapezio', 9.5, (0, 1.4, 44.5), 'pele', tr, esc=(1.25, 0.6, 0.55))
    for s in (-1, 1):
        bola('peito_%d' % s, 6.6, (5.9 * s, -4.9, 36.4), 'pele', tr, esc=(1.2, 0.55, 0.82))
        caixa('peito_l%d' % s, (8.6, 0.9, 0.9), (6.0 * s, -7.7, 31.2), 'pele_funda', tr, 0.4, rot=(0, r(-7 * s), r(10 * s)))
        fio('clavic_%d' % s, [(2 * s, -6.6, 44.4), (7 * s, -7.0, 45.4), (12.4 * s, -4, 44.8)], 0.75, 'pele_clara', tr)
        for k in range(3):
            bola('gomo_%d%d' % (s, k), 3.0, (3.0 * s, -5.6, 26.4 - k * 5.4), 'pele', tr, esc=(1.0, 0.42, 0.86))
        bola('grande_d%d' % s, 7.6, (8.6 * s, 2.6, 31), 'pele', tr, esc=(0.7, 0.62, 1.5))
        bola('omoplata_%d' % s, 5.4, (6.4 * s, 6.0, 38), 'pele', tr, esc=(1.0, 0.36, 1.1))
        caixa('mamilo_%d' % s, (1.5, 0.7, 1.3), (6.8 * s, -8.3, 34.6), 'pele_funda', tr, 0.3)
    caixa('esterno', (0.9, 0.7, 9), (0, -7.4, 36), 'pele_funda', tr, 0.3)
    caixa('linha_b', (0.8, 0.6, 15), (0, -6.6, 21), 'pele_funda', tr, 0.3)
    caixa('umbigo', (1.3, 0.8, 1.9), (0, -6.7, 13.6), 'pele_funda', tr, 0.4)
    caixa('espinha', (1.0, 0.8, 30), (0, 7.4, 27), 'pele_funda', tr, 0.4)
    for k, (x, z, a, w) in enumerate(() if joca else ((-4, 34, 24, 11), (3, 27, 30, 13), (-2, 21, 18, 9))):      # as marcas do chicote da mina
        caixa('marca%d' % k, (w, 0.9, 1.1), (x, 8.0 - (0.5 if z < 25 else 0), z), 'pele_clara', tr, 0.4, rot=(0, r(a), 0))
    tubo('pescoco', 5.0, 5.8, 11, (0, 0.5, 54), 'pele', tr)
    for s in (-1, 1):
        fio('tendao_%d' % s, [(4.6 * s, -1.0, 53), (2.2 * s, -4.6, 46)], 0.8, 'pele', tr)
    fio('cordao', [(-5, -4, 47.5), (-3.2, -7.6, 42), (0, -8.8, 38.6), (3.2, -7.6, 42), (5, -4, 47.5)], 0.45, 'couro_escuro', tr)
    cone('dente', 1.3, 0.2, 5, 'osso', tr, (0, -9.4, 36.4), (r(180), 0, 0), 8, True)
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('delt_' + lado, 6.3, (-1.0 * s, 0, -2.0), 'pele', om, esc=(0.98, 1.0, 1.15))
        tubo('braco_' + lado, 4.9, 4.2, 25, (0, 0, -1), 'pele', om)
        bola('biceps_' + lado, 4.7, (0, -1.2, -13), 'pele', om, esc=(0.95, 0.95, 1.5))
        bola('triceps_' + lado, 4.4, (0, 1.6, -11), 'pele', om, esc=(0.95, 0.9, 1.6))
        bola('cot_' + lado, 4.2, (0, 0.5, 0), 'pele', co)
        tubo('ante_' + lado, 4.5, 3.0, 21, (0, 0, 0), 'pele', co)
        bola('ante_m_' + lado, 4.6, (0.4 * s, -0.4, -5.6), 'pele', co, esc=(1.0, 0.95, 1.5))
        mao(lado, s, pu, 1.0)
        cx, jo, to = J['coxa_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        tubo('coxa_' + lado, 7.4, 5.4, F.COXA + 1, (0, 0, 1), 'pele', cx)
        bola('quadriceps_' + lado, 6.9, (0.4 * s, -1.2, -13), 'pele', cx, esc=(0.96, 0.92, 1.9))
        bola('rotula_' + lado, 5.2, (0, -0.8, 0), 'pele', jo)
        caixa('rotula_l_' + lado, (4.4, 0.8, 0.8), (0, -5.6, -2.8), 'pele_funda', jo, 0.3)
        tubo('canela_' + lado, 5.0, 3.4, F.CANELA, (0, 0, 0), 'pele', jo)
        bola('panturrilha_' + lado, 5.1, (0.3 * s, 1.5, -9.4), 'pele', jo, esc=(0.98, 0.95, 1.8))
        caixa('pe_' + lado, (8.4, 14, 5.4), (0, -3.4, -6.3), 'pele', to, 2.4)
        bola('peito_pe_' + lado, 4.0, (0, -1.4, -3.6), 'pele', to, esc=(0.9, 1.4, 0.8))
        bola('calcanhar_' + lado, 3.7, (0, 2.6, -6.4), 'pele', to, esc=(1.05, 1, 0.8))
        for sx in (-1, 1):
            bola('malha_%s%d' % (lado, sx), 1.5, (3.7 * sx, 0.6, -1.4), 'pele', to)
        for i, (dx, q) in enumerate(((-2.9, 1.6), (-0.9, 1.3), (0.9, 1.2), (2.5, 1.1), (3.9, 1.0))):
            y = -11.2 + abs(i - 1) * 0.6
            bola('dedo_pe_%s%d' % (lado, i), q, (-dx * s, y, -7.6), 'pele', to, esc=(1, 1.4, 0.95))
            caixa('unha_pe_%s%d' % (lado, i), (q * 1.1, 0.8, 0.7), (-dx * s, y - q * 1.15, -7.0), 'pele_clara', to, 0.2)
    if joca:
        return cabeca_joca(J, pel, tr, cab)
    for k in range(4):                                          # a faixa na mão direita e o que sobrou da algema na esquerda
        anel('faixa_m%d' % k, 3.7 - k * 0.1, 0.95, (0, 0, -14 - k * 1.9), 'bandagem', J['cotovelo_dir'], rot=(r(9 * (-1) ** k), 0, 0))
    caixa('faixa_p', (4.6, 7.4, 3.0), (0, -0.4, -2.2), 'bandagem', J['punho_dir'], 1.2)
    tubo('algema', 4.3, 4.3, 3.6, (0, 0, -15.6), 'metal', J['cotovelo_esq'], lados=18)
    for z in (-15.9, -18.9):
        anel('algema_b%d' % z, 4.3, 0.55, (0, 0, z), 'metal', J['cotovelo_esq'])
    caixa('algema_t', (2.2, 1.6, 3.0), (0, -4.6, -17.4), 'metal', J['cotovelo_esq'], 0.4)
    anel('algema_e', 1.5, 0.5, (0, -5.8, -19.4), 'metal', J['cotovelo_esq'], rot=(0, r(90), 0))
    # rosto: jovem marcado, barba por fazer, cicatriz que corta a sobrancelha
    rosto(cab, sobr=1.35, sobr_ang=3, boca='seria', nariz=1.05, queixo=(1.13, 1.02, 0.9))
    fio('cicatriz', [(7.2, -10.7, 8.2), (6.2, -11.9, 4.4), (6.8, -11.4, -2.6)], 0.5, 'pele_clara', cab)
    caixa('cic_corte', (1.2, 1.6, 2.2), (6.1, -12.0, 4.8), 'pele', cab, 0.2, rot=(0, r(12), 0))
    for s in (-1, 1):
        bola('maca_%d' % s, 3.4, (7.0 * s, -8.2, -3.4), 'pele', cab, esc=(1, 0.7, 0.7))
        caixa('sob_nariz%d' % s, (2.4, 0.8, 0.9), (1.7 * s, -12.5, -6.2), 'barba', cab, 0.3, rot=(0, r(10 * s), 0))
    rnd = random.Random(8)
    for k in range(44):
        a = rnd.uniform(-88, 88)
        z = rnd.uniform(-14.4, -8.4) + abs(a) * 0.055
        raio = 10.6 + 1.0 * math.cos(r(a)) - max(0, -11.8 - z) * 0.8
        x, y = em_volta(raio, a)
        bola('barba%d' % k, 0.75, (x * (0.96 if abs(a) < 60 else 1.02), y - 1.4, z), 'barba', cab, esc=(1.1, 0.6, 1), seg=6)
    # cabelo castanho e revolto: a calota fica no corpo, as mechas altas em 'topo' (o chapéu esconde)
    mechas(cab, CAB, 14, raio=13.4, comp=1.0, solto=0.12, voltas=(16, 4, -10))
    for k in range(9):                                          # o cabelo que cai na nuca
        a = 180 + (k - 4) * 21
        x, y = em_volta(13.0, a)
        fio('nuca%d' % k, [(x, y + 0.6, 1), (x * 1.04, y * 1.02 + 0.8, -6), (x * 0.94 + rnd.uniform(-1, 1), y * 0.98 + 1.4, -11.4 - (k % 3) * 1.6)], 1.7, CAB[k % 3], cab)
    for s in (-1, 1):
        caixa('costeleta_%d' % s, (1.7, 3.8, 8.4), (12.3 * s, -2.0, -0.6), 'cabelo', cab, 0.6)
    G('topo')
    mechas(cab, CAB, 5, raio=13.5, comp=1.2, solto=0.14, voltas=(74, 60, 46, 31), fluxo=(0.35, 0.6, -0.8))
    franja(cab, CAB, 12, n=13, baixo=8.4, lado=4.5)
    for k in range(6):
        a, b = rnd.uniform(-40, 40), rnd.uniform(-30, 20)
        d = N.Vector((math.sin(r(a)), math.sin(r(b)), 1.1)).normalized()
        o = cone('tufo%d' % k, 2.0, 0.2, 7.5, CAB[k % 3], cab, tuple(d * 15.2), (0, 0, 0), 8, True)
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = (d + N.Vector((0.5, 0.25, 0))).to_track_quat('Z', 'Y')
    G('base')
    return pel, tr, cab


def cabeca_joca(J, pel, tr, cab):
    """O Joca em camadas: o corpo é o do Humano (as roupas dele servem); a cara, o cabelo espetado e o trapo no punho são os dele."""
    for k in range(3):
        anel('atadura%d' % k, 3.9, 1.0, (0, 0, -13.5 - k * 2.2), 'pano_claro', J['cotovelo_esq'], rot=(r(8 * (k - 1)), 0, 0))
    rosto(cab, sobr=1.3, sobr_ang=12, boca='sorriso', nariz=1.1, queixo=(1.08, 1.0, 0.86))
    caixa('risco', (3.4, 0.9, 1.0), (-7.8, -10.2, -3.6), 'pele_clara', cab, 0.2, rot=(0, r(26), r(-34)))
    for s in (-1, 1):
        caixa('costeleta_%d' % s, (1.8, 4, 8), (12.3 * s, -1.8, 0.4), 'cabelo', cab, 0.6)
    mechas(cab, CAB, 21, raio=13.4, comp=1.0, solto=0.2, voltas=(16, 4, -10))
    G('topo')
    mechas(cab, CAB, 22, raio=13.5, comp=1.25, solto=0.75, voltas=(74, 60, 46, 31))
    franja(cab, CAB, 9, baixo=6.2, lado=-3)
    G('base')
    return pel, tr, cab


def corpo_escamado(J, sarko=False):
    pel, tr, cab = junta(J, dict(cab_z=73, cab_y=-3))
    caixa('quadril_nu', (22.5, 14, 14), (0, 0, 2), 'pele', pel, 5)
    caixa('torso', (25.5, 15, 24), (0, 0, 32.5), 'pele', tr, 7)
    caixa('cintura', (21, 13, 27), (0, 0.2, 17), 'pele', tr, 6)
    for k in range(7):                                          # as placas claras do ventre, do peito ao quadril
        w = 12.5 - abs(k - 4.6) * 0.9
        caixa('ventre%d' % k, (w, 2.6, 4.6), (0, -7.0 + (0.6 if 0 < k < 4 else 0), 9.4 + k * 5.2), 'ventre', tr, 1.2, rot=(r(-6), 0, 0))
    caixa('ventre_q', (10, 2.4, 8), (0, -6.6, 3), 'ventre', pel, 1.4)
    for s in (-1, 1):
        bola('peito_%d' % s, 6.4, (7.4 * s, -4.6, 36.6), 'pele', tr, esc=(0.95, 0.6, 0.85))
        bola('grande_d%d' % s, 7.6, (8.8 * s, 2.6, 31), 'pele', tr, esc=(0.7, 0.62, 1.5))
        for k in range(4):                                      # fileira de escamas grossas nas costas
            bola('esc_c%d%d' % (s, k), 3.0 - k * 0.25, (4.6 * s, 7.0, 40 - k * 8), 'escamas', tr, esc=(0.85, 0.45, 1.2), seg=12)
    for k in range(5):
        cone('dorso%d' % k, 2.5 - k * 0.2, 0.2, 6.4 - k * 0.6, 'crista' if k % 2 else 'crista_clara', tr, (0, 9.2, 42 - k * 8), (r(-62), 0, 0), 4)
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('delt_' + lado, 6.3, (-1.0 * s, 0, -2.0), 'pele', om, esc=(0.98, 1.0, 1.15))
        tubo('braco_' + lado, 4.9, 4.2, 25, (0, 0, -1), 'pele', om)
        bola('biceps_' + lado, 4.6, (0, -1.0, -13), 'pele', om, esc=(0.95, 0.95, 1.5))
        for k in range(4):
            bola('esc_o_%s%d' % (lado, k), 3.9 - k * 0.5, (3.2 * s, 0.2, 0.6 - k * 4.2), 'escamas', om, esc=(0.6, 1.0, 0.7), seg=12)
        bola('cot_' + lado, 4.2, (0, 0.5, 0), 'pele', co)
        cone('esporao_' + lado, 2.0, 0.2, 7, 'garra', co, (0, 4.6, 0), (r(-70), 0, 0), 7, True)
        tubo('ante_' + lado, 4.6, 3.1, 21, (0, 0, 0), 'pele', co)
        for k in range(3):
            bola('esc_a_%s%d' % (lado, k), 2.6 - k * 0.2, (2.8 * s, 1.0, -5 - k * 4.4), 'escamas', co, esc=(0.6, 1.0, 0.8), seg=12)
        mao(lado, s, pu, 1.0, garras='garra')
        cx, jo, to = J['coxa_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        tubo('coxa_' + lado, 7.7, 5.6, F.COXA + 1, (0, 0, 1), 'pele', cx)
        bola('quadriceps_' + lado, 7.0, (0.4 * s, -0.8, -13), 'pele', cx, esc=(0.96, 0.95, 1.9))
        for k in range(4):
            bola('esc_x_%s%d' % (lado, k), 3.4 - k * 0.2, (6.0 * s - k * 0.5 * s, 0.4, -6 - k * 6.4), 'escamas', cx, esc=(0.5, 1.1, 0.9), seg=12)
        bola('rotula_' + lado, 5.4, (0, -0.8, 0), 'escamas', jo, esc=(0.95, 1, 0.95))
        tubo('canela_' + lado, 5.0, 3.6, F.CANELA, (0, 0, 0), 'pele', jo)
        bola('panturrilha_' + lado, 5.1, (0, 1.6, -9.4), 'pele', jo, esc=(0.98, 0.95, 1.8))
        for k in range(4):
            bola('esc_k_%s%d' % (lado, k), 2.8, (0, -3.4, -9 - k * 5.4), 'escamas', jo, esc=(1.1, 0.5, 0.75), seg=12)
        caixa('pe_' + lado, (8.6, 12.4, 6), (0, -2.8, -6), 'pele', to, 2.6)
        for q, dx in enumerate((-3.3, 0, 3.3)):
            bola('dedao_%s%d' % (lado, q), 2.4, (dx, -10.2 - (q == 1) * 1.2, -7.0), 'pele', to, esc=(0.92, 1.8, 0.8))
            bola('unha_%s%d' % (lado, q), 1.2, (dx, -14.6 - (q == 1) * 1.4, -7.5), 'garra', to, esc=(0.9, 1.7, 0.8))
        cone('esporao_p_' + lado, 1.6, 0.2, 5, 'garra', to, (0, 5.4, -4.6), (r(-100), 0, 0), 7, True)
    lagarto(J, tr, cab, foc=0.86, crista=None, grosso=0.96)
    if sarko:
        return cabeca_sarko(J, pel, tr, cab)
    for s in (-1, 1):                                           # escamas do rosto e a barbatana da mandíbula
        for k in range(4):
            cone('barb_%d%d' % (s, k), 2.6, 0.2, 10 - k * 1.4, 'crista' if k % 2 else 'crista_clara', cab, (11.6 * s, 3.4 + k * 1.2, -1 - k * 3.0), (r(-66), r((38 + k * 16) * s), 0), 4).scale = (1, 0.42, 1)
        for k in range(3):
            bola('esc_t%d%d' % (s, k), 2.0, (3.4 * s, -4.6 + k * 4.6, 12.2 + (0.6 if k else 0)), 'escamas', cab, esc=(1, 1.2, 0.5), seg=10)
    fio('cic', [(-10.2, -11.0, 9.6), (-11.8, -10.6, 3.0), (-9.8, -12.6, -3.4)], 0.55, 'ventre', cab)       # cicatriz no olho
    tubo('algema', 4.5, 4.4, 3.6, (0, 0, -15.6), 'metal', J['cotovelo_esq'], lados=18)
    anel('algema_e', 1.5, 0.5, (0, -5.8, -19.4), 'metal', J['cotovelo_esq'], rot=(0, r(90), 0))
    for k in range(3):
        anel('faixa_m%d' % k, 3.8, 0.95, (0, 0, -14 - k * 1.9), 'bandagem', J['cotovelo_dir'], rot=(r(9 * (-1) ** k), 0, 0))
    G('topo')
    for k in range(9):                                          # a crista: alta na testa, com um espinho partido
        a = r(-26 + k * 18)
        h = (12.5 - abs(k - 3) * 1.0) * (0.45 if k == 4 else 1)
        cone('cr%d' % k, 2.5, 1.1 if k == 4 else 0.2, h, 'crista' if k % 2 else 'crista_clara', cab, (0, 2 + math.sin(a) * 15.0, 1 + math.cos(a) * 14.6), (-a - r(24), 0, 0), 5)
        if 0 < k < 7:
            for s in (-1, 1):
                cone('crl%d%d' % (k, s), 1.6, 0.2, 6.0, 'crista', cab, (4.4 * s, 2 + math.sin(a) * 13.4, 1 + math.cos(a) * 12.8), (-a - r(24), r(20 * s), 0), 4)
    G('base')
    return pel, tr, cab


def cabeca_sarko(J, pel, tr, cab):
    """O Sarko, preso no acampamento: o corpo é o do Escamado (as roupas dele servem). São dele os chifres virados para trás (o esquerdo
    quebrado), as placas do queixo, o olho cego cortado, a argola que ficou no pescoço e a corda roída nos punhos."""
    for s in (-1, 1):
        for k in range(3):                                      # placas pontudas na mandíbula, no lugar da barbatana
            cone('placa_q%d%d' % (s, k), 2.7 - k * 0.3, 0.3, 6.6 - k, 'garra' if k == 1 else 'escamas', cab, (11.2 * s, -3.4 + k * 4.4, -5.4 - k * 0.6), (r(-28 - k * 22), r(118 * s), 0), 5)
        for k in range(4):
            bola('esc_t%d%d' % (s, k), 2.3 - k * 0.15, (4.4 * s, -6.6 + k * 4.4, 11.6 + min(k, 2) * 0.9), 'escamas', cab, esc=(1.15, 1.2, 0.5), seg=10)
        caixa('sobr_s%d' % s, (6.4, 3.0, 2.2), (8.4 * s, -9.0, 8.6), 'escamas', cab, 0.8, rot=(r(-8), r(16 * s), r(10 * s)))
    fio('cic', [(10.6, -10.6, 11.0), (12.0, -10.4, 4.6), (10.8, -12.0, -2.4), (7.6, -13.4, -6.4)], 0.75, 'ventre', cab)
    bola('olho_cego', 4.3, (8.2, -9.9, 4.7), 'cego', cab, esc=(0.93, 1.0, 0.92), seg=20)
    for k in range(3):                                          # a argola do pescoço, com um elo pendurado
        anel('pesco_c%d' % k, 7.2, 0.9, (0, 0.6, 55 - k * 1.5), 'metal', tr)
    anel('pesco_e', 1.9, 0.6, (0, -8.0, 51), 'metal', tr, rot=(r(90), 0, 0))
    for lado, _ in LADOS:
        for k in range(3):
            anel('faixa_s%s%d' % (lado, k), 3.7, 0.85, (0, 0, -14.4 - k * 1.7), 'corda', J['cotovelo_' + lado], rot=(r(10 * (-1) ** k), 0, 0))
        fio('faixa_p_' + lado, [(0, 3.6, -16), (1.0, 5.6, -19), (0.4, 5.4, -23)], 0.7, 'corda', J['cotovelo_' + lado])
    G('topo')
    for s in (-1, 1):
        inteiro = s < 0
        pts = [(7.0 * s, -1.0, 11.6), (9.4 * s, 4.4, 17.6), (10.6 * s, 11.4, 19.6), (10.0 * s, 18.4, 17.0), (8.2 * s, 23.4, 12.4)]
        for k in range(4 if inteiro else 2):                    # chifre em gomos, cada vez mais fino
            a, b = N.Vector(pts[k]), N.Vector(pts[k + 1])
            r0, r1 = 3.6 - k * 0.8, 3.6 - (k + 1) * 0.8 if k < 3 else 0.3
            o = cone('chifre%d%d' % (s, k), r0, r1, (b - a).length + 1.0, 'chifre' if k % 2 == 0 else 'chifre_claro', cab, tuple((a + b) / 2), (0, 0, 0), 10, True)
            o.rotation_mode = 'QUATERNION'
            o.rotation_quaternion = (b - a).to_track_quat('Z', 'Y')
            anel('gomo%d%d' % (s, k), r0, 0.6, tuple(a), 'chifre', cab).rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
        if not inteiro:
            for k, (dx, dy, dz) in enumerate(((0, 0, 0), (1.0, 0.6, -0.6), (-0.8, 0.4, 0.5))):
                cone('lasca%d' % k, 1.0, 0.2, 3.0, 'chifre_claro', cab, (10.6 * s + dx, 11.4 + dy, 19.6 + dz), (r(-80), r(12 * k), 0), 5)
    for k in range(4):                                          # nuca: uma crista baixa, de placas largas
        a = r(40 + k * 22)
        cone('nuca%d' % k, 3.4 - k * 0.4, 0.3, 6.2 - k * 0.7, 'crista' if k % 2 else 'crista_clara', cab, (0, 2 + math.sin(a) * 14.4, 1 + math.cos(a) * 14.0), (-a - r(30), 0, 0), 4)
    G('base')
    return pel, tr, cab


def corpo_casco(J):
    pel, tr, cab = junta(J, {})
    # tronco: chassi, peitoral de latão com o relógio de pressão, costelas à mostra e a espinha de canos
    caixa('quadril_nu', (22, 14, 12), (0, 0, 3), 'pele', pel, 3)
    caixa('quadril_c', (13, 2.4, 9), (0, -7.2, 2), 'chapa', pel, 1.2)
    caixa('torso', (25, 14, 24), (0, 0, 33), 'pele', tr, 4)
    tubo('cintura', 9.0, 8.4, 16, (0, 0, 22), 'junta_escura', tr, lados=22)
    for k in range(4):
        anel('fole%d' % k, 9.0, 1.3, (0, 0, 8.6 + k * 3.8), 'pele', tr, esc=(1.12, 0.82, 1))
    for s in (-1, 1):
        caixa('peitoral_%d' % s, (11.4, 3.2, 17), (6.1 * s, -7.4, 35), 'chapa', tr, 2.2, rot=(0, 0, r(9 * s)))
        for z in (28.6, 41.6):
            bola('reb_p%d%d' % (s, z), 1.0, (10.2 * s, -8.2, z), 'metal', tr, seg=8)
        for k in range(3):
            caixa('grelha_%d%d' % (s, k), (4.8, 1.2, 1.0), (8.4 * s, -9.0, 33 - k * 2.2), 'junta_escura', tr, 0.2, rot=(0, 0, r(9 * s)))
        caixa('costas_%d' % s, (9.6, 2.6, 20), (6 * s, 7.4, 33), 'chapa', tr, 2.0)
        fio('cano_%d' % s, [(3.4 * s, 8.8, 44), (4.6 * s, 11, 36), (3.6 * s, 9.6, 22), (3 * s, 8, 10)], 1.1, 'cobre', tr)
    tubo('relogio', 4.6, 4.6, 2.6, (0, -8.4, 37.6), 'metal', tr, rot=(r(90), 0, 0), lados=24)
    tubo('relogio_v', 3.6, 3.6, 0.6, (0, -10.8, 37.6), 'mostrador', tr, rot=(r(90), 0, 0), lados=22)
    caixa('ponteiro', (0.8, 0.7, 3.4), (0.7, -11.6, 38.4), 'olho', tr, 0.1, rot=(0, r(34), 0))
    caixa('luz_p', (4.4, 1.0, 1.4), (0, -9.4, 30.4), 'olho_casco', tr, 0.4)
    for k in range(3):
        tubo('pesc_a%d' % k, 5.8 - (k % 2) * 0.9, 5.8 - (k % 2) * 0.9, 3.2, (0, 0.5, 57 - k * 3.4), 'chapa' if k % 2 == 0 else 'junta_escura', tr, lados=20)
    for s in (-1, 1):
        fio('mang_%d' % s, [(4.8 * s, 3, 57), (8.4 * s, 4.4, 51), (7 * s, 3, 45)], 1.0, 'junta_escura', tr)
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('delt_' + lado, 6.6, (0, 0, -1), 'chapa', om, esc=(1.02, 1.05, 0.95))
        anel('delt_a_' + lado, 6.4, 0.8, (0, 0, -3.4), 'pele', om)
        bola('delt_p_' + lado, 1.9, (6.0 * s, 0, 0), 'metal', om, esc=(0.6, 1, 1))
        tubo('braco_' + lado, 3.5, 3.5, 24, (0, 0, -2), 'junta_escura', om, lados=14)
        tubo('braco_c_' + lado, 5.2, 4.7, 12, (0, 0, -7), 'pele', om, lados=18)
        tubo('pistao_' + lado, 1.1, 1.1, 22, (3.6 * s, 1.6, -4), 'metal', om, lados=8)
        tubo('cot_' + lado, 4.4, 4.4, 8.4, (-4.2, 0, 0), 'chapa', co, rot=(0, r(-90), 0), lados=16)
        bola('cot_p_' + lado, 1.5, (4.4 * s, 0, 0), 'metal', co)
        tubo('ante_' + lado, 5.2, 4.0, 16, (0, 0, -3.4), 'pele', co, lados=18)
        caixa('ante_ch_' + lado, (3.0, 7.0, 12), (3.4 * s, 0, -10.5), 'chapa', co, 1.2, rot=(0, r(4 * s), 0))
        for z in (-6, -15):
            bola('reb_a%s%d' % (lado, z), 0.8, (5.0 * s, 0, z), 'metal', co, seg=8)
        anel('punho_a_' + lado, 3.9, 1.0, (0, 0, -20), 'chapa', co)
        caixa('palma_' + lado, (4.0, 7.0, 6.6), (0, -0.4, -3.4), 'pele', pu, 1.0)
        for i in range(4):
            y = -2.6 + i * 1.75
            tubo('dedo_%s%d' % (lado, i), 1.0, 1.0, 3.2, (0, y, -6.4), 'chapa', pu, lados=8)
            tubo('dedo2_%s%d' % (lado, i), 0.95, 0.8, 3.2, (-0.5 * s, y, -9.2), 'pele', pu, lados=8, rot=(0, r(14 * s), 0))
        tubo('polegar_' + lado, 1.2, 0.9, 5.4, (-1.4 * s, -3.8, -2.4), 'chapa', pu, lados=8, rot=(r(24), 0, 0))
        cx, jo, to = J['coxa_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        bola('quadr_j_' + lado, 6.4, (0, 0, -1), 'junta_escura', cx)
        tubo('coxa_' + lado, 7.3, 5.6, F.COXA - 6, (0, 0, -2), 'pele', cx, lados=20)
        caixa('coxa_ch_' + lado, (8.4, 3.4, 18), (0, -5.0, -14), 'chapa', cx, 1.6, rot=(r(-3), 0, 0))
        for z in (-7, -21):
            bola('reb_c%s%d' % (lado, z), 0.95, (0, -7.0, z), 'metal', cx, seg=8)
        tubo('pist_c_' + lado, 1.3, 1.3, 26, (5.8 * s, 2.4, -8), 'metal', cx, lados=8)
        tubo('joelho_' + lado, 5.4, 5.4, 10, (-5, 0, 0), 'chapa', jo, rot=(0, r(-90), 0), lados=18)
        tubo('joelho_e_' + lado, 2.4, 2.4, 12, (-6, 0, 0), 'metal', jo, rot=(0, r(-90), 0), lados=10)
        tubo('canela_i_' + lado, 3.0, 3.0, F.CANELA, (0, 0, 0), 'junta_escura', jo, lados=12)
        tubo('canela_' + lado, 5.6, 4.6, F.CANELA - 12, (0, 0, -5.4), 'pele', jo, lados=20)
        caixa('canela_ch_' + lado, (7, 2.6, 18), (0, -4.4, -15), 'chapa', jo, 1.3, rot=(r(2), 0, 0))
        for sx in (-1, 1):
            tubo('mola_%s%d' % (lado, sx), 0.9, 0.9, 12, (3.6 * sx, 1.4, -22), 'metal', jo, lados=8)
        bola('torn_' + lado, 4.0, (0, 0, -0.6), 'junta_escura', to)
        caixa('pe_' + lado, (9.8, 13, 5), (0, -2.6, -6.4), 'pele', to, 1.6)
        caixa('pe_ch_' + lado, (8.2, 9, 2.8), (0, -4.0, -3.6), 'chapa', to, 1.0, rot=(r(14), 0, 0))
        for sx in (-1, 1):
            caixa('dedo_pe_%s%d' % (lado, sx), (4.6, 6, 4), (2.6 * sx, -11.2, -7.0), 'chapa', to, 1.2)
        caixa('calc_' + lado, (6, 4, 4.6), (0, 5.2, -6.6), 'chapa', to, 1.0)
    # cabeça: elmo arredondado de chapas, viseira funda com dois olhos acesos, bico de respiro
    bola('cranio', 12.6, (0, 0.8, 2.0), 'pele', cab, esc=(0.98, 1.0, 1.0), seg=32)
    caixa('queixo', (17, 16, 9), (0, -2.0, -8.2), 'pele', cab, 3.4)
    caixa('faixa_m', (4.0, 24, 2.4), (0, 1.2, 13.6), 'chapa', cab, 0.8)
    caixa('faixa_f', (4.2, 2.4, 9), (0, -11.0, 9.0), 'chapa', cab, 0.8, rot=(r(-24), 0, 0))
    an = tubo('testeira', 13.2, 13.2, 3.4, (0, 0.6, 7.8), 'chapa', cab, lados=32)
    an.rotation_euler = (r(3), 0, 0)
    caixa('visor', (18, 3.4, 6.2), (0, -10.6, 1.3), 'junta_escura', cab, 1.6)
    for s in (-1, 1):
        caixa('visor_l%d' % s, (4, 9, 6.0), (10.4 * s, -6.6, 1.6), 'junta_escura', cab, 1.4)
        tubo('olho_%d' % s, 3.1, 3.1, 1.8, (4.5 * s, -11.7, 1.7), 'olho_casco', cab, rot=(r(90), 0, 0), lados=18)
        bola('olho_c%d' % s, 1.5, (4.5 * s, -13.6, 1.9), 'olho_casco_claro', cab, seg=10)
        caixa('palpebra_%d' % s, (6.4, 2.2, 1.7), (4.8 * s, -12.7, 5.2), 'chapa', cab, 0.5, rot=(0, r(9 * s), r(8 * s)))
        tubo('disco_%d' % s, 4.6, 4.6, 3.2, (12.0 * s + (1.6 if s < 0 else -1.6), 0.6, 0.6), 'chapa', cab, rot=(0, r(90), 0), lados=20)
        tubo('disco2_%d' % s, 2.6, 2.6, 4.6, (12.0 * s + (2.3 if s < 0 else -2.3), 0.6, 0.6), 'metal', cab, rot=(0, r(90), 0), lados=6)
        for k in range(3):
            bola('reb_t%d%d' % (s, k), 0.95, em_volta(13.4, (18 + k * 30) * s) + (6.0,), 'metal', cab, seg=8)
        fio('mang_c%d' % s, [(9.5 * s, -6, -8), (12 * s, -1, -11), (8 * s, 5, -13)], 1.1, 'junta_escura', cab)
    caixa('grade', (11, 3.0, 6.4), (0, -10.4, -7.4), 'chapa', cab, 1.4)
    for i in range(4):
        caixa('grade_%d' % i, (1.2, 1.2, 4.4), (-3.6 + i * 2.4, -12.2, -7.4), 'junta_escura', cab, 0.2)
    caixa('risco', (1.2, 1.0, 8), (-8.6, -8.4, 10.4), 'junta_escura', cab, 0.2, rot=(r(-20), r(28), 0))      # rasgo antigo no elmo
    caixa('remendo', (7, 2, 6), (7.6, 6.4, 10.4), 'cobre', cab, 0.8, rot=(r(38), r(32), 0))
    G('topo')
    tubo('antena', 1.0, 0.7, 10, (8.0, 3.6, 20), 'metal', cab, rot=(r(-10), r(12), 0), lados=8)
    tubo('antena_b', 2.0, 2.4, 3, (7.0, 3.4, 12.6), 'chapa', cab, lados=12)
    bola('antena_p', 1.8, (8.0, 3.6, 21), 'olho_casco', cab)
    tubo('chamine', 1.9, 1.9, 7, (-6.4, 6.6, 18), 'cobre', cab, rot=(r(-22), 0, 0), lados=14)
    anel('chamine_b', 2.1, 0.7, (-6.4, 6.6, 18), 'chapa', cab, rot=(r(-22), 0, 0))
    G('base')
    return pel, tr, cab


# ---------- as roupas (as mesmas para as três raças, com a folga de cada uma) ----------
def costura(nome, a, b, n, mat, pai):
    pontos(nome, a, b, n, mat, pai, tam=(1.2, 0.8, 0.8))


def roupas(J, raca):
    pel, tr = J['pelve'], J['tronco']
    k = 1.06 if raca == 'casco' else 1.0
    lag = raca == 'escamado'
    # --- trapo de prisioneiro
    G('trapo')
    caixa('trapo', (24.4, 15.4, 13), (0, 0, 2.5), 'trapo', pel, 5, dobra=0.9)
    pano('trapo_f', 12.6, 15.0, 17, 'trapo', pel, (0, 0, 7), ach=0.68, pregas=7, fundo=1.0, rasgo=7, semente=4)
    pano('trapo_g', 12.9, 14.4, 9, 'trapo_claro', pel, (0, 0, 7.4), ach=0.68, pregas=5, fundo=0.8, rasgo=5, semente=7)
    fio('trapo_corda', [em_volta(13.4, g, 0.68) + (7.6 + math.sin(g) * 0.4,) for g in range(0, 400, 30)], 1.0, 'trapo_corda', pel)
    bola('trapo_no', 2.0, (3.4, -9.6, 7.4), 'trapo_corda', pel, esc=(1.2, 0.8, 1))
    for x, z in ((4.4, -4), (2.2, -1.6)):
        fio('trapo_p%d' % int(x), [(3.4, -9.8, 6.6), (x + 0.8, -10.6, 2), (x, -10.4, z)], 0.7, 'trapo_corda', pel)
    for lado, s in LADOS:
        pano('trapo_c_' + lado, 8.0 * k, 8.5 * k, 16, 'trapo', J['coxa_' + lado], (0, 0, 1), ach=1, pregas=6, fundo=0.6, rasgo=6, semente=9 + s)
    # --- calça: costura, bolsos com tampa, joelheira, bainha e cinto
    G('calca')
    caixa('quadril', (25.4 * k, 15.6 * k, 14.5), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
    c = tubo('cinto', 13.3 * k, 13.3 * k, 4.0, (0, 0, 10.4), 'couro', pel, lados=36)
    c.scale = (1, 0.67, 1)
    for g in (-62, -26, 26, 62, 118, 180, 242):
        x, y = em_volta(13.6 * k, g, 0.68)
        caixa('passa%d' % g, (1.7, 1.2, 5.4), (x, y, 8.4), 'calca_clara', pel, 0.3, rot=(0, 0, r(g)))
    caixa('fivela', (5.6, 1.4, 4.8), (0, -9.2 * k, 8.4), 'metal', pel, 0.6)
    caixa('fivela_v', (3.0, 1.6, 2.2), (0.4, -9.5 * k, 8.4), 'couro_escuro', pel, 0.3)
    caixa('cinto_p', (6, 1.2, 2.8), (5.6, -8.9 * k, 8.2), 'couro', pel, 0.4, rot=(0, r(4), r(12)))
    caixa('braguilha', (0.9, 0.8, 8), (0.6, -8.0 * k, 2), 'calca_escura', pel, 0.2)
    caixa('bolsinha', (6.6, 5.4, 8.4), (12.4 * k, -2.6, 3.8), 'couro', pel, 1.5)
    caixa('bolsinha_t', (7.2, 5.9, 3.6), (12.5 * k, -2.6, 7.0), 'couro_escuro', pel, 1.0)
    bola('bolsinha_b', 0.9, (12.6 * k, -5.8, 5.4), 'metal', pel, seg=8)
    for lado, s in LADOS:
        cx, jo = J['coxa_' + lado], J['joelho_' + lado]
        tubo('calca_x_' + lado, 8.1 * k, 6.7 * k, F.COXA + 2, (0, 0, 1), 'calca', cx, lados=24, dobra=1.0)
        costura('cost_x_' + lado, (7.7 * k * s, -1.4, -3), (6.7 * k * s, -1.4, -32), 9, 'calca_clara', cx)
        caixa('bolso_' + lado, (2.4, 9.6, 11), (7.1 * k * s, 1.4, -17), 'calca', cx, 1.0, dobra=0.3)
        caixa('bolso_t_' + lado, (2.9, 10.2, 3.6), (7.5 * k * s, 1.4, -11.6), 'calca_clara', cx, 0.8)
        bola('bolso_b_' + lado, 0.8, (9.1 * k * s, 1.4, -12.6), 'metal', cx, seg=8)
        bola('joelho_' + lado, 6.9 * k, (0, -0.4, 0), 'calca', jo)
        caixa('joelheira_' + lado, (8.6, 2.0, 10), (0, -6.0 * k, -0.6), 'calca_escura', jo, 1.0, dobra=0.3)
        for z in (3.4, -4.6):
            costura('joel_c%s%d' % (lado, z), (-3.4, -7.4 * k, z), (3.4, -7.4 * k, z), 4, 'calca_clara', jo)
        tubo('calca_c_' + lado, 6.6 * k, 6.0 * k, F.CANELA - 7, (0, 0, 0), 'calca', jo, lados=24, dobra=0.9)
        anel('bainha_' + lado, 6.0 * k, 1.1, (0, 0, -F.CANELA + 7.4), 'calca_escura', jo)
    # --- caneleiras de ferro por cima da calça
    G('grevas')
    for lado, s in LADOS:
        jo = J['joelho_' + lado]
        bola('gr_j_' + lado, 7.7 * k, (0, -1.8, 0.4), 'ferro', jo, esc=(1, 0.88, 0.86))
        cone('gr_ponta_' + lado, 2.4, 0.3, 4.6, 'ferro_claro', jo, (0, -8.8 * k, 0.6), (r(90), 0, 0), 8, True)
        tubo('gr_c_' + lado, 7.4 * k, 6.5 * k, 20, (0, -0.5, -4), 'ferro', jo, lados=20)
        caixa('gr_v_' + lado, (2.0, 1.6, 18), (0, -7.4 * k, -14), 'ferro_claro', jo, 0.6)
        anel('gr_b1_' + lado, 7.4 * k, 0.9, (0, -0.5, -4.6), 'ferro_claro', jo)
        anel('gr_b2_' + lado, 6.6 * k, 0.9, (0, -0.5, -23.6), 'ferro_claro', jo)
        for q, z in enumerate((-9, -18)):
            anel('gr_t_%s%d' % (lado, q), 7.3 * k - q * 0.4, 0.95, (0, -0.3, z), 'couro', jo)
            caixa('gr_f_%s%d' % (lado, q), (1.6, 2.8, 2.8), (7.4 * k * s, -0.4, z), 'metal', jo, 0.4)
        for sx in (-1, 1):
            bola('gr_r%s%d' % (lado, sx), 0.9, (4.6 * sx, -5.6 * k, -21), 'metal', jo, seg=8)
    # --- botas: o pé de lagarto e o de lata pedem uma forma mais larga
    pk = 1.05 if raca != 'andarilho' else 1.0
    for cam, cano in (('botas', 14), ('botasAltas', 25)):
        G(cam)
        for lado, s in LADOS:
            jo, to = J['joelho_' + lado], J['tornozelo_' + lado]
            q = '%s_%s' % (cam, lado)
            larg = 6.5 * k
            tubo('cano_' + q, larg + (0.6 if cano > 20 else 0), 5.8 * pk, cano, (0, 0, -F.CANELA + cano), 'bota', jo, lados=24, dobra=0.45)
            if cano > 20:
                tubo('dobra_' + q, larg + 1.6, larg + 1.0, 5, (0, 0, -F.CANELA + cano + 1), 'bota_clara', jo, lados=24)
                for z in (-26, -17):
                    anel('fita_%s%d' % (q, z), larg + 0.3, 1.0, (0, 0, z), 'bota_escura', jo)
                    caixa('fiv_%s%d' % (q, z), (1.8, 3, 3.2), ((larg + 0.8) * s, -1, z), 'metal', jo, 0.4)
            else:
                anel('borda_' + q, larg, 1.2, (0, 0, -F.CANELA + cano), 'bota_clara', jo)
                for i in range(4):
                    caixa('cad_%s%d' % (q, i), (5.6, 0.9, 0.95), (0, -6.3 * k, -F.CANELA + 12 - i * 3), 'cadarco', jo, 0.3, rot=(0, r(20 if i % 2 else -20), 0))
                    for sx in (-1, 1):
                        bola('ilh_%s%d%d' % (q, i, sx), 0.6, (3.1 * sx, -5.8 * k, -F.CANELA + 12 - i * 3), 'metal', jo, seg=6)
            caixa('pe_' + q, (11.8 * pk, 19 * pk, 8.6), (0, -4.5, -4.0), 'bota', to, 3.2, dobra=0.25)
            bola('bico_' + q, 6.0 * pk, (0, -12.4, -4.8), 'bota', to, esc=(1, 1.1, 0.75))
            bola('biq_' + q, 6.15 * pk, (0, -13.4, -5.2), 'bota_escura', to, esc=(0.98, 0.98, 0.66))
            caixa('ling_' + q, (5.4, 6.4, 2), (0, -8.0, -0.4), 'bota_clara', to, 0.8, rot=(r(-20), 0, 0))
            for i in range(2):
                caixa('cadp_%s%d' % (q, i), (5.8, 0.9, 0.95), (0, -7.4 - i * 3, 0.1 - i * 1.2), 'cadarco', to, 0.3, rot=(r(-20), 0, r(16 if i % 2 else -16)))
            caixa('sola_' + q, (12.8 * pk, 25.4 * pk, 2.8), (0, -6.0, -8.5), 'sola', to, 1.0)
            caixa('salto_' + q, (11 * pk, 6.6, 2.0), (0, 3.8, -8.9), 'sola', to, 0.4)
            for sx in (-1, 1):
                costura('vira_%s%d' % (q, sx), (6.3 * pk * sx, 3, -6.9), (6.3 * pk * sx, -12, -6.9), 7, 'bota_clara', to)
    G('sandalia')
    for lado, s in LADOS:
        jo, to = J['joelho_' + lado], J['tornozelo_' + lado]
        caixa('sd_sola_' + lado, (10.8 * pk, 20.5 * pk, 1.8), (0, -4.8, -8.6), 'sola', to, 0.8)
        caixa('sd_palm_' + lado, (10.2 * pk, 19.8 * pk, 1.0), (0, -4.8, -7.6), 'bota', to, 0.6)
        for q, (y, z, h) in enumerate(((-8.4, -5.6, 3.9), (-3.4, -4.4, 4.9))):
            anel('sd_t%s%d' % (lado, q), 4.8 * pk, 1.1, (0, y, z - 1.0), 'bota', to, rot=(r(90 - q * 12), 0, 0), esc=(1, h / 5.4, 1.5))
        anel('sd_c_' + lado, 4.3 * pk, 0.95, (0, 0.6, 0.6), 'bota', to, esc=(1, 1.05, 1.3))
        caixa('sd_tr_' + lado, (2.2, 1.2, 7), (0, 4.8, -3.2), 'bota', to, 0.4)
        caixa('sd_f_' + lado, (1.4, 2.4, 2.4), (4.8 * pk * s, 0.2, 0.4), 'metal', to, 0.3)
    # --- camisa de manga curta: gola aberta, carcela com botões, bolso, bainha pespontada
    G('camisa')
    caixa('camisa', (29.4 * k, 18.2 * k, 38), (0, 0, 27), 'camisa', tr, 7.4, dobra=1.0)
    pano('cam_barra', 14.0 * k, 15.0 * k, 8.4, 'camisa', tr, (0, 0, 12), ach=0.64, pregas=9, fundo=0.45)
    pano('cam_bainha', 14.9 * k, 15.2 * k, 1.8, 'camisa_escura', tr, (0, 0, 5.6), ach=0.64, pregas=9, fundo=0.45)
    abre = 'pele' if not lag else 'ventre'
    caixa('cam_v', (5.2, 1.8, 9), (0, -8.5 * k, 41.8), abre if raca != 'casco' else 'chapa', tr, 1.2)
    for s in (-1, 1):
        caixa('gola_%d' % s, (4.8, 2.0, 9.6), (4.4 * s, -9.2 * k, 42.6), 'camisa_clara', tr, 0.9, rot=(0, r(-22 * s), 0))
        caixa('gola_t%d' % s, (3.2, 12, 4.2), (6.8 * s, 0.4, 46.6), 'camisa_clara', tr, 1.2, rot=(0, r(-16 * s), 0))
    caixa('gola_c', (11, 2.6, 4.4), (0, 6.6, 47), 'camisa_clara', tr, 1.2)
    caixa('carcela', (2.8, 1.0, 26), (0, -9.4 * k, 23.6), 'camisa_clara', tr, 0.4)
    for q in range(4):
        bola('botao%d' % q, 0.95, (0, -10.2 * k, 33 - q * 7), 'costura', tr, seg=8)
    caixa('cam_bolso', (7.4, 1.2, 7.6), (7.4, -9.3 * k, 33.4), 'camisa', tr, 0.7)
    caixa('cam_bolso_t', (7.8, 1.5, 2.2), (7.4, -9.5 * k, 37), 'camisa_clara', tr, 0.4)
    costura('cam_ombro', (-12, 9.0 * k, 38), (12, 9.0 * k, 38), 9, 'camisa_escura', tr)
    for lado, s in LADOS:
        om = J['ombro_' + lado]
        bola('cam_o_' + lado, 7.3 * k, (-0.3 * s, 0, -1), 'camisa', om)
        tubo('cam_m_' + lado, 7.3 * k, 7.0 * k, 14, (0, 0, 0), 'camisa', om, lados=20, dobra=0.8)
        anel('cam_b_' + lado, 6.6 * k, 1.2, (0, 0, -13.8), 'camisa_escura', om)
    # --- colete de couro: aberto no meio, ilhós com cordão, bolsos, ombro pespontado
    G('colete')
    caixa('colete', (29.6 * k, 18.6 * k, 35), (0, 0, 27.6), 'camisa', tr, 7, dobra=0.6)
    caixa('col_v', (5.4, 1.6, 34), (0, -8.8 * k, 27), {'andarilho': 'pele', 'escamado': 'ventre', 'casco': 'chapa'}[raca], tr, 0.5)
    for s in (-1, 1):
        caixa('col_l%d' % s, (3.6, 1.8, 34), (4.2 * s, -9.6 * k, 27.4), 'camisa_clara', tr, 0.7)
        caixa('col_bolso%d' % s, (7.6, 2.0, 7.4), (9 * s, -9.4 * k, 18), 'camisa', tr, 1.0)
        caixa('col_bt%d' % s, (8.2, 2.5, 3), (9 * s, -9.5 * k, 21.4), 'camisa_escura', tr, 0.7)
        bola('col_bb%d' % s, 0.9, (9 * s, -11 * k, 20.6), 'metal', tr, seg=8)
        caixa('col_o%d' % s, (7.4, 17 * k, 2.2), (10.2 * s, 0, 45.2), 'camisa_escura', tr, 0.9, rot=(0, r(10 * s), 0))
        for q in range(4):
            bola('ilhos%d%d' % (s, q), 0.75, (4.2 * s, -10.8 * k, 16 + q * 7), 'metal', tr, seg=8)
        costura('col_c%d' % s, (13.2 * s, -7.4 * k, 12), (13.2 * s, -7.4 * k, 42), 9, 'costura', tr)
    for q in range(4):
        fio('col_cord%d' % q, [(-4.2, -11.2 * k, 16 + q * 7), (0, -10.6 * k, 17.6 + q * 7 - (q % 2) * 3), (4.2, -11.2 * k, 16 + q * 7)], 0.55, 'cadarco', tr)
    caixa('col_cos', (18, 1.4, 2.6), (0, 9.6 * k, 20), 'camisa_escura', tr, 0.5)
    caixa('col_cosf', (4, 1.8, 3.6), (0, 10.2 * k, 20), 'metal', tr, 0.4)
    # --- jaqueta de lona: gola alta, zíper, bolsos, ombro reforçado, punho dobrado
    G('jaqueta')
    caixa('jaqueta', (31 * k, 19.4 * k, 39), (0, 0, 27), 'camisa', tr, 7.4, dobra=1.0)
    caixa('jaq_barra', (30.6 * k, 19.6 * k, 5), (0, 0, 8.2), 'camisa_escura', tr, 2.0)
    for q in range(11):
        x, y = em_volta(15.4 * k, -75 + q * 15, 0.64)
        caixa('jaq_ela%d' % q, (0.9, 0.9, 4.4), (x, y - 0.2, 8.2), 'camisa', tr, 0.2)
    caixa('jaq_ziper', (1.5, 1.2, 36), (0, -10.0 * k, 26.6), 'metal', tr, 0.3)
    caixa('jaq_pux', (1.6, 1.4, 3.4), (0.3, -10.8 * k, 38), 'ouro', tr, 0.3)
    for s in (-1, 1):
        caixa('jaq_vista%d' % s, (2.6, 1.4, 36), (2.4 * s, -9.8 * k, 26.6), 'camisa_clara', tr, 0.4)
        caixa('jaq_gola%d' % s, (8.4, 15, 7), (5.8 * s, 0.6, 47), 'camisa_clara', tr, 2.0, rot=(r(-8), r(-10 * s), 0))
        caixa('jaq_bol%d' % s, (8, 1.6, 7), (8.4 * s, -9.8 * k, 34), 'camisa', tr, 0.8)
        caixa('jaq_bolt%d' % s, (8.6, 2.0, 2.8), (8.4 * s, -10.0 * k, 37.2), 'camisa_clara', tr, 0.6)
        bola('jaq_bolb%d' % s, 0.85, (8.4 * s, -11.2 * k, 36.6), 'ouro', tr, seg=8)
        caixa('jaq_corte%d' % s, (1.2, 1.2, 8), (9.6 * s, -9.7 * k, 17), 'camisa_escura', tr, 0.3, rot=(0, r(18 * s), 0))
    costura('jaq_cos', (-13, 9.8 * k, 38), (13, 9.8 * k, 38), 10, 'camisa_clara', tr)
    for lado, s in LADOS:
        om, co = J['ombro_' + lado], J['cotovelo_' + lado]
        bola('jaq_o_' + lado, 7.6 * k, (-0.2 * s, 0, -1), 'camisa', om)
        bola('jaq_or_' + lado, 7.4 * k, (0.8 * s, 0, 0.4), 'camisa_escura', om, esc=(1, 0.95, 0.75))
        tubo('jaq_m_' + lado, 7.3 * k, 6.7 * k, 26, (0, 0, 0), 'camisa', om, lados=20, dobra=1.0)
        bola('jaq_c_' + lado, 6.5 * k, (0, 0, 0), 'camisa', co)
        caixa('jaq_cr_' + lado, (6, 2, 8), (0, 5.8 * k, -1), 'camisa_escura', co, 0.8)
        tubo('jaq_a_' + lado, 6.4 * k, 5.6 * k, 16, (0, 0, 0), 'camisa', co, lados=20, dobra=0.9)
        tubo('jaq_p_' + lado, 6.2 * k, 6.0 * k, 4, (0, 0, -14.6), 'camisa_clara', co, lados=20)
    # --- peitoral de chapas: placa batida, lâminas, tiras, ombreiras e amassados
    G('placas')
    caixa('pl_base', (28.6 * k, 18.4 * k, 34), (0, 0, 27), 'couro', tr, 7)
    caixa('pl_peito', (30.6 * k, 20.2 * k, 20), (0, -0.4, 36), 'camisa', tr, 6.4)
    caixa('pl_quilha', (2.2, 2.4, 17), (0, -10.6 * k, 35.6), 'camisa_clara', tr, 0.9)
    caixa('pl_amassado', (6, 1.0, 1.2), (-7.4, -10.7 * k, 34), 'camisa_escura', tr, 0.4, rot=(0, r(34), 0))
    caixa('pl_amas2', (4.4, 1.0, 1.0), (-6, -10.7 * k, 31), 'camisa_escura', tr, 0.4, rot=(0, r(30), 0))
    an = anel('pl_gola', 7.4, 1.6, (0, -0.4, 46.6), 'camisa_clara', tr, rot=(r(-10), 0, 0))
    for q in range(3):
        caixa('pl_lam%d' % q, ((29.4 - q * 1.2) * k, (19.8 - q * 0.3) * k, 5.6), (0, -0.2, 23.6 - q * 5), 'camisa', tr, 2.2)
        caixa('pl_lb%d' % q, ((28.6 - q * 1.2) * k, (20.3 - q * 0.3) * k, 1.1), (0, -0.2, 21.4 - q * 5), 'camisa_escura', tr, 0.4)
        for s in (-1, 1):
            bola('pl_rl%d%d' % (q, s), 0.95, (9.6 * s, -10.2 * k, 23.8 - q * 5), 'metal', tr, seg=8)
    for s in (-1, 1):
        for z in (28.6, 43):
            bola('pl_r%d%d' % (s, z), 1.15, (11 * s, -10.2 * k, z), 'metal', tr, seg=10)
        caixa('pl_ti%d' % s, (3.4, 21 * k, 3), (10.4 * s, 0, 46.0), 'couro', tr, 0.7, rot=(0, r(8 * s), 0))
        caixa('pl_tf%d' % s, (4.4, 2, 4), (10.4 * s, -10.4 * k, 44.6), 'metal', tr, 0.5)
        caixa('pl_tl%d' % s, (2, 13, 3), (14.9 * k * s, 0, 28), 'couro_escuro', tr, 0.5)
    for lado, s in LADOS:
        om = J['ombro_' + lado]
        for q, (raio, z) in enumerate(((9.0, 0.6), (8.4, -4.2), (7.6, -8.8))):
            bola('omb%d_%s' % (q, lado), raio * k, (0.6 * s, 0, z), 'camisa', om, esc=(1.02, 1.06, 0.56), seg=24)
            anel('omb_b%d_%s' % (q, lado), (raio - 0.1) * k, 0.7, (0.6 * s, 0, z - 1.6), 'camisa_clara', om, esc=(1.02, 1.06, 1))
        bola('omb_r_' + lado, 1.2, (6.2 * s, -5.0, 2.6), 'metal', om, seg=10)
    # --- túnica de linho: comprida, gola bordada, faixa na cintura, manga larga
    G('tunica')
    caixa('tunica', (30.4 * k, 19 * k, 39), (0, 0, 27), 'camisa', tr, 7.6, dobra=1.2)
    caixa('tun_v', (3.8, 1.4, 9), (0, -9.2 * k, 41), {'andarilho': 'pele', 'escamado': 'ventre', 'casco': 'chapa'}[raca], tr, 0.8)
    anel('tun_gola', 6.6, 1.5, (0, -0.8, 46.4), 'camisa_escura', tr, rot=(r(-12), 0, 0))
    for s in (-1, 1):
        caixa('tun_b%d' % s, (1.8, 1.4, 12), (2.8 * s, -9.7 * k, 40), 'camisa_escura', tr, 0.4)
        for q in range(4):
            bola('tun_pt%d%d' % (s, q), 0.6, (2.8 * s, -10.6 * k, 35.6 + q * 3), 'ouro', tr, seg=6)
    f = tubo('tun_faixa', 14.8 * k, 14.9 * k, 6.4, (0, 0, 12), 'faixa', pel, lados=34, dobra=0.5)
    f.scale = (1, 0.7, 1)
    fio('tun_fx', [em_volta(15.3 * k, g, 0.7) + (9 + math.sin(r(g * 2)) * 1.2,) for g in range(0, 380, 24)], 0.8, 'faixa_clara', pel)
    caixa('tun_fp', (4.4, 1.8, 17), (8.6, -10.2 * k, 0), 'faixa', pel, 0.7, rot=(0, r(-7), 0), dobra=0.6)
    caixa('tun_fp2', (3.8, 1.8, 13), (11.2, -9.4 * k, 1.6), 'faixa_clara', pel, 0.7, rot=(0, r(-12), 0), dobra=0.6)
    pano('tun_saia', 14.4 * k, 17.6 * k, 25, 'camisa', pel, (0, 0, 7), ach=0.74, pregas=9, fundo=1.1)
    pano('tun_saia_b', 17.2 * k, 17.8 * k, 2.6, 'camisa_escura', pel, (0, 0, -16.2), ach=0.74, pregas=9, fundo=1.1)
    for lado, s in LADOS:
        om, co, cx = J['ombro_' + lado], J['cotovelo_' + lado], J['coxa_' + lado]
        pano('tun_aba_' + lado, 8.4 * k, 10.4 * k, 25, 'camisa', cx, (0.8 * s, 0, 1), ach=1.02, pregas=6, fundo=0.8)
        pano('tun_abab_' + lado, 10.2 * k, 10.6 * k, 2.4, 'camisa_escura', cx, (0.8 * s, 0, -22), ach=1.02, pregas=6, fundo=0.8)
        bola('tun_o_' + lado, 7.3 * k, (-0.2 * s, 0, -1), 'camisa', om)
        tubo('tun_m_' + lado, 7.4 * k, 7.0 * k, 26, (0, 0, 0), 'camisa', om, lados=20, dobra=1.1)
        pano('tun_a_' + lado, 6.6 * k, 8.4 * k, 13, 'camisa', co, (0, 0, 2), ach=1, pregas=5, fundo=0.7)
        pano('tun_ab_' + lado, 8.2 * k, 8.5 * k, 2.2, 'camisa_escura', co, (0, 0, -9.4), ach=1, pregas=5, fundo=0.7)
    # --- sobretudo: lapela larga, duas fileiras de botões, dragonas, cinto e abas até o joelho
    G('sobretudo')
    caixa('sobretudo', (31.6 * k, 20.2 * k, 40), (0, 0, 27), 'camisa', tr, 7.4, dobra=0.9)
    caixa('sob_gola', (21, 15, 8), (0, 2.4, 47.6), 'camisa_clara', tr, 3, rot=(r(-6), 0, 0))
    caixa('sob_v', (6.4, 1.8, 13), (0, -9.6 * k, 40.4), 'camisa_escura', tr, 0.9)
    for s in (-1, 1):
        caixa('sob_lap%d' % s, (7.2, 2.2, 17), (5.8 * s, -10.4 * k, 37.6), 'camisa_clara', tr, 1.0, rot=(0, r(-17 * s), 0))
        caixa('sob_lapt%d' % s, (5.4, 2.4, 4.4), (9.0 * s, -10.5 * k, 42.6), 'camisa_clara', tr, 0.8, rot=(0, r(28 * s), 0))
        for q in range(3):
            bola('sob_bt%d%d' % (s, q), 1.2, (4.4 * s, -10.9 * k, 27.4 - q * 6.4), 'ouro', tr, seg=10)
        caixa('sob_bol%d' % s, (8.6, 1.8, 3), (9.4 * s, -10.2 * k, 17.6), 'camisa_clara', tr, 0.6, rot=(0, r(6 * s), 0))
    caixa('sob_vista', (1.0, 1.0, 26), (0.4, -10.3 * k, 21), 'camisa_escura', tr, 0.3)
    c = tubo('sob_cinto', 15.8 * k, 15.8 * k, 4.4, (0, 0, 11.6), 'couro', pel, lados=36)
    c.scale = (1, 0.7, 1)
    caixa('sob_fiv', (6, 1.8, 5.4), (0, -11.4 * k, 9.4), 'metal', pel, 0.6)
    pano('sob_saia', 15.6 * k, 19.4 * k, 43, 'camisa', pel, (0, 0.4, 8), ach=0.76, abre=(0, 30), pregas=7, fundo=1.0)
    pano('sob_saia_b', 19.2 * k, 19.5 * k, 2, 'camisa_escura', pel, (0, 0.4, -33.4), ach=0.76, abre=(0, 30), pregas=7, fundo=1.0)
    for lado, s in LADOS:
        om, co, cx = J['ombro_' + lado], J['cotovelo_' + lado], J['coxa_' + lado]
        pano('sob_aba_' + lado, 8.8 * k, 11.2 * k, 38, 'camisa', cx, (1.2 * s, 0.4, 2), ach=1.04, abre=(-12 * s, 60), pregas=4, fundo=0.7)
        bola('sob_o_' + lado, 7.9 * k, (0, 0, -1), 'camisa', om)
        caixa('sob_drag_' + lado, (9, 5.4, 1.8), (-0.6 * s, 0, 6.6 * k), 'camisa_clara', om, 0.7, rot=(0, r(16 * s), 0))
        bola('sob_dragb_' + lado, 1.0, (-3.4 * s, 0, 8.4 * k), 'ouro', om, seg=8)
        tubo('sob_m_' + lado, 7.7 * k, 7.1 * k, 26, (0, 0, 0), 'camisa', om, lados=20, dobra=1.0)
        bola('sob_c_' + lado, 6.9 * k, (0, 0, 0), 'camisa', co)
        tubo('sob_a_' + lado, 6.8 * k, 6.4 * k, 18, (0, 0, 0), 'camisa', co, lados=20, dobra=0.9)
        tubo('sob_p_' + lado, 7.0 * k, 7.0 * k, 5.4, (0, 0, -12.6), 'camisa_clara', co, lados=20)
        bola('sob_pb_' + lado, 0.9, (6.8 * k * s, -1.6, -15), 'ouro', co, seg=8)
    mochila(tr, k)


def mochila(tr, k):
    G('mochila')
    for s in (-1, 1):
        caixa('alca_o%d' % s, (4.4, 20 * k, 1.8), (8.6 * s, 0.5, 46.8), 'lona', tr, 0.7)
        caixa('alca_f%d' % s, (4.4, 1.8, 30), (8.4 * s, -10.4 * k, 31), 'lona', tr, 0.6, rot=(0, r(4 * s), 0))
        costura('alca_c%d' % s, (9.6 * s, -11.6 * k, 44), (7.6 * s, -11.6 * k, 20), 7, 'costura', tr)
        caixa('alca_r%d' % s, (5.4, 2.2, 3.4), (8.0 * s, -11.0 * k, 22), 'metal', tr, 0.5)
        caixa('alca_p%d' % s, (3.4, 1.6, 9), (7.8 * s, -10.8 * k, 15.4), 'lona', tr, 0.5)
    caixa('tira_p', (14.4, 1.6, 2.6), (0, -11.4 * k, 37), 'couro', tr, 0.4)
    caixa('tira_f', (4, 2, 3.6), (0, -12.0 * k, 37), 'metal', tr, 0.5)
    caixa('mochila', (26, 14, 31), (0, 17, 27), 'mochila', tr, 5.4, dobra=1.1)
    caixa('moch_t', (27, 13, 10), (0, 17.6, 40), 'lona', tr, 3.6, rot=(r(-9), 0, 0), dobra=0.6)
    caixa('moch_bf', (18, 6, 14), (0, 25, 17.6), 'mochila', tr, 2.6, dobra=0.6)
    caixa('moch_bt', (18.8, 6.8, 4.8), (0, 25.2, 24.2), 'lona', tr, 1.6)
    costura('moch_bc', (-7.6, 28.8, 12.4), (7.6, 28.8, 12.4), 7, 'costura', tr)
    caixa('moch_rem', (7.4, 1.6, 7.4), (-7.4, 24.4, 33), 'remendo', tr, 0.6, rot=(0, r(9), 0))
    for s in (-1, 1):
        caixa('moch_ti%d' % s, (2.8, 1.6, 24), (6.2 * s, 28.4, 26), 'couro', tr, 0.5)
        caixa('moch_fi%d' % s, (4.2, 1.8, 3.6), (6.2 * s, 29.0, 21.6), 'metal', tr, 0.5)
        caixa('moch_bl%d' % s, (4.6, 10, 12), (14.0 * s, 16.6, 16), 'lona', tr, 1.6)
    cn = vazio('cantil', (16.0, 15.6, 28), tr)
    tubo('cantil', 5.2, 5.4, 14, (0, 0, 4), 'cantil', cn, lados=22)
    bola('cantil_o', 5.2, (0, 0, 4), 'cantil', cn, esc=(1, 1, 0.5))
    tubo('cantil_g', 2.2, 2.4, 3.4, (0, 0, 8.6), 'metal', cn, lados=14)
    for z in (-1, -7):
        anel('cantil_a%d' % z, 5.4, 0.8, (0, 0, z), 'couro', cn)
    pa = vazio('panela', (-15.8, 17, 27), tr, (0, r(-7), 0))
    tubo('panela', 6.4, 5.6, 3.6, (0, 0, 0), 'ferro', pa, rot=(0, r(90), 0), lados=22)
    anel('panela_b', 6.4, 0.8, (0, 0, 0), 'metal', pa, rot=(0, r(90), 0))
    caixa('panela_c', (1.6, 2.2, 10), (-0.6, 0, 10), 'ferro', pa, 0.6)
    tubo('rolo', 6.8, 6.8, 33, (16.5, 14.6, 50.4), 'rolo', tr, rot=(0, r(90), 0), lados=24, dobra=0.7)
    for x in (-8.6, 8.6):
        anel('rolo_a%d' % x, 7.1, 1.0, (x, 14.6, 50.4), 'couro', tr, rot=(0, r(90), 0))
    for s in (-1, 1):
        for q in range(3):
            anel('rolo_e%d%d' % (s, q), 5.4 - q * 1.9, 0.7, (16.6 * s, 14.6, 50.4), 'lona', tr, rot=(0, r(90), 0))
    for q in range(3):
        anel('corda%d' % q, 5.4 - q * 0.4, 1.0, (0, 30.6 + q * 0.7, 17), 'corda', tr, rot=(r(90), 0, 0))
    G('base')


# ---------- cores ----------
COMUM = {**BASE, 'trapo': '#8a7656', 'trapo_claro': '#a48e68', 'trapo_corda': '#5a4630', 'camisa': '#7c7e7e', 'camisa_clara': '#989a98', 'camisa_escura': '#5a5c5e',
         'calca': '#5a5640', 'calca_clara': '#78735a', 'calca_escura': '#423f2f', 'bota': '#4e3420', 'bota_clara': '#6c4c32', 'bota_escura': '#362315', 'ferro': '#6c6e72', 'ferro_claro': '#8e9094',
         'faixa': '#8e4a34', 'faixa_clara': '#b0684a', 'mochila': '#6e5c3a', 'lona': '#4c3e28', 'rolo': '#8a5e3e', 'cantil': '#5e6a52', 'remendo': '#4e6272', 'corda': '#bca06a',
         'bandagem': '#d4c8a8', 'osso': '#e0d4b4', 'ouro': '#d8a440', 'cobre': '#b86a3a',
         'madeira': '#7e5a36', 'tabua': '#b08a58', 'lente': '#c88a3a',
         'indigo': '#2f4f8a', 'indigo_claro': '#4f76b4', 'capim': '#b89a54', 'capim_claro': '#d8bc78', 'chumbo': '#66707a', 'chumbo_escuro': '#444c56', 'cabra': '#a4643c', 'cabra_escura': '#6e3a24'}
CORES = {
    'andarilho': {**COMUM, 'pele': '#c98e64', 'pele_funda': '#a06a48', 'pele_clara': '#e4b48c', 'iris': '#4f6a3a', 'barba': '#96684a', 'cabelo': '#5e3c22', 'cabelo_claro': '#825634', 'cabelo_escuro': '#43291a'},
    'escamado': {**COMUM, 'pele': '#7e8e56', 'escamas': '#5a6a3c', 'ventre': '#c8bc84', 'crista': '#a8502e', 'crista_clara': '#d07a44', 'olho_reptil': '#e8bc38', 'boca': '#4a2a24', 'garra': '#ded0b0'},
    'casco': {**COMUM, 'pele': '#8a8478', 'chapa': '#a88a5a', 'ferrugem_casco': '#7a4a2c', 'junta_escura': '#34302e', 'olho_casco': '#ffb43a', 'olho_casco_claro': '#fff0b8', 'mostrador': '#e8dcc0', 'olho': '#1e1c1a'},
}
for _r, _c in {'andarilho': ('#d8937c', '#7e3a30'), 'escamado': ('#d6c89a', '#5c3a2c'), 'casco': ('#c9c2b0', '#5a3a28')}.items():
    CORES[_r].update(cicatriz=_c[0], cicatriz_ponto=_c[1])
CORES['joca'] = {**CORES['andarilho'], 'pele': '#c4865a', 'pele_funda': '#985c3e', 'pele_clara': '#e4ae86', 'iris': '#5a3a1c', 'cabelo': '#2a1e1a', 'cabelo_claro': '#4a342a', 'cabelo_escuro': '#1c1412', 'pano_claro': '#d8c8a4'}
CORES['sarko'] = {**CORES['escamado'], 'pele': '#5c7a86', 'escamas': '#3c545f', 'ventre': '#d2bf98', 'crista': '#7c3f52', 'crista_clara': '#a85e6c', 'olho_reptil': '#f2a53a',
                  'garra': '#e2d4b2', 'chifre': '#7e6a52', 'chifre_claro': '#b09a78', 'cego': '#d6dcd8'}
# os corpos da criação de personagem: sem cabeça (ela é outra folha, de cara.py) e sem nada que seja só de uma pessoa
def sem_cabeca(J, tira=()):
    for o in [o for o in bpy.data.objects if o.parent == J['cabeca'] or o.name.startswith(tuple(tira) or ('\0',))]:
        bpy.data.objects.remove(o)


def algemas(J, r_=3.7):
    """A faixa na mão direita e o que sobrou da algema na esquerda: todo mundo começa na corrente."""
    for k in range(4):
        anel('faixa_m%d' % k, r_ - k * 0.1, 0.95, (0, 0, -14 - k * 1.9), 'bandagem', J['cotovelo_dir'], rot=(r(9 * (-1) ** k), 0, 0))
    tubo('algema', r_ + 0.6, r_ + 0.6, 3.6, (0, 0, -15.6), 'metal', J['cotovelo_esq'], lados=18)
    for z in (-15.9, -18.9):
        anel('algema_b%d' % z, r_ + 0.6, 0.55, (0, 0, z), 'metal', J['cotovelo_esq'])
    anel('algema_e', 1.5, 0.5, (0, -r_ - 2.1, -19.4), 'metal', J['cotovelo_esq'], rot=(0, r(90), 0))


def encolhe(J, ossos, sx, sy):
    from mathutils import Matrix
    for o in bpy.data.objects:
        if o.type in ('MESH', 'CURVE') and o.parent in [J[n] for n in ossos]:
            o.matrix_basis = Matrix.Diagonal((sx, sy, 1, 1)) @ o.matrix_basis


PERNAS, BRACOS = [a + l for a in ('coxa_', 'joelho_') for l, _ in LADOS], [a + l for a in ('ombro_', 'cotovelo_') for l, _ in LADOS]


def corpo_homem(J):
    global cabeca_joca
    guarda, cabeca_joca = cabeca_joca, lambda J, p, t, c: (p, t, c)
    out = corpo_humano(J, True); cabeca_joca = guarda
    sem_cabeca(J, ('cordao', 'dente')); algemas(J)
    return out


def corpo_mulher(J):
    pel, tr, cab = junta(J, {})
    caixa('quadril_nu', (24.4, 14, 14), (0, 0, 2), 'pele', pel, 6)
    caixa('torso', (22, 13.4, 25), (0, 0, 32.5), 'pele', tr, 7)
    caixa('cintura', (18.2, 11.8, 26), (0, 0.2, 17), 'pele', tr, 6)
    bola('trapezio', 8.2, (0, 1.4, 44.2), 'pele', tr, esc=(1.25, 0.6, 0.5))
    for s in (-1, 1):
        fio('clavic_%d' % s, [(2 * s, -6.2, 44.4), (7 * s, -6.6, 45.4), (12.4 * s, -4, 44.8)], 0.7, 'pele_clara', tr)
        bola('omoplata_%d' % s, 4.8, (6.0 * s, 5.4, 38), 'pele', tr, esc=(1.0, 0.36, 1.1))
        fio('tendao_%d' % s, [(4 * s, -1.0, 53), (2.2 * s, -4.4, 46)], 0.7, 'pele', tr)
        caixa('barriga_%d' % s, (0.8, 0.7, 12), (4.6 * s, -5.9, 18), 'pele_funda', tr, 0.3)
    caixa('umbigo', (1.3, 0.8, 1.9), (0, -6.2, 13.6), 'pele_funda', tr, 0.4)
    caixa('espinha', (1.0, 0.8, 30), (0, 6.8, 27), 'pele_funda', tr, 0.4)
    tubo('pescoco', 4.3, 5.0, 11, (0, 0.5, 54), 'pele', tr)
    caixa('peito_faixa', (23.2, 16.2, 13.4), (0, -1.0, 35.0), 'trapo', tr, 5.5)      # a faixa de trapo no peito, que ela já usa no começo
    for k in range(4):
        caixa('peito_fd%d' % k, (22.8, 16.8, 0.9), (0, -1.0, 30.6 + k * 3.0), ('trapo_claro', 'trapo_corda')[k % 2], tr, 0.4, rot=(0, r(5 * (-1) ** k), 0))
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        bola('delt_' + lado, 5.4, (-1.6 * s, 0, -2.0), 'pele', om, esc=(0.98, 1.0, 1.15))
        tubo('braco_' + lado, 4.2, 3.6, 25, (0, 0, -1), 'pele', om)
        bola('biceps_' + lado, 3.9, (0, -0.6, -12), 'pele', om, esc=(0.95, 0.95, 1.5))
        bola('cot_' + lado, 3.6, (0, 0.5, 0), 'pele', co)
        tubo('ante_' + lado, 3.8, 2.7, 21, (0, 0, 0), 'pele', co)
        mao(lado, s, pu, 0.9)
        cx, jo, to = J['coxa_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        tubo('coxa_' + lado, 7.6, 5.0, F.COXA + 1, (0, 0, 1), 'pele', cx)
        bola('quadriceps_' + lado, 6.8, (0.4 * s, -0.8, -11), 'pele', cx, esc=(0.98, 0.94, 1.9))
        bola('rotula_' + lado, 4.7, (0, -0.8, 0), 'pele', jo)
        tubo('canela_' + lado, 4.6, 3.1, F.CANELA, (0, 0, 0), 'pele', jo)
        bola('panturrilha_' + lado, 4.6, (0.3 * s, 1.5, -9.4), 'pele', jo, esc=(0.98, 0.95, 1.8))
        caixa('pe_' + lado, (7.6, 13.4, 5.2), (0, -3.4, -6.4), 'pele', to, 2.4)
        bola('peito_pe_' + lado, 3.6, (0, -1.4, -3.8), 'pele', to, esc=(0.9, 1.4, 0.8))
        for i, (dx, q) in enumerate(((-2.6, 1.5), (-0.8, 1.2), (0.8, 1.1), (2.3, 1.0), (3.4, 0.9))):
            bola('dedo_pe_%s%d' % (lado, i), q, (-dx * s, -10.8 + abs(i - 1) * 0.6, -7.6), 'pele', to, esc=(1, 1.4, 0.95))
    algemas(J, 3.4)
    return pel, tr, cab


def corpo_lagarto(J, esguio=False):
    out = corpo_escamado(J); sem_cabeca(J, ('algema', 'faixa_m') + (('dorso', 'esporao', 'grande_d') if esguio else ()))
    if esguio:      # o corpo mais fino: cintura estreita, sem espinhos, com uma fileira de escamas miúdas nas costas
        encolhe(J, ['tronco'], 0.87, 0.92); encolhe(J, BRACOS, 0.84, 0.84); encolhe(J, PERNAS, 0.9, 0.9)
        for k in range(8):
            bola('mi%d' % k, 1.5, (0, 7.2, 44 - k * 5), 'crista' if k % 2 else 'crista_clara', J['tronco'], esc=(1.3, 0.6, 1), seg=8)
    algemas(J, 3.5 if esguio else 3.9)
    return out


def corpo_cascob(J):
    """A outra montagem do Casco: barril de rebites no lugar do peitoral, caldeira nas costas e membros mais finos."""
    pel, tr, cab = corpo_casco(J)
    sem_cabeca(J, ('torso', 'peitoral', 'reb_p', 'grelha', 'costas_', 'cano_', 'relogio', 'ponteiro', 'luz_p', 'ante_ch', 'coxa_ch', 'canela_ch'))
    encolhe(J, BRACOS, 0.86, 0.86); encolhe(J, PERNAS, 0.88, 0.88)
    b = tubo('barril', 12.6, 11.4, 25, (0, 0, 45), 'pele', tr, lados=30)
    b.scale = (1, 0.74, 1)
    for k, z in enumerate((42.6, 33, 23.4)):
        a = tubo('arco%d' % k, 13.3 - (k == 2) * 0.9, 13.3 - (k == 2) * 0.9, 2.6, (0, 0, z + 1.3), 'chapa', tr, lados=30)
        a.scale = (1, 0.76, 1)
        for q in range(10):
            x, y = em_volta(13.4 - (k == 2) * 0.9, q * 36 + 18, 0.76)
            bola('reb_b%d%d' % (k, q), 0.9, (x, y, z), 'metal', tr, seg=8)
    bola('tampa', 11.6, (0, 0, 44), 'pele', tr, esc=(1, 0.74, 0.42))
    caixa('forn', (11, 2.6, 7.6), (0, -9.4, 28.4), 'chapa', tr, 1.4)      # a portinhola da fornalha, com a brasa na grade
    caixa('forn_l', (7.8, 1.2, 4.6), (0, -10.8, 28.4), 'olho_casco', tr, 0.5)
    for k in range(4):
        caixa('forn_g%d' % k, (0.9, 1.0, 5.4), (-3 + k * 2, -11.5, 28.4), 'junta_escura', tr, 0.2)
    for s in (-1, 1):
        tubo('cil%d' % s, 4.4, 4.4, 20, (5.2 * s, 11.4, 41), 'cobre', tr, lados=18)
        bola('cil_c%d' % s, 4.4, (5.2 * s, 11.4, 41), 'cobre', tr, esc=(1, 1, 0.6))
        anel('cil_a%d' % s, 4.5, 0.8, (5.2 * s, 11.4, 34), 'chapa', tr)
        fio('cil_f%d' % s, [(5.2 * s, 11.4, 21), (6 * s, 9, 16), (4 * s, 6, 11)], 1.0, 'cobre', tr)
    return pel, tr, cab


def corpo_cascoa(J):
    out = corpo_casco(J); sem_cabeca(J)
    return out


# corpo -> a raça das roupas, das cores e das poses
DO_CORPO = {'joca': 'andarilho', 'sarko': 'escamado', 'homem': 'andarilho', 'mulher': 'andarilho', 'lagarto': 'escamado', 'lagarta': 'escamado', 'cascoa': 'casco', 'cascob': 'casco'}
for _c in ('homem', 'mulher', 'lagarto', 'lagarta', 'cascoa', 'cascob'):
    CORES[_c] = CORES[DO_CORPO[_c]]
CORPOS = {'homem': corpo_homem, 'mulher': corpo_mulher, 'lagarto': corpo_lagarto, 'lagarta': lambda J: corpo_lagarto(J, True), 'cascoa': corpo_cascoa, 'cascob': corpo_cascob,
          'sarko': lambda J: corpo_escamado(J, True), 'joca': lambda J: corpo_humano(J, True), 'andarilho': corpo_humano, 'escamado': corpo_escamado, 'casco': corpo_casco}
QUADRO = (240, 260, 120, 208)


def marcas(J, raca):
    """As cicatrizes, uma camada por lugar do corpo. No Casco, um amassado com o cordão da solda."""
    tr, cab = J['tronco'], J['cabeca']
    casco = raca == 'casco'

    def risco(nome, pontos, pai, raio=0.85, n=4, lado=(1, 0, 0.35), folga=0.35):
        fio(nome, pontos, raio, 'cicatriz', pai)
        for k in range(n):      # os pontos da costura (ou os pingos da solda), atravessados no risco
            t = (k + 0.7) / (n + 0.4) * (len(pontos) - 1)
            i = min(int(t), len(pontos) - 2)
            f = t - i
            x, y, z = (pontos[i][q] + (pontos[i + 1][q] - pontos[i][q]) * f for q in range(3))
            if casco:
                bola('%s_p%d' % (nome, k), 1.25, (x, y - 0.1, z), 'cicatriz_ponto', pai, seg=8)
            else:
                m = 1.9
                fio('%s_p%d' % (nome, k), [(x - m * lado[0], y - folga - m * lado[1], z - m * lado[2]), (x, y - folga - 0.35, z), (x + m * lado[0], y - folga + m * lado[1], z + m * lado[2])], 0.42, 'cicatriz_ponto', pai)
    G('marca_rosto')
    risco('mr', {'andarilho': [(8.8, -10.0, 9.4), (7.6, -11.6, 3.6), (8.2, -11.0, -2.0), (5.8, -11.7, -7.4)],
                 'escamado': [(10.4, -10.8, 10.0), (11.9, -10.4, 3.2), (9.9, -12.6, -3.6)],
                 'casco': [(9.4, -9.6, 11.4), (11.6, -8.6, 6.0), (12.0, -9.0, -1.0), (8.2, -10.6, -9.0)]}[raca], cab, 0.8, 3)
    G('marca_tronco')
    y = {'andarilho': 0, 'escamado': -0.5, 'casco': -1.0}[raca]
    risco('mt', [(-11, -9.4, 42), (-7.4, -9.6, 34), (-3.6, -9.4, 27.6)] if casco else [(-9.4, -7.4 + y, 42.6), (-4.6, -8.7 + y, 36), (2.6, -8.0 + y, 28.6), (8.6, -6.4 + y, 21)], tr, 0.95, 5)
    G('marca_braco')
    k = 1.12 if casco else 1.0
    risco('mb', [(1.2, -5.3 * k, -6.5), (3.7 * k, -4.3 * k, -11), (4.9 * k, -1.6, -16)], J['ombro_esq'] if LADOS[0][1] > 0 else J['ombro_dir'], 0.8, 3, (0.7, 0.7, 0.3))
    for lado, s in LADOS:
        G('marca_perna_' + ('e' if lado == 'esq' else 'd'))
        yy = -1.4 if casco else -0.6 if raca == 'escamado' else 0
        risco('mp_' + lado, [(2.8 * s, -4.3 + yy, -4.5), (0.4 * s, -4.8 + yy, -10), (-1.6 * s, -4.2 + yy, -18)], J['joelho_' + lado], 0.85, 4)
    G('base')


def main():
    raca = sys.argv[1]
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    F.AMOSTRAS[0], F.SS = int(op('amostras', 16)), int(op('ss', 2))
    carga = '--carga' in sys.argv      # as poses de carregar alguém nas costas, em folhas à parte (carga.py)
    if carga:
        import carga as CARGA
        F.QUADROS, F.pose = CARGA.QUADROS, CARGA.pose
    cava = '--cava' in sys.argv        # as poses de cavar com a pá, a picareta e as mãos (cavar.py)
    if cava:
        import cavar as CAVA
        F.QUADROS, F.pose = CAVA.QUADROS, CAVA.pose
    ferido = '--ferido' in sys.argv    # as poses de quem está machucado, uma folha por lugar do corpo (ferido.py)
    pose0 = F.pose
    if ferido:
        import ferido as FE
        FE.RACA[0] = FE.RACA_DE.get(DO_CORPO.get(raca, raca), 'humano')
        F.QUADROS, F.pose = FE.QUADROS, FE.pose
    chao = '--rasteja' in sys.argv     # quem perdeu a perna: arrastar e ir nas costas de alguém (rasteja.py)
    if chao:
        import rasteja as RA
        F.QUADROS, F.pose = RA.QUADROS, RA.pose
    folha = '_carga' if carga else '_cava' if cava else '_rasteja' if chao else ''
    cols = op('colunas').split(',') if op('colunas') else F.QUADROS
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    # a referência: onde a mão do boneco de sempre fica (as armas foram desenhadas para ela)
    N.limpa()
    F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    F.COR.clear()
    F.COR.update(CORES[raca])
    F.COR.update({c: v for c, v in roupas3.CORES.items() if c not in F.COR})
    F.refaz_paleta()
    F.MANCHAS.clear()
    if DO_CORPO.get(raca, raca) == 'escamado':
        F.MANCHAS['pele'] = (0.30, [(0.0, 'escamas'), (0.40, 'pele')])
    if DO_CORPO.get(raca, raca) == 'casco':
        F.MANCHAS['pele'] = (0.16, [(0.0, 'ferrugem_casco'), (0.30, 'pele')])
        F.METAL.update({'pele', 'chapa', 'cobre'})
        F.SEM_TONS.update({'olho_casco', 'olho_casco_claro'})
    F.METAL.update({'ferro', 'ferro_claro'})
    J = {}
    G('base')
    CORPOS[raca](J)
    raca_roupa = DO_CORPO.get(raca, raca)
    roupas(J, raca_roupa)
    pedido = op('junta') or op('camadas')
    roupas2.veste(J, raca_roupa, pedido and pedido.split(','))
    roupas3.veste(J, raca_roupa, pedido and pedido.split(','))
    marcas(J, raca_roupa)
    F.animar(J)
    if ferido:
        for i, q in enumerate(F.QUADROS):
            if 'cauda' in J:
                FE.cauda(J, q)
                J['cauda'].keyframe_insert('rotation_euler', frame=i + 1)
        passos = FE.passos(J, FE.TIPOS)
    elif chao:
        for i, q in enumerate(F.QUADROS):
            if 'cauda' in J:
                RA.cauda(J, q)
                J['cauda'].keyframe_insert('rotation_euler', frame=i + 1)
    elif 'cauda' in J:      # a cauda balança com o passo
        for i, q in enumerate(F.QUADROS):
            a = math.sin(2 * math.pi * (int(q[-1]) - 1) / 8) if q[:5] in ('passo', 'corre') else 0
            J['cauda'].rotation_euler = (r(-138 + (10 if q.startswith('corre') else 0)), 0, r(13 * a))
            J['cauda'].keyframe_insert('rotation_euler', frame=i + 1)
    F.cena()
    F.enquadra(*QUADRO)
    if ferido or chao:      # onde a mão da arma fica com o boneco parado (a arma do jogo foi desenhada para lá)
        pose0(J, 'parado')
        from bpy_extras.object_utils import world_to_camera_view
        MAO0 = {}
        for dn, ang in F.DIRS:
            J['raiz'].rotation_euler = (0, 0, r(ang))
            bpy.context.view_layer.update()
            p = world_to_camera_view(bpy.context.scene, bpy.context.scene.camera, J['punho_dir'].matrix_world @ Vector((0, 0, -5)))
            MAO0[dn] = (p.x * F.FW - F.OX, (1 - p.y) * F.FH - F.OY)
    anc = N.medidas(J, N.posiciona, F.QUADROS)
    for d in anc:
        for q in anc[d]:
            m, m0 = anc[d][q]['mao'], MAO0[d] if ferido or chao else (0, 0)
            anc[d][q]['mao'] = [round(m[0] - m0[0]), round(m[1] - m0[1])] if ferido or chao else [0, 0]      # o esqueleto é o mesmo: a mão já está onde a arma espera
    N.adensa(QUADRO)
    sc = bpy.context.scene
    malhas = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials]
    grupo = lambda o: o.get('g', '') or 'base'
    pai = lambda o: o.parent.name.split('.')[0] if o.parent else ''
    tronco = lambda o: pai(o) == 'tronco' and not o.name.startswith(('pesco', 'pesc_', 'dorso', 'tendao', 'mang_'))
    ombro = lambda o: o.name.startswith(('delt_', 'esc_o_'))
    perna = lambda o: pai(o).startswith(('coxa', 'joelho')) or pai(o) == 'pelve' and not o.name.startswith('cauda')
    # o que cada peça cobre do corpo: essas partes não abrem buraco nela, senão a pele vazaria no pano
    COBRE = {'trapo': lambda o: pai(o) == 'pelve' and not o.name.startswith('cauda'), 'calca': perna, 'grevas': perna,
             'botas': lambda o: pai(o).startswith('tornozelo') and not o.name.startswith('esporao'), 'camisa': lambda o: tronco(o) or ombro(o),
             'colete': tronco, 'placas': lambda o: tronco(o) or ombro(o)}
    COBRE['botasAltas'] = lambda o: COBRE['botas'](o) or o.name.startswith(('canela', 'panturrilha', 'esc_k'))
    COBRE['jaqueta'] = COBRE['tunica'] = COBRE['sobretudo'] = lambda o: tronco(o) or pai(o).startswith(('ombro', 'cotovelo')) and not o.name.startswith(('algema', 'faixa', 'esporao'))
    COBRE['poncho'] = lambda o: tronco(o) or o.name.startswith('dorso') or pai(o).startswith('ombro') and not o.name.startswith(('algema', 'faixa', 'esporao'))
    COBRE['muda'] = COBRE['criado'] = COBRE['jaqueta']
    COBRE['botasFeltro'] = COBRE['botasLastro'] = COBRE['botas']
    COBRE['mantoLuas'], COBRE['aventalForja'], COBRE['couroVelho'], COBRE['botasVento'], COBRE['perneira'] = COBRE['poncho'], COBRE['placas'], COBRE['jaqueta'], COBRE['botasAltas'], perna
    ATRAS = {'mochila': ('camisa', 'topo'), 'armacao': ('camisa', 'topo'), 'odre': ('camisa', 'topo')}      # o que também fica na frente da peça
    pedidas = (op('junta') or op('camadas') or ','.join(CAMADAS)).split(',')
    ficam = {'base', *pedidas, *(g for c in pedidas for g in ATRAS.get(c, ()))}
    for o in [o for o in malhas if grupo(o) not in ficam]:
        malhas.remove(o)
        bpy.data.objects.remove(o)
    malhas = N.funde(malhas, lambda o: (grupo(o), grupo(o) == 'base' and tuple(sorted(c for c in COBRE if COBRE[c](o)))))
    orig = {o.name: o.data.materials[0] for o in malhas}
    hold = bpy.data.materials.new('_buraco')
    hold.use_nodes = True
    nt = hold.node_tree
    nt.nodes.clear()
    nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])
    tmp = tempfile.mkdtemp(prefix='rahal_heroi_')

    def separa(cams):
        """Deixa na cena as peças de cams; o corpo vira buraco quando não está entre elas. Uma vez por camada."""
        meus = []
        for o in malhas:
            g = grupo(o)
            dentro, coberto = g in cams, g == 'base' and any(c in cams for c in o['cobre'].split(','))
            fica = (g == 'base' and not coberto) or any(g in ATRAS.get(c, ()) for c in cams)
            o.hide_render = coberto or not (dentro or fica)
            o.data.materials[0] = orig[o.name] if dentro else hold
            if dentro and not coberto:
                meus.append(o)
        return meus

    def tira(meus):
        F.recorte(meus)
        b = os.path.join(tmp, 'x%d' % os.getpid())
        for qual in ('luz', 'cor', 'prof'):
            F.render('%s_%s.png' % (b, qual), qual)
        im = F.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
        ys, xs = np.nonzero(im[..., 3])
        if not len(xs):
            return None
        x0, y0 = int(xs.min()), int(ys.min())
        return x0, y0, im[y0:ys.max() + 1, x0:xs.max() + 1]

    listas = [op('junta').split(',')] if op('junta') else [[c] for c in (op('camadas').split(',') if op('camadas') else CAMADAS)]
    for cams in listas:
        pecas, meus = {}, separa(cams)
        for dnome, ang in dirs:
            li = [d[0] for d in F.DIRS].index(dnome)
            for q in cols:
                if q == 'caido' and li:
                    continue      # deitado só tem um desenho
                N.posiciona(J, q, ang)
                im = tira(meus)
                if im:
                    pecas['%d,%d' % (li, F.QUADROS.index(q))] = im
        if ferido and not op('previa'):      # uma folha por lugar machucado: andarilho_<camada>_manca.png...
            for g in dict.fromkeys(FE.GRUPO.values()):
                doG = {k: p for k, p in pecas.items() if FE.GRUPO[F.QUADROS[int(k.split(',')[1])][:-1]] == g}
                if not doG:
                    continue
                ini = min(i for i, q in enumerate(F.QUADROS) if FE.GRUPO[q[:-1]] == g)
                doG = {'%s,%d' % (k.split(',')[0], int(k.split(',')[1]) - ini): p for k, p in doG.items()}
                fim = os.path.join(SAIDA, '%s_%s_%s' % (raca, cams[0], g))
                pos = FE.salva(doG, fim, [])
                with open(fim + '.json', 'w') as f:
                    json.dump({'quadros': pos}, f, separators=(',', ':'))
            continue
        N.guarda(pecas, op('previa') or os.path.join(SAIDA, '%s_%s%s' % (raca, cams[0], folha)), F.QUADROS)
    if ferido and not op('previa'):
        for g in ('manca', 'braco', 'costela', 'tonto'):
            cs = [q for q in F.QUADROS if FE.GRUPO[q[:-1]] == g]
            with open(os.path.join(SAIDA, '%s_%s.json' % (raca, g)), 'w') as f:
                json.dump({'ancoras': {d: {q: anc[d][q] for q in cs} for d in anc}, 'colunas': cs, 'passos': {t: v for t, v in passos.items() if FE.GRUPO[t] == g}}, f, separators=(',', ':'))
    elif not op('previa'):
        pal = {k: ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in F.PALETA[i]] for i, k in enumerate(F.NOMES)}
        with open(os.path.join(SAIDA, raca + folha + '.json'), 'w') as f:
            json.dump({'ancoras': anc, 'colunas': F.QUADROS, 'linhas': [d[0] for d in F.DIRS], 'pes': [F.OX, F.OY], 'dens': N.D, 'paleta': pal}, f, separators=(',', ':'))


if __name__ == '__main__':
    main()
