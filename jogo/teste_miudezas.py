"""Escolta da Guilda, respeito dos bandidos, marcas no mapa e bolsos de quem caiu (31/12/2026).
Uso: python3 teste_miudezas.py PORTA [bolsos toque mapa respeito escolta save desenho peso]"""
from regioes_teste import ok, roda
BASE = """() => { window.E = m.E || null; window.PEITO = 'placas'; window.comuns = m.bandidos.filter(b => m.RESP.comum(b));
  window.novo = () => { limpa(); Object.assign(G, { evento: null, tormenta: null, noChao: [], carcacas: [] }); for (const b of m.bandidos) { Object.assign(b, { oculto: true, caido: false, bolsos: null, medo: null, coragem: 0, irritado: false, raiva: 0, revistado: false, cativo: false, ajuda: false, rendido: false }); } for (const f of m.FERAS) f.oculto = true; eu.corpo.grade = I.novaGrade(14, 14); eu.corpo.cunhas = 3000; eu.ferida = {}; eu.carrega = null; eu.furtivo = 0; eu.agachado = false; for (const k in G.rep) G.rep[k] = 0; hora(12); pasta(24000, 9900); eu.ang = Math.PI / 2; };
  window.poe = (b, dx, dy, ex = {}) => { Object.assign(b, { x: eu.x + dx, y: eu.y + dy, vx: 0, vy: 0, sub: !!eu.sub, oculto: false, caido: false, morreuT: null, vida: 1, sangra: 0, ferida: {}, ia: 'ronda', viu: 0, estado: 'livre', acao: null, apagado: 0, dorme: false, equil: 1, revistado: false, bolsos: null, medo: null, coragem: 0, cansou: 0, raiva: 0, irritado: false, alvoLuta: null, fraco: false, ang: -Math.PI / 2, leva: [], bolso: 0, ...ex }); b.casa = { x: b.x, y: b.y }; return b; };
  window.tomba = (b, dx, dy, ex) => { poe(b, dx, dy, ex); m.derruba(b, eu); roda(.1); b.x = eu.x + dx; b.y = eu.y + dy; return b; };
  window.tenho = id => eu.corpo.grade.l.filter(q => q.it.id === id).reduce((s, q) => s + (q.it.q || 1), 0);
  window.forte = () => { G.resp.n = 60; G.rep.moradores = .8; eu.corpo.eq.arma1 = I.novoItem('maca'); eu.corpo.eq.tronco = I.novoItem(PEITO); };
  window.fraco = () => { G.resp.n = 0; eu.corpo.eq.arma1 = null; eu.corpo.eq.tronco = null; eu.corpo.eq.cabeca = null; }; window.acha = (usa, b) => m.interativos().find(c => c.usa === usa && c.ref === b); }"""
PAD = "() => { window.__pad = { axes: [0,0,0,0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })) }; window.semPad = true; navigator.getGamepads = () => semPad ? [] : [{ id: 'xbox falso', connected: true, mapping: 'standard', axes: __pad.axes, buttons: __pad.buttons }]; }"
def comeca(J): J.e(BASE); J.e(PAD); J.e('novo()')
def vivo(J, sim=True): J.e('v => { m.pausaTeste = !v; }', sim); J.pg.wait_for_timeout(120)
def bot(J, i, ms=90): J.e(f'__pad.buttons[{i}].pressed = true; __pad.buttons[{i}].value = 1'); J.pg.wait_for_timeout(ms); J.e(f'__pad.buttons[{i}].pressed = false; __pad.buttons[{i}].value = 0'); J.pg.wait_for_timeout(140)

