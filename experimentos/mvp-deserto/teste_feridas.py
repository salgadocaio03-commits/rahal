"""Os ferimentos no desenho: cada parte machucada tem o seu jeito de ficar parado e de andar, em cada raça e em cada bicho.
    python3 teste_feridas.py [http://localhost:8000] [regra roupas heroi gente bichos memoria foto]"""
import json
import os
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, '..', '..', 'tests', 'out', 'mvp')
os.makedirs(FOTOS, exist_ok=True)
A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http') and not a.isdigit()] or ['regra', 'roupas', 'heroi', 'gente', 'bichos', 'memoria', 'foto']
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
    pg.on('response', lambda r: r.status == 404 and erros.append(r.url[-70:]))
    pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.add_init_script('localStorage.clear();')
    pg.goto(BASE + '/experimentos/mvp-deserto/')
    pg.wait_for_function('window.__mvp', timeout=90000)
    e, esp = pg.evaluate, pg.wait_for_timeout
    e("__mvp.pausaTeste = true; window.__novo0 = JSON.stringify(__mvp.dadosSave())")
    e("""()=>{const m=__mvp;Object.assign(window,{m,eu:m.eu,j:m.joca,F:m.FER});
      window.novo=(raca='humano')=>{const d=JSON.parse(__novo0);d.eu.raca=raca;m.aplicaSave(d);m.G.modo='jogo';m.G.min=11*60;m.G.dia=2;m.G.torm=0;m.G.menu=null;m.fechaFala();for(const i of ['inicio','abertura']){const x=document.getElementById(i);if(x)x.classList.remove('on');}
        for(const o of m.bandidos){o.oculto=true;o.caido=true}for(const f of m.FERAS)f.oculto=true;Object.assign(eu,{x:33000,y:30500,sub:false,estado:'livre',acao:null,vida:1,fol:1,agachado:false});Object.assign(eu.corpo.eq,{tronco:m.novoItem('jaqueta'),pernas:m.novoItem('calca'),pes:m.novoItem('botas')});
        Object.assign(j,{preso:false,oculto:false,modo:'espera',caido:false,vida:1,x:32800,y:30540,sub:false,estado:'livre',acao:null,alvoLuta:null});F.zera(eu);F.zera(j);m.cam.x=eu.x-640;m.cam.y=eu.y-400;m.desenha();};   // sem a câmera em cima, a roupa não é pedida
      window.roda=s=>{for(let i=0;i<s*60;i++){eu.need={fome:.1,sede:.1,sono:.1};j.need={fome:.1,sede:.1,sono:.1};eu.vida=1;eu.sangra=0;m.passo(1/60);}};
      window.olha=(x=eu.x,y=eu.y)=>{m.cam.x=x-640*(m.TELA.w?m.TELA.w/1280:1)/1;m.cam.y=y-400;m.desenha();};}""")

    if 'regra' in PARTES:
        e("novo()"); r = e("['pernas','braco','tronco','cabeca'].map(p=>{F.zera(eu);F.machuca(eu,p,.3);const a=F.tipo(eu);F.machuca(eu,p,.3);return [a,F.tipo(eu)]})")
        ok(all(x[0] is None for x in r) and [x[1][:4] for x in r] == ['manc', 'brac', 'cost', 'tont'], 'arranhão não muda o corpo; ferida funda muda, cada parte do seu jeito %s' % r)
        r = e("(()=>{const s=new Set();for(let i=0;i<60;i++){F.zera(eu);F.machuca(eu,i%2?'pernas':'braco',.6);s.add(F.tipo(eu))}return [...s].sort()})()"); ok(r == ['bracod', 'bracoe', 'mancad', 'mancae'], 'perna e braço, direito e esquerdo %s' % r)
        r = e("(()=>{F.zera(eu);F.machuca(eu,'braco',.5);const a=F.tala(eu);const v=eu.ferida.braco;for(let i=0;i<600;i++)F.passa(eu,1/60);const b=v-eu.ferida.braco;F.zera(eu);F.machuca(eu,'braco',.5);eu.ferida.braco=v;for(let i=0;i<600;i++)F.passa(eu,1/60);return [a,b,v-eu.ferida.braco]})()"); ok(r[0] == 'braco' and r[1] > r[2] * 3, 'a tala também serve no braço, e sara mais rápido %s' % r)
        r = e("""(()=>{novo();const c={};const bd=m.bandidos.find(x=>!x.boss);for(let i=0;i<400;i++){F.zera(bd);Object.assign(bd,{caido:false,oculto:false,vida:1,ifr:0,st:{},estado:'livre',acao:null,bloqueando:false,x:eu.x+60,y:eu.y});m.recebe(bd,eu,.05,false,{classe:'lamina',eq:.05,kg:1},1,0);for(const k of F.PASSO?['cabeca','tronco','braco','pernas']:[])if(bd.ferida&&bd.ferida[k]>0){c[k]=(c[k]||0)+1;}}bd.oculto=true;return c})()"""); ok(all(r.get(k, 0) > 20 for k in ('cabeca', 'tronco', 'braco', 'pernas')), 'na luta, qualquer parte pode ser atingida %s' % r)
        r = e("""(()=>{const bd=m.bandidos.find(x=>!x.boss),dano=()=>{let s=0;for(let i=0;i<30;i++){Object.assign(eu,{vida:1,ifr:0,st:{},estado:'livre',acao:null});m.recebe(eu,bd,.1,false,{classe:'lamina',eq:.05,kg:1},1,0);s+=1-eu.vida}return s};F.zera(bd);const a=dano();F.machuca(bd,'braco',.9);const z=dano();F.zera(bd);return [a,z]})()"""); ok(r[1] < r[0] * .93, 'inimigo de braço quebrado bate mais fraco %s' % r)
        r = e("(()=>{const l=[];for(const d of [null,'x',{braco:.5},{braco:'a',lado:9}]){try{const q=F.le(d);l.push(q.braco>=0&&q.pernas===0)}catch(x){l.push(String(x))}}return l})()"); ok(r == [True] * 4, 'save antigo, sem o braço, abre')

    TIPOS = ['mancae', 'mancad', 'bracoe', 'bracod', 'costela', 'tonto']
    if 'roupas' in PARTES:   # cada peça de roupa (e cada cicatriz) desenhada em todas as feridas, com os mesmos quadros do corpo
        H = os.path.join(AQUI, 'arte', 'heroi'); sep = ('manca', 'braco', 'costela', 'tonto', 'carga', 'cava', 'rasteja')
        for raca in ('andarilho', 'escamado', 'casco', 'sarko'):
            pecas = sorted(f[len(raca) + 1:-4] for f in os.listdir(H) if f.startswith(raca + '_') and f.endswith('.png') and f[:-4].split('_')[-1] not in sep)
            falta, curta = [], []
            for g in sep[:4]:
                info = json.load(open(os.path.join(H, '%s_%s.json' % (raca, g)))); n = len(info['colunas'])
                for c in pecas:
                    arq = os.path.join(H, '%s_%s_%s' % (raca, c, g))
                    if not (os.path.exists(arq + '.png') and os.path.exists(arq + '.json')): falta.append(c + '_' + g); continue
                    q = json.load(open(arq + '.json'))['quadros']
                    if c in ('base', 'topo', 'calca', 'jaqueta', 'botas') and len(q) != 8 * n: curta.append((c, g, len(q), 8 * n))
            ok(not falta, '%s: %d peças com as quatro feridas %s' % (raca, len(pecas), falta[:6])); ok(not curta, '%s: nenhum quadro faltando %s' % (raca, curta[:4]))
    if 'heroi' in PARTES:
        for raca, folha in (('humano', 'andarilho'), ('escamado', 'escamado'), ('casco', 'casco'), ('joca', 'sarko')):
            e("r=>{novo(r==='joca'?'humano':r);window.o=r==='joca'?j:eu;Object.assign(o.corpo.eq,{arma1:m.novoItem('espada')});}", raca)
            for g, part in (('manca', 'pernas'), ('braco', 'braco'), ('costela', 'tronco'), ('tonto', 'cabeca')):
                e("p=>{F.zera(o);F.machuca(o,p,.6);roda(.1)}", part)
                try: pg.wait_for_function("(()=>{o.ferida[%s]=.6;m.desenha();F.quadro(o);return !!o.ferTipo&&!!F.passada(o)})()" % json.dumps(part), timeout=20000); certo = True
                except Exception: certo = False
                ok(certo, '%s: o corpo mostra %s' % (raca, part))
            r = e("""()=>{const l=[];for(const [p,k,q] of [['pernas','lado','manca'],['braco','ladoB','braco'],['tronco','','costela'],['cabeca','','tonto']])for(const s of k?['e','d']:['']){F.zera(o);o.ferida[p]=.6;if(k)o.ferida[k]=s;for(let d=0;d<8;d++){o.dir=d;o.anda=false;const a=F.quadro(o);o.anda=true;o.correndo=false;o.vx=60;o.vy=0;const z=F.quadro(o),P=F.passada(o);
              if(a!==q+s+'0'||!z||!z.startsWith(q+s)||!P||!(P.med>1.4)||!P.d||P.d.length!==8||P.d.some(v=>!(v>=1.4&&v<60)))l.push([q+s,d,a,z,P&&P.med]);}}o.anda=false;o.vx=0;F.zera(o);return l}"""); ok(not r, '%s: seis jeitos nas oito direções, com a passada certa %s' % (raca, r[:3]))
        # o pé no chão não desliza: o corpo anda exatamente a passada do quadro
        r = e("""()=>{novo();F.machuca(eu,'pernas',.6);return F.temFolha(eu,F.tipo(eu))}"""); esp(2500)
        r = e("""()=>{eu.ferida.pernas=.6;let erro=0,n=0,q0=null,x0=0;const P={};for(let i=0;i<60*6;i++){eu.ferida.pernas=.6;eu.x+=0;m.passo(1/60);}return [F.quadro(eu),eu.ferTipo]}"""); ok(r[1] and r[1].startswith('manca'), 'mancando de verdade no jogo %s' % r)
        pg.keyboard.down('KeyD'); r = e("""()=>{const seg=[];let q=-1,x0=eu.x,soma=0,n=0;for(let i=0;i<60*8;i++){eu.ferida.pernas=.6;eu.need={fome:.1,sede:.1,sono:.1};m.passo(1/60);const c=Math.floor(eu.ph)%8;if(c!==q){if(q>=0&&i>60){const P=F.passada(eu);if(P)seg.push([eu.x-x0,P.d[q]]);}q=c;x0=eu.x;}}return seg}"""); pg.keyboard.up('KeyD')
        d = [abs(a - z) for a, z in r]; ok(len(r) > 12 and max(d) < 3.5, 'mancando, o pé apoiado fica preso no chão (%d passos, erro até %.1f px)' % (len(r), max(d or [99])))
        e("()=>{eu.ferida.pernas=.6}"); v = {}
        for t, teclas in (('anda', ['KeyD']), ('corre', ['KeyD', 'ShiftLeft'])):
            for k in teclas: pg.keyboard.down(k)
            v[t] = e("()=>{let mx=0;for(let i=0;i<90;i++){eu.fol=1;eu.ferida.pernas=.6;m.passo(1/60);mx=Math.max(mx,Math.abs(eu.vx))}return mx}")
            for k in teclas: pg.keyboard.up(k)
        ok(v['corre'] > v['anda'] * 1.2, 'com a perna ruim ainda dá para apressar %s' % v)

    if 'gente' in PARTES or 'bichos' in PARTES:
        e("novo()"); lista = e("""()=>{const v=new Map();for(const p of [...m.gente,...m.FERAS,...(m.AMIGOS||[])]){const n=p.arte;if(n&&!v.has(n)&&m.ARTE.COM_FERIDO.has(n))v.set(n,p)}window.LV=v;return [[...m.ARTE.COM_FERIDO],[...v.keys()],[...v].filter(x=>x[1].fera).map(x=>x[0])]}""")
        faltam = sorted(set(lista[0]) - set(lista[1])); print('sem dono agora:', faltam)
        fere = set(lista[2])
        for nome in lista[1]:
            fera = nome in fere
            if fera and 'bichos' not in PARTES or not fera and 'gente' not in PARTES: continue
            if not os.path.exists(os.path.join(AQUI, 'arte', 'bichos' if fera else 'gente', nome + '_ferido.json')): ok(False, '%s ainda sem desenho' % nome); continue
            info = json.load(open(os.path.join(AQUI, 'arte', 'bichos' if fera else 'gente', nome + '_ferido.json')))
            r = e("""async([n,gs,fera])=>{const o=LV.get(n),l=[];let FO=null;for(let i=0;i<150&&!(FO=m.ARTE.pede(n,performance.now()/1000));i++)await new Promise(r=>setTimeout(r,60));for(const g of gs){for(let i=0;i<150&&m.ARTE.ferido(n,g,performance.now()/1000)!==true;i++)await new Promise(r=>setTimeout(r,60));if(m.ARTE.ferido(n,g,performance.now()/1000)!==true)l.push('nao veio '+g);}
              const guarda={dir:o.dir,anda:o.anda,vx:o.vx,vy:o.vy,correndo:o.correndo,ferida:o.ferida,oculto:o.oculto,caido:o.caido};let n2=0;
              for(const [part,g] of fera?[['pernas','pata'],['tronco','corpo'],['cabeca','tonto']]:[['pernas','manca'],['braco','braco'],['tronco','costela'],['cabeca','tonto']]){if(!gs.includes(g))continue;for(let d=0;d<8;d++){F.zera(o);o.ferida[part]=.7;o.ferida.lado=o.ferida.ladoB=d%2?'e':'d';o.dir=d;o.anda=false;o.correndo=false;const a=F.quadro(o);o.anda=true;o.vx=60;o.vy=0;const z=F.quadro(o),q=m.ARTE.quadro(FO,z||'x',d);n2++;if(!a||!z||!a.startsWith(g)||!q)l.push([g,d,a,z,!!q]);}}
              Object.assign(o,guarda);return [l,n2]}""", [nome, sorted(set(info['grupos']) if isinstance(info['grupos'], list) else set(info['grupos'].values())), fera])
            ok(not r[0], '%s: %d poses %s' % (nome, r[1], r[0][:3]))

    if 'memoria' in PARTES:
        e("novo()"); r = e("""async()=>{const l=[...m.gente].filter(p=>p.arte&&m.ARTE.COM_FERIDO.has(p.arte)).slice(0,14);const M=()=>m.ARTE.memoria?m.ARTE.memoria():0,a=M();l.forEach((p,i)=>{Object.assign(p,{oculto:false,caido:false,sub:false,x:eu.x-600+i*90,y:eu.y+150+i%3*40});F.zera(p);F.machuca(p,['pernas','braco','tronco','cabeca'][i%4],.7)});
          let pior=0;for(let k=0;k<100;k++){const t=performance.now();for(const p of l)F.quadro(p);m.desenha();pior=Math.max(pior,performance.now()-t);await new Promise(r=>setTimeout(r,40))}return [a,M(),l.filter(p=>p.ferTipo).length,l.length]}"""); print('memoria', r); ok(r[2] >= r[3] * .6, 'catorze feridos na tela, cada um do seu jeito %s' % r)

    if 'foto' in PARTES:   # uma fila de cada raça, para olhar
        e("novo()")

    ok(not erros, 'zero erros no console %s' % sorted(set(erros))[:4])
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
