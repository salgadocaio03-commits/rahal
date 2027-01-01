"""Armas de longe (26/12/2026): arcos, besta, facas, flechas, mira que passa, número do dano e quem atira de volta.
    python3 teste_longe.py PORTA [ficha|tiro|besta|facas|flechas|jeitos|mira|numeros|controle|deles|save|desenho]"""
import sys
from playwright.sync_api import sync_playwright
P = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = b.new_page(viewport={'width': 1280, 'height': 720}); er = []
    g.on('pageerror', lambda x: er.append(str(x)[:400])); g.on('console', lambda m: m.type == 'error' and er.append(m.text[:300]))
    g.goto(f'http://localhost:{P}/experimentos/mvp-deserto/#dev'); g.wait_for_function('window.__mvp', timeout=60000); e = g.evaluate
    for _ in range(40):
        if e('__mvp.G.modo') == 'jogo': break
        g.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); g.wait_for_timeout(300)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.N = await import('./entrada.js?' + V); window.m = m; window.G = m.G; window.eu = m.eu; m.pausaTeste = true;
      window.ARCOS = ['arco', 'arcoLongo', 'arcoChifre', 'arcoCipo', 'arcoMola', 'arcoMastro', 'arcoOsso', 'arcoEspinha', 'arcoRaio']; window.TODAS = [...ARCOS, 'besta', 'cintoFacas'];
      window.lista = m.bandidos.filter(b => !b.grupo && !b.chefe && !b.procurado && !b.cacado);
      window.limpa = () => { m.fechaFala(); m.fechaMenu && m.fechaMenu(); if (m.PN.aberto) m.fechaPainel(); G.evento = null; };
      window.monta = (arma, n = 1, d = 300, ex = {}) => { limpa(); N.E.teclas.clear(); N.limpa(); Object.assign(eu, { x: 30000, y: 24500, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, fol: 1, trava: null, agachado: false, ang: Math.PI / 2, dir: 2 }); G.flechas.length = 0; G.nums.length = 0; G.noChao.length = 0; G.torm = 0; G.min = 660;
        eu.corpo.grade.l.length = 0; eu.corpo.eq.arma1 = I.novoItem(arma); eu.corpo.eq.arma2 = null; I.guarda(eu.corpo.grade, 'flecha', 20); I.guarda(eu.corpo.grade, 'facaArr', 6);
        for (const q of [...m.bandidos, ...m.FERAS]) if (Math.hypot(q.x - eu.x, q.y - eu.y) < 3000) q.x += 9000; for (const b of m.bandidos) if (lista.includes(b)) b.oculto = true;
        window.B = lista.slice(0, n); B.forEach((b, i) => { if (b.caido) m.levanta(b); for (const k in b.ferida) if (typeof b.ferida[k] === 'number') b.ferida[k] = 0; Object.assign(b, { oculto: false, caido: false, apagado: 0, vida: 1, vidaMax: 1, sangra: 0, st: {}, estado: 'livre', acao: null, ia: 'luta', viu: 1, cravadas: null, amarrado: 0, aberto: 0, x: eu.x + d, y: eu.y + i * 120, ...ex }); b.corpo.eq.tronco = b.corpo.eq.cabeca = b.corpo.eq.pernas = null; }); };
      // passa o tempo com os alvos parados
      window.quieto = (s, f) => { for (let i = 0; i < s * 60; i++) { for (const b of B) if (!b.caido) { b.cd = 99; b.bloqueando = false; b.blTempo = 0; b.reagiu = 1; b.vx = b.vy = 0; if (b.estado !== 'atordoado') b.estado = 'livre'; b.x0 ??= 0; } if (f) f(i); m.passo(1 / 60); N.limpa(); eu.vida = 1; eu.fol = Math.max(eu.fol, .5); } };
      window.K = (c, on) => dispatchEvent(new KeyboardEvent(on ? 'keydown' : 'keyup', { code: c, key: c, bubbles: true }));
      window.atira = (s, depois = .9) => { K('KeyJ', 1); quieto(s); K('KeyJ', 0); quieto(depois); }; }""")
    def ficha():
        L = "[...TODAS, 'facaArr', 'flechaFerro', 'flechaFogo']"
        r = e("() => %s.filter(i => !I.ITENS[i] || !I.ITENS[i].desc || !I.ICONE[i] || !I.ICONE[i].naturalWidth)" % L); ok(not r, f'todas têm ficha e ícone {r}')
        r = e("() => %s.filter(i => !Object.values(I.LOJAS).some(l => l.vende.includes(i)))" % L); ok(not r, f'todas estão à venda em algum lugar {r}')
        r = e("() => { const f = {}; for (const [k, l] of Object.entries(I.LOJAS)) for (const i of ARCOS) if (I.ITENS[i].bioma && l.vende.includes(i)) (f[I.ITENS[i].bioma] = f[I.ITENS[i].bioma] || []).push(k + ':' + (I.sempreTem(k, i) ? 'sempre' : 'NAO') + (l.vende.includes('flecha') ? '' : ' SEM FLECHA')); return f; }"); print('  ', r)
        ok(len(r) == 7 and not any('NAO' in x or 'SEM' in x for l in r.values() for x in l), 'cada um dos sete biomas vende o seu arco, sempre, com flecha ao lado')
        r = e("() => TODAS.filter(i => { eu.corpo.eq.arma1 = I.novoItem(i); m.abrePainel('inventario'); const t = document.getElementById('painel').innerText; m.fechaPainel(); return !t.includes(I.ITENS[i].nome) || /undefined|NaN/.test(t); })"); ok(not r, f'a tela do inventário abre com cada uma na mão {r}')
    def tiro():
        r = e("() => Object.fromEntries(TODAS.map(a => { monta(a); eu.trava = B[0]; const n = I.conta(eu.corpo.grade, I.ITENS[a].municao || 'flecha'); atira(1.6); return [a, [+(1 - B[0].vida).toFixed(2), n - I.conta(eu.corpo.grade, I.ITENS[a].municao || 'flecha')]]; }))"); print('  ', r)
        ok(all(v[0] > .08 and v[1] == 1 for v in r.values()), 'cada uma acerta a 300 passos e gasta uma')
        r = e("() => ARCOS.map(a => { const q = s => { let t = 0; for (let i = 0; i < 5; i++) { monta(a); eu.trava = B[0]; atira(s); t += 1 - B[0].vida; } return t / 5; }; const c = I.ITENS[a].puxa; return [a, +(q(c + .1) / q(c * .45)).toFixed(1)]; })"); print('  ', r); ok(all(x[1] > 1.5 for x in r), 'corda cheia vale bem mais que um tiro afobado')
        r = e("() => ARCOS.map(a => { const c = I.ITENS[a].puxa; monta(a); eu.trava = B[0]; let cheia = 0; K('KeyJ', 1); for (let i = 0; i < 150; i++) { m.passo(1/60); N.limpa(); if (eu.acao && eu.acao.puxa === 1) { cheia = i / 60; break; } } K('KeyJ', 0); quieto(.5); return Math.abs(cheia - c) < .12; })"); ok(all(r), 'cada corda tem o seu tempo')
    def besta():
        e("() => { monta('besta'); eu.trava = B[0]; atira(.25, .6); }"); r = e("[eu.corpo.eq.arma1.solta, 1 - B[0].vida]"); ok(r[0] is True and r[1] > .2, f'armada, um toque já atira {r}')
        e("() => { K('KeyJ', 1); quieto(.3); }"); r = e("[eu.estado, m.quadroDe(eu)]"); ok(r == ['arma', 'agachado'], f'depois arma de joelho no chão {r}')
        e("() => { K('KeyJ', 0); quieto(2.2); }"); ok(e("eu.estado === 'livre' && !eu.corpo.eq.arma1.solta"), 'em uns dois segundos está armada de novo')
        e("() => { eu.corpo.eq.arma1.solta = true; K('KeyJ', 1); quieto(.3); K('KeyJ', 0); K('Space', 1); quieto(.1); K('Space', 0); quieto(.8) }"); ok(e("eu.corpo.eq.arma1.solta && eu.estado !== 'arma'"), 'rolar larga a corda no meio, e ela continua desarmada')
        r = e("() => { const q = (a, roupa) => { let t = 0; for (let i = 0; i < 12; i++) { monta(a); if (roupa) { B[0].corpo.eq.tronco = I.novoItem('placas'); B[0].corpo.eq.cabeca = I.novoItem('capacete'); B[0].corpo.eq.pernas = I.novoItem('grevas'); } eu.trava = B[0]; atira(1); t += 1 - B[0].vida; } return t / 12; }; return ['arco', 'besta', 'arcoMola'].map(a => q(a, 1) / q(a, 0)); }"); print('  ', r); ok(r[1] > r[0] + .05 and r[2] > r[0] + .03, 'besta e arco de mola perdem menos na armadura')
    def facas():
        r = e("() => { monta('cintoFacas'); eu.trava = B[0]; for (let i = 0; i < 6; i++) atira(.35, .5); return [I.conta(eu.corpo.grade, 'facaArr'), G.noChao.filter(c => c.id === 'facaArr').reduce((s, c) => s + c.q, 0)]; }"); ok(r == [0, 6], f'seis facas saem e as seis ficam no chão {r}')
        r = e("() => { atira(.35, .3); return G.flechas.length; }"); ok(r == 0, 'sem faca, não atira nada')
        r = e("() => { const c = G.noChao.find(c => c.id === 'facaArr'); Object.assign(eu, { x: c.x, y: c.y + 10 }); for (let i = 0; i < 6; i++) { const k = m.interativos().find(k => k.usa === 'chao' && k.ref.id === 'facaArr'); if (!k) break; m.usa(k); window.nVezes = i + 1; } return [I.conta(eu.corpo.grade, 'facaArr'), nVezes]; }"); ok(r[0] == 6 and r[1] <= 2, f'apanha todas em volta de uma vez {r}')
        ok(e("m.ITENS.cintoFacas.soEu"), 'só você usa o cinto')
    def flechas():
        r = e("() => { monta('arco'); I.guarda(eu.corpo.grade, 'flechaFerro', 5); I.guarda(eu.corpo.grade, 'flechaFogo', 5); G.itn.mun = null; const l = [m.UTI.flecha()]; K('KeyJ', 1); quieto(.2); for (let i = 0; i < 3; i++) { K('KeyE', 1); quieto(1/60); K('KeyE', 0); quieto(.1); l.push(m.UTI.flecha()); } l.push(eu.estado); K('KeyJ', 0); quieto(.6); return l; }"); ok(r == ['flecha', 'flechaFerro', 'flechaFogo', 'flecha', 'puxa'], f'com a corda na mão, E troca a flecha {r}')
        r = e("() => { G.itn.mun = 'flechaFogo'; monta('arco'); I.guarda(eu.corpo.grade, 'flechaFogo', 5); eu.trava = B[0]; atira(1); const f = !!(B[0].st && B[0].st.fogo); quieto(2); return [f, I.conta(eu.corpo.grade, 'flechaFogo'), G.noChao.filter(c => c.id === 'flechaFogo').length, B[0].cravadas]; }"); ok(r[0] and r[1] == 4 and r[2] == 0 and not r[3], f'a de fogo queima quem leva e não volta {r}')
        r = e("() => { const q = (f, roupa) => { let t = 0; for (let i = 0; i < 14; i++) { monta('arco'); I.guarda(eu.corpo.grade, 'flechaFerro', 5); G.itn.mun = f; if (roupa) { B[0].corpo.eq.tronco = I.novoItem('placas'); B[0].corpo.eq.cabeca = I.novoItem('capacete'); B[0].corpo.eq.pernas = I.novoItem('grevas'); } eu.trava = B[0]; atira(1); t += 1 - B[0].vida; } return t / 14; }; return [q('flecha', 1), q('flechaFerro', 1), q('flecha', 0), q('flechaFerro', 0)].map(x => +x.toFixed(3)); }"); ok(r[1] > r[0] * 1.06, f'a de ferro entra na armadura {r}'); ok(abs(r[2] - r[3]) < .06, 'sem armadura, dá no mesmo')
        r = e("() => { monta('arco'); G.itn.mun = 'flechaFogo'; return m.UTI.flecha(); }"); ok(r == 'flecha', 'acabou a escolhida, vai a que houver')
        r = e("() => { monta('arco'); I.guarda(eu.corpo.grade, 'trapos', 1); I.guarda(eu.corpo.grade, 'oleo', 1); limpa(); m.FOG.construir(); const o = G.menu.opcoes.find(o => o.txt === 'Flechas de fogo'); const off = o.off; m.fechaMenu(); o.f(); return [off, I.conta(eu.corpo.grade, 'flechaFogo'), I.conta(eu.corpo.grade, 'flecha')]; }"); ok(not r[0] and r[1:] == [5, 15], f'dá para fazer no menu Construir {r}')
        r = e("() => { monta('arco'); G.itn.mun = 'flecha'; eu.trava = null; eu.ang = Math.PI / 2; B[0].oculto = true; atira(1, 2.2); return G.noChao.map(c => c.id); }"); ok(r == ['flecha'], f'a que erra fica no chão {r}')
    def jeitos():
        q = "(a, d, ex, n = 8) => { let t = 0, k = 0; for (let i = 0; i < n; i++) { monta(a, 1, d, ex || {}); eu.trava = B[0]; let o = B[0], v = 0; K('KeyJ', 1); quieto(I.ITENS[a].puxa + .1, () => { if (ex) { o.ia = 'ronda'; o.viu = 0; o.dorme = true; } }); K('KeyJ', 0); quieto(2, i => { if (ex && i < 2) o.ia = 'ronda'; if (o.vida < 1 && !v) v = 1 - o.vida; }); t += v; k += v > 0; } return +(t / Math.max(k, n / 2)).toFixed(3); }"
        e("() => { G.treino.arco = 0; window.med = " + q + "; }")      # quem já treinou arco anda melhor com qualquer um, e esconde a diferença
        r = e("[med('arcoChifre', 200), med('arcoChifre', 450)]"); ok(r[0] > r[1] * 1.15, f'arco de chifre: mais forte de perto {r}')
        r = e("[med('arcoEspinha', 620), med('arcoEspinha', 220)]"); ok(r[0] > r[1] * 1.1, f'arco de espinha: mais forte de longe {r}')
        r = e("[med('arcoCipo', 300, { ia: 'ronda' }), med('arcoCipo', 300)]"); ok(r[0] > r[1] * 1.4, f'arco de cipó: muito mais forte em quem não te viu {r}')
        r = e("() => { let n = 0; for (let i = 0; i < 20; i++) { monta('arcoRaio'); eu.trava = B[0]; let c = 0; K('KeyJ', 1); quieto(1.1); K('KeyJ', 0); quieto(1, () => { if (B[0].estado === 'atordoado') c = 1; }); n += c; } return n; }"); ok(r >= 3, f'arco de cobre: a corda cheia atordoa às vezes ({r} de 20)')
        r = e("() => { const v = a => { G.treino.arco = 0; monta(a); K('KeyJ', 1); K('KeyD', 1); quieto(1); const d = eu.x - 30000; K('KeyD', 0); K('KeyJ', 0); quieto(.5); return Math.round(d); }; return [v('arcoOsso'), v('arco')]; }"); ok(r[0] > r[1] * 1.6, f'arco de osso: anda atirando {r}')
        r = e("() => { const v = a => { monta(a); const o = B[0]; o.fol = 1; o.bloqueando = true; const f0 = o.equil; eu.trava = o; K('KeyJ', 1); for (let i = 0; i < 70; i++) { o.bloqueando = true; o.blTempo = 9; o.cd = 99; o.ang = -Math.PI / 2; o.vx = o.vy = 0; m.passo(1/60); N.limpa(); } K('KeyJ', 0); let min = 0, ant = o.fol = 1; o.corpo.eq.arma2 = I.novoItem('escudo'); for (let i = 0; i < 50; i++) { ant = o.fol; if (o.estado === 'livre') { o.bloqueando = true; o.blTempo = 9; } o.blTempo = 9; o.cd = 99; o.ang = -Math.PI / 2; o.x = eu.x + 300; m.passo(1/60); N.limpa(); min = Math.max(min, ant - o.fol); } o.corpo.eq.arma2 = null; return +min.toFixed(2); }; return [v('arcoMastro'), v('arco')]; }"); ok(r[0] >= .99 and r[1] < .9, f'arco de mastro: uma flecha quebra a guarda, a comum não {r}')
    def mira():
        r = e("() => { monta('arco', 3, 220); m.mudaZoom(-1); m.mudaZoom(-1); quieto(2); eu.trava = B[0]; const l = [B.indexOf(eu.trava)]; for (let i = 0; i < 3; i++) { document.querySelectorAll('canvas').forEach(c => c.dispatchEvent(new WheelEvent('wheel', { deltaY: 100, cancelable: true }))); quieto(1/60); l.push(B.indexOf(eu.trava)); } return l; }"); ok(len(set(r[:3])) == 3 and r[3] == r[0], f'a roda do mouse passa por todos {r}')
        z = e("m.TELA.zoom ?? m.TELA.esc"); e("() => { document.querySelectorAll('canvas').forEach(c => c.dispatchEvent(new WheelEvent('wheel', { deltaY: 100, cancelable: true }))); quieto(.1); }"); ok(e("m.TELA.zoom ?? m.TELA.esc") == z, 'com a mira travada, a roda não mexe no zoom')
        r = e("() => { monta('arco', 3, 220); m.mudaZoom(-1); m.mudaZoom(-1); quieto(2); eu.trava = B[1]; m.derruba(B[1], eu); return [B.indexOf(eu.trava), B[1].caido]; }"); ok(r[0] in (0, 2), f'caiu quem estava na mira: ela passa para outro que briga {r}')
        r = e("() => { monta('arco', 1, 260); eu.trava = B[0]; m.derruba(B[0], eu); return eu.trava; }"); ok(r is None, 'sem mais ninguém, solta')
        r = e("() => { monta('arco', 2, 260); B[1].ia = 'ronda'; eu.trava = B[0]; m.derruba(B[0], eu); return eu.trava; }"); ok(r is None, 'não trava em quem não estava brigando')
    def numeros():
        r = e("() => { m.OPC.numeros = true; monta('arco'); eu.trava = B[0]; let n = null; K('KeyJ', 1); quieto(1); K('KeyJ', 0); quieto(.8, () => { if (!n && G.nums.length) n = [G.nums[0].n, Math.round((1 - B[0].vida) * 100), G.nums[0].o === B[0]]; }); m.desenha(); return n; }"); ok(r and abs(r[0] - r[1]) <= 1 and r[2], f'o número é o que a vida perdeu {r}')
        r = e("() => { monta('arco'); m.machuca; G.nums.length = 0; m.OPC.numeros = false; eu.trava = B[0]; let v = 0; K('KeyJ', 1); quieto(1); K('KeyJ', 0); quieto(.8, () => { v = Math.max(v, G.nums.length); }); m.OPC.numeros = true; return [v, B[0].vida < 1]; }"); ok(r == [0, True], f'desligado nas Opções, não aparece {r}')
        r = e("() => { monta('espada', 1, 60); let v = 0; for (let i = 0; i < 4; i++) { K('KeyJ', 1); quieto(.1, () => { v = Math.max(v, G.nums.length); }); K('KeyJ', 0); quieto(.5, () => { v = Math.max(v, G.nums.length); }); } return v; }"); ok(r > 0, 'espada também mostra')
        r = e("() => { quieto(2); return G.nums.length; }"); ok(r == 0, 'e somem sozinhos')
    def controle():
        e("""() => { window.PADS = { axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })), index: 0, connected: true, mapping: 'standard', id: 'Xbox', timestamp: 1 }; navigator.getGamepads = () => [PADS]; window.lePad = N.lePad;
          window.pad = (s, b = [], ax = [0, 0, 0, 0]) => { PADS.axes = ax; PADS.buttons.forEach((x, i) => { x.pressed = b.includes(i); x.value = +x.pressed; }); for (let i = 0; i < s * 60; i++) { for (const q of B) { q.cd = 99; q.vx = q.vy = 0; q.bloqueando = false; if (q.estado !== 'livre') q.estado = 'livre'; } m.passo(1 / 60); N.limpa(); eu.vida = 1; } }; }""")
        r = e("() => { monta('arco', 3, 220); m.mudaZoom(-1); m.mudaZoom(-1); B[0].y = eu.y - 160; B[1].y = eu.y; B[2].y = eu.y + 160; pad(2); eu.trava = B[1]; pad(.1, [], [0, 0, 0, 1]); const a = B.indexOf(eu.trava); pad(.1); pad(.05, [], [0, 0, 0, -1]); pad(.05); pad(.05, [], [0, 0, 0, -1]); pad(.05); return [a, B.indexOf(eu.trava)]; }"); ok(r == [2, 0], f'analógico direito: para baixo e para cima troca o alvo {r}')
        r = e("() => { monta('arco'); I.guarda(eu.corpo.grade, 'flechaFerro', 5); G.itn.mun = null; eu.trava = B[0]; pad(.4, [0]); pad(.05, [0, 3]); const f = m.UTI.flecha(), st = eu.estado; pad(.6, [0]); pad(1); return [f, st, I.conta(eu.corpo.grade, 'flechaFerro'), B[0].vida < 1]; }"); ok(r == ['flechaFerro', 'puxa', 4, True], f'A puxa, Y troca a flecha, soltar atira {r}')
        r = e("() => { monta('besta'); eu.trava = B[0]; pad(.25, [0]); pad(.5); const v = B[0].vida < 1; pad(.3, [0]); const s = eu.estado; pad(2.2); return [v, s, !eu.corpo.eq.arma1.solta]; }"); ok(r == [True, 'arma', True], f'besta no controle {r}')
    def deles():
        r = e("() => { const f = {}; for (const b of m.bandidos) { const a = b.corpo.eq.arma1; if (a && I.ITENS[a.id].classe === 'arco') f[a.id] = (f[a.id] || 0) + 1; } return f; }"); print('   nas mãos deles:', r); ok({'arco', 'besta', 'arcoLongo', 'arcoCipo', 'arcoChifre'} <= set(r), 'cada região com o seu')
        for a in ('arco', 'besta', 'arcoLongo'):
            r = e("""a => { monta('faca', 1, 420); const o = B[0], guardou = o.corpo.eq.arma1; o.corpo.eq.arma1 = I.novoItem(a); G.brilhos.length = 0; let t0 = 0, aviso = 0, tiros = 0, armou = 0, dano = 0, ant = 0; o.cd = 0; o.casa = { x: eu.x, y: eu.y };
              for (let i = 0; i < 60 * 14; i++) { o.ia = 'luta'; o.viu = 1; eu.need && (eu.need.sede = 0); const n = G.flechas.filter(f => f.dono === o).length; if (n > ant) { tiros++; if (!t0) t0 = i / 60; } ant = n; if (o.estado === 'arma') armou = 1; if (!t0 && !aviso && G.brilhos.some(b => b.aviso)) aviso = i / 60; m.passo(1 / 60); N.limpa(); if (eu.vida < 1) { dano = Math.max(dano, 1 - eu.vida); eu.vida = 1; } eu.sangra = 0; eu.caido = false; }
              o.corpo.eq.arma1 = guardou; return { tiros, armou, dano: +dano.toFixed(2), antes: +(t0 - aviso).toFixed(2) }; }""", a); print('  ', a, r)
            ok(r['tiros'] >= 2 and r['dano'] < .36, f'{a}: atira de volta e nenhum tiro decide a briga')
            if a != 'arco': ok(r['antes'] >= .6, f'{a}: brilha antes do primeiro tiro')
            if a == 'besta': ok(r['armou'] == 1, 'besta: ele também precisa armar de novo')
        r = e("() => { const j = m.joca; const g = j.corpo.grade; I.guarda(g, 'flechaFerro', 5); const n = m.UTI.flechaDa(g); return n; }"); ok(r in ('flecha', 'flechaFerro'), f'quem anda com você usa as flechas que tiver ({r})')
    def save():
        r = e("() => TODAS.concat('facaArr', 'flechaFerro', 'flechaFogo').filter(i => { const a = I.desIt(JSON.parse(JSON.stringify(I.serIt(I.novoItem(i))))); return !a || a.id !== i; })"); ok(not r, f'tudo volta do save {r}')
        r = e("() => { G.itn.mun = 'flechaFerro'; G.noChao.length = 0; eu.corpo.eq.arma1 = I.novoItem('besta'); eu.corpo.eq.arma1.solta = true; const d = JSON.parse(JSON.stringify(m.dadosSave())); d.noChao.push({ id: 'brasaViva', q: 1, x: eu.x, y: eu.y, it: I.serIt(m.novaLendaria('brasaViva')) }); m.novoJogo(); m.aplicaSave(d); return [G.itn.mun, eu.corpo.eq.arma1.id, G.noChao.map(c => c.id)]; }"); ok(r == ['flechaFerro', 'besta', ['maca']], f'o save guarda a flecha escolhida, e conserta a lendária perdida no chão {r}')
        r = e("() => { G.noChao.length = 0; m.largaChao('brasaViva', 1, m.novaLendaria('brasaViva'), eu.x, eu.y); const a = G.noChao[0].id, d = m.interativos().some(c => c.usa === 'chao' && c.ref.id === 'maca'); G.noChao.length = 0; return [a, d]; }"); ok(r == ['maca', True], f'a lendária do Brasa no chão é uma arma de verdade {r}')
    def desenho():
        e("() => { m.pausaTeste = true; }")
        for i, a in enumerate(e('TODAS')):
            e("a => { monta(a, 1, 230); eu.trava = B[0]; m.vesteEu(); m.desenha(); }", a); g.wait_for_timeout(900)
            e("a => { K('KeyJ', 1); quieto(a === 'besta' ? .1 : a === 'cintoFacas' ? .28 : I.ITENS[a].puxa + .05); m.desenha(); }", a); g.wait_for_timeout(150); e("m.desenha()"); g.screenshot(path=f'fotos/longe_{a}.png', clip={'x': 340, 'y': 110, 'width': 600, 'height': 400})
            e("() => { K('KeyJ', 0); quieto(.8); }")
        e("() => { monta('espada', 1, 230); B[0].oculto = true; eu.corpo.eq.arma1 = I.novoItem('arcoEspinha'); eu.dir = 4; eu.ang = Math.PI; quieto(6); m.vesteEu(); m.desenha(); }"); g.wait_for_timeout(900); e("m.desenha()"); g.screenshot(path='fotos/longe_costas.png', clip={'x': 340, 'y': 110, 'width': 600, 'height': 400}); ok(True, 'fotos em fotos/longe_*.png')
    PARTES = dict(ficha=ficha, tiro=tiro, besta=besta, facas=facas, flechas=flechas, jeitos=jeitos, mira=mira, numeros=numeros, controle=controle, deles=deles, save=save, desenho=desenho)
    for k, f in PARTES.items():
        if PARTE in ('tudo', k): print('==', k); f()
    ok(not er, f'sem erros {er[:4]}'); print('FALHAS:', falhas); b.close()
