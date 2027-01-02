"""A criação de personagem (31/12/2026): a tela, as escolhas, o que muda no mundo, o barbeiro e o save.
Uso: python3 teste_cara.py PORTA [tela mouse controle guarda comeca mundo barbeiro save antigo desenho tudojunto peso]"""
import json, sys, time
from regioes_teste import ok, roda
BASE = """() => { window.AP = m.AP; window.T = () => m.CRI.estado(); window.tl = s => { for (let i = 0; i < s * 30; i++) { m.passo(1 / 30); m.E && m.E.apertou.clear(); } };
  window.cria = () => { limpa(); m.pausaTeste = false; m.criaPersonagem(); }; window.ate = id => { const t = T(); t.sel = t.l.findIndex(o => o.id === id); return t.sel; };
  window.novaCom = c => { limpa(); m.novoJogo(c.raca, c); G.modo = 'jogo'; document.querySelector('#inicio').classList.remove('on'); }; window.PR = i => ({ ...AP.PRONTOS[i] });
  window.gente0 = m.gente; window.perto = p => { m.pausaTeste = true; pasta(p.x + 40, p.y + 30, !!p.sub); }; window.fala = () => { const f = G.fala; return f && f.linhas; }; }"""
PAD = "() => { window.__pad = { axes: [0,0,0,0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, value: 0 })) }; window.semPad = false; navigator.getGamepads = () => semPad ? [] : [{ id: 'xbox falso', connected: true, mapping: 'standard', index: 0, axes: __pad.axes, buttons: __pad.buttons, timestamp: performance.now() }]; }"
def espera(J, ms=160): J.pg.wait_for_timeout(ms)
def tecla(J, *t):
    for k in t: J.pg.keyboard.press(k); espera(J, 130)
def bot(J, i, ms=90): J.e(f'__pad.buttons[{i}].pressed = true; __pad.buttons[{i}].value = 1'); espera(J, ms); J.e(f'__pad.buttons[{i}].pressed = false; __pad.buttons[{i}].value = 0'); espera(J, 140)
def eixo(J, i, v, ms=90): J.e(f'__pad.axes[{i}] = {v}'); espera(J, ms); J.e(f'__pad.axes[{i}] = 0'); espera(J, 140)
def pronto(J, s=12):   # a pessoa apareceu no meio e o retrato do lado
    J.pg.wait_for_function("() => !document.getElementById('criacao').classList.contains('vem')", timeout=s * 1000)

