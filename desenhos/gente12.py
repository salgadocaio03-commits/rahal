"""Rahal: décimo segundo grupo do elenco com cara própria: quem ficou no norte do Sal Branco. Mesmo jeito do gente11.py.

    python3 gente12.py preso_sal --amostras=11 | python3 gente12.py lista
"""
import math
import random
import sys

import gente as N
import gente11 as K
import bmesh  # depois de gente: o Blender precisa abrir antes
from mathutils import Vector
from gente import ANDA, LADOS, F, anel, bola, braco, caixa, em_volta, fio, mechas, pano, r, rosto, tubo, vazio  # noqa: E402
from gente2 import barba, bracos, jeito_calca  # noqa: E402
from gente3 import faixa_cintura  # noqa: E402
from gente4 import CAB, humano, registra  # noqa: E402
from gente5 import G5  # noqa: E402


def sal(nome, pai, p, q, rnd, tons=('rosa', 'rosa_c', 'rosa_b')):
    """Um punhado de cubos de sal rosa que cresceu ali."""
    for k in range(5):
        t = q * (1 if k == 0 else rnd.uniform(0.35, 0.65)); d = 0 if k == 0 else q * 0.62
        caixa('%s%d' % (nome, k), (t, t, t), (p[0] + rnd.uniform(-d, d), p[1] + rnd.uniform(-d, d) * 0.6, p[2] + rnd.uniform(-d, d)), tons[(k + 1) % 3], pai, t * 0.05, rot=(rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), rnd.uniform(0, 1.5)))


