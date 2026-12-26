"""Rahal: o resto do elenco com cara própria. Mesmo jeito do gente.py (que tem os quatro primeiros e as ferramentas).

    python3 experimentos/sprite-detalhado/gente2.py tonha                    # folha inteira em mvp-deserto/arte/gente/
    python3 experimentos/sprite-detalhado/gente2.py tonha --previa=/tmp/x    # só parado e um passo, para olhar
"""
import math
import os
import random
import sys

import bpy  # noqa: F401  (tem que vir antes do bmesh)
import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
from gente import ANDA, BASE, LADOS, F, anel, bola, bota, braco, caixa, dobra_pernas, em_pe, em_volta, fio, franja, junta, malha, mao, mechas, pano, pontos, r, rosto, tubo, vazio  # noqa: E402


# ---------- pedaços que se repetem, com medidas diferentes para cada pessoa ----------
def pernas(J, k=1.0, calca='calca', bk=1.0, cano=13, **kb):
    for lado, s in LADOS:
        cx, jo = J['coxa_' + lado], J['joelho_' + lado]
        tubo('coxa_' + lado, 8.0 * k, 6.8 * k, F.COXA + 2, (0, 0, 1), calca, cx, dobra=0.9)
        bola('joelho_' + lado, 6.9 * k, (0, -0.4, 0), calca, jo)
        tubo('canela_' + lado, 6.7 * k, 6.2 * k, F.CANELA - cano + 3, (0, 0, 0), calca, jo, dobra=0.8)
        bota(J, lado, s, k=bk, cano=cano, **kb)


def quadril(J, w=24, d=15, cinto='couro_escuro', z=10):
    caixa('quadril', (w, d, 15), (0, 0, 2), 'calca', J['pelve'], 5, dobra=0.6)
    if cinto:
        c = tubo('cinto', w * 0.55, w * 0.55, 4.2, (0, 0, z), cinto, J['pelve'], lados=30)
        c.scale = (1, d / w * 1.12, 1)
        caixa('cinto_fiv', (5, 1.6, 4.4), (0, -d * 0.62, z - 2), 'metal', J['pelve'], 0.5)


def bracos(J, k=1.0, manga='longa', mat='camisa', dobra_mat='camisa_clara', mk=1.0, fechada=False, garras=None, pele='pele'):
    for lado, s in LADOS:
        om, co, pu = J['ombro_' + lado], J['cotovelo_' + lado], J['punho_' + lado]
        comp = -co.location.z
        ante = -pu.location.z
        bola('ombro_' + lado, 7.0 * k, (0, 0, -1), mat, om)
        if manga == 'curta':
            tubo('manga_' + lado, 7.0 * k, 7.4 * k, comp * 0.55, (0, 0, 0), mat, om, dobra=0.7)
            tubo('braco_' + lado, 5.0 * k, 4.6 * k, comp, (0, 0, 0), pele, om)
        else:
            tubo('manga_' + lado, 6.8 * k, 6.4 * k, comp, (0, 0, 0), mat, om, dobra=0.9)
        if manga == 'longa':
            bola('cotovelo_' + lado, 6.0 * k, (0, 0, 0), mat, co)
            tubo('manga2_' + lado, 6.0 * k, 5.2 * k, ante - 3, (0, 0, 0), mat, co, dobra=0.8)
            anel('punho_b_' + lado, 5.0 * k, 1.2, (0, 0, -ante + 3), dobra_mat, co)
        elif manga == 'larga':
            bola('cotovelo_' + lado, 6.2 * k, (0, 0, 0), mat, co)
            pano('manga2_' + lado, 5.8 * k, 8.4 * k, ante, mat, co, ach=0.95, pregas=5, fundo=0.8)
            pano('manga2b_' + lado, 8.2 * k, 8.8 * k, 2.6, dobra_mat, co, (0, 0, -ante + 1.6), ach=0.95)
        else:
            if manga == 'dobrada':
                anel('manga_v_' + lado, 5.9 * k, 1.9, (0, 0, -comp + 1), dobra_mat, om)
            bola('cotovelo_' + lado, 4.6 * k, (0, 0, 0), pele, co)
            tubo('antebraco_' + lado, 4.8 * k, 3.4 * k, ante, (0, 0, 0), pele, co)
        mao(lado, s, pu, mk, fechada=fechada, mat=pele, garras=garras)


def gola(tr, w=5.4, z=41, mat='camisa_clara', y=-8.6, ab=18, decote=(8, 12), pele='pele'):
    if decote:
        caixa('peito', (decote[0], 2.0, decote[1]), (0, y + 0.6, z - 1), pele, tr, 1.6)
    for s in (-1, 1):
        caixa('gola_%d' % s, (4.6, 2.2, 12), (w * s, y, z), mat, tr, 1.0, rot=(0, r(-ab * s), 0))
        caixa('gola_t_%d' % s, (3.4, 12, 4), ((w + 2) * s, 0, z + 5.6), mat, tr, 1.2, rot=(0, r(-16 * s), 0))


def chapeu(cab, mat='chapeu', faixa='couro_escuro', aba=25, copa=(12.6, 14.6, 12), cai=4, pregas=2, onda=1.8, z=9.5, ang=0):
    ch = vazio('chapeu', (0, 0.6, z), cab, (r(ang), 0, 0))
    pano('ch_aba', copa[1] - 1, aba, cai, mat, ch, (0, 0, 1.4), ach=0.95, pregas=pregas, fundo=onda)
    pano('ch_aba_b', copa[1] - 1, aba - 0.6, cai, faixa, ch, (0, 0, 0.0), ach=0.95, pregas=pregas, fundo=onda)
    tubo('ch_copa', copa[0], copa[1], copa[2], (0, 0, copa[2] + 0.6), mat, ch, lados=30, dobra=0.7)
    bola('ch_topo', copa[0], (0, 0, copa[2]), mat, ch, esc=(1, 1, 0.3), seg=26)
    for s in (-1, 1):
        bola('ch_amassado_%d' % s, 4.4, (4.6 * s, -4.4, copa[2] + 1.6), mat, ch, esc=(0.7, 1.7, 0.7))
    tubo('ch_faixa', copa[1] + 0.35, copa[1] + 0.5, 3.6, (0, 0, 4.4), faixa, ch, lados=30)
    return ch


def barba(cab, comp=6, larg=1.15, mats=('cabelo', 'cabelo_claro', 'cabelo_escuro'), n=19, semente=5, volume=8.8, bigode=True):
    bola('barba', volume, (0, -4.6, -9.2 - comp * 0.12), mats[0], cab, esc=(larg, 0.98, 0.8 + comp * 0.02), seg=24)
    rnd = random.Random(semente)
    for volta in range(2):
        for k in range(n):
            a = -104 + 208 * k / (n - 1)
            x, y = em_volta(11.4 - volta * 2.4, a)
            q = comp * (0.45 + 0.55 * math.cos(r(a) * 0.8)) * rnd.uniform(0.8, 1.1)
            top = (x, y - 1.8, -5.5 - 4.5 * math.cos(r(a)) - volta * 1.6)
            fio('barba_%d%d' % (volta, k), [top, (x * 0.95, y - 3.0, top[2] - q * 0.55), (x * 0.72 + rnd.uniform(-0.8, 0.8), y - 2.0, top[2] - q)], 1.25, mats[(k + volta) % len(mats)], cab)
    if bigode:
        for s in (-1, 1):
            caixa('bigode_%d' % s, (5.4, 1.8, 2.2), (2.8 * s, -13.2, -6.1), mats[1], cab, 0.8, rot=(0, r(20 * s), r(10 * s)))
            caixa('costeleta_%d' % s, (2.0, 5, 11), (12.4 * s, -2.4, -1.6), mats[0], cab, 0.7)


def cabelao(cab, mats, comp=26, n=16, de=70, semente=3, raio=12.8, solto=2.0, grossura=1.5, topo=2.0):
    """Cabelo comprido caindo dos lados e atrás. de: a partir de quantos graus da frente ele começa."""
    rnd = random.Random(semente)
    for k in range(n):
        g = de + (360 - 2 * de) * k / (n - 1)
        x, y = em_volta(raio, g)
        q = comp * rnd.uniform(0.78, 1.08)
        dx, dy = em_volta(solto, g)
        fio('longo%d' % k, [(x * 0.9, y * 0.9 + 0.6, topo + 7), (x * 1.08, y * 1.08 + 0.6, topo - 2), (x * 1.05 + dx, y * 1.05 + dy, topo - q * 0.55), (x + dx * 1.2 + rnd.uniform(-1, 1), y + dy, topo - q)],
            grossura * rnd.uniform(0.85, 1.2), mats[k % len(mats)], cab)


