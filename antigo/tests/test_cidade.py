"""Cidade, parte A (Etapa 4): mochila em grade com peso, vestir roupa, usar itens, loja (comprar e vender), sucata,
fome, sede e sono, poço e cantil, catar sucata, clínica, tala, cama alugada, largar e pegar do chão, controle de Xbox
na mochila e save v4 (com a conversão de um save v3)."""
import sys, json, os; sys.path.insert(0, os.path.dirname(__file__))
from comum import *
falhas = []
def ok(cond, msg):
    print(('OK   ' if cond else 'FALHA ') + msg)
    if not cond: falhas.append(msg)

g = Jogo(1280, 720, pad=True)
g.ev('__dev.newGame(1)'); g.espera(1)
inv = lambda: g.ev('__dev.inv()')
ok('trapos:3' in inv() and 'radio:1' in inv(), 'começa com trapos e o rádio na mochila: %s' % inv())

# ---------- abrir a mochila e mover um item (teclado) ----------
g.ev("() => { __dev.give('pao'); __dev.give('colete'); }")
g.tecla('Tab'); g.espera(.3)
ok(g.ev('__dev.BAG.open'), 'Tab abre a mochila')
pos = lambda id: g.ev("id => { const o = __dev.P.inv.list.find(o => o.id === id); return o ? [o.x, o.y] : null; }", id)
p0 = pos('pao')
g.ev("([x,y]) => { __dev.BAG.panel='bag'; __dev.BAG.cx=x; __dev.BAG.cy=y; }", p0)
g.tecla('Enter'); g.espera(.1)
ok(g.ev('!!__dev.BAG.held'), 'Enter pega o pão')
g.ev("() => { __dev.BAG.cx = 4; __dev.BAG.cy = 2; }"); g.tecla('Enter'); g.espera(.1)
ok(pos('pao') == [4, 2], 'e solta em outro lugar da grade (%s)' % pos('pao'))
g.foto('cidade_mochila')

# ---------- vestir o colete: muda o desenho e segura golpe no tronco ----------
pc = pos('colete'); g.ev("([x,y]) => { __dev.BAG.cx=x; __dev.BAG.cy=y; }", pc); g.tecla('KeyU'); g.espera(.1)
ok(g.ev('__dev.P.eq.tronco') == 'colete', 'U veste o colete')
ok('colete' in g.ev('__dev.P.palId'), 'o desenho do fugitivo muda com o colete (%s)' % g.ev('__dev.P.palId'))
ok(g.ev("__dev.P.armor('tronco')") > .2 and g.ev("__dev.P.armor('cabeca')") == 0, 'o colete protege o tronco e não a cabeça')

# ---------- comer pelo menu da mochila ----------
g.ev("__dev.need('fome', .8)")
g.ev("() => { const o = __dev.P.inv.list.find(o => o.id === 'pao'); __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }"); g.tecla('KeyU'); g.espera(.1)
ok(g.ev('__dev.P.need.fome') < .5 and 'pao' not in str(inv()), 'comer o pão mata a fome (%.2f)' % g.ev('__dev.P.need.fome'))
g.tecla('Escape'); g.espera(.3)
ok(not g.ev('__dev.BAG.open'), 'Esc fecha a mochila')

# ---------- fome e sede aparecem na tela só quando importam ----------
g.ev("() => { __dev.need('fome', .2); __dev.need('sede', .2); }"); g.espera(.3)
ok('on' not in g.ev("document.getElementById('n_fome').className"), 'sem fome, a barra fica escondida')
g.ev("__dev.need('sede', .8)"); g.espera(.3)
ok('on' in g.ev("document.getElementById('n_sede').className"), 'com sede, a barra de sede aparece')
ok(not any(ch.isdigit() for ch in g.ev("document.getElementById('hud').innerText")), 'nenhum número no HUD')
g.foto('cidade_sede')
t0 = g.ev('__dev.P.need.sono'); g.espera(3)
ok(g.ev('__dev.P.need.sono') > t0, 'o sono sobe com o tempo')

