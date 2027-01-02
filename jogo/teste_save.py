"""Mede o jogo a partir de um save de verdade (o save nunca entra no repositório). Uso: teste_save.py PORTA ARQUIVO.json [perfil]
Anda pelos lugares por onde esse save já passou, com o grupo dele, e diz o tempo da conta por quadro, o pior quadro e os erros."""
import json, sys
import teste_desempenho as D
from playwright.sync_api import sync_playwright
porta, save = sys.argv[1], json.load(open(sys.argv[2])); D.PORTA = porta; PERFIL = 'perfil' in sys.argv
with sync_playwright() as p:
    b, pg, erros, pronto = D.abre(p); print(f'abriu em {pronto:.1f} s')
    r = pg.evaluate("""async d => { const V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0], S = await import('./salvar.js?' + V); const t = performance.now(), c = S.converte ? S.converte(d) : d; m.aplicaSave(c); m.G.modo = 'jogo'; window.C0 = c;
      return [Math.round(performance.now() - t), c.v, m.eu.x, m.CAO ? [m.CAO.fome, m.CAO.sede] : 0]; }""", save); print('save aberto em', r[0], 'ms, versão', r[1], r[2:])
    LUG = ['', 'onibus', 'cidade', 'vila', 'guilda', 'fendas', 'engolida', 'porto', 'arca', 'vilapedra', 'ninho']
    if PERFIL: cdp = pg.context.new_cdp_session(pg); cdp.send('Profiler.enable'); cdp.send('Profiler.start')
    for h in (12, 21.5):
        for k in LUG:
            l = pg.evaluate("""async ([k, h]) => { const e = m.eu, dono = [m.joca, ...m.CARGAS.filter(f => f.dono), m.CAO].filter(Boolean); hora(h); if (k) { calmo(); Object.assign(e, { x: L[k].x, y: L[k].y + 260, sub: false }); dono.forEach((o, i) => Object.assign(o, { x: e.x - 50 * i, y: e.y + 40, sub: false })); }
              await roda(40, () => calmo()); const T = ['KeyD', 'KeyS', 'KeyA', 'KeyW']; let i = 0; const r = await roda(240, () => { calmo(); if (i++ % 60 === 0) anda(T[(i / 60 | 0) % 4], 'ShiftLeft'); }); anda(); return [...r.l].slice(1); }""", [k, h])
            c = D.conta(l); print(f"{h:>5} {k or 'onde salvou':12} média {c['media']:.1f} ms, 99% {c['p99']:.1f}, pior {c['pior']:.1f}", flush=True)
    if PERFIL:
        pr, tot = D.funcoes(cdp.send('Profiler.stop')['profile']); s = sum(pr.values()); print('\n'.join(f'{100 * v / s:5.1f}% {n}' for n, v in sorted(pr.items(), key=lambda x: -x[1])[:22]))
    print('memória', round(D.memoria(b)), 'MB; erros', erros[:4]); b.close()
