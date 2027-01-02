"""Jogar sem internet (30/12/2026): baixar tudo, desligar o servidor, abrir, jogar em toda região, salvar; cair no meio e continuar; versão nova.
Uso: python3 teste_offline.py [semnet cai versao]   (sobe o próprio servidor, numa cópia ligada por atalhos)"""
import os, re, subprocess, sys, tempfile, time, json, shutil, hashlib
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + '/..'); PARTES = sys.argv[1:] or ['semnet', 'cai', 'versao', 'mudou']; falhas = 0
def ok(c, t):
    global falhas; falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
class Servidor:
    def __init__(s, porta, raiz): s.p, s.r = porta, raiz; s.x = None; s.liga()
    def liga(s): s.x = subprocess.Popen([sys.executable, '-c', f'import http.server as h,functools as f;h.ThreadingHTTPServer.request_queue_size=64;H=h.SimpleHTTPRequestHandler;H.log_message=lambda *a:None;h.ThreadingHTTPServer(("",{s.p}),f.partial(H,directory={s.r!r})).serve_forever()']); time.sleep(.7)
    def desliga(s): s.x.kill(); s.x.wait()
def abre(cx, porta, er):
    pg = cx.new_page(); pg.on('pageerror', lambda x: er.append(str(x)[:200])); pg.on('console', lambda m: m.type == 'error' and er.append(m.text[:140] + ' ' + (m.location or {}).get('url', '')[-60:]))
    pg.goto(f'http://localhost:{porta}/'); pg.wait_for_function('window.__mvp && __mvp.G.modo === "inicio"', timeout=60000); return pg
def clica(pg, t): pg.locator('#menuOpcoes button', has_text=t).first.click()
def espera(pg, fase, s=100):
    pg.wait_for_function("t => { const e = document.querySelector('.semnetTexto'); return e && e.textContent.includes(t); }", arg=fase, timeout=s * 1000)