def bolsos(J):
    comeca(J)
    r = J.e("() => { const b = tomba(comuns[0], 50, 0), c = eu.corpo.cunhas; m.usa(acha('revistar', b)); return [eu.corpo.cunhas > c, tenho('trapos'), b.revistado, !!b.bolsos, !!acha('revistar', b), !!acha('restoB', b)]; }")
    ok(r == [True, 1, True, False, False, False], f'um toque leva tudo e o corpo fica vazio {r}')
    r = J.e("() => { novo(); const l = [0, 1, 2].map(i => tomba(comuns[i], 50 + i * 70, i * 20)), longe = tomba(comuns[3], 900, 0); const t = m.textoDica(acha('revistar', l[0])); m.usa(acha('revistar', l[0])); return [t, l.map(b => b.revistado), longe.revistado, tenho('trapos')]; }")
    ok('três' in r[0] and all(r[1]) and not r[2] and r[3] == 3, f'depois da briga, os três de perto de uma vez; o de longe não {r}')
    r = J.e("() => { novo(); const l = [0, 1].map(i => tomba(comuns[i], 50 + i * 70, 0)), v = poe(comuns[4], 500, 0, { ia: 'luta' }); m.usa(acha('revistar', l[0])); return l.map(b => b.revistado); }")
    ok(r == [True, False], f'com alguém ainda brigando, só o que está na mão {r}')
    r = J.e("""() => { novo(); eu.corpo.grade = I.novaGrade(1, 1); da('trapos', 1); eu.corpo.eq.arma1 = I.novoItem('faca'); eu.corpo.eq.arma2 = I.novoItem('faca'); eu.corpo.grade.l[0].it.id = 'sal'; const b = tomba(comuns[0], 50, 0); b.corpo.eq.arma1 = I.novoItem('espada', 1, { rar: 1 }); m.usa(acha('revistar', b));
      return [b.bolsos && b.bolsos.l.map(e => e.it.id), G.noChao.map(c => c.id), !!acha('restoB', b)]; }""")
    ok(r[0] and 'trapos' in r[0] and 'espada' in r[1] and r[2], f'mochila cheia: a arma cai no chão, o miúdo fica com ele {r}')
    r = J.e("""() => { novo(); const b = tomba(comuns[0], 50, 0); m.BOL.mostra(b); const n = b.bolsos.l.length, a = m.PN.aberto, q = b.bolsos.l.map(e => e.it.id); m.fechaPainel(); const fica = !!acha('restoB', b); m.usa(acha('restoB', b)); const de = b.bolsos.l.length === n && m.PN.aberto; m.fechaPainel(); return [a, n >= 2, fica, de, q]; }""")
    ok(r[:4] == [True] * 4, f'abrir, fechar sem pegar e abrir de novo: o mesmo conteúdo {r}')
    r = J.e("""() => { const s = []; for (let i = 0; i < 40; i++) { novo(); const b = tomba(comuns[0], 50, 0); m.BOL.mostra(b); s.push(b.bolsos.l.some(e => ['tronco', 'pernas', 'pes', 'cabeca'].includes(I.ITENS[e.it.id].tipo))); m.fechaPainel(); } return s.some(Boolean); }"""); ok(not r, 'a roupa dele não entra')
    r = J.e("""() => { novo(); G.lendas.brasaViva = 0; const b = m.bandidos.find(b => b.boss === 'brasa'); tomba(b, 50, 0); b.mereceu = true; b.caido = true; b.revistado = false; m.BOL.mostra(b); const tem = b.bolsos.l.some(e => e.it.lend === 'brasaViva'); m.fechaPainel(); return [tem, b.bolsos && b.bolsos.l.some(e => e.it.lend), G.noChao.some(c => c.it && c.it.lend === 'brasaViva'), G.lendas.brasaViva]; }""")
    ok(r[0] and not r[1] and r[2] and r[3] == 1, f'a lendária que você não pegou fica na areia, não some com o corpo {r}')
    r = J.e("""() => { novo(); const b = m.bandidos.find(b => b.grupo === 'cascos'); if (!b) return null; tomba(b, 50, 0); m.usa(acha('revistar', b)); return [tenho('chapaCasco'), tenho('sucata') >= 2, eu.corpo.cunhas]; }"""); ok(r == [1, True, 3000], f'Casco selvagem dá peças, não cunhas {r}')
    r = J.e("""() => { novo(); const b = tomba(comuns[0], 50, 0); m.BOL.mostra(b); eu.x += 600; roda(.2); m.BOL.passo(.1); return m.PN.aberto; }"""); ok(not r, 'longe do corpo, a tela fecha')
    r = J.e("""() => { novo(); const b = tomba(comuns[0], 50, 0); m.BOL.mostra(b); m.fechaPainel(); m.levanta(b); return b.caido; }"""); ok(r, 'apagado ao seu lado, ele não levanta com os bolsos abertos')
    r = J.e("""() => { novo(); const b = tomba(comuns[0], 50, 0); m.BOL.mostra(b); m.fechaPainel(); b.acordaEm = 0; m.levanta(b); tomba(b, 50, 0); m.usa(acha('revistar', b)); return [b.revistado, tenho('trapos')]; }"""); ok(r == [True, 1], f'quem levantou e caiu de novo tem bolso novo, sem somar com o antigo {r}')

