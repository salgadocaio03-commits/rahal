"""O dia de 31 minutos (relogio.js): só o dia claro estica; o corpo e quem anda pelo mapa seguem o tempo de verdade.
Uso: python3 teste_dia.py [porta]"""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 960, 'height': 540}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.R = await import('./relogio.js?' + V); window.G = m.G; window.eu = m.eu; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); G.evento = null; G.parada = 0; Object.assign(eu, { vida: 1, sangra: 0, caido: false, estado: 'livre', furtivo: 99, ifr: 99 }); };
      window.poe = (x, y) => { limpa(); Object.assign(eu, { x, y, sub: false, acao: null, vx: 0, vy: 0 }); };
      window.passa = (s, f) => { for (let i = 0; i < Math.round(s * 30); i++) { limpa(); if (f) f(i); m.passo(1 / 30); } }; window.hora = h => { G.min = h * 60; }; }""")
    r = e("() => { let pior = 0; for (let t = 0; t < 4320; t += 7.3) pior = Math.max(pior, Math.abs(R.minutos(R.segundos(t)) - t)); return [pior, R.segundos(1440), R.segundos(1080) - R.segundos(420), R.soma(1080, 60)]; }")
    ok(r[0] < 1e-6 and r[1] == 1860 and r[2] == 1080 and r[3] == 1140, f'a conta vai e volta certa: dia de {r[1] / 60:.0f} minutos, {r[2] / 60:.0f} de claro')
    # um dia inteiro, contado no relógio de verdade
    r = e("""() => { poe(14000, 30000); G.tormenta = null; hora(0); G.amanheceu = G.dia; const d = G.dia, n = {}; let s = 0; while (G.dia === d && s < 3000) { const h = G.min / 60, k = h < 7 ? 'amanhecer' : h < 18 ? 'claro' : 'noite'; limpa(); eu.need = { fome: .1, sede: .1, sono: .1 }; G.tormenta = null; __mvp.passo(1 / 30); s += 1 / 30; n[k] = (n[k] || 0) + 1 / 30; } return [s, n]; }""")
    ok(abs(r[0] - 1860) < 2 and abs(r[1]['claro'] - 1080) < 2 and abs(r[1]['amanhecer'] - 420) < 1 and abs(r[1]['noite'] - 360) < 1, f"um dia jogado: {r[0]:.0f} s; claro {r[1]['claro']:.0f}, antes das sete {r[1]['amanhecer']:.0f}, depois das seis da tarde {r[1]['noite']:.0f}")
    # o corpo não olha o relógio: o mesmo gasto de dia e de noite (perto das seis, para o frio da noite não entrar na conta)
    r = e("""() => { const o = {}; for (const h of [16, 18.1]) { poe(14000, 30000); hora(h); G.tormenta = null; const n0 = { fome: .1, sede: .1, sono: .1 }; eu.need = { ...n0 }; passa(60, () => { eu.sub = true; }); o[h] = [eu.need.fome - .1, eu.need.sede - .1, eu.need.sono - .1, G.min - h * 60]; } return o; }""")
    ok(all(abs(r['16'][i] / r['18.1'][i] - 1) < .02 for i in range(3)) and abs(r['16'][3] - 36.7) < .3 and abs(r['18.1'][3] - 60) < .3, f"em um minuto de verdade, fome, sede e sono iguais no dia claro e depois dele ({r['16'][0]:.3f}, {r['16'][1]:.3f}, {r['16'][2]:.3f}); o relógio andou {r['16'][3]:.0f} e {r['18.1'][3]:.0f}")
    r = e("""() => { const o = []; for (const h of [12, 21]) { poe(14000, 30000); hora(h); eu.sub = true; const v = []; for (let i = 0; i < 300; i++) { __mvp.fechaFala(); G.evento = null; if (!i) Object.assign(eu, { vida: 1, sangra: .6, furtivo: 99 }); __mvp.passo(1 / 30); } o.push(1 - eu.vida); } limpa(); return o; }""")
    ok(r[0] > .005 and abs(r[0] / r[1] - 1) < .05, f'o sangue corre igual de dia e de noite ({r[0]:.3f} e {r[1]:.3f} em dez segundos)')
    # quem anda conforme a hora continua no mesmo passo
    r = e("""() => { const E = __mvp.EST, F = E.patrulhaF || __mvp.gente.filter(g => g.guarda && g.ritmo === 2 && /Ferrugem/.test(g.nome)), v = h => { hora(h); poe(14000, 30000); passa(.1); const c = E.CARA[2], s = E.est(c); Object.assign(s, { est: 'anda', s: 6000, dir: 1, acampa: null, calmo: 1e9 }); const a = s.s; passa(10); return Math.abs(s.s - a) / 10; }; return [v(12), v(19)]; }""")
    ok(abs(r[0] - 58) < 1 and abs(r[1] - 58) < 1, f'a caravana longe anda igual ao meio-dia e às sete da noite ({r[0]:.0f} e {r[1]:.0f} por segundo)')
    r = e("""() => { const E = __mvp.EMB, P = E.patrulha, v = h => { G.min = h * 60; let m = 0; for (let k = 0; k < 4; k++) { G.min = h * 60 + k * 45; poe(169000, 18900); passa(.1); const p = { ...P[0].posto }; passa(1); const q = P[0].posto; m = Math.max(m, Math.min(60, Math.hypot(q.x - p.x, q.y - p.y))); } return m; }; return [v(12), v(19)]; }""")
    ok(abs(r[0] - 40) < 6 and abs(r[1] - 40) < 6, f'a patrulha do Forte também ({r[0]:.0f} e {r[1]:.0f})')
    r = e("""() => { poe(27500, 57500); G.dia = 6; G.amanheceu = 6; hora(9.02); __mvp.passo(1 / 30); const c = () => G.cinz.comboio || Object.values(G.cinz).find(o => o && typeof o === 'object' && 's' in o && 'est' in o); const a = c().s; passa(20); return [c().est, (c().s - a) / 20]; }""")
    ok(r[0] == 'anda' and abs(r[1] - 78) < 2, f'o comboio de ferro sai às nove e anda no passo de sempre ({r[1]:.0f} por segundo)')
    # tempestade: dura o mesmo que antes, avisa 25 segundos antes
    r = e("""() => { const l = []; for (let i = 0; i < 400; i++) { G.dia = 10 + i; G.tormenta = null; __mvp.amanhecer(G.dia); const T = G.tormenta; if (T) l.push(R.segundos(T.em + T.dur) - R.segundos(T.em)); } return [l.length, Math.min(...l), Math.max(...l)]; }""")
    ok(r[0] > 60 and 78 < r[1] and r[2] < 152, f'{r[0]} tempestades: de {r[1]:.0f} a {r[2]:.0f} segundos de verdade')
    r = e("""() => { poe(14000, 30000); hora(12); G.tormenta = { dia: G.dia, em: 760, dur: 60, avisou: 0, passou: 0 }; let s = 0, av = null, com = null; passa(75, () => { s += 1 / 30; if (G.tormenta && G.tormenta.avisou && av === null) av = s; if (G.torm > 0 && com === null) com = s; }); G.tormenta = null; return [av, com]; }""")
    ok(r[0] and r[1] and abs(r[1] - r[0] - 25) < 1.5, f'o aviso vem {r[1] - r[0]:.0f} segundos antes dela')
    r = e("""() => { const l = []; for (let i = 0; i < 300; i++) { G.dia = 500 + i; __mvp.amanhecer(G.dia); const T = G.verde.chuva; if (T) l.push(R.segundos(T.em + T.dur) - R.segundos(T.em)); } return [l.length, Math.min(...l), Math.max(...l)]; }""")
    ok(r[0] > 80 and 118 < r[1] and r[2] < 262, f'a chuva do Verde: de {r[1]:.0f} a {r[2]:.0f} segundos')
    ok(not erros, 'nenhum erro: ' + str(erros[:3])); b.close()
print('Falhas:', falhas); sys.exit(1 if falhas else 0)
