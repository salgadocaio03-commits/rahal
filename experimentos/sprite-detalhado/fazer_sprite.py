"""Rahal: sprite de personagem bem detalhado, feito em 3D no Blender e convertido em pixel art.

Experimento fora do jogo. Monta por script um andarilho com bem mais detalhe (rosto, mechas de cabelo,
dedos, gola, dobras no tecido, cinto com fivela, calça camuflada com bolsos, botas com cadarço, mochila
com fivelas, cantil e saco de dormir), anima uma caminhada de 8 quadros com joelhos e cotovelos dobrando
e os pés presos no chão, e renderiza em 8 direções.

O pós-processo segue técnicas de pixel art feita à mão:
- 5 tons por cor, com a sombra puxada para o frio e a luz puxada para o quente (hue shifting);
- contorno externo colorido ("sel-out"): mais escuro que a cor de dentro, um pouco mais claro do lado da luz;
- linhas internas onde uma parte passa na frente de outra (usando a profundidade do render);
- sem nenhuma suavização: cada pixel tem uma cor da paleta.

Como rodar (Blender como módulo Python: pip install bpy):
    python3 experimentos/sprite-detalhado/fazer_sprite.py
Saída: folha.png (9 colunas: parado + 8 passos; 8 linhas: as 8 direções) e folha.json (tamanhos).
"""
import colorsys
import json
import math
import os
import random
import sys
import tempfile

import bpy  # precisa vir antes de bmesh e mathutils
import bmesh
import numpy as np
from mathutils import Vector
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
FW, FH = 160, 200        # quadro final, em pixels (1 unidade do Blender = 1 pixel)
OX, OY = 80, 172         # onde ficam os pés dentro do quadro
SS = 3                   # renderiza 3x maior e reduz
ELEV = 30                # câmera: graus acima do horizonte (vista de cima em 3/4)
DIRS = [('baixo', 0), ('baixo_direita', 45), ('direita', 90), ('cima_direita', 135),
        ('cima', 180), ('cima_esquerda', -135), ('esquerda', -90), ('baixo_esquerda', -45)]
NPASSOS = 8
QUADROS = (['parado'] + ['passo%d' % (i + 1) for i in range(NPASSOS)] +
           ['golpe1', 'golpe2', 'golpe3', 'golpe4', 'bloqueio', 'dano', 'caido', 'agachado'])
GOLPES = {'golpe1', 'golpe2', 'golpe3', 'golpe4'}   # quadros com a faca na mão

# ---------- cores base (sRGB) ----------
COR = {
    'pele': '#c98e64', 'boca': '#8a4c3c', 'olho': '#1a120c', 'olho_branco': '#e4dccb', 'iris': '#4f6a3a',
    'cabelo': '#5e3c22', 'cabelo_escuro': '#43291a',
    'camisa': '#7c7e7e',
    'camo1': '#4e5636', 'camo2': '#68704a', 'camo3': '#363d26', 'camo4': '#5e5236',
    'bota': '#4e3420', 'sola': '#2a1f17', 'cadarco': '#b4a684',
    'couro': '#6a4428', 'metal': '#a4a49c',
    'mochila': '#6a5838', 'lona': '#4a3c26', 'rolo': '#8a5e3e', 'cantil': '#5e6a52', 'tampa': '#2a2a28',
}
METAL = {'metal'}
# materiais manchados: ruído -> rampa de cores (nome: escala do ruído, [(posição, cor), ...])
MANCHAS = {'camo': (0.11, [(0.0, 'camo3'), (0.40, 'camo4'), (0.48, 'camo1'), (0.60, 'camo2')])}
SEM_TONS = {'olho'}      # o preto do olho fica de uma cor só
SEM_CONTORNO = set()     # cores que se misturam com o chão (areia amontoada) não ganham contorno


def hex_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lin(h):
    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_rgb(h)
    return (f(r), f(g), f(b), 1.0)


# ---------- materiais: luz de verdade, cor chapada e profundidade ----------
MATS = {}
CAM_D = 400.0


def material(nome):
    if nome in MATS:
        return MATS[nome]
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.inputs['Roughness'].default_value = 0.35 if nome in METAL else 0.85
    bsdf.inputs['Metallic'].default_value = 1.0 if nome in METAL else 0.0
    bsdf.inputs['Specular IOR Level'].default_value = 0.5 if nome in METAL else 0.15
    emi = nt.nodes.new('ShaderNodeEmission')
    if nome in MANCHAS:
        escala, cores = MANCHAS[nome]
        tc = nt.nodes.new('ShaderNodeTexCoord')
        nz = nt.nodes.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = escala
        nz.inputs['Detail'].default_value = 1.0
        nz.inputs['Roughness'].default_value = 0.4
        nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
        rampa = nt.nodes.new('ShaderNodeValToRGB')
        rampa.color_ramp.interpolation = 'CONSTANT'
        el = rampa.color_ramp.elements
        for i, (pos, c) in enumerate(cores):
            e = el[i] if i < 2 else el.new(pos)
            e.position, e.color = pos, lin(COR[c])
        nt.links.new(nz.outputs['Fac'], rampa.inputs['Fac'])
        nt.links.new(rampa.outputs['Color'], bsdf.inputs['Base Color'])
        nt.links.new(rampa.outputs['Color'], emi.inputs['Color'])
    else:
        bsdf.inputs['Base Color'].default_value = lin(COR[nome])
        emi.inputs['Color'].default_value = lin(COR[nome])
    # profundidade: distância até a câmera, guardada como cor (0 = perto, 1 = longe)
    cd = nt.nodes.new('ShaderNodeCameraData')
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = CAM_D - 150
    mr.inputs['From Max'].default_value = CAM_D + 150
    nt.links.new(cd.outputs['View Z Depth'], mr.inputs['Value'])
    prof = nt.nodes.new('ShaderNodeEmission')
    nt.links.new(mr.outputs['Result'], prof.inputs['Color'])
    m['n'] = {'luz': bsdf.name, 'cor': emi.name, 'prof': prof.name}
    nt.links.new(bsdf.outputs[0], out.inputs['Surface'])
    MATS[nome] = m
    return m


