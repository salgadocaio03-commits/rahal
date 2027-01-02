"""Amostras da criação de personagem (só para olhar, não vai para o jogo): corpo, rosto, cabelo, barba, marca e cor, montados por ficha.
    python3 amostras_cara.py PASTA NOME [NOME ...]      # PASTA/NOME.png (corpo) e PASTA/NOME_r.png (retrato)
Os nomes estão em FICHAS. Quem for construir de verdade leva CABELOS, ROSTOS e BARBAS para o heroi.py como camadas."""
import math
import os
import random
import sys

import heroi as H
from heroi import CAB, F, G, N, anel, bola, bpy, caixa, em_volta, fio, r, tubo
from gente import franja, mechas, pano, rosto
from gente2 import barba, cabelao, cone

TR = lambda cab, ini, fim, n, g, sem=0: [bola('tr%d_%d' % (sem, k), g * (1 - 0.35 * k / n), tuple(a + (b - a) * k / n + (0.9 * (-1) ** k if i == 0 else 0) for i, (a, b) in enumerate(zip(ini, fim))), CAB[k % 3], cab, esc=(1.1, 1, 0.85), seg=14) for k in range(n)]


def costeletas(cab):
    for s in (-1, 1):
        caixa('costeleta_%d' % s, (1.7, 3.8, 8.4), (12.3 * s, -2.0, -0.6), 'cabelo', cab, 0.6)


def revolto(c):
    costeletas(c); mechas(c, CAB, 14, raio=13.4, comp=1.0, solto=0.12); franja(c, CAB, 12, n=13, baixo=8.4, lado=4.5)


def comprido(c):
    mechas(c, CAB, 14, raio=13.4, comp=1.1, solto=0.02); franja(c, CAB, 5, n=9, baixo=9.4, lado=-6); cabelao(c, CAB, comp=34, n=22, de=68, solto=2.6, grossura=1.9)


def curto(c):
    mechas(c, CAB, 3, raio=13.2, comp=0.62, solto=0.04, frente=False)


def raspado(c):
    bola('rsp', 13.5, (0, 0.9, 1.6), 'raspado', c, esc=(1, 1, 1.02), seg=30)


def careca(c):
    pass


def moicano(c):
    raspado(c)
    for k in range(11):
        a = r(-44 + k * 15)
        cone('mo%d' % k, 3.0, 0.5, 11 - abs(k - 4) * 0.7, CAB[k % 3], c, (0, 1 + math.sin(a) * 14.0, 1.5 + math.cos(a) * 14.0), (-a, 0, 0), 7, True)


def crespo(c):
    rnd = random.Random(4)
    bola('cresp', 15.4, (0, 4.6, 7.0), 'cabelo', c, esc=(1.14, 1.0, 1.0), seg=30)
    for k in range(170):
        la, lo = math.asin(rnd.uniform(-0.35, 1)), rnd.uniform(0, 6.283)
        d = (math.cos(la) * math.sin(lo), -math.cos(la) * math.cos(lo), math.sin(la))
        if d[1] < -0.3 and d[2] < 0.12:
            continue
        bola('cr%d' % k, rnd.uniform(2.2, 3.2), (d[0] * 17.6, 4.6 + d[1] * 15.6, 7.0 + d[2] * 15.4), CAB[k % 3], c, seg=8)


def coque(c):
    mechas(c, CAB, 14, raio=13.3, comp=1.1, solto=0.0, fluxo=(0, 1, 0.5)); bola('cq', 7.0, (0, 8.5, 16.5), 'cabelo', c, seg=20)
    for k, g in enumerate((20, 80, 140)):
        anel('cqv%d' % k, 6.4, 1.1, (0, 8.5, 16.5), CAB[1 + k % 2], c, rot=(r(g), r(g * 0.6), 0))
    fio('mecha_solta', [(-9.6, -9.6, 9), (-12.6, -8.6, 1), (-11.6, -8.8, -8)], 1.0, 'cabelo_claro', c)


def trancas(c):
    mechas(c, CAB, 14, raio=13.3, comp=1.0, solto=0.0, frente=False)
    for s in (-1, 1):
        fio('rep%d' % s, [(0.6 * s, -13.0, 9.6), (6.5 * s, -11.6, 9.4), (12 * s, -5, 4)], 2.2, CAB[1], c); TR(c, (13 * s, -3, -4), (11 * s, -11, -36), 12, 3.6, s)
        anel('tran%d' % s, 2.6, 0.9, (11 * s, -11, -35), 'ouro', c)


