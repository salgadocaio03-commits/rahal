"""O dinheiro (v57): preços, caixa das lojas, cofre, caravana, banca, empréstimo, remendo, boato pago e save.
Uso: python3 teste_dinheiro.py [porta]. Fotos em fotos/din_*.png."""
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
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.S = await import('./salvar.js?' + V); m.G.min = 660;
      window.limpa = () => { m.G.fala = null; m.fechaMenu(); };
      window.poe = n => { m.eu.corpo.cunhas = n; };
      window.vai = id => { limpa(); const c = m.gente.find(g => g.id === id); Object.assign(m.eu, { x: c.x, y: c.y + 60, sub: !!c.sub, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0 }); m.eu.need = { fome: .1, sede: .1, sono: .1 }; }; }""")
    def fala(q):   # conversa de verdade, na tecla, até abrir as opções
        e("q => vai(q)", q); pg.wait_for_timeout(900); pg.keyboard.press('e'); pg.wait_for_timeout(250)
        return ate_menu()
    def ate_menu():
        for _ in range(14):
            if e('!!__mvp.G.menu'): break
            pg.keyboard.press('e'); pg.wait_for_timeout(180)
        return e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t):   # desce até a opção que contém o texto e aperta Enter
        l = e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []'); i = next((i for i, x in enumerate(l) if t in x), -1)
        if i < 0: return False
        for _ in range(40):
            if e('__mvp.G.menu.sel') == i: break
            pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(70)
        pg.wait_for_timeout(250); pg.keyboard.press('Enter'); pg.wait_for_timeout(350); return True
    cun = lambda: e('__mvp.eu.corpo.cunhas'); foto = lambda n: pg.screenshot(path=f'fotos/din_{n}.png')
    # preços
    r = e("() => { const v = k => [I.ITENS[k].val, I.precoVendaIt(I.novoItem(k))]; return { espada: v('espada'), placas: v('placas'), sal: v('sal'), ferro: v('ferro'), pao: v('pao') }; }")
    ok(r['espada'][0] >= 60 and r['espada'][1] <= r['espada'][0] * .25 and r['pao'][0] < 6, f'arma cara e loja paga pouco pelo usado {r}')
    # o caixa: conta, não se enche na hora, volta aos poucos, e a caravana ajuda
    r = e("() => { const m = __mvp, D = m.DIN, l = m.G.lojas.bento, a = l.cunhas; l.cunhas = 0; D.dia(); const b = m.G.din.caixa.bento; l.cunhas = b; D.dia(); D.dia(); const c = m.G.din.caixa.bento; l.cunhas = 0; D.caravana(['bento']); return [a, b, c, l.cunhas]; }")
    ok(0 < r[1] < r[0] and r[2] > r[1] and r[3] > 0, f'caixa do Bento: cheio, dia seguinte, dias depois, caravana {r}')
    # cofre
    op = fala('odete'); foto('odete'); e('poe(200)'); ok(any('Cofre' in o for o in op) and any('caravana' in o for o in op), f'Odete {op}')
    escolhe('Cofre'); foto('cofre'); escolhe('Voltar') if not e("__mvp.G.menu.opcoes.some(o => o.txt.includes('Guardar tudo'))") else None
    if not e("__mvp.G.menu.opcoes.some(o => o.txt.includes('Guardar tudo'))"): fala('odete'); escolhe('Cofre')
    escolhe('Guardar tudo'); ok(cun() == 0 and e('__mvp.G.din.cofre') == 190, f"guardou 200, ficou {e('__mvp.G.din.cofre')} no cofre"); escolhe('Tirar tudo'); ok(cun() == 190 and e('__mvp.G.din.cofre') == 0, 'tirou tudo')
    # caravana
    e('poe(130)'); fala('odete'); escolhe('Pôr cunhas'); escolhe('Mestre Ubaldo'); escolhe('Pôr 120'); ok(cun() == 10 and e('__mvp.G.din.aposta.oeste.q') == 120, 'pôs 120 na caravana do Ubaldo')
    e("() => { limpa(); const m = __mvp; m.G.din.aposta.oeste.t -= 2000; m.DIN.chegou('oeste'); }"); fala('odete'); escolhe('Receber a sua parte'); ok(cun() == 148, f'recebeu a parte: {cun()}')
    e("() => { limpa(); poe(100); __mvp.G.din.aposta.sal = { q: 40, t: 0 }; __mvp.DIN.perdeu('sal'); }"); op = fala('odete'); ok(any('Perguntar da caravana' in o for o in op) and not e('__mvp.G.din.aposta.sal'), 'a caravana perdida leva o que estava nela')
    # banca
    e('poe(25)'); op = fala('lauro'); foto('lauro'); escolhe('Alugar uma banca'); ok(e('!!__mvp.DIN.naBanca()') and cun() == 0, f'alugou a banca {op}')
    fala('lauro'); escolhe('Arrumar a banca'); pg.wait_for_timeout(300); foto('banca'); ok(e('!!__mvp.PN.aberto'), 'a grade da banca abre'); pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    r = e("() => { const m = __mvp, B = m.G.din.banca; I.guarda(B.grade, 'sal', 8); I.guarda(B.grade, 'ferro', 6); const a = B.grade.l.reduce((s, x) => s + x.it.q, 0); m.G.dia++; m.DIN.dia(); m.G.dia++; m.DIN.dia(); return [a, B.grade.l.reduce((s, x) => s + x.it.q, 0), B.gaveta]; }")
    ok(r[1] < r[0] and r[2] > 0, f'o menino vendeu: {r}'); fala('lauro'); escolhe('Receber da banca'); ok(cun() >= r[2], f'recebeu {cun()} (pode ter vendido mais uma manhã)')
    # boato
    e('poe(40)'); op = fala('tonha'); foto('tonha'); a = e("__mvp.G.visto.reduce((s, v) => s + v, 0)"); escolhe('boato que presta'); f = e('__mvp.G.fala && __mvp.G.fala.linhas'); d = e("__mvp.G.visto.reduce((s, v) => s + v, 0)"); foto('boato'); ok(cun() == 25 and d > a, f'boato pago risca o mapa ({a} -> {d}) {f}')
    # íris
    e("() => { limpa(); poe(100); const c = __mvp.eu.corpo; c.eq.tronco = I.novoItem('placas'); c.eq.tronco.gasto = .8; }"); d0 = e("I.defesa(__mvp.eu.corpo, 'tronco')"); fala('iris'); escolhe('remendar'); foto('iris'); escolhe('Remendar'); d1 = e("I.defesa(__mvp.eu.corpo, 'tronco')")
    ok(d1 > d0 and cun() < 100, f'remendo: defesa {d0:.2f} -> {d1:.2f}, custou {100 - cun()}')
    r = e("() => { limpa(); const c = __mvp.eu.corpo; return !!c.eq.tronco; }")
    # benzedeira
    e("() => { Object.assign(__mvp.G, { tormenta: null, vesp: 0, torm: 0 }); limpa(); poe(100); const c = __mvp.gente.find(g => g.arte === 'benzedeira'); c.oculto = false; for (const g of __mvp.gente) if (g !== c && g !== __mvp.eu && Math.hypot(g.x - c.x, g.y - c.y - 50) < 9000 && (g.passante || g.cidadao)) { g.x += 9000; g.alvo = null; g.espera = 60; } Object.assign(c, { espera: 60, alvo: null }); Object.assign(__mvp.eu, { x: c.x, y: c.y + 50, sub: false, vida: .5, estado: 'livre', acao: null }); __mvp.eu.ferida.pernas = .5; }"); pg.wait_for_timeout(500); pg.keyboard.press('e'); pg.wait_for_timeout(250); op = ate_menu(); foto('benzedeira'); op or print('     diag benzedeira:', e("(() => { const m = __mvp; return JSON.stringify([m.eu.estado, m.G.min / 60, m.G.fala && m.G.fala.linhas, m.gente.filter(g => !g.oculto && Math.hypot(g.x - m.eu.x, g.y - m.eu.y) < 200).map(g => [g.nome || g.arte, Math.round(g.x - m.eu.x), Math.round(g.y - m.eu.y)])]); })()")); escolhe('Deixar ela cuidar')
    ok(e('__mvp.eu.vida === 1 && !__mvp.eu.ferida.pernas') and cun() < 100, f'benzedeira {op}, custou {100 - cun()}')
    # empréstimo e cobrança
    e('() => { limpa(); poe(0); __mvp.G.min = 1200; }'); pg.wait_for_timeout(600); op = fala('lua'); foto('lua'); escolhe('Pedir emprestado'); ate_menu(); foto('emprestimo'); escolhe('Pegar 150'); ok(cun() == 150 and e('__mvp.G.din.divida.deve') == 195, f'pegou 150 e deve 195 {op}')
    r = e("() => { const m = __mvp; limpa(); m.G.dia += 8; m.DIN.dia(); return m.G.din.divida.deve; }"); ok(r > 195, f'atrasou e cresceu: {r}')
    pos = "() => { const m = __mvp, q = m.lugarAberto ? m.lugarAberto() : { x: 27500, y: 57500 }; limpa(); m.G.min = 660; Object.assign(m.eu, { x: q.x, y: q.y, sub: false, vida: 1, estado: 'livre', acao: null }); for (let i = 0; i < 20 && !m.DIN.visita(); i++) m.DIN.vem(); return !!m.DIN.visita(); }"
    ok(e(pos), 'veio alguém cobrar')
    def espera_cobrar():
        for _ in range(80):
            if e('!!__mvp.G.fala || !!__mvp.G.menu'): return True
            e("() => { const m = __mvp, v = m.DIN.visita(); if (v && !v.falou && !m.G.fala) for (const o of v.l) if (Math.hypot(o.x - m.eu.x, o.y - m.eu.y) > 500) { o.x = m.eu.x + 420; o.y = m.eu.y; } }"); pg.wait_for_timeout(300)
        return False
    ok(espera_cobrar(), 'chegou andando e falou'); foto('cobra'); op = ate_menu(); ok(any('Dizer que vai pagar' in o for o in op), f'primeira visita {op}'); escolhe('Dizer que vai pagar'); pg.wait_for_timeout(500); ok(e('__mvp.eu.caido') is False and e('__mvp.DIN.visita().vai') == 1, 'foi embora sem briga')
    r = e("() => { const m = __mvp, v = m.DIN.visita(); for (const o of v.l) { o.x += 4000; } return v.l.length; }"); pg.wait_for_timeout(1500); ok(e('!__mvp.DIN.visita()'), 'sumiu longe da tela')
    e("() => { const m = __mvp; m.G.dia += 4; m.DIN.dia(); poe(30); }"); ok(e(pos) and e('__mvp.DIN.visita().l.length') == 3, 'na segunda vez vêm três'); ok(espera_cobrar(), 'os três falam'); pg.wait_for_timeout(1500); foto('cobra3'); ok(e("__mvp.DIN.visita().l.every(o => o.ia !== 'luta')"), 'conversam sem bater'); op = ate_menu(); ok(not any('Dizer que vai' in o for o in op), f'segunda visita {op}'); enc = escolhe('Encarar'); pg.wait_for_timeout(400)
    e("__mvp.DIN.visita().l.every(o => o.ia === 'luta')") or print('     diag encarar:', enc, e("(() => { const m = __mvp; return JSON.stringify([m.eu.caido, m.eu.vida, !!m.G.fala, !!m.G.menu, m.G.evento && m.G.evento.tipo, m.DIN.visita().l.map(o => [o.ia, o.caido, o.oculto, !!o.irritado, Math.round(o.x - m.eu.x), Math.round(o.y - m.eu.y), o.estado])]); })()"))
    ok(e("__mvp.DIN.visita().l.every(o => o.ia === 'luta')"), 'encarar vira briga'); a = e('__mvp.G.din.divida.deve'); r = e('__mvp.DIN.levaram()'); d = e('__mvp.G.din.divida ? __mvp.G.din.divida.deve : 0'); ok(r and d < a and e('__mvp.eu.corpo.cunhas') == 0, f'caiu: {r} ({a} -> {d})')
    # quita
    e("() => { const m = __mvp; if (!m.G.din.divida) m.G.din.divida = { deve: 60, ate: m.G.dia + 3, vez: 1 }; poe(5000); m.G.min = 1200; limpa(); }"); pg.wait_for_timeout(300); fala('lua'); escolhe('Pagar a dívida'); ok(e('!__mvp.G.din.divida'), 'pagou a Lua')
    # save: vai e volta, e o de antes
    r = e("""() => { const m = __mvp; limpa(); m.G.din.cofre = 77; m.G.din.caixa.bento = 12; m.G.lojas.bento.cunhas = 12; const n = m.G.din.banca.grade.l.length, d = JSON.parse(JSON.stringify(m.dadosSave())); m.aplicaSave(d); const a = [m.G.din.cofre, m.G.lojas.bento.cunhas, m.G.din.banca.grade.l.length === n];
      const v = JSON.parse(JSON.stringify(m.dadosSave())); delete v.din; v.v = 12; const c = S.MIGRA[12](v); m.aplicaSave(c); return [...a, c.v, m.G.din.cofre, m.G.din.divida]; }""")
    ok(r == [77, 12, True, 13, 0, None], f'save guarda o dinheiro e o save antigo entra {r}')
    r = e("[1, 21, 100, 145, 200, 600, 725, 1000, 1100, 1250, 2400].map(__mvp.extenso)"); ok(r[5] == 'seiscentas' and r[8] == 'mil e cem', f'{r}')
    ok(not erros, f'zero erros {erros[:3]}'); print(falhas, 'falhas'); b.close()
sys.exit(bool(falhas))
