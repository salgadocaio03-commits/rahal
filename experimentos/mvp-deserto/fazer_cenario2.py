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
from mathutils import noise  # noqa: E402  (vem junto com o Blender)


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
    'mata': '#4e7a3c', 'mata_escura': '#345a2e', 'mata_clara': '#7aa04c', 'casca': '#6e5a44', 'casca_escura': '#4e3e30',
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
def ninho(raiz):
    """O ninho da Mãe-dos-Cânions: roda de galhos e ossos com três ovos do tamanho de uma pessoa sentada."""
    rnd = random.Random(12)
    for i in range(70):
        a = rnd.uniform(0, 6.283); d = rnd.uniform(118, 150)
        tubo('g%d' % i, 3.4, 2.2, rnd.uniform(60, 104), (math.cos(a) * d, math.sin(a) * d * 0.72, rnd.uniform(4, 28)),
             'osso' if i % 9 == 0 else ('galho', 'casca_escura', 'madeira_escura')[i % 3], raiz, rot=(r(90 + rnd.uniform(-14, 14)), 0, a + rnd.uniform(-0.35, 0.35)), lados=6)
    for i, (x, y) in enumerate(((-42, 6), (36, 24), (14, -34))):
        bola('ovo%d' % i, 26, (x, y, 26), 'coral', raiz, esc=(1, 1, 1.28))
        for k in range(9):
            a = rnd.uniform(3.4, 6.0)
            bola('pt%d_%d' % (i, k), rnd.uniform(2.4, 4.6), (x + math.cos(a) * 25, y + math.sin(a) * 25, 26 + rnd.uniform(-14, 18)), 'rubra_escura', raiz)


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
    L, P = 220, 140
    caixa('fundo', (L, 12, 104), (0, P / 2, 52), 'escoria', raiz, 3, dobra=2)
    for s, h in ((-1, 84), (1, 46)):
        caixa('lado%d' % s, (12, P, h), (s * L / 2, 0, h / 2), 'cinza', raiz, 3, dobra=2)
    caixa('f1', (70, 12, 62), (-76, -P / 2, 31), 'cinza', raiz, 3, dobra=2)
    caixa('f2', (56, 12, 34), (82, -P / 2, 17), 'escoria', raiz, 3, dobra=2)
    for i in range(6):
        tubo('viga%d' % i, 5, 4, 140, (-80 + i * 32, -4, 34 + (i % 3) * 14), 'carvao', raiz, rot=(r(62 + i * 5), 0, r(-14 + i * 7)), lados=7)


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


@peca('maquina_parada', 420, 380, 210, 290, 0)
def maquina_parada(raiz):
    """Máquina de antes da Secagem, meio enterrada: tambor, engrenagem e um braço que parou no ar."""
    tubo('tambor', 74, 74, 190, (0, 20, 62), 'chapa', raiz, rot=(0, r(90), 0), lados=22)
    for x in (-70, 0, 70):
        anel('cinta%d' % x, 75, 5, (x, 20, 62), 'metal', raiz, rot=(0, r(90), 0))
    anel('eng', 52, 10, (-104, -4, 66), 'ferrugem', raiz, rot=(r(86), 0, r(70)))
    caixa('braco', (22, 22, 190), (96, 0, 170), 'ferrugem', raiz, 2, rot=(0, r(28), 0))
    caixa('garra', (70, 26, 18), (142, 0, 262), 'metal', raiz, 2, rot=(0, r(28), 0))
    caixa('cabine', (70, 60, 60), (-30, 10, 160), 'lata', raiz, 3)
    caixa('vidro', (46, 2, 30), (-30, -21, 166), 'vidro', raiz, 0.5)
    C.monte_areia(raiz, 0, -40, 170, 44, 20)