def dreads(c):
    mechas(c, CAB, 14, raio=13.3, comp=0.8, solto=0.0, frente=False); rnd = random.Random(9)
    for k in range(22):
        g = 74 + 212 * k / 21
        x, y = em_volta(13.2, g)
        fio('dr%d' % k, [(x * 0.45, y * 0.45, 14.6), (x * 1.02, y * 1.02 + 0.6, 6), (x * 1.14, y * 1.1 + 0.6, -8), (x * 1.1 + rnd.uniform(-1.6, 1.6), y * 1.1 + 1, -24 - rnd.uniform(0, 7))], 2.0, CAB[k % 3], c)
        if k % 4 == 1:
            anel('drc%d' % k, 2.0, 0.9, (x * 1.13, y * 1.1 + 0.8, -15), 'ouro', c)


def lado(c):      # metade raspada, metade jogada
    raspado(c)
    for k in range(20):
        y = 12 - k * 1.25
        fio('ld%d' % k, [(-2.6, y * 0.9, 15.4 - abs(y) * 0.28), (7, y, 15.2 - abs(y) * 0.30), (14.4, y * 1.0, 5), (13.6, y * 0.9 - 1.0, -7 - k % 3 * 2.4)], 2.0, CAB[k % 3], c)


def rosto_fino(c, **k):
    rosto(c, **{**dict(sobr=0.8, sobr_ang=6, boca='mansa', nariz=0.8, queixo=(0.9, 0.98, 0.9)), **k})


def corpo_mulher(J):
    pel, tr, cab = H.junta(J, {})
    caixa('quadril_nu', (24.4, 14, 14), (0, 0, 2), 'pele', pel, 6)
    caixa('torso', (22, 13.4, 25), (0, 0, 32.5), 'pele', tr, 7); caixa('cintura', (18.2, 11.8, 26), (0, 0.2, 17), 'pele', tr, 6)
    bola('trapezio', 8.2, (0, 1.4, 44.2), 'pele', tr, esc=(1.25, 0.6, 0.5))
    for s in (-1, 1):
        fio('clavic_%d' % s, [(2 * s, -6.2, 44.4), (7 * s, -6.6, 45.4), (12.4 * s, -4, 44.8)], 0.7, 'pele_clara', tr)
        bola('omoplata_%d' % s, 4.8, (6.0 * s, 5.4, 38), 'pele', tr, esc=(1.0, 0.36, 1.1)); fio('tendao_%d' % s, [(4 * s, -1.0, 53), (2.2 * s, -4.4, 46)], 0.7, 'pele', tr)
        caixa('barriga_%d' % s, (0.8, 0.7, 12), (4.6 * s, -5.9, 18), 'pele_funda', tr, 0.3)
    caixa('umbigo', (1.3, 0.8, 1.9), (0, -6.2, 13.6), 'pele_funda', tr, 0.4); caixa('espinha', (1.0, 0.8, 30), (0, 6.8, 27), 'pele_funda', tr, 0.4); tubo('pescoco', 4.3, 5.0, 11, (0, 0.5, 54), 'pele', tr)
    # a faixa de trapo no peito, que ela já usa no começo
    caixa('faixa_peito', (23.4, 16.6, 13.4), (0, -1.2, 35.0), 'trapo', tr, 5.5)
    for k in range(4):
        caixa('faixa_d%d' % k, (23.0, 17.2, 0.9), (0, -1.2, 30.6 + k * 3.0), ('trapo_claro', 'trapo_corda')[k % 2], tr, 0.4, rot=(0, r(5 * (-1) ** k), 0))
    for lado_, s in H.LADOS:
        om, co, pu = J['ombro_' + lado_], J['cotovelo_' + lado_], J['punho_' + lado_]
        bola('delt_' + lado_, 5.4, (-1.6 * s, 0, -2.0), 'pele', om, esc=(0.98, 1.0, 1.15)); tubo('braco_' + lado_, 4.2, 3.6, 25, (0, 0, -1), 'pele', om)
        bola('biceps_' + lado_, 3.9, (0, -0.6, -12), 'pele', om, esc=(0.95, 0.95, 1.5)); bola('cot_' + lado_, 3.6, (0, 0.5, 0), 'pele', co); tubo('ante_' + lado_, 3.8, 2.7, 21, (0, 0, 0), 'pele', co); H.mao(lado_, s, pu, 0.9)
        cx, jo, to = J['coxa_' + lado_], J['joelho_' + lado_], J['tornozelo_' + lado_]
        tubo('coxa_' + lado_, 7.6, 5.0, F.COXA + 1, (0, 0, 1), 'pele', cx); bola('quadriceps_' + lado_, 6.8, (0.4 * s, -0.8, -11), 'pele', cx, esc=(0.98, 0.94, 1.9)); bola('rotula_' + lado_, 4.7, (0, -0.8, 0), 'pele', jo)
        tubo('canela_' + lado_, 4.6, 3.1, F.CANELA, (0, 0, 0), 'pele', jo); bola('panturrilha_' + lado_, 4.6, (0.3 * s, 1.5, -9.4), 'pele', jo, esc=(0.98, 0.95, 1.8))
        caixa('pe_' + lado_, (7.6, 13.4, 5.2), (0, -3.4, -6.4), 'pele', to, 2.4)
        for i, (dx, q) in enumerate(((-2.6, 1.5), (-0.8, 1.2), (0.8, 1.1), (2.3, 1.0), (3.4, 0.9))):
            bola('dedo_pe_%s%d' % (lado_, i), q, (-dx * s, -10.8 + abs(i - 1) * 0.6, -7.6), 'pele', to, esc=(1, 1.4, 0.95))
    algemas(J)
    return pel, tr, cab


