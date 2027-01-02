"""Rahal: as construções no dobro da resolução e com mais detalhe (estilo de docs/design/2026-12-23-amostra-casa.png).

    LINHAS=4 python3 fazer_nitido.py --amostras=11                # todas
    LINHAS=4 python3 fazer_nitido.py casa_chapa --amostras=11     # só uma
    python3 fazer_nitido.py --folha                               # só a folha do antes e depois, sem desenhar

Saída: arte/nitido/<peça>.png e arte/nitido/cenario.json. NÃO troca nada do que o jogo usa.
O quadro e o pé são exatamente o dobro dos da peça antiga, e porta, parede e chão ficam no mesmo lugar: no jogo, a imagem nova
entra no lugar da antiga já dobrada (`DOBRA` em mundo.js) sem mudar colisão nem porta.
"""
import json
import math
import os
import random
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
import fazer_cenario2 as D  # noqa: E402
import bpy  # noqa: E402
import fcntl  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Euler  # noqa: E402
from PIL import Image  # noqa: E402

C, fs, r = D.C, D.fs, D.r
SAIDA = os.path.join(AQUI, 'arte', 'nitido')
DENS = 2
# sete tons no lugar de cinco, como nas pessoas
fs.TONS = ((0.40, 1.22, 0.075), (0.56, 1.16, 0.055), (0.76, 1.08, 0.028), (1, 1, 0), (1.12, 0.92, -0.018), (1.24, 0.82, -0.034), (1.40, 0.66, -0.05))
fs.LIMIARES = (0.30, 0.48, 0.72, 1.02, 1.24, 1.52)
fs.COR.update({
    'tijolo': '#a06a44', 'tijolo_e': '#7e5034', 'pimenta': '#a83a28', 'palha_t': '#b89a5c', 'roupa_b': '#d8cdb4', 'roupa_z': '#5a7488',
    'couro': '#7a4e30', 'luz_l': '#ffd070', 'verde_v': '#6e8058', 'verde_e': '#4c5e44', 'ocre': '#c08a38', 'cal_suja': '#d2c6aa',
    'zinco': '#8a9294', 'zinco_e': '#68706f', 'tinta_am': '#b8963e', 'painel': '#2c3a56', 'flor_c': '#d88aa0', 'flor_e': '#a2446a', 'azul_c': '#5c94b4',
})
fs.MANCHAS.update({
    'reboco_m': (0.045, [(0.0, 'barro'), (0.33, 'reboco'), (0.72, 'cal_suja')]),
    'cal_m': (0.05, [(0.0, 'reboco'), (0.27, 'cal_suja'), (0.36, 'reboco_branco')]),
    'cupula_m': (0.045, [(0.0, 'barro_escuro'), (0.34, 'barro'), (0.68, 'reboco')]),
    'ch_lata': (0.06, [(0.0, 'ferrugem'), (0.33, 'ferrugem_clara'), (0.39, 'lata'), (0.64, 'lata_clara')]),
    'ch_fer': (0.06, [(0.0, 'tijolo_e'), (0.36, 'ferrugem'), (0.6, 'ferrugem_clara')]),
    'ch_zinco': (0.06, [(0.0, 'ferrugem'), (0.32, 'zinco_e'), (0.5, 'zinco')]),
    'ch_am': (0.06, [(0.0, 'ferrugem'), (0.36, 'ferrugem_clara'), (0.43, 'tinta_am')]),
})
fs.refaz_paleta()

PECAS, RAIZ, CONTA = {}, [None], [0]


def peca(nome, esc=1.0):
    """Pega o quadro e o pé da peça antiga, para a nova cair no mesmo lugar. esc: a peça antiga foi desenhada pequena e aumentada."""
    def deco(f0):
        def f():
            f0(); RAIZ[0].scale = (esc, esc, esc)
        q = json.load(open(os.path.join(AQUI, 'arte', 'cenario.json')))['pecas'][nome]
        PECAS[nome] = (f, (*q['tam'], *q['pe']), q['raio'])
        return f0
    return deco


FORA = []   # peças já montadas, tiradas da cena: com muitas dentro, o Blender fica cada vez mais lento para pôr outra


def solta(tudo=False):
    """Tira da cena as peças prontas (ou devolve todas, na hora de desenhar)."""
    c = bpy.context.scene.collection.objects
    if tudo:
        for o in FORA:
            c.link(o)
        FORA.clear()
        return
    for o in [o for o in c if o.type == 'MESH']:
        c.unlink(o); FORA.append(o)


def _n():
    CONTA[0] += 1
    if CONTA[0] % 50 == 0:
        solta()
    return 'p%d' % CONTA[0]


# ---------- peças de montar ----------
def cx(tam, loc, m, raio=1.0, rot=(0, 0, 0), dobra=0.0): return D.caixa(_n(), tam, loc, m, RAIZ[0], raio, rot, dobra)
def tb(rb, rt, comp, loc, m, rot=(0, 0, 0), lados=12): return D.tubo(_n(), rb, rt, comp, loc, m, RAIZ[0], rot, lados)
def bl(raio, loc, m, esc=(1, 1, 1), seg=12): return D.bola(_n(), raio, loc, m, RAIZ[0], esc=esc, seg=seg)
def an(raio, g, loc, m, rot=(0, 0, 0), esc=(1, 1, 1)): return D.anel(_n(), raio, g, loc, m, RAIZ[0], rot, esc)
def cv(pts, raios, m, lados=7): return D.curvo(_n(), RAIZ[0], pts, raios, (m,), lados)


def malha(v, f, m, loc=(0, 0, 0), rot=(0, 0, 0), liso=True):
    o = D.malha(_n(), RAIZ[0], v, f, m if isinstance(m, list) else [m] * len(f), loc, rot)
    for p in o.data.polygons:
        p.use_smooth = liso
    return o


def ondulada(w, h, loc, m, sem, rot=(0, 0, 0), passo=5.6, amp=1.3, falha=0.0):
    """Folha de chapa ondulada de pé, virada para a frente (centro em loc). A ferrugem escorre e cada folha tem a sua."""
    rnd = random.Random(sem)
    n = max(8, int(w / passo * 8))
    d = (rnd.uniform(-900, 900), rnd.uniform(-900, 900))   # cada folha pega um pedaço diferente da mancha
    corte = [rnd.uniform(0, falha) for _ in range(6)]
    v = []
    for z in (0, 1):
        for i in range(n + 1):
            x = -w / 2 + w * i / n
            zz = -h / 2 + (corte[int(i / (n + 1) * 6)] if z == 0 else h)
            v.append((x + d[0], math.cos(i / n * w / passo * 2 * math.pi) * -amp, (zz + d[1]) / 2.6))
    f = [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)]
    o = malha(v, f, m)
    e = D.Vector((-d[0], 0, -d[1])); e.rotate(Euler(rot))
    o.scale = (1, 1, 2.6); o.rotation_euler = rot; o.location = D.Vector(loc) + e
    return o