def preso_sal(J):       # o preso que ficou no fundo: anos sem sol, pele de cera, cabelo e barba até o peito com sal crescido, saco das Correntes nas costas, venda erguida na testa, a argola ainda no pulso
    rnd = random.Random(41)
    pel, tr, cab = humano(J, 0.98, 0.84, cano=7, bk=0.94, cab_y=-5, cadarco=False, com_gola=False, dec=None)
    # a camisa que sobrou: aberta no peito, com as costelas aparecendo
    caixa('pei', (11, 2.4, 19), (0, -7.4, 32), 'pele', tr, 2.0, rot=(r(-4), 0, 0), dobra=0.6)
    for k in range(3):
        for s in (-1, 1):
            fio('cos%d%d' % (k, s), [(0.8 * s, -9.4, 30 - k * 3.6), (3.4 * s, -9.4, 31 - k * 3.6), (5.6 * s, -8.8, 29.4 - k * 3.6)], 0.55, 'pele_funda', tr)
    bola('bar', 10.6, (0, 0.6, 17), 'pele', tr, esc=(1, 0.74, 1.1), seg=24); bola('umb', 0.9, (0, -7.4, 15), 'pele_funda', tr, seg=8)
    pano('cam', 10.6, 14.0, 30, 'camisa', tr, (0, 0, 43), ach=0.76, abre=(0, 58), pregas=7, fundo=0.9, rasgo=5, semente=6)
    pano('tra', 12.0, 15.4, 21, 'camisa_e', pel, (0, 0, 11), ach=0.78, abre=(24, 26), pregas=8, fundo=1.2, rasgo=9, semente=3)
    for k in range(3):      # corda no lugar do cinto, com o que ele carrega
        fio('cor%d' % k, [em_volta(12.8 + k * 0.2, g, 0.8) + (11.6 - k * 1.9,) for g in range(0, 361, 15)], 1.1, ('corda', 'saco_e', 'corda')[k], pel)
    cn = vazio('caneca', (11.6, -7.4, 6), pel, (r(6), 0, r(35))); tubo('cna', 3.6, 3.2, 7, (0, 0, -3), 'lata', cn, lados=16); anel('cnb', 2.2, 0.7, (4, 0, -3), 'lata', cn, rot=(r(90), 0, 0)); tubo('cnc', 0.6, 0.6, 6, (0, 0, 2.4), 'corda', cn, lados=6)
    bola('trx', 5.2, (-10.4, -9.6, 5), 'saco', pel, esc=(1, 0.8, 1.15), seg=16); anel('try', 2.4, 0.9, (-10.4, -9.6, 10), 'corda', pel); sal('trs', pel, (-10.4, -11.4, 10.6), 3.6, rnd)
    # o saco de sal das Correntes, virado em manto, com a marca meio apagada
    mt = J['manto'] = vazio('manto', (0, 1, 46), tr)
    pano('man', 11.4, 19.4, 47, 'saco', mt, ach=0.82, abre=(0, 128), pregas=7, fundo=1.5, rasgo=6.5, semente=9, bico=4)
    pano('man2', 9.2, 16.0, 14, 'saco_e', mt, (0, 0, 2.4), ach=0.86, abre=(0, 74), pregas=6, fundo=1.0, rasgo=3, semente=4, bico=3)
    for k in range(3):      # três elos: a marca das Correntes
        o = anel('mar%d' % k, 3.6, 0.95, (-6.4 + k * 6.4, 14.6, -21), 'marca', mt, rot=(r(84), 0, 0)); o.scale = (1.15, 1, 0.8)
    for x, z, m in ((-10.6, -33, 'remendo'), (9.6, -36, 'camisa')):
        caixa('rem%d' % x, (7, 1.4, 7), (x, 13.4, z), m, mt, 0.4, rot=(r(6), r(x), r(-x * 3)))
    fio('mac', [(-8, -10.4, 41), (0, -11.8, 38.6), (8, -10.4, 41)], 1.2, 'corda', tr)
    for g, z in ((74, 44), (-70, 45), (112, 43)):      # o sal cresceu nos ombros
        x, y = em_volta(14.4, g, 0.86); sal('omb%d' % g, tr, (x, y, z), 4.8, rnd)
    # colar de cubos, feito por ele
    for k in range(9):
        x, y = em_volta(9.6, -60 + k * 15, 0.98); t = 2.0 + 1.5 * (k == 4) + 0.6 * (k % 2)
        caixa('col%d' % k, (t, t, t), (x, y - 1.6, 40.6 - 4.4 * math.cos(r(-60 + k * 15))), ('rosa', 'rosa_b', 'rosa_c')[k % 3], tr, 0.15, rot=(0.6, 0.5, k))
    # pernas: panos no joelho e no pé
    for l, s in LADOS:
        for k in range(4):
            anel('jo_%s%d' % (l, k), 6.5 - k * 0.15, 1.35, (0, 0, -3.4 - k * 2.4), ('saco', 'saco_e')[k % 2], J['joelho_' + l], rot=(r(6 * (-1) ** k), r(4), 0))
        for k in range(4):
            anel('pe_%s%d' % (l, k), 6.0, 1.45, (0, 0, -F.CANELA + 8 + k * 2.4), ('saco_e', 'saco')[k % 2], J['joelho_' + l], rot=(r(7 * (-1) ** k), 0, 0))
    bracos(J, 0.8, 'curta', mat='camisa', dobra_mat='camisa_e', mk=0.98, fechada=True)
    # a argola que nunca saiu, com a corrente partida
    co = J['cotovelo_esq']; tubo('arg', 5.4, 5.4, 4.6, (0, 0, -14.4), 'ferro', co, lados=18); anel('ar2', 5.5, 0.6, (0, 0, -12.4), 'ferro_c', co)
    for k in range(5):
        anel('elo%d' % k, 1.9, 0.65, (-3.4, -4.6, -17.4 - k * 3.1), 'ferro_c' if k % 2 else 'ferro', co, rot=(r(90 * (k % 2)), r(90), 0))
    for k in range(5):
        anel('mao%d' % k, 4.6 - k * 0.12, 1.0, (0, 0, -9.4 - k * 1.9), ('saco', 'saco_e')[k % 2], J['cotovelo_dir'])
    # a picareta gasta, de ponta para baixo: serve de bengala
    pk = J['pica'] = vazio('pica', (0, -3, -6), J['punho_dir']); fio('pkc', [(0, 0, 12), (0.8, 0, -36), (0, 0, -84)], 1.9, 'madeira', pk)
    fio('pkf', [(-13, 0, 8.4), (-7, 0, 12.6), (0, 0, 13.8), (6, 0, 12.8), (10, 0, 10)], 2.2, 'ferro_c', pk); bola('pkm', 3.4, (0, 0, 13.6), 'ferro', pk, esc=(1.2, 1, 1), seg=12)
    for k in range(4):
        anel('pkp%d' % k, 2.2, 0.8, (0.2, 0, -2 - k * 1.8), 'saco', pk)
    rosto(cab, sobr=1.5, sobr_ang=8, boca='nada', nariz=1.3, idade=2, queixo=(0.9, 0.96, 0.86), cor_sobr='cabelo_claro')
    for s in (-1, 1):      # olho grande demais, quase todo escuro: só serve no escuro
        caixa('olg%d' % s, (5.2, 1.0, 4.4), (4.7 * s, -12.0, 0.5), 'olho_branco', cab, 0.9, rot=(0, 0, r(14 * s))); bola('irg%d' % s, 1.95, (4.5 * s, -12.5, 0.5), 'iris', cab, esc=(1, 0.4, 1.08), seg=14); bola('pug%d' % s, 1.35, (4.5 * s, -13.0, 0.5), 'olho', cab, esc=(1, 0.35, 1.1), seg=12)
        caixa('brg%d' % s, (0.9, 0.7, 0.9), (4.5 * s - 0.8, -13.6, 1.4), 'olho_branco', cab, 0.1)
        for k in range(2):
            fio('ole%d%d' % (s, k), [(2.4 * s, -12.3, -2.6 - k), (4.8 * s, -12.0, -3.4 - k), (7 * s, -10.8, -2.4 - k)], 0.45, 'pele_funda', cab)
    mechas(cab, CAB, 103, comp=2.1, solto=0.0, frente=False, linha=-6)
    for k in range(17):      # cabelo comprido, em fios grossos, até as costas
        g = 62 + k * 14.8; x, y = em_volta(13.4, g, 1.0); c = 25 + 7 * math.sin(k * 2.3); q = rnd.uniform(-1.6, 1.6)
        fio('lon%d' % k, [(x * 0.9, y * 0.9 + 1, 5), (x * 1.06, y * 1.04 + 1.6, -6), (x * 1.0 + q, y * 1.02 + 3, -6 - c * 0.5), (x * 0.86 + q, y * 0.9 + 3, -6 - c)], 2.1, CAB[k % 3], cab)
        if k % 4 == 1:
            sal('fis%d' % k, cab, (x * 0.86 + q, y * 0.9 + 3, -7 - c), 3.4, rnd)
    barba(cab, comp=20, larg=1.0, n=23, semente=11, volume=9.0)
    for k, (x, z) in enumerate(((-4.4, -18), (3.6, -24), (0, -31), (6, -15))):
        sal('bas%d' % k, cab, (x, -12.4 + abs(z + 18) * 0.12, z), 3.9, rnd)
    # a venda, erguida na testa: tira fina de pano, justa no cabelo, com nó e duas pontas atrás. Ele desce ela quando chega alguém com luz
    def faixa(a):      # altura e raio da faixa em cada lado da cabeça (0 = frente)
        tras = (1 - math.cos(a)) / 2; z = 8.0 - 6.4 * tras + 0.5 * math.sin(a * 3 + 0.6); return z, 13.7 * math.sqrt(max(0.1, 1 - (z / 15.2) ** 2)) + 0.9 + 1.9 * tras
    def aperta(p, q=0.0):      # o cabelo afunda onde a faixa passa e volta a abrir logo abaixo. q: a grossura do fio
        a = math.atan2(p[0], -p[1]); z, raio = faixa(a); d = abs(p[2] - z); lim = raio - 0.5 - q + max(0, d - 2.2) * 0.95; R = math.hypot(p[0], p[1])
        return (p[0] * lim / R, p[1] * lim / R, p[2]) if d < 9 and R > lim else tuple(p[:3])
    import bpy
    bpy.context.view_layer.update()
    for o in [o for o in cab.children if o.name.startswith(('calota', 'mecha', 'lon'))]:
        m = o.matrix_local.copy(); inv = m.inverted()
        if o.data.users > 1:
            o.data = o.data.copy()
        if o.type == 'MESH':
            for v in o.data.vertices:
                v.co = inv @ Vector(aperta(m @ v.co))
        else:
            for sp in o.data.splines:
                for p in (sp.bezier_points or sp.points):
                    n = inv @ Vector(aperta(m @ p.co.to_3d(), 2.0)); p.co = n if sp.bezier_points else (*n, 1)
    bm = bmesh.new(); N1, N2 = 72, 6; g0 = []
    for i in range(N2 + 1):
        t = i / N2; li = []
        for k in range(N1):
            a = k / N1 * 2 * math.pi; tras = (1 - math.cos(a)) / 2; meia = 2.5 - 1.0 * tras ** 3 + 0.35 * math.sin(a * 5 + 1)      # mais larga na frente, franzida perto do nó
            z = 8.0 - 6.4 * tras + 0.5 * math.sin(a * 3 + 0.6) + (0.5 - t) * 2 * meia
            cab_r = 13.7 * math.sqrt(max(0.1, 1 - (z / 15.2) ** 2)); dobra = 0.38 * math.sin(t * 9.4 + a * 2) + 0.3 * math.sin(a * 11 + t * 3)
            q = cab_r + 0.9 + 1.9 * tras + 0.7 * math.sin(t * math.pi) + dobra; li.append(bm.verts.new((math.sin(a) * q, -math.cos(a) * q * 0.98, z)))
        g0.append(li)
    for i in range(N2):
        for k in range(N1):
            bm.faces.new((g0[i][k], g0[i][(k + 1) % N1], g0[i + 1][(k + 1) % N1], g0[i + 1][k]))
    N.malha('venda', bm, 'venda', cab, (0, 0, 0), (0, 0, 0), 0.8)
    bola('vno', 3.0, (0.4, 17.4, 1.7), 'venda_c', cab, esc=(1.15, 0.8, 1.0), seg=14)
    for s, c in ((-1, 14), (1, 10)):      # as pontas do nó, caindo por cima do cabelo
        bm = bmesh.new(); li = []
        for k in range(9):
            t = k / 8; larg = 1.3 + 1.6 * t; x = s * (0.8 + 4.2 * t + 0.6 * math.sin(t * 5)); y = 18.2 + 0.9 * math.sin(t * 3) + 3.0 * t; z = 1.4 - c * t
            li.append([bm.verts.new((x + larg * q, y + 0.5 * abs(q), z + (0.9 * q * s if k == 8 else 0))) for q in (-1, 0, 1)])
        for k in range(8):
            for q in (0, 1):
                bm.faces.new((li[k][q], li[k][q + 1], li[k + 1][q + 1], li[k + 1][q]))
        N.malha('vpt%d' % s, bm, 'venda' if s < 0 else 'venda_c', cab, (0, 0, 0), (0, 0, 0), 0.7)


