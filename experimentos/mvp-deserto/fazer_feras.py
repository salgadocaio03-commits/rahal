"""Rahal, mini MVP: os animais grandes (quatro patas), feitos em 3D no Blender e virados pixel art.

Um esqueleto de quadrúpede só, com proporções e peças diferentes para cada bicho:
  cao     - o cachorro do deserto: amigo, anda com você e briga do seu lado
  hiena   - a hiena-do-sal: caça em bando, morde e recua
  couraca - a Couraça: bicho enorme de placas e chifres, que investe; a resposta certa é fugir
Mesmo processo do andarilho (câmera, luz, 5 tons, contorno). 8 direções; quadros:
parado, passo1..4, corre1..4, golpe1 (prepara), golpe2 (bote), dano, caido.

Como rodar (Blender como módulo Python: pip install bpy):
    python3 experimentos/mvp-deserto/fazer_feras.py            # todos
    python3 experimentos/mvp-deserto/fazer_feras.py hiena      # só um
Saída: arte/<bicho>.png e arte/<bicho>.json (como a folha do andarilho).
"""
import json
import math
import os
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import fazer_cenario as fc  # noqa: E402  (carrega o Blender e as cores do cenário)
fs = fc.fs
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Vector  # noqa: E402
from PIL import Image  # noqa: E402

r = math.radians
caixa, bola, tubo, anel, vazio = fs.caixa, fs.bola, fs.tubo, fs.anel, fs.vazio
fs.COR.update({
    'cao': '#b8884e', 'cao_escuro': '#7a5432', 'cao_barriga': '#e0c49a', 'focinho_preto': '#241a16', 'olho_fera': '#e8c84a',
    'hiena': '#a8946a', 'hiena_mancha': '#5a4630', 'hiena_crina': '#3e3024', 'hiena_barriga': '#c8b48a',
    'couraca': '#6e5e50', 'couraca_escura': '#4a3e36', 'placa': '#8e7c62', 'placa_escura': '#5e5040', 'chifre': '#d8ccb0', 'boca_fera': '#5a2a24',
    'coleira': '#a63c2c',
    'raposa': '#d8b47a', 'raposa_escura': '#a87a48', 'raposa_barriga': '#f0e0c0', 'orelha_dentro': '#e8b8a0',
    'corcunda': '#b89a72', 'corcunda_escura': '#8a6e4c', 'corcunda_barriga': '#d8c4a0',
    'garapa': '#7a8a5a', 'garapa_escura': '#4e5a38', 'garapa_barriga': '#c8b890',
    'fardo': '#8a6a42', 'fardo_escuro': '#5e4428', 'fardo_corda': '#c8b088', 'manta': '#a8442e',
    'fucador': '#6a5442', 'fucador_escuro': '#3e3028', 'fucador_crina': '#2a2018', 'presa': '#e8dcc0',
})
fs.MANCHAS.update({
    'cao_pelo': (0.16, [(0.0, 'cao_escuro'), (0.36, 'cao'), (0.72, 'cao')]),
    'hiena_pelo': (0.22, [(0.0, 'hiena_mancha'), (0.4, 'hiena'), (0.75, 'hiena')]),
    'raposa_pelo': (0.18, [(0.0, 'raposa_escura'), (0.38, 'raposa'), (0.75, 'raposa')]),
    'fucador_pelo': (0.2, [(0.0, 'fucador_escuro'), (0.42, 'fucador'), (0.8, 'fucador')]),
    'corcunda_pelo': (0.2, [(0.0, 'corcunda_escura'), (0.42, 'corcunda'), (0.8, 'corcunda')]),
    'garapa_pele': (0.13, [(0.0, 'garapa_escura'), (0.45, 'garapa')]),
    'couraca_pele': (0.12, [(0.0, 'couraca_escura'), (0.45, 'couraca')]),
})
fs.refaz_paleta()

COLUNAS = ['parado', 'passo1', 'passo2', 'passo3', 'passo4', 'corre1', 'corre2', 'corre3', 'corre4', 'golpe1', 'golpe2', 'dano', 'caido']