def saia(J, r0=12, r1=21, ach=0.8, pregas=11, fundo=1.4, mat='saia', faixas=(), rasgo=0.0, z=9):
    sa = J['saia'] = vazio('saia', (0, 0, z), J['pelve'])
    alt = F.TORNOZELO + F.COXA + F.CANELA + z - 4
    pano('saia', r0, r1, alt, mat, sa, ach=ach, pregas=pregas, fundo=fundo, rasgo=rasgo)
    tubo('saia_tampa', r0 * 0.97, r0 * 0.62, 4, (0, 0, 0.5), mat, sa, lados=30).scale = (1, ach, 1)   # fecha a cintura quando o tronco se inclina
    f = tubo('saia_forro', r1 * 0.88, r1 * 0.88, 0.8, (0, 0, -alt * 0.90), mat, sa, lados=36)
    f.scale = (1, ach, 1)
    for k, (t, m, w) in enumerate(faixas):
        rr = r0 + (r1 - r0) * t ** 0.85
        pano('saia_faixa%d' % k, rr + 0.5, rr + 0.9, w, m, sa, (0, 0, -alt * t), ach=ach, pregas=pregas, fundo=fundo * t)
    for lado, s in LADOS:
        tubo('perna_' + lado, 5, 4, F.CANELA, (0, 0, 0), 'pele', J['joelho_' + lado])
        tubo('coxa_' + lado, 6, 5, F.COXA, (0, 0, 0), mat, J['coxa_' + lado])
        caixa('pe_' + lado, (8.6, 17, 6.5), (0, -4, -6), 'bota', J['tornozelo_' + lado], 2.4)
        caixa('sola_' + lado, (9.2, 18.5, 2), (0, -4.2, -9), 'sola', J['tornozelo_' + lado], 0.8)
    return sa, alt


def cone(nome, r1, r2, comp, mat, pai, loc, rot, lados=5, liso=False):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=lados, radius1=r1, radius2=r2, depth=comp)
    return malha(nome, bm, mat, pai, loc, rot, liso=liso)


def lagarto(J, tr, cab, foc=1.0, crista=None, olho='olho_reptil', chifres=False, cilios=False, grosso=1.0):
    """Cabeça, pescoço e cauda de Escamado. crista: None, 'espinhos' ou 'nuca'."""
    pc = vazio('pescoco', (0, 0.5, 44), tr, (r(12), 0, 0))
    tubo('pescoco', 5.8 * grosso, 7.6 * grosso, 30, (0, 0, 30), 'pele', pc)
    for k in range(5):
        bola('papada%d' % k, (5.0 - k * 0.25) * grosso, (0, -2.6, 5 + k * 5), 'ventre', pc, esc=(0.95, 0.85, 0.5))
    bola('cranio', 12.2, (0, 2, 1), 'pele', cab, esc=(1.02, 1.16, 0.98), seg=30)
    bola('focinho', 8.0, (0, -8 - 3.5 * foc, -3.2), 'pele', cab, esc=(0.95, 0.9 + 0.6 * foc, 0.72), seg=26)
    bola('mandibula', 7.0, (0, -6 - 2.4 * foc, -8.2), 'ventre', cab, esc=(1.08, 0.95 + 0.55 * foc, 0.46), seg=24)
    caixa('boca', (13.6, 10 + 8 * foc, 1.0), (0, -7.4 - 4 * foc, -6.7), 'boca', cab, 0.4)
    ponta = -8 - 3.5 * foc - 8.0 * (0.9 + 0.6 * foc)
    for s in (-1, 1):
        bola('narina_%d' % s, 1.0, (2.5 * s, ponta + 1.2, -1.6), 'olho', cab)
        bola('orbita_%d' % s, 4.5, (7.6 * s, -7.4, 4.6), 'escamas', cab, esc=(0.95, 1.05, 0.95))
        bola('olho_%d' % s, 3.7, (8.0 * s, -9.5, 4.8), olho, cab, esc=(0.95, 1.0, 0.95))
        caixa('pupila_%d' % s, (1.2, 1.6, 4.6), (9.0 * s, -12.5, 4.8), 'olho', cab, 0.2, rot=(0, 0, r(35 * s)))
        bola('olho_br_%d' % s, 0.6, (7.8 * s, -13.1, 6.2), 'olho_branco', cab, seg=8)
        caixa('palpebra_%d' % s, (7.2, 8, 1.6), (8.2 * s, -7.2, 8.8), 'olho' if cilios else 'escamas', cab, 0.8, rot=(r(8), r((-12 if not cilios else 14) * s), 0))
        for k in range(4):
            bola('esc_f_%d%d' % (s, k), 1.6 + k * 0.2, (4.4 * s + k * 1.1 * s, ponta + 4 + k * 3.8, 0.8 + k * 0.5), 'escamas', cab, esc=(0.9, 1.2, 0.6), seg=10)
        if chifres:
            cone('chifre_%d' % s, 2.8, 0.4, 14, 'garra', cab, (8.0 * s, 8, 12), (r(-58), r(16 * s), 0), 9)
    if crista == 'espinhos':
        for k in range(9):
            a = r(-24 + k * 19)
            cone('cr%d' % k, 2.2, 0.2, 11 - abs(k - 3) * 0.9, 'crista' if k % 2 else 'crista_clara', cab, (0, 2 + math.sin(a) * 15.5, 1 + math.cos(a) * 15.0), (-a - r(22), 0, 0))
    if crista == 'nuca':
        for s in (-1, 1):
            for k in range(5):
                o = cone('leque_%d%d' % (s, k), 3.2, 0.3, 15 - k * 1.6, 'crista' if k % 2 else 'crista_clara', cab, (13.6 * s, 7, 8 - k * 4.4), (r(-52), r((30 + k * 21) * s), 0), 4)
                o.scale = (1, 0.42, 1)
    jt = J['cauda'] = vazio('cauda0', (0, 8, 0), J['pelve'], (r(-138), 0, 0))
    for k, (comp, raio, curva) in enumerate(((17, 6.4, 9), (17, 5.2, 10), (16, 4.0, 13), (15, 2.9, 17), (13, 1.8, 18))):
        tubo('cauda_%d' % k, raio * 0.8 * grosso, raio * grosso, comp + 1.5, (0, 0, comp + 1), 'pele', jt, lados=14)
        anel('cauda_an%d' % k, raio * 0.92 * grosso, 0.8, (0, 0, comp * 0.5), 'escamas', jt)
        if crista:
            cone('cauda_esp%d' % k, 1.7, 0.1, 5.4 - k * 0.6, 'crista', jt, (0, raio * 0.9 + 1, comp * 0.5), (r(-70), 0, 0), 4)
        jt = vazio('cauda_j%d' % k, (0, 0, comp), jt, (r(curva), 0, 0))


def pes_lagarto(J, calca='calca', k=1.0, ate=17):
    for lado, s in LADOS:
        cx, jo, to = J['coxa_' + lado], J['joelho_' + lado], J['tornozelo_' + lado]
        tubo('coxa_' + lado, 7.6 * k, 6.4 * k, F.COXA + 2, (0, 0, 1), calca, cx, dobra=0.9)
        bola('joelho_' + lado, 6.6 * k, (0, -0.4, 0), calca, jo)
        tubo('canela_c_' + lado, 6.5 * k, 6.8 * k, ate, (0, 0, 0), calca, jo, dobra=0.8)
        tubo('canela_' + lado, 5.0, 3.8, F.CANELA, (0, 0, 0), 'pele', jo)
        for q in range(3):
            bola('esc_can_%s%d' % (lado, q), 3.0, (0, -3.2, -21 - q * 4.4), 'escamas', jo, esc=(1.1, 0.5, 0.7))
        caixa('pe_' + lado, (9, 13, 6), (0, -3, -6), 'pele', to, 2.6)
        for q, dx in enumerate((-3.8, 0, 3.8)):
            bola('dedao_%s%d' % (lado, q), 2.5, (dx, -11 - (q == 1) * 1.6, -7.0), 'pele', to, esc=(0.95, 1.9, 0.8))
            bola('unha_%s%d' % (lado, q), 1.3, (dx, -16 - (q == 1) * 1.6, -7.6), 'garra', to, esc=(0.9, 1.7, 0.8))


