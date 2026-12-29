"""Rahal: o emblema das facções (três postos, tingido pela cor de quem você serve) e as roupas lendárias da carreira solo.
O heroi.py chama veste(), como as de roupas2.py.

    python3 experimentos/sprite-detalhado/heroi.py andarilho --camadas=emblema1,emblema2,emblema3
Cor: 'emblema*' é a cor da facção, 'camisa*' a do item; as outras ficam como estão.
"""
import math
import random

from gente2 import cone
from gente import LADOS, F, anel, bola, caixa, em_volta, fio, pano, r, tubo

NOVAS = ['emblema1', 'emblema2', 'emblema3', 'mantoLuas', 'aventalForja', 'couroVelho', 'botasVento', 'perneira']
CORES = {'emblema': '#5f7fb8', 'emblema_clara': '#8aa6d6', 'emblema_escura': '#3f5a8c', 'lua_c': '#f2ecd0', 'pelo_v': '#8a6a48', 'pelo_c': '#c2a070', 'dente_v': '#e8dcb8'}


def G(cam):
    F.GRUPO[0] = cam


def faixa_braco(J, k):   # a faixa no braço esquerdo, com o nó e as duas pontas soltas
    om = J['ombro_' + LADOS[0][0]]
    s = LADOS[0][1]
    tubo('em_f', 8.7 * k, 8.4 * k, 8.4, (0, 0, -8.6), 'emblema', om, lados=22, dobra=0.5)
    anel('em_f1', 8.5 * k, 0.8, (0, 0, -8.8), 'emblema_clara', om)
    anel('em_f2', 8.3 * k, 0.8, (0, 0, -16.8), 'emblema_escura', om)
    bola('em_no', 2.3, (8.6 * k * s, 1.4, -12.6), 'emblema_clara', om, esc=(0.8, 1.1, 1.1))
    for q in (-1, 1):
        caixa('em_p%d' % q, (1.2, 3.0, 9.4), (9.2 * k * s, 1.8 + 2.0 * q, -18), 'emblema' if q > 0 else 'emblema_escura', om, 0.4, rot=(r(13 * q), r(-7 * s), 0))


def emblema(J, k, n):
    G('emblema%d' % n)
    faixa_braco(J, k)
    tr = J['tronco']
    f = -11.4 * k
    if n == 2:      # o pano costurado no peito, com o broche redondo
        caixa('em_pano', (11.4, 1.6, 12.6), (6.6, f, 35), 'emblema', tr, 0.8, rot=(0, r(4), 0))
        caixa('em_barra', (11.6, 1.8, 1.7), (6.7, f - 0.2, 29.4), 'emblema_escura', tr, 0.4, rot=(0, r(4), 0))
        c = tubo('em_br', 3.7, 3.7, 1.4, (6.4, f - 0.9, 35.8), 'ouro', tr, rot=(r(90), 0, 0), lados=18)
        c.name = 'em_br'
        bola('em_brc', 1.9, (6.4, f - 2.2, 35.8), 'emblema_clara', tr, esc=(1, 0.5, 1))
    if n == 3:      # a banda atravessada, com broche grande, e a ombreira de pano com franja
        for y, s in ((f, 1), (-f, -1)):
            caixa('em_banda%d' % s, (9.6, 1.8, 46), (0, y, 27.5), 'emblema', tr, 0.7, rot=(0, r(38), 0))
            for q in (-1, 1):
                caixa('em_bd%d%d' % (s, q), (1.5, 2.0, 46), (4.4 * q * math.cos(r(38)), y - 0.2 * s, 27.5 - 4.4 * q * math.sin(r(38))), 'emblema_clara', tr, 0.4, rot=(0, r(38), 0))
        caixa('em_bom', (9.4, 21 * k, 2.0), (12.6, 0, 46.4), 'emblema', tr, 0.8, rot=(0, r(20), 0))
        tubo('em_br', 5.2, 5.2, 1.8, (0, f - 1.0, 28), 'ouro', tr, rot=(r(90), 0, 0), lados=20)
        bola('em_brc', 2.9, (0, f - 2.8, 28), 'emblema_clara', tr, esc=(1, 0.5, 1))
        for lado, s in LADOS:
            om = J['ombro_' + lado]
            bola('em_omb_' + lado, 8.9 * k, (0.2 * s, 0, 0.6), 'emblema', om, esc=(1, 1, 0.82))
            for q in range(10):
                x, y = em_volta(8.9 * k, q * 36)
                caixa('em_fr%s%d' % (lado, q), (1.2, 1.2, 4.2), (x, y, -4.4), 'ouro', om, 0.3)


