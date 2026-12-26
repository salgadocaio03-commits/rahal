"""O Joca no Covil do pedágio e os dois companheiros ao mesmo tempo (o Sarko é `joca`, o Joca é `joca2`).
    python3 teste_dois.py [http://localhost:8000] [preso soltar juntos menu save desenho]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http')] or ['preso', 'soltar', 'juntos', 'menu', 'save', 'desenho', 'loja', 'quadro', 'balcao', 'cabe']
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
    pg.wait_for_function('window.__mvp', timeout=20000)
    e = pg.evaluate
    e("""()=>{const m=__mvp; m.pausaTeste=true; window.d0=JSON.stringify(m.dadosSave());
      Object.assign(window,{m,G:m.G,eu:m.eu,j:m.joca,z:m.joca2,cv:m.LUGAR.covil,jz:m.joca2.jaula,A:m.LUGAR.acampamento,brasa:m.bandidos[3],vigia:m.bandidos.find(b=>b.vigia)});
      window.novo=(h=11,d=JSON.parse(d0))=>{m.aplicaSave(d);G.modo='jogo';G.min=h*60;G.dia=3;G.torm=0;G.menu=null;G.evento=null;m.fechaFala();for(const i of ['inicio','abertura']){const x=document.getElementById(i);if(x)x.classList.remove('on')}
        for(const f of m.FERAS) if(f!==m.CAO) f.oculto=true; eu.corpo.eq.arma1=m.novoItem('lanca');};
      window.roda=(s,cada)=>{for(let i=0;i<s*60;i++){eu.vida=1;eu.sangra=0;eu.need={fome:.1,sede:.1,sono:.1};if(cada&&cada(i/60)===false)break;m.passo(1/60);if(G.fala)m.fechaFala();}};
      window.poe=(x,y)=>Object.assign(eu,{x,y,vx:0,vy:0,sub:false,estado:'livre',acao:null,caido:false,agachado:false,fol:1});
      window.covil=()=>m.bandidos.filter(b=>b.grupo==='covil');window.dupla=(x=33000,y=30500)=>{poe(x,y);for(const b of m.bandidos)b.oculto=true;for(const [o,k] of [[j,-60],[z,60]]){Object.assign(o,{preso:false,modo:'segue',agachado:false,x:x+k,y,sub:false,need:{fome:.1,sede:.1,sono:.1}})}};
      window.bando=()=>m.bandidos.filter(b=>b.n<4||b.acamp);}""")

    FORA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests', 'out', 'mvp'); os.makedirs(FORA, exist_ok=True)

    if 'preso' in PARTES:
        e("novo()"); r = e("[z.nome,z.preso,Math.round(Math.hypot(z.x-cv.x,z.y-cv.y)),Math.round(Math.hypot(z.x-3600,z.y-4600)),Math.round(Math.hypot(j.x-3600,j.y-4600)),jz.usa]")
        ok(r[0] == 'Joca' and r[1] and r[2] < 400 and r[3] > 45000 and r[3] > r[4] * 5 and r[5] == 'jaula', 'o Joca está preso no Covil, bem mais longe do começo que o Sarko %s' % r)
        e("novo(14);covil().forEach(b=>b.oculto=true);poe(jz.x+200,jz.y+80);G.baloes=[]"); r = e("(()=>{const v=new Set();roda(40,()=>{for(const o of G.baloes||[])if(o.p===z)v.add(o.txt)});return [...v]})()"); ok(len(r) >= 1, 'quem passa perto ouve ele chamar %s' % r)
        ok(e("(()=>{const l=new Set();for(let i=0;i<60;i++){const x=m.EMB.boato();if(x)l.add(x[0])}return [...l].some(t=>t.includes('carregador'))})()"), 'e há boato de um carregador levado na estrada do sul')
        r = e("(()=>{poe(jz.x,jz.y+60);const q=m.interativos().filter(c=>c.usa==='jaula'&&Math.hypot(c.x-eu.x,c.y-eu.y)<200);return [q.length,q[0]===jz]})()"); ok(r == [1, True], 'a jaula dele pode ser mexida %s' % r)
        ok(e("(()=>{roda(1);return !m.soltos0&&z.preso&&j.preso&&!m.dadosSave().joca2.eq.x})()"), 'e nada disso solta ninguém sozinho')

    if 'loja' in PARTES:   # 25/12/2026: no balcão, L3 (ou C) troca de mochila e vende o que está com eles
        e("()=>{novo();dupla();window.PAD={on:false,b:new Set()};navigator.getGamepads=()=>PAD.on?[{connected:true,mapping:'standard',id:'Xbox',index:0,axes:[0,0,0,0],buttons:Array.from({length:17},(_,i)=>({pressed:PAD.b.has(i),value:PAD.b.has(i)?1:0}))}]:[];for(const o of [eu,j,z])o.corpo.grade.l.length=0;m.guarda(j.corpo.grade,'faca',1);m.guarda(j.corpo.grade,'couro',4);m.guarda(z.corpo.grade,'couro',2);m.abasteceLojas();eu.corpo.cunhas=50;m.abreLoja('bento');window.lj=m.PN.loja;PAD.on=true;m.pausaTeste=false}"); pg.wait_for_timeout(500)
        Q3 = "new Promise(r=>{let n=0;const f=()=>++n>3?r():requestAnimationFrame(f);f()})"   # três quadros do jogo, demore o que demorar
        def bt(n): e("n=>PAD.b.add(n)", n); pg.wait_for_timeout(60); e(Q3); e("n=>PAD.b.delete(n)", n); pg.wait_for_timeout(150); e(Q3)
        S = "[m.PN.quem,m.PN.loja===lj,eu.corpo.cunhas,lj.cunhas,j.corpo.grade.l.map(x=>x.it.id+x.it.q).join(),z.corpo.grade.l.map(x=>x.it.id+x.it.q).join(),eu.corpo.grade.l.map(x=>x.it.id).join()]"
        e(Q3); a = e(S); bt(10); b1 = e(S); pg.screenshot(path=os.path.join(FORA, 'dois_loja.png')); ok(a[0] == 'eu' and a[1] and b1[0] == 'joca' and b1[1], f'L3 no balcão mostra a mochila do Sarko, com a loja ainda ao lado {b1}')
        bt(2); c = e(S); ok('faca' not in c[4] and c[2] > b1[2] and c[2] - b1[2] == b1[3] - c[3], f'X vende direto da mochila dele, e as cunhas vão para a sua bolsa {c}')
        bt(10); d = e(S); ok(d[0] == 'joca2' and d[1], 'L3 de novo: o Joca'); bt(10); d = e(S); ok(d[0] == 'eu' and d[1], 'e de novo: você, com a loja aberta')
        r = e("()=>{const g=lj.grade.l,it=m.novoItem('atadura')||0;return g.length>0}"); bt(10); n0 = e(S); r = e("()=>{eu.corpo.cunhas=900;const e0=lj.grade.l.find(x=>x.it.id==='faca')||lj.grade.l[0];m.PN.cur={area:'loja',x:e0.x,y:e0.y};window.cp=e0.it.id;return [cp,eu.corpo.grade.l.length]}"); bt(2); d = e(S); ok(r[0] in d[4] and d[2] < 900 and r[0] not in d[6], f'comprar com a mochila dele aberta põe a peça com ele {r[0]} {d[4]}')
        e("()=>{z.x+=5000;j.x+=5000}"); pg.wait_for_timeout(350); d = e(S); ok(d[0] == 'eu' and d[1], 'se ele fica longe, volta para a sua mochila, sem fechar a loja'); bt(10); ok(e(S)[0] == 'eu', 'e L3 não abre a de quem está longe')
        bt(1); r = e("[m.PN.aberto,m.PN.loja]"); e("m.G.modo='jogo'"); ok(r == [False, None], 'B fecha tudo'); e("m.abrePainel('inventario')"); pg.wait_for_timeout(200); ok(e("m.PN.loja") is None, 'e a mochila aberta depois não mostra a loja')
        # o baú da casa, do mesmo jeito; no teclado também (C)
        e("()=>{m.fechaPainel();m.pausaTeste=true;novo();dupla();for(const o of [eu,j,z])o.corpo.grade.l.length=0;m.guarda(j.corpo.grade,'couro',4);window.B=G.bau;B.l.length=0;m.guarda(B,'cunha',30);window.mis=Object.keys(m.ITENS).find(k=>m.ITENS[k].tipo==='missao');m.usa({usa:'bauCasa',x:eu.x,y:eu.y});PAD.on=false;m.pausaTeste=false}"); pg.wait_for_timeout(500)
        Q = "[m.PN.quem,!!m.PN.loja&&m.PN.loja.grade===B,B.l.map(x=>x.it.id+x.it.q).join(),j.corpo.grade.l.map(x=>x.it.id+x.it.q).join(),eu.corpo.cunhas]"
        pg.keyboard.press('KeyC'); pg.wait_for_timeout(250); a = e(Q); pg.keyboard.press('KeyU'); pg.wait_for_timeout(250); b1 = e(Q); ok(a[:2] == ['joca', True] and 'couro4' in b1[2] and b1[3] == '', f'no baú, C mostra a mochila do Sarko e U guarda direto dela {a} {b1}')
        e("()=>{const q=B.l.find(x=>x.it.id==='couro');m.PN.cur={area:'loja',x:q.x,y:q.y}}"); pg.keyboard.press('KeyU'); pg.wait_for_timeout(250); c = e(Q); e("()=>{const q=B.l.find(x=>x.it.id==='cunha');m.PN.cur={area:'loja',x:q.x,y:q.y}}"); pg.keyboard.press('KeyU'); pg.wait_for_timeout(250); d = e(Q); ok(c[3] == 'couro4' and d[2] == '' and d[3] == 'couro4' and d[4] == 30, f'tirar vai para a mochila dele; as cunhas vêm para a sua {c} {d}')
        e("()=>{m.guarda(B,mis,1);const q=B.l[0];m.PN.cur={area:'loja',x:q.x,y:q.y}}"); pg.keyboard.press('KeyU'); pg.wait_for_timeout(250); d = e(Q); ok(d[3] == 'couro4' and d[2] != '', 'o que é importante não vai parar na mochila dele')
        pg.click('#painelAbas button[data-quem="joca2"]'); pg.wait_for_timeout(200); d = e(Q); ok(d[:2] == ['joca2', True], 'e o clique no nome também troca'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200); ok(e("[m.PN.aberto,m.PN.loja]") == [False, None], 'Esc fecha')
        e("()=>{m.fechaPainel&&m.fechaPainel();PAD.on=false;m.pausaTeste=true}")

    if 'soltar' in PARTES:
        e("novo(14);covil().forEach(b=>{b.oculto=true;b.caido=true});poe(jz.x,jz.y+60);m.guarda(eu.corpo.grade,'picareta',1);m.usa(jz);roda(4)"); r = e("[z.preso,j.preso,jz.usa,z.modo,G.rep.guilda>0]"); ok(r == [False, True, None, 'segue', True], 'com o Covil vazio, a picareta abre a jaula certa (o Sarko continua preso) %s' % r)
        e("novo(14);poe(jz.x-150,jz.y+140);roda(1.5)"); r = e("[covil().some(b=>b.ia==='luta'),z.preso]"); ok(r == [True, True], 'de dia, o Covil ataca quem não conhece')
        r = e("""()=>{novo(14);G.rep.bandidos=.4;poe(jz.x,jz.y+60);roda(1);eu.corpo.cunhas=0;m.guarda(eu.corpo.grade,'cunha',300);const c0=eu.corpo.cunhas;m.usa(jz);return [covil().some(b=>b.ia==='luta'),!!G.fala,G.fala&&G.fala.quem,c0]}"""); ok(not r[0] and r[1] and r[2] == 'Cascalho', 'conhecido do bando entra, e a jaula é assunto do Cascalho %s' % r)
        pg.screenshot(path=os.path.join(FORA, 'dois_resgate.png'))
        r = e("""()=>{for(let i=0;i<40&&!(G.menu&&G.menu.opcoes);i++){m.proximaFala?m.proximaFala():0;m.passo(1/60)}return !!G.menu}""")
        if not r:
            for _ in range(8):
                e("m.pausaTeste=false"); pg.keyboard.press('KeyE'); pg.wait_for_timeout(250)
                if e("!!G.menu"): break
            e("m.pausaTeste=true")
        r = e("(()=>{const l=G.menu.opcoes.map(o=>o.txt),c0=eu.corpo.cunhas,o=G.menu.opcoes[0];const n=G.menu;m.fechaMenu&&m.fechaMenu();o.f();roda(1);return [l,c0-eu.corpo.cunhas,z.preso,covil().some(b=>b.ia==='luta')]})()"); ok(r[1] == 180 and not r[2] and not r[3], 'pagando o resgate ele sai e ninguém briga %s' % r)
        r = e("""()=>{novo(2.5);poe(cv.x-3000,cv.y);roda(40);const d=covil().filter(b=>b.dorme).length;poe(jz.x,jz.y+60);eu.agachado=true;m.guarda(eu.corpo.grade,'gazuas',9);const R0=Math.random;for(let k=0;k<12&&z.preso;k++){m.usa(jz);roda(3)}return [d,z.preso,covil().filter(b=>b.ia==='luta').length]}"""); ok(not r[1], 'de noite, agachado, com a gazua %s' % r)

    if 'juntos' in PARTES:
        e("novo();dupla()"); r = e("""()=>{roda(1);const x=eu.x;let perto=1e9;roda(12,()=>{eu.x+=98/60;eu.anda=true;eu.estado='livre'});return [Math.round(Math.hypot(j.x-eu.x,j.y-eu.y)),Math.round(Math.hypot(z.x-eu.x,z.y-eu.y)),Math.round(Math.hypot(z.x-j.x,z.y-j.y)),m.COM.equipe().length]}"""); ok(r[0] < 320 and r[1] < 320 and r[2] > 30 and r[3] == 2, 'os dois seguem você, cada um no seu canto %s' % r)
        r = e("""()=>{roda(.2);const a=eu.corpo.ajuda;j.modo='espera';roda(.2);const b=eu.corpo.ajuda;j.modo='segue';roda(.2);m.guarda(eu.corpo.grade,'ferro',40);m.guarda(eu.corpo.grade,'ferro',40);roda(.2);const s=[j,z].map(o=>Math.round(m.COM.segura?m.COM.segura(o):-1));return [a,b,m.COM.peso(j)>0,s]}"""); ok(r[0] > r[1] > 0, 'cada um ajuda com um tanto do peso %s' % r)
        r = e("""()=>{novo();dupla();z.need.sede=.99999;roda(1);return [z.caido,j.caido]}"""); ok(r == [True, False], 'a sede de um não é a do outro %s' % r)
        r = e("""()=>{novo();dupla();m.HAB.treinaDele(z,'forca',2);m.FER.machuca(j,'pernas',.7);return [m.HAB.nivelDele(z,'forca')>1,m.HAB.nivelDele(j,'forca'),(z.ferida.pernas||0)<.1,m.HAB.outros().map(o=>o.nome)]}"""); ok(r[0] and r[1] == 1 and r[2] and r[3][:2] == ['Sarko', 'Joca'], 'treino e ferida são de cada um %s' % r)
        r = e("""()=>{novo();dupla();const f=o=>{G.min=23*60;o.corpo.eq.tronco=m.novoItem('camisaCarga');return o.J.ritmo()};return [f(j),f(z)]}"""); ok(r[1] == 1 and r[0] < 1, 'a noite fria só pesa no Escamado %s' % r)
        r = e("""()=>{novo();dupla();const b=m.bandidos[0];Object.assign(b,{oculto:false,caido:false,ia:'luta',viu:1.4,x:eu.x+160,y:eu.y,vida:1,vidaMax:6,dorme:false,acordado:true});for(const o of [j,z])o.corpo.eq.arma1=m.novoItem('espada');const g=new Set();roda(14,()=>{b.ia='luta';b.viu=1.4;for(const o of [j,z])if(o.estado==='golpe')g.add(o.nome);return !b.caido});return [[...g],b.caido||b.vida<1]}"""); ok(len(r[0]) == 2 and r[1], 'os dois brigam do seu lado %s' % r)
        r = e("""()=>{novo();dupla();G.baloes=[];G.balao=null;const v=new Set();for(let k=0;k<40;k++){G.t+=20;G.balao=null;m.joca_diz('luta');if(G.balao)v.add(G.balao.p.nome)}return [...v]}"""); ok(len(r) == 2, 'os dois comentam %s' % r)

    if 'menu' in PARTES:
        e("novo();dupla();roda(.5);m.pausaTeste=false"); t = lambda k: (pg.keyboard.press(k), pg.wait_for_timeout(300)); quem = lambda: e("m.PN.quem")
        t('Tab'); e("document.querySelector('#painelAbas [data-aba=inventario]').click()"); v = [quem()]
        for _ in range(3): t('KeyC'); v.append(quem())
        ok(v == ['eu', 'joca', 'joca2', 'eu'], 'o botão roda entre você, o Sarko e o Joca %s' % v)
        r = e("[...document.querySelectorAll('#painelAbas [data-quem]')].map(b=>b.textContent)"); ok(r == ['Você', 'Sarko', 'Joca'], 'e os três nomes aparecem %s' % r)
        pg.click('#painelAbas [data-quem=joca2]'); pg.wait_for_timeout(300); ok(quem() == 'joca2' and 'Mochila do Joca' in e("document.getElementById('painel').textContent"), 'clicar no Joca abre a mochila dele'); pg.screenshot(path=os.path.join(FORA, 'dois_menu.png'))
        e("m.PN.aba='personagem'"); t('KeyC'); t('KeyC'); t('KeyC'); pg.wait_for_timeout(1500); pg.screenshot(path=os.path.join(FORA, 'dois_boneco.png'))
        t('Escape'); e("z.x+=4000"); t('Tab'); t('KeyC'); a = quem(); t('KeyC'); ok(a == 'joca' and quem() == 'eu', 'quem ficou longe é pulado (%s, %s)' % (a, quem())); t('Escape'); e("z.x=eu.x+60;z.y=eu.y")
        t('KeyO'); r = e("G.menu&&G.menu.opcoes.map(o=>o.txt)"); ok(r and r[:3] == ['Sarko', 'Joca', 'Todos'], 'as ordens valem para cada um %s' % r); t('Escape'); e("m.pausaTeste=true")

    if 'save' in PARTES:
        r = e("""()=>{novo();dupla();m.guarda(z.corpo.grade,'ferro',3);m.guarda(j.corpo.grade,'sal',2);z.corpo.eq.arma1=m.novoItem('espada');z.modo='espera';z.need.fome=.4;G.hab.gente.joca2={forca:6};const d=JSON.parse(JSON.stringify(m.dadosSave()));novo();const antes=z.preso;novo(11,d);
          return [d.v||m.SAVE.SAVE_V,antes,z.preso,z.modo,m.conta(z.corpo.grade,'ferro'),m.conta(j.corpo.grade,'sal'),m.conta(z.corpo.grade,'sal'),z.corpo.eq.arma1&&z.corpo.eq.arma1.id,+z.need.fome.toFixed(2),m.HAB.nivelDele(z,'forca'),jz.usa]}""")
        ok(r == [30, True, False, 'espera', 3, 2, 0, 'espada', 0.4, 6, None], 'guarda e volta igual, cada um com as suas coisas %s' % r)
        r = e("""()=>{novo();dupla();const d=JSON.parse(JSON.stringify(m.dadosSave()));d.v=24;delete d.joca2;const c=m.SAVE.converte(d);novo(11,c);return [c.v,j.preso,z.preso,jz.usa]}"""); ok(r == [30, False, True, 'jaula'], 'save de antes: o Sarko segue com você e o Joca está preso no Covil %s' % r)

    if 'desenho' in PARTES:
        e("novo(12);dupla()"); certo = True
        try: pg.wait_for_function("(()=>{m.passo(1/60);m.desenha();const s=m.HEROI.estado();return s.chegouJoca&&s.chegouJoca2&&s.chegou})()", timeout=30000)
        except Exception: certo = False
        ok(certo, 'os dois chegam desenhados, cada um com o corpo dele'); r = e("(()=>{for(const [o,k,d] of [[j,-90,0],[z,90,0]])Object.assign(o,{x:eu.x+k,y:eu.y+10,dir:d,ang:0,modo:'espera'});m.desenha();return m.HEROI.estado().camadas})()"); ok('joca_base' in r and 'sarko_base' in r and 'andarilho_calca' in r and 'escamado_calca' in r, 'a roupa segue a raça de cada um')
        pg.screenshot(path=os.path.join(FORA, 'dois_juntos.png'))
        try: pg.wait_for_function("(()=>{for(const o of [j,z]){m.FER.zera(o);m.FER.machuca(o,'pernas',.7)}m.passo(1/60);m.desenha();const c=m.HEROI.estado().camadas;return c.includes('joca_base_manca')&&c.includes('sarko_base_manca')})()", timeout=30000); certo = True
        except Exception: certo = False
        ok(certo, 'machucados, os dois mancam com o corpo certo'); e("for(const o of [j,z])m.FER.zera(o)")
        e("novo(12);poe(jz.x+150,jz.y+110);covil().forEach(b=>b.oculto=true)")
        for _ in range(12): e("roda(.2);m.desenha()"); pg.wait_for_timeout(250)
        pg.screenshot(path=os.path.join(FORA, 'dois_jaula.png'))

    if 'quadro' in PARTES:   # 25/12/2026: embaixo do Corpo, como a proteção e o dano ficam com o item do cursor
        e("()=>{novo();dupla();for(const o of [eu,j,z])o.corpo.grade.l.length=0;eu.corpo.cunhas=900;for(const k of ['cabeca','tronco','pernas','pes','arma1','arma2'])for(const o of [eu,j])o.corpo.eq[k]=null;j.corpo.eq.pes=m.novoItem(Object.entries(m.ITENS).filter(([k,d])=>d.slot==='pes').sort((a,b)=>b[1].def-a[1].def)[0][0]);j.corpo.eq.arma1=m.novoItem('lanca');window.lj=G.lojas.iris;lj.grade.l.length=0;window.poeNa=(id,x)=>{const it=typeof id==='string'?m.novoItem(id):id;lj.grade.l.push({it,x,y:0});return it};window.R=Object.entries(m.ITENS).filter(([k,d])=>d.slot==='tronco'&&d.def>=.15&&d.def<.35)[0][0];window.P0=Object.entries(m.ITENS).filter(([k,d])=>d.slot==='pes'&&d.def<=.03)[0][0];window.Q=poeNa(R,0);poeNa(P0,2);poeNa('espada',4);poeNa(Object.keys(m.ITENS).filter(k=>m.ITENS[k].slot==='mochila'&&m.ITENS[k].carga).sort((a,b)=>m.ITENS[b].carga-m.ITENS[a].carga)[0],5);m.abreLoja('iris');m.pausaTeste=false}"); pg.wait_for_timeout(500)
        L = "Object.fromEntries([...document.querySelectorAll('.quadroLuta .ql')].map(p=>[p.children[0].textContent,[p.children[2].textContent,p.querySelector('.melhor')?'melhor':p.querySelector('.pior')?'pior':'']]))"
        def rato(area, x, y=0): pg.mouse.move(3, 3); q = pg.locator(f'#painelCorpo .cel[data-area="{area}"][data-x="{x}"][data-y="{y}"]').bounding_box(); pg.mouse.move(q['x'] + q['width'] / 2, q['y'] + q['height'] / 2); pg.wait_for_timeout(200); return e(L)
        esp = e("Math.round(m.ITENS[R].def*100)")
        r = rato('loja', 0); ok(r['Tronco'] == [f'0% → {esp}%', 'melhor'] and '→' not in r['Pernas'][0], f'uma peça de tronco mostra quanto a proteção sobe, só no tronco {r}'); pg.screenshot(path=os.path.join(FORA, 'dois_quadro.png'))
        r = rato('loja', 4); ok('→' in r['Dano'][0] and r['Dano'][1] == 'melhor' and '→' not in r['Tronco'][0], f'uma arma mostra o dano {r["Dano"]}')
        r = rato('loja', 5); ok('Carga' in r and 'kg' in r['Carga'][0], f'uma mochila mostra a carga {r.get("Carga")}')
        r = rato('loja', 7, 6); ok(not any('→' in v[0] for v in r.values()) and r['Pernas'][0] == 'nenhuma', f'sem item no cursor, só o que você tem agora {r}')
        e("()=>{Q.gasto=1}"); r = rato('loja', 0); g = int(r['Tronco'][0].split('→ ')[1][:-1]); ok(g < esp, f'peça em farrapos promete menos {r["Tronco"]} (nova: {esp}%)'); e("()=>{Q.gasto=0}")
        pg.keyboard.press('KeyC'); pg.wait_for_timeout(200); r = rato('loja', 2); ok(r['Pés'][1] == 'pior', f'com o Sarko aberto compara com o que ELE veste, e o que piora fica vermelho {r["Pés"]}'); r = rato('loja', 4); ok(not r['Dano'][0].startswith('6 '), f'e com a arma dele {r["Dano"]}'); pg.screenshot(path=os.path.join(FORA, 'dois_quadro_sarko.png'))
        for w, h in ((1920, 937), (1366, 768), (1280, 720)):
            pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(200); rato('loja', 0); r = e("(()=>{const c=document.getElementById('painelCorpo'),q=document.querySelector('.quadroLuta').getBoundingClientRect(),b=c.getBoundingClientRect();return [Math.round(b.bottom-q.bottom),Math.round(q.height),[...document.querySelectorAll('.ql')].every(p=>p.scrollWidth<=p.clientWidth+1)]})()"); ok(r[0] >= 0 and r[2], f'em {w}×{h} o quadro cabe inteiro na tela {r}'); pg.screenshot(path=os.path.join(FORA, f'dois_quadro_{w}.png'))
        pg.set_viewport_size({'width': 1920, 'height': 1080}); pg.mouse.move(3, 3)
        e("()=>{window.PAD={on:true,b:new Set()};navigator.getGamepads=()=>[{connected:true,mapping:'standard',id:'Xbox',index:0,axes:[0,0,0,0],buttons:Array.from({length:17},(_,i)=>({pressed:PAD.b.has(i),value:PAD.b.has(i)?1:0}))}];m.PN.cur={area:'loja',x:1,y:0}}"); pg.wait_for_timeout(250)
        e("PAD.b.add(15)"); pg.wait_for_timeout(110); e("PAD.b.delete(15)"); pg.wait_for_timeout(250); r = e(L); ok(e("m.PN.cur.x") == 2 and '→' in r['Pés'][0] and '→' not in r['Tronco'][0], f'no controle, o quadro acompanha o cursor {r}')
        pg.keyboard.press('Escape')

    if 'balcao' in PARTES:   # 25/12/2026: o símbolo da facção no balcão e se ali compram contrabando
        e("()=>{novo();eu.corpo.grade.l.length=0;eu.corpo.cunhas=500;m.guarda(eu.corpo.grade,'erva',2);m.guarda(eu.corpo.grade,'trapos',2)}")
        def balcao(q): return e("""q=>{if(m.PN.aberto)m.fechaPainel();m.abreLoja(q);const f=document.querySelector('.faccao'),i=f&&f.querySelector('img');return f?[f.querySelector('b').textContent,i?i.getAttribute('src').replace(/.*simbolo_|\\.jpg.*/g,''):'',f.querySelector('span').textContent.includes('Não')?0:1,document.querySelectorAll('.item.recusa').length]:null}""", q)
        r = {q: balcao(q) for q in e("Object.keys(m.G.lojas)")}
        ok(all(r.values()) and all((v[2] == 0) == (v[3] == 1) for v in r.values()), f'toda loja diz de quem é e se compra contrabando; onde não compram, a erva fica marcada {r}')
        ok(r['tonha'][:3] == ['Cidades livres', 'cidades_livres', 0] and r['lua'][:3] == ['Bandidos', 'bandidos', 1] and r['ferrugem'][1:3] == ['ferrugem', 1] and r['quartel'][1:3] == ['ferrugem', 0] and r['perolino'][1] == 'imperio', 'cada uma com o seu símbolo')
        for q in ('tonha', 'lua'):
            balcao(q); pg.mouse.move(3, 3); g = e("(()=>{const q=eu.corpo.grade.l.find(x=>x.it.id==='erva');return [q.x,q.y]})()"); c = pg.locator(f'#painelCorpo .cel[data-area="bolsa"][data-x="{g[0]}"][data-y="{g[1]}"]').bounding_box(); pg.mouse.move(c['x'] + 9, c['y'] + 9); pg.wait_for_timeout(200)
            t = e("document.querySelector('.det').textContent"); n = e("eu.corpo.cunhas"); pg.mouse.click(c['x'] + 9, c['y'] + 9, button='right'); pg.wait_for_timeout(150); v = e("eu.corpo.cunhas") > n
            ok(('Aqui não compram' in t) != v and ('Aqui compram' in t) == v, f'{q}: o que a ficha diz é o que acontece (vendeu: {v})'); pg.screenshot(path=os.path.join(FORA, f'balcao_{q}.png'))
        ok(e("()=>{m.fechaPainel();m.abrePainel(m.ctxPainel||m.PN.ctx,'inventario',{nome:'Baú',grade:m.G.bau,bau:true});const r=!document.querySelector('.faccao')&&!document.querySelector('.recusa');m.fechaPainel();return r}"), 'no baú não aparece símbolo nenhum')
    if 'cabe' in PARTES:   # 25/12/2026: a ficha inteira na tela, sem rolar
        for w, h in ((1920, 924), (1920, 1080), (1366, 657), (1280, 720)):
            pg.set_viewport_size({'width': w, 'height': h}); e("()=>{novo();dupla();m.CAO.dono=true;if(m.PN.aberto)m.fechaPainel();m.abreLoja('tonha')}")
            r = e("""()=>['personagem','inventario','treino','controles'].map(a=>{m.PN.aba=a;m.redesenhaPainel();const c=document.getElementById('painelCorpo');return [a,c.scrollHeight<=c.clientHeight+2&&c.scrollWidth<=c.clientWidth+2,c.style.zoom]})"""); e("m.fechaPainel()")
            ok(all(x[1] for x in r), f'{w}x{h}: nenhuma ficha precisa rolar {r}')
        pg.set_viewport_size({'width': 1280, 'height': 720})
    ok(not erros, 'nenhum erro no console %s' % erros[:4])
    print('FALHAS:', falhas)
    b.close()
sys.exit(bool(falhas))
