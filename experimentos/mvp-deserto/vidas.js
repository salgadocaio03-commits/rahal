// Rahal, mini jogo: as cinco regiões vivas num lugar só (26/12/2026). O jogo fala com este arquivo, e ele fala com cada região
// (beirafunda.js, vilaqueimada.js, portoseco.js, feira.js, vigilia.js). Aqui mora também o que é de todas: o save, os preparos novos,
// as armas dos procurados, a luz dos lugares grandes e os bichos de carga delas. Estado que o save guarda: G.reg.
import * as Verde from './beirafunda.js?v=88';
import * as Cinzas from './vilaqueimada.js?v=88';
import * as Baia from './portoseco.js?v=88';
import * as Dunas from './feira.js?v=88';
import * as Tempestade from './vigilia.js?v=88';
import { viva } from './salas.js?v=88';
import { LAG, QUEI, PORTO, MOST, FEIRA, doLago } from './fora.js?v=88';
const T = [Verde, Cinzas, Baia, Dunas, Tempestade], junta = k => Object.assign({}, ...T.map(m => m[k] || {}));
export const LUTA_VIDAS = T.flatMap(m => m.LUTA), MERCS_VIDAS = T.map(m => m.MERC), QUADRO_VIDAS = T.flatMap(m => m.QUADRO), PROSA_VIDAS = junta('PROSA'), DICA_VIDAS = junta('DICA');
// os cinco bichos de carga: o que cada um tem de só seu fica na regra (cargas em jogo.js, C.CARGA[tipo].oleo, agua, calma...)
export const CARGA_VIDAS = {
  capivarao: { preco: 430, gw: 9, gh: 8, kg: 85, fome: 0.8, sede: 0.6, raio: 40, ela: false, dono: 'do Zé do Barreiro', quem: 'o Zé do Barreiro, em Beira-Funda', calma: true, anda: true, desc: 'anda dentro da água como se fosse estrada, e perto dele bicho bravo perde a vontade' },
  mulaferro: { preco: 640, gw: 12, gh: 9, kg: 130, fome: 0, sede: 0, raio: 44, ela: true, dono: 'do Dalvo', quem: 'o Dalvo, na Vila Queimada', oleo: true, barulho: true, desc: 'bebe óleo e mais nada, leva muito e se ouve de longe' },
  cascolargo: { preco: 700, gw: 14, gh: 11, kg: 180, fome: 1, sede: 0.5, raio: 60, ela: false, dono: 'do Lastro', quem: 'o Lastro, no Porto seco', sombra: true, desc: 'o mais lento e o que mais leva; do lado dele há sombra' },
  pisaleve: { preco: 560, gw: 8, gh: 8, kg: 70, fome: 0.7, sede: 0.15, raio: 34, ela: true, dono: 'da Alvina', quem: 'a Alvina, nas noites de feira', leve: true, desc: 'pisa tão leve que a areia não conta para ninguém, e quase não bebe' },
  lanudo: { preco: 450, gw: 10, gh: 7, kg: 90, fome: 1, sede: 0.6, raio: 42, ela: false, dono: 'da Irmã Lã', quem: 'a Irmã Lã, no Mosteiro do Rádio', la: true, desc: 'lã de um palmo: não sente frio, e quem dorme encostado também não' },
};
const F = (nome, vida, eq, anda, corre) => ({ nome, vida, eq, anda, corre, vista: 0, vistaNoite: 0, territorio: 9e9, morde: { dano: 0.05, alc: 80, prep: 0.5, bote: 0.3, rec: 1, salto: 200, eq: 0.2, cd: [2, 3] } });
export const FERA_VIDAS = { capivarao: F('Capivarão', 2.2, 3, 50, 150), mulaferro: F('Mula-de-ferro', 2.8, 4, 56, 170), cascolargo: F('Casco-largo', 3.4, 5, 34, 88), pisaleve: F('Pisa-leve', 1.6, 1.8, 66, 215), lanudo: F('Lanudo', 2.3, 3, 48, 150) };
export const CURRAIS = { capivarao: [LAG.x - 590, LAG.y + 770], mulaferro: [QUEI.x + 1040, QUEI.y + 260], cascolargo: [PORTO.x + 880, PORTO.y + 320], pisaleve: [FEIRA.x - 560, FEIRA.y + 190], lanudo: [MOST.x - 930, MOST.y + 410] };
// a luz dos lugares grandes: [cor do ar, o quanto é escuro]
const LUZ = { hospitalV: [[150, 190, 186], 0.5], imaC: [[178, 150, 128], 0.62], almiranteB: [[170, 178, 188], 0.5], enterradaD: [[206, 170, 120], 0.55], maquinasT: [[130, 140, 170], 0.66], cofreCan: [[206, 170, 120], 0.6], cofreSal: [[190, 190, 200], 0.6], cofreCin: [[150, 120, 100], 0.86], cofreVer: [[130, 180, 180], 0.58] };
const MEUS = ['folheiros', 'patrulhaV', 'fiscais'];

