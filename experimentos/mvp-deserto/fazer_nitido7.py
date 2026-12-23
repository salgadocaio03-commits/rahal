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
for _nome, _q in {'lombo_duna': (720, 420, 360, 350, 0), 'tenda_povo': (416, 352, 208, 300, 0), 'estaca_azul': (70, 220, 35, 200, 0), 'laje_duna': (430, 210, 215, 118, 0), 'carroca_enterrada': (320, 170, 160, 146, 0),
                  'bau_duna': (130, 84, 65, 74, 0), 'ferro_duna': (210, 150, 105, 122, 0), 'fardo_povo': (190, 190, 95, 160, 26), 'poco_seco': (352, 400, 176, 314, 64)}.items():
    C.PECAS[_nome] = (None, *_q, 1)
fs.COR.update({'az': '#40699a', 'az_e': '#2c4c76', 'az_c': '#6a93bd', 'az_f': '#1d3352', 'az_d': '#4a72a2', 'bord': '#e0d4b4', 'bord_e': '#b8a47c', 'pau': '#8a6844', 'pau_e': '#5e442e', 'tapete': '#9c4434', 'tapete_e': '#6e2c28', 'ocre': '#c88a3e',
               'latao_d': '#d0a048', 'chama_d': '#ffc860', 'fundo_d': '#1c1a26', 'chao_d': '#9a6a44',
               'couro_l': '#5a4848', 'couro_le': '#40323a', 'couro_lc': '#7a6460', 'couro_lb': '#a08672', 'fresta': '#1a1218', 'cicat_l': '#94727a', 'crosta': '#c2ac90', 'po': '#c89a62', 'po_c': '#e2b880', 'ferro_d': '#4a4648', 'ferro_dc': '#8a7a6e',
               'laje': '#a08c74', 'laje_c': '#b8a488', 'laje_e': '#80705e', 'laje_f': '#4c4038', 'ceu': '#3c4252', 'ceu_e': '#282c3a', 'ceu_c': '#5c667a', 'ceu_b': '#94a2b4', 'ceu_r': '#6a5a78', 'vidro_d': '#4a3c4c', 'cobre_d': '#a8683c', 'lona_d': '#cfc0a0', 'lona_de': '#a89878'})
fs.MANCHAS.update({'lombo_m': (0.016, [(0.0, 'couro_le'), (0.42, 'couro_l'), (0.62, 'couro_lc')]), 'az_m': (0.05, [(0.0, 'az'), (0.70, 'az_d')]), 'laje_m': (0.022, [(0.0, 'laje_e'), (0.3, 'laje'), (0.62, 'laje_c')]), 'ceu_m': (0.05, [(0.0, 'ceu_e'), (0.38, 'ceu'), (0.72, 'ceu_r')]), 'lona_m': (0.05, [(0.0, 'lona_de'), (0.36, 'lona_d')]), 'pau_m': (0.05, [(0.0, 'pau_e'), (0.4, 'pau')])})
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


# ---------- as coisas que o vento cobre e descobre ----------
def tira(p0, dx, comp, larg, mm, q=0.0, dobra=3.0, n=12):
    """Tira de pano pendurada: desce de p0 levando para o lado, ondulando, com a ponta desfiada."""
    v = []
    for i in range(n + 1):
        t = i / n; x = p0[0] + dx * t ** 0.8 + dobra * math.sin(t * 6 + q) * t; y = p0[1] - 1.5 * math.sin(t * 5 + q); z = p0[2] - comp * t
        for d in (-0.5, -0.17, 0.17, 0.5):
            v.append((x + larg * d * (0.55 + 0.6 * t), y - 1.4 * math.cos(d * 9 + t * 5), z + larg * d * 0.28 - ((7.0, 1.0, 9.0, 2.5)[int(d * 3.1 + 1.6)] if i == n else 0)))
    malha(v, [(4 * i + k, 4 * i + 4 + k, 4 * i + 5 + k, 4 * i + 1 + k) for i in range(n) for k in range(3)], mm)


