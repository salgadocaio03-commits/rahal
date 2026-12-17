// Rahal: mini teste no deserto. Experimento fora do jogo, com a arte feita no Blender.
// Objetivo: juntar cinco sucatas nos montes e levar até a Zuleica, no ônibus do Posto 7, sem morrer de sede.
// Controle de Xbox, teclado e mouse. Nenhum número na tela (só o contador de fps opcional, F3).

const $ = id => document.getElementById(id);
const DEV = location.hash.includes('dev');

// ---------- arte ----------
async function carrega(src) { const i = new Image(); i.src = src; await i.decode(); return i; }
const [infoP, cen] = await Promise.all([
  fetch('../sprite-detalhado/folha.json').then(r => r.json()),
  fetch('arte/cenario.json').then(r => r.json()),
]);
const IMG = {};
await Promise.all([
  carrega('../sprite-detalhado/folha.png').then(i => (IMG.andarilho = i)),
  carrega('arte/zuleica.png').then(i => (IMG.zuleica = i)),
  ...Object.keys(cen.pecas).map(n => carrega('arte/' + n + '.png').then(i => (IMG[n] = i))),
]);
const [FW, FH] = infoP.quadro, [POX, POY] = infoP.pes, NPASSO = infoP.colunas.length - 1;
const AREIA = cen.areia.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
const SAL = cen.sal.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));

// ---------- sorteio com semente (o mundo é sempre igual) ----------
let semente = 20261217;
const sorte = () => ((semente = (semente * 16807) % 2147483647) / 2147483647);
const entre = (a, b) => a + sorte() * (b - a);

// ---------- o mundo ----------
const MW = 3200, MH = 2200;
const POCO = { x: 900, y: 1250 };
const ONIBUS = { x: 2300, y: 820 };
const TRILHA = [[900, 1300], [1300, 1180], [1750, 1020], [2150, 925], [2330, 905]];
const coisas = [];   // tudo que é desenhado em pé e ordenado por y
function poe(nome, x, y, extra = {}) {
  const p = cen.pecas[nome];
  const c = { tipo: 'peca', nome, x, y, img: IMG[nome], ox: p.pe[0], oy: p.pe[1], raio: p.raio, ...extra };
  coisas.push(c);
  return c;
}
const longe = (x, y, d) => coisas.every(c => Math.hypot(c.x - x, c.y - y) > d + (c.raio || 30)) &&
  Math.hypot(x - POCO.x, y - POCO.y) > 260 && (Math.abs(x - ONIBUS.x) > 420 || Math.abs(y - ONIBUS.y) > 260) &&
  TRILHA.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 120);

poe('onibus', ONIBUS.x, ONIBUS.y, { caixas: [[-236, -38, 472, 70], [-92, 34, 160, 34]] });
poe('poco', POCO.x, POCO.y, { usa: 'poco', alcance: 120 });
poe('barril', 1035, 1290); poe('caixote', 760, 1300);
poe('barril', 2590, 905); poe('barril', 2635, 868); poe('caixote', 2095, 905); poe('caixote', 2050, 870);
const MONTES = [[520, 620], [1550, 430], [2950, 1350], [1800, 1760], [450, 1850], [2700, 1980], [1250, 1620]]
  .map(([x, y], i) => poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: i, vazio: false, brilho: sorte() * 3 }));
for (const [x, y] of [[300, 320], [1200, 820], [2050, 1380], [2850, 480], [700, 2060], [3000, 2060]]) poe('pedra_grande', x, y);
for (let i = 0, t = 0; i < 18 && t < 900; t++) { const x = entre(80, MW - 80), y = entre(200, MH - 40); if (longe(x, y, 90)) { poe('pedra_pequena', x, y); i++; } }
for (let i = 0, t = 0; i < 14 && t < 900; t++) { const x = entre(80, MW - 80), y = entre(200, MH - 40); if (longe(x, y, 110)) { poe('arbusto', x, y); i++; } }
const SAIS = [];
for (let i = 0, t = 0; i < 10 && t < 900; t++) { const x = entre(100, MW - 100), y = entre(220, MH - 60); if (longe(x, y, 80)) { SAIS.push({ x, y }); i++; } }
for (const s of SAIS) poe('sal', s.x, s.y, { chao: true });

