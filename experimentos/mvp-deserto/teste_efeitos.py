"""Toca todos os efeitos de efeitos.js com o jogo aberto e o relógio de verdade: sem erro, sem engasgo e sem sobrar som ligado.
Uso: python3 teste_efeitos.py   (uns 50 s). O jogo ainda não usa o efeitos.js: o teste carrega por fora."""
import http.server, threading, functools, pathlib, sys
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).resolve().parents[2]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
JS = """async () => {
  __mvp.pausaTeste = true; const S = await import('./som.js?v=62'), M = await import('./efeitos.js?v=62'), E = M.efeitos, C = M.continuo, dorme = ms => new Promise(r => setTimeout(r, ms)), falhas = [], tempo = [];
  const p = S.pecas(); if (!p) return { falhas: ['o som não ligou'] };
  M.ligaEfeitos(p); M.aquece(); let vivos = 0, total = 0, meu = false;   // só conta o que o efeitos.js cria, não o ambiente do jogo
  const faz = f => { meu = true; try { f(); } finally { meu = false; } };
  for (const f of ['createOscillator', 'createBufferSource']) { const v = p.AC[f].bind(p.AC); p.AC[f] = () => { const n = v(); if (meu) { vivos++; total++; n.addEventListener('ended', () => vivos--); } return n; }; }
  const casos = { pedraBate: [['areia'], ['pedra'], ['madeira'], ['metal'], ['corpo']], escudoBloqueia: [[0.2, 'flecha'], [0.3, 'corte'], [1, 'pancada']], soqueiraAcerta: [[], [true]], furadorAcerta: [[], [true]], facasAcertam: [[], [true]], correnteAcerta: [[], [1, true]], hasteFinca: [[], ['pedra']], veste: ['pano', 'feltro', 'muda', 'mascara', 'lastro', 'armacao', 'odre'].map(x => [x]), paCava: ['areia', 'terra', 'sal', 'pedra'].map(x => [x]), passoDuna: [[], [true, 'pedra']], raio: [[0], [0.45], [1]] };
  let n = 0; for (const nome in E) for (const a of casos[nome] || [[]]) { S.lado(Math.random() * 2 - 1); const t = performance.now(); try { faz(() => E[nome](...a)); n++; } catch (e) { falhas.push(nome + ': ' + e.message); } tempo.push([performance.now() - t, nome]); S.lado(0); await dorme(110); }
  for (const nome in C) { try { for (let i = 0; i < 25; i++) { faz(() => C[nome](Math.min(1, i / 12), 0.3)); await dorme(16); } for (let i = 0; i < 70; i++) { faz(() => C[nome](0)); await dorme(50); } } catch (e) { falhas.push(nome + ': ' + e.message); } }
  if (M.tocando().length) falhas.push('sobrou: ' + M.tocando()); await dorme(1500); if (vivos) falhas.push(vivos + ' sons ficaram ligados');
  tempo.sort((a, b) => b[0] - a[0]); return { falhas, n, duram: Object.keys(C).length, total, tempo: tempo.slice(0, 3).map(x => x[1] + ' ' + x[0].toFixed(1) + ' ms'), estado: p.AC.state };
}"""
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--autoplay-policy=no-user-gesture-required']); pg = nav.new_page(); er = []
    pg.on('pageerror', lambda x: er.append(str(x))); pg.on('console', lambda m: m.type == 'error' and er.append(m.text))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000)
    for _ in range(14):
        if pg.evaluate('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if pg.evaluate('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
    r = pg.evaluate(JS); print(r, '\nerros no console:', er or 'nenhum'); nav.close()
ruim = r['falhas'] or er; print('FALHOU' if ruim else 'TUDO CERTO'); sys.exit(1 if ruim else 0)