@peca('estaca_azul')
def estaca_azul():
    """Uma estaca da rota: pau torto, rachado de sol, escorado com pedra, com um nó de pano azul que já foi mais azul."""
    rnd = random.Random(703); E = [(3, 0, -4), (-3, 0, 42), (3, 0, 92), (1, 0, 140), (-5, 0, 180), (-2, 0, 212)]
    c, q = suave(E, [6.4, 6.0, 5.4, 4.9, 4.4, 3.4], 6); cv(c, q, 'pau_m', 12)
    em = lambda z: next((c[i][0] + (c[i + 1][0] - c[i][0]) * (z - c[i][2]) / (c[i + 1][2] - c[i][2]) for i in range(len(c) - 1) if c[i][2] <= z <= c[i + 1][2]), 0)
    for k in range(26):      # rachaduras e veios
        z = rnd.uniform(8, 186); a = rnd.uniform(-1.3, 1.3); h = rnd.uniform(10, 32); w = 5.8 - z * 0.009
        cv([(em(min(206, z + h * t / 3)) + math.sin(a) * w, -math.cos(a) * w, z + h * t / 3) for t in range(4)], [0.2, 0.8, 0.7, 0.2], ('pau_e', 'pau_e', 'casca_c')[k % 3], 4)
    for a in range(4):      # a ponta lascada
        cv([(-2 + 2.2 * math.cos(a * 1.6), 2 * math.sin(a * 1.6), 208), (-2 + 2.6 * math.cos(a * 1.6), 2 * math.sin(a * 1.6), 214 + (a * 5) % 7)], [1.8, 0.4], 'pau', 5)
    cv([(em(118), 0, 118), (13, -2, 128), (17, -2, 127)], [3, 2.2, 1.6], 'pau_m', 8); bl(1.7, (17.4, -2, 127), 'casca_c', seg=8)      # um toco de galho
    for k in range(7):      # alguém contou alguma coisa, risco por risco
        cx((4.6, 1.2, 1.3), (em(70 + k * 4.4) + 0.4, -5.6, 70 + k * 4.4), 'pau_e', 0.2, (0, r(-8 + (k * 5) % 13), 0))
    # o pano: voltas, um nó e duas pontas compridas
    for k in range(6):
        an(6.1 - abs(k - 2.5) * 0.2, 2.5, (em(166 + k * 3.4), 0, 166 + k * 3.4), ('az', 'az_d', 'az_c')[k % 3], (r(rnd.uniform(-7, 7)), r(rnd.uniform(-12, 12)), 0))
    bl(6.4, (2, -7.6, 172), 'az_d', (1.15, 0.8, 1.0), 16); an(4.2, 1.7, (2, -10.4, 172), 'az_c', (r(80), r(20), 0))
    tira((6, -8, 171), 19, 74, 11, 'az_d', 0.4, 4.0, 18); tira((-1, -7, 169), -9, 40, 9, 'az', 2.0, 3.0, 14); tira((3, -9, 168), 7, 27, 6, 'az_c', 4.0, 2.0, 8)
    for k, z in enumerate((36, 40, 44)):
        an(6.8, 1.2, (em(z), 0, z), 'corda', (r(6 * (-1) ** k), 0, 0))
    cv([(em(40) + 6, -3, 42), (13, -5, 30), (11, -5, 14)], [1, 1, 0.8], 'corda', 5)
    monte(0, 0, 32, 24, 13, 'po_c', 3); monte(6, -12, 24, 14, 7, 'po', 5)
    for k, (x, y, w) in enumerate(((-15, -13, 8), (15, -15, 7), (2, -20, 5), (-20, 4, 6))):
        rocha(w, (x, y, 5), ('laje_e', 'laje')[k % 2], (1.2, 1, 0.8), k + 2)


@peca('laje_duna')
def laje_duna():
    """A pedra lisa, chata e larga: o único chão que não mexe. Beira grossa em camadas, tampo gasto de tanta gente em pé, areia só nas pontas."""
    rnd = random.Random(704); na, nr, HT = 420, 120, 17.0
    quinas = [(0, 188), (24, 184), (52, 172), (82, 150), (108, 158), (136, 178), (163, 190), (194, 186), (222, 170), (250, 150), (279, 158), (306, 172), (333, 192)]
    def raio(g):
        g %= 360
        for (a, p), (b, q) in zip(quinas, quinas[1:] + [(360, 188)]):
            if a <= g <= b:      # lados quase retos entre as quinas
                A, B = Vector((math.cos(r(a)) * p, math.sin(r(a)) * p)), Vector((math.cos(r(b)) * q, math.sin(r(b)) * q)); d = Vector((math.cos(r(g)), math.sin(r(g)))); e = B - A
                return (A.x * e.y - A.y * e.x) / (d.x * e.y - d.y * e.x)
    R = [raio(i / na * 360) * (1 + 0.012 * noise.noise(Vector((i * 0.15, 0, 0))) + 0.008 * noise.noise(Vector((i * 0.6, 4, 0)))) for i in range(na)]
    fendas = [[(-192, 24), (-128, 10), (-86, 22), (-40, 6), (-8, 14)], [(34, -170), (48, -118), (84, -84), (92, -46), (132, -22)], [(196, 70), (150, 60), (112, 76), (84, 66)], [(-90, 170), (-84, 122), (-104, 92)], [(-86, 22), (-74, -26), (-92, -58)]]
    def dist(x, y):
        m = 99.0; x += 5 * noise.noise(Vector((x * 0.06, y * 0.06, 1))); y += 5 * noise.noise(Vector((x * 0.06, y * 0.06, 9)))
        for l in fendas:
            for (ax, ay), (bx, by) in zip(l, l[1:]):
                t = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2))); m = min(m, math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay)))
        return m
    v, f, m, info = [], [], [], []
    for j in range(nr + 1):
        t = (j / nr) ** 0.8
        for i in range(na):
            a = i / na * 6.283; x, y = math.cos(a) * R[i] * t, math.sin(a) * R[i] * t * 0.88; d = dist(x, y); n = noise.noise(Vector((x * 0.02, y * 0.02, 2))); n2 = noise.noise(Vector((x * 0.012, y * 0.05, 7)))
            v.append((x, y, HT + 1.4 * n - 2.4 * (1 - estala(0.6, 2.6, d)) - 2.2 * estala(0.965, 1.0, t))); info.append((t, d, n, n2, x, y))
    for j in range(nr):
        for i in range(na):
            a, b = j * na + i, j * na + (i + 1) % na; f.append((a, a + na, b + na, b)); t, d, n, n2, x, y = info[a]
            gasto = math.hypot(x / 110, (y + 6) / 74) + 0.5 * n
            m.append('laje_f' if d < 0.95 else 'laje_e' if d < 2.0 else 'po' if t > 0.72 and y > 0 and noise.noise(Vector((x * 0.03, y * 0.05, 4))) > 0.22 else 'laje_c' if t > 0.962 or gasto < 0.72 else 'laje_c' if n2 > 0.34 else 'laje_e' if n2 < -0.42 else 'laje')
    malha(v, f, m, liso=True)
    # a beira: camadas de pedra, umas mais para fora que as outras
    cam = [(HT - 2.2, 1.0), (HT - 5, 1.012), (HT - 6, 0.992), (HT - 9.6, 1.004), (HT - 10.6, 0.984), (4, 1.0), (3, 0.985), (-6, 1.0)]; v, f, m = [], [], []
    for j, (z, k) in enumerate(cam):
        for i in range(na):
            a = i / na * 6.283; q = R[i] * k * (1 + 0.007 * noise.noise(Vector((i * 0.3, j * 3.1, 2)))); v.append((math.cos(a) * q, math.sin(a) * q * 0.88, z + 0.7 * noise.noise(Vector((i * 0.12, j, 5)))))
    for j in range(len(cam) - 1):
        for i in range(na):
            a, b = j * na + i, j * na + (i + 1) % na; f.append((a, a + na, b + na, b)); m.append(('laje', 'laje_f', 'laje_e', 'laje_f', 'laje', 'laje_f', 'laje_e')[j])
    malha(v, f, m, liso=False)
    for k in range(17):      # lascas que caíram da beira
        g = rnd.uniform(185, 355); q = raio(g) + rnd.uniform(3, 11); rocha(rnd.uniform(2.4, 5.4), (math.cos(r(g)) * q, math.sin(r(g)) * q * 0.88, 1), ('laje', 'laje_e')[k % 2], (1.4, 1, 0.6), k)
    for x, y, rx, ry, h, mm, s in ((-172, 40, 34, 60, 22, 'po_c', 1), (168, 70, 36, 50, 22, 'po', 2), (-20, 142, 130, 24, 23, 'po_c', 3), (-150, -72, 44, 26, 14, 'po', 4), (128, -112, 56, 24, 13, 'po_c', 5)):
        monte(x, y, rx, ry, h, mm, s)