// ---------- chão de areia pixel a pixel, com os mesmos tons do Blender ----------
const chao = document.createElement('canvas'); chao.width = MW; chao.height = MH;
(function pintaChao() {
  const g = chao.getContext('2d'), im = g.createImageData(MW, MH), d = im.data;
  const G = 64, gw = Math.ceil(MW / G) + 2, gh = Math.ceil(MH / G) + 2;
  const grade = (n) => { const a = new Float32Array(gw * gh); for (let i = 0; i < a.length; i++) a[i] = sorte(); return a; };
  const g1 = grade(), g2 = grade();
  const ruido = (a, x, y, esc) => {
    const fx = x / esc, fy = y / esc, ix = Math.floor(fx), iy = Math.floor(fy), tx = fx - ix, ty = fy - iy;
    const sx = tx * tx * (3 - 2 * tx), sy = ty * ty * (3 - 2 * ty);
    const i0 = (iy % (gh - 1)) * gw + (ix % (gw - 1));
    const v00 = a[i0], v10 = a[i0 + 1], v01 = a[i0 + gw], v11 = a[i0 + gw + 1];
    return (v00 + (v10 - v00) * sx) + ((v01 + (v11 - v01) * sx) - (v00 + (v10 - v00) * sx)) * sy;
  };
  // distância até a trilha
  const naTrilha = (x, y) => {
    let m = 1e9;
    for (let i = 0; i < TRILHA.length - 1; i++) {
      const [ax, ay] = TRILHA[i], [bx, by] = TRILHA[i + 1], dx = bx - ax, dy = by - ay;
      const t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)));
      m = Math.min(m, Math.hypot(x - ax - dx * t, y - ay - dy * t));
    }
    return m;
  };
  // tons do chão: os da areia do Blender, mais tons do meio para o chão ficar calmo atrás das peças
  const mist = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const T = [mist(AREIA[1], AREIA[2], 0.35), mist(AREIA[1], AREIA[2], 0.72), mist(AREIA[1], AREIA[2], 0.86), AREIA[2], mist(AREIA[2], AREIA[3], 0.4), mist(AREIA[2], AREIA[3], 0.7)];
  // distância até a trilha, numa grade de 8 em 8 pixels
  const TG = 8, tw = Math.ceil(MW / TG) + 1, th = Math.ceil(MH / TG) + 1, dt = new Float32Array(tw * th);
  for (let y = 0; y < th; y++) for (let x = 0; x < tw; x++) dt[y * tw + x] = naTrilha(x * TG, y * TG);
  for (let y = 0; y < MH; y++) {
    for (let x = 0; x < MW; x++) {
      const duna = ruido(g1, x, y * 1.7, 340) * 0.75 + ruido(g2, x, y * 1.5, 110) * 0.25;
      let tom = duna < 0.33 ? 2 : duna < 0.6 ? 3 : 4;
      // marcas finas de vento na areia, que seguem a forma das dunas
      const onda = Math.sin(x * 0.035 + y * 0.1 + duna * 18);
      if (onda > 0.985) tom = Math.max(1, tom - 1);
      else if (onda > 0.955 && onda < 0.97) tom = Math.min(5, tom + 1);
      const r = sorte();
      if (r < 0.012) tom = Math.min(5, tom + 1); else if (r < 0.02) tom = Math.max(1, tom - 1);
      // trilha batida: areia um pouco mais escura e lisa
      const tr = dt[(y >> 3) * tw + (x >> 3)], borda = 44 + ruido(g2, x, y, 30) * 18;
      if (tr < borda) tom = r < 0.06 ? 1 : 2;
      if (r > 0.9994) tom = 0;              // pedrinha escura
      const c = T[tom], i = (y * MW + x) * 4;
      d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
    }
  }
  g.putImageData(im, 0, 0);
  // pegadas velhas na trilha
  g.fillStyle = `rgb(${mist(AREIA[1], AREIA[2], 0.45).join(',')})`;
  for (let i = 0; i < TRILHA.length - 1; i++) {
    const [ax, ay] = TRILHA[i], [bx, by] = TRILHA[i + 1], n = Math.hypot(bx - ax, by - ay) / 26;
    for (let k = 0; k < n; k++) {
      const t = k / n, px = ax + (bx - ax) * t, py = ay + (by - ay) * t + (k % 2 ? 7 : -7);
      g.fillRect(Math.round(px), Math.round(py), 5, 3);
    }
  }
  // crostas de sal no chão
  g.fillStyle = `rgb(${SAL[1].join(',')})`;
  for (const s of SAIS) for (let k = 0; k < 60; k++) {
    const a = sorte() * 6.28, dd = sorte() * 60;
    g.fillRect(Math.round(s.x + Math.cos(a) * dd), Math.round(s.y + Math.sin(a) * dd * 0.5), 2 + (sorte() * 3 | 0), 1 + (sorte() * 2 | 0));
  }
})();

// ---------- tela ----------
const cv = $('tela'), g = cv.getContext('2d');
let VW = 960, VH = 540, ESC = 2;
function ajusta() {
  ESC = Math.max(1, Math.floor(Math.min(innerWidth / 900, innerHeight / 500)));
  VW = Math.floor(innerWidth / ESC); VH = Math.floor(innerHeight / ESC);
  cv.width = VW; cv.height = VH;
  cv.style.width = VW * ESC + 'px'; cv.style.height = VH * ESC + 'px';
  $('palco').style.width = VW * ESC + 'px'; $('palco').style.height = VH * ESC + 'px';
  g.imageSmoothingEnabled = false;
}
addEventListener('resize', ajusta); ajusta();

