"""O rádio e as vozes: o rádio do ônibus e do Mosteiro, a folha na janela, quem contou o quê na aba Mundo, os textos e o save.
   Uso: python3 teste_radio.py [porta] [radio|folha|vozes|textos|save|peso]. Fotos em fotos/radio_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else 'tudo'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=20000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.S = await import('./salvar.js?' + V); window.M = await import('./mundo.js?' + V);
      window.N = await import('./entrada.js?' + V); window.D = m.DUN; window.RD = await import('./radio.js?' + V); window.R = m.RAD; window.L = T.LUGARES_NOVOS; window.F = { x: 78000, y: 58000 }; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, furtivo: 0, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .6 }; m.passo(1 / 60); m.cam.x = eu.x - innerWidth / 4; m.cam.y = eu.y - 40 - innerHeight / 4; };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = Math.min(m.eu.need.sede, .5); m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.anda = (...t) => { N.E.usaPad = false; N.E.teclas.clear(); for (const k of t) N.E.teclas.add(k); }; window.G = m.G; window.eu = m.eu; window.Z = () => G.dunas;
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null; m.eu.corpo.cunhas = 0; };
      window.da = (id, n = 1) => I.guarda(m.eu.corpo.grade, id, n); window.tem = id => I.conta(m.eu.corpo.grade, id); window.hora = h => { m.G.min = h * 60; }; }""")
    def foto(n): e('() => { roda(.3); __mvp.desenha(); }'); pg.wait_for_timeout(700); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/radio_{n}.png')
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

    def escuta(onde, dia, hora):   # de verdade: chega perto, aperta o botão e lê o que apareceu
        e("([o, d, h]) => { const q = o === 'onibus' ? [__mvp.LUGAR.onibus.x - 172, __mvp.LUGAR.onibus.y + 80] : [L.mosteiro.x, L.mosteiro.y + 60]; pasta(...q); G.dia = d; hora(h); }", [onde, dia, hora])
        if onde == 'onibus': usa('radioO', 100)
        else: e("([d, h]) => R.escuta()", [dia, hora])
        return passa_fala()

    def radio():
        e("() => { pasta(__mvp.LUGAR.onibus.x - 172, __mvp.LUGAR.onibus.y + 90); hora(11); }"); e('roda(.4)')
        ok(e("document.getElementById('dica').textContent").find('Encostar o ouvido no rádio') >= 0, str(e('[eu.x-__mvp.LUGAR.onibus.x,eu.y-__mvp.LUGAR.onibus.y,eu.estado,!!G.fala,!!G.menu,G.modo,eu.caido]'))+' a dica aparece ao lado do ônibus'); foto('onibus')
        pg.keyboard.press('e'); e('() => { __mvp.pausaTeste = false; }'); pg.wait_for_timeout(500); pg.keyboard.press('e'); pg.wait_for_timeout(400); e('() => { __mvp.pausaTeste = true; }')
        ok(e('__mvp.G.fala && __mvp.G.fala.quem || document.getElementById("falaQuem").textContent') == 'O rádio', 'a tecla E abre o rádio'); passa_fala()
        t = escuta('onibus', 5, 15); print('   ', t); ok(t[1:3] == ['"Dez... nove... oito..."', '"Sete."'], 'de tarde a conta para no sete')
        ok(any('volta' in x for x in sum([escuta('onibus', d, 15) for d in (3, 4, 5)], [])), 'em alguns dias sai a palavra "volta"')
        n = escuta('onibus', 5, 2); print('   ', n); ok(len(n) == 4 and n[1].count('...') == 3, 'de madrugada são nomes')
        ok(all(escuta('onibus', d, h) == escuta('mosteiro', d, h) for d in (2, 6, 9) for h in (1, 3.5, 11, 14, 16.5, 22)), 'os dois rádios dizem o mesmo na mesma hora')
        r = e("""() => { const c = { zuleica: 1, vela: 2 }, t = []; for (let d = 1; d < 300; d++) for (const m of [10, 130, 250]) t.push(RD.transmissao(d, m, c).join(' ')); const s = []; for (let d = 1; d < 60; d++) for (let m = 0; m < 1440; m += 20) s.push(RD.transmissao(d, m, {}).join(' ')); const vazio = []; for (let d = 1; d < 300; d++) vazio.push(RD.transmissao(d, 10, {}).join(' '));
          return { n: t.length, conhece: t.filter(x => /Zuleica|Vela/.test(x)).length, seu: t.filter(x => x.includes('O seu nome')).length, digito: [...t, ...s].filter(x => /[0-9]|undefined/.test(x)).length, estranho: vazio.filter(x => /Zuleica|Vela/.test(x)).length }; }""")
        ok(r['conhece'] > 100 and r['conhece'] < r['n'] * .5, f'gente que você conhece aparece às vezes {r}'); ok(0 < r['seu'] < r['n'] * .06, 'o seu nome é raro'); ok(r['digito'] == 0, 'nada de algarismo na tela'); ok(r['estranho'] == 0, 'quem você não conhece não aparece')
        e("() => { pasta(__mvp.LUGAR.onibus.x - 172, __mvp.LUGAR.onibus.y + 80); G.dia = 5; hora(2); }"); usa('radioO', 100); e('roda(5)'); foto('nomes'); passa_fala()
        ok(e("() => { let n = 0; const o = __mvp.LUGAR.onibus; pasta(o.x - 172, o.y + 80); hora(15); roda(.1); const a = R.interativos().length; Object.assign(eu, { sub: true }); const b = R.interativos().length; eu.sub = false; return [a, b]; }") == [2, 0], 'o rádio não alcança dentro das casas')
        # no controle: o botão A
        ok(e("() => { N.E.usaPad = true; pasta(__mvp.LUGAR.onibus.x - 172, __mvp.LUGAR.onibus.y + 80); limpa(); roda(.2); __mvp.desenha(); const t = document.getElementById('dica').textContent; N.E.usaPad = false; return t; }").strip().startswith('Y'), e("document.getElementById('dica').textContent") + ' no controle a dica mostra o botão Y')
        # chega a pé, sem ficar preso na lataria
        ok(e("() => { const o = __mvp.LUGAR.onibus; pasta(o.x - 172, o.y + 260); anda('KeyW'); roda(2); anda(); return Math.hypot(eu.x - (o.x - 172), eu.y - (o.y + 44)) < 80; }"), 'dá para chegar andando até o rádio')

    def folha():
        e("() => { pasta(L.mosteiro.x + 112, L.mosteiro.y + 52); hora(11); }"); e('roda(.4)'); foto('mosteiro')
        ok('Olhar a folha na janela' in e("document.getElementById('dica').textContent"), 'a dica da folha aparece')
        antes = e('JSON.stringify([G.lore, G.vozes, G.lemb])'); usa('folhaM', 100); e('roda(5)'); foto('folha'); t = ' '.join(passa_fala()); ok('Rahal, três medidas e um par de sandálias' in t, 'a folha tem o nome')
        ok(e('JSON.stringify([G.lore, G.vozes, G.lemb])') == antes, 'ninguém comenta: diário e aba Mundo iguais')
        ok(e("() => { const m = L.mosteiro; pasta(m.x + 130, m.y + 260); anda('KeyW'); roda(4); anda(); window.onde = [eu.x - m.x, eu.y - m.y]; return Math.hypot(eu.x - m.x - 112, eu.y - m.y - 18) < 75; }"), str(e('onde')) + ' dá para chegar andando até a folha')
        import glob, re
        fora = [f for f in glob.glob('*.js') for l in open(f, encoding='utf8') if re.search(r"Rahal", l) and re.search(r"Rahal, três", l)]; ok(fora == ['radio.js'], f'o nome só está na folha {fora}')

    def vozes():
        import glob, re
        fonte = ' '.join(re.sub(r"['`],\s*['`]", ' ', open(f, encoding='utf8').read()) for f in glob.glob('*.js') if f not in ('radio.js', 'historia.js')) + re.sub(r"['`],\s*['`]", ' ', open('radio.js', encoding='utf8').read().split('export const VERSOES')[0])
        l = e('Object.entries(RD.VERSOES).flatMap(([p, l]) => l.map(([i, t]) => [p, i, t]))'); falta = [x for x in l if x[2] not in fonte]; ok(not falta, f'todos os {len(l)} trechos existem numa fala {falta}')
        ok(e("Object.keys(RD.VERSOES).every(p => __mvp.RAD.html(p) === '')"), 'jogo novo: nenhuma voz ainda')
        ok(e("__mvp.mundoHTML(0).includes('estacas azuis') || __mvp.mundoHTML(0).includes('Vila Queimada')") is False, 'página que ninguém contou não aparece')
        # falar de verdade com cada um até dar a volta nas falas
        r = e("""() => { const q = {}; for (const k in __mvp.PROSA) q[k] = __mvp.PROSA[k].length; const nomes = { anselmo: 'Velho Anselmo', vela: 'Irmã Vela', tobias: 'Tobias' }, a = document.getElementById('aviso'); let avisos = a.textContent;
          for (const k in __mvp.PROSA) for (const f of __mvp.PROSA[k]) { const l = typeof f === 'function' ? f() : f; if (Array.isArray(l) && l.every(x => typeof x === 'string')) { __mvp.comecaFala(nomes[k] || k, l); limpa(); G.menu = null; } } return [avisos === a.textContent, Object.keys(G.vozes).length, R.versoes('volta').map(v => v.quem)]; }""")
        ok(r[0], 'ouvir uma versão não avisa nada'); ok(r[1] >= 18, f'as conversas enchem as páginas {r}'); ok(len(r[2]) == 2, 'as duas leituras de "volta" ficam lado a lado')
        e("""() => { const f = (q, ...l) => { __mvp.comecaFala(q, l); limpa(); }; f('Capitã Leocádia', 'Meu avô dizia que é um rio de baixo.'); f('Guarda Dourado', 'A fonte é para olhar. A água é feita aqui dentro. Não é para qualquer boca.'); f('Cota', 'Vem de cano. De onde vem o cano, eu nunca segui.'); f('Seu Chapa', 'A água vem do mar velho, que ficou aí embaixo.');
          f('Tonha', 'A Ferrugem botou fogo numa vila inteira, lá nas Cinzas. Meu cunhado viu a bandeira.'); f('Tonha', 'Foi a Arca, por três Dízimos atrasados. Meu cunhado viu a farda.'); }""")
        ok(e("R.versoes('aguaArca').length") == 5, 'cinco respostas para a água da Arca'); ok(e("R.versoes('queimada').length") == 2, 'dois boatos para a Vila Queimada')
        h = e("__mvp.RAD.html('aguaArca')"); ok(not re.search('verdad|certo|falso', h, re.I), 'nada diz qual é a certa')
        for titulo, n in [('A água da Arca', 'mundo_agua'), ('A Torre', 'mundo_torre'), ('Você', 'mundo_voce')]:
            e("t => { const d = document.createElement('div'); d.innerHTML = __mvp.mundoHTML(0); const li = [...d.querySelectorAll('li:not(.fechada)')].find(x => x.textContent === t); if (!li) throw new Error('sem página ' + t); __mvp.PN.mundoSel = +li.dataset.i; }", titulo)
            e("() => { __mvp.abrePainel('mundo'); }"); pg.wait_for_timeout(500); pg.screenshot(path=f'fotos/radio_{n}.png')
            v = e("() => { const p = document.querySelector('.mundoPagina').lastElementChild; return [Math.round(p.getBoundingClientRect().bottom), Math.round(document.getElementById('painelCorpo').getBoundingClientRect().bottom)]; }"); ok(v and v[0] <= v[1] + 2, f'{titulo}: cabe na página {v}'); e('limpa()')

        r = e("""async () => { for (const p in RD.VERSOES) for (const [i, t] of RD.VERSOES[p]) __mvp.comecaFala('Velho Anselmo', [t]), limpa(); const H = await import('./historia.js?v=62'); for (const p of H.PAGINAS) G.lore[p.id] = 1; __mvp.abrePainel('mundo'); const ruim = [], n = H.PAGINAS.length;
          for (let i = 0; i < n; i++) { __mvp.PN.mundoSel = i; __mvp.abrePainel('mundo'); const p = document.querySelector('.mundoPagina'), l = document.querySelector('.mundoLista'), s = l.querySelector('.sel'); const K = document.getElementById('painelCorpo'), b = K.getBoundingClientRect(), f = p.lastElementChild.getBoundingClientRect(); if (f.bottom > b.bottom + 1) ruim.push([H.PAGINAS[i].id, Math.round(f.bottom - b.bottom)]); const a = s.getBoundingClientRect(); if (a.bottom > b.bottom + 1 || a.top < b.top - 1) ruim.push([H.PAGINAS[i].id, 'lista', a.bottom - b.bottom]); } return ruim; }"""); ok(not r, f'todas as páginas, com todas as vozes, cabem {r}'); e('limpa()'); pg.set_viewport_size({'width': 1920, 'height': 1080}); e("() => { const H = Object.keys(G.lore); __mvp.PN.mundoSel = 1; __mvp.abrePainel('mundo'); }"); pg.wait_for_timeout(500); pg.screenshot(path='fotos/radio_mundo_1080.png'); f = e("[document.querySelector('.mundoPagina').lastElementChild.getBoundingClientRect().bottom, document.getElementById('painelCorpo').getBoundingClientRect().bottom]"); ok(f[0] <= f[1] + 1, f'na tela de 1920 a página cheia também cabe {f}'); e('limpa()'); pg.set_viewport_size({'width': 1280, 'height': 720})

    def textos():
        r = e("""() => { const H = {}; const o = eu.raca; for (const q of ['humano', 'escamado', 'casco']) { eu.raca = q; const d = document.createElement('div'); d.innerHTML = __mvp.mundoHTML(0); const li = [...d.querySelectorAll('li:not(.fechada)')].find(x => x.textContent === 'Você'); H[q] = __mvp.mundoHTML(+li.dataset.i); } eu.raca = o; return H; }""")
        ok(len({x for x in r.values()}) == 3, 'cada raça lê uma página sua'); ok('rádio velho' not in ''.join(r.values()), 'sem o rádio que não existe')
        src = open('jogo.js', encoding='utf8').read() + open('historia.js', encoding='utf8').read()
        for t in ['olha para o sul e você vê o fogo', 'lá no sul, com sede', 'cartório da Ferrugem', 'última estação', 'é porque lá é melhor.\'] }', 'aquela torre torta']: ok(t not in src, f'saiu: {t}')

    def save():
        ok(e('S.SAVE_V') == 19, 'número do save igual: 19')
        ok(e("""() => { __mvp.comecaFala('Irmã Vela', ['É uma promessa. Quem ela chama, ela espera.']); limpa(); const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); d.v = 19; window.g0 = d; __mvp.novoJogo(); const n = Object.keys(G.vozes).length; __mvp.aplicaSave(S.converte(d)); return n === 0 && G.vozes['volta.promessa'] === 'Irmã Vela' && G.lore.volta === 1; }"""), 'guarda e volta igual')
        ok(e("() => { const d = { ...g0 }; delete d.vozes; __mvp.aplicaSave(S.converte(d)); roda(.2); return d.v === 19 && Object.keys(G.vozes).length === 0; }"), 'save 19 de antes do rádio abre')
        ok(e("() => { const d = { ...g0, v: 18 }; delete d.vozes; delete d.dunas; __mvp.aplicaSave(S.converte(d)); roda(.2); return Object.keys(G.vozes).length === 0; }"), 'save 18 abre')
        ok(e("() => { __mvp.aplicaSave({ ...g0, vozes: { 'volta.promessa': '<img src=x>', 'nada.disso': 'x', 'reino.rei': 7 } }); roda(.2); const k = JSON.stringify(G.vozes); __mvp.aplicaSave({ ...g0, vozes: 'x' }); return [k, Object.keys(G.vozes).length]; }") == ['{"volta.promessa":"img src=x"}', 0], 'save mexido não quebra nem entra lixo')

    def peso():
        for n, h in [('de dia', 15), ('de madrugada', 2)]:
            e('h => { hora(h); pasta(__mvp.LUGAR.onibus.x - 172, __mvp.LUGAR.onibus.y + 90); __mvp.desenha(); }', h); pg.wait_for_timeout(900)
            ms = e("() => { const l = []; for (let i = 0; i < 90; i++) { const t = performance.now(); __mvp.passo(1 / 60); __mvp.desenha(); l.push(performance.now() - t); } l.sort((a, b) => a - b); return l[45]; }"); ok(ms < 14, f'ao lado do ônibus, {n}: {ms:.1f} ms por quadro')

    partes = dict(radio=radio, folha=folha, vozes=vozes, textos=textos, save=save, peso=peso)
    for k, f in partes.items():
        if PARTE in ('tudo', k): e('() => { __mvp.novoJogo(); __mvp.G.modo = "jogo"; limpa(); }') ; print('--', k); f()
    ok(not erros, f'sem erros no console {erros[:3]}'); b.close()
sys.exit(1 if falhas else 0)
