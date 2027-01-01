# quanto cada arma demora e quanto custa em vida: um bandido parado, um que briga, três, um bicho e um chefe
#   python3 teste_equilibrio.py PORTA arma,arma+banho [parado,um,tres,bicho,chefe] [vezes]
# "levou" é a vida perdida na briga (1 é a barra cheia). O robô é burro: não defende nem rola, de longe só recua quando chegam perto.
import sys
from playwright.sync_api import sync_playwright
P=sys.argv[1]; armas=sys.argv[2].split(','); cenas=(sys.argv[3] if len(sys.argv)>3 else 'parado').split(','); vezes=int(sys.argv[4]) if len(sys.argv)>4 else 3
JS = """([a0,cena,vezes])=>{const [a,ban]=a0.split('+');const m=__mvp,eu=m.eu,G=m.G;m.pausaTeste=true;const comuns=m.bandidos.filter(b=>!b.grupo&&!b.chefe&&!b.oculto&&!b.cacado&&m.ITENS[b.corpo.eq.arma1?.id]?.classe!=='arco');
  const key=(t,c)=>dispatchEvent(new KeyboardEvent(t,{code:c,key:c,bubbles:true})),mov=(x,y)=>{for(const [c,on] of [['KeyA',x<-.3],['KeyD',x>.3],['KeyW',y<-.3],['KeyS',y>.3]])key(on?'keydown':'keyup',c)};
  const longe=m.ITENS[a].classe==='arco',T=[],D=[];window.__casas=window.__casas||new Map();
  window.__tr0=window.__tr0||JSON.stringify([G.treino,G.hab]);for(let r=0;r<vezes;r++){{const [t0,h0]=JSON.parse(__tr0);Object.assign(G.treino,t0);Object.assign(G.hab,h0)}G.evento=null;G.fala=null;G.modo='jogo';G.nums.length=0;Object.assign(eu,{x:30000,y:24500,sub:false,caido:false,estado:'livre',acao:null,vida:1,sangra:0,fol:1,trava:null});for(const k in eu.ferida)if(typeof eu.ferida[k]==='number')eu.ferida[k]=0;G.flechas.length=0;
    const alvos=cena==='tres'?comuns.slice(0,3):cena==='bicho'?[m.FERAS.find(f=>f.inimigo&&f.fera==='hiena')]:cena==='chefe'?[m.bandidos.find(b=>b.chefe&&!b.oculto)]:[comuns[0]];
    for(const q of [...m.bandidos,...m.FERAS])if(!alvos.includes(q)&&Math.hypot(q.x-eu.x,q.y-eu.y)<3000)q.x+=9000;
    eu.corpo.eq.arma1=m.novoItem(a);if(ban)eu.corpo.eq.arma1.ef=ban;eu.corpo.eq.arma2=null;eu.corpo.eq.tronco=m.novoItem('colete');const mun=m.ITENS[a].municao||'flecha';eu.corpo.grade.l.length=0;m.guarda(eu.corpo.grade,mun,20);
    const parado=cena==='parado';alvos.forEach((O,i)=>{for(const k in O.ferida||{})if(typeof O.ferida[k]==='number')O.ferida[k]=0;O.leu=0;O.raiva=0;O.rendido=false;O.fugiu=false;if(O.corpo&&O.corpo.eq&&!O.corpo.eq.arma1&&!O.fera)O.corpo.eq.arma1=m.novoItem('porrete');Object.assign(O,{caido:false,morreuT:null,acordaEm:null,oculto:false,vivo:true,vida:1,sangra:0,estado:'livre',acao:null,apagado:0,amarrado:parado?G.t+999:0,fraco:false,furia:false,equil:O.equilMax,x:eu.x+(parado?(longe?300:60):380)+i*30,y:eu.y+(i-(alvos.length-1)/2)*110,ia:'luta',viu:1.2,sub:false,cacou:0,fugiu:false,aberto:0,ifr:0,fol:1,tipoMorte:null});O.casa={x:eu.x,y:eu.y};O.corpo&&O.corpo.eq&&O.st&&(O.st={});});
    let t=0,levou=0,seg=false,k=0;
    while(alvos.some(o=>!o.caido&&!o.fugiu&&o.vida>0)&&t<60){const O=alvos.filter(o=>!o.caido&&o.vida>0).sort((p,q)=>Math.hypot(p.x-eu.x,p.y-eu.y)-Math.hypot(q.x-eu.x,q.y-eu.y))[0];if(!O)break;
      if(parado){O.x=eu.x+(longe?300:60);O.y=eu.y;O.bloqueando=false;O.estado='livre';O.acao=null;O.vx=O.vy=0;eu.fol=Math.max(eu.fol,.3)}else if(O.ia!=='luta'){O.ia='luta';O.viu=1.2;O.fraco=false}
      if(eu.vida<1){levou+=1-eu.vida;eu.vida=1}eu.sangra=0;eu.caido=false;if(!m.conta(eu.corpo.grade,mun))m.guarda(eu.corpo.grade,mun,6);for(const q of alvos)if(!q.caido&&q.vida>0&&(q.x-eu.x)**2+(q.y-eu.y)**2>810000){q.x=eu.x+380;q.y=eu.y}eu.trava=O;const dx=O.x-eu.x,dy=O.y-eu.y,d=Math.hypot(dx,dy*1.6);k+=1/60;
      if(longe){if(!parado)mov(d<190?-dx/d:0,d<190?-dy/d:0);if(eu.estado==='puxa'){if(eu.acao.puxa>=1&&seg){key('keyup','KeyJ');seg=false;k=0}}else if(eu.estado==='livre'&&!seg&&k>.05){key('keydown','KeyJ');seg=true;k=0}else if(seg&&eu.estado!=='arma'&&k>1){key('keyup','KeyJ');seg=false;k=0}}
      else{if(!parado)mov(d>62?dx/d:0,d>62?dy/d:0);if(d<100&&(eu.estado==='livre'||k>.3)){key('keydown','KeyJ');key('keyup','KeyJ');k=0}}
      m.passo(1/60);__limpa();t+=1/60;if(window.__tr&&t<4&&(t*60|0)%12===0)__tr.push([+t.toFixed(1),eu.estado,seg,+k.toFixed(2),G.flechas.length,+O.vida.toFixed(2),O.caido,m.conta(eu.corpo.grade,'flecha'),G.modo])}
    key('keyup','KeyJ');mov(0,0);T.push(t);D.push(levou);for(const O of alvos){O.x+=9000}for(let i=0;i<20;i++){m.passo(1/60);__limpa()}}
  const md=l=>l.reduce((s,x)=>s+x,0)/l.length;return [md(T).toFixed(1),md(D).toFixed(2)]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); er=[]
    def briga(a,c):   # cada conta começa num jogo novo, senão o robô treina e os alvos ficam machucados de uma para a outra
        g=b.new_page(viewport={'width':960,'height':600}); g.on('pageerror',lambda x:er.append(str(x))); g.goto(f'http://localhost:{P}/experimentos/mvp-deserto/#dev'); g.wait_for_function('window.__mvp')
        for _ in range(40):
            if g.evaluate('__mvp.G.modo')=='jogo': break
            g.keyboard.press('KeyC' if g.evaluate('__mvp.CRI.aberto()') else 'Enter'); g.wait_for_timeout(250)
        g.evaluate("async()=>{const u=performance.getEntriesByType('resource').find(r=>/entrada.js/.test(r.name)).name;window.__limpa=(await import(u)).limpa}")
        r=g.evaluate(JS,[a,c,vezes]); g.close(); return r
    print(f"{'(tempo em s, vida levada)':26}"+''.join(f'{c:>16}' for c in cenas))
    for a in armas: print(f'{a:26}'+''.join(f"{r[0]:>9} {r[1]:>6}" for r in [briga(a,c) for c in cenas]),flush=True)
    print('erros',er); b.close()
