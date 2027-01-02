# As brechas achadas na revisão de 02/01/2027. Uso: teste_brechas.py PORTA [cheio clique novo umavez pads espera importa preso duelo mascara opcoes loja]
from regioes_teste import *
ENCHE = "() => { window._set = Storage.prototype.setItem; Storage.prototype.setItem = () => { throw new DOMException('x', 'QuotaExceededError'); }; }"
SOLTA = "() => { Storage.prototype.setItem = window._set; }"
def passa(J, t=5): J.e("t => roda(t)", t)
def volta(J): J.e("() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); d.v = S.SAVE_V; m.aplicaSave(d); limpa(); }")
def cheio(J):
    e = J.e; e("() => { zera(); pasta(3000, 6000); G.espaco = 1; eu.need.sono = .9; }"); e(ENCHE); e("() => { m.comecaEvento('sono', { seguro: true }); roda(5); }"); r = e("!G.evento"); e(SOLTA); ok(r, 'dormir sem espaço no navegador não trava a tela')
    e("() => { const v = m.MEMB.dormiu; m.MEMB.dormiu = () => { throw new Error('need de mentira'); }; m.comecaEvento('sono', { seguro: true }); roda(5); m.MEMB.dormiu = v; }"); ok(e("!G.evento"), 'nem um erro no meio do sono'); J.erros[:] = [x for x in J.erros if 'need' not in x and 'null' not in x]; e(ENCHE); r = e("S.grava(1, m.dadosSave())"); e(SOLTA); ok(r is False, 'gravar diz que não deu')
def clique(J):
    e, g = J.e, J.pg; e("() => { m.pausaTeste = false; limpa(); for (const n of [1, 2, 3]) { G.dia = 60 + n; S.grava(n, m.dadosSave()); } G.dia = 5; G.espaco = 1; m.abrePausa(); }"); g.wait_for_timeout(300); b = e("(() => { const b = [...document.querySelectorAll('#menuOpcoes button')].find(b => b.textContent.startsWith('Salvar')).getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()")
    g.mouse.dblclick(*b); g.wait_for_timeout(300); ok(e("[1, 2, 3].map(n => S.le(n).dia)") == [61, 62, 63], 'clique duplo em Salvar não grava por cima'); e("() => { m.fechaMenu(); m.pausaTeste = true; }")
def novo(J):
    e = J.e; e("() => { G.dia = 40; for (const k in m.LOJAS) for (const id of m.LOJAS[k].vende) G.esgotou[k + ':' + id] = 40; m.novoJogo('humano'); }"); r = e("[Object.keys(G.esgotou).length, G.lojas.zuleica.grade.l.length]"); ok(r[0] == 0 and r[1] > 4, f'jogo novo começa com a loja cheia {r}')
def umavez(J):
    e = J.e; e("() => { zera(); G.dia = 3; G.bencao = 3; m.M.coisas.find(c => c.usa === 'furto').furtadoDia = 3; m.M.coisas.find(c => c.usa === 'tamareira').colheuDia = 3; }"); volta(J); ok(e("[G.bencao, m.M.coisas.find(c => c.usa === 'furto').furtadoDia, m.M.coisas.find(c => c.usa === 'tamareira').colheuDia]") == [3, 3, 3], 'furto, tâmara e bênção do dia continuam feitos depois de carregar')
def loja(J):
    e = J.e; v = "JSON.stringify(Object.entries(G.lojas).map(([k, l]) => [k, l.grade.l.map(o => [o.it.id, o.it.q, o.x, o.y])]))"; a = e(v); volta(J); ok(e(v) == a, 'carregar não troca o que há nas lojas')
def pads(J):
    e = J.e; r = e("() => { const b = on => ({ pressed: on, value: on ? 1 : 0 }), g = (i, on) => ({ index: i, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, (_, k) => b(on && k === 4)) }); const o = navigator.getGamepads; let n = 0; navigator.getGamepads = () => [g(0, true), g(1, false)]; for (let i = 0; i < 30; i++) { m.lePad(1 / 60); if (m.E.pad.aperta.has(4)) n++; } navigator.getGamepads = () => []; m.lePad(1 / 60); navigator.getGamepads = o; return n; }"); ok(r == 1, f'dois controles ligados: o botão conta uma vez ({r})')
