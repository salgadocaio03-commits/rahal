"""Teste do mini jogo no deserto (Playwright). Rode com o servidor ligado na pasta do projeto:
    python3 -m http.server 8000
    python3 experimentos/mvp-deserto/teste_mvp.py
As fotos vão para experimentos/mvp-deserto/prints/.
"""
import os
import re
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, 'prints')
URL = os.environ.get('URL', 'http://localhost:8000/experimentos/mvp-deserto/')
CHROME = '/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None
falhas = 0


def ok(c, m):
    global falhas
    print(('OK   ' if c else 'FALHA ') + m, flush=True)
    falhas += (not c)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and erros.append(m.text))
    pg.on('pageerror', lambda e: erros.append(str(e)))
    pg.add_init_script("""localStorage.clear();
      window.__pad={axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};
      navigator.getGamepads=()=>[{id:'xbox falso',connected:true,mapping:'standard',axes:window.__pad.axes,buttons:window.__pad.buttons}];""")
    pg.goto(URL)
    pg.wait_for_function('window.__mvp', timeout=60000)
    e = pg.evaluate
    esp = pg.wait_for_timeout
    tecla = lambda k, t=120: (pg.keyboard.press(k), esp(t))

    def botao(i, t=100):
        e(f"__pad.buttons[{i}].pressed=true"); esp(t); e(f"__pad.buttons[{i}].pressed=false"); esp(120)

    def vai(x, y):
        e(f"(()=>{{const m=__mvp; m.eu.x={x}; m.eu.y={y}; m.eu.acao=null; m.cam.x={x}-480; m.cam.y={y}-310}})()"); esp(250)

    def fala_ate_menu(n=14):
        for _ in range(n):
            if not e("!!__mvp.G.fala"):
                break
            tecla('KeyE', 200)

    def opcoes():
        return e("[...document.querySelectorAll('#menuOpcoes button span')].map(s=>s.textContent)")

    def escolhe(txt):
        i = opcoes().index(txt)
        e(f"document.querySelectorAll('#menuOpcoes button')[{i}].click()"); esp(250)

    dica = lambda: e("document.getElementById('dica').classList.contains('on') ? document.getElementById('dicaTexto').textContent : ''")
    texto_jogo = lambda: e("[...document.querySelectorAll('#dica,#aviso,#fala')].filter(x=>getComputedStyle(x).display!='none' && getComputedStyle(x).opacity!='0').map(x=>x.innerText).join(' ')")

    # ---------- início ----------
    ok(e("__mvp.G.modo") == 'inicio' and 'Novo jogo' in opcoes(), 'abre na tela de início com "Novo jogo"')
    pg.screenshot(path=os.path.join(FOTOS, 'inicio.png'))
    tecla('Enter', 400)
    ok(e("__mvp.G.modo") == 'jogo', 'Enter começa um jogo novo')
    # ---------- andar no teclado e no controle ----------
    x0 = e("__mvp.eu.x"); pg.keyboard.down('KeyD'); esp(600); pg.keyboard.up('KeyD')
    ok(e("__mvp.eu.x") > x0 + 30 and e("__mvp.eu.dir") == 2, 'D anda para a direita')
    y0 = e("__mvp.eu.y"); e("__pad.axes[1]=1"); esp(600); e("__pad.axes[1]=0"); esp(100)
    ok(e("__mvp.eu.y") > y0 + 20, 'analógico do controle anda para baixo')
    # ---------- Zuleica e a primeira tarefa ----------
    L = e("__mvp.LUGAR")
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70)
    ok('Zuleica' in dica(), 'perto dela aparece "Falar com a Zuleica"')
    tecla('KeyE', 300)
    ok(e("!!__mvp.G.fala"), 'E abre a conversa')
    pg.screenshot(path=os.path.join(FOTOS, 'conversa.png'))
    fala_ate_menu()
    ok(e("__mvp.G.menu && __mvp.G.menu.tipo") == 'escolha' and 'Negociar' in opcoes(), 'depois da fala aparecem as escolhas')
    ok(e("__mvp.G.q.cantil") == 1, 'a tarefa do cantil começa')
    tecla('Escape', 200)
    # ---------- catar sucata ----------
    for i in range(5):
        m = e(f"[__mvp.M.MONTES[{i}].x, __mvp.M.MONTES[{i}].y]")
        vai(m[0], m[1] + 60)
        if i == 0:
            ok(dica() == 'Catar sucata', 'perto do monte aparece "Catar sucata"')
        tecla('KeyE', 300)
        if i == 0:
            ok(e("__mvp.eu.acao && __mvp.eu.acao.t") == 'cata', 'catar agacha e leva um tempo')
            pg.screenshot(path=os.path.join(FOTOS, 'catando.png'))
        esp(1500)
    ok(e("__mvp.eu.mochila.sucata") >= 5, 'cinco montes dão pelo menos cinco sucatas (%s)' % e("__mvp.eu.mochila.sucata"))
    ok(e("__mvp.M.MONTES[0].vazioDia") == e("__mvp.G.dia"), 'o monte catado fica revirado até o outro dia')
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70)
    tecla('KeyE', 300); fala_ate_menu()
    escolhe('Entregar cinco sucatas'); fala_ate_menu()
    ok(e("'cantil' in __mvp.eu.mochila.itens && __mvp.eu.mochila.agua===4 && __mvp.G.q.cantil===2 && __mvp.G.q.ferr===1"), 'entregar dá o cantil cheio e começa a tarefa da caixa')
    # ---------- loja ----------
    e("__mvp.eu.mochila.sucata = 10"); tecla('KeyE', 300); fala_ate_menu()
    escolhe('Negociar')
    ok(e("__mvp.G.menu.tipo") == 'loja', 'Negociar abre a loja')
    pg.screenshot(path=os.path.join(FOTOS, 'loja.png'))
    escolhe('Pão')
    ok(e("__mvp.eu.mochila.sucata") == 8 and e("__mvp.eu.mochila.itens.pao") == 2, 'comprar pão gasta duas sucatas')
    tecla('Escape', 200)
    # ---------- mochila: comer e beber ----------
    e("__mvp.eu.need.fome = 0.8; __mvp.eu.need.sede = 0.8")
    tecla('Tab', 300)
    ok(e("__mvp.G.menu && __mvp.G.menu.tipo") == 'mochila', 'Tab abre a mochila')
    pg.screenshot(path=os.path.join(FOTOS, 'mochila.png'))
    escolhe('Pão'); escolhe('Cantil')
    ok(e("__mvp.eu.need.fome") < 0.5 and e("__mvp.eu.need.sede") < 0.5 and e("__mvp.eu.mochila.agua") == 3, 'comer pão e beber do cantil pela mochila')
    tecla('Tab', 200)
    ok(not e("!!__mvp.G.menu"), 'Tab fecha a mochila')
    # ---------- poço enche o cantil ----------
    vai(L['poco']['x'], L['poco']['y'] + 55)
    ok('encher o cantil' in dica(), 'no poço: "Beber e encher o cantil"')
    tecla('KeyE', 200)
    ok(e("__mvp.eu.mochila.agua") == 4 and e("__mvp.eu.need.sede") < 0.01, 'o poço mata a sede e enche o cantil')
    # ---------- sangrar e enfaixar ----------
    e("__mvp.eu.sangra = 0.5; __mvp.eu.vida = 0.7"); esp(1500)
    ok(e("__mvp.G.sangue.length") > 0 and e("__mvp.eu.vida") < 0.7, 'sangrando: perde vida e pinga sangue na areia')
    e("__mvp.usaItem('trapos')"); esp(1900)
    ok(e("__mvp.eu.sangra") == 0, 'enfaixar com trapos para o sangue')
    # ---------- bloquear e esquivar (longe de tudo) ----------
    pg.keyboard.down('KeyL'); esp(300)
    ok(e("__mvp.eu.bloqueando"), 'segurar L bloqueia')
    pg.keyboard.up('KeyL')
    tecla('Space', 60)
    ok(e("__mvp.eu.acao && __mvp.eu.acao.t") == 'esquiva', 'Espaço esquiva')
    esp(400)
    # ---------- luta com os bandidos ----------
    A = L['acampamento']
    e("__mvp.eu.vida = 1; __mvp.eu.mochila.sucata = 3")
    vai(A['x'] - 260, A['y'] + 130)
    esp(1200)
    ok(e("__mvp.bandidos.some(b=>b.estado==='persegue')"), 'de dia, os bandidos te veem e vêm para cima')
    pg.screenshot(path=os.path.join(FOTOS, 'bandidos.png'))
    # bater até derrubar os dois (com o jogador sempre de pé, para o teste não perder)
    luta = False
    for _ in range(120):
        e("(()=>{const m=__mvp; const b=m.bandidos.find(b=>!b.caido); if(!b) return; m.eu.vida=1; m.eu.folego=1;"
          " m.eu.x=b.x-60; m.eu.y=b.y+4; m.eu.dir=2;})()")
        tecla('KeyK' if _ % 3 == 0 else 'KeyJ', 330)
        if _ == 6:
            pg.screenshot(path=os.path.join(FOTOS, 'luta.png'))
            luta = e("__mvp.bandidos.some(b=>b.vida<1)")
        if e("__mvp.bandidos.every(b=>b.caido)"):
            break
    ok(luta, 'os golpes ferem o bandido')
    ok(e("__mvp.bandidos.every(b=>b.caido)"), 'dá para derrubar os dois bandidos')
    b0 = e("[__mvp.bandidos[0].x, __mvp.bandidos[0].y]")
    vai(b0[0] + 20, b0[1] + 50)
    ok(dica() == 'Revistar o bandido', 'perto do caído aparece "Revistar o bandido"')
    s0 = e("__mvp.eu.mochila.sucata"); tecla('KeyE', 300)
    ok(e("__mvp.eu.mochila.sucata") > s0, 'revistar dá sucata')
    cx = e("[__mvp.M.caixaF.x, __mvp.M.caixaF.y]")
    vai(cx[0], cx[1] + 40)
    ok('caixa de ferramentas' in dica(), 'a caixa vermelha está no acampamento')
    tecla('KeyE', 300)
    ok(e("'ferramentas' in __mvp.eu.mochila.itens"), 'pegar a caixa de ferramentas')
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70)
    tecla('KeyE', 300); fala_ate_menu()
    escolhe('Devolver a caixa de ferramentas'); fala_ate_menu()
    ok(e("'lampiao' in __mvp.eu.mochila.itens && __mvp.G.q.ferr===2"), 'devolver a caixa dá o lampião')
    # ---------- Dona Celeste e a engrenagem ----------
    vai(e("__mvp.celeste.x"), e("__mvp.celeste.y") + 70)
    ok('Celeste' in dica(), 'perto dela aparece "Falar com a Dona Celeste"')
    tecla('KeyE', 300); fala_ate_menu(); tecla('Escape', 200)
    ok(e("__mvp.G.q.eng") == 1, 'a tarefa da engrenagem começa')
    e("__mvp.eu.mochila.itens.engrenagem = 1")
    vai(e("__mvp.celeste.x"), e("__mvp.celeste.y") + 70)
    tecla('KeyE', 300); fala_ate_menu(); escolhe('Entregar a engrenagem'); fala_ate_menu()
    ok(e("__mvp.G.q.eng === 2 && __mvp.G.esteiraGratis"), 'entregar a engrenagem: esteira de graça')
    # ---------- noite, lampião e dormir ----------
    e("__mvp.G.min = 22*60"); esp(300)
    ok(e("__mvp.escuridao()") > 0.9, 'às dez da noite está escuro')
    ok(e("__mvp.zuleica.oculto && __mvp.celeste.oculto"), 'à noite a Zuleica e a Dona Celeste vão dormir')
    e("__mvp.usaItem('lampiao')"); esp(300); tecla('Tab', 200)
    ok(not e("!!__mvp.G.menu") and e("__mvp.eu.mochila.lampiaoAceso"), 'acender o lampião pela mochila')
    vai(L['poco']['x'] + 300, L['poco']['y'] + 100)
    pg.screenshot(path=os.path.join(FOTOS, 'noite.png'))
    vai(A['x'] - 60, A['y'] + 160)
    pg.screenshot(path=os.path.join(FOTOS, 'fogueira.png'))
    est = [c for c in e("__mvp.M.coisas.filter(c=>c.usa==='esteira').map(c=>[c.x,c.y])")][0]
    e("__mvp.eu.need.sono = 0.7")
    vai(est[0], est[1] + 40)
    ok(dica() == 'Dormir na esteira', 'perto da esteira aparece "Dormir na esteira"')
    tecla('KeyE', 200); esp(3200)
    h = e("__mvp.G.min/60"); ok(5.9 < h < 6.2 and e("__mvp.eu.need.sono") < 0.01, 'dormir à noite leva até as seis da manhã (%.2f)' % h)
    ok(e("__mvp.bandidos.every(b=>!b.caido)"), 'de manhã os bandidos se levantam')
    ok(e("__mvp.M.MONTES[0].vazioDia") == -1, 'de manhã os montes de sucata voltam')
    # ---------- desmaio de sede e nocaute ----------
    e("__mvp.eu.need.sede = 0.999"); pg.keyboard.down('KeyD'); esp(1500); pg.keyboard.up('KeyD')
    ok(e("__mvp.G.evento && __mvp.G.evento.tipo") == 'desmaio', 'sem água, desmaia')
    esp(3000)
    ok(e("Math.hypot(__mvp.eu.x-__mvp.LUGAR.poco.x, __mvp.eu.y-__mvp.LUGAR.poco.y)") < 300, 'acorda no poço')
    e("__mvp.eu.mochila.sucata = 7; __mvp.eu.vida = 0.05; __mvp.eu.need.sede = 0; __mvp.G.min = 12*60")
    vai(A['x'] - 150, A['y'] + 140)
    for _ in range(40):
        if e("!!__mvp.G.evento"):
            break
        esp(250)
    ok(e("__mvp.G.evento && __mvp.G.evento.tipo") == 'nocaute', 'apanhar dos bandidos até cair')
    esp(3200)
    ok(e("__mvp.eu.mochila.sucata") == 0 and not e("__mvp.eu.caido"), 'roubado: acorda sem a sucata')
    # ---------- o Rastejante, debaixo da areia perto da ossada ----------
    O = L['ossada']
    e("__mvp.eu.vida = 1; __mvp.eu.sangra = 0; __mvp.G.min = 13*60")
    vai(O['x'] - 500, O['y'] - 300)
    acordou = False
    for _ in range(30):   # correndo em volta, a areia acaba sentindo
        pg.keyboard.down('ShiftLeft'); pg.keyboard.down('KeyD' if _ % 2 else 'KeyA'); esp(250)
        pg.keyboard.up('KeyD'); pg.keyboard.up('KeyA'); pg.keyboard.up('ShiftLeft')
        e("__mvp.eu.folego = 1")
        if e("__mvp.BICHO.estado") != 'dorme':
            acordou = True
            break
    ok(acordou, 'correr perto da ossada acorda o Rastejante')
    v0 = e("__mvp.eu.vida")
    e("__mvp.BICHO.x = __mvp.eu.x + 30; __mvp.BICHO.y = __mvp.eu.y; __mvp.BICHO.estado = 'caca'; __mvp.BICHO.rastro = {x: __mvp.eu.x, y: __mvp.eu.y}")
    esp(400)
    pg.screenshot(path=os.path.join(FOTOS, 'rastejante.png'))
    esp(900)
    ok(e("__mvp.eu.vida") < v0 - 0.2, 'o bote do Rastejante machuca e joga longe')
    e("__mvp.BICHO.estado = 'caca'; __mvp.BICHO.perdido = 0; __mvp.BICHO.x = __mvp.eu.x + 600; __mvp.BICHO.y = __mvp.eu.y; __mvp.eu.acao = null"); esp(5200)
    ok(e("__mvp.BICHO.estado") == 'dorme', 'parado, ele perde o rastro e vai embora')
    e("__mvp.eu.vida = 1; __mvp.eu.sangra = 0")
    # ---------- opções ----------
    tecla('Escape', 300); escolhe('Opções'); escolhe('Ar tremendo de calor')
    ok(e("__mvp.OPC.calor") is False and e("JSON.parse(localStorage.getItem('rahal-mvp-opcoes')).calor") is False, 'Opções: desligar o ar tremendo fica guardado')
    escolhe('Ar tremendo de calor'); tecla('Escape', 300); tecla('Escape', 300)
    if e("!!__mvp.G.menu"):
        tecla('Escape', 300)
    # ---------- mapa ----------
    tecla('KeyM', 300)
    ok(e("__mvp.G.menu && __mvp.G.menu.tipo") == 'mapa', 'M abre o mapa')
    pg.screenshot(path=os.path.join(FOTOS, 'mapa.png'))
    tecla('KeyM', 200)
    # ---------- controle: pausa, mochila, golpe ----------
    botao(9); ok(e("__mvp.G.menu && __mvp.G.menu.titulo") == 'Pausa', 'Start abre a pausa')
    botao(1); ok(not e("!!__mvp.G.menu"), 'B fecha a pausa')
    botao(8); ok(e("__mvp.G.menu && __mvp.G.menu.tipo") == 'mochila', 'Select abre a mochila')
    botao(1)
    ok(not e("__mvp.eu.acao"), 'o B que fechou a mochila não vira esquiva')
    botao(0); ok(e("__mvp.eu.acao && __mvp.eu.acao.t") == 'golpe', 'A dá um golpe')
    esp(600)
    # ---------- saves ----------
    tecla('Escape', 200); escolhe('Salvar'); escolhe('Espaço 1')
    d = e("JSON.parse(localStorage.getItem('rahal-mvp-espaco1'))")
    ok(d and d['v'] == 1 and abs(d['eu']['x'] - e("__mvp.eu.x")) < 2, 'salvar grava no espaço 1 com versão 1')
    xs = e("__mvp.eu.x"); e("__mvp.eu.x += 400; __mvp.eu.mochila.sucata = 99")
    tecla('Escape', 200); escolhe('Carregar'); escolhe('Espaço 1')
    ok(abs(e("__mvp.eu.x") - xs) < 2 and e("__mvp.eu.mochila.sucata") != 99, 'carregar volta tudo como estava')
    tecla('Escape', 200); escolhe('Exportar save'); escolhe('Espaço 1')
    ok(e("document.getElementById('saveTexto').value") == e("localStorage.getItem('rahal-mvp-espaco1')"), 'exportar mostra o save como texto')
    tecla('Escape', 300); escolhe('Importar save')
    e("document.getElementById('importTexto').value = 'isso não é save'"); escolhe('Guardar no espaço 2')
    ok(not e("localStorage.getItem('rahal-mvp-espaco2')"), 'importar texto que não é save é recusado')
    e("document.getElementById('importTexto').value = localStorage.getItem('rahal-mvp-espaco1')"); escolhe('Guardar no espaço 2')
    ok(bool(e("localStorage.getItem('rahal-mvp-espaco2')")), 'importar um save de verdade guarda no espaço 2')
    tecla('Escape', 200)
    if e("!!__mvp.G.menu"):
        tecla('Escape', 200)
    # ---------- estresse: botões aleatórios por um tempo ----------
    import random
    random.seed(7)
    while e("!!__mvp.G.menu") or e("!!__mvp.G.fala"):
        tecla('Escape', 200)
    e("__mvp.eu.vida = 1; __mvp.eu.need.sede = 0; __mvp.eu.need.fome = 0; __mvp.eu.need.sono = 0")
    TECLAS = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'KeyJ', 'KeyK', 'KeyL', 'Space', 'KeyE', 'KeyC', 'ShiftLeft', 'Tab', 'KeyM', 'Escape', 'Enter', 'ArrowDown', 'ArrowUp']
    for i in range(160):
        k = random.choice(TECLAS)
        pg.keyboard.down(k); esp(random.randint(30, 300)); pg.keyboard.up(k)
        if random.random() < 0.3:
            bt = random.choice([0, 1, 2, 3, 4, 5, 7, 8, 9, 12, 13])
            e(f"__pad.buttons[{bt}].pressed=true"); esp(80); e(f"__pad.buttons[{bt}].pressed=false")
        if i % 40 == 0:
            e("__mvp.eu.vida = Math.max(__mvp.eu.vida, 0.5)")
    for _ in range(8):
        if not (e("!!__mvp.G.menu") or e("!!__mvp.G.fala") or e("!!__mvp.G.evento")):
            break
        tecla('Escape', 300); esp(600)
    if e("__mvp.G.modo") != 'jogo':
        tecla('Enter', 400)
    esp(3500)
    x0 = e("__mvp.eu.x"); pg.keyboard.down('KeyA'); esp(600); pg.keyboard.up('KeyA')
    ok(e("Number.isFinite(__mvp.eu.x) && Number.isFinite(__mvp.eu.y)") and e("__mvp.G.modo") == 'jogo' and (e("__mvp.eu.x") != x0 or e("!!__mvp.G.evento")),
       'depois de botões aleatórios, o jogo segue andando')
    # ---------- regras ----------
    ok(not re.search(r'\d', texto_jogo()), 'nenhum número nos textos do jogo')
    fps = e("new Promise(r=>{let n=0;const t0=performance.now();function f(){n++; if(performance.now()-t0<3000) requestAnimationFrame(f); else r(n/3)} requestAnimationFrame(f)})")
    print('fps no navegador de teste (sem placa de vídeo, 1920x1080):', round(fps, 1))
    e("__mvp.G.min = 12*60"); vai(L['onibus']['x'] - 80, L['onibus']['y'] + 330)
    pg.keyboard.down('KeyW'); esp(700); pg.keyboard.up('KeyW'); esp(300)
    pg.screenshot(path=os.path.join(FOTOS, 'jogo.png'))
    ok(not erros, 'console sem erros %s' % erros[:3])
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
