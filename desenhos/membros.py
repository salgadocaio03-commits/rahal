"""Rahal: quem perdeu um braço (do cotovelo para baixo) ou uma perna (do joelho para baixo), e as peças que entram no lugar.

O corpo e a roupa não são desenhados de novo. Para cada corpo há um CORTE (o que some em cada quadro, e de onde copiar o que aparece
por trás) e, por cima, a PEÇA: coto enfaixado, gancho ou perna de pau, sucata, oficina, Arca, e a muleta. O jogo desenha sempre o
braço ESQUERDO cortado: quem perdeu o direito aparece espelhado, com a arma na outra mão.

    python3 membros.py corte homem               # arte/heroi/membro/homem_corte_{braco,pernae,pernad}.png/.json (todas as poses)
    python3 membros.py pecas homem,lagarto [nomes]   # homem_<peça>_{braco,pernae,pernad}.png/.json e homem_muleta_{e,d}
    python3 membros.py ver braco_arca /tmp/x.png # só a peça, grande, para conferir
Corpos: homem mulher lagarto lagarta cascoa cascob joca sarko."""
import json
import math
import os
import sys
import tempfile

import cara as C
from cara import F, G, H, N, bpy, np
from cara_mapas import material_lugar
from mathutils import Matrix, Vector
from scipy.ndimage import distance_transform_edt

bola, caixa, tubo, anel, fio, vazio, r = N.bola, N.caixa, N.tubo, N.anel, N.fio, N.vazio, N.r
SAIDA = os.path.join(C.SAIDA, '..', 'membro')
CORTES = {'braco': ('cotovelo_esq', 'punho_esq'), 'pernae': ('joelho_esq', 'tornozelo_esq'), 'pernad': ('joelho_dir', 'tornozelo_dir')}
FINO = {'mulher': 0.87, 'lagarta': 0.87, 'cascob': 0.87}
CORES = {'m_atadura': '#d9caa8', 'm_sangue': '#9c4a3a', 'm_pau': '#8e5c34', 'm_couro': '#5c3a26', 'm_ferro': '#75797c', 'm_lata': '#93806a', 'm_ferrugem': '#9a5230', 'm_escuro': '#33302f',
         'm_aco': '#8f9aa2', 'm_latao': '#c49a4a', 'm_branco': '#e9e4d8', 'm_ouro': '#dcb252', 'm_luz': '#7fd8d0'}


# ---------- as peças ----------
# j: a junta (cotovelo ou joelho); p: a ponta (punho ou tornozelo)
def faixas(j, raio, mat='m_atadura', z0=-0.5, n=4, passo=2.1):
    for k in range(n):
        anel('fx%d' % k, raio, 0.95, (0, 0, z0 + k * passo), mat, j, rot=(r(9 * (-1) ** k), r(5 * (-1) ** k), 0))


def braco_coto(j, p):
    bola('b', 4.7, (0, 0, 0.4), 'm_atadura', j, esc=(1, 1, 1.15)); faixas(j, 4.6); bola('s', 1.9, (0.6, -2.2, -3.4), 'm_sangue', j, esc=(1, 0.8, 0.7))


def braco_pau(j, p):      # o gancho: copo de couro, haste e ferro curvo
    tubo('copo', 5.2, 3.6, 12, (0, 0, 4), 'm_couro', j, lados=16); faixas(j, 4.8, 'm_atadura', 2, 2, 2.6)
    tubo('haste', 1.8, 1.8, 12, (0, 0, -7), 'm_pau', j, lados=10); anel('ar', 2.6, 0.9, (0, 0, -18.4), 'm_ferro', j)
    fio('g', [(0, 0, 1), (0, 0, -3), (0, -3.4, -6.4), (0, -7.4, -5.2), (0, -8.6, -1.4)], 1.35, 'm_ferro', p)


def dedos(p, a, b, raio=1.15):
    for i in range(4):
        y = -2.7 + i * 1.8
        tubo('d%d' % i, raio, raio, 3.4, (0, y, -6.4), a, p, lados=8); tubo('e%d' % i, raio - 0.1, raio - 0.3, 3.3, (0, y, -9.3), b, p, lados=8)
    tubo('pol', raio + 0.1, raio - 0.2, 5.4, (0.9, -3.9, -2.4), a, p, lados=8, rot=(r(24), 0, 0))


