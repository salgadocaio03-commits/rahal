"""Rahal: os bichos machucados (ferido.py HIENA). Três jeitos, com parado (0) e passo (1 a 8) de cada um:
pata (de quatro patas: uma dianteira no ar; ave: pula num pé só; caranguejo: tomba para o lado das patas quebradas),
corpo (encolhido e baixo, rabo entre as pernas; ave: a asa aberta arrastando; lagarto: a barriga no chão; cobra: o meio do corpo duro),
tonto (a cabeça pendida, o andar torto)."""
import math
import os
import tempfile

import bpy
from mathutils import Vector

import bichos as B
import bichos2 as B2
import bichos3 as B3
import bichos4 as B4  # noqa: F401
import bichos5 as B5  # noqa: F401
import bichos6 as B6  # noqa: F401
from bichos import F, G, passada, perna_ik
from gente import r

ANDAR = 0.62


def quatro(J, q, tipo, n, e):
    """Por cima da pose de parado: e = altura, passo, levanta, repouso do pescoço e da cabeça."""
    c, pe, cb, ma = J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    A, f = e['alt'], (n - 1) / 8 if n else 0.0
    w = 2 * math.pi * f
    s, k = (math.sin, math.cos) if n else ((lambda a: 0.0), (lambda a: 0.0))
    P0, C0 = pe.rotation_euler.x, cb.rotation_euler.x
    amp = e['passo'] * {'pata': 0.62, 'corpo': 0.5, 'tonto': 0.72}[tipo]
    lado = {x: 0.0 for x in J['pernas']}
    if tipo == 'pata':                                     # tripé: quando a outra dianteira apoia, o corpo despenca nela
        cai = max(0.0, math.sin(w + 0.9)) if n else 0.3
        c.location, c.rotation_euler = (0, 0, A * (0.97 - 0.08 * cai) + (1 - cai) * A * 0.02), (r(5 * cai - 1), r(4), r(s(w) * 2))
        pe.rotation_euler.x, cb.rotation_euler.x = P0 + r(4 + 13 * cai), C0 - r(2 + 7 * cai)
        rabo = (-16, 6)
    elif tipo == 'corpo':
        c.location, c.rotation_euler = (0, A * 0.03, A * (0.84 + 0.015 * k(2 * w))), (r(-4), r(-6), r(5 + s(w) * 1.5))
        pe.rotation_euler, cb.rotation_euler.x = (P0 + r(15 + 2 * s(2 * w)), 0, r(-6)), C0 - r(4)
        rabo = (-40, 3)
    else:
        c.location, c.rotation_euler = (s(w) * A * 0.09, 0, A * 0.95), (0, r(5 * s(w)), r(7 * s(w)))
        pe.rotation_euler = (P0 + r(15), r(8), r(14 * s(w + 0.8) + (0 if n else 8)))
        cb.rotation_euler = (C0 + r(4), r(24), r(8 * s(w + 1.4)))
        ma.rotation_euler.x = r(7)
        lado = {x: s(w + (0 if x[1] == 'e' else math.pi)) for x in J['pernas']}
        rabo = (-10, 16)
    for i, o in enumerate(J.get('cauda', [])):
        o.rotation_euler.x += r(rabo[0]) if i == 0 else 0
        o.rotation_euler.z = r(rabo[1] * math.sin(w - i * 0.7)) if n else 0
    for nome, P in J['pernas'].items():
        if tipo == 'pata' and nome == 'fe':                # a pata doída: dobrada no ar, balançando com o corpo
            perna_ik(P, c, P['y0'] - A * 0.05 + s(w) * A * 0.05, A * 0.27 + k(w) * A * 0.03, P['pe'][1] + 58)
            continue
        ordem = dict(B.ORDEM)
        if tipo == 'pata':
            ordem = {'fd': 0.0, 'te': 0.33, 'td': 0.66, 'fe': 0}
        v, h = passada(f + ordem[nome], ANDAR) if n else (0, 0)
        perna_ik(P, c, P['y0'] - v * amp, h * e['sobe'] * (0.8 if tipo != 'corpo' else 0.45), P['pe'][1] + h * 30 - v * 8)
    return 2 * amp / (ANDAR * 8)