def pano(x0, x1, y0, y1, z, cede, mats, larg=7, cai=0.0):
    """Toldo ou lona frouxa: grade que cede no meio, em listras."""
    nx, ny = max(6, int((x1 - x0) / 3.5)), 14
    v = [(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny,
          z - cede * math.sin(i / nx * math.pi) * math.sin(j / ny * math.pi) - cai * (1 - j / ny) + math.sin(i * 1.1) * 0.35) for j in range(ny + 1) for i in range(nx + 1)]
    f, m = [], []
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i
            f.append((a, a + 1, a + nx + 2, a + nx + 1)); m.append(mats[int((i * (x1 - x0) / nx) / larg) % len(mats)])
    return malha(v, f, m)


def arco(w, h, esp, loc, m, passos=14, flecha=1.0):
    """Placa com o alto redondo, de pé: a base no chão de loc."""
    p = [(-w / 2, 0), (w / 2, 0)] + [(math.cos(a) * w / 2, h - w / 2 * flecha + math.sin(a) * w / 2 * flecha) for a in [math.pi * i / passos for i in range(passos + 1)]]
    n = len(p)
    v = [(x, -esp / 2, z) for x, z in p] + [(x, esp / 2, z) for x, z in p]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    return malha(v, f, m, loc, liso=False)


