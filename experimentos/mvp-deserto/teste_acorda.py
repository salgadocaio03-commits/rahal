"""Acordar em outro lugar (preso pelas Correntes, levado pela tempestade...) sem tranco: a tela só abre com o chão pronto. Uso: teste_acorda.py PORTA"""
import sys
import teste_desempenho as D
from playwright.sync_api import sync_playwright
D.PORTA = sys.argv[1]; ruim = 0
def ok(c, t):
    global ruim; ruim += not c; print('OK   ' if c else 'FALHA', t)
with sync_playwright() as p:
    b, pg, erros, _ = D.abre(p)
    for cela in ('raspagem', 'tuneis'):
        r = pg.evaluate("""async cela => { hora(11); vai(14000, 60000); await roda(200, () => calmo()); const E = document.getElementById('escuro'), u0 = m.M.chao.urgentes(), x0 = m.eu.x; let abriu = -1, foi = -1, falta = 0; m.comecaEvento('nocaute', { por: 'bandido', cela });
          const r = await roda(420, i => { const on = E.classList.contains('on'); if (foi < 0 && Math.abs(m.eu.x - x0) > 3000) foi = i; if (foi >= 0 && abriu < 0 && !on) { abriu = i; if (!m.M.chao.inteiro(m.cam.x, m.cam.y, 960, 540)) falta++; } }); return { l: [...r.l], abriu, foi, falta, urg: m.M.chao.urgentes() - u0, ev: !!m.G.evento }; }""", cela)
        c = D.conta(r['l'][1:]); ok(r['foi'] > 0 and r['abriu'] >= r['foi'] and not r['falta'] and not r['ev'], f"{cela}: a tela abre {r['abriu'] - r['foi']} quadros depois de você ser levado, com o chão inteiro"); ok(r['urg'] == 0 and c['pior'] < 60, f"{cela}: sem pintar às pressas ({r['urg']}), pior quadro {c['pior']:.0f} ms")
    ok(not erros, f'sem erros {erros[:3]}'); b.close()
sys.exit(ruim > 0)
