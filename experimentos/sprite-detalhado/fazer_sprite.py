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
from mathutils import Euler, Vector
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
FW, FH = 160, 200        # quadro final, em pixels (1 unidade do Blender = 1 pixel)
OX, OY = 80, 172         # onde ficam os pés dentro do quadro
FWA, FHA, OXA, OYA = 300, 260, 150, 202   # quadro das camadas de arma (maior: armas compridas e golpes por cima)
SS = 3                   # renderiza 3x maior e reduz
ELEV = 30                # câmera: graus acima do horizonte (vista de cima em 3/4)
DIRS = [('baixo', 0), ('baixo_direita', 45), ('direita', 90), ('cima_direita', 135),
        ('cima', 180), ('cima_esquerda', -135), ('esquerda', -90), ('baixo_esquerda', -45)]
NPASSOS = 8
QUADROS = (['parado'] + ['passo%d' % (i + 1) for i in range(NPASSOS)] + ['corre%d' % (i + 1) for i in range(NPASSOS)] +
           ['golpe1', 'golpe2', 'golpe3', 'golpe4',     # corte da direita para a esquerda
            'corteb1', 'corteb2', 'corteb3',            # corte de volta, da esquerda para a direita
            'forte1', 'forte2', 'forte3',               # golpe forte, por cima da cabeça
            'estoca1', 'estoca2', 'estoca3',            # estocada (lança)
            'pancada1', 'pancada2', 'pancada3',         # pancada (porrete e maça)
            'arco1', 'arco2',                           # puxar e soltar a flecha
            'bloqueio', 'dano', 'caido', 'agachado',
            'rola1', 'rola2', 'rola3', 'rola4'])        # rolamento
# armas: desenhadas numa camada à parte, por cima do corpo (o corpo esconde a parte que fica atrás dele)
ARMAS = ['faca', 'espada', 'sabre', 'lanca', 'porrete', 'maca', 'arco', 'picareta']
CLASSE = {'faca': 'lamina', 'espada': 'lamina', 'sabre': 'lamina', 'lanca': 'lanca', 'porrete': 'clava', 'maca': 'clava', 'arco': 'arco', 'picareta': 'clava'}
QUADROS_CLASSE = {
    'lamina': ['golpe1', 'golpe2', 'golpe3', 'golpe4', 'corteb1', 'corteb2', 'corteb3', 'forte1', 'forte2', 'forte3', 'bloqueio'],
    'lanca': ['estoca1', 'estoca2', 'estoca3', 'bloqueio'],
    'clava': ['pancada1', 'pancada2', 'pancada3', 'bloqueio'],
    'arco': ['arco1', 'arco2'],
}

# ---------- cores base (sRGB) ----------
COR = {
    'pele': '#c98e64', 'boca': '#8a4c3c', 'olho': '#1a120c', 'olho_branco': '#e4dccb', 'iris': '#4f6a3a',
    'cabelo': '#5e3c22', 'cabelo_escuro': '#43291a',
    'camisa': '#7c7e7e',
    'camo1': '#4e5636', 'camo2': '#68704a', 'camo3': '#363d26', 'camo4': '#5e5236',
    'bota': '#4e3420', 'sola': '#2a1f17', 'cadarco': '#b4a684',
    'couro': '#6a4428', 'metal': '#a4a49c', 'trapo': '#8a7656', 'trapo_corda': '#5a4630',
    'mochila': '#6a5838', 'lona': '#4a3c26', 'rolo': '#8a5e3e', 'cantil': '#5e6a52', 'tampa': '#2a2a28',
    'arma_metal': '#b8b8b0', 'arma_escuro': '#3a3430', 'arma_madeira': '#8e6c46', 'arma_couro': '#6e4628', 'arma_corda': '#dcd0b4',
    'arma_chapeu': '#8a6a44', 'arma_fita': '#4a3020', 'arma_pano': '#cbb68c', 'arma_pano_escuro': '#9c8460',
    'arma_ferrugem': '#8e5a34',
    'arma_turbante': '#d8ccae', 'arma_turbante_faixa': '#3e5a7a', 'arma_capuz': '#5c405e', 'arma_capuz_escuro': '#46304a',
    'arma_lente': '#5a8a9a',
}
METAL = {'metal', 'arma_metal', 'arma_ferrugem'}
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
    hold = nt.nodes.new('ShaderNodeHoldout')   # para a camada das armas: o corpo vira um buraco que esconde a arma
    m['n'] = {'luz': bsdf.name, 'cor': emi.name, 'prof': prof.name, 'hold': hold.name}
    nt.links.new(bsdf.outputs[0], out.inputs['Surface'])
    MATS[nome] = m
    return m


def modo(qual, so_armas=False):
    for nome, m in MATS.items():
        nt = m.node_tree
        out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
        q = 'hold' if so_armas and not nome.startswith('arma_') else qual
        nt.links.new(nt.nodes[m['n'][q]].outputs[0], out.inputs['Surface'])


