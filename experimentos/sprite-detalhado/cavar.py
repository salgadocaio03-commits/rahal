"""Rahal: cavar de verdade. As poses da pá (cava1..4), da picareta (pica1..4) e de cavar com as mãos (terra1..2),
e o desenho das duas ferramentas nessas poses, seguras com as duas mãos.

    python3 cavar.py pa,picareta                 # as ferramentas: ../mvp-deserto/arte/armas/pa_cava.png e picareta_cava.png
    python3 cavar.py pa --previa=/tmp/x --so=baixo
    python3 heroi.py andarilho --cava            # o corpo: arte/heroi/andarilho_<camada>_cava.png (as mesmas camadas de sempre)

Em cada pose está escrito onde fica a ferramenta (a ponta do cabo e a cabeça) e os braços se ajustam até as mãos chegarem nela."""
import math
import os
import sys
import tempfile

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gente import F, r  # noqa: E402

QUADROS = ['cava1', 'cava2', 'cava3', 'cava4', 'pica1', 'pica2', 'pica3', 'pica4', 'terra1', 'terra2']
# pernas (coxa, joelho) da esquerda e da direita, tronco (inclina, gira), cabeça, o fim do cabo e a cabeça da ferramenta
POSES = {
    'cava1': dict(p=((-34, 38), (14, 20)), t=(30, 6), c=-12, cabo=(12, -20, 88), ponta=(0, -50, 24)),      # firma a pá na frente
    'cava2': dict(p=((-56, 72), (4, 52)), t=(48, 30), c=-22, cabo=(8, -36, 66), ponta=(2, -50, -10)),       # crava, com o peso em cima
    'cava3': dict(p=((-52, 66), (4, 50)), t=(40, 24), c=-18, cabo=(20, -22, 69), ponta=(-2, -80, 34)),     # faz alavanca e levanta a areia
    'cava4': dict(p=((-26, 28), (16, 18)), t=(12, -30), c=-2, cabo=(12, -26, 88), ponta=(-50, -46, 84)),   # joga para o lado
    'pica1': dict(p=((-20, 20), (16, 16)), t=(-8, 10), c=-6, cabo=(8, -14, 152), ponta=(14, 26, 180)),     # lá em cima, atrás da cabeça
    'pica2': dict(p=((-26, 28), (18, 18)), t=(10, 2), c=-2, cabo=(4, -32, 134), ponta=(2, -58, 164)),     # desce
    'pica3': dict(p=((-40, 46), (20, 24)), t=(34, -4), c=-12, cabo=(4, -36, 82), ponta=(0, -74, 58)),     # bate
    'pica4': dict(p=((-32, 36), (18, 20)), t=(20, 0), c=-6, cabo=(5, -30, 96), ponta=(1, -70, 106)),      # puxa de volta
}
FERR = {'pa': (14.6, -5, 'cava'), 'picareta': (4, -13, 'pica')}     # onde a mão direita e a esquerda pegam no cabo
MAO = Vector((0, -1, -6.5))


def ferramenta(q):
    """A posição da ferramenta (o eixo -Y dela vai para a cabeça), medida nos pés do boneco."""
    P = POSES[q]
    cabo, ponta = Vector(P['cabo']), Vector(P['ponta'])
    y = (cabo - ponta).normalized()
    x = Vector((1, 0, 0)) if abs(y.x) < 0.75 else Vector((0, -1, 0))
    x = (x - y * x.dot(y)).normalized()
    m = Matrix((x, y, x.cross(y))).transposed().to_4x4()
    fim = FERR['pa'][0] if q.startswith('cava') else FERR['picareta'][0]
    return Matrix.Translation(cabo - y * fim) @ m


def alcanca(J, lado, s, alvo, chute):
    """Gira ombro e cotovelo até a mão chegar em alvo, mexendo o menos possível a partir do chute."""
    base = J['pelve'].matrix_basis @ J['tronco'].matrix_basis
    om, co, pu = (J[k + '_' + lado].location.copy() for k in ('ombro', 'cotovelo', 'punho'))

    def mao(a):
        return (base @ Matrix.Translation(om) @ Euler((a[0], a[1], a[2])).to_matrix().to_4x4() @ Matrix.Translation(co)
                @ Matrix.Rotation(a[3], 4, 'X') @ Matrix.Translation(pu) @ MAO)
    a0 = np.array([r(v) for v in chute], float)
    a = a0.copy()

    def erro(a):
        return np.concatenate([np.array(mao(a) - alvo), 0.6 * (a - a0), [30 * max(0.0, a[3] - r(-6)), 30 * max(0.0, r(-146) - a[3])]])
    for _ in range(60):
        e = erro(a)
        jac = np.array([(erro(a + d) - e) / 1e-4 for d in np.eye(4) * 1e-4]).T
        a = a - np.clip(np.linalg.solve(jac.T @ jac + 1e-3 * np.eye(4), jac.T @ e), -0.3, 0.3)
    J['ombro_' + lado].rotation_euler = tuple(a[:3])
    J['cotovelo_' + lado].rotation_euler = (a[3], 0, 0)
    J['punho_' + lado].rotation_euler = (0, 0, 0)
    return (mao(a) - alvo).length


