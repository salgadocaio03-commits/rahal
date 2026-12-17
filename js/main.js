// Rahal: o jogo em si. Carrega tudo, roda a lógica em passos fixos de 1/60 s e desenha um quadro por vez.
// Estados: 'carregando', 'titulo', 'jogo', 'mapa', 'mirante'. Menus (pausa, opções, saves) ficam por cima.
import { VERSION, TS, MW, MH, clamp, lerp, hyp } from './core.js?v=0.2.0';
import { buildSprites, SPR } from './sprites.js?v=0.2.0';
import { buildWorld, blocked, LIMIT, limitReason, nearInter, INTER, BLD, ROOFS, TALL, OBJ, LIGHTS } from './mundo.js?v=0.2.0';
import { initRender, render, RD, setZoomIdx, zoomTick, toScreen, chunkReady, kinds } from './render.js?v=0.2.0';
import { initInput, pollInput, I, btn, vibrate, _devKey } from './entrada.js?v=0.2.0';
import { ensureAudio, applyVolumes, VOL, windTick, step as stepSound, radioNoise, sfx } from './som.js?v=0.2.0';
import { OPT, loadOpts, saveOpts, NSLOTS, slotInfo, writeSlot, readSlot, lastSlot, exportSlot, importText, packBits, unpackBits } from './salvar.js?v=0.2.0';
import { hourOf, dayOf, periodName } from './hora.js?v=0.2.0';
import { START, PLACES, regionAt, MESA } from './lugares.js?v=0.2.0';
import { kindAt } from './terreno.js?v=0.2.0';
import { ambientTick, parts, tumbleDyn, dust, WIND, tumbles } from './ambiente.js?v=0.2.0';
import { disc, reveal, drawMap, DW, DH } from './mapa.js?v=0.2.0';
import { paintMirante } from './gigantes.js?v=0.2.0';
import { FUGITIVO, MORADOR, GUARDA } from './pessoa.js?v=0.2.0';
import { newStats, newBody, effects, bleeding, bandageWorst, train, power, packBody, unpackBody, refreshMax, frac, stateOf, PARTS, PART_NAME, STATE_NAME, ATTRS, ATTR_NAME, SKILLS, SKILL_NAME, WEAPONS } from './corpo.js?v=0.2.0';
import { startAttack, startDodge, startBandage, fightTick, guardTick, stamTick, getUp, dirOf, moveBy } from './luta.js?v=0.2.0';
import { openMenu, replaceMenu, closeMenu, closeAll, menuOpen, menuInput, refresh, MENU } from './menus.js?v=0.2.0';

const $ = id => document.getElementById(id);
const DEV = location.hash.includes('dev');

// ---------- estado ----------
const G = { mode: 'carregando', t: 6.6 * 60, slot: 0, seen: [], giants: false, place: null, region: null, T: 0, revealT: 0, limitT: 0, started: false };
// o fugitivo começa fraco: anos de mina deixaram o corpo duro, mas sem treino de luta
const P_STATS = { forca: 10, agilidade: 11, resistencia: 12, desarmado: 8, pesadas: 5, bloqueio: 6, esquiva: 8, atletismo: 8, socorros: 5 };
const P = { x: START.x, y: START.y, dir: 'd', ph: 0, moving: false, run: false, crouch: false, tired: 0, stam: 1, pal: FUGITIVO, palId: 'fug', scarf: 0, vx: 0, vy: 0,
  team: 'p', st: newStats(P_STATS), body: null, wpn: 'punho', act: null, ko: false, lieA: 0, lieDir: 1, blocking: false, rags: 3, readT: 0 };
P.body = newBody(P.st);
const NPC = { x: 152.5 * TS, y: 139 * TS, dir: 'd', ph: 0, moving: false, pal: MORADOR, palId: 'mor', npc: 1, scarf: 1, line: 0 };
// o guarda das Correntes: sonolento, mal treinado, mas com um porrete cravejado
const G_HOME = { x: 46 * TS, y: 80.3 * TS };
const G_STATS = { forca: 16, agilidade: 13, resistencia: 17, desarmado: 10, pesadas: 15, bloqueio: 12, esquiva: 7 };
const GUARD = { x: G_HOME.x, y: G_HOME.y, home: G_HOME, dir: 'r', ph: 0, moving: false, pal: GUARDA, palId: 'gua', npc: 1, scarf: 2, vx: 0, vy: 0,
  team: 'c', st: newStats(G_STATS), body: null, wpn: 'porrete', act: null, ko: false, lieA: 0, lieDir: 1, blocking: false, stam: 1, tired: 0, state: 'posto', koT: 0, koTime: 90, seed: 3, met: false };
