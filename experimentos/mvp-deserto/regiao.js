// Rahal, mini jogo: o que toda região viva tem em comum (26/12/2026): a gente com hora para tudo (povoado.js), a confiança escondida, as
// novidades que cada um comenta uma vez, os serviços de sempre (cama, prato, curativo, loja, boato, bicho de carga), quem anda com você,
// o procurado que mora no fundo e a visita que chega pela estrada. Cada região só diz o que tem de seu.
import { ITENS } from './itens.js?v=91';
import { criaPovoado } from './povoado.js?v=91';

// carrega um pedaço do save por cima do novo, sem deixar entrar coisa de outro tipo
export function enche(novo, d) {
  const z = { ...novo, ...(d ? JSON.parse(JSON.stringify(d)) : {}) };
  for (const [k, x] of Object.entries(novo)) if (typeof z[k] !== typeof x || Array.isArray(x) && (!Array.isArray(z[k]) || z[k].length !== x.length) || typeof x === 'number' && !Number.isFinite(z[k])) z[k] = x;
  return z;
}

export function criaRegiao(C, D) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao, aviso, naTela } = C, Z = () => G.reg[D.id], bolsa = () => eu.corpo.grade;
  const BASE = () => ({ conf: 0, nova: '', disse: {}, viu: {}, ...D.novo() });
  let calado = false;
  const P = criaPovoado(C, { L: D.L, marca: 'rg', gente: D.GENTE, contratado: D.merc, saida: D.saida, salas: D.SALAS.map(s => s.sala), foi: c => !!(D.foi && D.foi(c, Z())), fora: D.fora, FALA_RUA: D.FALA_RUA, PAPO: D.PAPO, calado: () => calado, troca: (c, q) => (D.troca ? D.troca(c, q, Z()) || q : q), raio: D.raio || 2600 });
  for (const c of P.l) c.regiao = D.id;
  const conf = v => { Z().conf = Math.max(-1, Math.min(1, Z().conf + v)); }, frio = () => Z().conf < -0.3;
  const nova = k => { Z().nova = k; Z().disse = {}; };
  const comigo = () => { const c = D.merc && C.cidadao(D.merc); return c && c.contratado && !c.caido && dist(c, eu) < 1000 ? c : null; };
  const paga = n => { eu.corpo.cunhas -= n; som.moeda(); }, falta = n => eu.corpo.cunhas < n;
  const da = (id, n = 1) => { const s = C.guarda(bolsa(), id, n); if (s) C.largaChao(id, s); }, tem = id => C.conta(bolsa(), id), tira = (id, n = 1) => C.tira(bolsa(), id, n);
  const tchau = { txt: 'Até mais', f: () => {} };

  function servicos(c, volta) {
    const S = (D.SERV || {})[c.id] || {}, corpo = eu.corpo, op = [], maq = C.maquina();
    if (S.loja) op.push({ txt: S.lojaTxt || 'Negociar', f: () => C.abreLoja(S.loja) }, ...(C.caravana ? C.caravana(S.loja, volta) : []));
    if (S.cama) op.push({ txt: S.camaTxt + ' (' + C.extenso(S.cama) + ' cunhas)', off: falta(S.cama) || frio(), porque: frio() ? 'Hoje não tem lugar para você.' : 'Faltam cunhas.', f: () => { if (eu.need.sono < 0.3) return aviso('Você não está com sono.', 2); paga(S.cama); C.dormir(true); } });
    if (S.prato) { const [p, fome, sede, txt, fala] = S.prato; op.push({ txt: txt + ' (' + C.extenso(p) + ' cunhas)', off: falta(p) || maq || eu.need.fome < 0.15, porque: maq ? 'Você não come.' : falta(p) ? 'Faltam cunhas.' : 'Você não está com fome.', f: () => { paga(p); som.come(); eu.need.fome = Math.max(0, eu.need.fome - fome); eu.need.sede = Math.max(0, Math.min(1, eu.need.sede + sede)); abreFala(c.nome, fala, volta); } }); }
    if (S.cura) { const mal = eu.sangra > 0.02 || eu.vida < 0.9 || Object.values(eu.ferida).some(v => v > 0.1), [p, quanto, fala] = S.cura; op.push({ txt: 'Pedir que cuide das feridas (' + C.extenso(p) + ' cunhas)', off: !mal || falta(p) || maq, porque: maq ? 'Chapa não se costura.' : !mal ? 'Você não está machucado.' : 'Faltam cunhas.', f: () => { paga(p); C.cura(quanto); som.enfaixa(); C.passaHoras(1); abreFala(c.nome, fala, volta); } }); }
    if (S.bicho) { const f = C.carga(S.bicho), K = C.CARGA[S.bicho]; if (f && !f.dono) op.push({ txt: S.bichoTxt + ' (' + C.extenso(K.preco) + ' cunhas)', off: falta(K.preco) || frio(), porque: frio() ? 'Não vende para você.' : 'Faltam cunhas.', info: K.desc, f: () => C.compraCarga(S.bicho) }); if (S.comida) op.push({ txt: S.comida[1] + ' (' + C.extenso(S.comida[2]) + ' cunhas)', off: falta(S.comida[2]), porque: 'Faltam cunhas.', f: () => { paga(S.comida[2]); da(S.comida[0]); } }); }
    if (S.boatos) op.push({ txt: 'Ouvir os boatos', f: () => { const l = D.boatos(Z()); abreFala(c.nome, R() < 0.3 ? C.boato() : l[R() * l.length | 0], volta); } });
    return op;
  }
  function fala(c) {
    const z = Z(), id = c.id, volta = () => fala(c);
    if (D.antes && D.antes(c, z, volta)) return;
    if (id === D.merc) {
      if (c.contratado) return C.falaMerc(c);
      const nv = z.nova && (D.NOVAS[z.nova] || {})[id]; if (nv && !z.disse[id]) { z.disse[id] = 1; return abreFala(c.nome, nv, () => C.falaMerc(c)); }
      if (!z.viu[id]) { z.viu[id] = 1; return abreFala(c.nome, D.OI[id][0], () => C.falaMerc(c)); }
      const op = (D.ops ? D.ops(c, z, volta) : []).filter(Boolean); if (op.length) return escolhas(c.nome, [...op, { txt: 'Falar de contrato', f: () => C.falaMerc(c) }, tchau]);
      return C.falaMerc(c);
    }
    const nv = z.nova && (D.NOVAS[z.nova] || {})[id], op = () => escolhas(c.nome, [...servicos(c, volta), ...(D.ops ? D.ops(c, z, volta) : []).filter(Boolean), { txt: 'Conversar', f: () => C.prosa(id, c.nome, volta) }, tchau]);
    if (nv && !z.disse[id]) { z.disse[id] = 1; return abreFala(c.nome, nv, op); }
    const oi = D.OI[id]; if (!z.viu[id]) { z.viu[id] = 1; return abreFala(c.nome, oi[0], op); }
    if (frio() && D.FRIO) return abreFala(c.nome, [D.FRIO[id.length % D.FRIO.length]], op);
    abreFala(c.nome, oi[1 + G.dia % (oi.length - 1)] || oi[0], op);
  }

  // ---------- quem chega pela estrada (a patrulha, o fiscal): anda até alguém, fala, espera, vai embora, ou vira briga ----------
  // V: { grupo, quem: [[nome, folha, arte], ...], de: {x, y}, ate: () => ({x, y}), olha: (o que se vê longe), chega, conversa(c, fim), sozinho() }
  function visita(V) {
    const bando = C.bandidos.filter(b => b.grupo === V.grupo), l = V.quem.map(([nome, folha, arte], i) => Object.assign(C.cid(V.grupo + i, nome, folha, V.de.x, V.de.y, { oculto: true, alcance: 130, rgVisita: true, regiao: D.id }), { arte }));
    let c = null;
    const some = () => { for (const q of l) q.oculto = true; c = null; calado = false; };
    const vaiEmbora = () => { if (c) { c.f = 'sai'; c.t = 0; } };
    function comeca() { c = { f: 'chega', t: 0 }; calado = true; l.forEach((q, i) => Object.assign(q, { x: V.de.x - i * 62, y: V.de.y + (i % 2 ? 44 : -18), sub: false, oculto: false, caido: false, rota: null })); V.olha && V.olha(); }
    function briga(diz, n = l.length) { if (!c) return; c.f = 'briga'; c.t = 0; bando.forEach((b, i) => { if (i >= n) return; const q = l[i] || { x: l[0].x - 90 * i, y: l[0].y + 40 }; C.ergue(b, q.x, q.y, 'luta'); if (l[i]) b.arte = l[i].arte; b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), 1); b.irritado = true; b.dorme = false; }); for (const q of l) q.oculto = true; som.alerta(); if (diz && bando[0]) balao(bando[0], diz, 2.6, 0); }
    function passo(dt) {
      if (!c) return; c.t += dt;
      if (c.f === 'briga') { const v = bando.filter(b => !b.caido && !b.oculto); if (!v.length) { some(); V.venceu(); } else if (eu.caido || dist(eu, V.de) > 6500) { for (const b of bando) C.guardaB(b); some(); V.perdeu(); } return; }
      if (!(V.perto || P.perto)(3000) && !eu.sub) { some(); return V.sozinho(); }
      const a = l[0], p = V.ate();
      if (c.f === 'chega') { l.slice(1).forEach((q, i) => P.vai(q, a.x - 66 - i * 30, a.y + (i % 2 ? -46 : 40), 86, dt, 26)); if (P.vai(a, p.x, p.y, 86, dt, 24) || c.t > 70) { c.f = 'fala'; c.t = 0; V.chega(a); } }
      else if (c.f === 'fala') { for (const q of l) C.anda(q, 0, 0, dt); if (l.some(q => G.falando(q)) || G.menu) return; if (c.t > (V.espera || 24)) { V.sozinho(a); vaiEmbora(); } }
      else { l.forEach((q, i) => P.vai(q, V.de.x - 260, V.de.y + i * 30, 86, dt, 30)); if (c.t > 6 && l.every(q => !naTela(q)) || dist(a, V.de) < 300) some(); }
    }
    return { l, bando, passo, comeca, briga, some, vaiEmbora, cena: () => c, zera: () => { some(); for (const b of bando) C.guardaB(b); }, fala: q => (c && c.f !== 'briga' ? V.conversa(l[0], q) : balao(q, '...', 1.5, 0)) };
  }

  // procura num móvel uma vez (o que acha, e o que lê). z[campo] guarda o que já foi
  const revira = (c, campo, ACHA, dur = 1.4) => C.quebra(c, dur, () => { const [id, n, txt] = ACHA[c.i]; Z()[campo][c.i] = G.dia; c.usa = null; som.achou(); if (id === 'cunha') { eu.corpo.cunhas += n; som.moeda(); } else if (id) da(id, n); aviso(txt, 3.4); });
  const pega = (campo, usa) => { for (const c of C.coisas) if (c.rgi === D.id + campo) c.usa = Z()[campo][c.i] ? null : usa; };
  function comeca(d) { G.reg[D.id] = enche(BASE(), d); for (const k of ['disse', 'viu']) if (!Z()[k] || Array.isArray(Z()[k])) Z()[k] = {}; calado = false; P.zera(); }
  return { ...P, Z, conf, frio, nova, comigo, paga, falta, da, tem, tira, tchau, servicos, fala, visita, revira, pega, comeca, bolsa, ITENS };
}
