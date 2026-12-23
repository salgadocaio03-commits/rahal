"""Rahal: as peças da Torre e do caminho até ela, nas duas versões, a pequena e a nítida.

    LINHAS=4 python3 fazer_nitido9.py casco_abrigo --amostras=11      # só uma
Nomes, tamanhos e pés estão em docs/design/2026-12-23-desenhos-torre.md: 1 unidade = 1 pixel da versão pequena.
A Torre por fora é um modelo só, visto por três janelas que se encostam (torre_1 embaixo, torre_2, torre_3) e mais o fogo por cima.
"""
import math
import random

import fazer_nitido8 as O
from mathutils import Vector, noise
from fazer_nitido8 import P, C, an, bl, cv, cx, fs, grupo, malha, monte, nos, peca, prancha, r, suave, tb, corrente, engrenagem

QUADROS = {'radio_velho': (130, 150, 65, 128), 'casco_abrigo': (620, 420, 310, 310), 'vagao_deitado': (580, 330, 290, 230), 'aterro_trem': (560, 540, 280, 360),
           'aterro_nicho': (560, 540, 280, 360), 'aterro_ponta': (560, 540, 280, 360), 'boca_cano': (440, 380, 220, 300), 'serra_sal': (800, 560, 400, 470), 'serra_sal2': (660, 420, 330, 350),
           'roda_fechada': (190, 260, 95, 215), 'roda_meio': (190, 260, 95, 215), 'roda_aberta': (190, 260, 95, 215), 'bomba_alta': (300, 430, 150, 350), 'bomba_baixa': (300, 430, 150, 350),
           'lousa': (230, 240, 115, 212), 'porta_voz': (300, 330, 150, 285), 'horta_torre': (330, 250, 165, 185), 'cama_turno': (240, 190, 120, 145), 'cama_mosteiro': (240, 190, 120, 145),
           'torre_1': (700, 620, 350, 450), 'torre_2': (700, 600, 350, 1050), 'torre_3': (700, 640, 350, 1690), 'torre_fogo1': (260, 300, 130, 1750), 'torre_fogo2': (260, 300, 130, 1750), 'torre_fogo3': (260, 300, 130, 1750)}
for _nome, _q in QUADROS.items():
    C.PECAS[_nome] = (None, *_q, 0, 1)
fs.COR.update({'to': '#43384a', 'to_e': '#30283a', 'to_f': '#1f1a28', 'to_c': '#5e5064', 'to_b': '#85748a', 'to_fer': '#7c4c3a', 'jan': '#ffb648', 'jan_e': '#d8742c', 'cob': '#a8663e', 'cob_c': '#d09058', 'cob_v': '#5e9a88',
               'cas': '#7a4a36', 'cas_e': '#54362e', 'cas_c': '#9c6444', 'cas_t': '#4e7c7a', 'cas_tc': '#74a09a', 'cas_i': '#4a3632', 'cas_if': '#33262a', 'vg': '#6e3a34', 'vg_e': '#50292a', 'vg_c': '#8e5040', 'cr': '#d6c49a', 'cr_e': '#ae9a74',
               'gr': '#8a7a70', 'gr_e': '#6a5c58', 'gr_c': '#a89888', 'gr_f': '#4a4044', 'sa': '#ece6dc', 'sa_c': '#fffaf0', 'sa_e': '#cfc8cc', 'sa_f': '#a8a2b4', 'sa_s': '#807a94', 'conc': '#8e8a84', 'conc_e': '#6c6868', 'conc_c': '#aeaaa0',
               'ag': '#4a90a4', 'ag_c': '#a4dce0', 'ag_e': '#2c6078', 'limo': '#6a8250', 'lou': '#2e4240', 'lou_e': '#243432', 'giz': '#dfe4d8', 'giz_e': '#8ea09a', 'cb': '#6c7e94', 'cb_e': '#4e5e76', 'cb_c': '#93a4b4', 'mr': '#6e4a7e', 'mr_e': '#4e345e', 'mr_c': '#93689e',
               'len': '#e2dac8', 'len_e': '#bcb2a4', 'hv': '#5c9048', 'hv_e': '#3e6a3a', 'hv_c': '#8cbc5c', 'tom': '#cc4632', 'tom_c': '#ec7c50', 'ter': '#4e3830', 'ter_c': '#6a4c3c', 'dial': '#f4dc94', 'mad': '#7e5434', 'mad_e': '#583a2a', 'mad_c': '#a4703e'})
fs.MANCHAS.update({'sa_m': (0.022, [(0.0, 'sa_e'), (0.33, 'sa'), (0.55, 'sa_c')]), 'to_m': (0.03, [(0.0, 'to_e'), (0.36, 'to'), (0.74, 'to_c')]), 'gr_m': (0.04, [(0.0, 'gr_e'), (0.38, 'gr'), (0.7, 'gr_c')]), 'conc_m': (0.04, [(0.0, 'conc_e'), (0.34, 'conc'), (0.72, 'conc_c')]),
                   'cob_m': (0.05, [(0.0, 'cob_v'), (0.34, 'cob'), (0.76, 'cob_c')]), 'mad_m': (0.05, [(0.0, 'mad_e'), (0.34, 'mad'), (0.76, 'mad_c')])})
fs.refaz_paleta()
no = lambda x, y, z=0.0, e=0.02: noise.noise(Vector((x * e, y * e, z)))
cel_ = lambda a, b, c=0.5: noise.cell(Vector((a + 0.5, b + 0.5, c)))


def brilha(m, q):
    n = fs.material(m).node_tree.nodes; b = n[fs.MATS[m]['n']['luz']]; b.inputs['Emission Color'].default_value = b.inputs['Base Color'].default_value; b.inputs['Emission Strength'].default_value = q


def casca(f, u0, u1, v0, v1, pu, pv, cel, liso=True):
    """Chapa curva: f(u, v, k) dá o ponto (k = relevo) e cel(u, v) dá (material, relevo) de cada pontinho, ou None onde está furado."""
    nu, nv = max(2, int((u1 - u0) / pu)), max(2, int((v1 - v0) / pv)); du, dv = (u1 - u0) / nu, (v1 - v0) / nv; vs, fc, mt = [], [], []
    for i in range(nu + 1):
        for j in range(nv + 1):
            u, v = u0 + i * du, v0 + j * dv; c = cel(u, v); vs.append(tuple(f(u, v, c[1] if c else 0)))
    for i in range(nu):
        for j in range(nv):
            c = cel(u0 + (i + 0.5) * du, v0 + (j + 0.5) * dv)
            if c:
                a = i * (nv + 1) + j; fc.append((a, a + nv + 1, a + nv + 2, a + 1)); mt.append(c[0])
    malha(vs, fc, mt, liso=liso)


def pedras(pts, rnd, q0, q1, mats=('gr_m', 'gr_e', 'gr_c')):
    for x, y, z in pts:
        q = rnd.uniform(q0, q1); cx((q * 1.35, q, q * 0.8), (x, y, z + q * 0.2), rnd.choice(mats), q * 0.14, (r(rnd.uniform(-25, 25)), r(rnd.uniform(-25, 25)), rnd.random() * 3), 0.7)


def cinza(x, y, rnd, q=1.0):      # fogueira apagada de quem parou antes
    monte(x, y, 24 * q, 17 * q, 4, 'fulig', 5)
    for k in range(9):
        a = k * 0.698; cx((11, 8, 8), (x + math.cos(a) * 25 * q, y + math.sin(a) * 20 * q, 3), 'gr_m', 1.4, (0, 0, a), 0.8)
    for k in range(4):
        prancha((x - 12 + k * 6, y - 8, 5), (x + 8 - k * 5, y + 9, 7), 3.6, 3.6, ('to_f', 'pau_e')[k % 2])


def rolo(x, y, m, m2, gira=0, L=62):      # manta enrolada
    with grupo((x, y, 9), (0, 0, r(gira))):
        tb(9.5, 9.5, L, (0, 0, 0), m, (0, r(90), 0), 20)
        for s in (-1, 1):
            an(9.7, 1.3, (s * L * 0.28, 0, 0), 'corda', (0, r(90), 0))
            for q in (3, 6):
                an(q, 0.8, (s * L / 2, 0, 0), m2, (0, r(90), 0))


# ---------- o rádio ----------
@peca('radio_velho')
def radio_velho():
    """Rádio de válvula em cima de um caixote: madeira arredondada, pano na frente, mostrador aceso, fio de antena torto."""
    rnd = random.Random(901); brilha('dial', 0.7)
    P.caixote(0, 4, 0, 50, 4, 'mad', 'mad_e')
    with grupo((0, 2, 53), (0, 0, r(-5))):
        for x in (-28, 28):
            cx((7, 26, 4), (x, 0, 1), 'mad_e', 1)
        n = 16; W, H, D = 38, 46, 15; arco = [(-W, 3)] + [(-W * math.cos(k / n * math.pi) if 0 < k < n else W * (-1 if k == 0 else 1), 22 + (H - 22) * math.sin(k / n * math.pi) ** 0.6) for k in range(n + 1)] + [(W, 3)]
        m = len(arco); vs = [(x, y, z) for y in (-D, D) for x, z in arco]
        malha(vs, [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(k, (k + 1) % m, m + (k + 1) % m, m + k) for k in range(m)], 'mad_m', liso=False)
        cv([(x, -D, z) for x, z in arco], [1.7] * m, 'mad_c', 7); cv([(x, D, z) for x, z in arco], [1.4] * m, 'mad_e', 6)
        cx((W * 2 + 3, D * 2 + 3, 4), (0, 0, 4), 'mad_e', 1)
        tb(15, 15, 1.6, (-16, -D - 0.6, 26), 'pau_e', (r(90), 0, 0), 28)      # o pano do alto-falante, com um remendo
        for k in range(7):
            z = 15 + k * 3.7; q = math.sqrt(max(0, 14 ** 2 - (z - 26) ** 2)); cx((q * 2, 1.4, 2), (-16, -D - 1.6, z), ('len_e', 'cr')[k % 2], 0.4)
        an(15.4, 1.5, (-16, -D - 1.4, 26), 'lt', (r(90), 0, 0)); cx((8, 1, 6), (-10, -D - 2.8, 20), 'azo', 0.3, (0, r(18), 0))
        cx((30, 2, 13), (17, -D - 0.8, 31), 'lt_e', 1); cx((26, 2, 9.4), (17, -D - 1.8, 31), 'dial', 0.8)
        for k in range(7):
            cx((0.9, 1, 3 if k % 2 else 5), (7 + k * 3.4, -D - 3, 32), 'mad_e', 0.1)
        cx((1.4, 1.2, 9), (21, -D - 3.4, 31), 'ver_f', 0.2)      # o ponteiro
        for x, q in ((8, 4.4), (18, 3), (27, 4.4)):
            tb(q, q * 0.8, 5, (x, -D - 3, 14), 'fulig', (r(90), 0, 0), 16); cx((1, 1, q * 1.4), (x, -D - 6, 14.6), 'lt_c', 0.1, (0, r(30 * x), 0))
        cv(*suave([(28, 6, 40), (31, 7, 56), (26, 8, 68), (34, 8, 80)], [0.9, 0.8, 0.8, 0.7], 5), 'fer_c', 6); bl(2, (34, 8, 80), 'lt_c', seg=8)
        cv(*suave([(-34, 10, 10), (-44, 0, -6), (-38, -20, -30), (-46, -22, -50)], [1.1] * 4, 6), 'fulig', 6)