def tela(J):
    J.e(BASE); J.e('cria()'); espera(J, 400); e = J.e
    ok(e("[m.CRI.aberto(), T().aba, T().cara.raca]") == [True, 'raca', 'humano'], 'Novo jogo abre a criação')
    vistas = []
    for _ in range(5): vistas.append(e('T().aba')); tecla(J, 'KeyE')
    ok(vistas == ['raca', 'corpo', 'cabelo', 'marcas', 'antes'] and e('T().aba') == 'raca', f'E passa pelas cinco abas e volta {vistas}')
    for raca in ('humano', 'escamado', 'casco'):
        e("r => { document.querySelector('#crAbas [data-aba=raca]').click(); while (T().cara.raca !== r) document.querySelector('#crLista [data-raca=' + r + ']').click(); }", raca); falta = []; n = 0
        for a in ('corpo', 'cabelo', 'marcas', 'antes'):
            e("a => document.querySelector('#crAbas [data-aba=' + a + ']').click()", a); espera(J, 80)
            for i in range(e('T().l.length - 1')):
                o = e("i => { T().sel = i; const o = T().l[i]; return [o.id, o.tipo || '']; }", i)
                if o[0] == 'nome': continue
                a0 = e("id => T().cara[id]", o[0]); tecla(J, 'ArrowRight'); a1 = e("id => T().cara[id]", o[0]); tecla(J, 'ArrowLeft'); a2 = e("id => T().cara[id]", o[0]); n += 1
                if a0 == a1 and o[1] != 'passo' and e("i => T().l[i] && (T().l[i].op || []).length > 1", i) or o[1] != 'passo' and a2 != a0: falta.append([o[0], a0, a1, a2])
        ok(not falta and n > 10, f'{raca}: as {n} linhas mudam para a direita e voltam para a esquerda {falta}')
        r = e("() => { const a = document.querySelector('#crLista'), b = document.querySelector('#criacao'); return [b.scrollWidth <= innerWidth + 1, b.scrollHeight <= innerHeight + 1]; }"); ok(all(r), f'{raca}: nada sai da tela {r}')
    for w, h in ((1920, 1080), (1366, 768), (1024, 640)):
        J.pg.set_viewport_size({'width': w, 'height': h}); espera(J, 300); ruim = []
        for a in ('raca', 'corpo', 'cabelo', 'marcas', 'antes'):
            e("a => document.querySelector('#crAbas [data-aba=' + a + ']').click()", a); espera(J, 120)
            r = e("""() => { const c = ['crTopo', 'crEsq', 'crBoneco', 'crRetrato', 'crPe', 'crQuem', 'crMinis'].map(i => [i, document.getElementById(i).getBoundingClientRect()]).filter(x => x[1].width); const fora = c.filter(([i, q]) => q.left < -1 || q.top < -1 || q.right > innerWidth + 1 || q.bottom > innerHeight + 1).map(x => x[0]);
              const bate = (a, b) => { const A = c.find(x => x[0] === a), B = c.find(x => x[0] === b); return A && B && A[1].left < B[1].right - 2 && B[1].left < A[1].right - 2 && A[1].top < B[1].bottom - 2 && B[1].top < A[1].bottom - 2; }; return [fora, [['crEsq', 'crRetrato'], ['crEsq', 'crPe'], ['crMinis', 'crPe'], ['crTopo', 'crRetrato'], ['crTopo', 'crEsq'], ['crRetrato', 'crMinis']].filter(p => bate(...p))]; }""")
            if r[0] or r[1]: ruim.append([a, r])
        ok(not ruim, f'{w}×{h}: tudo cabe e nada fica em cima de nada {ruim}')
        J.pg.screenshot(path=f'fotos/cara_{w}.png')
    J.pg.set_viewport_size({'width': 1280, 'height': 720}); espera(J, 300)
    tecla(J, 'KeyF'); ok(e('T().roupa') == 1, 'F troca a roupa de prova'); tecla(J, 'KeyG'); ok(e('T().gesto') == 1, 'G faz andar'); d = e('T().dir'); tecla(J, 'KeyX'); ok(e('T().dir') != d, 'X gira')
    t = e('AP.texto(T().cara)'); tecla(J, 'KeyR'); ok(e('AP.texto(T().cara)') != t and e('T().cara.raca') == 'casco', 'R sorteia e fica na mesma raça')
    tecla(J, 'Escape'); ok(not e('m.CRI.aberto()') and 'Novo jogo' in J.op(), 'Esc volta para o começo')

def mouse(J):
    J.e(BASE); J.e('cria()'); espera(J, 400); pg = J.pg; e = J.e
    pg.locator('#crAbas [data-aba=corpo]').click(); espera(J); ok(e('T().aba') == 'corpo', 'clicar na aba')
    pg.locator('#crLista .crL:has(.crCores) i').nth(7).click(); espera(J); ok(e('T().cara.pele') == 7, 'clicar numa cor de pele')
    i = e("T().l.findIndex(o => o.id === 'rosto')"); v = e('T().cara.rosto'); pg.locator(f'#crLista .crL[data-i="{i}"] [data-seta="1"]').click(); espera(J, 600); ok(e('T().cara.rosto') != v, 'clicar na setinha')
    n = pg.locator('#crMinis figure').count(); pg.locator('#crMinis figure canvas').nth(0).click(); espera(J); ok(n > 2 and e('T().cara.rosto') == 0, f'clicar na miniatura ({n} rostos)')
    b = pg.locator('#crBoneco').bounding_box(); d = e('T().dir'); pg.mouse.move(b['x'] + 200, b['y'] + 250); pg.mouse.down(); pg.mouse.move(b['x'] + 260, b['y'] + 250, steps=6); pg.mouse.up(); ok(e('T().dir') != d, 'arrastar gira a pessoa')
    pg.locator('#crAbas [data-aba=antes]').click(); espera(J); pg.locator('#crNome').click(); pg.keyboard.press('Control+A'); pg.keyboard.type('Zé da <b>Lua</b> com nome comprido'); espera(J)
    r = e("[T().cara.nome, T().aba, document.getElementById('crQuem').textContent]"); ok(r[1] == 'antes' and '<' not in r[0] and len(r[0]) <= 16 and r[0] == r[2], f'escrever o nome não mexe na tela, e o que não é letra não entra {r}'); pg.keyboard.press('Enter'); espera(J)
    pg.locator('#crLista .crL.gr').click(); espera(J, 500); ok(e('G.modo') == 'abertura' and not e('m.CRI.aberto()'), 'clicar em Começar começa'); ok(e('eu.cara.nome') == r[0], 'com o nome escrito')