# ---------- peças ----------
def vazio(nome, loc, pai=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(o)
    o.parent = pai
    o.location = loc
    o.rotation_euler = rot
    return o


GRUPO = [None]   # a camada de roupa da peça que está sendo feita (None: o corpo)


def _fim(o, nome, mat, pai, loc, rot, liso=True):
    o.name = nome
    o['g'] = GRUPO[0] or ''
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


# ---------- roupas de cada tipo (uma camada para cada; a cor vem da roupa vestida, pelo material 'camisa') ----------
ROUPAS_NOVAS = ['colete', 'jaqueta', 'placas', 'tunica', 'sobretudo', 'grevas']


def roupas_tronco(tr, pelve):
    r = math.radians
    GRUPO[0] = 'colete'   # sem manga, aberto na frente, dois bolsos (colete de couro e brigantina)
    caixa('colete', (31, 19.2, 36), (0, 0, 27.5), 'camisa', tr, 7, dobra=0.6)
    caixa('colete_abertura', (2.6, 1.2, 33), (0, -9.7, 27), 'olho', tr, 0.4)
    for s in (-1, 1):
        caixa('colete_bolso_%d' % s, (8, 1.4, 7), (8 * s, -9.9, 17), 'camisa', tr, 1.0)
        caixa('colete_botao_%d' % s, (1.4, 1.0, 1.4), (2.6 * s, -10.2, 34 - 8 * (s > 0)), 'metal', tr, 0.3)
    GRUPO[0] = 'jaqueta'   # manga comprida, gola alta, zíper e bolsos no peito
    caixa('jaqueta', (31.5, 19.5, 41), (0, 0, 26), 'camisa', tr, 7, dobra=0.8)
    caixa('jaqueta_barra', (32, 20, 4), (0, 0, 7.5), 'camisa', tr, 1.8)
    caixa('jaqueta_gola', (21, 16, 6.5), (0, 1, 46.5), 'camisa', tr, 2.5, rot=(r(-8), 0, 0))
    caixa('jaqueta_ziper', (1.2, 1.2, 36), (0, -10.0, 26), 'metal', tr, 0.3)
    for s in (-1, 1):
        caixa('jaqueta_bolso_%d' % s, (8, 1.3, 6.5), (7.5 * s, -10.0, 34), 'camisa', tr, 1.0)
    GRUPO[0] = 'placas'   # peitoral de chapas: placa do peito, três lâminas na barriga, tiras e rebites
    caixa('placa_peito', (31.5, 20.5, 19), (0, -0.4, 36), 'camisa', tr, 6)
    for k in range(3):
        caixa('placa_lamina_%d' % k, (29.5 - k * 1.2, 19.4 - k * 0.4, 5.2), (0, -0.2, 23.5 - k * 5), 'camisa', tr, 2)
    for s in (-1, 1):
        caixa('placa_tira_%d' % s, (2.6, 21, 3), (13 * s, 0, 30), 'couro', tr, 0.6)
        for z in (42, 31):
            bola('placa_rebite_%d_%d' % (s, z), 1.1, (10.5 * s, -10.8, z), 'metal', tr)
    GRUPO[0] = 'tunica'   # comprida até o meio da coxa, gola redonda, cinto de pano
    caixa('tunica', (31, 19.2, 41), (0, 0, 26), 'camisa', tr, 7, dobra=0.9)
    anel('tunica_gola', 6.0, 1.4, (0, -0.8, 46.2), 'camisa', tr, rot=(r(-12), 0, 0))
    caixa('tunica_quadril', (29, 19.6, 10), (0, 0, -2), 'camisa', pelve, 5, dobra=0.7)
    t = tubo('tunica_cinto', 14.6, 14.6, 3.4, (0, 0, 8.6), 'couro', pelve, lados=28)
    t.scale = (1, 0.7, 1)
    GRUPO[0] = 'sobretudo'   # casaco comprido até o joelho, lapela, botões, gola de pé e manga comprida
    caixa('sobretudo', (32.5, 20.5, 42), (0, 0, 26), 'camisa', tr, 7, dobra=0.8)
    caixa('sobretudo_gola', (23, 18, 8), (0, 1, 47.5), 'camisa', tr, 3, rot=(r(-6), 0, 0))
    for s in (-1, 1):
        caixa('lapela_%d' % s, (6, 1.6, 16), (4.6 * s, -10.6, 37), 'camisa', tr, 1.0, rot=(0, r(-14 * s), 0))
    for k in range(3):
        bola('sobretudo_botao_%d' % k, 1.2, (2.8, -10.8, 28 - k * 7), 'metal', tr)
    caixa('sobretudo_quadril', (32, 21.5, 13), (0, 0.5, -3), 'camisa', pelve, 5, dobra=0.7)
    caixa('sobretudo_costas', (30, 5, 38), (0, 10.5, -19), 'camisa', pelve, 2.5, dobra=0.8)


def roupas_braco(lado, s, omb, cot):
    GRUPO[0] = 'jaqueta'
    bola('jaq_ombro_' + lado, 7.2, (0, 0, -1), 'camisa', omb)
    tubo('jaq_manga_' + lado, 7.1, 6.3, 27, (0, 0, 0), 'camisa', omb, dobra=0.5)
    tubo('jaq_antebraco_' + lado, 6.2, 5.3, 18, (0, 0, 0), 'camisa', cot, dobra=0.4)
    anel('jaq_punho_' + lado, 5.4, 1.1, (0, 0, -18), 'camisa', cot)
    GRUPO[0] = 'sobretudo'
    bola('sob_ombro_' + lado, 7.6, (0, 0, -1), 'camisa', omb)
    tubo('sob_manga_' + lado, 7.6, 6.8, 27, (0, 0, 0), 'camisa', omb, dobra=0.5)
    tubo('sob_antebraco_' + lado, 6.8, 6.0, 18, (0, 0, 0), 'camisa', cot, dobra=0.4)
    anel('sob_punho_' + lado, 6.0, 1.3, (0, 0, -18), 'camisa', cot)
    GRUPO[0] = 'tunica'
    bola('tun_ombro_' + lado, 7.0, (0, 0, -1), 'camisa', omb)
    tubo('tun_manga_' + lado, 7.2, 7.0, 27, (0, 0, 0), 'camisa', omb, dobra=0.6)
    tubo('tun_antebraco_' + lado, 6.6, 6.4, 8, (0, 0, 0), 'camisa', cot, dobra=0.5)
    GRUPO[0] = 'placas'   # ombreira de duas lâminas
    bola('ombreira_' + lado, 8.6, (0.6 * s, 0, -0.5), 'camisa', omb, esc=(1.1, 1.1, 0.7))
    bola('ombreira2_' + lado, 7.6, (0.8 * s, 0, -6.5), 'camisa', omb, esc=(1.05, 1.05, 0.5))


def roupas_perna(lado, s, coxa, joe):
    GRUPO[0] = 'tunica'   # a saia da túnica abre em duas abas, uma em cada coxa
    caixa('tun_aba_' + lado, (15.5, 18.5, 18), (1.2 * s, 0, -8), 'camisa', coxa, 4, dobra=0.7)
    GRUPO[0] = 'sobretudo'   # as abas do casaco vão até o joelho
    caixa('sob_aba_' + lado, (17, 21, 38), (1.4 * s, 0.5, -16), 'camisa', coxa, 4, dobra=0.8)
    GRUPO[0] = 'grevas'   # caneleira de ferro com joelheira e duas tiras
    bola('joelheira_' + lado, 7.4, (0, -1.6, 0), 'metal', joe, esc=(1, 0.9, 0.85))
    tubo('caneleira_' + lado, 7.2, 6.4, 19, (0, -0.4, -3.5), 'metal', joe, lados=14)
    for k, z in enumerate((-8, -18)):
        anel('caneleira_tira_%s%d' % (lado, k), 7.0, 0.9, (0, -0.4, z), 'couro', joe)


# ---------- o personagem (olha para -Y; 1 unidade = 1 pixel) ----------
COXA, CANELA = 36.0, 33.0
TORNOZELO = 9.0
QUADRIL = TORNOZELO + COXA + CANELA      # 78


def montar():
    J = {}
    raiz = J['raiz'] = vazio('andarilho', (0, 0, 0))
    pelve = J['pelve'] = vazio('pelve', (0, 0, QUADRIL), raiz)
    # corpo sem roupa (fica por baixo de tudo): quadril, peito, pernas e pés descalços
    caixa('quadril_nu', (22, 13, 13), (0, 0, 2), 'pele', pelve, 5)
    # trapo de pano amarrado na cintura (o prisioneiro)
    GRUPO[0] = 'trapo'
    caixa('trapo', (24, 14.6, 13), (0, 0, 2.5), 'trapo', pelve, 5, dobra=0.8)
    c = tubo('trapo_corda', 12.6, 12.6, 1.6, (0, 0, 8.4), 'trapo_corda', pelve, lados=24)
    c.scale = (1, 0.62, 1)
    caixa('trapo_no', (3, 1.6, 3), (3, -8.6, 7.6), 'trapo_corda', pelve, 0.6)
    caixa('trapo_ponta', (2, 1.2, 6), (4.2, -8.8, 3.4), 'trapo_corda', pelve, 0.4, rot=(0, math.radians(-12), 0))
    # quadril e cinto
    GRUPO[0] = 'calca'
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
        GRUPO[0] = None
        tubo('coxa_nu_' + lado, 7.0, 5.6, COXA + 1, (0, 0, 1), 'pele', coxa)
        GRUPO[0] = 'trapo'   # o pano desce até o meio da coxa, rasgado
        tubo('trapo_coxa_' + lado, 7.9, 7.4, 15, (0, 0, 1), 'trapo', coxa, lados=12, dobra=0.9)
        GRUPO[0] = 'calca'
        tubo('calca_coxa_' + lado, 7.8, 6.4, COXA + 2, (0, 0, 1), 'camo', coxa, dobra=0.7)
        # bolso lateral com tampa e botão
        caixa('bolso_' + lado, (2.4, 11, 12), (7.2 * s, 0, -17), 'camo', coxa, 1.0, dobra=0.3)
        caixa('bolso_tampa_' + lado, (2.8, 11.6, 3.4), (7.6 * s, 0, -11.6), 'camo', coxa, 0.8)
        caixa('bolso_botao_' + lado, (1.0, 1.6, 1.6), (9.1 * s, 0, -12.2), 'metal', coxa, 0.3)
        joe = J['joelho_' + lado] = vazio('joelho_' + lado, (0, 0, -COXA), coxa)
        roupas_perna(lado, s, coxa, joe)
        GRUPO[0] = None
        bola('joelho_nu_' + lado, 5.5, (0, -0.6, 0), 'pele', joe)
        tubo('canela_nu_' + lado, 5.3, 3.7, CANELA, (0, 0, 0), 'pele', joe)
        GRUPO[0] = 'calca'
        bola('joelho_' + lado, 6.6, (0, -0.4, 0), 'camo', joe)
        tubo('calca_canela_' + lado, 6.3, 5.6, CANELA - 8, (0, 0, 0), 'camo', joe, dobra=0.6)
        # cano da bota com cadarço
        GRUPO[0] = 'botas'
        tubo('cano_' + lado, 6.0, 5.6, 13, (0, 0, -CANELA + 13), 'bota', joe)
        anel('borda_cano_' + lado, 5.9, 1.0, (0, 0, -CANELA + 13), 'bota', joe)
        for i in range(4):
            caixa('cadarco_%s%d' % (lado, i), (5.2, 0.8, 0.9), (0, -5.7, -CANELA + 11 - i * 3), 'cadarco', joe, 0.3,
                  rot=(0, math.radians(18 if i % 2 else -18), 0))
        tor = J['tornozelo_' + lado] = vazio('tornozelo_' + lado, (0, 0, -CANELA), joe)
        GRUPO[0] = None   # pé descalço, com calcanhar, peito do pé e cinco dedos
        caixa('pe_nu_' + lado, (8.6, 15, 5.6), (0, -3.6, -6.2), 'pele', tor, 2.4)
        bola('calcanhar_' + lado, 3.6, (0, 2.4, -6.4), 'pele', tor, esc=(1.1, 1, 0.8))
        for i, (dx, r0) in enumerate(((-2.9, 1.5), (-0.9, 1.25), (0.9, 1.15), (2.5, 1.05), (3.9, 0.95))):
            bola('dedo_pe_%s%d' % (lado, i), r0, (dx * -s, -11.6 + abs(i - 1) * 0.6, -7.8), 'pele', tor, esc=(1, 1.25, 0.9))
        GRUPO[0] = 'botas'
        caixa('pe_' + lado, (11.5, 19, 9), (0, -4.5, -4.2), 'bota', tor, 3.2)
        bola('bico_' + lado, 5.8, (0, -12.5, -4.8), 'bota', tor, esc=(1, 1.1, 0.75))
        caixa('lingua_' + lado, (5, 6, 2), (0, -8.5, -0.6), 'bota', tor, 0.8, rot=(math.radians(-20), 0, 0))
        for i in range(2):
            caixa('cadarco_pe_%s%d' % (lado, i), (5.4, 0.8, 0.9), (0, -7.5 - i * 3.2, -0.6 + i * 1.0), 'cadarco', tor, 0.3,
                  rot=(math.radians(-20), 0, math.radians(15 if i % 2 else -15)))
        caixa('sola_' + lado, (12.6, 25, 2.8), (0, -6.2, -8.6), 'sola', tor, 1.0)
    # tronco
    GRUPO[0] = None
    tr = J['tronco'] = vazio('tronco', (0, 0, 8), pelve)
    caixa('torso_nu', (26, 15, 39), (0, 0, 25.5), 'pele', tr, 7)
    for s in (-1, 1):   # peito e a linha da barriga, de leve
        bola('peito_nu_%d' % s, 6.2, (5.6 * s, -5.6, 36), 'pele', tr, esc=(1.25, 0.55, 0.9))
    GRUPO[0] = 'camisa'
    caixa('camisa', (30, 18, 40), (0, 0, 26), 'camisa', tr, 7, dobra=0.8)
    caixa('barra', (31, 19, 4), (0, 0, 7.5), 'camisa', tr, 1.8)
    anel('gola', 5.8, 1.5, (0, -0.8, 46.2), 'camisa', tr, rot=(math.radians(-12), 0, 0))
    roupas_tronco(tr, pelve)
    GRUPO[0] = None
    tubo('pescoco', 5.0, 5.4, 10, (0, 0.5, 54), 'pele', tr)
    GRUPO[0] = 'mochila'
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
        GRUPO[0] = None
        bola('ombro_nu_' + lado, 5.3, (-0.8 * s, 0, -1.5), 'pele', omb)
        tubo('braco_cima_' + lado, 5.0, 4.7, 11, (0, 0, -1), 'pele', omb)
        GRUPO[0] = 'camisa'
        bola('ombro_' + lado, 7.0, (0, 0, -1), 'camisa', omb)
        tubo('manga_' + lado, 7.0, 6.6, 13, (0, 0, 0), 'camisa', omb, dobra=0.5)
        anel('barra_manga_' + lado, 6.2, 0.9, (0, 0, -12.6), 'camisa', omb)
        GRUPO[0] = None
        tubo('braco_' + lado, 4.7, 4.3, 16, (0, 0, -10), 'pele', omb)
        cot = J['cotovelo_' + lado] = vazio('cotovelo_' + lado, (0, 0, -26), omb)
        roupas_braco(lado, s, omb, cot)
        GRUPO[0] = None
        bola('cotovelo_' + lado, 4.3, (0, 0, 0), 'pele', cot)
        tubo('antebraco_' + lado, 4.3, 3.3, 21, (0, 0, 0), 'pele', cot)
        pun = J['punho_' + lado] = vazio('punho_' + lado, (0, 0, -21), cot)
        caixa('palma_' + lado, (3.6, 6.6, 7.5), (0, -0.4, -3.6), 'pele', pun, 1.4)
        bola('polegar_' + lado, 1.5, (-1.4 * s, -3.6, -3.2), 'pele', pun, esc=(1, 1, 2.0), rot=(math.radians(20), 0, 0))
        for i in range(4):
            bola('dedo_%s%d' % (lado, i), 1.25, (0.2 * s, -2.4 + i * 1.65, -8.6), 'pele', pun, esc=(1, 0.9, 2.2))
    montar_armas(J)
    # cabeça
    cab = J['cabeca'] = vazio('cabeca', (0, 0, 69), tr)
    if 'escamas' in COR:   # a raça escamada: cabeça de lagarto, crista e cauda
        escamado(J, cab, pelve)
        return J
    if 'chapa' in COR:   # os Cascos: autômatos de Sefar, cabeça de metal com viseira acesa
        casco(J, cab, tr, pelve)
        return J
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


def escamado(J, cab, pelve):
    """Os Escamados: gente-lagarto do sal. Crânio comprido, focinho, olhos amarelos dos lados,
    crista de espinhos da testa até a nuca e uma cauda grossa saindo de baixo da mochila."""
    r = math.radians
    bola('cranio', 12, (0, 1.5, 1), 'pele', cab, esc=(0.95, 1.15, 0.95), seg=28)
    bola('focinho', 8, (0, -11.5, -3.5), 'pele', cab, esc=(0.85, 1.45, 0.72))
    bola('queixo', 7, (0, -7, -8.4), 'escamas', cab, esc=(0.9, 1.25, 0.5))
    caixa('boca', (11, 1.2, 0.8), (0, -13.5, -6.4), 'boca', cab, 0.3)
    for s in (-1, 1):
        bola('narina_%d' % s, 0.8, (1.8 * s, -22.6, -2.4), 'olho', cab)
        # olho amarelo grande, na lateral da cabeça, com a pupila em fenda
        bola('olho_%d' % s, 3.2, (6.6 * s, -6.5, 2.4), 'olho_reptil', cab, esc=(0.7, 1.0, 0.9))
        caixa('pupila_%d' % s, (0.9, 0.9, 4.2), (8.7 * s, -7.0, 2.4), 'olho', cab, 0.2)
        bola('sobrolho_%d' % s, 3.4, (5.6 * s, -5.5, 5.6), 'escamas', cab, esc=(1.2, 1.4, 0.5))
        # babado na lateral do pescoço (no lugar da orelha)
        caixa('babado_%d' % s, (1.2, 9, 10), (11 * s, 3, -4), 'crista', cab, 1.2, rot=(r(-10), 0, r(-22 * s)))
    # crista: espinhos do alto da testa descendo pela nuca
    for k in range(7):
        a = r(-30 + k * 26)
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=2.4 - k * 0.12, radius2=0.2, depth=7 - abs(k - 2) * 0.6)
        o = bpy.context.active_object
        pos = Vector((0, math.sin(a) * 13, math.cos(a) * 13 + 1))
        _fim(o, 'crista_%d' % k, 'crista', cab, tuple(pos * 1.02), (a, 0, 0), liso=False)
    # cauda: sai do quadril por trás e desce até quase o chão, afinando e curvando
    junta = vazio('cauda0', (0, 9, -2), pelve, (r(-140), 0, 0))
    for k, (comp, raio, curva) in enumerate(((16, 6.2, 12), (15, 4.8, 12), (14, 3.4, 12), (12, 2.0, 10))):
        tubo('cauda_%d' % k, raio, raio * 0.8, comp + 1.5, (0, 0, 0), 'pele', junta, rot=(r(180), 0, 0), lados=12)
        for m in range(2):
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.2, radius2=0.1, depth=3.4)
            _fim(bpy.context.active_object, 'cauda_esp_%d%d' % (k, m), 'crista', junta, (0, raio * 0.85, comp * (0.3 + m * 0.4)), (r(-90), 0, 0), liso=False)
        junta = vazio('cauda_j%d' % k, (0, 0, comp), junta, (r(curva), 0, 0))


