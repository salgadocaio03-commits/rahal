"""O que cada bioma tem de seu (26/12/2026): lojas, preparos, cofre, cartazes, casas de alugar longe do começo e o save.
Uso: python3 teste_biomas.py [porta] [lojas|preparos|servicos|casas|save|desenho]. Fotos em fotos/biomas_*.png."""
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
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.M = await import('./mundo.js?' + V); window.S = await import('./salvar.js?' + V); window.B0 = await import('./biomas.js?' + V);
      window.L = T.LUGARES_NOVOS; m.pausaTeste = true; window.m = m; window.G = m.G; window.eu = m.eu; window.B = m.BIO;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, sub = false) => { limpa(); G.evento = null; G.tormenta = null; Object.assign(eu, { x, y, sub, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, fol: 1 }); eu.need = { fome: .1, sede: .1, sono: .1 }; m.passo(1 / 30); };
      window.roda = s => { for (let i = 0; i < s * 30; i++) m.passo(1 / 30); }; window.hora = h => { G.min = h * 60; };
      window.zera = () => { eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) eu.corpo.eq[k] = null; };
      window.da = (id, n = 1) => I.guarda(eu.corpo.grade, id, n); window.toma = id => { const x = eu.corpo.grade.l.find(q => q.it.id === id); m.usaItem(x); roda(2.5); };
      window.fala = nome => { if (nome === 'Dona Serra') { const d = m.VER.dona; pasta(d.x + 40, d.y + 40); m.VER.falaSerra(); return true; } const c = m.cidadaos.find(c => c.nome === nome) || m.bandidos.find(c => c.nome === nome); if (!c) return 'sem ' + nome; c.oculto = false; pasta(c.x + 40, c.y + 40, !!c.sub); m.usa(c); return true; }; }""")
    def foto(n): e('() => { roda(2.5); m.desenha(); }'); pg.wait_for_timeout(700); e('() => m.desenha()'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/biomas_{n}.png')
    def passa_fala():
        l = []
        for _ in range(6):
            f = e('() => { const f = G.fala; if (!f) return null; m.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    op = lambda: e('G.menu ? G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = G.menu && G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; m.fechaMenu(); o.f(); return true; }", t)
    REG = {'canions': ['jandira'], 'baia': ['marola'], 'cinzas': ['nilza', 'quartel', 'parafuso'], 'verde': ['seiva', 'remanso', 'serra'], 'dunas': ['zaira'], 'sal': ['fendas'], 'tempestade': ['mosteiro']}

    def lojas():
        for r, l in REG.items():
            x = e("([r, l]) => { const v = [...new Set(l.flatMap(k => I.LOJAS[k].vende))], so = v.filter(i => I.ITENS[i].bioma === r); return [so, ['martelo', 'barril', 'tendaLevar'].filter(i => !v.includes(i)), v.includes('forragem') || v.includes('oleo'), so.filter(i => !I.ICONE[i])]; }", [r, l])
            ok(len(x[0]) >= 2 and not x[1] and x[2] and not x[3], f'{r}: coisas só de lá {x[0]}, básico completo, com ícone')
        ok(e("Object.keys(I.LOJAS).every(k => I.LOJAS[k].vende.every(i => I.ITENS[i]))"), 'nenhuma loja vende item que não existe')
        x = e("""() => { const r = []; for (const k in I.LOJAS) for (const i of I.LOJAS[k].vende) { const compra = I.ITENS[i].val * I.fatorDe(k, i); if (!I.ITENS[i].bioma) continue; for (const q in I.LOJAS) { const v = I.ITENS[i].val * I.fatorDe(q, i) * I.parteDaLoja(i); const mesma = I.LUGAR_DA_LOJA[q] === I.LUGAR_DA_LOJA[k]; if (mesma && v > compra * .6 || v > compra * 1.4) r.push([k, q, i, compra, v]); } } return r; }""")
        ok(not x, f'levar para longe rende pouco, revender no lugar não rende {x[:3]}')
        ok(e("I.fatorDe('jandira', 'martelo') > 1.3 && I.fatorDe('guilda', 'martelo') === 1"), 'o básico custa mais longe')
        r = e("(R) => { const f = []; G.esgotou = {}; if (G.estradas) G.estradas.falta = {}; for (let d = 0; d < 25; d++) { m.abasteceLojas(); for (const r in R) for (const k of R[r]) for (const id of I.LOJAS[k].vende) if (I.sempreTem(k, id) && !I.conta(G.lojas[k].grade, id)) f.push(k + ':' + id); } return [...new Set(f)]; }", REG); ok(not r, f'por 25 dias, o que é do bioma e o básico nunca faltam {r}')
        ok(fala('Noviça Lúmen') and True, 'fala com a noviça'); l = op(); ok('Negociar' in l and l[-1] == 'Até mais', f'a loja do Mosteiro {l}')
        ok(escolhe('Negociar') and e("m.PN.aberto") is not False, 'abre o balcão'); pg.wait_for_timeout(300); foto('mosteiro'); e('limpa()')
    def fala(n):
        r = e("n => fala(n)", n); passa_fala(); return r is True

    def preparos():
        for i in e("B0.PREPAROS"):
            r = e("i => { zera(); hora(11); pasta(L.vilapedra.x, L.vilapedra.y + 300); G.bio.efe = {}; eu.need.fome = .6; da(i, 1); toma(i); return [B.tem(i), B.falta(i), I.conta(eu.corpo.grade, i)]; }", i)
            ok(r[0] and r[1] > 200 and r[2] == 0, f'{i}: faz efeito e gasta {r}')
        r = e("() => { G.bio.efe = {}; da('breu', 2); toma('breu'); toma('breu'); return I.conta(eu.corpo.grade, 'breu'); }"); ok(r == 1, 'não deixa gastar outro à toa')
        r = e("""() => { const c = {}; const mede = (id, f) => { G.bio.efe = {}; const a = f(); G.bio.efe[id] = G.dia * 1440 + G.min + 600; const b = f(); G.bio.efe = {}; c[id] = [a, b]; };
          hora(12); pasta(100000, 60000); zera(); const need = k => () => { eu.need = { fome: .1, sede: .1, sono: .1 }; m.passo(1 / 30); return eu.need[k] - .1; };
          mede('doceSal', need('sede')); mede('velaVigilia', need('sono')); mede('barroBranco', () => { m.passo(1 / 30); return G.clima.sol; });
          hora(23); mede('paoBrasa', () => { m.passo(1 / 30); return G.clima.frio; });
          hora(12); eu.corpo.eq.arma1 = I.novoItem('espada'); mede('breu', () => { eu.fol = 1; eu.estado = 'livre'; eu.acao = null; m.comecaGolpe(eu, 'leve', 0); return 1 - eu.fol; }); return c; }""")
        for k, (a, d) in r.items(): ok(a > 0 and d < a * .8, f'{k}: de {a:.5f} para {d:.5f}')
        r = e("() => { G.bio.efe = {}; const f = () => { G.verde.febre = 0; let n = 0; for (let i = 0; i < 30; i++) if (m.VER.pega(1, 'x')) n++; return n; }; const a = f(); G.verde.febre = 0; G.bio.efe.pastaFolha = G.dia * 1440 + G.min + 600; const b = f(); G.verde.febre = 0; return [a, b]; }") if e('!!m.VER.pega') else None
        if r: ok(r[0] > 0 and r[1] == 0, f'a pasta segura a febre {r}')
        ok(e("() => { G.bio.efe = { breu: G.dia * 1440 + G.min - 1 }; m.passo(1 / 30); return !G.bio.efe.breu; }"), 'acaba sozinho')

    def servicos():
        e("() => { G.fendas.conf = 1; G.rep.fendas = 1; G.rep.ferrugem = .8; }")   # quem não confia em você não abre o livro
        for n in ('Jandira', 'Marola', 'Quitéria da Intendência', 'Dona Serra', 'Velha Zaíra', 'Abade Severo', 'Tesh'):
            ok(fala(n) and escolhe('Cofre com o selo'), f'{n} guarda dinheiro {op()[:3]}'); e("() => { eu.corpo.cunhas = 200; }"); e('limpa()'); fala(n); escolhe('Cofre com o selo'); a = e('G.din.cofre || 0')
            ok(escolhe('Guardar metade') and e('G.din.cofre') > a, f'e o cofre é o mesmo: {a} -> {e("G.din.cofre")}'); ok(escolhe('Voltar') and any('Até mais' in x for x in op()), 'e a conversa volta'); e('limpa()')
        l = e("m.M.terras.todas.filter(c => c.usa === 'cartazes').map(c => [c.x, c.y])"); ok(len(l) == 6, f'{len(l)} murais de cartazes')
        for x, y in l:
            r = e("([x, y]) => { pasta(x, y + 60); const c = m.interativos().find(c => c.usa === 'cartazes'); if (!c) return null; const d = Math.hypot(eu.x - x, eu.y - y); return [d, B.rotulo(c), m.usa(c)]; }", [x, y]); ok(r and r[0] < 110, f'chega nos cartazes {r}')
        q = e("() => { limpa(); zera(); G.q.quadro = { caoVelho: 2 }; da('prova', 1); eu.corpo.cunhas = 0; m.falaQuadro(true); return 1; }"); passa_fala(); ok(escolhe('Entregar a prova') and e('eu.corpo.cunhas') == 75, 'prova entregue longe paga na hora'); e('limpa()')

    def casas():
        for id, dono in (('pedraA', 'Jandira'), ('zincoA', 'Zinco')):
            e("id => { hora(11); const p = M.CASAS.find(c => c.id === id).porta; pasta(p.x, p.y + 40); }", id); foto('porta_' + id)
            r = e("() => { const c = m.interativos().find(c => c.usa === 'casaR'); if (!c) return null; const t = B.rotulo(c); m.usa(c); return [t, eu.sub]; }"); ok(r == ['Ler a placa', False], f'{id}: antes de alugar, só a placa {r}'); passa_fala()
            e("() => { eu.corpo.cunhas = 100; }"); fala(dono); ok(escolhe('Alugar uma casa'), f'{dono} aluga'); l = passa_fala(); ok(l and e('eu.corpo.cunhas') < 100 and e("id => B.minha(id)", id), f'pago {l[-1:]}')
            r = e("id => { const p = M.CASAS.find(c => c.id === id).porta; pasta(p.x, p.y + 40); const c = m.interativos().find(c => c.usa === 'casaR'); m.usa(c); roda(.5); return [eu.sub, (M.casaEm(eu.x, eu.y) || {}).id]; }", id); ok(r == [True, id], f'entra {r}'); foto('dentro_' + id)
            r = e("""id => { const s = M.CASAS.find(c => c.id === id).sala, v = []; for (const u of ['camaR', 'bauR']) { const c = m.M.coisas.find(c => c.usa === u && c.casa === id); Object.assign(eu, { x: c.x, y: c.y + 45 }); roda(.2); v.push(m.interativos().some(q => q === c)); } const c = m.M.coisas.find(c => c.usa === 'bauR' && c.casa === id); m.usa(c); v.push(m.PN.aberto); limpa(); I.guarda(G.bio.casas[id].bau, 'sal', 3); return v; }""", id); ok(all(r), f'cama e baú ao alcance {r}')
            r = e("id => { const c = m.M.coisas.find(c => c.usa === 'sair' && c.casa === id); Object.assign(eu, { x: c.x, y: c.y - 30 }); m.usa(c); roda(.3); const p = M.CASAS.find(c => c.id === id).porta, x = eu.x, y = eu.y; return [eu.sub, Math.hypot(x - p.x, y - p.y)]; }", id); ok(not r[0] and r[1] < 120, f'sai na porta {r}')
        r = e("() => { G.dia += 9; const a = B.minha('pedraA'), n = I.conta(G.bio.casas.pedraA.bau, 'sal'); return [a, n]; }"); ok(r == [False, 3], f'venceu: fecha, e o baú fica {r}')

    def save():
        r = e("""() => { G.bio.casas = { pedraA: { ate: G.dia + 5, bau: I.novaGrade(8, 6) } }; I.guarda(G.bio.casas.pedraA.bau, 'queijo', 2); G.bio.efe = { graxa: G.dia * 1440 + G.min + 300 }; const d = JSON.parse(JSON.stringify(m.dadosSave())); m.novoJogo(); const vazio = Object.keys(G.bio.casas).length; m.aplicaSave({ ...d, v: S.SAVE_V }); return [vazio, I.conta(G.bio.casas.pedraA.bau, 'queijo'), B.minha('pedraA'), B.tem('graxa')]; }"""); ok(r == [0, 2, True, True], f'vai e volta no save {r}')
        r = e("() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); delete d.bio; d.v = 29; const c = S.converte(d); m.aplicaSave(c); return [c.v, Object.keys(G.bio.casas).length]; }"); ok(r == [e('S.SAVE_V'), 0], f'save de antes abre {r}')

    def desenho():
        e("""() => { const c = document.createElement('div'); c.id = 'mostra'; c.style.cssText = 'position:fixed;inset:0;z-index:9999;background:#2a2018;display:grid;grid-template-columns:repeat(7,1fr);gap:10px;padding:20px;color:#e8d8b8;font:15px sans-serif;text-align:center'; for (const i in I.ITENS) if (I.ITENS[i].bioma) c.innerHTML += `<div><img src="${I.ICONE[i].url}" style="width:120px;height:120px;image-rendering:pixelated"><br>${I.ITENS[i].nome}</div>`; document.body.append(c); }"""); pg.screenshot(path='fotos/biomas_itens.png'); e("document.getElementById('mostra').remove()")
        for i, (x, y) in enumerate(e("m.M.terras.todas.filter(c => c.usa === 'cartazes').map(c => [c.x, c.y])")): e("([x, y]) => { hora(11); pasta(x + 90, y + 70); }", [x, y]); foto(f'cartaz{i}')
        r = e("async () => { const p = m.M.coisas; hora(12); pasta(L.vilapedra.x, L.vilapedra.y + 200); const t = performance.now(); for (let i = 0; i < 120; i++) m.passo(1 / 60); return (performance.now() - t) / 120; }"); ok(r < 4, f'a conta por quadro: {r:.2f} ms')
    for n, f in dict(lojas=lojas, preparos=preparos, servicos=servicos, casas=casas, save=save, desenho=desenho).items():
        if PARTE in ('tudo', n): f()
    ok(not erros, f'sem erros {erros[:3]}'); print('FALHAS:', falhas)
