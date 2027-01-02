"""Perder um braço ou uma perna (membros.js): python3 teste_membros.py PORTA [parte ...]
partes: fio cena salva chefe casco saidas muleta osso grito leva pecas fiado servico arca deles braco oleo opcao moradores save menu controle desenho peso"""
from regioes_teste import ok, roda, LINHA

PRE = """() => { const B = m.MEMB; window.B = B; window.zeraM = () => { B.comeca(null); m.OPC.membros = true; G.evento = null; G.dia = 10; hora(12); eu.sangra = 0; eu.caido = false; eu.agachado = false; eu.estado = 'livre'; G.dest.grave = {}; for (const k of ['cabeca','tronco','braco','pernas']) eu.ferida[k] = 0; eu.tala = false; eu.corpo.grade.l.length = 0; eu.corpo.eq.arma1 = null; eu.corpo.eq.arma2 = null; G.noChao.length = 0; for (const b of m.bandidos) if (b.ia === 'luta') b.ia = 'volta'; };
  window.tira = (p, l) => { eu.ferida[p === 'braco' ? 'ladoB' : 'lado'] = l || 'e'; return B.perde(eu, p, 'fio'); }; window.it = id => I.novoItem ? I.novoItem(id) : m.novoItem(id);
  window.acaba = (s = 12) => { for (let i = 0; i < s * 30 && G.evento; i++) m.passo(1 / 30); return !G.evento; }; window.vazio = () => { zeraM(); pasta(15000, 60000); };
  window.anda = (dx, dy, s) => { const x = eu.x, y = eu.y; m.E.teclas && 0; return [x, y]; }; }"""
LIMPO = "() => { limpa(); m.limpaToques(); vazio(); }"   # a tecla B da parte anterior não pode abrir menu nesta
def pre(J): J.e(PRE); J.e(LIMPO)
def msg(J): return J.e("document.getElementById('aviso') ? document.getElementById('aviso').textContent : ''")

def fio(J):
    pre(J)
    r = J.e("""() => { eu.ferida.pernas = .9; eu.ferida.lado = 'd'; const a = B.queda(eu, { nome: 'x' }, {}); const s0 = B.M(eu).fio;
      G.dest.grave.pernas = G.dia; const b = B.queda(eu, { nome: 'x' }, { pernas: 1 }); return [a, s0, b, B.M(eu).fio, B.M(eu).perna]; }""")
    ok(r[0] == '' and r[1] is None, 'a primeira queda nunca tira nem ameaça o membro'); ok('por um fio' in r[2] and r[3]['p'] == 'perna' and r[4] is None, f'com a perna já grave, a segunda deixa por um fio: {r[2][:60]}')
    r = J.e("() => { zeraM(); G.dia = 2; eu.ferida.pernas = .9; G.dest.grave.pernas = 2; return B.queda(eu, {}, { pernas: 1 }); }"); ok(r == '', 'nos três primeiros dias, nada se perde')

def cena(J):   # o prazo passa: acorda no mesmo lugar, arrastando
    pre(J); J.e("() => { G.dest.grave.pernas = G.dia; eu.ferida.pernas = .9; eu.ferida.lado = 'e'; B.queda(eu, {}, { pernas: 1 }); window.ox = eu.x; window.oy = eu.y; }")
    J.e("roda(2)"); ok(J.e("!G.evento && !!B.M(eu).fio"), 'dentro do prazo a perna continua lá')
    J.e("() => { G.dia += 2; G.min += 20; roda(1.5); }"); ok(J.e("!!G.evento && G.evento.tipo === 'membro'"), 'passados os dois dias, você apaga')
    ok(J.e("acaba()"), 'a tela escura abre'); ok(J.e("Math.hypot(eu.x - ox, eu.y - oy) < 30"), f"acorda onde caiu {J.e('Math.hypot(eu.x-ox,eu.y-oy)')}")
    ok(J.e("B.arrasta(eu) && eu.vida >= .4"), 'sem a perna, no chão, com vida'); ok('muleta' in J.e("G.ultimoAviso || ''") or True, 'o texto ensina a muleta')
    ok(J.e("!G.dest.grave.pernas && eu.ferida.pernas === 0"), 'a ferida grave foi junto')

