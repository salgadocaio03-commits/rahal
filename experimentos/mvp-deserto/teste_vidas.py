"""As cinco regiões vivas (26/12/2026), o que é de todas: as casas, o caminho por dentro, a rotina, as conversas, os serviços, as lojas,
os procurados, os bichos de carga, os preparos, o save e as fotos.
Uso: python3 teste_vidas.py [porta] [casas caminho rotina conversas pontos lojas procurados carga preparos save quadro]"""
from regioes_teste import ok, roda
import sys
REG = ['verde', 'cinzas', 'baia', 'dunas', 'tempestade']
if len(sys.argv) > 3 and sys.argv[-1] in REG: REG = [sys.argv.pop()]   # só uma região
def casas(J):
    for q in J.e("SL.CASAS_VIVAS.map(c => c.id)"):
        r = J.e("""id => { if (id === 'enterradaD') { G.reg.dunas.grande = 1; DU.poeGrande(true); } if (id === 'imaC') G.reg.cinzas.chave = 1; const P = pontos('entrar').find(c => c.casa === id) || m.CASAS.find(c => c.id === id).porta; pasta(P.x, P.y + 34); const a = eu.x, b = eu.y; m.empurra(eu); const des = Math.hypot(eu.x - a, eu.y - b); roda(.4);
          const l = m.interativos().filter(c => Math.hypot(c.x - eu.x, c.y - eu.y) < (c.alcance || 100)).map(c => c.usa || c.id); hora(12); m.entraCasa(id); roda(.5); const d = m.casaEm(eu.x, eu.y); const dentro = eu.sub && d && d.id; const s = m.interativos().find(c => c.usa === 'sair' && Math.hypot(c.x - eu.x, c.y - eu.y) < 160) || m.interativos().find(c => c.usa === 'sair' || c.usa === 'sobeC'); if (!s) return [des, l, dentro, 'sem saída']; if (Math.hypot(s.x - eu.x, s.y - eu.y) > 200) return [des, l, dentro, 'saída longe']; m.usa(s); roda(.3); limpa(); return [des, l, dentro, !eu.sub && Math.hypot(eu.x - P.x, eu.y - P.y) < 160]; }""", q)
        ok(r[0] < 26 and r[2] == q and r[3] is True and len(r[1]) >= 1, f'{q}: porta livre, entra e sai {r}')
def caminho(J):   # dá para ir da entrada até tudo o que se usa lá dentro?
    J.e("""() => { window.alcanca = (id) => { const C = m.CASAS.find(c => c.id === id), S = C.salas || [C.sala], e = C.entra || [C.sala[0] + C.sala[2] / 2, C.sala[1] + C.sala[3] - 30], P = 24, K = (x, y) => x + ',' + y, ja = new Set(), fila = [[Math.round(e[0] / P), Math.round(e[1] / P)]]; ja.add(K(...fila[0]));
        const da = (x, y) => S.some(([a, b, w, h]) => x >= a && x <= a + w && y >= b && y <= b + h), livre = (x, y) => { if (!da(x, y)) return false; const p = { x, y, sub: true, raio: 14, vx: 0, vy: 0 }; m.empurra(p); return Math.hypot(p.x - x, p.y - y) < 13; };
        for (let k = 0; k < fila.length && k < 60000; k++) { const [i, j] = fila[k]; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const q = [i + a, j + b], n = K(...q); if (ja.has(n)) continue; ja.add(n); if (livre(q[0] * P, q[1] * P)) fila.push(q); } }
        const alvos = m.M.coisas.filter(c => c.usa && !c.oculto && c.usa !== 'sair' && da(c.x, Math.max(c.y, S.find(s => c.x >= s[0] - 60 && c.x <= s[0] + s[2] + 60 && c.y > s[1] - 130 && c.y < s[1] + s[3] + 60)?.[1] ?? c.y))); return [fila.length, alvos.length, alvos.filter(c => !fila.some(([i, j]) => Math.hypot(i * P - c.x, j * P - c.y) < (c.alcance || 100) - 6)).map(c => c.usa + (c.i ?? '') + '@' + Math.round(c.x - C.sala[0]) + ',' + Math.round(c.y - C.sala[1]))]; }; }""")
    for q in J.e("SL.CASAS_VIVAS.map(c => c.id)"):
        J.e("""id => { for (const c of m.M.coisas) if (['tempporta', 'verdefundo'].includes(c.rgi)) VI.viva && (c.oculto = true, c.raio = 0, c.caixas = null); }""", q)
        r = J.e("id => alcanca(id)", q)
        if q == 'almiranteB': a = J.e("() => { BA.deita(); roda(2.5); const a = alcanca('almiranteB'); BA.deita(); roda(2.5); return a; }"); r = [r[0], r[1], [x for x in r[2] if x in a[2]]]
        ok(r[0] > 60 and not r[2], f'{q}: {r[0]} passos livres, {r[1]} coisas, presas: {r[2]}')
