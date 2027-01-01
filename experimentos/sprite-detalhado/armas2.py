"""Rahal: as armas na mão e as peças extras (chapéus, óculos, capa, armas nas costas) com o dobro dos pixels.

Aproveita as formas e os encaixes do fazer_sprite.py (a mão, a cabeça e as costas são as mesmas) e acrescenta o acabamento:
fio da lâmina, cordão no cabo, rebites, costura, pena, ferrugem. Cada arma vira um atlas recortado.

    python3 experimentos/sprite-detalhado/armas2.py                       # tudo, em mvp-deserto/arte/armas/
    python3 experimentos/sprite-detalhado/armas2.py espada,extras --so=baixo --previa=/tmp/x
    (extras: por cima da mochila; extrasPerto: as armas nas costas de quem está sem ela; com Agacha no fim, as duas na pose agachada)
"""
import json
import math
import os
import random
import sys
import tempfile

import bpy  # noqa: F401
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gente as N  # noqa: E402
import heroi as H  # noqa: E402
from gente import F, anel, bola, caixa, em_volta, fio, r, tubo  # noqa: E402
from gente2 import cone  # noqa: E402

SAIDA = os.path.join(F.AQUI, '..', 'mvp-deserto', 'arte', 'armas')
NOVAS = {'arma_fio': '#e6e6dc', 'arma_vao': '#7e7e7a', 'arma_ouro': '#d8a440', 'arma_verm': '#a03a2a', 'arma_osso': '#e0d4b4', 'arma_ferro': '#6c6e72',
         'arma_chapeu_claro': '#ac885a', 'arma_pano_claro': '#e6d6ae', 'arma_capuz_claro': '#7e5a7e', 'arma_brilho': '#bfe4ea', 'arma_pena': '#d8d0c0', 'arma_azul': '#3a8aa0'}


def cordao(nome, y0, y1, n, raio, mat, a):
    for k in range(n):
        anel('%s%d' % (nome, k), raio, 0.55, (0, y0 + (y1 - y0) * k / max(1, n - 1), 0), mat, a, rot=(r(90 + 14), 0, 0))


