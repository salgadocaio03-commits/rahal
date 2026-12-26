# tempo real para derrubar um bandido comum parado, com cada arma nova (sem raridade, habilidade 1): 3 vezes
import sys
from playwright.sync_api import sync_playwright
P=sys.argv[1]; armas=sys.argv[2].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g=b.new_page(viewport={'width':960,'height':600}); g.goto(f'http://localhost:{P}/experimentos/mvp-deserto/#dev'); g.wait_for_function('window.__mvp'); e=g.evaluate
    for _ in range(40):
        if e('__mvp.G.modo')=='jogo': break
        g.keyboard.press('Enter'); g.wait_for_timeout(300)
    print(e("""(armas)=>{const m=__mvp,eu=m.eu,G=m.G;m.pausaTeste=true;const O=m.bandidos.find(b=>!b.grupo&&!b.chefe&&!b.oculto&&!b.cacado);const out={};const key=(t,c)=>dispatchEvent(new KeyboardEvent(t,{code:c,key:c,bubbles:true}));
      for(const a of armas){const T=[];for(let r=0;r<3;r++){G.evento=null;G.fala=null;G.modo='jogo';Object.assign(eu,{x:30000,y:24500,sub:false,caido:false,estado:'livre',acao:null,vida:1,sangra:0});for(const q of [...m.bandidos,...m.FERAS])if(q!==O&&Math.hypot(q.x-eu.x,q.y-eu.y)<2500)q.x+=9000;
        eu.corpo.eq.arma1=m.novoItem(a);eu.corpo.eq.arma2=null;m.guarda(eu.corpo.grade,'flecha',20);const longe=m.ITENS[a].classe==='arco';Object.assign(O,{caido:false,morreuT:null,oculto:false,vida:1,sangra:0,estado:'livre',acao:null,apagado:0,amarrado:G.t+999,x:eu.x+(longe?300:60),y:eu.y});eu.trava=O;eu.fol=1;
        let t=0,dn=false,k=0;while(!O.caido&&t<40){O.x=eu.x+(longe?300:60);O.y=eu.y;O.bloqueando=false;O.estado='livre';O.acao=null;O.vx=O.vy=0;eu.vida=1;eu.fol=Math.max(eu.fol,.3);eu.trava=O;if(longe){if(!dn&&(k+=1/60)>.32){key('keydown','KeyJ');dn=true;k=0}else if(dn&&(k+=1/60)>.9){key('keyup','KeyJ');dn=false;k=0}}else{if(eu.estado==='livre'||k>.3){key('keydown','KeyJ');key('keyup','KeyJ');k=0}k+=1/60}
          m.passo(1/60);t+=1/60}key('keyup','KeyJ');T.push(+t.toFixed(1))}out[a]=T}return out}""",armas)); b.close()
