"""As marcas da criação de personagem: sobrancelha, boca, rugas, sardas, barba por fazer, cicatriz, tatuagem, pintura, manchas, colar.
Nada disto é desenhado no Blender: cada marca é uma conta sobre o lugar do corpo que aparece em cada ponto (cara_mapas.py), então segue
a pele em qualquer pose e custa quase nada. Elas pegam o tom de luz que já está no desenho.

    python3 cara.py marcas humano            # as da cabeça (da raça)        -> cara/humano_m_<marca>.png
    python3 cara.py marcas homem             # as do corpo (de cada corpo)   -> cara/homem_m_<marca>.png
"""
import json
import os
import tempfile

import cara as C
from cara import F, H, bpy, np
from cara_mapas import PARTES, le_lugar, marca_lugar, material_lugar
from PIL import Image


# ---------- régua: x para a direita de quem olha, z para cima, u = a volta da cabeça (ou do braço) esticada ----------
def perto(u, z, pts, raio):
    """Os pontos a menos de raio da linha quebrada pts."""
    m = np.zeros(u.shape, bool)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        dx, dz = c - a, d - b; t = np.clip(((u - a) * dx + (z - b) * dz) / max(1e-6, dx * dx + dz * dz), 0, 1)
        m |= (u - a - t * dx) ** 2 + (z - b - t * dz) ** 2 < raio * raio
    return m


def chia(x, y, z, passo=0.9, sem=0):
    """Um sorteio de 0 a 1 por pedacinho do corpo (o mesmo em qualquer quadro)."""
    a, b, c = (np.floor(v / passo).astype(np.int64) for v in (x, y, z))
    h = (a * 73856093 ^ b * 19349663 ^ c * 83492791 ^ sem * 2654435761) & 0xffffff
    return ((h * 1103515245 + 12345) >> 7 & 0xffff) / 65535.0


def onda(x, y, z, k=0.35):
    return np.sin(x * k + 1.3) * np.cos(z * k * 0.9 + y * k * 0.6) + 0.5 * np.sin((x - z) * k * 1.7 + y * k)


class P:      # um pedaço do corpo visto num quadro
    def __init__(s, lug, osso):
        s.x, s.y, s.z = (lug[..., i].astype(np.float32) for i in range(3)); s.de = lug[..., 3] == PARTES.index(osso)
        s.r = 12.5 if osso == 'cabeca' else 4.5
        s.u = np.arctan2(s.x, -s.y) * s.r


def dois(f):      # o mesmo dos dois lados
    return lambda p: f(np.abs(p.u), p)


# ---------- cabeça do humano ----------
sobr = lambda pts, raio: dois(lambda u, p: perto(u, p.z, pts, raio))
def por_fazer(p):
    u, z = np.abs(p.u), p.z
    zona = (z < -4.6) & (z > -16.5) & (p.y < 4) & ((u > 5.2) | (z < -9.6) | (z > -6.9)) & (z < -4.6 - np.clip(6 - u, 0, 4) * 0.35) & ~((u < 4) & (z > -9.9) & (z < -7.0))
    zona |= (u > 13.5) & (u < 17) & (z < 2) & (z > -8)
    return zona & (chia(p.x, p.y, p.z, 0.4) < 0.3)
def idade(n):
    def f(p):
        u, z = np.abs(p.u), p.z
        m = perto(u, z, [(4.0, -3.6), (5.6, -6.4), (5.4, -8.6)], 0.34) | perto(u, z, [(2.6, -2.5), (4.8, -3.0), (6.8, -2.2)], 0.3)
        if n > 1:
            m |= (u < 7) & (np.abs(z - 7.4 - 0.25 * np.cos(u)) < 0.28) | (u < 5.4) & (np.abs(z - 9.4) < 0.28) | perto(u, z, [(8.6, 0.4), (10.8, 1.6)], 0.3) | perto(u, z, [(8.6, -0.6), (10.8, -1.4)], 0.3) | (u < 0.8) & (np.abs(z - 4.6) < 0.9) & (u > 0.35) | perto(u, z, [(7.4, -7.4), (7.8, -11)], 0.3)
        return m
    return f
boca = lambda pts, raio=0.5: dois(lambda u, p: perto(u, p.z, pts, raio) & (p.y < -6))
labio = lambda pts, raio=0.4: dois(lambda u, p: perto(u, p.z, pts, raio) & (p.y < -6))

