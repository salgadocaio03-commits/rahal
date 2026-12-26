"""Quem anda com você come do que o bicho de carga leva, e a loja da vila empobrecida nunca amanhece vazia. Uso: teste_carona.py PORTA"""
import sys
from playwright.sync_api import sync_playwright
ruim = 0
def ok(c, t, d=''):
    global ruim; ruim += not c; print('OK   ' if c else 'FALHA', t, d)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = b.new_page(); er = []; g.on('pageerror', lambda x: er.append(str(x))); g.on('console', lambda m: er.append(m.text) if m.type == 'error' else 0)
    g.goto(f'http://localhost:{sys.argv[1]}/experimentos/mvp-deserto/'); g.wait_for_function('window.__mvp', timeout=90000)
    r = g.evaluate("""() => { const m = __mvp, G = m.G, e = m.eu, C = m.CAO, f = m.cargaDe('garapa') || m.CARGAS[1]; m.novoJogo(); G.modo = 'jogo'; m.pausaTeste = true; Object.assign(e, { x: 14000, y: 20500 });
      const roda = () => { for (let i = 0; i < 30; i++) { G.evento = null; G.menu = null; m.passo(1 / 60); } }, o = {}; Object.assign(f, { dono: true, x: e.x + 80, y: e.y, fome: .95, sede: 0, sub: false }); Object.assign(C, { dono: true, x: e.x - 60, y: e.y, fome: .95, sede: 0, sub: false }); f.grade.l.length = 0;
      m.guarda(e.corpo.grade, 'carneBichoAssada', 2); m.guarda(e.corpo.grade, 'forragem', 2); roda(); o.nada = [f.fome > .9, C.fome > .9, m.conta(e.corpo.grade, 'carneBichoAssada'), m.conta(e.corpo.grade, 'forragem')];
      m.guarda(f.grade, 'forragem', 2); m.guarda(f.grade, 'carneBichoAssada', 3); roda(); o.come = [f.fome, C.fome, m.conta(f.grade, 'forragem'), m.conta(f.grade, 'carneBichoAssada')]; roda(); o.so = [m.conta(f.grade, 'forragem'), m.conta(f.grade, 'carneBichoAssada')];
      o.vazia = 0; for (let d = 0; d < 60; d++) { G.vp.pobre = 1; G.dia++; m.abasteceLojas(); if (!G.lojas.firma.grade.l.length || !G.lojas.jandira.grade.l.length) o.vazia++; } return o; }""")
    ok(r['nada'] == [True, True, 2, 2], 'da sua mochila ninguém tira nada', r['nada']); ok(r['come'][0] < .3 and r['come'][1] < .3 and r['come'][2:] == [1, 2] and r['so'] == [1, 2], 'com comida na carga, os dois se servem, um pedaço só', [r['come'], r['so']]); ok(r['vazia'] == 0, 'vila pobre: loja nunca vazia em 60 dias', r['vazia']); ok(not er, 'sem erros', er[:3]); b.close()
print('FALHAS:', ruim); sys.exit(ruim > 0)
