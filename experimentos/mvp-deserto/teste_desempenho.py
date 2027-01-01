"""O jogo continua leve? Roda cenas pesadas quadro a quadro em 1920x1080 e mede a conta que o jogo faz em cada quadro.
O relógio do jogo é falso (cada quadro vale 1/60 s), então o resultado não depende da falta de placa de vídeo daqui: só entra a conta
do processador, que é a mesma no PC de verdade. O que a placa desenha não é medido.
Uso: python3 teste_desempenho.py [porta] [cena,cena...|tudo] [prova] [perfil] [pinta] [semnitidas] [json=arquivo] [hora=60]
  perfil: diz que funções pesaram na cena e no pior quadro.   pinta: pinta a tela inteira também (lento sem placa).   semnitidas: desliga as 31 construções nítidas, só aqui no teste, para comparar.
  prova: acusa (FALHA) se alguma cena passar do limite. É o que o tools/testa_mvp.sh roda, em duas partes.
  hora=60: joga esse tanto de minutos (acelerado), passeando pelo mapa todo, e mostra a memória."""
import json, re, sys, time
from playwright.sync_api import sync_playwright
ARGS = sys.argv[1:]; PORTA = next((a for a in ARGS if a.isdigit()), '8000'); JSON = next((a[5:] for a in ARGS if a.startswith('json=')), None)
PERFIL = 'perfil' in ARGS; SEM_NITIDAS = 'semnitidas' in ARGS; PINTA = 'pinta' in ARGS
QUAIS = next((a for a in ARGS if not a.isdigit() and '=' not in a and a not in ('perfil', 'semnitidas', 'pinta', 'prova', 'semluz')), 'tudo')

INICIO = """(() => {
  const fila = []; let n = 0; window.__raf = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = f => { fila.push(f); return ++n; };
  window.LONGAS = []; try { new PerformanceObserver(l => { for (const e of l.getEntries()) LONGAS.push([e.startTime, e.duration]); }).observe({ type: 'longtask', buffered: true }); } catch (e) {}
  let rel = 0; window.umQuadro = () => { rel += 1000 / 60; const l = fila.splice(0), t = performance.now(); for (const f of l) f(rel); return performance.now() - t; };
  window.quadroEm = ms => { rel += ms; for (const f of fila.splice(0)) f(rel); };   // numa tela de outro ritmo
  window.tremido = d => { rel += 1000 / 60 + d; for (const f of fila.splice(0)) f(rel); rel -= d; };   // um quadro que chega um pouco antes ou depois
  const c = new MessageChannel(); let solta = null; c.port1.onmessage = () => solta(); window.respira = () => new Promise(r => { solta = r; c.port2.postMessage(0); });
  window.vivo = true; (async () => { while (window.vivo) { await new Promise(r => __raf(r)); if (window.vivo) umQuadro(); } })();   // até a cena começar, o jogo anda sozinho
})();"""

