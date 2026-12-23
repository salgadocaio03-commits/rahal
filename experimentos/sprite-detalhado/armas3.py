"""Rahal: as armas dos itens novos (docs/design/2026-12-23-itens-novos.md) na mão, no molde do armas2.py.

    python3 experimentos/sprite-detalhado/armas3.py escudo,corrente,costas             # em mvp-deserto/arte/armas/
    python3 experimentos/sprite-detalhado/armas3.py corrente --so=baixo --colunas=golpe2 --previa=/tmp/x
O escudo vai no antebraço esquerdo e aparece também parado, andando e correndo. A corrente muda de forma a cada quadro.
'costas' é a peça guardada nas costas (folha extras2: não mexe na extras de hoje).
"""
import math
import os
import sys
import tempfile

import bpy  # noqa: F401
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armas2 as A  # noqa: E402
import gente as N  # noqa: E402
import heroi as H  # noqa: E402
from gente import F, anel, bola, caixa, r, tubo, vazio  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

LAMINA = F.QUADROS_CLASSE['lamina']
COLUNAS = {
    'escudo': [q for q in F.QUADROS if q != 'caido' and not q.startswith(('rola', 'arco'))],
    'corrente': LAMINA,
    'costas': ['costas_escudo', 'costas_corrente'],
}
NOVAS = {'arma_escotilha': '#8a4a30', 'arma_escot_clara': '#ac6a44', 'arma_escot_funda': '#5e2e20', 'arma_tinta': '#d8c69c'}


# ---------- escudo de escotilha ----------
def escudo(a):
    """A tampa de uma escotilha: chapa pintada, aro de ferro com parafusos e o volante no meio. +Z é a frente."""
    tubo('es_disco', 18.6, 19.4, 2.6, (0, 0, 1.6), 'arma_escotilha', a, lados=36)
    bola('es_barriga', 15.4, (0, 0, 1.0), 'arma_escotilha', a, esc=(1, 1, 0.2), seg=32)
    anel('es_aro', 18.8, 1.9, (0, 0, 0.6), 'arma_metal', a)
    anel('es_vinco', 13.2, 0.7, (0, 0, 2.2), 'arma_escot_funda', a)
    for k in range(12):
        x, y = math.cos(r(k * 30 + 15)) * 16.1, math.sin(r(k * 30 + 15)) * 16.1
        bola('es_p%d' % k, 1.15, (x, y, 1.9), 'arma_metal', a, seg=8)
    anel('es_vol', 7.0, 1.15, (0, 0, 6.2), 'arma_fio', a)
    for k in range(3):
        caixa('es_raio%d' % k, (13.4, 1.7, 1.5), (0, 0, 6.0), 'arma_metal', a, 0.4, rot=(0, 0, r(k * 60 + 15)))
    tubo('es_eixo', 2.0, 2.6, 4.0, (0, 0, 6.0), 'arma_ferro', a, lados=12)
    bola('es_cubo', 2.4, (0, 0, 6.6), 'arma_ouro', a, esc=(1, 1, 0.7), seg=12)
    for k, (x, y, w, g) in enumerate(((-9.5, 8.2, 7, 42), (10.4, -6.2, 5, 60), (6.8, 10.4, 4, -30))):
        caixa('es_risco%d' % k, (w, 1.0, 0.6), (x, y, 2.9), 'arma_metal', a, 0.2, rot=(0, 0, r(g)))         # pancadas que já levou
    for k in range(3):
        caixa('es_num%d' % k, (1.5, 4.4, 0.6), (-4 + k * 2.6 - 0.2, -10.6, 3.0), 'arma_tinta', a, 0.2)           # a marca do navio
    for k, (x, y, q) in enumerate(((13.6, 3.4, 2.6), (-12.8, -5.4, 3.0), (3, 13.6, 2.2))):
        bola('es_fer%d' % k, q, (x, y, 1.6), 'arma_ferrugem', a, esc=(1, 0.7, 0.42), seg=12)
    # por trás: duas travessas de madeira e as tiras do braço
    for s in (-1, 1):
        caixa('es_trav%d' % s, (30, 4.0, 1.8), (0, 7.6 * s, -1.0), 'arma_madeira', a, 0.5)
        caixa('es_tira%d' % s, (3.4, 12, 1.6), (6.4 * s, 0, -4.4), 'arma_couro', a, 0.6)


NORMAL = {'parado': (-0.86, -0.5, 0.10), 'passo': (-0.86, -0.5, 0.10), 'corre': (-0.88, -0.46, 0.08), 'bloqueio': (-0.10, -1, 0.10),
          'dano': (-0.9, -0.3, 0.3), 'agachado': (-0.55, -0.82, 0.14), 'forte1': (-0.8, -0.5, 0.5)}
GOLPE = (-0.62, -0.78, 0.10)


