"""Combate e corpo (Etapa 2): golpes, bloqueio, esquiva, ferimentos por parte, sangrar e enfaixar, se arrastar,
desmaiar e acordar, derrubar o guarda, pegar o porrete, ficha do corpo e save com o corpo junto."""
import sys, json, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
falhas = []
def ok(cond, msg):
    print(('OK   ' if cond else 'FALHA ') + msg)
    if not cond: falhas.append(msg)

g = Jogo(960, 540)
g.ev('__dev.newGame(1)'); g.espera(1)
fr = "k => { const q = __dev.P.body.p[k]; return q.hp / q.max; }"
gfr = "k => { const q = __dev.GUARD.body.p[k]; return q.hp / q.max; }"

# ---------- o guarda percebe, mas não quem passa agachado longe ----------
g.ev('() => { __dev.P.x = __dev.GUARD.home.x - 400; __dev.P.y = __dev.GUARD.home.y; }'); g.chao()
g.segura('ControlLeft', True); g.espera(.3)
g.ev('() => { __dev.P.x = __dev.GUARD.home.x - 100; __dev.P.y = __dev.GUARD.home.y + 0; }'); g.espera(1.0)
ok(g.ev('__dev.GUARD.state') == 'posto', 'agachado a 100 px o guarda não percebe')
g.segura('ControlLeft', False); g.espera(.8)
ok(g.ev('__dev.GUARD.state') in ('alerta', 'luta'), 'de pé a 100 px o guarda percebe e vem')
g.foto('combate_alerta')

# ---------- bloqueio segura boa parte do golpe ----------
# o guarda fica parado; o teste faz o golpe dele direto
g.ev("() => { const G=__dev.GUARD, P=__dev.P; G.state='posto'; G.home={x:G.x,y:G.y}; P.x=G.x-34; P.y=G.y; P.dir='r'; }")
def golpe_do_guarda(bloq):
    g.ev("b => { const P=__dev.P; P.body = null; }", 1) if False else None
    g.ev("() => { for (const k in __dev.P.body.p) { const q = __dev.P.body.p[k]; q.hp = q.max; q.dis = false; q.bleed = 0; } __dev.P.stam = 1; __dev.P.act = null; }")
    g.segura('KeyL', bloq); g.espera(.15)
    g.ev("() => { const G=__dev.GUARD; G.dir='l'; G.act=null; G.cd=99; G.stam=1; }")
    tot = 0
    for _ in range(4):
        g.ev("() => { const G=__dev.GUARD, P=__dev.P; P.x=G.x-34; P.y=G.y; P.dir='r'; G.dir='l'; G.act=null; G.state='posto'; }")
        g.ev("() => __dev.P.stam = 1")
        antes = g.ev("() => Object.values(__dev.P.body.p).reduce((a, q) => a + q.hp, 0)")
        g.ev("() => { const G=__dev.GUARD; G.act = { k:'atk', t:0, dur:.6, hitAt:.3, heavy:false, aim:0, hit:false, ax:-1, ay:0, swung:true }; }")
        g.espera(.7)
        tot += antes - g.ev("() => Object.values(__dev.P.body.p).reduce((a, q) => a + q.hp, 0)")
    g.segura('KeyL', False); g.espera(.1)
    return tot
sem = golpe_do_guarda(False); com = golpe_do_guarda(True)
ok(com < sem * .75, 'bloquear segura parte do dano (sem: %.1f, com: %.1f)' % (sem, com))

# ---------- golpe acerta e machuca o guarda; mira alta acerta a cabeça ----------
g.ev("() => { const G=__dev.GUARD, P=__dev.P; G.state='posto'; G.blocking=false; G.act=null; P.x=G.x-30; P.y=G.y; P.dir='r'; P.st.desarmado = 95; P.st.forca = 40; P.stam = 1; P.act = null; }")
g.ev("() => { __dev.GUARD.cd = 99; __dev.GUARD.st.esquiva = 1; __dev.GUARD.st.bloqueio = 1; }")
h0 = g.ev(gfr, 'cabeca')
for _ in range(3):
    g.ev("() => { const G=__dev.GUARD, P=__dev.P; G.state='posto'; G.blocking=false; G.act=null; G.cd=99; P.x=G.x-30; P.y=G.y; P.stam=1; P.act=null; }")
    g.segura('KeyQ', True); g.tecla('KeyJ', .05); g.espera(.75); g.segura('KeyQ', False)
ok(g.ev(gfr, 'cabeca') < h0, 'Q + golpe (mira alta) machuca a cabeça do guarda')
g.foto('combate_golpe')