CAB_H = {
    'sobr1': [(sobr([(2.3, 4.8), (7.6, 4.8)], 0.7), 'sobrancelha')], 'sobr2': [(sobr([(2.2, 4.4), (5.4, 5.9), (8.0, 4.3)], 0.5), 'sobrancelha')],
    'sobr3': [(sobr([(1.9, 4.6), (8.2, 5.0)], 1.15), 'sobrancelha')], 'sobr4': [(sobr([(2.6, 4.9), (5.6, 5.4), (7.8, 4.6)], 0.34), 'sobrancelha')],
    'sobr5': [(sobr([(1.7, 3.4), (7.6, 6.2)], 0.8), 'sobrancelha')],
    'boca1': [(boca([(0, -7.8), (2.6, -7.8)]), 'boca'), (labio([(0, -9.3), (1.5, -9.3)]), 'pele_funda')],
    'boca2': [(boca([(0, -8.1), (2.2, -7.9), (3.5, -6.9)]), 'boca'), (labio([(0, -9.5), (1.3, -9.4)]), 'pele_funda')],
    'boca3': [(boca([(0, -7.9), (2.8, -7.8)], 0.4), 'boca'), (labio([(0, -9.0), (1.7, -8.8)], 0.75), 'labio'), (labio([(0.6, -7.0), (2.2, -7.2)], 0.5), 'labio')],
    'boca4': [(boca([(0, -7.7), (3.3, -8.1)], 0.34), 'boca')],
    'boca5': [(lambda p: perto(p.u, p.z, [(-2.6, -8.2), (0.6, -8.0), (3.6, -6.7)], 0.5) & (p.y < -6), 'boca'), (lambda p: perto(p.u, p.z, [(-0.8, -9.5), (1.2, -9.3)], 0.4) & (p.y < -6), 'pele_funda')],
    'cilios': [(dois(lambda u, p: perto(u, p.z, [(6.8, 2.0), (8.5, 3.2)], 0.42) | perto(u, p.z, [(6.9, 1.2), (8.3, 1.9)], 0.3)), 'olho')],
    'idade1': [(idade(1), 'pele_funda')], 'idade2': [(idade(2), 'pele_funda')],
    'sardas': [(lambda p: (p.y < -5) & (p.z < 0) & (p.z > -5.6) & (np.abs(p.u) < 9.5) & (chia(p.x, p.y, p.z, 0.62, 3) < 0.17), 'pele_funda')],
    'porfazer': [(por_fazer, 'barba')],
    'cic1': [(lambda p: perto(p.u, p.z, [(8.2, 9.4), (6.6, 4.2), (6.0, -0.4), (6.8, -5.4)], 0.5), 'cicatriz')],
    'cic2': [(lambda p: perto(p.u, p.z, [(-9.6, -1.4), (-4.4, -7.4)], 0.48) | perto(p.u, p.z, [(-8.4, -6.0), (-6.0, -2.6)], 0.4), 'cicatriz')],
    'cic3': [(lambda p: perto(p.u, p.z, [(2.0, -5.6), (1.6, -8.2), (3.0, -12.4)], 0.5), 'cicatriz')],
    'cic4': [(lambda p: perto(p.u, p.z, [(-7.0, 10.4), (-1.0, 8.2), (2.6, 9.0)], 0.5), 'cicatriz')],
    'cic5': [(lambda p: (p.u > 5.6) & (p.u < 24) & (p.z < 8) & (p.z > -13) & (onda(p.x, p.y, p.z, 0.7) > -0.25), 'cicatriz'), (lambda p: (p.u > 7) & (p.u < 22) & (p.z < 6) & (p.z > -11) & (onda(p.x + 3, p.y, p.z, 1.1) > 0.75), 'pele_funda')],
    'tat1': [(dois(lambda u, p: perto(u, p.z, [(4.4, -2.9), (4.4, -6.2)], 0.45) | perto(u, p.z, [(6.2, -2.7), (6.2, -5.0)], 0.45)), 'tinta')],
    'tat2': [(dois(lambda u, p: ((u < 0.45) | (np.abs(u - 1.9) < 0.42) | (np.abs(u - 3.6) < 0.42)) & (p.z < -10.2) & (p.z > -15 + u * 0.4)), 'tinta')],
    'tat3': [(dois(lambda u, p: perto(u, p.z, [(0, 12.0), (2.0, 9.8), (0, 7.6)], 0.46) | perto(u, p.z, [(3.6, 9.8), (5.6, 9.8)], 0.42) | perto(u, p.z, [(3.0, 12.4), (4.4, 13.8)], 0.42) | perto(u, p.z, [(3.0, 7.2), (3.8, 6.6)], 0.42)), 'tinta')],
    'tat4': [(lambda p: (p.u > 9.0) & (p.z > -12) & (p.z < 11) & (np.abs(np.sin(p.u * 0.55 + np.sin(p.z * 0.55) * 1.5)) < 0.36), 'tinta')],
    'pin1': [(lambda p: (p.z < 2.9) & (p.z > -2.6) & (np.abs(p.u) < 13), 'pintura')],
    'pin2': [(dois(lambda u, p: perto(u, p.z, [(3.6, -4.6), (9.6, -2.4)], 0.62) | perto(u, p.z, [(4.0, -6.8), (9.4, -4.8)], 0.62)), 'pintura')],
    'pin3': [(lambda p: (p.u > 0.2) & (p.u < 15.5) & (p.z < 9.6 + np.sin(p.u) * 0.5) & (p.z > -17), 'pintura')],
    'pin4': [(dois(lambda u, p: np.any([(u - a) ** 2 + (p.z - b) ** 2 < 0.62 for a, b in ((2.0, 6.9), (4.4, 7.7), (6.8, 7.2), (8.8, 5.2), (9.9, 2.4), (9.8, -0.6), (8.6, -3.2))], 0)), 'pintura')],
    'pin5': [(lambda p: perto(p.u, p.z, [(-3.4, -7), (-3.0, 3)], 0.9) | perto(p.u, p.z, [(-6.0, -6), (-6.4, 5)], 0.9) | perto(p.u, p.z, [(-8.8, -5.6), (-10, 4)], 0.9) | perto(p.u, p.z, [(-4, -8), (1.5, -4.6)], 0.95) | ((p.u + 5.6) ** 2 / 20 + (p.z + 8.4) ** 2 / 9 < 1), 'pintura')],
}
COLAR = lambda p, base, k: (p.y < 1) & (np.abs(p.x) < 6.6)
CORPO_H = {      # osso -> [(conta, cor)]
    'cic6': {'tronco': [(lambda p: (p.y > 0) & (perto(p.x, p.z, [(-10, 42), (6, 33)], 0.55) | perto(p.x, p.z, [(-6, 35), (10, 24)], 0.55) | perto(p.x, p.z, [(-9, 28), (4, 19)], 0.55) | perto(p.x, p.z, [(8, 41), (-3, 27)], 0.5)), 'cicatriz')]},
    'tat5': {o: [(lambda p: (np.abs(p.z + 7) < 1.1) | (np.abs(p.z + 10.4) < 0.6) | (np.abs(p.z + 13.4 + np.abs((p.u % 3.2) - 1.6)) < 0.55), 'tinta')] for o in ('ombro_esq', 'ombro_dir')},
    'tat6': {'tronco': [(lambda p: (p.y < 0) & ((np.abs(np.hypot(p.x, (p.z - 36) * 1.1) - 3.4) < 0.6) | (np.hypot(p.x, p.z - 36) < 1.2) | (np.hypot(p.x, p.z - 36) > 4.8) & (np.hypot(p.x, p.z - 36) < 8.4) & (np.cos(np.arctan2(p.z - 36, p.x) * 8) > 0.62)), 'tinta')]},
    'tat7': {'tronco': [(lambda p: (p.y > 0) & ((np.abs(p.x) < 0.6) & (p.z > 8) | (np.abs(((p.z + np.abs(p.x) * 0.8) % 6.4) - 3.2) < 0.7) & (np.abs(p.x) < 7.4) & (p.z > 10)), 'tinta')]},
    'tat8': {o: [(lambda p: (p.z > -14.6) & (np.abs(np.sin(p.u * 0.8 + np.sin(p.z * 0.5) * 1.8)) < 0.42), 'tinta')] for o in ('cotovelo_esq', 'cotovelo_dir')} | {o: [(lambda p: (p.z < -4) & (np.abs(np.sin(p.u * 0.8 + np.sin(p.z * 0.5) * 1.8)) < 0.42), 'tinta')] for o in ('ombro_esq', 'ombro_dir')},
    'colar1': {'tronco': [(lambda p: (p.y < 1) & (np.abs(p.z - 39.4 - 0.22 * p.x ** 2) < 0.62) & (np.abs(p.x) < 6), 'couro_olho'), (lambda p: (p.y < 0) & (np.abs(p.x) < 1.1 - (37.6 - p.z) * 0.16) & (p.z < 38.6) & (p.z > 33.6), 'osso')]},
    'colar2': {'tronco': [(lambda p: (p.y < 1) & (np.abs(p.z - 40.4 - 0.2 * p.x ** 2) < 0.85) & (np.abs(p.x) < 6) & (np.sin(p.x * 3.4) > -0.55), 'enfeite')]},
    'colar3': {'tronco': [(lambda p: (np.hypot(p.x, p.y) < 7.6) & (p.z > 48.8) & (p.z < 51.6), 'metal')]},
}

