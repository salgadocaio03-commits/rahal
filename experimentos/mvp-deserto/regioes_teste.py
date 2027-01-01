"""O que os testes das cinco regiões vivas têm em comum: abrir o jogo, teleportar, falar com alguém e escolher a resposta."""
import sys
from playwright.sync_api import sync_playwright
falhas = 0; LINHA = lambda *a: print(*a, flush=True)
def ok(c, t):
    global falhas
    falhas += not c; LINHA('OK  ' if c else 'FALHA', t); return bool(c)
JS = """async () => { const m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0], imp = f => import('./' + f + '.js?' + V);
  Object.assign(window, { m, G: m.G, eu: m.eu, I: await imp('itens'), T: await imp('terras'), S: await imp('salvar'), SL: await imp('salas'), FO: await imp('fora'), VI: m.VID, VE: m.VID.VE, CI: m.VID.CI, BA: m.VID.BA, DU: m.VID.DU, TE: m.VID.TE }); m.pausaTeste = true; eu.corpo.grade = I.novaGrade(14, 14);
  window.limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); };
  window.pasta = (x, y, sub = false) => { limpa(); G.evento = null; G.tormenta = null; Object.assign(eu, { x, y, sub, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, fol: 1 }); eu.need = { fome: .1, sede: .1, sono: .1 }; m.passo(1 / 30); };
  window.roda = s => { for (let i = 0; i < s * 30; i++) m.passo(1 / 30); }; window.hora = h => { G.min = h * 60; };
  window.zera = () => { eu.corpo.grade.l.length = 0; for (const k of ['cabeca', 'tronco', 'pernas', 'pes']) eu.corpo.eq[k] = null; };
  window.da = (id, n = 1) => I.guarda(eu.corpo.grade, id, n); window.toma = id => { const x = eu.corpo.grade.l.find(q => q.it.id === id); m.usaItem(x); roda(2.5); };
  window.gd = id => VI.gente.find(c => c.id === id); window.pontos = usa => [...new Set([...m.M.coisas, ...m.M.terras.todas])].filter(c => c.usa === usa); window.vaiA = (c, dx = 0, dy = 46) => { pasta(c.x + dx, c.y + dy, SL.CASAS_VIVAS.some(q => (q.salas || [q.sala]).some(s => c.x > s[0] - 40 && c.x < s[0] + s[2] + 40 && c.y > s[1] - 120 && c.y < s[1] + s[3] + 90))); };
}"""
class Jogo:
    def __init__(s, p, porta, w=1280, h=720):
        s.b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = s.pg = s.b.new_page(viewport={'width': w, 'height': h}); s.erros = []; s.falta = set(); pg.on('response', lambda r: r.status == 404 and s.falta.add(r.url.split('mvp-deserto/')[-1].split('?')[0]))
        pg.on('pageerror', lambda x: s.erros.append((str(x) + ' ' + str(x.stack))[:600])); pg.on('console', lambda m: m.type == 'error' and '404' not in m.text and s.erros.append(m.text[:300]))
        pg.goto(f'http://localhost:{porta}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=30000); s.e = pg.evaluate
        for _ in range(14):
            if s.e('__mvp.G.modo') == 'jogo': break
            pg.keyboard.press('Escape' if s.e('__mvp.G.modo') == 'abertura' else 'KeyC' if s.e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(400)
        s.e(JS)
    def foto(s, n, espera=900):
        s.e('() => { roda(1.5); m.desenha(); }'); s.pg.wait_for_timeout(espera); s.e('() => m.desenha()'); s.pg.wait_for_timeout(300); s.e('() => m.desenha()'); s.pg.screenshot(path=f'fotos/{n}.png')
    def passa(s):
        l = []
        for _ in range(8):
            f = s.e('() => { const f = G.fala; if (!f) return null; m.fechaFala(); if (f.depois) f.depois(); return f.linhas; }')
            if not f: break
            l += f
        return l
    def op(s): return s.e('G.menu ? G.menu.opcoes.map(o => o.txt + (o.off ? " [não]" : "")) : []')
    def escolhe(s, t): return s.e("t => { const o = G.menu && G.menu.opcoes.find(o => o.txt.includes(t)); if (!o || o.off) return false; m.fechaMenu(); o.f(); return true; }", t)
    def fala(s, id):   # chega perto, aperta A, passa as frases: devolve o que a pessoa disse
        r = s.e("id => { const c = gd(id); if (!c) return 'sem ' + id; if (c.oculto) return 'escondido'; const n = eu.need, f = eu.ferida, v = eu.vida, sg = eu.sangra; pasta(c.x + 40, c.y + 30, !!c.sub); Object.assign(eu, { need: n, ferida: f, vida: v, sangra: sg }); m.usa(c); return true; }", id)
        return s.passa() if r is True else r
    def fim(s):
        ok(not s.falta, f'nenhum desenho faltando {sorted(s.falta)}'); ok(not s.erros, f'sem erros {s.erros[:3]}'); LINHA('FALHAS:', falhas)
def roda(partes, nome):
    porta = sys.argv[1] if len(sys.argv) > 1 else '8000'; quais = sys.argv[2:] or ['tudo']
    with sync_playwright() as p:
        J = Jogo(p, porta)
        for n, f in partes.items():
            if 'tudo' in quais or n in quais:
                LINHA('--', n); J.e('() => { limpa(); G.dia = 3; hora(12); VI.comeca(null); G.conversa = {}; eu.corpo.cunhas = 3000; }'); f(J); J.e('limpa()')
        J.fim()