# ---------- esquiva escapa do golpe ----------
g.ev("() => { for (const k in __dev.P.body.p) { const q = __dev.P.body.p[k]; q.hp = q.max; q.dis = false; q.bleed = 0; } __dev.P.stam = 1; __dev.P.act = null; __dev.P.st.agilidade = 40; }")
g.ev("() => { const G=__dev.GUARD, P=__dev.P; P.x=G.x-34; P.y=G.y; G.dir='l'; G.act = { k:'atk', t:0, dur:.6, hitAt:.3, heavy:false, aim:0, hit:false, ax:-1, ay:0, swung:true }; }")
antes = g.ev("() => Object.values(__dev.P.body.p).reduce((a, q) => a + q.hp, 0)")
g.segura('KeyA', True); g.tecla('Space', .05); g.espera(.6); g.segura('KeyA', False)
depois = g.ev("() => Object.values(__dev.P.body.p).reduce((a, q) => a + q.hp, 0)")
ok(abs(antes - depois) < .01, 'Espaço esquiva e o golpe não pega')

# ---------- ferimentos mudam o corpo ----------
g.ev("__dev.GUARD.x += 600; __dev.GUARD.home = {x: __dev.GUARD.x, y: __dev.GUARD.y}")
g.ev("__dev.hurt('pernaD', .3)"); g.espera(.2)
x0 = g.ev('__dev.P.x'); g.segura('KeyD', True); g.espera(1); g.segura('KeyD', False); manca = g.ev('__dev.P.x') - x0
ok(g.ev('__dev.P.leg') and manca > 10, 'perna ferida: manca e anda mais devagar (%.0f px em 1 s)' % manca)
g.ev("__dev.hurt('bracoE', .2)"); g.espera(.2); ok(g.ev('__dev.P.arm'), 'braço esquerdo muito ferido vai para a tipoia')
g.foto('combate_ferido')
g.ev("__dev.hurt('cabeca', .2)"); g.espera(.6)
ok(float(g.ev("getComputedStyle(document.getElementById('ferida')).opacity")) > .2, 'cabeça ferida escurece a vista')
# sangrar e enfaixar
g.ev("__dev.hurt('pernaE', .5, true)"); g.espera(.3)
ok(g.ev("document.getElementById('dicaTexto').textContent").startswith('Enfaixar'), 'sangrando aparece a dica de enfaixar')
b0 = g.ev('__dev.P.body.blood'); g.espera(1.5); ok(g.ev('__dev.P.body.blood') < b0, 'sangrando o sangue vai baixando')
rags = g.ev('__dev.P.rags'); g.tecla('KeyE'); g.espera(3.5)
ok(g.ev('__dev.P.body.p.pernaE.bleed') == 0 and g.ev('__dev.P.body.p.pernaE.band') == 1 and g.ev('__dev.P.rags') == rags - 1, 'E enfaixa: para de sangrar e gasta um pano')
g.foto('combate_enfaixado')
# as duas pernas inutilizadas: se arrasta
g.ev("__dev.hurt('pernaE', -.2); __dev.hurt('pernaD', -.2)"); g.espera(.8)
x0 = g.ev('__dev.P.x'); g.segura('KeyD', True); g.espera(1.2); g.segura('KeyD', False)
ok(g.ev('__dev.P.crawl') and g.ev('__dev.P.lieA') > .9 and 3 < g.ev('__dev.P.x') - x0 < 40, 'as duas pernas inutilizadas: se arrasta devagar')
g.foto('combate_rasteja')
g.ev("() => { for (const k of ['pernaE','pernaD']) { const q = __dev.P.body.p[k]; q.hp = q.max; q.dis = false; } }"); g.espera(1.3)
ok(not g.ev('__dev.P.crawl') and g.ev('__dev.P.lieA') < .1, 'pernas boas de novo: levanta')

# ---------- ficha do corpo ----------
g.tecla('KeyF'); g.espera(.3)
txt = g.ev("document.getElementById('menus').innerText")
ok('Cabeça' in txt and 'Atributos' in txt and 'Bloqueio' in txt, 'F abre a ficha do corpo (partes, atributos, habilidades)')
g.foto('combate_ficha'); g.tecla('Escape'); g.espera(.3)

# ---------- desmaiar e acordar ----------
g.ev("() => { const G=__dev.GUARD; __dev.resetGuard(); }"); g.espera(.2)
g.ev("() => { const P=__dev.P, G=__dev.GUARD; P.x=G.home.x-30; P.y=G.home.y; }")
t0 = g.ev('__dev.G.t')
g.ev("() => { const q=__dev.P.body.p.tronco; q.hp = 1; __dev.P.body.calm = 0; }")
g.ev("() => { const G=__dev.GUARD; G.state='luta'; G.cd=0; G.st.pesadas=90; G.st.forca=90; }")
for _ in range(40):
    if g.ev('__dev.P.ko'): break
    g.espera(.25)
