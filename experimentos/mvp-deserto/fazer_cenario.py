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
    'pano_azul': '#4e6478', 'tamara': '#6a2e3e', 'tinta_vermelha': '#9a3a2a',
    'minerio_ferro': '#7a3a26', 'ferro_escuro': '#3c3432', 'malaquita': '#3e8a6a', 'malaquita_clara': '#62b48c',
    'cobre_nativo': '#c0703a', 'sal_bloco': '#ece6d8', 'sal_sombra': '#c8bea8',
    'barro': '#b88a5c', 'barro_escuro': '#8e6440', 'reboco': '#d2b48a', 'telha': '#8a4a30', 'porta_escura': '#2a1c14',
    'folha_palmeira': '#5e7a3a', 'folha_escura': '#3e5a2a', 'tronco_palmeira': '#7a5e3e', 'tinta_azul': '#3e6a8a', 'reboco_branco': '#e2d6bc',
    'toldo_verde': '#5a7a5a', 'toldo_azul': '#4e6a8a', 'garrafa_verde': '#4a7a4a', 'garrafa_ambar': '#a86a2a', 'pano_roxo': '#6a4a6a',
})
fs.MANCHAS.update({'barro_m': (0.05, [(0.0, 'barro_escuro'), (0.35, 'barro'), (0.7, 'reboco')])})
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


# ---------- a cidade (Ponto Final) ----------
def _porta(raiz, x, y, w, h, nome='porta'):
    caixa(nome + '_vao', (w, 2, h), (x, y - 0.6, h / 2), 'porta_escura', raiz, 0.3)
    caixa(nome + '_batente', (w + 6, 3, 4), (x, y - 1, h + 2), 'madeira_escura', raiz, 0.6)
    for s in (-1, 1):
        caixa(nome + '_lado%d' % s, (3, 3, h), (x + s * (w / 2 + 1.5), y - 1, h / 2), 'madeira_escura', raiz, 0.5)


@peca('casa_barro', 360, 330, 180, 250, 0, 1.0)
def casa_barro(raiz):
    """Casa de adobe com teto reto, vigas saindo da parede, porta com toldo e janela de tábua."""
    L, P, H = 240, 150, 128
    caixa('paredes', (L, P, H), (0, 0, H / 2), 'barro_m', raiz, 3, dobra=1.4)
    caixa('teto', (L + 8, P + 8, 8), (0, 0, H + 4), 'barro_escuro', raiz, 2, dobra=0.8)
    caixa('platibanda', (L + 10, P + 10, 6), (0, 0, H + 10), 'barro', raiz, 1.5, dobra=0.6)
    for k in range(6):   # vigas de madeira saindo pela frente
        tubo('viga%d' % k, 3, 3, 14, (-100 + k * 40, -P / 2 - 6, H - 8), 'madeira_escura', raiz, rot=(r(90), 0, 0), lados=8)
    _porta(raiz, -50, -P / 2, 40, 82)
    caixa('janela', (34, 2, 28), (52, -P / 2 - 0.6, 76), 'porta_escura', raiz, 0.4)
    for s in (-1, 1):
        caixa('folha%d' % s, (16, 2, 30), (52 + s * 26, -P / 2 - 2, 76), 'madeira', raiz, 0.6, rot=(0, 0, r(-25 * s)))
    caixa('toldo_casa', (70, 40, 3), (-50, -P / 2 - 18, 96), 'toldo', raiz, 1, rot=(r(-18), 0, 0), dobra=0.6)
    for s in (-1, 1):
        tubo('vara%d' % s, 1.4, 1.4, 96, (-50 + s * 32, -P / 2 - 36, 94), 'madeira_escura', raiz, lados=6)
    tubo('tanque', 16, 16, 30, (70, 20, H + 44), 'ferrugem', raiz, lados=16)   # caixa d'água e esteira no teto
    caixa('esteira_teto', (60, 30, 2), (-50, 20, H + 15), 'pano', raiz, 0.8, rot=(0, 0, r(12)), dobra=0.6)
    for i, (x, h) in enumerate(((10, 18), (22, 14), (100, 22))):   # potes de barro na frente
        tubo('pote%d' % i, 6, 8, h, (x, -P / 2 - 14, h), 'jarro', raiz, lados=14)
        anel('boca%d' % i, 5, 1, (x, -P / 2 - 14, h), 'jarro', raiz)


@peca('casa_chapa', 330, 300, 165, 230, 0, 1.0)
def casa_chapa(raiz):
    """Barraco de chapa: paredes de folhas onduladas, telhado inclinado de ferrugem, porta de lata."""
    L, P, H = 210, 140, 112
    for k in range(7):   # folhas de chapa lado a lado, cada uma de um tom
        caixa('folha%d' % k, (L / 7 + 1, 3, H), (-L / 2 + (k + 0.5) * L / 7, -P / 2, H / 2), 'chapa' if k % 3 else 'lata', raiz, 0.6, dobra=0.6)
    caixa('fundo', (L, P - 4, H), (0, 2, H / 2), 'chapa', raiz, 1, dobra=0.5)
    caixa('telhado', (L + 22, P + 30, 4), (0, -4, H + 14), 'ferrugem', raiz, 1, rot=(r(9), 0, 0), dobra=0.8)
    for k in range(9):
        caixa('onda%d' % k, (3, P + 30, 1.6), (-L / 2 - 6 + k * (L + 12) / 8, -4, H + 17), 'ferrugem_clara', raiz, 0.4, rot=(r(9), 0, 0))
    _porta(raiz, 40, -P / 2 - 1, 38, 80)
    caixa('porta_lata', (30, 2, 74), (58, -P / 2 - 12, 37), 'lata_clara', raiz, 0.6, rot=(0, 0, r(-38)))
    caixa('janela_c', (30, 2, 22), (-50, -P / 2 - 1.6, 70), 'vidro', raiz, 0.4)
    tubo('chamine', 5, 5, 40, (-70, 10, H + 46), 'metal', raiz, lados=10)
    for i in range(3):
        caixa('pneu%d' % i, (24, 24, 6), (-60 + i * 8, -P / 2 - 26, 4 + i * 7), 'borracha', raiz, 3)