def algemas(J):
    for k in range(4):
        anel('faixa_m%d' % k, 3.7 - k * 0.1, 0.95, (0, 0, -14 - k * 1.9), 'bandagem', J['cotovelo_dir'], rot=(r(9 * (-1) ** k), 0, 0))
    tubo('algema', 4.3, 4.3, 3.6, (0, 0, -15.6), 'metal', J['cotovelo_esq'], lados=18)


PELE = {'clara': ('#eec3a0', '#bd8868', '#f8dcc4'), 'rosada': ('#dea07c', '#ae6c50', '#f2c6a4'), 'media': ('#c98e64', '#a06a48', '#e4b48c'), 'morena': ('#a4683e', '#7a4628', '#c68a5c'), 'escura': ('#744628', '#50301c', '#965e3a'), 'retinta': ('#4c2e20', '#321c14', '#6a4432')}
CABELO = {'preto': ('#2a221f', '#433832', '#191413'), 'castanho': ('#5e3c22', '#825634', '#43291a'), 'ruivo': ('#a4481e', '#cc6c30', '#762e12'), 'loiro': ('#c69a4c', '#e6c47a', '#987030'), 'branco': ('#bcb8b0', '#dedad2', '#8e8a84'), 'azul': ('#345a84', '#5684b2', '#223c5c')}
IRIS = {'verde': '#4f7a3a', 'castanho': '#5a3a1c', 'azul': '#4a7aa8', 'ambar': '#b87a24', 'cinza': '#8a9298'}


def cic(c):
    fio('cica', [(-9, -9.6, 7.6), (-6.6, -11.9, 2.6), (-7.2, -11.2, -5.6)], 0.6, 'cicatriz', c)


def tatu(c):
    for s in (-1, 1):
        for k in range(3):
            caixa('tt%d%d' % (s, k), (3.6 - k * 0.7, 0.9, 0.8), (7.4 * s, -10.9 + k * 0.25, -3.4 - k * 1.9), 'tinta', c, 0.2, rot=(0, r(14 * s), r(34 * s)))
    caixa('ttq', (1.1, 0.9, 4.2), (0, -11.6, -12.2), 'tinta', c, 0.2)


def pintura(c):
    for s in (-1, 1):
        caixa('pt%d' % s, (5.8, 0.9, 1.7), (6.2 * s, -11.3, -2.6), 'tinta', c, 0.3, rot=(0, r(-6 * s), r(22 * s)))


# nome: (corpo, pele, cabelo, cor, íris, rosto, barba, marca)
M, H_ = 'mulher', 'homem'
FICHAS = {
    'h1': (H_, 'media', curto, 'castanho', 'castanho', dict(sobr=1.5, sobr_ang=6, nariz=1.3, queixo=(1.3, 1.04, 0.96)), lambda c: barba(c, 5, 1.1, CAB, n=19, volume=8.2), None),
    'm1': (M, 'morena', trancas, 'preto', 'ambar', {}, None, tatu),
    'h2': (H_, 'retinta', dreads, 'preto', 'castanho', dict(sobr=1.4, sobr_ang=8, nariz=1.4, queixo=(1.16, 1.0, 0.9)), None, pintura),
    'm2': (M, 'clara', lado, 'ruivo', 'verde', dict(boca='seria', sobr=1.1, sobr_ang=10), None, cic),
    'h3': (H_, 'rosada', careca, 'branco', 'azul', dict(sobr=1.7, sobr_ang=-6, nariz=1.6, idade=2, queixo=(1.1, 1.02, 1.0)), lambda c: barba(c, 17, 1.12, CAB, n=21, volume=9.4), None),
    'm3': (M, 'escura', crespo, 'preto', 'castanho', {}, None, None),
    'h4': (H_, 'clara', moicano, 'azul', 'cinza', dict(sobr=1.2, sobr_ang=14, nariz=1.0, queixo=(1.05, 1.0, 0.9), cor_sobr='cabelo_escuro'), None, cic),
    'm4': (M, 'rosada', coque, 'branco', 'azul', dict(idade=2, sobr=1.0, sobr_ang=-8, nariz=1.0), None, None),
    'm5': (M, 'media', comprido, 'castanho', 'verde', {}, None, None),
    'h5': (H_, 'escura', revolto, 'loiro', 'ambar', dict(boca='mansa', sobr=1.2, sobr_ang=2, nariz=1.2, queixo=(1.0, 1.0, 0.84)), None, None),
}


