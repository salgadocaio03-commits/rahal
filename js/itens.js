// Rahal: itens, mochila em grade com peso, equipamento, lojas e as necessidades do corpo (fome, sede, sono).
// Só dados e contas, sem DOM. A tela da mochila e da loja fica em mochila.js.
// Moeda: sucata. Preços só aparecem nos menus.
import { clamp } from './core.js?v=0.4.0';

// tipo: arma | comida | agua | cura | roupa | mochila | coisa
// w x h: tamanho na grade; kg: peso; val: quanto vale (a loja vende por isso e compra pela metade)
// slot: onde se veste (cabeca, tronco, pernas, pes); arm: quanto segura do golpe naquela parte (0 a 1)
// max: quantos cabem empilhados num espaço; venda: false = ninguém compra
export const ITEMS = {
  porrete: { name: 'Porrete cravejado', art: 'o', tipo: 'arma', w: 1, h: 3, kg: 2.5, val: 40, desc: 'Pesado, com pregos na ponta.' },
  picareta: { name: 'Picareta', art: 'a', tipo: 'arma', w: 1, h: 3, kg: 3.5, val: 30, desc: 'Lenta, mas a ponta de ferro machuca.' },
  faca: { name: 'Faca', art: 'a', tipo: 'arma', w: 1, h: 2, kg: .4, val: 45, desc: 'Leve e rápida. Abre cortes que sangram.' },
  cantil: { name: 'Cantil', art: 'o', tipo: 'agua', w: 1, h: 2, kg: .4, val: 25, goles: 4, desc: 'Leva água para a travessia.' },
  pao: { name: 'Pão de sal', art: 'o', tipo: 'comida', w: 1, h: 1, kg: .3, val: 6, nutre: .35, desc: 'Duro e salgado. Enche a barriga.' },
  carne: { name: 'Carne seca', art: 'a', tipo: 'comida', w: 1, h: 1, kg: .2, val: 10, nutre: .45, sede: .06, desc: 'Dá sede, mas sustenta.' },
  tamaras: { name: 'Tâmaras', art: 'as', tipo: 'comida', w: 1, h: 1, kg: .2, val: 8, nutre: .25, mata: .06, desc: 'Doces. Matam um pouco da sede.' },
  trapos: { name: 'Trapos', art: 'os', tipo: 'cura', w: 1, h: 1, kg: .05, val: 2, max: 6, desc: 'Dá para enfaixar uma ferida.' },
  bandagem: { name: 'Bandagem', art: 'a', tipo: 'cura', w: 1, h: 1, kg: .05, val: 8, max: 5, desc: 'Pano limpo. Estanca e cura melhor que trapo.' },
  tala: { name: 'Tala', art: 'a', tipo: 'cura', w: 1, h: 2, kg: .4, val: 20, desc: 'Segura um osso quebrado. A perna volta a firmar.' },
  radio: { name: 'Rádio velho', art: 'o', tipo: 'coisa', w: 1, h: 1, kg: .5, val: 0, venda: false, desc: 'Chia. Às vezes, uma voz.' },
  lenco: { name: 'Lenço de cabeça', art: 'o', tipo: 'roupa', slot: 'cabeca', w: 1, h: 1, kg: .1, val: 12, arm: .08, sol: .9, desc: 'Protege do sol. Quase nada da pancada.' },
  chapeu: { name: 'Chapéu de couro', art: 'o', tipo: 'roupa', slot: 'cabeca', w: 2, h: 1, kg: .3, val: 35, arm: .18, sol: .8, desc: 'Sombra para o rosto e couro grosso.' },
  colete: { name: 'Colete de couro', art: 'o', tipo: 'roupa', slot: 'tronco', w: 2, h: 2, kg: 2.5, val: 90, arm: .25, desc: 'Segura parte do golpe no peito.' },
  calca: { name: 'Calça de lona', art: 'a', tipo: 'roupa', slot: 'pernas', w: 2, h: 2, kg: 1, val: 40, arm: .12, desc: 'Lona grossa nas pernas.' },
  botas: { name: 'Botas', art: 'as', tipo: 'roupa', slot: 'pes', w: 2, h: 1, kg: 1.2, val: 45, arm: .06, desc: 'Andar no sal quente dói menos.' },
  lona: { name: 'Mochila de lona', art: 'a', tipo: 'mochila', w: 2, h: 2, kg: .8, val: 60, gw: 7, gh: 4, desc: 'Cabe bem mais que os bolsos.' },
  couro: { name: 'Mochila de couro', art: 'a', tipo: 'mochila', w: 2, h: 3, kg: 1.5, val: 150, gw: 8, gh: 6, desc: 'Com armação. Cabe quase uma casa.' },
  cobre: { name: 'Fio de cobre', art: 'o', tipo: 'coisa', w: 1, h: 1, kg: .3, val: 10, desc: 'Sucata boa. Vende bem.' },
  chapa: { name: 'Chapa de metal', art: 'a', tipo: 'coisa', w: 2, h: 1, kg: 1.5, val: 16, desc: 'Pesada. Alguém compra.' },
  engrenagem: { name: 'Engrenagem', art: 'a', tipo: 'coisa', w: 1, h: 1, kg: .6, val: 14, desc: 'Ainda gira.' },
};
export const SLOTS = ['mao', 'cabeca', 'tronco', 'pernas', 'pes', 'mochila'];
export const SLOT_NAME = { mao: 'Mão', cabeca: 'Cabeça', tronco: 'Tronco', pernas: 'Pernas', pes: 'Pés', mochila: 'Mochila' };
// sem mochila: bolsos e um saco de pano
export const BOLSOS = { gw: 5, gh: 3 };
// o que está no corpo, com a arma da mão junto (P.wpn = 'punho' quando a mão está vazia)
export const eqAll = P => Object.assign({ mao: P.wpn && P.wpn !== 'punho' ? P.wpn : null }, P.eq);