def toque(J):
    comeca(J); pg = J.pg
    for nome, ap, solta in (('teclado', lambda: pg.keyboard.down('KeyE'), lambda: pg.keyboard.up('KeyE')), ('controle', lambda: J.e('__pad.buttons[3].pressed = true'), lambda: J.e('__pad.buttons[3].pressed = false'))):
        J.e("s => { semPad = s; }", nome == 'teclado')
        J.e("() => { novo(); window.B = tomba(comuns[0], 45, 0); eu.ifr = 1e9; m.cam.x = eu.x - 640; m.cam.y = eu.y - 360; }"); vivo(J); ap(); pg.wait_for_timeout(110); solta(); pg.wait_for_timeout(500)
        r = J.e("[B.revistado, m.PN.aberto, tenho('trapos')]"); ok(r == [True, False, 1], f'{nome}: apertar leva tudo {r}'); vivo(J, False)
        J.e("() => { novo(); window.B = tomba(comuns[0], 45, 0); }"); vivo(J); ap(); pg.wait_for_timeout(900); r = J.e("[B.revistado, m.PN.aberto, tenho('trapos'), !!B.bolsos]"); ok(r == [True, True, 0, True], f'{nome}: segurar abre os bolsos {r}'); solta(); pg.wait_for_timeout(250)
        if nome == 'controle':
            n = J.e('B.bolsos.l.length'); bot(J, 2); ok(J.e('B.bolsos ? B.bolsos.l.length : 0') == n - 1, 'controle: X pega o que está no cursor'); pg.screenshot(path='fotos/miu_bolsos.png'); bot(J, 3); ok(J.e("[m.PN.aberto, B.bolsos, tenho('trapos')]") == [False, None, 1], 'controle: Y pega o resto e fecha')
        else:
            pg.keyboard.press('KeyG'); pg.wait_for_timeout(250); ok(J.e("[m.PN.aberto, B.bolsos, tenho('trapos')]") == [False, None, 1], 'teclado: G pega o resto e fecha')
        vivo(J, False)
    J.e("() => { semPad = true; novo(); window.B = tomba(comuns[0], 160, 20); m.cam.x = eu.x - m.vista()[0] / 2; m.cam.y = eu.y - m.vista()[1] / 2; }"); vivo(J); pg.wait_for_timeout(500)
    x, y = J.e("[(B.x - m.cam.x) * m.TELA.esc, (B.y - 8 - m.cam.y) * m.TELA.esc]"); pg.mouse.move(x, y); pg.wait_for_timeout(120); pg.mouse.down(); pg.wait_for_timeout(90); pg.mouse.up(); pg.wait_for_timeout(1800)
    r = J.e("[B.revistado, m.PN.aberto, tenho('trapos')]"); ok(r == [True, False, 1], f'mouse: um clique vai até lá e leva tudo {r}'); vivo(J, False)
    J.e("() => { novo(); window.B = tomba(comuns[0], 160, 20); m.cam.x = eu.x - m.vista()[0] / 2; m.cam.y = eu.y - m.vista()[1] / 2; }"); vivo(J); pg.wait_for_timeout(500); x, y = J.e("[(B.x - m.cam.x) * m.TELA.esc, (B.y - 8 - m.cam.y) * m.TELA.esc]"); pg.mouse.move(x, y); pg.wait_for_timeout(120); pg.mouse.down(); pg.wait_for_timeout(2600); r = J.e("[B.revistado, m.PN.aberto, tenho('trapos')]"); pg.mouse.up(); ok(r == [True, True, 0], f'mouse: segurar abre os bolsos {r}'); vivo(J, False)

