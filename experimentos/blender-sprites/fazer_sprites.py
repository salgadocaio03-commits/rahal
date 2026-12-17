"""Rahal: experimento de sprites feitos em 3D no Blender (não mexe no jogo).

Monta por script um andarilho low-poly (cabeça grande, cabelo castanho, camiseta cinza, calça verde
camuflada, botas marrons e mochila), anima uma caminhada de 4 quadros e renderiza com câmera ortográfica
na vista de cima em 3/4, nas 4 direções. Depois transforma cada quadro em pixel art de 18x26:
sem suavização, 3 tons por cor e contorno escuro de 1 pixel.

Como rodar (precisa do Blender como módulo Python: pip install bpy):
    python3 experimentos/blender-sprites/fazer_sprites.py

Saída nesta pasta: folha.png (5 colunas: parado + 4 passos; 4 linhas: baixo, cima, esquerda, direita).
"""
import math
import os
import sys
import tempfile

import bpy
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
FW, FH = 18, 26          # tamanho de cada quadro, em pixels
SS = 4                   # renderiza 4x maior e reduz escolhendo a cor que mais aparece em cada bloco
DIRS = [('baixo', 0), ('cima', 180), ('esquerda', -90), ('direita', 90)]
QUADROS = ['parado', 'passo1', 'passo2', 'passo3', 'passo4']

# ---------- cores (sRGB, as mesmas famílias do jogo) ----------
COR = {
    'pele':   '#c98e64',
    'olho':   '#1e140c',
    'cabelo': '#6b4426',
    'camisa': '#8a8c8e',
    'camo1':  '#56603a',
    'camo2':  '#6e7748',
    'camo3':  '#3c4528',
    'bota':   '#5a3a22',
    'mochila': '#6a5838',
    'rolo':   '#8a5e3e',
    'alca':   '#4a3424',
}
CONTORNO = (26, 18, 12)


def hex_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def srgb_lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lin(h):
    r, g, b = hex_rgb(h)
    return (srgb_lin(r), srgb_lin(g), srgb_lin(b), 1.0)


# ---------- cena ----------
def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)


MATS = {}


def material(nome):
    """Material com dois caminhos: luz de verdade (BSDF) e cor chapada (emissão) para saber a cor base."""
    if nome in MATS:
        return MATS[nome]
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfDiffuse')
    emi = nt.nodes.new('ShaderNodeEmission')
    if nome == 'camo':
        # manchas de camuflagem: ruído -> rampa constante com três verdes
        tc = nt.nodes.new('ShaderNodeTexCoord')
        nz = nt.nodes.new('ShaderNodeTexNoise')
        nz.inputs['Scale'].default_value = 0.55
        nz.inputs['Detail'].default_value = 0.0
        nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
        rampa = nt.nodes.new('ShaderNodeValToRGB')
        rampa.color_ramp.interpolation = 'CONSTANT'
        el = rampa.color_ramp.elements
        el[0].position, el[0].color = 0.0, lin(COR['camo3'])
        el[1].position, el[1].color = 0.45, lin(COR['camo1'])
        el.new(0.58).color = lin(COR['camo2'])
        nt.links.new(nz.outputs['Fac'], rampa.inputs['Fac'])
        nt.links.new(rampa.outputs['Color'], bsdf.inputs['Color'])
        nt.links.new(rampa.outputs['Color'], emi.inputs['Color'])
    else:
        bsdf.inputs['Color'].default_value = lin(COR[nome])
        emi.inputs['Color'].default_value = lin(COR[nome])
    m['bsdf'], m['emi'] = bsdf.name, emi.name
    nt.links.new(bsdf.outputs[0], out.inputs['Surface'])
    MATS[nome] = m
    return m


def modo_cor(chapada):
    for m in MATS.values():
        nt = m.node_tree
        out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
        src = nt.nodes[m['emi'] if chapada else m['bsdf']]
        nt.links.new(src.outputs[0], out.inputs['Surface'])