def manto_luas(J, k):
    """O manto da Cega Ilda: noite inteira num pano, barra rasgada, duas luas de osso no fecho e estrelas bordadas."""
    G('mantoLuas')
    tr = J['tronco']
    caixa('ml_base', (30 * k, 18.8 * k, 38), (0, 0, 27), 'camisa_escura', tr, 7.4)
    pano('ml_ombro', 13.8 * k, 21.6 * k, 22, 'camisa', tr, (0, 0, 49), ach=0.70, pregas=9, fundo=0.9, semente=3)
    pano('ml_cai', 17.4 * k, 22.6 * k, 60, 'camisa', tr, (0, 1.6, 40), ach=0.74, pregas=10, fundo=1.3, rasgo=3.4, abre=(0, 74), semente=7)
    pano('ml_gola', 8.6, 11.4, 8, 'camisa_clara', tr, (0, 0.6, 52), ach=0.86, pregas=5, fundo=0.6)
    bola('ml_lua1', 3.4, (-3.6, -13.4 * k, 42.6), 'lua_c', tr, esc=(1, 0.42, 1))
    bola('ml_lua2', 2.3, (3.4, -13.6 * k, 41.2), 'lua_c', tr, esc=(1, 0.42, 1))
    fio('ml_corr', [(-3.6, -13.6 * k, 40), (0, -14.0 * k, 37.6), (3.4, -13.8 * k, 39.4)], 0.6, 'ouro', tr)
    rnd = random.Random(11)
    for q in range(30):
        g, t = 40 + rnd.random() * 280, rnd.random()
        x, y = em_volta((18.4 + 5 * t) * k, g, 0.76)
        bola('ml_e%d' % q, 0.95 if q % 4 else 1.4, (x, y + 1.6, 36 - 50 * t), 'lua_c', tr, seg=6)
    for lado, s in LADOS:
        tubo('ml_m_' + lado, 6.6 * k, 5.8 * k, 16, (0, 0, 0), 'camisa_escura', J['cotovelo_' + lado], lados=18, dobra=0.6)
        tubo('ml_mm_' + lado, 7.0 * k, 6.6 * k, 25, (0, 0, 0), 'camisa_escura', J['ombro_' + lado], lados=18)


def avental_forja(J, k):
    """O avental do Zé Bigorna: couro grosso queimado de faísca, placas de bigorna no peito e nos ombros, cinto de elos."""
    G('aventalForja')
    tr, pel = J['tronco'], J['pelve']
    caixa('af_couro', (30.4 * k, 18.6 * k, 38), (0, 0, 26.6), 'camisa', tr, 7.2, dobra=0.8)
    caixa('af_placa', (21, 2.6, 15), (0, -11.0 * k, 35.6), 'ferro', tr, 1.4)
    caixa('af_plc', (17, 1.4, 2.2), (0, -12.4 * k, 40.8), 'ferro_claro', tr, 0.5)
    caixa('af_big1', (10, 1.4, 3), (0, -12.6 * k, 37), 'ferro_claro', tr, 0.5)      # a bigorna em relevo
    caixa('af_big2', (4.6, 1.4, 3.4), (0, -12.6 * k, 34), 'ferro_claro', tr, 0.4)
    caixa('af_big3', (8, 1.4, 1.8), (0, -12.6 * k, 31.6), 'ferro_claro', tr, 0.4)
    for sx in (-1, 1):
        for sz in (-1, 1):
            bola('af_rb%d%d' % (sx, sz), 1.2, (9 * sx, -12.4 * k, 35.6 + 5.8 * sz), 'ouro', tr, seg=8)
        fio('af_alca%d' % sx, [(9 * sx, -10.4 * k, 43), (9.4 * sx, -4, 48.4), (7 * sx, 6, 47), (-5 * sx, 10.6 * k, 34), (-10 * sx, 9.8 * k, 18)], 1.8, 'couro', tr)
    for q in range(11):
        x, y = em_volta(15.8 * k, q * 360 / 11, 0.7)
        anel('af_elo%d' % q, 2.4, 0.9, (x, y, 9.6), 'metal', pel, rot=(r(90), 0, r(q * 360 / 11 + (40 if q % 2 else 0))))
    pano('af_saia', 15.4 * k, 18.8 * k, 32, 'camisa', pel, (0, -0.4, 8), ach=0.76, abre=(180, 214), pregas=4, fundo=0.7, rasgo=1.6)
    for q, (x, z) in enumerate(((-7, -4), (5, -9), (-2, -16), (9, -14), (-10, -18))):
        bola('af_q%d' % q, 1.8, (x, -14.6 * k, z), 'camisa_escura', pel, esc=(1, 0.4, 0.9), seg=8)
    for lado, s in LADOS:
        om, co = J['ombro_' + lado], J['cotovelo_' + lado]
        bola('af_o_' + lado, 8.8 * k, (0.4 * s, 0, 0.4), 'ferro', om, esc=(1, 1, 0.86))
        anel('af_oa_' + lado, 8.6 * k, 1.1, (0.4 * s, 0, -2.6), 'ferro_claro', om)
        tubo('af_b_' + lado, 6.8 * k, 5.9 * k, 13, (0, 0, -2), 'couro', co, lados=18)
        for q in (-4, -12):
            anel('af_ba%s%d' % (lado, q), 6.6 * k + q * 0.05, 0.9, (0, 0, q), 'metal', co)