def controle(J):
    J.e(BASE); J.e(PAD); bot(J, 0); J.e('cria()'); espera(J, 400); e = J.e
    bot(J, 5); ok(e('T().aba') == 'corpo', 'RB passa a aba'); bot(J, 4); ok(e('T().aba') == 'raca', 'LB volta')
    eixo(J, 0, 1); ok(e('T().cara.raca') == 'escamado', 'a alavanca troca a raça'); bot(J, 15); ok(e('T().cara.raca') == 'casco', 'e a cruzinha também')
    bot(J, 5); s = e('T().sel'); eixo(J, 1, 1); ok(e('T().sel') == s + 1, 'para baixo desce uma linha'); e("ate('altura')"); J.e('__pad.axes[0] = 1'); espera(J, 4000); J.e('__pad.axes[0] = 0'); ok(e('T().cara.altura') == 8, 'segurar a alavanca corre até o fim'); espera(J)
    d = e('T().dir'); eixo(J, 2, 1, 200); ok(e('T().dir') != d, 'o analógico direito gira'); r = e('T().roupa'); bot(J, 2); ok(e('T().roupa') != r, 'X troca a roupa'); bot(J, 7); ok(e('T().gesto') == 1, 'RT faz andar')
    t = e('AP.texto(T().cara)'); bot(J, 3); ok(e('AP.texto(T().cara)') != t, 'Y sorteia'); ok('RB' in e("document.getElementById('crAbas').innerText"), 'os botões na tela são os do controle'); J.pg.screenshot(path='fotos/cara_controle.png')
    while e('T().aba') != 'antes': bot(J, 5)
    e("ate('nome')"); n = e('T().cara.nome'); bot(J, 0); ok(e('T().cara.nome') != n, 'sem teclado, A dá outro nome'); bot(J, 9); espera(J, 400); ok(e('G.modo') == 'abertura', 'Start começa'); J.e('semPad = true')

def guarda(J):
    J.e(BASE); J.e("localStorage.removeItem('rahal-mvp-caras')"); J.e('cria()'); espera(J, 300); e = J.e
    for i in range(3): tecla(J, 'KeyR'); e("T().l.find(o => o.id === 'guardar').f()")
    ok(e("JSON.parse(localStorage.getItem('rahal-mvp-caras')).length") == 3, 'guarda três'); e("T().l.find(o => o.id === 'guardar').f()"); ok(e("JSON.parse(localStorage.getItem('rahal-mvp-caras')).length") == 3, 'a mesma não entra duas vezes')
    e("ate('guardada')"); t = e('AP.texto(T().cara)'); tecla(J, 'ArrowRight'); ok(e('T().guardada') >= 0 and e('AP.texto(T().cara)') != t, 'dá para escolher outra guardada'); tecla(J, 'Delete'); ok(e("JSON.parse(localStorage.getItem('rahal-mvp-caras')).length") == 2, 'e apagar')
    for i in range(12): tecla(J, 'KeyR'); e("T().l.find(o => o.id === 'guardar').f()")
    ok(e("JSON.parse(localStorage.getItem('rahal-mvp-caras')).length") == 10, 'no máximo dez')
    t = e('AP.texto(T().cara)'); e("T().l.find(o => o.id === 'levar').f()"); espera(J); x = e("document.getElementById('caraTexto').value"); ok(x == t and len(x) < 90, f'vira um texto curto: {x}'); J.escolhe('Pronto'); tecla(J, 'KeyR')
    e("T().l.find(o => o.id === 'colar').f()"); espera(J); e("document.getElementById('caraCola').value = 'bobagem'; G.menu.opcoes[0].f()"); ok(e('!!G.menu && m.CRI.aberto()'), 'texto errado não quebra nada'); e("x => { document.getElementById('caraCola').value = ' ' + x + ' '; G.menu.opcoes[0].f(); }", x); ok(e('AP.texto(T().cara)') == x, 'e o certo traz a mesma pessoa')
    r = e("() => { let n = 0; for (let i = 0; i < 2000; i++) { const c = AP.sorteia({ ...AP.PRONTOS[i % 12] }, null), t = AP.texto(c); if (AP.texto(AP.deTexto(t)) !== t) n++; } for (const t of ['', 'RAHAL', 'RAHAL.h', 'RAHAL.x.999', 'RAHAL.h.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', null, 'RAHAL.c.-1.-1']) { try { const c = AP.deTexto(t); AP.folhas(c); } catch (e) { if (!(e instanceof Error)) n++; } } return n; }"); ok(r == 0, 'duas mil pessoas vão e voltam iguais'); e("localStorage.removeItem('rahal-mvp-caras')")

