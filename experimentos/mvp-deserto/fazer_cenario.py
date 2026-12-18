"""Rahal, mini MVP: peças do cenário do deserto feitas em 3D no Blender e convertidas em pixel art.

Usa o mesmo processo do personagem detalhado (experimentos/sprite-detalhado/fazer_sprite.py): mesma câmera
de cima em 3/4, mesma luz, 5 tons por cor com sombra fria e luz quente, contorno colorido e linhas internas.
1 unidade do Blender = 1 pixel, então tudo fica na mesma escala do andarilho.

Como rodar (Blender como módulo Python: pip install bpy):
    python3 experimentos/mvp-deserto/fazer_cenario.py            # todas as peças
    python3 experimentos/mvp-deserto/fazer_cenario.py onibus     # só algumas
Saída: arte/<peça>.png e arte/cenario.json (tamanho, onde fica o pé de cada peça e os tons da areia).
"""
import json
import math
import os
import random
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'sprite-detalhado'))
import fazer_sprite as fs  # noqa: E402  (carrega o Blender)
import bpy  # noqa: E402
from PIL import Image  # noqa: E402

r = math.radians
ARTE = os.path.join(AQUI, 'arte')

# cores novas do cenário (as do personagem continuam valendo)
fs.COR.update({
    'areia': '#d2a872', 'pedra': '#9a8670', 'pedra_escura': '#74624f', 'sal': '#e6e0d2',
    'galho': '#7e6448', 'ferrugem': '#8e4c2a', 'ferrugem_clara': '#b0703c', 'borracha': '#2e2a28',
    'madeira': '#93714a', 'madeira_escura': '#5e452c', 'agua': '#2c4656', 'corda': '#b89c6a',
    'lata': '#5e8682', 'lata_clara': '#78a09a', 'vidro': '#2a3a40', 'toldo': '#a8563a', 'toldo2': '#d8c8a0',
    'pano': '#c4b48c', 'jarro': '#a8683e', 'brasa': '#3a2a22', 'osso': '#d8ccb0', 'lona_tenda': '#8a7a5a',
    'pano_azul': '#4e6478', 'tinta_vermelha': '#9a3a2a',
    'minerio_ferro': '#7a3a26', 'ferro_escuro': '#3c3432', 'malaquita': '#3e8a6a', 'malaquita_clara': '#62b48c',
    'cobre_nativo': '#c0703a', 'sal_bloco': '#ece6d8', 'sal_sombra': '#c8bea8',
})
fs.MANCHAS.update({
    'onibus': (0.035, [(0.0, 'ferrugem'), (0.36, 'ferrugem_clara'), (0.44, 'lata'), (0.66, 'lata_clara')]),
    'chapa': (0.08, [(0.0, 'ferrugem'), (0.5, 'ferrugem_clara'), (0.7, 'metal')]),
})
fs.SEM_CONTORNO.add('areia')
fs.refaz_paleta()

caixa, bola, tubo, anel, vazio = fs.caixa, fs.bola, fs.tubo, fs.anel, fs.vazio
PECAS = {}


def peca(nome, fw, fh, ox, oy, raio, esc=1.0):
    """Registra uma peça: quadro fw x fh, pé em (ox, oy) e o raio do que bloqueia no chão,
    tudo medido antes da escala esc (que deixa a peça do tamanho certo perto do andarilho)."""
    def deco(f):
        PECAS[nome] = (f, round(fw * esc), round(fh * esc), round(ox * esc), round(oy * esc), round(raio * esc), esc)
        return f
    return deco


ROCHA = None


def rocha(nome, raio, loc, mat, pai, esc, forca=5.0, semente=0):
    global ROCHA
    if ROCHA is None:
        ROCHA = bpy.data.textures.new('rocha', 'CLOUDS')
        ROCHA.noise_scale = 9.0
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=raio)
    o = bpy.context.active_object
    o.scale = esc
    bpy.ops.object.transform_apply(scale=True)
    d = o.modifiers.new('lasca', 'DISPLACE')
    d.texture, d.strength, d.texture_coords = ROCHA, forca, 'OBJECT'
    fs._fim(o, nome, mat, pai, loc, (0, 0, r(semente * 47)), liso=False)
    return o


def monte_areia(pai, x, y, rx, ry, h):
    bola('areia_%d_%d' % (x, y), 1, (x, y, -h * 0.35), 'areia', pai, esc=(rx, ry, h))