# proporções de cada bicho (em pixels: 1 unidade = 1 pixel)
BICHOS = {
    'cao': dict(quadro=(150, 120, 75, 94), comp=40, alt_f=34, alt_t=32, larg=13, pele='cao_pelo', barriga='cao_barriga', cabeca=9, focinho=8,
                orelha='em_pe', cauda='enrolada', pata=4.2, extra='coleira'),
    'hiena': dict(quadro=(170, 140, 85, 110), comp=50, alt_f=44, alt_t=34, larg=15, pele='hiena_pelo', barriga='hiena_barriga', cabeca=11, focinho=10,
                  orelha='redonda', cauda='curta', pata=4.8, extra='crina'),
    'raposa': dict(quadro=(140, 110, 70, 86), comp=34, alt_f=28, alt_t=27, larg=10, pele='raposa_pelo', barriga='raposa_barriga', cabeca=8, focinho=8,
                   orelha='grande', cauda='peluda', pata=3.4, extra=None),
    'fucador': dict(quadro=(190, 150, 95, 118), comp=58, alt_f=40, alt_t=34, larg=21, pele='fucador_pelo', barriga='fucador_escuro', cabeca=14, focinho=13,
                    orelha='redonda', cauda='curta', pata=5.4, extra='presas'),
    # bichos de carga: só carregam (ninguém monta)
    'corcunda': dict(quadro=(260, 260, 130, 206), comp=74, alt_f=92, alt_t=86, larg=22, pele='corcunda_pelo', barriga='corcunda_barriga', cabeca=11, focinho=12,
                     orelha='redonda', cauda='curta', pata=5.6, extra='corcova', pesc=2.6, orelha_cor='corcunda_escura'),
    'garapa': dict(quadro=(220, 170, 110, 126), comp=70, alt_f=30, alt_t=30, larg=20, pele='garapa_pele', barriga='garapa_barriga', cabeca=8.5, focinho=15,
                   orelha=None, cauda='lagarto', pata=5.2, extra='carga', pesc=0.7),
    'couraca': dict(quadro=(340, 280, 170, 222), comp=128, alt_f=96, alt_t=88, larg=42, pele='couraca_pele', barriga='couraca_escura', cabeca=26, focinho=22,
                    orelha=None, cauda='porrete', pata=12, extra='placas'),
}


