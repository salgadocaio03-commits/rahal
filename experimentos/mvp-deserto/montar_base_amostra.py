"""Imagens do plano da base (docs/design/2026-12-23-base.md): põe as amostras de fazer_base_amostra.py dentro do jogo de verdade, sem mudar o jogo.
Uso: python3 montar_base_amostra.py PASTA_DAS_PECAS PASTA_DE_SAIDA [porta]"""
import sys, glob, os, base64
from playwright.sync_api import sync_playwright
PECAS, SAIDA, PORTA = sys.argv[1], sys.argv[2], (sys.argv[3:] or ['8000'])[0]
PE = dict(marco=(60, 168), tenda=(200, 270), fogo=(100, 140), bau=(85, 112), cocho=(130, 120), casa=(310, 470), talha=(75, 130), cerca=(100, 116), bancada=(135, 180), forno=(130, 210), curtume=(150, 180), salga=(125, 170),
          horta=(165, 140), poco=(135, 215), lampiao=(60, 290), muro=(140, 180), muro_b=(140, 180), muro_lado=(45, 250), portao=(210, 310), torre=(150, 480), banca=(175, 250), obra=(165, 200))
F1 = [('marco', -330, 60), ('tenda', -120, -60), ('fogo', 170, 90), ('bau', -330, -50), ('cocho', 370, -40)]
F2 = [('casa', -140, -110), ('talha', 170, -60), ('marco', -420, 90), ('fogo', 60, 130), ('cocho', 420, 90), ('tenda', 420, -160)] + [('cerca', -530 + i * 172, -330) for i in range(7)]
F3 = F2[:4] + [('tenda', -560, -60), ('forno', 330, -90), ('bancada', 560, -100), ('poco', 300, 260), ('horta', -330, 300), ('curtume', 620, 130), ('salga', -640, 190), ('cocho', 600, 330)]
F4 = [(n, x, y) for n, x, y in F3 if n not in ('tenda', 'cocho', 'marco')] + [('casa', -560, -140), ('lampiao', 190, 60), ('torre', 850, -60), ('marco', -60, 150), ('lampiao', -560, 330), ('banca', 420, 620), ('cocho', 760, 330)] \
   + [('muro' if i % 2 else 'muro_b', -878 + i * 252, -410) for i in range(8)] + [('muro' if i % 2 else 'muro_b', -878 + i * 252, 460) for i in range(4)] + [('muro' if i % 2 else 'muro_b', 382 + i * 252, 460) for i in range(3)] + [('portao', 128, 460)] \
   + [('muro_lado', s * 1010, y) for s in (-1, 1) for y in (-290, -140, 10, 160, 310)]
