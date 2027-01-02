"""Personagens com desenho próprio (arte/gente), o herói em camadas (arte/heroi) e as armas nítidas (arte/armas).
Uso: python3 teste_gente.py [porta] [arquivos|rua|luta|heroi|memoria]   (sem a parte, roda todas). Fotos em fotos/."""
import json, os, sys
TMP = 'fotos/_t%d.png' % os.getpid()   # um por processo: duas partes podem rodar juntas
from PIL import Image
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI); os.makedirs('fotos', exist_ok=True)
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; PARTE = sys.argv[2] if len(sys.argv) > 2 else ''
falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
def parte(n): return PARTE in ('', n)
RACAS = ['humano', 'escamado', 'casco']
CAMADAS = ['base', 'trapo', 'botasAltas', 'topo', 'camisa', 'sandalia', 'tunica', 'calca', 'botas', 'mochila', 'grevas', 'colete', 'jaqueta', 'placas', 'sobretudo']
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:200] + ' ' + (m.location or {}).get('url', '')[-60:]))
    pg.goto(f'http://localhost:{PORTA}/'); pg.wait_for_function('window.__mvp', timeout=60000); pg.evaluate("() => { __mvp.TELA.zoom = 2; dispatchEvent(new Event('resize')); }"); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(500)
    e("""() => { const m = __mvp; m.G.min = 11 * 60; m.eu.furtivo = 99; m.eu.ifr = 99; m.OPC && (m.G.torm = 0);
      window.calmo = () => { m.eu.need = { fome: 0, sede: 0, sono: 0 }; Object.assign(m.eu, { vida: 1, caido: false, furtivo: 99, ifr: 99 }); m.fechaMenu(); m.G.fala && m.fechaFala(); }; }""")
    com = e('[...__mvp.ARTE.COM_ARTE]')
    if parte('arquivos'):
        def le(c):
            try:
                i = json.load(open(c + '.json')); im = Image.open(c + '.png'); return i, im.size
            except Exception as x: return None, str(x)[:80]
        def le_png(c): return Image.open(c).size if os.path.exists(c) else (0, 0)
        ruins, faltam, fora, mb = [], [], [], {}
        for n in com:
            i, t = le('arte/gente/' + n)
            if not i: faltam.append(n); continue
            mb[n] = t[0] * t[1] * 4 / 1e6
            gs = i.get('grupos') or [''] * len(i['colunas']); tam = {g: t if not g else le_png(f'arte/gente/{n}_{g}.png') for g in set(gs)}   # quem luta tem a folha repartida
            if any(q[0] + q[2] > tam[gs[int(k.split(',')[1])]][0] or q[1] + q[3] > tam[gs[int(k.split(',')[1])]][1] for k, q in i['quadros'].items()): fora.append(n)
            if not {'parado', 'passo1', 'passo8', 'caido'} <= set(i['colunas']) or any(f'{l},{c}' not in i['quadros'] for l in range(8) for c, q in enumerate(i['colunas']) if q != 'caido'): ruins.append(n)
        ok(not faltam, f'os {len(com)} personagens têm a folha pronta {faltam}'); ok(not ruins, f'cada folha tem os quadros nas oito direções {ruins}'); ok(not fora, f'nenhum recorte sai da folha {fora}')
        luta = e("[...new Set(__mvp.bandidos.filter(b => !b.fera).map(b => b.arte))]")
        sem = [n for n in luta if (le('arte/gente/' + n)[0] or {'colunas': []})['colunas'].count('golpe2') == 0]
        ok(not sem, f'quem luta tem os quadros de golpe {sem}')
        if mb: print(f'     maior folha aberta: {max(mb, key=mb.get)} {max(mb.values()):.0f} MB; média {sum(mb.values())/len(mb):.0f} MB')
        for rc in ['andarilho', *RACAS[1:]]:   # a roupa do Humano mora em andarilho_
            i = le('arte/heroi/' + rc + '_base')[0]; info = json.load(open(f'arte/heroi/{rc}.json')) if os.path.exists(f'arte/heroi/{rc}.json') else None
            falta = [c for c in CAMADAS if not le(f'arte/heroi/{rc}_{c}')[0]]
            ok(info and not falta, f'{rc}: todas as camadas prontas {falta}')
    if parte('rua'):
        sem = e("(() => { const r = {}; for (const c of __mvp.gente) if (!c.arte && !c.cara && !c.fera && !c.bicho && c !== __mvp.eu && !c.nosso) r[c.nome] = c.folha; return r; })()")
        humanos = {k: v for k, v in sem.items() if v in ('andarilho', 'zuleica', 'celeste', 'bandido', 'escamado', 'casco', 'joca') and k not in ('Soldado', 'Alguém à espera')}   # os da facção (faccoes.js) só ganham a cara quando aparecem
        ok(not humanos, f'toda pessoa do mundo tem desenho próprio {humanos}')
        # fotografa cada um onde vive, em mosaico
        quem = e("[...new Set(__mvp.gente.filter(c => c.arte).map(c => c.arte))]"); tiras = []
        for n in quem:
            e("""n => { const m = __mvp; calmo(); m.gente.forEach(c => { if (c.arte === n && c.foto !== 0) c.foto = 1; });
              const c = m.gente.find(c => c.arte === n && !c.oculto && !c.caido) || m.gente.find(c => c.arte === n); c.oculto = false; window.C0 = c;
              Object.assign(m.eu, { sub: !!c.sub, x: c.x - 120, y: c.y + 30 }); m.cam.x = c.x - (innerWidth / m.TELA.esc) / 2; m.cam.y = c.y - (innerHeight / m.TELA.esc) / 2; m.ARTE.pede(n, performance.now() / 1000); }""", n)
            for _ in range(60):
                if e("n => __mvp.ARTE.estado().some(([a, p]) => a === n && p) || __mvp.ARTE.falhou(n)", n): break
                pg.wait_for_timeout(60)
            pg.wait_for_timeout(120)
            q = e("(() => { const m = __mvp, c = C0, k = innerWidth / (innerWidth / m.TELA.esc); return [(c.x - m.cam.x) * k, (c.y - m.cam.y) * k, k, !!m.desenhoDe(c, 'parado', 0)]; })()")
            if not q[3]: ok(False, f'{n} não desenhou com a folha própria')
            f = TMP; pg.screenshot(path=f); im = Image.open(f).convert('RGB'); x, y = int(q[0]), int(q[1]); tiras.append((n, im.crop((x - 75, y - 150, x + 75, y + 30))))
        m = Image.new('RGB', (150 * 12, 180 * ((len(tiras) + 11) // 12)))
        for i, (n, t) in enumerate(tiras): m.paste(t, (150 * (i % 12), 180 * (i // 12)))
        m.save('fotos/gente_rua.png'); ok(len(tiras) >= 50, f'{len(tiras)} personagens diferentes fotografados (fotos/gente_rua.png)'); print('     ordem:', ' '.join(n for n, _ in tiras))
    if parte('luta'):
        bs = e("[...new Set(__mvp.bandidos.filter(b => b.arte).map(b => b.arte))]"); ruim = []
        for n in bs:
            r = e("""async n => { const m = __mvp, A = () => m.ARTE.pede(n, performance.now() / 1000); for (let i = 0; i < 80 && !A() && !(m.ARTE.falhou && m.ARTE.falhou(n)); i++) await new Promise(r => setTimeout(r, 40));
              const a = A(); if (!a) return 'sem folha'; const QS = ['parado', 'passo3', 'corre2', 'golpe1', 'golpe2', 'dano', 'caido'];
              return QS.filter(q => !m.ARTE.quadro(a, q, 0)).join(); }""", n)
            if r: ruim.append(n + ': ' + r)
        ok(not ruim, f'{len(bs)} lutadores têm todos os quadros de luta {ruim}')
        # quem cai deixa no chão o corpo com a cara dele
        r = e("""async () => { const m = __mvp, b = m.bandidos.find(b => b.arte === 'brasa'); calmo(); m.eu.sub = false; m.eu.x = b.x - 150; m.eu.y = b.y; m.derruba(b, m.eu); await new Promise(r => setTimeout(r, 1200)); m.deixaCarcaca(b); await new Promise(r => setTimeout(r, 1200));
          m.cam.x = b.x - (innerWidth / m.TELA.esc) / 2; m.cam.y = b.y - (innerHeight / m.TELA.esc) / 2; const c = m.G.carcacas.at(-1); return c && c.arte; }""")
        pg.wait_for_timeout(300); pg.screenshot(path='fotos/gente_corpo.png'); ok(r == 'brasa', f'o corpo no chão é o do Brasa, não o de um bandido qualquer ({r})')
        n = e("""() => { const m = __mvp, b = m.bandidos.find(b => b.nome === 'Dente-de-Ferro'); const antes = b.arte; b.nome = 'Zé Faísca'; m.caraDe(b); const d = b.arte; b.nome = 'Dente-de-Ferro'; m.caraDe(b); return [antes, d, b.arte]; }""")
        ok(n == ['dente', 'ze_faisca', 'dente'], f'quando o procurado muda, a cara muda junto {n}')
    if parte('heroi'):
        LOOKS = [{}, {'tronco': 'bata', 'pes': 'sandalias'}, {'tronco': 'colete', 'pernas': 'calca', 'pes': 'botas'}, {'tronco': 'jaqueta', 'pernas': 'grevas', 'pes': 'botasCano', 'cabeca': 'chapeu', 'mochila': 'mochCouro'}, {'tronco': 'placas', 'pernas': 'grevas', 'pes': 'botas', 'cabeca': 'capacete'}, {'tronco': 'tunica', 'pernas': 'calca', 'pes': 'sandalias', 'cabeca': 'turbante', 'mochila': 'bolsos'}, {'tronco': 'sobretudo', 'pernas': 'calca', 'pes': 'botasCano', 'cabeca': 'capuz', 'mochila': 'mochLona'}]
        ids = set(e('Object.keys(__mvp.ITENS)')); print('     peças que não existem:', {v for l in LOOKS for v in l.values()} - ids)
        P = ['baixo', 'direita', 'cima']; Q = [('parado', 0), ('passo3', 2), ('parado', 4), ('golpe2', 1), ('corre3', 6), ('rola2', 2), ('agachado', 0), ('caido', 0)]
        for rc in (sys.argv[3:] or RACAS):
            m = Image.new('RGB', (170 * len(Q), 200 * len(LOOKS)), (214, 170, 112)); lentos = []
            for li, L in enumerate(LOOKS):
                L = {k: v for k, v in L.items() if v in ids}
                r = e("""async ([rc, L]) => { const m = __mvp, q = m.eu.corpo.eq; calmo(); m.eu.folha = rc === 'humano' ? 'andarilho' : rc; m.eu.raca = rc; if (m.eu.cara.raca !== rc) m.eu.cara = { ...m.AP.PRONTOS[{ humano: 0, escamado: 4, casco: 8 }[rc]] }; for (const s of ['tronco', 'pernas', 'pes', 'cabeca', 'mochila']) q[s] = L[s] ? m.novoItem(L[s]) : null; q.pernas = q.pernas || m.novoItem('tanga');
                  const t0 = performance.now(); for (let i = 0; i < 160; i++) { const u = m.vesteEu(); if (u && u.raca === m.corpoEu() && m.HEROI.estado().chegou) return [u.camadas, performance.now() - t0]; await new Promise(r => setTimeout(r, 40)); } return null; }""", [rc, L])
                if not r: ok(False, f'{rc}: a roupa {L} não chegou'); continue
                lentos.append(r[1])
                for qi, (q, d) in enumerate(Q):
                    url = e("""([q, d]) => { const m = __mvp, c = document.createElement('canvas'); c.width = 340; c.height = 400; const g = c.getContext('2d'); g.setTransform(2, 0, 0, 2, 0, 0); g.imageSmoothingEnabled = false; const D = m.desenhoDe(m.eu, q, d); if (!D) return null; m.ARTE.desenha(g, D.A, D.k, 85, 170); m.desenhaExtras && m.desenhaExtras(g, m.eu.corpo, q, d, 85, 170, false, null, D.anc); return c.toDataURL(); }""", [q, d])
                    if not url: ok(False, f'{rc}: falta o quadro {q} {d}'); continue
                    import base64, io
                    im = Image.open(io.BytesIO(base64.b64decode(url.split(',')[1]))).convert('RGBA').resize((170, 200), Image.LANCZOS); m.paste(im, (170 * qi, 200 * li), im)
            m.save(f'fotos/heroi_{rc}.png'); ok(len(lentos) == len(LOOKS), f'{rc}: {len(lentos)} roupas montadas em 8 poses (fotos/heroi_{rc}.png); troca de roupa em até {max(lentos or [0]):.0f} ms')
    if parte('memoria'):
        r = e("""async () => { const m = __mvp, t = performance.now(); let q = 0, pior = 0, ult = t; calmo(); const L = m.gente.filter(c => c.arte && !c.oculto && !c.sub);
          for (let i = 0; i < 60; i++) { const c = L[(i * 7) % L.length]; calmo(); Object.assign(m.eu, { sub: false, x: c.x - 90, y: c.y + 20 }); m.cam.x = c.x - 600; m.cam.y = c.y - 300; await new Promise(r => setTimeout(r, 400)); pior = Math.max(pior, m.ARTE.estado().length); } return [pior, m.ARTE.estado().length, m.HEROI.estado()]; }""")
        ok(r[0] <= 54, f'folhas guardadas: no máximo {r[0]} de uma vez, {r[1]} no fim; herói {r[2]}')
    ruins = [x for x in erros if 'favicon' not in x]
    ok(not ruins, f'zero erros no console {ruins[:4]}')
    b.close()
if os.path.exists(TMP): os.remove(TMP)
print('FALHAS:', falhas); sys.exit(1 if falhas else 0)
