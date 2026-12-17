"""A fuga da mina (Etapa 3): começar acorrentado, o desabamento, a fresta só agachado, luz e escuro, barulho,
forçar a argola, o rádio do morto, os trapos, a picareta, ser pego e voltar para a corrente, sair pela fresta e
pela boca, o sino da troca de turno e o save versão 3."""
import sys, json, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
falhas = []
def ok(cond, msg):
    print(('OK   ' if cond else 'FALHA ') + msg)
    if not cond: falhas.append(msg)
TS = 32
def tile(eixo): return g.ev('__dev.P.' + eixo) / TS
def cura(): g.ev("() => { const P=__dev.P; for (const k in P.body.p) { const q=P.body.p[k]; q.hp=q.max; q.dis=false; q.bleed=0; } P.body.blood=1; P.stam=1; P.act=null; }")
# tira os guardas da mina do caminho (cada teste chama de volta quem precisa)
LONGE = "() => { for (const g of [__dev.RONDA, __dev.SENT]) { g.route = null; g.state = 'posto'; g.sleeper = false; g.sleep = false; g.x = g.home.x = 36*32; g.y = g.home.y = 25*32; g.hear = null; } }"

g = Jogo(960, 540)
# ---------- começo: acorrentado, desabamento, a argola solta ----------
g.ev('__dev.newGame(1, true)'); g.espera(.4)
ok(g.ev('!!__dev.P.chain') and g.ev('__dev.G.fuga') == 'intro' and g.ev('__dev.under()'), 'jogo novo começa acorrentado na galeria')
ok(g.ev("document.getElementById('apagao').classList.contains('on')"), 'começa com a tela escura e o texto da mina')
g.chao(); g.espera(3.5)
x0 = g.ev('__dev.P.x'); g.segura('KeyD', True); g.espera(2); g.segura('KeyD', False)
dx = g.ev('__dev.P.x') - x0
ok(0 < dx < 60, 'a corrente segura o fugitivo perto da argola (%.0f px)' % dx)
g.foto('fuga_corrente')
for _ in range(40):
    if not g.ev('!!__dev.P.chain'): break
    g.espera(.25)
ok(not g.ev('!!__dev.P.chain') and g.ev('__dev.G.fuga') == 'solto', 'o desabamento solta a argola')

# ---------- a fresta: em pé não passa, agachado passa ----------
g.ev(LONGE)
g.ev('__dev.tp(10.5, 30.2)'); g.espera(.3)
g.segura('KeyS', True); g.espera(1.5); g.segura('KeyS', False)
ok(tile('y') < 31, 'em pé não entra na fresta (y %.1f)' % tile('y'))
ok('agachado' in g.ev("document.getElementById('aviso').textContent"), 'aparece o aviso: só dá para passar agachado')
g.segura('ControlLeft', True); g.segura('KeyS', True); g.espera(7); g.segura('KeyS', False)
ok(tile('y') > 37.5, 'agachado atravessa a fresta até o túnel velho (y %.1f)' % tile('y'))
g.foto('fuga_fresta')
g.segura('ControlLeft', False)

# ---------- luz e escuro ----------
claro = g.ev('__dev.lit(15*32, 24.2*32)'); escuro = g.ev('__dev.lit(10.5*32, 46*32)')
ok(escuro < .6 and claro > escuro + .2, 'a luz muda o quanto você aparece (escuro %.2f, perto do lampião %.2f)' % (escuro, claro))
# o mesmo guarda, olhando para você a 110 px: no escuro não vê, na luz vê
def ve(px, py, gx, gy, dirg):
    g.ev(LONGE); cura()
    g.ev("([gx,gy,d]) => { const S=__dev.SENT; S.x=S.home.x=gx; S.y=S.home.y=gy; S.dir=S.homeDir=d; S.state='posto'; S.cone=true; S.met=false; }", [gx, gy, dirg])
    g.ev("([x,y]) => { __dev.P.x=x; __dev.P.y=y; }", [px, py]); g.espera(.6)
    return g.ev('__dev.SENT.state') in ('alerta', 'luta')