def poe_escudo(J, a, q):
    n = Vector(NORMAL.get(q.rstrip('12345678'), NORMAL.get(q, GOLPE))).normalized()
    cot, raiz = J['cotovelo_esq'], J['raiz']
    p = raiz.matrix_world.inverted() @ (cot.matrix_world @ Vector((0, 0, -12)))
    if q == 'bloqueio':
        p = Vector((-1, p.y - 2, p.z - 9))      # na frente do peito e do queixo
    z = n
    x = Vector((0, 0, 1)).cross(z).normalized()
    a.matrix_basis = Matrix.Translation(p + n * (13 if q == 'agachado' else 10 if q.startswith('corre') else 7.5)) @ Matrix((x, z.cross(x), z)).transposed().to_4x4()


# ---------- corrente quebrada ----------
ELOS, PASSO = 13, 4.7
# por onde a corrente passa, a partir da mão (x: lado direito dele, -y: frente, z: cima); atrasada em relação ao golpe
CURVA = {
    'golpe1': [(0, 0, 0), (5, 9, 5), (10, 24, 3), (12, 36, -10), (10, 40, -26)],
    'golpe2': [(0, 0, 0), (11, -9, 3), (20, -26, 2), (18, -46, -2), (4, -60, -7)],
    'golpe3': [(0, 0, 0), (-4, -15, -1), (-18, -29, -4), (-38, -30, -10), (-54, -18, -18)],
    'golpe4': [(0, 0, 0), (-3, -7, -12), (-9, -12, -28), (-18, -14, -44), (-34, -12, -52)],
    'corteb1': [(0, 0, 0), (-11, -2, 2), (-26, 8, 0), (-36, 22, -10), (-38, 30, -26)],
    'corteb2': [(0, 0, 0), (-9, -12, 3), (-13, -30, 2), (-4, -48, -2), (12, -58, -7)],
    'corteb3': [(0, 0, 0), (8, -12, 0), (26, -22, -4), (46, -16, -10), (58, 0, -18)],
    'forte1': [(0, 0, 0), (5, 5, 12), (15, 14, 15), (25, 24, 5), (30, 30, -14)],
    'forte2': [(0, 0, 0), (0, -10, 13), (0, -28, 16), (0, -46, 4), (0, -54, -18)],
    'forte3': [(0, 0, 0), (1, -12, -6), (3, -24, -22), (1, -40, -34), (-8, -56, -36)],
    'bloqueio': [(0, 0, 0), (4, -5, -8), (7, -5, -24), (6, -2, -42), (4, 2, -60)],
}


def corrente(a):
    for k in range(ELOS):
        g = vazio('co_e%d' % k, (0, 0, 0), a)
        o = anel('co_elo%d' % k, 1.95, 0.85, (0, 0, 0), 'arma_metal' if k % 4 else 'arma_ferrugem', g, rot=(r(90), 0, 0), esc=(1, 1.65, 1))
        o.rotation_euler = (r(90), 0, 0) if k % 2 else (r(90), 0, r(90))
    g = vazio('co_ponta', (0, 0, 0), a)               # a grilheta partida: o que pesa na pancada
    for k in range(9):                                 # um aro grosso com uma falta
        an = r(-128 + k * 32)
        caixa('co_g%d' % k, (3.6, 3.9, 3.4), (math.sin(an) * 5.6, 0, -6.2 + math.cos(an) * 5.6), 'arma_ferrugem' if k % 3 else 'arma_escuro', g, 0.7, rot=(0, an, 0))
    caixa('co_fecho', (4.4, 5.2, 4.2), (0, 0, -0.8), 'arma_ferro', g, 0.7)
    bola('co_reb', 1.0, (0, -3.0, -0.8), 'arma_fio', g, seg=8)
    m = vazio('co_mao', (0, 0, 0), a)                  # duas voltas no punho e o resto pendurado
    for k in range(3):
        anel('co_v%d' % k, 4.3, 1.05, (0, 0, 2.2 - k * 2.3), 'arma_metal' if k != 1 else 'arma_ferro', m, rot=(r(8 - 8 * k), r(6 * k), 0), esc=(0.92, 1.12, 1))


