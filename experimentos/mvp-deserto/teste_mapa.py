"""O mapa maior (v56): estradas livres, lugares, gente nova, Cânions, pedágio, bichos novos e save antigo.
Uso: python3 teste_mapa.py [porta] [estradas|gente|canions|bandos|feras|save]  (sem a parte, roda todas). Fotos em fotos/mapa_*.png."""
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
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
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
            e("q => { const c = __mvp.gente.find(g => g.id === q); ir(c.x, c.y + 70); __mvp.eu.corpo.cunhas = 40; if (q === 'abade') { __mvp.eu.vida = .4; __mvp.eu.sangra = .1; } }", q); pg.wait_for_timeout(1200); foto(q)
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
    if tem('feras'):
        r = e("""async () => { const m = __mvp, out = {}, F = {}; for (const f of m.FERAS) if (!F[f.fera]) F[f.fera] = f;
          for (const n in F) { if (!m.ARTE.BICHOS[n]) continue; const f = F[n]; ir(f.x, f.y + 260); m.eu.furtivo = 999; for (let i = 0; i < 30 && !m.ARTE.estado().some(([a, p]) => a === n && p); i++) await new Promise(r => setTimeout(r, 100)); out[n] = m.ARTE.estado().some(([a, p]) => a === n && p); } return out; }""")
        ok(all(r.values()), f"os {len(r)} animais têm desenho no jogo {[k for k, v in r.items() if not v]}")
    if tem('save'):
        r = e("""() => { const m = __mvp; ir(56540, 34100); m.eu.corpo.cunhas = 77; m.G.can.ovos = 1; const d = JSON.parse(JSON.stringify(m.dadosSave())); ir(3000, 3000); m.eu.corpo.cunhas = 1; m.aplicaSave(d); return [Math.round(m.eu.x), m.eu.corpo.cunhas, m.G.can.ovos, JSON.stringify(d).length]; }""")
        ok(r[:3] == [56540, 77, 1] and r[3] < 400000, f'salvar e carregar nas terras novas {r}')
    erros = [x for x in erros if not x.startswith('Failed to load') or '.js' in x]
    ok(not erros, f'zero erros no console {erros[:4]}'); print('FALHAS', falhas); b.close(); sys.exit(1 if falhas else 0)
