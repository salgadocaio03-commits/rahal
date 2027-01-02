// Rahal: a tela da mochila (e da loja, lado a lado). Grade com peso, como no Ilhéu.
// Controle: direcional/analógico move o cursor; A pega e solta (mover); X usa ou veste (na loja: compra e vende);
// Y larga no chão; B ou Select fecha. Teclado: setas/WASD, Enter, U, G, Esc ou Tab. Mouse: clique pega e solta,
// clique direito usa. Números (peso, sucata, preço) só aqui, no menu.
import { I, btn } from './entrada.js?v=0.4.0';
import { ui as SFX } from './som.js?v=0.4.0';
import { ITEMS, SLOTS, SLOT_NAME, BOLSOS, at, blockers, addItem, removeItem, repack, loadKg, capKg, nomeDe, itemKg, buyPrice, sellPrice, mkItem, eqAll } from './itens.js?v=0.4.0';
import { ICON_URL } from './icones.js?v=0.4.0';

const $ = id => document.getElementById(id);
// ctx (vem do jogo): P (inv, eq, wpn, sucata, st), shop (inv da loja ou null), shopName, hooks:
//   use(it) -> { msg, close } (comer, beber, enfaixar…), ground(it) larga no chão, changed() quando algo muda,
//   trained(k, amt) treina uma habilidade (comércio)
export const BAG = { open: false, ctx: null, panel: 'bag', cx: 0, cy: 0, eq: 0, held: null, from: null, msg: '', msgT: 0 };

const slotOf = id => { const d = ITEMS[id]; return d.tipo === 'arma' ? 'mao' : d.tipo === 'mochila' ? 'mochila' : d.slot || null; };
const getSlot = (P, s) => s === 'mao' ? (P.wpn && P.wpn !== 'punho' ? P.wpn : null) : P.eq[s] || null;
function setSlot(P, s, id) { if (s === 'mao') P.wpn = id || 'punho'; else P.eq[s] = id || null; }

export function openBag(ctx) {
  Object.assign(BAG, { open: true, ctx, panel: ctx.shop ? 'shop' : 'bag', cx: 0, cy: 0, eq: 0, held: null, from: null, msg: '', msgT: 0 });
  $('mochila').classList.add('on'); draw();
}
export function closeBag() {
  if (!BAG.open) return;
  dropHeld();
  BAG.open = false; BAG.ctx = null; $('mochila').classList.remove('on'); $('mochila').innerHTML = '';
}
// o que estava na mão do cursor volta para a mochila (ou para o chão, se não couber)
function dropHeld() {
  const h = BAG.held; if (!h) return;
  BAG.held = null; const P = BAG.ctx.P;
  if (h.slot) { if (!getSlot(P, h.slot)) { setSlot(P, h.slot, h.it.id); return; } }
  if (h.shop) return; // nunca acontece: a loja não deixa pegar
  if (!addItem(P.inv, h.it)) BAG.ctx.hooks.ground(h.it);
}
const say = (m, bad) => { BAG.msg = m; BAG.msgT = 4; if (bad) SFX.back(); };