def couro_velho(J, k):
    """O couro da Velha Hiena: pelo comprido nos ombros, colar de dentes, mangas de couro cru costuradas."""
    G('couroVelho')
    tr = J['tronco']
    caixa('cv_base', (30.4 * k, 19 * k, 39), (0, 0, 27), 'camisa', tr, 7.4, dobra=1.2)
    for q in range(6):
        for s in (-1, 1):
            caixa('cv_c%d%d' % (q, s), (4.6, 1.2, 1.0), (1.8 * s, -10.6 * k, 9 + q * 5), 'camisa_clara', tr, 0.3, rot=(0, r(34 * s), 0))
    rnd = random.Random(5)
    for fila in range(4):                      # a juba: tufos que caem do pescoço para os ombros
        for q in range(22):
            g = q * 360 / 22 + fila * 8
            x, y = em_volta((9.6 + fila * 3.6) * k, g, 0.74)
            cone('cv_p%d_%d' % (fila, q), 3.0, 0.3, 9 + rnd.random() * 4, 'pelo_c' if rnd.random() < 0.35 else 'pelo_v', tr, (x, y, 50 - fila * 3.4), (r(118 - 6 * fila + rnd.random() * 14), 0, r(g)), 6, True)
    for q in range(7):
        x, y = em_volta(13.4 * k, -42 + q * 14, 0.92)
        cone('cv_d%d' % q, 1.5, 0.2, 5.6, 'dente_v', tr, (x, y - 1.2, 36.4 - 2.4 * math.cos(r(-90 + q * 30))), (r(180), 0, 0), 7, True)
    fio('cv_col', [(*em_volta(13.2 * k, -48 + q * 12, 0.92), 37.4 - 2.4 * math.cos(r(-90 + q * 22.5))) for q in range(9)], 0.6, 'couro', tr)
    for lado, s in LADOS:
        om, co = J['ombro_' + lado], J['cotovelo_' + lado]
        bola('cv_o_' + lado, 7.8 * k, (0, 0, -1), 'camisa', om)
        tubo('cv_m_' + lado, 7.4 * k, 6.8 * k, 26, (0, 0, 0), 'camisa', om, lados=20, dobra=1.0)
        for q in range(9):
            x, y = em_volta(8.0 * k, q * 40)
            cone('cv_t%s%d' % (lado, q), 2.6, 0.3, 9, 'pelo_v' if q % 3 else 'pelo_c', om, (x, y, 1), (r(162), 0, r(q * 40)), 6, True)
        tubo('cv_a_' + lado, 6.6 * k, 5.6 * k, 16, (0, 0, 0), 'camisa_escura', co, lados=18, dobra=0.8)
        anel('cv_pu_' + lado, 5.9 * k, 1.9, (0, 0, -14.4), 'pelo_v', co)