CENAS = [  # nome, janela (mundo), centro da vista, hora, peças, gente [(id, x, y, dir)], jogador, bicho
    ('fase1', (1060, 640), (10, -70), 17.4, F1, [('anselmo', 40, 130, 2)], (300, 120, 6), None),
    ('fase2', (1400, 860), (0, -110), 9.5, F2, [('anselmo', 250, 30, 6)], (-60, 170, 2), (420, 170)),
    ('fase3', (1660, 1000), (-10, 30), 15.5, F3, [('anselmo', -430, 375, 2), ('bento', 455, 30, 5), ('iris', 230, 330, 2)], (-70, 170, 0), (600, 420)),
    ('fase4', (2240, 1330), (0, 70), 16.6, F4, [('anselmo', -430, 375, 2), ('bento', 455, 30, 5), ('iris', 330, 520, 0), ('dimas', 520, 700, 6), ('ravi', 30, 560, 0), ('brita', 220, 560, 0)], (-150, 230, 0), (760, 400)),
    ('encaixe', (1920 / 2, 1080 / 2), (-60, -80), 15.5, [('casa', -250, -120), ('talha', 45, -70), ('marco', -500, 60)], [], (-120, 110, 2), None),
]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1920, 'height': 1080}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=40000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
    e('() => { window.m = __mvp; m.pausaTeste = true; m.G.dia = 4; m.OPC.minimapa = false; }')
    ims = {os.path.basename(a)[:-4]: 'data:image/png;base64,' + base64.b64encode(open(a, 'rb').read()).decode() for a in glob.glob(PECAS + '/*.png')}
    e("""async ims => { window.PI = {}; for (const n in ims) { const h = new Image(); h.src = ims[n]; await h.decode(); const c = document.createElement('canvas'); c.width = h.width / 2; c.height = h.height / 2; c.getContext('2d').drawImage(h, 0, 0, c.width, c.height); c.nitida = h; PI[n] = c; }
      const D = CanvasRenderingContext2D.prototype.drawImage; CanvasRenderingContext2D.prototype.drawImage = function (i, ...a) { return i && i.nitida && a.length === 2 ? D.call(this, i.nitida, a[0], a[1], i.width, i.height) : D.call(this, i, ...a); }; }""", ims)
    for nome, (w, h), (cx, cy), hora, pecas, gente, (jx, jy, jd), bicho in CENAS:
        if len(sys.argv) > 4 and nome not in sys.argv[4:]: continue
        pg.set_viewport_size({'width': int(w * 2), 'height': int(h * 2)}); pg.wait_for_timeout(300)
        r = e("""([w, h, cx, cy, hora, pecas, gente, jx, jy, jd, bicho, PE, hud]) => {
          const X = 14300, Y = 24600, eu = m.eu; m.G.modo = 'jogo'; m.TELA.zoom = 2; dispatchEvent(new Event('resize')); m.fechaMenu();
          Object.assign(eu, { x: X, y: Y, sub: false, vida: 1, fol: 1, sangra: 0, estado: 'livre', acao: null, vx: 0, vy: 0, need: { fome: .1, sede: .1, sono: .1 } });
          for (const [s, id] of [['tronco', 'jaqueta'], ['pernas', 'calca'], ['pes', 'botas'], ['cabeca', 'chapeu'], ['mochila', 'mochLona'], ['arma1', 'espada']]) eu.corpo.eq[s] = m.novoItem(id); m.vesteEu && m.vesteEu();
          m.G.min = hora * 60; m.G.tormenta = null; m.G.torm = 0; for (let i = 0; i < 30; i++) { m.passo(1 / 60); m.G.fala && m.fechaFala(); }
          m.M.coisas = m.M.coisas.filter(c => !c.amostra && !(c.tipo === 'peca' && Math.hypot(c.x - X, c.y - Y) < 1700));
          for (const f of [...m.FERAS, ...m.bandidos]) if (Math.hypot(f.x - X, f.y - Y) < 2500) { f.x += 6000; }
          for (const [n, x, y] of pecas) m.M.coisas.push({ tipo: 'peca', amostra: 1, nome: n, x: X + x, y: Y + y, img: PI[n], ox: PE[n][0], oy: PE[n][1], raio: 0, ...(n === 'fogo' ? { r: 260 } : {}) });
          for (const p of m.gente) if (p !== eu && Math.hypot(p.x - X, p.y - Y) < 2500) p.x -= 9000;
          for (const [id, x, y, dir] of gente) { const c = m.cidadao(id); if (!c) continue; Object.assign(c, { x: X + x, y: Y + y, dir, oculto: false, sub: false, sentado: undefined, estado: 'livre', costas: false, ang: dir * Math.PI / 4 }); }
          const B = m.CARGAS[0]; if (bicho) Object.assign(B, { x: X + bicho[0], y: Y + bicho[1], sub: false, oculto: false, caido: false, dir: 1 });
          Object.assign(eu, { x: X + jx, y: Y + jy, dir: jd, ang: jd * Math.PI / 4 });
          m.cam.x = X + cx - w / 2; m.cam.y = Y + cy - h / 2; m.G.min = hora * 60; for (const f of ['aviso', 'dica', 'cartaz']) { const q = document.getElementById(f); q && (q.style.visibility = 'hidden'); }
          window.vista = () => { m.cam.x = X + cx - w / 2; m.cam.y = Y + cy - h / 2; m.G.min = hora * 60; m.G.modo = hud ? 'jogo' : 'foto'; m.desenha(); }; vista(); return [m.G.modo, m.luzes().length];
        }""", [w, h, cx, cy, hora, pecas, gente, jx, jy, jd, bicho, PE, nome == 'encaixe'])
        for _ in range(3): pg.wait_for_timeout(1200); e('vista()')
        d = e("document.getElementById('tela').toDataURL('image/png')"); open(f'{SAIDA}/{nome}.png', 'wb').write(base64.b64decode(d.split(',')[1])); print(nome, r, erros[:3], flush=True)
    b.close()