@peca('pedra_grande', 200, 150, 100, 112, 46, 1.5)
def pedra_grande(raiz):
    rocha('p1', 30, (-6, 4, 14), 'pedra', raiz, (1.3, 1.0, 0.85), 6, 1)
    rocha('p2', 22, (26, -6, 8), 'pedra_escura', raiz, (1.1, 1.0, 0.8), 5, 2)
    rocha('p3', 14, (-36, -10, 4), 'pedra', raiz, (1.0, 1.0, 0.7), 3, 3)
    rocha('p4', 8, (10, -26, 2), 'pedra_escura', raiz, (1.2, 1.0, 0.7), 2, 4)
    monte_areia(raiz, 0, 0, 52, 34, 8)


@peca('pedra_pequena', 100, 80, 50, 60, 18, 1.3)
def pedra_pequena(raiz):
    rocha('p1', 13, (0, 2, 6), 'pedra', raiz, (1.3, 1.0, 0.8), 3, 5)
    rocha('p2', 7, (16, -6, 3), 'pedra_escura', raiz, (1.0, 1.0, 0.8), 2, 6)


@peca('sal', 120, 70, 60, 46, 0, 1.4)
def sal(raiz):
    rnd = random.Random(8)
    for i in range(9):
        a = rnd.uniform(0, 6.28)
        d = rnd.uniform(0, 28)
        rocha('s%d' % i, rnd.uniform(3, 6), (math.cos(a) * d, math.sin(a) * d * 0.6, 1), 'sal', raiz,
              (1.4, 1.2, 0.5), 1.0, i)


def _veio(raiz, minerio, sem):
    """Afloramento de rocha com o minério aparecendo nas fendas; sem minério quando esgotado."""
    rocha('v1', 28, (-4, 6, 12), 'pedra', raiz, (1.35, 1.0, 0.95), 6, sem)
    rocha('v2', 20, (24, -4, 8), 'pedra_escura', raiz, (1.1, 1.0, 0.9), 5, sem + 1)
    rocha('v3', 13, (-32, -8, 5), 'pedra', raiz, (1.0, 1.0, 0.8), 3, sem + 2)
    rocha('v4', 9, (8, -24, 3), 'pedra_escura', raiz, (1.2, 1.0, 0.7), 2, sem + 3)
    rnd = random.Random(sem * 7)
    if not minerio:
        return
    from mathutils import Vector
    # o minério fica na superfície das duas pedras maiores, no lado que a câmera vê (frente e cima)
    pedras = [((-4, 6, 12), (37.8, 28, 26.6)), ((24, -4, 8), (22, 20, 18))]
    n = 0
    for (cx, cy, cz), (rx, ry, rz) in pedras:
        for k in range(9 if rx > 30 else 5):
            d = Vector((rnd.uniform(-0.9, 0.9), -rnd.uniform(0.35, 1.0), rnd.uniform(0.05, 0.9))).normalized()
            p = (cx + d.x * rx * 0.9, cy + d.y * ry * 0.9, cz + d.z * rz * 0.9)
            if minerio == 'ferro':
                rocha('f%d' % n, rnd.uniform(4, 7), p, 'minerio_ferro' if n % 3 else 'ferro_escuro', raiz, (1.3, 1.0, 0.7), 1.5, n)
            else:
                mat = 'cobre_nativo' if n % 4 == 0 else 'malaquita_clara' if n % 2 else 'malaquita'
                for m in range(3):   # um cacho de três cristais saindo da pedra
                    dd = (d + Vector((rnd.uniform(-0.35, 0.35), rnd.uniform(-0.2, 0.2), rnd.uniform(-0.1, 0.4)))).normalized()
                    alt = rnd.uniform(10, 17)
                    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=rnd.uniform(3.4, 5.2), radius2=0.6, depth=alt)
                    o = bpy.context.active_object
                    q = Vector(p) + dd * alt * 0.45
                    fs._fim(o, 'c%d_%d' % (n, m), mat if m else 'malaquita_clara', raiz, tuple(q), dd.to_track_quat('Z', 'Y').to_euler(), liso=False)
            n += 1


@peca('veio_ferro', 200, 150, 100, 112, 44, 1.5)
def veio_ferro(raiz):
    _veio(raiz, 'ferro', 11)


@peca('veio_cobre', 200, 150, 100, 112, 44, 1.5)
def veio_cobre(raiz):
    _veio(raiz, 'cobre', 21)


@peca('veio_vazio', 200, 150, 100, 112, 44, 1.5)
def veio_vazio(raiz):
    _veio(raiz, None, 11)


