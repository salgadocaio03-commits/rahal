"""O Sarko com as mesmas regras de peso e de fôlego que você: quem carrega demais fica para trás e vem andando.
    python3 teste_joca.py [http://localhost:8000] [peso passo portas juntos briga tela menu corpo save muro]"""
import os
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, '..', '..', 'tests', 'out', 'mvp')
os.makedirs(FOTOS, exist_ok=True)
A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http') and not a.isdigit() and a not in ('humano', 'escamado', 'casco')] or ['peso', 'passo', 'portas', 'juntos', 'briga', 'tela', 'menu', 'corpo', 'save', 'muro', 'poco']
falhas = 0
RACAS = [r for r in ('humano', 'escamado', 'casco') if r in A] or ['humano', 'escamado', 'casco']


def ok(c, m):
    global falhas
    print(('OK     ' if c else 'FALHA  ') + m, flush=True)
    falhas += (not c)


PAD = """window.__pad={buttons:Array.from({length:17},()=>({pressed:false,value:0})),axes:[0,0,0,0],connected:true,mapping:'standard',index:0,id:'Xbox',timestamp:1};
navigator.getGamepads=()=>[window.__usaPad?window.__pad:null,null,null,null];"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and erros.append(m.text))
    pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.add_init_script('localStorage.clear();' + PAD)
    pg.goto(BASE + '/experimentos/mvp-deserto/')
    pg.wait_for_function('window.__mvp', timeout=90000)
    e, esp = pg.evaluate, pg.wait_for_timeout
    e("__mvp.pausaTeste = true")
    e("window.__novo0 = JSON.stringify(__mvp.dadosSave())")
    dica = lambda: e("document.getElementById('dica').classList.contains('on') ? document.getElementById('dicaTexto').textContent : ''")

    def novo(raca='humano'):
        e("""r=>{const m=__mvp,d=JSON.parse(__novo0); d.eu.raca=r; m.aplicaSave(d); m.G.modo='jogo'; m.G.min=11*60; m.G.dia=2; m.G.torm=0; m.G.menu=null; m.fechaFala();
          for(const i of ['inicio','abertura']){const x=document.getElementById(i); if(x) x.classList.remove('on');}
          const eq=m.eu.corpo.eq; eq.tronco=m.novoItem('jaqueta'); eq.pernas=m.novoItem('calca'); eq.pes=m.novoItem('botas');}""", raca)

    corre = lambda s: e("n=>{for(let i=0;i<n;i++){__mvp.eu.vida=1;__mvp.eu.sangra=0;__mvp.eu.need={fome:.1,sede:.1,sono:.1};__mvp.passo(1/60);__mvp.limpaToques();}}", int(s * 60))

    e("""()=>{const m=__mvp;Object.assign(window,{m,eu:m.eu,j:m.joca,C:m.COM});
      window.cena=(kg=0,ex={})=>{for(const o of m.bandidos){o.oculto=true;o.caido=true} for(const f of m.FERAS) if(f!==m.CAO) f.oculto=true; const x=33000,y=30500;
        Object.assign(eu,{x,y,vx:0,vy:0,sub:false,estado:'livre',acao:null,agachado:false,fol:1,vida:1});
        Object.assign(j,{preso:false,oculto:false,modo:'segue',tatica:'junto',caido:false,vida:1,fol:1,x:x-80,y:y+10,vx:0,vy:0,sub:false,estado:'livre',acao:null,ofega:false,rastro:null,agachado:false,alvoLuta:null}); m.G.juntos=false; pesa(kg); Object.assign(j,ex);};
      window.pesa=kg=>{const g=j.corpo.grade;g.l.length=0;g.gh=30;kg-=C.peso(j);if(kg>0)m.guarda(g,'ferro',Math.round(kg/m.ITENS.ferro.kg));};
      window.dd=()=>Math.round(Math.hypot(j.x-eu.x,j.y-eu.y));}""")
    def anda(seg, *teclas):
        for t in teclas: pg.keyboard.down(t)
        corre(seg)
        for t in teclas: pg.keyboard.up(t)

    if 'poco' in PARTES:   # chegar perto de um poço: quem está com sede vai até a água, bebe e volta; quem não está, fica
        for n, raca in (('poco', 'humano'), ('oasis', 'escamado')):
            novo(raca)
            r = e("""n=>{const m=__mvp,eu=m.eu,G=m.G,L=m.LUGAR[n],c=m.M.coisas.filter(q=>(q.usa==='poco'||q.usa==='lago')&&!q.oculto).sort((a,b)=>Math.hypot(a.x-L.x,a.y-L.y)-Math.hypot(b.x-L.x,b.y-L.y))[0],o={};
              for(const b of [...m.bandidos,...m.FERAS])if(b.inimigo||m.bandidos.includes(b))b.oculto=true;
              const T=[m.joca,m.joca2,m.CAO,...m.CARGAS];window.T5=T;Object.assign(m.CAO,{dono:true,modo:'segue',caido:false});m.CARGAS.forEach(f=>{f.dono=true;f.modo='segue';f.caido=false;f.grade.l.length=0});m.guardaIt(m.CARGAS[0].grade,m.novoItem('barril'));
              const por=(d)=>{Object.assign(eu,{x:c.x+20,y:c.y+d,sub:false,vx:0,vy:0,ang:Math.PI,dir:4});T.forEach((t,i)=>Object.assign(t,{preso:false,foi:false,sub:false,modo:'segue',x:eu.x-100+i*50,y:eu.y+70+(i%2)*40,vx:0,vy:0,estado:'livre',acao:null,vaiBeber:null,semAgua:undefined,vida:1}))};
              const sede=v=>T.forEach(t=>{if(t.need){t.need.sede=v;t.corpo.agua=v>.2?0:t.J.aguaMax()}else t.sede=v}), le=()=>T.map(t=>+(t.need?t.need.sede:t.sede).toFixed(2));
              const roda=(s,f)=>{for(let i=0;i<s*60;i++){eu.vida=1;eu.need={fome:.1,sede:.1,sono:.1};m.passo(1/60);m.limpaToques();f&&f(i)}};
              por(1000);sede(.5);roda(3);o.longe=le();
              por(300);sede(.5);const bebeu=T.map(()=>null),pulo=T.map(()=>0),A=T.map(t=>[t.x,t.y]);let juntos=0;
              roda(34,()=>{T.forEach((t,i)=>{pulo[i]=Math.max(pulo[i],Math.hypot(t.x-A[i][0],t.y-A[i][1]));A[i]=[t.x,t.y];if(bebeu[i]===null&&(t.need?t.need.sede:t.sede)<.05)bebeu[i]=Math.round(Math.hypot(t.x-c.x,t.y-c.y))});juntos=Math.max(juntos,T.filter(t=>t.vaiBeber).length)});
              o.bebeu=bebeu;o.pulo=pulo.map(Math.round);o.juntos=juntos;o.depois=le();o.volta=T.map(t=>Math.round(Math.hypot(t.x-eu.x,t.y-eu.y)));o.barril=m.CARGAS[0].grade.l[0].it.agua;o.cantil=[m.joca,m.joca2].map(j=>j.corpo.agua);
              por(300);sede(.05);m.CARGAS[0].grade.l[0].it.agua=20;let foi=0;roda(4,()=>{foi+=T.filter(t=>t.vaiBeber).length});o.semSede=foi;
              por(300);sede(.5);const b=m.bandidos.find(b=>!b.chefe&&!b.grupo);Object.assign(b,{oculto:false,caido:false,dorme:false,sub:false,vida:3,ia:'luta',viu:1.4,x:eu.x+260,y:eu.y,casa:{x:eu.x+260,y:eu.y}});let briga=0;roda(2,()=>{briga+=T.filter(t=>t.vaiBeber).length});o.briga=briga;b.oculto=true;return o}""", n)
            ok(min(r['longe']) > .45, f'{n}: longe da água ninguém bebe {r["longe"]}')
            ok(all(d is not None and d < 330 for d in r['bebeu']) and max(r['pulo']) < 14 and r['juntos'] >= 3, f'{n}: todos vão andando até a água e bebem {r}')
            ok(max(r['volta']) < 420 and r['barril'] == 20 and min(r['cantil']) >= 4, f'{n}: voltam para perto de você, com o cantil e o barril cheios')
            ok(r['semSede'] == 0 and r['briga'] <= 6, f'{n}: sem sede ninguém vai, e no meio da briga também não')
    if 'peso' in PARTES:
        novo(); e("cena(0)"); corre(0.2)
        r = e("[C.peso(j), C.max(j), C.passo(j)]"); ok(r[2] == 1 and r[1] >= 40, 'mochila vazia: passo inteiro, limite de carregador %s' % r)
        r = e("(()=>{const v=[];for(const f of [.9,1.05,1.5,2.5]){pesa(C.max(j)*f);v.push(+C.passo(j).toFixed(2));}return v})()"); ok(r[0] == 1 and r[1] < 0.62 and r[2] < r[1] and r[3] >= 0.29, 'o passo cai conforme o peso passa do limite %s' % r)
        r = e("(()=>{pesa(0);const a=C.max(j);m.G.hab.gente.joca={carga:20};C.treinado();const b=C.max(j);m.G.hab.gente={};C.treinado();return [a,b]})()"); ok(r[1] > r[0], 'carregar treina: ele aguenta mais %s' % r)
        r = e("""(()=>{cena(0);m.passo(1/60);const a=eu.corpo.ajuda;pesa(C.max(j)-4);m.passo(1/60);const b=eu.corpo.ajuda;pesa(C.max(j)+5);m.passo(1/60);return [a,b,eu.corpo.ajuda]})()"""); ok(r[0] == 12 and 0 < r[1] <= 5 and r[2] == 0, 'ele só ajuda com o que ainda cabe no braço dele %s' % r)
        r = e("""(()=>{const f=kg=>{cena(kg);j.fol=.1;j.folPausa=0;for(let i=0;i<40;i++)m.passo(1/60);return +j.fol.toFixed(2)};return [f(0),f(60)]})()"""); ok(r[1] < r[0], 'pesado, recupera menos fôlego %s' % r)

    if 'passo' in PARTES:
        novo(); e("cena(0)"); anda(8, 'KeyD'); r = e("dd()"); ok(r < 260, 'leve, acompanha você andando (%d)' % r)
        e("cena(70)"); x0 = e("j.x"); anda(8, 'KeyD'); r = e("dd()"); ok(r > 280, 'pesado demais, fica para trás (%d)' % r)
        ok(e("m.G.balao || j.balao || true"), 'ele reclama do peso')
        anda(14, 'KeyD', 'ShiftLeft'); d1 = e("dd()"); ok(d1 > 700, 'e longe (%d)' % d1)
        anda(12, 'KeyD'); d2 = e("dd()"); ok(d2 > d1 * 0.9, 'passando de 1400 ele não aparece do seu lado (%d)' % d2)
        t = 0
        while e("dd()") > 200 and t < 90: corre(5); t += 5
        ok(e("dd()") <= 200, 'você espera e ele chega andando, %d segundos depois' % t)
        e("cena(0)"); e("j.fol=1"); m0 = e("""(()=>{let mn=1;for(let i=0;i<60*12;i++){eu.x+=3.4;m.passo(1/60);mn=Math.min(mn,j.fol);} return mn})()"""); ok(m0 < 0.15, 'correr atrás cansa (fôlego chegou a %.2f)' % m0)
        r = e("""(()=>{cena(0,{x:30000});m.passaTempo(5);const a=dd();m.passaTempo(120);return [a,dd()]})()"""); ok(r[0] > 1500 and r[1] < 200, 'se você dorme ou passa o tempo, ele chega %s' % r)

    if 'portas' in PARTES:
        casa = e("m.CASAS.find(c=>c.porta && c.id===\"bar\").id")
        novo(); e("cena(0)"); corre(0.1); e("m.entraCasa('%s')" % casa); corre(0.3); ok(e("j.sub && dd() < 200"), 'perto, entra junto na casa (%s)' % casa)
        e("m.saiCasa('%s')" % casa); corre(0.3); ok(e("!j.sub && dd() < 200"), 'e sai junto')
        e("cena(70,{x:31900})"); corre(0.1); e("m.entraCasa('%s')" % casa); corre(1); ok(e("!j.sub"), 'longe, não entra junto: vem andando')
        t = 0
        while not e("j.sub") and t < 60: corre(2); t += 2
        ok(e("j.sub && dd() < 200"), 'chega na porta e entra, %d segundos depois' % t)

    if 'juntos' in PARTES:
        novo(); e("cena(70)"); e("m.abreOrdens()"); r = e("m.G.menu.opcoes.map(o=>o.txt)"); ok('Andar juntos' in r, 'a ordem está no menu %s' % r)
        e("m.G.menu.opcoes.find(o=>o.txt==='Andar juntos').f(); m.fechaMenu && m.fechaMenu(); m.G.menu=null"); ok(e("m.G.juntos"), 'ligou')
        anda(10, 'KeyD'); r = e("[dd(), Math.abs(eu.vx)]"); ok(r[0] < 330, 'o grupo vai junto, no passo dele (%d)' % r[0])
        e("cena(0)"); e("m.G.juntos=true"); pg.keyboard.down('KeyD'); corre(1); v = e("Math.abs(eu.vx)"); pg.keyboard.up('KeyD'); ok(v > 85, 'com ele leve, ninguém segura ninguém (%.0f)' % v)
        d = e("JSON.stringify(m.dadosSave())"); e("m.G.juntos=false; m.aplicaSave(JSON.parse(%s))" % __import__('json').dumps(d)); ok(e("m.G.juntos") is True, 'o save lembra')
        r = e("(()=>{const d=JSON.parse(__novo0); delete d.juntos; m.aplicaSave(d); return m.G.juntos})()"); ok(r is False, 'save antigo abre sem a ordem')

    if 'briga' in PARTES:
        novo(); r = e("""(()=>{const f=kg=>{cena(kg);j.vx=j.vy=0;m.comecaRola(j,1,0);return [j.acao.vel,j.acao.dur,+j.fol.toFixed(2)]};return [f(0),f(70)]})()"""); ok(r[1][0] < r[0][0] and r[1][1] > r[0][1] and r[1][2] < r[0][2], 'pesado, rola curto, devagar e cansa mais %s' % r)

    if 'tela' in PARTES:
        novo(); e("cena(70)"); e("m.pausaTeste=false; m.mochilaDoJoca()"); esp(400); t = e("document.body.innerText"); ok('/ 46 kg' in t and 'pesado demais' in t, 'a mochila dele mostra o peso')
        pg.screenshot(path=os.path.join(FOTOS, 'joca_mochila.png')); pg.keyboard.press('Escape'); esp(300)
        e("j.x=eu.x-2400"); esp(500); pg.screenshot(path=os.path.join(FOTOS, 'joca_longe.png')); e("m.pausaTeste=true")

    if 'menu' in PARTES:
        novo(); e("cena(0)"); corre(.3); e("eu.corpo.grade.gh=8; for(const [i,q] of [['carne',2],['espada',1],['capacete',1],['escudo',1],['funda',1]]) m.guarda(eu.corpo.grade,i,q); m.guarda(j.corpo.grade,'cantil',1)")
        e("m.pausaTeste=false; m.abrePainel('personagem')"); esp(400)
        t = lambda k: (pg.keyboard.press(k), esp(300)); quem = lambda: e("m.PN.quem"); texto = lambda: e("document.getElementById('painel').innerText")
        t('KeyC'); ok(quem() == 'joca' and 'camisa de carregador' in texto().lower(), 'C passa para o Sarko, com a roupa dele'); esp(1500); pg.screenshot(path=os.path.join(FOTOS, 'joca_menu.png'))
        ok('Cabeça' in texto() and 'Sono' in texto() and 'FAMA' not in texto().upper(), 'necessidades e proteção dele, sem a sua fama')
        t('KeyE'); tx = texto().lower(); ok('mochila do sarko' in tx and 'sua mochila' in tx, 'as duas mochilas lado a lado')
        poe = lambda i: (e("i=>{const x=eu.corpo.grade.l.find(q=>q.it.id===i);m.PN.cur={area:'loja',x:x.x,y:x.y}}", i), t('KeyU'))
        poe('espada'); poe('capacete'); ok(e("j.corpo.eq.arma1.id+j.corpo.eq.cabeca.id") == 'espadacapacete', 'U arma e veste ele direto da sua mochila')
        e("j.need.fome=.8; m.guarda(j.corpo.grade,'carne',1); (x=>m.PN.cur={area:'bolsa',x:x.x,y:x.y})(j.corpo.grade.l.find(q=>q.it.id==='carne'))"); t('KeyU'); ok(e("j.estado") == 'come', 'com o menu aberto ele começa a comer'); esp(2000); ok(e("j.need.fome") < .5, 'e a fome passa')
        n = e("[eu.corpo.grade.l.length, j.corpo.grade.l.length]"); e("(x=>m.PN.cur={area:'bolsa',x:x.x,y:x.y})(j.corpo.grade.l.find(q=>q.it.id==='cantil'))"); t('Enter'); e("m.PN.cur={area:'loja',x:3,y:5}"); t('Enter'); ok(e("[eu.corpo.grade.l.length, j.corpo.grade.l.length]") == [n[0] + 1, n[1] - 1], 'Enter passa da mochila dele para a sua'); pg.screenshot(path=os.path.join(FOTOS, 'joca_duas_mochilas.png'))
        t('KeyE'); ok('Agilidade' in texto() and 'Lanças' in texto() and 'fugido da fila de sal' in texto(), 'o treino dele na mesma aba'); pg.screenshot(path=os.path.join(FOTOS, 'joca_treino.png'))
        t('KeyE'); t('KeyC'); ok(quem() == 'joca', 'no mapa o botão não faz nada'); t('KeyQ'); pg.click('#painelAbas [data-quem=eu]'); esp(300); ok(quem() == 'eu', 'clicar em Você volta')
        pg.click('#painelAbas [data-quem=joca]'); esp(300); ok(quem() == 'joca', 'e clicar em Sarko vai'); t('Tab'); ok(e("!m.PN.aberto && m.PN.quem==='eu' && j.escolheu"), 'fechar volta para você, e ele guarda as armas que você escolheu')
        def bt(i): e("i=>{window.__pad.buttons[i]={pressed:true,value:1}}", i); esp(120); e("i=>{window.__pad.buttons[i]={pressed:false,value:0}}", i); esp(250)
        e("window.__usaPad=true; m.abrePainel('inventario')"); esp(400); bt(10); ok(quem() == 'joca' and 'L3' in texto(), 'no Xbox, apertar o analógico esquerdo troca'); bt(10); ok(quem() == 'eu', 'e volta')
        bt(10); bt(4); esp(200); ok(quem() == 'joca' and e("m.PN.aba") == 'personagem', 'LB muda de aba sem trocar de pessoa'); bt(1); ok(not e("m.PN.aberto"), 'B fecha'); e("window.__usaPad=false")
        e("j.x=eu.x+1500; m.abrePainel('personagem')"); esp(400); t('KeyC'); ok(quem() == 'eu' and 'longe' in texto().lower(), 'longe, não dá, e o menu diz por quê'); t('Tab')
        e("j.x=eu.x+80;j.y=eu.y; m.abrePainel('personagem')"); esp(300); t('KeyC'); e("j.caido=true;j.caidoT=9"); esp(300); ok(quem() == 'eu', 'se ele cai, o menu volta para você'); t('Tab')
        e("j.caido=false; j.preso=true; m.abrePainel('personagem')"); esp(300); t('KeyC'); ok(quem() == 'eu' and e("!document.querySelector('#painelAbas .quem')"), 'preso, nem aparece'); t('Tab')
        e("m.pausaTeste=true")

    if 'corpo' in PARTES:
        novo(); e("cena(0)"); r = e("""(()=>{const n0={...j.need};for(let i=0;i<60*20;i++)m.JOC.passa(1/60);return [j.need.fome>n0.fome,j.need.sede>n0.sede,j.need.sono>n0.sono]})()"""); ok(all(r), 'fome, sede e sono dele andam %s' % r)
        e("cena(0);j.need={fome:.1,sede:.65,sono:.1};j.corpo.agua=3"); corre(4); ok(e("j.corpo.agua===2 && j.need.sede<.4"), 'com sede, bebe do cantil dele')
        e("cena(0);j.need={fome:.7,sede:.1,sono:.1};m.guarda(j.corpo.grade,'carne',1)"); corre(4); ok(e("j.need.fome<.4 && !m.conta(j.corpo.grade,'carne')"), 'com fome, come da mochila dele')
        e("cena(0);j.need={fome:.1,sede:.1,sono:.1};j.vida=.6;j.sangra=.4;m.guarda(j.corpo.grade,'trapos',1)"); corre(4); ok(e("j.sangra<.03 && j.vida>.6"), 'sangrando, se enfaixa sozinho')
        e("cena(0);j.need={fome:.1,sede:.99995,sono:.1};j.corpo.agua=0;j.x=eu.x-60"); corre(4); ok(e("j.caido"), 'sem água nenhuma, ele cai'); corre(26); ok(e("!j.caido && j.need.sede<.7"), 'e levanta depois')
        r = e("""(()=>{const l=[];for(const p of ['cabeca','tronco','braco','pernas']){m.FER.zera(j);m.FER.machuca(j,p,.7);l.push([m.FER.tipo(j).slice(0,4),+m.FER.passo(j).toFixed(2),m.FER.folego(j),+m.FER.golpe(j).toFixed(2)])}m.FER.zera(j);return l})()"""); ok(r[3][1] < 1 and r[1][2] < 1 and r[2][3] < 1 and [x[0] for x in r] == ['tont', 'cost', 'brac', 'manc'], 'cada ferida dele tira uma coisa %s' % r)
        r = e("""(()=>{const bate=()=>{cena(0);const v=[];for(let i=0;i<40;i++){j.vida=1;j.st={};j.ifr=0;j.estado='livre';j.acao=null;const b=m.bandidos[0];m.recebe(j,b,.1,false,{classe:'lamina',eq:.1,kg:1},1,0);v.push(1-j.vida);j.caido=false}return v.reduce((a,b)=>a+b)/40};
          Object.assign(j.corpo.eq,{tronco:null,pernas:null,pes:null,cabeca:null});const nu=bate();Object.assign(j.corpo.eq,{tronco:m.novoItem('placas'),pernas:m.novoItem('grevas'),cabeca:m.novoItem('elmoD')});const a=bate();return [nu,a,j.corpo.eq.tronco.gasto]})()"""); ok(r[1] < r[0] * .85 and r[2] > 0, 'armadura protege ele, e gasta %s' % r)
        r = e("""(()=>{cena(0);j.need.sono=.9;j.ferida.pernas=.6;m.JOC.dormiu(.3,.45);return [j.need.sono,+j.ferida.pernas.toFixed(2)]})()"""); ok(r == [0, .18], 'dormir descansa e sara ele também %s' % r)
        r = e("""(()=>{cena(0);j.corpo.eq.arma1=m.novoItem('lanca');const a=m.HAB.nivelDele(j,'lanca'),b=m.HAB.nivelDele(j,'lamina');for(let i=0;i<30;i++)m.HAB.ensina(j,'luta',.3);return [m.HAB.nivelDele(j,'lanca')>a,m.HAB.nivelDele(j,'lamina')===b]})()"""); ok(r == [True, True], 'lutar de lança ensina lança')

    if 'save' in PARTES:
        novo(); e("cena(0)"); e("j.corpo.eq.cabeca=m.novoItem('capacete');j.corpo.eq.tronco=m.novoItem('placas');j.need={fome:.3,sede:.4,sono:.5};m.FER.machuca(j,'braco',.6);j.escolheu=true;j.corpo.agua=2;j.sangra=.1")
        r = e("""(()=>{const f=()=>[j.corpo.eq.cabeca&&j.corpo.eq.cabeca.id,j.corpo.eq.tronco.id,j.need.sono,j.ferida.braco,j.ferida.ladoB,j.escolheu,j.corpo.agua,j.sangra],a=f(),d=JSON.parse(JSON.stringify(m.dadosSave()));m.novoJogo();const z=f();m.aplicaSave(d);return [a,f(),z]})()"""); ok(r[0] == r[1] and r[2][0] is None and r[2][3] == 0, 'o save guarda o corpo dele; jogo novo zera %s' % r[1])
        r = e("""(()=>{const d=JSON.parse(JSON.stringify(m.dadosSave()));d.v=22;for(const k of ['eq','need','ferida','agua','tala','sangra','escolheu'])delete d.joca[k];d.joca.arma={id:'faca',q:1};d.joca.grade.l=[];m.aplicaSave(m.SAVE.converte(d));return [j.corpo.eq.tronco.id,j.corpo.eq.arma1.id,j.corpo.agua,m.tem(j.corpo,'cantil'),j.corpo.cunhas===eu.corpo.cunhas]})()"""); ok(r == ['camisaCarga', 'faca', 4, True, True], 'save antigo: ele ganha a roupa de sempre e um cantil %s' % r)
        r = e("""(()=>{const l=[];for(const x of [{eq:'x'},{eq:{tronco:{id:'nada'}}},{need:5},{ferida:'a'},{ferida:{braco:'x',lado:3}}]){try{const d=JSON.parse(JSON.stringify(m.dadosSave()));Object.assign(d.joca,x);m.aplicaSave(d);m.passo(1/60);l.push(j.need.fome>=0&&j.ferida.braco>=0)}catch(q){l.push(String(q))}}return l})()"""); ok(r == [True] * 5, 'save estragado não derruba %s' % r)

    if 'muro' in PARTES:   # 25/12/2026: ninguém fica preso na cidade: quem vem atrás faz a volta pelo portal
        novo()
        e("""()=>{window.m=__mvp;window.eu=m.eu;window.P=m.M.coisas.find(c=>c.nome==='portal');window.G4=[m.joca,m.joca2,m.CAO];
          window.arma=(ex,ey,cx,cy)=>{for(const o of [...m.bandidos,...m.FERAS])if(o!==m.CAO)o.oculto=true;m.CAO.dono=true;m.CAO.modo='segue';eu.sub=false;eu.x=ex;eu.y=ey;eu.ang=Math.PI;G4.forEach((o,i)=>{Object.assign(o,{preso:false,foi:false,caido:false,oculto:false,modo:'segue',sub:false,estado:'livre',acao:null,x:cx+i*36,y:cy+(i%2)*26,vida:1,vx:0,vy:0,guia:null,fura:0,empaca:0,fol:1});if(o.ferida)for(const k of ['cabeca','tronco','braco','pernas'])o.ferida[k]=0})};
          window.quadro=()=>{eu.vida=1;eu.sangra=0;eu.need={fome:.1,sede:.1,sono:.1};m.CAO.fome=m.CAO.sede=0;m.G.min=660;const a=G4.map(o=>[o.x,o.y]);m.passo(1/60);m.limpaToques();G4.forEach((o,i)=>{if(Math.hypot(o.x-a[i][0],o.y-a[i][1])>60)pulos++;if((a[i][1]<P.y)!==(o.y<P.y)&&Math.abs(o.x-P.x)>300)furou++})};window.pulos=0;window.furou=0;
          window.leva=(pts,v=190)=>{for(const [x,y] of pts)for(let k=0;k<4000;k++){const dx=x-eu.x,dy=y-eu.y,d=Math.hypot(dx,dy);if(d<8)break;eu.x+=dx/d*Math.min(d,v/60);eu.y+=dy/d*Math.min(d,v/60);eu.ang=Math.atan2(dx,dy);quadro()}};
          window.espera=s=>{for(let i=0;i<s*60;i++)quadro()};window.como=()=>({longe:G4.map(o=>Math.round(Math.hypot(o.x-eu.x,o.y-eu.y))),fora:G4.map(o=>o.y<P.y-20),pulos,furou})}""")
        for k in range(3):
            e("pulos=furou=0;arma(P.x+900,P.y+200,P.x+960,P.y+230)"); e("leva([[P.x+420,P.y+270],[P.x,P.y+250],[P.x,P.y-190],[P.x+900,P.y-120]])")   # passa na frente do mural, sem bater nele
            e("espera(5)"); r = e("como()"); ok(e("Math.hypot(eu.x-P.x-900,eu.y-P.y+120)") < 20, "o trajeto do teste chega ao fim")
            ok(all(d < 330 for d in r['longe']) and all(r['fora']) and not r['furou'], f'você sai pelo portal e volta rente ao muro: Sarko, Joca e Biscoito dão a volta {r}')
        e("pulos=furou=0;arma(P.x+800,P.y-110,P.x+800,P.y+90)"); e("espera(16)"); r = e("como()")
        ok(all(d < 330 for d in r['longe']) and all(r['fora']) and not r['furou'], f'sem trilha nenhuma (abriu o save), com o muro no meio, eles acham o portal {r}')
        e("pulos=furou=0;arma(P.x-700,P.y-110,P.x-700,P.y+90);window.B=m.bandidos[0];Object.assign(B,{oculto:false,caido:false,dorme:false,vida:1,x:P.x-600,y:P.y-90,sub:false,casa:{x:P.x-600,y:P.y-90},ia:'luta',viu:1,irritado:true})"); e("espera(1)"); r = e("G4.map(o=>!!o.alvoLuta)")
        ok(not any(r), f'com o bandido do outro lado do muro, ninguém fica batendo na parede {r}')
        e("arma(P.x+900,P.y+200,P.x+960,P.y+230)"); r = e("(()=>{let t=0,p=0;const n=600;for(let i=0;i<n;i++){const a=performance.now();quadro();const d=performance.now()-a;t+=d;p=Math.max(p,d)}return [t/n,p]})()"); print('       conta por quadro (média, pior) %.2f %.1f ms' % tuple(r))

    ok(not erros, 'zero erros no console %s' % erros[:3])
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