def comeca(J):
    J.e(BASE); e = J.e
    for i in (0, 1, 5, 9):
        r = e("i => { const c = PR(i); novaCom(c); roda(1); const P = AP.PASSADOS[c.passado]; return [eu.raca === c.raca, eu.cara.nome === c.nome, P[3].map(k => Math.floor(G.treino[k])), Object.values(G.treino).filter(v => v >= 2).length, eu.corpo.eq.tronco, eu.corpo.eq.pes, m.corpoEu(), AP.corpoDe(c)]; }", i)
        ok(r[:2] == [True, True] and r[2] == [3, 3] and r[3] == 2 and not r[4] and not r[5] and r[6] == r[7], f'começa com a cara e o nome, de trapo, e sabendo um pouco de duas coisas {r}')
    r = e("""() => { const l = []; for (const p of [0, 8]) for (const a of [0, 8]) { novaCom({ ...PR(0), porte: p, altura: a }); roda(.5); l.push([m.velMax ? m.velMax() : 0, eu.raio, Math.round(eu.vida * 100), m.CAR && m.CAR.total ? 0 : 0].join()); } return new Set(l).size; }"""); ok(r == 1, 'alto, baixo, largo ou magro: a força é a mesma')
    r = e("() => { novaCom({ ...PR(0), nome: '' }); return [m.PES.nome(), m.SAVE.resumo ? 1 : 0]; }"); ok(r[0] == '', 'sem nome também funciona')

def mundo(J):
    J.e(BASE); e = J.e
    r = e("""() => { const out = [], dono = { carregador: 'odete', cacador: 'celeste', ferreiro: 'armeiro', soldado: 'guardaPF', curandeiro: 'joana', ladrao: 'lua' };
      AP.PASSADOS.forEach((P, i) => { novaCom({ ...PR(0), passado: i, motivo: 4 }); const q = dono[P[0]], p0 = m.PES.antes(q); G.conversa[q] = 1; const a = m.PES.antes(q), b = m.PES.antes(q); G.dia++; const c = m.PES.antes(q); out.push([P[0], p0, !!a, b, c === null || !a || c.join() !== a.join()]); }); return out; }""")
    ok(all(x[1] is None and x[2] and x[3] is None and x[4] for x in r), f'para cada passado há alguém que lembra, uma vez só, e nunca na primeira conversa {r}')
    r = e("""() => { novaCom({ ...PR(0), motivo: 0, passado: 0, nome: 'Davi' }); const o = []; G.conversa.celeste = 2; for (let d = 1; d < 6; d++) { G.dia = d; const l = m.PES.antes('celeste'); o.push(l ? l.join(' ') : null); } return o; }"""); ok(r[0] and 'Davi' in r[0] and '{n}' not in r[0] and r[1:] == [None] * 4, f'a Celeste pergunta o nome, uma vez {r}')
    r = e("() => { const t = 'E você, forasteiro? Senta aí, rapaz, meu filho.'; novaCom(PR(1)); const a = m.PES.trata(t); novaCom(PR(0)); return [a, m.PES.trata(t) === t]; }"); ok('moça' in r[0] and 'minha filha' in r[0] and 'forasteira' in r[0] and r[1], f'quem fala com você combina com o corpo escolhido {r[0]}')
    r = e("""() => { novaCom({ ...PR(0), nome: 'Davi' }); const s = []; m.balao0 = 0; G.baloes = []; const j = m.joca; j.preso = false; j.oculto = false; j.modo = 'segue'; j.x = eu.x + 60; j.y = eu.y; j.sub = eu.sub; for (let i = 0; i < 40; i++) { G.baloes = []; m.PES.passo(700); s.push(...G.baloes.map(b => b.txt)); } return [s.length, s.every(t => !t.includes('{n}')), s.some(t => t.includes('Davi')), Math.max(0, ...s.map(t => t.length))]; }"""); ok(r[0] > 5 and r[1] and r[2], f'quem anda com você usa o seu nome {r}')
    r = e("() => { novaCom(PR(0)); G.conversa.odete = 1; eu.cara.antiga = true; return m.PES.antes('odete'); }"); ok(r is None, 'em save antigo ninguém inventa um passado')
    r = e("() => { const l = AP.VOZES.map((v, i) => { novaCom({ ...PR(0), voz: i }); return m.PES.voz().tom; }); return [new Set(l).size, l.length]; }"); ok(r[0] == r[1], f'cada voz tem um som {r}')

