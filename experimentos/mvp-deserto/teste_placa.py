"""Quanto desenho (MB) a tela pede à placa de vídeo num quadro. Folha inteira de gente não pode ir para lá (arte.js, recorta): passa do que
o navegador guarda na placa e ele reenvia tudo a cada quadro. E o ritmo: numa tela de 60 quadros, cada quadro anda um passo, nunca zero e dois.
Uso: python3 teste_placa.py [porta]"""
import sys
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; sys.argv = ['x', PORTA, 'nada']
import teste_desempenho as T
from playwright.sync_api import sync_playwright
falhas = 0
def ok(c, t):
    global falhas; print(('OK   ' if c else 'FALHA ') + t, flush=True); falhas += not c
with sync_playwright() as p:
    b, pg, erros, _ = T.abre(p)
    pg.evaluate("""() => { window.US = new Map(); const o = CanvasRenderingContext2D.prototype.drawImage; CanvasRenderingContext2D.prototype.drawImage = function (i, ...a) {
      if (!this.getContextAttributes().willReadFrequently) US.set(i, (i.naturalWidth || i.width) * (i.naturalHeight || i.height) * 4e-6); return o.call(this, i, ...a); }; }""")
    for n, teto in (('luta', 70), ('chacina', 70), ('noite', 60), ('povo', 60)):
        t, antes, _c = T.CENAS[n]; pg.evaluate(f"async () => {{ anda(); {antes}; await roda(60, () => calmo()); }}")
        r = pg.evaluate("async () => { const v = []; for (let i = 0; i < 60; i++) { US.clear(); await roda(1, () => calmo()); v.push([...US.values()].reduce((a, x) => a + x, 0)); } return Math.round(Math.max(...v)); }")
        ok(r <= teto, f'{t}: no máximo {r} MB de desenho por quadro (limite {teto}; antes do recorte eram até 312)')
    # o relógio da tela tremendo um pouco, como no computador de verdade
    r = pg.evaluate("""async () => { let n = 0; const M = m.G, l = []; let rel = performance.now() + 1e6, ant = M.t; const fila = []; const raf = window.requestAnimationFrame; umQuadro();
      return await (async () => { for (let i = 0; i < 300; i++) { const t0 = m.G.t; tremido((i * 7919 % 13 - 6) / 6); l.push(Math.round((m.G.t - t0) * 60)); if (i % 20 === 0) await respira(); } return [l.filter(x => x === 1).length, l.filter(x => x === 0).length, l.filter(x => x > 1).length]; })(); }""")
    ok(r[0] >= 297, f'cada quadro anda um passo, mesmo com o relógio da tela tremendo (um: {r[0]}, nenhum: {r[1]}, dois: {r[2]})')
    # numa tela de 144 quadros o boneco anda um pouco em cada quadro, sem repetir o de antes, e o lugar dele na conta do jogo não muda
    pg.evaluate(f"async () => {{ anda(); {T.CENAS['deserto'][1]}; await roda(40, () => calmo()); }}")
    r = pg.evaluate("""async () => { anda(); const e = m.eu, S = m.SUAVE, d = []; let fora = 0; e.estado = 'livre'; anda('KeyD'); let a = null;
      for (let i = 0; i < 500; i++) { const p0 = e.x; quadroEm(1000 / 144); if (i > 250 && S.desenhou) { if (a !== null) d.push(S.desenhou[0] - a); a = S.desenhou[0]; if (Math.abs(e.x - S.desenhou[0]) > 8) fora++; } if (i % 20 === 0) await respira(); }
      anda(); d.sort((x, y) => x - y); const med = d[d.length >> 1]; return { n: d.length, med, parado: d.filter(x => Math.abs(x) < med * 0.3).length, pulo: d.filter(x => x > med * 1.8).length, fora }; }""")
    ok(r['n'] > 200 and r['med'] > 0.3 and r['parado'] <= 4 and r['pulo'] <= 4 and not r['fora'], f'tela de 144 quadros: o boneco anda igual em todos eles {r}')
    ok(not erros, f'sem erros no console {erros[:3]}'); b.close()
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