AJUDA = """async () => { const m = window.m = __mvp, V = [...document.scripts].map(s => s.src).join().match(/v=\\d+/)[0];
  window.I = await import('./itens.js?' + V); window.N = await import('./entrada.js?' + V); window.W = await import('./mundo.js?' + V); window.Tr = await import('./terras.js?' + V); window.L = { ...W.LUGAR, ...Tr.LUGARES_NOVOS };
  window.calmo = () => { m.fechaFala(); m.fechaMenu(); m.PN.aberto = false; document.getElementById('painel').classList.remove('on'); m.G.evento = null; Object.assign(m.eu, { vida: 1, sangra: 0, caido: false, fol: 1, cansado: false, ifr: 9, furtivo: 99 }); m.eu.need = { fome: .1, sede: .1, sono: .1 }; };
  window.vai = (x, y, ex = {}) => { calmo(); if (m.G.dest) m.G.dest.preso = null; /* derrubado na luta, ele ficava preso na jaula das Correntes, e a câmera atravessava o mundo na cena seguinte */ Object.assign(m.eu, { x, y, sub: false, vx: 0, vy: 0, estado: 'livre', acao: null, trava: null, ...ex }); m.cam.x = x - innerWidth / 4; m.cam.y = y - innerHeight / 4; };
  window.hora = h => { m.G.min = h * 60; };
  window.roda = async (n, cada) => { const l = new Float64Array(n), q = []; for (let i = 0; i < n; i++) { if (cada) cada(i); q.push(performance.now()); const t = q[i]; l[i] = umQuadro(); await respira(); const falta = 15 - performance.now() + t; if (falta > 1) await new Promise(r => setTimeout(r, falta)); } return { l: [...l], q }; };
  window.anda = (...t) => { N.E.usaPad = false; N.E.teclas.clear(); for (const k of t) N.E.teclas.add(k); };
  if (!PINTA) { const cv = document.getElementById('tela') || document.querySelector('canvas'); for (const k of ['width', 'height']) { const v = cv[k]; cv[k] = 8; Object.defineProperty(cv, k, { get: () => v, set: () => {} }); } }   // sem placa, pintar a tela aqui demora e não diz nada: só a tela vira um quadradinho; as contas são as mesmas
  window.P = await import('./painel.js?' + V);
  window.grupo = () => { calmo(); m.G.dia = Math.max(m.G.dia, 12); for (const j of m.NOSSOS) Object.assign(j, { preso: false, modo: 'segue', caido: false, vida: 1, oculto: false }); const c = m.cidadaos.find(c => c.estilo && !c.oculto); m.G.merc = { id: c.id, ate: m.G.dia + 90 }; Object.assign(c, { contratado: true, modo: 'segue', tatica: 'junto', cd: 1, lado: 1, ladoT: 0, vida: 1, caido: false, estado: 'livre', acao: null, st: {} }); Object.assign(m.CAO, { dono: true, modo: 'segue', confia: 2, oculto: false, caido: false }); Object.assign(m.CARGAS[0], { dono: true, modo: 'segue', oculto: false }); window.NOS = [...m.NOSSOS, c, m.CAO, m.CARGAS[0]]; };
  window.junta = () => { m.G.carcacas = []; m.G.noChao = []; NOS.forEach((o, i) => { Object.assign(o, { x: m.eu.x - 60 - i * 34, y: m.eu.y + (i % 2 ? 40 : -40), sub: false, vx: 0, vy: 0 }); if (o.fera == null) m.FER.zera(o); }); m.FER.zera(m.eu); };
  window.cerca = n => { const l = m.bandidos.filter(b => !b.oculto && !b.sub && !b.chefe && b.arte).slice(0, n); l.forEach((b, i) => Object.assign(b, { x: m.eu.x + Math.cos(i * .45) * 330, y: m.eu.y + Math.sin(i * .45) * 200, vida: 1, caido: false, ia: 'luta', viu: 1, dorme: false, irritado: true, casa: { x: m.eu.x, y: m.eu.y } })); return l; };
  window.vivo = false; m.G.tormenta = null; m.OPC.musica = false; hora(10); await m.NIT.chegou; }"""

