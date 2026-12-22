"""Reparte a folha de quem luta em pedaços (andar, correr, golpe, estocada, pancada, arco e rolar), para o jogo só abrir
o que está usando: uma folha inteira ocupa uns 60 MB na memória, e a parte de andar, uns 13. Não desenha nada de novo.
    python3 repartir.py ../mvp-deserto/arte/gente/joca [outras...]     (sem o .png; quem já está repartido fica como está)
Com --espelha, guarda só cinco direções (para os bichos gigantes).
O JSON ganha 'grupos' (o pedaço de cada coluna) e os recortes passam a valer dentro da imagem do pedaço:
nome.png é o andar; nome_corre.png, nome_golpe.png etc. são os outros."""
import json
import os
import sys

import numpy as np
from PIL import Image


def grupo(c):
    if c.startswith('voa'):
        return 'voa'
    if c.startswith(('cauda', 'sob')):
        return 'golpe'
    if c.startswith('corre') or c in ('dano', 'bloqueio'):
        return 'corre'
    if c.startswith(('golpe', 'corteb', 'forte')):
        return 'golpe'
    for g in ('estoca', 'pancada', 'arco', 'rola'):
        if c.startswith(g):
            return g
    return ''


def reparte(saida):
    info = json.load(open(saida + '.json'))
    if 'grupos' in info or len(info['colunas']) <= 12:
        return False
    if '/bichos/' in saida:                               # bicho pequeno cabe inteiro; os dois gigantes têm três direções espelhadas
        faltam = {l for l in range(8)} - {int(k.split(',')[0]) for k in info['quadros']}
        if faltam:
            info['espelho'] = {str(l): 8 - l for l in sorted(faltam)}
        if np.prod(Image.open(saida + '.png').size) * 4e-6 < 14:
            json.dump(info, open(saida + '.json', 'w'), separators=(',', ':'))
            return False
    im = np.array(Image.open(saida + '.png').convert('RGBA'))
    gs = [grupo(c) for c in info['colunas']]
    novos = {}
    for g in dict.fromkeys(gs):
        qs = [(k, q) for k, q in info['quadros'].items() if gs[int(k.split(',')[1])] == g]
        qs.sort(key=lambda t: -t[1][3])
        larg, x, y, alto, pos = 2048, 0, 0, 0, {}
        for k, (_, _, w, h, _, _) in qs:
            if x + w > larg:
                x, y, alto = 0, y + alto + 1, 0
            pos[k] = (x, y)
            x, alto = x + w + 1, max(alto, h)
        folha = np.zeros((y + alto, larg, 4), np.uint8)
        for k, (sx, sy, w, h, dx, dy) in qs:
            ax, ay = pos[k]
            folha[ay:ay + h, ax:ax + w] = im[sy:sy + h, sx:sx + w]
            novos[k] = [ax, ay, w, h, dx, dy]
        novos_nome = saida + ('_' + g if g else '') + '.png'
        Image.fromarray(folha).save(novos_nome, optimize=True)
        print(os.path.basename(novos_nome), folha.shape, round(folha.nbytes / 1e6, 1), 'MB aberta', flush=True)
    info['quadros'], info['grupos'] = novos, gs
    with open(saida + '.json', 'w') as f:
        json.dump(info, f, separators=(',', ':'))
    return True


def espelha(saida):
    """Bicho grande já repartido: joga fora as três direções da esquerda (o jogo espelha as da direita) e arruma as folhas de novo."""
    info = json.load(open(saida + '.json'))
    if 'espelho' in info or 'grupos' not in info:
        return
    gs, fica = info['grupos'], {k: q for k, q in info['quadros'].items() if int(k.split(',')[0]) < 5}
    for g in dict.fromkeys(gs):
        nome = saida + ('_' + g if g else '') + '.png'
        im = np.array(Image.open(nome).convert('RGBA'))
        qs = sorted(((k, q) for k, q in fica.items() if gs[int(k.split(',')[1])] == g), key=lambda t: -t[1][3])
        x, y, alto, pos = 0, 0, 0, {}
        for k, (_, _, w, h, _, _) in qs:
            if x + w > 2048:
                x, y, alto = 0, y + alto + 1, 0
            pos[k] = (x, y)
            x, alto = x + w + 1, max(alto, h)
        folha = np.zeros((y + alto, 2048, 4), np.uint8)
        for k, (sx, sy, w, h, dx, dy) in qs:
            ax, ay = pos[k]
            folha[ay:ay + h, ax:ax + w] = im[sy:sy + h, sx:sx + w]
            fica[k] = [ax, ay, w, h, dx, dy]
        Image.fromarray(folha).save(nome, optimize=True)
        print(os.path.basename(nome), folha.shape, round(folha.nbytes / 1e6, 1), 'MB aberta', flush=True)
    info['quadros'], info['espelho'] = fica, {'5': 3, '6': 2, '7': 1}
    with open(saida + '.json', 'w') as f:
        json.dump(info, f, separators=(',', ':'))


if __name__ == '__main__':
    for s in sys.argv[1:]:
        if s.startswith('-'):
            continue
        reparte(s)
        if '--espelha' in sys.argv:
            espelha(s)
