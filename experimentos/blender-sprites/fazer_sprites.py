"""Rahal: experimento de sprites feitos em 3D no Blender (não mexe no jogo).

Monta por script um andarilho low-poly (cabeça um pouco grande, cabelo castanho, camiseta cinza, calça verde
camuflada, botas marrons e mochila), anima uma caminhada de 4 quadros e renderiza com câmera ortográfica
nas 4 direções. Depois transforma cada quadro em pixel art, seguindo a configuração atual do jogo:
- quadro de 84x96 com os pés no ponto (42, 90), igual ao das pessoas do jogo (PCW, PCH, OX, OY em js/pessoa.js);
- 1 unidade do Blender = 1 pixel do mundo (tile de 32 px, TS em js/core.js); o boneco tem uns 70 px de altura,
  como o andarilho do jogo com mochila;
- câmera quase de frente, como o desenho do jogo, e luz de cima à esquerda;
- 3 tons por cor feitos com a mesma regra do jogo (sh(cor, -0.3) e sh(cor, +0.18), em js/core.js);
- sem suavização, contorno de 1 pixel na cor OL do jogo (#1c130b), pelos 4 vizinhos, como em poseCanvas.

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
FW, FH = 84, 96          # quadro igual ao das pessoas do jogo (PCW x PCH)
OX, OY = 42, 90          # onde ficam os pés dentro do quadro (OX, OY do jogo)
SS = 4                   # renderiza 4x maior e reduz escolhendo a cor que mais aparece em cada bloco
DIRS = [('baixo', 0), ('cima', 180), ('esquerda', -90), ('direita', 90)]
QUADROS = ['parado', 'passo1', 'passo2', 'passo3', 'passo4']

# ---------- cores (sRGB, as mesmas famílias do jogo) ----------
COR = {
    'pele':   '#c98e64',   # a mesma pele do andarilho do jogo
    'olho':   '#1e140c',
    'cabelo': '#5e3c22',
    'camisa': '#7c7e7e',
    'camo1':  '#4e5636',
    'camo2':  '#646c44',
    'camo3':  '#383f27',
    'bota':   '#4e3420',
    'mochila': '#6a5838',  # a mesma mochila do jogo
    'rolo':   '#8a5e3e',   # o mesmo rolo do jogo
    'alca':   '#4a3424',
}
CONTORNO = (0x1c, 0x13, 0x0b)  # OL do jogo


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
        nz.inputs['Scale'].default_value = 0.16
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
    """O personagem olha para -Y (para a câmera). 1 unidade = 1 pixel do mundo do jogo."""
    raiz = vazio('andarilho', (0, 0, 0))
    quadril = vazio('quadril', (0, 0, QUADRIL), raiz)
    # pernas: o pivô fica no quadril; calça camuflada e bota marrom
    pernas = {}
    for lado, x in (('esq', -4.2), ('dir', 4.2)):
        p = vazio('perna_' + lado, (x, 0, 0), quadril)
        caixa('calca_' + lado, (6.6, 7.0, 25.0), (0, 0, -12.0), 'camo', p, 1.2)
        caixa('bota_' + lado, (7.2, 10.0, 6.0), (0, -1.4, -26.5), 'bota', p, 1.4)
        pernas[lado] = p
    # tronco: camiseta cinza, com as alças da mochila na frente
    tronco = vazio('tronco', (0, 0, 0), quadril)
    caixa('camisa', (17.0, 10.0, 21.0), (0, 0, 10.0), 'camisa', tronco, 2.0)
    for x in (-5.0, 5.0):
        caixa('alca', (2.6, 0.8, 19.0), (x, -5.1, 10.5), 'alca', tronco)
    caixa('pescoco', (5.0, 5.0, 4.0), (0, 0, 21.5), 'pele', tronco)
    # mochila nas costas, com o rolo de pano em cima
    caixa('mochila', (15.0, 8.0, 17.0), (0, 8.8, 11.0), 'mochila', tronco, 2.0)
    caixa('bolso', (10.0, 2.4, 7.0), (0, 13.6, 6.5), 'alca', tronco, 0.8)
    cilindro('rolo', 3.4, 18.0, (0, 8.0, 21.5), (0, math.radians(90), 0), 'rolo', tronco)
    # braços: pivô no ombro, manga cinza e antebraço de pele
    bracos = {}
    for lado, x in (('esq', -10.8), ('dir', 10.8)):
        b = vazio('braco_' + lado, (x, 0, 18.0), tronco)
        caixa('manga_' + lado, (5.0, 5.6, 9.0), (0, 0, -3.5), 'camisa', b, 1.0)
        caixa('mao_' + lado, (4.4, 4.6, 12.0), (0, 0, -13.0), 'pele', b, 1.0)
        bracos[lado] = b
    # cabeça um pouco grande (o jogo usa uns 14 px; aqui uns 17), cabelo castanho, olhos escuros
    cabeca = vazio('cabeca', (0, 0, 30.5), tronco)
    caixa('rosto', (13.0, 12.0, 14.0), (0, 0, 0), 'pele', cabeca, 2.6)
    caixa('cabelo_topo', (14.0, 13.0, 4.0), (0, 0.4, 6.6), 'cabelo', cabeca, 1.8)
    caixa('cabelo_nuca', (14.0, 3.6, 11.0), (0, 4.9, 1.6), 'cabelo', cabeca, 1.4)
    caixa('franja', (12.0, 1.6, 2.6), (0.6, -5.8, 4.6), 'cabelo', cabeca, 0.6)
    for x in (-6.8, 6.8):  # cabelo dos lados, só na metade de trás
        caixa('cabelo_lado', (1.4, 6.0, 8.0), (x, 2.6, 2.4), 'cabelo', cabeca, 0.5)
    for x in (-6.55, 6.55):  # olho visto de lado
        caixa('olho_lado', (0.6, 1.8, 2.2), (x, -4.2, 0.4), 'olho', cabeca)
    for x in (-3.0, 3.0):
        caixa('olho', (1.8, 0.6, 2.2), (x, -6.05, 0.4), 'olho', cabeca)
    return raiz, quadril, pernas, bracos


# ---------- animação ----------
QUADRIL = 30.0  # altura do quadril, em pixels
# quadro: (perna esq, perna dir, braço esq, braço dir, quanto o corpo sobe)
# ângulo negativo leva o pé ou a mão para a frente (para -Y)
POSES = {
    'parado': (0, 0, 0, 0, 0.0),
    'passo1': (-24, 20, 20, -20, 0.0),    # pé esquerdo na frente
    'passo2': (-4, 10, 6, -6, 1.0),      # passagem (corpo sobe)
    'passo3': (20, -24, -20, 20, 0.0),    # pé direito na frente
    'passo4': (10, -4, -6, 6, 1.0),      # passagem
}


def animar(quadril, pernas, bracos):
    """Grava a caminhada como animação de verdade (quadros 1 a 5 da linha do tempo)."""
    for i, nome in enumerate(QUADROS, start=1):
        pe, pd, be, bd, sobe = POSES[nome]
        quadril.location.z = QUADRIL + sobe
        quadril.keyframe_insert('location', frame=i)
        for obj, ang in ((pernas['esq'], pe), (pernas['dir'], pd), (bracos['esq'], be), (bracos['dir'], bd)):
            obj.rotation_euler.x = math.radians(ang)
            obj.keyframe_insert('rotation_euler', frame=i)


# ---------- câmera, luz e render ----------
ELEV = 20  # graus acima do horizonte: quase de frente, como as pessoas do jogo (dá para ver um pouco o topo)


def camera_e_luz():
    sc = bpy.context.scene
    cam = bpy.data.cameras.new('cam')
    cam.type = 'ORTHO'
    cam.ortho_scale = FH           # 96 unidades na vertical = 96 pixels: 1 unidade = 1 pixel
    cam.sensor_fit = 'VERTICAL'
    co = bpy.data.objects.new('cam', cam)
    sc.collection.objects.link(co)
    # o ponto do chão embaixo do personagem cai exatamente no pixel (OX, OY) do quadro:
    # o centro da imagem fica (OY - FH/2) pixels acima dele, na direção "para cima" da câmera
    e = math.radians(ELEV)
    sobe = OY - FH / 2
    alvo = (OX - FW / 2, sobe * math.sin(e), sobe * math.cos(e))
    d = 200
    co.location = (alvo[0], alvo[1] - d * math.cos(e), alvo[2] + d * math.sin(e))
    cam.clip_end = 1000
    co.rotation_euler = (math.radians(90 - ELEV), 0, 0)
    sc.camera = co
    # sol vindo de cima, da esquerda e um pouco da frente
    sol = bpy.data.lights.new('sol', 'SUN')
    sol.energy = 2.6
    sol.angle = 0.0
    so = bpy.data.objects.new('sol', sol)
    sc.collection.objects.link(so)
    so.rotation_euler = (math.radians(40), math.radians(-35), math.radians(-15))  # de cima à esquerda, como no jogo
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


def sh(rgb, k):
    """A mesma conta de sh() em js/core.js: k > 0 clareia em direção ao branco, k < 0 escurece."""
    return tuple(int(round(min(255, max(0, (v + (255 - v) * k) if k > 0 else v * (1 + k))))) for v in rgb)


def tons(rgb):
    """Três tons por cor, como no jogo: sombra sh(-0.3), meio e luz sh(+0.18)."""
    c = tuple(int(v) for v in rgb)
    return [sh(c, -0.3), c, sh(c, 0.18)]


PALETA = {k: tons(v) for k, v in BASES.items()}
PALETA['olho'] = [hex_rgb(COR['olho'])] * 3  # o olho fica de uma cor só


def pixelizar(arq_luz, arq_chapado):
    luz = np.asarray(Image.open(arq_luz).convert('RGBA'), float)
    cha = np.asarray(Image.open(arq_chapado).convert('RGBA'), float)
    alfa = cha[..., 3] > 127
    # qual cor base é cada pixel (pela cor chapada) e quão iluminado ele está
    dist = np.stack([np.abs(cha[..., :3] - BASES[k]).sum(-1) for k in NOMES], -1)
    ident = dist.argmin(-1)
    lum = lambda a: a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11
    razao = lum(luz) / np.maximum(lum(cha), 1)
    tom = np.where(razao < 0.62, 0, np.where(razao < 1.0, 1, 2))
    # reduz 4x: em cada bloco de 4x4 vale a cor base que mais aparece e, dentro dela, o tom que mais aparece
    K = len(NOMES)
    bloco = lambda a: a.reshape(FH, SS, FW, SS, *a.shape[2:]).swapaxes(1, 2).reshape(FH, FW, SS * SS, *a.shape[2:])
    a_b, id_b, tom_b = bloco(alfa), bloco(ident), bloco(tom)
    cont = (np.eye(K, dtype=int)[id_b] * a_b[..., None]).sum(2)
    k = cont.argmax(-1)
    certo = a_b & (id_b == k[..., None])
    t = (np.eye(3, dtype=int)[tom_b] * certo[..., None]).sum(2).argmax(-1)
    cheio = a_b.sum(-1) >= 6        # menos de 6 de 16 subpixels: fica vazio
    tab = np.array([[PALETA[n][i] for i in range(3)] for n in NOMES], np.uint8)
    out = np.zeros((FH, FW, 4), np.uint8)
    out[..., :3] = tab[k, t]
    out[..., 3] = np.where(cheio, 255, 0)
    out[~cheio, :3] = 0
    # contorno de 1 pixel por fora, pelos 4 vizinhos (igual a poseCanvas no jogo)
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