def pose(J, q):
    def gira(no, x=0.0, y=0.0, z=0.0):
        J[no].rotation_euler = (r(x), r(y), r(z))

    def pernas(esq, dir_, abre):
        alt = []
        for lado, s, (coxa, joelho) in (('esq', -1, esq), ('dir', 1, dir_)):
            gira('coxa_' + lado, coxa, abre * -s)
            gira('joelho_' + lado, joelho)
            gira('tornozelo_' + lado, -(coxa + joelho) if coxa + joelho < 60 else -40, -abre * -s)
            alt.append(F.COXA * math.cos(r(coxa)) + F.CANELA * math.cos(r(coxa + joelho)))
        J['pelve'].location.z = F.TORNOZELO + max(alt)
    gira('pelve')
    if q.startswith('terra'):      # de joelho, puxando a areia com uma mão e depois com a outra
        b = 1 if q == 'terra1' else -1
        pernas((-84, 122), (-34, 118), 9)
        gira('tronco', 50, 0, 9 * b)
        gira('cabeca', -26, 0, -4 * b)
        for lado, s in (('esq', -1), ('dir', 1)):
            longe = s == b
            alcanca(J, lado, s, Vector((9 * s, -58 if longe else -34, 12 if longe else 17)), (-60, 8 * -s, 0, -30))
        return
    P = POSES[q]
    pernas(*P['p'], 7)
    gira('tronco', P['t'][0], 0, P['t'][1])
    gira('cabeca', P['c'], 0, -P['t'][1] * 0.6)
    T, (cima, baixo, _) = ferramenta(q), FERR['pa' if q.startswith('cava') else 'picareta']
    alto = q in ('pica1', 'pica2')
    ed = alcanca(J, 'dir', 1, T @ Vector((0, cima, 0)), (-150 if alto else -40, -10, 0, -50))
    ee = alcanca(J, 'esq', -1, T @ Vector((0, baixo, 0)), (-150 if alto else -45, 14, 0, -40))
    if max(ed, ee) > 4:
        print('longe do cabo:', q, round(ed, 1), round(ee, 1))


def main():
    import armas2 as A
    import armas3 as A3
    import gente as N
    import heroi as H
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    F.AMOSTRAS[0], F.SS = int(op('amostras', 11)), 2
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    for nome in sys.argv[1].split(','):
        armas_cor = {k: v for k, v in F.COR.items() if k.startswith('arma_')}
        N.limpa()
        F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
        F.COR.clear()
        F.COR.update({**H.CORES['andarilho'], **armas_cor, **A.NOVAS, **A3.NOVAS})
        F.refaz_paleta()
        F.MANCHAS.clear()
        F.METAL.update({'arma_fio', 'arma_ferro', 'arma_ouro', 'arma_vao'})
        F.QUADROS, F.pose = QUADROS, pose
        J = {}
        H.G('base')
        H.CORPOS['andarilho'](J)
        H.roupas(J, 'andarilho')
        for o in list(bpy.data.objects):
            if o.get('g') and o['g'] not in ('calca', 'camisa', 'topo'):
                o.hide_render = True
        F.GRUPO[0] = None
        a = A3.vazio('ferramenta', (0, 0, 0), J['raiz'])
        if nome == 'pa':
            A3.pa(a)
        else:
            AR = F.montar_armas(J)
            A.acaba_armas(AR)
            for f in list(AR['picareta'].children):
                m = f.matrix_basis.copy()
                f.parent = a
                f.matrix_parent_inverse = Matrix()
                f.matrix_basis = m
        # a areia que cobre a folha cravada
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -40))
        chao = bpy.context.object
        chao.scale = (500, 500, 80)
        chao.data.materials.append(next(o for o in bpy.data.objects if o.name.startswith('camisa') and o.type == 'MESH').data.materials[0])
        F.animar(J)
        F.cena()
        Q = (F.FWA, F.FHA, F.OXA, F.OYA)
        F.enquadra(*Q)
        N.adensa(Q)
        malhas = [o for o in a.children_recursive if o.type in ('MESH', 'CURVE')]
        b, cols, pecas = os.path.join(tempfile.mkdtemp(prefix='rahal_cavar_'), 'x'), [q for q in QUADROS if q.startswith(FERR[nome][2])], {}
        for o in bpy.data.objects:      # as outras armas do molde não entram
            if o.type in ('MESH', 'CURVE') and o not in malhas and o.name.split('.')[0].startswith(('faca', 'esp_', 'espada', 'sab', 'lan', 'por', 'mac_', 'maca', 'arco')) and not o.get('g'):
                o.hide_render = True
        for dnome, ang in dirs:
            li = [d[0] for d in F.DIRS].index(dnome)
            for ci, q in enumerate(cols):
                N.posiciona(J, q, ang)
                a.matrix_basis = ferramenta(q)
                bpy.context.view_layer.update()
                F.recorte(malhas)
                for qual in ('luz', 'cor'):
                    F.render('%s_%s.png' % (b, qual), qual, so_armas=True)
                im = F.pixelizar(b + '_luz.png', b + '_cor.png')
                ys, xs = np.nonzero(im[..., 3])
                if len(xs):
                    pecas['%d,%d' % (li, ci)] = (int(xs.min()), int(ys.min()), im[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        N.guarda(pecas, os.path.join(op('previa') or A.SAIDA, nome + '_cava'), cols)


if __name__ == '__main__':
    main()