// ---------- itens soltos ----------
export function mkItem(id, q = 1) {
  const d = ITEMS[id]; const it = { id, x: 0, y: 0, q: d.max ? q : 1 };
  if (d.goles) it.agua = 0;
  return it;
}
export const itemKg = it => { const d = ITEMS[it.id]; return d.kg * (d.max ? it.q : 1) + (it.agua || 0) * .25; };
export const nomeDe = it => { const d = ITEMS[it.id]; return d.name + (d.max && it.q > 1 ? ' (' + it.q + ')' : ''); };
// "o porrete", "a faca", "as tâmaras"
export const comArtigo = id => { const d = ITEMS[id]; return (d.art || 'o') + ' ' + d.name.charAt(0).toLowerCase() + d.name.slice(1); };

// ---------- grade ----------
// inv = { gw, gh, list: [item com x, y] }
export function newInv(gw = BOLSOS.gw, gh = BOLSOS.gh) { return { gw, gh, list: [] }; }
const over = (a, ax, ay, b) => { const A = ITEMS[a.id], B = ITEMS[b.id]; return ax < b.x + B.w && ax + A.w > b.x && ay < b.y + B.h && ay + A.h > b.y; };
// quem ocupa a casa (x, y)
export function at(inv, x, y) { for (const it of inv.list) { const d = ITEMS[it.id]; if (x >= it.x && x < it.x + d.w && y >= it.y && y < it.y + d.h) return it; } return null; }
// dá para pôr o item em (x, y)? devolve a lista de quem está no caminho (vazia = livre) ou null se sai da grade
export function blockers(inv, it, x, y) {
  const d = ITEMS[it.id]; if (x < 0 || y < 0 || x + d.w > inv.gw || y + d.h > inv.gh) return null;
  return inv.list.filter(o => o !== it && over(it, x, y, o));
}
export function fits(inv, it, x, y) { const b = blockers(inv, it, x, y); return !!b && b.length === 0; }
// procura um lugar livre (de cima para baixo, da esquerda para a direita)
export function freeSpot(inv, it) {
  for (let y = 0; y < inv.gh; y++) for (let x = 0; x < inv.gw; x++) if (fits(inv, it, x, y)) return [x, y];
  return null;
}
// guarda um item: primeiro empilha no que já tem, depois procura lugar. Devolve true se coube tudo.
export function addItem(inv, it) {
  const d = ITEMS[it.id];
  if (d.max) for (const o of inv.list) {
    if (o.id !== it.id || o.q >= d.max) continue;
    const n = Math.min(d.max - o.q, it.q); o.q += n; it.q -= n; if (it.q <= 0) return true;
  }
  const s = freeSpot(inv, it); if (!s) return false;
  it.x = s[0]; it.y = s[1]; inv.list.push(it); return true;
}
export function removeItem(inv, it) { const i = inv.list.indexOf(it); if (i >= 0) inv.list.splice(i, 1); }
// conta e gasta itens empilháveis (trapos, bandagem)
export const countOf = (inv, id) => inv.list.reduce((a, o) => a + (o.id === id ? o.q : 0), 0);
export function spend(inv, id, n = 1) {
  for (const o of inv.list.slice()) { if (o.id !== id || n <= 0) continue; const k = Math.min(o.q, n); o.q -= k; n -= k; if (o.q <= 0) removeItem(inv, o); }
  return n <= 0;
}
export const findItem = (inv, id) => inv.list.find(o => o.id === id) || null;
// tenta arrumar todos os itens numa grade de outro tamanho (para trocar de mochila); devolve a grade nova ou null
export function repack(inv, gw, gh, extra) {
  const n = newInv(gw, gh);
  const all = inv.list.concat(extra ? [extra] : []).map(o => Object.assign({}, o));
  all.sort((a, b) => ITEMS[b.id].w * ITEMS[b.id].h - ITEMS[a.id].w * ITEMS[a.id].h);
  for (const o of all) { const s = freeSpot(n, o); if (!s) return null; o.x = s[0]; o.y = s[1]; n.list.push(o); }
  return n;
}