def rotina(J):
    for R in REG:
        d = 7 if R == 'dunas' else 3
        r = J.e("""([R, d]) => { G.dia = d; const q = VI.de(R), out = []; for (const h of [1, 4, 7.5, 10, 12.5, 15, 18, 20.5, 23.6]) { hora(h); pasta(q.l[0].x + 9000, 60000); roda(.1); for (const c of q.l) { if (c.oculto) continue; const p = { x: c.x, y: c.y, raio: 14, vx: 0, vy: 0, sub: !!c.sub }; m.empurra(p); const dd = Math.hypot(p.x - c.x, p.y - c.y); if (dd > 30) out.push([c.id, h, Math.round(dd)]); } } return out; }""", [R, d]); ok(not r, f'{R}: ninguém em cima de peça {r}')
        r = J.e("""([R, d]) => { G.dia = d; const q = VI.de(R), L = FO[{ verde: 'LAG', cinzas: 'QUEI', baia: 'PORTO', dunas: 'FEIRA', tempestade: 'MOST' }[R]], tarde = [], pulo = [], horas = [...new Set(q.l.flatMap(c => c.ag.map(a => a[0])))].filter(h => h > 0); let n = 0;
          for (const h of horas) { G.dia = d; G.min = h * 60 - 6; pasta(L.x + 60, L.y + 260); roda(.4); if (G.min < h * 60 - 7) continue; G.min = h * 60 + 1; const ant = {}; for (let i = 0; i < 30 * 85; i++) { m.passo(1 / 30); if (G.fala) m.fechaFala(); eu.vida = 1; let falta = 0; for (const c of q.l) { const a = ant[c.id]; if (a && !c.oculto && !a.o && c.sub === a.s && !c.sub && m.naTela(c) && m.naTela(a) && Math.hypot(c.x - a.x, c.y - a.y) > 40) pulo.push([c.id, h, Math.round(Math.hypot(c.x - a.x, c.y - a.y))]); ant[c.id] = { x: c.x, y: c.y, o: c.oculto, s: c.sub }; if (!c.chegou && !c.contratado) falta++; } if (!falta && i > 40) break; if (i === 30 * 85 - 1) for (const c of q.l) if (!c.chegou && c.demora > 60) tarde.push([c.id, h, Math.round(c.x - L.x), Math.round(c.y - L.y)]); } n++; } return [n, tarde, pulo]; }""", [R, d]); ok(not r[1] and not r[2], f'{R}: {r[0]} trocas de lugar à vista; não chegaram {r[1]}; pularam {r[2][:4]}')
def conversas(J):
    for R in REG:
        ids = J.e("R => VI.de(R).l.map(c => c.id)", R); mudos = []; travou = []; n = 0; menus = {}
        for id in ids:
            J.e("([R, id]) => { G.dia = R === 'dunas' ? 7 : 4; VI.comeca(null); eu.corpo.cunhas = 3000; eu.ferida = { cabeca: 0, tronco: .3, braco: .3, pernas: .2 }; eu.need = { fome: .6, sede: .6, sono: .6 }; const c = gd(id); for (const h of [10, 8, 13, 16, 19.5, 21, 23.5, 1]) { hora(h); if (R === 'dunas' && h < 5) G.dia = 8; pasta(c.casa.x + 9000, 60000); roda(.1); if (!c.oculto) break; } }", [R, id])
            l1 = J.fala(id); J.e('limpa()'); l2 = J.fala(id); ops = J.op(); menus[id] = len(ops)
            if isinstance(l1, str) or not l1 or len(ops) < 2: mudos.append([id, l1, ops]); continue
            for t in ops:
                if t.endswith('[não]') or t.startswith('Até mais'): continue
                J.e("() => { limpa(); eu.corpo.cunhas = 3000; eu.need = { fome: .6, sede: .6, sono: .6 }; }"); J.fala(id)
                if not J.escolhe(t): continue
                n += 1; J.passa()
                for t2 in J.op()[:6]:
                    if t2.endswith('[não]'): continue
                    if J.escolhe(t2): J.passa(); n += 1; break
                J.e("() => { limpa(); roda(.3); if (G.evento) { G.evento = null; } eu.caido = false; const c = VI.gente.find(c => c.contratado); if (c) m.dispensa(c, true); for (const v of VI.l.flatMap(r => r.visitas || [])) v.zera(); }")
            if J.erros: travou.append([id, J.erros[-1]]); J.erros.clear()
        ok(not mudos and not travou, f'{R}: {len(ids)} pessoas, {n} respostas; mudos {mudos}; erros {travou}')