def casco(J, cab, tr, pelve):
    """Os Cascos: autômatos que o Reino de Sefar fez para tripular as naves. Cabeça de chapa com uma viseira
    acesa, grade na boca, parafusos dos lados, e o corpo com placas no peito, nos ombros e rebites."""
    r = math.radians
    GRUPO[0] = None
    caixa('cranio', (22, 23, 22), (0, 1, 1.5), 'pele', cab, 6)
    caixa('testa', (23, 6, 7), (0, -9.5, 7), 'chapa', cab, 2)
    caixa('rosto', (19, 3, 15), (0, -11.2, -3), 'chapa', cab, 2)
    caixa('viseira', (15, 1.6, 3.4), (0, -12.9, 1.8), 'olho_casco', cab, 0.5)
    caixa('grade', (10, 1.4, 5), (0, -12.7, -6.8), 'olho', cab, 0.5)
    for i in range(3):
        caixa('grade_%d' % i, (10.4, 1.6, 0.8), (0, -13.1, -8.6 + i * 1.8), 'chapa', cab, 0.2)
    for s in (-1, 1):
        tubo('parafuso_%d' % s, 3.6, 3.6, 3, (12.2 * s, 0, -1), 'chapa', cab, rot=(0, r(90), 0), lados=8)
        bola('parafuso_cabeca_%d' % s, 1.6, (13.9 * s, 0, -1), 'olho', cab)
        bola('rebite_testa_%d' % s, 1.1, (7.5 * s, -12.6, 7.2), 'chapa', cab)
    tubo('antena', 0.8, 0.6, 9, (5, 3, 12), 'chapa', cab, rot=(r(-12), r(10), 0), lados=6)
    bola('antena_ponta', 1.4, (5.8, 2, 21), 'olho_casco', cab)
    # corpo: placas presas por cima da pele de metal (ficam no corpo sem roupa; a roupa cobre)
    caixa('peitoral', (22, 3, 16), (0, -7.4, 34), 'chapa', tr, 2.5)
    caixa('ventre', (16, 3, 12), (0, -7.0, 18), 'chapa', tr, 2.5)
    for k in range(3):
        caixa('costela_%d' % k, (18, 2, 1.4), (0, -8.2, 27.5 - k * 3.5), 'olho', tr, 0.3)
    for s in (-1, 1):
        bola('rebite_peito_%d' % s, 1.2, (9 * s, -9.2, 40), 'pele', tr)
        bola('ombreira_%d' % s, 7.6, (16.5 * s, 0, 41), 'chapa', tr, esc=(1, 1, 0.75))
        caixa('placa_coxa_%d' % s, (6, 3.4, 14), (0, -5.3, -14), 'chapa', J['coxa_' + ('esq' if s < 0 else 'dir')], 1.2)
    tubo('pescoco_anel', 6.2, 6.2, 2, (0, 0.5, 57), 'chapa', tr, lados=12)
    tubo('pescoco_anel2', 5.8, 5.8, 2, (0, 0.5, 53), 'chapa', tr, lados=12)