def vazio(nome, loc, pai=None):
    o = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.parent = pai
    return o


def caixa(nome, tam, loc, mat, pai, chanfro=0.0):
    """Caixa low-poly (com chanfro opcional), posição relativa ao pai."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.active_object
    o.name = nome
    o.scale = tam
    bpy.ops.object.transform_apply(scale=True)
    if chanfro:
        bv = o.modifiers.new('chanfro', 'BEVEL')
        bv.width, bv.segments = chanfro, 1
    o.data.materials.append(material(mat))
    o.parent = pai
    o.location = loc
    return o


def cilindro(nome, raio, comp, loc, rot, mat, pai, lados=8):
    bpy.ops.mesh.primitive_cylinder_add(vertices=lados, radius=raio, depth=comp)
    o = bpy.context.active_object
    o.name = nome
    o.rotation_euler = rot
    o.data.materials.append(material(mat))
    o.parent = pai
    o.location = loc
    return o


def montar_andarilho():
    """O personagem olha para -Y (para a câmera). Unidades: mais ou menos 1,2 pixel cada."""
    raiz = vazio('andarilho', (0, 0, 0))
    quadril = vazio('quadril', (0, 0, 7.0), raiz)
    # pernas: o pivô fica no quadril; calça camuflada e bota marrom
    pernas = {}
    for lado, x in (('esq', -1.35), ('dir', 1.35)):
        p = vazio('perna_' + lado, (x, 0, 0), quadril)
        caixa('calca_' + lado, (2.3, 2.4, 5.0), (0, 0, -2.6), 'camo', p, .25)
        caixa('bota_' + lado, (2.5, 3.4, 2.0), (0, -0.45, -6.0), 'bota', p, .3)
        pernas[lado] = p
    # tronco: camiseta cinza, com as alças da mochila na frente
    tronco = vazio('tronco', (0, 0, 0), quadril)
    caixa('camisa', (5.8, 3.4, 5.8), (0, 0, 2.8), 'camisa', tronco, .45)
    for x in (-1.6, 1.6):
        caixa('alca', (0.8, 0.3, 5.0), (x, -1.72, 3.0), 'alca', tronco)
    # mochila nas costas, com o rolo de pano em cima
    caixa('mochila', (5.0, 2.8, 5.4), (0, 2.9, 3.4), 'mochila', tronco, .45)
    caixa('bolso', (3.4, 0.8, 2.2), (0, 4.4, 2.2), 'alca', tronco, .2)
    cilindro('rolo', 1.15, 6.0, (0, 2.6, 6.7), (0, math.radians(90), 0), 'rolo', tronco)
    # braços: pivô no ombro, manga cinza e antebraço de pele
    bracos = {}
    for lado, x in (('esq', -3.65), ('dir', 3.65)):
        b = vazio('braco_' + lado, (x, 0, 5.2), tronco)
        caixa('manga_' + lado, (1.7, 1.9, 2.6), (0, 0, -1.1), 'camisa', b, .2)
        caixa('mao_' + lado, (1.5, 1.6, 3.0), (0, 0, -3.6), 'pele', b, .2)
        bracos[lado] = b
    # cabeça grande, cabelo castanho cobrindo o topo e a nuca, olhos escuros
    cabeca = vazio('cabeca', (0, 0, 10.4), tronco)
    caixa('rosto', (7.6, 6.8, 7.0), (0, 0, 0), 'pele', cabeca, .9)
    caixa('cabelo_topo', (8.0, 7.2, 1.8), (0, 0.2, 3.1), 'cabelo', cabeca, .7)
    caixa('cabelo_nuca', (8.0, 2.0, 5.2), (0, 2.75, 0.9), 'cabelo', cabeca, .6)
    caixa('franja', (7.0, 1.0, 1.1), (0.3, -3.25, 2.3), 'cabelo', cabeca, .25)
    for x in (-3.9, 3.9):  # cabelo dos lados, emoldurando o rosto
        caixa('cabelo_lado', (0.8, 3.2, 4.2), (x * 1.02, 1.5, 1.4), 'cabelo', cabeca, .2)
    for x in (-3.72, 3.72):  # olho visto de lado
        caixa('olho_lado', (0.4, 1.1, 1.5), (x, -2.2, 0.1), 'olho', cabeca)
    for x in (-1.75, 1.75):
        caixa('olho', (1.0, 0.4, 1.5), (x, -3.42, 0.1), 'olho', cabeca)
    return raiz, quadril, pernas, bracos


# ---------- animação ----------
# quadro: (perna esq, perna dir, braço esq, braço dir, sobe o quadril, levanta pé esq, levanta pé dir)
# ângulo negativo leva o pé ou a mão para a frente (para -Y)
POSES = {
    'parado': (0, 0, 0, 0, 0.0),
    'passo1': (-24, 20, 20, -20, 0.0),    # pé esquerdo na frente
    'passo2': (-4, 10, 6, -6, 0.45),      # passagem (corpo sobe)
    'passo3': (20, -24, -20, 20, 0.0),    # pé direito na frente
    'passo4': (10, -4, -6, 6, 0.45),      # passagem
}


def animar(quadril, pernas, bracos):
    """Grava a caminhada como animação de verdade (quadros 1 a 5 da linha do tempo)."""
    for i, nome in enumerate(QUADROS, start=1):
        pe, pd, be, bd, sobe = POSES[nome]
        quadril.location.z = 7.0 + sobe
        quadril.keyframe_insert('location', frame=i)
        for obj, ang in ((pernas['esq'], pe), (pernas['dir'], pd), (bracos['esq'], be), (bracos['dir'], bd)):
            obj.rotation_euler.x = math.radians(ang)
            obj.keyframe_insert('rotation_euler', frame=i)


# ---------- câmera, luz e render ----------
ELEV = 40  # graus acima do horizonte: a vista de cima em 3/4


def camera_e_luz():
    sc = bpy.context.scene
    cam = bpy.data.cameras.new('cam')
    cam.type = 'ORTHO'
    cam.ortho_scale = 24.5
    cam.sensor_fit = 'VERTICAL'
    co = bpy.data.objects.new('cam', cam)
    sc.collection.objects.link(co)
    alvo = (0, 0, 10.0)
    e = math.radians(ELEV)
    d = 60
    co.location = (alvo[0], alvo[1] - d * math.cos(e), alvo[2] + d * math.sin(e))
    co.rotation_euler = (math.radians(90 - ELEV), 0, 0)
    sc.camera = co
    # sol vindo de cima, da esquerda e um pouco da frente
    sol = bpy.data.lights.new('sol', 'SUN')
    sol.energy = 2.6
    sol.angle = 0.0
    so = bpy.data.objects.new('sol', sol)
    sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(38), math.radians(-28), math.radians(-20))
    # céu claro e uniforme: luz de ambiente
    w = bpy.data.worlds.new('ceu')
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = (1, 1, 1, 1)
    bg.inputs['Strength'].default_value = 0.38
    sc.world = w

    r = sc.render
    r.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.use_denoising = False
    sc.cycles.filter_width = 0.01          # sem suavização nas bordas
    sc.cycles.max_bounces = 2
    r.film_transparent = True
    r.resolution_x, r.resolution_y = FW * SS, FH * SS
    r.resolution_percentage = 100
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'


def render(caminho, chapada):
    sc = bpy.context.scene
    modo_cor(chapada)
    sc.cycles.samples = 1 if chapada else 48
    sc.render.filepath = caminho
    bpy.ops.render.render(write_still=True)


# ---------- pós-processo: pixel art ----------
BASES = {k: np.array(hex_rgb(v), float) for k, v in COR.items()}
NOMES = list(BASES)


def tons(rgb):
    """Três tons por cor: sombra (mais escura e puxada para o frio), meio e luz (puxada para o quente)."""
    c = np.array(rgb, float)
    escuro = c * 0.62 + np.array([-4, -2, 8])
    claro = c * 1.16 + np.array([10, 7, -2])
    return [tuple(int(v) for v in np.clip(x, 0, 255)) for x in (escuro, c, claro)]


PALETA = {k: tons(v) for k, v in BASES.items()}
PALETA['olho'] = [hex_rgb(COR['olho'])] * 3  # o olho fica de uma cor só


def pixelizar(arq_luz, arq_chapado):
    luz = np.asarray(Image.open(arq_luz).convert('RGBA'), float)
    cha = np.asarray(Image.open(arq_chapado).convert('RGBA'), float)
    H, W = luz.shape[:2]
    alfa = cha[..., 3] > 127
    # qual cor base é cada pixel (pela cor chapada) e quão iluminado ele está
    dist = np.stack([np.abs(cha[..., :3] - BASES[k]).sum(-1) for k in NOMES], -1)
    ident = dist.argmin(-1)
    lum = lambda a: a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
    razao = lum(luz) / np.maximum(lum(cha), 1)
    tom = np.where(razao < 0.62, 0, np.where(razao < 1.0, 1, 2))
    out = np.zeros((FH, FW, 4), np.uint8)
    for y in range(FH):
        for x in range(FW):
            bl = (slice(y * SS, (y + 1) * SS), slice(x * SS, (x + 1) * SS))
            a = alfa[bl]
            if a.sum() < 6:      # menos de 6 de 16 subpixels: fica vazio
                continue
            ids = ident[bl][a]
            k = np.bincount(ids).argmax()
            ts = tom[bl][a][ids == k]
            t = np.bincount(ts, minlength=3).argmax()
            out[y, x, :3] = PALETA[NOMES[k]][t]
            out[y, x, 3] = 255
    # contorno escuro de 1 pixel por fora (vizinhos em cruz)
    cheio = out[..., 3] > 0
    viz = np.zeros_like(cheio)
    viz[1:, :] |= cheio[:-1, :]
    viz[:-1, :] |= cheio[1:, :]
    viz[:, 1:] |= cheio[:, :-1]
    viz[:, :-1] |= cheio[:, 1:]
    borda = viz & ~cheio
    out[borda, :3] = CONTORNO
    out[borda, 3] = 255
    # avisa se o boneco encostou na beira do quadro (o contorno seria cortado)
    if cheio[0].any() or cheio[-1].any() or cheio[:, 0].any() or cheio[:, -1].any():
        print('AVISO: o personagem encosta na borda do quadro', arq_luz, file=sys.stderr)
    return out


def main():
    limpar()
    raiz, quadril, pernas, bracos = montar_andarilho()
    animar(quadril, pernas, bracos)
    camera_e_luz()
    sc = bpy.context.scene
    folha = np.zeros((FH * len(DIRS), FW * len(QUADROS), 4), np.uint8)
    tmp = tempfile.mkdtemp(prefix='rahal_bl_')
    for li, (dnome, ang) in enumerate(DIRS):
        raiz.rotation_euler.z = math.radians(ang)
        for ci, q in enumerate(QUADROS):
            sc.frame_set(ci + 1)
            base = os.path.join(tmp, '%s_%s' % (dnome, q))
            render(base + '_luz.png', False)
            render(base + '_cor.png', True)
            folha[li * FH:(li + 1) * FH, ci * FW:(ci + 1) * FW] = pixelizar(base + '_luz.png', base + '_cor.png')
            if '--grande' in sys.argv:  # guarda também os renders 4x, para comparar
                os.replace(base + '_luz.png', os.path.join(AQUI, 'render_%s_%s.png' % (dnome, q)))
    Image.fromarray(folha).save(os.path.join(AQUI, 'folha.png'))
    print('folha.png salva: %dx%d' % (folha.shape[1], folha.shape[0]))


if __name__ == '__main__':
    main()