# ---------- Escamado ----------
LISTRA = lambda p: (np.sin(p.z * 0.62 + np.sin(p.x * 0.35) * 1.1) > 0.42)
def na_cauda(f):      # a cauda nasce virada: o lado de cima dela é o -y
    def g(p):
        p.y = -p.y; m = f(p); p.y = -p.y
        return m
    return g
def manchas_e(jeito):
    def f(p):
        costas = p.y > -3.2 if p.r < 10 else p.z > -1 - p.y * 0.1
        if jeito == 1:
            return costas & LISTRA(p)
        if jeito == 2:
            return costas & (onda(p.x * 1.9, p.y * 1.9, p.z * 1.9) > 0.72)
        return (p.y > 0.6) if p.r < 10 else (p.z > 4) | (np.abs(p.u) > 21)
    return f
OSSOS = PARTES[:14]
CAB_E = {
    **{'manc%d' % k: [(manchas_e(k), 'mancha')] for k in (1, 2, 3)},
    'cic1': [(lambda p: perto(p.u, p.z, [(13, 11), (11.4, 4.6), (9, -3.4)], 0.6), 'cicatriz')], 'cic2': [(lambda p: (p.y < -8) & (perto(p.x, p.y, [(-5, -12), (2, -19)], 0.6) | perto(p.x, p.y, [(-4, -17), (-1, -13)], 0.45)) & (p.z > -5), 'cicatriz')],
    'cic3': [(lambda p: perto(p.u, p.z, [(-16, 6), (-8, -2), (-5, -6)], 0.6), 'cicatriz')], 'cic4': [(lambda p: (p.z > 6) & perto(p.x, p.y, [(-8, 6), (0, 0), (6, -6)], 0.6), 'cicatriz')],
    'cic5': [(lambda p: (p.u > 8) & (p.z < 10) & (onda(p.x, p.y, p.z, 0.7) > -0.2), 'cicatriz')],
    'pin1': [(lambda p: (np.abs(p.u) > 6.6) & (np.abs(p.u) < 20) & (p.z < 7.6) & (p.z > 1.4), 'pintura')], 'pin2': [(dois(lambda u, p: (p.y < -6) & (np.abs(((-p.y) % 4.4) - 2.2) < 0.75) & (p.z > -6)), 'pintura')],
    'pin3': [(lambda p: (p.x > 0.2) & (p.y < 3), 'pintura')], 'pin4': [(dois(lambda u, p: (np.abs(p.x) < 1.5) & (p.z > -5)), 'pintura')],
    'pin5': [(dois(lambda u, p: np.any([(u - a) ** 2 + (p.z - b) ** 2 < 0.9 for a, b in ((12, 9.6), (15, 7.6), (17, 4.4), (17.4, 1), (16, -2.2), (13.4, -4.6))], 0)), 'pintura')],
}
CORPO_E = {      # 'outra': o pescoço
    **{'manc%d' % k: {o: [(manchas_e(k), 'mancha')] for o in (*OSSOS, 'outra')} | {'cauda': [(na_cauda(manchas_e(k)), 'mancha')]} for k in (1, 2, 3)},
    'cic6': CORPO_H['cic6'],
    'pin6': {o: [(lambda p: (np.abs(p.z + 7) < 1.3) | (np.abs(p.z + 11.6) < 1.0), 'pintura')] for o in ('ombro_esq', 'ombro_dir')},
    'pin7': {'tronco': [(lambda p: (p.y < 2) & (np.abs(((p.z - np.abs(p.x) * 0.7) % 7.6) - 3.8) < 1.0) & (p.z > 22), 'pintura')]},
    'pin8': {o: [(lambda p: p.z < -4, 'pintura')] for o in ('cotovelo_esq', 'cotovelo_dir')} | {o: [(lambda p: p.z < 9, 'pintura')] for o in ('punho_esq', 'punho_dir')},
    'colar1': {'tronco': [(lambda p: (p.y < 1) & (np.abs(p.z - 40.4 - 0.16 * p.x ** 2) < 0.7) & (np.abs(p.x) < 6.6), 'couro_olho'), (lambda p: (p.y < 0) & (np.abs(p.x) < 1.2 - (38.4 - p.z) * 0.16) & (p.z < 39.6) & (p.z > 34.2), 'osso')]},
    'colar2': {'tronco': [(lambda p: (p.y < 1) & (np.abs(p.z - 41.2 - 0.16 * p.x ** 2) < 0.9) & (np.abs(p.x) < 6.6) & (np.sin(p.x * 3.2) > -0.55), 'enfeite')]},
}