def barbeiro(J):
    J.e(BASE); e = J.e
    for n in ('navalha', 'tesoura', 'lixa'):
        e("n => { novaCom(PR(0)); G.dia = 3; hora(12); eu.corpo.cunhas = 500; const p = m.BARBEIROS.find(b => b.id === n); perto(p); m.falaCidadao(p); }", n); l = J.passa(); op = J.op(); ok(l and any('Cabelo, barba' in o for o in op), f'{n}: conversa e oferece {op}')
    J.escolhe('Cabelo, barba'); J.passa(); ok(e('m.CRI.aberto()') and e('T().abas') == ['cabelo', 'marcas'], 'só cabelo e marcas'); ok('cic' not in e('T().l.map(o => o.id)'), 'cicatriz não se troca')
    e('m.pausaTeste = false'); espera(J, 200); tecla(J, 'KeyR'); ok(e('T().cara.raca') == 'humano', 'sortear não muda a pessoa no barbeiro')
    e("T().l.find(o => o.id === 'fim').f()"); ok(e('eu.corpo.cunhas') == 500 and not e('m.CRI.aberto()'), 'não mudou nada, não paga')
    e("() => { const p = m.BARBEIROS[0]; perto(p); m.falaCidadao(p); }"); J.passa(); J.escolhe('Cabelo, barba'); J.passa(); e('m.pausaTeste = false'); espera(J, 200); c0 = e('eu.cara.cabelo'); e("ate('cabelo')"); tecla(J, 'ArrowRight'); e("T().l.find(o => o.id === 'fim').f(); m.pausaTeste = true"); l = J.passa()
    ok(e('eu.cara.cabelo') != c0 and e('eu.corpo.cunhas') == 470 and l, f'mudou o cabelo, paga trinta cunhas {l}'); ok(e('eu.cara.nome') == 'Davi' and e('m.corpoEu()') == 'homem', 'o resto continua igual')
    e("() => { eu.corpo.cunhas = 5; const p = m.BARBEIROS[0]; perto(p); m.falaCidadao(p); }"); J.passa(); ok(any('[não]' in o for o in J.op()), 'sem cunhas ele não corta'); e("() => { limpa(); const p = m.BARBEIROS[0]; eu.corpo.cunhas = 90; m.falaCidadao(p); }"); J.passa(); J.escolhe('Cabelo, barba'); J.passa(); e('m.pausaTeste = false'); espera(J, 250); e("ate('cabelo')"); tecla(J, 'ArrowRight', 'Escape'); ok(e('eu.corpo.cunhas') == 90 and not e('m.CRI.aberto()') and e('G.modo') == 'jogo', 'desistir não cobra nem sai do jogo')