# barraca e bar em duas partes (o fundo e a frente do balcão), para quem atende ficar no meio
def _barraca(raiz, toldo, fundo, frente, parte):
    """Barraca da feira: balcão de tábua, quatro postes, toldo listrado atrás e a mercadoria."""
    L, P = 170, 90
    if parte == 'frente':
        caixa('balcao', (L, 30, 44), (0, -P / 2 + 15, 22), 'madeira', raiz, 1.2)
        caixa('tampo', (L + 8, 34, 4), (0, -P / 2 + 15, 46), 'madeira_escura', raiz, 0.8)
        for x in (-L / 2, L / 2):
            caixa('poste_f%d' % x, (5, 5, 130), (x, -P / 2, 65), 'madeira_escura', raiz, 0.8)
        frente()
    else:
        for x in (-L / 2, L / 2):
            caixa('poste_t%d' % x, (5, 5, 130), (x, P / 2, 65), 'madeira_escura', raiz, 0.8)
        for k in range(6):   # toldo listrado só na metade de trás: a mercadoria do balcão fica à vista
            caixa('listra%d' % k, (L / 6 + 1, P * 0.55, 3), (-L / 2 + (k + 0.5) * L / 6, P * 0.24, 136), toldo if k % 2 else 'toldo2', raiz, 0.6, rot=(r(-14), 0, 0), dobra=0.6)
        caixa('franja', (L + 4, 3, 10), (0, -P * 0.04, 130), toldo, raiz, 0.6, dobra=0.5)
        caixa('fundo_b', (L, 6, 80), (0, P / 2, 40), 'lona_tenda', raiz, 1, dobra=0.8)
        fundo()


def _armas_fundo(raiz):
    for i in range(5):   # lanças e espadas encostadas num cavalete
        tubo('haste%d' % i, 1.4, 1.4, 96, (-60 + i * 14, 30, 100), 'madeira' if i % 2 else 'metal', raiz, rot=(r(-10), 0, 0), lados=6)
    caixa('cavalete', (90, 4, 4), (-32, 28, 70), 'madeira_escura', raiz, 0.5)
    bola('escudo', 16, (60, 34, 70), 'chapa', raiz, esc=(1, 0.25, 1))
    bola('umbigo', 4, (60, 30, 70), 'metal', raiz)


def _armas_frente(raiz):
    for i, x in enumerate((-40, 0, 40)):   # facas e espadas no balcão
        caixa('lamina%d' % i, (30, 3, 1.5), (x, -30, 49), 'metal', raiz, 0.4, rot=(0, 0, r(12 * (i - 1))))
        caixa('cabo%d' % i, (9, 3.4, 3), (x - 18, -30, 49.5), 'couro', raiz, 0.5, rot=(0, 0, r(12 * (i - 1))))


def _util_fundo(raiz):
    for i, (x, y) in enumerate(((-50, 30), (-24, 30), (-37, 30))):
        caixa('caixa%d' % i, (24, 20, 18), (x, y, 9 + (18 if i == 2 else 0)), 'madeira', raiz, 1)
    caixa('pa', (4, 4, 70), (60, 34, 40), 'madeira', raiz, 0.5, rot=(0, r(12), 0))
    caixa('pa_lamina', (16, 2, 20), (66, 34, 6), 'metal', raiz, 0.5)
    for i in range(3):
        bola('saco%d' % i, 12, (40 + i * 6, 24 - i * 8, 10), 'pano', raiz, esc=(1, 0.9, 1.2))


def _util_frente(raiz):
    anel('rolo_corda', 9, 3, (20, -28, 50), 'corda', raiz)
    anel('rolo_corda2', 7, 2.5, (20, -28, 55), 'corda', raiz)
    tubo('lampiao_b', 4, 4, 12, (-30, -30, 56), 'sal', raiz, lados=10)


def _roupas_fundo(raiz):
    tubo('varal', 0.8, 0.8, 150, (-75, 20, 112), 'corda', raiz, rot=(0, r(90), 0), lados=6)
    for i, cor in enumerate(('pano_roxo', 'toldo_verde', 'pano', 'tinta_vermelha', 'pano_azul')):   # roupas penduradas
        caixa('roupa%d' % i, (22, 3, 34 + (i % 2) * 8), (-60 + i * 30, 20, 92 - (i % 2) * 4), cor, raiz, 1.2, dobra=0.6)


def _roupas_frente(raiz):
    for i, (x, cor) in enumerate(((-45, 'couro'), (5, 'pano'), (45, 'couro'))):   # chapéus no balcão
        tubo('aba_c%d' % i, 12, 12, 1.5, (x, -30, 50), cor, raiz, lados=18)
        bola('copa_c%d' % i, 7, (x, -30, 52), cor, raiz, esc=(1, 1, 0.8))


for _nome, _toldo, _f, _r in (('armas', 'tinta_vermelha', _armas_fundo, _armas_frente), ('utilidades', 'toldo_azul', _util_fundo, _util_frente),
                              ('roupas', 'toldo_verde', _roupas_fundo, _roupas_frente)):
    for _parte in ('fundo', 'frente'):
        def _faz(raiz, t=_toldo, f=_f, fr=_r, p=_parte):
            _barraca(raiz, t, lambda: f(raiz), lambda: fr(raiz), p)
        peca('barraca_%s_%s' % (_nome, _parte), 260, 260, 130, 190, 0, 1.0)(_faz)