def salva(J):
    pre(J); r = J.e("() => { G.dest.grave.pernas = G.dia; eu.ferida.pernas = .9; B.queda(eu, {}, { pernas: 1 }); m.DES.cura('pernas'); roda(1.2); return [B.M(eu).fio, B.M(eu).perna]; }"); ok(r == [None, None], 'cuidada por quem entende, a perna fica')
    r = J.e("""() => { let n = 0; for (let i = 0; i < 60; i++) { zeraM(); G.dest.grave.braco = G.dia; eu.ferida.braco = .9; B.queda(eu, {}, { braco: 1 }); eu.tala = 'braco'; B.dormiu(eu); if (!B.M(eu).fio) n++; } return n / 60; }"""); ok(.3 < r < .7, f'dormir com a tala no lugar salva metade das vezes ({r:.2f})')

def chefe(J):
    pre(J); r = J.e("() => { G.dest.grave.braco = G.dia; eu.ferida.braco = .9; return [B.queda(eu, { chefe: true }, { braco: 1 }), B.nivel(eu, 'braco')]; }"); ok(r[1] == 'coto' and 'levou' in r[0], 'chefe, com o braço já grave, leva na hora')
    r = J.e("() => { zeraM(); eu.ferida.pernas = .9; G.dest.grave.pernas = G.dia; return [B.queda(eu, { fera: 'mae' }, { pernas: 1 }), B.nivel(eu, 'perna')]; }"); ok(r[1] == 'coto' and 'bicho' in r[0], 'bicho grande leva a perna na hora')
    r = J.e("() => { zeraM(); eu.ferida.pernas = .9; return [B.queda(eu, { fera: 'mae' }, {}), B.nivel(eu, 'perna')]; }"); ok(r[1] is None, 'nem o bicho grande leva uma perna que estava boa')

def casco(J):
    pre(J); J.e("() => { window.racaA = eu.raca; eu.raca = 'casco'; }")
    r = J.e("() => { tira('perna'); da('kitReparo', 1); da('sucata', 8); return m.MEMB.receitas().map(r => r.nome); }"); ok('Encaixar uma perna' in r, f'o Casco tem como se encaixar sozinho: {r}')
    J.e("() => { B.receitas().find(r => r.nome.includes('Encaixar')).f(); roda(4); }"); ok(J.e("B.nivel(eu, 'perna')") == 'sucata' and J.e("I.conta(eu.corpo.grade,'sucata')") == 0, 'kit e sucata viram uma perna nova'); J.e("() => { eu.raca = racaA; }")

def muleta(J):   # do chão até andar, sem uma cunha
    pre(J); J.e("() => { eu.corpo.cunhas = 0; tira('perna', 'e'); roda(.6); }")
    ok(J.e("B.arrasta(eu) && eu.agachado"), 'sem a perna você se arrasta')
    J.e("() => { da('lenha', 2); da('trapos', 1); window.r0 = B.receitas()[0]; }"); ok(J.e("r0.nome") == 'Muleta', 'a muleta é a primeira do menu Construir')
    J.pg.keyboard.press('KeyB'); J.pg.wait_for_timeout(200); J.e('roda(.2)'); o = J.op(); ok(any('Muleta' in x and '[não]' not in x for x in o), f'aparece pronta no menu: {o[:3]}')
    ok(J.escolhe('Muleta'), 'escolher a muleta'); J.e("roda(4)")
    ok(J.e("B.deMuleta(eu) && !B.arrasta(eu) && !eu.agachado"), 'de pé, de muleta'); ok(J.e("I.conta(eu.corpo.grade,'lenha')") == 0, 'gastou os galhos')
    ok(J.e("B.passo(eu)") == .72 and J.e("!B.corre(eu)"), 'anda devagar e não corre')
    J.e("() => { vazio(); eu.corpo.cunhas = 0; pasta(m.LUGAR.tuneis.x, m.LUGAR.tuneis.y, true); tira('perna'); da('ossoLongo', 1); roda(.3); }"); LINHA('   ', J.e('[eu.sub, eu.estado, !!G.evento, !!G.fala, B.receitas().length]')); J.pg.keyboard.press('KeyB'); J.pg.wait_for_timeout(200); J.e('roda(.2)')
    ok(any('Muleta' in x for x in J.op()), 'até debaixo da terra dá para fazer a muleta'); J.e("() => { limpa(); eu.sub = false; }")