// ---------- peso ----------
// eq: { mao: id|null, cabeca, tronco, pernas, pes, mochila } (ids)
export function loadKg(inv, eq) {
  let kg = inv.list.reduce((a, o) => a + itemKg(o), 0);
  for (const s of SLOTS) if (eq[s]) kg += ITEMS[eq[s]].kg;
  return kg;
}
export const capKg = st => 12 + st.forca * .3;
// quanto o peso atrasa: 1 normal; acima de 60% da carga começa a pesar; acima de 100% não corre
export function loadFx(kg, cap) {
  const r = kg / cap;
  return { r, spd: r < .6 ? 1 : r < 1 ? 1 - (r - .6) * .45 : Math.max(.35, .82 - (r - 1) * .9), canRun: r <= 1 };
}
// armadura: quanto do golpe a roupa segura numa parte do corpo
export function armorOf(eq, part) {
  const a = s => eq[s] ? ITEMS[eq[s]].arm || 0 : 0;
  if (part === 'cabeca') return a('cabeca');
  if (part === 'tronco') return a('tronco');
  if (part === 'bracoE' || part === 'bracoD') return a('tronco') * .4;
  return a('pernas') + a('pes');
}

// ---------- fome, sede e sono ----------
// cada uma vai de 0 (tudo bem) a 1 (no limite). Passa por minuto do mundo (1 s = 1 minuto).
export function newNeeds() { return { fome: 0, sede: 0, sono: 0, fed: 0 }; }
// hour: hora do dia; run: correndo; indoor: na sombra; sol: proteção da cabeça (1 nada, .8 chapéu)
export function needsTick(n, min, hour, run, indoor, sol) {
  const heat = indoor ? .85 : 1 + Math.max(0, 1 - Math.abs(hour - 13) / 4) * .7 * sol;
  n.fome = clamp(n.fome + min / 2400 * (run ? 1.3 : 1), 0, 1);
  n.sede = clamp(n.sede + min / 1500 * heat * (run ? 1.5 : 1), 0, 1);
  n.sono = clamp(n.sono + min / 2100, 0, 1);
  if (n.fed > 0) n.fed = Math.max(0, n.fed - min);
}
// o que as necessidades fazem no corpo: multiplicador de cura, de fôlego e um pouco de dano quando no limite
export function needsFx(n) {
  let heal = 1, stam = 1, stamMax = 1;
  if (n.fed > 0) heal *= 1.6;
  if (n.fome > .75) { heal *= .3; stam *= .8; }
  if (n.sede > .75) { heal *= .5; stamMax *= .7; }
  if (n.sono > .8) { stam *= .65; }
  return { heal, stam, stamMax, starving: n.fome >= 1, parched: n.sede >= 1 };
}
// palavras para a ficha e para o aviso (nada de número)
export const needWord = (k, v) => {
  const W = { fome: ['sem fome', 'com um pouco de fome', 'com fome', 'faminto'], sede: ['sem sede', 'com um pouco de sede', 'com sede', 'morrendo de sede'], sono: ['descansado', 'um pouco cansado', 'com sono', 'caindo de sono'] };
  return W[k][v < .45 ? 0 : v < .7 ? 1 : v < .95 ? 2 : 3];
};