def montar(nome):
    P = BICHOS[nome]
    J = {'P': P}
    raiz = J['raiz'] = vazio(nome, (0, 0, 0))
    hf, ht, L, W = P['alt_f'], P['alt_t'], P['comp'], P['larg']
    alt = (hf + ht) / 2
    corpo = J['corpo'] = vazio('corpo', (0, 0, alt), raiz)
    pele, bar = P['pele'], P['barriga']
    # tronco: peito na frente (-Y), anca atrás (+Y)
    bola('peito', W * 1.05, (0, -L * 0.28, (hf - alt) * 0.6), pele, corpo, esc=(1, 1.1, 1.05))
    bola('barriga', W * 0.95, (0, 0, 0), pele, corpo, esc=(1, 1.7, 0.95))
    bola('anca', W * 0.95, (0, L * 0.3, (ht - alt) * 0.6), pele, corpo, esc=(1, 1.1, 1))
    bola('ventre', W * 0.8, (0, 0, -W * 0.35), bar, corpo, esc=(0.9, 1.6, 0.6))
    # pescoço e cabeça
    pesc = J['pescoco'] = vazio('pescoco', (0, -L * 0.42, (hf - alt) + W * 0.4), corpo, (r(35), 0, 0))
    PL = P.get('pesc', 1.0)
    tubo('pesc', W * 0.62 * (0.7 if PL > 2 else 1), W * 0.75, W * 1.3 * PL, (0, 0, W * 1.25 * PL), pele, pesc, lados=14)
    cab = J['cabeca'] = vazio('cabeca', (0, 0, W * 1.25 * PL), pesc, (r(-35), 0, 0))
    C, F = P['cabeca'], P['focinho']
    bola('cranio', C, (0, 0, C * 0.2), pele, cab, esc=(0.9, 1.05, 0.85))
    bola('focinho', F * 0.62, (0, -C * 0.95, -C * 0.05), pele, cab, esc=(0.8, 1.5, 0.75))
    bola('nariz', F * 0.24, (0, -C * 0.95 - F * 0.9, C * 0.08), 'focinho_preto', cab, esc=(1.2, 0.8, 0.8))
    mand = J['mandibula'] = vazio('mandibula', (0, -C * 0.4, -C * 0.35), cab)
    bola('queixo', F * 0.5, (0, -F * 0.75, -F * 0.05), bar, mand, esc=(0.75, 1.5, 0.45))
    bola('boca', F * 0.42, (0, -F * 0.7, F * 0.12), 'boca_fera', mand, esc=(0.65, 1.4, 0.3))
    for s in (-1, 1):
        bola('olho%d' % s, C * 0.17, (C * 0.48 * s, -C * 0.62, C * 0.42), 'olho_fera', cab)
        bola('pupila%d' % s, C * 0.08, (C * 0.52 * s, -C * 0.74, C * 0.44), 'focinho_preto', cab)
        if nome not in ('couraca', 'corcunda', 'garapa'):
            for k in range(2):
                bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=F * 0.06, radius2=0, depth=F * 0.35)
                fs._fim(bpy.context.active_object, 'dente%d%d' % (s, k), 'chifre', cab, (F * 0.22 * s, -C * 0.95 - F * 0.55 - k * F * 0.25, -C * 0.32), (r(180), 0, 0), liso=False)
        if P['orelha'] == 'em_pe':
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=C * 0.42, radius2=0.3, depth=C * 1.1)
            o = bpy.context.active_object
            fs._fim(o, 'orelha%d' % s, pele, cab, (C * 0.55 * s, C * 0.15, C * 0.95), (r(-12), r(18 * s), 0), liso=False)
            o.scale = (1, 0.45, 1)
        elif P['orelha'] == 'grande':   # a raposa: orelhas enormes, de dentro rosado
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=C * 0.62, radius2=0.3, depth=C * 1.9)
            o = bpy.context.active_object
            fs._fim(o, 'orelha%d' % s, pele, cab, (C * 0.6 * s, C * 0.1, C * 1.35), (r(-10), r(24 * s), 0), liso=False)
            o.scale = (1, 0.4, 1)
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=C * 0.36, radius2=0.2, depth=C * 1.3)
            o = bpy.context.active_object
            fs._fim(o, 'orelha_in%d' % s, 'orelha_dentro', cab, (C * 0.6 * s, C * 0.02, C * 1.25), (r(-10), r(24 * s), 0), liso=False)
            o.scale = (1, 0.3, 1)
        elif P['orelha'] == 'redonda':
            bola('orelha%d' % s, C * 0.42, (C * 0.62 * s, C * 0.2, C * 0.85), P.get('orelha_cor', 'hiena_mancha'), cab, esc=(0.8, 0.35, 1))
    # chifres da Couraça: dois grandes curvos para a frente e um no focinho
    if nome == 'couraca':
        for s in (-1, 1):
            j = vazio('chifre_base%d' % s, (C * 0.62 * s, -C * 0.1, C * 0.6), cab, (r(-30), r(40 * s), 0))
            for k, (comp, rr, curva) in enumerate(((16, 6.5, 30), (14, 4.6, 34), (12, 2.6, 30))):
                tubo('chifre%d_%d' % (s, k), rr * 0.8, rr, comp + 1, (0, 0, 0), 'chifre', j, rot=(r(180), 0, 0), lados=10)
                j = vazio('chj%d_%d' % (s, k), (0, 0, comp), j, (r(curva), 0, 0))
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=5, radius2=0, depth=16)
        fs._fim(bpy.context.active_object, 'chifre_nariz', 'chifre', cab, (0, -C * 1.15, C * 0.45), (r(-30), 0, 0), liso=False)
        for k in range(5):   # placas de couraça por cima do lombo, cada uma com um espinho
            a = -0.48 + k * 0.24
            bola('placa%d' % k, W * 0.95, (0, a * L, W * 0.42 - abs(k - 2) * 1.5), 'placa' if k % 2 else 'placa_escura', corpo, esc=(1.12, 0.42, 0.62))
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=4.5, radius2=0, depth=13)
            fs._fim(bpy.context.active_object, 'espinho%d' % k, 'chifre', corpo, (0, a * L, W * 1.08 - abs(k - 2) * 2.5), (r(12), 0, 0), liso=False)
        bola('gola', C * 1.25, (0, C * 0.75, C * 0.55), 'placa_escura', cab, esc=(1.45, 0.3, 1.1), rot=(r(-25), 0, 0))
        for k in range(5):
            an = r(-60 + k * 30)
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=3, radius2=0, depth=9)
            fs._fim(bpy.context.active_object, 'gola_esp%d' % k, 'chifre', cab, (math.sin(an) * C * 1.75, C * 0.9, C * 0.55 + math.cos(an) * C * 1.35), (r(-25), an, 0), liso=False)
    if P['extra'] == 'crina':   # crina escura da nuca até o meio das costas
        for k in range(7):
            caixa('crina%d' % k, (3, 7, 7 - abs(k - 3) * 0.6), (0, -L * 0.45 + k * L * 0.1, W * 0.95 + (3 - abs(k - 3)) * 0.4), 'hiena_crina', corpo, 1, rot=(r(-20), 0, 0))
    if P['extra'] == 'presas':   # o Fuçador: duas presas curvas para cima e crina eriçada no lombo
        for s in (-1, 1):
            j = vazio('presa_base%d' % s, (P['focinho'] * 0.32 * s, -P['cabeca'] * 1.1, -P['cabeca'] * 0.25), J['cabeca'], (r(-70), r(-20 * s), 0))
            tubo('presa%d' % s, 1.0, 2.2, 9, (0, 0, 0), 'presa', j, rot=(r(180), 0, 0), lados=8)
        for k in range(8):
            caixa('crina%d' % k, (3, 6, 9 - abs(k - 3) * 0.9), (0, -L * 0.48 + k * L * 0.11, W * 0.95 + (3 - abs(k - 3)) * 0.5), 'fucador_crina', corpo, 1, rot=(r(-25), 0, 0))
    if P['extra'] in ('corcova', 'carga'):   # bicho de carga: fardos nos dois lados, amarrados por cima
        if P['extra'] == 'corcova':   # duas corcovas de couro grosso
            for k, y in enumerate((-L * 0.16, L * 0.18)):
                bola('corcova%d' % k, W * 0.8, (0, y, W * 1.05), pele, corpo, esc=(0.85, 1.05, 1.15))
        bola('manta', W * 1.0, (0, 0, W * 0.55), 'manta', corpo, esc=(1.08, 1.5, 0.5))
        for s in (-1, 1):
            caixa('fardo%d' % s, (W * 0.55, L * 0.42, W * 0.95), (s * W * 1.08, 0, W * 0.05), 'fardo', corpo, 3)
            caixa('fardo_tampa%d' % s, (W * 0.6, L * 0.44, W * 0.2), (s * W * 1.1, 0, W * 0.5), 'fardo_escuro', corpo, 1.5)
            for k in (-1, 1):
                caixa('corda%d%d' % (s, k), (W * 0.62, 1.4, W * 1.05), (s * W * 1.1, k * L * 0.12, W * 0.05), 'fardo_corda', corpo, 0.4)
            bola('cabaca%d' % s, W * 0.24, (s * W * 1.05, -L * 0.24, -W * 0.25), 'corcunda_escura' if nome == 'corcunda' else 'fardo_escuro', corpo)
        caixa('rolo_carga', (W * 0.5, L * 0.38, W * 0.5), (0, 0, W * 1.0 if nome == 'garapa' else W * 1.25), 'fardo_corda', corpo, 2)
        anel('cabresto', W * 0.45 if nome == 'corcunda' else W * 0.55, 1.2, (0, 0, W * 1.1 * P.get('pesc', 1)), 'fardo_escuro', pesc)
    if P['extra'] == 'coleira':
        anel('coleira', W * 0.7, 1.5, (0, 0, W * 0.25), 'coleira', pesc)
        bola('plaquinha', 1.6, (0, -W * 0.72, W * 0.1), 'metal', pesc)
    # cauda
    J['cauda'] = []
    seg = vazio('cauda0', (0, L * 0.45, (ht - alt) + W * 0.5), corpo, (r(-60 if P['cauda'] not in ('enrolada', 'lagarto') else -25 if P['cauda'] == 'enrolada' else -100), 0, 0))
    forma = {'enrolada': [(8, 3, 35), (7, 2.6, 40), (6, 2.2, 40), (5, 1.8, 30)], 'curta': [(8, 3.2, 12), (7, 2.8, 10), (6, 3.4, 5)],
             'porrete': [(26, 11, 8), (24, 9, 8), (20, 7, 8), (12, 11, 0)],
             'peluda': [(7, 3.2, 12), (7, 4.2, 10), (7, 4.6, 8), (6, 3.6, 6)],
             'lagarto': [(18, 8, 14), (17, 6.4, 10), (16, 4.6, 8), (14, 3.0, 6), (10, 1.8, 4)]}[P['cauda']]
    for k, (comp, raio, curva) in enumerate(forma):
        J['cauda'].append(seg)
        mat = 'raposa_barriga' if P['cauda'] == 'peluda' and k == len(forma) - 1 else 'placa_escura' if P['cauda'] == 'porrete' and k == len(forma) - 1 else ('hiena_crina' if P['cauda'] == 'curta' and k == len(forma) - 1 else pele)
        if P['cauda'] == 'porrete' and k == len(forma) - 1:
            bola('porrete', raio, (0, 0, comp * 0.5), mat, seg, esc=(1, 1, 1.3))
        else:
            tubo('cauda%d' % k, raio * 0.85, raio, comp + 1, (0, 0, 0), mat, seg, rot=(r(180), 0, 0), lados=10)
        seg = vazio('cauda_j%d' % k, (0, 0, comp), seg, (r(curva), 0, 0))
    # pernas: ombro/quadril -> joelho -> pata; dianteiras em -Y, traseiras em +Y
    J['pernas'] = []
    pt = P['pata']
    for nome_p, (sx, sy) in (('fe', (-1, -1)), ('fd', (1, -1)), ('te', (-1, 1)), ('td', (1, 1))):
        h = hf if sy < 0 else ht
        top = vazio('perna_' + nome_p, (sx * W * (0.95 if P['cauda'] == 'lagarto' else 0.62), sy * L * 0.34, (h - alt) * 0.5), corpo)
        coxa_c, canela_c = h * 0.5, h * 0.5
        tubo('coxa_' + nome_p, pt * 1.45, pt * 1.05, coxa_c + 2, (0, 0, 0), pele, top, lados=10)
        joe = vazio('joelho_' + nome_p, (0, 0, -coxa_c), top)
        tubo('canela_' + nome_p, pt * 1.0, pt * 0.8, canela_c - pt * 0.3, (0, 0, 0), pele if nome != 'couraca' else 'couraca_escura', joe, lados=10)
        bola('pata_' + nome_p, pt, (0, -pt * 0.5, -canela_c + pt * 0.65), 'focinho_preto' if nome == 'couraca' else pele, joe, esc=(1, 1.35, 0.6))
        J['pernas'].append((top, joe, sx, sy))
    return J