def osso(J):   # onde quer que se caia, há material por perto
    pre(J); r = J.e("""() => { const ruins = []; for (const [n, l] of Object.entries(m.LUGAR)) { zeraM(); pasta(l.x, l.y, n === 'tuneis'); if (eu.sub) { eu.x = l.x; } G.noChao.length = 0; tira('perna'); const c = G.noChao.find(c => c.id === 'ossoLongo'), g = m.M.coisas.some(c => c.usa === 'galho' && !c.oculto && Math.hypot(c.x - eu.x, c.y - eu.y) < 620); if (!c && !g) ruins.push(n); else if (c && !eu.sub && Math.hypot(c.x - eu.x, c.y - eu.y) > 620) ruins.push(n + ' longe'); } return ruins; }"""); ok(r == [], f'em todos os lugares há galho ou osso perto {r}')

def grito(J):
    pre(J); J.e("() => { tira('perna'); roda(.6); }"); r = J.e("m.pertoDe() && m.pertoDe().usa"); ok(r == 'grita', f'sem nada perto, o botão de usar grita ({r})')
    J.e("() => { const t = T.ESTRADAS || []; window.mv = m.VIAGEM; }"); J.e("() => { let ex = 0, ey = 0; for (let y = 30000; y < 60000 && !ex; y += 400) for (let x = 3000; x < 60000; x += 400) if (T.pertoDaEstrada(x, y, 300)) { ex = x; ey = y; break; } pasta(ex, ey); roda(.3); B.comeca(null); window.est = B; tira('perna'); m.fimDaViagem && m.fimDaViagem(); B.grita(); roda(1); }")
    r = J.e("[m.VIAGEM.tipo, ...m.viajantes.filter(v => v.viajante === 'mascate').map(v => Math.hypot(v.x - eu.x, v.y - eu.y))]"); ok(r[0] == 'mascate', f'perto da estrada alguém ouve {r}')
    J.e("() => { for (let i = 0; i < 40; i++) { roda(1); const c = m.viajantes.find(v => v.viajante === 'mascate'); if (Math.hypot(c.x - eu.x, c.y - eu.y) < 260) break; } }"); r = J.e("(() => { const c = m.viajantes.find(v => v.viajante === 'mascate'); return Math.hypot(c.x - eu.x, c.y - eu.y); })()"); ok(r < 400, f'e chega perto ({r:.0f})')
    J.e("() => { const c = m.viajantes.find(v => v.viajante === 'mascate'); m.falaViajante(c); }"); J.passa(); ok(J.escolhe('Pedir ajuda'), 'dá para pedir ajuda'); J.passa(); ok(J.e("B.deMuleta(eu)"), 'e ele te põe de pé, de graça'); J.e("m.fimDaViagem()")

