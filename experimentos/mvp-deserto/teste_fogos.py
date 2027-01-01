# O fogo e o menu Construir (fogos.js). Uso: teste_fogos.py PORTA [onde|cozinha|construir|controle|save|desenho]
import sys, json
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8044'; PARTES = sys.argv[2:] or ['onde', 'cozinha', 'construir', 'controle', 'save', 'desenho']
bom = ruim = 0
def ok(c, t, d=''):
    global bom, ruim
    if c: bom += 1; print('ok   ', t)
    else: ruim += 1; print('FALHA', t, d)
JS = """() => { const m = window.m = __mvp, G = window.G = m.G, eu = window.eu = m.eu; m.pausaTeste = true;
  window.roda = s => { for (let i = 0; i < s * 60; i++) m.passo(1 / 60); };
  window.da = (id, n = 1) => m.guarda(eu.corpo.grade, id, n); window.tem = id => m.conta(eu.corpo.grade, id);
  window.limpa = () => { eu.corpo.grade.l.length = 0; m.fechaFala(); m.fechaMenu(); G.menu = null; G.evento = null; G.tormenta = null; eu.vida = 1; eu.caido = false; eu.sangra = 0; eu.need = { fome: .1, sede: .1, sono: .1 }; eu.estado = 'livre'; eu.acao = null; G.monta = null; };
  window.op = () => G.menu ? G.menu.opcoes.map(o => o.txt + (o.info ? ' [' + o.info + ']' : '') + (o.off ? ' x' : '')) : null;
  window.escolhe = t => { const o = G.menu.opcoes.find(o => o.txt.startsWith(t)); m.fechaMenu(); o.f(); };
  window.vai = f => { eu.x = f.x + 40; eu.y = f.y + 50; eu.sub = !!f.sub || f.y > 110000 && f.y < 1e9 && f.y > 120000; eu.vx = eu.vy = 0; }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); erros = []
    def nova():
        g = b.new_page(viewport={'width': 1280, 'height': 720}); g.on('pageerror', lambda e: erros.append(str(e))); g.on('console', lambda c: erros.append(c.text) if c.type == 'error' else None)
        g.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); g.wait_for_function("window.__mvp && __mvp.FOG", timeout=60000); g.wait_for_timeout(1500); [(g.keyboard.press('Escape' if g.evaluate('__mvp.G.modo') == 'abertura' else 'KeyC' if g.evaluate('__mvp.CRI.aberto()') else 'Enter'), g.wait_for_timeout(400)) for _ in range(14) if g.evaluate('__mvp.G.modo') != 'jogo']; g.evaluate(JS); g.evaluate("() => { G.menu = null; G.modo = 'jogo'; G.evento = null; }"); return g
    g = nova(); e = g.evaluate
    if 'onde' in PARTES:
        r = e("() => m.FOG.novos.map(f => [f.deQuem, f.x, f.y])"); print(len(r), [x[0] for x in r])
        falta = e("""() => { const L = __mvp.LUGAR || {}, P = m.PARADAS || []; return P.filter(([x, y]) => !m.M.fogos.some(f => Math.hypot(f.x - x, f.y - y) < 900)).length + '/' + P.length; }"""); ok(falta.startswith('0/') and falta != '0/0', 'todo poço de estrada tem fogo perto', falta)
        lj = e("() => m.cidadaos.filter(c => c.loja && !c.sub && !c.oculto && !m.M.fogos.some(f => Math.hypot(f.x - c.x, f.y - c.y) < 1000)).map(c => c.nome)"); ok(not lj, 'todo comerciante de rua tem fogo perto', lj)
        ok(not e("() => m.FOG.novos.filter(f => f.deQuem !== 'debaixo' && m.M.terras.barra(f.x, f.y)).length"), 'nenhum fogo dentro de pedra')
        r = e("""() => { const ruins = [], T = m.M.coisas.concat(m.M.terras.todas); for (const f of m.FOG.novos) { let livre = 0; const l = T.filter(c => c !== f && !c.chao && !c.oculto && Math.hypot(c.x - f.x, c.y - f.y) < 700);
          for (let k = 0; k < 8; k++) { const x = f.x + Math.cos(k * .785) * 64, y = f.y + Math.sin(k * .785) * 52; if (!l.some(c => c.caixas ? c.caixas.some(([a, b, w, h]) => x > c.x + a - 12 && x < c.x + a + w + 12 && y > c.y + b - 12 && y < c.y + b + h + 12) : Math.hypot(c.x - x, c.y - y) < (c.raio || 0) + 12)) livre++; } if (livre < 6) ruins.push([f.deQuem, livre]); } return ruins; }"""); ok(not r, 'dá para chegar em volta de cada um', r)
    if 'cozinha' in PARTES:
        r = e("""() => { const mau = []; let n = 0; for (const f of m.M.fogos.filter(f => f.fogo !== false && !f.oculto)) { limpa(); eu.vida = 1; eu.caido = false; vai(f); eu.sub = f.y > 110000; da('carneCrua'); G.min = 720;
          const c = m.interativos().find(c => c.usa === 'fogueira' && Math.hypot(c.x - f.x, c.y - f.y) < 3); if (!c) { mau.push(['sem fogo', f.deQuem, f.x, f.y]); continue; } m.usa(c); if (G.menu) { const o = G.menu.opcoes.find(o => /assar/i.test(o.txt)); G.menu = null; o.f(); }
          if (eu.estado !== 'assa') { mau.push(['não assa', f.deQuem, f.x, f.y]); continue; } eu.acao.t = 99; G.evento = null; roda(.05); if (tem('carneAssada') !== 1) mau.push(['não saiu', f.deQuem, f.x, f.y, eu.estado]); n++; } return [n, mau]; }"""); print(r[0], 'fogueiras'); ok(r[0] > 40 and not r[1], 'toda fogueira acesa assa carne', r[1])
        r = e("() => { limpa(); const f = m.FOG.novos[0]; vai(f); eu.sub = false; const c = m.pertoDe(); m.usa(c); return [c.usa, op()]; }"); ok(r[0] == 'fogueira' and any('nada cru' in x and x.endswith('x') for x in r[1]), 'sem nada cru ela diz que dá para assar', r)
        r = e("""() => { limpa(); G.menu = null; eu.x = m.FOG.novos[0].x + 3000; eu.y = m.FOG.novos[0].y; m.VIAGEM.acampa = { x: eu.x + 40, y: eu.y - 40 }; da('carneCrua'); const c = m.interativos().find(c => c.usa === 'fogueira'); const t = !!c; if (c) { m.usa(c); } const s = eu.estado; m.VIAGEM.acampa = null; return [t, s]; }"""); ok(r[0] and r[1] == 'assa', 'a fogueira de quem viaja também', r)
        r = e("""() => { const mau = []; let n = 0; for (const c of m.cidadaos) { if (c.sub || c.oculto || c.passante || c.usa !== 'fala' && !c.loja && c !== m.zuleica) continue; const f = m.M.fogos.find(f => f.fogo !== false && !f.oculto && Math.hypot(f.x - c.x, f.y - c.y) < 170); if (!f) continue;
          for (const [dx, dy] of [[0, 60], [50, 30], [-50, 30]]) { limpa(); eu.sub = false; eu.x = c.x + dx; eu.y = c.y + dy; n++; const q = m.pertoDe(); if (q && q.usa === 'fogueira') mau.push([c.nome, dx, dy]); } } return [n, mau]; }"""); print(r); ok(r[0] > 0 and not r[1], 'ao lado de alguém, o botão é da pessoa e não do fogo', r)
    if 'construir' in PARTES:
        e("() => { limpa(); eu.sub = false; const f = m.FOG.novos.find(f => f.deQuem === 'poço'); eu.x = f.x + 900; eu.y = f.y + 500; m.FOG.construir(); }"); r = e("op()"); print(r); ok(r[0].startswith('Fogueira [falta 3 lenhas e pederneira') and r[0].endswith('x'), 'diz o que falta', r)
        ok('arbustos' in e("G.menu.opcoes[0].porque") and 'utilidades' in e("G.menu.opcoes[0].porque"), 'e onde se acha')
        e("() => { G.menu = null; da('lenha', 3); da('pederneira'); m.FOG.construir(); }"); r = e("op()"); ok(r[0] == 'Fogueira [pronto para montar]', 'com o material, fica pronta', r)
        n = e("m.M.fogos.length"); e("() => escolhe('Fogueira')"); ok(e("!!G.monta"), 'escolher começa a montar'); g.keyboard.press('KeyE'); e("() => { m.pausaTeste = false; }"); g.wait_for_timeout(300); g.keyboard.press('KeyE'); g.wait_for_timeout(500)
        ok(e("m.M.fogos.length") == n + 1 and e("tem('lenha')") == 0, 'a fogueira acende e a lenha some', [n, e("m.M.fogos.length"), e("[m.G.monta && m.G.monta.ok, tem('lenha')]")])
        e("() => { m.pausaTeste = true; const f = m.M.fogos.at(-1); vai(f); eu.sub = false; limpa(); da('lenha'); const c = m.interativos().find(c => c.usa === 'fogueira'); m.usa(c); }"); ok(any(x.startswith('Pôr mais lenha') for x in e("op()")), 'na sua dá para pôr mais lenha', e("op()"))
        e("() => { limpa(); G.menu = null; eu.x += 420; da('tendaLevar'); m.FOG.construir(); }"); ok('Tenda [pronto para montar]' in e("op()"), 'a tenda entra na lista'); e("() => escolhe('Tenda')"); ok(e("eu.estado !== 'livre'"), 'e arma', e("eu.estado")); e("roda(3.2)"); ok(e("tem('tendaLevar') === 0"), 'saiu da mochila')
        e("() => { limpa(); G.menu = null; da('martelo'); da('lenha', 2); da('trapos'); eu.y += 700; m.FOG.construir(); }"); ok('Estaca da base [pronto para montar]' in e("op()"), 'a estaca também', e("op()")); e("() => escolhe('Estaca')"); ok(e("m.BAS.encaixando()"), 'e abre a escolha do lugar'); e("() => m.BAS.larga(true)")
        r = e("() => { limpa(); da('lenha'); return m.FOG.serve('lenha').join('|'); }"); ok('Fogueira' in r and 'Estaca' in r, 'a mochila diz para que a lenha serve', r)
    if 'controle' in PARTES:
        e("() => { limpa(); m.pausaTeste = false; eu.sub = false; }"); g.wait_for_timeout(200); g.keyboard.press('KeyB'); g.wait_for_timeout(250); ok(e("!!G.menu && G.menu.titulo === 'Construir'"), 'B abre em qualquer lugar', e("G.menu && G.menu.titulo")); g.wait_for_timeout(300); g.screenshot(path='fotos/fogos_menu.png'); g.keyboard.press('Escape'); g.wait_for_timeout(250); ok(e("!G.menu"), 'Esc fecha')
        e("() => { window.pad = { axes: [0,0,0,0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })), connected: true, mapping: 'standard', id: 'x', index: 0, timestamp: 1 }; navigator.getGamepads = () => [pad]; window.bt = (i, v) => { pad.buttons[i] = { pressed: v, value: +v }; pad.timestamp++; }; }"); g.wait_for_timeout(200)
        e("bt(8, true)"); g.wait_for_timeout(900); t = e("G.menu && G.menu.titulo"); e("bt(8, false)"); ok(t in ('Construir', 'Ordens'), 'segurar Select abre no controle', t); g.wait_for_timeout(200); e("bt(13, true)"); g.wait_for_timeout(120); e("bt(13, false)"); g.wait_for_timeout(200); ok(e("G.menu.sel") == 1, 'o direcional desce', e("G.menu.sel")); e("bt(1, true)"); g.wait_for_timeout(120); e("bt(1, false)"); g.wait_for_timeout(200); ok(e("!G.menu"), 'B do controle fecha')
    if 'save' in PARTES:
        r = e("() => { const a = m.FOG.novos.map(f => [f.x, f.y]).join(); return a.length; }"); a = e("m.FOG.novos.map(f => [f.x, f.y]).join()"); h = nova(); ok(h.evaluate("m.FOG.novos.map(f => [f.x, f.y]).join()") == a, 'os fogos ficam sempre no mesmo lugar'); h.close()
        r = e("() => { const f = m.FOG.novos[3]; const v = G.base.b; G.base.b = { pecas: [{ t: 'bau', x: f.x + 20, y: f.y }] }; m.FOG.arruma(); const t = f.oculto; G.base.b = v; m.FOG.arruma(); return [t, f.oculto]; }"); ok(r == [True, False], 'obra de base que já existia fica no lugar dela', r)
    if 'desenho' in PARTES:
        e("() => { limpa(); m.pausaTeste = false; }")
        for i, (q, h) in enumerate([('poço', 20), ('forte', 12), ('porto', 12), ('mosteiro', 15), ('vilapedra', 12), ('onibus', 12), ('Nilza', 12), ('Seu Remanso', 12), ('Zinco', 12), ('Joana', 21)]):
            r = e("([q, h]) => { const f = m.FOG.novos.find(f => f.deQuem.includes(q)); if (!f) return 0; limpa(); eu.x = f.x + 30; eu.y = f.y + 90; G.min = h * 60; eu.sub = false; m.cam.x = f.x - 640; m.cam.y = f.y - 360; return 1; }", [q, h])
            if r: g.wait_for_timeout(2600); g.screenshot(path=f'fotos/fogos_{i}_{q.split()[-1]}.png')
            else: print('sem', q)
    ok(not erros, 'zero erros no console', erros[:3]); b.close()
print(bom, 'ok,', ruim, 'falhas'); sys.exit(1 if ruim else 0)