def montar_armas(J):
    """Cada arma fica num vazio preso à mão (o eixo -Y é para onde a lâmina aponta). Começam escondidas (escala zero)."""
    r = math.radians
    AR = J['armas'] = {}

    # inclinação da empunhadura: a lâmina segue o antebraço em vez de sair em ângulo reto do punho
    ANG = {'faca': 50, 'espada': 62, 'sabre': 62, 'lanca': 84, 'porrete': 48, 'maca': 48, 'picareta': 48}

    def nova(nome, mao='dir'):
        a = vazio('arma_' + nome, (0, -1, -6.5), J['punho_' + mao], (r(ANG.get(nome, 0)), 0, 0))
        a.scale = (0, 0, 0)
        AR[nome] = a
        return a
    a = nova('faca')
    caixa('faca_cabo', (2.6, 6, 2.6), (0, 1.5, 0), 'arma_escuro', a, 0.6)
    caixa('faca_guarda', (4.2, 1.0, 3.4), (0, -1.8, 0), 'arma_metal', a, 0.3)
    caixa('faca_lamina', (1.0, 15, 3.0), (0, -9.5, 0.3), 'arma_metal', a, 0.4)
    a = nova('espada')
    caixa('esp_cabo', (2.8, 9, 2.8), (0, 3, 0), 'arma_couro', a, 0.6)
    bola('esp_pomo', 2.4, (0, 8, 0), 'arma_metal', a)
    caixa('esp_guarda', (13, 1.8, 2.8), (0, -2, 0), 'arma_metal', a, 0.5)
    caixa('esp_lamina', (1.2, 44, 3.8), (0, -25, 0), 'arma_metal', a, 0.4)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=2.7, radius2=0, depth=5)
    fs_ponta = bpy.context.active_object
    _fim(fs_ponta, 'esp_ponta', 'arma_metal', a, (0, -49.5, 0), (r(90), 0, 0), liso=False)
    fs_ponta.scale = (0.45, 1, 1)
    a = nova('sabre')
    caixa('sab_cabo', (2.8, 9, 2.8), (0, 3, 0), 'arma_escuro', a, 0.6)
    caixa('sab_guarda', (9, 1.6, 2.6), (0, -2, 0), 'arma_metal', a, 0.5)
    seg = vazio('sab_s0', (0, -3, 0), a)
    for k in range(4):   # lâmina curva, em quatro pedaços que vão entortando
        caixa('sab_lamina%d' % k, (1.2, 11, 4.4 - k * 0.6), (0, -5.5, 0), 'arma_metal', seg, 0.3)
        seg = vazio('sab_s%d' % (k + 1), (0, -10.6, 0), seg, (r(9), 0, 0))
    a = nova('lanca')
    tubo('lanca_haste', 1.7, 1.7, 124, (0, 40, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=8)
    anel('lanca_amarra', 2.2, 0.7, (0, -82, 0), 'arma_corda', a, rot=(r(90), 0, 0))
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=3.6, radius2=0, depth=18)
    ponta = bpy.context.active_object
    _fim(ponta, 'lanca_ponta', 'arma_metal', a, (0, -93, 0), (r(90), 0, 0), liso=False)
    ponta.scale = (1, 0.4, 1)
    a = nova('porrete')
    tubo('porrete_corpo', 2.2, 5.8, 42, (0, 7, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=10)
    for k in range(5):
        an = k * 1.26
        caixa('porrete_cravo%d' % k, (2, 2, 2), (math.cos(an) * 5.2, -26 - k * 2.4, math.sin(an) * 5.2), 'arma_metal', a, 0.3)
    a = nova('maca')
    tubo('maca_cabo', 1.9, 2.2, 34, (0, 7, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=8)
    bola('maca_cabeca', 7, (0, -30, 0), 'arma_escuro', a, seg=14)
    for k in range(8):
        an = k / 8 * 2 * math.pi
        d = (math.cos(an), 0, math.sin(an)) if k % 2 else (math.cos(an) * 0.6, 0.8 if k % 4 == 1 else -0.8, math.sin(an) * 0.6)
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=1.8, radius2=0, depth=7)
        c = bpy.context.active_object
        rot = Vector(d).normalized().to_track_quat('Z', 'Y').to_euler()
        _fim(c, 'maca_espinho%d' % k, 'arma_metal', a, tuple(Vector((0, -30, 0)) + Vector(d).normalized() * 8), rot, liso=False)
    # picareta: cabo de madeira e cabeça de ferro com duas pontas, presa com tira de couro
    a = nova('picareta')
    tubo('pic_cabo', 1.9, 2.2, 40, (0, 7, 0), 'arma_madeira', a, rot=(r(-90), 0, 0), lados=8)
    caixa('pic_amarra', (5, 4, 5), (0, -30, 0), 'arma_couro', a, 0.6)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=2.8, radius2=0.3, depth=17)
        o = bpy.context.active_object
        _fim(o, 'pic_ponta%d' % sx, 'arma_metal' if sx > 0 else 'arma_escuro', a, (0, -31.5, sx * 8.5), (r(0 if sx > 0 else 180), 0, 0), liso=False)
        o.scale = (1, 0.7, 1)
    # arco na mão esquerda: corpo, corda solta e corda puxada com a flecha
    a = nova('arco', 'esq')
    for s in (-1, 1):
        junta = vazio('arco_braco%d' % s, (0, 0, 0), a, (r(-90 * s + 0), 0, 0))
        for k, (comp, curva) in enumerate(((14, 14), (13, 16), (12, 18))):
            tubo('arco_seg%d_%d' % (s, k), 1.5 - k * 0.25, 1.3 - k * 0.25, comp + 1, (0, 0, 0), 'arma_madeira', junta, rot=(r(180), 0, 0), lados=6)
            junta = vazio('arco_j%d_%d' % (s, k), (0, 0, comp), junta, (r(curva * s), 0, 0))
        AR.setdefault('_pontas', []).append(junta)
    caixa('arco_empunhadura', (3, 7, 3), (0, 0, 0), 'arma_couro', a, 0.6)
    solta = vazio('arco_solta', (0, 0, 0), a)
    puxada = vazio('arco_puxada', (0, 0, 0), a)
    AR['_solta'], AR['_puxada'] = solta, puxada
    return AR


EXTRAS_CABECA = ['chapeu', 'lenco', 'capacete', 'turbante', 'capuz']   # escondem o cabelo
EXTRAS_COSTAS = ['espada', 'sabre', 'lanca', 'porrete', 'maca', 'arco', 'picareta']
EXTRAS = EXTRAS_CABECA + ['costas_' + a for a in EXTRAS_COSTAS] + ['oculos', 'capa']


