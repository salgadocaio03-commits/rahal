"""Coisas em comum dos testes: sobe um servidor local, abre o Chromium e junta os erros do console."""
import os, threading, http.server, functools, socketserver, time, json
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RAIZ, 'tests', 'out'); os.makedirs(OUT, exist_ok=True)
CHROME = '/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None

class _Quieto(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def servidor():
    h = functools.partial(_Quieto, directory=os.path.dirname(RAIZ))
    s = socketserver.ThreadingTCPServer(('127.0.0.1', 0), h); s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, 'http://127.0.0.1:%d/antigo/index.html' % s.server_address[1]

class Jogo:
    """Abre o jogo em #dev. g.erros junta erros e avisos do console."""
    def __init__(self, w=1920, h=1080, pad=False, gpu=True):
        self.srv, self.url = servidor()
        self.pw = sync_playwright().start()
        args = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required']
        self.b = self.pw.chromium.launch(executable_path=CHROME, args=args)
        self.pg = self.b.new_page(viewport={'width': w, 'height': h})
        self.erros = []
        self.pg.on('console', lambda m: self.erros.append(m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
        self.pg.on('pageerror', lambda e: self.erros.append('pageerror: ' + str(e)))
        if pad: self.pg.add_init_script(PAD_JS)
        self.pg.goto(self.url + '#dev')
        self.pg.wait_for_function('window.__dev && window.__dev.mode()=="titulo"', timeout=90000)
    def ev(self, js, arg=None): return self.pg.evaluate(js, arg) if arg is not None else self.pg.evaluate(js)
    def espera(self, s): self.pg.wait_for_timeout(int(s * 1000))
    def chao(self, limite=40):
        t = time.time()
        while time.time() - t < limite:
            if self.ev('__dev.ready()'): break
            self.espera(.2)
        self.espera(.6)
    def foto(self, nome): self.pg.screenshot(path=os.path.join(OUT, nome + '.png'))
    def tecla(self, code, seg=.12):
        self.ev('c => __dev.key(c, true)', code); self.espera(seg); self.ev('c => __dev.key(c, false)', code); self.espera(.05)
    def segura(self, code, on): self.ev('([c,d]) => __dev.key(c, d)', [code, on])
    def stats(self): return self.ev('__dev.stats()')
    def fecha(self):
        self.b.close(); self.pw.stop(); self.srv.shutdown()

# controle de Xbox de mentira: o teste mexe em window.__pad
PAD_JS = """
window.__pad = { axes: [0,0,0,0], buttons: Array.from({length:17}, () => ({pressed:false, value:0, touched:false})) };
navigator.getGamepads = () => [{ id: 'Xbox 360 Controller (teste)', index: 0, connected: true, mapping: 'standard', timestamp: performance.now(), axes: window.__pad.axes, buttons: window.__pad.buttons, vibrationActuator: { playEffect: () => Promise.resolve('complete') } }];
"""
BOT = {'a': 0, 'b': 1, 'x': 2, 'y': 3, 'lb': 4, 'rb': 5, 'lt': 6, 'rt': 7, 'select': 8, 'start': 9, 'rs': 11, 'up': 12, 'down': 13, 'left': 14, 'right': 15}
def pad_botao(g, nome, seg=.12):
    i = BOT[nome]
    g.ev('i => { const b = window.__pad.buttons[i]; b.pressed = true; b.value = 1; }', i); g.espera(seg)
    g.ev('i => { const b = window.__pad.buttons[i]; b.pressed = false; b.value = 0; }', i); g.espera(.08)
def pad_eixo(g, x, y): g.ev('([x,y]) => { window.__pad.axes[0] = x; window.__pad.axes[1] = y; }', [x, y])

def sem_erros(g):
    ruins = [e for e in g.erros if 'GPU stall' not in e and 'GL Driver Message' not in e and 'Automatic fallback to software' not in e]
    return ruins
