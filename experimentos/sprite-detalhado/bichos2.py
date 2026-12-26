"""Rahal: segunda leva dos animais (veja bichos.py). Quatro patas e lagartos, com peças e proporções próprias de cada um.

    python3 bichos2.py raposa --amostras=11
"""
import math
import random
import sys

import bichos as B
import bmesh  # (depois de bichos, que liga o Blender)
from mathutils import Matrix
from bichos import F, G, Pele, Vector, anda4, anel, bola, caixa, cone, deita, escamas, fio, firma, olho, passada, pelos, perna, r, tubo, vazio

ANDA, LUTA = B.ANDA, B.LUTA


# ---------- quatro patas ----------
def dedos(n, larg, comp, mat='pata', unha='preto', garra=0.7):
    def f(o, cp, r2):
        for k in range(n):
            x = (k - (n - 1) / 2) * larg
            y = -abs(comp) * (1 - abs(k - (n - 1) / 2) * 0.22)
            bola('dedo%d' % k, larg * 0.62, (x, y * 0.75, -cp + larg * 0.3), mat, o, esc=(0.8, 1.4, 0.8), seg=10)
            if garra:
                cone('unha%d' % k, [(x, y * 1.2, -cp + larg * 0.25), (x * 1.05, y * 1.2 - larg * garra * 1.5, -cp - 0.3)], (larg * 0.3, 0.12), unha, o, 6)
    return f


def casco(larg, comp, mat='preto'):
    def f(o, cp, r2):
        for s in (-1, 1):
            cone('casco%d' % s, [(s * larg * 0.45, 0.4, -cp + comp * 0.9), (s * larg * 0.5, -comp * 0.4, -cp + comp * 0.35), (s * larg * 0.42, -comp * 1.05, -cp + 0.2)], (larg * 0.5, larg * 0.56, larg * 0.3), mat, o, 8)
    return f


def quatro(J, e):
    """Monta um bicho de quatro patas pela ficha e (medidas em unidades: uma pessoa tem uns 150)."""
    J['e'] = e
    raiz = J['raiz'] = vazio(e['nome'], (0, 0, 0))
    raiz.scale = (e.get('escala', 1),) * 3
    J['alt'] = e['alt']
    c = J['corpo'] = vazio('corpo', (0, 0, e['alt']), raiz)
    pel = e['pele']
    tr = J['tr'] = Pele(e['tronco'])
    tr.faz('tronco', pel, c)
    for i, (n, m, k) in enumerate(e.get('pelos', ())):
        pelos('pt%d' % i, tr, n, m, c, semente=i + 1, **k)
    pe = J['pescoco'] = vazio('pescoco', e['pesc_em'], c)
    ps = J['ps'] = Pele(e['pescoco'])
    ps.faz('pesc', pel, pe)
    for i, (n, m, k) in enumerate(e.get('pelos_pesc', ())):
        pelos('pp%d' % i, ps, n, m, pe, semente=i + 21, **k)
    cb = J['cabeca'] = vazio('cabeca', e['cab_em'], pe)
    cr = J['cr'] = Pele(e['cabeca'])
    cr.faz('cranio', pel, cb)
    for i, (n, m, k) in enumerate(e.get('pelos_cab', ())):
        pelos('pc%d' % i, cr, n, m, cb, semente=i + 31, **k)
    if 'focinho' in e:
        Pele(e['focinho']).faz('focinho', e.get('focinho_cor', 'focinho'), cb)
    if 'nariz' in e:
        p, t = e['nariz']
        bola('nariz', t, p, e.get('nariz_cor', 'preto'), cb, esc=(1.25, 0.8, 0.85))
        bola('nariz_b', t * 0.26, (p[0] - t * 0.4, p[1] - t * 0.7, p[2] + t * 0.45), 'brilho', cb)
    ma = J['mandibula'] = vazio('mandibula', e['mand_em'], cb)
    m = e['mand']                              # comprimento, meia largura, grossura
    Pele([(0, m[0] * 0.12, 0, m[1], m[2]), (0, -m[0] * 0.4, -m[2] * 0.3, m[1], m[2]), (0, -m[0] * 0.8, -m[2] * 0.25, m[1] * 0.75, m[2] * 0.7), (0, -m[0], 0, m[1] * 0.4, m[2] * 0.45)]).faz('queixo', e.get('queixo_cor', 'focinho'), ma)
    Pele([(0, 0, m[2] * 0.4, m[1] * 0.72, m[2] * 0.5), (0, -m[0] * 0.5, m[2] * 0.25, m[1] * 0.7, m[2] * 0.45), (0, -m[0] * 0.9, m[2] * 0.2, m[1] * 0.4, m[2] * 0.25)]).faz('boca', 'boca', ma)
    Pele([(0, -m[0] * 0.2, m[2] * 0.7, m[1] * 0.4, m[2] * 0.25), (0, -m[0] * 0.8, m[2] * 0.6, m[1] * 0.3, m[2] * 0.2)]).faz('lingua', 'lingua', ma)
    for s in (-1, 1):
        for k, (x, y, z, h) in enumerate(e.get('dentes', ())):
            cone('dc%d%d' % (s, k), [(x * s, y, z), (x * s * 1.02, y - h * 0.12, z - h)], (max(0.6, abs(h) * 0.25), 0.1), 'dente', cb, 6)
        ox, oy, oz, ra = e['olho_em']
        olho('olho%d' % s, (ox * s, oy, oz), ra, 'olho', cb, s)
        if 'orelha' in e:
            (x, y, z), rot, lg, cp, fina = e['orelha']
            o = J['orelha%d' % s] = vazio('orelha%d' % s, (x * s, y, z), cb, (r(rot[0]), r(rot[1] * s), r(rot[2] * s)))
            bico = e.get('orelha_bico', 0.12)
            a = Pele([(0, 0, -1, lg * 0.55, fina), (0, 0, cp * 0.35, lg, fina), (0, 0, cp * 0.7, lg * 0.72, fina * 0.8), (0, 0, cp, lg * bico, fina * 0.4)])
            a.faz('or%d' % s, e.get('orelha_cor', pel), o, aneis=12, lados=16)
            Pele([(0, -fina * 0.75, cp * 0.05, lg * 0.36, fina * 0.5), (0, -fina * 0.75, cp * 0.36, lg * 0.72, fina * 0.5), (0, -fina * 0.7, cp * 0.68, lg * 0.48, fina * 0.4), (0, -fina * 0.4, cp * 0.9, lg * 0.1, 0.2)]).faz('ori%d' % s, 'orelha', o, aneis=12, lados=14)
    J['cauda'] = []
    pai, loc = c, e['cauda_em']
    for k, (cp, r1, r2, m, n) in enumerate(e['cauda']):      # comprimento, raio de cima e de baixo, cor, pelos
        o = vazio('cauda%d' % k, loc, pai)
        s = Pele([(0, 0, r1 * 0.4, r1 * 0.75, r1 * 0.75), (0, 0, -cp * 0.45, (r1 + r2) / 2, (r1 + r2) / 2), (0, 0, -cp, r2 * 0.9, r2 * 0.9), (0, 0, -cp - r2 * 0.4, r2 * 0.4, r2 * 0.4)])
        s.faz('rabo%d' % k, m, o, aneis=8, lados=12)
        if n:
            pelos('rabop%d' % k, s, n, m, o, comp=e.get('cauda_pelo', 4), grosso=1.1, ang=(0, 360), semente=40 + k)
        J['cauda'].append(o)
        pai, loc = o, (0, 0, -cp)
    pf = e['pe']
    for s, n in ((-1, 'e'), (1, 'd')):
        for t in 'ft':
            q, comps, raios, y0, inc, dobra = e['perna_' + t]

            def extra(i, o, cp, r1, r2):
                if i == 2:
                    pf(o, cp, r2)
                if 'na_perna' in e:
                    e['na_perna'](t, i, o, cp, r1, r2)
            perna(J, t + n, c, (q[0] * s, q[1], q[2]), comps, raios, e.get('pernas_cor', (pel, pel, 'pata')), (y0, inc), dobra, extra)


