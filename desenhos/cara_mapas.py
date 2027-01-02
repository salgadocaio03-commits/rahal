"""Onde o corpo está em cada quadro: a distância (para saber o que fica na frente da cabeça) e o lugar do corpo em cada ponto (para
pintar cicatriz, tatuagem e colar por conta, sem desenhar de novo). Guarda em MAPAS, fora do repositório."""
import os
import tempfile

import cara as C
from cara import F, G, H, N, bpy, np
from mathutils import Vector

PARTES = ['tronco', 'pelve', 'ombro_esq', 'ombro_dir', 'cotovelo_esq', 'cotovelo_dir', 'punho_esq', 'punho_dir', 'coxa_esq', 'coxa_dir', 'joelho_esq', 'joelho_dir', 'tornozelo_esq', 'tornozelo_dir', 'cabeca', 'outra', 'cauda']


def material_lugar():
    m = bpy.data.materials.new('_lugar'); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    a, e, o = nt.nodes.new('ShaderNodeAttribute'), nt.nodes.new('ShaderNodeEmission'), nt.nodes.new('ShaderNodeOutputMaterial')
    a.attribute_name = 'lugar'
    nt.links.new(a.outputs['Vector'], e.inputs['Color']); nt.links.new(e.outputs[0], o.inputs['Surface'])
    return m


def marca_lugar(malhas):
    """Escreve em cada ponto da malha onde ele fica no osso (x, y, z + 1000 por osso)."""
    for o in malhas:
        if o.type != 'MESH':
            continue
        pai = o.parent.name.split('.')[0] if o.parent else 'outra'
        n = PARTES.index('cauda' if pai.startswith('cauda') else pai if pai in PARTES else 'outra')
        co = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        if o.matrix_basis != o.matrix_basis.Identity(4):
            mb = np.array(o.matrix_basis, np.float32); co = co @ mb[:3, :3].T + mb[:3, 3]
        co = co + 500; co[:, 2] += 1000 * n
        at = o.data.attributes.new('lugar', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', co.ravel())


def le_lugar(malhas, mat, arq):
    """Desenha o lugar de cada ponto: (x, y, z, osso) por ponto do desenho (osso -1: nada)."""
    sc = bpy.context.scene; volta = [o.data.materials[0] for o in malhas]
    for o in malhas:
        o.data.materials[0] = mat
    im = sc.render.image_settings; im.file_format, im.color_depth = 'OPEN_EXR', '32'
    sc.cycles.samples, sc.render.filepath = 1, arq
    bpy.ops.render.render(write_still=True)
    im.file_format = 'PNG'; im.color_depth = '8'
    for o, m in zip(malhas, volta):
        o.data.materials[0] = m
    i = bpy.data.images.load(arq, check_existing=False); w, h = i.size
    a = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i)
    a = a.reshape(h, w, 4)[::-1]; S = F.SS
    b = a.reshape(h // S, S, w // S, S, 4).swapaxes(1, 2).reshape(h // S, w // S, S * S, 4)
    k = (b[..., 3] > 0.5).argmax(-1)
    p = np.take_along_axis(b, k[..., None, None], 2)[:, :, 0]
    ok = p[..., 3] > 0.5
    out = np.zeros((*ok.shape, 4), np.float32); osso = np.floor(p[..., 2] / 1000)
    out[..., 0], out[..., 1], out[..., 2] = p[..., 0] - 500, p[..., 1] - 500, p[..., 2] - osso * 1000 - 500
    out[..., 3] = np.where(ok, osso, -1)
    return out


def mapas(corpo):
    F.AMOSTRAS[0], F.SS = 1, 2
    raca = H.DO_CORPO[corpo]; os.makedirs(C.MAPAS, exist_ok=True)
    tmp = os.path.join(tempfile.mkdtemp(prefix='rahal_mapa_'), 'x'); fundo, lugar = {}, {}
    import ferido as FE
    fams = C.familias({'andarilho': 'humano'}.get(raca, raca))
    for fam, qs, pose in fams:
        C.limpa_cores({'andarilho': 'humano'}.get(raca, raca)); F.QUADROS, F.pose = qs, pose
        J = {}; G('base'); H.CORPOS[corpo](J); F.animar(J)
        if 'cauda' in J:      # a cauda também passa na frente
            for i, q in enumerate(qs):
                if fam == 'ferido':
                    FE.cauda(J, q)
                elif fam == 'rasteja':
                    import rasteja as RA
                    RA.cauda(J, q)
                else:
                    a = np.sin(2 * np.pi * (int(q[-1]) - 1) / 8) if q[:5] in ('passo', 'corre') else 0
                    J['cauda'].rotation_euler = (C.r(-138 + (10 if q.startswith('corre') else 0)), 0, C.r(13 * a))
                J['cauda'].keyframe_insert('rotation_euler', frame=i + 1)
        F.cena(); N.adensa(H.QUADRO)
        malhas = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials]
        malhas = N.funde(malhas, lambda o: (o.get('g', ''), ())); marca_lugar(malhas); mat = material_lugar()
        for li, (dn, ang) in enumerate(F.DIRS):
            for q in qs:
                if q == 'caido' and li:
                    continue
                N.posiciona(J, q, ang); F.recorte(malhas)
                F.render(tmp + '_prof.png', 'prof'); z = C.fundo(tmp + '_prof.png')
                l = le_lugar(malhas, mat, tmp + '.exr')
                ys, xs = np.nonzero(z < 1e8); a, b, c, d = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
                k = '%s|%s|%d' % (fam, q, li); z = z[a:b, c:d]
                fundo[k] = np.where(z < 1e8, z, 0).astype(np.float16); fundo[k + 'x'] = np.array([c, a], np.int32)
                lugar[k] = l[a:b, c:d].astype(np.float16); lugar[k + 'x'] = np.array([c, a], np.int32)
        print(corpo, fam, 'pronto', flush=True)
    np.savez_compressed(C.mapa_de(corpo), **fundo); np.savez_compressed(C.mapa_de(corpo, '_lugar'), **lugar)


def main(modo, quem, resto):
    if modo == 'mapas':
        mapas(quem)
    elif modo == 'retrato':
        import cara_retrato
        cara_retrato.main(quem, resto)
