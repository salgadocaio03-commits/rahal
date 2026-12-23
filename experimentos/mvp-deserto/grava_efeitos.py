"""Grava e mede os efeitos de efeitos.js com o som.js de verdade e o relógio acelerado, sem abrir o jogo.
Uso: python3 grava_efeitos.py PASTA [grupo ...]. A lista de amostras está em efeitos_amostras.json: grupo -> [[título, segundos, eco, código], ...]
No código: E = efeitos, C = continuo, S = som.js, t = segundos desde o começo, em(q, f) = roda f uma vez no instante q. Roda a cada 50 ms."""
import sys, json, wave, base64, pathlib, http.server, threading, functools
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
JS = """async ([dura, eco, codigo, semente]) => {
  let s = semente; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const SR = 44100, ctx = new OfflineAudioContext(2, SR * dura, SR); let nos = 0;
  for (const f of ['createOscillator', 'createBufferSource']) { const v = ctx[f].bind(ctx); ctx[f] = () => { nos++; return v(); }; }
  window.AudioContext = function () { return ctx; }; window.setInterval = () => 1;
  const S = await import('./som.js?v=62'), M = await import('./efeitos.js?v=62'); S.ligaSom(); S.volumes({ musica: 0, efeitos: 1, ambiente: 1 }); S.ecoa(eco);
  M.ligaEfeitos(S.pecas()); let a = performance.now(); M.aquece(); const aquece = performance.now() - a, E = M.efeitos, C = M.continuo, feito = new Set(); let js = 0, maior = 0;
  nos = 0; const f = new Function('E', 'C', 'S', 't', 'em', codigo), passo = t => { let i = 0; const a = performance.now(); f(E, C, S, t, (q, g) => { const n = i++; if (t >= q && !feito.has(n)) { feito.add(n); g(); } }); const d = performance.now() - a; js += d; maior = Math.max(maior, d); };
  passo(0); for (let i = 1; i * 0.05 < dura; i++) ctx.suspend(Math.round(i * 0.05 * SR / 128) * 128 / SR).then(() => { passo(i * 0.05); ctx.resume(); });
  a = performance.now(); const b = await ctx.startRendering(), ms = performance.now() - a, L = b.getChannelData(0), R = b.getChannelData(1), o = new Int16Array(L.length * 2); let pico = 0, ruim = 0;
  for (let j = 0; j < L.length; j++) { if (!isFinite(L[j] + R[j])) ruim++; pico = Math.max(pico, Math.abs(L[j]), Math.abs(R[j])); o[2 * j] = Math.max(-1, Math.min(1, L[j])) * 32767; o[2 * j + 1] = Math.max(-1, Math.min(1, R[j])) * 32767; }
  const u = new Uint8Array(o.buffer); let q = ''; for (let j = 0; j < u.length; j += 32768) q += String.fromCharCode(...u.subarray(j, j + 32768));
  return { pcm: btoa(q), pico, ruim, ms, js, maior, aquece, nos, fim: M.tocando() };
}"""
pasta = pathlib.Path(sys.argv[1]); pasta.mkdir(parents=True, exist_ok=True); GR = json.loads((AQUI / 'efeitos_amostras.json').read_text())
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(AQUI))); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); erros = []
    for g in sys.argv[2:] or GR:
        for n, (tit, dur, eco, cod) in enumerate(GR[g]):
            pg = nav.new_page(); pg.on('pageerror', lambda e: erros.append(f'{tit}: {e}')); pg.goto(f'http://127.0.0.1:{srv.server_port}/LEIAME.md')
            try: v = pg.evaluate(JS, [dur, eco, cod, 11 + n])
            except Exception as e: erros.append(f'{tit}: {str(e)[:300]}'); pg.close(); continue
            pg.close()
            with wave.open(str(pasta / f'{g}-{n:02d}.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(base64.b64decode(v['pcm']))
            print(f"{g}-{n:02d} {tit[:44]:44} pico {v['pico']:.2f} | conta {v['ms'] / dur / 10:4.1f}% | maior passo {v['maior']:.1f} ms | aquece {v['aquece']:.0f} ms | {v['nos']} vozes{' | NÚMERO RUIM' if v['ruim'] else ''}{' | sobrou ' + str(v['fim']) if v['fim'] else ''}", flush=True)
    print('erros:', erros or 'nenhum'); nav.close()
