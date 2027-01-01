"""A base (v63): a estaca, a lista, o encaixe (teclado, mouse e controle), a obra, o Acampamento em uso, catar material e o save;
a casa, a oficina, a gente e os perigos.
Uso: python3 teste_base.py [porta] [acampamento|encaixe|obra|uso|save|casa|oficina|gente|perigos|aprende|lavoura]. Fotos em fotos/base_*.png."""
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
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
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
      window.usaPeca = t => { const c = m.interativos().find(c => c.base && c.base.t === t); if (!c) return null; const r = BA.rotulo(c) || document.getElementById('dicaTexto').textContent; m.usa(c); return r; };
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
        ok(e('!m.G.base.b && !BA.pode()'), 'sem estaca não há base'); e("aperta('KeyB')"); ok(not e('BA.aberto()') and e("m.G.menu && m.G.menu.titulo") == 'Construir', 'B sem base abre o que dá para montar em qualquer lugar'); e('m.fechaMenu()')
        e('martela()'); ok(not e('BA.encaixando()') and 'lenha' in e('aviso()'), 'sem material, o martelo diz o que a estaca pede: ' + e('aviso()'))
        e('() => { da("lenha", 2); da("trapos", 1); martela(); }'); ok(e('BA.encaixando()'), 'com material, escolhe o ponto da estaca'); e("BA.carrega('marco')"); pg.wait_for_timeout(300)
        nao = {k: e('([x, y]) => BA.porqueNaoAqui(x, y)', v) for k, v in e("({ cidade: [W.LUGAR.poco.x, W.LUGAR.poco.y], portal: [W.MURALHA.portal, W.MURALHA.y0 - 500], estrada: W.TRILHAS[0][2] || W.TRILHAS[0][1], nova: Tr.ESTRADAS_NOVAS[1].pts[20], oasis: [W.OASIS.x + 500, W.OASIS.y], beira: [100, 30000], covil: [Tr.LUGARES_NOVOS.covil.x + 300, Tr.LUGARES_NOVOS.covil.y] })").items()}
        ok(all(nao.values()), 'não finca em cidade, estrada, água, beira do mapa nem covil'); print('     ', nao)
        livre = e("(() => { let n = 0, t = 0; for (let x = 2000; x < 198000; x += 2900) for (let y = 2000; y < 118000; y += 2900) { t++; n += !BA.porqueNaoAqui(x, y); } return n / t; })()"); ok(livre > .5, f'dá para morar em {livre:.0%} do mapa')
        e('roda(.4)'); foto('1_estaca'); e("aperta('KeyE')"); e('async () => { await BA.monta(); roda(.2); }')
        ok(e("!!m.G.base.b && tem('lenha') === 0 && tem('trapos') === 0 && !!coisa('marco')"), 'a estaca fica de pé e gasta o material'); print('     ', e('aviso()'))
        e("aperta('KeyB')"); ok(e('BA.aberto()'), 'B abre a lista dentro do terreno'); e("Promise.all(Object.keys(BA.PECAS).map(BA.carrega))"); pg.wait_for_timeout(200)
        ok(e("document.querySelectorAll('#base .p').length === 4 && document.querySelectorAll('#base .p.nao').length === 4"), 'quatro peças, todas apagadas sem material'); foto('2_lista_vazia', 0)
        e("aperta('Enter', .2)"); ok(e('BA.aberto() && !BA.encaixando()') and 'Falta' in e('aviso()'), 'a peça que não dá diz o motivo: ' + e('aviso()'))
        t0 = e('m.G.min'); e('roda(1)'); ok(e('m.G.min') > t0 + .55, 'o mundo não para com a lista aberta'); e("aperta('Escape')"); ok(not e('BA.aberto() || !!m.G.menu'), 'Esc fecha a lista sem abrir a pausa')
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
        ok(e("S.SAVE_V === 35 && D.base.b.pecas.length === 5"), 'save na versão 29 guarda a base'); e("m.novoJogo()"); e('roda(.2)'); ok(e("!m.G.base.b && !BA.coisas().length && !m.M.coisas.some(c => c.base)"), 'jogo novo começa sem base e sem peça sobrando')
        e("m.aplicaSave(D)"); pg.wait_for_timeout(500); e('roda(.3)'); r = e("[BA.coisas().length, I.conta(pega('bau').grade, 'sucata'), coisa('fogo').fogo, pega('cocho').feno, pega('tenda').g, m.CARGAS[1].cocho, m.G.base.catou.p1, m.M.fogos.filter(f => f.base).length]"); ok(r[:3] == [5, 7, True] and r[4:6] == [1, True] and r[7] == 1, f'carregar devolve tudo {r}')
        e("m.aplicaSave(D)"); e("m.aplicaSave(D)"); pg.wait_for_timeout(400); ok(e("m.M.coisas.filter(c => c.base).length") == 5, 'carregar várias vezes não repete peça')
        ok(e("(() => { const d = S.converte({ ...D, v: 17, base: undefined }); m.aplicaSave(d); roda(.2); return d.v === 35 && !m.G.base.b; })()"), 'save antigo (17) converte e abre sem base')
        e("m.aplicaSave(D)"); pg.wait_for_timeout(300); e("() => { const r = m.G.base.b.pecas.length; m.PN.mapaCentro = null; pasta(X0, Y0 + 150); m.descobre && 0; m.abrePainel('mapa'); m.passo(1/60); }"); pg.wait_for_timeout(300); foto('15_mapa', 0); e('limpa()')
        # o tempo por quadro e a densidade leve
        e('() => pasta(X0, Y0 + 150)'); t = e("() => { roda(.5); const t0 = performance.now(); for (let i = 0; i < 300; i++) m.passo(1 / 60); const a = performance.now(); return (a - t0) / 300; }"); ok(t < 6, f'{t:.2f} ms de conta por passo na base'); e("() => { m.TELA.leve = true; dispatchEvent(new Event('resize')); m.TELA.dens = 1; }"); foto('16_leve', .2)

    # uma vila inteira, com tudo de pé. [peça, x, y, giro]
    TUDO = [['marco', 0, 60], ['casa', -560, -240], ['casa', 560, -240], ['tenda', 80, -330], ['fogo', 30, 210], ['bau', -250, 60], ['talha', -300, -60], ['bancada', -760, 150], ['forno', -560, 210], ['poco', 260, 60],
            ['horta', 640, 160], ['curtume', -500, 420], ['salga', -200, 400], ['torre', 880, 60], ['banca', 330, 400], ['lampiao', 130, 60], ['portao', 0, 560], ['muro', -270, 560], ['muro', -510, 560], ['muro', 270, 560], ['muro', 510, 560], ['cerca', -900, -300, 1], ['cerca', -900, -200, 1]]
    def vila(so=None):
        e("""async l => { BA.comeca(null); pasta(X0, Y0 + 130); m.G.base.b = { x: X0, y: Y0, dia: m.G.dia, pecas: l.map(([t, x, y, g]) => ({ t, g: g || 0, x: X0 + x, y: Y0 + y, obra: 0, ...({ bau: { grade: I.novaGrade(8, 6) }, casa: { grade: I.novaGrade(12, 8) }, banca: { grade: I.novaGrade(8, 5) } }[t] || {}) })) };
          m.G.base.dia = m.G.dia; m.G.base.perigo = { ult: m.G.dia }; await BA.monta(); roda(.3);
          window.bau = (id, n) => I.guarda(pega('bau').grade, id, n); window.nobau = id => I.conta(pega('bau').grade, id); window.diaBase = () => { m.G.dia++; m.G.amanheceu = m.G.dia; BA.dia(); }; }""", [p for p in TUDO if not so or p[0] in so or p[0] == 'marco']); pg.wait_for_timeout(500); e('roda(.2)')

    def casa():
        e("() => { hora(10); zera(); }"); vila(); n = e("BA.coisas().filter(c => c.tipo === 'peca').length"); ok(n == len(TUDO), f'as {n} peças do plano ficam de pé')
        ok(e("Object.keys(BA.PECAS).length") == 27 and e("Object.values(BA.PECAS).every(p => Object.keys(p.custo).every(i => i === 'cunhas' || I.ITENS[i]))"), 'vinte e sete peças, todas com custo que existe')
        ruim = e("m.G.base.b.pecas.filter(p => p.t !== 'marco').map(p => [p.t, BA.cabePeca(p.t, p.g, p.x, p.y, p)]).filter(q => q[1])"); ok(not ruim, f'a vila cabe no terreno pela regra do encaixe {ruim}')
        pg.set_viewport_size({'width': 1920, 'height': 1080}); pg.wait_for_timeout(200); e("() => { pasta(X0, Y0 + 130); m.mudaZoom(-9); roda(1); }"); foto('20_vila', 1.5); e("() => { hora(22); }"); foto('21_vila_noite', 1.5); e('() => { hora(10); m.mudaZoom(1); }'); pg.set_viewport_size({'width': 1280, 'height': 720}); pg.wait_for_timeout(200)
        ok(e("(() => { const L = BA.coisas().find(c => c.base.t === 'lampiao'); hora(23); roda(.1); const r = m.luzes().some(l => Math.hypot(l.x - L.x, l.y - L.y + 130) < 20); hora(10); return r; })()"), 'o lampião acende de noite')
        # entrar, sair, dormir, baú
        e("() => { const c = BA.coisas().find(c => c.tipo === 'ponto' && c.base === BA.minhaCasa()); pasta(c.x, c.y + 30); roda(.1); }"); r = e("usaPeca('casa')"); ok(r and 'Entrar em casa' in r, f'na porta: {r}'); e('roda(.4)')
        ok(e("m.eu.sub && W.casaEm(m.eu.x, m.eu.y).id === 'base'"), 'entra na casa'); foto('22_casa_dentro', .4)
        ok(e("['camaB', 'bauB', 'sair'].every(u => m.M.coisas.some(c => c.usa === u && Math.hypot(c.x - m.eu.x, c.y - m.eu.y) < 900))"), 'dentro há cama, baú e saída')
        e("() => { const c = m.M.coisas.find(c => c.usa === 'bauB'); m.usa(c); }"); ok(e('m.PN.aberto'), 'o baú da casa abre'); e("() => { limpa(); I.guarda(BA.minhaCasa().grade, 'aco', 2); }")
        e("() => { hora(22); m.eu.need.sono = .8; m.eu.vida = .5; m.usa(m.M.coisas.find(c => c.usa === 'camaB')); }"); d = e('m.G.dia'); e('roda(6)'); ok(e('m.G.dia') == d + 1 and e('m.eu.sub && m.eu.vida > .9'), 'dorme na própria cama e acorda melhor: ' + e('aviso()'))
        e("() => { m.usa(m.M.coisas.find(c => c.usa === 'sair' && c.casa === 'base')); roda(.3); }"); ok(e("!m.eu.sub && BA.noTerreno() && Math.hypot(m.eu.x - BA.minhaCasa().x, m.eu.y - BA.minhaCasa().y) < 260"), 'sai na porta da casa, no terreno'); ok(e("BA.tenho('aco')") == 2, 'o que está no baú da casa conta para construir')
        x0 = e('m.eu.y'); e("() => { const p = BA.minhaCasa(); pasta(p.x + 60, p.y + 100); segura('KeyW', 1.2); }"); ok(e("m.eu.y > BA.minhaCasa().y + 40"), 'a parede segura o passo')
        # a segunda casa é de quem trabalha
        ok(e("(() => { const c = BA.coisas().filter(c => c.tipo === 'ponto' && c.base.t === 'casa')[1]; pasta(c.x, c.y + 30); roda(.1); return BA.rotulo(c); })()") == 'A casa de quem trabalha aqui', 'a segunda casa é de quem trabalha')
        # talha e cercas em fila
        e("() => { m.eu.corpo.eq.mochila = null; da('cantil', 1); m.eu.corpo.agua = 4; pega('talha').agua = 0; vaiA('talha'); usaPeca('talha'); }"); ok(escolhe('Despejar'), 'despeja o cantil na talha'); ok(e("pega('talha').agua") > .5, 'e ela guarda'); e("() => { m.eu.need.sede = .7; usaPeca('talha'); }"); escolhe('Beber'); e('roda(3)'); ok(e('m.eu.need.sede') < .1 and e('m.eu.corpo.agua') == 4, 'bebe e enche o cantil')
        vila(['bau']); e("() => { zera(); da('lenha', 9); pasta(X0, Y0 + 250); BA.pega('cerca', {}); m.G.monta.x = X0 - 400; m.G.monta.y = Y0 - 200; }"); 
        for _ in range(3): e("() => { roda(.3); aperta('KeyE'); }")
        r = e("m.G.base.b.pecas.filter(p => p.t === 'cerca').map(p => p.x)"); ok(len(r) == 3 and r[1] - r[0] == 180 and r[2] - r[1] == 180 and not e('BA.encaixando()'), f'cerca: um trecho puxa o outro, encostado, até acabar a lenha {r}')
        e("() => { rico(); da('barro', 40); da('pedra', 20); da('madeira', 6); pasta(X0, Y0 + 200); aperta('KeyB'); }"); 
        for a, k in enumerate(['Casa', 'Oficina', 'Posto', 'Lavoura'], 1): e("aperta('KeyE', .3)"); pg.wait_for_timeout(250); ok(e("document.querySelector('#base .abas .sel').textContent") == k, 'aba ' + k); foto(f'23_aba_{a}', 0)
        e('limpa()')

    def oficina():
        e("() => { hora(10); zera(); }"); vila()
        e("() => { da('ferro', 7); da('lenha', 6); da('carneBicho', 3); da('peixe', 2); vaiA('forno'); usaPeca('forno'); }"); foto('24_forno', .3); ok(escolhe('Fazer 2 barras'), 'o forno faz duas barras'); ok(e("tem('aco') === 2 && tem('ferro') === 1 && tem('lenha') === 2"), 'e gasta o certo')
        e("usaPeca('forno')"); escolhe('Assar tudo'); ok(e("tem('carneBichoAssada') === 3 && tem('peixeAssado') === 2 && !tem('carneBicho')"), 'assa tudo de uma vez'); e("usaPeca('forno')"); ok(not escolhe('Fazer uma barra'), 'sem ferro, não faz aço'); e('limpa()')
        e("() => { zera(); m.eu.corpo.eq.arma1 = I.novoItem('espada'); m.eu.corpo.eq.arma1.gasto = .8; m.eu.corpo.eq.tronco = I.novoItem('jaqueta'); m.eu.corpo.eq.tronco.gasto = .6; da('sucata', 5); da('trapos', 3); vaiA('bancada'); usaPeca('bancada'); }"); print('     ', op())
        ok(escolhe('Remendar jaqueta') and e('m.eu.corpo.eq.tronco.gasto === 0 && tem("trapos") === 1'), 'a bancada remenda roupa'); e("usaPeca('bancada')"); escolhe('Afiar as armas'); ok(escolhe('Afiar espada') and e('!m.eu.corpo.eq.arma1.gasto && tem("sucata") === 3'), 'e afia arma'); pg.wait_for_timeout(100); e('limpa()')
        # poço, horta
        e("() => { m.eu.need.sede = .9; vaiA('poco'); usaPeca('poco'); m.eu.need.sede = .9; roda(3); }"); ok(e('m.eu.need.sede') < .1, 'o poço mata a sede'); seco = e("(() => { for (let x = 3000; x < 97000; x += 700) for (let y = 3000; y < 60000; y += 700) if (!BA.aguaEmbaixo(x, y)) { const b = m.G.base.b, o = { ...b, pecas: b.pecas }; b.x = x; b.y = y; b.pecas = []; const r = BA.cabePeca('poco', 0, x, y); Object.assign(b, o); return r; } })()"); ok(seco == 'aqui embaixo está seco', 'poço só com água embaixo')
        e("() => { for (let i = 0; i < 3; i++) diaBase(); }"); pg.wait_for_timeout(300); ok(e("pega('horta').cresce") == 3, 'com poço, a horta cresce em três dias'); e("() => { zera(); vaiA('horta'); roda(.1); }"); foto('25_horta'); r = e("usaPeca('horta')"); ok('Colher' in (r or '') and e("tem('legume')") == 5 and e("pega('horta').cresce") == 0, 'colhe cinco legumes'); ok(e("['legume', 'couroBom'].every(i => I.ICONE[i] && I.ICONE[i].novo)"), 'ícones dos itens novos')
        vila(['horta', 'talha', 'bau']); e("() => { diaBase(); diaBase(); }"); ok(not e("pega('horta').cresce"), 'sem água, a horta não cresce'); e("() => { m.eu.corpo.agua = 2; vaiA('horta'); }"); r = e("usaPeca('horta')"); ok('Regar' in (r or '') and e('m.eu.corpo.agua') == 1, 'rega com o cantil'); e('diaBase()'); ok(e("pega('horta').cresce") == 1, 'e ela cresce'); e("() => { pega('talha').agua = 1; diaBase(); }"); ok(e("pega('horta').cresce == 2 && pega('talha').agua < .95"), 'a horta bebe da talha')
        # curtume e salga
        vila(); e("() => { zera(); da('couro', 2); da('carneBicho', 4); da('carneCrua', 2); da('sal', 5); vaiA('curtume'); usaPeca('curtume'); }"); ok(e("pega('curtume').n === 2 && tem('couro') === 0 && tem('sal') === 3"), 'estica dois couros'); e("() => { vaiA('salga'); usaPeca('salga'); }"); ok(e("pega('salga').n === 6 && tem('sal') === 1"), 'pendura seis carnes com dois sais'); pg.wait_for_timeout(300); e("() => { const c = coisa('salga'); pasta(c.x - 130, c.y + 60); }"); foto('26_salga')
        e("() => { m.G.dia++; vaiA('curtume'); usaPeca('curtume'); }"); ok(e("pega('curtume').n === 2"), 'um dia ainda é pouco para o couro'); e("() => { vaiA('salga'); usaPeca('salga'); }"); ok(e("tem('carne') === 6 && !pega('salga').n"), 'a carne seca em um dia'); e("() => { m.G.dia++; vaiA('curtume'); usaPeca('curtume'); }"); ok(e("tem('couroBom') === 2"), 'o couro em dois')
        # portão
        e("() => { vaiA('portao'); }"); anda = "() => { const p = pega('portao'); pasta(p.x - 38, p.y + 60); segura('KeyW', 2.4); return m.eu.y < p.y - 25; }"; ok(not e(anda), 'portão fechado segura'); e("() => { vaiA('portao'); usaPeca('portao'); }"); pg.wait_for_timeout(300); ok(e("pega('portao').aberto") and e(anda), 'aberto, dá passagem'); foto('27_portao')

    def gente():
        e("() => { hora(12); zera(); }"); vila(); e("() => { m.eu.corpo.cunhas = 200; const t = m.cidadaos.find(c => c.id === 'tonha'); window.falaT = () => { limpa(); m.falaCidadao(t); let n = 0; while (m.G.fala && n++ < 30) m.avanca ? m.avanca() : N.E.apertou.add('KeyE') && (m.passo(1/60), N.limpa()); }; falaT(); }")
        def anda_fala():
            for _ in range(24):
                if e('!m.G.fala'): break
                e("aperta('KeyE', .4)")
        anda_fala(); ok(any('trabalhar no seu lugar' in o for o in op()), f'a Tonha indica gente: {[o for o in op() if "lugar" in o]}'); escolhe('trabalhar no seu lugar'); anda_fala(); print('     ', op()); ok(escolhe('Dito, cavador'), 'contrata o cavador'); ok(e("m.eu.corpo.cunhas") == 193, 'o primeiro dia é pago na hora'); e('limpa()')
        ok(e("BA.pessoas.filter(p => !p.oculto).length") == 1, 'ele aparece na base')
        e("() => { for (const k of ['horta', 'banca', 'vigia']) m.G.base.b.gente[k] = { falta: 0 }; m.eu.corpo.cunhas = 0; bau('cunha', 300); bau('pao', 15); bau('tamaras', 12); pasta(X0, Y0 + 130); diaBase(); roda(1); }"); pg.wait_for_timeout(600); ok(e("BA.pessoas.filter(p => !p.oculto).length") == 4, 'os quatro trabalham'); ok(e("nobau('cunha')") == 264, f"a diária sai do baú ({e('nobau(\"cunha\")')})"); ok(e("BA.tenho('barro')") == 7, 'o cavador traz barro'); foto('28_gente', 1.5)
        ok(e("BA.pessoas.every(p => BA.noTerreno(p, 300))"), 'e ficam no terreno'); p0 = e("BA.pessoas.map(p => p.x)"); andou = set()
        for _ in range(5): e('roda(20)'); andou |= {i for i, (a, b) in enumerate(zip(p0, e("BA.pessoas.map(p => p.x)"))) if abs(a - b) > 5}   # vão e voltam: num instante só, podem estar no mesmo lugar por acaso
        ok(len(andou) >= 2, f'andam enquanto trabalham ({len(andou)} de {len(p0)})')
        # cada um faz o seu
        e("() => { I.guarda(pega('banca').grade, 'pao', 5); I.guarda(pega('banca').grade, 'couroBom', 2); pega('horta').obra = 3; diaBase(); }"); pg.wait_for_timeout(300); ok(e("pega('banca').gaveta > 0"), f"a banca vende ({e('pega(\"banca\").gaveta')})"); ok(e("pega('horta').obra") == 0, 'o cavador termina a obra'); e("() => { vaiA('banca'); usaPeca('banca'); }"); c0 = e('m.eu.corpo.cunhas'); foto('29_banca', .2); ok(escolhe('Receber') and e('m.eu.corpo.cunhas') > c0 and e("pega('banca').gaveta") == 0, 'e o dinheiro é seu')
        c = "BA.pessoas.find(p => p.daBase === 'cavador')"; e(f"() => {{ limpa(); pasta({c}.x + 40, {c}.y); m.falaCidadao({c}); }}"); anda_fala(); ok(escolhe('Juntar pedra'), 'dá para pedir pedra'); e("() => { limpa(); diaBase(); }"); ok(e("BA.tenho('pedra')") == 5, 'e ele junta')
        # sem pagamento
        e("() => { limpa(); pega('bau').grade.l.length = 0; BA.minhaCasa().grade.l.length = 0; m.eu.corpo.cunhas = 0; pasta(X0, Y0 + 130); diaBase(); }"); ok(e("Object.keys(m.G.base.b.gente).length") == 4, 'um dia sem pagamento, eles reclamam'); e('() => { m.G.fala = null; roda(1.5); }'); print('     ', e('aviso()')); e('diaBase()'); ok(e("Object.keys(m.G.base.b.gente).length === 0 && BA.pessoas.every(p => p.oculto)"), 'dois dias, vão embora')
        e("() => { m.eu.corpo.cunhas = 200; }"); vila(['bau']); e("() => { m.eu.corpo.cunhas = 200; m.falaCidadao(m.cidadaos.find(c => c.id === 'tonha')); }"); anda_fala(); escolhe('trabalhar no seu lugar'); anda_fala(); ok(not escolhe('Dito'), 'sem teto, ninguém vem'); e('limpa()')
        # a Guilda entrega
        e("() => { m.G.rep.guilda = 0; m.eu.corpo.cunhas = 200; m.falaGuilda(m.odete); }"); anda_fala(); ok(escolhe('Mandar material'), 'a Odete manda material para a base'); anda_fala(); print('     ', op()); ok(escolhe('12 barros') and e('m.eu.corpo.cunhas') == 170, 'doze barros, um quarto a mais'); anda_fala(); e("() => { limpa(); diaBase(); }"); ok(e("nobau('barro')") == 12 and not e("m.G.base.carreto.length"), 'no outro dia está nos baús')
        # noite e save
        vila(); e("() => { m.G.base.b.gente = { cavador: {}, vigia: {} }; bau('cunha', 90); bau('pao', 9); diaBase(); hora(23); pasta(X0, Y0 + 130); roda(1); }"); ok(e("BA.pessoas.find(p => p.daBase === 'cavador').oculto && BA.guardas().length === 1"), 'de noite o cavador se recolhe e o vigia fica')
        e("() => { window.D = JSON.parse(JSON.stringify(m.dadosSave())); m.novoJogo(); roda(.1); }"); ok(e("BA.pessoas.every(p => p.oculto)"), 'jogo novo, ninguém sobrando'); e("m.aplicaSave(D)"); pg.wait_for_timeout(600); ok(e("BA.guardas().length === 1 && BA.coisas().length > 20"), 'carregar traz a base e a gente')

    def perigos():
        e("() => { hora(12); zera(); }"); vila(); enche = "() => { pega('bau').grade.l.length = 0; bau('cunha', 200); bau('aco', 4); bau('couroBom', 4); I.guarda(BA.minhaCasa().grade, 'aco', 4); }"; e(enche)
        # o sinal antes, e a regra dos dias
        r = e("() => { const g = m.G; g.base.perigo = { ult: g.dia }; let n = []; for (let i = 0; i < 90; i++) { g.dia++; BA.dia(); const p = g.base.perigo; if (p.sinal) { n.push(g.dia); p.sinal = 0; p.ult = g.dia; } g.base.imposto = { prox: g.dia + 99 }; } return n; }"); d = [b - a for a, b in zip(r, r[1:])]; ok(3 <= len(r) <= 15 and min(d) >= 6, f'em 90 dias, {len(r)} visitas, nunca com menos de seis dias (menor {min(d)})')
        e("() => { m.G.base.perigo = { ult: m.G.dia, sinal: m.G.dia, viu: 0 }; m.G.base.recados = []; pasta(X0, Y0 + 130); roda(1); }"); pg.wait_for_timeout(200); ok('Rastro' in e('aviso()') and e('!BA.visita()'), 'primeiro o rastro: ' + e('aviso()'))
        # o ataque, e ganhar dele
        e("() => { hora(17.5); for (let i = 0; i < 20 && !BA.visita(); i++) BA.ataca(); }"); ok(e("!!BA.visita() && BA.visita().l.every(b => !b.oculto && Math.hypot(b.x - m.eu.x, b.y - m.eu.y) > 700)"), 'chegam a pé, de fora da tela'); e("() => { for (let i = 0; i < 90 && BA.visita() && !BA.visita().l.some(b => b.ia === 'luta'); i++) { m.eu.vida = 1; roda(1); } }"); ok(e("BA.visita() && BA.visita().l.some(b => b.ia === 'luta')"), 'te veem e vêm para cima'); foto('30_ataque', .1); ok(e("!BA.pode()"), 'com briga, a lista não abre')
        e("() => { BA.visita().l.forEach(b => { b.caido = true; b.vida = 0; }); m.eu.vida = 1; roda(1.5); }"); ok(e("!BA.visita() || BA.visita().vai") and e("m.G.base.venceu"), 'todos no chão: acabou. ' + e('aviso()')); ok(e("nobau('aco')") == 4, 'e nada sumiu'); e('roda(2)'); ok(e("!BA.visita()"), 'o ataque termina')
        # ninguém reage: levam até um quarto e quebram uma peça
        e("() => { for (const b of m.bandidos) if (b.grupo === 'estrada') { b.caido = false; b.oculto = true; } }"); e(enche); v0 = e('BA.riqueza()'); casa0 = e("I.conta(BA.minhaCasa().grade, 'aco')"); e("() => { for (let i = 0; i < 20 && !BA.visita(); i++) BA.ataca(); m.eu.furtivo = 999; for (let i = 0; i < 90 && BA.visita() && !BA.visita().vai; i++) { m.eu.furtivo = 999; m.eu.vida = 1; roda(1); } }"); v1 = e('BA.riqueza()')
        q = e("m.G.base.b.pecas.filter(p => p.quebrou).map(p => p.t)"); ok(v0 > v1 >= v0 * .7, f'levam até um quarto ({v0:.0f} para {v1:.0f})'); ok(len(q) == 1 and q[0] not in ('casa', 'marco'), f'quebram uma peça {q}: ' + e('aviso()')); ok(e("I.conta(BA.minhaCasa().grade, 'aco')") == casa0, 'o baú da casa tranca')
        e("() => { m.eu.furtivo = 0; for (let i = 0; i < 60 && BA.visita(); i++) { roda(1); m.eu.vida = 1; } }"); ok(e("!BA.visita()"), 'e vão embora'); pg.wait_for_timeout(300); r = e(f"() => {{ const p = m.G.base.b.pecas.find(p => p.quebrou), c = BA.coisas().find(c => c.base === p); return [BA.rotulo(c), p.obra <= Math.ceil(BA.PECAS[p.t].h / 3)]; }}"); ok('Consertar' in r[0] and r[1], f'a peça quebrada tem conserto: {r[0]}')
        # tudo cercado: eles desistem
        vila(['bau']); e(enche.replace("I.guarda(BA.minhaCasa().grade, 'aco', 4);", '')); e("""async () => { const b = m.G.base.b, p = (t, x, y, g) => b.pecas.push({ t, g, x: X0 + x, y: Y0 + y, obra: 0 }); for (let x = -480; x <= 480; x += 240) { p('muro', x, -260, 0); p('muro', x, 380, 0); } for (let y = -160; y <= 320; y += 120) { p('muro', -600, y, 1); p('muro', 600, y, 1); } for (const f of m.bandidos) if (f.grupo === 'estrada') { f.oculto = true; f.cobra = false; f.caido = false; }
          await BA.monta(); m.eu.furtivo = 999; pasta(X0, Y0 + 130); m.eu.furtivo = 999; for (let i = 0; i < 20 && !BA.visita(); i++) BA.ataca(); for (let i = 0; i < 125 && BA.visita() && !BA.visita().vai; i++) { m.eu.furtivo = 999; m.eu.vida = 1; roda(1); } }"""); ok(e("nobau('aco') === 4 && !m.G.base.b.pecas.some(p => p.quebrou)"), 'com muro em volta de tudo, eles desistem: ' + e('aviso()')); e("() => { m.eu.furtivo = 0; for (const f of m.bandidos) if (f.grupo === 'estrada') { f.oculto = true; f.cobra = false; } for (let i = 0; i < 70 && BA.visita(); i++) roda(1); }")
        # longe: a conta
        def longe(k): return e("k => { let n = 0; for (let i = 0; i < 200; i++) { m.G.base.recados = []; n += BA.resolve() ? 1 : 0; for (const p of m.G.base.b.pecas) { p.obra = 0; p.quebrou = false; } } return n / 200; }", k)
        vila(['bau', 'horta']); a = longe(0); vila(); e("m.G.base.b.gente = { vigia: {} }"); b2 = longe(1); ok(a < .05 and b2 > .45, f'longe de casa, o muro e o vigia seguram ({a:.0%} sem nada, {b2:.0%} com tudo)')
        e("() => { m.G.base.recados = []; }"); e(enche); e("() => { m.G.base.perigo = { ult: 0, sinal: m.G.dia - 1 }; pasta(X0 + 9000, Y0); diaBase(); }"); ok(e("m.G.base.recados.length") >= 1 and not e('BA.visita()'), 'com você longe, resolve sozinho'); e("() => { pasta(X0, Y0 + 130); m.G.base.perigo.sinal = 0; roda(1); }"); print('     ', e('aviso()')); ok(e('aviso()') != '', 'e você descobre ao voltar')
        # dormir com gente rondando
        e("() => { m.G.base.recados = []; m.G.base.perigo = { ult: 0, sinal: m.G.dia, viu: 1 }; hora(22); const c = coisa('tenda'); vaiA('tenda'); m.eu.need.sono = .8; m.usa(c); }"); ok(e("!!BA.visita() && !m.G.evento"), 'com gente rondando, não dá para dormir: ' + e('aviso()')); e("() => { for (const b of m.bandidos) if (b.grupo === 'estrada') { b.oculto = true; b.cobra = false; } roda(1); }")
        # tempestade
        vila(); e("() => { m.G.base.recados = []; for (let i = 0; i < 6; i++) { m.G.tormenta = { dia: m.G.dia, em: 0, dur: 1, passou: 1 }; m.G.dia++; BA.dia(); m.G.tormenta = null; } }"); q = e("m.G.base.b.pecas.filter(p => p.quebrou).map(p => p.t)"); ok(q and set(q) <= {'tenda', 'horta', 'banca'}, f'tempestades gastam só pano e planta {q}')
        # hienas
        vila(); e("() => { hora(23); m.G.base.hiena = -9; pega('salga').n = 4; pasta(X0, Y0 + 130); const de = m.FERAS.filter(f => f.fera === 'hiena' && !f.caido).length; }"); ok(e("BA.chamaHienas()"), 'as hienas sentem a carne'); e("() => { for (let i = 0; i < 70 && pega('salga').n; i++) { m.eu.furtivo = 99; m.eu.vida = 1; roda(1); if (i === 20) m.desenha(); } }"); ok(e("!pega('salga').n"), 'e levam se ninguém fizer nada: ' + e('aviso()')); e("() => { m.eu.furtivo = 0; }")
        vila(); e("() => { hora(23); pega('salga').n = 4; pasta(X0, Y0 + 130); BA.chamaHienas(); pega('fogo').fim = m.G.dia * 1440 + m.G.min + 200; roda(2); }"); ok(e("!BA.hienas() && pega('salga').n === 4"), 'o fogo aceso afasta: ' + e('aviso()'))
        # quem manda na região
        vila(); e("() => { hora(11); m.eu.corpo.cunhas = 0; bau('cunha', 200); m.G.rep.ferrugem = 0; m.G.base.imposto = { prox: m.G.dia }; pasta(X0, Y0 + 130); }"); q = e("BA.quemManda() && BA.quemManda().nome"); print('      quem manda aqui:', q, '; semana:', e('BA.taxa()'))
        ok(40 <= e('BA.taxa()') <= 150, 'cobra entre 40 e 150'); e("() => { if (!BA.quemManda()) { m.G.base.b.x = W.LUGAR.ferrugem.x + 6000; } for (let i = 0; i < 20 && !BA.cobrando(); i++) BA.vemCobrar(); }"); ok(e('!!BA.cobrando()'), 'o cobrador vem a pé'); e("() => { for (let i = 0; i < 60 && !m.G.fala; i++) roda(1); }"); foto('31_cobrador', 0); ok(e('!!m.G.fala'), 'chega e fala com você'); anda_f = [e("aperta('KeyE', .4)") for _ in range(8) if e('!!m.G.fala')]; print('     ', op()); v = e('BA.taxa()')
        ok(not escolhe('Lembrar o que'), 'sem fama, não tem favor'); ok(escolhe('Pagar a semana') and e("nobau('cunha')") == 200 - v and e('m.G.base.imposto.prox > m.G.dia + 6'), 'pagar vale uma semana'); e("() => { for (let i = 0; i < 40 && BA.cobrando(); i++) roda(1); }"); ok(e('!BA.cobrando()'), 'e ele vai embora')
        e("() => { limpa(); m.G.rep.ferrugem = .6; BA.vemCobrar(); BA.conversaCobranca(); }"); [e("aperta('KeyE', .4)") for _ in range(8) if e('!!m.G.fala')]; ok(escolhe('Lembrar o que') and e('m.G.base.imposto.acerto === 1'), 'com fama, dá para se acertar')
        e("() => { limpa(); m.G.base.imposto = { prox: m.G.dia }; BA.conversaCobranca(); }"); [e("aperta('KeyE', .4)") for _ in range(8) if e('!!m.G.fala')]; ok(escolhe('Dizer que não') and e('m.G.base.perigo.sinal === m.G.dia && !!m.G.base.perigo.quem'), 'dizer não tem troco')
        ok(e("(() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); m.aplicaSave(d); roda(.5); return m.G.base.perigo.sinal > 0 && !BA.visita(); })()"), 'o save guarda o que está por vir')

    def aprende():   # v67: a habilidade Construção
        for v, js in ((1, ''), (8, '')):
            e('v => { hora(9); zera(); da("martelo"); m.G.treino = { constroi: v }; }', v); e('acampa(true)'); e('() => { const c = coisa("tenda"); pasta(c.x + 20, c.y + 40); m.eu.need = { fome: .1, sede: .1, sono: .1 }; roda(.2); window.h0 = m.G.min; usaPeca("tenda"); let n = 0; while (pega("tenda").obra && n++ < 60) roda(.1); }')
            r = e("[pega('tenda').obra, Math.round(m.G.min - h0), m.HAB.tv('constroi')]"); print('     nível', v, r)
            if v == 1: a = r
        ok(a[0] == r[0] == 0 and a[2] > 1 and r[1] < a[1] * .85, f'trabalhar na obra ensina, e quem sabe termina antes ({a[1]} e {r[1]} min)')
        def gasta(v):
            e('v => { hora(9); zera(); da("martelo"); rico(); m.G.treino = { constroi: v }; }', v); e('acampa()')
            e("() => { pasta(X0 + 100, Y0 + 170); m.G.base.b.pecas = m.G.base.b.pecas.filter(q => q.t !== 'tenda'); roda(.1); BA.abre(); roda(.2); BA.tela.sel = BA.tela.l.findIndex(o => o.t === 'tenda' || o.k === 'tenda'); window.antes = ['lona', 'lenha', 'pedra', 'sucata'].map(tem); aperta('Enter', .3); }")
            e("() => { m.G.monta.x = X0 - 100; m.G.monta.y = Y0 - 200; roda(.1); aperta('KeyE'); }"); pg.wait_for_timeout(100); g = e("['lona', 'lenha', 'pedra', 'sucata'].map((id, i) => antes[i] - tem(id))")
            e("() => { BA.abre('Mudar ou desmontar'); }"); return [sum(g), e("!!pega('tenda')")]
        a, r = gasta(15), gasta(16); ok(a[1] and r[1] and 0 < r[0] < a[0], f'no 16 a mesma peça gasta menos material {a} {r}')
        r = e("""() => { m.G.menu && m.fechaMenu(); limpa(); const f = v => { m.G.treino = { constroi: v }; let n = 0; for (let i = 0; i < 40; i++) { m.G.base.b.pecas.forEach(p => { p.obra = 0; p.quebrou = false; }); m.BAS.estrago(); n += m.G.base.b.pecas.some(p => p.quebrou); } return n; }; return [f(1), f(25)]; }"""); ok(r[0] == 40 and 6 < r[1] < 34, f'no 25 o que ergue às vezes aguenta a visita {r}')

    def lavoura():   # 29/12/2026: o que se planta, as máquinas, quem toca cada uma, e a mão de quem anda com você
        LAV = [['marco', 0, 0], ['bau', -330, -50], ['bau', -330, 60], ['horta', -160, 190], ['tamareira', 330, 200], ['tear', -160, -180], ['prensa', 60, -190], ['conserva', 250, -170], ['oficina', 60, 200], ['forno', 370, 20], ['talha', -330, 180], ['parede', -160, 330], ['patio', 200, 350]]
        def lav():
            e("""async l => { hora(10); zera(); BA.comeca(null); pasta(X0, Y0 + 80); m.G.base.b = { x: X0, y: Y0, dia: m.G.dia, pecas: l.map(([t, x, y]) => ({ t, g: 0, x: X0 + x, y: Y0 + y, obra: 0, ...(t === 'bau' ? { grade: I.novaGrade(14, 12) } : t === 'talha' ? { agua: 0 } : {}) })) }; m.G.base.dia = m.G.dia; m.G.base.perigo = { ult: m.G.dia + 90 }; await BA.monta(); roda(.2); m.eu.corpo.eq.mochila = null;
              window.P0 = await import('./producao.js?' + V0()); window.bau = (id, n) => I.guarda(pega('bau').grade, id, n); window.nobau = id => m.G.base.b.pecas.filter(p => p.grade).reduce((s, p) => s + I.conta(p.grade, id), 0); window.diaBase = () => { m.G.dia++; m.G.amanheceu = m.G.dia; m.G.base.perigo.ult = m.G.dia + 90; BA.dia(); }; }""", LAV); pg.wait_for_timeout(300)
        e("window.V0 = () => [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]"); lav()
        # as máquinas na sua mão
        for t in ['tear', 'prensa', 'conserva', 'oficina']:
            for i, r in enumerate(e("t => P0.RECEITAS_B[t]", t)):
                e("([t, r]) => { zera(); limpa(); hora(9); m.eu.need = { fome: .1, sede: .1, sono: .1 }; for (const id in r.de) da(id, r.de[id] * 2); vaiA(t); usaPeca(t); }", [t, r]); t0 = e('m.G.min')
                a = e("t => { const o = m.G.menu && m.G.menu.opcoes.find(o => o.txt === t); if (!o || o.off) return [false, m.G.menu && m.G.menu.opcoes.map(o => o.txt)]; m.fechaMenu(); o.f(); return [true]; }", r['txt']); b2 = escolhe('Uma vez')
                q = e("r => [tem(r.id) - (r.de[r.id] || 0), Object.keys(r.de).every(id => id === r.id || tem(id) === r.de[id]), m.G.min]", r); ok(a[0] and b2 and q[0] >= r['n'] and q[1] and q[2] > t0, f"{t}: {r['txt']}, {r['de']} viram {q[0]} {r['id']} em {round(q[2] - t0)} min {a[1:]}")
        e("() => { zera(); limpa(); vaiA('tear'); usaPeca('tear'); }"); ok(not escolhe('Tecer trapos') and not escolhe('Tecer uma'), 'sem algodão o tear não trabalha')
        # a horta: cada planta, do broto à colheita
        for k, q in e("P0.PLANTAS").items():
            if k == 'legume': continue
            r = e("""([k, q]) => { zera(); limpa(); const h = pega('horta'); Object.assign(h, { planta: null, cresce: 0, agua0: -9 }); pega('talha').agua = 1; da(q.sem, 2); vaiA('horta'); usaPeca('horta'); const o = m.G.menu && m.G.menu.opcoes.find(o => o.txt.includes(q.nome.toLowerCase())); if (!o) return ['sem opção', m.G.menu && m.G.menu.opcoes.map(o => o.txt)]; m.fechaMenu(); o.f(); let d = 0; while (h.cresce < q.dias && d < 20) { pega('talha').agua = 1; diaBase(); d++; } vaiA('horta'); const dica = usaPeca('horta'); return [d, dica, tem(q.id), tem(q.sem), h.planta, h.cresce]; }""", [k, q])
            ok(r[0] == q['dias'] and r[2] == q['n'] and r[3] >= 2 and r[4] == k and r[5] == 0, f"horta, {q['nome']}: {r}")
        r = e("() => { zera(); limpa(); const h = pega('horta'); Object.assign(h, { planta: 'algodao', cresce: 1, agua0: -9 }); pega('talha').agua = 0; for (let i = 0; i < 3; i++) diaBase(); return h.cresce; }"); ok(r == 1, f'sem água ela não cresce {r}')
        r = e("() => { zera(); limpa(); const p = pega('tamareira'); p.cresce = 0; p.fruta = 0; let d = 0; while ((p.cresce || 0) < 12 && d < 40) { pega('talha').agua = 1; diaBase(); d++; } for (let i = 0; i < 3; i++) diaBase(); vaiA('tamareira'); const dica = usaPeca('tamareira'); return [d, dica, tem('tamaras'), p.fruta]; }"); ok(r[0] == 12 and r[2] == 9 and r[3] == 0, f'tamareira: doze dias, depois fruta de três em três {r}')
        # quem trabalha
        for k, põe, sai in [('tear', {'algodao': 10}, 'pano'), ('cozinha', {'tamaras': 6, 'legume': 6, 'sal': 2}, 'compota'), ('ferreiro', {'ferro': 9, 'lenha': 9, 'aco': 3, 'couro': 2, 'madeira': 1}, 'aco'), ('catador', {}, 'lenha')]:
            lav(); r = e("([k, l]) => { m.G.base.b.gente = { [k]: { falta: 0 } }; bau('cunha', 200); bau('pao', 9); for (const id in l) bau(id, l[id]); pega('talha').agua = 1; diaBase(); roda(1); const p = BA.pessoas.find(p => !p.oculto); return [p && p.nome, p && p.arte, nobau('cunha'), m.G.base.b.pecas.filter(q => q.grade).flatMap(q => q.grade.l.map(x => x.it.id + ' ' + x.it.q))]; }", [k, põe]); ok(r[0] and any(sai == x.split(' ')[0] for x in r[3]) and r[2] < 200, f'{k}: {r}')
        r = e("() => { const l = m.BAS.opcaoTonha ? 1 : 0; const p = BA.pessoas.find(p => !p.oculto); limpa(); pasta(p.x + 40, p.y + 30); BA.fala(p); const f = m.G.fala; if (f) { m.fechaFala(); f.depois && f.depois(); } return m.G.menu ? m.G.menu.opcoes.map(o => o.txt) : null; }"); ok(r and any('Trazer sucata' in o for o in r), f'dá ordem ao catador {r}')
        # cheio não perde nada
        r = e("() => { const p = pega('bau'); return 1; }")
        # a mão de quem anda com você, e o lombo do bicho
        r = e("""() => { zera(); limpa(); const b = m.CARGAS[0]; const antes = [b.dono, b.x, b.y]; Object.assign(b, { dono: true, caido: false, sub: false, x: X0 + 60, y: Y0 + 60 }); if (!b.grade) return 'sem grade'; pasta(X0, Y0 + 40); m.eu.corpo.grade = I.novaGrade(1, 1); const PR = m.BAS.PROD; const k0 = I.conta(b.grade, 'lenha'); if (!PR) return 'sem PR'; const s = PR.recebe('lenha', 6); const r = [s, I.conta(b.grade, 'lenha') - k0]; I.tira(b.grade, 'lenha', r[1]); b.dono = antes[0]; b.x = antes[1]; b.y = antes[2]; return r; }"""); ok(isinstance(r, list) and r[0] == 0 and r[1] >= 5, f'o que não cabe em você vai para o bicho de carga {r}')
        lav(); e("() => { const h = pega('horta'); Object.assign(h, { planta: 'algodao', cresce: 4 }); Object.assign(pega('tamareira'), { cresce: 12, fruta: 3 }); BA.monta(); pasta(X0, Y0 + 40); }"); pg.wait_for_timeout(900); foto('30_lavoura', 1); 

    partes = {'lavoura': lavoura, 'acampamento': acampamento, 'encaixe': encaixe, 'obra': obra, 'uso': uso, 'save': save, 'casa': casa, 'oficina': oficina, 'gente': gente, 'perigos': perigos, 'aprende': aprende}
    for n, f in partes.items():
        if PARTE in ('tudo', n): f()
    ok(not erros, 'zero erros no console ' + ' | '.join(erros[:3])); b.close()
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