def botas_vento(J, k, pk):
    """As botas do vento: cano alto azul de couro fino, sola quase nenhuma, asas de pena de urubu no tornozelo."""
    G('botasVento')
    for lado, s in LADOS:
        jo, to = J['joelho_' + lado], J['tornozelo_' + lado]
        ch = -F.CANELA
        tubo('bv_cano_' + lado, 7.2 * k, 6.0 * pk, 24, (0, 0, ch + 24), 'bota', jo, lados=24, dobra=0.5)
        anel('bv_boca_' + lado, 7.1 * k, 1.1, (0, 0, ch + 24), 'bota_clara', jo)
        for q in range(4):
            caixa('bv_l%s%d' % (lado, q), (6.4, 1.1, 1.0), (0, -7.0 * k + q * 0.25, ch + 19 - q * 4.4), 'bota_clara', jo, 0.3, rot=(0, r(16 if q % 2 else -16), 0))
        bola('bv_pe_' + lado, 6.7 * pk, (0, -4.6, -4.0), 'bota', to, esc=(0.88, 1.66, 0.76), seg=22)
        bola('bv_calc_' + lado, 6.0 * pk, (0, 2.4, -3.6), 'bota', to, esc=(0.96, 1, 0.9), seg=18)
        cone('bv_bico_' + lado, 3.6, 0.6, 6, 'bota_escura', to, (0, -13.6, -4), (r(76), 0, 0), 10, True)
        caixa('bv_sola_' + lado, (10.6 * pk, 21 * pk, 1.4), (0, -5.0, -9.0), 'bota_escura', to, 0.6)
        for q in range(4):                     # as penas, abertas para trás
            caixa('bv_pena%s%d' % (lado, q), (0.9, 9.6 - q * 1.4, 2.5), (6.9 * k * s, 6.6 - q * 0.8, 1.6 + q * 2.6), 'osso' if q % 2 else 'bota_clara', to, 0.5, rot=(r(34 + q * 9), 0, r(-14 * s)))


def perneira(J, k):
    """As perneiras do Velho do Fundo: casco de caranguejo em gomos, joelho de concha, ganchos de osso."""
    G('perneira')
    for lado, s in LADOS:
        cx, jo = J['coxa_' + lado], J['joelho_' + lado]
        for q in range(3):
            anel('pr_g%s%d' % (lado, q), 8.6 * k - q * 0.35, 2.3, (0.6 * s, -0.4, -6 - q * 5.6), 'calca' if q % 2 else 'calca_clara', cx, esc=(1, 1, 1.25))
        bola('pr_j_' + lado, 8.0 * k, (0, -2.0, 0.4), 'calca_clara', jo, esc=(1, 0.92, 0.94))
        for q in range(5):
            fio('pr_jc%s%d' % (lado, q), [(0, -9.6 * k, -4), ((q - 2) * 2.0, -9.8 * k, 1), ((q - 2) * 3.0, -7.6 * k, 5.6)], 0.5, 'calca_escura', jo)
        for q in range(4):
            tubo('pr_c%s%d' % (lado, q), 7.9 * k - q * 0.4, 7.2 * k - q * 0.4, 5.4, (0, -0.4, -4.4 - q * 5), 'calca' if q % 2 else 'calca_clara', jo, lados=20)
            cone('pr_e%s%d' % (lado, q), 1.5, 0.2, 4.4, 'dente_v', jo, (7.6 * k * s, 0, -6.6 - q * 5), (0, r(100 * s), 0), 7, True)


def veste(J, raca, so=None):
    k, pk = 1.06 if raca == 'casco' else 1.0, 1.05 if raca != 'andarilho' else 1.0
    for nome, faz in (('emblema1', lambda: emblema(J, k, 1)), ('emblema2', lambda: emblema(J, k, 2)), ('emblema3', lambda: emblema(J, k, 3)), ('mantoLuas', lambda: manto_luas(J, k)),
                      ('aventalForja', lambda: avental_forja(J, k)), ('couroVelho', lambda: couro_velho(J, k)), ('botasVento', lambda: botas_vento(J, k, pk)), ('perneira', lambda: perneira(J, k))):
        if so is None or nome in so:
            faz()
    F.GRUPO[0] = None