def macia(ps, n=60):
    ps = [Vector(p) for p in ps]
    ps = [2 * ps[0] - ps[1]] + ps + [2 * ps[-1] - ps[-2]]
    out = []
    for i in range(1, len(ps) - 2):
        a, b, c, d = ps[i - 1:i + 3]
        for j in range(n // 4):
            t = j / (n // 4)
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [ps[-2]]


def poe_corrente(J, a, q, chao=True, pontos=None, mao=True):
    raiz = J['raiz']
    pun = raiz.matrix_world.inverted() @ J['punho_dir'].matrix_world
    ini = pun @ Vector((0, -1, -5.5)) if mao else Vector((0, 0, 0))
    ps = [ini + p for p in macia(pontos or CURVA[q])]
    if chao:
        for p in ps:
            p.z = max(p.z, 2.4)
    f = {c.name.split('.')[0]: c for c in a.children}
    if mao:
        f['co_mao'].matrix_basis = pun @ Matrix.Translation((0, -0.6, -3.4))
    else:
        f['co_mao'].scale = (0, 0, 0)
    anda, alvo, k, lugar = 0.0, 1.6, 0, []
    for p, s in zip(ps, ps[1:]):
        d = s - p
        while alvo <= anda + d.length and k <= ELOS:
            lugar.append((p + d * ((alvo - anda) / d.length), d.normalized()))
            alvo, k = alvo + PASSO, k + 1
        anda += d.length
    while len(lugar) <= ELOS:                          # a curva acabou antes: segue reto
        p, d = lugar[-1]
        lugar.append((p + d * PASSO, d))
    for i, (p, d) in enumerate(lugar[:ELOS + 1]):
        o = f['co_e%d' % i] if i < ELOS else f['co_ponta']
        o.matrix_basis = Matrix.Translation(p) @ (-d).to_track_quat('Z', 'Y').to_matrix().to_4x4()


# ---------- nas costas ----------
def costas(J):
    tr, D = J['tronco'], {}
    a = D['costas_escudo'] = vazio('ex2_escudo', (0, 31, 28), tr, (r(-94), 0, 0))
    escudo(a)
    a = D['costas_corrente'] = vazio('ex2_corrente', (0, 0, 0), tr)
    corrente(a)
    volta = [(9, 27, 50), (3, 32, 42), (-6, 33, 30), (-9, 32, 17), (-1, 32, 9), (9, 32, 16), (10, 32.5, 28), (4, 33.6, 34)]
    poe_corrente(J, a, None, False, volta[:7], False)
    for o in [o for o in a.children_recursive if o.name.startswith('co_v')]:
        bpy.data.objects.remove(o)
    return D


def main():
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    quais = sys.argv[1].split(',')
    F.AMOSTRAS[0], F.SS = int(op('amostras', 16)), int(op('ss', 2))
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    armas_cor = {k: v for k, v in F.COR.items() if k.startswith('arma_')}
    N.limpa()
    F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    F.COR.clear()
    F.COR.update({**H.CORES['andarilho'], **armas_cor, **A.NOVAS, **NOVAS})
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.METAL.update({'arma_fio', 'arma_ferro', 'arma_ouro', 'arma_vao'})
    J = {}
    H.G('base')
    H.CORPOS['andarilho'](J)
    H.roupas(J, 'andarilho')
    for o in list(bpy.data.objects):            # quem esconde a arma: o corpo de camisa e calça. A mochila não, senão faltaria um pedaço em quem está sem ela
        if o.get('g') and o['g'] not in ('calca', 'camisa', 'topo'):
            o.hide_render = True
    F.GRUPO[0] = None
    P = {}
    for nome, faz in (('escudo', escudo), ('corrente', corrente)):
        if nome in quais:
            P[nome] = vazio('arma3_' + nome, (0, 0, 0), J['raiz'])
            faz(P[nome])
    if 'costas' in quais:
        P.update(costas(J))
    F.animar(J)
    F.cena()
    Q = (F.FWA, F.FHA, F.OXA, F.OYA)
    F.enquadra(*Q)
    N.adensa(Q)
    b = os.path.join(tempfile.mkdtemp(prefix='rahal_armas3_'), 'x')
    malhas = {k: [o for o in v.children_recursive if o.type in ('MESH', 'CURVE')] for k, v in P.items()}

    def desenha(nome):
        for k, l in malhas.items():
            for o in l:
                o.hide_render = k != nome
        F.recorte(malhas[nome])
        for qual in ('luz', 'cor'):
            F.render('%s_%s.png' % (b, qual), qual, so_armas=True)
        im = F.pixelizar(b + '_luz.png', b + '_cor.png')
        ys, xs = np.nonzero(im[..., 3])
        return None if not len(xs) else (int(xs.min()), int(ys.min()), im[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    for nome in quais:
        colunas, pecas = COLUNAS[nome], {}
        for dnome, ang in dirs:
            li = [d[0] for d in F.DIRS].index(dnome)
            for ci, q in enumerate(colunas):
                if op('colunas') and q not in op('colunas').split(','):
                    continue
                N.posiciona(J, 'parado' if nome == 'costas' else q, ang)
                bpy.context.view_layer.update()
                if nome != 'costas':
                    {'escudo': poe_escudo, 'corrente': poe_corrente}[nome](J, P[nome], q)
                im = desenha(q if nome == 'costas' else nome)
                if im:
                    pecas['%d,%d' % (li, ci)] = im
        N.guarda(pecas, os.path.join(op('previa') or A.SAIDA, 'extras2' if nome == 'costas' else nome), colunas)


if __name__ == '__main__':
    main()
