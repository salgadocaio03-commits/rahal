"""Rahal: terceira leva dos animais (veja bichos.py): aves, cobra, bichos da areia, do sal, do barro e do Verde.

    python3 bichos3.py corticol --amostras=11
"""
import math
import random

import bichos as B
from bichos import F, Pele, Vector, anel, bola, caixa, catmull, cone, fio, olho, passada, pelos, pena, perna, perna_ik, r, tubo, vazio
import bichos2 as B2

ANDA, LUTA = B.ANDA, B.LUTA
VOA = ['voa%d' % i for i in range(1, 9)]


# ---------- aves ----------
def ave(J, e):
    """Ave pela ficha: tronco, pescoço em vários ossos (dobra), asas fechadas e abertas, rabo e duas patas."""
    J['e'] = e
    raiz = J['raiz'] = vazio(e['nome'], (0, 0, 0))
    raiz.scale = (e.get('escala', 1),) * 3
    c = J['corpo'] = vazio('corpo', (0, 0, e['alt']), raiz)
    tr = J['tr'] = Pele(e['tronco'])
    tr.faz('tronco', e['pele'], c)
    for i, (n, m, k) in enumerate(e['penas']):
        pelos('pl%d' % i, tr, n, m, c, semente=i + 1, **k)
    J['pesc'], pai, loc = [], c, e['pesc_em']
    for k, (cp, r1, r2, ang, m, n) in enumerate(e['pescoco']):
        o = vazio('pesc%d' % k, loc, pai)
        s = Pele([(0, 0, -r1 * 0.5, r1 * 0.9, r1 * 0.95), (0, 0, cp * 0.4, (r1 * 1.3 + r2 * 0.7) / 2, (r1 * 1.3 + r2 * 0.7) / 2), (0, 0, cp, r2, r2), (0, 0, cp + r2 * 0.5, r2 * 0.7, r2 * 0.7)])
        s.faz('pescm%d' % k, m, o, aneis=8, lados=16)
        if n:
            pelos('pescp%d' % k, Pele([(x, y, cp - z, a, b) for x, y, z, a, b in s.sec]), 0, m, o)
            inv = Pele([(0, 0, cp, r2, r2), (0, 0, cp * 0.4, (r1 + r2) / 2, (r1 + r2) / 2), (0, 0, 0, r1, r1)])
            pelos('pescq%d' % k, inv, n, m, o, e.get('pesc_pena', 3), 1.1, ang=(0, 360), solta=0.35, desce=0, semente=30 + k)
        J['pesc'].append(o)
        pai, loc = o, (0, 0, cp)
    cb = J['cabeca'] = vazio('cabeca', loc, pai)
    ma = J['mandibula'] = vazio('mandibula', e['mand_em'], cb)
    e['cara'](J, cb, ma)
    ra = J['rabo'] = vazio('rabo', e['rabo_em'], c)
    n, cp, lg, abre, garfo, cores = e['rabo']
    for k in range(n):
        x = k - (n - 1) / 2
        pena('rb%d' % k, cp + garfo * abs(x), lg, cores[k % len(cores)], ra, (x * lg * 0.22, 0, -abs(x) * 0.25), (0, 0, r(-x * abre)))
    J['fechada'], J['aberta'], J['ante'], J['maoa'] = {}, {}, {}, {}
    (ax, ay, az), W, L0, cores, cob, pontas = e['asa']          # ombro, envergadura de um osso, comprimento da pena, cores, cobertura, cor das pontas
    af_l, af_h, af_r = e['asa_fechada']
    for s in (-1, 1):
        af = J['fechada'][s] = vazio('fechada%d' % s, (ax * 1.12 * s, ay, az), c, (r(af_r), r(12 * s), r(-3 * s)))
        Pele([(0, -af_l * 0.12, 0, 1, af_h * 0.4), (0.5 * s, af_l * 0.15, 0, af_h * 0.32, af_h), (0.5 * s, af_l * 0.55, -af_h * 0.2, af_h * 0.28, af_h * 0.9), (0, af_l, -af_h * 0.5, 0.8, af_h * 0.35)]).faz('af%d' % s, cores[0], af)
        for k in range(8):
            pena('afp%d%d' % (s, k), af_l * (0.62 + k * 0.05), af_h * 0.5, pontas if k > 5 else cores[k % 2], af, (s * (af_h * 0.34 - k * 0.1), af_l * (0.08 + k * 0.05), af_h * (0.6 - k * 0.2)), (r(-5), r(80 * s), 0))
        for k in range(12):
            pena('afc%d%d' % (s, k), af_l * 0.24, af_h * 0.46, cob[k % len(cob)], af, (s * (af_h * 0.38), af_l * (-0.08 + (k % 6) * 0.085), af_h * (0.72 - (k // 6) * 0.5)), (r(-5), r(82 * s), 0))
        ab = J['aberta'][s] = vazio('aberta%d' % s, (ax * s, ay, az), c)
        a2 = J['ante'][s] = vazio('ante%d' % s, (W * s, 0, 0), ab)
        a3 = J['maoa'][s] = vazio('maoa%d' % s, (W * 0.92 * s, 0, 0), a2)
        g = W * 0.16
        for o, cp2, gg in ((ab, W, g), (a2, W * 0.92, g * 0.8), (a3, W * 0.6, g * 0.6)):
            b = tubo('br', gg * 0.75, gg, cp2 + 1, (0, 0, 0), cob[0], o, rot=(0, r(-90 * s), 0), lados=10)
            b.scale = (0.6, 1.5, 1)
        for o, cp2, c0, c1 in ((ab, W, L0, L0 * 1.06), (a2, W * 0.92, L0 * 1.06, L0 * 1.18)):
            for k in range(6):
                pena('ap%s%d' % (o.name, k), c0 + (c1 - c0) * k / 6, W * 0.27, cores[k % 2], o, (s * (k + 0.4) * cp2 / 6, W * 0.03, -0.3 - k % 2 * 0.3), (0, 0, r(-s * k * 1.2)))
                pena('ac%s%d' % (o.name, k), L0 * 0.48, W * 0.23, cob[k % len(cob)], o, (s * (k + 0.4) * cp2 / 6, 0, W * 0.05), (0, 0, 0))
        for k in range(8):
            pena('am%d%d' % (s, k), L0 * (1.25 + k * 0.05) - max(0, k - 5) * L0 * 0.12, W * 0.22, pontas if k > 1 else cores[k % 2], a3, (s * W * (0.08 + k * 0.065), -k * 0.1, -0.2), (r(3), 0, r(-s * (6 + k * 9))))
    q, comps, raios, dd, cm, calcao = e['perna']

    def pata(i, o, cp, r1, r2):
        if i == 0 and calcao:
            s = Pele([(0, 0, 2, r1 * 0.7, r1 * 0.8), (0, 0, -cp * 0.3, r1 * 1.05, r1 * 1.2), (0, 0, -cp, r2, r2)])
            pelos('calcao', s, calcao, cm[0], o, 3.4, 1.1, ang=(0, 360), semente=12)
        if i == 2:
            for a in e.get('dedos', (-32, 0, 32, 180)):
                x, y = math.sin(r(a)), -math.cos(r(a))
                k = dd * (0.55 if abs(a) > 90 else 1)
                cone('dd%d' % a, [(0, 0, -cp + r2 * 0.6), (x * k * 0.5, y * k * 0.5, -cp + r2), (x * k, y * k, -cp + r2 * 0.4)], (r2 * 0.95, r2 * 0.9, r2 * 0.6), cm[2], o, 8)
                cone('gr%d' % a, [(x * k * 0.95, y * k * 0.95, -cp + r2 * 0.5), (x * k * 1.22, y * k * 1.22, -cp + r2 * 0.5), (x * k * 1.4, y * k * 1.4, -cp - r2 * 0.5)], (r2 * 0.55, r2 * 0.4, 0.1), 'preto', o, 6)
            if e.get('palmada'):
                for a in (-16, 16):
                    x, y = math.sin(r(a)), -math.cos(r(a))
                    o2 = bola('memb%d' % a, dd * 0.42, (x * dd * 0.5, y * dd * 0.5, -cp + r2 * 0.4), cm[2], o, esc=(0.6, 1.1, 0.12))
    for s, n in ((-1, 'e'), (1, 'd')):
        perna(J, n, c, (q[0] * s, q[1], q[2]), comps, raios, cm, (q[1] - 1, 0), -1, pata)


def pose_ave(J, q):
    e, c, cb, ma = J['e'], J['corpo'], J['cabeca'], J['mandibula']
    A = e['alt']
    voa = q.startswith('voa') or (q in ('golpe1', 'golpe2') and e.get('golpe_voando', True))
    ab = voa or q == 'caido' or (q == 'golpe1' and e.get('abre_asa'))
    c.location, c.rotation_euler = (0, 0, A), (0, 0, 0)
    cb.rotation_euler, ma.rotation_euler = (r(-sum(p[3] for p in e['pescoco'])), 0, 0), (0, 0, 0)
    J['rabo'].rotation_euler, J['rabo'].scale = (r(e.get('rabo_ang', -12)), 0, 0), (1, 1, 1)
    for o, p in zip(J['pesc'], e['pescoco']):
        o.rotation_euler = (r(p[3]), 0, 0)

    def pescoco(angs, cab):
        for o, a in zip(J['pesc'], angs):
            o.rotation_euler.x = r(a)
        cb.rotation_euler.x = r(cab - sum(angs))
    for s in (-1, 1):
        J['fechada'][s].scale = (0.001,) * 3 if ab else (1, 1, 1)
        J['aberta'][s].scale = (1, 1, 1) if ab else (0.001,) * 3

    def asas(sobe, a2, a3, tras=0):
        for s in (-1, 1):
            J['aberta'][s].rotation_euler = (0, r(-s * sobe), r(s * tras))
            J['ante'][s].rotation_euler = (0, r(-s * a2), r(-s * tras * 0.6))
            J['maoa'][s].rotation_euler = (0, r(-s * a3), r(-s * tras * 0.8))

    def pernas(a1, a2, a3, dif=0):
        for k, P in enumerate(J['pernas'].values()):
            for o, a in zip(P['nos'], (a1 + dif * k, a2, a3)):
                o.rotation_euler.x = r(a)
    base = [p[3] for p in e['pescoco']]
    if q[:5] in ('passo', 'corre'):
        g, f = q.startswith('corre'), (int(q[5:]) - 1) / 8
        w = 2 * math.pi * f
        c.location.z += math.cos(2 * w) * A * (0.05 if g else 0.025)
        c.rotation_euler = (r(-6 if g else 0), r(math.sin(w) * 4), r(math.sin(w) * 3))
        pescoco([a + math.sin(2 * w) * 6 * (1 if i == 0 else -0.4) for i, a in enumerate(base)], 0)
        for n, d in (('e', 0), ('d', 0.5)):
            x, h = passada(f + d, 0.42 if g else 0.6)
            perna_ik(J['pernas'][n], c, J['pernas'][n]['y0'] - x * e['passo'] * (1.7 if g else 1), h * e['sobe'] * (1.4 if g else 1), h * 40)
    elif q.startswith('voa'):
        w = (int(q[3:]) - 1) / 8 * 2 * math.pi
        c.location.z, c.rotation_euler.x = A + e.get('voo', 14) - math.sin(w) * A * 0.08, r(e.get('voa_inc', 14))
        pescoco(e.get('voa_pesc', [60] * len(base)), 0)
        J['rabo'].rotation_euler.x, J['rabo'].scale = r(-4), (1.3, 1, 1)
        asas(8 + math.sin(w) * 32, math.sin(w - 0.8) * 20 - 4, math.sin(w - 1.4) * 22)
        pernas(*e.get('voa_perna', (70, 20, 10)))
    elif q == 'golpe1' and voa:
        c.location, c.rotation_euler.x = (0, A * 0.15, A + 12), r(-26)
        pescoco([a * 0.6 for a in base], 6)
        ma.rotation_euler.x = r(20)
        asas(46, 14, 10, 8)
        pernas(-50, 26, 22, 14)
    elif q == 'golpe2' and voa:
        c.location, c.rotation_euler.x = (0, -A * 0.3, A + 5), r(-4)
        pescoco([a + 34 / len(base) for a in base], -10)
        ma.rotation_euler.x = r(26)
        asas(10, -16, -20, 8)
        pernas(-26, 20, 10, 16)
    elif q in ('golpe1', 'golpe2'):
        um = q == 'golpe1'
        c.location, c.rotation_euler.x = (0, A * 0.06 if um else -A * 0.16, A * (1.0 if um else 0.92)), r(-9 if um else 12)
        pescoco(e['arma'] if um else e['bica'], e.get('cab_golpe', (4, 8))[0 if um else 1])
        ma.rotation_euler.x = r(20 if um else 26)
        if ab:
            asas(38, 10, 6, 6)
        B.firma(J, {'e': (-A * 0.08, 0), 'd': (A * 0.08, 0)})
    elif q == 'dano':
        c.location.z, c.rotation_euler = A * 0.94, (r(6), r(10), 0)
        pescoco([a - 10 for a in base], -6)
        cb.rotation_euler.z, ma.rotation_euler.x = r(20), r(24)
        B.firma(J)
    elif q == 'caido':
        c.location, c.rotation_euler = (0, 0, e['tronco'][2][3] * 0.9), (r(8), r(156), 0)
        pescoco([24 + 6 * i for i in range(len(base))], 70)
        asas(-14, 6, 4)
        for s in (-1, 1):                                 # asas caídas, meio fechadas
            J['aberta'][s].rotation_euler.z, J['ante'][s].rotation_euler.z, J['maoa'][s].rotation_euler.z = r(s * 62), r(-s * 34), r(s * 26)
        pernas(20, 40, 20)
    else:
        B.firma(J)
    if 'depois' in e:
        e['depois'](J, q)


def corticol(J):
    def cara(J, cb, ma):
        Pele([(0, 4, 0.4, 2, 2.4), (0, 0, 1.4, 4.2, 4.2), (0, -3.6, 1, 3.4, 3.4), (0, -5.4, 0.4, 1.8, 2)]).faz('cranio', 'areia', cb)
        cone('bico', [(0, -4.6, 0.8), (0, -7, 0.6), (0, -8.8, -0.4)], (1.5, 1.1, 0.1), 'bico', cb, 8)
        cone('bico2', [(0, 0, 0), (0, -2.6, -0.2)], (0.9, 0.1), 'bico', ma, 6)
        for s in (-1, 1):
            olho('o%d' % s, (3.2 * s, -1.8, 2), 1.0, 'olho', cb, s)
            cone('risca%d' % s, [(2.4 * s, -4.4, 1.4), (3.7 * s, -1.4, 0.6), (3.6 * s, 2.6, 1)], (0.5, 0.8, 0.3), 'preto', cb, 6)
        cone('garganta', [(0, -4, -1.4), (0, -2, -3), (0, 1, -4)], (1.2, 2, 1.6), 'preto', cb, 8)
    ave(J, dict(nome='corticol', alt=14, pele='areia', cara=cara, mand_em=(0, -4.8, -0.4),
        tronco=[(0, -11, 4.6, 2.4, 3), (0, -8, 2.6, 6, 6.4), (0, -1, 0, 8, 7.6), (0, 7, -0.6, 6.6, 6), (0, 13, 0.4, 3, 3)],
        penas=((170, 'areia', dict(comp=3, grosso=1.1, ang=(90, 270))), (60, 'peito', dict(comp=3.2, grosso=1.2, ang=(120, 240), de=(0.2, 0.5))), (50, 'preto', dict(comp=2.6, grosso=1.1, ang=(110, 250), de=(0.16, 0.24))), (60, 'claro', dict(comp=2.8, grosso=1.1, ang=(110, 250), de=(0.6, 0.95)))),
        pesc_em=(0, -7.6, 5.6), pesc_pena=2.4, pescoco=[(4, 4.6, 3.6, 24, 'areia', 40), (4, 3.6, 3.0, -8, 'ferrugem', 30)],
        rabo_em=(0, 12, 0.6), rabo=(7, 14, 3, 5, -1.6, ('asa', 'areia2')), asa=((6, -5, 4), 13, 15, ('asa', 'areia2'), ('ouro', 'areia2', 'areia'), 'asa'), asa_fechada=(20, 6, -10),
        perna=((3, 0.6, -4), (5.4, 5, 3), ((3, 1.8), (1.6, 1.1), (1, 0.95)), 3.6, ('areia', 'claro', 'pata'), 24), passo=4, sobe=3, voo=12, voa_pesc=[70, 30], voa_perna=(60, 30, 20)))


def milhafre(J):
    def cara(J, cb, ma):
        Pele([(0, 4, 0.4, 2.6, 3), (0, 0, 1.4, 4.6, 4.6), (0, -4, 1, 4, 3.9), (0, -7, 0.2, 2.4, 2.6)]).faz('cranio', 'cinza', cb)
        pelos('capuz', Pele([(0, -5, 1.2, 4, 4), (0, 0, 1.4, 4.7, 4.7), (0, 4, 0, 3, 3)]), 50, 'cinza', cb, 2.6, 0.9, ang=(-90, 90), solta=0.3)
        cone('bico', [(0, -5.8, 0.8), (0, -8.8, 1), (0, -11, -0.4), (0, -11.2, -3)], (2, 1.7, 1.1, 0.1), 'bico', cb, 10)
        bola('cera', 1.7, (0, -6.8, 1.2), 'cera', cb, esc=(1, 1, 0.8))
        cone('bico2', [(0, 0, 0), (0, -3.4, -0.4)], (1.2, 0.2), 'bico', ma, 8)
        for s in (-1, 1):
            olho('o%d' % s, (3.7 * s, -3, 2), 1.25, 'olho', cb, s)
            cone('sobr%d' % s, [(2 * s, -5.8, 3), (4.4 * s, -3, 3.8), (4.4 * s, 0, 3.4)], (0.4, 0.9, 0.3), 'asa', cb, 6)

    def dep(J, q):
        J['galho'].scale = (1, 1, 1) if q.startswith('voa') or q == 'golpe1' else (0.001,) * 3
    ave(J, dict(nome='milhafre', alt=21, pele='pardo', cara=cara, mand_em=(0, -5.4, -1), depois=dep,
        tronco=[(0, -11, 8, 3, 3.6), (0, -8, 5.4, 6, 6.4), (0, -1, 1.4, 7.6, 8), (0, 7, -2, 6, 6), (0, 14, -5, 3, 3)],
        penas=((230, 'pardo', dict(comp=3.8, grosso=1.2, ang=(90, 270))), (90, 'pardo2', dict(comp=3.8, grosso=1.0, ang=(90, 270))), (120, 'asa', dict(comp=3.8, grosso=1.2, ang=(-90, 90)))),
        pesc_em=(0, -7.4, 9), pescoco=[(4.6, 5, 4.2, 26, 'pardo', 50), (4, 4.2, 3.8, -6, 'pardo', 40)],
        rabo_em=(0, 13, -4), rabo=(8, 21, 4.2, 5.5, 2.0, ('pardo2', 'asa')), asa=((5, -5, 7), 21, 21, ('asa', 'pardo2'), ('pardo', 'pardo2'), 'preto2'), asa_fechada=(29, 7.4, -22),
        perna=((3.6, 1, -3), (9, 8, 4), ((4.4, 2.4), (2.2, 1.4), (1.3, 1.1)), 5, ('pardo', 'pardo', 'pata'), 40), passo=5, sobe=4, voo=14, voa_pesc=[66, 22], voa_perna=(20, 34, -6)))
    g = J['galho'] = vazio('galho', (0, 3, -19), J['corpo'])      # o galho em brasa
    cone('gal', [(-15, 0, 0), (-4, 0.6, 1), (6, 0, 0), (15, -0.6, 1.4)], (1.1, 1.3, 1.3, 1.1), 'madeira', g, 8)
    cone('gal2', [(4, 0, 0.6), (8, 1, 4), (11, 1, 6)], (0.8, 0.7, 0.3), 'madeira', g, 6)
    for k, (x, ra, m) in enumerate(((13, 2.2, 'brasa'), (16, 1.9, 'fogo'), (11, 1.6, 'fogo'), (15, 1.3, 'chama'))):
        bola('br%d' % k, ra, (x, 0, 1 + k * 0.4), m, g, seg=10)
    for k in range(6):
        cone('ch%d' % k, [(12 + k * 0.9, 0, 1.4), (12.6 + k * 0.8, 1.2, 5 + k % 3), (12 + k * 0.9, 3 + k % 2, 8.4 + k % 3 * 1.6)], (1.7, 1.2, 0.1), ('fogo', 'chama', 'brasa')[k % 3], g, 6)


def pernalta(J):
    def cara(J, cb, ma):
        Pele([(0, 3.6, 0, 2.4, 2.8), (0, 0, 1, 4, 4), (0, -4, 0.6, 3.4, 3.4), (0, -6.4, -0.4, 2.6, 2.8)]).faz('cranio', 'rosa', cb)
        cone('bico', [(0, -5, 0), (0, -9.4, -0.6), (0, -13, -3.4), (0, -14, -7.4)], (2.7, 2.6, 2.1, 0.5), 'bico', cb, 12)
        cone('bicop', [(0, -11.8, -2.2), (0, -13.6, -4.6), (0, -14, -8.4)], (2.3, 2.0, 0.3), 'preto', cb, 12)
        cone('bico2', [(0, 0, 0), (0, -4.6, -1), (0, -7.4, -4)], (1.9, 1.7, 0.4), 'bico', ma, 8)
        for s in (-1, 1):
            olho('o%d' % s, (3.2 * s, -2.4, 1.8), 1.0, 'olho', cb, s)
    ave(J, dict(nome='pernalta', alt=72, pele='rosa', cara=cara, mand_em=(0, -5.4, -2), dedos=(-30, 0, 30), palmada=True, golpe_voando=False,
        tronco=[(0, -18, 6, 4, 5), (0, -13, 3.6, 9, 10), (0, -2, 0.6, 12, 12.4), (0, 10, -1, 10, 9.6), (0, 19, -2, 5, 5), (0, 23, -3, 2, 2)],
        penas=((270, 'rosa', dict(comp=4.6, grosso=1.6)), (110, 'rosa2', dict(comp=5, grosso=1.6)), (60, 'claro', dict(comp=4.6, grosso=1.6, ang=(110, 250)))),
        pesc_em=(0, -14, 6), pesc_pena=2.4, pescoco=[(13, 5.6, 4, 66, 'rosa', 60), (14, 4, 3.2, -26, 'rosa', 44), (14, 3.2, 2.9, -46, 'rosa', 40), (13, 2.9, 2.8, -14, 'rosa', 34), (10, 2.8, 2.9, 52, 'rosa', 26)],
        rabo_em=(0, 20, -1), rabo=(5, 10, 4, 7, -1, ('rosa2', 'rosa')), rabo_ang=-24, asa=((8, -8, 6), 26, 24, ('rosa2', 'rosa'), ('rosa3', 'rosa2'), 'preto2'), asa_fechada=(32, 9.4, -10),
        perna=((4.4, 3, -8), (12, 33, 31), ((4.6, 2.2), (1.9, 1.7), (1.6, 1.4)), 8, ('rosa', 'pata', 'pata'), 26), passo=11, sobe=12, voo=20, voa_pesc=[84, 92, 92, 92, 90], voa_perna=(84, 4, 4),
        arma=[30, -6, -30, -24, 40], bica=[88, -2, -18, 14, 46]))
    e = J['e']

    def dep(J, q):
        if q == 'come':                                   # filtra a salmoura, de cabeça para baixo
            for o, a in zip(J['pesc'], (96, 58, 22, -6, -4)):
                o.rotation_euler.x = r(a)
            J['cabeca'].rotation_euler.x = r(-14)
        if q == 'parado':                                 # dorme numa perna só
            P = J['pernas']['d']
            for o, a in zip(P['nos'], (-24, 112, -100)):
                o.rotation_euler.x = r(a)
    e['depois'] = dep


def vigia(J):
    def cara(J, cb, ma):
        Pele([(0, 9, 0, 4, 5), (0, 2, 2.4, 9, 9), (0, -7, 2, 9, 8.6), (0, -13, 0, 7.6, 7)]).faz('cranio', 'cinza', cb)
        for k in range(9):                                # topete ralo da nuca
            cone('top%d' % k, [((k - 4) * 0.8, 6, 7), ((k - 4) * 1.1, 11, 11), ((k - 4) * 1.5, 16, 9 + k % 3)], (1.3, 0.9, 0.1), 'cinza2', cb, 6)
        cone('bico', [(0, -9, 1), (0, -17, 1.6), (0, -27, 1), (0, -34, -1.4), (0, -36.6, -6)], (7.8, 8.8, 7.4, 4, 0.3), 'bico', cb, 18)
        cone('quilha', [(0, -9, 8), (0, -20, 9.4), (0, -31, 5), (0, -35, 0)], (1.2, 1.4, 1.1, 0.5), 'bico2', cb, 8)
        for k, (x, y, z) in enumerate(((5, -18, 6), (-6, -24, 3), (6.6, -26, 1), (-4, -14, 7), (2, -29, 6.4))):
            bola('mn%d' % k, 1.7, (x, y, z), 'bico2', cb, esc=(1, 1.6, 0.7), seg=8)
        cone('bico2', [(0, 2, 0), (0, -9, -1.4), (0, -20, -0.4), (0, -25, 0.4)], (6, 7.4, 5, 0.8), 'bico3', ma, 16)
        for s in (-1, 1):
            olho('o%d' % s, (8 * s, -7.4, 5), 2.3, 'olho', cb, s)
            cone('sobr%d' % s, [(4.4 * s, -13, 7.4), (9 * s, -8, 9), (9.4 * s, -2, 8)], (0.6, 1.5, 0.5), 'cinza2', cb, 8)
    ave(J, dict(nome='vigia', alt=70, pele='cinza', cara=cara, mand_em=(0, -10, -4), golpe_voando=False, abre_asa=True,
        tronco=[(0, -22, 14, 6, 7), (0, -17, 9, 14, 16), (0, -4, 1, 18, 19), (0, 11, -4, 15, 15), (0, 23, -7, 8, 8), (0, 29, -9, 3, 3)],
        penas=((330, 'cinza', dict(comp=6, grosso=2)), (140, 'cinza2', dict(comp=6.4, grosso=1.9)), (60, 'claro', dict(comp=7, grosso=1.2, ang=(130, 230), de=(0.05, 0.4), solta=0.5))),
        pesc_em=(0, -16, 15), pesc_pena=5, pescoco=[(16, 9.4, 7.4, 30, 'cinza', 70), (16, 7.4, 6.4, -14, 'cinza', 60), (13, 6.4, 6.6, -10, 'cinza', 50)],
        rabo_em=(0, 25, -8), rabo=(7, 20, 6.4, 6, -1, ('cinza2', 'asa')), rabo_ang=-18, asa=((12, -12, 13), 42, 40, ('asa', 'cinza2'), ('cinza', 'cinza2'), 'preto2'), asa_fechada=(54, 15, -20),
        perna=((7, 3, -10), (22, 27, 23), ((8, 4), (3.2, 2.7), (2.5, 2.5)), 13, ('cinza', 'pata', 'pata'), 60), passo=13, sobe=12, voo=20, voa_pesc=[40, 74, 96], voa_perna=(76, 8, 6),
        arma=[4, -22, -14], bica=[64, 58, 36], cab_golpe=(-6, 34)))


def casuar(J):
    def cara(J, cb, ma):
        Pele([(0, 5, 0, 3, 3.6), (0, 0, 1.4, 5, 5), (0, -5, 0.8, 4.4, 4.2), (0, -8, 0, 3, 3)]).faz('cranio', 'azul', cb)
        cone('casco', [(0, -5, 4), (0, -2, 11), (0, 3, 14), (0, 7, 10)], (1.6, 2.7, 2.4, 0.8), 'chifre', cb, 10)
        cone('bico', [(0, -6, 0.6), (0, -11, 0.4), (0, -15, -1.4)], (2.7, 2.1, 0.2), 'bico', cb, 10)
        cone('bico2', [(0, 0, 0), (0, -5, -0.4)], (2, 0.3), 'bico', ma, 8)
        for s in (-1, 1):
            olho('o%d' % s, (4.2 * s, -3, 2.4), 1.4, 'olho', cb, s)
            cone('barb%d' % s, [(1.6 * s, -1, -4), (2.2 * s, -3, -10), (2 * s, -3, -17)], (1.3, 1.9, 1.0), 'vermelho', cb, 8)
    ave(J, dict(nome='casuar', alt=80, pele='preto2', cara=cara, mand_em=(0, -7, -1.4), golpe_voando=False, dedos=(-34, 0, 34),
        tronco=[(0, -26, 8, 7, 8), (0, -20, 5, 17, 19), (0, -4, 1, 22, 23), (0, 13, -2, 20, 20), (0, 27, -7, 11, 12), (0, 34, -12, 3, 4)],
        penas=((620, 'preto2', dict(comp=13, grosso=1.3, solta=0.3, desce=0.8)), (260, 'pluma', dict(comp=13, grosso=1.1, solta=0.35, desce=0.8))),
        pesc_em=(0, -21, 12), pesc_pena=3, pescoco=[(15, 9, 6, 34, 'preto2', 60), (14, 5.4, 4.4, -6, 'vermelho', 0), (15, 4.4, 4, -22, 'azul', 0)],
        rabo_em=(0, 28, -8), rabo=(5, 14, 5, 8, 0, ('preto2', 'pluma')), rabo_ang=-40, asa=((14, -10, 8), 10, 8, ('preto2', 'pluma'), ('preto2',), 'pluma'), asa_fechada=(20, 6, -20),
        perna=((8, 3, -10), (26, 31, 26), ((11, 5.4), (4.6, 3.8), (3.7, 3.5)), 14, ('preto2', 'pata', 'pata'), 60), passo=17, sobe=15,
        arma=[4, -20, -24], bica=[70, 40, 10]))


# ---------- corpo comprido: cobra, nada-sal, dorminhoco ----------
def comprido(J, nome, n, comp, raio, mats, desenho=None):
    """Corpo de n gomos presos numa curva. raio(t) = (meia largura, meia altura); mats(t, faixa) = cor."""
    raiz = J['raiz'] = vazio(nome, (0, 0, 0))
    J['corpo'] = vazio('corpo', (0, 0, 0), raiz)
    J['gomos'], J['g'] = [], comp / n
    g = comp / n
    for k in range(n):
        o = vazio('gomo%d' % k, (0, 0, 0), J['corpo'])
        o.rotation_mode = 'QUATERNION'
        s = Pele([(0, g * (u - 0.2) * 1.0, 0, *raio(min(1, max(0, (k + u - 0.2) / n)))) for u in (0, 0.35, 0.7, 1.05, 1.4)])
        s.faz('gm%d' % k, mats(k / n), o, aneis=6, lados=20)
        if desenho:
            desenho(k, k / n, s, o)
        J['gomos'].append(o)


def curva(J, f, chao=-1.0):
    """Assenta os gomos na curva f(s) -> (x, y, z), s em unidades desde a cabeça."""
    from mathutils import Matrix
    g = J['g']
    for k, o in enumerate(J['gomos']):
        a, b = Vector(f(k * g)), Vector(f((k + 1) * g))
        d = (b - a).normalized()
        lado = d.cross(Vector((0, 0, 1)))
        lado = lado.normalized() if lado.length > 0.05 else Vector((1, 0, 0))
        M = Matrix((lado, d, lado.cross(d))).transposed()
        o.location, o.rotation_quaternion = a, M.to_quaternion()
        o.scale = (0.001,) * 3 if max(a.z, b.z) < chao else (1, 1, 1)      # o que está debaixo do chão não aparece
    return Vector(f(0)), (Vector(f(0)) - Vector(f(g))).normalized()


def poe_cabeca(J, p, d, inc=0.0):
    J['cabeca'].location = p
    J['cabeca'].rotation_euler = (r(inc) + math.asin(max(-1, min(1, d.z))) * -1, 0, math.atan2(d.x, -d.y))


def anda_curva(pontos):
    """Curva de comprimento conhecido por pontos soltos."""
    P = [Vector(p) for p in pontos]
    L = [0]
    for a, b in zip(P, P[1:]):
        L.append(L[-1] + (b - a).length)

    def f(s):
        s = max(0, s)
        for i in range(len(P) - 1):
            if s <= L[i + 1] or i == len(P) - 2:
                return P[i] + (P[i + 1] - P[i]) * ((s - L[i]) / max(1e-6, L[i + 1] - L[i]))
    return f


def monte_areia(J, nome, partes, mat, pai, sd):
    rnd = random.Random(sd)
    for k, (x, y, rx, ry, h) in enumerate(partes):
        bola('%s%d' % (nome, k), 1, (x, y, -h * 0.25), mat, pai, esc=(rx, ry, h), seg=24)
        for j in range(int(rx)):
            a = rnd.uniform(0, 6.28)
            bola('%sg%d_%d' % (nome, k, j), rnd.uniform(0.5, 1.1), (x + math.cos(a) * rx * 1.02, y + math.sin(a) * ry * 1.02, 0.2), mat, pai, seg=6)


def enterradeira(J):
    def des(k, t, s, o):
        rnd = random.Random(k)
        if k % 3 == 0 and t < 0.94:
            for a in (0, 62, -62):
                p, n, _ = s.ponto(0.5, a)
                m = bola('losango%d%d' % (k, a), s.sec[2][3] * (0.62 if a == 0 else 0.36), tuple(p - n * 0.25), 'mancha', o, esc=(1.1, 0.9, 0.3), seg=12)
                m.rotation_mode = 'QUATERNION'
                m.rotation_quaternion = n.to_track_quat('Z', 'Y')
        for j in range(12):
            p, n, tg = s.ponto(rnd.uniform(0.2, 0.8), rnd.uniform(-100, 100))
            cone('qu%d_%d' % (k, j), [tuple(p - n * 0.2), tuple(p + tg * 0.9 + n * 0.45)], (0.6, 0.12), 'escura' if j % 4 == 0 else 'areia2', o, 4)
    ra = lambda t: ((lambda w: (w, w * 0.86))(5.6 * min(1, 0.5 + t * 2.4) * (1 - max(0, t - 0.5) ** 1.5 * 2.55)))
    comprido(J, 'enterradeira', 36, 150, ra, lambda t: 'preto2' if t > 0.95 else 'areia', des)
    cb = J['cabeca'] = vazio('cabeca', (0, 0, 0), J['corpo'])
    Pele([(0, 3, 0, 3, 2.8), (0, -1, 0.3, 6.6, 3.7), (0, -6, 0.3, 6.6, 3.7), (0, -11, -0.3, 4.4, 2.8), (0, -14, -0.7, 2.7, 1.9)]).faz('cranio', 'areia', cb)
    ma = J['mandibula'] = vazio('mandibula', (0, -1, -1.9), cb)
    Pele([(0, 1, 0, 4.6, 1.4), (0, -6, -0.2, 4.8, 1.4), (0, -12, 0.1, 2.4, 0.9)]).faz('queixo', 'claro', ma)
    Pele([(0, 0, 0.9, 3.8, 0.8), (0, -6, 0.8, 3.9, 0.7), (0, -11, 0.9, 1.8, 0.5)]).faz('boca', 'boca', ma)
    for s in (-1, 1):
        olho('o%d' % s, (3.4 * s, -7, 3.5), 1.35, 'olho', cb, s)
        cone('chifre%d' % s, [(3.6 * s, -6, 4), (4.4 * s, -5.6, 7.4), (4.8 * s, -4, 10)], (1.4, 1.0, 0.1), 'areia2', cb, 8)
        cone('presa%d' % s, [(1.9 * s, -10.6, -1.4), (1.9 * s, -10.8, -3.8), (1.8 * s, -9.6, -6)], (0.8, 0.6, 0.05), 'dente', cb, 6)
        cone('faixa%d' % s, [(5 * s, -8, 1.6), (6.4 * s, -3, 1), (4 * s, 2.6, 0.8)], (0.6, 0.9, 0.3), 'mancha', cb, 6)
        fio('ling%d' % s, [(0, -12, 0.8), (0, -18, 0.6), (1.6 * s, -22, 1.2)], 0.4, 'preto', ma)
    ar = J['areia'] = vazio('areia', (0, 0, 0), J['raiz'])
    monte_areia(J, 'mo', ((0, 0, 11, 13, 3.0), (9, 9, 9, 6, 2.0), (-7, 11, 9, 6, 1.8), (2, 18, 10, 5, 1.8)), 'chao', ar, 2)


def pose_enterradeira(J, q):
    ma = J['mandibula']
    ma.rotation_euler.x = 0
    J['corpo'].location = (0, 0, 0)
    J['areia'].scale = (1, 1, 1) if q == 'enterrada' else (0.001,) * 3

    def rolo(alto, frente, sobe):                         # enrolada, com o pescoço em S
        pts = [(0, -frente, alto), (3, -frente + 9, alto * 0.72 + sobe), (6, -frente + 17, alto * 0.45), (13, -3, 5)]
        for i in range(44):
            a, ra = 0.2 + i * 0.32, 15 + i * 0.16 if i > 12 else 13 + i * 0.3
            pts.append((math.cos(a) * ra, math.sin(a) * ra * 0.95 + 4, 6.5 - min(i, 18) * 0.13))
        return anda_curva(pts)
    if q[:5] in ('passo', 'corre'):                       # anda de lado, em laços que se erguem do chão
        g, w = q.startswith('corre'), (int(q[5:]) - 1) / 8 * 2 * math.pi
        am = 21 if g else 18
        pts = []
        for i in range(90):
            u = i / 89
            a = u * 4 * math.pi + w
            pts.append((math.sin(a) * am * (0.35 + 0.65 * min(1, u * 4)) + (u - 0.4) * 12, -34 + u * 84, 4.6 + max(0, math.cos(a)) * (5 if g else 3.4)))
        p, d = curva(J, anda_curva(pts))
        d = (d + Vector((0, -1.6, 0))).normalized()
        poe_cabeca(J, p, d, -4)
    elif q == 'golpe2':
        pts = [(0, -66, 20), (1, -46, 20), (-4, -26, 14), (5, -8, 6), (15, 6, 5), (2, 20, 5), (-16, 10, 5), (-10, -8, 5), (8, -6, 9), (18, 12, 8), (0, 24, 8)]
        p, d = curva(J, anda_curva(pts))
        poe_cabeca(J, p, d, 10)
        ma.rotation_euler.x = r(66)
    elif q == 'caido':
        pts = [(-20, -26, 4), (-8, -30, 5), (6, -20, 5), (2, -4, 5), (-14, 4, 5), (-10, 20, 5), (10, 22, 5), (24, 10, 4), (34, 22, 3), (30, 40, 3)]
        p, d = curva(J, anda_curva(pts))
        poe_cabeca(J, p, d, 0)
        J['cabeca'].rotation_euler.y = r(150)
        ma.rotation_euler.x = r(30)
    else:
        al = {'golpe1': 32, 'dano': 16, 'enterrada': 8}.get(q, 17)
        fr = {'golpe1': -4, 'dano': 4}.get(q, 13)
        p, d = curva(J, rolo(al, fr, 4 if q == 'golpe1' else 1))
        poe_cabeca(J, p, Vector((0.2 if q == 'dano' else 0, -1, 0)).normalized(), 0)
        ma.rotation_euler.x = r({'golpe1': 34, 'dano': 24}.get(q, 0))
        if q == 'enterrada':
            for o in J['gomos'][3:]:
                o.scale = (0.001,) * 3
            J['corpo'].location = (0, 9, -10.6)


def nadasal(J):
    def des(k, t, s, o):
        rnd = random.Random(k)
        if t > 0.1:                                       # nadadeira baixa que corre o lombo e corta a crosta
            h = 6.5 * math.sin(min(1, t * 1.15) * math.pi) + 1.6
            for j in range(3):
                p, n, tg = s.ponto(0.2 + j * 0.27, 0)
                cone('nad%d_%d' % (k, j), [tuple(p - n), tuple(p + n * h * 0.6 + tg * 1.4), tuple(p + n * h + tg * 4)], (1.3, 1.0, 0.15), 'rosa', o, 6)
        for j in range(7):
            p, n, _ = s.ponto(rnd.uniform(0.2, 0.8), rnd.choice((-1, 1)) * rnd.uniform(20, 95))
            bola('pi%d_%d' % (k, j), rnd.uniform(0.7, 1.7), tuple(p - n * 0.25), ('mancha', 'sal')[j % 2], o, esc=(1, 1, 0.8), seg=8)
    ra = lambda t: ((lambda w: (w, w * 1.05))(12.5 * min(1, 0.72 + t * 1.7) * (1 - max(0, t - 0.35) ** 1.4 * 1.65)))
    comprido(J, 'nadasal', 30, 190, ra, lambda t: 'pele', des)
    cb = J['cabeca'] = vazio('cabeca', (0, 0, 0), J['corpo'])
    Pele([(0, 6, 0, 8, 8.6), (0, -2, 1.4, 11, 10), (0, -12, 1.4, 11, 8.6), (0, -22, 0, 8.6, 6.6), (0, -30, -1.4, 5.4, 4.6), (0, -33, -1.6, 3, 3)]).faz('cranio', 'pele', cb)
    Pele([(0, -14, 5, 6, 5), (0, -24, 3, 5.6, 4.4), (0, -33, 0.6, 3.6, 2.8), (0, -35, 0, 1.6, 1.6)]).faz('escudo', 'couro', cb)      # focinho de cavar
    ma = J['mandibula'] = vazio('mandibula', (0, -4, -5.6), cb)
    Pele([(0, 3, 0, 8, 4), (0, -10, -0.6, 7.6, 3.4), (0, -22, 0.2, 4.6, 2.2), (0, -26, 0.6, 2, 1.2)]).faz('queixo', 'claro', ma)
    Pele([(0, 0, 2, 6.4, 2), (0, -12, 1.4, 6.2, 1.6), (0, -23, 1.4, 3.2, 0.9)]).faz('boca', 'boca', ma)
    for s in (-1, 1):
        for k in range(7):
            y = -8 - k * 3.4
            w = 7.4 - k * 0.6
            cone('dc%d%d' % (s, k), [(w * s, y - 2, -3), (w * 0.9 * s, y - 1, -9.4 + k * 0.4)], (0.95, 0.05), 'dente', cb, 6)
            cone('db%d%d' % (s, k), [((w - 1) * s, y + 4, 1), ((w - 1.4) * s, y + 4.6, 7 - k * 0.4)], (0.85, 0.05), 'dente', ma, 6)
        for k in range(3):                                # guelras; não tem olhos, só a pele fechada
            cone('gue%d%d' % (s, k), [(9.6 * s, 0 + k * 3.4, 5), (11.4 * s, 1 + k * 3.4, 0), (9.6 * s, 0.6 + k * 3.4, -5)], (0.4, 1.0, 0.3), 'boca', cb, 6)
        bola('cego%d' % s, 1.7, (8.6 * s, -15, 4.6), 'mancha', cb, esc=(0.5, 1.2, 0.8))
        o = J['mao%d' % s] = vazio('mao%d' % s, (10 * s, 20, -2), J['corpo'])      # as mãos de toupeira
        cone('br%d' % s, [(0, 0, 0), (7 * s, -4, -1), (12 * s, -10, -4)], (5, 4.6, 4.4), 'pele', o, 10)
        for k in range(4):
            cone('ga%d%d' % (s, k), [((11 + k * 1.4) * s, -11 - (3 - k) * 0.6, -4), ((14 + k * 2.6) * s, -19 + k * 1.4, -4), ((14 + k * 3) * s, -26 + k * 2.4, -7)], (1.7, 1.4, 0.15), 'garra', o, 8)
    cr = J['crosta'] = vazio('crosta', (0, 0, 0), J['raiz'])       # placas de sal erguidas em volta do buraco
    rnd = random.Random(6)
    for k in range(17):
        a = k / 17 * 2 * math.pi
        d = 21 + rnd.uniform(-2, 4)
        caixa('pl%d' % k, (rnd.uniform(8, 13), rnd.uniform(6, 9), 2.4), (math.cos(a) * d, math.sin(a) * d * 0.95 + 10, 2.6), ('sal', 'sal2')[k % 2], cr, 0.7, rot=(r(-38) , r(rnd.uniform(-10, 10)), a - math.pi / 2))
    for k in range(20):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(24, 36)
        caixa('gr%d' % k, (rnd.uniform(2, 4),) * 3, (math.cos(a) * d, math.sin(a) * d + 10, 1), 'sal', cr, 0.5, rot=(a, a, a))
    J['sulco'] = []
    for i in range(4):                                    # a crosta que incha e racha quando ele passa por baixo
        s = vazio('sulco%d' % i, (0, 0, 0), J['raiz'])
        rn = random.Random(20 + i)
        for k in range(26):
            y = -40 + k * 5
            h = 9 * math.exp(-((y + 18 + (i % 2) * 2) / 26) ** 2) + 2.2
            for lado in (-1, 1):
                caixa('su%d' % k, (rn.uniform(8, 13), rn.uniform(6, 9), 2.2), (lado * (4.4 + rn.uniform(0, 2)), y + rn.uniform(-1, 1), h * 0.72), ('sal', 'sal2')[rn.random() < 0.4], s, 0.6, rot=(r(rn.uniform(-9, 9)), r(lado * (20 + h * 2.6)), r(rn.uniform(-14, 14))))
        J['sulco'].append(s)


def pose_nadasal(J, q):
    ma = J['mandibula']
    ma.rotation_euler.x = 0
    J['corpo'].location = (0, 0, 0)
    for i, s in enumerate(J['sulco']):
        s.scale = (1, 1, 1) if q == 'sob%d' % (i + 1) else (0.001,) * 3
    J['crosta'].scale = (1, 1, 1) if q in ('golpe1', 'golpe2', 'dano') else (0.001,) * 3
    if q.startswith('sob'):
        J['corpo'].location = (0, 0, -400)
        J['corpo'].scale = (0.001,) * 3
        return
    J['corpo'].scale = (1, 1, 1)
    maos = 1
    if q[:5] in ('passo', 'corre') or q == 'parado':
        g, w = q.startswith('corre'), (int(q[5:]) - 1) / 8 * 2 * math.pi if q != 'parado' else 0.6
        am = 15 if g else 11
        pts = [(math.sin(i / 89 * 3.4 * math.pi - w) * am * (0.15 + 0.85 * min(1, i / 40)), -52 + i / 89 * 170, 12 - i / 89 * 8) for i in range(90)]
        p, d = curva(J, anda_curva(pts))
        for s in (-1, 1):
            J['mao%d' % s].location = (10 * s + pts[14][0], -22, 9)
            J['mao%d' % s].rotation_euler = (r(math.sin(w + s) * 14), 0, r(math.sin(w + (0 if s > 0 else math.pi)) * 26 * s))
        poe_cabeca(J, p, (d + Vector((0, -1, 0))).normalized(), 0)
    elif q == 'caido':
        pts = [(-14, -60, 9), (-2, -42, 10), (14, -20, 12), (10, 6, 12), (-10, 28, 10), (-6, 56, 7), (16, 76, 5), (30, 98, 4)]
        p, d = curva(J, anda_curva(pts))
        poe_cabeca(J, p, d, 0)
        J['cabeca'].rotation_euler.y, ma.rotation_euler.x = r(110), r(26)
        for s in (-1, 1):
            J['mao%d' % s].location, J['mao%d' % s].rotation_euler = (12 + 9 * s, -24, 9), (0, r(60), 0)
    else:                                                 # de pé, saindo do buraco
        frente, alto = {'golpe1': (-4, 92), 'golpe2': (56, 44), 'dano': (8, 74)}[q]
        pts = [(0, -frente, alto), (0, -frente + 12, alto + 5), (0, -frente * 0.4 + 16, alto * 0.86), (0, 12, alto * 0.5), (0, 11, 0), (0, 11, -140)]
        if q == 'golpe2':
            pts = [(0, -56, 30), (0, -40, 42), (0, -20, 50), (0, 2, 40), (0, 11, 18), (0, 11, 0), (0, 11, -140)]
        S = [Vector(catmull([tuple(p) for p in pts], i / 60)) for i in range(61)]
        f = anda_curva(S)
        p, d = curva(J, f)
        poe_cabeca(J, p, Vector((0.3 if q == 'dano' else 0, -1, 0.15 if q != 'golpe2' else -0.5)).normalized(), 0)
        ma.rotation_euler.x = r({'golpe1': 40, 'golpe2': 46, 'dano': 26}[q])
        m = f(34)
        for s in (-1, 1):
            J['mao%d' % s].location = (9 * s, m.y, m.z)
            J['mao%d' % s].rotation_euler = (r(-30 if q == 'golpe1' else 20), 0, r(-20 * s))


def dorminhoco(J):
    def des(k, t, s, o):
        rnd = random.Random(k)
        for j in range(16):
            p, n, tg = s.ponto(0.2 + (j % 3) * 0.24, -105 + (j // 3) * 42 + (j % 3) * 14)
            bola('es%d_%d' % (k, j), 1.5 * (1 - t * 0.6), tuple(p - n * 0.5), ('pele2', 'pele', 'lama')[rnd.randrange(3)], o, esc=(1, 1.2, 0.6), seg=8)
        if t > 0.42:
            for sg in (0, 180):
                for j in range(3):
                    p, n, tg = s.ponto(0.2 + j * 0.27, sg)
                    h = 5.6 * math.sin((t - 0.42) / 0.58 * math.pi * 0.9 + 0.2)
                    cone('nd%d_%d_%d' % (k, sg, j), [tuple(p - n * 0.5), tuple(p + n * h + tg * 2.4)], (1.4, 0.2), 'pele2', o, 6)
    ra = lambda t: ((lambda w: (w, w * 1.1))(8.4 * min(1, 0.8 + t) * (1 - max(0, t - 0.4) ** 1.2 * 1.75)))
    comprido(J, 'dorminhoco', 18, 78, ra, lambda t: 'pele', des)
    cb = J['cabeca'] = vazio('cabeca', (0, 0, 0), J['corpo'])
    Pele([(0, 4, 0, 6, 7), (0, -3, 0.6, 7.6, 7.4), (0, -9, -0.6, 6.4, 5.4), (0, -13.6, -2, 4, 3.4)]).faz('cranio', 'pele', cb)
    ma = J['mandibula'] = vazio('mandibula', (0, -4, -4), cb)
    Pele([(0, 2, 0, 5.8, 2.8), (0, -5, 0, 5.4, 2.4), (0, -9, 0.6, 3, 1.5)]).faz('queixo', 'claro', ma)
    for s in (-1, 1):
        olho('o%d' % s, (5.6 * s, -8, 2.6), 1.2, 'olho', cb, s)
        cone('beico%d' % s, [(5.6 * s, -5, -3), (4.6 * s, -11, -3.4), (1 * s, -14.4, -3.4)], (0.8, 1.1, 0.8), 'claro', cb, 8)
        for n, y in (('f', 5), ('t', 40)):                # nadadeiras de fio, que usa como pernas
            o = J['fio%s%d' % (n, s)] = vazio('fio%s%d' % (n, s), (0, 0, 0), J['corpo'])
            cone('fi%s%d' % (n, s), [(5 * s, 0, 0), (11 * s, -2, -1), (17 * s, 1, -3.4), (22 * s, 6, -4)], (2.0, 1.4, 1.0, 0.15), 'pele2', o, 8)
    b = J['barro'] = vazio('barro', (0, 0, 0), J['raiz'])  # o casulo no barro rachado
    monte_areia(J, 'ba', ((0, 0, 20, 18, 7.4), (9, 7, 12, 10, 4.6), (-10, 5, 11, 10, 4)), 'lama', b, 8)
    rnd = random.Random(4)
    for k in range(9):
        a = k * 0.7
        cone('ra%d' % k, [(math.cos(a) * 3, math.sin(a) * 3, 5.6), (math.cos(a + .2) * 10, math.sin(a + .2) * 9, 5), (math.cos(a) * 17, math.sin(a) * 15, 1.8)], (0.9, 0.7, 0.3), 'racha', b, 6)
    bola('furo', 2.8, (0, 0, 5.6), 'preto', b, esc=(1, 0.9, 0.35))


def pose_dorminhoco(J, q):
    J['mandibula'].rotation_euler.x = r({'dano': 24, 'caido': 18}.get(q, 0))
    J['barro'].scale = (1, 1, 1) if q == 'dorme' else (0.001,) * 3
    J['corpo'].scale = (0.001,) * 3 if q == 'dorme' else (1, 1, 1)
    J['corpo'].location = (0, 0, -100 if q == 'dorme' else 0)
    if q == 'dorme':
        return
    g, w = q.startswith('corre'), (int(q[5:]) - 1) / 8 * 2 * math.pi if q[:5] in ('passo', 'corre') else 0.8
    am = 13 if g else 9
    pts = [(math.sin(i / 59 * 2.6 * math.pi - w) * am * (0.25 + 0.75 * i / 59), -28 + i / 59 * 78, 8 - i / 59 * 4) for i in range(60)]
    f = anda_curva(pts)
    p, d = curva(J, f)
    poe_cabeca(J, p, (d + Vector((0, -1, 0))).normalized(), 0)
    if q == 'caido':
        J['cabeca'].rotation_euler.y = r(40)
    for s in (-1, 1):
        for n, dist in (('f', 9), ('t', 42)):
            o = J['fio%s%d' % (n, s)]
            o.location = f(dist)
            o.rotation_euler = (0, r(8 * s), r(math.sin(w + (0 if (s > 0) == (n == 'f') else math.pi)) * 30 * s))


# ---------- besouro-de-orvalho ----------
def besouro(J):
    raiz = J['raiz'] = vazio('besouro', (0, 0, 0))
    raiz.scale = (1.25,) * 3
    c = J['corpo'] = vazio('corpo', (0, 0, 9), raiz)
    J['alt'] = 9
    el = Pele([(0, -5, 1, 5, 4), (0, -2, 1.6, 9, 7), (0, 6, 2, 11, 8.6), (0, 14, 1, 8, 6.6), (0, 19, -0.6, 3, 3)])
    el.faz('elitro', 'preto2', c)
    Pele([(0, -14, 0, 4, 3), (0, -11, 0.6, 7, 5), (0, -6, 1, 8, 5.6), (0, -3.6, 1, 6, 4.6)]).faz('torax', 'preto2', c)
    bola('cab', 4.0, (0, -15.6, -0.6), 'preto2', c, esc=(1, 0.95, 0.8))
    rnd = random.Random(3)
    for a in (-66, -40, -14, 14, 40, 66):                 # caneluras com bolinhas: é onde o orvalho junta
        for k in range(8):
            p, n, _ = el.ponto(0.2 + k * 0.085, a)
            bola('ca%d_%d' % (a, k), 1.0, tuple(p - n * 0.3), 'canelura', c, seg=8)
    J['gotas'] = vazio('gotas', (0, 0, 0), c)
    for k in range(15):
        p, n, _ = el.ponto(rnd.uniform(0.15, 0.9), rnd.uniform(-75, 75))
        ra = rnd.uniform(0.9, 2.0)
        bola('go%d' % k, ra, tuple(p + n * ra * 0.5), 'agua', J['gotas'], seg=10)
        bola('gb%d' % k, ra * 0.35, tuple(p + n * ra * 1.3 + Vector((-0.4, -0.4, 0.2))), 'brilho', J['gotas'], seg=6)
    for s in (-1, 1):
        bola('ol%d' % s, 1.1, (3.2 * s, -17, 0.4), 'olho', c, seg=8)
        fio('an%d' % s, [(2 * s, -18.6, 0), (5 * s, -23, 3), (9 * s, -25, 1)], 0.5, 'canelura', c)
        cone('mn%d' % s, [(1.6 * s, -18.4, -1.6), (2.4 * s, -21, -2), (0.6 * s, -22, -2)], (0.9, 0.7, 0.2), 'canelura', c, 6)
    J['patas'] = []
    for s in (-1, 1):
        for k, (y, fy, fx) in enumerate(((-9, -19, 13), (0, 0, 18), (7, 19, 15))):
            q = vazio('pq%d%d' % (s, k), (5.6 * s, y, -1), c)
            a = vazio('pa%d%d' % (s, k), (0, 0, 0), q)
            cone('fe', [(0, 0, 0), (0, 0, -6), (0, 0, -12)], (1.5, 1.7, 1.1), 'preto2', a, 8)
            b = vazio('pb%d%d' % (s, k), (0, 0, -11.6), a)
            cone('ti', [(0, 0, 0.4), (0, 0, -8), (0, 0, -15)], (1.1, 0.9, 0.3), 'canelura', b, 8)
            p = vazio('pp%d%d' % (s, k), (0, 0, -15), b)
            z = vazio('pz%d%d' % (s, k), (0, 0, 0), p)
            J['patas'].append(dict(q=q, a=a, b=b, p=p, pz=z, s=s, t='f' if k != 1 else 't', L=(11.6, 15), base=(5.6 * s, y, -1), rest=(fx * s, fy), sola=0))


def pose_besouro(J, q):
    c = J['corpo']
    c.rotation_mode = 'XYZ'
    c.location, c.rotation_euler = (0, 0, 9), (0, 0, 0)
    J['gotas'].scale = (1, 1, 1) if q == 'bebe' else (0.001,) * 3
    alvo = lambda P: (*P['rest'], 0)
    if q[:5] in ('passo', 'corre'):
        t = (int(q[5:]) - 1) / 8
        c.rotation_euler = (0, r(math.sin(2 * math.pi * t) * 3), r(math.sin(2 * math.pi * t) * 3))

        def alvo(P):
            v, h = passada(t + (0 if (P['s'] > 0) == (P['t'] == 'f') else 0.5), 0.55)
            return P['rest'][0], P['rest'][1] - v * (7 if q[0] == 'c' else 5), h * 4
    elif q == 'bebe':                                     # de cabeça para baixo na crista da duna: o orvalho escorre para a boca
        c.location, c.rotation_euler = (0, -3, 13.5), (r(34), 0, 0)
    elif q == 'caido':
        c.location, c.rotation_euler = (0, 0, 9), (0, r(176), 0)
        alvo = lambda P: (-P['rest'][0] * 0.5, P['rest'][1] * 0.6, 22)
    B2.ik_aberta(J, alvo)


# ---------- o Verde ----------
def capivara(J):
    B2.quatro(J, dict(nome='capivara', alt=33, pele='pelo', passo=9, corre=18, sobe=6, bal=0.7,
        tronco=[(0, -33, 2, 8, 10), (0, -26, 1, 15, 17), (0, -10, 1.6, 17, 18.6), (0, 8, 2, 17.6, 19), (0, 24, 0, 15, 16), (0, 33, -3, 9, 10), (0, 37, -5, 3, 4)],
        pelos=((420, 'pelo', dict(comp=4.4, grosso=1.1, solta=0.25)), (190, 'pelo2', dict(comp=4.6, grosso=1.0, ang=(-70, 70), solta=0.28)), (90, 'claro', dict(comp=4, grosso=1.1, ang=(130, 230)))),
        pesc_em=(0, -26, 5), pescoco=[(0, 6, -2, 12, 14), (0, -5, 1, 11.4, 12.6), (0, -13, 5, 10, 10.6)], pelos_pesc=((120, 'pelo', dict(comp=4, grosso=1.1)), (50, 'pelo2', dict(comp=4, grosso=1.0))),
        cab_em=(0, -13, 7), cabeca=[(0, 7, 0, 5.4, 6.6), (0, 1, 1.4, 9.4, 9.4), (0, -8, 0.8, 9.6, 9.4), (0, -17, -0.6, 8.8, 9.2), (0, -22.6, -1.4, 7.6, 8), (0, -24.6, -1.6, 5.4, 6)],
        focinho=[(0, -17, -1, 9, 9), (0, -22.8, -1.6, 7.8, 8), (0, -25, -1.8, 5.4, 5.8)], mand_em=(0, -9, -7), mand=(13, 5.6, 2.6), olho_em=(8.4, -6, 6, 1.5),
        orelha=((6.4, 3, 8.6), (-26, 40, 20), 2.9, 5.4, 1.3), cauda_em=(0, 34, -3), cauda=((3, 2, 1.4, 'pelo', 0),), cauda_ang=(40, 0),
        perna_f=((8.6, -22, -6), (14.6, 12, 5), ((7, 4), (3.8, 3), (2.9, 2.7)), -23, -4, 1), perna_t=((9, 22, -7), (13, 12, 8), ((8.6, 4), (3.8, 2.8), (2.7, 2.7)), 25, 22, -1),
        pe=B2.dedos(3, 2.4, 4, 'pata', garra=0.5), deitado=17, prep=(6, -2), bote=(-4, -8), abre=16))
    cb = J['cabeca']
    for s in (-1, 1):
        bola('nar%d' % s, 1.3, (3 * s, -25.6, 3), 'preto', cb, esc=(1.2, 0.6, 0.8))
        cone('dc%d' % s, [(1 * s, -22.4, -6), (1 * s, -22.8, -10.6)], (1.1, 0.7), 'dente', cb, 6)


def onca(J):
    B2.quatro(J, dict(nome='onca', alt=50, pele='pelo', passo=16, corre=32, sobe=9, bal=1.1,
        tronco=[(0, -44, 1, 8, 10), (0, -36, 1, 15, 18), (0, -16, -1, 15.4, 18), (0, 8, -1.4, 14.4, 16.6), (0, 28, 1, 14.6, 16.4), (0, 39, 0, 11, 12), (0, 44, -2, 4, 5)],
        pelos=((330, 'pelo', dict(comp=2.8, grosso=1.1, solta=0.14)), (170, 'claro', dict(comp=3.4, grosso=1.1, ang=(122, 238), solta=0.22))),
        pesc_em=(0, -36, 3), pescoco=[(0, 6, -2, 13, 14.6), (0, -5, 1, 12, 13), (0, -13, 5, 10.6, 11)], pelos_pesc=((90, 'claro', dict(comp=3.6, grosso=1.1, ang=(125, 235))),),
        cab_em=(0, -13, 7), cabeca=[(0, 8, 0, 7, 8), (0, 1, 1.6, 13, 11.4), (0, -7, 1, 12.6, 10.4), (0, -13, -2, 9.4, 8), (0, -18.6, -4, 7.6, 6.2), (0, -21.4, -4.4, 4.8, 4.4)],
        focinho=[(0, -12.6, -4.6, 9, 5.8), (0, -18.4, -5.6, 7.8, 5.2), (0, -21.8, -6, 4.8, 3.6)], focinho_cor='claro', nariz=((0, -21.8, -2), 2.3), nariz_cor='nariz',
        mand_em=(0, -5, -7.4), mand=(16.4, 6.6, 3.2), queixo_cor='claro', dentes=((4.6, -18, -7, 5.4), (2, -20.4, -7, 1.6)), olho_em=(7.6, -11.4, 3.4, 2.0),
        orelha=((9, 2, 9), (-8, 34, 26), 4.4, 6.6, 1.6), orelha_cor='pelo2', cauda_em=(0, 41, 1),
        cauda=((15, 4, 3.5, 'pelo', 26), (15, 3.5, 3.3, 'pelo', 26), (14, 3.3, 3.1, 'pelo2', 24), (10, 3.1, 1.8, 'preto2', 20)), cauda_ang=(30, 14), cauda_corre=70,
        perna_f=((9, -30, -3), (24, 21, 8), ((11, 6), (5.8, 4.7), (4.6, 4.5)), -31, -4, 1), perna_t=((9, 30, -2), (23, 21, 13), ((13, 5.6), (5.4, 3.8), (3.8, 4.1)), 32, 24, -1),
        pe=B2.dedos(3, 3.6, 5.6, 'pelo', garra=0.4), pernas_cor=('pelo', 'pelo', 'pelo'), deitado=16, agacha=0.68, prep=(6, 4), bote=(4, -10), abre=44))
    rnd = random.Random(9)

    def rosetas(nome, sup, pai, n, t0, t1, ang, ta):
        ja = []
        for k in range(n * 6):
            t, a = rnd.uniform(t0, t1), rnd.uniform(-ang, ang)
            p, nn, _ = sup.ponto(t, a)
            if any((p - o).length < ta * 2.5 for o in ja) or len(ja) >= n:
                continue
            ja.append(p)
            u = nn.orthogonal().normalized()
            v = nn.cross(u)
            bola('%sc%d' % (nome, k), ta * 0.62, tuple(p - nn * 0.35), 'pelo2', pai, seg=8).scale = (1, 1, 1)
            for j in range(5):                            # anel quebrado de pintas em volta de um miolo escuro
                w = j * 1.257 + rnd.uniform(-.25, .25)
                bola('%s%d_%d' % (nome, k, j), ta * rnd.uniform(0.34, 0.48), tuple(p + (u * math.cos(w) + v * math.sin(w)) * ta * 0.95 - nn * 0.1), 'preto2', pai, seg=8)
    rosetas('ro', J['tr'], J['corpo'], 62, 0.1, 0.95, 108, 3.5)
    rosetas('rp', J['ps'], J['pescoco'], 14, 0.1, 0.9, 100, 2.6)
    for k in range(26):
        p, n, _ = J['cr'].ponto(rnd.uniform(0.05, 0.5), rnd.uniform(-80, 80))
        bola('pc%d' % k, rnd.uniform(0.8, 1.2), tuple(p - n * 0.2), 'preto2', J['cabeca'], seg=8)
    for P in J['pernas'].values():
        for i, o in enumerate(P['nos'][:2]):
            for k in range(9):
                a, z = rnd.uniform(0, 6.28), -P['comps'][i] * rnd.uniform(0.1, 0.9)
                w = (10.4 - 4.4 * (-z / P['comps'][0])) if i == 0 else 5.4
                bola('pp%d_%d' % (i, k), rnd.uniform(1.1, 1.7), (math.cos(a) * w * 0.95, math.sin(a) * w * 1.08, z), 'preto2', o, seg=8)


B.BICHOS.update({
    'corticol': (corticol, pose_ave, (110, 110, 55, 80), ANDA[:9] + VOA + ['dano', 'caido'],
                 {'areia': '#cfa870', 'areia2': '#a17a4c', 'claro': '#ead6ac', 'peito': '#8a5334', 'ferrugem': '#c4763e', 'ouro': '#e6bd5c', 'asa': '#5e4a3e', 'bico': '#6c6660', 'pata': '#c49a7a', 'olho': '#5a3418'}, {}),
    'milhafre': (milhafre, pose_ave, (180, 170, 90, 124), ANDA[:9] + VOA + LUTA,
                 {'pardo': '#8a5638', 'pardo2': '#5e3b2a', 'asa': '#43302a', 'cinza': '#c4b096', 'preto2': '#26202a', 'bico': '#3a3638', 'cera': '#e8b838', 'pata': '#e0b040', 'madeira': '#5a4030', 'brasa': '#c8381c', 'fogo': '#f07a24', 'chama': '#ffd860', 'olho': '#e8d8b0'}, {}),
    'pernalta': (pernalta, pose_ave, (220, 250, 110, 184), ANDA + VOA + LUTA + ['come'],
                 {'rosa': '#eca294', 'rosa2': '#d8705f', 'rosa3': '#c23f3c', 'claro': '#f8d8c8', 'preto2': '#2a2228', 'bico': '#f0d49a', 'pata': '#d8886a', 'olho': '#f2d860'}, {}),
    'vigia': (vigia, pose_ave, (370, 380, 185, 250), ANDA[:9] + VOA + LUTA,
              {'cinza': '#7d8894', 'cinza2': '#5c6672', 'asa': '#454e5a', 'claro': '#a7b0b6', 'preto2': '#2a3038', 'bico': '#c9a878', 'bico2': '#8c6e54', 'bico3': '#b08e64', 'pata': '#4a4a50', 'olho': '#f0e080'}, {}),
    'casuar': (casuar, pose_ave, (220, 260, 110, 194), ANDA + LUTA,
               {'preto2': '#2e2830', 'pluma': '#54444a', 'azul': '#3f8cb8', 'vermelho': '#c8402e', 'chifre': '#a08a68', 'bico': '#4c484a', 'pata': '#8a8474', 'olho': '#d87a28'}, {}),
    'enterradeira': (enterradeira, pose_enterradeira, (190, 170, 95, 90), ANDA + LUTA + ['enterrada'],
                     {'areia': '#cfa066', 'areia2': '#b9884f', 'escura': '#8f6238', 'mancha': '#8a5a38', 'claro': '#ecd8ae', 'preto2': '#3a2a26', 'chao': '#d2a467', 'olho': '#e0862a'}, {}),
    'nadasal': (nadasal, pose_nadasal, (320, 300, 160, 190), ANDA + LUTA + ['sob1', 'sob2', 'sob3', 'sob4'],
                {'pele': '#c9a9a2', 'claro': '#ecd8cc', 'mancha': '#9c7678', 'rosa': '#c8707a', 'couro': '#8c6a68', 'garra': '#e8dcc0', 'sal': '#f2ede2', 'sal2': '#d6d0cc'}, {}),
    'dorminhoco': (dorminhoco, pose_dorminhoco, (130, 120, 65, 70), ANDA + ['dano', 'caido', 'dorme'],
                   {'pele': '#7d7458', 'pele2': '#595040', 'claro': '#c8b48a', 'lama': '#9a7a5a', 'racha': '#5a4234', 'olho': '#d8a848'}, {}),
    'besouro': (besouro, pose_besouro, (90, 80, 45, 50), ANDA[:9] + ['caido', 'bebe'],
                {'preto2': '#3a3644', 'canelura': '#6a6478', 'agua': '#9adcec', 'olho': '#a87a40'}, {}),
    'capivara': (capivara, B2.pose_quatro, (170, 150, 85, 108), ANDA + LUTA,
                 {'pelo': '#94643c', 'pelo2': '#6c4629', 'claro': '#b98a58', 'focinho': '#6a4a36', 'orelha': '#7a5440', 'pata': '#4c382c', 'olho': '#3a2418'}, {}),
    'onca': (onca, B2.pose_quatro, (230, 190, 115, 138), ANDA + LUTA,
             {'pelo': '#dc9c4c', 'pelo2': '#b0702e', 'claro': '#f2e2c0', 'preto2': '#2e2222', 'orelha': '#c9a088', 'nariz': '#b8605a', 'olho': '#a8c050'}, {}),
})

if __name__ == '__main__':
    B.main()