def baixa(pg, botao='Baixar agora'): clica(pg, 'Jogar sem internet'); clica(pg, botao)
with sync_playwright() as p:
    if 'semnet' in PARTES:
        pasta = tempfile.mkdtemp(); S = Servidor(8151, RAIZ); cx = p.chromium.launch_persistent_context(pasta, executable_path='/opt/pw-browsers/chromium', viewport={'width': 1280, 'height': 720}); er = []; pg = abre(cx, 8151, er)
        clica(pg, 'Jogar sem internet'); pg.wait_for_timeout(300); pg.screenshot(path='fotos/semnet_1.png'); t0 = time.time(); clica(pg, 'Baixar agora'); pg.wait_for_timeout(2500); pg.screenshot(path='fotos/semnet_2.png')
        espera(pg, 'Pronto.'); ok(True, f'baixou tudo em {time.time() - t0:.0f} s'); pg.screenshot(path='fotos/semnet_3.png'); ok(not er, f'sem erros {er[:3]}')
        n = pg.evaluate("async () => { const l = await (await caches.open('rahal-lista')).keys(), a = await (await caches.open('rahal-arquivos')).keys(); return [l.length, a.length]; }"); ok(n[0] == 1 and n[1] > 4000, f'guardou {n}')
        cx.close(); S.desliga()   # fecha o navegador e desliga o "site"
        cx = p.chromium.launch_persistent_context(pasta, executable_path='/opt/pw-browsers/chromium', viewport={'width': 1280, 'height': 720}); er = []; t0 = time.time(); pg = abre(cx, 8151, er); ok(True, f'abriu sem internet em {time.time() - t0:.1f} s')
        clica(pg, 'Novo jogo'); pg.wait_for_timeout(300); pg.locator('#crLista [data-raca=escamado]').click(); pg.wait_for_timeout(1500); pg.keyboard.press('KeyC'); pg.wait_for_timeout(600)
        for _ in range(8):
            if pg.evaluate("__mvp.G.modo") == 'jogo': break
            pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
        ok(pg.evaluate("__mvp.G.modo") == 'jogo', 'jogo novo começa')
        r = pg.evaluate("""async () => { const m = __mvp, eu = m.eu, ruins = [], T = performance.now(); const P = [...m.gente.filter(g => g.arte && !g.sub)], vistos = new Set(); let n = 0;
          for (const g of P) { if (vistos.has(g.arte) || performance.now() - T > 45000) continue; vistos.add(g.arte); eu.x = g.x + 90; eu.y = g.y + 40; eu.vida = 1; eu.ifr = 9; eu.caido = false; m.G.evento = null; const oc = g.oculto; g.oculto = false; let k = 0; while (!m.ARTE.pede(g.arte, performance.now() / 1000) && k++ < 80) await new Promise(f => setTimeout(f, 25)); if (k >= 80) ruins.push(g.arte); n++; g.oculto = oc; }
          return [n, ruins, m.ARTE.estado().filter(x => m.ARTE.falhou(x[0])).map(x => x[0])]; }"""); ok(r[0] > 60 and not r[1] and not r[2], f'{r[0]} pessoas e bichos do mapa com desenho, sem internet; faltando {r[1][:5]} {r[2][:5]}')
        pg.wait_for_timeout(500); er2 = [x for x in er]; ok(not er2, f'nenhum arquivo faltou sem internet {er2[:4]}'); pg.screenshot(path='fotos/semnet_4.png')
        r = pg.evaluate("async () => { const f = await caches.open('rahal-lista').then(c => c.keys()).then(k => caches.match(k[0])).then(r => r.json()); const L = Object.keys(f.f); let n = 0, ruim = []; for (const c of L.filter((_, i) => i % 9 === 0)) { const r = await fetch(c + '?v=' + f.v).catch(() => null); if (!r || !r.ok) ruim.push(c); n++; } return [n, ruim]; }"); ok(not r[1], f'amostra de {r[0]} arquivos responde sem internet {r[1][:3]}')
        cx.close(); shutil.rmtree(pasta)
    if 'cai' in PARTES:   # a internet cai no meio; continua de onde parou
        pasta = tempfile.mkdtemp(); S = Servidor(8152, RAIZ); cx = p.chromium.launch_persistent_context(pasta, executable_path='/opt/pw-browsers/chromium', viewport={'width': 1280, 'height': 720}); er = []; pg = abre(cx, 8152, er)
        baixa(pg); pg.wait_for_timeout(2500); S.desliga(); espera(pg, 'internet falhou'); r = pg.evaluate("async () => [await caches.has('rahal-lista') && (await (await caches.open('rahal-lista')).keys()).length, document.querySelector('.semnetConta').textContent]"); ok(not r[0], f'caiu no meio: avisa e não finge que terminou {r}')
        S.liga(); clica(pg, 'Continuar baixando'); pg.wait_for_timeout(300); c = pg.evaluate("document.querySelector('.semnetConta').textContent"); ok(int(c.split()[0]) > 5, f'continua de onde parou: {c}'); espera(pg, 'Pronto.'); ok(True, 'terminou'); cx.close(); S.desliga(); shutil.rmtree(pasta)
    if 'versao' in PARTES:   # sai versão nova: com internet vem a nova na hora; sem internet, a guardada; e baixa só o que mudou
        copia = tempfile.mkdtemp(dir='/dev/shm' if os.path.isdir('/dev/shm') and shutil.disk_usage('/dev/shm').free > 2e9 else None); J = 'jogo'; os.makedirs(f'{copia}/{J}'); os.symlink(RAIZ + '/fonts', copia + '/fonts'); os.symlink(RAIZ + '/desenhos', copia + '/desenhos'); os.symlink(AQUI + '/arte', f'{copia}/{J}/arte')
        for f in os.listdir(AQUI):
            if f.endswith('.js'): shutil.copy(f'{AQUI}/{f}', f'{copia}/{J}/{f}')
        for f in ('index.html', 'offline.json', 'sw.js'): shutil.copy(f'{RAIZ}/{f}', f'{copia}/{f}')
        pasta = tempfile.mkdtemp(); S = Servidor(8153, copia); cx = p.chromium.launch_persistent_context(pasta, executable_path='/opt/pw-browsers/chromium', viewport={'width': 1280, 'height': 720}); er = []; pg = abre(cx, 8153, er); baixa(pg); espera(pg, 'Pronto.')
        v = json.load(open(RAIZ + '/offline.json'))['v']; d = json.load(open(f'{copia}/offline.json')); d['v'] = v + 1
        for f in ['index.html'] + [f'{J}/{x}' for x in os.listdir(f'{copia}/{J}') if x.endswith('.js')]:
            c = f'{copia}/{f}'; t = open(c).read().replace(f'?v={v}', f'?v={v + 1}'); open(c, 'w').write(t)
            if f in d['f']: b = open(c, 'rb').read(); d['f'][f] = [hashlib.sha256(b).hexdigest()[:20], len(b)]
        json.dump(d, open(f'{copia}/offline.json', 'w'), separators=(',', ':')); pg.close(); pg = abre(cx, 8153, er)
        ver = "[...document.scripts].map(s => s.src).join().match(/v=(\\d+)/)[1]"; ok(int(pg.evaluate(ver)) == v + 1, 'com internet, a versão nova entra na hora'); S.desliga(); pg.close(); er.clear(); pg = abre(cx, 8153, er); ok(int(pg.evaluate(ver)) == v and not er, f'sem internet, a guardada abre {er[:2]}')
        S.liga(); pg.close(); pg = abre(cx, 8153, er); clica(pg, 'Jogar sem internet'); t = pg.evaluate("document.querySelector('.semnetTexto') && document.querySelector('.semnetTexto').textContent") or ''; pg.wait_for_timeout(300); t0 = time.time(); clica(pg, 'Baixar a versão nova'); espera(pg, 'Pronto.'); ok(time.time() - t0 < 12, f'baixa só o que mudou ({time.time() - t0:.1f} s)')
        S.desliga(); pg.close(); er.clear(); pg = abre(cx, 8153, er); ok(int(pg.evaluate(ver)) == v + 1 and not er, f'e a nova abre sem internet {er[:2]}'); cx.close(); shutil.rmtree(pasta); shutil.rmtree(copia)
    if 'mudou' in PARTES:   # 02/01/2027: o endereço mudou. O link antigo leva ao novo, e o que estava baixado no antigo é aproveitado
        pasta = tempfile.mkdtemp(); S = Servidor(8154, RAIZ); cx = p.chromium.launch_persistent_context(pasta, executable_path='/opt/pw-browsers/chromium', viewport={'width': 1280, 'height': 720}); er = []; pg = cx.new_page(); pg.goto('http://localhost:8154/experimentos/mvp-deserto/#dev'); pg.wait_for_url('http://localhost:8154/#dev', timeout=15000); ok(True, 'o link antigo abre o novo'); pg.close(); pg = abre(cx, 8154, er)
        n = pg.evaluate("""async () => { const B = new URL('/', location.href).href, V = B + 'experimentos/mvp-deserto/', l = await fetch('/offline.json').then(r => r.json()), a = await caches.open('rahal-arquivos'); let n = 0;
          for (const [c, [m]] of Object.entries(l.f)) if (c.startsWith('jogo/arte/heroi') && n < 400) { await a.put(V + '__arq/' + m, new Response(await (await fetch('/' + c)).arrayBuffer())); n++; } await (await caches.open('rahal-lista')).put(V + '__lista', new Response('{"v":94,"f":{}}')); return n; }""")
        pedidos = []; pg.on('request', lambda r: pedidos.append(r.url)); clica(pg, 'Jogar sem internet'); pg.wait_for_timeout(600); clica(pg, 'Baixar a versão nova'); pg.wait_for_timeout(300); espera(pg, 'Pronto.'); heroi = len({u for u in pedidos if '/arte/heroi/' in u and '/arte/heroi/cara' not in u}); ok(n > 300, f'{n} arquivos do endereço antigo')
        r = pg.evaluate("async () => { const k = (await (await caches.open('rahal-arquivos')).keys()).map(r => r.url), L = await (await caches.open('rahal-lista')).keys(); return [k.length, k.filter(u => u.includes('mvp-deserto')).length, L.map(r => new URL(r.url).pathname)]; }"); ok(r[0] > 4000 and r[1] == 0 and r[2] == ['/__lista'], f'tudo no endereço novo, nada sobrando no antigo {r}'); cx.close(); S.desliga(); shutil.rmtree(pasta)
print('FALHAS:', falhas)