def mapa(J):
    comeca(J); pg = J.pg; J.e("() => { G.marcas = []; semPad = true; }"); vivo(J); pg.keyboard.press('KeyM'); pg.wait_for_timeout(500)
    ok(J.e("m.PN.aberto && m.PN.aba === 'mapa'"), 'M abre o mapa'); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
    r = J.e("G.marcas.map(q => [q.x > eu.x && q.x - eu.x < 9000, q.t])"); ok(r == [[True, 0]], f'Enter risca um X onde está a mira {r}')
    pg.keyboard.down('ArrowRight'); pg.wait_for_timeout(700); pg.keyboard.up('ArrowRight'); pg.keyboard.press('KeyU'); pg.wait_for_timeout(150); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
    r = J.e("G.marcas.map(q => [q.t, q.x > G.marcas[0].x + 500])"); ok(r == [[0, False], [1, True]], f'setas andam, U troca o desenho {r}')
    pg.keyboard.press('Enter'); pg.wait_for_timeout(150); ok(J.e('G.marcas.length') == 1, 'Enter em cima apaga')
    x, y, w, h = J.e("(() => { const r = document.getElementById('mapaPainel').getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; })()")
    mx, my = x + w * .4, y + h * .35; pg.mouse.move(mx, my); pg.mouse.down(); pg.mouse.up(); pg.wait_for_timeout(200); n = J.e('G.marcas.length'); m0 = J.e("(() => { const r = document.getElementById('mapaMira').getBoundingClientRect(); return [r.x, r.y]; })()")
    ok(n == 2 and abs(m0[0] - mx) < 3 and abs(m0[1] - my) < 3, f'clique risca, e a mira fica debaixo do mouse {n} {m0} {[mx, my]}')
    pg.mouse.click(mx, my, button='right'); pg.wait_for_timeout(150); ok(J.e('G.marcas[1].t') == 2, 'botão direito em cima troca o desenho dela'); pg.mouse.click(mx, my); pg.wait_for_timeout(150); ok(J.e('G.marcas.length') == 1, 'clique em cima apaga')
    pg.mouse.wheel(0, -100); pg.wait_for_timeout(200); pg.mouse.wheel(0, -100); pg.wait_for_timeout(300); ok(J.e('m.PN.zoomMapa') >= 4, 'a roda aproxima')
    pg.mouse.move(mx, my); pg.wait_for_timeout(80); pg.mouse.down(); pg.mouse.move(mx + 120, my + 40, steps=8); pg.mouse.up(); pg.wait_for_timeout(150); ok(J.e('G.marcas.length') == 1, 'arrastar puxa o papel sem riscar')
    pg.mouse.click(mx, my); pg.wait_for_timeout(150); a = J.e('G.marcas[1]'); pg.mouse.click(mx, my); pg.wait_for_timeout(150); ok(J.e('G.marcas.length') == 1, f'de perto, risca e apaga no mesmo ponto {a}')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    if J.e('m.PN.aberto'): pg.keyboard.press('Tab'); pg.wait_for_timeout(200)
    J.e("() => { limpa(); G.marcas = []; semPad = false; m.PN.zoomMapa = 2; m.abrePainel('mapa'); }"); pg.wait_for_timeout(300)
    bot(J, 0); J.e('__pad.axes[0] = 1'); pg.wait_for_timeout(1500); J.e('__pad.axes[0] = 0'); pg.wait_for_timeout(120); bot(J, 2); bot(J, 0); r = J.e('G.marcas.map(q => q.t)'); ok(r[0:1] != [] and len(r) == 2 and r[0] != r[1], f'controle: analógico anda, X troca, A risca {r}'); d = J.e('G.marcas.length > 1 ? G.marcas[1].x - G.marcas[0].x : 0'); ok(d > 1000, f'a mira empurra o papel na beirada {d}')
    J.e("() => { G.marcas = []; for (let i = 0; i < 20; i++) G.marcas.push({ x: 1000 + i * 900, y: 1000, t: i % 4 }); }"); bot(J, 0); ok(J.e('G.marcas.length') == 20 and 'vinte' in J.e("document.getElementById('painelRodape').textContent"), 'a de número vinte e um não entra, e o papel avisa')
    r = J.e("() => { const cv = document.getElementById('mapaPainel'), t = performance.now(); for (let i = 0; i < 30; i++) m.PN.ctx.desenhaMapa(cv, 4, { x: 24000 + i * 90, y: 9900 }); return (performance.now() - t) / 30; }"); ok(r < 16, f'repintar o papel custa {r:.1f} ms'); vivo(J, False); J.e('limpa()')

