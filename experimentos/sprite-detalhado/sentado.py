"""Freguês sentado (v58): um quadro só por pessoa, num banquinho, com as mãos na mesa. Sai em ../mvp-deserto/arte/gente/sentado/.
    python3 sentado.py lua --amostras=11            (--previa=arquivo --so=baixo para ver antes)
Usa o boneco e as roupas de gente*.py; só a pose muda."""
import math
import os
import runpy
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import gente as N  # noqa: E402
import fazer_sprite as F  # noqa: E402

r = math.radians
ONDE = {'lua': 'gente3', 'ravi': 'gente5', 'pequi': 'gente5', 'brita': 'gente5', 'kesh': 'gente',
        'damiao': 'gente13', 'nuno': 'gente13', 'dita': 'gente13', 'cida': 'gente13'}
principal, pose0, vazio0 = N.main, F.pose, F.vazio


def pose(J, q):
    if q != 'sentado':
        return pose0(J, q)
    pose0(J, 'parado')
    for lado, s in (('esq', -1), ('dir', 1)):      # coxa na horizontal, canela a prumo, pé no chão
        J['coxa_' + lado].rotation_euler = (r(-80), r(9 * -s), 0)
        J['joelho_' + lado].rotation_euler = (r(82), 0, 0)
        J['tornozelo_' + lado].rotation_euler = (r(-2), 0, 0)
        J['ombro_' + lado].rotation_euler = (r(-34), r(8 * -s), 0)
        J['cotovelo_' + lado].rotation_euler = (r(-62), 0, 0)
        J['punho_' + lado].rotation_euler = (0, 0, 0)
    J['pelve'].location.z = F.TORNOZELO + F.CANELA + F.COXA * math.cos(r(80)) - 1
    J['tronco'].rotation_euler = (r(9), 0, 0)
    J['cabeca'].rotation_euler = (r(-4), 0, 0)


def main():
    nome = sys.argv[1]
    faz, jeito, quadro, _ = N.GENTE[nome]

    def com_banco(J):
        faz(J)
        z = F.TORNOZELO + F.CANELA - 7
        mat = next(m for m in ('couro_escuro', 'couro', 'bota', 'cinto') if m in F.COR)
        F.tubo('banco', 15, 14, 5, (0, 2, z), mat, J['raiz'])
        for a in range(4):
            F.tubo('perna_banco%d' % a, 2.2, 2.4, z - 4, (9 * math.cos(a * 1.571 + .78), 2 + 9 * math.sin(a * 1.571 + .78), z - 4), mat, J['raiz'])

    def jeito2(J, q):
        jeito(J, q)
        if 'saia' in J:
            J['saia'].scale = (1.15, 1.9, 0.6)
    N.GENTE[nome] = (com_banco, jeito2, quadro, ['sentado'])
    F.QUADROS = tuple(F.QUADROS) + ('sentado',) if isinstance(F.QUADROS, tuple) else F.QUADROS + ['sentado']
    F.pose = pose
    N.SAIDA = os.path.join(N.SAIDA, 'sentado')
    principal()


N.main = main
onde = ONDE.get(sys.argv[1], 'gente2')
if onde == 'gente':
    main()
else:
    runpy.run_path(os.path.join(AQUI, onde + '.py'), run_name='__main__')