def pose_quatro(J, q):
    e, c, pe, cb, ma = J['e'], J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    p0, c0 = e.get('repouso', (0, 0))
    A, cd = e['alt'], e.get('cauda_ang', (40, -8))
    pe.rotation_euler, cb.rotation_euler, ma.rotation_euler = (r(p0), 0, 0), (r(c0), 0, 0), (0, 0, 0)
    c.location, c.rotation_euler = (0, 0, A), (0, 0, 0)

    def rabo(a, b, z=0.0, f=0.0):
        for k, o in enumerate(J['cauda']):
            o.rotation_euler = (r(a if k == 0 else b), 0, r(math.sin(f - k * 0.7) * z))
    rabo(*cd)
    if q[:5] in ('passo', 'corre'):
        g, f = q.startswith('corre'), (int(q[5:]) - 1) / 8 * 2 * math.pi
        anda4(J, q, e['passo'], e['corre'], e['sobe'], e.get('bal', 1))
        b = e.get('cab_mexe', 3)
        pe.rotation_euler.x = r(p0 + (e.get('corre_pesc', 8) if g else 0) + math.sin(f + 0.6) * b * (2 if g else 1))
        cb.rotation_euler.x = r(c0 - (e.get('corre_pesc', 8) * 0.7 if g else 0) - math.sin(f + 0.6) * b)
        rabo(e.get('cauda_corre', cd[0] + 30) if g else cd[0], cd[1], 11, f)
    elif q == 'golpe1':
        c.location, c.rotation_euler = (0, A * 0.09, A * e.get('agacha', 0.84)), (r(5), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(p0 + e.get('prep', (18, -14))[0]), r(c0 + e.get('prep', (18, -14))[1]), r(12)
        rabo(cd[0] + 50, cd[1])
        firma(J, {'fe': (-A * 0.07, 0), 'fd': (A * 0.07, 0)})
    elif q == 'golpe2':
        c.location, c.rotation_euler = (0, -A * 0.32, A * 1.06), (r(-7), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(p0 + e.get('bote', (4, -12))[0]), r(c0 + e.get('bote', (4, -12))[1]), r(e.get('abre', 34))
        rabo(cd[0] + 45, cd[1])
        firma(J, {'fe': (-A * 0.46, A * 0.15), 'fd': (-A * 0.32, A * 0.05), 'te': (A * 0.12, 0), 'td': (A * 0.2, 0)}, {'fe': 24, 'te': 16, 'td': 20})
    elif q == 'dano':
        c.location, c.rotation_euler = (3, A * 0.1, A * 0.9), (r(-4), r(-8), r(10))
        pe.rotation_euler, cb.rotation_euler, ma.rotation_euler.x = (r(p0 - 12), 0, r(16)), (r(c0 + 6), 0, r(14)), r(16)
        firma(J, {'fe': (A * 0.1, 0), 'fd': (-A * 0.08, A * 0.06)})
    elif q == 'caido':
        deita(J, 86, e.get('deitado', 11))
        pe.rotation_euler, ma.rotation_euler.x = (r(p0 + 16), 0, 0), r(12)
        rabo(16, cd[1] * 0.4)
    else:
        firma(J)
    if 'depois' in e:
        e['depois'](J, q)


def fardos(J, L, H, y=0.0, z=0.0, rolo=True, curto=1.0):
    """A carga: manta, alforjes de couro com fivela, cabaças e o rolo de lona por cima. L: meia largura do lombo."""
    c = J['corpo']
    Pele([(0, y - L * 1.25 * curto, z, L * 0.95, L * 0.9), (0, y - L * 0.6 * curto, z, L * 1.16, L * 1.12), (0, y + L * 0.6 * curto, z, L * 1.16, L * 1.12), (0, y + L * 1.25 * curto, z, L * 0.95, L * 0.9)]).faz('manta', 'manta', c)
    for k, yy in enumerate((-1.15, 1.15)):
        o = anel('barra%d' % k, L * 1.06, 0.9, (0, y + yy * L * curto, z), 'manta2', c, rot=(r(90), 0, 0))
        o.scale.y = 0.97
    for s in (-1, 1):
        caixa('alf%d' % s, (L * 0.62, L * 1.5 * curto, H), (s * L * 1.38, y, z - H * 0.18), 'fardo', c, 3.4, dobra=0.8)
        caixa('aba%d' % s, (L * 0.7, L * 1.56 * curto, H * 0.36), (s * L * 1.41, y, z + H * 0.2), 'fardo_escuro', c, 1.8)
        for k in (-1, 1):
            caixa('tira%d%d' % (s, k), (L * 0.76, 2.0, H * 0.72), (s * L * 1.42, y + k * L * 0.4 * curto, z + H * 0.04), 'corda', c, 0.5)
            caixa('fiv%d%d' % (s, k), (1.2, 3.0, 3.0), (s * L * 1.81, y + k * L * 0.4 * curto, z - H * 0.06), 'metal', c, 0.5)
        bola('cab%d' % s, L * 0.24, (s * L * 1.4, y - L * 1.05 * curto, z - H * 0.3), 'cabaca', c, esc=(1, 1, 1.25))
        bola('cabb%d' % s, L * 0.14, (s * L * 1.4, y - L * 1.05 * curto, z - H * 0.3 + L * 0.36), 'cabaca', c)
    if rolo:
        tubo('rolo', L * 0.36, L * 0.36, L * 2.1, (-L * 1.05, y + L * 0.5, z + L * 1.2), 'lona', c, rot=(0, r(-90), 0), lados=16)
        for s in (-1, 1):
            anel('ata%d' % s, L * 0.37, 0.9, (s * L * 0.55, y + L * 0.5, z + L * 1.2), 'corda', c, rot=(0, r(90), 0))


# ---------- raposa-do-sal (feneco) ----------
def raposa(J):
    quatro(J, dict(nome='raposa', alt=27, pele='pelo', passo=8, corre=17, sobe=6,
        tronco=[(0, -19, 3, 3.5, 4.5), (0, -14, 2, 6.6, 8), (0, -4, 0, 6.6, 7.6), (0, 7, 0, 6.2, 7), (0, 15, -0.5, 6, 6.8), (0, 20, -1.5, 3, 3.6)],
        pelos=((260, 'pelo', dict(comp=3.6, grosso=1.1)), (70, 'pelo2', dict(comp=3.6, grosso=1.1, ang=(-50, 50))), (130, 'claro', dict(comp=3.6, grosso=1.1, ang=(105, 255)))),
        pesc_em=(0, -14, 5), pescoco=[(0, 4, -3, 5, 6), (0, -3, 3, 5.4, 6), (0, -8, 9, 4.6, 5)],
        pelos_pesc=((110, 'claro', dict(comp=4.4, grosso=1.2, ang=(90, 270), solta=0.6)), (60, 'pelo', dict(comp=3.4, grosso=1.1))),
        cab_em=(0, -8, 11), cabeca=[(0, 5, 0, 3, 3.6), (0, 1, 0.8, 7, 6.2), (0, -4, 0.2, 6.6, 5.2), (0, -8, -1.4, 3.8, 3.3), (0, -13, -2.4, 2, 1.8), (0, -15, -2.4, 1, 1)],
        focinho=[(0, -6.5, -2.4, 4, 2.5), (0, -11, -3.0, 2.5, 1.7), (0, -14, -3, 1.2, 1)], focinho_cor='claro', nariz=((0, -15.2, -1.9), 1.35),
        mand_em=(0, -4, -3.4), mand=(9.6, 2.4, 1.3), queixo_cor='claro', dentes=((1.3, -12.4, -3, 1.7),), olho_em=(4.6, -5.6, 1.6, 1.35),
        orelha=((4.8, 1.5, 4), (4, 30, 26), 5.4, 19, 1.5), cauda_em=(0, 19, -1), cauda_pelo=5,
        cauda=((7, 1.8, 3.0, 'pelo', 34), (8, 3.6, 4.6, 'pelo', 60), (8, 4.8, 4.4, 'pelo', 60), (6, 4.0, 1.6, 'ponta', 46)), cauda_ang=(62, -4), cauda_corre=84,
        perna_f=((3.8, -12, -2), (12.5, 12, 4.5), ((4, 2.2), (2.2, 1.7), (1.8, 1.7)), -13, -4, 1), perna_t=((3.8, 13, -2), (12, 12, 8), ((4.8, 2.4), (2.4, 1.5), (1.5, 1.6)), 15, 24, -1),
        pe=dedos(3, 1.5, 2.6, 'claro', garra=0.5), pernas_cor=('pelo', 'pelo', 'claro'), deitado=7, prep=(22, -10), abre=30))


# ---------- Fuçador: facóquero + porco-formigueiro ----------
def fucador(J):
    quatro(J, dict(nome='fucador', alt=43, pele='couro', passo=11, corre=22, sobe=7, bal=0.8,
        tronco=[(0, -36, -1, 9, 11), (0, -28, 2, 16, 18), (0, -12, 4, 18, 19.5), (0, 6, 2, 17, 18), (0, 22, -1, 15.5, 16.5), (0, 33, -5, 11, 12), (0, 38, -8, 4, 5)],
        pelos=((150, 'cerda', dict(comp=3.2, grosso=0.7, ang=(-120, 120), solta=0.5)), (60, 'cerda2', dict(comp=3.4, grosso=0.7, ang=(-90, 90), solta=0.5))),
        pesc_em=(0, -30, 1), pescoco=[(0, 6, 1, 14, 16), (0, -5, -2, 14, 15.5), (0, -13, -6, 11.5, 12.5)],
        cab_em=(0, -12, -6), cabeca=[(0, 6, 1, 6, 8), (0, 0, 2, 11, 11), (0, -8, 0, 11, 9.6), (0, -18, -4, 7.4, 6.6), (0, -28, -8, 5.6, 5.2), (0, -37, -11, 5, 4.6), (0, -39, -11.4, 4.6, 4.2)],
        mand_em=(0, -10, -9), mand=(21, 4.4, 2.8), queixo_cor='couro', olho_em=(8.8, -9, 5.6, 1.3),
        orelha=((8.4, 1, 8), (-24, 52, 10), 4.6, 15, 1.3), orelha_cor='couro2',
        cauda_em=(0, 36, -4), cauda=((9, 1.8, 1.4, 'couro', 0), (9, 1.4, 1.2, 'couro', 0), (7, 1.4, 2.2, 'crina', 26)), cauda_ang=(28, -6), cauda_corre=165,
        perna_f=((9.4, -25, -3), (21, 17, 6), ((8, 4.4), (4.2, 3), (3, 2.8)), -26, -3, 1), perna_t=((9.4, 24, -5), (19, 17, 9.5), ((10, 4.6), (4.2, 2.8), (2.8, 2.7)), 27, 20, -1),
        pe=casco(3.2, 3.6), pernas_cor=('couro', 'couro2', 'couro2'), deitado=17, prep=(14, 14), bote=(-8, -20), abre=16, corre_pesc=4))
    cb, c, pe, rnd = J['cabeca'], J['corpo'], J['pescoco'], random.Random(3)
    bola('fuca', 5.2, (0, -39.6, -11), 'focinho', cb, esc=(1.1, 0.42, 0.9))
    for s in (-1, 1):
        bola('nar%d' % s, 1.3, (2 * s, -41.8, -10.8), 'preto', cb, esc=(0.8, 0.5, 1.2))
        cone('presa%d' % s, [(4.6 * s, -28, -9), (9.4 * s, -31, -8), (11.6 * s, -33, -2), (9 * s, -34, 5)], (2.4, 2.1, 1.5, 0.15), 'presa', cb, 10)
        cone('presb%d' % s, [(4 * s, -25, -10.6), (7.6 * s, -27, -9.6), (8.4 * s, -28, -5.4)], (1.6, 1.3, 0.15), 'presa', cb, 8)
        for k, (x, y, z, ra) in enumerate(((9.6, -14, -2.4, 2.9), (7.6, -22, -3, 2.1))):      # as verrugas da cara
            bola('ver%d%d' % (s, k), ra, (x * s, y, z), 'couro2', cb, esc=(1, 1, 0.9))
        pelos('suica%d' % s, Pele([(9 * s, 0, -5, 3, 3), (8 * s, -10, -8, 3, 3)]), 40, 'claro', cb, 5.5, 0.8, ang=(0, 360), solta=0.4, semente=8)
    for sup, pai, n, h0, h1 in ((J['ps'], pe, 7, 11, 14), (J['tr'], c, 14, 15, 6)):       # crina comprida que cai para o lado
        for k in range(n):
            for j in range(11):
                t = min(0.94, 0.03 + (k + rnd.random()) * 0.9 / n)
                p, nn, tg = sup.ponto(t, 0)
                h, dx = (h0 + (h1 - h0) * t) * rnd.uniform(0.7, 1.15), rnd.uniform(-2.2, 2.2)
                cone('cj%d_%d' % (k, j), [tuple(p + Vector((dx, 0, -1))), tuple(p + Vector((dx * 1.3, 2, h * 0.6))), tuple(p + Vector((dx * 2 + 2.2, 6, h * 0.9)))], (1.1, 0.8, 0.1), ('crina', 'crina', 'crina2')[j % 3], pai, 5)


# ---------- Biscoito: vira-lata caramelo com jeito de cão do deserto ----------
def cao(J):
    def dep(J, q):
        J['orelha1'].rotation_euler.x = r(-52)            # uma orelha em pé e a outra dobrada
        if q == 'parado':
            J['cauda'][0].rotation_euler.z = r(8)
    quatro(J, dict(nome='cao', alt=38, pele='pelo', passo=11, corre=22, sobe=7, depois=dep,
        tronco=[(0, -27, 3, 5, 7), (0, -20, 1.5, 9, 12), (0, -8, 0.5, 8.8, 11.5), (0, 6, 2, 7.2, 8.4), (0, 17, 2, 7.4, 8), (0, 24, 0, 5.6, 6.4), (0, 27, -1, 2.4, 3)],
        pelos=((300, 'pelo', dict(comp=2.8, grosso=1.0, solta=0.22)), (80, 'pelo2', dict(comp=2.8, grosso=1.0, ang=(-45, 45), solta=0.22)), (90, 'claro', dict(comp=2.8, grosso=1.0, ang=(125, 235), solta=0.22))),
        pesc_em=(0, -19, 7), pescoco=[(0, 5, -4, 7, 9), (0, -3, 3, 6.6, 7.6), (0, -9, 12, 5.6, 6)],
        pelos_pesc=((90, 'pelo', dict(comp=2.8, grosso=1.0, solta=0.22)), (70, 'claro', dict(comp=3.2, grosso=1.0, ang=(120, 240)))),
        cab_em=(0, -9, 15), cabeca=[(0, 6, 0, 3.6, 4), (0, 1, 1.4, 7, 6.8), (0, -5, 1, 6.8, 6), (0, -9, -1.2, 4.4, 4), (0, -15, -2.6, 3.5, 3.1), (0, -19, -3, 2.6, 2.4)],
        focinho=[(0, -8.6, -2.2, 4.3, 3.4), (0, -14, -3.3, 3.6, 2.8), (0, -18.6, -3.7, 2.5, 2)], focinho_cor='claro', nariz=((0, -19.6, -1.8), 1.8),
        mand_em=(0, -5, -4.6), mand=(13, 3, 1.7), queixo_cor='claro', dentes=((2, -16, -4.6, 2),), olho_em=(4.7, -7, 1.8, 1.45),
        orelha=((4.8, 1, 5.6), (-8, 22, 30), 4.2, 11, 1.2), cauda_em=(0, 25, 3), cauda_pelo=4.4,
        cauda=((7, 2.2, 2.4, 'pelo', 26), (7, 2.6, 2.8, 'pelo', 34), (7, 2.8, 2.6, 'pelo', 36), (6, 2.4, 1.0, 'claro', 26)), cauda_ang=(138, 34), cauda_corre=120,
        perna_f=((5, -18, -2), (17.5, 16, 6), ((5.6, 3), (3, 2.2), (2.3, 2.1)), -19, -4, 1), perna_t=((5, 18, 0), (17, 16, 10.5), ((6.6, 3), (3, 1.9), (1.9, 2)), 20, 24, -1),
        pe=dedos(3, 1.8, 3.2, 'claro', garra=0.5), pernas_cor=('pelo', 'pelo', 'claro'), deitado=9))
    pe = J['pescoco']
    o = anel('coleira', 7.4, 1.5, (0, -5, 5.5), 'coleira', pe, rot=(r(32), 0, 0))
    o.scale.y = 1.12
    bola('placa', 2.1, (0, -13.4, 1.2), 'metal', pe, esc=(1, 0.4, 1.1))
    bola('mancha', 4.6, (4.4, -3.6, 2.4), 'pelo2', J['cabeca'], esc=(0.7, 1.1, 0.95))


# ---------- Corcunda: dromedário + saiga ----------
def corcunda(J):
    def dep(J, q):
        for k in ('carga',):
            pass
    quatro(J, dict(nome='corcunda', alt=104, pele='pelo', passo=23, corre=38, sobe=13, bal=0.8, depois=dep,
        tronco=[(0, -48, -3, 11, 15), (0, -40, -1, 19, 24), (0, -22, 1, 22, 27), (0, 0, 3, 23, 27), (0, 22, 2, 20, 23), (0, 38, -2, 16, 19), (0, 48, -8, 7, 10)],
        pelos=((330, 'pelo', dict(comp=5, grosso=1.5, solta=0.2)), (130, 'pelo2', dict(comp=6, grosso=1.6, ang=(-60, 60), solta=0.4)), (160, 'claro', dict(comp=6, grosso=1.5, ang=(110, 250), solta=0.3))),
        pesc_em=(0, -40, 1), pescoco=[(0, 8, -2, 13, 17), (0, -10, -7, 10, 14), (0, -26, 2, 8, 11), (0, -34, 22, 7, 8.6), (0, -37, 42, 6.6, 7.6), (0, -40, 54, 6.4, 7)],
        pelos_pesc=((180, 'pelo2', dict(comp=8, grosso=1.6, ang=(120, 240), solta=0.4, desce=1.2)), (120, 'pelo', dict(comp=4.4, grosso=1.4, solta=0.25)), (50, 'pelo2', dict(comp=6, grosso=1.5, ang=(-30, 30), solta=0.6))),
        cab_em=(0, -39, 56), cabeca=[(0, 9, 1, 5, 5.6), (0, 2, 3, 8.6, 8.6), (0, -7, 2.4, 8.4, 7.8), (0, -16, 0, 6.8, 7), (0, -25, -3, 7, 7.6), (0, -32, -6.5, 6.4, 6.8), (0, -35, -9, 4, 4.4)],
        pelos_cab=((60, 'pelo2', dict(comp=6, grosso=1.4, de=(0, 0.35), ang=(-70, 70), solta=0.6)),),
        mand_em=(0, -10, -5), mand=(19, 5, 2.8), queixo_cor='claro', olho_em=(7.8, -8.4, 5.6, 1.9), orelha=((6.6, 4, 9), (-20, 40, 10), 3.4, 9, 1.4),
        cauda_em=(0, 46, 0), cauda=((14, 2.8, 2, 'pelo', 0), (13, 2, 1.8, 'pelo', 14), (11, 2.4, 3, 'pelo2', 40)), cauda_ang=(16, -5), cauda_corre=40,
        perna_f=((11, -31, -9), (46, 40, 14), ((10.5, 6), (6.6, 4), (4, 4.2)), -32, -2, 1), perna_t=((11, 32, -10), (46, 38, 17), ((13, 6), (6, 3.6), (3.6, 4)), 35, 13, -1),
        pe=dedos(2, 6, 5.4, 'pata', garra=0.35), pernas_cor=('pelo', 'pelo', 'pelo'), deitado=22, repouso=(0, 0), corre_pesc=5, cab_mexe=2.4,
        na_perna=lambda t, i, o, cp, r1, r2: i == 1 and bola('calo', r1 * 1.05, (0, -1.4 if t == 'f' else 0, 0), 'pata', o, esc=(1, 1, 1.1))))
    c, cb = J['corpo'], J['cabeca']
    gb = Pele([(0, -20, 22, 9, 6), (0, -9, 38, 11, 13), (0, 4, 46, 9, 13), (0, 16, 36, 11, 13), (0, 26, 20, 8, 6)])
    gb.faz('corcova', 'pelo', c)
    pelos('corp', gb, 190, 'pelo2', c, 6, 1.6, ang=(-120, 120), solta=0.5, semente=77)
    for s in (-1, 1):                                     # o nariz mole e grande que filtra a poeira
        cone('tromba%d' % s, [(3.6 * s, -24, -2), (4.6 * s, -32, -7), (4 * s, -36, -14)], (4.4, 4.4, 3.4), 'claro', cb, 12)
        bola('nar%d' % s, 2.3, (4.2 * s, -37.6, -15.4), 'preto', cb, esc=(0.8, 0.8, 1))
        fio('red%d' % s, [(8.6 * s, -14, 2), (9.4 * s, 0, 2), (6.4 * s, 12, -3)], 0.9, 'manta', cb)
    o = anel('cab1', 8.4, 1.1, (0, -19, -1), 'manta', cb, rot=(r(80), 0, 0))
    for k in range(4):
        bola('borla%d' % k, 1.7, (8.9 * (-1) ** k, -12 + (k // 2) * 12, -1), 'manta2', cb, seg=8)
    fardos(J, 25, 42, y=2, z=3, rolo=False)
    for s in (-1, 1):
        tubo('rolo%d' % s, 7, 7, 46, (s * 34, -21, 27), 'lona', c, rot=(r(90), 0, 0), lados=16)
        for k in (-1, 1):
            anel('ata%d%d' % (s, k), 7.2, 1.0, (s * 34, 2 + k * 13, 27), 'corda', c, rot=(r(90), 0, 0))
        fio('amar%d' % s, [(s * 34, 2, 34), (s * 18, 2, 44), (0, 3, 60)], 1.1, 'corda', c)


# ---------- Cabra-do-paredão: íbex ----------
def cabra(J):
    quatro(J, dict(nome='cabra', alt=54, pele='pelo', passo=13, corre=26, sobe=10,
        tronco=[(0, -30, 1, 7, 9), (0, -24, 2, 12, 15), (0, -10, 1, 13.4, 16), (0, 6, 1, 13, 15), (0, 20, 1.5, 11.5, 13), (0, 29, 0, 8, 9.6), (0, 33, -2, 3, 4)],
        pelos=((330, 'pelo', dict(comp=3.8, grosso=1.2, solta=0.25)), (110, 'pelo2', dict(comp=4, grosso=1.2, ang=(-25, 25), solta=0.3)), (130, 'claro', dict(comp=4, grosso=1.2, ang=(130, 230), solta=0.3)), (70, 'pelo2', dict(comp=4, grosso=1.2, ang=(100, 128), solta=0.3))),
        pesc_em=(0, -24, 8), pescoco=[(0, 6, -5, 9, 12), (0, -4, 4, 8, 10.4), (0, -11, 17, 6, 7.4), (0, -14, 26, 5.4, 6.2)],
        pelos_pesc=((120, 'pelo', dict(comp=4, grosso=1.2)), (90, 'pelo2', dict(comp=6, grosso=1.2, ang=(130, 230), solta=0.5))),
        cab_em=(0, -13, 27), cabeca=[(0, 6, 1, 4, 4.6), (0, 1, 2, 6.6, 6.6), (0, -5, 0.6, 6.4, 6), (0, -12, -3, 4.6, 4.8), (0, -18, -5.6, 4, 4), (0, -21, -6.6, 2.8, 3)],
        focinho=[(0, -15, -4.6, 4.5, 4.4), (0, -19, -6.2, 4, 3.8), (0, -21.6, -7, 2.6, 2.8)], focinho_cor='claro', nariz=((0, -21.8, -5.4), 1.7),
        mand_em=(0, -6, -4), mand=(14, 3.2, 2), queixo_cor='claro', olho_em=(5.7, -5.4, 2.8, 1.5), orelha=((5.6, 2, 4), (-10, 74, 14), 2.7, 9, 1.1),
        cauda_em=(0, 31, 4), cauda=((6, 2, 2, 'pelo2', 18), (5, 2.2, 1.6, 'pelo2', 26)), cauda_ang=(70, 20),
        perna_f=((6.8, -21, -3), (26, 21, 7.5), ((8, 4), (3.8, 2.6), (2.4, 2.3)), -22, -4, 1), perna_t=((6.8, 21, -2), (24, 21, 14), ((10, 4), (3.8, 2.4), (2.4, 2.3)), 25, 17, -1),
        pe=casco(3, 4.4), pernas_cor=('pelo', 'pelo2', 'claro'), deitado=14, prep=(34, 26), bote=(20, 6), abre=4))
    cb, rnd = J['cabeca'], random.Random(2)
    for s in (-1, 1):                                     # os chifres em foice, cheios de nós
        pts = [(2.6 * s, -1.5, 6), (3.6 * s, -4, 18), (6 * s, 2, 32), (9 * s, 15, 41), (11.5 * s, 29, 40), (12.6 * s, 38, 32)]
        ch = Pele([(*p, q, q * 1.25) for p, q in zip(pts, (3.4, 3.4, 3.0, 2.4, 1.6, 0.3))])
        ch.faz('chifre%d' % s, 'chifre', cb, aneis=26, lados=12)
        for k in range(11):
            t = 0.06 + k * 0.07
            p, n, tg = ch.ponto(t, 0)
            c0 = Vector(B.catmull(ch.sec, t)[:3])
            o = anel('no%d%d' % (s, k), (3.5 - k * 0.17), 0.95, tuple(c0), 'chifre2', cb)
            o.rotation_mode = 'QUATERNION'
            o.rotation_quaternion = tg.to_track_quat('Z', 'Y')
    for k in range(16):                                   # a barbicha
        x = rnd.uniform(-1.8, 1.8)
        cone('barb%d' % k, [(x, -6 - rnd.uniform(0, 5), -2), (x * 1.3, -8, -7), (x * 0.8, -6.6, -13 + rnd.uniform(-1, 3))], (1.2, 0.9, 0.1), 'pelo2', J['mandibula'], 5)


# ---------- Orelha-preta: caracal ----------
def orelhapreta(J):
    def dep(J, q):
        a = {'golpe1': -58, 'golpe2': -46, 'dano': -50}.get(q, 0)      # orelhas para trás na hora do bote
        for s in (-1, 1):
            J['orelha%d' % s].rotation_euler.x = r(-4 + a)
    quatro(J, dict(nome='orelhapreta', alt=43, pele='pelo', passo=14, corre=30, sobe=8, depois=dep, bal=1.2,
        tronco=[(0, -34, 2, 6, 7.6), (0, -27, 1, 10, 13), (0, -12, -0.5, 10.4, 12.6), (0, 6, 0, 9.6, 11), (0, 22, 2.5, 10.4, 12), (0, 31, 1, 8, 9), (0, 35, -1, 3, 4)],
        pelos=((360, 'pelo', dict(comp=3.0, grosso=1.1, solta=0.18)), (110, 'pelo2', dict(comp=3.2, grosso=1.1, ang=(-40, 40), solta=0.18)), (120, 'claro', dict(comp=3.4, grosso=1.1, ang=(125, 235), solta=0.25))),
        pesc_em=(0, -28, 4), pescoco=[(0, 5, -3, 8.6, 10), (0, -4, 3, 7.8, 8.8), (0, -11, 10, 6.8, 7.2)],
        pelos_pesc=((110, 'pelo', dict(comp=3, grosso=1.1, solta=0.2)), (80, 'claro', dict(comp=3.8, grosso=1.1, ang=(120, 240)))),
        cab_em=(0, -11, 12), cabeca=[(0, 6, 0, 4.4, 5), (0, 1, 1.6, 8.8, 8), (0, -5, 1.2, 8.8, 7.4), (0, -10, -1, 6.4, 5.6), (0, -14, -2.6, 4.8, 4.2), (0, -16, -3, 3, 3)],
        focinho=[(0, -9.6, -3.2, 5.8, 3.8), (0, -13.6, -3.8, 4.9, 3.4), (0, -16.2, -4, 3, 2.4)], focinho_cor='claro', nariz=((0, -16.4, -1.6), 1.6), nariz_cor='nariz',
        mand_em=(0, -4, -5), mand=(11.4, 4, 2.2), queixo_cor='claro', dentes=((2.8, -13.6, -5, 3.6),), olho_em=(6, -8.6, 1.8, 1.7),
        orelha=((6, 1.4, 6), (-4, 20, 32), 4.4, 14, 1.3), orelha_cor='preto2', cauda_em=(0, 33, 1),
        cauda=((11, 2.8, 2.5, 'pelo', 26), (10, 2.5, 2.4, 'pelo', 26), (9, 2.4, 2.2, 'pelo2', 24), (6, 2.2, 1.4, 'preto2', 20)), cauda_ang=(34, 13), cauda_corre=70,
        perna_f=((6, -23, -2), (21, 19, 6), ((7, 4.2), (4, 3.2), (3.2, 3)), -24, -4, 1), perna_t=((6.4, 23, 0), (21, 20, 12), ((9, 4), (4, 2.6), (2.6, 2.8)), 25, 26, -1),
        pe=dedos(3, 2.5, 4, 'pelo', garra=0.4), pernas_cor=('pelo', 'pelo', 'pelo'), deitado=11, agacha=0.66, prep=(8, 2), bote=(6, -14), abre=42))
    cb = J['cabeca']
    for s in (-1, 1):
        o = J['orelha%d' % s]
        for k in range(5):                                # o pincel comprido da orelha
            cone('pinc%d%d' % (s, k), [(0, 0, 12.4), (s * (1 + k * 0.4), 0.6, 18), (s * (3 + k * 0.7), 1.6, 22.5 - k)], (1.0, 0.7, 0.1), 'preto2', o, 5)
        cone('risco%d' % s, [(3 * s, -14, -0.6), (4.2 * s, -11.4, 1.6), (5.4 * s, -9.8, 2.4)], (0.5, 0.9, 0.3), 'preto2', cb, 6)
        cone('sobr%d' % s, [(2.4 * s, -10, 5), (4.6 * s, -8, 7), (6.6 * s, -6, 6)], (0.4, 1.0, 0.3), 'preto2', cb, 6)
        cone('claroo%d' % s, [(4.6 * s, -11.4, 4), (6.4 * s, -9, 4.8), (7.6 * s, -6.4, 3.6)], (0.4, 0.9, 0.3), 'claro', cb, 6)
        for k in range(3):
            fio('big%d%d' % (s, k), [(4 * s, -14, -3 - k * 0.8), (9 * s, -14.6, -2.6 - k * 1.6), (13 * s, -12.6, -3 - k * 2.4)], 0.28, 'brilho', cb)


# ---------- Mastim da Ferrugem ----------
def mastim(J):
    quatro(J, dict(nome='mastim', alt=52, pele='pelo', passo=13, corre=26, sobe=8, bal=0.9,
        tronco=[(0, -36, 2, 9, 11), (0, -28, 1, 15.6, 18), (0, -12, 1, 14.6, 17), (0, 6, 3, 11.6, 13), (0, 22, 2.5, 11.4, 12.6), (0, 31, 0, 8.4, 9.4), (0, 35, -1.4, 3, 4)],
        pelos=((330, 'pelo', dict(comp=2.8, grosso=1.1, solta=0.16)), (90, 'pelo2', dict(comp=2.8, grosso=1.1, solta=0.16)), (60, 'claro', dict(comp=2.8, grosso=1.1, ang=(150, 210), de=(0, 0.35), solta=0.2))),
        pesc_em=(0, -28, 8), pescoco=[(0, 6, -4, 13, 15), (0, -4, 3, 12, 13), (0, -11, 10, 10, 10.6)],
        cab_em=(0, -11, 13), cabeca=[(0, 7, 0, 6, 7), (0, 1, 1.4, 11, 10), (0, -6, 1, 10.8, 9), (0, -11, -2, 8.4, 7.4), (0, -17, -3.6, 7.6, 6.8), (0, -21, -4, 6, 5.4)],
        focinho=[(0, -10.6, -3, 8.4, 6.6), (0, -16.5, -4.4, 7.8, 6.6), (0, -21.4, -4.8, 5.8, 5)], nariz=((0, -21.8, -0.6), 2.5),
        mand_em=(0, -5, -7), mand=(16.6, 6.4, 3.2), dentes=((4.4, -18, -7.4, 3.6), (4.8, -13, -7.4, 2.2)), olho_em=(6.8, -10.6, 3, 1.5),
        orelha=((8, 1.6, 7), (-20, 44, 20), 3.6, 7, 1.4), cauda_em=(0, 32, 5), cauda=((8, 3, 2.6, 'pelo', 0), (7, 2.5, 1.8, 'pelo', 0)), cauda_ang=(100, 14),
        perna_f=((9.2, -23, -2), (24, 21, 8), ((9.4, 5), (4.8, 3.8), (3.8, 3.6)), -24, -4, 1), perna_t=((8, 23, 0), (23, 21, 13), ((10.4, 4.8), (4.6, 3), (3, 3.2)), 26, 22, -1),
        pe=dedos(3, 3, 4.6, 'pelo2', garra=0.7), pernas_cor=('pelo', 'pelo', 'pelo2'), deitado=15, abre=36))
    c, pe, cb = J['corpo'], J['pescoco'], J['cabeca']
    o = anel('colf', 13.4, 2.6, (0, -3, 3), 'chapa', pe, rot=(r(50), 0, 0))       # coleira de chapa com pregos
    for k in range(14):
        a = k / 14 * 2 * math.pi
        d = Vector((math.sin(a), -math.cos(a) * math.cos(r(50)), -math.cos(a) * math.sin(r(50))))
        p = Vector((0, -3, 3)) + d * 15
        cone('prego%d' % k, [tuple(p), tuple(p + d * 5.4)], (1.7, 0.1), 'metal', pe, 8)
    pt = Pele([(0, -34, 3, 11, 13), (0, -28, 1.6, 17.4, 19.8), (0, -14, 1.6, 16.8, 19), (0, -8, 2, 15.4, 17.6)])  # peitoral de placas
    for k, (t0, m) in enumerate(((0.06, 'chapa'), (0.36, 'ferrugem'), (0.66, 'chapa'))):
        bm = bmesh.new()
        g = [[bm.verts.new(pt.ponto(t0 + 0.33 * i / 4, -84 + j * 168 / 14)[0] + pt.ponto(t0 + 0.33 * i / 4, -84 + j * 168 / 14)[1] * (0.4 + i * 0.5)) for j in range(15)] for i in range(5)]
        for i in range(4):
            for j in range(14):
                bm.faces.new((g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]))
        B.malha('placa%d' % k, bm, m, c, grossura=1.4)
        for j in range(5):
            p, n, _ = pt.ponto(t0 + 0.26, -72 + j * 36)
            bola('reb%d%d' % (k, j), 1.3, tuple(p + n * 2.4), 'metal', c, seg=8)
    for y in (-26, -10):
        o = anel('cinta%d' % y, 17.6, 1.1, (0, y, 1.6), 'couro', c, rot=(r(90), 0, 0))
        o.scale = (1, 1.12, 1)
    caixa('marca', (7, 9, 1), (0, -18, 22.4), 'manta', c, 0.6)
    for s in (-1, 1):
        cone('beico%d' % s, [(6.6 * s, -10, -7), (7.6 * s, -15, -9.6), (5.6 * s, -20, -8.4)], (1.4, 2.4, 1.2), 'focinho', cb, 8)
        cone('cica%d' % s, [(3 * s, -8, 9.4), (5 * s, -11, 6)], (0.6, 0.4), 'claro', cb, 6) if s > 0 else None


# ---------- lagartos: patas abertas para os lados ----------
def lagarto(J, e):
    J['e'] = e
    raiz = J['raiz'] = vazio(e['nome'], (0, 0, 0))
    raiz.scale = (e.get('escala', 1),) * 3
    c = J['corpo'] = vazio('corpo', (0, 0, e['alt']), raiz)
    pel, bar = e['pele'], e.get('barriga', 'claro')
    tr = J['tr'] = Pele(e['tronco'])
    tr.faz('tronco', pel, c)
    Pele([(x, y, z - h * 0.16, w * 0.93, h * 0.92) for x, y, z, w, h in e['tronco']]).faz('ventre', bar, c)
    pe = J['pescoco'] = vazio('pescoco', e['pesc_em'], c)
    ps = J['ps'] = Pele(e['pescoco'])
    ps.faz('pesc', pel, pe)
    cb = J['cabeca'] = vazio('cabeca', e['cab_em'], pe)
    cr = J['cr'] = Pele(e['cabeca'])
    cr.faz('cranio', pel, cb)
    ma = J['mandibula'] = vazio('mandibula', e['mand_em'], cb)
    m = e['mand']
    Pele([(0, m[0] * 0.12, 0, m[1], m[2]), (0, -m[0] * 0.4, -m[2] * 0.3, m[1], m[2]), (0, -m[0] * 0.8, -m[2] * 0.1, m[1] * 0.75, m[2] * 0.7), (0, -m[0], 0.2, m[1] * 0.4, m[2] * 0.4)]).faz('queixo', bar, ma)
    Pele([(0, 0, m[2] * 0.4, m[1] * 0.8, m[2] * 0.5), (0, -m[0] * 0.5, m[2] * 0.25, m[1] * 0.76, m[2] * 0.45), (0, -m[0] * 0.92, m[2] * 0.2, m[1] * 0.4, m[2] * 0.25)]).faz('boca', 'boca', ma)
    for s in (-1, 1):
        for k in range(e.get('ndentes', 0)):
            t = k / max(1, e['ndentes'] - 1)
            x, y, h = m[1] * (0.86 - 0.42 * t * t) * s, -m[0] * (0.2 + 0.72 * t), m[2] * (0.75 + 0.35 * (k % 2))
            cone('dc%d%d' % (s, k), [(x, y + e['mand_em'][1], e['mand_em'][2] + m[2] * 0.6), (x, y + e['mand_em'][1] + 1, e['mand_em'][2] + m[2] * 0.6 - h)], (h * 0.26, 0.1), 'dente', cb, 6)
            cone('db%d%d' % (s, k), [(x * 0.92, y - 1, 0), (x * 0.92, y - 0.5, h * 0.95)], (h * 0.24, 0.1), 'dente', ma, 6)
        olho('olho%d' % s, (e['olho_em'][0] * s, *e['olho_em'][1:3]), e['olho_em'][3], 'olho', cb, s)
        bola('nar%d' % s, m[2] * 0.22, (m[1] * 0.4 * s, e['cabeca'][-1][1] + 0.4, e['cabeca'][-1][2] + e['cabeca'][-1][4] * 0.6), 'preto', cb, seg=8)
    li = J['lingua'] = vazio('lingua', (0, -m[0] * 0.8, m[2] * 0.5), ma)
    for s in (-1, 1):
        fio('ling%d' % s, [(0, 2, 0), (0, -m[0] * 0.35, 0.4), (s * 0.4, -m[0] * 0.55, 0.2), (s * m[1] * 0.45, -m[0] * 0.8, 1.2)], max(0.45, m[2] * 0.16), 'lingua', li)
    J['cauda'], pai, loc = [], c, e['cauda_em']
    for k, (cp, w1, h1, w2, h2) in enumerate(e['cauda']):
        o = vazio('cauda%d' % k, loc, pai)
        s = Pele([(0, -cp * 0.2, 0, w1 * 0.9, h1 * 0.9), (0, cp * 0.35, 0, (w1 * 2 + w2) / 3, (h1 * 2 + h2) / 3), (0, cp, 0, w2, h2), (0, cp + w2 * 0.3, 0, w2 * 0.6, h2 * 0.6)])
        s.faz('rabo%d' % k, pel, o, aneis=8, lados=16)
        if 'na_cauda' in e:
            e['na_cauda'](k, s, o)
        J['cauda'].append(o)
        pai, loc = o, (0, cp, 0)
    J['patas'] = []
    for s in (-1, 1):
        for t in 'ft':
            (x, y, z), L1, L2, (r1, r2, r3), (fx, fy), td = e['pata_' + t]
            q = vazio('pq%s%d' % (t, s), (x * s, y, z), c)
            a = vazio('pa%s%d' % (t, s), (0, 0, 0), q)
            Pele([(0, 0, r1 * 0.6, r1 * 0.7, r1 * 0.8), (0, 0, -L1 * 0.3, r1, r1 * 1.15), (0, 0, -L1 * 0.95, r2, r2), (0, 0, -L1 - r2 * 0.4, r2 * 0.6, r2 * 0.6)]).faz('fem', pel, a, 12, 14)
            b = vazio('pb%s%d' % (t, s), (0, 0, -L1), a)
            Pele([(0, 0, r2 * 0.5, r2 * 0.75, r2 * 0.8), (0, 0, -L2 * 0.3, r2, r2 * 1.1), (0, 0, -L2, r3, r3)]).faz('tib', pel, b, 12, 14)
            if 'na_pata' in e:
                e['na_pata'](a, L1, r1, r2)
            p = vazio('pp%s%d' % (t, s), (0, 0, -L2), b)
            pz = vazio('pz%s%d' % (t, s), (0, 0, 0), p)
            bola('palma', r3 * 1.2, (0, -r3 * 0.2, 0), pel, pz, esc=(1, 1.2, 0.6))
            for k in range(4):
                an = r((k - 1.5) * 27)
                ux, uy = math.sin(an), -math.cos(an)
                cone('dd%d' % k, [(0, 0, 0), (ux * td * 0.55, uy * td * 0.55, r3 * 0.28), (ux * td, uy * td, -r3 * 0.35)], (r3 * 0.62, r3 * 0.46, r3 * 0.3), pel, pz, 8)
                cone('ga%d' % k, [(ux * td * 0.95, uy * td * 0.95, -r3 * 0.2), (ux * td * 1.22, uy * td * 1.22, 0), (ux * td * 1.4, uy * td * 1.4, -r3 * 0.55)], (r3 * 0.34, r3 * 0.24, 0.1), 'garra', pz, 6)
            J['patas'].append(dict(q=q, a=a, b=b, p=p, pz=pz, s=s, t=t, L=(L1, L2), base=(x * s, y, z), rest=(fx * s, fy), sola=r3 * 0.55))


def ik_aberta(J, alvo):
    c = J['corpo']
    M = c.rotation_euler.to_matrix()
    for P in J['patas']:
        h = M @ Vector(P['base']) + c.location
        x, y, z = alvo(P)
        d = M.inverted() @ (Vector((x, y, z + P['sola'])) - h)
        ya = math.atan2(-d.x, d.y)
        P['q'].rotation_euler = (0, 0, ya)
        u, v = math.hypot(d.x, d.y), -d.z
        L1, L2 = P['L']
        D = min(L1 + L2 - 0.1, max(abs(L1 - L2) + 0.2, math.hypot(u, v)))
        b0 = math.atan2(u, v)
        k1 = math.acos(max(-1, min(1, (L1 * L1 + D * D - L2 * L2) / (2 * L1 * D))))
        k2 = math.acos(max(-1, min(1, (L2 * L2 + D * D - L1 * L1) / (2 * L2 * D))))
        P['a'].rotation_euler.x, P['b'].rotation_euler.x = b0 + k1, -(k1 + k2)
        P['p'].rotation_euler.x = -(b0 - k2)                  # a palma fica deitada no chão
        P['pz'].rotation_euler.z = -ya - c.rotation_euler.z + r(24 if P['s'] < 0 else -24) * -1


def pose_lagarto(J, q):
    e, c, pe, cb, ma = J['e'], J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    A = e['alt']
    c.rotation_mode = 'XYZ'
    c.location, c.rotation_euler = (0, 0, A), (0, 0, 0)
    pe.rotation_euler, cb.rotation_euler, ma.rotation_euler = (0, 0, 0), (0, 0, 0), (0, 0, 0)
    J['lingua'].scale = (1, 1, 1) if q in ('passo2', 'passo3', 'golpe1') else (0.01,) * 3
    if q in ('passo2', 'passo3'):
        ma.rotation_euler.x = r(5)

    def rabo(z, f=0.0, x=0.0, reto=0.0):
        for k, o in enumerate(J['cauda']):
            o.rotation_euler = (r(e.get('cauda_cai', -6) if k == 0 else x), 0, r(math.sin(f - k * 0.9) * z + reto))
    rabo(5, 1.0)
    rest = lambda P: (P['rest'][0], P['rest'][1], 0)
    alvo = rest
    if q[:5] in ('passo', 'corre'):
        g, t = q.startswith('corre'), (int(q[5:]) - 1) / 8
        f, amp = 2 * math.pi * t, e['corre'] if g else e['passo']
        c.location.z = A * (1.1 if g else 1) + math.cos(2 * f) * A * 0.03
        c.rotation_euler = (0, r(math.sin(f) * 3), r(math.sin(f) * (9 if g else 7)))
        pe.rotation_euler.z, cb.rotation_euler.z = r(-math.sin(f) * 7), r(-math.sin(f) * 5)
        rabo(17 if g else 13, f + 2.4)

        def alvo(P):
            v, h = passada(t + (0 if (P['s'] > 0) == (P['t'] == 'f') else 0.5), 0.5 if g else 0.6)
            return P['rest'][0], P['rest'][1] - v * amp, h * e['sobe']
    elif q == 'golpe1':
        c.location, c.rotation_euler = (0, A * 0.2, A * 0.86), (r(-6), 0, r(4))
        pe.rotation_euler, cb.rotation_euler.x, ma.rotation_euler.x = (r(-12), 0, r(10)), r(8), r(14)
        rabo(26, 0.6)
    elif q == 'golpe2':
        c.location, c.rotation_euler = (0, -A * 0.8, A * 1.06), (r(-3), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(4), r(-12), r(34)
        rabo(14, 3.4)
    elif q in ('cauda1', 'cauda2'):
        k = -1 if q == 'cauda1' else 1
        c.rotation_euler.z, pe.rotation_euler.z = r(-10 * k), r(16 * k)
        rabo(0, 0, 0, 25 * k)
    elif q == 'dano':
        c.location, c.rotation_euler = (3, 3, A * 0.85), (r(-4), r(-9), r(8))
        pe.rotation_euler, ma.rotation_euler.x = (r(-10), 0, r(18)), r(18)
    elif q == 'caido':
        c.location, c.rotation_euler = (0, 0, max(e['tronco'][2][4], 2) * 0.95), (0, r(164), r(8))
        pe.rotation_euler, ma.rotation_euler.x = (0, 0, r(20)), r(16)
        rabo(16, 1)
        hz = c.location.z
        alvo = lambda P: (-P['rest'][0] * 0.72, P['rest'][1], hz + A * 0.8)
    ik_aberta(J, alvo)
    if 'depois' in e:
        e['depois'](J, q)


def crista(J, sup, pai, n, h0, h1, mat, de=0.0, ate=1.0, grosso=1.6, tomba=0.5):
    for k in range(n):
        t = de + (ate - de) * k / max(1, n - 1)
        p, nn, tg = sup.ponto(t, 0)
        h = h0 + (h1 - h0) * k / max(1, n - 1)
        h *= 1 if k % 2 == 0 else 0.72
        cone('cri%s%d' % (pai.name, k), [tuple(p - nn), tuple(p + nn * h * 0.6 + tg * h * tomba * 0.3), tuple(p + nn * h + tg * h * tomba)], (grosso, grosso * 0.7, 0.1), mat, pai, 6)


# ---------- Garapa: iguana-marinha + varano (bicho de carga) ----------
def garapa(J):
    def nc(k, s, o):
        crista(J, s, o, 5, 5 - k, 4.4 - k, 'crista', 0.15, 0.95, 1.3)
        for j in range(2):
            p = Vector(B.catmull(s.sec, 0.3 + j * 0.4)[:3])
            w = B.catmull(s.sec, 0.3 + j * 0.4)
            a = anel('fx%d%d' % (k, j), 1, 0.12, tuple(p), 'pele2', o, rot=(r(90), 0, 0))
            a.scale = (w[3] * 0.96, w[4] * 0.96, 14)
    lagarto(J, dict(nome='garapa', alt=36, pele='pele', passo=14, corre=24, sobe=7, na_cauda=nc,
        tronco=[(0, -42, 2, 11, 10), (0, -34, 0, 17, 15), (0, -16, 0, 22, 17), (0, 6, 0, 23, 17.5), (0, 26, 0, 18, 15), (0, 40, 1, 12, 11), (0, 46, 1, 8, 8)],
        pesc_em=(0, -38, 3), pescoco=[(0, 6, -2, 12, 11.5), (0, -5, 3, 10.4, 10.6), (0, -15, 11, 8.4, 8.6), (0, -21, 16, 7.6, 7.4)],
        cab_em=(0, -20, 18), cabeca=[(0, 6, 0, 5, 5), (0, 0, 1.4, 9.6, 7.8), (0, -8, 1.2, 9.4, 7.4), (0, -17, -0.6, 7.4, 5.8), (0, -24, -2, 5.6, 4.6), (0, -27.6, -2.4, 3.4, 3)],
        mand_em=(0, -3, -4), mand=(23.6, 6.6, 2.8), olho_em=(8, -7, 4.6, 2.0),
        cauda_em=(0, 44, 0), cauda=((24, 9, 9, 7, 7.4), (24, 7, 7.4, 5, 5.8), (24, 5, 5.8, 3, 4), (24, 3, 4, 0.8, 1.2)), cauda_cai=-9,
        pata_f=((13, -28, -3), 22, 21, (7, 4.6, 3.6), (32, -34), 9), pata_t=((13, 28, -2), 26, 23, (8.6, 5, 3.8), (34, 32), 10)))
    crista(J, J['ps'], J['pescoco'], 7, 11, 9, 'crista', 0.05, 0.95, 2.2)
    crista(J, J['cr'], J['cabeca'], 3, 8, 6, 'crista', 0.05, 0.3, 1.8)
    c, cb, rnd = J['corpo'], J['cabeca'], random.Random(5)
    for k in range(60):
        p, n, _ = J['tr'].ponto(rnd.uniform(0.04, 0.96), rnd.choice((-1, 1)) * rnd.uniform(25, 100))
        o = bola('es%d' % k, rnd.uniform(1.0, 1.9), tuple(p), 'pele2', c, seg=8)
    for k in range(16):                                   # sal que ele espirra e gruda na testa
        p, n, _ = J['cr'].ponto(rnd.uniform(0.35, 0.95), rnd.uniform(-60, 60))
        bola('sal%d' % k, rnd.uniform(0.8, 1.5), tuple(p + n * 0.2), 'sal', cb, seg=8)
    for s in (-1, 1):
        bola('timp%d' % s, 2.4, (8.8 * s, 1.5, 0.6), 'pele2', cb, esc=(0.4, 1, 1))
        cone('papo%d' % s, [(3 * s, 0, -6), (2 * s, -8, -9), (1 * s, -14, -6)], (2.6, 3.4, 1), 'claro', cb, 10)
    o = anel('cabr', 9.6, 1.2, (0, -13, 9), 'manta', J['pescoco'], rot=(r(52), 0, 0))
    fardos(J, 22, 26, y=1, z=1)


# ---------- calango: lagarto-de-cauda-espinhosa ----------
def calango(J):
    def nc(k, s, o):
        for j in range(4):
            for a in range(-100, 101, 40):
                p, n, tg = s.ponto(0.15 + j * 0.24, a)
                cone('esp%d%d%d' % (k, j, a), [tuple(p - n * 0.2), tuple(p + n * (1.7 - k * 0.35) + tg * 1.6)], (0.8, 0.08), 'espinho', o, 5)

    def dep(J, q):
        if q == 'parado':                                 # levanta uma pata da areia quente
            P = J['patas'][2]
            P['a'].rotation_euler.x += r(16)
    lagarto(J, dict(nome='calango', alt=6.4, pele='pele', passo=4.4, corre=6.6, sobe=2.6, na_cauda=nc, depois=dep,
        tronco=[(0, -10, 0.6, 2.8, 2.4), (0, -7, 0.4, 4.6, 3.4), (0, 0, 0.2, 6, 3.7), (0, 7, 0.2, 4.4, 3.2), (0, 11, 0.4, 2.8, 2.5)],
        pesc_em=(0, -9, 1), pescoco=[(0, 2, 0, 3, 2.7), (0, -2, 0.9, 3, 2.7), (0, -4, 1.6, 3.1, 2.7)],
        cab_em=(0, -4, 2), cabeca=[(0, 2, 0, 2.4, 2), (0, -1, 0.4, 4.1, 3), (0, -4, 0.2, 3.6, 2.6), (0, -7, -0.4, 2.2, 1.7), (0, -8.4, -0.6, 1.2, 1)],
        mand_em=(0, -1, -1.5), mand=(7, 2.6, 0.9), olho_em=(3.3, -3, 1.5, 0.95),
        cauda_em=(0, 10, 0.3), cauda=((7, 3, 2.5, 2.8, 2.3), (7, 2.8, 2.3, 2.1, 1.8), (6, 2.1, 1.8, 0.7, 0.6)), cauda_cai=-6,
        pata_f=((3.6, -6, 0), 5.6, 6, (1.7, 1.2, 0.95), (9.4, -8), 3), pata_t=((3.6, 6.6, 0), 6.4, 6.6, (2, 1.3, 1), (9.6, 7.6), 3.2)))
    rnd = random.Random(1)
    for k in range(26):
        p, n, _ = J['tr'].ponto(rnd.uniform(0.08, 0.92), rnd.uniform(-80, 80))
        o = bola('pi%d' % k, rnd.uniform(0.7, 1.2), tuple(p - n * 0.2), ('pinta', 'pinta2')[k % 2], J['corpo'], esc=(1, 1, 0.6), seg=8)
    for k in range(3):
        a = anel('col%d' % k, 3.2, 0.55, (0, 1 - k * 1.7, 0.2 + k * 0.5), ('pinta2', 'pinta', 'pinta2')[k], J['pescoco'], rot=(r(80), 0, 0))
        a.scale.y = 0.86


# ---------- Mãe-dos-Cânions: dragão-de-komodo + monstro-de-gila ----------
def mae(J):
    def contas(nome, sup, pai, filas, t0, t1, ang, ta, sd):
        """Pele de contas do gila: bolinhas em faixas escuras e coral."""
        rnd, bms = random.Random(sd), {'coral': bmesh.new(), 'conta': bmesh.new()}
        for i in range(filas):
            t = t0 + (t1 - t0) * i / max(1, filas - 1)
            w = B.catmull(sup.sec, t)
            n = max(3, int((w[3] + w[4]) * r(ang) / (ta * 1.75)))
            for k in range(n + 1):
                a = -ang + 2 * ang * (k + 0.5 * (i % 2)) / n
                if a > ang:
                    continue
                p, nn, _ = sup.ponto(t, a)
                faixa = math.sin(t * 17 + math.sin(a * 0.055 + sd) * 1.6) > 0.15
                bmesh.ops.create_uvsphere(bms['coral' if faixa else 'conta'], u_segments=8, v_segments=6, radius=ta * rnd.uniform(0.85, 1.15), matrix=Matrix.Translation(p - nn * ta * 0.25))
        for m, bm in bms.items():
            B.malha(nome + m, bm, m, pai)

    def nc(k, s, o):
        contas('cc%d' % k, s, o, 6 - k, 0.08, 0.95, 112, 3.3 - k * 0.45, 30 + k)
        crista(J, s, o, 4, 9 - k * 2, 8 - k * 2, 'garra', 0.12, 0.9, 2.6 - k * 0.4)
    lagarto(J, dict(nome='mae', alt=52, escala=1.42, pele='pele', passo=19, corre=32, sobe=11, na_cauda=nc, ndentes=9, na_pata=lambda a, L, r1, r2: contas('cx', Pele([(0, 0, r1 * 0.6, r1 * 0.7, r1 * 0.8), (0, 0, -L * 0.3, r1, r1 * 1.15), (0, 0, -L * 0.95, r2, r2)]), a, 6, 0.1, 0.95, 178, 3.0, 9),
        tronco=[(0, -62, 3, 17, 16), (0, -50, 1, 26, 23), (0, -26, 0, 33, 27), (0, 6, 0, 35, 28), (0, 34, 0, 27, 24), (0, 54, 1, 18, 18), (0, 62, 1, 14, 14)],
        pesc_em=(0, -58, 4), pescoco=[(0, 8, -2, 19, 18), (0, -8, 2, 17, 16.6), (0, -24, 8, 15, 14), (0, -32, 11, 14, 12.4)],
        cab_em=(0, -32, 12), cabeca=[(0, 8, 0, 10, 9), (0, -2, 1.6, 18, 13), (0, -14, 1.4, 18, 12.4), (0, -28, -1, 14.6, 9.8), (0, -41, -3, 11.4, 7.8), (0, -48, -3.8, 7, 5.4)],
        mand_em=(0, -4, -7), mand=(42, 14, 5.4), olho_em=(15.6, -13, 7.4, 2.7),
        cauda_em=(0, 60, 0), cauda=((32, 15, 14.6, 12, 12), (32, 12, 12, 9, 9.4), (32, 9, 9.4, 5.6, 6), (32, 5.6, 6, 1.2, 1.4)), cauda_cai=-8,
        pata_f=((21, -44, -3), 33, 31, (12, 8, 6.6), (48, -54), 15), pata_t=((20, 42, -2), 37, 33, (14, 8.6, 7), (50, 46), 16)))
    contas('cb', J['tr'], J['corpo'], 25, 0.03, 0.97, 104, 4.0, 1)
    contas('cp', J['ps'], J['pescoco'], 8, 0.05, 0.95, 108, 3.4, 2)
    contas('cc', J['cr'], J['cabeca'], 9, 0.05, 0.72, 84, 2.8, 3)
    crista(J, J['tr'], J['corpo'], 13, 12, 10, 'garra', 0.02, 0.98, 3.4)
    crista(J, J['ps'], J['pescoco'], 5, 10, 13, 'garra', 0.1, 0.95, 3)
    cb = J['cabeca']
    for s in (-1, 1):
        cone('sobr%d' % s, [(10 * s, -24, 7), (15 * s, -17, 9.4), (17 * s, -8, 9), (16 * s, 2, 7)], (1.2, 2.4, 2.4, 0.5), 'conta', cb, 10)
        for k in range(4):                                # espinhos atrás da mandíbula
            cone('esp%d%d' % (s, k), [(16 * s, 1 + k * 2, 5 - k * 4.6), (22 * s, 6 + k * 2, 6 - k * 5), (27 * s, 13 + k * 1.6, 6 - k * 5.8)], (3, 2.1, 0.15), 'garra', cb, 8)
        fio('cica%d' % s, [(6, -20, 11.6), (9, -28, 8.4), (12.4, -33, 3)], 0.9, 'claro', cb) if s > 0 else None
    for k in range(3):                                    # lanças velhas que alguém deixou nela
        p, n, tg = J['tr'].ponto((0.34, 0.55, 0.7)[k], (38, -48, 24)[k])
        o = vazio('lanca%d' % k, tuple(p), J['corpo'])
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = (n + tg * (0.7 + k * 0.2)).to_track_quat('Z', 'Y')
        cp = (34, 17, 24)[k]
        tubo('hl%d' % k, 1.1, 1.2, cp, (0, 0, cp), 'madeira', o, lados=8)
        if k != 1:
            fio('fi%d' % k, [(0, 0, cp * 0.8), (3, 1, cp * 0.7), (4, 2, cp * 0.45)], 0.7, 'manta', o)


CARGA = {'manta': '#a4452f', 'manta2': '#e0b050', 'fardo': '#8c6842', 'fardo_escuro': '#5c4228', 'corda': '#cdb489', 'metal': '#b5ab95', 'cabaca': '#c48a3e', 'lona': '#b8a888'}
B.BICHOS.update({
    'raposa': (raposa, pose_quatro, (130, 116, 65, 88), ANDA + LUTA, {'pelo': '#d9ab68', 'pelo2': '#b9824a', 'claro': '#f3e3c2', 'orelha': '#e3a58c', 'ponta': '#3a2a24'}, {}),
    'fucador': (fucador, pose_quatro, (230, 180, 115, 130), ANDA + LUTA,
                {'couro': '#7b6354', 'couro2': '#5c4840', 'cerda': '#93785e', 'cerda2': '#4b3a32', 'crina': '#3a2820', 'crina2': '#7a4a2c', 'focinho': '#a37a6c', 'orelha': '#a8806e', 'presa': '#ece0c0', 'claro': '#d6c6a4'}, {}),
    'cao': (cao, pose_quatro, (150, 146, 75, 110), ANDA + LUTA,
            {'pelo': '#c98a48', 'pelo2': '#a4682f', 'claro': '#efd9b2', 'orelha': '#dca086', 'coleira': '#b23a2a', 'metal': '#d8c48a', 'olho': '#7a4a20'}, {}),
    'corcunda': (corcunda, pose_quatro, (290, 320, 145, 246), ANDA + ['dano', 'caido'],
                 {**CARGA, 'pelo': '#c49a66', 'pelo2': '#94693f', 'claro': '#e2c79a', 'orelha': '#c08a72', 'pata': '#75543a', 'olho': '#5a3418'}, {}),
    'cabra': (cabra, pose_quatro, (190, 200, 95, 150), ANDA + LUTA,
              {'pelo': '#b5895c', 'pelo2': '#5a3f30', 'claro': '#ecd9b8', 'orelha': '#c9927a', 'chifre': '#6c5a4a', 'chifre2': '#a08a6c', 'olho': '#d8a840'}, {}),
    'orelhapreta': (orelhapreta, pose_quatro, (180, 150, 90, 112), ANDA + LUTA,
                    {'pelo': '#c67a48', 'pelo2': '#a45c34', 'claro': '#f2dcb8', 'orelha': '#b89a80', 'preto2': '#2a2024', 'nariz': '#a8584a', 'olho': '#a8c860'}, {}),
    'mastim': (mastim, pose_quatro, (180, 164, 90, 122), ANDA + LUTA,
               {'pelo': '#4e4448', 'pelo2': '#372f34', 'claro': '#a08878', 'focinho': '#2e2629', 'orelha': '#7a5a54', 'chapa': '#8a8480', 'ferrugem': '#a0532e', 'metal': '#cfc4ac', 'couro': '#6a4630', 'manta': '#b5381f', 'olho': '#e8b030'}, {}),
    'garapa': (garapa, pose_lagarto, (290, 220, 145, 140), ANDA + ['dano', 'caido'],
               {**CARGA, 'pele': '#5f7a5c', 'pele2': '#3d5446', 'claro': '#c9c194', 'crista': '#c8703c', 'garra': '#3a332c', 'sal': '#f0ebe0', 'olho': '#e0a030'}, {}),
    'calango': (calango, pose_lagarto, (76, 58, 38, 38), ANDA + ['dano', 'caido'],
                {'pele': '#c2955a', 'pinta': '#8a5a34', 'pinta2': '#e8c04c', 'claro': '#ecd8ac', 'espinho': '#7d5736', 'garra': '#4a382a', 'olho': '#d86a2a'}, {}),
    'mae': (mae, pose_lagarto, (620, 460, 310, 250), ANDA + LUTA + ['cauda1', 'cauda2'],
            {'pele': '#574340', 'conta': '#3d3131', 'coral': '#b4603f', 'claro': '#d9ad82', 'garra': '#e2d2ae', 'madeira': '#7a5636', 'manta': '#b0a184', 'olho': '#f0c83c', 'lingua': '#6a78a8'}, {}),
})

if __name__ == '__main__':
    B.main()
