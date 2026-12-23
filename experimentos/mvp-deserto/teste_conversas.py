"""Conversa com todo mundo do jogo e escolhe cada resposta (até três níveis), e mexe em cada coisa que se usa no mapa. Procura erro
no console e texto quebrado (undefined, NaN, [object).   Uso: python3 teste_conversas.py [porta]"""
import sys
from playwright.sync_api import sync_playwright
PORTA = sys.argv[1] if len(sys.argv) > 1 else '8000'; falhas = 0
def ok(c, t):
    global falhas
    falhas += not c; print('OK  ' if c else 'FALHA', t, flush=True)
JS = r"""async ([quem, tipo, hora, rico]) => {
  const m = __mvp, G = m.G, eu = m.eu, ruim = [], visto = new Set(); let n = 0;
  const V = [...document.scripts].map(s => s.src).join().match(/v=\d+/)[0], I = await import('./itens.js?' + V);
  const limpa = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); G.evento = null; G.modo = 'jogo'; };
  const texto = (t, onde) => { if (/undefined|NaN|\[object|null/.test(String(t))) ruim.push(onde + ': ' + String(t).slice(0, 160)); };
  const poe = c => { limpa(); eu.corpo.cunhas = rico ? 900 : 0; Object.assign(eu, { x: c.x + 10, y: c.y + 50, sub: !!c.sub, vida: 1, sangra: 0, caido: false, estado: 'livre', acao: null, vx: 0, vy: 0, carrega: null }); eu.need = { fome: .6, sede: .6, sono: .6 }; G.min = hora * 60; if (rico) for (const k of ['ferro', 'sal', 'enxofre', 'madeira', 'aco']) if (!I.conta(eu.corpo.grade, k)) I.guarda(eu.corpo.grade, k, 4); };
  const le = onde => { for (let i = 0; i < 12 && G.fala; i++) { const f = G.fala; (Array.isArray(f.linhas) ? f.linhas : ['linhas não é lista: ' + f.linhas + ' undefined']).forEach(l => { texto(l, onde); if (typeof l !== 'string') ruim.push(onde + ': linha que não é texto'); }); texto(f.quem, onde); m.fechaFala(); if (f.depois) f.depois(); } };
  const alvo = () => tipo === 'gente' ? m.gente.filter(c => c !== eu && !c.fera && !c.inimigo && c.nome && c.usa !== undefined || c.cid)[quem] : null;
  const c = alvo(); if (!c) return null;
  const onde0 = c.nome + (c.id ? ' (' + c.id + ')' : '');
  const tenta = caminho => {   // refaz o caminho desde o começo da conversa e devolve as opções do fim
    const oc = c.oculto; c.oculto = false; poe(c); try { m.usa(c); le(onde0);
      for (const t of caminho) { const o = G.menu && G.menu.opcoes.find(o => o.txt === t); if (!o || o.off) return null; n++; if (!o.manter) m.fechaMenu(); o.f(); le(onde0 + ' > ' + caminho.join(' > ')); m.passo(1 / 60); }
      const l = G.menu ? G.menu.opcoes.map(o => { texto(o.txt, onde0); texto(o.info || '', onde0); if (o.off && o.porque !== undefined) texto(o.porque, onde0); return o.off ? null : o.txt; }).filter(Boolean) : [];
      if (m.PN.aberto) { m.desenha(); texto(document.getElementById('painel').textContent, onde0 + ' loja'); }
      return l;
    } catch (x) { ruim.push(onde0 + ' > ' + caminho.join(' > ') + ' ERRO ' + x.stack.slice(0, 260)); return null; } finally { c.oculto = oc; } };
  const anda = (caminho) => { const l = tenta(caminho); if (!l || caminho.length >= 3) return; for (const t of l) { if (/^(Até mais|Voltar|Sair|Nada|Deixa)/.test(t)) continue; const k = caminho.length + t; if (visto.has(t) && caminho.length) continue; visto.add(t); if (visto.size > 40) return; anda([...caminho, t]); } };
  anda([]); limpa(); eu.sub = false; return [onde0, n, ruim];
}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1280, 'height': 720}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:400])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300]))
    pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=60000); e = pg.evaluate
    for _ in range(14):
        if e('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if e('__mvp.G.modo') == 'abertura' else 'Enter'); pg.wait_for_timeout(400)
    e('() => { __mvp.pausaTeste = true; }'); tot = 0; gente = 0; ruim = []
    for hora, rico in ((11, True), (22.5, False)):
        i = 0
        while True:
            r = e(JS, [i, 'gente', hora, rico]); i += 1
            if r is None: break
            gente += 1; tot += r[1]; ruim += r[2]
    for x in dict.fromkeys(ruim): print('   ', x)
    ok(gente > 60 and tot > 150, f'{gente} conversas, {tot} respostas escolhidas'); ok(not ruim, f'nenhuma quebrou nem saiu com texto errado ({len(ruim)})')
    # cada coisa que se usa no mapa: o nome da ação e o que acontece
    r = e(r"""() => { const m = __mvp, G = m.G, eu = m.eu, ruim = [], tipos = {}; const M = m.M || m.mundo; if (!M) return null; for (const c of M.coisas) if (c.usa && !(c.usa === 'sair' && c.casa === 'base')) (tipos[c.usa + '/' + (c.casa || c.qual || '')] = tipos[c.usa + '/' + (c.casa || c.qual || '')] || c);
      for (const [k, c] of Object.entries(tipos)) { try { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; G.evento = null; Object.assign(eu, { x: c.x, y: c.y + 40, sub: !!c.sub, vida: 1, caido: false, estado: 'livre', acao: null }); const t = m.textoDica ? m.textoDica(c) : ''; if (/undefined|NaN|\[object/.test(String(t))) ruim.push(k + ' dica ' + t); m.usa(c); for (let i = 0; i < 20; i++) m.passo(1 / 30); } catch (x) { ruim.push(k + ' ' + x.stack.slice(0, 260)); } } return [Object.keys(tipos), ruim]; }""")
    if r: ok(not r[1], f'{len(r[0])} tipos de coisa para usar: {r[1]}')
    ok(not [x for x in erros if '404' not in x], f'zero erros no console {erros[:4]}'); print('FALHAS:', falhas); b.close()
sys.exit(falhas > 0)