# cada cena: (nome, o que é, preparo, código que devolve { l, q })
CENAS = {
  'parado': ('parado no Poço', "vai(L.poco.x + 40, L.poco.y + 150)", "roda(300)"),
  'deserto': ('correndo pelo deserto ao meio-dia', "hora(12); vai(20000, 20000)", "(anda('KeyD', 'ShiftLeft'), roda(900, () => { calmo(); }))"),
'mapa': ('atravessar o mapa correndo (dez trechos, um por região)', "hora(10); vai(3000, 30000)", "(async () => { const l = [], q = []; for (const [x, y] of [[10500, 80000], [20000, 12000], [53000, 83500], [30000, 30000], [50000, 20000], [66500, 91500], [62500, 52500], [169500, 21000], [173000, 55500], [178000, 99500]]) { vai(x, y); await roda(40, () => calmo()); anda('KeyD', 'ShiftLeft'); const r = await roda(120, () => { calmo(); m.eu.x += 6; }); l.push(...r.l); q.push(...r.q); anda(); } return { l, q }; })()"),
  'vazio': ('atravessar o Vazio correndo, entre areia fofa, aguada e rochas de guia', "hora(12); vai(107300, 54500)", "(async () => { const l = [], q = []; for (const [x, y] of [[107300, 54500], [94000, 56560], [99000, 35560]]) { vai(x, y); await roda(40, () => calmo()); anda('KeyD', 'ShiftLeft'); const r = await roda(400, () => { calmo(); m.eu.need.sede = .1; }); l.push(...r.l); q.push(...r.q); } return { l, q }; })()"),
  'cidade': ('entrar no Ponto Final', "hora(11); vai(L.cidade.x - 200, W.MURALHA.y0 * 1)", "(vai(W.estica(W.MURALHA.portal, W.MURALHA.y0)[0], W.estica(W.MURALHA.portal, W.MURALHA.y0)[1] - 1500), anda('KeyS', 'ShiftLeft'), roda(900, () => calmo()))"),
  'cidades': ('chegar de repente em doze lugares', "hora(11)", "(async () => { const l = [], q = []; for (const k of ['cidade', 'vila', 'guilda', 'naves', 'arca', 'forte', 'forja', 'vilapedra', 'mosteiro', 'engolida', 'trepadeira', 'porto'].filter(k => L[k])) { vai(L[k].x, L[k].y + 200); const r = await roda(90, () => calmo()); l.push(...r.l); q.push(...r.q); } return { l, q }; })()"),
  'casas': ('entrar e sair de cada casa, a pé', "hora(11); vai(L.cidade.x, L.cidade.y)", "(async () => { const l = [], q = []; window.NA_PORTA = 0; for (const c of W.CASAS.filter(c => c.porta && c.id !== 'base' && !(c.mina > 1))) { vai(c.porta.x, c.porta.y + 60); await roda(75, () => calmo()); for (const f of ['entraCasa', 'saiCasa']) { const u = m.M.chao.urgentes(); m[f](c.id); const r = await roda(30, () => calmo()); NA_PORTA += m.M.chao.urgentes() - u; l.push(...r.l); q.push(...r.q); } } return { l, q }; })()"),
  'luta': ('luta com muita gente', "hora(11); vai(L.acampamento.x, L.acampamento.y + 200); m.joca.preso = false; m.joca.modo = 'segue'; Object.assign(m.joca, { x: m.eu.x - 60, y: m.eu.y }); window.BR = m.bandidos.filter(b => !b.oculto && !b.sub).slice(0, 16); BR.forEach((b, i) => Object.assign(b, { x: m.eu.x + Math.cos(i * .39) * 330, y: m.eu.y + Math.sin(i * .39) * 200, vida: 1, caido: false, ia: 'luta', viu: 1, dorme: false, irritado: true, casa: { x: m.eu.x, y: m.eu.y } }))",
           "roda(900, i => { m.fechaMenu(); m.fechaFala(); Object.assign(m.eu, { vida: 1, sangra: 0, fol: 1, furtivo: 0, caido: false }); m.joca.vida = 1; for (const b of BR) { b.vida = 1; b.caido = false; b.ia = 'luta'; b.raiva = m.G.t + 9; } if (i % 25 === 0) N.E.apertou.add('KeyJ'); })"),
  'chuva': ('chuva forte no Verde', "hora(12); vai(10500, 83000); m.G.verde.chuva = { dia: m.G.dia, em: 600, dur: 260 }", "(anda('KeyD', 'ShiftLeft'), roda(600, () => calmo()))"),
  'tempestade': ('tempestade de areia', "hora(12); vai(L.cidade.x - 200, L.cidade.y + 2600); m.G.tormenta = { dia: m.G.dia, em: 600, dur: 260, avisou: 1, passou: 0 }", "(anda('KeyA', 'ShiftLeft'), roda(600, () => calmo()))"),
  'dunas': ('vento forte nas Dunas, com o bicho atrás', "hora(12); vai(164000, 98000); m.G.tormenta = { dia: m.G.dia, em: 600, dur: 260, avisou: 1, passou: 0 }", "(anda('KeyD', 'ShiftLeft'), roda(600, () => { calmo(); if (m.DUN.B.fase === 'longe') m.DUN.B.at = 0.6; }))"),
  'farol': ('de noite, em volta do Farol Tombado aceso', "hora(22.5); vai(L.farol.x - 500, L.farol.y + 260); m.G.funda.luz = m.G.dia", "(anda('KeyD'), roda(400, i => { calmo(); if (i === 200) anda('KeyA'); }))"),
  'vista': ('a vista do alto do farol, com a câmera longe', "hora(11); m.entraCasa('farolD'); m.eu.x = 42600; m.eu.y = 131160; m.fechaMenu(); m.usa(m.NOR.LAMP[0]); { const o = m.G.menu.opcoes[0]; m.fechaMenu(); o.f(); }", "roda(400, () => 0)"),
  'mina': ('no segundo andar da Mina Funda, com o bicho atrás', "hora(11); m.entraCasa('mina2'); I.guarda(m.eu.corpo.grade, 'lampiao', 1); m.eu.corpo.lampiaoAceso = true; m.eu.x = 48760; m.eu.y = 131300", "(anda('KeyS', 'ShiftLeft'), roda(400, i => { calmo(); if (i === 200) anda('KeyW', 'ShiftLeft'); }))"),
  'povo': ('de noite na parada do povo das Dunas', "hora(22.5); { const f = m.DUN.zaira; vai(f.x, f.y + 200); }", "(anda('KeyD'), roda(400, i => { calmo(); if (i === 200) anda('KeyA'); }))"),
  'noite': ('de noite no Ponto Final', "hora(22.5); vai(L.cidade.x, L.cidade.y + 100)", "(anda('KeyD'), roda(600, i => { calmo(); if (i === 300) anda('KeyA'); }))"),
  'base': ('a base cheia, de noite', "hora(21); vai(14000, 21500)", "(async () => { const X = 14000, Y = 21500, B = m.BAS, l = [['marco', -330, 60, 0], ['tenda', -700, -60, 0], ['fogo', 170, 90, 0], ['bau', -330, -50, 0], ['cocho', 370, -40, 0], ['casa', -20, -330, 0], ['casa', 480, -330, 0], ['talha', 250, -260, 0], ['bancada', -600, 200, 0], ['forno', -420, 230, 0], ['poco', -230, 260, 0], ['horta', 60, 300, 0], ['curtume', 370, 300, 0], ['salga', 620, 300, 0], ['torre', 800, 100, 0], ['banca', 620, 60, 0]]; for (let x = -900; x <= 900; x += 240) { l.push(['muro', x, -540, 0], ['muro', x, 560, 0]); } for (let y = -440; y <= 480; y += 120) l.push(['muro', -1000, y, 1], ['muro', 1000, y, 1]); for (const x of [-800, -400, 400, 800]) l.push(['lampiao', x, 420, 0], ['lampiao', x, -120, 0]); m.G.base.b = { x: X, y: Y, dia: m.G.dia, pecas: l.map(([t, x, y, g]) => ({ t, g, x: X + x, y: Y + y, obra: 0, ...(['bau', 'casa'].includes(t) ? { grade: I.novaGrade(8, 6) } : {}), ...(t === 'fogo' ? { fim: m.G.dia * 1440 + 1439 } : {}) })) }; await B.monta(); vai(X, Y + 150); anda('KeyD'); const r = await roda(600, i => { calmo(); if (i === 200) anda('KeyA'); if (i === 400) anda('KeyD'); }); return r; })()"),
  'paineis': ('abrir mochila, treino, mundo e mapa', "hora(11); vai(L.cidade.x, L.cidade.y); for (let i = 0; i < 30; i++) I.guarda(m.eu.corpo.grade, ['pao', 'trapos', 'ferro', 'sucata', 'lenha'][i % 5], 2); m.G.visto.fill(1)", "(async () => { const l = [], q = []; for (const a of ['personagem', 'mochila', 'treino', 'mundo', 'mapa', 'mapa']) { calmo(); m.G.menu = null; const f = () => m.abrePainel(a); let r = await roda(1, f); l.push(performance.now() * 0 + r.l[0]); q.push(r.q[0]); const t = performance.now(); calmo(); m.abrePainel(a); l.push(performance.now() - t); q.push(t); r = await roda(40); l.push(...r.l); q.push(...r.q); } calmo(); return { l, q }; })()"),
  'salvar': ('salvar cinco vezes', "hora(11); vai(L.cidade.x, L.cidade.y); for (let i = 0; i < m.G.visto.length; i++) m.G.visto[i] = Math.random() < .5 ? 1 : 0", "(async () => { const l = [], q = []; for (let i = 0; i < 5; i++) { const t = performance.now(); m.SAVE.grava(3, m.dadosSave()); l.push(performance.now() - t); q.push(t); const r = await roda(20, () => calmo()); l.push(...r.l); q.push(...r.q); } return { l, q }; })()"),
  'dia': ('virar o dia (dez manhãs)', "vai(L.cidade.x, L.cidade.y)", "(async () => { const l = [], q = []; for (let i = 0; i < 10; i++) { m.G.dia++; hora(5.98); const r = await roda(100, () => calmo()); l.push(...r.l); q.push(...r.q); } return { l, q }; })()"),
  'tuneis': ('nos túneis', "hora(11); vai(L.cidade.x, L.cidade.y); Object.assign(m.eu, { sub: true, x: W.SALAS ? W.SALAS[0][0] + W.SALAS[0][2] / 2 : W.TUNEL.box[0] + 600, y: W.SALAS ? W.SALAS[0][1] + W.SALAS[0][3] / 2 : W.TUNEL.box[1] + 600 })", "(anda('KeyD'), roda(400, () => calmo()))"),
  # ---- do jeito que o Caio joga: save avançado, o grupo todo junto, corpos no chão, gente ferida, corpo nas costas, loja, sono ----
  'grupo': ('viagem com o Sarko, o Joca, o contratado, o Biscoito e um bicho de carga', "grupo(); hora(11); vai(L.acampamento.x + 600, L.acampamento.y + 900); junta()", "(anda('KeyD', 'ShiftLeft'), roda(900, i => { calmo(); if (i === 300) anda('KeyS'); if (i === 600) anda('KeyA', 'ShiftLeft'); }))"),
  'chacina': ('o grupo mata o acampamento inteiro e os corpos ficam', "grupo(); hora(11); vai(L.acampamento.x, L.acampamento.y + 200); junta(); window.BR = cerca(14)",
              "roda(900, i => { calmo(); if (i % 25 === 0) N.E.apertou.add('KeyJ'); for (const [k, b] of BR.entries()) { b.raiva = m.G.t + 9; if (i === 120 + k * 45 && !b.caido) { b.vida = 0.01; m.derruba(b, { por: m.eu }); m.CAT.mata(b); } } })"),
  'feridos': ('o grupo volta todo ferido, mancando', "grupo(); hora(16); vai(L.cidade.x - 400, L.cidade.y + 200); junta(); ['pernas', 'braco', 'tronco', 'cabeca'].forEach((q, i) => m.FER.machuca([m.eu, ...NOS][i], q, .6))", "(anda('KeyD'), roda(600, i => { calmo(); if (i === 300) { anda('KeyA'); m.FER.machuca(m.eu, 'braco', .7); } }))"),
  'costas': ('levar um corpo nas costas, com o grupo atrás', "grupo(); hora(11); vai(L.cidade.x - 1500, L.cidade.y + 1800); junta(); window.CORPO = m.bandidos.find(b => b.procurado && b.arte) || m.bandidos.find(b => b.arte); Object.assign(CORPO, { oculto: false, caido: true, vida: 0, sub: false, x: m.eu.x + 50, y: m.eu.y, acorda: m.G.t + 1e6, estado: 'livre', acao: null })",
             "roda(600, i => { calmo(); if (i === 20) m.CAR.pega(CORPO); if (i === 130) anda('KeyD'); if (i === 330) anda(); if (i === 340) m.CAR.poe(); if (i === 420) anda('KeyA', 'ShiftLeft'); })"),
  'loja': ('comprar, vender e trocar de boneco no menu', "grupo(); hora(11); vai(L.cidade.x, L.cidade.y); junta()", "(async () => { const l = [], q = []; const mais = r => { l.push(...r.l); q.push(...r.q); }; for (const [c, k] of [['armas', 'bento'], ['utilidades', 'lauro'], ['roupas', 'iris'], ['bar', 'tonha']].filter(z => m.LOJAS[z[1]])) { const C = W.CASAS.find(x => x.id === c); if (C) { vai(C.porta.x, C.porta.y + 60); junta(); await roda(75, () => calmo()); /* o salto até a porta é só do teste */ m.entraCasa(c); mais(await roda(30, () => calmo())); } m.abreLoja(k); mais(await roda(25, i => { if (i === 5) N.E.apertou.add('ArrowRight'); if (i === 12) N.E.apertou.add('Enter'); })); m.fechaPainel(); if (C) { m.saiCasa(c); mais(await roda(20, () => calmo())); } } m.abrePainel('personagem'); for (const w of ['joca', 'joca2', 'eu']) { P.trocaQuem(w); mais(await roda(15)); } m.fechaPainel(); return { l, q }; })()"),
  'dormir': ('dormir e desmaiar, com o mundo andando', "grupo(); hora(20); vai(L.cidade.x, L.cidade.y + 300); junta()", "(async () => { const l = [], q = []; for (const t of ['sono', 'desmaio', 'sono', 'nocaute']) { calmo(); m.eu.need.sono = .9; m.comecaEvento(t, { seguro: true }); const r = await roda(200, i => { if (i > 150 && m.G.evento) m.G.evento = null; }); l.push(...r.l); q.push(...r.q); calmo(); hora(20); } return { l, q }; })()"),
  'cheio': ('jogo de muitos dias: 40 corpos, 400 coisas no chão e as mochilas cheias', "grupo(); hora(11); vai(20000, 20000); junta(); m.G.carcacas = Array.from({ length: 40 }, (_, i) => ({ x: 20000 + (i % 8) * 90 - 300, y: 20000 + (i >> 3) * 70 - 200, folha: 'bandido', roupa: {}, t0: m.agoraDia() - .1, comido: 0, sub: false, fera: null, arte: (m.bandidos[i % 12] || {}).arte })); m.G.noChao = Array.from({ length: 400 }, (_, i) => ({ id: ['pao', 'ferro', 'trapos', 'lenha'][i % 4], q: 1, x: 19200 + (i % 25) * 64, y: 19500 + (i / 25 | 0) * 60 })); for (const g of [m.eu.corpo.grade, m.joca.corpo.grade]) for (let i = 0; i < 40; i++) I.guarda(g, ['pao', 'trapos', 'ferro', 'sucata', 'lenha'][i % 5], 3)", "(anda('KeyD'), roda(600, i => { calmo(); if (i === 200) anda('KeyA', 'ShiftLeft'); if (i === 400) m.dadosSave(); }))"),
  'carregar': ('carregar um save no meio do jogo', "grupo(); vai(L.cidade.x, L.cidade.y); junta()", "(async () => { const l = [], q = [], S = JSON.stringify(m.dadosSave()); for (let i = 0; i < 3; i++) { const t = performance.now(); m.aplicaSave(JSON.parse(S)); m.G.modo = 'jogo'; l.push(performance.now() - t); q.push(t); const r = await roda(60, () => calmo()); l.push(...r.l); q.push(...r.q); } return { l, q }; })()"),
  'fuga': ('o Brasa corre atrás de você até a cidade, com guardas', "grupo(); hora(11); vai(L.cidade.x, W.estica(0, W.MURALHA.y0)[1] - 1200); junta(); window.BR = [m.bandidos[3], ...cerca(6)]; Object.assign(BR[0], { oculto: false, caido: false, vida: 1, x: m.eu.x - 200, y: m.eu.y - 100, ia: 'luta', viu: 1, raiva: 1e9 })", "(anda('KeyS', 'ShiftLeft'), roda(900, i => { calmo(); if (i % 30 === 0) N.E.apertou.add('KeyJ'); }))"),
}
def conta(l):
    s = sorted(l); n = len(s); return {'quadros': n, 'media': sum(s) / n, 'p99': s[min(n - 1, int(n * .99))], 'pior': s[-1], 'mais16': sum(v > 16.7 for v in s), 'mais33': sum(v > 33.4 for v in s)}