def pose(J, q):
    P = J['P']
    W = P['larg']
    alt = (P['alt_f'] + P['alt_t']) / 2
    raiz, corpo = J['raiz'], J['corpo']
    corpo.location = (0, 0, alt)
    corpo.rotation_euler = (0, 0, 0)
    J['pescoco'].rotation_euler = (r(35), 0, 0)
    J['cabeca'].rotation_euler = (r(-35), 0, 0)
    J['mandibula'].rotation_euler = (0, 0, 0)
    for seg in J['cauda']:
        seg.rotation_euler.z = 0
    for top, joe, sx, sy in J['pernas']:
        top.rotation_euler = (0, 0, 0)
        joe.rotation_euler = (0, 0, 0)
    if q.startswith('passo') or q.startswith('corre'):
        k = int(q[5:])
        fase = (k - 1) / 4 * 2 * math.pi
        corre = q.startswith('corre')
        amp = 34 if corre else 20
        for top, joe, sx, sy in J['pernas']:
            if corre:   # galope: as dianteiras juntas, as traseiras juntas, meio passo depois
                f = fase + (0 if sy < 0 else math.pi) + (0.35 if sx > 0 else 0)
            else:       # trote: diagonais juntas
                f = fase + (0 if sx * sy > 0 else math.pi)
            a = math.sin(f) * amp
            top.rotation_euler.x = r(-a)
            joe.rotation_euler.x = r(max(0, math.cos(f)) * (40 if corre else 26) * (1 if sy > 0 else -1) * -1)
        corpo.location.z = alt + abs(math.sin(fase)) * (W * 0.18 if corre else W * 0.06)
        corpo.rotation_euler.x = r(math.sin(fase) * (7 if corre else 2))
        J['pescoco'].rotation_euler.x = r(35 + (math.sin(fase) * 6 if corre else 0) + (14 if corre else 0))
        J['cabeca'].rotation_euler.x = r(-35 - (10 if corre else 0))
        for i, seg in enumerate(J['cauda']):
            seg.rotation_euler.z = r(math.sin(fase - i) * (16 if corre else 9))
    elif q == 'golpe1':   # prepara o bote: agacha atrás, cabeça baixa
        corpo.location.z = alt * 0.86
        corpo.rotation_euler.x = r(-8)
        J['pescoco'].rotation_euler.x = r(70)
        J['cabeca'].rotation_euler.x = r(-55)
        for top, joe, sx, sy in J['pernas']:
            top.rotation_euler.x = r(24 if sy > 0 else -14)
            joe.rotation_euler.x = r(-30 if sy > 0 else 20)
    elif q == 'golpe2':   # o bote: esticado para a frente, boca aberta
        corpo.location = (0, -W * 0.8, alt * 1.04)
        corpo.rotation_euler.x = r(8)
        J['pescoco'].rotation_euler.x = r(75)
        J['cabeca'].rotation_euler.x = r(-62)
        J['mandibula'].rotation_euler.x = r(-28)
        for top, joe, sx, sy in J['pernas']:
            top.rotation_euler.x = r(-34 if sy < 0 else 38)
            joe.rotation_euler.x = r(18 if sy < 0 else -12)
    elif q == 'dano':
        corpo.rotation_euler = (r(6), r(-8), r(10))
        J['pescoco'].rotation_euler.x = r(8)
        J['cabeca'].rotation_euler.x = r(-2)
        J['mandibula'].rotation_euler.x = r(-16)
        for top, joe, sx, sy in J['pernas']:
            top.rotation_euler.x = r(10 * sy)
    elif q == 'caido':   # deitado de lado, pernas para fora
        corpo.location.z = W * 0.95
        corpo.rotation_euler = (0, r(88), 0)
        J['pescoco'].rotation_euler.x = r(20)
        J['cabeca'].rotation_euler.x = r(-20)
        J['mandibula'].rotation_euler.x = r(-10)
        for top, joe, sx, sy in J['pernas']:
            top.rotation_euler.x = r(-20 * sy)
            joe.rotation_euler.x = r(12 * sy)