def montar_extras(J):
    """Peças que o jogo desenha por cima do corpo em qualquer quadro: o que vai na cabeça e a arma guardada nas costas.
    Começam escondidas (escala zero). Renderizadas uma vez por direção; o jogo as move junto com a cabeça e o tronco."""
    r = math.radians
    EX = J['extras'] = {}
    cab, tr = J['cabeca'], J['tronco']
    # chapéu de aba (estreita o bastante para o rosto aparecer de cima)
    a = EX['chapeu'] = vazio('ex_chapeu', (0, 0.6, 8), cab)
    tubo('chapeu_copa', 15.0, 14.2, 10, (0, 0, 9), 'arma_chapeu', a, lados=24, dobra=0.3)
    bola('chapeu_topo', 15.0, (0, 0, 9), 'arma_chapeu', a, esc=(1, 1, 0.28), seg=22)
    anel('chapeu_fita', 15.0, 1.3, (0, 0, 1.4), 'arma_fita', a)
    ab = tubo('chapeu_aba', 21, 21, 1.4, (0, 0, 0.4), 'arma_chapeu', a, lados=32)
    ab.scale = (1, 1.04, 1)
    # lenço enrolado na cabeça (só a parte de cima), com a ponta caindo atrás
    a = EX['lenco'] = vazio('ex_lenco', (0, 0.5, 0.6), cab)
    cupula('lenco_volta', 16.8, (0, 0, 0), 'arma_pano', a, 6.5, -9.0, esc=(1.0, 1.02, 0.98))
    anel('lenco_dobra', 15.6, 1.7, (0, -1.5, 5.2), 'arma_pano_escuro', a, rot=(r(-24), 0, 0), esc=(1, 1.04, 1))
    caixa('lenco_ponta', (8, 3, 13), (0, 15.5, -10), 'arma_pano', a, 1.4, rot=(r(-12), 0, 0), dobra=0.5)
    bola('lenco_no', 3.0, (0, 16.2, -3.5), 'arma_pano_escuro', a, esc=(1.3, 0.8, 1.0))
    # capacete de sucata: casco de metal com borda, crista e rebites
    a = EX['capacete'] = vazio('ex_capacete', (0, 0.4, 0.5), cab)
    cupula('capacete_casco', 17.4, (0, 0, 0), 'arma_ferrugem', a, 5.8, 5.8, esc=(1.0, 1.04, 1.0))
    raio_borda = math.sqrt(17.4 ** 2 - 5.8 ** 2)
    anel('capacete_borda', raio_borda + 0.6, 1.5, (0, 0, 5.8), 'arma_metal', a, esc=(1, 1.04, 1))
    caixa('capacete_crista', (2.4, 28, 3), (0, 0, 17.6), 'arma_metal', a, 0.8)
    for k in range(6):
        an = r(k * 60 + 30)
        bola('capacete_rebite%d' % k, 1.1, (math.sin(an) * (raio_borda - 0.5), math.cos(an) * (raio_borda - 0.5) * 1.04, 8.2), 'arma_escuro', a)
    # turbante: voltas de pano em camadas, faixa azul e a ponta caindo atrás
    a = EX['turbante'] = vazio('ex_turbante', (0, 0.6, 1.0), cab)
    cupula('turb_base', 17.2, (0, 0, 0), 'arma_turbante', a, 5.0, -7.0, esc=(1.0, 1.04, 1.02))
    for k, (z, rx) in enumerate(((5.6, -18), (9.0, 14), (12.4, -10))):
        anel('turb_volta%d' % k, 15.6 - k * 1.8, 2.3, (0, 0, z), 'arma_turbante' if k != 1 else 'arma_turbante_faixa', a, rot=(r(rx * 0.5), r(rx * 0.3), 0), esc=(1, 1.04, 1))
    bola('turb_topo', 9.5, (0, 1, 15.5), 'arma_turbante', a, esc=(1, 1.05, 0.6))
    caixa('turb_ponta', (7, 3, 15), (4, 15.5, -9), 'arma_turbante_faixa', a, 1.4, rot=(r(-10), 0, r(8)), dobra=0.5)
    # capuz de peregrino: casco de pano aberto na frente, com a borda dobrada e caindo nos ombros
    a = EX['capuz'] = vazio('ex_capuz', (0, 1.4, -0.4), cab)
    cupula('capuz_casco', 18.6, (0, 0, 0), 'arma_capuz', a, -1.0, -16.0, esc=(1.0, 1.1, 1.06))
    anel('capuz_borda', 15.2, 1.8, (0, -7.5, 1.5), 'arma_capuz_escuro', a, rot=(r(-62), 0, 0), esc=(1, 1.2, 1))
    caixa('capuz_ombros', (34, 22, 6), (0, 6, -17), 'arma_capuz', a, 3, dobra=0.6)
    bola('capuz_ponta', 5, (0, 17, 6), 'arma_capuz', a, esc=(0.8, 1.4, 0.8))
    # óculos de areia na testa: tira de couro em volta da cabeça e duas lentes redondas
    a = EX['oculos'] = vazio('ex_oculos', (0, 0, 4.5), cab)
    anel('oc_tira', 15.4, 1.2, (0, 0, 2), 'arma_couro', a, rot=(r(-10), 0, 0), esc=(1, 1.06, 1))
    for sx in (-1, 1):
        o = tubo('oc_aro%d' % sx, 4.4, 4.4, 3.4, (sx * 5.6, -14.6, 5.4), 'arma_metal', a, rot=(r(78), 0, 0), lados=14)
        tubo('oc_lente%d' % sx, 3.4, 3.4, 0.8, (sx * 5.6, -18.2, 6.0), 'arma_lente', a, rot=(r(78), 0, 0), lados=14)
    caixa('oc_ponte', (3, 1.6, 1.6), (0, -15.8, 5.6), 'arma_metal', a, 0.4)
    # capa do manto: presa nos ombros, por cima da mochila, caindo até as coxas
    a = EX['capa'] = vazio('ex_capa', (0, 0, 0), tr)
    me = bpy.data.meshes.new('capa_pano')   # meio cone aberto na frente: o pano abraça as costas e abre embaixo
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=28, radius1=23, radius2=16, depth=64)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -3], context='VERTS')
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new('capa_pano', me)
    bpy.context.scene.collection.objects.link(o)
    o.modifiers.new('grossura', 'SOLIDIFY').thickness = 1.6
    _fim(o, 'capa_pano', 'arma_capuz', a, (0, 12.5, 16), (r(-4), 0, 0))
    dobras(o, 0.9)
    for sx in (-1, 1):
        caixa('capa_ombro%d' % sx, (12, 22, 3), (sx * 13, 9, 49), 'arma_capuz', a, 1.4, rot=(r(-8), r(-22 * sx), 0), dobra=0.4)
    anel('capa_gola', 9.5, 1.8, (0, 3, 51), 'arma_capuz_escuro', a, rot=(r(-12), 0, 0), esc=(1.2, 1.3, 1))
    bola('capa_broche', 1.8, (-6, -7.5, 47), 'arma_metal', a)
    for a in EX.values():
        a.scale = (0, 0, 0)
    # armas nas costas: cópia de cada arma, presa na diagonal por cima da mochila
    AR = J['armas']

    def copia(o, pai):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent = pai
        for ch in o.children:
            copia(ch, c)
        return c
    # (01/01/2027, pedido do Caio: estavam altas, passando da cabeça) Lâmina: cabo no ombro e ponta para baixo. Cabeça pesada: no ombro, cabo para baixo
    lugar = {   # posição no tronco (x, y = costas, z) e giro (x, y, z) em graus; o eixo -Y da arma é a ponta
        'espada': ((14, 31, 46), (90, 28, 0)), 'sabre': ((14, 31, 46), (90, 28, 0)),
        'lanca': ((-2, 31, 18), (-90, -20, 0)), 'porrete': ((8, 31, 14), (-90, -26, 0)),
        'maca': ((8, 32, 14), (-90, -26, 0)), 'arco': ((0, 30, 28), (0, r(0), 90)),
        'picareta': ((-8, 31, 12), (-90, 24, 0)),
    }
    for nome in EXTRAS_COSTAS:
        loc, rot = lugar[nome]
        base = vazio('ex_costas_' + nome, loc, tr, tuple(r(x) for x in rot))
        c = copia(AR[nome], base)
        c.location, c.rotation_euler, c.scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)
        for ch in c.children_recursive:
            if ch.name.startswith('arco_puxada'):
                ch.scale = (0, 0, 0)
        base.scale = (0, 0, 0)
        EX['costas_' + nome] = base
    return EX


def cupula(nome, r, loc, mat, pai, corte_frente, corte_tras, esc=(1, 1, 1)):
    """Casca de esfera só acima de um plano (mais alto na frente, para o rosto ficar livre)."""
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=r)
    corte = [v for v in bm.verts if v.co.z < corte_frente + (corte_tras - corte_frente) * (v.co.y + r) / (2 * r)]
    bmesh.ops.delete(bm, geom=corte, context='VERTS')
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    bpy.context.scene.collection.objects.link(o)
    o.scale = esc
    sol = o.modifiers.new('grossura', 'SOLIDIFY')
    sol.thickness = 1.4
    return _fim(o, nome, mat, pai, loc, (0, 0, 0))