# ---------- Zuleica: mecânica, rabo de cavalo alto, camisa cor de vinho, suspensório, cinto de ferramentas, chave na mão ----------
def zuleica(J):
    pel, tr, cab = junta(J, dict(coxa=36, canela=33, quadril=8.4, ombro=14.6, ombro_z=38.5, cab_z=67))
    quadril(J, 24, 15)
    pernas(J, 1.0, cano=16)
    caixa('camisa', (23, 14.5, 36), (0, 0, 25), 'camisa', tr, 7, dobra=0.9)
    bola('busto', 9.4, (0, -4.6, 30), 'camisa', tr, esc=(1.22, 0.75, 0.7))
    gola(tr, 5.2, 41, y=-8.0, decote=(7, 10))
    tubo('pescoco', 4.4, 4.8, 11, (0, 0.4, 53), 'pele', tr)
    fio('cordao', [(-4.6, -4.6, 47), (-3, -8.6, 41), (0, -10.2, 36.5), (3, -8.6, 41), (4.6, -4.6, 47)], 0.5, 'couro_escuro', tr)
    for s in (-1, 1):
        caixa('susp_%d' % s, (3.0, 1.6, 31), (7.4 * s, -9.6, 25), 'couro', tr, 0.5, rot=(r(3), r(3 * s), 0))
        caixa('susp_o_%d' % s, (3.0, 15, 1.6), (8.0 * s, 0, 43.6), 'couro', tr, 0.5)
        caixa('susp_c_%d' % s, (3.0, 1.6, 34), (3.4 * s, 8.0, 26), 'couro', tr, 0.5, rot=(0, r(14 * s), 0))
        caixa('susp_f_%d' % s, (4.4, 1.8, 3.6), (7.8 * s, -10.6, 18), 'metal', tr, 0.4)
    for k, (g, h) in enumerate(((-52, 9), (-26, 7), (30, 8), (62, 10), (105, 9), (-105, 9))):   # bolsos com ferramentas
        x, y = em_volta(14.8, g, 0.7)
        caixa('bolso%d' % k, (7, 4, h), (x, y, 3), 'couro', pel, 1.2, rot=(0, 0, r(g)))
        tubo('fer%d' % k, 0.9, 0.9, 8, (x, y, 13), 'metal' if k % 2 else 'madeira', pel, lados=8)
    caixa('graxa', (5, 1.0, 6), (-4, -7.4, -18), 'graxa', J['coxa_dir'], 0.4, rot=(0, r(20), 0))
    bracos(J, 0.86, 'dobrada', mk=0.92, fechada=True)
    ch = vazio('chave', (0, -4, -5.6), J['punho_dir'], (r(84), 0, 0))
    caixa('ch_cabo', (2.0, 2.4, 22), (0, 0, 8), 'metal', ch, 0.6)
    caixa('ch_boca', (3.0, 7.4, 5), (0, 0, 20), 'metal', ch, 1.0)
    caixa('ch_vao', (3.4, 3.0, 4), (0, 0, 22.4), 'graxa', ch, 0.2)
    rosto(cab, sobr=1.25, sobr_ang=-9, boca='seria', nariz=0.95, queixo=(1.0, 0.95, 0.82))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    mechas(cab, mts, 4, raio=13.7, comp=1.05, fluxo=(0, 1.0, 0.45), linha=-1.5, frente=False)
    franja(cab, mts, 6, n=9, baixo=7.5, lado=5)
    for s in (-1, 1):
        fio('solta_%d' % s, [(9 * s, -10, 10), (12.4 * s, -9.4, 3), (12.2 * s, -9.6, -6), (13.6 * s, -9, -12)], 0.9, 'cabelo', cab)
    anel('rabo_an', 3.4, 1.4, (0, 14.4, 12), 'pano', cab, rot=(r(-50), 0, 0))
    for k in range(9):
        a = r(k * 40)
        fio('rabo%d' % k, [(math.cos(a) * 1.6, 14.5, 12 + math.sin(a)), (math.cos(a) * 4.4, 21, 14 + math.sin(a) * 3), (math.cos(a) * 5.0, 24, 2 + math.sin(a) * 3), (math.cos(a) * 2.2, 22, -14 - (k % 3) * 3)], 2.1, mts[k % 3], cab)


# ---------- Mestre Ruço: armeiro grisalho, avental pesado de couro, braços queimados, óculos na testa ----------
def ruco(J):
    pel, tr, cab = junta(J, dict(coxa=34, canela=32, quadril=9.6, ombro=20.5, ombro_z=39, cab_z=67))
    quadril(J, 29, 19)
    pernas(J, 1.14, bk=1.1, cano=15, cadarco=False)
    caixa('camisa', (35, 21, 38), (0, 0.4, 26), 'camisa', tr, 9, dobra=1.0)
    bola('trapezio', 13, (0, 2, 42), 'camisa', tr, esc=(1.2, 0.72, 0.5))
    gola(tr, 6.4, 42, y=-11.2, decote=(8, 9))
    tubo('pescoco', 6.6, 7.4, 10, (0, 0.5, 54), 'pele', tr)
    caixa('av_peito', (24, 2.8, 25), (0, -12.4, 23), 'avental', tr, 1.2, dobra=0.4)
    caixa('av_bolso_p', (11, 1.8, 8), (3, -14.2, 24), 'avental_claro', tr, 0.8)
    for k in range(3):
        tubo('lima%d' % k, 0.9, 0.9, 8, (0.2 + k * 2.8, -14.4, 32 + k), 'metal' if k != 1 else 'madeira', tr, lados=8)
    for s in (-1, 1):
        caixa('av_alca_%d' % s, (4.2, 1.8, 15), (9.4 * s, -10.8, 39), 'couro_escuro', tr, 0.5, rot=(r(-14), r(5 * s), 0))
        caixa('av_fiv_%d' % s, (5.2, 2, 4), (9.8 * s, -13.6, 34), 'metal', tr, 0.5)
        caixa('av_cos_%d' % s, (4.2, 1.8, 40), (0, 11.4, 28), 'couro_escuro', tr, 0.5, rot=(0, r(30 * s), 0))
        caixa('av_omb_%d' % s, (4.2, 20, 1.8), (9.6 * s, 0.2, 46.2), 'couro_escuro', tr, 0.5)
    av = J['avental'] = vazio('avental', (0, -11.6, 9), pel)
    for s in (-1, 1):      # avental rachado no meio, para andar
        caixa('av_saia_%d' % s, (15, 2.8, 48), (7.8 * s, -1.4, -19), 'avental', av, 1.2, dobra=0.7, rot=(0, r(-2 * s), 0))
        pontos('av_c_%d' % s, (1.6 * s, -3.2, 3), (1.6 * s, -3.2, -40), 9, 'costura', av, tam=(0.9, 0.9, 1.6))
    caixa('av_queima', (7, 1, 9), (-8, -3.0, -30), 'fuligem', av, 0.8, rot=(0, r(20), 0))
    bracos(J, 1.12, 'dobrada', mk=1.18, fechada=True)
    for lado, s in LADOS:   # queimaduras velhas no antebraço
        for k in range(4):
            bola('queim_%s%d' % (lado, k), 1.7, (3.2 * s, -3.4 + (k % 2) * 2.4, -4 - k * 3.6), 'queimado', J['cotovelo_' + lado], esc=(1.1, 0.8, 1.4))
        tubo('munheq_' + lado, 5.1, 4.8, 5, (0, 0, -14), 'couro_escuro', J['cotovelo_' + lado])
    rosto(cab, sobr=1.6, sobr_ang=-7, nariz=1.25, idade=1, queixo=(1.2, 1.0, 0.9))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    barba(cab, 4.5, 1.2, mts, volume=8.9)
    mechas(cab, mts, 12, comp=1.15, solto=0.3)
    franja(cab, mts, 5, n=11, baixo=8.4, lado=4)
    tira = tubo('oc_tira', 14.6, 14.6, 2.6, (0, 0.4, 9.6), 'couro_escuro', cab, lados=30)
    tira.rotation_euler = (r(8), 0, 0)
    for s in (-1, 1):
        tubo('oc_%d' % s, 4.0, 4.4, 3.4, (4.8 * s, -15.6, 9.6), 'metal', cab, rot=(r(78), 0, 0), lados=18)
        tubo('oc_v_%d' % s, 3.0, 3.0, 0.8, (4.8 * s, -16.0, 9.7), 'vidro', cab, rot=(r(78), 0, 0), lados=16)


