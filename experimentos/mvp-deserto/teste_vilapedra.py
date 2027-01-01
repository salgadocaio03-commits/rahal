"""A Vila na Pedra viva (26/12/2026): lugares, o dia de cada um, conversas, cofre, bode, Cida, a cobrança do Cascalho e o save.
Uso: python3 teste_vilapedra.py [porta] [lugares|rotina|conversas|cofre|bode|cida|covil|briga|save|desenho]. Fotos em fotos/vila_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=30000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.M = await import('./mundo.js?' + V); window.S = await import('./salvar.js?' + V); window.B0 = await import('./biomas.js?' + V);
      window.L = T.LUGARES_NOVOS; m.pausaTeste = true; window.m = m; window.G = m.G; window.eu = m.eu; window.B = m.BIO; window.V = m.VPE; window.VP = L.vilapedra;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, sub = false) => { limpa(); G.evento = null; G.tormenta = null; Object.assign(eu, { x, y, sub, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, fol: 1 }); eu.need = { fome: .1, sede: .1, sono: .1 }; m.passo(1 / 30); };
      window.roda = s => { for (let i = 0; i < s * 30; i++) m.passo(1 / 30); }; window.hora = h => { G.min = h * 60; };
      window.zera = () => { eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) eu.corpo.eq[k] = null; };
      window.da = (id, n = 1) => I.guarda(eu.corpo.grade, id, n); window.toma = id => { const x = eu.corpo.grade.l.find(q => q.it.id === id); m.usaItem(x); roda(2.5); };
      window.fala = nome => { if (nome === 'Dona Serra') { const d = m.VER.dona; pasta(d.x + 40, d.y + 40); m.VER.falaSerra(); return true; } const c = m.cidadaos.find(c => c.nome === nome) || m.bandidos.find(c => c.nome === nome); if (!c) return 'sem ' + nome; c.oculto = false; pasta(c.x + 40, c.y + 40, !!c.sub); m.usa(c); return true; }; }""")
    def foto(n): e('() => { roda(2.5); m.desenha(); }'); pg.wait_for_timeout(700); e('() => m.desenha()'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/vila_{n}.png')
    def passa_fala():
        l = []
        for _ in range(6):
            f = e('() => { const f = G.fala; if (!f) return null; m.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    op = lambda: e('G.menu ? G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = G.menu && G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; m.fechaMenu(); o.f(); return true; }", t)
    def fala(id):
        r = e("id => { const c = V.de(id) || V.cobra[0]; if (c.oculto) return 'escondido'; pasta(c.x + 40, c.y + 36, !!c.sub); m.usa(c); return true; }", id); return r
    def nova(): e("() => { V.comeca(null); G.emb.covil = 0; G.rep.bandidos = 0; for (const id of ['firma','tonico','damiao','nuno','abilio','marilda','rosalvo','dita','gute','cida']) G.conversa[id] = 0; }")
    ONDE = """h => { hora(h); roda(.2); return Object.fromEntries(V.l.map(c => [c.id, [Math.round(c.x), Math.round(c.y), !!c.sub, !!c.oculto, c.alto || 0, c.sentado]])); }"""

    def lugares():
        r = e("""() => ['bar_pedra', 'roldana', 'curral', 'mirante_pedra'].map(n => { const c = m.M.terras.todas.filter(c => c.nome === n); return [n, c.length, c[0] && c[0].x - VP.x, c[0] && c[0].y - VP.y]; })"""); ok(all(q[1] == 1 or q[0] == 'curral' for q in r), f'as quatro peças no lugar {r}')
        for id, casa in (('barP', 'bar'), ('abilioP', 'casa do Abílio')):
            r = e("""id => { hora(12); const c = m.M.terras.todas.find(c => c.usa === 'entrar' && c.casa === id); pasta(c.x, c.y + 34); const a = eu.x, b = eu.y; roda(.4); const livre = Math.hypot(eu.x - a, eu.y - b) < 12; m.usa(c); roda(1); const dentro = eu.sub; const s = m.M.coisas.find(c => c.usa === 'sair' && Math.hypot(c.x - eu.x, c.y - eu.y) < 300) ; return [livre, dentro, !!s, Math.round(eu.x), Math.round(eu.y)]; }""", id); ok(r[0] and r[1], f'{casa}: entra pela porta {r}')
        r = e("""() => V.l.flatMap(c => c.ag.filter(([h, q]) => !q.some && !q.alto && !q.senta).map(([h, q]) => { const p = { x: q.x, y: q.y, raio: 14, vx: 0, vy: 0, sub: !!q.sub }; m.empurra(p); return [c.id, h, Math.round(Math.hypot(p.x - q.x, p.y - q.y))]; })).filter(q => q[2] > 6)"""); ok(not r, f'ninguém marcado dentro de parede {r}')
        r = e("async () => { hora(12); pasta(VP.x, VP.y + 200); roda(2); const t = performance.now(); for (let i = 0; i < 120; i++) m.passo(1 / 60); return (performance.now() - t) / 120; }"); ok(r < 4, f'a conta por quadro: {r:.2f} ms')

    def rotina():
        nova(); e("() => { pasta(VP.x, VP.y + 260); }")
        dia = {h: e(ONDE, h) for h in (3, 7, 10, 12.6, 15, 18, 20.5, 23.5)}
        ok(all(dia[10][k][3] is False for k in ('firma', 'tonico', 'abilio', 'marilda', 'rosalvo', 'dita', 'gute', 'cida')), 'de dia, a vila está na rua')
        ok(e("() => { hora(10); roda(.3); return ['damiao', 'nuno'].every(k => { const C = m.casaEm(V.de(k).x, V.de(k).y); return C && C.id === 'cobreM'; }); }"), 'os dois irmãos estão na mina'); ok(dia[10]['gute'][4] > 200 and dia[20.5]['marilda'][4] > 200 and dia[20.5]['gute'][4] == 0, 'o Gute vigia de dia, a Marilda de noite')
        ok(dia[20.5]['damiao'][2] and dia[20.5]['nuno'][2] and dia[20.5]['damiao'][5] and abs(dia[20.5]['damiao'][0] - dia[20.5]['nuno'][0]) > 600, 'à noite os irmãos bebem em pontas opostas')
        ok(sum(1 for k in dia[20.5] if dia[20.5][k][2]) >= 5, 'bar cheio de noite'); ok(sum(1 for k in dia[3] if not dia[3][k][3]) <= 2, 'de madrugada quase todo mundo dorme')
        ok(not dia[23.5]['firma'][3], 'a Firma fecha por último')
        # à vista: ninguém pisca de um lugar para o outro
        r = e("""() => { hora(18.4); pasta(VP.x + 100, VP.y + 120); roda(1); G.min = 18 * 60 + 35; const pulos = []; const ant = {}; for (let i = 0; i < 30 * 75; i++) { m.passo(1 / 30); for (const c of V.l) { const a = ant[c.id]; if (a && !c.oculto && !a.o && !!a.s === !!c.sub && m.naTela(c) && Math.hypot(c.x - a.x, c.y - a.y) > 40) pulos.push([c.id, i, Math.round(Math.hypot(c.x - a.x, c.y - a.y))]); ant[c.id] = { x: c.x, y: c.y, o: c.oculto, s: c.sub }; } } return [pulos, V.l.map(c => [c.id, c.chegou, !!c.sub, Math.round(c.x - VP.x), Math.round(c.y - VP.y)])]; }"""); ok(not r[0], f'na troca de hora todos andam {r[0][:4]}'); ok(all(q[1] for q in r[1]), f'todos chegam {[q for q in r[1] if not q[1]]}')
        r = e("""() => { hora(18.8); const M0 = V.lugar(V.de('marilda'), 20); pasta(M0.x - 200, M0.y + 140); roda(.5); G.min = 19 * 60 + 1; let max = 0, passos = 0, ant = 0; const c = V.de('marilda'); for (let i = 0; i < 30 * 50 && !(c.chegou && c.alto); i++) { m.passo(1 / 30); if (c.alto !== ant) passos++; ant = c.alto; } return [c.alto, passos]; }"""); ok(r[0] == 236 and r[1] > 40, f'a Marilda sobe a escada aos poucos {r}')
        r = e("""() => { hora(16.9); const [x, y, w, h] = m.CASAS.find(c => c.id === 'barP').sala; pasta(x + 450, y + 380, true); roda(.5); G.min = 17 * 60 + 1; let viu = 0; const c = V.de('damiao'); for (let i = 0; i < 30 * 40 && !c.sentado; i++) { m.passo(1 / 30); if (c.sub && !c.oculto && !c.chegou) viu++; } return [c.sentado, viu]; }"""); ok(r[0] == 2 and r[1] > 10, f'visto de dentro, ele entra pela porta e vai sentar {r}')

    def conversas():
        nova(); quando = {'firma': 12, 'tonico': 10, 'damiao': 19, 'nuno': 19, 'abilio': 10, 'marilda': 10, 'rosalvo': 10, 'dita': 10, 'gute': 20, 'cida': 10}
        for id, h in quando.items():
            e("h => { hora(h); pasta(VP.x, VP.y + 260); roda(.3); }", h); r = fala(id); l = passa_fala(); o = op(); ok(r is True and l and len(o) >= 2, f'{id}: {o}'); e('limpa()')
            fala(id); passa_fala(); ok(escolhe('Conversar') and len(passa_fala()) >= 1, f'{id}: tem conversa'); e('limpa()')
        r = e("() => { hora(12); G.dia = 2; const a = eu.corpo.cunhas; m.usa(m.M.coisas.find(c => c.usa === 'livroP')); return G.fala && G.fala.linhas.length; }"); ok(r >= 2, 'o livro de contas'); e('limpa()')
        e("() => { hora(12); eu.corpo.cunhas = 200; }"); fala('firma'); passa_fala(); ok(escolhe('Comer e beber') and e("m.PN.aberto"), 'o balcão da Firma abre'); r = e("G.lojas.firma.grade.l.map(q => q.it.id)"); ok(len(r) >= 3, f'com {r}'); e('limpa()')
        fala('firma'); passa_fala(); ok(escolhe('boatos') and passa_fala(), 'conta um boato'); e('limpa()')
        e("() => { eu.need.sono = .8; }"); e("id => { const c = V.de('firma'); pasta(c.x + 40, c.y + 40, true); eu.need.sono = .8; m.usa(c); }", 0); passa_fala(); ok(escolhe('Alugar'), 'aluga a cama'); e("() => roda(6)"); pg.wait_for_timeout(1500); r = e("() => { roda(8); return [eu.need.sono, eu.sub]; }"); ok(r[0] < .5, f'dorme {r}'); e('limpa()')
        e("() => { hora(10); G.dia++; pasta(VP.x, VP.y + 260); roda(.3); const c = V.de('dita'); pasta(c.x + 40, c.y + 36); eu.ferida = { cabeca: 0, tronco: .5, braco: 0, pernas: .5 }; eu.vida = .5; eu.sangra = .1; m.usa(c); }"); passa_fala(); ok(escolhe('feridas'), 'a Dita cuida'); r = e("[eu.vida, eu.sangra, eu.ferida.tronco]"); ok(r[0] == 1 and r[1] == 0 and r[2] < .3, f'ficou melhor {r}'); passa_fala(); e('limpa()')

    def cofre():
        nova(); r = e("""() => { hora(12.5); const c = m.M.coisas.find(c => c.usa === 'cofreP'); pasta(c.x - 30, c.y + 50, true); roda(.5); window.cof = c; const a = G.vp.conf; m.usa(c); return [!!G.menu, G.vp.conf < a]; }"""); ok(r == [False, True], f'com ele ali, não dá {r}')
        r = e("() => { hora(16); pasta(cof.x - 30, cof.y + 50, true); roda(.5); m.usa(cof); return G.menu.opcoes.map(o => [o.txt, !!o.off]); }"); ok(r[0][1], f'sem gazua, não abre quieto {r}')
        e("() => { limpa(); da('gazuas', 9); da('gazuas', 9); m.usa(cof); }"); n = 0
        while e("G.vp.cofre") and n < 25: n += 1; e("() => { if (!G.menu && !G.fala) m.usa(cof); }"); escolhe('gazua'); e("() => { roda(4); }")
        r = e("[G.vp.cofre, eu.corpo.cunhas, G.vp.roubou, G.vp.nova]"); ok(r[0] == 0 and r[1] >= 90 and r[2] and r[3] == 'roubo', f'com gazua, esvazia {r}'); e('limpa()')
        e("() => { hora(12); }"); fala('firma'); l = passa_fala(); ok(any('cofre' in x for x in l), f'a vila comenta {l[:1]}'); e('limpa()')
        nova(); r = e("() => { hora(23.5); pasta(cof.x - 30, cof.y + 50, true); roda(.5); m.usa(cof); const o = G.menu.opcoes.find(o => o.txt.includes('Forçar')); m.fechaMenu(); o.f(); return [G.vp.cofre, G.fala && G.fala.quem, G.vp.conf]; }"); ok(r[0] > 0 and r[1] and r[2] < 0, f'de noite, com barulho, ele acorda {r}'); passa_fala(); e('limpa()')

    def bode():
        nova(); r = e("() => { const f = m.cargaDe('bode'); return [f.dono, f.grade.w, f.grade.h, m.FERAS.filter(q => q.fera === 'bode').length, m.ITENS ? 1 : 0]; }"); ok(r[0] is False and r[3] == 3, f'três no curral, um à venda {r}')
        e("() => { eu.corpo.cunhas = 1000; hora(10); pasta(VP.x, VP.y + 260); roda(.3); }"); fala('rosalvo'); passa_fala(); ok(escolhe('Comprar o bode'), 'o Rosalvo vende'); r = e("[m.cargaDe('bode').dono, eu.corpo.cunhas]"); ok(r[0] and r[1] < 700, f'comprado {r}'); e('limpa()')
        r = e("""() => { const f = m.cargaDe('bode'); pasta(VP.x - 1100, VP.y + 700); eu.x = f.x - 240; eu.y = f.y + 260; roda(14); return [Math.round(Math.hypot(f.x - eu.x, f.y - eu.y)), f.modo]; }"""); ok(r[0] < 260, f'sai do curral e vem com você {r}')
        r = e("() => { const f = m.cargaDe('bode'); limpa(); m.usa(f); return G.menu ? G.menu.opcoes.map(o => o.txt) : G.fala && G.fala.linhas; }"); ok(bool(r), f'fala com ele {r}'); e('limpa()')

    def cida():
        nova(); e("() => { eu.corpo.cunhas = 300; hora(10); pasta(VP.x, VP.y + 260); roda(.3); }"); fala('cida'); passa_fala(); o = op(); t = next((x for x in o if 'ontrat' in x or 'cunhas' in x), None); ok(t and escolhe(t), f'dá para chamar a Cida {o}'); passa_fala(); e('limpa()')
        r = e("() => { const c = V.de('cida'); roda(1); eu.x -= 500; eu.y += 300; roda(8); return [c.contratado, G.merc && G.merc.id, Math.round(Math.hypot(c.x - eu.x, c.y - eu.y)), c.oculto]; }"); ok(r[0] and r[1] == 'cida' and r[2] < 300, f'ela anda com você {r}')
        r = e("() => { const d = m.dadosSave(); return [!!d.merc, d.vp.cob > 0]; }"); ok(all(r), 'vai para o save')
        r = e("() => { const c = V.de('cida'); m.dispensa(c); roda(1); pasta(VP.x + 6000, VP.y); roda(.5); pasta(VP.x, VP.y + 260); hora(10); roda(1); return [c.contratado, G.merc, Math.round(Math.hypot(c.x - V.lugar(c, 10).x, c.y - V.lugar(c, 10).y))]; }"); ok(not r[0] and not r[1] and r[2] < 60, f'dispensada, volta para a corda {r}')

    def covil():
        nova(); r = e("() => { hora(11); const c = m.bandidos.find(b => b.grupo === 'covil'); G.rep.bandidos = .5; Object.assign(c, { caido: false, oculto: false, dorme: false, irritado: false, ia: 'ronda' }); eu.sub = false; eu.x = c.x + 60; eu.y = c.y + 20; eu.vida = 1; const a = m.interativos().some(c => c.usa === 'contaCovil'); G.vp.armas = 1; const i = m.interativos().find(c => c.usa === 'contaCovil'); if (!i) return [a, 0]; m.usa(i); return [a, 1]; }"); passa_fala(); ok(r == [False, 1] and escolhe('Contar das armas'), f'dá para contar ao Cascalho no Covil {r}'); passa_fala(); r = e("[G.vp.entregue > 0, G.vp.armas, G.vp.conf]"); ok(r == [True, 0, -1], f'e a vila fica sabendo {r}')

    def briga():
        nova(); r = e("""() => { G.vp.fase = 'hoje'; G.vp.cofre = 150; hora(10); pasta(VP.x + 80, VP.y + 330); roda(1); const a = !!V.cena(); let f = []; for (let i = 0; i < 90 && V.cena(); i++) { roda(1); const c = V.cena(); if (c && f[f.length - 1] !== c.f) f.push(c.f); } return [a, f, G.vp.cofre, G.vp.fase, G.vp.cob - G.dia]; }"""); ok(r[0] and r[1][:3] == ['chega', 'conta', 'sai'] and r[2] == 30 and r[3] == '' and r[4] == 8, f'vêm, contam, levam e vão embora {r}')
        CENA = "() => { G.vp.fase = 'hoje'; G.evento = null; hora(10); pasta(VP.x + 80, VP.y + 330); for (let i = 0; i < 70; i++) { roda(1); if (V.cena() && V.cena().f === 'conta') break; } const c = V.cobra[0]; pasta(c.x + 50, c.y + 30); m.usa(c); return V.cena() && V.cena().f; }"
        nova(); r = e(CENA); passa_fala(); o = op(); ok(r == 'conta' and len(o) == 3, f'dá para falar com eles {o}')
        e("() => { eu.corpo.cunhas = 300; limpa(); m.usa(V.cobra[0]); }"); passa_fala(); ok(escolhe('Pagar pela vila'), 'pagar por eles'); passa_fala(); r = e("[eu.corpo.cunhas, G.vp.cofre, V.cena().f, G.vp.conf]"); ok(r[0] == 180 and r[1] == 96 and r[2] == 'sai' and r[3] > 0, f'{r}')
        nova(); e(CENA); passa_fala(); ok(escolhe('Mandar os dois'), 'mandar embora'); r = e("() => { const v = V.bando.filter(b => !b.oculto); return [v.length, v.map(b => b.ia), V.cobra.every(c => c.oculto), V.cena().f]; }"); ok(r[0] >= 2 and set(r[1]) == {'luta'} and r[2] and r[3] == 'briga', f'vira briga {r}')
        r = e("() => { for (const b of V.bando) if (!b.oculto) m.derruba(b, eu); roda(1); return [V.cena(), G.vp.vit, G.vp.nova, G.vp.conf]; }"); ok(r[0] is None and r[1] == 1 and r[2] == 'venceu' and r[3] > .3, f'vencida, a vila lembra {r}')
        e("() => { hora(12); }"); fala('firma'); l = passa_fala(); ok(any('conta da casa' in x for x in l), f'e comenta {l[:1]}'); e('limpa()')
        nova(); e("() => { G.emb.covil = 0; eu.corpo.grade.l.length = 0; da('faca', 1); da('espada', 1); hora(10); pasta(VP.x, VP.y + 260); roda(.3); }"); fala('marilda'); passa_fala(); ok(escolhe('Deixar uma arma'), 'a Marilda guarda armas'); r = op(); e("() => { const o = G.menu.opcoes[0]; m.fechaMenu(); o.f(); }"); r2 = e("[G.vp.armas, G.vp.conf]"); ok(r2[0] == 1 and r2[1] > 0, f'{r} {r2}'); e('limpa()')
        e(CENA); passa_fala(); ok(escolhe('Contar das armas') and escolhe('Contar tudo'), 'dá para trair'); passa_fala(); r = e("() => { G.dia++; hora(10); pasta(VP.x + 9000, VP.y); roda(1); pasta(VP.x, VP.y + 260); roda(1); return [G.vp.entregue > 0, V.de('marilda').oculto, V.de('cida').oculto, G.vp.conf]; }"); ok(all(r[:3]) and r[3] == -1, f'a Marilda e a Cida somem {r}'); fala('gute') if False else None
        nova(); r = e("() => { const f = []; pasta(VP.x + 60000, VP.y); G.vp.cofre = 0; for (let i = 0; i < 60; i++) { G.dia++; V.dia(); } return [G.vp.pobre, G.vp.cofre, G.vp.cob - G.dia, ['damiao', 'dita', 'rosalvo'].filter(k => V.foi(V.de(k))).length]; }"); ok(0 <= r[0] <= 1 and r[2] <= 9, f'dois meses sozinha: a conta anda {r}')
        r = e("() => { G.vp.pobre = .9; m.abasteceLojas(); const a = G.lojas.jandira.grade.l.length; G.vp.pobre = 0; m.abasteceLojas(); return [a, G.lojas.jandira.grade.l.length]; }"); ok(r[0] < r[1] * .75, f'vila pobre, prateleira vazia {r}')
        nova(); r = e("() => { G.emb.covil = G.dia + 12; G.vp.cob = G.dia; V.dia(); return [G.vp.fase, G.vp.nova, G.vp.cob > G.dia]; }"); ok(r == ['', 'livre', True], f'sem o Covil, ninguém cobra {r}')
        e("() => { hora(8); pasta(VP.x, VP.y + 260); roda(.3); G.vp.cofre = 200; }"); e("() => { hora(8); roda(.2); }"); fala('abilio'); passa_fala(); fala('abilio'); passa_fala(); ok(escolhe('Dizer o que faria') and escolhe('Remédio'), 'o dinheiro guardado vira outra coisa'); r = e("[G.vp.gasto, G.vp.cofre]"); ok(r == ['remedio', 0], str(r)); passa_fala(); e('limpa(); G.emb.covil = 0')

    def save():
        nova(); r = e("() => { G.vp.conf = .4; G.vp.armas = 2; G.vp.pobre = .3; const d = JSON.parse(JSON.stringify(m.dadosSave())); V.comeca(null); V.comeca(d.vp); return [d.v || S.SAVE_V, G.vp.conf, G.vp.armas, G.vp.pobre]; }"); ok(r[0] == 36 and r[1:] == [.4, 2, .3], f'o save guarda a vila {r}')
        r = e("() => { const d = S.MIGRA[30]({ v: 30 }); V.comeca(d.vp); return [d.v, G.vp.conf, G.vp.cofre]; }"); ok(r[0] == 31 and r[1] == 0 and r[2] > 0, f'save antigo começa do zero {r}')
        r = e("() => { V.comeca({ conf: 'x', cofre: null, cob: NaN }); return [G.vp.conf, G.vp.cofre, Number.isFinite(G.vp.cob)]; }"); ok(r == [0, 96, True], f'save estragado não quebra {r}')

    def desenho():
        nova(); e("() => { hora(10.5); }")
        for n, dx, dy, h in (('praca', 60, 200, 10.5), ('bar', 1050, 260, 10.5), ('barnoite', 1050, 260, 21), ('roldana', -860, -120, 10.5), ('curral', -700, 640, 10.5), ('mirante', 640, 470, 10.5), ('bigorna', 560, 40, 10.5)):
            e("([x, y, h]) => { hora(h); pasta(VP.x + x, VP.y + y); roda(1); }", [dx, dy, h]); pg.wait_for_timeout(1600); foto(n)
        for n, c, h in (('dentro_bar', 'barP', 20.5), ('dentro_abilio', 'abilioP', 12.5)):
            e("([c, h]) => { hora(h); const [x, y, w, a] = m.CASAS.find(q => q.id === c).sala; pasta(x + w / 2, y + a - 90, true); roda(1); }", [c, h]); pg.wait_for_timeout(1600); foto(n)
    for n, f in dict(lugares=lugares, rotina=rotina, conversas=conversas, cofre=cofre, bode=bode, cida=cida, covil=covil, briga=briga, save=save, desenho=desenho).items():
        if PARTE in ('tudo', n): f()
    ok(not erros, f'sem erros {erros[:3]}'); print('FALHAS:', falhas)