def roda(q, loc, rot, rnd, falta=(), enterra=False):
    fora = lambda g, k=1.0: not enterra or loc[2] + math.sin(r(g) - rot[1]) * q * k > 1      # o que ficaria embaixo da areia não é desenhado
    with grupo(loc, rot):      # deitada no plano xz do grupo
        for k in range(12):
            if k in falta or not (fora(k * 30) and fora(k * 30 + 30)):
                continue
            cv([(math.cos(r(k * 30 + j * 7.6)) * q, 0, math.sin(r(k * 30 + j * 7.6)) * q) for j in range(5)], [4.2] * 5, ('pau', 'pau_e')[k % 2], 8)
        g = [k * 6 for k in range(61)]; aro = [(math.cos(r(k)) * (q + 3.8), 0, math.sin(r(k)) * (q + 3.8)) for k in g]; pt = []
        for k, p in zip(g + [0], aro + [None]):
            if p and fora(k):
                pt.append(p)
            elif len(pt) > 1:
                cv(pt, [2.0] * len(pt), 'ferro_dc', 6); pt = []
            else:
                pt = []
        for k in range(8):
            if k * 1.5 in falta or not fora(k * 45 + 10, 0.8):
                continue
            a = r(k * 45 + 10); cv([(math.cos(a) * 6, 0, math.sin(a) * 6), (math.cos(a) * q, 0, math.sin(a) * q)], [2.6, 2.0], 'pau_m', 7)
        tb(8, 8, 13, (0, -1, 0), 'pau_e', (r(90), 0, 0), 16); an(8.2, 1.2, (0, -7, 0), 'ferro_dc', (r(90), 0, 0)); tb(4, 4, 4, (0, -9, 0), 'ferro_d', (r(90), 0, 0), 12)


