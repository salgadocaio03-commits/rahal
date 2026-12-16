// Rahal: o jogo em si. Carrega tudo, roda a lógica em passos fixos de 1/60 s e desenha um quadro por vez.
// Estados: 'carregando', 'titulo', 'jogo', 'mapa', 'mirante'. Menus (pausa, opções, saves) ficam por cima.
import { VERSION, TS, MW, MH, clamp, lerp, hyp } from './core.js?v=0.1.0';
import { buildSprites, SPR } from './sprites.js?v=0.1.0';
import { buildWorld, blocked, LIMIT, limitReason, nearInter, INTER, BLD, ROOFS, TALL, OBJ, LIGHTS } from './mundo.js?v=0.1.0';
import { initRender, render, RD, setZoomIdx, zoomTick, toScreen, chunkReady, kinds } from './render.js?v=0.1.0';
import { initInput, pollInput, I, btn, vibrate, _devKey } from './entrada.js?v=0.1.0';
import { ensureAudio, applyVolumes, VOL, windTick, step as stepSound, radioNoise } from './som.js?v=0.1.0';
import { OPT, loadOpts, saveOpts, NSLOTS, slotInfo, writeSlot, readSlot, lastSlot, exportSlot, importText, packBits, unpackBits } from './salvar.js?v=0.1.0';
import { hourOf, dayOf, periodName } from './hora.js?v=0.1.0';
import { START, PLACES, regionAt, MESA } from './lugares.js?v=0.1.0';
import { kindAt } from './terreno.js?v=0.1.0';
import { ambientTick, parts, tumbleDyn, dust, WIND, tumbles } from './ambiente.js?v=0.1.0';
import { disc, reveal, drawMap, DW, DH } from './mapa.js?v=0.1.0';
import { paintMirante } from './gigantes.js?v=0.1.0';
import { FUGITIVO, MORADOR } from './pessoa.js?v=0.1.0';
import { openMenu, replaceMenu, closeMenu, closeAll, menuOpen, menuInput, refresh, MENU } from './menus.js?v=0.1.0';

const $ = id => document.getElementById(id);
const DEV = location.hash.includes('dev');

// ---------- estado ----------
const G = { mode: 'carregando', t: 6.6 * 60, slot: 0, seen: [], giants: false, place: null, region: null, T: 0, revealT: 0, limitT: 0, started: false };
const P = { x: START.x, y: START.y, dir: 'd', ph: 0, moving: false, run: false, crouch: false, tired: 0, stam: 1, pal: FUGITIVO, palId: 'fug', scarf: 0, vx: 0, vy: 0 };
const NPC = { x: 152.5 * TS, y: 139 * TS, dir: 'd', ph: 0, moving: false, pal: MORADOR, palId: 'mor', npc: 1, scarf: 1, line: 0 };
const people = [P, NPC];
const cam = { x: START.x, y: START.y };
const NPC_LINES = [
  'Fugiu da mina, né? Pelas correntes no pulso. Fica tranquilo, aqui ninguém pergunta.',
  'A estrada velha vai até a Cisterna, a leste. Lá tem poço.',
  'Sobe na caixa-d\'água do norte. De lá dá pra ver os três gigantes.',
  'No leste a Ferrugem fechou a estrada. Não chega perto da barreira.',
];

