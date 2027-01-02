"""As peças da base no jogo (dobro da resolução), em arte/nitido/base/ com base.json (tamanho no mundo, pé e densidade).
Os modelos moram em fazer_base_amostra.py (as amostras aprovadas em 23/12/2026); aqui ficam as mudanças para o jogo e as peças que faltavam.
Rode: python3 fazer_base.py [peça ...] --amostras=11, e no fim  python3 fazer_base.py junta  (escreve o base.json)   (a casa leva uns dois minutos; as outras, segundos)"""
import sys, os, json
AQUI = os.path.dirname(os.path.abspath(__file__)); PASTA = os.path.join(AQUI, 'arte', 'nitido', 'base'); os.makedirs(PASTA, exist_ok=True)
sys.argv = [sys.argv[0], PASTA] + sys.argv[1:]
exec(compile(open(os.path.join(AQUI, 'fazer_base_amostra.py')).read().replace("if __name__ == '__main__':", 'if False:'), 'amostra', 'exec'))

@peca('fogo', 200, 190, 100, 140, 1.6)
def fogo2(raiz):   # sem chama: quem acende e apaga é o jogo
    for k in range(11): C.rocha('pd%d' % k, 6.4, (math.cos(k * .571) * 24, math.sin(k * .571) * 21, 3), 'pedra' if k % 3 else 'pedra_escura', raiz, (1.2, 1, .9), 1.8, k)
    for k in range(5): vara('ln%d' % k, (math.cos(k * 1.26) * 17, math.sin(k * 1.26) * 15, 2), (0, 0, 13), 2.6, 'madeira_escura' if k % 2 else 'galho', raiz)
    for k in range(3): a = k * 2.094 + .5; vara('tr%d' % k, (math.cos(a) * 33, math.sin(a) * 26, 0), (0, 3, 82), 1.9, 'galho', raiz)
    vara('ct', (0, 3, 80), (0, 3, 56), .7, 'ferro_escuro', raiz, 5); bola('cl', 12, (0, 3, 46), 'ferro_escuro', raiz, esc=(1, 1, .85)); anel('cb', 11, 1.5, (0, 3, 52), 'metal', raiz); tubo('so', 10, 10, 1, (0, 3, 52), 'terra_u', raiz)