def m_preso(J, a, q):      # curvado; uma mão na picareta, a outra perto do peito, com a corrente pendurada
    braco(J, 'dir', -20 - a * 6, 12, -50); braco(J, 'esq', -16 + a * 5, 6, -82, 0, -18)


CORES = {
    'preso_sal': {'pele': '#d0bcb0', 'pele_funda': '#a08480', 'iris': '#8a6a70', 'cabelo': '#c4b8b0', 'cabelo_claro': '#e8ded4', 'cabelo_escuro': '#94868a', 'camisa': '#5c5264', 'camisa_e': '#443c4e', 'camisa_clara': '#74687a', 'calca': '#4c4656', 'bota': '#8c7a62', 'sola': '#5a4c40',
                  'saco': '#ac9a78', 'saco_e': '#85745a', 'marca': '#7c3030', 'remendo': '#7a5a5e', 'rosa': '#cc7c80', 'rosa_c': '#e8a8a0', 'rosa_b': '#fadccc', 'ferro': '#55505a', 'ferro_c': '#8c8688', 'lata': '#8a8a88', 'madeira': '#7a5838', 'venda': '#383042', 'venda_c': '#504660', 'corda': '#b89c6c'},
}
NOVOS = {'preso_sal': (preso_sal, K.apruma(jeito_calca(11, 0.6, m_preso), 'pica', chao=84, folga=1), K.QG, ANDA)}

if __name__ == '__main__':
    registra(NOVOS, {k: {**G5, **K.G11, **v} for k, v in CORES.items()}, {})
    F.METAL.update({'ferro', 'ferro_c', 'lata'})
    if sys.argv[1] == 'lista':
        print(' '.join(NOVOS))
    else:
        N.main()
