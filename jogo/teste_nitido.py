"""As construções nítidas (nitido.js): chegam quando estão perto, ficam no mesmo lugar das pequenas, são soltas longe, pegam a cor da
região e o vento, respeitam o limite de memória e a opção leve. Usa peças de mentira (as pequenas ampliadas e pintadas de rosa), servidas só no teste.
Uso: python3 teste_nitido.py [porta] [de_verdade]   (de_verdade = usa o que estiver em arte/nitido/, para fotos)"""
import io, json, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; VERDADE = 'de_verdade' in sys.argv; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
cen = json.load(open('arte/cenario.json'))['pecas']; REAL = json.load(open('arte/nitido/cenario.json'))['pecas']; SETE = ['casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'galpao', 'muro_barro', 'portal']
NOMES = ['poco', 'tenda', 'muro_branco', 'palmeira', 'predio_engolido', 'coluna_hera', 'arvore', 'varal', 'bandeira_bando', 'casa_rocha', 'paredao']
def falsa(n):
    im = Image.open(f'arte/{n}.png').convert('RGBA'); im = im.resize((im.width * 2, im.height * 2), 0); b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()
FALSAS = {} if VERDADE else {n: falsa(n) for n in NOMES}
INFO = {'pecas': {n: {'tam': [v * 2 for v in cen[n]['tam']], 'pe': [v * 2 for v in cen[n]['pe']], 'raio': 0} for n in NOMES}}; INFO['pecas'].update({n: REAL[n] for n in SETE})
def serve(r):
    u = r.request.url.split('?')[0].split('/')[-1]
    if u == 'nitido.js' and not VERDADE: r.fulfill(body=re.sub(r'NITIDAS = \[[^\]]*\]', 'NITIDAS = ' + json.dumps(NOMES), open('nitido.js').read()), content_type='text/javascript')
    elif u == 'cenario.json' and not VERDADE: r.fulfill(json=INFO)
    elif not VERDADE and u[:-4] in FALSAS: r.fulfill(body=FALSAS[u[:-4]], content_type='image/png')
    else: r.continue_()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.route('**/nitido.js*', serve); pg.route('**/arte/nitido/**', serve)
    pg.goto(f'http://localhost:{PORTA}/'); pg.wait_for_function('window.__mvp', timeout=40000); pg.evaluate("() => { __mvp.TELA.zoom = 2; dispatchEvent(new Event('resize')); }"); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; m.pausaTeste = true; window.L = (await import('./terras.js?' + V)).LUGARES_NOVOS;
      window.vai = (x, y) => { m.fechaFala(); m.fechaMenu(); m.G.evento = null; m.G.min = 660; Object.assign(m.eu, { x, y, vida: 1, sub: y > 122000, caido: false }); m.cam.x = x - m.cam.w / 2 || x - 320; m.cam.y = y - 180; for (let i = 0; i < 6; i++) m.passo(1 / 30); m.desenha(); };
      window.tem = n => m.NIT.prontas().some(k => k.split('#')[0] === n); }""")
    def vai(x, y): e('([x, y]) => vai(x, y)', [x, y])
    def espera(f, s=12):
        for _ in range(int(s * 5)):
            e('__mvp.desenha()')
            if e(f): return True
            pg.wait_for_timeout(200)
        return False
    if VERDADE:
        PARTE = next((a for a in sys.argv if '/' in a), '1/1'); k, n = map(int, PARTE.split('/')); 
        e("""(sete) => { window.J = {}; window.TODAS = [...new Set([...__mvp.M.coisas, ...__mvp.M.terras.todas])]; for (const n of sete) { const q = __mvp.M.coisas.find(c => c.nome === n); J[n] = q && [q.img.width, q.img.height, q.ox, q.oy]; } }""", SETE)
        if k == 1:
            for m in SETE: ok(e(f"J['{m}']") == REAL[m]['tam'] + REAL[m]['pe'], f"{m} entra no tamanho em que foi desenhada: {e(f'J[{m!r}]')}")
        maior = 0
        for m in [x for x in REAL if x not in SETE and x != 'lombo_duna'][k - 1::n]:   # o lombo anda com o bicho: quem confere é o teste_dunas.py desenho
            c = e(f"(() => {{ const c = TODAS.find(c => c.nome === '{m}' && !c.oculto) || TODAS.find(c => c.nome === '{m}'); return c && [c.x, c.y, c.ox, c.oy, !!c.oculto]; }})()")
            if not c: ok(False, f'{m} não está no mapa'); continue
            vai(c[0] + 40, c[1] + (75 if c[1] > 122000 else 120))
            if c[4]: print('     (escondida agora)', m); continue
            foi = espera(f"tem('{m}')")
            for _ in range(30):   # há mais de uma igual no mapa, cada uma com a cor do lugar: espera a que está perto
                N = e(f"(() => {{ const c = __mvp.M.coisas.filter(c => c.nome === '{m}' && !c.oculto).sort((a, b) => Math.hypot(a.x - __mvp.eu.x, a.y - __mvp.eu.y) - Math.hypot(b.x - __mvp.eu.x, b.y - __mvp.eu.y))[0], N = __mvp.NIT.da(c.img); return N && [N.w, N.h, N.ox, N.oy, N.d]; }})()")
                if N: break
                e('__mvp.desenha()'); pg.wait_for_timeout(200)
            ok(foi and N == cen[m]['tam'] + cen[m]['pe'] + [2], f'{m}: nítida, no tamanho e no pé da antiga {N}'); maior = max(maior, e('__mvp.NIT.mega()'))
            for hora, t in ((660, 'dia'), (1410, 'noite')):
                e(f'(() => {{ __mvp.fechaFala(); __mvp.G.min = {hora}; for (let i = 0; i < 3; i++) __mvp.passo(1 / 60); __mvp.desenha(); }})()'); pg.wait_for_timeout(120); e('__mvp.desenha()'); pg.screenshot(path=f'fotos/nitido_{m}_{t}.png')
        ok(maior <= 125, f'memória no pior momento: {maior:.0f} MB'); e('__mvp.TELA.leve = true; __mvp.TELA.dens = 1; __mvp.desenha()')
        ok(e("__mvp.M.coisas.every(c => !c.img || !__mvp.NIT.da(c.img))"), 'com "Personagens nítidos" desligado, nenhuma grande é usada')
        ok(not erros, f'zero erros {erros[:3]}'); b.close(); print('falhas:', falhas); sys.exit(1 if falhas else 0)
    ok(e('__mvp.NIT.prontas()') == [] or not e("tem('predio_engolido')"), 'no começo, só o que está perto')
    C = e('__mvp.LUGAR.cidade'); vai(C['x'], C['y'] + 200)
    antes = pg.evaluate("""() => { const cv = document.getElementById('tela'); return cv.toDataURL(); }""")
    ok(espera("tem('muro_branco') || tem('poco') || tem('palmeira')"), f"as grandes chegam perto do Ponto Final: {e('__mvp.NIT.prontas()')}")
    ok(not e("tem('predio_engolido') || tem('casa_rocha')"), 'os prédios da Cidade engolida não vieram junto')
    # a falsa é a pequena ampliada: tudo tem de cair exatamente no mesmo lugar
    dif = e("""() => { const m = __mvp, r = []; for (const c of m.M.coisas) { if (!c.img) continue; const N = m.NIT.da(c.img); if (N) r.push(Math.abs(N.ox - c.ox) + Math.abs(N.oy - c.oy) + Math.abs(N.w - c.img.width) + Math.abs(N.h - c.img.height)); } return [r.length, Math.max(...r)]; }""")
    ok(dif[0] > 3 and dif[1] < 0.01, f'mesmo tamanho e mesmo pé das pequenas: {dif}')
    ok(e("__mvp.NIT.prontas().every(k => !k.startsWith('casa_barro'))"), 'as sete no tamanho certo não são carregadas de novo')
    print('     memória das nítidas no Ponto Final:', round(e('__mvp.NIT.mega()'), 1), 'MB')
    # região e cor trocada
    vai(*e('[L.engolida.x, L.engolida.y]')); ok(espera("__mvp.NIT.prontas().some(k => k.startsWith('predio_engolido'))"), f"na Cidade engolida: {e('__mvp.NIT.prontas()')}")
    igual = e("""() => { const m = __mvp, c = m.M.coisas.find(c => c.nome === 'predio_engolido'), N = m.NIT.da(c.img), le = (im, k) => { const v = document.createElement('canvas'); v.width = c.img.width; v.height = c.img.height; const g = v.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(im, 0, 0, v.width, v.height); return g.getImageData(0, 0, v.width, v.height).data; };
      const a = le(c.img), b = le(N.img); let n = 0; for (let i = 0; i < a.length; i += 4) if (a[i + 3] > 200 && Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 6) n++; return [n, a.length / 4]; }""")
    ok(igual[0] < igual[1] * 0.002, f'a areia do pé pega a cor da região, igual à pequena (pontos diferentes: {igual})')
    vai(*e('[L.arca.x + 700, L.arca.y - 420]'))
    azul = e("""() => ['casa_azul', 'casa_branca'].map(n => { const m = __mvp, le = im => { const v = document.createElement('canvas'); v.width = im.width; v.height = im.height; const g = v.getContext('2d'); g.drawImage(im, 0, 0); return g.getImageData(0, 0, im.width, im.height).data; };
      const c = m.M.terras.todas.find(c => c.nome === n), o = m.M.coisas.find(c => c.nome === (n === 'casa_azul' ? 'casa_cupula' : 'casa_sobrado')), a = le(c.img), b = le(o.img); let barro = 0, agora = 0, mudou = 0, t = 0;
      const quente = (d, i) => d[i] > 110 && d[i] > d[i + 1] && d[i + 1] > d[i + 2] && (d[i] - d[i + 2]) / d[i] > 0.24;
      for (let i = 0; i < a.length; i += 4) if (b[i + 3]) { t++; if (quente(b, i)) barro++; if (quente(a, i)) agora++; if (a[i] !== b[i]) mudou++; } return [barro / t, agora / t, mudou / t]; })""")
    ok(all(d < a * 0.25 and a > 0.1 for a, d, _ in azul), f'as casas da Arca saem das novas de barro, caiadas e azuis (barro antes, barro depois, mudou): {[[round(v, 2) for v in l] for l in azul]}')
    ok(espera("tem('muro_branco')"), 'o muro da Arca chega')
    # longe: solta
    e("(() => { const n = performance.now.bind(performance); window.pula = 0; performance.now = () => n() + window.pula; })()")
    vai(*e('[__mvp.LUGAR.poco.x, __mvp.LUGAR.poco.y]')); e('window.pula += 30000'); e('__mvp.desenha()'); pg.wait_for_timeout(700); e('window.pula += 30000'); espera("!tem('muro_branco')", 3)
    ok(not e("tem('muro_branco') || tem('predio_engolido')"), f"longe, vão embora da memória: {e('__mvp.NIT.prontas()')}")
    # correr o mapa todo: a memória não cresce
    maior = 0
    for k in e('Object.keys(L)'):
        vai(*e(f'[L.{k}.x, L.{k}.y - 300]')); pg.wait_for_timeout(500); e('window.pula += 5000'); e('__mvp.desenha()'); pg.wait_for_timeout(300); maior = max(maior, e('__mvp.NIT.mega()'))
    ok(maior <= 125, f'atravessando o mapa, a memória das nítidas não passa do limite: {maior:.0f} MB no pior momento')
    # modo leve e zoom afastado: peça com 2 pontos por ponto não é usada
    vai(*e('[L.engolida.x, L.engolida.y]')); espera("tem('predio_engolido')"); e('__mvp.TELA.dens = 1')
    ok(e("(() => { const c = __mvp.M.coisas.find(c => c.nome === 'predio_engolido'); return __mvp.NIT.da(c.img) === null; })()"), 'tela leve usa a pequena'); e('__mvp.TELA.dens = 2')
    # quanto custa desenhar
    vai(C['x'], C['y'] + 200); espera("tem('muro_branco') || tem('poco') || tem('palmeira')"); ms = e("(() => { const t = performance.now(); for (let i = 0; i < 30; i++) __mvp.desenha(); return (performance.now() - t) / 30; })()"); print(f'     desenhar um quadro no Ponto Final (sem placa de vídeo): {ms:.1f} ms')
    ok(not erros, f'zero erros {erros[:3]}'); b.close()
print('falhas:', falhas); sys.exit(1 if falhas else 0)