GUARD.body = newBody(GUARD.st);
const people = [P, NPC, GUARD];
const fighters = [P, GUARD];
const ITEMS = []; // coisas caídas no chão: { k: 'porrete', x, y }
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
  Object.assign(P, { x: START.x, y: START.y, dir: 'd', stam: 1, tired: 0, vx: 0, vy: 0, st: newStats(P_STATS), wpn: 'punho', act: null, ko: false, lieA: 0, blocking: false, rags: 3, readT: 0 });
  P.body = newBody(P.st);
  resetGuard(); ITEMS.length = 0; G.ko = null; $('apagao').className = '';
  cam.x = P.x; cam.y = P.y; setZoomIdx(1); RD.zoom = RD.zoomTarget;
  reveal(P.x, P.y, 12);
  closeAll(); setMode('jogo');
  if (slot) doSave(slot, true);
  setTimeout(() => toast('Você escapou da mina. Siga a trilha para o sul até a estrada velha.', 6), 1400);
}
function resetGuard() {
  Object.assign(GUARD, { x: G_HOME.x, y: G_HOME.y, home: G_HOME, dir: 'r', st: newStats(G_STATS), wpn: 'porrete', act: null, ko: false, lieA: 0, blocking: false, stam: 1, tired: 0, state: 'posto', koT: 0, met: false });
  GUARD.body = newBody(GUARD.st);
}
const round2 = o => { const r = {}; for (const k in o) r[k] = Math.round(o[k] * 100) / 100; return r; };
function saveData() {
  const pl = PLACES.find(p => p.id === G.place);
  return {
    x: Math.round(P.x), y: Math.round(P.y), dir: P.dir, t: G.t, disc: packBits(disc), seen: G.seen.slice(), giants: G.giants, zoomIdx: RD.zoomIdx, place: pl ? pl.name : (G.region ? G.region.name : 'Planície de Sal'), day: dayOf(G.t),
    corpo: packBody(P.body), st: round2(P.st), wpn: P.wpn, rags: P.rags, chao: ITEMS.map(i => [i.k, Math.round(i.x), Math.round(i.y)]),
  };
}
function doSave(n, quiet) {
  try { writeSlot(n, saveData()); G.slot = n; if (!quiet) toast('Jogo salvo.', 2.5); return true; }
  catch (e) { toast('Não deu para salvar: ' + e.message, 4); return false; }
}
function applySave(s, n) {
  G.slot = n; G.t = s.t; G.seen = s.seen || []; G.giants = !!s.giants; G.place = null; G.region = null; G.started = true;
  disc.set(unpackBits(s.disc || '', DW * DH));
  Object.assign(P, { x: s.x, y: s.y, dir: s.dir || 'd', stam: 1, tired: 0, vx: 0, vy: 0, act: null, ko: false, lieA: 0, blocking: false, readT: 0 });
  P.st = newStats(Object.assign({}, P_STATS, s.st || {}));
  P.body = unpackBody(s.corpo, P.st);
  P.wpn = WEAPONS[s.wpn] ? s.wpn : 'punho'; P.rags = s.rags ?? 3;
  // quem salvou desacordado acorda inteiro o bastante para levantar
  for (const k of ['cabeca', 'tronco']) { const q = P.body.p[k]; if (q.hp <= 0) { q.hp = q.max * .3; q.dis = false; } }
  if (P.body.blood < .3) P.body.blood = .4;
  resetGuard(); ITEMS.length = 0; for (const a of s.chao || []) ITEMS.push({ k: a[0], x: a[1], y: a[2] });
  if (P.wpn === 'porrete' || ITEMS.some(i => i.k === 'porrete')) GUARD.wpn = 'punho';
  G.ko = null; $('apagao').className = '';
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
      { label: 'Corpo', act: () => openMenu(sheetMenu) },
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
    ['Golpe', 'J ou clique esquerdo', 'A'], ['Golpe forte', 'K', 'X'], ['Bloquear', 'L ou clique direito (segurar)', 'RB (segurar)'],
    ['Esquivar', 'Espaço', 'B (um toque)'], ['Mirar na cabeça', 'Q (segurar) + golpe', 'Analógico direito para cima'],
    ['Mirar nas pernas', 'Ctrl (agachado) + golpe', 'Analógico direito para baixo, ou LB + golpe'],
    ['Enfaixar uma ferida', 'E (longe de outras coisas)', 'Y'], ['Corpo e ficha', 'F', 'R3 (apertar o analógico direito)'],
    ['Pausa', 'Esc', 'Start'],
  ];
  return {
    title: 'Controles', cls: 'largo',
    intro: '<table class="ctl"><tr><th></th><th>Teclado</th><th>Controle</th></tr>' + rows.map(r => '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] + '</td></tr>').join('') + '</table>',
    items: [{ label: 'Voltar', act: closeMenu }],
  };
}
// ficha do corpo: estado de cada parte em palavras; atributos e habilidades com número (só aqui, no menu)
function sheetMenu() {
  const B = P.body, cls = st => st === 'bem' ? '' : st === 'machucada' ? 'meio' : 'ruim';
  const rows = PARTS.map(k => { const q = B.p[k], st = stateOf(q); const extra = q.bleed > 0 ? ', sangrando' : q.band ? ', enfaixada' : ''; return '<tr><td>' + PART_NAME[k] + '</td><td class="' + cls(st) + '">' + STATE_NAME[st] + extra + '</td></tr>'; }).join('');
  const blood = B.blood > .8 ? 'bom' : B.blood > .5 ? 'perdeu um pouco' : B.blood > .35 ? 'perdeu muito' : 'quase no fim';
  const bar = v => '<span class="barra"><i style="width:' + Math.round(v) + '%"></i></span>';
  const line = (n, v) => '<tr><td>' + n + '</td><td>' + Math.floor(v) + bar(v) + '</td></tr>';
  const fx = effects(B), notes = [];
  if (fx.crawl) notes.push('As duas pernas não sustentam: você se arrasta.'); else if (fx.limp) notes.push('Você está mancando.');
  if (fx.armR === 0) notes.push('O braço direito não segura nada.'); if (fx.sling) notes.push('O braço esquerdo está na tipoia.');
  if (fx.vision > 0) notes.push('A pancada na cabeça escurece a vista.'); if (bleeding(B)) notes.push('Você está sangrando. Enfaixe logo.');
  return {
    title: 'Corpo', cls: 'largo fichaP',
    intro: '<div class="ficha"><div><h3>Partes</h3><table class="corpo">' + rows + '<tr><td>Sangue</td><td class="' + (B.blood > .8 ? '' : B.blood > .5 ? 'meio' : 'ruim') + '">' + blood + '</td></tr></table>'
      + (notes.length ? '<p>' + notes.join(' ') + '</p>' : '')
      + '<p>Na mão: <b>' + WEAPONS[P.wpn].name.toLowerCase() + '</b>. Pano para enfaixar: ' + (P.rags > 0 ? 'dá para mais ' + P.rags + (P.rags > 1 ? ' faixas' : ' faixa') : 'acabou') + '.</p></div>'
      + '<div><h3>Atributos</h3><table class="corpo">' + ATTRS.map(k => line(ATTR_NAME[k], P.st[k])).join('') + '</table>'
      + '<h3>Habilidades</h3><table class="corpo">' + SKILLS.map(k => line(SKILL_NAME[k], P.st[k])).join('') + '</table></div></div>',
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
let upT = 0;
function showUp(msg) { const el = $('subiu'); el.textContent = msg; el.classList.add('on'); upT = 4; sfx.up(); }
let speakT = 0, speakWho = null;
function speak(who, text) { $('fala').textContent = text; $('fala').classList.add('on'); speakT = 5; speakWho = who; }

// ---------- lógica ----------
const DT = 1 / 60;
let lastStep = { kind: -1 };
function tick(dt) {
  pollInput(dt);
  if (I.pressed.ok || I.pressed.interact || I.pressed.pause || I.mx || I.my) ensureAudio();
  G.T += dt;
  // menus por cima de tudo (lembra quando, para o B que fechou o menu não virar esquiva)
  if (menuOpen() || G.mode !== 'jogo') G.lastUi = G.T;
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
  if (I.pressed.pause && !G.ko) { openMenu(pauseMenu); return; }
  if (I.pressed.sheet && !G.ko) { openMenu(sheetMenu); return; }
  if (I.pressed.map && !G.ko) { openMap(); return; }
  if (I.pressed.zoomIn) setZoomIdx(RD.zoomIdx - 1);
  if (I.pressed.zoomOut) { if (RD.zoomIdx >= 3) { openMap(); return; } setZoomIdx(RD.zoomIdx + 1); }
  G.t += dt; // 1 segundo = 1 minuto no mundo
  movePlayer(dt);
  npcTick(dt);
  // luta: cada lutador anda o passo dele; o guarda só pensa quando está perto
  const near = hyp(GUARD.x - P.x, GUARD.y - P.y) < 900;
  if (near) guardTick(GUARD, P, dt, H, G.T);
  for (const f of fighters) if (f === P || near) fightTick(f, dt, fighters, H);
  // ninguém fica em cima do outro: empurra de leve quem está perto demais
  if (near && P.lieA < .5 && GUARD.lieA < .5) {
    const dx = P.x - GUARD.x, dy = (P.y - GUARD.y) * 1.6, d = hyp(dx, dy);
    if (d < 28) { const k = Math.min(3, (28 - d) / 2), ux = d > .01 ? dx / d : 1, uy = d > .01 ? dy / d / 1.6 : 0; moveBy(P, ux * k / dt, uy * k / dt, dt); moveBy(GUARD, -ux * k / dt, -uy * k / dt, dt); }
  }
  if (P.run && P.moving) { trainP('atletismo', dt * .03); trainP('agilidade', dt * .004); }
  if (G.ko) koTick(dt);
  dangerRead(dt);
  // interação (coisas do lugar, coisas no chão, enfaixar)
  const it = G.ko || P.ko ? null : nearInter(P.x, P.y) || itemNear() || selfCare();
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
  if (upT > 0) { upT -= dt; if (upT <= 0) $('subiu').classList.remove('on'); }
  RD.shake *= Math.pow(.0005, dt);
  // sangue pingando de quem está sangrando
  for (const f of fighters) if (bleeding(f.body) && Math.random() < dt * (f.ko ? 1.2 : 2.5)) parts.push({ x: f.x + (Math.random() - .5) * (f.lieA > .5 ? 30 : 8), y: f.y - (f.lieA > .5 ? 2 : 0), vx: 0, vy: 0, life: 7, max: 7, c: Math.random() < .5 ? 0x6a1a12 : 0x8a2416, s: Math.random() < .3 ? 2 : 1, a: .9 });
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
  const fx = effects(P.body);
  if (P.ko || G.ko) { P.moving = false; P.run = false; P.vx = P.vy = 0; P.blocking = false; return; }
  const mx = I.mx, my = I.my, m = Math.hypot(mx, my);
  const foe = GUARD.ko ? null : GUARD;
  // ações de luta
  if (!P.crawl && (!P.act || P.act.k === 'band')) {
    if (I.pressed.dodge && G.T - (G.lastUi || 0) > .3) { if (P.act) P.act = null; if (startDodge(P, mx, my)) sfx.dodge(); }
    else if (I.pressed.attack || I.pressed.heavy) { if (P.act) P.act = null; startAttack(P, !!I.pressed.heavy, I.aim || (I.down.crouch ? 1 : 0), foe); }
  }
  P.blocking = !!I.down.block && !P.act && !P.crawl && (fx.armL > 0 || fx.armR > 0);
  if (P.blocking && foe && hyp(foe.x - P.x, foe.y - P.y) < 90) P.dir = dirOf(foe.x - P.x, foe.y - P.y);
  P.crouch = (!!I.down.crouch && !P.crawl) || P.dodging;
  // durante o golpe, a esquiva e o tropeço o corpo não obedece ao analógico
  const free = !P.act || P.act.k === 'band';
  const wantRun = free && I.down.run && !P.crouch && !P.blocking && fx.canRun && P.tired <= 0 && m > .3;
  let spd = P.crawl ? 18 * Math.min(1, m * 1.15) : (P.crouch ? 34 : wantRun ? 118 * (.9 + P.st.atletismo / 100 * .4) : 66) * Math.min(1, m * 1.15) * fx.spd;
  if (P.blocking) spd *= .45;
  P.run = wantRun;
  if (wantRun) { P.stam -= dt * .16; if (P.stam <= 0) { P.stam = 0; P.tired = 2.6; P.run = false; } }
  else stamTick(P, dt, P.blocking);
  P.moving = free && m > .15 && spd > 0;
  P.vx = P.moving ? mx / Math.max(m, 1) * spd : 0; P.vy = P.moving ? my / Math.max(m, 1) * spd : 0;
  if (P.moving) {
    if (P.act && P.act.k === 'band') { P.act = null; P.band = false; }
    if (!P.blocking) P.dir = dirOf(mx, my);
    if (P.crawl && Math.abs(mx) > .2) P.lieDir = mx < 0 ? -1 : 1;
    let nx = P.x + P.vx * dt, ny = P.y + P.vy * dt;
    // limite da Fase 1, com o motivo
    const cx = clamp(nx, LIMIT.x0, LIMIT.x1), cy = clamp(ny, LIMIT.y0, LIMIT.y1);
    if ((cx !== nx || cy !== ny) && G.limitT <= 0) { const why = limitReason(cx, cy); if (why) { toast(why, 3.5); G.limitT = 5; if (OPT.vib) vibrate(90, .25); } }
    nx = cx; ny = cy;
    if (!blocked(nx, P.y)) P.x = nx;
    if (!blocked(P.x, ny)) P.y = ny;
    const oldPh = P.ph;
    P.ph += dt * (P.crawl ? 3.2 : spd * .105);
    // passos: som e poeira no apoio de cada pé
    if (Math.floor(oldPh / Math.PI) !== Math.floor(P.ph / Math.PI)) {
      const k = kindAt(P.x, P.y);
      stepSound(k, P.crouch || P.crawl);
      if (OPT.poeira && !P.crouch && (P.run || P.crawl || Math.random() < .35)) dust(P.x, P.y, -P.vx * .2, k, P.run);
    }
  } else {
    // a esquiva e o tropeço também mexem no lugar: respeita o limite
    P.x = clamp(P.x, LIMIT.x0, LIMIT.x1); P.y = clamp(P.y, LIMIT.y0, LIMIT.y1);
  }
  P.scarf += dt * (3 + WIND.s * 3);
}
const trainP = (k, amt, r = 1) => { const m = train(P.st, k, amt, r); if (m) showUp(m); if (k === 'resistencia') refreshMax(P.body, P.st); return true; };

// ---------- ganchos da luta (faísca, som, tremida, avisos) ----------
const PART_SAY = { pernaE: 'Minha perna…', pernaD: 'Minha perna… não firma.', bracoE: 'Meu braço…', bracoD: 'Não sinto a mão.', cabeca: 'Tá tudo rodando…' };
function sparks(x, y, n, c, sp) { for (let i = 0; i < n && parts.length < 760; i++) { const a = Math.random() * 6.283, v = sp * (.4 + Math.random() * .8); parts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - sp * .4, life: .35, max: .35, c, s: Math.random() < .3 ? 2 : 1, g: 260 }); } }
const CNT = { hit: 0, block: 0, miss: 0, dodge: 0, pHit: 0, gHit: 0 };
const H = {
  swing: (f, heavy) => { if (near2(f)) sfx.swing(heavy); },
  hit: (att, def, info) => {
    CNT.hit++; if (att === P) CNT.pHit++; else CNT.gHit++;
    const y = def.y - (info.part === 'cabeca' ? 52 : info.part.startsWith('perna') ? 14 : 34);
    sparks(def.x, y, info.heavy ? 9 : 5, 0xfff0c8, 70);
    if (info.cut) sparks(def.x, y, 6, 0x8a2416, 50);
    if (near2(def)) sfx.hit(info.heavy, att.wpn === 'porrete');
    if (att === P || def === P) { RD.shake = Math.max(RD.shake, info.heavy ? 3 : 1.6); if (OPT.vib) vibrate(info.heavy ? 160 : 80, def === P ? .8 : .45); }
    if (def === P) { const q = P.body.p[info.part]; if (q.dis && !q.said && PART_SAY[info.part]) { q.said = true; speak(P, PART_SAY[info.part]); } }
  },
  block: (att, def, info) => {
    CNT.block++;
    sparks(def.x + (att.x - def.x) * .3, def.y - 40, info.broke ? 8 : 4, 0xffffff, 60);
    if (near2(def)) sfx.block(info.heavy);
    if (att === P || def === P) { RD.shake = Math.max(RD.shake, info.broke ? 2.2 : .8); if (OPT.vib) vibrate(60, .3); }
  },
  miss: f => { CNT.miss++; if (near2(f)) sfx.miss(); },
  dodge: () => { CNT.dodge++; sfx.dodge(); },
  ko: (f, by) => {
    f.lieDir = by ? (by.x > f.x ? -1 : 1) : 1;
    if (near2(f)) sfx.fall();
    if (f === P) startBlackout(by);
    else { f.koTime = 80 + Math.random() * 40; if (f.wpn !== 'punho') H.drop(f); }
  },
  drop: f => {
    // cai um pouco abaixo de quem soltou, para não sumir debaixo do corpo deitado
    ITEMS.push({ k: f.wpn, x: f.x - (f.lieDir || 1) * 12, y: f.y + 16 });
    f.wpn = 'punho';
    if (f === P) toast('O porrete escapa da sua mão.', 3);
  },
  up: (msg, f) => { if (f === P) showUp(msg); },
  say: (f, text) => { if (hyp(f.x - P.x, f.y - P.y) < 400) speak(f, text); },
  bandaged: f => {
    const k = bandageWorst(f.body, f.st.socorros);
    if (k) { f.rags--; sfx.rip(); trainP('socorros', .6); toast('Você amarra um trapo ' + (k === 'cabeca' ? 'na cabeça' : k === 'tronco' ? 'em volta do tronco' : 'no ' + PART_NAME[k].toLowerCase()) + '.' + (f.rags <= 0 ? ' Era o último pedaço de pano.' : ''), 3.5); }
  },
};
const near2 = f => hyp(f.x - P.x, f.y - P.y) < 500;

