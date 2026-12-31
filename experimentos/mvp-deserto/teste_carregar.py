"""Carregar alguém nas costas, entregar o procurado na cidade e no posto, o peso dele, e as caravanas que não se embolam mais.
    python3 teste_carregar.py [http://localhost:8000] [entrega peso gesto desenho caravanas conversa flechas corpos]"""
import os
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, '..', '..', 'tests', 'out', 'mvp')
os.makedirs(FOTOS, exist_ok=True)
A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http') and not a.isdigit() and a not in ('humano', 'escamado', 'casco')] or ['entrega', 'peso', 'gesto', 'desenho', 'caravanas', 'conversa', 'flechas', 'corpos']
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

    # anda o mundo sem depender da tela; quem está em volta não entra na briga
    corre = lambda s: e("n=>{for(let i=0;i<n;i++){__mvp.eu.vida=1;__mvp.eu.sangra=0;__mvp.eu.need={fome:.1,sede:.1,sono:.1};__mvp.passo(1/60);__mvp.limpaToques();}}", int(s * 60))

    def cai(x, y, ao_lado=60):   # o procurado desmaiado ali, e você do lado
        e("""([x,y,l])=>{const m=__mvp,b=m.bandidos[4]; window.__b=b; for(const o of m.bandidos) if(o!==b&&!o.grupo){o.oculto=true;o.caido=true}
          Object.assign(b,{oculto:false,caido:true,vida:0,ia:'caido',estado:'livre',acao:null,vx:0,vy:0,x,y,sub:false,acorda:m.G.t+480,carregado:false,revistado:true});
          Object.assign(m.eu,{x:x-l,y:y+4,vx:0,vy:0,sub:false,estado:'livre',acao:null,carrega:null}); m.cam.x=x-640; m.cam.y=y-400;}""", [x, y, ao_lado])
        corre(0.1)

    def usa():   # um toque no botão de usar, no meio de um passo
        pg.keyboard.down('KeyE'); corre(0.05); pg.keyboard.up('KeyE'); corre(0.05)

    def pegar():   # um toque abre o que fazer com quem está caído, e a primeira opção é pôr nas costas
        usa(); e("(()=>{const m=__mvp,o=m.G.menu&&m.G.menu.opcoes.find(o=>o.txt.includes('costas'));if(o){m.fechaMenu();o.f()}})()")

    PF = e("(()=>{const g=__mvp.cidadaos.filter(c=>c.id==='guardaPF');return g.map(q=>[q.x,q.y])})()")
    FE = e("__mvp.guardas.map(q=>[q.x,q.y])")

    if 'entrega' in PARTES:
        for nome, L in (('portal do Ponto Final', PF), ('Posto da Ferrugem', FE)):
            novo(); cai(L[0][0] - 900, L[0][1] - 500)
            ok('Dente-de-Ferro' in dica() and not dica().startswith('Entregar'), nome + ': longe dos guardas, dá para mexer com ele'); pegar(); corre(1.2)
            ok(e("__mvp.eu.carrega === __b && __b.carregado"), nome + ': ele vai nas costas')
            ok(dica() == 'Largar o corpo', nome + ': longe, o botão larga')
            e("([x,y])=>{Object.assign(__mvp.eu,{x:x-420,y:y-60})}", L[0]); corre(0.2)
            ok(e("(__mvp.G.baloes||[]).some(q=>JSON.stringify(q.txt).includes('Traz pra c'))"), nome + ': o guarda vê de longe e chama')
            e("([x,y])=>{Object.assign(__mvp.eu,{x:x+60,y:y+90})}", L[0]); corre(0.1)
            ok(dica().startswith('Entregar'), nome + ': perto do guarda aparece "Entregar"')
            n = e("__mvp.eu.corpo.cunhas"); usa(); corre(1.2)
            ok(e("__mvp.eu.corpo.cunhas") == n + 65 and e("__mvp.G.presos") == 1 and e("__b.oculto") and not e("!!__mvp.eu.carrega"), nome + ': entregue e pago como no cartaz')
            ok(e("__mvp.G.fala && __mvp.G.fala.quem") == ('Guarda do Ponto Final' if L is PF else 'Guarda da Ferrugem'), nome + ': quem fala é o guarda dali')
        novo(); cai(PF[0][0] + 110, PF[0][1] + 60)
        ok(dica().startswith('Entregar'), 'caído no chão ao lado do guarda (como na foto do Caio), dá para entregar direto')
        usa(); ok(e("__mvp.G.presos") == 1, 'e ele vai preso')
        novo(); cai(PF[0][0] - 700, PF[0][1] - 420); e("(()=>{const m=__mvp;m.guarda(m.eu.corpo.grade,'algemas',1);m.eu.x=__b.x-20;m.eu.y=__b.y})()"); corre(0.1)
        e("(()=>{const m=__mvp;m.CAT.prende(__b,'algemas',true)})()"); corre(0.3)
        ok(e("!!__mvp.CAT.naMao()"), 'as algemas ainda servem')
        e("([x,y])=>{const m=__mvp;Object.assign(m.eu,{x:x+60,y:y+90})}", PF[0]); corre(0.4)
        e("__mvp.usa(__mvp.interativos().find(i=>i.usa==='cativo'))"); corre(0.1)
        ok(e("__mvp.G.presos") == 1, 'de algemas, o guarda do portal também recebe')
        novo(); cai(5000, 6200); e("__mvp.amanhecer(3)")
        ok(e("__b.caido && Math.abs(__b.x-5000)<2"), 'o amanhecer não leva embora quem está desacordado')
        pegar(); corre(1.2); e("__mvp.amanhecer(4)"); ok(e("__b.carregado && __mvp.eu.carrega===__b"), 'nem quem está nas costas')
        e("__b.acorda = __mvp.G.t + 0.5"); corre(1)
        ok(e("!__b.caido && !__mvp.eu.carrega && __b.ia==='luta'"), 'se demorar demais, ele acorda e se solta')
        novo(); cai(5000, 6200); e("window.__usaPad=true; __pad.buttons[3]={pressed:true,value:1}; __pad.timestamp++"); esp(80); corre(0.1)
        e("__pad.buttons[3]={pressed:false,value:0}; __pad.timestamp++"); esp(50); corre(0.1); e("__pad.buttons[0]={pressed:true,value:1}; __pad.timestamp++"); esp(80); corre(0.1); e("__pad.buttons[0]={pressed:false,value:0}; __pad.timestamp++"); esp(50); corre(1.2)
        ok(e("__mvp.eu.carrega===__b"), 'no controle, o Y abre e o A põe nas costas'); e("window.__usaPad=false")

    if 'peso' in PARTES:
        novo(); cai(5000, 6200)
        VEL = "(()=>{const m=__mvp;m.eu.x=5000;m.eu.y=6200;for(let i=0;i<50;i++){m.eu.vida=1;m.passo(1/60);m.limpaToques()};return Math.hypot(m.eu.vx,m.eu.vy)})()"

        def vel():
            pg.keyboard.down('KeyD'); v = e(VEL); pg.keyboard.up('KeyD'); corre(0.3); return v
        solto = vel(); e("__mvp.eu.x=__b.x-60;__mvp.eu.y=__b.y"); corre(0.1); pegar(); corre(1.2); leve = vel()
        kg = e("[__mvp.CAR.total(), __mvp.CAR.extra()]")
        ok(kg[1] > 90 and kg[0] > kg[1], 'o peso dele entra na sua carga (%.0f kg, dos quais %.0f são ele)' % tuple(kg))
        e("(()=>{const m=__mvp;m.eu.corpo.eq.mochila=m.novoItem('mochCouro');m.eu.corpo.grade.gw=10;m.eu.corpo.grade.gh=10;for(let i=0;i<14;i++)m.guarda(m.eu.corpo.grade,'ferro',5)})()"); cheio = vel()
        ok(solto > leve > cheio > 15, 'e muda o passo: solto %.0f, com ele %.0f, com ele e a mochila cheia %.0f' % (solto, leve, cheio))
        f0 = e("(__mvp.G.treino.forca||0)"); pg.keyboard.down('KeyD'); corre(4); pg.keyboard.up('KeyD')
        ok(e("(__mvp.G.treino.forca||0)") > f0, 'carregar peso treina a Força')
        e("__mvp.abrePainel('personagem')"); esp(200)
        t = e("[...document.querySelectorAll('*')].filter(x=>x.children.length===0&&/nas costas/.test(x.textContent)).map(x=>x.textContent).join('|')")
        ok('Dente-de-Ferro' in t, 'o menu mostra quem está nas costas e quanto pesa: ' + t[:90]); pg.screenshot(path=os.path.join(FOTOS, 'carregar_menu.png'))
        for _ in range(5):
            if not e("!!(__mvp.PN.aberto||__mvp.G.menu)"): break
            pg.keyboard.press('Escape'); corre(0.05); esp(150)
        ok(not e("!!(__mvp.PN.aberto||__mvp.G.menu)"), 'o menu fecha')

    if 'gesto' in PARTES:
        novo(); cai(5000, 6200); pegar(); qs = []
        for _ in range(12): qs.append(e("[__mvp.quadroDe(__mvp.eu), !!__b.carregado]")); corre(0.1)
        nomes = [q for i, (q, _) in enumerate(qs) if i == 0 or qs[i - 1][0] != q]
        ok(nomes[0] == 'agachado' and nomes[-1] in ('carrega0', 'parado', 'agachado'), 'abaixa, põe nos ombros e levanta: ' + ' > '.join(nomes))
        ok(not qs[0][1] and qs[-1][1], 'ele só sai do chão no meio do gesto')
        usa(); corre(1.2); ok(e("!__mvp.eu.carrega && !__b.carregado && __mvp.eu.estado==='livre'"), 'pôr no chão devolve o corpo e as mãos')
        ok(e("Math.hypot(__b.x-__mvp.eu.x,__b.y-__mvp.eu.y)") < 80, 'ele fica no chão, na sua frente')
        corre(0.2); pegar(); e("Object.assign(__mvp.eu,{estado:'dano',acao:{t:0,dur:.3}})"); corre(0.6)
        ok(e("!__mvp.eu.carrega && !__b.carregado && __mvp.eu.estado==='livre'"), 'um golpe no meio do gesto não trava nada')
        e("Object.assign(__mvp.eu,{x:__b.x-50,y:__b.y})"); corre(0.1); pegar(); corre(1.2); d = e("JSON.stringify(__mvp.dadosSave())"); e("d=>__mvp.aplicaSave(JSON.parse(d))", d); corre(0.3)
        ok(e("!__mvp.eu.carrega && __mvp.eu.estado==='livre'"), 'carregar um save com ele nas costas não trava')

    if 'desenho' in PARTES:
        import io
        from PIL import Image
        for raca in RACAS:
            novo(raca); cai(5000, 6200)
            e("(()=>{const q=__mvp.eu.corpo.eq;q.mochila=__mvp.novoItem('mochCouro');q.arma1=__mvp.novoItem('espada')})()")
            if raca != 'casco': e("__mvp.eu.corpo.eq.cabeca=__mvp.novoItem('chapeu')")
            pegar(); corre(1.2)
            for _ in range(60):
                e("__mvp.desenha()"); esp(100)
                if e("__mvp.CAR.pronto()"): break
            ok(e("__mvp.CAR.pronto()"), raca + ': o desenho novo chegou')
            folha = Image.new('RGB', (1600, 1760)); vistos = set()
            for d in range(8):
                for j, anda in enumerate((False, True)):
                    e("([d,a])=>{const m=__mvp;m.eu.dir=d;m.eu.ang=d*Math.PI/4;m.eu.anda=a;m.eu.ph=d+2;m.eu.x=5000;m.eu.y=6200;__b.x=5000;__b.y=6201;const k=m.TELA.esc;m.cam.x=5000-640/k;m.cam.y=6200-440/k;m.desenha()}", [d, anda]); esp(60); e("__mvp.desenha()")
                    vistos.add(e("__mvp.quadroDe(__mvp.eu)")); im = Image.open(io.BytesIO(pg.screenshot()))
                    folha.paste(im.crop((440, 60, 840, 500)), (d % 4 * 400, (d // 4 * 2 + j) * 440))
            folha.save(os.path.join(FOTOS, 'carregar_%s.png' % raca)); ok(any(v.startswith('carrega') and v != 'carrega0' for v in vistos), raca + ': parado e andando têm desenho próprio')

    if 'caravanas' in PARTES:
        MENOR = """()=>{const g=__mvp.EST.CARA.map(c=>[c.mestre,...c.carr,c.bicho,...c.esc].filter(p=>!p.oculto));let m=1e9;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(const a of g[i])for(const b of g[j])m=Math.min(m,Math.hypot(a.x-b.x,a.y-b.y));return m}"""
        novo()
        e("""()=>{const m=__mvp;Object.assign(m.eu,{x:16150,y:7500});m.EST.ROTAS.forEach((r,k)=>{const P=r.paradas.find(q=>q.lugar==='pontofinal');Object.assign(m.G.estradas.car[k],{s:P.s,est:'parada',ate:2*1440+11*60+15,dir:k?-1:1,acampa:null,calmo:1e9,g:2,f:3,com:null})})}""")
        corre(1); d = e(MENOR); ok(d > 120, 'as três paradas no Ponto Final ficam cada uma no seu canto (%.0f)' % d)
        ok(e("__mvp.EST.CARA.every(c=>[c.mestre,...c.carr,c.bicho].every(p=>Math.abs(p.x-16300)>190||Math.abs(p.y-7600)>260))"), 'e ninguém tapa o portal')
        e("__mvp.desenha()"); esp(1500); e("__mvp.desenha()"); pg.screenshot(path=os.path.join(FOTOS, 'caravanas_portal.png'))
        for k, r in enumerate(e("__mvp.EST.ROTAS.map(r=>r.paradas.map(p=>[p.lugar,p.s]))")):
            for lugar, s in r:
                e("([k,s])=>{const m=__mvp,E=m.EST;m.G.min=660;m.G.estradas.car.forEach((c,i)=>{if(i!==k)Object.assign(c,{est:'perdida',volta:1e12})});Object.assign(m.G.estradas.car[k],{s,est:'parada',ate:1e12,acampa:null,com:null});E.CARA.forEach(c=>{c.visivel=false;[c.mestre,...c.carr,c.bicho,...c.esc].forEach(p=>p.oculto=true)});const p=E.pontoDaRota(E.ROTAS[k],s);m.eu.x=p.x;m.eu.y=p.y}", [k, s]); corre(9)
                g = e("k=>[__mvp.EST.CARA[k].mestre,...__mvp.EST.CARA[k].carr,__mvp.EST.CARA[k].bicho].filter(p=>p.anda||p.oculto).length", k)
                ok(g == 0, 'rota %d, %s: todos chegam ao canto e descansam' % (k, lugar))
        novo()
        e("""()=>{const m=__mvp,q=m.G.estradas.car,R=m.EST.ROTAS[2],f=R.L[R.L.length-1];Object.assign(q[0],{est:'perdida',volta:1e12});Object.assign(q[1],{s:3000,dir:1,est:'anda',acampa:null,calmo:1e9});Object.assign(q[2],{s:f-4000,dir:1,est:'anda',acampa:null,calmo:1e9});const p=m.EST.pontoDaRota(R,f-3500);m.eu.x=p.x;m.eu.y=p.y+500}""")
        m = 1e9
        for _ in range(40): corre(0.5); m = min(m, e(MENOR))
        s = e("__mvp.G.estradas.car.slice(1).map(c=>c.s)"); ok(m > 30, 'duas que se cruzam na estrada passam cada uma do seu lado (%.0f)' % m); ok(s[0] > 3900, 'e as duas seguem viagem')
        novo()
        e("""()=>{const m=__mvp,q=m.G.estradas.car,R=m.EST.ROTAS,f=R[2].L[R[2].L.length-1];Object.assign(q[0],{est:'perdida',volta:1e12});Object.assign(q[1],{s:3000,dir:-1,est:'anda',acampa:null,calmo:1e9});Object.assign(q[2],{s:f-3000,dir:1,est:'anda',acampa:null,calmo:1e9});const p=m.EST.pontoDaRota(R[1],3000);m.eu.x=p.x;m.eu.y=p.y+400}""")
        corre(14); g = e("(()=>{const q=__mvp.EST.CARA;return Math.hypot(q[1].mestre.x-q[2].mestre.x,q[1].mestre.y-q[2].mestre.y)})()"); ok(g > 420, 'no mesmo rumo, a de trás espera a da frente (%.0f)' % g)
        e("__mvp.G.min=20.5*60"); corre(1); f = e("__mvp.G.estradas.car.slice(1).map(c=>c.acampa)")
        ok(all(f) and ((f[0]['x'] - f[1]['x']) ** 2 + (f[0]['y'] - f[1]['y']) ** 2) ** .5 > 400, 'de noite, cada uma com a sua fogueira')
        novo(); t = e("""()=>{const m=__mvp;m.eu.x=66500;m.eu.y=91500;const q=m.G.estradas.car,v=[0,0,0],u=[-1,-1,-1];q.forEach(c=>c.calmo=1e12);
          for(let i=0;i<24*24;i++){m.G.min+=60;if(m.G.min>=1440){m.G.min-=1440;m.G.dia++}m.EST.pula(60);q.forEach((c,k)=>{if(c.est==='parada'&&u[k]!==Math.round(c.s)){u[k]=Math.round(c.s);v[k]++}})}return v}""")
        ok(min(t) > 50, 'em 24 dias longe de você, nenhuma fica presa esperando a outra (paradas feitas: %s)' % t)

    if 'conversa' in PARTES:   # quem fala com você espera a conversa inteira
        novo(); e("__mvp.eu.x=30000;__mvp.eu.y=30000"); PER = "(()=>{const p=__mvp.gente.find(g=>g.viajante===%r);return p})()"
        for tipo in ('peregrino', 'mascate'):
            P = "__mvp.gente.find(g=>g.viajante==='%s')" % tipo
            e("t=>__mvp.comecaViagem(t)", tipo); corre(2)
            anda0 = e("[%s.x,%s.y]" % (P, P)); corre(2); ok(e("([x,y])=>Math.hypot(%s.x-x,%s.y-y)" % (P, P), anda0) > 60, tipo + ': longe de você, segue viagem')
            e("(()=>{const p=%s;__mvp.eu.x=p.x+60;__mvp.eu.y=p.y+30})()" % P); corre(0.5); a = e("[%s.x,%s.y]" % (P, P)); corre(4)
            ok(e("([x,y])=>Math.hypot(%s.x-x,%s.y-y)" % (P, P), a) < 12, tipo + ': você chega perto e ele para')
            e("__mvp.usa(%s)" % P)
            for _ in range(12):
                if not e("!!__mvp.G.fala"): break
                pg.keyboard.press('KeyE'); corre(0.1); corre(1)
            ok(e("!!__mvp.G.menu"), tipo + ': aparecem as opções'); corre(40)
            ok(e("([x,y])=>Math.hypot(%s.x-x,%s.y-y)" % (P, P), a) < 25, tipo + ': 40 segundos nas opções e ele continua ali')
            if tipo == 'mascate':
                e("document.querySelectorAll('#menuOpcoes button')[0].click()"); esp(200); ok(e("!!__mvp.PN.aberto"), 'mascate: a loja abre'); corre(40)
                ok(e("([x,y])=>Math.hypot(%s.x-x,%s.y-y)" % (P, P), a) < 25, 'mascate: 40 segundos negociando e ele continua ali')
            for _ in range(8):
                if not e("!!(__mvp.PN.aberto||__mvp.G.menu||__mvp.G.fala)"): break
                pg.keyboard.press('Escape'); corre(0.05); esp(120)
            corre(25); ok(e("([x,y])=>Math.hypot(%s.x-x,%s.y-y)" % (P, P), a) > 200, tipo + ': conversa acabou, ele segue viagem'); e("__mvp.fimDaViagem()")

    if 'flechas' in PARTES:
        novo(); e("(()=>{const m=__mvp;m.eu.x=30000;m.eu.y=30000;m.G.noChao.length=0})()"); tiros = 40
        e("n=>{const m=__mvp;for(let i=0;i<n;i++){const a=i/n*6.283;m.G.flechas.push({x:30000,y:30000,vx:Math.sin(a)*780,vy:Math.cos(a)*487,dono:m.eu,mun:'flecha',dano:.1,vida:1.3})}}", tiros); corre(2)
        n = e("__mvp.G.noChao.filter(c=>c.id==='flecha').reduce((a,c)=>a+c.q,0)"); ok(n == tiros, 'toda flecha que erra fica no chão (%d de %d)' % (n, tiros))
        e("(()=>{const m=__mvp;m.G.noChao.length=0;m.G.flechas.push({x:30000,y:30000,vx:780,vy:0,dono:m.eu,mun:'flecha',dano:.1,vida:1.3})})()"); corre(2); f = e("(({x,y})=>[x,y])(__mvp.G.noChao[0])")
        ok(f[0] - 30000 > 700, 'ela cai fora da tela (%.0f passos de mundo)' % (f[0] - 30000)); e("__mvp.desenha()"); pg.screenshot(path=os.path.join(FOTOS, 'flecha_mapa.png'))
        e("([x,y])=>{const m=__mvp;m.eu.x=x-30;m.eu.y=y;m.guarda(m.eu.corpo.grade,'arco',1)}", f); corre(0.1); q = e("__mvp.conta(__mvp.eu.corpo.grade,'flecha')"); usa(); ok(e("__mvp.conta(__mvp.eu.corpo.grade,'flecha')") == q + 1 and e("__mvp.G.noChao.length") == 0, 'indo até lá, dá para pegar de volta')
        r = e('''()=>{const m=__mvp;m.G.noChao.length=0;let n=0;const L=[[16300,7600],[12400,6270],[23200,7900]];for(const [x,y] of L)for(let i=0;i<24;i++){const a=i/24*6.283;m.G.flechas.push({x:x+Math.sin(a)*400,y:y+500+Math.cos(a)*250,vx:Math.sin(a)*700,vy:Math.cos(a)*437,dono:m.eu,mun:'flecha',dano:0,vida:.9,acertou:0});n++}for(let i=0;i<90;i++)m.passo(1/60);
          let presas=0;for(const c of m.G.noChao){const p={x:c.x,y:c.y,raio:10,vx:0,vy:0};m.empurra(p);if(Math.hypot(p.x-c.x,p.y-c.y)>40)presas++}return [n,presas]}''')
        ok(r[1] == 0, 'na cidade, no acampamento e na vila nenhuma fica dentro de parede (%d tiros)' % r[0])

    if 'corpos' in PARTES:
        CORPOS = "__mvp.G.carcacas.filter(c=>!c.fera).length + __mvp.bandidos.filter(b=>b.caido&&!b.oculto&&!b.procurado).length"
        novo(); e('''()=>{const m=__mvp;m.G.min=30;for(let i=0;i<4;i++){const b=m.bandidos[i];m.eu.x=b.x+200;m.eu.y=b.y;Object.assign(b,{oculto:false,caido:false,vida:.01});m.derruba(b,{por:m.eu});m.CAT.mata(b)}}'''); corre(0.5)
        n = e(CORPOS); ok(n >= 4, 'quatro do acampamento caíram (%d corpos)' % n)
        for vez in ('uma vez', 'duas vezes'):
            e("__mvp.aplicaSave(JSON.parse(JSON.stringify(__mvp.dadosSave())))"); corre(0.3); ok(e(CORPOS) == n, 'salvando e carregando %s, os corpos continuam lá (%d)' % (vez, e(CORPOS)))
        e("__mvp.G.min=0;__mvp.G.dia++;__mvp.amanhecer(__mvp.G.dia)"); corre(0.3); ok(e(CORPOS) >= n, 'no dia seguinte também (%d)' % e(CORPOS))
        e("__mvp.eu.x=50000;__mvp.eu.y=50000;__mvp.G.dia++;__mvp.amanhecer(__mvp.G.dia)"); corre(0.3); ok(e("__mvp.G.carcacas.filter(c=>!c.fera).length") >= n, 'e com você longe, dois dias depois')
        caio = os.environ.get('SAVE_DO_CAIO')   # um save de verdade, de antes do conserto (fica fora do repositório)
        if caio:
            import json
            e("d=>{__mvp.aplicaSave(d);__mvp.G.modo='jogo'}", json.load(open(caio))); corre(1); c = e("__mvp.G.carcacas.filter(c=>!c.fera).map(c=>[c.x,c.y,c.arte||''])")
            print('       corpos no save dele:', c); ok(len(c) >= 5, 'o save dele abre e os corpos que tinham sumido voltam')
            e("(()=>{const m=__mvp;m.cam.x=m.eu.x-480;m.cam.y=m.eu.y-270;m.desenha()})()"); esp(1500); e("__mvp.desenha()"); pg.screenshot(path=os.path.join(FOTOS, 'save_do_caio.png'))
            e("__mvp.aplicaSave(JSON.parse(JSON.stringify(__mvp.dadosSave())))"); corre(0.3); ok(e("__mvp.G.carcacas.filter(c=>!c.fera).length") == len(c), 'e não se repetem ao salvar de novo')

    ok(not erros, 'zero erros no console' + (': ' + erros[0][:200] if erros else ''))
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
