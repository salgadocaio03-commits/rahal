"""Os animais com desenho novo (arte/bichos): arquivos, andar sem escorregar, golpes, rabada da Couraça, carcaça e memória.
Uso: python3 teste_bichos.py [porta]. Fotos em fotos/."""
import json, os, sys
from PIL import Image
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI); os.makedirs('fotos', exist_ok=True)
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:300])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:200] + ' ' + (m.location or {}).get('url', '')[-50:]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(500)
    nomes = e('Object.keys(__mvp.ARTE.BICHOS)'); ruins = []
    for n in nomes:   # arquivos
        c = 'arte/bichos/' + n
        try: i = json.load(open(c + '.json'))
        except Exception: ruins.append(n + ' (falta)'); continue
        gs = i.get('grupos') or [''] * len(i['colunas']); esp = i.get('espelho') or {}
        tam = {g: Image.open(c + ('_' + g if g else '') + '.png').size for g in set(gs)}
        for l in range(8):
            for k, q in enumerate(i['colunas']):
                r = i['quadros'].get(f"{esp.get(str(l), l)},{k}")
                if not r or r[0] + r[2] > tam[gs[k]][0] or r[1] + r[3] > tam[gs[k]][1]: ruins.append(f'{n} {l} {q}')
        print(f"     {n}: " + ', '.join(f"{g or 'andar'} {t[0] * t[1] * 4e-6:.0f} MB" for g, t in tam.items()))
    ok(not ruins, f'os {len(nomes)} animais têm todos os quadros nas oito direções {ruins[:6]}')
    e("""() => { const m = __mvp; m.G.min = 11 * 60; m.G.torm = 0; const X = 20000, Y = 1800; window.PALCO = [X, Y];
      Object.assign(m.eu, { x: X, y: Y, furtivo: 999, ifr: 999 }); window.F = {};
      for (const f of m.gente) if (f.fera && !F[f.fera]) F[f.fera] = f; else if (f.fera) f.oculto = true; }""")
    pg.wait_for_timeout(300)
    # todos parados em volta, e depois cada um andando e correndo: a imagem tem de ser a nova e o passo tem de fechar com a distância
    e("""() => { let i = 0; for (const n in F) { Object.assign(F[n], { x: PALCO[0] - 480 + (i % 4) * 320, y: PALCO[1] - 190 + (i >> 2) * 330, dir: 2, ang: Math.PI / 2, casa: { x: PALCO[0], y: PALCO[1] }, inimigo: false, oculto: false, modo: 'fica' }); i++; } __mvp.eu.y += 60; }""")
    e("() => { for (const n in F) __mvp.ARTE.pede(n, performance.now() / 1000); }")   # os do fundo do palco ficam longe demais para o jogo chamar sozinho
    pg.wait_for_timeout(2500); pg.screenshot(path='fotos/bichos_parados.png')
    prontos = {n: v for n, v in e('__mvp.ARTE.estado()') if n in nomes}
    ok(all(prontos.get(n) for n in e('Object.keys(F)')), f'todos aparecem com o desenho novo {prontos}')
    r = e("""() => { const m = __mvp, out = {}; for (const n in F) { const f = F[n], N = m.ARTE.BICHOS[n]; out[n] = [];
        for (const [v, k] of [[60, 0], [200, 1]]) { f.ph = 0; f.estado = 'livre'; f.dir = 2; f.vx = v; f.vy = 0; const xa = f.x, ya = f.y; f.y = PALCO[1] - 190 + 7 * 330; const x0 = f.x; f.bloqT = 0;   // num lugar vazio, para não esbarrar no vizinho
          for (let i = 0; i < 40; i++) { f.dir = 2; f.vx = v; f.vy = 0; m.moveBicho(f, 1 / 60); }
          out[n].push(+((f.x - x0) / f.ph / N[k]).toFixed(2)); f.x = xa; f.y = ya; f.vx = 0; } } return out; }""")
    ok(all(abs(a - 1) < 0.06 for v in r.values() for a in v), f'o pé anda na mesma medida do corpo {r}')
    # fotos: andando, correndo, atacando, caído, nas oito direções
    for q, js in (('correndo', "f.anda=true;f.correndo=true;f.ph=3"), ('bote', "f.estado='morde';f.acao={t:.31,prep:.3,bote:9,rec:9,bateu:new Set()}"), ('caidos', "f.estado='livre';f.acao=null;f.caido=true")):
        e("async () => { const m = __mvp; m.pausaTeste = true; let i = 0; for (const n in F) { const f = F[n]; %s; f.dir = i++ %% 8; } for (let k = 0; k < 20; k++) { m.desenha(); await new Promise(r => setTimeout(r, 100)); } }" % js)
        pg.screenshot(path=f'fotos/bichos_{q}.png'); e('__mvp.pausaTeste = false')
    # a rabada: quem está atrás da Couraça leva; quem está na frente, não
    r = e("""() => { const m = __mvp, c = F.couraca, eu = m.eu; for (const n in F) { F[n].caido = false; F[n].estado = 'livre'; F[n].acao = null; if (n !== 'couraca') F[n].oculto = true; }
        const testa = dx => { Object.assign(eu, { x: PALCO[0] + dx, y: PALCO[1], vida: 1, equil: 1, estado: 'livre', caido: false, ifr: 0, furtivo: 0, acao: null }); Object.assign(c, { x: PALCO[0], y: PALCO[1], ang: Math.PI / 2, dir: 2, estado: 'livre', acao: null, inimigo: true, vx: 0, vy: 0 });
          m.comecaMordida(c, eu); const cauda = c.acao.cauda || 0, qs = new Set(); for (let i = 0; i < 70 && c.acao; i++) { qs.add(m.quadroFera(c)); m.passoMordida(c, 1 / 60); } return { cauda, vida: +eu.vida.toFixed(2), qs: [...qs] }; };
        const r = { atras: testa(-140), frente: testa(100) }; Object.assign(eu, { vida: 1, ifr: 999, furtivo: 999, estado: 'livre', caido: false, st: eu.st || {} }); c.inimigo = false; return r; }""")
    ok(r['atras']['cauda'] and r['atras']['vida'] < 1 and any('cauda' in q for q in r['atras']['qs']), f"a Couraça varre com a cauda quem vai por trás {r['atras']}")
    ok(not r['frente']['cauda'], f"de frente ela investe, como antes {r['frente']}")
    # carcaça
    e("() => { const m = __mvp; m.G.carcacas = []; let i = 0; for (const n of ['hiena', 'couraca', 'raposa', 'fucador']) for (const d of [0, 1.2]) { m.deixaCarcaca({ x: PALCO[0] - 480 + (i % 4) * 320, y: PALCO[1] - 120 + (i >> 2) * 330, folha: n, fera: n }, m.G.dia + m.G.min / 1440 - d); i++; } for (const n in F) F[n].oculto = true; }")
    pg.wait_for_timeout(2500); pg.screenshot(path='fotos/bichos_carcacas.png')
    print(f"     folhas abertas ao mesmo tempo: {e('__mvp.ARTE.mega()'):.0f} MB")
    ok(not erros, f'zero erros no console {erros[:3]}')
    b.close()
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