# ---------- Tonha: cheia de corpo, lenço na cabeça, pano no ombro, avental de bar, saia ----------
def tonha(J):
    pel, tr, cab = junta(J, dict(coxa=30, canela=28, quadril=9, ombro=17.5, ombro_z=36, cab_z=63.5, braco=23, antebraco=19))
    sa, alt = saia(J, 17, 25, 0.84, 12, 1.5, faixas=((0.93, 'saia_faixa', 4),))
    caixa('av_saia', (25, 2.0, 40), (0, -18.6, -21), 'pano_claro', sa, 0.9, rot=(r(-7), 0, 0), dobra=0.8)
    caixa('av_mancha', (7, 1.0, 5), (5, -21.0, -26), 'vinho', sa, 0.8, rot=(r(-7), r(20), 0))
    caixa('av_bolso', (12, 1.8, 9), (-4, -19.6, -14), 'pano_sujo', sa, 0.8, rot=(r(-7), 0, 0))
    c = tubo('av_cinto', 17.8, 17.8, 3.6, (0, 0, 1.6), 'pano_sujo', sa, lados=30)
    c.scale = (1, 0.86, 1)
    for s in (-1, 1):
        caixa('laco_%d' % s, (7, 2, 4), (4 * s, 15.6, 0), 'pano_claro', sa, 1.2, rot=(0, r(24 * s), 0))
    caixa('camisa', (31, 21, 34), (0, 0, 23), 'camisa', tr, 9.5, dobra=0.9)
    bola('barriga', 14.5, (0, -2, 12), 'camisa', tr, esc=(1.15, 0.86, 0.8))
    bola('busto', 11.4, (0, -5.6, 27), 'camisa', tr, esc=(1.3, 0.8, 0.72))
    gola(tr, 6.0, 38, y=-10.6, decote=(9, 8))
    fio('cordao', [(-5.6, -6, 44), (-3.6, -12.4, 38), (0, -14.6, 33.6), (3.6, -12.4, 38), (5.6, -6, 44)], 0.6, 'ouro', tr)
    bola('ping', 1.6, (0, -15.2, 32.8), 'ouro', tr)
    tubo('pescoco', 5.6, 6.4, 10, (0, 0.4, 50), 'pele', tr)
    caixa('pano_f', (8, 2.0, 24), (-11.5, -11.6, 29), 'pano_claro', tr, 0.8, rot=(r(-8), r(4), 0), dobra=0.7)   # o pano de copo no ombro
    caixa('pano_o', (8, 21, 2.0), (-11.5, 0, 41.6), 'pano_claro', tr, 0.8)
    caixa('pano_c', (8, 2.0, 17), (-11.5, 11.4, 33), 'pano_claro', tr, 0.8, dobra=0.7)
    for z in (20, 24):
        caixa('pano_l%d' % z, (8.4, 2.3, 1.3), (-11.7, -12.4, z), 'saia_faixa', tr, 0.2, rot=(r(-8), r(4), 0))
    bracos(J, 1.08, 'dobrada', mk=0.98, fechada=True)
    anel('pulseira', 4.2, 0.8, (0, 0, -14.5), 'ouro', J['cotovelo_dir'])
    cn = vazio('caneca', (-1, -4.5, -6), J['punho_dir'], (r(80), 0, 0))
    tubo('caneca', 5.2, 4.6, 10.5, (0, 0, 6), 'vidro', cn, lados=18)
    tubo('espuma', 5.0, 5.0, 2.4, (0, 0, 8), 'olho_branco', cn, lados=18)
    anel('caneca_a', 3.0, 0.8, (0, -5.6, 1), 'vidro', cn, rot=(0, r(90), 0))
    rosto(cab, sobr=1.1, sobr_ang=12, boca='mansa', nariz=1.15, idade=0, queixo=(1.22, 1.0, 0.92))
    for s in (-1, 1):
        bola('bochecha_%d' % s, 3.4, (7.0 * s, -8.4, -4.8), 'pele_rosada', cab, esc=(1, 0.7, 0.8))
        anel('brinco_%d' % s, 1.9, 0.5, (13.8 * s, -0.8, -7), 'ouro', cab, rot=(0, r(90), 0))
        fio('mecha_%d' % s, [(10 * s, -9, 7), (12.6 * s, -8, 1), (12.6 * s, -7.6, -5)], 1.3, 'cabelo', cab)
    bola('lenco', 14.7, (0, 1.4, 3.6), 'lenco', cab, esc=(1, 1, 0.98), seg=30)
    pele_testa = tubo('lenco_barra', 14.3, 14.8, 3.2, (0, -0.2, 9.4), 'lenco_claro', cab, lados=30)
    pele_testa.rotation_euler = (r(10), 0, 0)
    for s in (-1, 1):
        caixa('lenco_no_%d' % s, (5, 3, 12), (3.6 * s, 15.6, -5), 'lenco', cab, 1.0, rot=(r(-12), r(-16 * s), 0), dobra=0.6)
    bola('lenco_n', 3.0, (0, 15.6, 1), 'lenco_claro', cab)
    for k in range(5):       # listras do pano, da testa até a nuca
        x = -9.6 + k * 4.8
        zz = lambda y, x=x: 3.6 + 0.98 * math.sqrt(max(1, 15.0 ** 2 - x * x - (y - 1.4) ** 2))
        fio('lenco_l%d' % k, [(x, y, zz(y)) for y in (-10.5, -6, 0, 6, 11)], 0.7, 'lenco_claro' if k % 2 else 'saia_faixa', cab)
    for s in (-1, 1):        # o cabelo repartido que aparece embaixo do lenço
        for k in range(4):
            fio('risca_%d%d' % (s, k), [((0.6 + k * 0.6) * s, -13.6, 8.8 - k * 0.3), ((5 + k) * s, -12.9, 7.6 - k * 0.9), ((10.4 + k * 0.4) * s, -9.6, 5.0 - k * 1.6)], 1.0, 'cabelo' if k % 2 else 'cabelo_claro', cab)


# ---------- Velho Anselmo: curvado e seco, chapelão, barba branca comprida, casacão, bengala torta ----------
def anselmo(J):
    pel, tr, cab = junta(J, dict(coxa=33, canela=30, quadril=7.4, ombro=14.4, ombro_z=36.5, cab_z=63, cab_y=-3))
    quadril(J, 21, 13, None)
    pernas(J, 0.9, cano=12)
    caixa('remendo', (7, 1.6, 8), (0, -6.2, 0), 'remendo', J['joelho_esq'], 0.6, rot=(0, r(-9), 0))
    caixa('camisa', (24, 15, 36), (0, 0, 24), 'camisa', tr, 7, dobra=1.0)
    bola('corcunda', 9, (0, 5, 32), 'casaco', tr, esc=(1.15, 0.6, 0.9))
    mt = J['manto'] = vazio('manto', (0, 0, 43), tr)
    pano('casaco', 13.2, 18.6, 62, 'casaco', mt, ach=0.74, abre=(0, 62), pregas=7, fundo=1.1, rasgo=6, semente=3)
    pano('casaco_barra', 18.0, 18.7, 3, 'casaco_claro', mt, (0, 0, -54), ach=0.74, abre=(0, 62), pregas=7, fundo=1.0)
    for s in (-1, 1):
        caixa('lapela_%d' % s, (5, 2.4, 20), (6.8 * s, -9.4, 34), 'casaco_claro', tr, 1.0, rot=(0, r(-13 * s), 0))
        x, y = em_volta(16.4, 48 * s, 0.76)
        caixa('cas_bolso_%d' % s, (8, 2, 8), (x, y, -31), 'casaco_claro', mt, 0.8, rot=(0, 0, r(48 * s)))
    x, y = em_volta(17, 165, 0.76)
    caixa('cas_rem', (9, 1.6, 9), (x, y, -36), 'remendo', mt, 0.5, rot=(0, r(12), r(165)))
    for k in range(3):
        bola('bot%d' % k, 1.0, (0, -8.6, 28 - k * 6), 'costura', tr, seg=8)
    tubo('pescoco', 4.4, 5, 10, (0, -1, 51), 'pele', tr)
    bracos(J, 0.94, 'longa', 'casaco', 'casaco_claro', mk=0.96, fechada=True)
    bg = J['bengala'] = vazio('bengala', (0, -3, -6), J['punho_dir'])
    fio('beng', [(0, 0, 6), (1.2, 0.4, -10), (-1.0, -0.4, -26), (0.8, 0.2, -42), (0, 0, -54)], 1.7, 'madeira', bg)
    fio('beng_c', [(0, 0, 5), (0, -1, 11), (0, -6, 13), (0, -9.6, 9)], 1.8, 'madeira', bg)
    rosto(cab, sobr=1.5, sobr_ang=13, nariz=1.3, idade=1, queixo=(1.0, 0.95, 0.85), cor_sobr='cabelo_claro')
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    barba(cab, 17, 1.05, mts, volume=8.4)
    cabelao(cab, mts, comp=14, n=14, de=78, topo=2, grossura=1.3)
    chapeu(cab, 'chapeu', 'couro_escuro', aba=24, copa=(12, 14.4, 12), cai=2.4, onda=2.0, z=11.5, ang=-15)


# ---------- Irmã Vela: peregrina de véu lilás comprido, túnica até o chão, o rádio nas mãos ----------
def vela(J):
    pel, tr, cab = junta(J, dict(coxa=35, canela=32, quadril=7, ombro=13, ombro_z=38, cab_z=67, braco=24, antebraco=20))
    sa, alt = saia(J, 11.5, 19, 0.8, 9, 1.8, faixas=((0.95, 'saia_faixa', 3),), rasgo=3)
    fio('cordel', [(em_volta(12.4, g, 0.82)[0], em_volta(12.4, g, 0.82)[1], 1) for g in range(0, 400, 40)], 1.0, 'corda', sa)
    fio('cordel_p', [(4, -11, 0), (5, -13, -12), (4.4, -15, -26)], 0.9, 'corda', sa)
    for z in (-14, -26):
        bola('no%d' % z, 1.6, (4.8, -13 + (z + 12) * 0.14, z), 'corda', sa)
    caixa('camisa', (22, 14, 35), (0, 0, 24), 'camisa', tr, 6.5, dobra=1.0)
    bola('busto', 8.4, (0, -4, 29), 'camisa', tr, esc=(1.15, 0.7, 0.7))
    tubo('pescoco', 4.0, 4.6, 11, (0, 0.4, 53), 'pele', tr)
    pano('gorjeira', 7, 15.5, 12, 'veu', tr, (0, 0.6, 47), ach=0.8, pregas=8, fundo=1.1)
    mt = J['manto'] = vazio('manto', (0, 1.6, 48), tr)
    pano('manto', 10.6, 21, 70, 'veu', mt, ach=0.78, abre=(0, 118), pregas=9, fundo=1.6, rasgo=5, bico=6, semente=4)
    pano('manto_b', 20.2, 21.1, 2.6, 'veu_claro', mt, (0, 0, -63), ach=0.78, abre=(0, 118), pregas=9, fundo=1.5)
    for k, (g, z) in enumerate(((120, -34), (200, -48), (238, -26))):
        x, y = em_volta(18.6, g, 0.78)
        caixa('rem%d' % k, (7, 1.8, 7), (x, y, z), 'remendo', mt, 0.5, rot=(0, r(10), r(g)))
    bracos(J, 0.86, 'larga', dobra_mat='veu_claro', mk=0.84, fechada=True)
    rd = J['radio'] = vazio('radio', (0, -20, 30), tr)
    caixa('radio', (17, 7, 12), (0, 0, 0), 'radio', rd, 1.6)
    caixa('radio_t', (8, 1.2, 8), (-3.4, -3.6, 0), 'radio_escuro', rd, 0.8)
    for k in range(4):
        caixa('radio_g%d' % k, (7, 1.0, 0.7), (-3.4, -4.4, -2.7 + k * 1.8), 'radio', rd, 0.1)
    tubo('radio_d', 2.4, 2.4, 1.6, (4.6, -4.6, 1.6), 'ouro', rd, rot=(r(90), 0, 0), lados=14)
    bola('radio_luz', 0.9, (4.6, -4.0, -3.6), 'luz', rd)
    fio('antena', [(7, 0, 6), (9, 0, 14), (11.5, 0, 23)], 0.5, 'metal', rd)
    rosto(cab, sobr=0.7, sobr_ang=6, boca='seria', nariz=0.82, queixo=(0.92, 0.94, 0.84))
    bola('veu_c', 15.4, (0, 2.8, 2.6), 'veu', cab, esc=(1, 0.98, 1.04), seg=30)
    pano('veu_cai', 13.4, 16.6, 30, 'veu', cab, (0, 2.4, 2), ach=0.94, abre=(0, 104), pregas=7, fundo=1.2)
    for s in (-1, 1):
        fio('veu_borda_%d' % s, [(0, -11.8, 13.2), (8.6 * s, -9.6, 9.6), (12.2 * s, -8.0, -1), (12.6 * s, -8.8, -14), (12.0 * s, -10, -26)], 1.7, 'veu_claro', cab)
        fio('cab_%d' % s, [(1 * s, -12.6, 10.4), (8.4 * s, -10.6, 6.6), (10.8 * s, -9.0, -3)], 1.3, 'cabelo', cab)


