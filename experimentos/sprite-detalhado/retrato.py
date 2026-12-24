"""O retrato do Sarko para as conversas, pintado por cima do retrato do Kesh (o outro Escamado do jogo): escamas azuladas, chifres no
lugar da crista (um quebrado), o olho cego com a cicatriz, a argola no pescoço e a camisa de carregador.
    python3 retrato.py saida.jpg"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
E = 3                                                     # pinta maior e reduz no fim


def curva(p, n=60):
    p = np.array(p, float)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]


def chifre(im, pts, r0, r1, g, quebrado=False):
    """Um chifre em anéis: escuro embaixo, claro em cima, com riscos de pincel."""
    c = curva(pts)
    d = ImageDraw.Draw(im)
    n = len(c)
    for i in range(n):
        k = i / (n - 1)
        r = r0 + (r1 - r0) * k ** 0.85
        a = c[min(i + 1, n - 1)] - c[max(i - 1, 0)]
        a = a / (np.hypot(*a) or 1)
        nx, ny = -a[1], a[0]
        if ny > 0:
            nx, ny = -nx, -ny                             # a normal que aponta para cima: o lado da luz
        anel = 0.80 + 0.20 * (np.sin(k * 40) > -0.55)
        for j in np.linspace(-1, 1, 25):
            luz = 0.34 + 0.62 * np.clip((j + 0.55) / 1.3, 0, 1) - (0.22 if j > 0.85 else 0)
            v = np.array([196, 158, 112]) * luz * anel * (0.9 + 0.2 * g.random())
            x, y = c[i][0] + nx * r * j, c[i][1] + ny * r * j
            q = max(1.2, r * 0.12)
            d.ellipse([x - q, y - q, x + q, y + q], fill=tuple(int(z) for z in v))
    if quebrado:
        x, y = c[-1]
        for _ in range(16):
            dx, dy = g.normal(0, r1 * 0.45, 2)
            d.polygon([(x + dx - 5, y + dy + 5), (x + dx + 5, y + dy + 4), (x + dx + 1, y + dy - 7)], fill=(214, 184, 140) if g.random() > 0.4 else (120, 88, 60))


def main():
    g = np.random.default_rng(5)
    im = Image.open(os.path.join(AQUI, '..', 'mvp-deserto', 'arte', 'retratos', 'kesh.jpg')).convert('RGB')
    im = im.resize((384 * E, 384 * E), Image.LANCZOS)
    a = np.array(im).astype(float)
    k = 384 * E / 768                                     # as medidas abaixo são de uma folha de 768
    hsv = np.array(im.filter(ImageFilter.GaussianBlur(2)).convert('HSV')).astype(float)
    h, s = hsv[..., 0], hsv[..., 1]
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]] / k
    lum = a @ np.array([0.3, 0.59, 0.11])

    def macia(m, r=5):
        return np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(float)[..., None] / 255
    dentro = Image.new('L', im.size, 0)                   # a cabeça e o pescoço, em volta
    ImageDraw.Draw(dentro).polygon([(x * k, y * k) for x, y in ((186, 190), (250, 140), (300, 90), (420, 70), (480, 120), (520, 230), (548, 350), (500, 480), (420, 600), (350, 620), (320, 430), (230, 416), (205, 340))], fill=255)
    dentro = np.array(dentro) > 0
    vermelho = (h < 13) | (h > 235)
    pele = dentro & ~vermelho & ~((np.hypot(xx - 372, yy - 234) < 12)) & ~((np.hypot((xx - 206) * 1.6, yy - 254) < 20))
    camisa = (yy > 340) & (xx > 330) & ~dentro & ((h > 60) | (s < 120) | (xx > 470) & (yy > 440 + (xx - 560) * 0.4))
    crista = (yy < 370) & (xx > 270) & vermelho & (lum > 62) & (np.hypot(xx - 440, yy - 190) < 200)
    azul = lum[..., None] * np.array([0.80, 1.04, 1.16]) * 0.98 + a * 0.12
    a = a + (azul - a) * macia(pele) * 0.92
    a = a + (lum[..., None] * np.array([1.36, 0.74, 0.55]) - a) * macia(camisa, 6) * 0.85
    a = a + (lum[..., None] * np.array([0.98, 0.66, 0.78]) * 0.72 - a) * macia(crista, 3) * 0.9
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    P = lambda l: [(x * k, y * k) for x, y in l]
    chifre(im, P([(312, 128), (300, 104), (300, 84), (308, 66)]), 17 * k, 12 * k, g, True)
    chifre(im, P([(424, 138), (470, 40), (580, 20), (648, 112)]), 27 * k, 3 * k, g)
    d = ImageDraw.Draw(im)
    # o olho cego: leitoso, sem pupila, e o corte que passa por ele
    for r_, cor in ((21, (150, 148, 140)), (18, (186, 184, 172)), (13, (208, 206, 192)), (6, (190, 194, 190))):
        d.ellipse([(370 - r_ * 1.05) * k, (233 - r_ * 0.86) * k, (370 + r_ * 1.05) * k, (233 + r_ * 0.86) * k], fill=cor)
    d.polygon(P([(338, 236), (352, 212), (384, 205), (402, 214), (388, 216), (360, 222)]), fill=(48, 60, 64))      # a pálpebra pesada
    for corte in ([(402, 168), (396, 184), (388, 200), (384, 208)], [(368, 252), (364, 272), (354, 292), (346, 312)]):   # acima e abaixo do olho
        c = curva(P(corte), 26)
        for m, cor, dx in ((5.5, (40, 48, 54), 1.6), (3.0, (150, 112, 108), 0), (1.2, (196, 164, 152), -0.8)):
            for q, (x, y) in enumerate(c):
                r_ = m * k * (0.35 + 0.65 * np.sin(np.pi * (q + 1) / 28)) * (0.8 + 0.4 * g.random())
                d.ellipse([x + dx * k - r_, y - r_, x + dx * k + r_, y + r_], fill=cor)
    # a argola no pescoço
    for dy, w, cor in ((4, 17, (30, 24, 24)), (0, 12, (104, 92, 84)), (-4, 3, (196, 168, 134))):
        d.line([(x, y + dy * k) for x, y in map(tuple, curva(P([(338, 474), (380, 520), (440, 500), (492, 446)])))], fill=cor, width=int(w * k), joint='curve')
    # tudo de novo na mesma mão: um pincel leve por cima e o corte que deixa a caneca de fora
    im = im.crop(tuple(int(v * k) for v in (136, 0, 664, 528))).filter(ImageFilter.ModeFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
    im = im.transpose(Image.FLIP_LEFT_RIGHT).resize((384, 384), Image.LANCZOS)
    b = np.array(im).astype(float) + g.normal(0, 3.0, (384, 384, 1))
    Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).save(sys.argv[1], quality=90)


if __name__ == '__main__':
    main()
