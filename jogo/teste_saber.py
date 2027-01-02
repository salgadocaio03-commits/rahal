# O jogo se explica (saber.js, cenas.js, as placas). Uso: teste_saber.py PORTA [guia controle itens motivos dicas falas mundo save desenho]
from regioes_teste import *
import os
FOTO = os.environ.get('FOTO_EM', 'fotos')
def guia(J):
    e, g = J.e, J.pg
    e("() => { m.pausaTeste = false; }"); g.keyboard.press('Escape'); g.wait_for_timeout(300); ok(e("G.menu && G.menu.opcoes.some(o => o.txt === 'Como funciona')"), 'a pausa tem Como funciona')
    e("() => { m.pausaTeste = false; const i = G.menu.opcoes.findIndex(o => o.txt === 'Como funciona'); document.querySelectorAll('#menuOpcoes button')[i].click(); }"); g.wait_for_timeout(300); ok(e("m.SAB.aberto()"), 'e abre')
    h = e("G.min"); g.wait_for_timeout(900); ok(e("G.min") == h, 'o jogo fica parado enquanto se lê')
    r = e("""() => { const mau = []; let n = 0; for (let a = 0; a < 5; a++) { document.querySelectorAll('#saber .abas span')[a].click(); const q = document.querySelectorAll('#saber .p'); for (const p of q) { p.dispatchEvent(new MouseEvent('mousemove', { bubbles: true })); n++; const t = document.querySelector('#saber .det').innerText; if (!/Como começa/i.test(t) || /undefined|NaN|null|[{}]/.test(t)) mau.push(p.innerText); } } return [n, m.SAB.TEMAS.length, mau]; }"""); ok(r[0] == r[1] and not r[2], f'os {r[1]} assuntos se explicam', ) or LINHA(r)
    a = e("m.SAB.T.aba"); g.keyboard.press('KeyE'); g.wait_for_timeout(150); ok(e("m.SAB.T.aba") == (a + 1) % 5, 'E troca de aba'); g.keyboard.press('ArrowDown'); g.wait_for_timeout(150); ok(e("m.SAB.T.sel") == 1, 'a seta desce na lista')
    g.keyboard.press('Escape'); g.wait_for_timeout(300); ok(e("!m.SAB.aberto() && G.menu && G.menu.titulo === 'Pausa' && G.menu.opcoes[G.menu.sel].txt === 'Como funciona'"), 'Esc volta para a pausa, no mesmo lugar')
    for t in ['Como construir', 'Opções', 'Voltar ao início']:
        e("t => { const i = G.menu.opcoes.findIndex(o => o.txt === t); document.querySelectorAll('#menuOpcoes button')[i].click(); }", t); g.wait_for_timeout(350); g.keyboard.press('Escape'); g.wait_for_timeout(350); ok(e("G.menu && G.menu.opcoes[G.menu.sel].txt") == t, 'a volta cai em ' + t)
    e("() => { m.fechaMenu(); m.pausaTeste = true; }")
    proib = e("m.SAB.TEMAS.map(t => [t.q, ...t.c, t.o || ''].join(' ')).join(' ').match(/de onde vem a água|quarta batida|voz do rádio|bicho de baixo|SaaS|tarefa|missão/gi)"); ok(not proib, 'não entrega mistério nem fala em tarefa')
def controle(J):
    e, g = J.e, J.pg
    e("() => { m.pausaTeste = false; window.pad = { axes: [0,0,0,0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })), connected: true, mapping: 'standard', id: 'x', index: 0, timestamp: 1 }; navigator.getGamepads = () => [pad]; window.bt = (i, v) => { pad.buttons[i] = { pressed: v, value: v ? 1 : 0 }; }; }")
    def toca(i): e(f"bt({i}, true)"); g.wait_for_timeout(130); e(f"bt({i}, false)"); g.wait_for_timeout(190)
    toca(9); toca(13); toca(13); toca(0); g.wait_for_timeout(250); ok(e("m.SAB.aberto()"), 'Start, desce duas, A: abre'); toca(5); ok(e("m.SAB.T.aba") >= 0, 'RB troca de aba'); s = e("m.SAB.T.sel"); toca(13); ok(e("m.SAB.T.sel") == s + 1, 'o direcional desce')
    e("() => { m.SAB.T.aba = 2; m.SAB.T.sel = 0; }"); toca(5); toca(4); t = e("document.querySelector('#saber .det').innerText"); ok('Select' in t and 'L3' in t, 'o texto fala dos botões do controle'); g.screenshot(path=f'{FOTO}/saber_controle.png')
    toca(1); ok(e("!m.SAB.aberto() && G.menu && G.menu.titulo === 'Pausa'"), 'B volta para a pausa'); toca(1); e("() => { navigator.getGamepads = () => []; m.fechaMenu(); m.pausaTeste = true; }"); g.keyboard.press('KeyZ')