def lagarto(J, q, tipo, n, e):
    c, pe, cb, ma = J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    A, t = e['alt'], (n - 1) / 8 if n else 0.0
    w = 2 * math.pi * t
    s = math.sin if n else (lambda a: 0.0)
    amp = e['passo'] * {'pata': 0.65, 'corpo': 0.5, 'tonto': 0.7}[tipo]
    x = 0.0
    if tipo == 'pata':
        c.location, c.rotation_euler = (0, 0, A * (0.9 - 0.06 * max(0, s(w)))), (r(4), r(-8), r(5 * s(w)))
        pe.rotation_euler, cb.rotation_euler = (r(2), 0, r(7 - 5 * s(w))), (r(3), 0, 0)
        ca = (8, 0)
    elif tipo == 'corpo':                                  # a barriga riscando o chão, a cauda reta e mole
        c.location, c.rotation_euler = (0, 0, A * 0.62), (r(-2), r(5), r(3 * s(w)))
        pe.rotation_euler, cb.rotation_euler, ma.rotation_euler.x = (r(8), 0, r(-3 * s(w))), (r(-3), 0, 0), r(9)
        ca = (3, -3)
    else:
        x = s(w) * A * 0.25
        c.location, c.rotation_euler = (x, 0, A * 0.92), (0, r(5 * s(w)), r(11 * s(w)))
        pe.rotation_euler, cb.rotation_euler, ma.rotation_euler.x = (r(9), 0, r(18 * s(w + 0.8) + (0 if n else 12))), (r(5), r(24), 0), r(12)
        ca = (22, 0)
    for i, o in enumerate(J['cauda']):
        o.rotation_euler = (r(e.get('cauda_cai', -6) if i == 0 else ca[1]), 0, r(math.sin(w + 2.4 - i * 0.9) * ca[0]) if n else 0)

    def alvo(P):
        rx, ry = P['rest'][0], P['rest'][1]
        if tipo == 'pata' and P['t'] == 'f' and P['s'] < 0:
            return rx * 0.62, ry + A * 0.25, A * 0.5
        if not n:
            return rx, ry, 0
        v, h = passada(t + (0 if (P['s'] > 0) == (P['t'] == 'f') else 0.5), 0.6)
        return rx, ry - v * amp, h * e['sobe'] * (0.5 if tipo == 'corpo' else 0.9)
    B2.ik_aberta(J, alvo)
    return 2 * amp / 4.8


def ave(J, q, tipo, n, e):
    c, cb, ma = J['corpo'], J['cabeca'], J['mandibula']
    antiga = 'pesc' not in J                               # o Quebra-ossos tem o esqueleto dele
    A, f = (e['alt'], (n - 1) / 8 if n else 0.0)
    w = 2 * math.pi * f
    s = math.sin if n else (lambda a: 0.0)
    base = [] if antiga else [p[3] for p in e['pescoco']]

    def pescoco(mais, vira=0.0, tomba=0.0):
        if antiga:
            J['pescoco'].rotation_euler, cb.rotation_euler = (r(mais), 0, r(vira)), (r(-mais * 0.6), r(tomba), 0)
            return
        for i, (o, a) in enumerate(zip(J['pesc'], base)):
            o.rotation_euler = (r(a + mais / len(base)), 0, r(vira / len(base)))
        cb.rotation_euler = (r(-sum(base) - mais * 0.6), r(tomba), 0)
    d = e['passo']
    P = J['pernas']
    y0 = {k: P[k].get('y0', 0) if not antiga else -1 for k in P}
    if tipo == 'pata':                                     # pula num pé só, o outro encolhido embaixo da barriga
        v, h = passada(f, 0.62) if n else (0, 0)
        ar = h if n else 0
        c.location, c.rotation_euler = (A * 0.06, 0, A * (0.95 + 0.16 * ar)), (r(5 - 7 * ar), r(7), 0)
        pescoco(8 - 10 * ar)
        perna_ik(P['d'], c, y0['d'] - v * d * 0.8, A * 0.16 * ar, 22 * ar)
        perna_ik(P['e'], c, y0['e'] - A * 0.04, A * 0.42 + A * 0.12 * ar, 66)
        return 2 * d * 0.8 / (0.62 * 8)
    k = 0.6
    if tipo == 'corpo':                                    # a asa quebrada, aberta e arrastando a ponta no chão
        c.location, c.rotation_euler = (0, 0, A * 0.93), (r(6), r(-9 + 2 * s(w)), r(3 * s(w)))
        pescoco(14 + 4 * s(2 * w), 6)
        fe, ab, an, ma2 = ((J['fechada-1'], J['aberta-1'], J['ante-1'], J['maoa-1']) if antiga else (J['fechada'][-1], J['aberta'][-1], J['ante'][-1], J['maoa'][-1])) if ('aberta-1' in J or 'aberta' in J) else (None,) * 4
        if ab:
            fe.scale, ab.scale = (0.001,) * 3, (0.9, 0.9, 0.9)
            m = r(3 * s(w))
            ab.rotation_euler, an.rotation_euler, ma2.rotation_euler = (0, r(-34) + m, r(-46)), (0, r(-20), r(26)), (0, r(16), r(-14))
    else:
        k = 0.7
        c.location, c.rotation_euler = (s(w) * A * 0.09, 0, A * 0.96), (r(3), r(8 * s(w)), r(9 * s(w)))
        pescoco(28, 20 * s(w + 0.7) + (0 if n else 12), 30)
        ma.rotation_euler.x = r(14)
    for nome, fase in (('e', 0), ('d', 0.5)):
        v, h = passada(f + fase, 0.6) if n else (0, 0)
        perna_ik(P[nome], c, y0[nome] - v * d * k, h * e['sobe'] * 0.7, h * 36)
    return 2 * d * k / 4.8


