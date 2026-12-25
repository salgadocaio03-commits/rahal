"""Gente viva: conversa na estrada e na fogueira, o que o Sarko e o Joca acham de você, a rua e as perguntas (prosa.js, conversas.js).
    python3 teste_prosa.py [http://localhost:8000] [textos estrada fogo humor embora rua perguntas save controle]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:' + next((a for a in A if a.isdigit()), '8000'))
TODAS = ['textos', 'estrada', 'fogo', 'humor', 'embora', 'rua', 'perguntas', 'save', 'controle']
PARTES = [a for a in A if a in TODAS] or TODAS
falhas = 0


def ok(c, m):
    global falhas
    print(('OK     ' if c else 'FALHA  ') + m, flush=True)
    falhas += (not c)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and '404' not in m.text and erros.append(m.text))
    pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.goto(BASE + '/experimentos/mvp-deserto/#dev')
    pg.wait_for_function('window.__mvp', timeout=60000)
    e = pg.evaluate
    e("""()=>{const m=__mvp;m.pausaTeste=true;window.d0=JSON.stringify(m.dadosSave());Object.assign(window,{m,G:m.G,eu:m.eu,P:m.PRO,j:m.joca,z:m.joca2});
      window.limpa=()=>{m.fechaFala();m.fechaMenu();G.evento=null;G.baloes=[];G.balao=null;P.cala()};
      window.novo=(h=11,dois=true,x=20500,y=16200,d=JSON.parse(d0))=>{m.aplicaSave(d);G.modo='jogo';G.min=h*60;G.dia=3;G.amanheceu=3;G.torm=0;G.tormenta=null;G.donos.tormenta=0;limpa();for(const i of ['inicio','abertura']){const q=document.getElementById(i);if(q)q.classList.remove('on')}
        for(const f of m.FERAS)if(f!==m.CAO)f.oculto=true;for(const b of m.bandidos)b.oculto=true;Object.assign(eu,{x,y,vx:0,vy:0,sub:false,estado:'livre',acao:null,caido:false,agachado:false,vida:1,sangra:0});
        for(const [o,k,v] of [[j,-60,true],[z,60,dois]])if(v)Object.assign(o,{preso:false,foi:false,modo:'segue',x:x+k,y:y+30,agachado:false,caido:false,vida:1,sub:false})};
      window.camera=()=>{const [w,h]=m.vista();m.cam.x=eu.x-w/2;m.cam.y=eu.y-h/2-40};
      window.roda=(s,cada)=>{for(let i=0;i<s*60;i++){eu.vida=1;for(const o of [eu,j,z])o.need={fome:.1,sede:.1,sono:.1};if(cada&&cada(i/60)===false)break;m.passo(1/60)}};
      window.balões=s=>{const v=[];const vi=new Set();roda(s,()=>{for(const o of G.baloes||[])if(o.vivo&&!vi.has(o)){vi.add(o);v.push([o.p.nosso||o.p.nome,o.txt])}});return v};
      window.le=()=>{const l=[];for(let i=0;i<20&&G.fala;i++){const f=G.fala;l.push(...f.linhas);m.fechaFala();if(f.depois)f.depois()}return l};
      window.op=()=>G.menu?G.menu.opcoes.map(o=>o.txt):[];window.escolhe=t=>{const o=G.menu.opcoes.find(o=>o.txt.includes(t));if(!o)throw 'sem '+t+': '+op();m.fechaMenu();o.f()};}""")

    if 'textos' in PARTES:
        r = e(r"""async()=>{const V=[...document.scripts].map(s=>s.src).join().match(/v=\d+/)[0],T=await import('./conversas.js?'+V);novo();
          const cv=document.createElement('canvas').getContext('2d');cv.font='500 17px "Alegreya Sans"';const longa=[],mau=[];
          const ver=(t,o)=>{if(typeof t!=='string'||!t||/undefined|\bele mesma\b/.test(t))mau.push(o);if(cv.measureText(t).width+20>640)longa.push(t)};
          for(const o of T.DUPLA)o.f.forEach(([q,t])=>{ver(t,o.k);if(!['joca','joca2'].includes(q))mau.push(o.k)});for(const k of ['joca','joca2']){T.SOZINHO[k].forEach(o=>o.f.forEach(t=>ver(t,o.k)));for(const o of Object.values(T.LEMBRA))o[k].forEach(t=>ver(t,'lembra'))}
          T.RUA.forEach(o=>o.f.forEach(t=>ver(t,o.k)));const rep=l=>l.length-new Set(l.map(o=>o.k)).size;const c=P.momento();
          for(const l of [T.DUPLA,T.SOZINHO.joca,T.SOZINHO.joca2,T.RUA])for(const o of l)if(o.se)try{o.se(c)}catch(x){mau.push(o.k+x)}
          for(const l of Object.values(T.PERGUNTAS))for(const o of l){if(o.se)try{o.se(c)}catch(x){mau.push(o.k+x)}const r=typeof o.r==='function'?o.r(c):o.r;if(!Array.isArray(r))mau.push(o.k)}
          for(const k of ['joca','joca2'])T.NOITES[k].forEach(n=>{if(n.r.length<2||n.r.length>3)mau.push('noite')});
          return [longa,mau,rep(T.DUPLA)+rep(T.RUA),T.DUPLA.length+T.SOZINHO.joca.length+T.SOZINHO.joca2.length+T.RUA.length,[T.NOITES.joca.length,T.NOITES.joca2.length],Object.keys(T.PERGUNTAS).length]}""")
        ok(not r[0], f'toda fala cabe num balão {r[0][:3]}'); ok(not r[1] and not r[2], f'nenhum texto quebrado nem nome repetido {r[1][:4]}')
        ok(r[3] >= 90 and r[4] == [5, 5] and r[5] == 12, f'{r[3]} conversas de estrada e rua, cinco noites cada um, {r[5]} pessoas com perguntas')

    if 'estrada' in PARTES:
        e("novo()"); r = e("(()=>{P.agora();return balões(40)})()"); q = {x[0] for x in r}
        ok(len(r) >= 1 and q <= {'joca', 'joca2'}, f'os dois puxam conversa andando {r[:4]}')
        r = e("(()=>{novo();const v=[];for(let i=0;i<14;i++){P.agora();limpa();roda(1.5);const f=P.fila();v.push(f.length?f[0].txt:'');P.cala();G.gv.rod.dupla&&0}return v})()"); v = [x for x in r if x]
        ok(len(v) > 6 and len(set(v)) == len(v), f'não repetem até a lista rodar ({len(v)} seguidas, {len(set(v))} diferentes)')
        r = e("(()=>{novo();P.agora();const v=balões(300);const t=v.length;return t})()"); ok(2 <= r <= 14, f'em cinco minutos, falam pouco: {r} balões')
        r = e("(()=>{novo();const b=m.bandidos[0];Object.assign(b,{oculto:false,caido:false,ia:'luta',viu:1.4,x:eu.x+300,y:eu.y,sub:false});P.agora();return balões(6).length})()"); ok(r == 0, 'na briga ninguém conversa')
        r = e("(()=>{novo();eu.agachado=true;P.agora();return balões(5).length})()"); ok(r == 0, 'agachado, eles calam')
        r = e("(()=>{novo(11,false);P.agora();return balões(30)})()"); ok(len(r) >= 1 and {x[0] for x in r} == {'joca'}, f'sozinho com você, o Sarko puxa assunto {r[:2]}')

    if 'fogo' in PARTES:
        e("""()=>{window.acampa=(h=21,dois=true)=>{novo(h,dois);m.M.fogos.push(window.f={x:eu.x+60,y:eu.y+10,r:200});for(const o of [j,z])if(!o.preso)Object.assign(o,{x:f.x+(o===j?70:-70),y:f.y+40});m.guarda(eu.corpo.grade,'carneCrua',0);}}""")
        r = e("(()=>{acampa();const c=m.pertoDe();const t=c&&c.usa;if(c)m.usa(c);return [t,op(),eu.agachado]})()"); ok(r[0] == 'sentaFogo' and len(r[1]) == 4 and r[2], f'de noite dá para sentar perto do fogo {r}')
        r = e("(()=>{acampa(13);return m.interativos().some(c=>c.usa==='sentaFogo')})()"); ok(not r, 'de dia não')
        r = e("""(()=>{acampa();const n=[];for(let i=0;i<7;i++){G.dia=3+i;G.amanheceu=G.dia;G.min=21*60;P.senta(f);escolhe('Ouvir o Sarko');const a=le();const o=op().slice();if(o.length)escolhe(o[0]);le();n.push([a[0],o.length,G.gv.noite.joca,eu.agachado])}return n})()""")
        ok([x[2] for x in r] == [1, 2, 3, 4, 5, 5, 5] and all(x[1] >= 2 for x in r[:5]) and all(x[1] == 0 for x in r[5:]) and not r[-1][3], f'cinco noites, cinco partes, com resposta sua; depois, conversas curtas {[(x[1], x[2]) for x in r]}')
        ok(len({x[0] for x in r}) == 7, 'e nenhuma noite igual à outra')
        r = e("(()=>{acampa();P.senta(f);escolhe('Ouvir o Joca');le();escolhe(op()[0]);le();G.min=22*60;P.senta(f);escolhe('Ouvir o Joca');const a=le();return [G.gv.noite.joca2,a,op().length]})()"); ok(r[0] == 1 and r[2] == 0, 'uma parte da história por noite')
        r = e("(()=>{acampa();const h=G.min;P.senta(f);escolhe('Deixar os dois');const v=balões(25);return [v.length,G.min-h>15]})()"); ok(r[0] >= 3 and r[1], f'os dois conversam sozinhos ({r[0]} falas) e o tempo passa')
        r = e("(()=>{acampa();G.gv.mem.joca=[{k:'brasa',d:1}];G.gv.noite.joca=5;P.senta(f);escolhe('Ouvir o Sarko');const a=le();G.min=22*60;P.senta(f);escolhe('Ouvir o Sarko');return [a[0],le()[0]]})()"); ok('Brasa' in r[0] and 'Brasa' not in r[1], f'lembra do que vocês passaram, uma vez só {r}')
        r = e("(()=>{acampa();m.guarda(eu.corpo.grade,'carneCrua',1);const c=m.pertoDe();m.usa(c);return [c.usa,op()]})()"); ok(r[0] == 'fogueira' and any('Sentar' in x for x in r[1]) and any('Assar' in x for x in r[1]), f'com carne crua, o fogo oferece as duas coisas {r}')

    if 'humor' in PARTES:
        r = e("(()=>{novo();P.fato('furto');return [G.gv.op.joca2,G.gv.op.joca,G.baloes.filter(b=>b.p===z).length]})()"); ok(r[0] < 0 < r[1] and r[2] == 1, f'furtar de gente pobre: o Joca não gosta e diz na hora {r}')
        r = e("(()=>{novo();const a=P.noMenu(z);G.gv.op.joca2=-.3;G.gv.porque.joca2='furto';const b=P.noMenu(z);m.falaJoca(z);const f=le();const o=op();return [a,b,f,o]})()")
        ok(r[0] == '' and 'cara fechada' in r[1] and 'furta de quem tem pouco' in r[1], f'no menu aparece o descontentamento e o motivo: {r[1]}'); ok('caixa' in r[2][-1] and any('o que foi' in x for x in r[3]) and 'Conversar' not in r[3], f'e na primeira fala também: {r[2]}')
        r = e("""(()=>{const mede=v=>{novo();G.gv.op.joca=v;G.gv.porque.joca='algema';eu.ang=Math.PI/2;let s=0,n=0;roda(9,t=>{G.gv.avisos.joca={n:0,d:99};eu.x+=1.2;eu.ang=Math.PI/2;if(t>5){s+=Math.hypot(j.x-eu.x,j.y-eu.y);n++}});return Math.round(s/n)};return [mede(.1),mede(-.3),mede(-.6)]})()"""); ok(r[1] > r[0] + 25 and r[2] > r[1] + 15, f'e anda mais atrás quanto pior está (distância {r})')
        r = e("(()=>{novo();G.gv.op.joca=-.3;G.gv.porque.joca='algema';P.agora();return balões(8)})()"); ok(len(r) == 1 and r[0][0] == 'joca', f'em vez de conversar, resmunga {r}')
        r = e("(()=>{novo();G.gv.op.joca=-.3;G.gv.porque.joca='algema';P.oQueFoi(j).f();const a=le();escolhe('Tem razão');le();return [a,G.gv.op.joca,G.gv.promessa.joca]})()"); ok(r[1] > -0.2 and r[2] == 'algema', f'dá para perguntar o que foi e se acertar {r}')
        r = e("(()=>{novo();G.gv.op.joca=-.5;let n=0;while(G.gv.op.joca<=-.2&&n<40){P.dia();n++}return n})()"); ok(5 <= n if (n := r) else False, f'o tempo também cura, devagar ({r} dias)')
        r = e("(()=>{novo();const v=[];for(let i=0;i<4;i++){P.fato('soltou');v.push(G.gv.op.joca)}return v})()"); ok(r[0] > 0.4 and r[3] == r[0], f'coisa boa conta uma vez por dia {r}')
        r = e("(()=>{novo();Object.assign(j,{caido:true,caidoT:999});eu.x+=2200;z.x+=2200;roda(1.2);return [G.gv.op.joca,G.gv.mem.joca.map(x=>x.k),G.gv.op.joca2]})()"); ok(r[0] < 0 and 'largou' in r[1] and r[2] == 0.1, f'deixado caído para trás, ele lembra {r}')

    if 'embora' in PARTES:
        r = e("""(()=>{novo();G.gv.op.joca2=-.6;G.gv.porque.joca2='furto';const v=[];for(let d=3;d<8;d++){G.dia=d;G.amanheceu=d;G.gv.op.joca2=-.6;let s=[];roda(9,()=>{if(G.fala){s=le().slice();const o=op();v.push([d,s.at(-1),o]);if(o.length){const x=o.find(t=>/dizer nada|Boa sorte/.test(t));escolhe(x);le()}return false}});}return [v,z.foi,G.gv.foi.joca2,z.x,z.y,m.dadosSave().lemb.filter(l=>/Joca/.test(l.t)).map(l=>l.t)]})()""")
        dias = [x[0] for x in r[0]]; ok(dias == [3, 4, 5] and r[1], f'só vai depois de duas conversas claras, em dias diferentes {r[0]}'); ok(len(r[5]) >= 3, f'o diário lembra {r[5]}')
        r = e("(()=>{const s=JSON.parse(JSON.stringify(m.dadosSave()));m.aplicaSave(s);G.modo='jogo';return [z.foi,z.preso,m.interativos().includes(z),P.humor(j).n,m.COM.equipe().includes(z)]})()"); ok(r == [True, False, True, 0, False], f'e continua fora depois de salvar e carregar {r}')
        r = e("(()=>{Object.assign(eu,{x:z.x,y:z.y+60});m.falaJoca(z);const a=le();const o=op();escolhe('Pedir para');const b=le();G.gv.op.joca2=0;m.falaJoca(z);le();escolhe('Pedir para');const c=le();return [a[0],b.at(-1),c[0],!!z.foi,m.COM.equipe().includes(z)]})()"); ok(not r[3] and r[4], f'dá para achar e fazer as pazes {r}')
        r = e("(()=>{novo();j.corpo.grade.l.length=0;m.guarda(j.corpo.grade,'sucata',3);j.corpo.eq.arma1=m.novoItem('lanca');const n=m.conta(eu.corpo.grade,'sucata');G.gv.op.joca=-.6;G.gv.porque.joca='algema';P.vai(j);return [m.conta(eu.corpo.grade,'sucata')-n+G.noChao.filter(c=>c.id==='sucata').length,!!j.corpo.eq.arma1]})()"); ok(r[0] >= 1 and r[1], f'leva o que veste e devolve o resto {r}')
        r = e("(()=>{novo();G.gv.op.joca=-.7;G.gv.porque.joca='algema';G.gv.avisos.joca={n:2,d:1};P.serio(j);le();escolhe('Fica');le();return [!!j.foi,G.gv.op.joca]})()"); ok(not r[0] and r[1] == -0.3, 'na despedida dá para pedir que fique, uma vez')
        for k, x, y in (('joca', 36660, 8600), ('joca2', 0, 0)):
            r = e("(k)=>{novo();const o=k==='joca'?j:z;P.vai(o);const l=[...m.gente].filter(p=>p!==o&&p!==eu&&!p.oculto&&!p.inimigo&&Math.hypot(p.x-o.x,p.y-o.y)<55).map(p=>p.nome);const x=o.x,y=o.y;m.empurra(o);return [l,Math.round(Math.hypot(o.x-x,o.y-y))]}", k); ok(not r[0] and r[1] < 12, f'o lugar onde ele fica está livre {k} {r}')

    if 'rua' in PARTES:
        e("window.praca=(dois=false)=>{novo(11,dois,m.LUGAR.cidade?m.LUGAR.cidade.x:0,m.LUGAR.cidade?m.LUGAR.cidade.y:0);const l=m.passantes.slice(0,2);l.forEach((q,i)=>Object.assign(q,{x:eu.x+90+i*90,y:eu.y+60,oculto:false,indo:false,volta:false,espera:99,alvo:null}));if(!dois)j.preso=z.preso=true;camera();roda(.1);P.cala()}")
        r = e("(()=>{praca();const v=P.rua();return [v,P.fila().map(o=>[o.p.nome,o.txt])]})()"); ok(r[0] and len(r[1]) >= 2, f'dois moradores conversam na rua {r[1]}')
        r = e("(()=>{praca();G.rep.moradores=.6;const v=new Set();for(let i=0;i<60;i++){P.rua();for(const o of P.fila())v.add(o.txt);P.cala()}return [...v]})()"); ok(any('boa gente' in x for x in r), 'quem é conhecido vira assunto')
        r = e("(()=>{praca();G.rep.moradores=.6;eu.corpo.eq.cabeca=m.novoItem('mascara');const v=new Set();for(let i=0;i<60;i++){P.rua();for(const o of P.fila())v.add(o.txt);P.cala()}return [...v]})()"); ok(not any('boa gente' in x for x in r) and any('rosto coberto' in x for x in r), 'de máscara, ninguém sabe quem é')

    if 'perguntas' in PARTES:
        r = e("""(()=>{novo();const s=[];for(const [id,nome] of [['tonha','Tonha'],['anselmo','Velho Anselmo'],['dimas','Dimas'],['osha','Osha'],['odete','Odete']]){m.prosa(id,nome);le();const n=op().length;let k=0;while(G.menu&&op().length>1&&k<9){escolhe(op()[0]);le();k++}s.push([id,n,k]);limpa();m.prosa(id,nome);le();s.at(-1).push(!!G.menu);limpa()}return s})()"""); ok(all(x[1] >= 3 and x[2] >= 2 and not x[3] for x in r), f'você pergunta, a pessoa responde, e a pergunta não volta {r}')
        r = e("(()=>{novo();const a=()=>{G.gv.perg={};m.prosa('kesh','Kesh');le();escolhe('saiu das fendas');const l=le();limpa();return l[0]};const x=a();G.fendas.canta=2;return [x,a()]})()"); ok(r[0] != r[1], f'a resposta muda com o que você fez {r}')
        r = e("(()=>{novo();m.falaZuleica();le();escolhe('Conversar');le();const o=op();escolhe('outra coisa');const l=le();return [o,op()]})()"); ok(any('Negociar' in x for x in r[1]), 'e dá para voltar ao assunto')

    if 'save' in PARTES:
        r = e("(()=>{novo();P.fato('furto');G.gv.noite.joca=3;const s=JSON.parse(JSON.stringify(m.dadosSave()));m.aplicaSave(s);return [G.gv.op.joca2,G.gv.noite.joca,JSON.stringify(s.gv).length]})()"); ok(r[0] < 0 and r[1] == 3 and r[2] < 4000, f'a opinião e a história ficam no save {r}')
        r = e("(()=>{const s=JSON.parse(d0);s.v=25;delete s.gv;const c=m.SAVE.converte(s);m.aplicaSave(c);return [c.v,G.gv.op.joca]})()"); ok(r[0] == 26 and r[1] == 0.1, f'save antigo (v25) entra na versão nova {r}')
        r = e("(()=>{novo();G.gv.foi.joca=1;m.novoJogo();return [!!j.foi,JSON.stringify(G.gv.foi)]})()"); ok(r == [False, '{}'], 'jogo novo começa sem mágoa')

    if 'controle' in PARTES:
        e("()=>{acampa&&0}" if 'fogo' in PARTES else "()=>{window.acampa=(h=21)=>{novo(h);m.M.fogos.push(window.f={x:eu.x+60,y:eu.y+10,r:200});for(const o of [j,z])Object.assign(o,{x:f.x+(o===j?70:-70),y:f.y+40})}}")
        e("""()=>{window.bt=new Array(17).fill(0);navigator.getGamepads=()=>[{connected:true,mapping:'standard',id:'Xbox',index:0,axes:[0,0,0,0],buttons:bt.map(v=>({pressed:!!v,value:v}))}];
          window.aperta=i=>{bt[i]=1;for(let k=0;k<3;k++)m.passo(1/60);bt[i]=0;for(let k=0;k<20;k++)m.passo(1/60)};acampa()}""")
        r = e("(()=>{aperta(3);const a=op();aperta(13);const s=G.menu&&G.menu.sel;aperta(12);aperta(0);return [a,s,!!G.fala&&G.fala.quem]})()"); ok(len(r[0]) == 4 and r[1] == 1 and r[2] == 'Sarko', f'no controle de Xbox: Y senta, o direcional escolhe, A ouve {r}')
        r = e("(()=>{limpa();P.senta(f);roda(.3);aperta(1);roda(.3);return [!!G.menu,eu.agachado]})()"); ok(r == [False, False], 'e B levanta')

    ok(not erros, f'zero erros no console {erros[:3]}')
    b.close()
print('FALHAS:', falhas)
sys.exit(falhas > 0)