def modo(qual):
    for m in MATS.values():
        nt = m.node_tree
        out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
        nt.links.new(nt.nodes[m['n'][qual]].outputs[0], out.inputs['Surface'])


# ---------- peças ----------
def vazio(nome, loc, pai=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(o)
    o.parent = pai
    o.location = loc
    o.rotation_euler = rot
    return o


def _fim(o, nome, mat, pai, loc, rot, liso=True):
    o.name = nome
    o.data.materials.append(material(mat))
    if liso:
        for p in o.data.polygons:
            p.use_smooth = True
    o.parent = pai
    o.location = loc
    o.rotation_euler = rot
    return o


DOBRA = None


def dobras(o, forca):
    """Dobras de tecido: subdivide e empurra a superfície com um ruído suave."""
    global DOBRA
    if DOBRA is None:
        DOBRA = bpy.data.textures.new('dobras', 'CLOUDS')
        DOBRA.noise_scale = 7.0
    sub = o.modifiers.new('sub', 'SUBSURF')
    sub.subdivision_type = 'SIMPLE'   # só divide, sem encolher a forma
    sub.levels = sub.render_levels = 2
    d = o.modifiers.new('dobra', 'DISPLACE')
    d.texture = DOBRA
    d.strength = forca
    d.texture_coords = 'OBJECT'


def caixa(nome, tam, loc, mat, pai, raio=1.0, rot=(0, 0, 0), dobra=0.0):
    """Caixa de cantos arredondados."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.active_object
    o.scale = tam
    bpy.ops.object.transform_apply(scale=True)
    if raio:
        bv = o.modifiers.new('canto', 'BEVEL')
        bv.width, bv.segments = raio, 3
        bv.limit_method = 'NONE'
    _fim(o, nome, mat, pai, loc, rot, liso=raio > 0)
    if dobra:
        dobras(o, dobra)
    return o


def bola(nome, raio, loc, mat, pai, esc=(1, 1, 1), rot=(0, 0, 0), seg=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=max(8, seg // 2), radius=raio)
    o = bpy.context.active_object
    o.scale = esc
    bpy.ops.object.transform_apply(scale=True)
    return _fim(o, nome, mat, pai, loc, rot)


def tubo(nome, r1, r2, comp, loc, mat, pai, rot=(0, 0, 0), lados=16, dobra=0.0):
    """Tronco de cone de r1 (em cima) a r2 (embaixo), indo de z=0 até z=-comp no espaço da peça."""
    bpy.ops.mesh.primitive_cone_add(vertices=lados, radius1=r2, radius2=r1, depth=comp)
    o = bpy.context.active_object
    for v in o.data.vertices:
        v.co.z -= comp / 2
    _fim(o, nome, mat, pai, loc, rot)
    if dobra:
        dobras(o, dobra)
    return o


def anel(nome, r, grossura, loc, mat, pai, rot=(0, 0, 0), esc=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=grossura, major_segments=24, minor_segments=8)
    o = bpy.context.active_object
    o.scale = esc
    bpy.ops.object.transform_apply(scale=True)
    return _fim(o, nome, mat, pai, loc, rot)


# ---------- o personagem (olha para -Y; 1 unidade = 1 pixel) ----------
COXA, CANELA = 36.0, 33.0
TORNOZELO = 9.0
QUADRIL = TORNOZELO + COXA + CANELA      # 78


def montar():
    J = {}
    raiz = J['raiz'] = vazio('andarilho', (0, 0, 0))
    pelve = J['pelve'] = vazio('pelve', (0, 0, QUADRIL), raiz)
    # quadril e cinto
    caixa('quadril', (25, 15, 14), (0, 0, 2), 'camo', pelve, 5, dobra=0.5)
    cinto = tubo('cinto', 13.2, 13.2, 4.2, (0, 0, 10.6), 'couro', pelve, lados=28)
    cinto.scale = (1, 0.66, 1)
    caixa('fivela', (5, 1.2, 4.2), (0, -8.6, 8.5), 'metal', pelve, 0.5)
    caixa('fivela_meio', (2.4, 1.4, 1.8), (0, -9.0, 8.5), 'couro', pelve, 0.3)
    caixa('bolsinha', (6.5, 5, 8), (12.2, -2, 4), 'couro', pelve, 1.2)
    caixa('bolsinha_tampa', (7, 5.4, 2.6), (12.3, -2, 7.4), 'couro', pelve, 0.8)
    caixa('bolsinha_botao', (1.4, 0.8, 1.4), (12.3, -4.9, 6.4), 'metal', pelve, 0.3)
    caixa('faca_bainha', (3.2, 3.2, 11), (-12.6, 1, 1), 'couro', pelve, 0.8, rot=(0, math.radians(8), 0))
    caixa('faca_cabo', (2.4, 2.4, 6), (-12.0, 1, 9.5), 'tampa', pelve, 0.8, rot=(0, math.radians(8), 0))
    # pernas: quadril -> joelho -> tornozelo
    for lado, s in (('esq', -1), ('dir', 1)):
        coxa = J['coxa_' + lado] = vazio('coxa_' + lado, (9 * s, 0, 0), pelve)
        tubo('calca_coxa_' + lado, 7.8, 6.4, COXA + 2, (0, 0, 1), 'camo', coxa, dobra=0.7)
        # bolso lateral com tampa e botão
        caixa('bolso_' + lado, (2.4, 11, 12), (7.2 * s, 0, -17), 'camo', coxa, 1.0, dobra=0.3)
        caixa('bolso_tampa_' + lado, (2.8, 11.6, 3.4), (7.6 * s, 0, -11.6), 'camo', coxa, 0.8)
        caixa('bolso_botao_' + lado, (1.0, 1.6, 1.6), (9.1 * s, 0, -12.2), 'metal', coxa, 0.3)
        joe = J['joelho_' + lado] = vazio('joelho_' + lado, (0, 0, -COXA), coxa)
        bola('joelho_' + lado, 6.6, (0, -0.4, 0), 'camo', joe)
        tubo('calca_canela_' + lado, 6.3, 5.6, CANELA - 8, (0, 0, 0), 'camo', joe, dobra=0.6)
        # cano da bota com cadarço
        tubo('cano_' + lado, 6.0, 5.6, 13, (0, 0, -CANELA + 13), 'bota', joe)
        anel('borda_cano_' + lado, 5.9, 1.0, (0, 0, -CANELA + 13), 'bota', joe)
        for i in range(4):
            caixa('cadarco_%s%d' % (lado, i), (5.2, 0.8, 0.9), (0, -5.7, -CANELA + 11 - i * 3), 'cadarco', joe, 0.3,
                  rot=(0, math.radians(18 if i % 2 else -18), 0))
        tor = J['tornozelo_' + lado] = vazio('tornozelo_' + lado, (0, 0, -CANELA), joe)
        caixa('pe_' + lado, (11.5, 19, 9), (0, -4.5, -4.2), 'bota', tor, 3.2)
        bola('bico_' + lado, 5.8, (0, -12.5, -4.8), 'bota', tor, esc=(1, 1.1, 0.75))
        caixa('lingua_' + lado, (5, 6, 2), (0, -8.5, -0.6), 'bota', tor, 0.8, rot=(math.radians(-20), 0, 0))
        for i in range(2):
            caixa('cadarco_pe_%s%d' % (lado, i), (5.4, 0.8, 0.9), (0, -7.5 - i * 3.2, -0.6 + i * 1.0), 'cadarco', tor, 0.3,
                  rot=(math.radians(-20), 0, math.radians(15 if i % 2 else -15)))
        caixa('sola_' + lado, (12.6, 25, 2.8), (0, -6.2, -8.6), 'sola', tor, 1.0)
    # tronco
    tr = J['tronco'] = vazio('tronco', (0, 0, 8), pelve)
    caixa('camisa', (30, 18, 40), (0, 0, 26), 'camisa', tr, 7, dobra=0.8)
    caixa('barra', (31, 19, 4), (0, 0, 7.5), 'camisa', tr, 1.8)
    anel('gola', 5.8, 1.5, (0, -0.8, 46.2), 'camisa', tr, rot=(math.radians(-12), 0, 0))
    tubo('pescoco', 5.0, 5.4, 10, (0, 0.5, 54), 'pele', tr)
    # alças da mochila: por cima do ombro e descendo pela frente, com tira no peito e fivela
    for s in (-1, 1):
        caixa('alca_ombro_%d' % s, (4.2, 19, 1.6), (8.5 * s, 0.5, 46.6), 'lona', tr, 0.6)
        caixa('alca_frente_%d' % s, (4.2, 1.6, 30), (8.2 * s, -9.4, 31), 'lona', tr, 0.6, rot=(0, math.radians(4 * s), 0))
        caixa('regulagem_%d' % s, (5, 1.8, 3), (8.0 * s, -10.0, 22), 'metal', tr, 0.4)
        caixa('ponta_alca_%d' % s, (3.4, 1.4, 9), (7.8 * s, -9.9, 15), 'lona', tr, 0.5)
    caixa('tira_peito', (14, 1.4, 2.4), (0, -10.4, 36), 'lona', tr, 0.4)
    caixa('fivela_peito', (3.6, 1.8, 3.2), (0, -10.8, 36), 'tampa', tr, 0.4)
    # mochila
    caixa('mochila', (27, 14, 31), (0, 16.5, 27), 'mochila', tr, 5, dobra=0.7)
    caixa('mochila_tampa', (27.6, 9, 9), (0, 17.5, 41), 'lona', tr, 3, rot=(math.radians(-10), 0, 0))
    caixa('bolso_frente', (19, 5.5, 13), (0, 24.6, 17), 'mochila', tr, 2.5, dobra=0.4)
    caixa('bolso_frente_tampa', (19.6, 6.2, 4), (0, 24.8, 23.4), 'lona', tr, 1.2)
    for s in (-1, 1):
        caixa('tira_mochila_%d' % s, (2.8, 1.2, 22), (6.5 * s, 27.6, 25), 'couro', tr, 0.4)
        caixa('fivela_mochila_%d' % s, (3.8, 1.6, 3.2), (6.5 * s, 28.2, 21), 'metal', tr, 0.4)
    # bolso do lado com o cantil
    caixa('bolso_lado', (4.5, 10, 12), (14.4, 16, 15), 'lona', tr, 1.5)
    tubo('cantil', 5.2, 5.2, 13, (16.0, 15, 31), 'cantil', tr, lados=20)
    bola('cantil_ombro', 5.2, (16.0, 15, 31), 'cantil', tr, esc=(1, 1, 0.45))
    tubo('cantil_tampa', 2.3, 2.3, 3, (16.0, 15, 35.5), 'tampa', tr)
    anel('cantil_cinta', 5.4, 0.8, (16.0, 15, 24.5), 'couro', tr)
    anel('mosquetao', 2.2, 0.55, (-14.6, 13, 33), 'metal', tr, rot=(0, math.radians(90), 0), esc=(1, 1, 1.6))
    # saco de dormir amarrado em cima
    tubo('rolo', 7.0, 7.0, 32, (16, 14, 50.5), 'rolo', tr, rot=(0, math.radians(90), 0), lados=20, dobra=0.4)
    for s in (-1, 1):
        anel('rolo_amarra_%d' % s, 7.2, 0.9, (8.5 * s, 14, 50.5), 'couro', tr, rot=(0, math.radians(90), 0))
        bola('rolo_ponta_%d' % s, 6.4, (15.8 * s, 14, 50.5), 'rolo', tr, esc=(0.25, 1, 1))
    # braços: ombro -> cotovelo -> punho
    for lado, s in (('esq', -1), ('dir', 1)):
        omb = J['ombro_' + lado] = vazio('ombro_' + lado, (16.5 * s, 0, 40), tr)
        bola('ombro_' + lado, 7.0, (0, 0, -1), 'camisa', omb)
        tubo('manga_' + lado, 7.0, 6.6, 13, (0, 0, 0), 'camisa', omb, dobra=0.5)
        anel('barra_manga_' + lado, 6.2, 0.9, (0, 0, -12.6), 'camisa', omb)
        tubo('braco_' + lado, 4.7, 4.3, 16, (0, 0, -10), 'pele', omb)
        cot = J['cotovelo_' + lado] = vazio('cotovelo_' + lado, (0, 0, -26), omb)
        bola('cotovelo_' + lado, 4.3, (0, 0, 0), 'pele', cot)
        tubo('antebraco_' + lado, 4.3, 3.3, 21, (0, 0, 0), 'pele', cot)
        pun = J['punho_' + lado] = vazio('punho_' + lado, (0, 0, -21), cot)
        caixa('palma_' + lado, (3.6, 6.6, 7.5), (0, -0.4, -3.6), 'pele', pun, 1.4)
        bola('polegar_' + lado, 1.5, (-1.4 * s, -3.6, -3.2), 'pele', pun, esc=(1, 1, 2.0), rot=(math.radians(20), 0, 0))
        for i in range(4):
            bola('dedo_%s%d' % (lado, i), 1.25, (0.2 * s, -2.4 + i * 1.65, -8.6), 'pele', pun, esc=(1, 0.9, 2.2))
    # faca na mão direita: só aparece nos quadros de golpe (a escala vai a zero nos outros)
    faca = J['faca'] = vazio('faca', (0, -1, -6.5), J['punho_dir'])
    caixa('faca_mao_cabo', (2.6, 6, 2.6), (0, 1.5, 0), 'tampa', faca, 0.6)
    caixa('faca_mao_guarda', (4.2, 1.0, 3.4), (0, -1.8, 0), 'metal', faca, 0.3)
    caixa('faca_mao_lamina', (1.0, 15, 3.0), (0, -9.5, 0.3), 'metal', faca, 0.4)
    # cabeça
    cab = J['cabeca'] = vazio('cabeca', (0, 0, 69), tr)
    bola('cranio', 13, (0, 0, 0), 'pele', cab, esc=(1, 0.95, 1.08), seg=28)
    bola('queixo', 8.5, (0, -4.6, -8.2), 'pele', cab, esc=(1.15, 1.0, 0.85))
    # rosto delicado: tudo rente à pele, sem nada saltado
    bola('nariz', 1.5, (0, -12.15, -2.8), 'pele', cab, esc=(1.0, 0.75, 1.35))
    for s in (-1, 1):
        bola('orelha_%d' % s, 3.4, (12.5 * s, 0.6, -1.2), 'pele', cab, esc=(0.4, 0.85, 1.2))
        # olho escuro amendoado, quase achatado na pele, com um pontinho de brilho
        bola('olho_%d' % s, 1.8, (4.2 * s, -11.75, 0.3), 'olho', cab, esc=(1.0, 0.4, 1.45))
        bola('brilho_%d' % s, 0.7, (4.2 * s - 0.6, -12.35, 1.1), 'olho_branco', cab)
        # sobrancelha fina e alta, com a ponta de dentro levantada: expressão tranquila
        caixa('sobrancelha_%d' % s, (4.4, 0.8, 0.8), (4.5 * s, -11.5, 4.9), 'cabelo', cab, 0.25,
              rot=(0, math.radians(9 * s), 0))
        caixa('costeleta_%d' % s, (1.6, 3.6, 6), (12.4 * s, -1.6, 2.4), 'cabelo', cab, 0.6)
    caixa('boca', (3.4, 0.8, 0.7), (0, -11.35, -7.3), 'boca', cab, 0.25)
    if 'bandana' in COR:   # lenço cobrindo nariz e boca (bandidos)
        bola('bandana', 13.3, (0, -0.4, -5.6), 'bandana', cab, esc=(1.0, 0.98, 0.55), seg=24)
        bola('bandana_no', 2.6, (0, 12.4, -4.6), 'bandana', cab, esc=(1.3, 0.8, 1.0))
    cabelo(cab)
    return J


def cabelo(cab):
    """Calota de cabelo seguindo a linha do couro cabeludo, mais mechas soltas por cima."""
    r = 13.9
    me = bpy.data.meshes.new('calota')
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=r)
    corte = [v for v in bm.verts if v.co.z < -3.5 - 7.5 * (v.co.y / r)]
    bmesh.ops.delete(bm, geom=corte, context='VERTS')
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new('calota', me)
    bpy.context.scene.collection.objects.link(o)
    o.scale = (1.0, 0.98, 1.06)
    sol = o.modifiers.new('grossura', 'SOLIDIFY')
    sol.thickness = 1.6
    _fim(o, 'calota', 'cabelo', cab, (0, 0.6, 0.6), (0, 0, 0))
    rnd = random.Random(4)
    n = 0
    # mechas: espalhadas pela calota, caindo para trás e para os lados
    for lat in (70, 50, 30, 12):
        for k in range(14 if lat < 60 else 6):
            lon = k / (14 if lat < 60 else 6) * 360 + rnd.uniform(-8, 8) + lat
            la, lo = math.radians(lat), math.radians(lon)
            d = Vector((math.cos(la) * math.sin(lo), math.cos(la) * math.cos(lo), math.sin(la)))
            if d.z < -0.25 - 0.55 * d.y:      # abaixo da linha do cabelo
                continue
            if d.y < -0.15 and lat < 45:      # deixa o rosto e as têmporas livres
                continue
            if d.y < -0.25 and abs(d.x) > 0.4:  # nada caindo na lateral do rosto (aparece de perfil)
                continue
            flui = (Vector((0, 0.55, -1)) - d * d.dot(Vector((0, 0.55, -1)))).normalized()
            curta = d.y < -0.3
            if curta:                         # franja curta, penteada para o lado
                flui = (Vector((0.7, 0.2, -0.15)) - d * d.dot(Vector((0.7, 0.2, -0.15)))).normalized()
            p = d * (r + 0.6) + flui * 3.2
            m = bola('mecha%d' % n, 2.6, tuple(p), 'cabelo' if rnd.random() < 0.65 else 'cabelo_escuro', cab,
                     esc=(rnd.uniform(0.9, 1.25), 0.75, rnd.uniform(1.4, 1.7) if curta else rnd.uniform(2.0, 2.7)), seg=10)
            m.rotation_mode = 'QUATERNION'
            m.rotation_quaternion = flui.to_track_quat('Z', 'Y')
            m.location = Vector(m.location) + Vector((0, 0.6, 0.6))
            n += 1


# ---------- animação ----------
def pose(J, nome):
    """Põe o boneco na pose do quadro pelo nome: parado, passo1..8, golpe1..4, bloqueio, dano, caido, agachado."""
    r = math.radians

    def gira(no, x=0.0, y=0.0, z=0.0):
        J[no].rotation_euler = (r(x), r(y), r(z))

    def pernas(esq, dir_, abre=3):
        """esq e dir_ = (coxa, joelho). O tornozelo deixa o pé reto e o quadril fica na altura certa."""
        alturas = []
        for lado, s, (coxa, joelho) in (('esq', -1, esq), ('dir', 1, dir_)):
            gira('coxa_' + lado, coxa, abre * -s)
            gira('joelho_' + lado, joelho)
            gira('tornozelo_' + lado, -(coxa + joelho), -abre * -s)
            alturas.append(COXA * math.cos(r(coxa)) + CANELA * math.cos(r(coxa + joelho)))
        J['pelve'].location.z = TORNOZELO + max(alturas)

    def bracos(esq, dir_):
        """(ombro para a frente/trás, ombro para fora, cotovelo, punho) de cada braço."""
        for lado, s, (ox, oy, cot, pun) in (('esq', -1, esq), ('dir', 1, dir_)):
            gira('ombro_' + lado, ox, oy * -s)
            gira('cotovelo_' + lado, cot)
            gira('punho_' + lado, pun)

    J['faca'].scale = (1, 1, 1) if nome in GOLPES else (0, 0, 0)
    gira('pelve')
    if nome.startswith('passo'):
        fase = 2 * math.pi * (int(nome[5:]) - 1) / NPASSOS
        alturas = []
        for lado, s, f in (('esq', -1, fase), ('dir', 1, fase + math.pi)):
            coxa = -26 * math.sin(f)                         # negativo leva o pé para a frente
            joelho = 6 + 34 * max(0.0, math.cos(f)) ** 1.4     # dobra no meio do balanço
            gira('coxa_' + lado, coxa, 2 * -s)
            gira('joelho_' + lado, joelho)
            gira('tornozelo_' + lado, -(coxa + joelho) + 4 * math.sin(f), -2 * -s)
            alturas.append(COXA * math.cos(r(coxa)) + CANELA * math.cos(r(coxa + joelho)))
            braco = 22 * math.sin(f)                         # braço vai ao contrário da perna do mesmo lado
            gira('ombro_' + lado, braco, 6 * -s)
            gira('cotovelo_' + lado, -(10 + 22 * max(0.0, -math.sin(f))))
            gira('punho_' + lado, -6 * max(0.0, -math.sin(f)))
        # o pé de apoio fica sempre no chão: o quadril sobe e desce de verdade
        J['pelve'].location.z = TORNOZELO + max(alturas)
        gira('pelve', 0, 0, -4 * math.sin(fase))
        gira('tronco', 5, 0, 7 * math.sin(fase))
        gira('cabeca', -3, 0, -4 * math.sin(fase))
        return
    if nome == 'golpe1':      # prepara: faca lá atrás, por cima do ombro
        pernas((-18, 14), (14, 10), 6)
        bracos((-40, 12, -40, 0), (42, 22, -96, -10))
        gira('tronco', -4, 0, 24); gira('cabeca', -4, 0, -16)
    elif nome == 'golpe2':    # o golpe: o braço desce cortando para a frente
        pernas((-22, 18), (16, 14), 6)
        bracos((20, 12, -30, 0), (-96, 6, -12, 10))
        gira('tronco', 10, 0, -16); gira('cabeca', -2, 0, 8)
        J['pelve'].location.z -= 2
    elif nome == 'golpe3':    # segue o movimento, cruzando o corpo
        pernas((-22, 20), (16, 16), 6)
        bracos((28, 14, -24, 0), (-58, -22, -22, 20))
        gira('tronco', 14, 0, -26); gira('cabeca', -2, 0, 12)
        J['pelve'].location.z -= 3
    elif nome == 'golpe4':    # volta à guarda
        pernas((-12, 10), (8, 8), 5)
        bracos((-20, 10, -30, 0), (-34, 8, -36, 0))
        gira('tronco', 6, 0, -8); gira('cabeca', -2)
    elif nome == 'bloqueio':  # braços cruzados na frente do rosto, joelhos dobrados
        pernas((-14, 22), (10, 22), 7)
        bracos((-104, -26, -78, 0), (-98, -24, -82, 0))
        gira('tronco', 8); gira('cabeca', 6)
    elif nome == 'dano':      # levou o golpe: o corpo vai para trás
        pernas((-6, 8), (16, 14), 7)
        bracos((24, 30, -26, 0), (30, 26, -30, 0))
        gira('tronco', -14, 0, 6); gira('cabeca', -16, 0, -8)
    elif nome == 'caido':     # deitado de costas (o laço principal vira o corpo)
        pernas((-4, 10), (-2, 6), 10)
        bracos((-6, 34, -24, 0), (-4, 40, -30, 0))
        gira('tronco', 0); gira('cabeca', 10, 0, 18)
    elif nome == 'agachado':  # de cócoras, com as mãos à frente (catar, se esconder)
        pernas((-78, 118), (-52, 120), 8)
        bracos((-58, 10, -40, 0), (-48, 12, -34, 0))
        gira('tronco', 26); gira('cabeca', -14)
    else:                     # parado
        pernas((-2, 4), (-2, 4), 3)
        bracos((2, 7, -10, 0), (2, 7, -10, 0))
        gira('tronco', 1); gira('cabeca', -2)
        J['pelve'].location.z -= 0.6


def animar(J):
    """Grava as poses como animação na linha do tempo (quadro 1 = parado, 2..9 = passos)."""
    for i, q in enumerate(QUADROS):
        pose(J, q)
        for nome, o in J.items():
            if nome == 'raiz':
                continue
            o.keyframe_insert('rotation_euler', frame=i + 1)
            o.keyframe_insert('location', frame=i + 1)
            o.keyframe_insert('scale', frame=i + 1)


# ---------- câmera, luz, render ----------
def cena():
    sc = bpy.context.scene
    cam = bpy.data.cameras.new('cam')
    cam.type = 'ORTHO'
    cam.ortho_scale = FH
    cam.sensor_fit = 'VERTICAL'
    cam.clip_end = 2000
    co = bpy.data.objects.new('cam', cam)
    sc.collection.objects.link(co)
    e = math.radians(ELEV)
    sobe = OY - FH / 2           # o chão embaixo do boneco cai no pixel (OX, OY)
    alvo = Vector((OX - FW / 2, sobe * math.sin(e), sobe * math.cos(e)))
    co.location = alvo + Vector((0, -CAM_D * math.cos(e), CAM_D * math.sin(e)))
    co.rotation_euler = (math.radians(90 - ELEV), 0, 0)
    sc.camera = co
    # luz principal de cima à esquerda, luz de recorte de trás à direita e céu suave
    for nome, forca, rot in (('sol', 3.2, (40, -38, -18)), ('recorte', 1.6, (-55, 40, 25))):
        l = bpy.data.lights.new(nome, 'SUN')
        l.energy, l.angle = forca, math.radians(2)
        lo = bpy.data.objects.new(nome, l)
        sc.collection.objects.link(lo)
        lo.rotation_euler = tuple(math.radians(a) for a in rot)
    w = bpy.data.worlds.new('ceu')
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = (0.9, 0.95, 1.0, 1)
    bg.inputs['Strength'].default_value = 0.34
    sc.world = w
    r = sc.render
    r.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.use_denoising = False
    sc.cycles.filter_width = 0.01
    sc.cycles.max_bounces = 3
    r.film_transparent = True
    r.resolution_x, r.resolution_y = FW * SS, FH * SS
    r.resolution_percentage = 100
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'


def render(caminho, qual):
    sc = bpy.context.scene
    modo(qual)
    sc.cycles.samples = 64 if qual == 'luz' else 1
    sc.render.filepath = caminho
    bpy.ops.render.render(write_still=True)


# ---------- pós-processo ----------
NOMES = list(COR)
BASES = np.array([hex_rgb(COR[k]) for k in NOMES], float)


def rampa(rgb, nome):
    """5 tons: sombra funda, sombra, meio, luz, brilho. A sombra puxa para o azul-violeta e a luz para o amarelo."""
    if nome in SEM_TONS:
        return [rgb] * 5
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
    out = []
    for i, (kv, ks, kh) in enumerate(((0.52, 1.18, 0.06), (0.74, 1.10, 0.03), (1, 1, 0), (1.17, 0.88, -0.025), (1.33, 0.72, -0.045))):
        alvo = 0.72 if kh > 0 else 0.14          # violeta frio para a sombra, amarelo quente para a luz
        dh = ((alvo - h + 0.5) % 1.0) - 0.5
        hh = (h + dh * abs(kh) * 4) % 1.0 if s > 0.05 else h
        r, g, b = colorsys.hsv_to_rgb(hh, min(1, s * ks), min(1, v * kv))
        out.append((round(r * 255), round(g * 255), round(b * 255)))
    return out


PALETA = np.array([rampa(hex_rgb(COR[k]), k) for k in NOMES], np.uint8)   # (K, 5, 3)


def refaz_paleta():
    """Recalcula as cores conhecidas depois de mudar COR (outra roupa, peças de cenário)."""
    global NOMES, BASES, PALETA
    NOMES = list(COR)
    BASES = np.array([hex_rgb(COR[k]) for k in NOMES], float)
    PALETA = np.array([rampa(hex_rgb(COR[k]), k) for k in NOMES], np.uint8)
LIMIARES = (0.42, 0.70, 1.02, 1.42)     # luz recebida / cor base -> tom 0..4


def ler(caminho):
    return np.asarray(Image.open(caminho).convert('RGBA'), float)


def de_srgb(a):
    a = a / 255
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def pixelizar(arq_luz, arq_cor, arq_prof):
    luz, cha, prof = ler(arq_luz), ler(arq_cor), ler(arq_prof)
    alfa = cha[..., 3] > 127
    dist = np.abs(cha[..., None, :3] - BASES[None, None]).sum(-1)
    ident = dist.argmin(-1)
    lum = lambda a: a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
    razao = lum(luz) / np.maximum(lum(cha), 1)
    tom = np.digitize(razao, LIMIARES)
    z = de_srgb(prof[..., 0]) * 300                 # profundidade em unidades (pixels)
    K = len(NOMES)
    bloco = lambda a: a.reshape(FH, SS, FW, SS, *a.shape[2:]).swapaxes(1, 2).reshape(FH, FW, SS * SS, *a.shape[2:])
    a_b, id_b, tom_b, z_b = bloco(alfa), bloco(ident), bloco(tom), bloco(z)
    cont = (np.eye(K, dtype=np.int32)[id_b] * a_b[..., None]).sum(2)
    k = cont.argmax(-1)
    certo = a_b & (id_b == k[..., None])
    t = (np.eye(5, dtype=np.int32)[tom_b] * certo[..., None]).sum(2).argmax(-1)
    zz = np.where(certo, z_b, 1e9).min(-1)
    cheio = a_b.sum(-1) >= 4
    # linhas internas: um pixel fica mais escuro quando o vizinho está bem mais perto da câmera
    linha = np.zeros_like(cheio)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        vz = np.full_like(zz, 1e9)
        vk = np.full_like(k, -1)
        vc = np.zeros_like(cheio)
        ys = slice(max(0, dy), FH + min(0, dy)); yd = slice(max(0, -dy), FH + min(0, -dy))
        xs = slice(max(0, dx), FW + min(0, dx)); xd = slice(max(0, -dx), FW + min(0, -dx))
        vz[yd, xd], vk[yd, xd], vc[yd, xd] = zz[ys, xs], k[ys, xs], cheio[ys, xs]
        dif = zz - vz
        linha |= cheio & vc & (((dif > 5) & (vk != k)) | (dif > 11))
    t = np.where(linha, np.maximum(0, t - 2), t)
    # a areia amontoada não passa do tom do chão, para não fazer uma auréola clara em volta da peça
    t = np.where(np.isin(k, [NOMES.index(n) for n in SEM_CONTORNO if n in NOMES]), np.minimum(t, 2), t)
    out = np.zeros((FH, FW, 4), np.uint8)
    out[..., :3] = PALETA[k, t]
    out[..., 3] = np.where(cheio, 255, 0)
    out[~cheio, :3] = 0
    # contorno externo colorido: a sombra funda da cor de dentro, escurecida;
    # do lado da luz (em cima e à esquerda) fica um pouco mais claro
    for dy, dx, k_esc in ((1, 0, 0.62), (0, 1, 0.62), (-1, 0, 0.42), (0, -1, 0.42)):
        ys = slice(max(0, dy), FH + min(0, dy)); yd = slice(max(0, -dy), FH + min(0, -dy))
        xs = slice(max(0, dx), FW + min(0, dx)); xd = slice(max(0, -dx), FW + min(0, -dx))
        alvo = np.zeros_like(cheio); alvo[yd, xd] = cheio[ys, xs]
        vk = np.zeros_like(k); vk[yd, xd] = k[ys, xs]
        novo = alvo & ~cheio & (out[..., 3] == 0) & ~np.isin(vk, [NOMES.index(n) for n in SEM_CONTORNO if n in NOMES])
        cor = (PALETA[vk, 0].astype(float) * k_esc).astype(np.uint8)
        out[novo, :3] = cor[novo]
        out[novo, 3] = 255
    if cheio[0].any() or cheio[-1].any() or cheio[:, 0].any() or cheio[:, -1].any():
        print('AVISO: o personagem encosta na borda do quadro', arq_luz, file=sys.stderr)
    return out


def main():
    # --paleta=arquivo.json troca cores (outra pessoa); --saida=nome muda o nome da folha
    for a in sys.argv:
        if a.startswith('--paleta='):
            with open(a[9:]) as f:
                COR.update(json.load(f))
            refaz_paleta()
    saida = next((a[8:] for a in sys.argv if a.startswith('--saida=')), os.path.join(AQUI, 'folha'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    J = montar()
    animar(J)
    cena()
    sc = bpy.context.scene
    folha = np.zeros((FH * len(DIRS), FW * len(QUADROS), 4), np.uint8)
    tmp = tempfile.mkdtemp(prefix='rahal_hd_')
    so = [a for a in sys.argv if a.startswith('--so=')]
    dirs = [d for d in DIRS if not so or d[0] in so[0][5:].split(',')]
    cols = [a for a in sys.argv if a.startswith('--colunas=')]
    cols = cols[0][10:].split(',') if cols else QUADROS
    for dnome, ang in dirs:
        li = [d[0] for d in DIRS].index(dnome)
        for ci, q in enumerate(QUADROS):
            if q not in cols:
                continue
            if q == 'caido':   # caído é sempre igual: deitado de costas, cabeça para longe da câmera
                J['raiz'].rotation_euler = (math.radians(-90), 0, 0)
                J['raiz'].location = (0, 0, 24)
            else:
                J['raiz'].rotation_euler = (0, 0, math.radians(ang))
                J['raiz'].location = (0, 0, 0)
            sc.frame_set(ci + 1)
            b = os.path.join(tmp, '%s_%s' % (dnome, q))
            for qual in ('luz', 'cor', 'prof'):
                render('%s_%s.png' % (b, qual), qual)
            folha[li * FH:(li + 1) * FH, ci * FW:(ci + 1) * FW] = pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
            if '--grande' in sys.argv and q == 'parado':
                os.replace(b + '_luz.png', os.path.join(AQUI, 'render_%s.png' % dnome))
        print('pronto:', dnome, flush=True)
    Image.fromarray(folha).save(saida + '.png')
    with open(saida + '.json', 'w') as f:
        json.dump({'quadro': [FW, FH], 'pes': [OX, OY], 'colunas': QUADROS, 'linhas': [d[0] for d in DIRS]}, f, indent=1)
    cores = {tuple(c) for c in folha[folha[..., 3] > 0][:, :3]}
    print('%s.png salva: %dx%d, %d cores' % (saida, folha.shape[1], folha.shape[0], len(cores)))


if __name__ == '__main__':
    main()