# ---------- poço e cantil ----------
g.ev("__dev.give('cantil')")
g.ev('__dev.tp(298, 179.6)'); g.chao(); g.espera(.4)
ok('Beber' in g.ev("document.getElementById('dicaTexto').textContent"), 'perto do poço aparece "Beber água do poço"')
g.tecla('KeyE'); g.espera(.3)
ok(g.ev('__dev.P.need.sede') < .01, 'beber no poço mata a sede')
ok('cantil:1/4' in inv(), 'e enche o cantil (%s)' % inv())

# ---------- loja: comprar e vender ----------
g.ev('__dev.cash(100)'); g.ev('__dev.tp(291, 176.4)'); g.chao(); g.espera(.3)
ok('Negociar' in g.ev("document.getElementById('dicaTexto').textContent"), 'perto da Dona Celeste aparece "Negociar"')
g.tecla('KeyE'); g.espera(.4)
ok(g.ev('__dev.BAG.open') and g.ev('__dev.BAG.ctx.shop') is not None, 'E abre a loja ao lado da mochila')
g.foto('cidade_loja')
com0 = g.ev('__dev.P.st.comercio')
g.ev("() => { const s = __dev.BAG.ctx.shop, o = s.list.find(o => o.id === 'tamaras'); __dev.BAG.panel = 'shop'; __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }")
g.tecla('KeyU'); g.espera(.1)
ok(g.ev('__dev.count("tamaras")') == 1 and g.ev('__dev.P.sucata') < 100, 'comprar tâmaras gasta sucata (%d)' % g.ev('__dev.P.sucata'))
g.ev("__dev.give('cobre')"); s0 = g.ev('__dev.P.sucata')
g.ev("() => { const o = __dev.P.inv.list.find(o => o.id === 'cobre'); __dev.BAG.panel = 'bag'; __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }")
g.tecla('KeyU'); g.espera(.1)
ok(g.ev('__dev.P.sucata') > s0 and g.ev('__dev.count("cobre")') == 0, 'vender o fio de cobre dá sucata (%d -> %d)' % (s0, g.ev('__dev.P.sucata')))
ok(g.ev('__dev.P.st.comercio') > com0, 'comprar e vender treina Comércio')
g.ev("() => { const o = __dev.P.inv.list.find(o => o.id === 'radio'); __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }"); g.tecla('KeyU'); g.espera(.1)
ok(g.ev('__dev.count("radio")') == 1, 'ninguém compra o rádio')
g.ev('__dev.cash(0)')
g.ev("() => { const s = __dev.BAG.ctx.shop, o = s.list.find(o => o.id === 'colete'); __dev.BAG.panel = 'shop'; __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }")
g.tecla('KeyU'); g.espera(.1)
ok('Falta sucata' in g.ev('__dev.BAG.msg'), 'sem sucata, a loja não vende')
g.tecla('Escape'); g.espera(.3)

# ---------- mochila de lona: grade maior ----------
g.ev("__dev.give('lona')")
g.tecla('Tab'); g.espera(.2)
g.ev("() => { const o = __dev.P.inv.list.find(o => o.id === 'lona'); __dev.BAG.panel = 'bag'; __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }"); g.tecla('KeyU'); g.espera(.1)
ok(g.ev('__dev.P.eq.mochila') == 'lona' and g.ev('__dev.P.inv.gw') == 7, 'vestir a mochila de lona aumenta a grade (%dx%d)' % (g.ev('__dev.P.inv.gw'), g.ev('__dev.P.inv.gh')))
g.tecla('Escape'); g.espera(.2)

# ---------- peso: carregado demais não corre ----------
g.ev('__dev.tp(200, 150)'); g.chao()
for _ in range(10): g.ev("__dev.give('chapa')")
pz = g.ev('__dev.peso()')
ok(pz['r'] > 1 and not pz['canRun'], 'dez chapas de metal pesam demais (carga %.2f)' % pz['r'])
x0 = g.ev('__dev.P.x'); g.segura('ShiftLeft', True); g.segura('KeyD', True); g.espera(1); g.segura('KeyD', False); g.segura('ShiftLeft', False)
dx_pesado = g.ev('__dev.P.x') - x0
g.ev("() => { __dev.P.inv.list = __dev.P.inv.list.filter(o => o.id !== 'chapa'); }"); g.espera(.2)
x0 = g.ev('__dev.P.x'); g.segura('ShiftLeft', True); g.segura('KeyD', True); g.espera(1); g.segura('KeyD', False); g.segura('ShiftLeft', False)
dx_leve = g.ev('__dev.P.x') - x0
ok(dx_leve > dx_pesado * 1.8, 'leve corre bem mais longe que pesado (%.0f contra %.0f)' % (dx_leve, dx_pesado))