def respeito(J):
    comeca(J)
    ok(J.e("() => { fraco(); const a = m.RESP.forca(); forte(); return [a, m.RESP.forca()]; }")[1] >= .7, 'a conta: forte passa de 0,7')
    r = J.e("""() => { const v = []; for (let i = 0; i < 24; i++) { novo(); fraco(); eu.ifr = 1e9; const b = poe(comuns[0], 330, 0); roda(3); v.push(b.medo ? 1 : 0); } return v.reduce((a, b) => a + b); }"""); ok(r == 0, f'recém-chegado não assusta ninguém ({r} de 24)')
    r = J.e("""() => { const v = { medo: 0, abre: 0, corre: 0, perto: 0, lutou: 0 }; for (let i = 0; i < 40; i++) { novo(); forte(); const b = poe(comuns[0], 330, 0); eu.ang = Math.PI / 2; roda(.5); if (!b.medo) { v.lutou++; continue; } v.medo++; v[b.medo.corre ? 'corre' : 'abre']++; roda(4); if (Math.hypot(b.x - eu.x, b.y - eu.y) < 200 || eu.vida < 1) v.perto++; } return v; }""")
    ok(r['medo'] >= 25 and r['abre'] and r['corre'] and not r['perto'], f'forte: hesitam, uns abrem caminho e outros correm, nenhum bate {r}')
    r = J.e("""() => { const s = c => { let n = 0; for (let i = 0; i < 20; i++) { novo(); forte(); c(); const b = poe(comuns[0], 330, 0); roda(.5); n += !!b.medo; } return n; }; return [s(() => { eu.corpo.eq.cabeca = I.novoItem('mascara'); }), s(() => { eu.corpo.eq.cabeca = null; eu.vida = .4; }), s(() => { eu.ferida = { cabeca: .6 }; }), s(() => { for (let i = 1; i < 5; i++) poe(comuns[i], 330 + i * 40, 60); })]; }"""); ok(r == [0, 0, 0, 0], f'de máscara, com pouca vida, ferido ou contra cinco: sem medo {r}')
    r = J.e("""() => { const v = []; for (const q of [b => b.boss === 'brasa', b => b.cacado, b => b.papel, b => b.grupo === 'correntes', b => b.grupo === 'patrulha']) { const o = m.bandidos.find(q); if (!o) { v.push('sem'); continue; } let n = 0; for (let i = 0; i < 12; i++) { novo(); forte(); poe(o, 300, 0); roda(.4); n += !!o.medo; } v.push(n); } return v; }"""); ok(all(x in (0, 'sem') for x in r), f'chefe, procurado, rival, soldado e patrulha não recuam {r}')
    r = J.e("""() => { for (let i = 0; i < 40; i++) { novo(); forte(); const b = poe(comuns[0], 300, 0); roda(.5); if (!b.medo) continue; b.vida -= .2; roda(.2); const a = [!!b.medo, b.ia]; novo(); forte(); const c = poe(comuns[1], 300, 0); roda(.5); if (!c.medo) continue; eu.vida = .3; c.x = eu.x + 300; roda(.2); return [a, !!c.medo, c.ia]; } }"""); ok(r and r[0] == [False, 'luta'] and r[1:] == [False, 'luta'], f'apanhou ou te viu fraquejar: briga {r}')
    r = J.e("""() => { novo(); G.resp.n = 0; const b = poe(comuns[0], 60, 0); m.derruba(b, eu); const a = G.resp.n; const c = poe(comuns[1], 60, 0); m.derruba(c, null); return [a, G.resp.n]; }"""); ok(r == [1, 1], f'conta quem você derrubou, e só ele {r}')