ok(not ve(10.5*TS, 48.6*TS, 10.5*TS, 45.2*TS, 'd'), 'no túnel escuro o guarda não vê quem está a 110 px')
g.ev(LONGE); g.espera(.3)
ok(ve(15*TS, 24.2*TS, 15*TS - 110, 24.2*TS, 'r'), 'debaixo do lampião o mesmo guarda vê na hora')
g.foto('fuga_visto')

# ---------- barulho: o guarda vai ver ----------
g.ev(LONGE); cura(); g.espera(.3)
g.ev("() => { const S=__dev.SENT; S.x=S.home.x=30*32; S.y=S.home.y=47*32; S.dir=S.homeDir='l'; }")
g.ev("() => { __dev.P.x = 13*32; __dev.P.y = 46.6*32; }"); g.espera(.3)
g.ev('__dev.noise(25*32, 46.7*32, 260)'); g.espera(.3)
ok(g.ev('__dev.SENT.state') == 'investigar', 'um barulho perto faz o guarda ir ver')
ok(g.ev('__dev.SENT.mark') == '?', 'aparece a marca de dúvida em cima dele')
g.espera(4)
ok(g.ev('Math.hypot(__dev.SENT.x - 25*32, __dev.SENT.y - 46.7*32)') < 120, 'o guarda anda até o barulho pelos túneis')
g.ev(LONGE)
# correr faz mais barulho do que andar agachado
g.ev("() => { const S=__dev.SENT; S.x=S.home.x=30*32; S.y=S.home.y=47*32; S.state='posto'; S.hear=null; }")
g.ev("() => { __dev.P.x = 23*32; __dev.P.y = 47*32; }"); g.segura('ControlLeft', True); g.espera(.2)
g.segura('KeyA', True); g.espera(1.2); g.segura('KeyA', False); g.segura('ControlLeft', False); g.espera(.2)
ok(g.ev('__dev.SENT.state') == 'posto', 'agachado, o guarda não ouve os passos')
g.ev("() => { __dev.P.x = 23*32; __dev.P.y = 47*32; }"); g.segura('ShiftLeft', True)
g.segura('KeyA', True); g.espera(1.0); g.segura('KeyA', False); g.segura('ShiftLeft', False); g.espera(.2)
ok(g.ev('__dev.SENT.state') in ('investigar', 'alerta', 'luta'), 'correndo, o guarda ouve os passos')

# ---------- o sentinela cochila; o sino manda a ronda para o salão ----------
g.ev('__dev.newGame(2, true)'); g.espera(.4); g.chao()
g.ev("() => { const S=__dev.SENT; S.sleep = true; S.sleepT = 99; }")
g.ev("() => { __dev.P.chain = null; __dev.G.intro = null; __dev.G.fuga = 'solto'; document.getElementById('apagao').className=''; __dev.P.x = __dev.SENT.x + 60; __dev.P.y = __dev.SENT.y; }"); g.espera(.6)
ok(g.ev('__dev.SENT.state') == 'posto' and g.ev('__dev.SENT.mark') == 'z', 'o sentinela cochilando não vê quem passa perto')
g.foto('fuga_cochilo')
g.ev("() => { __dev.P.x = 14*32; __dev.P.y = 27*32; __dev.RONDA.x = 31.6*32; __dev.RONDA.y = 37*32; __dev.RONDA.state='ronda'; }"); g.espera(.3)
g.ev('__dev.bell()'); g.espera(.3)
ok(g.ev('__dev.RONDA.state') == 'turno', 'o sino toca e a ronda vai trocar de turno')
g.espera(8)
ok(g.ev('Math.hypot(__dev.RONDA.x - 29.9*32, __dev.RONDA.y - 46.2*32)') < 40, 'a ronda chega ao salão pelos túneis')