# ---------- largar no chão e pegar de volta ----------
g.ev("__dev.give('faca')"); g.espera(.2)
g.tecla('Tab'); g.espera(.2)
g.ev("() => { const o = __dev.P.inv.list.find(o => o.id === 'faca'); __dev.BAG.panel = 'bag'; __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }"); g.tecla('KeyG'); g.espera(.1)
g.tecla('Escape'); g.espera(.3)
ok(g.ev('__dev.count("faca")') == 0 and any(i['k'] == 'faca' for i in g.ev('__dev.ITEMS')), 'G larga a faca no chão')
g.ev("() => { const i = __dev.ITEMS.find(i => i.k === 'faca'); __dev.P.x = i.x; __dev.P.y = i.y; }"); g.espera(.3)
ok('faca' in g.ev("document.getElementById('dicaTexto').textContent"), 'perto da faca aparece "Pegar a faca"')
g.tecla('KeyE'); g.espera(.2)
ok(g.ev('__dev.P.wpn') == 'faca', 'com a mão vazia, a faca vai direto para a mão')
g.foto('cidade_faca')

# ---------- catar sucata ----------
g.ev('__dev.tp(170.5, 154)'); g.chao(); g.espera(.3)
ok('Catar' in g.ev("document.getElementById('dicaTexto').textContent"), 'perto do monte aparece "Catar sucata"')
n0 = g.ev('__dev.P.inv.list.reduce((s, o) => s + (o.q || 1), 0)'); col0 = g.ev('__dev.P.st.coleta')
g.tecla('KeyE'); g.espera(3.8)
ok(g.ev('__dev.P.inv.list.reduce((s, o) => s + (o.q || 1), 0)') > n0 or g.ev('__dev.ITEMS.length') > 1, 'catar acha coisas no meio da ferrugem (%s)' % inv())
ok(g.ev('__dev.P.st.coleta') > col0, 'catar treina Coleta')
ok('revirada' in g.ev("document.getElementById('dicaTexto').textContent"), 'no mesmo dia o monte fica revirado')

# ---------- perna quebrada: se arrasta; com tala, volta a andar ----------
g.ev("() => { __dev.hurt('pernaE', 0); __dev.hurt('pernaD', 0); }"); g.espera(.4)
ok(g.ev('__dev.effects(__dev.P.body).crawl'), 'as duas pernas quebradas: se arrasta')
g.ev("__dev.give('tala')"); g.tecla('Tab'); g.espera(.2)
g.ev("() => { const o = __dev.P.inv.list.find(o => o.id === 'tala'); __dev.BAG.panel = 'bag'; __dev.BAG.cx = o.x; __dev.BAG.cy = o.y; }"); g.tecla('KeyU'); g.espera(.1)
g.tecla('Escape'); g.espera(.4)
ok(not g.ev('__dev.effects(__dev.P.body).crawl') and g.ev('__dev.effects(__dev.P.body).limp'), 'com tala numa perna, levanta e anda mancando')

# ---------- clínica ----------
g.ev('__dev.cash(200)'); g.ev('__dev.tp(297, 194.6)'); g.chao(); g.espera(.3)
ok('curandeira' in g.ev("document.getElementById('dicaTexto').textContent"), 'perto da curandeira aparece "Falar com a curandeira"')
g.tecla('KeyE'); g.espera(.3)
g.foto('cidade_clinica')
t0 = g.ev('__dev.G.t'); g.tecla('Enter'); g.espera(.5)
ok(g.ev('__dev.P.sucata') < 200 and g.ev('__dev.G.t') >= t0 + 119, 'tratar na clínica custa sucata e leva duas horas')
ok(not g.ev('__dev.effects(__dev.P.body).crawl') and g.ev('__dev.P.body.p.pernaD.tala') == 1, 'a curandeira põe tala na perna quebrada')
g.espera(3.8)