def acaba_armas(AR):
    a = AR['faca']
    cordao('faca_c', -0.4, 3.8, 4, 1.7, 'arma_couro', a)
    caixa('faca_fio', (0.7, 14.4, 0.9), (0, -9.4, -1.3), 'arma_fio', a, 0.2)
    caixa('faca_vao', (1.25, 9, 0.7), (0, -8, 0.9), 'arma_vao', a, 0.2)
    bola('faca_pomo', 1.6, (0, 5, 0), 'arma_metal', a)
    cone('faca_p', 1.7, 0.1, 4, 'arma_metal', a, (0, -18.4, 0.3), (r(90), 0, 0), 4).scale = (0.4, 1, 1)
    a = AR['espada']
    cordao('esp_c', -0.4, 6.0, 6, 1.75, 'arma_escuro', a)
    caixa('esp_vao', (1.45, 34, 0.9), (0, -21, 0), 'arma_vao', a, 0.2)
    for s in (-1, 1):
        caixa('esp_fio%d' % s, (0.9, 43, 0.75), (0, -25, 1.75 * s), 'arma_fio', a, 0.2)
        bola('esp_gp%d' % s, 1.7, (6.6 * s, -2.2, 0), 'arma_ouro', a)
    caixa('esp_gc', (4.2, 2.6, 3.6), (0, -2, 0), 'arma_ouro', a, 0.6)
    bola('esp_pomo2', 1.2, (0, 10.2, 0), 'arma_ouro', a)
    for y, z in ((-14, 1.9), (-31, -1.9), (-39, 1.9)):
        caixa('esp_d%d' % -y, (1.3, 1.8, 0.8), (0, y, z), 'arma_vao', a, 0.2)       # os dentes que a lâmina já levou
    a = AR['sabre']
    cordao('sab_c', -0.4, 6.0, 5, 1.75, 'arma_couro', a)
    fio('sab_arco', [(0, -2, -2), (0, -0.5, -5.6), (0, 4, -6.2), (0, 8, -3.4), (0, 8.4, 0)], 0.75, 'arma_ouro', a)
    bola('sab_pomo', 2.1, (0, 8, 0), 'arma_ouro', a)
    s0 = [o for o in bpy.data.objects if o.name.startswith('sab_lamina')]
    for o in s0:
        k = int(o.name[10])
        z = (4.4 - k * 0.6) / 2
        caixa('sab_fio%d' % k, (0.8, 11.4, 0.8), (0, -5.5, -z), 'arma_fio', o.parent, 0.2)
        caixa('sab_vao%d' % k, (1.4, 10.6, 0.6), (0, -5.5, z - 1.0), 'arma_vao', o.parent, 0.1)
    a = AR['lanca']
    cordao('lan_c', -8, 10, 9, 1.8, 'arma_couro', a)
    cordao('lan_a', -84, -77, 6, 2.0, 'arma_corda', a)
    caixa('lan_fio', (0.7, 16, 0.9), (0, -92, 0), 'arma_fio', a, 0.2)
    caixa('lan_alma', (4.6, 5, 1.6), (0, -86.4, 0), 'arma_ferro', a, 0.5)
    for k, (y, x) in enumerate(((-76, 1.6), (-74, -1.4), (-75, 0))):
        caixa('lan_pano%d' % k, (2.2, 0.8, 10 - k * 2), (x, y, -5.4 + k), 'arma_verm', a, 0.3, rot=(r(12 - 10 * k), r(10 * x), 0), dobra=0.4)
    tubo('lan_pe', 2.1, 1.4, 6, (0, 46, 0), 'arma_ferro', a, rot=(r(-90), 0, 0), lados=8)
    a = AR['porrete']
    cordao('por_c', -1, 6, 6, 2.3, 'arma_couro', a)
    for y, q in ((-18, 4.4), (-32, 5.7)):
        anel('por_b%d' % -y, q, 0.9, (0, y, 0), 'arma_ferro', a, rot=(r(90), 0, 0))
    for k in range(8):
        an = k * 0.785 + 0.4
        cone('por_p%d' % k, 1.1, 0.1, 4.6, 'arma_metal', a, (math.cos(an) * 7.2, -25 - (k % 2) * 6, math.sin(an) * 7.2), (0, r(90) - an, 0), 6)
    caixa('por_racha', (0.8, 12, 0.8), (3.6, -12, 1.6), 'arma_escuro', a, 0.2, rot=(0, 0, r(6)))
    a = AR['maca']
    cordao('mac_c', -1, 6, 6, 2.2, 'arma_couro', a)
    for y, q in ((-21, 3.0), (-24, 4.0)):
        anel('mac_b%d' % -y, q, 0.9, (0, y, 0), 'arma_ouro' if y == -21 else 'arma_metal', a, rot=(r(90), 0, 0))
    for k in range(6):
        an = k * 1.047
        caixa('mac_n%d' % k, (0.9, 13, 1.4), (math.cos(an) * 6.6, -30, math.sin(an) * 6.6), 'arma_ferro', a, 0.3, rot=(0, -an, 0))
    fio('mac_al', [(0, 7, 0), (2, 9.6, -2.4), (0, 10.8, -5), (-2, 9, -3), (0, 7, 0)], 0.5, 'arma_couro', a)
    a = AR['picareta']
    cordao('pic_c', -1, 6, 6, 2.2, 'arma_couro', a)
    caixa('pic_cunha', (3, 3.6, 3.6), (0, -34, 0), 'arma_escuro', a, 0.5)
    for s in (-1, 1):
        caixa('pic_fio%d' % s, (1.0, 0.9, 11), (0, -34.0, 9 * s), 'arma_fio', a, 0.2, rot=(r(-5 * s), 0, 0))
        anel('pic_an%d' % s, 2.9, 0.7, (0, -31, 3.6 * s), 'arma_ferro', a)
    a = AR['arco']
    for k in range(5):
        anel('arco_e%d' % k, 2.2, 0.55, (0, 0, -3.4 + k * 1.7), 'arma_corda' if k % 2 else 'arma_verm', a)
    for i, j in enumerate(AR['_pontas']):
        bola('arco_pt%d' % i, 1.5, (0, 0, 0), 'arma_osso', j, seg=10)
    for o in [o for o in bpy.data.objects if o.name.startswith('arco_seg') and o.name.split('.')[0].endswith(('_0', '_1'))]:
        anel('arco_am_' + o.name, 1.6, 0.5, (0, 0, 9), 'arma_corda', o.parent)


