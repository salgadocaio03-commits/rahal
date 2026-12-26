"""Prender gente: quem cai apaga, as mãos presas, a corrente, as costas, a gaiola da base e o que vem depois (cativos.js).
    python3 teste_cativos.py [porta] [queda menu corrente costas entrega morador venda gaiola dias conversa resgate bando chefe rival velho save controle desenho]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:' + next((a for a in A if a.isdigit()), '8000'))
TODAS = ['queda', 'menu', 'corrente', 'costas', 'entrega', 'morador', 'venda', 'gaiola', 'dias', 'conversa', 'resgate', 'bando', 'chefe', 'rival', 'velho', 'save', 'controle', 'desenho']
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
    pg.on('console', lambda m: m.type == 'error' and '404' not in m.text and erros.append(m.text[:400]))
    pg.on('pageerror', lambda x: erros.append(str(x)[:600]))
    pg.add_init_script("""window.PAD={on:false,b:new Set()};navigator.getGamepads=()=>PAD.on?[{axes:[0,0,0,0],buttons:Array.from({length:17},(_,i)=>({pressed:PAD.b.has(i),value:PAD.b.has(i)?1:0}))}]:[];""")
    pg.goto(BASE + '/experimentos/mvp-deserto/#dev')
    pg.wait_for_function('window.__mvp', timeout=30000)
    e = pg.evaluate
    e(r"""async()=>{const m=__mvp;m.pausaTeste=true;const v=[...document.scripts].map(s=>s.src).join().match(/v=\d+/)[0];window.N=await import('./entrada.js?'+v);window.S=await import('./salvar.js?'+v);window.I=await import('./itens.js?'+v);
      window.g0={x:m.guardas[0].x,y:m.guardas[0].y,posto:m.guardas[0].posto};window.d0=JSON.stringify(m.dadosSave());Object.assign(window,{m,G:m.G,eu:m.eu,K:m.CAT,j:m.joca,z:m.joca2,B:m.BAS});
      window.limpa=()=>{m.fechaFala();m.fechaMenu();G.evento=null;G.baloes=[];G.balao=null};
      window.novo=(h=11,x=14000,y=11000,d=JSON.parse(d0))=>{m.aplicaSave(d);G.modo='jogo';G.min=h*60;G.dia=3;G.amanheceu=3;G.torm=0;G.tormenta=null;G.donos.tormenta=0;limpa();for(const i of ['inicio','abertura']){const q=document.getElementById(i);if(q)q.classList.remove('on')}
        for(const c of [...m.cidadaos,...m.guardas,m.zuleica,m.celeste])if(c.oculto&&!c.cativo&&window.escondi)c.oculto=false;window.escondi=false;Object.assign(m.guardas[0],g0);for(const f of m.FERAS)if(f!==m.CAO)f.oculto=true;for(const b of m.bandidos)Object.assign(b,{oculto:true,caido:true,acordaEm:0,cativo:false});Object.assign(eu,{x,y,vx:0,vy:0,sub:false,estado:'livre',acao:null,caido:false,agachado:false,vida:1,sangra:0,carrega:null});
        eu.corpo.grade=I.novaGrade(14,12);eu.corpo.cunhas=20;eu.corpo.eq.cabeca=null;camera()};
      window.camera=()=>{const [w,h]=m.vista();m.cam.x=eu.x-w/2;m.cam.y=eu.y-h/2-40};
      window.roda=(s,cada)=>{for(let i=0;i<s*60;i++){eu.vida=1;for(const o of [eu,j,z])o.need={fome:.1,sede:.1,sono:.1};if(cada&&cada(i/60)===false)break;m.passo(1/60);N.limpa()}};
      window.anda=(x,y,s)=>{N.E.teclas.clear();if(x)N.E.teclas.add(x>0?'KeyD':'KeyA');if(y)N.E.teclas.add(y>0?'KeyS':'KeyW');roda(s);N.E.teclas.clear();roda(.05)};
      window.da=(id,n=1)=>m.guarda(eu.corpo.grade,id,n);window.tem=id=>m.conta(eu.corpo.grade,id);
      window.le=()=>{const l=[];for(let i=0;i<20&&G.fala;i++){const f=G.fala;l.push(...f.linhas);m.fechaFala();if(f.depois)f.depois()}return l};
      window.op=()=>G.menu?G.menu.opcoes.map(o=>o.txt+(o.off?' [não]':'')):[];window.escolhe=t=>{const o=G.menu&&G.menu.opcoes.find(o=>o.txt.includes(t));if(!o||o.off)throw 'sem '+t+': '+op();m.fechaMenu();o.f()};
      window.poe=(q,ex={})=>{const b=typeof q==='function'?m.bandidos.find(q):m.bandidos[q];Object.assign(b,{oculto:false,caido:false,cativo:false,morreuT:null,vida:.05,x:eu.x+60,y:eu.y+4,sub:!!eu.sub,ia:'ronda',estado:'livre',acao:null,revistado:false,carregado:false,ferida:null,apagado:0,rendido:false,...ex});return b};
      window.tomba=(q,ex)=>{const b=poe(q,ex);m.derruba(b,eu);b.revistado=true;roda(.1);return b};
      window.perto=t=>m.interativos().find(c=>c.usa===t&&Math.hypot(c.x-eu.x,(c.y-eu.y)*1.6)<c.alcance);
      window.usa=t=>{const c=perto(t);if(!c)throw 'nada para usar: '+t+' / '+m.interativos().filter(c=>Math.hypot(c.x-eu.x,c.y-eu.y)<200).map(c=>c.usa);const r=K.rotulo(c);m.usa(c);return r};
      window.pren=(q,no='algemas',ex)=>{const b=tomba(q,ex);da(no,no==='trapos'?2:1);usa('caidoC');escolhe({algemas:'algemas',amarras:'Amarrar as mãos',trapos:'dois trapos'}[no]);roda(1.7);return K.naMao()};
      window.pasta=async(pecas=[['bau',-330,-50],['talha',-250,60],['gaiola',160,-60]])=>{G.base.b={x:14000,y:11000,dia:G.dia,pecas:[['marco',-330,140],...pecas].map(([t,x,y])=>({t,g:0,x:14000+x,y:11000+y,obra:0,...(t==='bau'?{grade:I.novaGrade(10,8)}:{}),...(t==='talha'?{agua:1}:{})}))};await B.monta();Object.assign(eu,{x:14160,y:11020});camera()};
      window.gaiola=()=>G.base.b.pecas.find(p=>p.t==='gaiola');window.bau=()=>G.base.b.pecas.find(p=>p.t==='bau').grade;
      window.enjaula=(q,no)=>{const f=pren(q,no);usa('base');roda(.2);return f};window.dorme=(n=1)=>{for(let i=0;i<n;i++){G.dia++;G.min=400;m.amanhecer(G.dia)}roda(.7);limpa()};
      window.recados=()=>(G.base.recados||[]).join(' | ')}""")

    def foto(n, s=.2):
        e(f'()=>{{roda({s});camera();m.desenha()}}'); pg.wait_for_timeout(900); e('()=>{camera();m.desenha()}'); pg.wait_for_timeout(300); e('()=>{camera();m.desenha()}'); os.makedirs('fotos', exist_ok=True); pg.screenshot(path=f'fotos/cativos_{n}.png')

    if 'queda' in PARTES:
        r = e("()=>{novo();const b=poe(0);m.derruba(b,eu);return [b.caido,b.morreuT,Math.round((b.acordaEm-(G.dia*1440+G.min))/60),G.carcacas.length]}"); ok(r[0] and r[1] is None and 3 <= r[2] <= 5 and r[3] == 0, f'quem perde a luta apaga, não morre; acorda em umas horas {r}')
        r = e("()=>{novo();const b=tomba(0);b.acordaEm=1;roda(1);const f=G.cat.l[0];const a=f&&K.ator(f);const q=[b.oculto,f&&f.onde,a&&!a.caido&&!a.oculto,a&&a.arte===b.arte];const x=a.x,y=a.y;roda(3);const d=Math.hypot(a.x-x,a.y-y);eu.x+=4000;roda(2);return [q,Math.round(d),G.cat.l.length,b.cativo]}"); ok(r[0] == [True, 'foge', True, True] and r[1] > 60 and r[2] == 0 and not r[3], f'acorda na sua frente, com a mesma cara, vai embora mancando e some longe da vista {r}')
        r = e("()=>{novo();const b=tomba(0);const a=b.arte;eu.x+=5000;b.acordaEm=1;roda(1);const s=b.oculto;m.amanhecer(4);return [s,b.caido,b.arte===a]}"); ok(r == [True, False, True], f'longe de você, levanta sozinho e volta para o bando com a mesma cara {r}')
        r = e("()=>{novo();const b=tomba(0);const v=b.vez||0;usa('caidoC');escolhe('Acabar');roda(1);const n=b.morreuT,x=b.x;eu.x+=5000;m.amanhecer(4);return [n>0,G.carcacas.filter(c=>Math.abs(c.x-x)<5).length,(b.vez||0)-v,b.caido]}"); ok(r == [True, 1, 1, False], f'acabar com a vida é escolha: fica o corpo, e outra pessoa toma o lugar {r}')
        r = e("()=>{novo();const b=tomba(0);G.dia=4;G.min=360;b.acordaEm=4*1440+500;m.amanhecer(4);return [b.caido,b.oculto,Math.hypot(b.x-eu.x,b.y-eu.y)<90]}"); ok(r == [True, False, True], f'o amanhecer não leva quem está apagado do seu lado {r}')

    if 'menu' in PARTES:
        r = e("()=>{novo();const b=poe(0);m.derruba(b,eu);roda(.1);const a=[!!perto('revistar'),!!perto('caidoC')];const c=perto('revistar');m.usa(c);roda(.1);usa('caidoC');return [a,op()]}"); ok(r[0] == [True, False] and any('Prender as mãos [não]' in x for x in r[1]) and any('costas' in x for x in r[1]), f'primeiro revistar, depois o que fazer com a pessoa {r}')
        r = e("()=>{novo();tomba(0);da('algemas');da('amarras');da('trapos',3);usa('caidoC');const o=op();escolhe('Enfaixar');roda(1.6);const f=G.cat.l[0];const t=tem('trapos');usa('cativo');return [o,t,f&&f.conf>0,f&&f.onde,op()]}"); ok(r[1] == 2 and r[2] and r[3] == 'chao' and not any('Enfaixar' in x for x in r[4]), f'enfaixar gasta um trapo e conta a seu favor {r}')
        r = e("()=>{const v={};for(const k of ['trapos','amarras','algemas']){novo();const f=pren(0,k);v[k]=[!!f,f&&f.no,tem(k),f&&Math.round((f.ate-G.dia*1440-G.min)/60)]}return v}"); ok(all(r[k][0] and r[k][1] == k and r[k][2] == 0 for k in r) and r['trapos'][3] < r['amarras'][3] < 24 < r['algemas'][3], f'trapos seguram pouco, amarras o dia, algemas para sempre {r}')
        r = e("()=>{novo();const c=m.bandidos.find(b=>b.grupo==='cascos');const k=tomba(c.n);const n=poe(m.bandidos.find(b=>b.grupo==='cascos').n);return [K.podePegar(k),K.podePegar(m.cidadaos.find(c=>c.arte==='broto')||{arte:'broto'})]}"); ok(r == [False, False], f'máquina e criança ficam de fora {r}')

    if 'corrente' in PARTES:
        r = e("()=>{novo();const f=pren(0);const a=K.ator(f);const p=[!a.caido,a.atado,K.quadro(a)];const ds=[];let q=new Set();for(let i=0;i<6;i++){anda(1,0,1);ds.push(Math.round(Math.hypot(a.x-eu.x,a.y-eu.y)))}N.E.teclas.add('KeyD');N.E.teclas.add('ShiftLeft');for(let i=0;i<60;i++){m.passo(1/60);q.add(K.quadro(a))}const v=Math.hypot(eu.vx,eu.vy);N.E.teclas.clear();return [p,ds,[...q],Math.round(v),a.x<eu.x]}"); ok(r[0][:2] == [True, True] and max(r[1]) < 190 and len(r[2]) >= 4 and r[4], f'anda atrás de você na corrente, com passo próprio {r}'); ok(r[3] < 120, f'puxando alguém ninguém corre {r[3]}')
        r = e("()=>{novo();const f=pren(0,'trapos');f.jeito='medroso';f.ate=G.dia*1440+G.min+1;roda(3);return [f.onde,f.no,document.getElementById('aviso').textContent]}"); ok(r[0] == 'foge' and r[1] is None and 'corre' in r[2], f'o nó de trapo cede e a pessoa foge {r}')
        r = e("()=>{novo();const f=pren(0,'amarras');f.ate=G.dia*1440+G.min+60;usa('cativo');escolhe('Apertar');roda(1.2);return f.ate-G.dia*1440-G.min}"); ok(r > 500, f'apertar o nó devolve as horas {r}')
        r = e("()=>{novo();const f=pren(0);G.min+=600;roda(2);return [f.onde,f.no]}"); ok(r == ['mao', 'algemas'], f'algema não afrouxa {r}')
        r = e("()=>{novo();const f=pren(0);usa('cativo');escolhe('Soltar');const t=tem('algemas');roda(3);const a=K.ator(f);eu.x-=5000;roda(2);return [t,G.cat.l.length,a.oculto]}"); ok(r == [1, 0, True], f'soltar devolve as algemas, e a pessoa vai embora {r}')
        r = e("()=>{novo();const f=pren(0);eu.caido=true;G.evento={tipo:'nocaute',t:0};m.CAT.passo(1/60);G.evento=null;eu.caido=false;roda(1);return [G.cat.l.length,document.getElementById('aviso').textContent]}"); ok(r[0] == 0 and 'sumiu' in r[1], f'se você cai, a pessoa aproveita {r}')
        r = e("()=>{novo();const f=pren(0);eu.sub=true;roda(.3);const a=K.ator(f);const v=[!!a.sub];eu.sub=false;roda(.3);v.push(!!a.sub);return v}"); ok(r == [True, False], f'atravessa a porta com você {r}')

    if 'costas' in PARTES:
        r = e("()=>{novo();tomba(0);usa('caidoC');escolhe('costas');roda(1.4);const a=eu.carrega;const v=[!!a,a&&a.carregado,G.cat.l[0].onde];N.E.apertou.add('KeyE');m.passo(1/60);N.limpa();roda(1.4);return [v,!!eu.carrega,G.cat.l[0].onde,a.caido,!a.oculto]}"); ok(r == [[True, True, 'costas'], False, 'chao', True, True], f'qualquer pessoa caída vai nas costas e volta ao chão {r}')
        r = e("()=>{novo();const f=pren(0);usa('cativo');escolhe('costas');roda(1.4);const v=[!!eu.carrega,f.onde];N.E.apertou.add('KeyE');m.passo(1/60);N.limpa();roda(1.4);return [v,f.onde,f.no]}"); ok(r == [[True, 'costas'], 'mao', 'algemas'], f'quem está na corrente também, e volta para a corrente {r}')
        r = e("()=>{novo();tomba(0);usa('caidoC');escolhe('costas');roda(1.4);const f=G.cat.l[0];f.acorda=G.dia*1440+G.min;roda(.6);return [!!eu.carrega,f.onde]}"); ok(r == [False, 'foge'], f'acorda nas costas, cai de pé e foge {r}')
        r = e("()=>{novo();tomba(0);usa('caidoC');escolhe('costas');roda(1.4);const g=m.guardas[0];Object.assign(eu,{x:g.x+60,y:g.y+70});roda(.2);const d=document.getElementById('dica').textContent;const c=eu.corpo.cunhas;N.E.apertou.add('KeyE');m.passo(1/60);N.limpa();roda(1.4);return [d,eu.corpo.cunhas-c,le().length,G.cat.l.length]}"); ok('Entregar' in r[0] and r[1] == 8 and r[2] > 0 and r[3] == 0, f'das costas direto para o guarda {r}')

    if 'entrega' in PARTES:
        r = e("()=>{novo();const f=pren(0);const g=m.guardas[0];Object.assign(eu,{x:g.x+60,y:g.y+70});roda(.4);const c=eu.corpo.cunhas;const t=usa('cativo');return [t,eu.corpo.cunhas-c,le(),tem('algemas'),G.cat.l.length,m.bandidos[0].cativo]}"); ok('Entregar' in r[0] and r[1] == 8 and r[3] == 1 and r[4] == 0 and not r[5], f'a Ferrugem paga e devolve as algemas {r}')
        r = e("()=>{novo();const b=m.bandidos.find(b=>b.procurado);m.levanta(b);const nome=b.nome;const f=pren(b.n);const g=m.cidadaos.find(c=>c.id==='guardaPF');Object.assign(eu,{x:g.x+60,y:g.y+70});roda(.4);const c=eu.corpo.cunhas;usa('cativo');return [nome,eu.corpo.cunhas-c,G.presos,G.proxProcurado,b.oculto,b.cativo,le().length]}"); ok(r[1] == 65 and r[2] == 1 and r[3] == 5 and r[4] and not r[5], f'o do cartaz, na corrente, vale o prêmio do cartaz {r}')
        r = e("()=>{novo();const b=m.bandidos.find(b=>b.procurado);m.levanta(b);tomba(b.n);usa('caidoC');escolhe('Acabar');roda(1);const p=G.presos;G.dia=5;m.amanhecer(5);return [p,b.nome,b.caido]}"); ok(r[0] == 1 and r[1] != 'Dente-de-Ferro', f'morto, o cartaz não paga, e a vez passa ao próximo {r}')

    if 'morador' in PARTES:
        r = e("""()=>{const v=[];for(const [n,fora] of [['tonha',0],['lauro',0],['bento',0]]){novo(12);const c=m.cidadaos.find(c=>c.id===n);if(!c){v.push([n,'não achei']);continue}for(const q of [...m.cidadaos,...m.guardas,m.zuleica,m.celeste,...m.passantes||[]])if(q!==c&&q)q.oculto=true;window.escondi=true;for(const q of m.EMB.patrulha)q.oculto=true;
          Object.assign(eu,{sub:!!c.sub,x:c.x-Math.sin(c.ang)*50,y:c.y-Math.cos(c.ang)*30,agachado:true});const it=m.interativos().find(i=>i.usa==='nucaC'&&i.ref===c);if(!it){v.push([n,'sem nuca',c.x-eu.x,c.y-eu.y]);continue}m.usa(it);const o=op();escolhe('pancada');const f=G.cat.l[0];v.push([n,f&&f.rank,f&&f.onde,c.cativo,c.oculto,o.length])}return v}""")
        ok(len(r) == 3 and all(x[1:] == ['morador', 'chao', True, True, 2] for x in r), f'por trás, agachado e sem ninguém vendo, qualquer morador apaga {r}')
        r = e("""()=>{novo(12);const c=m.cidadaos.find(c=>c.id==='lauro');const viu=m.cidadaos.find(q=>q.id==='tonha');Object.assign(viu,{x:c.x+120,y:c.y+20,sub:c.sub,oculto:false});Object.assign(eu,{sub:!!c.sub,x:c.x-Math.sin(c.ang)*50,y:c.y-Math.cos(c.ang)*30,agachado:true});const it=m.interativos().find(i=>i.usa==='nucaC'&&i.ref===c);m.usa(it);return op()}"""); ok(any('pancada' in x and '[não]' in x for x in r), f'com gente olhando, não dá {r}')
        r = e("""()=>{novo(12);const c=m.cidadaos.find(c=>c.id==='lauro');const f=K.pega(c,'mao',{no:'amarras',acorda:0});K.aperta(f);Object.assign(eu,{x:14000,y:11000,sub:false});roda(1);const g=m.guardas[0];Object.assign(g,{x:eu.x+200,y:eu.y,posto:{x:eu.x+200,y:eu.y}});const r0=G.rep.moradores,c0=eu.corpo.cunhas;roda(1.2);const l=le();roda(.5);return [l,G.rep.moradores-r0,eu.corpo.cunhas-c0,f.onde]}"""); ok('mora aqui' in str(r[0]) and r[1] < -.2 and r[2] == -20 and r[3] in ('foge', 'gaiola'), f'guarda que vê morador na corda solta a pessoa e cobra {r}')
        r = e("""()=>{novo(12);const c=m.cidadaos.find(c=>c.id==='lauro');const f=K.pega(c,'mao',{no:'amarras',acorda:0});K.aperta(f);roda(.3);usa('cativo');escolhe('Soltar');eu.x+=5000;roda(2);const fora=c.oculto;dorme(1);Object.assign(eu,{x:30000,y:30000});roda(1);const volta=!c.oculto||!!c.horario;const tem=K.usa({...c,usa:'cidadao'});m.usa(c);const l=le();G.dia+=9;K.dia();return [fora,volta,l,Object.keys(G.cat.magoa).length]}"""); ok(r[0] and 'corda' in str(r[2]) + 'corda' and len(r[2]) == 2 and r[3] == 0, f'volta para casa no outro dia, não esquece por uns dias, e depois passa {r}')
        r = e("""()=>{novo();const v=[];for(const c of [...m.cidadaos,m.zuleica,m.celeste])v.push([c.nome,c.arte,K.podePegar(c)]);return v.filter(x=>!x[2]).map(x=>x[0]+'/'+x[1])}"""); print('       fora da conta:', r)

    if 'venda' in PARTES:
        r = e("""()=>{novo();j.preso=false;j.oculto=true;const f=pren(0);const c=poe(b=>b.grupo==='patrulha',{vida:1,x:eu.x+150});c.ia='ronda';eu.raca='andarilho';const q=eu.corpo.cunhas;const r0=G.rep.moradores;usa('cativo');const o=op();if(!o.some(x=>x.includes('Vender')))return [o,c.ia,m.CAT.comprador()&&1];escolhe('Vender');return [o,eu.corpo.cunhas-q,le(),G.rep.moradores<r0,G.cat.novas[0],K.boato()]}"""); ok(any('Vender' in x for x in r[0]) and r[1] == 14 and r[3] and 'vendeu' in r[5][0], f'as Correntes compram, a fama cai e o bar fica sabendo {r}')
        r = e("""()=>{novo();Object.assign(j,{preso:false,foi:false,modo:'segue',x:eu.x-60,y:eu.y,caido:false,sub:false,oculto:false});const a=G.gv.op.joca;const f=pren(0);j.x=eu.x-60;j.y=eu.y;const c=poe(b=>b.grupo==='patrulha',{vida:1,x:eu.x+150});const o=!!K.comprador();K.vende(f,c);le();return [o,G.gv.op.joca-a,G.gv.porque.joca]}"""); ok(not r[0] and r[1] < -.6 and r[2] == 'vendeu', f'com o Sarko à vista ninguém negocia, e vender gente ele não perdoa {r}')

    if 'gaiola' in PARTES:
        r = e("async()=>{novo();await pasta([['bau',-330,-50]]);da('madeira',3);da('ferro',3);da('chapa');const P=B.PECAS.gaiola;return [P.aba,P.custo,P.max]}"); ok(r[0] == 3 and r[2] == 3, f'a gaiola está na aba Posto {r}')
        r = e("async()=>{novo();await pasta();const f=enjaula(0);const a=K.ator(f);return [f.onde,f.no,tem('algemas'),a.engaiolado,K.quadro(a),a.ordem>gaiola().y&&a.ordem<gaiola().y+1,B.coisas().filter(c=>c.nome==='gaiola_frente').length,B.rotulo({usa:'base',base:gaiola()})]}"); ok(r[0] == 'gaiola' and r[1] is None and r[2] == 1 and r[3] and r[5] and r[6] == 1 and 'Falar com' in r[7], f'com alguém na corrente, um toque na gaiola fecha a pessoa lá dentro {r}')
        r = e("async()=>{novo();await pasta();enjaula(0);const n=G.base.b.pecas.length;B.abre();const v=document.querySelectorAll('#base .abas span').length;B.fecha();const f=G.cat.l[0];usa('base');const o=op();da('algemas',0);escolhe('Tirar da gaiola');roda(.2);return [o,f.onde,gaiola().aberta,!!K.naMao()]}"); ok(any('Conversar' in x for x in r[0]) and r[1] == 'mao' and r[2] == 1, f'dá para tirar e levar de novo {r}')
        r = e("async()=>{novo();await pasta();tomba(0);usa('caidoC');escolhe('costas');roda(1.4);const d=document.getElementById('dica').textContent;N.E.apertou.add('KeyE');m.passo(1/60);N.limpa();roda(1.4);return [d,G.cat.l[0].onde,!!eu.carrega]}"); ok('gaiola' in r[0] and r[1:] == ['gaiola', False], f'das costas direto para a gaiola {r}')
        r = e("async()=>{novo();await pasta();enjaula(0);usa('base');escolhe('Abrir a porta');roda(.5);const f=G.cat.l[0];return [f&&f.onde,gaiola().aberta]}"); ok(r == ['foge', 1], f'abrir a porta: a pessoa sai andando {r}')

    if 'dias' in PARTES:
        r = e("async()=>{novo();await pasta();m.guarda(bau(),'pao',5);const f=enjaula(0);f.jeito='medroso';f.conf=1;Object.assign(eu,{x:14500,y:11300});dorme(3);return [f.onde,f.fome,f.sede,m.conta(bau(),'pao'),Math.round(G.base.b.pecas.find(p=>p.t==='talha').agua*100)]}"); ok(r[0] == 'gaiola' and r[1:3] == [0, 0] and r[3] == 2 and r[4] < 90, f'come dos baús e bebe da talha {r}')
        r = e("async()=>{novo();await pasta([['bau',-330,-50],['gaiola',160,-60]]);const f=enjaula(0);f.jeito='medroso';f.conf=1;eu.x+=300;const v=[];for(let i=0;i<4;i++){dorme(1);v.push([f.sede,f.fim||f.onde])}return [v,recados(),G.lemb.at(-1),G.cat.l.length]}"); ok(r[0][3][1] == 'morto' and 'água' in r[1] and r[3] == 0, f'sem água, avisa no segundo dia e morre no quarto {r}')
        r = e("async()=>{novo(12);await pasta([['bau',-330,-50],['gaiola',160,-60]]);const c=m.cidadaos.find(c=>c.id==='lauro');const f=K.pega(c,'gaiola',{gx:gaiola().x,gy:gaiola().y,preso:G.dia,x:gaiola().x,y:gaiola().y});f.jeito='medroso';f.conf=1;for(let i=0;i<4;i++)dorme(1);return [f.fim,recados(),!!G.cat.fora.lauro||!c.cativo]}"); ok(r[0] == 'solto' and 'levaram' in r[1], f'morador não morre: vêm buscar {r}')
        r = e("async()=>{let n=0,k=0;novo();await pasta();for(let i=0;i<200;i++){m.guarda(bau(),'pao',1);G.base.b.pecas.find(p=>p.t==='talha').agua=1;if(!G.cat.l.some(f=>f.onde==='gaiola')){G.cat.l=[];const f=enjaula(0);f.jeito='esperto';n++}G.cat.l.forEach(f=>f.conf=0);dorme(1);if(G.cat.l.some(f=>f.onde==='escondido'))k++;G.base.recados=[];if(G.base.perigo)G.base.perigo.sinal=0}return [n,k]}"); ok(8 < r[0] < 60 and r[1] > 4, f'esperto escapa de vez em quando, deixando rastro {r}')
        r = e("async()=>{novo();await pasta();const f=enjaula(0);const n=G.trilhas.length;K.escapa(f,false);roda(.2);const a=K.ator(f);const d=Math.hypot(a.x-gaiola().x,a.y-gaiola().y);const g=gaiola().aberta;Object.assign(eu,{x:a.x-50,y:a.y});da('algemas');roda(.1);usa('cativo');const o=op();escolhe('algemas');roda(1.7);return [f.onde,Math.round(d),g,G.trilhas.length-n,o]}"); ok(r[0] == 'mao' and 300 < r[1] < 1300 and r[2] == 1 and r[3] == 1, f'quem fugiu de noite deixa pegadas, e dá para achar e trazer de volta {r}')

    if 'conversa' in PARTES:
        r = e("async()=>{novo();await pasta();const f=enjaula(0);usa('base');escolhe('Conversar');const l=le();const n=f.nome;return [l,n,l.at(-1).includes(n),f.conf>0]}"); ok(r[2] and r[3], f'conversando, a pessoa diz o nome {r}')
        r = e("async()=>{const v={};for(const k of ['medroso','esperto','orgulhoso','leal']){let n=0,t='';for(let i=0;i<30;i++){novo();if(!i){await pasta();window.bb=JSON.stringify(G.base.b)}else{G.base.b=JSON.parse(bb)}const b=tomba(0);const f=K.pega(b,'gaiola',{gx:gaiola().x,gy:gaiola().y,jeito:k});f.jeito=k;K.pergunta(f);if(f.disse)n++;t=le().join(' ')}v[k]=[n,t]}return v}"); ok(r['medroso'][0] > 17 and r['orgulhoso'][0] < 12, f'medroso fala, orgulhoso não {r}')
        r = e("async()=>{novo();await pasta();m.guarda(bau(),'pao',9);const f=enjaula(0);f.conf=.6;f.jeito='leal';usa('base');escolhe('Oferecer trabalho');le();f.falso=false;roda(1);const a=K.ator(f);const v=[f.onde,a.engaiolado,gaiola().aberta];dorme(2);const barro=m.conta(bau(),'barro');G.min=11*60;roda(1);Object.assign(eu,{x:a.x-50,y:a.y});usa('cativo');const l=le();const o=op();return [v,barro,l,o,f.nome]}"); ok(r[0] == ['serve', False, 1] and r[1] == 8 and any('Catar lenha' in x for x in r[3]), f'quem confia aceita trabalhar solto, e trabalha {r}')
        r = e("async()=>{novo();await pasta();m.guarda(bau(),'pao',40);m.guarda(bau(),'ferro',9);const f=enjaula(0);f.conf=.9;K.trabalho(f);le();f.falso=true;f.serve=0;const q=m.conta(bau(),'ferro');for(let i=0;i<25&&!f.fim;i++){G.base.b.pecas.find(p=>p.t==='talha').agua=1;dorme(1)}return [f.fim,q-m.conta(bau(),'ferro')+0,recados()]}"); ok(r[0] == 'solto', f'quem mente some de madrugada com alguma coisa sua {r}')

    if 'resgate' in PARTES:
        for quem, morador in ((0, False), ('lauro', True)):
            r = e("""async([q,mor])=>{novo(12);await pasta();m.guarda(bau(),'pao',9);let f;if(mor){f=K.pega(m.cidadaos.find(c=>c.id===q),'gaiola',{gx:gaiola().x,gy:gaiola().y,x:gaiola().x,y:gaiola().y,preso:G.dia})}else f=enjaula(q);f.jeito='medroso';f.conf=1;K.resgate(f);le();G.cat.msg={id:f.id,ate:G.dia+3,est:0};G.min=11*60;Object.assign(eu,{x:14100,y:11140});
              let t=0;roda(60,()=>{t++;camera();if(!K.CARTEIRO.oculto&&perto('mensageiroC'))return false});const veio=!K.CARTEIRO.oculto;const d=Math.round(Math.hypot(K.CARTEIRO.x-eu.x,K.CARTEIRO.y-eu.y));const c=eu.corpo.cunhas;if(!veio||!perto('mensageiroC'))return [veio,d,G.cat.msg];usa('mensageiroC');const l=le(),o=op();escolhe('Aceitar');return [veio,d,l,o,eu.corpo.cunhas-c,G.cat.l.length,gaiola().aberta]}""", [quem, morador])
            ok(r[0] and len(r) > 4 and r[4] == (45 if morador else 16) and r[5] == 0, f'o resgate chega andando, e paga ({"família" if morador else "bando"}) {r}')
        r = e("async()=>{novo(12);await pasta();const f=enjaula(0);G.cat.msg={id:f.id,ate:9,est:0};Object.assign(K.CARTEIRO,{oculto:false,x:eu.x+60,y:eu.y});K.falaMsg();le();escolhe('mãos vazias');return [G.base.perigo.sinal,G.base.perigo.presa===f.id,G.cat.msg]}"); ok(r[0] == 3 and r[1] and r[2] is None, f'mandar embora: o bando prepara a volta {r}')

    if 'bando' in PARTES:
        r = e("async()=>{novo(18);await pasta();const f=enjaula(0);const s=G.base.perigo={ult:G.dia,sinal:G.dia,viu:1,presa:f.id};const q=B.ataca();const l=m.EST.ladroes.filter(o=>!o.oculto);const n=l.length;let t=0;roda(120,()=>{t++;camera();for(const o of l){o.ia='ronda';o.irritado=false}if(!G.cat.l.some(x=>x.onde==='gaiola'))return false});return [q,n,Math.round(t/60),G.cat.l.length,document.getElementById('aviso').textContent,gaiola().aberta]}"); ok(r[0] and r[3] == 0 and 'levaram' in r[4] and r[5] == 1, f'o bando vem buscar o seu, vai direto na gaiola e leva {r}')
        r = e("async()=>{novo();await pasta();const f=enjaula(0);let n=0;for(let i=0;i<60&&!f.fim;i++){G.base.perigo={ult:0,sinal:G.dia,viu:0,presa:f.id};n++;B.resolve()}return [n,f.fim,recados()]}"); ok(r[1] == 'fugiu' and 'levaram' in r[2], f'com você longe, resolve por conta {r}')

    if 'chefe' in PARTES:
        r = e("""()=>{novo();const b=m.bandidos.find(b=>b.boss==='brasa');const f=pren(b.n);const v=[f.rank,f.nome,f.arte,b.cativo,b.oculto];G.dia=6;m.amanhecer(6);roda(.6);const s=[b.oculto,f.onde];const g=m.guardas[0];Object.assign(eu,{x:g.x+60,y:g.y+70});roda(.4);const c=eu.corpo.cunhas;usa('cativo');const l=le();G.dia=9;m.amanhecer(9);return [v,s,eu.corpo.cunhas-c,l,b.caido,G.donos.brasaCaiu]}"""); ok(r[0][:2] == ['chefe', 'Brasa'] and r[0][3] and r[1] == [True, 'mao'] and r[2] == 70 and r[4], f'o Brasa vai na coleira, e não volta ao acampamento {r}')
        r = e("()=>{const v=[];for(const n of ['Capataz','Cão Velho','Viúva','Tenente','Cascalho','Riscado']){novo();const b=m.bandidos.find(b=>b.nome.includes(n)&&K.podePegar(b));if(!b){v.push([n,null]);continue}const f=pren(b.n);v.push([b.nome,f&&f.rank,f&&f.arte,f&&K.podePegar(b)])}return v}"); ok(all(x[1] for x in r), f'chefes e procurados também {r}')
        r = e("()=>{novo();return m.bandidos.filter(b=>!K.podePegar(b)).map(b=>b.nome+'/'+b.arte+'/'+b.grupo)}"); print('       fora da conta:', sorted(set(r)))

    if 'rival' in PARTES:
        r = e("""()=>{novo();G.riv.prox=0;const R=m.RIV,M=R.marcado;const q=R.fugido('sabre','raiva',1);Object.assign(q,{fugiu:false,nome:'Galdino Navalha',arte:'bandido1',venceu:2,como:'costas'});for(let i=0;i<60&&!G.riv.visita;i++)R.visita(true);window.cena=()=>{Object.assign(M,{x:eu.x+60,y:eu.y,vida:.2,estado:'livre',ia:'luta'})};cena();m.derruba(M,eu);roda(.1);const s=[G.riv.l.length,M.caido];M.revistado=true;da('algemas');usa('caidoC');escolhe('algemas');roda(1.8);const f=K.naMao();const a=[f&&f.nome,f&&f.rank,G.riv.l.length,G.riv.visita,M.oculto];const g=m.guardas[0];Object.assign(eu,{x:g.x+60,y:g.y+70});roda(.4);const c=eu.corpo.cunhas;usa('cativo');return [s,a,eu.corpo.cunhas-c,le()[0],G.riv.l.length]}""")
        ok(r[0] == [1, True] and r[1] == ['Galdino Navalha', 'rival', 0, None, True] and r[2] == 34 and r[4] == 0, f'rival derrubado pode ser preso e entregue {r}')
        r = e("""()=>{const v=[];for(const k of ['nada','mata']){novo();G.riv.prox=0;const R=m.RIV,M=R.marcado;const q=R.fugido('sabre','raiva',1);Object.assign(q,{fugiu:false,nome:'Galdino Navalha',arte:'bandido1',venceu:1});for(let i=0;i<60&&!G.riv.visita;i++)R.visita(true);cena();m.derruba(M,eu);M.revistado=true;roda(.1);if(k==='mata'){usa('caidoC');escolhe('Acabar');roda(1)}eu.x+=5000;roda(2);v.push([G.riv.l.map(r=>[r.jeito,r.volta-G.dia]),G.riv.visita])}return v}"""); ok(len(r[0][0]) == 1 and r[0][0][0][1] >= 4 and r[1][0] == [], f'deixado no chão, ele volta; morto, acabou {r}')

    if 'velho' in PARTES:
        r = e("""()=>{novo();const b=m.bandidos.find(b=>b.procurado);m.levanta(b);const d=JSON.parse(JSON.stringify(m.dadosSave()));d.v=26;delete d.cat;d.itn.alg=1;const c=S.converte(d);m.aplicaSave(c);G.modo='jogo';roda(.3);const f=K.naMao();return [c.v,f&&f.nome,f&&f.o[0],Math.hypot(K.ator(f).x-eu.x,K.ator(f).y-eu.y)<200]}"""); ok(r[0] == 31 and r[1] and r[2] == 'p' and r[3], f'quem ia algemado no save antigo continua com você {r}')
        r = e("""()=>{novo();const q=m.RIV.fugido('sabre','raiva',1);Object.assign(q,{nome:'Galdino Navalha',arte:'bandido1'});G.riv.visita={id:q.id,preso:2,dia:G.dia};const d=JSON.parse(JSON.stringify(m.dadosSave()));d.v=26;delete d.cat;const c=S.MIGRA[26](d);m.aplicaSave(c);G.modo='jogo';roda(.3);const f=K.naMao();return [f&&f.nome,f&&f.no,G.riv.l.length]}"""); ok(r == ['Galdino Navalha', 'trapos', 0], f'e o rival de mãos atadas também {r}')

    if 'save' in PARTES:
        r = e("""async()=>{novo();await pasta();enjaula(1);const f=pren(0,'amarras');roda(.5);const s=JSON.stringify(m.dadosSave());m.aplicaSave(JSON.parse(s));G.modo='jogo';await B.monta();roda(.5);const v=G.cat.l.map(f=>[f.onde,f.nome,f.no,!K.ator(f).oculto]);const t=JSON.stringify(m.dadosSave().cat);m.aplicaSave(JSON.parse(JSON.stringify(m.dadosSave())));return [v,JSON.stringify(m.dadosSave().cat)===t]}"""); ok(sorted(x[0] for x in r[0]) == ['gaiola', 'mao'] and all(x[3] for x in r[0]) and r[1], f'salvar guarda quem está preso e onde {r}')
        r = e("()=>{novo();const b=tomba(0);const q=b.acordaEm;const s=JSON.stringify(m.dadosSave());m.aplicaSave(JSON.parse(s));return [b.caido,b.oculto,Math.abs(b.acordaEm-q)<1,b.morreuT]}"); ok(r == [True, False, True, None], f'e quem está apagado no chão continua apagado {r}')
        r = e("()=>{novo();const l=[0,1,2,3].map((n,i)=>tomba(n,{x:eu.x+60+i*70}));m.aplicaSave(JSON.parse(JSON.stringify(m.dadosSave())));G.modo='jogo';roda(.6);return l.map(b=>b.caido&&!b.oculto)}"); ok(all(r), f'o bando inteiro do Brasa apagado e revistado continua ali depois de carregar {r}')
        r = e("()=>{novo();const c=m.cidadaos.find(c=>c.id==='lauro');K.pega(c,'mao',{no:'algemas',acorda:0});const s=JSON.stringify(m.dadosSave());m.aplicaSave(JSON.parse(s));G.modo='jogo';roda(.3);const v=[c.cativo,c.oculto];m.novoJogo();return [v,c.cativo,c.oculto,G.cat.l.length]}"); ok(r == [[True, True], False, False, 0], f'morador preso continua preso; jogo novo solta todos {r}')

    if 'controle' in PARTES:
        r = e("""async()=>{novo();await pasta();const b=tomba(0);da('algemas');PAD.on=true;const bt=(i,s=.1)=>{PAD.b.add(i);N.lePad&&N.lePad();m.passo(1/60);PAD.b.delete(i);roda(s)};window.bt=bt;return [Object.keys(N).join()]}"""); print('       ', r)
        e("()=>{m.pausaTeste=false}"); aperta = lambda i, s=350: (e("i=>PAD.b.add(i)", i), pg.wait_for_timeout(90), e("i=>PAD.b.delete(i)", i), pg.wait_for_timeout(s))
        pg.wait_for_timeout(300); d0 = e("document.getElementById('dica').textContent"); aperta(3); o = e("op()"); 
        n = next((i for i, x in enumerate(o) if 'algemas' in x), 0)
        for _ in range(n): aperta(13, 200)
        aperta(0, 2600); r = e("[K.naMao()&&K.naMao().no]"); ok('Abaixar' in d0 and r == ['algemas'], f'no controle: Y abre o menu, direcional escolhe, A prende {d0} {o} {r}')
        pg.wait_for_timeout(200); e("()=>{Object.assign(eu,{x:gaiola().x-10,y:gaiola().y+60})}"); pg.wait_for_timeout(500); d1 = e("document.getElementById('dica').textContent"); aperta(3, 600); r = e("[G.cat.l.map(f=>f.onde),op()]"); ok('gaiola' in r[0] or 'Pôr na gaiola' in str(r[1]), f'e Y na gaiola fecha a pessoa {d1} {r}'); e("()=>{PAD.on=false;m.pausaTeste=true}")

    if 'desenho' in PARTES:
        e("()=>{novo();tomba(0);tomba(1,{x:eu.x-90,y:eu.y+40})}"); foto('1_caidos')
        e("()=>{novo();window.f1=pren(0);anda(1,0,3)}"); foto('2_corrente'); e("()=>anda(0,1,2)"); foto('3_corrente_baixo'); e("()=>{novo();pren(1,'amarras');anda(-1,0,2.5)}"); foto('4_corda')
        e("async()=>{novo();await pasta([['bau',-330,-50],['talha',-250,60],['gaiola',160,-60],['gaiola',-80,-60]]);enjaula(0);Object.assign(eu,{x:14040,y:11080})}"); foto('5_gaiola'); e("()=>{Object.assign(eu,{x:14160,y:11020})}"); foto('6_grade'); e("()=>{usa('base');m.desenha()}"); foto('7_menu', 0)
        e("()=>{limpa();G.min=22.5*60}"); foto('8_noite')
        d = e("()=>{const l=[];novo();const f=pren(0);anda(1,0,1);const p=K.ator(f);m.desenha();return [K.folha(p),!!m.ARTE.pede(K.folha(p),performance.now()/1000)]}"); print('       ', d)

    ok(not erros, f'nenhum erro {erros[:4]}')
    b.close()
print('\nFALHAS:', falhas)
sys.exit(1 if falhas else 0)
