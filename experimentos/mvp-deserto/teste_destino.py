"""O que cada queda deixa (v61): a jaula das Correntes e os jeitos de sair, o baú, a ferida grave, a cicatriz, o diário que
lembra, a Ferrugem que joga para fora e o save.   Uso: python3 teste_destino.py [porta]. Fotos em fotos/destino_*.png."""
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
    e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.S = await import('./salvar.js?' + V); window.D = m.DES; window.L = m.LUGAR; m.pausaTeste = true;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); if (m.G.tormenta) m.G.tormenta = null; } };
      window.novo = (raca) => { limpa(); m.novoJogo(raca); m.G.modo = 'jogo'; m.G.evento = null; roda(.1); };
      window.arma = () => { const c = m.eu.corpo; c.eq.mochila = I.novoItem('mochLona'); I.trocaMochila(c, c.eq.mochila); c.eq.arma1 = I.novoItem('espada'); c.eq.arma2 = I.novoItem('lanca'); c.eq.tronco = I.novoItem('tunica'); I.guarda(c.grade, 'pao', 3); c.cunhas = 80; window.PAO = I.conta(c.grade, 'pao'); };
      window.cai = (grupo, ferida = {}) => { limpa(); Object.assign(m.eu.ferida, ferida); const b = grupo === 'bicho' ? { fera: 'hiena' } : m.bandidos.find(b => grupo ? b.grupo === grupo : !b.grupo) || { grupo, inimigo: true }; m.derruba(m.eu, b); roda(3.2); };
      window.conte = (id) => { let n = 0; for (const g of [m.eu.corpo.grade, m.G.dest.bau && m.G.dest.bau.grade]) if (g) n += I.conta(g, id); return n; }; }""")
    def foto(n, s=.5): e('s => { roda(s); __mvp.desenha(); }', s); pg.wait_for_timeout(700); e('() => { __mvp.desenha(); }'); pg.wait_for_timeout(150); pg.screenshot(path=f'fotos/destino_{n}.png')
    def fala():
        l = []
        for _ in range(4):
            f = e('() => { const f = __mvp.G.fala; if (!f) return null; __mvp.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    op = lambda: e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []')
    def escolhe(t): return e("t => { const o = __mvp.G.menu && __mvp.G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; __mvp.fechaMenu(); o.f(); return true; }", t)
    preso = lambda: e('__mvp.G.dest.preso && __mvp.G.dest.preso.onde')
    sorte = lambda v: e('v => { D.sorte.v = v; }', v)
    def cela(grupo='correntes', hora=12): e("([g, h]) => { novo(); arma(); __mvp.G.min = h * 60 - 180; cai(g); limpa(); }", [grupo, hora])

    # ---------- as Correntes prendem ----------
    cela(); ok(preso() == 'tuneis', 'quem cai para as Correntes acorda na jaula dos túneis')
    ok(e("__mvp.eu.sub && !__mvp.eu.corpo.eq.arma1 && !__mvp.eu.corpo.eq.arma2 && !__mvp.eu.corpo.eq.mochila && __mvp.eu.corpo.eq.tronco.id === 'tunica'"), 'sem armas e sem mochila, mas vestido')
    ok(e("conte('cunha') === 80 && conte('pao') === PAO && __mvp.G.dest.bau.grade.l.length >= 5"), 'nada se perdeu: está tudo no baú'); foto('jaula')
    e("window.P0 = [__mvp.eu.x, __mvp.eu.y]"); pg.keyboard.down('KeyD'); e('roda(1.5)'); pg.keyboard.up('KeyD'); ok(e('Math.hypot(__mvp.eu.x - P0[0], __mvp.eu.y - P0[1]) < 3'), 'da jaula não se sai andando')
    e("() => { roda(20); }"); ok(e("__mvp.eu.vida > .3 && !__mvp.G.evento"), 'na jaula ninguém ataca')
    ok(e("(() => { const l = __mvp.interativos(); return l.length === 1 && l[0].usa === 'cela'; })()"), 'só dá para mexer na jaula')
    pg.keyboard.press('KeyE'); e('roda(.2)'); ok(len(op()) == 6, f'o menu da jaula: {op()}'); e('__mvp.desenha()'); pg.screenshot(path='fotos/destino_menu.png'); e('limpa()')
    # save dentro da jaula
    e("() => { const m = __mvp, d = JSON.parse(JSON.stringify(m.dadosSave())); novo(); m.aplicaSave(d); m.G.modo = 'jogo'; roda(.3); }")
    ok(preso() == 'tuneis' and e("conte('cunha')") == 80 and e('__mvp.eu.sub'), 'salvar e carregar dentro da jaula')
    # forçar a barra
    sorte(.99); n = 0
    while preso() and n < 6: e("() => { D.forca(); roda(3.8); }"); n += 1
    ok(not preso() and 2 <= n <= 4, f'a barra cede em {n} tentativas'); e('roda(.5)'); ok(e('__mvp.eu.sub && !__mvp.G.evento'), 'e você está solto dentro do túnel')
    r = e("""() => { const o = {}; for (const k of ['raspagem', 'tuneis']) { const c = D.baus[k], tinha = __mvp.G.dest.bau; __mvp.G.dest.bau = null; Object.assign(__mvp.eu, { x: c.x, y: c.y + 50 }); __mvp.usa(c); __mvp.G.dest.bau = tinha; o[k] = [__mvp.PN.aberto, __mvp.G.dest.junta[k].grade.l.map(e => e.it.id + e.it.q).join(' ')];
        const g = __mvp.G.dest.junta[k].grade; if (k === 'raspagem') g.l.length = 0; } const d = JSON.parse(JSON.stringify(D.dados())); o.save = [d.junta.raspagem.grade.l.length, d.junta.tuneis.grade.l.length]; return o; }""")
    ok(r['raspagem'][1].count(' ') == 6 and r['tuneis'][1].count(' ') == 5 and r['raspagem'][0] and r['save'] == [0, 6], f'o baú dos guardas tem o que eles juntaram, e o save guarda o que sobrou {r}');
    e("limpa()")
    e("() => { const m = __mvp, c = D.baus.tuneis; Object.assign(m.eu, { x: c.x, y: c.y + 50 }); m.usa(c); }"); ok(escolhe('Pegar tudo'), 'abre o baú dos guardas')
    ok(e("(() => { const c = __mvp.eu.corpo; return c.eq.mochila && c.eq.mochila.id === 'mochLona' && c.eq.arma1 && c.eq.arma2 && c.cunhas === 80 && I.conta(c.grade, 'pao') === PAO && !__mvp.G.dest.bau.grade.l.length; })()"), 'pega tudo de volta: mochila, armas, cunhas e pão')
    foto('solto')
    # barulho chama o guarda
    cela(); sorte(0); v = e('__mvp.eu.vida'); e("() => { const m = __mvp; for (const b of m.bandidos) b.dorme = false; D.forca(); roda(3.6); }"); ok(preso() and e('__mvp.eu.vida') < v, 'o barulho da barra pode chamar o guarda')
    # arame
    cela(hora=23); sorte(0); e('D.palha()'); ok(e("I.conta(__mvp.eu.corpo.grade, 'arame')") == 1, 'há arame na palha'); e("() => { D.arame(); roda(3.4); }"); ok(not preso() and e("I.conta(__mvp.eu.corpo.grade, 'arame')") == 0, 'o arame abre o cadeado sem barulho')
    ok(e('__mvp.eu.furtivo') > 6, 'e ninguém ouviu')
    # fingir
    cela(); sorte(.01); e("() => { for (const b of __mvp.bandidos) b.dorme = false; D.finge(); }"); l = fala(); ok(not preso() and e("__mvp.eu.corpo.eq.arma1 && __mvp.eu.corpo.eq.arma1.id === 'faca'"), f'fingir-se de doente dá a faca do guarda: {l[:1]}')
    cela(); sorte(.99); e("() => { for (const b of __mvp.bandidos) b.dorme = false; D.finge(); }"); fala(); ok(preso() and e('__mvp.G.dest.preso.fingiu'), 'mas nem sempre cola, e só uma vez')
    # pagar
    cela(); sorte(None); e("() => { for (const b of __mvp.bandidos) b.dorme = false; D.paga(); }"); fala(); ok(escolhe('Fica com tudo') and not preso() and e("conte('cunha')") == 0 and e("conte('pao') === PAO"), 'o guarda aceita a sua própria bolsa')
    # o amigo vem buscar
    e("() => { novo(); arma(); const m = __mvp; Object.assign(m.joca, { preso: false, modo: 'segue', x: m.eu.x + 60, y: m.eu.y }); m.G.min = 17 * 60; cai('correntes'); limpa(); }"); ok(e("__mvp.joca.modo") == 'espera' and not e('__mvp.joca.sub'), 'o Sarko fica do lado de fora')
    sorte(.3); n = 0
    while preso() and n < 5: e('() => { limpa(); D.espera(); }'); n += 1
    l = fala(); ok(not preso() and e("__mvp.joca.modo === 'segue' && __mvp.joca.sub"), f'de noite o Sarko abre a jaula: {l[:2]}')
    # ninguém faz nada: depois de três dias
    cela(); sorte(.99); n = 0
    while preso() and n < 30: e('() => { limpa(); D.espera(); }'); n += 1
    ok(not preso() and n <= 19 and not e('__mvp.eu.sub'), f'sem fuga, largam você na estrada depois de {n} esperas'); ok(e("conte('cunha')") == 80, 'e as coisas continuam no baú'); e('roda(1)'); ok(e('!__mvp.G.evento && !__mvp.eu.caido'), 'solto, de pé')
    sorte(None)
    # Raspagem e patrulha
    cela('raspagem'); ok(preso() == 'raspagem' and not e('__mvp.eu.sub'), 'a turma da Raspagem prende lá mesmo'); foto('raspagem')
    e("() => { novo(); arma(); cai('patrulha'); limpa(); }"); ok(preso() in ('tuneis', 'raspagem'), f'a patrulha leva para {preso()}')
    e("() => { novo(); arma(); const g = __mvp.G.donos.l; g.tuneis.dono = 'vazio'; g.raspagem.dono = 'fendas'; cai('correntes'); limpa(); }"); ok(not preso(), 'se as Correntes perderam os lugares, não há onde prender')
    cela(); e("() => { for (const b of __mvp.bandidos) if (b.grupo === 'correntes') { b.caido = true; b.ia = 'caido'; } roda(.3); }"); ok(not preso(), 'se os guardas caem, a jaula fica aberta')
    # bandido e bicho continuam como antes
    e("() => { novo(); arma(); cai(null); limpa(); }"); ok(not preso() and e('__mvp.eu.corpo.cunhas') == 0, 'bandido só rouba, no mesmo lugar')
    e("() => { novo(); arma(); cai('bicho'); limpa(); }"); ok(not preso() and e('__mvp.eu.corpo.cunhas') == 80, 'bicho não leva nada')

    # ---------- ferida grave e cicatriz ----------
    e("() => { novo(); cai('bicho', { pernas: .9, lado: 'd' }); limpa(); }"); ok(e("!!__mvp.G.dest.grave.pernas && __mvp.G.dest.marcas[0].l === 'perna_d'"), 'a pior ferida fica grave e marca o corpo')
    e("() => { __mvp.eu.ferida.pernas = 0; roda(.2); }"); ok(e('__mvp.eu.ferida.pernas') > .48, 'não sara com descanso')
    e("() => { __mvp.G.dia += 5; __mvp.eu.tala = true; roda(.2); }"); ok(e('!__mvp.G.dest.grave.pernas'), 'com tala fecha em metade do tempo'); ok(e('__mvp.G.dest.marcas.length') == 1, 'a cicatriz fica')
    e("() => { novo(); cai('bicho', { cabeca: .9 }); limpa(); __mvp.eu.corpo.cunhas = 200; D.cura(); __mvp.eu.ferida.cabeca = 0; roda(.2); }"); ok(e('__mvp.eu.ferida.cabeca') == 0, 'curada, não volta')
    e("() => { novo(); cai('bicho', { pernas: .2, tronco: .1 }); }"); ok(e('__mvp.G.dest.marcas.length') == 0, 'queda leve não deixa marca')
    def esperaMarcas():   # com a máquina ocupada as folhas demoram: espera chegar, até 20 segundos
        try: pg.wait_for_function("() => { __mvp.desenha(); const H = __mvp.HEROI.estado(); return H.chegou && H.camadas.filter(c => /_marca_(rosto|tronco|braco|perna_[de])$/.test(c)).length === 5 }", timeout=20000)
        except Exception: pass
        pg.wait_for_timeout(500)
    for r in ('humano', 'escamado', 'casco'):
        e("r => { novo(r); limpa(); const m = __mvp; m.G.dest.marcas = ['rosto', 'tronco', 'braco', 'perna_e', 'perna_d'].map(l => ({ l, dia: 1, de: 'de um bicho' })); m.G.min = 720; m.eu.dir = 0; m.eu.ang = 0; roda(.2); m.desenha(); }", r); esperaMarcas(); foto('marcas_' + r, .1)
        MARCA = "__mvp.HEROI.estado().camadas.filter(c => /_marca_(rosto|tronco|braco|perna_[de])$/.test(c)).length"; ok(e("__mvp.HEROI.estado().chegou") and e(MARCA) == 5, f'as cinco marcas aparecem no corpo ({r})')
    e("() => { novo(); __mvp.G.dest.marcas = [{ l: 'rosto', dia: 1, de: 'de um bandido' }, { l: 'perna_e', dia: 1, de: 'de um bicho' }]; __mvp.G.dest.grave = { pernas: 1.2 }; __mvp.eu.ferida.pernas = .6; roda(.2); __mvp.abrePainel('personagem'); }"); pg.wait_for_timeout(500); pg.screenshot(path='fotos/destino_personagem.png')
    ok('No rosto' in e("document.getElementById('painel').innerText"), 'a aba Personagem conta de onde veio cada marca')

    # ---------- o diário ----------
    e("""() => { novo(); const m = __mvp, q = m.G.q; q.cantil = 1; roda(1.2); q.cantil = 2; q.ferr = 1; m.G.dia = 2; Object.assign(m.eu, { x: L.onibus.x, y: L.onibus.y + 120 }); roda(1.2); q.ferr = 2; q.eng = 1; q.chefe = 1; q.ancora = 2; q.escamados = 1; m.G.dia = 3; roda(1.2); cai('bicho', { tronco: .9 }); limpa(); m.G.dia = 4; Object.assign(m.eu, { x: L.cisterna.x, y: L.cisterna.y + 120 }); roda(1.2); limpa(); m.abrePainel('diario'); }""")
    pg.wait_for_timeout(300); pg.screenshot(path='fotos/destino_diario.png'); t = e("document.getElementById('painel').innerText"); ok('Dia 2' in t and 'Hoje' in t and 'Posto 7' in t, 'o diário conta os dias')
    ok('Troquei cinco pedaços' in t and 'O Mestre Ruço perde o sono' in t, 'o que passou é lembrança; o resto é o que se ouviu'); ok(not any(x in t for x in ('Entregar', 'Buscar', 'Derrubar', 'Levar ')), 'nenhuma ordem no diário')
    n = e('__mvp.G.lemb.length'); e('() => { limpa(); roda(5); }'); ok(e('__mvp.G.lemb.length') == n, 'nada se repete')
    # save antigo
    e("""() => { const m = __mvp, d = JSON.parse(JSON.stringify(m.dadosSave())); delete d.dest; delete d.lemb; d.v = 15; S.MIGRA[15](d); novo(); m.aplicaSave(d); m.G.modo = 'jogo'; roda(1.2); }""")
    ok(e("S.SAVE_V") == 36 and e("__mvp.G.lemb.some(l => l.d === 0 && l.t.includes('cinco pedaços'))"), 'save antigo: o que já foi feito entra como lembrança de antes')
    # Ferrugem
    e("() => { novo(); const m = __mvp; Object.assign(m.eu, { x: L.ferrugem.x, y: L.ferrugem.y + 100 }); m.eu.corpo.cunhas = 10; m.jogaFora(); roda(.3); }"); ok(e('Math.hypot(__mvp.eu.x - L.ferrugem.x, __mvp.eu.y - L.ferrugem.y)') > 900, 'pego furtando, a Ferrugem larga você longe do posto')
    ok(not erros, f'sem erros no console: {erros[:3]}'); b.close()
print('FALHAS:', falhas); sys.exit(falhas > 0)