@peca('laje_sal', 160, 110, 80, 80, 30, 1.9)
def laje_sal(raiz):
    """Placas de sal empilhadas, rachadas, saindo da crosta branca."""
    rnd = random.Random(31)
    for i, (x, y, w, d, h, rz) in enumerate(((-14, 4, 26, 18, 9, 8), (12, -2, 22, 16, 13, -12), (-2, -14, 18, 12, 6, 20),
                                              (26, 12, 14, 10, 5, 35), (-30, -6, 12, 10, 4, -25))):
        caixa('laje%d' % i, (w, d, h), (x, y, h / 2), 'sal_bloco' if i % 2 == 0 else 'sal_sombra', raiz, 1.4, rot=(r(rnd.uniform(-6, 6)), r(rnd.uniform(-6, 6)), r(rz)))
    for i in range(8):
        a, dd = rnd.uniform(0, 6.28), rnd.uniform(26, 40)
        rocha('sl%d' % i, rnd.uniform(2, 4), (math.cos(a) * dd, math.sin(a) * dd * 0.6, 1), 'sal', raiz, (1.4, 1.2, 0.5), 1.0, i)


def _jaula(raiz, aberta):
    """Jaula de bandido: estrado de madeira, quatro mourões, grades de ferro e teto de tábuas; a porta é a frente."""
    L, P, H = 70, 54, 86
    caixa('estrado', (L + 8, P + 8, 6), (0, 0, 3), 'madeira_escura', raiz, 1.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            caixa('mourao%d%d' % (sx, sy), (6, 6, H + 8), (sx * L / 2, sy * P / 2, (H + 8) / 2), 'madeira', raiz, 1.0)
    caixa('teto', (L + 10, P + 10, 5), (0, 0, H + 6), 'madeira_escura', raiz, 1.0)
    for k in range(4):
        caixa('tabua%d' % k, (L + 12, 9, 2), (0, -P / 2 + 8 + k * 13, H + 10), 'madeira', raiz, 0.6, rot=(0, 0, r(2 * (k % 2) - 1)))
    for lado, n, comp, fixo in (('tras', 7, L, P / 2), ('esq', 5, P, -L / 2), ('dir', 5, P, L / 2), ('frente', 7, L, -P / 2)):
        for i in range(n):
            if lado == 'frente' and aberta and 1 <= i <= 4:
                continue
            u = -comp / 2 + (i + 1) * comp / (n + 1)
            x, y = (u, fixo) if lado in ('tras', 'frente') else (fixo, u)
            tubo('grade_%s%d' % (lado, i), 1.3, 1.3, H - 4, (x, y, H + 2), 'metal', raiz, lados=6)
    for z in (20, H - 6):
        for lado, (x, y, w, d) in (('f', (0, -P / 2, L, 2)), ('t', (0, P / 2, L, 2)), ('e', (-L / 2, 0, 2, P)), ('d', (L / 2, 0, 2, P))):
            if lado == 'f' and aberta:
                continue
            caixa('trave_%s%d' % (lado, z), (w, d, 2.4), (x, y, z), 'ferrugem', raiz, 0.4)
    if aberta:   # a porta arrancada, caída na frente
        caixa('porta', (34, 2, 50), (-6, -P / 2 - 24, 2), 'ferrugem', raiz, 0.6, rot=(r(84), 0, r(12)))
    else:
        caixa('cadeado', (5, 3, 6), (2, -P / 2 - 2, 44), 'ferrugem_clara', raiz, 0.6)


@peca('jaula', 170, 190, 85, 150, 46, 1.5)
def jaula(raiz):
    _jaula(raiz, False)


@peca('jaula_aberta', 170, 190, 85, 150, 46, 1.5)
def jaula_aberta(raiz):
    _jaula(raiz, True)


@peca('mural', 150, 170, 75, 140, 22, 1.5)
def mural(raiz):
    """Mural de contratos: tábua larga em dois postes, com papéis pregados e um telhadinho de chapa."""
    for sx in (-1, 1):
        caixa('poste%d' % sx, (5, 5, 92), (sx * 34, 0, 46), 'madeira_escura', raiz, 0.8)
    caixa('tabua', (76, 5, 46), (0, -1, 62), 'madeira', raiz, 1.0, dobra=0.3)
    caixa('telhado', (88, 16, 3), (0, -2, 90), 'ferrugem', raiz, 0.6, rot=(r(-18), 0, 0))
    rnd = random.Random(5)
    for i, (x, z, w, h) in enumerate(((-22, 70, 18, 22), (2, 74, 16, 18), (24, 66, 18, 24), (-10, 50, 20, 14), (18, 46, 14, 12))):
        caixa('papel%d' % i, (w, 1, h), (x, -4.2, z), 'pano' if i % 2 else 'toldo2', raiz, 0.2, rot=(0, r(rnd.uniform(-6, 6)), 0))
        bola('prego%d' % i, 0.9, (x, -5, z + h / 2 - 2), 'metal', raiz)


@peca('arbusto', 150, 130, 75, 108, 14, 1.7)
def arbusto(raiz):
    rnd = random.Random(3)

    def galho(pai, comp, grossura, nivel, n):
        g = tubo('galho%d' % n, grossura, grossura * 0.7, comp, (0, 0, 0), 'galho', pai, lados=6)
        ponta = vazio('ponta%d' % n, (0, 0, -comp), pai)
        if nivel < 3:
            for k in range(rnd.randint(2, 3)):
                filho = vazio('n%d_%d' % (n, k), (0, 0, 0), ponta,
                              (r(rnd.uniform(25, 50)) * rnd.choice((-1, 1)), r(rnd.uniform(-35, 35)), r(rnd.uniform(0, 360))))
                galho(filho, comp * rnd.uniform(0.55, 0.75), grossura * 0.7, nivel + 1, n * 10 + k + 1)
        return g

    for k in range(6):
        base = vazio('base%d' % k, (rnd.uniform(-5, 5), rnd.uniform(-4, 4), 0), raiz,
                     (r(180 - rnd.uniform(15, 45)), 0, r(k * 60 + rnd.uniform(-15, 15))))
        galho(base, rnd.uniform(24, 34), 2.4, 1, k + 1)
    monte_areia(raiz, 0, 0, 24, 18, 6)


@peca('sucata', 200, 150, 100, 112, 40, 1.5)
def sucata(raiz):
    rnd = random.Random(12)
    monte_areia(raiz, 0, 0, 54, 36, 14)
    for i in range(6):   # chapas tortas
        caixa('chapa%d' % i, (rnd.uniform(22, 36), 2, rnd.uniform(14, 24)),
              (rnd.uniform(-30, 30), rnd.uniform(-14, 18), rnd.uniform(6, 14)), 'chapa', raiz, 0.6,
              rot=(r(rnd.uniform(-60, 60)), r(rnd.uniform(-40, 40)), r(rnd.uniform(0, 180))))
    for i in range(3):   # canos
        tubo('cano%d' % i, 3.2, 3.2, rnd.uniform(34, 46), (rnd.uniform(-26, 20), rnd.uniform(-18, 10), rnd.uniform(10, 18)),
             'metal' if i == 0 else 'ferrugem', raiz, rot=(r(rnd.uniform(70, 100)), 0, r(rnd.uniform(0, 180))), lados=10)
    pneu = anel('pneu', 11, 4.4, (24, -14, 9), 'borracha', raiz, rot=(r(64), r(10), r(20)))
    tubo('engrenagem', 10, 10, 3, (-18, -20, 15), 'metal', raiz, rot=(r(-30), r(10), 0), lados=24)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        caixa('dente%d' % k, (3, 3, 3), (-18 + math.cos(a) * 11.5, -20 + math.sin(a) * 11.5 * 0.87, 13.6 + math.sin(a) * 5.7),
              'metal', raiz, 0.3, rot=(r(-30), r(10), a))
    tubo('lata_velha', 6, 6, 12, (-34, 8, 12), 'lata', raiz, rot=(r(80), 0, r(30)))
    del pneu


@peca('poco', 220, 250, 110, 196, 40, 1.6)
def poco(raiz):
    for fila, (z, rr) in enumerate(((5, 30), (14, 29.5))):
        n = 16
        for k in range(n):
            a = (k + fila * 0.5) / n * 2 * math.pi
            caixa('pedra%d_%d' % (fila, k), (11, 8, 9.5), (math.cos(a) * rr, math.sin(a) * rr, z),
                  'pedra' if (k + fila) % 3 else 'pedra_escura', raiz, 2.0, rot=(0, 0, a + math.pi / 2))
    tubo('agua', 23, 23, 2, (0, 0, 13), 'agua', raiz, lados=24)
    tubo('fundo', 25, 25, 20, (0, 0, 15), 'vidro', raiz, lados=24)
    for s in (-1, 1):
        caixa('poste%d' % s, (6, 6, 64), (36 * s, 0, 32), 'madeira', raiz, 1.0)
        caixa('apoio%d' % s, (5, 14, 5), (36 * s, 0, 6), 'madeira_escura', raiz, 1.0)
    tubo('eixo', 3, 3, 78, (39, 0, 56), 'madeira_escura', raiz, rot=(0, r(90), 0), lados=10)
    caixa('manivela', (3, 3, 12), (42, -6, 52), 'metal', raiz, 0.5, rot=(r(30), 0, 0))
    anel('corda_enrolada', 4.2, 1.6, (0, 0, 56), 'corda', raiz, rot=(0, r(90), 0), esc=(2.2, 1, 1))
    tubo('corda', 0.9, 0.9, 30, (6, 0, 54), 'corda', raiz, lados=6)
    for s in (-1, 1):   # telhado de duas águas, de tábuas encostadas
        caixa('telhado%d' % s, (90, 40, 3), (0, s * 16.4, 61.5), 'madeira', raiz, 0.8, rot=(r(35 * s), 0, 0))
        for k in range(4):
            caixa('junta%d_%d' % (s, k), (91, 1.2, 1.0), (0, s * (6 + k * 8.2), 68.2 - k * 5.75 + 1.6), 'madeira_escura',
                  raiz, 0.2, rot=(r(35 * s), 0, 0))
    caixa('cumeeira', (92, 4, 4), (0, 0, 72), 'madeira_escura', raiz, 0.6)
    balde = vazio('balde', (-22, -30, 0), raiz)
    tubo('balde_corpo', 7.5, 6, 13, (0, 0, 13), 'madeira', balde, lados=14)
    anel('balde_aro', 7.4, 0.8, (0, 0, 10), 'metal', balde)
    anel('balde_alca', 6, 0.6, (0, 0, 13), 'metal', balde, rot=(r(90), 0, 0), esc=(1, 1, 1))
    monte_areia(raiz, 0, 0, 46, 40, 6)


@peca('barril', 80, 100, 40, 84, 14, 2.2)
def barril(raiz):
    tubo('barril', 12, 12, 32, (0, 0, 32), 'ferrugem', raiz, lados=20)
    for z in (8, 24):
        anel('aro%d' % z, 12.2, 1.0, (0, 0, z), 'metal', raiz)
    tubo('tampa', 11.4, 11.4, 1, (0, 0, 33), 'chapa', raiz, lados=20)
    tubo('bujao', 2, 2, 2, (5, 3, 34.5), 'metal', raiz, lados=8)


@peca('caixote', 90, 90, 45, 72, 16, 1.9)
def caixote(raiz):
    caixa('caixote', (26, 22, 20), (0, 0, 10), 'madeira', raiz, 1.2)
    for z in (4, 16):
        caixa('ripa%d' % z, (27, 23, 3), (0, 0, z), 'madeira_escura', raiz, 0.5)
    caixa('pano', (20, 18, 3), (2, 0, 21), 'pano', raiz, 1.4, rot=(0, r(4), r(10)), dobra=0.6)


@peca('onibus', 380, 300, 190, 214, 0, 1.75)
def onibus(raiz):
    o = vazio('onibus', (0, 0, 0), raiz, (0, 0, r(-4)))
    caixa('carroceria', (270, 72, 78), (0, 0, 56), 'onibus', o, 12)
    caixa('saia', (262, 66, 8), (0, 0, 18), 'ferrugem', o, 2)
    caixa('teto', (250, 64, 6), (0, 0, 96), 'onibus', o, 3)
    for lado in (-1, 1):
        for k in range(7):
            caixa('janela%d_%d' % (lado, k), (26, 2, 22), (-96 + k * 30, 36 * lado, 70), 'vidro', o, 1.2)
        caixa('faixa%d' % lado, (262, 1.6, 4), (0, 36.4 * lado, 54), 'toldo2', o, 0.4)
        for x in (-84, 84):    # rodas meio enterradas
            tubo('roda%d_%d' % (lado, x), 17, 17, 10, (x, 33 * lado + 5 * lado, 14), 'borracha', o, rot=(r(90), 0, 0), lados=20)
            tubo('calota%d_%d' % (lado, x), 7, 7, 11, (x, 33 * lado + 5.6 * lado, 14), 'metal', o, rot=(r(90), 0, 0), lados=12)
    caixa('para_brisa', (2, 60, 28), (135.5, 0, 72), 'vidro', o, 1.5)
    caixa('para_choque', (6, 74, 8), (136, 0, 24), 'metal', o, 1.5)
    for s in (-1, 1):
        bola('farol%d' % s, 4.6, (136, 24 * s, 40), 'sal', o, esc=(0.5, 1, 1))
    caixa('porta', (24, 2, 50), (112, -36.4, 45), 'vidro', o, 1.0)
    # bagageiro com caixotes e barril
    for x in (-110, 110):
        caixa('trilho%d' % x, (4, 66, 3), (x, 0, 103), 'metal', o, 0.6)
    caixa('trilho_lado1', (224, 3, 3), (0, -31, 103), 'metal', o, 0.6)
    caixa('trilho_lado2', (224, 3, 3), (0, 31, 103), 'metal', o, 0.6)
    caixa('carga1', (34, 30, 22), (-70, 6, 110), 'madeira', o, 1.2)
    caixa('carga2', (28, 26, 18), (-36, -6, 108), 'madeira_escura', o, 1.2)
    caixa('lona_carga', (60, 44, 16), (40, 4, 106), 'pano', o, 6, dobra=1.0)
    tubo('barril_teto', 11, 11, 28, (90, 14, 129), 'ferrugem', o, lados=16)
    # toldo listrado na frente, com postes, e a bancada da Zuleica
    for k in range(11):
        caixa('toldo%d' % k, (12.2, 58, 2.2), (-68 + k * 12, -62, 82), 'toldo' if k % 2 else 'toldo2', o, 0.4,
              rot=(r(-16), 0, 0))
    for x in (-70, 54):
        tubo('poste_toldo%d' % x, 2.2, 2.2, 74, (x, -90, 74), 'madeira_escura', o, lados=8)
    caixa('bancada', (84, 18, 26), (-10, -70, 13), 'madeira', o, 1.6)
    caixa('tampo', (90, 22, 3), (-10, -70, 27.5), 'madeira_escura', o, 0.8)
    for k, x in enumerate((-40, -26, -12, 6, 22)):
        if k % 2:
            tubo('jarro%d' % k, 4.2, 5.0, 10, (x, -72, 39), 'jarro', o, lados=12)
        else:
            caixa('pacote%d' % k, (8, 7, 6), (x, -72, 32), 'pano', o, 1.2)
    tubo('cantil_bancada', 5, 5, 11, (34, -70, 40), 'cantil', o, lados=14)
    # areia acumulada contra o ônibus
    for x, y, rx, ry, h in ((-84, 40, 40, 22, 20), (84, 42, 36, 20, 18), (-120, -20, 28, 30, 14), (130, 30, 24, 26, 12)):
        monte_areia(o, x, y, rx, ry, h)


@peca('tenda', 260, 220, 130, 170, 46, 1.6)
def tenda(raiz0):
    """Barraca de lona dos bandidos: duas águas, com a entrada triangular virada para a câmera."""
    raiz = vazio('tenda_giro', (0, 6, 0), raiz0, (0, 0, r(90)))
    # as duas águas da lona: sobem do chão até a cumeeira, em forma de A
    for s in (-1, 1):
        caixa('lona%d' % s, (100, 86, 2.4), (0, s * 23.5, 36), 'lona_tenda', raiz, 0.8, rot=(r(-56 * s), 0, 0), dobra=1.4)
        tubo('estaca%d' % s, 1.8, 1.8, 76, (52 * s, 0, 74), 'madeira_escura', raiz, lados=8)
        tubo('corda_t%d' % s, 0.6, 0.6, 50, (52 * s, 0, 72), 'corda', raiz, rot=(r(150), r(-40 * s), 0), lados=6)
    tubo('cumeeira_t', 2, 2, 108, (54, 0, 72), 'madeira_escura', raiz, rot=(0, r(90), 0), lados=8)
    # a ponta da frente fica aberta: um triângulo escuro de sombra
    me = bpy.data.meshes.new('porta')
    me.from_pydata([(-49, -46, 0), (-49, 46, 0), (-49, 0, 70)], [], [(0, 1, 2)])
    porta = bpy.data.objects.new('porta_tenda', me)
    bpy.context.scene.collection.objects.link(porta)
    fs._fim(porta, 'porta_tenda', 'brasa', raiz, (0, 0, 0), (0, 0, 0), liso=False)
    caixa('saco_dormir', (40, 22, 7), (-20, 8, 4), 'pano_azul', raiz, 3, dobra=0.5)
    monte_areia(raiz0, 0, 0, 60, 60, 6)
    monte_areia(raiz, 0, 0, 70, 46, 6)


@peca('fogueira', 120, 110, 60, 76, 22, 1.4)
def fogueira(raiz):
    """Fogueira apagada (o fogo e a luz são desenhados no jogo, animados)."""
    for k in range(10):
        a = k / 10 * 2 * math.pi
        rocha('pedra%d' % k, 5.5, (math.cos(a) * 20, math.sin(a) * 20, 2), 'pedra' if k % 2 else 'pedra_escura', raiz,
              (1.2, 1.0, 0.8), 1.5, k)
    for k in range(4):
        tubo('lenha%d' % k, 2.6, 2.2, 30, (math.cos(k * 1.6) * 10, math.sin(k * 1.6) * 10, 4), 'madeira_escura', raiz,
             rot=(r(90), 0, k * 1.6 + 0.3), lados=8)
    bola('brasas', 11, (0, 0, -1), 'brasa', raiz, esc=(1, 1, 0.25))


@peca('lampiao', 70, 200, 35, 176, 8, 1.6)
def lampiao(raiz):
    """Poste de madeira com um lampião pendurado (a chama acende à noite, no jogo)."""
    caixa('poste_l', (6, 6, 110), (0, 0, 55), 'madeira', raiz, 1.0)
    caixa('braco_l', (22, 4, 4), (9, 0, 106), 'madeira_escura', raiz, 0.8)
    tubo('gancho', 0.6, 0.6, 6, (18, 0, 104), 'metal', raiz, lados=6)
    tubo('lampiao_base', 4.2, 4.2, 3, (18, 0, 86), 'metal', raiz, lados=12)
    tubo('lampiao_vidro', 3.6, 3.6, 10, (18, 0, 96), 'sal', raiz, lados=12)
    bola('lampiao_teto', 4.4, (18, 0, 97), 'metal', raiz, esc=(1, 1, 0.5))
    for k in range(3):
        caixa('pe_l%d' % k, (3, 14, 3), (math.cos(k * 2.1) * 6, math.sin(k * 2.1) * 6, 5), 'madeira_escura', raiz, 0.5,
              rot=(r(40), 0, k * 2.1))
    monte_areia(raiz, 0, 0, 12, 9, 4)


@peca('cisterna', 360, 330, 180, 250, 0, 1.0)
def cisterna(raiz):
    """A cisterna: caixa d'água de metal sobre pernas, torneira com balde e a barraca da Dona Celeste."""
    tubo('tanque', 46, 46, 70, (-40, 20, 150), 'onibus', raiz, lados=28)
    bola('tampa_tanque', 46, (-40, 20, 150), 'chapa', raiz, esc=(1, 1, 0.22))
    for k in range(3):
        anel('aro_tanque%d' % k, 46.6, 1.4, (-40, 20, 90 + k * 25), 'metal', raiz)
    for x, y in ((-72, -10), (-8, -10), (-72, 50), (-8, 50)):
        caixa('perna%d_%d' % (x, y), (6, 6, 80), (x, y, 40), 'madeira_escura', raiz, 1.0)
    caixa('travessa1', (70, 3, 3), (-40, -10, 40), 'madeira', raiz, 0.5, rot=(0, r(30), 0))
    caixa('travessa2', (70, 3, 3), (-40, -10, 40), 'madeira', raiz, 0.5, rot=(0, r(-30), 0))
    for k in range(8):   # escada
        caixa('degrau%d' % k, (12, 2, 2), (2, -14, 8 + k * 10), 'madeira', raiz, 0.4)
    for s in (-1, 1):
        caixa('lado_escada%d' % s, (2, 2, 84), (2 + 6 * s, -14, 42), 'madeira_escura', raiz, 0.4)
    tubo('cano_tanque', 2, 2, 60, (-40, -20, 82), 'metal', raiz, lados=8)
    caixa('torneira', (3, 8, 3), (-40, -24, 24), 'metal', raiz, 0.6)
    tubo('balde_c', 7, 6, 12, (-40, -30, 12), 'metal', raiz, lados=14)
    # barraca da Dona Celeste: toldo azul, bancada com potes e cestos de tâmaras
    for s in (-1, 1):
        tubo('poste_b%d' % s, 2.2, 2.2, 80, (60 + 46 * s, -40, 80), 'madeira_escura', raiz, lados=8)
        tubo('poste_bt%d' % s, 2.2, 2.2, 90, (60 + 46 * s, 30, 90), 'madeira_escura', raiz, lados=8)
    caixa('toldo_b', (104, 82, 2.4), (60, -5, 84), 'pano_azul', raiz, 0.6, rot=(r(-8), 0, 0), dobra=0.6)
    caixa('bancada_b', (80, 20, 26), (60, -34, 13), 'madeira', raiz, 1.4)
    caixa('tampo_b', (86, 24, 3), (60, -34, 27.5), 'madeira_escura', raiz, 0.8)
    for k, x in enumerate((30, 44, 58, 74, 88)):
        if k % 2:
            tubo('pote%d' % k, 4.4, 5.2, 10, (x, -36, 39), 'jarro', raiz, lados=12)
        else:
            tubo('cesto%d' % k, 6, 5, 7, (x, -36, 36), 'galho', raiz, lados=12)
            bola('tamaras%d' % k, 5, (x, -36, 36), 'rolo', raiz, esc=(1, 1, 0.45))
    caixa('saco_farinha', (16, 12, 18), (112, -20, 9), 'pano', raiz, 4, dobra=0.6)
    for x, y, rx, ry, h in ((-40, 20, 70, 50, 8), (60, 0, 70, 50, 5)):
        monte_areia(raiz, x, y, rx, ry, h)


@peca('ossada', 500, 300, 240, 220, 0, 1.0)
def ossada(raiz0):
    """Costelas de um bicho gigante meio enterradas na areia: um marco no meio do deserto."""
    raiz = vazio('ossada_giro', (0, 0, 0), raiz0, (0, 0, r(-28)))
    tubo('espinha', 6, 4, 300, (150, 10, 10), 'osso', raiz, rot=(0, r(90), r(-6)), lados=12)
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=12, radius2=2, depth=46)
    fs._fim(bpy.context.active_object, 'chifre', 'osso', raiz, (214, -10, 52), (r(-30), r(50), 0))
    # cada costela é um arco: sai da espinha, abre para o lado e volta para dentro lá em cima
    for k in range(9):
        x = -130 + k * 32
        alt = 1.0 - abs(k - 3.5) * 0.13
        for s in (-1, 1):
            junta = vazio('costela%d_%d' % (k, s), (x, 10 + s * 5, 8), raiz, (r(-60 * s), 0, 0))
            for seg, (comp, curva) in enumerate(((44 * alt, 26), (40 * alt, 30), (36 * alt, 30), (26 * alt, 26))):
                tubo('costela%d_%d_%d' % (k, s, seg), 3.8 - seg * 0.6, 3.2 - seg * 0.6, comp + 2, (0, 0, 0), 'osso', junta,
                     rot=(r(180), 0, 0), lados=8)
                junta = vazio('jc%d_%d_%d' % (k, s, seg), (0, 0, comp), junta, (r(curva * s), 0, 0))
    bola('cranio_g', 40, (176, 0, 18), 'osso', raiz, esc=(1.4, 1, 0.8))
    for s in (-1, 1):
        bola('olho_g%d' % s, 9, (190 + 14 * s, -28, 30), 'brasa', raiz, esc=(1, 0.6, 0.8))
    for x, y, rx, ry, h in ((-120, 30, 60, 40, 14), (60, 20, 90, 50, 12), (180, 10, 60, 50, 10)):
        monte_areia(raiz, x, y, rx, ry, h)


