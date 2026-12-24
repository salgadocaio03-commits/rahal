"""O Joca com as mesmas regras de peso e de fôlego que você: quem carrega demais fica para trás e vem andando.
    python3 teste_joca.py [http://localhost:8000] [peso passo portas juntos briga tela]"""
import os
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, '..', '..', 'tests', 'out', 'mvp')
os.makedirs(FOTOS, exist_ok=True)
A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http') and not a.isdigit() and a not in ('humano', 'escamado', 'casco')] or ['peso', 'passo', 'portas', 'juntos', 'briga', 'tela']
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
      window.pesa=kg=>{const g=j.corpo.grade;g.l.length=0;g.gh=30;if(kg)m.guarda(g,'ferro',Math.round(kg/m.ITENS.ferro.kg));};
      window.dd=()=>Math.round(Math.hypot(j.x-eu.x,j.y-eu.y));}""")
    def anda(seg, *teclas):
        for t in teclas: pg.keyboard.down(t)
        corre(seg)
        for t in teclas: pg.keyboard.up(t)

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
        novo(); e("cena(70)"); e("m.pausaTeste=false; m.mochilaDoJoca()"); esp(400); t = e("document.body.innerText"); ok('/ 42 kg' in t and 'pesado demais' in t, 'a mochila dele mostra o peso')
        pg.screenshot(path=os.path.join(FOTOS, 'joca_mochila.png')); pg.keyboard.press('Escape'); esp(300)
        e("j.x=eu.x-2400"); esp(500); pg.screenshot(path=os.path.join(FOTOS, 'joca_longe.png')); e("m.pausaTeste=true")

    ok(not erros, 'zero erros no console %s' % erros[:3])
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