def save(J):
    J.e(BASE); e = J.e
    r = e("""() => { const ruim = []; for (let i = 0; i < 12; i++) { const c = { ...PR(i), cabCor: 3 }; novaCom(c); roda(.3); const t = AP.texto(eu.cara), d = JSON.parse(JSON.stringify(m.dadosSave())); m.novoJogo(); m.aplicaSave(d); if (AP.texto(eu.cara) !== t || eu.cara.antiga || m.corpoEu() !== AP.corpoDe(c)) ruim.push(i); if (d.v && d.v !== 36) ruim.push('v'); } return [ruim, S.SAVE_V]; }"""); ok(r == [[], 36], f'salva e volta igual, as doze {r}')
    r = e("() => { novaCom(PR(0)); m.PES.comeca(null); G.pes.dito.passado = 4; const d = JSON.parse(JSON.stringify(m.dadosSave())); m.novoJogo(); const a = G.pes.dito.passado; m.aplicaSave(d); return [a || 0, G.pes.dito.passado]; }"); ok(r == [0, 4], f'o que já foi dito fica no save, e jogo novo começa limpo {r}')
    r = e("() => { novaCom(PR(1)); const d = JSON.parse(JSON.stringify(m.dadosSave())); d.eu.cara = { raca: 'x', cabelo: 999, pele: -4, nome: '<img src=x>', rosto: 'a' }; m.aplicaSave(d); roda(.3); return [eu.cara.raca, eu.cara.cabelo >= 0, eu.cara.pele >= 0, eu.cara.nome]; }"); ok(r[0] == 'humano' and r[1] and r[2] and '<' not in r[3], f'save estragado não quebra {r}')

def antigo(J):
    J.e(BASE); e = J.e
    for raca, folha in (('humano', 'andarilho'), ('escamado', 'escamado'), ('casco', 'casco')):
        r = e("""raca => { novaCom(PR({ humano: 0, escamado: 4, casco: 8 }[raca])); const d = JSON.parse(JSON.stringify(m.dadosSave())); delete d.eu.cara; delete d.eu.foto; delete d.pes; d.v = 34; const n = S.converte(d); m.aplicaSave(n); G.modo = 'jogo'; roda(1); return [n.v, eu.raca, !!eu.cara.antiga, !!eu.cara.gratis, m.corpoEu()]; }""", raca); ok(r == [36, raca, True, True, folha], f'{raca}: save antigo continua com a cara de sempre {r}')
    e("() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); m.aplicaSave(d); G.modo = 'jogo'; }"); ok(e('eu.cara.antiga && eu.cara.gratis'), 'e salvando de novo também')
    e("() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); d.eu.raca = 'humano'; m.aplicaSave(d); G.modo = 'jogo'; eu.corpo.cunhas = 50; perto(m.BARBEIROS[0]); m.falaCidadao(m.BARBEIROS[0]); }"); J.passa(); ok(any('Mudar tudo' in o for o in J.op()), 'o barbeiro oferece mudar tudo, de graça'); J.escolhe('Mudar tudo'); e('m.pausaTeste = false'); espera(J, 300)
    ok(e("T().abas") == ['corpo', 'cabelo', 'marcas', 'antes'] and not e("T().l.some(o => o.id === 'passado')"), 'com o corpo junto'); e("ate('corpo')"); tecla(J, 'ArrowRight'); e("T().l.find(o => o.id === 'fim').f()"); espera(J, 300)
    r = e("[!!eu.cara.antiga, !!eu.cara.gratis, m.corpoEu(), eu.corpo.cunhas]"); ok(r == [False, False, 'mulher', 50], f'uma vez, sem pagar {r}'); J.passa(); e("limpa(); m.falaCidadao(m.BARBEIROS[0])"); J.passa(); ok(not any('Mudar tudo' in o for o in J.op()), 'da segunda vez é como todo mundo')
    r = e("() => { const d = JSON.parse(JSON.stringify(m.dadosSave())); m.aplicaSave(d); return [!!eu.cara.antiga, m.corpoEu()]; }"); ok(r == [False, 'mulher'], f'e fica salvo {r}')