@peca('caixa_ferramentas', 70, 60, 35, 46, 0, 1.0)
def caixa_ferramentas(raiz):
    caixa('caixa_f', (24, 14, 12), (0, 0, 6), 'tinta_vermelha', raiz, 1.4)
    caixa('alca_f', (14, 2, 3), (0, 0, 14), 'metal', raiz, 0.5)
    caixa('trinco_f', (3, 1, 3), (0, -7.4, 8), 'metal', raiz, 0.3)


@peca('esteira', 120, 90, 60, 60, 0, 1.0)
def esteira(raiz):
    caixa('esteira', (34, 70, 3), (0, 0, 1.5), 'galho', raiz, 1.0, dobra=0.3)
    caixa('cobertor', (32, 36, 5), (0, 14, 4), 'pano_azul', raiz, 2.5, dobra=0.8)
    caixa('travesseiro', (24, 12, 7), (0, -26, 5), 'pano', raiz, 3)


def de_uma(nome):
    f, fw, fh, ox, oy, raio, esc = PECAS[nome]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fs.MATS.clear()
    fs.DOBRA = None
    global ROCHA
    ROCHA = None
    fs.FW, fs.FH, fs.OX, fs.OY = fw, fh, ox, oy
    raiz = vazio('raiz', (0, 0, 0))
    f(raiz)
    raiz.scale = (esc, esc, esc)
    fs.cena()
    tmp = tempfile.mkdtemp(prefix='rahal_cen_')
    b = os.path.join(tmp, nome)
    for qual in ('luz', 'cor', 'prof'):
        fs.render('%s_%s.png' % (b, qual), qual)
    img = fs.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
    Image.fromarray(img).save(os.path.join(ARTE, nome + '.png'))
    print('pronto:', nome, flush=True)
    return {'tam': [fw, fh], 'pe': [ox, oy], 'raio': raio}


def main():
    os.makedirs(ARTE, exist_ok=True)
    pedidas = [a for a in sys.argv[1:] if not a.startswith('-')] or list(PECAS)
    arq = os.path.join(ARTE, 'cenario.json')
    info = json.load(open(arq)) if os.path.exists(arq) else {'pecas': {}}
    for nome in pedidas:
        info['pecas'][nome] = de_uma(nome)
    # os 5 tons da areia, para o chão do jogo usar exatamente as mesmas cores
    info['areia'] = ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in fs.PALETA[fs.NOMES.index('areia')]]
    info['sal'] = ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in fs.PALETA[fs.NOMES.index('sal')]]
    with open(arq, 'w') as f:
        json.dump(info, f, indent=1)


if __name__ == '__main__':
    main()