// ---------- ações ----------
function curItem() {
  const { ctx } = BAG;
  if (BAG.panel === 'bag') return at(ctx.P.inv, BAG.cx, BAG.cy);
  if (BAG.panel === 'shop') return at(ctx.shop, BAG.cx, BAG.cy);
  const s = SLOTS[BAG.eq], id = getSlot(ctx.P, s); return id ? { id, x: 0, y: 0, q: 1, eqSlot: s } : null;
}
// A: pegar e soltar
function actMove() {
  const { ctx } = BAG, P = ctx.P;
  if (BAG.panel === 'shop') { if (BAG.held) return sell(BAG.held.it, true); return buy(); }
  if (BAG.panel === 'eq') {
    const s = SLOTS[BAG.eq];
    if (BAG.held) return equipHeld(s);
    const id = getSlot(P, s); if (!id) return;
    if (s === 'mochila') return unequip(s);
    setSlot(P, s, null); BAG.held = { it: mkItem(id), slot: s }; SFX.move(); return changed();
  }
  // grade da mochila
  if (BAG.held) {
    const h = BAG.held.it, b = blockers(P.inv, h, BAG.cx, BAG.cy);
    if (!b) return say('Não cabe aí.', true);
    if (b.length === 0) { h.x = BAG.cx; h.y = BAG.cy; P.inv.list.push(h); BAG.held = null; SFX.ok(); return changed(); }
    if (b.length === 1) {
      const o = b[0], d = ITEMS[o.id];
      if (o.id === h.id && d.max && o.q < d.max) { const n = Math.min(d.max - o.q, h.q); o.q += n; h.q -= n; if (h.q <= 0) BAG.held = null; SFX.ok(); return changed(); }
      removeItem(P.inv, o); h.x = BAG.cx; h.y = BAG.cy;
      if (blockers(P.inv, h, BAG.cx, BAG.cy).length === 0) { P.inv.list.push(h); BAG.held = { it: o }; SFX.ok(); return changed(); }
      P.inv.list.push(o);
    }
    return say('Não cabe aí.', true);
  }
  const it = at(P.inv, BAG.cx, BAG.cy); if (!it) return;
  removeItem(P.inv, it); BAG.held = { it }; SFX.move(); changed();
}
function equipHeld(s) {
  const P = BAG.ctx.P, h = BAG.held.it;
  if (slotOf(h.id) !== s) return say(s === 'mao' ? 'Isso não serve de arma.' : 'Isso não se veste aí.', true);
  if (s === 'mochila') { BAG.held = null; if (!swapBackpack(h.id, null)) { BAG.held = { it: h }; return; } return changed(); }
  if (s === 'mao' && P.armDead) return say('O braço direito não fecha a mão.', true);
  const old = getSlot(P, s); setSlot(P, s, h.id);
  BAG.held = old ? { it: mkItem(old), slot: s } : null; SFX.ok(); changed();
}
// troca a mochila: arruma tudo na grade nova (a mochila velha vai junto, como item)
function swapBackpack(newId, oldItem) {
  const P = BAG.ctx.P, cur = P.eq.mochila;
  const D = newId ? ITEMS[newId] : BOLSOS;
  const extra = cur ? mkItem(cur) : null;
  if (oldItem) removeItem(P.inv, oldItem);
  const n = repack(P.inv, D.gw, D.gh, extra);
  if (!n) { if (oldItem) P.inv.list.push(oldItem); say(newId ? 'As coisas não cabem nessa mochila.' : 'Não cabe tudo nos bolsos.', true); return false; }
  P.inv = n; P.eq.mochila = newId;
  SFX.ok(); say(newId ? 'Você põe ' + ITEMS[newId].name.toLowerCase() + ' nas costas.' : 'Você tira a mochila.');
  return true;
}
function unequip(s) {
  const P = BAG.ctx.P, id = getSlot(P, s); if (!id) return;
  if (s === 'mochila') { swapBackpack(null); return changed(); }
  const it = mkItem(id);
  if (!addItem(P.inv, it)) return say('Não tem espaço na mochila.', true);
  setSlot(P, s, null); SFX.ok(); changed();
}
// X: usar, vestir, comprar, vender
function actUse() {
  const { ctx } = BAG, P = ctx.P;
  if (BAG.held) return say('Solte o que está na mão primeiro (' + btn('move') + ').', true);
  if (BAG.panel === 'shop') return buy();
  if (BAG.panel === 'eq') return unequip(SLOTS[BAG.eq]);
  const it = at(P.inv, BAG.cx, BAG.cy); if (!it) return;
  if (ctx.shop) return sell(it, false);
  const d = ITEMS[it.id], s = slotOf(it.id);
  if (s === 'mochila') { if (swapBackpack(it.id, it)) changed(); return; }
  if (s) {
    if (s === 'mao' && P.armDead) return say('O braço direito não fecha a mão.', true);
    const old = getSlot(P, s); removeItem(P.inv, it); setSlot(P, s, it.id);
    if (old) { const o = mkItem(old); if (!addItem(P.inv, o)) ctx.hooks.ground(o); }
    SFX.ok(); say(s === 'mao' ? 'Na mão: ' + d.name.toLowerCase() + '.' : 'Você veste ' + d.name.toLowerCase() + '.');
    return changed();
  }
  const r = ctx.hooks.use(it) || {};
  if (r.msg) say(r.msg, r.bad);
  changed();
  if (r.close) closeBag();
}
function actDrop() {
  const { ctx } = BAG, P = ctx.P;
  if (ctx.shop) return say('Aqui não. Venda ou guarde.', true);
  if (BAG.held) { const h = BAG.held.it; BAG.held = null; if (ITEMS[h.id].venda === false) { addItem(P.inv, h); return say('Melhor não largar isso.', true); } ctx.hooks.ground(h); SFX.back(); say('Você larga ' + nomeDe(h).toLowerCase() + ' no chão.'); return changed(); }
  if (BAG.panel === 'eq') { const s = SLOTS[BAG.eq], id = getSlot(P, s); if (!id || s === 'mochila') return; setSlot(P, s, null); ctx.hooks.ground(mkItem(id)); SFX.back(); return changed(); }
  const it = at(P.inv, BAG.cx, BAG.cy); if (!it) return;
  if (ITEMS[it.id].venda === false) return say('Melhor não largar isso.', true);
  removeItem(P.inv, it); ctx.hooks.ground(it); SFX.back(); say('Você larga ' + nomeDe(it).toLowerCase() + ' no chão.'); changed();
}
function buy() {
  const { ctx } = BAG, P = ctx.P, it = at(ctx.shop, BAG.cx, BAG.cy); if (!it) return;
  const d = ITEMS[it.id], one = d.max ? Object.assign(mkItem(it.id, 1)) : Object.assign({}, it);
  const price = buyPrice(one, P.st.comercio);
  if (P.sucata < price) return say('Falta sucata. Custa ' + price + '.', true);
  const copy = Object.assign({}, one);
  if (!addItem(P.inv, copy)) return say('Não cabe na mochila.', true);
  P.sucata -= price;
  if (d.max) { it.q--; if (it.q <= 0) removeItem(ctx.shop, it); } else removeItem(ctx.shop, it);
  ctx.hooks.trained('comercio', .25); SFX.ok(); say('Comprou ' + d.name.toLowerCase() + ' por ' + price + ' de sucata.'); changed();
}
function sell(it, held) {
  const { ctx } = BAG, P = ctx.P, d = ITEMS[it.id];
  const price = sellPrice(it, P.st.comercio);
  if (!price) return say('Ninguém compra isso.', true);
  if (held) BAG.held = null; else removeItem(P.inv, it);
  const back = Object.assign({}, it); if (!d.max) { if (!addItem(ctx.shop, back)) { /* a loja não tem espaço: some no estoque */ } } else addItem(ctx.shop, back);
  P.sucata += price; ctx.hooks.trained('comercio', .25); SFX.ok(); say('Vendeu ' + nomeDe(it).toLowerCase() + ' por ' + price + ' de sucata.'); changed();
}
function changed() { BAG.ctx.hooks.changed(); draw(); }