# ---------- Dimas, o desertor: moço, cabelo preto revolto, camisa rasgada da Ferrugem, braço queimado e enfaixado ----------
def dimas(J):
    pel, tr, cab = junta(J, dict(coxa=37, canela=34, quadril=8.4, ombro=17.8, ombro_z=40, cab_z=69))
    quadril(J, 25, 15)
    pernas(J, 1.02, cano=20, cadarco=True)
    caixa('camisa', (29, 17, 38), (0, 0, 26), 'camisa', tr, 8, dobra=1.2)
    gola(tr, 6.0, 40, y=-9.2, decote=(9, 17))
    pano('camisa_b', 13.4, 15.2, 12, 'camisa', pel, (0, 0, 13), ach=0.68, pregas=7, fundo=0.8, rasgo=5, abre=(8, 20))
    tubo('pescoco', 5.4, 6.2, 11, (0, 0.5, 54), 'pele', tr)
    for k in range(3):        # rasgos remendados e a marca da farda arrancada
        caixa('rasgo%d' % k, (6.5, 1.2, 1.1), (7.4, -9.6, 27 - k * 3.2), 'pele_funda', tr, 0.2, rot=(0, r(-24), 0))
    caixa('marca', (7, 1.2, 7), (-7.6, -9.4, 31), 'camisa_clara', tr, 0.4, rot=(0, r(45), 0))
    bracos(J, 1.0, 'dobrada', mk=1.04)
    for k in range(6):
        bola('queim%d' % k, 1.6, (2.8 - (k % 2) * 1.4, -3.4 + (k % 3), -3 - k * 2.6), 'queimado', J['cotovelo_dir'], esc=(1.1, 0.9, 1.4))
    for k in range(6):
        anel('fx%d' % k, 4.5 - k * 0.12, 1.25, (0, 0, -3 - k * 2.7), 'pano_claro', J['cotovelo_esq'], rot=(r(9 * (k % 2)), 0, 0))
    bn = vazio('bainha', (13.6, 1, 2), pel, (r(18), r(-4), 0))
    caixa('bainha', (3.4, 6, 30), (0, 0, -10), 'couro_escuro', bn, 1.0)
    caixa('bainha_p', (4, 6.6, 4), (0, 0, -24), 'metal', bn, 0.8)
    caixa('guarda', (4, 12, 2.4), (0, 0, 6.4), 'metal', bn, 0.6)
    tubo('punho_esp', 1.7, 1.7, 9, (0, 0, 15.6), 'couro', bn, lados=10)
    rosto(cab, sobr=1.55, sobr_ang=-13, nariz=1.1, queixo=(1.14, 1.0, 0.92))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    bola('barba_rala', 8.9, (0, -4.9, -8.9), 'barba', cab, esc=(1.16, 1.0, 0.82), seg=24)
    caixa('boca2', (4.4, 1.0, 1.0), (0, -13.6, -8.0), 'boca', cab, 0.2)
    caixa('bigode', (8, 1.2, 1.4), (0, -13.2, -5.9), 'barba', cab, 0.4)
    mechas(cab, mts, 17, comp=1.15, solto=0.34)
    franja(cab, mts, 11, n=13, baixo=5.4, lado=6)


# ---------- Mirela da caravana: chapéu largo de palha, cabelo ruivo solto, camisa azul-petróleo, lenço de cores ----------
def mirela(J):
    pel, tr, cab = junta(J, dict(coxa=38, canela=34, quadril=8.6, ombro=14.4, ombro_z=39, cab_z=68))
    quadril(J, 24, 15)
    pernas(J, 0.96, cano=24, cadarco=False, bk=0.96)
    caixa('camisa', (22, 14, 36), (0, 0, 25), 'camisa', tr, 6.6, dobra=0.9)
    bola('busto', 9.2, (0, -4.6, 30), 'camisa', tr, esc=(1.2, 0.75, 0.7))
    gola(tr, 5.4, 41, y=-8.0, decote=(7, 9))
    pano('camisa_b', 12.0, 15.4, 13, 'camisa', pel, (0, 0, 12), ach=0.74, pregas=8, fundo=1.0)
    c = tubo('cinto2', 13.6, 14, 3.4, (0, 0, 8), 'couro', pel, lados=30)
    c.scale = (1, 0.72, 1)
    caixa('cinto2_f', (5, 1.8, 4.6), (0, -10.6, 6.2), 'ouro', pel, 0.6)
    bs = vazio('bolsa', (13.6, -3, -3), pel, (0, 0, r(20)))
    caixa('bolsa', (6.5, 13, 13), (0, 0, 0), 'couro', bs, 2)
    caixa('bolsa_t', (7.4, 13.8, 6.6), (0.3, 0, 4), 'couro_escuro', bs, 1.4)
    tubo('mapa', 2.0, 2.0, 15, (0, 3, 13), 'pano_claro', bs, lados=12, rot=(r(8), 0, 0))
    caixa('tira_f', (3.2, 1.6, 42), (-0.4, -9.8, 27), 'couro', tr, 0.5, rot=(0, r(31), 0))
    tubo('pescoco', 4.2, 4.6, 11, (0, 0.4, 53), 'pele', tr)
    pano('lenco', 6, 12.5, 11, 'lenco', tr, (0, -0.6, 48), ach=0.86, pregas=7, fundo=1.0, bico=-3)
    pano('lenco_l', 9.4, 10.4, 2.0, 'lenco_claro', tr, (0, -0.6, 42.2), ach=0.86, pregas=7, fundo=0.6)
    for s in (-1, 1):
        caixa('lenco_p_%d' % s, (5, 2, 17), (2.6 * s, -11.8, 31), 'lenco' if s > 0 else 'lenco_claro', tr, 0.8, rot=(r(4), r(9 * s), 0), dobra=0.6)
    bracos(J, 0.86, 'dobrada', mk=0.9)
    for k in range(3):
        anel('puls%d' % k, 3.6, 0.6, (0, 0, -13 - k * 1.7), ('ouro', 'lenco', 'couro')[k], J['cotovelo_esq'])
    rosto(cab, sobr=1.0, sobr_ang=10, boca='sorriso', nariz=0.9, queixo=(0.98, 0.95, 0.82))
    for s in (-1, 1):
        for k in range(3):
            caixa('sarda_%d%d' % (s, k), (0.8, 0.8, 0.8), ((5 + k * 1.6) * s, -11.2 + k * 0.7, -3 - (k % 2) * 1.2), 'pele_funda', cab, 0)
        anel('brinco_%d' % s, 1.7, 0.45, (13.8 * s, -0.8, -7), 'ouro', cab, rot=(0, r(90), 0))
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    bola('nuca', 13.8, (0, 2.2, 1), 'cabelo_escuro', cab, esc=(1, 0.95, 1), seg=24)
    cabelao(cab, mts, comp=31, n=22, de=58, topo=2, solto=4, grossura=1.9)
    cabelao(cab, mts, comp=24, n=14, de=100, topo=1, solto=2, grossura=2.0, semente=9)
    franja(cab, mts, 8, n=8, baixo=6, lado=7)
    ch = chapeu(cab, 'chapeu', 'couro', aba=26, copa=(12.2, 14.6, 11), cai=-1.0, onda=3.0, z=11.5, ang=-15)
    bola('ch_pedra', 1.7, (0, -14.8, 2.8), 'camisa_clara', ch)
    fio('ch_pena', [(13, 2, 3), (17, 6, 12), (18, 10, 21)], 1.2, 'lenco', ch)


