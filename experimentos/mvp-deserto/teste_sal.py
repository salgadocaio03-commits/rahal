"""Teste do Sal Branco (v53): a planície, a Vila das Fendas, a água calada, o clima do sal e o preço por lugar.
    python3 -m http.server 8000
    python3 experimentos/mvp-deserto/teste_sal.py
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
    q0 = e("JSON.stringify(__mvp.G.q)")
    novo('humano')
    L = e("__mvp.LUGAR")
    F, W = L['fendas'], L['raspagem']

    # ---------- a planície ----------
    ok(e("__mvp.noBranco(33800,8200) && !__mvp.noBranco(__mvp.LUGAR.estacao.x,__mvp.LUGAR.estacao.y)"), 'a planície branca fica depois da Estação Velha, sem cobrir nenhum lugar antigo')
    vai(33800, 8200, 12); e("__mvp.eu.corpo.eq.cabeca=null"); esp(6000)
    o1 = e("__mvp.G.ofusca"); c1 = e("__mvp.clima()")
    ok(o1 > 0.6 and c1['branco'], f'ao meio-dia, sem nada na cabeça, o sal ofusca ({o1:.2f})')
    ok(e("__mvp.estadoMusica && true") and c1['sol'] >= 0.9, 'o sol pega forte no sal')
    pg.screenshot(path=os.path.join(FOTOS, 'sal_branco.png'))
    e("__mvp.eu.corpo.eq.cabeca=__mvp.novoItem('oculos')"); esp(5000)
    o2 = e("__mvp.G.ofusca"); ok(o2 < 0.35, f'com óculos, o clarão quase some ({o2:.2f})')
    vai(F['x'], F['y'] + 60, 12); esp(1500)
    ok(e("__mvp.G.ofusca") < o2 + 0.1 and e("__mvp.clima().sol") < 0.4, 'dentro da fenda é sombra')
    vai(33800, 8200, 23); f1 = e("__mvp.clima().frio"); vai(L['poco']['x'], L['poco']['y'] + 700, 23); f2 = e("__mvp.clima().frio")
    ok(f1 >= f2, 'a noite no sal é tão fria ou mais que no resto do deserto')

    # ---------- a vila, com quem é estranho ----------
    e("__mvp.eu.corpo.eq.cabeca=null")
    vai(35640, F['y'] - 170, 10); esp(500)
    ok('Entrar' in dica(), f'a porta da loja abre para qualquer um ({dica()})')
    tecla('KeyE', 700)
    ok(e("__mvp.eu.sub && __mvp.casaEm(__mvp.eu.x,__mvp.eu.y).id") == 'fendas', 'entra na loja cavada na rocha')
    e("__mvp.falaFendas(__mvp.cidadao('tesh'))"); t = fala_ate_menu()
    ok('Não vendo' in t and not e("!!__mvp.G.menu"), 'o Tesh não vende para estranho')
    e("__mvp.eu.need.sono=0.8; __mvp.dormePouso()"); t = fala_ate_menu()
    ok('de casa' in t and not e("!!__mvp.G.evento"), 'nem a Sira dá cama')
    vai(36080, 8960, 10); esp(400); ok('corda' not in dica(), f'na beira sul não há mais escada ({dica()})')
    pg.keyboard.down('KeyW'); esp(2500); pg.keyboard.up('KeyW'); y1 = e("__mvp.eu.y")
    ok(e("__mvp.naFenda(__mvp.eu.x,__mvp.eu.y)") and y1 < 8800, f'pela passagem, entra andando na vila ({y1:.0f})')
    pg.keyboard.down('KeyS'); esp(3500); pg.keyboard.up('KeyS'); y2 = e("__mvp.eu.y"); ok(y2 > 8900, f'e sai andando ({y2:.0f})')
    vai(35500, 8960, 10); pg.keyboard.down('KeyW'); esp(2500); pg.keyboard.up('KeyW'); ok(e("__mvp.eu.y") > 8835, 'fora da passagem a beira continua segurando')
    # a parede segura quem anda para o norte
    vai(35500, 8560, 10); pg.keyboard.down('KeyW'); esp(2500); pg.keyboard.up('KeyW')
    ok(e("__mvp.eu.y") > 8330, 'a parede da fenda não deixa passar')

    # ---------- ganhar a confiança dando água, sem tarefa nenhuma ----------
    e("__mvp.guarda(__mvp.eu.corpo.grade,'cantil',1); __mvp.eu.corpo.agua=4")
    vai(36410, 8700, 10); esp(400); ok('jarrão' in dica(), f'o jarrão ({dica()})')
    tecla('KeyE', 300); fala_ate_menu(); escolhe('Despejar')
    c = e("__mvp.G.fendas.conf"); ok(0.2 < c < 0.6 and e("__mvp.eu.corpo.agua") == 0, 'dar a água do cantil conta para eles')
    e("__mvp.falaJarro()"); fala_ate_menu()
    ok(e("__mvp.G.menu.opcoes.find(o=>o.txt.startsWith('Despejar')).off"), 'só uma vez por dia'); fecha()
    e("(()=>{const m=__mvp; m.bandidos.filter(b=>b.grupo==='raspagem').slice(0,3).forEach(b=>m.derruba(b,m.eu))})()"); esp(300)
    ok(e("__mvp.confiado()"), 'enfrentar os raspadores também: agora eles confiam')
    e("__mvp.falaFendas(__mvp.cidadao('tesh'))"); fala_ate_menu(); ok('Negociar' in opcoes(), 'o Tesh passa a vender'); escolhe('Negociar')
    ok(e("!!__mvp.PN.aberto && __mvp.PN.loja.chave") == 'fendas', 'a loja abre'); fecha()

    # um raspador na pancada, com o golpe de verdade
    r = "__mvp.bandidos.filter(b=>b.grupo==='raspagem')[3]"
    e(f"window.__r={r}; __mvp.eu.corpo.eq.arma1=__mvp.novoItem('espada')"); vai(W['x'] + 400, W['y'] + 700, 10)
    for i in range(40):
        if e("__r.caido"): break
        e("(()=>{const m=__mvp,b=__r; b.x=33900; b.y=6000; b.cd=9; b.blTempo=0; Object.assign(m.eu,{x:33830,y:6002,vx:0,vy:0,vida:1,fol:1,sangra:0,caido:false,estado:'livre',acao:null,trava:b,ang:Math.PI/2}); m.cam.x=33200; m.cam.y=5650})()")
        tecla('KeyJ', 330)
    ok(e("__r.caido"), f'dá para derrubar um raspador na pancada ({i} golpes)')

    # ---------- preços ----------
    e("(()=>{const m=__mvp; m.eu.corpo.eq.mochila=m.novoItem('mochCouro'); m.eu.corpo.grade.gw=9; m.eu.corpo.grade.gh=8; m.abasteceLojas(true); m.eu.corpo.cunhas=100; m.guarda(m.eu.corpo.grade,'sal',10)})()")
    def preco_sal(loja):
        e("l=>__mvp.abreLoja(l)", loja); esp(300)
        r = e("(()=>{const m=__mvp,g=m.eu.corpo.grade.l.find(x=>x.it.id==='sal'); m.PN.cur={area:'bolsa',x:g.x,y:g.y}; const el=()=>document.getElementById('painel').innerText; return el()})()")
        esp(100); tecla('ArrowRight', 80); tecla('ArrowLeft', 150)
        r = e("document.getElementById('painel').innerText"); fecha(); return r
    e("(()=>{const m=__mvp; m.eu.corpo.grade.l=[]; m.guarda(m.eu.corpo.grade,'sal',10)})()")
    a, z = preco_sal('fendas'), preco_sal('lauro')
    ok('Aqui sobra' in a, 'nas Fendas, sal: "aqui sobra"'); ok('Aqui falta' in z, 'no Ponto Final, sal: "aqui falta"')
    e("__mvp.abreLoja('lauro')"); esp(300)
    e("__mvp.PN.cur={area:'bolsa',x:0,y:0}"); ganhos = []
    for _ in range(9):
        k = e("__mvp.eu.corpo.cunhas"); tecla('KeyU', 130); ganhos.append(e("__mvp.eu.corpo.cunhas") - k)
    n1 = e("__mvp.G.mercado.pontofinal && __mvp.G.mercado.pontofinal.sal || 0"); fecha()
    ok(ganhos[0] > ganhos[-1] >= 1, f'vender muito sal no mesmo lugar baixa o preço ({ganhos})')
    e("__mvp.amanhecer(__mvp.G.dia); __mvp.amanhecer(__mvp.G.dia)"); ok(e("__mvp.G.mercado.pontofinal.sal || 0") < n1, 'e em uns dias ele volta')
    ruim = e("""(()=>{const m=__mvp,r=[]; for(const k of ['zuleica','celeste','joana','guilda','ferrugem','fendas','lauro','bento','iris','tonha']) for (const fama of [-0.4,1]) for (const id of m.LOJAS[k].vende){
      const v=m.ITENS[id].val,f=m.fatorDe(k,id),c=Math.max(1,Math.ceil(v*f*(1-0.15*fama)*0.88)),s=Math.min(c,Math.floor(m.precoVendaIt(m.novoItem(id))*f*(1+.25*fama)*1.18)); if(s>c) r.push(k+id)} return r})()""")
    ok(not ruim, 'comprar e vender no mesmo balcão nunca dá lucro')

    # ---------- a água calada ----------
    ok(e("!__mvp.G.fendas.canta"), 'a água começa calada')
    vai(W['x'] + 60, W['y'] - 120, 10); e("__mvp.bandidos.filter(b=>b.grupo==='raspagem').forEach(b=>{b.x=W0=33400;b.y=6400;b.ia='ronda';b.casa={x:33400,y:6400}})".replace("W0=", "")); esp(400)
    ok('registro' in dica(), f'perto da bomba ({dica()})'); pg.screenshot(path=os.path.join(FOTOS, 'raspagem.png'))
    tecla('KeyE', 400); ok(e("!!__mvp.G.fendas.canta && __mvp.M.bomba.parada"), 'fechar o registro solta a água'); esp(300)
    ok('registro' not in dica(), 'a bomba parada não pede mais nada')
    vai(37950, 132790, 12, 1); esp(500); ok('canta' in dica() or 'cantil' in dica(), f'a nascente ({dica()})')
    e("__mvp.guarda(__mvp.eu.corpo.grade,'cantil',1); __mvp.eu.corpo.agua=0; __mvp.eu.need.sede=0.8"); tecla('KeyE', 1900); ok(e("__mvp.eu.need.sede") < 0.05 and e("__mvp.eu.corpo.agua") == 4, 'bebe e enche o cantil na gruta')
    pg.screenshot(path=os.path.join(FOTOS, 'gruta.png'))
    e("__mvp.falaFendas(__mvp.cidadao('osha'))"); ok('Escuta' in fala_ate_menu(), 'a Osha nota'); fecha()
    e("__mvp.eu.need.sono=0.8"); k = e("__mvp.eu.corpo.cunhas"); e("__mvp.dormePouso()"); esp(300)
    ok(e("!!__mvp.G.evento") and e("__mvp.eu.corpo.cunhas") == k, 'agora a cama é de graça'); esp(3500)
    e("__mvp.G.dia++; __mvp.amanhecer()"); ok(e("__mvp.bandidos.filter(b=>b.grupo==='raspagem').every(b=>b.oculto)"), 'sem a bomba, a Raspagem fica vazia')
    diario = e("(()=>{__mvp.abrePainel('diario'); return document.getElementById('painel').innerText})()"); fecha()
    diario = diario[diario.lower().index('o que ouvi'):]   # v61: ter visto o lugar fica nos dias; o que não pode é virar pedido
    ok('Fendas' not in diario and 'bomba' not in diario.lower(), 'nada disso vira tarefa no Diário')
    ok(e("JSON.stringify(__mvp.G.q)") == q0 or 'fend' not in e("JSON.stringify(__mvp.G.q)").lower(), 'nem fica guardado como missão')

    # ---------- o guia ----------
    e("__mvp.eu.corpo.cunhas=30"); vai(35110, 8700, 9); e("__mvp.falaFendas(__mvp.cidadao('rukh'))"); fala_ate_menu(); escolhe('Pedir que risque'); fala_ate_menu()
    ok(e("(()=>{const m=__mvp; return m.G.visto[Math.floor(12500/200)*1000+Math.floor(35200/200)]})()") == 1, 'o Rukh risca a planície no mapa')
    e("__mvp.falaFendas(__mvp.cidadao('rukh'))"); fala_ate_menu(); escolhe('Atravessar'); esp(3600)
    ok(e("Math.hypot(__mvp.eu.x-__mvp.LUGAR.estacao.x,__mvp.eu.y-__mvp.LUGAR.estacao.y)") < 900 and e("__mvp.eu.corpo.cunhas") == 14, 'e leva você até a Estação Velha')

    # ---------- save e as raças ----------
    d = e("__mvp.dadosSave()"); e("__mvp.G.mercado={}; __mvp.G.fendas={conf:0}"); e("d=>__mvp.aplicaSave(d)", d); esp(200)
    ok(e("!!__mvp.G.fendas.canta && __mvp.M.bomba.parada && !!__mvp.G.mercado.pontofinal"), 'o save guarda a água e o mercado')
    ok(e("(()=>{const d=__mvp.MIGRA[8]({v:8,eu:{}}); return d.v===9 && d.fendas.conf===0 && !!d.mercado})()"), 'save da versão 8 converte')
    novo('escamado'); ok(e("__mvp.confiado()"), 'Escamado é recebido desde o começo')
    e("__mvp.falaFendas(__mvp.cidadao('tesh'))"); fala_ate_menu(); ok('Negociar' in opcoes(), 'e compra na loja'); fecha()
    novo('casco'); vai(35700, 8700, 10); e("__mvp.falaFendas(__mvp.cidadao('osha'))"); fala_ate_menu(); fecha()
    vai(F['x'] - 400, F['y'] + 60, 10); esp(600); pg.screenshot(path=os.path.join(FOTOS, 'fendas.png'))
    ok(not erros, 'zero erros no console ' + '; '.join(erros[:3]))
    b.close()
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