def braco_sucata(j, p):   # cano, lata amassada, mola de carro e parafuso que não combina
    anel('enc', 5.3, 1.3, (0, 0, 4.4), 'm_couro', j); tubo('cot', 4.2, 4.2, 9, (-4.5, 0, 0), 'm_ferrugem', j, rot=(0, r(-90), 0), lados=12)
    tubo('cano', 2.0, 2.0, 21, (0, 0, 0), 'm_ferro', j, lados=10); caixa('lata', (8.2, 7.4, 9.5), (0.4, 0.3, -8.6), 'm_lata', j, 1.4, rot=(0, r(5), r(12)))
    for k in range(4):
        anel('mola%d' % k, 2.9, 0.75, (0, 0, -14.6 - k * 1.7), 'm_ferro', j)
    fio('fio', [(-3.6, 2, 3), (-5.8, 2.4, -6), (-3, 2, -16), (-1, 1, -20)], 0.8, 'm_ferrugem', j)
    caixa('palma', (4.2, 7.2, 6.4), (0, -0.4, -3.4), 'm_ferrugem', p, 0.8); dedos(p, 'm_ferro', 'm_lata')


def braco_oficina(j, p):  # aço escovado, pistão dos dois lados e anéis de latão
    anel('enc', 5.5, 1.5, (0, 0, 4.8), 'm_latao', j); tubo('cot', 4.7, 4.7, 9.4, (-4.7, 0, 0), 'm_aco', j, rot=(0, r(-90), 0), lados=18); tubo('cotp', 1.7, 1.7, 11, (-5.5, 0, 0), 'm_latao', j, rot=(0, r(-90), 0), lados=10)
    tubo('ante', 5.3, 3.9, 16, (0, 0, -3.2), 'm_aco', j, lados=20); tubo('nucleo', 2.6, 2.6, 21, (0, 0, 0), 'm_escuro', j, lados=12)
    for s in (-1, 1):
        caixa('ch%d' % s, (1.8, 6, 11), (4.6 * s, 0, -10.2), 'm_escuro', j, 0.8); tubo('pis%d' % s, 0.95, 0.95, 15, (2.8 * s, -4, -3.4), 'm_latao', j, lados=8)
    anel('pa', 3.8, 1.0, (0, 0, -19.6), 'm_latao', j); caixa('palma', (4.4, 7.4, 6.8), (0, -0.4, -3.4), 'm_aco', p, 1.0); dedos(p, 'm_escuro', 'm_aco')


def braco_arca(j, p):     # porcelana branca com fio de ouro, fina como um braço, e a luz fria na junta
    bola('cot', 4.5, (0, 0, 0), 'm_ouro', j); anel('enc', 4.9, 1.1, (0, 0, 4.4), 'm_branco', j); tubo('luz', 1.9, 1.9, 9.8, (-4.9, 0, 0), 'm_luz', j, rot=(0, r(-90), 0), lados=12)
    tubo('ante', 4.7, 3.1, 17.5, (0, 0, -2.6), 'm_branco', j, lados=22)
    for z, k in ((-7.4, 4.5), (-16.4, 3.5)):
        anel('ou%d' % z, k, 0.6, (0, 0, z), 'm_ouro', j)
    for s in (-1, 1):
        fio('fi%d' % s, [(4.5 * s, -0.6, -4), (4.1 * s, -1.2, -11), (3.1 * s, -0.4, -19)], 0.5, 'm_ouro', j)
    bola('pul', 2.9, (0, 0, -0.4), 'm_ouro', p); caixa('palma', (3.8, 6.9, 6.4), (0, -0.4, -3.6), 'm_branco', p, 1.5); dedos(p, 'm_branco', 'm_ouro', 1.0)


def perna_coto(j, p):
    bola('b', 6.1, (0, 0, 0.6), 'm_atadura', j, esc=(1, 1, 1.1)); faixas(j, 6.0, z0=-1); bola('s', 2.3, (0.5, -3, -4.4), 'm_sangue', j, esc=(1, 0.8, 0.7))


def perna_pau(j, p):
    C_ = F.CANELA
    tubo('copo', 7.0, 4.6, 12, (0, 0, 3.4), 'm_couro', j, lados=18); anel('bor', 6.9, 1.0, (0, 0, 3.4), 'm_atadura', j)
    tubo('pau', 2.9, 2.1, C_ + 1, (0, 0, -7), 'm_pau', j, lados=12); anel('af', 3.5, 0.9, (0, 0, -9.4), 'm_ferro', j); tubo('pont', 2.8, 3.1, 3.6, (0, 0, -C_ - 5.4), 'm_ferro', j, lados=12)


