"""Rahal: carregar alguém nas costas. A pose de quem carrega e o desenho de quem vai carregado, atravessado nos ombros.

    python3 carga.py dente                       # o carregado: ../mvp-deserto/arte/gente/carga/dente.png e .json
    python3 carga.py dente --previa=/tmp/x --so=baixo --colunas=carrega0
    python3 heroi.py andarilho --carga           # quem carrega: arte/heroi/andarilho_<camada>_carga.png (as mesmas camadas de sempre)

O carregado é desenhado com o corpo de quem carrega servindo de buraco: no jogo ele vai por cima e a cabeça e os braços
de quem carrega continuam aparecendo na frente. ergue1 e ergue2: abaixado com o corpo já nos ombros, e meio em pé."""
import json
import math
import os
import sys

import bpy  # noqa: F401
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
PRIMEIROS = dict(N.GENTE)   # Bento, Celeste, Kesh e Joca: outro arquivo, ao ser aberto, esvazia essa lista
from gente import F, LADOS, r  # noqa: E402

QUADROS = ['carrega%d' % i for i in range(9)] + ['ergue1', 'ergue2']     # carrega0: parado
QUADRO = (300, 300, 150, 232)


def fase_de(q):
    return 2 * math.pi * (int(q[7:]) - 1) / 8 if q.startswith('carrega') and q != 'carrega0' else None


def pose(J, q):
    """Quem carrega: tronco curvado, joelhos sempre dobrados, passo curto e pesado, as mãos segurando perna e braço."""
    def gira(no, x=0.0, y=0.0, z=0.0):
        J[no].rotation_euler = (r(x), r(y), r(z))
    f0, alt = fase_de(q), []
    anda = f0 is not None
    for lado, s, ff in (('esq', -1, f0), ('dir', 1, (f0 or 0) + math.pi)):
        if q == 'ergue1':
            coxa, joelho = ((-84, 122) if s < 0 else (-34, 118))
        elif q == 'ergue2':
            coxa, joelho = ((-52, 74) if s < 0 else (-24, 62))
        elif not anda:
            coxa, joelho = (-13, 21) if s < 0 else (-6, 17)
        else:
            coxa, joelho = -19 * math.sin(ff) - 5, 15 + 27 * max(0.0, math.cos(ff)) ** 1.4
        abre = 5 if anda else 8
        gira('coxa_' + lado, coxa, abre * -s)
        gira('joelho_' + lado, joelho)
        gira('tornozelo_' + lado, -(coxa + joelho) if q != 'ergue1' or s < 0 else -40, -abre * -s)
        alt.append(F.COXA * math.cos(r(coxa)) + F.CANELA * math.cos(r(coxa + joelho)))
        gira('ombro_' + lado, -40 if s < 0 else -46, 44 * -s)
        gira('cotovelo_' + lado, -128)
        gira('punho_' + lado, -10)
    J['pelve'].location.z = F.TORNOZELO + max(alt)
    b = math.sin(f0) if anda else 0
    gira('pelve', 0, 3.5 * math.cos(f0) if anda else 0, -4 * b)
    incl = {'ergue1': 44, 'ergue2': 34}.get(q, 23)
    gira('tronco', incl, 0, 4 * b)
    gira('cabeca', -incl * 0.75, 0, -3 * b)


def pose_solto(K, q):
    """Quem vai carregado: de barriga nos ombros, mole; braços e pernas balançam atrasados do passo."""
    f0 = fase_de(q)
    b = math.sin(f0 - 0.9) if f0 is not None else 0
    b2 = math.sin(2 * f0 - 0.9) if f0 is not None else 0
    K['pelve'].rotation_euler = (0, 0, 0)
    if 'saia' in K:                    # a saia dobra com as pernas
        K['saia'].rotation_euler, K['saia'].scale = (r(-84 - 3 * b2), 0, 0), (0.95, 0.8, 0.86)
    K['tronco'].rotation_euler = (r(40 + 2.5 * b2), 0, r(4))
    K['cabeca'].rotation_euler = (r(38 + 5 * b2), 0, r(12 + 5 * b))
    for lado, s in LADOS:
        K['ombro_' + lado].rotation_euler = (r(-122 + 7 * b * s + 3 * b2), r((8 if s > 0 else 14) * -s), 0)
        K['cotovelo_' + lado].rotation_euler = (r(-14 - 7 * b), 0, 0)
        K['punho_' + lado].rotation_euler = (r(-12), 0, 0)
        K['coxa_' + lado].rotation_euler = (r(-90 - 4 * s - 3 * b2), r((3 if s > 0 else 8) * -s), 0)
        K['joelho_' + lado].rotation_euler = (r(16 + 8 * b * s), 0, 0)
        K['tornozelo_' + lado].rotation_euler = (r(26), 0, 0)