def e_barbatana(c):
    for k in range(9):
        a = r(-40 + k * 19); cone('bt%d' % k, 1.5, 0.2, 19 - abs(k - 3) * 1.8, 'garra', c, (0, 2 + math.sin(a) * 14.0, 1 + math.cos(a) * 13.6), (-a - r(20), 0, 0), 6)
        b = r(-31 + k * 19); o = cone('btm%d' % k, 5.4, 2.4, 14 - abs(k - 3) * 1.4, ('crista', 'crista_clara')[k % 2], c, (0, 2 + math.sin(b) * 13.0, 1 + math.cos(b) * 12.6), (-b - r(20), 0, 0), 4); o.scale = (0.16, 1, 1)


def e_chifres(c):
    for s in (-1, 1):
        for k in range(9):
            bola('cf%d%d' % (s, k), 4.0 - k * 0.38, (s * (7.0 + k * 1.3), 1.0 + k * 2.4, 11.6 + 6.4 * math.sin(k * 0.36)), ('chifre', 'chifre_claro')[k % 2], c, seg=14)


def e_espinhos(c):
    for s in (-1, 1):
        for k in range(6):
            cone('ep%d%d' % (s, k), 1.9, 0.2, 13 - k, ('crista', 'crista_clara')[k % 2], c, (s * (5 + k * 1.3), 5 + k * 1.4, 12 - k * 2.4), (r(-52), r(s * (24 + k * 12)), 0), 6)


def c_pluma(c):
    tubo('plb', 2.4, 3.0, 4, (0, 2, 18), 'cobre', c)
    for k in range(9):
        a = r(-30 + k * 15); fio('pl%d' % k, [(0, 2, 17), (0, 2 + math.sin(a) * 9, 17 + math.cos(a) * 9), (0, 6 + math.sin(a) * 17, 16 + math.cos(a) * 14)], 1.9, ('crista', 'crista_clara')[k % 2], c)


def c_serra(c):
    o = tubo('sr', 13, 13, 1.4, (0.7, 2, 10), 'metal', c, rot=(0, r(90), 0), lados=26)
    for k in range(13):
        a = r(-78 + k * 16); cone('srd%d' % k, 1.9, 0.2, 4.4, 'metal', c, (0, 2 + math.sin(a) * 14, 10 + math.cos(a) * 14), (-a, 0, 0), 4)


def c_orelhas(c):
    for s in (-1, 1):
        o = cone('or%d' % s, 6.4, 0.6, 17, 'chapa', c, (9 * s, 1, 15), (0, r(20 * s), 0), 4); o.scale = (0.8, 0.4, 1); bola('orl%d' % s, 1.5, (12.4 * s, 1, 24.0), 'olho_casco', c)


E, C = 'escamado', 'casco'
COR_E = {'jade': ('#3f8a7a', '#235a56', '#d8cfa0', '#c8762e', '#eaa84a', '#e8bc38'), 'areia': ('#b08a52', '#7c5c34', '#e6d6a8', '#6a3a52', '#96587a', '#7ac04a'), 'carvao': ('#4a4a56', '#2e2e38', '#b8a88c', '#a83a2a', '#dc6440', '#f06a2a')}
COR_C = {'azul': ('#5c7484', '#8aa0a8', '#6a4430', '#6fe0ff'), 'vermelho': ('#8c3a2c', '#b8a88a', '#4e2a1e', '#9cff7a'), 'limpo': ('#b4aa94', '#d8c89c', '#8a6a44', '#ffb43a')}
FICHAS.update(e1=(E, 'jade', e_barbatana), e2=(E, 'areia', e_chifres), e3=(E, 'carvao', e_espinhos), c1=(C, 'azul', c_serra), c2=(C, 'vermelho', c_pluma), c3=(C, 'limpo', c_orelhas))


