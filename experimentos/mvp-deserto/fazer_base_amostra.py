# Amostra (23/12/2026): as peças da base no dobro da resolução, só para as imagens do plano. Nada aqui está no jogo; espera o sim do Caio.
# Rode: python3 fazer_base_amostra.py PASTA [peça ...] --amostras=11   (as imagens do plano saem de montar_base_amostra.py)
import sys, os, math, random
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 'sprite-detalhado')]
SAIDA = sys.argv[1]; PEDIDAS = [a for a in sys.argv[2:] if not a.startswith('-')]
fonte = open(os.path.join(AQUI, 'fazer_casa_amostra.py')).read()
exec(compile(fonte[:fonte.index('um(casa,')], 'casa', 'exec'))   # a casa de barro aprovada como estilo, com os tons dela
cone = C.tubo   # vai de cima (r1) para baixo (r2)
fs.COR.update({'agua_l': '#5a96a4', 'tl_c': '#d8c8a0', 'lona_c': '#c2ae84', 'lona_e': '#a08a62', 'lona_r': '#a8563a', 'brasa_v': '#f08a30', 'brasa_c': '#ffd060', 'terra_u': '#5e4028', 'verde_h': '#6c8c42', 'verde_c': '#8eac58', 'pele_b': '#c49a6c', 'pele_e': '#8e623c', 'carne': '#9a4434', 'carne_c': '#c47058'})
fs.refaz_paleta()
P = {}
C.monte_areia = lambda *a: None   # o chão é o do jogo
def peca(nome, w, h, ox, oy, esc=1.6):
    def d(f): P[nome] = (f, (w, h, ox, oy), esc); return f
    return d
def vara(n, a, b, q, m, raiz, lados=8):   # pau reto entre dois pontos, em qualquer direção
    a, b = D.Vector(a), D.Vector(b); d = b - a; o = tubo(n, q, q * .85, d.length, tuple((a + b) / 2), m, raiz, lados=lados); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
def capim(raiz, rnd, n, xs, y):
    for i in range(n):
        x = rnd.uniform(*xs); yy = y - rnd.uniform(0, 6)
        curvo('cap%d' % i, raiz, [(x, yy, 0), (x + rnd.uniform(-2, 2), yy, 5), (x + rnd.uniform(-5, 5), yy - 1, rnd.uniform(7, 12))], [1, .8, .2], 'palha_t' if i % 3 else 'folha_escura', 4)

@peca('marco', 120, 200, 60, 168)
def marco(raiz):   # a estaca que diz: aqui tem dono
    vara('p', (0, 0, 0), (1, 0, 82), 3.6, 'galho', raiz, 10); caixa('tb', (40, 4, 17), (0, -4, 58), 'madeira', raiz, 1.4, rot=(0, r(-5), 0), dobra=.6)
    for s in (-1, 1): bola('pr%d' % s, 1.3, (s * 15, -6.6, 58 + s * 1.3), 'ferro_escuro', raiz, seg=8)
    vara('r1', (-9, -6.4, 53), (0, -6.4, 64), .9, 'madeira_escura', raiz); vara('r2', (0, -6.4, 64), (9, -6.4, 54), .9, 'madeira_escura', raiz); vara('r3', (-6, -6.4, 55), (6, -6.4, 56), .8, 'madeira_escura', raiz)
    for i in range(4): caixa('pn%d' % i, (7.4, 1.2, 15 - i * 1.6), (6 + i * 6.6, 0, 75 - i * .9), 'toldo' if i % 2 == 0 else 'tl_c' if 'tl_c' in fs.COR else 'toldo2', raiz, .5, rot=(0, r(9), r(8 * (i % 2))), dobra=1)
    anel('co', 4.4, 1, (0, 0, 70), 'corda', raiz)
    for k in range(6): C.rocha('pd%d' % k, 6, (math.cos(k * 1.05) * 9, math.sin(k * 1.05) * 7, 2), 'pedra' if k % 2 else 'pedra_escura', raiz, (1.2, 1, .8), 1.5, k)