def acaba_extras(EX):
    rnd = random.Random(3)
    a = EX['chapeu']
    for k in range(30):                                       # o pesponto da aba e a fivela com pena na fita
        x, y = em_volta(19.4, k * 12, 1.04)
        caixa('ch_p%d' % k, (1.5, 0.7, 0.7), (x, y, 1.0), 'arma_chapeu_claro', a, 0.2, rot=(0, 0, r(k * 12)))
    anel('ch_borda', 21, 0.8, (0, 0, -0.3), 'arma_fita', a, esc=(1, 1.04, 1))
    caixa('ch_vinco', (3.0, 17, 2), (0, 0, 13.2), 'arma_fita', a, 1.0)
    for s in (-1, 1):
        bola('ch_amassa%d' % s, 4, (9.4 * s, -8.4, 9), 'arma_chapeu_claro', a, esc=(0.8, 0.5, 1.0))
    caixa('ch_fiv', (4, 1.4, 4), em_volta(16, 60) + (1.8,), 'arma_ouro', a, 0.4, rot=(0, 0, r(60)))
    for k in range(5):
        caixa('ch_pena%d' % k, (0.9, 3.4 - abs(k - 2) * 0.5, 4.4), em_volta(16.6 + k * 0.5, 74 + k * 3) + (3.6 + k * 3.0,), 'arma_verm' if k < 2 else 'arma_pena', a, 0.3, rot=(r(-16), 0, r(70)))
    a = EX['lenco']
    for k in range(26):
        la, lo = r(rnd.uniform(28, 82)), r(rnd.uniform(0, 360))
        bola('le_b%d' % k, 0.95, (math.cos(la) * math.sin(lo) * 16.9, math.cos(la) * math.cos(lo) * 17.2, math.sin(la) * 16.6), 'arma_pano_claro', a, seg=8)
    for s in (-1, 1):
        fio('le_d%d' % s, [(3 * s, 16, -3), (10 * s, 11, 2), (14.8 * s, 1, 6)], 0.9, 'arma_pano_escuro', a)
        caixa('le_pt%d' % s, (4.4, 2.0, 11), (3.6 * s, 17.4, -11), 'arma_pano_claro' if s > 0 else 'arma_pano_escuro', a, 0.8, rot=(r(-14), r(-10 * s), 0), dobra=0.4)
    a = EX['capacete']
    for s in (-1, 1):
        caixa('cp_orelha%d' % s, (2, 10, 12), (15.4 * s, 1, 0), 'arma_ferrugem', a, 1.6, rot=(0, r(6 * s), 0))
        bola('cp_or%d' % s, 1.2, (16.8 * s, 1, 2), 'arma_metal', a, seg=8)
        caixa('cp_chapa%d' % s, (8, 9, 1.8), (8.6 * s, -6, 14.6), 'arma_metal' if s > 0 else 'arma_ferrugem', a, 0.7, rot=(r(24), r(30 * s), 0))
        for z in (-3, 3):
            bola('cp_rc%d%d' % (s, z), 0.8, (8.6 * s + z * 0.8, -6.6 + z * 0.8, 15.8), 'arma_escuro', a, seg=8)
    caixa('cp_nariz', (3.0, 2.0, 10), (0, -17.6, 2), 'arma_metal', a, 0.7, rot=(r(-6), 0, 0))
    for k in range(7):
        caixa('cp_dente%d' % k, (1.6, 2.0, 2.4), (0, -13 + k * 4.4, 19.4 - abs(k - 3) * 0.9), 'arma_escuro', a, 0.3)
    a = EX['turbante']
    for k in range(5):
        fio('tb_v%d' % k, [em_volta(16.2 - k * 0.7, g, 1.05) + (5.2 + k * 2.3 + math.sin(r(g + k * 60)) * 2.0,) for g in range(-100, 104, 17)], 0.75, 'arma_turbante_faixa' if k == 1 else 'arma_pano_escuro', a)
    bola('tb_joia', 2.4, (0, -17.6, 9), 'arma_ouro', a, esc=(1, 0.6, 1.1))
    bola('tb_joia2', 1.5, (0, -18.8, 9), 'arma_azul', a, esc=(1, 0.6, 1.1), seg=12)
    for k in range(3):
        caixa('tb_pena%d' % k, (1.0, 0.8, 5), (0.5 * k, -17.4 + k * 0.6, 12.8 + k * 3), 'arma_pena', a, 0.3, rot=(r(-12), r(8), 0))
    a = EX['capuz']
    fio('cz_risca', [(0, -11, 17.4), (0, -2, 19.8), (0, 9, 18), (0, 17, 11)], 0.8, 'arma_capuz_claro', a)
    for k in range(11):
        g = r(-104 + k * 20.8)
        caixa('cz_p%d' % k, (1.3, 0.8, 0.8), (math.sin(g) * 15.6, -8.6 - math.cos(g) * 1.0, 3.4 + math.cos(g) * 15), 'arma_capuz_claro', a, 0.2)
    for s in (-1, 1):
        caixa('cz_omb%d' % s, (1.0, 18, 0.9), (11 * s, 5, -13.6), 'arma_capuz_claro', a, 0.2, rot=(0, r(10 * s), 0))
        fio('cz_dobra%d' % s, [(13 * s, 4, 6), (12 * s, 9, -2), (8 * s, 13, -12)], 0.9, 'arma_capuz_escuro', a)
    a = EX['oculos']
    for s in (-1, 1):
        caixa('oc_br%d' % s, (1.6, 0.6, 1.0), (s * 5.6 - 1.2, -19.2, 7.4), 'arma_brilho', a, 0.2, rot=(0, r(-30), 0))
        for k in range(6):
            g = k * 1.047
            bola('oc_rb%d%d' % (s, k), 0.55, (s * 5.6 + math.cos(g) * 4.0, -18.1, 6.0 + math.sin(g) * 4.0), 'arma_ouro', a, seg=6)
        caixa('oc_fv%d' % s, (2, 3.4, 3.4), (15.6 * s, -3, 2.4), 'arma_metal', a, 0.4)
    a = EX['capa']
    for k in range(17):                                       # barrado e remendo da capa
        g = r(-94 + k * 11.75)
        caixa('ca_b%d' % k, (4.8, 0.9, 1.3), (math.sin(g) * 22.9, 10 + math.cos(g) * 22.9, -13), 'arma_capuz_claro', a, 0.3, rot=(0, 0, -g))
    caixa('ca_rem', (8, 1.2, 8), (-8, 30.6, 6), 'arma_capuz_escuro', a, 0.5, rot=(r(-10), r(8), r(20)))
    for s in (-1, 1):
        fio('ca_v%d' % s, [(9 * s, 24, 44), (11 * s, 28, 20), (13 * s, 28.4, -10)], 0.9, 'arma_capuz_escuro', a)
    fio('ca_cor', [(-6, -8.4, 47), (0, -10.6, 44.6), (7, -7.6, 47)], 0.7, 'arma_ouro', a)


