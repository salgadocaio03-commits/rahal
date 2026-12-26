"""O segredo do mundo em pedaços: falas, papéis, marcas no cenário, o rádio do ônibus e "o que me contaram" (segredo.js).
    python3 teste_segredo.py [http://localhost:8000] [textos marcas radio mundo papeis consertos save]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:' + next((a for a in A if a.isdigit()), '8000'))
TODAS = ['textos', 'marcas', 'radio', 'mundo', 'papeis', 'consertos', 'save']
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
      window.balões=s=>{const v=[];const vi=new Set();roda(s,()=>{for(const o of G.baloes||[])if(o.vivo&&!vi.has(o)){vi.add(o);v.push([o.p.nosso||o.p.nome,o.txt])}});return v};
      window.le=()=>{const l=[];for(let i=0;i<20&&G.fala;i++){const f=G.fala;l.push(...f.linhas);m.fechaFala();if(f.depois)f.depois()}return l};
      window.op=()=>G.menu?G.menu.opcoes.map(o=>o.txt):[];window.escolhe=t=>{const o=G.menu.opcoes.find(o=>o.txt.includes(t));if(!o)throw 'sem '+t+': '+op();m.fechaMenu();o.f()};}""")


    e("()=>{window.S=m.SEG;window.vai=id=>{const c=m.M.terras.todas.concat(m.M.coisas).find(c=>c.usa==='sinal'&&c.sinal===id);Object.assign(eu,{x:c.x,y:c.y+12});m.M.terras.perto(eu.x,eu.y,m.M.coisas);return c}}")
    if 'textos' in PARTES:
        r = e(r"""async()=>{const V=[...document.scripts].map(s=>s.src).join().match(/v=\d+/)[0],T=await import('./segredo.js?'+V),F=await import('./conversas.js?'+V);novo();
          const src=(await Promise.all(['jogo','povo','conversas','segredo','verde','cobre','vilapedra'].map(n=>fetch(n+'.js').then(r=>r.text())))).map((t,i)=>i===3?t.slice(0,t.indexOf('export const OUVIDO'))+t.slice(t.indexOf('export function criaSegredo')):t).join('\n').replace(/\\'/g,"'");
          const falta=T.OUVIDO.filter(o=>!src.includes(o[2])).map(o=>o[2]),pag=T.OUVIDO.filter(o=>!m.PAGINAS.some(p=>p.id===o[0])).map(o=>o[0]);
          const semFala=Object.keys(T.FALAS).filter(k=>!m.PROSA[k]||m.PROSA[k].at(-1)!==T.FALAS[k]);const b=m.BOATOS.map(f=>f()[0]);const ix=T.PARES.map(l=>b.indexOf(l[0]));
          const cont={};for(const o of T.OUVIDO)cont[o[0]]=(cont[o[0]]||0)+1;return [falta,pag,semFala,ix,cont]}""")
        ok(not r[0], f'todo trecho anotado existe mesmo numa fala {r[0]}'); ok(not r[1] and not r[2], f'as 12 falas entraram e toda página existe {r[1:3]}')
        ok(min(r[3]) >= 0 and r[3][2] - r[3][0] > 3 and r[3][3] - r[3][1] > 3, f'os boatos em par saem longe um do outro {r[3]}'); ok(sum(v >= 2 for v in r[4].values()) >= 9, f'várias páginas têm mais de uma versão {r[4]}')

    if 'marcas' in PARTES:
        for k in ('pregos', 'caderneta', 'muro', 'janela', 'camas', 'chamada', 'garrafa', 'riscado', 'radio'):
            r = e("k=>{novo(5.9);const c=vai(k);const a=m.interativos().some(o=>o.sinal===k);const x=eu.x,y=eu.y;m.empurra(eu);const mexeu=Math.round(Math.hypot(eu.x-x,eu.y-y));const p=m.pertoDe();const acha=p&&p.sinal;m.usa(c);const l=le();return [a,mexeu,acha,l.length||document.getElementById('aviso').textContent]}", k)
            ok(r[0] and r[1] < 60 and r[2] == k and r[3], f'{k}: dá para chegar e ler {r}')
        r = e("()=>{const a=[];for(const h of [5,14]){novo(h);m.usa(vai('muro'));a.push(le()[0])}return a}"); ok('molhada' in r[0] and 'seca' in r[1], f'o muro da Arca só está molhado antes do sol {r}')
        r = e("()=>{novo(11);m.usa(vai('camas'));for(const [o,k] of [[j,-60],[z,60]])Object.assign(o,{x:eu.x+k,y:eu.y+40});le();const v=balões(12);limpa();m.usa(vai('camas'));le();return [v,balões(8).length]}"); ok(len(r[0]) == 2 and r[1] == 0, f'o Sarko e o Joca comentam, cada um do seu jeito, uma vez {r}')

    if 'radio' in PARTES:
        e("window.ouve=(h,rnd)=>{novo(h);vai('radio');const R0=Math.random;if(rnd!==undefined)Math.random=()=>rnd;S.radio();Math.random=R0;const l=le();return l.length?l:[document.getElementById('aviso').textContent]}")
        r = e("()=>[ouve(2),ouve(14),ouve(9),ouve(20)]"); ok(len(r[0]) == 4 and 'Dez. Nove. Oito. Sete.' in r[1] and 'hiado' in r[2][0] and 'hiado' in r[3][0], f'de madrugada nomes, de tarde números, no resto chiado {r}')
        r = e("()=>{let n=0;novo(2);for(let i=0;i<60;i++){G.dia=3+i;S.radio();const l=le();if(l.some(x=>/O seu nome/.test(x)))n++;limpa()}return [n,G.seg.nome]}"); ok(1 <= r[0] <= 4, f'o seu nome sai muito raro (em 60 madrugadas, {r[0]} vezes)')
        r = e("()=>{novo();G.seg.nome=3;m.prosa('vela','Irmã Vela');const a=le();limpa();m.prosa('vela','Irmã Vela');return [a,le()]}"); ok('Disse? O seu?' in r[0] and 'Disse? O seu?' not in r[1], 'e a Vela quer saber, uma vez')

    if 'mundo' in PARTES:
        r = e("()=>{novo();const n=m.PAGINAS.filter(p=>G.lore[p.id]).length;m.prosa('osha','Osha');le();limpa();m.prosa('osha','Osha');le();limpa();const i=m.PAGINAS.filter(p=>G.lore[p.id]).findIndex(p=>p.id==='torre');const h=m.mundoHTML(i);G.lore={...G.lore};return [h.includes('O que me contaram'),h.includes('Osha'),h.includes('todo mundo sabe'),h.includes('voltou.')]}"); ok(r == [True, True, True, False], f'a página da Torre guarda quem disse o quê, e não dá certeza {r}')
        r = e(r"()=>{novo();delete G.lore.queimada;delete G.lore.rei;const a=!!G.lore.queimada;m.abreFala('Tonha',m.BOATOS.map(f=>f()).find(l=>/cunhado viu a bandeira/.test(l[0])));le();const ab=m.PAGINAS.filter(p=>G.lore[p.id]);const i=ab.findIndex(p=>p.id==='queimada');const h=m.mundoHTML(i);m.abreFala('Tonha',m.BOATOS.map(f=>f()).find(l=>/viu a farda/.test(l[0])));le();const h2=m.mundoHTML(i);return [a,i>=0,h.includes('Nunca fui'),(h2.match(/<small>/g)||[]).length]}"); ok(r == [False, True, True, 2], f'boato abre a página, com as duas versões lado a lado {r}')
        r = e(r"()=>{const v=[];for(const q of ['humano','escamado','casco']){novo();eu.raca=q;const i=m.PAGINAS.filter(p=>G.lore[p.id]).findIndex(p=>p.id==='voce');v.push(m.mundoHTML(i).match(/<p>(.*?)<\/p>/)[1])}eu.raca='humano';return v}"); ok(len(set(r)) == 3, f'a página Você muda com a raça {[x[:60] for x in r]}')
        r = e("()=>{novo();for(const p of m.PAGINAS)G.lore[p.id]=1;for(let i=0;i<60;i++)G.seg.ouvi[i]=2;m.abrePainel('mundo');const v=[];const n=m.PAGINAS.length;for(let i=0;i<n;i++){m.PN.mundoSel=i;m.redesenhaPainel();for(const c of document.querySelectorAll('.mundoPagina,.mundoDitos')){const k=c.getBoundingClientRect();if(k.bottom>innerHeight-44||k.right>innerWidth-10)v.push([m.PAGINAS[i].id,c.className,Math.round(k.bottom),Math.round(k.right)])}}m.fechaPainel();return v}"); ok(not r, f'com tudo ouvido, nenhuma página passa da tela {r}')

    if 'papeis' in PARTES:
        r = e("()=>{novo();const v={};for(const [k,x,y] of [['verde',m.LUGAR.engolida.x,m.LUGAR.engolida.y],['cinzas',m.LUGAR.queimada.x,m.LUGAR.queimada.y],['comeco',9000,9000]]){v[k]=[];for(let i=0;i<30;i++)v[k].push(S.bilhete(x,y,()=>'padrao'))}return Object.values(v).map(l=>[...new Set(l)])}"); ok('padrao' not in r[0] + r[1] and r[2] == ['padrao'], f'cada região tem os seus papéis {r}')
        r = e("()=>{const d=['fardo','oleo','bronze','vidroRaio','cunha','meiaAncora'].map(k=>m.ITENS[k].desc);return d}"); ok('friso' not in ''.join(r) and 'AS DEZ' in r[5] and 'rosto do rei' in r[4], 'os seis itens contam um pedaço')

    if 'consertos' in PARTES:
        r = e("()=>{const t=JSON.stringify(m.PROSA);return [/olha para o sul/.test(t),/lá no sul, com sede/.test(t),/torre torta/.test(t),m.LUGAR.torre.x>m.LUGAR.fendas.x]}"); ok(r == [False, False, False, True], f'a Torre fica a leste em toda fala {r}')
        r = e("async()=>(await fetch('arte/mundo/simbolo_bandidos.jpg')).ok"); ok(r, 'o bando tem símbolo próprio')

    if 'save' in PARTES:
        r = e("()=>{novo();m.usa(vai('chamada'));le();G.seg.nome=4;const s=JSON.parse(JSON.stringify(m.dadosSave()));m.aplicaSave(s);const v=S.versoes('peregrinos').length;const a=JSON.parse(d0);a.v=25;delete a.seg;delete a.gv;m.aplicaSave(m.SAVE.converte(a));return [v,s.seg.nome,G.seg.nome,Object.keys(G.seg.ouvi).length]}"); ok(r == [1, 4, 0, 0], f'o que você ouviu fica no save, e save antigo entra {r}')

    ok(not erros, f'zero erros no console {erros[:3]}')
    b.close()
print('FALHAS:', falhas)
sys.exit(falhas > 0)
