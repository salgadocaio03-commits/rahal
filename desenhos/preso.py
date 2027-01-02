"""Rahal: mãos atadas. A pessoa puxada pela corrente (parada e oito passos, nas oito direções) e, dentro da gaiola, só de frente:
sentada no chão, sentada olhando para cima, em pé segurando a grade e encolhida de sede.

    python3 preso.py bandido1                    # arte/gente/preso/bandido1.png e .json
    python3 preso.py bandido1 --previa=/tmp/x --so=baixo,direita --colunas=atado3,senta
    python3 preso.py modulos                     # quem dá para desenhar (criança nunca entra)

Vale para qualquer pessoa de gente*.py. O que a pessoa trazia na mão (cajado, lampião) some: tiraram dela."""
import glob
import json
import math
import os
import re
import runpy
import subprocess
import sys
import tempfile

import bpy
from mathutils import Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from gente import F, LADOS, r  # noqa: E402
import gente as N  # noqa: E402
import ferido as W  # noqa: E402

CRIANCA = {'broto', 'nur', 'fuligem', 'baixo_c', 'gute'}
ANDA = ['atado%d' % i for i in range(9)]
GAIOLA = ['senta', 'olha', 'grade', 'encolhe']
QUADROS = ANDA + GAIOLA
NA_MAO = ('bengala', 'lampiao', 'ramo', 'concha', 'capim', 'mala', 'osso', 'pica', 'leque', 'livro', 'almofada', 'colher', 'vara', 'cajado', 'galao', 'caixa', 'luneta')
DO_PUNHO = ('martelo', 'caneca', 'chave', 'pecabra', 'livro', 'balde')


def modulos():
    out = {'bento': 'gente', 'celeste': 'gente', 'kesh': 'gente', 'joca': 'gente'}
    for f in sorted(glob.glob(os.path.join(AQUI, 'gente[0-9]*.py'))):
        t = open(f, encoding='utf8').read()
        t = t[t.index('\nNOVOS'):]
        for n in re.findall(r"'([a-z_0-9]+)': \(", t[:t.index("__main__")]):
            out.setdefault(n, os.path.basename(f)[:-3])
    return {k: v for k, v in out.items() if k not in CRIANCA and k not in ('avental', 'pele')}


def pose(J, q):
    def gira(no, x=0.0, y=0.0, z=0.0):
        J[no].rotation_euler = (r(x), r(y), r(z))
    B = W.BARRIGA.get(NOME[0], 0)

    def maos(ponto, abre=2.0, dica=(26, 2, 14)):
        for lado, s in LADOS:
            W.leva(J, lado, Vector((s * abre, ponto[0] - B, ponto[1])), Vector((s * dica[0], dica[1], dica[2])))
    gira('pelve')
    J['pelve'].location.x = 0
    J['pelve'].location.y = 0 if q.startswith('atado') or q == 'grade' else 16
    if q.startswith('atado'):          # passo curto, ombro caído, cabeça baixa, os pulsos juntos na frente
        n = int(q[5:])
        f0 = 2 * math.pi * (n - 1) / 8 if n else None
        sn, cs, alt = (math.sin(f0), math.cos(f0), []) if n else (0, 0, [])
        for lado, s in LADOS:
            f = (f0 if s < 0 else f0 + math.pi) if n else 0
            a, b = (math.sin(f), max(0.0, math.cos(f))) if n else (0.0, 0.0)
            coxa, joelho = (-9 * a - 2, 6 + 12 * b) if 'saia' in J else (-17 * a - 3, 8 + 24 * b ** 1.3)
            gira('coxa_' + lado, coxa, 3 * -s)
            gira('joelho_' + lado, joelho)
            gira('tornozelo_' + lado, -(coxa + joelho), 3 * s)
            alt.append(F.COXA * math.cos(r(coxa)) + F.CANELA * math.cos(r(coxa + joelho)))
        J['pelve'].location.z = F.TORNOZELO + max(alt)
        gira('tronco', 15 + 1.5 * cs, 0, 4 * sn)
        gira('cabeca', 13, 0, -3 * sn)
        maos((-20, 7 + 1.5 * cs))
        return
    if q == 'grade':                   # em pé, as mãos na grade, a testa quase encostada
        for lado, s in LADOS:
            gira('coxa_' + lado, -4, 5 * -s)
            gira('joelho_' + lado, 6)
            gira('tornozelo_' + lado, -2, 5 * s)
        J['pelve'].location.z = F.TORNOZELO + F.COXA + F.CANELA - 1
        gira('tronco', 9)
        gira('cabeca', 4)
        maos((-23, 34), 13, (30, -6, 10))
        return
    if 'saia' in J:                    # de saia: de joelhos, sentada nos calcanhares, as mãos no colo
        funda = q == 'encolhe'
        for lado, s in LADOS:
            gira('coxa_' + lado, -52, 4 * -s)
            gira('joelho_' + lado, 142)
            gira('tornozelo_' + lado, 40)
        J['pelve'].location.z = F.COXA * math.cos(r(52)) + 6
        gira('tronco', 36 if funda else 8)
        gira('cabeca', {'senta': 16, 'olha': -14, 'encolhe': 32}[q])
        maos((-19, 5))
        return
    # sentado no chão, joelhos dobrados na frente, os braços em volta deles
    funda = q == 'encolhe'
    for lado, s in LADOS:
        sobe = 50 if funda else 38     # a coxa sobe, a canela desce até o pé pousar
        joelho = 9 + F.COXA * math.sin(r(sobe)) - F.TORNOZELO
        canela = math.degrees(math.acos(max(-1.0, min(1.0, joelho / F.CANELA))))
        gira('coxa_' + lado, -(90 + sobe), (3 if funda else 8) * -s)
        gira('joelho_' + lado, 90 + sobe - canela)
        gira('tornozelo_' + lado, canela)
    J['pelve'].location.z = 9
    gira('tronco', 34 if funda else 14)
    gira('cabeca', {'senta': 16, 'olha': -14, 'encolhe': 30}[q])
    maos((-27, 6) if not funda else (-22, 2), 4, (28, -6, 12))


