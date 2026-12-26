"""A luta mais dura e o Sarko: o vigia que assobia, o Brasa que não sai de casa, a lendária de quem derruba, a manha de cada
lugar, a patrulha atrás de Escamado e o save antigo que troca o Joca pelo Sarko.
    python3 teste_dureza.py [http://localhost:8000] [manha vigia brasa lenda patrulha sarko save fuga larga]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http')] or ['manha', 'vigia', 'brasa', 'lenda', 'patrulha', 'sarko', 'save', 'fuga', 'larga']
falhas = 0


def ok(c, m):
    global falhas
    print(('OK     ' if c else 'FALHA  ') + m, flush=True)
    falhas += (not c)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and erros.append(m.text))
    pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.goto(BASE + '/experimentos/mvp-deserto/')
    pg.wait_for_function('window.__mvp', timeout=90000)
    e = pg.evaluate
    e("""()=>{const m=__mvp; m.pausaTeste=true; window.d0=JSON.stringify(m.dadosSave());
      Object.assign(window,{m,G:m.G,eu:m.eu,j:m.joca,A:m.LUGAR.acampamento,brasa:m.bandidos[3],vigia:m.bandidos.find(b=>b.vigia)});
      window.novo=(h=11,d=JSON.parse(d0))=>{m.aplicaSave(d);G.modo='jogo';G.min=h*60;G.dia=3;G.torm=0;G.menu=null;G.evento=null;m.fechaFala();for(const i of ['inicio','abertura']){const x=document.getElementById(i);if(x)x.classList.remove('on')}
        for(const f of m.FERAS) if(f!==m.CAO) f.oculto=true; eu.corpo.eq.arma1=m.novoItem('lanca');};
      window.roda=(s,cada)=>{for(let i=0;i<s*60;i++){eu.vida=1;eu.sangra=0;eu.need={fome:.1,sede:.1,sono:.1};if(cada&&cada(i/60)===false)break;m.passo(1/60);if(G.fala)m.fechaFala();}};
      window.poe=(x,y)=>Object.assign(eu,{x,y,vx:0,vy:0,sub:false,estado:'livre',acao:null,caido:false,agachado:false,fol:1});
      window.casas=m.bandidos.map(b=>({...b.casa}));
      window.bando=()=>m.bandidos.filter(b=>b.n<4||b.acamp);}""")

    if 'manha' in PARTES:
        e("novo()"); r = e("(()=>{const o={};for(const b of m.bandidos)(o[b.grupo||'solto']=o[b.grupo||'solto']||new Set()).add(b.manha);return Object.fromEntries(Object.entries(o).map(([k,v])=>[k,[...v]]))})()")
        ok(r['estrada'] == [0] and r['quartel'] == [3] and r['arca'] == [3] and r['covil'] and min(r['covil']) == 2, 'cada lugar tem a sua força %s' % r)
        r = e("(()=>{const v=()=>JSON.stringify(m.bandidos.map(b=>[b.manha,b.vidaMax,b.equilMax]));const a=v();for(const k in G.treino)G.treino[k]=25;G.dia=60;m.amanhecer();roda(1);return a===v()})()"); ok(r, 'ninguém fica mais forte porque você evoluiu')
        r = e("""()=>{const conta=(manha,tipo)=>{let d=0,n=0;for(let k=0;k<260;k++){novoTiro(manha);m.comecaGolpe(eu,tipo,0);m.passo(1/60);m.passo(1/60);n++;if(O.blTempo>0||O.estado==='rola')d++;}return d/n};
          novo();const O=m.bandidos[0];for(const b of m.bandidos)if(b!==O)b.oculto=true;window.O=O;window.novoTiro=q=>{G.evento=null;poe(33000,30500);G.lento=G.parada=0;Object.assign(O,{manha:q,x:eu.x+90,y:eu.y,vida:1,caido:false,oculto:false,ia:'luta',viu:1.4,raiva:G.t+99,estado:'livre',acao:null,cd:3,fol:1,leu:0,reagiu:0,blTempo:0,st:{},aberto:0});O.casa={x:O.x,y:O.y};eu.trava=O;eu.vida=1;};return [conta(0,'leve'),conta(3,'leve')]}""")
        ok(0.2 < r[0] < 0.5 and r[1] > r[0] + 0.2 and r[1] < 0.95, 'quem tem manha se defende mais: verde %.2f, treinado %.2f' % tuple(r))
        r = e("""()=>{const t=est=>{let s=0;for(let k=0;k<14;k++){novoTiro(1);O.cd=2;let i=0;for(;i<300;i++){eu.vida=1;eu.estado=est;eu.acao=est==='livre'?null:{t:0,dur:9};O.vida=1;m.passo(1/60);if(O.estado==='golpe')break;}s+=i/60;}return s/14};return [t('livre'),t('enfaixa')]}""")
        ok(r[1] < r[0] * 0.8, 'se você para para enfaixar, ele vem mais cedo (%.1f s contra %.1f s)' % (r[1], r[0]))

    if 'vigia' in PARTES:
        e("m.bandidos.forEach((b,i)=>{b.casa=casas[i]?{...casas[i]}:b.casa})")   # a parte 'manha' leva um deles para o campo de treino
        e("novo(2.5);poe(A.x-3000,A.y);bando().forEach(b=>{b.dorme=false;b.acordado=false})"); e("roda(40)")
        r = e("[vigia.dorme||false, vigia.oculto, bando().filter(b=>b.dorme).length, bando().length]"); ok(not r[0] and not r[1] and r[2] >= 4 and r[3] == 6, 'de madrugada o bando dorme e o vigia não (%d de %d dormindo)' % (r[2], r[3]))
        r = e("(()=>{const x=vigia.x,y=vigia.y;roda(45);return Math.round(Math.hypot(vigia.x-x,vigia.y-y))})()"); ok(r > 100, 'ele dá a volta no acampamento (andou %d)' % r)
        e("vigia.ang=-Math.PI/2;poe(vigia.x-260,vigia.y);roda(1.5,()=>{vigia.ang=-Math.PI/2})"); r = e("bando().map(b=>[b.ia,!!b.dorme])"); ok(all(x[0] == 'luta' and not x[1] for x in r), 'ele vê você, assobia e o acampamento inteiro acorda %s' % r)
        r = e("(()=>{return [Math.max(...bando().filter(b=>b!==brasa&&b!==vigia).map(b=>b.pronto-G.t)),brasa.pronto-G.t]})()"); ok(r[1] > r[0] > 0, 'cada um leva um tempo para pegar a arma, e o Brasa vem por último (%.1f s, %.1f s)' % tuple(r))
        e("novo(2.5);poe(A.x-3000,A.y);roda(40)"); r = e("""(()=>{poe(vigia.x+40,vigia.y+6);vigia.ang=-Math.PI/2;eu.agachado=true;eu.furtivo=2;vigia.vida=.05;m.recebe(vigia,eu,.3,true,{classe:'lamina',alc:90,emp:1},-1,0);roda(.5);return [vigia.caido,bando().filter(b=>b!==vigia&&b.ia==='luta').length]})()""")
        ok(r[0] and r[1] == 0, 'derrubado por trás, em silêncio, ele não acorda ninguém %s' % r)

    if 'brasa' in PARTES:
        e("novo();for(const b of m.bandidos)if(b!==brasa)b.oculto=true")
        e("poe(A.x-300,A.y+60);Object.assign(brasa,{ia:'luta',viu:1.4,x:A.x,y:A.y});roda(2)"); ok(e("brasa.ia") == 'luta', 'em casa ele briga')
        r = e("""(()=>{const v=[];roda(40,()=>{eu.x-=165/60;eu.estado='livre';eu.acao=null;v.push(Math.hypot(brasa.x-A.x,brasa.y-A.y));});return [Math.max(...v),brasa.ia,Math.hypot(brasa.x-A.x,brasa.y-A.y)]})()"""); ok(r[0] < 2100 and r[1] != 'luta', 'você foge e ele não vem atrás até a cidade (foi até %d de casa, está em "%s")' % (r[0], r[1]))
        r = e("""(()=>{const g=m.guardas[0];poe(g.x-200,g.y+60);Object.assign(brasa,{ia:'luta',viu:1.4,x:g.x-700,y:g.y+60,caido:false,estado:'livre',acao:null,cansou:0});const x=Math.hypot(brasa.x-A.x,brasa.y-A.y);roda(6);return [brasa.ia,brasa.caido,x-Math.hypot(brasa.x-A.x,brasa.y-A.y)]})()"""); ok(r[0] == 'volta' and not r[1] and r[2] > 200, 'na porta dos guardas ele dá meia-volta %s' % r)
        r = e("(()=>{brasa.vida=.4;brasa.furia=true;poe(A.x-6000,A.y);roda(16);return [brasa.vida,brasa.furia]})()"); ok(r[0] >= 1 and not r[1], 'e se refaz no caminho: não dá para cansá-lo aos poucos %s' % r)
        r = e("brasa.vidaMax"); ok(r > 2.4, 'e aguenta mais do que antes (%.1f)' % r)

        r = e("""(()=>{novo();for(const b of m.bandidos)if(b!==brasa)b.oculto=true;poe(A.x-1800,A.y);Object.assign(brasa,{ia:'luta',viu:1.4,cansou:0,x:A.x-1700,y:A.y,ang:-Math.PI/2});let p=0;roda(20,()=>{eu.x=brasa.x-70;eu.y=brasa.y;eu.estado='livre';eu.acao=null;p=Math.max(p,Math.hypot(brasa.x-A.x,brasa.y-A.y))});return [Math.round(p),brasa.ia]})()"""); ok(r[0] < 2100, 'nem com você colado nele: longe de casa, ele desiste de verdade %s' % r)

    if 'lenda' in PARTES:
        e("novo();G.q.chefe=1;G.rep.ferrugem=0;poe(brasa.x-60,brasa.y)")
        e("(()=>{const g=m.guardas[0];brasa.x=g.x-100;brasa.y=g.y;eu.x=g.x-200;eu.y=g.y+20;brasa.mereceu=null;for(let i=0;i<60&&!brasa.caido;i++){Object.assign(brasa,{estado:'livre',ifr:0,bloqueando:false});m.recebe(brasa,i%5?g:eu,.4,false,{classe:'lamina',alc:90},1,0)}})()")
        r = e("[brasa.caido,G.lendas.brasaViva,!!brasa.corpo.eq.arma1]"); ok(r == [True, 2, False], 'os guardas derrubaram: a maça fica com eles %s' % r)
        pg.wait_for_timeout(1800)
        e("m.usa({usa:'revistar',ref:brasa,x:brasa.x,y:brasa.y})"); ok(not e("eu.corpo.grade.l.some(x=>x.it.lend==='brasaViva')||G.noChao.some(c=>c.it&&c.it.lend==='brasaViva')"), 'no corpo não tem lendária')
        e("m.usa({usa:'armeiro',x:eu.x,y:eu.y})"); r = e("G.fala?G.fala.linhas.join(' '):''"); ok('guardas' in r and 'prêmio' in r, 'o Mestre Ruço conta, e não paga (%s)' % r[:90])
        e("(()=>{m.fechaFala();eu.corpo.cunhas=500;m.usa({usa:'armeiro',x:eu.x,y:eu.y});const f=G.fala.depois;m.fechaFala();f()})()"); r = e("G.menu?G.menu.opcoes.map(o=>o.txt):[]"); ok(any('maça que era do Brasa' in x for x in r), 'mas vende a maça, cara')
        e("G.menu.opcoes.find(o=>/maça que era/.test(o.txt)).f()"); r = e("[eu.corpo.grade.l.some(x=>x.it.lend==='brasaViva')||G.noChao.some(c=>c.it&&c.it.lend==='brasaViva'),G.lendas.brasaViva,eu.corpo.cunhas]"); ok(r[0] and r[1] == 1 and r[2] <= 80, 'comprada %s' % r)
        e("novo();poe(brasa.x-60,brasa.y);brasa.mereceu=null;for(let i=0;i<60&&!brasa.caido;i++){Object.assign(brasa,{estado:'livre',ifr:0,bloqueando:false});m.recebe(brasa,i%6?eu:m.guardas[0],.4,false,{classe:'lamina',alc:90},1,0)}")
        e("m.usa({usa:'revistar',ref:brasa,x:brasa.x,y:brasa.y})"); ok(e("eu.corpo.grade.l.some(x=>x.it.lend==='brasaViva')||G.noChao.some(c=>c.it&&c.it.lend==='brasaViva')||[eu.corpo.eq.arma1,eu.corpo.eq.arma2].some(a=>a&&a.lend==='brasaViva')"), 'derrubado por você (com uma ajuda), a lendária é sua')

    if 'patrulha' in PARTES:
        CENA = """(com)=>{novo();for(const b of m.bandidos)if(b.grupo!=='patrulha')b.oculto=true;const P=m.bandidos.filter(b=>b.grupo==='patrulha');poe(33000,30500);
          P.forEach((b,i)=>Object.assign(b,{oculto:false,caido:false,irritado:false,vida:1,x:eu.x+260+i*40,y:eu.y+i*30,sub:false,ia:'ronda',ang:-Math.PI/2,casa:{x:eu.x+260,y:eu.y},viu:0,dorme:false}));
          Object.assign(j,{preso:com<0,modo:com===2?'espera':'segue',x:com===2?eu.x-1500:eu.x-60,y:eu.y,sub:false,caido:false,vida:1,oculto:false}); roda(1.5,()=>{for(const b of P)if(b.ia==='ronda')b.ang=-Math.PI/2}); return P.map(b=>b.ia)}"""
        r = e(CENA, -1); ok('luta' not in r, 'você sem ele: a patrulha deixa passar %s' % r)
        r = e(CENA, 1); ok(r.count('luta') == 3, 'com o Sarko à vista, vem atrás %s' % r)
        r = e(CENA, 2); ok('luta' not in r, 'com ele esperando longe, passa %s' % r)

    if 'sarko' in PARTES:
        e("novo()"); r = e("[j.nome,j.folha,m.RACAS.escamado.folha]"); ok(r[0] == 'Sarko' and r[1] == 'escamado', 'quem está na jaula é o Sarko %s' % r[:2])
        e("Object.assign(j,{preso:false,modo:'segue'});poe(33000,30500);Object.assign(j,{x:eu.x-60,y:eu.y,sub:false});m.CAO.oculto=true;")
        r = e("""()=>{const f=(h,roupa)=>{G.min=h*60;j.corpo.eq.tronco=m.novoItem(roupa);return m.JOC.ritmo()};j.need={fome:.1,sede:.1,sono:.1};const r=[f(12,'camisaCarga'),f(23,'camisaCarga')];j.corpo.eq.cabeca=m.novoItem('capuz');j.corpo.eq.tronco=m.novoItem('sobretudo');G.min=23*60;return [...r,m.JOC.ritmo()]}"""); ok(r[1] < r[0] and r[2] == r[0], 'a noite fria pesa no corpo dele, e roupa grossa resolve %s' % r)
        r = e("""()=>{const f=()=>{j.need.sede=.1;for(let i=0;i<600;i++)m.JOC.passa(1/60);return j.need.sede-.1};G.min=9*60;return f()}"""); ok(0 < r < 10 / 420 * 0.8, 'e a sede demora mais a apertar (%.4f)' % r)
        e("for(const b of m.bandidos)b.oculto=true;G.min=12*60;eu.x=33000")
        chegou = True
        try: pg.wait_for_function("(()=>{m.passo(1/60);m.desenha();return m.HEROI.estado().chegouJoca})()", timeout=25000)
        except Exception: chegou = False
        ok(chegou, 'o desenho dele, em camadas, chega')
        if chegou:
            try: pg.wait_for_function("(()=>{m.FER.zera(j);m.FER.machuca(j,'pernas',.7);m.passo(1/60);m.desenha();return m.HEROI.estado().camadas.includes('sarko_base_manca')})()", timeout=25000); certo = True
            except Exception: certo = False
            ok(certo, 'e machucado o corpo continua sendo o dele'); e("m.FER.zera(j)")
            os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests', 'out', 'mvp'), exist_ok=True)
            e("m.desenha()"); pg.screenshot(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests', 'out', 'mvp', 'sarko.png'))

    if 'save' in PARTES:
        r = e("""()=>{novo();Object.assign(j,{preso:false});G.hab.gente.joca={luta:7,carga:5};G.lemb=[{d:3,t:'Abri a jaula do Joca, no acampamento do Brasa.',k:'joca'}];m.guarda(j.corpo.grade,'ferro',3);
          const d=JSON.parse(JSON.stringify(m.dadosSave()));d.v=23;d.bandidos=d.bandidos.slice(0,-2);d.donos.brasaCaiu=2;d.donos.l.acampamento.dono='vazio';d.donos.l.acampamento.prox=9;const c=m.SAVE.converte(d);novo(11,c);roda(1);
          return [c.v,G.lemb[0].t,j.nome,j.preso,G.hab.gente.joca.lamina,m.conta(j.corpo.grade,'ferro'),bando().filter(b=>b.acamp&&!b.oculto).length]}""")
        ok(r[0] == 32 and 'Sarko' in r[1] and r[2] == 'Sarko' and not r[3] and r[4] == 7 and r[5] == 3, 'save antigo: o Sarko entra no lugar do Joca, com as coisas e o que ele sabia %s' % r)
        ok(r[6] == 0, 'e a gente nova não aparece num acampamento já vazio')

    if 'fuga' in PARTES:   # 25/12/2026: você corre do perigo, quem anda com você larga a briga e corre junto
        e("""()=>{window.z=m.joca2;window.cena=(n=3,raio=170)=>{novo();poe(33000,30500);eu.corpo.grade.l.length=0;for(const b of m.bandidos)b.oculto=true;
            const L=m.bandidos.filter(b=>b.n<4).slice(0,n);window.L=L;L.forEach((b,i)=>Object.assign(b,{oculto:false,caido:false,dorme:false,acordado:true,vida:1,x:eu.x-raio,y:eu.y-70+i*70,sub:false,casa:{x:eu.x-raio,y:eu.y},ia:'luta',viu:1.4,raiva:G.t+99,irritado:true,estado:'livre',acao:null,cd:.5,cansou:0,grupo:null}));
            [j,z].forEach((o,i)=>Object.assign(o,{preso:false,foi:false,caido:false,oculto:false,modo:'segue',tatica:'junto',vida:1,fol:1,sub:false,x:eu.x-60,y:eu.y-50+i*100,vx:0,vy:0,estado:'livre',acao:null}));
            Object.assign(m.CAO,{dono:true,modo:'segue',caido:false,oculto:false,vida:.9,x:eu.x+30,y:eu.y+40,sub:false,estado:'livre',acao:null});m.CAO.fome=m.CAO.sede=m.CAO.ferido=0};
          window.quem=()=>[j,z,m.CAO].map(o=>({d:Math.round(Math.hypot(o.x-eu.x,o.y-eu.y)),luta:!!o.alvoLuta,caido:!!o.caido}))}""")
        e("cena();roda(1.5)"); r = e("quem()"); ok(all(x['luta'] for x in r), f'parado com o inimigo em cima, os três brigam {r}')
        pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft'); e("window.x0=eu.x;roda(1.2)"); r = e("quem()"); ok(not any(x['luta'] for x in r), f'você corre e em pouco mais de um segundo os três largam a briga {r}')
        e("roda(4)"); r = e("quem()"); ok(e("eu.x-x0") > 500 and not any(x['luta'] for x in r) and sum(x['d'] < 420 for x in r) >= 2, f'cinco segundos depois estão correndo com você (você andou {e("Math.round(eu.x-x0)")}) {r}')
        pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft')
        r = [0, 0, 0]
        for k in range(6):
            e("cena(3);roda(1.5)"); pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft'); e("roda(6)"); q = e("quem()"); pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); r[0] += sum(x['caido'] for x in q); r[1] += sum(not x['caido'] and x['d'] < 450 for x in q); r[2] += sum(x['luta'] for x in q)
        ok(r[0] <= 2 and r[1] >= 13 and r[2] == 0, f'em seis fugas de três bandidos, dos 18 companheiros {r[1]} estão com você, {r[0]} caem e {r[2]} ficam brigando (quem cansa ou se machuca chega um pouco depois)')
        # voltou a bater: eles voltam junto
        e("cena();roda(1)"); pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft'); e("roda(2)"); pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); a = e("quem()"); e("L.forEach((b,i)=>Object.assign(b,{x:eu.x-120,y:eu.y-40+i*40,ia:'luta'}));m.comecaGolpe(eu,'leve',0);roda(.4)"); r = e("quem()"); ok(not any(x['luta'] for x in a) and all(x['luta'] for x in r if x['d'] < 460), f'se você vira e bate, eles voltam para a briga {r}')
        # encurralado: parou, eles defendem
        v = []
        for k in range(6):
            e("cena();roda(1)"); pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft'); e("roda(2)"); pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); e("roda(3.5,()=>{L.forEach((b,i)=>{b.ia='luta';if(Math.hypot(b.x-eu.x,b.y-eu.y)>300)Object.assign(b,{x:eu.x-200,y:eu.y-40+i*40})})})"); r = e("quem()"); v.append(sum(x['luta'] for x in r))
        ok(all(v), f'se você para com o inimigo em cima, eles defendem, nas seis vezes {v}')
        # corrida curta no meio da luta não é fuga; quem espera fica
        e("cena();roda(1);m.comecaGolpe(eu,'leve',0);roda(1)"); pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft'); e("roda(.6)"); r = e("quem()"); pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); ok(r[0]['luta'] and r[1]['luta'], f'tomar distância por meio segundo depois de bater não chama ninguém {r}')
        e("cena();j.modo='espera';roda(1)"); q = e("[j.x,j.y]"); pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft'); e("roda(4)"); pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft'); r = e("[j.x-%f, Math.hypot(z.x-eu.x,z.y-eu.y)]" % q[0]); ok(abs(r[0]) < 260, f'quem está com a ordem de esperar não sai atrás de você {r}')

    if 'larga' in PARTES:   # 25/12/2026: quem corre atrás cansa e larga
        e("""()=>{window.z=m.joca2;window.persegue=(n,raio,extra={})=>{novo();poe(60000,60000);eu.corpo.grade.l.length=0;for(const b of m.bandidos)b.oculto=true;for(const o of [j,z])o.preso=true;m.CAO.dono=false;m.CAO.oculto=true;
            const L=m.bandidos.filter(b=>b.n<3).slice(0,n);window.L=L;L.forEach((b,i)=>Object.assign(b,{oculto:false,caido:false,dorme:false,acordado:true,vida:1,x:eu.x-raio,y:eu.y-40+i*60,sub:false,casa:{x:eu.x-raio,y:eu.y},ia:'luta',viu:1.4,raiva:0,irritado:true,estado:'livre',acao:null,cd:.5,cansou:0,cacou:0,grupo:null,...extra}))};
          window.foge=(max)=>{let i=0,golpes=0,v=1;for(;i<max*60;i++){if(eu.vida<v-.001)golpes++;eu.vida=v=1;eu.sangra=0;eu.need={fome:.1,sede:.1,sono:.1};eu.x=Math.min(eu.x,120000);m.passo(1/60);if(L.every(b=>b.ia!=='luta'))break}return {s:+(i/60).toFixed(1),d:L.map(b=>Math.round(Math.hypot(b.x-eu.x,b.y-eu.y))),casa:Math.round(eu.x-L[0].casa.x),golpes,larga:L.every(b=>b.ia!=='luta')}}}""")
        pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft')
        for n, raio in ((2, 300), (2, 170), (3, 230)):
            e(f"persegue({n},{raio})"); r = e("foge(26)"); ok(r['larga'] and r['s'] < 16 and r['casa'] < 2600, f'fugindo a pé, com o seu fôlego de verdade, {n} bandidos a {raio} largam a perseguição {r}')
        a = e("(()=>{const x=eu.x;roda(4);return L.map(b=>b.ia)})()"); ok(all(x != 'luta' for x in a), f'e não voltam atrás logo em seguida {a}')
        e("persegue(1,230,{papel:'marcado'})"); r = e("foge(12)"); ok(not r['larga'], f'o rival que veio por você aguenta mais tempo {r}')
        pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft')
        pg.keyboard.down('KeyD'); pg.keyboard.down('ShiftLeft')
        e("""()=>{persegue(0,300);const H=m.FERAS.filter(f=>f.fera==='hiena').slice(0,2);window.L=H;H.forEach((f,i)=>Object.assign(f,{oculto:false,caido:false,vida:f.vidaMax||1,sub:false,x:eu.x-260,y:eu.y-40+i*80,casa:{x:eu.x-260,y:eu.y},ia:'luta',raiva:0,cansou:0,estado:'livre',acao:null}))}"""); r = e("foge(20)"); ok(r['larga'] and r['casa'] < 2400, f'as hienas largam quando você sai correndo do território delas {r}')
        pg.keyboard.up('KeyD'); pg.keyboard.up('ShiftLeft')
        e("persegue(2,300)"); e("roda(12)"); r = e("L.map(b=>[b.ia,+(b.cacou||0).toFixed(1)])"); ok(all(x[0] == 'luta' for x in r), f'parado, você não se livra deles {r}')

    ok(not erros, 'nenhum erro no console %s' % erros[:4])
    print('FALHAS:', falhas)
    b.close()
sys.exit(bool(falhas))