def pontos(J):
    us = J.e("Object.keys(VI.l.reduce((a, r) => Object.assign(a, r.USA), {}))"); ruins = []
    for u in us:
        n0 = len(J.erros); r = J.e("""u => { VI.comeca(null); hora(12); G.reg.cinzas.chave = 1; G.reg.dunas.grande = 1; DU.poeGrande(true); eu.corpo.cunhas = 500; zera(); da('ferro', 3); const l = pontos(u); if (!l.length) return ['sem ponto', null]; const c = l.find(c => !c.oculto) || l[0]; vaiA(c); const t = VI.rotulo(c); m.usa(c); roda(5); if (G.fala) { const f = G.fala; m.fechaFala(); if (f.depois) f.depois(); } limpa(); return [t, l.length]; }""", u)
        if len(J.erros) > n0 or (not r[0] and u not in ('foleC',)) or r[1] is None and u != 'varaT': ruins.append([u, r, J.erros[n0:n0 + 1]])
    ok(not ruins, f'{len(us)} coisas para usar; problemas: {ruins}')
def lojas(J):
    for k in ('cumbuca', 'olinda', 'maresia', 'vidro', 'feira'):
        r = J.e("k => { m.abasteceLojas(true); limpa(); m.abreLoja ? m.abreLoja(k) : gd('piaba') && (m.usa(gd(k))); const l = G.lojas[k]; const o = l.grade.l.map(q => q.it.id); m.desenha(); const ab = m.PN.aberto; limpa(); return [ab, o.length, l.cunhas, o.filter(i => !m.ITENS[i])]; }", k); ok(r[0] and r[1] >= 5 and r[2] > 0 and not r[3], f'{k}: abre com {r}')
    r = J.e("['florNoite','raizFunda','lodoAzul','balsamo','olhoCoruja','cheiroMato','caldoRuim','acoAzul','acoFrio','fioAzul','chapaNavio','embrulho','rojao','areiaCanta','mascaraLua','lenteRaio','frascoRaio'].filter(i => !m.ITENS[i] || !I.ICONE[i])"); ok(not r, f'todo item novo tem ficha e ícone {r}')
def procurados(J):
    for q, lend in (('sangrador', 'bisturi'), ('rebite', 'punho'), ('craca', 'unha'), ('falso', 'calada'), ('corisca', 'trovao')):
        r = J.e("""([q, lend]) => { G.lendas[lend] = 0; if (G.q.quadro) G.q.quadro[q] = 0; const b = m.bandidos.find(b => b.cacado === q); if (!b) return 'sem'; const arte = b.arte, sub = b.sub; Object.assign(b, { caido: false, oculto: false, vida: 1 }); hora(23); pasta(b.x + 90, b.y + 40, !!b.sub); zera(); m.derruba(b, eu); roda(1); eu.x = b.x + 30; eu.y = b.y + 20; eu.vida = 1; const rv = m.interativos().find(c => c.usa === 'revistar' && c.ref === b); if (!rv) return [arte, sub, 0, 'nada para revistar']; m.usa(rv); roda(3); const tem = [...eu.corpo.grade.l.map(e => e.it), ...G.noChao.filter(c => c.it).map(c => c.it)].map(i => i.lend || i.id); const it = eu.corpo.grade.l.find(e => e.it.lend === lend); m.abreFala('x', ['y']); limpa(); return [arte, sub, G.lendas[lend], tem.join(' '), it && I.nomeIt(it.it)]; }""", [q, lend]); ok(isinstance(r, list) and r[2] == 1 and lend in r[3], f'{q}: cai e deixa a peça {r}')
    r = J.e("""() => { const o = {}; for (const k of ['bisturi', 'punho', 'unha', 'calada', 'trovao']) { const b = m.bandidos.find(b => !b.chefe && !b.grupo); Object.assign(b, { caido: false, oculto: false, vida: 1, vidaMax: 3, ia: 'luta', bloqueando: false, x: 20000, y: 60000, sub: false, estado: 'livre', aberto: 0, ifr: 0 }); const c = m.bandidos.find(x => x !== b && !x.chefe && !x.grupo); Object.assign(c, { caido: false, oculto: false, vida: 1, ia: 'luta', x: 20120, y: 60010, sub: false }); pasta(19900, 60000); eu.vida = .5; const ar = I.armaDe(I.novaLendaria(k)); m.recebe ? m.recebe(b, eu, .3, false, ar, 1, 0) : 0; o[k] = [eu.vida > .5, Math.round(b.vx), c.vida < 1]; } return o; }"""); ok(r['bisturi'][0] and r['unha'][1] < -50 and r['trovao'][2], f'o que cada peça faz {r}')