// ---------- entrada no jogo ----------
function newGame(slot) {
  G.slot = slot; G.t = 6.6 * 60; G.seen = []; G.giants = false; G.place = null; G.region = null; G.started = true;
  disc.fill(0);
  Object.assign(P, { x: START.x, y: START.y, dir: 'd', stam: 1, tired: 0, vx: 0, vy: 0 });
  cam.x = P.x; cam.y = P.y; setZoomIdx(1); RD.zoom = RD.zoomTarget;
  reveal(P.x, P.y, 12);
  closeAll(); setMode('jogo');
  if (slot) doSave(slot, true);
  setTimeout(() => toast('Você escapou da mina. Siga a trilha para o sul até a estrada velha.', 6), 1400);
}
function saveData() {
  const pl = PLACES.find(p => p.id === G.place);
  return { x: Math.round(P.x), y: Math.round(P.y), dir: P.dir, t: G.t, disc: packBits(disc), seen: G.seen.slice(), giants: G.giants, zoomIdx: RD.zoomIdx, place: pl ? pl.name : (G.region ? G.region.name : 'Planície de Sal'), day: dayOf(G.t) };
}
function doSave(n, quiet) {
  try { writeSlot(n, saveData()); G.slot = n; if (!quiet) toast('Jogo salvo.', 2.5); return true; }
  catch (e) { toast('Não deu para salvar: ' + e.message, 4); return false; }
}
function applySave(s, n) {
  G.slot = n; G.t = s.t; G.seen = s.seen || []; G.giants = !!s.giants; G.place = null; G.region = null; G.started = true;
  disc.set(unpackBits(s.disc || '', DW * DH));
  Object.assign(P, { x: s.x, y: s.y, dir: s.dir || 'd', stam: 1, tired: 0, vx: 0, vy: 0 });
  cam.x = P.x; cam.y = P.y; setZoomIdx(s.zoomIdx ?? 1); RD.zoom = RD.zoomTarget;
  closeAll(); setMode('jogo');
}
function doLoad(n) {
  try { const s = readSlot(n); if (!s) return toast('Esse espaço está vazio.', 2.5); applySave(s, n); toast('Jogo carregado.', 2); }
  catch (e) { toast('Não deu para carregar: ' + e.message, 4); }
}

// ---------- telas ----------
function setMode(m) {
  G.mode = m;
  document.body.dataset.mode = m;
  $('mapa').classList.toggle('on', m === 'mapa');
  $('mirante').classList.toggle('on', m === 'mirante');
  $('titulo').classList.toggle('on', m === 'titulo');
  $('hud').classList.toggle('on', m === 'jogo');
}
function openMap() {
  setMode('mapa');
  drawMap($('mapaCanvas'), kinds(), { px: P.x, py: P.y, seen: G.seen, giants: G.giants, day: dayOf(G.t), period: periodName(hourOf(G.t)) });
  $('mapaDica').textContent = (I.device === 'pad' ? 'B ou LT' : 'M, Esc ou roda do mouse') + ': fechar o mapa';
}
function openMirante() {
  setMode('mirante');
  reveal(MESA.x * TS, MESA.y * TS, 80);
  for (const p of PLACES) if (p.id !== 'barreira' && !G.seen.includes(p.id)) G.seen.push(p.id);
  const first = !G.giants; G.giants = true;
  $('miranteTexto').innerHTML = (first ? 'Lá de cima, o mundo se abre. ' : '') + 'A nordeste, <b>a Arca</b>. A leste, <b>a Ferrugem</b> soltando fumaça. Ao sul, <b>a Torre</b>.';
  $('miranteDica').textContent = (I.device === 'pad' ? 'B' : 'Esc ou E') + ': descer';
  miranteT = 0;
}
let miranteT = 0;

// ---------- menus ----------
const fmtWhen = w => { if (!w) return ''; const d = new Date(w); return d.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit' }) + ' ' + d.toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' }); };
const slotSub = n => { const i = slotInfo(n); if (!i) return 'vazio'; if (i.broken) return 'estragado'; return i.place + ', dia ' + i.day + ' · ' + fmtWhen(i.when); };
const confirmMenu = (q, yes) => () => ({ title: q, items: [{ label: 'Sim', act: () => { closeMenu(); yes(); } }, { label: 'Não', act: closeMenu }] });

