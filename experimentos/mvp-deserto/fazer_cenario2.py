"""Rahal, mini MVP: peças das regiões do mapa maior (v56), no mesmo processo e na mesma escala de fazer_cenario.py.

    python3 experimentos/mvp-deserto/fazer_cenario2.py               # todas
    python3 experimentos/mvp-deserto/fazer_cenario2.py paredao arco  # só algumas
Saída: arte/<peça>.png e a peça em arte/cenario.json.
"""
import json
import math
import os
import random
import sys

import fazer_cenario as C

fs, r = C.fs, C.r
caixa, bola, anel, rocha, peca = C.caixa, C.bola, C.anel, C.rocha, C.peca
bpy = C.bpy
from mathutils import Vector, noise  # noqa: E402  (vem junto com o Blender)


def tubo(nome, rb, rt, comp, loc, mat, pai, rot=(0, 0, 0), lados=16):
    """Tronco de cone de rb (embaixo) a rt (em cima), com o meio em loc."""
    bpy.ops.mesh.primitive_cone_add(vertices=lados, radius1=rb, radius2=rt, depth=comp)
    return fs._fim(bpy.context.active_object, nome, mat, pai, loc, rot)


VELHAS = set(C.PECAS)

fs.COR.update({
    'rubra': '#b45a38', 'rubra_escura': '#8a3c26', 'rubra_clara': '#cc7a50',
    'carvao': '#3a3230', 'cinza': '#8a807a', 'cinza_clara': '#a89c92', 'escoria': '#544a48',
    'vento': '#a08478', 'vento_escuro': '#7a6260', 'vidro_raio': '#8ac0b8', 'vidro_raio2': '#c4e4d8',
    'coral': '#c8b094', 'coral_rosa': '#b88a78', 'casco': '#6a4e3a', 'casco_claro': '#8a6a4c',
    'mata': '#4e7a3c', 'mata_escura': '#345a2e', 'mata_clara': '#7aa04c', 'mata_funda': '#223c26', 'casca': '#6e5a44', 'casca_escura': '#4e3e30',
    'musgo': '#6a8a4a', 'ruina': '#a8a08c', 'ruina_escura': '#827a68', 'flor': '#c86a7a',
    'marmore': '#e8e2d2', 'marmore_sombra': '#c4baa4', 'ouro': '#c89a3c', 'portao': '#4a3e38',
    'cacto': '#6a8a54', 'cacto_claro': '#8aa868',
})
fs.MANCHAS.update({
    'rubra_m': (0.03, [(0.0, 'rubra_escura'), (0.4, 'rubra'), (0.68, 'rubra_clara')]),
    'ruina_m': (0.05, [(0.0, 'ruina_escura'), (0.38, 'ruina'), (0.7, 'musgo')]),
})
fs.refaz_paleta()


# ---------- Cânions Vermelhos ----------
def falesia(nome, raiz, larg, prof, alt, sem, x0=0, y0=0, afina=0.16, tons=('rubra', 'rubra_escura', 'rubra', 'rubra_clara'), racha=0.13, topo=0.22, pe=True):
    """Pedra de cânion numa malha só: camadas de rocha com beirada, rachaduras de cima a baixo e o topo irregular."""
    rnd = random.Random(sem)
    N = max(44, int((larg + prof) / 5))
    faixas, z = [], 0.0
    while z < alt:   # cada camada: um recuo e uma cor
        h = rnd.choice((9, 13, 18, 26, 38))
        faixas.append((z, min(alt, z + h), rnd.uniform(-0.05, 0.045), rnd.choice(tons)))
        z += h
    niveis = []
    for z0, z1, rec, tom in faixas:
        n = max(1, int((z1 - z0) / 9))
        for k in range(n + 1):
            niveis.append((z0 + (z1 - z0) * k / n * 0.97, rec + (0.018 if k == n else 0), tom))
    fendas = [(rnd.uniform(0, 6.283), rnd.uniform(0.05, 0.13), rnd.uniform(0.4, 1)) for _ in range(max(5, int(larg / 32)))]
    v, f, m = [], [], []
    for z, rec, tom in niveis:
        t = z / alt
        for i in range(N):
            a = i / N * 2 * math.pi
            c, sn = math.cos(a), math.sin(a)
            q = (abs(c) ** 3.2 + abs(sn) ** 3.2) ** (-1 / 3.2)
            g = sum(p * max(0, 1 - abs((a - fa + math.pi) % (2 * math.pi) - math.pi + 0.05 * math.sin(z * 0.05 + fa)) / fl) for fa, fl, p in fendas)
            ru = noise.noise((c * 2.4 + sem, sn * 2.4, z * 0.012)) * 0.13 + noise.noise((c * 7 + sem, sn * 7, z * 0.05)) * 0.045
            k = q * (1 - afina * t ** 1.4 + rec + ru - racha * min(1, g) + 0.09 * max(0, 0.12 - t) / 0.12)
            x, y = c * larg / 2 * k, sn * prof / 2 * k
            alto = 1 - topo * (0.5 + 0.9 * noise.noise((x * 0.013 + sem * 3.1, y * 0.006, 0.5)))   # o topo sobe e desce
            alto = round(alto * 9) / 9 if topo else 1
            v.append((x, y, z * min(1.0, alto)))
    for j in range(len(niveis) - 1):
        for i in range(N):
            f.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i)); m.append(niveis[j + 1][2])
    b, borda = (len(niveis) - 1) * N, v[-N:]
    meio = sum(p[2] for p in borda) / N
    for k in (0.8, 0.55, 0.28):   # o topo: anéis que vão ficando planos até o meio
        for x, y, z in borda:
            v.append((x * k, y * k, meio + (z - meio) * k ** 2 + noise.noise((x * k * 0.03 + sem, y * k * 0.03, 1.5)) * 5 + 2))
        for i in range(N):
            f.append((b + i, b + (i + 1) % N, b + N + (i + 1) % N, b + N + i)); m.append(tons[-1] if k > 0.6 else tons[0])
        b += N
    v.append((0, 0, meio + 3))
    for i in range(N):
        f.append((b + i, b + (i + 1) % N, len(v) - 1)); m.append(tons[0])
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f)
    o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o)
    nomes = list(dict.fromkeys(m))
    fs._fim(o, nome, nomes[0], raiz, (x0, y0, 0), (0, 0, 0), liso=False)
    for n in nomes[1:]:
        me.materials.append(fs.material(n))
    for p, n in zip(me.polygons, m):
        p.material_index = nomes.index(n)
    if pe:
        for i in range(max(3, int(larg / 40))):
            rocha('%s_l%d' % (nome, i), rnd.uniform(7, 17), (x0 + rnd.uniform(-larg / 2, larg / 2), y0 - prof / 2 - rnd.uniform(2, 20), 4), rnd.choice(tons), raiz, (1.3, 1.0, 0.8), 5, sem + i)
    return o