def desenho(J):   # toda opção tem desenho, e nenhuma pessoa fica sem cabeça
    J.e(BASE); e = J.e
    I = json.load(open('arte/heroi/cara/indice.json')); tem = set(I['folhas'])
    r = e("() => { const s = new Set(); for (const r of ['humano', 'escamado', 'casco']) for (let i = 0; i < 9000; i++) { const c = AP.sorteia({ ...AP.padrao(r) }, null), f = AP.folhas(c); for (const n of [...f.baixo, ...f.cima, ...f.topo]) s.add(n); } return [...s]; }")
    falta = sorted({n[1:] for n in r if n[0] in '@%'} - tem); ok(not falta, f'{len(r)} peças que podem ser escolhidas, todas desenhadas {falta[:20]}')
    suf = ['_carga', '_cava', '_manca', '_braco', '_costela', '_tonto', '_rasteja']; rostos = [n for n in tem if '_rosto' in n and not any(n.endswith(x) for x in suf)]; f2 = [n + x for n in rostos for x in suf if n + x not in tem]; ok(rostos and not f2, f'os rostos existem ferido, cavando e carregando {f2[:12]}')
    ret = {r: json.load(open(f'arte/heroi/cara/retrato_{r}.json')) for r in ('humano', 'escamado', 'casco')}; ok(all(ret.values()), 'os três retratos existem')
    for i in range(12):
        e("i => { novaCom(PR(i)); pasta(21500, 17500); hora(12); eu.dir = 0; }", i); J.foto(f'cara_p{i}', 1200)
        e('() => { m.meuRetrato(); }'); espera(J, 700 if i % 4 == 0 else 100)      # a folha da raça chega na primeira vez
        r = e("""() => { const u = m.HEROI.veste ? 1 : 0, A = m.retratoTeste ? 1 : 0; return [m.meuRetrato().slice(0, 15), m.meuRetrato(true).slice(0, 15)]; }"""); ok(r[0] == 'data:image/png;' and r[1].startswith('data:image/jpeg'[:15]), f'{i}: retrato próprio {r}')

def tudojunto(J):   # cada roupa, ferida, carga e gesto com cada corpo
    J.e(BASE); e = J.e
    for i, n in ((0, 'homem'), (1, 'mulher'), (4, 'lagarto'), (5, 'lagarta'), (8, 'cascoa'), (9, 'cascob')):
        r = e("""async ([i, n]) => { novaCom(PR(i)); if (m.corpoEu() !== n) novaCom({ ...PR(i), corpo: 1 - PR(i).corpo }); const nome = m.corpoEu(), ruim = [], H = m.HEROI; pasta(21500, 17500); hora(12); const dorme = s => new Promise(r => setTimeout(r, s));
          for (const q of ['parado', 'passo3', 'corre4', 'golpe2', 'bloqueia', 'agacha', 'dano', 'caido', 'rola2', 'mancae', 'bracod', 'costela', 'tonto', 'carga2', 'cava2', 'pica2']) { let ok = false; for (let t = 0; t < 40 && !ok; t++) { const u = m.vesteEu(), A = u && H.quadro(u, q, 2, m.mapaDeCores); ok = !!A; if (!ok) { roda(.04); await dorme(60); } } if (!ok) ruim.push(q); } return [nome, ruim]; }""", [i, n]); ok(r[0] == n, f'{n}: gestos {r[1]}')

def peso(J):
    J.e(BASE); e = J.e; e('cria()'); espera(J, 1500); t = []
    for i in range(10): t0 = time.time(); tecla(J, 'KeyR'); pronto(J); t.append(round(time.time() - t0, 2))
    ok(max(t) < 4, f'sortear mostra a pessoa nova em {t} s'); r = e("() => { const t = performance.now(); for (let i = 0; i < 60; i++) { m.passo(1 / 60); } return (performance.now() - t) / 60; }"); ok(r < 8, f'a tela gasta {r:.1f} ms por quadro')
    e("m.CRI.fecha()"); ok(e("m.HEROI.estado ? !JSON.stringify(m.HEROI.estado()).includes('prova') : true"), 'fechou, a memória volta')

roda({'tela': tela, 'mouse': mouse, 'controle': controle, 'guarda': guarda, 'comeca': comeca, 'mundo': mundo, 'barbeiro': barbeiro, 'save': save, 'antigo': antigo, 'desenho': desenho, 'tudojunto': tudojunto, 'peso': peso}, 'cara')
