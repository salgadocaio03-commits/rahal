# O guia Como construir (guia.js e base.js). Uso: teste_guia.py PORTA [dados|menu|controle|construir|desenho]
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTES = sys.argv[2:] or ['dados', 'menu', 'controle', 'construir', 'desenho']
bom = ruim = 0
def ok(c, t, d=''):
    global bom, ruim
    if c: bom += 1; print('OK   ', t)
    else: ruim += 1; print('FALHA ', t, d)
with sync_playwright() as p:
    b = p.chromium.launch(); erros = []; g = b.new_page(viewport={'width': 1920, 'height': 1080})
    g.on('pageerror', lambda e: erros.append(str(e))); g.on('console', lambda c: erros.append(c.text) if c.type == 'error' and '404' not in c.text else None)
    g.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); g.wait_for_function('window.__mvp && __mvp.FOG', timeout=60000); e = g.evaluate
    g.wait_for_timeout(2500)
    e("""async () => { const m = window.m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.G = m.G; window.eu = m.eu; window.GUI = await import('./guia.js?' + V); window.ITE = await import('./itens.js?' + V); window.PROD = await import('./producao.js?' + V); window.PRA = await import('./comercio.js?' + V);
      if (m.fechaMenu) m.fechaMenu(); G.modo = 'jogo'; G.evento = null; G.fala = null; window.T = m.BAS.tela; window.tem = id => m.conta(eu.corpo.grade, id); window.da = (id, n = 1) => m.guarda(eu.corpo.grade, id, n);
      window.limpa = () => { eu.corpo.grade.l.length = 0; eu.vida = 1; eu.caido = false; eu.sub = false; eu.need = { fome: .1, sede: .1, sono: .1 }; G.evento = null; for (const q of m.bandidos) q.oculto = true; }; limpa(); eu.x = 12600; eu.y = 13800; }""")
    txt = "document.querySelector('#base .det').innerText"
    def abre_pausa():
        g.keyboard.press('Escape'); g.wait_for_timeout(250); n = e("G.menu && G.menu.titulo"); e("() => { const i = G.menu.opcoes.findIndex(o => o.txt === 'Como construir'); document.querySelectorAll('#menuOpcoes button')[i].click(); }"); g.wait_for_timeout(500); return n
    if 'dados' in PARTES:
        r = e("""() => { const ids = new Set(); for (const P of Object.values(m.BAS.PECAS)) for (const k in P.custo) ids.add(k); for (const r of m.FOG.RECEITAS) for (const k in r.pede) ids.add(k); for (const l of Object.values(PROD.RECEITAS_B)) for (const r of l) for (const k in r.de) ids.add(k);
          const t = m.MEMB ? 0 : 0; return [...ids].filter(k => !['algodao', 'semAlgodao', 'tamaras', 'legume'].includes(k) && GUI.onde(k).length < 12).concat(Object.keys(GUI.ACHA).filter(k => GUI.onde(k).length < 12 && !['bracoCasco', 'pernaCasco'].includes(k))); }"""); ok(not r, 'todo material diz onde se acha', r)
        r = e("() => Object.keys(GUI.ACHA).flatMap(id => GUI.quemVende(id).filter(k => !ITE.LOJAS[k].vende.includes(id)).map(k => [id, k]))"); ok(not r, 'quem o guia diz que vende, vende mesmo', r)
        r = e("() => Object.keys(GUI.ACHA).map(id => id + ': ' + GUI.onde(id))"); print('\n'.join('   ' + x for x in r))
    if 'menu' in PARTES:
        n = abre_pausa(); ok(n == 'Pausa' and e("T.on && !!T.guia"), 'o menu de pausa abre o guia', n)
        h = e("G.min"); g.wait_for_timeout(1500); ok(e("G.min") == h, 'o jogo fica parado enquanto se lê')
        t = e(txt); ok('O que precisa' in t and 'Como fazer' in t, 'diz o que precisa e como fazer', t[:80])
        r = e("""() => { const mau = []; let n = 0; const ab = document.querySelectorAll('#base .abas span').length; for (let a = 0; a < ab; a++) { document.querySelectorAll('#base .abas span')[a].click(); const q = document.querySelectorAll('#base .p').length; for (let i = 0; i < q; i++) { const p = document.querySelectorAll('#base .p')[i];
          p.dispatchEvent(new MouseEvent('mousemove', { bubbles: true })); n++; const t = document.querySelector('#base .det').innerText; if (!/O que precisa/i.test(t) || !/Como fazer/i.test(t) || /undefined|NaN|null/.test(t)) mau.push(p.innerText); } } return [n, mau]; }"""); ok(r[0] >= 30 and not r[1], 'todas as peças se explicam', r)
        nomes = e("Object.entries(m.BAS.PECAS).filter(([t]) => t !== 'marco').length + m.FOG.soltos().length"); ok(r[0] == nomes, 'nenhuma peça ficou de fora', [r[0], nomes])
        g.wait_for_timeout(200); g.keyboard.press('Escape'); g.wait_for_timeout(300); ok(e("!T.on && G.menu && G.menu.titulo === 'Pausa'"), 'Esc volta para a pausa'); g.keyboard.press('Escape'); g.wait_for_timeout(250); ok(e("!G.menu"), 'e da pausa para o jogo')
        g.keyboard.press('KeyB'); g.wait_for_timeout(300); r = e("G.menu && G.menu.opcoes.map(o => o.txt)"); ok(r and 'Como construir cada coisa' in r, 'B também leva ao guia', r)
        e("() => { const i = G.menu.opcoes.findIndex(o => o.txt.startsWith('Como construir')); document.querySelectorAll('#menuOpcoes button')[i].click(); }"); g.wait_for_timeout(300); h = e("G.min"); g.wait_for_timeout(900); ok(e("T.on") and e("G.min") > h, 'aberto pelo B, o mundo continua'); e("() => { m.BAS.fecha(); }")
    if 'controle' in PARTES:
        e("() => { window.pad = { axes: [0,0,0,0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })), connected: true, mapping: 'standard', id: 'x', index: 0, timestamp: 1 }; navigator.getGamepads = () => [pad]; window.bt = (i, v) => { pad.buttons[i] = { pressed: v, value: v ? 1 : 0 }; }; }")
        def toca(i): e(f"bt({i}, true)"); g.wait_for_timeout(120); e(f"bt({i}, false)"); g.wait_for_timeout(160)
        toca(9); ok(e("G.menu && G.menu.titulo") == 'Pausa', 'Start abre a pausa'); toca(13); toca(13); toca(13); toca(0); g.wait_for_timeout(250); ok(e("T.on && !!T.guia"), 'o guia abre no controle')
        a = e("T.aba"); toca(5); ok(e("T.aba") == a + 1, 'RB troca de aba'); s = e("T.sel"); toca(15); ok(e("T.sel") == s + 1, 'a seta anda nas peças'); ok('Select' in e(txt), 'o texto fala dos botões do controle')
        e("() => { T.aba = 3; T.sel = 0; }"); toca(5); toca(4); toca(15); d = "document.querySelector('#base .det')"; alto = e(f"{d}.scrollHeight - {d}.clientHeight"); e("() => { pad.axes[3] = 1; }"); g.wait_for_timeout(500); e("() => { pad.axes[3] = 0; }"); ok(alto <= 2 or e(f"{d}.scrollTop") > 0, 'o analógico direito desce o texto', alto)
        toca(1); ok(e("!T.on && G.menu && G.menu.titulo === 'Pausa'"), 'B volta para a pausa'); toca(1); e("() => { navigator.getGamepads = () => []; m.fechaMenu(); }")
    if 'construir' in PARTES:
        e("() => { limpa(); da('martelo'); da('lenha', 2); da('trapos'); m.BAS.comoConstruir(true); T.sel = T.l.findIndex(o => o.r && o.r.nome === 'Estaca da base'); }"); g.wait_for_timeout(300); g.keyboard.press('Enter'); g.wait_for_timeout(300); ok(e("!T.on && !!(G.monta && G.monta.estaca)"), 'com o material, o guia já começa a estaca', e("[T.on, T.sel, !!G.monta]"))
        e("() => { m.BAS.larga(); eu.corpo.grade.l.length = 0; window.sobra = da('lona', 2) + da('lenha', 4); m.BAS.comoConstruir(true); T.aba = 1; }"); g.wait_for_timeout(250); g.keyboard.press('ArrowRight'); g.wait_for_timeout(100); e("() => document.querySelectorAll('#base .p')[0].click()"); g.wait_for_timeout(200); ok(e("T.on && !G.monta"), 'sem terreno, avisa e não constrói'); e("m.BAS.fecha()")
        e("""() => { m.BAS.dados().b = null; const b = { x: eu.x, y: eu.y, dia: G.dia, pecas: [{ t: 'marco', g: 0, x: eu.x, y: eu.y, obra: 0 }] }; G.base.b = b; Object.assign(G.base, { dia: G.dia, perigo: { ult: G.dia }, imposto: null, recados: [] }); m.BAS.monta(); m.BAS.comoConstruir(true); }"""); g.wait_for_timeout(300); e("() => document.querySelectorAll('#base .abas span')[1].click()"); g.wait_for_timeout(200)
        ok('Serve o que estiver' in e(txt), 'com terreno, o passo a passo muda', e(txt)[:60]); e("() => document.querySelectorAll('#base .p')[0].click()"); g.wait_for_timeout(300); ok(e("!T.on && G.monta && G.monta.t === 'tenda'"), 'no terreno, o guia pega a peça na hora', e("[T.on, T.aba, G.monta && G.monta.t, m.BAS.pode(), m.BAS.noTerreno(), T.l[0].falta, T.espera, !!G.evento, eu.caido]"))
        e("() => { m.BAS.larga(); G.menu = null; eu.corpo.grade.l.length = 0; m.BAS.abre(0); }"); g.wait_for_timeout(300); t = e(txt); ok('À venda' in t and 'arbusto' in t, 'a tela de obras diz onde achar o que falta', t[-200:]); g.screenshot(path='fotos/guia_obras.png'); e("m.BAS.fecha()")
    if 'desenho' in PARTES:
        e("() => { limpa(); da('martelo'); da('lona', 2); da('sucata', 4); m.BAS.comoConstruir(true); }"); g.wait_for_timeout(2500)
        for a, i, n in [(0, 2, 'estaca'), (2, 0, 'casa'), (3, 0, 'bancada'), (3, 2, 'poco'), (3, 3, 'oficina')]:
            e("([a, i]) => { document.querySelectorAll('#base .abas span')[a].click(); const p = document.querySelectorAll('#base .p'); p[Math.min(i, p.length - 1)].dispatchEvent(new MouseEvent('mousemove', { bubbles: true })); }", [a, i]); g.wait_for_timeout(300); g.screenshot(path=f'fotos/guia_{n}.png')
        for w, h in [(1280, 720), (1366, 768), (1920, 1080)]:
            g.set_viewport_size({'width': w, 'height': h}); g.wait_for_timeout(250); r = e("() => { const c = document.querySelector('#base .cx').getBoundingClientRect(); return [c.top >= 0, c.left >= 0, c.bottom <= innerHeight, c.right <= innerWidth, document.querySelector('#base .pe').getBoundingClientRect().bottom <= c.bottom]; }"); ok(all(r), f'cabe em {w}x{h}', r)
    ok(not erros, 'zero erros no console', erros[:4]); b.close()
print(bom, 'ok,', ruim, 'falhas'); sys.exit(1 if ruim else 0)