def ancoras():
    """Onde ficam a cabeça e o meio das costas na tela (em pixels, a partir dos pés), no quadro atual."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    out = {}
    for nome, obj, desloc in (('cab', 'cabeca', (0, 0, 0)), ('cos', 'tronco', (0, 28, 30)),
                              ('pe', 'tornozelo_esq', (0, -4, -8)), ('pd', 'tornozelo_dir', (0, -4, -8))):
        o = bpy.data.objects[obj]
        p = o.matrix_world @ Vector(desloc)
        v = world_to_camera_view(sc, sc.camera, p)
        out[nome] = [round(v.x * FW - OX, 2), round((1 - v.y) * FH - OY, 2)]
    return out


def cordas(J):
    """Cria as cordas do arco depois de saber onde ficaram as pontas (corda reta solta; corda puxada em V com a flecha)."""
    AR = J['armas']
    AR['arco'].scale = (1, 1, 1)
    bpy.context.view_layer.update()
    inv = AR['arco'].matrix_world.inverted()
    p1, p2 = [inv @ j.matrix_world.translation for j in AR['_pontas']]
    AR['arco'].scale = (0, 0, 0)

    def fio(nome, a, b, pai, raio=0.5, mat='arma_corda'):
        v = b - a
        bpy.ops.mesh.primitive_cylinder_add(vertices=5, radius=raio, depth=v.length)
        o = bpy.context.active_object
        _fim(o, nome, mat, pai, tuple((a + b) / 2), v.to_track_quat('Z', 'Y').to_euler(), liso=False)
    fio('corda_solta', p1, p2, AR['_solta'])
    meio = (p1 + p2) / 2 + Vector((0, 0, 24))      # puxada para perto do peito
    fio('corda_p1', p1, meio, AR['_puxada'])
    fio('corda_p2', meio, p2, AR['_puxada'])
    fio('flecha', meio + Vector((0, 0, 3)), meio + Vector((0, 0, -34)), AR['_puxada'], 0.8, 'arma_madeira')
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.8, radius2=0, depth=5)
    o = bpy.context.active_object
    _fim(o, 'flecha_ponta', 'arma_metal', AR['_puxada'], tuple(meio + Vector((0, 0, -36))), (math.pi, 0, 0), liso=False)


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
    if nome.startswith('corre'):   # corrida: passada longa, joelho alto, tronco inclinado, braços dobrados
        fase = 2 * math.pi * (int(nome[5:]) - 1) / NPASSOS
        alturas = []
        for lado, s, f in (('esq', -1, fase), ('dir', 1, fase + math.pi)):
            coxa = -40 * math.sin(f) - 6
            joelho = 14 + 80 * max(0.0, math.cos(f)) ** 1.2
            gira('coxa_' + lado, coxa, 2 * -s)
            gira('joelho_' + lado, joelho)
            gira('tornozelo_' + lado, -(coxa + joelho) * 0.7 + 10 * math.sin(f), -2 * -s)
            alturas.append(COXA * math.cos(r(coxa)) + CANELA * math.cos(r(coxa + joelho)))
            braco = 40 * math.sin(f)
            gira('ombro_' + lado, braco - 8, 8 * -s)
            gira('cotovelo_' + lado, -78)
            gira('punho_' + lado, -10)
        J['pelve'].location.z = TORNOZELO + max(alturas) + 3 * abs(math.sin(2 * fase))   # um pulinho a cada passada
        gira('pelve', 0, 0, -6 * math.sin(fase))
        gira('tronco', 14, 0, 10 * math.sin(fase))
        gira('cabeca', -10, 0, -6 * math.sin(fase))
        return
    if nome.startswith('rola'):    # encolhido como uma bola (o laço principal gira o corpo inteiro)
        pernas((-112, 140), (-104, 136), 8)
        bracos((-70, 14, -110, 0), (-64, 14, -110, 0))
        gira('tronco', 58); gira('cabeca', 34)
        return
    if nome == 'corteb1':     # corte de volta: a mão cruza o corpo e fica do lado esquerdo
        pernas((-16, 14), (14, 10), 6)
        bracos((-30, 12, -40, 0), (-88, -46, -70, 10))
        gira('tronco', 2, 0, -22); gira('cabeca', -2, 0, 12)
    elif nome == 'corteb2':   # abre o braço cortando para a direita
        pernas((-20, 18), (16, 14), 6)
        bracos((-24, 14, -30, 0), (-92, 34, -8, -10))
        gira('tronco', 8, 0, 14); gira('cabeca', -2, 0, -8)
        J['pelve'].location.z -= 2
    elif nome == 'corteb3':
        pernas((-14, 14), (12, 12), 6)
        bracos((-18, 12, -30, 0), (-62, 60, -14, -10))
        gira('tronco', 6, 0, 24); gira('cabeca', -2, 0, -12)
    elif nome == 'forte1':    # golpe forte: arma lá no alto, corpo para trás
        pernas((-22, 24), (18, 20), 8)
        bracos((-120, 20, -60, 0), (-172, 8, -60, -20))
        gira('tronco', -10, 0, 6); gira('cabeca', -12)
        J['pelve'].location.z -= 2
    elif nome == 'forte2':    # desce com tudo
        pernas((-34, 36), (24, 22), 8)
        bracos((-40, 16, -30, 0), (-74, 4, -6, 20))
        gira('tronco', 24, 0, -6); gira('cabeca', 4)
        J['pelve'].location.z -= 6
    elif nome == 'forte3':
        pernas((-30, 32), (22, 20), 8)
        bracos((-20, 16, -30, 0), (-34, 6, -10, 20))
        gira('tronco', 22, 0, -8); gira('cabeca', 6)
        J['pelve'].location.z -= 6
    elif nome == 'estoca1':   # recolhe a lança para trás
        pernas((-14, 14), (16, 12), 7)
        bracos((-52, 10, -44, 0), (22, 14, -98, 0))
        gira('tronco', -2, 0, 22); gira('cabeca', 0, 0, -18)
    elif nome == 'estoca2':   # estoca: o corpo vai junto, perna da frente dobrada
        pernas((-36, 32), (26, 10), 7)
        bracos((-20, 14, -30, 0), (-88, 2, -4, 0))
        gira('tronco', 14, 0, -16); gira('cabeca', -4, 0, 12)
        J['pelve'].location.z -= 3
    elif nome == 'estoca3':
        pernas((-24, 22), (18, 10), 7)
        bracos((-30, 12, -36, 0), (-58, 6, -34, 0))
        gira('tronco', 8, 0, -6); gira('cabeca', -2)
    elif nome == 'pancada1':  # porrete por cima do ombro direito
        pernas((-18, 18), (14, 14), 7)
        bracos((-44, 14, -50, 0), (-150, 34, -84, -10))
        gira('tronco', -6, 0, 22); gira('cabeca', -6, 0, -12)
    elif nome == 'pancada2':  # bate de cima para baixo
        pernas((-30, 34), (22, 22), 8)
        bracos((-30, 14, -30, 0), (-64, 10, -8, 20))
        gira('tronco', 22, 0, -12); gira('cabeca', 6, 0, 6)
        J['pelve'].location.z -= 5
    elif nome == 'pancada3':
        pernas((-22, 24), (18, 16), 7)
        bracos((-24, 14, -34, 0), (-34, 10, -24, 10))
        gira('tronco', 12, 0, -4); gira('cabeca', 2)
        J['pelve'].location.z -= 3
    elif nome == 'arco1':     # puxa a corda: braço esquerdo esticado, mão direita no peito, corpo de lado
        pernas((-18, 10), (16, 10), 10)
        bracos((-88, 6, -2, 0), (-82, -44, -124, 0))
        gira('tronco', 2, 0, 34); gira('cabeca', 0, 0, -30)
    elif nome == 'arco2':     # soltou: a mão direita vai para trás
        pernas((-18, 10), (16, 10), 10)
        bracos((-88, 6, -2, 0), (-50, 30, -70, 0))
        gira('tronco', 0, 0, 30); gira('cabeca', 0, 0, -26)
    elif nome == 'golpe1':    # prepara: faca lá atrás, por cima do ombro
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
            if nome in ('raiz', 'armas', 'extras'):
                continue
            o.keyframe_insert('rotation_euler', frame=i + 1)
            o.keyframe_insert('location', frame=i + 1)
            o.keyframe_insert('scale', frame=i + 1)


# ---------- câmera, luz, render ----------
def enquadra(fw, fh, ox, oy):
    """Muda o tamanho do quadro mantendo 1 unidade = 1 pixel e o chão do boneco no pixel (ox, oy)."""
    global FW, FH, OX, OY
    FW, FH, OX, OY = fw, fh, ox, oy
    sc = bpy.context.scene
    co = sc.camera
    co.data.ortho_scale = FH
    e = math.radians(ELEV)
    sobe = OY - FH / 2
    alvo = Vector((OX - FW / 2, sobe * math.sin(e), sobe * math.cos(e)))
    co.location = alvo + Vector((0, -CAM_D * math.cos(e), CAM_D * math.sin(e)))
    sc.render.resolution_x, sc.render.resolution_y = FW * SS, FH * SS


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


AMOSTRAS = [next((int(a[11:]) for a in sys.argv if a.startswith('--amostras=')), 0)]


def recorte(malhas):
    """Só o pedaço do quadro onde a peça está é calculado (o resto já sai vazio): bem mais rápido nas camadas."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    p = [world_to_camera_view(sc, sc.camera, o.matrix_world @ Vector(c)) for o in malhas for c in o.bound_box]
    m = 8
    rd = sc.render
    rd.use_border, rd.use_crop_to_border = True, False
    if not p:
        rd.border_min_x = rd.border_min_y = 0
        rd.border_max_x = rd.border_max_y = 0.02
        return
    rd.border_min_x, rd.border_max_x = max(0, min(q.x for q in p) - m / FW), min(1, max(q.x for q in p) + m / FW)
    rd.border_min_y, rd.border_max_y = max(0, min(q.y for q in p) - m / FH), min(1, max(q.y for q in p) + m / FH)


