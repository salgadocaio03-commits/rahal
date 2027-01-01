"""A mira e o arco. Uso: python3 teste_mira.py PORTA   (26/12/2026)
Trava em gente e em bicho até onde o arco alcança; a flecha vai para quem está debaixo do mouse, e acerta quem anda."""
import sys
from playwright.sync_api import sync_playwright
P = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
def ok(c, t):
    global falhas; falhas += not c; print(('OK   ' if c else 'FALHA ') + t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = b.new_page(viewport={'width': 1920, 'height': 1080}); er = []
    g.on('pageerror', lambda x: er.append(str(x)[:200])); g.on('console', lambda m: m.type == 'error' and er.append(m.text[:200]))
    g.add_init_script("window.__pad={axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))}; window.semPad=true; navigator.getGamepads=()=>semPad?[]:[{id:'xbox falso',connected:true,mapping:'standard',axes:__pad.axes,buttons:__pad.buttons}]")
    g.goto(f'http://localhost:{P}/experimentos/mvp-deserto/#dev'); g.wait_for_function('window.__mvp'); e = g.evaluate; esp = g.wait_for_timeout
    for _ in range(40):
        if e('__mvp.G.modo') == 'jogo': break
        g.keyboard.press('KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); esp(300)
    e("""() => { const m = window.m = __mvp, eu = window.eu = m.eu; m.G.evento = null; m.G.tormenta = null; m.G.min = 660; Object.assign(eu, { x: 30000, y: 24500, sub: false, caido: false, estado: 'livre', acao: null }); m.cam.x = eu.x - 960; m.cam.y = eu.y - 540;
      eu.corpo.eq.arma1 = m.novoItem('arco'); m.guarda(eu.corpo.grade, 'flecha', 20); eu.corpo.eq.arma2 = null;
      window.poe = (o, dx, dy) => { for (const q of [...m.bandidos, ...m.FERAS]) if (Math.hypot(q.x - eu.x, q.y - eu.y) < 2500 && q !== o) q.x += 9000; Object.assign(o, { x: eu.x + dx, y: eu.y + dy, vx: 0, vy: 0, caido: false, oculto: false, vida: 1, sangra: 0, ia: 'ronda', apagado: G.t + 1e4, estado: 'livre', acao: null, bloqueando: false }); o.casa = { x: o.x, y: o.y }; eu.trava = null; eu.estado = 'livre'; eu.acao = null; eu.vida = 1; eu.fol = 1; eu.need.sede = eu.need.fome = .1; window.O = o; }; window.G = m.G; for (let i = 0; i < 6; i++) m.mudaZoom(-1); }""")
    b0, f0 = "m.bandidos.find(b => !b.grupo && !b.chefe && !b.oculto && !b.cacado)", "m.FERAS.find(f => f.inimigo && f.fera === 'hiena')"
    tela = "[(O.x - m.cam.x) / 1 * m.TELA.esc, (O.y - (O.fera ? 45 : 80) - m.cam.y) / 1 * m.TELA.esc]"
    for nome, o, dx, dy in (('bandido perto', b0, 300, 0), ('bandido longe', b0, 660, 0), ('bandido em cima', b0, 0, -330), ('hiena perto', f0, 260, 40), ('hiena longe', f0, 640, 0)):
        e(f"poe({o}, {dx}, {dy})"); esp(1200); g.mouse.move(20, 20); g.keyboard.press('KeyQ'); esp(250); ok(e("eu.trava === O"), 'trava: ' + nome)
        v = e("O.vida"); g.keyboard.down('KeyJ'); esp(1000); g.keyboard.up('KeyJ'); esp(1500); ok(v - e("O.vida") > .05 or e('O.caido'), f'a flecha acerta: {nome} ({v} -> {e("O.vida"):.2f})')
    e("(() => { eu.trava = null; O.x += 9000; })()"); esp(200); g.keyboard.press('KeyQ'); esp(200); ok(e("!eu.trava"), 'sem ninguém, não trava em nada')
    for nome, o, dx, dy in (('bandido', b0, 420, 60), ('bandido em cima', b0, 60, -300), ('hiena', f0, 480, -60)):   # clique no corpo, sem travar
        e(f"poe({o}, {dx}, {dy})"); esp(1300); x, y = e(tela); v = e("O.vida"); g.mouse.move(x, y); g.mouse.down(); esp(1000); g.mouse.up(); esp(1300)
        ok(v - e("O.vida") > .05 or e('O.caido'), f'mouse no corpo, sem travar: {nome}'); ok(e("!eu.alvoMouse"), 'clicar longe com o arco não faz andar até ele')
    # quem anda de lado, a meia força
    a = 0
    for i in range(6):
        e(f"poe({b0}, 480, {-150 if i % 2 else 150})"); esp(700); g.keyboard.press('KeyQ'); esp(150)
        e(f"() => {{ window.anda1 = true; let t0 = performance.now(); const f = t => {{ if (!anda1) return; const dt = Math.min(.05, (t - t0) / 1000); t0 = t; O.vy = {1 if i % 2 else -1} * 85; O.y += O.vy * dt; requestAnimationFrame(f); }}; requestAnimationFrame(f); }}"); v = e("O.vida"); g.keyboard.down('KeyJ'); esp(420); g.keyboard.up('KeyJ'); esp(1300); a += v - e("O.vida") > .05; e("window.anda1 = false")
    ok(a >= 5, f'acerta quem anda de lado com meia puxada ({a} de 6)')
    # controle: R3 trava, X puxa e solta; sem travar, quase na linha também acerta
    e("semPad = false"); esp(100)
    def bot(i, t): e(f"__pad.buttons[{i}].pressed=true"); esp(t); e(f"__pad.buttons[{i}].pressed=false"); esp(150)
    atq = e("(() => 0)()")
    e(f"poe({f0}, 420, 0)"); esp(900); bot(11, 120); ok(e("eu.trava === O"), 'controle: R3 trava na hiena'); bot(11, 120)
    e(f"poe({b0}, 420, 30)"); esp(900); e("eu.ang = Math.PI / 2"); v = e("O.vida"); bot(2, 1000); esp(1300)
    if v - e("O.vida") < .05: e("eu.ang = Math.PI / 2"); bot(0, 1000); esp(1300)
    ok(v - e("O.vida") > .05, 'controle: sem travar, quase na linha acerta')
    ok(not er, f'sem erros {er[:3]}'); print('FALHAS:', falhas); b.close()
