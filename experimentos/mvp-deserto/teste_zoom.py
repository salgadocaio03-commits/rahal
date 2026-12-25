# -*- coding: utf-8 -*-
# O zoom mais longe (dois terços) e a sombra de cada um. Uso: python3 teste_zoom.py [porta] [partes: niveis dentro sombra tempo bordas]
import os, sys
from playwright.sync_api import sync_playwright
PORTA = next((a for a in sys.argv[1:] if a.isdigit()), '8000'); PARTES = [a for a in sys.argv[1:] if not a.isdigit()] or ['niveis', 'dentro', 'sombra', 'bordas', 'tempo']
RAIZ = os.path.dirname(os.path.abspath(__file__)); FORA = os.path.join(RAIZ, '..', '..', 'tests', 'out', 'mvp'); os.makedirs(FORA, exist_ok=True)
falhas = []
def ok(c, t):
    print(('OK     ' if c else 'FALHA  ') + t, flush=True)
    if not c: falhas.append(t)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1920, 'height': 924}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x))); pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/#dev'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    e("""()=>{const m=window.m=__mvp;window.eu=m.eu;m.G.modo='jogo';document.querySelectorAll('.on').forEach(x=>{if(/inicio|titulo|abertura|menu/i.test(x.id))x.classList.remove('on')});m.G.menu=null;m.G.min=9*60;m.eu.sub=false;m.eu.caido=false;
      const P=m.M.coisas.find(c=>c.nome==='portal');window.P=P;Object.assign(eu,{x:P.x,y:P.y+420});for(const b of m.bandidos)b.oculto=true;
      window.quadros=n=>new Promise(r=>{let i=0;const f=()=>++i>n?r():requestAnimationFrame(f);f()})}""")
    pg.wait_for_timeout(1500)
    T = "[+m.TELA.esc.toFixed(3),document.getElementById('tela').getBoundingClientRect().width|0]"
    if 'niveis' in PARTES:
        v = []
        for _ in range(4): e("m.mudaZoom(-1)")
        v.append(e(T)); r = e("m.mudaZoom(-1)"); s = []
        for _ in range(4): s.append(e("(m.mudaZoom(1),+m.TELA.esc.toFixed(2))"))
        ok(abs(v[0][0] - .667) < .001 and v[0][1] >= 1918 and r is False, f'o mais longe é dois terços, enche a tela, e dali RT abre o mapa {v}')
        ok(s[:3] == [1, 2, 3], f'e volta pelos mesmos degraus {s}')
        for _ in range(4): e("m.mudaZoom(-1)")
        c = e("(()=>{const c=document.getElementById('tela');return [c.width,c.height]})()"); ok(c == [2880, 1386], f'mostra 2880 por 1386 do mundo, no lugar de 1920 por 924 {c}')
    e("()=>{while(m.mudaZoom(-1));}"); pg.wait_for_timeout(2500); pg.screenshot(path=os.path.join(FORA, 'zoom_longe.png'))
    if 'bordas' in PARTES:
        for nome, x, y in (('aberto', 33000, 30500), ('cidade', None, None)):
            e("([x,y])=>{Object.assign(eu,{x:x??P.x,y:y??P.y-900});m.G.torm=0}", [x, y]); pg.wait_for_timeout(5000)
            v = e("""()=>{const c=document.getElementById('tela'),g=c.getContext('2d'),r=[];for(const [x,y] of [[4,700],[2870,700],[1440,4],[1440,1380],[4,4],[2870,1380]]){const d=g.getImageData(x,y,1,1).data;r.push(d[3]>250&&d[0]+d[1]+d[2]>30)}return r}""")
            ok(all(v), f'{nome}: chão pintado até as quatro bordas {v}'); pg.screenshot(path=os.path.join(FORA, f'zoom_{nome}.png'))
    if 'dentro' in PARTES:
        e("()=>{Object.assign(eu,{x:P.x,y:P.y+420});m.entraCasa?m.entraCasa('bar'):0}"); r = e("typeof m.entraCasa")
        if r != 'function': e("()=>{const C=m.CASAS.find(c=>c.id==='bar'||c.porta);Object.assign(eu,{sub:true,x:C.sala[0]+C.sala[2]/2,y:C.sala[1]+C.sala[3]-60})}")
        e("quadros(3)"); a = e("[m.TELA.esc,m.cam?Math.round(m.cam.x+innerWidth/2-eu.x):0]"); pg.screenshot(path=os.path.join(FORA, 'zoom_dentro.png'))
        ok(a[0] == 1 and abs(a[1]) < 260, f'dentro de casa a câmera fica no nível de sempre, já no lugar {a}')
        e("()=>{Object.assign(eu,{sub:false,x:P.x,y:P.y+420})}"); e("quadros(3)"); ok(abs(e("m.TELA.esc") - .667) < .01, 'saiu: volta ao zoom que você escolheu')
    if 'sombra' in PARTES:
        r = e("""async()=>{Object.assign(m.joca,{preso:false,foi:false,modo:'espera',sub:false,x:eu.x-150,y:eu.y,dir:0,ang:0});await quadros(90);return m.sombras()}""")
        ok(len(r) >= 2 and len(set(r)) == len(r), f'cada um montado em camadas tem a sua própria sombra guardada {r[:4]}')
    if 'tempo' in PARTES:
        M = """async z=>{while(m.TELA.esc>z+.01&&m.mudaZoom(-1));while(m.TELA.esc<z-.01&&m.mudaZoom(1));await quadros(20);const t=[];for(let i=0;i<40;i++){const a=performance.now();m.desenha();t.push(performance.now()-a)}t.sort((a,b)=>a-b);return +t[20].toFixed(1)}"""
        if e("typeof m.desenha") == 'function': a, d = e(M, 1), e(M, 2 / 3); ok(d < a * 2.6 + 2, f'o desenho de um quadro: {a} ms no nível de antes, {d} ms no mais longe')
    ok(not erros, f'nenhum erro no console {erros[:3]}'); b.close()
print(f'FALHAS: {len(falhas)}'); sys.exit(1 if falhas else 0)