// ---------- entrada: teclado, mouse e controle ----------
const teclas = new Set(), apertou = new Set();
let usaPad = false;
addEventListener('keydown', e => {
  if (!teclas.has(e.code)) apertou.add(e.code);
  teclas.add(e.code); usaPad = false;
  if (e.code.startsWith('Arrow') || e.code === 'Space' || e.code === 'Tab') e.preventDefault();
  somLiga();
});
addEventListener('keyup', e => teclas.delete(e.code));
addEventListener('blur', () => teclas.clear());
let clique = null;
cv.addEventListener('mousedown', e => {
  const r = cv.getBoundingClientRect();
  clique = { x: (e.clientX - r.left) / ESC + cam.x, y: (e.clientY - r.top) / ESC + cam.y };
  usaPad = false; somLiga();
});
addEventListener('mousedown', () => { apertou.add('Mouse'); somLiga(); });
const padAntes = [];
const pad = { x: 0, y: 0, corre: false, aperta: new Set() };
function lePad() {
  pad.x = 0; pad.y = 0; pad.corre = false; pad.aperta.clear();
  for (const p of navigator.getGamepads ? navigator.getGamepads() : []) {
    if (!p) continue;
    const ax = p.axes[0] || 0, ay = p.axes[1] || 0;
    if (Math.hypot(ax, ay) > 0.22) { pad.x += ax; pad.y += ay; usaPad = true; }
    p.buttons.forEach((b, i) => {
      if (b.pressed && !padAntes[i]) { pad.aperta.add(i); usaPad = true; somLiga(); }
      padAntes[i] = b.pressed;
    });
    const b = i => p.buttons[i] && p.buttons[i].pressed;
    if (b(14)) pad.x -= 1; if (b(15)) pad.x += 1; if (b(12)) pad.y -= 1; if (b(13)) pad.y += 1;
    if (b(1)) pad.corre = true;
  }
}
const acao = {   // o que cada comando aperta, no teclado e no controle (A=0 B=1 X=2 Y=3 Start=9)
  usar: () => apertou.has('KeyE') || apertou.has('Enter') || apertou.has('Space') || pad.aperta.has(3) || pad.aperta.has(0),
  voltar: () => apertou.has('Escape') || apertou.has('Backspace') || pad.aperta.has(1),
  pausa: () => apertou.has('Escape') || apertou.has('KeyP') || pad.aperta.has(9),
  cima: () => apertou.has('ArrowUp') || apertou.has('KeyW') || pad.aperta.has(12),
  baixo: () => apertou.has('ArrowDown') || apertou.has('KeyS') || pad.aperta.has(13),
};
// troca a letra do botão só quando muda o aparelho usado (teclado ou controle)
function botao(id, letraPad) {
  const el = $(id), pad = usaPad, letra = pad ? letraPad : 'E';
  if (el.textContent !== letra || el.classList.contains('pad') !== pad) { el.textContent = letra; el.classList.toggle('pad', pad); }
}

