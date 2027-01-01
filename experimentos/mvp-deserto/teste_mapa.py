"""O mapa maior (v56): estradas livres, lugares, gente nova, Cânions, pedágio, bichos novos e save antigo.
Uso: python3 teste_mapa.py [porta] [estradas|gente|canions|bandos|encarar|esconde|viagem|abrigo|riquezas|feras|save]  (sem a parte, roda todas). Fotos em fotos/mapa_*.png."""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else ''
falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300] + ' ' + (m.location or {}).get('url', '')[-46:]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=40000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
    e("""() => { const m = __mvp; m.G.min = 660; window.limpa = () => { m.G.fala = null; m.fechaMenu(); };
      window.ir = (x, y) => { limpa(); Object.assign(m.eu, { x, y, sub: false, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, correndo: false }); m.eu.need = { fome: .1, sede: .1, sono: .1 }; m.cam.x = x - 640; m.cam.y = y - 400; }; }""")
    tem = lambda n: PARTE in ('', n)
    foto = lambda n: pg.screenshot(path=f'fotos/mapa_{n}.png')
    if tem('estradas'):
        r = e("""async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0], T = await import('./terras.js?' + V), W = await import('./mundo.js?' + V);
          const todas = [...m.M.coisas.filter(c => !m.M.terras.todas.includes(c)), ...m.M.terras.todas].filter(c => !c.oculto && (c.raio || c.caixas)), L = 500, q = new Map();
          for (const c of todas) { const k = Math.floor(c.x / L) + ',' + Math.floor(c.y / L); (q.get(k) || q.set(k, []).get(k)).push(c); }
          const perto = (x, y) => { const i = Math.floor(x / L), j = Math.floor(y / L), l = []; for (let a = i - 1; a <= i + 1; a++) for (let b = j - 1; b <= j + 1; b++) l.push(...(q.get(a + ',' + b) || [])); return l; };
          const solido = (x, y) => perto(x, y).find(c => c.caixas ? c.caixas.some(([a, b, w, h]) => x > c.x + a - 18 && x < c.x + a + w + 18 && y > c.y + b - 14 && y < c.y + b + h + 14) : Math.hypot(x - c.x, (y - c.y) * 1.4) < c.raio + 16);
          const ruim = []; T.ESTRADAS_NOVAS.forEach((e, n) => { for (let i = 1; i < e.pts.length; i++) { const [a, b] = e.pts[i - 1], [c, d] = e.pts[i], k = Math.ceil(Math.hypot(c - a, d - b) / 30);
            for (let s = 0; s < k; s++) { const x = a + (c - a) * s / k, y = b + (d - b) * s / k; if ([[0, 0], [70, 0], [-70, 0], [0, 60], [0, -60]].every(([u, v]) => solido(x + u, y + v))) ruim.push([n, Math.round(x), Math.round(y)]); } } });
          const sem = []; for (const [k, l] of Object.entries(W.LUGAR)) { let ok = false; for (let a = 0; a < 6.28 && !ok; a += 0.2) for (const d of [0, 120, 260, 400, 560]) if (!solido(l.x + Math.cos(a) * d, l.y + Math.sin(a) * d * 0.8)) ok = true; if (!ok) sem.push(k); }
          return { ruim, sem, n: T.ESTRADAS_NOVAS.length }; }""")
        ok(not r['ruim'] and not r['sem'], f"as {r['n']} estradas novas estão livres e todo lugar tem chão em volta {r['ruim'][:4]} {r['sem']}")
    if tem('gente'):
        for q in ('jandira', 'tibo', 'irani', 'abade', 'novica', 'zinco'):
            e("q => { const c = __mvp.gente.find(g => g.id === q); c.alvo = null; c.espera = 30; ir(c.x, c.y + 70); __mvp.eu.corpo.cunhas = 40; if (q === 'abade') { __mvp.eu.vida = .4; __mvp.eu.sangra = .1; } }", q); pg.wait_for_timeout(1200); foto(q)
            pg.keyboard.press('e'); pg.wait_for_timeout(250); quem = e('__mvp.G.fala && __mvp.G.fala.quem')
            for _ in range(10):
                if e('!!__mvp.G.menu'): break
                pg.keyboard.press('e'); pg.wait_for_timeout(180)
            op = e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []'); extra = True
            if q in ('jandira', 'zinco'):
                pg.keyboard.press('Enter'); pg.wait_for_timeout(500); extra = e("() => { const l = __mvp.G.lojas; return Object.values(l).length > 0 && document.body.innerText.length > 0 && !__mvp.G.menu; }"); pg.keyboard.press('Tab'); pg.wait_for_timeout(200)
            if q == 'abade': pg.keyboard.press('Enter'); pg.wait_for_timeout(400); extra = e('__mvp.eu.vida === 1 && __mvp.eu.sangra === 0')
            ok(quem and extra, f'{q}: conversa como {quem} {op}')
    if tem('canions'):
        e("() => { const m = __mvp, q = m.CAN.paredes.find(p => Math.hypot(p.x - m.CAN.ninho.x, p.y - m.CAN.ninho.y) > 3000); ir(q.x, q.y + 90); m.CAN.solta(q.x, q.y + 90); }"); pg.wait_for_timeout(700); foto('pedra'); pg.wait_for_timeout(2500)
        ok(0.5 < e('__mvp.eu.vida') < 1, 'a pedra que solta do paredão machuca, mas não mata')
        n = e("async () => { const m = __mvp; m.CAN.pedras.length = 0; let n = 0, a = 0; const q = { x: m.eu.x, y: m.eu.y }; for (let i = 0; i < 1800; i++) { m.eu.x = q.x; m.eu.y = q.y; m.eu.correndo = false; m.G.t += 1 / 60; m.CAN.passo(1 / 60); if (m.CAN.pedras.length > a) n++; a = m.CAN.pedras.length; } return n; }")
        ok(n == 0, 'andando devagar, a parede não solta nada')
        e("() => { const m = __mvp, N = m.CAN.ninho, f = m.FERAS.find(f => f.fera === 'mae'); m.CAN.pedras.length = 0; ir(N.x + 40, N.y + 120); Object.assign(f, { x: N.x + 900, y: N.y + 300, ia: 'ronda' }); }"); pg.wait_for_timeout(600); foto('ninho')
        pg.keyboard.press('e'); pg.wait_for_timeout(400)
        ok(e("__mvp.G.can.ovos === 2 && __mvp.conta(__mvp.eu.corpo.grade, 'ovoMae') === 1 && __mvp.FERAS.find(f => f.fera === 'mae').ia === 'luta'"), 'levar um ovo traz a Mãe atrás')
    if tem('bandos'):
        V = e("[...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]")
        e("async v => { window.P = (await import('./terras.js?' + v)).PEDAGIOS; const m = __mvp; ir(P[0].x, P[0].y - 1500); m.eu.corpo.cunhas = 60; }", V); pg.wait_for_timeout(600)
        e("ir(P[0].x, P[0].y - 380); __mvp.eu.corpo.cunhas = 60")
        for _ in range(16):
            pg.wait_for_timeout(500)
            if e('!!__mvp.G.fala'): break
        foto('pedagio')
        for _ in range(12):
            if e('!!__mvp.G.menu'): break
            pg.keyboard.press('e'); pg.wait_for_timeout(200)
        op = e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []'); pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
        ok(len(op) >= 3 and e('__mvp.eu.corpo.cunhas') < 60, f'o bando cobra e deixa passar quem paga {op}')
        r = e("""async () => { const m = __mvp, E = m.G.emb, B = i => m.M.terras.todas.filter(c => c.trecho === i && !c.oculto).map(c => c.nome).join(); m.EMB.comeca(); ir(3000, 3000); const T = m.G.emb.t; T[1].livre = 999; let dono = 0, volta = 0, d0 = m.G.dia;
          for (let d = 0; d < 80 && !volta; d++) { m.G.dia++; m.EMB.dia(); if (!dono && T[1].dono === 'ferrugem') { dono = m.G.dia - d0; window.BF = B(1); } else if (dono && T[1].dono === 'bando') volta = m.G.dia - d0; }
          const maximo = Math.max(...T.map(t => t.f)); T[1].dono = 'ferrugem'; T[1].ate = 9999; m.EMB.dia(); ir(P[1].x + 60, P[1].y + 60); await new Promise(r => setTimeout(r, 1500));
          return { dono, volta, bandeira: BF, maximo, guardas: m.EMB.patrulha.filter(g => !g.oculto && Math.hypot(g.x - m.eu.x, g.y - m.eu.y) < 400).length, cobra: m.EMB.onde() }; }"""); foto('trecho')
        ok(r['dono'] and r['volta'] and r['bandeira'] == 'bandeira_ferrugem' and r['maximo'] <= 1 and r['guardas'] == 2 and r['cobra'] != 1, f'o trecho de estrada troca de dono e de bandeira {r}')
    if tem('encarar'):
        V = e("[...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]")
        def ate_menu():
            e("async v => { window.P = (await import('./terras.js?' + v)).PEDAGIOS; const m = __mvp; m.EMB.comeca(); m.eu.corpo.cunhas = 60; ir(P[0].x, P[0].y - 1500); }", V); pg.wait_for_timeout(500)
            e("ir(P[0].x, P[0].y - 380); __mvp.eu.corpo.cunhas = 60; __mvp.eu.ifr = 99")
            for _ in range(60):
                if e('!!__mvp.G.menu'): return True
                if e('!!__mvp.G.fala'): pg.keyboard.press('e')
                pg.wait_for_timeout(180)
            return False
        a = ate_menu(); pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120); pg.keyboard.press('Enter'); pg.wait_for_timeout(500); r1 = e("[__mvp.EMB.est(), __mvp.eu.corpo.cunhas]")
        e("ir(P[0].x, P[0].y - 1300)"); pg.wait_for_timeout(1500); r2 = e("[__mvp.EMB.est(), __mvp.EMB.bando.some(b => b.irritado)]")
        ok(a and r1 == ['volta', 60] and not r2[1], f'dar meia-volta: eles deixam ir, sem cobrar {r1} {r2}')
        a = ate_menu(); [(pg.keyboard.press('ArrowDown'), pg.wait_for_timeout(120)) for _ in range(2)]; pg.keyboard.press('Enter'); pg.wait_for_timeout(1500); r = e("[__mvp.EMB.est(), __mvp.EMB.bando.filter(b => !b.oculto && b.irritado).length]"); foto('encarar')
        ok(a and r[0] == 'briga' and r[1] >= 3, f'encarar sozinho e sem arma vira briga {r}')
        e("() => { for (const b of __mvp.EMB.bando) if (!b.oculto) __mvp.derruba ? __mvp.derruba(b, __mvp.eu) : (b.caido = true, b.vida = 0); }"); pg.wait_for_timeout(1500)
        ok(e("__mvp.EMB.est()") in ('caiu', 'some') and e("__mvp.G.emb.t[0].livre > __mvp.G.dia"), 'derrubar o bando deixa a estrada livre por uns dias')
    if tem('esconde'):   # passar pelo pedágio sem falar com ninguém: de noite, agachado e fora da estrada
        V = e("[...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0]")
        def passa(minuto, agacha, longe):
            e("async v => { window.P = (await import('./terras.js?' + v)).PEDAGIOS[0]; const m = __mvp; m.G.emb.t[0].livre = 0; m.G.emb.t[0].pago = 0; m.G.emb.pago = 0; ir(P.x, P.y - 6000); }", V); pg.wait_for_timeout(500)
            return e("""async ([minuto, agacha, longe]) => { const m = __mvp, tx = -P.ny, ty = P.nx, bx = P.x + P.nx * longe, by = P.y + P.ny * longe, viu = new Set(); m.G.min = minuto; m.G.evento = null;
              for (let s = -1150; s < 1000; s += 5) { if (s > -700 && s % 20 === 0) viu.add(m.EMB.est()); m.G.min = minuto; Object.assign(m.eu, { x: bx + tx * s, y: by + ty * s, agachado: agacha, correndo: false, vida: 1 }); if (m.G.fala || m.G.menu) return [...viu, 'fala']; await new Promise(r => requestAnimationFrame(r)); }
              return [...viu]; }""", [minuto, agacha, longe])
        n = passa(60, True, 330); d = passa(700, False, 330)
        ok(n and set(n) <= {'espera', 'some'} and 'espera' in n, f'de noite, agachado e longe da corda, dá para passar sem ninguém ver {n}')
        ok('chama' in d or 'fala' in d, f'de dia e em pé, no mesmo caminho, eles veem {d}')
    if tem('viagem'):
        n = e("async () => { const V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0], T = await import('./terras.js?' + V); window.PTS = []; for (const r of T.ESTRADAS_NOVAS) for (let i = 1, l = 0; i < r.pts.length; i++) { const [a, b] = r.pts[i - 1], [c, d] = r.pts[i]; l += Math.hypot(c - a, d - b); if (l > 4200) { l = 0; PTS.push([c, d]); } } return PTS.length; }")
        r = e("""async () => { const m = __mvp, out = []; let maxF = 0; m.eu.furtivo = 999; for (const [x, y] of PTS) { ir(x, y); m.eu.ifr = 99; const t = performance.now(); let q = 0; while (performance.now() - t < 330) { await new Promise(requestAnimationFrame); q++; } maxF = Math.max(maxF, m.ARTE.estado().length); out.push([q * 3, Math.round(x), Math.round(y), isFinite(m.eu.x) && Math.hypot(m.eu.x - x, m.eu.y - y) < 200]); } return { out, maxF }; }""")
        f = sorted(q[0] for q in r['out']); ok(all(q[3] for q in r['out']) and r['maxF'] <= 45, f"viagem pelas estradas novas: {n} paradas sem travar, folhas abertas no máximo {r['maxF']}"); print('     quadros por segundo: pior', f[:4], 'meio', f[len(f) // 2], min(r['out'])[:3])
    if tem('abrigo'):
        r = e("""async () => { const m = __mvp, out = {}; for (const n of ['paredao', 'agulha', 'maquina_parada', 'carroca', 'casa_rocha', 'predio_engolido', 'arvore']) { const c = m.M.terras.todas.find(q => q.nome === n && !q.oculto); if (!c) { out[n] = 'não tem'; continue; } const k = c.caixas && c.caixas[0], q = k ? { x: c.x + k[0] + k[2] + 60, y: c.y + k[1] + k[3] / 2 } : { x: c.x + (c.raio || 60) + 90, y: c.y }; ir(q.x, q.y); const t = m.G.t, ate = performance.now() + 5000; do await new Promise(r => setTimeout(r, 60)); while (m.G.t - t < .35 && performance.now() < ate); out[n] = m.abrigado(); }
          return out; }"""); ok(all(v is True for v in r.values()), f'o cenário novo abriga da tempestade {r}')
        r = e("""() => { const m = __mvp; ir(57000, 21000); m.G.achados.length = 0; for (let i = 0; i < 12; i++) { m.G.dia++; m.repoeAchados(); } const d = m.G.achados.map(a => Math.hypot(a.x - m.eu.x, a.y - m.eu.y)); return [d.length, d.filter(q => q < 6600).length, Math.round(Math.min(...d))]; }""")
        ok(r[1] >= 4 and r[2] > 900, f'os achados aparecem no caminho de quem viaja, nunca à vista {r}')
    if tem('riquezas'):
        # o cacto: com lâmina dá dois miolos, com a mão um só e um espinho; o miolo mata um pouco da sede
        r = e("""async () => { const m = __mvp, g = m.eu.corpo.grade, T = [...new Set([...m.M.coisas, ...m.M.terras.todas])], l = T.filter(c => c.oque === 'cacto' && !c.oculto), o = { todos: l.length === T.filter(c => c.nome === 'cacto').length, n: l.length }; m.eu.furtivo = 999; m.eu.corpo.eq.arma1 = m.eu.corpo.eq.arma2 = null;
          for (const [k, c] of [['mao', l[0]], ['faca', l[1]]]) { g.l.length = 0; if (k === 'faca') m.guardaIt(g, m.novoItem('faca')); m.eu.vida = .8; ir(c.x + 6, c.y + 62); m.eu.ang = 0; m.eu.dir = 4; await new Promise(r => setTimeout(r, 400)); o[k] = [m.interativos().includes(c), m.rotulo ? m.rotulo(c) : '']; m.usa(c); o[k].push(m.conta(g, 'miolo'), +m.eu.vida.toFixed(2), m.interativos().includes(c)); }
          m.eu.need.sede = .6; m.usaItem(g.l.find(e => e.it.id === 'miolo')); await new Promise(r => setTimeout(r, 3000)); o.sede = +m.eu.need.sede.toFixed(2); m.eu.vida = 1; return o; }""")
        ok(r['todos'] and r['n'] > 50 and r['mao'][0] and r['mao'][2] == 1 and r['mao'][3] < .99 and r['faca'][2] == 2 and r['faca'][3] >= .99 and not r['faca'][4] and r['sede'] < .45, f'todo cacto dá para cortar {r}'); pg.screenshot(path='../../tests/out/mvp/cacto.png')
        for q, dica in (('madeira', 'Cortar madeira'), ('remedio', 'Tirar casca'), ('madreperola', 'Procurar no coral')):
            r = e("""async q => { const m = __mvp, l = m.M.terras.todas.filter(c => c.oque === q), g = m.eu.corpo.grade; let n = 0; window.ALVO = []; m.eu.furtivo = 999; g.l.length = 0; m.guardaIt(g, m.novoItem('faca'));
              for (const c of l.slice(0, 14)) { ir(c.x + 6, c.y + 62); m.eu.ang = 0; m.eu.dir = 4; m.eu.fol = 1; await new Promise(r => setTimeout(r, 260)); const d = m.G.dica || m.G.perto; if (!m.interativos) return 'sem interativos'; const alvo = m.interativos().find(k => k === c); if (!alvo) continue; ALVO.push(c); m.usa(c); n++; }
              return [l.length, n, m.conta(g, q) + m.G.noChao.filter(c => c.id === q).length, ALVO.length && !m.interativos().includes(ALVO[ALVO.length - 1])]; }""", q); ok(r[0] > 40 and r[1] >= 8 and r[2] >= 2 and r[3], f'{q}: dá para colher, e a mesma planta não dá duas vezes no dia {r}')
        r = e("""() => { const m = __mvp, c = ALVO[ALVO.length - 1], out = [m.interativos().includes(c)]; const d = JSON.parse(JSON.stringify(m.dadosSave())); m.aplicaSave(d); out.push(Object.keys(m.G.colheu).length > 0); m.G.dia += 5; ir(c.x + 6, c.y + 62); out.push(m.interativos().includes(c)); return out; }""")
        pg.wait_for_timeout(300); r[2] = e("__mvp.interativos().includes(ALVO[ALVO.length - 1])"); ok(r == [False, True, True], f'o que foi colhido fica no save e volta depois de uns dias {r}')
        r = e("""() => { const m = __mvp, g = m.eu.corpo.grade; g.l.length = 0; m.guarda(g, 'remedio', 2); m.eu.vida = .5; m.eu.sangra = .2; m.eu.ferida.pernas = .6; m.usaItem(g.l[0]); const a = [m.eu.vida, m.eu.sangra, m.eu.ferida.pernas, m.conta(g, 'remedio')]; m.eu.vida = 1; m.eu.sangra = 0; m.eu.ferida = { cabeca: 0, tronco: 0, pernas: 0 }; m.usaItem(g.l[0]); return [...a, m.conta(g, 'remedio')]; }""")
        ok(r[0] > .68 and r[1] == 0 and r[2] < .3 and r[3] == 1 and r[4] == 1, f'a casca-amarga cura, e não se gasta à toa {r}')
        def bento():
            e("() => { const m = __mvp, c = m.cidadao('bento'); m.G.min = 660; ir(c.x, c.y + 60); m.falaCidadao(c); }"); return ate_op()
        def ate_op():
            for _ in range(10):
                if e('!!__mvp.G.menu'): break
                pg.keyboard.press('e'); pg.wait_for_timeout(200)
            return e('__mvp.G.menu ? __mvp.G.menu.opcoes.map(o => o.txt) : []')
        def escolhe(t): e("t => { const o = __mvp.G.menu.opcoes.find(o => o.txt.startsWith(t)); __mvp.fechaMenu(); o.f(); }", t); pg.wait_for_timeout(250); return ate_op()
        a = bento(); e("() => { const m = __mvp; m.guarda(m.eu.corpo.grade, 'ferroCeu', 3); m.eu.corpo.cunhas = 250; }"); b2 = bento(); c = escolhe('Mostrar o ferro'); escolhe('Um sabre'); d = e("[__mvp.conta(__mvp.eu.corpo.grade, 'ferroCeu'), __mvp.eu.corpo.cunhas, __mvp.G.lendas.obra && __mvp.G.lendas.obra.k]")
        ok(not any('céu' in x for x in a) and any('céu' in x for x in b2) and len(c) == 4 and d == [0, 10, 'meiaNoite'], f'o Bento só fala do ferro do céu para quem tem um {c} {d}')
        f = bento(); e("() => { const m = __mvp; m.aplicaSave(JSON.parse(JSON.stringify(m.dadosSave()))); m.G.dia += 2; }"); h = bento(); escolhe('Buscar'); r = e("() => { const m = __mvp, l = [...m.eu.corpo.grade.l.map(x => x.it), m.eu.corpo.eq.arma1, m.eu.corpo.eq.arma2].filter(x => x && x.lend === 'meiaNoite'); return [l.length, l[0] && m.nomeIt(l[0]), m.G.lendas.meiaNoite, !m.G.lendas.obra]; }")
        ok('Perguntar da arma preta' in f and 'Buscar a arma preta' in h and r == [1, 'Meia-Noite', 1, True], f'dois dias depois a arma está pronta, uma só de cada {r}')
    if tem('feras'):
        r = e("""async () => { const m = __mvp, out = {}, F = {}; for (const f of m.FERAS) if (!F[f.fera]) F[f.fera] = f;
          for (const n in F) { if (!m.ARTE.BICHOS[n]) continue; const f = F[n]; ir(f.x, f.y + 260); m.eu.furtivo = 999; for (let i = 0; i < 30 && !m.ARTE.estado().some(([a, p]) => a === n && p); i++) await new Promise(r => setTimeout(r, 100)); out[n] = m.ARTE.estado().some(([a, p]) => a === n && p); } return out; }""")
        ok(all(r.values()), f"os {len(r)} animais têm desenho no jogo {[k for k, v in r.items() if not v]}")
    if tem('save'):
        r = e("""() => { const m = __mvp; ir(54040, 51600); m.eu.corpo.cunhas = 77; m.G.can.ovos = 1; const d = JSON.parse(JSON.stringify(m.dadosSave())); ir(3000, 3000); m.eu.corpo.cunhas = 1; m.aplicaSave(d); return [Math.round(m.eu.x), m.eu.corpo.cunhas, m.G.can.ovos, JSON.stringify(d).length]; }""")
        ok(r[:3] == [54040, 77, 1] and r[3] < 400000, f'salvar e carregar nas terras novas {r}')
    erros = [x for x in erros if not x.startswith('Failed to load') or '.js' in x]
    ok(not erros, f'zero erros no console {erros[:4]}'); print('FALHAS', falhas); b.close(); sys.exit(1 if falhas else 0)