def pe(p, a, b, largo=9.8):
    caixa('pe', (largo, 13, 5), (0, -2.6, -6.4), a, p, 1.6); caixa('pec', (largo - 1.6, 9, 2.8), (0, -4, -3.6), b, p, 1, rot=(r(14), 0, 0)); caixa('cal', (6, 4, 4.6), (0, 5.2, -6.6), b, p, 1)
    for s in (-1, 1):
        caixa('dp%d' % s, (largo * 0.47, 6, 4), (largo * 0.265 * s, -11.2, -7), b, p, 1.2)


def perna_sucata(j, p):
    C_ = F.CANELA
    anel('enc', 6.7, 1.5, (0, 0, 4.4), 'm_couro', j); tubo('jo', 5.0, 5.0, 11, (-5.5, 0, 0), 'm_ferrugem', j, rot=(0, r(-90), 0), lados=12)
    tubo('cano', 2.5, 2.5, C_, (0, 0, 0), 'm_ferro', j, lados=10); caixa('lata', (9.6, 8.8, 13), (0.3, 0.4, -11), 'm_lata', j, 1.5, rot=(0, r(-4), r(-10)))
    for k in range(5):
        anel('mola%d' % k, 3.7, 0.85, (0, 0, -19.4 - k * 2.0), 'm_ferro', j)
    fio('fio', [(4, 3.4, 2), (6.2, 4, -9), (4, 3, -22), (1, 2, -31)], 0.9, 'm_ferrugem', j); pe(p, 'm_ferrugem', 'm_lata')


def perna_oficina(j, p):
    C_ = F.CANELA
    anel('enc', 6.8, 1.6, (0, 0, 4.8), 'm_latao', j); tubo('jo', 5.5, 5.5, 11, (-5.5, 0, 0), 'm_aco', j, rot=(0, r(-90), 0), lados=18); tubo('jp', 2.2, 2.2, 13, (-6.5, 0, 0), 'm_latao', j, rot=(0, r(-90), 0), lados=10)
    tubo('nuc', 3.1, 3.1, C_, (0, 0, 0), 'm_escuro', j, lados=12); tubo('can', 5.9, 4.7, C_ - 12, (0, 0, -5), 'm_aco', j, lados=20); caixa('ch', (7, 2.4, 17), (0, -4.6, -15), 'm_escuro', j, 1.2)
    for s in (-1, 1):
        tubo('mo%d' % s, 1.0, 1.0, 14, (3.8 * s, 1.6, -20), 'm_latao', j, lados=8)
    bola('to', 4, (0, 0, -0.6), 'm_escuro', p); pe(p, 'm_aco', 'm_escuro')


def perna_arca(j, p):
    C_ = F.CANELA
    bola('jo', 5.6, (0, 0, 0), 'm_ouro', j); anel('enc', 6.1, 1.2, (0, 0, 4.6), 'm_branco', j); tubo('luz', 2.3, 2.3, 12, (-6, 0, 0), 'm_luz', j, rot=(0, r(-90), 0), lados=12)
    tubo('can', 5.7, 3.3, C_ - 2, (0, 0, -3), 'm_branco', j, lados=22); bola('pant', 4.7, (0, 1.5, -10), 'm_branco', j, esc=(1, 0.95, 1.8))
    for z, k in ((-9, 5.3), (-27, 3.9)):
        anel('ou%d' % z, k, 0.65, (0, 0.4, z), 'm_ouro', j)
    for s in (-1, 1):
        fio('fi%d' % s, [(5.4 * s, -0.6, -4), (4.7 * s, -1, -15), (3.5 * s, -0.4, -30)], 0.55, 'm_ouro', j)
    bola('to', 3.5, (0, 0, -0.6), 'm_ouro', p); pe(p, 'm_branco', 'm_ouro', 8.8)


NIVEIS = ['coto', 'pau', 'sucata', 'oficina', 'arca']
FAZ = {a + '_' + n: globals()[a + '_' + n] for a in ('braco', 'perna') for n in NIVEIS}


def cores():
    F.COR.update(CORES); F.METAL.update({'m_ferro', 'm_lata', 'm_ferrugem', 'm_aco', 'm_latao', 'm_ouro', 'm_escuro'}); F.SEM_TONS.update({'m_luz'}); F.refaz_paleta()


def raca_de(corpo):
    c = H.DO_CORPO.get(corpo, corpo); return {'andarilho': 'humano'}.get(c, c)