def espera(J):
    e = J.e; e("() => { zera(); pasta(3000, 6000); const j = m.joca; Object.assign(j, { preso: false, modo: 'espera', x: 20000, y: 9000, sub: false }); m.comecaEvento('nocaute', { por: 'bicho' }); eu.caido = true; roda(5); }"); ok(abs(e("m.joca.x") - 20000) < 300, 'quem ficou esperando longe não aparece ao seu lado')
def importa(J):
    e = J.e; r = e("""() => { const t = []; const tenta = o => { try { S.importa(3, JSON.stringify(o)); return 'passou'; } catch (e) { return 'não'; } }; t.push(tenta({ v: 36, eu: { x: 100, y: 100 } })); const d = JSON.parse(JSON.stringify(m.dadosSave())); d.v = S.SAVE_V; t.push(tenta({ ...d, dia: '1<img src=x onerror=1>' }));
      d.lemb = [{ d: 1, t: 'oi <img src=x onerror="window.PWN=1">' }]; d.eu.corpo.grade.l.push(['coisaQueNaoExiste', 1, 0, 0, 0]); d.eu.corpo.eq.arma1 = { id: 'nada', ef: 'nada' }; t.push(tenta(d)); t.push(S.resumo(3).includes('<')); m.aplicaSave(S.le(3)); limpa(); m.abrePainel('diario'); t.push(document.getElementById('painel').innerHTML.includes('<img src="x"')); t.push(!!window.PWN); m.fechaPainel && m.fechaPainel(); return t; }"""); ok(r == ['não', 'não', 'passou', False, False, False], f'save torto é recusado, e texto de fora não vira página {r}')
def preso(J):
    e = J.e; e("() => { zera(); pasta(3000, 6000); const b = m.bandidos[0]; Object.assign(b, { x: eu.x + 40, y: eu.y, sub: false, oculto: false }); m.derruba(b, eu); m.carregaNosOmbros ? m.carregaNosOmbros(b) : (eu.carrega = b); }"); e("() => { m.derruba(eu, m.bandidos[1]); }"); ok(e("!eu.carrega"), 'ao cair, você larga quem levava nas costas'); passa(J, 6)
def duelo(J):
    e = J.e; r = e("() => { zera(); pasta(3000, 6000); const k = Object.keys(G.solo.b)[0]; const q = Object.keys(m.SOLO.MESTRES || {}); return q; }"); k = (r or ['calado'])[0]; e("k => { const p = m.gente.find(g => g.mk === k); if (p) m.SOLO.desafia(k); }", k); ok(e("k => G.solo.d[k] === G.dia", k), 'recarregar no meio do duelo não devolve a chance do dia'); e("() => m.novoJogo('humano')")
def mascara(J):
    e = J.e; r = e("() => { const f = G.rep.moradores; eu.corpo.eq.cabeca = { id: 'mascara', q: 1 }; m.mudaFama('moradores', -0.35); const d = G.rep.moradores - f; eu.corpo.eq.cabeca = null; m.mudaFama('moradores', -0.1); return [d, G.rep.moradores - f]; }"); ok(r[0] == 0 and r[1] < -0.05, f'de máscara a fama não muda {r}')
def opcoes(J):
    g = J.pg; cx = J.b.new_context(); cx.add_init_script("localStorage.setItem('rahal-mvp-opcoes', '{bad')"); p = cx.new_page(); er = []; p.on('pageerror', lambda x: er.append(str(x))); p.goto(g.url); p.wait_for_function('window.__mvp && __mvp.G.menu', timeout=40000); ok(not er, f'opções estragadas não impedem de abrir {er}'); cx.close()
roda({'cheio': cheio, 'clique': clique, 'novo': novo, 'umavez': umavez, 'loja': loja, 'pads': pads, 'espera': espera, 'importa': importa, 'preso': preso, 'duelo': duelo, 'mascara': mascara, 'opcoes': opcoes}, 'brechas')
