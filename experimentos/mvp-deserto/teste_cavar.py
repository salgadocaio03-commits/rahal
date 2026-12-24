"""O gesto de cavar: a pá na areia, a picareta na pedra e as mãos na sucata.
    python3 teste_cavar.py [http://localhost:8000] [gestos ritmo desenho] [humano escamado casco]"""
import os
import sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(AQUI, '..', '..', 'tests', 'out', 'mvp')
os.makedirs(FOTOS, exist_ok=True)
A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http') and not a.isdigit() and a not in ('humano', 'escamado', 'casco')] or ['gestos', 'ritmo', 'desenho']
falhas = 0
RACAS = [r for r in ('humano', 'escamado', 'casco') if r in A] or ['humano', 'escamado', 'casco']


def ok(c, m):
    global falhas
    print(('OK     ' if c else 'FALHA  ') + m, flush=True)
    falhas += (not c)


PAD = """window.__pad={buttons:Array.from({length:17},()=>({pressed:false,value:0})),axes:[0,0,0,0],connected:true,mapping:'standard',index:0,id:'Xbox',timestamp:1};
navigator.getGamepads=()=>[window.__usaPad?window.__pad:null,null,null,null];"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and erros.append(m.text))
    pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.add_init_script('localStorage.clear();' + PAD)
    pg.goto(BASE + '/experimentos/mvp-deserto/')
    pg.wait_for_function('window.__mvp', timeout=90000)
    e, esp = pg.evaluate, pg.wait_for_timeout
    e("__mvp.pausaTeste = true")
    e("window.__novo0 = JSON.stringify(__mvp.dadosSave())")
    dica = lambda: e("document.getElementById('dica').classList.contains('on') ? document.getElementById('dicaTexto').textContent : ''")

    def novo(raca='humano'):
        e("""r=>{const m=__mvp,d=JSON.parse(__novo0); d.eu.raca=r; m.aplicaSave(d); m.G.modo='jogo'; m.G.min=11*60; m.G.dia=2; m.G.torm=0; m.G.menu=null; m.fechaFala();
          for(const i of ['inicio','abertura']){const x=document.getElementById(i); if(x) x.classList.remove('on');}
          const eq=m.eu.corpo.eq; eq.tronco=m.novoItem('jaqueta'); eq.pernas=m.novoItem('calca'); eq.pes=m.novoItem('botas');}""", raca)

    corre = lambda s: e("n=>{for(let i=0;i<n;i++){__mvp.eu.vida=1;__mvp.eu.sangra=0;__mvp.eu.need={fome:.1,sede:.1,sono:.1};__mvp.passo(1/60);__mvp.limpaToques();}}", int(s * 60))

    e("""()=>{const m=__mvp;Object.assign(window,{m,eu:m.eu});
      window.cena=()=>{for(const o of m.bandidos){o.oculto=true;o.caido=true} for(const f of m.FERAS) f.oculto=true; Object.assign(eu,{x:33000,y:30500,vx:0,vy:0,sub:false,estado:'livre',acao:null,agachado:false,fol:1,vida:1,dir:0,ang:0}); eu.corpo.grade=m.novoItem?eu.corpo.grade:0; m.guarda(eu.corpo.grade,'picareta',1); m.G.menu=null; m.passo(1/60); m.cam.x=eu.x-480; m.cam.y=eu.y-270;};
      window.alvo=(usa,ex={})=>({usa,x:eu.x+50,y:eu.y+6,...ex});
      window.ve=(n,passo=1/60)=>{const l=[];for(let i=0;i<n;i++){m.passo(passo);const q=m.quadroDe(eu);if(l[l.length-1]!==q)l.push(q);}return l;};}""")
    def chega():
        for i in range(60):
            if e("m.desenha(), m.HEROI.estado().chegou && m.HEROI.cava()"): break
            esp(150)
    def pronto():   # espera a folha da ferramenta chegar, com o jogo parado
        for i in range(60):
            if e("m.desenha(), !!m.CAV.quadro()"): return
            esp(100)
    faz = {
        'pá na areia': "eu.corpo.eq.arma1=m.novoItem('pa'); eu.agachado=true; m.passo(1/60); m.usa(m.interativos().find(c=>c.usa==='cavar'))",
        'terra mexida': "eu.corpo.eq.arma1=m.novoItem('pa'); {const a=m.poeAchado('monte',{x:eu.x+40,y:eu.y}); m.usa(m.interativos().find(c=>c.a===a))}",
        'cofre': "{const a=m.poeAchado('cofre',{x:eu.x+40,y:eu.y}); m.usa(m.interativos().find(c=>c.a===a))}",
        'minério': "{const v=m.M.veios.find(v=>v.min==='ferro'&&!v.sub&&v.carga>0); Object.assign(eu,{x:v.x-70,y:v.y+10}); m.usa(v)}",
        'cadeado da jaula': "{const c=m.M.jaula; Object.assign(eu,{x:c.x-50,y:c.y+50}); m.usa(c)}",
        'sucata': "{const c=m.M.coisas.find(c=>c.usa==='sucata'&&!c.oculto&&!c.sub&&c.vazioDia===undefined)||m.M.coisas.find(c=>c.usa==='sucata'); Object.assign(eu,{x:c.x-60,y:c.y+10}); m.usa(c)}",
    }
    QUER = {'pá na areia': 'cava', 'terra mexida': 'cava', 'cofre': 'pica', 'minério': 'pica', 'cadeado da jaula': 'pica', 'sucata': 'terra'}
    if 'gestos' in PARTES:
        for r in RACAS:
            for nome, js in faz.items():
                novo(r); e("cena()"); corre(0.1); chega(); e(js); e('m.cam.x=eu.x-480; m.cam.y=eu.y-270'); pronto()
                l = e("ve(110)"); g = {q for q in l if q.startswith(QUER[nome])}; ok(len(g) == (2 if QUER[nome] == 'terra' else 4), '%s, %s: %s' % (r, nome, l[:9]))
    if 'ritmo' in PARTES:
        novo(); e("cena()"); chega(); e(faz['minério']); pronto()
        r = e("""(()=>{const l=[];let b=eu.acao.batida;for(let i=0;i<200;i++){m.passo(1/60);if(!eu.acao)break;if(eu.acao.batida!==b){b=eu.acao.batida;l.push(m.quadroDe(eu));}}return l})()"""); ok(len(r) >= 2 and all(q == 'pica3' for q in r), 'a picareta encosta na pedra na hora da batida %s' % r)
        novo(); e("cena()"); chega(); e(faz['pá na areia']); pronto()
        r = e("""(()=>{let mx=0,q='';for(let i=0;i<150&&eu.acao;i++){const n=m.G.poeira.length;m.passo(1/60);if(m.G.poeira.length-n>=10){mx++;q=m.quadroDe(eu);}}return [mx,q]})()"""); ok(r[0] >= 1 and r[1] == 'cava4', 'a areia sai quando a pá joga %s' % r)
        novo(); e("cena()"); e("eu.corpo.eq.arma1=m.novoItem('pa')"); e(faz['pá na areia']); pg.keyboard.down('KeyD'); corre(0.3); pg.keyboard.up('KeyD'); ok(e("eu.estado") == 'livre', 'andar larga o gesto')
        novo(); e("cena()"); chega(); e(faz['minério']); e('m.cam.x=eu.x-480; m.cam.y=eu.y-270'); pronto()
        r = e("""(()=>{const H=m.HEROI,q0=m.quadroDe(eu);eu.corpo.eq.tronco=m.novoItem('tunica');let nada=0;for(let i=0;i<30;i++){m.passo(1/60);try{m.desenha()}catch(x){nada++}}return [q0,nada]})()"""); ok(r[0].startswith('pica') and r[1] == 0, 'trocar de roupa no meio do gesto não quebra o desenho %s' % r)
        esp(800); pronto(); ok(e("m.quadroDe(eu)").startswith('pica') or e("eu.estado") == 'livre', 'e o gesto volta com a roupa nova')
    if 'desenho' in PARTES:
        from PIL import Image
        for r in RACAS:
            novo(r); e("cena()"); chega(); e("m.CAV.prepara(1e6,'pa'); m.CAV.prepara(1e6,'picareta')"); esp(1500); chega(); T = Image.new('RGB', (10 * 320, 8 * 370)); e("m.pausaTeste=true; eu.corpo.eq.mochila=m.novoItem('mochCouro')")
            for g, dur in (('cava', 4), ('pica', 4), ('terra', 2)):
                for i in range(dur):
                    for d in range(8):
                        e("""([g,i,d])=>{const t={cava:[.05,.3,.6,.95],pica:[.45,.7,.05,.2],terra:[.1,.4]}[g][i]; Object.assign(eu,{estado:'faz',dir:d,ang:d*Math.PI/4,agachado:false}); eu.acao={t:1+t,dur:9,prox:g==='pica'?1.75:2.05,bateu:1,gesto:g,jogou:true,fim(){}}; const k=m.TELA.esc;m.cam.x=eu.x-640/k;m.cam.y=eu.y-440/k;m.desenha();}""", [g, i, d])
                        im = pg.screenshot(clip={'x': 480, 'y': 130, 'width': 320, 'height': 370}); import io; T.paste(Image.open(io.BytesIO(im)).convert('RGB'), (({'cava': 0, 'pica': 4, 'terra': 8}[g] + i) * 320, d * 370))
            T.save(os.path.join(FOTOS, 'cavar_%s.png' % r)); ok(True, r + ': foto das oito direções em tests/out/mvp/cavar_%s.png' % r)

    ok(not erros, 'zero erros no console %s' % erros[:3])
    b.close()
print('FALHAS:', falhas)
sys.exit(1 if falhas else 0)