// ---------- som feito na hora ----------
let AC = null, vento = null;
function somLiga() {
  if (AC) return;
  try { AC = new AudioContext(); } catch (e) { return; }
  const n = AC.sampleRate * 2, buf = AC.createBuffer(1, n, AC.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
  AC.ruido = buf;
  const src = AC.createBufferSource(); src.buffer = buf; src.loop = true;
  const f = AC.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 420; f.Q.value = 0.6;
  vento = AC.createGain(); vento.gain.value = 0.05;
  src.connect(f).connect(vento).connect(AC.destination); src.start();
  AC.filtroVento = f;
}
function chiado(dur, freq, vol, tipo = 'lowpass') {
  if (!AC) return;
  const s = AC.createBufferSource(); s.buffer = AC.ruido;
  const f = AC.createBiquadFilter(); f.type = tipo; f.frequency.value = freq;
  const v = AC.createGain(), t = AC.currentTime;
  v.gain.setValueAtTime(vol, t); v.gain.exponentialRampToValueAtTime(0.001, t + dur);
  s.connect(f).connect(v).connect(AC.destination); s.start(t, Math.random()); s.stop(t + dur);
}
function tom(freq, dur, vol, tipo = 'triangle', atraso = 0) {
  if (!AC) return;
  const o = AC.createOscillator(), v = AC.createGain(), t = AC.currentTime + atraso;
  o.type = tipo; o.frequency.setValueAtTime(freq, t);
  v.gain.setValueAtTime(0, t); v.gain.linearRampToValueAtTime(vol, t + 0.01); v.gain.exponentialRampToValueAtTime(0.001, t + dur);
  o.connect(v).connect(AC.destination); o.start(t); o.stop(t + dur);
}
const som = {
  passo: () => chiado(0.09, 700 + Math.random() * 300, 0.16),
  cata: () => chiado(0.07, 2400, 0.06, 'bandpass'),
  achou: () => { tom(660, 0.15, 0.12); tom(990, 0.25, 0.1, 'triangle', 0.09); },
  bebe: () => { for (let i = 0; i < 5; i++) tom(300 + Math.random() * 200, 0.08, 0.08, 'sine', i * 0.11); },
  fala: () => tom(220 + Math.random() * 60, 0.05, 0.05, 'square'),
  menu: () => tom(520, 0.05, 0.05, 'square'),
  desmaio: () => { tom(180, 1.2, 0.1, 'sine'); tom(120, 1.6, 0.08, 'sine', 0.3); },
  vitoria: () => [523, 659, 784, 1046].forEach((f, i) => tom(f, 0.4, 0.09, 'triangle', i * 0.12)),
};

// ---------- jogador, Zuleica e estado ----------
const eu = { x: POCO.x + 40, y: POCO.y + 150, dir: 4, ph: 0, sede: 1, sucata: 0, alvo: null, quer: null, cata: null, ultimoPasso: -1 };
const zuleica = { tipo: 'zuleica', x: ONIBUS.x + 150, y: ONIBUS.y + 104, dir: 0, raio: 18, usa: 'zuleica', alcance: 120 };
coisas.push(zuleica);
const G = { modo: 'inicio', t: 0, cantil: false, avisou: false, fala: null, menu: null, poeira: [], areiaVento: [], brilhos: [], fps: false };
const cam = { x: eu.x - VW / 2, y: eu.y - VH / 2 };
for (let i = 0; i < 46; i++) G.areiaVento.push({ x: sorte() * 2000, y: sorte() * 1200, v: entre(90, 190), c: entre(6, 16) });

function aviso(txt, dur = 3) {
  $('aviso').textContent = txt; $('aviso').classList.add('on');
  clearTimeout(aviso.t); aviso.t = setTimeout(() => $('aviso').classList.remove('on'), dur * 1000);
}

// ---------- colisão ----------
function empurra(p) {
  const R = 16;
  for (const c of coisas) {
    if (c.chao) continue;
    if (c.caixas) {
      for (const [bx, by, bw, bh] of c.caixas) {
        const x0 = c.x + bx - R, x1 = c.x + bx + bw + R, y0 = c.y + by - R * 0.6, y1 = c.y + by + bh + R * 0.6;
        if (p.x > x0 && p.x < x1 && p.y > y0 && p.y < y1) {
          const m = [p.x - x0, x1 - p.x, p.y - y0, y1 - p.y], k = m.indexOf(Math.min(...m));
          if (k === 0) p.x = x0; else if (k === 1) p.x = x1; else if (k === 2) p.y = y0; else p.y = y1;
        }
      }
    } else if (c.raio) {
      const rx = c.raio + R, ry = (c.raio + R) * 0.55, dx = (p.x - c.x) / rx, dy = (p.y - c.y) / ry, d = Math.hypot(dx, dy);
      if (d < 1 && d > 0.0001) { p.x = c.x + dx / d * rx; p.y = c.y + dy / d * ry; }
    }
  }
  p.x = Math.max(40, Math.min(MW - 40, p.x)); p.y = Math.max(POY - 10, Math.min(MH - 12, p.y));
}

// ---------- o que dá para fazer por perto ----------
function pertoDe() {
  let melhor = null, md = 1e9;
  for (const c of coisas) {
    if (!c.usa || (c.usa === 'sucata' && c.vazio)) continue;
    const d = Math.hypot(c.x - eu.x, (c.y - eu.y) * 1.6);
    if (d < c.alcance && d < md) { md = d; melhor = c; }
  }
  return melhor;
}
const ACHADOS = ['um pedaço de cobre', 'uma engrenagem torta', 'uma chapa boa', 'um cano de metal', 'um parafuso grosso', 'um pedaço de fio'];
function usa(c) {
  if (c.usa === 'poco') {
    eu.sede = 1; G.avisou = false; som.bebe();
    aviso('Você bebe até a garganta parar de arder.');
  } else if (c.usa === 'sucata') {
    if (eu.sucata >= 5) { aviso('A mochila já está pesada. Leve para a Zuleica.'); return; }
    eu.cata = { c, t: 0 };
  } else if (c.usa === 'zuleica') {
    zuleica.dir = direcao(eu.x - zuleica.x, eu.y - zuleica.y);
    if (G.cantil) abreFala('Zuleica', ['Cuida bem desse cantil. No deserto, ele vale mais que você.']);
    else if (eu.sucata >= 5) abreFala('Zuleica', ['Cinco pedaços. Conta certa.', 'Toma o cantil. Agora você leva água junto e não morre no caminho.'], venceu);
    else if (eu.sucata > 0) abreFala('Zuleica', ['Ainda é pouco. Cinco pedaços e o cantil é seu.', 'Os montes de ferro velho brilham de longe quando o sol bate.']);
    else abreFala('Zuleica', ['Água do poço é de graça. O resto se paga.', 'Me traz cinco pedaços de sucata e eu te dou um cantil. Tem monte de ferro velho espalhado pelas dunas.']);
  }
}
function abreFala(quem, linhas, depois) {
  G.fala = { quem, linhas, i: 0, depois, letras: 0 };
  $('falaQuem').textContent = quem; $('fala').classList.add('on'); $('dica').classList.remove('on');
  eu.alvo = null; eu.quer = null;
}
function falaPasso(dt) {
  const f = G.fala, linha = f.linhas[f.i];
  const antes = Math.floor(f.letras); f.letras = Math.min(linha.length, f.letras + dt * 48);
  if (Math.floor(f.letras) !== antes && Math.floor(f.letras) % 3 === 0) som.fala();
  $('falaTexto').textContent = linha.slice(0, Math.floor(f.letras));
  botao('falaBotao', 'A');
  if (acao.usar() || apertou.has('Mouse')) {
    if (f.letras < linha.length) f.letras = linha.length;
    else if (++f.i >= f.linhas.length) { $('fala').classList.remove('on'); G.fala = null; if (f.depois) f.depois(); }
    else f.letras = 0;
  }
}
function venceu() {
  G.cantil = true; eu.sucata = 0; som.vitoria();
  abreMenu('fim', [['Continuar andando', () => fechaMenu()], ['Jogar de novo', () => location.reload()]]);
}

// ---------- menus (pausa e fim) no controle, teclado e mouse ----------
function abreMenu(qual, opcoes) {
  G.menu = { qual, opcoes, sel: 0, espera: qual === 'fim' ? 0.7 : 0 };   // a tela final ignora botões por um instante
  const caixa = $(qual === 'fim' ? 'fimOpcoes' : 'menuOpcoes');
  caixa.innerHTML = '';
  opcoes.forEach(([txt, f], i) => {
    const b = document.createElement('button'); b.textContent = txt;
    b.onmouseenter = () => { G.menu.sel = i; marcaMenu(); };
    b.onclick = () => { som.menu(); f(); };
    caixa.appendChild(b);
  });
  $(qual).classList.add('on'); marcaMenu();
}
function marcaMenu() { const c = $(G.menu.qual === 'fim' ? 'fimOpcoes' : 'menuOpcoes'); c.querySelectorAll('button').forEach((b, i) => b.classList.toggle('sel', i === G.menu.sel)); }
function fechaMenu() { $(G.menu.qual).classList.remove('on'); G.menu = null; }
function menuPasso(dt) {
  const m = G.menu;
  if (m.espera > 0) { m.espera -= dt; return; }
  if (acao.cima()) { m.sel = (m.sel + m.opcoes.length - 1) % m.opcoes.length; marcaMenu(); som.menu(); }
  if (acao.baixo()) { m.sel = (m.sel + 1) % m.opcoes.length; marcaMenu(); som.menu(); }
  if (acao.usar()) { som.menu(); m.opcoes[m.sel][1](); return; }
  if (m.qual === 'menu' && (acao.voltar() || pad.aperta.has(9))) fechaMenu();
}
const CONTROLES = '<table id="controles"><tr><th></th><th>Teclado e mouse</th><th>Controle</th></tr>' +
  '<tr><td>Andar</td><td>WASD, setas ou clique</td><td>Analógico ou direcional</td></tr>' +
  '<tr><td>Correr</td><td>Shift</td><td>B (segurar)</td></tr>' +
  '<tr><td>Usar, catar, falar</td><td>E ou clique</td><td>Y ou A</td></tr>' +
  '<tr><td>Pausa</td><td>Esc</td><td>Start</td></tr>' +
  '<tr><td>Contador de fps</td><td>F3</td><td></td></tr></table>';
function abrePausa() {
  abreMenu('menu', [
    ['Continuar', () => fechaMenu()],
    ['Controles', () => { fechaMenu(); abreMenu('menu', [['Voltar', () => { fechaMenu(); abrePausa(); }]]); $('menuOpcoes').insertAdjacentHTML('afterbegin', CONTROLES); }],
    ['Recomeçar', () => location.reload()],
  ]);
}

// ---------- direção pelo movimento: 0 = baixo, 1 = baixo-direita ... 7 = baixo-esquerda ----------
const direcao = (dx, dy) => ((Math.round(Math.atan2(dx, dy * 1.6) / (Math.PI / 4)) % 8) + 8) % 8;

// ---------- passo do jogo (1/60 s) ----------
function passo(dt) {
  G.t += dt;
  lePad();
  if (G.modo === 'inicio') {
    if (apertou.size || pad.aperta.size) { G.modo = 'jogo'; $('inicio').classList.remove('on'); aviso('Junte sucata nos montes e leve até a Zuleica, no ônibus.', 4.5); }
    return;
  }
  if (apertou.has('F3')) { G.fps = !G.fps; $('fps').classList.toggle('on', G.fps); }
  if (G.menu) { menuPasso(dt); return; }
  if (G.fala) { falaPasso(dt); return; }
  if (G.desmaio) {
    G.desmaio -= dt;
    if (G.desmaio < 1.3 && !G.acordou) { G.acordou = true; eu.x = POCO.x + 40; eu.y = POCO.y + 150; eu.sede = 1; eu.dir = 4; cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2; $('escuro').classList.remove('on'); aviso('Alguém te arrastou até o poço. Você acorda com a boca molhada.', 4.5); }
    if (G.desmaio <= 0) G.desmaio = 0;
    return;
  }
  if (acao.pausa()) { abrePausa(); return; }

  // movimento
  let mx = 0, my = 0, corre = teclas.has('ShiftLeft') || teclas.has('ShiftRight') || pad.corre;
  if (teclas.has('KeyA') || teclas.has('ArrowLeft')) mx -= 1;
  if (teclas.has('KeyD') || teclas.has('ArrowRight')) mx += 1;
  if (teclas.has('KeyW') || teclas.has('ArrowUp')) my -= 1;
  if (teclas.has('KeyS') || teclas.has('ArrowDown')) my += 1;
  mx += pad.x; my += pad.y;
  if (clique) {
    const alvo = coisas.find(c => c.usa && !(c.usa === 'sucata' && c.vazio) && Math.hypot(c.x - clique.x, (c.y - clique.y) * 1.4) < 70);
    eu.alvo = { x: clique.x, y: clique.y }; eu.quer = alvo || null; clique = null; eu.cata = null;
  }
  if (mx || my) { eu.alvo = null; eu.quer = null; }
  else if (eu.alvo) {
    const dx = eu.alvo.x - eu.x, dy = eu.alvo.y - eu.y, d = Math.hypot(dx, dy);
    if (eu.quer && Math.hypot(eu.quer.x - eu.x, (eu.quer.y - eu.y) * 1.6) < eu.quer.alcance * 0.8) { const q = eu.quer; eu.alvo = null; eu.quer = null; usa(q); }
    else if (d < 3) eu.alvo = null;
    else { mx = dx / d; my = dy / d; }
  }
  const forca = Math.min(1, Math.hypot(mx, my));
  if (forca > 0.05) {
    eu.cata = null;
    const vel = (corre ? 150 : 82) * forca, n = Math.hypot(mx, my), ax = eu.x, ay = eu.y;
    eu.x += mx / n * vel * dt; eu.y += my / n * vel * 0.78 * dt;
    empurra(eu);
    if (Math.hypot(eu.x - ax, eu.y - ay) < vel * dt * 0.2 && eu.alvo) eu.alvo = null;   // travou em algo
    eu.dir = direcao(mx, my);
    eu.ph += dt * (corre ? 15 : 9.5) * Math.max(0.5, forca);
    const col = Math.floor(eu.ph) % NPASSO;
    if (col !== eu.ultimoPasso && (col === 0 || col === 4)) {   // o pé bate no chão
      som.passo();
      for (let i = 0; i < (corre ? 6 : 3); i++) G.poeira.push({ x: eu.x + entre(-10, 10), y: eu.y - 2, vx: entre(-30, 30) - mx * 20, vy: entre(-26, -8), t: 0, v: entre(0.45, 0.8), tam: 2 + (sorte() * 3 | 0), c: AREIA[3 + (sorte() < 0.4 ? 1 : 0)] });
    }
    eu.ultimoPasso = col;
    eu.sede -= dt / (corre ? 55 : 130) / (G.cantil ? 2 : 1);
  } else {
    eu.ultimoPasso = -1;
    eu.sede -= dt / 200 / (G.cantil ? 2 : 1);
  }

  // catar sucata
  const perto = pertoDe();
  if (eu.cata) {
    eu.cata.t += dt;
    if (Math.floor(eu.cata.t * 6) !== Math.floor((eu.cata.t - dt) * 6)) { som.cata(); G.poeira.push({ x: eu.cata.c.x + entre(-30, 30), y: eu.cata.c.y - entre(10, 40), vx: entre(-40, 40), vy: entre(-60, -20), t: 0, v: 0.6, tam: 2, c: [120, 70, 40] }); }
    eu.dir = direcao(eu.cata.c.x - eu.x, eu.cata.c.y - eu.y);
    if (eu.cata.t >= 1.5) {
      const c = eu.cata.c; c.vazio = true; eu.cata = null; eu.sucata++; som.achou();
      const achado = ACHADOS[(c.n + eu.sucata) % ACHADOS.length];
      aviso(eu.sucata >= 5 ? `Você acha ${achado}. Já dá para levar à Zuleica.` : `No meio da ferrugem, você acha ${achado}.`);
      for (let i = 0; i < 10; i++) G.brilhos.push({ x: c.x + entre(-30, 30), y: c.y - entre(20, 60), t: 0, v: entre(0.4, 0.8) });
    }
  } else if (perto && acao.usar()) usa(perto);

  // dica do botão
  if (perto && !eu.cata) {
    const txt = perto.usa === 'poco' ? 'Beber água do poço' : perto.usa === 'sucata' ? 'Catar sucata' : 'Falar com a Zuleica';
    if ($('dicaTexto').textContent !== txt) $('dicaTexto').textContent = txt;
    botao('dicaBotao', 'Y');
    $('dica').classList.add('on');
  } else $('dica').classList.remove('on');

  // sede
  if (eu.sede < 0.25 && !G.avisou) { G.avisou = true; aviso('A boca seca. Melhor voltar ao poço.'); }
  if (eu.sede <= 0) { eu.sede = 0; G.desmaio = 4.5; G.acordou = false; eu.cata = null; eu.alvo = null; som.desmaio(); $('escuro').classList.add('on'); aviso('O sol vence. Tudo escurece.', 3); }

  // efeitos
  for (const p of G.poeira) { p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 30 * dt; }
  G.poeira = G.poeira.filter(p => p.t < p.v);
  for (const b of G.brilhos) b.t += dt;
  G.brilhos = G.brilhos.filter(b => b.t < b.v);
  for (const m of MONTES) if (!m.vazio) { m.brilho -= dt; if (m.brilho < 0) { m.brilho = entre(1.5, 4); G.brilhos.push({ x: m.x + entre(-30, 30), y: m.y - entre(20, 50), t: 0, v: 0.5 }); } }
  for (const a of G.areiaVento) { a.x += a.v * dt; a.y += a.v * 0.12 * dt; if (a.x > 2000) { a.x -= 2000; a.y = sorte() * 1200; } if (a.y > 1200) a.y -= 1200; }
  if (vento) vento.gain.value = 0.035 + 0.03 * (0.5 + 0.5 * Math.sin(G.t * 0.4));

  // câmera
  const cx = eu.x - VW / 2, cy = eu.y - 40 - VH / 2;
  cam.x += (cx - cam.x) * Math.min(1, dt * 5); cam.y += (cy - cam.y) * Math.min(1, dt * 5);
  cam.x = Math.max(0, Math.min(MW - VW, cam.x)); cam.y = Math.max(0, Math.min(MH - VH, cam.y));
}

// ---------- desenho ----------
function sombra(x, y, rx, ry) {
  g.fillStyle = 'rgba(96, 52, 30, .26)';
  g.beginPath(); g.ellipse(x + rx * 0.12, y, rx, ry, 0, 0, 6.283); g.fill();
}
function pessoa(img, dir, col, x, y) {
  g.drawImage(img, col * FW, dir * FH, FW, FH, x - POX, y - POY, FW, FH);
}
function desenha() {
  const ox = Math.round(cam.x), oy = Math.round(cam.y);
  g.drawImage(chao, ox, oy, VW, VH, 0, 0, VW, VH);
  g.save(); g.translate(-ox, -oy);
  const visivel = c => c.x > ox - 400 && c.x < ox + VW + 400 && c.y > oy - 60 && c.y < oy + VH + 320;
  // sombras e o que fica rente ao chão
  for (const c of coisas) if (visivel(c)) {
    if (c.chao) g.drawImage(c.img, c.x - c.ox, c.y - c.oy);
    else if (c.tipo === 'peca' && c.nome !== 'onibus') sombra(c.x, c.y - 2, c.img.width * 0.34, c.img.width * 0.09);
  }
  sombra(ONIBUS.x + 10, ONIBUS.y + 6, 270, 46);
  const lista = coisas.filter(c => !c.chao && visivel(c));
  lista.push({ tipo: 'eu', x: eu.x, y: eu.y });
  lista.sort((a, b) => a.y - b.y);
  for (const c of lista) {
    if (c.tipo === 'eu') {
      sombra(eu.x, eu.y - 1, 22, 7);
      const anda = eu.ultimoPasso >= 0;
      pessoa(IMG.andarilho, eu.dir, anda ? 1 + Math.floor(eu.ph) % NPASSO : 0, eu.x, eu.y);
    } else if (c.tipo === 'zuleica') {
      sombra(c.x, c.y - 1, 22, 7);
      if (!G.fala && Math.hypot(eu.x - c.x, eu.y - c.y) < 360) c.dir = direcao(eu.x - c.x, eu.y - c.y);
      pessoa(IMG.zuleica, c.dir, 0, c.x, c.y);
    } else {
      if (c.vazio) { g.globalAlpha = 0.75; g.filter = 'saturate(.5) brightness(.9)'; }
      g.drawImage(c.img, c.x - c.ox, c.y - c.oy);
      g.globalAlpha = 1; g.filter = 'none';
    }
  }
  // poeira dos passos
  for (const p of G.poeira) {
    g.globalAlpha = 1 - p.t / p.v; g.fillStyle = `rgb(${p.c.join(',')})`;
    g.fillRect(Math.round(p.x), Math.round(p.y), p.tam, p.tam);
  }
  g.globalAlpha = 1;
  // brilhos (estrelinhas de pixel) nos montes ainda não catados
  for (const b of G.brilhos) {
    const k = 1 - Math.abs(b.t / b.v * 2 - 1), x = Math.round(b.x), y = Math.round(b.y), n = Math.round(1 + k * 3);
    g.fillStyle = '#fff6d8'; g.fillRect(x, y - n, 1, n * 2 + 1); g.fillRect(x - n, y, n * 2 + 1, 1);
    g.fillStyle = '#ffd860'; g.fillRect(x - 1, y - 1, 3, 3); g.fillStyle = '#ffffff'; g.fillRect(x, y, 1, 1);
  }
  // círculo de progresso ao catar
  if (eu.cata) {
    const c = eu.cata.c, k = eu.cata.t / 1.5, x = c.x, y = c.y - 110;
    g.lineWidth = 4; g.strokeStyle = 'rgba(30, 18, 10, .7)'; g.beginPath(); g.arc(x, y, 13, 0, 6.283); g.stroke();
    g.strokeStyle = '#e2b33a'; g.beginPath(); g.arc(x, y, 13, -1.571, -1.571 + k * 6.283); g.stroke();
  }
  if (DEV) {   // caixas de colisão
    g.strokeStyle = 'rgba(255,0,0,.7)'; g.lineWidth = 1;
    for (const c of coisas) {
      if (c.caixas) for (const [bx, by, bw, bh] of c.caixas) g.strokeRect(c.x + bx, c.y + by, bw, bh);
      else if (c.raio && !c.chao) { g.beginPath(); g.ellipse(c.x, c.y, c.raio, c.raio * 0.55, 0, 0, 6.283); g.stroke(); }
    }
  }
  g.restore();
  // areia levada pelo vento, por cima de tudo
  g.fillStyle = `rgba(${AREIA[4].join(',')}, .45)`;
  for (const a of G.areiaVento) {
    const x = Math.round((a.x - ox * 0.3) % 2000 + 2000) % 2000 - 100, y = Math.round((a.y - oy * 0.3) % 1200 + 1200) % 1200 - 60;
    if (x < VW && y < VH) g.fillRect(x, y, Math.round(a.c), 1);
  }
  hud();
}
// HUD em pixel art: gota com barra de água e os espaços de sucata. Sem números.
function hud() {
  const x = 14, y = 14;
  g.fillStyle = 'rgba(30, 20, 12, .72)'; g.fillRect(x - 6, y - 6, 196, 52);
  g.fillStyle = '#6e4e2e'; g.fillRect(x - 6, y - 6, 196, 2); g.fillRect(x - 6, y + 44, 196, 2);
  // gota
  const gota = ['..#..', '..#..', '.###.', '#####', '##o##', '#####', '.###.'];
  gota.forEach((l, j) => [...l].forEach((ch, i) => { if (ch !== '.') { g.fillStyle = ch === 'o' ? '#bfe6f0' : '#3c8cb0'; g.fillRect(x + i * 2, y + j * 2, 2, 2); } }));
  const pisca = eu.sede < 0.25 && Math.floor(G.t * 4) % 2;
  g.fillStyle = '#1a120b'; g.fillRect(x + 16, y + 3, 160, 10);
  g.fillStyle = pisca ? '#c84a3a' : '#3c8cb0'; g.fillRect(x + 17, y + 4, Math.round(158 * Math.max(0, eu.sede)), 8);
  g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(x + 17, y + 4, Math.round(158 * Math.max(0, eu.sede)), 2);
  // cinco espaços de sucata
  for (let i = 0; i < 5; i++) {
    const sx = x + i * 28, sy = y + 22;
    g.fillStyle = '#1a120b'; g.fillRect(sx, sy, 22, 18);
    if (i < eu.sucata) {
      g.fillStyle = '#8e4c2a'; g.fillRect(sx + 3, sy + 4, 16, 10);
      g.fillStyle = '#b0703c'; g.fillRect(sx + 3, sy + 4, 16, 3);
      g.fillStyle = '#a4a49c'; g.fillRect(sx + 7, sy + 8, 8, 3); g.fillRect(sx + 10, sy + 6, 2, 7);
    } else { g.fillStyle = '#3a2a1c'; g.fillRect(sx + 2, sy + 2, 18, 14); }
  }
  if (G.cantil) {
    const sx = x + 148, sy = y + 22;
    g.fillStyle = '#5e6a52'; g.fillRect(sx + 2, sy + 2, 14, 14); g.fillStyle = '#2a2a28'; g.fillRect(sx + 6, sy - 1, 6, 4);
    g.fillStyle = '#7a8a6a'; g.fillRect(sx + 2, sy + 2, 14, 3);
  }
}

// ---------- laço com passo fixo de 1/60 s ----------
let antes = 0, sobra = 0, quadros = 0, tFps = 0;
function laco(agora) {
  const dt = antes ? Math.min(0.1, (agora - antes) / 1000) : 0; antes = agora;
  sobra += dt;
  while (sobra >= 1 / 60) { passo(1 / 60); apertou.clear(); pad.aperta.clear(); sobra -= 1 / 60; }
  desenha();
  quadros++; tFps += dt;
  if (tFps >= 0.5) { $('fps').textContent = Math.round(quadros / tFps) + ' fps'; quadros = 0; tFps = 0; }
  requestAnimationFrame(laco);
}
requestAnimationFrame(laco);
window.__mvp = { eu, G, coisas, MONTES, zuleica, cam, POCO, ONIBUS, teclas };