ok(g.ev('__dev.P.ko'), 'tronco zerado: o fugitivo cai desacordado')
g.espera(2.2); ok(g.ev("document.getElementById('apagao').classList.contains('on')"), 'a tela escurece')
g.foto('combate_apagao')
for _ in range(60):
    if not g.ev('__dev.P.ko'): break
    g.espera(.25)
ok(not g.ev('__dev.P.ko') and g.ev('__dev.G.t') - t0 > 120, 'acorda horas depois')
ok(g.ev("Math.hypot(__dev.P.x - __dev.GUARD.home.x, __dev.P.y - __dev.GUARD.home.y)") > 250, 'acorda longe do guarda')
ok(g.ev('!!__dev.P.chain') and g.ev('__dev.G.fuga') == 'preso' and g.ev('__dev.under()'), 'derrubado pelas Correntes: acorda de volta na galeria, acorrentado')
g.espera(1.5); g.foto('combate_acorda')
g.ev("() => { __dev.P.chain = null; __dev.G.fuga = 'fora'; }")

# ---------- derrubar o guarda, pegar o porrete, salvar e carregar ----------
g.ev("() => { __dev.resetGuard(); const P=__dev.P, G=__dev.GUARD; for (const k in P.body.p) { const q=P.body.p[k]; q.hp=q.max; q.dis=false; } P.x=G.home.x-30; P.y=G.home.y; G.state='posto'; G.cd=99; }")
g.ev("() => { const q = __dev.GUARD.body.p.tronco; q.hp = 2; }")
for _ in range(8):
    if g.ev('__dev.GUARD.ko'): break
    g.ev("() => { const P=__dev.P, G=__dev.GUARD; P.x=G.x-30; P.y=G.y; P.dir='r'; P.stam=1; P.act=null; G.cd=99; G.blocking=false; G.st.esquiva=1; G.st.bloqueio=1; }")
    g.tecla('KeyK', .05); g.espera(1.1)
ok(g.ev('__dev.GUARD.ko'), 'golpe no guarda quase sem fôlego derruba ele')
POR = "__dev.ITEMS.filter(i => i.k === 'porrete')"
ok(len(g.ev(POR)) == 1 and g.ev('__dev.GUARD.wpn') == 'punho', 'o guarda caído solta o porrete')
it = g.ev(POR + '[0]')
g.ev('([x,y]) => { __dev.P.x = x - 6; __dev.P.y = y; }', [it['x'], it['y']]); g.espera(.3)
ok(g.ev("document.getElementById('dicaTexto').textContent").startswith('Pegar o porrete'), 'perto do porrete aparece a dica')
g.tecla('KeyE'); g.espera(.3)
ok(g.ev('__dev.P.wpn') == 'porrete' and len(g.ev(POR)) == 0, 'E pega o porrete')
g.foto('combate_porrete')
g.ev('__dev.save(3)'); d = json.loads(g.ev("localStorage.getItem('rahal-slot3')"))
ok(d['v'] == 4 and d['wpn'] == 'porrete' and 'corpo' in d and 'st' in d, 'o save leva corpo, atributos e arma (versão 4)')
g.ev("__dev.P.wpn = 'punho'; __dev.hurt('bracoD', .1)"); g.ev('__dev.load(3)'); g.espera(.3)
ok(g.ev('__dev.P.wpn') == 'porrete' and g.ev(fr, 'bracoD') > .5, 'carregar devolve o porrete e o corpo de quando salvou')
# save antigo (versão 1) ainda carrega
velho = {'v': 1, 'when': 1, 'x': 1400, 'y': 2200, 'dir': 'd', 't': 400, 'disc': '', 'seen': [], 'giants': False, 'zoomIdx': 1, 'place': 'Planície de Sal', 'day': 1}
g.ev("t => localStorage.setItem('rahal-slot2', t)", json.dumps(velho)); g.ev('__dev.load(2)'); g.espera(.3)
ok(g.ev('__dev.P.x') == 1400 and g.ev('__dev.P.wpn') == 'punho' and g.ev(fr, 'tronco') == 1, 'save da versão 1 (0.1.0) carrega com o corpo inteiro')
e = sem_erros(g); ok(not e, 'console sem erros ' + (str(e[:5]) if e else ''))
g.fecha()
print('\nFALHAS:', len(falhas))
sys.exit(1 if falhas else 0)