def caranguejo(J, q, tipo, n, e):
    c, f = J['corpo'], (n - 1) / 8 if n else 0.0
    w = 2 * math.pi * f
    s = math.sin if n else (lambda a: 0.0)
    A, amp = J['alt'], {'pata': 5, 'corpo': 4, 'tonto': 5}[tipo]
    c.location, c.rotation_euler = {'pata': ((-4, 0, A * 0.86), (0, r(-13 + 3 * s(w)), r(5))), 'corpo': ((0, 0, A * 0.6), (r(5), r(3), 0)),
                                    'tonto': ((3 * s(w), 0, A * 0.95), (r(4), r(6 * s(w)), r(10 * s(w))))}[tipo]
    if tipo == 'corpo':                                    # o casco de sucata escorregou para o lado
        J['casco'].location, J['casco'].rotation_euler = (9, 8, 1), (r(-14), r(26), r(12))
    if tipo == 'tonto':
        J['haste-1'].scale, J['haste1'].scale = (0.5, 0.5, 0.5), (1, 1, 0.75)
        J['braco-1'].rotation_euler, J['pinca-1'].rotation_euler, J['dedo-1'].rotation_euler = (r(24), 0, r(-8)), (0, 0, r(-6)), (r(-40), 0, 0)      # a garra mole, no chão

    def alvo(s1, k, ang):
        x, y = s1 * (12 + 30 * math.cos(r(ang))), (k - 1) * 9 + 30 * math.sin(r(ang))
        if tipo == 'pata' and s1 < 0 and k < 2:            # duas patas quebradas, dobradas para dentro
            return x * 0.62, y * 0.8 + 6, 7
        v, h = passada(f + (0.5 if (k + (s1 > 0)) % 2 else 0), 0.55) if n else (0, 0)
        return x, y - v * amp, h * 5
    B.patas_car(J, alvo)
    return 2 * amp / 4.4


def cobra(J, q, tipo, n, e):
    """Enterradeira, Nada-sal e Dorminhoco: não têm pata para quebrar (o Nada-sal tem duas mãos)."""
    w = (n - 1) / 8 * 2 * math.pi if n else 0.6
    s = math.sin
    ma = J['mandibula']
    if e['nome'] == 'enterradeira':
        J['corpo'].location, J['areia'].scale = (0, 0, 0), (0.001,) * 3
        pts = []
        for i in range(90):
            u = i / 89
            duro = 1 - 0.85 * math.exp(-((u - 0.5) / 0.2) ** 2) if tipo == 'corpo' else 1
            a = u * 4 * math.pi + w
            am = 11 if tipo == 'corpo' else 15
            pts.append((s(a) * am * (0.35 + 0.65 * min(1, u * 4)) * duro + (u - 0.4) * 16, -34 + u * 84, 4.6 + max(0, math.cos(a)) * 1.2 * duro))
        alcance, comp = 2.6, 1
    elif e['nome'] == 'nadasal':
        B3.pose_nadasal(J, 'parado')
        am = {'pata': 9, 'corpo': 5, 'tonto': 13}[tipo]
        pts = []
        for i in range(90):
            u = i / 89
            duro = 1 - 0.9 * math.exp(-((u - 0.45) / 0.18) ** 2) if tipo == 'corpo' else 1
            pts.append((s(u * 3.4 * math.pi - w) * am * (0.15 + 0.85 * min(1, i / 40)) * duro + (18 * max(0, u - 0.45) if tipo == 'corpo' else 0), -52 + u * 170, 12 - u * 8))
        for k in (-1, 1):
            M = J['mao%d' % k]
            M.location, M.rotation_euler = (10 * k + pts[14][0], -22, 9), (r(s(w + k) * 10), 0, r(s(w + (0 if k > 0 else math.pi)) * 20 * k))
        if tipo == 'pata':
            J['mao-1'].location, J['mao-1'].rotation_euler = (-8 + pts[14][0], -18, 7), (r(40), r(24), r(-62))
        alcance = 3.0
    else:
        B3.pose_dorminhoco(J, 'parado')
        am = 5 if tipo == 'corpo' else 8
        pts = [(s(i / 59 * 2.6 * math.pi - w) * am * (0.25 + 0.75 * i / 59) * (0.3 if tipo == 'corpo' and 18 < i < 40 else 1), -28 + i / 59 * 78, 8 - i / 59 * 4) for i in range(60)]
        alcance = 1.6
    fn = B3.anda_curva(pts)
    p, d = B3.curva(J, fn)
    B3.poe_cabeca(J, p, (d + Vector((0, -1.4, 0))).normalized(), 0)
    ma.rotation_euler.x = r({'pata': 4, 'corpo': 12, 'tonto': 16}[tipo])
    if tipo == 'tonto':
        J['cabeca'].rotation_euler.y, J['cabeca'].rotation_euler.z = r(38), J['cabeca'].rotation_euler.z + r(26 * s(w + 0.6))
    if e['nome'] == 'dorminhoco':
        for k in (-1, 1):
            for nn, dist in (('f', 9), ('t', 42)):
                o = J['fio%s%d' % (nn, k)]
                o.location, o.rotation_euler = fn(dist), (0, r(8 * k), r(s(w + (0 if (k > 0) == (nn == 'f') else math.pi)) * 22 * k))
    return alcance