def _obra(raiz, W, T, pilha):
    for sx in (-1, 1):
        for sy in (-1, 1): vara('p%d%d' % (sx, sy), (sx * W, sy * T, 0), (sx * W, sy * T, 34), 2.4, 'galho', raiz)
    for sy in (-1, 1): vara('c%d' % sy, (-W, sy * T, 26), (W, sy * T, 26), .8, 'toldo2', raiz, 5)
    for sx in (-1, 1): vara('d%d' % sx, (sx * W, -T, 26), (sx * W, T, 26), .8, 'toldo2', raiz, 5)
    if pilha == 0:
        for i in range(4): vara('m%d' % i, (-13 + i * 3, -7 + i * 4, 3 + (i % 2) * 4), (13 + i * 2, -3 + i * 4, 3 + (i % 2) * 4), 2.2, 'madeira' if i % 2 else 'galho', raiz)
        return
    for q, x0 in enumerate((-W * .62, W * .2)):
        for j in range(4):
            for i in range(6 - j): caixa('t%d%d%d' % (q, j, i), (14, 9, 7), (x0 + i * 15 + j * 7, 26 - q * 10, 4 + j * 7.4), 'tijolo' if (i + j) % 3 else 'barro', raiz, 1.4)
    for i in range(7): vara('m%d' % i, (-W * .5 + i * 7, -32, 3 + (i % 2) * 5), (-W * .5 + 66 + i * 4, -18, 3 + (i % 2) * 5), 3, 'madeira' if i % 2 else 'galho', raiz)
    for i in range(9): C.rocha('r%d' % i, 8, (W * .35 + (i % 5) * 11, -30 + (i // 5) * 9, 5), 'pedra' if i % 2 else 'pedra_escura', raiz, (1.2, 1, .9), 2, i)
@peca('obra_p', 150, 150, 75, 110, 1.6)
def obra_p(raiz): _obra(raiz, 26, 17, 0)
@peca('obra_g', 560, 360, 280, 260, 1.65)
def obra_g(raiz): _obra(raiz, 126, 62, 1)

@peca('barreiro', 300, 190, 150, 110, 1.6)
def barreiro(raiz):   # chão de barro rachado: onde ele aparece tem água embaixo
    rnd = random.Random(12)
    for j in range(5):
        for i in range(8):
            x, y = -58 + i * 16.5 + (j % 2) * 8 + rnd.uniform(-2, 2), -28 + j * 14 + rnd.uniform(-2, 2); d = math.hypot(x / 64, y / 34)
            if d < 1.05: C.rocha('pl%d%d' % (j, i), 9.6 - 3 * max(0, d - .6), (x, y, .4), 'barro_m' if (i * 3 + j) % 4 else 'barro_escuro', raiz, (1, .86, .22), 1.6, i + j * 9)
    for k in range(6): C.rocha('mt%d' % k, 7 - k * .5, (34 + (k % 3) * 9, 8 + (k // 3) * 8, 3 + (k == 4) * 5), 'barro_m' if k % 2 else 'terra_u', raiz, (1.1, 1, .8), 1.6, k + 60)
    tubo('bu', 12, 10, 2, (-22, -6, .6), 'terra_u', raiz, lados=14); capim(raiz, rnd, 12, (-62, -36), 14); capim(raiz, rnd, 6, (44, 62), -16)

# variações: o mesmo modelo sem algumas partes (vazia, recém-plantada) e o portão fechado
import re
def _sem(n, novo, tira, mais=None):
    f, q, e = P[n]
    def g(raiz):
        f(raiz)
        for o in list(raiz.children_recursive):
            if re.match(tira, o.name): bpy.data.objects.remove(o, do_unlink=True)
        if mais: mais(raiz)
    P[novo] = (g, q, e)
def _broto(raiz):
    for j in range(3):
        for i in range(9):
            for k in range(3): a = k * 2.1 + i; curvo('br%d_%d_%d' % (j, i, k), raiz, [(-64 + i * 16, -19 + j * 19, 8), (-64 + i * 16 + math.cos(a) * 3, -19 + j * 19 + math.sin(a) * 2, 13)], [1.2, .4], 'verde_h')
def _folhas(raiz):
    for i in range(8): caixa('zb%d' % i, (12, 5, 82 - (i % 2) * 3), (-44 + i * 12.6, 2, 42), 'madeira' if i % 2 else 'galho', raiz, 1)
    for z in (18, 62): caixa('zx%d' % z, (104, 3, 7), (0, -2.5, z), 'ferro_escuro', raiz, .8)
    caixa('zt', (30, 5, 8), (0, -6, 42), 'madeira_escura', raiz, 1)
_sem('salga', 'salga_v', r'cn\d'); _sem('horta', 'horta_v', r'(f\d|ft\d)', _broto); _sem('curtume', 'curtume_v', r'(pl|cr|mn)\d'); _sem('portao', 'portao_f', r'(tb|fx)-?\d', _folhas)

# a gaiola: o fundo (estrado, mourões, grade de trás e dos lados), a frente que vai por cima de quem está dentro, e a porta aberta
def _gaiola(raiz, qual):
    L, D, H = 84, 50, 122
    def barra(n, x, y, alto=H - 6, z=4): tubo(n, 1.5, 1.5, alto, (x, y, z + alto / 2), 'ferro_escuro', raiz, lados=6)
    if qual == 'fundo':
        for i in range(6): caixa('es%d' % i, (L + 10, 9.4, 5), (0, -D / 2 - 1 + i * (D + 2) / 5, 2.5), 'madeira' if i % 2 else 'madeira_escura', raiz, .8)
        for sx in (-1, 1): caixa('mt%d' % sx, (7, 7, H + 6), (sx * L / 2, D / 2, (H + 6) / 2), 'madeira_escura', raiz, 1)
        for i in range(8): barra('gt%d' % i, -L / 2 + (i + 1) * L / 9, D / 2)
        for sx in (-1, 1):
            for i in range(4): barra('gl%d%d' % (sx, i), sx * L / 2, -D / 2 + (i + 1) * D / 5)
        for z in (16, H - 8):
            caixa('tt%d' % z, (L, 3, 4), (0, D / 2, z), 'ferro_escuro', raiz, .5)
            for sx in (-1, 1): caixa('tl%d%d' % (z, sx), (3, D, 4), (sx * L / 2, 0, z), 'ferro_escuro', raiz, .5)
        return
    for sx in (-1, 1): caixa('mf%d' % sx, (7, 7, H + 6), (sx * L / 2, -D / 2, (H + 6) / 2), 'madeira', raiz, 1)
    for i in range(6): caixa('te%d' % i, (L + 14, 9.6, 4), (0, -D / 2 - 2 + i * (D + 4) / 5, H + 5 + (i % 2)), 'madeira' if i % 2 else 'madeira_escura', raiz, .8, rot=(0, 0, r((i % 3) - 1)))
    for z in (16, H - 8): caixa('tf%d' % z, (L, 3, 4 if qual == 'frente' or z > 50 else .4), (0, -D / 2, z), 'ferro_escuro', raiz, .5)
    if qual == 'frente':
        for i in range(8): barra('gf%d' % i, -L / 2 + (i + 1) * L / 9, -D / 2)
        caixa('cx', (12, 3, 13), (L / 2 - 14, -D / 2 - 2, 62), 'ferro_escuro', raiz, .6); caixa('cd', (8, 4, 9), (L / 2 - 14, -D / 2 - 4, 54), 'ferrugem', raiz, .8)
    else:   # a porta escancarada para o lado de fora
        for i in (0, 1, 6, 7): barra('gf%d' % i, -L / 2 + (i + 1) * L / 9, -D / 2)
        x = -L / 2 + 2 * L / 9 + 2
        for i in range(4): barra('pp%d' % i, x - 2 - i * 3, -D / 2 - 4 - i * 9, H - 26, 8)
        for z in (12, H - 22): caixa('pt%d' % z, (3, 34, 4), (x - 7, -D / 2 - 18, z), 'ferro_escuro', raiz, .5, rot=(0, 0, r(-18)))
P['gaiola'] = (lambda raiz: _gaiola(raiz, 'fundo'), (260, 340, 130, 270), 1.62)
P['gaiola_f'] = (lambda raiz: _gaiola(raiz, 'frente'), (260, 340, 130, 270), 1.62)
P['gaiola_a'] = (lambda raiz: _gaiola(raiz, 'aberta'), (260, 340, 130, 270), 1.62)

# ---------- 29/12/2026: o que a base planta e fabrica, o pátio da caravana e a parede de troféus ----------
fs.COR.update({'algodao': '#f0ece0', 'algodao_s': '#cfc8b6', 'cacto_c': '#5c8a4c', 'cacto_e': '#3e6a3c', 'flor_r': '#d85a7a', 'tamara': '#a8541e', 'tamara_c': '#d07a2c', 'erva_a': '#8a9a4a', 'erva_f': '#c9b84a', 'oleo_v': '#6a5418', 'vidro_c': '#a8c8bc', 'bandeira': '#2e5a86'}); fs.refaz_paleta()
def _plantas(qual):
    def f(raiz):
        rnd = random.Random(21)
        for j in range(3):
            y = -19 + j * 19
            for i in range(9 if qual != 'cacto' else 6):
                x = (-64 + i * 16 if qual != 'cacto' else -60 + i * 24) + rnd.uniform(-2, 2); n = '%d_%d' % (j, i)
                if qual == 'algodao':
                    curvo('ga' + n, raiz, [(x, y, 7), (x + 1, y, 16), (x + rnd.uniform(-2, 2), y, 25)], [1.3, 1, .6], 'galho', 5)
                    for k in range(3): a = k * 2.1 + i; bola('al%s_%d' % (n, k), 3.7 - k * .3, (x + math.cos(a) * 5, y + math.sin(a) * 3 - 1, 17 + k * 4.4), 'algodao' if (k + i) % 3 else 'algodao_s', raiz, seg=8); curvo('fo%s_%d' % (n, k), raiz, [(x, y, 11), (x + math.cos(a + 1) * 7, y + math.sin(a + 1) * 4, 13 + k * 3)], [1.8, .4], 'verde_h', 4)
                elif qual == 'erva':
                    for k in range(6): a = k * 1.05 + i; curvo('er%s_%d' % (n, k), raiz, [(x, y, 7), (x + math.cos(a) * 3, y + math.sin(a) * 2, 15), (x + math.cos(a) * 7, y + math.sin(a) * 4, 21 + rnd.uniform(-3, 5))], [1.1, 1.3, .3], ('erva_a', 'verde_h', 'folha_escura')[(k + j) % 3], 4)
                    if (i + j) % 2 == 0: bola('ef' + n, 2.4, (x + 1, y - 2, 26), 'erva_f', raiz, esc=(1, 1, 1.4), seg=7)
                else:
                    h = 20 + rnd.uniform(-3, 7); tubo('ct' + n, 5.6, 5, h, (x, y, 7 + h / 2), 'cacto_c' if (i + j) % 2 else 'cacto_e', raiz, lados=10); bola('cb' + n, 5, (x, y, 7 + h), 'cacto_c' if (i + j) % 2 else 'cacto_e', raiz, seg=10)
                    if i % 2 == j % 2: bola('co' + n, 3.6, (x + 6.5, y - 1, 8 + h * .7), 'cacto_c', raiz, esc=(1, 1, 1.5), seg=8)
                    if (i + j) % 3 == 0: bola('cr' + n, 2.7, (x, y - 1, 12.5 + h), 'flor_r', raiz, seg=8)
    return f
for q in ('algodao', 'erva', 'cacto'): _sem('horta', 'horta_' + q, r'(f\d|ft\d)', _plantas(q))

def _palmeira(raiz, H, cachos):
    rnd = random.Random(4)
    for k in range(8): a = k * .785; C.rocha('pd%d' % k, 5, (math.cos(a) * 19, math.sin(a) * 15, 2), 'pedra' if k % 2 else 'pedra_escura', raiz, (1.2, 1, .8), 1.5, k)
    tubo('te', 17, 17, 3, (0, 0, 1.5), 'terra_u', raiz, lados=16); n = int(H / 9)
    for i in range(n): u = i / n; tubo('tr%d' % i, 5.4 - u * 1.6, 6.4 - u * 1.8, 10.4, (math.sin(u * 1.5) * 9 * H / 130, 0, 5 + i * 9), 'galho' if i % 2 else 'madeira_escura', raiz, lados=10)
    tx, tz = math.sin(1.5) * 9 * H / 130, H + 2; L = 46 if cachos else 25
    for k in range(13 if cachos else 8):
        a = k * (.483 if cachos else .785) + .2; q = L * rnd.uniform(.85, 1.1); s = 1 if k % 3 else .75
        for t in range(6):
            u0, u1 = t / 6, (t + 1) / 6; P0 = lambda u: (tx + math.cos(a) * q * u, math.sin(a) * q * .8 * u, tz + (18 * s * math.sin(u * 2.5) - 26 * u * u) * L / 46)
            A, B = P0(u0), P0(u1); vara('nv%d_%d' % (k, t), A, B, .9, 'folha_palmeira', raiz, 4)
            for lado in (-1, 1): bx, by = -math.sin(a) * lado, math.cos(a) * lado; w = (9 - abs(u1 - .45) * 9) * L / 46; vara('fl%d_%d_%d' % (k, t, lado), B, (B[0] + bx * w + math.cos(a) * 3, B[1] + by * w * .8, B[2] - 4), 1.25, 'verde_h' if (k + t) % 3 else 'verde_c', raiz, 4)
    if cachos:
        for k in range(5):
            a = k * 1.256 - 1.2; cx, cy = tx + math.cos(a) * 11, math.sin(a) * 9 - 3
            for i in range(11): bola('tm%d_%d' % (k, i), 2.3, (cx + rnd.uniform(-4, 4), cy + rnd.uniform(-3, 3), tz - 7 - i * 1.7), 'tamara' if i % 3 else 'tamara_c', raiz, seg=7)
@peca('tamareira', 300, 380, 150, 320, 1.7)
def tamareira(raiz): _palmeira(raiz, 126, True)
@peca('tamareira_v', 200, 220, 100, 170, 1.7)
def tamareira_v(raiz): _palmeira(raiz, 38, False)

@peca('tear', 300, 290, 150, 230, 1.6)
def tear(raiz):   # tear de pé: a urdidura esticada, o pano crescendo embaixo, os novelos no cesto
    for s in (-1, 1): vara('p%d' % s, (s * 46, 8, 0), (s * 46, 8, 104), 4, 'madeira_escura', raiz, 10); vara('e%d' % s, (s * 46, 34, 0), (s * 46, 9, 70), 2.6, 'galho', raiz); caixa('b%d' % s, (12, 46, 6), (s * 46, 12, 3), 'madeira', raiz, 1.2)
    vara('r1', (-54, 8, 100), (54, 8, 100), 4.4, 'galho', raiz, 10); vara('r2', (-54, 6, 20), (54, 6, 20), 4.4, 'galho', raiz, 10); vara('li', (-50, 2, 62), (50, 2, 62), 1.8, 'madeira', raiz)
    for i in range(22): vara('u%d' % i, (-39 + i * 3.7, 5, 98), (-39 + i * 3.7, 4, 22), .55, 'algodao' if i % 2 else 'algodao_s', raiz, 4)
    for j in range(11): caixa('pn%d' % j, (82, 3.4, 3.3), (0, 2.6, 24 + j * 3), ('lona_c', 'lona_c', 'toldo', 'lona_e', 'lona_c', 'bandeira')[j % 6], raiz, .7, dobra=.5)
    caixa('na', (17, 3, 4), (22, -2, 60), 'madeira_escura', raiz, 1.4, rot=(0, r(8), 0)); tubo('ce', 13, 10, 13, (-30, -20, 6.5), 'palha_t', raiz, lados=14); anel('ca', 13, 1.4, (-30, -20, 13), 'corda', raiz)
    for k, (x, y, z, m) in enumerate(((-35, -23, 15, 'algodao'), (-25, -22, 15, 'toldo'), (-30, -15, 16, 'bandeira'), (-6, -22, 4, 'algodao_s'))): bola('nv%d' % k, 6, (x, y, z), m, raiz, seg=10); anel('nl%d' % k, 5.6, .7, (x, y, z), 'corda', raiz, rot=(r(50), 0, 0))
    caixa('bq', (40, 14, 4), (18, -20, 17), 'madeira', raiz, 1.2); [vara('bp%d' % s, (18 + s * 15, -20, 0), (18 + s * 15, -20, 16), 2, 'galho', raiz) for s in (-1, 1)]

@peca('prensa', 260, 290, 130, 225, 1.65)
def prensa(raiz):   # a prensa de óleo: rosca de madeira, a cesta de sementes e a bica
    for k in range(12): a = k * .5236; C.rocha('pd%d' % k, 7, (math.cos(a) * 36, math.sin(a) * 28, 4), 'pedra' if k % 3 else 'pedra_escura', raiz, (1.3, 1, .9), 2, k)
    tubo('ba', 34, 36, 14, (0, 0, 7), 'pedra', raiz, lados=22); tubo('pr', 28, 28, 5, (0, 0, 16), 'madeira_escura', raiz, lados=20)
    for i in range(16): a = i * .3927; caixa('ri%d' % i, (6, 2.6, 26), (math.cos(a) * 20, math.sin(a) * 18, 31), 'madeira' if i % 2 else 'galho', raiz, .8, rot=(0, 0, a + 1.57))
    for z in (24, 39): anel('ar%d' % z, 21, 1.5, (0, 0, z), 'ferro_escuro', raiz)
    tubo('ta', 18, 18, 6, (0, 0, 47), 'galho', raiz, lados=18)
    for s in (-1, 1): vara('co%d' % s, (s * 38, 4, 6), (s * 38, 4, 88), 4.4, 'madeira_escura', raiz, 10)
    caixa('tr', (92, 15, 12), (0, 4, 86), 'madeira', raiz, 2, dobra=.6)
    for i in range(12): anel('ro%d' % i, 5, 1.8, (0, 2, 52 + i * 4.6), 'galho' if i % 2 else 'madeira_escura', raiz)
    tubo('ei', 4.4, 4.4, 58, (0, 2, 80), 'madeira', raiz, lados=10); vara('al', (-36, -10, 109), (36, 12, 109), 2.8, 'galho', raiz)
    caixa('bi', (9, 24, 4), (0, -36, 13), 'madeira', raiz, 1, rot=(r(14), 0, 0)); tubo('ja', 8, 6, 14, (0, -52, 7), 'barro_m', raiz, lados=14); tubo('jo', 6.4, 6.4, 1, (0, -52, 14.2), 'oleo_v', raiz, lados=12)
    for k in range(3): tubo('gf%d' % k, 4, 4.4, 12, (40 + k * 9 - (k == 2) * 13, -34 - (k == 2) * 9, 6), 'vidro_c' if k % 2 else 'barro_escuro', raiz, lados=10); tubo('gl%d' % k, 1.8, 1.8, 4, (40 + k * 9 - (k == 2) * 13, -34 - (k == 2) * 9, 14), 'corda', raiz, lados=8)

@peca('conserva', 310, 300, 155, 225, 1.6)
def conserva(raiz):   # a cozinha de conserva: o tacho no fogão de barro e a prateleira de potes
    caixa('fg', (58, 40, 30), (-28, 0, 15), 'barro_m', raiz, 4, dobra=1.6); bola('bo', 11, (-28, -19, 10), 'porta_escura', raiz, esc=(1, .4, .9)); [bola('br%d' % k, 2.8, (-35 + k * 4.6, -23, 6 + (k % 2) * 2), 'brasa_c' if k % 2 else 'brasa_v', raiz, seg=8) for k in range(4)]
    for i in range(6): caixa('tj%d' % i, (9, 3, 5), (-50 + i * 9 , -19.6, 24 + (i % 2) * 1.5), 'tijolo' if i % 2 else 'tijolo_e', raiz, 1)
    bola('ta', 20, (-28, -1, 33), 'cobre_nativo', raiz, esc=(1, .9, .62)); anel('tb', 19, 2, (-28, -1, 38), 'ferro_escuro', raiz); tubo('cd', 17, 17, 1.4, (-28, -1, 38), 'tamara', raiz, lados=18); vara('co', (-22, 2, 38), (-6, 12, 64), 1.6, 'galho', raiz)
    for s in (-1, 1): vara('pp%d' % s, (32 + s * 25, 10, 0), (32 + s * 25, 10, 84), 2.8, 'madeira_escura', raiz)
    M = ('tamara', 'verde_h', 'pimenta', 'erva_f', 'carne_c')
    for z in (8, 33, 58):
        caixa('pt%d' % z, (58, 17, 3.4), (32, 8, z), 'madeira', raiz, .9)
        for i in range(5): x = 11 + i * 10.4; tubo('po%d_%d' % (z, i), 4.3, 4.3, 13, (x, 5, z + 8.4), M[(i + z) % 5], raiz, lados=10); tubo('pl%d_%d' % (z, i), 4.8, 4.8, 3, (x, 5, z + 16), 'pano' if (i + z) % 2 else 'toldo', raiz, lados=10)
    for k in range(5): bola('pm%d' % k, 2.5, (-52, 14, 70 - k * 5), 'pimenta', raiz, esc=(1, 1, 1.5), seg=7)
    vara('va', (-54, 14, 0), (-54, 14, 80), 2.4, 'galho', raiz); vara('vb', (-54, 14, 78), (8, 12, 80), 2, 'galho', raiz); [curvo('er%d' % k, raiz, [(-40 + k * 12, 13, 78), (-40 + k * 12, 12, 60)], [2.4, .6], 'erva_a' if k % 2 else 'folha_escura', 5) for k in range(4)]

@peca('oficina', 340, 300, 170, 225, 1.6)
def oficina(raiz):   # a oficina: bigorna no toco, a mesa de empenar flecha e as ferramentas prontas
    tubo('to', 13, 15, 22, (-46, -6, 11), 'madeira_escura', raiz, lados=14); anel('ta', 14, 1.2, (-46, -6, 16), 'ferro_escuro', raiz); caixa('b1', (16, 11, 6), (-46, -6, 25), 'ferro_escuro', raiz, 1); caixa('b2', (10, 8, 7), (-46, -6, 31), 'ferro_escuro', raiz, 1); caixa('b3', (30, 12, 8), (-44, -6, 38), 'metal', raiz, 1.6); cone('b4', 1, 5.4, 14, (-66, -6, 39), 'metal', raiz, rot=(0, r(-90), 0)) if False else vara('b4', (-58, -6, 39), (-72, -6, 41), 4, 'metal', raiz)
    for i in range(3): caixa('t%d' % i, (84, 11, 5), (24, -11 + i * 11, 36), 'galho' if i % 2 else 'madeira', raiz, 1, dobra=.5)
    for sx in (-1, 1):
        for sy in (-1, 1): caixa('p%d%d' % (sx, sy), (6, 6, 35), (24 + sx * 37, sy * 12, 17), 'madeira_escura', raiz, 1)
    for i in range(9): vara('fl%d' % i, (-6 + i * 1.4, -12 + i * 2.4, 40 + (i % 2)), (30 + i * 1.4, -9 + i * 2.4, 40 + (i % 2)), .8, 'palha_t', raiz, 5); caixa('fp%d' % i, (7, 2.6, .8), (-4 + i * 1.4, -11.8 + i * 2.4, 41 + (i % 2)), 'toldo' if i % 3 else 'algodao', raiz, .3)
    for i in range(3): caixa('fc%d' % i, (19, 4, 1.4), (47, -11 + i * 8, 40), 'metal', raiz, .4, rot=(0, 0, r(8 * i - 8))); caixa('fh%d' % i, (9, 3.4, 2.6), (34, -12 + i * 7, 40), 'couro', raiz, .6, rot=(0, 0, r(8 * i - 8)))
    for s in (-1, 1): vara('q%d' % s, (s * 60 + 2, 26, 0), (s * 60 + 2, 26, 92), 3, 'madeira_escura', raiz)
    vara('qt', (-62, 26, 90), (66, 26, 90), 2.6, 'galho', raiz); caixa('qp', (118, 3, 32), (2, 27, 68), 'madeira', raiz, 1, dobra=.6)
    for i, x in enumerate((-46, -24, 0, 24, 48)):
        vara('ca%d' % i, (x, 23, 84), (x, 23, 50), 1.6, 'galho', raiz)
        caixa('cb%d' % i, ((18, 6, 6), (15, 5, 9), (4, 3, 15), (18, 5, 5), (12, 5, 10))[i], (x, 22, 84 if i != 2 else 78), 'metal' if i % 2 else 'ferrugem', raiz, 1)
    tubo('ba', 11, 10, 22, (-14, 12, 11), 'madeira', raiz, lados=14); [vara('lc%d' % i, (-18 + i * 4, 12, 16), (-24 + i * 8, 14, 60 + i * 4), 1.2, 'galho', raiz) for i in range(3)]

@peca('patio', 470, 380, 235, 285, 1.6)
def patio(raiz):   # o pátio da caravana: o estrado de carga, os fardos, a trave dos bichos e a bandeira
    for i in range(9): caixa('e%d' % i, (14.6, 70, 5), (-62 + i * 15.4, 0, 12), 'madeira' if i % 2 else 'galho', raiz, 1.2, dobra=.6)
    for x in (-58, 0, 56): caixa('ep%d' % x, (8, 66, 10), (x, 0, 5), 'madeira_escura', raiz, 1)
    caixa('ra', (34, 30, 4), (0, -48, 7), 'galho', raiz, 1, rot=(r(16), 0, 0))
    for k, (x, y, z, w, m) in enumerate(((-48, 12, 27, 26, 'madeira'), (-20, 16, 25, 22, 'galho'), (-46, 13, 49, 20, 'galho'), (-46, -16, 25, 20, 'madeira'))):
        caixa('cx%d' % k, (w, w, w), (x, y, z), m, raiz, 1.4); [caixa('cr%d%d' % (k, s), (w + 1.4, w + 1.4, 3), (x, y, z + s * w * .34), 'ferro_escuro', raiz, .6) for s in (-1, 1)]
    for k, (x, y, z, m) in enumerate(((14, 16, 25, 'lona_c'), (40, 16, 25, 'lona_e'), (27, 14, 43, 'lona_r'), (44, -14, 24, 'bandeira'))):
        bola('fd%d' % k, 14, (x, y, z), m, raiz, esc=(1.05, .8, .8)); [vara('fc%d%d' % (k, s), (x + s * 5, y - 11.6, z - 7), (x + s * 5, y - 7, z + 10), .9, 'corda', raiz, 5) for s in (-1, 1)]
    vara('ma', (68, 26, 0), (68, 26, 128), 3, 'madeira_escura', raiz, 10); [caixa('bn%d' % i, (9.4, 1.4, 25 - i * 2.4), (75 + i * 8.6, 26, 112 - i), 'bandeira' if i % 2 else 'algodao', raiz, .5, rot=(0, r(7), r(9 * (i % 2))), dobra=1) for i in range(4)]
    for s in (-1, 1): vara('tv%d' % s, (-104 + s * 22, -20, 0), (-104 + s * 22, -20, 36), 3.2, 'galho', raiz)
    vara('tt', (-132, -20, 34), (-76, -20, 34), 2.8, 'madeira', raiz); [anel('ta%d' % i, 4, 1, (-118 + i * 14, -22, 30), 'corda', raiz, rot=(r(80), 0, 0)) for i in range(3)]
    tubo('bl', 10, 9, 19, (92, -14, 9), 'madeira', raiz, lados=14); [anel('ba%d' % z, 10, 1, (92, -14, z), 'ferro_escuro', raiz) for z in (4, 14)]

@peca('parede', 400, 330, 200, 260, 1.6)
def parede(raiz):   # a parede de troféus: vazia; o que se pendura nela é desenhado pelo jogo
    for s in (-1, 1): caixa('po%d' % s, (9, 12, 112), (s * 84, 6, 56), 'madeira_escura', raiz, 1.6); caixa('pe%d' % s, (15, 34, 7), (s * 84, 6, 3.5), 'galho', raiz, 1.4); vara('es%d' % s, (s * 84, 34, 2), (s * 84, 9, 66), 2.6, 'galho', raiz)
    for i in range(11): caixa('tb%d' % i, (14.4, 4, 88), (-73 + i * 14.6, 6, 60), ('madeira', 'galho', 'madeira', 'madeira_escura')[i % 4], raiz, 1.1, dobra=.6)
    caixa('ci', (182, 13, 8), (0, 5, 110), 'madeira_escura', raiz, 1.6, dobra=.5); caixa('ba', (166, 10, 6), (0, 3, 14), 'madeira_escura', raiz, 1.2)
    for j in range(3):
        for i in range(6): x, z = -65 + i * 26, 92 - j * 28; vara('pg%d_%d' % (j, i), (x - 5, 4, z), (x - 5, -4, z + 2), 1.1, 'ferro_escuro', raiz, 6); vara('ph%d_%d' % (j, i), (x + 5, 4, z), (x + 5, -4, z + 2), 1.1, 'ferro_escuro', raiz, 6)
    for s in (-1, 1): C.rocha('rc%d' % s, 7, (s * 70, -8, 3), 'pedra', raiz, (1.3, 1, .8), 1.6, 3 + s)

# de lado: o mesmo modelo virado (espelhado no jogo, faz o outro lado). A moldura sobra e é cortada depois.
LADO = {'tenda': 460, 'bau': 200, 'cocho': 320, 'cerca': 260, 'bancada': 300, 'forno': 320, 'curtume': 340, 'salga': 280, 'horta': 380, 'banca': 400, 'salga_v': 280, 'horta_v': 380, 'curtume_v': 340, 'horta_algodao': 380, 'horta_erva': 380, 'horta_cacto': 380, 'tear': 320, 'oficina': 380}
def _vira(n, s):
    f, q, e = P[n]
    def g(raiz): f(raiz); raiz.rotation_euler = (0, 0, r(-90))
    P[n + '_l'] = (g, (s, s + 60, s // 2, int(s * .72)), e)
for n, s in LADO.items(): _vira(n, s)
_desenha = desenha
def desenha(n):
    _desenha(n); f, q, e = P[n]; a = os.path.join(PASTA, n + '.png'); im = Image.open(a).convert('RGBA'); b = im.getbbox()
    if b[0] == 0 or b[1] == 0 or b[2] == im.width or b[3] == im.height: print('ENCOSTA NA BEIRADA', n, b)
    b = [b[0] // 2 * 2, b[1] // 2 * 2, (b[2] + 1) // 2 * 2, (b[3] + 1) // 2 * 2]; im.crop(b).save(a, optimize=True)
    guarda_medida(n, [(b[2] - b[0]) // 2, (b[3] - b[1]) // 2], [q[2] - b[0] // 2, q[3] - b[1] // 2])
def guarda_medida(n, tam, pe):   # um arquivo por peça enquanto desenha (dá para rodar várias ao mesmo tempo); anota() junta tudo
    json.dump({'tam': tam, 'pe': pe}, open(os.path.join(PASTA, '.' + n + '.med'), 'w'))
def anota():
    a = os.path.join(PASTA, 'base.json'); j = json.load(open(a)) if os.path.exists(a) else {'d': 2, 'pecas': {}}
    for m in sorted(os.listdir(PASTA)):
        if m.endswith('.med'): j['pecas'][m[1:-4]] = json.load(open(os.path.join(PASTA, m))); os.remove(os.path.join(PASTA, m))
    open(a, 'w').write('{"d": 2, "pecas": {\n' + ',\n'.join('"%s": %s' % (k, json.dumps(v)) for k, v in sorted(j['pecas'].items())) + '\n}}\n')
if __name__ == '__main__':
    if PEDIDAS != ['junta']:
        for n in PEDIDAS or P: desenha(n)
    else: anota()