// coisas no chão e cuidar de si
function itemNear() {
  for (const it of ITEMS) if (hyp(it.x - P.x, it.y - P.y) < 26) return { id: 'item', item: it, label: 'Pegar o ' + (it.k === 'porrete' ? 'porrete' : it.k) };
  return null;
}
function selfCare() {
  if (P.act || P.crawl && !bleeding(P.body)) return null;
  const need = bleeding(P.body) || PARTS.some(k => !P.body.p[k].band && frac(P.body.p[k]) < .6);
  if (!need) return null;
  if (P.rags <= 0) return bleeding(P.body) ? { id: 'semPano', label: 'Sem pano para enfaixar' } : null;
  return { id: 'enfaixar', label: 'Enfaixar' + (bleeding(P.body) ? ' (sangrando)' : '') };
}
// ler o perigo antes de lutar: o fugitivo comenta ao ver o guarda
function dangerRead(dt) {
  P.readT -= dt;
  if (P.readT > 0 || GUARD.ko || GUARD.state !== 'posto' || P.ko) return;
  const d = hyp(GUARD.x - P.x, GUARD.y - P.y); if (d > 230) return;
  const r = power(GUARD.st) / power(P.st) + (GUARD.wpn !== 'punho' && P.wpn === 'punho' ? .25 : 0) - (effects(GUARD.body).limp ? .2 : 0);
  speak(P, r > 1.6 ? 'Esse aí é demais para mim. Melhor passar agachado.' : r > 1.1 ? 'Um guarda das Correntes, de porrete. Vai ser difícil.' : 'Ele parece cansado. Dá para encarar.');
  P.readT = 120;
  if (!G.fightTip) { G.fightTip = true; setTimeout(() => toast(I.device === 'pad' ? 'A golpe · X forte · RB bloquear · B esquivar · LB agachar' : 'J golpe · K forte · L bloquear · Espaço esquivar · Ctrl agachar', 6), 2200); }
}