def faz(nome):
    P = BICHOS[nome]
    FW, FH, OX, OY = P['quadro']
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fs.MATS.clear(); fs.DOBRA = None; fc.ROCHA = None
    fs.ELEV = 30
    fs.FW, fs.FH, fs.OX, fs.OY = FW, FH, OX, OY
    J = montar(nome)
    fs.cena()
    tmp = tempfile.mkdtemp(prefix='rahal_fera_')
    so = [a[5:].split(',') for a in sys.argv if a.startswith('--so=')]
    DIRS = [d for d in fs.DIRS if not so or d[0] in so[0]]
    cols = [a[10:].split(',') for a in sys.argv if a.startswith('--colunas=')]
    cols = cols[0] if cols else COLUNAS
    folha = np.zeros((FH * len(DIRS), FW * len(COLUNAS), 4), np.uint8)
    for li, (dn, ang) in enumerate(DIRS):
        for ci, q in enumerate(COLUNAS):
            if q not in cols:
                continue
            pose(J, q)
            J['raiz'].rotation_euler = (0, 0, r(ang))
            bpy.context.view_layer.update()
            b = os.path.join(tmp, '%s_%s' % (dn, q))
            for qual in ('luz', 'cor', 'prof'):
                fs.render('%s_%s.png' % (b, qual), qual)
            folha[li * FH:(li + 1) * FH, ci * FW:(ci + 1) * FW] = fs.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
        print('pronto:', nome, dn, flush=True)
    Image.fromarray(folha).save(os.path.join(fc.ARTE, nome + '.png'))
    with open(os.path.join(fc.ARTE, nome + '.json'), 'w') as f:
        json.dump({'quadro': [FW, FH], 'pes': [OX, OY], 'colunas': COLUNAS, 'linhas': [d[0] for d in DIRS]}, f)
    print(nome, 'salvo', flush=True)


if __name__ == '__main__':
    pedidos = [a for a in sys.argv[1:] if not a.startswith('-')] or list(BICHOS)
    for n in pedidos:
        faz(n)