# ---------- forçar a argola faz barulho; acorrentado, o guarda só dá bronca ----------
g.ev('__dev.newGame(3, true)'); g.espera(.4); g.chao()
g.ev("() => { __dev.G.intro = null; __dev.G.fuga = 'preso'; document.getElementById('apagao').className=''; }")
g.ev(LONGE)
g.ev("() => { const R=__dev.RONDA; R.x=R.home.x=18*32; R.y=R.home.y=27*32; R.dir=R.homeDir='l'; R.cone=true; }"); g.espera(.3)
ok(g.ev("document.getElementById('dicaTexto').textContent") == 'Forçar a argola', 'acorrentado aparece a dica de forçar a argola')
g.tecla('KeyE'); g.espera(.3)
p1 = g.ev('__dev.P.chain.prog')
ok(p1 > 0 and g.ev('__dev.RONDA.state') == 'investigar', 'forçar a argola faz barulho e a ronda vem ver')
for _ in range(30):
    if g.ev('__dev.RONDA.state') == 'volta': break
    g.espera(.3)
ok(g.ev('__dev.RONDA.state') == 'volta' and g.ev('__dev.P.chain.prog') < p1, 'vendo você preso, ela só dá bronca e a argola volta a firmar')
g.foto('fuga_bronca')
g.ev(LONGE)
for _ in range(20):
    if not g.ev('!!__dev.P.chain'): break
    g.ev('() => { __dev.P.act = null; }'); g.tecla('KeyE'); g.espera(.25)
ok(not g.ev('!!__dev.P.chain') and g.ev('__dev.G.fuga') == 'solto', 'forçando várias vezes a argola sai da pedra')

# ---------- o morto, os trapos e a picareta ----------
g.ev("() => { const D = __dev.INTER.find(i => i.id === 'morto'); __dev.P.x = D.x + 20; __dev.P.y = D.y; }"); g.espera(.3)
ok(g.ev("document.getElementById('dicaTexto').textContent") == 'Revistar o morto', 'perto do morto aparece a dica')
g.tecla('KeyE'); g.espera(.3)
ok(g.ev('__dev.P.radio') and g.ev("__dev.INTER.find(i => i.id === 'morto').off"), 'revistar o morto dá o rádio (uma vez só)')
r0 = g.ev('__dev.P.rags')
g.ev("() => { const D = __dev.INTER.find(i => i.id === 'trapos'); __dev.P.x = D.x; __dev.P.y = D.y + 18; }"); g.espera(.3)
g.tecla('KeyE'); g.espera(.3)
ok(g.ev('__dev.P.rags') == r0 + 2, 'a caixa do depósito dá mais dois trapos')
g.ev("() => { const I = __dev.ITEMS.find(i => i.k === 'picareta'); __dev.P.x = I.x - 6; __dev.P.y = I.y; }"); g.espera(.3)
ok(g.ev("document.getElementById('dicaTexto').textContent") == 'Pegar a picareta', 'perto da picareta aparece a dica')
g.tecla('KeyE'); g.espera(.3)
ok(g.ev('__dev.P.wpn') == 'picareta', 'E pega a picareta')
g.foto('fuga_picareta')

