// Rahal: menus em HTML por cima do jogo, com moldura de madeira escura e papel (como no Ilhéu).
// Tudo funciona no controle: direcional/analógico escolhe, esquerda/direita ajusta, A confirma, B volta.
import { I } from './entrada.js?v=0.3.0';
import { ui as SFX } from './som.js?v=0.3.0';

const root = () => document.getElementById('menus');
export const MENU = { stack: [] };
export const menuOpen = () => MENU.stack.length > 0;

// def é uma função que devolve { title, items, hint, onBack, cls }
export function openMenu(fn) { MENU.stack.push({ fn, idx: -1 }); draw(true); }
export function replaceMenu(fn) { MENU.stack.pop(); openMenu(fn); }
export function closeMenu() { MENU.stack.pop(); draw(false); }
export function closeAll() { MENU.stack.length = 0; draw(true); }
export function refresh() { draw(false); }

const focusable = it => it && !it.disabled && !it.text && !it.area && ['btn', 'toggle', 'slider', 'choice'].includes(it.type || 'btn');
let cur = null;
function draw(reset) {
  const el = root(); el.innerHTML = '';
  const top = MENU.stack[MENU.stack.length - 1];
  el.classList.toggle('on', !!top);
  if (!top) { cur = null; return; }
  const def = top.fn(); cur = def;
  if (reset || top.idx < 0 || !focusable(def.items[top.idx])) top.idx = def.items.findIndex(focusable);
  const pane = document.createElement('div'); pane.className = 'painel ' + (def.cls || '');
  if (def.title) { const h = document.createElement('h2'); h.textContent = def.title; pane.appendChild(h); }
  if (def.intro) { const p = document.createElement('div'); p.className = 'intro'; p.innerHTML = def.intro; pane.appendChild(p); }
  const list = document.createElement('div'); list.className = 'itens';
  def.items.forEach((it, i) => {
    if (it.text) { const p = document.createElement('p'); p.className = 'texto'; p.innerHTML = it.text; list.appendChild(p); return; }
    if (it.area) { const t = document.createElement('textarea'); t.id = it.area; t.placeholder = it.placeholder || ''; t.value = it.value || ''; t.spellcheck = false; if (it.readonly) t.readOnly = true; list.appendChild(t); return; }
    const b = document.createElement('button'); b.className = 'item' + (i === top.idx ? ' foco' : '') + (it.disabled ? ' off' : ''); b.type = 'button';
    const lab = document.createElement('span'); lab.className = 'lab'; lab.textContent = it.label; b.appendChild(lab);
    const val = document.createElement('span'); val.className = 'val';
    const t = it.type || 'btn';
    if (t === 'toggle') val.textContent = it.get() ? 'Ligado' : 'Desligado';
    else if (t === 'slider') { const v = it.get(); val.innerHTML = '<i class="bar"><b style="width:' + (v * 10) + '%"></b></i>' + v; }
    else if (t === 'choice') { const v = it.get(), o = it.opts.find(q => q[0] === v); val.textContent = '‹ ' + (o ? o[1] : v) + ' ›'; }
    else if (it.sub) val.textContent = it.sub;
    b.appendChild(val);
    b.onmouseenter = () => { if (focusable(it) && top.idx !== i) { top.idx = i; mark(); } };
    b.onclick = e => { if (!focusable(it)) return; top.idx = i; if (t === 'slider') { const r = b.getBoundingClientRect(); adjust(it, e.clientX > r.left + r.width * .6 ? 1 : -1); } else activate(it); };
    list.appendChild(b);
  });
  pane.appendChild(list);
  if (def.hint !== false) { const f = document.createElement('div'); f.className = 'pe'; f.textContent = def.hint || (I.device === 'pad' ? 'A: escolher · B: voltar' : 'Enter: escolher · Esc: voltar'); pane.appendChild(f); }
  el.appendChild(pane);
}
function mark() { const bs = root().querySelectorAll('.item'); let k = 0; const top = MENU.stack[MENU.stack.length - 1]; cur.items.forEach((it, i) => { if (it.text || it.area) return; bs[k].classList.toggle('foco', i === top.idx); k++; }); const f = root().querySelector('.foco'); if (f && f.scrollIntoView) f.scrollIntoView({ block: 'nearest' }); }
function activate(it) {
  const t = it.type || 'btn';
  if (t === 'toggle') { it.set(!it.get()); SFX.toggle(); draw(false); return; }
  if (t === 'slider' || t === 'choice') { adjust(it, 1); return; }
  SFX.ok(); it.act && it.act();
  if (MENU.stack.length) draw(false);
}
function adjust(it, d) {
  const t = it.type;
  if (t === 'slider') it.set(Math.max(it.min ?? 0, Math.min(it.max ?? 10, it.get() + d)));
  else if (t === 'choice') { const i = it.opts.findIndex(q => q[0] === it.get()); it.set(it.opts[(i + d + it.opts.length) % it.opts.length][0]); }
  else if (t === 'toggle') it.set(!it.get());
  else return;
  SFX.toggle(); draw(false);
}
// chamado a cada passo de lógica enquanto um menu está aberto
export function menuInput() {
  const top = MENU.stack[MENU.stack.length - 1]; if (!top || !cur) return;
  const ae = document.activeElement; if (ae && ae.tagName === 'TEXTAREA') { if (I.pressed.back && I.device === 'pad') ae.blur(); return; }
  const its = cur.items, n = its.length;
  const step = d => { let i = top.idx; for (let k = 0; k < n; k++) { i = (i + d + n) % n; if (focusable(its[i])) { top.idx = i; SFX.move(); mark(); return; } } };
  if (I.nav.up) step(-1); if (I.nav.down) step(1);
  const it = its[top.idx];
  if (it && (I.nav.left || I.nav.right) && ['slider', 'choice', 'toggle'].includes(it.type)) adjust(it, I.nav.right ? 1 : -1);
  if (I.pressed.ok && it) activate(it);
  else if (I.pressed.back) { SFX.back(); if (cur.onBack) cur.onBack(); else closeMenu(); }
}
