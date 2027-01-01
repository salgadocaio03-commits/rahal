"""Abrir o jogo e continuar um save, com a internet de verdade (não a do computador): ninguém aparece invisível nem com o desenho antigo, e o
mundo espera parado até a cena estar pronta. Também: quem está do outro lado de uma porta já chega desenhado.
    python3 teste_abrir.py [8000] [abrir portas] [save=arquivo.json]"""
import json, sys, time
from playwright.sync_api import sync_playwright
A = sys.argv[1:]; PORTA = next((a for a in A if a.isdigit()), '8000'); SAVE = next((a[5:] for a in A if a.startswith('save=')), None); falhas = 0
PARTES = [a for a in A if a in ('abrir', 'portas')] or ['abrir', 'portas']
def ok(c, t):
    global falhas; print(('OK    ' if c else 'FALHA ') + t, flush=True); falhas += not c
OLHO = """() => { const m = __mvp; window.LOG = []; window.T0 = performance.now(); const f = () => { const e = new Map(m.ARTE.estado()), ab = document.getElementById('escuro').classList.contains('on');
  if (m.G.modo === 'jogo') { const P = m.eu.folha, falta = [m.eu, ...m.NOSSOS].filter(p => (p === m.eu || !p.preso && !p.oculto && !!p.sub === !!m.eu.sub && Math.hypot(p.x - m.eu.x, p.y - m.eu.y) < 300) && !m.desenhoDe(p, 'parado', 0)).map(p => p === m.eu ? 'você' : p.nome)
    .concat([...m.gente].filter(p => p.arte && !p.oculto && !!p.sub === !!m.eu.sub && Math.abs(p.x - m.eu.x) < innerWidth / m.TELA.esc / 2 && Math.abs(p.y - m.eu.y) < innerHeight / m.TELA.esc / 2 && !e.get(p.arte)).map(p => p.nome || p.arte)); LOG.push([Math.round(performance.now() - T0), ab, m.G.t, falta.join()]); }
  if (performance.now() - T0 < 30000) requestAnimationFrame(f); }; f(); }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); erros = []
    def nova(rede):
        cx = b.new_context(viewport={'width': 1280, 'height': 720}); pg = cx.new_page(); pg.on('pageerror', lambda x: erros.append(str(x)[:300])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
        c = cx.new_cdp_session(pg); c.send('Network.enable')
        def poe(lat, mb): c.send('Network.emulateNetworkConditions', {'offline': False, 'latency': lat, 'downloadThroughput': mb * 1e6 / 8, 'uploadThroughput': 5e6 / 8})
        pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=90000); poe(*rede); return cx, pg
    if 'abrir' in PARTES:
        for lat, mb, nome, le in ((120, 20, 'internet de 20 mega, primeira visita, clicando na hora', 300), (60, 100, 'internet de 100 mega, lendo o título por 3 segundos', 3000)):
            cx, pg = nova((0, 4000)); e = pg.evaluate
            e("""d => { const m = __mvp; if (d) m.aplicaSave(d); else { const l = m.LUGAR.cidade; m.eu.x = l.x; m.eu.y = l.y + 100; for (const j of m.NOSSOS) Object.assign(j, { preso: false, modo: 'segue', x: m.eu.x - 90, y: m.eu.y }); } const s = m.dadosSave(); m.SAVE.grava(1, s); }""", json.load(open(SAVE)) if SAVE else None)
            est = cx.storage_state(); cx.close()
            cx = b.new_context(viewport={'width': 1280, 'height': 720}, storage_state=est); pg = cx.new_page(); pg.on('pageerror', lambda x: erros.append(str(x)[:300])); e = pg.evaluate
            c = cx.new_cdp_session(pg); c.send('Network.enable'); c.send('Network.emulateNetworkConditions', {'offline': False, 'latency': lat, 'downloadThroughput': mb * 1e6 / 8, 'uploadThroughput': 5e6 / 8})
            t0 = time.time()
            pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function("window.__mvp && __mvp.G.menu && __mvp.G.menu.opcoes", timeout=90000)
            titulo = time.time() - t0
            pg.wait_for_timeout(le); e(OLHO); t = e("__mvp.G.menu.opcoes[0].txt"); pg.keyboard.press('Enter'); pg.wait_for_function("LOG.length && !document.getElementById('escuro').classList.contains('on')", timeout=40000); pg.wait_for_timeout(2500)
            L = e('LOG'); visto = [l for l in L if not l[1]]; ruim = [l for l in visto if l[3]]; abriu = visto[0][0] if visto else -1; esc = [l for l in L if l[1]]
            ok(t == 'Continuar' and visto and not ruim, f'{nome}: título em {titulo:.1f} s; o save abriu em {abriu / 1000:.1f} s com todo mundo desenhado (quadros com alguém faltando: {len(ruim)}) {ruim[:2]}')
            ok(not esc or esc[-1][2] - esc[0][2] < 0.05, f'{nome}: o mundo esperou parado'); ok(e("document.getElementById('escuro').textContent") == '', 'e o "Carregando" sai da tela'); cx.close()
    if 'portas' in PARTES:
        cx, pg = nova((60, 50)); e = pg.evaluate
        for _ in range(20):
            if e('__mvp.G.modo') == 'jogo': break
            pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(300)
        r = e("""async () => { const m = __mvp, out = []; const dorme = t => new Promise(r => setTimeout(r, t)); for (const id of ['armas', 'utilidades', 'roupas', 'bar', 'fendas', 'galeria']) { const c = m.CASAS.find(c => c.id === id); m.eu.furtivo = 99; m.eu.x = c.porta.x; m.eu.y = c.porta.y + 60; m.fechaFala(); await dorme(2600); const e = new Map(m.ARTE.estado()); m.eu.x = c.porta.x; m.eu.y = c.porta.y + 60; m.entraCasa(id); await dorme(60);
          const l = [...m.gente].filter(p => p.arte && !p.oculto && p.sub && Math.hypot(p.x - m.eu.x, p.y - m.eu.y) < 700); out.push([id, l.length, l.filter(p => !e.get(p.arte)).map(p => p.nome)]); m.saiCasa(id); await dorme(200); } return out; }""")
        ok(all(x[1] and not x[2] for x in r), f'quem está dentro das lojas já chega desenhado quando a porta abre {r}'); cx.close()
    ok(not erros, f'sem erros {erros[:3]}'); b.close()
sys.exit(1 if falhas else 0)