# ---------- save versão 3 ----------
g.ev('__dev.save(3)'); d = json.loads(g.ev("localStorage.getItem('rahal-slot3')"))
ok(d['v'] == 3 and d.get('fuga') == 'solto' and d.get('radio') and d['wpn'] == 'picareta', 'o save leva a fuga, o rádio e a picareta (versão 3)')
g.ev("() => { __dev.P.radio = false; __dev.P.wpn = 'punho'; }"); g.ev('__dev.load(3)'); g.espera(.3)
ok(g.ev('__dev.P.radio') and g.ev('__dev.P.wpn') == 'picareta' and not g.ev('!!__dev.P.chain'), 'carregar devolve o rádio, a picareta e você solto')
velho = {'v': 2, 'when': 1, 'x': 1400, 'y': 2200, 'dir': 'd', 't': 400, 'disc': '', 'seen': [], 'giants': False, 'zoomIdx': 1, 'place': 'Planície de Sal', 'day': 1}
g.ev("t => localStorage.setItem('rahal-slot2', t)", json.dumps(velho)); g.ev('__dev.load(2)'); g.espera(.3)
ok(g.ev('__dev.P.x') == 1400 and g.ev('__dev.G.fuga') == 'fora' and not g.ev('!!__dev.P.chain'), 'save da versão 2 (0.2.0) carrega do lado de fora, já fugido')

# ---------- ser pego: volta para a corrente e perde o que tinha na mão ----------
g.ev('__dev.load(3)'); g.espera(.3); g.ev(LONGE); cura()
g.ev("() => { const S=__dev.SENT; S.x=S.home.x=30*32; S.y=S.home.y=47*32; S.dir='l'; S.wpn='porrete'; S.state='luta'; S.cd=0; S.st.forca=90; S.st.pesadas=90; __dev.P.x = 30*32 - 30; __dev.P.y = 47*32; }")
g.ev("() => { const q=__dev.P.body.p.tronco; q.hp = 1; __dev.P.body.calm = 0; }")
for _ in range(40):
    if g.ev('__dev.P.ko'): break
    g.espera(.25)
ok(g.ev('__dev.P.ko'), 'o guarda da mina derruba o fugitivo')
for _ in range(60):
    if not g.ev('__dev.P.ko'): break
    g.espera(.25)
ok(g.ev('!!__dev.P.chain') and g.ev('__dev.G.fuga') == 'preso' and g.ev('__dev.P.wpn') == 'punho', 'pego: acorda acorrentado na galeria e sem a picareta')
ok(any(i['k'] == 'picareta' for i in g.ev('__dev.ITEMS')), 'a picareta volta para o depósito')
g.espera(1); g.foto('fuga_pego')

# ---------- sair: pela fresta do túnel velho e pela boca da mina ----------
g.ev("() => { __dev.P.chain = null; __dev.G.fuga = 'solto'; }"); g.ev(LONGE); cura()
g.ev('__dev.tp(10.5, 54.5)'); g.segura('ControlLeft', True); g.espera(.2)
g.segura('KeyS', True)
for _ in range(30):
    if g.ev('__dev.G.fuga') == 'fora': break
    g.espera(.3)
g.segura('KeyS', False); g.segura('ControlLeft', False)
ok(g.ev('__dev.G.fuga') == 'fora' and not g.ev('__dev.under()'), 'agachado, a fresta do túnel velho leva para fora (y %.1f)' % tile('y'))
g.espera(1); g.foto('fuga_fora_fresta')
g.ev('__dev.load(3)'); g.espera(.3); g.ev(LONGE); cura()
g.ev("() => { __dev.G.fuga = 'solto'; __dev.G.flags.saiu = 0; }")
g.ev('__dev.tp(33.9, 54)'); g.espera(.3); g.segura('KeyS', True)
for _ in range(30):
    if g.ev('__dev.G.fuga') == 'fora': break
    g.espera(.3)
g.segura('KeyS', False)
ok(g.ev('__dev.G.fuga') == 'fora' and tile('y') > 58, 'pela boca também dá para sair (y %.1f)' % tile('y'))
ok('trilha' in g.ev("document.getElementById('aviso').textContent"), 'lá fora aparece o aviso da trilha para o sul')
g.espera(1.2); g.foto('fuga_fora_boca')

e = sem_erros(g); ok(not e, 'console sem erros ' + (str(e[:5]) if e else ''))
g.fecha()
print('\nFALHAS:', len(falhas))
sys.exit(1 if falhas else 0)