def render(caminho, qual, so_armas=False):
    sc = bpy.context.scene
    sc.render.use_persistent_data = True
    sc.render.threads_mode, sc.render.threads = 'FIXED', int(os.environ.get('LINHAS', '1'))   # um núcleo por programa: quatro ao mesmo tempo rendem o triplo de um só
    sc.render.image_settings.compression = 0
    modo(qual, so_armas)
    sc.cycles.samples = (AMOSTRAS[0] or 64) if qual == 'luz' else 1
    sc.render.filepath = caminho
    bpy.ops.render.render(write_still=True)


# ---------- pós-processo ----------
NOMES = list(COR)
BASES = np.array([hex_rgb(COR[k]) for k in NOMES], float)


# valor, saturação e puxada de matiz de cada tom, do mais escuro ao mais claro (gente.py usa uma tabela com mais tons)
TONS = ((0.52, 1.18, 0.06), (0.74, 1.10, 0.03), (1, 1, 0), (1.17, 0.88, -0.025), (1.33, 0.72, -0.045))


def rampa(rgb, nome):
    """5 tons: sombra funda, sombra, meio, luz, brilho. A sombra puxa para o azul-violeta e a luz para o amarelo."""
    if nome in SEM_TONS:
        return [rgb] * len(TONS)
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
    out = []
    for i, (kv, ks, kh) in enumerate(TONS):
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


def pixelizar(arq_luz, arq_cor, arq_prof=None):
    global FW, FH
    luz, cha = ler(arq_luz), ler(arq_cor)
    prof = ler(arq_prof) if arq_prof else None
    # só o pedaço que tem desenho é calculado (múltiplo de SS, com folga para o contorno)
    ys, xs = np.nonzero(cha[..., 3] > 127)
    if not len(xs):
        return np.zeros((FH, FW, 4), np.uint8)
    y0, y1 = max(0, ys.min() // SS - 2), min(FH, ys.max() // SS + 3)
    x0, x1 = max(0, xs.min() // SS - 2), min(FW, xs.max() // SS + 3)
    corta = lambda a: a[y0 * SS:y1 * SS, x0 * SS:x1 * SS]
    inteiro = (FW, FH)
    try:
        FW, FH = int(x1 - x0), int(y1 - y0)
        miolo = _pixeliza(corta(luz), corta(cha), corta(prof) if prof is not None else np.zeros_like(corta(cha)))
    finally:
        FW, FH = inteiro
    out = np.zeros((FH, FW, 4), np.uint8)
    out[y0:y1, x0:x1] = miolo
    if any(b[..., 3].any() for b in (out[0], out[-1], out[:, 0], out[:, -1])):
        print('AVISO: o personagem encosta na borda do quadro', arq_luz, file=sys.stderr)
    return out


def _pixeliza(luz, cha, prof):
    alfa = cha[..., 3] > 127
    rgb = cha[..., :3].astype(np.int64)
    cods, inv = np.unique((rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2], return_inverse=True)
    unicas = np.stack([cods >> 16, (cods >> 8) & 255, cods & 255], -1).astype(float)
    ident = np.abs(unicas[:, None] - BASES[None]).sum(-1).argmin(-1)[inv].reshape(alfa.shape)
    lum = lambda a: a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
    razao = lum(luz) / np.maximum(lum(cha), 1)
    tom = np.digitize(razao, LIMIARES)
    z = de_srgb(prof[..., 0]) * 300                 # profundidade em unidades (pixels)
    bloco = lambda a: a.reshape(FH, SS, FW, SS, *a.shape[2:]).swapaxes(1, 2).reshape(FH, FW, SS * SS, *a.shape[2:])
    a_b, id_b, tom_b, z_b = bloco(alfa), bloco(ident), bloco(tom), bloco(z)

    def maioria(v, vale):      # o valor que mais aparece em cada pixel final (empate: o menor)
        conta = ((v[..., None, :] == v[..., :, None]) & vale[..., None, :]).sum(-1) * vale
        return np.where(conta == conta.max(-1, keepdims=True), v, 10 ** 6).min(-1) * (conta.max(-1) > 0)
    k = maioria(id_b, a_b)
    certo = a_b & (id_b == k[..., None])
    t = maioria(tom_b, certo)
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
    return out


CAMADAS = ['trapo', 'calca', 'botas', 'camisa', 'mochila'] + ROUPAS_NOVAS


def camadas(J, posiciona, dirs, cols, tmp, saida):
    """Renderiza o corpo sem roupa ('base') e cada peça de roupa à parte. Na camada de uma peça, o corpo vira buraco
    (esconde o que fica atrás dele) e as outras peças somem. Tudo vai para um atlas só, cada quadro recortado."""
    malhas = [o for o in bpy.data.objects if o.type == 'MESH' and o.material_slots]
    orig = {o.name: o.material_slots[0].material for o in malhas}
    hold = bpy.data.materials.new('_buraco')
    hold.use_nodes = True
    nt = hold.node_tree
    nt.nodes.clear()
    nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])

    def mostra(cam):
        for o in malhas:
            g = o.get('g', '')
            if cam is None:
                o.hide_render = g != ''
                o.material_slots[0].material = orig[o.name]
            else:
                o.hide_render = g != '' and g != cam
                o.material_slots[0].material = orig[o.name] if g == cam else hold
    qq = [a[16:].split(',') for a in sys.argv if a.startswith('--quais-camadas=')]
    lista = qq[0] if qq else ['base'] + CAMADAS   # --quais-camadas=colete,jaqueta: só essas (atlas à parte)
    pecas = {c: {} for c in lista}
    for dnome, ang in dirs:
        li = [d[0] for d in DIRS].index(dnome)
        for ci, q in enumerate(QUADROS):
            if q not in cols:
                continue
            posiciona(q, ang)
            for cam in [None if c == 'base' else c for c in lista]:
                b = os.path.join(tmp, '%s_%s_%s' % (dnome, q, cam or 'base'))
                mostra(cam)
                quais = ('luz', 'cor', 'prof') if cam is None else ('luz', 'cor')
                for qual in quais:
                    render('%s_%s.png' % (b, qual), qual)
                im = pixelizar(*['%s_%s.png' % (b, qual) for qual in quais])
                ys, xs = np.nonzero(im[..., 3])
                if len(xs):
                    x0, y0 = xs.min(), ys.min()
                    pecas[cam or 'base']['%d,%d' % (li, ci)] = (int(x0), int(y0), im[y0:ys.max() + 1, x0:xs.max() + 1])
        print('pronto:', dnome, flush=True)
    mostra(None)
    # empacota em prateleiras
    LARG, x, y, alto = 4096, 0, 0, 0
    tudo = sorted(((c, k, v) for c in pecas for k, v in pecas[c].items()), key=lambda t: -t[2][2].shape[0])
    pos = {}
    for c, k, (fx, fy, im) in tudo:
        h, w = im.shape[:2]
        if x + w > LARG:
            x, y, alto = 0, y + alto + 1, 0
        pos[(c, k)] = (x, y)
        x, alto = x + w + 1, max(alto, h)
    atlas = np.zeros((y + alto + 1, LARG, 4), np.uint8)
    info = {'quadro': [FW, FH], 'pes': [OX, OY], 'colunas': QUADROS, 'linhas': [d[0] for d in DIRS], 'camadas': {}}
    for c, k, (fx, fy, im) in tudo:
        ax, ay = pos[(c, k)]
        h, w = im.shape[:2]
        atlas[ay:ay + h, ax:ax + w] = im
        info['camadas'].setdefault(c, {})[k] = [ax, ay, w, h, fx, fy]
    info['paleta'] = {k: ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in PALETA[i]] for i, k in enumerate(NOMES)}
    Image.fromarray(atlas).save(saida + '.png')
    with open(saida + '.json', 'w') as f:
        json.dump(info, f)
    print('%s.png salva: %dx%d, %d quadros' % (saida, atlas.shape[1], atlas.shape[0], len(tudo)))