def funcoes(perfil, de=None, ate=None):   # tempo de cada função (própria e com as que ela chama), em ms; de/ate em microssegundos do perfil
    nos = {x['id']: x for x in perfil['nodes']}; pai = {c: x['id'] for x in perfil['nodes'] for c in x.get('children', [])}
    t = perfil['startTime']; pr, tot = {}, {}
    for i, d in zip(perfil['samples'], perfil['timeDeltas']):
        t += d
        if de and not (de <= t <= ate): continue
        k = i; vistos = set(); primeira = True
        while k is not None:
            f = nos[k]['callFrame']; nome = f"{f['functionName'] or '(anon)'} {f['url'].split('/')[-1].split('?')[0]}:{f['lineNumber'] + 1}"
            if primeira: pr[nome] = pr.get(nome, 0) + d / 1000; primeira = False
            if nome not in vistos: vistos.add(nome); tot[nome] = tot.get(nome, 0) + d / 1000
            k = pai.get(k)
    return pr, tot

def abre(p):
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--js-flags=--expose-gc', '--enable-precise-memory-info']); pg = b.new_page(viewport={'width': 1920, 'height': 1080}); erros = []
    pg.on('pageerror', lambda x: erros.append(str(x)[:500])); pg.on('console', lambda m: m.type == 'error' and erros.append(m.text[:300])); pg.add_init_script(INICIO)
    if SEM_NITIDAS:   # nada disto vai para o jogo: o arquivo é trocado só no caminho até este navegador
        pg.route('**/nitido.js*', lambda r: r.fulfill(body=re.sub(r'NITIDAS = \[[^\]]*\]', 'NITIDAS = []', open('nitido.js').read()), content_type='text/javascript'))
    if 'semluz' in ARGS: pg.add_init_script("localStorage.setItem('rahal-mvp-opcoes', JSON.stringify({ luzviva: false }))")
    t = time.time(); pg.goto(f'http://localhost:{PORTA}/experimentos/mvp-deserto/'); pg.wait_for_function('window.__mvp', timeout=90000); pronto = time.time() - t
    for _ in range(20):
        if pg.evaluate('__mvp.G.modo') == 'jogo': break
        pg.keyboard.press('Escape' if pg.evaluate('__mvp.G.modo') == 'abertura' else 'KeyC' if pg.evaluate('__mvp.CRI.aberto()') else 'Enter'); pg.wait_for_timeout(300)
    pg.evaluate(AJUDA.replace('!PINTA', 'false' if PINTA else 'true')); return b, pg, erros, pronto