# ---------- Casco ----------
DIG = {'0': '757', '1': '262', '3': '717', '7': '711', '4': '571', '9': '751', '2': '716'}
LETRA = {'7': ['111', '001', '010', '010', '010'], '3': ['111', '001', '011', '001', '111'], '0': ['111', '101', '101', '101', '111'], '1': ['010', '110', '010', '010', '111'], '-': ['000', '000', '111', '000', '000']}
def numero(txt, x0, z0, k):
    def f(x, z):
        m = np.zeros(x.shape, bool)
        for i, c in enumerate(txt):
            for l, lin in enumerate(LETRA[c]):
                for q, b in enumerate(lin):
                    if b == '1':
                        a, d = x0 + (i * 4 + q) * k, z0 - l * k; m |= (x >= a) & (x < a + k) & (z <= d) & (z > d - k)
        return m
    return f
FERRU = lambda p: onda(p.x * 1.2, p.y * 1.2, p.z * 1.2, 0.36) > 0.62
CAB_C = {
    'ferr': [(FERRU, 'mancha')],
    'cic1': [(lambda p: perto(p.u, p.z, [(11, 12), (13, 6), (13.6, -2), (9, -9)], 0.7), 'cicatriz'), (lambda p: np.any([(p.u - a) ** 2 + (p.z - b) ** 2 < 0.8 for a, b in ((11.6, 10), (13, 5), (13.4, 0), (11.6, -5))], 0), 'cicatriz_ponto')],
    'cic2': [(lambda p: ((p.u + 14) ** 2 / 20 + (p.z - 8) ** 2 / 14 < 1) & ~((p.u + 15) ** 2 / 16 + (p.z - 9) ** 2 / 11 < 1), 'cicatriz'), (lambda p: (p.u + 14.4) ** 2 / 14 + (p.z - 8.4) ** 2 / 9 < 1, 'junta_escura')],
    'cic3': [(lambda p: (np.abs(p.z - 11) < 0.55) & (p.u > -9) & (p.u < 9), 'cicatriz'), (lambda p: (np.abs(p.z - 11) < 1.0) & (np.abs(p.u) < 9) & (np.sin(p.u * 2.2) > 0.72), 'cicatriz_ponto')],
    'pin1': [(lambda p: np.abs(p.x + 3.6) < 1.9, 'pintura')], 'pin2': [(lambda p: (p.z > 8.8) & (np.sin((p.u + p.z * 1.2) * 0.7) > 0), 'pintura')],
    'pin3': [(lambda p: (p.u > 0) & (p.z > -14), 'pintura')], 'pin4': [(dois(lambda u, p: (u > 13) & (p.z > -6 + (30 - u) * 0.3) & (p.z < 3 + np.sin(u * 0.9) * 3.0 - (u - 20) * 0.1)), 'pintura')],
}
CORPO_C = {
    'ferr': {o: [(FERRU, 'mancha')] for o in OSSOS},
    'cic4': {'tronco': [(lambda p: (p.y < 0) & perto(p.x, p.z, [(-11, 44), (-5, 34), (4, 26)], 0.8), 'cicatriz'), (lambda p: (p.y < 0) & np.any([(p.x - a) ** 2 + (p.z - b) ** 2 < 1.0 for a, b in ((-9.6, 41.6), (-6.6, 36.6), (-3, 32.4), (1.6, 28.2))], 0), 'cicatriz_ponto')]},
    'num': {'tronco': [(lambda p: (p.y > 0) & numero('703', 6.0, 42.0, -1.15)(p.x, p.z), 'pintura'), (lambda p: (p.y < 0) & numero('703', -11.4, 43.4, 0.95)(p.x, p.z), 'pintura')], 'ombro_esq': [(lambda p: numero('7', -2.4, 2.6, 1.5)(p.u, p.z), 'pintura')]},
    'pin5': {o: [(lambda p: (p.z > -3.4) & (np.sin((p.u + p.z * 1.2) * 0.85) > 0), 'pintura')] for o in ('ombro_esq', 'ombro_dir')},
    'pin6': {'tronco': [(lambda p: np.abs(p.x + 5.4) < 2.2, 'pintura')]},
    'pin7': {o: [(lambda p: p.z < 9, 'pintura')] for o in ('cotovelo_esq', 'punho_esq')},
    'pin8': {'tronco': [(lambda p: (p.y < 0) & ((p.x ** 2 / 20 + (p.z - 37) ** 2 / 17 < 1) | (np.abs(p.x) < 2.6) & (p.z < 35) & (p.z > 30.4)) & ~((np.abs(p.x) - 2.0) ** 2 + (p.z - 36.8) ** 2 < 1.7) & ~((np.abs(np.abs(p.x) - 0.9) < 0.35) & (p.z < 33)), 'pintura')]},
    'placa': {'tronco': [(lambda p: (p.y < 0) & (np.abs(p.z - 47 + 0.02 * p.x ** 2) < 0.5) & (np.abs(p.x) < 10) & (np.sin(p.x * 3) > -0.5), 'enfeite'), (lambda p: (p.y < 0) & (np.abs(p.x) < 2.2) & (np.abs(p.z - 43.6) < 2.6), 'enfeite')]},
}
MARCAS = {'humano': CAB_H, 'escamado': CAB_E, 'casco': CAB_C, 'homem': CORPO_H, 'mulher': CORPO_H, 'lagarto': CORPO_E, 'lagarta': CORPO_E, 'cascoa': CORPO_C, 'cascob': CORPO_C}
PELE = {'humano': {'pele', 'pele_funda', 'pele_clara'}, 'escamado': {'pele', 'escamas', 'ventre'}, 'casco': {'pele', 'chapa', 'ferrugem_casco'}}
TUDO = {'colar1', 'colar2', 'colar3', 'placa'}      # o que passa por cima de qualquer cor, não só da pele