# ---------- Ishka: Escamada esguia, turbante branco com fita azul comprida, túnica cor de areia, cantis ----------
def ishka(J):
    pel, tr, cab = junta(J, dict(coxa=39, canela=35, quadril=7.4, ombro=13.6, ombro_z=40, cab_z=77, cab_y=-4))
    caixa('quadril', (20, 13, 14), (0, 0, 2), 'calca', pel, 5, dobra=0.6)
    pes_lagarto(J, k=0.92)
    caixa('camisa', (22, 14, 38), (0, 0, 25), 'camisa', tr, 6.5, dobra=1.0)
    pano('tunica', 11.6, 16.4, 34, 'camisa', pel, (0, 0, 14), ach=0.76, pregas=8, fundo=1.1, abre=(0, 34))
    pano('tunica_b', 15.9, 16.6, 2.6, 'fita', pel, (0, 0, -17.6), ach=0.76, pregas=8, fundo=1.1, abre=(0, 34))
    c = tubo('faixa', 12.2, 12.4, 6, (0, 0, 13), 'fita', pel, lados=28, dobra=0.4)
    c.scale = (1, 0.76, 1)
    caixa('ventre', (6.6, 2, 20), (0, -6.9, 34), 'ventre', tr, 1.2)
    gola(tr, 5.4, 41, y=-7.8, decote=None)
    for s in (-1, 1):
        caixa('alca_%d' % s, (2.8, 1.6, 40), (0, -8.8, 26), 'couro', tr, 0.5, rot=(0, r(30 * s), 0))
    for s in (-1, 1):
        ca = vazio('cantil_%d' % s, (13.6 * s, -1, 2), pel)
        tubo('cantil_%d' % s, 6.2, 6.2, 5, (2.4, 0, 0), 'lata', ca, rot=(0, r(90), 0), lados=20)
        anel('cantil_a%d' % s, 6.2, 0.8, (0, 0, 0), 'couro', ca, rot=(0, r(90), 0))
        tubo('cantil_g%d' % s, 1.8, 1.8, 4, (0, 0, 9.4), 'couro_escuro', ca, lados=10)
    bracos(J, 0.82, 'dobrada', mk=0.96, garras='garra')
    lagarto(J, tr, cab, foc=0.72, cilios=True, grosso=0.86)
    tb = vazio('turbante', (0, 3.4, 10), cab, (r(-14), 0, 0))
    bola('tb', 14.2, (0, 0, 3), 'turbante', tb, esc=(1.12, 1.1, 0.82), seg=28)
    for k in range(6):
        anel('tb_v%d' % k, 13.6 - abs(k - 2) * 1.0, 2.6, (0, 0, -3 + k * 2.6), 'turbante' if k != 2 else 'fita', tb, rot=(r(-9 + k * 4), r(12 - k * 5), 0))
    bola('tb_joia', 2.0, (0, -15.2, 2.0), 'ouro', tb, esc=(1.1, 0.6, 1.3))
    for k, m in enumerate(('turbante', 'fita')):
        fio('tb_cai%d' % k, [(9 + k * 2, 10, 0), (13 + k, 13, -12), (12 + k * 2, 13, -28), (14 + k, 11, -44 - k * 5)], 2.3 - k * 0.5, m, tb)


# ---------- Seu Lauro: velho simpático de camisa verde, colete, óculos, chapéu mole, corda no ombro, lampião ----------
def lauro(J):
    pel, tr, cab = junta(J, dict(coxa=32, canela=30, quadril=8.8, ombro=16.4, ombro_z=37, cab_z=64))
    quadril(J, 26, 18)
    pernas(J, 1.0, cano=11)
    caixa('camisa', (29, 18.5, 36), (0, 0, 24), 'camisa', tr, 8.5, dobra=1.0)
    bola('barriga', 13.5, (0, -3, 12), 'camisa', tr, esc=(1.12, 0.82, 0.85))
    pano('colete', 14.6, 17.0, 33, 'colete', tr, (0, 0, 41), ach=0.68, abre=(0, 74), pregas=0, fundo=0)
    for s in (-1, 1):
        caixa('col_borda_%d' % s, (2.2, 2.6, 31), (9.0 * s, -11.6, 24), 'colete_claro', tr, 0.6, rot=(r(4), r(-5 * s), 0))
        caixa('col_bolso_%d' % s, (7, 1.8, 6), (12.0 * s, -10.6, 17), 'colete_claro', tr, 0.6, rot=(0, 0, r(38 * s)))
        caixa('col_o_%d' % s, (6, 15, 2), (10 * s, 0, 43.4), 'colete', tr, 0.8)
    gola(tr, 5.6, 40, y=-9.8, decote=(6, 6))
    for k in range(4):
        bola('bot%d' % k, 1.0, (0, -11.2 - (k > 1) * 1.6, 30 - k * 6), 'costura', tr, seg=8)
    fio('corrente', [(-9, -12.4, 18), (-4, -14.8, 15), (2, -15, 16)], 0.5, 'ouro', tr)
    tubo('pescoco', 5.4, 6, 10, (0, 0.4, 51), 'pele', tr)
    for k in range(4):        # rolo de corda atravessado
        a = 9 * k
        fio('corda%d' % k, [(-13 + k, -7.4, 44), (-3 + k * 1.5, -13.6 - k * 0.3, 27), (11.5 + k * 0.6, -9, 10 - k), (13, 4, 9 - k), (3 + k * 1.5, 12.4 + k * 0.3, 26), (-12 + k, 7.4, 44), (-13 + k, 0, 48), (-13 + k, -7.4, 44)], 1.25, 'corda', tr)
    bracos(J, 1.0, 'dobrada', mk=1.0, fechada=True)
    lp = J['lampiao'] = vazio('lampiao', (0, -3, -10), J['punho_dir'])
    anel('lp_alca', 4.4, 0.6, (0, 0, -1), 'metal', lp, rot=(r(90), 0, 0))
    tubo('lp_topo', 2.4, 4.6, 3, (0, 0, -5), 'metal', lp, lados=14)
    tubo('lp_vidro', 3.9, 3.9, 8, (0, 0, -8), 'luz', lp, lados=14)
    tubo('lp_base', 4.8, 5.2, 3, (0, 0, -16), 'metal', lp, lados=14)
    for g in range(0, 360, 90):
        x, y = em_volta(4.5, g + 45)
        tubo('lp_h%d' % g, 0.45, 0.45, 9, (x, y, -7.6), 'metal', lp, lados=6)
    rosto(cab, sobr=1.4, sobr_ang=15, boca='mansa', nariz=1.35, idade=1, queixo=(1.12, 1.0, 0.88), cor_sobr='cabelo_claro')
    mts = ('cabelo', 'cabelo_claro', 'cabelo_escuro')
    barba(cab, 6, 1.24, mts, volume=9.2, semente=8)
    mechas(cab, mts, 6, comp=1.0, solto=0.35, voltas=(16, 4))
    for s in (-1, 1):
        anel('oculos_%d' % s, 3.2, 0.5, (4.9 * s, -13.8, 0.4), 'ouro', cab, rot=(r(90), 0, r(14 * s)))
    caixa('oc_p', (2.6, 0.7, 0.7), (0, -14.4, 1.0), 'ouro', cab, 0.2)
    chapeu(cab, 'chapeu', 'colete', aba=21, copa=(11.6, 14.4, 13), cai=1.2, onda=1.2, pregas=3, z=11.5, ang=-13)


# ---------- Dona Íris: elegante, coque preto, vestido vermelho florido, fita métrica, tecidos debaixo do braço ----------
def iris(J):
    pel, tr, cab = junta(J, dict(coxa=36, canela=32, quadril=7, ombro=12.6, ombro_z=38.5, cab_z=67.5, braco=24, antebraco=20))
    sa, alt = saia(J, 10.8, 18.6, 0.8, 14, 1.2, faixas=((0.86, 'ouro', 1.4), (0.92, 'saia_faixa', 4)))
    rnd = random.Random(4)
    for k in range(26):      # flores bordadas
        t, g = rnd.uniform(0.25, 0.84), rnd.uniform(0, 360)
        x, y = em_volta(10.8 + 7.8 * t ** 0.85 + 0.9, g, 0.8)
        bola('flor%d' % k, 1.5, (x, y, -alt * t), ('ouro', 'flor', 'saia_faixa')[k % 3], sa, seg=8, esc=(1, 0.6, 1))
    c = tubo('obi', 11.2, 11.0, 9, (0, 0, 7.6), 'saia_faixa', sa, lados=30)
    c.scale = (1, 0.8, 1)
    anel('obi_l', 11.2, 0.8, (0, 0, 3), 'ouro', sa, esc=(1, 0.8, 1))
    for s in (-1, 1):
        caixa('obi_no_%d' % s, (8, 4, 7), (4.6 * s, 11, 4), 'saia_faixa', sa, 1.6, rot=(0, r(18 * s), 0))
    caixa('camisa', (20, 13, 34), (0, 0, 24), 'camisa', tr, 6.2, dobra=0.6)
    bola('busto', 8.6, (0, -4, 29), 'camisa', tr, esc=(1.15, 0.72, 0.7))
    gola(tr, 4.8, 40.5, 'ouro', y=-7.6, ab=26, decote=(7, 9))
    for k in range(7):
        bola('florb%d' % k, 1.4, (-7 + k * 2.4, -9.4 - (k % 2) * 1.2, 24 + (k * 5) % 11), ('ouro', 'flor')[k % 2], tr, seg=8, esc=(1, 0.5, 1))
    tubo('pescoco', 3.7, 4.3, 12, (0, 0.4, 54), 'pele', tr)
    for s in (-1, 1):        # fita métrica pendurada no pescoço
        fio('fita_%d' % s, [(3.8 * s, 3, 49), (5.6 * s, -5, 46), (5.2 * s, -11, 33), (5.6 * s, -11.6, 14 - 6 * (s > 0))], 1.0, 'fita', tr)
    bracos(J, 0.8, 'larga', dobra_mat='ouro', mk=0.8, fechada=True)
    tc = vazio('tecidos', (10.5, 0, 14), tr, (r(16), r(10), 0))     # rolos de tecido debaixo do braço esquerdo dela
    for k, m in enumerate(('tecido1', 'tecido2', 'tecido3')):
        tubo('rolo%d' % k, 3.3, 3.3, 34, (4 + (k % 2) * 4, -4 + k * 5, 17 + k * 2), m, tc, lados=16)
        tubo('rolo_m%d' % k, 1.2, 1.2, 35, (4 + (k % 2) * 4, -4 + k * 5, 17.6 + k * 2), 'madeira', tc, lados=8)
    rosto(cab, sobr=0.75, sobr_ang=4, boca='mansa', nariz=0.8, queixo=(0.92, 0.94, 0.84))
    caixa('batom', (3.6, 1.0, 1.4), (0, -12.7, -8.0), 'saia', cab, 0.4)
    mts = ('cabelo', 'cabelo_claro', 'cabelo')
    mechas(cab, mts, 2, raio=13.9, comp=1.05, fluxo=(0, 1.0, 0.35), linha=-1.5, frente=False)
    franja(cab, mts, 3, n=11, baixo=7.0, lado=6)
    for s in (-1, 1):
        fio('cai_%d' % s, [(10 * s, -8, 9), (13 * s, -7.4, 0), (12.6 * s, -7.6, -10), (13.4 * s, -7, -15)], 0.9, 'cabelo', cab)
        bola('brinco_%d' % s, 1.3, (13.6 * s, -0.6, -7), 'ouro', cab)
    cq = vazio('coque', (0, 11.5, 14), cab)
    for k, (x, y, z, q) in enumerate(((0, 0, 0, 8), (-6, 1, -2, 5.6), (6, 1, -2, 5.6), (0, 4, -5, 6))):
        bola('coque%d' % k, q, (x, y, z), mts[k % 2], cq, seg=18)
    for s in (-1, 1):
        tubo('grampo_%d' % s, 0.7, 0.7, 26, (11 * s, 0, 9), 'ouro', cq, rot=(0, r(56 * s), 0), lados=8)
    for k in range(3):
        bola('flor_c%d' % k, 2.2, (-10 - k, -4 + k * 2.6, -1 - k * 2), 'saia' if k != 1 else 'flor', cq, esc=(0.7, 1, 1))