# o mais que cada cena pode pesar: média, 99% dos quadros e quantos em cada cem passam de 33 ms (medido em 23/12/2026, com folga de umas duas vezes)
LIMITE = {'media': 9, 'p99': 30, 'mais33': 0.5}
FALHAS = []
def ok(c, t):
    print(('OK    ' if c else 'FALHA ') + t, flush=True)
    if not c: FALHAS.append(t)
def lerdeza(pg):   # quanto este computador está mais lento que o da medida (ou ocupado): os limites crescem junto
    return max(1, pg.evaluate("(() => { const v = []; for (let r = 0; r < 7; r++) { const t = performance.now(); let a = 1, s = 0; for (let i = 0; i < 6e6; i++) { a = Math.imul(a, 16807) ^ i; s += Math.sqrt(a & 65535); } v.push(performance.now() - t + (s < 0)); } return v.sort((a, b) => a - b)[3]; })()") / REF)
REF = 12.0
def prova(nomes):
    with sync_playwright() as p:
        b, pg, erros, _ = abre(p); k = lerdeza(pg)
        for n in nomes:
            titulo, antes, codigo = CENAS[n]
            def mede():
                pg.evaluate(f"async () => {{ anda(); {antes}; await roda({20 if n in ('mapa', 'cidade', 'casas') else 60}, () => calmo()); }}")
                c = conta(pg.evaluate(f'async () => await ({codigo})')['l'][1:]); c['mais33'] = 100 * sum(1 for _ in range(c['mais33'])) / c['quadros']; c['urg'] = pg.evaluate('window.NA_PORTA') if n == 'casas' else 0; return c
            passa = lambda c: all(c[x] <= LIMITE[x] * k for x in LIMITE)
            c = mede()
            if not passa(c): k = max(k, lerdeza(pg)); c = mede()   # uma segunda chance: o computador pode ter engasgado sozinho
            ok(passa(c), f"{titulo}: média {c['media']:.1f} ms, 99% até {c['p99']:.1f}, pior {c['pior']:.1f}, acima de 33 ms {c['mais33']:.1f}% (limites {LIMITE['media'] * k:.0f}, {LIMITE['p99'] * k:.0f} e {LIMITE['mais33'] * k:.1f}%)")
            if n == 'casas': ok(c['urg'] <= 10, f"o chão das casas já está pintado quando a porta abre (pintados às pressas: {c['urg']}; antes do ajudante eram 95)")
        ok(not erros, f'sem erros no console {erros[:3]}'); b.close()