def tons():
    """cor do desenho -> (material, tom)"""
    t = {}
    for i, n in enumerate(F.NOMES):
        for k, c in enumerate(F.PALETA[i]):
            t.setdefault(tuple(int(v) for v in c), (n, k))
    return t


def prepara(px, T):
    """Por ponto: o tom de luz (-1 fora do corpo) e se é pele."""
    v = px[..., 0].astype(np.int64) << 16 | px[..., 1].astype(np.int64) << 8 | px[..., 2]
    u, i = np.unique(v, return_inverse=True)
    k = [T['mapa'].get(((int(c) >> 16) & 255, (int(c) >> 8) & 255, int(c) & 255)) for c in u]
    tom = np.array([a[1] if a else -1 for a in k])[i].reshape(v.shape); pele = np.array([bool(a) and a[0] in T['pele'] for a in k])[i].reshape(v.shape)
    vivo = px[..., 3] > 0
    return np.where(vivo, tom, -1), pele & vivo


def pinta(lug, tom, pele, ossos, tudo, T):
    out = np.zeros((*tom.shape, 4), np.uint8)
    for osso, regras in ossos.items():
        p = P(lug, osso)
        if not p.de.any():
            continue
        for f, mat in regras:
            m = f(p) & p.de & (tom >= 0) & (True if tudo else pele)
            if m.any():
                out[m, :3] = T['pal'][mat][np.clip(tom[m], 0, 6)]; out[m, 3] = 255
    return out