def _bar(raiz, parte):
    """O bar "A Última Gota": parede de adobe com prateleira de garrafas, balcão comprido, pérgola e a placa."""
    L, P, H = 380, 170, 150
    if parte == 'fundo':
        caixa('parede_fundo', (L, 20, H), (0, P / 2, H / 2), 'barro_m', raiz, 3, dobra=1.2)
        for s in (-1, 1):
            caixa('parede_lado%d' % s, (20, P, H * 0.7), (s * L / 2, 0, H * 0.35), 'barro_m', raiz, 3, dobra=1.0)
        for z in (70, 100):   # prateleiras com garrafas de vidro
            caixa('prateleira%d' % z, (220, 12, 4), (-40, P / 2 - 14, z), 'madeira_escura', raiz, 0.6)
            for i in range(11):
                cor = ('garrafa_verde', 'garrafa_ambar', 'vidro')[i % 3]
                tubo('garrafa%d_%d' % (z, i), 3, 3, 14, (-140 + i * 20, P / 2 - 14, z + 16), cor, raiz, lados=8)
                tubo('gargalo%d_%d' % (z, i), 1.2, 1.2, 5, (-140 + i * 20, P / 2 - 14, z + 21), cor, raiz, lados=6)
        caixa('pano_bar', (L * 0.9, 40, 3), (0, P / 2 - 26, 156), 'lona_tenda', raiz, 1, dobra=1.0)
        for k in range(10):
            caixa('franja_bar%d' % k, (L / 10, 3, 12), (-L / 2 + (k + 0.5) * L / 10, P / 2 - 46, 148), 'tinta_vermelha' if k % 2 else 'toldo2', raiz, 0.5)
        for i in range(3):
            tubo('barril_bar%d' % i, 12, 12, 30, (L / 2 - 30, 40 + i * 14, 30 + i * 4), 'madeira', raiz, lados=16)
            anel('aro_bar%d' % i, 12.3, 1, (L / 2 - 30, 40 + i * 14, 22 + i * 4), 'metal', raiz)
    else:
        caixa('balcao_bar', (280, 34, 56), (-40, 20, 28), 'madeira', raiz, 1.5)
        caixa('tampo_bar', (290, 40, 5), (-40, 20, 58), 'madeira_escura', raiz, 1)
        for i in range(4):   # canecas no balcão
            tubo('caneca%d' % i, 3.5, 3.5, 8, (-130 + i * 50, 14, 68), 'lata', raiz, lados=10)
        for x in (-L / 2 + 10, -60, 60, L / 2 - 10):
            caixa('poste_bar%d' % x, (6, 6, 150), (x, -P / 2 - 20, 75), 'madeira_escura', raiz, 0.8)
        for k in range(5):   # pérgola de vigas: dá sombra e deixa ver o balcão
            caixa('viga_bar%d' % k, (L + 30, 6, 5), (0, -P / 2 - 20 + k * (P + 20) / 4, 152), 'madeira_escura', raiz, 0.8)
        for k in range(3):
            caixa('trave_bar%d' % k, (6, P + 40, 5), (-L / 2 + 10 + k * (L - 20) / 2, -10, 147), 'madeira', raiz, 0.8)
        caixa('placa', (90, 4, 34), (120, -P / 2 - 46, 172), 'madeira', raiz, 1)   # a placa: uma garrafa pintada e uma gota
        tubo('placa_garrafa', 5, 5, 20, (106, -P / 2 - 49, 182), 'garrafa_verde', raiz, rot=(0, r(90), 0), lados=8)
        bola('placa_gota', 5, (140, -P / 2 - 49, 172), 'agua', raiz, esc=(0.8, 0.4, 1.2))


@peca('bar_fundo', 520, 420, 260, 320, 0, 1.0)
def bar_fundo(raiz):
    _bar(raiz, 'fundo')


@peca('bar_frente', 520, 420, 260, 320, 0, 1.0)
def bar_frente(raiz):
    _bar(raiz, 'frente')


@peca('mesa_bar', 160, 130, 80, 92, 20, 1.0)
def mesa_bar(raiz):
    tubo('tampo_m', 26, 26, 4, (0, 0, 44), 'madeira', raiz, lados=20)
    tubo('pe_m', 3, 4, 42, (0, 0, 42), 'madeira_escura', raiz, lados=10)
    tubo('base_m', 12, 12, 3, (0, 0, 3), 'madeira_escura', raiz, lados=16)
    for k in range(3):   # banquinhos em volta
        a = k * 2.2 + 0.4
        tubo('banco%d' % k, 9, 9, 3, (math.cos(a) * 42, math.sin(a) * 42, 28), 'madeira', raiz, lados=14)
        for j in range(3):
            b2 = j * 2.1
            tubo('perna%d_%d' % (k, j), 1.2, 1.2, 27, (math.cos(a) * 42 + math.cos(b2) * 6, math.sin(a) * 42 + math.sin(b2) * 6, 27), 'madeira_escura', raiz, lados=6)
    tubo('caneca_m', 3.5, 3.5, 8, (-6, 4, 54), 'lata', raiz, lados=10)
    tubo('garrafa_m', 3, 3, 14, (8, -4, 60), 'garrafa_ambar', raiz, lados=8)


@peca('muro_barro', 260, 120, 130, 86, 0, 1.0)
def muro_barro(raiz):
    caixa('muro', (220, 22, 46), (0, 0, 23), 'barro_m', raiz, 3, dobra=1.4)
    for k in range(5):
        caixa('tijolo%d' % k, (16, 23, 8), (-90 + k * 44 + (k % 2) * 10, 0, 48), 'barro_escuro', raiz, 1.5)


@peca('bandeirola', 120, 200, 60, 170, 8, 1.0)
def bandeirola(raiz):
    tubo('mastro', 2, 2, 150, (0, 0, 150), 'madeira_escura', raiz, lados=8)
    caixa('bandeira', (40, 2, 26), (22, 0, 130), 'tinta_vermelha', raiz, 0.6, dobra=0.8)
    caixa('faixa_b', (40, 2.2, 6), (22, 0, 130), 'toldo2', raiz, 0.4)


