"""O mundo que muda (v55): donos dos lugares, quem cai fica no chão, quem fugiu volta, ruínas, save v11.
Uso: python3 teste_mundo.py [porta] [lugares|gente|ruinas]  (sem a parte, roda as três). Fotos em fotos/."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else ''
falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:400]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(12):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(500)
    e("""() => { const m = __mvp; window.D = m.DON; window.L = k => m.G.donos.l[k];
      window.ir = (x, y) => { Object.assign(m.eu, { x, y, sub: false, vida: 1, caido: false, estado: 'livre', acao: null }); m.eu.need = { fome: .1, sede: .1, sono: .1 }; };
      window.dia = n => { for (let i = 0; i < n; i++) { m.G.dia++; m.G.min = 480; m.amanhecer(m.G.dia); } };
      window.pe = f => m.bandidos.filter(f).filter(b => !b.caido && !b.oculto).length;
      window.novas = l => m.gente.filter(n => n.terra && n.terra.lugar === l && !n.oculto).map(n => n.nome);
      window.vis = l => m.M.donos.pecas.filter(c => c.lugar === l && !c.oculto).map(c => c.nome); }""")
    def foto(nome, espera=900):
        e("(() => { const m = __mvp; m.fechaMenu(); m.G.fala && m.fechaFala(); m.cam.x = m.eu.x - 640; m.cam.y = m.eu.y - 400; document.getElementById('aviso').classList.remove('on'); })()")
        pg.wait_for_timeout(espera); pg.screenshot(path=f'fotos/{nome}.png')
    e('__mvp.mudaZoom(-1); __mvp.mudaZoom(-1)')
    A = e('__mvp.LUGAR.acampamento')
    if PARTE in ('', 'lugares'):
        ok(e('__mvp.SAVE.SAVE_V') == 35 and e("L('acampamento').dono") == 'brasa', 'começa com o Brasa no acampamento')
        ok(e("vis('acampamento')") == ['bandeira_bando', 'barricada'] and e("pe(b => b.papel && !['quartel', 'arca', 'serra'].includes(b.grupo))") == 0, 'só a bandeira do bando à vista, ninguém novo de pé')
        e(f"ir({A['x']} - 420, {A['y']} + 40)"); e("__mvp.eu.furtivo = 99; __mvp.eu.ifr = 99"); foto('v55_brasa')
        # quem cai, cai
        e("__mvp.derruba(__mvp.bandidos[3], __mvp.eu)")
        ok(e("L('acampamento').dono") == 'vazio' and e('__mvp.G.donos.brasaCaiu') > 0, 'o Brasa cai e o acampamento fica sem dono')
        ok(e("vis('acampamento')").count('bandeira_bando') == 1, 'nada some na frente do jogador')
        e("ir(3000, 9000); D.passo(2)"); ok(not e('__mvp.bandidos[3].oculto') and not e("__mvp.G.noChao.some(c => c.it && c.it.lend === 'brasaViva')"), 'no mesmo dia, dá para sair e voltar para revistar o Brasa')
        e("ir(3000, 9000); __mvp.passo(1/60); dia(1)")
        ok(e('__mvp.bandidos[3].oculto') and e('pe(b => b.n < 4)') == 0, 'no outro dia, nem o Brasa nem o bando estão de pé')
        ok(e("__mvp.G.noChao.some(c => c.it && c.it.lend === 'brasaViva')"), 'a maça lendária ficou na areia para quem quiser')
        ok(e("vis('acampamento')") == [] and e('__mvp.M.fogueira.fogo') is False, 'bandeira e fogo sumiram'); 
        ok(e("(() => { __mvp.G.min = 700; const n = []; for (let i = 0; i < 40; i++) n.push(D.boato()); return n.some(x => x && /apagou/.test(x[0])); })()"), 'o bar comenta o fogo apagado')
        ok(not e("(() => { const c = __mvp.novoContrato; for (let i = 0; i < 60; i++) if (c().tipo === 'caca') return true; return false; })()"), 'sem bando, o mural não pede para caçar bandido')
        # cada dono
        for g, gente_, peca in [('ferrugem', 2, 'bandeira_ferrugem'), ('moradores', 3, 'bandeira_moradores'), ('bando', 0, 'bandeira_bando')]:
            e(f"ir(3000, 9000); D.toma('acampamento', 'vazio'); D.toma('acampamento', '{g}'); D.arruma()")
            ok(len(e("novas('acampamento')")) == gente_ and peca in e("vis('acampamento')") and e('__mvp.M.fogueira.fogo') is True, f"{g}: {e('novas(`acampamento`)')} e {e('vis(`acampamento`)')}")
            ok(e('pe(b => b.n < 3)') == (3 if g == 'bando' else 0), f'{g}: bandidos de pé só com o bando')
            e(f"ir({A['x']} - 60, {A['y']} + 260); __mvp.eu.furtivo = 99; __mvp.eu.ifr = 99; __mvp.G.min = 960"); foto('v55_' + g)
        ok(e("D.herdeiro.oculto === false && D.herdeiro.nome.length > 2 && !__mvp.G.donos.l.acampamento.sabe === false"), 'o herdeiro tem nome: ' + e('D.herdeiro.nome'))
        n0 = e('__mvp.G.donos.nome'); e("__mvp.derruba(D.herdeiro, __mvp.eu)"); e("ir(3000, 9000); dia(1)")
        ok(e('__mvp.G.donos.nome') == n0 + 1 and e('D.herdeiro.oculto'), 'o herdeiro cai e não volta; o próximo é outra pessoa')
        ok(e("(() => { __mvp.G.donos.nome = 5; return D.peso('bando'); })()") == 0, 'acabaram os nomes, acabou o bando'); e('__mvp.G.donos.nome = 1')
        # conversa com a Nair
        e("D.toma('acampamento','vazio'); D.toma('acampamento', 'moradores'); D.arruma()"); e(f"ir({A['x']} + 70, {A['y']} + 130)")
        e("__mvp.eu.corpo.cunhas = 10; D.fala(D.civis[0])"); ok(e('!!__mvp.G.fala'), 'a Nair conversa')
        for _ in range(9):
            pg.keyboard.press('Enter'); pg.wait_for_timeout(160)
        ok(e('__mvp.eu.corpo.cunhas') == 8, 'a sopa custa duas cunhas')
        for _ in range(4): pg.keyboard.press('Escape'); pg.wait_for_timeout(120)
        e("__mvp.G.fala && __mvp.fechaFala && __mvp.fechaFala()")
        # túneis
        e("ir(3000, 9000); __mvp.derruba(__mvp.bandidos.find(b => b.boss === 'capataz'), __mvp.eu); __mvp.G.q.capataz = 2; __mvp.G.q.escamados = 2; dia(1)")
        ok(e("L('tuneis').dono") == 'vazio' and e("pe(b => b.grupo === 'correntes')") == 0, 'sem o Capataz, os túneis ficam vazios')
        e("D.toma('tuneis', 'correntes2'); D.arruma()"); ok(e("pe(b => b.grupo === 'correntes')") == 4 and e("__mvp.bandidos.find(b => b.boss === 'capataz').oculto"), 'as Correntes tentam voltar, sem o Capataz')
        e("for (const b of __mvp.bandidos) if (b.grupo === 'correntes' && !b.oculto) __mvp.derruba(b, __mvp.eu)"); ok(e("L('tuneis').dono") == 'vazio', 'e podem ser tiradas de novo')
        e("dia(1); D.toma('tuneis', 'moradores'); D.arruma()"); ok(e("novas('tuneis')") == ['Dalva do Lampião'], 'a gente solta fica na boca dos túneis')
        e("ir(29000, 12480); __mvp.eu.furtivo = 99"); foto('v55_tuneis')
        # raspagem
        e("ir(3000, 9000); __mvp.G.fendas.canta = __mvp.G.dia; dia(5)")
        ok(e("L('raspagem').dono") == 'fendas' and e("novas('raspagem')") == ['Jari'] and len(e("D.extra('fendas')")) == 5, 'a Raspagem é dos Filhos do Sal e a loja das Fendas cresce')
        # encruzilhada
        e("D.toma('encruzilhada', 'ferrugem'); D.arruma(); ir(10640, 3750); __mvp.eu.furtivo = 99; __mvp.G.min = 700"); ok(len(e("novas('encruzilhada')")) == 2, 'piquete da Ferrugem na encruzilhada'); foto('v55_piquete')
    if PARTE in ('', 'gente'):
        # quem fugiu volta
        e("__mvp.G.donos.brasaCaiu || (ir(3000, 9000), __mvp.derruba(__mvp.bandidos[3], __mvp.eu), dia(1), D.toma('acampamento', 'moradores'), D.arruma())")
        lim = "(() => { const m = __mvp; for (const b of m.bandidos) if (!b.caido) b.ia = 'ronda'; m.G.min = 700; m.G.torm = 0; m.G.tormenta = null; const p = m.lugarAberto ? m.lugarAberto() : null; ir(14000, 11000); })()"
        e("window.Rv = __mvp.RIV"); e(lim); e("__mvp.G.riv.l = []; Rv.fugido('sabre', 'raiva', 1); for (let i = 0; i < 300 && !__mvp.G.riv.visita; i++) Rv.visita(true)")
        ok(e("!Rv.marcado.oculto && !Rv.comparsas[0].oculto"), 'quem fugiu com raiva volta com gente')
        e("__mvp.eu.furtivo = 0; for (let i = 0; i < 60 * 12 && Rv.marcado.ia !== 'luta'; i++) { __mvp.eu.vida = 1; __mvp.eu.ifr = 1; __mvp.passo(1/60); }")
        ok(e("Rv.marcado.ia") == 'luta', 'ele vem até você e parte para a briga')
        e("(() => { const m = __mvp; Object.assign(Rv.marcado, { x: m.eu.x + 90, y: m.eu.y + 10, dir: 0, ang: 0 }); m.eu.ifr = 99; })()"); foto('v55_riscado')
        e("__mvp.derruba(Rv.marcado, __mvp.eu)"); ok(e("__mvp.G.riv.l.length === 1 && Rv.marcado.morreuT === null"), 'derrubado, ele só apaga'); e("__mvp.CAT.acaba(Rv.marcado)"); ok(e("__mvp.G.riv.l.length === 0"), 'morto de propósito, não volta mais')
        e("for (const b of Rv.trio) D.sai(b); __mvp.G.riv.visita = null"); e(lim); e("Rv.fugido('sabre', 'grato', 1); for (let i = 0; i < 300 && !__mvp.G.riv.visita; i++) Rv.visita(true)")
        ok(e("!D.poupado.oculto"), 'quem você poupou pode voltar para agradecer'); c0 = e('__mvp.eu.corpo.cunhas')
        e("(() => { ir(D.poupado.x - 70, D.poupado.y + 20); D.fala(D.poupado); })()")
        for _ in range(8): pg.keyboard.press('Enter'); pg.wait_for_timeout(160)
        ok(e('__mvp.eu.corpo.cunhas') == c0 + 6, 'e deixa um presente'); foto('v55_grato')
        for _ in range(3): pg.keyboard.press('Escape'); pg.wait_for_timeout(120)
        # save
        a = e("JSON.stringify([__mvp.G.donos.l, __mvp.G.donos.nome, novas('acampamento')])"); e("__mvp.aplicaSave(JSON.parse(JSON.stringify({ ...__mvp.dadosSave(), v: 11 })))")
        ok(e("JSON.stringify([__mvp.G.donos.l, __mvp.G.donos.nome, novas('acampamento')])") == a, 'salvar e carregar guarda os donos')
        ok(e("pe(b => b.n < 4)") == 0 and e("__mvp.bandidos[3].oculto"), 'o Brasa continua caído ao carregar')
        r = e("""async () => { const S = await import('./salvar.js?v=56'), d = JSON.parse(JSON.stringify(__mvp.dadosSave())); const f = (q, b) => { const x = JSON.parse(JSON.stringify(d)); delete x.donos; x.v = 10; x.q = q; x.fendas = { conf: 0 }; x.bandidos = x.bandidos.slice(0, -6); x.bandidos[3].caido = b; return S.converte(x); };
          const a = f({ chefe: 3 }, false), b = f({ chefe: 1 }, false); __mvp.aplicaSave(a); const v = [a.v, a.donos.l.acampamento.dono, b.donos.l.acampamento.dono, __mvp.bandidos[3].oculto, pe(x => x.papel && !['quartel', 'arca', 'serra'].includes(x.grupo))]; __mvp.aplicaSave(b); return [...v, __mvp.bandidos[3].caido]; }""")
        ok(r == [35, 'vazio', 'brasa', True, 0, False], f'save antigo convertido {r}')
    if PARTE in ('', 'ruinas'):
        # ruínas
        R = e('__mvp.M.donos.ruinas'); ok(len(R) == 5, 'cinco ruínas no vazio')
        for x in R:
            e(f"ir({x['x']}, {x['y']} + 130)"); e("__mvp.G.min = 990; __mvp.G.torm = 0"); foto('v55_' + x['nome'])
            d = e(f"Math.min(...Object.values(__mvp.LUGAR).map(l => Math.hypot(l.x - {x['x']}, l.y - {x['y']})))"); ok(d > 1500, f"{x['nome']} em {x['x']},{x['y']} longe de tudo ({d:.0f})")
        # o equilíbrio: vinte mundos de 150 dias, sem o jogador por perto
        r = e("""() => { const m = __mvp, tot = {}, trocas = [], fim = []; ir(3000, 9000);
          const deixa = m.G.carcacas;
          for (let w = 0; w < 14; w++) { D.comeca(); m.G.carcacas = []; m.G.dia = 3; m.G.q.capataz = 2; m.G.q.escamados = w % 2 ? 2 : 0; m.G.rep.ferrugem = w % 3 ? 0.2 : -0.2; m.G.rep.moradores = w % 4 ? 0.2 : 0; D.caiu(m.bandidos[3], m.eu); let t = 0, a = '';
            for (let d = 0; d < 150; d++) { m.G.dia++; D.dia(); const x = JSON.stringify(Object.values(m.G.donos.l).map(l => l.dono)); if (x !== a) { t++; a = x; } const o = L('acampamento').dono; tot[o] = (tot[o] || 0) + 1; }
            trocas.push(t); fim.push(L('acampamento').dono); }
          return { tot, trocas, fim }; }""")
        s = sum(r['tot'].values()); ok(max(r['tot'].values()) / s < 0.62 and len(r['tot']) >= 4, f"ninguém engole o mapa: { {k: round(v / s, 2) for k, v in r['tot'].items()} }")
        ok(all(3 <= t <= 60 for t in r['trocas']), f"mudanças em 150 dias: {r['trocas']}")
    ok(not erros, f'zero erros no console {erros[:3]}')
print('FALHAS', falhas); sys.exit(bool(falhas))
