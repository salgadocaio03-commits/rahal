// Rahal: entrada (teclado, mouse e controle de Xbox pela Gamepad API), lida uma vez por passo de lógica.
// Mapa padrão do controle (documento de design §9): analógico esquerdo anda; A golpe; X golpe forte; B esquiva
// (toque) ou correr (segurar); RB bloquear; LB agachar; Y interagir/falar; analógico direito mira (cima = cabeça,
// baixo = pernas); gatilhos trocam o zoom; Start pausa; Select mochila; R3 ficha do corpo.
// Mouse: botão esquerdo golpe, direito bloquear.

const keys = new Set(), kpress = new Set();
let wheel = 0, mouseL = false, mouseR = false, mouseLp = false;
let bHeld = 0, bWas = false; // B: toque = esquiva, segurar = correr
const TAP = .2;
export const I = {
  mx: 0, my: 0,             // movimento (-1..1)
  rx: 0, ry: 0,             // analógico direito
  aim: 0,                   // mira do golpe: -1 cabeça, 0 tronco, 1 pernas
  device: 'kb',             // último aparelho usado: 'kb' ou 'pad'
  down: {}, pressed: {},    // ações seguradas e apertadas neste passo
  nav: { up: 0, down: 0, left: 0, right: 0 }, // pulsos de navegação de menu (com repetição)
  padConnected: false,
};
const KB = {
  run: ['ShiftLeft', 'ShiftRight'], crouch: ['ControlLeft', 'ControlRight', 'KeyC'], interact: ['KeyE'],
  attack: ['KeyJ'], heavy: ['KeyK'], block: ['KeyL'], dodge: ['Space'], aimHigh: ['KeyQ'],
  zoomIn: ['Equal', 'NumpadAdd', 'KeyX'], zoomOut: ['Minus', 'NumpadSubtract', 'KeyZ'], map: ['KeyM'],
  pause: ['Escape', 'KeyP'], bag: ['Tab', 'KeyI'], sheet: ['KeyF'],
  ok: ['Enter', 'NumpadEnter', 'Space', 'KeyE'], back: ['Escape', 'Backspace'],
  use: ['KeyU', 'KeyR'], drop: ['KeyG'], // só na mochila: usar/equipar (ou comprar/vender) e largar no chão
};
// índices do controle padrão
const PAD = { a: 0, b: 1, x: 2, y: 3, lb: 4, rb: 5, lt: 6, rt: 7, select: 8, start: 9, ls: 10, rs: 11, up: 12, down: 13, left: 14, right: 15 };
const PADMAP = {
  run: [], crouch: ['lb'], interact: ['y'], attack: ['a'], heavy: ['x'], block: ['rb'], dodge: [], aimHigh: [],
  zoomIn: ['lt'], zoomOut: ['rt'], map: [], pause: ['start'], bag: ['select'], sheet: ['rs'],
  ok: ['a'], back: ['b'], use: ['x'], drop: ['y'],
};
export const ACTIONS = Object.keys(KB);
let padPrev = {};
const navT = { up: 0, down: 0, left: 0, right: 0 }, navHeld = { up: false, down: false, left: false, right: false };

const block = new Set(['Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Tab']);
export function initInput(target) {
  addEventListener('keydown', e => {
    if (e.target && (e.target.tagName === 'TEXTAREA' || e.target.tagName === 'INPUT')) return;
    if (block.has(e.code)) e.preventDefault();
    I.device = 'kb';
    if (!e.repeat) kpress.add(e.code);
    keys.add(e.code);
  });
  addEventListener('keyup', e => keys.delete(e.code));
  addEventListener('blur', () => { keys.clear(); mouseL = mouseR = false; });
  target.addEventListener('mousedown', e => { if (!e.target || e.target.tagName !== 'CANVAS') return; if (e.button === 0) { mouseL = true; mouseLp = true; } if (e.button === 2) mouseR = true; I.device = 'kb'; });
  addEventListener('mouseup', e => { if (e.button === 0) mouseL = false; if (e.button === 2) mouseR = false; });
  target.addEventListener('contextmenu', e => e.preventDefault());
  target.addEventListener('wheel', e => { wheel += Math.sign(e.deltaY); e.preventDefault(); }, { passive: false });
  addEventListener('gamepadconnected', () => { I.padConnected = true; });
}
function getPad() {
  const ps = navigator.getGamepads ? navigator.getGamepads() : [];
  for (const p of ps) if (p && p.connected) return p;
  return null;
}
let rumbleOk = true;
export function vibrate(ms, strong) {
  const p = getPad(); if (!p || !rumbleOk) return;
  const a = p.vibrationActuator; if (!a || !a.playEffect) return;
  a.playEffect('dual-rumble', { duration: ms, strongMagnitude: strong || .5, weakMagnitude: .4 }).catch(() => { rumbleOk = false; });
}