@peca('tenda', 400, 400, 200, 270, 1.75)
def tenda(raiz):
    rnd = random.Random(3); H = 74; W = 58; T = 52
    for s in (-1, 1):   # as duas águas, em panos costurados
        for i in range(5):
            y = -T + 10.4 + i * 20.8
            caixa('ln%d_%d' % (s, i), (2.6, 21.4, 95), (s * W / 2, y, H / 2), 'lona_c' if (i + (s > 0)) % 2 else 'lona_e', raiz, .8, rot=(0, r(-38 * s), 0), dobra=1.8)
        caixa('rm%d' % s, (1, 17, 15), (s * (W / 2 + 4), -14 * s, H / 2 + 4), 'lona_r' if s > 0 else 'pano_azul', raiz, .4, rot=(0, r(-38 * s), r(8)))
        vara('va%d' % s, (s * 5, s * 0 - T - 3, 86), (-s * W, -T - 3, 0), 2.1, 'galho', raiz); vara('vb%d' % s, (s * 5, T, 86), (-s * W, T, 0), 2.1, 'galho', raiz)
        for i in range(3):
            y = -T + 8 + i * 44; vara('cd%d%d' % (s, i), (s * W * .72, y, 24), (s * (W + 24), y - 6, 0), .7, 'corda', raiz, 5); vara('es%d%d' % (s, i), (s * (W + 24), y - 6, 7), (s * (W + 21), y - 6, 0), 1.6, 'madeira_escura', raiz)
    vara('cm', (0, -T - 10, 78), (0, T + 8, 78), 2.3, 'madeira_escura', raiz)
    D.malha('fd', raiz, [(-44, -T + 22, 0), (44, -T + 22, 0), (0, -T + 22, 64)], [(0, 1, 2)], ['porta_escura'])
    for s in (-1, 1): D.malha('ab%d' % s, raiz, [(s * 57, -T - 1, 0), (s * 27, -T - 9, 0), (s * 19, -T - 4, 30), (0, -T - 1, 74), (s * 30, -T - 1, 36)], [(0, 1, 2, 3, 4)], ['lona_c'])
    caixa('tp', (46, 62, 1.6), (0, -T - 14, 1), 'pano_roxo', raiz, .5, dobra=.8)
    for i in range(5): caixa('tq%d' % i, (46.4, 3, 1.8), (0, -T - 38 + i * 11, 1.2), 'toldo2' if i % 2 else 'toldo', raiz, .3, dobra=.8)
    bola('al', 9, (-9, -T + 6, 6), 'roupa_z', raiz, esc=(1.5, .8, .7)); tubo('lp', 4, 4, 9, (24, -T - 12, 6), 'luz_l', raiz, lados=10); tubo('lc', 5, 2, 4, (24, -T - 12, 12.4), 'ferro_escuro', raiz, lados=10)
    capim(raiz, rnd, 14, (-86, -40), -T); C.monte_areia(raiz, 50, 6, 30, 44, 6)

@peca('fogo', 200, 190, 100, 140, 1.6)
def fogo(raiz):
    for k in range(11): C.rocha('pd%d' % k, 6.4, (math.cos(k * .571) * 24, math.sin(k * .571) * 21, 3), 'pedra' if k % 3 else 'pedra_escura', raiz, (1.2, 1, .9), 1.8, k)
    for k in range(5): vara('ln%d' % k, (math.cos(k * 1.26) * 17, math.sin(k * 1.26) * 15, 2), (0, 0, 13), 2.6, 'madeira_escura' if k % 2 else 'galho', raiz)
    for k, (x, z, q) in enumerate(((0, 12, 9), (-6, 9, 6), (7, 9, 6), (2, 23, 6), (-3, 20, 4.6), (1, 32, 3))): bola('fg%d' % k, q, (x, -3, z), 'brasa_v' if k % 2 == 0 else 'brasa_c', raiz, esc=(.8, .7, 1.4), seg=9)
    for k in range(3): a = k * 2.094 + .5; vara('tr%d' % k, (math.cos(a) * 33, math.sin(a) * 26, 0), (0, 3, 82), 1.9, 'galho', raiz)
    vara('ct', (0, 3, 80), (0, 3, 56), .7, 'ferro_escuro', raiz, 5); bola('cl', 12, (0, 3, 46), 'ferro_escuro', raiz, esc=(1, 1, .85)); anel('cb', 11, 1.5, (0, 3, 52), 'metal', raiz); tubo('so', 10, 10, 1, (0, 3, 52), 'terra_u', raiz)

