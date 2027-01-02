"""Chegar a pé (correndo) num lugar, com um save de verdade: onde engasga e por quê. Uso: teste_chega.py PORTA ARQUIVO.json LUGAR"""
import json, sys
import teste_desempenho as D
from playwright.sync_api import sync_playwright
porta, save, lugar = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]; D.PORTA = porta
with sync_playwright() as p:
    b, pg, erros, _ = D.abre(p)
    pg.evaluate("""async ([d, k]) => { const V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0], S = await import('./salvar.js?' + V); m.aplicaSave(S.converte(d)); m.G.modo = 'jogo'; hora(12); calmo(); const e = m.eu; Object.assign(e, { x: L[k].x - 2600, y: L[k].y + 300, sub: false });
      [m.joca, ...m.CARGAS.filter(f => f.dono), m.CAO].filter(Boolean).forEach((o, i) => Object.assign(o, { x: e.x - 50 * i, y: e.y + 40, sub: false })); await roda(240, () => calmo()); window.FER = [m.joca, ...m.CARGAS.filter(f => f.dono), m.CAO]; }""", [save, lugar])
    cdp = pg.context.new_cdp_session(pg); cdp.send('Profiler.enable'); cdp.send('Profiler.setSamplingInterval', {'interval': 500}); cdp.send('Profiler.start')
    r = pg.evaluate("""async k => { m.eu.x = L[k].x - 2600; const r = await roda(720, i => { calmo(); m.eu.x += 5.5; FER.forEach((o, j) => { o.x = m.eu.x - 50 * j - 40; o.y = m.eu.y + 40; }); }); return { l: [...r.l], q: [...r.q] }; }""", lugar)
    prof = cdp.send('Profiler.stop')['profile']; c = D.conta(r['l'][1:]); print(lugar, f"média {c['media']:.1f}, 99% {c['p99']:.1f}, pior {c['pior']:.1f}")
    base = pg.evaluate("performance.now()"); fim = prof['endTime']; de = lambda t: fim - (base - t) * 1000
    ruins = sorted(range(1, len(r['l'])), key=lambda i: -r['l'][i])[:4]
    for i in ruins:
        pr, tot = D.funcoes(prof, de(r['q'][i]), de(r['q'][i] + r['l'][i])); print(f"  quadro {i}: {r['l'][i]:.0f} ms:", ', '.join(f'{n} {v:.0f}' for n, v in sorted(pr.items(), key=lambda x: -x[1])[:5]), '||', ', '.join(f'{n} {v:.0f}' for n, v in sorted(tot.items(), key=lambda x: -x[1])[3:14]))
    print('erros', erros[:3]); b.close()
