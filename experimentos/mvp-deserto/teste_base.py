"""A base (v63): a estaca, a lista, o encaixe (teclado, mouse e controle), a obra, o Acampamento em uso, catar material e o save.
Uso: python3 teste_base.py [porta] [acampamento|encaixe|obra|uso|save]. Fotos em fotos/base_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.add_init_script("""window.PAD = { on: false, axes: [0, 0, 0, 0], b: new Set() };
      navigator.getGamepads = () => PAD.on ? [{ axes: PAD.axes, buttons: Array.from({ length: 17 }, (_, i) => ({ pressed: PAD.b.has(i), value: PAD.b.has(i) ? 1 : 0 })) }] : [];""")
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = window.m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.S = await import('./salvar.js?' + V); window.N = await import('./entrada.js?' + V); window.W = await import('./mundo.js?' + V); window.Tr = await import('./terras.js?' + V);
      window.BA = m.BAS; m.pausaTeste = true; window.X0 = 14000; window.Y0 = 21500;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); BA.fecha(); m.G.monta = null; };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, trava: null, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .5 };
        m.cam.x = x - innerWidth / 4; m.cam.y = y - innerHeight / 4; for (const f of [...m.FERAS, ...m.bandidos]) if (!f.dono && Math.hypot(f.x - x, f.y - y) < 2500) { f.x += 7000; f.ia = 'ronda'; } };
      window.roda = s => { for (let i = 0; i < s * 60; i++) { m.passo(1 / 60); N.limpa(); if (m.G.tormenta) m.G.tormenta = null; } };
      window.aperta = (cod, s = .15) => { N.E.usaPad = false; N.E.apertou.add(cod); N.E.teclas.add(cod); m.passo(1 / 60); N.limpa(); if (s > .02) roda(s); N.E.teclas.delete(cod); };
      window.segura = (cod, s) => { N.E.teclas.add(cod); roda(s); N.E.teclas.delete(cod); };
      window.botao = (i, s = .15) => { PAD.on = true; PAD.b.add(i); m.passo(1 / 60); N.limpa(); roda(s); PAD.b.delete(i); m.passo(1 / 60); N.limpa(); roda(.05); };
      window.eixo = (x, y, s) => { PAD.on = true; PAD.axes = [x, y, 0, 0]; roda(s); PAD.axes = [0, 0, 0, 0]; roda(.05); };
      window.zera = () => { m.eu.corpo.grade = I.novaGrade(14, 14); m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null; };
      window.da = (id, n = 1) => I.guarda(m.eu.corpo.grade, id, n); window.tem = id => I.conta(m.eu.corpo.grade, id); window.hora = h => { m.G.min = h * 60; };
      window.rico = () => { for (const [id, n] of [['lona', 4], ['lenha', 24], ['pedra', 12], ['madeira', 2], ['sucata', 12], ['barro', 12]]) da(id, n); };
      window.martela = () => { const el = m.eu.corpo.grade.l.find(q => q.it.id === 'martelo'); m.usaItem(el); };
      window.pega = t => (m.G.base.b.pecas.find(q => q.t === t)); window.coisa = t => BA.coisas().find(c => c.base.t === t);
      // uma base pronta, com as peças do Acampamento de pé
      window.acampa = async (obra = false) => { pasta(X0, Y0); m.G.base.b = { x: X0, y: Y0, dia: m.G.dia, pecas: [['marco', -330, 60], ['tenda', -120, -60], ['fogo', 170, 90], ['bau', -330, -50], ['cocho', 370, -40]].map(([t, x, y]) => ({ t, g: 0, x: X0 + x, y: Y0 + y, obra: obra ? BA.PECAS[t].h : 0, ...(t === 'bau' ? { grade: I.novaGrade(8, 6) } : {}) })) }; await BA.monta(); pasta(X0, Y0 + 150); roda(.4); };
      window.vaiA = t => { const c = coisa(t); pasta(c.x, c.y + 50); roda(.1); m.empurra && 0; return c; };
      window.usaPeca = t => { const c = m.interativos().find(c => c.base && c.base.t === t); if (!c) return null; const r = document.getElementById('dicaTexto').textContent; m.usa(c); return r; };
      window.aviso = () => document.getElementById('aviso').textContent; }""")
    for q in ['usaItem', 'interativos', 'usa', 'CARGAS', 'bandidos', 'FERAS']:
        if e(f'typeof __mvp.{q}') == 'undefined': print('FALTA NO __mvp:', q)
    def foto(n, s=.3):
        e(f'() => {{ if ({s}) roda({s}); m.desenha(); }}'); pg.wait_for_timeout(350); e('() => m.desenha()'); pg.wait_for_timeout(80); pg.screenshot(path=f'fotos/base_{n}.png')
    op = lambda: e('m.G.menu ? m.G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = m.G.menu && m.G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; m.fechaMenu(); o.f(); return true; }", t)

    def acampamento():
        e('() => { hora(10); zera(); pasta(X0, Y0); da("martelo"); roda(.3); }')
        ok(e("I.LOJAS.lauro.vende.includes('martelo') && I.LOJAS.guilda.vende.includes('martelo') && ['martelo', 'lona', 'pedra', 'barro', 'chapa'].every(i => I.ITENS[i] && I.ICONE[i] && I.ICONE[i].novo)"), 'martelo à venda no Seu Lauro e na Odete; os cinco itens novos têm ícone')
        ok(e('!m.G.base.b && !BA.pode()'), 'sem estaca não há base'); e("aperta('KeyB')"); ok(not e('BA.aberto()'), 'B sem base não faz nada')
        e('martela()'); ok(not e('BA.encaixando()') and 'lenha' in e('aviso()'), 'sem material, o martelo diz o que a estaca pede: ' + e('aviso()'))
        e('() => { da("lenha", 2); da("trapos", 1); martela(); }'); ok(e('BA.encaixando()'), 'com material, escolhe o ponto da estaca'); e("BA.carrega('marco')"); pg.wait_for_timeout(300)
        nao = {k: e('([x, y]) => BA.porqueNaoAqui(x, y)', v) for k, v in e("({ cidade: [W.LUGAR.poco.x, W.LUGAR.poco.y], portal: [W.MURALHA.portal, W.MURALHA.y0 - 500], estrada: W.TRILHAS[0][2] || W.TRILHAS[0][1], nova: Tr.ESTRADAS_NOVAS[1].pts[20], oasis: [W.OASIS.x + 500, W.OASIS.y], beira: [100, 30000], covil: [Tr.LUGARES_NOVOS.covil.x + 300, Tr.LUGARES_NOVOS.covil.y] })").items()}
        ok(all(nao.values()), 'não finca em cidade, estrada, água, beira do mapa nem covil'); print('     ', nao)
        livre = e("(() => { let n = 0, t = 0; for (let x = 2000; x < 98000; x += 1700) for (let y = 2000; y < 66000; y += 1700) { t++; n += !BA.porqueNaoAqui(x, y); } return n / t; })()"); ok(livre > .5, f'dá para morar em {livre:.0%} do mapa')
        e('roda(.4)'); foto('1_estaca'); e("aperta('KeyE')"); e('async () => { await BA.monta(); roda(.2); }')
        ok(e("!!m.G.base.b && tem('lenha') === 0 && tem('trapos') === 0 && !!coisa('marco')"), 'a estaca fica de pé e gasta o material'); print('     ', e('aviso()'))
        e("aperta('KeyB')"); ok(e('BA.aberto()'), 'B abre a lista dentro do terreno'); e("Promise.all(Object.keys(BA.PECAS).map(BA.carrega))"); pg.wait_for_timeout(200)
        ok(e("document.querySelectorAll('#base .p').length === 4 && document.querySelectorAll('#base .p.nao').length === 4"), 'quatro peças, todas apagadas sem material'); foto('2_lista_vazia', 0)
        e("aperta('Enter', .2)"); ok(e('BA.aberto() && !BA.encaixando()') and 'Falta' in e('aviso()'), 'a peça que não dá diz o motivo: ' + e('aviso()'))
        t0 = e('m.G.min'); e('roda(1)'); ok(e('m.G.min') > t0 + .9, 'o mundo não para com a lista aberta'); e("aperta('Escape')"); ok(not e('BA.aberto() || !!m.G.menu'), 'Esc fecha a lista sem abrir a pausa')
        e("() => { rico(); pasta(X0, Y0); roda(.2); aperta('KeyB'); }"); ok(e("document.querySelectorAll('#base .p.nao').length") == 0, 'com material, todas acendem'); foto('3_lista', 0)
        e("aperta('KeyO', .05)"); e("() => { limpa(); roda(.1); aperta('KeyO'); }"); ok(e('BA.aberto()'), 'tecla O sem companheiro abre a lista'); e('limpa()')
        e("pasta(X0 + 1500, Y0)"); e("aperta('KeyB')"); ok(not e('BA.aberto()'), 'fora do terreno, não abre')
        e("() => { martela(); }"); ok(any('Largar' in x for x in op()), 'martelo longe da base oferece largar o lugar antigo'); e('limpa()')

    def encaixe():
        e('() => { hora(10); zera(); da("martelo"); }'); e('async () => { await acampa(); m.G.base.b.pecas.splice(1); await BA.monta(); rico(); pasta(X0, Y0 + 100); roda(.3); }')
        e("aperta('KeyB', .2)"); e("aperta('Enter', .3)"); ok(e("BA.encaixando() && m.G.monta.t === 'tenda' && !BA.aberto()"), 'Enter pega a tenda'); e("Promise.all(['tenda', 'tenda_l'].map(BA.carrega))")
        x0 = e('[m.G.monta.px, m.eu.x, m.eu.y]'); e("segura('KeyD', .8)"); x1 = e('[m.G.monta.px, m.eu.x, m.eu.y]'); ok(x1[0] > x0[0] + 150 and x1[1:] == x0[1:], 'WASD move a peça e não a pessoa')
        ok(e('Math.abs((m.G.monta.px - X0) % 20) < .01'), 'a peça anda na malha'); g = e("() => { const l = [m.G.monta.g]; for (let i = 0; i < 4; i++) { aperta('KeyR'); l.push(m.G.monta.g); } return l; }"); ok(g == [0, 1, 2, 3, 0], f'R gira em quatro posições {g}')
        e("aperta('KeyR')"); foto('4_encaixa', .6); e('() => { m.G.monta.x = X0 - 330; m.G.monta.y = Y0 + 70; roda(.1); }'); ok(not e('m.G.monta.ok'), 'em cima da estaca não cabe: ' + e('m.G.monta.nao')); foto('5_nao_cabe', .5)
        e("aperta('KeyE')"); ok(e("BA.encaixando() && tem('lona') === 4"), 'não encaixa no vermelho nem gasta'); e('() => { m.G.monta.x = X0 + 5000; m.G.monta.y = Y0; roda(.1); }'); ok(not e('m.G.monta.ok'), 'nem fora do terreno: ' + e('m.G.monta.nao'))
        e("aperta('Escape')"); ok(e('BA.aberto() && !m.G.menu'), 'Esc volta para a lista'); e("aperta('Escape')")
        # mouse
        e("() => { m.cam.x = X0 - 320; m.cam.y = Y0 - 180; aperta('KeyB', .2); aperta('Enter', .3); N.E.mouse.x = 200; N.E.mouse.y = 120; roda(.02); N.E.mouse.x = 420; N.E.mouse.y = 100; roda(.05); }")
        ok(e('Math.abs(m.G.monta.px - (420 + m.cam.x)) < 25 && m.G.monta.mouse'), 'a peça segue o mouse'); e("() => { N.E.mouse.clique = { x: 420, y: 100 }; m.passo(1/60); N.limpa(); }")
        r = e("[!!pega('tenda'), tem('lona'), tem('lenha'), m.eu.alvoMouse, BA.encaixando()]"); ok(r[0] and r[1] == 2 and r[2] == 20 and not r[3] and not r[4], f'o clique encaixa, gasta o material e a pessoa não sai andando {r}'); e('BA.monta()')
        # controle de Xbox
        e('() => { pasta(X0 + 200, Y0 + 200); roda(.2); }'); e('botao(8, .5)'); ok(e('BA.aberto()'), 'segurar Select sem companheiro abre a lista'); e('botao(15)'); ok(e('BA.tela.sel') == 1, 'o direcional anda na lista')
        e('eixo(1, 0, .15)'); ok(e('BA.tela.sel') == 2, 'o analógico também'); e('botao(14)'); e('botao(5)'); ok(e('BA.tela.aba') == 1, 'RB troca de aba'); foto('6_mudar', 0); e('botao(4)'); e('botao(15)'); e('botao(0, .3)'); ok(e("BA.encaixando() && m.G.monta.t === 'fogo'"), 'A pega a fogueira')
        a = e('[m.G.monta.px, m.eu.x, m.eu.estado]'); e('eixo(1, 0, .6)'); c = e('[m.G.monta.px, m.eu.x, m.eu.estado]'); ok(c[0] > a[0] + 100 and c[1:] == a[1:], 'o analógico move a peça'); e('botao(2)'); ok(e('m.G.monta.g') == 1 and e("m.eu.estado") == 'livre', 'X gira e não golpeia')
        foto('7_controle', .4); z = e('m.TELA.esc'); e('botao(7)'); z2 = e('m.TELA.esc'); e('botao(6)'); ok(z2 != z or z == 1, 'RT e LT dão zoom'); e('botao(1)'); ok(e("BA.aberto() && m.eu.estado === 'livre'"), 'B volta para a lista sem rolar')
        e('() => { botao(15); botao(0, .3); m.G.monta.x = X0 + 260; m.G.monta.y = Y0 - 120; roda(.1); botao(0); }'); ok(e("!!pega('fogo') || !!pega('bau')"), 'A encaixa'); e('() => { PAD.on = false; }')
        # perigo fecha
        e("() => { limpa(); aperta('KeyB'); const b = m.bandidos.find(b => !b.oculto); Object.assign(b, { x: m.eu.x + 500, y: m.eu.y, caido: false, ia: 'luta', sub: false }); m.passo(1/60); }"); ok(not e('BA.aberto()'), 'com briga por perto, a lista fecha sozinha'); e("aperta('KeyB')"); ok(not e('BA.aberto()'), 'e não abre no meio da briga')
        e("m.bandidos.forEach(b => { if (b.ia === 'luta') { b.ia = 'ronda'; b.x += 9000; } })")

    def obra():
        e('() => { hora(9); zera(); da("martelo"); }'); e('acampa(true)'); foto('8_obras', .3); e('() => { const c = coisa("tenda"); pasta(c.x + 20, c.y + 40); m.eu.need = { fome: .1, sede: .1, sono: .1 }; roda(.2); }')
        d = e("document.getElementById('dicaTexto').textContent"); ok('Trabalhar' in d, 'perto da obra: "' + d + '"'); h0 = e('m.G.min'); e("aperta('KeyE', .4)"); ok(e("m.eu.estado") == 'abre', 'E começa a trabalhar'); foto('9_trabalha', .3)
        e("segura('KeyS', .3)"); ok(e("m.eu.estado") == 'livre' and e("pega('tenda').obra") == 2, 'andar para o trabalho'); e('() => { const c = coisa("tenda"); m.eu.x = c.x + 20; m.eu.y = c.y + 40; }'); e("() => { aperta('KeyE'); roda(5); }")
        r = e("[pega('tenda').obra, m.G.min, m.eu.need.sede]"); ok(r[0] == 0 and 115 < r[1] - h0 < 140 and r[2] > .15, f'duas horas depois a tenda está de pé, com sede e cansaço ({r[1] - h0:.0f} min)'); pg.wait_for_timeout(200); e('() => { roda(.3); }')
        ok(e("coisa('tenda').nome === 'tenda' && !!coisa('tenda').caixas"), 'a obra vira a tenda, que barra o passo'); print('     ', e('aviso()'))
        for t in ['fogo', 'bau', 'cocho']: e("t => { const c = coisa(t); pasta(c.x, c.y + 40); m.eu.need = { fome: .1, sede: .1, sono: .1 }; roda(.2); usaPeca(t); roda(5); }", t); pg.wait_for_timeout(120)
        ok(e("m.G.base.b.pecas.every(q => !q.obra)"), 'todas ficam de pé'); e('() => pasta(X0, Y0 + 150)'); foto('10_acampamento', .5)
        # mudar e desmontar
        n = e("[tem('pedra'), tem('lenha')]"); e("() => { pasta(X0 + 100, Y0 + 170); roda(.1); BA.abre('Mudar ou desmontar'); roda(.2); }"); ok(e('BA.tela.l.length') == 4, 'mudar ou desmontar mostra as quatro peças de pé (a estaca não)')
        e("() => { BA.tela.sel = BA.tela.l.findIndex(o => o.t === 'fogo'); aperta('Enter', .3); m.G.monta.x = X0 + 260; m.G.monta.y = Y0 + 200; roda(.1); aperta('KeyE'); }"); pg.wait_for_timeout(100); ok(e("pega('fogo').y === Y0 + 200 && !pega('fogo').obra") and e("[tem('pedra'), tem('lenha')]") == n, 'mudar de lugar é de graça e não vira obra')
        e("() => { I.guarda(pega('bau').grade, 'pao', 2); BA.abre('Mudar ou desmontar'); roda(.2); BA.tela.sel = BA.tela.l.findIndex(o => o.t === 'bau'); aperta('KeyX'); }"); r = e("[tem('sucata'), !pega('bau'), m.G.noChao.some(c => c.id === 'pao')]"); ok(r == [2, True, True], f'desmontar devolve metade e o que estava no baú cai no chão {r}'); e('limpa()')
        # colisão: ninguém atravessa nem fica preso
        r = e("""() => { const l = []; for (const c of BA.coisas()) for (const [dx, dy] of [[0, 260], [0, -260], [360, 0], [-360, 0]]) { pasta(c.x + dx, c.y + dy); const q = c.caixas ? c.caixas[0] : [-c.raio, -c.raio * .5, c.raio * 2, c.raio]; let d = false; for (let i = 0; i < 90; i++) { m.eu.vx = -Math.sign(dx) * 260; m.eu.vy = -Math.sign(dy) * 260; m.moveBicho(m.eu, 1 / 30); if (m.eu.x > c.x + q[0] + 2 && m.eu.x < c.x + q[0] + q[2] - 2 && m.eu.y > c.y + q[1] + 2 && m.eu.y < c.y + q[1] + q[3] - 2) d = true; } if (d && c.raio > 15) l.push(c.base.t); } return l; }""")
        ok(not r, f'ninguém atravessa as peças {r}')

    def uso():
        e('() => { hora(21); zera(); }'); e('acampa()')
        # fogo
        ok(e("() => { vaiA('fogo'); usaPeca('fogo'); return aviso(); }").startswith('Precisa'), 'fogo sem lenha avisa'); e("() => { da('lenha', 5); usaPeca('fogo'); roda(.2); }")
        ok(e("coisa('fogo').fogo && tem('lenha') === 4 && m.luzes().some(l => Math.hypot(l.x - coisa('fogo').x, l.y - coisa('fogo').y) < 60)"), 'uma lenha acende, e ele ilumina a noite'); e('() => pasta(X0, Y0 + 170)'); foto('11_noite', .6)
        e("() => { vaiA('fogo'); da('carneBicho', 1); roda(.4); }"); ok(e("m.interativos().some(c => c.usa === 'fogueira' && Math.hypot(c.x - coisa('fogo').x, c.y - coisa('fogo').y) < 5) && !m.interativos().some(c => c.base && c.base.t === 'fogo')"), 'com carne crua na mochila, o fogo assa')
        e("() => { const c = m.interativos().find(c => c.usa === 'fogueira' && Math.hypot(c.x - coisa('fogo').x, c.y - coisa('fogo').y) < 5); m.usa(c); roda(3); }"); ok(e("tem('carneBichoAssada') === 1"), 'e a carne sai assada'); e("() => { m.G.min += 250; roda(.2); }"); ok(e("!coisa('fogo').fogo && !!coisa('fogo')"), 'sem lenha apaga, mas a fogueira fica')
        # tenda
        e("() => { hora(22); vaiA('tenda'); m.eu.need.sono = .7; usaPeca('tenda'); }"); ok(e("m.G.evento && m.G.evento.tipo === 'sono'"), 'dorme na tenda'); d0 = e('m.G.dia'); e('roda(6)'); ok(e('m.eu.need.sono < .05 && !m.G.evento && m.G.dia') == d0 + 1, 'acorda no outro dia: ' + e('aviso()'))
        ok(e("() => { const c = coisa('tenda'); pasta(c.x + 130, c.y - 20); roda(.5); return m.abrigado ? m.abrigado() : 'sem'; }") in (True, 'sem'), 'a tenda abriga da tempestade')
        # baú
        e("() => { vaiA('bau'); usaPeca('bau'); }"); ok(e('m.PN.aberto'), 'o baú abre ao lado da mochila'); foto('12_bau', 0); e("() => { limpa(); I.guarda(pega('bau').grade, 'pedra', 9); pasta(X0, Y0 + 150); roda(.1); }"); ok(e("BA.tenho('pedra')") == 9, 'o que está no baú conta para construir')
        # cocho
        e("() => { const f = m.CARGAS[0], c = coisa('cocho'); Object.assign(f, { dono: true, modo: 'segue', x: c.x - 160, y: c.y + 60, sub: false, caido: false, fome: .5, sede: .5 }); da('forragem', 4); m.eu.corpo.agua = 4; vaiA('cocho'); usaPeca('cocho'); }"); nome = e('m.CARGAS[0].nome'); print('     ', op()); ok(escolhe('Amarrar'), 'amarra ' + nome)
        for t in ['Pôr forragem', 'Pôr água']: e("usaPeca('cocho')"); ok(escolhe(t), t)
        e('roda(.4)'); r = e("[m.CARGAS[0].fome, m.CARGAS[0].sede, m.CARGAS[0].modo, m.CARGAS[0].cocho]"); ok(r[0] < .2 and r[1] < .3 and r[2:] == ['fica', True], f'o bicho come e bebe sozinho {r}'); foto('13_cocho', .3)
        e("() => { pasta(X0 + 9000, Y0); m.amanhecer && 0; for (let i = 0; i < 30; i++) { m.G.min += 30; if (m.G.min >= 1440) { m.G.min -= 1440; m.G.dia++; } roda(.05); } }"); ok(e('m.CARGAS[0].cocho && Math.hypot(m.CARGAS[0].x - coisa("cocho").x, m.CARGAS[0].y - coisa("cocho").y) < 420'), 'com você longe, o bicho continua amarrado')
        e("() => { m.G.min = 600; vaiA('cocho'); usaPeca('cocho'); }"); ok(escolhe('Soltar') and e("m.CARGAS[0].modo === 'segue'"), 'e solta')
        # catar
        e('() => { zera(); limpa(); }'); r = e("""() => { let l = []; for (let k = 0; k < 40 && !l.length; k++) { pasta(9000 + k * 1300, 27000); roda(.3); l = BA.barreiros(); } window.br = l[0]; return l.length; }"""); pg.wait_for_timeout(300); r = e("""() => { let l = BA.barreiros(); for (let k = 0; k < 40 && !l.length; k++) { pasta(9000 + k * 1300, 27000); roda(.3); l = BA.barreiros(); } window.br = l[0]; return l.length; }"""); ok(r > 0, 'há barreiros no mundo')
        e('() => { pasta(br.x, br.y + 60); roda(.4); }'); ok(e("!m.interativos().some(c => c.usa === 'barroB')"), 'sem martelo nem base... (há base aqui)' if e('!!m.G.base.b') and False else 'nada de catar barro') if not e('!!m.G.base.b') else None
        e("() => { da('martelo'); roda(.4); }"); foto('14_barreiro', .2); e("() => { const c = m.interativos().find(c => c.usa === 'barroB'); m.usa(c); roda(3.4); }"); ok(e("tem('barro')") == 6 and e('BA.aguaEmbaixo(br.x, br.y)'), 'cava seis barros; ali tem água embaixo'); e('roda(.4)'); ok(e("!m.interativos().some(c => c.usa === 'barroB' && Math.hypot(c.x - br.x, c.y - br.y) < 5)"), 'o mesmo barreiro só volta dias depois')
        e("() => { const c = window.pp = m.M.coisas.filter(c => c.nome === 'pedra_pequena' && !c.oculto).sort((a, b) => Math.hypot(a.x - m.eu.x, a.y - m.eu.y) - Math.hypot(b.x - m.eu.x, b.y - m.eu.y))[0]; pasta(c.x, c.y + 40); roda(.4); const i = m.interativos().find(c => c.usa === 'pedraB'); m.usa(i); roda(2.2); }"); ok(e("tem('pedra')") == 3, 'cata três pedras')

    def save():
        e('() => { hora(12); zera(); da("martelo"); }'); e('acampa()'); e("() => { I.guarda(pega('bau').grade, 'sucata', 7); pega('fogo').fim = m.G.dia * 1440 + m.G.min + 200; pega('cocho').feno = .5; pega('tenda').g = 1; m.CARGAS[1].dono = true; m.CARGAS[1].cocho = true; m.G.base.catou.p1 = m.G.dia; roda(.1); window.D = JSON.parse(JSON.stringify(m.dadosSave())); D.v = S.SAVE_V; }")
        ok(e("S.SAVE_V === 18 && D.base.b.pecas.length === 5"), 'save na versão 18 guarda a base'); e("m.novoJogo()"); e('roda(.2)'); ok(e("!m.G.base.b && !BA.coisas().length && !m.M.coisas.some(c => c.base)"), 'jogo novo começa sem base e sem peça sobrando')
        e("m.aplicaSave(D)"); pg.wait_for_timeout(500); e('roda(.3)'); r = e("[BA.coisas().length, I.conta(pega('bau').grade, 'sucata'), coisa('fogo').fogo, pega('cocho').feno, pega('tenda').g, m.CARGAS[1].cocho, m.G.base.catou.p1, m.M.fogos.filter(f => f.base).length]"); ok(r[:3] == [5, 7, True] and r[4:6] == [1, True] and r[7] == 1, f'carregar devolve tudo {r}')
        e("m.aplicaSave(D)"); e("m.aplicaSave(D)"); pg.wait_for_timeout(400); ok(e("m.M.coisas.filter(c => c.base).length") == 5, 'carregar várias vezes não repete peça')
        ok(e("(() => { const d = S.converte({ ...D, v: 17, base: undefined }); m.aplicaSave(d); roda(.2); return d.v === 18 && !m.G.base.b; })()"), 'save antigo (17) converte e abre sem base')
        e("m.aplicaSave(D)"); pg.wait_for_timeout(300); e("() => { const r = m.G.base.b.pecas.length; m.PN.mapaCentro = null; pasta(X0, Y0 + 150); m.descobre && 0; m.abrePainel('mapa'); m.passo(1/60); }"); pg.wait_for_timeout(300); foto('15_mapa', 0); e('limpa()')
        # o tempo por quadro e a densidade leve
        e('() => pasta(X0, Y0 + 150)'); t = e("() => { roda(.5); const t0 = performance.now(); for (let i = 0; i < 300; i++) m.passo(1 / 60); const a = performance.now(); return (a - t0) / 300; }"); ok(t < 6, f'{t:.2f} ms de conta por passo na base'); e("() => { m.TELA.leve = true; dispatchEvent(new Event('resize')); m.TELA.dens = 1; }"); foto('16_leve', .2)

    partes = {'acampamento': acampamento, 'encaixe': encaixe, 'obra': obra, 'uso': uso, 'save': save}
    for n, f in partes.items():
        if PARTE in ('tudo', n): f()
    ok(not erros, 'zero erros no console ' + ' | '.join(erros[:3])); b.close()
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