@peca('bau', 170, 150, 85, 112, 1.6)
def bau(raiz):
    for i in range(3): caixa('t%d' % i, (56, 32, 8.4), (0, 0, 5 + i * 8.6), 'madeira' if i % 2 else 'galho', raiz, 1.1, dobra=.5)
    for i in range(5): a = r(-72 + i * 36); caixa('tp%d' % i, (58, 11.6, 3.4), (0, math.sin(a) * 15, 28 + math.cos(a) * 8), 'madeira' if i % 2 else 'galho', raiz, 1, rot=(-a, 0, 0))
    for x in (-22, 22): caixa('fr%d' % x, (5, 33.4, 27), (x, 0, 14), 'ferrugem', raiz, .8); [caixa('ft%d%d' % (x, i), (5, 11.8, 3.8), (x, math.sin(r(-72 + i * 36)) * 15.4, 28.4 + math.cos(r(-72 + i * 36)) * 8.2), 'ferrugem', raiz, .7, rot=(-r(-72 + i * 36), 0, 0)) for i in range(5)]
    caixa('fc', (9, 3, 11), (0, -17.4, 24), 'ouro', raiz, 1); bola('fu', 1.6, (0, -19.4, 23), 'porta_escura', raiz, seg=8)
    caixa('pn', (20, 16, 2), (13, -4, 38), 'pano_azul', raiz, .6, rot=(r(8), r(4), r(14)), dobra=1)

@peca('cocho', 260, 170, 130, 120, 1.6)
def cocho(raiz):   # estaca do bicho de carga, com cocho de água e feno
    vara('p', (-50, 6, 0), (-50, 6, 48), 4, 'galho', raiz, 10); anel('ar', 6, 1.2, (-50, 1, 38), 'ferro_escuro', raiz, rot=(r(80), 0, 0)); anel('cd', 5, 1.6, (-50, 6, 30), 'corda', raiz)
    caixa('c1', (66, 26, 5), (14, 0, 6), 'madeira_escura', raiz, 1); [caixa('cl%d' % s, (68, 4, 17), (14, s * 13, 12), 'madeira', raiz, 1.2, dobra=.6) for s in (-1, 1)]; [caixa('cp%d' % s, (4, 28, 18), (14 + s * 33, 0, 12), 'galho', raiz, 1) for s in (-1, 1)]
    caixa('ag', (32, 23, 1), (-3, 0, 17), 'agua_l', raiz, .2); rnd = random.Random(5)
    for i in range(40): x, y = 31 + rnd.uniform(-13, 13), rnd.uniform(-9, 9); vara('f%d' % i, (x, y, 14 + rnd.uniform(0, 7)), (x + rnd.uniform(-9, 9), y + rnd.uniform(-7, 3), 19 + rnd.uniform(0, 7)), .7, 'palha_t', raiz, 4)

@peca('casa', 620, 600, 310, 470, 1.65)
def casa_b(raiz): casa(raiz)

@peca('talha', 150, 170, 75, 130, 1.6)
def talha(raiz):
    for k in range(7): C.rocha('pd%d' % k, 6, (math.cos(k * .9) * 15, math.sin(k * .9) * 12, 2), 'pedra', raiz, (1.2, 1, .7), 1.5, k)
    tubo('a', 12, 21, 22, (0, 0, 14), 'jarro', raiz, lados=24); tubo('b', 21, 13, 18, (0, 0, 34), 'jarro', raiz, lados=24); tubo('c', 11, 13, 7, (0, 0, 46), 'jarro', raiz, lados=24)
    anel('d', 20.6, 1.2, (0, 0, 25), 'toldo2', raiz); anel('e', 18, .9, (0, 0, 32), 'roupa_z', raiz); tubo('tp', 14.5, 14, 3, (0, 0, 51), 'madeira', raiz, lados=20); vara('pg', (-6, 0, 54), (6, 0, 54), 1.6, 'madeira_escura', raiz)
    tubo('cb', 4, 5, 5, (22, -15, 4), 'palha_t', raiz); vara('cc', (22, -15, 5), (30, -20, 14), .9, 'madeira', raiz)

