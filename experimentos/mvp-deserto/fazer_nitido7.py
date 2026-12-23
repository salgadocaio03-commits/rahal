"""Rahal: as peças do Mar de Dunas, nas duas versões, a pequena e a nítida (o jeito de montar está em fazer_nitido5.py).

    LINHAS=4 python3 fazer_nitido7.py lombo_duna --amostras=11      # só uma
Os tamanhos e o pé são os de docs/design/2026-12-23-dunas-e-sal-norte.md: 1 unidade = 1 pixel da versão pequena.
"""
import math
import random

import fazer_nitido5 as P
from mathutils import Vector, noise
from fazer_nitido5 import C, RAIZ, _n, an, bl, cv, cx, fs, grupo, malha, monte, peca, r, rocha, suave, tb  # noqa: F401

# quadro (largura, altura, pé x, pé y) e raio de cada uma
for _nome, _q in {'lombo_duna': (720, 420, 360, 350, 0), 'tenda_povo': (416, 352, 208, 300, 0)}.items():
    C.PECAS[_nome] = (None, *_q, 1)
fs.COR.update({'az': '#40699a', 'az_e': '#2c4c76', 'az_c': '#6a93bd', 'az_f': '#1d3352', 'az_d': '#4a72a2', 'bord': '#e0d4b4', 'bord_e': '#b8a47c', 'pau': '#8a6844', 'pau_e': '#5e442e', 'tapete': '#9c4434', 'tapete_e': '#6e2c28', 'ocre': '#c88a3e',
               'latao_d': '#d0a048', 'chama_d': '#ffc860', 'fundo_d': '#1c1a26', 'chao_d': '#9a6a44',
               'couro_l': '#5a4848', 'couro_le': '#40323a', 'couro_lc': '#7a6460', 'couro_lb': '#a08672', 'fresta': '#1a1218', 'cicat_l': '#94727a', 'crosta': '#c2ac90', 'po': '#c89a62', 'po_c': '#e2b880', 'ferro_d': '#4a4648', 'ferro_dc': '#8a7a6e'})
fs.MANCHAS.update({'lombo_m': (0.016, [(0.0, 'couro_le'), (0.42, 'couro_l'), (0.62, 'couro_lc')]), 'az_m': (0.05, [(0.0, 'az'), (0.70, 'az_d')]), 'pau_m': (0.05, [(0.0, 'pau_e'), (0.4, 'pau')])})
fs.refaz_paleta()


def estala(a, b, t):
    t = max(0.0, min(1.0, (t - a) / (b - a))); return t * t * (3 - 2 * t)


# ---------- o que vive embaixo ----------
W, H, FUNDO = 236.0, 364.0, 122.0      # meia largura, altura e o quanto a barriga avança


def lombo(u, v, sobe=0.0):
    """Um ponto do couro: u anda ao longo do bicho (graus, 0 = o alto), v desce do espinhaço (0) para a frente (90) ou para trás (-90)."""
    a, b = r(u), r(v); torto = 0.06 * math.sin(a * 1.0 + 0.6)
    k = 0.40 + 0.60 * math.cos(b) ** 0.8 if math.cos(b) > 0 else 0.40
    p = Vector(((math.sin(a) + torto * math.cos(a)) * (W + sobe) * k, -math.sin(b) * (FUNDO + sobe), math.cos(a) * math.cos(b) ** 0.92 * (H + sobe) if math.cos(b) > 0 else 0.0))
    return p


FAIXAS = [-104, -84, -63, -44, -27, -9, 10, 30, 49, 67, 86, 106]      # onde começa cada placa atravessada (de larguras diferentes)


def beira(v, q): return 4.2 * math.cos(r(v) * 3.4 + q) + 1.4 * math.sin(r(v) * 11 + q * 2)


