"""Os 30 itens (v66), sem os três que esperam a Torre: ficha, roupa nas três raças, golpes, o que voa, roupas que mudam regra, ferramentas,
carga, mercadoria, save e desenho.   Uso: python3 teste_itens.py [porta] [ficha|vestir|golpe|tiro|controle|roupa|ferramenta|carga|lugar|save|peso|desenho]. Fotos em fotos/itens_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; falhas = 0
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
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.S = await import('./salvar.js?' + V); window.M = await import('./mundo.js?' + V);
      window.N = await import('./entrada.js?' + V); window.D = m.DUN; window.L = T.LUGARES_NOVOS; window.F = { x: 166000, y: 97500 }; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, furtivo: 0, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .6 }; m.passo(1 / 60); m.cam.x = eu.x - innerWidth / 4; m.cam.y = eu.y - 40 - innerHeight / 4; };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = Math.min(m.eu.need.sede, .5); m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.anda = (...t) => { N.E.usaPad = false; N.E.teclas.clear(); for (const k of t) N.E.teclas.add(k); }; window.G = m.G; window.eu = m.eu; window.Z = () => G.itn; window.U = m.UTI; window.V2 = V;
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null; m.eu.corpo.cunhas = 0; };
      window.da = (id, n = 1) => I.guarda(m.eu.corpo.grade, id, n); window.tem = id => I.conta(m.eu.corpo.grade, id); window.hora = h => { m.G.min = h * 60; }; }""")
    def foto(n): e('() => { roda(.3); __mvp.desenha(); }'); pg.wait_for_timeout(700); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/itens_{n}.png')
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


    e("""() => { window.NOVOS = ['funda', 'corrente', 'soqueira', 'furador', 'facasGemeas', 'arpao', 'zarabatana', 'dardo', 'boleadeira', 'escudo', 'pa', 'mascara', 'panoAzul', 'poncho', 'casacoMuda', 'roupaCriado', 'botasFeltro', 'sandaliaDuna', 'armacao', 'odre', 'luneta', 'gazuas', 'cordaGancho', 'algemas', 'agulhaLinha', 'chaAcordar', 'muda', 'tintaAzul'];
      window.poe = (s, id) => { eu.corpo.eq[s] = id ? I.novoItem(id) : null; };
      // dois bandidos lado a lado, parados, à direita do jogador
      window.dois = (d = 60, dy = 0) => { const l = __mvp.bandidos.filter(b => !b.grupo && !b.chefe && !b.procurado && !b.cacado).slice(0, 2); __mvp.bandidos.forEach(b => { if (!l.includes(b)) b.oculto = true; }); eu.ang = Math.PI / 2; eu.dir = 2; G.flechas.length = 0; G.noChao.length = 0;
        l.forEach((b, i) => { __mvp.levanta(b); Object.assign(b, { x: eu.x + d + i * 12, y: eu.y + dy + i * 5, ang: -Math.PI / 2, dir: 6, casa: { x: eu.x + d, y: eu.y }, ia: 'luta', viu: 1, cd: 99, vida: 1, vidaMax: 1, bloqueando: false, dorme: false, roubadoDia: -1 }); for (const k of ['tronco', 'cabeca', 'pernas', 'pes']) b.corpo.eq[k] = null; }); window.B = l; return l; };
      window.quieto = (s, f) => { for (let i = 0; i < s * 60; i++) { for (const b of B) { b.cd = 99; b.reagiu = 1; b.blTempo = 0; } if (f) f(i); __mvp.passo(1 / 60); eu.vida = Math.max(eu.vida, .5); } }; }""")
    def nova(raca='humano', folha='andarilho'):
        e("([r, f]) => { __mvp.novoJogo(); G.modo = 'jogo'; limpa(); eu.raca = r; eu.folha = f; zera(); hora(11); pasta(F.x, F.y); eu.fol = 1; G.torm = 0; eu.ferida = { cabeca: 0, tronco: 0, pernas: 0 }; }", [raca, folha])

    def ficha():
        r = e("""() => NOVOS.filter(id => { const t = I.ITENS[id]; return !t || !I.ICONE[id] || !t.desc || !(t.kg > 0) || !(t.val > 0); })"""); ok(not r, f'os 28 têm ficha e ícone {r}')
        r = e("() => NOVOS.filter(id => { const i = I.ICONE[id]; return i.naturalWidth === 0; })"); ok(not r, f'todo ícone abriu {r}')
        r = e("() => NOVOS.filter(id => !Object.values(I.LOJAS).some(l => l.vende.includes(id)))"); print('   fora de loja (vêm de outro jeito):', r); ok(set(r) <= {'corrente', 'odre', 'muda', 'algemas'}, 'o resto está à venda')
        r = e("() => { const g = I.novaGrade(12, 12), ruim = []; for (const id of NOVOS) { const a = I.desIt(JSON.parse(JSON.stringify(I.serIt(I.novoItem(id))))); if (!a || a.id !== id) ruim.push(id); g.l.length = 0; if (I.guarda(g, id, 1)) ruim.push(id); } return ruim; }"); ok(not r, f'guardar e ler do save {r}')
        r = e("() => { zera(); poe('mochila', 'mochCouro'); eu.corpo.grade = I.novaGrade(10, 6); const g = I.serIt; eu.corpo.cunhas = 5000; __mvp.abasteceLojas(true); __mvp.abreLoja('marola'); const l = __mvp.G.lojas.marola.grade.l.map(e => e.it.id); limpa(); return l; }"); ok(all(x in r for x in ('escudo', 'arpao', 'luneta')), f'a Marola vende o dela {r}')

    def vestir():
        for raca, folha in (('humano', 'andarilho'), ('escamado', 'escamado'), ('casco', 'casco')):
            nova(raca, folha); e("() => { hora(12); }")
            for s, ids in (('cabeca', ['mascara', 'panoAzul']), ('tronco', ['poncho', 'casacoMuda', 'roupaCriado']), ('pes', ['botasFeltro', 'sandaliaDuna']), ('mochila', ['armacao', 'odre'])):
                for id in ids:
                    e("([s, id]) => { zera(); poe('mochila', null); eu.corpo.eq.tronco = I.novoItem('tunica'); poe(s, id); __mvp.vesteEu(); __mvp.desenha(); }", [s, id]); cheg = False
                    for _ in range(60):
                        pg.wait_for_timeout(60); e('() => { __mvp.vesteEu(); __mvp.desenha(); }'); cheg = e('__mvp.HEROI.estado().chegou')
                        if cheg: break
                    cam = {'casacoMuda': 'muda', 'roupaCriado': 'criado'}.get(id, id); ok(cheg and e('c => __mvp.HEROI.estado().camadas.some(k => k.endsWith("_" + c))', cam), f'{raca}: {id} no corpo')
            e("() => { zera(); poe('tronco', 'poncho'); poe('cabeca', 'mascara'); poe('pes', 'botasFeltro'); poe('mochila', 'armacao'); poe('arma1', 'espada'); poe('arma2', 'escudo'); eu.dir = 0; eu.ang = 0; }"); foto('veste_' + raca)

    def golpe():
        for id in ('corrente', 'soqueira', 'furador', 'facasGemeas', 'pa', 'arpao'):
            nova(); r = e("""id => { poe('arma1', id); dois(55); const v = B.map(b => b.vida); __mvp.comecaGolpe(eu, 'leve', 0); quieto(1.2); return [B.map((b, i) => +(v[i] - b.vida).toFixed(3)), eu.estado]; }""", id)
            ok(sum(1 for x in r[0] if x > .001) == 1, f'{id}: dois na frente, um só apanha {r}')
        nova(); r = e("""() => { poe('arma1', 'facasGemeas'); dois(50); B[1].oculto = true; let n = 0, v = B[0].vida; __mvp.comecaGolpe(eu, 'leve', 0); quieto(1.2, () => { if (B[0].vida < v - .02) { n++; v = B[0].vida; } }); return n; }"""); ok(r == 2, f'facas gêmeas: dois cortes no mesmo {r}')
        nova(); r = e("""() => { poe('arma1', 'corrente'); dois(60); B[1].oculto = true; B[0].fol = 1; const v = B[0].vida; let f; for (let i = 0; i < 80; i++) { if (i === 0) __mvp.comecaGolpe(eu, 'leve', 0); B[0].bloqueando = true; B[0].blT = 9; B[0].blTempo = 1; B[0].cd = 99; B[0].reagiu = 1; __mvp.passo(1 / 60); } return v - B[0].vida; }"""); ok(r > .05, f'corrente: passa pelo bloqueio {r:.2f}')
        nova(); r = e("""() => { poe('arma1', 'corrente'); dois(60); B[1].oculto = true; B[0].vidaMax = 5; const tinha = !!B[0].corpo.eq.arma1; __mvp.comecaGolpe(eu, 'forte', 0); quieto(2); return [tinha, B[0].corpo.eq.arma1, G.noChao.length]; }"""); ok(r[0] and r[1] is None and r[2] >= 1, f'e o golpe forte leva a arma dele {r}')
        nova(); r = e("""() => { poe('arma1', 'soqueira'); dois(50); B[1].oculto = true; B[0].vida = .03; __mvp.recebe(B[0], eu, .09, false, I.arma(eu.corpo), 1, 0); const a = [B[0].caido, B[0].morreuT, B[0].sangra]; return a; }"""); ok(r[0] and r[1] is None and not r[2], f'soqueira: cai desacordado, sem sangue {r}')
        nova(); r = e("""() => { const bate = id => { poe('arma1', id); dois(50); B[1].oculto = true; B[0].vidaMax = 5; for (const k of ['tronco', 'cabeca', 'pernas']) B[0].corpo.eq[k] = I.novoItem({ tronco: 'placas', cabeca: 'capacete', pernas: 'grevas' }[k]); let s = 0; for (let k = 0; k < 40; k++) { const v = B[0].vida; B[0].estado = 'livre'; B[0].equil = 9; __mvp.recebe(B[0], eu, .15, false, I.arma(eu.corpo), 1, 0); s += v - B[0].vida; B[0].vida = 1; } return s / 40; }; return ['furador', 'espada', 'soqueira'].map(bate); }"""); ok(r[0] > r[1] * 1.15 > r[2], f'na armadura: furador {r[0]:.3f} > espada {r[1]:.3f} > soqueira {r[2]:.3f}')
        # escudo
        nova(); r = e("""() => { const bl = arm2 => { poe('arma1', 'espada'); poe('arma2', arm2); dois(50); eu.fol = 1; eu.bloqueando = true; eu.blT = 9; eu.estado = 'livre'; __mvp.recebe(eu, B[0], .12, false, { classe: 'lamina', eq: .1, kg: 1 }, -1, 0); return 1 - eu.fol; }; const sem = bl(null), com = bl('escudo'); eu.fol = 1; eu.bloqueando = true; eu.blT = 9; const v = eu.vida; __mvp.recebe(eu, B[0], .12, false, { classe: 'arco', eq: .1 }, -1, 0, true); return [sem, com, eu.fol, eu.vida === v]; }"""); ok(abs(r[1] / r[0] - .45) < .03 and r[2] == 1 and r[3], f'escudo: bloqueio custa 45%, e flecha não passa {r}')
        ok(e("() => { poe('arma1', 'arco'); const a = I.escudoNoBraco(eu.corpo); poe('arma1', 'facasGemeas'); return !a && !I.escudoNoBraco(eu.corpo); }"), 'com arco ou facas gêmeas ele fica nas costas')
        nova(); r = e("""() => { poe('tronco', 'casacoMuda'); return [I.defesa(eu.corpo, 'tronco', 'lamina'), I.defesa(eu.corpo, 'tronco', 'clava')]; }"""); ok(r[0] >= .26 and r[1] < .1, f'casaco de muda: contra corte {r[0]}, contra pancada {r[1]}')

    def tiro():
        firme = lambda: e("() => { const g = __mvp.guardas[0]; pasta(g.x - 1500, g.y + 1500); }")
        # pelo caminho do jogo: segura o botão, solta
        def lanca(id, d, seg=1.0, ang=None):
            e("([id, d]) => { poe('arma1', id); if (!tem('dardo')) da('dardo', 6); dois(d); eu.fol = 1; eu.estado = 'livre'; eu.acao = null; eu.trava = B[0]; window.v0 = B.map(b => b.vida); }", [id, d])
            pg.evaluate("() => { N.E.usaPad = false; N.E.teclas.clear(); }"); return e("""s => { const m = __mvp; const nome = I.arma(eu.corpo).classe === 'lanca' ? 'forte' : 'leve'; if (nome === 'forte') m.UTI.testeArma(eu); else m.UTI.testeArma(eu); let puxou = 0; for (let i = 0; i < s * 60; i++) { if (eu.estado === 'puxa') { eu.acao.puxa = Math.min(1, eu.acao.puxa + 1 / 50); puxou = 1; eu.acao.preso = 1; } for (const b of B) { b.cd = 99; b.reagiu = 1; } } m.UTI.testeSolta(eu); return [puxou, G.flechas.length, eu.estado]; }""", seg)
        nova(); firme(); r = lanca('funda', 180); e('() => quieto(1)'); v = e('B.map((b, i) => +(v0[i] - b.vida).toFixed(3))'); ok(r[1] == 1 and sum(x > 0 for x in v) == 1, f'funda: uma pedra, um só leva {r} {v}'); ok(e("!!(I.arma(eu.corpo).id === 'funda')"), 'a funda continua na mão')
        nova(); e('() => pasta(F.x, F.y)'); r = e("() => { poe('arma1', 'funda'); const a = U.podeAtirar(I.arma(eu.corpo)); da('pedra', 1); return [a, U.podeAtirar(I.arma(eu.corpo))]; }"); ok(r == [False, True], f'nas Dunas só com pedra trazida {r}')
        nova(); firme(); r = e("""() => { poe('arma1', 'funda'); dois(420, 0); B.forEach(b => { b.ia = 'ronda'; b.dorme = false; b.alvo = null; b.x += 200; b.viu = 0; b.ang = Math.PI / 2; }); eu.furtivo = 99; G.flechas.push({ tiro: 'pedra', x: eu.x + 300, y: eu.y + 60, vx: 1, vy: 0, dono: eu, vida: .01, dur: 1, t0: 0, ang: 0 }); __mvp.passo(1 / 60); return B.map(b => b.alvo && Math.round(b.alvo.x - eu.x)); }"""); ok(all(x and 200 < x < 400 for x in r), f'a pedra que cai chama quem ouve {r}')
        nova(); firme(); r = lanca('zarabatana', 200); e('() => { B.forEach(b => { b.ia = "ronda"; b.dorme = false; }); eu.furtivo = 99; quieto(1, () => { eu.furtivo = 99; }); }'); a = e('B.map(b => !!b.apagado)'); e('() => quieto(6.5, () => { eu.furtivo = 99; })'); d = e('B.map(b => !!b.apagado)'); ok(r[1] == 1 and not any(a) and sum(d) == 1, f'dardo: 1 s nada, 7 s dorme um só {a} {d}'); ok(e("tem('dardo')") == 5, 'gastou um dardo')
        foto('dorme'); r = e("() => { const b = B.find(b => b.apagado); pasta(b.x - 30, b.y + 10); eu.furtivo = 99; const c = __mvp.interativos().find(c => c.usa === 'revistar' && c.ref === b); if (!c) return 'sem revistar'; const n = eu.corpo.cunhas; __mvp.usa(c); return [eu.corpo.cunhas > n, b.revistado, !!b.apagado]; }"); ok(r == [True, True, True], f'dá para revistar quem dorme {r}')
        r = e("() => { const b = B.find(b => b.apagado); __mvp.recebe(b, eu, .05, false, I.arma(eu.corpo), 1, 0); __mvp.passo(1 / 60); return [!!b.apagado, b.ia]; }"); ok(r == [False, 'luta'], f'apanhou, acordou {r}')
        nova('casco', 'casco'); firme(); ok(e("() => { poe('arma1', 'zarabatana'); da('dardo', 2); return U.podeAtirar(I.arma(eu.corpo)); }") is False, 'Casco não sopra')
        nova(); firme(); r = lanca('boleadeira', 170); e('() => quieto(.7)'); a = e("[B.map(b => b.amarrado > G.t), B.map((b, i) => +(v0[i] - b.vida).toFixed(3)), eu.corpo.eq.arma1, U.presas().length]"); ok(sum(a[0]) == 1 and max(a[1]) < .01 and a[2] is None, f'boleadeira: prende um só, sem ferir, e sai da mão {a}'); foto('presa')
        r = e("() => { const b = B.find(b => b.amarrado > G.t), x = b.x; b.vx = b.vy = 0; eu.x -= 200; quieto(2); return Math.abs(b.x - x); }"); ok(r < 25, f'preso não anda ({r:.0f} px)'); e('() => quieto(7)'); r = e("G.noChao.filter(c => c.id === 'boleadeira').length"); ok(r == 1, 'depois solta e cai no chão')
        r = e("() => { const c = G.noChao.find(c => c.id === 'boleadeira'); pasta(c.x, c.y + 8); __mvp.usa(__mvp.interativos().find(o => o.usa === 'chao' && o.ref === c)); return I.arma(eu.corpo).id || (eu.corpo.eq.arma1 || {}).id; }"); ok(r == 'boleadeira', f'e volta para a mão {r}')
        nova(); firme(); r = lanca('arpao', 220); e('() => quieto(.45)'); foto('arpao'); e('() => quieto(1.2)'); a = e("[B.map((b, i) => +(v0[i] - b.vida).toFixed(3)), B.map(b => Math.round(b.x - eu.x)), (eu.corpo.eq.arma1 || {}).id, eu.estado]"); ok(sum(x > .02 for x in a[0]) == 1 and min(a[1]) < 140 and a[2] == 'arpao' and a[3] == 'livre', f'arpão: fere um, puxa, volta para a mão {a}')
        nova(); firme(); r = e("""() => { poe('arma1', 'arpao'); dois(900); const c = __mvp.FERAS.find(f => f.fera === 'couraca'); Object.assign(c, { oculto: false, caido: false, morto: false, vida: 1, x: eu.x + 240, y: eu.y, casa: { x: eu.x + 240, y: eu.y }, ia: 'luta', raiva: G.t + 9, estado: 'livre', acao: null, cd: 9 }); eu.trava = c; eu.estado = 'puxa'; eu.acao = { t: 0, puxa: 1 }; const x0 = eu.x; U.testeSolta(eu); quieto(1.4); return [Math.round(eu.x - x0), Math.round(c.x - x0)]; }"""); ok(r[0] > 60, f'bicho grande: é você quem vai {r}')

    def controle():
        # os botões de verdade, um quadro por vez, no controle de Xbox (falso) e no teclado
        e('''() => { window.P = { axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })) }; navigator.getGamepads = () => [{ id: 'xbox falso', connected: true, mapping: 'standard', axes: P.axes, buttons: P.buttons }];
          window.bt = (i, on) => { P.buttons[i] = { pressed: on, value: on ? 1 : 0 }; }; }''')
        def solto(): e("() => { P.axes.fill(0); for (let i = 0; i < 17; i++) bt(i, false); __mvp.pausaTeste = false; }"); pg.wait_for_timeout(120)
        def aperta(i, ms=90): e("i => bt(i, true)", i); pg.wait_for_timeout(ms); e("i => bt(i, false)", i); pg.wait_for_timeout(120)
        longe = "() => { const g = __mvp.guardas[0]; pasta(g.x - 1500, g.y + 1500); __mvp.bandidos.forEach(b => { b.oculto = true; }); eu.fol = 1; }"
        for nome, prep, bot in (('funda', "", 0), ('zarabatana', "da('dardo', 4);", 0), ('boleadeira', "", 0), ('arpao', "", 2)):
            nova(); e(longe); e("id => { poe('arma1', id); }", nome); e('() => { ' + prep + ' }'); solto(); n0 = e("G.flechas.length"); vistos = 0
            e("i => bt(i, true)", bot); pg.wait_for_timeout(900); est = e("eu.estado"); foto_ = e("i => { bt(i, false); return 0; }", bot)
            for _ in range(12): pg.wait_for_timeout(30); vistos = max(vistos, e("G.flechas.length"))
            ok(est == 'puxa' and vistos > n0, f'controle: {nome} segura, solta e voa ({est}, {vistos})'); e('() => { __mvp.pausaTeste = true; }')
        nova(); e(longe); e("() => { da('luneta'); __mvp.usaItem(eu.corpo.grade.l[0]); }"); solto(); e("() => { P.axes[0] = 1; }"); pg.wait_for_timeout(900); r = e("[eu.estado, Math.round(U.foco().x - eu.x)]"); e("() => { P.axes[0] = 0; }"); aperta(3); r2 = e("eu.estado"); ok(r[0] == 'olha' and r[1] > 300 and r2 == 'livre', f'controle: a luneta anda com o direcional e Y guarda {r} {r2}')
        nova(); e(longe); e("() => { eu.corpo.grade = I.novaGrade(12, 9); poe('mochila', 'armacao'); da('couro', 1); }"); solto(); aperta(1, 80); r = e("[Z().arms.length, eu.corpo.eq.mochila]"); ok(r == [1, None], f'controle: B solta a armação {r}'); aperta(3); pg.wait_for_timeout(200); ok(e("(eu.corpo.eq.mochila || {}).id") == 'armacao', 'e Y põe nas costas')
        nova(); e(longe); e("() => { poe('arma1', 'pa'); }"); solto(); e("() => { eu.agachado = true; }"); pg.wait_for_timeout(100); aperta(3); a = e("eu.estado"); pg.wait_for_timeout(3000); r = e("[Z().covas.length, __mvp.PN.aberto]"); ok(a == 'faz' and r == [1, True], f'controle: agachado com a pá, Y cava e abre {a} {r}')
        e("() => { __mvp.pausaTeste = true; limpa(); }")

    def roupa():
        nova(); r = e("() => { poe('cabeca', 'mascara'); G.rep.ferrugem = -.9; const a = G.fama('ferrugem'); poe('cabeca', null); return [a, G.fama('ferrugem')]; }"); ok(r == [0, -.9], f'de máscara a fama não conta {r}')
        nova(); r = e("() => { const p = () => { const l = []; __mvp.EMB.preco && l.push(__mvp.EMB.preco()); return l[0]; }; eu.corpo.cunhas = 300; const a = p(); poe('tronco', 'poncho'); return [a, p()]; }"); ok(r[0] is None or r[1] < r[0] * .7, f'pedágio de poncho {r}')
        r = e("() => { poe('arma1', 'espada'); G.t += 20; const a = U.saque(); return [a, U.saque()]; }"); ok(r == [.35, 0], f'e a primeira arma demora {r}')
        A = "const A = T.LUGARES_NOVOS.arca;"
        nova(); r = e("() => { " + A + " poe('tronco', 'roupaCriado'); hora(12); pasta(A.x, A.y - 420); eu.sangra = 0; roda(3); const a = __mvp.ARC.alarme(); poe('arma1', 'espada'); roda(3); const b = __mvp.ARC.alarme(); return [a, (b || {}).est]; }"); ok(r[0] is None and r[1] == 'aviso', f'criado sem arma ninguém nota; com espada, notam {r}')
        nova(); r = e("() => { " + A + " poe('tronco', 'roupaCriado'); poe('arma1', 'soqueira'); hora(12); pasta(A.x, A.y - 420); roda(3); return [__mvp.ARC.alarme(), __mvp.ARC.malvisto()]; }"); ok(r == [None, False], f'e a soqueira não conta {r}')
        nova(); e("() => { poe('tronco', 'roupaCriado'); __mvp.falaCidadao(__mvp.ARC.perolino); }"); l = passa_fala(); ok('fundos' in ' '.join(l), f'o Perolino não atende {l}')
        nova(); r = e("() => { poe('pes', 'botasFeltro'); eu.correndo = false; const a = U.mudo(); eu.correndo = true; const b = U.mudo(); eu.correndo = false; return [a, b, __mvp.clima().chao]; }"); ok(r[:2] == [True, False], f'feltro: andando, mudo; correndo, não {r}'); e("() => hora(13)"); ok(e("__mvp.clima().chao"), 'e a areia do meio-dia queima')
        nova(); r = e("() => { hora(12); pasta(F.x, F.y); const se = p => { poe('cabeca', p); eu.need.sede = .1; for (let i = 0; i < 600; i++) __mvp.passo(1 / 30); return eu.need.sede - .1; }; const a = se(null), b = se('panoAzul'), c = se('turbante'); return [b / a, b / c]; }"); ok(r[1] < .95, f'pano azul: a sede anda a {r[0]:.2f} de quem está sem nada, {r[1]:.2f} de quem usa turbante')
        nova(); r = e("() => { pasta(F.x, F.y); poe('pes', 'sandaliaDuna'); const a = [U.patas(), U.passada()]; pasta(T.LUGARES_NOVOS.forte.x, T.LUGARES_NOVOS.forte.y + 600); return [...a, U.passada()]; }"); ok(r == [True, 1, .88], f'sandália: pata na duna, atrapalha fora {r}')
        nova(); r = e("() => { poe('tronco', 'casacoMuda'); G.fendas.conf = .3; U.dia(); const a = G.fendas.conf; G.fendas.conf = .7; U.dia(); return [a, G.fendas.conf]; }"); ok(r[0] < .3 and r[1] == .7, f'casaco de muda sem confiança: cai um pouco por dia {r}')
        r = e("() => { const v = c => { G.fendas.conf = c; __mvp.abasteceLojas(true); __mvp.abreLoja('fendas'); const x = G.lojas.fendas.grade.l.some(e => e.it.id === 'casacoMuda'); limpa(); return x; }; return [v(.2), v(.7)]; }"); ok(r == [False, True], f'o Tesh só mostra o casaco com confiança {r}')
        nova(); r = e("() => { pasta(T.LUGARES_NOVOS.forte.x, T.LUGARES_NOVOS.forte.y + 900); const a = __mvp.CIN.folego(); poe('cabeca', 'lenco'); const b = __mvp.CIN.folego(); poe('cabeca', 'mascara'); return [a, b, __mvp.CIN.folego()]; }"); ok(r[2] == 1 and r[1] < 1, f'fôlego nas Cinzas: nada, lenço, máscara {r}')
        r = e("""() => { const P = 'corrente'; poe('cabeca', null); pasta(F.x, F.y); poe('arma1', P); const b = __mvp.bandidos.find(b => b.grupo === 'patrulha' || b.grupo === 'correntes'); __mvp.levanta(b); Object.assign(b, { oculto: false, caido: false, ia: 'ronda', sub: undefined, x: eu.x + 200, y: eu.y }); for (let i = 0; i < 80; i++) U.passo(1 / 60); return b.ia; }"""); ok(r == 'luta', f'a corrente na mão e um guarda das Correntes: {r}')

    def ferramenta():
        nova(); r = e("() => { da('luneta'); G.visto.fill(0); __mvp.usaItem(eu.corpo.grade.l[0]); return eu.estado; }"); ok(r == 'olha', f'luneta: {r}')
        r = e("() => { const n0 = G.visto.reduce((a, b) => a + b, 0), x = eu.x; anda('KeyD'); roda(2.5); anda(); const f = U.foco(); const r = [Math.round(f.x - eu.x), Math.round(eu.x - x), G.visto.reduce((a, b) => a + b, 0) - n0, Math.round(__mvp.cam.x + 640 - eu.x)]; return r; }"); ok(r[0] > 1300 and r[1] == 0 and r[2] >= 0 and r[3] > 1000, f'a vista vai longe, o corpo fica {r}'); foto('luneta')
        nova(); e("() => { pasta(T.LUGARES_NOVOS.forte.x, T.LUGARES_NOVOS.forte.y + 900); da('luneta'); G.visto.fill(0); __mvp.usaItem(eu.corpo.grade.l[0]); anda('KeyD'); roda(2.5); anda(); }"); r = e("G.visto.reduce((a, b) => a + (b ? 1 : 0), 0)"); ok(r > 8, f'fora das Dunas o mapa aprende ({r} casas)'); ok(e("() => { __mvp.recebe(eu, __mvp.bandidos[0], .02, false, { classe: 'lamina', eq: 0 }, 1, 0); roda(.6); return eu.estado === 'livre' && !U.olhando(); }"), 'levou golpe: a luneta desce')
        nova(); r = e("() => { G.dest.grave = { tronco: G.dia * 1, cabeca: 1 }; eu.ferida.tronco = .8; eu.ferida.cabeca = .5; da('agulhaLinha', 2); __mvp.usaItem(eu.corpo.grade.l[0]); const a = eu.estado; quietoS(6.4); return [a, Object.keys(G.dest.grave), tem('agulhaLinha'), eu.vida < 1]; }".replace('quietoS(6.4)', 'roda(6.4)')); ok(r == ['faz', ['cabeca'], 1, True], f'agulha: fecha a pior, uma só {r}')
        nova(); r = e("() => { eu.need.sono = .7; da('chaAcordar', 2); __mvp.usaItem(eu.corpo.grade.l[0]); roda(2); const a = eu.need.sono; __mvp.usaItem(eu.corpo.grade.l[0]); roda(2); const b = tem('chaAcordar'); for (let i = 0; i < 11; i++) { __mvp.passaTempo(58); G.evento = null; roda(.1); } return [a, b, eu.need.sono]; }"); ok(r[0] <= .06 and r[1] == 1 and r[2] > .9, f'chá: some, não soma, volta maior {r}')
        nova(); r = e("""() => { __mvp.fechaFala(); pasta(T.LUGARES_NOVOS.forte.x, T.LUGARES_NOVOS.forte.y + 1500); poe('arma1', 'pa'); eu.agachado = true; const c = __mvp.interativos().find(c => c.usa === 'cavar'); if (!c) return 'não deixa cavar'; __mvp.usa(c); roda(2.8); eu.agachado = true; if (!Z().covas.length) return [eu.estado, 'sem cova']; I.guarda(Z().covas[0].g, 'couro', 2); __mvp.PN.aberto && (__mvp.PN.loja.aoFechar(), limpa()); return [Z().covas.length, U.rotulo(__mvp.interativos().find(c => c.usa === 'cavar'))]; }"""); ok(r == [1, 'Desenterrar'], f'pá: enterra e desenterra {r}'); foto('cova')
        nova(); r = e("() => { G.achados = []; const a = __mvp.poeAchado('monte', { x: eu.x + 40, y: eu.y }); const c = () => __mvp.interativos().find(c => c.a === a); __mvp.usa(c()); const s = eu.estado; da('pa'); __mvp.usa(c()); const f = eu.estado; roda(3.3); return [s, f, G.achados.length]; }"); ok(r == ['livre', 'cata', 0], f'terra mexida: só com a pá {r}')
        nova(); r = e("() => { const j = __mvp.M.jaula; pasta(j.x, j.y + 50); __mvp.bandidos.forEach(b => b.oculto = true); da('gazuas', 5); const c = __mvp.interativos().find(c => c.usa === 'jaula'); if (!c) return 'sem jaula'; const t = U.rotulo(c); let n = 0; while (__mvp.joca.preso && n++ < 30) { if (!tem('gazuas')) da('gazuas', 5); __mvp.usa(c); roda(2.8); } limpa(); return [t, !__mvp.joca.preso]; }"); ok(r[1] is True, f'gazua: abre a jaula do Sarko sem quebrar {r}')
        for i, nome in ((0, 'forte'), (1, 'arca')):
            nova(); r = e("i => { const f = U.FALHAS[i]; pasta(f.x, f.y + 100); da('cordaGancho'); __mvp.bandidos.forEach(b => b.oculto = true); const c = __mvp.interativos().find(c => c.usa === 'escalar'); if (!c) return 'sem ponto'; __mvp.usa(c); roda(3); const y = eu.y - f.y, x = eu.x - f.x; return [Math.round(x), Math.round(y)]; }", i); foto('muro_' + nome); ok(isinstance(r, list) and r[1] < -40 and abs(r[0]) < 80, f'corda: passa o muro {nome} {r}')
            r = e("i => { const f = U.FALHAS[i]; pasta(f.x, f.y - 90); const c = __mvp.interativos().find(c => c.usa === 'escalar'); __mvp.usa(c); roda(3); return Math.round(eu.y - f.y); }", i); ok(r > 60, f'e volta {r}')
        nova(); e("() => { hora(12); pasta(U.BEIRA.x, U.BEIRA.y + 60); da('cordaGancho'); }"); foto('beirada'); r = e("() => { const c = __mvp.interativos().find(c => c.usa === 'escalar'); if (!c) return 'sem ponto'; __mvp.usa(c); roda(3); const n = eu.corpo.cunhas; __mvp.usa(c); roda(3); return [n, eu.corpo.cunhas]; }"); ok(isinstance(r, list) and r[0] == r[1] > 0, f'a beirada paga uma vez só {r}')
        ok(e("() => { poe('mochila', 'armacao'); const c = __mvp.interativos().find(c => c.usa === 'escalar'); pasta(eu.x, eu.y); __mvp.usa(c); return eu.estado; }") == 'livre', 'com a armação, não sobe')
        nova(); r = e("() => { const b = __mvp.bandidos.find(b => b.procurado); G.q.procurado = 1; __mvp.levanta(b); Object.assign(b, { x: eu.x + 40, y: eu.y, vida: 0, caido: true, ia: 'caido', oculto: false, revistado: true }); da('algemas'); __mvp.CAT.prende(b, 'algemas'); roda(1.8); const a = __mvp.CAT.ator(__mvp.CAT.naMao()), x = a.x; anda('KeyD'); for (let i = 0; i < 160; i++) __mvp.passo(1 / 60); anda(); return [a.caido, a.atado, Math.round(a.x - x), tem('algemas')]; }"); ok(isinstance(r, list) and r[0] is False and r[1] and r[2] > 40 and r[3] == 0, f'algemas: levanta e vem atrás {r}'); foto('algemado')
        r = e("() => { const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); __mvp.novoJogo(); __mvp.aplicaSave(d); G.modo = 'jogo'; return !!__mvp.CAT.naMao(); }"); ok(r, 'e continua algemado depois de salvar e abrir')
        r = e("() => { const g = __mvp.guardas[0]; const n = eu.corpo.cunhas, p = G.presos; pasta(g.x + 60, g.y + 60); __mvp.bandidos.forEach(o => { o.oculto = true; }); roda(.4); const c = __mvp.interativos().find(c => c.usa === 'cativo'); __mvp.usa(c); return [eu.corpo.cunhas - n > 20, G.presos - p, tem('algemas'), !!__mvp.CAT.naMao()]; }"); passa_fala(); ok(r == [True, 1, 1, False], f'entrega aos guardas e fica com as algemas {r}')

    def carga():
        nova(); r = e("() => { eu.corpo.grade = I.novaGrade(12, 9); poe('mochila', 'armacao'); da('couro', 3); const c = U.naoCorre(); const a = U.largaArmacao(); return [c, a, eu.corpo.eq.mochila, eu.corpo.grade.gw, Z().arms.length, I.conta(Z().arms[0].g, 'couro')]; }"); ok(r == [True, True, None, 4, 1, 3], f'armação: não corre, larga com tudo {r}'); foto('armacao')
        r = e("() => { da('pao', 1); const c = __mvp.interativos().find(c => c.usa === 'armacaoC'); __mvp.usa(c); return [eu.corpo.eq.mochila.id, tem('couro'), tem('pao'), Z().arms.length, eu.corpo.grade.gw]; }"); ok(r == ['armacao', 3, 1, 0, 12], f'e pega de volta {r}')
        r = e("() => { N.E.usaPad = false; eu.fol = 1; eu.corpo.grade.l.length = 0; N.E.apertou.add('Space'); __mvp.passo(1 / 60); N.E.apertou.clear(); return [Z().arms.length, eu.estado]; }"); ok(r == [1, 'livre'], f'o botão de rolar larga a carga {r}')
        nova(); r = e("() => { poe('mochila', 'odre'); eu.corpo.grade = I.novaGrade(3, 2); const a = I.aguaMax(eu.corpo), p = I.pesoTotal(eu.corpo); eu.corpo.agua = a; return [a, I.pesoTotal(eu.corpo) - p]; }"); ok(r[0] == 12 and r[1] > 6, f'odre: doze goles, e pesa cheio {r}')
        nova(); r = e("() => { pasta(T.LUGARES_NOVOS.engolida.x - 200, T.LUGARES_NOVOS.engolida.y + 900); poe('arma1', 'pa'); eu.agachado = true; da('cantil'); eu.corpo.agua = 1; const a = __mvp.M.terras.todas.find(c => c.nome === 'arvore2' && !c.oculto && !__mvp.M.terras.barra(c.x + 90, c.y + 70)); pasta(a.x + 90, a.y + 70); __mvp.passo(1 / 30); eu.agachado = true; const c = __mvp.interativos().find(c => c.usa === 'cavar'); if (!c) return 'sem cavar'; const t = U.rotulo(c), v = G.verde.conf; __mvp.usa(c); roda(3.2); return [t, tem('muda'), +(G.verde.conf - v).toFixed(2)]; }"); ok(isinstance(r, list) and 'muda' in r[0] and r[1] == 1 and r[2] == -.06, f'muda: arrancar custa confiança {r}')
        r = e("() => { const m = () => eu.corpo.grade.l.find(e => e.it.id === 'muda').it; eu.corpo.agua = 1; U.dia(); const a = [eu.corpo.agua, m().sede || 0]; U.dia(); U.dia(); return [...a, m().sede, I.precoVendaIt(m()), I.nomeIt(m())]; }"); ok(r[0] == 0 and r[1] == 0 and r[2] == 2 and r[3] == 0, f'bebe um gole por dia; dois sem água, seca {r}')
        r = e("() => { G.base = G.base || {}; const b0 = G.base.b; pasta(F.x, F.y); hora(12); G.base.b = { x: eu.x + 200, y: eu.y, dia: G.dia, pecas: [{ t: 'marco', g: 0, x: eu.x + 200, y: eu.y, obra: 0 }] }; eu.corpo.grade.l.length = 0; da('muda'); da('cantil'); eu.corpo.agua = 2; __mvp.usaItem(eu.corpo.grade.l[0]); roda(2.8); const n = Z().plantas.length, s0 = __mvp.clima().sombraR; if (n) Z().plantas[0].dia -= 6; const s = __mvp.clima().sombraR; G.base.b = b0; return [n, s0, s]; }"); ok(r[0] == 1 and r[2] < r[1] * .5, f'plantada na base: em seis dias faz sombra {r}'); foto('planta')
        nova(); e("() => { da('tintaAzul'); eu.corpo.cunhas = 50; poe('tronco', 'tunica'); __mvp.DIN.remenda('Dona Íris', () => {}); }"); passa_fala(); ok(escolhe('Tingir'), 'a Dona Íris oferece tingir'); escolhe('nica'); passa_fala(); r = e("[eu.corpo.eq.tronco.cor, tem('tintaAzul'), eu.corpo.cunhas, I.nomeIt(eu.corpo.eq.tronco)]"); ok(r[0] == '#2f58a6' and r[1] == 0 and r[2] == 35, f'tingiu {r}'); foto('azul')
        r = e("() => { let n = 0; for (let i = 0; i < 60; i++) { eu.corpo.grade.l.length = 0; da('tintaAzul'); U.tranco(); n += !tem('tintaAzul'); } return n; }"); ok(6 < r < 32, f'pancada quebra o vidro às vezes ({r} em 60)')

    def lugar():
        nova(); r = e("() => { const s = {}; for (const [q, l] of Object.entries(I.LOJAS)) for (const id of l.vende) if (NOVOS.includes(id)) (s[id] = s[id] || []).push(q); return s; }"); print('   onde se vende:', r)
        nova(); e("() => { eu.corpo.grade = I.novaGrade(10, 6); eu.corpo.cunhas = 200; __mvp.DUN.fala(__mvp.DUN.mirra); }"); passa_fala(); ok(escolhe('odre') and e("tem('odre')") == 1, 'a Mirra vende o odre'); passa_fala()
        e("() => { limpa(); eu.corpo.cunhas = 50; const c = __mvp.cidadaos.find(c => c.id === 'abade'); __mvp.falaCidadao(c); }"); passa_fala(); ok(escolhe('chá') and e("tem('chaAcordar')") == 1, 'o Abade vende o chá'); passa_fala()
        # sair da jaula das Correntes pela barra deixa a corrente
        r = e("() => { limpa(); const n0 = G.noChao.length; const b = __mvp.bandidos.find(b => b.grupo === 'correntes'); __mvp.DES.prende('tuneis'); let n = 0; while (__mvp.DES.preso() && n++ < 40) { G.noChao; __mvp.DES.forca(); for (let i = 0; i < 220; i++) { __mvp.passo(1 / 60); eu.vida = 1; } } return [!!__mvp.DES.preso(), G.noChao.slice(n0).map(c => c.id)]; }"); ok(r[0] is False and 'corrente' in r[1], f'a barra cede e o elo cai {r}')

    def save():
        nova(); r = e("""() => { poe('mochila', 'armacao'); eu.corpo.grade = I.novaGrade(12, 9); da('couro', 2); U.largaArmacao(); const c = { x: eu.x + 50, y: eu.y, g: I.novaGrade(4, 4), dia: 1 }; I.guarda(c.g, 'pao', 3); Z().covas.push(c); Z().plantas.push({ x: eu.x, y: eu.y + 200, dia: 1 }); poe('tronco', 'tunica'); eu.corpo.eq.tronco.cor = '#2f58a6'; const m = I.novoItem('muda'); m.sede = 1; I.guardaIt(eu.corpo.grade, m); U.presas().push({ o: __mvp.bandidos[0], it: I.novoItem('boleadeira'), t: 5 }); Z().beira = 1;
          const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); window.g0 = d; __mvp.novoJogo(); const v = JSON.stringify([Z().covas.length, Z().arms.length]); __mvp.aplicaSave(JSON.parse(JSON.stringify(d))); return [v, I.conta(Z().covas[0].g, 'pao'), I.conta(Z().arms[0].g, 'couro'), Z().plantas.length, eu.corpo.eq.tronco.cor, eu.corpo.grade.l[0].it.sede, G.noChao.filter(c => c.id === 'boleadeira').length, Z().beira]; }"""); ok(r == ['[0,0]', 3, 2, 1, '#2f58a6', 1, 1, 1], f'guarda e volta igual {r}')
        ok(e('S.SAVE_V') == 36, 'versão 29'); ok(e("() => { const d = S.converte({ ...g0, v: 20, itn: undefined }); __mvp.aplicaSave(d); roda(.3); return d.v === 36 && Z().covas.length === 0; }"), 'save de antes dos itens converte e abre')
        ok(e("() => { __mvp.aplicaSave({ ...g0, itn: { covas: 'x', arms: null, plantas: 3, cha: 'y' } }); roda(.3); __mvp.desenha(); return true; }"), 'save estragado não quebra o jogo')

    def peso():
        nova(); e("() => { hora(11); poe('tronco', 'poncho'); poe('cabeca', 'mascara'); poe('mochila', 'mochLona'); poe('arma1', 'corrente'); poe('arma2', 'escudo'); eu.dir = 4; eu.ang = Math.PI; for (let i = 0; i < 6; i++) { Z().covas.push({ x: eu.x + i * 90 - 200, y: eu.y + 90, g: I.novaGrade(4, 4), dia: 1 }); Z().plantas.push({ x: eu.x + i * 160 - 400, y: eu.y - 150, dia: -9 }); } dois(80); __mvp.desenha(); }"); pg.wait_for_timeout(1500)
        ms = e("() => { const l = []; for (let i = 0; i < 90; i++) { const t = performance.now(); __mvp.passo(1 / 60); __mvp.desenha(); l.push(performance.now() - t); } l.sort((a, b) => a - b); return l[45]; }"); ok(ms < 14, f'tudo junto: {ms:.1f} ms por quadro'); foto('tudo')

    def desenho():
        for id, folha in (('espada', 'extrasPertoAgacha'), ('pa', 'extras2Agacha'), ('besta', 'extras3Agacha'), ('arcoOsso', 'extras4Agacha')):   # agachado, a arma nas costas se inclina com o corpo
            nova(); r = e("async ([id, f]) => { eu.corpo.eq.mochila = null; eu.corpo.eq.arma2 = null; poe('arma1', id); for (let i = 0; i < 20 && !__mvp.NITIDA[f]; i++) { eu.agachado = true; eu.dir = 4; __mvp.desenha(); await new Promise(r => setTimeout(r, 150)); } eu.agachado = false; const N = __mvp.NITIDA[f]; return !!N && N.q['4,' + N.col['costas_' + id]] !== undefined; }", [id, folha]); ok(r, f'{id} nas costas, agachado: desenho próprio')
        for id in ('funda', 'corrente', 'soqueira', 'furador', 'facasGemeas', 'arpao', 'zarabatana', 'boleadeira', 'pa', 'escudo'):
            nova(); r = e("async id => { poe('tronco', 'tunica'); poe(id === 'escudo' ? 'arma2' : 'arma1', id); __mvp.desenha(); await new Promise(r => setTimeout(r, 700)); const N = __mvp.NITIDA[id]; return N && Object.keys(N.q).length; }", id); ok(r and r > 12, f'{id}: folha aberta ({r} quadros)')
            fo = []
            for lin in range(2):
                for d in range(8):
                    e("""([id, lin, d]) => { const m = __mvp; pasta(F.x, F.y, { dir: d, ang: d * Math.PI / 4, bloqueando: false }); if (lin) { const a = I.arma(eu.corpo); if (id === 'escudo') eu.bloqueando = true; else if (a.classe === 'arco') { eu.estado = 'puxa'; eu.acao = { t: 0, puxa: 1 }; } else { eu.fol = 1; m.comecaGolpe(eu, 'leve', 0); eu.acao.t = eu.acao.dur * .5; } eu.dir = d; eu.ang = d * Math.PI / 4; } for (let i = 0; i < 1; i++) m.desenha(); }""", [id, lin, d])
                    pg.wait_for_timeout(60); e('() => __mvp.desenha()'); fo.append(pg.screenshot(clip=dict(x=490, y=70, width=300, height=420)))
            import io; from PIL import Image
            q = Image.new('RGB', (150 * 8, 420)); [q.paste(Image.open(io.BytesIO(b_)).convert('RGB').resize((150, 210)), (150 * (n % 8), 210 * (n // 8))) for n, b_ in enumerate(fo)]; q.save(f'fotos/itens_arma_{id}.png')

    partes = dict(ficha=ficha, vestir=vestir, golpe=golpe, tiro=tiro, controle=controle, roupa=roupa, ferramenta=ferramenta, carga=carga, lugar=lugar, save=save, peso=peso, desenho=desenho)
    for k, f in partes.items():
        if PARTE in ('tudo', k): print('--', k); f()
    ok(not erros, f'console limpo {erros[:3]}'); b.close(); print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
