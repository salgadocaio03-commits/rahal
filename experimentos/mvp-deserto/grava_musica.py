"""Grava e mede a música do jogo sem abrir o jogo: usa o som.js de verdade, com o relógio acelerado (AudioContext de mentira).
Uso: python3 grava_musica.py PASTA nome:roteiro:segundos:semente[:seco] ...
roteiro = trechos "modo/noite/lugar[/fundo]@inicio" separados por vírgula. Ex.: verde_dia:verde/0/verde@0:42:7
seco = só a música, sem vento nem bichos (para medir). Escreve WAV e imprime o tempo gasto para calcular."""
import sys, pathlib, base64, http.server, threading, functools
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
JS = """async ([roteiro, dura, semente, seco]) => {
  let s = semente >>> 0; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const SR = 44100, ctx = new OfflineAudioContext(2, SR * dura, SR); let nos = 0;
  for (const f of ['createOscillator', 'createBufferSource']) { const v = ctx[f].bind(ctx); ctx[f] = () => { nos++; return v(); }; }
  window.AudioContext = function () { return ctx; }; let agenda; window.setInterval = f => { agenda = f; return 1; };
  const S = await import('./som.js?v=62'); S.ligaSom(); S.volumes({ musica: 0.8, efeitos: 1, ambiente: 1 });
  let i = 0, js = 0; const troca = [];
  const passo = t => {
    while (i + 1 < roteiro.length && roteiro[i + 1].t <= t) i++;
    const r = roteiro[i], a = performance.now(); S.musica(r.modo, true, r.noite, r.fundo);
    if (!seco) S.ambiente(t, 0.03 + 0.02 * (1 - r.noite), 0, r.noite, 0, r.lugar, 1);
    const antes = S.estadoMusica(); agenda(); js += performance.now() - a; if (S.estadoMusica() !== antes) troca.push(antes + '>' + S.estadoMusica() + '@' + t.toFixed(1));
  };
  passo(0);
  for (let t = 0.09; t < dura; t += 0.09) ctx.suspend(Math.round(t * SR / 128) * 128 / SR).then(() => { passo(t); ctx.resume(); });
  const t0 = performance.now(), b = await ctx.startRendering(), ms = performance.now() - t0;
  const L = b.getChannelData(0), R = b.getChannelData(1), o = new Int16Array(L.length * 2); let pico = 0;
  for (let j = 0; j < L.length; j++) { pico = Math.max(pico, Math.abs(L[j]), Math.abs(R[j])); o[2 * j] = Math.max(-1, Math.min(1, L[j])) * 32767; o[2 * j + 1] = Math.max(-1, Math.min(1, R[j])) * 32767; }
  const u = new Uint8Array(o.buffer); let q = ''; for (let j = 0; j < u.length; j += 32768) q += String.fromCharCode(...u.subarray(j, j + 32768));
  return { pcm: btoa(q), pico, ms, js, nos, troca };
}"""
def main():
    pasta = pathlib.Path(sys.argv[1]); pasta.mkdir(parents=True, exist_ok=True)
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(AQUI))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    import wave
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); erros = []
        for a in sys.argv[2:]:
            nome, rot, dura, sem, *resto = a.split(':'); r = []
            for x in rot.split(','):
                c, t = x.split('@'); m, n, l, *f = c.split('/'); r.append(dict(modo=m, noite=float(n), lugar=l, fundo=float(f[0]) if f else 0, t=float(t)))
            pg = nav.new_page(); pg.on('pageerror', lambda e: erros.append(str(e))); pg.on('console', lambda m: m.type in ('error', 'warning') and 'favicon' not in m.text and '404' not in m.text and erros.append(m.text))
            pg.goto(f'http://127.0.0.1:{srv.server_port}/LEIAME.md'); v = pg.evaluate(JS, [r, float(dura), int(sem), bool(resto)]); pg.close()
            with wave.open(str(pasta / (nome + '.wav')), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(base64.b64decode(v['pcm']))
            print(f"{nome}: pico {v['pico']:.3f} | conta do som {v['ms'] / float(dura) / 10:.2f}% do tempo real | compositor {v['js']:.0f} ms | {v['nos']} vozes | {v['troca']}")
        print('erros:', erros or 'nenhum'); nav.close()
main()