def monta_outro(nome):
    raca, cor, cabeca = FICHAS[nome]
    F.COR.clear(); F.COR.update(H.CORES[raca]); F.COR.update(chifre='#7e6a52', chifre_claro='#b09a78')
    if raca == E:
        F.COR.update(zip(('pele', 'escamas', 'ventre', 'crista', 'crista_clara', 'olho_reptil'), COR_E[cor])); F.MANCHAS['pele'] = (0.30, [(0.0, 'escamas'), (0.40, 'pele')])
    else:
        F.COR.update(zip(('pele', 'chapa', 'ferrugem_casco', 'olho_casco'), COR_C[cor])); F.COR.update(crista='#a8302e', crista_clara='#d86a44')
        F.MANCHAS['pele'] = (0.16, [(0.0, 'ferrugem_casco'), (0.30 if cor != 'limpo' else 0.1, 'pele')]); F.METAL.update({'pele', 'chapa', 'cobre'}); F.SEM_TONS.update({'olho_casco', 'olho_casco_claro'})
    F.refaz_paleta(); J = {}; G('base'); pel, tr, cab = H.CORPOS[raca](J)
    for o in [o for o in bpy.data.objects if o.get('g', '') == 'topo']:
        bpy.data.objects.remove(o)
    G('base'); cabeca(cab); H.roupas(J, raca)
    return J


def monta_humano(nome):
    corpo, pele, cab_, cor, iris, ros, barb, marca = FICHAS[nome]
    F.COR.clear(); F.COR.update(H.CORES['andarilho'])
    F.COR.update(zip(('pele', 'pele_funda', 'pele_clara'), PELE[pele])); F.COR.update(zip(('cabelo', 'cabelo_claro', 'cabelo_escuro', 'barba'), CABELO[cor] + (CABELO[cor][0],)))
    mist = lambda a, b, t: '#' + ''.join('%02x' % round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (1, 3, 5))
    F.COR.update(iris=IRIS[iris], raspado=mist(PELE[pele][0], CABELO[cor][2], 0.5), cicatriz=mist(PELE[pele][2], '#c05a50', 0.45), tinta='#24384a' if pele not in ('retinta', 'escura') else '#e8dcc0')
    F.refaz_paleta(); F.MANCHAS.clear(); F.METAL.update({'ferro', 'ferro_claro'})
    J = {}; G('base')
    if corpo == M:
        pel, tr, cab = corpo_mulher(J)
    else:
        guarda = H.cabeca_joca; H.cabeca_joca = lambda J, p, t, c: (p, t, c)
        pel, tr, cab = H.corpo_humano(J, True); H.cabeca_joca = guarda; algemas(J)
    (rosto_fino if corpo == M else rosto)(cab, **ros)
    cab_(cab); barb and barb(cab); marca and marca(cab)
    H.roupas(J, 'andarilho'); H.marcas(J, 'andarilho')
    return J


def faz(pasta, nome):
    F.SS, F.AMOSTRAS[0] = 2, 14
    N.limpa()
    F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    F.MANCHAS.clear(); F.METAL.difference_update({'pele', 'chapa', 'cobre'}); F.METAL.update({'ferro', 'ferro_claro'})
    J = monta_outro(nome) if len(FICHAS[nome]) == 3 else monta_humano(nome)
    F.animar(J); F.cena()
    for o in [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE') and o.get('g', '') not in ('', 'base', 'trapo')]:
        bpy.data.objects.remove(o)
    sc = bpy.context.scene
    todos = [o for o in bpy.data.objects if o.type in ('MESH', 'CURVE')]
    for suf, quadro, dens, ang in (('', (110, 196, 55, 180), 2, 0), ('_l', (110, 196, 55, 180), 2, 45), ('_r', (70, 74, 35, 162), 5, 20)):
        N.D = dens; F.enquadra(*quadro); N.adensa(quadro)
        N.posiciona(J, 'parado', ang)
        rd = sc.render; rd.use_border = False
        b = os.path.join(pasta, '_' + nome)
        for q in ('luz', 'cor', 'prof'):
            F.render('%s_%s.png' % (b, q), q)
        H.Image.fromarray(F.pixelizar(b + '_luz.png', b + '_cor.png', b + '_prof.png')).save(os.path.join(pasta, nome + suf + '.png'))


if __name__ == '__main__':
    for n in sys.argv[2:]:
        faz(sys.argv[1], n)