@peca('lombo_duna')
def lombo_duna():
    """Só o lombo: placas do tamanho de carroças, uma por cima da outra, com areia escorrendo das frestas. Nem cabeça, nem cauda, nem pata."""
    rnd = random.Random(701); nu, nv = 860, 340
    linhas = [-14, 15, 37, 58, 76]      # as divisões de cada placa, do espinhaço para baixo
    vs, fc, mt = [], [], []; info = []
    for i in range(nu + 1):
        uu = -104 + 209.9 * i / nu; q = max(n for n in range(len(FAIXAS) - 1) if FAIXAS[n] <= uu); L = FAIXAS[q + 1] - FAIXAS[q]; t = (uu - FAIXAS[q]) / L
        for j in range(nv + 1):
            v = -70 + 160 * j / nv; u = uu - beira(v, q) * (1 - t) - beira(v, q + 1) * t      # a beira de cada placa ondula
            desl = 5 * math.sin(q * 2.4); lim = [x + desl for x in linhas]
            d = min(abs(v - x) for x in lim)      # distância até a fresta entre duas placas da mesma faixa (graus)
            placa = sum(v > x for x in lim)
            base = lombo(u, v); n1 = noise.noise(base * 0.02); n2 = noise.noise(base * 0.07 + Vector((9, 3, 1))); n3 = noise.noise(base * 0.2)
            alto = 14 * t ** 0.8 - 16 * estala(0.94, 1.0, t)      # sobe até a beira e cai na placa seguinte
            fina = 0.55 + 1.0 * noise.noise(base * 0.035 + Vector((3, 0, 5)))      # a fresta entre as placas ora abre, ora fecha
            alto += 5.5 * estala(0, 4.5, d) + 3.5 * math.sin(math.pi * min(1, d / 14)) - 5.5
            alto += 7 * n1 + 3.0 * n2 + 1.3 * n3
            if abs(v - (1 + desl * 0.3)) < 13:      # a crista do espinhaço, uma corcova por placa
                alto += 15 * (1 - (abs(v - 1 - desl * 0.3) / 13) ** 2) * math.sin(math.pi * min(1, t * 1.05)) ** 0.7
            risco = 9.0; s = (v - 10) / 58      # três riscos fundos, de alguma coisa que também era grande
            if -0.05 < s < 1.05 and q == 6:
                for g in range(3):
                    w = 1.35 * math.sin(math.pi * max(0.02, min(0.98, s + (g - 1) * 0.09))) ** 0.6; e = abs(uu - (14.2 + g * 4.1 + s * 3.4 + 0.8 * math.sin(s * 5))) / max(0.05, w); risco = min(risco, e)
                alto += -9 * (1 - estala(0.2, 1.0, risco)) + 3.5 * math.exp(-((risco - 1.4) / 0.4) ** 2)
            guelra = 9.0      # por onde ele bufa: três talhos em cada placa do meio
            if 1 < q < 9 and q != 6:
                for g in range(3):
                    cu = FAIXAS[q] + L * (0.36 + 0.14 * g); guelra = min(guelra, math.hypot((uu - cu) / 0.8, (v - 47 - g * 0.8) / (6.6 - abs(g - 1) * 1.4)))
                alto += -10 * (1 - estala(0.5, 1.0, guelra)) + 3.2 * math.exp(-((guelra - 1.45) / 0.4) ** 2)
            escorre = noise.noise(Vector((u * 0.55, v * 0.035, 7.0 + q)))      # a areia que ficou no degrau e escorre em fios, placa abaixo
            vs.append(tuple(lombo(u, v, alto))); info.append((t, d, fina, escorre, n1, n2, n3, v, risco, guelra))
    for i in range(nu):
        for j in range(nv):
            a = i * (nv + 1) + j; fc.append((a, a + 1, a + nv + 2, a + nv + 1)); t, d, fina, esc, n1, n2, n3, v, risco, guelra = info[a]
            if t > 0.972 or d < fina or guelra < 0.8:
                m = 'fresta'
            elif risco < 0.75:
                m = 'cicat_l'
            elif risco < 1.7 or guelra < 1.7:
                m = 'couro_lc'
            elif t > 0.925 + 0.05 * n2:
                m = 'couro_lb'
            elif v > -30 and t < 0.07 + 0.10 * n2 + 0.30 * max(0, esc - 0.12):
                m = 'po' if n3 > -0.12 else 'po_c'
            elif d < fina + 1.4:
                m = 'couro_le'
            else:
                m = 'lombo_m'
            mt.append(m)
    malha(vs, fc, mt)
    # rugas compridas no couro de cada placa
    for k in range(110):
        q = rnd.randrange(len(FAIXAS) - 1); L = FAIXAS[q + 1] - FAIXAS[q]; v = rnd.uniform(4, 80); u0 = FAIXAS[q] + L * rnd.uniform(0.2, 0.45); c = L * rnd.uniform(0.2, 0.42)
        if q == 6:
            continue
        pt = [lombo(u0 + c * s / 5 - beira(v, q), v + rnd.uniform(-0.6, 0.6), 14 * ((u0 + c * s / 5 - FAIXAS[q]) / L) ** 0.8 + 3.4) for s in range(6)]
        cv(pt, [0.3, 1.0, 1.4, 1.3, 0.9, 0.3], ('couro_le', 'couro_le', 'couro_lc')[k % 3], 4)
    # espinhos gastos no alto, uns quebrados
    for q in range(1, len(FAIXAS) - 2):
        for s, (f, c) in enumerate(((0.45, 1.0), (0.8, 0.7))):
            u = FAIXAS[q] + (FAIXAS[q + 1] - FAIXAS[q]) * f; h = (26, 17, 31, 12, 24, 30, 15, 27, 20)[(q * 2 + s) % 9] * 0.8 * c * (0.7 + 0.3 * math.cos(r(u)))
            a, b, e = lombo(u, 2, 16), lombo(u + 3.4, 2, 20 + h * 0.6), lombo(u + 8, 2, 18 + h)
            cv(*suave([a, b, e], [9 * c, 6 * c, 1.0 if (q + s) % 3 else 3.4], 5), 'couro_lb' if s else 'couro_lc', 9)
    # o que ficou preso nele: um arpão velho com a corda e uma estaca da rota, com o pano azul. É por elas que se vê o tamanho
    p = lombo(-33, 30, 12); q = p + Vector((-66, -44, 78)); cv([p, q], [3.2, 2.8], 'pau', 8); cv([p, p + (q - p) * 0.34], [4.4, 3.8], 'ferro_dc', 9)
    cv(*suave([q, q + Vector((-5, -4, -26)), q + Vector((5, -2, -58)), q + Vector((-3, 4, -92))], [1.4] * 4, 4), 'corda', 5)
    p = lombo(41, 22, 12); q = p + Vector((36, -20, 76)); cv([p, q], [4.6, 3.8], 'pau', 9)
    for k in range(3):
        an(5.6, 2.0, tuple(p + (q - p) * (0.76 + k * 0.045)), 'az', (0, r(24), 0))
    s0 = p + (q - p) * 0.78
    vv = [tuple(s0 + Vector((3 + 42 * i / 8, -4 - 2.6 * math.sin(i * 0.9), -25 * j / 3 * (1 - i * 0.05) - 12 * (i / 8) ** 2 + 3.4 * math.sin(i * 0.8)))) for j in range(4) for i in range(9)]
    malha(vv, [(j * 9 + i, (j + 1) * 9 + i, (j + 1) * 9 + i + 1, j * 9 + i + 1) for j in range(3) for i in range(8)], 'az_c')
    # a areia que ele empurra, no pé
    for x, y, rx, ry, h, m, s in ((0, -92, 345, 56, 34, 'po', 1), (-210, -84, 120, 48, 44, 'po', 4), (60, -112, 170, 30, 40, 'po_c', 2), (212, -80, 116, 46, 46, 'po_c', 3)):
        monte(x, y, rx, ry, h, m, s)