def larga(J):
    """O que a pessoa trazia na mão fica para trás: os nomes de NA_MAO e o que pende do punho sem ter nome em J."""
    nos = [J[k] for k in J if any(k.startswith(n) for n in NA_MAO)]
    nos += [o for lado in ('dir', 'esq') for o in J['punho_' + lado].children if o.name.startswith(DO_PUNHO)]
    for no in nos:
        for o in [no, *no.children_recursive]:
            if o.type in ('MESH', 'CURVE'):
                o.hide_render = True


NOME = ['']


def main():
    nome = NOME[0] = sys.argv[1]
    M = modulos()
    if nome == 'modulos':
        print(' '.join(M))
        return
    if nome in CRIANCA:
        sys.exit('criança não entra aqui')
    op = W.op
    pose0, animar0 = F.pose, F.animar
    F.QUADROS = QUADROS

    def animar(J):
        if 'armas' in J:               # o boneco de referência
            F.pose = lambda J, q: pose0(J, 'parado')
            animar0(J)
            F.pose = pose
            return
        larga(J)
        jeito = F.pose

        def tudo(J, q):
            jeito(J, q)                # a saia, a capa e a barriga de cada um
            pose(J, q)
            if 'saia' in J:
                no_chao = q in ('senta', 'olha', 'encolhe')
                J['saia'].scale = (1.18, 1.65, J['pelve'].location.z / (F.TORNOZELO + F.COXA + F.CANELA) * 1.04) if no_chao else (1.02, 1.2, 1)
                J['saia'].rotation_euler = (r(-6), 0, 0) if no_chao else (0, 0, 0)
            if 'cauda' in J:
                J['cauda'].rotation_euler = (r(-150 if q.startswith('atado') else -118), 0, r(8))
        F.pose = tudo
        animar0(J)
        F.pose = jeito
    F.pose, F.animar = pose, animar
    fora = op('previa')
    tmp = fora or os.path.join(tempfile.mkdtemp(prefix='rahal_preso_'), 'x')
    so = [a for a in sys.argv if a.startswith('--so=')]
    cols = op('colunas')

    if not fora:                       # as quatro de dentro da gaiola só de frente; depois tudo numa folha
        pecas = {}
        for parte, extra in ((ANDA, []), (GAIOLA, ['--so=baixo'])):
            subprocess.run([sys.executable, os.path.abspath(__file__), nome, '--previa=' + tmp, '--colunas=' + ','.join(parte), '--amostras=' + op('amostras', '11')] + extra,
                           check=True, stdout=subprocess.DEVNULL)
            info, p = W.abre(tmp)
            pecas.update(p)
        saida = os.path.join(N.SAIDA, 'preso', nome)
        os.makedirs(os.path.dirname(saida), exist_ok=True)
        pos = W.salva(pecas, saida, QUADROS)
        with open(saida + '.json', 'w') as f:
            json.dump({'quadros': pos, 'colunas': QUADROS, 'linhas': info['linhas'], 'pes': info['pes'], 'dens': info['dens']}, f, separators=(',', ':'))
        return
    principal = N.main

    def com_as_poses():
        faz, jeito, quadro, _ = N.GENTE[nome]
        N.GENTE[nome] = (faz, jeito, quadro, QUADROS)
        principal()
    N.main = com_as_poses
    sys.argv = [nome + '.py', nome, '--previa=' + tmp, '--amostras=' + op('amostras', '11'), '--colunas=' + (cols or ','.join(QUADROS))] + so
    if M[nome] == 'gente':
        N.main()
    else:
        runpy.run_path(os.path.join(AQUI, M[nome] + '.py'), run_name='__main__')


if __name__ == '__main__':
    main()