// ---------- desmaio ----------
function startBlackout(by) {
  G.ko = { t: 0, by, woke: false };
  P.blocking = false; P.run = false;
  if (OPT.vib) vibrate(400, 1);
}
function koTick(dt) {
  const k = G.ko; k.t += dt;
  const el = $('apagao');
  if (k.t > 1.2 && !el.classList.contains('on')) { el.classList.add('on'); $('apagaoTexto').textContent = 'Tudo escurece.'; el.classList.add('texto'); }
  if (k.t > 4 && !k.woke) {
    k.woke = true;
    // horas depois: o corpo para de sangrar sozinho, a cabeça e o tronco voltam o bastante para levantar
    G.t += 150 + Math.random() * 90;
    for (const n of PARTS) { const q = P.body.p[n]; q.bleed = 0; if (n === 'cabeca' || n === 'tronco') { q.hp = Math.max(q.hp, q.max * .3); q.dis = false; } }
    P.body.blood = Math.max(P.body.blood, .45); P.stam = .5; P.body.calm = 10;
    let txt = 'Horas depois, você acorda com a boca cheia de areia. O corpo inteiro dói.';
    if (k.by === GUARD) {
      // o guarda voltou para o posto; se você caiu perto dele, você se arrastou para longe antes de apagar de vez
      if (GUARD.ko) GUARD.koT = GUARD.koTime; else { GUARD.state = 'posto'; GUARD.x = G_HOME.x; GUARD.y = G_HOME.y; GUARD.act = null; GUARD.blocking = false; }
      if (hyp(P.x - G_HOME.x, P.y - G_HOME.y) < 260) { P.x = START.x + 30; P.y = START.y + 20; cam.x = P.x; cam.y = P.y; txt += ' Você se arrastou para longe do guarda antes de apagar.'; }
      txt += ' Ele voltou para perto do fogo.';
    }
    $('apagaoTexto').textContent = txt;
  }
  if (k.t > 9 || (k.woke && k.t > 5.5 && (I.pressed.ok || I.pressed.interact || I.pressed.attack))) {
    $('apagao').className = '';
    P.ko = false; getUp(P); G.ko = null; P.readT = 30;
  }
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
  else if (it.id === 'item') {
    if (P.body.p.bracoD.dis) { toast('O braço direito não fecha a mão.', 3); return; }
    if (P.wpn !== 'punho') ITEMS.push({ k: P.wpn, x: P.x + 10, y: P.y + 6 });
    ITEMS.splice(ITEMS.indexOf(it.item), 1); P.wpn = it.item.k; sfx.block(false);
    toast('Você pega o porrete. Pesado, com pregos na ponta. Agora sua mão bate mais forte.', 4);
  }
  else if (it.id === 'enfaixar') { if (startBandage(P)) toast('Você rasga um pedaço da roupa…', 2); }
  else if (it.id === 'semPano') toast('Não sobrou pano. Precisa de bandagem.', 3);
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
    parts, dyn: tumbleDyn().concat(ITEMS.map(i => ({ spr: i.k, x: i.x, y: i.y, ax: 13, ay: 7 }))), player: inGame ? P : null,
  };
  render(st, T);
  // balão de fala segue quem fala
  if (speakT > 0 && speakWho) { const [sx, sy] = toScreen(speakWho.x, speakWho.y - 78); const f = $('fala'); f.style.left = Math.round(sx) + 'px'; f.style.top = Math.round(sy) + 'px'; }
  // fôlego: só aparece quando está abaixo do máximo, sem números
  const fb = $('folego');
  const show = G.mode === 'jogo' && !P.ko && (P.stam < effects(P.body).stamMax - .005 || P.tired > 0);
  fb.classList.toggle('on', show);
  // cabeça ferida escurece a vista; pouco sangue avermelha a borda
  const fxp = effects(P.body), play = G.mode === 'jogo';
  $('ferida').style.opacity = play ? (fxp.vision * .8).toFixed(2) : 0;
  $('sangue').style.opacity = play && P.body.blood < .6 ? ((.6 - P.body.blood) * 2.2 * (.75 + .25 * Math.sin(G.T * 4))).toFixed(2) : 0;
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
    G, P, NPC, GUARD, ITEMS, CNT, RD, OPT, MENU, frameTimes, OBJ, LIGHTS, tumbles, effects,
    hurt: (part, frac2, cut) => { const q = P.body.p[part]; q.hp = q.max * frac2; q.dis = q.hp <= 0; if (cut) q.bleed = .004; P.body.calm = 0; },
    guardHome: () => { P.x = G_HOME.x - 120; P.y = G_HOME.y; cam.x = P.x; cam.y = P.y; },
    resetGuard,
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