// ---------- lojas ----------
// estoque de cada loja: [id, quantidade]. Volta a encher a cada dia.
export const SHOPS = {
  posto: { name: 'Ônibus do Posto 7', who: 'Zuleica', stock: [['cantil', 2], ['pao', 5], ['carne', 3], ['trapos', 6], ['bandagem', 3], ['faca', 1], ['lenco', 2], ['lona', 1], ['botas', 1]] },
  mercado: { name: 'Barraca da Cisterna', who: 'Dona Celeste', stock: [['tamaras', 6], ['pao', 4], ['carne', 4], ['cantil', 2], ['bandagem', 4], ['tala', 2], ['chapeu', 1], ['colete', 1], ['calca', 1], ['couro', 1]] },
};
// a loja guarda os itens numa grade, como a mochila
export function shopInv(key) {
  const inv = newInv(8, 7);
  for (const [id, n] of SHOPS[key].stock) {
    const d = ITEMS[id];
    if (d.max) addItem(inv, mkItem(id, n));
    else for (let i = 0; i < n; i++) { const it = mkItem(id); if (d.goles) it.agua = d.goles; addItem(inv, it); }
  }
  return inv;
}
// preço de comprar e de vender (comércio melhora um pouco os dois)
export const buyPrice = (it, com) => { const d = ITEMS[it.id]; return Math.max(1, Math.round(d.val * (d.max ? it.q : 1) * (1 - com / 400))); };
export const unitBuy = (id, com) => Math.max(1, Math.round(ITEMS[id].val * (1 - com / 400)));
export const sellPrice = (it, com) => { const d = ITEMS[it.id]; if (d.venda === false || !d.val) return 0; return Math.max(1, Math.floor(d.val * (d.max ? it.q : 1) * .5 * (1 + com / 200))); };

// ---------- salvar ----------
export const packInv = inv => ({ gw: inv.gw, gh: inv.gh, l: inv.list.map(o => [o.id, o.x, o.y, o.q, o.agua || 0]) });
export function unpackInv(o) {
  const inv = newInv(o && o.gw || BOLSOS.gw, o && o.gh || BOLSOS.gh); if (!o || !o.l) return inv;
  for (const a of o.l) { if (!ITEMS[a[0]]) continue; const it = mkItem(a[0], a[3] || 1); it.x = a[1]; it.y = a[2]; if (ITEMS[a[0]].goles) it.agua = clamp(+a[4] || 0, 0, ITEMS[a[0]].goles); inv.list.push(it); }
  return inv;
}