# ---------- o povo que não para ----------
MASTROS = ((-104, 214), (4, 246), (108, 220))
FRENTE, TRAS = -8.0, 176.0


def teto(x, y):
    """A altura do pano: puxado para cima nos três mastros, cedendo entre eles, baixo na frente e quase no chão atrás."""
    c = (y - FRENTE) / (TRAS - FRENTE); m = 0.40
    z = 142 + 38 * math.sin(min(1, c / m) * math.pi / 2) if c <= m else 180 - 140 * ((c - m) / (1 - m)) ** 1.25
    for px, pz in MASTROS:
        d = math.hypot((x - px) * 0.9, (y - (FRENTE + m * (TRAS - FRENTE))) * 0.8); z += (pz - 180) * math.exp(-(d / 24.0) ** 1.1)
    f = max(0, 1 - c / 0.34); z += f * f * 12 * abs(math.cos((x + 168) / 336 * 4 * math.pi)) ** 1.0 - f * 4      # a beira da frente, em barrigas entre os paus
    z -= 26 * max(0, (abs(x) - 128) / 44) ** 1.5
    return z


@peca('tenda_povo')
def tenda_povo():
    """Tenda baixa e larga de pano azul: três mastros, listras bordadas, frente aberta com tapete, almofada e chá, e as trouxas já prontas."""
    rnd = random.Random(702); X = 170; nx, ny = 120, 64
    v, f, m = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = -X + 2 * X * i / nx; y = FRENTE + (TRAS - FRENTE) * j / ny; v.append((x * (1 - 0.05 * math.sin(j / ny * math.pi)), y, max(1, teto(x, y) + 0.7 * math.sin(x * 0.21 + j * 0.3))))
    # as listras do pano, costuradas de fora a fora
    def cor(j, i):
        t = j / ny
        for a, b, c in ((0.0, 0.035, 'az_e'), (0.035, 0.055, 'bord'), (0.055, 0.15, 'az_m'), (0.15, 0.166, 'bord_e'), (0.166, 0.24, 'az_c'), (0.24, 0.256, 'bord_e'), (0.256, 0.52, 'az_m'), (0.52, 0.60, 'az_e'), (0.60, 0.615, 'bord_e')):
            if a <= t < b:
                return c
        return 'az_m'
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; f.append((a, a + 1, a + nx + 2, a + nx + 1)); m.append(cor(j, i))
    malha(v, f, m)
    alto = lambda x, y, d=0.9: (x, y, teto(x, y) + d)
    for k in range(27):      # losangos bordados na faixa clara
        x = -156 + k * 12; y = FRENTE + 0.203 * (TRAS - FRENTE); cx((5.2, 5.2, 0.8), alto(x, y, 0.8), 'az_e' if k % 2 else 'bord', 0.2, (r(20), 0, r(45)))
    for y0 in (0.36, 0.45, 0.72, 0.86):      # costuras
        y = FRENTE + y0 * (TRAS - FRENTE); cv([alto(-X + 4 + (2 * X - 8) * i / 46, y, 0.6) for i in range(47)], [0.6] * 47, 'az_e', 4)
    for x, y, w, h, mm, g in ((-62, 20, 22, 17, 'az_f', 9), (66, 42, 18, 20, 'bord_e', -12), (136, 14, 16, 13, 'ocre', 5)):      # remendos
        dz = (teto(x, y + 4) - teto(x, y - 4)) / 8; dx = (teto(x + 4, y) - teto(x - 4, y)) / 8
        with grupo(alto(x, y, 1.4), (math.atan(dz), -math.atan(dx), 0)):
            cx((w, h, 0.9), (0, 0, 0), mm, 0.4, (0, 0, r(g)), 0.3)
            for i in range(5):
                for s in (-1, 1):
                    cx((0.8, 3, 0.8), (-w / 2 + (i + 0.5) * w / 5, s * h / 2, 0.8), 'bord', 0.2, (0, 0, r(g)))
    # a beira da frente: sanefa com pontas e franja
    for k in range(43):
        x = -X + 5 + k * 8; z = teto(x, FRENTE); malha([(x - 4, FRENTE - 1, z + 1), (x + 4, FRENTE - 1, teto(x + 4, FRENTE) + 1), (x + 4, FRENTE - 2, z - 11), (x, FRENTE - 2, z - 20), (x - 4, FRENTE - 2, z - 11)], [(4, 3, 2, 1, 0)], ('az', 'az_e')[k % 2], liso=False)
        bl(1.6, (x, FRENTE - 2.6, z - 20.6), 'bord', seg=6); cx((3, 0.8, 3), (x, FRENTE - 2.8, z - 8), 'bord', 0.2, (0, r(45), 0))
    cv([(x, FRENTE - 1, teto(x, FRENTE) + 1) for x in range(-170, 171, 5)], [1.3] * 69, 'corda', 6)
    # por dentro: fundo de pano escuro, com uma faixa bordada quase apagada
    xs = list(range(-160, 161, 8)); malha([(x, 92, 0) for x in xs] + [(x, 92, teto(x, 92) - 3) for x in xs], [(i, i + 1, len(xs) + i + 1, len(xs) + i) for i in range(len(xs) - 1)], 'az_f', liso=False)
    malha([(-164, 0, 0.3), (164, 0, 0.3), (164, 92, 0.3), (-164, 92, 0.3)], [(0, 1, 2, 3)], 'chao_d', liso=False)
    for z, h, mm in ((56, 9, 'az_e'), (56, 1.6, 'bord_e'), (67, 1.6, 'bord_e')):
        cx((316, 0.8, h), (0, 91.4 - (h < 2) * 0.6, z + (0 if h < 2 else 5.4)), mm, 0.2)
    for k in range(20):
        cx((5, 0.8, 5), (-152 + k * 16, 90.4, 61.6), 'bord_e' if k % 2 else 'ocre', 0.2, (0, r(45), 0))
    for s in (-1, 1):      # os lados, de pano, fechados até perto da frente
        n = 16; vl = []
        for j in range(n + 1):
            y = FRENTE + 6 + (TRAS - FRENTE - 20) * j / n; o = s * (X - 5 + 3 * math.sin(j * 1.9)); vl += [(o + s * 5, y, 0), (o, y, max(4, teto(s * (X - 4), y) - 1))]
        malha(vl, [((2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) if s > 0 else (2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)) for j in range(n)], 'az_e')
    # cortina da direita: desce do teto em pregas e é presa por uma corda
    def cortina(x0, x1, y, z0, preso, mats, sem):
        n, h = 46, 16; vc, fcs, mc = [], [], []
        for j in range(h + 1):
            t = j / h; cinta = math.exp(-((t - 0.56) / 0.2) ** 2) * preso
            for i in range(n + 1):
                u = i / n; x = x0 + (x1 - x0) * u; x = x + (x1 - 5 - x) * cinta * 0.72; vc.append((x, y - 2.6 * math.sin(u * 34 + sem) * (0.5 + 0.6 * t), (teto(x0 + (x1 - x0) * u, y) - 2) * (1 - t) + z0 * t))
        for j in range(h):
            for i in range(n):
                a = j * (n + 1) + i; fcs.append((a + n + 1, a + n + 2, a + 1, a)); mc.append(mats[1] if j in (12, 14) else 'bord' if j == 13 and i % 4 < 2 else mats[0])
        malha(vc, fcs, mc)
        if preso:
            an(6.4, 1.8, (x1 - 7, y - 1, teto(x1, y) * 0.44), 'corda', (0, 0, 0), (1.3, 0.8, 1)); cv([(x1 - 13, y - 7, 60), (x1 - 14, y - 8, 42)], [1.8, 3.2], 'bord', 6)
    cortina(88, 158, FRENTE + 3, 1, 0.0, ('az', 'az_e'), 0); cortina(-160, -118, FRENTE + 3, 1, 1.0, ('az_c', 'az_e'), 2)
    # tapetes
    cx((196, 74, 1.4), (-20, 20, 0.8), 'tapete', 0.6, (0, 0, r(1.5)), 0.5); cx((186, 64, 0.6), (-20, 20, 1.8), 'tapete_e', 0.4, (0, 0, r(1.5))); cx((176, 54, 0.6), (-20, 20, 2.2), 'tapete', 0.4, (0, 0, r(1.5)))
    for k in range(7):
        cx((15, 15, 0.6), (-92 + k * 24, 20, 2.7), ('ocre', 'az')[k % 2], 0.2, (0, 0, r(45))); cx((7, 7, 0.6), (-92 + k * 24, 20, 3.1), ('tapete_e', 'bord')[k % 2], 0.2, (0, 0, r(45)))
    for k in range(38):
        for x in (-119, 79):
            cx((5, 0.9, 0.7), (x, -15 + k * 1.9, 0.8), 'bord', 0.2, (0, 0, r(rnd.uniform(-14, 14))))
    # almofadas, bandeja de chá, lampião aceso, cobertas dobradas
    for x, y, m1, g, z in ((-86, 46, 'ocre', 12, 13), (-50, 54, 'az_c', -8, 13), (44, 50, 'tapete', 10, 13), (72, 34, 'ocre', -16, 13), (-68, 60, 'bord_e', 4, 30)):
        cx((40, 24, 18), (x, y, z), m1, 7.4, (r(-8), 0, r(g)), 0.8); bl(1.8, (x, y - 12.8, z + 1), 'bord', seg=8)
        for s in (-1, 1):
            cv([(x + s * 19, y - 8, z + 5), (x + s * 23, y - 10, z + 1)], [1.6, 0.8], 'bord', 5)
    with grupo((-14, 6, 2)):      # a mesinha de chá
        tb(25, 25, 2.2, (0, 0, 13), 'latao_d', lados=32); an(24.4, 1.0, (0, 0, 14.2), 'latao_d'); tb(14, 9, 9, (0, 0, 7), 'pau_e', lados=8)
        tb(9.4, 7.4, 12, (-5, 1, 20), 'latao_d', lados=20); bl(7.4, (-5, 1, 26), 'latao_d', (1, 1, 0.7), 16); tb(1.6, 0.8, 6, (-5, 1, 32), 'latao_d', lados=8); bl(1.6, (-5, 1, 35.6), 'latao_d', seg=8)
        cv([(3, 0, 18), (10, -1, 22), (13, -1, 29)], [2.2, 1.7, 1.1], 'latao_d', 8); cv([(-13, 1, 27), (-21, 1, 26), (-20, 1, 18), (-13, 1, 16)], [1.3] * 4, 'latao_d', 7)
        for x, y in ((9, -11), (17, -2), (-15, -13)):
            tb(2.6, 3.6, 6, (x, y, 17.4), 'bord', lados=12); tb(3, 3, 0.4, (x, y, 20.2), 'tapete_e', lados=12)
    cv([(36, 26, 172), (36, 24, 96)], [0.8, 0.8], 'corda', 4); tb(7.4, 7.4, 13, (36, 22, 78), 'luz_l', lados=14); tb(9, 9, 2.4, (36, 22, 70.4), 'latao_d', lados=14); tb(9, 2.4, 8, (36, 22, 88), 'latao_d', lados=14)
    for k in range(4):
        a = r(45 + k * 90); cv([(36 + 7.8 * math.cos(a), 22 + 7.8 * math.sin(a), 71), (36 + 7.8 * math.cos(a), 22 + 7.8 * math.sin(a), 85)], [0.7, 0.7], 'latao_d', 5)
    for k in range(4):
        cx((46, 28, 9), (-128 + k, 50, 6 + k * 9.4), ('az', 'bord_e', 'tapete', 'ocre')[k], 3.6, (0, 0, r(2 - k * 3)), 0.6)
    # paus da frente, mastros que passam do pano, com capuz de couro e tiras azuis ao vento
    for x in (-166, -84, 0, 84, 166):
        cv([(x * 1.01, FRENTE - 2, 0), (x, FRENTE - 1, 70), (x, FRENTE, teto(x, FRENTE) + 7)], [3.4, 3.0, 2.7], 'pau_m', 9)
        for q in range(3):
            an(3.9, 1.0, (x, FRENTE - 0.4, teto(x, FRENTE) - 1 + q * 1.7), 'corda')
    ym = FRENTE + 0.40 * (TRAS - FRENTE)
    for k, (x, z) in enumerate(MASTROS):
        cv([(x, ym, 0), (x, ym, z + 16)], [3.8, 3.0], 'pau_m', 10); tb(10, 4, 10, (x, ym, z + 1), 'couro', lados=14)
        for q in range(3):
            an(4.4, 1.1, (x, ym, z + 5 + q * 2.2), 'corda')
        for q, (c, mm) in enumerate(((42, 'az_c'), (32, 'az'))):
            vv = []
            for i in range(11):
                t = i / 10; vv += [(x + 2 + c * t, ym - 1 - 3 * math.sin(t * 5 + k + q), z + 15 - q * 5 + 2.4 * math.sin(t * 6 + k * 2 + q) - 6 * t * t + d * (1 - 0.6 * t)) for d in (-3.6, 3.6)]
            malha(vv, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(10)], mm)
    # cordas e estacas
    for x0, y0, x1, y1 in ((-166, FRENTE, -196, -34), (166, FRENTE, 196, -34), (-84, FRENTE, -94, -56), (84, FRENTE, 98, -54), (-168, 60, -200, 56), (168, 60, 200, 56), (-166, 120, -196, 132), (166, 120, 196, 132)):
        a = (x0, y0, teto(x0, y0) + 1); cv([a, ((x0 + x1) / 2, (y0 + y1) / 2, a[2] / 2 - 2), (x1, y1, 1)], [1.05] * 3, 'corda', 6); cx((4, 4, 13), (x1, y1, 3), 'pau_e', 0.5, (r(14), r(12 if x1 > 0 else -12), 0)); an(3.2, 1.0, (x1, y1, 5), 'corda')
    # do lado de fora, o que já está pronto para ir: rolos de pano, paus amarrados, odres
    for k, (y, z, mm) in enumerate(((-32, 10, 'az_c'), (-12, 10, 'az_e'), (-22, 26, 'bord_e'))):
        tb(10, 10, 62, (128, y, z), mm, (0, r(90), 0), 18)
        for x in (110, 146):
            an(10.3, 1.4, (x, y, z), 'corda', (0, r(90), 0))
    for k, (x, y, q) in enumerate(((-142, -24, 12), (-120, -30, 10))):
        bl(q, (x, y, q * 0.95), 'couro', (1, 0.8, 1.2), 18); tb(q * 0.42, q * 0.3, q * 0.7, (x, y, q * 2.25), 'couro', lados=12); an(q * 0.36, 1.1, (x, y, q * 2.2), 'corda')
    for x, y, q in ((-60, -24, 0), (-51, -21, 9)):      # as sandálias na entrada
        cx((5.6, 12, 2), (x, y, 1), 'couro', 1.8, (0, 0, r(q)))
    for x, y, rx, ry, h, s in ((-172, 20, 26, 60, 10, 1), (174, 30, 24, 64, 11, 2)):
        monte(x, y, rx, ry, h, 'areia', s)
    for k in range(9):
        rocha(rnd.uniform(3, 5), ((-1) ** k * rnd.uniform(168, 178), 10 + k * 14, 2), ('pedra', 'pedra_escura')[k % 2], (1.2, 1, 0.8), k)


if __name__ == '__main__':
    P.main()
