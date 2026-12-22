"""Rahal: os animais no desenho novo (o dobro de pixels), cada um com esqueleto e silhueta próprios.

Cada bicho parte de animais reais (docs/design/2026-12-22-animais.md). O corpo é uma pele lisa que passa por seções
(`pele`), com pelos, escamas ou penas presos nela; as patas são calculadas de trás para a frente (`perna_ik`): o pé fica
parado no chão enquanto o corpo anda.

    python3 bichos.py hiena --amostras=11
    python3 bichos.py hiena --previa=/tmp/h --so=baixo,direita --colunas=parado,golpe2 --amostras=6
Saída: ../mvp-deserto/arte/bichos/<nome>.png e .json (mesmo formato de gente.py).
"""
import json
import math
import os
import random
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import gente as G  # noqa: E402
F = G.F
import bpy  # noqa: E402
import bmesh  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Vector  # noqa: E402

r = math.radians
bola, tubo, caixa, anel, vazio, fio, malha = F.bola, F.tubo, F.caixa, F.anel, F.vazio, G.fio, G.malha
SAIDA = os.path.join(AQUI, '..', 'mvp-deserto', 'arte', 'bichos')
ANDA = ['parado'] + ['passo%d' % i for i in range(1, 9)] + ['corre%d' % i for i in range(1, 9)]
LUTA = ['golpe1', 'golpe2', 'dano', 'caido']


# ---------- pele, pelos, escamas ----------
def catmull(p, t):
    n = len(p) - 1
    i = min(n - 1, int(t * n))
    u = t * n - i
    a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(n, i + 2)]
    return [0.5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u * u +
                   (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u ** 3) for k in range(len(b))]