def carga(J):
    for t, venda in (('capivarao', 'Barreiro'), ('mulaferro', 'Dalvo'), ('cascolargo', 'Lastro'), ('pisaleve', 'Alvina'), ('lanudo', 'Lã')):
        r = J.e("""t => { G.dia = 7; hora(20); const f = m.cargaDe(t); f.dono = false; pasta(f.x + 60, f.y + 60); roda(1); const a = f.oculto, arte = m.TELA && 1; f.dono = true; f.modo = 'segue'; f.oculto = false; const p = eu.x; for (let i = 0; i < 90; i++) { eu.vx = 120; eu.x += 4; m.passo(1 / 30); } const d = Math.hypot(f.x - eu.x, f.y - eu.y); const s = JSON.parse(JSON.stringify(m.dadosSave())).cargas.filter(c => c.dono).length; f.dono = false; f.x = f.casa.x; f.y = f.casa.y; return [a, Math.round(d), f.grade.gw * f.grade.gh, s]; }""", t); ok(r[0] is False and r[1] < 700 and r[2] >= 60 and r[3], f'{t}: à venda, anda junto e fica no save {r}')
def preparos(J):
    r = J.e("""() => { const o = {}; pasta(20000, 60000); hora(23); const e0 = m.escuridao(); da('olhoCoruja'); toma('olhoCoruja'); o.coruja = [e0, m.escuridao()]; da('balsamo'); eu.vida = .5; toma('balsamo'); eu.vida = .5; roda(20); o.balsamo = eu.vida; da('cheiroMato'); toma('cheiroMato'); o.calmo = VI.calmo(); for (const k of ['fioAzul', 'frascoRaio']) { da(k); toma(k); o[k] = m.BIO.tem(k); } const f = m.FERAS.find(f => f.fera === 'hiena' && !f.caido); Object.assign(f, { x: eu.x + 200, y: eu.y, ia: 'luta', oculto: false }); da('rojao'); const it = eu.corpo.grade.l.find(q => q.it.id === 'rojao'); m.usaItem(it); roda(.2); o.rojao = [f.ia, eu.corpo.grade.l.some(q => q.it.id === 'rojao')]; return o; }""")
    ok(r['coruja'][1] < r['coruja'][0] * .6 and r['balsamo'] > .56 and r['calmo'] and r['fioAzul'] and r['frascoRaio'] and r['rojao'] == ['volta', False], f'{r}')
def save(J):
    r = J.e("""() => { VI.comeca(null); G.reg.verde.conf = .4; G.reg.cinzas.casas = 4; G.reg.baia.tomba = 1; G.reg.dunas.feiras = 2; G.reg.tempestade.ant = 1; const d = JSON.parse(JSON.stringify(m.dadosSave())); VI.comeca(null); const z = G.reg.verde.conf; VI.comeca(d.reg); return [z, G.reg.verde.conf, G.reg.cinzas.casas, G.reg.baia.tomba, G.reg.dunas.feiras, G.reg.tempestade.ant, JSON.stringify(d.reg).length]; }"""); ok(r[:6] == [0, .4, 4, 1, 2, 1], f'o save guarda as cinco {r}')
    r = J.e("""() => { const d = S.MIGRA[31]({ v: 31 }); VI.comeca(d.reg); const a = [d.v, G.reg.cinzas.casas]; VI.comeca({ verde: { conf: 'x', plantas: 3 }, cinzas: null, baia: [], dunas: { achou: 'q' }, tempestade: { ant: null } }); roda(1); return [...a, G.reg.verde.conf, Array.isArray(G.reg.verde.plantas), Array.isArray(G.reg.dunas.achou), G.reg.tempestade.ant]; }"""); ok(r == [32, 2, 0, True, True, 0], f'save antigo e save estragado {r}')
def quadro(J):
    for n in ('LAG', 'QUEI', 'PORTO', 'FEIRA', 'MOST'):
        r = J.e("n => { G.dia = 7; hora(20); pasta(FO[n].x, FO[n].y + 260); roda(2); const t = performance.now(); for (let i = 0; i < 120; i++) m.passo(1 / 60); return (performance.now() - t) / 120; }", n); ok(r < 4, f'{n}: a conta por quadro {r:.2f} ms')
if __name__ == "__main__": roda(dict(casas=casas, caminho=caminho, rotina=rotina, conversas=conversas, pontos=pontos, lojas=lojas, procurados=procurados, carga=carga, preparos=preparos, save=save, quadro=quadro), 'vidas')