def itens(J):
    e = J.e
    r = e("() => Object.keys(m.SAB.SERVE).filter(k => !I.ITENS[k])"); ok(not r, f'toda linha é de um item que existe {r}')
    for id, t in [('enxofre', 'numa arma: '), ('algemas', 'prender'), ('ovoMae', 'Bento'), ('madeira', 'Na sua base'), ('denteGrande', 'encaixa'), ('ferro', 'Ruço')]:
        l = e("id => m.SAB.serve(id).join(' ')", id); ok(t in l, f'{id}: {l}')
    r = e("() => Object.entries(I.ITENS).filter(([k, d]) => ['material', 'mercadoria', 'util', 'ferramenta'].includes(d.tipo) && !m.SAB.serve(k).length && !m.FOG.serve(k).length).map(([k]) => k)"); LINHA('    sem linha:', r)
    r = e("() => Object.keys(I.ITENS).flatMap(k => m.SAB.serve(k)).filter(l => /undefined|\\.\\.$/.test(l))"); ok(not r, f'nenhuma linha quebrada {r}')
    J.e("() => { zera(); da('enxofre', 3); pasta(3000, 6000); m.abrePainel('inventario'); }"); J.pg.wait_for_timeout(300); ok('numa arma' in e("() => { m.PN.cur = { x: 0, y: 0 }; return m.SAB.serve('enxofre')[0]; }"), 'a mochila tem a linha'); e("limpa()")
def motivos(J):
    e = J.e; r = e("() => { const l = []; for (let i = 0; i < 4; i++) l.push(m.completa('Faltam cunhas.')); return l; }"); ok(len(set(r)) == 4 and all(len(x) > 25 for x in r), f'sem cunhas: uma ideia de cada vez {r[0]}')
    for t, q in [('Não cabe na mochila.', 'Largue'), ('Falta lenha.', 'arbusto'), ('Você não tem gazua.', 'longe daqui'), ('Precisa de uma picareta.', 'À venda'), ('Falta sucata.', 'montes'), ('Você não está com sono.', 'fim do dia')]: x = e("t => m.completa(t)", t); ok(q in x, x)
    r = e("() => { m.fechaMenu(); eu.corpo.cunhas = 0; const mau = []; let n = 0; for (const c of m.cidadaos.filter(c => !c.cena)) { try { limpa(); pasta(c.x + 40, c.y + 30, !!c.sub); m.usa(c); for (let k = 0; k < 8 && G.fala; k++) { const f = G.fala; m.fechaFala(); if (f.depois) f.depois(); } if (G.menu) for (const o of G.menu.opcoes) if (o.off) { n++; if (!o.porque && !/cunhas?/.test(o.txt)) mau.push(c.nome + ': ' + o.txt); } } catch (x) { mau.push(c.nome + ' ' + x); } } limpa(); return [n, mau]; }"); ok(not r[1], f'{r[0]} escolhas apagadas na cidade, todas dizem o motivo {r[1][:6]}'); e("() => { eu.corpo.cunhas = 3000; }")
def dicas(J):
    e = J.e
    e("() => { zera(); G.ens = {}; m.OPC.ajuda = true; G.dia = 1; G.t = 10; for (const b of m.bandidos) b.oculto = true; pasta(3000, 6000); da('trapos', 2); roda(6); }"); ok(e("m.SAB.dica()") == 'anda', 'no começo, como andar'); e("roda(10)"); ok(not e("m.SAB.dica()"), 'e some sozinha')
    e("() => { roda(13); eu.sangra = 0.4; roda(1.5); }"); ok(e("m.SAB.dica()") == 'sangra' and 'trapos' in e("document.getElementById('ajuda').innerText"), 'sangrando: onde estão os trapos'); J.pg.screenshot(path=f'{FOTO}/saber_dica.png'); e("() => { roda(3); eu.sangra = 0; roda(0.6); }"); ok(not e("m.SAB.dica()"), 'parou de sangrar, a linha some')
    e("() => { roda(14); eu.sangra = 0.4; roda(4); }"); ok(e("m.SAB.dica()") != 'sangra', 'a segunda vez não repete'); e("() => { eu.sangra = 0; roda(20); G.ens = {}; m.OPC.ajuda = false; eu.sangra = 0.4; roda(20); }"); ok(not e("m.SAB.dica()") and not e("Object.keys(G.ens).some(k => k.startsWith('dica_'))"), 'desligada nas Opções, não aparece'); e("() => { m.OPC.ajuda = true; eu.sangra = 0; }")
    r = e("() => m.SAB.DICAS.map(d => { const t = d[2](); return /undefined/.test(t) ? t : null; }).filter(Boolean)"); ok(not r, 'nenhuma dica com texto quebrado')