def prepara(corpo, qs, pose, fam):
    """O boneco do corpo pedido, na cena, com todas as poses da família."""
    import ferido as FE
    import rasteja as RA
    base = raca_de(corpo)
    C.limpa_cores(base); F.COR.update({k: v for k, v in H.CORES[corpo].items() if k not in F.COR}); cores(); F.QUADROS, F.pose = qs, pose
    J = {}; G('base'); H.CORPOS[corpo](J); F.animar(J)
    if 'cauda' in J:
        for i, q in enumerate(qs):
            if fam == 'ferido':
                FE.cauda(J, q)
            elif fam == 'rasteja':
                RA.cauda(J, q)
            else:
                a = math.sin(2 * math.pi * (int(q[-1]) - 1) / 8) if q[:5] in ('passo', 'corre') else 0
                J['cauda'].rotation_euler = (r(-138 + (10 if q.startswith('corre') else 0)), 0, r(13 * a))
            J['cauda'].keyframe_insert('rotation_euler', frame=i + 1)
    F.cena(); N.adensa(H.QUADRO)
    return J


def familias(corpo):
    import rasteja as RA
    os.environ.pop('RASTEJA', None)
    return C.familias(raca_de(corpo)) + [('rasteja', RA.QUADROS, RA.pose)]


def chave_de(fam, qs, q, li):
    """Em que folha do jogo este quadro está, e em que lugar dela: '_manca|0,3'."""
    import ferido as FE
    suf, col = '_' + fam if fam else '', qs.index(q)
    if fam == 'ferido':
        g = FE.GRUPO[q[:-1]]; suf = '_' + g; col -= min(k for k, z in enumerate(qs) if FE.GRUPO[z[:-1]] == g)
    return '%s|%d,%d' % (suf, li, col)


# ---------- o corte ----------
SO_Q = os.environ.get('SO_Q', '').split(',') if os.environ.get('SO_Q') else None      # só para conferir: estes quadros
RAIO = 18     # a roupa passa um pouco do corpo (a bota, bastante): até esta distância ela vai junto com o membro


def perto(a, r_):
    """Para cada ponto, o valor do ponto marcado (a >= 0) mais perto, até r_ pontos de distância; -1 se não há."""
    d, (iy, ix) = distance_transform_edt(a < 0, return_indices=True)
    return np.where(d <= r_, a[iy, ix], -1)


def corte_do_quadro(cheio, sem, ossos, rabo=()):
    """cheio e sem: o lugar de cada ponto do corpo (x, y, z, osso), inteiro e sem o membro. Devolve (x0, y0, mapa RGBA)."""
    h, w = cheio.shape[:2]
    bo = np.pad(cheio[..., 3], RAIO + 1, constant_values=-1).astype(int)
    S = np.pad(sem, ((RAIO + 1,) * 2, (RAIO + 1,) * 2, (0, 0)), constant_values=-1)
    dono = perto(bo, RAIO)
    tira = np.isin(dono, ossos)
    if not tira.any():
        return None
    L = np.pad(cheio, ((RAIO + 1,) * 2, (RAIO + 1,) * 2, (0, 0)), constant_values=-1)
    ys, xs = np.nonzero(tira)
    # de onde copiar: o corpo que se vê, longe da beirada do membro (ali o desenho tem a linha escura e a sombra dele)
    livre = (bo >= 0) & ~np.isin(bo, ossos); fica = livre & (distance_transform_edt(~np.isin(bo, ossos)) > 5)
    if fica.sum() < 40:
        fica = livre
    fy, fx = np.nonzero(fica)
    out = np.zeros((*tira.shape, 4), np.uint8); out[ys, xs] = (128, 128, 255, 255)
    at = S[ys, xs]; ok = at[:, 3] >= 0
    if ok.any() and len(fy):
        py, px, A = ys[ok], xs[ok], at[ok]; B = L[fy, fx]
        for i in range(0, len(py), 256):
            a = A[i:i + 256]
            d3 = np.sqrt(((a[:, None, :3] - B[None, :, :3]) ** 2).sum(-1)) * 2 + np.where(a[:, None, 3] == B[None, :, 3], 0, 40)
            if rabo:      # o rabo só copia do rabo que está à mostra: a raiz fica debaixo da camisa e traria a cor dela
                d3 = np.where(np.isin(a[:, None, 3], rabo), np.where(np.isin(B[None, :, 3], rabo[1:]), 0, 1e3), d3 + np.where(np.isin(B[None, :, 3], rabo), 1e3, 0))
            d2 = np.hypot(py[i:i + 256, None] - fy[None], (px[i:i + 256, None] - fx[None]) * 1.0)
            k = (d3 + d2 * 0.6 + np.where(d2 > 120, 1e6, 0)).argmin(1)
            out[py[i:i + 256], px[i:i + 256]] = np.stack([fx[k] - px[i:i + 256] + 128, fy[k] - py[i:i + 256] + 128, np.zeros(len(k), int), np.full(len(k), 255)], -1).astype(np.uint8)
    yy, xx = np.nonzero(out[..., 3]); a, b = yy.min(), xx.min()
    return b - RAIO - 1, a - RAIO - 1, out[a:yy.max() + 1, b:xx.max() + 1]