// chamada uma vez por passo de lógica (dt em segundos)
export function pollInput(dt) {
  const pad = getPad();
  I.padConnected = !!pad;
  const pb = {};
  if (pad) for (const [n, i] of Object.entries(PAD)) { const b = pad.buttons[i]; pb[n] = !!(b && (b.pressed || b.value > .5)); }
  let mx = (keys.has('KeyD') || keys.has('ArrowRight') ? 1 : 0) - (keys.has('KeyA') || keys.has('ArrowLeft') ? 1 : 0);
  let my = (keys.has('KeyS') || keys.has('ArrowDown') ? 1 : 0) - (keys.has('KeyW') || keys.has('ArrowUp') ? 1 : 0);
  I.rx = 0; I.ry = 0;
  if (pad) {
    const ax = pad.axes[0] || 0, ay = pad.axes[1] || 0;
    if (Math.hypot(ax, ay) > .22) { mx = ax; my = ay; I.device = 'pad'; }
    if (pb.up) my = -1; if (pb.down) my = 1; if (pb.left) mx = -1; if (pb.right) mx = 1;
    const rx = pad.axes[2] || 0, ry = pad.axes[3] || 0; if (Math.hypot(rx, ry) > .35) { I.rx = rx; I.ry = ry; }
    for (const k in pb) if (pb[k] && !padPrev[k]) I.device = 'pad';
  }
  const m = Math.hypot(mx, my); if (m > 1) { mx /= m; my /= m; }
  I.mx = mx; I.my = my;
  for (const a of ACTIONS) {
    const kd = KB[a].some(c => keys.has(c)), kp = KB[a].some(c => kpress.has(c));
    const pd = pad ? PADMAP[a].some(b => pb[b]) : false, pp = pad ? PADMAP[a].some(b => pb[b] && !padPrev[b]) : false;
    I.down[a] = kd || pd; I.pressed[a] = kp || pp;
  }
  // B do controle: segurar mais que um toque corre; soltar rápido esquiva
  const bNow = !!pb.b;
  if (bNow) bHeld += dt;
  if (bNow && bHeld > TAP) I.down.run = true;
  if (!bNow && bWas && bHeld <= TAP) I.pressed.dodge = true;
  if (!bNow) bHeld = 0; bWas = bNow;
  // mouse
  if (mouseLp) I.pressed.attack = true; if (mouseL) I.down.attack = true; if (mouseR) I.down.block = true; mouseLp = false;
  // mira: analógico direito para cima = cabeça, para baixo = pernas; Q no teclado = cabeça
  I.aim = I.ry < -.5 ? -1 : I.ry > .5 ? 1 : I.down.aimHigh ? -1 : 0;
  if (wheel < 0) I.pressed.zoomIn = true; if (wheel > 0) I.pressed.zoomOut = true; wheel = 0;
  // navegação de menu com repetição (setas, WASD, direcional e analógico)
  const dirs = { up: my < -.5, down: my > .5, left: mx < -.5, right: mx > .5 };
  for (const d of ['up', 'down', 'left', 'right']) {
    I.nav[d] = 0;
    if (dirs[d]) {
      if (!navHeld[d]) { navHeld[d] = true; I.nav[d] = 1; navT[d] = .36; }
      else { navT[d] -= dt; if (navT[d] <= 0) { I.nav[d] = 1; navT[d] = .11; } }
    } else navHeld[d] = false;
  }
  kpress.clear();
  padPrev = pb;
}
// rótulo do botão para as dicas (muda entre teclado e controle)
const LABEL = {
  kb: { interact: 'E', run: 'Shift', crouch: 'Ctrl', zoom: 'Roda do mouse', map: 'M', pause: 'Esc', ok: 'Enter', back: 'Esc', attack: 'J', heavy: 'K', block: 'L', dodge: 'Espaço', sheet: 'F', bag: 'Tab', use: 'U', drop: 'G', move: 'Enter' },
  pad: { interact: 'Y', run: 'B', crouch: 'LB', zoom: 'LT / RT', map: 'RT no zoom longe', pause: 'Start', ok: 'A', back: 'B', attack: 'A', heavy: 'X', block: 'RB', dodge: 'B', sheet: 'R3', bag: 'Select', use: 'X', drop: 'Y', move: 'A' },
};
export const btn = a => LABEL[I.device][a] || a;
// testes: apertar teclas sem teclado de verdade
export function _devKey(code, down) { if (down) { kpress.add(code); keys.add(code); } else keys.delete(code); }
