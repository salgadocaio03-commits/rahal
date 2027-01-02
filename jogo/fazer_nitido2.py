"""Rahal: as construções nítidas da cidade e das estradas (o jeito de montar está em fazer_nitido.py).

    LINHAS=1 python3 fazer_nitido2.py galpao --amostras=11     # só uma
Saída: arte/nitido/. NÃO troca nada do que o jogo usa.
"""
import math
import random

import fazer_nitido as N
from fazer_nitido import (C, D, RAIZ, _n, an, arco, bl, capim, cv, cx, folha_ripa, fs, lampiao, malha, ondulada, pano, peca,  # noqa: F401
                          pedras_do_pe, pote, r, racha, roupa, tb, tijolos, vaso, vigas)

fs.COR.update({'palha_e': '#8e743e', 'lona_e': '#6e6048', 'oliva': '#5c6444', 'agua_c': '#3e6478'})
fs.MANCHAS.update({
    'lona_m': (0.05, [(0.0, 'lona_e'), (0.36, 'lona_tenda'), (0.74, 'pano')]),
    'azul_m': (0.06, [(0.0, 'roupa_z'), (0.36, 'pano_azul'), (0.72, 'azul_c')]),
    'pedra_m': (0.07, [(0.0, 'pedra_escura'), (0.4, 'pedra')]),
    'bus_m': (0.045, [(0.0, 'ferrugem'), (0.33, 'ferrugem_clara'), (0.4, 'lata'), (0.66, 'lata_clara')]),
})
fs.refaz_paleta()
MAD = ('madeira', 'galho', 'madeira', 'madeira_escura')


class grupo:
    """Tudo o que for montado dentro do "with" anda e gira junto."""
    def __init__(s, loc, rot=(0, 0, 0)): s.q = loc, rot
    def __enter__(s): s.a = RAIZ[0]; RAIZ[0] = C.vazio(_n(), s.q[0], s.a, s.q[1])
    def __exit__(s, *_): RAIZ[0] = s.a


LETRA = {'P': '11110 10001 10001 11110 10000 10000 10000', 'O': '01110 10001 10001 10001 10001 10001 01110', 'N': '10001 11001 10101 10011 10001 10001 10001',
         'T': '11111 00100 00100 00100 00100 00100 00100', 'F': '11111 10000 10000 11110 10000 10000 10000', 'I': '111 010 010 010 010 010 111',
         'A': '01110 10001 10001 11111 10001 10001 10001', 'L': '10000 10000 10000 10000 10000 10000 11111', 'M': '10001 11011 10101 10101 10001 10001 10001',
         'R': '11110 10001 10001 11110 10100 10010 10001', 'E': '11111 10000 10000 11110 10000 10000 11111', ' ': '00 00 00 00 00 00 00'}


def letras(txt, xc, F, z, q, m, tortas=None):
    """Letra pintada, quadradinho por quadradinho: q é o tamanho de cada um."""
    larg = sum(len(LETRA[c].split()[0]) + 1 for c in txt) - 1
    x = xc - larg * q / 2
    for c in txt:
        ls = LETRA[c].split()
        for j, l in enumerate(ls):
            i = 0
            while i < len(l):
                k = i
                while k < len(l) and l[k] == '1':
                    k += 1
                if k > i:
                    cx(((k - i) * q + 0.05, 0.8, q + 0.05), (x + (i + k) / 2 * q, F, z + (3 - j) * q), m, 0.1)
                i = max(k, i + 1)
        x += (len(ls[0]) + 1) * q


def tabuas(x0, x1, y, z0, z1, rnd, w=8, mats=MAD, esp=2.4, folga=3.0):
    """Parede ou porta de tábuas em pé, cada uma do seu tamanho."""
    n = max(1, round((x1 - x0) / w)); w = (x1 - x0) / n
    for i in range(n):
        h = z1 - z0 - rnd.uniform(0, folga)
        cx((w - 0.5, esp, h), (x0 + (i + 0.5) * w, y + rnd.uniform(-0.4, 0.4), z0 + h / 2), rnd.choice(mats), 0.6, (0, r(rnd.uniform(-0.7, 0.7)), 0), 0.3)


def deitadas(x0, x1, y, z0, z1, rnd, h=8, mats=MAD, esp=2.4, folga=3.0):
    n = max(1, round((z1 - z0) / h)); h = (z1 - z0) / n
    for i in range(n):
        w = x1 - x0 + rnd.uniform(-folga, folga)
        cx((w, esp, h - 0.5), ((x0 + x1) / 2, y + rnd.uniform(-0.4, 0.4), z0 + (i + 0.5) * h), rnd.choice(mats), 0.6, (0, r(rnd.uniform(-0.6, 0.6)), 0), 0.3)


def agua(L, xc, yc, zc, comp, T, mats, sem, fiadas=2, w=27, solta=1.0):
    """Uma água de telhado em folhas onduladas, com a fiada de cima por cima da de baixo. T: o quanto sobe para o fundo, em graus."""
    rnd = random.Random(sem); n = round(L / w); w = L / n; h = comp / fiadas; s = 1 if T > 0 else -1; t = r(T)
    for j in range(fiadas):
        for i in range(n):
            u = (-comp / 2 + (j + 0.5) * h + rnd.uniform(-1.5, 1.5) * solta) * s
            o = 1.6 + j * 1.6 + (i % 2) * 0.8
            x = xc - L / 2 + (i + 0.5) * w
            ondulada(w + 2, h + 6, (x, yc + u * math.cos(t) - o * math.sin(t), zc + u * math.sin(t) + o * math.cos(t)), rnd.choice(mats), sem * 100 + j * 30 + i, (r(-90) + t, 0, r(rnd.uniform(-0.6, 0.6)) * solta), 5.4, 1.3)
            for q in (-0.3, 0.3):
                v = u - (h / 2 - 3) * s
                bl(0.9, (x + q * w, yc + v * math.cos(t) - (o + 1.6) * math.sin(t), zc + v * math.sin(t) + (o + 1.6) * math.cos(t)), 'ferro_escuro', seg=6)


def corrente(p, q, cede=0, m='ferro_escuro', g=0.8, passo=3.4):
    d = math.dist(p, q); n = max(2, int((d + cede) / passo))
    for i in range(n + 1):
        t = i / n
        an(1.5 * g / 0.8, g * 0.6, (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, p[2] + (q[2] - p[2]) * t - cede * math.sin(t * math.pi)), m, (r(90), 0, r(90) * (i % 2)), (0.75, 1.25, 1))


def caixote(x, y, z, w, gira=0, m='madeira', m2='madeira_escura'):
    with grupo((x, y, z), (0, 0, r(gira))):
        cx((w - 2, w - 2, w - 2), (0, 0, w / 2), m2, 0.8)
        n = max(3, int(w / 7)); h = w / n
        for i in range(n):
            cx((w - 1, 1.6, h - 0.8), (0, -w / 2 + 0.4, (i + 0.5) * h), m, 0.4, dobra=0.3); cx((w - 1, h - 0.8, 1.6), (0, -w / 2 + (i + 0.5) * h, w), m, 0.4, dobra=0.3)
        for s in (-1, 1):
            cx((3.4, 1.8, w), (s * (w / 2 - 2), -w / 2 - 0.9, w / 2), m2, 0.5); cx((3.4, w, 1.8), (s * (w / 2 - 2), 0, w + 1.2), m2, 0.5)
            for zz in (4, w - 4):
                bl(0.8, (s * (w / 2 - 2), -w / 2 - 2, zz), 'metal', seg=6)
        cx((w * 1.2, 1.6, 3), (0, -w / 2 - 0.8, w / 2), m2, 0.4, (0, r(42), 0))


def barrica(x, y, z, h, q, m='madeira', aro='ferro_escuro', tampa='madeira_escura'):
    n = 14
    for k in range(n):
        a = k / n * 6.283
        cv([(x + math.cos(a) * q * c, y + math.sin(a) * q * c, z + h * t) for c, t in ((0.86, 0), (0.97, 0.25), (1, 0.5), (0.97, 0.75), (0.86, 1))], [q * 0.23] * 5, m if k % 3 else 'galho', 6)
    for t, c in ((0.1, 0.95), (0.34, 1.05), (0.66, 1.05), (0.9, 0.95)):
        an(q * (c + 0.14), q * 0.055, (x, y, z + h * t), aro)
    tb(q * 0.86, q * 0.86, 1, (x, y, z + h - 1), tampa, lados=16)


def tambor(x, y, z, h, q, m='ch_fer', m2='ferrugem_clara'):
    tb(q, q, h, (x, y, z + h / 2), m, lados=22)
    for t in (0.02, 0.33, 0.66, 0.98):
        an(q, q * 0.075, (x, y, z + h * t), m2 if 0.1 < t < 0.9 else 'ferrugem')
    tb(q * 0.93, q * 0.93, 0.6, (x, y, z + h), 'ferrugem', lados=22); tb(q * 0.16, q * 0.16, 1.4, (x + q * 0.5, y - q * 0.2, z + h + 0.6), 'ferro_escuro', lados=8)


def saco(x, y, z, q, m='pano', cheio=None):
    bl(q, (x, y, z + q * 0.78), m, (1, 0.82, 0.95), 16)
    if cheio:
        an(q * 0.62, q * 0.16, (x, y, z + q * 1.5), m); bl(q * 0.56, (x, y, z + q * 1.42), cheio, (1, 1, 0.5), 12)
    else:
        tb(q * 0.26, q * 0.5, q * 0.5, (x, y, z + q * 1.8), m, lados=10); an(q * 0.28, q * 0.08, (x, y, z + q * 1.6), 'corda')


def pneu(x, y, z, q, rot=(0, 0, 0)):
    with grupo((x, y, z), rot):
        an(q, q * 0.36, (0, 0, 0), 'borracha')
        for s in (-1, 1):
            an(q * 1.02, q * 0.07, (0, 0, s * q * 0.33), 'carvao')
        for k in range(14):
            a = k / 14 * 6.283
            cx((q * 0.1, q * 0.09, q * 0.55), (math.cos(a) * q * 1.34, math.sin(a) * q * 1.34, 0), 'carvao', 0.2, (0, 0, a))


def escada_mao(x, y0, y1, z0, z1, w=14, m='galho', m2='madeira'):
    for s in (-1, 1):
        cv([(x + s * w / 2, y0, z0), (x + s * w / 2, y1, z1)], [1.5, 1.4], m, 7)
    n = int((z1 - z0) / 12)
    for i in range(n):
        t = (i + 0.6) / n
        cx((w + 3, 2, 2), (x, y0 + (y1 - y0) * t - 1, z0 + (z1 - z0) * t), m2, 0.5, (0, r((i * 7) % 5 - 2), 0))


def areia(x, y, rx, ry, h): C.monte_areia(RAIZ[0], x, y, rx, ry, h)


def pedrinhas(faixa, y0, y1, n, rnd, mats=('pedra', 'pedra_escura'), q=(1.6, 4)):
    for i in range(n):
        D.rocha(_n(), rnd.uniform(*q), (rnd.uniform(*faixa), rnd.uniform(y0, y1), 1), rnd.choice(mats), RAIZ[0], (1.3, 1, 0.7), 3, i)


def telhas(x0, x1, y0, z0, comp, T, rnd, w=8, q=3.4, mats=('telha', 'telha', 'tijolo_e', 'ferrugem')):
    """Telha de barro em fiadas: y0 e z0 na beira da frente, subindo T graus para o fundo."""
    t = r(T); n = round((x1 - x0) / w); w = (x1 - x0) / n; k = max(1, round(comp / 13)); d = comp / k
    cx((x1 - x0, comp, 2), ((x0 + x1) / 2, y0 + comp / 2 * math.cos(t), z0 + comp / 2 * math.sin(t) - 1), 'tijolo_e', 0.4, (t, 0, 0))
    for j in range(k):
        for i in range(n):
            u = (j + 0.5) * d
            tb(q * 1.12, q * 0.9, d + 3, (x0 + (i + 0.5) * w, y0 + u * math.cos(t) - 0.4, z0 + u * math.sin(t) + 0.6 + rnd.uniform(0, 0.5)), rnd.choice(mats), (r(-90) + t, 0, r(rnd.uniform(-2, 2))), 10)


