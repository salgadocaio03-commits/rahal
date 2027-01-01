// Rahal, mini jogo: teclado, mouse e controle de Xbox (Gamepad API).
// Controle: A golpe, X golpe forte (segurar carrega / puxa o arco), RB bloquear (no tempo certo apara),
// B um toque rola / segurar corre, Y usar, LB agachar, R3 travar a mira, LT e RT zoom (RT no zoom mais longe abre o mapa),
// Select menu do personagem, Start pausa.
// Teclado: WASD, Shift corre, Espaço rola, J golpe, K forte, L bloqueia, Q trava, C agacha, E usa, Tab ou I menu,
// M mapa, Z e X zoom, Esc pausa. Mouse: clique anda/usa/golpeia, botão direito bloqueia, botão do meio trava, roda dá zoom.

export const E = {
  teclas: new Set(), apertou: new Set(), soltou: new Set(), usaPad: false, emMenu: false,
  mouse: { x: 0, y: 0, clique: null, direito: false, esquerdo: false, meio: false, roda: 0 },
  pad: { x: 0, y: 0, aperta: new Set(), segura: new Set(), solta: new Set(), bTempo: 0, bToque: false, bNoJogo: false },
  aoUsar: null,
};
const padAntes = [];

addEventListener('keydown', e => {
  if (['TEXTAREA', 'INPUT'].includes(e.target.tagName) && e.code !== 'Escape') return;   // digitando o save: não é comando
  if (!E.teclas.has(e.code)) E.apertou.add(e.code);
  E.teclas.add(e.code); E.usaPad = false;
  if (e.code.startsWith('Arrow') || ['Space', 'Tab', 'F3', 'KeyQ'].includes(e.code)) e.preventDefault();
  if (E.aoUsar) E.aoUsar();
});
addEventListener('keyup', e => { E.teclas.delete(e.code); E.soltou.add(e.code); });
addEventListener('blur', () => { E.teclas.clear(); E.mouse.direito = E.mouse.esquerdo = false; });
addEventListener('contextmenu', e => { if (e.target.tagName === 'CANVAS' || e.target.closest('#painel')) e.preventDefault(); });

export function ligaMouse(cv, tela) {
  cv.addEventListener('mousedown', e => {
    const r = cv.getBoundingClientRect();
    const x = (e.clientX - r.left) / tela.esc, y = (e.clientY - r.top) / tela.esc;
    E.usaPad = false;
    if (e.button === 2) E.mouse.direito = true;
    else if (e.button === 1) { E.mouse.meio = true; e.preventDefault(); }
    else if (e.button === 0) { E.mouse.clique = { x, y }; E.mouse.esquerdo = true; }
    if (E.aoUsar) E.aoUsar();
  });
  addEventListener('mouseup', e => { if (e.button === 2) E.mouse.direito = false; if (e.button === 0) E.mouse.esquerdo = false; });
  cv.addEventListener('mousemove', e => {
    const r = cv.getBoundingClientRect();
    E.mouse.x = (e.clientX - r.left) / tela.esc; E.mouse.y = (e.clientY - r.top) / tela.esc;
  });
  cv.addEventListener('wheel', e => { E.mouse.roda += Math.sign(e.deltaY); e.preventDefault(); }, { passive: false });
  addEventListener('mousedown', e => { if (e.button === 0) E.apertou.add('Mouse'); });
}

// lê o controle uma vez por passo do jogo
const viraJa = {};
export function lePad(dt) {
  const p = E.pad;
  p.x = p.y = p.ry = 0; p.vira = null; p.aperta.clear(); p.segura.clear(); p.solta.clear(); p.bToque = false;
  for (const g of navigator.getGamepads ? navigator.getGamepads() : []) {
    if (!g) continue;
    const ax = g.axes[0] || 0, ay = g.axes[1] || 0;
    const rx = g.axes[2] || 0, ry = g.axes[3] || 0, rd = Math.hypot(rx, ry); if (Math.abs(ry) > 0.3) p.ry = ry;   // v85: um empurrão no analógico direito troca o alvo da mira
    if (rd > 0.65 && !viraJa[g.index]) { viraJa[g.index] = true; p.vira = [rx / rd, ry / rd]; E.usaPad = true; } else if (rd < 0.35) viraJa[g.index] = false;
    if (Math.hypot(ax, ay) > 0.22) { p.x += ax; p.y += ay; E.usaPad = true; }
    g.buttons.forEach((b, i) => {
      const on = b.pressed || b.value > 0.5;
      if (on && !padAntes[i]) { p.aperta.add(i); E.usaPad = true; if (E.aoUsar) E.aoUsar(); if (i === 1) p.bNoJogo = !E.emMenu; }
      if (on) p.segura.add(i);
      if (!on && padAntes[i]) {
        p.solta.add(i);
        if (i === 1 && p.bTempo < 0.2 && p.bNoJogo && !E.emMenu) p.bToque = true;   // B solto depressa = rolar
      }
      padAntes[i] = on;
    });
    if (p.segura.has(14)) p.x -= 1; if (p.segura.has(15)) p.x += 1;
    if (p.segura.has(12)) p.y -= 1; if (p.segura.has(13)) p.y += 1;
  }
  p.bTempo = p.segura.has(1) ? p.bTempo + 1 / 60 : 0;
}

