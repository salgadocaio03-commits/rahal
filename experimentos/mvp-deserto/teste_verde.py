"""O Verde (v62): os lugares e as casas, o mato que esconde, a chuva, a febre, os da Folha, a serraria, a pesca, a cidade por
dentro, o save e o tempo por quadro.   Uso: python3 teste_verde.py [porta] [lugares|mato|folha|serra|cidade|save]. Fotos em fotos/verde_*.png."""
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
      window.C = m.VER; window.A = T.LUGARES_NOVOS.trepadeira; window.E = T.LUGARES_NOVOS.engolida; window.R = T.SERRARIA; window.P = T.TROCA; window.L = T.LAGO; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, furtivo: 0, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .6 }; m.passo(1 / 60); };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = Math.min(m.eu.need.sede, .5); m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null; m.eu.corpo.cunhas = 0; };
      window.da = (id, n = 1) => I.guarda(m.eu.corpo.grade, id, n); window.tem = id => I.conta(m.eu.corpo.grade, id); window.hora = h => { m.G.min = h * 60; };
      window.seca = () => { m.G.verde.chuva = null; }; window.molha = () => { m.G.verde.chuva = { dia: m.G.dia, em: m.G.min - 60, dur: 400 }; };
      window.sala = (id, fx = .5, fy = .6) => { const s = M.CASAS.find(c => c.id === id).sala; pasta(s[0] + s[2] * fx, s[1] + s[3] * fy, { sub: true }); }; }""")
    def foto(n): e('() => { roda(.3); __mvp.desenha(); }'); pg.wait_for_timeout(500); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/verde_{n}.png')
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
    conf = lambda: e('__mvp.G.verde.conf')

    def lugares():
        e('() => { hora(11); seca(); }')
        print('     com peça emprestada:', ', '.join(e('T.esperando')) or 'nenhuma')
        for n, x, y in [('trepadeira', 'A.x', 'A.y + 150'), ('troca', 'P.x', 'P.y + 90'), ('serraria', 'R.x + 60', 'R.y + 270'), ('lago', 'L.x + 330', 'L.y + L.ry + 150'), ('cidade', 'E.x - 20', 'E.y - 170')]:
            e(f'() => pasta({x}, {y})'); e('roda(1)'); foto(n)
        portas = e("M.CASAS.filter(c => ['farmacia', 'hotel', 'bomba', 'copa'].includes(c.id)).map(c => [c.id, c.porta.x, c.porta.y])")
        for c, x, y in portas:
            if c == 'copa': e('() => { __mvp.G.verde.conf = .5; C.mostra(); }')
            e('([x, y]) => pasta(x, y + 60)', [x, y]); e('roda(.3)'); livre = e('([x, y]) => Math.hypot(__mvp.eu.x - x, __mvp.eu.y - y) < 130', [x, y])
            ent = e("c => { const i = __mvp.interativos().find(i => i.casa === c && Math.hypot(i.x - __mvp.eu.x, i.y - __mvp.eu.y) < i.alcance); if (!i) return false; __mvp.usa(i); return true; }", c); e('roda(2)')
            d = e("() => { const s = M.casaEm(__mvp.eu.x, __mvp.eu.y); return __mvp.eu.sub && s && s.id; }"); foto(c); 
            s = usa('sair', 900); e('roda(2)'); ok(livre and ent and d == c and s and not e('__mvp.eu.sub'), f'{c}: entra ({d}) e sai')
            e('roda(.5)'); a = e('[__mvp.eu.x, __mvp.eu.y]'); e('() => { }')
            anda = e("""() => { const m = __mvp, x0 = m.eu.x, y0 = m.eu.y; let d = 0; for (const [dx, dy] of [[0, 1], [1, 0], [-1, 0]]) { m.eu.x = x0; m.eu.y = y0; for (let i = 0; i < 20; i++) { m.eu.vx = dx * 200; m.eu.vy = dy * 200; m.moveBicho(m.eu, 1 / 30); } d = Math.max(d, Math.hypot(m.eu.x - x0, m.eu.y - y0)); } return d; }"""); ok(anda > 80, f'{c}: ninguém sai preso na porta ({anda:.0f} px)')
        ok(e("C.povo.every(c => c.arte) && C.povo.length === 6 && C.nos.length === 5"), 'seis moradores e cinco da serra, todos com desenho próprio')
        vazio = e("""() => { const l = []; for (const [x, y] of [[A.x, A.y], [E.x, E.y], [R.x, R.y], [L.x, L.y + L.ry], [P.x, P.y]]) for (let a = 0; a < 3; a++) { pasta(x + a * 200, y); for (const c of __mvp.interativos()) if (!c.usa && c.x === undefined) l.push(c); } return l.length; }"""); ok(vazio == 0, 'nada para usar sem nome')

    def mato():
        e("() => { hora(12); seca(); zera(); window.m0 = T.esperando && __mvp.C; }")
        e("""() => { const c = C.oncas[0]; window.mx = __mvp.gente && null; const l = window.matos = []; for (let x = A.x - 5000; x < A.x + 5000; x += 400) for (let y = A.y - 5000; y < A.y + 5000; y += 400) { pasta(x, y); } }""")
        achou = e("""() => { pasta(E.x + 20, E.y + 196); roda(.5); __mvp.eu.agachado = true; roda(.6); return [C.noMato(__mvp.eu), C.escondido()]; }"""); ok(achou == [True, True], f'agachado no capim alto: escondido {achou}'); foto('mato')
        ok(e("() => { __mvp.eu.agachado = false; roda(.6); return !C.escondido(); }"), 'em pé, aparece')
        ok(e("() => { pasta(E.x + 250, E.y + 260); __mvp.eu.agachado = true; roda(.6); return !C.escondido(); }"), 'agachado fora do capim, também')
        v = e("""() => { const b = C.nos[1], r = {}; for (const esc of [true, false]) { pasta(E.x + 20, E.y + 196); __mvp.eu.agachado = esc; roda(.6); Object.assign(b, { x: E.x + 20, y: E.y + 330, dir: 0, ang: -Math.PI / 2, ia: 'ronda', irritado: true, caido: false, oculto: false, viu: 0, casa: { x: E.x + 20, y: E.y + 330 } }); roda(3); r[esc] = b.ia; } b.irritado = false; b.ia = 'ronda'; b.casa = { ...b.casa0 }; b.x = b.casa0.x; b.y = b.casa0.y; return r; }"""); print('     inimigo ao lado do capim:', v); ok(v['true'] != 'luta', 'quem procura não acha você no capim')
        ok(e("() => { const f = C.oncas[0]; f.caido = f.morto = false; f.x = f.casa.x; f.y = f.casa.y; pasta(f.x + 400, f.y + 60); f.ia = 'ronda'; f.caido = f.morto = false; return C.noMato(f) && C.some(f); }"), 'da onça no capim só se vê o olho'); foto('onca')
        # chuva
        e('() => { pasta(A.x + 900, A.y + 700); molha(); roda(1); }'); ok(e('C.chove()') > .8, f"chove no Verde ({e('C.chove()'):.2f})"); foto('chuva'); ok(e('C.visao() < .75'), 'na chuva se enxerga menos')
        ok(e("() => { __mvp.eu.need.sede = .4; roda(6); return __mvp.eu.need.sede < .4; }"), 'a chuva mata a sede')
        ok(e("() => { pasta(7900, 4000); roda(1); return C.chove() === 0; }"), 'no deserto, não')
        n = e("() => { pasta(A.x + 900, A.y + 700); roda(1); __mvp.G.pegadas.length = 0; for (let i = 0; i < 20; i++) __mvp.G.pegadas.push({ x: __mvp.eu.x + i * 9, y: __mvp.eu.y, t: 0 }); roda(10); return __mvp.G.pegadas.filter(p => p.t < 70).length; }"); ok(n < 4, f'a chuva apaga as pegadas ({n} sobraram)')
        ok(e("() => { const r = __mvp.eu.raca; __mvp.eu.raca = 'casco'; pasta(A.x + 900, A.y + 700); __mvp.eu.ferida.pernas = 0; molha(); roda(15); const f = __mvp.eu.ferida.pernas; __mvp.eu.raca = r; __mvp.eu.ferida.pernas = 0; return f > .01; }"), 'para um Casco, a chuva enferruja')
        # febre
        e('() => { seca(); pasta(E.x + 250, E.y + 120); __mvp.G.verde.bomba = 0; }'); bebeu = 0
        for _ in range(12):
            e('() => { pasta(E.x + 250, E.y + 130); }'); usa('pocaV', 160); e('roda(4)'); pg.wait_for_timeout(1900); bebeu += 1
            if e('C.febril()'): break
        ok(e('C.febril()'), f'a água parada dá febre (na {bebeu}ª vez)'); ok(e('() => { pasta(A.x + 900, A.y + 700); __mvp.eu.fol = 1; roda(.2); return __mvp.eu.fol; }') <= .63, 'com febre o fôlego é curto'); foto('febre')
        e("() => { zera(); da('remedio'); const it = __mvp.eu.corpo.grade.l[0]; __mvp.abrePainel('mochila'); }"); e("() => limpa()"); ok(e('C.cura() && !C.febril()'), 'e tem cura')
        r = e("() => { let m0 = 0; const G = __mvp.G, o = []; for (const h of [2, 9 * 60, 12 * 60]) { G.verde.febre = 0; G.min = h; C.pega(1, 'x'); let s = 0; while (C.febril() && s < 1200) { __mvp.eu.need = { fome: .1, sede: .1, sono: .1 }; __mvp.eu.vida = 1; m0 = G.min; roda(10); s += 10; } o.push(s); } G.min = 600; G.verde.febre = G.dia * 1440 + G.min + 3 * 1440; let s = 0; while (C.febril() && s < 1200) { __mvp.eu.need = { fome: .1, sede: .1, sono: .1 }; __mvp.eu.vida = 1; m0 = G.min; roda(10); s += 10; } o.push(s); return o; }"); ok(all(270 <= q <= 330 for q in r), f'ou passa sozinha em uns cinco minutos de verdade, de noite, de dia e num save antigo {r}')
        ok(e("() => { __mvp.eu.raca0 = __mvp.eu.raca; __mvp.eu.raca = 'casco'; const r = C.pega(1, 'x'); __mvp.eu.raca = __mvp.eu.raca0; return !r; }"), 'Casco não pega'); e('() => { __mvp.G.verde.febre = 0; }')
        # quanto custa desenhar isso tudo
        for n, x, y in [('mato alto', 'E.x + 20', 'E.y + 220'), ('mata com chuva', 'A.x + 900', 'A.y + 700'), ('serraria', 'R.x', 'R.y + 200')]:
            e(f'() => {{ pasta({x}, {y}); molha(); roda(1); __mvp.desenha(); }}'); pg.wait_for_timeout(600)
            ms = e("() => { const l = []; for (let i = 0; i < 40; i++) { const t = performance.now(); __mvp.passo(1 / 60); __mvp.desenha(); l.push(performance.now() - t); } l.sort((a, b) => a - b); return l[20]; }"); ok(ms < 14, f'{n}: {ms:.1f} ms por quadro')

    def folha():
        e("() => { hora(10); seca(); zera(); __mvp.G.verde.conf = 0; C.mostra(); }")
        ok(e('C.escada.oculto && C.cipo.oculto'), 'no começo: nem escada nem gente'); e('() => { pasta(A.x + 700, A.y + 300); hora(22.5); roda(1); }'); foto('olhos')
        c0 = conf(); e("() => { C.cortou({ x: A.x + 500, y: A.y }); }"); ok(conf() < c0, 'cortar árvore perto deles pesa'); c0 = conf(); e("() => { C.matou({ x: A.x + 500, y: A.y, fera: 'capivara' }, __mvp.eu); }"); ok(conf() < c0, 'matar capivara também'); c0 = conf(); e("() => { C.matou({ x: A.x + 500, y: A.y, fera: 'capivara' }, C.oncas[0]); }"); ok(conf() == c0, 'mas o que a onça mata não é culpa sua')
        # laço
        e("() => { __mvp.G.verde.conf = 0; const l = C.lacos[0]; pasta(l.c.x + 30, l.c.y + 50); roda(.5); }"); x0 = e('C.lacos[0].f.x'); e('roda(2)'); ok(e('C.lacos[0].f.x') == x0, 'a capivara presa não sai do lugar'); foto('laco')
        usa('laco', 200); e('roda(2)'); e('roda(2)'); ok(conf() > .1 and e('!C.lacos[0].f.presa') and abs(e('C.lacos[0].f.x') - x0) > 60, f'solta: ela corre ({abs(e("C.lacos[0].f.x") - x0):.0f} px) e eles reparam')
        # pedra de troca
        e("() => { hora(12); __mvp.G.verde.conf = 0; zera(); da('sal', 3); pasta(P.x, P.y + 70); }"); usa('trocaV', 200); l = passa_fala(); ok(any('sal' in o for o in op()), f'a pedra: {op()}'); escolhe('Deixar: '); ok(tem('sal') == 2 and conf() > .05, 'deixar sal aproxima')
        usa('trocaV', 200); l = passa_fala(); ok(l and 'ainda está aqui' in l[0], 'no mesmo dia, continua lá'); e("() => { limpa(); __mvp.G.dia++; }"); usa('trocaV', 200); ok(e("['mantoF', 'seivaF', 'remedio', 'erva', 'peixeAssado'].some(i => tem(i))"), 'no outro dia, algo no lugar')
        e('zera()')
        for _ in range(6): e("() => { const l = __mvp.eu.corpo.grade.l; for (let i = l.length; i--;) if (l[i].it.id !== 'mantoF') l.splice(i, 1); da('sal', 1); pasta(P.x, P.y + 70); }"); usa('trocaV', 200); passa_fala(); escolhe('Deixar: bloco'); e("() => { limpa(); __mvp.G.dia++; }"); usa('trocaV', 200); e('limpa()')
        ok(tem('mantoF') + e("__mvp.G.noChao.filter(c => c.id === 'mantoF').length") == 1, 'um dia, um manto de folhas (na mochila ou no chão, se ela encheu)'); ok(e('C.amigo()'), f'e a confiança chega ({conf():.2f})')
        e("() => { C.mostra(); pasta(A.x - 200, A.y + 170); roda(.5); }"); ok(e('!C.escada.oculto'), 'a escada desceu'); foto('escada')
        e("() => { __mvp.eu.corpo.eq.tronco = I.novoItem('mantoF'); __mvp.vesteEu && __mvp.vesteEu(); }"); foto('manto')
        for q, pal in [('seiva', ''), ('tari', ''), ('broto', '')]:
            e("() => sala('copa')"); e("q => { const c = C[q]; pasta(c.x, c.y + 60, { sub: true }); limpa(); C.fala(c); }", q); l = passa_fala(); ok(bool(l), f'{q}: {l[:1]}'); e('limpa()')
        e("() => { __mvp.eu.vida = .4; C.pega(1, 'x'); C.fala(C.seiva); }"); passa_fala(); ok(escolhe('cuidar'), 'a Dona Seiva cuida'); passa_fala(); ok(e('__mvp.eu.vida') == 1 and not e('C.febril()'), 'e cura até a febre')
        e("() => { limpa(); C.fala(C.seiva); }"); passa_fala(); escolhe('trocam'); ok(e('__mvp.G.modo') in ('painel', 'jogo') and e('!!__mvp.G.lojas.seiva'), 'a troca abre'); e('limpa()')
        # quem é malquisto dorme
        e("() => { zera(); __mvp.G.verde.conf = -.6; __mvp.eu.corpo.cunhas = 90; hora(12); pasta(A.x + 300, A.y + 400); roda(4); }"); ok(e('!__mvp.eu.caido && !__mvp.G.evento'), 'primeiro eles avisam'); e('() => { roda(6); }')
        for _ in range(30):
            e('() => { __mvp.passo(1 / 30); roda(.5); }')
            if e('!__mvp.G.evento && !__mvp.eu.caido'): break
        ok(e('Math.hypot(__mvp.eu.x - 20700, __mvp.eu.y - 84750) < 400') and e('__mvp.eu.corpo.cunhas') == 90 and e('__mvp.eu.vida') > .7, f"depois, o espinho: acorda na estrada, com tudo no bolso ({e('[__mvp.eu.x | 0, __mvp.eu.y | 0, __mvp.eu.corpo.cunhas, __mvp.eu.vida]')})")

    def serra():
        e("() => { hora(11); seca(); zera(); da('madeira', 2); pasta(C.dona.x, C.dona.y + 90); roda(1); }"); ok(e("C.nos.every(b => b.ia !== 'luta')"), 'os da serra não atacam quem chega'); e('() => pasta(C.dona.x, C.dona.y + 60)'); usa('serraF', 250); l = passa_fala(); ok(bool(l) and 'Negociar' in op(), f'{l[:1]} {op()}'); escolhe('Pedir'); passa_fala(); e('() => { limpa(); C.falaSerra(); }'); passa_fala(); escolhe('Negociar')
        ok(e("!!__mvp.G.lojas.serra"), 'compra e vende'); v = e("() => { const f = i => __mvp.precoVendaIt(I.novoItem('madeira', 1), i); return [f(__mvp.G.lojas.serra), __mvp.G.lojas.serra.estrada('madeira')]; }"); print('     madeira na serra:', v); e('limpa()')
        # bater neles
        e("() => { zera(); const b = C.nos[1]; pasta(b.x - 60, b.y); C.bateu(b); roda(1); }"); ok(e("C.nos.filter(b => b.irritado).length") == 5, 'bateu em um, vêm os cinco'); foto('briga')
        e("() => { __mvp.eu.corpo.cunhas = 100; __mvp.eu.vida = .01; __mvp.derruba(__mvp.eu, C.nos[1]); }")
        for _ in range(30):
            e('() => { __mvp.passo(1 / 30); roda(.5); }')
            if e('!__mvp.G.evento && !__mvp.eu.caido'): break
        ok(e('__mvp.eu.corpo.cunhas') == 50 and e('Math.hypot(__mvp.eu.x - R.x, __mvp.eu.y - R.y)') < 1700, f"perdeu: acorda na beira do mato com metade ({e('__mvp.eu.corpo.cunhas')})"); ok(e("C.nos.every(b => !b.irritado)"), 'e eles largaram a briga')
        c0 = conf(); e("() => { pasta(R.x, R.y + 600); for (const b of C.nos) __mvp.derruba(b, __mvp.eu); roda(.5); }"); ok(e('__mvp.G.verde.serra > 0') and conf() > c0 + .3, 'os cinco no chão: a serraria acaba'); ok(e("() => { __mvp.abreLoja('tonha'); const l = Object.values(__mvp.G.lojas)[0]; limpa(); return C.falta(); }"), 'e a madeira falta')
        e("() => { pasta(7900, 4000); for (let i = 0; i < 6; i++) { __mvp.G.dia++; __mvp.amanhecer(); } }"); ok(e("C.nos.every(b => b.caido && b.oculto)"), 'não voltam'); ok(e("C.lacos.every(l => !l.f.presa)"), 'e ninguém arma mais laço')

    def cidade():
        e("() => { hora(11); seca(); zera(); sala('farmacia', .25, .3); }"); usa('frascosV'); e('roda(3)'); ok(tem('remedio') == 1, 'a farmácia tem um pote fechado'); usa('frascosV'); ok(e("__mvp.eu.estado") == 'livre', 'só um por vez')
        l = []
        for _ in range(6): usa('cartasV'); l.append((passa_fala() or [''])[0])
        ok(len(set(l)) == 6, 'seis cartas diferentes'); usa('paredeV'); ok(len(passa_fala()) == 3, 'a parede'); 
        e("() => { sala('hotel'); __mvp.eu.corpo.cunhas = 10; }"); usa('livroV', 600); ok(len(passa_fala()) == 3, 'o livro de hóspedes'); usa('camaV', 600); ok(not e('__mvp.G.evento'), 'sem registro, sem cama'); e("() => { limpa(); C.fala(C.zelador); }"); passa_fala(); ok(escolhe('quarto'), 'o Porteiro aluga'); passa_fala(); ok(e('__mvp.eu.corpo.cunhas') == 7, 'por três cunhas'); e("() => { hora(21); __mvp.eu.need.sono = .8; }"); usa('camaV', 600); ok(e('!!__mvp.G.evento || !!__mvp.G.menu'), 'agora deita')
        for _ in range(30):
            e('() => { __mvp.passo(1 / 30); roda(.5); }')
            if not e('!!__mvp.G.evento'): break
        e("() => { sala('bomba', .4, .7); zera(); }"); usa('bombaV', 600); passa_fala(); ok(not escolhe('óleo'), 'sem óleo, a roda não gira'); e("() => { limpa(); da('oleo'); }"); usa('bombaV', 600); passa_fala(); ok(escolhe('óleo'), 'com óleo'); e('roda(4)'); ok(e('__mvp.G.verde.bomba > 0'), 'a água volta a correr'); foto('bomba_girando'); usa('bauV', 600); e('roda(3)'); ok(tem('kitReparo') == 1 and e('__mvp.eu.corpo.cunhas') + tem('cunha') >= 45, 'o baú')
        e('() => { pasta(E.x + 250, E.y + 130); roda(.2); }'); usa('pocaV', 160); e('roda(3)'); pg.wait_for_timeout(1900); ok(not e('C.febril()'), 'a poça já não dá febre')
        # pesca
        e("() => { zera(); const a = 1.31; pasta(L.x + Math.cos(a) * (L.rx + 20), L.y + Math.sin(a) * (L.ry + 20) + 30); }"); ok(usa('pesca', 200) and e("__mvp.eu.estado") == 'livre', 'sem lança, não pesca'); e("() => { __mvp.eu.corpo.eq.arma1 = I.novoItem('lanca'); }"); 
        for _ in range(8): usa('pesca', 200); e('roda(3)')
        ok(tem('peixe') > 0, f"com lança: {tem('peixe')} peixes em sete tentativas"); ok(e("__mvp.G.verde.pesca.n") == 7, 'e aí a água fica turva')
        e("() => { limpa(); C.fala(C.remanso); }"); passa_fala(); escolhe('Negociar'); ok(e('!!__mvp.G.lojas.remanso'), 'o Seu Remanso compra e vende'); e('limpa()')

    def save():
        e("() => { zera(); pasta(P.x, P.y + 80); Object.assign(__mvp.G.verde, { conf: .5, manto: 3, serra: 2, bomba: 4, febre: __mvp.G.dia * 1440 + __mvp.G.min + 900 }); __mvp.G.verde.solto = { 1: __mvp.G.dia }; }")
        r = e("""() => { const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); window.g0 = d; return [d.v || S.SAVE_V, d.verde.conf]; }"""); ok(r[1] == .5 and e('S.SAVE_V') == 36, f'guarda: {r}')
        e("() => { S.grava(2, g0); }"); 
        v = e("""() => { const d = JSON.parse(JSON.stringify(g0)); d.v = 16; delete d.verde; d.feras = (d.feras || []).slice(0, -C.lacos.length); S.grava(3, d); const x = S.le ? S.le(3) : null; return x ? [x.v, x.verde] : Object.keys(S); }"""); print('     save velho convertido:', v)
        for t, esp in [("null", 0), ("{}", 0), ("{ conf: 'x', solto: null, pesca: null, chuva: 4 }", 0)]: ok(e(f"() => {{ C.comeca({t}); return __mvp.G.verde.conf === {esp} && !!__mvp.G.verde.solto && !!__mvp.G.verde.pesca && C.nos.every(b => !b.caido); }}"), f'verde estragado ou vazio: {t}')
        ok(e("() => { C.comeca(g0.verde); return __mvp.G.verde.conf === .5 && C.nos.every(b => b.caido) && !C.escada.oculto && !C.lacos[1].f.presa && C.lacos[0].f.presa; }"), 'volta igual: confiança, escada, serra parada e laço solto')
        e("() => { __mvp.novoJogo(); }"); ok(e("__mvp.G.verde.conf === 0 && C.escada.oculto && C.nos.every(b => !b.caido) && C.lacos.every(l => l.f.presa)"), 'jogo novo começa do zero')
        e("""() => { for (let i = 0; i < 40; i++) { __mvp.G.dia++; __mvp.amanhecer(); } pasta(E.x, E.y + 100); roda(3); }"""); ok(True, 'quarenta dias seguidos')

    def encosta():   # anda com as teclas até cada peça desenhada, pelos quatro lados: encosta sem entrar, sem parar longe, e consegue voltar
        e("""async () => { const V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.Q = await import('./entrada.js?' + V); const m = __mvp;
          window.anda = (s, ...t) => { Q.E.usaPad = false; for (let i = 0; i < s * 30; i++) { Q.E.teclas.clear(); for (const k of t) Q.E.teclas.add(k); m.passo(1 / 30); m.eu.need.sede = .1; m.eu.need.fome = .1; m.G.tormenta = null; } Q.E.teclas.clear(); m.eu.vx = m.eu.vy = 0; };
          window.longe = () => { for (const f of [...m.FERAS, ...m.bandidos]) if (Math.hypot(f.x - m.eu.x, f.y - m.eu.y) < 1500) f.oculto = true; };
          window.TOCA = (nome, sub, qual) => { const cs = [...new Set([...m.M.coisas, ...m.M.terras.todas])].filter(c => c.nome === nome && !c.oculto && !!sub === (c.y > 122000)), c = cs[qual % cs.length]; if (!c) return null;
            const cx = c.caixas || (c.raio ? [[-c.raio, -c.raio * .6, c.raio * 2, c.raio * 1.2]] : [[-60, -30, 120, 40]]), a = Math.min(...cx.map(q => q[0])), b = Math.min(...cx.map(q => q[1])), z = Math.max(...cx.map(q => q[0] + q[2])), w = Math.max(...cx.map(q => q[1] + q[3])), mx = c.x + (a + z) / 2, my = c.y + (b + w) / 2, out = { barra: !!(c.caixas || c.raio) };
            const S = sub && M.CASAS.find(k => c.x > k.sala[0] && c.x < k.sala[0] + k.sala[2] && c.y > k.sala[1] - 40 && c.y < k.sala[1] + k.sala[3]);
            for (const [n, x, y, vai, volta] of [['baixo', mx, c.y + w + (sub ? 75 : 120), 'KeyW', 'KeyS'], ['cima', mx, c.y + b - 120, 'KeyS', 'KeyW'], ['esquerda', c.x + a - 130, my, 'KeyD', 'KeyA'], ['direita', c.x + z + 130, my, 'KeyA', 'KeyD']]) {
              if (S && !(x > S.sala[0] + 30 && x < S.sala[0] + S.sala[2] - 30 && y > S.sala[1] + 20 && y < S.sala[1] + S.sala[3] - 20)) { out[n] = 'parede'; continue; }
              pasta(x, y, { sub: !!sub }); longe(); const x0 = m.eu.x, y0 = m.eu.y; if (Math.hypot(x0 - x, y0 - y) > 25) { out[n] = 'ocupado'; continue; }
              anda(2.6, vai); const u = m.eu.x, v = m.eu.y, vao = n === 'baixo' ? v - (c.y + w) : n === 'cima' ? c.y + b - v : n === 'esquerda' ? c.x + a - u : u - (c.x + z); window.F = [u, v]; anda(.8, volta); out[n] = [Math.round(vao), Math.round(Math.hypot(m.eu.x - u, m.eu.y - v))]; }
            return out; }; }""")
        fora = ['mesa_serra', 'predio_farmacia', 'predio_hotel', 'predio_bomba', 'arvore_mae', 'pedra_troca', 'pilha_toras', 'toco', 'laco', 'mato_alto', 'poca']; dentro = ['rede', 'quadro_chaves', 'estante_frascos', 'bomba_roda']
        for n in fora + dentro:
            r = e("([n, s]) => { hora(12); return TOCA(n, s, n === 'pilha_toras' ? 2 : 0); }", [n, n in dentro]); l = {k: v for k, v in (r or {}).items() if isinstance(v, list)}
            if not r: ok(False, f'{n}: não está no mapa'); continue
            if r['barra']: ok(l and all(-25 <= v[0] <= 48 for v in l.values()) and all(v[1] > 45 for v in l.values()), f'{n}: encosta e solta {r}')
            else: ok(l and all(v[1] > 45 for v in l.values()), f'{n}: dá para passar por cima {r}')
            for lado, tecla in (('baixo', 'KeyW'), ('esquerda', 'KeyD')):
                if not isinstance(r[lado], list): continue
                e("([n, s, k]) => { const c = [...__mvp.M.coisas, ...__mvp.M.terras.todas].find(c => c.nome === n && !c.oculto && !!s === (c.y > 122000)), cx = c.caixas || [[-c.raio || -60, -30, 2 * (c.raio || 60), 40]], a = Math.min(...cx.map(q => q[0])), b = Math.min(...cx.map(q => q[1])), w = Math.max(...cx.map(q => q[1] + q[3])); k === 'KeyW' ? pasta(c.x, c.y + w + (s ? 75 : 120), { sub: s }) : pasta(c.x + a - 130, c.y + (b + w) / 2, { sub: s }); longe(); if (!c.caixas && !c.raio) anda(.4, k); else anda(2.6, k); __mvp.cam.x = __mvp.eu.x - 320; __mvp.cam.y = __mvp.eu.y - 220; }", [n, n in dentro, tecla]); foto(f'toca_{n}_{lado}')
        # as luzes saem de dentro do desenho: em volta de cada uma há cor de fogo na imagem
        e("() => { __mvp.G.verde.conf = 1; C.mostra(); hora(23); pasta(A.x + 30, A.y + 190); longe(); }")
        r = e("""() => { const c = __mvp.M.terras.todas.find(c => c.nome === 'arvore_mae'), l = []; C.luzes(l); const v = document.createElement('canvas'); v.width = c.img.width; v.height = c.img.height; const g = v.getContext('2d', { willReadFrequently: true }); g.drawImage(c.img, 0, 0);
          return l.map(z => { const d = g.getImageData(Math.round(z.x - c.x + c.ox) - 14, Math.round(z.y - c.y + c.oy) - 16, 28, 32).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 200 && d[i] > 225 && d[i + 1] > 140 && d[i + 2] < 170) n++; return n; }); }"""); ok(len(r) == 14 and min(r) >= 6, f'as luzes da Trepadeira saem das 5 portas e das 9 cabaças {r}')
        for n, h in (('noite', 23), ('dia', 12)):
            for k, dy in (('copa', -560), ('pe', -200)):
                e("([h, dy]) => { hora(h); pasta(A.x + 30, A.y + 190); longe(); __mvp.passo(1 / 60); __mvp.cam.x = A.x - 320; __mvp.cam.y = A.y + dy - 140; __mvp.desenha(); }", [h, dy]); pg.wait_for_timeout(900); e("dy => { __mvp.cam.x = A.x - 320; __mvp.cam.y = A.y + dy - 140; __mvp.desenha(); }", dy); pg.screenshot(path=f'fotos/verde_trepadeira_{k}_{n}.png')

    for n, f in [('lugares', lugares), ('mato', mato), ('folha', folha), ('serra', serra), ('cidade', cidade), ('save', save), ('encosta', encosta)]:
        if PARTE in (n, 'tudo'): f()
    ok(not erros, f'zero erros no console {erros[:3]}')
    b.close()
sys.exit(falhas > 0)
