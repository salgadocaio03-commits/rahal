"""A Arca e a Baía Seca (v60): os jeitos de entrar, a fonte, a aparência, as casas, a pancada na nuca, o carro da água, a multa
e o save.   Uso: python3 teste_arca.py [porta]. Fotos em fotos/arca_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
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
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.T = await import('./terras.js?' + V); window.S = await import('./salvar.js?' + V);
      window.A = T.LUGARES_NOVOS.arca; window.D = T.LUGARES_NOVOS.debaixo; window.C = m.ARC; window.AR = await import('./arca.js?' + V); m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .5 }; m.cam.x = m.eu.x - 640; m.cam.y = m.eu.y - 360; };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = .1; m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.eu.corpo.eq.arma2 = null; m.eu.corpo.cunhas = 0; m.eu.corpo.eq.tronco = I.novoItem('tunica'); m.eu.corpo.eq.pes = I.novoItem('botas'); m.eu.corpo.eq.pernas = I.novoItem('calca'); m.G.rep.imperio = 0; m.G.rep.moradores = 0; m.eu.raca = 'humano'; C.praca.forEach(b => { b.caido = b.oculto = false; }); C.comeca(null); };
      window.hora = h => { m.G.min = h * 60; };
      window.portao = () => m.interativos().find(c => c.usa === 'portao'); }""")
    def foto(n): e('() => { __mvp.G.min -= .5; roda(.5); __mvp.desenha(); }'); pg.wait_for_timeout(500); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/arca_{n}.png')
    def passa_fala():   # lê tudo e segue para o que vem depois da conversa
        l = []
        for _ in range(4):
            f = e('() => { const f = __mvp.G.fala; if (!f) return null; __mvp.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    op = lambda: e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = __mvp.G.menu && __mvp.G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; __mvp.fechaMenu(); o.f(); return true; }", t)
    def usa(q): return e("q => { const c = __mvp.interativos().find(q === 'gente' ? () => false : c => (c.usa === q || c.id === q) && Math.hypot(c.x - __mvp.eu.x, c.y - __mvp.eu.y) < 400); if (!c) return false; __mvp.usa(c); return true; }", q)

    dentro = lambda: e('C.noArca()')
    fala = lambda q: e("q => { const c = C.povo.find(c => c.id === q); limpa(); C.fala(c); }", q)
    tem = lambda i: e("i => I.conta(__mvp.eu.corpo.grade, i)", i)
    fora = "pasta(A.x, A.y + 150); roda(.2);"

    # ---------- o portão ----------
    e("() => { zera(); hora(11); " + fora + " }"); foto('portao'); usa('portao'); l = passa_fala(); ok(not dentro() and l, f'sem passe não entra: {l}')
    ok(any('quanto custa' in o for o in op()), 'mas dá para perguntar o preço'); escolhe('quanto custa'); passa_fala(); ok(not escolhe('Pagar'), 'sem dinheiro não compra')
    e("() => { zera(); __mvp.eu.corpo.cunhas = 700; " + fora + " }"); usa('portao'); passa_fala(); escolhe('quanto custa'); passa_fala(); ok(escolhe('Pagar'), 'compra o passe'); l = passa_fala()
    ok(dentro() and tem('passe') == 1 and e('__mvp.eu.corpo.cunhas') == 100, f'com o passe de verdade, entra: {l}'); e('roda(1)'); foto('entrada')
    ok(e('C.direito() && !C.alarme()'), 'ninguém incomoda quem tem passe'); e('() => { pasta(A.x, A.y - 130); }'); usa('portao'); ok(not dentro(), 'e o portão abre para sair')
    e("() => { hora(23); " + fora + " }"); usa('portao'); passa_fala(); ok(dentro(), 'o passe vale de noite')
    e("() => { zera(); hora(11); __mvp.eu.raca = 'casco'; " + fora + " }"); usa('portao'); passa_fala(); escolhe('quanto custa'); l = passa_fala(); ok('novecentas' in ' '.join(l), f'para um Casco é mais caro: {l}')
    e("() => { zera(); hora(11); __mvp.G.rep.imperio = .6; " + fora + " }"); usa('portao'); passa_fala(); ok(dentro(), 'amigo do Império entra')
    # passe falso
    e("() => { zera(); hora(11); __mvp.eu.corpo.cunhas = 200; __mvp.G.conversa.zinco = 0; }"); ok(e('!C.passeFalso(() => {})'), 'o Zinco não oferece passe a estranhos'); ok(e("(() => { __mvp.G.conversa.zinco = 3; const o = C.passeFalso(() => {}); if (!o || o.off) return false; o.f(); return true; })()"), 'depois que confia, oferece'); l = passa_fala(); ok(tem('passeF') == 1, f'o passe falso está na mochila: {l}')
    e("() => { hora(23); " + fora + " }"); usa('portao'); passa_fala(); ok(not dentro(), 'de noite o falso não passa'); e("() => { hora(11); " + fora + " }"); usa('portao'); passa_fala(); ok(dentro(), 'de dia passa')
    e("() => { __mvp.G.dia += 4; " + fora + " }"); usa('portao'); l = passa_fala(); ok(not dentro() and tem('passeF') == 0 and e('__mvp.G.arca.bravo >= __mvp.G.dia'), f'quatro dias depois a tinta sai: {l}'); e('() => { __mvp.G.dia -= 4; }')
    # manto
    e("() => { zera(); hora(15); __mvp.eu.corpo.eq.tronco = I.novoItem('mantoB'); __mvp.eu.corpo.eq.cabeca = I.novoItem('veuB'); " + fora + " }"); foto('manto'); usa('portao'); l = passa_fala(); ok(dentro(), f'de manto branco, entra: {l}')
    for t, ex, pal in [('com sangue', '__mvp.eu.sangra = .3;', 'sangue'), ('com duas armas', "__mvp.eu.corpo.eq.arma1 = I.novoItem('faca'); __mvp.eu.corpo.eq.arma2 = I.novoItem('espada');", 'armas'), ('Escamado sem véu', "__mvp.eu.raca = 'escamado'; __mvp.eu.corpo.eq.cabeca = null;", 'rosto')]:
        e("() => { zera(); hora(15); __mvp.eu.corpo.eq.tronco = I.novoItem('mantoB'); __mvp.eu.corpo.eq.cabeca = I.novoItem('veuB'); " + fora + ex + " }"); usa('portao'); l = passa_fala(); ok(not dentro() and pal in ' '.join(l), f'manto {t}: volta ({l[0] if l else ""})')
    e("() => { zera(); hora(15); __mvp.eu.raca = 'escamado'; __mvp.eu.corpo.eq.tronco = I.novoItem('mantoB'); __mvp.eu.corpo.eq.cabeca = I.novoItem('veuB'); " + fora + " }"); usa('portao'); passa_fala(); ok(dentro(), 'Escamado de véu passa')
    e("() => { zera(); __mvp.eu.corpo.eq.cabeca = I.novoItem('elmoD'); " + fora + " }"); usa('portao'); l = passa_fala(); ok(not dentro(), f'de elmo dourado, não: {l}')

    # ---------- a praça ----------
    com_passe = "zera(); I.guarda(__mvp.eu.corpo.grade, 'passe', 1); __mvp.eu.corpo.cunhas = 300;"
    e("() => { " + com_passe + " hora(12); pasta(A.x + 60, A.y - 560); roda(2); }"); foto('fonte'); e('() => pasta(A.x, A.y - 1290)'); foto('naves'); usa('escadaria'); l = passa_fala(); ok(bool(l) and dentro(), f'a escadaria não sobe: {l}')
    e('() => pasta(A.x - 1057, A.y - 940)'); foto('jardim'); e('() => { hora(23); pasta(A.x + 100, A.y - 1240); }'); foto('noite'); e('() => { hora(12); }')
    e('() => { pasta(A.x + 320, A.y - 760); }'); usa('fonteA'); l = passa_fala(); ok('olhar' in ' '.join(l), f'primeira vez na fonte: aviso {l}'); usa('fonteA'); ok(e("(C.alarme() || {}).est") == 'briga', 'na segunda, briga')
    e("() => { " + com_passe + " hora(2); C.praca.forEach(b => { b.caido = true; b.oculto = true; }); pasta(A.x, A.y - 640); __mvp.eu.need.sede = .8; }"); usa('fonteA'); ok(e("__mvp.eu.estado") == 'bebe' and not e('C.alarme()'), 'sem ninguém vendo, bebe da fonte')
    # aparência
    e("() => { " + com_passe + " hora(12); __mvp.eu.corpo.eq.tronco = null; __mvp.eu.corpo.eq.pes = null; pasta(A.x - 200, A.y - 320); }"); ok(e('C.malvisto()'), 'sem camisa e descalço: malvisto'); d0 = e('Math.min(...C.praca.map(b => Math.hypot(b.x - __mvp.eu.x, b.y - __mvp.eu.y)))'); e('() => { __mvp.eu.x -= 300; roda(5); }')
    d = e('Math.min(...C.praca.map(b => Math.hypot(b.x - __mvp.eu.x, b.y - __mvp.eu.y)))'); ok(d < 240 and not e('C.alarme()'), f'um guarda anda atrás, sem brigar (a {d:.0f} px)'); foto('seguido')
    p1 = e("() => { __mvp.abreLoja('perolino'); const m = __mvp.G.lojas.perolino.mul; limpa(); return m; }"); e("() => { __mvp.G.arca.banho = __mvp.G.dia; }"); p2 = e("() => { __mvp.abreLoja('perolino'); const m = __mvp.G.lojas.perolino.mul; limpa(); return m; }"); ok(p1 > p2 * 1.4 and not e('C.malvisto()'), f'malvestido paga mais, o banho resolve ({p1:.2f} e {p2:.2f})')
    # intruso
    e("() => { zera(); hora(12); pasta(A.x, A.y - 420); roda(1); }"); ok(e("(C.alarme() || {}).est") == 'aviso', 'sem direito de estar ali: aviso'); e('roda(12)'); ok(e("(C.alarme() || {}).est") == 'briga' and e('C.praca.some(b => b.irritado)'), 'não saiu: briga'); foto('briga')
    e("() => { pasta(A.x, A.y + 300); roda(1); }"); ok(not e('C.alarme()') and not e('C.praca.some(b => b.irritado)'), 'saiu: param')

    # ---------- as casas ----------
    for c, quem in [('galeria', 'perolino'), ('cura', 'alva'), ('banhos', None)]:
        e("c => { " + com_passe + " hora(12); const q = __mvp.CASAS ? 0 : 0; const p = T.montaTerras ? 0 : 0; }", c)
        q = {'galeria': (-1010, -375), 'cura': (1020, -375), 'banhos': (1090, -1105)}[c]
        e("([x, y]) => { pasta(A.x + x, A.y + y + 60); }", q); 
        if c != 'cura': foto('fora_' + c)
        u = e("c => { const o = __mvp.interativos().find(o => o.usa === 'entrar' && o.casa === c); if (!o) return false; __mvp.usa(o); return true; }", c); pg.wait_for_timeout(200); e('roda(1.5)'); ok(u and e('C.naCasa()') and e('__mvp.eu.sub'), f'entra: {c}'); e('() => { __mvp.cam.x = __mvp.eu.x - 640; __mvp.cam.y = __mvp.eu.y - 420; }'); foto('casa_' + c)
        if quem: fala(quem); l = passa_fala(); ok(len(op()) > 2, f'{quem}: {l[:1]} {op()}'); e('limpa()')
        if c == 'cura':
            e('() => { __mvp.eu.vida = .4; __mvp.eu.sangra = .4; __mvp.eu.ferida.pernas = .8; }'); fala('alva'); passa_fala(); ok(escolhe('tratar tudo'), 'a Doutora trata'); ok(e('__mvp.eu.vida === 1 && !__mvp.eu.sangra && !__mvp.eu.ferida.pernas'), 'e cura tudo'); passa_fala()
        if c == 'banhos':
            usa('banho'); passa_fala(); ok(escolhe('Deixar') and e('C.cheiroso()'), 'o banho tira o mundo da pele')
        if c == 'galeria':
            v = e("() => { __mvp.abreLoja('perolino'); return document.getElementById('painel').classList.contains('on'); }"); ok(v, 'a Galeria abre'); pg.wait_for_timeout(200); pg.screenshot(path='fotos/arca_loja.png'); e('limpa()')
        s = e("c => { const o = __mvp.interativos().find(o => o.usa === 'sair' && o.casa === c); if (!o) return false; __mvp.usa(o); return true; }", c); pg.wait_for_timeout(200); e('roda(1.5)'); ok(s and dentro(), f'e sai: {c}')

    # ---------- a pancada na nuca ----------
    e("() => { zera(); hora(12); const c = C.celso; Object.assign(c, { oculto: false, caido: false, x: A.x + 1500, y: A.y + 360, alvo: null, espera: 99, ang: 0, dir: 0 }); pasta(c.x, c.y - 50, { agachado: true }); }")
    ok(e("__mvp.interativos().some(c => c.usa === 'nuca')"), 'por trás e agachado, aparece'); e('() => { __mvp.eu.agachado = false; }'); ok(not e("__mvp.interativos().some(c => c.usa === 'nuca')"), 'em pé não'); e('() => { __mvp.eu.agachado = true; __mvp.eu.y += 100; }'); ok(not e("__mvp.interativos().some(c => c.usa === 'nuca')"), 'de frente não')
    e("() => { __mvp.eu.y -= 100; const l = C.leocadia; l.x0 = [l.x, l.y]; l.x = C.celso.x + 100; l.y = C.celso.y; l.oculto = false; }"); usa('nuca'); ok(not e('C.celso.caido'), 'com gente olhando, não dá'); e('() => { [C.leocadia.x, C.leocadia.y] = C.leocadia.x0; }'); usa('nuca')
    ok(e('C.celso.caido') and tem('mantoB') == 1, 'sozinho, cai, e o manto é seu'); e('roda(1)'); foto('nuca'); e("() => { pasta(A.x, A.y + 2500); roda(2); }"); ok(e('C.celso.oculto && !C.celso.caido'), 'longe dos olhos, acorda e some por uns dias')
    r = e("() => { zera(); const c = C.cobrador(); __mvp.G.dia = 5; hora(11.9); Object.assign(c, { oculto: false, caido: false, volta: false, indo: null }); const p0 = [c.x, c.y]; pasta(c.x - 700, c.y - 100, { agachado: true }); roda(75); return [p0, [c.x, c.y], __mvp.G.min / 60, c.oculto]; }"); d = ((r[0][0]-r[1][0])**2 + (r[0][1]-r[1][1])**2) ** .5; ok(d > 250 and not r[3], f'ao meio-dia o Cobrador sai para comer ({d:.0f} px)')

    # ---------- o carro da água ----------
    e("() => { zera(); hora(9); pasta(A.x + 5000, A.y + 4000); roda(.5); }"); ok(e('C.carro.oculto'), 'às nove não há carro'); e("() => { hora(11); roda(.5); }"); ok(not e('C.carro.oculto') and not e('C.cota.oculto') and e('C.escolta.every(b => !b.caido && !b.oculto)'), 'às onze, carro, Cota e dois guardas')
    e("() => { pasta(AR.CARRO.x - 60, AR.CARRO.y + 230); __mvp.eu.corpo.cunhas = 60; roda(15); }"); foto('carro'); ok(e('C.fila.every(c => Math.hypot(c.x - AR.CARRO.x, c.y - AR.CARRO.y) < 300)'), 'e a fila ' + str(e('C.fila.map(c => [c.id, c.oculto, Math.round(c.x - AR.CARRO.x), Math.round(c.y - AR.CARRO.y)])')))
    e('() => { __mvp.eu.need.sede = .7; }'); fala('cota'); l = passa_fala(); o = op(); ok(len(o) >= 4, f'Cota: {l} {o}'); ok(escolhe('fila toda') and e('__mvp.G.rep.moradores') > .05, 'pagar pela fila melhora a fama'); passa_fala()
    fala('cota'); passa_fala(); escolhe('torneira'); ok(e('C.escolta.every(b => b.irritado)'), 'pôr a mão na torneira: os guardas vêm'); e("() => { C.escolta.forEach(b => { b.caido = true; }); C.caiu(C.escolta[0], __mvp.eu); roda(1); }"); ok(e("C.carro.usa") == 'carroA' and e('__mvp.G.arca.carro.volta - __mvp.G.dia') == 4, 'sem guardas, a água corre de graça'); foto('agua'); usa('carroA'); ok(e("__mvp.eu.estado") == 'bebe', 'e você bebe')
    fala('lata'); l = passa_fala(); ok(bool(l), f'Lata: {l}'); e("() => { limpa(); __mvp.G.dia += 1; hora(12); pasta(A.x + 5000, A.y + 4000); roda(1); }"); ok(e('C.carro.oculto && C.seca()'), 'no dia seguinte não vem carro'); e("() => { __mvp.G.dia += 3; roda(1); }"); ok(e('!C.carro.oculto && !C.seca()'), 'três dias depois volta')
    e("() => { zera(); hora(18); pasta(D.x - 60, D.y + 100); roda(1); }"); foto('zinco')

    # ---------- derrubado lá dentro ----------
    e("() => { zera(); hora(12); I.guarda(__mvp.eu.corpo.grade, 'passe', 1); __mvp.eu.corpo.eq.tronco = I.novoItem('mantoB'); __mvp.eu.corpo.cunhas = 100; pasta(A.x + 200, A.y - 900); }"); t = e('C.noChao()')
    ok(tem('passe') == 0 and e('__mvp.eu.corpo.eq.tronco') is None and e('__mvp.eu.corpo.cunhas') == 70 and e('Math.hypot(__mvp.eu.x - D.x, __mvp.eu.y - D.y) < 700'), f'multa: {t}')
    r = e("""() => { zera(); hora(12); I.guarda(__mvp.eu.corpo.grade, 'passe', 1); __mvp.eu.corpo.cunhas = 100; pasta(A.x + 380, A.y - 800); C.bateu(C.praca[3]); __mvp.eu.vida = .02; let t = 0; while (!__mvp.G.evento && t < 60) { roda(.5); t += .5; } const ev = __mvp.G.evento && __mvp.G.evento.por; for (let i = 0; i < 40 && __mvp.G.evento; i++) roda(.5); return [ev, t, tem = I.conta(__mvp.eu.corpo.grade, 'passe'), C.noArca(), __mvp.eu.caido]; }""")
    ok(r[0] == 'arca' and r[2] == 0 and not r[3] and not r[4], f'na luta de verdade, também {r}'); foto('acorda')

    # ---------- o resto do lado de fora ----------
    e("() => { zera(); hora(12); const c = C.marola; pasta(c.x - 60, c.y + 120); }"); foto('porto'); fala('marola'); passa_fala(); ok(escolhe('Negociar'), 'a Marola negocia'); e('limpa()')
    e("() => { zera(); const c = C.quilha; pasta(c.x - 60, c.y + 60); __mvp.eu.corpo.cunhas = 9; }"); foto('almirante'); fala('quilha'); passa_fala(); ok(any('rede' in o for o in op()), 'o Quilha aluga a rede'); e('limpa()')
    e("() => { zera(); hora(20); roda(1); }"); ok(e('Math.hypot(C.jacinta.x - D.x, C.jacinta.y - D.y) < 800'), 'de noite a Jacinta está na rua de zinco')
    for q in ('jacinta', 'leocadia', 'celso', 'chapa', 'tampa'): fala(q); l = passa_fala(); ok(bool(l), f'{q}: {l[:2]}'); e('limpa()')

    # ---------- save ----------
    ok(e("(() => { const d = S.MIGRA[14]({ v: 14 }); return d.v === 15 && d.arca === null && S.SAVE_V === 36; })()"), 'save antigo converte')
    r = e("() => { __mvp.G.arca.banho = 7; __mvp.G.arca.tinta = 9; const d = JSON.parse(JSON.stringify(__mvp.dadosSave ? __mvp.dadosSave() : { arca: __mvp.G.arca })); C.comeca(null); const z = __mvp.G.arca.banho; C.comeca(d.arca); return [z, __mvp.G.arca.banho, __mvp.G.arca.tinta]; }"); ok(r == [0, 7, 9], f'guarda e carrega {r}')
    ok(e("(() => { for (const x of [{}, { carro: 3 }, { sem: null }, null]) { C.comeca(x); roda(1); } return true; })()"), 'save estragado não quebra')
    ok(not erros, f'sem erros no console {erros[:4]}'); print('falhas:', falhas); b.close(); sys.exit(falhas > 0)
