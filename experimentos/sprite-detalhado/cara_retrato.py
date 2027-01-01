"""O retrato do menu: as mesmas peças da cabeça e do corpo (e as roupas), grandes e de perto, todas num papel só.
    python3 cara.py retrato humano            -> cara/retrato_humano.png e .json"""
import json
import math
import os
import sys
import tempfile

import cara as C
import cara_marcas as MA
import roupas2
import roupas3
from cara import F, G, H, N, bpy, np
from cara_mapas import le_lugar, marca_lugar, material_lugar
from PIL import Image

DUPLA = {'humano': ('homem', 'mulher'), 'escamado': ('lagarto', 'lagarta'), 'casco': ('cascoa', 'cascob')}
ROUPAS = ['camisa', 'colete', 'jaqueta', 'placas', 'tunica', 'sobretudo', 'mochila']


def main(raca, so):
    F.AMOSTRAS[0], F.SS = 16, 2
    if raca == 'casco':      # antena e pluma sobem muito: o papel é mais alto
        C.RETRATO = (70, 84, 35, 172)
    N.D = 5
    tmp = os.path.join(tempfile.mkdtemp(prefix='rahal_retr_'), 'x'); pecas = {}
    base = {'humano': 'andarilho'}.get(raca, raca)
    novas = [c for c in (*roupas2.NOVAS, *roupas3.NOVAS)]
    todas = list(C.pecas(raca)); q = 7      # aos poucos: o Blender fica cada vez mais lento com muita peça na mesma cena
    levas = [(DUPLA[raca][1], [], False), (DUPLA[raca][0], ['rosto1'], True)] + [(DUPLA[raca][0], ['rosto1'] + [p for p in todas[i:i + q] if p != 'rosto1'], False) for i in range(0, len(todas), q)]
    troca = next((a[8:].split(',') for a in sys.argv if a.startswith('--troca=')), None)      # refaz só estas peças ('marcas': todas as marcas)
    if troca:
        velho = json.load(open(os.path.join(C.SAIDA, 'retrato_' + raca + '.json'))); desce = C.RETRATO[1] * 5 - velho['tam'][1]; velho = velho['pecas']; im = np.array(Image.open(os.path.join(C.SAIDA, 'retrato_' + raca + '.png')).convert('RGBA'))
        so = {DUPLA[raca][0], DUPLA[raca][1], 'rosto1'} if 'marcas' in troca else set()
        pecas.update({k: (fx, fy + desce, im[y:y + h, x:x + w].copy()) for k, (x, y, w, h, fx, fy) in velho.items() if k not in troca and k not in so and not ('_m_' in k and so)})
        levas = ([(DUPLA[raca][1], [], False)] if so else []) + [(DUPLA[raca][0], ['rosto1'] + [t for t in troca if t != 'marcas'], False)]
    for corpo, lista, veste in levas:
        n = corpo == DUPLA[raca][1]
        C.limpa_cores(raca); F.COR.update({c: v for c, v in roupas3.CORES.items() if c not in F.COR}); F.refaz_paleta()
        J = {}; G('base'); H.CORPOS[corpo](J); cab = J['cabeca']
        if veste:
            H.roupas(J, base); roupas2.veste(J, base, novas); roupas3.veste(J, base, novas)
        for p in lista:
            G('base'); C.monta(cab, raca, p)
        F.animar(J); F.cena(); F.enquadra(*C.RETRATO); N.adensa(C.RETRATO)
        pai = lambda o: o.parent.name.split('.')[0] if o.parent else ''
        malhas = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.data.materials]
        pano = lambda o: pai(o) == 'tronco' and not o.name.startswith(('pesco', 'pesc_', 'dorso', 'tendao', 'mang_')) or pai(o).startswith(('ombro', 'cotovelo', 'pelve', 'coxa'))
        malhas = N.funde(malhas, lambda o: (o.get('g', '') or 'base', ('sim',) if (o.get('g', '') or 'base') == 'base' and pano(o) else ()))
        N.posiciona(J, 'parado', 20); orig, hold = {o.name: o.data.materials[0] for o in malhas}, C.buraco(); g = lambda o: o.get('g', '') or 'base'

        def um(nome, quem, buracos, coberto=False):
            meus = []
            for o in malhas:
                fica = g(o) in buracos and not (coberto and o['cobre'])
                o.hide_render = not (g(o) in quem or fica); o.data.materials[0] = orig[o.name] if g(o) in quem else hold
                if g(o) in quem:
                    meus.append(o)
            if not meus:
                return None
            bpy.context.scene.render.use_border = False
            for q in ('luz', 'cor', 'prof'):
                F.render('%s_%s.png' % (tmp, q), q)
            im = F.pixelizar(tmp + '_luz.png', tmp + '_cor.png', tmp + '_prof.png'); ys, xs = np.nonzero(im[..., 3])
            if len(xs):
                a, b = int(ys.min()), int(xs.min()); pecas[nome] = (b, a, im[a:ys.max() + 1, b:xs.max() + 1].copy())
            return im, meus
        print('leva', lista, flush=True)

        def marcas(im, meus, quem, ossos):
            marca_lugar(meus); lug = le_lugar(meus, material_lugar(), tmp + '.exr'); T = MA.tabela(raca); tom, pele = MA.prepara(im, T)
            for nome, regras in MA.MARCAS[quem].items():
                r = MA.aparado(MA.pinta(lug, tom, pele, regras if ossos else {'cabeca': regras}, nome in MA.TUDO, T), 0, 0)
                if r:
                    pecas['%s_m_%s' % (quem, nome)] = r
        if corpo not in pecas:
            im, meus = um(corpo, {'base'}, set()); marcas(im, meus, corpo, True)
        for p in lista:
            if p in pecas:
                continue
            if p.startswith('rosto'):
                r = um(p, {p}, {'base'})
                if p == 'rosto1':
                    marcas(*r, raca, False)
            else:
                um(p, {p}, {'base', 'rosto1'})
        for p in dict.fromkeys(ROUPAS + novas) if veste else ():
            um('r_' + p, {p}, {'base', 'camisa'} if p in ('mochila', 'armacao', 'odre') else {'base'}, True)
    larg, x, y, alto, pos = 2048, 0, 0, 0, {}
    for k, (fx, fy, im) in sorted(pecas.items(), key=lambda t: -t[1][2].shape[0]):
        h, w = im.shape[:2]
        if x + w > larg:
            x, y, alto = 0, y + alto + 1, 0
        pos[k] = [x, y, w, h, fx, fy]; x, alto = x + w + 1, max(alto, h)
    a = np.zeros((y + alto, larg, 4), np.uint8)
    for k, (ax, ay, w, h, _, _) in pos.items():
        a[ay:ay + h, ax:ax + w] = pecas[k][2]
    b = os.path.join(C.SAIDA, 'retrato_' + raca); C.salva_png(a, b + '.png')
    with open(b + '.json', 'w') as f:
        json.dump({'pecas': pos, 'tam': [C.RETRATO[0] * 5, C.RETRATO[1] * 5]}, f, separators=(',', ':'))
    print('salvo:', b, a.shape, os.path.getsize(b + '.png') // 1024, 'KB', sorted(pos))