# ---------- os abrigos ----------
@peca('casco_abrigo')
def casco_abrigo():
    """Meia proa tombada, com a barriga virada para o vento. Por dentro, cavernas, fogueira apagada e riscos de quem esperou."""
    rnd = random.Random(911); X0, X1 = -235, 250
    def raio(x):
        t = max(0, (x + 40) / (X1 + 40)); return max(4, (1 - t ** 2.2) * 165), max(8, (1 - t ** 3) * 232 + 14)
    def f(x, a, k):
        ry, rz = raio(x); g = r(a); return (x + 0.10 * rz * math.sin(g), 60 + (ry - k) * math.cos(g) * 0.9, (rz - k) * math.sin(g) ** 0.9 if g > 0 else 0)
    rasgo = lambda a: X0 + 26 * cel_(int(a // 11), 3) + 14 * no(a, 0, 3, 0.08) + 22 * math.sin(a * 0.05)
    furos = [(-120, 58, 26, 8), (40, 40, 18, 7), (128, 66, 22, 6)]
    def furo(x, a):
        return any(((x - fx) / fw) ** 2 + ((a - fa) / fh) ** 2 < 1 + 0.6 * no(x, a, 2, 0.12) for fx, fa, fw, fh in furos)
    def dentro(x, a):
        if x < rasgo(a) or furo(x, a) or a > 86 + 3 * no(x, 0, 1, 0.05):
            return None
        junta = a % 11 < 0.8 or (x + 60 * (int(a // 11) % 2)) % 120 < 2; t = no(x, a * 3, 4, 0.02) + 0.3 * no(x, a * 3, 5, 0.1)
        return ('cas_if' if junta or t < -0.28 else 'cas_i' if t < 0.25 else 'cas_e'), (1.6 if junta else 0)
    def fora(x, a):
        c = dentro(x, a)
        if not c:
            return None
        t = no(x, a * 3, 8, 0.013) + 0.35 * no(x, a * 3, 9, 0.06); return ('cas_t' if t > 0.16 else 'cas_tc' if t > 0.12 else 'cas_c' if t > 0.02 else 'cas' if t > -0.25 else 'cas_e'), (-9 if a % 11 > 1 else -7.4)
    casca(f, X0, X1, 0, 90, 2.4, 0.9, dentro); casca(f, X0, X1, 34, 90, 2.4, 0.9, fora)
    for x in range(-205, 230, 41):      # cavernas
        a0 = 0; pts = [f(x, a, 5) for a in range(0, 85, 6) if x > rasgo(a) + 4]
        if len(pts) > 3:
            cv(pts, [5.4] * len(pts), 'cas_c', 7); cv([(p[0] - 3, p[1] - 4, p[2]) for p in pts], [1.6] * len(pts), 'cas_tc' if x % 3 == 0 else 'cas', 5)
    for a in (28, 60):
        pts = [f(x, a, 8) for x in range(int(rasgo(a)) + 12, 215, 14)]; cv(pts, [3.4] * len(pts), 'cas', 7)
    be = [f(x, 86, -4) for x in range(int(rasgo(86)) + 4, 246, 8)]; cv(be, [4.6] * len(be), 'cas_e', 8)      # a borda
    for i, p in enumerate(be[2::5]):
        cv([(p[0], p[1] - 3, p[2] + 2), (p[0] + 2, p[1] - 5, p[2] + 14 + 6 * cel_(i, 1))], [1.8, 1.4], 'cas', 6)
    for x in range(-190, 210, 13):
        for a in (22, 44, 66):
            if x > rasgo(a) + 6 and not furo(x, a):
                bl(1.3, f(x, a + 1.8, 1.5), 'cas_c', seg=6)
    cv(*suave([f(X1 - 6, 2, 0), f(X1 - 2, 30, -4), f(X1, 60, -5), f(X1 + 4, 88, -8)], [7, 7, 6.5, 8], 6), 'cas_e', 10)      # a quilha da proa
    # remendo de lona e corda, a âncora encostada, areia soprada
    p, q = f(-175, 74, -6), f(-95, 78, -6)
    def lona(u, v, k):
        a = Vector(p).lerp(Vector(q), u); return (a.x + 6 * math.sin(v * 9 + u * 4), a.y - 26 * v - 7 * math.sin(u * 14) * v, a.z + 4 - 78 * v ** 1.15 - 10 * math.sin(u * math.pi) * (1 - v))
    casca(lona, 0, 1, 0, 1, 0.03, 0.04, lambda u, v: None if v > 0.86 + 0.13 * cel_(int(u * 9), 2) else (('cr' if int(u * 6) % 2 else 'cr_e'), 0))
    for u in (0, 0.33, 0.66, 1):
        c = lona(u, 0.03, 0); cv([(c[0] - 3, c[1] - 4, c[2] - 3), (c[0], c[1] - 5, c[2] + 2), (c[0] + 3, c[1] - 4, c[2] - 3)], [1.3] * 3, 'corda', 6)
    monte(50, 100, 215, 80, 22, 'areia', 3); monte(222, 40, 66, 46, 22, 'areia', 4); monte(-215, 90, 66, 60, 16, 'areia', 6)
    cinza(-10, -36, rnd); rolo(92, 6, 'mr', 'mr_c', 8); rolo(-104, 24, 'cr_e', 'cr', -14, 52)
    for k in range(3):      # riscos dos dias, no casco
        for j in range(4 if k < 2 else 2):
            a, b = f(120 + k * 25 + j * 4, 20, 3), f(121 + k * 25 + j * 4, 30, 3); cv([a, b], [0.9, 0.7], 'giz', 4)
        if k < 2:
            cv([f(117 + k * 25, 22, 4), f(136 + k * 25, 28, 4)], [0.9, 0.7], 'giz', 4)
    tb(6, 7, 13, (36, -22, 7), 'lt_e', lados=16); an(6, 1, (36, -22, 14), 'lt_c'); cv([(-60, -44, 2), (-30, -60, 2)], [2.4, 2], 'pau', 7)
    pedras([(rnd.uniform(-230, 200), rnd.uniform(-70, -40), 0) for _ in range(9)], rnd, 5, 10, ('cas', 'cas_e', 'gr_m'))


@peca('vagao_deitado')
def vagao_deitado():
    """Vagão caído de lado: as rodas viradas para cá, as janelas viradas para o céu. Entre os dois jogos de rodas, um toldo e uma cama."""
    rnd = random.Random(919); L, W, Hh = 236, 122, 70      # meio comprimento, altura no chão (a largura do vagão) e meia fundura
    def tampo(x, y, k):
        return (x, y, W + k + 2.5 * no(x, y, 3, 0.02) + 5 * math.sin((x + L) / (2 * L) * math.pi) * -0.6)
    JX = [-190 + 47.5 * k for k in range(9)]
    def cima(x, y):
        for k, jx in enumerate(JX):
            if abs(x - jx) < 15 and -22 < y < 34:
                if abs(x - jx) > 12.5 or y < -19 or y > 31:
                    return 'cr', 1.6
                q = cel_(k, 2); return ('escuro' if q < 0.45 or (q < 0.7 and no(x, y, k, 0.09) > 0) else 'areia' if q > 0.86 else 'vd_c' if (x - y * 0.6) % 26 < 4 else 'vd_e'), -5
        t = no(x, y, 4, 0.017) + 0.4 * no(x, y, 6, 0.07)
        if 44 < y < 50 or -36 < y < -31:
            return ('cr_e' if t > -0.15 else 'cas'), 0.8
        if t < -0.24:
            return ('cas_c' if t > -0.3 else 'cas'), -0.6
        return ('vg_e' if (x % 30) < 1.4 else 'vg_c' if t > 0.3 else 'vg'), 0
    casca(tampo, -L, L, -Hh, Hh, 1.8, 1.8, cima, liso=False)
    cx((2 * L - 2, 2 * Hh - 4, W - 6), (0, 1, W / 2 - 4), 'vg_e', 1)      # corpo
    # o assoalho, que virou parede: tábuas, vigas de ferro
    for k in range(11):
        z = 6 + k * 10.8; cx((2 * L - 4, 4, 9.8), (0, -Hh - 1, z), ('pau_e', 'pau', 'pau_e', 'pau_m')[k % 4], 0.6, (0, 0, 0), 0.4)
    for z in (24, 94):
        cx((2 * L + 10, 11, 9), (0, -Hh - 7, z), 'fer_m', 1); cx((2 * L + 10, 3, 12), (0, -Hh - 13, z), 'fer', 0.6)
    for x in range(-210, 220, 70):
        cx((8, 8, W - 14), (x, -Hh - 6, W / 2), 'fer_e', 0.8)
        for z in (24, 94):
            bl(2, (x, -Hh - 15, z), 'fer_c', seg=6)
    for sx in (-150, 150):      # os dois jogos de rodas
        with grupo((sx, -Hh - 26, 59), (0, r(2 if sx < 0 else -3), 0)):
            for z in (-38, 38):
                cx((128, 9, 9), (0, 0, z), 'fer_m', 1.4); cx((30, 13, 15), (0, -2, z), 'fer_e', 1.5)
                for k in range(5):
                    an(6.4, 1.8, (-10 + k * 5, -3, z), 'fer_c', (0, r(90), 0))      # a mola
            cx((26, 14, 74), (0, 2, 0), 'fer_e', 2); tb(12, 12, 10, (0, -7, 0), 'fer_m', (r(90), 0, 0), 20)
            for x in (-44, 44):
                cv([(x, -1, -52), (x, -1, 52)], [4.4, 4.4], 'fer_c', 10)
                for z in (-30, 30):      # roda de trem: aba, sola, raios
                    with grupo((x, -1, z), (0, 0, 0)):
                        tb(31, 31, 3, (0, 0, -3 if z > 0 else 3), 'fer_m', lados=36); tb(27, 27, 9, (0, 0, 0), 'fer', lados=36); an(27, 1.2, (0, 0, 4.6), 'fer_c'); tb(8, 7, 14, (0, 0, 0), 'fer_m', lados=16)
    for s in (-1, 1):      # para-choques e engate nas pontas
        cx((7, 2 * Hh, W - 8), (s * (L + 1), 0, W / 2 - 2), 'vg', 1.4)
        for z in (30, 90):
            tb(4, 4, 15, (s * (L + 9), -Hh + 18, z), 'fer_c', (0, r(90), 0), 12); tb(12, 12, 4, (s * (L + 17), -Hh + 18, z), 'fer_m', (0, r(90), 0), 22)
    # o toldo de quem parou: pano entre as rodas, preso em pedras
    def toldo(u, v, k):
        x = -76 + 152 * u; return (x + 5 * math.sin(v * 5) * (u - 0.5) * 2, -Hh - 20 - 74 * v, 112 - 34 * v - 13 * math.sin(u * math.pi) * (0.35 + 0.65 * v) + 2.5 * math.sin(u * 22) * v)
    casca(toldo, 0, 1, 0, 1, 0.012, 0.03, lambda u, v: None if v > 0.93 + 0.07 * cel_(int(u * 17), 4) or (abs(u - 0.7) < 0.035 and abs(v - 0.5) < 0.09) else (('mr' if int(u * 8) % 2 else 'cr_e'), 0))
    for s, u in ((-1, 0.02), (1, 0.98)):
        c = toldo(u, 0.92, 0); prancha((c[0] + s * 3, c[1] - 1, 0), (c[0], c[1], c[2] + 7), 4.6, 4.6, 'pau'); cv([(c[0], c[1], c[2] + 3), (c[0] + s * 26, c[1] - 20, 2)], [0.9, 0.9], 'corda', 5); pedras([(c[0] + s * 27, c[1] - 21, 0)], rnd, 9, 11)
    cx((92, 30, 7), (-14, -Hh - 40, 4), 'len_e', 3, (0, 0, r(2)), 0.8); cx((52, 32, 5), (8, -Hh - 40, 9), 'cb', 2.4, (0, 0, r(2)), 1); cx((20, 24, 7), (-48, -Hh - 40, 10), 'len', 3, (0, 0, r(5)))
    tb(5, 6, 12, (52, -Hh - 44, 6), 'lt', lados=14); cv([(48, -Hh - 44, 12), (52, -Hh - 44, 20), (56, -Hh - 44, 12)], [0.8] * 3, 'fer_c', 5)
    cinza(20, -Hh - 104, rnd, 0.8)
    monte(-226, -46, 46, 48, 24, 'areia', 10); monte(228, -34, 42, 50, 18, 'areia', 12)
    for k in range(5):
        cx((rnd.uniform(16, 40), 5, 3), (rnd.choice((-1, 1)) * rnd.uniform(100, 230), -Hh - rnd.uniform(62, 92), 2), ('vg', 'pau_e')[k % 2], 0.4, (0, 0, rnd.random() * 3), 0.6)


# ---------- o aterro do trem ----------
def aterro(tipo):
    """Um lance do aterro. A linha desce para a direita: cada lance encosta no outro andando 150 para a direita e 240 para baixo na tela."""
    rnd = random.Random({'meio': 931, 'nicho': 932, 'ponta': 933}[tipo]); d = Vector((150, -480, 0)); LD = d.length; d /= LD; n = Vector((-d.y, d.x, 0)) * -1      # n aponta para a esquerda da tela
    if n.x > 0:
        n = -n
    H, W, B = 92, 118, 34; T0, T1 = -LD * 0.5 - 100, LD * 0.5 + 100 if tipo != 'ponta' else LD * 0.30
    def alt(t, w):
        w2 = abs(w + 10 * no(t, w, 1, 0.012)); h = H * min(1, max(0, (W - w2) / (W - B))) ** 0.92
        ponta = min(1, max(0, (t - T0) / 110)); fim = min(1, max(0, (T1 - t) / (110 if tipo != 'ponta' else 130))); h *= ponta ** 0.8 * fim ** 0.8
        return h + (3.2 * no(t, w, 2, 0.07) + 1.6 * no(t, w, 3, 0.2)) * (h > 4)
    ni = lambda t, w: tipo == 'nicho' and abs(t - 0) < 74 and w > 26      # o nicho, cavado no lado da esquerda
    def f(t, w, k):
        z = alt(t, w)
        if ni(t, w):
            z = min(z, 3)
        p = d * t + n * w; return (p.x, p.y, z + k)
    def cel(t, w):
        z = alt(t, w)
        if (z < 2.5 and not ni(t, w)) or (ni(t, w) and w > 104 + 26 * no(t, w, 6, 0.04)):
            return None
        if ni(t, w):
            return ('gr_f' if w < 34 else 'gr_e'), 0
        if abs(w) < B - 4 and no(t, w, 7, 0.03) > -0.12:
            return ('gr_c' if no(t, w, 8, 0.09) > 0.1 else 'gr'), 0
        p = d * t + n * w; q = cel_(int(p.x // 7), int((p.y * 0.5 + z * 0.866) // 6), 1.5); a = no(t, w, 9, 0.018)
        if z < 26 + 26 * a:
            return ('areia' if no(t, w, 4, 0.05) > -0.2 else 'gr_c'), 2
        return ('gr_e' if q < 0.34 else 'gr' if q < 0.74 else 'gr_c'), 3 * q
    casca(f, T0, T1, -W - 14, W + 14, 2.6, 2.4, cel, liso=False)
    pts = []
    for k in range(150):
        t = rnd.uniform(T0 + 20, T1 - 10); s = rnd.choice((-1, 1)); w = s * (B + (W - B) * rnd.random() ** 0.8)
        if not ni(t, w) and not (tipo == 'nicho' and abs(t) < 80 and w > 18):
            p = f(t, w, 0); pts.append(p)
    pedras(pts, rnd, 7, 17)
    ang = math.atan2(d.y, d.x)
    for k in range(-7, 8):      # dormentes que ficaram, podres; trilho nenhum
        t = k * 46 + 12
        if t > T1 - (90 if tipo == 'ponta' else 30) or t < T0 + 40 or cel_(k + 20, 5) < 0.28:
            continue
        p = f(t, 0, 0); L = 66 if cel_(k + 20, 8) > 0.35 else 38
        with grupo((p[0], p[1], p[2] + 3), (0, 0, ang + r(90 + rnd.uniform(-9, 9)))):
            cx((L, 15, 8), (0, 0, 0), 'pau_m', 1.4, (0, r(rnd.uniform(-2, 2)), 0), 1)
            for x in (-20, 20):
                if abs(x) < L / 2 - 4:
                    cx((9, 11, 1.6), (x, 0, 4.6), 'fer_m', 0.3)
    if tipo == 'nicho':
        for s in (-1, 1):
            p = d * (s * 70) + n * 58; prancha((p.x, p.y, 0), (p.x, p.y, 86), 10, 10, 'pau_m')
    if tipo == 'nicho':      # parede de pedra encaixada, viga, pano e o que deixaram
        for s in (-1, 1):
            for j in range(7):
                for i in range(6):
                    p = d * (s * 76) + n * (30 + i * 13 + (j % 2) * 5); h = alt(s * 80, 30 + i * 13)
                    if j * 11 < h - 2:
                        cx((14, 15, 11.4), (p.x, p.y, 5 + j * 11), rnd.choice(('gr_m', 'gr_c', 'gr_e')), 1.8, (0, 0, ang + r(rnd.uniform(-8, 8))), 0.8)
        for j in range(8):
            for i in range(12):
                p = d * (-70 + i * 13 + (j % 2) * 6) + n * 28; cx((14, 11, 11.4), (p.x, p.y, 5 + j * 11), rnd.choice(('gr_e', 'gr_f', 'gr_e', 'gr')), 1.6, (0, 0, ang + r(rnd.uniform(-5, 5))), 0.8)
        for w, z in ((32, 92), (56, 84)):
            a, b = d * -86 + n * w, d * 86 + n * w; prancha((a.x, a.y, z), (b.x, b.y, z), 10, 8, 'pau_m')
        for k in range(12):
            a = d * (-74 + k * 13.4) + n * 24; b = d * (-74 + k * 13.4 + rnd.uniform(-3, 3)) + n * (48 + 18 * cel_(k, 3)); prancha((a.x, a.y, 99), (b.x, b.y, 91), 14, 3, ('pau', 'pau_c', 'pau_e')[k % 3])
        p = n * 86 + d * -34; rolo(p.x, p.y, 'cb', 'cb_c', 100, 48); p = n * 100 + d * 16; cinza(p.x, p.y, rnd, 0.66)
        p = d * 52 + n * 92; tb(5.6, 6.4, 13, (p.x, p.y, 7), 'azo', lados=14)
    if tipo == 'ponta':      # onde a linha acabou: carrinho de mão largado, pilha de dormentes novos, estaca com pano
        p = d * (T1 + 26)
        for j in range(3):
            for i in range(4 - j):
                cx((74, 14, 11), (p.x + 62, p.y + 34 + (i + j * 0.5) * 16, 6 + j * 11.4), ('pau_m', 'pau_c', 'pau')[(i + j) % 3], 1.4, (0, 0, r(rnd.uniform(-4, 4))), 0.8)
        with grupo((p.x - 64, p.y + 24, 0), (0, 0, r(24))):
            an(12, 3, (0, -26, 14), 'fer_m', (0, r(90), 0)); tb(3, 3, 8, (0, -26, 14), 'fer_c', (0, r(90), 0), 10)
            for s in (-1, 1):
                prancha((s * 5, -26, 14), (s * 15, 46, 27), 4, 4, 'pau'); prancha((s * 13, 16, 22), (s * 15, 18, 0), 3.6, 3.6, 'fer')
            malha([(-13, -18, 18), (13, -18, 18), (15, 22, 22), (-15, 22, 22), (-21, -27, 40), (21, -27, 40), (22, 28, 40), (-22, 28, 40)], [(0, 1, 2, 3), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'cas_c', liso=False)
            pedras([(rnd.uniform(-13, 13), rnd.uniform(-18, 20), 34) for _ in range(16)], rnd, 9, 14)
        prancha((p.x + 2, p.y - 26, 0), (p.x + 4, p.y - 26, 84), 5, 5, 'pau')
        casca(lambda u, v, k: (p.x + 6 + 34 * u, p.y - 28 + 4 * math.sin(u * 7), 80 - 20 * v - 9 * u * u + 2 * math.sin(u * 9)), 0, 1, 0, 1, 0.07, 0.12, lambda u, v: None if u > 0.8 + 0.2 * cel_(int(v * 4), 6) else ('ver_f', 0))


@peca('aterro_trem')
def aterro_trem(): aterro('meio')


@peca('aterro_nicho')
def aterro_nicho(): aterro('nicho')


@peca('aterro_ponta')
def aterro_ponta(): aterro('ponta')


# ---------- a boca do cano ----------
@peca('boca_cano')
def boca_cano():
    """Por onde a água ia embora: um cano em que cabe gente em pé, a grade torcida e um fio d'água que ainda corre."""
    rnd = random.Random(941); R0, ZC = 96, 88
    def anel(q0, q1, y, m, n=56):
        malha([(math.cos(k / n * 6.2832) * q, y, ZC + math.sin(k / n * 6.2832) * q) for q in (q0, q1) for k in range(n)], [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], m)
    with grupo((0, 0, 0), (0, 0, r(-9))):
        f = lambda a, y, k: (math.cos(r(a)) * (R0 + k), y, ZC + math.sin(r(a)) * (R0 + k))
        def fora(a, y):
            t = no(a * 1.6, y, 2, 0.02) + 0.35 * no(a * 1.6, y, 3, 0.09)
            if (y + 70) % 92 < 15:
                return ('to_c' if t > 0 else 'to'), 6
            return ('cas_c' if t > 0.28 else 'cas' if t > 0.02 else 'to' if t > -0.3 else 'to_e'), 0
        casca(f, -15, 195, -70, 176, 1.6, 2.4, fora)
        for y in (-62, 30, 122):
            for a in range(0, 181, 12):
                bl(2.4, f(a, y, 7), 'to_b', seg=7)
        fi = lambda a, y, k: (math.cos(r(a)) * (R0 - 11 - k), y, ZC + math.sin(r(a)) * (R0 - 11 - k))
        casca(fi, 0, 360, -72, 66, 3, 4, lambda a, y: ('escuro' if y > 34 + 20 * no(a, y, 1, 0.03) else 'fundo2' if y > -20 + 12 * no(a, y, 2, 0.05) else 'fundo1', 0))
        malha([(math.cos(k / 40 * 6.283) * 90, 66, ZC + math.sin(k / 40 * 6.283) * 90) for k in range(40)], [tuple(range(40))], 'escuro')
        anel(R0 - 12, R0 + 9, -73, 'to_m'); cv([(math.cos(k / 48 * 6.2832) * (R0 + 8), -74, ZC + math.sin(k / 48 * 6.2832) * (R0 + 8)) for k in range(49)], [3.2] * 49, 'to_c', 8); cv([(math.cos(k / 48 * 6.2832) * (R0 - 12), -74, ZC + math.sin(k / 48 * 6.2832) * (R0 - 12)) for k in range(49)], [2.6] * 49, 'to_b', 7)
        for k in range(22):
            a = k / 22 * 6.2832 + 0.1; tb(3, 3, 4, (math.cos(a) * (R0 - 1), -76, ZC + math.sin(a) * (R0 - 1)), 'cas_c', (r(90), 0, 0), 6)
        for k in range(7):      # a grade: inteira à direita, torcida à esquerda, onde se passa
            x = -66 + k * 22; h = math.sqrt(84 ** 2 - x * x)
            if x > 0:
                cv([(x, -66, ZC - h), (x, -66, ZC + h)], [3.4, 3.4], 'fer_m', 8)
            else:
                cv(*suave([(x, -66, ZC + h), (x - 4, -74, ZC + h * 0.55), (x - 14 - k * 3, -98 - 5 * k, ZC + h * 0.22 + 12 * (k % 2))], [3.4, 3.3, 2.6], 6), 'fer_m', 8); cv([(x, -66, ZC - h), (x - 5, -70, ZC - h + 14 + 6 * (k % 3))], [3.4, 2.6], 'fer_m', 8)
        for z in (-34, 30):
            cx((82 - abs(z) * 0.2, 5, 6), (40, -66, ZC + z), 'fer_m', 0.8)
        # água parada no fundo e o fio que sai
        malha([(-52, -73, 21), (52, -73, 21), (52, 60, 21), (-52, 60, 21)], [(0, 1, 2, 3)], 'ag_e')
        casca(lambda u, v, k: (12 * (u - 0.5) * 2 * (1 + 0.5 * v) + 4 * math.sin(v * 6), -76 - 14 * math.sin(v * 1.57) , 21 - 20 * v * v), 0, 1, 0, 1, 0.1, 0.08, lambda u, v: (('ag_c' if int(u * 9 + v * 3) % 3 == 0 else 'ag'), 0))
        for k in range(16):
            x = rnd.uniform(-60, 60); q = rnd.uniform(3, 7); a = math.asin(min(1, max(-1, x / 90))); bl(q, (math.sin(a) * (R0 - 3), -75, ZC - math.cos(a) * (R0 - 3)), ('limo', 'hv_e')[k % 2], (1.3, 0.5, 0.8), 8)
    # a poça e a areia que engole o cano
    monte(14, 178, 186, 96, 214, 'areia', 25); monte(-60, 170, 120, 80, 150, 'areia', 27); monte(96, 172, 110, 80, 160, 'areia', 28); monte(-120, 80, 84, 120, 104, 'areia', 21); monte(124, 86, 84, 120, 118, 'areia', 22); monte(-104, -48, 60, 40, 24, 'areia', 23); monte(116, -44, 58, 44, 30, 'areia', 24)
    poca = lambda q, z, m: malha([(-4 + math.cos(k / 30 * 6.283) * 66 * q * (1 + 0.18 * math.sin(k * 0.9)), -112 + math.sin(k / 30 * 6.283) * 34 * q * (1 + 0.14 * math.cos(k * 1.3)), z) for k in range(30)], [tuple(range(30))], m)
    poca(1.12, 1.0, 'ter_c'); poca(1, 1.5, 'ag_e'); poca(0.86, 1.9, 'ag'); cv([(-34, -104, 2.4), (-8, -100, 2.4), (18, -103, 2.4)], [0.6, 1.1, 0.4], 'ag_c', 5); cv([(-10, -122, 2.4), (14, -125, 2.4), (30, -122, 2.4)], [0.4, 1, 0.4], 'ag_c', 5)
    for x, y in ((-72, -122), (62, -118), (72, -98), (-70, -92)):
        P.tufo(x, y, 20, 9, rnd, 3, ('hv', 'hv_c', 'hv_e'))
    pedras([(rnd.choice((-1, 1)) * rnd.uniform(74, 130), rnd.uniform(-130, -78), 0) for _ in range(10)], rnd, 6, 13)


# ---------- a serra de sal ----------
def serra(picos, W, Dp, sem, base=150):
    """O sal que a Torre cospe, empilhado há duzentos anos: camadas, crista cortada pelo vento, escorridos."""
    def alt(x, y):
        h = 0
        for px, py, q, g in picos:
            dx, dy = (x - px) / q, (y - py) / (q * 0.62); a = math.atan2(dy, dx); dist = math.hypot(dx, dy) * (1 + 0.13 * math.sin(a * 5 + px) + 0.08 * math.sin(a * 9 + py)); h = max(h, g * max(0, 1 - dist) ** 1.18)
        beira = min(1, max(0, (1 - max(abs(x) / W, abs(y) / Dp)) * 9)); c = 1 - abs(no(x, y * 1.4, sem, 0.013)) * 2; h = h * (0.86 + 0.2 * c) + 9 * no(x, y, sem + 4, 0.035) * min(1, h / 40)
        h += 5 * no(x, y, sem + 5, 0.08) * min(1, h / 60); return max(0, h) * beira
    casca(lambda x, y, k: (x, y, alt(x, y)), -W, W, -Dp, Dp, 2.8, 1.5, lambda x, y: ('sa_m', 0) if alt(x, y) > 5 else None)
    for k in range(int(W / 11)):      # o sal soprado que encosta no pé: esconde o corte e se perde no chão
        x = -W + 14 + k * 22 - 0.0; y = next((v for v in range(-int(Dp), 0, 3) if alt(x, v) > 5), None)
        if y is not None:
            monte(x, y + 14, 34, 24, 15 + 9 * cel_(k, 3), ('sa_m', 'sa_c', 'sa_m')[k % 3], k + 2)
    rnd = random.Random(sem)
    for k in range(70):
        x, y = rnd.uniform(-W, W) * 0.9, -Dp * rnd.uniform(0.35, 0.95); z = alt(x, y)
        if 1 < z < 60:
            q = rnd.uniform(6, 19); cx((q * 1.3, q, q), (x, y, z + q * 0.15), ('sa', 'sa_c', 'sa_e')[k % 3], q * 0.12, (r(rnd.uniform(-28, 28)), r(rnd.uniform(-28, 28)), rnd.random() * 3), 0.4)
    return alt


@peca('serra_sal')
def serra_sal(): serra([(-60, 40, 282, 470), (150, 10, 194, 320), (-232, 0, 122, 180), (40, -60, 130, 140), (264, -20, 94, 120), (-150, -50, 110, 110)], 372, 165, 3)


@peca('serra_sal2')
def serra_sal2(): serra([(80, 20, 196, 300), (-120, 10, 162, 210), (-20, -40, 120, 120), (214, -20, 78, 90)], 302, 130, 11)


# ---------- as dez rodas ----------
def roda(estado):
    """Um registro da Torre. estado 0: fechado (a haste recolhida, sal seco em volta), 1: no meio da volta, 2: aberto (a haste para fora, tudo molhado)."""
    rnd = random.Random(951); sobe = (4, 20, 36)[estado]; Z = 128
    cx((96, 62, 8), (0, 0, 4), 'to_m', 1.6, dobra=0.3)
    for x in (-40, 40):
        for y in (-24, 24):
            tb(3.4, 3.4, 4, (x, y, 9), 'to_b', lados=6)
    tb(25, 25, 128, (0, 16, 44), 'cob_m', (0, r(90), 0), 32)      # o cano que passa
    for x in (-58, -36, 36, 58):
        an(26, 3.6, (x, 16, 44), 'to_c', (0, r(90), 0))
        for k in range(8):
            a = k * 0.785; bl(2, (x + (3 if x > 0 else -3), 16 + math.cos(a) * 27, 44 + math.sin(a) * 27), 'lt_c', seg=6)
    tb(32, 27, 52, (0, 14, 50), 'to_m', lados=32); tb(27, 19, 18, (0, 14, 85), 'to', lados=30); an(31, 2.6, (0, 14, 74), 'lt'); an(20, 2, (0, 14, 94), 'lt_c')
    # a coluna e a roda, virada para quem chega
    tb(12, 10, 40, (0, 12, 108), 'to_m', lados=22); cx((34, 28, 30), (0, 8, Z), 'to_m', 4); an(12, 2.4, (0, -7, Z), 'lt', (r(90), 0, 0))
    tb(4.4, 4.4, 26 + sobe, (0, -12 - sobe / 2, Z), 'fer_c', (r(90), 0, 0), 14)
    for k in range(int((14 + sobe) / 3.4)):      # a rosca da haste: quanto mais aparece, mais aberta
        an(4.7, 0.9, (0, -10 - k * 3.4, Z), 'lt_c', (r(90), 0, 0))
    with grupo((0, -22 - sobe, Z), (r(90), 0, 0)):
        with grupo((0, 0, 0), (0, 0, r((0, 26, 52)[estado]))):
            an(45, 5.4, (0, 0, 0), 'fer_m'); an(45, 2.4, (0, 0, 4.2), 'fer_c')
            for k in range(5):
                a = r(72 * k + 90); cv([(math.cos(a) * 8, math.sin(a) * 8, 1), (math.cos(a + 0.12) * 26, math.sin(a + 0.12) * 26, 3), (math.cos(a) * 44, math.sin(a) * 44, 0)], [5, 3.8, 4.4], 'fer_m', 9); bl(5.6, (math.cos(a) * 45, math.sin(a) * 45, 1), 'fer', (1, 1, 1), 12)
            tb(11, 9, 12, (0, 0, 1), 'lt', lados=20); tb(5, 4, 5, (0, 0, 8), 'lt_c', lados=6)
            a = r(90); an(6, 1.6, (math.cos(a) * 45, math.sin(a) * 45, 2), 'cr', (r(90), 0, 0)); an(6.2, 1.6, (math.cos(a) * 42, math.sin(a) * 45, 1), 'cr', (r(80), 0, 0.3))      # um trapo amarrado: marca a posição
    if estado == 2:
        malha([(math.cos(k / 24 * 6.283) * 44 - 12, -44 + math.sin(k / 24 * 6.283) * 17 * (1 + 0.2 * math.sin(k)), 0.8) for k in range(24)], [tuple(range(24))], 'ag_e'); malha([(math.cos(k / 24 * 6.283) * 33 - 12, -44 + math.sin(k / 24 * 6.283) * 11, 1.2) for k in range(24)], [tuple(range(24))], 'ag')
        for x, z in ((-22, 30), (8, 24), (-46, 36), (24, 52), (-9, 66)):
            cv([(x, -14, z), (x, -15, z - 11)], [1.2, 2.2], 'ag_c', 6)
    if estado == 0:
        for k in range(34):
            a = rnd.uniform(3.4, 6.0); q = rnd.uniform(3, 8); cx((q * 1.2, q, q), (math.cos(a) * 35, 12 + math.sin(a) * 34, 10 + rnd.random() ** 2 * 60), ('sa', 'sa_c', 'sa_e')[k % 3], 0.8, (rnd.random(), rnd.random(), rnd.random() * 3), 0.3)
        monte(-20, -26, 34, 12, 8, 'sa', 5); monte(28, -24, 22, 9, 6, 'sa_e', 6)


@peca('roda_fechada')
def roda_fechada(): roda(0)


@peca('roda_meio')
def roda_meio(): roda(1)


@peca('roda_aberta')
def roda_aberta(): roda(2)


# ---------- as bombas ----------
def bomba(alta):
    """O baque que se ouve no chão: o cilindro, o êmbolo que sobe e desce e a roda pesada do lado. Dois desenhos no mesmo quadro."""
    rnd = random.Random(961); s = 44 if alta else 0; X = -28
    cx((226, 96, 14), (0, 8, 7), 'to_m', 2.4, dobra=0.3)
    for x in (-102, -50, 50, 102):
        tb(4.4, 4.4, 5, (x, -34, 16), 'to_b', lados=6)
    f = lambda a, z, k: (X + math.cos(r(a)) * (54 + k), 10 + math.sin(r(a)) * (54 + k), z)
    def cil(a, z):
        t = no(a * 0.9, z, 4, 0.024) + 0.35 * no(a, z, 5, 0.1)
        if (z - 14) % 56 < 9:
            return ('to_b' if t > 0.2 else 'to_c'), 5
        return ('cob' if t > 0.30 else 'to_fer' if t > 0.22 else 'to' if t > -0.18 else 'to_e'), 0
    casca(f, 170, 370, 14, 192, 2.2, 2, cil)
    for z in (18, 74, 130, 186):
        for a in range(180, 361, 15):
            bl(2.2, f(a, z, 6), 'lt_c' if z == 186 else 'to_b', seg=6)
    tb(58, 56, 10, (X, 10, 196), 'to_c', lados=44); tb(46, 26, 14, (X, 10, 207), 'to_m', lados=40); tb(17, 15, 16, (X, 10, 219), 'lt', lados=26); an(17, 2, (X, 10, 226), 'lt_c')
    # guias, haste e cruzeta
    for q in (-40, 40):
        cv([(X + q, 14, 200), (X + q, 14, 350)], [5, 5], 'to_c', 12); bl(7, (X + q, 14, 352), 'lt', (1, 1, 0.8), 14)
    cx((104, 20, 12), (X, 14, 344), 'to_m', 2)
    z = 252 + s; cv([(X, 10, 214), (X, 10, z)], [8, 8], 'fer_c', 16); cx((96, 24, 20), (X, 10, z), 'to_m', 3); cx((40, 28, 26), (X, 8, z), 'lt', 3); tb(6, 6, 6, (X, -8, z), 'fer_c', (r(90), 0, 0), 16)
    for q in (-40, 40):
        an(7.4, 3, (X + q, 14, z + 10), 'lt_e'); an(7.4, 3, (X + q, 14, z - 10), 'lt_e')
    # a roda pesada e o braço
    RX, RZ = 78, 118; g = r(90 if alta else 270); pino = (RX + math.cos(g) * 22, -24, RZ + math.sin(g) * 22)
    cx((26, 40, 100), (RX, 24, 58), 'to_e', 3)
    with grupo((RX, -8, RZ), (r(90), 0, 0)):
        an(58, 6.4, (0, 0, 0), 'to_m'); an(58, 3, (0, 0, 6), 'to_b'); an(51, 2, (0, 0, 3), 'to_e')
        for k in range(6):
            a = g + k * 1.0472; cv([(math.cos(a) * 10, math.sin(a) * 10, 0), (math.cos(a) * 56, math.sin(a) * 56, 0)], [5, 4.4], 'to_c', 8)
        tb(14, 12, 16, (0, 0, 2), 'lt', lados=24)
    prancha(pino, (X + 16, -14, z), 11, 6, 'fer_m'); tb(7, 7, 8, pino, 'lt_c', (r(90), 0, 0), 16); tb(7, 7, 8, (X + 16, -16, z), 'lt_c', (r(90), 0, 0), 16)
    # canos, relógio, remendos de pano: três Cascos cuidam disto
    cv(*suave([(X - 44, -20, 44), (X - 84, -26, 44), (X - 92, -26, 60), (X - 92, -20, 0)][:3] + [(X - 92, -26, 110), (X - 74, 6, 128), (X - 46, 8, 128)], [12] * 6, 6), 'cob_m', 16)
    for p in ((X - 60, -24, 44), (X - 92, -26, 86)):
        an(13, 3, p, 'to_c', (0, r(90), 0) if p[2] == 44 else (0, 0, 0))
    tb(13, 13, 5, (X + 14, -46, 150), 'lt', (r(82), 0, 0), 26); tb(10.6, 10.6, 1, (X + 14, -49, 150), 'papel', (r(82), 0, 0), 24); cv([(X + 14, -50.5, 150), (X + 20, -50.5, 156)], [1, 0.6], 'ver_f', 5)
    for k in range(4):
        an(14.6, 1.8, (X - 92, -26, 66 + k * 3), ('cr', 'azo')[k % 2])
    cx((40, 24, 16), (48, -56, 8), 'mad_m', 1.4); tb(6, 7, 14, (40, -56, 23), 'lt_e', lados=14); cv([(44, -58, 26), (54, -60, 34)], [1.4, 0.7], 'lt', 6); cx((20, 5, 3), (56, -60, 18), 'fer_c', 0.6, (0, 0, r(20)))


@peca('bomba_alta')
def bomba_alta(): bomba(True)


@peca('bomba_baixa')
def bomba_baixa(): bomba(False)


# ---------- lousa, porta ----------
@peca('lousa')
def lousa():
    """A chamada do turno: em toda linha o mesmo rabisco de dia, três riscos de presença e uma coluna que ficou vazia."""
    rnd = random.Random(971)
    for s in (-1, 1):
        prancha((s * 82, -10, 0), (s * 66, 10, 212), 9, 7, 'mad_m')
    prancha((0, 70, 0), (0, 14, 200), 8, 6, 'mad_e'); prancha((-80, -6, 40), (80, -6, 40), 8, 6, 'mad')
    with grupo((0, -3, 126), (r(-6), 0, 0)):
        cx((178, 6, 128), (0, 0, 0), 'mad_m', 1.6, dobra=0.4); casca(lambda x, z, k: (x, -4.2, z), -81, 81, -56, 56, 3, 3, lambda x, z: (('lou' if no(x, z * 2, 3, 0.02) > -0.12 else 'lou_e'), 0))
        for x, z, w, h in ((0, 60, 178, 9), (0, -60, 178, 9), (-85, 0, 9, 128), (85, 0, 9, 128)):
            cx((w, 5, h), (x, -5, z), 'mad_c' if h < 20 else 'mad', 1.2)
        g = lambda pts, q=1.1, m='giz': cv([(x, -5.4, z) for x, z in pts], [q] * len(pts), m, 5)
        g([(-76, 40), (0, 40.6), (76, 39.6)], 0.9)
        for x in (-34, -2, 24, 50):
            g([(x, 50), (x + 0.5, -50)], 0.7, 'giz_e')
        for k in range(6):      # o mesmo dia, linha por linha
            z = 28 - k * 14.6; q = 1.2 if k < 5 else 1.4
            g([(-72, z + 4), (-68, z - 4), (-64, z + 4), (-60, z - 3), (-56, z + 1)], q); g([(-50, z + 4), (-43, z + 4), (-48, z - 4.6)], q)
            for x in (-18, 10, 36):
                g([(x - 5, z), (x - 1, z - 4), (x + 6, z + 5)], q)
            g([(-76, z - 7.6), (76, z - 7.4)], 0.5, 'giz_e')
        for x in (-18, 10, 36):
            g([(x - 7, 47), (x - 2, 49), (x + 3, 46), (x + 7, 48.4)], 0.9)
        g([(56, 47), (66, 47.6), (72, 46.6)], 0.9)
        cx((150, 12, 4), (0, -11, -66), 'mad', 0.8)
        for x, w, m in ((-40, 14, 'giz'), (-20, 8, 'giz'), (34, 10, 'rs_c')):
            tb(1.8, 1.8, w, (x, -13, -62.4), m, (0, r(90), r(8)), 8)
        cx((24, 10, 9), (58, -12, -59.6), 'mad_e', 1.4); cx((24, 10, 4), (58, -12, -63), 'len', 1)


@peca('porta_voz')
def porta_voz():
    """A porta que não abre: ferro escuro, moldura de latão, sem fechadura do lado de cá. Na altura do ouvido o ferro está gasto e brilhando."""
    rnd = random.Random(977); W, H = 58, 208
    def parede(x, z):
        i, j = int((x + 200) // 46), int(z // 58); t = no(x, z, 3, 0.02) + 0.3 * no(x, z, 5, 0.09); u, v = (x + 200) % 46, z % 58
        if u < 2 or v < 2:
            return 'to_f', -1
        return ('to_fer' if t < -0.36 else 'to_e' if t < -0.08 or cel_(i, j) < 0.3 else 'to'), 0
    casca(lambda x, z, k: (x, 22 - k, z), -136, 136, 0, 272, 2, 2, parede); cx((276, 14, 12), (0, 26, 276), 'to_c', 2)
    for s in (-1, 1):
        cx((16, 22, 280), (s * 134, 20, 140), 'to_m', 2.4)
        for z in range(20, 270, 30):
            bl(2.4, (s * 134, 8, z), 'to_b', seg=7)
    arco = lambda w, h, n=22: [(-w, 0)] + [(-w * math.cos(k / n * math.pi), h - w + w * math.sin(k / n * math.pi)) for k in range(n + 1)] + [(w, 0)]
    a = arco(W + 11, H + 11); cv([(x, 12, z) for x, z in a], [10] * len(a), 'to_c', 12); a = arco(W + 3, H + 3); cv([(x, 5, z) for x, z in a], [4.4] * len(a), 'lt', 10); cv([(x, 1.4, z) for x, z in a], [1.3] * len(a), 'lt_c', 6)
    def folha(x, z):
        topo = H - W + math.sqrt(max(0, W * W - x * x))
        if z > topo:
            return None
        g = math.hypot((x - 17) / 15, (z - 141) / 19) + 0.25 * no(x, z, 2, 0.1)      # onde encostaram o ouvido e a mão
        g2 = math.hypot((x + 27) / 9, (z - 116) / 13) + 0.2 * no(x, z, 6, 0.12)
        if min(g, g2) < 1:
            return ('to_b' if min(g, g2) < 0.72 else 'to_c'), 0
        if abs(x) < 1.4:
            return 'to_f', -1.6
        t = no(x, z * 0.6, 8, 0.03); return ('to_f' if t < -0.3 else 'to_e' if t < 0.18 else 'to'), 0
    casca(lambda x, z, k: (x, 8 - k, z), -W, W, 2, H, 1.6, 1.6, folha)
    for z in (38, 92, 176):      # cintas
        cx((W * 2 - (14 if z == 176 else 4), 5, 13), (0, 5, z), 'to_m', 1.2)
        for x in range(-46, 50, 23):
            bl(2.6, (x, 1.6, z), 'lt', (1, 0.7, 1), 9)
    for s in (-1, 1):
        for z in (38, 92, 176):
            tb(5, 5, 19, (s * (W + 1), 3, z), 'lt_e', lados=14)
    with grupo((-10, 2, 116), (r(90), 0, 0)):      # o lugar da maçaneta, tapado e soldado
        tb(9, 9, 3, (0, 0, 0), 'to_c', lados=20); an(9.4, 1.8, (0, 0, 1), 'cob')
    cx((150, 40, 7), (0, -14, 3.5), 'to_m', 1.2); casca(lambda x, y, k: (x, y, 7.4), -44, 48, -32, 0, 3, 3, lambda x, y: ('to_c', 0) if math.hypot((x - 6) / 40, (y + 14) / 14) + 0.2 * no(x, y, 1, 0.08) < 1 else None)
    # quem espera: um banquinho baixo e um prato virado
    with grupo((92, -24, 0), (0, 0, r(14))):
        cx((40, 26, 5), (0, 0, 27), 'mad_m', 1.2, dobra=0.4)
        for x in (-14, 14):
            for y in (-8, 8):
                prancha((x * 1.15, y * 1.2, 0), (x, y, 26), 4.4, 4.4, 'mad_e')
    tb(6.4, 5, 10, (-92, -22, 5), 'lt', lados=16); an(6.4, 0.9, (-92, -22, 10), 'lt_c')


# ---------- horta e camas ----------
@peca('horta_torre')
def horta_torre():
    """Canteiro feito de cano cortado ao meio: a água pinga de um cano fino, e tudo cresce em fila."""
    rnd = random.Random(983)
    for j, (y, z) in enumerate(((36, 74), (-34, 30))):      # dois canos, um mais alto atrás
        R = 27; casca(lambda x, a, k: (x, y + math.cos(r(a)) * (R + k), z + math.sin(r(a)) * (R + k)), -134, 134, 180, 360, 3, 5, lambda x, a: (('cob_v' if no(x, a, j, 0.03) < -0.12 else 'cob' if no(x, a, j, 0.03) < 0.3 else 'cob_c'), (4 if (x + 134) % 67 < 7 else 0)))
        for s in (-1, 1):
            malha([(s * 134, y + math.cos(k / 14 * math.pi) * R, z - math.sin(k / 14 * math.pi) * R) for k in range(15)], [tuple(range(15))], 'cob'); cv([(s * 134, y + math.cos(k / 14 * math.pi) * R, z - math.sin(k / 14 * math.pi) * R) for k in range(15)], [2.4] * 15, 'cob_c', 7)
        for s in (-1, 1):
            cv([(-134, y + s * R, z), (134, y + s * R, z)], [2.6, 2.6], 'cob_c', 8)
        for x in (-96, 0, 96):
            for s in (-1, 1):
                prancha((x + 0, y + s * 24, 0), (x, y + s * 17, z - 18), 6, 6, 'to_c')
        casca(lambda x, v, k: (x, y + v, z - 3 + k + 3 * no(x, v, 5, 0.09)), -132, 132, -R + 1, R - 1, 4, 4, lambda x, v: (('ter' if no(x, v, 6, 0.09) < 0.1 else 'ter_c'), 0))
    def folhinha(p, a, L, q, m, cai=0.5):
        p = Vector(p); d = Vector((math.cos(a), math.sin(a), 0)); cv([p, p + d * L * 0.5 + Vector((0, 0, L * 0.35)), p + d * L + Vector((0, 0, L * (0.35 - cai)))], [q * 0.4, q, 0.4], m, 6)
    for k in range(7):      # atrás: tomate na estaca
        x = -114 + k * 38; h = rnd.uniform(46, 64); prancha((x + 3, 40, 72), (x + 3 + rnd.uniform(-3, 3), 40, 80 + h), 2.6, 2.6, 'pau_c'); pts = [(x + 4 * math.sin(t * 1.9 + k), 36, 72 + h * t / 5) for t in range(6)]; cv(pts, [2] * 6, 'hv_e', 6)
        for i in range(20):
            z = 78 + h * rnd.random(); folhinha((x, 36, z), rnd.uniform(2.6, 6.8), rnd.uniform(11, 19), rnd.uniform(3, 4.6), ('hv', 'hv_e', 'hv_c')[i % 3])
        for i in range(4):
            c = (x + rnd.uniform(-13, 13), 24, 82 + rnd.random() * (h - 14)); q = rnd.uniform(4, 5.6); bl(q, c, 'tom' if i % 4 else 'hv_c', (1, 1, 0.9), 12); bl(q * 0.3, (c[0] - 1.6, c[1] - q * 0.8, c[2] + 1.8), 'tom_c', seg=6)
    for k in range(6):      # na frente: folha, cebolinha, folha
        x = -112 + k * 45
        if k % 3 == 1:
            for i in range(26):
                a = rnd.uniform(0, 6.28); cv([(x + rnd.uniform(-11, 11), -34 + rnd.uniform(-11, 11), 28), (x + math.cos(a) * 15, -34 + math.sin(a) * 13, 28 + rnd.uniform(24, 40))], [1.7, 0.5], ('hv', 'hv_c', 'hv_e')[i % 3], 5)
        else:
            for c, n, L in ((0, 9, 22), (1, 8, 16), (2, 6, 10)):
                for i in range(n):
                    a = i / n * 6.283 + c; folhinha((x, -34, 30 + c * 4), a, L, 6.5 - c, ('hv_e', 'hv', 'hv_c')[c], 0.15 - c * 0.3)
    # o cano que pinga e o regador
    cv(*suave([(-142, 60, 0), (-142, 60, 96), (-140, 50, 150), (-120, 40, 154), (120, 40, 154)], [3.4] * 5, 5), 'lt', 9)
    for k in range(6):
        x = -100 + k * 42; tb(2, 3, 6, (x, 38, 149), 'lt_c', lados=8); bl(1.6, (x, 36, 140 - (k * 17) % 26), 'ag_c', (0.8, 0.8, 1.5), 8)
    with grupo((118, -92, 0), (0, 0, r(-20))):
        tb(12, 11, 20, (0, 0, 10), 'azo', lados=22); an(12, 1, (0, 0, 20), 'fer_c'); cv([(-10, 0, 6), (-27, 0, 24)], [2.6, 1.8], 'azo', 8); tb(5.4, 3, 4, (-29, 0, 26), 'fer_c', (0, r(-48), 0), 14); cv(*suave([(9, 0, 5), (22, 0, 14), (10, 0, 27), (-6, 0, 22)], [1.4] * 4, 5), 'fer_c', 7)


def cama(m, m_e, m_c, ferro):
    """Cama feita, sem uma ruga: ninguém dorme nela."""
    rnd = random.Random(991); L, W = 88, 40; f1, f2, f3 = ('to_m', 'to_c', 'to_b') if ferro else ('mad_m', 'mad', 'mad_c')
    for s, h in ((-1, 76), (1, 54)):      # cabeceira à esquerda
        for y in (-W, W):
            if ferro:
                cv([(s * L, y, 0), (s * L, y, h)], [3.6, 3.6], f2, 10); bl(5, (s * L, y, h + 3), 'lt', seg=12)
            else:
                cx((8, 8, h), (s * L, y, h / 2), f1, 1.4); cx((10, 10, 4), (s * L, y, h + 1), f3, 1.2)
        for z in ((h - 4, h - 26) if ferro else (h - 8, h - 22)):
            cv([(s * L, -W, z), (s * L, W, z)], [2.6, 2.6], f2, 8) if ferro else cx((5, W * 2, 11), (s * L, 0, z), f2, 1, dobra=0.4)
        if ferro:
            for y in range(-24, 25, 12):
                cv([(s * L, y, h - 26), (s * L, y, h - 4)], [1.7, 1.7], f3, 6)
    for y in (-W, W):
        cx((L * 2, 5, 8), (0, y, 26), f1, 1)
    f = lambda x, a, k: (x, max(-1, min(1, a)) * (W + 1 + k * 0.4) , 44 + k - max(0, abs(a) - 1) * 26 + 1.2 * (1 - min(1, a * a)))
    casca(f, -L + 4, L - 3, -1.8, 1.8, 2.4, 0.05, lambda x, a: (('len' if x < -30 else 'len_e' if x < -27 else m_c if -27 <= x < -14 else m if not (46 < x < 52 or 58 < x < 61) else m_c), (3 if x >= -27 else 1.5) + (1.6 if -27 <= x < -14 else 0)))
    for x, m0 in ((-L + 4, 'len_e'), (L - 3, m_e)):
        cx((2, W * 2, 22), (x, 0, 35), m0, 0.8)
    cx((28, 58, 14), (-L + 24, 2, 54), 'len', 6, (0, r(-8), 0)); cx((26, 40, 1.6), (-L + 27, 1, 61.4), 'len', 0.6, (0, r(-8), 0))
    cx((30, 50, 7), (L - 26, 0, 51.5), m_e, 2.6, dobra=0.3); cx((29, 48, 6), (L - 26, 0, 57.6), m_c, 2.4, dobra=0.3)      # outra manta, dobrada no pé
    if ferro:      # as botas no lugar e o número raspado
        for x in (38, 56):
            tb(5.6, 6, 19, (x, -W - 12, 10), 'cas', lados=16); tb(4.6, 4.6, 0.8, (x, -W - 12, 19.8), 'escuro', lados=14); an(5.8, 1.2, (x, -W - 12, 19), 'cas_c'); cx((11, 21, 7), (x, -W - 19, 4.6), 'cas', 3); cx((12, 23, 2.4), (x, -W - 19, 1.2), 'escuro', 0.8)
        cx((22, 2, 9), (-L + 48, -W - 3.4, 27), 'lt_e', 0.6)
    else:      # sandálias e a tigela
        for x in (34, 48):
            cx((9, 21, 3), (x, -W - 16, 1.8), 'cr_e', 1.2); cv([(x - 5, -W - 16, 3), (x, -W - 19, 7), (x + 5, -W - 16, 3)], [1.3] * 3, 'cas', 6)
        tb(5, 10, 8, (-48, -W - 16, 4), 'cr', lados=22); tb(8.6, 8.6, 1, (-48, -W - 16, 7.8), 'ag', lados=20); an(9.6, 1.2, (-48, -W - 16, 8), 'len')


@peca('cama_turno')
def cama_turno(): cama('cb', 'cb_e', 'cb_c', True)


@peca('cama_mosteiro')
def cama_mosteiro(): cama('mr', 'mr_e', 'mr_c', False)


# ---------- a Torre por fora ----------
TOPO = 1716.0


def rt(z):      # o raio da Torre em cada altura
    q = 62 + 40 * (1 - z / TOPO) + 118 * math.exp(-(max(0, z) / 330) ** 1.15); return q - 5 * math.floor(z / 290)


def torre(z0, z1):
    """Só o pedaço entre z0 e z1 (com sobra): ferro escuro, costelas que viram pontas, canos, janelinhas acesas, o sal que ela cospe para o leste."""
    fs.CAM_D = 1300; rnd = random.Random(1001); brilha('jan', 1.3); brilha('jan_e', 0.5); z0, z1 = max(0, z0), min(TOPO, z1); dentro = lambda z, s=40: z0 - s < z < z1 + s; BICA = (52, 905)
    pt = lambda a, z, k=0.0: (math.sin(r(a)) * (rt(z) + k), -math.cos(r(a)) * (rt(z) + k), z)
    def cel(a, z):
        i = math.floor((a + 105) / 15); u = (a + 105) % 15; j = math.floor(z / 46); v = z % 46; larg = rt(z) * 0.0175; t = no(a * 1.6, z, 3, 0.017) + 0.35 * no(a * 1.6, z, 4, 0.08)
        if u * larg < 5 or u * larg > 15 * larg - 1:
            return ('to_c' if t > -0.1 else 'to'), 6
        if a > 26 and z < BICA[1] - 10:      # o sal escorrido debaixo da bica
            w = abs(a - BICA[0]) - 9 - 0.018 * (BICA[1] - z) + 13 * no(a * 3, z * 0.35, 6, 0.05)
            if w < 0:
                return ('sa' if w < -6 else 'sa_e'), 5
        if v < 5:
            return 'to_e', 3
        q = cel_(i, j, 2.5); c = 0.5 * 15 * larg
        if q > 0.46 and z > 230 and abs(u * larg - c - 2) < 4.6 and 14 < v < 33:
            return ('jan' if cel_(i, j, 5.5) > 0.42 else 'jan_e' if cel_(i, j, 5.5) > 0.3 else 'to_f'), -3
        if q < 0.12 and 10 < v < 40:
            return ('to_f' if v % 6 < 3 else 'to_e'), (-2 if v % 6 < 3 else 1)
        if t < -0.34:
            return 'to_fer', 0
        return ('to_e' if cel_(i, j, 7.5) < 0.42 else 'to' if t < 0.3 else 'to_c'), 0
    casca(lambda a, z, k: pt(a, z, k), -104, 104, z0, z1, 1.05, 2.4, cel)
    # costelas: sobem coladas no corpo e terminam em ponta, cada uma numa altura
    for k, (a, alt, g) in enumerate(((-88, 640, 20), (-66, 500, 24), (-45, 760, 17), (-26, 390, 24), (25, 430, 24), (44, 600, 17), (67, 720, 20), (88, 460, 24), (-76, 980, 12), (-14, 860, 9), (15, 690, 9), (78, 1120, 12), (-54, 1240, 9), (34, 1180, 8))):
        if alt < z0 - 30:
            continue
        ini = 0 if g > 10 else alt - 330; P0 = []
        for i in range(int((alt - ini) / 30) + 1):
            z = ini + i * 30; w = g * (1 - ((z - ini) / (alt - ini)) ** 2.4) + 2; P0.append((z, w))
        P0.append((alt + 34, 0.6)); vs, fc = [], []
        for z, w in P0:
            zz = min(z, alt); c = pt(a, zz, 4 + w * 0.7); ca, sa = math.cos(r(a)), math.sin(r(a))
            for dx, dy in ((-w, w), (w, w), (w * 0.62, -w), (-w * 0.62, -w)):      # de lado e para fora
                vs.append((c[0] + ca * dx * 0.7 - sa * dy, c[1] + sa * dx * 0.7 + ca * dy, z))
        for i in range(len(P0) - 1):
            if dentro(P0[i][0]):
                fc += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
        if fc:
            malha(vs, fc, ('to_m', 'to_m', 'to_c')[k % 3], liso=False)
        for z, w in P0[1:-2:3]:
            if dentro(z):
                c = pt(a, z, 5 + w * 1.7); ca, sa = math.cos(r(a)), math.sin(r(a)); cx((w * 1.5 + 3, 5, 7), c, 'to_b', 0.8, (0, 0, r(a)))
    for z, k in ((300, 14), (640, 15), (985, 17), (1330, 18)):      # varandas
        if not dentro(z, 60):
            continue
        q = rt(z) + k; tb(q, q, 7, (0, 0, z), 'to_c', lados=64); an(q, 2.6, (0, 0, z + 2), 'to_b'); tb(q - 3, q - k + 2, 15, (0, 0, z - 11), 'to_e', (r(180), 0, 0), 64); an(q - 1, 1.5, (0, 0, z + 25), 'lt_e'); an(q - 1, 1, (0, 0, z + 15), 'to_c')
        for a in range(-100, 101, 10):
            c = (math.sin(r(a)) * (q - 1), -math.cos(r(a)) * (q - 1)); cv([(*c, z), (*c, z + 26)], [1.5, 1.3], 'to_c', 6)
        for a in (-70, -20, 50):
            if cel_(a, int(z)) > 0.3:
                c = (math.sin(r(a)) * (q + 1), -math.cos(r(a)) * (q + 1), z + 30); bl(4.4, c, 'jan', (0.8, 0.8, 1.1), 10); tb(5, 1, 4, (c[0], c[1], c[2] + 6), 'to_c', lados=10)
    # canos que sobem: a água entra por baixo e o sal sai por cima
    for a, za, zb, q, m in ((-36, 0, 985, 9, 'cob_m'), (-31, 0, 640, 6, 'to_c'), (57, 0, 900, 10, 'cob_m'), (8, 640, 1330, 6, 'cob_m'), (-60, 985, 1560, 5, 'to_c')):
        pts = [pt(a + 2 * math.sin(z / 170), z, q + 9) for z in range(int(max(za, z0 - 60)), int(min(zb, z1 + 60)) + 1, 20)]
        if len(pts) > 2:
            aneis = pts[2::5]
            if zb < z1 + 60:      # o cano dobra e entra na parede
                z = pts[-1][2]; g = a + 2 * math.sin(z / 170); pts += [pt(g, z + q * 0.9, q * 0.75 + 5), pt(g, z + q * 1.5, 0), pt(g, z + q * 1.7, -q - 6)]
            cv(pts, [q] * len(pts), m, 14)
            for p in aneis:
                an(q + 1.4, 2, p, 'to_b')
    if dentro(BICA[1], 60):
        a, z = BICA; p, q = pt(a, z, 6), pt(a, z - 14, 62); cv(*suave([p, pt(a, z + 6, 34), q], [15, 15, 17], 6), 'to_m', 18); d = Vector(q) - Vector(pt(a, z + 6, 34)); an(17, 3.4, q, 'cob', tuple(d.to_track_quat('Z', 'Y').to_euler())); bl(13, q, 'sa', (1, 1, 0.8), 14)
        for k in range(420):      # o sal cai solto, abrindo e rareando
            u = rnd.random() ** 1.5; w = 3 + 15 * u; c = Vector(pt(a, z - 18, 66)); bl(rnd.uniform(1.4, 4.6) * (1.25 - u * 0.7), (c.x + 26 * u + rnd.gauss(0, 0.6) * w, c.y - 6 * u + rnd.gauss(0, 0.5) * w, c.z - 330 * u - 4), ('sa', 'sa_c', 'sa_e')[k % 3], (0.8, 0.8, 1.9), 6)
    if z0 < 200:      # o pé: porta, degraus, o cano que vai para o oeste, a montanha de sal do lado leste
        q = rt(0); tb(q + 26, q + 18, 16, (0, 0, 8), 'to_m', lados=72); tb(q + 12, q + 6, 14, (0, 0, 23), 'to_c', lados=72)
        F = -q - 4
        cx((170, 60, 250), (0, F + 26, 125), 'to_m', 4); cx((186, 66, 14), (0, F + 24, 254), 'to_c', 3); cx((150, 56, 16), (0, F + 26, 268), 'to_e', 3)
        for s in (-1, 1):
            cx((20, 22, 262), (s * 84, F - 6, 131), 'to_c', 3); cx((26, 28, 12), (s * 84, F - 7, 262), 'to_b', 2); prancha((s * 84, F - 7, 266), (s * 80, F - 2, 322), 9, 9, 'to_c')
        n = 20; W, H = 56, 206; arco = [(-W, 30)] + [(-W * math.cos(k / n * math.pi), H - W + W * math.sin(k / n * math.pi)) for k in range(n + 1)] + [(W, 30)]
        malha([(x, F - 5, z) for x, z in arco], [tuple(range(len(arco)))], 'to_f'); cv([(x, F - 7, z) for x, z in arco], [6] * len(arco), 'lt_e', 10); cv([(x, F - 12, z) for x, z in arco], [1.8] * len(arco), 'lt_c', 7)
        for s in (-1, 1):      # duas folhas; a da direita ficou aberta um palmo
            def fo(x, z):
                return None if z > H - W + math.sqrt(max(0, W * W - x * x)) or x < 1 else (('to_f' if z % 44 < 2 else 'to_c' if no(x, z, s, 0.04) > 0.24 else 'to'), (2 if z % 44 > 34 else 0))
            g = r(4 if s < 0 else 34); casca(lambda x, z, k: (s * (W - (W - x) * math.cos(g)), F - 9 - k - (W - x) * math.sin(g), z), 0, W, 30, H, 2, 2, fo)
        for k in range(4):
            cx((150 + k * 26, 24, 9), (0, F - 22 - k * 20, 26 - k * 7.4), 'to_c' if k % 2 else 'to_m', 1.2, dobra=0.3)
        for s in (-1, 1):
            bl(8, (s * 84, F - 24, 188), 'jan', (0.8, 0.8, 1.2), 14); tb(10, 3, 8, (s * 84, F - 24, 201), 'lt_e', lados=14); cv([(s * 84, F - 12, 210), (s * 84, F - 24, 206)], [2, 2], 'lt_e', 7)
        cv([(-150, -60, 70), (-226, -68, 46), (-300, -74, 16)], [40, 40, 40], 'cob_m', 28)
        for x, y, z in ((-190, -64, 58), (-250, -71, 36)):
            an(42, 5, (x, y, z), 'to_c', (0, r(76), r(6)))
        for x, y, rx, ry, h, m in ((214, -60, 122, 96, 118, 'sa_e'), (170, -140, 96, 60, 58, 'sa'), (276, -110, 68, 52, 46, 'sa'), (-294, -122, 54, 54, 92, 'areia'), (-236, -118, 60, 34, 26, 'areia'), (-180, -170, 70, 34, 16, 'areia'), (118, -196, 60, 26, 14, 'sa')):
            monte(x, y, rx, ry, h, m, int(x) % 17 + 2)
        for k in range(46):
            x = rnd.uniform(110, 325); y = rnd.uniform(-190, -100); q = rnd.uniform(5, 15); cx((q * 1.3, q, q), (x, y, 4 + max(0, 50 - abs(x - 200) * 0.6) * (y + 190) / 90), ('sa_c', 'sa', 'sa_e')[k % 3], q * 0.12, (rnd.random(), rnd.random(), rnd.random() * 3), 0.3)
    if z1 > TOPO - 260:      # a coroa: garras em volta da bacia do fogo
        q = rt(TOPO); tb(q + 6, q + 30, 40, (0, 0, TOPO + 14), 'to_m', lados=56); an(q + 30, 5, (0, 0, TOPO + 35), 'cob'); an(q + 18, 3, (0, 0, TOPO + 14), 'to_b'); tb(q + 26, q + 26, 3, (0, 0, TOPO + 34), 'jan_e', lados=48); tb(q + 14, q + 16, 6, (0, 0, TOPO + 36), 'fulig', lados=40)
        for a in range(-160, 181, 40):
            s, c = math.sin(r(a)), -math.cos(r(a)); pts = [((q + e) * s, (q + e) * c, TOPO + z) for e, z in ((0, -60), (22, -10), (40, 34), (38, 76), (22, 112))]; cv(*suave(pts, [8, 9, 8, 6, 1], 6), 'to_c' if a % 80 else 'to_m', 9)
        for k in range(20):
            a = rnd.uniform(0, 6.28); d = rnd.uniform(0, q + 12); bl(rnd.uniform(6, 12), (math.cos(a) * d, math.sin(a) * d, TOPO + 38), ('fulig', 'jan_e', 'fogo3')[k % 3], (1.2, 1, 0.6), 9)


@peca('torre_1')
def torre_1(): torre(0, 640)


@peca('torre_2')
def torre_2(): torre(420, 1290)


@peca('torre_3')
def torre_3(): torre(1100, TOPO)


def fogo(q):
    """O fogo do alto, em três desenhos que se revezam. Inclina para a direita, como na pintura da abertura."""
    fs.CAM_D = 1300; rnd = random.Random(1010 + q); Z = TOPO + 30
    for m, f in (('fogo1', 2.6), ('fogo2', 1.9), ('fogo3', 1.3), ('jan_e', 0.9)):
        brilha(m, f)
    for m, n, larg, alto, y, g in (('jan_e', 9, 58, 150, 14, 13), ('fogo3', 9, 50, 128, 0, 13), ('fogo2', 7, 36, 94, -14, 11), ('fogo1', 5, 22, 58, -26, 9)):
        for k in range(n):
            x = (k / (n - 1) * 2 - 1) * larg; h = alto * (1 - 0.55 * abs(x / (larg + 14)) ** 1.5) * rnd.uniform(0.72, 1.12); v = 12 + 26 * h / 150; s = rnd.uniform(-7, 7)
            cv(*suave([(x, y, Z), (x * 0.96 + s, y, Z + h * 0.3), (x * 0.74 + v * 0.3 - s, y, Z + h * 0.62), (x * 0.5 + v, y, Z + h * 0.86), (x * 0.4 + v * 1.7, y, Z + h * 1.06)], [g, g * 1.15, g * 0.85, g * 0.42, 0.5], 6), m, 10)
    for k in range(9):
        t = rnd.random(); bl(rnd.uniform(1.6, 3.6), (20 + 44 * t + rnd.uniform(-26, 26), -20, Z + 112 + 62 * t), ('fogo2', 'fogo3')[k % 2], (0.8, 0.8, 1.5), 8)


@peca('torre_fogo1')
def torre_fogo1(): fogo(1)


@peca('torre_fogo2')
def torre_fogo2(): fogo(2)


@peca('torre_fogo3')
def torre_fogo3(): fogo(3)


if __name__ == '__main__':
    P.main()