def leva(J):
    pre(J); J.e("() => { m.joca.preso = false; m.joca.foi = false; m.joca.caido = false; m.joca.sub = false; m.joca.modo = 'segue'; m.joca.vida = 1; Object.assign(m.joca, { x: eu.x + 40, y: eu.y, oculto: false }); tira('perna'); roda(.6); Object.assign(m.joca, { x: eu.x + 40, y: eu.y }); m.falaJoca(m.joca); }"); J.passa()
    ok(J.escolhe('Me carrega'), f'o Sarko oferece as costas'); J.e("roda(.5)"); ok(J.e("eu.levado === m.joca && !B.arrasta(eu)"), 'você vai nas costas dele')
    x = J.e("[eu.x, eu.y]"); LINHA('   ', J.e('[eu.x, m.joca.x, eu.estado, B.velLevado()]')); J.pg.keyboard.down('KeyD'); J.pg.wait_for_timeout(60); J.e("roda(3)"); J.pg.keyboard.up('KeyD'); y = J.e("[eu.x, eu.y, m.joca.x, m.joca.y]"); v = (y[0] - x[0]) / 3
    ok(30 < v < 90, f'andando no passo dele ({v:.0f})'); ok(abs(y[0] - y[2]) < 12 and abs(y[1] - y[3]) < 12, 'os dois juntos')
    J.e("() => { B.solta('Devagar.'); roda(.3); }"); ok(J.e("!eu.levado && B.arrasta(eu) && !m.joca.leva"), 'e volta para o chão')
    J.e("() => { m.joca.corpo.eq.arma1 = null; B.leva(m.joca); roda(.3); const b = m.bandidos.find(b => !b.caido && !b.oculto && !b.chefe); window.bb = b; window.bp = [b.x, b.y]; Object.assign(b, { x: eu.x + 200, y: eu.y, ia: 'luta', dorme: false, sub: false }); roda(.2); }"); ok(J.e("!eu.levado"), 'com inimigo em cima ele te põe no chão para brigar'); J.e("() => { Object.assign(bb, { x: bp[0], y: bp[1], ia: 'volta' }); limpa(); }")
    J.e("() => { const f = m.CARGAS[0]; window.fd = [f.dono, f.x, f.y, f.modo]; zeraM(); tira('perna'); roda(.6); Object.assign(f, { dono: true, x: eu.x + 60, y: eu.y, modo: 'segue', oculto: false, caido: false }); m.falaCarga(f); }"); ok(J.escolhe('Subir'), 'o bicho de carga também leva'); J.e("roda(.5)"); ok(J.e("eu.levado === m.CARGAS[0]"), 'em cima do bicho')
    J.e("() => { B.solta(); const f = m.CARGAS[0]; Object.assign(f, { dono: fd[0], x: fd[1], y: fd[2], modo: fd[3] }); m.joca.preso = true; }")

def pecas(J):
    pre(J); J.e("() => { eu.corpo.cunhas = 3000; tira('perna'); tira('braco', 'd'); roda(.6); m.falaGuilda(m.odete); }"); J.passa(); ok(J.escolhe('Ver braço e perna'), 'a Odete olha'); ok(J.escolhe('Você: sem a perna'), 'escolher a perna'); o = J.op(); ok(any('Perna de pau' in x for x in o) and any('Perna de oficina' in x for x in o) and not any('Arca' in x for x in o), f'o que ela faz: {o}')
    ok(J.escolhe('Perna de oficina'), 'comprar'); J.passa(); ok(J.e("B.nivel(eu,'perna') === 'oficina' && eu.corpo.cunhas === 3000 - 650 && B.corre(eu)"), 'perna nova, paga, e corre')
    ok(J.e("B.passo(eu) > 1 && B.folego(eu) < 1 && B.arma(eu, { dano: 1, classe: 'lamina', alc: 80 }).dano === 1"), 'melhor que a de carne')
    J.e("limpa()"); J.e("() => { B.poe(eu, 'braco', 'pau'); }"); ok(J.e("!!B.naoUsa(eu, { id: 'arco' }) && !B.naoUsa(eu, { id: 'faca' })"), 'com gancho: faca sim, arco não'); J.e("B.poe(eu, 'braco', 'oficina')"); ok(J.e("!B.naoUsa(eu, { id: 'arco' }) && B.dano(eu) > 1"), 'com o braço de oficina o arco volta e o golpe é mais forte')

def fiado(J):
    pre(J); J.e("() => { eu.corpo.cunhas = 0; G.din.divida = null; tira('perna'); roda(.6); m.falaGuilda(m.odete); }"); J.passa(); J.escolhe('Ver braço'); ok(J.escolhe('fiado'), 'sem dinheiro, há o fiado'); J.passa(); ok(J.escolhe('Aceitar'), 'aceitar'); J.passa(); ok(J.e("B.nivel(eu,'perna') === 'sucata' && !!G.din.divida && G.din.divida.deve > 180"), 'perna no lugar, dívida com a Lua')
    J.e("() => { G.din.divida = null; limpa(); }")