function titleMenu() {
  const last = lastSlot();
  return {
    cls: 'titulo', hint: false, items: [
      { label: 'Continuar', disabled: !last, sub: last ? slotSub(last) : '', act: () => doLoad(last) },
      { label: 'Novo jogo', act: () => openMenu(slotsMenu('Novo jogo: escolha um espaço', n => {
        if (slotInfo(n)) openMenu(confirmMenu('Apagar o jogo do espaço ' + n + ' e começar de novo?', () => newGame(n)));
        else newGame(n);
      }, true)) },
      { label: 'Carregar', act: () => openMenu(slotsMenu('Carregar', n => doLoad(n))) },
      { label: 'Importar save', act: () => openMenu(importMenu) },
      { label: 'Opções', act: () => openMenu(optionsMenu) },
      { label: 'Controles', act: () => openMenu(controlsMenu) },
    ], onBack: () => { },
  };
}
function pauseMenu() {
  return {
    title: 'Pausa', items: [
      { label: 'Continuar', act: closeAll },
      { label: 'Salvar', act: () => openMenu(slotsMenu('Salvar em qual espaço?', n => {
        if (slotInfo(n) && n !== G.slot) openMenu(confirmMenu('Substituir o jogo do espaço ' + n + '?', () => { doSave(n); closeAll(); }));
        else { doSave(n); closeAll(); }
      }, true)) },
      { label: 'Carregar', act: () => openMenu(slotsMenu('Carregar', n => doLoad(n))) },
      { label: 'Mapa', act: () => { closeAll(); openMap(); } },
      { label: 'Opções', act: () => openMenu(optionsMenu) },
      { label: 'Controles', act: () => openMenu(controlsMenu) },
      { label: 'Exportar save', act: () => openMenu(slotsMenu('Exportar qual espaço?', n => openMenu(exportMenu(n)))) },
      { label: 'Importar save', act: () => openMenu(importMenu) },
      { label: 'Voltar ao título', act: () => openMenu(confirmMenu('Voltar ao título? O que não foi salvo se perde.', toTitle)) },
    ],
  };
}
function slotsMenu(title, pick, allowEmpty) {
  return () => ({
    title, items: Array.from({ length: NSLOTS }, (_, i) => {
      const n = i + 1, info = slotInfo(n);
      return { label: 'Espaço ' + n + (n === G.slot && G.started ? ' (atual)' : ''), sub: slotSub(n), disabled: !allowEmpty && (!info || info.broken), act: () => pick(n) };
    }),
  });
}
function exportMenu(n) {
  return () => ({
    title: 'Exportar o espaço ' + n,
    intro: 'Copie o texto abaixo e guarde onde quiser (um bloco de notas, um e-mail para você mesmo). Para trazer de volta, use Importar save.',
    items: [
      { area: 'saveTexto', value: exportSlot(n), readonly: true },
      { label: 'Copiar', act: () => copyText($('saveTexto').value) },
      { label: 'Voltar', act: closeMenu },
    ],
  });
}
function importMenu() {
  return {
    title: 'Importar save',
    intro: 'Cole aqui o texto de um save exportado e escolha em que espaço guardar.',
    items: [
      { area: 'importTexto', placeholder: 'Cole o texto do save aqui', value: importMenu.text || '' },
      { label: 'Colar', act: async () => { try { importMenu.text = await navigator.clipboard.readText(); refresh(); } catch (e) { toastMenu('O navegador não deixou colar. Clique na caixa e use Ctrl+V.'); } } },
      ...Array.from({ length: NSLOTS }, (_, i) => ({
        label: 'Guardar no espaço ' + (i + 1), sub: slotSub(i + 1), act: () => {
          const txt = ($('importTexto') || {}).value || '';
          try { importText(i + 1, txt); importMenu.text = ''; toastMenu('Save guardado no espaço ' + (i + 1) + '.'); closeMenu(); }
          catch (e) { importMenu.text = txt; toastMenu(e instanceof SyntaxError ? 'Esse texto não é um save do Rahal.' : e.message); }
        },
      })),
      { label: 'Voltar', act: closeMenu },
    ],
  };
}
function optionsMenu() {
  const T = (label, key) => ({ type: 'toggle', label, get: () => OPT[key], set: v => { OPT[key] = v; saveOpts(); applyOpts(); } });
  const S = (label, key) => ({ type: 'slider', label, min: 0, max: 10, get: () => OPT[key], set: v => { OPT[key] = v; saveOpts(); applyOpts(); } });
  return {
    title: 'Opções', cls: 'largo', items: [
      S('Música', 'mus'), S('Efeitos sonoros', 'sfx'), S('Ambiente (vento)', 'amb'),
      T('Vibração do controle', 'vib'),
      { type: 'choice', label: 'Efeitos', opts: [['medio', 'Médio'], ['leve', 'Leve (PC mais fraco)']], get: () => OPT.efx, set: v => { OPT.efx = v; saveOpts(); applyOpts(); } },
      T('Sombras', 'sombras'), T('Luz à noite', 'luz'), T('Cor da hora do dia', 'corHora'), T('Poeira e vento', 'poeira'),
      T('Gigantes na borda da tela', 'gigantes'), T('Vinheta', 'vinheta'), T('Contador de fps', 'fps'),
      { label: 'Voltar', act: closeMenu },
    ],
  };
}
function controlsMenu() {
  const rows = [
    ['Andar', 'WASD ou setas', 'Analógico esquerdo'], ['Correr', 'Shift (segurar)', 'B (segurar)'], ['Agachar', 'Ctrl ou C', 'LB'],
    ['Interagir / falar', 'E', 'Y'], ['Aproximar / afastar', 'Roda do mouse, X e Z', 'LT e RT'], ['Mapa de papel', 'M', 'RT no zoom mais longe'],
    ['Pausa', 'Esc', 'Start'],
  ];
  return {
    title: 'Controles', cls: 'largo',
    intro: '<table class="ctl"><tr><th></th><th>Teclado</th><th>Controle</th></tr>' + rows.map(r => '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] + '</td></tr>').join('') + '</table>',
    items: [{ label: 'Voltar', act: closeMenu }],
  };
}
function toTitle() { closeAll(); G.started = false; setMode('titulo'); openMenu(titleMenu); cam.x = START.x + 40; cam.y = START.y + 260; }
async function copyText(t) {
  try { await navigator.clipboard.writeText(t); toastMenu('Copiado.'); }
  catch (e) { const a = $('saveTexto'); if (a) { a.select(); try { document.execCommand('copy'); toastMenu('Copiado.'); } catch (e2) { toastMenu('Selecione o texto e use Ctrl+C.'); } } }
}
function applyOpts() {
  VOL.mus = OPT.mus / 10; VOL.sfx = OPT.sfx / 10; VOL.amb = OPT.amb / 10; applyVolumes();
  $('fps').classList.toggle('on', !!OPT.fps);
}

// ---------- avisos na tela ----------
let toastT = 0;
function toast(msg, sec = 3) { const el = $('aviso'); el.textContent = msg; el.classList.add('on'); toastT = sec; }
function toastMenu(msg) { const el = $('avisoMenu'); el.textContent = msg; el.classList.add('on'); clearTimeout(toastMenu.h); toastMenu.h = setTimeout(() => el.classList.remove('on'), 2600); }
let titleT = 0;
function showTitle(name, sub) { $('lugarNome').textContent = name; $('lugarSub').textContent = sub || ''; $('lugar').classList.add('on'); titleT = 4; }
let speakT = 0, speakWho = null;
function speak(who, text) { $('fala').textContent = text; $('fala').classList.add('on'); speakT = 5; speakWho = who; }

// ---------- lógica ----------
const DT = 1 / 60;
let lastStep = { kind: -1 };
function tick(dt) {
  pollInput(dt);
  if (I.pressed.ok || I.pressed.interact || I.pressed.pause || I.mx || I.my) ensureAudio();
  G.T += dt;
  // menus por cima de tudo
  if (menuOpen()) { menuInput(); if (G.mode === 'titulo') idleWorld(dt); return; }
  if (G.mode === 'titulo') { openMenu(titleMenu); return; }
  if (G.mode === 'mapa') {
    if (I.pressed.map || I.pressed.back || I.pressed.pause || I.pressed.zoomIn || I.pressed.ok) { setMode('jogo'); setZoomIdx(3); }
    return;
  }
  if (G.mode === 'mirante') {
    miranteT += dt; G.t += dt * 4; // lá de cima o tempo passa rápido, para ver a luz mudar
    if (miranteT > .3 && (I.pressed.back || I.pressed.interact || I.pressed.pause || I.pressed.ok)) setMode('jogo');
    return;
  }
  if (G.mode !== 'jogo') return;
  if (I.pressed.pause) { openMenu(pauseMenu); return; }
  if (I.pressed.map) { openMap(); return; }
  if (I.pressed.zoomIn) setZoomIdx(RD.zoomIdx - 1);
  if (I.pressed.zoomOut) { if (RD.zoomIdx >= 3) { openMap(); return; } setZoomIdx(RD.zoomIdx + 1); }
  G.t += dt; // 1 segundo = 1 minuto no mundo
  movePlayer(dt);
  npcTick(dt);
  // interação
  const it = nearInter(P.x, P.y);
  $('dica').classList.toggle('on', !!it);
  if (it) { $('dicaBotao').textContent = btn('interact'); $('dicaTexto').textContent = it.label; }
  if (it && I.pressed.interact) interact(it);
  // dentro de casa: telhado some, vento abafa
  let indoor = false;
  for (const B of BLD) { const ins = B.inRect(P.x, P.y); if (ins) indoor = true; B.fa = lerp(B.fa, ins ? 0 : 1, Math.min(1, dt * 9)); }
  for (const r of ROOFS) if (!r.b && r.inRect) r.fa = lerp(r.fa, r.inRect(P.x, P.y) ? .25 : 1, Math.min(1, dt * 9));
  for (const o of TALL) {
    if (Math.abs(o.x - P.x) > 200 || Math.abs(o.y - P.y) > 320) { o.fa = 1; continue; }
    const c = SPR[o.spr], left = o.x - o.ax, behind = P.x > left + 6 && P.x < left + c.width - 6 && P.y < o.y - 2 && P.y > o.y - o.ay + 16;
    o.fa = lerp(o.fa, behind ? .38 : 1, Math.min(1, dt * 8));
  }
  G.indoor = indoor;
  ambientTick(dt, G.T, cam, RD.viewW || 640, RD.viewH || 360, people, indoor);
  windTick(WIND.s, indoor);
  // mapa: descobre em volta
  G.revealT -= dt; if (G.revealT <= 0) { G.revealT = .25; reveal(P.x, P.y, 11); }
  placeTitles();
  // câmera com um pouco de antecipação
  const ax = P.vx * .45, ay = P.vy * .35;
  cam.x = lerp(cam.x, P.x + ax, Math.min(1, dt * 4)); cam.y = lerp(cam.y, P.y - 12 + ay, Math.min(1, dt * 4));
  // avisos
  if (toastT > 0) { toastT -= dt; if (toastT <= 0) $('aviso').classList.remove('on'); }
  if (titleT > 0) { titleT -= dt; if (titleT <= 0) $('lugar').classList.remove('on'); }
  if (speakT > 0) { speakT -= dt; if (speakT <= 0 || hyp(P.x - speakWho.x, P.y - speakWho.y) > 140) { speakT = 0; $('fala').classList.remove('on'); } }
  G.limitT -= dt;
}
function idleWorld(dt) {
  // na tela de título, o mundo segue vivo atrás do menu
  G.t += dt * 6;
  cam.x += dt * 14;
  ambientTick(dt, G.T, cam, RD.viewW || 640, RD.viewH || 360, [], false);
}
function movePlayer(dt) {
  const mx = I.mx, my = I.my, m = Math.hypot(mx, my);
  P.crouch = !!I.down.crouch;
  if (P.tired > 0) P.tired -= dt;
  const wantRun = I.down.run && !P.crouch && P.tired <= 0 && m > .3;
  const spd = (P.crouch ? 34 : wantRun ? 118 : 66) * Math.min(1, m * 1.15);
  P.run = wantRun;
  if (wantRun) { P.stam -= dt * .16; if (P.stam <= 0) { P.stam = 0; P.tired = 2.6; P.run = false; } }
  else P.stam = Math.min(1, P.stam + dt * (P.moving ? .14 : .3));
  P.moving = m > .15;
  P.vx = m > .15 ? mx / Math.max(m, 1) * spd : 0; P.vy = m > .15 ? my / Math.max(m, 1) * spd : 0;
  if (P.moving) {
    if (Math.abs(mx) > Math.abs(my) * .9) P.dir = mx < 0 ? 'l' : 'r'; else P.dir = my < 0 ? 'u' : 'd';
    let nx = P.x + P.vx * dt, ny = P.y + P.vy * dt;
    // limite da Fase 1, com o motivo
    const cx = clamp(nx, LIMIT.x0, LIMIT.x1), cy = clamp(ny, LIMIT.y0, LIMIT.y1);
    if ((cx !== nx || cy !== ny) && G.limitT <= 0) { const why = limitReason(cx, cy); if (why) { toast(why, 3.5); G.limitT = 5; if (OPT.vib) vibrate(90, .25); } }
    nx = cx; ny = cy;
    if (!blocked(nx, P.y)) P.x = nx;
    if (!blocked(P.x, ny)) P.y = ny;
    const oldPh = P.ph;
    P.ph += dt * spd * .105;
    // passos: som e poeira no apoio de cada pé
    if (Math.floor(oldPh / Math.PI) !== Math.floor(P.ph / Math.PI)) {
      const k = kindAt(P.x, P.y);
      stepSound(k, P.crouch);
      if (OPT.poeira && !P.crouch && (P.run || Math.random() < .35)) dust(P.x, P.y, -P.vx * .2, k, P.run);
    }
  }
  P.scarf += dt * (3 + WIND.s * 3);
}
function npcTick(dt) {
  const d = hyp(P.x - NPC.x, P.y - NPC.y);
  if (d < 110) { const dx = P.x - NPC.x, dy = P.y - NPC.y; NPC.dir = Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? 'l' : 'r') : (dy < 0 ? 'u' : 'd'); }
  else if (Math.sin(G.T * .3) > .95) NPC.dir = 'd';
  NPC.scarf += dt * (3 + WIND.s * 3);
}
function interact(it) {
  if (it.id === 'mirante') openMirante();
  else if (it.id === 'radio') { radioNoise(2.2); toast('O rádio chia. Entre estalos, uma voz: "...Posto 7... quem ouvir... água na Cisterna..."', 5); }
  else if (it.id === 'poco') toast('A água está lá embaixo, fria e funda. Falta uma corda e um balde.', 4);
  else if (it.id === 'morador') { speak(NPC, NPC_LINES[NPC.line % NPC_LINES.length]); NPC.line++; }
}
function placeTitles() {
  const tx = P.x / TS, ty = P.y / TS;
  let here = null;
  for (const p of PLACES) if (hyp(tx - p.x, ty - p.y) < p.r) { here = p; break; }
  if (here && here.id !== G.place) { G.place = here.id; if (!G.seen.includes(here.id)) G.seen.push(here.id); showTitle(here.name, here.sub); }
  else if (!here) {
    if (G.place && !PLACES.some(p => p.id === G.place && hyp(tx - p.x, ty - p.y) < p.r + 6)) G.place = null;
    const r = regionAt(tx, ty);
    if (!G.place && (!G.region || r.id !== G.region.id)) { const firstTime = G.region !== null; G.region = r; if (firstTime) showTitle(r.name, r.sub); }
  }
}