def malha(nome, raiz, v, f, m, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Uma malha solta, com uma cor por face."""
    me = bpy.data.meshes.new(nome); me.from_pydata(v, [], f)
    o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o)
    nomes = list(dict.fromkeys(m))
    fs._fim(o, nome, nomes[0], raiz, loc, rot, liso=False)
    for n in nomes[1:]:
        me.materials.append(fs.material(n))
    for p, n in zip(me.polygons, m):
        p.material_index = nomes.index(n)
    return o


def folhagem(nome, raiz, copas, n, tam, sem=1, tons=('mata_clara', 'mata', 'mata_escura', 'mata_funda'), miolo=True):
    """Copa de folhas de verdade: cada tufo (x, y, z, raio, achata) vira muitas folhas viradas para fora, claras em cima e escuras embaixo."""
    rnd = random.Random(sem)
    v, f, m = [], [], []
    for x, y, z, R, ac in copas:
        if miolo:
            bola('%s_m%d' % (nome, len(f)), R * 0.8, (x, y, z), tons[3], raiz, esc=(1, 1, ac))
        for _ in range(int(n * (R / 40) ** 1.6)):
            u, a = rnd.uniform(-0.75, 1), rnd.uniform(0, 6.283)
            q = math.sqrt(1 - u * u)
            d = Vector((math.cos(a) * q, math.sin(a) * q, u))
            if d.y > 0.55:   # as costas da copa não aparecem
                continue
            p = Vector((x, y, z)) + Vector((d.x, d.y, d.z * ac)) * R * rnd.uniform(0.82, 1.1)
            cai = Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.3, 0.3), -0.75))   # a ponta da folha pende
            comp = (cai - d * cai.dot(d)); comp = comp.normalized() if comp.length > 0.05 else Vector((1, 0, 0))
            lado = d.cross(comp).normalized(); t = tam * rnd.uniform(0.7, 1.25)
            k = len(v)
            v += [p - comp * t * 0.5 + d * t * 0.1, p + lado * t * 0.34 + d * t * 0.22, p + comp * t * 0.75, p - lado * t * 0.34 + d * t * 0.22]
            f.append((k, k + 1, k + 2, k + 3))
            luz = d.z * 0.62 - d.x * 0.34 - d.y * 0.12 + rnd.uniform(-0.3, 0.3)
            m.append(tons[0] if luz > 0.52 else tons[1] if luz > 0.08 else tons[2] if luz > -0.35 else tons[3])
    malha(nome, raiz, [tuple(p) for p in v], f, m)


def curvo(nome, raiz, pts, raios, mats, lados=9):
    """Um tubo que segue os pontos: osso curvo, galho, raiz."""
    v, f, m = [], [], []
    for i, p in enumerate(pts):
        a, b = Vector(pts[max(0, i - 1)]), Vector(pts[min(len(pts) - 1, i + 1)])
        d = (b - a).normalized(); u = d.cross(Vector((0, 1, 0.01))).normalized(); w = d.cross(u)
        for k in range(lados):
            g = k / lados * 6.283
            v.append(tuple(Vector(p) + (u * math.cos(g) + w * math.sin(g)) * raios[i]))
    for i in range(len(pts) - 1):
        for k in range(lados):
            q = (k + 1) % lados
            f.append((i * lados + k, i * lados + q, (i + 1) * lados + q, (i + 1) * lados + k)); m.append(mats[(i * 7 + k * 3) % len(mats)] if (i * 5 + k) % 11 == 0 else mats[0])
    malha(nome, raiz, v, f, m)


def ruina(nome, raiz, p, q, alturas, esp, mat, topo, sujo):
    """Parede quebrada de p até q: o alto segue a lista de alturas, e a fuligem sobe do chão."""
    n = len(alturas) - 1
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    nx, ny = -(q[1] - p[1]) / d * esp / 2, (q[0] - p[0]) / d * esp / 2
    v, f, m = [], [], []
    for i, h in enumerate(alturas):
        x, y = p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n
        for s in (1, -1):
            v += [(x + nx * s, y + ny * s, z) for z in (0, h * (0.34 + 0.12 * math.sin(i * 2.3)), h)]
    for i in range(n):
        a, b = i * 6, i * 6 + 6
        for k, c in ((0, sujo), (1, mat)):
            f += [(a + k, b + k, b + k + 1, a + k + 1), (a + 3 + k, a + 4 + k, b + 4 + k, b + 3 + k)]; m += [c, c]
        f.append((a + 2, b + 2, b + 5, a + 5)); m.append(topo)
    f += [(0, 1, 4, 3), (1, 2, 5, 4), (n * 6, n * 6 + 3, n * 6 + 4, n * 6 + 1), (n * 6 + 1, n * 6 + 4, n * 6 + 5, n * 6 + 2)]; m += [mat] * 4
    return malha(nome, raiz, v, f, m)


@peca('paredao', 640, 560, 320, 430, 0)
def paredao(raiz):
    falesia('g', raiz, 440, 150, 262, 3, topo=0.1)
    falesia('p', raiz, 190, 130, 150, 5, -150, -34, topo=0.08, pe=False)
    falesia('q', raiz, 120, 90, 92, 6, 150, -52, pe=False)



@peca('paredao2', 520, 470, 260, 360, 0)
def paredao2(raiz):
    falesia('g', raiz, 300, 150, 232, 8, topo=0.1)
    falesia('p', raiz, 130, 100, 128, 9, 82, -46, topo=0.06, pe=False)



@peca('agulha', 220, 420, 110, 370, 46)
def agulha(raiz):
    falesia('g', raiz, 98, 84, 214, 14, afina=0.52, topo=0)
    falesia('t', raiz, 78, 66, 66, 15, 2, 0, afina=0.3, topo=0, pe=False).location.z = 206



@peca('arco_pedra', 520, 420, 260, 340, 0)
def arco_pedra(raiz):
    falesia('e', raiz, 116, 104, 196, 21, -146, 0, 0.1, topo=0.08)
    falesia('d', raiz, 130, 108, 196, 22, 146, 0, 0.1, topo=0.08)
    # a ponte: uma tira de pedra curva, grossa nas pontas
    v, f, N, M = [], [], 14, 26
    for j in range(M + 1):
        a = math.pi * (1 - j / M); cx, cz = math.cos(a) * 150, 150 + math.sin(a) * 74
        for i in range(N):
            b = i / N * 2 * math.pi
            q = 1 + noise.noise((j * 0.33, i * 0.5, 2.0)) * 0.34
            ra, rb = (34 + 20 * abs(math.cos(a))) * q, 44 * q
            v.append((cx + math.cos(a) * math.cos(b) * ra, math.sin(b) * rb, cz + math.sin(a) * math.cos(b) * ra))
    for j in range(M):
        for i in range(N):
            f.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
    me = bpy.data.meshes.new('ponte'); me.from_pydata(v, [], f); o = bpy.data.objects.new('ponte', me); bpy.context.collection.objects.link(o)
    fs._fim(o, 'ponte', 'rubra', raiz, (0, 0, 0), (0, 0, 0), liso=False); me.materials.append(fs.material('rubra_clara')); me.materials.append(fs.material('rubra_escura'))
    for p in me.polygons:
        p.material_index = 1 if p.center.z > 226 else 2 if (int(p.center.z) // 13) % 4 == 0 else 0



@peca('pedra_rubra', 220, 170, 110, 126, 56)
def pedra_rubra(raiz):
    rocha('p1', 44, (-8, 4, 18), 'rubra', raiz, (1.3, 1.0, 0.8), 9, 1)
    rocha('p2', 30, (40, -8, 10), 'rubra_escura', raiz, (1.1, 1.0, 0.8), 7, 2)
    rocha('p3', 18, (-52, -16, 5), 'rubra_clara', raiz, (1.0, 1.0, 0.7), 4, 3)


@peca('cacto', 170, 240, 85, 206, 14)
def cacto(raiz):
    def gomo(n, rx, h, x, z, ang=0):
        tubo(n, rx, rx * 0.92, h, (x, 0, z), 'cacto', raiz, rot=(0, r(ang), 0), lados=10)
    gomo('t', 13, 112, 0, 56); bola('tp', 12, (0, 0, 113), 'cacto', raiz)
    for s, z, h in ((-1, 46, 44), (1, 62, 34)):
        gomo('b%d' % s, 7.5, 30, s * 20, z, 90)
        gomo('c%d' % s, 8, h, s * 32, z + h / 2 - 3); bola('cp%d' % s, 7.6, (s * 32, 0, z + h - 3), 'cacto_claro', raiz)
    for i in range(7):
        a = r(200 + i * 24)
        tubo('l%d' % i, 0.9, 0.9, 104, (math.cos(a) * 12.6, math.sin(a) * 12.6, 56), 'cacto_claro', raiz, lados=5)
    bola('flor', 5, (4, -5, 122), 'flor', raiz)


@peca('casa_rocha', 420, 380, 210, 300, 0)
def casa_rocha(raiz):
    """Casa cavada no paredão: fachada lisa, porta, duas janelas e varanda de madeira."""
    falesia('g', raiz, 350, 150, 236, 31, 0, 26, 0.12, racha=0.08, topo=0.08)
    caixa('fachada', (200, 20, 120), (0, -50, 60), 'reboco', raiz, 4, dobra=1)
    C._porta(raiz, -40, -60, 42, 84)
    for x in (38, 74):
        caixa('jan%d' % x, (24, 2, 26), (x, -61, 74), 'porta_escura', raiz, 0.4)
    caixa('verga', (212, 26, 8), (0, -54, 124), 'madeira_escura', raiz, 1)
    for i in range(6):
        tubo('v%d' % i, 3, 3, 18, (-85 + i * 34, -66, 124), 'madeira', raiz, rot=(r(90), 0, 0), lados=8)
    caixa('pano', (54, 2, 40), (-40, -84, 104), 'toldo', raiz, 0.6, rot=(r(-70), 0, 0), dobra=0.6)
    for i, (x, h) in enumerate(((24, 20), (38, 14), (96, 24))):
        tubo('pote%d' % i, 7, 9, h, (x, -76, h / 2), 'jarro', raiz, lados=14)


@peca('ninho', 420, 280, 210, 190, 0)
def ninho(raiz, ovos=True):
    """O ninho da Mãe-dos-Cânions: roda de galhos e ossos com três ovos do tamanho de uma pessoa sentada."""
    rnd = random.Random(12)
    for i in range(70):
        a = rnd.uniform(0, 6.283); d = rnd.uniform(118, 150)
        tubo('g%d' % i, 3.4, 2.2, rnd.uniform(60, 104), (math.cos(a) * d, math.sin(a) * d * 0.72, rnd.uniform(4, 28)),
             'osso' if i % 9 == 0 else ('galho', 'casca_escura', 'madeira_escura')[i % 3], raiz, rot=(r(90 + rnd.uniform(-14, 14)), 0, a + rnd.uniform(-0.35, 0.35)), lados=6)
    for i, (x, y) in enumerate(((-42, 6), (36, 24), (14, -34)) if ovos else ()):
        bola('ovo%d' % i, 26, (x, y, 26), 'coral', raiz, esc=(1, 1, 1.28))
        for k in range(9):
            a = rnd.uniform(3.4, 6.0)
            bola('pt%d_%d' % (i, k), rnd.uniform(2.4, 4.6), (x + math.cos(a) * 25, y + math.sin(a) * 25, 26 + rnd.uniform(-14, 18)), 'rubra_escura', raiz)


@peca('ninho_vazio', 420, 280, 210, 190, 0)
def ninho_vazio(raiz):
    ninho(raiz, False)
    rnd = random.Random(4)
    for i in range(9):      # casca quebrada e palha amassada
        bola('cs%d' % i, rnd.uniform(5, 10), (rnd.uniform(-50, 50), rnd.uniform(-34, 34), 3), 'coral', raiz, esc=(1.3, 1, 0.35))


# ---------- As Cinzas ----------
def _galhos(raiz, base, h, mat, sem, folhas=None):
    rnd = random.Random(sem)
    tubo('tronco', base, base * 0.5, h, (0, 0, h / 2), mat, raiz, rot=(0, r(rnd.uniform(-4, 4)), 0), lados=9)
    for i in range(7):
        a, inc, c = i * 0.9 + rnd.uniform(-0.3, 0.3), rnd.uniform(35, 62), rnd.uniform(0.32, 0.55) * h
        z = h * rnd.uniform(0.5, 0.96)
        x, y = math.cos(a) * math.sin(r(inc)) * c / 2, math.sin(a) * math.sin(r(inc)) * c / 2
        tubo('g%d' % i, base * 0.3, base * 0.1, c, (x, y, z + math.cos(r(inc)) * c / 2), mat, raiz, rot=(0, r(inc), a), lados=6)
        if folhas:
            bola('f%d' % i, rnd.uniform(30, 44), (x * 2, y * 2, z + math.cos(r(inc)) * c), folhas[i % len(folhas)], raiz, esc=(1.2, 1.1, 0.8))


@peca('arvore_queimada', 260, 330, 130, 296, 16)
def arvore_queimada(raiz):
    _galhos(raiz, 13, 190, 'carvao', 4)


@peca('escoria', 260, 170, 130, 126, 62)
def escoria(raiz):
    for i, (x, y, z, k, m) in enumerate(((0, 6, 16, 44, 'escoria'), (-46, -6, 8, 28, 'carvao'), (44, -8, 9, 30, 'cinza'), (12, -26, 5, 20, 'escoria'), (-18, -24, 4, 16, 'ferrugem'))):
        rocha('e%d' % i, k, (x, y, z), m, raiz, (1.35, 1.0, 0.72), 8, i + 3)


@peca('ferro_velho', 320, 250, 160, 190, 0)
def ferro_velho(raiz):
    """Pilha de ferro: chapas, roda dentada, canos e um pedaço de vagão."""
    rnd = random.Random(6)
    caixa('vagao', (130, 66, 60), (-30, 14, 30), 'chapa', raiz, 2, rot=(0, r(7), r(8)), dobra=1)
    for i in range(12):
        caixa('ch%d' % i, (rnd.uniform(34, 74), 3, rnd.uniform(24, 46)), (rnd.uniform(-70, 90), rnd.uniform(-38, 10), rnd.uniform(8, 54)),
              rnd.choice(('ferrugem', 'ferrugem_clara', 'metal', 'escoria')), raiz, 0.6, rot=(r(rnd.uniform(-70, 70)), r(rnd.uniform(-30, 30)), r(rnd.uniform(-40, 40))))
    anel('roda', 34, 7, (74, -30, 34), 'ferrugem', raiz, rot=(r(72), 0, r(14)))
    for i in range(8):
        a = i * math.pi / 4
        caixa('d%d' % i, (11, 12, 11), (74 + math.cos(a) * 41, -30 - math.sin(a) * 12, 34 + math.sin(a) * 39), 'ferrugem', raiz, 1, rot=(0, -a, 0))
    for i in range(5):
        tubo('cano%d' % i, 6, 6, 120, (20 + i * 9, -44 + i * 3, 8 + (i % 2) * 11), 'metal' if i % 2 else 'ferrugem', raiz, rot=(0, r(90), r(16)), lados=10)


@peca('chamine', 220, 460, 110, 408, 44)
def chamine(raiz):
    for i in range(9):
        tubo('t%d' % i, 40 - i * 2.2, 38 - i * 2.2, 34, (0, 0, 17 + i * 33), 'telha' if i % 3 else 'escoria', raiz, lados=18)
    for z in (70, 170, 270):
        anel('cinta%d' % z, 38 - z * 0.055, 2.6, (0, 0, z), 'ferrugem', raiz)
    rocha('q', 16, (-30, -34, 6), 'telha', raiz, (1.3, 1, 0.8), 3, 2)


@peca('casa_queimada', 360, 300, 180, 230, 0)
def casa_queimada(raiz):
    """Casa que pegou fogo: paredes de adobe quebradas, fuligem, o telhado caído para dentro."""
    rnd = random.Random(12)
    a, b, g = 'cinza_clara', 'marmore_sombra', 'escoria'
    ruina('fundo', raiz, (-116, 66), (116, 66), [118, 122, 108, 112, 84, 70, 76, 52, 58, 40, 30], 16, a, b, g)
    ruina('esq', raiz, (-116, -66), (-116, 66), [58, 66, 60, 84, 96, 112, 118], 16, a, b, g)
    ruina('dir', raiz, (116, -66), (116, 66), [20, 26, 44, 36, 48, 34, 30], 16, a, b, g)
    ruina('fr1', raiz, (-116, -66), (-34, -66), [58, 64, 50, 56, 34, 18], 16, a, b, g)
    ruina('fr2', raiz, (28, -66), (116, -66), [26, 38, 30, 34, 20], 16, a, b, g)
    caixa('janela', (34, 20, 30), (-56, 66, 74), 'carvao', raiz, 1)
    caixa('chao', (214, 116, 3), (0, 0, 1.5), 'carvao', raiz, 1)
    for i in range(6):      # vigas: uma ponta na parede do fundo, a outra no chão
        x = -92 + i * 35
        tubo('viga%d' % i, 6, 4.6, 128 - (i % 3) * 14, (x + 4, 12 - (i % 2) * 12, 44 - i * 4), 'carvao' if i % 3 else 'escoria', raiz, rot=(r(-46 - i * 5), r(rnd.uniform(-16, 16)), 0), lados=7)
    for i in range(16):
        rocha('ent%d' % i, rnd.uniform(6, 14), (rnd.uniform(-100, 100), rnd.uniform(-52, 40), 6), rnd.choice((a, g, 'carvao', b)), raiz, (1.3, 1, 0.7), 5, i)
    for i in range(7):      # o que caiu para fora
        rocha('fora%d' % i, rnd.uniform(5, 11), (rnd.uniform(-130, 140), rnd.uniform(-98, -78), 4), rnd.choice((a, b, g)), raiz, (1.3, 1, 0.7), 5, 40 + i)


# ---------- A Tempestade ----------
@peca('vidro_raio', 180, 210, 90, 176, 24)
def vidro_raio(raiz):
    """Vidro de raio: a areia que derreteu e subiu em galhos ocos."""
    rnd = random.Random(9)
    for i in range(15):
        a, inc, c = rnd.uniform(0, 6.28), rnd.uniform(4, 40), rnd.uniform(44, 120)
        tubo('v%d' % i, rnd.uniform(5, 8.5), 1.4, c, (math.cos(a) * (8 + inc * 0.45), math.sin(a) * (6 + inc * 0.3), c / 2), 'vidro_raio2' if i % 3 == 0 else 'vidro_raio', raiz, rot=(0, r(inc), a), lados=6)
    for i in range(8):
        rocha('b%d' % i, rnd.uniform(6, 12), (rnd.uniform(-38, 38), rnd.uniform(-24, 12), 3), 'vento_escuro' if i % 2 else 'vidro_raio', raiz, (1.3, 1, 0.6), 2, i)


@peca('pedra_vento', 260, 240, 130, 200, 40)
def pedra_vento(raiz):
    """Rocha comida pelo vento: pé fino e cabeça larga, toda riscada."""
    T = ('vento', 'vento_escuro', 'vento')
    falesia('pe', raiz, 74, 60, 84, 41, 0, 0, 0.42, T, 0.05, 0)
    falesia('cab', raiz, 160, 104, 82, 42, 14, 0, 0.2, T, 0.05, 0.2, pe=False).location.z = 70
    rocha('sob', 40, (10, 0, 74), 'vento_escuro', raiz, (1.5, 1.05, 0.6), 6, 4)


@peca('para_raio', 180, 420, 90, 380, 14)
def para_raio(raiz):
    """Mastro de ferro torto, com cabos partidos: alguém já tentou prender o raio."""
    tubo('m1', 6, 5, 200, (0, 0, 100), 'metal', raiz, lados=8)
    tubo('m2', 4.5, 2, 130, (14, 0, 256), 'ferrugem', raiz, rot=(0, r(13), 0), lados=8)
    for z in (120, 170, 214):
        anel('a%d' % z, 13, 3, (0 if z < 200 else 6, 0, z), 'vidro_raio', raiz)
    for i, (a, c) in enumerate(((20, 170), (-24, 150))):
        tubo('cabo%d' % i, 1.4, 1.4, c, (math.sin(r(a)) * c / 2, -6, 180 - c / 2 + 10), 'borracha', raiz, rot=(0, r(-a), 0), lados=5)
    rocha('b', 22, (0, -4, 5), 'vento_escuro', raiz, (1.4, 1, 0.6), 4, 3)


@peca('maquina_parada', 480, 390, 215, 300, 0)
def maquina_parada(raiz):
    """Máquina de antes da Secagem, meio enterrada: caldeira torta, a roda dentada solta na frente e o guindaste parado no ar."""
    e = fs.vazio('cald', (-26, 34, 46), raiz, (0, r(7), r(-16)))
    tubo('tambor', 60, 60, 176, (0, 0, 0), 'chapa', e, rot=(0, r(90), 0), lados=26)
    for s in (-1, 1):
        bola('tampa%d' % s, 59, (88 * s, 0, 0), 'ferrugem', e, (0.42, 1, 1))
        for k in range(14):
            q = k / 14 * 6.283
            bola('reb%d_%d' % (s, k), 3, (80 * s, math.cos(q) * 61, math.sin(q) * 61), 'metal', e)
    for x in (-46, 2, 50):
        anel('cinta%d' % x, 61, 4, (x, 0, 0), 'escoria', e, rot=(0, r(90), 0))
    tubo('boca', 17, 17, 40, (-34, -6, 70), 'escoria', e, lados=16)
    anel('boca_a', 17, 4, (-34, -6, 90), 'ferrugem', e)
    tubo('cano1', 8, 8, 62, (34, -10, 82), 'ferrugem', e, lados=12)
    tubo('cano2', 8, 8, 66, (66, -10, 111), 'ferrugem', e, rot=(0, r(90), 0), lados=12)
    bola('cotov', 10, (34, -10, 111), 'escoria', e)
    tubo('rasgo', 24, 20, 8, (-40, -58, 8), 'carvao', e, rot=(r(84), 0, 0), lados=7)
    d = fs.vazio('roda', (-112, -56, 34), raiz, (r(68), 0, r(24)))      # a roda dentada, encostada
    anel('aro', 54, 9, (0, 0, 0), 'ferrugem', d)
    tubo('cubo', 13, 13, 20, (0, 0, 0), 'escoria', d, lados=14)
    for k in range(6):
        caixa('raio%d' % k, (92, 7, 7), (0, 0, 0), 'ferrugem', d, 1, rot=(0, 0, r(k * 30))) if k < 3 else None
    for k in range(16):
        q = k / 16 * 6.283
        caixa('dente%d' % k, (15, 11, 13), (math.cos(q) * 66, math.sin(q) * 66, 0), 'chapa', d, 1, rot=(0, 0, q))
    g = fs.vazio('lanca', (84, 20, 0), raiz, (r(-4), r(24), 0))         # o guindaste de treliça
    for x, y in ((-13, -13), (13, -13), (13, 13), (-13, 13)):
        tubo('perna%d%d' % (x, y), 4, 3.4, 236, (x, y, 118), 'ferrugem', g, lados=6)
    for k in range(7):
        s = 1 if k % 2 else -1
        for y in (-13, 13):
            tubo('tr%d%d' % (k, y), 2.6, 2.6, 42, (0, y, 20 + k * 32), 'escoria', g, rot=(0, r(40 * s), 0), lados=5)
    tubo('polia', 20, 20, 14, (4, 0, 242), 'chapa', g, rot=(r(90), 0, 0), lados=18)
    topo = (84 + 252 * math.sin(r(24)) + 8, 20, 252 * math.cos(r(24)))
    tubo('cabo', 1.8, 1.8, 104, (topo[0] + 10, topo[1] - 8, topo[2] - 62), 'carvao', raiz, lados=6)
    anel('gancho', 10, 3.4, (topo[0] + 10, topo[1] - 8, topo[2] - 122), 'escoria', raiz, rot=(r(90), 0, 0))
    C.monte_areia(raiz, 20, -30, 150, 40, 22)


# ---------- Baía Seca ----------
@peca('barco', 380, 260, 190, 180, 0)
def barco(raiz):
    """Barco de pesca tombado na lama seca: dá para ver o fundo, as costelas e os buracos onde faltam tábuas."""
    rnd = random.Random(5)
    b = fs.vazio('b', (0, 10, 44), raiz, (r(38), r(-5), r(8)))
    NX, NA, L = 26, 12, 156
    def ponto(i, k, e=1.0):
        u = i / NX * 2 - 1
        larg = 56 * max(0.0, 1 - abs(u) ** 2.6) ** 0.62 + 1.5
        fundo = 48 * max(0.0, 1 - abs(u) ** 5) ** 0.5 + 5
        a = math.pi * k / NA
        borda = 14 * abs(u) ** 2.4 + (10 * max(0, u) ** 3)       # a proa sobe
        return (u * L * (1 - 0.0 * k), -math.cos(a) * larg * e, borda - math.sin(a) ** 0.8 * fundo * e)
    furo = {(9, 2), (10, 2), (11, 2), (16, 3), (17, 3), (5, 9), (6, 9), (18, 9), (19, 9), (20, 9), (12, 10), (13, 10)}
    for nome, e, tons in (('fora', 1.0, ('casco', 'casco_claro')), ('dentro', 0.93, ('casca_escura', 'casco'))):
        v, f, m = [], [], []
        for i in range(NX + 1):
            v += [ponto(i, k, e) for k in range(NA + 1)]
        for i in range(NX):
            for k in range(NA):
                if (i, k) in furo:
                    continue
                q = i * (NA + 1) + k
                f.append((q, q + 1, q + NA + 2, q + NA + 1)); m.append(tons[(k + (i + k * 5) // 9) % 2])
        malha(nome, b, v, f, m)
    for k in (0, NA):       # a borda
        for i in range(NX):
            p, q = ponto(i, k), ponto(i + 1, k)
            d = math.dist(p, q)
            caixa('bd%d_%d' % (k, i), (d + 2, 8, 6), tuple((p[j] + q[j]) / 2 for j in range(3)), 'casco_claro', b, 0.8, rot=(0, -math.atan2(q[2] - p[2], q[0] - p[0]), math.atan2(q[1] - p[1], q[0] - p[0])))
    for i in range(3, NX - 1, 3):      # as costelas por dentro
        for k in range(NA):
            p, q = ponto(i, k, 0.9), ponto(i, k + 1, 0.9)
            tubo('co%d_%d' % (i, k), 3, 3, math.dist(p, q) + 2, tuple((p[j] + q[j]) / 2 for j in range(3)), 'casca', b, rot=(math.atan2(-(q[1] - p[1]), q[2] - p[2]), 0, 0), lados=6)
    for u, w in ((-70, 100), (24, 108)):     # os bancos
        caixa('banco%d' % u, (20, w * 0.92, 5), (u, 0, -8), 'casco_claro', b, 1)
    tubo('mastro', 6, 5, 66, (-22, 0, 4), 'casca', b, rot=(0, r(6), 0), lados=9)
    for i in range(4):
        caixa('tabua%d' % i, (rnd.uniform(40, 66), 10, 4), (-90 + i * 62, -78 - (i % 2) * 14, 3), 'casco_claro' if i % 2 else 'casco', raiz, 0.8, rot=(0, 0, r(rnd.uniform(-26, 26))))
    C.monte_areia(raiz, 10, 22, 150, 34, 10)


@peca('coral', 170, 150, 85, 118, 26)
def coral(raiz):
    rnd = random.Random(17)
    for i in range(20):
        a, inc, c = rnd.uniform(0, 6.28), rnd.uniform(6, 54), rnd.uniform(26, 66)
        tubo('c%d' % i, 7, 4, c, (math.cos(a) * inc * 0.5, math.sin(a) * inc * 0.4, c / 2), 'coral_rosa' if i % 4 == 0 else 'coral', raiz, rot=(0, r(inc), a), lados=7)
        bola('p%d' % i, 5, (math.cos(a) * (inc * 0.5 + math.sin(r(inc)) * c / 2), math.sin(a) * (inc * 0.4 + math.sin(r(inc)) * c / 2), c / 2 + math.cos(r(inc)) * c / 2), 'coral', raiz)


@peca('cais', 420, 260, 210, 190, 0)
def cais(raiz):
    """Um pedaço de cais que ficou alto e seco."""
    for i in range(12):
        if i in (4, 9):
            continue
        caixa('t%d' % i, (24, 96, 6), (-150 + i * 27, 0, 74), 'madeira' if i % 2 else 'casco_claro', raiz, 0.8, rot=(0, r((i % 3) - 1), r((i % 4) - 1.5)))
    for x in (-140, -46, 48, 140):
        for y in (-40, 40):
            tubo('e%d_%d' % (x, y), 7, 8, 84, (x, y, 42), 'madeira_escura', raiz, lados=9)
    tubo('b', 14, 14, 30, (110, -10, 92), 'ferrugem', raiz, lados=14)


@peca('muro_branco', 560, 420, 280, 330, 0)
def muro_branco(raiz):
    """Um lance da muralha da Arca: pedra clara, friso de ouro e uma torrinha de cada lado."""
    caixa('muro', (460, 60, 190), (0, 0, 95), 'marmore', raiz, 3, dobra=0.5)
    caixa('friso', (464, 66, 9), (0, 0, 150), 'ouro', raiz, 1)
    for i in range(9):
        caixa('am%d' % i, (30, 60, 24), (-204 + i * 51, 0, 202), 'marmore', raiz, 2)
    for i in range(5):
        caixa('pil%d' % i, (18, 12, 140), (-184 + i * 92, -34, 70), 'marmore_sombra', raiz, 2)
    for s in (-1, 1):
        tubo('tor%d' % s, 44, 40, 236, (s * 226, -4, 118), 'marmore', raiz, lados=20)
        anel('at%d' % s, 42, 4, (s * 226, -4, 196), 'ouro', raiz)
        bola('cup%d' % s, 38, (s * 226, -4, 236), 'tinta_azul', raiz, esc=(1, 1, 0.8))


@peca('portao_arca', 560, 520, 280, 420, 0)
def portao_arca(raiz):
    """O portão fechado da Arca, alto como três casas."""
    caixa('corpo', (380, 80, 300), (0, 0, 150), 'marmore', raiz, 4, dobra=0.5)
    caixa('vao', (170, 6, 216), (0, -40, 108), 'portao', raiz, 2)
    for s in (-1, 1):
        caixa('fl%d' % s, (80, 6, 208), (s * 42, -45, 104), 'tinta_azul', raiz, 1)
        for z in (40, 104, 168):
            caixa('b%d_%d' % (s, z), (82, 4, 9), (s * 42, -49, z), 'ouro', raiz, 0.8)
        anel('argola%d' % s, 9, 2.4, (s * 14, -52, 96), 'ouro', raiz, rot=(r(90), 0, 0))
        tubo('tor%d' % s, 56, 50, 340, (s * 205, -6, 170), 'marmore', raiz, lados=22)
        anel('at%d' % s, 53, 5, (s * 205, -6, 280), 'ouro', raiz)
        bola('cup%d' % s, 48, (s * 205, -6, 340), 'tinta_azul', raiz, esc=(1, 1, 0.9))
    caixa('friso', (384, 88, 12), (0, 0, 250), 'ouro', raiz, 1)
    bola('sol', 26, (0, -44, 276), 'ouro', raiz, esc=(1, 0.3, 1))


# ---------- Forte da Ferrugem ----------
@peca('muro_forte', 560, 360, 280, 280, 0)
def muro_forte(raiz):
    """Muralha de vagão e chapa, com estacas."""
    rnd = random.Random(2)
    for i in range(11):
        caixa('c%d' % i, (45, 8, rnd.uniform(150, 184)), (-215 + i * 43, rnd.uniform(-5, 5), 84), rnd.choice(('chapa', 'ferrugem', 'chapa', 'escoria', 'metal')), raiz, 1, rot=(0, r(rnd.uniform(-2, 2)), 0), dobra=1)
    for z in (50, 128):
        caixa('tr%d' % z, (480, 8, 12), (0, -10, z), 'ferro_escuro', raiz, 1)
    for i in range(7):
        tubo('es%d' % i, 7, 1, 110, (-200 + i * 66, -40, 44), 'madeira_escura', raiz, rot=(r(38), 0, 0), lados=7)
    caixa('torre', (90, 70, 214), (0, 26, 107), 'chapa', raiz, 2, dobra=1)
    caixa('teto', (112, 92, 8), (0, 26, 222), 'ferrugem', raiz, 1, rot=(r(8), 0, 0))


@peca('portao_forte', 520, 460, 260, 370, 0)
def portao_forte(raiz):
    for s in (-1, 1):
        caixa('tor%d' % s, (100, 90, 260), (s * 170, 0, 130), 'chapa', raiz, 3, dobra=1)
        caixa('tt%d' % s, (122, 110, 9), (s * 170, 0, 268), 'ferrugem', raiz, 1, rot=(r(7), 0, 0))
        caixa('band%d' % s, (44, 2, 100), (s * 170, -48, 168), 'tinta_vermelha', raiz, 0.6, dobra=0.6)
        caixa('fl%d' % s, (116, 10, 176), (s * 59, -10, 88), 'ferro_escuro', raiz, 1)
        for z in (34, 88, 142):
            caixa('b%d_%d' % (s, z), (118, 6, 12), (s * 59, -17, z), 'ferrugem_clara', raiz, 0.8)
    caixa('verga', (260, 60, 34), (0, 0, 196), 'chapa', raiz, 2, dobra=1)
    anel('eng', 34, 9, (0, -34, 232), 'ferrugem', raiz, rot=(r(82), 0, 0))


# ---------- O Verde ----------
@peca('arvore', 380, 440, 190, 392, 22)
def arvore(raiz):
    _galhos(raiz, 18, 205, 'casca', 7)
    folhagem('copa', raiz, [(0, 14, 292, 74, 0.72), (-84, 0, 246, 54, 0.7), (82, -4, 238, 56, 0.7), (-34, -40, 238, 50, 0.66), (40, -44, 250, 48, 0.66), (0, -30, 300, 46, 0.6), (-108, -14, 206, 30, 0.7), (112, -10, 198, 32, 0.7)], 330, 15, 4)
    for i in range(5):
        a = i * 1.26 + 0.4
        curvo('raiz%d' % i, raiz, [(math.cos(a) * k * 15, math.sin(a) * k * 11, 22 - k * 7) for k in range(1, 4)], [8, 5, 1.6], ('casca_escura', 'casca'), 7)


@peca('arvore2', 300, 360, 150, 318, 18)
def arvore2(raiz):   # torta, com cipó pendurado
    curvo('tronco', raiz, [(-22, 0, 0), (-16, 0, 40), (0, 0, 84), (6, 0, 130), (-4, 0, 172)], [15, 12, 10, 8, 6], ('casca_escura', 'casca'))
    curvo('g1', raiz, [(4, 0, 110), (34, -6, 138), (62, -8, 176)], [6, 5, 3], ('casca_escura', 'casca'), 7)
    curvo('g2', raiz, [(2, 0, 96), (-34, 2, 130), (-58, 0, 168)], [6, 4, 3], ('casca_escura', 'casca'), 7)
    folhagem('copa', raiz, [(-6, 8, 226, 56, 0.62), (62, -4, 196, 44, 0.62), (-62, 0, 190, 42, 0.62), (16, -34, 196, 38, 0.6)], 330, 13, 9, ('mata', 'mata', 'mata_escura', 'mata_funda'))
    rnd = random.Random(6)
    for i in range(9):
        x, z, c = -88 + i * 22, rnd.uniform(158, 178), rnd.uniform(26, 66)
        curvo('cipo%d' % i, raiz, [(x, -28, z), (x + 2, -30, z - c * 0.5), (x - 1, -29, z - c)], [1.5, 1.3, 1], ('mata_escura', 'mata_clara'), 5)


def _tufo(raiz, n, sem, h0, h1, esp, mats):
    rnd = random.Random(sem)
    for i in range(n):
        a, inc, c = rnd.uniform(0, 6.28), rnd.uniform(4, 40), rnd.uniform(h0, h1)
        d = rnd.uniform(0, esp)
        caixa('h%d' % i, (5, 1.6, c), (math.cos(a) * d + math.cos(a) * math.sin(r(inc)) * c / 2, math.sin(a) * d * 0.6 + math.sin(a) * math.sin(r(inc)) * c / 2, math.cos(r(inc)) * c / 2),
              mats[i % len(mats)], raiz, 0.5, rot=(0, r(inc), a))


@peca('capim_alto', 170, 140, 85, 112, 0)
def capim_alto(raiz):
    _tufo(raiz, 46, 3, 36, 78, 42, ('mata', 'mata_clara', 'mata_escura'))


@peca('moita', 170, 130, 85, 98, 0)
def moita(raiz):
    folhagem('m', raiz, [(-34, 0, 20, 24, 0.85), (0, 6, 30, 30, 0.85), (34, 0, 20, 25, 0.85), (12, -16, 14, 20, 0.8), (-16, -16, 14, 20, 0.8)], 420, 11, 5)
    rnd = random.Random(5)
    for i in range(8):
        bola('fl%d' % i, 3.2, (rnd.uniform(-44, 44), -30 + rnd.uniform(-6, 6), rnd.uniform(14, 44)), 'flor', raiz)


@peca('coluna_hera', 170, 300, 85, 262, 26)
def coluna_hera(raiz):
    caixa('base', (56, 56, 18), (0, 0, 9), 'ruina_escura', raiz, 2)
    tubo('fuste', 20, 18, 180, (0, 0, 108), 'ruina_m', raiz, lados=14)
    caixa('cap', (46, 46, 14), (3, 0, 202), 'ruina', raiz, 2, rot=(0, r(5), r(12)))
    rnd = random.Random(8)
    copas = []
    for i in range(30):
        t = i / 30; a = 3.5 + 0.9 + math.sin(t * 9) * 1.2
        copas.append((math.cos(a) * 19, math.sin(a) * 19, 20 + t * 168, rnd.uniform(7, 11), 0.8))
    folhagem('hera', raiz, copas, 260, 8, 3)


@peca('predio_engolido', 480, 520, 240, 420, 0)
def predio_engolido(raiz):
    """Prédio da cidade velha com a mata subindo por cima."""
    L, P, H = 260, 150, 270
    caixa('corpo', (L, P, H), (0, 0, H / 2), 'ruina_m', raiz, 4, dobra=2)
    caixa('quebra', (120, P * 0.8, 70), (-70, 6, H + 30), 'ruina', raiz, 4, rot=(0, r(4), 0), dobra=3)
    for i in range(4):
        for k in range(3):
            caixa('j%d_%d' % (i, k), (34, 2, 44), (-94 + i * 62, -P / 2 - 1, 62 + k * 80), 'porta_escura', raiz, 0.5)
    rnd = random.Random(4)
    copas = [(rnd.uniform(-112, 122), rnd.uniform(-50, 40), H + 10, rnd.uniform(30, 44), 0.62) for _ in range(9)]   # a mata em cima
    for x0, comp in ((-122, 250), (-96, 120), (-30, 90), (34, 150), (72, 60), (104, 236), (126, 180)):   # e o que escorre pela parede
        for k in range(int(comp / 17)):
            copas.append((x0 + math.sin(k * 0.8 + x0) * 9, -P / 2 - 2, H - 4 - k * 17, max(9, 22 - k * 1.0), 0.8))
    copas += [(-128 + i * 28, -P / 2 - 8, 8, rnd.uniform(14, 22), 0.7) for i in range(10)]
    folhagem('mata', raiz, copas, 250, 12, 7)


# ---------- Mar de Dunas ----------
@peca('costela', 560, 420, 280, 320, 0)
def costela(raiz):
    """O Osso do Mundo: a caixa de um bicho que não existe mais, de barriga para cima, com as costelas mais altas que uma casa."""
    for i, (y, W, H, q) in enumerate(((120, 176, 250, (1, 1)), (40, 204, 270, (1, 0.62)), (-40, 200, 246, (0.8, 1)), (-116, 168, 200, (1, 0.45)))):
        for s, corta in zip((-1, 1), q):
            n = 13
            pts, rs = [], []
            for k in range(n):
                a = r(-8 + 86 * k / (n - 1) * corta)
                pts.append((s * W * math.cos(a) ** 0.72, y + math.sin(a) * 22, H * math.sin(a) - 6)); rs.append(17 * (1 - 0.72 * (k / (n - 1)) * corta ** 0.4) + 1)
            curvo('c%d%d' % (i, s), raiz, pts, rs, ('osso',), 10)
            C.monte_areia(raiz, s * W, y, 34, 22, 9)
    for i in range(9):   # a espinha, meio enterrada
        y = 150 - i * 36
        rocha('v%d' % i, 17, (math.sin(i) * 4, y, 6), 'osso', raiz, (1.3, 0.8, 0.9), 4, i)
        curvo('p%d' % i, raiz, [(-30, y, 6), (0, y, 16), (30, y, 6)], [3, 7, 3], ('osso',), 7)


@peca('carroca', 300, 210, 150, 158, 0)
def carroca(raiz):
    """Carroça da caravana perdida, tombada, com a areia por cima."""
    caixa('leito', (150, 70, 8), (0, 0, 44), 'madeira', raiz, 1, rot=(r(32), 0, r(8)), dobra=1)
    for s in (-1, 1):
        caixa('g%d' % s, (150, 5, 26), (0, s * 32, 54 + s * 18), 'madeira_escura', raiz, 1, rot=(r(32), 0, r(8)))
    for i, (x, y, z, rx) in enumerate(((-52, -48, 26, 70), (56, -40, 27, 76), (96, -60, 5, 0))):
        anel('r%d' % i, 26, 4, (x, y, z), 'madeira_escura', raiz, rot=(r(rx), 0, 0))
        for k in range(4):
            tubo('rr%d_%d' % (i, k), 2, 2, 50, (x, y, z), 'madeira', raiz, rot=((r(rx) if rx else r(90)), r(k * 45), 0) if rx else (r(90), 0, r(k * 45)), lados=6)
    caixa('lona', (110, 60, 3), (-30, 30, 40), 'pano', raiz, 1, rot=(r(-24), 0, r(-10)), dobra=1.4)
    C.monte_areia(raiz, 20, 26, 110, 40, 16)


# ---------- peças únicas: cada lugar com a sua ----------
@peca('farol', 760, 400, 380, 290, 0)
def farol(raiz):
    """O Farol Tombado: o toco ainda de pé, a torre listrada caída em dois pedaços e a lanterna de vidro quebrada na ponta."""
    rnd = random.Random(12)
    C.monte_areia(raiz, 40, 0, 330, 74, 14)
    # o toco, com a quebra irregular e os degraus aparecendo
    N, v, f, m = 26, [], [], []
    alt = [96 + 30 * math.sin(i * 1.9) + rnd.uniform(-16, 16) for i in range(N)]
    for i in range(N):
        a = i / N * 6.283
        for q, z in ((58, 0), (52, 50), (47, alt[i]), (36, alt[i] - 3), (34, 26)):
            v.append((-262 + math.cos(a) * q, 10 + math.sin(a) * q * 0.96, z))
    for i in range(N):
        k = (i + 1) % N
        for j, mt in enumerate(('marmore', 'telha', 'ruina', 'carvao')):
            f.append((i * 5 + j, k * 5 + j, k * 5 + j + 1, i * 5 + j + 1)); m.append(mt)
    malha('toco', raiz, v, f, m)
    for i in range(5):
        caixa('deg%d' % i, (30, 14, 6), (-262 + math.cos(i * 0.6 + 1) * 24, 10 + math.sin(i * 0.6 + 1) * 24, 34 + i * 13), 'ruina_escura', raiz, 0.6, rot=(0, 0, i * 0.6 + 1))
    tubo('porta', 15, 15, 5, (-262, -47, 30), 'porta_escura', raiz, rot=(r(90), 0, 0), lados=16)
    # os dois pedaços da torre, listrados, meio enterrados
    for q, (x0, y0, comp, r0, r1, giro) in enumerate(((-92, -6, 168, 45, 40, -5), (104, 14, 178, 39, 32, 7))):
        e = fs.vazio('torre%d' % q, (x0, y0, 26), raiz, (0, r(90 + 2 * (1 - 2 * q)), r(giro)))
        n = 5
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            tubo('faixa%d_%d' % (q, i), r0 + (r1 - r0) * t0, r0 + (r1 - r0) * t1, comp / n, (0, 0, -comp / 2 + comp * (t0 + t1) / 2), ('marmore', 'telha')[i % 2], e, lados=24)
        tubo('oco%d' % q, r0 * 0.8, r0 * 0.8, 3, (0, 0, -comp / 2 - 1), 'carvao', e, lados=20)
        for i in range(9):
            a = i / 9 * 6.283
            rocha('q%d_%d' % (q, i), rnd.uniform(7, 12), (math.cos(a) * r0 * 0.9, math.sin(a) * r0 * 0.9, -comp / 2 + rnd.uniform(-6, 5)), 'ruina', e, (1, 1, 1.2), 3, i)
        for i in (0.3, 0.72):
            caixa('jan%d_%d' % (q, int(i * 10)), (6, 14, 20), (-r0 * 0.62, -r0 * 0.66, -comp / 2 + comp * i), 'porta_escura', e, 1, rot=(0, 0, r(45)))
    # a lanterna: varanda, vidro quebrado, a lente e a cúpula
    e = fs.vazio('lanterna', (214, 32, 30), raiz, (0, r(96), r(12)))
    anel('varanda', 44, 5, (0, 0, 0), 'ferrugem', e); tubo('piso', 44, 44, 6, (0, 0, 0), 'escoria', e, lados=24)
    for i in range(10):
        a = i / 10 * 6.283
        tubo('grade%d' % i, 1.8, 1.8, 18, (math.cos(a) * 43, math.sin(a) * 43, -10), 'ferrugem', e, lados=5)
        tubo('caix%d' % i, 2.4, 2.4, 46, (math.cos(a) * 28, math.sin(a) * 28, 26), 'metal', e, lados=5)
        if i not in (2, 5, 6):
            caixa('vid%d' % i, (2, 15, 40), (math.cos(a + 0.31) * 26.5, math.sin(a + 0.31) * 26.5, 26), 'vidro_raio' if i % 2 else 'vidro_raio2', e, 0.4, rot=(0, 0, a + 0.31))
    bola('lente', 15, (0, 0, 26), 'ouro', e, esc=(1, 1, 1.2))
    bola('cupula', 32, (0, 0, 50), 'telha', e, esc=(1, 1, 0.7)); tubo('ponta', 3, 1, 26, (0, 0, 82), 'metal', e, lados=6)
    for i in range(22):
        rocha('ent%d' % i, rnd.uniform(4, 13), (rnd.uniform(-210, 270), rnd.uniform(-66, -40), 2), ('ruina', 'marmore', 'telha', 'ruina_escura')[i % 4], raiz, (1.2, 1, 0.7), 3, i)
    for i in range(7):
        caixa('caco%d' % i, (rnd.uniform(7, 15), rnd.uniform(5, 9), 1.5), (rnd.uniform(210, 300), rnd.uniform(-62, -20), 2), 'vidro_raio2', raiz, 0.3, rot=(0, r(rnd.uniform(-12, 12)), rnd.random() * 3))


@peca('boca_mina', 520, 460, 260, 350, 0)
def boca_mina(raiz):
    """A Mina Funda: o poço de tábua descendo no sal, o cavalete com a roda e o vagonete parado no trilho."""
    rnd = random.Random(3)
    bola('sal0', 1, (0, 6, -3), 'marmore', raiz, esc=(178, 96, 15)); bola('sal1', 1, (118, 40, 2), 'marmore_sombra', raiz, esc=(74, 44, 46)); bola('sal2', 1, (-136, 44, 0), 'marmore', raiz, esc=(66, 40, 38))
    caixa('buraco', (124, 72, 3), (0, 0, 15), 'carvao', raiz, 0.5)
    for y, z in ((-40, 17), (40, 17)):
        caixa('b%d' % y, (150, 12, 14), (0, y, z), 'madeira_escura', raiz, 1.2)
    for x in (-68, 68):
        caixa('l%d' % x, (12, 84, 14), (x, 0, 17), 'madeira', raiz, 1.2)
    for k in range(3):
        caixa('desce%d' % k, (108 - k * 6, 5, 6), (0, 30 - k * 7, 17 - k * 2), ('madeira', 'madeira_escura')[k % 2], raiz, 0.6)
    for x in (-60, 60):   # o cavalete
        for y, i in ((-36, 9), (36, -9)):
            tubo('per%d%d' % (x, y), 7, 6, 214, (x * 0.83, y * 0.55, 116), 'madeira', raiz, rot=(r(-i), r(-6 if x > 0 else 6), 0), lados=8)
        tubo('tra%d' % x, 4, 4, 58, (x * 0.88, 0, 84), 'madeira_escura', raiz, rot=(r(90), 0, 0), lados=7)
    for z, w in ((84, 112), (152, 96)):
        for y in (-22 + (z - 84) * 0.12, 22 - (z - 84) * 0.12):
            tubo('tv%d%d' % (z, y), 4.4, 4.4, w, (0, y, z), 'madeira_escura', raiz, rot=(0, r(90), 0), lados=7)
    tubo('eixo', 6, 6, 118, (0, 0, 220), 'madeira_escura', raiz, rot=(0, r(90), 0), lados=9)
    anel('roda', 34, 5, (0, -8, 222), 'ferrugem', raiz, rot=(r(90), 0, 0))
    for k in range(4):
        tubo('ra%d' % k, 2.4, 2.4, 64, (0, -8, 222), 'escoria', raiz, rot=(0, r(k * 45), 0), lados=6)
    tubo('corda', 2, 2, 176, (33, -8, 134), 'galho', raiz, lados=5)
    tubo('balde', 13, 16, 24, (33, -8, 42), 'ferrugem', raiz, lados=14); anel('alca', 13, 1.6, (33, -8, 54), 'escoria', raiz, rot=(r(90), 0, 0))
    for s in (-9, 9):   # o trilho, com o vagonete cheio de sal rosa
        tubo('tr%d' % s, 2.4, 2.4, 150, (-150, -58 + s * 1.2, 5), 'metal', raiz, rot=(0, r(90), r(4)), lados=6)
    for k in range(7):
        caixa('dor%d' % k, (8, 38, 4), (-218 + k * 23, -61 + k * 1.4, 2), 'madeira_escura', raiz, 0.6, rot=(0, 0, r(4)))
    caixa('vag', (58, 34, 26), (-166, -59, 28), 'chapa', raiz, 2); caixa('vag2', (62, 38, 5), (-166, -59, 42), 'ferrugem', raiz, 1)
    for x in (-184, -148):
        tubo('rv%d' % x, 8, 8, 5, (x, -78, 11), 'escoria', raiz, rot=(r(90), 0, 0), lados=14)
    for k in range(9):
        rocha('sr%d' % k, rnd.uniform(6, 10), (-186 + k * 5, -59 + rnd.uniform(-9, 9), 46), ('coral_rosa', 'flor')[k % 3 == 0], raiz, (1, 1, 0.8), 3, k)
    for k in range(16):
        rocha('ps%d' % k, rnd.uniform(4, 11), (rnd.uniform(-130, 190), rnd.uniform(-84, -56), 4), ('marmore', 'marmore_sombra', 'coral_rosa')[k % 3], raiz, (1.2, 1, 0.8), 3, k)


@peca('almirante', 940, 620, 470, 470, 0)
def almirante(raiz):
    """O Almirante: navio de guerra inteiro, de lado na lama seca, com a ponte torta, a chaminé e o rombo no costado."""
    rnd = random.Random(9)
    C.monte_areia(raiz, -10, 0, 420, 100, 18)
    e = fs.vazio('casco', (0, 14, 26), raiz, (r(13), r(-3.5), r(-3)))
    NX, NZ, L = 60, 10, 372
    def ponto(i, k, lado):
        u = i / NX * 2 - 1; t = k / NZ
        proa = max(0.0, u); larg = 78 * max(0.0, 1 - abs(u) ** (2.6 if u > 0 else 5)) ** 0.7
        larg *= 0.42 + 0.58 * t ** 0.55
        z = t * (104 + 30 * proa ** 2.2 + 8 * max(0, -u) ** 2)
        return (u * L + 34 * proa ** 3 * t, lado * larg, z)
    for lado in (-1, 1):
        v, f, m = [], [], []
        for i in range(NX + 1):
            v += [ponto(i, k, lado) for k in range(NZ + 1)]
        for i in range(NX):
            for k in range(NZ):
                if lado < 0 and ((i - 21) / 4.6) ** 2 + ((k - 3.6) / 2.7) ** 2 < 1 + 0.35 * math.sin(i * 2.1 + k):
                    continue   # o rombo
                a = i * (NZ + 1) + k; f.append((a, a + NZ + 1, a + NZ + 2, a + 1) if lado < 0 else (a, a + 1, a + NZ + 2, a + NZ + 1))
                p = (i // 6 * 7 + k // 3 * 5) % 9
                m.append('escoria' if k == NZ - 1 else 'telha' if k < 3 and p % 2 else 'ferrugem' if k < 3 or p == 4 else 'chapa' if p in (1, 6) else 'vento_escuro')
        malha('costado%d' % lado, e, v, f, m)
    for i in range(16, 28, 2):   # as cavernas do casco, aparecendo no rombo
        tubo('cav%d' % i, 4, 4, 92, ((i / NX * 2 - 1) * L, -40, 46), 'ferrugem', e, rot=(r(-16), 0, 0), lados=6)
    caixa('porao', (170, 60, 90), (-112, 6, 44), 'carvao', e, 1)
    v = []; f = []; m = []
    for i in range(NX + 1):
        x, y, z = ponto(i, NZ, 1); v += [(x, -abs(y) * 0.97, z - 5), (x, abs(y) * 0.97, z - 5)]
    for i in range(NX):
        a = i * 2; f.append((a, a + 2, a + 3, a + 1)); m.append(('madeira', 'madeira_escura', 'casco_claro')[(i * 5) % 3])
    malha('conves', e, v, f, m)
    for x in range(-330, 300, 34):
        i = (x / L + 1) / 2 * NX; q = ponto(i, NZ, -1); tubo('gr%d' % x, 1.8, 1.8, 20, (q[0], q[1] + 3, q[2] + 8), 'metal', e, lados=5)
    # a ponte, a chaminé, o canhão e o mastro
    caixa('p1', (150, 92, 44), (-50, 6, 122), 'chapa', e, 2, dobra=1.5); caixa('p2', (96, 74, 38), (-28, 6, 162), 'marmore_sombra', e, 2, dobra=1); caixa('p2t', (108, 84, 6), (-28, 6, 184), 'ferrugem', e, 1)
    for k in range(5):
        caixa('vj%d' % k, (12, 2, 13), (-66 + k * 19, -32, 166), 'porta_escura', e, 0.4)
    for k in range(5):
        tubo('vg%d' % k, 6.5, 6.5, 3, (-108 + k * 28, -41, 124), 'porta_escura', e, rot=(r(90), 0, 0), lados=12); anel('vga%d' % k, 7, 1.5, (-108 + k * 28, -41.5, 124), 'metal', e, rot=(r(90), 0, 0))
    tubo('cham', 25, 22, 112, (-150, 8, 158), 'ferrugem', e, rot=(0, r(-13), 0), lados=20); anel('chf', 24, 4, (-161, 8, 206), 'escoria', e, rot=(0, r(-13), 0)); tubo('chb', 24, 24, 20, (-153, 8, 172), 'ouro', e, rot=(0, r(-13), 0), lados=20)
    tubo('torreta', 34, 28, 28, (118, 4, 122), 'escoria', e, lados=18)
    for s in (-8, 8):
        tubo('cano%d' % s, 5, 4, 112, (174, 4 + s, 118), 'metal', e, rot=(0, r(98), 0), lados=10)
    tubo('mastro', 5, 3, 150, (22, 6, 226), 'madeira_escura', e, rot=(0, r(12), 0), lados=8); tubo('verga', 3, 3, 74, (32, 4, 262), 'madeira_escura', e, rot=(0, r(80), 0), lados=6)
    d = fs.vazio('helice', (-392, -34, 34), raiz, (r(6), r(80), 0))
    tubo('cubo', 9, 9, 20, (0, 0, 0), 'ouro', d, lados=12)
    for k in range(4):
        caixa('pa%d' % k, (44, 20, 4), (math.cos(k * 1.571 + 0.4) * 26, math.sin(k * 1.571 + 0.4) * 26, 0), 'ouro', d, 3, rot=(r(24), 0, k * 1.571 + 0.4))
    curvo('corrente', raiz, [(344, -44, 118), (352, -66, 70), (340, -84, 24), (316, -100, 4)], [3.4, 3.4, 3.4, 3.4], ('escoria', 'metal'), 6)
    for i in range(20):
        rocha('l%d' % i, rnd.uniform(5, 14), (rnd.uniform(-330, 340), rnd.uniform(-108, -78), 1), ('ferrugem', 'vento', 'escoria')[i % 3], raiz, (1.4, 1, 0.5), 3, i)
    for x, w in ((-250, 90), (30, 130), (240, 84)):
        C.monte_areia(raiz, x, -72, w, 26, 26)


@peca('ferro_velho2', 380, 360, 190, 296, 0)
def ferro_velho2(raiz):
    """Carcaças amassadas, empilhadas umas nas outras, com um pneu por cima."""
    rnd = random.Random(21)
    for i, (x, y, z, w, c, g, i2) in enumerate(((-52, 10, 26, 148, 'chapa', 6, 2), (70, 4, 24, 124, 'telha', -9, -3), (4, 12, 74, 152, 'vento_escuro', -4, 4), (-14, 10, 121, 134, 'ferrugem', 10, -5), (10, 8, 164, 112, 'chapa', -12, 7))):
        e = fs.vazio('carro%d' % i, (x, y, z), raiz, (0, r(i2), r(g)))
        caixa('corpo', (w, 64, 25), (0, 0, -7), c, e, 5, dobra=3); caixa('cab', (w * 0.5, 56, 19), (-w * 0.05, 0, 12), c, e, 5, dobra=3)
        caixa('vid', (w * 0.4, 3, 10), (-w * 0.05, -28, 12), 'porta_escura', e, 1); caixa('fr', (4, 50, 9), (w / 2, 0, -4), 'metal', e, 1)
        for s in (-1, 1):
            tubo('rd%d' % s, 12, 12, 7, (s * w * 0.31, -32, -16), 'carvao', e, rot=(r(90), 0, 0), lados=16); tubo('ca%d' % s, 5, 5, 9, (s * w * 0.31, -33, -16), 'metal', e, rot=(r(90), 0, 0), lados=10)
        caixa('fer', (w * 0.24, 2, 12), (w * 0.24, -32.5, -5), 'ferrugem', e, 0.5)
    anel('pneu', 18, 7.5, (34, 0, 190), 'carvao', raiz, rot=(r(14), r(8), 0)); anel('pneu2', 18, 7.5, (-128, -36, 9), 'carvao', raiz, rot=(r(4), 0, 0)); anel('pneu3', 18, 7.5, (-124, -34, 23), 'carvao', raiz, rot=(r(-6), r(7), 0))
    for i in range(12):
        caixa('ch%d' % i, (rnd.uniform(18, 46), 3, rnd.uniform(10, 24)), (rnd.uniform(-120, 140), rnd.uniform(-58, -40), rnd.uniform(3, 12)), ('ferrugem', 'metal', 'escoria', 'chapa')[i % 4], raiz, 0.6, rot=(r(rnd.uniform(-80, 80)), r(rnd.uniform(-20, 20)), rnd.random() * 3))


def main():   # várias ao mesmo tempo: cada processo relê a lista antes de gravar
    pedidas = [a for a in sys.argv[1:] if not a.startswith('-')] or [n for n in C.PECAS if n not in VELHAS]
    arq = os.path.join(C.ARTE, 'cenario.json')
    for nome in pedidas:
        p = C.de_uma(nome)
        info = json.load(open(arq))
        info['pecas'][nome] = p
        with open(arq, 'w') as f:
            json.dump(info, f, indent=1)


if __name__ == '__main__':
    main()