// ---------- entrada (chamada a cada passo de lógica) ----------
export function bagInput(dt) {
  if (!BAG.open) return;
  if (BAG.msgT > 0) { BAG.msgT -= dt; if (BAG.msgT <= 0) { BAG.msg = ''; draw(); } }
  const { ctx } = BAG, P = ctx.P;
  const nav = I.nav; let moved = false;
  const gw = BAG.panel === 'shop' ? ctx.shop.gw : P.inv.gw, gh = BAG.panel === 'shop' ? ctx.shop.gh : P.inv.gh;
  if (BAG.panel === 'eq') {
    if (nav.up) { BAG.eq = (BAG.eq + SLOTS.length - 1) % SLOTS.length; moved = true; }
    if (nav.down) { BAG.eq = (BAG.eq + 1) % SLOTS.length; moved = true; }
    if (nav.right) { BAG.panel = 'bag'; BAG.cx = 0; BAG.cy = Math.min(P.inv.gh - 1, Math.round(BAG.eq / (SLOTS.length - 1) * (P.inv.gh - 1))); moved = true; }
  } else {
    if (nav.up && BAG.cy > 0) { BAG.cy--; moved = true; }
    if (nav.down && BAG.cy < gh - 1) { BAG.cy++; moved = true; }
    if (nav.left) {
      if (BAG.cx > 0) BAG.cx--;
      else if (BAG.panel === 'shop') { BAG.panel = 'bag'; BAG.cx = P.inv.gw - 1; BAG.cy = Math.min(BAG.cy, P.inv.gh - 1); }
      else { BAG.panel = 'eq'; BAG.eq = Math.round(BAG.cy / Math.max(1, P.inv.gh - 1) * (SLOTS.length - 1)); }
      moved = true;
    }
    if (nav.right) {
      if (BAG.cx < gw - 1) BAG.cx++;
      else if (BAG.panel === 'bag' && ctx.shop) { BAG.panel = 'shop'; BAG.cx = 0; BAG.cy = Math.min(BAG.cy, ctx.shop.gh - 1); }
      moved = true;
    }
  }
  if (moved) { SFX.move(); draw(); }
  if (I.pressed.ok) actMove();
  else if (I.pressed.use) actUse();
  else if (I.pressed.drop) actDrop();
  else if (I.pressed.back || I.pressed.bag) { SFX.back(); closeBag(); }
}