// ---------- quadro ----------
let mirC = null, mirLast = -1;
function frame(T) {
  if (G.mode === 'mirante') {
    if (!mirC) mirC = $('miranteCanvas');
    if (G.T - mirLast > 1 / 20) { mirLast = G.T; paintMirante(mirC, hourOf(G.t), G.T); }
    return;
  }
  if (G.mode === 'mapa') return;
  zoomTick(1 / 60);
  const inGame = G.mode === 'jogo' || (G.mode === 'titulo' ? false : G.started);
  const st = {
    camX: cam.x, camY: cam.y, people, hour: hourOf(G.t), wind: WIND.s,
    parts, dyn: tumbleDyn(), player: inGame ? P : null,
  };
  render(st, T);
  // balão de fala segue quem fala
  if (speakT > 0 && speakWho) { const [sx, sy] = toScreen(speakWho.x, speakWho.y - 78); const f = $('fala'); f.style.left = Math.round(sx) + 'px'; f.style.top = Math.round(sy) + 'px'; }
  // fôlego: só aparece quando está abaixo do máximo, sem números
  const fb = $('folego');
  const show = G.mode === 'jogo' && (P.stam < .995 || P.tired > 0);
  fb.classList.toggle('on', show);
  if (show) { $('folegoBarra').style.width = Math.round(P.stam * 100) + '%'; fb.classList.toggle('cansado', P.tired > 0); const [sx, sy] = toScreen(P.x, P.y + 10); fb.style.left = Math.round(sx) + 'px'; fb.style.top = Math.round(sy) + 'px'; }
}