def junta_folha(pecas, saida, extra=None, larg=1024):
    """pecas: {quadro: (chave do desenho, x, y, imagem)}; desenhos iguais entram uma vez."""
    dif = {}
    for k, (ch, _, _, im) in pecas.items():
        dif.setdefault(ch, im)
    x = y = alto = 0; pos = {}
    larg = max(larg, max(p.shape[1] for p in dif.values()) + 1)
    for ch, p in sorted(dif.items(), key=lambda t: -t[1].shape[0]):
        h, w = p.shape[:2]
        if x + w > larg:
            x, y, alto = 0, y + alto + 1, 0
        pos[ch] = (x, y, w, h); x, alto = x + w + 1, max(alto, h)
    a = np.zeros((y + alto, larg, 4), np.uint8)
    for ch, (ax, ay, w, h) in pos.items():
        a[ay:ay + h, ax:ax + w] = dif[ch]
    C.salva_png(a, saida + '.png')
    with open(saida + '.json', 'w') as f:
        json.dump({'quadros': {k: [*pos[ch], int(fx), int(fy)] for k, (ch, fx, fy, _) in pecas.items()}, **(extra or {})}, f, separators=(',', ':'))
    print('salvo:', os.path.basename(saida), a.shape, len(dif), os.path.getsize(saida + '.png') // 1024, 'KB', flush=True)


def marca(malhas, nomes):
    """Escreve em cada ponto da malha onde ele fica no osso (x, y, z + 1000 por osso)."""
    for o in malhas:
        n = nomes.index(o.parent.name); co = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        mb = np.array(o.matrix_parent_inverse @ o.matrix_basis, np.float32); co = co @ mb[:3, :3].T + mb[:3, 3] + 500; co[:, 2] += 1000 * n
        o.data.attributes.new('lugar', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', co.ravel())


def lugar(arq):
    """Um desenho só, que diz de cada ponto: (x, y, z no osso, qual osso); osso -1: nada."""
    bpy.context.scene.render.filepath = arq; bpy.ops.render.render(write_still=True)
    i = bpy.data.images.load(arq, check_existing=False); w, h = i.size
    a = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); a = a.reshape(h, w, 4)[::-1]; S = F.SS
    b = a.reshape(h // S, S, w // S, S, 4).swapaxes(1, 2).reshape(h // S, w // S, S * S, 4); k = (b[..., 3] > 0.5).argmax(-1); p = np.take_along_axis(b, k[..., None, None], 2)[:, :, 0]
    ok = (b[..., 3] > 0.5).sum(-1) >= 2; osso = np.floor(p[..., 2] / 1000)
    return np.stack([p[..., 0] - 500, p[..., 1] - 500, p[..., 2] - osso * 1000 - 500, np.where(ok, osso, -1)], -1)


def distancia(l, mats):
    """A distância até a câmera de cada ponto (1e9: nada); o contorno, um ponto para fora, usa a do vizinho."""
    z = np.full(l.shape[:2], 1e9, np.float32)
    for n, m in enumerate(mats):
        e = l[..., 3] == n
        if e.any():
            z[e] = -(l[e][:, :3] @ m[2, :3] + m[2, 3])
    v = z.copy()
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        v = np.minimum(v, np.where(z < 1e8, 1e9, np.roll(z, (dy, dx), (0, 1))))
    return v


def corte(corpo, so=None):
    F.AMOSTRAS[0], F.SS = 1, 2
    tmp = os.path.join(tempfile.mkdtemp(prefix='rahal_corte_'), 'x.exr'); folhas = {k: {} for k in CORTES}; fundos = {}
    for fam, qs, pose in familias(corpo):
        if so and fam not in so:
            continue
        J = prepara(corpo, qs, pose, fam); sc = bpy.context.scene
        malhas = N.funde([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials], lambda o: ())
        nomes = sorted({o.parent.name for o in malhas}); marca(malhas, nomes); mat = material_lugar(); base = [n.split('.')[0] for n in nomes]
        for o in malhas:
            o.data.materials[0] = mat
        im = sc.render.image_settings; sc.cycles.samples = 1; sc.render.use_persistent_data = True; sc.render.threads_mode, sc.render.threads = 'FIXED', 1
        im.file_format, im.color_depth = 'OPEN_EXR', '32'
        esconde = lambda ossos: [setattr(o, 'hide_render', o.parent.name.split('.')[0] in ossos) for o in malhas]
        dado = {}
        for passa, ossos in (('tudo', ()), ('a', CORTES['braco'] + CORTES['pernae']), ('b', CORTES['pernad'])):      # cada passada com a cena parada: nada é recalculado à toa
            esconde(ossos)
            for li, (dn, ang) in enumerate(F.DIRS):
                for q in qs:
                    if q == 'caido' and li or SO_Q and q not in SO_Q:
                        continue
                    N.posiciona(J, q, ang); F.recorte(malhas); l = lugar(tmp); k = (q, li)
                    if passa == 'tudo':
                        ci = sc.camera.matrix_world.inverted(); mats = [np.array(ci @ bpy.data.objects[n].matrix_world, np.float32) for n in nomes]
                        ys, xs = np.nonzero(l[..., 3] >= 0); cx = (max(0, ys.min() - 2), ys.max() + 3, max(0, xs.min() - 2), xs.max() + 3)
                        dado[k] = (l[cx[0]:cx[1], cx[2]:cx[3]], cx, mats); continue
                    cheio, (y0, y1, x0, x1), mats = dado[k]; l = l[y0:y1, x0:x1]; z0 = distancia(cheio, mats); z = distancia(l, mats)
                    for nome in (('braco', 'pernae') if passa == 'a' else ('pernad',)):
                        meus = [n for n, v in enumerate(base) if v in CORTES[nome]]; sem = l; zs = z
                        if passa == 'a':      # o outro membro, que esta passada também escondeu, volta
                            outro = [n for n, v in enumerate(base) if v in CORTES['pernae' if nome == 'braco' else 'braco']]; v = np.isin(cheio[..., 3], outro)
                            sem = np.where(v[..., None], cheio, l); zs = np.where(v, z0, z)
                        c = corte_do_quadro(cheio, sem, meus, [n for n, v in enumerate(base) if v.startswith('cauda')])
                        if c is not None:
                            folhas[nome][chave_de(fam, qs, q, li)] = (c[2].tobytes() + str(c[2].shape).encode(), c[0] + x0, c[1] + y0, c[2])
                        kk = '%s|%s|%d|%s' % (fam, q, li, nome); fundos[kk] = np.where(zs < 1e8, zs, 0).astype(np.float16); fundos[kk + 'x'] = np.array([x0, y0], np.int32)
        im.file_format = 'PNG'; im.color_depth = '8'
        print(corpo, fam, 'pronto', flush=True)
    np.savez_compressed(os.path.join(C.MAPAS, 'sem_%s%s.npz' % (corpo, '_' + (so[0] or 'base') if so else '')), **fundos)
    for nome, p in folhas.items():
        junta_folha(p, os.path.join(os.environ.get('PREVIA', SAIDA), '%s_corte_%s' % (corpo, nome)))


# ---------- as peças, desenhadas uma vez por inclinação ----------
def onde(o):
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; p = world_to_camera_view(sc, sc.camera, o.matrix_world.translation)
    return p.x * F.FW, (1 - p.y) * F.FH, p.z


def quadros(corpo):
    out = []
    for fam, qs, pose in familias(corpo):
        J = prepara(corpo, qs, pose, fam)
        for li, (dn, ang) in enumerate(F.DIRS):
            for q in qs:
                if q == 'caido' and li or SO_Q and q not in SO_Q:
                    continue
                N.posiciona(J, q, ang); bpy.context.view_layer.update()
                t = dict(fam=fam, q=q, li=li, k=chave_de(fam, qs, q, li))
                for nome, (j, p) in CORTES.items():
                    t[nome] = (J[j].matrix_world.to_quaternion().copy(), J[p].matrix_basis.to_quaternion().copy(), onde(J[j]))
                t['mu'] = {l: (J['punho_' + l].matrix_world @ Vector((0, 0, -4)), J['ombro_' + l].matrix_world.translation.copy()) for l in ('esq', 'dir')}
                out.append(t)
    return out


def ang2(a, b):
    return 2 * math.degrees(math.acos(min(1, abs(a.dot(b)))))


def cena_solta(raca):
    from bpy_extras.object_utils import world_to_camera_view  # noqa: F401
    C.limpa_cores(raca); cores(); F.cena(); N.adensa((200, 200, 100, 120)); G('base')
    cam = bpy.context.scene.camera; bpy.context.view_layer.update()
    j = vazio('j', (0, 0, 0)); j.rotation_mode = 'QUATERNION'; j.location = cam.matrix_world @ Vector((0, 0, -F.CAM_D)); bpy.context.view_layer.update()
    return j


def fundos_de(corpo):
    f = {}
    for n in sorted(os.listdir(C.MAPAS)):
        if n.startswith('sem_%s' % corpo) and n[4 + len(corpo)] in '._':
            f.update(np.load(os.path.join(C.MAPAS, n)))
    return f


def pecas(corpos, lista=None):
    """Os corpos da mesma largura usam os mesmos desenhos: cada inclinação é desenhada uma vez só."""
    F.AMOSTRAS[0], F.SS = 11, 2
    dados = {c: (quadros(c), fundos_de(c)) for c in corpos}; fora = os.environ.get('PREVIA', SAIDA)
    tmp = os.path.join(tempfile.mkdtemp(prefix='rahal_peca_'), 'x')
    for nome in lista or [*FAZ, 'muleta']:
        if nome == 'muleta':
            for c in corpos:
                muletas(c, *dados[c], 'humano', tmp)
            continue
        parte = nome.split('_')[0]; lados = ['braco'] if parte == 'braco' else ['pernae', 'pernad']; k = FINO.get(corpos[0], 1)
        j = cena_solta('humano'); p = vazio('p', (0, 0, -(21 if parte == 'braco' else F.CANELA)), j); p.rotation_mode = 'QUATERNION'
        FAZ[nome](j, p); ox, oy, oz = onde(j)
        for o in bpy.data.objects:
            if o.type in ('MESH', 'CURVE') and o.parent in (j, p):
                o.matrix_basis = Matrix.Diagonal((k, k, 1, 1)) @ o.matrix_basis
        ms = N.funde([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials])
        duro = nome.endswith('coto') or nome == 'perna_pau'      # a ponta não conta
        reps, feitos = [], []
        for c in corpos:
            qs, fundos = dados[c]
            for lado in lados:
                folha = {}
                for t in qs:
                    qa, qb, (x, y, z) = t[lado]; longe = [ang2(a, qa) + (0 if duro else ang2(b, qb)) for a, b in reps]; i = int(np.argmin(longe)) if longe else None
                    if i is None or longe[i] > 4.5:
                        i = len(reps); reps.append((qa, qb)); j.rotation_quaternion, p.rotation_quaternion = qa, qb
                        feitos.append(C.tira(ms, tmp))
                    poe(folha, t, lado, i, feitos[i], round(x - ox), round(y - oy), z - oz, fundos)
                junta_folha(folha, os.path.join(fora, '%s_%s_%s' % (c, nome.split('_')[1], lado)), larg=512)
        print(nome, len(reps), 'inclinações', flush=True)


def poe(folha, t, lado, i, im, dx, dy, dz, fundos, margem=1.2):
    if im is None:
        return
    x0, y0, px, z = im; fx, fy, ch = x0 + dx, y0 + dy, (i,); k = '%s|%s|%d|%s' % (t['fam'], t['q'], t['li'], lado)
    if k in fundos:
        bz, (bx, by) = fundos[k].astype(np.float32), fundos[k + 'x']; h, w = z.shape; m = np.full((h, w), 1e9, np.float32)
        ya, yb, xa, xb = max(fy, by), min(fy + h, by + bz.shape[0]), max(fx, bx), min(fx + w, bx + bz.shape[1])
        if yb > ya and xb > xa:
            m[ya - fy:yb - fy, xa - fx:xb - fx] = bz[ya - by:yb - by, xa - bx:xb - bx]; m[m == 0] = 1e9
            esc = (m < z + dz - margem) & (px[..., 3] > 0)
            if esc.any():
                px = px.copy(); px[esc] = 0; ys, xs = np.nonzero(px[..., 3])
                if not len(xs):
                    return
                a, b = ys.min(), xs.min(); px = px[a:ys.max() + 1, b:xs.max() + 1]; fx, fy = fx + b, fy + a; ch = (i, px.tobytes())
    folha[t['k']] = (ch, fx, fy, px)


def muletas(corpo, qs, fundos, raca, tmp):
    """Do chão até debaixo do braço, passando pela mão. Não entra em rolamento, queda, carga nem nos gestos de cavar."""
    C.limpa_cores(raca); cores(); F.cena(); N.adensa(H.QUADRO); G('base')
    m = vazio('m', (0, 0, 0)); m.rotation_mode = 'QUATERNION'
    for s in (-1, 1):      # duas hastes que se abrem perto do apoio, como galho rachado
        fio('h%d' % s, [(0, 0, 0), (0.3 * s, 0, 30), (2.6 * s, 0, 52), (3.4 * s, 0, 84)], 1.15, 'm_pau', m)
    tubo('pe', 1.9, 1.9, 34, (0, 0, 34), 'm_pau', m, lados=10); tubo('bo', 2.4, 2.6, 3.4, (0, 0, 3.2), 'm_couro', m, lados=10)
    caixa('ap', (13, 5, 4), (0, 0, 85.4), 'm_atadura', m, 1.6); caixa('pg', (7.4, 2.6, 2.6), (0, 0, 54), 'm_pau', m, 0.8)
    for z in (36, 40, 60):
        anel('am%d' % z, 2.6 if z < 50 else 3.6, 0.8, (0, 0, z), 'm_couro', m)
    ms = N.funde([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials])
    for l, lado in (('esq', 'e'), ('dir', 'd')):
        folha = {}; reps = {}
        for t in qs:
            if t['q'][:4] in ('rola', 'caid', 'carr', 'ergu', 'cava', 'pica', 'terr', 'rast', 'leva', 'arco', 'mont'):
                continue
            mao, om = t['mu'][l]; a = r(F.DIRS[t['li']][1]); fora = Vector((math.cos(a), math.sin(a), 0)) * (1 if l == 'dir' else -1)
            chao = Vector((mao.x, mao.y, 0)) + fora * 3; topo = om + fora * 3 - Vector((0, 0, 6)); d = mao + fora * 1.5 - chao
            d = (d.normalized() + (topo - chao).normalized()).normalized(); comp = min(1.18, max(0.62, (topo.z) / 86))
            quat = (Matrix.Rotation(a, 4, 'Z').to_quaternion()); quat = Vector((0, 0, 1)).rotation_difference(d) @ quat
            m.location, m.rotation_quaternion, m.scale = chao, quat, (1, 1, comp); bpy.context.view_layer.update()
            ch = (round(comp, 2), *(round(v, 2) for v in quat)); x, y, z = onde(m)
            if ch not in reps:
                reps[ch] = (len(reps), C.tira(ms, tmp), x, y, z)
            i, im, x0, y0, z0 = reps[ch]
            perna = 'pernae' if l == 'esq' else 'pernad'      # a perna que falta costuma ser a do mesmo lado; o resto do corpo é igual
            poe(folha, t, perna, i, im, round(x - x0), round(y - y0), z - z0, fundos)
        junta_folha(folha, os.path.join(os.environ.get('PREVIA', SAIDA), '%s_muleta_%s' % (corpo, lado)), larg=512)


def ver(nome, saida):
    F.AMOSTRAS[0], F.SS = 16, 2
    parte = nome.split('_')[0]; j = cena_solta('humano'); p = vazio('p', (0, 0, -(21 if parte == 'braco' else F.CANELA)), j); FAZ[nome](j, p)
    ms = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials]; l = []
    for z in (0, 45, 90, 180):
        j.rotation_quaternion = Matrix.Rotation(r(z), 4, 'Z').to_quaternion(); l.append(C.tira(ms, saida + '_t')[2])
    out = np.zeros((max(i.shape[0] for i in l), sum(i.shape[1] + 6 for i in l), 4), np.uint8); x = 0
    for i in l:
        out[:i.shape[0], x:x + i.shape[1]] = i; x += i.shape[1] + 6
    C.Image.fromarray(out).save(saida)


if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True); modo, quem, resto = sys.argv[1], sys.argv[2], sys.argv[3:]
    if modo == 'corte':
        corte(quem, resto or None)
    elif modo == 'pecas':
        pecas(quem.split(','), resto or None)
    else:
        for n in (FAZ if quem == 'todas' else quem.split(',')):
            ver(n, resto[0] + n + '.png')