@peca('casa_sobrado', 380, 420, 190, 300, 0, 1.0)
def casa_sobrado(raiz):
    """Sobrado de adobe: térreo largo, andar de cima recuado com varanda de madeira e escada por fora."""
    L, P, H = 230, 150, 108
    caixa('terreo', (L, P, H), (0, 0, H / 2), 'barro_m', raiz, 3, dobra=1.4)
    caixa('laje', (L + 8, P + 8, 7), (0, 0, H + 3), 'barro_escuro', raiz, 2)
    L2, P2, H2 = 150, 100, 86
    caixa('andar', (L2, P2, H2), (30, 20, H + H2 / 2 + 6), 'reboco', raiz, 3, dobra=1.0)
    caixa('teto2', (L2 + 8, P2 + 8, 7), (30, 20, H + H2 + 9), 'barro_escuro', raiz, 2)
    caixa('platibanda2', (L2 + 10, P2 + 10, 6), (30, 20, H + H2 + 15), 'barro', raiz, 1.5)
    caixa('varanda', (L2 + 20, 26, 4), (30, -P2 / 2 + 8, H + 10), 'madeira', raiz, 0.8)
    for k in range(7):
        tubo('balaustre%d' % k, 1.2, 1.2, 22, (30 - L2 / 2 - 6 + k * (L2 + 12) / 6, -P2 / 2 - 4, H + 34), 'madeira_escura', raiz, lados=6)
    caixa('corrimao', (L2 + 16, 3, 3), (30, -P2 / 2 - 4, H + 34), 'madeira_escura', raiz, 0.6)
    _porta(raiz, 30, -P2 / 2 + 20, 30, 64, 'porta2')
    for k in range(6):   # escada pela lateral esquerda
        caixa('degrau%d' % k, (26, 14, 6), (-L / 2 - 16, -40 + k * 16, 8 + k * 17), 'barro_escuro', raiz, 1)
    caixa('muro_escada', (6, 100, 6), (-L / 2 - 30, 0, 60), 'barro', raiz, 1, rot=(r(-46), 0, 0))
    _porta(raiz, 40, -P / 2, 40, 80)
    for x in (-70, -20):
        caixa('janela%d' % x, (26, 2, 26), (x, -P / 2 - 0.6, 66), 'porta_escura', raiz, 0.4)
        caixa('verga%d' % x, (32, 4, 4), (x, -P / 2 - 1.4, 82), 'madeira_escura', raiz, 0.5)
    caixa('janela_alta', (24, 2, 22), (-20, -P2 / 2 + 19.4, H + 60), 'porta_escura', raiz, 0.4)
    for k in range(5):
        tubo('viga%d' % k, 3, 3, 12, (-95 + k * 48, -P / 2 - 6, H - 8), 'madeira_escura', raiz, rot=(r(90), 0, 0), lados=8)
    caixa('roupa', (40, 1, 18), (-20, -P2 / 2 - 2, H + 58), 'pano_azul', raiz, 0.5, dobra=0.5)
    tubo('varal', 0.6, 0.6, 70, (-60, -P2 / 2 - 2, H + 68), 'corda', raiz, rot=(0, r(90), 0), lados=4)


@peca('casa_cupula', 300, 330, 150, 240, 0, 1.0)
def casa_cupula(raiz):
    """Casa branca de cúpula: paredes caiadas, cúpula de barro, janela redonda e porta azul."""
    L, P, H = 170, 160, 96
    caixa('paredes', (L, P, H), (0, 0, H / 2), 'reboco_branco', raiz, 4, dobra=0.9)
    bola('cupula', 74, (0, 0, H), 'barro', raiz, esc=(1, 1, 0.72), seg=28)
    anel('base_cupula', 72, 3, (0, 0, H + 2), 'barro_escuro', raiz)
    bola('remate', 7, (0, 0, H + 56), 'barro_escuro', raiz)
    caixa('porta_azul', (36, 3, 70), (-30, -P / 2 - 0.8, 35), 'tinta_azul', raiz, 0.8)
    bola('arco', 18, (-30, -P / 2 - 0.6, 70), 'tinta_azul', raiz, esc=(1, 0.08, 0.6))
    anel('janela_redonda', 12, 2.4, (40, -P / 2 - 1, 62), 'tinta_azul', raiz, rot=(r(90), 0, 0))
    bola('vidro_r', 11, (40, -P / 2 - 0.5, 62), 'porta_escura', raiz, esc=(1, 0.1, 1))
    for i, x in enumerate((-70, 10, 70)):
        tubo('vaso%d' % i, 7, 9, 16, (x, -P / 2 - 14, 16), 'jarro', raiz, lados=12)
        bola('planta%d' % i, 9, (x, -P / 2 - 14, 22), 'folha_palmeira', raiz, esc=(1, 1, 0.8))


@peca('galpao', 480, 340, 240, 250, 0, 1.0)
def galpao(raiz):
    """Galpão comprido de chapa: telhado de duas águas, porta de correr, caixotes e um tambor."""
    L, P, H = 340, 160, 110
    for k in range(12):
        caixa('folha%d' % k, (L / 12 + 1, 3, H), (-L / 2 + (k + 0.5) * L / 12, -P / 2, H / 2), 'chapa' if k % 4 else 'lata', raiz, 0.6, dobra=0.6)
    caixa('fundo', (L, P - 4, H), (0, 2, H / 2), 'chapa', raiz, 1, dobra=0.5)
    for s in (-1, 1):
        caixa('agua%d' % s, (L + 16, P / 2 + 14, 4), (0, s * (P / 4 + 4), H + 24), 'ferrugem', raiz, 1, rot=(r(-22 * s), 0, 0), dobra=0.7)
    caixa('cumeeira', (L + 18, 8, 6), (0, 0, H + 40), 'ferrugem_clara', raiz, 1)
    for s in (-1, 1):   # empenas triangulares (fechadas por cima)
        caixa('empena%d' % s, (4, P, 34), (s * L / 2, 0, H + 16), 'chapa', raiz, 0.6)
    caixa('porta_correr', (90, 3, 92), (40, -P / 2 - 3, 46), 'lata_clara', raiz, 0.8)
    caixa('trilho', (200, 4, 4), (60, -P / 2 - 4, 94), 'metal', raiz, 0.4)
    caixa('vao', (60, 2, 88), (-30, -P / 2 - 0.8, 44), 'porta_escura', raiz, 0.3)
    for i, (x, z) in enumerate(((-120, 0), (-96, 0), (-108, 30))):
        caixa('caixote%d' % i, (26, 26, 26), (x, -P / 2 - 26, 13 + z), 'madeira', raiz, 1.5)
    tubo('tambor', 14, 14, 36, (140, -P / 2 - 24, 36), 'ferrugem_clara', raiz, lados=16)
    caixa('letreiro', (90, 3, 20), (-60, -P / 2 - 2, H - 12), 'madeira_escura', raiz, 0.6)


