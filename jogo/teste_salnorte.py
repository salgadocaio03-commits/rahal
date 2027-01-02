"""O norte do Sal Branco (v65): o Farol Tombado por dentro, a vista, a lamparina e quem vem por causa dela; a Mina Funda, a luz que gasta,
o Nada-sal, o Firmino, o desabamento, a rachadura e o save.   Uso: python3 teste_salnorte.py [porta] [farol|visita|mina|fundo|queda|save|desenho]. Fotos em fotos/salnorte_*.png."""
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
      window.N = await import('./entrada.js?' + V); window.D = m.NOR; window.L = T.LUGARES_NOVOS; window.F = { x: 166000, y: 97500 }; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.pasta = (x, y, ex = {}) => { limpa(); m.G.evento = null; Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, agachado: false, correndo: false, furtivo: 0, ...ex }); m.eu.need = { fome: .1, sede: .1, sono: .6 }; m.passo(1 / 60); m.cam.x = eu.x - innerWidth / 4; m.cam.y = eu.y - 40 - innerHeight / 4; };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.eu.need.sede = Math.min(m.eu.need.sede, .5); m.eu.need.fome = .1; if (m.G.tormenta) m.G.tormenta = null; } };
      window.anda = (...t) => { N.E.usaPad = false; N.E.teclas.clear(); for (const k of t) N.E.teclas.add(k); }; window.G = m.G; window.eu = m.eu; window.Z = () => G.funda;
      window.zera = () => { m.eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) m.eu.corpo.eq[k] = null; m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null; m.eu.corpo.cunhas = 0; };
      window.da = (id, n = 1) => I.guarda(m.eu.corpo.grade, id, n); window.tem = id => I.conta(m.eu.corpo.grade, id); window.hora = h => { m.G.min = h * 60; }; }""")
    def foto(n): e('() => { roda(.3); __mvp.desenha(); }'); pg.wait_for_timeout(700); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(120); pg.screenshot(path=f'fotos/salnorte_{n}.png')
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

    e("""() => { window.C = window.M.CASAS; window.casa = () => (M.casaEm(eu.x, eu.y) || {}).id; window.pisa = (x, y) => Object.assign(eu, { x, y, vx: 0, vy: 0, estado: 'livre', acao: null });
      window.dentro = (id, x, y) => { limpa(); pasta(L.farol.x, L.farol.y + 300); __mvp.entraCasa(id); if (x) pisa(x, y); roda(.1); __mvp.cam.x = eu.x - innerWidth / 4; __mvp.cam.y = eu.y - 40 - innerHeight / 4; roda(.5); };
      window.luz = () => { eu.corpo.lampiaoAceso = false; if (!tem('lampiao')) da('lampiao'); Z().oleo = 1; eu.corpo.lampiaoAceso = true; }; window.PE = [42200, 131100]; }""")
    aviso = lambda: e("document.getElementById('aviso').textContent")
    casa = lambda: e('casa()')
    lamp = "() => { zera(); limpa(); dentro('farolD', PE[0] + 400, PE[1] + 60); }"

    def farol():
        e("() => { hora(12); pasta(L.farol.x - 222, L.farol.y + 130); }"); foto('farol_fora'); ok(usa('entrar', 200) and casa() == 'farolD', 'entra pela porta caída'); foto('farol_porta')
        # anda da porta até a ponta com as teclas, sem ficar preso
        e("() => { pisa(PE[0] - 400, PE[1] + 60); anda('KeyD'); roda(9); anda(); }"); ok(e('eu.x > PE[0] + 330'), f"anda de ponta a ponta ({e('eu.x - PE[0]'):.0f})"); foto('farol_ponta')
        e("() => { for (let i = 0; i < 300; i++) { pisa(PE[0] - 520 + (i * 37) % 1040, PE[1] - 100 + (i * 53) % 260); __mvp.eu.sub = true; roda(.04); } }"); ok(casa() == 'farolD' and e('eu.y <= PE[1] + 146 && eu.y >= PE[1] - 91'), 'ninguém sai pelo lado de fora do chão')
        # a vista
        e("() => { G.visto.fill(0); }"); e(lamp); ok(usa('lampF', 200) and 'Olhar lá de cima' in op(), f'a lamparina: {op()}')
        z = e('__mvp.TELA.zoom'); escolhe('Olhar lá'); ok(e('__mvp.TELA.zoom') == 1 and not e('eu.sub') and e('D.olhando()'), 'a câmera se afasta'); e('roda(2)'); foto('vista')
        v = e("G.visto.reduce((a, b) => a + b, 0)"); ok(v > 1800, f'o mapa ganha {v} quadrados'); ok(e("(() => { const n = L.minafunda, W = M.GW, C = M.CEL; return !!G.visto[Math.floor(n.y / C) * W + Math.floor(n.x / C)]; })()"), 'e mostra a mina ao sul')
        l = passa_fala(); ok(len(l) == 3 and casa() == 'farolD' and e('__mvp.TELA.zoom') == z and not e('eu.oculto'), 'e volta para dentro, com o zoom de antes'); print('     ', l)
        e(lamp); usa('lampF', 200); escolhe('Olhar lá'); e('() => { __mvp.fechaFala(); roda(.2); }'); ok(casa() == 'farolD' and not e('eu.oculto'), 'fechar a conversa no meio também volta')
        e(lamp); usa('lampF', 200); ok(not escolhe('Acender'), 'de dia não acende'); e('() => limpa()')
        for q, n in (('livroF', 'livro'), ('mapaF', 'mapa')):
            e("q => { const c = __mvp.M.coisas.find(c => c.usa === q); dentro('farolD', c.x, c.y + 70); }", q); ok(usa(q, 160) and len(passa_fala()) >= 1, f'lê o {n}')
        e("() => { zera(); const c = __mvp.M.coisas.find(c => c.usa === 'latasF'); dentro('farolD', c.x, c.y + 60); }"); usa('latasF', 160); e('roda(2.2)'); ok(tem('oleo') == 2, 'acha duas latas de óleo'); usa('latasF', 160); e('roda(2.2)'); ok(tem('oleo') == 2, 'só uma vez')
        e("() => { hora(22); eu.need.sono = .8; const c = __mvp.M.coisas.find(c => c.usa === 'camaF'); dentro('farolD', c.x, c.y + 60); eu.need.sono = .8; }"); usa('camaF', 160); ok(e("(__mvp.G.evento || {}).tipo") == 'sono', 'dorme no colchão'); e('() => { roda(8); }'); ok(casa() == 'farolD' and not e('G.evento'), 'e acorda no farol')
        e("() => { dentro('farolD', PE[0] - 400, PE[1] + 110); }"); usa('sair', 160); ok(not e('eu.sub') and e('Math.hypot(eu.x - L.farol.x, eu.y - L.farol.y)') < 420, 'sai para o sal')
        e("() => { for (let i = 0; i < 20; i++) roda(.1); }"); ok(e("__mvp.interativos().some(c => c.casa === 'farolD')"), 'e consegue entrar de novo')

    def visita():
        e("() => { hora(22); zera(); da('oleo', 2); }"); e("() => { dentro('farolD', PE[0] + 400, PE[1] + 60); }"); foto('farol_noite'); usa('lampF', 200); ok(escolhe('Acender'), 'de noite, acende'); e('roda(3)'); ok(tem('oleo') == 1 and e('D.acesa()'), 'gasta uma lata'); print('     ', aviso()); foto('farol_aceso')
        ok(e("D.LAMP.filter(c => !c.oculto).length === 1 && D.LAMP.find(c => !c.oculto).acesa"), 'a peça acesa entra no lugar')
        e("() => { pasta(L.farol.x + 100, L.farol.y + 330); }"); foto('luz_fora'); e("() => { pasta(L.farol.x + 2600, L.farol.y + 900); }"); foto('luz_longe')
        # gente da caravana
        def acende(r): return e("""r => { for (let k = 0; k < 40; k++) { Z().luz = G.dia; Z().veio = 0; dentro('farolD', PE[0], PE[1] + 60); D.chega(); const b = D.bando(); if (b && b.bom === r) return true; if (b) { for (const o of b.l) o.oculto = o.caido = true; } roda(.1); } return false; }""", r)
        ok(acende(True), 'uma caravana perdida vê a luz'); e("() => { for (let i = 0; i < 40; i++) roda(1); }"); ok(e("D.perdidos.every(o => Math.hypot(o.x - L.farol.x, o.y - L.farol.y) < 420)"), 'e chega à porta'); e("() => { pasta(D.perdidos[0].x + 70, D.perdidos[0].y + 40); }"); foto('caravana')
        c = e('eu.corpo.cunhas') + tem('cunha'); usa('perdida_a', 200); l = passa_fala(); ok(len(l) == 2 and tem('cunha') > c and tem('moringa') >= 1, f'agradece: {l}'); usa('perdido_b', 260); passa_fala(); ok(tem('moringa') == 1, 'uma vez só')
        e("() => { G.dia++; hora(9); pasta(L.farol.x - 222, L.farol.y + 130); for (let i = 0; i < 40; i++) roda(1); }"); ok(e("D.perdidos.every(o => o.oculto) && !D.bando()"), 'de manhã seguem viagem')
        # bandidos
        e('() => hora(22)'); ok(acende(False), 'bandido também vê'); e("() => { for (let i = 0; i < 25; i++) { eu.vida = 1; roda(1); } }"); ok(e("casa()") == 'farolD' and e("D.bando() && D.bando().l.every(b => Math.hypot(b.x - L.farol.x, b.y - L.farol.y) < 900)"), 'e ronda a porta, do lado de fora')
        print('     ', e("D.bando() ? D.bando().l.map(b => [Math.round(b.x - L.farol.x), Math.round(b.y - L.farol.y), b.ia, b.oculto, b.caido]) : null"))
        ok(e('eu.vida') == 1, 'lá dentro ninguém te acerta'); usa('sair', 2000); foto('bandidos'); ok(e("() => { let n = 0; for (let i = 0; i < 60; i++) { roda(.1); eu.vida = 1; if (D.bando() && D.bando().l.some(b => b.ia === 'luta')) n++; } return n > 5; }"), 'quem sai dá de cara com eles'); e("() => { for (const b of D.bando() ? D.bando().l : []) b.oculto = b.caido = true; for (let i = 0; i < 20 && G.evento; i++) roda(1); roda(.2); }"); ok(not e('D.bando()'), 'e a noite acaba')
        # acendeu e foi embora
        ok(e("() => { hora(6.1); Z().pres = 0; dentro('farolD'); for (let i = 0; i < 20; i++) { Z().luz = G.dia; Z().veio = 0; G.dia++; D.dia(); } return Z().pres === 0; }"), 'quem dorme lá dentro não recebe bilhete de ausente'); e("() => pasta(L.farol.x - 222, L.farol.y + 130)")
        r = e("""() => { let p = 0, s = 0; for (let i = 0; i < 60; i++) { Z().luz = G.dia; Z().veio = 0; Z().pres = 0; G.dia++; D.dia(); Z().pres ? p++ : s++; } return [p, s]; }"""); ok(r[0] > 15 and r[1] > 10, f'quem acende e vai embora: {r[0]} agrados e {r[1]} noites sem ninguém')
        e("() => { hora(12); Z().pres = 1; dentro('farolD', PE[0] - 300, PE[1] + 60); roda(2); }"); ok(e("G.noChao.some(c => c.id === 'cunha' && Math.hypot(c.x - PE[0] + 330, c.y - PE[1] - 90) < 60)"), 'e o agrado está lá: ' + aviso())

    def mina():
        e("() => { hora(12); zera(); pasta(L.minafunda.x, L.minafunda.y + 90); }"); foto('mina_fora'); ok(usa('entrar', 200) and casa() == 'mina1', 'desce na mina'); foto('mina1')
        esc = []
        for n in (1, 2, 3): e("n => { const q = C.find(c => c.mina === n).entra; dentro('mina' + n, q[0] + 200, q[1] + 60); }", n); esc.append(e('__mvp.escuridao() * D.breu()'))
        ok(esc[0] < esc[1] < esc[2], f'cada andar mais escuro {[round(x, 2) for x in esc]}')
        # o chão de cada andar liga tudo: dá para ir de todo canto a todo canto
        r = e("""() => { const P = 40, out = []; for (const c of C.filter(c => c.mina)) { const ok = (x, y) => { const p = { x, y, sub: true }; M.empurra(p, __mvp.M.coisas, []); return Math.abs(p.x - x) < 1 && Math.abs(p.y - y) < 1; };
          const v = new Set(), f = [[Math.round(c.entra[0] / P), Math.round((c.entra[1] + 30) / P)]], k = a => a.join(); v.add(k(f[0])); while (f.length) { const [a, b] = f.pop(); for (const [i, j] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const q = [a + i, b + j]; if (!v.has(k(q)) && ok(q[0] * P, q[1] * P)) { v.add(k(q)); f.push(q); } } }
          const alvos = __mvp.M.coisas.filter(o => o.usa && o.usa !== 'entrar' && M.casaEm(o.x, o.y) === c); for (const o of alvos) if (![...v].some(s => { const [a, b] = s.split(','); return Math.hypot(a * P - o.x, (b * P - o.y) * 1.0) < o.alcance * .95; })) out.push(c.id + ':' + o.usa + ' ' + o.x + ',' + o.y); out.push(v.size); } return out; }""")
        ok(all(not isinstance(x, str) for x in r), f'tudo se alcança andando {r}')
        ok(e("C.filter(c => c.fundo).every(a => C.every(b => a === b || (a.salas || [a.sala]).every(([x, y, w, h]) => (b.salas || [b.sala]).every(([X, Y, W, H]) => X - x - w > 490 || x - X - W > 490 || Y - y - h > 380 || y - Y - H > 380))))"), 'nenhuma sala aparece na tela da vizinha')
        # descer e subir
        e("() => { dentro('mina1', 45250, 132010); }"); foto('escada1'); ok(usa('desceM', 220) and casa() == 'mina2', 'desce para o segundo'); usa('sobeM', 220); ok(casa() == 'mina1', 'sobe de volta'); e("() => dentro('mina2', 47250, 132270)"); ok(usa('desceM', 220) and casa() == 'mina3', 'desce para o terceiro'); e("() => dentro('mina1')"); usa('sobeM', 220); ok(not e('eu.sub') and e('Math.hypot(eu.x - L.minafunda.x, eu.y - L.minafunda.y)') < 200, 'e do primeiro sai para o sol')
        # os recados
        for q in e("__mvp.M.coisas.filter(c => c.usa === 'recadoM').map(c => c.qual)"):
            e("q => { const c = __mvp.M.coisas.find(c => c.qual === q); dentro(M.casaEm(c.x, c.y).id, c.x, c.y + 50); }", q); usa('recadoM', 130); l = passa_fala(); ok(bool(l), f'{q}: {l[0][:60] if l else None}')
        # a luz que gasta
        e("() => { zera(); dentro('mina1', 44600, 131140); eu.corpo.lampiaoAceso = false; da('lampiao'); Z().oleo = 1; I; }"); e("() => { eu.corpo.lampiaoAceso = true; roda(60); }"); o = e('Z().oleo'); ok(.7 < o < .82, f'um minuto gasta um quarto da luz ({o:.2f})')
        r1 = e('D.raio()'); e("() => { Z().oleo = .05; roda(.1); }"); ok(e('D.raio()') < r1 * .75, f"a luz encolhe ({r1:.0f} para {e('D.raio()'):.0f})"); foto('luz_fraca'); e('roda(20)'); ok(not e('eu.corpo.lampiaoAceso'), 'sem óleo, apaga: ' + aviso())
        e("() => { const l = eu.corpo.grade.l.find(x => x.it.id === 'lampiao'); __mvp.usaItem(l); }"); ok(not e('eu.corpo.lampiaoAceso'), 'vazio não acende: ' + aviso()); e("() => { da('oleo', 2); __mvp.usaItem(eu.corpo.grade.l.find(x => x.it.id === 'lampiao')); }"); ok(e('eu.corpo.lampiaoAceso') and tem('oleo') == 1 and e('Z().oleo') == 1, 'com óleo, volta inteira')
        e("() => { Z().oleo = .01; roda(6); }"); ok(e('eu.corpo.lampiaoAceso') and tem('oleo') == 0, 'acabou no caminho: abre a outra lata sozinho'); e("() => { pasta(L.minafunda.x, L.minafunda.y + 300); eu.corpo.lampiaoAceso = true; const o = Z().oleo; roda(30); window.gastou = o - Z().oleo; }"); ok(e('gastou') == 0, 'fora da mina, nada muda')
        e("() => { zera(); const c = __mvp.M.coisas.find(c => c.usa === 'latasM'); dentro('mina1', c.x, c.y + 60); }"); usa('latasM', 160); e('roda(2.2)'); ok(tem('lampiao') == 1 and tem('oleo') == 2, 'quem desce sem nada acha um lampião e óleo')
        # o que nada
        N0 = "() => { zera(); luz(); dentro('mina2', 48760, 131900); luz(); Object.assign(D.nada, { x: 48700, y: 132230, ia: 'ronda', ouviu: 0, alvoS: null, vida: 1, caido: false, cd: 1, estado: 'livre' }); eu.furtivo = 0; }"
        e(N0); e("() => { window.lutou = 0; anda('KeyW'); for (let i = 0; i < 60; i++) { roda(.1); if (D.nada.ia === 'luta') lutou++; eu.vida = 1; } anda(); }"); ok(e('lutou') == 0, 'quem anda passa'); foto('mina2')
        e(N0); e("() => { window.lutou = 0; anda('KeyW', 'ShiftLeft'); for (let i = 0; i < 40; i++) { roda(.1); if (D.nada.ia === 'luta') lutou++; eu.vida = 1; } anda(); }"); ok(e('lutou') > 5, 'quem corre chama'); foto('nadasal')
        e(N0); e("() => { __mvp.eu.corpo.eq.arma1 = null; da('picareta'); const v = D.VEIO.find(c => c.min === 'sal' && M.casaEm(c.x, c.y).mina === 2); pisa(v.x, v.y + 60); Object.assign(D.nada, { x: v.x - 200, y: v.y + 200 }); roda(.1); __mvp.usa(v); window.ouviu = 0; for (let i = 0; i < 30; i++) { roda(.1); eu.vida = 1; ouviu = Math.max(ouviu, D.nada.ouviu); } }"); ok(e('ouviu') > 0, 'e quem cava também')
        ok(e("(() => { const n = D.nada; let ok = true; for (let i = 0; i < 100; i++) { roda(.2); eu.vida = 1; if (!M.casaEm(n.x, n.y) || M.casaEm(n.x, n.y).mina !== 2) ok = false; } return ok; })()"), 'e não sai do andar dele')

    def fundo():
        e("() => { hora(12); zera(); luz(); dentro('mina3', 44800, 135230); }"); luz = e("() => { eu.corpo.lampiaoAceso = true; }"); foto('fundo'); e("() => { pisa(D.firmino.x + 70, D.firmino.y + 40); roda(.3); }"); foto('firmino')
        ok(usa('firmino', 200), 'fala com o Firmino'); l = passa_fala(); print('     ', l, op()); ok('Vem comigo. Eu te levo para cima.' in op(), 'dá para chamar')
        for t in ('O que aconteceu', 'Vem comigo', 'Tem outra saída', 'Conversar'):
            ok(escolhe(t), t); l = passa_fala(); print('     ', l); 
            if not op(): usa('firmino', 200); passa_fala()
        for _ in range(3): escolhe('Vem comigo'); passa_fala()
        ok(e("D.firmino.x === 44660 && !D.firmino.oculto && D.firmino.sub"), 'e ele não sobe'); e("() => { limpa(); da('pao', 2); }"); usa('firmino', 200); passa_fala(); ok(escolhe('Dar comida'), 'aceita comida'); passa_fala(); ok(tem('salRosa') == 1 and tem('pao') == 1, 'e dá uma pedra de sal rosa'); usa('firmino', 200); passa_fala(); ok(not escolhe('Dar comida'), 'uma vez por dia'); e('() => limpa()')
        # a rachadura
        e("() => { dentro('mina3', 45490, 135060); eu.agachado = false; }"); foto('rachadura'); usa('frestaM', 160); ok(casa() == 'mina3', 'em pé não passa: ' + aviso()); e('() => { eu.agachado = true; }'); usa('frestaM', 160); ok(not e('eu.sub') and e('Math.hypot(eu.x - L.minafunda.x - 640, eu.y - L.minafunda.y - 430)') < 80, 'agachado sai no sal, longe da boca'); foto('rachadura_fora')
        e('() => { roda(.3); eu.agachado = true; }'); usa('frestaF', 160); ok(casa() == 'mina3', 'e entra por ela também')
        # o companheiro desce junto
        e("() => { const j = __mvp.joca; pasta(L.minafunda.x, L.minafunda.y + 90); Object.assign(j, { preso: false, modo: 'segue', caido: false, vida: 1, sub: false, x: eu.x + 50, y: eu.y }); usaJ = 1; }"); usa('entrar', 200); e('roda(.5)'); e("() => { pisa(45250, 132010); Object.assign(__mvp.joca, { x: 45190, y: 132020 }); }"); usa('desceM', 220); e('roda(.6)'); ok(e("__mvp.joca.sub && casa() === 'mina2' && Math.hypot(__mvp.joca.x - eu.x, __mvp.joca.y - eu.y) < 300"), 'o Sarko desce junto')
        e("() => { dentro('farolD', PE[0] + 400, PE[1] + 60); roda(.5); }"); usa('lampF', 200); escolhe('Olhar lá'); e('roda(1)'); ok(e('__mvp.joca.sub'), 'e espera dentro do farol enquanto você olha'); passa_fala()

    def queda():
        P = "() => { hora(12); G.funda.v = G.funda.v.map(() => 5); __mvp.NOR.VEIO.forEach(c => c.carga = 5); zera(); luz(); da('picareta'); dentro('mina3'); const v = D.VEIO[4]; pisa(v.x, v.y + 70); roda(.1); D.abalo.fill(0); }"
        cava = "() => { const v = D.VEIO[4]; let n = 0; for (let i = 0; i < 900 && !D.queda(); i++) { eu.fol = 1; eu.vida = 1; if (eu.estado === 'livre' && v.carga > 0) { __mvp.usa(v); } roda(1 / 30); } return tem('salRosa'); }"
        e(P); foto('parede'); n = e(cava); ok(n == 4 and e('!!D.queda()'), f'no quarto pedaço o teto cede ({n})'); foto('caindo'); v = e('eu.vida'); e('roda(2.5)'); ok(e('Z().tampa') == e('G.dia') and e('!D.ENTULHO.oculto'), 'a escada fechou: ' + aviso()); ok(e('eu.vida') < v - .2, f"quem fica embaixo apanha ({e('eu.vida'):.2f})"); foto('tampada')
        ok(not usa('sobeM', 400), 'não dá para subir por ela'); e("() => { pisa(45490, 135060); eu.agachado = true; }"); usa('frestaM', 160); ok(not e('eu.sub'), 'mas a rachadura continua aberta')
        e("() => { dentro('mina2', 47250, 132270); }"); usa('desceM', 220); ok(casa() == 'mina2', 'de cima também está tampada: ' + aviso())
        # abrir com a picareta
        e("() => { dentro('mina3', 44170, 134360); zera(); }"); usa('entulhoM', 200); ok(e('Z().tampa') > 0, 'sem picareta não abre: ' + aviso()); e("() => da('picareta')"); usa('entulhoM', 200); e("() => { for (let i = 0; i < 10; i++) { eu.vida = 1; roda(1); } }"); ok(e('Z().tampa') == 0 and usa('sobeM', 300) and casa() == 'mina2', 'cavando, abre')
        # fugir a tempo; dar um tempo acalma; a parede volta em quatro dias
        e(P); e(cava); e("() => { const v = D.VEIO[4]; pisa(v.x + 420, v.y + 110); eu.vida = 1; }"); e('roda(2.5)'); ok(e('eu.vida') > .95, 'quem corre a tempo não se machuca')
        e("() => { G.funda.tampa = 0; }"); e(P); ok(e("() => { const v = D.VEIO[4]; let caiu = false; for (let k = 0; k < 4; k++) { const c = v.carga; for (let i = 0; i < 300 && v.carga === c; i++) { eu.fol = 1; if (eu.estado === 'livre') __mvp.usa(v); roda(1 / 30); } eu.estado = 'livre'; eu.acao = null; roda(28); caiu = caiu || !!D.queda() || v.carga === 0 && k < 3; } return !caiu; }"), 'com calma, nada cai')
        e("() => { Z().v[4] = 0; Z().caiu[4] = G.dia; Z().tampa = G.dia; for (let i = 0; i < 3; i++) { G.dia++; D.dia(); } }"); ok(e('Z().tampa') == 0 and e('Z().v[4]') == 0, 'em três dias alguém tira a pedra da escada'); e("() => { for (let i = 0; i < 9; i++) { G.dia++; D.dia(); } }"); ok(e('Z().v[4]') > 0, 'e a parede volta a dar sal')
        # cair de vez lá embaixo
        e(P); e(cava); e("() => { eu.vida = .1; roda(1.8); }"); ok(e("(G.evento || {}).tipo") == 'nocaute', 'com pouca vida, desmaia'); e("() => { for (let i = 0; i < 12; i++) roda(1); }"); ok(not e('G.evento') and e('eu.vida') > .2 and casa() == 'mina3', f"e acorda ali mesmo ({casa()})")

    def save():
        r = e("""() => { hora(22); Object.assign(Z(), { oleo: .4, tampa: 3, luz: 7, pres: 1 }); Z().v[4] = 1; dentro('mina3', 44800, 135230); const d = JSON.parse(JSON.stringify(__mvp.dadosSave())); window.g0 = d; __mvp.novoJogo(); roda(.1); const limpo = [Z().oleo, Z().tampa, Z().v[4]]; __mvp.aplicaSave(d); roda(.05); return [limpo, Z().tampa, Z().luz, Z().v[4], Z().oleo, casa(), !D.ENTULHO.oculto, JSON.stringify(d.funda).length]; }""")
        ok(r[0] == [1, 0, 5] and r[1:4] == [3, 7, 1] and abs(r[4] - .4) < .01 and r[5] == 'mina3' and r[6], f'guarda e volta igual {r}'); ok(r[7] < 400, 'pesa pouco'); ok(e('S.SAVE_V') == 36, 'versão 20')
        ok(e("() => { const d = S.converte({ ...g0, v: 19, funda: undefined }); __mvp.aplicaSave(d); roda(.2); return d.v === 36 && Z().oleo === 1 && Z().tampa === 0 && Z().v.length === 7; }"), 'save antigo converte')
        for ruim in ('"nada"', '{ v: 3 }', '{ v: [1], caiu: null, oleo: "x" }'): ok(e("() => { __mvp.aplicaSave({ ...g0, v: 20, funda: %s }); roda(.5); __mvp.desenha(); return Z().v.length === 7 && Z().oleo > 0; }" % ruim), f'save estragado {ruim} não quebra')
        e(lamp); usa('lampF', 200); escolhe('Olhar lá'); z = e('__mvp.TELA.zoom'); e("() => { limpa(); __mvp.novoJogo(); roda(.1); }"); ok(not e('eu.oculto') and not e('D.olhando()') and e('__mvp.TELA.zoom') > z, 'começar outro jogo no meio da vista não deixa nada preso')

    def desenho():
        r = e("""async () => { const j = (await (await fetch('arte/nitido/cenario.json')).json()).pecas, q = (await (await fetch('arte/cenario.json')).json()).pecas; return ['lamparina_farol','lamparina_acesa','parede_rosa','farol_dentro','escada_mina','escada_sobe','escora','vagonete_sal'].filter(n => !j[n] || !q[n]); }"""); ok(r == [], f'as oito peças têm as duas versões {r}')
        e("() => { hora(12); dentro('farolD'); roda(1); __mvp.desenha(); }"); pg.wait_for_timeout(1500); e("() => { roda(.2); __mvp.desenha(); }")
        ok(e("(() => { const c = __mvp.M.coisas.find(c => c.nome === 'farol_dentro'); return !!__mvp.NIT.da(c.img); })()"), 'por dentro, o farol aparece nítido')
        # a escada: o chão do outro lado já vem pintado
        for n, (casa_, x, y, q) in enumerate([('mina1', 45250, 132010, 'desceM'), ('mina2', 47250, 132270, 'desceM'), ('mina3', 44170, 134360, 'sobeM'), ('mina2', 47170, 131260, 'sobeM')]):
            e("([c, x, y]) => { __mvp.M.chao.urgentes(); dentro(c, x, y); }", [casa_, x, y])
            for _ in range(12): e("() => { roda(.05); __mvp.desenha(); }"); pg.wait_for_timeout(80)
            u = e('__mvp.M.chao.urgentes()'); usa(q, 220); e("() => { __mvp.desenha(); }"); u = e('__mvp.M.chao.urgentes()') - u; ok(u <= 1, f'{casa_}, {q}: o chão do outro lado já está pintado ({u} às pressas)')
        for n in ('mina1', 'mina2', 'mina3'):
            e("n => { zera(); luz(); dentro(n); luz(); }", n); t = e("() => { __mvp.desenha(); const t = performance.now(); for (let i = 0; i < 30; i++) { __mvp.passo(1 / 60); __mvp.desenha(); } return (performance.now() - t) / 30; }"); ok(t < 45, f'{n}: {t:.1f} ms por quadro')

    for n, f in dict(farol=farol, visita=visita, mina=mina, fundo=fundo, queda=queda, save=save, desenho=desenho).items():
        if PARTE in (n, 'tudo'): print(f'--- {n}'); f()
    ok(not erros, f'zero erros no console {erros[:4]}')
    b.close()
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