# ---------- Baía Seca ----------
@peca('barco', 380, 260, 190, 180, 0)
def barco(raiz):
    """Barco de pesca deitado de lado na lama."""
    for i in range(13):
        x = -120 + i * 20
        b = 46 * math.sqrt(max(0.02, 1 - (x / 134) ** 2))
        for k in range(5):
            a = r(-70 + k * 32)
            caixa('t%d_%d' % (i, k), (21, 4, b * 0.62), (x, math.cos(a) * b * 0.8, 36 - math.sin(a) * b * 0.8), 'casco' if (i + k) % 3 else 'casco_claro', raiz, 0.8, rot=(-a + r(90), 0, 0))
    tubo('mastro', 5, 3.5, 170, (0, -34, 66), 'madeira', raiz, rot=(r(58), 0, r(12)), lados=8)
    caixa('pano', (70, 2, 54), (10, -92, 40), 'pano', raiz, 0.6, rot=(r(48), 0, r(10)), dobra=1)
    C.monte_areia(raiz, -40, 20, 120, 50, 14)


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
    _galhos(raiz, 19, 210, 'casca', 7, ('mata', 'mata_escura', 'mata', 'mata_clara'))
    bola('copa', 66, (0, 0, 268), 'mata', raiz, esc=(1.3, 1.1, 0.8))
    for i in range(5):
        a = i * 1.26 + 0.4
        tubo('raiz%d' % i, 8, 2, 50, (math.cos(a) * 20, math.sin(a) * 16, 6), 'casca_escura', raiz, rot=(0, r(68), a), lados=7)


@peca('arvore2', 300, 360, 150, 318, 18)
def arvore2(raiz):
    _galhos(raiz, 15, 150, 'casca_escura', 15, ('mata_escura', 'mata', 'mata_clara'))
    bola('copa', 50, (6, 0, 200), 'mata_escura', raiz, esc=(1.2, 1.1, 0.9))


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
    rnd = random.Random(5)
    for i in range(11):
        bola('m%d' % i, rnd.uniform(15, 24), (rnd.uniform(-38, 38), rnd.uniform(-18, 16), rnd.uniform(10, 30)), ('mata', 'mata_escura', 'mata_clara')[i % 3], raiz, esc=(1.1, 1, 0.85))
    for i in range(6):
        bola('fl%d' % i, 3.6, (rnd.uniform(-36, 36), -30, rnd.uniform(18, 40)), 'flor', raiz)


@peca('coluna_hera', 170, 300, 85, 262, 26)
def coluna_hera(raiz):
    caixa('base', (56, 56, 18), (0, 0, 9), 'ruina_escura', raiz, 2)
    tubo('fuste', 20, 18, 180, (0, 0, 108), 'ruina_m', raiz, lados=14)
    caixa('cap', (46, 46, 14), (3, 0, 202), 'ruina', raiz, 2, rot=(0, r(5), r(12)))
    rnd = random.Random(8)
    for i in range(30):
        t = i / 30; a = 3.5 + math.sin(t * 9) * 1.2
        bola('h%d' % i, rnd.uniform(5, 9), (math.cos(a) * 20, math.sin(a) * 20, 20 + t * 168), 'mata' if i % 3 else 'mata_clara', raiz, esc=(1, 1, 0.8))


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
    for i in range(46):
        x = rnd.uniform(-130, 130); z = rnd.uniform(10, 1) if i % 3 == 0 else H - rnd.random() ** 2 * 230
        bola('h%d' % i, rnd.uniform(12, 26), (x, -P / 2 - rnd.uniform(0, 8), z), ('mata', 'mata_escura', 'mata_clara')[i % 3], raiz, esc=(1.2, 0.6, 0.9))
    for i in range(9):
        bola('t%d' % i, rnd.uniform(28, 44), (rnd.uniform(-110, 120), rnd.uniform(-40, 40), H + 14), 'mata' if i % 2 else 'mata_escura', raiz, esc=(1.2, 1, 0.7))


# ---------- Mar de Dunas ----------
@peca('costela', 560, 420, 280, 320, 0)
def costela(raiz):
    """O Osso do Mundo: costelas de um bicho que não existe mais, mais altas que uma casa."""
    for i in range(6):
        x, alt = -200 + i * 80, 250 - abs(i - 2.4) * 34
        for s in (-1, 1):
            for k in range(9):
                a = r(8 + k * 17)
                tubo('c%d_%d_%d' % (i, s, k), 13 - k * 0.9, 12 - k * 0.9, alt * 0.2, (x + k * 2, s * math.cos(a) * -70, math.sin(a) * alt * 0.94), 'osso', raiz, rot=(s * (r(90) - a) * 1.0, 0, 0), lados=9)
    for i in range(13):
        rocha('v%d' % i, 17, (-230 + i * 38, 0, 236 - abs(i - 5.6) * 15), 'osso', raiz, (1.1, 1, 0.9), 4, i)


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
