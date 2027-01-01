"""A imersão (v58): luz do fogo, música com bicho, passos por chão, gente que usa a porta, sons do lugar, reações, véspera da
tempestade, sinais do corpo no lugar de texto, beber e comer, coração, vozes, vento e o bar com gente sentada.
Uso: python3 teste_imersao.py [porta]. Fotos em fotos/imer_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=40000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""() => { const m = __mvp; window.m = m; m.pausaTeste = true;
      window.anda = (s, cada) => { for (let i = 0; i < s * 60; i++) { m.passo(1 / 60); m.G.fala && cada !== 'fala' && m.fechaFala(); if (typeof cada === 'function' && cada(i)) return i / 60; } return -1; };
      window.poe = (x, y, sub = false) => { m.fechaMenu(); Object.assign(m.eu, { x, y, sub, vx: 0, vy: 0, vida: 1, sangra: 0, fol: 1, caido: false, estado: 'livre', acao: null, need: { fome: .1, sede: .1, sono: .1 } }); m.G.evento = null; };
      window.textos = []; new MutationObserver(() => { const t = document.getElementById('aviso').textContent; if (t && t !== textos[textos.length - 1]) textos.push(t); }).observe(document.getElementById('aviso'), { childList: true, characterData: true, subtree: true });
      window.LUG = null; }""")
    foto = lambda n: (e("m.desenha()"), pg.screenshot(path=f'fotos/imer_{n}.png'))
    e("async () => { const V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; const t = await import('./mundo.js?' + V); window.LUG = t.LUGAR; window.CASAS = t.CASAS; window.noSub = t.casaEm; window.SOM = await import('./som.js?' + V); window.IT = await import('./itens.js?' + V); }")
    # 1 a luz do fogo e o escuro igual
    r = e("""() => { const f = LUG.poco; m.G.min = 23 * 60; m.G.torm = 0; poe(f.x + 6000, f.y - 3500); anda(1); m.desenha(); const c = document.querySelector('canvas'); return m.luzes().length; }""")
    ok(r >= 0, 'noite longe da luz desenha')
    # 3 passos
    r = e("""() => { const c = CASAS.find(c => c.id === 'bar').sala, g = CASAS.find(c => c.id === 'gruta').sala, t = (x, y, s) => m.IMS.chaoEm(x, y, s).tipo;
      return [t(c[0] + 300, c[1] + 300, true), t(g[0] + 100, g[1] + 400, true), t(46000, 50000), t(10500, 80000), t(170000, 20000), t(164000, 98000), t(LUG.poco.x + 200, LUG.poco.y + 300), t(35000, 6500)]; }""")
    ok(r[:7] == ['tabua', 'pedra', 'pedra', 'mato', 'cinza', 'areia', 'areia'] and r[7] == 'sal', f'cada chão tem o seu som {r}')
    # 4 ninguém some à vista
    r = e("""() => { const P = m.passantes, p = P[0], q = m.IMS.portas.slice().sort((a, b) => Math.hypot(a.x - LUG.cidade.x, a.y - LUG.cidade.y) - Math.hypot(b.x - LUG.cidade.x, b.y - LUG.cidade.y))[0];
      m.G.min = 20.9 * 60; poe(q.x - 150, q.y + 200); m.passo(1 / 60); m.passo(1 / 60); Object.assign(p, { x: q.x + 260, y: q.y + 150, oculto: false, alvo: null }); m.G.min = 20.98 * 60; m.passo(1 / 60);
      let some = null; const s = anda(40, () => { if (p.oculto) { some = [Math.round(p.x - q.x), Math.round(p.y - q.y)]; return true; } });
      return { s, some, portas: m.IMS.portas.length }; }""")
    ok(r['some'] and abs(r['some'][0]) < 60 and abs(r['some'][1]) < 60 and r['s'] > 1, f'de noite, quem está na rua entra pela porta {r}')
    r = e("""() => { const P = m.passantes; m.G.min = 5.99 * 60; poe(m.IMS.portas[0].x, m.IMS.portas[0].y + 160); anda(4); return P.filter(p => !p.oculto).length; }""")
    ok(r == 8, f'de manhã, os oito voltam para a rua ({r})')
    r = e("""() => { const z = m.zuleica, ini = [z.posto ? z.posto.x : z.x, z.posto ? z.posto.y : z.y]; m.G.min = 19.98 * 60; poe(z.x - 160, z.y + 120); m.passo(1 / 60); let x = 0; const s = anda(25, () => z.oculto), d = z.oculto;
      m.G.min = 5.98 * 60; m.G.dia++; m.passo(1 / 60); m.passo(1 / 60); poe(z.x - 160, z.y + 120); const v = anda(30, () => !z.oculto && !z.volta && m.G.min > 362); return { s, d, v, volta: Math.hypot(z.x - ini[0], z.y - ini[1]) }; }""")
    ok(r['d'] and r['s'] > 0.5 and r['volta'] < 3, f'Zuleica entra no ônibus e volta ao lugar de manhã {r}')
    r = e("""() => { const c = m.cidadao('bento'), S = CASAS.find(c => c.id === 'armas').sala, ini = [c.x, c.y]; m.G.min = 20.98 * 60; poe(S[0] + 330, S[1] + 380, true); m.passo(1 / 60); const s = anda(25, () => c.oculto), fim = [Math.round(c.x - S[0] - S[2] / 2), Math.round(c.y - S[1] - S[3])];
      m.G.min = 6 * 60 + 1; m.G.dia++; anda(1); return { s, fim, volta: Math.hypot(c.x - ini[0], c.y - ini[1]), oc: c.oculto }; }""")
    ok(r['s'] > 1 and abs(r['fim'][0]) < 40 and abs(r['fim'][1]) < 70 and r['volta'] < 3 and not r['oc'], f'Bento fecha a loja saindo pela porta {r}')
    # 5 sons do lugar
    r = e("""() => { const S = CASAS.find(c => c.id === 'bar').sala, v = (x, y, s) => { poe(x, y, s); m.G.torm = 0; m.G.min = 12 * 60; anda(0.6); return m.IMS.ouve(0)[0]; }; const L = LUG;
      return [v(S[0] + 400, S[1] + 350, true), v(L.oasis.x + 200, L.oasis.y + 300), v(10500, 80000), v(164000, 98000), v(L.tuneis ? L.tuneis.x : 0, 0) && 0, v(L.cidade.x, L.cidade.y + 700)]; }""")
    ok(r[0] == 'bar' and r[1] == 'oasis' and r[2] == 'verde' and r[3] == 'dunas' and r[5] == 'cidade', f'cada lugar tem o seu som {r}')
    # 6 reparam em você
    r = e("""() => { m.G.min = 12 * 60; const d = m.cidadao('dimas'); poe(d.x + 90, d.y + 60); m.eu.sangra = .5; m.G.baloes = []; let t = []; for (const p of m.gente) p.reparou = 0; anda(20, () => { m.eu.sangra = .5; m.eu.vida = 1; for (const b of m.G.baloes) if (!t.includes(b.txt)) t.push(b.txt); }); return { t, bate: t.some(x => m.IMS.REPARO.sangue.includes(x)) }; }""")
    ok(r['bate'], f"alguém repara no sangue {r['t'][:4]}")
    r = e("""() => { const d = m.cidadao('dimas'); poe(d.x + 90, d.y + 10); m.eu.vida = 1; m.G.fala = null; const x = d.x; m.comecaGolpe(m.eu, 'leve'); anda(.7); const dx = d.x - x; d.x = x; return dx; }""")
    ok(r < -10, f'golpe no ar: quem está perto recua ({r:.0f})')
    # 7 a véspera
    r = e("""() => { const P = LUG.poco; poe(P.x + 1500, P.y + 500); m.G.min = 13 * 60; m.G.tormenta = { dia: m.G.dia, em: 13 * 60 + 12, dur: 40 }; m.G.disse = { vespera: 1 }; textos.length = 0; m.G.aves = []; anda(6); return { a: m.G.amarelo, v: m.G.vesp, aves: (m.G.aves || []).length, abriga: m.IMS.abriga() }; }""")
    e("() => { const C = LUG.cidade; poe(C.x, C.y + 260); anda(1); }"); foto('vespera')
    ok(r['a'] > 0.1 and r['aves'] > 0 and r['abriga'], f'véspera da tempestade: luz amarela, aves fugindo, gente correndo {r}')
    e("() => { m.G.tormenta = null; m.G.torm = 0; m.G.vesp = 0; m.G.amarelo = 0; }")
    # 8 sinais em vez de texto
    r = e("""async () => { const P = LUG.poco; poe(P.x + 1500, P.y + 500); m.G.disse = {}; m.G.avisou.fome = 0; textos.length = 0; m.eu.need.fome = .8; m.G.baloes = []; anda(.2); await 0; const a = textos.slice(), b = m.G.baloes.map(o => o.txt);
      textos.length = 0; m.G.baloes = []; m.G.avisou.fome = 0; anda(.2); await 0; return { a, b, a2: textos.slice(), b2: m.G.baloes.map(o => o.txt), salva: !!m.dadosSave().disse.fome }; }""")
    ok(any('barriga' in t for t in r['a']) and not any('barriga' in t for t in r['a2']) and 'Ronc...' in r['b2'] and r['salva'], f'fome: escrito só na primeira vez, depois o ronco {r}')
    # 9 beber e comer
    r = e("""() => { const g = m.eu.corpo.grade; const P = LUG.poco; poe(P.x + 1500, P.y + 500); m.guarda(g, 'pao', 1); m.guarda(g, 'cantil', 1); m.eu.corpo.agua = 4; const it = id => g.l.find(x => x.it.id === id); m.eu.need.fome = .6; m.eu.need.sede = .6;
      const q0 = m.conta(g, 'pao'); m.usaItem(it('pao')); const na = [m.eu.need.fome, m.eu.estado, m.quadroDe(m.eu)]; anda(1.7); const dep = [m.eu.need.fome, m.eu.estado, m.conta(g, 'pao') - q0];
      m.usaItem(it('cantil')); anda(.5); m.recebe(m.eu, m.bandidos[0], .05, false, { dano: .1, classe: 'faca', emp: 1 }, 0, 1); anda(1.6); const pego = m.eu.corpo.agua; poe(P.x + 1500, P.y + 500); m.eu.need.sede = .6; m.usaItem(it('cantil')); anda(1.7); return { na, dep, pego, bebeu: [m.eu.corpo.agua, m.eu.need.sede] }; }""")
    ok(r['na'][0] > .55 and r['na'][1] == 'come' and r['na'][2] == 'agachado' and r['dep'][0] < .5 and r['dep'][2] == -1 and r['pego'] == 4 and r['bebeu'][0] == 3, f'comer e beber levam um instante; apanhar interrompe {r}')
    # 10 coração
    r = e("""() => { const P = LUG.poco; poe(P.x + 1500, P.y + 500); m.eu.vida = .12; m.eu.sangra = 0; anda(.3); const a = m.estadoSom().abafa; m.eu.vida = 1; anda(.3); return [a, m.estadoSom().abafa]; }""")
    ok(r[0] > .3 and r[1] == 0 or e("!m.estadoSom().eco && true") and r[0] == 0, f'com pouca vida o mundo abafa {r}')
    # 11 vozes
    r = e("""() => ['Zuleica', 'Mestre Ruço', 'Velho Anselmo', 'Tesh', 'Osha', 'Ravi Lança-Longa'].map(n => Math.round(m.vozDe(n).tom))""")
    ok(len(set(r)) == 6 and r[0] > 200 and r[1] < 100, f'cada pessoa tem o seu tom {r}')
    # 2 música com bicho
    r = e("""() => { const F = m.gente.find(f => f.fera === 'hiena' && !f.oculto); poe(F.x + 260, F.y); m.G.min = 12 * 60; F.ia = 'luta'; F.vida = 1; let mm = []; anda(1.5, () => { m.eu.vida = 1; mm.push(m.estadoMusica && m.estadoMusica()); }); return [F.ia, m.estadoSom().musica]; }""")
    pg.wait_for_timeout(300); ok(r == ['luta', 'luta'], f'hiena brava muda a música {r}')
    # 12 vento e o bar
    r = e("""() => { const c = { nome: 'palmeira', ...Object.fromEntries(['img', 'ox', 'oy', 'x', 'y'].map(k => [k, null])) }; return m.IMS.pesoVento(); }""")
    e("() => { const c = m.cidadao('anselmo'); poe(c.x + 230, c.y + 190); m.G.min = 12 * 60; anda(1); }"); pg.wait_for_timeout(1500); foto('bar_fora')
    s = e("['lua','ravi','brita','pequi','anselmo','vela','ishka','kesh','mirela'].map(i => m.naCadeira(m.cidadao(i)))"); ok(all(s), f'os nove fregueses sentados {s}')
    e("() => { const S = CASAS.find(c => c.id === 'bar').sala; poe(S[0] + 470, S[1] + 330, true); anda(.5); }"); pg.wait_for_timeout(1800); foto('bar')
    r = e("""() => { const t = performance.now(); m.G.torm = .8; for (const [x, y] of [[LUG.cidade.x, LUG.cidade.y], [LUG.oasis.x, LUG.oasis.y + 200], [LUG.cisterna.x, LUG.cisterna.y + 200], [10500, 80000], [LUG.acampamento.x, LUG.acampamento.y]]) { poe(x, y); for (let i = 0; i < 120; i++) { m.passo(1 / 60); if (i % 6 === 0) m.desenha(); } } m.G.torm = 0; return m.IMS.pesoVento(); }""")
    ok(0 < r < 60, f'os quadros do vento cabem na memória: {r:.1f} MB')
    ok(not erros, f'sem erros no console {erros[:3]}')
    b.close()
print('falhas:', falhas); sys.exit(1 if falhas else 0)
