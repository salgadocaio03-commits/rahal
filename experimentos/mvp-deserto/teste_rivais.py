"""Rivais com nome: quem te derruba ganha apelido, volta, se rende, trai ou ajuda (rivais.js).
    python3 teste_rivais.py [http://localhost:8000] [nascer volta teto rende ajuda ferrugem velho save tela jogo]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:' + next((a for a in A if a.isdigit()), '8000'))
TODAS = ['nascer', 'volta', 'teto', 'rende', 'ajuda', 'ferrugem', 'velho', 'save', 'tela', 'jogo']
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
    pg.wait_for_function('window.__mvp', timeout=30000)
    e = pg.evaluate
    e("""()=>{const m=__mvp;m.pausaTeste=true;window.d0=JSON.stringify(m.dadosSave());Object.assign(window,{m,G:m.G,eu:m.eu,P:m.PRO,j:m.joca,z:m.joca2});
      window.limpa=()=>{m.fechaFala();m.fechaMenu();G.evento=null;G.baloes=[];G.balao=null;P.cala()};
      window.novo=(h=11,dois=true,x=20500,y=16200,d=JSON.parse(d0))=>{m.aplicaSave(d);G.modo='jogo';G.min=h*60;G.dia=3;G.amanheceu=3;G.torm=0;G.tormenta=null;G.donos.tormenta=0;limpa();for(const i of ['inicio','abertura']){const q=document.getElementById(i);if(q)q.classList.remove('on')}
        for(const f of m.FERAS)if(f!==m.CAO)f.oculto=true;for(const b of m.bandidos)b.oculto=true;Object.assign(eu,{x,y,vx:0,vy:0,sub:false,estado:'livre',acao:null,caido:false,agachado:false,vida:1,sangra:0});
        for(const [o,k,v] of [[j,-60,true],[z,60,dois]])if(v)Object.assign(o,{preso:false,foi:false,modo:'segue',x:x+k,y:y+30,agachado:false,caido:false,vida:1,sub:false})};
      window.camera=()=>{const [w,h]=m.vista();m.cam.x=eu.x-w/2;m.cam.y=eu.y-h/2-40};
      window.roda=(s,cada)=>{for(let i=0;i<s*60;i++){eu.vida=1;for(const o of [eu,j,z])o.need={fome:.1,sede:.1,sono:.1};if(cada&&cada(i/60)===false)break;m.passo(1/60)}};
      window.balões=s=>{const v=[];const vi=new Set();roda(s,()=>{for(const o of G.baloes||[])if(!vi.has(o)){vi.add(o);v.push([o.p.nosso||o.p.nome,o.txt])}});return v};
      window.le=()=>{const l=[];for(let i=0;i<20&&G.fala;i++){const f=G.fala;l.push(...f.linhas);m.fechaFala();if(f.depois)f.depois()}return l};
      window.op=()=>G.menu?G.menu.opcoes.map(o=>o.txt):[];window.escolhe=t=>{const o=G.menu.opcoes.find(o=>o.txt.includes(t));if(!o)throw 'sem '+t+': '+op();m.fechaMenu();o.f()};}""")


    e(r"""()=>{const R=m.RIV,M=R.marcado;Object.assign(window,{Rv:R,M,V:()=>G.riv,mudo:()=>{G.riv.prox=0},
      cai:(b,h=11)=>{m.eu.corpo.cunhas=20;G.riv.ja=1;b.oculto=false;b.caido=false;Object.assign(b,{x:eu.x+60,y:eu.y});m.derruba(eu,b);for(let i=0;i<200&&G.evento;i++)m.eventoPasso(1/60);G.evento=null;return document.getElementById('aviso').textContent},
      chega:(o={})=>{const r=Rv.fugido('sabre','raiva',1);Object.assign(r,{fugiu:false,nome:'Galdino Navalha',arte:'bandido1',venceu:1,como:'costas'},o);for(let i=0;i<40&&!V().visita;i++)Rv.visita(true);return r},
      cola:()=>{Object.assign(M,{x:eu.x+90,y:eu.y});M.ia='luta';roda(.1)},
      pede:k=>{cola();V().visita.forca=k;M.estado='livre';M.vida=.2;roda(.3);return [M.rendido,M.ia]}})}""")
    LUGARB = 14000, 11000   # areia aberta, longe de tudo
    e("window.no=(h=11,d)=>{novo(h,true,14000,11000,d);camera()}")
    if 'nascer' in PARTES:
        r = e("""()=>{no();const b=m.bandidos[0];eu.corpo.eq.arma2=null;m.guarda(eu.corpo.grade,'espada',1);eu.ultimo={nome:'x',arma:'Espada',costas:true,t:G.t};b.leva=[];const txt=cai(b);const r=V().l[0];return [txt,r&&[r.nome,r.como,r.arma,r.minha,r.volta-G.dia,r.cunhas,r.venceu],b.oculto,V().l.length,G.lemb.at(-1)]}""")
        ok(r[1] and r[1][1] == 'costas' and r[1][0].split()[-1] in ('Meia-Sombra', 'Passo-Mole'), f'quem derruba pelas costas ganha apelido por isso {r[1]}'); ok(r[1][3] and 'espada' in r[0].lower() and r[1][0] in r[0], f'fica com a sua espada e diz o nome: {r[0]}'); ok(r[2] and 3 <= r[1][4] <= 5 and r[1][5] == 10, 'sai do bando, volta em 3 a 5 dias e guarda metade das cunhas')
        r = e("""()=>{const v={};for(const [k,u,h] of [['flecha',{arma:'flecha'},11],['aberto',{arma:'Espada',aberto:true},11],['noite',{arma:'Espada'},23],['clava',{arma:'Porrete'},11]]){no(h);for(const b of m.bandidos)b.ia='ronda';eu.ultimo={nome:'x',...u,t:G.t};const b=m.bandidos[k==='clava'?1:0];cai(b);v[k]=V().l.map(r=>r.nome+'/'+r.como)}return v}""")
        ok(all(r[k] and r[k][0].endswith(k) for k in r), f'cada jeito de perder dá outro apelido {r}')
        r = e("""()=>{const v=[];for(const [n,f] of [['chefe',b=>b.boss==='brasa'],['procurado',b=>b.procurado],['casco',b=>b.grupo==='cascos'],['piquete',b=>b.papel==='piquete'],['soldado',b=>b.nome==='Soldado do Forte'],['tenente',b=>b.nome==='Tenente Cravo'],['patrulha',b=>b.grupo==='patrulha']]){no();const b=m.bandidos.find(f);G.riv.ja=1;b.caido=false;Rv.derrubou(b);v.push([n,V().l.length])}no();const f=m.FERAS.find(f=>f.fera==='hiena');V().ja=1;Rv.derrubou(f);v.push(['hiena',V().l.length]);return v}""")
        ok(dict(r) == dict(chefe=0, procurado=0, casco=0, piquete=0, tenente=0, soldado=1, patrulha=1, hiena=0), f'só gente comum e soldado viram rival {r}')
        r = e("()=>{no();const n=[];for(let i=0;i<6;i++){const b=m.bandidos[i%3];b.caido=false;b.oculto=false;V().ja=1;Rv.derrubou(b);n.push(V().l.length)}return [n,new Set(V().l.map(r=>r.nome.split(' ')[0])).size]}"); ok(max(r[0]) == 3 and r[1] == 3, f'no máximo três, de nomes diferentes {r}')
        r = e("()=>{let n=0;for(let i=0;i<60;i++){no();const b=m.bandidos[0];b.caido=false;V().nasceu=-9;Rv.derrubou(b);n+=V().l.length}no();V().nasceu=G.dia-1;let k=0;for(let i=0;i<40;i++){Rv.derrubou(m.bandidos[0]);k+=V().l.length}return [n,k]}"); ok(30 < r[0] < 60 and r[1] == 0, f'nem toda queda cria um rival, e nunca duas no mesmo dia {r}')

    if 'volta' in PARTES:
        r = e("()=>{no();const a=V().l.length;const r=Rv.fugido('sabre','raiva',9);G.dia=5;Rv.visita(true);const cedo=!!V().visita;G.dia=9;V().prox=12;let n=0;for(let i=0;i<300;i++)Rv.visita();const perto=!!V().visita;eu.x=m.LUGAR.onibus.x;eu.y=m.LUGAR.onibus.y+100;V().prox=0;for(let i=0;i<300;i++)Rv.visita(true);return [cedo,perto,!!V().visita]}"); ok(r == [False, False, False], f'não vem antes da hora, nem colado em outro encontro, nem perto de cidade {r}')
        r = e("()=>{no();const r=chega({arma:{id:'maca',rar:0},minha:true});const n=[M,...Rv.comparsas].filter(b=>!b.oculto).length;const v=[M.nome,M.corpo.eq.arma1.id,n,Math.round(Math.hypot(M.x-eu.x,M.y-eu.y))];const b=balões(14);return [v,b.filter(x=>x[0]===M.nome),M.ia]}"); ok(r[0][:3] == ['Galdino Navalha', 'maca', 2] and r[0][3] > 700 and r[2] == 'luta' and 'mão ela pesa' in str(r[1]), f'chega de longe, com a sua arma, e fala dela {r}')
        r = e("""()=>{const v={};for(const [k,o,f] of [['mascara',{mascara:true},()=>{}],['pano',{},()=>eu.corpo.eq.cabeca=m.novoItem?m.novoItem('mascara'):null],['sarko',{feriu:'joca'},()=>{}],['forte',{origem:'soldado'},()=>{}],['conta',{venceu:3,como:'x'},()=>{}]]){no();f();const r=Rv.fugido('sabre','raiva',1);Object.assign(r,{fugiu:false,venceu:1,mascara:false},o);v[k]=[Rv.saudacao(r),Rv.saudacao(r)]}return v}""")
        ok('atrás do pano' in r['mascara'][0] and 'chifrudo' in r['sarko'][0] and 'Forte' in r['forte'][0] and 'quatro' in r['conta'][0] and all(a != b for a, b in r.values()), f'ele lembra da máscara, do Sarko, da farda e da conta, e não repete {r}')
        r = e("()=>{no();chega();eu.x+=9000;for(const b of Rv.trio)b.ia='ronda';roda(2);return [V().visita,V().l.length,V().l[0].volta>G.dia,M.oculto]}"); ok(r == [None, 1, True, True], f'se te perde de vista, desiste e tenta outro dia {r}')

    if 'teto' in PARTES:
        r = e("()=>{const v=[];for(const n of [1,2,3,8]){no();chega({venceu:n});v.push([n,M.vidaMax,M.manha,[M,...Rv.comparsas].filter(b=>!b.oculto).length,M.equilMax])}const B=m.bandidos.find(b=>b.boss==='brasa');return [v,B.vidaMax,B.manha]}"); ok(r[0][3][1] <= 2 < r[1] and r[0][3][2] == 2 < r[2] and r[0][3][3] == 3 and r[0][0][1] < r[0][3][1], f'cresce por vencer, com teto abaixo do Brasa {r}')
        r = e("()=>{no();chega({arma:null});roda(.1);m.guarda(eu.corpo.grade,'sabre',1);eu.corpo.eq.arma2=null;const t=cai(M);const r=V().l[0];return [t,r.venceu,r.volta-G.dia,V().visita,M.oculto,r.arma&&r.arma.id||r.arma,V().prox-G.dia]}"); ok(r[1] == 2 and 5 <= r[2] <= 8 and r[3] is None and r[4] and 'Galdino' in r[0] and 'sabre' in str(r[5]) and r[6] >= 3, f'vencer de novo faz ele crescer e levar mais {r}')

    if 'rende' in PARTES:
        base = "no();G.rep.moradores=0;const r=chega({arma:{id:'espada',rar:0},minha:true,cunhas:9,leva:[{id:'botas',rar:0}]});cola();"
        r = e("()=>{" + base + "const a=pede('rende');const it=m.interativos().find(o=>o.usa==='rival');const p=M.agachado;const c0=eu.corpo.cunhas;m.usa(it);const l=le();const o=op();escolhe('Deixar ir');const g=eu.corpo.grade.l.map(e=>e.it.id).concat(G.noChao.map(c=>c.id));return [a,!!it,p,l,o,eu.corpo.cunhas-c0,g,M.ia,V().l[0]&&V().l[0].jeito,G.gv.mem.joca.map(x=>x.k)]}")
        ok(r[0] == [True, 'rende'] and r[1] and r[2], f'perdendo, larga a arma e fica de joelhos {r[:3]}'); ok(len(r[4]) == 5 and r[5] == 9 and 'espada' in r[6] and 'botas' in r[6] and r[7] == 'foge', f'deixar ir devolve espada, botas e cunhas {r[4:8]}'); ok('rival' in r[9], 'os companheiros vão lembrar do rival')
        r = e("()=>{const t={some:0};for(let i=0;i<120;i++){no();G.riv.l=[];const r=chega({leva:[]});M.x=eu.x+90;M.y=eu.y;pede('rende');Rv.fala();le();escolhe('Deixar ir');const k=V().l[0]?V().l[0].jeito:'some';t[k]=(t[k]||0)+1}return t}"); ok(all(r.get(k, 0) >= 8 for k in ('some', 'ajuda', 'trai')), f'poupado, pode sumir, ajudar ou trair {r}')
        r = e("()=>{" + base + "pede('rende');Rv.fala();le();const c0=eu.corpo.cunhas;escolhe('Tomar tudo');return [eu.corpo.cunhas-c0,M.corpo.eq.arma1,V().l.map(r=>r.jeito)]}"); ok(r[0] > 9 and r[1] is None and 'ajuda' not in r[2], f'tomar tudo rende mais e ele nunca vem ajudar {r}')
        r = e("()=>{" + base + "pede('rende');Rv.fala();le();escolhe('Acabar');return [M.caido,V().l.length,G.gv.porque.joca2,V().novas[0].tipo]}"); ok(r == [True, 0, 'executou', 'caiu'], f'acabar com ele: não volta mais, e o Joca não gosta {r}')
        r = e("()=>{" + base + "pede('trato');Rv.fala();const l=le();const n=G.achados.filter(a=>a.marcado).length,c=eu.corpo.cunhas;escolhe('Aceitar');return [l,G.achados.filter(a=>a.marcado).length-n,eu.corpo.cunhas-c]}"); ok(r[1] == 1 or r[2] >= 18, f'o trato: um cofre no mapa, ou dezoito cunhas {r}')
        r = e("()=>{" + base + "pede('rende');const v0=M.vida;roda(1.5);const parado=M.rendido&&eu.vida===1;Rv.bateu(M,eu);roda(.2);const l=[M.rendido,M.ia];M.vida=.2;M.estado='livre';roda(.5);return [parado,l,M.rendido]}"); ok(r[0] and r[1] == [False, 'luta'] and not r[2], f'bater em quem se rendeu: ele volta a brigar e não pede de novo {r}')
        r = e("()=>{" + base + "pede('foge');eu.x+=6000;roda(2);const q=V().l[0];return [M.oculto,V().visita,q.perdeu,q.leva.length,q.volta>G.dia]}"); ok(r == [True, None, 1, 1, True], f'se corre, leva o que é seu e volta outro dia {r}')
        r = e("()=>{" + base + "m.derruba(M,eu);const it=m.interativos().find(o=>o.usa==='revistar'&&o.ref===M);const c=eu.corpo.cunhas;m.usa(it);const g=eu.corpo.grade.l.map(e=>e.it.id).concat(G.noChao.map(c=>c.id),['arma1','arma2'].map(k=>eu.corpo.eq[k]&&eu.corpo.eq[k].id));eu.x+=5000;roda(2);return [g.includes('espada'),g.includes('botas'),eu.corpo.cunhas-c>=9,V().l.map(r=>[r.jeito,r.leva.length,r.arma]),V().visita]}"); ok(r == [True, True, True, [['raiva', 0, None]], None], f'derrubado e revistado: tudo de volta; deixado vivo, ele volta de mãos vazias {r}')
        r = e("()=>{" + base + "m.derruba(M,eu);const n=G.noChao.length;eu.x+=5000;roda(2);return [G.noChao.length-n,G.noChao.slice(n).map(c=>c.id)]}"); ok({'espada', 'botas', 'cunha'} <= set(r[1]), f'sem revistar, o que era seu fica na areia {r}')

    if 'ajuda' in PARTES:
        r = e("""()=>{no();const r=Rv.fugido('sabre','ajuda',1);Object.assign(r,{nome:'Galdino Navalha',arte:'bandido1',poupado:1,fugiu:false});const bs=m.bandidos.slice(0,2);for(const [i,b] of bs.entries())Object.assign(b,{oculto:false,caido:false,x:eu.x+120+i*50,y:eu.y,casa:{x:eu.x+3000,y:eu.y},ia:'luta',viu:1.4,irritado:true,vida:1});
          const v=[];const vi=new Set();let longe=0;for(let i=0;i<60*14;i++){eu.vida=.3;eu.ifr=1;eu.susto=1;camera();m.passo(1/60);if(V().visita&&!longe)longe=Math.abs(M.x-eu.x);for(const o of G.baloes||[])if(!vi.has(o)){vi.add(o);v.push([o.p.nome,o.txt])}}
          const ia=bs.map(b=>b.ia);const it=m.interativos().find(o=>o.usa==='rival');const q=[V().visita&&V().visita.tipo,ia,!!it,Math.round(longe),v.filter(x=>x[1].includes('LARGA')).length];if(it){m.usa(it);q.push(le())}eu.x+=5000;eu.vida=1;roda(2);return [q,V().l.length,M.oculto]}""")
        ok(r[0][0] == 'socorro' and 'luta' not in r[0][1] and r[0][2] and r[0][4] == 1, f'quem você poupou aparece quando você está caindo, e os outros correm {r}'); ok(r[0][3] > 520 and r[1] == 0 and r[2], 'vem andando de fora da tela, uma vez só, e vai embora')
        r = e("()=>{no();G.dia=20;const r=Rv.fugido('sabre','ajuda',5);r.poupado=1;for(let i=0;i<40&&!V().visita;i++)Rv.visita(true);const P=Rv.poupado,o=!P.oculto;eu.x=P.x-60;eu.y=P.y;const c=eu.corpo.cunhas;m.usa(P);const l=le();return [o,eu.corpo.cunhas-c,l.length,V().l.length]}"); ok(r[0] and r[1] == 6 and r[3] == 0, f'se você nunca precisou, vem agradecer com um presente {r}')
        r = e("()=>{no();chega({jeito:'trai',poupado:1,venceu:1});const n=[M,...Rv.comparsas].filter(b=>!b.oculto).length;return [n,balões(14).filter(x=>x[0]===M.nome)]}"); ok(r[0] == 3 and 'pena' in str(r[1]), f'quem trai volta com dois {r}')

    if 'ferrugem' in PARTES:
        r = e("""()=>{no();const C=m.CAT;for(const b of m.bandidos)b.oculto=true;G.rep.ferrugem=.1;chega({venceu:2});cola();pede('rende');m.guarda(eu.corpo.grade,'trapos',2);Rv.fala();le();escolhe('Prender as mãos');roda(1);const f=C.naMao(),a=[f&&f.no,f&&f.rank,V().visita,M.oculto];for(let i=0;i<180;i++){eu.x+=1.5;m.passo(1/60)}const p=C.ator(f);const segue=Math.hypot(p.x-eu.x,p.y-eu.y)<200;
          const s=JSON.stringify(m.dadosSave());m.aplicaSave(JSON.parse(s));G.modo='jogo';roda(.5);const q=C.naMao(),b=[!!q,q&&q.nome,q&&Math.hypot(C.ator(q).x-eu.x,C.ator(q).y-eu.y)<200];
          const g=m.guardas[0];Object.assign(eu,{x:g.x+60,y:g.y+70});roda(.4);const it=m.interativos().find(o=>o.usa==='cativo');const c=eu.corpo.cunhas;m.usa(it);const l=le();return [a,segue,b,'',eu.corpo.cunhas-c,l,V().l.length,V().visita,M.oculto,eu.corpo.grade.l.some(e=>e.it.id==='algemas')]}""")
        ok(r[0] == ['trapos', 'rival', None, True] and r[1], f'rendido, estende os pulsos e vem atrás, preso com trapos {r[:2]}'); ok(r[2] == [True, 'Galdino Navalha', True], f'salvar e carregar não solta {r[2]}'); ok(r[4] == 34 and r[6] == 0 and r[7] is None and r[8] and not r[9], f'a Ferrugem paga e fica com ele {r[3:]}')

    if 'velho' in PARTES:
        r = e("()=>{no();const d=m.dadosSave();d.v=25;delete d.riv;d.donos.fugidos=[{arma:'sabre',jeito:'raiva',volta:4,vezes:1}];d.donos.volta={arma:'maca',jeito:'grato',vezes:0,dia:3};localStorage.setItem('tmp','');const S=m.SAVE||null;const c=JSON.parse(JSON.stringify(d));m.aplicaSave(S&&S.migra?S.migra(c):c);return [V().l.map(r=>[r.nome,r.jeito,r.volta]),G.donos.fugidos,G.donos.volta]}"); ok(len(r[0]) == 2 and ['Riscado', 'raiva', 4] in r[0] and r[1] is None and r[2] is None, f'quem tinha fugido no save antigo vira ficha aqui {r}')

    if 'save' in PARTES:
        r = e("()=>{no();chega({arma:{id:'espada',rar:1},minha:true,leva:[{id:'botas'}],cunhas:5});roda(3);const s=JSON.stringify(m.dadosSave());m.aplicaSave(JSON.parse(s));const r=V().l[0];const a=[r.nome,r.arma,r.leva.length,r.cunhas,V().visita,r.volta-G.dia,M.oculto];const t=JSON.stringify(G.riv);m.aplicaSave(JSON.parse(JSON.stringify(m.dadosSave())));return [a,t===JSON.stringify(G.riv)]}"); ok(r[0][4] is None and r[0][5] == 1 and r[0][2] == 1 and r[0][6] and r[1], f'salvar no meio do encontro: ele recomeça amanhã, com tudo {r}')
        r = e("()=>{no();chega({arma:{id:'espada'},minha:true,leva:[{id:'botas'}],cunhas:5});cola();m.derruba(M,eu);const s=JSON.stringify(m.dadosSave());m.aplicaSave(JSON.parse(s));return [G.noChao.map(c=>c.id),V().l.length,M.oculto]}"); ok({'espada', 'botas'} <= set(r[0]) and r[1] == 1, f'salvar com ele no chão sem revistar: as coisas estão na areia, e ele vive {r}')
        r = e("()=>{no();const v={};for(const t of ['virou','cresceu','correu','caiu','sumiu','preso','ajudou']){V().novas=[{d:G.dia,tipo:t,nome:'Galdino Navalha',como:'costas',n:2,origem:'bandido'}];v[t]=Rv.boato()}V().novas[0].d=-20;return [v,Rv.boato()]}"); ok(all(r[0].values()) and r[1] is None, f'o bar conta, e depois esquece {list(r[0].values())[0]}')

    if 'tela' in PARTES:   # com o controle: chegar, falar, escolher
        fotos = os.environ.get('FOTOS', '')
        for nome, modo in (('briga', None), ('rende', 'rende'), ('trato', 'trato')):
            e("k=>{no();chega({minha:true,arma:{id:'espada'},leva:[{id:'botas'}]});cola();if(k){pede(k);roda(.6)}camera()}", modo); pg.wait_for_timeout(2500); e("()=>{camera();m.desenha()}")
            if fotos: pg.screenshot(path=fotos + f'/rival_{nome}.png')
            if modo: e("()=>{m.usa(m.interativos().find(o=>o.usa==='rival'));le()}"); pg.wait_for_timeout(300); fotos and pg.screenshot(path=fotos + f'/rival_{nome}_menu.png'); ok(e("op().length") >= 5, f'{nome}: o menu abre')
            e("limpa()")

    if 'jogo' in PARTES:   # sem atalho: apanha parado, os dias passam, ele volta por conta própria e os três brigam
        r = e("""()=>{no();for(const k of [j,z])k.oculto=true,k.preso=true;m.guarda(eu.corpo.grade,'sabre',1);const b=m.bandidos[1];Object.assign(b,{oculto:false,caido:false,x:eu.x+200,y:eu.y,casa:{x:eu.x+200,y:eu.y},ia:'luta',viu:1.4,irritado:true,vida:1,vidaMax:9});G.riv.ja=1;
          let q=0;for(let i=0;i<60*90&&!V().l.length;i++){m.passo(1/60);if(G.evento)q=1;eu.need.sede=eu.need.fome=eu.need.sono=.2}const r=V().l[0];return [q,r&&[r.nome,r.como,r.volta-G.dia],eu.caido,Math.round(eu.vida*10)/10]}""")
        ok(r[0] and r[1], f'apanhou de verdade, e quem bateu ganhou nome {r}')
        r = e("""()=>{const f=V().l[0];G.dia=f.volta;G.amanheceu=G.dia;G.min=10*60;eu.furtivo=0;V().prox=0;for(const b of m.bandidos)if(!Rv.trio.includes(b))b.oculto=true;Object.assign(eu,{x:14000,y:11000,vida:1});for(const [k,d] of [[j,-60],[z,60]])Object.assign(k,{oculto:false,preso:false,modo:'segue',x:eu.x+d,y:eu.y+40,vida:1,caido:false});
          let veio=0,luta=0,fim=0,i=0;const falas=new Set();for(;i<60*420;i++){camera();G.min=Math.min(G.min,17*60);eu.vida=1;eu.ifr=1;for(const k of [eu,j,z])k.need={fome:.1,sede:.1,sono:.1};m.passo(1/60);if(!veio&&V().visita)veio=i/60;if(M.ia==='luta'&&j.caido&&z.caido)M.vida-=.0005;if(!luta&&M.ia==='luta')luta=i/60;for(const o of G.baloes||[])if(o.p===M)falas.add(o.txt);if(M.rendido||M.caido&&luta||V().visita&&V().visita.fugiu){fim=i/60;break}}
          return [Math.round(veio),Math.round(luta),Math.round(fim),M.rendido?'rendeu':M.caido?'caiu':V().visita&&V().visita.fugiu?'fugiu':'nada',[...falas],Math.round(M.vida*100)/100]}""")
        ok(r[0] and r[1] and r[3] != 'nada' and len(r[4]) > 1, f'ele aparece sozinho, fala, briga com os companheiros e o encontro tem um fim {r}')

    ok(not erros, f'zero erros no console {erros[:3]}')
    b.close()
print('FALHAS:', falhas)
sys.exit(falhas > 0)