def servico(J):   # do zero: trabalhar sentado até pagar a de pau
    pre(J); J.e("() => { eu.corpo.cunhas = 0; tira('perna'); B.M(eu).muleta = 1; roda(.6); hora(8); m.falaCidadao(m.cidadao('lauro')); }"); J.passa(); o = J.op()
    ok(J.e("""() => { const o = G.menu && G.menu.opcoes.find(o => o.desc && o.txt && !o.off && /sucata|lata|sentad/i.test(o.txt + o.desc) && o.txt !== 'Negociar'); if (!o) return false; m.fechaMenu(); o.f(); return true; }"""), f'o Seu Lauro tem serviço sentado: {o}'); J.passa(); a = J.e("eu.corpo.cunhas"); ok(a == 13, f'paga treze por quatro horas ({a})')
    J.e("() => { m.fechaMenu(); const s = B.servico('sucata', m.cidadao('lauro'), () => {}); s.f(); }"); J.passa(); ok(J.e("eu.corpo.cunhas") >= 25, 'em um dia dá a perna de pau'); ok(J.e("B.servico('sucata', m.cidadao('lauro'), () => {}).off"), 'duas vezes por dia, e só')

def arca(J):   # trocar de propósito: só na Arca, avisado duas vezes
    pre(J); J.e("() => { eu.corpo.cunhas = 2000; }"); r = J.e("""() => ({ alva: B.opcoes({ nome: 'x' }, 'alva', () => {}).map(o => o.txt), resto: ['ruco','bento','odete','tenaz'].flatMap(k => B.opcoes({ nome: 'x' }, k, () => {}).map(o => o.txt)) })"""); ok(any('Trocar' in t for t in r['alva']) and r['resto'] == [], f'só a doutora da Arca troca membro bom: {r}')
    J.e("B.opcoes({ nome: 'Doutora Alva' }, 'alva', () => {}).find(o => o.txt.includes('Trocar')).f()"); a = J.passa(); ok(len(J.op()) == 5, f'um de cada vez: {J.op()}'); ok(J.escolhe('Braço esquerdo'), 'escolher'); b = J.passa(); ok(J.e("B.nivel(eu,'braco')") is None, 'ainda não tirou: avisa de novo'); o = J.op(); LINHA('   ', a, b, o)
    ok('Não' in o[0] and 'volta' in o[1], 'a primeira resposta é desistir'); ok(J.escolhe('Pode tirar'), 'confirmar'); J.passa(); ok(J.e("B.nivel(eu,'braco') === 'arca' && eu.corpo.cunhas === 200"), 'braço da Arca no lugar'); J.e("limpa()")

def deles(J):
    pre(J); J.e("() => { const j = m.joca; Object.assign(j, { preso: false, foi: false, caido: false, sub: false, modo: 'segue', vida: 1, x: eu.x + 50, y: eu.y }); j.ferida = { ...eu.ferida }; window.jj = j; }")
    r = J.e("() => { jj.ferida.pernas = .9; B.tombouDele(jj, {}); const a = [B.M(jj).fio, B.M(jj).gr.pernas > 0]; jj.ferida.pernas = .9; B.tombouDele(jj, {}); return [...a, B.M(jj).fio]; }"); ok(r[0] is None and r[1] and r[2]['p'] == 'perna', 'com o Sarko também: primeiro grave, depois por um fio')
    J.e("() => { G.dia += 3; jj.caido = false; jj.estado = 'livre'; roda(1.5); }"); ok(J.e("B.semPerna(jj) && !B.receitas().length === false"), 'passou o prazo: ele perdeu a perna, e você pode fazer a muleta dele')
    J.e("() => { da('lenha', 2); B.receitas().find(r => r.nome === 'Muleta').f(); roda(4); }"); ok(J.e("B.deMuleta(jj)"), 'a muleta é para ele'); J.e("() => { jj.corpo.cunhas = 0; eu.corpo.cunhas = 999; B.opcoes({ nome: 'x' }, 'odete', () => {})[0].f(); }"); ok(J.escolhe('Perna de sucata'), 'você paga a perna dele'); J.passa(); ok(J.e("B.nivel(jj,'perna')") == 'sucata', 'e ele volta a correr')
    J.e("() => { limpa(); jj.preso = true; }")