export function criaVidas(C) {
  const { G, eu, dist, som, aviso, R } = C; G.reg = {};
  // liga e desliga uma peça do mapa, com o que ela barra
  C.liga = (c, on) => { if (c.raio0 === undefined) { c.raio0 = c.raio || 0; c.caixas0 = c.caixas || null; } if (c.oculto === !on) return; c.oculto = !on; c.raio = on ? c.raio0 : 0; c.caixas = on ? c.caixas0 : null; };
  const l = T.map(m => m.cria(C)), [VE, CI, BA, DU, TE] = l, por = Object.fromEntries(l.map(r => [r.id || r.D, r])), chama = (k, ...a) => { for (const r of l) if (r[k]) r[k](...a); };
  C.coisas = C.coisas.filter(c => c.rgi);   // daqui em diante só interessam estas (o mapa inteiro é comprido demais para olhar a cada quadro)
  const ID = ['verde', 'cinzas', 'baia', 'dunas', 'tempestade'], de = id => l[ID.indexOf(id)];
  const gente = l.flatMap(r => [...r.l, ...(r.visitas || []).flatMap(v => v.l), ...(r.extras || [])]);
  function comeca(d) { G.reg = {}; l.forEach((r, i) => r.comeca(d && d[ID[i]])); }
  const dados = () => JSON.parse(JSON.stringify(G.reg));
  const USA = Object.assign({}, ...l.map(r => r.USA));
  const rotulo = c => { for (const r of l) if (r.rotulo) { const t = r.rotulo(c); if (t) return t; } const u = USA[c.usa]; return !u ? null : typeof u[0] === 'function' ? u[0](c) : u[0]; };
  const usa = c => { for (const r of l) if (r.usa && r.usa(c)) return true; const u = USA[c.usa]; if (!u) return false; u[1](c); return true; };
  function fala(c) { const r = de(c.regiao); if (c.rgVisita) return r.visitas.find(v => v.l.includes(c)).fala(c); r.fala(c); }
  const grande = () => { const q = eu.sub && C.casaEm(eu.x, eu.y); return q && LUZ[q.id] ? q.id : null; };
  const coruja = () => C.BIO.tem('olhoCoruja');
  function escuro() { const id = grande(); if (!id) return null; let e = LUZ[id][1]; for (const r of l) if (r.clareia) e = r.clareia(id, e); return e; }
  // ---------- os preparos e as armas que têm regra ----------
  function passo(dt) {
    chama('passo', dt);
    if (C.BIO.tem('balsamo') && !eu.caido) { if (eu.vida < 1) eu.vida = Math.min(1, eu.vida + dt * 0.0045); eu.sangra = Math.max(0, (eu.sangra || 0) - dt * 0.02); for (const k in eu.ferida) if (typeof eu.ferida[k] === 'number' && eu.ferida[k] > 0) eu.ferida[k] = Math.max(0, eu.ferida[k] - dt * 0.0012); }
  }
  let saltando = false;
  function acertou(o, at, dano, ar, forte) {   // o golpe entrou: o que a peça de um procurado faz além do corte
    if (at === eu && ar.suga && !C.maquina()) eu.vida = Math.min(1, eu.vida + dano * ar.suga);
    if (ar.puxa && !o.chefe && !(o.fera && C.FERA[o.fera] && C.FERA[o.fera].grande)) { const dx = at.x - o.x, dy = at.y - o.y, d = Math.hypot(dx, dy) || 1; if (d > 70) { o.vx = dx / d * ar.puxa * 2.6; o.vy = dy / d * ar.puxa * 1.7; } }
    if (ar.salta && !saltando) { saltando = true; let n = 0; for (const x of C.inimigos()) if (x !== o && !x.caido && !x.oculto && x.inimigo && !!x.sub === !!o.sub && n < 2 && dist(x, o) < ar.salta && (x.ia === 'luta' || x.fera)) { n++; C.faisca(x.x, x.y - 90, '#fff6a0', 12); x.vida -= dano * 0.4 / (x.vidaMax || 1); x.equil = (x.equil || 0) - 0.3; if (x.vida <= 0) C.derruba(x, at); } if (n) som.em(o.x).chia(); saltando = false; }
  }
  const TIRA = b => MEUS.includes(b.grupo), deles = b => !b.irritado;
  const cuida = (b, dt) => { for (const r of l) if (r.cuida && r.cuida(b, dt)) return true; return false; };
  // o que se conta destes lugares longe deles: sem risco no mapa, sem endereço, só a conversa
  const LONGE = [['No Verde tem gente que mora em cima de um lago. A casa balança e ninguém repara.'], ['Um mestre de remédio, lá no Verde, mistura flor que só abre de noite. Quem foi, voltou enxergando no escuro. Quase todos.'],
    ['Queimaram uma vila nas Cinzas. Estão levantando de novo, uma casa por vez. O Forte conta as cabeças.'], ['Tem um ímã debaixo de um ferro-velho, nas Cinzas. Um conhecido desceu de armadura. A armadura ficou.'],
    ['Na Baía Seca desmancham navio a martelo. Pagam pela chapa. O navio não gosta.'], ['Meia-noite, no muro da Arca, desce um balde. Eu não disse nada.'],
    ['Quando as duas luas enchem juntas, o povo do pano azul faz feira na areia. De manhã não tem nem pegada.'], ['Tem um guia nas dunas que muda as estacas de lugar. Ninguém achou o corpo de quem foi atrás.'],
    ['Os monges da Tempestade ficam acordados à meia-noite, sentados em volta de um rádio. Esperando o quê, eles não dizem.'], ['Raio que cai na areia vira vidro. Tem quem finque ferro no chão e espere. Tem quem não volte.']];
  const boato = () => LONGE[R() * LONGE.length | 0];
  const interativos = () => l.flatMap(r => (r.interativos ? r.interativos() : []));
  const luzes = q => { const t = []; for (const r of l) if (r.luzes) r.luzes(t); for (const [x, y, r, cor, k = 1] of t) if (k > 0) q.push({ x, y, r, cor: cor.split(',').map(v => v * Math.min(1, k)) }); }, desenha = g => chama('desenha', g), ceu = (...a) => chama('ceu', ...a);
  // o bicho de carga da região: o que só ele faz
  const cargaPerto = (k, r = 700) => C.CARGAS.some(f => f.dono && !f.caido && C.CARGA[f.carga][k] && dist(f, eu) < r && !!f.sub === !!eu.sub);
  return { l, VE, CI, BA, DU, TE, de, gente, comeca, dados, passo, dia: () => chama('dia'), rotulo, usa, fala, tira: TIRA, deles, cuida, acertou, boato, interativos, luzes, desenha, ceu, grande, cor: () => LUZ[grande()][0], escuro, coruja, cargaPerto, chegou: (...a) => chama('chegou', ...a), caiu: (...a) => chama('caiu', ...a), doLago,
    calmo: () => C.BIO.tem('cheiroMato') || cargaPerto('calma', 500), jurema: () => VE.guia(), viva };
}