def escolta(J):
    comeca(J)
    r = J.e("""() => { fraco(); const o = m.gente.find(g => g.nome === 'Odete da Guilda'); pasta(o.x + 50, o.y + 40); eu.corpo.cunhas = 3000; m.usa(o); return !!G.fala; }"""); J.passa(); ops = J.op(); ok('Pedir uma escolta' in ops, f'a Odete oferece {ops}')
    J.escolhe('Pedir uma escolta'); J.passa(); r = J.e("G.menu && [G.menu.titulo, G.menu.opcoes.map(o => [o.txt, o.info || ''])]"); ok(r and len(r[1]) >= 2, f'lista de lugares conhecidos {r}')
    r = J.e("""() => { const l = m.ESC.lugares(), p = l.map(k => m.ESC.preco(k)); return [l.length, p[0], p[p.length - 1], l.every(k => m.LUGAR[k].nome), l.map((k, i) => m.LUGAR[k].nome + ' ' + p[i])]; }"""); ok(r[0] and r[2] >= r[1] and r[3], f'mais longe, mais caro {r}')
    nome = J.e("() => { G.disseLugar = 1; const k = m.ESC.lugares().find(k => Math.hypot(m.LUGAR[k].x - eu.x, m.LUGAR[k].y - eu.y) > 5000) || m.ESC.lugares()[0]; window.K = k; return m.LUGAR[k].nome; }")
    J.e("() => { while (G.menu && !G.menu.opcoes.some(o => o.txt === m.LUGAR[K].nome)) { const o = G.menu.opcoes.find(o => o.txt === 'Mais longe'); if (!o) break; m.fechaMenu(); o.f(); } }"); c0 = J.e('eu.corpo.cunhas'); J.escolhe(nome); J.passa()
    r = J.e("() => { limpa(); roda(8); const g = m.ESC.guardas(); return [eu.corpo.cunhas, g.length, g.map(a => Math.round(Math.hypot(a.x - eu.x, a.y - eu.y))), G.esc]; }"); ok(r[0] < c0 and r[1] == 2 and max(r[2]) < 500, f'pagou e os dois chegaram perto {r}')
    r = J.e("() => { pasta(24000, 9900); roda(2); const t = [0]; for (let i = 0; i < 60; i++) { eu.x += 90; roda(.5); t.push(Math.max(...m.ESC.guardas().map(a => Math.hypot(a.x - eu.x, a.y - eu.y)))); } return Math.max(...t.slice(20)); }"); ok(r < 700, f'acompanham na estrada (mais longe que ficaram: {r:.0f})')
    r = J.e("""() => { eu.ifr = 1e9; const b = poe(comuns[0], 260, 0, { ia: 'luta', viu: 2, coragem: G.t + 1e4 }); fraco(); let br = false; for (let i = 0; i < 24; i++) { roda(.5); br = br || m.ESC.guardas().some(a => a.alvoLuta === b); } return [br, b.vida < 1 || b.caido]; }"""); ok(r == [True, True], f'defendem de quem ataca {r}')
    r = J.e("""() => { for (const b of m.bandidos) b.oculto = true; const b = poe(comuns[1], 200, 0, { ia: 'luta', viu: 2, coragem: G.t + 1e4 }); b.provocou = G.t + 90; let br = false; for (let i = 0; i < 8; i++) { roda(.5); br = br || m.ESC.guardas().some(a => a.alvoLuta === b); } b.oculto = true; return br; }"""); ok(not r, 'briga que você comprou é sua')
    r = J.e("""() => { const id = Object.keys(I.ITENS).find(k => I.ITENS[k].ilegal); da(id, 1); roda(1); const a = [!!G.esc, G.esc && !!G.esc.aviso]; roda(92); return [a, G.esc]; }"""); ok(r == [[True, True], None], f'contrabando: avisam, e depois vão embora {r}')
    r = J.e("""() => { novo(); G.esc = null; const L = m.LUGAR[K]; pasta(L.x - 3000, L.y); m.ESC.comeca({ k: K, ate: G.dia + 3, rep: 0 }); roda(1); const a = m.ESC.guardas().length; pasta(L.x - 700, L.y); roda(1); const b = G.esc; pasta(24000, 60000); roda(6); return [a, b, m.ESC.guardas().length]; }"""); ok(r == [2, None, 0], f'na chegada se despedem e somem longe {r}')
    r = J.e("""() => { novo(); m.ESC.comeca({ k: K, ate: G.dia - 1, rep: 0 }); roda(1); const a = G.esc; m.ESC.comeca({ k: K, ate: G.dia + 3, rep: 0 }); G.rep.guilda = -.3; roda(1); const b = G.esc; G.rep.guilda = 0; m.ESC.comeca({ k: K, ate: G.dia + 3, rep: 0 }); roda(.6); eu.sub = true; roda(2); const c = m.ESC.guardas().length; eu.sub = false; m.usa(m.ESC.guardas()[0]); return [a, b, c]; }"""); f = J.passa(); o = J.op(); ok(r == [None, None, 2] and any('Dispensar' in x for x in o), f'prazo, briga com a Guilda, casa e conversa {r} {f} {o}')
    J.escolhe('Dispensar os dois'); J.passa(); ok(J.e('G.esc') is None, 'dá para dispensar')