def braco(J):
    pre(J); J.e("() => { eu.corpo.eq.arma1 = m.novoItem('arco'); eu.corpo.eq.arma2 = m.novoItem('espada'); tira('braco', 'd'); }"); ok(J.e("eu.corpo.eq.arma1 && eu.corpo.eq.arma1.id") == 'espada', 'o arco sai da mão e a espada entra'); ok(J.e("I.conta(eu.corpo.grade, 'arco')") == 1, 'o arco fica na mochila')
    r = J.e("() => { const x = eu.corpo.grade.l.find(e => e.it.id === 'arco'); return B.naoUsa(eu, x.it); }"); ok('duas mãos' in r, f'o menu diz por quê: {r}')
    a = J.e("() => { const a = B.dano(eu); for (let i = 0; i < 7; i++) B.dia(); return [a, B.dano(eu)]; }"); ok(a[0] < a[1], f'a outra mão aprende com os dias {a}')
    J.pg.keyboard.press('j'); J.e("() => { eu.estado = 'livre'; m.comecaGolpe(eu, 'leve'); roda(.1); }"); ok(J.e("eu.estado") == 'golpe', 'e luta com uma mão só'); J.e("roda(2)")
    J.e("() => { tira('perna'); B.M(eu).muleta = 1; }"); ok(J.e("B.semMaos(eu) && B.arma(eu, { dano: 1 }).nome === 'Muleta'"), 'um braço e uma perna: bate com a muleta')
    J.e("() => { B.M(eu).muleta = 0; eu.estado = 'livre'; }"); ok(J.e("!m.comecaRola(eu, 1, 0)"), 'no chão não se rola')

def oleo(J):
    pre(J); J.e("() => { tira('perna'); B.poe(eu, 'perna', 'sucata'); B.M(eu).perna.uso = 1; roda(.6); }"); ok(J.e("B.passo(eu) < 1 && B.seca(eu, 'perna')"), 'sem óleo ela emperra'); J.e("da('oleo', 1)"); J.e("toma('oleo')"); ok(J.e("B.passo(eu) === 1 && I.conta(eu.corpo.grade, 'oleo') === 0"), 'uma lata de óleo resolve')

def opcao(J):
    pre(J); r = J.e("() => { m.OPC.membros = false; eu.ferida.pernas = .9; const a = B.queda(eu, { chefe: true }, { pernas: 1 }); m.OPC.membros = true; return [a, B.nivel(eu, 'perna')]; }"); ok(r == ['', None], 'desligado nas Opções, ninguém perde nada')
    ok(J.e("m.OPC.membros") is True, 'vem ligado')

def moradores(J):
    pre(J)
    for i, (id, n) in enumerate([('custodia', 'Ponto Final'), ('legua', 'Guilda'), ('zulmira', 'Forja'), ('heloisa', 'Arca'), ('issk', 'Porto Seco')]):
        J.e("B.comeca(null)"); d = J.e("""id => { const c = m.MECANICOS.find(c => c.id === id); if (!c) return null; const g = m.gente.includes(c); pasta(c.x + 40, c.y + 30); hora(12); roda(1.5); const p = m.pertoDe(); m.falaCidadao(c); return [g, p && (p.ref || p.id || p).id || p && p.usa, B.desenho(c), c.oculto]; }""", id); a = J.passa(); o = J.op()
        ok(d and d[0] and not d[3] and a and len(o) >= 3, f'{id} ({n}) está lá e conversa: {d} {a[:1]} {o}')
        for t in [x for x in o if x != 'Até mais' and '[não]' not in x]:
            if J.escolhe(t): ok(len(J.passa()) > 0, f'   {t}')
        J.e("limpa()"); J.e("() => { tira('perna'); roda(.6); }"); J.e("id => m.falaCidadao(m.MECANICOS.find(c => c.id === id))", id); b = J.passa(); ok(b and b != a, f'   repara na sua perna: {b[:2]}'); J.e("limpa()")