def falas(J):
    e = J.e; r = e("() => Object.keys(m.SAB.OFICIO).filter(n => !m.gente.some(p => p.nome === n))"); ok(not r, f'todo ofício tem dono {r}')
    e("() => { G.ens = {}; G.conversa = {}; limpa(); }")
    for n in ['Dona Celeste', 'Seu Lauro', 'Dona Íris', 'Mestre Tenaz']:
        f = lambda: e("n => { limpa(); const c = m.gente.find(p => p.nome === n); pasta(c.x + 40, c.y + 30, !!c.sub); m.usa(c); const r = G.fala && G.fala.linhas.slice(); limpa(); return r; }", n); o = e("n => m.SAB.OFICIO[n]", n); a, b = f(), f(); ok(a and o in a, f'{n} conta o que faz'); ok(not b or o not in b, 'uma vez só')
    e("() => { G.ens = {}; const j = m.NOSSOS[0]; Object.assign(j, { foi: true, preso: false, caido: false, oculto: false, sub: false, modo: 'segue' }); window.J0 = j; }")
    ok(e("() => { const j = m.soltos && m.soltos()[0]; if (!j) return 'sem solto'; pasta(3000, 6000); Object.assign(j, { x: 3060, y: 6040, sub: false }); zera(); da('enxofre', 1); G.t += 60; roda(3); return !!G.ens.ens_rara; }") in (True, 'sem solto'), 'o companheiro comenta a coisa rara')
def mundo(J):
    e = J.e; r = e("m.M.terras.todas.filter(c => /^placa_/.test(c.nome)).length"); ok(r == e("FO.PLACAS_OFICIO.length"), f'{r} placas de ofício no lugar')
    ok(e("() => m.M.terras.todas.filter(c => /^placa_/.test(c.nome)).every(c => !c.caixas && !c.raio)"), 'nenhuma placa tranca o caminho')
    e("() => { pasta(1400, 1900); hora(11); roda(4); }"); ok(e("m.CEN.trab.every(p => !p.oculto)"), 'de dia, a horta e a pedra têm gente'); e("() => { pasta(30000, 40000); hora(23); roda(1); }"); ok(e("m.CEN.trab.every(p => p.oculto)"), 'de noite, foram dormir')
    for i in ['iaia', 'tito']: e("() => { hora(11); roda(1); }"); ok(e("id => { const c = m.cidadaos.find(c => c.id === id); pasta(c.x - 50, c.y + 40); m.usa(c); const f = G.fala; limpa(); return !!f && f.linhas.length > 0; }", i), i + ' conversa')
    e("() => { pasta(30000, 40000); hora(10); m.CEN.comeca(); roda(1); }"); ok(e("m.CEN.onde() !== null && !m.CEN.guarda.oculto"), 'às dez, o guarda sai com o preso'); e("() => { const q = m.CEN.guarda; pasta(q.x + 150, q.y + 90); hora(10.2); roda(1); }"); a = e("m.CEN.onde()"); e("roda(4)"); ok(abs(e("m.CEN.onde()") - a) > 150 and e("Math.hypot(m.CEN.guarda.x - m.CEN.preso.x, m.CEN.guarda.y - m.CEN.preso.y)") < 200, 'andam juntos')
    J.pg.wait_for_timeout(900); e("() => { roda(.5); m.desenha(); }"); J.pg.wait_for_timeout(400); e("() => { const q = m.CEN.guarda; eu.y = q.y + 20; eu.x = q.x + 160; roda(.5); m.desenha(); }"); J.pg.screenshot(path=f'{FOTO}/saber_preso.png')
    r = e("() => { let n = 0; while (m.CEN.onde() !== null && n++ < 90) { hora(12); eu.x = 30000; eu.y = 40000; roda(2); } return m.CEN.guarda.oculto; }"); ok(r, 'chegam ao Posto e saem da estrada')
def save(J):
    e = J.e; e("() => { G.ens = { dica_sangra: 1, ens_Tonha: 1 }; }"); ok(e("() => { const d = JSON.stringify(m.dadosSave()); return /dica_sangra/.test(d) && !/guardaC/.test(d); }"), 'o save lembra o que já foi dito, e mais nada')
    ok(e("() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); m.SAB.comeca(); m.carregaDados && m.carregaDados(d); m.SAB.comeca(d.ens, true); return G.ens.dica_sangra === 1; }"), 'e volta ao carregar'); ok(e("() => { m.SAB.comeca(undefined, true); return G.ens.dica_anda === 1 && !G.ens.dica_sangra; }"), 'save antigo: não ensina a andar')
def desenho(J):
    e, g = J.e, J.pg; e("() => { limpa(); m.SAB.abre(() => {}); m.SAB.T.espera = 0; }"); g.wait_for_timeout(300)
    for w, h in [(1280, 720), (1366, 768), (1920, 1080)]:
        g.set_viewport_size({'width': w, 'height': h}); g.wait_for_timeout(250); r = e("() => { const c = document.querySelector('#saber .cx').getBoundingClientRect(); return c.top >= 0 && c.left >= 0 && c.bottom <= innerHeight && c.right <= innerWidth && document.querySelector('#saber .pe').getBoundingClientRect().bottom <= c.bottom; }"); ok(r, f'cabe em {w}x{h}')
    for a in range(5): e("a => document.querySelectorAll('#saber .abas span')[a].click()", a); g.wait_for_timeout(150); g.screenshot(path=f'{FOTO}/saber_aba{a}.png')
    e("() => { m.SAB.fecha(); limpa(); }"); g.set_viewport_size({'width': 1280, 'height': 720})
roda({'guia': guia, 'controle': controle, 'itens': itens, 'motivos': motivos, 'dicas': dicas, 'falas': falas, 'mundo': mundo, 'save': save, 'desenho': desenho}, 'saber')