# ---------- O Cobrador do Dízimo: alto e magro, batina branca com ouro, gola alta, livro das dívidas, cabelo lambido ----------
def cobrador(J):
    pel, tr, cab = junta(J, dict(coxa=42, canela=38, quadril=7, ombro=14, ombro_z=42, cab_z=74, braco=27, antebraco=22))
    sa, alt = saia(J, 10.6, 17.2, 0.78, 8, 1.0, mat='camisa', faixas=((0.93, 'ouro', 3.4),))
    caixa('estola_s', (7, 1.8, 62), (0, -12.6, -32), 'camisa_clara', sa, 0.6, rot=(r(-4.5), 0, 0))
    for s in (-1, 1):
        caixa('estola_sb_%d' % s, (1.2, 2.2, 62), (4.0 * s, -12.7, -32), 'ouro', sa, 0.3, rot=(r(-4.5), 0, 0))
    c = tubo('faixa', 11.0, 11.0, 5.5, (0, 0, 4), 'ouro', sa, lados=28)
    c.scale = (1, 0.8, 1)
    caixa('camisa', (22, 14, 40), (0, 0, 26), 'camisa', tr, 6, dobra=0.5)
    pano('capinha', 7.4, 19.6, 21, 'camisa_clara', tr, (0, 0, 49), ach=0.76, abre=(0, 26), pregas=6, fundo=0.7)
    pano('capinha_b', 19.0, 19.8, 2.6, 'ouro', tr, (0, 0, 30.4), ach=0.76, abre=(0, 26), pregas=6, fundo=0.7)
    for s in (-1, 1):
        caixa('ouro_f_%d' % s, (2.0, 2.0, 40), (3.4 * s, -8.0, 25), 'ouro', tr, 0.4)
        bola('ombr_%d' % s, 2.0, (14 * s, -6.4, 42), 'ouro', tr)
    tubo('medalha', 3.8, 3.8, 1.4, (0, -13.0, 38), 'ouro', tr, rot=(r(84), 0, 0), lados=20)
    bola('medalha_p', 1.4, (0, -14.4, 38), 'vinho', tr)
    tubo('gola_a', 6.2, 7.0, 10, (0, 0.2, 58), 'camisa_clara', tr, lados=24)
    anel('gola_o', 6.3, 0.9, (0, 0.2, 58), 'ouro', tr)
    tubo('pescoco', 4.4, 4.8, 12, (0, 0.4, 61), 'pele', tr)
    bracos(J, 0.86, 'larga', dobra_mat='ouro', mk=0.92, fechada=True)
    lv = J['livro'] = vazio('livro', (0, -5, -5), J['punho_esq'], (r(70), 0, r(-20)))
    caixa('livro', (4.4, 14, 18), (0, 0, 2), 'livro', lv, 0.8)
    caixa('livro_f', (3.2, 13.4, 17), (0, -0.9, 2), 'pano_claro', lv, 0.2)
    caixa('livro_o', (4.9, 3.6, 4.6), (0, 0, 2), 'ouro', lv, 0.4)
    for k in range(6):         # placas de dívida penduradas no cinto
        x, y = em_volta(12.4, -62 + k * 10, 0.82)
        caixa('placa%d' % k, (2.6, 1.0, 6), (x, y, -4 - (k % 2) * 2.4), 'couro' if k % 2 else 'ouro', sa, 0.4, rot=(0, 0, r(-62 + k * 10)))
    rosto(cab, sobr=0.8, sobr_ang=-12, boca='mansa', nariz=1.3, queixo=(0.84, 0.95, 0.95))
    for s in (-1, 1):
        caixa('faceira_%d' % s, (1.2, 1.0, 6), (7.4 * s, -10.2, -5.4), 'pele_funda', cab, 0.3, rot=(0, r(20 * s), r(30 * s)))
    mechas(cab, ('cabelo', 'cabelo_escuro', 'cabelo_claro'), 3, raio=13.2, comp=1.25, fluxo=(0, 1.0, -0.1), linha=-1.0, voltas=(64, 46, 28, 12), frente=False)
    for k in range(9):
        x = -8 + k * 2
        fio('lambido%d' % k, [(x * 0.8, -11.4 + abs(x) * 0.25, 9.2 - abs(x) * 0.1), (x, -5, 14.4 - abs(x) * 0.24), (x * 1.05, 6, 14.2 - abs(x) * 0.25)], 1.4, ('cabelo', 'cabelo_claro', 'cabelo_escuro')[k % 3], cab)