def main():
    # --paleta=arquivo.json troca cores (outra pessoa); --saida=nome muda o nome da folha
    for a in sys.argv:
        if a.startswith('--paleta='):
            with open(a[9:]) as f:
                COR.update(json.load(f))
            refaz_paleta()
    if 'escamas' in COR:   # pele de escamas miúdas
        MANCHAS['pele'] = (0.28, [(0.0, 'escamas'), (0.46, 'pele')])
    if 'chapa' in COR:   # Casco: a pele é metal gasto, com manchas de ferrugem
        MANCHAS['pele'] = (0.22, [(0.0, 'ferrugem_casco'), (0.3, 'pele')])
        METAL.update({'chapa', 'pele'})
        SEM_TONS.add('olho_casco')
    saida = next((a[8:] for a in sys.argv if a.startswith('--saida=')), os.path.join(AQUI, 'folha'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    J = montar()
    cordas(J)
    montar_extras(J)
    animar(J)
    cena()
    sc = bpy.context.scene
    folha = np.zeros((FH * len(DIRS), FW * len(QUADROS), 4), np.uint8)
    tmp = tempfile.mkdtemp(prefix='rahal_hd_')
    so = [a for a in sys.argv if a.startswith('--so=')]
    dirs = [d for d in DIRS if not so or d[0] in so[0][5:].split(',')]
    cols = [a for a in sys.argv if a.startswith('--colunas=')]
    cols = cols[0][10:].split(',') if cols else QUADROS
    com_armas = '--armas' in sys.argv
    so_armas = '--so-armas' in sys.argv     # pula o corpo (quando só as armas mudaram)
    armas = [a for a in sys.argv if a.startswith('--quais=')]
    armas = armas[0][8:].split(',') if armas else ARMAS
    FOLHA_EX = np.zeros((FHA * len(DIRS), FWA * len(EXTRAS), 4), np.uint8)
    EXTRAS_INFO = {}
    folhas_armas = {a: np.zeros((FHA * len(DIRS), FWA * len(QUADROS_CLASSE[CLASSE[a]]), 4), np.uint8) for a in armas}
    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    CORPO = (FW, FH, OX, OY)
    if '--extras' in sys.argv:   # só as peças extras: nada de corpo nem de armas na mão
        cols, com_armas, so_armas = [], False, False

    def posiciona(q, ang):
        raiz = J['raiz']
        if q == 'caido':   # caído é sempre igual: deitado de costas, cabeça para longe da câmera
            raiz.rotation_euler, raiz.location = (math.radians(-90), 0, 0), (0, 0, 24)
        elif q.startswith('rola'):   # rolamento: o corpo encolhido gira em volta do próprio centro
            a = math.radians((int(q[4:]) - 1) * 90 + 20)
            c = 30
            perto = Vector((0, c * math.sin(a), c - c * math.cos(a)))
            perto.rotate(Euler((0, 0, math.radians(ang))))
            raiz.rotation_euler, raiz.location = (a, 0, math.radians(ang)), tuple(perto)
        else:
            raiz.rotation_euler, raiz.location = (0, 0, math.radians(ang)), (0, 0, 0)
        sc.frame_set(QUADROS.index(q) + 1)

    if '--camadas' not in sys.argv:   # folha vestida (gente do mundo): as roupas de cada tipo ficam escondidas
        for o in bpy.data.objects:
            if o.get('g', '') in ROUPAS_NOVAS:
                o.hide_render = True
    if '--camadas' in sys.argv:   # o jogador: corpo sem roupa e uma camada para cada peça
        return camadas(J, posiciona, dirs, cols, tmp, saida)
    for dnome, ang in dirs:
        li = [d[0] for d in DIRS].index(dnome)
        for ci, q in enumerate(QUADROS):
            if q not in cols or so_armas:
                continue
            posiciona(q, ang)
            b = os.path.join(tmp, '%s_%s' % (dnome, q))
            for qual in ('luz', 'cor', 'prof'):
                render('%s_%s.png' % (b, qual), qual)
            folha[li * FH:(li + 1) * FH, ci * FW:(ci + 1) * FW] = pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')
            if '--grande' in sys.argv and q == 'parado':
                os.replace(b + '_luz.png', os.path.join(AQUI, 'render_%s.png' % dnome))
        # camada de cada arma: só a arma aparece; o corpo esconde a parte dela que fica atrás
        if com_armas or so_armas:
            AR = J['armas']
            enquadra(FWA, FHA, OXA, OYA)
            for nome in armas:
                for ci, q in enumerate(QUADROS_CLASSE[CLASSE[nome]]):
                    posiciona(q, ang)
                    AR[nome].scale = (1, 1, 1)
                    if nome == 'arco':
                        AR['_puxada'].scale = (1, 1, 1) if q == 'arco1' else (0, 0, 0)
                        AR['_solta'].scale = (0, 0, 0) if q == 'arco1' else (1, 1, 1)
                    b = os.path.join(tmp, '%s_%s_%s' % (dnome, q, nome))
                    for qual in ('luz', 'cor'):
                        render('%s_%s.png' % (b, qual), qual, so_armas=True)
                    folhas_armas[nome][li * FH:(li + 1) * FH, ci * FW:(ci + 1) * FW] = pixelizar(b + '_luz.png', b + '_cor.png')
                    AR[nome].scale = (0, 0, 0)
            enquadra(*CORPO)
        if '--extras' in sys.argv:
            EX = J['extras']
            anc = EXTRAS_INFO.setdefault('ancoras', {})[dnome] = {}
            for q in QUADROS:
                posiciona(q, ang)
                anc[q] = ancoras()
            enquadra(FWA, FHA, OXA, OYA)
            posiciona('parado', ang)
            cabelos = [o for o in bpy.data.objects if o.name == 'calota' or o.name.startswith('mecha')]
            for ci, nome in enumerate(EXTRAS if '--so-ancoras' not in sys.argv else []):
                for o in cabelos:
                    o.hide_render = nome in EXTRAS_CABECA
                EX[nome].scale = (1, 1, 1)
                b = os.path.join(tmp, '%s_ex_%s' % (dnome, nome))
                for qual in ('luz', 'cor'):
                    render('%s_%s.png' % (b, qual), qual, so_armas=True)
                FOLHA_EX[li * FHA:(li + 1) * FHA, ci * FWA:(ci + 1) * FWA] = pixelizar(b + '_luz.png', b + '_cor.png')
                EX[nome].scale = (0, 0, 0)
            for o in cabelos:
                o.hide_render = False
            enquadra(*CORPO)
        print('pronto:', dnome, flush=True)
    if '--extras' in sys.argv:
        pasta = os.path.join(os.path.dirname(saida), 'armas')
        os.makedirs(pasta, exist_ok=True)
        if '--so-ancoras' not in sys.argv:
            Image.fromarray(FOLHA_EX).save(os.path.join(pasta, 'extras.png'))
        EXTRAS_INFO.update({'colunas': EXTRAS, 'linhas': [d[0] for d in DIRS], 'quadro': [FWA, FHA], 'pes': [OXA, OYA]})
        with open(os.path.join(pasta, 'extras.json'), 'w') as f:
            json.dump(EXTRAS_INFO, f)
        print('extras salvos:', ', '.join(EXTRAS))
        return
    paleta = {k: ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in PALETA[i]] for i, k in enumerate(NOMES)}
    info = {'quadro': [FW, FH], 'pes': [OX, OY], 'colunas': QUADROS, 'linhas': [d[0] for d in DIRS], 'paleta': paleta}
    if not so_armas:
        Image.fromarray(folha).save(saida + '.png')
        with open(saida + '.json', 'w') as f:
            json.dump(info, f, indent=1)
        cores = {tuple(c) for c in folha[folha[..., 3] > 0][:, :3]}
        print('%s.png salva: %dx%d, %d cores' % (saida, folha.shape[1], folha.shape[0], len(cores)))
    if com_armas or so_armas:
        pasta = os.path.join(os.path.dirname(saida), 'armas')
        os.makedirs(pasta, exist_ok=True)
        for nome, arr in folhas_armas.items():
            Image.fromarray(arr).save(os.path.join(pasta, nome + '.png'))
        arq = os.path.join(pasta, 'armas.json')
        dados = json.load(open(arq)) if os.path.exists(arq) else {}
        dados.update({n: {'classe': CLASSE[n], 'colunas': QUADROS_CLASSE[CLASSE[n]], 'quadro': [FWA, FHA], 'pes': [OXA, OYA]} for n in armas})
        with open(arq, 'w') as f:
            json.dump(dados, f, indent=1)
        print('armas salvas:', ', '.join(armas))


if __name__ == '__main__':
    main()
