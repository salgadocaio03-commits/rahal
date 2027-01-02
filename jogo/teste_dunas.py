"""O Mar de Dunas (v64): o vento que cobre e descobre, o mapa que não guarda a areia, o povo que não para, o que vive embaixo, o posto,
o save e o tempo por quadro.   Uso: python3 teste_dunas.py [porta] [lugares|vento|povo|bicho|desenho|encosta|save|peso]. Fotos em fotos/dunas_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/'); pg.wait_for_function('window.__mvp', timeout=60000); pg.evaluate("() => { __mvp.TELA.zoom = 2; dispatchEvent(new Event('resize')); }"); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.S = await import('./salvar.js?' + V); window.M = await import('./mundo.js?' + V);
      window.N = await import('./entrada.js?' + V); window.D = m.DUN; window.L = T.LUGARES_NOVOS; window.F = { x: 166000, y: 97500 }; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, furtivo: 0, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .6 }; m.passo(1 / 60); m.cam.x = eu.x - innerWidth / 4; m.cam.y = eu.y - 40 - innerHeight / 4; };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = Math.min(m.eu.need.sede, .5); m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.anda = (...t) => { N.E.usaPad = false; N.E.teclas.clear(); for (const k of t) N.E.teclas.add(k); }; window.G = m.G; window.eu = m.eu; window.Z = () => G.dunas;
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null; m.eu.corpo.cunhas = 0; };
      window.da = (id, n = 1) => I.guarda(m.eu.corpo.grade, id, n); window.tem = id => I.conta(m.eu.corpo.grade, id); window.hora = h => { m.G.min = h * 60; }; }""")
    def foto(n): e('() => { roda(.3); __mvp.desenha(); }'); pg.wait_for_timeout(700); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/dunas_{n}.png')
    def passa_fala():
        l = []
        for _ in range(5):
            f = e('() => { const f = __mvp.G.fala; if (!f) return null; __mvp.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    op = lambda: e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = __mvp.G.menu && __mvp.G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; __mvp.fechaMenu(); o.f(); return true; }", t)
    def usa(q, r=400): return e("([q, r]) => { const c = __mvp.interativos().filter(c => (c.usa === q || c.id === q) && Math.hypot(c.x - __mvp.eu.x, c.y - __mvp.eu.y) < r).sort((a, b) => Math.hypot(a.x - __mvp.eu.x, a.y - __mvp.eu.y) - Math.hypot(b.x - __mvp.eu.x, b.y - __mvp.eu.y))[0]; if (!c) return false; __mvp.usa(c); return true; }", [q, r])
    tem = lambda i: e('i => tem(i)', i)

    def lugares():
        e('() => { hora(11); }')
        for n, x, y in [('perdida', 'L.perdida.x', 'L.perdida.y + 200'), ('posto', 'L.abandonado.x + 60', 'L.abandonado.y + 150'), ('osso', 'L.osso.x + 220', 'L.osso.y + 60'), ('laje', 'T.LAJES[3][0]', 'T.LAJES[3][1] + 20')]:
            e(f'() => pasta({x}, {y})'); e('roda(1)'); foto(n)
        for n in ('estaca', 'carroca', 'bau', 'ossada', 'ferro'):
            ok(e("n => { const c = D.COISAS.find(c => c.duna === n && !c.oculto && !c.fixa); if (!c) return false; pasta(c.x + 70, c.y + 50); roda(.3); return __mvp.interativos().includes(c); }", n), f'{n}: à vista e ao alcance'); foto('peca_' + n)
        # o posto: cavar, entrar, dormir abrigado, sair
        e("() => { pasta(L.abandonado.x + 7, L.abandonado.y + 80); }"); ok(e("(() => { const c = __mvp.interativos().find(c => c.casa === 'postoD' && c.usa === 'entrar'); return c && D.rotulo(c); })()") == 'Cavar a areia da porta', 'a porta está tapada de areia')
        usa('entrar', 200); e('roda(3)'); ok(e("__mvp.eu.sub && (M.casaEm(eu.x, eu.y) || {}).id") == 'postoD', 'cavou e entrou'); foto('dentro')
        e("() => { G.tormenta = { dia: G.dia, em: G.min - 60, dur: 120, avisou: 1, passou: 0 }; }"); ok(e('__mvp.abrigado ? __mvp.abrigado() : true'), 'lá dentro, abrigado'); e('() => { G.tormenta = null; }')
        for q in ('livroD', 'latasD'): e("q => { const s = M.CASAS.find(c => c.id === 'postoD').sala, c = __mvp.interativos().find(c => c.usa === q); pasta(c.x, c.y + 40, { sub: true }); }", q); ok(usa(q, 200), q); e('roda(2)'); passa_fala()
        ok(tem('tamaras') >= 2 and tem('oleo') == 1, 'as latas cheias'); e("() => { const c = __mvp.M.coisas.find(c => c.casa === 'postoD' && c.usa === 'sair'); pasta(c.x, c.y - 10, { sub: true }); }"); usa('sair', 200); e('roda(1)')
        ok(e("!eu.sub && Math.hypot(eu.x - L.abandonado.x, eu.y - L.abandonado.y) < 160"), 'e sai na porta'); ok(e("(() => { const x = eu.x, y = eu.y; let d = 0; anda('KeyS'); roda(1); anda(); return Math.hypot(eu.x - x, eu.y - y); })()") > 60, 'sem ficar preso')
        e("() => pasta(L.abandonado.x + 330, L.abandonado.y + 150)"); usa('pocoD', 200); l = passa_fala(); ok(l and 'Seco' in l[0], f'o poço: {l}')
        e("() => pasta(L.osso.x + 40, L.osso.y + 90)"); usa('ossoD', 250); l = passa_fala(); ok(bool(l), f'o osso: {l}'); ok(e('D.sombra()') == .3 and e('() => { pasta(F.x, F.y); return D.sombra(); }') == 1, 'o osso faz sombra')

    def vento():
        ok(e("D.COISAS.length") >= 65, f"{e('D.COISAS.length')} lugares que o vento mexe")
        r = e("""() => { pasta(F.x, F.y); let longe = 0, perto = 0, vista = []; for (let k = 0; k < 12; k++) { const a = D.COISAS.map(c => c.oculto); D.vento(); D.COISAS.forEach((c, i) => { if (a[i] !== c.oculto) { if (Math.hypot(c.x - eu.x, (c.y - eu.y) * 1.6) < 1490) perto++; else longe++; } }); vista.push(D.COISAS.filter(c => !c.oculto).length); } return [longe / 12, perto, Math.min(...vista), Math.max(...vista)]; }""")
        ok(r[0] > 15 and r[1] == 0, f'cada vento muda {r[0]:.0f} lugares, nenhum perto de você'); ok(r[2] > 15 and r[3] < 60, f'à vista: de {r[2]} a {r[3]}')
        v = e('Z().vento'); e("() => { pasta(F.x, F.y); G.tormenta = { dia: G.dia, em: G.min - 100, dur: 90, avisou: 1, passou: 0 }; __mvp.passo(1 / 30); }"); ok(e('Z().vento') == v + 1, 'a tempestade que passa mexe a areia')
        e("() => { Z().ult = G.dia - 5; D.dia(); }"); ok(e('Z().vento') == v + 2, 'e sem tempestade também, em cinco dias')
        ok(e("() => { for (let k = 0; k < 40; k++) { D.vento(); if (!D.COISAS.some(c => c.fixa && !c.oculto)) return false; } return true; }"), 'da caravana sempre sobra algo à vista')
        # revirar: cada tipo, o diário inteiro, a folha da mestra só depois de um vento
        for t in ('bau', 'ossada', 'ferro'):
            e("t => { zera(); const c = D.COISAS.find(c => c.duna === t && !c.oculto && !Z().tirou.includes(D.COISAS.indexOf(c))); pasta(c.x + 20, c.y + 60); }", t); usa('dunaV', 200); e('roda(4)'); n = e('eu.corpo.grade.l.map(x => x.it.id)'); ok(len(n) >= (1 if t == 'ferro' else 2) and (t != 'ferro' or n == ['ferroCeu']), f'{t}: {n}')
            e('roda(.1)'); usa('dunaV', 200); e('roda(4)'); ok(e('eu.corpo.grade.l.length') == len(n), f'{t}: só uma vez')
        folhas = []
        for k in range(30):
            if not e("() => { limpa(); const c = D.COISAS.find(c => c.duna === 'carroca' && !c.oculto && !Z().tirou.includes(D.COISAS.indexOf(c))); if (!c) return false; pasta(c.x + 20, c.y + 70); return true; }"): e('() => { pasta(F.x, F.y); D.vento(); }'); continue
            usa('dunaV', 200); e('roda(3)'); l = passa_fala(); l and folhas.append(l[0])
            if e('Z().mestra'): break
        ok(len(folhas) == 8 and len(set(folhas)) == 8 and 'Lucinda' in folhas[-1], f'oito folhas, a da mestra por último ({len(folhas)})')
        # mapa e pegadas
        r = e("() => { const cel = (x, y) => G.visto[Math.floor(y / 200) * M.GW + Math.floor(x / 200)]; G.visto.fill(0); pasta(F.x, F.y); roda(1.5); const a = cel(F.x, F.y); pasta(L.osso.x, L.osso.y + 200); roda(1.5); const b = cel(L.osso.x, L.osso.y); pasta(20000, 20000); roda(.3); return [a, b, cel(20000, 20000)]; }"); ok(r == [0, 1, 1], f'o mapa guarda o osso e o deserto, e não a areia das dunas {r}')
        r = e("() => { const l = []; for (const [x, y] of [[20000, 20000], [F.x, F.y]]) { pasta(x, y); G.pegadas.length = 0; G.pegadas.push({ x, y, t: 0 }); roda(5); l.push(G.pegadas[0].t); } return l; }"); ok(r[1] > r[0] * 3, f'a pegada some mais depressa ({r[0]:.0f} e {r[1]:.0f})')
        e("() => { const c = D.COISAS.find(c => c.duna === 'estaca' && !c.oculto && c.n < 20); pasta(c.x, c.y + 40); }"); usa('estacaD', 150); l = passa_fala(); ok(l and 'aponta' in l[0], f'a estaca: {l}')

    def povo():
        e("() => { hora(11); const p = T.PARADAS_POVO[Z().parada]; pasta(p[0] + 60, p[1] + 260); roda(1); }"); ok(e("D.povo.every(p => !p.oculto) && D.povo.length === 6 && D.bichos.every(f => !f.oculto)"), 'seis pessoas e dois bichos'); foto('povo')
        e('() => { hora(22.5); roda(1); }'); foto('povo_noite'); e("() => { const p = T.PARADAS_POVO[Z().parada]; pasta(p[0] + 1500, p[1]); hora(22.5); roda(1); }"); foto('povo_longe')
        for q in ('uba', 'tome', 'nur', 'zaira', 'sadi', 'mirra'): e("q => { hora(11); const c = D[q]; pasta(c.x + 10, c.y + 60); zera(); eu.corpo.cunhas = 20; limpa(); D.fala(c); }", q); l = passa_fala(); ok(bool(l), f'{q}: {l[0]} {op()}')
        ok(escolhe('Beber') and e('eu.corpo.cunhas') == 11, 'a água custa nove cunhas'); e('() => { roda(2); limpa(); D.fala(D.sadi); }'); passa_fala(); escolhe('descobriu'); l = passa_fala(); ok(len(l) >= 2, f'o Sadi conta: {l}')
        e("() => { limpa(); D.fala(D.zaira); }"); passa_fala(); ok(escolhe('Negociar') and e('__mvp.PN.aberto'), 'a Zaíra vende'); foto('loja'); print('     ', e("G.lojas.zaira.grade.l.map(x => x.it.id + ' ' + x.it.q)"))
        r = e("[I.fatorDe('zaira', 'moringa'), I.fatorDe('zaira', 'ferroCeu')]"); ok(r[0] > 4 and r[1] > 1.3, f'água cara, ferro do céu bem pago {r}'); e('limpa()')
        # mudam a cada dois dias, longe de você
        r = e("() => { const l = []; for (let d = 0; d < 9; d++) { G.dia = 1 + d; pasta(20000, 20000); roda(1.2); l.push(Z().parada); } return l; }"); ok(r == [0, 0, 1, 1, 2, 2, 3, 3, 0], f'uma parada nova a cada dois dias {r}')
        r = e("() => { const p = T.PARADAS_POVO[Z().parada]; pasta(p[0], p[1] + 250); const a = Z().parada; G.dia += 2; roda(1.5); const b = Z().parada; return [a === b, D.povo.every(c => Math.hypot(c.x - eu.x, c.y - eu.y) < 900)]; }"); ok(r == [True, True], 'na sua frente ninguém some')
        # quem rouba
        e("() => { zera(); const c = D.BARRACAS.find(c => c.usa === 'fardoD' && !c.oculto); pasta(c.x, c.y + 45); }"); ok(usa('fardoD', 150), 'dá para mexer nos fardos'); e('roda(3)'); ok(tem('moringa') == 2 and tem('ferroCeu') == 1, 'leva água e ferro do céu')
        e("() => { limpa(); D.fala(D.zaira); }"); l = passa_fala(); ok(l == ['...'], 'ninguém mais fala com você'); r = e("() => { pasta(20000, 20000); roda(1.5); G.dia += 4; roda(1.5); return [Z().foram, D.povo.every(p => p.oculto), D.BARRACAS.every(c => c.oculto && !c.fogo)]; }"); ok(r == [1, True, True], f'e não são mais vistos {r}')

    ANDA = "window.calma = () => { for (const f of [...__mvp.bandidos, ...__mvp.FERAS || []]) if (Math.hypot(f.x - F.x, f.y - F.y) < 6000 && !f.doPovo) f.oculto = true; }; window.corre = (s, ...t) => { let r = 0; for (let i = 0; i < s * 30; i++) { eu.fol = 1; eu.cansado = false; anda(...t); __mvp.passo(1 / 30); if (G.evento) { r = 1; break; } } anda(); return r; };"
    def bicho():
        e("() => { " + ANDA + " calma(); hora(9); pasta(F.x, F.y); D.B.at = 0; D.B.fase = 'longe'; }")
        ok(e("() => { corre(12, 'KeyD'); return D.B.at === 0 && D.B.fase === 'longe'; }"), 'andar não chama nada')
        t = e("() => { pasta(F.x - 1500, F.y); let s = 0; while (D.B.fase === 'longe' && s < 30) { corre(.5, 'KeyD', 'ShiftLeft'); s += .5; } return s; }"); ok(3 <= t <= 12, f'correr {t} s faz uma duna andar'); e('() => { D.B.x = eu.x + 330; D.B.y = eu.y - 120; }'); foto('duna_anda')
        ok(e("() => { let s = 0; while (D.B.fase !== 'longe' && s < 60) { corre(.5, 'KeyA'); s += .5; } return s; }") < 25, 'andar devagar o faz desistir')
        ok(e("() => { pasta(F.x, F.y); D.B.at = 1; Object.assign(D.B, { fase: 'vem', x: eu.x + 900, y: eu.y, t: 0, alvo: { x: eu.x, y: eu.y } }); return corre(6, 'KeyS') === 0; }"), 'ele vem para onde ouviu: quem sai de cima andando escapa')
        e("() => { pasta(F.x, F.y); Object.assign(D.B, { fase: 'passa', at: 1, x: eu.x + 60, y: eu.y + 130, t: .6, lado: 1, foi: 1 }); }"); foto('lombo')
        ok(e("() => { const [x, y] = T.LAJES[6]; pasta(x, y + 14); Object.assign(D.B, { fase: 'vem', at: 1, x: x + 700, y, t: 0, alvo: { x, y } }); return corre(9) === 0 && D.B.fase !== 'vem'; }"), 'em cima da pedra ele não acha ninguém'); foto('na_pedra')
        # pego
        e("() => { zera(); da('ferro', 3); da('sal', 2); da('faca'); da('cantil'); eu.corpo.cunhas = 40; pasta(F.x, F.y); Object.assign(D.B, { fase: 'longe', at: .3, calma: 0 }); }"); p0 = e("corre(50, 'KeyD', 'ShiftLeft')"); ok(p0 == 1, 'correr sem parar acaba mal')
        for _ in range(60):
            e('() => { roda(.5); }')
            if e('!G.evento && !eu.caido'): break
        pg.wait_for_timeout(300); r = e("[!T || !D.B.at, eu.caido, tem('ferro'), tem('sal'), tem('faca'), tem('cantil'), eu.corpo.cunhas, Z().engoliu.length, Math.hypot(eu.x - F.x, eu.y - F.y), eu.vida]")
        ok(not r[1] and r[2:5] == [0, 0, 0] and r[5] == 1 and r[6] == 30 and r[7] == 3 and r[8] > 5000 and r[9] > .2, f'acorda longe, sem umas coisas, com o cantil {r}'); foto('cuspido')
        e("() => { limpa(); pasta(20000, 20000); D.vento(); D.vento(); const c = D.COISAS.find(c => c.duna === 'bau' && !c.oculto && !Z().tirou.includes(D.COISAS.indexOf(c))); pasta(c.x + 20, c.y + 60); }"); usa('dunaV', 200); e('roda(3)'); ok(tem('ferro') == 3 and tem('faca') == 1 and e('Z().engoliu.length') == 0, 'e um dia o vento devolve')
        ok(e("() => { pasta(20000, 20000); corre(14, 'KeyD', 'ShiftLeft'); return D.B.fase === 'longe' && D.B.at === 0; }"), 'fora das dunas, nada')
        r = e("() => { const h = __mvp.fera ? 0 : 0, b = __mvp.bandidos.find(b => !b.chefe && b.vida); Object.assign(b, { oculto: false, caido: false, sub: false, x: F.x + 40, y: F.y }); pasta(F.x + 700, F.y); Object.assign(D.B, { fase: 'sobe', x: F.x + 40, y: F.y, t: .8, at: 1 }); roda(.3); return b.caido; }"); ok(r, 'ele não escolhe: leva o bandido também')

    def desenho():   # o lombo na frente e atrás da pessoa, com a versão pequena e com a nítida; a tenda e a Zaíra
        e("() => { " + ANDA + " }")
        e("""() => { window.LB = (dy, com = 1) => { hora(12); G.tormenta = null; G.poeira.length = 0; Object.assign(D.B, { fase: com ? 'passa' : 'ronda', at: 1, x: eu.x, y: eu.y + dy, t: .95, lado: 1, foi: 1, rastro: [] }); __mvp.cam.x = eu.x - 320; __mvp.cam.y = eu.y - 250; __mvp.desenha(); };
          window.COR = (dx, dy) => { const v = document.querySelector('canvas'), k = v.width / 640, d = v.getContext('2d').getImageData(Math.round((320 + dx) * k), Math.round((250 + dy) * k), 8, 8).data; let a = [0, 0, 0]; for (let i = 0; i < d.length; i++) if (i % 4 < 3) a[i % 4] += d[i] / 64; return a; };
          window.DIF = (a, b) => Math.max(...a.map((v, i) => Math.abs(v - b[i]))); pasta(F.x, F.y); roda(.2); for (const f of [...__mvp.bandidos, ...__mvp.FERAS]) if (!f.doPovo && Math.hypot(f.x - F.x, f.y - F.y) < 2500) f.oculto = true; }""")
        pg.wait_for_function('() => __mvp.vesteEu()', timeout=15000)      # a pessoa já vestida
        medir = "() => { LB(-60, 0); const p0 = COR(-4, -100), l0 = COR(90, -100); LB(-60); const p1 = COR(-4, -100), l1 = COR(90, -100); LB(70); const p2 = COR(-4, -100); return [DIF(p0, p1), DIF(l0, l1), DIF(p0, p2)].map(Math.round); }"
        e("() => { Object.assign(D.B, { fase: 'longe' }); }"); r = e("() => { const m = " + medir + "; const l = m(); return [...l, __mvp.NIT.prontas().includes('lombo_duna')]; }")
        ok(not r[3] and r[0] < 12 and r[1] > 40 and r[2] > 25, f'antes de a nítida chegar: a pequena, na frente e atrás certos {r}')
        for _ in range(12): e('LB(-60)'); pg.wait_for_timeout(200)
        r = e(medir); ok(e("__mvp.NIT.prontas().includes('lombo_duna')") and r[0] < 12 and r[1] > 40 and r[2] > 25, f'com a nítida: igual {r}'); e('LB(-60)'); pg.screenshot(path='fotos/dunas_lombo_perto.png'); e('LB(70)'); pg.screenshot(path='fotos/dunas_lombo_atras.png')
        # a base do lombo, no meio e nas pontas, não mostra corte: embaixo do monte só há areia
        r = e("() => { LB(-60, 0); const l0 = [-190, -100, 100, 190].map(x => COR(x, -14)); LB(-60); return [-190, -100, 100, 190].map((x, i) => { const c = COR(x, -14); return Math.round(c[0] - c[2]); }); }"); ok(min(r) > 50, f'o monte tapa o corte de ponta a ponta {r}')
        e("() => { Object.assign(D.B, { fase: 'longe', at: 0 }); }")
        # a tenda: anda até ela pelos quatro lados
        r = e("""() => { const p = T.PARADAS_POVO[Z().parada]; hora(12); pasta(p[0], p[1] + 260); roda(1.2); const ts = __mvp.M.terras.todas.filter(c => c.nome === 'tenda_povo' && !c.oculto && Math.hypot(c.x - p[0], c.y - p[1]) < 900), t = ts.sort((a, b) => a.x - b.x)[0], out = {};
          for (const [n, x, y, k, v] of [['frente', t.x, t.y + 110, 'KeyW', 'KeyS'], ['fundo', t.x, t.y - 210, 'KeyS', 'KeyW'], ['esquerda', t.x - 280, t.y - 40, 'KeyD', 'KeyA'], ['direita', t.x + 280, t.y - 40, 'KeyA', 'KeyD']]) { pasta(x, y); corre(2, k); const u = eu.x, w = eu.y; corre(.8, v); out[n] = [Math.round(u - t.x), Math.round(w - t.y), Math.round(Math.hypot(eu.x - u, eu.y - w))]; }
          return [ts.length, out]; }"""); q = r[1]
        ok(r[0] == 3 and 0 < q['frente'][1] < 50 and -140 < q['fundo'][1] < -90 and -210 < q['esquerda'][0] < -160 and 160 < q['direita'][0] < 210 and all(v[2] > 45 for v in q.values()), f'a tenda: encosta e solta {r}')
        for n, o in (('tenda', "(() => { const p = T.PARADAS_POVO[Z().parada]; return __mvp.M.terras.todas.filter(c => c.nome === 'tenda_povo' && !c.oculto && Math.hypot(c.x - p[0], c.y - p[1]) < 900).sort((a, b) => a.x - b.x)[0]; })()"), ('zaira', 'D.zaira')):
            for _ in range(8): e("o => { const c = (0, eval)(o); hora(12); if (eu.alvoF !== o) { pasta(c.x + 60, c.y + 70); eu.alvoF = o; } __mvp.cam.x = c.x - 320; __mvp.cam.y = c.y - 230; __mvp.desenha(); }", o); pg.wait_for_timeout(200)
            pg.screenshot(path=f'fotos/dunas_{n}.png')
        ok(e("D.zaira.arte === 'zaira' && __mvp.NIT.prontas().includes('tenda_povo')"), 'a Zaíra com a cara dela, a tenda nítida')

    def encosta():   # as sete peças: anda com as teclas pelos quatro lados; a laje firme; ninguém com cara emprestada
        e("() => { " + ANDA + " }"); ok(e("T.esperando.length") == 0, f"nenhuma peça emprestada {e('T.esperando')}")
        r = e("[D.zaira, D.sadi, D.mirra, D.uba, D.tome, D.nur].map(p => [p.id, p.arte])"); ok(len(r) == 6 and all(a == b for a, b in r), f'cada um com a cara dele {r}')
        r = e("() => { const l = [...__mvp.gente || []].filter(p => ['zaira', 'sadi', 'mirra', 'uba', 'tome', 'nur'].includes(p.arte)).map(p => p.id); return l; }"); ok(len(r) == len(set(r)), f'e ninguém mais usa a cara deles {r}')
        for n in ('estaca_azul', 'carroca_enterrada', 'bau_duna', 'ferro_duna', 'fardo_povo', 'poco_seco', 'laje_duna'):
            r = e("""n => { hora(11); const c = [...__mvp.M.terras.todas].find(c => c.nome === n && (!c.oculto || n === 'fardo_povo' && c.parada === Z().parada)); if (!c) return null; window.PC = c; pasta(c.x, c.y + 220); if (n === 'fardo_povo') roda(1.2);
              for (const f of [...__mvp.bandidos, ...__mvp.FERAS]) if (!f.doPovo && Math.hypot(f.x - c.x, f.y - c.y) < 2500) f.oculto = true;
              const cx = c.caixas || [[-c.raio, -c.raio * .55, c.raio * 2, c.raio * 1.1]], a = cx[0][0], b = cx[0][1], z = a + cx[0][2], w = b + cx[0][3], out = {}, chao = n === 'laje_duna';
              for (const [l, x, y, k, v] of [['baixo', c.x + (a + z) / 2, c.y + w + 90, 'KeyW', 'KeyS'], ['cima', c.x + (a + z) / 2, c.y + b - 90, 'KeyS', 'KeyW'], ['esquerda', c.x + a - 110, c.y + (b + w) / 2, 'KeyD', 'KeyA'], ['direita', c.x + z + 110, c.y + (b + w) / 2, 'KeyA', 'KeyD']]) {
                D.B.fase = 'longe'; D.B.at = 0; pasta(x, y); if (Math.hypot(eu.x - x, eu.y - y) > 20) { out[l] = 'ocupado'; continue; } corre(chao ? 5 : 1.8, k); const u = eu.x, q = eu.y, vao = l === 'baixo' ? q - c.y - w : l === 'cima' ? c.y + b - q : l === 'esquerda' ? c.x + a - u : u - c.x - z; corre(.7, v); out[l] = [Math.round(vao), Math.round(Math.hypot(eu.x - u, eu.y - q))]; }
              return out; }""", n)
            l = [v for v in (r or {}).values() if isinstance(v, list)]
            if n == 'laje_duna': ok(len(l) == 4 and all(v[0] < -60 and v[1] > 35 for v in l), f'{n}: dá para subir e andar em cima {r}')
            else: ok(len(l) >= 3 and all(0 <= v[0] <= 40 and v[1] > 40 for v in l), f'{n}: encosta e solta {r}')
            for lado, dx, dy in (('frente', 60, 50), ('tras', -30, -60)):
                for _ in range(7): e("([dx, dy]) => { const c = PC; hora(11); if (Math.hypot(eu.x - c.x - dx, eu.y - c.y - dy) > 40) pasta(c.x + dx, c.y + dy); __mvp.cam.x = c.x - 320; __mvp.cam.y = c.y - 230; __mvp.desenha(); }", [dx, dy]); pg.wait_for_timeout(110)
                pg.screenshot(path=f'fotos/dunas_e_{n}_{lado}.png')
            ok(e('n => __mvp.NIT.prontas().includes(n)', n), f'{n}: aparece nítida')
        r = e("""() => { const [x, y] = T.LAJES[3], l = []; for (const [a, b] of [[x - 150, y - 10], [x, y + 330]]) { D.B.fase = 'longe'; D.B.at = 0; pasta(a, b); __mvp.cam.x = a - 320; __mvp.cam.y = b - 180; G.pegadas.length = 0; corre(1.6, 'KeyD'); l.push(G.pegadas.filter(p => Math.abs(p.y - b) < 60).length, D.naPedra()); } return l; }""")
        ok(r[0] == 0 and r[1] and r[2] > 2 and not r[3], f'na laje o pé não marca e o bicho não pega; na areia, sim {r}')
        r = e("() => { const [x, y] = T.LAJES[3]; return [[0, -10], [-175, -10], [175, -10], [0, -70], [0, 48], [0, 75], [230, 0], [0, -100]].map(([a, b]) => D.naPedra({ x: x + a, y: y + b })); }"); ok(r == [True] * 5 + [False] * 3, f'o firme é onde se vê pedra {r}')
        for n in ('zaira', 'sadi', 'mirra', 'uba', 'tome', 'nur'):
            for _ in range(6): e("n => { const c = D[n]; hora(11); if (Math.hypot(eu.x - c.x, eu.y - c.y) > 400) { pasta(c.x + 70, c.y + 60); roda(.3); } __mvp.cam.x = c.x - 320; __mvp.cam.y = c.y - 230; __mvp.desenha(); }", n); pg.wait_for_timeout(130)
            pg.screenshot(path=f'fotos/dunas_p_{n}.png')

    def save():
        r = e("""() => { pasta(F.x, F.y); D.vento(); D.vento(); Z().tirou.push(3, 9); Z().pag = 4; Z().engoliu = [[1, I.serIt(I.novoItem('faca'))]]; const d = JSON.parse(JSON.stringify(__mvp.dadosSave())), on = D.COISAS.map(c => +!c.oculto).join(''); window.g0 = d; __mvp.novoJogo(); const n = [Z().vento, Z().pag]; __mvp.aplicaSave(d); return [n, Z().vento, Z().tirou, Z().pag, Z().engoliu.length, on === D.COISAS.map(c => +!c.oculto).join(''), JSON.stringify(d.dunas).length]; }""")
        ok(r[0] == [0, 0] and r[1:6] == [2, [3, 9], 4, 1, True], f'guarda e volta igual {r}'); ok(r[6] < 700, f'pesa {r[6]} letras no save'); ok(e('S.SAVE_V') == 36, 'versão 19')
        ok(e("() => { const d = S.converte({ ...g0, v: 18, dunas: undefined }); __mvp.aplicaSave(d); roda(.2); return d.v === 36 && Z().vento === 0 && Z().on.length === D.COISAS.length; }"), 'save antigo (18) converte e abre')
        ok(e("() => { __mvp.aplicaSave({ ...g0, dunas: { vento: 'x', on: 3, parada: 99, engoliu: null } }); roda(.2); return Z().parada === 0 && Array.isArray(Z().engoliu) && Z().on.length === D.COISAS.length; }"), 'e um save estragado não quebra o jogo')

    def peso():
        for n, x, y, ex in [('dunas com vento forte', 'F.x', 'F.y', "G.tormenta = { dia: G.dia, em: G.min - 60, dur: 200, avisou: 1, passou: 0 };"), ('com o bicho atrás', 'F.x', 'F.y', "Object.assign(D.B, { fase: 'segue', at: .9, x: eu.x + 400, y: eu.y });"), ('na parada do povo, de noite', 'T.PARADAS_POVO[Z().parada][0]', 'T.PARADAS_POVO[Z().parada][1] + 200', 'hora(22);')]:
            e(f'() => {{ hora(12); pasta({x}, {y}); __mvp.desenha(); }}'); pg.wait_for_timeout(900)
            ms = e("ex => { (0, eval)(ex); const l = []; for (let i = 0; i < 60; i++) { eu.vida = 1; const t = performance.now(); __mvp.passo(1 / 60); __mvp.desenha(); l.push(performance.now() - t); } l.sort((a, b) => a - b); return l[30]; }", ex); ok(ms < 14, f'{n}: {ms:.1f} ms por quadro')
            if 'vento' in n: foto('vento')

    partes = dict(lugares=lugares, vento=vento, povo=povo, bicho=bicho, desenho=desenho, encosta=encosta, save=save, peso=peso)
    for k, f in partes.items():
        if PARTE in ('tudo', k): e('() => { __mvp.novoJogo(); __mvp.G.modo = "jogo"; limpa(); }') ; print('--', k); f()
    ok(not erros, f'sem erros no console {erros[:3]}'); b.close()
sys.exit(1 if falhas else 0)
