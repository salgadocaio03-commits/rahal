# -*- coding: utf-8 -*-
# O som na briga com bicho: nenhum som pode se repetir sem parar (o bicho quase morto rosnava e gania sessenta vezes por
# segundo) e nenhum pode dar erro. Uso: python3 teste_som.py [porta] [nomes de bicho]
import sys
from playwright.sync_api import sync_playwright
PORTA = next((a for a in sys.argv[1:] if a.isdigit()), '8000'); NOMES = [a for a in sys.argv[1:] if not a.isdigit()]
falhas = []
def ok(c, t):
    print(('OK     ' if c else 'FALHA  ') + t, flush=True)
    if not c: falhas.append(t)
PREPARA = """async()=>{const m=window.m=__mvp;window.eu=m.eu;m.G.modo='jogo';document.querySelectorAll('.on').forEach(x=>{if(/inicio|titulo|abertura|menu/i.test(x.id))x.classList.remove('on')});m.G.menu=null;m.G.min=9*60;m.pausaTeste=true;
  const v=performance.getEntriesByType('resource').map(r=>r.name).find(n=>/som\\.js/.test(n)),mod=await import(v);mod.ligaSom();
  window.T=0;window.toques={};window.erros=[];
  for(const k in mod.som){const g=mod.som[k];mod.som[k]=(...a)=>{(toques[k]=toques[k]||[]).push(T);try{return g(...a)}catch(x){erros.push(k+': '+x.message)}}}
  for(const b of m.bandidos)b.oculto=true;
  window.pior=()=>{let p=[0,''];for(const k in toques){if(k==='passo')continue;const l=toques[k];for(let i=0,j=0;i<l.length;i++){while(j<l.length&&l[j]-l[i]<1)j++;if(j-i>p[0])p=[j-i,k]}}toques={};return p}}"""
# o jogador parado ao lado do bicho, no lugar dele, por seis segundos de jogo
BRIGA = """([nome,quanto])=>{const f=m.FERAS.find(o=>o.fera===nome&&o!==m.CAO&&!o.carga);if(!f)return null;
  Object.assign(f,{x:f.casa.x,y:f.casa.y,oculto:false,caido:false,estado:'livre',acao:null,ia:'ronda',fugiu:false,cansou:0,vida:quanto,raiva:m.G.t+20});
  for(const o of m.FERAS)if(o!==f&&o.fera!==nome)o.oculto=true;else o.oculto=false;toques={};
  for(let i=0;i<360;i++){T+=1/60;if(i%60===0)Object.assign(eu,{x:f.x+90,y:f.y+10});Object.assign(eu,{vida:1,caido:false,sub:false});m.passo(1/60);if(f.caido)break}
  return{pior:pior(),caiu:f.caido,ia:f.ia,vida:+f.vida.toFixed(2),longe:Math.round(Math.hypot(f.x-eu.x,f.y-eu.y))}}"""
FOGE = """()=>{const f=m.FERAS.find(o=>o.fera==='hiena');for(const o of m.FERAS)o.oculto=o!==f;Object.assign(f,{x:f.casa.x,y:f.casa.y,caido:false,estado:'livre',acao:null,ia:'luta',fraco:false,vida:.2});Object.assign(eu,{x:f.x+90,y:f.y+10,vida:1,caido:false});toques={};
  for(let i=0;i<240;i++){T+=1/60;eu.vida=1;m.passo(1/60)}const longe=Math.round(Math.hypot(f.x-eu.x,f.y-eu.y)),ganido=(toques.ganido||[]).length;
  f.vida=.46;for(let i=0;i<30;i++){Object.assign(eu,{x:f.x+90,y:f.y+10,vida:1});m.passo(1/60)}return{longe,ganido,refeito:f.ia}}"""
GENTE = """()=>{for(const o of m.FERAS)o.oculto=true;const b=m.bandidos.find(b=>!b.chefe&&!b.grupo&&!b.papel);Object.assign(b,{oculto:false,caido:false,dorme:false,vida:.15,ia:'luta',viu:1.2,estado:'livre',acao:null,sub:false});Object.assign(eu,{x:b.x+110,y:b.y,vida:1,caido:false});toques={};
  for(let i=0;i<360;i++){T+=1/60;eu.vida=1;if(i%60===0)Object.assign(eu,{x:b.x+110,y:b.y});m.passo(1/60)}return{pior:pior(),ia:b.ia}}"""
MUSICA = """async()=>{const v=performance.getEntriesByType('resource').map(r=>r.name).find(n=>/som\\.js/.test(n)),mod=await import(v),dorme=t=>new Promise(r=>setTimeout(r,t));m.pausaTeste=true;const q0=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;await dorme(100);
  mod.musica('luta');await dorme(1200);let n=0;const s0=AudioScheduledSourceNode.prototype.start,o0=OscillatorNode.prototype.start,b0=AudioBufferSourceNode.prototype.start,q=[];
  for(const [P,g] of [[OscillatorNode.prototype,o0],[AudioBufferSourceNode.prototype,b0]])P.start=function(t,...a){q.push(+(t||0).toFixed(2));return g.call(this,t,...a)};
  const f=performance.now();while(performance.now()-f<3000);await dorme(300);OscillatorNode.prototype.start=o0;AudioBufferSourceNode.prototype.start=b0;window.requestAnimationFrame=q0;
  const c={};for(const t of q)c[t]=(c[t]||0)+1;return{juntas:Math.max(0,...Object.values(c)),toques:q.length,modo:mod.estadoMusica()}}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--autoplay-policy=no-user-gesture-required']); pg = b.new_page(viewport={'width': 640, 'height': 360}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x))); pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/#dev'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate; e(PREPARA)
    for n in NOMES or e("[...new Set(m.FERAS.filter(f=>f!==m.CAO&&!f.carga).map(f=>f.fera))]"):
        a, q = e(BRIGA, [n, 1]), e(BRIGA, [n, .2])
        if a: ok(a['pior'][0] <= 8 and q['pior'][0] <= 8, f"{n}: nenhum som dispara sem parar. Inteiro {a}, quase morto {q}")
    if not NOMES:
        # quase morto: foge de verdade, refeito volta a brigar
        r = e(FOGE); ok(r['longe'] > 250 and r['ganido'] <= 2 and r['refeito'] == 'luta', f'hiena quase morta foge de quem está perto, e refeita volta a brigar {r}')
        r = e(GENTE); ok(r['pior'][0] <= 8, f'bandido quase morto também não repete som {r}')
        r = e(MUSICA); ok(r['juntas'] <= 6, f'depois de uma travada de três segundos a música da luta não despeja as batidas atrasadas {r}')
    ok(not e('erros') , f"nenhum som dá erro {e('erros.slice(0,4)')}")
    ok(not erros, f'zero erros no console {erros[:3]}'); b.close()
print('FALHAS:', len(falhas)); sys.exit(1 if falhas else 0)
