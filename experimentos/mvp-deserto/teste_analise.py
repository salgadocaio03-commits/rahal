# Os defeitos achados pela análise cega de 22/12/2026: cair com algo aberto na tela, memória, sair sem salvar, arma sem espaço, ficha atrasada.
from playwright.sync_api import sync_playwright
falhas = 0
def ok(c, t):
    global falhas
    print('OK' if c else 'FALHA', t); falhas += 0 if c else 1
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    g.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300])); g.on('pageerror', lambda x: erros.append(str(x)[:300]))
    g.goto(__import__('os').environ.get('URL', 'http://localhost:8000/experimentos/mvp-deserto/')); g.wait_for_function('window.__mvp')
    e = g.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        g.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); g.wait_for_timeout(400)
    fim = """n => { for (let i = 0; i < n * 60; i++) __mvp.passo(1 / 60); return !__mvp.G.evento && !__mvp.G.fala && !__mvp.G.menu && !__mvp.PN.aberto; }"""
    def abriu():   # a tela escura só abre com o lugar desenhado (até 2,5 s de verdade): espera por ela
        try: g.wait_for_function("() => !document.getElementById('escuro').classList.contains('on')", timeout=8000); return True
        except Exception: return False
    abre = {'uma conversa': "__mvp.comecaFala('Dona Celeste', ['Uma fala.', 'Outra fala.'])", 'a mochila': "__mvp.abrePainel('inventario')", 'o mapa': "__mvp.abrePainel('mapa')",
            'a ficha': "__mvp.abrePainel('personagem')", 'uma loja': "__mvp.abreLoja('celeste')"}
    for nome, cmd in abre.items():
        for tipo in ('desmaio', 'nocaute'):
            e("() => { const m = __mvp; m.eu.vida = 1; m.eu.need = { fome: .1, sede: .1, sono: .1 }; m.eu.ifr = 99; }"); e(cmd)
            aberto = e("!!(__mvp.G.fala || __mvp.G.menu || __mvp.PN.aberto)")
            if tipo == 'desmaio': e("__mvp.eu.need.sede = 1.01"); e("__mvp.passo(1/60)")
            else: e("t => __mvp.comecaEvento(t)", tipo)
            comecou = e("!!__mvp.G.evento")
            ok(aberto and comecou and e(fim, 8) and abriu(), f'{tipo} com {nome}: fecha tudo e a tela volta')
    # memória: folhas inteiras não se acumulam e os quadros têm limite
    for l in e("Object.values(__mvp.LUGAR).map(l => [l.x, l.y])")[:8]:
        e("([x, y]) => { Object.assign(__mvp.eu, { x: x + 60, y: y + 200, vida: 1 }); __mvp.eu.ifr = 99; }", l); g.wait_for_timeout(400)
    e("() => { const a = __mvp.LUGAR.acampamento; __mvp.G.min = 600; __mvp.G.tormenta = null; Object.assign(__mvp.eu, { x: a.x + 60, y: a.y + 200, sub: false, vida: 1 }); __mvp.eu.ifr = 99; }")   # termina onde sempre há gente vestida
    g.wait_for_timeout(3000)
    print('     ', e("__mvp.HEROI.estado()")); ok(e("__mvp.HEROI.estado().camadas.length") <= 24 and e("__mvp.HEROI.estado().quadros") <= 180, 'memória: só as folhas das peças vestidas (as suas e as do Sarko, que se veste de Escamado) e até 180 quadros prontos')
    nq = e("__mvp.QUADROS.size"); velhas = e("performance.getEntriesByType('resource').map(r => r.name).filter(n => /sprite-detalhado\\/.*png|mvp-deserto\\/arte\\/(escamado|bandido|casco|zuleica|celeste|couraca|corcunda|hiena)\\.png/.test(n))")
    ok(nq == 0 and not velhas, f'memória: ninguém usa nem baixa os desenhos antigos, todo mundo tem o seu ({nq} quadros, {velhas})')
    # arma sem espaço vai para a segunda arma
    e("() => { const c = __mvp.eu.corpo; c.eq.arma1 = c.eq.arma1 || __mvp.novoItem('faca'); c.eq.arma2 = null; }")
    ok(e("__mvp.armaNoCorpo(__mvp.novoItem('faca'))") == 'arma2' and e("!!__mvp.eu.corpo.eq.arma2"), 'arma que não cabe vai para o lugar da segunda arma')
    ok(e("__mvp.armaNoCorpo(__mvp.novoItem('faca'))") is False, 'e com os dois lugares cheios, não troca nada')
    # a ficha acompanha a vida
    e("() => { __mvp.eu.vida = 1; __mvp.eu.ferida = {}; __mvp.abrePainel('personagem'); }"); g.wait_for_timeout(300)
    antes = g.inner_text('.persEstado'); e("__mvp.eu.vida = 0.4"); g.wait_for_timeout(300); depois = g.inner_text('.persEstado')
    ok('Inteiro' in antes and 'Inteiro' not in depois, f'a ficha aberta acompanha a vida ({antes.split()[0]} -> {depois.split()[0]})')
    g.keyboard.press('Escape'); g.wait_for_timeout(300)
    # sair pergunta antes
    def escolhe(txt):
        for _ in range(12):
            if e("(__mvp.G.menu.opcoes[__mvp.G.menu.sel] || {}).txt") == txt: g.keyboard.press('Enter'); g.wait_for_timeout(300); return
            g.keyboard.press('ArrowDown'); g.wait_for_timeout(90)
        raise Exception('sem opção ' + txt)
    g.keyboard.press('Escape'); g.wait_for_timeout(300); escolhe('Voltar ao início')
    ok(e("__mvp.G.modo") == 'jogo' and 'salvo' in g.inner_text('#menu'), 'voltar ao início pergunta antes')
    g.screenshot(path='prints/analise_sair.png')
    escolhe('Continuar jogando'); ok(e("__mvp.G.modo") == 'jogo', 'dá para desistir de sair')
    escolhe('Voltar ao início'); escolhe('Sair sem salvar'); ok(e("__mvp.G.modo") == 'inicio', 'e para sair de verdade')
    ok(not erros, 'nenhum erro no console ' + ' | '.join(erros[:3]))
    print('FALHAS', falhas)