# ---------- cama alugada ----------
g.ev('__dev.setHour(21)'); g.ev("__dev.need('sono', .9)"); g.ev('__dev.tp(288.3, 188.6)'); g.chao(); g.espera(.3)
ok('cama' in g.ev("document.getElementById('dicaTexto').textContent"), 'na pousada aparece "Alugar uma cama"')
g.tecla('KeyE'); g.espera(.3); s0 = g.ev('__dev.P.sucata'); g.tecla('Enter'); g.espera(.6)
ok(g.ev('__dev.P.sucata') == s0 - 15 and g.ev('__dev.P.need.sono') == 0, 'dormir custa 15 de sucata e tira o sono')
ok(5.9 <= g.ev('__dev.stats().hour') <= 6.5, 'acorda de manhã (%.1f h)' % g.ev('__dev.stats().hour'))
g.foto('cidade_dormir'); g.espera(4)

# ---------- controle de Xbox: Select abre, direcional anda, X usa, B fecha ----------
g.ev("() => { __dev.give('tamaras'); __dev.need('fome', .9); }")
pad_botao(g, 'select'); g.espera(.2)
ok(g.ev('__dev.BAG.open'), 'Select abre a mochila no controle')
g.ev("() => { __dev.BAG.panel = 'bag'; __dev.BAG.cx = 0; __dev.BAG.cy = 0; }")
alvo = pos('tamaras')
for _ in range(alvo[0]): pad_botao(g, 'right')
for _ in range(alvo[1]): pad_botao(g, 'down')
ok([g.ev('__dev.BAG.cx'), g.ev('__dev.BAG.cy')] == alvo, 'o direcional move o cursor até as tâmaras')
pad_botao(g, 'x'); g.espera(.1)
ok(g.ev('__dev.P.need.fome') < .9, 'X come as tâmaras')
pad_botao(g, 'left');
for _ in range(10): pad_botao(g, 'left')
ok(g.ev('__dev.BAG.panel') == 'eq', 'à esquerda da grade fica a roupa do corpo')
g.foto('cidade_controle')
pad_botao(g, 'b'); g.espera(.3)
ok(not g.ev('__dev.BAG.open'), 'B fecha a mochila')
g.espera(.5)
ok(not g.ev('__dev.P.dodging'), 'o B que fechou a mochila não vira esquiva')

# ---------- save v4: guarda mochila, roupa, sucata e necessidades ----------
g.ev('__dev.save(2)'); antes = sorted(inv()); suc = g.ev('__dev.P.sucata')
g.ev("() => { __dev.P.inv.list = []; __dev.P.eq = {}; __dev.cash(0); }")
g.ev('__dev.load(2)'); g.espera(.4)
ok(sorted(inv()) == antes and g.ev('__dev.P.sucata') == suc and g.ev('__dev.P.eq.tronco') == 'colete' and g.ev('__dev.P.eq.mochila') == 'lona', 'carregar devolve mochila, roupa e sucata')
ok(g.ev("JSON.parse(localStorage.getItem('rahal-slot2')).v") == 4, 'o save está na versão 4')

# ---------- um save v3 (de antes desta versão) vira v4 ----------
v3 = {'v': 3, 'x': 152 * 32, 'y': 140 * 32, 'dir': 'd', 't': 900, 'disc': '', 'seen': [], 'giants': False, 'zoomIdx': 1, 'place': 'Posto 7', 'day': 1,
      'wpn': 'porrete', 'rags': 2, 'chao': [], 'fuga': 'fora', 'corrente': None, 'radio': True, 'flags': {'radio': 1, 'saiu': 1}, 'capt': 0}
g.ev("t => { document.getElementById('avisoMenu'); }", 1)
g.ev("t => localStorage.setItem('rahal-slot3', t)", json.dumps(v3))
g.ev('__dev.load(3)'); g.espera(.4)
ok('trapos:2' in inv() and 'radio:1' in inv() and g.ev('__dev.P.wpn') == 'porrete' and g.ev('__dev.P.sucata') == 0, 'save v3 convertido: trapos e rádio viram itens, porrete na mão (%s)' % inv())

e = sem_erros(g); ok(not e, 'console sem erros ' + (str(e[:5]) if e else ''))
g.fecha()
print('\nFALHAS:', len(falhas))
sys.exit(1 if falhas else 0)
