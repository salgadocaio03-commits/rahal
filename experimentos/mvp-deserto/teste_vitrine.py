"""As prateleiras das lojas: o que está na tábua é o que a loja tem. Comprou, some; vendeu, aparece; mudou o dia, muda.
    python3 teste_vitrine.py [http://localhost:8000] [estoque troca camera]"""
import os
import sys
from playwright.sync_api import sync_playwright

A = sys.argv[1:]
BASE = next((a for a in A if a.startswith('http')), 'http://localhost:8000')
PARTES = [a for a in A if not a.startswith('http')] or ['estoque', 'troca', 'camera']
FORA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tests', 'out', 'mvp'); os.makedirs(FORA, exist_ok=True)
falhas = 0


def ok(c, m):
    global falhas
    print(('OK     ' if c else 'FALHA  ') + m, flush=True)
    falhas += (not c)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    erros = []
    pg.on('console', lambda m: m.type == 'error' and erros.append(m.text)); pg.on('pageerror', lambda x: erros.append(str(x)))
    pg.goto(BASE + '/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    e("""()=>{const m=__mvp;m.pausaTeste=true;Object.assign(window,{m,G:m.G,eu:m.eu,LJ:['bento','lauro','iris','tonha','fendas','perolino','alva','quartel']});
      G.modo='jogo';G.min=720;G.menu=null;G.evento=null;for(const i of ['inicio','abertura'])document.getElementById(i)?.classList.remove('on');
      window.pecas=k=>m.M.coisas.filter(c=>c.expoe&&c.expoe.loja===k);window.naTabua=k=>[...new Set(pecas(k).flatMap(c=>m.VIT.mostra(c)))].sort();
      window.tem=k=>[...new Set(G.lojas[k].grade.l.map(x=>x.it.id))].filter(id=>!(k==='fendas'&&id==='casacoMuda'&&G.fendas.conf<.6)).sort();
      window.igual=k=>JSON.stringify(naTabua(k))===JSON.stringify(tem(k));
      window.vaiA=c=>{const s=m.CASAS.find(k=>k.id===c).sala;Object.assign(eu,{x:s[0]+s[2]/2,y:s[1]+270,sub:true,vx:0,vy:0,estado:'livre'});for(let i=0;i<150;i++)m.passo(1/60);m.fechaFala();m.desenha()};}""")

    if 'estoque' in PARTES:
        r = e("LJ.filter(k=>!pecas(k).length)"); ok(not r, 'toda loja com casa tem prateleira que mostra o estoque %s' % r)
        r = e("LJ.filter(k=>!igual(k)).map(k=>[k,naTabua(k),tem(k)])"); ok(not r, 'nas oito, a tábua mostra exatamente o que está à venda %s' % r)
        r = e("(()=>{const ruins=[],vistos=new Set();for(let d=0;d<25;d++){G.dia++;m.amanhecer();for(const k of LJ){if(!igual(k))ruins.push([d,k]);if(k==='iris')vistos.add(naTabua(k).join())}}return [ruins,vistos.size]})()"); ok(not r[0] and r[1] > 5, 'por 25 dias o estoque muda e a tábua acompanha (%d arrumações na Dona Íris) %s' % (r[1], r[0]))
        r = e("""()=>{const ruins=[];for(const k of LJ){const g=G.lojas[k].grade;g.gh=60;for(const id of [...m.LOJAS[k].vende,'sucata','ferro','cobre','couro','espada','peixe'])if(m.ITENS[id]&&!g.l.some(x=>x.it.id===id))m.guarda(g,id,1);if(!igual(k))ruins.push([k,tem(k).filter(i=>!naTabua(k).includes(i))])}return ruins}"""); ok(not r, 'loja cheia, com tudo o que vende e mais seis coisas de fora: tudo cabe %s' % r)

    if 'troca' in PARTES:
        e("vaiA('utilidades')"); pg.wait_for_timeout(300)
        r = e("""()=>{const g=G.lojas.lauro.grade,x=g.l[0],id=x.it.id;const antes=naTabua('lauro').includes(id);g.l=g.l.filter(o=>o.it.id!==id);m.desenha();return [id,antes,naTabua('lauro').includes(id)]}"""); ok(r[1] and not r[2], 'comprou o último, a tábua fica vazia ali (%s)' % r[0])
        r = e("""()=>{const P=c=>{const t=m.VIT.da(c);return t.getContext('2d').getImageData(0,0,t.width,t.height).data.reduce((s,v,i)=>s+(i%4===3&&v>200?1:0),0)};const out=[[],[]];for(const k of LJ){const g=G.lojas[k].grade,soma=()=>pecas(k).reduce((s,c)=>s+P(c),0);for(const o of g.l){if((m.ITENS[o.it.id].max||1)<4)continue;const q=o.it.q;o.it.q=4;const a=soma();o.it.q=1;const b=soma();o.it.q=q;out[a>b?0:1].push(k+':'+o.it.id)}}return out}"""); ok(len(r[0]) > 2 * len(r[1]), 'levou parte do monte, o monte diminui em %d (tábua apertada mostra um só: %s)' % (len(r[0]), r[1]))
        r = e("""()=>{const x=()=>pecas('lauro').map(c=>{const t=m.VIT.da(c);return t});const g=G.lojas.lauro.grade;m.guarda(g,'couro',1);m.desenha();return naTabua('lauro').includes('couro')}"""); ok(r, 'vendeu couro para ele, o couro aparece na prateleira')
        e("eu.corpo.grade.l=[];eu.corpo.cunhas=0;m.guarda(eu.corpo.grade,'cunha',900);m.abreLoja('lauro')"); pg.wait_for_timeout(400); n = e("G.lojas.lauro.grade.l.length")
        pg.keyboard.press('KeyR') if False else None; e("m.fechaPainel&&m.fechaPainel()"); ok(n > 0, 'a loja abre com a mesma lista (%d coisas)' % n)

    if 'camera' in PARTES:
        for c in ['armas', 'utilidades', 'roupas', 'bar', 'fendas', 'galeria', 'cura', 'quartel']:
            e("vaiA('%s')" % c)
            r = e("""c=>{const C=m.CASAS.find(k=>k.id===c),v=m.cam,e=m.M.coisas.filter(o=>o.expoe&&m.casaEm(o.x,o.y)===C);return [e.length,Math.round(Math.min(...e.map(o=>o.y-o.oy))-v.y),Math.round(v.y+m.vista()[1]-eu.y)]}""", c)
            ok(r[0] and r[1] >= 0 and r[2] > 30, 'do balcão dá para ver a prateleira inteira e você (%s) %s' % (c, r))
            if c in ('armas', 'bar', 'galeria'):
                pg.wait_for_timeout(500); e("m.passo(1/60);m.desenha()"); pg.screenshot(path=os.path.join(FORA, 'vitrine_%s.png' % c))
        r = e("(()=>{vaiA('utilidades');const t=performance.now();for(let i=0;i<200;i++)pecas('lauro').forEach(m.VIT.da);return (performance.now()-t)/200})()"); ok(r < 0.3, 'e não pesa: %.3f ms por quadro' % r)

    ok(not erros, 'nenhum erro no console %s' % erros[:3])
    print('FALHAS:', falhas); b.close()
sys.exit(bool(falhas))
