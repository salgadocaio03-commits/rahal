"""Teste do mini jogo no deserto (Playwright). Rode com o servidor ligado na pasta do projeto:
    python3 -m http.server 8000
    python3 experimentos/mvp-deserto/teste_mvp.py
As fotos vão para experimentos/mvp-deserto/prints/.
"""
import json
import os
import random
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
    pg.wait_for_function('window.__mvp', timeout=90000)
    e = pg.evaluate
    esp = pg.wait_for_timeout

    def tecla(k, t=120):
        pg.keyboard.press(k); esp(t)

    def botao(i, t=100):
        e(f"__pad.buttons[{i}].pressed=true"); esp(t); e(f"__pad.buttons[{i}].pressed=false"); esp(120)

    def vai(x, y):
        e(f"(()=>{{const m=__mvp; m.eu.x={x}; m.eu.y={y}; m.eu.sub=!!m.dentroTunel({x},{y}); m.eu.vx=0; m.eu.vy=0; m.eu.acao=null; m.eu.estado='livre'; if(!m.G.evento){{m.eu.need.sede=Math.min(m.eu.need.sede,0.3); m.eu.need.fome=Math.min(m.eu.need.fome,0.3); m.eu.need.sono=Math.min(m.eu.need.sono,0.3);}} m.cam.x={x}-480; m.cam.y={y}-310}})()"); esp(250)

    def fala_ate_menu(n=14):
        for _ in range(n):
            if not e("!!__mvp.G.fala"):
                break
            tecla('KeyE', 200)

    def opcoes():
        return e("[...document.querySelectorAll('#menuOpcoes button span')].map(s=>s.textContent)")

    def escolhe(txt):
        if txt not in opcoes():
            print('   diag escolhe:', txt, opcoes(), e("[!!__mvp.G.fala, __mvp.G.menu && __mvp.G.menu.tipo, JSON.stringify(__mvp.G.q), __mvp.G.min/60, __mvp.eu.estado, __mvp.eu.caido, !!__mvp.G.evento, Math.round(__mvp.zuleica.x-__mvp.eu.x), Math.round(__mvp.zuleica.y-__mvp.eu.y), __mvp.zuleica.oculto, document.getElementById('dicaTexto').textContent, document.getElementById('aviso').textContent]"))
        i = opcoes().index(txt)
        e(f"document.querySelectorAll('#menuOpcoes button')[{i}].click()"); esp(300)

    def fecha_tudo():
        aberto = lambda: e("[!!__mvp.G.menu, !!__mvp.PN.aberto, !!__mvp.G.fala].join()")
        for _ in range(6):
            antes = aberto()
            if antes == 'false,false,false':
                break
            tecla('Escape', 150)
            for _ in range(20):   # espera o jogo fechar antes de apertar de novo (senão abre a pausa)
                if aberto() != antes: break
                esp(50)

    def no_cursor(id_):
        pos = e(f"__mvp.eu.corpo.grade.l.find(x=>x.it.id==='{id_}')")
        e(f"__mvp.PN.cur = {{area:'bolsa', x:{pos['x']}, y:{pos['y']}}}")

    dica = lambda: e("document.getElementById('dica').classList.contains('on') ? document.getElementById('dicaTexto').textContent : ''")
    texto_jogo = lambda: e("[...document.querySelectorAll('#dica,#aviso,#fala')].filter(x=>getComputedStyle(x).display!='none' && getComputedStyle(x).opacity!='0').map(x=>x.innerText).join(' ')")
    L = e("__mvp.LUGAR")

    # ---------- início ----------
    ok(e("__mvp.G.modo") == 'inicio' and 'Novo jogo' in opcoes(), 'abre na tela de início com "Novo jogo"')
    ok(e("document.getElementById('cenaFundo').naturalWidth") >= 1920, 'a pintura do menu inicial carrega')
    pg.screenshot(path=os.path.join(FOTOS, 'inicio.png'))
    esp(300); tecla('Enter', 400)
    L0 = e("document.getElementById('crLista').innerText"); ok(e('__mvp.CRI.aberto()') and all(r in L0 for r in ('Humano', 'Escamado', 'Casco')), 'Novo jogo abre a criação de personagem, com as três raças')
    pg.screenshot(path=os.path.join(FOTOS, 'raca.png'))
    tecla('KeyC', 600)
    ok(e("__mvp.G.modo") == 'abertura', 'o jogo novo começa pela abertura (a história do mundo)')
    pg.screenshot(path=os.path.join(FOTOS, 'abertura.png'))
    tecla('KeyE', 600)
    ok(e("__mvp.G.modo") == 'abertura', 'E passa para o próximo quadro da abertura')
    tecla('Escape', 500)
    ok(e("__mvp.G.modo") == 'jogo' and e("__mvp.eu.raca") == 'humano', 'Esc pula a abertura e o jogo de humano começa')
    ok(e("!__mvp.eu.corpo.eq.mochila && !__mvp.eu.corpo.eq.tronco && !__mvp.eu.corpo.eq.pes && __mvp.eu.corpo.eq.pernas && __mvp.eu.corpo.eq.pernas.id") == 'tanga', 'começa como saiu da prisão: trapo nas pernas, descalço, sem camisa e sem mochila')
    pg.screenshot(path=os.path.join(FOTOS, 'preso.png'))
    # ---------- o boneco em camadas (heroi.js): só aparece o que está vestido ----------
    def veste(pecas):   # veste e espera as folhas dessas peças chegarem; devolve as camadas que estão no corpo
        e("(p=>{const q=__mvp.eu.corpo.eq; for (const s in p) q[s]=p[s]?__mvp.novoItem(p[s]):null; q.pernas=q.pernas||__mvp.novoItem('tanga')})(%s)" % json.dumps(pecas))
        antes = None; esp(500)
        for _ in range(60):
            esp(100); u = e("(()=>{const u=__mvp.vesteEu(); return u&&{c:u.camadas, prontas:__mvp.HEROI.estado().chegou,topo:u.camadas.filter(k=>/_t$/.test(k)).length}})()")
            if u and u['prontas'] and u['c'] == antes: break
            antes = u and u['c']
        cara = [k for k in antes or [] if k[0] in '@%']      # as peças da cabeça (aparencia.js); o cabelo alto termina em _t
        return [k for k in antes or [] if k not in cara], any(k.endswith('_t') for k in cara), any('_rosto' in k for k in cara)
    # um chapéu esconde o cabelo alto (camada 'topo'); sem chapéu, ele aparece
    ok(veste({}) == (['base', 'trapo'], True, True), 'o prisioneiro é desenhado só com o corpo e o trapo (sem mochila nem botas)')
    ok(veste({'cabeca': 'chapeu'}) == (['base', 'trapo'], False, True), 'de chapéu, o cabelo alto não fura a copa')
    ok(veste({'cabeca': None, 'pes': 'botas', 'tronco': 'bata', 'mochila': 'bolsos'}) == (['base', 'trapo', 'botas', 'camisa', 'mochila'], True, True), 'vestido, entram as botas, a camisa e a mochila')
    formas = {'colete': 'colete', 'brigantina': 'colete', 'jaqueta': 'jaqueta', 'placas': 'placas', 'tunica': 'tunica', 'sobretudo': 'sobretudo'}
    erradas = [i for i, f in formas.items() if f not in veste({'tronco': i})[0]]
    ok(not erradas, f'cada roupa de tronco tem a forma dela: colete, jaqueta, peitoral, túnica, sobretudo ({erradas})')
    ok('calca' in veste({'tronco': 'jaqueta', 'pernas': 'grevas'})[0] and e("__mvp.vesteEu().camadas.indexOf('grevas')") > e("__mvp.vesteEu().camadas.indexOf('calca')"), 'as caneleiras de ferro vão por cima da calça')
    e("__mvp.eu.corpo.eq.pernas=__mvp.novoItem('tanga')")
    esp(300); pg.screenshot(path=os.path.join(FOTOS, 'vestido.png'))
    ok('sandalia' in veste({'pes': 'sandalias'})[0], 'sandália é desenhada como sandália, não como bota')
    e("(()=>{const c=__mvp.eu.corpo; c.eq.pes=null; c.eq.tronco=null; c.eq.mochila=null})()"); esp(200)
    # ---------- clima: sol, frio e areia quente ----------
    e("__mvp.G.min = 12*60"); esp(200)
    c0 = e("__mvp.clima()")
    ok(c0['sol'] > 0.9 and c0['chao'], 'ao meio-dia, sem camisa e descalço: o sol pega na pele e a areia queima os pés')
    e("__mvp.eu.corpo.eq.cabeca=__mvp.novoItem('chapeu'); __mvp.eu.corpo.eq.tronco=__mvp.novoItem('tunica'); __mvp.eu.corpo.eq.pes=__mvp.novoItem('sandalias')")
    c1 = e("__mvp.clima()")
    ok(c1['sol'] < 0.2 and not c1['chao'], f'chapéu e túnica protegem do sol e sandália protege os pés ({c1["sol"]:.2f})')
    e("__mvp.eu.corpo.eq.cabeca=null; __mvp.eu.corpo.eq.tronco=null; __mvp.eu.corpo.eq.pes=null; __mvp.G.queima=0")
    q0 = e("__mvp.G.queima"); esp(4000)
    ok(e("__mvp.G.queima") > q0, 'pele exposta no sol vai queimando')
    e("__mvp.G.min = 23*60"); esp(200)
    f0 = e("__mvp.clima().frio")
    ok(f0 > 0.6, f'de noite, só de trapo, faz frio ({f0:.2f})')
    e("__mvp.eu.corpo.eq.tronco=__mvp.novoItem('sobretudo'); __mvp.eu.corpo.eq.pernas=__mvp.novoItem('calca'); __mvp.eu.corpo.eq.pes=__mvp.novoItem('botas')")
    f1 = e("__mvp.clima().frio")
    ok(f1 < 0.1, f'sobretudo, calça e botas esquentam ({f1:.2f})')
    e("__mvp.eu.corpo.eq.tronco=null; __mvp.eu.corpo.eq.pernas=__mvp.novoItem('tanga'); __mvp.eu.corpo.eq.pes=null")
    fg = e("(()=>{const f=__mvp.M.fogos.find(f=>f&&f.fogo); return [f.x,f.y]})()")
    vai(fg[0] + 80, fg[1] + 40)
    ok(e("__mvp.clima().frio") == 0, 'perto da fogueira não faz frio')
    e("__mvp.abrePainel('personagem')"); esp(300)
    tx = e("document.getElementById('painel').innerText")
    ok('Frio' in tx and 'Sol' in tx and 'Descalço' in tx, 'o painel do corpo mostra o sol, o frio e os pés')
    fecha_tudo(); e("__mvp.G.min = 8*60; __mvp.G.queima = 0"); esp(200)
    # a fogueira acima pode ser a do acampamento: bandido que viu você volta para casa
    e("(()=>{const m=__mvp; for(const b of m.bandidos) if(b.ia==='luta'){b.ia='ronda'; b.x=b.casa.x; b.y=b.casa.y; b.alvoLuta=null;} for(const f of m.gente) if(f.fera&&f.casa&&f.ia==='luta'){f.ia='ronda'; f.x=f.casa.x; f.y=f.casa.y;} m.eu.estado='livre'; m.eu.acao=null; m.eu.vida=1; m.eu.sangra=0; m.eu.ifr=3; m.eu.ferida={cabeca:0,tronco:0,pernas:0}})()")
    mo = e("(()=>{const c=__mvp.G.noChao.find(c=>c.id==='bolsos'); return c && [c.x,c.y]})()")
    ok(bool(mo) and e("Math.hypot(%d-__mvp.LUGAR.poco.x, %d-__mvp.LUGAR.poco.y)" % (mo[0], mo[1])) < 600, 'uma mochila velha largada perto do poço')
    e(f"__mvp.eu.x={mo[0]}; __mvp.eu.y={mo[1]}-12"); esp(400)
    ok('mochila' in dica().lower(), 'perto dela aparece "Pegar mochila velha"')
    if 'mochila' not in dica().lower():
        print('   diag mochila:', e("[document.getElementById('dicaTexto').textContent, document.getElementById('dica').className, __mvp.G.modo, __mvp.G.menu&&__mvp.G.menu.tipo, !!__mvp.PN.aberto, !!__mvp.G.fala, !!__mvp.G.evento, __mvp.eu.estado, __mvp.eu.sub, Math.round(__mvp.eu.x), Math.round(__mvp.eu.y), JSON.stringify(__mvp.G.noChao.filter(c=>c.id==='bolsos'))]"))
        if os.environ.get('PARA'): raise SystemExit
    if os.environ.get('SOCOMECO'): raise SystemExit
    tecla('KeyE', 400)
    ok(e("__mvp.eu.corpo.eq.mochila && __mvp.eu.corpo.eq.mochila.id") == 'bolsos' and e("__mvp.eu.corpo.grade.gw") == 6, 'E pega e já veste a mochila nas costas (a grade cresce)')
    e("__mvp.abrePainel('mundo')"); esp(400)
    ok(e("document.querySelectorAll('.mundoLista li:not(.fechada)').length") >= 6, 'a aba Mundo do diário já tem as primeiras páginas')
    pg.screenshot(path=os.path.join(FOTOS, 'mundo.png')); tecla('Escape', 300)

    # ---------- andar: aceleração suave e corrida ----------
    pg.keyboard.down('KeyD'); esp(60)
    v1 = e("__mvp.eu.vx"); esp(400)
    v2 = e("__mvp.eu.vx"); pg.keyboard.up('KeyD'); esp(60)
    v3 = e("__mvp.eu.vx")
    ok(0 < v1 < v2 and v3 < v2, 'andar acelera e para de leve (sem parar seco)')
    pg.keyboard.down('ShiftLeft'); pg.keyboard.down('KeyS'); esp(600)
    ok(e("__mvp.eu.correndo") and e("__mvp.quadroDe(__mvp.eu)").startswith('corre'), 'Shift corre, com os quadros de corrida')
    pg.keyboard.up('KeyS'); pg.keyboard.up('ShiftLeft'); esp(300)
    y0 = e("__mvp.eu.y"); e("__pad.axes[1]=-1"); esp(500); e("__pad.axes[1]=0"); esp(200)
    ok(e("__mvp.eu.y") < y0 - 20, 'analógico do controle anda')

    # ---------- passos presos no chão (sem deslizar) e pegadas ----------
    # num trecho vazio do deserto, longe de gente e de lugares (o Poço mudou de lugar na v46)
    livre = e("(()=>{for(let y=1800;y<5200;y+=60){const ok=__mvp.M.coisas.every(c=>c.chao||c.x<19800||c.x>21200||Math.abs(c.y-y)>120); if(ok) return y;} return 1800})()")
    e(f"__mvp.eu.x = 20000; __mvp.eu.y = {livre}; __mvp.eu.vx = __mvp.eu.vy = 0")
    pg.keyboard.down('KeyD'); esp(900); pg.keyboard.up('KeyD'); esp(400)   # aquece (a primeira vez que desenha os passos)
    e(f"__mvp.eu.x = 20000; __mvp.eu.y = {livre}; __mvp.eu.vx = __mvp.eu.vy = 0; __mvp.eu.ferida.pernas = 0; __mvp.eu.vida = 1")   # um bandido pode ter acertado a perna antes: mancando, o passo muda
    e("window.__s=[];(function f(){__s.push([__mvp.eu.x,__mvp.eu.y,__mvp.eu.ph,__mvp.eu.dir,__mvp.eu.anda,__mvp.eu.correndo]); if(__s.length<150) requestAnimationFrame(f)})()")
    pg.keyboard.down('KeyD'); esp(2600); pg.keyboard.up('KeyD'); esp(300)
    # cada quadro do passo avança o corpo o tanto que o pé apoiado anda nele (o pé não escorrega)
    # soma o que o corpo andou e o que os quadros do passo pedem (vale também quando o navegador pula quadros)
    erro = e("""(()=>{const Q=__mvp.PASSO_Q; let andou=0,pede=0,n=0,a=null;
      for(const s of __s.slice(30)){ const [x,y,ph,dir,anda,cor]=s; if(anda&&a&&a[4]&&a[5]===cor&&a[3]===dir&&ph>=a[2]){ const T=Q[dir][cor?'corre':'passo'];
          andou+=Math.hypot(x-a[0],y-a[1]); for(let p=a[2];p<ph-1e-9;){ const f=Math.min(ph,Math.floor(p)+1); pede+=(f-p)*T[Math.floor(p)%8]; n+=f-p; p=f; } } a=s; }
      return n>4 ? Math.abs(andou-pede)/n : 99})()""")
    ok(erro < 0.5, 'a perna anda no ritmo do chão: o pé apoiado escorrega %.2f px por quadro' % erro)
    # mancar: com a perna esquerda machucada, o passo na perna esquerda é curto e o corpo afunda nele
    e(f"__mvp.eu.x = 20000; __mvp.eu.y = {livre}; __mvp.eu.ferida.pernas = 0.7; __mvp.eu.ferida.lado = 'e'")
    esp(2500)   # a folha do ferido chega
    e("window.__m=[];(function f(){__m.push([__mvp.FER.quadro(__mvp.eu),__mvp.eu.anda]); if(__m.length<120) requestAnimationFrame(f)})()")
    pg.keyboard.down('KeyD'); esp(2000); pg.keyboard.up('KeyD'); esp(300)
    qs = e("[...new Set(__m.filter(m=>m[1]).map(m=>m[0]))]")
    ok(len(qs) >= 6 and all(q and q.startswith('mancae') for q in qs), 'com a perna esquerda machucada ele manca, com o desenho próprio (%d quadros do passo)' % len(qs))
    e("__mvp.eu.ferida.pernas = 0")
    ok(e("__mvp.G.pegadas.length") >= 2, 'os pés deixam pegadas na areia')

    # ---------- zoom ----------
    z0 = e("__mvp.TELA.esc"); tecla('KeyX', 200)
    ok(e("__mvp.TELA.esc") == z0 + 1, 'X aproxima (zoom em níveis inteiros)')
    pg.screenshot(path=os.path.join(FOTOS, 'zoom_perto.png'))
    tecla('KeyZ', 150); tecla('KeyZ', 150)
    ok(e("__mvp.TELA.esc") == z0 - 1, 'Z afasta')
    pg.screenshot(path=os.path.join(FOTOS, 'zoom_longe.png'))
    tecla('KeyZ', 150); ok(abs(e("__mvp.TELA.esc") - 2 / 3) < .01, 'e mais um degrau, o mais longe')
    botao(7)
    ok(e("__mvp.PN.aberto && __mvp.PN.aba") == 'mapa', 'RT no zoom mais longe abre o mapa')
    px = e("""(()=>{const B=__mvp.TUNEL.box, U=__mvp.MURALHA, cor=(im,x,y)=>{const c=im.getContext('2d').getImageData(Math.floor(x*im.width/__mvp.MW),Math.floor(y*im.height/__mvp.MH),1,1).data; return c[0]+c[1]+c[2]};
      const [mx,my]=__mvp.estica(U.x0,(U.y0+U.y1)/2), tx=(B[0]+B[2])/2, ty=(B[1]+B[3])/2;
      const s=__mvp.M.mapaSub, d=s.getContext('2d').getImageData(0,0,s.width,s.height).data, soma=[0,0]; for(let i=0;i<d.length;i+=4*97) if(d[i+3]) soma[d[i]+d[i+1]+d[i+2]>250?1:0]++;
      return [B[1]>__mvp.MH, Math.round(100*soma[1]/(soma[0]+soma[1])), cor(__mvp.M.mapa,mx,my), cor(__mvp.M.mapa,mx+600,my)]})()""")
    ok(px[0] and 3 < px[1] < 60 and px[2] < px[3] - 60, f'no mapa os túneis só aparecem lá embaixo e a muralha do Ponto Final é desenhada {px}')
    pg.screenshot(path=os.path.join(FOTOS, 'mapa.png'))
    botao(1); tecla('KeyX', 200); tecla('KeyX', 200)
    ok(e("__mvp.TELA.esc") == z0 and not e("__mvp.PN.aberto"), 'B fecha o mapa e o zoom volta')

    # ---------- menu do personagem ----------
    tecla('Tab', 400)
    ok(e("__mvp.PN.aberto && __mvp.PN.aba") == 'personagem', 'Tab abre o menu do personagem')
    tecla('ArrowLeft', 150)
    tecla('KeyE', 300)
    ok(e("__mvp.PN.aba") == 'inventario', 'E passa para a aba do inventário')
    botao(5); ok(e("__mvp.PN.aba") == 'treino', 'RB passa de aba no controle (para o Treino)')
    ok('Força' in e("document.getElementById('painel').innerText") and 'Lâminas' in e("document.getElementById('painel').innerText"), 'a aba Treino mostra atributos e habilidades')
    botao(4); tecla('Escape', 300)
    ok(not e("__mvp.PN.aberto"), 'Esc fecha o menu')

    # ---------- inventário em grade: equipar, vestir, comer ----------
    e("__mvp.guarda(__mvp.eu.corpo.grade, 'espada', 1); __mvp.guarda(__mvp.eu.corpo.grade, 'colete', 1); __mvp.eu.need.fome = 0.8")
    e("__mvp.abrePainel('inventario')"); esp(400)
    no_cursor('espada'); tecla('KeyU', 250)
    ok(e("__mvp.eu.corpo.eq.arma1 && __mvp.eu.corpo.eq.arma1.id") == 'espada' and e("__mvp.conta(__mvp.eu.corpo.grade,'faca')") == 1, 'U equipa a espada e a faca volta para a mochila')
    no_cursor('colete'); tecla('KeyU', 250)
    ok(e("__mvp.eu.corpo.eq.tronco && __mvp.eu.corpo.eq.tronco.id") == 'colete', 'vestir o colete de couro')
    no_cursor('pao'); tecla('KeyU', 1900)
    ok(e("__mvp.eu.need.fome") < 0.5, 'comer o pão pelo inventário')
    no_cursor('trapos'); tecla('Enter', 200)
    ok(e("!!__mvp.PN.mao"), 'Enter pega o item com o cursor')
    e("__mvp.PN.cur = {area:'bolsa', x:5, y:3}"); tecla('Enter', 200)
    ok(e("__mvp.eu.corpo.grade.l.some(x=>x.it.id==='trapos' && x.x===5 && x.y===3)"), 'e solta em outra casa da grade')
    e("__mvp.PN.cur = {area:'bolsa', x:0, y:0}"); e("__mvp.abrePainel('inventario')"); esp(300)
    pg.screenshot(path=os.path.join(FOTOS, 'inventario.png'))
    e("__mvp.abrePainel('personagem')"); esp(300)
    pg.screenshot(path=os.path.join(FOTOS, 'personagem.png'))
    tecla('Escape', 300)

    # ---------- Zuleica: tarefa e loja lado a lado ----------
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70)
    ok('Zuleica' in dica(), 'perto dela aparece "Falar com a Zuleica"')
    tecla('KeyE', 300); fala_ate_menu()
    ok(e("__mvp.G.menu && __mvp.G.menu.tipo") == 'escolha' and 'Negociar' in opcoes(), 'depois da fala aparecem as escolhas')
    e("__mvp.eu.corpo.cunhas = 90; __mvp.abasteceLojas(true)"); escolhe('Negociar'); esp(300)
    ok(e("__mvp.PN.aberto && !!__mvp.PN.loja"), 'Negociar abre a mochila ao lado da loja')
    pg.screenshot(path=os.path.join(FOTOS, 'loja.png'))
    e("__mvp.PN.cur = {area:'loja', x:0, y:0}")
    item0 = e("__mvp.PN.loja.grade.l.find(x=>x.x===0&&x.y===0).it.id")
    s0 = e("__mvp.eu.corpo.cunhas"); tecla('KeyU', 250)
    ok(e("__mvp.eu.corpo.cunhas") < s0 and e(f"__mvp.conta(__mvp.eu.corpo.grade,'{item0}')") >= 1, 'U na loja compra direto para a mochila')
    e("(()=>{const l=__mvp.PN.loja.grade.l,o=l.find(o=>{const d=__mvp.ITENS[o.it.id];return d.w===1&&d.h===1})||l[0];__mvp.PN.cur={area:'loja',x:o.x,y:o.y}})()"); tecla('Enter', 200)   # uma peça pequena: a do canto é a maior da loja
    livre = e("""(()=>{const g=__mvp.eu.corpo.grade; for(let y=0;y<g.gh;y++)for(let x=0;x<g.gw;x++) if(!g.l.some(e=>{const d=__mvp.ITENS[e.it.id];const w=e.it.gira?d.h:d.w,h=e.it.gira?d.w:d.h;return x>=e.x&&x<e.x+w&&y>=e.y&&y<e.y+h})) return [x,y]; return null})()""")
    s1 = e("__mvp.eu.corpo.cunhas")
    e(f"__mvp.PN.cur = {{area:'bolsa', x:{livre[0]}, y:{livre[1]}}}"); tecla('Enter', 250)
    ok(e("__mvp.eu.corpo.cunhas") < s1, 'arrastar da loja para a mochila compra')
    no_cursor('faca')
    s2 = e("__mvp.eu.corpo.cunhas"); tecla('KeyU', 250)
    ok(e("__mvp.eu.corpo.cunhas") > s2 and e("__mvp.conta(__mvp.eu.corpo.grade,'faca')") == 0, 'U na faca, com a loja aberta, vende')
    tecla('Escape', 300); fecha_tudo()

    # ---------- catar e a primeira tarefa ----------
    e("__mvp.eu.corpo.cunhas = 0")
    for i in range(5):
        m = e(f"[__mvp.M.MONTES[{i}].x, __mvp.M.MONTES[{i}].y]")
        vai(m[0], m[1] + 60)
        if i == 0:
            ok(dica() == 'Catar sucata', 'perto do monte aparece "Catar sucata"')
        tecla('KeyE', 300)
        if i == 0:
            ok(e("__mvp.eu.estado") == 'cata' and e("__mvp.quadroDe(__mvp.eu)").startswith(('agachado', 'terra')), 'catar agacha e leva um tempo')
            pg.screenshot(path=os.path.join(FOTOS, 'catando.png'))
        esp(1500)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'sucata')") >= 5, 'cinco montes dão pelo menos cinco pedaços de sucata')
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70)
    tecla('KeyE', 300); fala_ate_menu(); escolhe('Entregar cinco pedaços de sucata'); fala_ate_menu()
    ok(e("__mvp.tem(__mvp.eu.corpo,'cantil') && __mvp.eu.corpo.agua===4 && __mvp.G.q.ferr===1"), 'entregar dá o cantil cheio e começa a tarefa da caixa')

    # ---------- luta: combo, rolamento, golpe carregado ----------
    vai(3000, 4000)
    e("(()=>{window.__c=[];let k='';const t0=performance.now();(function f(){const m=__mvp,a=m.eu.acao,s=m.eu.estado+(a?' '+a.n:'')+' '+m.G.modo;if(s!==k){k=s;__c.push([Math.round(performance.now()-t0),s])}if(performance.now()-t0<2500)requestAnimationFrame(f)})()})()")
    tecla('KeyJ', 60)
    ok(e("__mvp.eu.estado") == 'golpe', 'J golpeia na hora')
    d = e("__mvp.eu.acao.dur")
    ok(d <= 0.45, 'golpe leve de espada é rápido (%.2f s)' % d)
    tecla('KeyJ', 150); tecla('KeyJ', 150); esp(150)
    emendou = e("__c.some(([,s])=>s.startsWith('golpe 1'))")   # olha o caminho todo, não um instante só
    ok(emendou, 'apertar de novo emenda o combo'); emendou or print('   diag combo:', e("JSON.stringify(__c)"), e("[__mvp.eu.fol, __mvp.eu.corpo.eq.arma1 && __mvp.eu.corpo.eq.arma1.id, __mvp.eu.x, __mvp.eu.y].join()"))
    esp(700)
    tecla('Space', 60)
    ok(e("__mvp.eu.estado") == 'rola' and e("__mvp.quadroDe(__mvp.eu)").startswith('rola'), 'Espaço rola, com os quadros de rolamento')
    esp(80); ok(e("__mvp.eu.ifr") > 0, 'no meio do rolamento o golpe não pega')
    esp(700)
    pg.keyboard.down('KeyK'); esp(650)
    car = e("__mvp.eu.acao && __mvp.eu.acao.carga")
    pg.keyboard.up('KeyK'); esp(900)
    ok(car and car > 0.2, 'segurar K carrega o golpe forte')

    # golpe na corrida: correndo, o golpe vira um avanço longo
    vai(3000, 4000)
    pg.keyboard.down('ShiftLeft'); pg.keyboard.down('KeyD'); esp(700); pg.keyboard.press('KeyJ'); esp(60)
    ok(e("__mvp.eu.estado") == 'golpe' and e("__mvp.eu.acao.tipo") == 'corrida', 'correndo, o golpe vira golpe de corrida')
    pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); esp(900)

    # ---------- bandidos ----------
    A = L['acampamento']
    e("__mvp.eu.vida = 1; __mvp.G.min = 12*60")
    vai(A['x'] - 220, A['y'] + 100)
    e("__mvp.eu.ifr = 99")   # protegido enquanto confere a mira (quatro bandidos derrubam rápido quem fica parado)
    esp(1500)
    ok(e("__mvp.bandidos.some(b=>b.ia==='luta')"), 'de dia, os bandidos te veem e vêm para cima')
    if not e("__mvp.bandidos.some(b=>b.ia==='luta')"):
        print('   diag:', e("__mvp.bandidos.map(b=>[Math.round(b.x-__mvp.eu.x),Math.round(b.y-__mvp.eu.y),b.ia,b.estado,b.caido])"), e("[__mvp.eu.agachado,__mvp.eu.caido,!!__mvp.G.evento,__mvp.escuridao(),__mvp.G.modo]"))
    tecla('KeyQ', 200)
    if not e("!!__mvp.eu.trava"):
        print('   diag trava:', e("__mvp.bandidos.map(b=>[Math.round(b.x-__mvp.eu.x),Math.round(b.y-__mvp.eu.y),b.ia])"))
        esp(500); tecla('KeyQ', 200)
    ok(e("!!__mvp.eu.trava"), 'Q trava a mira num bandido')
    esp(900)
    pg.screenshot(path=os.path.join(FOTOS, 'luta.png'))
    # aparo: o bandido golpeia e o jogador bloqueia na hora certa
    e("""(()=>{const m=__mvp,b=m.bandidos[0]; m.G.flechas.length=0; m.eu.st={}; m.eu.vida=1; m.eu.ifr=0; m.eu.estado='livre'; m.eu.acao=null; m.eu.trava=b; m.eu.fol=1;
       m.bandidos.slice(1).forEach((o,i)=>{o.x=m.eu.x-900-i*60; o.cd=99;}); b.x=m.eu.x+70; b.y=m.eu.y; b.vx=0; b.vy=0; b.ia='luta'; b.estado='livre'; b.acao=null; b.fol=1;
       m.eu.ang=Math.atan2(70,0); b.ang=Math.atan2(-70,0);  b.cd=99; b.plano=0; window.__b0=b;})()""")
    e("__mvp.comecaGolpe(__b0,'leve',0); __b0.cd=99"); pg.keyboard.down('KeyL'); esp(500); pg.keyboard.up('KeyL')
    if not (e("__b0.estado") == 'atordoado' or e("__b0.aberto") > 0):
        print('   diag aparo:', e("[__b0.estado, __b0.acao && __b0.acao.t, __mvp.eu.estado, __mvp.eu.bloqueando, __mvp.eu.blT, __mvp.eu.vida, __mvp.eu.fol, Math.round(__b0.x-__mvp.eu.x), __b0.caido, __mvp.eu.ifr]"))
    ok(e("__b0.estado") == 'atordoado' or e("__b0.aberto") > 0, 'bloquear na hora certa apara e atordoa o bandido')
    e("__mvp.bandidos.forEach(b=>{b.cd=0.5})")
    # derrubar todos (o jogador fica sempre de pé para o teste não perder)
    luta = False
    for i in range(400):   # protegido (ifr): quem cai para a Raspagem vai preso, e preso não luta; v53: são cinco a mais (a Raspagem); a patrulha e a escolta da v54 lutam em teste_estradas.py
        e("(()=>{const m=__mvp; const b=m.bandidos.filter(b=>!b.sub&&!b.oculto&&!b.cacado&&!['patrulha','escolta','pedagio','covil','quartel','arca','serra'].includes(b.grupo)).find(b=>!b.caido); if(!b) return; m.eu.vida=1; m.eu.st={}; m.eu.sangra=0; m.eu.fol=1; m.eu.ifr=0.4; m.eu.caido=false; m.eu.estado='livre'; m.eu.acao=null; m.G.min=12*60;"
          " m.eu.ifr=3; m.eu.x=b.x-70; m.eu.y=b.y+2; m.eu.vx=m.eu.vy=0; m.eu.ang=Math.atan2(70,0); m.eu.trava=b; b.blTempo=0;})()")
        tecla('KeyK' if i % 4 == 0 else 'KeyJ', 320)
        if i == 8:
            luta = e("__mvp.bandidos.some(b=>b.vida<1)")
        if e("__mvp.bandidos.filter(b=>!b.sub&&!b.oculto&&!b.cacado&&!['patrulha','escolta','pedagio','covil','quartel','arca','serra','estrada'].includes(b.grupo)).every(b=>b.caido)"):
            break
    ok(luta, 'os golpes ferem os bandidos')
    ok(e("__mvp.bandidos.filter(b=>!b.sub&&!b.oculto&&!b.cacado&&!['patrulha','escolta','pedagio','covil','quartel','arca','serra','estrada'].includes(b.grupo)).every(b=>b.caido)"), 'dá para derrubar os quatro bandidos, o Brasa também')
    ok(e("__mvp.bandidos[3].furia"), 'na metade da vida o Brasa se enfurece (maça em fogo)')
    ok(e("__mvp.G.lendas.brasaViva") == None, 'a lendária do Brasa ainda não saiu')
    e("__mvp.bandidos.slice(0,3).forEach((b,i)=>{b.x=__mvp.bandidos[3].casa.x+700+i*80; b.y=__mvp.bandidos[3].casa.y+300}); __mvp.bandidos.forEach((b,i)=>{ if(i>4 && b.caido && Math.hypot(b.x-__mvp.bandidos[3].casa.x, b.y-__mvp.bandidos[3].casa.y)<900) b.y+=1500; }); __mvp.bandidos[3].x=__mvp.bandidos[3].casa.x; __mvp.bandidos[3].y=__mvp.bandidos[3].casa.y")   # os outros caídos longe, para revistar só o Brasa
    bb = e("[__mvp.bandidos[3].x, __mvp.bandidos[3].y]")
    vai(bb[0] + 20, bb[1] + 50); e("__mvp.G.parada = 0; __mvp.G.lento = 0"); esp(300)
    ok(dica().startswith('Revistar'), 'perto do caído aparece "Revistar"')
    if not dica().startswith('Revistar'): print('   diag revistar:', dica(), e("[__mvp.bandidos.map(b=>b.caido).join(','), __mvp.bandidos[3].revistado, __mvp.eu.estado, !!__mvp.G.fala, !!__mvp.G.menu, !!__mvp.G.evento, __mvp.G.modo, __mvp.PN.aberto, __mvp.G.min/60, (__mvp.pertoDe()||{}).usa, __mvp.eu.caido, __mvp.eu.bloqueando, __mvp.G.parada, !!__mvp.eu.carrega, __mvp.G.lento]"))
    print('   antes de revistar:', e("(()=>{const p=__mvp.pertoDe(); return [p&&p.usa, p&&p.ref&&p.ref.nome, p&&p.ref&&p.ref.chefe, __mvp.bandidos.map(b=>[Math.round(b.x),Math.round(b.y),b.caido,b.revistado]).join('|'), Math.round(__mvp.eu.x), Math.round(__mvp.eu.y), __mvp.G.lendas.brasaViva]})()"))
    e("window.__antes = __mvp.eu.corpo.grade.l.slice()")
    s0 = e("__mvp.eu.corpo.cunhas"); tecla('KeyE', 300)
    ok(e("__mvp.eu.corpo.cunhas") > s0, 'revistar o Brasa dá cunhas')
    print('   diag brasa:', e("[__mvp.G.lendas.brasaViva, __mvp.bandidos[3].revistado, __mvp.G.noChao.filter(c=>c.it).map(c=>c.it.lend||c.it.id).join(',')]"))
    ok(e("__mvp.G.lendas.brasaViva === 1 && (__mvp.eu.corpo.grade.l.some(x=>x.it.lend==='brasaViva') || __mvp.G.noChao.some(c=>c.it && c.it.lend==='brasaViva'))"),
       'revistar o Brasa dá a lendária Brasa Viva')
    e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>__antes.includes(x) || x.it.lend==='brasaViva' || x.it.id==='cunha')")   # o saque sorteado pode encher a mochila pequena: fica só a lendária e as cunhas
    e("window.__tirou = __mvp.eu.corpo.grade.l.filter(x=>['mochLona','maca','sucata'].includes(x.it.id)); __mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>!__tirou.includes(x))")   # a mochila pequena não pode decidir o teste: a caixa precisa caber (o resto volta depois de devolver)
    cx = e("[__mvp.M.caixaF.x, __mvp.M.caixaF.y]")
    vai(cx[0], cx[1] + 40); tecla('KeyE', 300)
    if not e("__mvp.tem(__mvp.eu.corpo,'ferramentas')"):
        print('   diag caixa:', dica(), e("document.getElementById('aviso').textContent"), e("[__mvp.eu.caido, __mvp.eu.estado, !!__mvp.G.evento, __mvp.eu.corpo.grade.w, __mvp.eu.corpo.grade.h, __mvp.eu.corpo.grade.l.map(o=>o.it.id+'@'+o.x+','+o.y).join(' ')]"))
    ok(e("__mvp.tem(__mvp.eu.corpo,'ferramentas')"), 'pegar a caixa de ferramentas no acampamento')
    e("__mvp.G.min = 12*60")
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70)
    tecla('KeyE', 300); fala_ate_menu(); escolhe('Devolver a caixa de ferramentas'); fala_ate_menu()
    ok(e("__mvp.tem(__mvp.eu.corpo,'lampiao') && __mvp.G.q.ferr===2"), 'devolver a caixa dá o lampião')
    e("__tirou.forEach(x=>__mvp.guardaIt(__mvp.eu.corpo.grade, x.it))")

    # ---------- Posto da Ferrugem: armeiro e a tarefa do Brasa ----------
    vai(e("__mvp.armeiro.x"), e("__mvp.armeiro.y") + 70)
    ok('Ruço' in dica(), 'no Posto da Ferrugem: "Falar com o Mestre Ruço"')
    tecla('KeyE', 300); fala_ate_menu()
    ok(e("__mvp.G.q.chefe") >= 1, 'o Mestre Ruço pede para derrubar o Brasa')
    tecla('Escape', 300)
    e("(()=>{const b=__mvp.bandidos[3]; if(__mvp.G.q.chefe===1) __mvp.G.q.chefe=2;})()")
    tecla('KeyE', 300); fala_ate_menu()
    s0 = e("__mvp.eu.corpo.cunhas")
    if 'Contar do Brasa' in opcoes():
        escolhe('Contar do Brasa'); fala_ate_menu()
    ok(e("__mvp.G.q.chefe") == 3 and e("__mvp.eu.corpo.cunhas") >= s0 + 25, 'contar do Brasa rende vinte e cinco cunhas')
    fecha_tudo()

    # ---------- raridade, efeitos, pelas costas, lendária escondida ----------
    # v55: o Brasa caiu de vez. Para os testes de luta daqui em diante, o bando dele volta ao acampamento (o mundo que muda fica em teste_mundo.py)
    e("(()=>{const D=__mvp.G.donos; D.l.acampamento.dono='brasa'; D.brasaCaiu=0; __mvp.bandidos.slice(0,4).forEach(b=>{b.oculto=false; b.casa=b.casa0||b.casa;});})()")
    it = e("(()=>{const it=__mvp.novoItem('sabre',1,{rar:2,ef:'gelo'}); return [__mvp.nomeIt(it)]})()")[0]
    ok(it == 'Sabre gelado', 'arma rara com efeito ganha nome próprio (%s)' % it)
    raros = e("(()=>{let n=0; for(let i=0;i<400;i++){ if(__mvp.sorteia('espada',1).rar) n++ } return n})()")
    ok(20 < raros < 160, 'bandido às vezes tem arma incomum ou rara (%d em 400)' % raros)
    e("(()=>{const m=__mvp,b=m.bandidos[0]; Object.assign(b,{caido:false,vida:1,ia:'luta',estado:'atordoado',acao:{t:0,dur:9},st:{},bloqueando:false,ifr:0}); b.x=b.casa.x; b.y=b.casa.y; m.eu.ang=Math.atan2(70,0); m.eu.trava=b; m.eu.estado='livre'; m.eu.acao=null;"
      " m.eu.corpo.eq.arma1=m.novoItem('sabre',1,{rar:2,ef:'gelo'}); m.bandidos.slice(1).forEach(o=>{o.caido=true}); window.__b0=b; window.__gp=m.guardas.map(g=>[g.x,g.y]); m.guardas.forEach(g=>{g.x+=4000; g.alvoLuta=null; g.trava=null});})()")
    vai(e("__b0.x") - 70, e("__b0.y"))
    viz = "(()=>{const m=__mvp,b=__b0; return [Math.round(b.x-m.eu.x),Math.round(b.y-m.eu.y),b.estado,m.FERAS.filter(f=>!f.caido&&Math.hypot(f.x-m.eu.x,f.y-m.eu.y)<300).map(f=>f.tipo||f.nome)]})()"
    e("__mvp.eu.x=__b0.x-70; __mvp.eu.y=__b0.y; __mvp.eu.vx=__mvp.eu.vy=0; __mvp.eu.ang=Math.atan2(70,0); __mvp.eu.trava=__b0; __mvp.comecaGolpe(__mvp.eu,'leve',0)"); esp(500)
    ok(e("!!(__b0.st && __b0.st.gelo)"), 'o sabre gelado deixa o bandido lento')
    if not e("!!(__b0.st && __b0.st.gelo)"): print('   diag sabre:', e(viz))
    e("__b0.vida=1; __b0.aberto=0; __b0.caido=false; __b0.st={}; __b0.estado='dano'; __b0.acao={t:0,dur:9}; __mvp.eu.corpo.eq.arma1=__mvp.novaLendaria('brasaViva'); __mvp.eu.estado='livre'; __mvp.eu.acao=null; __mvp.eu.x=__b0.x-70; __mvp.eu.y=__b0.y; __mvp.eu.vx=__mvp.eu.vy=0; __mvp.eu.trava=__b0; __mvp.eu.ang=Math.atan2(70,0); __mvp.comecaGolpe(__mvp.eu,'leve',0)")
    esp(700); v1 = e("__b0.vida"); esp(1200)
    ok(e("!!(__b0.st && __b0.st.fogo)") or e("__b0.vida") < v1, 'a Brasa Viva põe fogo, que vai queimando')
    ok(e("__b0.vida") < v1, 'o fogo tira vida sem novo golpe')
    pg.screenshot(path=os.path.join(FOTOS, 'fogo.png'))
    # pelas costas: o bandido de ronda, de costas, sem te ver
    e("(()=>{const m=__mvp,b=__b0; m.bandidos.forEach(o=>{if(o!==b){o.caido=true}}); b.x=b.casa.x; b.y=b.casa.y; Object.assign(b,{vida:1,caido:false,aberto:0,ia:'ronda',estado:'livre',acao:null,st:{},espera:9,bloqueando:false,blTempo:0,vx:0,vy:0,alvo:{x:b.x,y:b.y-600}}); b.ang=Math.PI; b.dir=4;"
      " m.eu.corpo.eq.arma1=m.novoItem('espada'); m.eu.trava=null; m.eu.estado='livre'; m.eu.acao=null; m.eu.agachado=true; m.eu.furtivo=3; m.eu.x=b.x; m.eu.y=b.y+50; m.eu.vx=m.eu.vy=0; m.eu.ang=Math.PI; m.cam.x=b.x-480; m.cam.y=b.y-310;})()")
    esp(100)
    print('   antes do golpe pelas costas:', e("[__b0.ia, __mvp.eu.agachado, Math.round(__b0.y-__mvp.eu.y), __mvp.eu.estado, !!__mvp.G.evento, __mvp.G.min/60]"))
    e("__b0.ang=Math.PI; __b0.dir=4; __b0.espera=9; __b0.alvo={x:__b0.x,y:__b0.y-600}; __mvp.eu.x=__b0.x; __mvp.eu.y=__b0.y+50; __mvp.eu.ang=Math.PI; __mvp.comecaGolpe(__mvp.eu,'leve',0)"); esp(500)
    ok(e("__b0.vida") < 0.62, 'golpe pelas costas em quem não te viu entra inteiro (%.2f)' % e("__b0.vida"))
    if e("__b0.vida") >= 0.62: print('   diag costas:', e("[__b0.ia, __b0.ang, __b0.estado, __mvp.eu.estado, Math.round(__b0.y-__mvp.eu.y)]"))
    e("__mvp.bandidos.forEach(b=>{b.caido=false; b.vida=1; b.ia='ronda'; b.st={}; b.x=b.casa.x; b.y=b.casa.y}); __mvp.eu.agachado=false; __mvp.guardas.forEach((g,i)=>{g.x=__gp[i][0]; g.y=__gp[i][1]})")
    # a Presa da Ossada não fica mais jogada no chão: cai da primeira Couraça derrubada (aqui, posta à mão para testar pegar)
    ok(e("!__mvp.G.noChao.some(c=>c.it && c.it.lend==='presa')"), 'a lança lendária não está jogada no chão no começo')
    e("(()=>{const o=__mvp.LUGAR.ossada; __mvp.G.noChao.push({id:'lanca',q:1,x:o.x+20,y:o.y+120,it:__mvp.novaLendaria('presa'),brilha:true})})()")
    pr = e("(()=>{const c=__mvp.G.noChao.find(c=>c.it && c.it.lend==='presa'); return c ? [c.x,c.y] : null})()")
    if pr:
        e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>x.it.id==='cantil')")
        vai(pr[0], pr[1] + 40)
        print('   dica na ossada:', dica())
        tecla('KeyE', 400)
        ok(e("__mvp.G.lendas.presa") == 1, 'pegar a Presa da Ossada')
        e("__mvp.eu.corpo.eq.cabeca=__mvp.novoItem('capacete'); __mvp.eu.corpo.eq.arma1=__mvp.novoItem('espada'); __mvp.eu.corpo.eq.arma2=null")
        vai(3200, 4000); pg.keyboard.down('KeyS'); esp(500); pg.keyboard.up('KeyS'); esp(200)
        pg.screenshot(path=os.path.join(FOTOS, 'capacete_espada.png'))
        e("__mvp.eu.corpo.eq.cabeca=__mvp.novoItem('chapeu')"); pg.keyboard.down('KeyD'); esp(500); pg.keyboard.up('KeyD'); esp(100)
        pg.screenshot(path=os.path.join(FOTOS, 'chapeu.png'))
        e("__mvp.abrePainel('inventario')"); esp(300)
        e("__mvp.guardaIt(__mvp.eu.corpo.grade, __mvp.novoItem('sabre',1,{rar:2,ef:'gelo'}))"); e("__mvp.abrePainel('inventario')"); esp(300)
        pg.screenshot(path=os.path.join(FOTOS, 'raras.png'))
        tecla('Escape', 300)

    # ---------- mineração ----------
    fecha_tudo()
    e("__mvp.G.min = 12*60; __mvp.bandidos.forEach(b=>{b.caido=true})")
    v0 = e("(()=>{const v=__mvp.M.veios.find(v=>v.min==='ferro'); return [v.x, v.y, v.carga, __mvp.M.veios.indexOf(v)]})()")
    e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>x.it.id==='cantil'); __mvp.eu.corpo.eq.mochila=__mvp.novoItem('mochCouro'); __mvp.eu.corpo.grade.gw=10; __mvp.eu.corpo.grade.gh=6")
    vai(v0[0], v0[1] + 60)
    ok('Minerar ferro' in dica() and 'picareta' in dica(), 'perto do veio: "Minerar ferro (precisa de picareta)"')
    tecla('KeyE', 300)
    ok(e("__mvp.eu.estado") != 'minera', 'sem picareta não dá para minerar')
    e("__mvp.guarda(__mvp.eu.corpo.grade, 'picareta', 1); __mvp.eu.fol = 1")
    vai(v0[0], v0[1] + 60); tecla('KeyE', 300)
    ok(e("__mvp.eu.estado") == 'minera' and e("__mvp.quadroDe(__mvp.eu)").startswith(('pancada', 'pica')), 'com a picareta, bate na pedra')
    pg.screenshot(path=os.path.join(FOTOS, 'minerando.png'))
    for _ in range(40):
        if e("__mvp.conta(__mvp.eu.corpo.grade,'ferro')") >= 1: break
        e("__mvp.eu.fol = Math.max(__mvp.eu.fol, 0.5)"); esp(200)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'ferro')") >= 1 and e("__mvp.M.veios[%d].carga" % v0[3]) == v0[2] - 1, 'sai um minério de ferro e o veio diminui')
    e("__mvp.M.veios[%d].carga = 0; __mvp.eu.estado='livre'; __mvp.eu.acao=null" % v0[3]); esp(200)
    ok('Minerar' not in dica(), 'veio esgotado não dá mais')
    e("__mvp.amanhecer(7); __mvp.G.amanheceu = __mvp.G.dia")
    ok(e("__mvp.M.veios[%d].carga" % v0[3]) == 0, 'o ferro não volta em dia ímpar (volta de dois em dois dias)')
    e("__mvp.amanhecer(8); __mvp.G.amanheceu = __mvp.G.dia")
    ok(e("__mvp.M.veios[%d].carga" % v0[3]) == 1, 'o veio volta devagar com os dias')
    cob = e("__mvp.M.veios.filter(v=>v.min==='cobre').length"); fer = e("__mvp.M.veios.filter(v=>v.min==='ferro').length")
    ok(cob < fer, 'cobre é mais raro que ferro (%d veios contra %d)' % (cob, fer))
    # o Mestre Ruço refina a arma com o minério
    e("__mvp.guarda(__mvp.eu.corpo.grade,'ferro',5); __mvp.eu.corpo.cunhas = 40; __mvp.eu.corpo.eq.arma1 = __mvp.novoItem('espada')")
    vai(e("__mvp.armeiro.x"), e("__mvp.armeiro.y") + 70); tecla('KeyE', 300); fala_ate_menu()
    ref = [o for o in opcoes() if o.startswith('Refinar')]
    ok(bool(ref), 'o Mestre Ruço oferece refinar a arma')
    if ref:
        f0 = e("__mvp.conta(__mvp.eu.corpo.grade,'ferro')"); escolhe(ref[0]); fala_ate_menu()
        ok(e("__mvp.eu.corpo.eq.arma1.rar") == 1 and e("__mvp.conta(__mvp.eu.corpo.grade,'ferro')") == f0 - 3, 'refinar gasta ferro e a espada fica incomum')
    fecha_tudo()

    # ---------- o Sarko: soltar da jaula, dar uma arma, brigar junto ----------
    e("__mvp.G.min = 12*60; __mvp.bandidos.forEach(b=>{b.caido=true; b.revistado=true})")
    jl = e("[__mvp.M.jaula.x, __mvp.M.jaula.y]")
    vai(jl[0] - 10, jl[1] + 52)
    pg.screenshot(path=os.path.join(FOTOS, 'jaula.png'))
    ok('cadeado' in dica(), 'perto da jaula: "Forçar o cadeado" (%s)' % dica())
    tecla('KeyE', 200)
    ok(e("__mvp.eu.estado") == 'abre', 'forçar o cadeado leva um tempo e faz barulho')
    esp(4800)
    ok(e("!__mvp.joca.preso") and e("!!__mvp.G.fala"), 'a jaula abre e o Sarko fala')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.guardaIt(__mvp.eu.corpo.grade, __mvp.novoItem('espada'))")
    vai(e("__mvp.joca.x"), e("__mvp.joca.y") + 60)
    ok('Sarko' in dica(), 'dá para falar com o Sarko')
    tecla('KeyE', 300); fala_ate_menu()
    dar = [o for o in opcoes() if o.startswith('Dar ')]
    ok(bool(dar), 'dá para entregar uma arma ao Sarko')
    if dar: escolhe(dar[0]); fala_ate_menu()
    ok(e("__mvp.joca.corpo.eq.arma1 && __mvp.joca.corpo.eq.arma1.id") == 'espada', 'o Sarko fica com a espada')
    fecha_tudo()
    vai(3000, 3400); e("Object.assign(__mvp.joca, { x: __mvp.eu.x - 90, y: __mvp.eu.y + 10 })"); pg.keyboard.down('KeyD'); esp(1500); pg.keyboard.up('KeyD'); esp(1200)
    ok(e("Math.hypot(__mvp.joca.x-__mvp.eu.x, __mvp.joca.y-__mvp.eu.y)") < 260, 'o Sarko vem atrás de você')
    ok(e("__mvp.eu.corpo.ajuda") > 0, 'com o Sarko junto, dá para carregar mais peso')
    pg.screenshot(path=os.path.join(FOTOS, 'joca.png'))
    AC = L['acampamento']
    vai(AC['x'] - 380, AC['y'] + 260); e("__mvp.joca.x = __mvp.eu.x - 60; __mvp.joca.y = __mvp.eu.y + 10"); esp(300)
    e("(()=>{const m=__mvp,b=m.bandidos[0]; Object.assign(b,{caido:false,vida:1,ia:'luta',estado:'livre',acao:null,st:{},aberto:0,cd:9,fol:1}); b.x=m.joca.x+160; b.y=m.joca.y; m.eu.ifr=99; window.__b0=b; window.__b0m={v:1,f:1}; clearInterval(window.__b0i); window.__b0i=setInterval(()=>{__b0m.v=Math.min(__b0m.v,b.vida);__b0m.f=Math.min(__b0m.f,b.fol)},15);})()")
    for _ in range(200):
        if e("__b0m.v < 0.95 || __b0m.f < 0.85"): break
        esp(200)
    ok(e("__b0m.v < 0.95 || __b0m.f < 0.85"), 'o Sarko briga com o bandido sozinho (acerta ou gasta a guarda dele)')
    if e("__b0.vida >= 0.95 && __b0.fol >= 0.85"): print('   diag joca:', e("[__b0.ia, __b0.estado, __mvp.joca.estado, __mvp.joca.modo, __mvp.joca.caido, __mvp.joca.alvoLuta && __mvp.joca.alvoLuta.nome, Math.round(__b0.x-__mvp.joca.x), Math.round(__b0.y-__mvp.joca.y), !!__mvp.G.fala, !!__mvp.G.evento]"))
    e("__mvp.eu.ifr=0; __b0.caido=true; __b0.ia='ronda'")
    e("__mvp.joca.caidoT=0; __mvp.joca.modo='segue'")

    # ---------- fama, furto e ferimentos (Kenshi) ----------
    fecha_tudo()
    r0 = e("__mvp.G.rep.ferrugem")
    ok(r0 > 0, 'derrubar bandidos e cumprir tarefas dá fama na Ferrugem')
    e("__mvp.mudaFama('ferrugem', 0.6)")
    e("__mvp.abreLoja('ferrugem')"); esp(300)
    ok(e("__mvp.G.lojas.ferrugem.mul") < 1, 'com fama, a armaria cobra menos')
    tecla('Escape', 300)
    e("__mvp.abrePainel('personagem')"); esp(300)
    txt = e("document.getElementById('painelCorpo').innerText")
    ok('Na Ferrugem' in txt and not re.search(r'Ferrugem\s*-?\d', txt), 'a fama aparece em palavras no menu, sem número')
    tecla('Escape', 300)
    # furto à noite no caixote do Posto 7
    e("__mvp.G.min = 23*60")
    cx = e("(()=>{const c=__mvp.M.coisas.find(c=>c.usa==='furto' && c.dono==='zuleica'); c.furtadoDia=-1; return [c.x,c.y]})()")
    e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>x.it.id==='cantil')")
    vai(cx[0], cx[1] + 50)
    ok(dica() == 'Furtar o caixote', 'à noite dá para furtar o caixote da Zuleica')
    s0 = e("__mvp.eu.corpo.cunhas"); tecla('KeyE', 200)
    ok(e("__mvp.eu.estado") == 'furta', 'furtar leva um tempo, agachado')
    esp(3000)
    ok(e("__mvp.eu.corpo.cunhas") > s0 and e("__mvp.G.suspeita") == True, 'o furto rende e a Zuleica pode desconfiar')
    # na Ferrugem, com o lampião aceso e de pé, os guardas pegam
    pego = False
    e("__mvp.mudaFama('ferrugem', -0.2)"); f0 = e("__mvp.G.rep.ferrugem")
    e("__mvp.guarda(__mvp.eu.corpo.grade,'lampiao',1); __mvp.eu.corpo.lampiaoAceso = true; __mvp.eu.corpo.cunhas = 20")
    cf = e("(()=>{const c=__mvp.M.coisas.find(c=>c.usa==='furto' && c.dono==='ferrugem'); return [c.x,c.y]})()")
    for _ in range(4):
        e("__mvp.M.coisas.find(c=>c.usa==='furto' && c.dono==='ferrugem').furtadoDia=-1")
        vai(cf[0], cf[1] + 50); e("__mvp.eu.agachado=false"); tecla('KeyE', 200); esp(2900)
        if e("!!__mvp.G.fala"): pego = True; break
    ok(pego and e("__mvp.G.rep.ferrugem") < f0 and e("__mvp.eu.corpo.cunhas") <= 10, 'pego furtando: multa e a fama cai na Ferrugem')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.eu.corpo.lampiaoAceso = false; __mvp.G.rep.ferrugem = 0.5")
    # ferimentos: perna machucada manca; a tala ajuda
    e("__mvp.G.min = 12*60; __mvp.eu.ferida = {cabeca:0, tronco:0, pernas:0}; __mvp.eu.tala=false"); vai(3000, 3400)
    pg.keyboard.down('KeyD'); esp(900); v1 = e("Math.abs(__mvp.eu.vx)"); pg.keyboard.up('KeyD'); esp(300)
    e("__mvp.machuca('pernas', 0.9)")
    pg.keyboard.down('KeyD'); esp(900); v2 = e("Math.abs(__mvp.eu.vx)"); pg.keyboard.up('KeyD'); esp(300)
    ok(v2 < v1 * 0.85, 'com a perna machucada, anda mancando (mais devagar)')
    lado = e("__mvp.eu.ferida.lado")
    e("__mvp.abrePainel('personagem')"); esp(300); tx = e("document.getElementById('painel').innerText")
    ok(lado in ('e', 'd') and ('Perna esquerda' if lado == 'e' else 'Perna direita') in tx and 'Inteiro' not in tx, 'o painel diz qual perna está machucada (e não diz "Inteiro")')
    fecha_tudo()
    if not v2 < v1 * 0.85: print('   diag perna:', v1, v2, e("[JSON.stringify(__mvp.eu.ferida), !!__mvp.G.fala, !!__mvp.G.menu, __mvp.PN.aberto, __mvp.eu.estado]"))
    e("__mvp.eu.ifr = 5; __mvp.eu.ferida.pernas = 0.9; __mvp.guarda(__mvp.eu.corpo.grade,'tala',1)"); e("__mvp.abrePainel('inventario')"); esp(300)
    no_cursor('tala'); tecla('KeyU', 300); tecla('Escape', 300)
    ok(e("__mvp.eu.tala") and e("__mvp.eu.ferida.pernas") < 0.6, 'a tala segura a perna e ela começa a sarar')
    if not e("__mvp.eu.tala"): print('   diag tala:', e("[JSON.stringify(__mvp.eu.ferida), __mvp.conta(__mvp.eu.corpo.grade,'tala'), !!__mvp.G.fala, __mvp.PN.aberto]"), texto_jogo())
    e("__mvp.eu.ferida = {cabeca:0, tronco:0, pernas:0}; __mvp.eu.tala=false")

    # ---------- mural de contratos ----------
    e("__mvp.G.min = 12*60; __mvp.G.contratos = {oferta: [{id:99,tipo:'entrega',item:'sal',q:3,para:'zuleica',paga:23,grupo:'moradores'}, {id:98,tipo:'caca',q:2,feitos:0,paga:18,grupo:'ferrugem'}], aceitos: []}")
    mu = e("(()=>{const c=__mvp.M.coisas.find(c=>c.usa==='mural'); return [c.x,c.y]})()")
    vai(mu[0], mu[1] + 60)
    ok('mural' in dica(), 'na Ferrugem tem o mural de contratos')
    tecla('KeyE', 300); fala_ate_menu()
    peg = [o for o in opcoes() if o.startswith('Pegar:')]
    ok(len(peg) == 2, 'o mural oferece serviços do dia')
    escolhe(peg[0]); fecha_tudo()
    tecla('KeyE', 300); fala_ate_menu(); escolhe([o for o in opcoes() if o.startswith('Pegar:')][0]); fecha_tudo()
    ok(e("__mvp.G.contratos.aceitos.length") == 2, 'dá para carregar dois contratos')
    ok(not re.search(r'\d', texto_jogo()), 'o aviso do contrato não mostra número')
    e("__mvp.guarda(__mvp.eu.corpo.grade,'sal',3)")
    s0 = e("__mvp.eu.corpo.cunhas")
    vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70); tecla('KeyE', 300); fala_ate_menu()
    ent = [o for o in opcoes() if 'contrato' in o]
    ok(bool(ent), 'a Zuleica aceita a entrega do contrato')
    if ent: escolhe(ent[0]); esp(300)
    ok(e("__mvp.eu.corpo.cunhas") == s0 + 23 and e("__mvp.conta(__mvp.eu.corpo.grade,'sal')") == 0, 'entregar o sal paga o que estava no papel')
    ok(not re.search(r'\d', texto_jogo()), 'a fala do pagamento diz o valor por extenso')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.G.contratos.aceitos.forEach(c=>{if(c.tipo==='caca') c.feitos=c.q})")
    vai(mu[0], mu[1] + 60); tecla('KeyE', 300); fala_ate_menu()
    rec = [o for o in opcoes() if o.startswith('Receber:')]
    ok(bool(rec), 'caçada feita: receber no mural')
    if rec: s0 = e("__mvp.eu.corpo.cunhas"); escolhe(rec[0]); ok(e("__mvp.eu.corpo.cunhas") == s0 + 18, 'a caçada paga no mural')
    fala_ate_menu(); fecha_tudo()

    # ---------- calangos: fogem, viram carne, a Dona Celeste assa ----------
    e("__mvp.G.min = 12*60")
    n = e("__mvp.CALANGOS.length")
    ok(n >= 10, 'há calangos espalhados pelo deserto (%d)' % n)
    c0 = e("[__mvp.CALANGOS[0].x, __mvp.CALANGOS[0].y]")
    vai(c0[0] - 120, c0[1]); pg.keyboard.down('ShiftLeft'); pg.keyboard.down('KeyD'); esp(350); pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); esp(300)
    ok(e("Math.hypot(__mvp.CALANGOS[0].x-%f, __mvp.CALANGOS[0].y-%f)" % (c0[0], c0[1])) > 40, 'correndo perto, o calango dispara para longe')
    pg.screenshot(path=os.path.join(FOTOS, 'calango.png'))
    e("(()=>{const m=__mvp,c=m.CALANGOS[1]; c.corre=0; c.susto=9; c.t=9; m.eu.x=c.x-60; m.eu.y=c.y; m.eu.vx=m.eu.vy=0; m.eu.estado='livre'; m.eu.acao=null; m.eu.trava=null; m.eu.ang=Math.PI/2; m.eu.corpo.eq.arma1=m.novoItem('espada'); m.comecaGolpe(m.eu,'leve',0)})()")
    for _ in range(20):
        esp(200)
        if not e("__mvp.CALANGOS[1].vivo"): break
    ok(not e("__mvp.CALANGOS[1].vivo") and e("__mvp.G.noChao.some(c=>c.id==='carneCrua')"), 'um golpe pega o calango e sobra a carne no chão')
    e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>x.it.id==='cantil'); __mvp.guarda(__mvp.eu.corpo.grade,'carneCrua',2); __mvp.eu.corpo.cunhas += 5")
    vai(e("__mvp.celeste.x"), e("__mvp.celeste.y") + 45)
    print('   antes da Celeste:', dica(), e("[(__mvp.pertoDe()||{}).usa, __mvp.celeste.oculto, __mvp.G.min/60, __mvp.eu.estado, !!__mvp.G.fala, !!__mvp.G.menu, __mvp.PN.aberto, !!__mvp.G.evento]"))
    tecla('KeyE', 300); fala_ate_menu()
    asa = [o for o in opcoes() if o.startswith('Assar')]
    ok(bool(asa), 'a Dona Celeste se oferece para assar a carne')
    if not asa: print('   diag celeste:', opcoes(), e("__mvp.conta(__mvp.eu.corpo.grade,'carneCrua')"))
    if asa: escolhe(asa[0]); ok(e("__mvp.conta(__mvp.eu.corpo.grade,'carneAssada')") >= 2 and e("__mvp.conta(__mvp.eu.corpo.grade,'carneCrua')") == 0, 'a carne crua vira calango assado')
    fala_ate_menu(); fecha_tudo()

    # ---------- procurado: derrubar, carregar nas costas e entregar aos guardas ----------
    e("__mvp.G.min = 12*60; __mvp.G.flechas.length = 0")
    vai(mu[0], mu[1] + 60); tecla('KeyE', 300)
    ok('PROCURA-SE' in e("document.getElementById('falaTexto').textContent") or e("__mvp.G.q.procurado") == 1, 'o mural tem o cartaz do procurado')
    fala_ate_menu(); fecha_tudo()
    e("(()=>{const m=__mvp,b=m.bandidos[4]; window.__dp=b; Object.assign(b,{caido:false,oculto:false,vida:0.05,ia:'luta',estado:'atordoado',acao:{t:0,dur:9},st:{},aberto:0,bloqueando:false,ifr:0,revistado:true}); m.eu.x=b.x-70; m.eu.y=b.y; m.eu.vx=m.eu.vy=0; m.eu.estado='livre'; m.eu.acao=null; m.eu.trava=b; m.eu.ang=Math.PI/2; m.eu.corpo.eq.arma1=m.novoItem('espada'); m.eu.ifr=99; m.cam.x=m.eu.x-480; m.cam.y=m.eu.y-310;})()")
    e("__mvp.comecaGolpe(__mvp.eu,'leve',0)"); esp(900)
    ok(e("__dp.caido"), 'o Dente-de-Ferro cai desacordado')
    vai(e("__dp.x"), e("__dp.y") + 40)
    ok('Dente-de-Ferro' in dica(), 'perto dele, dá para mexer com o Dente-de-Ferro')
    tecla('KeyE', 400); escolhe('Pôr nas costas'); esp(1300)
    ok(e("__mvp.eu.carrega === __dp && __dp.carregado"), 'o corpo vai nas costas')
    pg.keyboard.down('KeyD'); esp(800); vc = e("Math.abs(__mvp.eu.vx)"); pg.keyboard.up('KeyD'); esp(200)
    ok(vc < 70, 'carregando, anda devagar (%.0f)' % vc)
    pg.screenshot(path=os.path.join(FOTOS, 'carregando.png'))
    tecla('KeyJ', 200); ok(e("__mvp.eu.estado") != 'golpe', 'carregando, não dá para golpear')
    gd = e("[__mvp.guardas[0].x, __mvp.guardas[0].y]")
    e("__mvp.eu.x = %f; __mvp.eu.y = %f; __mvp.eu.ifr = 0" % (gd[0], gd[1] + 90)); esp(300)
    ok('Entregar' in dica(), 'perto dos guardas: "Entregar o Dente-de-Ferro"')
    s0 = e("__mvp.eu.corpo.cunhas"); tecla('KeyE', 1500)
    ok(e("__mvp.G.presos") == 1 and e("__mvp.eu.corpo.cunhas") == s0 + 65 and not e("__mvp.eu.carrega"), 'entregue vivo: sessenta e cinco cunhas e ele vai preso')
    ok(not re.search(r'\d', texto_jogo()), 'a fala da recompensa não mostra número')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.G.dia += 2; __mvp.amanhecer(__mvp.G.dia)")
    ok(e("__mvp.bandidos[4].nome") == 'Zé Faísca' and not e("__mvp.bandidos[4].oculto"), 'dias depois, aparece o próximo procurado (Zé Faísca)')
    vai(mu[0], mu[1] + 60); tecla('KeyE', 300)
    ok(e("__mvp.G.q.procurado") == 2, 'o mural prega o cartaz novo (vai para o Diário)')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.bandidos[4].caido = true; __mvp.bandidos[4].oculto = true")

    # ---------- de madrugada os bandidos dormem em volta da fogueira ----------
    e("""(()=>{const m=__mvp, f=m.M.fogueira; m.G.min=2*60; m.G.flechas.length=0;
      m.bandidos.filter(b=>b.acamp).forEach(b=>{b.caido=true;b.ia="caido";b.dorme=false});   // sem o vigia: quem acorda todo mundo está no teste_dureza.py
      m.bandidos.slice(0,4).forEach((b,n)=>{Object.assign(b,{caido:false,oculto:false,vida:1,ia:'ronda',estado:'livre',acao:null,st:{},dorme:false,acordado:false,viu:0}); b.x=f.x+[-70,70,0,-20][n]; b.y=f.y+[30,30,70,-40][n];});})()""")
    esp(1200)
    ok(e("__mvp.bandidos.slice(0,4).every(b=>b.dorme)"), 'de madrugada os bandidos dormem na fogueira')
    fg = e("[__mvp.M.fogueira.x, __mvp.M.fogueira.y]")
    vai(fg[0] + 40, fg[1] + 200); e("__mvp.eu.agachado = false"); esp(1500)
    pg.screenshot(path=os.path.join(FOTOS, 'dormindo.png'))
    ok(e("__mvp.bandidos.slice(0,4).every(b=>b.ia==='ronda')"), 'andando perto (sem correr), ninguém acorda')
    pg.keyboard.down('ShiftLeft')
    for _ in range(6):
        pg.keyboard.down('KeyD'); esp(250); pg.keyboard.up('KeyD'); pg.keyboard.down('KeyA'); esp(250); pg.keyboard.up('KeyA')
        if e("__mvp.bandidos.some(b=>b.ia==='luta')"): break
    pg.keyboard.up('ShiftLeft')
    ok(e("__mvp.bandidos.some(b=>b.ia==='luta')"), 'correndo do lado da fogueira, eles acordam')
    e("__mvp.bandidos.slice(0,4).forEach(b=>{b.caido=true; b.ia='ronda'; b.dorme=false}); __mvp.G.min=12*60")

    # ---------- arco ----------
    e("__mvp.eu.corpo.eq.arma1 = __mvp.novoItem('arco'); __mvp.guarda(__mvp.eu.corpo.grade, 'flecha', 10)")
    vai(4000, 4400)
    f0 = e("__mvp.conta(__mvp.eu.corpo.grade,'flecha')")
    pg.keyboard.down('KeyJ'); esp(150)
    ok(e("__mvp.eu.estado") == 'puxa' and e("__mvp.quadroDe(__mvp.eu)") == 'arco1', 'com o arco, segurar puxa a corda')
    esp(700); pg.keyboard.up('KeyJ'); esp(60)
    ok(e("__mvp.G.flechas.length") >= 1 and e("__mvp.conta(__mvp.eu.corpo.grade,'flecha')") == f0 - 1, 'soltar atira uma flecha')
    pg.screenshot(path=os.path.join(FOTOS, 'arco.png'))
    esp(1500)
    e("__mvp.eu.corpo.eq.arma1 = __mvp.novoItem('espada')")

    # ---------- sangrar e enfaixar ----------
    e("__mvp.eu.sangra = 0.5; __mvp.eu.vida = 0.7"); esp(1500)
    ok(e("__mvp.G.sangue.length") > 0 and e("__mvp.eu.vida") < 0.7, 'sangrando: perde vida e pinga sangue na areia')
    e("__mvp.guarda(__mvp.eu.corpo.grade,'trapos',1)")
    e("__mvp.abrePainel('inventario')"); esp(300)
    no_cursor('trapos'); tecla('KeyU', 2000)
    ok(e("__mvp.eu.sangra") == 0, 'enfaixar com trapos pelo inventário para o sangue')

    # ---------- noite, dormir, desmaio, nocaute ----------
    e("__mvp.G.min = 22*60"); esp(300)
    ok(e("__mvp.escuridao()") > 0.9 and e("__mvp.zuleica.oculto"), 'às dez da noite está escuro e a Zuleica foi dormir')
    vai(A['x'] - 60, A['y'] + 200)
    pg.screenshot(path=os.path.join(FOTOS, 'fogueira.png'))
    est = e("__mvp.M.coisas.filter(c=>c.usa==='esteira').map(c=>[c.x,c.y])")[0]
    e("__mvp.eu.need.sono = 0.7; __mvp.eu.corpo.cunhas += 5")
    vai(est[0], est[1] + 40); tecla('KeyE', 200); esp(3200)
    h = e("__mvp.G.min/60"); ok(5.9 < h < 6.3 and e("__mvp.eu.need.sono") < 0.01, 'dormir na esteira à noite leva até as seis (%.2f)' % h)
    ok(e("__mvp.bandidos.every(b=>!b.caido || b.oculto)"), 'de manhã os bandidos se levantam (o preso fica na cadeia)')
    e("__mvp.eu.need.sede = 0.9999"); pg.keyboard.down('KeyD'); esp(1500); pg.keyboard.up('KeyD')
    pd = e("[__mvp.eu.x, __mvp.eu.y]")
    ok(e("__mvp.G.evento && __mvp.G.evento.tipo") == 'desmaio', 'sem água, desmaia')
    esp(3000)
    ok(abs(e("__mvp.eu.x") - pd[0]) + abs(e("__mvp.eu.y") - pd[1]) < 60, 'desmaiado de sede, acorda no mesmo lugar (não volta para o poço)')
    e("__mvp.eu.corpo.cunhas = 7; __mvp.eu.vida = 0.05; __mvp.eu.need.sede = 0; __mvp.G.min = 12*60")
    vai(A['x'] - 150, A['y'] + 140)
    for _ in range(60):
        if e("!!__mvp.G.evento"):
            break
        esp(250)
    ok(e("__mvp.G.evento && __mvp.G.evento.tipo") == 'nocaute', 'apanhar dos bandidos até cair')
    pn = e("[__mvp.eu.x, __mvp.eu.y]")
    if e("!__mvp.G.evento"):
        print('   diag:', e("__mvp.bandidos.map(b=>[Math.round(b.x-__mvp.eu.x),Math.round(b.y-__mvp.eu.y),b.ia,b.estado,b.caido])"), e("[__mvp.eu.agachado,__mvp.eu.caido,__mvp.eu.vida,__mvp.escuridao(),__mvp.G.modo]"))
    for _ in range(24):
        esp(250)
        if not e("__mvp.eu.caido || !!__mvp.G.evento"): break
    ok(e("__mvp.eu.corpo.cunhas") == 0 and not e("__mvp.eu.caido"), 'roubado: acorda sem as cunhas')
    if e("__mvp.eu.corpo.cunhas") != 0 or e("__mvp.eu.caido"): print('   diag roubado:', e("[__mvp.eu.corpo.cunhas, __mvp.eu.caido, __mvp.G.evento&&__mvp.G.evento.tipo, !!__mvp.G.fala, !!__mvp.G.menu, __mvp.PN.aberto, __mvp.eu.vida, __mvp.eu.furtivo]"))
    ok(abs(e("__mvp.eu.x") - pn[0]) + abs(e("__mvp.eu.y") - pn[1]) < 80 and e("__mvp.eu.furtivo") > 0, 'fingiu de morto: acorda no mesmo lugar e os bandidos não o veem por um tempo')

    # ---------- o bicho de areia foi tirado do jogo ----------
    ok(e("typeof __mvp.BICHO") == 'undefined', 'o Rastejante não existe mais')
    e("__mvp.eu.vida = 1; __mvp.eu.sangra = 0")

    # ---------- controle: pausa, menu, golpe, rolar ----------
    vai(3000, 3400)
    botao(9); ok(e("__mvp.G.menu && __mvp.G.menu.titulo") == 'Pausa', 'Start abre a pausa')
    if e("!(__mvp.G.menu && __mvp.G.menu.titulo == 'Pausa')"): print('   diag pausa:', e("[__mvp.eu.caido, __mvp.G.evento&&__mvp.G.evento.tipo, __mvp.G.fala&&__mvp.G.fala.nome, __mvp.G.menu&&__mvp.G.menu.titulo, __mvp.PN.aberto, __mvp.eu.estado, __mvp.eu.vida]"))
    botao(1); ok(not e("!!__mvp.G.menu"), 'B fecha a pausa')
    botao(8); esp(250); ok(e("__mvp.PN.aberto"), 'Select abre o menu do personagem')   # v47: abre ao soltar (segurar abre as ordens)
    botao(1); ok(not e("__mvp.PN.aberto") and not e("__mvp.eu.acao"), 'o B que fecha o menu não vira rolamento')
    if e("__mvp.PN.aberto || __mvp.eu.estado !== 'livre'"): print('   diag controle:', e("[__mvp.PN.aberto, __mvp.eu.estado, __mvp.eu.acao&&__mvp.eu.acao.tipo, __mvp.eu.vida, __mvp.eu.caido, __mvp.bandidos.filter(b=>!b.caido&&b.ia==='luta').length, __mvp.FERAS.filter(f=>!f.caido&&f.ia==='luta').map(f=>f.fera+':'+Math.round(Math.hypot(f.x-__mvp.eu.x,f.y-__mvp.eu.y))).join(',')]"))
    botao(0, 60); ok(e("__mvp.eu.estado") == 'golpe', 'A dá um golpe')
    esp(800)
    e("__pad.buttons[1].pressed=true"); esp(60); e("__pad.buttons[1].pressed=false"); esp(40)
    ok(e("__mvp.eu.estado") == 'rola', 'um toque no B rola')
    esp(700)

    # ---------- saves (versão 3) e conversão da versão 1 ----------
    e("__mvp.eu.corpo.eq.arma1 = __mvp.novaLendaria('presa'); __mvp.guardaIt(__mvp.eu.corpo.grade, __mvp.novoItem('faca',1,{rar:1}))")
    tecla('Escape', 300); escolhe('Salvar'); escolhe('Espaço 1')
    d = e("JSON.parse(localStorage.getItem('rahal-mvp-espaco1'))")
    ok(d and d['v'] == 36 and 'treino' in d and 'grade' in d['eu']['corpo'] and ',' in d['visto'] and 'vistoSub' in d and 'cunhas' in d['eu']['corpo'], 'salvar grava a versão 11 (mapa maior, cunhas, treino, lugares espalhados), com a mochila em grade')
    ok(e("(()=>{const d={v:4,eu:{corpo:{sucata:13}}}; return __mvp.MIGRA[4](d).eu.corpo.cunhas === 13 && d.v === 5})()"), 'save antigo (versão 4) converte a sucata em cunhas')
    ok(e("(()=>{const m=__mvp, d={v:5,eu:{x:1440,y:1650,corpo:{}},visto:'1'.repeat(7000)}; m.MIGRA[5](d); m.MIGRA[6](d); m.MIGRA[7](d); return d.v===8 && Math.hypot(d.eu.x-m.LUGAR.poco.x-40, d.eu.y-m.LUGAR.poco.y-150)<1 && d.visto.length===28000})()"), 'save da versão 5 vai junto com o mapa maior (perto do poço continua perto do poço)')
    xs = e("__mvp.eu.x"); e("__mvp.eu.x += 400; __mvp.eu.corpo.cunhas = 99")
    tecla('Escape', 300); escolhe('Carregar'); escolhe('Espaço 1')
    ok(abs(e("__mvp.eu.x") - xs) < 2 and e("__mvp.eu.corpo.cunhas") != 99, 'carregar volta tudo como estava')
    ok(e("__mvp.eu.corpo.eq.arma1.lend === 'presa' && __mvp.eu.corpo.eq.arma1.rar === 3"), 'a arma lendária volta com o save')
    ok(e("__mvp.eu.corpo.grade.l.some(x=>x.it.id==='faca' && x.it.rar===1)"), 'a raridade das armas na mochila volta com o save')
    ok(e("JSON.parse(localStorage.getItem('rahal-mvp-espaco1')).veios.length") == e("__mvp.M.veios.length"), 'o save guarda quanto sobrou em cada veio')
    ok(e("JSON.parse(localStorage.getItem('rahal-mvp-espaco1')).joca.preso") == False, 'o save lembra que o Sarko está solto')
    v1 = {'v': 1, 'min': 600, 'dia': 2, 'amanheceu': 2, 'q': {'cantil': 2, 'ferr': 1, 'eng': 0}, 'tentEng': 0, 'esteiraGratis': False, 'caixaPega': False,
          'conversa': {'zuleica': 0, 'celeste': 0}, 'visto': '0' * 330, 'eu': {'x': 1500, 'y': 1600, 'dir': 0, 'vida': 1, 'sangra': 0,
          'need': {'fome': 0.2, 'sede': 0.2, 'sono': 0.2}, 'mochila': {'itens': {'faca': 1, 'cantil': 1, 'pao': 2, 'trapos': 3}, 'agua': 2, 'sucata': 9, 'lampiaoAceso': False}},
          'montes': [-1] * 14, 'bandidos': [{'x': 3760, 'y': 1590, 'vida': 1, 'caido': False, 'revistado': False}, {'x': 3970, 'y': 1610, 'vida': 1, 'caido': False, 'revistado': False}]}
    e("t => localStorage.setItem('rahal-mvp-espaco3', t)", json.dumps(v1))
    tecla('Escape', 300); escolhe('Carregar'); escolhe('Espaço 3')
    ok(e("__mvp.eu.corpo.eq.arma1.id") == 'faca' and e("__mvp.conta(__mvp.eu.corpo.grade,'pao')") == 2 and e("__mvp.eu.corpo.cunhas") == 9,
       'save antigo (versão 1) convertido: faca na mão, pão e sucata na mochila em grade')
    tecla('Escape', 300); escolhe('Exportar save'); escolhe('Espaço 1')
    ok(e("document.getElementById('saveTexto').value") == e("localStorage.getItem('rahal-mvp-espaco1').replace(/,\"foto\":\"data:image[^\"]*\"/, '')"), 'exportar mostra o save como texto (sem a foto)')
    tecla('Escape', 300); escolhe('Importar save')
    e("document.getElementById('importTexto').value = 'isso não é save'"); escolhe('Guardar no espaço 2')
    ok(not e("localStorage.getItem('rahal-mvp-espaco2')"), 'importar texto que não é save é recusado')
    fecha_tudo()

    # ---------- o Ponto Final: bar, boatos, rodada, barracas ----------
    fecha_tudo(); e("__mvp.G.min = 13*60"); esp(200)
    ok(e("__mvp.cidadaos.length") >= 9 and e("__mvp.LUGAR.cidade.nome") == 'Ponto Final', 'a cidade Ponto Final tem gente')
    tn = e("(()=>{const t=__mvp.cidadaos.find(c=>c.id==='tonha'); return [t.x,t.y]})()")
    vai(tn[0], tn[1] + 80)
    ok('Tonha' in dica(), 'no bar aparece "Falar com a Tonha"')
    tecla('KeyE', 300); fala_ate_menu()
    ok('Comer e beber' in opcoes() and 'Ouvir os boatos' in opcoes(), 'a Tonha oferece comida e boatos')
    e("__mvp.eu.corpo.cunhas = 30"); r0 = e("__mvp.G.rep.moradores")
    escolhe('Pagar uma rodada para o bar (oito cunhas)'); esp(200)
    ok(e("__mvp.eu.corpo.cunhas") == 22 and e("__mvp.G.rep.moradores") > r0, 'pagar a rodada custa e melhora a fama')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.abasteceLojas(true)"); e("__mvp.abreLoja('tonha')"); esp(300)
    ok(e("__mvp.PN.loja.grade.l.some(x=>x.it.id==='sopa')"), 'o bar vende sopa')
    pg.screenshot(path=os.path.join(FOTOS, 'bar_loja.png')); fecha_tudo()
    for quem, it in [('bento', 'espada'), ('lauro', 'lenha'), ('iris', 'bata')]:
        e(f"__mvp.abreLoja('{quem}')"); esp(250)
        ok(e(f"__mvp.PN.loja.grade.l.some(x=>x.it.id==='{it}')"), f'a barraca de {quem} vende {it}')
        fecha_tudo()
    # ---------- lojas e bar com interior (v45) ----------
    for cid, quem in [('armas', 'bento'), ('utilidades', 'lauro'), ('roupas', 'iris'), ('bar', 'tonha')]:
        pt = e(f"(()=>{{const c=__mvp.CASAS.find(k=>k.id==='{cid}'); return [c.porta.x, c.porta.y, c.nome]}})()")
        vai(pt[0], pt[1] + 20); e("__mvp.eu.sub=false"); esp(250)
        ok('Entrar' in dica() and pt[2] in dica(), f'na porta de {cid} aparece "Entrar: {pt[2]}"')
        tecla('KeyE', 500)
        dentro = e(f"__mvp.eu.sub && (__mvp.casaEm(__mvp.eu.x, __mvp.eu.y)||{{}}).id==='{cid}'")
        ok(dentro, f'E entra na casa {cid}')
        v = e(f"(()=>{{const n=__mvp.cidadaos.find(c=>c.id==='{quem}'); const k=__mvp.casaEm(n.x,n.y); return [!!n.sub, k&&k.id]}})()")
        ok(v[0] and v[1] == cid, f'{quem} está dentro da casa {cid}')
        mp = e("(()=>{const o=__mvp.ondeNoMapa(); return [Math.round(o.x), Math.round(o.y)]})()")
        ok(abs(mp[0] - pt[0]) < 5 and abs(mp[1] - pt[1]) < 5, f'dentro de {cid} o mapa marca a porta')
        if cid == 'roupas':
            tecla('KeyM', 400); pg.screenshot(path=os.path.join(FOTOS, 'casa_mapa.png')); tecla('KeyM', 300); fecha_tudo()
        n = e(f"(()=>{{const n=__mvp.cidadaos.find(c=>c.id==='{quem}'); return [n.x,n.y]}})()")
        vai(n[0], n[1] + 80); e("__mvp.eu.sub=true"); esp(250)
        ok(quem.capitalize()[:3] in dica() or 'Falar' in dica(), f'dentro dá para falar com {quem} ({dica()})')
        pg.screenshot(path=os.path.join(FOTOS, f'casa_{cid}.png'))
        sa = e(f"(()=>{{const c=__mvp.CASAS.find(k=>k.id==='{cid}'); const [x,y,w,h]=c.sala; return [x+w/2, y+h-10]}})()")
        vai(sa[0], sa[1]); e("__mvp.eu.sub=true"); esp(250)
        ok('Sair' in dica(), f'perto da porta de dentro de {cid} aparece "Sair"')
        tecla('KeyE', 500)
        fora = e("[__mvp.eu.sub, Math.round(__mvp.eu.x), Math.round(__mvp.eu.y)]")
        ok(not fora[0] and abs(fora[1] - pt[0]) < 60 and abs(fora[2] - pt[1]) < 80, f'sair de {cid} volta para a rua na porta')
    fora_bar = e("__mvp.cidadaos.filter(c=>!c.sub && !c.oculto && Math.hypot(c.x-__mvp.BAR.x, c.y-__mvp.BAR.y) < 900).length")
    ok(fora_bar >= 2, f'há gente do lado de fora do bar ({fora_bar})')
    # salvar dentro da casa e carregar
    pt = e("(()=>{const c=__mvp.CASAS.find(k=>k.id==='armas'); const [x,y,w,h]=c.sala; return [x+w/2, y+h-60]})()")
    vai(pt[0], pt[1]); esp(200)
    d = e("__mvp.dadosSave()"); print('   save dentro:', d['eu'].get('sub') if isinstance(d.get('eu'), dict) else '?')
    vai(3000, 4000); e("d => { __mvp.aplicaSave(d) }", d); esp(500)
    ld = e("[!!__mvp.eu.sub, (__mvp.casaEm(__mvp.eu.x,__mvp.eu.y)||{}).id]")
    ok(ld[0] and ld[1] == 'armas', f'salvar dentro da loja e carregar volta para dentro ({ld})')
    fecha_tudo()
    # de noite a loja fecha a porta
    e("__mvp.G.min = 23*60"); esp(400)
    pt = e("(()=>{const c=__mvp.CASAS.find(k=>k.id==='roupas'); return [c.porta.x, c.porta.y]})()")
    vai(pt[0], pt[1] + 20); e("__mvp.eu.sub=false"); esp(250); tecla('KeyE', 400)
    ok(not e("__mvp.eu.sub") and 'fechado' in e("(document.getElementById('falaTexto')||{}).textContent||''"), 'de noite a loja está fechada')
    fala_ate_menu(); fecha_tudo()
    e("__mvp.G.min = 23*60"); esp(400)
    ok(e("__mvp.cidadaos.find(c=>c.id==='iris').oculto") and not e("__mvp.cidadaos.find(c=>c.id==='tonha').oculto"), 'de noite as barracas fecham e o bar fica aberto')
    pg.screenshot(path=os.path.join(FOTOS, 'bar_noite.png'))
    e("__mvp.G.min = 13*60"); esp(300)
    # ---------- construção: fogueira com lenha e pederneira, assar carne ----------
    vai(L['poco']['x'] + 420, L['poco']['y'] + 420); fecha_tudo()
    e("__mvp.guarda(__mvp.eu.corpo.grade,'lenha',3); __mvp.guarda(__mvp.eu.corpo.grade,'pederneira',1); __mvp.guarda(__mvp.eu.corpo.grade,'carneCrua',2)")
    nf = e("__mvp.M.fogos.length")
    e("__mvp.usaItem(__mvp.eu.corpo.grade.l.find(x=>x.it.id==='pederneira'))"); esp(400)
    ok(e("!!__mvp.G.monta"), 'usar a pederneira começa a montar a fogueira')
    pg.screenshot(path=os.path.join(FOTOS, 'monta_fogueira.png'))
    tecla('KeyE', 400)
    ok(e("__mvp.M.fogos.length") == nf + 1 and e("__mvp.conta(__mvp.eu.corpo.grade,'lenha')") == 0, 'E monta a fogueira e gasta três lenhas')
    ok('Assar' in dica(), 'perto da fogueira, com carne crua, aparece assar')
    tecla('KeyE', 300); esp(5600)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'carneAssada')") >= 2, 'assa as duas carnes em seguida')
    sv = e("JSON.stringify(__mvp.dadosSave().fogueiras)")
    ok('"fim"' in sv, 'a fogueira montada vai no save')
    e("__mvp.G.dia += 1; __mvp.passoFogueiras()"); esp(200)
    ok(e("__mvp.M.fogos.length") == nf, 'depois de muitas horas a fogueira apaga')
    # ---------- os animais: hienas em bando, a Couraça e o cachorro ----------
    fecha_tudo(); e("__mvp.eu.vida = 1; __mvp.eu.sangra = 0")
    h = e("(()=>{const f=__mvp.FERAS.find(f=>f.fera==='hiena'&&f.bando===0); return [f.casa.x,f.casa.y]})()")
    vai(h[0] + 240, h[1]); e("__mvp.G.min = 23*60"); esp(2500)
    if not e("__mvp.FERAS.filter(f=>f.bando===0).every(f=>f.ia==='luta')"):
        print('   diag hienas:', e("__mvp.FERAS.filter(f=>f.bando===0).map(f=>[f.ia,Math.round(f.x-__mvp.eu.x),Math.round(f.y-__mvp.eu.y),f.caido,f.morto])"), e("[__mvp.eu.furtivo, !!__mvp.G.evento, __mvp.eu.agachado, __mvp.eu.caido, __mvp.G.modo, __mvp.eu.sub]"))
    ok(e("__mvp.FERAS.filter(f=>f.bando===0).every(f=>f.ia==='luta')"), 'de noite, o bando de hienas vê você e vem todo junto')
    pg.screenshot(path=os.path.join(FOTOS, 'hienas.png'))
    ok(e("__mvp.eu.vida") < 1, 'as hienas mordem')
    e("(()=>{for (const f of __mvp.FERAS.filter(f=>f.bando===0)) { f.vida = 0.01; f.sangra = 1 }})()"); esp(2500)
    ok(e("__mvp.FERAS.filter(f=>f.bando===0).every(f=>f.morto)") and e("__mvp.G.noChao.some(c=>c.id==='couro')"), 'hiena morta deixa carne e couro')
    e("__mvp.G.dia += 2; __mvp.voltamFeras()"); esp(200)
    ok(e("__mvp.FERAS.filter(f=>f.bando===0).every(f=>!f.morto)"), 'dois dias depois o bando volta')
    e("__mvp.eu.vida = 1; __mvp.eu.caido = false; __mvp.G.evento = null")
    c = e("(()=>{const f=__mvp.FERAS.find(f=>f.fera==='couraca'); return [f.casa.x,f.casa.y]})()")
    vai(c[0] + 290, c[1]); e("__mvp.G.min = 12*60"); esp(3500)
    ok(e("__mvp.FERAS.find(f=>f.fera==='couraca').ia") == 'luta', 'a Couraça vê você e investe')
    pg.screenshot(path=os.path.join(FOTOS, 'couraca.png'))
    fecha_tudo(); e("__mvp.eu.vida = 1; __mvp.eu.caido = false; __mvp.G.evento = null; __mvp.eu.estado='livre'; __mvp.eu.acao=null")
    e("(()=>{const m=__mvp; for (const f of m.FERAS) if (f.inimigo) { f.ia='ronda'; f.x=f.casa.x; f.y=f.casa.y; } m.eu.sangra=0; m.G.min=13*60})()"); fecha_tudo()
    vai(e("__mvp.CAO.x") + 30, e("__mvp.CAO.y") + 40); e("__mvp.guarda(__mvp.eu.corpo.grade,'carne',2)"); esp(400)
    dc = dica()
    if 'cachorro' not in dc: print('   diag cao:', dc, e("[(__mvp.pertoDe()||{}).usa, __mvp.eu.estado, __mvp.eu.caido, !!__mvp.G.evento, !!__mvp.G.fala, !!__mvp.G.menu, __mvp.PN.aberto, __mvp.G.parada, __mvp.G.modo, Math.round(__mvp.CAO.x-__mvp.eu.x), Math.round(__mvp.CAO.y-__mvp.eu.y), __mvp.CAO.caido, __mvp.eu.vida]"))
    ok('cachorro' in dc, 'perto do cachorro aparece "Dar carne ao cachorro"')
    tecla('KeyE', 400); tecla('KeyE', 400)
    ok(e("__mvp.CAO.dono"), 'dois pedaços de carne e o Biscoito vira seu')
    vai(e("__mvp.eu.x"), e("__mvp.eu.y") + 400); esp(5000)
    ok(e("Math.hypot(__mvp.CAO.x-__mvp.eu.x, __mvp.CAO.y-__mvp.eu.y)") < 320, 'o Biscoito segue você')
    pg.screenshot(path=os.path.join(FOTOS, 'biscoito.png'))
    ok(e("__mvp.dadosSave().cao.dono") == True, 'o cachorro vai no save')

    # ---------- v42: Vila do Trilho, oásis, Estação Velha e os túneis das Correntes ----------
    fecha_tudo(); e("__mvp.G.min = 11*60; __mvp.eu.vida = 1")
    def perto(sel, dy=50):
        p = e(f"(()=>{{const c=__mvp.M.coisas.find({sel}); return c && [c.x,c.y]}})()")
        vai(p[0], p[1] + dy); e("__mvp.G.parada = 0; __mvp.G.lento = 0"); esp(250)
        return p
    dimas = e("[__mvp.cidadaos.find(c=>c.id==='dimas').x, __mvp.cidadaos.find(c=>c.id==='dimas').y]")
    vai(dimas[0], dimas[1] + 60); esp(200); tecla('KeyE', 300); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.q.ancora") == 1 and e("!!__mvp.G.lore.selo"), 'o Dimas conta da meia âncora e manda procurar a Vila do Trilho')
    jo = e("[__mvp.cidadaos.find(c=>c.id==='joana').x, __mvp.cidadaos.find(c=>c.id==='joana').y]")
    vai(jo[0], jo[1] + 60); esp(200); tecla('KeyE', 300); fala_ate_menu()
    ok(e("__mvp.G.q.ancora") == 2 and e("__mvp.G.q.escamados") == 1, 'a Velha Joana conta do trem, do oásis e dos Escamados presos')
    ok('Negociar' in opcoes() and any(o.startswith('Dormir no galpão') for o in opcoes()), 'a Joana tem loja e cama')
    pg.screenshot(path=os.path.join(FOTOS, 'vila.png')); fecha_tudo()
    # oásis: beber, tâmaras, o esqueleto do chefe da estação
    e("__mvp.eu.need.sede = 0.8"); perto("c=>c.usa==='lago'", 30)
    print('   dica lago:', dica()); tecla('KeyE', 1900)
    ok(e("__mvp.eu.need.sede") < 0.5, 'dá para beber no oásis')
    perto("c=>c.usa==='tamareira'", 40); t0 = e("__mvp.conta(__mvp.eu.corpo.grade,'tamaras')"); print('   dica tamareira:', dica()); tecla('KeyE', 400)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'tamaras')") > t0, 'as tamareiras do oásis dão tâmaras')
    perto("c=>c.usa==='esqueleto'", 40); print('   dica esqueleto:', dica()); tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.tem(__mvp.eu.corpo,'chaveEstacao')"), 'o esqueleto no oásis guarda a chave do cofre do trem')
    pg.screenshot(path=os.path.join(FOTOS, 'oasis.png'))
    # a estação e a descida
    perto("c=>c.usa==='tunel'", 60); print('   dica boca:', dica()); tecla('KeyE', 900)
    ok(e("__mvp.eu.sub") and e("__mvp.escuridao()") >= 0.7, 'a boca da estação leva aos túneis, que são escuros')
    pg.screenshot(path=os.path.join(FOTOS, 'tunel.png'))
    x0 = e("__mvp.eu.x"); pg.keyboard.down('KeyA'); esp(1500); pg.keyboard.up('KeyA')
    ok(e("__mvp.TUNEL.box[0] < __mvp.eu.x") and e("__mvp.eu.x") <= x0, 'a parede do túnel segura o jogador')
    # as jaulas ainda trancadas
    perto("c=>c.usa==='jaulaT'", 60); tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.q.escamados") == 1, 'a jaula dos Escamados não abre sem a chave do Capataz')
    # o Capataz e suas fases
    e("(()=>{const m=__mvp; window.__cap=m.bandidos.find(b=>b.boss==='capataz'); m.bandidos.filter(b=>b.grupo==='correntes'&&!b.chefe&&!b.reforco).forEach(b=>{b.caido=true;b.vida=0;b.revistado=true;b.x=b.casa.x+2000})})()")
    ok(e("__cap.sub && !__cap.oculto && __cap.chefe"), 'o Capataz está no pátio de baixo')
    ok(e("__mvp.bandidos.filter(b=>b.reforco).every(b=>b.oculto)"), 'os reforços do Capataz ainda não apareceram')
    fases = {}
    for i in range(400):
        e("(()=>{const m=__mvp, b=__cap.caido ? m.bandidos.find(b=>b.reforco&&!b.caido&&!b.oculto) : __cap; if(!b) return; m.eu.sub=true; m.eu.vida=1; m.eu.st={}; m.eu.sangra=0; m.eu.fol=1; m.eu.caido=false; m.eu.estado='livre'; m.eu.acao=null; m.G.min=12*60;"
          " m.eu.ifr=0; m.eu.x=b.x-70; m.eu.y=b.y+2; m.eu.vx=m.eu.vy=0; m.eu.ang=Math.atan2(70,0); m.eu.trava=b; b.blTempo=0; m.cam.x=b.x-480; m.cam.y=b.y-310;})()")
        tecla('KeyK' if i % 4 == 0 else 'KeyJ', 300)
        if e("__cap.apitou") and 'apito' not in fases:
            fases['apito'] = e("__mvp.bandidos.filter(b=>b.reforco&&!b.oculto).length"); pg.screenshot(path=os.path.join(FOTOS, 'capataz.png'))
        if e("__cap.furia"): fases['furia'] = 1
        if e("__cap.caido && __mvp.bandidos.filter(b=>b.reforco).every(b=>b.caido)"): break
    ok(fases.get('apito') == 2, 'abaixo de dois terços o Capataz apita e chegam dois reforços')
    ok(fases.get('furia') == 1, 'abaixo de um terço o Capataz se enfurece (porrete com raio)')
    ok(e("__cap.caido") and e("__mvp.G.q.capataz") == 1, 'dá para derrubar o Capataz')
    e("__mvp.bandidos.filter(b=>b.reforco).forEach(b=>{b.x+=900;b.oculto=true})")   # fora do caminho: um corpo ao lado do cofre seria revistado antes
    vai(e("__cap.x") + 20, e("__cap.y") + 50); e("__mvp.eu.sub=true; __mvp.G.parada = 0; __mvp.G.lento = 0"); esp(300)
    tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.q.capataz") == 2, 'revistar o Capataz dá a chave das jaulas')
    ok(e("__mvp.G.lendas.elo") == 1, 'o Capataz deixa a lendária Elo Partido')
    perto("c=>c.usa==='jaulaT'", 60); e("__mvp.eu.sub=true"); tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.q.escamados") == 2 and e("!__mvp.cidadaos.find(c=>c.id==='sesh').preso"), 'a chave abre as jaulas e o Sesh e o Varo voltam para a vila')
    e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>!__mvp.ITENS[x.it.id].ilegal && !x.it.rar)")   # o saque sorteado pode encher a mochila pequena
    perto("c=>c.usa==='cofre'", 60); e("__mvp.eu.sub=true"); tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    if not e("__mvp.tem(__mvp.eu.corpo,'meiaAncora')"): print('   diag cofre:', e("[document.getElementById('aviso').textContent, __mvp.G.q.ancora, __mvp.eu.corpo.grade.l.map(x=>x.it.id).join(',')]"))
    ok(e("__mvp.tem(__mvp.eu.corpo,'meiaAncora')") and e("__mvp.G.q.ancora") == 4, 'a chave do oásis abre o cofre do trem: a meia âncora')
    pg.screenshot(path=os.path.join(FOTOS, 'cofre.png'))
    # salvar e carregar debaixo da terra
    d = e("__mvp.dadosSave()"); e("d => { __mvp.aplicaSave(d) }", d); esp(400)
    ok(e("__mvp.eu.sub") and e("__cap.oculto || __cap.caido"), 'o save guarda que você está nos túneis e que o Capataz caiu')
    perto("c=>c.usa==='subir'", 50); e("__mvp.eu.sub=true"); tecla('KeyE', 900)
    ok(not e("__mvp.eu.sub"), 'a escada leva de volta para fora')
    # entregar a meia âncora
    to = e("[__mvp.cidadaos.find(c=>c.id==='tonha').x, __mvp.cidadaos.find(c=>c.id==='tonha').y]")
    vai(to[0], to[1] + 70); esp(200); tecla('KeyE', 300); fala_ate_menu()
    c0 = e("__mvp.eu.corpo.cunhas"); escolhe('Deixar a meia âncora escondida com a Tonha'); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.q.ancora") == 6 and e("__mvp.eu.corpo.cunhas") == c0 + 40, 'a Tonha esconde a meia âncora e paga quarenta cunhas')
    # o quadro de procurados
    perto("c=>c.usa==='quadro'", 60); print('   dica quadro:', dica()); tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.q.quadroLido") == 1, 'o Quadro do Ponto Final mostra os procurados')
    e("(()=>{const m=__mvp; window.__cc=m.bandidos.find(b=>b.cacado); __cc.vida=0.01; m.eu.x=__cc.x-70; m.eu.y=__cc.y; m.eu.trava=__cc; m.eu.ang=0; m.cam.x=__cc.x-480; m.cam.y=__cc.y-310})()")
    for i in range(30):
        if e("__cc.caido"): break
        e("(()=>{const m=__mvp; m.eu.vida=1; m.eu.estado='livre'; m.eu.acao=null; m.eu.x=__cc.x-70; m.eu.y=__cc.y+2; m.eu.ang=0; m.eu.trava=__cc; __cc.blTempo=0})()"); tecla('KeyJ', 300)
    vai(e("__cc.x") + 20, e("__cc.y") + 50); e("__mvp.G.parada = 0; __mvp.G.lento = 0"); esp(300); tecla('KeyE', 400); fala_ate_menu(); fecha_tudo()
    if e("__mvp.conta(__mvp.eu.corpo.grade,'prova')") != 1: print('   diag procurado:', e("[__cc.nome,__cc.caido,__cc.revistado,__cc.oculto,__cc.sub,__cc.x|0,__cc.y|0,__cc.vida,__cc.morreuT,__mvp.eu.x|0,__mvp.eu.y|0,__mvp.eu.sub,__mvp.eu.caido,__mvp.eu.estado,__mvp.G.modo,!!__mvp.G.evento,!!__mvp.G.fala,__mvp.G.menu&&__mvp.G.menu.titulo,__mvp.PN.aberto,__mvp.eu.corpo.eq.arma1&&__mvp.eu.corpo.eq.arma1.id,document.getElementById('aviso').textContent,__mvp.eu.corpo.grade.l.map(o=>o.it.id).join(' ')]"))
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'prova')") == 1, 'derrubar e revistar um procurado dá a prova')
    perto("c=>c.usa==='quadro'", 60); tecla('KeyE', 400); fala_ate_menu()
    pr = [o for o in opcoes() if o.startswith('Entregar a prova')]
    c0 = e("__mvp.eu.corpo.cunhas")
    if pr: escolhe(pr[0]); fala_ate_menu()
    fecha_tudo()
    ok(e("__mvp.eu.corpo.cunhas") > c0 and e("__mvp.conta(__mvp.eu.corpo.grade,'prova')") == 0, 'entregar a prova no quadro paga a recompensa')
    fps = e("(async()=>{const m=__mvp; m.eu.sub=true; m.eu.x=34300; m.eu.y=21500; await new Promise(r=>setTimeout(r,800)); return await new Promise(r=>{let n=0;const t0=performance.now();function f(){n++; if(performance.now()-t0<2000) requestAnimationFrame(f); else r(n/2)} requestAnimationFrame(f)})})()")
    print('   fps nos túneis:', round(fps, 1)); e("__mvp.eu.sub=false"); vai(L['poco']['x'] + 200, L['poco']['y'] + 150)

    # ---------- v43: facções (fama com quatro grupos) e mercenários ----------
    fecha_tudo(); e("__mvp.G.min = 11*60; __mvp.eu.vida = 1; __mvp.eu.sub = false")
    ok(len(e("__mvp.fama()")) == 7 and e("__mvp.fama()[3][1]") == 'Malvisto', 'a fama tem sete grupos')
    e("__mvp.abrePainel('personagem')"); esp(400)
    pg.screenshot(path=os.path.join(FOTOS, 'fama.png')); fecha_tudo()
    # a Lua vende a proteção: o bando das dunas deixa passar
    e("__mvp.eu.corpo.cunhas = 400")
    lu = e("[__mvp.cidadaos.find(c=>c.id==='lua').x, __mvp.cidadaos.find(c=>c.id==='lua').y]")
    vai(lu[0], lu[1] + 60); esp(200); print('   dica lua:', dica()); tecla('KeyE', 300); fala_ate_menu()
    ok(any(o.startswith('Pagar a proteção') for o in opcoes()), 'a Lua, no bar, oferece a proteção dos bandidos')
    escolhe([o for o in opcoes() if o.startswith('Pagar a proteção')][0]); fala_ate_menu(); fecha_tudo(); esp(300)
    ok(e("__mvp.G.rep.bandidos") >= 0.15, 'pagar a proteção sobe a fama entre os bandidos')
    e("(()=>{const m=__mvp; window.__bb=m.bandidos[0]; m.bandidos.forEach(b=>{if(!b.sub&&!b.cacado&&!b.procurado){Object.assign(b,{caido:false,oculto:false,vida:1,ia:'ronda',irritado:false,x:b.casa.x,y:b.casa.y,dorme:false})}})})()")
    vai(e("__bb.x") + 160, e("__bb.y") + 40); esp(2500)
    ok(not e("__mvp.bandidos.some(b=>!b.sub&&!b.cacado&&b.ia==='luta')"), 'com a proteção paga, os bandidos do Brasa te deixam passar')
    pg.screenshot(path=os.path.join(FOTOS, 'bandido_amigo.png'))
    r0 = e("__mvp.G.rep.bandidos")
    for i in range(8):
        e("(()=>{const m=__mvp; m.eu.x=__bb.x-60; m.eu.y=__bb.y; m.eu.ang=Math.atan2(60,0); m.eu.trava=__bb; m.eu.estado='livre'; m.eu.acao=null; m.eu.fol=1})()")
        tecla('KeyJ', 350)
        if e("__bb.ia==='luta'"): break
    ok(e("__bb.ia==='luta' && __bb.irritado") and e("__mvp.G.rep.bandidos") < r0, 'bater num deles acaba com a paz e derruba a fama')
    e("__mvp.bandidos.forEach(b=>{if(!b.sub&&!b.cacado){b.caido=true;b.revistado=true;b.ia='caido'}})")
    # o Cobrador do Dízimo, de três em três dias no portal
    e("__mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>!__mvp.ITENS[x.it.id].ilegal)")   # sem contrabando: aqui o teste é do Dízimo
    e("(()=>{const m=__mvp; while(m.G.dia%3!==2) m.G.dia++; m.G.amanheceu=m.G.dia; m.G.min=10*60})()"); esp(400)
    co = e("[__mvp.cidadaos.find(c=>c.id==='cobrador').x, __mvp.cidadaos.find(c=>c.id==='cobrador').y, __mvp.cidadaos.find(c=>c.id==='cobrador').oculto]")
    ok(not co[2], 'o Cobrador do Dízimo aparece no portal no dia dele')
    vai(co[0], co[1] + 60); esp(200); print('   dica cobrador:', dica()); tecla('KeyE', 300); fala_ate_menu()
    c0 = e("__mvp.eu.corpo.cunhas"); i0 = e("__mvp.G.rep.imperio")
    print('   ops cobrador:', opcoes(), c0, i0)
    escolhe([o for o in opcoes() if o.startswith('Pagar o Dízimo')][0]); fala_ate_menu(); fecha_tudo(); esp(300)
    print('   pos cobrador:', e("[__mvp.eu.corpo.cunhas, JSON.stringify(__mvp.G.rep), JSON.stringify(__mvp.G.q.dizimoDia), __mvp.G.dia]"))
    ok(e("__mvp.eu.corpo.cunhas") < c0 and e("__mvp.G.rep.imperio") > i0, 'pagar o Dízimo custa cunhas e sobe a fama com o Império')
    pg.screenshot(path=os.path.join(FOTOS, 'cobrador.png'))
    # contratar o Pequi (arco) e o Ravi (lança)
    e("__mvp.G.min = 12*60")
    pq = e("[__mvp.cidadaos.find(c=>c.id==='pequi').x, __mvp.cidadaos.find(c=>c.id==='pequi').y]")
    vai(pq[0], pq[1] + 60); esp(200); print('   dica pequi:', dica()); tecla('KeyE', 300); fala_ate_menu()
    c0 = e("__mvp.eu.corpo.cunhas")
    print('   ops pequi:', opcoes(), c0)
    escolhe([o for o in opcoes() if o.startswith('Contratar')][0]); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.merc && __mvp.G.merc.id") == 'pequi' and e("__mvp.eu.corpo.cunhas") < c0, 'dá para contratar o Pequi no bar, por três dias')
    pg.screenshot(path=os.path.join(FOTOS, 'bar_mercenarios.png'))
    x0 = e("__mvp.eu.x"); vai(x0 + 500, e("__mvp.eu.y") + 300); esp(4000)
    ok(e("(()=>{const p=__mvp.cidadaos.find(c=>c.id==='pequi'); return Math.hypot(p.x-__mvp.eu.x,p.y-__mvp.eu.y)})()") < 400, 'o contratado segue você')
    ra = e("[__mvp.cidadaos.find(c=>c.id==='ravi').x, __mvp.cidadaos.find(c=>c.id==='ravi').y]")
    vai(ra[0], ra[1] + 60); esp(200); tecla('KeyE', 300); fala_ate_menu()
    ok(any(o.startswith('Contratar (você já tem') for o in opcoes()), 'um contratado de cada vez')
    fecha_tudo()
    # o arqueiro briga de longe
    e("(()=>{const m=__mvp; const p=m.cidadaos.find(c=>c.id==='pequi'); window.__bb=m.bandidos[1]; m.G.flechas.length=0; m.eu.x=__bb.casa.x-600; m.eu.y=__bb.casa.y; m.eu.sub=false; p.sub=false; p.x=m.eu.x-60; p.y=m.eu.y+20; Object.assign(__bb,{caido:false,oculto:false,vida:1,ia:'luta',viu:1.4,x:__bb.casa.x,y:__bb.casa.y,irritado:true}); m.cam.x=m.eu.x-480; m.cam.y=m.eu.y-310})()")
    voou = False
    for i in range(40):
        e("__mvp.eu.vida=1; __mvp.eu.ifr=1")
        esp(250)
        if e("__mvp.G.flechas.some(f=>f.dono && f.dono.id==='pequi')"): voou = True
        if voou and e("__bb.vida < 1"): break
    pg.screenshot(path=os.path.join(FOTOS, 'pequi_atira.png'))
    ok(voou and e("__bb.vida") < 1, 'o Pequi atira flechas no bandido e acerta')
    # salvar e carregar com o contratado; o contrato acaba no terceiro amanhecer
    d = e("__mvp.dadosSave()"); e("d => { __mvp.aplicaSave(d) }", d); esp(300)
    ok(e("__mvp.G.merc && __mvp.G.merc.id") == 'pequi' and e("__mvp.cidadaos.find(c=>c.id==='pequi').contratado"), 'o save guarda o contratado')
    e("(()=>{const m=__mvp; m.G.dia=m.G.merc.ate; m.amanhecer(m.G.dia)})()"); esp(300)
    ok(not e("__mvp.G.merc") and e("!__mvp.cidadaos.find(c=>c.id==='pequi').contratado"), 'no fim do contrato ele volta para o bar')
    e("__mvp.bandidos.forEach(b=>{if(!b.sub&&!b.cacado){b.caido=true;b.revistado=true;b.ia='caido'}}); __mvp.G.rep.bandidos=-0.2")
    vai(L['poco']['x'] + 200, L['poco']['y'] + 150)

    # ---------- v44: a casa da porta azul (aluguel ou compra), a cama, o baú, a bancada e o fio das armas ----------
    fecha_tudo(); e("__mvp.G.min = 11*60; __mvp.eu.vida = 1; __mvp.eu.sub = false; __mvp.G.casa = null; __mvp.G.bau.l = []; __mvp.eu.corpo.grade.l = __mvp.eu.corpo.grade.l.filter(x=>__mvp.ITENS[x.it.id].tipo==='missao'); __mvp.eu.corpo.cunhas = 300")
    def movel(usa):   # v47: a casa tem interior; vai até o móvel e aperta E
        b = e(f"(()=>{{const c=__mvp.M.coisas.find(c=>c.usa==='{usa}'); return [c.x, c.y]}})()")
        vai(b[0], b[1] + 60); esp(300); print('   dica', usa + ':', dica()); tecla('KeyE', 400)
    pc = e("[__mvp.M.placaCasa.x, __mvp.M.placaCasa.y]")
    vai(pc[0], pc[1] + 50); esp(300); print('   dica placa:', dica())
    ok(dica().startswith('Ler a placa'), 'perto da porta azul: "Ler a placa"')
    pg.screenshot(path=os.path.join(FOTOS, 'casa_fora.png'))
    tecla('KeyE', 300); print('   placa:', e("__mvp.G.fala && __mvp.G.fala.linhas.join(' | ')")); fala_ate_menu(); fecha_tudo()
    # alugar com a Tonha
    to = e("[__mvp.cidadaos.find(c=>c.id==='tonha').x, __mvp.cidadaos.find(c=>c.id==='tonha').y]")
    vai(to[0], to[1] + 60); esp(200); print('   dica tonha:', dica()); tecla('KeyE', 300); fala_ate_menu()
    print('   ops tonha:', opcoes())
    escolhe('Alugar a casa da porta azul (quarenta e cinco cunhas por semana)'); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.temCasa()") and e("__mvp.eu.corpo.cunhas") == 255, 'alugar a casa custa quarenta e cinco cunhas e dá a chave')
    vai(pc[0], pc[1] + 50); esp(300); print('   dica placa:', dica())
    ok(dica().startswith('Entrar em casa'), 'com a chave: "Entrar em casa"')
    tecla('KeyE', 600)
    ok(e("__mvp.eu.sub && (__mvp.casaEm(__mvp.eu.x,__mvp.eu.y)||{}).id === 'casa'"), 'a porta leva para dentro da casa')
    ok(e("['cama','bauCasa','bancadaCasa'].every(u=>__mvp.M.coisas.some(c=>c.usa===u))"), 'em casa: cama, baú e bancada')
    pg.screenshot(path=os.path.join(FOTOS, 'casa_dentro.png'))
    movel('bauCasa')
    ok(e("__mvp.PN.aberto && __mvp.PN.loja && __mvp.PN.loja.bau"), 'o baú abre ao lado da mochila')
    e("__mvp.guarda(__mvp.eu.corpo.grade, 'sucata', 5)")
    no_cursor('sucata'); n0 = e("__mvp.conta(__mvp.eu.corpo.grade,'sucata')"); tecla('KeyU', 200)
    ok(e("__mvp.conta(__mvp.G.bau,'sucata')") == n0 and e("__mvp.conta(__mvp.eu.corpo.grade,'sucata')") == 0 and e("__mvp.eu.corpo.cunhas") == 255, 'U guarda a pilha inteira no baú, sem cobrar')
    pg.screenshot(path=os.path.join(FOTOS, 'casa_bau.png'))
    e("(()=>{const m=__mvp, e=m.G.bau.l.find(x=>x.it.id==='sucata'); m.PN.cur={area:'loja',x:e.x,y:e.y}})()"); tecla('KeyU', 200)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'sucata')") == n0 and e("__mvp.conta(__mvp.G.bau,'sucata')") == 0, 'U tira do baú de volta para a mochila')
    no_cursor('sucata'); tecla('KeyU', 200)
    fecha_tudo()
    # o fio
    e("__mvp.eu.corpo.eq.arma1 = null"); e("__mvp.guarda(__mvp.eu.corpo.grade,'espada',1)")
    e("(()=>{const m=__mvp; const g=m.eu.corpo.grade.l.find(x=>x.it.id==='espada'); m.eu.corpo.grade.l.splice(m.eu.corpo.grade.l.indexOf(g),1); m.eu.corpo.eq.arma1=g.it; m.eu.corpo.eq.arma2=null})()")
    for i in range(170): e("__mvp.gastaFio(__mvp.eu.corpo.eq.arma1)")
    print('   gasto:', e("__mvp.eu.corpo.eq.arma1.gasto"))
    ok(e("__mvp.eu.corpo.eq.arma1.gasto") > 0.8, 'golpes gastam o fio da espada')
    e("__mvp.abrePainel('inventario')"); esp(300); e("__mvp.PN.cur={area:'eq',x:0,y:0}"); esp(100); 
    tecla('ArrowRight', 100); tecla('ArrowLeft', 200)
    det = e("document.querySelector('#painelCorpo .det') && document.querySelector('#painelCorpo .det').innerText")
    print('   detalhe:', det)
    ok(det and 'cega' in det, 'o detalhe da arma diz em palavras que ela está cega')
    pg.screenshot(path=os.path.join(FOTOS, 'casa_cega.png')); fecha_tudo()
    # save com o fio e o baú
    e("__mvp.guarda(__mvp.G.bau, 'lenha', 3)")
    sv = e("JSON.stringify(__mvp.dadosSave())"); e(f"__mvp.aplicaSave(JSON.parse({json.dumps(sv)}))"); esp(300)
    ok(e("__mvp.eu.corpo.eq.arma1.gasto") > 0.8 and e("__mvp.conta(__mvp.G.bau,'lenha')") == 3 and e("__mvp.temCasa()"), 'o save guarda a casa, o baú e o fio')
    movel('bancadaCasa'); esp(200); print('   ops bancada:', opcoes())
    escolhe([o for o in opcoes() if o.startswith('Afiar')][0]); esp(300); fecha_tudo()
    ok(e("__mvp.eu.corpo.eq.arma1.gasto") == 0 and e("__mvp.conta(__mvp.G.bau,'sucata')") == n0 - 2, 'a bancada afia a espada com duas sucatas (pega do baú)')
    # dormir na cama
    e("__mvp.eu.need.sono = 0.8; __mvp.eu.vida = 0.4; __mvp.G.min = 21*60")
    movel('cama'); esp(3500)
    ok(e("__mvp.eu.need.sono") < 0.1 and e("__mvp.eu.vida") > 0.9, 'dormir em casa descansa e cura bem')
    print('   aviso:', texto_jogo())
    # o aluguel vence
    e("(()=>{const m=__mvp; m.G.dia=m.G.casa.ate; m.amanhecer(m.G.dia)})()"); esp(900)
    ok(not e("__mvp.temCasa()"), 'o aluguel vence depois de sete dias')
    vai(pc[0], pc[1] + 50); esp(300); print('   dica vencida:', dica()); tecla('KeyE', 300); print('   placa:', e("__mvp.G.fala && __mvp.G.fala.linhas.join(' | ')")); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.conta(__mvp.G.bau,'lenha')") == 3, 'as coisas do baú ficam guardadas mesmo com o aluguel vencido')
    # comprar consertando
    e("__mvp.guarda(__mvp.eu.corpo.grade,'sucata',12); __mvp.guarda(__mvp.eu.corpo.grade,'lenha',6); __mvp.eu.corpo.cunhas = 700")
    vai(to[0], to[1] + 60); esp(200); tecla('KeyE', 300); fala_ate_menu(); print('   ops tonha:', opcoes())
    escolhe('Comprar a casa: consertar o telhado'); fala_ate_menu(); fecha_tudo()
    ok(e("__mvp.G.casa.dono") and e("__mvp.temCasa()"), 'consertando o telhado, a casa fica sua de vez')
    tecla('KeyE', 300); fala_ate_menu(); print('   ops tonha depois:', opcoes()); fecha_tudo()
    # fps perto da casa
    vai(pc[0], pc[1] + 50); esp(1500)
    fps = e("new Promise(r=>{let n=0;const t0=performance.now();const f=()=>{n++; if(performance.now()-t0<2000) requestAnimationFrame(f); else r(n/((performance.now()-t0)/1000))}; requestAnimationFrame(f)})")
    # sem placa de vídeo, os personagens nítidos (4 vezes mais pontos na tela) pesam aqui; o limite vale com a opção leve
    print('   fps na casa, nítido:', round(fps, 1)); e("__mvp.TELA.leve = true; dispatchEvent(new Event('resize'))"); esp(500)
    fps = e("new Promise(r=>{let n=0;const t0=performance.now();const f=()=>{n++; if(performance.now()-t0<2000) requestAnimationFrame(f); else r(n/((performance.now()-t0)/1000))}; requestAnimationFrame(f)})")
    print('   fps na casa, leve:', round(fps, 1)); ok(fps > 55, 'fps perto da casa com os personagens nítidos desligados'); e("__mvp.TELA.leve = false; dispatchEvent(new Event('resize'))"); esp(300)
    e("__mvp.eu.corpo.cunhas = 300; __mvp.eu.need.sono = 0.1"); fecha_tudo()

    # ---------- v44: caixa das lojas, contrabando, organizar, trocar de arma, flechas ----------
    fecha_tudo(); vai(e("__mvp.zuleica.x"), e("__mvp.zuleica.y") + 70); e("__mvp.G.min = 12*60"); esp(200)
    e("__mvp.abasteceLojas(true)"); e("__mvp.abreLoja('zuleica')"); esp(400)
    ok(e("__mvp.PN.aberto && __mvp.PN.loja && __mvp.PN.loja.cunhas") is not None and 'em caixa' in e("document.getElementById('painel').innerText"), 'a loja mostra quantas cunhas o vendedor tem em caixa')
    e("__mvp.guarda(__mvp.eu.corpo.grade,'erva',2)"); no_cursor('erva'); tecla('KeyU', 300)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'erva')") == 2 and 'contrabando' in e("document.getElementById('aviso').textContent"), 'a Zuleica não compra contrabando (erva-de-sal)')
    e("__mvp.PN.loja.cunhas = 1; __mvp.guarda(__mvp.eu.corpo.grade,'faca',1)"); no_cursor('faca'); c0 = e("__mvp.eu.corpo.cunhas"); tecla('KeyU', 300)
    ok(e("__mvp.eu.corpo.cunhas") == c0 and 'caixa daqui acabou' in e("document.getElementById('aviso').textContent"), 'sem cunhas em caixa, o vendedor não compra')
    fecha_tudo()
    # v49: o estoque muda por dia, e o que você levou por último demora a voltar
    e("__mvp.abasteceLojas(true)"); e("__mvp.abreLoja('zuleica')"); esp(300)
    uni = e("(()=>{const e=__mvp.PN.loja.grade.l.find(x=>!__mvp.ITENS[x.it.id].max && !x.it.rar); if(!e) return null; __mvp.PN.cur={area:'loja',x:e.x,y:e.y}; __mvp.eu.corpo.cunhas=999; return e.it.id})()")
    tecla('KeyU', 300); fecha_tudo()
    volta = e(f"(()=>{{let n=0; for(let k=0;k<12;k++){{__mvp.abasteceLojas(); if(__mvp.G.lojas.zuleica.grade.l.some(x=>x.it.id==='{uni}')) n++;}} return n}})()")
    ok(uni and e(f"__mvp.G.esgotou['zuleica:{uni}']") == e("__mvp.G.dia") and volta == 0, f'comprou o único {uni}: nos dias seguintes ele não volta ({volta})')
    varia = e("(()=>{const s=new Set(); for(let k=0;k<12;k++){__mvp.abasteceLojas(); s.add(__mvp.G.lojas.bento.grade.l.map(x=>x.it.id+x.it.q).sort().join())} return s.size})()")
    ok(varia > 3, f'o estoque do Bento muda de um dia para o outro ({varia} estoques diferentes em 12 dias)')
    e(f"__mvp.G.dia += 6"); esp(400)   # deixa o jogo virar o dia antes de encher a loja
    ok(e(f"(()=>{{__mvp.abasteceLojas(true); return __mvp.G.lojas.zuleica.grade.l.some(x=>x.it.id==='{uni}')}})()"), 'depois de uns dias ele volta')
    e(f"__mvp.G.dia -= 6"); e("__mvp.abasteceLojas(true)")
    pil = e("(()=>{const m=__mvp; for(const [k,l] of Object.entries(m.LOJAS)) {const id=l.vende.find(i=>m.ITENS[i].max>1); if(id) return [k,id];} return null})()")
    e(f"__mvp.G.esgotou['{pil[0]}:{pil[1]}'] = __mvp.G.dia - 1; __mvp.abasteceLojas(true)")
    ok(e(f"__mvp.G.lojas['{pil[0]}'].grade.l.some(x=>x.it.id==='{pil[1]}')"), f'comida e coisa de pilha ({pil[1]}) voltam no dia seguinte')
    e("__mvp.abreLoja('lua')"); esp(400)
    if e("__mvp.PN.aberto && !!__mvp.PN.loja"):
        e("__mvp.PN.loja.cunhas = 300"); no_cursor('erva'); c0 = e("__mvp.eu.corpo.cunhas"); tecla('KeyU', 300)
        ok(e("__mvp.eu.corpo.cunhas") > c0, 'a Lua compra o contrabando')
    else:
        ok(False, 'a Lua abre a loja (diag: %s)' % e("document.getElementById('aviso').textContent"))
    fecha_tudo()
    e("__mvp.guarda(__mvp.eu.corpo.grade,'polvora',1); __mvp.G.rep.imperio = 0; __mvp.G.q.revistaDia = -1"); r0 = e("__mvp.G.rep.imperio")
    e("__mvp.revistaCobrador(__mvp.cidadao('cobrador'))"); esp(300)
    ok(e("__mvp.conta(__mvp.eu.corpo.grade,'polvora')") == 0 and e("__mvp.G.rep.imperio") < r0, 'o Cobrador do Império revista e toma o contrabando')
    fala_ate_menu(); fecha_tudo()
    e("(()=>{const g=__mvp.eu.corpo.grade; g.l=g.l.filter(x=>x.it.id!=='pao'); g.l.push({x:0,y:0,it:__mvp.novoItem('pao',1)}); const v=(()=>{for(let y=g.gh-1;y>=0;y--)for(let x=g.gw-1;x>=0;x--) if(!g.l.some(e=>{const d=__mvp.ITENS[e.it.id];const w=e.it.gira?d.h:d.w,h=e.it.gira?d.w:d.h;return x>=e.x&&x<e.x+w&&y>=e.y&&y<e.y+h})) return [x,y]})(); if(v) g.l.push({x:v[0],y:v[1],it:__mvp.novoItem('pao',2)});})()")
    e("__mvp.abrePainel('inventario')"); esp(300); tecla('KeyO', 300)
    ok(e("__mvp.eu.corpo.grade.l.filter(x=>x.it.id==='pao').length") == 1, 'O (ou LT) organiza a mochila e junta as pilhas')
    ok(e("!!document.getElementById('btOrganiza')"), 'a mochila tem o botão Organizar')
    fecha_tudo()
    a1 = e("__mvp.eu.corpo.eq.arma1 && __mvp.eu.corpo.eq.arma1.id"); e("__mvp.eu.corpo.eq.arma2 = __mvp.novoItem('lanca')")
    tecla('KeyF', 300)
    ok(e("__mvp.eu.corpo.eq.arma1.id") == 'lanca' and e("__mvp.eu.corpo.eq.arma2 && __mvp.eu.corpo.eq.arma2.id") == a1, 'F troca a arma da mão com a das costas')
    botao(10); ok(e("__mvp.eu.corpo.eq.arma1.id") == a1, 'L3 no controle troca de volta')
    e("__mvp.eu.ferida.tronco = 0.7"); e("__mvp.abrePainel('personagem')"); esp(300)
    tx = e("document.getElementById('painel').innerText")
    ok('Proteção da roupa' in tx, 'o painel do corpo separa os ferimentos da proteção da roupa')
    fecha_tudo(); e("__mvp.eu.ferida.tronco = 0")
    bi = e("__mvp.bandidos.findIndex(b=>!b.chefe&&!b.boss&&!b.caido)")
    n0 = e("__mvp.G.noChao.filter(c=>c.id==='flecha').reduce((s,c)=>s+c.q,0)")
    e(f"(()=>{{const b=__mvp.bandidos[{bi}]; b.cravadas={{flecha:2}}; __mvp.derruba(b, __mvp.eu)}})()"); esp(200)
    ok(e("__mvp.G.noChao.filter(c=>c.id==='flecha').reduce((s,c)=>s+c.q,0)") >= n0 + 2, 'as flechas cravadas caem no chão quando ele cai')

    # ---------- a raça escamada ----------
    d = e("__mvp.dadosSave()"); d['eu']['raca'] = 'escamado'
    e("d => { __mvp.aplicaSave(d) }", d); esp(300)
    ok(e("__mvp.eu.raca") == 'escamado' and e("__mvp.eu.folha") == 'escamado', 'o save guarda a raça (escamado)')
    s1 = e("__mvp.eu.need.sede"); e("__mvp.G.min = 12*60"); esp(3000)
    ok(e("__mvp.eu.need.sede") > s1, 'a sede do escamado ainda sobe (só que mais devagar)')
    pg.screenshot(path=os.path.join(FOTOS, 'escamado.png'))
    ok(e("__mvp.cidadaos.some(c=>c.folha==='escamado')"), 'tem Escamados no Ponto Final')
    d['eu']['raca'] = 'humano'; e("d => { __mvp.aplicaSave(d) }", d); esp(300)
    vai(L['poco']['x'] + 200, L['poco']['y'] + 150)

    # ---------- Lote 5: o deserto vivo ----------
    e("(()=>{const m=__mvp; m.eu.vida=1; m.G.min=12*60; m.G.dia=Math.max(m.G.dia,3); m.G.tormenta={dia:m.G.dia, em:12*60-10, dur:120, avisou:true, passou:false}})()")
    esp(1500)
    ok(e("__mvp.forcaTormenta()") > 0.2, 'a tempestade de areia começa na hora marcada')
    e("__mvp.G.tormenta=null"); esp(300)
    e("(()=>{const m=__mvp; m.fimDaViagem(); m.G.min=10*60; m.comecaViagem('mascate')})()"); esp(300)
    ok(e("__mvp.VIAGEM.tipo") == 'mascate' and not e("__mvp.viajantes[3].oculto"), 'um mascate atravessa o deserto')
    vx, vy = e("__mvp.viajantes[3].x"), e("__mvp.viajantes[3].y")
    vai(vx + 20, vy + 70); e("(()=>{const m=__mvp; m.CAO.modo='fica'; m.CAO.x=m.eu.x+900; m.CAO.y=m.eu.y+600})()")   # o Biscoito longe: o E é para o mascate
    e("(()=>{const m=__mvp, v=m.viajantes[3]; m.eu.x=v.x+10; m.eu.y=v.y+55})()"); esp(120)   # ele não para de andar: chega junto dele de novo
    tecla('KeyE', 500); fala_ate_menu(); e("__mvp.CAO.modo='segue'")
    if 'Ver o fardo' not in opcoes():
        print('   diag mascate:', e("[__mvp.G.modo, !!__mvp.G.evento, __mvp.G.menu && __mvp.G.menu.titulo, __mvp.VIAGEM.tipo, Math.round(__mvp.viajantes[3].x-__mvp.eu.x), Math.round(__mvp.viajantes[3].y-__mvp.eu.y), __mvp.eu.caido, __mvp.gente.filter(b=>!b.oculto&&Math.hypot(b.x-__mvp.eu.x,b.y-__mvp.eu.y)<500).map(b=>b.nome||b.fera||b.grupo)]"), opcoes())
        pg.screenshot(path='prints/diag_mascate.png')
    ok('Ver o fardo' in opcoes(), 'dá para negociar com o mascate')
    if e("!!__mvp.G.menu"): escolhe('Ver o fardo'); esp(400)
    ok(e("__mvp.PN.aberto && __mvp.PN.loja && __mvp.PN.loja.nome") == 'O fardo do mascate', 'o fardo do mascate abre como loja')
    fecha_tudo()
    e("__mvp.fimDaViagem()")
    c = e("(()=>{const c=__mvp.cenaDeBriga(__mvp.eu,true); return c&&{x:c.x,y:c.y}})()")
    ok(bool(c), 'uma briga acontece longe de você')
    if c:
        vai(c['x'], c['y'] + 150); esp(900)
        ok('briga' in texto_jogo(), 'chegando na briga, o jogo conta o que houve')
    ok(e("__mvp.tocas().length") >= 5 and e("(__mvp.G.trilhas||[]).length") > 0, 'as hienas têm tocas e deixam trilha até elas')
    ok(e("__mvp.duasCheias(7) && __mvp.duasCheias(19) && !__mvp.duasCheias(8)"), 'as duas luas ficam cheias juntas a cada doze dias')
    vai(L['poco']['x'] + 200, L['poco']['y'] + 1900)   # areia aberta: perto dos túneis, ou com tempestade no ar, ela não nasce
    e("(()=>{const m=__mvp; m.G.min=12*60; m.G.tormenta=null; m.G.torm=0; m.G.miragem=null; m.G.miragemT=0})()")
    for _ in range(40):
        e("__mvp.G.miragemT=0"); esp(80)
        if e("!!__mvp.G.miragem"): break
    ok(e("!!__mvp.G.miragem"), 'ao meio-dia aparece uma miragem')
    vai(L['poco']['x'] + 200, L['poco']['y'] + 150)
    # ---------- v49: Carga e máquinas ----------
    GU = L['guilda']
    vai(GU['x'] + 160, GU['y'] - 60); e("__mvp.G.min = 10*60"); esp(500)
    pg.screenshot(path=os.path.join(FOTOS, 'guilda.png'))
    e("__mvp.falaGuilda(__mvp.odete)"); esp(300); fala_ate_menu()
    op = opcoes()
    ok('Negociar' in op and any(o.startswith('Comprar a Corcunda') for o in op) and any(o.startswith('Comprar a Garapa') for o in op), 'a Odete, no Posto da Guilda, vende a Corcunda e a Garapa')
    fecha_tudo()
    e("__mvp.abasteceLojas(true); __mvp.abreLoja('guilda')"); esp(400)
    ok(e("!!(__mvp.PN.aberto && __mvp.PN.loja && __mvp.PN.loja.grade.l.some(x=>x.it.id==='forragem'))"), 'o Armazém da Guilda vende forragem')
    fecha_tudo()
    e("__mvp.eu.corpo.cunhas = 500; __mvp.compraCarga('garapa')"); esp(300)
    gar = "__mvp.CARGAS.find(c=>c.carga==='garapa')"
    ok(e(gar + ".dono") and e("__mvp.eu.corpo.cunhas") == 200, 'comprou a Garapa por trezentas cunhas')
    vai(GU['x'] - 700, GU['y'] + 300); esp(6000)
    dg = e(f"Math.hypot({gar}.x-__mvp.eu.x, {gar}.y-__mvp.eu.y)")
    ok(dg < 500, f'a Garapa vai atrás de você ({round(dg)})')
    pg.screenshot(path=os.path.join(FOTOS, 'garapa.png'))
    e(f"__mvp.falaCarga({gar})"); esp(300)
    op = opcoes()
    ok('Abrir a carga' in op and 'Fica aqui' in op, 'falando com ela: abrir a carga e mandar ficar')
    if 'Abrir a carga' in op:
        escolhe('Abrir a carga'); esp(300)
        ok(e("!!(__mvp.PN.aberto && __mvp.PN.loja && __mvp.PN.loja.bau)"), 'a carga abre como um baú ao lado da mochila')
    fecha_tudo()
    e(f"__mvp.guarda({gar}.grade, 'sal', 6)")
    d = e("__mvp.dadosSave()"); e(f"{gar}.dono=false; {gar}.grade.l=[]")
    e("d => { __mvp.aplicaSave(d) }", d); esp(300)
    ok(e(f"{gar}.dono") and e(f"__mvp.conta({gar}.grade,'sal')") == 6, 'o save guarda o bicho e o que ele carrega')
    e(f"{gar}.modo='fica'"); e("__mvp.abrePainel('personagem')"); esp(300)
    ok('Garapa' in e("document.getElementById('painel').innerText"), 'a ficha do personagem conta como a Garapa está')
    fecha_tudo(); e(f"{gar}.modo='segue'")
    # o Cemitério de Naves
    nv = e("(()=>{const c=__mvp.M.coisas.find(c=>c.usa==='nave'&&c.n===1); return c&&{x:c.x,y:c.y}})()")
    ok(bool(nv), 'o Cemitério de Naves tem naves para revirar')
    if nv:
        vai(nv['x'], nv['y'] + 160); esp(500)
        pg.screenshot(path=os.path.join(FOTOS, 'naves.png'))
        e("__mvp.revistaNave(__mvp.M.coisas.find(c=>c.usa==='nave'&&c.n===1))"); esp(200)
        ok(e("__mvp.conta(__mvp.eu.corpo.grade,'bracoCasco')") == 1 or e("__mvp.G.noChao.some(c=>c.id==='bracoCasco')"), 'no porão da nave tem um braço de Casco')
        s0 = e("__mvp.conta(__mvp.eu.corpo.grade,'sucata')")
        e("__mvp.revistaNave(__mvp.M.coisas.find(c=>c.usa==='nave'&&c.n===1))"); esp(200)
        ok(e("__mvp.conta(__mvp.eu.corpo.grade,'sucata')") == s0, 'a mesma nave só dá coisa uma vez por dia')
    ci = e("__mvp.bandidos.findIndex(b=>b.grupo==='cascos')")
    ok(ci >= 0 and e("__mvp.bandidos.filter(b=>b.grupo==='cascos').length") >= 3 and e(f"__mvp.bandidos[{ci}].maquina && __mvp.bandidos[{ci}].folha==='casco'"), 'Cascos selvagens guardam as naves')
    if ci >= 0:
        b0 = e("__mvp.G.rep.bandidos")
        e(f"__mvp.bandidos.forEach((b,i)=>{{ if(b.grupo==='cascos' && i!=={ci}) {{ b.x+=3000; b.casa={{x:b.x,y:b.y}}; }} }})")   # os outros longe: um golpe deles na hora do botão interrompe o desmonte
        e(f"__mvp.derruba(__mvp.bandidos[{ci}], __mvp.eu)"); esp(200)
        ok(e("__mvp.G.rep.bandidos") == b0, 'derrubar um Casco não mexe com a fama dos bandidos')
        bx, by = e(f"__mvp.bandidos[{ci}].x"), e(f"__mvp.bandidos[{ci}].y")
        vai(bx + 30, by + 40); esp(500)
        ok('Desmontar o Casco' in dica(), f'perto do Casco caído: "Desmontar o Casco" ({dica()})')
        tecla('KeyE', 400)
        ok(e("__mvp.conta(__mvp.eu.corpo.grade,'chapaCasco')") >= 1 or e("__mvp.G.noChao.some(c=>c.id==='chapaCasco')"), 'desmontado, o Casco dá chapa e peças')
    # a raça Casco
    d = e("__mvp.dadosSave()"); d['eu']['raca'] = 'casco'
    e("d => { __mvp.aplicaSave(d) }", d); esp(300)
    ok(e("__mvp.eu.raca") == 'casco' and e("__mvp.eu.folha") == 'casco', 'o save guarda a raça Casco')
    e("(()=>{const g=__mvp.eu.corpo.grade; __mvp.guarda(g,'pao',1); __mvp.guarda(g,'oleo',1); __mvp.eu.need.fome=0.8})()")
    e("__mvp.usaItem(__mvp.eu.corpo.grade.l.find(x=>x.it.id==='pao'))"); esp(1900)
    ok(e("__mvp.eu.need.fome") >= 0.79, 'o Casco não come pão')
    e("__mvp.usaItem(__mvp.eu.corpo.grade.l.find(x=>x.it.id==='oleo'))"); esp(1900)
    ok(e("__mvp.eu.need.fome") < 0.4, 'o óleo mata a fome do Casco')
    e("__mvp.G.min = 12*60"); esp(1500)
    ok(e("__mvp.clima().sol") == 0 and e("__mvp.G.queima||0") == 0, 'o sol não queima a chapa do Casco')
    e("__mvp.abrePainel('personagem')"); esp(300)
    tx = e("document.getElementById('painel').innerText")
    ok('Óleo' in tx and 'Calor' in tx and 'Fome' not in tx, 'no painel do Casco: óleo, calor e descanso')
    pg.screenshot(path=os.path.join(FOTOS, 'casco.png'))
    fecha_tudo()
    d['eu']['raca'] = 'humano'; e("d => { __mvp.aplicaSave(d) }", d); esp(300)
    vai(L['poco']['x'] + 200, L['poco']['y'] + 150)
    # ---------- estresse: botões aleatórios ----------
    random.seed(7)
    e("__mvp.eu.vida = 1; __mvp.eu.need.sede = 0; __mvp.eu.need.fome = 0; __mvp.eu.need.sono = 0")
    TECLAS = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'KeyJ', 'KeyK', 'KeyL', 'Space', 'KeyE', 'KeyC', 'ShiftLeft', 'Tab', 'KeyM', 'Escape', 'Enter', 'KeyQ', 'KeyX', 'KeyZ', 'KeyU', 'KeyR', 'KeyG']
    for i in range(180):
        k = random.choice(TECLAS)
        pg.keyboard.down(k); esp(random.randint(30, 260)); pg.keyboard.up(k)
        if random.random() < 0.3:
            bt = random.choice([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13])
            e(f"__pad.buttons[{bt}].pressed=true"); esp(80); e(f"__pad.buttons[{bt}].pressed=false")
        if i % 40 == 0:
            e("__mvp.eu.vida = Math.max(__mvp.eu.vida, 0.5)")
    for _ in range(8):
        if not (e("!!__mvp.G.menu") or e("__mvp.PN.aberto") or e("!!__mvp.G.fala") or e("!!__mvp.G.evento")):
            break
        tecla('Escape', 300); esp(600)
    if e("__mvp.G.modo") != 'jogo':
        esp(300); tecla('Enter', 400)
    esp(3500)
    x0 = e("__mvp.eu.x"); pg.keyboard.down('KeyA'); esp(700); pg.keyboard.up('KeyA')
    ok(e("Number.isFinite(__mvp.eu.x) && Number.isFinite(__mvp.eu.y)") and e("__mvp.G.modo") == 'jogo' and (e("__mvp.eu.x") != x0 or e("!!__mvp.G.evento")),
       'depois de botões aleatórios, o jogo segue andando')
    # ---------- regras ----------
    ok(not re.search(r'\d', texto_jogo()), 'nenhum número nos textos do jogo')
    fps = e("new Promise(r=>{let n=0;const t0=performance.now();function f(){n++; if(performance.now()-t0<3000) requestAnimationFrame(f); else r(n/3)} requestAnimationFrame(f)})")
    print('fps no navegador de teste (sem placa de vídeo, 1920x1080):', round(fps, 1))
    e("__mvp.G.min = 12*60"); vai(L['ferrugem']['x'], L['ferrugem']['y'] + 330)
    pg.keyboard.down('KeyW'); esp(700); pg.keyboard.up('KeyW'); esp(300)
    pg.screenshot(path=os.path.join(FOTOS, 'ferrugem.png'))
    ok(not erros, 'console sem erros %s' % erros[:3])
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
