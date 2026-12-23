"""As construções nítidas (nitido.js): chegam quando estão perto, ficam no mesmo lugar das pequenas, são soltas longe, pegam a cor da
região e o vento, respeitam o limite de memória e a opção leve. Usa peças de mentira (as pequenas ampliadas e pintadas de rosa), servidas só no teste.
Uso: python3 teste_nitido.py [porta] [de_verdade]   (de_verdade = usa o que estiver em arte/nitido/, para fotos)"""
import io, json, sys
from PIL import Image
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; VERDADE = 'de_verdade' in sys.argv; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
cen = json.load(open('arte/cenario.json'))['pecas']; DOBRA = ['casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'galpao', 'muro_barro', 'portal']
NOMES = ['casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'palmeira', 'predio_engolido', 'coluna_hera', 'arvore', 'varal', 'bandeira_bando', 'casa_rocha', 'paredao']
def falsa(n):
    im = Image.open(f'arte/{n}.png').convert('RGBA'); im = im.resize((im.width * 2, im.height * 2), 0); b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()
FALSAS = {} if VERDADE else {n: falsa(n) for n in NOMES}
INFO = {'pecas': {n: {'tam': [v * 2 for v in cen[n]['tam']], 'pe': [v * 2 for v in cen[n]['pe']], 'raio': 0} for n in NOMES}}
def serve(r):
    u = r.request.url.split('?')[0].split('/')[-1]
    if u == 'nitido.js': r.fulfill(body=open('nitido.js').read().replace('NITIDAS = []', 'NITIDAS = ' + json.dumps(sorted(json.load(open('arte/nitido/cenario.json'))['pecas']) if VERDADE else NOMES)), content_type='text/javascript')
    elif u == 'cenario.json' and not VERDADE: r.fulfill(json=INFO)
    elif not VERDADE and u[:-4] in FALSAS: r.fulfill(body=FALSAS[u[:-4]], content_type='image/png')
    else: r.continue_()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.route('**/nitido.js*', serve); pg.route('**/arte/nitido/**', serve)
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; m.pausaTeste = true; window.L = (await import('./terras.js?' + V)).LUGARES_NOVOS;
      window.vai = (x, y) => { m.fechaFala(); m.fechaMenu(); m.G.evento = null; m.G.min = 660; Object.assign(m.eu, { x, y, vida: 1, sub: false, caido: false }); m.cam.x = x - m.cam.w / 2 || x - 320; m.cam.y = y - 180; for (let i = 0; i < 6; i++) m.passo(1 / 30); m.desenha(); };
      window.tem = n => m.NIT.prontas().some(k => k.split('#')[0] === n); }""")
    def vai(x, y): e('([x, y]) => vai(x, y)', [x, y])
    def espera(f, s=12):
        for _ in range(int(s * 5)):
            e('__mvp.desenha()')
            if e(f): return True
            pg.wait_for_timeout(200)
        return False
    if VERDADE:
        for n, x, y in [('ponto_final', 'LUGAR.cidade.x', 'LUGAR.cidade.y + 200'), ('rua', 'LUGAR.cidade.x - 700', 'LUGAR.cidade.y'), ('arca', 'L.arca.x + 700', 'L.arca.y - 420')]:
            x, y = e(f'(() => {{ const LUGAR = __mvp.LUGAR; return [{x}, {y}]; }})()'); vai(x, y); pg.wait_for_timeout(1500); vai(x, y); pg.wait_for_timeout(2500); e('__mvp.desenha()'); pg.screenshot(path=f'fotos/nitido_{n}.png'); print(n, e('__mvp.NIT.prontas()'), round(e('__mvp.NIT.mega()'), 1), 'MB')
        print('erros:', erros); sys.exit(bool(erros))
    ok(e('__mvp.NIT.prontas()') == [] or not e("tem('predio_engolido')"), 'no começo, só o que está perto')
    C = e('__mvp.LUGAR.cidade'); vai(C['x'], C['y'] + 200)
    antes = pg.evaluate("""() => { const cv = document.getElementById('tela'); return cv.toDataURL(); }""")
    ok(espera("tem('casa_barro') && tem('casa_chapa')"), f"as casas chegam no Ponto Final: {e('__mvp.NIT.prontas()')}")
    ok(not e("tem('predio_engolido') || tem('casa_rocha')"), 'os prédios da Cidade engolida não vieram junto')
    # a falsa é a pequena ampliada: tudo tem de cair exatamente no mesmo lugar
    dif = e("""() => { const m = __mvp, r = []; for (const c of m.M.coisas) { if (!c.img) continue; const N = m.NIT.da(c.img); if (N) r.push(Math.abs(N.ox - c.ox) + Math.abs(N.oy - c.oy) + Math.abs(N.w - c.img.width) + Math.abs(N.h - c.img.height)); } return [r.length, Math.max(...r)]; }""")
    ok(dif[0] > 5 and dif[1] < 0.01, f'mesmo tamanho e mesmo pé das pequenas: {dif}')
    ok(e("(() => { for (const [k, v] of __mvp.NIT.estado) if (k.startsWith('casa_') && v.img && v.d !== 1) return false; return true; })()"), 'as casas que eram ampliadas ficam com 1 ponto por ponto do mundo')
    print('     memória das nítidas no Ponto Final:', round(e('__mvp.NIT.mega()'), 1), 'MB')
    # região e cor trocada
    vai(*e('[L.engolida.x, L.engolida.y]')); ok(espera("__mvp.NIT.prontas().some(k => k.startsWith('predio_engolido'))"), f"na Cidade engolida: {e('__mvp.NIT.prontas()')}")
    igual = e("""() => { const m = __mvp, c = m.M.coisas.find(c => c.nome === 'predio_engolido'), N = m.NIT.da(c.img), le = (im, k) => { const v = document.createElement('canvas'); v.width = c.img.width; v.height = c.img.height; const g = v.getContext('2d'); g.imageSmoothingEnabled = false; g.drawImage(im, 0, 0, v.width, v.height); return g.getImageData(0, 0, v.width, v.height).data; };
      const a = le(c.img), b = le(N.img); let n = 0; for (let i = 0; i < a.length; i += 4) if (a[i + 3] > 200 && Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 6) n++; return [n, a.length / 4]; }""")
    ok(igual[0] < igual[1] * 0.002, f'a areia do pé pega a cor da região, igual à pequena (pontos diferentes: {igual})')
    vai(*e('[L.arca.x + 700, L.arca.y - 420]')); ok(espera("tem('casa_azul') && tem('casa_branca')"), f"na Arca, as casas azuis e brancas saem das de barro: {e('__mvp.NIT.prontas()')}")
    igual = e("""() => { const m = __mvp; return ['casa_azul', 'casa_branca'].map(n => { const c = m.M.coisas.find(c => c.nome === n), N = m.NIT.da(c.img), le = im => { const v = document.createElement('canvas'); v.width = c.img.width; v.height = c.img.height; const g = v.getContext('2d'); g.drawImage(im, 0, 0, v.width, v.height); return g.getImageData(0, 0, v.width, v.height).data; };
      const a = le(c.img), b = le(N.img); let n2 = 0; for (let i = 0; i < a.length; i += 4) if (a[i + 3] > 200 && Math.abs(a[i] - b[i]) + Math.abs(a[i + 2] - b[i + 2]) > 6) n2++; return n2; }); }""")
    ok(max(igual) < 400, f'com a mesma cor das pequenas: {igual}')
    # longe: solta
    e("(() => { const n = performance.now.bind(performance); window.pula = 0; performance.now = () => n() + window.pula; })()")
    vai(*e('[__mvp.LUGAR.poco.x, __mvp.LUGAR.poco.y]')); e('window.pula += 30000'); e('__mvp.desenha()'); pg.wait_for_timeout(700); e('window.pula += 30000'); espera("!tem('casa_azul')", 3)
    ok(not e("tem('casa_azul') || tem('casa_branca') || tem('predio_engolido')"), f"longe, vão embora da memória: {e('__mvp.NIT.prontas()')}")
    # correr o mapa todo: a memória não cresce
    maior = 0
    for k in e('Object.keys(L)'):
        vai(*e(f'[L.{k}.x, L.{k}.y - 300]')); pg.wait_for_timeout(500); e('window.pula += 5000'); e('__mvp.desenha()'); pg.wait_for_timeout(300); maior = max(maior, e('__mvp.NIT.mega()'))
    ok(maior <= 125, f'atravessando o mapa, a memória das nítidas não passa do limite: {maior:.0f} MB no pior momento')
    # modo leve e zoom afastado: peça com 2 pontos por ponto não é usada
    vai(*e('[L.engolida.x, L.engolida.y]')); espera("tem('predio_engolido')"); e('__mvp.TELA.dens = 1')
    ok(e("(() => { const c = __mvp.M.coisas.find(c => c.nome === 'predio_engolido'); return __mvp.NIT.da(c.img) === null; })()"), 'tela leve usa a pequena'); e('__mvp.TELA.dens = 2')
    # quanto custa desenhar
    vai(C['x'], C['y'] + 200); espera("tem('casa_barro') && tem('casa_chapa')"); ms = e("(() => { const t = performance.now(); for (let i = 0; i < 30; i++) __mvp.desenha(); return (performance.now() - t) / 30; })()"); print(f'     desenhar um quadro no Ponto Final (sem placa de vídeo): {ms:.1f} ms')
    ok(not erros, f'zero erros {erros[:3]}'); b.close()
print('falhas:', falhas); sys.exit(1 if falhas else 0)
