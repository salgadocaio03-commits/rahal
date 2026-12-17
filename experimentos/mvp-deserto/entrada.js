// Rahal, mini teste: teclado, mouse e controle de Xbox (Gamepad API), com os mesmos botões do jogo principal.
// Controle: A golpe, X golpe forte, Y usar, B um toque esquiva / segurar corre, RB bloquear, LB agachar,
// Select mochila, Start pausa, RT mapa. Teclado: WASD, Shift, Ctrl ou C, E, J, K, L, Espaço, Tab ou I, M, Esc.

export const E = {
  teclas: new Set(), apertou: new Set(), usaPad: false,
  mouse: { x: 0, y: 0, clique: null, direito: false, esquerdoSolto: true },
  pad: { x: 0, y: 0, aperta: new Set(), segura: new Set(), bTempo: 0, bToque: false, bNoJogo: false },
  emMenu: false,  // o jogo avisa quando há menu ou conversa aberta (o B que fecha menu não vira esquiva)
  aoUsar: null,   // chamado no primeiro toque (liga o som)
};
const padAntes = [];

addEventListener('keydown', e => {
  if (e.target.tagName === 'TEXTAREA' && e.code !== 'Escape') return;   // digitando o save: não é comando
  if (!E.teclas.has(e.code)) E.apertou.add(e.code);
  E.teclas.add(e.code); E.usaPad = false;
  if (e.code.startsWith('Arrow') || e.code === 'Space' || e.code === 'Tab' || e.code === 'F3') e.preventDefault();
  if (E.aoUsar) E.aoUsar();
});
addEventListener('keyup', e => E.teclas.delete(e.code));
addEventListener('blur', () => { E.teclas.clear(); E.mouse.direito = false; });
addEventListener('contextmenu', e => { if (e.target.tagName === 'CANVAS') e.preventDefault(); });

export function ligaMouse(cv, tela) {
  cv.addEventListener('mousedown', e => {
    const r = cv.getBoundingClientRect();
    const x = (e.clientX - r.left) / tela.esc, y = (e.clientY - r.top) / tela.esc;
    E.usaPad = false;
    if (e.button === 2) E.mouse.direito = true;
    else if (e.button === 0) E.mouse.clique = { x, y };
    if (E.aoUsar) E.aoUsar();
  });
  addEventListener('mouseup', e => { if (e.button === 2) E.mouse.direito = false; });
  cv.addEventListener('mousemove', e => {
    const r = cv.getBoundingClientRect();
    E.mouse.x = (e.clientX - r.left) / tela.esc; E.mouse.y = (e.clientY - r.top) / tela.esc;
  });
  addEventListener('mousedown', () => E.apertou.add('Mouse'));
}

// lê o controle uma vez por passo do jogo
export function lePad(dt) {
  const p = E.pad;
  p.x = 0; p.y = 0; p.aperta.clear(); p.segura.clear(); p.bToque = false;
  for (const g of navigator.getGamepads ? navigator.getGamepads() : []) {
    if (!g) continue;
    const ax = g.axes[0] || 0, ay = g.axes[1] || 0;
    if (Math.hypot(ax, ay) > 0.22) { p.x += ax; p.y += ay; E.usaPad = true; }
    g.buttons.forEach((b, i) => {
      const on = b.pressed || b.value > 0.5;
      if (on && !padAntes[i]) { p.aperta.add(i); E.usaPad = true; if (E.aoUsar) E.aoUsar(); if (i === 1) p.bNoJogo = !E.emMenu; }
      if (on) p.segura.add(i);
      if (!on && padAntes[i] && i === 1 && p.bTempo < 0.2 && p.bNoJogo && !E.emMenu) p.bToque = true;   // B solto depressa = esquiva
      padAntes[i] = on;
    });
    if (p.segura.has(14)) p.x -= 1; if (p.segura.has(15)) p.x += 1;
    if (p.segura.has(12)) p.y -= 1; if (p.segura.has(13)) p.y += 1;
  }
  p.bTempo = p.segura.has(1) ? p.bTempo + dt : 0;
}

export function limpa() { E.apertou.clear(); E.pad.aperta.clear(); E.mouse.clique = null; E.pad.bToque = false; }

const tem = c => E.apertou.has(c), seg = c => E.teclas.has(c);
const pa = i => E.pad.aperta.has(i), ps = i => E.pad.segura.has(i);

export const A = {
  // no jogo
  movX: () => (seg('KeyD') || seg('ArrowRight') ? 1 : 0) - (seg('KeyA') || seg('ArrowLeft') ? 1 : 0) + E.pad.x,
  movY: () => (seg('KeyS') || seg('ArrowDown') ? 1 : 0) - (seg('KeyW') || seg('ArrowUp') ? 1 : 0) + E.pad.y,
  corre: () => seg('ShiftLeft') || seg('ShiftRight') || (ps(1) && E.pad.bTempo >= 0.2),
  usar: () => tem('KeyE') || pa(3),
  golpe: () => tem('KeyJ') || pa(0),
  forte: () => tem('KeyK') || pa(2),
  bloqueia: () => seg('KeyL') || E.mouse.direito || ps(5),
  esquiva: () => tem('Space') || E.pad.bToque,
  agacha: () => tem('ControlLeft') || tem('ControlRight') || tem('KeyC') || pa(4),
  mochila: () => tem('Tab') || tem('KeyI') || pa(8),
  mapa: () => tem('KeyM') || pa(7),
  pausa: () => tem('Escape') || tem('KeyP') || pa(9),
  // menus e conversas
  ok: () => tem('Enter') || tem('KeyE') || tem('Space') || pa(0) || pa(3),
  volta: () => tem('Escape') || tem('Backspace') || tem('Tab') || tem('KeyI') || tem('KeyM') || pa(1) || pa(9) || pa(8) || pa(7),
  cima: () => tem('ArrowUp') || tem('KeyW') || pa(12),
  baixo: () => tem('ArrowDown') || tem('KeyS') || pa(13),
  esq: () => tem('ArrowLeft') || tem('KeyA') || pa(14),
  dir: () => tem('ArrowRight') || tem('KeyD') || pa(15),
  qualquer: () => E.apertou.size > 0 || E.pad.aperta.size > 0,
};

// rótulo do botão de cada ação, no teclado ou no controle
const ROT = {
  usar: ['E', 'Y'], golpe: ['J', 'A'], forte: ['K', 'X'], ok: ['E', 'A'], volta: ['Esc', 'B'],
};
export const rotulo = acao => ROT[acao][E.usaPad ? 1 : 0];
