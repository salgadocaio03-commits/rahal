"""O jogo nunca pode travar nem prender você. Um robô joga sozinho, apertando de tudo em todo lugar, com o grupo todo junto, e de tempos em
tempos solta os botões e confere: dá para fechar o que está aberto, dá para andar, ninguém do grupo sumiu, nenhum número quebrou, nenhum erro.
    python3 teste_sem_travar.py [8000] [semente=1] [horas=6] [save=arquivo.json] [falta=1: sem braço ou perna, sempre trocando]     (horas do relógio do jogo; o jogo anda acelerado)"""
import json, sys, time
from playwright.sync_api import sync_playwright
A = sys.argv[1:]; PORTA = next((a for a in A if a.isdigit()), '8000'); V = dict(a.split('=', 1) for a in A if '=' in a)
SEM = int(V.get('semente', 1)); HORAS = float(V.get('horas', 6)); falhas = 0
def ok(c, t):
    global falhas; print(('OK    ' if c else 'FALHA ') + t, flush=True); falhas += not c

ROBO = r"""async ([sem, save]) => {
  const m = window.m = __mvp, v = [...document.scripts].map(s => s.src).join().match(/v=\d+/)[0]; m.pausaTeste = true;
  const N = await import('./entrada.js?' + v), W = await import('./mundo.js?' + v), T = await import('./terras.js?' + v), I = await import('./itens.js?' + v);
  let s = sem * 7919; const r = window.rr = () => (s = (s * 16807) % 2147483647) / 2147483647, um = l => l[r() * l.length | 0]; Math.random = r;
  const LUG = Object.values({ ...W.LUGAR, ...T.LUGARES_NOVOS }).filter(l => l.x), E = N.E; m.OPC.musica = false; E.usaPad = false;
  if (save) { m.aplicaSave(save); m.G.modo = 'jogo'; }
  window.grupo = () => { for (const j of m.NOSSOS) if (j.preso) Object.assign(j, { preso: false, modo: 'segue' }); Object.assign(m.CAO, { dono: true, modo: 'segue', confia: 2 }); m.eu.corpo.cunhas += 0; I.guarda(m.eu.corpo.grade, 'cunha', 300); for (const x of ['pa', 'picareta', 'trapos', 'pao', 'cantil']) I.guarda(m.eu.corpo.grade, x, 1); };
  grupo();
  const teclas = ['KeyJ', 'KeyK', 'KeyL', 'KeyE', 'KeyE', 'KeyE', 'KeyQ', 'KeyF', 'KeyR', 'KeyC', 'KeyO', 'KeyB', 'KeyG', 'KeyH', 'KeyT', 'KeyX', 'KeyZ', 'KeyV', 'Space', 'Tab', 'KeyM', 'KeyI', 'Enter', 'Enter', 'Escape', 'Escape', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Digit1', 'Digit2', 'Digit3', 'Digit4', 'ControlLeft'], and = ['KeyW', 'KeyA', 'KeyS', 'KeyD'];
  window.HIST = []; window.ERR = []; window.VISTO = {}; let n = 0;
  const p = k => { for (let i = 0; i < k; i++) { m.passo(1 / 60); m.limpaToques(); if (++n % 40 === 0) m.desenha(); } };
  const tenta = f => { try { f(); } catch (e) { const t = String(e.stack || e).slice(0, 500); if (!ERR.some(x => x.t === t)) ERR.push({ t, h: HIST.slice(-8) }); } };
  window.foto = () => ({ modo: m.G.modo, dia: m.G.dia, min: Math.round(m.G.min), x: Math.round(m.eu.x), y: Math.round(m.eu.y), sub: m.eu.sub, estado: m.eu.estado, acao: m.eu.acao && m.eu.acao.tipo || !!m.eu.acao, evento: m.G.evento && m.G.evento.tipo, menu: m.G.menu && (m.G.menu.titulo || 'sim'), fala: m.G.fala && m.G.fala.quem, painel: m.PN.aberto, caido: !!m.eu.caido, carrega: !!m.eu.carrega, monta: !!m.G.monta, peso: Math.round(I.pesoTotal(m.eu.corpo)), fol: +m.eu.fol.toFixed(2), membro: m.MEMB.passo ? +m.MEMB.passo(m.eu).toFixed(2) : 1, desmaio: m.eu.levado ? 'levado' : '', ops: m.G.menu ? m.G.menu.opcoes.map(o => o.txt).slice(0, 9) : 0, preso: m.G.dest && m.G.dest.preso && 'sim', casa: (W.casaEm(m.eu.x, m.eu.y) || {}).id || null });
  // um pedaço de jogo: vai a um lugar (às vezes), aperta de tudo e anda para qualquer lado
  window.joga = k => { for (let i = 0; i < k; i++) tenta(() => {
    if (r() < .05 && !m.eu.sub && m.G.modo === 'jogo' && !m.G.evento && !m.eu.caido && !(m.G.dest && m.G.dest.preso)) { const l = um(LUG), x = l.x + r() * 700 - 350, y = l.y + r() * 600 - 200; if (!W.casaEm(l.x, l.y) && y < 68000) { Object.assign(m.eu, { x, y }); for (const j of [...m.NOSSOS, m.CAO]) if (j.modo === 'segue') Object.assign(j, { x: x - 60, y: y + 30, sub: false }); m.empurra(m.eu); HIST.push('foi:' + (l.nome || '?')); } }
    const G = m.G; if (G.menu && G.menu.opcoes && r() < .8) { const o = um(G.menu.opcoes.filter(o => !o.off && !/abertura|in.cio|apagar|importar|exportar|carregar/i.test(o.txt))); if (o) { HIST.push('menu:' + o.txt); VISTO['op:' + o.txt.slice(0, 28)] = 1; if (!o.manter) m.fechaMenu(); o.f(); p(10); } }
    else if (G.fala && r() < .8) { E.apertou.add('KeyE'); p(12); return; }
    else if (G.modo === 'jogo' && !G.evento && !m.PN.aberto && !m.eu.caido && m.eu.estado === 'livre' && r() < .3) { const l = m.interativos().filter(c => !c.oculto && !!c.sub === !!m.eu.sub && Math.hypot(c.x - m.eu.x, c.y - m.eu.y) < 1600), c = l.length && um(l); if (c) { m.eu.x = c.x; m.eu.y = c.y + 34; m.empurra(m.eu); p(4); HIST.push('usa:' + (c.usa || c.nome || c.id)); VISTO['usa:' + (c.usa || c.id)] = 1; m.usa(c); p(20); } }
    if (r() < .02) G.min = r() * 1430;
    E.teclas.clear(); if (r() < .8) E.teclas.add(um(and)); if (r() < .4) E.teclas.add(um(and)); if (r() < .4) E.teclas.add('ShiftLeft'); if (r() < .1) E.teclas.add('KeyL');
    if (r() < .7) { const t = um(teclas); E.apertou.add(t); HIST.push(t); if (HIST.length > 60) HIST.shift(); }
    p(8 + (r() * 60 | 0)); const f = foto(); for (const k of ['estado', 'evento', 'menu', 'fala', 'casa']) if (f[k]) VISTO[k + ':' + f[k]] = 1; }); };
  // solta tudo, fecha tudo e tenta andar: em dez segundos, nalguma direção, tem que sair do lugar
  window.confere = () => { let mal = null; tenta(() => {
    const q = []; for (let i = 0; i < 80; i++) { E.teclas.clear(); const g = m.G; if (g.modo === 'jogo' && !g.menu && !g.fala && !m.PN.aberto && !m.BAS.aberto() && !m.SAB.aberto() && !g.evento && !g.monta && !m.eu.caido) break; E.apertou.add(g.evento ? 'Enter' : i < 30 && i % 5 === 2 ? 'Enter' : 'Escape'); p(15); if (i > 55) q.push(foto()); }
    const g = m.G; if (g.modo !== 'jogo' || g.menu || g.fala || m.PN.aberto || m.BAS.aberto() || m.SAB.aberto() || g.evento) { mal = ['não fecha', foto(), HIST.slice(-12)]; return; }
    if (g.dest && g.dest.preso) { if (++window.JAULA > 6) { window.JAULA = 0; g.dest.preso = null; } return; }   // preso na jaula é do jogo, e tem saídas testadas à parte
    let melhor = 0; const e0 = foto(); m.eu.vida = Math.max(m.eu.vida, .6); m.eu.sangra = 0; m.eu.agachado = false;   // agachado e com o dobro do peso ele anda 36 px em três segundos: devagar, não preso
    for (let v = 0; v < 2 && melhor < 45; v++) for (const a of and) { E.teclas.clear(); E.teclas.add(a); const x = m.eu.x, y = m.eu.y; let d = 0; for (let i = 0; i < 18; i++) { if (m.G.menu || m.G.fala || m.PN.aberto || m.SAB.aberto()) { E.apertou.add('Escape'); } p(10); d = Math.max(d, Math.hypot(m.eu.x - x, m.eu.y - y)); } melhor = Math.max(melhor, d); if (melhor > 45) break; }
    E.teclas.clear(); if (melhor < 45 && !m.G.evento && !(m.G.dest && m.G.dest.preso)) mal = ['não anda (' + Math.round(melhor) + ' px)', e0, foto(), HIST.slice(-12)];
    const torto = [m.eu, ...m.NOSSOS, m.CAO, ...m.bandidos, ...m.cidadaos, ...m.FERAS].find(o => !(isFinite(o.x) && isFinite(o.y) && (o.vida == null || isFinite(o.vida)))); if (torto) mal = ['número quebrado', torto.nome || torto.fera, torto.x, torto.y, torto.vida, HIST.slice(-12)];
  }); return mal; };
  window.JAULA = 0; window.vigora = () => { const n = m.eu.need; for (const k in n) n[k] = Math.min(n[k], .5); m.eu.vida = Math.max(m.eu.vida, .7); };
}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 960, 'height': 540}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:400]))
    pg.goto(f'http://localhost:{PORTA}/'); pg.wait_for_function('window.__mvp', timeout=90000); e = pg.evaluate
    for _ in range(20):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(300)
    pg.set_default_timeout(120000); e(ROBO, [SEM, json.load(open(V['save'])) if 'save' in V else None])
    t0 = time.time(); ini = e('m.G.dia*1440+m.G.min'); males = []; jogado = 0; lim = float(V.get('segundos', 1e9)); passos = 0
    while jogado < HORAS * 60 and time.time() - t0 < lim:
        if 'falta' in V: e('''k => { const g = m.G, n = ['coto', 'coto', 'pau', 'sucata', 'oficina', 'arca'], um = a => a[Math.random() * a.length | 0], f = () => ({ perna: Math.random() < .7 ? { l: um(['e', 'd']), p: um(n), uso: Math.random() * 1.1 } : null, braco: Math.random() < .5 ? { l: um(['e', 'd']), p: um(n) } : null, muleta: um([0, 0, 1, 2]), fio: Math.random() < .2 ? { p: um(['braco', 'perna']), ate: g.dia + g.min / 1440 + .05, tala: 0 } : null });
          if (k % 5 === 0 && !g.evento) { m.MEMB.comeca({ eu: f(), joca: f(), joca2: f() }); for (const o of [m.eu, ...m.NOSSOS]) m.MEMB.larga(o); m.guarda(m.eu.corpo.grade, um(['lenha', 'ossoLongo', 'trapos', 'oleo']), 2); m.eu.corpo.cunhas += 300; if (k % 10 === 0) { const j = m.joca; if (!m.eu.sub && !j.foi) Object.assign(j, { preso: false, modo: 'segue', caido: false, sub: false, x: m.eu.x + 40, y: m.eu.y }); if (m.MEMB.semPerna(m.eu) && m.eu.estado === 'livre') m.MEMB.leva(j); } } }''', passos)
        e('joga(12)'); mal = e('confere()'); e('vigora()'); passos += 1; jogado = e('m.G.dia*1440+m.G.min') - ini
        if mal:
            males.append(mal); print('   ', json.dumps(mal, ensure_ascii=False)[:900], flush=True)
            if len(males) > 12: break
            e("()=>{const m=__mvp;m.fechaFala();if(m.G.menu)m.fechaMenu();m.G.evento=null;m.G.modo='jogo';const l=m.LUGAR.poco;Object.assign(m.eu,{x:l.x+90,y:l.y+160,sub:false,estado:'livre',acao:null,caido:false})}")
    er = e('ERR'); vi = e('Object.keys(VISTO)')
    print(f'jogou {jogado / 1440:.1f} dias do jogo em {time.time() - t0:.0f} s ({passos} conferências); passou por {len(vi)} situações diferentes'); print('   ', ' '.join(vi)[:1500])
    ok(not males, f'nunca ficou preso nem com tela que não fecha {len(males)}'); ok(not er and not erros, f'sem erros {json.dumps(er, ensure_ascii=False)[:1800]} {erros[:3]}'); b.close()
sys.exit(1 if falhas else 0)