def aparado(im, fx, fy):
    ys, xs = np.nonzero(im[..., 3])
    if not len(xs):
        return None
    a, b = int(ys.min()), int(xs.min())
    return fx + b, fy + a, im[a:ys.max() + 1, b:xs.max() + 1]


def tabela(raca):
    return dict(mapa=tons(), pele=PELE[raca], pal={n: F.PALETA[i] for i, n in enumerate(F.NOMES)})


def da_cabeca(raca, so):
    F.AMOSTRAS[0], F.SS = 11, 2
    qs = C.quadros_de(raca); reps = C.agrupa(qs); corpo = np.load(os.path.join(C.MAPAS, C.CORPO[raca] + '.npz'))
    c, onde, malhas = C.cena_de_cabeca(raca, [], (180, 180, 90, 150)); T = tabela(raca)
    if raca == 'casco':      # a grade da boca é outra peça
        malhas = [o for o in malhas if o.get('g') != 'boca1' or bpy.data.objects.remove(o)]
    marca_lugar(malhas); mat = material_lugar(); tmp = os.path.join(tempfile.mkdtemp(prefix='rahal_marca_'), 'x'); base = []
    for q in reps:
        c.rotation_quaternion = q; t = C.tira(malhas, tmp); l = le_lugar(malhas, mat, tmp + '.exr')
        x0, y0, px, z = t; h, w = z.shape; base.append((x0, y0, px, z, l[y0:y0 + h, x0:x0 + w], *prepara(px, T)))
    for nome, regras in MARCAS[raca].items():
        if so and nome not in so:
            continue
        feitos = []
        for x0, y0, px, z, l, tom, pele in base:
            r = aparado(pinta(l, tom, pele, {'cabeca': regras}, nome in TUDO, T), x0, y0)
            feitos.append(r and (r[0], r[1], r[2], z[r[1] - y0:r[1] - y0 + r[2].shape[0], r[0] - x0:r[0] - x0 + r[2].shape[1]]))
        C.espalha('%s_m_%s' % (raca, nome), qs, feitos, onde, corpo)