class Pele:
    """Superfície que passa por seções (x, y, z, meia largura, meia altura). ponto(t, graus): 0 grau = lombo."""
    def __init__(self, sec):
        self.sec = sec

    def ponto(self, t, graus):
        t = min(1, max(0, t))
        c, c1, c0 = catmull(self.sec, t), catmull(self.sec, min(1, t + 0.01)), catmull(self.sec, max(0, t - 0.01))
        tg = (Vector(c1[:3]) - Vector(c0[:3])).normalized()
        lado = Vector((1, 0, 0)) - tg * tg.x
        lado.normalize()
        cima = lado.cross(tg)
        if (cima.z if abs(tg.z) < 0.9 else -cima.y) < 0:
            cima = -cima
        a = r(graus)
        rx, rz = max(0.05, c[3]), max(0.05, c[4])
        p = Vector(c[:3]) + lado * math.sin(a) * rx + cima * math.cos(a) * rz
        n = (lado * math.sin(a) / rx + cima * math.cos(a) / rz).normalized()
        return p, n, tg

    def faz(self, nome, mat, pai, aneis=26, lados=28, **k):
        bm = bmesh.new()
        gr = [[bm.verts.new(self.ponto(i / aneis, j * 360 / lados)[0]) for j in range(lados)] for i in range(aneis + 1)]
        for i in range(aneis):
            for j in range(lados):
                j2 = (j + 1) % lados
                bm.faces.new((gr[i][j], gr[i][j2], gr[i + 1][j2], gr[i + 1][j]))
        bm.faces.new(gr[0][::-1])
        bm.faces.new(gr[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return malha(nome, bm, mat, pai, **k)


def pelos(nome, sup, n, mat, pai, comp=4.0, grosso=1.3, de=(0.05, 0.95), ang=(-110, 110), solta=0.35, semente=1, desce=0.35):
    """Tufos de pelo deitados para trás, numa malha só."""
    rnd = random.Random(semente)
    bm = bmesh.new()
    for _ in range(n):
        p, nn, tg = sup.ponto(rnd.uniform(*de), rnd.uniform(*ang))
        d = (tg + nn * solta * rnd.uniform(0.5, 1.5) + Vector((0, 0, -desce)) + Vector([rnd.uniform(-.2, .2) for _ in range(3)])).normalized()
        c, g = comp * rnd.uniform(0.7, 1.3), grosso * rnd.uniform(0.8, 1.2)
        s = d.cross(nn).normalized()
        b = p - nn * 0.6
        v = [bm.verts.new(x) for x in (b - s * g, b + nn * g * 0.9, b + s * g, p + d * c)]
        for f in ((0, 1, 3), (1, 2, 3), (2, 0, 3)):
            bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return malha(nome, bm, mat, pai, liso=False)


def escamas(nome, sup, mats, pai, filas, larg, comp, de=(0.03, 0.97), ang=112, ergue=0.16, semente=1):
    """Escamas de pangolim: placas pontudas sobrepostas, da cabeça para o rabo, em filas desencontradas."""
    rnd = random.Random(semente)
    bms = [bmesh.new() for _ in mats]
    fundo = bmesh.new()
    for i in range(filas):
        t = de[0] + (de[1] - de[0]) * i / max(1, filas - 1)
        c = catmull(sup.sec, t)
        volta = r(ang) * 2 * (c[3] + c[4]) / 2
        n = max(1, round(volta / (larg * 0.95)))
        for k in range(n + (i % 2)):
            a = (k + (0 if i % 2 else 0.5)) / n * 2 * ang - ang
            p, nn, tg = sup.ponto(t, a)
            L, C = larg * rnd.uniform(0.94, 1.08) * 0.62, comp * rnd.uniform(0.92, 1.1)
            d = (tg + nn * ergue).normalized()
            s = nn.cross(d).normalized()
            up = d.cross(s)
            up = up if up.dot(nn) > 0 else -up
            bm = bms[(k + i * 2 + (rnd.random() < 0.25)) % len(mats)]
            base, alto = p + nn * 0.8 - d * C * 0.35, comp * 0.10
            borda = [bm.verts.new(base + s * x * L + d * y * C) for x, y in ((-0.75, 0), (-1, 0.45), (-0.72, 0.85), (0, 1.12), (0.72, 0.85), (1, 0.45), (0.75, 0))]
            sb = base - up * 0.9
            fundo.faces.new([fundo.verts.new(sb + s * x * (L + 1.0) + d * (y * C + (1.3 if y else 0))) for x, y in ((-0.75, 0), (-1, 0.45), (-0.72, 0.85), (0, 1.12), (0.72, 0.85), (1, 0.45), (0.75, 0))])
            topo = [bm.verts.new(base + d * y * C + up * alto) for y in (0.1, 0.8)]
            for q in ((0, 1, 7), (1, 2, 8, 7), (2, 3, 8), (3, 4, 8), (4, 5, 7, 8), (5, 6, 7), (6, 0, 7)):
                bm.faces.new([(borda + topo)[z] for z in q])
    for m, bm in zip(mats, bms):
        malha(nome + m, bm, m, pai, grossura=1.0, liso=False)
    malha(nome + 'fundo', fundo, 'vao', pai, liso=False)


def cone(nome, pontos, raios, mat, pai, lados=10):
    """Chifre, garra, dente: pele fina por pontos (x, y, z)."""
    return Pele([(*p, q, q) for p, q in zip(pontos, raios)]).faz(nome, mat, pai, aneis=10, lados=lados)


# ---------- patas ----------
def perna(J, nome, corpo, quadril, comps, raios, mats, pe, frente, extra=None):
    """Três ossos (coxa, canela, pé). quadril em coordenadas do corpo; pe = (y do apoio, inclinação do pé em graus)."""
    pais, nos = corpo, []
    for i, (c, (r1, r2)) in enumerate(zip(comps, raios)):
        o = vazio('%s_%d' % (nome, i), quadril if i == 0 else (0, 0, -comps[i - 1]), pais)
        barr = 1.0 if i else 1.12
        Pele([(0, 0, r1 * 0.5, r1 * 0.55, r1 * 0.7), (0, 0, -c * 0.22, r1 * 0.95, r1 * 1.2 * barr), (0, 0, -c * 0.6, (r1 + r2) / 2, (r1 + r2) / 2 * 1.06),
              (0, 0, -c * 0.95, r2, r2), (0, 0, -c - r2 * 0.35, r2 * 0.6, r2 * 0.6)]).faz('%s_m%d' % (nome, i), mats[i], o, aneis=14, lados=16)
        nos.append(o)
        pais = o
        if extra:
            extra(i, o, c, r1, r2)
    J.setdefault('pernas', {})[nome] = dict(nos=nos, comps=comps, quadril=quadril, pe=pe, frente=frente, y0=pe[0])


def perna_ik(P, corpo, py, pz, inc):
    """Põe a ponta do pé em (py, pz), no chão. inc: inclinação do pé (positiva: calcanhar para trás)."""
    a, b, c = P['comps']
    alt, pitch = corpo.location.z, corpo.rotation_euler.x
    q = P['quadril']
    hy = corpo.location.y + q[1] * math.cos(pitch) - q[2] * math.sin(pitch)
    hz = alt + q[1] * math.sin(pitch) + q[2] * math.cos(pitch)
    a3 = r(-inc)
    ty, tz = py - c * math.sin(a3), pz + c * math.cos(a3)
    dy, dz = ty - hy, hz - tz
    d = min(a + b - 0.05, max(abs(a - b) + 0.05, math.hypot(dy, dz)))
    base = math.atan2(dy, dz)
    k1 = math.acos((a * a + d * d - b * b) / (2 * a * d))
    k2 = math.acos((b * b + d * d - a * a) / (2 * b * d))
    s = P['frente']                 # o joelho aponta para a frente (-1) ou para trás (1)
    a1, a2 = base + s * k1, base - s * k2
    n = P['nos']
    n[0].rotation_euler.x, n[1].rotation_euler.x, n[2].rotation_euler.x = a1 - pitch, a2 - a1, a3 - a2


def passada(fase, apoio):
    """Onde está o pé no ciclo: de 1 (à frente) a -1 (atrás) no chão; no ar volta levantado. Devolve (frente, altura)."""
    f = fase % 1.0
    if f < apoio:
        return 1 - 2 * f / apoio, 0.0
    u = (f - apoio) / (1 - apoio)
    return -math.cos(math.pi * u), math.sin(math.pi * u)


ORDEM = {'te': 0.0, 'fe': 0.25, 'td': 0.5, 'fd': 0.75}
GALOPE = {'te': 0.0, 'td': 0.12, 'fe': 0.45, 'fd': 0.57}


def anda4(J, q, passo, corre, sobe, bal=1.0):
    """Andar e galopar de quatro patas, com o pé preso no chão."""
    c, galopa = J['corpo'], q.startswith('corre')
    f = (int(q[5:]) - 1) / 8
    c.location = (0, 0, J['alt'] + (abs(math.sin(2 * math.pi * f)) * sobe * 0.9 if galopa else math.cos(4 * math.pi * f) * sobe * 0.14))
    c.rotation_euler = (r(math.sin(2 * math.pi * f) * (6 if galopa else 1.2) * bal), 0, r(0 if galopa else math.sin(2 * math.pi * f) * 2.0 * bal))
    for n, P in J['pernas'].items():
        x, h = passada(f + (GALOPE if galopa else ORDEM)[n], 0.36 if galopa else 0.62)
        amp = corre if galopa else passo
        perna_ik(P, c, P['y0'] - x * amp, h * sobe * (1.25 if galopa else 0.8), P['pe'][1] + (h * 40 - x * 14 if galopa else h * 30 - x * 8))


def firma(J, desl={}, inc={}):
    for n, P in J['pernas'].items():
        y, z = desl.get(n, (0, 0))
        perna_ik(P, J['corpo'], P['y0'] + y, z, P['pe'][1] + inc.get(n, 0))


def deita(J, lado=88, alt=10):
    c = J['corpo']
    c.location, c.rotation_euler = (0, 0, alt), (0, r(lado), r(4))
    for n, P in J['pernas'].items():
        t = 1 if n[0] == 't' else -1
        for o, a in zip(P['nos'], (t * 26, -t * 22 * P['frente'] * t, 14)):
            o.rotation_euler.x = r(a)


def olho(nome, p, raio, cor, pai, lado, dentro=0.0):
    """Olho: contorno escuro, íris, pupila e um brilho."""
    x, y, z = p
    bola(nome + 'f', raio * 1.35, (x, y, z), 'preto', pai, esc=(0.7, 1, 0.9))
    bola(nome + 'i', raio, (x + lado * raio * 0.5, y - raio * 0.2, z + raio * 0.05), cor, pai, esc=(0.7, 1, 0.9))
    bola(nome + 'p', raio * 0.5, (x + lado * raio * 1.02, y - raio * 0.5, z), 'preto', pai)
    bola(nome + 'b', raio * 0.28, (x + lado * raio * 1.15, y - raio * 0.55, z + raio * 0.5), 'brilho', pai)


# ---------- 1. hiena-do-sal: hiena-malhada + lobo-da-terra ----------
def hiena(J):
    raiz = J['raiz'] = vazio('hiena', (0, 0, 0))
    A = J['alt'] = 40
    c = J['corpo'] = vazio('corpo', (0, 0, A), raiz)
    tr = Pele([(0, -31, 7, 6, 8), (0, -26, 6, 10, 13), (0, -16, 3.5, 11.8, 15.5), (0, -3, 0.5, 11, 13.5), (0, 9, -2, 10, 11.5), (0, 20, -3.5, 10.2, 11), (0, 28, -5.5, 7.5, 8), (0, 32, -7, 3, 4)])
    tr.faz('tronco', 'pelo', c)
    pelos('tufo1', tr, 420, 'pelo', c, 4.2, 1.2, semente=1)
    pelos('tufo2', tr, 150, 'pelo_claro', c, 4.0, 1.2, ang=(100, 260), semente=2)
    pelos('tufo3', tr, 110, 'pelo_claro', c, 4.4, 1.1, semente=3)
    rnd = random.Random(5)
    for k in range(34):                                   # as malhas, maiores na anca
        t, a = rnd.uniform(0.16, 0.93), rnd.choice((-1, 1)) * rnd.uniform(28, 108)
        p, n, tg = tr.ponto(t, a)
        m = bola('malha%d' % k, rnd.uniform(1.7, 2.9), tuple(p + n * 0.3), 'malha', c, esc=(1, 1.35, 0.4), seg=10)
        m.rotation_mode = 'QUATERNION'
        m.rotation_quaternion = n.to_track_quat('Z', 'Y')
    pelos('sal', tr, 120, 'sal', c, 2.4, 1.3, ang=(140, 220), semente=8)
    # crina que arrepia: três pedaços que crescem
    J['crina'] = []
    for k in range(13):
        t = 0.04 + k * 0.05
        p, n, tg = tr.ponto(t, 0)
        o = vazio('crina%d' % k, tuple(p - n), c, (r(28 + k * 1.5), 0, 0))
        alto = 9.5 - abs(k - 3) * 0.55
        for j in range(9):
            dx, y, h, m = rnd.uniform(-2.2, 2.2), rnd.uniform(-2, 2.4), alto * rnd.uniform(0.72, 1.12), ('crina', 'crina', 'crina2')[j % 3]
            cone('cr%d_%d' % (k, j), [(dx * 0.7, y, 0), (dx, y + 1, h * 0.55), (dx * 1.5 + rnd.uniform(-.6, .6), y + rnd.uniform(2, 4.6), h)], (1.15, 0.85, 0.1), m, o, 5)
        J['crina'].append(o)
    # pescoço grosso, cabeça pesada
    pe = J['pescoco'] = vazio('pescoco', (0, -25, 9), c)
    ps = Pele([(0, 5, -3, 8, 11), (0, -5, 3, 8.8, 11), (0, -14, 9, 7.6, 9), (0, -20, 13, 6.5, 7.5)])
    ps.faz('pesc', 'pelo', pe)
    pelos('tufop', ps, 150, 'pelo', pe, 4.2, 1.2, semente=9)
    pelos('tufog', ps, 60, 'pelo_claro', pe, 4, 1.2, ang=(130, 230), semente=10)
    for k in range(6):
        p, n, tg = ps.ponto(0.12 + k * 0.15, 0)
        o = vazio('crinap%d' % k, tuple(p - n), pe, (r(40), 0, 0))
        for j in range(8):
            dx, y, h, m = rnd.uniform(-2.2, 2.2), rnd.uniform(-1.8, 1.8), (9 - k * 0.5) * rnd.uniform(0.7, 1.1), ('crina', 'crina', 'crina2')[j % 3]
            cone('crp%d_%d' % (k, j), [(dx * 0.6, y, 0), (dx, y + 1, h * 0.55), (dx * 1.4, y + rnd.uniform(2, 4.4), h)], (1.15, 0.85, 0.1), m, o, 5)
        J['crina'].append(o)
    cb = J['cabeca'] = vazio('cabeca', (0, -20, 14), pe)
    cr = Pele([(0, 5, 0, 4, 5), (0, 1, 1.5, 7.6, 7.4), (0, -5, 1.2, 8.2, 7.2), (0, -10, -0.4, 6.4, 5.6), (0, -15, -1.8, 4.9, 4.3), (0, -20, -2.4, 4.4, 3.8), (0, -22.5, -2.6, 2.6, 2.6)])
    cr.faz('cranio', 'pelo', cb)
    pelos('tufoc', cr, 90, 'pelo', cb, 2.8, 1.0, de=(0.0, 0.5), semente=11)
    fo = Pele([(0, -11, -1.2, 5.6, 4.7), (0, -15, -2.0, 5.1, 4.5), (0, -20, -2.6, 4.6, 4.0), (0, -23.2, -2.9, 2.6, 2.5)])
    fo.faz('focinho', 'focinho', cb)
    bola('nariz', 2.4, (0, -23.4, -0.6), 'preto', cb, esc=(1.25, 0.8, 0.85))
    bola('nariz_b', 0.6, (-0.9, -25, 0.5), 'brilho', cb)
    ma = J['mandibula'] = vazio('mandibula', (0, -4, -4.6), cb)
    Pele([(0, 2, 0, 4.8, 3), (0, -6, -1.4, 5, 2.8), (0, -13, -1.4, 3.9, 2), (0, -17, -1, 2.2, 1.4)]).faz('queixo', 'focinho', ma)
    Pele([(0, 1, 1, 3.6, 1.6), (0, -8, 0.6, 3.6, 1.3), (0, -15.5, 0.5, 2.2, 0.8)]).faz('boca', 'boca', ma)
    Pele([(0, -4, 1.6, 2, 0.8), (0, -10, 1.7, 2.2, 0.8), (0, -14.5, 1.9, 1.4, 0.5)]).faz('lingua', 'lingua', ma)
    for s in (-1, 1):
        for k, (y, h) in enumerate(((-15.6, 4.0), (-12, 2.4), (-9.4, 2.2))):
            cone('dc%d%d' % (s, k), [(2.6 * s, y - 4.6, -4.4), (2.7 * s, y - 4.8, -4.4 - h)], (1.0, 0.1), 'dente', cb, 6)
            cone('db%d%d' % (s, k), [(2.4 * s, y + 0.6, 0), (2.5 * s, y + 0.4, h * 0.9)], (0.9, 0.1), 'dente', ma, 6)
        olho('olho%d' % s, (5.6 * s, -8.6, 3.6), 1.5, 'olho', cb, s)
        cone('sobr%d' % s, [(2.6 * s, -11, 5.4), (5.2 * s, -9, 6.2), (7.2 * s, -5, 5.2)], (0.7, 1.5, 0.5), 'pelo', cb, 8)
        o = J['orelha%d' % s] = vazio('orelha%d' % s, (5.8 * s, 0.5, 6), cb, (r(-8), r(26 * s), r(14 * s)))
        bola('or%d' % s, 4.8, (0, 0, 4), 'pelo_escuro', o, esc=(0.95, 0.34, 1.2))
        bola('ori%d' % s, 3.4, (0, -1.1, 4), 'orelha', o, esc=(0.9, 0.3, 1.15))
    # rabo curto de escova
    J['cauda'] = []
    pai, loc = c, (0, 30, -4)
    for k, (cp, ra, m) in enumerate(((6, 2.4, 'pelo'), (6, 2.6, 'pelo'), (6, 3.2, 'crina'), (6, 3.0, 'crina'))):
        o = vazio('cauda%d' % k, loc, pai, (r(42 if k == 0 else -9), 0, 0))
        s = Pele([(0, 0, 1, ra * .8, ra * .8), (0, 0, -cp * 0.5, ra, ra), (0, 0, -cp, ra * 0.8, ra * 0.8)])
        s.faz('rabo%d' % k, m, o, aneis=6, lados=12)
        pelos('rabop%d' % k, s, 26, m, o, 5, 1.1, ang=(0, 360), semente=20 + k)
        J['cauda'].append(o)
        pai, loc = o, (0, 0, -cp)

    def pata(i, o, cp, r1, r2):
        if i == 1:                                        # listras na canela
            for k in range(3):
                anel('lis%d' % k, (r1 * (1 - k * 0.16)) * 0.9, 0.75, (0, 0, -cp * (0.2 + k * 0.24)), 'malha', o, esc=(1, 1.1, 1))
        if i == 2:
            for k in (-1, 0, 1):
                bola('dedo%d' % k, 1.9, (k * 1.7, -1.9 - (k == 0) * 0.7, -cp + 0.4), 'pata', o, esc=(0.75, 1.35, 0.75), seg=10)
                cone('unha%d' % k, [(k * 1.7, -3.6 - (k == 0) * 0.7, -cp + 0.1), (k * 1.8, -5.6 - (k == 0) * 0.7, -cp - 0.7)], (0.7, 0.15), 'preto', o, 6)
    for s, n in ((-1, 'e'), (1, 'd')):
        perna(J, 'f' + n, c, (6.6 * s, -20, 0), (19, 18, 7), ((6.2, 3.4), (3.4, 2.4), (2.5, 2.1)), ('pelo', 'pelo', 'pata'), (-22, -4), 1, pata)
        perna(J, 't' + n, c, (6.0 * s, 21, -4), (17, 16, 11), ((6.6, 3.4), (3.4, 2.1), (2.1, 2.0)), ('pelo', 'pelo', 'pata'), (23, 24), -1, pata)


def pose_hiena(J, q):
    c, pe, cb, ma = J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    pe.rotation_euler, cb.rotation_euler, ma.rotation_euler = (r(6), 0, 0), (r(-2), 0, 0), (0, 0, 0)
    c.location, c.rotation_euler = (0, 0, J['alt']), (0, 0, 0)
    for o in J['crina']:
        o.scale = (1, 1, 0.8)
    for k, o in enumerate(J['cauda']):
        o.rotation_euler = (r(42 if k == 0 else -9), 0, 0)
    if q[:5] in ('passo', 'corre'):
        g, f = q.startswith('corre'), (int(q[5:]) - 1) / 8 * 2 * math.pi
        anda4(J, q, 11, 21, 7)
        pe.rotation_euler.x = r((10 if g else 12) + math.sin(f + 0.6) * (7 if g else 3))      # anda de cabeça baixa
        cb.rotation_euler.x = r(-6 - math.sin(f + 0.6) * 4)
        for k, o in enumerate(J['cauda']):
            o.rotation_euler = (r((66 if g else 42) if k == 0 else -6), 0, r(math.sin(f - k * 0.7) * 12))
    elif q == 'golpe1':
        c.location, c.rotation_euler = (0, 4, J['alt'] - 7), (r(5), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(24), r(-20), r(14)
        for o in J['crina']:
            o.scale = (1.15, 1, 1.75)
        J['cauda'][0].rotation_euler.x = r(120)
        firma(J, {'fe': (-3, 0), 'fd': (3, 0)})
    elif q == 'golpe2':
        c.location, c.rotation_euler = (0, -13, J['alt'] + 3), (r(-7), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(8), r(-14), r(36)
        for o in J['crina']:
            o.scale = (1.1, 1, 1.5)
        J['cauda'][0].rotation_euler.x = r(100)
        firma(J, {'fe': (-19, 6), 'fd': (-13, 2), 'te': (5, 0), 'td': (9, 0)}, {'fe': 24, 'te': 18, 'td': 22})
    elif q == 'dano':
        c.location, c.rotation_euler = (3, 5, J['alt'] - 4), (r(-4), r(-9), r(10))
        pe.rotation_euler, cb.rotation_euler, ma.rotation_euler.x = (r(-14), 0, r(18)), (r(8), 0, r(16)), r(18)
        firma(J, {'fe': (5, 0), 'fd': (-4, 3)})
    elif q == 'caido':
        deita(J, 88, 11)
        pe.rotation_euler, ma.rotation_euler.x = (r(22), 0, 0), r(16)
        J['cauda'][0].rotation_euler.x = r(20)
    else:
        firma(J)


# ---------- 2. Couraça: pangolim + rinoceronte ----------
def couraca(J):
    raiz = J['raiz'] = vazio('couraca', (0, 0, 0))
    raiz.scale = (1.3, 1.3, 1.3)          # o lombo passa da cabeça de uma pessoa
    A = J['alt'] = 66
    c = J['corpo'] = vazio('corpo', (0, 0, A), raiz)
    tr = Pele([(0, -66, -3, 14, 16), (0, -56, 0, 25, 27), (0, -36, 5, 33, 34), (0, -8, 9, 37, 37), (0, 20, 8, 37, 36), (0, 44, 2, 32, 31), (0, 60, -6, 23, 22), (0, 70, -11, 13, 13)])
    tr.faz('tronco', 'couro', c, aneis=34, lados=36)
    escamas('esc', tr, ('escama', 'escama2', 'escama3'), c, 15, 17.5, 17, de=(0.03, 0.95), ang=118, semente=3)
    # cabeça baixa em cunha
    pe = J['pescoco'] = vazio('pescoco', (0, -58, -6), c)
    ps = Pele([(0, 8, 2, 19, 21), (0, -6, -3, 18, 19), (0, -20, -10, 14, 15)])
    ps.faz('pesc', 'couro', pe)
    escamas('escp', ps, ('escama', 'escama2'), pe, 4, 13, 13, ang=100, de=(0.1, 0.95), semente=4)
    cb = J['cabeca'] = vazio('cabeca', (0, -20, -11), pe)
    cr = Pele([(0, 8, 2, 9, 11), (0, 0, 2, 14, 14), (0, -12, -1, 13, 12.5), (0, -24, -6, 9.5, 9.5), (0, -36, -11, 7.6, 7.4), (0, -46, -14, 7.2, 6.6), (0, -50, -15, 4.6, 4.8)])
    cr.faz('cranio', 'couro', cb)
    escamas('escc', cr, ('escama2', 'escama3'), cb, 5, 9.5, 9, de=(0.05, 0.5), ang=72, ergue=0.1, semente=5)
    cone('chifre', [(0, -40, -8), (0, -44, 3), (0, -43, 14), (0, -38, 23)], (5.4, 4.2, 2.6, 0.2), 'chifre', cb, 12)
    cone('chifre2', [(0, -27, 0), (0, -30, 6), (0, -29, 12)], (4.2, 2.8, 0.2), 'chifre', cb, 10)
    ma = J['mandibula'] = vazio('mandibula', (0, -16, -13), cb)
    Pele([(0, 4, 0, 7, 5), (0, -10, -3, 7, 4.4), (0, -24, -6, 5.6, 3.4), (0, -30, -7, 3, 2)]).faz('queixo', 'couro_claro', ma)
    Pele([(0, 0, 2.4, 5, 2), (0, -14, -0.6, 5, 1.6), (0, -27, -4, 3.4, 1)]).faz('boca', 'boca', ma)
    for s in (-1, 1):
        olho('olho%d' % s, (11.2 * s, -14, 3), 1.9, 'olho', cb, s)
        cone('sobr%d' % s, [(6 * s, -20, 5.4), (11.4 * s, -15, 7.6), (13 * s, -7, 6)], (1.2, 2.6, 1), 'escama3', cb, 8)
        bola('narina%d' % s, 1.6, (5.2 * s, -48, -12.6), 'preto', cb, esc=(0.7, 1.2, 0.8))
        o = J['orelha%d' % s] = vazio('orelha%d' % s, (10 * s, 1, 12), cb, (r(12), r(32 * s), 0))
        cone('or%d' % s, [(0, 0, -1), (0, -0.5, 5), (0, 0, 12)], (2.6, 3.8, 0.4), 'couro', o, 10)
        for k in range(3):                              # dobras do couro no pescoço
            fio('dobra%d%d' % (s, k), [(s * 17.6, -4 - k * 5, -2 - k * 2), (s * 16, -7 - k * 5, -12 - k * 2), (s * 8, -9 - k * 5, -20 - k * 1.5)], 0.9, 'couro2', pe)
    # cauda larga e achatada, de escamas, que varre
    J['cauda'] = []
    pai, loc = c, (0, 60, -5)
    for k, (cp, a, b) in enumerate(((24, 22, 17), (23, 19, 13), (22, 16, 9.5), (22, 12, 6.5), (18, 7.5, 4))):
        o = vazio('cauda%d' % k, loc, pai)
        prox = (19, 16, 12, 7.5, 0.6)[k]
        s = Pele([(0, -5, 1, a * 0.9, b * 0.9), (0, cp * 0.4, 0, a, b * 0.95), (0, cp, -1, prox, (13, 9.5, 6.5, 4, 0.6)[k])])
        s.faz('rabo%d' % k, 'couro', o, aneis=10, lados=20)
        escamas('escr%d' % k, s, ('escama', 'escama2', 'escama3'), o, 3 if k < 4 else 2, 14 - k * 1.5, 14 - k, de=(0.12, 0.9), ang=104, semente=30 + k)
        J['cauda'].append(o)
        pai, loc = o, (0, cp, -1)

    def pata(i, o, cp, r1, r2):
        if i == 0:
            s = Pele([(0, 0, r1 * 0.5, r1 * 0.55, r1 * 0.7), (0, 0, -cp * 0.22, r1 * 1.0, r1 * 1.4), (0, 0, -cp * 0.8, r2 * 1.1, r2 * 1.15)])
            escamas('escl', s, ('escama', 'escama2'), o, 4, 11, 12, de=(0.12, 0.85), ang=165, semente=40)
        if i == 1:
            for k in range(2):
                anel('ruga%d' % k, r1 * 0.9, 1.0, (0, 0, -cp * (0.35 + k * 0.3)), 'couro2', o, esc=(1, 1.05, 0.8))
        if i == 2:
            bola('sola', r2 * 1.18, (0, -1.5, -cp + 2), 'couro2', o, esc=(1.08, 1.2, 0.5))
            for k in (-1, 0, 1):
                cone('unha%d' % k, [(k * r2 * 0.62, -r2 * 0.7, -cp + 4), (k * r2 * 0.72, -r2 * 1.45 - (k == 0) * 1.6, -cp + 2.4), (k * r2 * 0.74, -r2 * 1.7 - (k == 0) * 2, -cp - 0.4)], (3.0, 2.8, 0.8), 'chifre', o, 8)
    for s, n in ((-1, 'e'), (1, 'd')):
        perna(J, 'f' + n, c, (20 * s, -38, -4), (30, 26, 9), ((15, 10), (10.5, 8.5), (8.8, 9)), ('couro', 'couro', 'couro2'), (-40, 0), 1, pata)
        perna(J, 't' + n, c, (20 * s, 40, -4), (31, 25, 10), ((17, 10.5), (10.5, 8.5), (8.8, 9)), ('couro', 'couro', 'couro2'), (42, 5), -1, pata)


def pose_couraca(J, q):
    c, pe, cb, ma = J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    pe.rotation_euler, cb.rotation_euler, ma.rotation_euler = (0, 0, 0), (r(4), 0, 0), (0, 0, 0)
    c.location, c.rotation_euler = (0, 0, J['alt']), (0, 0, 0)
    vira = lambda z, x=-7: [setattr(o, 'rotation_euler', (r(x if k else -12), 0, r(z * (0.6 + k * 0.25)))) for k, o in enumerate(J['cauda'])]
    vira(4)
    if q[:5] in ('passo', 'corre'):
        g, f = q.startswith('corre'), (int(q[5:]) - 1) / 8 * 2 * math.pi
        anda4(J, q, 17, 32, 9, 0.8)
        pe.rotation_euler.x = r((12 if g else 4) + math.sin(f + 0.5) * 3)
        cb.rotation_euler.x = r(12 if g else 4)
        for k, o in enumerate(J['cauda']):
            o.rotation_euler = (r((-2 if g else -7) if k else -10), 0, r(math.sin(f - k * 0.6) * 8))
    elif q == 'golpe1':                                   # abaixa o chifre e finca as patas
        c.location, c.rotation_euler = (0, 7, J['alt'] - 7), (r(5), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x = r(16), r(20)
        vira(0, 2)
        firma(J, {'fe': (-8, 0)})
    elif q == 'golpe2':                                   # chifrada para cima
        c.location, c.rotation_euler = (0, -14, J['alt'] + 2), (r(-6), 0, 0)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(-10), r(-26), r(14)
        firma(J, {'fe': (-14, 4), 'fd': (-9, 0), 'te': (4, 0), 'td': (6, 0)})
    elif q == 'cauda1':
        c.rotation_euler = (0, 0, r(10))
        vira(-24, 0)
        pe.rotation_euler.z = r(20)
        firma(J)
    elif q == 'cauda2':
        c.rotation_euler = (0, 0, r(-12))
        vira(26, 1)
        pe.rotation_euler.z = r(-14)
        firma(J)
    elif q == 'dano':
        c.location, c.rotation_euler = (3, 4, J['alt'] - 4), (r(-3), r(-5), r(5))
        pe.rotation_euler, ma.rotation_euler.x = (r(-10), 0, r(14)), r(14)
        firma(J)
    elif q == 'caido':
        deita(J, 84, 36)
        pe.rotation_euler.x, ma.rotation_euler.x = r(12), r(10)
    else:
        firma(J)


# ---------- 3. Quebra-ossos: o abutre-barbudo ----------
def pena(nome, comp, larg, mat, pai, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Pena comprida e chata, deitada em +Y."""
    bm = bmesh.new()
    pts = [(-0.35, 0), (-0.5, 0.3), (-0.5, 0.75), (-0.3, 0.94), (0, 1), (0.3, 0.94), (0.5, 0.75), (0.5, 0.3), (0.35, 0)]
    b = [bm.verts.new((x * larg, y * comp, 0)) for x, y in pts]
    m0, m1 = bm.verts.new((0, 0, larg * 0.16)), bm.verts.new((0, comp * 0.85, larg * 0.12))
    for f in ((b[0], b[1], m0), (b[1], b[2], m1, m0), (b[2], b[3], b[4], m1), (b[4], b[5], b[6], m1), (b[6], b[7], m0, m1), (b[7], b[8], m0)):
        bm.faces.new(f)
    return malha(nome, bm, mat, pai, loc, rot, 0.5, liso=False)


def quebraossos(J):
    raiz = J['raiz'] = vazio('quebraossos', (0, 0, 0))
    A = J['alt'] = 25
    c = J['corpo'] = vazio('corpo', (0, 0, A), raiz)
    tr = Pele([(0, -13, 11, 4, 5), (0, -10, 7, 8, 9), (0, -3, 2, 10, 11.5), (0, 6, -2, 9, 10), (0, 15, -5, 6, 6), (0, 21, -7, 2.5, 2.5)])
    tr.faz('tronco', 'peito', c)
    for k, (m, a, n, sd) in enumerate((('peito', (90, 270), 300, 1), ('peito2', (90, 270), 130, 2), ('asa', (-90, 90), 220, 3), ('asa2', (-90, 90), 90, 4))):
        pelos('pl%d' % k, tr, n, m, c, 4.4, 1.5, ang=a, solta=0.3, semente=sd)
    Pele([(0, -9, 14.5, 4, 3), (0, 0, 10.5, 9.5, 5.5), (0, 9, 5.5, 8.5, 5), (0, 18, 0, 4.5, 3)]).faz('dorso', 'asa', c)
    # rabo em cunha, comprido
    ra = J['rabo'] = vazio('rabo', (0, 15, -3), c, (r(-14), 0, 0))
    for k in range(-4, 5):
        pena('rb%d' % k, 34 - abs(k) * 3.4, 5.4, 'asa' if k % 2 else 'asa2', ra, (k * 1.0, 0, -abs(k) * 0.3), (0, 0, r(-k * 6.5)))
    # pescoço, cabeça clara, máscara e barba pretas
    pe = J['pescoco'] = vazio('pescoco', (0, -9, 11), c)
    ps = Pele([(0, 4, -5, 7, 8), (0, -1, 2, 6.8, 7.4), (0, -5, 8, 5.4, 5.6), (0, -8, 13, 4.4, 4.4)])
    ps.faz('pesc', 'peito', pe)
    pelos('gola', ps, 190, 'peito', pe, 4.6, 1.3, ang=(0, 360), solta=0.7, semente=6)
    pelos('gola2', ps, 90, 'cabeca_c', pe, 4.0, 1.2, de=(0.55, 1), ang=(0, 360), solta=0.6, semente=7)
    cb = J['cabeca'] = vazio('cabeca', (0, -8, 14), pe)
    cr = Pele([(0, 4, 0.5, 3, 3.6), (0, 0, 1.4, 5, 5), (0, -5, 1, 4.7, 4.6), (0, -9, 0, 3.4, 3.6)])
    cr.faz('cranio', 'cabeca_c', cb)
    ma = J['mandibula'] = vazio('mandibula', (0, -8, -2), cb)
    cone('bico', [(0, -7.5, 0.6), (0, -12, 1.2), (0, -16.5, 0.2), (0, -18.6, -3), (0, -18, -6)], (3.2, 2.8, 2.3, 1.5, 0.15), 'bico', cb, 12)
    cone('bico2', [(0, 0, 0), (0, -5, -0.6), (0, -8.4, -0.8)], (2.0, 1.6, 0.3), 'bico2', ma, 10)
    for k in range(9):                                    # a barba
        cone('barba%d' % k, [((k - 4) * 0.55, -1.5 - k % 2, -0.8), ((k - 4) * 0.75, -3.4, -5), ((k - 4) * 0.7, -2.6 - k % 3 * 0.5, -9.5 + abs(k - 4) * 0.8)], (1.1, 0.8, 0.1), 'preto', ma, 6)
    for s in (-1, 1):
        cone('masc%d' % s, [(2.2 * s, -9.6, 0.8), (4.3 * s, -6.4, 2.2), (4.6 * s, -2.5, 3.2), (3.4 * s, 1.5, 3.4)], (1.3, 1.9, 1.5, 0.3), 'preto', cb, 10)
        bola('aro%d' % s, 1.75, (4.7 * s, -5.4, 2.4), 'aro', cb, esc=(0.6, 1, 1))
        bola('iris%d' % s, 1.15, (5.3 * s, -5.6, 2.4), 'olho', cb, esc=(0.6, 1, 1))
        bola('pup%d' % s, 0.6, (5.9 * s, -5.8, 2.4), 'preto', cb)
        # asa fechada, por cima do lado
        af = J['fechada%d' % s] = vazio('fechada%d' % s, (8.4 * s, -7, 8), c, (r(-20), r(14 * s), r(-3 * s)))
        Pele([(0, -4, 1, 1.5, 5), (0.6 * s, 3, 0, 3, 9), (0.6 * s, 14, -2, 2.8, 8), (0, 24, -4, 1.4, 4)]).faz('af%d' % s, 'asa', af)
        for k in range(9):
            pena('afp%d%d' % (s, k), 20 + k * 1.9, 5, ('asa', 'asa2')[k % 2], af, (s * 2.9 - s * k * 0.12, 3 + k * 1.6, 5.4 - k * 1.7), (r(-7), r(80 * s), 0))
        for k in range(12):
            pena('afc%d%d' % (s, k), 8, 4.4, ('asa3', 'asa2')[k % 2], af, (s * 3.4, -2 + (k % 6) * 2.6, 6 - (k // 6) * 4), (r(-6), r(82 * s), 0))
        # asa aberta: braço, antebraço e mão, com as penas compridas
        ab = J['aberta%d' % s] = vazio('aberta%d' % s, (6 * s, -7, 9), c)
        a2 = J['ante%d' % s] = vazio('ante%d' % s, (24 * s, 0, 0), ab)
        a3 = J['maoa%d' % s] = vazio('maoa%d' % s, (22 * s, 0, 0), a2)
        for o, cp, g in ((ab, 24, 4.2), (a2, 22, 3.4), (a3, 14, 2.6)):
            b = tubo('br', g * 0.75, g, cp + 2, (0, 0, 0), 'asa3', o, rot=(0, r(-90 * s), 0), lados=12)
            b.scale = (0.6, 1.5, 1)
        for o, n, cp, comp0, comp1 in ((ab, 7, 24, 25, 27), (a2, 7, 22, 27, 31)):
            for k in range(n):
                pena('ap%s%d' % (o.name, k), comp0 + (comp1 - comp0) * k / n, 6, ('asa', 'asa2')[k % 2], o, (s * (k + 0.4) * cp / n, 1, -0.4 - k % 2 * 0.3), (0, 0, r(-s * k * 1.2)))
                pena('ac%s%d' % (o.name, k), 12, 5, 'asa3', o, (s * (k + 0.4) * cp / n, 0, 1.2), (0, 0, 0))
        for k in range(8):
            pena('am%d%d' % (s, k), 32 + k * 1.3 - max(0, k - 5) * 3, 5.2, ('asa', 'asa2')[k % 2], a3, (s * (2 + k * 1.5), 0.5 - k * 0.2, -0.3), (r(3), 0, r(-s * (6 + k * 9))))

    def pata(i, o, cp, r1, r2):
        if i == 0:                                        # calção de penas até o pé
            s = Pele([(0, 0, 3, r1 * 0.7, r1 * 0.8), (0, 0, -cp * 0.3, r1 * 1.05, r1 * 1.2), (0, 0, -cp, r2, r2)])
            pelos('calcao', s, 90, 'peito', o, 4.4, 1.3, ang=(0, 360), semente=12)
        if i == 2:
            for a in (-32, 0, 32, 180):
                x, y = math.sin(r(a)), -math.cos(r(a))
                cone('dd%d' % a, [(0, 0, -cp + 0.8), (x * 3, y * 3, -cp + 1.6), (x * 5.6, y * 5.6, -cp + 0.6)], (1.1, 1.1, 0.8), 'pata', o, 8)
                cone('gr%d' % a, [(x * 5.4, y * 5.4, -cp + 0.8), (x * 7.2, y * 7.2, -cp + 0.9), (x * 8.2, y * 8.2, -cp - 0.8)], (0.8, 0.6, 0.1), 'preto', o, 6)
    for s, n in ((-1, 'e'), (1, 'd')):
        perna(J, n, c, (4.6 * s, 1, -2), (11, 11, 5), ((5.4, 3.0), (3.0, 1.8), (1.4, 1.2)), ('peito', 'peito', 'pata'), (-1, 0), -1, pata)
    # o osso que ele carrega
    os_ = J['osso'] = vazio('osso', (0, 0, -20), c)
    tubo('osso_h', 1.5, 1.5, 24, (-12, 0, 0), 'osso', os_, rot=(0, r(-90), 0), lados=10)
    for x in (-12, 12):
        for y in (-1.5, 1.5):
            bola('osso_c', 2.3, (x, y, 0), 'osso', os_)


def pose_quebraossos(J, q):
    c, pe, cb, ma = J['corpo'], J['pescoco'], J['cabeca'], J['mandibula']
    voa = q.startswith('voa') or q in ('golpe1', 'golpe2')
    c.location, c.rotation_euler = (0, 0, J['alt']), (0, 0, 0)
    pe.rotation_euler, cb.rotation_euler, ma.rotation_euler = (0, 0, 0), (0, 0, 0), (0, 0, 0)
    J['rabo'].rotation_euler, J['rabo'].scale = (r(-14), 0, 0), (1, 1, 1)
    J['osso'].scale = (1, 1, 1) if q.startswith('voa') else (0.001,) * 3
    for s in (-1, 1):
        J['fechada%d' % s].scale = (0.001,) * 3 if voa or q == 'caido' else (1, 1, 1)
        for n in ('aberta', 'ante', 'maoa'):
            J[n + str(s)].rotation_euler = (0, 0, 0)
        J['aberta%d' % s].scale = (1, 1, 1) if voa or q == 'caido' else (0.001,) * 3

    def asas(sobe, a2, a3, tras=0):
        for s in (-1, 1):
            J['aberta%d' % s].rotation_euler = (0, r(-s * sobe), r(s * tras))
            J['ante%d' % s].rotation_euler = (0, r(-s * a2), r(-s * tras * 0.6))
            J['maoa%d' % s].rotation_euler = (0, r(-s * a3), r(-s * tras * 0.8))
    if q.startswith('passo'):
        f = (int(q[5:]) - 1) / 8
        c.location.z += math.cos(4 * math.pi * f) * 0.7
        c.rotation_euler = (0, r(math.sin(2 * math.pi * f) * 5), r(math.sin(2 * math.pi * f) * 4))
        pe.rotation_euler.x = r(math.sin(4 * math.pi * f) * 7)
        cb.rotation_euler.x = r(-math.sin(4 * math.pi * f) * 7)
        for n, d in (('e', 0), ('d', 0.5)):
            x, h = passada(f + d, 0.6)
            perna_ik(J['pernas'][n], c, -1 - x * 6, h * 4.5, h * 34)
    elif q.startswith('voa'):
        f = (int(q[3:]) - 1) / 8 * 2 * math.pi
        c.location.z, c.rotation_euler.x = J['alt'] + 14 - math.sin(f) * 3, r(16)
        pe.rotation_euler.x, cb.rotation_euler.x = r(34), r(-26)
        J['rabo'].rotation_euler.x, J['rabo'].scale = r(-6), (1.35, 1, 1)
        asas(8 + math.sin(f) * 30, math.sin(f - 0.8) * 20 - 4, math.sin(f - 1.4) * 22)
        for P in J['pernas'].values():
            for o, a in zip(P['nos'], (10, 26, -10)):
                o.rotation_euler.x = r(a)
    elif q in ('golpe1', 'golpe2'):
        um = q == 'golpe1'
        c.location, c.rotation_euler.x = (0, 4 if um else -8, J['alt'] + (12 if um else 5)), r(-26 if um else -4)
        pe.rotation_euler.x, cb.rotation_euler.x, ma.rotation_euler.x = r(-4 if um else 44), r(6 if um else -18), r(22 if um else 30)
        J['rabo'].scale = (1.5, 1, 1)
        asas(46 if um else 10, 14 if um else -16, 10 if um else -20, 8)
        for k, P in enumerate(J['pernas'].values()):
            for o, a in zip(P['nos'], (-50 + k * 14, 26, 22) if um else (-26 + k * 16, 20, 10)):
                o.rotation_euler.x = r(a)
    elif q == 'dano':
        c.location.z, c.rotation_euler = J['alt'] - 3, (r(8), r(12), 0)
        pe.rotation_euler, ma.rotation_euler.x = (r(-18), 0, r(20)), r(26)
        firma(J)
    elif q == 'caido':
        c.location, c.rotation_euler = (0, 0, 9), (r(8), r(158), 0)
        pe.rotation_euler = (r(30), 0, r(30))
        asas(-14, 6, 4)
        for s in (-1, 1):                                 # asas caídas, meio fechadas
            J['aberta%d' % s].rotation_euler.z, J['ante%d' % s].rotation_euler.z, J['maoa%d' % s].rotation_euler.z = r(s * 62), r(-s * 34), r(s * 26)
        for P in J['pernas'].values():
            for o, a in zip(P['nos'], (20, 40, 20)):
                o.rotation_euler.x = r(a)
    else:
        firma(J)


# ---------- 4. Caranguejo-de-casco: caranguejo-dos-coqueiros + eremita, com um pedaço de navio nas costas ----------
def caranguejo(J):
    raiz = J['raiz'] = vazio('caranguejo', (0, 0, 0))
    A = J['alt'] = 17
    c = J['corpo'] = vazio('corpo', (0, 0, A), raiz)
    cf = Pele([(0, -25, 1, 5, 4), (0, -21, 1.5, 10, 7), (0, -12, 2, 14, 9), (0, 0, 1, 15, 9), (0, 12, 0, 12, 8), (0, 20, -1, 6, 5)])
    cf.faz('carapaca', 'casca', c)
    for k, (t, a) in enumerate(((0.2, 0), (0.28, 40), (0.28, -40), (0.38, 15), (0.38, -18), (0.18, 62), (0.18, -62))):
        p, n, _ = cf.ponto(t, a)
        bola('pint%d' % k, 1.6, tuple(p), 'pinta', c, seg=10)
    # o casco: chapas de navio curvas, remendadas
    h = J['casco'] = vazio('casco', (0, 6, 5), c, (r(-6), r(4), 0))
    ch = Pele([(0, -21, 9, 14, 13), (0, -15, 11, 25, 22), (0, 0, 13, 31, 28), (0, 16, 11, 28, 24), (0, 28, 6, 17, 15), (0, 33, 3, 6, 6)])
    ch.faz('forro', 'chapa_escura', h, aneis=20)
    rnd = random.Random(4)
    chapas = [bmesh.new() for _ in range(3)]
    reb = []
    for k in range(9):
        for i in range(3):
            j0 = 0.06 + (0.10 if k % 2 else 0)
            t0, t1 = j0 + i * 0.28, min(0.96, j0 + (i + 1) * 0.28 + 0.015)
            a0 = -117 + k * 26
            a1 = a0 + 27.5
            if (k, i) in ((2, 2), (6, 0)):                 # buracos: faltou chapa
                continue
            m = 2 if k in (1, 7) and i != 1 else rnd.choice((0, 0, 1))
            bm, alt, gr = chapas[m], 0.6 + (k % 2) * 1.5 + rnd.random() * 1.1, []
            for u in range(4):
                linha = []
                for v in range(5):
                    p, n, _ = ch.ponto(t0 + (t1 - t0) * u / 3, a0 + (a1 - a0) * v / 4)
                    linha.append(bm.verts.new(p + n * alt))
                gr.append(linha)
            for u in range(3):
                for v in range(4):
                    bm.faces.new((gr[u][v], gr[u][v + 1], gr[u + 1][v + 1], gr[u + 1][v]))
            for tt, aa in ((t0 + 0.02, a0 + 4), (t0 + 0.02, a1 - 4), (t1 - 0.02, a0 + 4), (t1 - 0.02, a1 - 4)):
                p, n, _ = ch.ponto(tt, aa)
                reb.append(p + n * (alt + 0.5))
    for m, bm in zip(('chapa', 'ferrugem', 'tinta'), chapas):
        malha('ch' + m, bm, m, h, grossura=1.1)
    for k, p in enumerate(reb):
        bola('reb%d' % k, 0.85, tuple(p), 'rebite', h, seg=6)
    for k, (t, a, ra) in enumerate(((0.42, 58, 6.5), (0.62, -64, 5.5))):      # vigias do navio
        p, n, _ = ch.ponto(t, a)
        o = vazio('vigia%d' % k, tuple(p + n * 1.6), h)
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = n.to_track_quat('Z', 'Y')
        anel('aro%d' % k, ra, 1.5, (0, 0, 0.6), 'bronze', o)
        bola('vid%d' % k, ra * 0.95, (0, 0, 0), 'vidro', o, esc=(1, 1, 0.22))
        for j in range(6):
            bola('par%d%d' % (k, j), 0.8, (math.cos(j * 1.047) * ra, math.sin(j * 1.047) * ra, 1.9), 'rebite', o, seg=6)
    for k, (t, a) in enumerate(((0.3, 20), (0.55, -30), (0.7, 80), (0.35, -75), (0.6, 30))):      # ferrugem escorrida
        p, n, _ = ch.ponto(t, a)
        o = bola('esc%d' % k, 3.4, tuple(p + n * 1.9), 'ferrugem2', h, esc=(1.3, 0.8, 0.35), seg=12)
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = n.to_track_quat('Z', 'Y')
    # a chaminé torta, a grade do convés e a ponta da proa por cima da cabeça
    cm = vazio('chamine', (-9, 12, 30), h, (r(-20), r(-20), 0))
    tubo('cham', 5.6, 6.4, 19, (0, 0, 17), 'chapa', cm, lados=18)
    tubo('chamt', 6.0, 6.0, 4, (0, 0, 14), 'tinta', cm, lados=18)
    anel('chama', 5.6, 1.0, (0, 0, 17), 'ferrugem', cm)
    bola('chamb', 4.9, (0, 0, 16.8), 'preto', cm, esc=(1, 1, 0.12))
    for s in (-1, 1):
        caixa('proa%d' % s, (1.6, 26, 15), (6.4 * s, -23, 17), 'ferrugem' if s > 0 else 'chapa', h, 0.5, rot=(r(-14), r(10 * s), r(24 * s)))
        pts = [tuple(ch.ponto(tt, 48 * s)[0] + Vector((0, 0, 9))) for tt in (0.2, 0.36, 0.52, 0.68)]
        fio('grade%d' % s, pts, 0.7, 'ferrugem2', h)
        for k, q in enumerate(pts):
            tubo('gr%d%d' % (s, k), 0.6, 0.6, 11, q, 'ferrugem2', h, lados=6)
    caixa('roda', (3, 30, 3), (0, -26, 24), 'ferrugem2', h, 0.6, rot=(r(-20), 0, 0))
    # mastro quebrado, corda, cracas, um pano
    ms = vazio('mastro', (6, 4, 36), h, (r(-14), r(16), 0))
    tubo('mast', 1.9, 2.4, 26, (0, 0, 22), 'madeira', ms, lados=10)
    tubo('verga', 1.0, 1.2, 22, (-11, 0, 15), 'madeira', ms, rot=(0, r(-96), 0), lados=8)
    G.pano('trapo', 3, 7, 15, 'pano', ms, loc=(-6, 0, 14), pregas=5, fundo=1.4, rasgo=6, ach=0.25, semente=3)
    fio('corda', [tuple(ch.ponto(0.3 + 0.05 * math.sin(k), -110 + k * 22)[0] * 1.07) for k in range(11)], 1.0, 'corda', h)
    fio('corda2', [(6, 4, 52), (14, 10, 40), tuple(ch.ponto(0.7, 50)[0] * 1.04)], 0.6, 'corda', h)
    for k in range(26):
        p, n, _ = ch.ponto(rnd.uniform(0.05, 0.9), rnd.choice((-1, 1)) * rnd.uniform(80, 118))
        o = bola('craca%d' % k, rnd.uniform(1.2, 2.2), tuple(p + n * 1.4), 'craca', h, seg=8)
    # cara: olhos em hastes, antenas, boca
    for s in (-1, 1):
        o = J['haste%d' % s] = vazio('haste%d' % s, (4.4 * s, -23, 5), c, (r(24), r(14 * s), 0))
        tubo('hs%d' % s, 1.0, 1.4, 8, (0, 0, 8), 'casca2', o, lados=8)
        bola('ol%d' % s, 2.0, (0, 0, 9), 'preto', o, esc=(1, 1, 1.25))
        bola('olb%d' % s, 0.6, (-0.7, -1.4, 10.2), 'brilho', o)
        fio('ant%d' % s, [(2.2 * s, -24, 4), (6 * s, -32, 14), (13 * s, -38, 17), (20 * s, -40, 12)], 0.55, 'pinta', c)
        fio('antb%d' % s, [(1.2 * s, -24, 3), (2.4 * s, -30, 8), (3.4 * s, -34, 8)], 0.6, 'pinta', c)
        cone('boca%d' % s, [(3 * s, -24, 0), (2.6 * s, -27, -3), (1.4 * s, -27.5, -7)], (2.0, 1.7, 0.5), 'casca2', c, 8)
    # pinças: a esquerda é enorme
    for s, k in ((-1, 1.35), (1, 0.95)):
        b = J['braco%d' % s] = vazio('braco%d' % s, (11 * s, -18, 1), c)
        cone('bra%d' % s, [(0, 0, 0), (4 * s * k, -5 * k, 1), (7 * s * k, -10 * k, 0)], (3.2 * k, 4 * k, 3.4 * k), 'casca', b, 12)
        p = J['pinca%d' % s] = vazio('pinca%d' % s, (7.4 * s * k, -11 * k, 0), b, (0, 0, r(26 * s)))
        Pele([(0, 2, 0, 2.6 * k, 3 * k), (0, -5 * k, 0, 5.6 * k, 6.6 * k), (0, -12 * k, 0, 5.2 * k, 6.4 * k), (0, -16 * k, -1, 3.6 * k, 4.4 * k)]).faz('palma%d' % s, 'casca', p)
        cone('fixo%d' % s, [(0, -13 * k, -3 * k), (0, -20 * k, -4 * k), (0, -26 * k, -1 * k), (0, -28 * k, 1.5 * k)], (3.4 * k, 2.8 * k, 1.7 * k, 0.3), 'pinta', p, 10)
        d = J['dedo%d' % s] = vazio('dedo%d' % s, (0, -13 * k, 3 * k), p)
        cone('movel%d' % s, [(0, 1, 0), (0, -6 * k, 2.6 * k), (0, -12 * k, 0.6 * k), (0, -15 * k, -2.6 * k)], (3.0 * k, 2.6 * k, 1.6 * k, 0.3), 'pinta', d, 10)
        for j in range(4):
            bola('dt%d%d' % (s, j), 0.9 * k, (0, -(16 + j * 2.6) * k, -1.4 * k), 'dente', p, seg=8)
            bola('vr%d%d' % (s, j), 1.2 * k, (4.6 * s * k, -(4 + j * 3) * k, (3 - j % 2 * 4) * k), 'pinta', p, seg=8)
    # seis patas de andar
    J['patas'] = []
    for s in (-1, 1):
        for k, (y, ang) in enumerate(((-9, -38), (0, 0), (9, 36))):
            q = vazio('pt%d%d' % (s, k), (12 * s, y, 1), c)
            a = vazio('pta%d%d' % (s, k), (0, 0, 0), q)
            Pele([(0, 0, 1, 2.6, 3), (0, 0, -8, 2.9, 4.2), (0, 0, -20, 2.5, 3.4), (0, 0, -23, 1.6, 2)]).faz('fem', 'casca', a, 12, 12)
            for j in range(3):
                bola('pf', 1.2, (0, -3.2, -6 - j * 5), 'pinta', a, seg=8)
            b = vazio('ptb%d%d' % (s, k), (0, 0, -22), a)
            Pele([(0, 0, 1.4, 2.2, 2.4), (0, 0, -8, 2.2, 2.8), (0, 0, -16, 1.7, 2.1)]).faz('tib', 'casca2', b, 10, 12)
            cone('gar', [(0, 0, -15), (0, 0.6, -21), (0, 0, -27)], (1.8, 1.3, 0.2), 'pinta', b, 8)
            J['patas'].append((q, a, b, s, ang, k, (12 * s, y, 1)))


def patas_car(J, alvo):
    """Cada pata num plano vertical próprio; alvo(s, k) = (x, y, z) no chão."""
    c = J['corpo']
    c.rotation_mode = 'XYZ'
    M = c.rotation_euler.to_matrix()
    for q, a, b, s, ang, k, base in J['patas']:
        h = M @ Vector(base) + c.location
        t = Vector(alvo(s, k, ang))
        d = M.inverted() @ (t - h)
        q.rotation_euler = (0, 0, math.atan2(-d.x, d.y))           # +Y do plano aponta para o pé
        u, z = math.hypot(d.x, d.y), -d.z
        L1, L2 = 22, 26
        D = min(L1 + L2 - 0.1, max(5, math.hypot(u, z)))
        base_a = math.atan2(u, z)
        k1 = math.acos((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D))
        k2 = math.acos((L2 * L2 + D * D - L1 * L1) / (2 * L2 * D))
        a.rotation_euler.x, b.rotation_euler.x = base_a + k1, -(k1 + k2)


def pose_caranguejo(J, q):
    c = J['corpo']
    c.location, c.rotation_euler = (0, 0, J['alt']), (0, 0, 0)
    pe0 = lambda s, k, ang: (s * (12 + 30 * math.cos(r(ang))), (k - 1) * 9 + 30 * math.sin(r(ang)), 0)
    for s in (-1, 1):
        J['braco%d' % s].rotation_euler, J['braco%d' % s].scale = (0, 0, 0), (1, 1, 1)
        J['pinca%d' % s].rotation_euler = (0, 0, r(26 * s))
        J['dedo%d' % s].rotation_euler = (r(-8), 0, 0)
        J['haste%d' % s].scale = (1, 1, 1)
    J['casco'].location, J['casco'].rotation_euler = (0, 6, 5), (r(-6), r(4), 0)
    alvo = pe0
    if q[:5] in ('passo', 'corre'):
        f, g = (int(q[5:]) - 1) / 8, q.startswith('corre')
        c.location.z += math.cos(4 * math.pi * f) * (1.6 if g else 0.8) + (2 if g else 0)
        c.rotation_euler = (0, r(math.sin(2 * math.pi * f) * (4 if g else 2.4)), r(math.sin(2 * math.pi * f) * 2))

        def alvo(s, k, ang):
            x, y, _ = pe0(s, k, ang)
            v, h = passada(f + (0.5 if (k + (s > 0)) % 2 else 0), 0.55)      # três de cada vez
            return x, y - v * (13 if g else 7), h * (9 if g else 6)
        for s in (-1, 1):
            J['braco%d' % s].rotation_euler.x = r(math.sin(2 * math.pi * f + s) * 5)
    elif q == 'golpe1':
        c.location, c.rotation_euler = (0, 5, J['alt'] + 3), (r(-9), 0, 0)
        for s in (-1, 1):
            J['braco%d' % s].rotation_euler = (r(-44), 0, r(-14 * s))
            J['dedo%d' % s].rotation_euler.x = r(-46)
    elif q == 'golpe2':
        c.location, c.rotation_euler = (0, -11, J['alt'] - 2), (r(7), 0, 0)
        for s in (-1, 1):
            J['braco%d' % s].rotation_euler = (r(4), 0, r(-26 * s))
            J['pinca%d' % s].rotation_euler.z = r(10 * s)
            J['dedo%d' % s].rotation_euler.x = r(6)
    elif q == 'dano':
        c.location, c.rotation_euler = (3, 4, J['alt'] - 4), (r(-7), r(10), r(8))
    elif q == 'escondido':                                # só a sucata para fora
        c.location = (0, 0, -3)
        J['casco'].location, J['casco'].rotation_euler = (0, -9, 4), (r(9), r(-5), 0)
        for s in (-1, 1):
            J['braco%d' % s].scale = (0.3, 0.3, 0.3)
            J['haste%d' % s].scale = (0.45, 0.45, 0.45)
        alvo = lambda s, k, ang: (s * 17, (k - 1) * 9, -8)
    elif q == 'caido':
        c.location, c.rotation_euler = (0, 0, 8), (r(-4), r(24), 0)
        alvo = lambda s, k, ang: (s * 26, (k - 1) * 13 + 4, 3 if s > 0 else 6)
        for s in (-1, 1):
            J['braco%d' % s].rotation_euler = (r(20), 0, r(18 * s))
    patas_car(J, alvo)


COMUM = {'preto': '#1c1614', 'brilho': '#fdf6e2', 'boca': '#6e2a2a', 'lingua': '#c0625c', 'dente': '#ece0bc', 'olho': '#d8922c'}
BICHOS = {   # como faz, a pose, quadro (largura, altura, pé x, pé y), colunas, cores, manchas
    'hiena': (hiena, pose_hiena, (170, 150, 85, 110), ANDA + LUTA,
              {'pelo': '#b39263', 'pelo_claro': '#d6bd8c', 'pelo_escuro': '#6b4f36', 'malha': '#4c3424', 'crina': '#2f2320', 'crina2': '#5a4030', 'focinho': '#54402f',
               'orelha': '#c9927a', 'pata': '#4e3a2c', 'sal': '#eee7da'}, {}),
    'couraca': (couraca, pose_couraca, (500, 430, 250, 286), ANDA + LUTA + ['cauda1', 'cauda2'],
                {'vao': '#3a2a22', 'couro': '#6f5a4e', 'couro2': '#4f3f38', 'couro_claro': '#94796a', 'escama': '#8a6c46', 'escama2': '#7a5d3d', 'escama3': '#997b50', 'chifre': '#d9ccaa'}, {}),
    'quebraossos': (quebraossos, pose_quebraossos, (260, 240, 130, 172), ['parado'] + ANDA[1:9] + ['voa%d' % i for i in range(1, 9)] + LUTA,
                    {'peito': '#d1752f', 'peito2': '#eba65c', 'cabeca_c': '#f0dcb4', 'asa': '#3c3a44', 'asa2': '#565564', 'asa3': '#74727e', 'bico': '#8d8a84', 'bico2': '#5e5a58',
                     'aro': '#c8321e', 'olho': '#f4d878', 'pata': '#7d7f86', 'osso': '#efe4c6'}, {}),
    'caranguejo': (caranguejo, pose_caranguejo, (210, 190, 105, 128), ANDA + LUTA + ['escondido'],
                   {'casca': '#4a4a78', 'casca2': '#343458', 'pinta': '#d9783a', 'chapa': '#8b8478', 'ferrugem': '#8a5236', 'ferrugem2': '#6a3a26', 'tinta': '#5b7f7c', 'chapa_escura': '#2f2c2e', 'rebite': '#c9b48e',
                    'bronze': '#c79a3e', 'vidro': '#8fc4c0', 'madeira': '#7a5636', 'pano': '#b9a684', 'corda': '#c8a970', 'craca': '#e2dccb'}, {}),
}


def main():
    nome = sys.argv[1]
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    faz, pose, quadro, cols, cores, manchas = BICHOS[nome]
    previa = op('previa')
    pede = op('colunas').split(',') if op('colunas') else cols
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    F.AMOSTRAS[0], F.SS = int(op('amostras', 11)), int(op('ss', 2))
    G.limpa()
    F.TONS, F.LIMIARES = G.TONS7, G.LIMIARES7
    F.COR.clear()
    F.COR.update({**COMUM, **cores})
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.MANCHAS.update(manchas)
    J = {}
    faz(J)
    pose(J, 'parado')
    F.cena()
    G.adensa(quadro)
    G.funde([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials])
    tmp, pecas = tempfile.mkdtemp(prefix='rahal_bicho_'), {}
    for dn, ang in dirs:
        li = [d[0] for d in F.DIRS].index(dn)
        for q in pede:
            pose(J, q)
            J['raiz'].rotation_euler = (0, 0, r(ang))
            b = os.path.join(tmp, '%s_%s' % (dn, q))
            F.recorte([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE')])
            for qual in ('luz', 'cor', 'prof'):
                F.render('%s_%s.png' % (b, qual), qual)
            im = F.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
            for qual in ('luz', 'cor', 'prof'):
                os.remove('%s_%s.png' % (b, qual))
            ys, xs = np.nonzero(im[..., 3])
            x0, y0 = int(xs.min()), int(ys.min())
            pecas['%d,%d' % (li, cols.index(q))] = (x0, y0, im[y0:ys.max() + 1, x0:xs.max() + 1])
        print('pronto:', nome, dn, flush=True)
    saida = previa or os.path.join(SAIDA, nome)
    G.guarda(pecas, saida, cols)
    with open(saida + '.json') as f:
        info = json.load(f)
    info['quadro'] = [F.FW, F.FH]
    with open(saida + '.json', 'w') as f:
        json.dump(info, f, separators=(',', ':'))


if __name__ == '__main__':
    main()
