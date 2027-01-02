"""O índice das peças da criação de personagem: quais folhas existem, as cores de cada peça e onde cai a mão. Rode depois de desenhar.
    python3 cara_indice.py"""
import glob
import json
import os

import cara as C
from cara import F

C.limpa_cores('humano')
base = {r: json.load(open(os.path.join(C.H.SAIDA, n + '.json')))['paleta'] for r, n in (('humano', 'andarilho'), ('escamado', 'escamado'), ('casco', 'casco'))}
hexa = lambda l: ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in l]
pal = {}
for r in base:
    C.limpa_cores(r)
    for i, n in enumerate(F.NOMES):
        if n in C.EXTRA:
            pal[n] = hexa(F.PALETA[i])
corpo = base      # as cores dos materiais de cada raça, para o retrato
folhas = sorted(os.path.basename(p)[:-4] for p in glob.glob(C.SAIDA + '/*.png') if not os.path.basename(p).startswith('retrato_'))
maos = {k: json.load(open(p)) for k, p in ((k, '%s/maos_%s.json' % (C.SAIDA, r)) for k, r in (('andarilho', 'humano'), ('escamado', 'escamado'), ('casco', 'casco'))) if os.path.exists(p)}
json.dump(dict(paleta=pal, corpo=corpo, folhas=folhas, maos=maos), open(C.SAIDA + '/indice.json', 'w'), separators=(',', ':'))
for r in base:      # duas peças com a mesma cor se pintariam juntas
    visto = {}
    for n, c in {**base[r], **pal}.items():
        for k in c:
            if k in visto and visto[k] != n and n in pal:
                print('cor repetida em', r, n, visto[k], k)
            visto.setdefault(k, n)
print(len(folhas), 'folhas', list(pal))