def do_corpo(corpo, so):
    raca = {'andarilho': 'humano'}.get(H.DO_CORPO[corpo], H.DO_CORPO[corpo])
    lug = np.load(os.path.join(C.MAPAS, corpo + '_lugar.npz')); qs = C.quadros_de(raca); C.limpa_cores(raca); T = tabela(raca); folhas, L = {}, {}
    for t in qs:
        if t['suf'] not in folhas:
            b = os.path.join(H.SAIDA, corpo + '_base' + t['suf']); folhas[t['suf']] = (json.load(open(b + '.json'))['quadros'], np.array(Image.open(b + '.png').convert('RGBA')))
        pos, im = folhas[t['suf']]
        if t['k'] not in pos:
            continue
        ax, ay, w, h, fx, fy = pos[t['k']]; px = im[ay:ay + h, ax:ax + w]; k = '%s|%s|%d' % (t['fam'], t['q'], t['li'])
        l0, (bx, by) = lug[k].astype(np.float32), lug[k + 'x']; l = np.full((h, w, 4), -1, np.float32)
        ya, yb, xa, xb = max(fy, by), min(fy + h, by + l0.shape[0]), max(fx, bx), min(fx + w, bx + l0.shape[1])
        l[ya - fy:yb - fy, xa - fx:xb - fx] = l0[ya - by:yb - by, xa - bx:xb - bx]
        tom, pele = prepara(px, T)
        for nome, ossos in MARCAS[corpo].items():
            if so and nome not in so:
                continue
            r = aparado(pinta(l, tom, pele, ossos, nome in TUDO, T), fx, fy)
            if r:
                L.setdefault((nome, t['suf']), []).append((t['k'], r[2].tobytes(), r[0], r[1], r[2], None))
    for (nome, suf), l in L.items():
        C.grava(os.path.join(C.SAIDA, '%s_m_%s%s' % (corpo, nome, suf)), l)


def main(quem, so):
    (da_cabeca if quem in C.CORPO else do_corpo)(quem, so)