@peca('cerca', 200, 150, 100, 116, 1.45)
def cerca(raiz):
    rnd = random.Random(7)
    for i in range(12): x = -55 + i * 10; vara('v%d' % i, (x, 0, 0), (x + rnd.uniform(-3, 3), rnd.uniform(-2, 2), rnd.uniform(34, 50)), rnd.uniform(1.9, 2.7), 'galho' if i % 3 else 'madeira_escura', raiz)
    for z in (13, 29): vara('h%d' % z, (-60, -3, z), (60, -3, z + rnd.uniform(-3, 3)), 2, 'madeira', raiz); [anel('n%d%d' % (z, i), 3, 1, (-55 + i * 30, -1.5, z), 'corda', raiz, rot=(0, r(90), 0)) for i in range(4)]

@peca('bancada', 270, 240, 135, 180, 1.6)
def bancada(raiz):
    for i in range(3): caixa('t%d' % i, (96, 12, 5), (0, -12 + i * 12, 36), 'madeira' if i % 2 else 'galho', raiz, 1, dobra=.5)
    for sx in (-1, 1):
        for sy in (-1, 1): caixa('p%d%d' % (sx, sy), (6, 6, 35), (sx * 42, sy * 13, 17), 'madeira_escura', raiz, 1)
    caixa('pr', (84, 26, 3), (0, 0, 11), 'madeira', raiz, .8); caixa('cx', (22, 18, 13), (-24, 0, 19), 'galho', raiz, 1.2); [C.rocha('mn%d' % i, 5, (10 + i * 8, -3 + (i % 2) * 5, 15), 'minerio_ferro' if i % 2 else 'pedra_escura', raiz, (1, 1, 1), 1.5, i) for i in range(4)]
    caixa('fd', (96, 4, 40), (0, 20, 60), 'madeira_escura', raiz, 1, dobra=.6)
    for i, (x, h, m) in enumerate(((-36, 24, 'metal'), (-22, 18, 'ferrugem'), (22, 22, 'metal'), (36, 16, 'cobre_nativo'))): vara('fe%d' % i, (x, 16.6, 72), (x, 16.6, 72 - h), 1.5, 'madeira', raiz); caixa('fc%d' % i, (9 if i % 2 else 5, 3, 7), (x, 16, 72 - h), m, raiz, 1)
    tubo('mo', 11, 11, 6, (32, -9, 46), 'pedra', raiz, rot=(r(90), 0, 0), lados=20); tubo('me', 2, 2, 14, (32, -9, 46), 'ferro_escuro', raiz, rot=(r(90), 0, 0), lados=8)
    caixa('es', (38, 4.4, 1.4), (-18, -8, 39.4), 'metal', raiz, .5, rot=(0, 0, r(12))); caixa('ca', (10, 5, 2.4), (-40, -13, 39.6), 'couro', raiz, .6, rot=(0, 0, r(12))); vara('mc', (4, 2, 40), (18, 8, 40), 1.4, 'galho', raiz); caixa('mb', (6, 12, 6), (4, 2, 42), 'ferro_escuro', raiz, 1, rot=(0, 0, r(30)))