// ---------- laço ----------
let acc = 0, last = 0, fpsN = 0, fpsT = 0;
const frameTimes = [];
function loop(now) {
  requestAnimationFrame(loop);
  const t = now / 1000; if (!last) last = t;
  let d = t - last; last = t; if (d > .25) d = .25;
  frameTimes.push(d * 1000); if (frameTimes.length > 600) frameTimes.shift();
  acc += d; let n = 0;
  const j0 = performance.now();
  while (acc >= DT && n < 5) { tick(DT); acc -= DT; n++; }
  if (n === 5) acc = 0;
  const j1 = performance.now();
  frame(G.T);
  RD.stats.logicMs = j1 - j0; RD.stats.drawMs = performance.now() - j1;
  fpsN++; fpsT += d; if (fpsT >= .5) { $('fps').textContent = Math.round(fpsN / fpsT) + ' fps'; fpsN = 0; fpsT = 0; }
}

// ---------- início ----------
async function boot() {
  document.title = 'Rahal · v' + VERSION;
  $('versao').textContent = 'v' + VERSION;
  loadOpts(); applyOpts();
  try { await Promise.all([document.fonts.load('700 20px "Pixelify Sans"'), document.fonts.load('600 16px Nunito'), document.fonts.load('800 16px Nunito')]); } catch (e) { /* segue sem */ }
  status('Desenhando o deserto…');
  await new Promise(r => setTimeout(r, 30));
  buildSprites();
  status('Espalhando pedras e ruínas…');
  await new Promise(r => setTimeout(r, 30));
  buildWorld();
  INTER.push({ id: 'morador', x: NPC.x, y: NPC.y, r: 40, label: 'Conversar' });
  status('Pintando o chão…');
  await initRender($('palco'));
  initInput(window);
  addEventListener('pointerdown', ensureAudio);
  $('carregando').classList.add('fora');
  setTimeout(() => $('carregando').remove(), 900);
  if (DEV) devTools();
  toTitle();
  requestAnimationFrame(loop);
}
function status(s) { const el = $('carregandoTexto'); if (el) el.textContent = s; }

// ---------- ferramentas de teste (#dev) ----------
function devTools() {
  window.__dev = {
    G, P, NPC, RD, OPT, MENU, frameTimes, OBJ, LIGHTS, tumbles,
    newGame: (n = 1) => newGame(n),
    tp: (tx, ty) => { P.x = tx * TS; P.y = ty * TS; cam.x = P.x; cam.y = P.y; G.revealT = 0; },
    setHour: h => { G.t = Math.floor(G.t / 1440) * 1440 + h * 60; },
    zoom: i => { setZoomIdx(i); RD.zoom = RD.zoomTarget; },
    map: openMap, mirante: openMirante, mode: () => G.mode,
    key: (code, down) => _devKey(code, down),
    save: n => doSave(n), load: n => doLoad(n),
    ready: () => chunkReady(cam.x, cam.y),
    stats: () => ({ ...RD.stats, mode: G.mode, hour: hourOf(G.t), zoom: RD.zoom, x: P.x, y: P.y, parts: parts.length, menus: MENU.stack.length }),
    revealAll: () => disc.fill(1),
  };
}
boot().catch(e => { console.error(e); status('Algo deu errado ao carregar: ' + e.message); });
void MW; void MH;