# ---------- detalhes que se repetem de casa em casa (sempre com sorteio próprio) ----------
def tijolos(x, z, linhas, cols, F, rnd, zmin=14, lim=(-999, 999)):
    """Um pedaço de reboco que caiu e deixou os tijolos de barro à mostra."""
    for j in range(linhas):
        k = cols - abs(j - linhas // 2) - rnd.choice((0, 0, 1))
        for i in range(max(1, k)):
            px, pz = x + (i - k / 2) * 10.6 + (j % 2) * 5, z + (j - linhas / 2) * 5.8
            if pz > zmin and lim[0] + 7 < px < lim[1] - 7:   # nada passa da quina da parede
                cx((9.4, 2, 4.7), (px, F - 0.7, pz), 'tijolo' if rnd.random() < 0.66 else 'tijolo_e', 0.7)


def racha(x, z, F, rnd, m='tijolo_e', n=5):
    p = [(x, F - 0.6, z)]
    for _ in range(n):
        p.append((p[-1][0] + rnd.uniform(-6, 6), F - 0.6, p[-1][2] - rnd.uniform(5, 9)))
    cv(p, [1.1 - i * 0.8 / n for i in range(n + 1)], m, 5)


def vigas(xs, F, z, rnd):
    for x in xs:
        q = rnd.uniform(11, 19)
        tb(3.5, 3.1, q, (x, F - q / 2 + 2, z + rnd.uniform(-1, 1)), 'madeira_escura', (r(90), 0, 0), 10)
        tb(2.3, 2.3, 0.8, (x, F - q + 1.8, z), 'madeira', (r(90), 0, 0), 10)


def pote(x, y, h, q, m='jarro', faixa='toldo2', z=0):
    tb(q * 0.62, q, h * 0.5, (x, y, z + h * 0.25), m, lados=18); tb(q, q * 0.55, h * 0.4, (x, y, z + h * 0.7), m, lados=18)
    an(q * 0.6, 1.2, (x, y, z + h * 0.92), m)
    if faixa:
        an(q * 0.98, 0.7, (x, y, z + h * 0.5), faixa)


def vaso(x, y, z, q, rnd, planta='folha', m='jarro'):
    """Vaso com planta: folha comprida, babosa ou flor."""
    tb(q * 0.72, q, q * 1.5, (x, y, z + q * 0.75), m, lados=14); an(q, q * 0.14, (x, y, z + q * 1.5), m)
    topo = z + q * 1.5
    n = 13 if planta != 'babosa' else 11
    for k in range(n):
        a, d = k / n * 6.283 + rnd.uniform(-0.2, 0.2), rnd.uniform(0.6, 1.25) * q
        alto = q * rnd.uniform(1.1, 2.1)
        if planta == 'babosa':
            cv([(x, y, topo - 1), (x + math.cos(a) * d * 0.5, y + math.sin(a) * d * 0.5, topo + alto * 0.6), (x + math.cos(a) * d, y + math.sin(a) * d, topo + alto)], [q * 0.2, q * 0.17, 0.2], 'cacto' if k % 3 else 'cacto_claro', 5)
        else:
            cv([(x, y, topo - 1), (x + math.cos(a) * d * 0.6, y + math.sin(a) * d * 0.6, topo + alto), (x + math.cos(a) * d * 1.3, y + math.sin(a) * d * 1.3, topo + alto * 0.55)], [q * 0.13, q * 0.2, 0.2], 'folha_palmeira' if k % 3 else 'folha_escura', 5)
            if planta == 'flor' and k % 2:
                bl(q * 0.2, (x + math.cos(a) * d * 0.7, y + math.sin(a) * d * 0.7 - 1, topo + alto * 1.12), 'flor' if k % 4 == 1 else 'flor_c', seg=8)


def lampiao(x, F, z):
    cv([(x, F, z + 12), (x, F - 10, z + 14), (x, F - 13, z + 8)], [1.2, 1.2, 1], 'ferro_escuro', 6)
    tb(4, 4, 9, (x, F - 13, z), 'luz_l', lados=10); tb(5.4, 2, 4, (x, F - 13, z + 6), 'ferro_escuro', lados=10); tb(5, 5, 2.4, (x, F - 13, z - 5.5), 'ferro_escuro', lados=10)
    for a in range(4):
        tb(0.5, 0.5, 9, (x + math.cos(a * 1.57 + 0.78) * 4.2, F - 13 + math.sin(a * 1.57 + 0.78) * 4.2, z), 'ferro_escuro', lados=5)


def capim(faixas, F, n, rnd):
    for i in range(n):
        a, b = rnd.choice(faixas)
        x, y = rnd.uniform(a, b), F - rnd.uniform(4, 9)
        cv([(x, y, 0), (x + rnd.uniform(-2, 2), y, 5), (x + rnd.uniform(-5, 5), y - 1, rnd.uniform(7, 13))], [1, 0.8, 0.2], 'palha_t' if i % 3 else 'folha_escura', 4)


def pedras_do_pe(x0, x1, F, rnd, pula=()):
    """Uma fiada de pedra no pé da parede."""
    x = x0
    while x < x1:
        w = min(rnd.uniform(9, 17), max(5, x1 - x))
        if not any(a < x + w / 2 < b for a, b in pula):
            cx((w - 1.2, 6, rnd.uniform(9, 14)), (x + w / 2, F - 1, 5), rnd.choice(('pedra', 'pedra', 'pedra_escura')), 2, dobra=1)
        x += w


def folha_ripa(x, y, z, w, h, gira, m, m2):
    """Folha de janela de ripas, já aberta."""
    c, s = math.cos(r(gira)), math.sin(r(gira))
    for q in (-1, 1):
        cx((2.4, 2.4, h), (x + q * (w / 2 - 1) * c, y + q * (w / 2 - 1) * s, z), m2, 0.5, (0, 0, r(gira)))
        cx((w, 2.2, 2.4), (x, y, z + q * (h / 2 - 1)), m2, 0.5, (0, 0, r(gira)))
    n = int(h / 4.6)
    for i in range(n):
        cx((w - 3, 1.5, 3.6), (x, y, z - h / 2 + 3 + (i + 0.5) * (h - 6) / n), m, 0.5, (r(-24), 0, r(gira)))


def roupa(x, y, z, w, h, m, k):
    cx((w, 1.2, h), (x, y, z - h / 2), m, 0.5, (r(4 * (k % 3 - 1)), r(3 * (k % 2)), 0), 1.6)
    for s in (-1, 1):
        cx((1.4, 2.6, 4), (x + s * (w / 2 - 2), y, z), 'madeira', 0.3)


# ---------- as construções ----------
@peca('casa_sobrado')
def casa_sobrado():
    """Sobrado de adobe: escada maciça por fora, varanda de madeira sobre a porta, terraço com varal, sombra de pano no alto."""
    rnd = random.Random(11)
    L, P, H = 230, 150, 108
    F = -P / 2
    cx((L, P, H), (0, 0, H / 2), 'barro_m', 3, dobra=1.4)
    pedras_do_pe(-L / 2, L / 2, F, rnd, pula=((12, 68),))
    for a in ((-104, 36, 5, 4), (4, 94, 4, 3), (96, 42, 7, 4), (76, 95, 3, 3), (-46, 38, 3, 3)):
        tijolos(*a, F, rnd, lim=(-L / 2, L / 2))
    for x, z in ((-92, 100), (-44, 60), (84, 82)):
        racha(x, z, F, rnd)
    vigas([-100, -76, -52], F, H - 9, rnd)
    # laje, piso do terraço e mureta à esquerda
    cx((L + 8, P + 8, 7), (0, 0, H + 3), 'barro_escuro', 2, dobra=0.8)
    cx((68, 9, 15), (-85, F + 1, H + 12), 'barro_m', 2.4, dobra=1.2)
    cx((L + 8, 9, 15), (0, -F - 1, H + 12), 'barro_m', 2.4, dobra=1.2)
    cx((9, 102, 15), (-L / 2, -21, H + 12), 'barro_m', 2.4, dobra=1.2)
    cx((9, P, 15), (L / 2, 0, H + 12), 'barro_m', 2.4, dobra=1.2)
    # escada maciça, com um vaso subindo junto
    n = 11
    for k in range(n):
        h = (k + 1) * (H + 5) / n
        cx((31, 12.6, h), (-L / 2 - 17, F + 9 + k * 11.4, h / 2), 'barro_m', 1.4, dobra=0.8)
        cx((32.5, 12.8, 2.6), (-L / 2 - 17, F + 8.4 + k * 11.4, h), 'pedra' if k % 3 else 'pedra_escura', 1, dobra=0.7)
    for k, planta in ((1, 'babosa'), (5, 'flor'), (8, 'folha')):
        vaso(-L / 2 - 26, F + 7.5 + k * 11.4, (k + 1) * (H + 5) / n + 1.2, 4.8, rnd, planta)
    # porta de baixo: batente, verga, cortina de contas
    px = 40
    cx((40, 3, 80), (px, F - 0.4, 40), 'porta_escura', 0.4)
    for s in (-1, 1):
        cx((6, 7, 84), (px + s * 23, F - 2, 42), 'madeira_escura', 1)
    cx((64, 9, 8), (px, F - 3, 86), 'madeira', 1.4, dobra=0.6)
    for i in range(10):
        cores = (('ocre', 'toldo'), ('toldo2', 'verde_v'))[i % 2]
        for k in range(5 + (i * 7) % 4):
            bl(1.5, (px - 18 + i * 4, F - 3.4, 80 - k * 3.5), cores[k % 2], seg=6)
    cx((58, 20, 6), (px, F - 11, 3), 'pedra', 2, dobra=1); cx((46, 14, 4), (px - 2, F - 25, 2), 'pedra_escura', 2, dobra=1)
    # janelas de baixo com folhas verdes de ripa: uma com grade e flores, a outra com pano
    for x, tipo in ((-70, 0), (-20, 1)):
        cx((26, 2, 28), (x, F - 0.6, 66), 'porta_escura', 0.4)
        cx((36, 6, 5), (x, F - 2.5, 83), 'madeira_escura', 1); cx((35, 9, 4), (x, F - 4, 50), 'madeira', 1)
        for s in (-1, 1):
            folha_ripa(x + s * 18.5, F - 4, 66, 11, 30, -22 * s, 'verde_v', 'verde_e')
        if tipo:
            for i in range(3):
                tb(0.8, 0.8, 28, (x - 8 + i * 8, F - 2.4, 66), 'ferro_escuro', lados=6)
            for i in range(3):
                vaso(x - 10 + i * 10, F - 6, 52, 3.8, rnd, 'flor' if i != 1 else 'folha')
        else:
            cv([(x - 11, F - 2, 79), (x - 8, F - 3, 66), (x - 11, F - 3, 53)], [3, 4.5, 2.5], 'pano', 8); cv([(x + 11, F - 2, 79), (x + 9, F - 3, 66), (x + 11, F - 3, 53)], [3, 3.6, 2], 'pano', 8)
    # andar de cima
    L2, P2, H2, X2, Z2 = 150, 100, 86, 30, H + 6
    F2 = 20 - P2 / 2
    cx((L2, P2, H2), (X2, 20, Z2 + H2 / 2), 'reboco_m', 3, dobra=1.2)
    for a in ((X2 - 62, Z2 + 22, 5, 3), (X2 + 58, Z2 + 60, 6, 3), (X2 - 22, Z2 + 76, 3, 3)):
        tijolos(*a, F2, rnd, zmin=Z2 + 4, lim=(X2 - L2 / 2, X2 + L2 / 2))
    racha(X2 + 6, Z2 + 78, F2, rnd); racha(X2 - 58, Z2 + 74, F2, rnd)
    dx = 52
    cx((30, 3, 58), (dx, F2 - 0.4, Z2 + 29), 'porta_escura', 0.4)
    for i in range(4):
        cx((7, 2.4, 56), (dx - 11 + i * 7.3, F2 - 2.4, Z2 + 28), 'verde_v' if i % 2 else 'verde_e', 0.7)
    for z in (14, 44):
        cx((28, 2, 4), (dx, F2 - 4, Z2 + z), 'verde_e', 0.6)
    an(2.2, 0.6, (dx + 9, F2 - 4.6, Z2 + 30), 'ferro_escuro', (r(80), 0, 0))
    cx((42, 7, 6), (dx, F2 - 2.4, Z2 + 62), 'madeira', 1.2, dobra=0.5)
    wx = -8
    cx((26, 2, 26), (wx, F2 - 0.6, Z2 + 46), 'porta_escura', 0.4); cx((36, 6, 5), (wx, F2 - 2.5, Z2 + 62), 'madeira_escura', 1); cx((35, 8, 4), (wx, F2 - 4, Z2 + 31), 'madeira', 1)
    for s in (-1, 1):
        folha_ripa(wx + s * 18.5, F2 - 4, Z2 + 46, 11, 28, -22 * s, 'verde_v', 'verde_e')
    cx((1.8, 2, 26), (wx, F2 - 2, Z2 + 46), 'madeira_escura', 0.4)
    lampiao(24, F2, Z2 + 44)
    vigas([X2 - 62 + i * 25 for i in range(6)], F2, Z2 + H2 - 7, rnd)
    # varanda de tábua, apoiada em mãos-francesas por cima da porta
    x0, x1, yv = X2 - 82, X2 + 84, F - 16
    m = int((x1 - x0) / 8.4)
    for i in range(m):
        cx((7.8, F2 - yv + rnd.uniform(-1, 2.5), 3.4), (x0 + 4.2 + i * 8.4, (F2 + yv) / 2, H + 9), rnd.choice(('madeira', 'galho', 'madeira', 'madeira_escura')), 0.6)
    cx((x1 - x0 + 2, 4, 6), ((x0 + x1) / 2, yv + 2, H + 5), 'madeira_escura', 0.8)
    for x in (x0 + 8, X2 - 32, 82, x1 - 6):
        cx((5, 5, 32), (x, F - 8, H - 9), 'madeira', 0.7, (r(33), 0, 0)); cx((5, 20, 5), (x, F - 7, H + 4), 'madeira_escura', 0.7)
    for i in range(20):
        x = x0 + 3 + i * (x1 - x0 - 6) / 19
        if i == 13:
            continue   # falta um
        tb(1.2, 1.2, 9, (x, yv + 3, H + 15), 'madeira_escura', lados=7); bl(2, (x, yv + 3, H + 21), 'madeira', seg=8); tb(1.2, 1, 9, (x, yv + 3, H + 27), 'madeira_escura', lados=7)
    cx((x1 - x0 + 4, 4.4, 3.4), ((x0 + x1) / 2, yv + 3, H + 32.5), 'madeira', 0.8, dobra=0.5)
    for x in (x0, x1):
        cx((5, 5, 28), (x, yv + 3, H + 21), 'madeira_escura', 0.8); bl(3.2, (x, yv + 3, H + 37), 'madeira', seg=10)
        cx((3, F2 - yv, 3), (x, (F2 + yv) / 2, H + 32), 'madeira', 0.7)
    # tapete batido no corrimão, com franja
    for k, (h, mm) in enumerate(((4, 'toldo'), (3, 'toldo2'), (5, 'pano_roxo'), (3, 'ocre'), (5, 'toldo'), (3, 'toldo2'), (4, 'pano_roxo'))):
        cx((33, 2, h + 0.3), (-22, yv - 0.6, H + 32 - sum((4, 3, 5, 3, 5, 3, 4)[:k]) - h / 2), mm, 0.4)
    for i in range(9):
        cx((1.6, 1.4, 4), (-37 + i * 3.8, yv - 0.6, H + 3), 'toldo2', 0.3)
    vaso(92, yv + 12, H + 11, 6, rnd, 'flor'); vaso(106, yv + 12, H + 11, 4.6, rnd, 'folha')
    # terraço: varal, esteira com pimenta, jarro
    tb(1.8, 1.6, 54, (-109, 34, H + 32), 'galho', lados=8)
    cv([(-109 + i * 64 / 6, 34 - i * 6, H + 57 - math.sin(i / 6 * math.pi) * 5) for i in range(7)], [0.8] * 7, 'corda', 5)
    for i, (x, w, h, mm) in enumerate(((-97, 14, 25, 'roupa_z'), (-78, 18, 19, 'roupa_b'), (-60, 12, 27, 'ocre'))):
        roupa(x, 34 - (x + 109) / 64 * 36, H + 53, w, h, mm, i)
    cx((38, 30, 1.6), (-84, -34, H + 7.6), 'palha_t', 0.6, (0, 0, r(-7)), 0.6)
    for i in range(24):
        bl(2.1, (-84 + rnd.uniform(-15, 15), -34 + rnd.uniform(-11, 11), H + 9.5), 'pimenta' if i % 4 else 'tamara', (1.3, 0.8, 0.7), 8)
    pote(-61, 2, 17, 7.5, z=H + 6)
    # teto de cima: mureta, pano de sombra listrado nas varas, almofadas, antena
    zt = Z2 + H2
    cx((L2 + 8, P2 + 8, 7), (X2, 20, zt + 3), 'barro_escuro', 2, dobra=0.8)
    for a, b, x, y in ((L2 + 10, 8, X2, F2 - 1), (L2 + 10, 8, X2, 20 + P2 / 2 + 1), (8, P2 + 10, X2 - L2 / 2 - 1, 20), (8, P2 + 10, X2 + L2 / 2 + 1, 20)):
        cx((a, b, 12), (x, y, zt + 11), 'reboco_m', 2.2, dobra=1.1)
    a, b = X2 - 58, X2 + 14
    for x in (a, b):
        for y in (-14, 54):
            tb(1.7, 1.4, 40, (x, y, zt + 26), 'galho', lados=8)
    pano(a - 3, b + 3, -18, 58, zt + 46, 7, ['ocre', 'toldo2'], 8.7, 4)
    for i in range(9):
        cx((7, 1.3, 5.5), (a + 1 + i * 8.7, -18, zt + 39.5), 'ocre' if i % 2 == 0 else 'toldo2', 0.5)
    for x, y, mm in ((X2 + 40, 10, 'pano_roxo'), (X2 + 53, 2, 'toldo')):
        cx((14, 14, 6), (x, y, zt + 9), mm, 2.6, (0, 0, r(x)), 0.8)
    pote(X2 + 60, 44, 17, 7, z=zt + 6)
    tb(1, 0.8, 58, (X2 + 40, 62, zt + 32), 'metal', lados=6)
    for i, w in enumerate((26, 20, 14)):
        tb(0.7, 0.7, w, (X2 + 40, 62, zt + 58 - i * 6), 'metal', (0, r(90), 0), 5)
    # na rua: banco, cabaças, barrica, sacos, vassoura, lampião
    cx((58, 11, 3.6), (-46, F - 13, 17), 'madeira', 0.8, dobra=0.4)
    for x in (-70, -22):
        cx((4, 9, 16), (x, F - 13, 8), 'madeira_escura', 0.7)
    pote(-64, F - 13, 11, 5, z=19); bl(4.6, (-52, F - 13, 23), 'ocre', seg=14); bl(2.6, (-52, F - 13, 28.6), 'ocre', seg=10)
    tb(9, 9, 24, (92, F - 14, 12), 'madeira', lados=18); tb(9.9, 9.9, 9, (92, F - 14, 12), 'madeira', lados=18)
    for z in (4, 12, 20):
        an(9.8 if z == 12 else 9.3, 0.8, (92, F - 14, z), 'ferro_escuro')
    tb(8, 8, 1, (92, F - 14, 24.2), 'madeira_escura', lados=18)
    bl(9, (107, F - 20, 7), 'pano', (1, 0.8, 1), 16); tb(2.6, 4.6, 5, (107, F - 20, 16), 'pano'); an(2.8, 0.8, (107, F - 20, 14), 'corda')
    cv([(77, F - 13, 4), (74, F - 3, 58)], [1.1, 1], 'madeira', 6); tb(4.6, 1.8, 12, (77.5, F - 14, 6), 'palha_t', lados=9)
    lampiao(76, F, 62)
    capim(((-114, -80), (-14, 8), (72, 114)), F, 30, rnd)


@peca('casa_chapa')
def casa_chapa():
    """Barraco de chapa: folhas onduladas de verdade, cada uma de um lugar, telhado preso com pneu e pedra, calha que enche o tambor."""
    rnd = random.Random(23)
    L, P, H = 210, 140, 112
    F = -P / 2
    cx((L - 2, P - 6, H), (0, 3, H / 2), 'ch_fer', 1)
    # parede de folhas: cor, altura e lugar diferentes
    mats = ('ch_lata', 'ch_fer', 'ch_zinco', 'ch_lata', 'ch_am', 'ch_fer', 'ch_lata')
    x = -L / 2
    for k, (w, m) in enumerate(zip((31, 34, 27, 30, 29, 33, 26), mats)):
        h = H - rnd.uniform(-1, 3)
        ondulada(w + 2.5, h, (x + w / 2, F - 1.5 - (k % 2) * 1.6, h / 2 + 1), m, 40 + k, falha=5)
        for z in (12, 60, 102):   # os pregos
            for q in (-0.36, 0.36):
                bl(0.9, (x + w / 2 + q * w, F - 4.2 - (k % 2), z), 'ferro_escuro', seg=6)
        x += w
    for sx in (-1, 1):
        cx((6, 6, H + 4), (sx * (L / 2 + 0.5), F - 2, H / 2 + 1), 'madeira_escura', 1, dobra=0.5)
    cx((104, 4, 6), (-52, F - 4.4, 5), 'madeira', 0.9, dobra=0.6); cx((38, 4, 6), (84, F - 4.4, 5), 'madeira', 0.9, dobra=0.6)
    # remendos: lata aberta, placa de carro, tábua
    for x, z, w, h, g, m in ((-88, 40, 22, 17, 6, 'lata_clara'), (-8, 88, 20, 14, -5, 'zinco'), (92, 34, 17, 22, 4, 'tinta_am')):
        cx((w, 1.4, h), (x, F - 5.6, z), m, 0.4, (0, r(g), 0))
        for a in (-1, 1):
            for b in (-1, 1):
                bl(0.9, (x + a * (w / 2 - 2), F - 6.6, z + b * (h / 2 - 2)), 'ferro_escuro', seg=6)
    cx((21, 1.4, 9), (-14, F - 6, 34), 'toldo2', 0.8, (0, r(-8), 0))
    for i in range(5):
        cx((2.4, 1, 4.6), (-21.5 + i * 3.7, F - 7, 35 - i * 0.55 + 0.5), 'ferro_escuro', 0.2, (0, r(-8), 0))
    # porta: o vão, o batente e a folha de lata meio aberta com travessas e número pintado
    px = 40
    cx((38, 3, 80), (px, F - 4.6, 40), 'porta_escura', 0.3)
    for s in (-1, 1):
        cx((5, 6, 84), (px + s * 21, F - 6, 42), 'madeira_escura', 0.8, dobra=0.4)
    cx((54, 7, 7), (px, F - 6.4, 86), 'madeira', 1, dobra=0.6)
    g, c, s = -38, math.cos(r(-38)), math.sin(r(-38))
    cx((30, 2, 74), (58, F - 14, 37), 'ch_lata', 0.6, (0, 0, r(g)))
    def na(u, v, d=1.8): return (58 + u * c + d * s, F - 14 + u * s - d * c, v)
    for v in (9, 37, 66):
        cx((29, 1.6, 4), na(0, v), 'lata_clara', 0.5, (0, 0, r(g)))
        for u in (-12, -4, 4, 12):
            bl(0.9, na(u, v, 3), 'ferro_escuro', seg=6)
    cx((3, 1, 15), na(-3, 52), 'toldo2', 0.3, (0, 0, r(g))); cx((3, 1, 15), na(4, 52), 'toldo2', 0.3, (0, 0, r(g)))
    an(2.4, 0.7, na(-11, 30, 3), 'ferro_escuro', (r(90), 0, 0))
    cx((40, 14, 3), (px - 2, F - 14, 1.6), 'madeira', 0.7, (0, 0, r(2)), 0.5)
    # janela tirada de um ônibus, com cantos redondos, cortina e uma aba de chapa em cima
    wx = -50
    cx((44, 4, 32), (wx, F - 4.6, 68), 'zinco', 5); cx((36, 3, 24), (wx, F - 6, 68), 'vidro', 4)
    cx((2, 3.4, 24), (wx, F - 6.4, 68), 'zinco_e', 0.4)
    cx((12, 1, 22), (wx - 10, F - 7.6, 68), 'toldo', 1.6, dobra=1); cx((2.4, 1, 15), (wx + 9, F - 7.7, 69), 'vidro_raio2', 0.4, (0, r(24), 0)); cx((1.6, 1, 11), (wx + 13.4, F - 7.7, 68), 'vidro_raio2', 0.4, (0, r(24), 0))
    for i in range(8):
        bl(1, (wx - 18 + i * 5.2, F - 7, 82.3), 'ferro_escuro', seg=6); bl(1, (wx - 18 + i * 5.2, F - 7, 53.7), 'ferro_escuro', seg=6)
    ondulada(54, 22, (wx, F - 13, 93), 'ch_am', 77, (r(-62), 0, 0), 5.4, 1.2)
    for q in (-1, 1):
        tb(0.9, 0.9, 24, (wx + q * 24, F - 12, 85), 'ferro_escuro', (r(50), 0, 0), 6)
    # telhado: duas fiadas de folhas, a de trás por cima da da frente
    T, xc = r(9), 0
    def zr(y): return H + 15 + (y + 4) * math.tan(T)
    for fila, (yc, sobe) in enumerate(((-47, 0), (38, 2.4))):
        x = -L / 2 - 12
        for k in range(8):
            w = 29.2
            m = (('ch_fer', 'ch_fer', 'ch_zinco', 'ch_fer', 'ch_fer', 'ch_lata', 'ch_fer', 'ch_fer'), ('ch_fer', 'ch_lata', 'ch_fer', 'ch_fer', 'ch_am', 'ch_fer', 'ch_fer', 'ch_zinco'))[fila][k]
            ondulada(w + 2, 92, (x + w / 2, yc + rnd.uniform(-2.5, 2.5), zr(yc) + sobe + (k % 2) * 0.9), m, 100 + fila * 20 + k, (r(-90) + T, r(rnd.uniform(-0.8, 0.8)), 0), 5.8, 1.5)
            for q in (-0.3, 0.3):
                for y in (yc - 38, yc + 36):
                    bl(1.1, (x + w / 2 + q * w, y, zr(y) + sobe + 2.4), 'ferro_escuro', seg=6)
            x += w
    cx((L + 18, 4, 5), (0, -86, zr(-86) - 5), 'madeira_escura', 0.8, dobra=0.5)
    for k in range(7):
        cx((5, 18, 5), (-L / 2 + 6 + k * 33, -82, zr(-82) - 4), 'madeira', 0.7)
    # em cima: pneus, pedras, lona azul amarrada, placa de sol, chaminé, antena de prato
    for x, y, q in ((-84, 34, 11), (20, 52, 10), (98, -52, 10)):
        an(q, 4.2, (x, y, zr(y) + 6), 'borracha', (T, 0, 0)); an(q - 1, 1, (x, y, zr(y) + 10), 'ferro_escuro', (T, 0, 0))
    for i, (x, y) in enumerate(((-104, -58), (56, -66), (104, 40), (-30, 62))):
        D.rocha(_n(), 6 + i % 2 * 2, (x, y, zr(y) + 5), 'pedra' if i % 2 else 'pedra_escura', RAIZ[0], (1.3, 1, 0.8), 3, i)
    o = pano(-22, 32, -34, 30, 0, -2, ['pano_azul'], 99); o.rotation_euler = (T, 0, r(6)); o.location = (0, 0, zr(0) + 4.5)
    cx((15, 12, 0.8), (18, -14, zr(-14) + 6.4), 'toldo', 0.3, (T, 0, r(14)))
    for x, y, ex, ey in ((-22, -34, -13, -15), (32, -34, 13, -14), (32, 30, 13, 13), (-22, 30, -13, 12)):   # as cordas saem dos cantos da lona
        cr, sr = math.cos(r(6)), math.sin(r(6))
        a, b = x * cr - y * sr, x * sr + y * cr
        cv([(a - ex * 0.15, b - ey * 0.15, zr(b) + 6), (a + ex, b + ey, zr(b + ey) + 4)], [0.8, 0.8], 'corda', 5); bl(1.6, (a + ex, b + ey, zr(b + ey) + 4), 'ferro_escuro', seg=8)
    cx((48, 34, 2.4), (76, 14, zr(14) + 13), 'zinco', 0.6, (r(24), 0, r(-4)))
    for i in range(4):
        for j in range(3):
            y = -10.6 + j * 10.6
            cx((10.4, 9.4, 1), (76 + (-17.2 + i * 11.5), 14 + y * math.cos(r(24)) - (-17.2 + i * 11.5) * 0.07, zr(14) + 14.6 + y * math.sin(r(24))), 'painel', 0.3, (r(24), 0, r(-4)))
    for x in (58, 94):
        tb(1, 1, 20, (x, 26, zr(26) + 9), 'ferro_escuro', lados=6)
    tb(6, 5.6, 42, (-66, 4, zr(4) + 20), 'metal', lados=14); an(8, 1.6, (-66, 4, zr(4) + 3), 'ferro_escuro')
    for z in (14, 30):
        an(6, 0.9, (-66, 4, zr(4) + z), 'ferrugem')
    tb(9.5, 1.5, 7, (-66, 4, zr(4) + 49), 'ferrugem', lados=14)
    for a in (0.6, 2.6, 4.4):
        cv([(-66, 4, zr(4) + 32), (-66 + math.cos(a) * 28, 4 + math.sin(a) * 28, zr(4 + math.sin(a) * 28) + 2)], [0.5, 0.5], 'ferro_escuro', 4)
    # calha, cano e tambor que junta o orvalho
    cv([(-L / 2 - 12, -91, zr(-91) - 3), (0, -91, zr(-91) - 1.5), (L / 2 + 12, -91, zr(-91))], [2.8, 2.8, 2.8], 'zinco', 8)
    cv([(-101, -91, zr(-91) - 4), (-100, -88, 94), (-97, -86, 60), (-95, -87, 40)], [2.4, 2.4, 2.4, 2.4], 'zinco', 8)
    tb(12, 12, 33, (-93, F - 17, 16.5), 'azul_c', lados=20)
    for z in (1, 11.5, 22, 32.5):
        an(12.2, 1, (-93, F - 17, z), 'ferrugem' if z in (1, 32.5) else 'azul_c')
    tb(10.8, 10.8, 1, (-93, F - 17, 33.2), 'vidro', lados=20); cx((7, 1.4, 0.6), (-95, F - 15, 33.8), 'vidro_raio2', 0.2, (0, 0, r(12)))
    # pilha de pneus com babosa plantada, roda encostada, galões, engrenagem, fio com lâmpadas
    for i, (dx, dy) in enumerate(((0, 0), (1.6, -1), (-1, 0.6))):
        an(10.6, 4.4, (-58 + dx, F - 20 + dy, 4.4 + i * 8), 'borracha'); an(13.4, 0.9, (-58 + dx, F - 20 + dy, 4.4 + i * 8), 'carvao')
    tb(8, 8, 2, (-58, F - 20, 24), 'barro_escuro', lados=14)
    for k in range(12):
        a, d = k / 12 * 6.283, rnd.uniform(7, 13)
        cv([(-58, F - 20, 23), (-58 + math.cos(a) * d * 0.55, F - 20 + math.sin(a) * d * 0.55, 34), (-58 + math.cos(a) * d, F - 20 + math.sin(a) * d, 40 + (k % 3) * 4)], [2.4, 1.8, 0.2], 'cacto' if k % 3 else 'cacto_claro', 6)
    an(13, 2.2, (-22, F - 10, 14.5), 'ferrugem', (r(74), 0, 0)); an(3.4, 1.4, (-22, F - 10, 14.5), 'ferrugem_clara', (r(74), 0, 0))
    for k in range(6):
        a = k / 6 * 6.283
        cv([(-22 + math.cos(a) * 3, F - 10 + math.sin(a), 14.5 + math.sin(a) * 3), (-22 + math.cos(a) * 12.4, F - 10 + math.sin(a) * 3.4, 14.5 + math.sin(a) * 12)], [1, 1], 'ferrugem_clara', 5)
    for x, y, m in ((84, -15, 'toldo'), (97, -19, 'verde_v')):
        cx((11.5, 7, 17), (x, F + y, 8.5), m, 1.6); tb(1.6, 1.6, 3, (x + 3.6, F + y, 18.4), 'ferro_escuro', lados=8); cv([(x - 4, F + y, 17), (x - 2.6, F + y, 20.6), (x + 1, F + y, 20.2)], [0.9] * 3, m, 6)
        for q in (-1, 1):
            cx((1.2, 1, 13), (x, F + y - 3.6, 8.5), 'ferro_escuro', 0.2, (0, r(q * 32), 0))
    fio = [(-96 + i * 19.4, -93, zr(-91) - 10 - math.sin((i % 5) / 5 * math.pi) * 7) for i in range(11)]
    cv(fio, [0.6] * len(fio), 'ferro_escuro', 4)
    for i in (1, 3, 4, 6, 8, 9):
        p = fio[i]; tb(1.4, 1.4, 2.4, (p[0], p[1], p[2] - 1.6), 'ferro_escuro', lados=8); bl(2.4, (p[0], p[1] - 0.2, p[2] - 5), 'luz_l', seg=10)
    capim(((-104, -74), (-44, 10), (70, 104)), F, 34, rnd)


@peca('casa_cupula')
def casa_cupula():
    """Casa caiada de cúpula: porta azul em arco com moldura de azulejo, vidros na cúpula para entrar luz, trepadeira e banco de alvenaria."""
    rnd = random.Random(31)
    L, P, H = 170, 160, 96
    F = -P / 2
    cx((L, P, H), (0, 0, H / 2), 'cal_m', 4, dobra=1.1)
    for a in ((-76, 66, 4, 2), (12, 88, 3, 3), (70, 24, 5, 3), (-4, 26, 3, 2)):
        tijolos(*a, F, rnd, zmin=17, lim=(-L / 2, L / 2))
    racha(-62, 92, F, rnd, 'cal_suja'); racha(20, 80, F, rnd, 'tijolo_e', 4); racha(74, 88, F, rnd, 'tijolo_e', 4)
    # barra azul no pé da parede, gasta
    x = -L / 2
    while x < L / 2 - 2:
        w = min(rnd.uniform(9, 19), L / 2 - x)
        if not -56 < x + w / 2 < -4:
            cx((w + 0.6, 3, 15 + rnd.uniform(-2.6, 2)), (x + w / 2, F - 0.6, 7), 'tinta_azul' if rnd.random() < 0.72 else 'azul_c', 0.8, dobra=0.4)
        x += w
    # beirada do teto com cantos em degrau e bicas de madeira
    cx((L - 8, P - 8, 3), (0, 0, H + 0.6), 'cal_suja', 1)
    for a, b, x, y in ((L + 3, 9, 0, F + 3), (L + 3, 9, 0, -F - 3), (9, P + 2, -L / 2 + 3, 0), (9, P + 2, L / 2 - 3, 0)):
        cx((a, b, 11), (x, y, H + 4), 'cal_m', 2.6, dobra=1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx((22, 14, 9), (sx * (L / 2 - 9), sy * (-F - 5), H + 12), 'cal_m', 2.4, dobra=0.8); cx((12, 11, 9), (sx * (L / 2 - 6), sy * (-F - 5), H + 20), 'cal_m', 2.4, dobra=0.8)
    for x in (-72, 6, 58):
        tb(2.6, 3, 17, (x, F - 7, H - 7), 'madeira_escura', (r(82), 0, 0), 10); tb(1.7, 1.7, 0.8, (x, F - 15.4, H - 8.2), 'porta_escura', (r(82), 0, 0), 10)
    # cúpula: tambor, barro manchado, nervuras finas, duas voltas de vidro e o remate de cobre
    R0, kz = 71, 0.74
    tb(75, 74, 9, (0, 0, H + 5), 'reboco_m', lados=48); an(73, 2, (0, 0, H + 10), 'barro_escuro')
    D.bola(_n(), R0, (0, 0, H + 8), 'cupula_m', RAIZ[0], esc=(1, 1, kz), seg=56)
    def cup(a, e, d=0): return (math.cos(a) * math.cos(e) * (R0 + d), math.sin(a) * math.cos(e) * (R0 + d), H + 8 + math.sin(e) * (R0 + d) * kz)
    for k in range(16):
        a = k / 16 * 6.283 + 0.196
        if math.sin(a) > 0.75:
            continue
        cv([cup(a, e, -0.2) for e in [0.06 + i * 0.128 for i in range(12)]], [1.3 - i * 0.05 for i in range(12)], 'barro_escuro', 6)
    for e, n, q in ((0.42, 16, 3.2), (0.80, 16, 2.4)):
        for k in range(n):
            a = k / n * 6.283
            if math.sin(a) < 0.72:
                bl(q + 1.1, cup(a, e, -1.6), 'barro_escuro', seg=12); bl(q, cup(a, e, 0.2), 'vidro_raio' if (k + n) % 3 else 'ocre', seg=12)
    zt = H + 8 + R0 * kz
    tb(9, 6, 5, (0, 0, zt + 1), 'cal_suja', lados=18); bl(5.4, (0, 0, zt + 7), 'ocre', seg=16); tb(1.2, 1, 9, (0, 0, zt + 14), 'ferro_escuro', lados=6); bl(2.6, (0, 0, zt + 19), 'ocre', seg=12)
    # porta: moldura de pedra clara, azulejos, tábuas azuis com cravos, postigo
    px = -30
    arco(56, 93, 4, (px, F - 0.4, 0), 'cal_suja')
    az = [(-23, 6 + i * 7.6) for i in range(8)]
    az = az + [(-x, z) for x, z in az] + [(math.cos(a) * 23, 65 + math.sin(a) * 23) for a in [math.pi * (i + 0.5) / 9 for i in range(9)]]
    for i, (x, z) in enumerate(az):
        g = -math.atan2(z - 65, x) if z > 65 else 0
        cx((6.6, 1.6, 6.6), (px + x, F - 2.8, z), ('tinta_azul', 'reboco_branco', 'azul_c', 'ocre')[(i * 3 + (i > 7)) % 4], 0.5, (0, g, 0))
        bl(1.3, (px + x, F - 3.8, z), 'reboco_branco' if i % 2 == 0 else 'tinta_azul', seg=6)
    arco(38, 84, 4, (px, F - 1.4, 0), 'porta_escura')
    for i in range(5):
        x = -14.4 + i * 7.2
        cx((6.7, 2.6, 61), (px + x, F - 4, 31), 'tinta_azul' if i % 2 else 'azul_c', 0.7)
    arco(34.6, 82, 2, (px, F - 3.6, 0), 'tinta_azul')   # o alto da porta: um sol de ripas claras
    for a in (18, 54, 90, 126, 162):
        c, s = math.cos(r(a)), math.sin(r(a))
        cx((10, 1.6, 2.4), (px + c * 10.4, F - 5.2, 65 + s * 10.4), 'azul_c', 0.4, (0, r(-a), 0))
    bl(4.6, (px, F - 4.6, 65), 'ocre', (1, 0.5, 1), 14); cx((36, 3.4, 3.4), (px, F - 5, 63), 'azul_c', 0.7)
    for z in (13, 54):
        cx((35, 1.8, 5), (px, F - 5.8, z), 'tinta_azul', 0.6)
        for i in range(5):
            bl(1.3, (px - 14.4 + i * 7.2, F - 7, z), 'ocre', seg=8)
    cx((11, 1.6, 12), (px, F - 5.6, 41), 'porta_escura', 0.5)
    for i in (-1, 0, 1):
        tb(0.6, 0.6, 12, (px + i * 3.2, F - 6.8, 41), 'ferro_escuro', lados=5)
    an(3, 0.8, (px + 10, F - 7.4, 31), 'ocre', (r(78), 0, 0))
    tb(29, 27, 5, (px, F - 3, 2.5), 'pedra', lados=30); tb(37, 36, 3, (px, F - 4, 1.5), 'pedra_escura', lados=30)
    # janela redonda: aro de pedra, aro azul, grade em estrela, vidro claro atrás
    wx, wz = 40, 62
    an(17.5, 3.4, (wx, F - 1, wz), 'cal_suja', (r(90), 0, 0)); an(13.4, 2.6, (wx, F - 2.4, wz), 'tinta_azul', (r(90), 0, 0))
    D.bola(_n(), 12, (wx, F - 0.5, wz), 'porta_escura', RAIZ[0], esc=(1, 0.12, 1))
    for k in range(4):
        cx((25, 1.6, 1.5), (wx, F - 3, wz), 'azul_c', 0.3, (0, r(k * 45), 0))
    an(5, 0.9, (wx, F - 3.6, wz), 'azul_c', (r(90), 0, 0))
    # banco de alvenaria com tapete e almofadas
    bx = 36
    cx((62, 17, 15), (bx, F - 8, 7.5), 'cal_m', 2.6, dobra=0.9); cx((62.6, 1.6, 5), (bx, F - 16.4, 6), 'tinta_azul', 0.5)
    for i, (w, m) in enumerate(((5, 'toldo'), (4, 'toldo2'), (8, 'toldo'), (4, 'ocre'), (8, 'pano_roxo'), (4, 'toldo2'), (5, 'toldo'))):
        x = bx - 16 + sum((5, 4, 8, 4, 8, 4, 5)[:i]) + w / 2 - 4
        cx((w + 0.2, 17, 1.4), (x, F - 8.4, 15.6), m, 0.3); cx((w + 0.2, 1.2, 7), (x, F - 17.4, 12), m, 0.3)
    cx((15, 6, 13), (bx - 20, F - 5, 23), 'ocre', 3, (r(-14), r(5), 0), 0.8); cx((14, 6, 12), (bx + 19, F - 5, 22), 'azul_c', 3, (r(-14), r(-7), 0), 0.8)
    # bandejinha com bule
    tb(6, 6.4, 1, (bx + 4, F - 9, 17), 'ocre', lados=18); bl(3.2, (bx + 3, F - 9, 20.4), 'metal', (1, 1, 1.1), 12); tb(1.2, 0.5, 3, (bx + 3, F - 9, 24.6), 'metal', lados=8); cv([(bx + 5.6, F - 9.6, 19.6), (bx + 8.6, F - 10, 22.8)], [0.8, 0.5], 'metal', 6)
    # trepadeira florida subindo pela direita e caindo da beirada
    for q in ((0, 0), (4, 1.4)):
        cv([(76 + q[0], F - 5, 0), (78 - q[0], F - 4, 28), (73 + q[0], F - 4, 56), (76, F - 4, 84), (66, F - 3, H + 8)], [2.4, 2.1, 1.8, 1.5, 1], 'casca', 7)
    copas = [(74, F - 4, 74, 12, 1.1), (80, F - 4, 92, 14, 0.9), (64, F - 3, H + 5, 13, 0.7), (45, F - 2, H + 9, 10, 0.6), (76, F + 8, H + 14, 14, 0.7), (81, F - 5, 52, 8, 1.2), (29, F - 2, H + 9, 7, 0.6)]
    D.folhagem(_n(), RAIZ[0], copas, 420, 4.6, 5)
    for i in range(120):
        x, y, z, q, ac = copas[i % len(copas)]
        a, e = rnd.uniform(3.3, 6.1), rnd.uniform(-0.7, 1.2)
        bl(rnd.uniform(1.2, 2.0), (x + math.cos(a) * math.cos(e) * q * 1.05, y + math.sin(a) * math.cos(e) * q * 1.05, z + math.sin(e) * q * ac * 1.05), rnd.choice(('flor', 'flor_c', 'flor_e')), (1.2, 1, 0.9), 6)
    # vasos, jarro d'água, lampião, pétalas no chão
    tb(9, 11, 19, (78, F - 15, 9.5), 'jarro', lados=18); an(11, 1.4, (78, F - 15, 19), 'jarro'); an(10.4, 0.9, (78, F - 15, 12), 'reboco_branco')
    vaso(-75, F - 13, 0, 9, rnd, 'folha', 'tinta_azul'); vaso(-62, F - 21, 0, 5.6, rnd, 'flor'); pote(-3, F - 12, 21, 7.5, faixa='reboco_branco')
    lampiao(-68, F, 62)
    for i in range(16):
        bl(1, (rnd.uniform(56, 88), F - rnd.uniform(12, 32), 0.6), rnd.choice(('flor', 'flor_c')), (1.4, 1, 0.4), 6)
    capim(((-84, -66), (66, 84)), F, 12, rnd)


# ---------- desenhar, guardar e comparar ----------
def desenha(nome):
    f, q, raio = PECAS[nome]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fs.MATS.clear(); fs.DOBRA = None; C.ROCHA = None; CONTA[0] = 0; FORA.clear(); fs.CAM_D = 400.0
    fs.FW, fs.FH, fs.OX, fs.OY = q
    RAIZ[0] = C.vazio('raiz', (0, 0, 0))
    f(); solta(True); fs.cena()
    fs.FW, fs.FH, fs.OX, fs.OY = [v * DENS for v in q]
    rd = bpy.context.scene.render
    rd.resolution_x, rd.resolution_y = fs.FW * fs.SS, fs.FH * fs.SS
    with tempfile.TemporaryDirectory(prefix='rahal_nitido_') as t:
        for k in ('luz', 'cor', 'prof'):
            fs.render('%s/%s.png' % (t, k), k)
        a = fs.pixelizar(*('%s/%s.png' % (t, k) for k in ('luz', 'cor', 'prof')))
        # a areia amontoada só tem as duas cores que o jogo sabe trocar pela cor do chão de cada região
        tons = fs.PALETA[fs.NOMES.index('areia')]
        for i, cor in ((0, (0x9b, 0x64, 0x4d)), (1, (0x9b, 0x64, 0x4d)), (2, (0xd2, 0xa8, 0x72))):
            a[(a[..., 3] > 0) & (a[..., :3] == np.asarray(tons[i])).all(-1), :3] = cor
        im = Image.fromarray(a)
    os.makedirs(SAIDA, exist_ok=True)
    im.save(os.path.join(SAIDA, nome + '.png'), optimize=True)
    j = os.path.join(SAIDA, 'cenario.json')
    with open(os.path.join(tempfile.gettempdir(), 'rahal_nitido.trava'), 'w') as tr:   # vários programas ao mesmo tempo: um de cada vez na lista
        fcntl.flock(tr, fcntl.LOCK_EX)
        d = json.load(open(j)) if os.path.exists(j) else {'pecas': {}}
        d['pecas'][nome] = {'tam': [q[0] * DENS, q[1] * DENS], 'pe': [q[2] * DENS, q[3] * DENS], 'raio': raio * DENS}
        json.dump(d, open(j, 'w'), indent=1, ensure_ascii=False)
    print('pronta', nome, im.size, flush=True)


def folha(nome):
    """O antes e o depois lado a lado, do tamanho que aparecem no jogo (a antiga com o pixel dobrado), aumentados 1,5 vez."""
    a = Image.open(os.path.join(AQUI, 'arte', nome + '.png')).convert('RGBA')
    n = Image.open(os.path.join(SAIDA, nome + '.png')).convert('RGBA')
    a = a.resize(n.size, 0)
    fo = Image.new('RGBA', (n.width * 2 + 20, n.height), (210, 168, 114, 255))
    fo.alpha_composite(a, (0, 0)); fo.alpha_composite(n, (n.width + 20, 0))
    if fo.width < 1700:
        fo = fo.resize((fo.width * 3 // 2, fo.height * 3 // 2), 0)
    os.makedirs(os.path.join(SAIDA, 'antes_e_depois'), exist_ok=True)
    fo.convert('RGB').quantize(255, dither=0).save(os.path.join(SAIDA, 'antes_e_depois', nome + '.png'), optimize=True)


def main():
    nomes = [a for a in sys.argv[1:] if not a.startswith('--')] or list(PECAS)
    for nome in nomes:
        if '--folha' not in sys.argv:
            desenha(nome)
        folha(nome)


if __name__ == '__main__':
    main()