// ---------- desenho (HTML) ----------
let C = 48;
function cellSize() { C = Math.max(26, Math.min(48, Math.floor(Math.min(innerWidth / (BAG.ctx && BAG.ctx.shop ? 24 : 17), innerHeight / 11.5)))); }
const fmtKg = v => v.toFixed(1).replace('.', ',');
function itemEl(it, cls) {
  const d = ITEMS[it.id], e = document.createElement('div');
  e.className = 'it ' + (cls || ''); e.style.left = it.x * C + 'px'; e.style.top = it.y * C + 'px'; e.style.width = d.w * C + 'px'; e.style.height = d.h * C + 'px';
  e.innerHTML = '<img src="' + ICON_URL[it.id] + '">' + (d.max && it.q > 1 ? '<b>' + it.q + '</b>' : '') + (d.goles ? '<i class="agua" style="height:' + Math.round((it.agua || 0) / d.goles * 100) + '%"></i>' : '');
  return e;
}
function grid(inv, panel, title) {
  const box = document.createElement('div'); box.className = 'grade';
  const h = document.createElement('h3'); h.textContent = title; box.appendChild(h);
  const g = document.createElement('div'); g.className = 'casas'; g.style.width = inv.gw * C + 'px'; g.style.height = inv.gh * C + 'px'; g.style.backgroundSize = C + 'px ' + C + 'px';
  for (const it of inv.list) g.appendChild(itemEl(it));
  // cursor
  if (BAG.panel === panel) {
    const hov = at(inv, BAG.cx, BAG.cy);
    const cur = document.createElement('div'); cur.className = 'cursor';
    if (BAG.held && panel === 'bag') {
      const d = ITEMS[BAG.held.it.id], ok = blockers(inv, BAG.held.it, BAG.cx, BAG.cy);
      const e = itemEl(Object.assign({}, BAG.held.it, { x: BAG.cx, y: BAG.cy }), 'mao' + (ok && ok.length <= 1 ? '' : ' ruim')); g.appendChild(e);
      cur.style.cssText = 'left:' + BAG.cx * C + 'px;top:' + BAG.cy * C + 'px;width:' + d.w * C + 'px;height:' + d.h * C + 'px';
    } else if (hov) { const d = ITEMS[hov.id]; cur.style.cssText = 'left:' + hov.x * C + 'px;top:' + hov.y * C + 'px;width:' + d.w * C + 'px;height:' + d.h * C + 'px'; }
    else cur.style.cssText = 'left:' + BAG.cx * C + 'px;top:' + BAG.cy * C + 'px;width:' + C + 'px;height:' + C + 'px';
    g.appendChild(cur);
  }
  // mouse: cada casa responde
  g.onmousemove = e => { const r = g.getBoundingClientRect(), x = Math.floor((e.clientX - r.left) / C), y = Math.floor((e.clientY - r.top) / C); if (x < 0 || y < 0 || x >= inv.gw || y >= inv.gh) return; if (BAG.panel !== panel || BAG.cx !== x || BAG.cy !== y) { BAG.panel = panel; BAG.cx = x; BAG.cy = y; draw(); } };
  g.onclick = () => actMove();
  g.oncontextmenu = e => { e.preventDefault(); actUse(); };
  box.appendChild(g);
  return box;
}
export function draw() {
  const root = $('mochila'); if (!BAG.open) return;
  const { ctx } = BAG, P = ctx.P; cellSize();
  root.innerHTML = '';
  const pane = document.createElement('div'); pane.className = 'painel bolsa';
  const h2 = document.createElement('h2'); h2.textContent = ctx.shop ? ctx.shopName : 'Mochila'; pane.appendChild(h2);
  const row = document.createElement('div'); row.className = 'linha';
  // equipamento
  const eq = document.createElement('div'); eq.className = 'equip';
  const h3 = document.createElement('h3'); h3.textContent = 'No corpo'; eq.appendChild(h3);
  SLOTS.forEach((s, i) => {
    const id = getSlot(P, s), e = document.createElement('div');
    e.className = 'slot' + (BAG.panel === 'eq' && BAG.eq === i ? ' foco' : '');
    e.innerHTML = '<span>' + SLOT_NAME[s] + '</span>' + (id ? '<img src="' + ICON_URL[id] + '">' : '<em>' + (s === 'mao' ? 'mãos nuas' : s === 'mochila' ? 'bolsos' : 'nada') + '</em>');
    e.onmouseenter = () => { if (BAG.panel !== 'eq' || BAG.eq !== i) { BAG.panel = 'eq'; BAG.eq = i; draw(); } };
    e.onclick = () => actMove(); e.oncontextmenu = ev => { ev.preventDefault(); actUse(); };
    eq.appendChild(e);
  });
  row.appendChild(eq);
  row.appendChild(grid(P.inv, 'bag', P.eq.mochila ? ITEMS[P.eq.mochila].name : 'Bolsos e um saco de pano'));
  if (ctx.shop) row.appendChild(grid(ctx.shop, 'shop', 'À venda'));
  pane.appendChild(row);
  // informações
  const kg = loadKg(P.inv, eqAll(P)), cap = capKg(P.st), info = document.createElement('div'); info.className = 'info';
  const it = BAG.held ? BAG.held.it : curItem();
  let txt = '';
  if (it) {
    const d = ITEMS[it.id];
    txt = '<b>' + nomeDe(it) + '</b> · ' + fmtKg(itemKg(it)) + ' kg' + (d.goles ? ' · ' + (it.agua ? 'água para ' + it.agua + (it.agua > 1 ? ' goles' : ' gole') : 'vazio') : '') + '<br>' + d.desc;
    if (ctx.shop && BAG.panel === 'shop') txt += '<br>Custa <b>' + buyPrice(d.max ? mkItem(it.id) : it, P.st.comercio) + '</b> de sucata' + (d.max ? ' cada' : '') + '.';
    else if (ctx.shop && !it.eqSlot) { const v = sellPrice(it, P.st.comercio); txt += '<br>' + (v ? 'Vende por <b>' + v + '</b> de sucata.' : 'Ninguém compra isso.'); }
  } else txt = '<span class="apagado">' + (BAG.panel === 'eq' ? 'Nada vestido aqui.' : 'Espaço vazio.') + '</span>';
  info.innerHTML = '<div class="desc">' + txt + '</div><div class="nums">Peso: <b>' + fmtKg(kg) + '</b> de ' + fmtKg(cap) + ' kg' + (kg > cap ? ' <span class="ruim">(pesado demais)</span>' : kg > cap * .6 ? ' <span class="meio">(pesando)</span>' : '') + '<br>Sucata: <b>' + P.sucata + '</b></div>';
  pane.appendChild(info);
  const m = document.createElement('div'); m.className = 'msg'; m.textContent = BAG.msg; pane.appendChild(m);
  const pe = document.createElement('div'); pe.className = 'pe';
  pe.textContent = (ctx.shop ? '' : (I.device === 'pad' ? 'A' : 'Enter ou clique') + ': pegar e soltar · ') + (I.device === 'pad' ? 'X' : 'U ou clique direito') + ': ' + (ctx.shop ? 'comprar e vender' : 'usar ou vestir')
    + (ctx.shop ? '' : ' · ' + (I.device === 'pad' ? 'Y' : 'G') + ': largar no chão') + ' · ' + (I.device === 'pad' ? 'B' : 'Esc') + ': fechar';
  pane.appendChild(pe);
  root.appendChild(pane);
}