export function limpa() {
  E.apertou.clear(); E.soltou.clear(); E.pad.aperta.clear(); E.pad.solta.clear(); E.mouse.clique = null; E.pad.bToque = false; E.pad.vira = null;
  E.mouse.meio = false; E.mouse.roda = 0;
}

const tem = c => E.apertou.has(c), seg = c => E.teclas.has(c);
const pa = i => E.pad.aperta.has(i), ps = i => E.pad.segura.has(i);

export const A = {
  // no jogo
  movX: () => (seg('KeyD') || seg('ArrowRight') ? 1 : 0) - (seg('KeyA') || seg('ArrowLeft') ? 1 : 0) + E.pad.x,
  movY: () => (seg('KeyS') || seg('ArrowDown') ? 1 : 0) - (seg('KeyW') || seg('ArrowUp') ? 1 : 0) + E.pad.y,
  corre: () => seg('ShiftLeft') || seg('ShiftRight') || (ps(1) && E.pad.bTempo >= 0.2),
  rola: () => tem('Space') || E.pad.bToque,
  usar: () => tem('KeyE') || pa(3),
  golpe: () => tem('KeyJ') || pa(0),
  forte: () => tem('KeyK') || pa(2),
  forteSegura: () => seg('KeyK') || ps(2),
  golpeSegura: () => seg('KeyJ') || ps(0) || E.mouse.esquerdo,
  bloqueia: () => seg('KeyL') || E.mouse.direito || ps(5),
  agacha: () => tem('ControlLeft') || tem('ControlRight') || tem('KeyC') || pa(4),
  trava: () => tem('KeyQ') || pa(11) || E.mouse.meio,
  trocaArma: () => tem('KeyF') || pa(10),
  zoomPerto: () => tem('KeyX') || pa(6) || E.mouse.roda < 0,
  zoomLonge: () => tem('KeyZ') || pa(7) || E.mouse.roda > 0,
  painel: () => tem('Tab') || tem('KeyI') || pa(8),
  mapa: () => tem('KeyM'),
  pausa: () => tem('Escape') || tem('KeyP') || pa(9),
  // menus e conversas
  ok: () => tem('Enter') || tem('KeyE') || tem('Space') || pa(0) || pa(3),
  volta: () => tem('Escape') || tem('Backspace') || tem('Tab') || tem('KeyI') || tem('KeyM') || pa(1) || pa(9) || pa(8),
  cima: () => tem('ArrowUp') || tem('KeyW') || pa(12),
  baixo: () => tem('ArrowDown') || tem('KeyS') || pa(13),
  esq: () => tem('ArrowLeft') || tem('KeyA') || pa(14),
  dir: () => tem('ArrowRight') || tem('KeyD') || pa(15),
  qualquer: () => E.apertou.size > 0 || E.pad.aperta.size > 0,
};
// no menu do personagem: abas com Q e E (ou LB e RB); pegar e soltar com Enter, Espaço ou A; usar com U ou X;
// largar no chão com G ou Y; girar o item com R ou RT; fechar com Tab, I, Esc ou B
export const AP = {
  abaAnt: () => tem('KeyQ') || pa(4),
  abaProx: () => tem('KeyE') || pa(5),
  pega: () => tem('Enter') || tem('Space') || pa(0),
  usa: () => tem('KeyU') || pa(2),
  larga: () => tem('KeyG') || pa(3),
  gira: () => tem('KeyR') || pa(7),
  organiza: () => tem('KeyO') || pa(6),
  quem: () => tem('KeyC') || pa(10),
  fecha: () => tem('Escape') || tem('Tab') || tem('KeyI') || pa(1) || pa(8) || pa(9),
  zoomMais: () => tem('Equal') || tem('NumpadAdd') || pa(7),
  zoomMenos: () => tem('Minus') || tem('NumpadSubtract') || pa(6),
};

// rótulo do botão de cada ação, no teclado ou no controle
const ROT = {
  usar: ['E', 'Y'], golpe: ['J', 'A'], forte: ['K', 'X'], ok: ['E', 'A'], volta: ['Esc', 'B'], bloqueia: ['L', 'RB'],
  pausa: ['Esc', 'Start'], rola: ['Espaço', 'B'], trava: ['Q', 'R3'], painel: ['Tab', 'Select'],
};
export const rotulo = acao => ROT[acao][E.usaPad ? 1 : 0];