# ---------- a cidade ----------
@peca('casa_barro')
def casa_barro():
    """A casa da amostra que o Caio aprovou."""
    raiz = RAIZ[0]; caixa, tubo, anel, bola = D.caixa, D.tubo, D.anel, D.bola
    def curvo(n, raiz, p, q, m, l=8): return D.curvo(n, raiz, p, q, (m,) if isinstance(m, str) else m, l)
    rnd=random.Random(4); L,P,H=240,150,128; F=-P/2
    caixa('paredes',(L,P,H),(0,0,H/2),'barro_m',raiz,3,dobra=1.4)
    caixa('rodape',(L+7,P+7,13),(0,0,6),'barro_escuro',raiz,2.4,dobra=1.2)
    # reboco caído: os tijolos de adobe aparecem
    for cx,cz,n in ((-104,30,4),(96,26,5),(14,112,4),(108,104,3)):
        for j in range(n):
            for i in range(n-abs(j-n//2)):
                x=cx+(i-n/2)*11+(j%2)*5; z=cz+(j-n/2)*6
                if abs(x)<L/2-5 and z>14: caixa('tj%d_%d_%d'%(cx,i,j),(9.6,2,4.8),(x,F-0.7,z),'tijolo' if rnd.random()<.65 else 'tijolo_e',raiz,.7)
    # rachaduras
    for k,(x,z) in enumerate(((82,104),(-20,60),(-84,96))):
        pts=[(x,F-0.6,z)]
        for i in range(5): pts.append((pts[-1][0]+rnd.uniform(-6,6),F-0.6,pts[-1][2]-rnd.uniform(5,9)))
        curvo('rx%d'%k,raiz,pts,[1.2,1,.9,.7,.5,.3],'tijolo_e',5)
    caixa('teto',(L+8,P+8,8),(0,0,H+4),'barro_escuro',raiz,2,dobra=.8)
    for s,(a,b,x,y) in enumerate(((L+10,9,0,F-1),(L+10,9,0,-F+1),(9,P+10,-L/2-1,0),(9,P+10,L/2+1,0))): caixa('mureta%d'%s,(a,b,16),(x,y,H+13),'barro_m',raiz,2.4,dobra=1.2)
    caixa('quebra',(26,14,12),(-92,F-1,H+22),'barro_escuro',raiz,3,rot=(0,r(9),0))
    for k in range(8):
        x=-105+k*30; ll=rnd.uniform(13,22)
        tubo('viga%d'%k,3.6,3.2,ll,(x,F-ll/2+2,H-9+rnd.uniform(-1,1)),'madeira_escura',raiz,rot=(r(90),0,0),lados=10); tubo('vt%d'%k,2.4,2.4,.8,(x,F-ll+1.8,H-9),'madeira',raiz,rot=(r(90),0,0),lados=10)
    # porta de tábuas entreaberta, batente, verga, degrau
    px=-50; caixa('vao',(42,3,84),(px,F-.4,42),'porta_escura',raiz,.4)
    for s in (-1,1): caixa('bat%d'%s,(6,7,88),(px+s*24,F-2,44),'madeira_escura',raiz,1)
    caixa('verga',(66,9,8),(px,F-3,91),'madeira',raiz,1.4,dobra=.6)
    for i in range(4): caixa('tab%d'%i,(8,2.4,78-rnd.uniform(0,3)),(px-17+i*8.4,F-3-i*2.6,40),'madeira' if i%2 else 'galho',raiz,.7,rot=(0,0,r(-17)))
    for z in (20,60): caixa('trv%d'%z,(33,2,5),(px-5,F-8.6,z),'madeira_escura',raiz,.6,rot=(0,0,r(-17)))
    anel('arg',3,.8,(px+6,F-13,42),'ferro_escuro',raiz,rot=(r(80),0,0))
    caixa('deg',(62,20,6),(px,F-11,3),'pedra',raiz,2,dobra=1); caixa('deg2',(50,16,5),(px+2,F-26,2),'pedra_escura',raiz,2,dobra=1)
    # janela com folhas de ripa, grade e pano
    wx=52; caixa('jan',(36,2,32),(wx,F-.6,76),'porta_escura',raiz,.4)
    caixa('peit',(46,9,4),(wx,F-4,58),'madeira',raiz,1); caixa('jv',(44,6,5),(wx,F-2.5,94),'madeira_escura',raiz,1)
    for i in range(3): tubo('gr%d'%i,.9,.9,32,(wx-10+i*10,F-2.4,76),'ferro_escuro',raiz,lados=6)
    curvo('cort',raiz,[(wx-14,F-2,90),(wx-12,F-3,76),(wx-15,F-3,62)],[4,6,4],'pano',8)
    for s in (-1,1):
        for i in range(6): caixa('rp%d_%d'%(s,i),(15,1.6,4),(wx+s*27,F-4,64+i*5),'pano_azul',raiz,.5,rot=(r(-24),0,r(-22*s)))
        for q in (-1,1): caixa('fr%d_%d'%(s,q),(2.4,2.6,34),(wx+s*27+q*8,F-4-q*s*3,76),'pano_azul',raiz,.5)
    for i,(x,m) in enumerate(((wx-14,'folha_palmeira'),(wx,'folha_escura'),(wx+13,'folha_palmeira'))):
        tubo('vs%d'%i,3.6,4.8,8,(x,F-6,64),'jarro',raiz,lados=12)
        for k in range(5): curvo('fl%d_%d'%(i,k),raiz,[(x,F-6,67),(x+(k-2)*2,F-7,73),(x+(k-2)*4.4,F-9,73+3*abs(k%2))],[1.4,1.2,.4],m,5)
    # toldo de listras, com franja e remendo, nas varas
    for i in range(9): caixa('tl%d'%i,(8.2,44,2),(px-33+i*8.2,F-20,97+math.sin(i*.8)*1.2),'toldo' if i%2 else 'toldo2',raiz,.8,rot=(r(18),0,0),dobra=.7); caixa('fj%d'%i,(7,1.4,8),(px-33+i*8.2,F-41,86-(i%3)),'toldo' if i%2 else 'toldo2',raiz,.6)
    caixa('rem',(13,10,1),(px+15,F-22,98),'pano_azul',raiz,.4,rot=(r(18),0,r(12)))
    for s in (-1,1): curvo('vr%d'%s,raiz,[(px+s*36,F-39,0),(px+s*35,F-39,45),(px+s*36,F-39,92)],[2,1.8,1.7],'galho',8)
    # réstia de pimenta, lampião, ferradura
    for i in range(11): bola('pm%d'%i,2.6,(16+(i%2)*3.4-1.7,F-3.4,86-i*3.1),'pimenta',raiz,esc=(.75,.75,1.4),seg=8)
    curvo('gl',raiz,[(-88,F,84),(-88,F-10,86),(-88,F-13,80)],[1.2,1.2,1],'ferro_escuro',6); tubo('lp',4,4,9,(-88,F-13,72),'luz_l',raiz,lados=10); tubo('lt',5.4,2,4,(-88,F-13,78),'ferro_escuro',raiz,lados=10); tubo('lb',5,5,2.4,(-88,F-13,66.5),'ferro_escuro',raiz,lados=10)
    # em cima: caixa d'água com aros, escada, esteira com pimenta secando, varal
    tubo('tq',17,17,32,(74,22,H+26),'ferrugem',raiz,lados=20)
    for z in (14,26,38): anel('ar%d'%z,17.3,1,(74,22,H+z),'ferrugem_clara',raiz)
    tubo('tp',18,3,7,(74,22,H+45),'metal',raiz,lados=20); [tubo('cn%d'%i,2,2,l,p,'metal',raiz,rot=q,lados=8) for i,(l,p,q) in enumerate(((68,(74,-32,H+13),(r(90),0,0)),(20,(74,F-6,H+22),(0,0,0)),(118,(74,F-9,H-38),(0,0,0))))]
    caixa('est',(58,34,1.6),(-54,8,H+9),'palha_t',raiz,.6,rot=(0,0,r(9)),dobra=.6)
    for i in range(34): bola('sp%d'%i,2.3,(-54+rnd.uniform(-24,24),8+rnd.uniform(-13,13),H+11),'pimenta' if i%4 else 'tamara',raiz,esc=(1.3,.8,.7),seg=8)
    for x in (-108,34): tubo('mt%d'%x,1.8,1.6,56,(x,50,H+34),'galho',raiz,lados=8)
    curvo('co',raiz,[(-108+i*142/8,50,H+59-math.sin(i/8*math.pi)*8) for i in range(9)],[.8]*9,'corda',5)
    for i,(x,w,h,m) in enumerate(((-88,20,26,'roupa_b'),(-60,15,32,'roupa_z'),(-34,24,20,'toldo'),(-6,14,28,'roupa_b'),(14,16,18,'pano_roxo'))): caixa('rp%d'%i,(w,1.2,h),(x,50,H+50-h/2),m,raiz,.5,rot=(r(4*(i%3-1)),r(3*(i%2)),0),dobra=1.6)
    for s in (-1,1): curvo('es%d'%s,raiz,[(118+s*7,F-22,0),(118+s*7,F-4,H+26)],[2,1.8],'galho',8)
    for i in range(9): z=10+i*16; caixa('dg%d'%i,(16,2.4,2.4),(118,F-22+18*z/(H+26)-1,z),'madeira',raiz,.6)
    # na frente: potes, saco, lenha, vassoura, banco, capim no pé da parede
    for i,(x,y,h,q) in enumerate(((6,-13,20,9),(24,-12,15,7),(15,-27,10,6))):
        tubo('p%da'%i,q*.62,q,h*.5,(x,F+y,h*.25),'jarro',raiz,lados=18); tubo('p%db'%i,q,q*.55,h*.4,(x,F+y,h*.7),'jarro',raiz,lados=18); anel('p%dc'%i,q*.6,1.3,(x,F+y,h*.92),'jarro',raiz); anel('p%dd'%i,q*.98,.7,(x,F+y,h*.5),'toldo2',raiz)
    bola('sc',12,(96,F-13,9),'pano',raiz,esc=(1,.8,1)); tubo('sb',3.4,6,6,(96,F-13,21),'pano',raiz,lados=12); anel('sa',3.6,1,(96,F-13,18.5),'corda',raiz)
    for i in range(7): tubo('ln%d'%i,3.4,3.4,30,(56+(i%4)*7.4-(i//4)*-3.5,F-16,4+(i//4)*6),'galho' if i%2 else 'madeira_escura',raiz,rot=(r(90),0,0),lados=9)
    curvo('vs',raiz,[(-92,F-14,4),(-96,F-3,66)],[1.2,1.1],'madeira',6); tubo('vp',5,2,13,(-91.5,F-15,7),'palha_t',raiz,lados=9)
    for i in range(46):
        x=rnd.choice((rnd.uniform(-118,-92),rnd.uniform(30,118),rnd.uniform(-118,118))); y=F-rnd.uniform(4,9)
        if -84<x<-16: continue
        curvo('cp%d'%i,raiz,[(x,y,0),(x+rnd.uniform(-2,2),y,5),(x+rnd.uniform(-5,5),y-1,rnd.uniform(7,13))],[1,.8,.2],'palha_t' if i%3 else 'folha_escura',4)


@peca('galpao')
def galpao():
    """Armazém de chapa: telhado de duas águas em folhas, porta de correr no trilho, guincho na cumeeira e a doca de carga na frente."""
    rnd = random.Random(41)
    L, P, H = 340, 160, 110
    F = -P / 2
    cx((L - 2, P - 6, H), (0, 3, H / 2), 'ch_fer', 1)
    x = -L / 2
    mats = ('ch_lata', 'ch_fer', 'ch_fer', 'ch_lata', 'ch_zinco', 'ch_fer', 'ch_fer', 'ch_lata', 'ch_fer', 'ch_am', 'ch_fer', 'ch_lata')
    for k, m in enumerate(mats):
        w = L / 12
        ondulada(w + 2.4, H - 8 + rnd.uniform(-1, 2), (x + w / 2, F - 1.5 - (k % 2) * 1.4, H / 2 + 4), m, 240 + k, falha=3)
        for z in (16, 60, 100):
            for q in (-0.36, 0.36):
                bl(0.9, (x + w / 2 + q * w, F - 4, z), 'ferro_escuro', seg=6)
        x += w
    pedras_do_pe(-L / 2, L / 2, F - 3, rnd, pula=((-62, 88),))
    for sx in (-1, 1):   # pés-direitos de trilho nas pontas
        cx((7, 7, H + 8), (sx * (L / 2 + 0.5), F - 2, H / 2 + 4), 'ferrugem', 1, dobra=0.4)
    # empenas e telhado
    for s in (-1, 1):
        malha([(s * L / 2, F, H - 2), (s * L / 2, -F, H - 2), (s * L / 2, 0, H + 40)], [(0, 1, 2)], 'ch_fer', liso=False)
    fer = ('ch_fer', 'ch_fer', 'ch_fer', 'ch_lata', 'ch_fer', 'ch_zinco')
    agua(L + 18, 0, P / 4 + 4, H + 23, P / 2 + 14, -22, fer, 7)
    agua(L + 18, 0, -P / 4 - 4, H + 23, P / 2 + 14, 22, fer, 6)
    T = r(22)
    def zr(y): return H + 23 + (y + P / 4 + 4) * math.tan(T)
    for k in range(8):   # cumeeira em pedaços
        cx((L / 8 + 2, 13, 4), (-L / 2 - 8 + (k + 0.5) * (L + 16) / 8, 0, H + 44 + (k % 2)), 'ferrugem_clara' if k % 3 else 'ferrugem', 1.6, dobra=0.7)
    cx((L + 18, 4, 5), (0, F - 13, H + 5), 'madeira_escura', 0.8, dobra=0.4)
    for k in range(12):
        cx((4.6, 16, 5), (-L / 2 + 4 + k * 30.2, F - 6, H + 6), 'madeira', 0.7)
    # no telhado: chapas claras de luz, lona remendada, exaustores, pedras e pneus segurando
    for x in (-118, 60):
        for i in range(2):
            ondulada(15, 40, (x + i * 14, -46, zr(-46) + 4.6), 'vidro_raio', 300 + i, (r(-90) + T, 0, 0), 5.4, 1.1)
        for q in (-9, 24):
            cx((2.2, 42, 2), (x + q, -46, zr(-46) + 5.4), 'ferro_escuro', 0.4, (T, 0, 0))
    o = pano(-28, 26, -26, 26, 0, -2, ['oliva'], 99); o.rotation_euler = (T, 0, r(-5)); o.location = (-68, -44, zr(-44) + 5)
    cx((14, 11, 0.8), (-80, -52, zr(-52) + 7.4), 'toldo', 0.3, (T, 0, r(12)))
    for dx, dy in ((-29, -30), (27, -27), (29, 24), (-26, 27)):
        cv([(-68 + dx, -44 + dy, zr(-44 + dy) + 7), (-68 + dx * 1.3, -44 + dy * 1.25, zr(-44 + dy * 1.25) + 4)], [0.8, 0.8], 'corda', 5)
    for x in (-70, 112):
        tb(6, 6, 12, (x, -2, H + 51), 'zinco_e', lados=14); an(9, 1, (x, -2, H + 57), 'zinco')
        for k in range(12):
            a = k / 12 * 6.283
            cv([(x + math.cos(a) * 9, -2 + math.sin(a) * 9, H + 57), (x + math.cos(a + 0.4) * 10, -2 + math.sin(a + 0.4) * 10, H + 63), (x + math.cos(a + 0.8) * 4, -2 + math.sin(a + 0.8) * 4, H + 69)], [1.1, 1.3, 0.6], 'zinco' if k % 2 else 'metal', 5)
        bl(3, (x, -2, H + 69), 'zinco_e', seg=10)
    for i, (x, y) in enumerate(((-150, -70), (12, -26), (30, -74), (150, -24), (104, -72))):
        D.rocha(_n(), 6 + i % 2 * 2, (x, y, zr(y) + 7), 'pedra' if i % 2 else 'pedra_escura', RAIZ[0], (1.3, 1, 0.8), 3, i)
    pneu(146, -56, zr(-56) + 8, 10, (T, 0, 0))
    # vão da porta com batente de dormente, porta de correr de tábua com travessas em xis
    px = -30
    cx((64, 3, 90), (px, F - 4, 45), 'porta_escura', 0.3)
    for i, (x, z, w) in enumerate(((-46, 0, 18), (-24, 0, 14), (-44, 18, 13))):   # o que se vê lá dentro
        cx((w, 1, w), (x, F - 5.4, z + w / 2), 'brasa', 0.6)
    for s in (-1, 1):
        cx((8, 8, 96), (px + s * 35, F - 5, 48), 'madeira_escura', 1, dobra=0.6)
    cx((84, 10, 9), (px, F - 6, 97), 'madeira', 1.2, dobra=0.6)
    tabuas(-4, 87, F - 8, 4, 92, rnd, 8.3, ('lata', 'lata_clara', 'lata', 'azul_c', 'lata'), folga=1.5)
    for z in (9, 48, 87):
        cx((91, 2.4, 6), (41.5, F - 10.4, z), 'madeira', 0.7, dobra=0.3)
        for i in range(11):
            bl(0.9, (0.5 + i * 8.3, F - 11.8, z), 'ferro_escuro', seg=6)
    for z0 in (28.5, 67.5):
        cx((94, 2, 4.4), (41.5, F - 10, z0), 'madeira', 0.6, (0, r(20 if z0 < 40 else -20), 0))
    cv([(7, F - 12, 52), (7, F - 15, 50), (7, F - 15, 40), (7, F - 12, 38)], [1.2] * 4, 'ferro_escuro', 6)
    cx((200, 3, 4), (58, F - 8, 100), 'ferro_escuro', 0.5)
    for x in (10, 72):
        an(4.2, 1.5, (x, F - 11, 99), 'metal', (r(90), 0, 0)); cx((3, 2, 14), (x, F - 11, 92), 'ferro_escuro', 0.5)
    # janelinhas altas com grade, uma acesa
    for x, m in ((-138, 'vidro'), (118, 'luz_l'), (144, 'vidro')):
        cx((22, 4, 18), (x, F - 4, 82), 'madeira_escura', 0.8); cx((17, 3, 13), (x, F - 5.2, 82), m, 0.4)
        for i in range(3):
            tb(0.7, 0.7, 14, (x - 5 + i * 5, F - 7.2, 82), 'ferro_escuro', lados=5)
    # letreiro de tábua sobre o vão, com a tinta quase apagada: um caixote e três riscos
    with grupo((-104, F - 7, 97), (0, r(-2), 0)):
        deitadas(-38, 38, 0, -9, 9, rnd, 6, ('madeira_escura', 'madeira', 'madeira_escura'))
        for a, b, c in ((14, 1.8, 0), (14, 1.8, 11)):
            cx((a, 0.8, b), (-24, -1.8, -5.5 + c), 'toldo2', 0.2)
        for x in (-31, -24, -17):
            cx((1.8, 0.8, 12), (x, -1.8, 0), 'toldo2', 0.2)
        for z, w in ((4, 38), (-0.4, 27), (-5, 34)):
            cx((w, 0.8, 2.4), (-9 + w / 2, -1.8, z), 'toldo2', 0.3)
    # guincho: viga para fora, polia, corda e o fardo suspenso
    cx((6, 52, 6), (-30, F - 14, H + 34), 'madeira_escura', 0.9); cx((4, 28, 4), (-30, F - 10, H + 22), 'madeira', 0.6, (r(-34), 0, 0))
    an(5, 1.8, (-30, F - 36, H + 25), 'ferrugem', (0, r(90), 0)); tb(0.9, 0.9, 21, (-30, F - 41, H + 12), 'corda', lados=6)
    saco(-30, F - 41, H - 18, 11, 'pano'); an(10, 1, (-30, F - 41, H - 9.5), 'corda', (r(90), 0, 0))
    lampiao(92, F - 3, 76); lampiao(-72, F - 3, 68)
    # na frente: caixotes, tambores, sacos, corda, carrinho e a rampa
    caixote(-134, F - 22, 0, 27, 4); caixote(-104, F - 26, 0, 25, -6); caixote(-121, F - 22, 27, 22, 14)
    saco(-83, F - 18, 0, 10, 'pano'); saco(-80, F - 31, 0, 8.5, 'palha_t', 'ocre')
    tambor(136, F - 20, 0, 36, 13); tambor(158, F - 26, 0, 33, 12, 'azul_m', 'azul_c')
    with grupo((116, F - 27, 8), (r(90), 0, r(14))):
        tb(8, 8, 26, (0, 0, 0), 'ch_am', lados=18); an(8, 0.9, (0, 0, 12), 'ferrugem'); an(8, 0.9, (0, 0, 0), 'ferrugem')
    an(9, 2.6, (101, F - 14, 3), 'corda'); an(8, 2.6, (101, F - 14, 8), 'corda')
    cx((66, 26, 4), (px, F - 19, 1.6), 'madeira', 0.8, (r(5), 0, 0), 0.5)
    for i in range(5):
        cx((64, 1.2, 1), (px, F - 9 - i * 5, 5 - i * 0.5), 'madeira_escura', 0.2)
    escada_mao(170, F - 24, F - 4, 0, H + 16)
    capim(((-168, -150), (-70, -62), (88, 128), (146, 170)), F - 3, 40, rnd)


@peca('muro_barro')
def muro_barro():
    """Um lance do muro da cidade. As pontas são lisas: um encosta no outro."""
    rnd = random.Random(53); F = -11
    cx((220, 22, 46), (0, 0, 23), 'barro_m', 3, dobra=1.4)
    pedras_do_pe(-110, 110, F, rnd)
    for a in ((-84, 26, 5, 4), (-22, 34, 3, 3), (34, 22, 6, 4), (92, 32, 4, 3)):
        tijolos(*a, F, rnd, zmin=13, lim=(-108, 108))
    for x, z in ((-52, 43), (8, 44), (70, 42)):
        racha(x, z, F, rnd, n=4)
    x = -109
    while x < 106:   # capa de barro gasta, em pedaços
        w = min(rnd.uniform(16, 30), 109 - x)
        cx((w - 0.4, 25, 5), (x + w / 2, 0, 46.5 + rnd.uniform(-0.8, 0.8)), 'barro_escuro' if rnd.random() < 0.7 else 'barro', 1.4, dobra=0.9); x += w
    for k in range(5):
        x = -90 + k * 44 + (k % 2) * 10
        alto = (12, 13, 7, 12, 10)[k]
        cx((18, 20, alto), (x, 0, 48 + alto / 2), 'barro_m', 2.2, dobra=1.1)
        if alto > 9:
            cx((21, 23, 3.4), (x, 0, 48.6 + alto), 'pedra' if k % 2 else 'pedra_escura', 1.2, dobra=0.8)
        else:
            tijolos(x, 52, 2, 2, -10, rnd, zmin=46)
    for x in (-68, -6, 58, 100):   # pontas de madeira da armação
        q = rnd.uniform(9, 14)
        tb(2.4, 2.1, q, (x, F - q / 2 + 2, 37), 'madeira_escura', (r(90), 0, 0), 9); tb(1.6, 1.6, 0.6, (x, F - q + 1.9, 37), 'madeira', (r(90), 0, 0), 9)
    capim(((-108, -60), (-40, 20), (50, 108)), F, 30, rnd); pedrinhas((-104, 104), -26, -16, 9, rnd)


@peca('portal')
def portal():
    """O portal do Ponto Final: pilares de adobe com chapéu de telha, viga lavrada e a tábua com o nome da cidade."""
    rnd = random.Random(59); F = -22
    for s in (-1, 1):
        x = s * 130
        cx((44, 44, 170), (x, 0, 85), 'barro_m', 3, dobra=1.2); cx((52, 52, 16), (x, 0, 8), 'pedra_escura', 2.4, dobra=1.2)
        pedras_do_pe(x - 26, x + 26, -26, rnd); x0 = x - 22
        for a in ((x - 12, 40, 5, 3), (x + 13, 92, 5, 3), (x - 10, 138, 3, 2)):
            tijolos(*a, F, rnd, zmin=20, lim=(x - 22, x + 22))
        racha(x + 6, 128, F, rnd); racha(x - 14, 84, F, rnd)
        for z in (62, 112):   # paus da armação
            for q in (-13, 13):
                tb(2.4, 2.2, 13, (x + q, F - 4, z + rnd.uniform(-1, 1)), 'madeira_escura', (r(90), 0, 0), 9); tb(1.6, 1.6, 0.6, (x + q, F - 10.6, z), 'madeira', (r(90), 0, 0), 9)
        cx((50, 50, 7), (x, 0, 163), 'pedra', 2, dobra=1)
        # faixa pintada de azul e branco, gasta
        for i in range(6):
            if (i + s) % 5:
                cx((7, 1.4, 7), (x - 18.4 + i * 7.4, F - 0.6, 154), ('tinta_azul', 'reboco_branco')[i % 2], 0.5, (0, r(45), 0))
        lampiao(x - s * 2, F - 2, 134)
        cv([(x + s * 23, 6, 150), (x + s * 26, 0, 110), (x + s * 25, -4, 60), (x + s * 27, -6, 4)], [1, 1.1, 1.2, 1.4], 'corda', 6)
    for y in (-11, 11):   # a viga dupla, amarrada
        cx((322, 11, 14), (0, y, 160), 'madeira_escura', 1.4, dobra=0.8)
    for x in (-98, -60, 60, 98):
        for k in range(4):
            an(12, 1, (x + k * 2.2 - 3, 0, 160), 'corda', (0, r(90), 0), (0.8, 1.5, 1))
    for i in range(13):
        cx((5, 46, 4.6), (-150 + i * 25, 0, 169), 'madeira', 0.7)
    telhas(-166, 166, -27, 171, 30, 24, rnd)
    with grupo((0, 0, 0), (0, 0, r(180))):
        telhas(-166, 166, -27, 171, 30, 24, rnd)
    for i in range(24):
        tb(3.6, 3.2, 15, (-160 + i * 14, 0, 185), ('telha', 'tijolo_e', 'telha')[i % 3], (0, r(90), 0), 10)
    # a caveira de boi no meio da viga
    with grupo((0, -31, 151), (r(-8), 0, 0)):
        bl(7, (0, 0, 3), 'osso', (1, 0.7, 0.9), 14); tb(3, 5, 13, (0, -1.6, -6), 'osso', lados=10)
        for s in (-1, 1):
            bl(1.9, (s * 3.4, -4.4, 2), 'porta_escura', seg=8); cv([(s * 6, 0, 6), (s * 14, 0, 8), (s * 20, -1, 14), (s * 21, -2, 20)], [2, 1.8, 1.2, 0.3], 'osso', 7)
    # a tábua com o nome
    with grupo((0, -14, 0)):
        for s in (-1, 1):
            corrente((s * 46, 0, 153), (s * 46, -1, 134))
        deitadas(-56, 56, 0, 104, 133, rnd, 9.6, ('madeira', 'madeira', 'galho'), 3.4, 4)
        for s in (-1, 1):
            cx((5, 4.4, 33), (s * 47, -0.6, 118.5), 'madeira_escura', 0.8)
            for z in (108, 118, 129):
                bl(1.1, (s * 47, -3.2, z), 'metal', seg=6)
        letras('PONTO FINAL', 0, -2.4, 119, 1.42, 'toldo2')
    # bandeirinhas de um pilar ao outro
    for s in (-1, 1):
        pts = [(s * (106 - i * 5.4), -25, 152 - math.sin(i / 9 * math.pi) * 7) for i in range(10)]
        cv(pts, [0.5] * 10, 'corda', 4)
        for i in range(1, 9):
            x, y, z = pts[i]; m = ('toldo', 'ocre', 'azul_c', 'toldo2')[i % 4]
            malha([(x - 2.4, y - 0.4, z), (x + 2.4, y - 0.4, z), (x + rnd.uniform(-1, 1), y - 0.8, z - 8)], [(0, 1, 2)], m, liso=False)
    for s in (-1, 1):
        areia(s * 150, 10, 40, 30, 6)
        capim(((s * 130 - 24, s * 130 + 24),), -28, 12, rnd)
    pote(-160, -22, 18, 7.5); vaso(160, -24, 0, 7, rnd, 'babosa')


@peca('caixa_dagua')
def caixa_dagua():
    """Caixa d'água alta: pernas de ferro em xis, tanque de chapa rebitada que vaza um fio, escada com gaiola e o registro embaixo."""
    rnd = random.Random(61)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cv([(sx * 34, sy * 32, 0), (sx * 29, sy * 29, 150)], [3.4, 3], 'ch_fer', 8); cx((14, 14, 6), (sx * 34, sy * 32, 3), 'pedra', 1.4, dobra=0.8)
            for z in (50, 100):
                cx((8, 8, 9), (sx * (34 - z / 30), sy * (32 - z / 50), z), 'ferrugem', 0.6)
    for z in (50, 100, 147):
        d = 34 - z / 30
        for s in (-1, 1):
            cx((2 * d, 3, 3.6), (0, s * 31, z), 'ferrugem', 0.5); cx((3, 62, 3.6), (s * d, 0, z), 'ferrugem', 0.5)
    for z0, z1 in ((4, 48), (52, 98), (102, 146)):
        for s in (-1, 1):
            for y in (-31, 31):
                cv([(s * 33, y, z0), (-s * 31, y, z1)], [1.1, 1.1], 'ferro_escuro', 6)
            for x in (-31, 31):
                cv([(x, s * 31, z0), (x, -s * 30, z1)], [1.1, 1.1], 'ferro_escuro', 6)
        an(4, 1, (0, -31, (z0 + z1) / 2), 'ferrugem_clara', (r(90), 0, 0))
    for i in range(13):   # estrado
        w = 2 * math.sqrt(max(80, 46 ** 2 - (-45 + i * 7.5) ** 2))
        cx((7, w, 3.4), (-45 + i * 7.5, 0, 152), rnd.choice(MAD), 0.6)
    R0, z0, h = 42, 154, 60
    tb(R0, R0, h, (0, 0, z0 + h / 2), 'ch_lata', lados=36)
    for k in range(8):   # emendas em pé
        a = -math.pi / 2 + (k - 3.5) * 0.44
        cx((2.4, 1.6, h), (math.cos(a) * (R0 + 0.2), math.sin(a) * (R0 + 0.2), z0 + h / 2), 'lata', 0.5, (0, 0, a + math.pi / 2))
        for i in range(8):
            bl(0.8, (math.cos(a) * (R0 + 1.2), math.sin(a) * (R0 + 1.2), z0 + 4 + i * 7.6), 'ferro_escuro', seg=6)
    for z in (2, 20, 40, 59):
        an(R0 + 0.6, 1.5, (0, 0, z0 + z), 'ferrugem_clara' if z in (20, 40) else 'ferrugem')
        for k in range(20):
            a = -math.pi * k / 19
            bl(0.9, (math.cos(a) * (R0 + 2), math.sin(a) * (R0 + 2), z0 + z), 'ferro_escuro', seg=6)
    # tampa em gomos, alçapão
    n = 14
    for k in range(n):
        a, b = k / n * 6.283, (k + 1) / n * 6.283
        malha([(math.cos(a) * (R0 + 4), math.sin(a) * (R0 + 4), z0 + h), (math.cos(b) * (R0 + 4), math.sin(b) * (R0 + 4), z0 + h), (0, 0, z0 + h + 17)], [(0, 1, 2)], ('ch_fer', 'ch_fer', 'ch_lata')[k % 3], liso=False)
        cv([(math.cos(a) * (R0 + 4), math.sin(a) * (R0 + 4), z0 + h + 0.6), (0, 0, z0 + h + 17.4)], [1, 0.8], 'ferrugem', 5)
    bl(5, (0, 0, z0 + h + 17), 'ferrugem_clara', (1, 1, 0.7)); tb(1, 0.8, 16, (0, 0, z0 + h + 26), 'metal', lados=6)
    malha([(0, 0, z0 + h + 33), (0, 0, z0 + h + 25), (15, -3, z0 + h + 28)], [(0, 1, 2)], 'toldo', liso=False)
    # a gota pintada na frente
    x, F = -6, -R0 - 0.7
    for dz, w in ((8, 1.8), (5.6, 4), (3.2, 7), (0.8, 9.6), (-1.6, 11), (-4, 10.6), (-6.4, 7.4)):
        cx((w, 3, 2.6), (x, F + 0.2, z0 + 29.6 + dz), 'reboco_branco', 0.4)
    # vazamento: remendo, fio d'água, poça com capim verde
    cx((12, 1.6, 9), (-20, -38, z0 + 12), 'zinco', 0.5, (0, r(8), r(-28))); cv([(-20, -39.6, z0 + 6), (-20.6, -41, 140), (-21, -42, 70), (-21, -42, 2)], [0.8, 0.7, 0.6, 0.6], 'azul_c', 5)
    bl(1, (-21, -42, 0), 'agua_c', (15, 8, 1), 20); bl(1, (-24, -42.6, 0.7), 'azul_c', (5, 2, 0.8), 12)
    for i in range(22):
        a = rnd.uniform(0, 6.28); x, y = -21 + math.cos(a) * 16, -42 + math.sin(a) * 8.6
        cv([(x, y, 0), (x + rnd.uniform(-2, 2), y - 1, 6), (x + rnd.uniform(-5, 5), y - 1, rnd.uniform(8, 13))], [1.1, 0.9, 0.2], 'folha_palmeira' if i % 3 else 'folha_escura', 4)
    # escada com gaiola
    for s in (-1, 1):
        cv([(18 + s * 6.5, -38, 0), (18 + s * 6.5, -45, z0 + h + 6), (18 + s * 6.5, -36, z0 + h + 9)], [1.3, 1.3, 1.3], 'metal', 6)
    for k in range(27):
        cx((13, 2, 1.8), (18, -38 - 7 * k / 27, 8 + k * 7.9), 'metal' if k % 5 else 'ferrugem', 0.3)
    for z in (96, 122, 148, 174, 200):
        an(9.5, 0.7, (18, -46, z), 'ferrugem', esc=(1, 0.95, 1))
    # cano, registro vermelho e torneira com balde
    cv([(-24, -20, 152), (-24, -33, 140), (-24, -34, 40), (-24, -36, 24), (-34, -46, 22)], [2.4] * 5, 'metal', 8)
    for z in (60, 104):
        an(2.8, 0.9, (-24, -33.6, z), 'ferrugem')
    an(6, 1.1, (-24, -41, 44), 'pimenta', (r(90), 0, 0)); tb(1.2, 1.2, 7, (-24, -38, 44), 'ferro_escuro', (r(90), 0, 0), 6)
    for k in range(3):
        cx((11, 1.2, 1.4), (-24, -41, 44), 'pimenta', 0.3, (0, r(k * 60), 0))
    tb(5, 6.4, 11, (-36, -48, 5.5), 'zinco', lados=14); an(6.4, 0.7, (-36, -48, 11), 'zinco_e'); tb(5.6, 5.6, 0.8, (-36, -48, 9.6), 'agua_c', lados=14)
    capim(((-40, 40),), -34, 10, rnd); pedrinhas((-44, 44), -46, -30, 6, rnd)


@peca('poco', 1.6)
def poco():
    """O poço: três fiadas de pedra, chão calçado, telhadinho de palha e tábua, sarilho com a corda gasta e dois baldes."""
    rnd = random.Random(67)
    for i in range(34):   # calçada em volta
        a, q = rnd.uniform(0, 6.28), rnd.uniform(35, 50)
        cx((rnd.uniform(7, 12), rnd.uniform(5, 9), 2.4), (math.cos(a) * q, math.sin(a) * q * 0.94, 0.6), rnd.choice(('pedra', 'pedra_escura', 'pedra')), 1.6, (0, 0, a), 0.8)
    for fila, (z, rr, n) in enumerate(((3.4, 31, 17), (10, 30, 16), (16.4, 30, 15))):
        for k in range(n):
            a = (k + fila * 0.5) / n * 6.283
            cx((6.283 * rr / n - 0.6, 8.4 + rnd.uniform(-0.8, 0.8), 6.8), (math.cos(a) * rr, math.sin(a) * rr, z), ('pedra', 'pedra', 'pedra_escura', 'ruina')[(k * 3 + fila) % 4], 1.6, (0, 0, a + math.pi / 2), 0.7)
    tb(26, 26, 1, (0, 0, 12), 'agua', lados=32); tb(27, 26, 7, (0, 0, 8.4), 'vidro', lados=32)
    for k, (x, y, w) in enumerate(((-6, -4, 13), (7, 4, 9), (-2, 9, 7))):
        cx((w, 0.9, 0.6), (x, y, 12.6), 'agua_c' if k else 'azul_c', 0.2)
    for k in range(9):   # musgo do lado da sombra
        a = rnd.uniform(-2.9, -0.4); bl(rnd.uniform(1.4, 2.6), (math.cos(a) * 34, math.sin(a) * 34, rnd.uniform(2, 13)), 'musgo', (1.4, 1, 0.8), 8)
    for s in (-1, 1):
        cx((6, 6, 64), (36 * s, 0, 32), 'madeira', 1, dobra=0.5); cx((9, 17, 6), (36 * s, 0, 3), 'madeira_escura', 1)
        cx((3.4, 3.4, 19), (31 * s, 0, 54), 'madeira_escura', 0.6, (0, r(40 * s), 0))
        for z in (12, 50):
            an(4.4, 0.8, (36 * s, 0, z), 'corda', esc=(1, 1, 1.6))
    # sarilho
    tb(3, 3, 84, (0, 0, 46), 'madeira_escura', (0, r(90), 0), 10)
    for k in range(9):
        an(4, 0.95, (-8 + k * 1.9, 0, 46), 'corda', (0, r(90), 0))
    tb(0.8, 0.8, 21, (3, -4, 35), 'corda', lados=6)
    cv([(42, 0, 46), (46, 0, 46), (47, -7, 39), (52, -7.4, 39)], [1.3, 1.3, 1.2, 1.5], 'ferro_escuro', 7)
    # balde pendurado e balde na beira
    for x, y, z in ((3, -4, 16.6), (-24, -33, 1)):
        tb(5, 6.4, 9.6, (x, y, z + 4.8), 'madeira', lados=14)
        for q in (1.6, 7.6):
            an(5.2 + q * 0.13, 0.55, (x, y, z + q), 'ferro_escuro')
        an(5.8, 0.5, (x, y, z + 9.6), 'ferro_escuro', (r(90), 0, 0)); tb(5.6, 5.6, 0.6, (x, y, z + 8.6), 'agua_c', lados=14)
    # telhado: tábuas embaixo e palha em cima, em três camadas desfiadas
    for s in (-1, 1):
        cx((88, 39, 2), (0, s * 16, 61), 'madeira_escura', 0.6, (r(-35 * s), 0, 0))
    for j in range(4):
        for i in range(40):
            x = -45 + i * 90 / 39 + rnd.uniform(-0.8, 0.8); u = 33 - j * 8.6 + rnd.uniform(-1.4, 1.4)
            y0, y1 = -u, -max(0, u - 13)
            cv([(x, y1, 73.4 - (-y1) * 0.7 + j * 0.3), (x + rnd.uniform(-0.6, 0.6), (y0 + y1) / 2, 74.4 - (-(y0 + y1) / 2) * 0.7), (x + rnd.uniform(-1, 1), y0, 73 - u * 0.7)], [1.3, 1.5, 0.7], ('palha_t', 'palha_e', 'palha_t', 'galho')[(i * 3 + j) % 4], 5)
    cx((90, 30, 2), (0, 14, 64), 'palha_e', 0.8, (r(-35), 0, 0), 0.8)
    tb(2.6, 2.4, 95, (0, 0, 75), 'galho', (0, r(90), 0), 9)
    for x in (-36, -12, 12, 36):
        an(3.4, 0.7, (x, 0, 75), 'corda', (0, r(90), 0))
    cx((13, 8, 0.8), (17, -19, 63.5), 'pano_azul', 0.3, (r(35), 0, r(8)), 0.5)
    # coisas de quem usa: caneca, jarro, pano, planta que bebe o que cai
    cv([(-37, -3.4, 41), (-37, -7, 40)], [0.6, 0.6], 'ferro_escuro', 5); tb(2, 2.4, 4.6, (-37, -7.6, 36), 'metal', lados=10); an(1.4, 0.4, (-34.6, -7.6, 36), 'metal', (r(90), 0, 0))
    pote(28, -37, 14, 5.4); pote(38, -33, 10, 4); vaso(-41, -26, 0, 4.4, rnd, 'flor')
    lampiao(33, -2, 40)
    for i in range(20):
        a = rnd.uniform(-3, -0.2); x, y = math.cos(a) * 38, math.sin(a) * 38
        cv([(x, y, 0), (x + rnd.uniform(-2, 2), y - 1, 4), (x + rnd.uniform(-4, 4), y - 1, rnd.uniform(5, 9))], [0.8, 0.6, 0.2], 'folha_palmeira' if i % 2 else 'palha_t', 4)
    areia(0, 0, 50, 42, 5)


@peca('cisterna')
def cisterna():
    """A cisterna: tanque de chapa com pernas de dormente, torneira com balde, e a barraca da Dona Celeste ao lado."""
    rnd = random.Random(71); X, Y = -40, 20
    for x in (-72, -8):
        for y in (-10, 50):
            cx((7, 7, 82), (x, y, 41), 'madeira_escura', 1, dobra=0.6); cx((13, 13, 6), (x, y, 3), 'pedra', 1.6, dobra=0.8)
            an(5.4, 0.9, (x, y, 66), 'corda', esc=(1, 1, 1.8))
    for y in (-13, 53):
        for a in (30, -30):
            cx((74, 3, 4.4), (X, y - (a > 0), 40), 'madeira', 0.6, (0, r(a), 0), 0.4)
        cx((78, 5, 6), (X, y, 76), 'madeira', 0.8, dobra=0.5)
    for i in range(13):
        x = -45 + i * 7.5
        w = 2 * math.sqrt(max(60, 49 ** 2 - x ** 2)); cx((7, w, 3.6), (X + x, Y, 80), rnd.choice(('madeira', 'galho', 'madeira_escura')), 0.6)
    R0, z0, h = 46, 82, 68
    tb(R0, R0, h, (X, Y, z0 + h / 2), 'bus_m', lados=40)
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.39
        cx((2.2, 1.6, h), (X + math.cos(a) * R0, Y + math.sin(a) * R0, z0 + h / 2), 'lata', 0.4, (0, 0, a + math.pi / 2))
        for i in range(9):
            bl(0.8, (X + math.cos(a) * (R0 + 1), Y + math.sin(a) * (R0 + 1), z0 + 4 + i * 7.6), 'ferro_escuro', seg=6)
    for z in (1.5, 23, 45, 67):
        an(R0 + 0.6, 1.4, (X, Y, z0 + z), 'metal' if z in (23, 45) else 'ferrugem')
        for k in range(22):
            a = -math.pi * k / 21
            bl(0.9, (X + math.cos(a) * (R0 + 1.9), Y + math.sin(a) * (R0 + 1.9), z0 + z), 'ferro_escuro', seg=6)
    n = 16
    for k in range(n):
        a, b = k / n * 6.283, (k + 1) / n * 6.283
        malha([(X + math.cos(a) * 49, Y + math.sin(a) * 49, z0 + h), (X + math.cos(b) * 49, Y + math.sin(b) * 49, z0 + h), (X, Y, z0 + h + 12)], [(0, 1, 2)], ('ch_fer', 'ch_fer', 'ch_zinco', 'ch_fer', 'ch_lata')[k % 5], liso=False)
        cv([(X + math.cos(a) * 49, Y + math.sin(a) * 49, z0 + h + 0.4), (X, Y, z0 + h + 12.4)], [1, 0.8], 'ferrugem', 5)
    cx((21, 17, 4), (X + 17, Y - 14, z0 + h + 9), 'zinco', 1, (r(14), r(10), 0)); an(3, 0.7, (X + 17, Y - 19, z0 + h + 11), 'ferro_escuro')
    bl(4, (X, Y, z0 + h + 13), 'ferrugem_clara')
    # ondas azuis pintadas: aqui tem água
    for z in (30, 37):
        pts = [(X - 21 + i * 2.6, Y - math.sqrt(R0 ** 2 - (-21 + i * 2.6) ** 2) - 0.6, z0 + z + math.sin(i * 0.95) * 2.2) for i in range(17)]
        cv(pts, [1.2] * len(pts), 'reboco_branco', 5)
    # escada, cano, torneira, balde e poça
    escada_mao(2, -30, -27, 0, 156, 13)
    cv([(X, -15, 82), (X, -20, 76), (X, -20, 28), (X, -27, 24)], [2.4] * 4, 'metal', 8); cx((9, 1.6, 2), (X, -23, 31), 'pimenta', 0.5); tb(1, 1, 5, (X, -22, 29), 'ferro_escuro', lados=6)
    for z in (44, 62):
        an(2.8, 0.8, (X, -20, z), 'ferrugem')
    tb(5.6, 7, 12, (X, -31, 6.4), 'zinco', lados=16); an(7, 0.7, (X, -31, 12.4), 'zinco_e'); tb(6.2, 6.2, 0.7, (X, -31, 11), 'azul_c', lados=16); tb(0.7, 0.7, 11, (X, -28.6, 18), 'azul_c', lados=6)
    bl(1, (X - 4, -36, 0), 'agua_c', (17, 7, 0.9), 20)
    for i in range(18):
        x, y = X - 4 + rnd.uniform(-19, 19), -33 + rnd.uniform(-7, 6)
        cv([(x, y, 0), (x + rnd.uniform(-2, 2), y, 5), (x + rnd.uniform(-4, 4), y - 1, rnd.uniform(6, 11))], [1, 0.8, 0.2], 'folha_palmeira' if i % 3 else 'folha_escura', 4)
    tambor(-88, -22, 0, 31, 11, 'azul_m', 'azul_c')
    # a barraca: postes, toldo de listras com franja, tudo pendurado e a bancada cheia
    for s in (-1, 1):
        cv([(60 + 46 * s, -42, 0), (60 + 46 * s, -42, 82)], [2.4, 2], 'galho', 8); cv([(60 + 46 * s, 30, 0), (60 + 46 * s, 30, 94)], [2.4, 2], 'galho', 8)
        cv([(60 + 46 * s, -42, 80), (60 + 46 * s, 30, 92)], [1.6, 1.6], 'galho', 7)
        an(3, 0.8, (60 + 46 * s, -42, 76), 'corda', esc=(1, 1, 1.8))
    pano(7, 113, -47, 36, 93, 5, ['pano_azul', 'toldo2'], 8.9, 10)
    for i in range(12):
        m = 'pano_azul' if i % 2 == 0 else 'toldo2'
        cx((8.4, 1.4, 9 - (i % 3)), (11.4 + i * 8.85, -47.4, 78.4 - (i % 3) * 0.4), m, 1.4)
    cx((15, 11, 0.8), (84, -28, 88), 'toldo', 0.3, (r(8), 0, r(-9)), 0.4)
    tabuas(18, 102, -46, 0, 27, rnd, 9, MAD); cx((86, 22, 24), (60, -33, 13), 'madeira_escura', 1)
    for i in range(4):
        cx((89, 6.4, 3), (60, -43 + i * 6.6, 28.6), ('madeira', 'galho')[i % 2], 0.6, dobra=0.4)
    cx((26, 1.2, 17), (60, -48, 19), 'pano_roxo', 0.5, dobra=0.8); cx((26, 1.4, 3), (60, -48.4, 13), 'ocre', 0.4)
    for k, x in enumerate((25, 42, 77, 95)):   # cestos: tâmara, pimenta, limão, pão
        tb(6, 7.6, 7, (x, -38, 33.6), 'galho', lados=14); an(7.6, 1, (x, -38, 37), 'palha_t'); an(6.8, 0.7, (x, -38, 33), 'palha_t')
        for i in range(14):
            a, q = i * 2.4, math.sqrt(i / 14) * 6
            bl(2 if k != 3 else 2.8, (x + math.cos(a) * q, -38 + math.sin(a) * q, 38.4 + (6 - q) * 0.24), ('tamara', 'pimenta', 'ocre', 'jarro')[k], (1.2, 0.9, 0.8), 8)
    pote(59, -34, 15, 6, z=30); pote(68, -42, 9, 3.6, z=30, faixa='azul_c')
    cv([(52, -38, 30), (52, -38, 44)], [0.8, 0.8], 'ferro_escuro', 6)   # a balança de pratos
    cv([(45, -39, 43), (52, -39, 44.4), (59, -39, 42)], [0.7] * 3, 'ocre', 6)
    for x, z in ((45, 35), (59, 47)):
        tb(3, 3.8, 1.4, (x, -39.6, z - 1), 'ocre', lados=12); cv([(x, -39.6, z), (x, -39.4, z + 7)], [0.35, 0.35], 'ocre', 4)
    for i, (x, m, n) in enumerate(((22, 'pimenta', 8), (32, 'palha_t', 5), (90, 'pimenta', 7), (99, 'folha_escura', 5))):   # o que seca pendurado
        for k in range(n):
            bl(2.2, (x + (k % 2) * 2.4 - 1.2, -40, 76 - k * 3), m, (0.8, 0.8, 1.4), 8)
    lampiao(60, -34, 66)
    saco(116, -22, 0, 11, 'pano'); saco(122, -37, 0, 9, 'palha_t', 'toldo2'); caixote(-2, -46, 0, 15, 8)
    cx((22, 9, 3), (34, -58, 11), 'madeira', 0.7)
    for x in (26, 42):
        cx((3, 7, 10), (x, -58, 5), 'madeira_escura', 0.6)
    for x, y, rx, ry, q in ((-40, 20, 62, 46, 6), (60, 0, 62, 44, 4)):
        areia(x, y, rx, ry, q)
    capim(((-80, -60), (-20, 0)), -14, 14, rnd)


@peca('estabulo', 1.6)
def estabulo():
    """O estábulo da Guilda: lona remendada nos postes, cerca de tora, cocho, bebedouro, feno e arreio pendurado."""
    rnd = random.Random(73)
    for i in range(150):   # palha no chão
        x, y = rnd.uniform(-98, 98), rnd.uniform(-46, 48); a = rnd.uniform(0, 3.14); q = rnd.uniform(2, 4.5)
        cv([(x - math.cos(a) * q, y - math.sin(a) * q, 0.5), (x + math.cos(a) * q, y + math.sin(a) * q, 0.7)], [0.6, 0.5], ('palha_t', 'palha_e', 'ocre')[i % 3], 4)
    for x in (-100, 0, 100):
        for y in (-50, 50):
            if x == 0 and y < 0:
                continue
            cv([(x, y, 0), (x + rnd.uniform(-1, 1), y, 36), (x, y, 74 + y * 0.14)], [3.2, 2.8, 2.5], 'galho', 8); an(3.6, 0.9, (x, y, 66 + y * 0.14), 'corda', esc=(1, 1, 1.8))
    # lona: faixas de pano costurado, cedendo entre os postes
    nx, ny = 54, 20; v, f, m = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = -107 + i * 214 / nx, -57 + j * 114 / ny
            cede = 6 * abs(math.sin((x + 100) / 100 * math.pi)) * math.sin(j / ny * math.pi) + 1.4 * abs(math.sin((x + 100) / 100 * math.pi)) - rnd.uniform(0, 0.3)
            v.append((x, y - (1.6 * math.sin(i * 0.9) if j == 0 else 0), 75 + y * 0.14 - cede))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i; f.append((a, a + 1, a + nx + 2, a + nx + 1)); m.append(('lona_m', 'lona_tenda', 'lona_m', 'pano')[(i // 9) % 4])
    malha(v, f, m)
    def zl(x, y): return 75 + y * 0.14 - 6 * abs(math.sin((x + 100) / 100 * math.pi)) * math.sin((y + 57) / 114 * math.pi)
    for i in range(1, 6):
        x = -107 + i * 9 * 214 / nx
        cv([(x, -57 + j * 11.4, zl(x, -57 + j * 11.4) + 0.4) for j in range(11)], [0.5] * 11, 'corda', 4)
    for x, y, w, h, mm, g in ((-62, -18, 20, 15, 'pano_azul', 9), (38, 14, 17, 21, 'toldo', -7), (74, -30, 16, 12, 'verde_v', 5)):
        cx((w, h, 0.8), (x, y, zl(x, y) + 1), mm, 0.4, (r(8), 0, r(g)), 0.5)
        for k in range(5):
            for s in (-1, 1):
                cx((0.8, 2.6, 0.7), (x - w / 2 + (k + 0.5) * w / 5, y + s * h / 2, zl(x, y) + 1.4), 'corda', 0.2)
    for i in range(27):
        x = -105 + i * 8.08; cx((7.8, 1.2, 6 + (i * 5) % 4), (x, -57, 63.5 + (i * 5 % 4) * -0.4 - 1.4 * abs(math.sin((x + 100) / 100 * math.pi))), 'lona_e' if i % 2 else 'lona_tenda', 0.8)
    for x in (-107, 107):   # cordas esticadas
        for y in (-56, 56):
            cv([(x, y, 75 + y * 0.14), (x * 1.13, y * 1.12, 1)], [0.6, 0.6], 'corda', 5); cx((2.4, 2.4, 7), (x * 1.13, y * 1.12, 2.4), 'madeira_escura', 0.5, (0, r(12 if x > 0 else -12), 0))
    # cerca de tora roliça, com moirão
    for y in (-60, 60):
        for i in range(6):
            x = -110 + i * 44
            cv([(x, y, 0), (x + 0.6, y, 33)], [2.6, 2.2], 'madeira_escura', 8); bl(2.3, (x + 0.6, y, 33), 'madeira', seg=8)
            if i < 5:
                for z in (12, 25):
                    cv([(x - 1, y - 1.4, z + rnd.uniform(-1.5, 1.5)), (x + 22, y - 1.6, z + rnd.uniform(-1.4, 1)), (x + 45, y - 1.4, z + rnd.uniform(-1.5, 1.5))], [1.7, 1.5, 1.5], ('madeira', 'galho')[(i + z) % 2], 7)
            for z in (12, 25):
                an(2.8, 0.6, (x, y, z), 'corda', esc=(1, 1, 1.5))
    for z in (12, 25):
        for x in (110,):
            cv([(x, -60, z), (x, 0, z - 1), (x, 60, z)], [1.7, 1.5, 1.6], 'madeira', 7)
    # cocho com feno, bebedouro de tora
    cx((60, 15, 3), (-40, 40, 4), 'madeira_escura', 0.8)
    for s in (-1, 1):
        cx((62, 2.2, 10), (-40, 40 + s * 7, 8), 'madeira', 0.7, (r(-8 * s), 0, 0), 0.4); cx((2.4, 15, 10), (-40 + s * 30, 40, 8), 'madeira', 0.7)
    for i in range(70):
        x, y = -40 + rnd.uniform(-27, 27), 40 + rnd.uniform(-5, 4)
        cv([(x, y, 10), (x + rnd.uniform(-5, 5), y + rnd.uniform(-3, 3), 15), (x + rnd.uniform(-9, 9), y - rnd.uniform(0, 5), rnd.uniform(11, 17))], [0.8, 0.7, 0.3], ('palha_t', 'ocre', 'palha_e')[i % 3], 4)
    cx((52, 17, 9), (50, 40, 5), 'madeira_escura', 2, dobra=0.7); cx((45, 11, 1.4), (50, 40, 9.4), 'agua_c', 0.4); cx((13, 1, 0.6), (44, 38, 10.4), 'azul_c', 0.2)
    # fardos de feno, sela na cerca, balde, forcado, lampião, ferraduras
    for x, y, z, g in ((78, -26, 0, 4), (86, -40, 0, -7), (80, -32, 15, 12)):
        with grupo((x, y, z), (0, 0, r(g))):
            cx((26, 15, 14), (0, 0, 7), 'palha_e', 2.6, dobra=1.2)
            for i in range(34):
                a, b = rnd.uniform(-12, 11), rnd.uniform(1, 14); cv([(a, -7.6, b), (a + rnd.uniform(-4, 4), -8.6, b + rnd.uniform(-1.4, 1.4))], [0.6, 0.5], ('palha_t', 'ocre')[i % 2], 4)
            for i in range(22):
                a, b = rnd.uniform(-12, 11), rnd.uniform(-7, 6); cv([(a, b, 14), (a + rnd.uniform(-4, 4), b + 1, 14.6)], [0.6, 0.5], ('palha_t', 'ocre')[i % 2], 4)
            for a in (-7, 7):
                cx((1.2, 16, 15), (a, 0, 7.2), 'corda', 0.4)
    bl(1, (-66, -61, 28), 'couro', (12, 6, 3.4), 16); cx((14, 1.6, 11), (-66, -65.6, 21), 'couro', 2, dobra=0.5); cx((22, 11, 2), (-66, -61, 25.6), 'toldo', 1, dobra=0.7); bl(2.2, (-58, -61, 32), 'couro', seg=8); an(2.6, 0.6, (-66, -66.8, 11), 'metal', (r(90), 0, 0), (1, 1, 1.1)); cx((1.2, 1, 7), (-66, -66.6, 16), 'couro', 0.2)
    tb(5, 6.2, 11, (-94, -44, 5.5), 'zinco', lados=14); an(6.2, 0.6, (-94, -44, 11), 'zinco_e')
    cv([(-104, -50, 0), (-101, -46, 54)], [1.1, 1], 'madeira', 6)
    for q in (-3, 0, 3):
        cv([(-101, -46, 54), (-101 + q, -46.6, 57), (-101 + q, -47, 66)], [0.6, 0.6, 0.4], 'ferro_escuro', 5)
    lampiao(100, -52, 46)
    for i in range(3):
        an(2.6, 0.7, (-100, -53.6, 58 - i * 8), 'metal', (r(90), 0, 0))
    areia(0, 0, 118, 66, 3)


@peca('tenda', 1.6)
def tenda():
    """Barraca de lona: pano costurado e remendado, abas da entrada amarradas, cama de pele e lampião lá dentro."""
    rnd = random.Random(79); Y0, Y1, H, W = -46, 54, 72, 47
    n, k = 26, 22
    for s in (-1, 1):   # as duas águas, cedendo entre a cumeeira e o chão
        v, f, m = [], [], []
        for j in range(n + 1):
            for i in range(k + 1):
                u, y = i / k, Y0 + (Y1 - Y0) * j / n
                q = math.sin(u * math.pi) * (4.6 + 1.6 * math.sin(j * 0.9)) + 0.5 * math.sin(j * 1.7 + i)
                z = H * (1 - u) + 2 * math.sin(j / n * math.pi) * -(1 - u)
                v.append((s * (W * u - q * 0.8), y, max(0, z - q * 0.55)))
        for j in range(n):
            for i in range(k):
                a = j * (k + 1) + i; f.append((a, a + 1, a + k + 2, a + k + 1)); m.append(('lona_m', 'lona_tenda', 'lona_m')[(j // 6) % 3])
        malha(v, f, m)
        for j in range(6, n, 6):   # costura
            cv([(v[j * (k + 1) + i][0] + s * 0.5, v[j * (k + 1) + i][1], v[j * (k + 1) + i][2] + 0.5) for i in range(0, k + 1, 2)], [0.55] * (k // 2 + 1), 'lona_e', 4)
    def p(s, u, y): return (s * (W * u - math.sin(u * math.pi) * 4.6 * 0.8), y, H * (1 - u) - math.sin(u * math.pi) * 2.6)
    # remendos com pontos grandes
    for s, u, y, w, h, mm, g in ((-1, 0.42, -20, 17, 14, 'toldo', 8), (1, 0.55, -8, 15, 19, 'pano_azul', -10), (-1, 0.72, 16, 15, 12, 'verde_v', -5)):
        x, yy, z = p(s, u, y)
        with grupo((x + s * 1.2, yy, z + 1), (0, r(56 * s), 0)):
            cx((w, h, 0.8), (0, 0, 0), mm, 0.4, (0, 0, r(g)), 0.4)
            for i in range(4):
                for q in (-1, 1):
                    cx((0.8, 3, 0.8), (-w / 2 + (i + 0.5) * w / 4, q * h / 2, 0.8), 'corda', 0.2); cx((3, 0.8, 0.8), (q * w / 2, -h / 2 + (i + 0.5) * h / 4, 0.8), 'corda', 0.2)
    # lá dentro: escuro, pele no chão, lampião aceso, rolo de cama
    malha([(-W + 3, Y0 + 14, 0), (W - 3, Y0 + 14, 0), (0, Y0 + 14, H - 5)], [(0, 1, 2)], 'brasa', liso=False)
    cx((38, 15, 2.4), (6, Y0 + 5, 1.4), 'couro', 1.2, (0, 0, r(5)), 1.2); cx((15, 7, 5), (17, Y0 + 9, 5), 'pano', 2.4, dobra=0.8); cx((22, 11, 2), (2, Y0 + 6, 3.4), 'pano_roxo', 0.8, (0, 0, r(5)), 0.8)
    tb(2.6, 2.6, 6, (-19, Y0 + 7, 5), 'luz_l', lados=10); tb(3.6, 1.2, 2.6, (-19, Y0 + 7, 9.4), 'ferro_escuro', lados=10); tb(3.4, 3.4, 1.6, (-19, Y0 + 7, 1.4), 'ferro_escuro', lados=10)
    # abas da entrada, enroladas e amarradas
    for s in (-1, 1):
        cv([(s * 1.4, Y0 - 1, H - 3), (s * 11, Y0 - 2.4, 50), (s * 21, Y0 - 3, 34), (s * 31, Y0 - 2.4, 17), (s * 41, Y0 - 1, 1)], [1.6, 3.2, 4.6, 4.2, 3], 'lona_tenda', 10)
        for q, (x, z) in enumerate(((21, 34), (34, 12))):
            an(4.8 if q == 0 else 4, 0.8, (s * x, Y0 - 3, z), 'corda', (0, r(-34 * s), 0))
    # mastros, cumeeira que passa do pano, caveira de cabrito
    for y in (Y0 - 1, Y1 + 1):
        cv([(0, y, 0), (0.8, y, 40), (0, y, H + 9)], [2, 1.8, 1.5], 'galho', 8)
    cv([(0, Y0 - 11, H + 0.4), (0, 0, H - 1.6), (0, Y1 + 8, H + 0.6)], [1.8, 1.7, 1.6], 'madeira_escura', 8)
    for y in (Y0 - 1, Y1):
        for q in range(3):
            an(2.8, 0.7, (0, y, H - 1.6 + q * 1.6), 'corda')
    bl(3.4, (0, Y0 - 5, H - 11), 'osso', (0.9, 0.6, 1), 10); tb(1.4, 2.4, 6, (0, Y0 - 5.6, H - 15), 'osso', lados=8)
    for s in (-1, 1):
        bl(0.9, (s * 1.5, Y0 - 7.2, H - 11), 'porta_escura', seg=6); cv([(s * 2, Y0 - 5, H - 8), (s * 6, Y0 - 5, H - 4), (s * 7.4, Y0 - 5, H + 1)], [1, 0.8, 0.2], 'osso', 6)
    # cordas e estacas
    for s in (-1, 1):
        for y in (Y0 + 4, 4, Y1 - 6):
            a = p(s, 0.5, y); cv([a, (s * (W + 13), y - 4, 0.6)], [0.6, 0.6], 'corda', 5); cx((2, 2, 7), (s * (W + 13), y - 4, 2.4), 'madeira_escura', 0.4, (0, r(18 * s), 0))
        for i in range(5):   # pedras segurando a barra
            D.rocha(_n(), rnd.uniform(2.6, 4.4), (s * (W + 1), Y0 + 8 + i * 19, 1.6), ('pedra', 'pedra_escura')[i % 2], RAIZ[0], (1, 1.3, 0.8), 3, i)
    cv([(0, Y0 - 8, H + 1), (-19, Y0 - 25, 0.6)], [0.6, 0.6], 'corda', 5); cx((2, 2, 7), (-19, Y0 - 25, 2.4), 'madeira_escura', 0.4)
    # na porta: caixote, cantil, faca fincada, sandálias, osso
    caixote(40, Y0 - 12, 0, 13, 9); bl(4, (39, Y0 - 13, 17), 'cantil', (1, 0.5, 1), 12); tb(1.2, 1.2, 2.4, (39, Y0 - 13, 21.6), 'tampa', lados=8)
    for s in (-1, 1):
        cx((3, 7, 1.4), (-28 + s * 2.6, Y0 - 12, 1), 'couro', 1, (0, 0, r(8 * s)))
    areia(0, 4, 72, 60, 7)


@peca('onibus', 1.75)
def onibus():
    """O ônibus da Zuleica, no Posto 7: lataria pintada e comida de ferrugem, bagageiro carregado, toldo e a banca na frente."""
    rnd = random.Random(83)
    with grupo((0, 0, 0), (0, 0, r(-4))):
        F = -36
        cx((270, 72, 78), (0, 0, 56), 'bus_m', 12, dobra=0.3); cx((250, 64, 6), (0, 0, 96), 'bus_m', 3, dobra=0.3)
        cx((264, 70, 9), (0, 0, 19), 'ch_fer', 2, dobra=0.6)
        for i in range(8):   # emendas da lataria com rebite
            x = -112 + i * 31
            cx((1.4, 1.2, 31), (x, F - 0.3, 38), 'ferrugem', 0.3)
            for z in range(6):
                bl(0.7, (x + 2.6, F - 0.7, 26 + z * 4.8), 'ferro_escuro', seg=6)
        cx((262, 1.8, 3.4), (0, F - 0.5, 54), 'toldo2', 0.4); cx((262, 1.6, 1.4), (0, F - 0.5, 50.4), 'ocre', 0.3)
        # flores pintadas na lateral, já gastas
        for x, z, q, mm in ((-116, 37, 1.5, 'toldo2'), (62, 38, 1.7, 'ocre'), (28, 34, 1.2, 'toldo2')):
            for k in range(6):
                a = k * 1.047; bl(q * 1.25, (x + math.cos(a) * q * 2, F - 0.4, z + math.sin(a) * q * 2), mm, (1, 0.4, 1), 8)
            bl(q * 1.1, (x, F - 1, z), 'toldo', (1, 0.5, 1), 8)
        # janelas: borracha, vidro, cortina; uma quebrada e tampada com tábua
        for k in range(7):
            x = -96 + k * 30
            cx((27.4, 2, 24), (x, F - 0.2, 70), 'zinco_e', 2.4); cx((23.6, 2.4, 20), (x, F - 0.6, 70), 'vidro', 2)
            if k == 4:
                for q in (-6, 1, 8):
                    cx((27, 1.6, 5), (x, F - 2.4, 70 + q), rnd.choice(('madeira', 'galho')), 0.5, (0, r(rnd.uniform(-7, 7)), 0))
            else:
                if k % 2 == 0:
                    cx((8, 1, 19), (x - 7, F - 2, 70), ('toldo', 'ocre', 'verde_v', 'pano_roxo')[k // 2], 1, dobra=0.7)
                cx((1.6, 1, 13), (x + 5, F - 2, 70.5), 'vidro_raio2', 0.3, (0, r(24), 0)); cx((1, 1, 9), (x + 8, F - 2, 70), 'vidro_raio2', 0.3, (0, r(24), 0))
            cx((25, 1.4, 1.2), (x, F - 1.8, 73), 'zinco_e', 0.2)
        # porta sanfonada, para-brisa, cara do ônibus
        cx((26, 2.4, 54), (112, F - 0.4, 46), 'zinco_e', 1)
        for s in (-1, 1):
            cx((11, 2.4, 50), (112 + s * 5.8, F - 1.4, 46), 'vidro', 0.8); cx((11, 1.2, 14), (112 + s * 5.8, F - 2.2, 27), 'ch_fer', 0.4)
        cx((1.4, 2, 50), (112, F - 2.4, 46), 'zinco', 0.3); cx((28, 11, 3), (112, F - 5, 14), 'madeira', 0.6)
        cx((2, 60, 28), (135.5, 0, 72), 'vidro', 1.5); cx((3, 2, 28), (136, 0, 72), 'zinco_e', 0.4); cx((2.6, 34, 10), (135.6, 0, 40), 'ferro_escuro', 0.6)
        for i in range(4):
            cx((3.4, 32, 1), (135.8, 0, 36.6 + i * 2.4), 'metal', 0.2)
        cx((6, 76, 8), (137, 0, 24), 'zinco', 1.5, dobra=0.5)
        for s in (-1, 1):
            tb(5.6, 5.6, 2.4, (135.6, 24 * s, 40), 'zinco', (0, r(90), 0), 14); bl(4.6, (136.6, 24 * s, 40), 'luz_l' if s < 0 else 'vidro', (0.5, 1, 1), 12)
        cv([(130, F, 84), (140, F - 7, 85), (141, F - 7, 78)], [0.8] * 3, 'ferro_escuro', 5); cx((2.4, 6, 10), (141, F - 7, 72), 'zinco', 0.8)
        # rodas murchas
        for x in (-84, 84):
            tb(20, 20, 3, (x, F + 1, 16), 'porta_escura', (r(90), 0, 0), 26)
            tb(17, 17, 9, (x, F - 1, 14), 'borracha', (r(90), 0, 0), 26); an(15, 1, (x, F - 5.6, 14), 'carvao', (r(90), 0, 0)); tb(9.4, 9.4, 2, (x, F - 5.6, 14), 'zinco', (r(90), 0, 0), 18); an(9.4, 0.8, (x, F - 6.4, 14), 'ferrugem', (r(90), 0, 0)); tb(3, 3, 3, (x, F - 6.6, 14), 'ferrugem', (r(90), 0, 0), 10)
            for k in range(5):
                a = k * 1.257; bl(1, (x + math.cos(a) * 6, F - 7, 14 + math.sin(a) * 6), 'ferro_escuro', seg=6)
        # bagageiro
        for x in (-110, -55, 0, 55, 110):
            cx((3, 66, 2.4), (x, 0, 101), 'metal', 0.5)
        for y in (-32, 32):
            for z in (103, 109):
                cx((226, 1.8, 1.8), (0, y, z), 'metal', 0.4)
            for i in range(12):
                cx((1.8, 1.8, 9), (-112 + i * 20.4, y, 104.6), 'metal', 0.3)
        for x in (-113, 113):
            for z in (103, 109):
                cx((1.8, 66, 1.8), (x, 0, z), 'metal', 0.4)
        caixote(-84, 6, 102, 30, 4); caixote(-52, 12, 102, 23, -8); caixote(-55, 14, 125, 17, 10)
        saco(-28, 2, 102, 11, 'pano'); saco(-14, 12, 102, 10, 'palha_t')
        cx((62, 44, 18), (34, 4, 111), 'lona_m', 7, dobra=1.4)
        for x in (18, 34, 50):
            cx((1.4, 46, 19.4), (x, 4, 111), 'corda', 3)
        tambor(86, 12, 102, 27, 11); pneu(98, -14, 106, 9)
        with grupo((-2, -10, 108), (0, 0, r(12))):
            tb(3.6, 3.6, 34, (0, 0, 0), 'pano_roxo', (0, r(90), 0), 12); an(3.8, 0.7, (-9, 0, 0), 'corda', (0, r(90), 0)); an(3.8, 0.7, (9, 0, 0), 'corda', (0, r(90), 0))
        tb(0.8, 0.5, 46, (118, 24, 122), 'metal', lados=5); malha([(118, 24, 144), (118, 24, 134), (132, 20, 138)], [(0, 1, 2)], 'toldo', liso=False)
        # toldo listrado com franja, varas, lâmpadas
        for k in range(11):
            m = 'toldo' if k % 2 else 'toldo2'
            cx((12, 58, 1.8), (-68 + k * 12, -62, 80 + math.sin(k * 0.8) * 0.8), m, 0.6, (r(16), 0, 0), 0.7); cx((11.6, 1.3, 7 - k % 3), (-68 + k * 12, -90, 68 + (k % 3) * 0.5), m, 1.2)
        cx((14, 10, 0.8), (-8, -66, 81), 'pano_azul', 0.3, (r(16), 0, r(-9)))
        for x in (-72, 56):
            cv([(x, -90, 0), (x + 1, -90, 40), (x, -90, 74)], [2, 1.8, 1.6], 'galho', 8); an(2.6, 0.7, (x, -90, 66), 'corda', esc=(1, 1, 1.8))
        fio = [(-68 + i * 6, -91.4, 64 - 5 * abs(math.sin(i / 20 * 3 * math.pi))) for i in range(21)]
        cv(fio, [0.45] * 21, 'ferro_escuro', 4)
        for i in (2, 5, 9, 12, 16, 18):
            q = fio[i]; bl(1.7, (q[0], q[1], q[2] - 2.6), 'luz_l', seg=8); tb(0.9, 0.9, 1.6, (q[0], q[1], q[2] - 0.8), 'ferro_escuro', lados=6)
        # a banca da Zuleica
        tabuas(-52, 32, -79, 0, 25, rnd, 9, MAD); cx((84, 15, 24), (-10, -70, 12), 'madeira_escura', 1)
        for i in range(3):
            cx((91, 6.6, 2.6), (-10, -77 + i * 6.8, 27), ('madeira', 'galho')[i % 2], 0.6, dobra=0.4)
        cx((24, 1, 13), (-10, -80.6, 19), 'toldo', 0.4, dobra=0.6); cx((24, 1.2, 2), (-10, -81, 15), 'ocre', 0.3)
        for i in range(12):
            a, q = i * 2.4, math.sqrt(i / 12) * 5; bl(2.1, (-43 + math.cos(a) * q, -73 + math.sin(a) * q, 32.4), 'pimenta' if i % 3 else 'ocre', seg=8)
        tb(5.4, 7, 4, (-43, -73, 30), 'galho', lados=14)
        pote(-27, -71, 12, 4.4, z=28); pote(-17, -75, 8.6, 3.2, z=28, faixa='azul_c'); caixote(-3, -72, 28.4, 9, 6)
        for i, m in enumerate(('garrafa_verde', 'garrafa_ambar', 'vidro_raio', 'garrafa_verde')):
            tb(1.7, 1.7, 6.6, (7 + i * 4.4, -70 - (i % 2) * 4, 31.6), m, lados=9); tb(0.7, 0.7, 3, (7 + i * 4.4, -70 - (i % 2) * 4, 36), m, lados=7)
        bl(4.2, (29, -73, 32.6), 'cantil', (1, 0.55, 1), 12); tb(1.1, 1.1, 2, (29, -73, 37), 'tampa', lados=8)
        cx((25, 10, 2.4), (72, -76, 13), 'madeira', 0.6)   # banquinho e caixa de som velha
        for x in (62, 82):
            cx((2.4, 8, 12), (x, -76, 6), 'madeira_escura', 0.5)
        cx((13, 6, 9), (72, -75, 19), 'toldo', 1.4); tb(2.4, 2.4, 1, (69, -78.4, 19), 'ferro_escuro', (r(90), 0, 0), 12); cx((4, 1, 2), (75.4, -78.4, 21), 'luz_l', 0.2); cv([(77, -75, 23), (84, -75, 33)], [0.4, 0.3], 'metal', 4)
        vaso(-86, -58, 0, 7, rnd, 'babosa'); vaso(-99, -52, 0, 5, rnd, 'flor'); pneu(-104, -62, 4, 8)
        for x, y, rx, ry, h in ((-84, 40, 40, 22, 20), (84, 42, 36, 20, 18), (-124, -20, 24, 28, 12), (132, 30, 22, 24, 11), (-84, -38, 30, 9, 8), (88, -38, 30, 9, 7)):
            areia(x, y, rx, ry, h)
        capim(((-126, -62), (62, 104)), F - 4, 26, rnd)


@peca('nave', 1.6)
def nave():
    """O casco da nave de Sefar meio enterrado: chapas rebitadas, o rombo do porão com as costelas, vigias e o mastro quebrado."""
    rnd = random.Random(89)
    with grupo((0, 0, 0), (r(-12), 0, r(-8))):
        A, B, H = 150, 46, 42
        def ponto(a, e, d=0):   # a: ao longo (0 = popa, pi = proa); e: em volta (0 = de lado para a câmera)
            x = math.cos(a); q = math.sin(a) ** 0.72 if 0 < a < math.pi else 0
            return (x * A * -1, -math.cos(e) * (B + d) * q, 14 + math.sin(e) * (H + d) * q)
        NX, NE = 60, 20; v, f, m = [], [], []
        for i in range(NX + 1):
            for j in range(NE + 1):
                v.append(ponto(i / NX * math.pi, -0.95 + j / NE * 2.6))
        def furo(i, j): return ((i - 32) / 4.6) ** 2 + ((j - 8.4) / 3.6) ** 2 < 1 + 0.3 * math.sin(i * 2.7 + j * 1.3) or (i, j) in ((14, 13), (15, 13), (46, 5), (47, 5), (47, 6))
        for i in range(NX):
            for j in range(NE):
                if furo(i, j):
                    continue
                a = i * (NE + 1) + j; f.append((a, a + NE + 1, a + NE + 2, a + 1)); p = (i // 6 * 7 + j // 4 * 5) % 11
                m.append('ch_zinco' if p in (2, 7) else 'ch_lata' if p == 5 else 'ch_fer')
        malha(v, f, m)
        bl(1, (0, 4, 13), 'brasa', (138, 36, 34), 24)
        for i in range(6, NX, 6):   # juntas em pé com rebites
            a = i / NX * math.pi
            cv([ponto(a, -0.9 + j * 0.2, 0.3) for j in range(13)], [0.9] * 13, 'ferrugem', 5) if i != 30 else None
            for j in range(16):
                e = -0.85 + j * 0.155
                if not furo(i, int((e + 0.95) / 2.6 * NE)):
                    bl(0.8, ponto(a + 0.03, e, 0.5), 'ferro_escuro', seg=6)
        for e in (-0.43, 0.09, 0.61, 1.13):
            pts = [ponto((3 + k) / NX * math.pi, e, 0.3) for k in range(0, 55, 2)]
            for pa in ([p for k, p in enumerate(pts) if 3 + 2 * k < 27], [p for k, p in enumerate(pts) if 3 + 2 * k > 37]) if e < 0.7 else (pts,):
                cv(pa, [0.8] * len(pa), 'ferrugem', 5)
        # rombo: costelas de ferro, chapa dobrada para fora, caixas lá dentro
        for i in range(6):
            a = (28.4 + i * 1.7) / NX * math.pi
            cv([ponto(a, e, -2.4) for e in (-0.6, -0.3, 0, 0.3, 0.6)], [1.6, 1.8, 1.8, 1.7, 1.5], 'ferrugem_clara' if i % 2 else 'ferrugem', 7)
        for a, e, g in ((27, 0.5, 30), (37.4, 0.2, -28), (33, -0.55, 8)):
            p = ponto(a / NX * math.pi, e, 2.4); cx((9, 1.2, 12), p, 'ch_fer', 0.4, (r(-20), r(g), r(g)), 0.8)
        for x, z in ((3, 0), (15, -3), (9, 8)):
            cx((9, 7, 8), (x, -27, z + 4), 'madeira_escura', 0.8)
        # vigias com aro
        for x in (-104, -78, -52, 58, 82, 104):
            a = math.acos(-x / A); p = ponto(a, 0.32, 0.4)
            an(4.8, 1.4, p, 'metal', (r(72), 0, 0)); bl(4.4, p, 'vidro' if x != 58 else 'luz_l', (1, 0.4, 1), 12); cx((1, 1, 5), (p[0] - 1, p[1] - 1.8, p[2]), 'vidro_raio2', 0.2, (0, r(28), 0))
            for k in range(6):
                bl(0.6, (p[0] + math.cos(k * 1.047) * 5, p[1] - 0.6, p[2] + math.sin(k * 1.047) * 5), 'ferro_escuro', seg=6)
        # convés de tábuas com falhas, borda, escotilha
        for i in range(44):
            x = -122 + i * 5.7
            if i in (11, 12, 27, 33):
                continue
            w = 2 * 31 * math.sqrt(max(0.02, 1 - (x / 130) ** 2)); cx((5.2, w, 2), (x, 6, 53 + rnd.uniform(-0.4, 0.4)), rnd.choice(('madeira_escura', 'madeira', 'casco')), 0.4, (0, 0, r(rnd.uniform(-1, 1))))
        cv([(-130 + i * 13, 6 - 32 * math.sqrt(max(0.01, 1 - ((-130 + i * 13) / 134) ** 2)), 55) for i in range(21)], [1.8] * 21, 'ferrugem_clara', 7)
        for i in range(2, 19):
            x = -130 + i * 13; y = 6 - 32 * math.sqrt(max(0.01, 1 - (x / 134) ** 2))
            if i not in (8, 13, 14):
                cx((1.4, 1.4, 10), (x, y, 59), 'ferrugem', 0.3, (0, r(rnd.uniform(-10, 10)), 0))
        cv([(-104, 6 - 20, 64), (-70, -21, 63.4), (-40, -24, 64)], [0.7] * 3, 'ferrugem', 5); cv([(0, -26, 64), (24, -24, 61)], [0.7] * 2, 'ferrugem', 5)
        cx((25, 19, 9), (52, 8, 57), 'ch_fer', 1.4, dobra=0.5); cx((27, 21, 2.4), (52, 8, 62), 'zinco_e', 0.8, (0, r(5), 0)); an(3, 0.7, (52, 0, 63.6), 'ferro_escuro')
        # mastro partido, verga, trapo de vela, cordas
        cv([(-30, 6, 50), (-30, -6, 100), (-30, -22, 146)], [3.8, 3.2, 2.6], 'madeira_escura', 10)
        for k in range(5):
            cv([(-30 + (k - 2) * 0.9, -22, 145), (-30 + (k - 2) * 1.6, -23.6, 150 + (k * 7) % 5)], [0.9, 0.2], 'galho', 5)
        for z, y in ((84, -2), (118, -13)):
            an(3.9, 0.9, (-30, y, z), 'ferro_escuro')
        cv([(-58, -18, 124), (-30, -15, 128), (-4, -10, 134)], [1.5, 1.7, 1.3], 'madeira_escura', 8)
        nx, nz = 14, 9; v, f = [], []
        for j in range(nz + 1):
            for i in range(nx + 1):
                x = -54 + i * 3.2; v.append((x, -18 + math.sin(i * 0.7 + j * 0.4) * 2 + i * 0.3, 124.4 + i * 0.6 - j * (3.4 + 1.6 * math.sin(i * 1.9) + (1.4 if i < 6 else 0))))
        for j in range(nz):
            for i in range(nx):
                if (i, j) not in ((4, 5), (4, 6), (9, 4), (10, 4), (12, 6)):
                    a = j * (nx + 1) + i; f.append((a, a + 1, a + nx + 2, a + nx + 1))
        malha(v, f, 'lona_m'); cx((9, 0.8, 8), (-33, -18.6, 113), 'toldo', 0.3, (0, r(9), 0))
        for x, y in ((-100, -8), (30, -20), (74, 2)):
            cv([(-30, -21, 143), ((x - 30) / 2, (y - 21) / 2, 94), (x, y, 56)], [0.6] * 3, 'corda', 4)
        cx((290, 6, 8), (0, 0, -22), 'ferrugem', 2)
    for x, y, rx, ry, h in ((-130, 30, 70, 50, 26), (0, 40, 110, 50, 22), (122, 30, 62, 46, 24), (10, -50, 150, 30, 12)):
        areia(x, y, rx, ry, h)
    for i in range(12):   # chapas e parafusos na areia
        cx((rnd.uniform(4, 11), 1, rnd.uniform(4, 8)), (rnd.uniform(-110, 130), -66 + rnd.uniform(-8, 8), 5), rnd.choice(('ch_fer', 'zinco', 'ferrugem')), 0.4, (r(rnd.uniform(40, 80)), r(rnd.uniform(-20, 20)), rnd.random() * 3), 0.5)


if __name__ == '__main__':
    N.main()