def save(J):
    comeca(J)
    r = J.e("""() => { G.marcas = [{ x: 100, y: 200, t: 3 }, { x: 5, y: 120000, t: 1, b: 1 }]; G.resp.n = 12.5; const k = m.ESC.lugares()[0] || 'guilda2'; m.ESC.comeca({ k, ate: 9, rep: .1 }); const b = tomba(comuns[0], 50, 0); m.BOL.mostra(b); m.fechaPainel(); const n = b.bolsos.l.map(e => e.it.id).join(), i = m.bandidos.indexOf(b), nr = G.resp.n, d = JSON.parse(JSON.stringify(m.dadosSave())); G.marcas = []; G.resp.n = 0; G.esc = null; b.bolsos = null; m.aplicaSave(d); G.modo = 'jogo'; roda(.2);
      const q = m.bandidos[i]; return [G.marcas.length, G.marcas[1].b, G.resp.n === nr && nr > 12, G.esc && G.esc.k === k, m.ESC.guardas().length, q.bolsos && q.bolsos.l.map(e => e.it.id).join() === n, !!acha('restoB', q)]; }""")
    ok(r == [2, 1, True, True, 2, True, True], f'marcas, respeito, escolta e bolsos voltam no save {r}')
    r = J.e("""() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); d.v = 33; delete d.resp; delete d.esc; delete d.marcas; for (const b of d.bandidos) delete b.bolsos; d.treino = { lamina: 14, bloqueio: 8 }; const n = S.converte(d); m.aplicaSave(n); G.modo = 'jogo'; roda(1); return [S.SAVE_V, n.v, G.resp.n, G.marcas, G.esc, m.ESC.guardas().length]; }"""); ok(r[0] == 36 and r[1] == 36 and 20 <= r[2] <= 45 and r[3:] == [[], None, 0], f'save antigo entra, e quem era bom de briga já tem nome {r}')

def desenho(J):
    comeca(J); J.e("() => { G.visto.fill(1); fraco(); for (const [s, id] of [['tronco', 'jaqueta'], ['pernas', 'calca'], ['pes', 'botas'], ['arma1', 'espada']]) eu.corpo.eq[s] = I.novoItem(id); m.ESC.comeca({ k: 'cidade', ate: 9, rep: 0 }); eu.vx = 0; roda(3); for (let i = 0; i < 30; i++) { eu.x -= 6; roda(1 / 15); } }"); J.foto('miu_escolta')
    r = J.e("() => { const l = m.ESC.lugares(); m.usa(m.gente.find(g => g.nome === 'Odete da Guilda')); limpa(); return l.map(k => [m.LUGAR[k].nome, m.ESC.preco(k)]); }"); ok(len(r) > 8 and r[-1][1] > r[0][1] and not [x for x in r if x[0] in ('Caravana perdida', 'Posto abandonado', 'Osso do Mundo')], f'com o mapa todo visto: {r}')
    J.e("() => { novo(); m.ESC.comeca(null); forte(); for (let i = 0; i < 60; i++) { const b = poe(comuns[0], 280, 30), c = poe(comuns[1], 390, -40); roda(.3); if (b.medo && !b.medo.corre) break; } }"); J.foto('miu_respeito')
    J.e("() => { G.marcas = [[25500, 14500, 0], [27000, 9000, 1], [20000, 9900, 2], [30500, 8000, 3]].map(([x, y, t]) => ({ x, y, t })); limpa(); m.PN.zoomMapa = 8; m.abrePainel('mapa'); }"); J.pg.wait_for_timeout(500); J.pg.screenshot(path='fotos/miu_mapa.png')

def peso(J):
    comeca(J); r = J.e("""() => { forte(); m.ESC.comeca({ k: m.ESC.lugares()[0] || 'posto', ate: 9, rep: 0 }); const l = comuns.slice(0, 5).map((b, i) => poe(b, 300 + i * 40, 0)), n = 3000, t = performance.now(); for (let i = 0; i < n; i++) { m.ESC.passo(1 / 60); m.BOL.passo(1 / 60); for (const b of l) m.RESP.cuida(b, 1 / 60); } return (performance.now() - t) / n; }"""); ok(r < 0.15, f'por quadro, {r:.4f} ms')
if __name__ == '__main__': roda({k: v for k, v in globals().items() if k in 'bolsos toque mapa respeito escolta save desenho peso'.split()}, 'miudezas')