def memoria(b):   # megas de verdade, de todos os processos deste navegador
    c = b.new_browser_cdp_session(); t = 0; memoria.partes = {}
    for x in c.send('SystemInfo.getProcessInfo')['processInfo']:
        try: v = sum(int(l.split()[1]) for l in open(f"/proc/{x['id']}/smaps_rollup") if l.startswith('Pss:')) / 1024
        except OSError: continue
        t += v; memoria.partes[x['type']] = memoria.partes.get(x['type'], 0) + v
    c.detach(); return t

def uma_hora(minutos):   # cada minuto do jogo num lugar diferente; o jogo anda sem esperar o relógio
    with sync_playwright() as p:
        b, pg, erros, _ = abre(p); print(f'começo: {memoria(b):.0f} MB', flush=True); l = []
        for i in range(minutos):
            pg.evaluate("""async i => { const k = Object.keys(L).filter(k => L[k].x), a = L[k[i * 7 % k.length]]; vai(a.x + 60, a.y + 240); const T = ['KeyD', 'KeyS', 'KeyA', 'KeyW'];
              for (let n = 0; n < 600; n++) { calmo(); if (n % 100 === 0) anda(T[(n / 100) % 4], 'ShiftLeft'); for (let s = 0; s < 5; s++) { m.passo(1 / 60); m.G.poeira.length > 900 && (m.G.poeira.length = 900); } umQuadro(); await respira(); } anda(); gc(); }""", i)
            if i % 5 == 4:
                q = pg.evaluate("({ js: performance.memory.usedJSHeapSize / 1e6, gente: m.ARTE.mega(), casas: m.NIT.mega(), coisas: m.M.coisas.length })"); l.append(memoria(b))
                print(f"{i + 1} min: {l[-1]:.0f} MB (contas {q['js']:.0f}, folhas de gente {q['gente']:.0f}, construções {q['casas']:.0f}) " + ' '.join(f'{k} {v:.0f}' for k, v in memoria.partes.items()), flush=True)
        print('erros:', erros[:3]); b.close(); return l