def main():
    import heroi as H
    nome = sys.argv[1]
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    F.AMOSTRAS[0], F.SS = int(op('amostras', 11)), 2
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    cols = op('colunas').split(',') if op('colunas') else QUADROS
    import runpy
    import preso
    nome_arq = preso.modulos()[nome]   # qualquer pessoa de gente*.py: o arquivo dela registra as cores e os metais
    if nome_arq != 'gente':
        guarda_main, N.main, argv, sys.argv = N.main, lambda: None, sys.argv, [nome_arq + '.py', nome]
        runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), nome_arq + '.py'), run_name='__main__')
        N.main, sys.argv = guarda_main, argv
    if nome_arq == 'gente':
        N.GENTE.update(PRIMEIROS)
    N.limpa()
    F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    F.COR.clear()
    F.COR.update({**H.CORES['andarilho'], **N.CORES[nome]})
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.MANCHAS.update(N.MANCHAS_DE.get(nome, {}))
    F.QUADROS, F.pose = QUADROS, pose
    K = {}
    N.GENTE[nome][0](K)
    for k in K:                       # o que a pessoa trazia na mão fica para trás
        if any(k.startswith(n) for n in preso.NA_MAO):
            for o in [K[k], *K[k].children_recursive]:
                if o.type in ('MESH', 'CURVE'):
                    o.hide_render = True
    dele = {o.name for o in bpy.data.objects}
    pose_solto(K, 'carrega0')
    J = {}
    H.G('base')
    H.corpo_humano(J)
    H.G('camisa')
    H.roupas(J, 'andarilho')
    F.animar(J)
    K['raiz'].parent = J['tronco']
    K['raiz'].rotation_mode = 'QUATERNION'
    from mathutils import Matrix, Vector
    M = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))                     # costas para cima, cabeça para o lado direito
    K['raiz'].rotation_quaternion = M.to_quaternion()
    # a barriga dele em cima da nuca de quem carrega
    K['raiz'].location = Vector((-4, 11, 63)) - M @ (K['pelve'].location + Vector((0, 0, 24)))
    F.cena()
    F.enquadra(*QUADRO)
    N.adensa(QUADRO)
    buraco = bpy.data.materials.new('_buraco')
    buraco.use_nodes = True
    nt = buraco.node_tree
    nt.nodes.clear()
    nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])
    malhas = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials and not o.hide_render]
    vestido = ('', 'calca', 'botas', 'camisa', 'topo')
    fora = [o for o in malhas if o.name not in dele and o.get('g', '') not in vestido]
    malhas = [o for o in malhas if o not in fora]
    for o in fora:
        bpy.data.objects.remove(o)
    A, B = [o for o in malhas if o.name in dele], [o for o in malhas if o.name not in dele]
    deles, meus = N.funde(A), N.funde(B, lambda o: ('j', ()))
    junto = '--junto' in sys.argv      # só para olhar: os dois no mesmo desenho
    if not junto:
        for o in meus:
            o.data.materials[0] = buraco
    pecas, tmp = {}, '/tmp/carga_%d' % os.getpid()
    for dnome, ang in dirs:
        li = [d[0] for d in F.DIRS].index(dnome)
        for q in cols:
            N.posiciona(J, q, ang)
            pose_solto(K, q)
            F.recorte(deles + (meus if junto else []))
            for qual in ('luz', 'cor', 'prof'):
                F.render('%s_%s.png' % (tmp, qual), qual)
            im = F.pixelizar(tmp + '_luz.png', tmp + '_cor.png', tmp + '_prof.png')
            ys, xs = np.nonzero(im[..., 3])
            x0, y0 = int(xs.min()), int(ys.min())
            pecas['%d,%d' % (li, QUADROS.index(q))] = (x0, y0, im[y0:ys.max() + 1, x0:xs.max() + 1])
        print('pronto:', nome, dnome, flush=True)
    for qual in ('luz', 'cor', 'prof'):
        os.remove('%s_%s.png' % (tmp, qual))
    if op('previa'):
        N.guarda(pecas, op('previa'), QUADROS)
        return
    import ferido as W                # com paleta: metade do peso, as mesmas cores
    saida = os.path.join(N.SAIDA, 'carga', nome)
    pos = W.salva(pecas, saida, QUADROS)
    with open(saida + '.json', 'w') as f:
        json.dump({'quadros': pos, 'colunas': QUADROS, 'linhas': [d[0] for d in F.DIRS], 'pes': [F.OX, F.OY], 'dens': N.D}, f, separators=(',', ':'))


if __name__ == '__main__':
    main()
