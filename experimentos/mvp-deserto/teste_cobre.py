"""A mina de cobre e a cidade velha (26/12/2026): gaiola, corda, pedra que cai, cesto, pontes, vento, achados, Nó-Cego e save.
Uso: python3 teste_cobre.py [porta] [mina|corda|velha|vento|nocego|save|desenho]. Fotos em fotos/cobre_*.png."""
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
      window.L = T.LUGARES_NOVOS; m.pausaTeste = true; window.m = m; window.G = m.G; window.eu = m.eu; window.B = m.BIO; window.V = m.VPE; window.C = m.COB; window.VP = L.vilapedra;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, sub = false) => { limpa(); G.evento = null; G.tormenta = null; Object.assign(eu, { x, y, sub, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, fol: 1 }); eu.need = { fome: .1, sede: .1, sono: .1 }; m.passo(1 / 30); };
      window.roda = s => { for (let i = 0; i < s * 30; i++) m.passo(1 / 30); }; window.hora = h => { G.min = h * 60; };
      window.zera = () => { eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) eu.corpo.eq[k] = null; };
      window.da = (id, n = 1) => I.guarda(eu.corpo.grade, id, n); window.toma = id => { const x = eu.corpo.grade.l.find(q => q.it.id === id); m.usaItem(x); roda(2.5); };
      window.fala = nome => { if (nome === 'Dona Serra') { const d = m.VER.dona; pasta(d.x + 40, d.y + 40); m.VER.falaSerra(); return true; } const c = m.cidadaos.find(c => c.nome === nome) || m.bandidos.find(c => c.nome === nome); if (!c) return 'sem ' + nome; c.oculto = false; pasta(c.x + 40, c.y + 40, !!c.sub); m.usa(c); return true; }; }""")
    def foto(n): e('() => { roda(2.5); m.desenha(); }'); pg.wait_for_timeout(700); e('() => m.desenha()'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/cobre_{n}.png')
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
    def nova(): e("() => { limpa(); V.comeca(null); C.comeca(null); G.lendas = {}; G.q.quadro = {}; G.merc = null; V.de('cida').contratado = false; eu.ferida = { cabeca: 0, tronco: 0, braco: 0, pernas: 0 }; for (const id of ['tonico', 'cida']) G.conversa[id] = 1; zera(); }")
    def tonico(*t, conf=0):
        e("conf => { hora(10); G.vp.conf = conf; pasta(VP.x - 830, VP.y - 150); roda(.4); const c = V.de('tonico'); pasta(c.x + 30, c.y + 40); m.usa(c); }", conf); passa_fala(); o = op()
        for x in t:
            if not escolhe(x): return [False, o, op()]
            passa_fala()
        return [True, o, op()]
    CASA = "() => { const c = eu.sub && m.casaEm(eu.x, eu.y); return c && c.id; }"

    def mina():
        nova(); e("() => { da('picareta'); da('lampiao'); G.cobre.corda = .1; }"); r = tonico('Descer na mina', 'Cavar para mim'); ok(r[0] and e(CASA) == 'cobreM', f'o Tonico desce você {r}')
        r = e("() => { roda(.5); return [Math.round(eu.x - 47500), Math.round(eu.y - 133900), V.de('damiao').sub && !V.de('damiao').oculto, V.de('nuno').sub, V.de('nuno').x - V.de('damiao').x]; }"); ok(r[2] and r[3] and r[4] > 1000, f'os irmãos estão lá, cada um de um lado {r}')
        CAVA = "i => { const c = C.VEIO[i]; eu.x = c.x; eu.y = c.y + 60; eu.fol = 1; const n = () => I.conta(eu.corpo.grade, 'cobre'), a = n(); m.usa(c); for (let k = 0; k < 40 && n() === a; k++) { eu.fol = 1; roda(.25); } return n() - a; }"
        r = [e(CAVA, 0) for _ in range(3)] + [e(CAVA, 1) for _ in range(2)]; ok(sum(r) >= 5, f'cava cobre {r}')
        r = e("() => { roda(.2); return [C.abalo(), C.VEIO.map(c => c.carga), m.CAN.pedras.length]; }"); ok(r[0] >= 4 and r[2] >= 1, f'cavar sem parar solta pedra {r}'); foto('mina_cavando')
        r = e("() => { const a = C.abalo(); eu.estado = 'livre'; eu.acao = null; roda(30); return [a, C.abalo()]; }"); ok(r[1] < r[0], f'dar um tempo acalma {r}')
        e("() => { while (I.conta(eu.corpo.grade, 'cobre') < 10) if (da('cobre', 1)) break; }"); n = e("I.conta(eu.corpo.grade, 'cobre')"); e("() => { const c = m.M.coisas.find(c => c.usa === 'gaiolaC'); eu.x = c.x; eu.y = c.y + 50; eu.estado = 'livre'; m.usa(c); }"); r = e("[I.conta(eu.corpo.grade, 'cobre'), eu.sub, Math.round(eu.x - VP.x), Math.round(eu.y - VP.y)]"); ok(r[0] == n - max(1, round(n / 5)) and not r[1], f'na subida, um quinto fica com ele: {n} para {r}')
        nova(); e("() => { da('picareta'); G.cobre.corda = .1; eu.corpo.cunhas = 0; }"); r = tonico('Descer na mina', 'Encher cesto'); e("() => { da('cobre', 6); m.usa(m.M.coisas.find(c => c.usa === 'cestoC')); }"); r = e("[G.cobre.cesto, I.conta(eu.corpo.grade, 'cobre')]"); ok(r == [6, 0], f'o cesto recebe {r}'); e("() => { m.usa(m.M.coisas.find(c => c.usa === 'gaiolaC')); }"); r = e("[eu.corpo.cunhas, eu.sub]"); ok(r[0] == 33 and not r[1], f'e paga na saída {r}')
        r = e("() => { hora(22); pasta(VP.x - 900, VP.y - 150); roda(.4); const c = m.M.terras.todas.find(c => c.usa === 'roldana'); m.usa(c); return [eu.sub, !!G.fala]; }"); ok(r == [False, False], 'de noite a gaiola não desce')
        nova(); e("() => { da('picareta'); G.cobre.corda = .1; }"); tonico('Descer na mina', 'Cavar para mim'); r = e("() => { const c = C.VEIO[4]; for (let i = 0; i < 9; i++) { c.carga = 3; C.cavou(c); } return [G.cobre.v[4], G.cobre.caiu[4], c.carga]; }"); ok(r[0] == 0 and r[1] > 0 and r[2] == 0, f'bater demais derruba a parede {r}')
        r = e("() => { for (let i = 0; i < 6; i++) { G.dia++; C.dia(); } return G.cobre.v; }"); ok(min(r) >= 1, f'com os dias o veio volta {r}')

    def corda():
        nova(); e("() => { G.cobre.corda = 1; window.r0 = Math.random; }"); r = e("() => { let q = 0; for (let i = 0; i < 40; i++) { G.cobre.corda = .95; G.cobre.quebrou = 0; eu.vida = 1; hora(10); C.viaja(() => { q++; }); if (G.cobre.quebrou) { window.quebrou = 1; break; } } return [q, G.cobre.quebrou > 0, eu.vida, m.casaEm(eu.x, eu.y) && m.casaEm(eu.x, eu.y).id]; }"); ok(r[1] and r[2] < 1 and r[3] == 'cobreM', f'corda velha arrebenta e você fica lá embaixo {r}')
        e("() => { m.usa(m.M.coisas.find(c => c.usa === 'gaiolaC')); }"); ok(escolhe('Esperar'), 'dá para esperar outra corda'); r = e("() => { m.usa(m.M.coisas.find(c => c.usa === 'gaiolaC')); return eu.sub; }"); ok(not r, 'e subir')
        nova(); r = e("() => { let n = 0; for (let i = 0; i < 60; i++) { G.cobre.corda = .5; G.cobre.quebrou = 0; C.viaja(() => {}); n += !!G.cobre.quebrou; } return n; }"); ok(r == 0, f'corda boa nunca arrebenta {r}')
        r = e("() => { C.cordaNova(); let n = 0; for (let i = 0; i < 15; i++) { C.viaja(() => {}); n += !!G.cobre.quebrou; } return [n, G.cobre.corda]; }"); ok(r[0] == 0, f'corda nova aguenta {r}')
        nova(); e("() => { G.cobre.corda = .8; eu.corpo.cunhas = 50; }"); r = tonico('Pagar por corda nova'); ok(r[0] and e("[G.cobre.corda, eu.corpo.cunhas]") == [0, 32], f'pagar troca a corda {r[1]}')

    def velha():
        nova(); r = tonico(); ok(not any('de cima' in x for x in r[1]), f'sem confiança, ele não fala da gaiola de cima {r[1]}'); r = tonico('gaiola de cima', 'Subir', conf=.5); ok(r[0] and e(CASA) == 'velhaP', f'com confiança, ele sobe você {r}'); passa_fala()
        r = e("""() => { const f = []; for (const [k, [x, y]] of Object.entries(C.NO)) { const p = { x, y, raio: 14, vx: 0, vy: 0, sub: true }; m.empurra(p); if (Math.hypot(p.x - x, p.y - y) > 12) f.push([k, Math.round(p.x - x), Math.round(p.y - y)]); } return f; }"""); ok(not r, f'o caminho pelas pontes está livre {r}')
        r = e("""() => { const N0 = C.NO, vai = ['a', 'ab1', 'ab2', 'b', 'bc1', 'bc2', 'c', 'ce1', 'ce2', 'e', 'ed1', 'd', 'db1', 'db2', 'b']; eu.x = N0.a[0]; eu.y = N0.a[1]; const f = []; for (const k of vai) { let i = 0; for (; i < 400; i++) { const dx = N0[k][0] - eu.x, dy = N0[k][1] - eu.y, d = Math.hypot(dx, dy); if (d < 14) break; eu.vx = dx / d * 200; eu.vy = dy / d * 160; m.moveBicho(eu, 1 / 30); } if (i >= 400) f.push([k, Math.round(eu.x), Math.round(eu.y)]); } return f; }"""); ok(not r, f'dá para dar a volta inteira {r}')
        r = e("""() => { const l = []; for (const c of C.ACHA) { eu.x = c.x; eu.y = c.y + 46; eu.sub = true; eu.estado = 'livre'; eu.vx = eu.vy = 0; m.empurra(eu); const perto = Math.hypot(eu.x - c.x, eu.y - c.y) < 100; m.usa(c); roda(2.2); l.push([perto, c.usa]); } return [l, G.cobre.pego, eu.corpo.cunhas]; }"""); ok(all(q[0] and q[1] is None for q in r[0]), f'os cinco achados {r}')
        e("() => { m.usa(m.M.coisas.find(c => c.usa === 'argolasV')); }"); l = passa_fala(); ok(any('barco' in x for x in l), f'as argolas {l}'); ok(e("Object.keys(G.seg.ouvi).length") >= 0, 'nada quebra no segredo'); e("() => m.usa(m.M.coisas.find(c => c.usa === 'janelaV'))"); ok(len(passa_fala()) >= 1, 'a janela')
        e("() => { m.usa(m.M.coisas.find(c => c.usa === 'desceV')); }"); r = e("[eu.sub, Math.round(eu.x - VP.x), Math.round(eu.y - VP.y)]"); ok(not r[0] and abs(r[1] + 960) < 60, f'desce pela gaiola {r}')
        nova(); r = e("() => { hora(11); pasta(VP.x + 540, VP.y - 690); const a = m.interativos().some(c => c.usa === 'escalaV'); da('cordaGancho'); const l = m.interativos(), c = l.find(c => c.usa === 'escalaV'); if (!c) return [a, false]; m.usa(c); return [a, true, m.casaEm(eu.x, eu.y).id, G.cobre.por]; }"); ok(r[0] is False and r[1] and r[2] == 'velhaP', f'ou sobe com a corda e o gancho {r}')
        e("() => { m.usa(m.M.coisas.find(c => c.usa === 'desceV')); }"); r = e("() => { const a = [eu.x, eu.y]; roda(.3); return [eu.sub, Math.round(eu.x - VP.x), Math.round(eu.y - VP.y), Math.round(Math.hypot(eu.x - a[0], eu.y - a[1]))]; }"); ok(not r[0] and r[3] < 8, f'e desce por ela {r}')

    def vento():
        nova(); SOBE = "() => { hora(12); C.subiu(); C.nc.oculto = true; limpa(); }"
        e(SOBE); r = e("() => { const f = ag => { eu.x = C.NO.ab1[0] + 180; eu.y = C.NO.ab1[1]; eu.agachado = ag; eu.fol = 1; eu.vx = eu.vy = 0; C.sopra(1); const x = eu.x; roda(2); return [Math.round(eu.x - x), +eu.fol.toFixed(2), eu.sub]; }; return [f(false), f(true)]; }"); ok(r[0][0] > 40 and r[1][0] < r[0][0] / 3 and r[1][1] > r[0][1], f'em pé o vento leva, agachado segura {r}')
        r = e("() => { eu.agachado = false; eu.x = C.NO.ab1[0] + 100; eu.y = C.NO.ab1[1]; eu.fol = .15; eu.vida = 1; C.sopra(1); roda(2); return [eu.sub, eu.vida, Math.round(eu.x - VP.x)]; }"); ok(not r[0] and r[1] < 1, f'sem fôlego na ponte, você cai {r}')
        e(SOBE); r = e("() => { eu.x = C.NO.b[0]; eu.y = C.NO.b[1]; eu.vida = 1; C.passaSombra(); roda(1); return !!C.sombra(); }"); ok(r, 'a sombra da Mãe passa'); foto('sombra')
        r = e("async () => { const t = performance.now(); for (let i = 0; i < 120; i++) m.passo(1 / 60); return (performance.now() - t) / 120; }"); ok(r < 5, f'a conta por quadro: {r:.2f} ms')

    def nocego():
        nova(); r = e("""() => { hora(12); C.subiu(); limpa(); const b = C.nc; Object.assign(b, { oculto: false, caido: false, vida: 1, fugas: 0, ia: 'luta', viu: 2, irritado: true, x: C.NO.d[0], y: C.NO.d[1] }); eu.x = b.x - 90; eu.y = b.y + 10; eu.vida = 1; roda(.5); b.vida = .6; const f = []; let fugiu = 0, x0 = b.x, y0 = b.y; for (let i = 0; i < 30 * 14; i++) { eu.vida = 1; eu.caido = false; m.passo(1 / 30); if (C.foge()) fugiu++; } return [fugiu, Math.round(Math.hypot(b.x - x0, b.y - y0)), !!m.casaEm(b.x, b.y), b.fugas]; }"""); ok(r[0] > 30 and r[1] > 400 and r[2] and r[3] == 1, f'ferido, ele foge pelas pontes {r}')
        r = e("""() => { const b = C.nc; b.vida = .01; m.derruba(b, eu); roda(1); eu.x = b.x + 30; eu.y = b.y + 20; const c = m.interativos().find(c => c.usa === 'revistar' && c.ref === b); m.usa(c); roda(3); return [G.lendas.bico, m.G.menu ? 1 : 0, eu.corpo.grade.l.map(q => q.it.lend || q.it.id), G.noChao.filter(c => c.it && c.it.lend).map(c => c.it.lend)]; }"""); ok(r[0] == 1 and ('bico' in r[2] or 'bico' in r[3]), f'e deixa o Bico {r}')
        r = e("[G.q.quadro.noCego, I.conta(eu.corpo.grade, 'prova')]"); ok(r == [2, 1], f'e a prova para os cartazes {r}')
        r = e("() => { const it = I.novaLendaria('bico'), a = I.armaDe(it), b = I.armaDe(I.novoItem('picareta')); return [I.nomeIt(it), a.fura, a.dano > b.dano * 1.3, I.descIt(it).length > 40, I.tem({ ...eu.corpo, grade: { l: [{ it }] }, eq: {} }, 'picareta')]; }"); ok(r[1] == .12 and r[2] and r[3], f'{r}')
        r = e("() => { const b = C.nc; G.dia += 3; m.levanta(b); return [b.oculto, b.caido]; }"); ok(r[0], f'com o Bico na sua mão, ele não volta {r}')

    def save():
        nova(); r = e("() => { G.cobre.corda = .6; G.cobre.pego[2] = 4; G.cobre.v[1] = 2; const d = JSON.parse(JSON.stringify(m.dadosSave())); C.comeca(null); C.comeca(d.cobre); return [G.cobre.corda, G.cobre.pego, C.VEIO[1].carga, C.ACHA[2].usa]; }"); ok(r == [.6, [0, 0, 4, 0, 0], 2, None], f'o save guarda {r}')
        r = e("() => { C.comeca({ v: 'x', pego: [1], corda: null }); return [G.cobre.v.length, G.cobre.pego.length, G.cobre.corda]; }"); ok(r == [5, 5, .3], f'save estragado não quebra {r}')

    def desenho():
        nova(); e("() => { da('lampiao'); eu.corpo.lampiaoAceso = true; hora(11); C.nc.oculto = false; C.subiu(); limpa(); }")
        for n, x, y, h in (('velha_a', 420, 1100, 11), ('velha_b', 1560, 1050, 11), ('velha_c', 1650, 260, 11), ('velha_d', 2720, 1080, 11), ('velha_noite', 2560, 1080, 22)):
            e("([x, y, h]) => { hora(h); eu.sub = true; eu.x = 52300 + x; eu.y = 133400 + y; eu.vida = 1; eu.caido = false; roda(.3); }", [x, y, h]); pg.wait_for_timeout(1500); foto(n)
        e("() => { hora(11); m.pausaTeste = true; }")
        for n, x, y in (('mina_topo', 300, 190), ('mina_fundo', 700, 980), ('mina_nuno', 1550, 990)):
            e("([x, y]) => { eu.sub = true; eu.x = 47500 + x; eu.y = 133900 + y; roda(.3); }", [x, y]); pg.wait_for_timeout(1500); foto(n)
    for n, f in dict(mina=mina, corda=corda, velha=velha, vento=vento, nocego=nocego, save=save, desenho=desenho).items():
        if PARTE in ('tudo', n): f()
    ok(not erros, f'sem erros {erros[:3]}'); print('FALHAS:', falhas)