if __name__ == '__main__':
    HORA = next((int(a[5:]) for a in ARGS if a.startswith('hora=')), 0)
    if HORA: uma_hora(HORA); sys.exit()
    if 'prova' in ARGS: prova(list(CENAS) if QUAIS == 'tudo' else QUAIS.split(',')); sys.exit(1 if FALHAS else 0)
    nomes = list(CENAS) if QUAIS == 'tudo' else QUAIS.split(','); saida = {}
    with sync_playwright() as p:
        b, pg, erros, pronto = abre(p); lon = pg.evaluate('LONGAS'); saida['abrir'] = {'segundos': pronto, 'travadas': [round(d) for _, d in lon]}
        print(f"abrir o jogo: {pronto:.1f} s; a maior parada {max([d for _, d in lon] or [0]):.0f} ms", flush=True)
        cdp = pg.context.new_cdp_session(pg)
        if PERFIL: cdp.send('Profiler.enable'); cdp.send('Profiler.setSamplingInterval', {'interval': 200})
        for n in nomes:
            titulo, antes, codigo = CENAS[n]
            pg.evaluate(f"async () => {{ anda(); {antes}; await roda({20 if n in ('mapa', 'cidade', 'cidades', 'casas') else 60}, () => calmo()); }}")
            if PERFIL: cdp.send('Profiler.start'); t0 = pg.evaluate('performance.now()')
            r = pg.evaluate(f'async () => await ({codigo})'); c = saida[n] = conta(r['l'])
            print(f"{titulo}: média {c['media']:.1f} ms, 99% até {c['p99']:.1f}, pior {c['pior']:.1f}; acima de 16: {c['mais16']}, de 33: {c['mais33']} ({c['quadros']} quadros)", flush=True)
            if PERFIL:
                pf = cdp.send('Profiler.stop')['profile']; pr, tot = funcoes(pf); q = c['quadros']
                print('   próprio:', '; '.join(f'{k} {v / q:.2f}' for k, v in sorted(pr.items(), key=lambda z: -z[1])[:14]))
                print('   total:  ', '; '.join(f'{k} {v / q:.2f}' for k, v in sorted(tot.items(), key=lambda z: -z[1])[2:26]))
                for i in sorted(range(q), key=lambda i: -r['l'][i])[:4]:
                    a = pf['startTime'] + (r['q'][i] - t0) * 1000; pr, tot = funcoes(pf, a, a + r['l'][i] * 1000 + 1500)
                    print(f"   quadro {i} ({r['l'][i]:.1f} ms):", '; '.join(f'{k} {v:.1f}' for k, v in sorted(tot.items(), key=lambda z: -z[1])[2:14]))
        print('erros:', erros[:3]); b.close()
    if JSON: json.dump(saida, open(JSON, 'w'))