def monta(nome, J):
    """Qual jeito serve para este bicho, com as medidas dele."""
    P = B.BICHOS[nome][1]
    e = J.get('e')
    if P is B2.pose_quatro:
        return quatro, e
    if nome in ('hiena', 'couraca', 'avo'):   # a Avó usa o corpo e a pose da hiena
        return quatro, dict(alt=J['alt'], passo=17 if nome == 'couraca' else 11, sobe=9 if nome == 'couraca' else 7)
    if P is B2.pose_lagarto:
        return lagarto, e
    if P is B3.pose_ave:
        return ave, e
    if nome == 'quebraossos':
        return ave, dict(alt=J['alt'], passo=6, sobe=4.5)
    if nome == 'caranguejo':
        return caranguejo, {}
    return cobra, dict(nome=nome)


def main(nome):
    import ferido as FE
    F.AMOSTRAS[0], F.SS = int(FE.op('amostras', 11)), 2
    faz, pose, quadro, _, cores, manchas = B.BICHOS[nome]
    tipos = [t for t in FE.FERAS if not (t == 'pata' and nome in ('enterradeira', 'dorminhoco'))]
    cols = ['%s%d' % (t, i) for t in tipos for i in range(9)]
    pede = FE.op('colunas').split(',') if FE.op('colunas') else cols
    so = FE.op('so')
    dirs = [d for d in F.DIRS if not so or d[0] in so.split(',')]
    if nome in ('couraca', 'mae') and not so:              # os gigantes têm três direções espelhadas
        dirs = dirs[:5]
    G.limpa()
    F.TONS, F.LIMIARES = G.TONS7, G.LIMIARES7
    F.COR.clear()
    F.COR.update({**B.COMUM, **cores})
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.MANCHAS.update(manchas)
    J = {}
    faz(J)
    pose(J, 'parado')
    F.cena()
    G.adensa(quadro)
    G.funde([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials])
    jeito, e = monta(nome, J)
    tmp, pecas, passos = os.path.join(tempfile.mkdtemp(prefix='rahal_ferido_'), 'x'), {}, {}
    import numpy as np
    for dn, ang in dirs:
        li = [d[0] for d in F.DIRS].index(dn)
        for q in pede:
            tipo, n = FE.parte(q)
            pose(J, 'parado')
            passos[tipo] = round(jeito(J, q, tipo, n, e), 2)
            if e and 'depois' in e:
                e['depois'](J, 'passo%d' % n if n else 'parado')
            J['raiz'].rotation_euler = (0, 0, r(ang))
            F.recorte([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE')])
            for qual in ('luz', 'cor', 'prof'):
                F.render('%s_%s.png' % (tmp, qual), qual)
            im = F.pixelizar(tmp + '_luz.png', tmp + '_cor.png', tmp + '_prof.png')
            ys, xs = np.nonzero(im[..., 3])
            pecas['%d,%d' % (li, cols.index(q))] = (int(xs.min()), int(ys.min()), im[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        print('pronto:', nome, dn, flush=True)
    G.guarda(pecas, FE.op('previa') or tmp, cols)
    if FE.op('previa'):
        return
    extra = {'passos': passos}
    if len(dirs) == 5:
        extra['espelho'] = {'5': 3, '6': 2, '7': 1}
    FE.reparte(tmp, os.path.join(B.SAIDA, nome), extra)