@peca('forno', 260, 280, 130, 210, 1.65)
def forno(raiz):
    for k in range(18): a = k * .349; caixa('pd%d' % k, (15, 11, 13), (math.cos(a) * 44, math.sin(a) * 38, 6), 'pedra' if k % 3 else 'pedra_escura', raiz, 2.6, rot=(0, 0, a + 1.57))
    tubo('bs', 44, 42, 12, (0, 0, 7), 'barro_escuro', raiz, lados=28); cp = bola('cp', 40, (0, 0, 13), 'barro_m', raiz, esc=(1, .9, 1.02), seg=32)
    for v in cp.data.vertices: v.co.z = max(v.co.z, -10)
    for i, (x, z, w) in enumerate(((-23, 36, 9), (-28, 28, 9), (24, 38, 8), (17, 45, 9), (27, 28, 7))): caixa('tj%d' % i, (w, 3, 5), (x, -math.sqrt(max(0, 1 - (x / 40) ** 2 - ((z - 13) / 41) ** 2)) * 36 - .4, z), 'tijolo', raiz, 1, rot=(r(-30), r(x * .6), r(x * .9)))
    for k in range(9): a = k * math.pi / 8; caixa('ar%d' % k, (8, 9, 9), (math.cos(a) * 17, -36, 13 + math.sin(a) * 19), 'tijolo' if k % 2 else 'tijolo_e', raiz, 1.4, rot=(0, -a + 1.57, 0))
    bola('bc', 14.5, (0, -34, 13), 'porta_escura', raiz, esc=(1, .45, 1.1)); [bola('br%d' % k, 3.6, (-9 + k * 4.5, -41, 12 + (k % 2) * 3), 'brasa_c' if k % 2 else 'brasa_v', raiz, seg=8) for k in range(5)]; bola('fo', 5, (0, -40, 19), 'brasa_v', raiz, esc=(1, .6, 1.5), seg=8)
    tubo('ch', 11, 8, 36, (8, 12, 62), 'barro_m', raiz, lados=16); anel('cg', 8.6, 2.2, (8, 12, 80), 'tijolo_e', raiz); tubo('cf', 6.4, 6.4, 1, (8, 12, 81.5), 'porta_escura', raiz)
    for i in range(7): vara('ln%d' % i, (48 + (i % 4) * 6 - (i // 4) * -3, -36, 4 + (i // 4) * 6), (48 + (i % 4) * 6 - (i // 4) * -3, -8, 4 + (i // 4) * 6), 3, 'galho' if i % 2 else 'madeira_escura', raiz)
    vara('pa', (-40, -40, 2), (-46, -10, 60), 1.3, 'madeira', raiz); caixa('pb', (12, 3, 14), (-39.4, -42, 5), 'ferro_escuro', raiz, 1, rot=(r(-20), 0, 0))

@peca('curtume', 300, 230, 150, 180, 1.6)
def curtume(raiz):
    for j, (cx, m) in enumerate(((-42, 'pele_b'), (18, 'pele_e'))):
        for s in (-1, 1): vara('q%d%d' % (j, s), (cx + s * 24, 0, 0), (cx + s * 22, 4, 74), 2.3, 'galho', raiz)
        for z in (12, 70): vara('t%d%d' % (j, z), (cx - 27, 1, z), (cx + 27, 1, z), 2, 'galho', raiz)
        pts = [(-13, 20), (-16, 34), (-12, 46), (-15, 60), (0, 63), (14, 61), (12, 46), (16, 34), (14, 20), (0, 17)]
        D.malha('pl%d' % j, raiz, [(cx + x, -1.4, z) for x, z in pts], [tuple(range(10))], [m]); [vara('cr%d%d' % (j, i), (cx + x, -1.2, z), (cx + (24 if x > 3 else -24 if x < -3 else 0), 0, z if abs(x) > 3 else (71 if z > 40 else 12)), .6, 'corda', raiz, 4) for i, (x, z) in enumerate(pts)]
        for k in range(5): bola('mn%d%d' % (j, k), 2.6, (cx - 7 + k * 3.6, -2, 28 + (k * 13) % 29), 'couro', raiz, esc=(1.3, .2, 1), seg=8)
    tubo('tn', 17, 19, 22, (62, -10, 11), 'madeira', raiz, lados=18); [anel('ta%d' % z, 19, 1, (62, -10, z), 'ferro_escuro', raiz) for z in (6, 17)]; tubo('tl', 16, 16, 1, (62, -10, 22), 'terra_u', raiz, lados=18); vara('tv', (58, -10, 20), (72, -4, 46), 1.4, 'galho', raiz)

@peca('salga', 250, 220, 125, 170, 1.6)
def salga(raiz):
    for s in (-1, 1): vara('a%d' % s, (s * 46, -9, 0), (s * 42, 0, 72), 2.3, 'galho', raiz); vara('b%d' % s, (s * 46, 11, 0), (s * 42, 0, 72), 2.3, 'galho', raiz)
    for z, y in ((69, 0), (46, -5)):
        vara('h%d' % z, (-48, y, z), (48, y, z), 1.8, 'madeira', raiz)
        for i in range(9): x = -38 + i * 9.5; h = 15 + (i * 7) % 6; caixa('cn%d_%d' % (z, i), (6.4, 2.4, h), (x, y - 1.6, z - h / 2 - 1), 'carne' if i % 3 else 'carne_c', raiz, 1.2, rot=(0, r((i % 3 - 1) * 5), 0), dobra=1.2)
    caixa('cx', (40, 20, 13), (-6, -14, 7), 'galho', raiz, 1.2); rnd = random.Random(2); [C.rocha('s%d' % i, 4.4, (-6 + rnd.uniform(-15, 15), -14 + rnd.uniform(-6, 6), 15), 'sal_bloco' if i % 3 else 'sal_sombra', raiz, (1, 1, .9), .8, i) for i in range(16)]

@peca('horta', 330, 210, 165, 140, 1.6)
def horta(raiz):
    rnd = random.Random(9); W, T = 156, 62
    for s in (-1, 1): caixa('m%d' % s, (W + 8, 7, 10), (0, s * T / 2, 5), 'barro_m', raiz, 2, dobra=1.2); caixa('n%d' % s, (7, T, 10), (s * W / 2, 0, 5), 'barro_m', raiz, 2, dobra=1.2)
    caixa('te', (W - 4, T - 4, 6), (0, 0, 3), 'terra_u', raiz, 1, dobra=1.6)
    for j in range(3):
        y = -19 + j * 19; caixa('lr%d' % j, (W - 14, 6, 4), (0, y, 7), 'couro', raiz, 2, dobra=1.4)
        for i in range(9):
            x = -64 + i * 16 + rnd.uniform(-2, 2)
            for k in range(5): a = k * 1.256 + i; curvo('f%d_%d_%d' % (j, i, k), raiz, [(x, y, 8), (x + math.cos(a) * 3, y + math.sin(a) * 2 + .1, 15), (x + math.cos(a) * 8, y + math.sin(a) * 5 + .2, 17 + rnd.uniform(-2, 6))], [1.3, 2, .4], ('verde_h', 'verde_c', 'folha_palmeira')[(k + j) % 3], 5)
            if j == 0 and i % 2 == 0: bola('ft%d' % i, 2.8, (x + 3, y - 4, 13), 'pimenta', raiz, seg=8)
    vara('ep', (52, 10, 5), (52, 10, 62), 1.8, 'galho', raiz); vara('eq', (36, 10, 46), (68, 10, 46), 1.5, 'galho', raiz); caixa('ec', (22, 4, 24), (52, 8, 38), 'roupa_z', raiz, 1, dobra=1.4); bola('eh', 6, (52, 8, 58), 'pano', raiz); cone('ex', 3, 11, 6, (52, 8, 69), 'palha_t', raiz)

@peca('poco', 270, 280, 135, 215, 1.75)
def poco(raiz): C.poco(raiz)

@peca('lampiao', 120, 330, 60, 290, 1.75)
def lamp(raiz): C.lampiao(raiz); caixa('lz', (8, 8, 9), (18, 0, 91), 'luz_l', raiz, 1)

def _muro(raiz, L, sem):
    rnd = random.Random(sem); caixa('m', (L, 24, 74), (0, 0, 37), 'barro_m', raiz, 3, dobra=1.6); caixa('rd', (L, 29, 13), (0, 0, 6), 'barro_escuro', raiz, 2.4, dobra=1.4)
    for i in range(int(L / 13)): caixa('d%d' % i, (11.4, 25, 8 + rnd.choice((0, 0, 3))), (-L / 2 + 6.5 + i * 13, 0, 77), 'tijolo' if i % 3 else 'barro', raiz, 1.6)
    for c in range(2):
        cx, cz = rnd.uniform(-L * .36, L * .36), rnd.uniform(26, 54)
        for j in range(3):
            for i in range(3 - j % 2): caixa('t%d%d%d' % (c, j, i), (10, 2, 5), (max(-L / 2 + 6, min(L / 2 - 6, cx + i * 11.4 + (j % 2) * 5)), -13.6, cz + j * 6), 'tijolo' if (i + j) % 2 else 'tijolo_e', raiz, .8)
    capim(raiz, rnd, int(L / 9), (-L / 2 + 4, L / 2 - 4), -14)
@peca('muro', 280, 230, 140, 180, 1.6)
def muro(raiz): _muro(raiz, 160, 4)
@peca('muro_b', 280, 230, 140, 180, 1.6)
def muro_b(raiz): _muro(raiz, 160, 11)
@peca('muro_lado', 90, 330, 45, 250, 1.6)
def muro_lado(raiz):
    rnd = random.Random(6); caixa('m', (24, 150, 74), (0, 0, 37), 'barro_m', raiz, 3, dobra=1.6); caixa('rd', (29, 152, 13), (0, 0, 6), 'barro_escuro', raiz, 2.4, dobra=1.4)
    for i in range(12): caixa('d%d' % i, (25, 11, 8 + rnd.choice((0, 3))), (0, -69 + i * 12.5, 77), 'tijolo' if i % 3 else 'barro', raiz, 1.6)

@peca('portao', 420, 380, 210, 310, 1.6)
def portao(raiz):
    for s in (-1, 1):
        caixa('pl%d' % s, (34, 34, 104), (s * 74, 0, 52), 'barro_m', raiz, 3, dobra=1.6); caixa('pb%d' % s, (40, 40, 15), (s * 74, 0, 7), 'barro_escuro', raiz, 2.5, dobra=1.2); caixa('pt%d' % s, (40, 40, 8), (s * 74, 0, 107), 'barro_escuro', raiz, 2, dobra=.8)
        for i in range(4): x = s * (15 + i * 12.6); caixa('tb%d%d' % (s, i), (12, 5, 82 - (i % 2) * 3), (x, 2 - (4 - i) * 5 * (s < 0), 42), 'madeira' if i % 2 else 'galho', raiz, 1, rot=(0, 0, r(-21 if s < 0 else 0)))
        for z in (18, 62): caixa('fx%d%d' % (s, z), (50, 3, 7), (s * 34, -2.5 - 9 * (s < 0), z), 'ferro_escuro', raiz, .8, rot=(0, 0, r(-21 if s < 0 else 0)))
        tubo('lp%d' % s, 4.4, 4.4, 10, (s * 74, -21, 72), 'luz_l', raiz, lados=10); tubo('lt%d' % s, 6, 2, 5, (s * 74, -21, 79), 'ferro_escuro', raiz, lados=10); vara('lg%d' % s, (s * 74, -16, 86), (s * 74, -22, 84), 1.2, 'ferro_escuro', raiz)
    vara('vg', (-96, 0, 116), (96, 0, 116), 5, 'madeira_escura', raiz, 12)
    caixa('pc', (70, 5, 19), (0, -6, 100), 'madeira', raiz, 1.5, rot=(0, r(-2), 0), dobra=.6); [vara('pq%d' % s, (s * 28, -3, 114), (s * 28, -5, 108), .9, 'corda', raiz, 5) for s in (-1, 1)]
    vara('r1', (-11, -9, 95), (0, -9, 106), 1.1, 'porta_escura', raiz); vara('r2', (0, -9, 106), (11, -9, 95), 1.1, 'porta_escura', raiz)

@peca('torre', 300, 560, 150, 480, 1.65)
def torre(raiz):
    for sx in (-1, 1):
        for sy in (-1, 1): vara('p%d%d' % (sx, sy), (sx * 40, sy * 30, 0), (sx * 31, sy * 23, 142), 4, 'galho', raiz, 10)
        vara('x%d' % sx, (-sx * 38, -29, 14), (sx * 33, -25, 78), 2.4, 'madeira_escura', raiz); vara('w%d' % sx, (-sx * 35, -27, 78), (sx * 32, -24, 130), 2.2, 'madeira_escura', raiz)
    for i in range(7): caixa('ch%d' % i, (12.4, 66, 5), (-40 + i * 13.3, 0, 144), 'madeira' if i % 2 else 'galho', raiz, 1)
    for i in range(7): caixa('gd%d' % i, (12, 3.6, 28 - (i % 3) * 3), (-40 + i * 13.3, -33, 160), 'galho' if i % 2 else 'madeira', raiz, 1)
    for s in (-1, 1): caixa('gl%d' % s, (3.6, 64, 24), (s * 45, 0, 158), 'madeira', raiz, 1); [vara('tt%d%d' % (s, t), (s * 42, t * 30, 146), (s * 42, t * 30, 200), 2.2, 'galho', raiz) for t in (-1, 1)]
    for i in range(8): caixa('to%d' % i, (13.4, 86, 3), (-47 + i * 13.4, 0, 204 + math.sin(i) * 1.4), 'lona_c' if i % 2 else 'toldo', raiz, 1, rot=(r(9), 0, 0), dobra=1.4)
    anel('sn', 6, 1.4, (30, -36, 186), 'ouro', raiz); tubo('si', 7, 4, 9, (30, -36, 180), 'ouro', raiz)
    for s in (-1, 1): vara('es%d' % s, (s * 9, -52, 0), (s * 9, -37, 146), 2, 'galho', raiz)
    for i in range(11): vara('dg%d' % i, (-10, -51 + i * 1.4, 10 + i * 13), (10, -51 + i * 1.4, 10 + i * 13), 1.6, 'madeira', raiz)

@peca('banca', 350, 320, 175, 250, 1.65)
def banca(raiz):
    caixa('bl', (128, 34, 6), (0, -8, 38), 'madeira', raiz, 1.2, dobra=.6)
    for i in range(10): caixa('fr%d' % i, (12, 3, 34), (-57 + i * 12.7, -24, 19), 'galho' if i % 2 else 'madeira', raiz, 1)
    for sx in (-1, 1): vara('a%d' % sx, (sx * 64, -26, 0), (sx * 64, -26, 92), 2.6, 'galho', raiz); vara('b%d' % sx, (sx * 64, 24, 0), (sx * 64, 24, 112), 2.6, 'galho', raiz)
    for i in range(11): caixa('tl%d' % i, (13, 66, 2.4), (-66 + i * 13.2, -4, 104 + math.sin(i * .8)), 'roupa_z' if i % 2 else 'toldo2', raiz, 1, rot=(r(17), 0, 0), dobra=1); caixa('fj%d' % i, (11, 1.6, 9), (-66 + i * 13.2, -36.6, 90 - i % 3), 'roupa_z' if i % 2 else 'toldo2', raiz, .8)
    rnd = random.Random(8)
    for i, (x, m) in enumerate(((-46, 'pimenta'), (-22, 'tamara'), (2, 'sal_bloco'))): caixa('cx%d' % i, (20, 22, 8), (x, -9, 44), 'galho', raiz, 1); [bola('fr%d_%d' % (i, k), 3.2, (x + rnd.uniform(-7, 7), -9 + rnd.uniform(-8, 8), 49), m, raiz, seg=8) for k in range(14)]
    for i, (x, h) in enumerate(((24, 15), (36, 20), (49, 13))): tubo('j%d' % i, 4.4, 6.4, h * .6, (x, -8, 41 + h * .3), 'jarro', raiz, lados=14); tubo('k%d' % i, 6.4, 3, h * .4, (x, -8, 41 + h * .8), 'jarro', raiz, lados=14)
    for i, (x, m) in enumerate(((-34, 'pele_b'), (-8, 'toldo'), (18, 'pano_roxo'))): caixa('pn%d' % i, (18, 1.6, 26), (x, 22, 82), m, raiz, .6, dobra=1.6)
    vara('pv', (-64, 24, 97), (64, 24, 97), 1.4, 'corda', raiz)

@peca('obra', 330, 260, 165, 200, 1.6)
def obra(raiz):   # a peça ainda no osso: estacas, corda, material empilhado
    for sx in (-1, 1):
        for sy in (-1, 1): vara('p%d%d' % (sx, sy), (sx * 60, sy * 34, 0), (sx * 60, sy * 34, 34), 2.4, 'galho', raiz)
    for sy in (-1, 1): vara('c%d' % sy, (-60, sy * 34, 26), (60, sy * 34, 26), .8, 'toldo2', raiz, 5)
    for sx in (-1, 1): vara('d%d' % sx, (sx * 60, -34, 26), (sx * 60, 34, 26), .8, 'toldo2', raiz, 5)
    for j in range(3):
        for i in range(5 - j): caixa('t%d%d' % (j, i), (14, 9, 7), (-46 + i * 15 + j * 7, 12, 4 + j * 7.4), 'tijolo' if (i + j) % 3 else 'barro', raiz, 1.4)
    for i in range(5): vara('m%d' % i, (6 + i * 6, -18, 3 + (i % 2) * 5), (50 + i * 3, -6, 3 + (i % 2) * 5), 2.6, 'madeira' if i % 2 else 'galho', raiz)
    for i in range(5): C.rocha('r%d' % i, 7, (-44 + i * 9, -16 + (i % 2) * 6, 4), 'pedra' if i % 2 else 'pedra_escura', raiz, (1.2, 1, .9), 2, i)

def desenha(n):
    f, q, esc = P[n]; global S
    def g(raiz): f(raiz); raiz.scale = (esc,) * 3; fs.CAM_D = 900
    S = tempfile.mkdtemp(prefix='rahal_base_'); um(g, q, 2, os.path.join(SAIDA, n + '.png')); print('pronto:', n, flush=True)
if __name__ == '__main__':
    for n in PEDIDAS or P: desenha(n)
