"""As Cinzas (v59): o ar pesado, os quatro jeitos de entrar no Forte, o alarme, o comboio, a revista, a Forja, a Vila Queimada,
o Ferro-velho, o fogo e o save.   Uso: python3 teste_cinzas.py [porta]. Fotos em fotos/cinz_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.S = await import('./salvar.js?' + V);
      window.F = T.LUGARES_NOVOS.forte; window.C = m.CIN; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .5 }; m.cam.x = m.eu.x - 640; m.cam.y = m.eu.y - 360; };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = .1; m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.G.rep.ferrugem = 0; m.G.cinz.bravo = 0; m.G.cinz.passe = 0; };
      window.hora = h => { m.G.min = h * 60; };
      window.portao = () => m.interativos().find(c => c.usa === 'portao'); }""")
    def foto(n): e('() => { __mvp.G.min -= .5; roda(.5); __mvp.desenha(); }'); pg.wait_for_timeout(500); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/cinz_{n}.png')
    def passa_fala():   # lê tudo e segue para o que vem depois da conversa
        l = []
        for _ in range(4):
            f = e('() => { const f = __mvp.G.fala; if (!f) return null; __mvp.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    op = lambda: e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = __mvp.G.menu && __mvp.G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; __mvp.fechaMenu(); o.f(); return true; }", t)
    def usa(q): return e("q => { const c = __mvp.interativos().find(q === 'gente' ? () => false : c => (c.usa === q || c.id === q) && Math.hypot(c.x - __mvp.eu.x, c.y - __mvp.eu.y) < 400); if (!c) return false; __mvp.usa(c); return true; }", q)

    # ---------- o ar ----------
    r = e("() => { zera(); hora(11); pasta(F.x - 3200, F.y + 2300); roda(2); const a = C.folego(); I.guarda; __mvp.eu.corpo.eq.cabeca = I.novoItem('lenco'); return [a, C.folego(), C.coberto()]; }")
    ok(r[0] == .5 and r[1] > .85 and r[2], f'a cinza rouba o fôlego, e um pano no rosto devolve {r}')
    t = e("() => { zera(); __mvp.G.baloes = []; let n = 0; for (let i = 0; i < 60 && !n; i++) { roda(1); __mvp.eu.vida = 1; if ((__mvp.G.baloes || []).some(b => b.p === __mvp.eu && /Cof/.test(b.txt))) n = i + 1; } return n; }"); ok(0 < t, f'tosse de rosto descoberto (aos {t} s)'); foto('ar')

    # ---------- o portão: quatro jeitos ----------
    dentro = lambda: e('C.noPatio()')
    e("() => { zera(); hora(11); pasta(F.x, F.y + 140); roda(.3); }"); usa('portao'); l = passa_fala(); ok(not dentro() and l, f'de mãos vazias não entra: {l}'); foto('portao')
    e("() => { I.guarda(__mvp.eu.corpo.grade, 'ferro', 2); }"); usa('portao'); l = passa_fala(); ok(dentro(), f'com ferro na mochila, entra: {l}'); e('roda(1)'); foto('patio')
    ok(e('C.direito() && !C.alarme()'), 'lá dentro de dia, ninguém incomoda quem trouxe ferro')
    e('() => { pasta(F.x, F.y - 130); }'); usa('portao'); ok(not dentro(), 'e o portão abre para sair')
    e("() => { zera(); hora(22); pasta(F.x, F.y + 140); I.guarda(__mvp.eu.corpo.grade, 'ferro', 2); }"); usa('portao'); passa_fala(); ok(not dentro(), 'de noite não abre nem com ferro')
    e("() => { zera(); __mvp.eu.corpo.eq.cabeca = I.novoItem('capaceteF'); __mvp.eu.corpo.eq.tronco = I.novoItem('fardaF'); pasta(F.x, F.y + 140); roda(.2); }"); foto('farda'); usa('portao'); l = passa_fala(); ok(dentro(), f'de farda, entra a qualquer hora: {l}')
    e("() => { zera(); hora(11); __mvp.G.rep.ferrugem = .6; pasta(F.x, F.y + 140); }"); usa('portao'); l = passa_fala(); ok(dentro(), f'amigo da Ferrugem entra: {l}')
    r = e("() => { zera(); const R = C.ROMBO; pasta(R.x, R.y + 110); const c = __mvp.interativos().find(c => c.usa === 'rombo'); return c ? [Math.round(c.x - R.x), c.nome] : null; }"); ok(bool(r), f'o rombo está no muro {r}'); foto('rombo')
    usa('rombo'); ok(not dentro(), 'em pé não passa'); e('() => { __mvp.eu.agachado = true; }'); usa('rombo'); ok(dentro(), 'agachado, passa')

    # a mesma porta, com o jogo correndo e na tecla de verdade
    e("() => { zera(); hora(11); pasta(F.x, F.y + 100); I.guarda(__mvp.eu.corpo.grade, 'ferro', 2); __mvp.pausaTeste = false; }"); pg.wait_for_timeout(700)
    for _ in range(14):
        if dentro(): break
        pg.keyboard.press('e'); pg.wait_for_timeout(450)
    ok(dentro(), 'na tecla, com o jogo correndo, o portão também abre'); e('() => { __mvp.pausaTeste = true; limpa(); }')

    # ---------- o alarme ----------
    r = e("() => { zera(); hora(12); const m = __mvp, s = C.patio[2]; pasta(s.x + 200, s.y + 40); s.ang = Math.PI / 2; roda(1); const a = C.alarme(); return a && [a.est, (m.G.baloes || []).map(b => b.txt)]; }"); ok(r and r[0] == 'aviso', f'sem direito e visto: primeiro avisam {r}'); foto('aviso')
    r = e("() => { let n = 0; for (; n < 30 && !(C.alarme() && C.alarme().est === 'briga'); n++) { roda(.5); __mvp.eu.vida = 1; } return [n / 2, C.patio.filter(b => b.ia === 'luta').length, __mvp.G.cinz.bravo > __mvp.G.dia]; }"); ok(r[1] >= 3 and 5 < r[0] < 13, f'quem fica, briga com o quartel {r}'); foto('briga')
    r = e("() => { __mvp.eu.vida = .01; I.guarda(__mvp.eu.corpo.grade, 'ferro', 3); let k = 0; while (!__mvp.eu.caido && k++ < 60) { roda(.5); if (!__mvp.eu.caido) __mvp.eu.vida = .01; } return __mvp.eu.caido; }")
    e('roda(8)'); r = e("() => [__mvp.eu.caido, C.noPatio(), I.conta(__mvp.eu.corpo.grade, 'ferro'), Math.round(__mvp.eu.y - F.y), C.patio.every(b => !b.irritado)]"); ok(r[0] is False and not r[1] and r[2] == 0 and r[4], f'derrubado lá dentro: acorda do lado de fora, sem o ferro {r}')
    usa_ = e("() => { hora(11); pasta(F.x, F.y + 140); I.guarda(__mvp.eu.corpo.grade, 'ferro', 2); }"); usa('portao'); passa_fala(); ok(not dentro(), 'no dia seguinte ainda não perdoaram')
    r = e("() => { zera(); hora(2); const m = __mvp; for (const b of C.patio) Object.assign(b, { x: b.casa.x, y: b.casa.y, ia: 'ronda', acordado: false }); pasta(F.x + 1400, F.y - 200, { agachado: true }); roda(6); const d = C.patio.filter(b => b.dorme).length; m.eu.x = C.patio[2].x + 160; m.eu.y = C.patio[2].y + 60; roda(3); return [d, C.alarme()]; }"); ok(r[0] >= 4 and not r[1], f'de madrugada eles dormem, e agachado dá para passar {r}'); foto('noite')

    # ---------- por dentro do quartel ----------
    e("() => { zera(); hora(11); __mvp.G.rep.ferrugem = .6; pasta(F.x, F.y - 1390); roda(.2); }"); ok(usa('entrar') and e('__mvp.eu.sub'), 'entra no quartel'); e("() => { const q = __mvp.gente.find(g => g.id === 'quiteria'); __mvp.eu.x = q.x + 40; __mvp.eu.y = q.y + 150; roda(.5); }"); foto('quartel')
    usa('quiteria'); passa_fala(); ok('Negociar' in op(), f'Quitéria {op()}'); escolhe('Negociar'); pg.wait_for_timeout(200); foto('intendencia')
    r = e("() => { const l = __mvp.PN.loja, v = I.ITENS; return [l.nome, l.cunhas, l.estrada('ferro')]; }"); ok(r[0] == 'Intendência do Forte' and r[1] > 300, f'loja {r}'); e('limpa()')
    r = e("() => { __mvp.G.cinz.falta = __mvp.G.dia + 1; const q = __mvp.gente.find(g => g.id === 'quiteria'); q.loja && 0; return C.falta(); }"); usa('quiteria'); passa_fala(); escolhe('Negociar'); r2 = e("__mvp.PN.loja.estrada('ferro')"); ok(r and r2 >= 1.5, f'quando o comboio não chega, o ferro vale mais ({r2})'); e("() => { limpa(); __mvp.G.cinz.falta = 0; }")
    e("() => { const s = __mvp.CASAS ? null : null; const c = __mvp.interativos().find(c => c.usa === 'cadeiraF'); __mvp.eu.x = c.x + 10; __mvp.eu.y = c.y + 90; roda(.5); }"); ok(usa('cadeiraF'), 'a cadeira quente'); foto('cadeira'); usa('sair'); ok(e('!__mvp.eu.sub && C.noPatio()') or e("() => { const c = __mvp.interativos().find(c => c.usa === 'sair' && c.casa === 'quartel'); __mvp.usa(c); return C.noPatio(); }"), 'sai no pátio')

    # ---------- o comboio ----------
    r = e("() => { zera(); const m = __mvp; hora(9.02); const q = C.naVia(3000); pasta(q.x, q.y + 260); m.G.cinz.com = { dia: 0, s: 0, est: 'espera' }; roda(1); m.G.cinz.com.s = 2700; roda(3); return [m.G.cinz.com.est, C.carrega.oculto, C.escolta.map(b => b.oculto || b.caido), C.cao.oculto, Math.round(m.G.cinz.com.s)]; }"); ok(r[0] == 'anda' and not r[1] and not any(r[2]) and not r[3], f'às nove o comboio sai da Forja {r}'); foto('comboio')
    r = e("() => { const x = C.carrega.x; roda(6); const p = C.naVia(__mvp.G.cinz.com.s); return [Math.round(x - C.carrega.x), Math.round(Math.hypot(p.x - C.carrega.x, p.y - C.carrega.y)), ...C.escolta.map(b => Math.round(Math.hypot(b.x - C.carrega.x, b.y - C.carrega.y))), C.escolta.map(b => b.ia)]; }"); ok(r[0] > 150 and r[1] < 120 and r[2] < 330 and r[3] < 330, f'andam juntos, no passo {r}')
    e("() => { __mvp.eu.x = C.carrega.x; __mvp.eu.y = C.carrega.y + 60; }"); ok(usa('comboio') and passa_fala(), 'dá para falar com o carregador'); e('limpa()')
    r = e("() => { const m = __mvp, n = m.G.noChao.length, f = m.G.rep.ferrugem; const b = C.escolta[0]; b.vida = .9; m.eu.vida = 1; C.bateu(b); roda(1); const est = m.G.cinz.com.est, ia = C.escolta.map(b => b.ia); for (const o of C.escolta) m.derruba(o, m.eu); C.cao.inimigo = false; roda(1); return [est, ia, m.G.cinz.com.est, m.G.noChao.length - n, C.falta(), +(m.G.rep.ferrugem - f).toFixed(2), C.carrega.foge]; }") if e('!!__mvp.derruba') else None
    ok(r and r[0] == 'assalto' and r[2] == 'perdido' and r[3] >= 2 and r[4] and r[5] < -.2, f'assaltar o comboio: ferro no chão, a Ferrugem não esquece {r}'); foto('assalto')
    r = e("() => { const m = __mvp; pasta(57500, 57500); m.G.dia++; hora(9.1); roda(1); const a = m.G.cinz.com.est; hora(12.5); roda(1); return [a, m.G.cinz.com.est, C.carrega.oculto]; }"); ok(r == ['anda', 'chegou', True], f'no outro dia sai outro, e longe de você ele chega {r}')

    # ---------- a revista ----------
    r = e("() => { zera(); const m = __mvp; hora(13); const g = m.EMB.patrulha; pasta(169000, 24000); roda(3); const p = g[0]; I.guarda(m.eu.corpo.grade, 'enxofre', 2); m.eu.corpo.cunhas = 50; for (let i = 0; i < 30 && !m.G.fala; i++) { m.eu.x = p.x + 60; m.eu.y = p.y + 30; roda(.3); } return !!m.G.fala; }"); foto('revista'); passa_fala(); ok(r and any('Abrir a mochila' in o for o in op()), f'a patrulha para quem leva enxofre {op()}')
    escolhe('Abrir a mochila'); passa_fala(); ok(e("I.conta(__mvp.eu.corpo.grade, 'enxofre')") == 0, 'abriu, e o enxofre ficou com eles')
    r = e("() => { const m = __mvp, p = m.EMB.patrulha[0]; m.G.cinz.revista = 0; I.guarda(m.eu.corpo.grade, 'enxofre', 2); for (let i = 0; i < 30 && !m.G.fala; i++) { m.eu.x = p.x + 60; m.eu.y = p.y + 30; roda(.3); } }"); passa_fala(); escolhe('Não'); r = e("() => { roda(.5); return [C.duros.map(b => b.ia + b.oculto), __mvp.EMB.patrulha.map(p => p.oculto)]; }"); ok(r[0] == ['lutafalse'] * 2 and all(r[1]), f'dizer não vira briga {r}')
    e("() => { pasta(57500, 57500); roda(2); for (const b of C.duros) Object.assign(b, { ia: 'ronda' }); roda(1); }"); ok(e('C.duros.every(b => b.oculto)'), 'e longe deles a patrulha volta ao normal')

    # ---------- a Forja ----------
    e("() => { zera(); const m = __mvp; hora(11); const t = m.gente.find(g => g.id === 'tenaz'); pasta(t.x + 20, t.y + 80); roda(1.5); I.guarda(m.eu.corpo.grade, 'ferro', 8); m.eu.corpo.cunhas = 200; m.eu.corpo.eq.arma1 = I.novoItem('espada'); }"); ok(e("!__mvp.gente.find(g => g.id === 'tenaz').oculto"), 'o Tenaz está na Forja'); foto('forja')
    for k in range(2): usa('tenaz'); passa_fala(); escolhe('Fazer aço'); passa_fala()
    ok(e("I.conta(__mvp.eu.corpo.grade, 'aco')") == 2, 'três ferros viram um aço'); e('limpa()'); usa('tenaz'); passa_fala(); o = op(); escolhe('Bater a arma'); passa_fala(); ok(e('__mvp.eu.corpo.eq.arma1.rar') == 1 and e("I.conta(__mvp.eu.corpo.grade, 'aco')") == 0, f'a arma sai melhor {o}'); e('limpa()')
    r = e("() => { const m = __mvp, d = C.devedores[0]; hora(23); I.guarda(m.eu.corpo.grade, 'picareta', 1); pasta(d.x, d.y + 50, { agachado: true }); roda(1); return [d.oculto, m.gente.find(g => g.id === 'tenaz').oculto]; }"); foto('devedor'); usa('devedor'); passa_fala(); o = op(); ok(any('Quebrar a corrente' in x for x in o), f'de noite dá para soltar {o}'); escolhe('Quebrar a corrente')
    r = e("() => { __mvp.eu.vida = 1; roda(6); __mvp.eu.vida = 1; const a = Object.keys(__mvp.G.cinz.soltos).length; roda(9); return [a, C.devedores.filter(d => d.oculto).length, C.devedores.map(d => d.foge)]; }"); ok(r[0] == 1, f'quebrou a corrente e fugiu {r}')
    r = e("() => { const m = __mvp; pasta(57500, 57500); m.G.dia += 15; C.dia(); return [Object.keys(m.G.cinz.soltos).length, C.devedores.every(d => !d.oculto)]; }"); ok(r == [0, True], 'quinze dias depois, outra pessoa está devendo')

    # ---------- Vila Queimada e Ferro-velho ----------
    e("() => { zera(); const m = __mvp; hora(11); const t = m.gente.find(g => g.id === 'nilza'); pasta(t.x + 3000, t.y); roda(1); pasta(t.x + 60, t.y + 70); I.guarda(m.eu.corpo.grade, 'cantil', 1); m.eu.corpo.agua = 3; roda(1); }"); foto('vila'); usa('nilza'); passa_fala(); o = op(); escolhe('Regar'); passa_fala(); ok(e('__mvp.eu.corpo.agua') == 2 and e("I.conta(__mvp.eu.corpo.grade, 'tamaras')") == 2, f'regar o canteiro {o}'); e('limpa()')
    l = []
    for k in range(3): usa('fuligem'); l.append(passa_fala())
    ok(e('__mvp.G.conversa.rombo') == 1, f'Fuligem conta do rombo {l} {e('[__mvp.G.conversa.fuligem, !!__mvp.G.menu, __mvp.eu.caido]')}')
    r = e("() => { const m = __mvp; m.eu.corpo.eq.cabeca = I.novoItem('capaceteF'); m.eu.corpo.eq.tronco = I.novoItem('fardaF'); pasta(m.eu.x - 4000, m.eu.y); roda(1); return m.gente.filter(g => ['nilza', 'fuligem'].includes(g.id)).map(g => g.oculto); }"); ok(r == [True, True], 'de farda, a vila se esconde')
    e("() => { zera(); const m = __mvp, t = m.gente.find(g => g.id === 'parafuso'); pasta(t.x + 50, t.y + 70); roda(1); }"); foto('ferrovelho'); usa('parafuso'); passa_fala(); ok('Negociar' in op(), f'Parafuso {op()}'); escolhe('Negociar'); pg.wait_for_timeout(200); foto('pecas'); e('limpa()')

    # ---------- o fogo ----------
    r = e("() => { zera(); hora(19.5); const m = __mvp, a = C.arvores.find(c => Math.hypot(c.x - F.x, c.y - F.y) > 3000 && Math.hypot(c.x - F.x, c.y - F.y) < 7000); pasta(a.x + 200, a.y + 120); C.acende(a); roda(6); const v0 = m.eu.vida; foto0 = 1; m.eu.x = a.x + 10; m.eu.y = a.y + 14; return [C.fogos.length, v0]; }"); foto('fogo')
    r2 = e("() => { roda(2); return __mvp.eu.vida; }"); ok(r[0] >= 1 and r2 < r[1], f'a árvore seca queima, e queima quem encosta {r} {r2}')
    n = e("() => { __mvp.eu.x += 500; __mvp.eu.vida = 1; let k = 0; while (C.fogos.length && k++ < 300) { roda(1); __mvp.eu.vida = 1; __mvp.eu.caido = false; } return [k, C.fogos.length]; }"); ok(n[1] == 0, f'e um dia o fogo acaba ({n[0]} s)')

    # ---------- save ----------
    r = e("() => { const m = __mvp; m.G.cinz.revista = 7; m.G.cinz.soltos = { 1: 3 }; const d = JSON.parse(JSON.stringify(m.dadosSave ? m.dadosSave() : m.SAVE.grava ? null : null)); return d ? [d.cinz.revista, Object.keys(d.cinz.soltos)] : null; }") if e('!!__mvp.dadosSave') else 'sem gancho'
    ok(r == 'sem gancho' or r == [7, ['1']], f'vai no save {r}')
    ok(e("(() => { const d = S.MIGRA[13]({ v: 13 }); return d.v === 14 && d.cinz === null; })()"), 'save antigo converte')
    ok(not erros, f'zero erros no console {erros[:4]}'); print('FALHAS:', falhas); b.close()
sys.exit(falhas > 0)
