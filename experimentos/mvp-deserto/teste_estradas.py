"""Teste das Estradas (v54): rotas, caravanas, escolta, assalto, destroços, preço, fama com sete grupos, patrulhas e save.
    python3 -m http.server 8000
    python3 experimentos/mvp-deserto/teste_estradas.py
"""
import os
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, 'prints')
os.makedirs(FOTOS, exist_ok=True)
URL = os.environ.get('URL', 'http://localhost:8000/experimentos/mvp-deserto/')
CHROME = '/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None
falhas = 0


def ok(c, m):
    global falhas
    print(('OK   ' if c else 'FALHA ') + m, flush=True)
    falhas += (not c)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and erros.append(m.text))
    pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.add_init_script('localStorage.clear()')
    pg.goto(URL)
    pg.wait_for_function('window.__mvp', timeout=90000)
    e, esp = pg.evaluate, pg.wait_for_timeout

    def novo(raca):   # começa um jogo novo pelo save (sem passar pela abertura)
        e("r=>{const m=__mvp,d=m.dadosSave(); d.eu.raca=r; d.fendas={conf:0}; d.mercado={}; d.q={...d.q,escamados:0}; m.aplicaSave(d); m.G.modo='jogo'; m.G.min=600; document.getElementById('inicio').classList.remove('on')}", raca)
        esp(200)

    def vai(x, y, h=None, sub=0):
        e("([x,y,h,s])=>{const m=__mvp; Object.assign(m.eu,{x,y,sub:!!s,vx:0,vy:0,vida:1,estado:'livre',acao:null}); m.eu.need={fome:.2,sede:.2,sono:.2}; if(h!=null)m.G.min=h*60; m.cam.x=x-640; m.cam.y=y-360}", [x, y, h, sub]); esp(200)

    def tecla(k, t=150):
        pg.keyboard.press(k); esp(t)

    dica = lambda: e("document.getElementById('dica').classList.contains('on') ? document.getElementById('dicaTexto').textContent : ''")
    opcoes = lambda: e("[...document.querySelectorAll('#menuOpcoes button span')].map(s=>s.textContent)")

    def fala_ate_menu():
        dito = []
        for _ in range(24):
            if not e("!!__mvp.G.fala"): break
            t = e("__mvp.G.fala.linhas[__mvp.G.fala.i]")
            if t not in dito: dito.append(t)
            tecla('KeyE', 120)
        return ' '.join(dito)

    def escolhe(ini):
        i = next(k for k, t in enumerate(opcoes()) if t.startswith(ini))
        e(f"document.querySelectorAll('#menuOpcoes button')[{i}].click()"); esp(250)

    def fecha():
        for _ in range(8):
            if not e("!!(__mvp.G.menu||__mvp.PN.aberto||__mvp.G.fala)"): break
            tecla('Escape', 250)
        ok(not e("!!(__mvp.G.menu||__mvp.PN.aberto)"), 'as telas fecham') if e("!!(__mvp.G.menu||__mvp.PN.aberto)") else None

    for _ in range(10):   # entra pelo menu de verdade
        if e("__mvp.G.modo") == 'jogo': break
        tecla('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter', 700)
    ok(e("__mvp.G.modo") == 'jogo', 'o jogo começa')
    foto = lambda n: pg.screenshot(path=os.path.join(FOTOS, 'estradas_' + n + '.png'))
    # anda o mundo depressa, sem depender dos quadros da tela
    corre = lambda s: e(f"for (let i = 0; i < {int(s * 60)}; i++) __mvp.passo(1 / 60)")
    novo('humano')
    e("__mvp.G.torm = 0; __mvp.G.tormenta = null; __mvp.G.min = 9 * 60; window.R0 = Math.random")

    # ---------- as rotas ----------
    ok(e("__mvp.EST.ROTAS.length") == 3, 'três rotas de caravana')
    ok(e("__mvp.EST.ROTAS.every(r => r.paradas.length === 3)"), 'cada rota tem três paradas')
    ok(e("(A => __mvp.EST.ROTAS.every(r => { for (let s = 0; s < r.L[r.L.length - 1]; s += 60) { const q = __mvp.EST.pontoDaRota(r, s); if (Math.hypot(q.x - A.x, q.y - A.y) < 1300) return false; } return true; }))(__mvp.LUGAR.acampamento)"), 'a estrada passa longe do acampamento dos bandidos')
    ok(e("__mvp.M.coisas.filter(c => c.nome === 'estaca_guilda').length") > 20, 'estacas da Guilda na beira da estrada')
    ok(e("__mvp.M.coisas.filter(c => c.nome === 'ossos_bicho').length") > 5, 'ossadas de bicho de carga na estrada')
    ok(e("Object.keys(__mvp.G.rep).length") == 7 and e("__mvp.fama().length") == 7, 'sete grupos na fama')

    # ---------- longe de você, a caravana anda ----------
    s0 = e("__mvp.G.estradas.car.map(c => c.s)")
    corre(20)
    s1 = e("__mvp.G.estradas.car.map(c => c.s)")
    ok(all(abs(a - b) > 800 for a, b in zip(s0, s1)), 'as três caravanas andam sem você ver')
    ok(e("__mvp.EST.CARA.every(c => c.mestre.oculto)"), 'longe, ninguém é desenhado')

    # ---------- perto, vira gente ----------
    perto = """k => { const E = __mvp.EST, c = E.CARA[k], s = E.est(c); s.calmo = 1e9; const p = E.pontoDaRota(c.rota, s.s); Object.assign(__mvp.eu, { x: p.x - 60, y: p.y + 190, sub: false }); __mvp.cam.x = p.x - 600; __mvp.cam.y = p.y - 300; __mvp.passo(1/60); }"""
    e(f"({perto})(0)")
    ok(e("(c => !c.mestre.oculto && c.carr.every(p => !p.oculto) && !c.bicho.oculto && __mvp.EST.vivos(c).length === 2)(__mvp.EST.CARA[0])"), 'perto: mestre, carregadores, bicho e dois de escolta')
    corre(4)
    ok(e("(c => c.esc.every(b => Math.hypot(b.x - c.mestre.x, b.y - c.mestre.y) < 320))(__mvp.EST.CARA[0])"), 'a escolta acompanha a caravana')
    ok(e("(c => { const p = __mvp.EST.pontoDaRota(c.rota, __mvp.EST.est(c).s); return Math.hypot(p.x - c.mestre.x, p.y - c.mestre.y) < 160 })(__mvp.EST.CARA[0])"), 'o mestre segue a estrada')
    e("(c => { const m = c.mestre; __mvp.eu.x = m.x + 70; __mvp.eu.y = m.y + 150; __mvp.cam.x = m.x - 640; __mvp.cam.y = m.y - 260 })(__mvp.EST.CARA[0])"); esp(700); foto('caravana')

    # ---------- conversa e escolta ----------
    e(f"({perto})(0)")
    e("__mvp.falaCidadao(__mvp.EST.CARA[0].mestre)"); esp(200)
    ok('Caravana da Guilda' in fala_ate_menu(), 'o mestre diz para onde vai')
    ok(any('Posso ir junto' in o for o in opcoes()), 'dá para pedir para ir junto')
    esp(200); foto('conversa')
    escolhe('Posso ir junto'); fala_ate_menu(); fecha()
    ok(e("!!__mvp.G.estradas.car[0].com"), 'andando junto, sem contrato')
    ok(e("!document.getElementById('aviso').textContent.includes('tarefa')"), 'nenhum aviso de tarefa')
    cunhas, g0 = e("__mvp.eu.corpo.cunhas"), e("__mvp.G.rep.guilda")
    e("""() => { const E = __mvp.EST, c = E.CARA[0], s = E.est(c), a = E.proxima(c); s.com.s0 = a.s - s.dir * 6000; s.s = a.s - s.dir * 30; for (const p of [c.mestre, ...c.carr, c.bicho]) { const q = E.pontoDaRota(c.rota, s.s); p.x = q.x; p.y = q.y; } __mvp.eu.x = c.mestre.x + 90; __mvp.eu.y = c.mestre.y + 90; __mvp.G.min = 12 * 60; }""")
    corre(2)
    ok(e("__mvp.eu.corpo.cunhas") > cunhas and e("__mvp.G.rep.guilda") > g0, 'chegou inteira: cunhas e fama com a Guilda')
    ok(e("__mvp.G.estradas.car[0].com") is None and e("__mvp.G.estradas.car[0].est") == 'parada', 'a viagem junto termina na parada')
    ok(e("Object.keys(__mvp.G.estradas.barato).length") > 0, 'a chegada baixa preço nas lojas')

    # ---------- preço e falta ----------
    k = e("Object.keys(__mvp.G.estradas.barato)[0].split(':')")
    ok(e(f"__mvp.EST.precoEstrada('{k[0]}','{k[1]}')") < 1, 'mercadoria da caravana mais barata')
    e("""() => { const E = __mvp.EST, c = E.CARA[1], s = E.est(c); s.s = 9000; s.dir = 1; s.est = 'anda'; const p = E.pontoDaRota(c.rota, s.s); E.perde(c, __mvp.G.dia * 1440 + __mvp.G.min, p.x, p.y); }""")
    ok(e("__mvp.EST.falta('fendas','moringa')") and e("!__mvp.G.lojas.fendas.grade.l.some(x => x.it.id === 'moringa')"), 'caravana perdida: falta mercadoria onde ela ia chegar')
    e("__mvp.abasteceLojas(true)")
    ok(e("!__mvp.G.lojas.fendas.grade.l.some(x => x.it.id === 'moringa')"), 'e a loja não repõe enquanto falta')
    ok(e("__mvp.EST.precoEstrada('fendas','moringa')") > 1, 'e quem tiver para vender ganha mais')
    ok('não chegou' in e("__mvp.EST.boatoEstrada().join(' ')"), 'o bar comenta')
    e("for (let i = 0; i < 24; i++) { __mvp.G.estradas.car.forEach(c => { c.calmo = 1e12 }); __mvp.passaTempo(183) }")   # sem assalto sorteado no meio (a volta zera o sossego, por isso a cada passo)
    ok(e("!__mvp.EST.falta('fendas','moringa')") and e("__mvp.G.estradas.car[1].est") != 'perdida', 'dias depois, a caravana volta e a falta acaba')

    # ---------- noite: acampam ----------
    e("__mvp.G.min = 12 * 60"); e("(c => { c.est = 'anda'; c.s = 5000; c.acampa = null; c.g = 2; c.f = 3 })(__mvp.G.estradas.car[2])")
    e(f"({perto})(2)"); e("__mvp.G.min = 21 * 60"); corre(8)
    ok(e("!!__mvp.G.estradas.car[2].acampa"), 'de noite, acampam')
    e("(a => { __mvp.eu.x = a.x - 60; __mvp.eu.y = a.y + 150; __mvp.cam.x = a.x - 640; __mvp.cam.y = a.y - 360 })(__mvp.G.estradas.car[2].acampa)"); corre(3)
    esp(500); foto('acampamento')
    e("__mvp.falaCidadao(__mvp.EST.CARA[2].mestre)"); esp(150); fala_ate_menu()
    ok(any('Dormir perto do fogo' in o for o in opcoes()), 'dá para dormir perto do fogo'); fecha()
    e("__mvp.passaTempo(600)"); corre(1)
    ok(e("__mvp.G.estradas.car[2].est") != 'acampa', 'de manhã, seguem viagem')

    # ---------- bandidos na estrada ----------
    e("__mvp.G.min = 10 * 60; (c => { c.est = 'anda'; c.s = 5000; c.acampa = null; c.g = 2; c.f = 3 })(__mvp.G.estradas.car[2])")
    e(f"({perto})(2)"); e("__mvp.EST.ataca(__mvp.EST.CARA[2])")
    ok(e("__mvp.EST.ladroes.every(b => !b.oculto && !b.caido)"), 'assaltantes aparecem na estrada')
    e("const m = __mvp.EST.CARA[2].mestre, l = __mvp.EST.ladroes[0], d = Math.hypot(m.x - l.x, m.y - l.y); __mvp.eu.x = m.x + (m.x - l.x) / d * 420; __mvp.eu.y = m.y + (m.y - l.y) / d * 420; __mvp.eu.ifr = 999; __mvp.eu.vida = 1; __mvp.EST.ladroes.forEach(b => { b.vidaMax = 30 })"); [corre(1) for _ in range(10) if not e("__mvp.EST.CARA[2].esc.some(b => b.alvoLuta)")]; mirou = e("__mvp.EST.CARA[2].esc.some(b => b.alvoLuta)"); esp(200); foto('ataque')
    ok(mirou or e("__mvp.EST.ladroes.some(b => b.caido)"), 'a escolta defende a caravana')
    ok(e("__mvp.EST.CARA[2].esc.every(b => !b.irritado)"), 'e não se vira contra você')
    ok(e("__mvp.EST.ladroes.some(b => !b.caido)"), 'a briga dura')
    e("__mvp.eu.ifr = 0")
    g0 = e("__mvp.G.rep.guilda")
    e("for (const b of __mvp.EST.ladroes) if (!b.caido) { b.vida = 0.01; __mvp.derruba(b, __mvp.eu) }"); corre(1)
    ok(e("__mvp.G.estradas.car[2].est") == 'anda' and e("__mvp.G.rep.guilda") > g0, 'ajudou: a Guilda agradece e a caravana segue')

    # quem foge corre para longe da caravana e some
    e("__mvp.eu.vida = 1; __mvp.G.min = 10 * 60; for (const b of __mvp.EST.CARA[2].esc) if (!b.caido) b.vida = 1; __mvp.EST.ataca(__mvp.EST.CARA[2]); __mvp.EST.est(__mvp.EST.CARA[2]).briga = 95"); corre(0.1)
    d0 = e("Math.min(...__mvp.EST.ladroes.map(b => Math.hypot(b.x - __mvp.EST.CARA[2].mestre.x, b.y - __mvp.EST.CARA[2].mestre.y)))"); corre(3)
    ok(e("Math.min(...__mvp.EST.ladroes.filter(b => !b.oculto).map(b => Math.hypot(b.x - __mvp.EST.CARA[2].mestre.x, b.y - __mvp.EST.CARA[2].mestre.y)), 1e9)") > d0 + 100, 'assaltante que desiste corre para longe')
    e("__mvp.eu.vida = 1"); corre(12)
    ok(e("__mvp.EST.ladroes.every(b => b.oculto || b.caido)") and e("__mvp.G.estradas.car[2].est") == 'anda', 'some, e a caravana segue')

    # ---------- assalto ----------
    e("__mvp.eu.vida = 1; __mvp.EST.CARA[2].esc.forEach(b => { b.vida = 1 })"); e(f"({perto})(2)")
    e("__mvp.EST.agrediu(__mvp.EST.CARA[2].esc.find(b => !b.oculto))"); corre(0.5)
    ok(e("__mvp.G.estradas.car[2].est") == 'assalto' and e("__mvp.EST.vivos(__mvp.EST.CARA[2]).every(b => b.irritado && b.ia === 'luta')"), 'atacou a caravana: a escolta parte para cima')
    g0 = e("__mvp.G.rep.guilda")
    e("__mvp.eu.vida = 1; for (const b of __mvp.EST.vivos(__mvp.EST.CARA[2])) __mvp.derruba(b, __mvp.eu)"); corre(0.3)
    ok(e("__mvp.G.noChao.filter(c => c.id === 'fardo').length") >= 1, 'sem escolta, largam os fardos no chão')
    ok(e("__mvp.G.estradas.car[2].est") == 'perdida', 'a caravana assaltada não chega')
    ok(e("__mvp.G.rep.guilda") == g0, 'na hora ninguém sabe')
    esp(200); foto('assalto')
    e("__mvp.eu.vida = 1; __mvp.passaTempo(90)"); corre(0.2)
    ok(e("__mvp.G.rep.guilda") < g0 - 0.3, 'quem escapou conta: a fama cai')
    ok(e("__mvp.EST.CARA[2].carr.every(p => p.oculto)"), 'os que fugiram somem')

    # ---------- o fardo é contrabando ----------
    ok(e("__mvp.ITENS.fardo.ilegal === true"), 'o fardo é mercadoria roubada: só compra quem não pergunta')
    e("__mvp.G.rep.guilda = 0; __mvp.eu.corpo.grade.l = []; __mvp.guarda(__mvp.eu.corpo.grade, 'fardo', 1)")
    e("__mvp.falaGuilda(__mvp.odete)"); esp(150); fala_ate_menu()
    escolhe('Devolver'); fala_ate_menu(); fecha()
    ok(e("__mvp.conta(__mvp.eu.corpo.grade, 'fardo')") == 0 and e("__mvp.G.rep.guilda") > 0, 'devolver o fardo na Guilda melhora a fama')
    e("__mvp.G.rep.guilda = -0.8; __mvp.falaGuilda(__mvp.odete)"); esp(150)
    ok('não compra' in fala_ate_menu(), 'odiado pela Guilda: a Odete não vende'); fecha()
    e("__mvp.G.rep.guilda = 0")

    # dia sem arma nenhuma na loja de armas: o jogo não pode quebrar ao amanhecer
    r = e("""() => { const m = __mvp, v = {}; let n = 0; for (const k in m.LOJAS) { v[k] = m.LOJAS[k].vende; m.LOJAS[k].vende = v[k].filter(i => m.ITENS[i].tipo !== 'arma'); }
      try { for (let i = 0; i < 20; i++) { m.abasteceLojas(); n++; } } catch (x) { n = String(x); } for (const k in v) m.LOJAS[k].vende = v[k]; m.abasteceLojas(true); return n; }""")
    ok(r == 20, f'loja de armas sem nenhuma arma no dia não quebra o jogo {r}')
    # a bolsa espalhada se arruma sozinha antes de dizer que não cabe (revisão geral)
    r = e("""() => { const m = __mvp, it = id => m.novoItem(id), g = { ...m.eu.corpo.grade, gw: 4, gh: 2 };
      g.l = [{ it: it('pao'), x: 1, y: 0 }, { it: it('trapos'), x: 2, y: 1 }]; const a = m.guarda(g, 'ferramentas', 1);
      const cel = new Set(); let bate = false; for (const e of g.l) { const d = m.ITENS[e.it.id]; for (let i = 0; i < d.w; i++) for (let j = 0; j < d.h; j++) { const k = (e.x + i) + ',' + (e.y + j); if (cel.has(k) || e.x + i > 3 || e.y + j > 1) bate = true; cel.add(k); } }
      const n = g.l.length, pos = JSON.stringify(g.l), b = m.guarda(g, 'fardo', 1); return [a, n, bate, b, pos === JSON.stringify(g.l)]; }""")
    gir = e("""() => { const m = __mvp, g = { ...m.eu.corpo.grade, gw: 4, gh: 2 }, f = m.novoItem('kitReparo'); f.gira = true; g.l = [{ it: f, x: 0, y: 0 }, { it: m.novoItem('pao'), x: 2, y: 0 }]; const q = m.guarda(g, 'placas', 1); return [q, f.gira, g.l.length]; }""")
    ok(gir == [1, True, 2], f'e um item girado continua girado quando não cabe {gir}')
    ok(r == [0, 3, False, 1, True], f'a mochila se arruma para caber, e não mexe em nada quando não cabe mesmo {r}')

    # ---------- rendição ----------
    e("__mvp.G.min = 10 * 60; (c => { c.est = 'anda'; c.s = 6000; c.acampa = null; c.g = 1; c.f = 2 })(__mvp.G.estradas.car[0])")
    e(f"({perto})(0)"); e("__mvp.G.noChao = []; __mvp.eu.corpo.eq.arma1 = __mvp.novoItem('espada'); __mvp.eu.vida = 1; __mvp.G.rep.guilda = -0.3; __mvp.G.rep.bandidos = 0.5; __mvp.falaCidadao(__mvp.EST.CARA[0].mestre)"); esp(150)
    fala_ate_menu(); escolhe('Mandar largar'); fala_ate_menu(); corre(0.2)
    ok(e("__mvp.G.noChao.filter(c => c.id === 'fardo').length") == 2 and e("__mvp.EST.CARA[0].esc.every(b => !b.irritado)"), 'em desvantagem, a caravana se rende sem briga')
    e("__mvp.G.rep.guilda = 0; __mvp.G.rep.bandidos = -0.2; __mvp.G.estradas.conta = 0; __mvp.G.noChao = []")

    # ---------- destroços e sobrevivente ----------
    novo('humano'); e("__mvp.G.tormenta = null; __mvp.G.min = 9 * 60")
    d = e("__mvp.G.estradas.destrocos[0]")
    ok(bool(d) and d['vivo'], 'desde o primeiro dia, há uma caravana que não chegou')
    e(f"Object.assign(__mvp.eu, {{ x: {d['x']}, y: {d['y'] + 40} }}); __mvp.cam.x = {d['x'] - 640}; __mvp.cam.y = {d['y'] - 360}"); corre(0.3); esp(400); foto('destrocos')
    ok(e("!__mvp.EST.sobrevivente.oculto"), 'com um carregador ferido')
    e("__mvp.eu.corpo.grade.l = []; __mvp.EST.reviraDestroco(__mvp.G.estradas.destrocos[0])")
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'fardo') + __mvp.G.noChao.filter(c => c.id === 'fardo').length") == 1, 'debaixo da lona tem um fardo inteiro')
    e("__mvp.eu.corpo.grade = __mvp.novaGradeTeste ? __mvp.novaGradeTeste() : __mvp.eu.corpo.grade; __mvp.eu.corpo.grade.l = []; __mvp.guarda(__mvp.eu.corpo.grade, 'trapos', 1); __mvp.falaCidadao(__mvp.EST.sobrevivente)"); esp(150)
    fala_ate_menu(); g0 = e("__mvp.G.rep.guilda"); escolhe('Enfaixar'); fala_ate_menu(); fecha()
    ok(e("__mvp.G.rep.guilda") > g0, 'ajudar o carregador conta para a Guilda')

    # ---------- patrulhas ----------
    ok(e("__mvp.patrulhaF.length") == 2, 'patrulha da Ferrugem existe')
    e("(p => Object.assign(__mvp.eu, { x: p.x + 60, y: p.y + 200 }))(__mvp.patrulhaF[0])"); a = e("[__mvp.patrulhaF[0].x, __mvp.patrulhaF[0].y]"); corre(8)
    b2 = e("[__mvp.patrulhaF[0].x, __mvp.patrulhaF[0].y]")
    ok(abs(a[0] - b2[0]) + abs(a[1] - b2[1]) > 80, 'a patrulha da Ferrugem anda na estrada'); esp(300)
    e("(p => { __mvp.cam.x = p.x - 640; __mvp.cam.y = p.y - 360 })(__mvp.patrulhaF[0])"); esp(150); foto('patrulha')
    ok(e("__mvp.amistoso(__mvp.EST.correntes[0])"), 'as Correntes deixam humano passar')
    e("(p => Object.assign(__mvp.eu, { x: p.x + 160, y: p.y + 60, vida: 1 }))(__mvp.EST.correntes[0])"); corre(1)
    ok(e("__mvp.EST.correntes.every(b => b.ia !== 'luta')"), 'e não brigam com ele')
    esp(200); foto('correntes')
    novo('escamado'); e("__mvp.G.tormenta = null; __mvp.G.min = 10 * 60"); corre(0.1)
    e("(p => Object.assign(__mvp.eu, { x: p.x + Math.sin(p.ang) * 160 + 60, y: p.y + 60, vida: 1 }))(__mvp.EST.correntes[0])"); corre(2)
    ok(e("__mvp.EST.correntes.some(b => b.ia === 'luta')"), 'mas caçam Escamado')

    # golpes de verdade, do teclado, na patrulha
    e("__mvp.eu.corpo.eq.arma1 = __mvp.novoItem('espada'); __mvp.G.min = 10 * 60"); im0, co0 = e("__mvp.G.rep.imperio"), e("__mvp.G.fendas.conf")
    for i in range(110):
        if e("(() => { const m = __mvp, b = m.EST.correntes.find(b => !b.caido); if (!b) return 1; Object.assign(m.eu, { vida: 1, st: {}, sangra: 0, fol: 1, caido: false, estado: 'livre', acao: null, ifr: 0, x: b.x - 70, y: b.y + 2, vx: 0, vy: 0, ang: Math.atan2(70, 0), trava: b }); b.blTempo = 0; return 0 })()"): break
        tecla('KeyK' if i % 4 == 0 else 'KeyJ', 300)
    ok(e("__mvp.EST.correntes.every(b => b.caido)"), 'dá para derrubar a patrulha das Correntes')
    ok(e("__mvp.G.rep.imperio") < im0 and e("__mvp.G.fendas.conf") > co0, 'o Império não gosta, as Fendas gostam')

    # ---------- peregrino ----------
    novo('humano'); e("__mvp.G.min = 9 * 60; __mvp.guarda(__mvp.eu.corpo.grade, 'cantil', 1); __mvp.eu.corpo.agua = 3; __mvp.comecaViagem('peregrino'); __mvp.falaCidadao(__mvp.viajantes[4])"); esp(150)
    fala_ate_menu(); escolhe('Dividir a sua água'); fala_ate_menu(); fecha()
    ok(e("__mvp.G.rep.peregrinos") > 0.1 and e("__mvp.eu.corpo.agua") == 2, 'dividir água com o peregrino vale fama')

    # ---------- save ----------
    ok(e("__mvp.SAVE.SAVE_V") == 36, "save na versão atual")
    ok(e("(d => d.v === 10 && d.rep.guilda === 0 && d.rep.peregrinos === 0)(__mvp.SAVE.MIGRA[9]({ v: 9, eu: {}, rep: { ferrugem: 0.2 }, fendas: { conf: 0.4 } }))"), 'save antigo ganha os grupos novos')
    e("""() => { const G = __mvp.G; G.rep.guilda = 0.33; G.rep.fendas = 0.4; G.estradas.car[0].s = 7777; G.estradas.car[0].est = 'anda'; const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); G.rep.guilda = 0; G.estradas.car[0].s = 1; __mvp.aplicaSave(d); window.volta = [G.rep.guilda, G.fendas.conf, G.estradas.car[0].s]; }""")
    ok(e("window.volta") == [0.33, 0.4, 7777], 'salvar e carregar guarda a caravana e a fama')
    e("""() => { const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); delete d.estradas; d.bandidos = d.bandidos.slice(0, -12); __mvp.aplicaSave(d); }"""); corre(1)
    ok(e("__mvp.G.estradas.car.length") == 3, 'save sem estradas carrega e ganha as caravanas')

    # ---------- a lista da fama cabe na tela ----------
    e("__mvp.abrePainel('personagem')"); esp(500); foto('fama')
    ok(e("[...document.querySelectorAll('.famaL')].length") == 7, 'os sete grupos no menu')
    ok(not erros, 'zero erros no console ' + ' | '.join(erros[:4]))
    b.close()
print('FALHAS', falhas)
sys.exit(1 if falhas else 0)
