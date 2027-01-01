"""O que a análise cega de 24/12/2026 achou: save ao dormir com aviso, presos soltos, corpos fora do posto, armas de volta na mão certa,
desmaio em que o tempo passa, falas por raça, óleo no lugar de sangue, muro fechado, mapas que valem a pena, fome e sede, luta e prisão repetida.
Uso: python3 teste_critica.py [porta] [partes: save presos corpos armas desmaio falas oleo muro mapas fome luta prisao]"""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTES = sys.argv[2:]; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
tem = lambda k: not PARTES or k in PARTES
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""async () => { const m = window.m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]; window.I = await import('./itens.js?' + V); window.MU = await import('./mundo.js?' + V); window.D = m.DES; window.L = m.LUGAR; m.pausaTeste = true;
      window.G = m.G; window.eu = m.eu;
      window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; m.PN.loja = null; document.getElementById('painel').classList.remove('on'); };
      window.roda = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); if (G.tormenta) G.tormenta = null; } };
      window.novo = raca => { limpa(); m.novoJogo(raca); G.modo = 'jogo'; G.evento = null; roda(.1); };
      window.gente = id => m.cidadao(id); window.txt = () => document.getElementById('aviso').textContent;
      window.linhas = f => { limpa(); f(); const l = G.fala ? G.fala.linhas.slice() : []; limpa(); return l.join(' '); };
      window.corr = () => m.bandidos.filter(b => b.grupo === 'correntes' && !b.reforco && !b.chefe);
      window.arma = () => { const c = eu.corpo; c.eq.mochila = I.novoItem('mochLona'); I.trocaMochila(c, c.eq.mochila); c.cunhas = 80; };
      window.cai = () => { limpa(); m.derruba(eu, corr()[0]); roda(3.2); limpa(); };
    }""")
    if tem('save'):
        antes = e("() => { novo(); G.espaco = 2; eu.need.sono = .8; m.comecaEvento('sono', { seguro: true }); roda(3); return txt(); }")
        ok('salv' in antes.lower() and '2' in antes, f'dormir avisa que salvou: {antes}')
        ok('salv' not in e("() => { novo(); G.espaco = 0; eu.need.sono = .8; m.comecaEvento('sono', { seguro: true }); roda(3); return txt(); }").lower(), 'sem espaço escolhido, não salva nem diz que salvou')
        e("localStorage.removeItem(Object.keys(localStorage).find(k => /2$/.test(k) && localStorage[k].includes('versao')) || '-')")
    if tem('presos'):
        e("() => { novo(); G.q.capataz = 2; const j = gente('sesh'); Object.assign(eu, { sub: true, x: j.x + 60, y: j.y + 60 }); m.abreJaulas(); }")
        ok(e("G.q.escamados === 2 && !!G.fala"), 'a jaula abre e o Sesh fala'); e('cai()'); e('roda(.3)')
        ok(e("!gente('sesh').preso && !gente('varo').preso && !gente('sesh').sub"), 'derrubado no meio da conversa: os dois foram embora do mesmo jeito')
    if tem('corpos'):
        r = e("""() => { novo(); const l = corr(), b = l[0], fogo = m.M.fogoTunel; b.arteAntes = b.arte;
          for (const x of l.slice(0, 2)) { m.derruba(x, eu); m.CAT.mata(x); Object.assign(x, { x: x.casa.x + 8, y: x.casa.y + 6 }); }
          G.carcacas.push({ x: b.casa.x, y: b.casa.y, folha: 'bandido', roupa: {}, t0: G.dia - 5, comido: 0, sub: true, fera: null });
          G.dia++; m.amanhecer(G.dia); const postos = m.bandidos.filter(x => !x.caido && !x.oculto && x.grupo === 'correntes').flatMap(x => m.postosDe(x));
          return { de_pe: !b.caido, corpos: G.carcacas.length, perto: G.carcacas.filter(c => postos.some(q => Math.hypot(c.x - q.x, c.y - q.y) < 90)).length, dentro: G.carcacas.every(c => MU.dentroTunel(c.x, c.y) === !!c.sub), cara: b.arte !== b.arteAntes }; }""")
        ok(r['de_pe'] and r['corpos'] >= 3 and r['perto'] == 0 and r['dentro'], f'quem assume o posto arrasta os corpos para o lado, sem sumir com eles: {r}'); ok(r['cara'], 'e quem veio no lugar tem outra cara')
        ok(e("() => { const v = corr()[0].arte, d = JSON.parse(JSON.stringify(m.dadosSave())); novo(); m.aplicaSave(d); return corr()[0].arte === v; }"), 'a cara nova fica no save')
    if tem('armas'):
        for a1, a2 in [('espada', 'arco'), ('arco', 'espada'), ('faca', 'maca')]:
            r = e("([a, z]) => { novo(); arma(); const c = eu.corpo; c.eq.arma1 = I.novoItem(a); c.eq.arma2 = I.novoItem(z); I.guarda(c.grade, 'porrete', 1); cai(); const d = JSON.parse(JSON.stringify(m.dadosSave())); m.aplicaSave(d); D.pegaTudo(); return [eu.corpo.eq.arma1.id, eu.corpo.eq.arma2.id]; }", [a1, a2])
            ok(r == [a1, a2], f'o baú devolve cada arma na sua mão: {r}')
        r = e("() => { novo(); arma(); const c = eu.corpo; c.eq.arma1 = I.novoItem('espada'); c.eq.arma2 = null; cai(); eu.corpo.eq.arma1 = I.novoItem('faca'); D.pegaTudo(); return [eu.corpo.eq.arma1.id, (eu.corpo.eq.arma2 || {}).id, I.conta(eu.corpo.grade, 'faca')]; }")
        ok(r[0] == 'espada' and (r[1] == 'faca' or r[2] == 1), f'com a faca do guarda na mão, a espada volta para a mão e a faca não some: {r}')
    if tem('desmaio'):
        r = e("""() => { novo(); const b = m.bandidos.find(b => !b.grupo && b.cacado); Object.assign(eu, { x: b.casa.x + 500, y: b.casa.y }); Object.assign(b, { x: eu.x + 420, y: eu.y + 300, ia: 'volta' });
          const c = m.celeste, a = [c.x, c.y], z = [b.x, b.y]; eu.need.sede = .5; m.comecaEvento('desmaio'); roda(3); return { foi: Math.hypot(b.x - z[0], b.y - z[1]), casa: Math.hypot(b.x - b.casa.x, b.y - b.casa.y), vivo: !eu.caido, celeste: Math.hypot(c.x - a[0], c.y - a[1]) }; }""")
        ok(r['foi'] > 100 and r['casa'] < 330 and r['vivo'] and r['celeste'] > 40, f'horas depois, cada um está em outro lugar: {r}')
        r = e("""() => { novo(); arma(); const g = corr()[0]; Object.assign(eu, { sub: true, x: g.x + 90, y: g.y + 10 }); g.dorme = false; eu.furtivo = 5; eu.furtivoEm = { x: eu.x, y: eu.y }; eu.need.sede = .99999; eu.corpo.agua = 0; roda(5); return { preso: !!G.dest.preso, sede: eu.need.sede, ev: !!G.evento }; }""")
        ok(r['preso'] and r['sede'] < .9, f'desmaiar ao lado do carcereiro acaba na jaula, e não com um gole de água de um desconhecido: {r}')
    if tem('falas'):
        e("novo('escamado')"); l = e("[0,1,2,3].map(() => linhas(() => m.prosa('kesh', 'Kesh'))).join(' | ')"); ok('Vocês chamam' not in l, f'o Kesh não explica Escamado para Escamado: {l[:150]}')
        e("novo()"); l = e("[0,1,2,3].map(() => linhas(() => m.prosa('kesh', 'Kesh'))).join(' | ')"); ok('Vocês chamam' in l, 'e para o Humano continua explicando')
        e("novo('casco')"); l = e("linhas(() => m.falaZuleica())"); ok('você não bebe' in l and 'cantil' in l, f'a Zuleica com o Casco: {l}')
        e("novo()"); l = e("linhas(() => m.falaZuleica())"); ok('você não bebe' not in l, 'e com o Humano, como antes')
        ok('Humano' not in e("(() => { novo('casco'); return linhas(() => m.falaCidadao(gente('sesh'))); })()"), 'o Sesh preso não chama o Casco de humano')
    if tem('oleo'):
        r = e("""() => { const f = rc => { novo(rc); G.sangue = []; for (let i = 0; i < 4; i++) { eu.vida = 1; eu.susto = 0; m.recebe(eu, m.bandidos[0], .1, false, { classe: 'lamina', dano: .1, eq: .01 }, 1, 0); roda(.5); } return [G.sangue.length, G.sangue.filter(s => !s.oleo).length]; }; return [f('casco'), f('humano')]; }""")
        ok(r[0][0] > 0 and r[0][1] == 0 and r[1][1] > 0, f'o Casco pinga óleo; gente pinga sangue: {r}')
    if tem('muro'):
        r = e("""() => { novo(); const A = MU.MURALHA, est = MU.estica, furos = [], N = 60, cx = (A.x0 + A.x1) / 2, cy = (A.y0 + A.y1) / 2;
          const cx0 = m.M.coisas.filter(c => ['muro_barro', 'muro_lado', 'portal'].includes(c.nome) && c.caixas && Math.hypot(c.x - L.cidade.x, c.y - L.cidade.y) < 4000).flatMap(c => c.caixas.map(q => [c.x + q[0], c.y + q[1], q[2], q[3]]));
          const X0 = Math.min(...cx0.map(q => q[0])), X1 = Math.max(...cx0.map(q => q[0] + q[2])), Y0 = Math.min(...cx0.map(q => q[1])), Y1 = Math.max(...cx0.map(q => q[1] + q[3]));
          // inunda de dentro: se a água sai sem ser pelo portal, há buraco
          const P = 20, W = Math.ceil((X1 - X0) / P) + 6, H = Math.ceil((Y1 - Y0) / P) + 6, tapa = new Uint8Array(W * H), r = 14;
          for (const q of [...cx0, [est(A.portal, A.y0)[0] - 260, est(A.portal, A.y0)[1] - 44, 520, 88]]) for (let y = Math.floor((q[1] - r - Y0) / P) + 3; y <= (q[1] + q[3] + r - Y0) / P + 3; y++) for (let x = Math.floor((q[0] - r - X0) / P) + 3; x <= (q[0] + q[2] + r - X0) / P + 3; x++) if (x >= 0 && y >= 0 && x < W && y < H) tapa[y * W + x] = 1;
          const vai = [[W >> 1, H >> 1]], v = new Uint8Array(W * H); while (vai.length) { const [x, y] = vai.pop(); if (x < 0 || y < 0 || x >= W || y >= H) continue; const i = y * W + x; if (v[i] || tapa[i]) continue; v[i] = 1; if (x < 2 || y < 2 || x >= W - 2 || y >= H - 2) furos.push([Math.round(X0 + (x - 3) * P), Math.round(Y0 + (y - 3) * P)]); vai.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]); }
          return { muros: cx0.length, furos: furos.length }; }""")
        ok(r['muros'] > 20 and r['furos'] == 0, f'só se entra em Ponto Final pelo portal: {r}')
        e("() => { const A = MU.MURALHA, [x, y] = MU.estica(A.x1 - 160, A.y1 - 100); Object.assign(eu, { x, y }); G.min = 720; roda(.5); m.desenha(); }"); pg.wait_for_timeout(900); e('m.desenha()'); pg.screenshot(path='fotos/critica_muro.png')
        e("() => { const A = MU.MURALHA, [x, y] = MU.estica(A.x1 - 160, A.y0 + 160); Object.assign(eu, { x, y }); roda(.5); m.desenha(); }"); pg.wait_for_timeout(900); e('m.desenha()'); pg.screenshot(path='fotos/critica_muro2.png')
    if tem('mapas'):
        r = e("""() => { const n = [], v = []; for (let i = 0; i < 40; i++) { novo(); const C = L.cidade; Object.assign(eu, { x: C.x, y: C.y }); MU.descobre(G.visto, L.vila.x + 420, L.vila.y, 520); const antes = G.visto.slice(); m.leMapa('mapaRabisco');
              const novos = Object.entries(L).filter(([k, l]) => k !== 'tuneis' && G.visto[Math.floor(l.y / MU.CEL) * MU.GW + Math.floor(l.x / MU.CEL)] && !antes[Math.floor(l.y / MU.CEL) * MU.GW + Math.floor(l.x / MU.CEL)]); for (const [k, l] of novos.slice(0, 9)) n.push([k, Math.round(Math.hypot(l.x - C.x, l.y - C.y))]); }
            const pior = Math.min(...n.map(x => x[1])); return { n: n.length, dif: new Set(n.map(x => x[0])).size, pior, vila: n.some(x => x[0] === 'vila') }; }""")
        ok(r['n'] >= 40 and r['pior'] > 7000 and not r['vila'] and r['dif'] >= 6, f'o mapa rabiscado mostra lugar longe, variado, e nunca um que você já viu de perto: {r}')
        r = e("""() => { let pior = 1e9, nada = 0; for (let i = 0; i < 40; i++) { novo(); const C = L.cidade; Object.assign(eu, { x: C.x, y: C.y }); const a = G.visto.slice(); if (!m.leMapa('mapaGarimpo')) nada++;
              const vs = m.M.veios.filter(v => { const k = Math.floor(v.y / MU.CEL) * MU.GW + Math.floor(v.x / MU.CEL); return G.visto[k] && !a[k]; }); pior = Math.min(pior, ...vs.map(v => Math.hypot(v.x - C.x, v.y - C.y))); } return { pior: Math.round(pior), nada }; }""")
        ok(r['nada'] == 0 and r['pior'] > 4000, f'o mapa de garimpeiro também: {r}')
        r = e("""() => { let ruim = 0, perto = 0; for (let i = 0; i < 60; i++) { novo(); for (const l of Object.values(L)) if (Math.hypot(l.x - L.cidade.x, l.y - L.cidade.y) < 22000) MU.descobre(G.visto, l.x + 430, l.y, 480); const b = m.boatoBom(); if (!b) continue;
              for (const l of Object.values(L)) if (l.nome && b.fala[0].includes(l.nome) && Math.hypot(l.x - L.cidade.x, l.y - L.cidade.y) < 22000) ruim++; } return { ruim }; }""")
        ok(r['ruim'] == 0, f'a Tonha não vende lugar que você já conhece: {r}')
        r = e("() => { novo(); G.visto.fill(1); m.abasteceLojas(); return ['zuleica', 'lauro', 'guilda'].map(k => G.lojas[k].grade.l.filter(x => ['mapaRabisco', 'mapaGarimpo'].includes(x.it.id)).length); }")
        ok(sum(r) == 0, f'com tudo conhecido, ninguém oferece mapa: {r}')
    if tem('fome'):
        r = e("""() => { novo(); Object.assign(eu.need, { fome: .1, sede: .1 }); eu.vida = 1; G.min = 420; for (const f of m.FERAS) f.x = -9e4; const t0 = G.t; let tf = 0, ts = 0; for (let i = 0; i < 60 * 40 && !(tf && ts); i++) { roda(1); G.min = 660; if (!ts && eu.need.sede >= .75) ts = G.t - t0; if (!tf && eu.need.fome >= .75) tf = G.t - t0; if (eu.need.sede > .9) eu.need.sede = .8; } return { sede: Math.round(ts / 6) / 10, fome: Math.round(tf / 6) / 10 }; }""")
        ok(6 <= r['sede'] <= 14 and 14 <= r['fome'] <= 24, f'minutos até apertar (no sol das onze, parado): {r}')
        r = e("() => { novo(); Object.assign(eu.need, { fome: 1, sede: 0 }); eu.vida = 1; roda(60); return eu.vida; }"); ok(.7 < r < .9, f'faminto, um minuto custa pouca vida: {r:.2f}')
        ok('água' in e("() => { novo(); eu.need.sede = .93; G.avisou = {}; roda(1); return txt(); }").lower(), 'antes de desmaiar, um aviso claro')
    if tem('luta'):
        r = e("""() => { const f = (arma, chefe) => { novo(); let pior = 0; for (let i = 0; i < 60; i++) { const b = m.bandidos[chefe ? 3 : 0]; eu.vida = 1; eu.susto = 0; eu.aberto = i % 2 ? 1 : 0; eu.sangra = 0; const w = I.armaDe(I.novoItem(arma)); m.recebe(eu, b, w.dano * 2, true, w, 1, 0); pior = Math.max(pior, 1 - eu.vida); eu.estado = 'livre'; } return Math.round(pior * 100); }; return { espada: f('espada'), maca: f('maca'), chefe: f('maca', 1) }; }""")
        ok(r['espada'] <= 36 and r['maca'] <= 36 and r['chefe'] <= 48, f'nenhum golpe sozinho tira meia vida (pior caso, sem armadura): {r}')
        r = e("() => { novo(); const w = I.armaDe(I.novoItem('espada')); eu.vida = 1; m.recebe(eu, m.bandidos[0], .1, false, w, 1, 0); const a = eu.vida; m.recebe(eu, m.bandidos[1], .1, false, w, 1, 0); const z = eu.vida; roda(.7); eu.estado = 'livre'; m.recebe(eu, m.bandidos[1], .1, false, w, 1, 0); return [a, z, eu.vida]; }")
        ok(r[0] == r[1] and r[2] < r[1], f'dois golpes no mesmo instante contam um; depois do susto, volta a valer: {r}')
        r = e("""() => { novo(); const b = m.bandidos[0], pr = (o, w) => { o.corpo.eq.arma1 = I.novoItem(w); Object.assign(o, { estado: 'livre', acao: null, fol: 1, caido: false }); m.comecaGolpe(o, 'leve', 0); let t = 0; const k = o.acao; while (k.t / k.dur < k.g.ativo[0] && t < 3) { m.passoLutador(o, 1 / 120); t += 1 / 120; } return Math.round(t * 1000); }; return { dele: pr(b, 'espada'), seu: pr(eu, 'espada') }; }""")
        ok(r['dele'] > r['seu'] * 1.25, f'o golpe deles avisa mais (milésimos até acertar): {r}')
    if tem('prisao'):
        l = e("""() => { novo(); arma(); const r = []; for (let i = 0; i < 4; i++) { eu.need.sede = eu.need.fome = .3; Object.assign(eu.ferida, { pernas: .7, tronco: .6 }); cai(); r.push({ vida: +eu.vida.toFixed(2), dias: +(G.dest.preso.ate - G.dia - G.min / 1440).toFixed(2), barra: G.dest.preso.barra, pernas: +eu.ferida.pernas.toFixed(2) }); if (i < 3) { D.sai('A barra cedeu.', 5); limpa(); } } return r; }""")
        ok(l[0]['vida'] < l[1]['vida'] <= l[2]['vida'] and l[2]['vida'] >= .7, f'cada captura seguida deixa você acordar melhor: {l}'); ok(l[0]['dias'] > 2.9 and l[2]['dias'] <= .6 and l[1]['barra'] > 0, 'e a jaula segura menos')
        r = e("() => { let n = 0; while (G.dest.preso && n < 6) { D.espera(); n++; limpa(); } return { n, fora: !eu.sub, mochila: !!eu.corpo.eq.mochila, cunhas: eu.corpo.cunhas, bau: G.dest.bau ? G.dest.bau.grade.l.length : 0, vida: eu.vida }; }")
        ok(r['n'] <= 4 and r['fora'] and r['mochila'] and r['cunhas'] == 0, f'na terceira seguida há sempre saída: esperar basta, e a mochila vai junto (sem as cunhas): {r}')
        ok(e("() => { G.dia += 9; roda(1.2); cai(); return G.dest.vezes; }") == 1, 'dias depois, a conta recomeça')
        r = e("() => { novo(); arma(); cai(); const v = eu.vida; D.espera(); const t = txt(); return [v, eu.vida, t]; }"); ok(r[1] >= r[0] + .15, f'esperar descansa de verdade: {r}')
    ok(not erros, f'zero erros no console {erros[:3]}'); b.close()
print('FALHAS', falhas); sys.exit(falhas > 0)