@peca('caixa_dagua', 220, 360, 110, 300, 26, 1.0)
def caixa_dagua(raiz):
    """Caixa d'água alta: quatro pernas de ferro em xis, tanque de chapa rebitada e escada."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            tubo('perna%d%d' % (sx, sy), 3, 3.4, 150, (sx * 30, sy * 30, 150), 'ferrugem', raiz, lados=8)
    for z in (50, 110):
        for s in (-1, 1):
            caixa('xis%d%d' % (z, s), (84, 2, 2), (0, -30, z), 'ferrugem', raiz, 0.4, rot=(0, r(35 * s), 0))
            caixa('xis_l%d%d' % (z, s), (2, 84, 2), (-30, 0, z), 'ferrugem', raiz, 0.4, rot=(r(35 * s), 0, 0))
    tubo('tanque', 42, 42, 62, (0, 0, 214), 'lata', raiz, lados=24)
    for k in range(3):
        anel('cinta%d' % k, 42.5, 1.6, (0, 0, 160 + k * 24), 'ferrugem_clara', raiz)
    bola('tampa_tanque', 42, (0, 0, 214), 'ferrugem', raiz, esc=(1, 1, 0.3), seg=24)
    for k in range(9):
        caixa('degrau%d' % k, (12, 2, 2), (18, -34, 14 + k * 18), 'metal', raiz, 0.2)
    for s in (-1, 1):
        caixa('trilho%d' % s, (2, 2, 160), (18 + s * 6, -34, 84), 'metal', raiz, 0.2)
    tubo('cano', 2.4, 2.4, 150, (-20, -26, 152), 'metal', raiz, lados=8)


@peca('portal', 400, 340, 200, 260, 0, 1.0)
def portal(raiz):
    """O portal do Ponto Final: dois pilares de adobe, uma viga com telhadinho e a tábua pendurada."""
    for s in (-1, 1):
        caixa('pilar%d' % s, (44, 44, 170), (s * 130, 0, 85), 'barro_m', raiz, 3, dobra=1.0)
        caixa('capitel%d' % s, (52, 52, 10), (s * 130, 0, 175), 'barro_escuro', raiz, 2)
        bola('lanterna%d' % s, 6, (s * 130, -26, 140), 'jarro', raiz)
    caixa('viga', (320, 14, 14), (0, 0, 160), 'madeira_escura', raiz, 1)
    caixa('telhadinho', (330, 40, 4), (0, 0, 172), 'ferrugem', raiz, 1, rot=(r(8), 0, 0))
    for s in (-1, 1):
        tubo('corrente%d' % s, 0.8, 0.8, 22, (s * 40, -4, 152), 'metal', raiz, lados=4)
    caixa('tabua', (110, 4, 26), (0, -4, 118), 'madeira', raiz, 1)
    for k in range(5):   # as letras pintadas: risquinhos brancos (o nome não cabe em pixel)
        caixa('letra%d' % k, (10, 1, 12), (-40 + k * 20, -6.6, 118), 'toldo2', raiz, 0.3)
    for s in (-1, 1):
        monte_areia(raiz, s * 150, 10, 40, 30, 6)


@peca('palmeira', 260, 330, 130, 290, 12, 1.0)
def palmeira(raiz):
    """Tamareira: tronco em anéis, curvo, coroa de folhas caindo e cachos de tâmara."""
    j = vazio('tronco0', (0, 0, 0), raiz, (r(6), r(4), 0))
    for k in range(7):
        tubo('anel%d' % k, 7 - k * 0.35, 7.6 - k * 0.35, 30, (0, 0, 30), 'tronco_palmeira', j, lados=10)
        j = vazio('tj%d' % k, (0, 0, 28), j, (r(3), r(2), 0))
    for k in range(9):
        a = r(k * 40)
        f = vazio('folha_base%d' % k, (0, 0, 4), j, (0, 0, a))
        for m, (comp, cai) in enumerate(((24, 20), (22, 26), (20, 30))):
            caixa('folha%d_%d' % (k, m), (14 - m * 3, comp, 1.4), (0, comp / 2, 0), 'folha_palmeira' if k % 2 else 'folha_escura', f, 0.6, dobra=0.4)
            f = vazio('fj%d_%d' % (k, m), (0, comp, 0), f, (r(-cai), 0, 0))
    for s in (-1, 1):
        bola('cacho%d' % s, 6, (s * 8, -4, -4), 'tamara', raiz if False else j, esc=(1, 1, 1.4))
    monte_areia(raiz, 0, 0, 34, 24, 5)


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


# ---------- v49: o Cemitério de Naves e o Posto da Guilda ----------
@peca('nave', 420, 300, 210, 214, 0, 1.6)
def nave(raiz0):
    """Casco de uma nave de Sefar meio enterrado, tombado de lado: chapas rebitadas, o rombo do porão com as costelas
    à mostra (onde os Cascos dormiam), vigias redondas e o mastro quebrado."""
    raiz = vazio('nave_giro', (0, 0, 0), raiz0, (r(-12), 0, r(-8)))
    bola('casco_n', 1, (0, 0, 14), 'chapa', raiz, esc=(150, 46, 42), seg=32)
    bola('convés', 1, (0, 6, 50), 'madeira_escura', raiz, esc=(128, 30, 6), seg=24)
    for k in range(7):   # as juntas das chapas
        x = -96 + k * 32
        rr = 44 * math.sqrt(max(0.05, 1 - (x / 150) ** 2))
        anel('junta_n%d' % k, rr, 1.1, (x, 0, 14), 'ferrugem', raiz, rot=(0, r(90), 0))
    for k, x in enumerate((-90, -50, 70, 105)):
        tubo('vigia_n%d' % k, 4.4, 4.4, 2, (x, -40, 26), 'metal', raiz, rot=(r(90), 0, 0), lados=12)
        tubo('vidro_n%d' % k, 3.2, 3.2, 2.6, (x, -40.4, 26), 'vidro', raiz, rot=(r(90), 0, 0), lados=12)
    bola('rombo', 1, (12, -38, 20), 'brasa', raiz, esc=(30, 10, 22))
    for a in range(5):   # costelas na frente do rombo
        caixa('costela_n%d' % a, (3, 4, 44), (-12 + a * 12, -45, 20), 'ferrugem', raiz, 1, rot=(0, r(-8 + a * 4), 0))
    caixa('quilha', (290, 6, 8), (0, 0, -22), 'ferrugem', raiz, 2)
    tubo('mastro_n', 3.6, 2.6, 100, (-30, 6, 150), 'madeira_escura', raiz, rot=(r(18), 0, 0), lados=10)
    caixa('verga', (4, 60, 3), (-30, -6, 130), 'madeira_escura', raiz, 0.6, rot=(r(18), 0, r(10)))
    caixa('vela_rasgada', (2, 44, 30), (-31, -8, 110), 'pano', raiz, 1, rot=(r(22), 0, 0), dobra=1.6)
    for x, y, rx, ry, h in ((-130, 30, 70, 50, 26), (0, 40, 110, 50, 22), (140, 30, 80, 50, 24), (20, -50, 160, 30, 12)):
        monte_areia(raiz0, x, y, rx, ry, h)


@peca('ancora', 160, 170, 80, 132, 18, 1.5)
def ancora(raiz0):
    """Âncora enorme de uma nave, cravada na areia e torta."""
    raiz = vazio('ancora_giro', (0, 0, 0), raiz0, (r(-8), r(-16), r(20)))
    tubo('haste', 4, 4, 74, (0, 0, 72), 'ferrugem', raiz, lados=10)
    anel('argola', 9, 2.2, (0, 0, 80), 'ferrugem', raiz, rot=(r(90), 0, 0))
    caixa('cepo', (44, 5, 5), (0, 0, 62), 'madeira_escura', raiz, 1)
    caixa('braco_a', (50, 6, 6), (0, 0, 4), 'ferrugem', raiz, 2)
    for s in (-1, 1):
        caixa('ponta_a%d' % s, (6, 6, 20), (25 * s, 0, 12), 'ferrugem', raiz, 2, rot=(0, r(-20 * s), 0))
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=7, radius2=0, depth=12)
        fs._fim(bpy.context.active_object, 'unha%d' % s, 'ferrugem', raiz, (28 * s, 0, 24), (0, r(-20 * s), 0), liso=False)
    monte_areia(raiz0, 0, 0, 40, 26, 12)


@peca('mastro', 120, 260, 60, 226, 10, 1.6)
def mastro(raiz0):
    """Mastro quebrado saindo da areia, com uma verga torta e um farrapo de vela."""
    raiz = vazio('mastro_giro', (0, 0, 0), raiz0, (r(-10), r(8), 0))
    tubo('mastro', 4.4, 3.2, 120, (0, 0, 118), 'madeira_escura', raiz, lados=10)
    caixa('verga_m', (64, 4, 4), (0, 0, 98), 'madeira_escura', raiz, 0.8, rot=(0, r(12), 0))
    caixa('farrapo', (40, 1.4, 34), (4, 2, 78), 'pano', raiz, 1, rot=(0, r(10), r(6)), dobra=2.0)
    monte_areia(raiz0, 0, 0, 26, 18, 8)


@peca('estabulo', 360, 260, 180, 196, 0, 1.6)
def estabulo(raiz):
    """O estábulo da Guilda: cerca de madeira, telhado de lona sobre postes, cocho de comida e bebedouro."""
    for x in (-100, 100):
        for y in (-50, 50):
            tubo('poste_e%d_%d' % (x, y), 2.8, 2.8, 70, (x, y, 70), 'madeira_escura', raiz, lados=8)
    caixa('toldo_e', (214, 114, 3), (0, 0, 72), 'lona_tenda', raiz, 1, rot=(r(-8), 0, 0), dobra=1.2)
    for y in (-60, 60):   # cerca dos lados
        for z in (12, 26):
            caixa('cerca_x%d_%d' % (y, z), (220, 2.4, 3), (0, y, z), 'madeira', raiz, 0.5)
    for z in (12, 26):
        caixa('cerca_y%d' % z, (2.4, 120, 3), (110, 0, z), 'madeira', raiz, 0.5)
    caixa('cocho', (60, 14, 10), (-40, 40, 5), 'madeira', raiz, 1)
    caixa('feno', (54, 10, 4), (-40, 40, 11), 'galho', raiz, 1.4, dobra=0.8)
    caixa('bebedouro', (50, 16, 9), (50, 40, 4.5), 'madeira_escura', raiz, 1)
    caixa('agua_beb', (44, 11, 1), (50, 40, 8.5), 'agua', raiz, 0.3)
    caixa('fardo_e1', (22, 16, 14), (80, -30, 7), 'pano', raiz, 2, dobra=0.6)
    caixa('fardo_e2', (20, 14, 12), (60, -36, 6), 'lona_tenda', raiz, 2, dobra=0.6)
    monte_areia(raiz, 0, 0, 120, 70, 4)


@peca('bandeira_guilda', 90, 230, 45, 200, 8, 1.6)
def bandeira_guilda(raiz):
    """O mastro com a flâmula da Guilda das Caravanas (azul com a faixa clara)."""
    tubo('haste_g', 1.8, 1.6, 120, (0, 0, 120), 'madeira_escura', raiz, lados=8)
    caixa('flamula', (46, 2, 26), (23, 0, 104), 'pano_azul', raiz, 0.6, dobra=0.8)
    caixa('faixa_g', (46, 2.4, 5), (23, 0, 104), 'toldo2', raiz, 0.3)
    monte_areia(raiz, 0, 0, 14, 10, 4)


# ---------- v55: o mundo que muda (a bandeira de cada dono, a barricada, o varal) e as ruínas do vazio ----------
@peca('bandeira_bando', 90, 230, 45, 200, 8, 1.6)
def bandeira_bando(raiz):
    """O pano do bando: preto, rasgado na ponta, com a queimadura da maça no meio."""
    tubo('haste_b', 2.2, 1.7, 116, (0, 0, 116), 'galho', raiz, rot=(0, r(3), 0), lados=7)
    caixa('pano_b1', (30, 2, 28), (17, 0, 98), 'brasa', raiz, 0.6, rot=(0, r(4), 0), dobra=1.2)
    for k, (z, c) in enumerate(((107, 20), (98, 12), (89, 17))):
        caixa('tira_b%d' % k, (c, 2, 7), (30 + c / 2, 0, z), 'brasa', raiz, 0.5, rot=(0, r(6 - k * 6), 0), dobra=1.0)
    bola('queima_b', 6.5, (18, -2, 98), 'toldo', raiz, esc=(1, 0.3, 1))
    bola('cranio_b', 5, (0, -1, 120), 'osso', raiz, esc=(1, 0.9, 1.1))
    monte_areia(raiz, 0, 0, 14, 10, 4)


@peca('bandeira_ferrugem', 90, 230, 45, 200, 8, 1.6)
def bandeira_ferrugem(raiz):
    """O estandarte da Ferrugem: lona cor de ferrugem com a roda de engrenagem."""
    tubo('haste_f', 2.0, 2.0, 120, (0, 0, 120), 'metal', raiz, lados=8)
    caixa('travessa', (48, 3, 3), (20, 0, 116), 'metal', raiz, 0.4)
    caixa('pano_f', (40, 2, 48), (22, 0, 90), 'toldo', raiz, 0.6, dobra=0.7)
    anel('roda_f', 11, 2.4, (22, -2.4, 92), 'ferro_escuro', raiz, rot=(r(90), 0, 0))
    for k in range(8):
        a = k * math.pi / 4
        caixa('dente%d' % k, (4, 2, 4), (22 + math.cos(a) * 14, -2.6, 92 + math.sin(a) * 14), 'ferro_escuro', raiz, 0.3, rot=(0, -a, 0))
    monte_areia(raiz, 0, 0, 14, 10, 4)


@peca('bandeira_moradores', 90, 230, 45, 200, 8, 1.6)
def bandeira_moradores(raiz):
    """O pano de quem mora: retalhos costurados, cada um trouxe o seu."""
    tubo('haste_m', 2.0, 1.6, 114, (0, 0, 114), 'madeira', raiz, lados=8)
    cores = ('toldo2', 'tinta_azul', 'toldo_verde', 'pano_roxo', 'pano', 'toldo')
    for k, c in enumerate(cores):
        caixa('retalho%d' % k, (15, 2, 14), (9 + (k % 3) * 14, 0, 102 - (k // 3) * 13), c, raiz, 0.4, dobra=0.5)
    monte_areia(raiz, 0, 0, 14, 10, 4)


@peca('barricada', 200, 130, 100, 96, 0, 1.4)
def barricada(raiz):
    """Barricada de ferro velho: carcaça de carroça, chapa, estacas apontadas para fora e sacos de areia."""
    caixa('chapa1', (58, 4, 34), (-34, 4, 17), 'chapa', raiz, 1, rot=(r(-10), 0, r(5)))
    caixa('chapa2', (50, 4, 28), (18, 6, 14), 'ferrugem', raiz, 1, rot=(r(-14), 0, r(-6)))
    caixa('tabua1', (72, 4, 8), (28, -2, 28), 'madeira', raiz, 1, rot=(0, r(-7), 0))
    anel('roda_c', 17, 3, (52, -6, 17), 'madeira_escura', raiz, rot=(r(78), 0, r(12)))
    for k in range(6):
        tubo('ponta%d' % k, 2.6, 0.5, 44, (-60 + k * 23, -20, 30), 'galho', raiz, rot=(r(-48), 0, r(k * 7 - 18)), lados=6)
    for k in range(5):
        bola('saco%d' % k, 9, (-62 + k * 19, -11, 5), 'lona_tenda' if k % 2 else 'pano', raiz, esc=(1.25, 0.8, 0.6))
    monte_areia(raiz, 0, 4, 78, 22, 5)


@peca('varal', 190, 150, 95, 118, 0, 1.4)
def varal(raiz):
    """Varal de roupa: sinal de que alguém mora ali e pretende ficar."""
    for s in (-1, 1):
        tubo('pau%d' % s, 2, 1.6, 62, (s * 52, 0, 62), 'madeira_escura', raiz, rot=(0, r(4 * s), 0), lados=7)
    tubo('corda_v', 0.7, 0.7, 104, (52, 0, 58), 'corda', raiz, rot=(0, r(90), 0), lados=6)
    for x, w, h, c in ((-36, 18, 26, 'pano'), (-14, 15, 20, 'tinta_azul'), (8, 20, 30, 'toldo2'), (32, 14, 18, 'pano_roxo')):
        caixa('roupa%d' % x, (w, 1.6, h), (x, 0, 57 - h / 2), c, raiz, 0.5, dobra=0.9)
    tubo('bacia', 11, 8, 7, (24, -18, 7), 'lata', raiz, lados=14)


@peca('ruina_porta', 170, 230, 85, 196, 0, 1.6)
def ruina_porta(raiz):
    """Uma porta de pedra em pé no meio do nada, sem parede de lado nenhum. A soleira está gasta de pé."""
    for s in (-1, 1):
        caixa('ombreira%d' % s, (16, 18, 84), (s * 30, 0, 42), 'pedra', raiz, 2.5, rot=(0, r(1.5 * s), 0))
        caixa('base%d' % s, (24, 26, 10), (s * 30, 0, 5), 'pedra_escura', raiz, 2)
    caixa('verga_p', (88, 20, 15), (0, 0, 91), 'pedra', raiz, 2.5, rot=(0, r(2), 0))
    caixa('remate', (50, 16, 9), (-4, 0, 103), 'pedra_escura', raiz, 2, rot=(0, r(2), 0))
    caixa('soleira', (48, 24, 5), (0, -2, 2.5), 'pedra_escura', raiz, 2)
    caixa('folha', (40, 4, 74), (13, -17, 39), 'madeira_escura', raiz, 1, rot=(0, 0, r(-58)))
    monte_areia(raiz, -36, 10, 38, 22, 9)
    monte_areia(raiz, 44, 8, 30, 18, 7)


@peca('ruina_mao', 260, 260, 130, 206, 0, 1.6)
def ruina_mao(raiz):
    """A mão de uma estátua do tamanho de uma torre, saindo da areia, com a palma para o céu."""
    bola('palma', 1, (0, 0, 28), 'pedra', raiz, esc=(38, 17, 40))
    caixa('pulso', (52, 30, 34), (0, 2, 2), 'pedra', raiz, 6)
    for k, (x, comp, t) in enumerate(((-29, 40, -14), (-10, 52, -4), (10, 47, 5), (28, 18, 15))):
        tubo('dedo%d' % k, 8.4, 7.4, comp, (x + math.sin(r(t)) * comp, -2, 56 + comp), 'pedra', raiz, rot=(0, r(t), 0), lados=12)
        bola('junta%d' % k, 9, (x, -2, 58), 'pedra', raiz)
        if k < 3:
            bola('ponta%d' % k, 7.6, (x + math.sin(r(t)) * comp, -2, 56 + comp), 'pedra', raiz)
    tubo('polegar', 9, 7.5, 42, (66, -7, 58), 'pedra', raiz, rot=(0, r(46), 0), lados=12)
    bola('ponta_pol', 7.8, (66, -7, 58), 'pedra', raiz)
    rocha('caco1', 9, (-58, -20, 3), 'pedra_escura', raiz, (1.3, 0.9, 0.8), 2, 4)
    tubo('dedo_caido', 7.6, 7, 30, (-46, -34, 6), 'pedra', raiz, rot=(0, r(90), r(24)), lados=12)
    monte_areia(raiz, 0, 6, 78, 40, 13)


@peca('ruina_cadeira', 90, 120, 45, 96, 12, 1.8)
def ruina_cadeira(raiz):
    """Uma cadeira de pedra, igual a todas as outras da roda."""
    caixa('encosto', (28, 6, 44), (0, 14, 28), 'pedra_escura', raiz, 2, rot=(r(-6), 0, 0))
    caixa('topo', (32, 8, 6), (0, 16, 51), 'pedra', raiz, 1.5, rot=(r(-6), 0, 0))
    caixa('assento', (30, 30, 7), (0, -2, 17), 'pedra', raiz, 1.5)
    for s in (-1, 1):
        caixa('pe_c%d' % s, (6, 26, 15), (s * 11.5, -3, 7), 'pedra_escura', raiz, 1)
        caixa('braco_c%d' % s, (5, 27, 5), (s * 14.5, -1, 31), 'pedra', raiz, 1)
        caixa('coluna%d' % s, (5, 5, 12), (s * 14.5, -12, 25), 'pedra', raiz, 1)
    monte_areia(raiz, 6, 8, 24, 14, 6)


@peca('ruina_escada', 260, 240, 130, 196, 0, 1.6)
def ruina_escada(raiz):
    """Uma escada que sobe onze degraus e acaba no ar."""
    for k in range(11):
        caixa('degrau%d' % k, (34, 13, 9), (-58 + k * 11.5, 0, 5 + k * 8), 'pedra' if k % 2 else 'pedra_escura', raiz, 1.4)
        if k > 1:
            caixa('miolo%d' % k, (12, 11, k * 8), (-52 + k * 11.5, 2, k * 4), 'pedra', raiz, 1)
    caixa('quebra', (14, 14, 9), (70, -2, 84), 'pedra', raiz, 3, rot=(r(8), r(16), r(12)))
    rocha('caco_e', 11, (84, -14, 4), 'pedra_escura', raiz, (1.3, 1, 0.8), 3, 6)
    monte_areia(raiz, -40, 4, 50, 26, 10)
    monte_areia(raiz, 60, 8, 40, 22, 9)


@peca('ruina_sino', 200, 240, 100, 200, 0, 1.6)
def ruina_sino(raiz):
    """Um sino de bronze maior que um homem, pendurado baixo entre dois pilares. Falta o badalo."""
    for s in (-1, 1):
        caixa('pilar%d' % s, (15, 17, 92), (s * 45, 0, 46), 'pedra', raiz, 3, rot=(0, r(-2 * s), 0))
        caixa('pe%d' % s, (23, 25, 9), (s * 45, 0, 4.5), 'pedra_escura', raiz, 2)
    caixa('trave', (112, 11, 11), (0, 0, 97), 'madeira_escura', raiz, 1.5)
    tubo('sino', 17, 30, 50, (0, 0, 80), 'malaquita', raiz, lados=20)
    bola('coroa', 17, (0, 0, 78), 'malaquita', raiz, esc=(1, 1, 0.6))
    anel('boca_s', 30, 3, (0, 0, 31), 'malaquita_clara', raiz)
    anel('faixa_s', 24, 1.6, (0, 0, 55), 'malaquita_clara', raiz)
    monte_areia(raiz, 0, 8, 70, 30, 8)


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
