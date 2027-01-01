"""Muitos dias seguidos: 150 amanheceres com o jogo andando entre eles, salvando e carregando no meio.
Procura erro escondido em sorteio do dia (loja vazia, bicho, achado, contrato). Uso: python3 teste_dias.py [porta] [dias]"""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; DIAS = int(sys.argv[2]) if len(sys.argv) > 2 else 150
falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 960, 'height': 540}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:400]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(12):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'KeyC' if e('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(500)
    ok(e('__mvp.G.modo') == 'jogo', 'o jogo começou')
    d0 = e('__mvp.G.dia'); quebrou = []
    for bloco in range(DIAS // 10):
        r = e("""n => { const m = __mvp, L = Object.values(m.LUGAR), falha = [], ruim = [];
          for (let i = 0; i < 10; i++) {
            const l = L[(n * 10 + i) % L.length]; Object.assign(m.eu, { x: l.x + 60, y: l.y + 220, vida: 1, sub: false, caido: false, estado: 'livre', acao: null }); m.eu.ifr = 9; m.eu.need = { fome: .2, sede: .2, sono: .2 };
            try { m.passaTempo(1440); for (let k = 0; k < 90; k++) m.passo(1 / 60); } catch (x) { falha.push('dia ' + m.G.dia + ' ' + (x.stack || x)); }
          }
          for (const [n2, v] of [['x', m.eu.x], ['vida', m.eu.vida], ['hora', m.G.min], ['cunhas', m.eu.corpo.cunhas]]) if (!Number.isFinite(v)) ruim.push(n2);
          for (const k in m.G.lojas) if (!m.G.lojas[k].grade.l.length && m.LOJAS[k] && m.LOJAS[k].vende.length) ruim.push('loja vazia ' + k);
          const s = JSON.parse(JSON.stringify(m.dadosSave())); if (/null,null|NaN/.test(JSON.stringify([s.eu.x, s.eu.y]))) ruim.push('save');
          return { falha, ruim, dia: m.G.dia, tam: JSON.stringify(s).length }; }""", bloco)
        quebrou += r['falha'] + r['ruim']
        if bloco == DIAS // 20:
            antes = e("[__mvp.G.dia, Math.round(__mvp.eu.x)]"); e("__mvp.aplicaSave(JSON.parse(JSON.stringify(__mvp.dadosSave())))")
            ok(e("[__mvp.G.dia, Math.round(__mvp.eu.x)]") == antes, f'salvar e carregar no dia {antes[0]} volta igual')
    pg.wait_for_timeout(800)
    ok(e('__mvp.G.dia') >= d0 + DIAS, f"passaram {e('__mvp.G.dia') - d0} dias; o save tem {r['tam'] // 1024} KB")
    ok(not quebrou, f'nenhum dia quebrou {quebrou[:3]}'); ok(not erros, f'zero erros no console {erros[:3]}')
print('FALHAS', falhas); sys.exit(bool(falhas))