@peca('carroca_enterrada')
def carroca_enterrada():
    """A décima segunda carroça: afundada até as rodas, com os arcos à mostra, a lona rasgada e a carga que ninguém voltou para buscar."""
    rnd = random.Random(705)
    with grupo((-6, 17, 0)):
        RAIZ[0].scale = (0.94, 0.94, 0.94)
        with grupo((4, 0, -4), (r(5), r(7), r(-3))):
            for k in range(6):      # o fundo e o que sobrou das laterais, tábua por tábua
                cx((188, 10, 4), (0, -27 + k * 11, 12), ('pau', 'pau_e')[k % 2], 0.6, dobra=0.5)
            for s in (-1, 1):
                for k in range(4):
                    c = 188 - (0, 0, 26, 74)[k] * (s < 0); cx((c, 4, 10.4), (-(188 - c) / 2, s * 34, 19 + k * 11), ('pau_m', 'pau', 'pau_m', 'pau_e')[k], 0.7, (0, 0, r(rnd.uniform(-0.5, 0.5))), 0.5)
                    for x in range(-80, 81, 40):
                        if x < c / 2 - (188 - c) / 2:
                            bl(1.3, (x, s * 34 - 2.6, 19 + k * 11), 'ferro_dc', seg=6)
                for x in (-84, -42, 0, 42, 84):
                    cx((6, 5, 52 if s > 0 or x < 40 else 18), (x, s * 38, 34 if s > 0 or x < 40 else 31), 'pau_e', 0.8)
            for k in range(4):
                for x in (-95, 95):
                    cx((4, 66, 10.4), (x, 0, 19 + k * 11 - (x > 0 and k == 3) * 4), ('pau', 'pau_e')[k % 2], 0.6, (0, 0, 0), 0.5)
            # os arcos e a lona que ficou em dois deles
            def arcoz(x, a, h=56, o=0.0): return (x + math.cos(a) * 9, -math.cos(a) * (36 + o), 52 + math.sin(a) * (h + o))
            for x, fim in ((-84, 180), (-42, 180), (0, 180), (42, 180), (84, 118)):
                cv([arcoz(x, r(g)) for g in range(0, fim + 1, 10)], [2.4] * (fim // 10 + 1), 'pau_m', 8)
            nx, ng = 150, 110; v, f, m = [], [], []
            for i in range(nx + 1):
                x = -90 + 112 * i / nx; cede = abs(math.sin((x + 84) / 42 * math.pi)) * 6
                for j in range(ng + 1):
                    g = 14 + 166 * j / ng; p = arcoz(x, r(g), 56, 2.6 - cede * math.sin(r(g))); v.append((p[0], p[1], p[2] + 0.8 * math.sin(i * 0.36 + j * 0.2)))
            for i in range(nx):
                for j in range(ng):
                    x = -90 + 112 * (i + 0.5) / nx; g = 14 + 166 * (j + 0.5) / ng; n = noise.noise(Vector((i * 0.064, j * 0.064, 3)))
                    if x > 4 + 16 * n + 10 * math.sin(j * 0.28) or g < 30 + 26 * n + 8 * math.sin(i * 0.32) or math.hypot((x + 22) / 13, (g - 70) / 15) < 1 + 0.6 * n:      # rasgões
                        continue
                    a = i * (ng + 1) + j; f.append((a, a + ng + 1, a + ng + 2, a + 1)); m.append('lona_de' if j % 27 == 0 else 'lona_m')
            malha(v, f, m)
            for x, g, dx, c in ((-60, 34, 5, 24), (-14, 58, 9, 26), (8, 84, 14, 22)):
                p = arcoz(x, r(g), 56, 3); tira((p[0], p[1] - 1, p[2]), dx, c, 11, 'lona_d', x)
            # a carga: caixote, barrica, saco furado
            P_ = grupo((34, 6, 14), (0, 0, r(12)))
            with P_:
                cx((30, 28, 28), (0, 0, 14), 'pau', 1.2)
                for k in range(4):
                    cx((31, 1.6, 6.2), (0, -14.4, 4 + k * 7), ('pau_m', 'pau_e')[k % 2], 0.4)
                for s in (-1, 1):
                    cx((4, 2, 29), (s * 13, -15.6, 14), 'pau_e', 0.4)
            for z, q in ((16, 13), (28, 15), (40, 13)):
                tb(q, q, 12, (70, 8, z), 'pau_m', lados=18); an(q + 0.4, 1.2, (70, 8, z), 'ferro_dc')
            tb(12, 12, 1.4, (70, 8, 46.4), 'pau_e', lados=18)
        # rodas: duas enterradas até o eixo, uma solta, tombada atrás
        roda(33, (-60, -44, 7), (r(-4), r(8), 0), rnd, (), True); roda(33, (62, -44, 9), (r(-6), r(30), 0), rnd, (3, 4), True); roda(30, (128, -6, 9), (r(-58), r(10), r(16)), rnd, (8,))
        # o varal quebrado, apontando para o nada, com a corda
        cv([(-86, -10, 14), (-122, -20, 24), (-148, -26, 33)], [4, 3.6, 3.2], 'pau_m', 9)
        for k in range(3):
            an(4.6, 1.2, (-136 - k * 3, -23 - k * 0.6, 29 + k * 1.2), 'corda', (0, r(68), 0))
        cv(*suave([(-140, -24, 30), (-146, -32, 14), (-134, -40, 4), (-118, -42, 3)], [1.2] * 4, 5), 'corda', 5)
        # areia: por cima do fundo e uma língua na frente que comeu as rodas
        for x, y, rx, ry, h, mm, s in ((-40, 6, 54, 26, 40, 'po_c', 1), (2, -30, 128, 26, 20, 'po', 2), (-56, -40, 58, 20, 23, 'po_c', 3), (30, -42, 62, 20, 19, 'po_c', 4), (76, -46, 40, 16, 16, 'po', 9), (98, -28, 48, 22, 22, 'po', 5), (-110, 6, 38, 30, 18, 'po', 6), (112, 22, 40, 34, 26, 'po_c', 7)):
            monte(x, y, rx, ry, h, mm, s)


@peca('bau_duna')
def bau_duna():
    """Só a tampa e um palmo do baú: tábuas abauladas, cintas de ferro, o fecho ainda preso, areia por todos os lados."""
    rnd = random.Random(706); L, q = 92, 27
    with grupo((0, 24, 5), (r(6), r(-7), r(-5))):
        for k in range(9):      # a tampa, em tábuas
            a = r(8 + k * 20.5); cx((L, 9.9, 3.6), (0, -math.cos(a) * q, 11 + math.sin(a) * q * 0.94), ('pau_m', 'pau', 'pau_m', 'pau_e')[k % 4], 0.9, (math.pi / 2 - a, 0, 0), 0.5)
        for s in (-1, 1):
            vv = [(s * (L / 2 - 1), 0, 11)] + [(s * (L / 2 - 1), -math.cos(r(g)) * (q - 1), 11 + math.sin(r(g)) * (q - 1) * 0.94) for g in range(0, 181, 12)]
            malha(vv, [((0, i, i + 1) if s < 0 else (0, i + 1, i)) for i in range(1, len(vv) - 1)], 'pau_e', liso=False)
        for x, w in ((-41, 7), (-15, 5), (15, 5), (41, 7)):      # cintas com cravos
            cv([(x + d * w / 2, -math.cos(r(g)) * (q + 2), 11 + math.sin(r(g)) * (q + 2) * 0.94) for d in (0,) for g in range(-4, 185, 9)], [w * 0.42] * 21, 'ferro_dc', 6)
            for g in range(6, 170, 26):
                bl(1.5, (x, -math.cos(r(g)) * (q + 4.4), 11 + math.sin(r(g)) * (q + 4.4) * 0.94), 'ceu_b', seg=8)
        cx((L + 2, 52, 12), (0, 0, 4), 'pau', 1.2); cx((L + 4, 55, 3.4), (0, 0, 9), 'ferro_d', 0.8)
        cx((15, 3, 17), (0, -29, 11), 'latao_d', 1.6); cx((3, 1.4, 6), (0, -31, 8), 'fresta', 0.5); bl(1.8, (0, -31, 12), 'fresta', seg=10)      # o fecho
        for s in (-1, 1):
            for p in (4, 18):
                bl(1.0, (s * 5.6, -30.8, p), 'pau_e', seg=6)
            cv([(s * (L / 2 + 2), -10, 6), (s * (L / 2 + 8), -8, 3), (s * (L / 2 + 8), 6, 3), (s * (L / 2 + 2), 8, 6)], [1.6] * 4, 'corda', 7)
    for x, y, rx, ry, h, mm, s in ((-30, -3, 29, 14, 13, 'po_c', 1), (26, -5, 31, 12, 9, 'po', 2), (46, 24, 14, 24, 15, 'po_c', 3), (-46, 26, 14, 24, 15, 'po', 4), (-14, 50, 42, 14, 20, 'po_c', 5), (-2, -4, 22, 11, 8, 'po_c', 6)):
        monte(x, y, rx, ry, h, mm, s)
    monte(-24, 18, 20, 13, 37, 'po_c', 8)


@peca('ferro_duna')
def ferro_duna():
    """Um pedaço de ferro do céu: uma casca escura e curva, com as costelas de dentro à mostra, a beira derretida e a areia virada em vidro no pé."""
    rnd = random.Random(707); nu, nv = 150, 90
    perfil = [(-80, 20), (-70, 58), (-58, 54), (-46, 92), (-30, 88), (-20, 118), (-4, 126), (6, 104), (20, 110), (34, 74), (46, 80), (58, 40), (70, 34), (80, 8)]
    def alto(x):
        for (a, p), (b, q) in zip(perfil, perfil[1:]):
            if a <= x <= b:
                return p + (q - p) * (x - a) / (b - a)
        return 8
    def casca(x, z, f=0.0): return (x + z * 0.16, 26 - 30 * math.cos(x / 80 * 1.25) - z * z * 0.0016 + z * 0.22 + f, z)
    v, fc, m = [], [], []
    for lado in (0, 1):
        for i in range(nu + 1):
            x = -80 + 160 * i / nu; h = alto(x) + 1.6 * noise.noise(Vector((i * 0.5, 0, 1)))
            for j in range(nv + 1):
                z = -8 + (h + 8) * j / nv; am = 2.0 * noise.noise(Vector((x * 0.05, z * 0.05, 2))); am -= 7 * math.exp(-(math.hypot(x + 34, z - 44) / 13) ** 2)      # amassados
                v.append(casca(x, z, am + 5 * lado * (1 - 0.7 * (j / nv) ** 6)))
    N1 = (nu + 1) * (nv + 1)
    for i in range(nu):
        for j in range(nv):
            x = -80 + 160 * (i + 0.5) / nu; h = alto(x); z = (h + 8) * (j + 0.5) / nv - 8
            if math.hypot((x - 26) / 11, (z - 50) / 14) < 1 + 0.35 * noise.noise(Vector((math.atan2(z - 50, x - 26) * 2, 0, 0))):      # um rombo
                continue
            a = i * (nv + 1) + j; borda = h - z; fc.append((a, a + nv + 1, a + nv + 2, a + 1))
            junta_ = abs((x + 80) % 40 - 20) < 0.8 or abs((z + 4) % 34 - 17) < 0.8
            m.append('ceu_b' if borda < 2.4 else 'cobre_d' if borda < 5 + 3 * noise.noise(Vector((x * 0.2, 0, 0))) else 'ceu_e' if junta_ else 'ceu_m')
            fc.append((N1 + a, N1 + a + 1, N1 + a + nv + 2, N1 + a + nv + 1)); m.append('ceu_e')
    for i in range(nu):      # a beira, que tem grossura
        a = i * (nv + 1) + nv; fc.append((a, a + nv + 1, N1 + a + nv + 1, N1 + a)); m.append('ceu_b')
    malha(v, fc, m)
    for k in range(4):      # rebites ao longo das emendas
        x0 = -60 + k * 40
        for z in range(4, int(alto(x0)) - 6, 8):
            for d in (-3.4, 3.4):
                if math.hypot((x0 + d - 26) / 14, (z - 50) / 17) > 1:
                    bl(1.15, tuple(Vector(casca(x0 + d, z, -0.6))), 'ceu_c', seg=6)
    with grupo((0, 0, 0)):      # costelas que passam da casca, tortas
        for x, e in ((-60, 12), (-20, 20), (20, 16), (56, 10)):
            h = alto(x); pt = [casca(x, z, 7) for z in range(0, int(h), 10)] + [casca(x + e * 0.3, h + e * 0.6, 8), casca(x + e, h + e, 4)]
            pt = [p for p in pt if p[2] * 0.866 + p[1] * 0.5 < 114]; cv(pt, [2.8] * (len(pt) - 1) + [1.6], 'ceu_c', 7)
        for z in (30, 58):
            pt = [casca(x, z, 8) for x in range(-66, 62, 8) if alto(x) > z + 4]; cv(pt, [2.2] * len(pt), 'ceu_c', 6)
        for k in range(3):      # fios arrancados que saem do rombo
            cv(*suave([casca(24 + k * 3, 48, 4), casca(28 + k * 3, 44 - k * 4, -9), casca(24 + k * 7, 30 - k * 5, -12 - k), casca(28 + k * 6, 20 - k * 5, -10)], [1.3] * 4, 5), ('cobre_d', 'ceu_b', 'tapete')[k], 6)
    # um caco menor, fincado do lado
    malha([(-92, -20, -3), (-66, -28, -3), (-84, -22, 40), (-94, -14, 24), (-90, -14, -3), (-64, -22, -3), (-82, -17, 39)], [(0, 1, 2, 3), (4, 6, 5), (1, 5, 6, 2), (3, 2, 6), (0, 3, 6, 4)], ['ceu_m', 'ceu_e', 'ceu_b', 'ceu_b', 'ceu_e'], liso=False)
    for k in range(15):      # areia que derreteu e esfriou: vidro escuro em gotas
        a = r(rnd.uniform(190, 350)); q = rnd.uniform(0.75, 1.05); bl(rnd.uniform(2.6, 6.5), (math.cos(a) * 76 * q, -8 + math.sin(a) * 26 * q, 2.4), ('vidro_d', 'ceu_r')[k % 2], (1.5, 0.9, 0.55), 12)
    for x, y, rx, ry, h, mm, s in ((-52, 4, 44, 22, 21, 'po_c', 1), (10, -14, 62, 17, 13, 'po', 2), (62, 6, 34, 24, 22, 'po_c', 3), (-20, -22, 52, 13, 8, 'po_c', 4)):
        monte(x, y, rx, ry, h, mm, s)


@peca('fardo_povo')
def fardo_povo():
    """Os fardos do povo, sempre meio prontos para ir embora: três trouxas cintadas, um tapete enrolado, a chaleira pendurada e o odre."""
    rnd = random.Random(708)
    def trouxa(x, y, z, a, b, c, g, mm, me, fx):
        with grupo((x, y, z), (0, 0, r(g))):
            cx((a, b, c), (0, 0, c / 2), mm, min(a, b, c) * 0.32, dobra=2.2)
            if fx:      # faixa bordada
                cx((a * 1.012, b * 1.012, c * 0.17), (0, 0, c * 0.5), me, 2, dobra=0.8)
                for k in range(int(a / 9)):
                    cx((4.2, 1.2, 4.2), (-a / 2 + 9 + k * 9, -b * 0.506 - 0.6, c * 0.5), 'bord' if k % 2 else 'ocre', 0.2, (0, r(45), 0))
            for s in (-0.29, 0.29):      # cordas em volta, com nó
                p = [(s * a, -b / 2 - 1, c * 0.16), (s * a, -b / 2 - 1.4, c * 0.84), (s * a, -b * 0.3, c + 1.2), (s * a, b * 0.3, c + 1.2), (s * a, b / 2 + 1, c * 0.8)]
                cv(p, [1.7] * 5, 'corda', 7); bl(3.0, (s * a, -b / 2 - 2.2, c * 0.8), 'corda', (1.1, 0.7, 1), 10); cv([(s * a, -b / 2 - 3, c * 0.8), (s * a + 4, -b / 2 - 4, c * 0.62)], [1.2, 0.7], 'corda', 5)
            cv([(-a / 2 - 0.5, -b * 0.42, c * 0.27), (0, -b / 2 - 1.8, c * 0.25), (a / 2 + 0.5, -b * 0.42, c * 0.27)], [1.5] * 3, 'corda', 7)
            for k in range(9):      # vincos do pano apertado
                u = rnd.uniform(-0.42, 0.42) * a; cv([(u, -b / 2 - 0.2, c * rnd.uniform(0.7, 0.86)), (u + rnd.uniform(-2, 2), -b / 2 - 0.7, c * rnd.uniform(0.3, 0.5))], [0.9, 0.2], 'lona_de' if mm == 'bord_e' else me, 4)
    trouxa(-31, 2, 0, 58, 46, 48, 6, 'az', 'az_e', True); trouxa(32, 6, 0, 54, 44, 42, -7, 'bord_e', 'az_e', False); trouxa(-4, 6, 47, 64, 42, 40, -3, 'az_c', 'az_e', True)
    # o tapete enrolado por cima, e o rolinho de pano
    with grupo((-2, 8, 99), (0, r(4), r(5))):
        tb(12.5, 12.5, 92, (0, 0, 0), 'tapete', (0, r(90), 0), 24)
        for x in (-36, -30, 30, 36):
            tb(12.8, 12.8, 2.6, (x, 0, 0), 'ocre' if abs(x) > 33 else 'tapete_e', (0, r(90), 0), 24)
        for s in (-1, 1):
            for k in range(4):
                an(2.6 + k * 2.7, 0.8, (s * 46.2, 0, 0), ('tapete_e', 'ocre')[k % 2], (0, r(90), 0))
            for k in range(8):
                cv([(s * 46, -math.cos(k * 0.8) * 11.6, math.sin(k * 0.8) * 11.6), (s * 50, -math.cos(k * 0.8) * 12.4, math.sin(k * 0.8) * 12.4 - 1)], [0.8, 0.5], 'bord', 4)
            an(13, 1.6, (s * 17, 0, 0), 'corda', (0, r(90), 0))
    # penduricalhos de viagem
    cv([(17, -16, 88), (20, -22, 76)], [0.9, 0.9], 'corda', 5)
    with grupo((21, -25, 63)):
        bl(8.6, (0, 0, 0), 'cobre_d', (1, 1, 0.86), 22); tb(5, 4, 2.4, (0, 0, 7.4), 'latao_d', lados=16); bl(1.5, (0, 0, 9.6), 'latao_d', seg=8); cv([(7, 0, 0), (12, -1, 3), (14, -1, 8)], [2, 1.5, 1], 'cobre_d', 8); cv([(-7, 0, 5), (-6, 0, 13), (6, 0, 13), (7, 0, 5)], [0.9] * 4, 'ferro_d', 6)
    with grupo((-50, -28, 0)):
        bl(11.5, (0, 0, 11), 'couro', (1, 0.85, 1.15), 20); tb(4.6, 3.2, 8, (2, 0, 26), 'couro', (0, r(8), 0), 14); an(4, 1.2, (1.6, 0, 24), 'corda'); tb(3, 3, 3, (2.8, 0, 31), 'pau_e', lados=10); an(8, 1.3, (0, -9.4, 12), 'corda', (r(86), 0, 0))
    for k, (x, m1, g) in enumerate(((57, 'pau_m', 9), (63, 'pau_m', 13))):      # os paus da tenda, encostados
        cv([(x, -14 + k * 5, 0), (x - 16 + k * 4, 22, 122 - k * 9)], [3, 2.4], m1, 9)
    for k in range(3):
        an(6.4, 1.2, (50.6, 6, 62 + k * 2.4), 'corda', (0, r(-6), 0), (1.2, 1, 1))
    tira((-34, -18, 92), -6, 34, 13, 'az', 0.8, 1.6)      # a ponta de pano solta
    cx((40, 24, 7), (30, 0, 45), 'ocre', 2.8, (0, 0, r(-10)), 0.8)
    for x, y, rx, ry, h, mm, s in ((-20, -20, 56, 12, 6, 'po_c', 1), (38, -14, 40, 12, 7, 'po', 2)):
        monte(x, y, rx, ry, h, mm, s)


@peca('poco_seco')
def poco_seco():
    """O poço do lugar abandonado: a mesma pedra do outro, sem água. Dentro, só areia lisa, que ninguém pisou."""
    rnd = random.Random(67); RAIZ[0].scale = (1.6, 1.6, 1.6)
    for i in range(34):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(35, 50)
        if i % 3:      # parte da calçada sumiu embaixo da areia
            cx((rnd.uniform(7, 12), rnd.uniform(5, 9), 2.4), (math.cos(a) * q, math.sin(a) * q * 0.94, 0.6), rnd.choice(('pedra', 'pedra_escura', 'pedra')), 1.6, (0, 0, a), 0.8)
    for fila, (z, rr, n) in enumerate(((3.4, 31, 17), (10, 30, 16), (16.4, 30, 15))):
        for k in range(n):
            a = (k + fila * 0.5) / n * 6.283
            if fila == 2 and k in (12, 13):      # duas pedras caídas da beira
                continue
            cx((6.283 * rr / n - 0.6, 8.4 + rnd.uniform(-0.8, 0.8), 6.8), (math.cos(a) * rr, math.sin(a) * rr, z), ('pedra', 'pedra', 'pedra_escura', 'ruina')[(k * 3 + fila) % 4], 1.6, (0, 0, a + math.pi / 2), 0.7)
    cx((12, 8, 7), (17, -43, 3), 'pedra', 1.6, (r(12), r(8), r(30)), 0.7); cx((10, 8, 6), (-4, -45, 2), 'pedra_escura', 1.6, (0, r(-14), r(-16)), 0.7)
    n, v, f, m = 48, [], [], []      # a parede de dentro e a areia: lisa, com as ondas do vento em roda
    for j in range(25):
        t = j / 24
        for i in range(n):
            a = i / n * 6.283; v.append((math.cos(a) * 27 * t, math.sin(a) * 27 * t, 9.4 + 1.5 * t * t + 0.16 * math.sin(t * 27 + 0.8 * math.sin(a * 2)) * min(1, 4 * t)))
    for j in range(24):
        for i in range(n):
            a, b = j * n + i, j * n + (i + 1) % n; f.append((a, a + n, b + n, b)); m.append('po_c' if math.sin((j + 0.5) / 24 * 27 + 0.8 * math.sin(i / n * 12.57)) > -0.55 else 'po')
    malha(v, f, m); tb(27.4, 27.2, 6, (0, 0, 2), 'po', lados=48)
    for s in (-1, 1):
        cx((6, 6, 64), (36 * s, 0, 32), 'pau_m', 1, dobra=0.5); cx((9, 17, 6), (36 * s, 0, 3), 'pau_e', 1); cx((3.4, 3.4, 19), (31 * s, 0, 54), 'pau_e', 0.6, (0, r(40 * s), 0))
        for z in (12, 50):
            an(4.4, 0.8, (36 * s, 0, z), 'corda', esc=(1, 1, 1.6))
    tb(3, 3, 84, (0, 0, 46), 'pau_e', (0, r(90), 0), 10)      # o sarilho, com o resto da corda
    for k in range(4):
        an(4, 0.95, (-3 + k * 1.9, 0, 46), 'corda', (0, r(90), 0))
    cv(*suave([(3, -4, 46), (3.4, -4.4, 38), (2.4, -4.2, 31), (4, -4, 26)], [0.85] * 4, 4), 'corda', 6)
    for k in range(4):
        cv([(4, -4, 26.6), (3 + k * 0.9, -4.6, 22.6)], [0.5, 0.2], 'corda', 4)
    cv([(42, 0, 46), (46, 0, 46), (47, -7, 39), (52, -7.4, 39)], [1.3, 1.3, 1.2, 1.5], 'ferro_d', 7)
    # o telhado: ficaram os caibros, umas tábuas e a palha de um canto
    for s in (-1, 1):
        for k, x in enumerate((-40, -20, 0, 20, 40)):
            cv([(x, 0, 74), (x, s * 31, 52)], [1.7, 1.5], 'pau_e', 7)
        for k in range(4):
            c = (88, 88, 52, 30)[k] if s < 0 else 52 + k * 5; cx((c, 7.4, 1.8), (-(88 - c) / 2 * (1 if k % 2 else -1), s * (6 + k * 7.4), 71.6 - k * 5.2), ('pau', 'pau_m')[k % 2], 0.5, (r(-35 * s), 0, r(rnd.uniform(-1, 1))), 0.6)
    for j in range(4):
        for i in range(76):
            x = -45 + i * 90 / 75 + rnd.uniform(-0.8, 0.8); u = 33 - j * 8.6 + rnd.uniform(-1.4, 1.4)
            if x > -8 + 12 * math.sin(j * 2.1) - j * 3 + rnd.uniform(-5, 5) and not (x > 32 and j > 1):
                continue
            y0, y1 = -u, -max(0, u - 13)
            cv([(x, y1, 73.4 - (-y1) * 0.7 + j * 0.3 + 1.6), (x + rnd.uniform(-0.6, 0.6), (y0 + y1) / 2, 76 - (-(y0 + y1) / 2) * 0.7), (x + rnd.uniform(-1, 1), y0, 74.6 - u * 0.7)], [1.2, 1.5, 0.6], ('palha_t', 'palha_e', 'palha_t', 'galho')[(i * 3 + j) % 4], 5)
    tb(2.6, 2.4, 95, (0, 0, 75.6), 'galho', (0, r(90), 0), 9)
    for x in (-36, -12, 12, 36):
        an(3.4, 0.7, (x, 0, 75.6), 'corda', (0, r(90), 0))
    cx((34, 7, 1.8), (30, -41, 4), 'pau', 0.5, (r(10), r(6), r(-24)), 0.6)      # uma tábua que caiu
    with grupo((-30, -37, 5), (r(74), r(20), r(24))):      # o balde, tombado, com areia dentro
        tb(5, 6.4, 9.6, (0, 0, 0), 'pau_m', lados=14); tb(5.7, 5.7, 0.8, (0, 0, 4.7), 'po', lados=14)
        for q in (-3, 3.4):
            an(5.8 + q * 0.13, 0.6, (0, 0, q), 'ferro_dc')
    for x, y, rx, ry, h, mm, s in ((-38, -14, 24, 24, 9, 'po_c', 1), (40, 6, 20, 32, 11, 'po', 2), (14, -40, 34, 12, 4, 'po_c', 3), (0, 36, 44, 16, 10, 'po', 4), (30, -26, 18, 12, 11, 'po_c', 5)):
        monte(x, y, rx, ry, h, mm, s)


if __name__ == '__main__':
    P.main()