def main():
    op = lambda n, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--%s=' % n)), d)
    quais = sys.argv[1].split(',') if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else F.ARMAS + ['extras', 'extrasPerto', 'extrasAgacha', 'extrasPertoAgacha']
    F.AMOSTRAS[0], F.SS = int(op('amostras', 16)), int(op('ss', 2))
    dirs = [d for d in F.DIRS if not op('so') or d[0] in op('so').split(',')]
    armas_cor = {k: v for k, v in F.COR.items() if k.startswith('arma_')}
    N.limpa()
    F.TONS, F.LIMIARES = N.TONS7, N.LIMIARES7
    F.COR.clear()
    F.COR.update({**H.CORES['andarilho'], **armas_cor, **NOVAS})
    F.refaz_paleta()
    F.MANCHAS.clear()
    F.METAL.update({'arma_fio', 'arma_ferro', 'arma_ouro', 'arma_vao'})
    J = {}
    H.G('base')
    H.CORPOS['andarilho'](J)
    H.roupas(J, 'andarilho')
    for o in list(bpy.data.objects):            # quem esconde a arma: o corpo de camisa, calça e mochila
        if o.get('g') and o['g'] not in ('calca', 'camisa', 'mochila', 'topo'):
            o.hide_render = True
    AR = F.montar_armas(J)
    F.cordas(J)
    acaba_armas(AR)
    F.montar_extras(J)
    EX = J['extras']
    acaba_extras(EX)
    F.animar(J)
    F.cena()
    Q = (F.FWA, F.FHA, F.OXA, F.OYA)
    F.enquadra(*Q)
    N.adensa(Q)
    b = os.path.join(tempfile.mkdtemp(prefix='rahal_armas_'), 'x')

    def desenha(dono):
        bpy.context.view_layer.update()
        F.recorte([o for o in dono.children_recursive if o.type in ('MESH', 'CURVE')])
        for qual in ('luz', 'cor'):
            F.render('%s_%s.png' % (b, qual), qual, so_armas=True)
        im = F.pixelizar(b + '_luz.png', b + '_cor.png')
        ys, xs = np.nonzero(im[..., 3])
        return None if not len(xs) else (int(xs.min()), int(ys.min()), im[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    topo = [o for o in bpy.data.objects if o.get('g') == 'topo']
    mochila = [o for o in bpy.data.objects if o.get('g') == 'mochila']
    so_q = op('colunas')      # com --previa: só estas colunas
    LONGE = {a: EX['costas_' + a].location.y for a in F.EXTRAS_COSTAS}
    for nome in quais:
        perto, agacha = nome.startswith('extrasPerto'), nome.endswith('Agacha')      # perto: as mesmas armas nas costas de quem está sem mochila: encostadas no corpo
        for o in mochila:
            o.hide_render = perto
        for a in F.EXTRAS_COSTAS:
            EX['costas_' + a].location.y = LONGE[a] - (17 if perto else 0)
        colunas = ['costas_' + a for a in F.EXTRAS_COSTAS] if perto or agacha else F.EXTRAS if nome == 'extras' else F.QUADROS_CLASSE[F.CLASSE[nome]]
        pecas = {}
        for dnome, ang in dirs:
            li = [d[0] for d in F.DIRS].index(dnome)
            for ci, q in enumerate(colunas):
                if so_q and q not in so_q.split(','):
                    continue
                if nome.startswith('extras'):
                    N.posiciona(J, 'agachado' if agacha else 'parado', ang)
                    dono = EX[q]
                    for o in topo:
                        o.hide_render = q in F.EXTRAS_CABECA
                else:
                    N.posiciona(J, q, ang)
                    dono = AR[nome]
                    if nome == 'arco':
                        AR['_puxada'].scale = (1, 1, 1) if q == 'arco1' else (0, 0, 0)
                        AR['_solta'].scale = (0, 0, 0) if q == 'arco1' else (1, 1, 1)
                dono.scale = (1, 1, 1)
                im = desenha(dono)
                dono.scale = (0, 0, 0)
                if im:
                    pecas['%d,%d' % (li, ci)] = im
        saida = os.path.join(op('previa') or SAIDA, nome)
        N.guarda(pecas, saida, colunas)


if __name__ == '__main__':
    main()