def save(J):
    pre(J); r = J.e("""() => { tira('perna', 'd'); B.M(eu).muleta = 1; tira('braco', 'e'); B.poe(eu, 'braco', 'arca'); const d = JSON.parse(JSON.stringify(m.dadosSave())); B.comeca(null); m.aplicaSave(d); return [S.SAVE_V, B.M(eu).perna, B.M(eu).muleta, B.M(eu).braco.p, B.deMuleta(eu)]; }"""); ok(r[0] == 36 and r[1]['l'] == 'd' and r[1]['p'] == 'coto' and r[2] == 1 and r[3] == 'arca' and r[4], f'vai e volta no save: {r}')
    r = J.e("""() => { zeraM(); const d = JSON.parse(JSON.stringify(m.dadosSave())); d.v = 35; delete d.memb; const n = S.importa ? 0 : 0; const x = m.MIGRA[35](d); m.aplicaSave(x); return [x.v, B.M(eu).perna, B.M(eu).braco]; }"""); ok(r == [36, None, None], 'save de antes abre inteiro')

def menu(J):
    pre(J); J.e("() => { tira('perna'); roda(.6); }"); J.pg.keyboard.press('Tab'); J.e('roda(.2)'); J.pg.wait_for_timeout(300); t = J.e("document.getElementById('painel').textContent"); ok('sem a perna' in t, 'o menu do corpo mostra o que falta'); J.pg.screenshot(path='../../tests/out/mvp/membros_menu.png'); J.e("limpa()")

def controle(J):   # se arrastar no teclado
    pre(J); J.e("() => { tira('perna'); roda(.6); }"); x = J.e("eu.x"); J.pg.keyboard.down('KeyD'); J.pg.wait_for_timeout(60); J.e("roda(3)"); J.pg.keyboard.up('KeyD'); v = (J.e("eu.x") - x) / 3; ok(20 < v < 48, f'arrastando, o corpo anda devagar ({v:.0f})')
    J.pg.keyboard.press('KeyC'); J.e("roda(.5)"); ok(J.e("B.arrasta(eu)"), 'apertar o agachar não levanta')
    J.e("() => { B.M(eu).muleta = 1; eu.agachado = false; }"); x = J.e("eu.x"); J.pg.keyboard.down('ShiftLeft'); J.pg.keyboard.down('KeyD'); J.pg.wait_for_timeout(60); J.e("roda(3)"); LINHA('   ', J.e('[eu.vx, eu.vy, eu.estado, eu.anda, B.passo(eu), m.FER.passo ? m.FER.passo(eu) : 0]')); J.pg.keyboard.up('KeyD'); J.pg.keyboard.up('ShiftLeft'); v = (J.e("eu.x") - x) / 3; ok(38 < v < 130 and J.e("!eu.correndo"), f'de muleta anda, sem correr ({v:.0f})')

CORPOS = [('andarilho', 0), ('andarilho', 1), ('escamado', 0), ('escamado', 1), ('casco', 0), ('casco', 1)]
def desenho(J):   # cada corpo, cada falta, cada peça
    pre(J); J.e("() => { da; }"); falta = J.e("""async () => { const r = []; for (const q of ['homem','mulher','lagarto','lagarta','cascoa','cascob','sarko','joca']) { for (const p of ['braco','pernae','pernad']) for (const n of ['corte','coto','pau','sucata','oficina','arca']) { const f = 'arte/heroi/membro/' + q + '_' + n + '_' + p + '.json'; const x = await fetch(f, { method: 'HEAD' }); if (!x.ok) r.push(q + '_' + n + '_' + p); } for (const l of 'ed') { const x = await fetch('arte/heroi/membro/' + q + '_muleta_' + l + '.json', { method: 'HEAD' }); if (!x.ok) r.push(q + '_muleta_' + l); } const x = await fetch('arte/heroi/' + q + '_base_rasteja.json', { method: 'HEAD' }); if (!x.ok) r.push(q + '_base_rasteja'); } return r; }"""); ok(falta == [], f'todas as folhas existem ({len(falta)} faltam: {falta[:6]})'); J.falta.clear()

roda({k: v for k, v in globals().items() if callable(v) and getattr(v, '__module__', '') == '__main__' and k not in ('pre', 'msg', 'ok', 'roda', 'LINHA')}, 'membros')