# ---------- cores ----------
CORES = {
    'zuleica': {'pele': '#b4764e', 'pele_funda': '#874f34', 'pele_clara': '#d89c72', 'iris': '#4a2c14', 'cabelo': '#2a1d1a', 'cabelo_claro': '#4a3028', 'cabelo_escuro': '#1a1211',
                'camisa': '#8e3530', 'camisa_clara': '#b05048', 'calca': '#5e5444', 'bota': '#4a3224', 'graxa': '#2e2a28', 'pano': '#d0a04a'},
    'ruco': {'pele': '#c08058', 'pele_funda': '#925a3e', 'pele_clara': '#e0a882', 'iris': '#5a6a70', 'cabelo': '#8c8a86', 'cabelo_claro': '#b4b2ac', 'cabelo_escuro': '#5e5c5a', 'camisa': '#a45a3a', 'camisa_clara': '#c47a54',
             'calca': '#4c4640', 'bota': '#3a2a20', 'avental': '#5e4a38', 'avental_claro': '#7a6048', 'fuligem': '#322a26', 'queimado': '#d08474', 'vidro': '#8ab4b0'},
    'tonha': {'pele': '#c48a60', 'pele_funda': '#98623f', 'pele_rosada': '#d08466', 'iris': '#4a3018', 'cabelo': '#33231c', 'cabelo_claro': '#523a2e', 'camisa': '#8a2f34', 'camisa_clara': '#a84a4a', 'saia': '#57463c', 'saia_faixa': '#b0683a',
              'bota': '#3e2a1e', 'pano_claro': '#d8ccaa', 'pano_sujo': '#b4a47e', 'vinho': '#9a5a54', 'ouro': '#dca63c', 'lenco': '#b0603c', 'lenco_claro': '#d08a54', 'vidro': '#d09a3c'},
    'anselmo': {'pele': '#b88058', 'pele_funda': '#8a5638', 'iris': '#5a7a88', 'cabelo': '#cfcac0', 'cabelo_claro': '#ebe7dd', 'cabelo_escuro': '#a09a90', 'camisa': '#a08c68', 'casaco': '#6e5238', 'casaco_claro': '#8c6c4a', 'calca': '#565046',
                'remendo': '#7e6a8a', 'bota': '#42301f', 'chapeu': '#70502e'},
    'vela': {'pele': '#d8aa8a', 'pele_funda': '#a87860', 'iris': '#6a9ab0', 'cabelo': '#b89a70', 'camisa': '#6e6488', 'camisa_clara': '#8a80a4', 'saia': '#5a5074', 'saia_faixa': '#8a7a50', 'bota': '#4a3a34', 'corda': '#c0a470', 'veu': '#7e74a0',
             'veu_claro': '#a49ac0', 'remendo': '#8a6a5a', 'radio': '#8a7a4c', 'radio_escuro': '#4a4028', 'ouro': '#d8a440', 'luz': '#ffb040'},
    'dimas': {'pele': '#c08458', 'pele_funda': '#925a3c', 'iris': '#4a3820', 'cabelo': '#241c1c', 'cabelo_claro': '#40322e', 'cabelo_escuro': '#161212', 'barba': '#7a5440', 'camisa': '#6a4c34', 'camisa_clara': '#8a6848', 'calca': '#4a4a4e',
              'bota': '#3a2a22', 'queimado': '#d27e6c', 'pano_claro': '#d8ccb0'},
    'mirela': {'pele': '#d49668', 'pele_funda': '#a46a46', 'iris': '#3e7a5a', 'cabelo': '#a8482a', 'cabelo_claro': '#d06a3a', 'cabelo_escuro': '#7a301e', 'camisa': '#1f6a70', 'camisa_clara': '#3e9296', 'calca': '#7a6448', 'bota': '#6a4228',
               'lenco': '#c04a3a', 'lenco_claro': '#e0a04a', 'chapeu': '#c89a50', 'ouro': '#e0ac44', 'pano_claro': '#e0d2ac'},
    'ishka': {'pele': '#a4a45c', 'escamas': '#7c7e42', 'ventre': '#d4c890', 'olho_reptil': '#f4c838', 'garra': '#e0d2b2', 'camisa': '#bc8a48', 'camisa_clara': '#d8aa68', 'calca': '#6a5a48', 'fita': '#2e4a98', 'turbante': '#dcd2bc', 'lata': '#8a9298', 'ouro': '#e0ac44'},
    'lauro': {'pele': '#c88c64', 'pele_funda': '#9a6242', 'iris': '#4a6a7a', 'cabelo': '#b0aca6', 'cabelo_claro': '#d8d4cc', 'cabelo_escuro': '#84807c', 'camisa': '#4c7058', 'camisa_clara': '#6c927a', 'colete': '#6a4c3a', 'colete_claro': '#866450',
              'calca': '#5c5648', 'bota': '#46301f', 'corda': '#c4a468', 'ouro': '#d8a840', 'luz': '#ffc060', 'chapeu': '#6a6048'},
    'iris': {'pele': '#e0b490', 'pele_funda': '#b08064', 'iris': '#3a2418', 'cabelo': '#1e1a22', 'cabelo_claro': '#3a3444', 'camisa': '#b02c34', 'camisa_clara': '#d04a4c', 'saia': '#b02c34', 'saia_faixa': '#4a2c4e', 'bota': '#2e2224',
             'ouro': '#e0b04a', 'flor': '#f0d0b0', 'fita': '#e8d060', 'tecido1': '#3e7a8a', 'tecido2': '#7a4a86', 'tecido3': '#c8944a'},
    'cobrador': {'pele': '#d8a884', 'pele_funda': '#a87458', 'iris': '#3a3030', 'cabelo': '#241c1c', 'cabelo_claro': '#3e3230', 'cabelo_escuro': '#161010', 'camisa': '#d8ceb8', 'camisa_clara': '#efe8d6', 'bota': '#4a3a2c', 'ouro': '#d09c34',
                 'vinho': '#a02c30', 'livro': '#4a2420', 'pano_claro': '#e8dcc0'},
}


# ---------- jeitos ----------
def jeito_saia(tronco=0, passo=0.75, maos=None):
    def f(J, q):
        alt = F.TORNOZELO + F.COXA + F.CANELA
        anda = 0
        if q.startswith('passo'):
            dobra_pernas(J, passo)
            anda = math.sin(2 * math.pi * (int(q[5:]) - 1) / 8)
        if em_pe(q):
            J['tronco'].rotation_euler.x += r(tronco)
            J['cabeca'].rotation_euler.x -= r(tronco * 0.7)
            if maos:
                maos(J, anda, q)
        aberto = max(abs(J['coxa_' + l].rotation_euler.x) for l, _ in LADOS)
        J['saia'].scale = (1, 1 + 0.5 * min(1, aberto / 0.5), max(0.35, J['pelve'].location.z / alt) if q != 'caido' else 1)
        if q == 'agachado':
            J['saia'].scale = (1.35, 2.1, 0.62)
        J['saia'].rotation_euler = (0, 0, J['pelve'].rotation_euler.z)
        if 'manto' in J and q.startswith('passo'):
            J['manto'].rotation_euler = (r(3 + 2 * abs(anda)), 0, 0)
    return f


def jeito_calca(tronco=0, passo=1.0, maos=None):
    def f(J, q):
        anda = 0
        if q.startswith('passo'):
            anda = math.sin(2 * math.pi * (int(q[5:]) - 1) / 8)
            if passo != 1.0:
                dobra_pernas(J, passo)
        if em_pe(q):
            J['tronco'].rotation_euler.x += r(tronco)
            J['cabeca'].rotation_euler.x -= r(tronco * 0.7)
            if maos:
                maos(J, anda, q)
        if 'avental' in J:
            c = [J['coxa_' + l].rotation_euler.x for l, _ in LADOS]
            J['avental'].rotation_euler = (min(0, min(c)) * 0.85, 0, 0)
        if 'manto' in J:
            J['manto'].rotation_euler = (r(2 + 3 * abs(anda)) if q.startswith('passo') else 0, 0, 0)
        if 'cauda' in J:
            J['cauda'].rotation_euler = (r(-138), 0, r(13 * anda))
        if 'lampiao' in J or 'bengala' in J:      # o que pende da mão fica em pé no mundo
            alvo = J.get('lampiao') or J['bengala']
            soma = J['tronco'].rotation_euler.x + J['ombro_dir'].rotation_euler.x + J['cotovelo_dir'].rotation_euler.x + J['punho_dir'].rotation_euler.x
            alvo.rotation_euler = (-soma + r(6 * anda), 0, 0) if q != 'caido' else (0, 0, 0)
    return f


def m_zuleica(J, a, q):
    braco(J, 'dir', -8 - a * 10, 6, -38)
    if q == 'parado':
        braco(J, 'esq', 40, 24, -96, 0, -64)       # mão na cintura


def m_tonha(J, a, q):
    braco(J, 'dir', -16 - a * 4, 8, -78)
    if q == 'parado':
        braco(J, 'esq', 40, 26, -92, 0, -64)


def m_junta(J, a, q):      # as duas mãos na frente do corpo
    for l in ('esq', 'dir'):
        braco(J, l, -14 + a * 2, 4, -84, 0, -30)


def m_anselmo(J, a, q):
    braco(J, 'dir', -26 - a * 8, 6, -34)


def m_lauro(J, a, q):
    braco(J, 'dir', -20 - a * 5, 6, -64)


def m_iris(J, a, q):
    braco(J, 'dir', 2, 16, -70, 0, -12)
    braco(J, 'esq', -22 - a * 3, 4, -106, 0, -20)


def m_cobrador(J, a, q):
    braco(J, 'esq', -12, 4, -88, 0, -38)
    braco(J, 'dir', -8 - a * 3, 5, -76, 0, -26)


def m_dimas(J, a, q):
    if q == 'parado':
        braco(J, 'dir', -4, 12, -26)
        J['cabeca'].rotation_euler.z = r(-9)


def m_mirela(J, a, q):
    if q == 'parado':
        braco(J, 'dir', 40, 24, -96, 0, -64)
        J['pelve'].rotation_euler.z = r(5)


NOVOS = {
    'zuleica': (zuleica, jeito_calca(0, 0.95, m_zuleica), (180, 212, 90, 184), ANDA),
    'ruco': (ruco, jeito_calca(4, 0.85), (180, 212, 90, 184), ANDA),
    'tonha': (tonha, jeito_saia(0, 0.7, m_tonha), (170, 200, 85, 174), ANDA),
    'anselmo': (anselmo, jeito_calca(14, 0.62, m_anselmo), (180, 206, 90, 180), ANDA),
    'vela': (vela, jeito_saia(2, 0.7, m_junta), (180, 212, 90, 184), ANDA),
    'dimas': (dimas, jeito_calca(4, 1.0, m_dimas), (180, 216, 90, 188), ANDA),
    'mirela': (mirela, jeito_calca(0, 1.0, m_mirela), (190, 224, 95, 194), ANDA),
    'ishka': (ishka, jeito_calca(3, 0.9), (200, 240, 100, 208), ANDA),
    'lauro': (lauro, jeito_calca(5, 0.75, m_lauro), (180, 206, 90, 180), ANDA),
    'iris': (iris, jeito_saia(0, 0.65, m_iris), (180, 220, 90, 190), ANDA),
    'cobrador': (cobrador, jeito_saia(-2, 0.75, m_cobrador), (190, 232, 95, 202), ANDA),
}
N.GENTE.update(NOVOS)
N.CORES.update({k: {**BASE, **v} for k, v in CORES.items()})
N.MANCHAS_DE.update({
    'ruco': {'avental': (0.07, [(0.0, 'fuligem'), (0.34, 'avental')])},
    'ishka': {'pele': (0.30, [(0.0, 'escamas'), (0.40, 'pele')])},
})

if __name__ == '__main__':
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
