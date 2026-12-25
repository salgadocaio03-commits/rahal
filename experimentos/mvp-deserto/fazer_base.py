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

# de lado: o mesmo modelo virado (espelhado no jogo, faz o outro lado). A moldura sobra e é cortada depois.
LADO = {'tenda': 460, 'bau': 200, 'cocho': 320, 'cerca': 260, 'bancada': 300, 'forno': 320, 'curtume': 340, 'salga': 280, 'horta': 380, 'banca': 400, 'salga_v': 280, 'horta_v': 380, 'curtume_v': 340}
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
