// Rahal: o jogo em si. Carrega tudo, roda a lógica em passos fixos de 1/60 s e desenha um quadro por vez.
// Estados: 'carregando', 'titulo', 'jogo', 'mapa', 'mirante'. Menus (pausa, opções, saves) ficam por cima.
import { VERSION, TS, MW, MH, clamp, lerp, hyp } from './core.js?v=0.4.0';
import { buildSprites, SPR } from './sprites.js?v=0.4.0';
import { buildWorld, blocked, LIMIT, limitReason, nearInter, INTER, BLD, ROOFS, TALL, OBJ, LIGHTS, losClear, isLowT, JUNK } from './mundo.js?v=0.4.0';
import { initRender, render, RD, setZoomIdx, zoomTick, toScreen, chunkReady, kinds } from './render.js?v=0.4.0';
import { initInput, pollInput, I, btn, vibrate, _devKey } from './entrada.js?v=0.4.0';
import { ensureAudio, applyVolumes, VOL, windTick, step as stepSound, radioNoise, sfx } from './som.js?v=0.4.0';
import { OPT, loadOpts, saveOpts, NSLOTS, slotInfo, writeSlot, readSlot, lastSlot, exportSlot, importText, packBits, unpackBits } from './salvar.js?v=0.4.0';
import { hourOf, dayOf, periodName, darkAt } from './hora.js?v=0.4.0';
import { START, PLACES, regionAt, MESA, MINE_START, CHAIN_ANCHOR, mineTile, inMineBlock, inDoorway } from './lugares.js?v=0.4.0';
import { kindAt } from './terreno.js?v=0.4.0';
import { ambientTick, parts, tumbleDyn, dust, WIND, tumbles } from './ambiente.js?v=0.4.0';
import { disc, reveal, drawMap, DW, DH } from './mapa.js?v=0.4.0';
import { paintMirante } from './gigantes.js?v=0.4.0';
import { FUGITIVO, MORADOR, GUARDA, PRESOS, MORTO, WANDER } from './pessoa.js?v=0.4.0';
import { ITEMS as ITM, mkItem, newInv, addItem, countOf, spend, findItem, loadKg, capKg, loadFx, armorOf, eqAll, newNeeds, needsTick, needsFx, needWord, SHOPS, shopInv, packInv, unpackInv, comArtigo, nomeDe } from './itens.js?v=0.4.0';
import { BAG, openBag, closeBag, bagInput, draw as drawBag } from './mochila.js?v=0.4.0';
import { buildIcons, mkJunk } from './icones.js?v=0.4.0';
import { newStats, newBody, effects, bleeding, bandageWorst, splintWorst, clinicHeal, damageOf, train, power, packBody, unpackBody, refreshMax, frac, stateOf, PARTS, PART_NAME, STATE_NAME, ATTRS, ATTR_NAME, SKILLS, SKILL_NAME, WEAPONS } from './corpo.js?v=0.4.0';
import { startAttack, startDodge, startBandage, fightTick, guardTick, stamTick, getUp, dirOf, moveBy } from './luta.js?v=0.4.0';
import { inMineArea, isUnder, MINE_GUARDS, RONDA, SENT, newGuardsMine, resetMineGuards, PRISONERS, DEAD, prisonerTick, PRISON_LINES, lanternTick } from './mina.js?v=0.4.0';
import { openMenu, replaceMenu, closeMenu, closeAll, menuOpen, menuInput, refresh, MENU } from './menus.js?v=0.4.0';

const $ = id => document.getElementById(id);
const DEV = location.hash.includes('dev');

// ---------- estado ----------
const G = { mode: 'carregando', t: 6.6 * 60, slot: 0, seen: [], giants: false, place: null, region: null, T: 0, revealT: 0, limitT: 0, started: false,
  // fuga: 'intro' (acorrentado no começo), 'preso' (pego de volta), 'solto' (livre dentro da mina), 'fora' (já saiu)
  fuga: 'fora', flags: {}, under: 0, wasIn: false, bellT: 70, intro: null, capt: 0, lowT: 0,
  shops: {}, needSaid: {}, nfx: { heal: 1, stam: 1, stamMax: 1 } };
// o fugitivo começa fraco: anos de mina deixaram o corpo duro, mas sem treino de luta
const P_STATS = { forca: 10, agilidade: 11, resistencia: 12, desarmado: 8, pesadas: 5, bloqueio: 6, esquiva: 8, atletismo: 8, socorros: 5 };
const P = { x: START.x, y: START.y, dir: 'd', ph: 0, moving: false, run: false, crouch: false, tired: 0, stam: 1, pal: FUGITIVO, palId: 'fug', scarf: 0, vx: 0, vy: 0,
  team: 'p', st: newStats(P_STATS), body: null, wpn: 'punho', act: null, ko: false, lieA: 0, lieDir: 1, blocking: false, readT: 0, chain: null, radio: false,
  // mochila em grade, roupa por partes, sucata e as necessidades do corpo
  inv: newInv(), eq: {}, sucata: 0, need: newNeeds() };
P.body = newBody(P.st);
P.armor = part => armorOf(P.eq, part);
// pano para enfaixar: trapos e bandagens na mochila
const ragsOf = () => countOf(P.inv, 'trapos') + countOf(P.inv, 'bandagem');
Object.defineProperty(P, 'rags', { get: ragsOf }); // só leitura (testes e ficha)
// o desenho do fugitivo muda com a roupa que ele veste
const WEAR = {
  lenco: { wrap: '#3e6a6e' }, chapeu: { hat: '#6a4428', band: '#3a2416' }, colete: { poncho: '#7a5232' },
  calca: { pants: '#82825e', patch: '#6a6a4e' }, botas: { boot: '#3a2416' }, lona: { pack: '#6a6a4e', roll: '#82825e' }, couro: { pack: '#5a3a22', roll: '#8a5e3e' },
};
function syncPal() {
  const pal = Object.assign({}, FUGITIVO); let id = 'fug';
  for (const k of ['cabeca', 'tronco', 'pernas', 'pes', 'mochila']) { const it = P.eq[k]; if (it && WEAR[it]) { Object.assign(pal, WEAR[it]); id += '.' + it; } }
  P.pal = pal; P.palId = id;
}
// peso da mochila agora
const loadNow = () => loadFx(loadKg(P.inv, eqAll(P)), capKg(P.st));
// guarda um item; se não couber, cai no chão aos pés
function giveItem(it, quiet) {
  if (addItem(P.inv, it)) return true;
  dropGround(it); if (!quiet) toast('Não cabe na mochila. Ficou no chão.', 3); return false;
}
function dropGround(it) {
  const a = Math.random() * 6.283;
  const e = { k: it.id, x: P.x + Math.cos(a) * 14, y: P.y + 8 + Math.sin(a) * 6 };
  const d = ITM[it.id]; if (d.max || d.goles) e.d = { q: it.q, agua: it.agua || 0 };
  ITEMS.push(e);
}
const NPC = { x: 152.5 * TS, y: 139 * TS, dir: 'd', ph: 0, moving: false, pal: MORADOR, palId: 'mor', npc: 1, scarf: 1, line: 0 };
// quem vende, quem aluga cama e quem cura (por enquanto ficam no lugar; a rotina entra na parte B)
const V = (id, x, y, pal, extra) => Object.assign({ id, x: x * TS, y: y * TS, dir: 'd', ph: 0, moving: false, pal, palId: id, npc: 1, scarf: 0, line: 0 }, extra);
const VENDORS = [
  V('zuleica', 141.5, 140.7, Object.assign({}, WANDER, { skin: '#a8724c', hair: '#4a3020', hat: null, wrap: '#c8a070', scarf: '#c8553d', poncho: '#7a4a6e', pack: null, roll: null }), { shop: 'posto', who: 'Zuleica', hello: ['Água, pão, pano. O que precisar, tem.', 'Sucata na mão, mercadoria na mão.', 'Do jeito que você chegou, precisa de tudo, hein?'] }),
  V('celeste', 291, 175.2, Object.assign({}, WANDER, { skin: '#6e4a32', hair: '#d8d0c0', hat: '#c8b080', band: '#8a2e22', scarf: '#d8a040', poncho: '#3e6a6e', pack: null, roll: null }), { shop: 'mercado', who: 'Dona Celeste', hello: ['Tâmara fresca, colete de couro, mochila boa. Escolha.', 'Aqui na Cisterna ninguém passa sede, mas fome passa.'] }),
  V('dona', 289.3, 188.0, Object.assign({}, MORADOR, { skin: '#c49068', hair: '#2a1c12', goggles: 0, scarf: '#8a2e22', poncho: '#8e5634', pack: null, roll: null }), { bed: 1, hello: ['Cama limpa, porta que tranca. Quinze de sucata a noite.'] }),
  V('curandeira', 298.4, 193.6, Object.assign({}, WANDER, { skin: '#8a5a3a', hair: '#1a120c', hat: null, wrap: '#e0d0b0', scarf: '#5a7a3a', poncho: '#e0d0b0', pack: null, roll: null }), { clinic: 1, hello: ['Senta aí. Deixa eu ver esse estrago.'] }),
];
// o guarda das Correntes: sonolento, mal treinado, mas com um porrete cravejado
const G_HOME = { x: 46 * TS, y: 80.3 * TS };
const G_STATS = { forca: 16, agilidade: 13, resistencia: 17, desarmado: 10, pesadas: 15, bloqueio: 12, esquiva: 7 };
const GUARD = { x: G_HOME.x, y: G_HOME.y, home: G_HOME, dir: 'r', ph: 0, moving: false, pal: GUARDA, palId: 'gua', npc: 1, scarf: 2, vx: 0, vy: 0,
  team: 'c', st: newStats(G_STATS), body: null, wpn: 'porrete', act: null, ko: false, lieA: 0, lieDir: 1, blocking: false, stam: 1, tired: 0, state: 'posto', koT: 0, koTime: 90, seed: 3, met: false,
  homeDir: 'r', leash: 330, cone: false };
GUARD.body = newBody(GUARD.st);
newGuardsMine();
const GUARDS = [GUARD, ...MINE_GUARDS];
const people = [P, NPC, ...VENDORS, ...GUARDS, ...PRISONERS, DEAD];
const fighters = [P, ...GUARDS];
const ITEMS = []; // coisas caídas no chão: { k: 'porrete', x, y }
const cam = { x: START.x, y: START.y };
const NPC_LINES = [
  'Fugiu da mina, né? Pelas correntes no pulso. Fica tranquilo, aqui ninguém pergunta.',
  'A estrada velha vai até a Cisterna, a leste. Lá tem poço.',
  'Sobe na caixa-d\'água do norte. De lá dá pra ver os três gigantes.',
  'No leste a Ferrugem fechou a estrada. Não chega perto da barreira.',
];

// ---------- entrada no jogo ----------
// novo jogo: você acorda acorrentado na galeria da mina. (fora = true só nas ferramentas de teste: começa do lado de fora)
function newGame(slot, fora) {
  G.slot = slot; G.t = 6.6 * 60; G.seen = []; G.giants = false; G.place = null; G.region = null; G.started = true;
  G.flags = {}; G.capt = 0; G.bellT = 70; G.fightTip = false; G.shops = {}; G.needSaid = {};
  disc.fill(0);
  const at = fora ? START : MINE_START;
  Object.assign(P, { x: at.x, y: at.y, dir: 'd', stam: 1, tired: 0, vx: 0, vy: 0, st: newStats(P_STATS), wpn: 'punho', act: null, ko: false, lieA: 0, blocking: false, readT: 0, radio: !!fora, chain: null });
  P.body = newBody(P.st);
  // anos de mina: com um pouco de fome, sede e sono desde o começo
  P.inv = newInv(); P.eq = {}; P.sucata = fora ? 12 : 0; P.need = Object.assign(newNeeds(), { fome: .3, sede: .25, sono: .2 });
  addItem(P.inv, mkItem('trapos', 3)); if (fora) addItem(P.inv, mkItem('radio'));
  syncPal();
  resetGuard(); resetMineGuards(); ITEMS.length = 0; placeMineItems(); G.ko = null; $('apagao').className = '';
  for (const it of INTER) it.off = false;
  if (fora) { G.fuga = 'fora'; G.flags.radio = 1; G.under = 0; G.wasIn = false; G.intro = null; }
  else { G.fuga = 'intro'; P.chain = { x: CHAIN_ANCHOR.x, y: CHAIN_ANCHOR.y, prog: 0 }; G.under = 1; G.wasIn = true; G.intro = { t: 0, step: 0 }; }
  syncInter();
  cam.x = P.x; cam.y = P.y; setZoomIdx(fora ? 1 : 0); RD.zoom = RD.zoomTarget;
  reveal(P.x, P.y, fora ? 12 : 7, !!fora);
  closeAll(); setMode('jogo');
  if (slot) doSave(slot, true);
  if (fora) setTimeout(() => toast('Você escapou da mina. Siga a trilha para o sul até a estrada velha.', 6), 1400);
  else { const el = $('apagao'); el.className = 'on texto'; $('apagaoTexto').textContent = 'Mina das Correntes. Você não sabe mais há quanto tempo está aqui embaixo.'; }
}
// coisas da mina que ficam no chão no começo (a picareta do depósito)
function placeMineItems() { if (!G.flags.picareta) ITEMS.push({ k: 'picareta', x: 36.3 * TS, y: 27.3 * TS, mina: 1 }); }
// liga e desliga as interações que só valem uma vez
function syncInter() {
  for (const it of INTER) {
    if (it.id === 'morto') it.off = !!G.flags.radio;
    if (it.id === 'trapos') it.off = !!G.flags.trapos;
  }
}
function resetGuard() {
  Object.assign(GUARD, { x: G_HOME.x, y: G_HOME.y, home: G_HOME, dir: 'r', st: newStats(G_STATS), wpn: 'porrete', act: null, ko: false, lieA: 0, blocking: false, stam: 1, tired: 0, state: 'posto', koT: 0, met: false, hear: null, path: null, mark: '', lastSeen: null, lostT: 9 });
  GUARD.body = newBody(GUARD.st);
}
const round2 = o => { const r = {}; for (const k in o) r[k] = Math.round(o[k] * 100) / 100; return r; };
function saveData() {
  const pl = PLACES.find(p => p.id === G.place);
  return {
    x: Math.round(P.x), y: Math.round(P.y), dir: P.dir, t: G.t, disc: packBits(disc), seen: G.seen.slice(), giants: G.giants, zoomIdx: RD.zoomIdx, place: pl ? pl.name : (G.region ? G.region.name : 'Planície de Sal'), day: dayOf(G.t),
    corpo: packBody(P.body), st: round2(P.st), wpn: P.wpn, chao: ITEMS.map(i => [i.k, Math.round(i.x), Math.round(i.y)]),
    fuga: G.fuga === 'intro' ? 'preso' : G.fuga, corrente: P.chain ? [Math.round(P.chain.x), Math.round(P.chain.y), Math.round(P.chain.prog * 100) / 100] : null,
    radio: P.radio, flags: Object.assign({}, G.flags), capt: G.capt,
    inv: packInv(P.inv), eq: Object.assign({}, P.eq), sucata: P.sucata, need: round2(P.need),
    lojas: Object.fromEntries(Object.entries(G.shops).map(([k, v]) => [k, { dia: v.day, inv: packInv(v.inv) }])),
    chaoD: ITEMS.map(i => i.d ? [i.d.q || 1, i.d.agua || 0] : 0),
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
  P.wpn = WEAPONS[s.wpn] ? s.wpn : 'punho';
  P.inv = unpackInv(s.inv); P.eq = {}; for (const k in s.eq || {}) if (ITM[s.eq[k]]) P.eq[k] = s.eq[k];
  P.sucata = Math.max(0, s.sucata | 0); P.need = Object.assign(newNeeds(), s.need || {});
  G.shops = {}; for (const k in s.lojas || {}) if (SHOPS[k]) G.shops[k] = { day: s.lojas[k].dia, inv: unpackInv(s.lojas[k].inv) };
  G.needSaid = {}; syncPal();
  // quem salvou desacordado acorda inteiro o bastante para levantar
  for (const k of ['cabeca', 'tronco']) { const q = P.body.p[k]; if (q.hp <= 0) { q.hp = q.max * .3; q.dis = false; } }
  if (P.body.blood < .3) P.body.blood = .4;
  resetGuard(); resetMineGuards(); ITEMS.length = 0;
  (s.chao || []).forEach((a, i) => { if (!ITM[a[0]] && !WEAPONS[a[0]]) return; const e = { k: a[0], x: a[1], y: a[2] }; const dd = (s.chaoD || [])[i]; if (dd) e.d = { q: dd[0], agua: dd[1] }; ITEMS.push(e); });
  // o porrete que está com você (ou no chão) saiu de algum guarda: primeiro o da trilha, depois o do salão
  let clubs = (P.wpn === 'porrete' ? 1 : 0) + ITEMS.filter(i => i.k === 'porrete').length;
  if (clubs > 0) { GUARD.wpn = 'punho'; clubs--; } if (clubs > 0) SENT.wpn = 'punho';
  G.fuga = s.fuga || 'fora'; G.flags = Object.assign({}, s.flags || {}); G.capt = s.capt || 0; P.radio = !!s.radio;
  P.chain = s.corrente ? { x: s.corrente[0], y: s.corrente[1], prog: s.corrente[2] || 0 } : null;
  G.intro = null; G.bellT = 70; G.under = isUnder(P) ? 1 : 0; G.wasIn = G.under > .5;
  for (const it of INTER) it.off = false; syncInter();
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
      { label: 'Mochila', act: () => { closeAll(); openPlayerBag(); } },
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
    ['Mochila', 'Tab ou I', 'Select'], ['Na mochila: pegar e soltar', 'Enter ou clique', 'A'], ['Na mochila: usar, vestir, comprar, vender', 'U ou clique direito', 'X'], ['Na mochila: largar no chão', 'G', 'Y'],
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
  const talas = PARTS.filter(k => B.p[k].tala).map(k => PART_NAME[k].toLowerCase()); if (talas.length) notes.push('Tala: ' + talas.join(' e ') + '.');
  return {
    title: 'Corpo', cls: 'largo fichaP',
    intro: '<div class="ficha"><div><h3>Partes</h3><table class="corpo">' + rows + '<tr><td>Sangue</td><td class="' + (B.blood > .8 ? '' : B.blood > .5 ? 'meio' : 'ruim') + '">' + blood + '</td></tr></table>'
      + (notes.length ? '<p>' + notes.join(' ') + '</p>' : '')
      + '<p>Na mão: <b>' + WEAPONS[P.wpn].name.toLowerCase() + '</b>.' + (P.radio ? ' No bolso, um rádio velho.' : '') + (P.chain ? ' Uma corrente prende você à parede.' : '') + ' Pano para enfaixar: ' + (ragsOf() > 0 ? 'dá para mais ' + ragsOf() + (ragsOf() > 1 ? ' faixas' : ' faixa') : 'acabou') + '.</p>'
      + '<p>Você está ' + ['fome', 'sede', 'sono'].map(k => needWord(k, P.need[k])).join(', ').replace(/, ([^,]*)$/, ' e $1') + '. Sucata: <b>' + P.sucata + '</b>.</p></div>'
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
  if (menuOpen() || BAG.open || G.mode !== 'jogo') G.lastUi = G.T;
  if (menuOpen()) { menuInput(); if (G.mode === 'titulo') idleWorld(dt); return; }
  // mochila e loja: o mundo espera
  if (BAG.open) { bagInput(dt); if (!BAG.open) afterBag(); return; }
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
  if (fadeTick(dt)) return; // dormindo ou na clínica: a tela escura passa e volta
  if (I.pressed.pause && !G.ko) { openMenu(pauseMenu); return; }
  if (I.pressed.sheet && !G.ko) { openMenu(sheetMenu); return; }
  if (I.pressed.bag && !G.ko && !P.ko) { openPlayerBag(); return; }
  if (I.pressed.map && !G.ko) { openMap(); return; }
  if (I.pressed.zoomIn) setZoomIdx(RD.zoomIdx - 1);
  if (I.pressed.zoomOut) { if (RD.zoomIdx >= 3) { openMap(); return; } setZoomIdx(RD.zoomIdx + 1); }
  G.t += dt; // 1 segundo = 1 minuto no mundo
  needsStep(dt);
  movePlayer(dt);
  npcTick(dt);
  mineTick(dt);
  // luta: cada lutador anda o passo dele; os guardas só pensam quando estão perto
  fightTick(P, dt, fighters, H);
  for (const g of GUARDS) {
    g.near = hyp(g.x - P.x, g.y - P.y) < 1100;
    if (!g.near) continue;
    guardTick(g, P, dt, H, G.T, GCTX);
    fightTick(g, dt, fighters, H);
  }
  // ninguém fica em cima do outro: empurra de leve quem está perto demais
  for (let i = 0; i < fighters.length; i++) for (let j = i + 1; j < fighters.length; j++) {
    const a = fighters[i], b = fighters[j];
    if (a.lieA >= .5 || b.lieA >= .5 || (a !== P && !a.near) || (b !== P && !b.near)) continue;
    const dx = a.x - b.x, dy = (a.y - b.y) * 1.6, d = hyp(dx, dy);
    if (d < 28) { const k = Math.min(3, (28 - d) / 2), ux = d > .01 ? dx / d : 1, uy = d > .01 ? dy / d / 1.6 : 0; moveBy(a, ux * k / dt, uy * k / dt, dt); moveBy(b, -ux * k / dt, -uy * k / dt, dt); }
  }
  if (P.run && P.moving) { trainP('atletismo', dt * .03); trainP('agilidade', dt * .004); }
  if (G.ko) koTick(dt);
  dangerRead(dt);
  // interação (coisas do lugar, coisas no chão, enfaixar)
  const it = G.ko || P.ko || (G.intro && G.intro.t < 3.4) ? null : chainCare() || nearInter(P.x, P.y) || prisonerNear() || itemNear() || selfCare();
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
  if (G.under > .5) indoor = true;
  G.indoor = indoor;
  ambientTick(dt, G.T, cam, RD.viewW || 640, RD.viewH || 360, people, indoor);
  windTick(WIND.s, indoor);
  // mapa: descobre em volta
  G.revealT -= dt; if (G.revealT <= 0) { G.revealT = .25; reveal(P.x, P.y, G.under > .5 ? 7 : 11, G.under <= .5); }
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
  if (P.ko || G.ko || (G.intro && G.intro.t < 3.4)) { P.moving = false; P.run = false; P.vx = P.vy = 0; P.blocking = false; return; }
  const mx = I.mx, my = I.my, m = Math.hypot(mx, my);
  let foe = null, fd = 120; for (const g of GUARDS) { if (g.ko) continue; const d = hyp(g.x - P.x, g.y - P.y); if (d < fd) { fd = d; foe = g; } }
  // ações de luta
  if (!P.crawl && (!P.act || P.act.k === 'band')) {
    if (I.pressed.dodge && G.T - (G.lastUi || 0) > .3) { if (P.act) P.act = null; if (startDodge(P, mx, my)) sfx.dodge(); }
    else if (I.pressed.attack || I.pressed.heavy) { if (P.act) P.act = null; startAttack(P, !!I.pressed.heavy, I.aim || (I.down.crouch ? 1 : 0), foe); }
  }
  P.blocking = !!I.down.block && !P.act && !P.crawl && (fx.armL > 0 || fx.armR > 0);
  if (P.blocking && foe && hyp(foe.x - P.x, foe.y - P.y) < 90) P.dir = dirOf(foe.x - P.x, foe.y - P.y);
  // na fresta baixa não dá para levantar
  const onLow = isLowT(Math.floor(P.x / TS), Math.floor(P.y / TS));
  P.crouch = (!!I.down.crouch && !P.crawl) || P.dodging || (onLow && !P.crawl);
  // durante o golpe, a esquiva e o tropeço o corpo não obedece ao analógico
  const free = !P.act || P.act.k === 'band';
  const load = loadNow();
  const wantRun = free && I.down.run && !P.crouch && !P.blocking && fx.canRun && load.canRun && P.tired <= 0 && m > .3;
  if (I.down.run && !load.canRun && m > .3 && G.T - (G.heavySaid || -99) > 20) { G.heavySaid = G.T; toast('A mochila pesa demais para correr.', 3); }
  let spd = P.crawl ? 18 * Math.min(1, m * 1.15) : (P.crouch ? 34 : wantRun ? 118 * (.9 + P.st.atletismo / 100 * .4) : 66) * Math.min(1, m * 1.15) * fx.spd * load.spd;
  if (P.blocking) spd *= .45;
  P.run = wantRun;
  if (wantRun) { P.stam -= dt * .16; if (P.stam <= 0) { P.stam = 0; P.tired = 2.6; P.run = false; } }
  else { const s0 = P.stam; stamTick(P, dt, P.blocking); if (P.stam > s0) P.stam = s0 + (P.stam - s0) * G.nfx.stam; P.stam = Math.min(P.stam, Math.max(s0, fx.stamMax * G.nfx.stamMax)); }
  P.moving = free && m > .15 && spd > 0;
  P.vx = P.moving ? mx / Math.max(m, 1) * spd : 0; P.vy = P.moving ? my / Math.max(m, 1) * spd : 0;
  if (P.moving && load.r > .6) trainP('forca', dt * .006 * load.r);
  if (P.moving) {
    if (P.act && (P.act.k === 'band' || P.act.k === 'cata')) { P.act = null; P.band = false; }
    if (!P.blocking) P.dir = dirOf(mx, my);
    if (P.crawl && Math.abs(mx) > .2) P.lieDir = mx < 0 ? -1 : 1;
    let nx = P.x + P.vx * dt, ny = P.y + P.vy * dt;
    // limite da Fase 1, com o motivo
    const cx = clamp(nx, LIMIT.x0, LIMIT.x1), cy = clamp(ny, LIMIT.y0, LIMIT.y1);
    if ((cx !== nx || cy !== ny) && G.limitT <= 0) { const why = limitReason(cx, cy); if (why) { toast(why, 3.5); G.limitT = 5; if (OPT.vib) vibrate(90, .25); } }
    nx = cx; ny = cy;
    const lowOk = P.crouch || P.crawl;
    if (!blocked(nx, P.y, 6, lowOk)) P.x = nx; else if (!lowOk && !blocked(nx, P.y, 6, true)) lowHint();
    if (!blocked(P.x, ny, 6, lowOk)) P.y = ny; else if (!lowOk && !blocked(P.x, ny, 6, true)) lowHint();
    // acorrentado: a corrente só deixa ir até um pouco longe da argola
    if (P.chain) { const ax = P.chain.x, ay = P.chain.y + 20, dx = P.x - ax, dy = P.y - ay, d = hyp(dx, dy), L = 46; if (d > L) { P.x = ax + dx / d * L; P.y = ay + dy / d * L; } }
    const oldPh = P.ph;
    P.ph += dt * (P.crawl ? 3.2 : spd * .105);
    // passos: som e poeira no apoio de cada pé
    if (Math.floor(oldPh / Math.PI) !== Math.floor(P.ph / Math.PI)) {
      const k = kindAt(P.x, P.y);
      stepSound(k, P.crouch || P.crawl);
      // barulho: os guardas ouvem passos (correndo, de longe; agachado, nada)
      if (!P.crouch && !P.crawl) makeNoise(P.x, P.y, (P.run ? 230 : 58) * (G.under > .5 ? 1.25 : 1));
      if (OPT.poeira && !P.crouch && (P.run || P.crawl || Math.random() < .35)) dust(P.x, P.y, -P.vx * .2, k, P.run);
    }
  } else {
    // a esquiva e o tropeço também mexem no lugar: respeita o limite
    P.x = clamp(P.x, LIMIT.x0, LIMIT.x1); P.y = clamp(P.y, LIMIT.y0, LIMIT.y1);
  }
  P.scarf += dt * (3 + WIND.s * 3);
}
// ---------- mina: luz, barulho, sino, introdução, saída ----------
// quanto a luz entrega você: .45 no escuro até 1 em plena luz
function litAt(x, y) {
  const tx = Math.floor(x / TS), ty = Math.floor(y / TS), under = mineTile(tx, ty) > 0 || inDoorway(tx, ty);
  let amb = under ? 0 : 1 - darkAt(hourOf(G.t));
  for (const L of LIGHTS) {
    if (amb >= 1) break;
    const d = hyp(L.x - x, L.y + (L.dy ? 0 : 0) - y); if (d > L.r) continue;
    if (under && !losClear(L.x, L.y, x, y)) continue;
    amb = Math.max(amb, Math.min(1, (1 - d / L.r) * 1.7));
  }
  return .45 + .55 * Math.min(1, amb);
}
const GCTX = {
  lit: litAt, inArea: inMineArea, chained: () => !!P.chain,
  scold: () => { if (P.chain) P.chain.prog *= .5; },
};
// barulho em (x, y) que alcança r pixels (a rocha abafa)
function makeNoise(x, y, r) {
  if (r <= 0) return;
  for (const g of GUARDS) {
    if (g.ko || !g.near) continue;
    let d = hyp(g.x - x, g.y - y); if (d > r * 1.6) continue;
    if (!losClear(g.x, g.y - 20, x, y - 20)) d *= 1.6;
    if (d < r) g.hear = { x, y };
  }
}
function lowHint() { if (G.lowT <= 0) { toast('Só dá para passar agachado (' + btn('crouch') + ').', 3); G.lowT = 6; } }
function chainCare() {
  if (!P.chain || P.act) return null;
  return G.fuga === 'intro' ? { id: 'puxar', label: 'Puxar a corrente' } : { id: 'argola', label: 'Forçar a argola' };
}
function prisonerNear() {
  for (let i = 0; i < PRISONERS.length; i++) { const e = PRISONERS[i]; if (hyp(e.x - P.x, e.y - P.y) < 44) return { id: 'preso', who: i, label: 'Conversar' }; }
  return null;
}
function prisonerSay(i, text) { speak(PRISONERS[i], text); }
function breakChain(msg) {
  P.chain = null; sfx.chain(); RD.shake = Math.max(RD.shake, 2); if (OPT.vib) vibrate(200, .6);
  if (G.fuga === 'intro' || G.fuga === 'preso') G.fuga = 'solto';
  toast(msg, 5);
}
function mineTick(dt) {
  G.lowT -= dt;
  const inside = isUnder(P);
  G.under = lerp(G.under, inside ? 1 : 0, Math.min(1, dt * 3));
  lanternTick();
  prisonerTick(dt, G.T, P, G.under > .5);
  // saiu da mina
  if (G.wasIn && !inside && !inMineBlock(Math.floor(P.x / TS), Math.floor(P.y / TS))) {
    if (G.fuga !== 'fora') {
      const first = !G.flags.saiu; G.fuga = 'fora'; G.flags.saiu = 1;
      toast(first ? 'Ar livre. Siga a trilha para o sul até a estrada velha.' : 'Lá fora de novo. Desta vez, não deixe que peguem você.', 6);
      if (G.slot) doSave(G.slot, true);
      if (first && P.radio) setTimeout(() => { if (G.mode !== 'jogo') return; radioNoise(2.4); toast('O rádio no bolso chia: "…aqui é a Arca… quem ouvir… a Torre acordou…" e a voz some.', 7); }, 9000);
    }
  }
  G.wasIn = inside;
  // sino da troca de turno: a ronda vai até o salão e fica um tempo conversando
  G.bellT -= dt;
  if (G.bellT <= 0) {
    G.bellT = 110 + Math.random() * 20;
    if (!RONDA.ko && RONDA.state === 'ronda') { RONDA.state = 'turno'; RONDA.turnoT = 22; }
    if (!SENT.ko && SENT.state === 'posto') { SENT.sleep = false; SENT.sleepT = 30; }
    const near = G.under > .3 || hyp(P.x - 31 * TS, P.y - 46 * TS) < 900;
    if (near) { sfx.bell(); if (!G.flags.sino) { G.flags.sino = 1; setTimeout(() => toast('Um sino ecoa nos túneis.', 3), 400); } }
  }
  // introdução: acordar, o desabamento, a argola que solta
  const it = G.intro; if (!it) return;
  it.t += dt;
  if (it.step === 0 && it.t > 3.4) { it.step = 1; $('apagao').className = ''; toast((I.device === 'pad' ? 'Analógico esquerdo' : 'WASD ou setas') + ': andar', 4); }
  if (it.step === 1 && it.t > 6) {
    it.step = 2; sfx.rumble(); RD.shake = 6; if (OPT.vib) vibrate(900, .9);
    for (let i = 0; i < 90; i++) parts.push({ x: (9 + Math.random() * 11) * TS, y: (23 + Math.random() * 8) * TS, vx: (Math.random() - .5) * 20, vy: 10 + Math.random() * 30, life: 2 + Math.random() * 2, max: 4, c: Math.random() < .5 ? 0x8a7462 : 0xc2aa90, s: Math.random() < .3 ? 2 : 1, a: .8 });
    prisonerSay(1, 'Desabamento! Cobre a cabeça!');
  }
  if (it.step === 2 && it.t > 7) RD.shake = Math.max(RD.shake, 2);
  if (it.step === 2 && it.t > 9) { it.step = 3; breakChain('A parede rachou. A argola da sua corrente saiu junto com a pedra.'); }
  if (it.step === 3 && it.t > 12) { it.step = 4; prisonerSay(0, PRISON_LINES[0][0]); G.intro = null; }
}

const trainP = (k, amt, r = 1) => { const m = train(P.st, k, amt, r); if (m) showUp(m); if (k === 'resistencia') refreshMax(P.body, P.st); return true; };

// ---------- ganchos da luta (faísca, som, tremida, avisos) ----------
const PART_SAY = { pernaE: 'Minha perna…', pernaD: 'Minha perna… não firma.', bracoE: 'Meu braço…', bracoD: 'Não sinto a mão.', cabeca: 'Tá tudo rodando…' };
function sparks(x, y, n, c, sp) { for (let i = 0; i < n && parts.length < 760; i++) { const a = Math.random() * 6.283, v = sp * (.4 + Math.random() * .8); parts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - sp * .4, life: .35, max: .35, c, s: Math.random() < .3 ? 2 : 1, g: 260 }); } }
const CNT = { hit: 0, block: 0, miss: 0, dodge: 0, pHit: 0, gHit: 0 };
const H = {
  swing: (f, heavy) => { if (near2(f)) sfx.swing(heavy); },
  hit: (att, def, info) => {
    makeNoise(def.x, def.y, 300);
    CNT.hit++; if (att === P) CNT.pHit++; else CNT.gHit++;
    const y = def.y - (info.part === 'cabeca' ? 52 : info.part.startsWith('perna') ? 14 : 34);
    sparks(def.x, y, info.heavy ? 9 : 5, 0xfff0c8, 70);
    if (info.cut) sparks(def.x, y, 6, 0x8a2416, 50);
    if (near2(def)) sfx.hit(info.heavy, att.wpn === 'porrete');
    if (att === P || def === P) { RD.shake = Math.max(RD.shake, info.heavy ? 3 : 1.6); if (OPT.vib) vibrate(info.heavy ? 160 : 80, def === P ? .8 : .45); }
    if (def === P) { const q = P.body.p[info.part]; if (q.dis && !q.said && PART_SAY[info.part]) { q.said = true; speak(P, PART_SAY[info.part]); } }
  },
  block: (att, def, info) => {
    makeNoise(def.x, def.y, 260);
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
    // bandagem de verdade primeiro (ou o que foi escolhido na mochila), depois trapo
    let use = G.useBand && countOf(P.inv, G.useBand) ? G.useBand : countOf(P.inv, 'bandagem') ? 'bandagem' : 'trapos'; G.useBand = null;
    if (!countOf(P.inv, use)) return;
    const k = bandageWorst(f.body, f.st.socorros, use === 'bandagem');
    if (k) { spend(P.inv, use, 1); sfx.rip(); trainP('socorros', .6); toast('Você amarra ' + (use === 'bandagem' ? 'a bandagem' : 'um trapo') + ' ' + (k === 'cabeca' ? 'na cabeça' : k === 'tronco' ? 'em volta do tronco' : 'no ' + PART_NAME[k].toLowerCase()) + '.' + (ragsOf() <= 0 ? ' Era o último pedaço de pano.' : ''), 3.5); }
  },
  gathered: (f, a) => gathered(f, a),
};
const near2 = f => hyp(f.x - P.x, f.y - P.y) < 500;

// coisas no chão e cuidar de si
function itemNear() {
  for (const it of ITEMS) if (hyp(it.x - P.x, it.y - P.y) < 26) return { id: 'item', item: it, label: 'Pegar ' + (ITM[it.k] ? comArtigo(it.k) : it.k) };
  return null;
}
function selfCare() {
  if (P.act || P.crawl && !bleeding(P.body)) return null;
  const need = bleeding(P.body) || PARTS.some(k => !P.body.p[k].band && frac(P.body.p[k]) < .6);
  if (!need) return null;
  if (ragsOf() <= 0) return bleeding(P.body) ? { id: 'semPano', label: 'Sem pano para enfaixar' } : null;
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


// ---------- fome, sede e sono ----------
const NEED_SAY = {
  fome: ['A barriga ronca.', 'A fome aperta. Precisa comer alguma coisa.', 'Fraco de fome. As pernas tremem.'],
  sede: ['A boca está seca.', 'Muita sede. Precisa de água.', 'A sede queima. A vista começa a falhar.'],
  sono: ['Um bocejo.', 'O corpo pede cama.', 'Os olhos fecham sozinhos.'],
};
function needsStep(dt) {
  const N = P.need, head = P.eq.cabeca ? ITM[P.eq.cabeca].sol || 1 : 1;
  needsTick(N, dt, hourOf(G.t), P.run && P.moving, G.indoor || G.under > .5, head);
  const f = needsFx(N); G.nfx = f; P.body.heal = f.heal;
  // no limite, o corpo vai se gastando (sem matar: o tronco não passa de um quarto)
  if (f.starving || f.parched) { const q = P.body.p.tronco; if (q.hp > q.max * .25) { q.hp -= dt * .012 * q.max * ((f.starving ? 1 : 0) + (f.parched ? 1.5 : 0)) / 10; P.body.calm = 0; } }
  // avisos discretos quando passa de um ponto (uma vez por subida)
  for (const k of ['fome', 'sede', 'sono']) {
    const lvl = N[k] >= .95 ? 3 : N[k] >= .7 ? 2 : N[k] >= .45 ? 1 : 0, was = G.needSaid[k] || 0;
    if (lvl > was && !G.ko && !P.ko) toast(NEED_SAY[k][lvl - 1], 3.5);
    G.needSaid[k] = lvl;
  }
}
function eat(it) {
  const d = ITM[it.id], N = P.need;
  if (N.fome < .08) return { msg: 'Sem fome agora.', bad: true };
  N.fome = Math.max(0, N.fome - d.nutre); if (d.sede) N.sede = Math.min(1, N.sede + d.sede); if (d.mata) N.sede = Math.max(0, N.sede - d.mata);
  N.fed = Math.min(240, N.fed + 120);
  removeFrom(it);
  return { msg: 'Você come ' + d.name.toLowerCase() + '.' };
}
function removeFrom(it) { const i = P.inv.list.indexOf(it); if (i >= 0) P.inv.list.splice(i, 1); }
function drink(it) {
  if (!it.agua) return { msg: 'O cantil está vazio. Encha num poço.', bad: true };
  if (P.need.sede < .05) return { msg: 'Sem sede agora.', bad: true };
  it.agua--; P.need.sede = Math.max(0, P.need.sede - .4);
  return { msg: 'Um gole de água morna.' + (it.agua ? '' : ' O cantil secou.') };
}
// o que acontece quando você usa um item da mochila
function useItem(it) {
  const d = ITM[it.id];
  if (d.tipo === 'comida') return eat(it);
  if (d.tipo === 'agua') return drink(it);
  if (it.id === 'trapos' || it.id === 'bandagem') {
    if (!selfCare() || selfCare().id !== 'enfaixar') return { msg: 'Nenhuma ferida para enfaixar.', bad: true };
    G.useBand = it.id; return { close: true, act: 'enfaixar' };
  }
  if (it.id === 'tala') {
    const k = splintWorst(P.body);
    if (!k) return { msg: 'Nenhum osso quebrado.', bad: true };
    removeFrom(it); trainP('socorros', .8); sfx.rip();
    return { msg: 'Você amarra a tala ' + (k.startsWith('perna') ? 'na ' : 'no ') + PART_NAME[k].toLowerCase() + '.' };
  }
  if (it.id === 'radio') { radioNoise(1.6); return { msg: 'O rádio chia. Só estática, desta vez.', close: false }; }
  return { msg: 'Não dá para usar isso.', bad: true };
}
let bagAfter = null;
const BAG_HOOKS = {
  use: it => { const r = useItem(it); if (r.act) bagAfter = r.act; return r; },
  ground: it => dropGround(it),
  changed: () => { syncPal(); P.armDead = P.body.p.bracoD.dis; },
  trained: (k, a) => trainP(k, a),
};
function openPlayerBag() { P.armDead = P.body.p.bracoD.dis; bagAfter = null; openBag({ P, shop: null, hooks: BAG_HOOKS }); }
function openShop(key) {
  const day = dayOf(G.t);
  if (!G.shops[key] || G.shops[key].day !== day) G.shops[key] = { day, inv: shopInv(key) };
  P.armDead = P.body.p.bracoD.dis; bagAfter = null;
  openBag({ P, shop: G.shops[key].inv, shopName: SHOPS[key].name, hooks: BAG_HOOKS });
}
function afterBag() {
  syncPal(); G.lastUi = G.T;
  if (bagAfter === 'enfaixar') { bagAfter = null; if (startBandage(P)) toast('Você enrola o pano…', 2); }
}
// ---------- cidade: loja, cama, clínica, poço, sucata ----------
const RENT = 15;
function bedMenu() {
  return {
    title: 'Pousada da Cisterna',
    intro: 'Uma cama de lona, um balde de água e uma porta que tranca. Dormir cura bem mais rápido que no chão.<br>Você tem <b>' + P.sucata + '</b> de sucata.',
    items: [
      { label: 'Alugar uma cama e dormir', sub: RENT + ' de sucata', disabled: P.sucata < RENT, act: () => { closeAll(); P.sucata -= RENT; sleepNow('Você dorme numa cama de verdade.'); } },
      { label: 'Agora não', act: closeMenu },
    ],
  };
}
function clinicPrice() { return Math.round(8 + damageOf(P.body) * 110); }
function clinicMenu() {
  const dmg = damageOf(P.body), price = clinicPrice();
  const ok = dmg > .02 || bleeding(P.body);
  return {
    title: 'Clínica',
    intro: ok ? 'A curandeira olha você de cima a baixo. "Limpo, costuro e ponho tala no que estiver quebrado. Leva umas duas horas."<br>Você tem <b>' + P.sucata + '</b> de sucata.'
      : '"Você está inteiro. Volte quando alguém quebrar você."',
    items: ok ? [
      { label: 'Tratar as feridas', sub: price + ' de sucata', disabled: P.sucata < price, act: () => { closeAll(); P.sucata -= price; treat(); } },
      { label: 'Agora não', act: closeMenu },
    ] : [{ label: 'Voltar', act: closeMenu }],
  };
}
function treat() {
  clinicHeal(P.body); G.t += 120; P.stam = 1;
  const el = $('apagao'); el.className = 'on texto'; $('apagaoTexto').textContent = 'Duas horas de linha, agulha e água quente. Dói, mas fecha.';
  G.fade = { t: 0, dur: 3.2 }; trainP('socorros', .3);
}
// dormir: até de manhã (ou oito horas, se for de dia)
function sleepNow(txt) {
  const h = hourOf(G.t); const add = h >= 18 || h < 5 ? ((30 - h) % 24) * 60 : 8 * 60;
  G.t += add;
  for (const k of PARTS) { const q = P.body.p[k]; q.bleed = 0; q.hp = Math.min(q.max, q.hp + q.max * .6 * (q.dis && !q.tala ? .4 : 1)); if (q.dis && q.hp >= q.max * .3) q.dis = false; }
  P.body.blood = Math.min(1, P.body.blood + .35); P.stam = 1; P.tired = 0;
  P.need.sono = 0; P.need.fome = Math.min(1, P.need.fome + .12); P.need.sede = Math.min(1, P.need.sede + .15); G.needSaid = {};
  const el = $('apagao'); el.className = 'on texto'; $('apagaoTexto').textContent = txt + ' Acorda ' + (hourOf(G.t) < 9 ? 'com o sol nascendo.' : 'descansado.');
  G.fade = { t: 0, dur: 3.6 };
  if (G.slot) doSave(G.slot, true);
}
function fadeTick(dt) {
  const f = G.fade; if (!f) return false;
  f.t += dt;
  if (f.t > f.dur || (f.t > 1 && (I.pressed.ok || I.pressed.interact))) { G.fade = null; $('apagao').className = ''; }
  return true;
}
function wellUse() {
  const c = findItem(P.inv, 'cantil');
  const fill = P.inv.list.filter(o => o.id === 'cantil' && o.agua < ITM.cantil.goles);
  for (const o of fill) o.agua = ITM.cantil.goles;
  const drank = P.need.sede > .05; P.need.sede = 0; G.needSaid.sede = 0;
  sfx.rip();
  toast((drank ? 'Você bebe até a barriga pesar.' : 'A água é fria e funda.') + (fill.length ? ' O cantil está cheio.' : c ? '' : ' Com um cantil, dava para levar água.'), 3.5);
}
function junkReady(n) { return (G.flags['sucata' + n] || -1) !== dayOf(G.t); }
const JUNK_FIND = [['cobre', 5], ['chapa', 3], ['engrenagem', 3], ['trapos', 2], ['tamaras', .6], ['faca', .25]];
function gathered(f, a) {
  if (f !== P) return;
  const n = a.n; G.flags['sucata' + n] = dayOf(G.t);
  const k = 1 + (Math.random() < .35 + P.st.coleta / 150 ? 1 : 0), got = [];
  for (let i = 0; i < k; i++) {
    const tot = JUNK_FIND.reduce((s2, e) => s2 + e[1], 0); let r = Math.random() * tot, id = 'cobre';
    for (const [x, w] of JUNK_FIND) { r -= w; if (r <= 0) { id = x; break; } }
    const it = mkItem(id, id === 'trapos' ? 2 : 1); got.push(nomeDe(it).toLowerCase()); giveItem(it, true);
  }
  trainP('coleta', .5); sfx.block(false);
  toast('No meio da ferrugem: ' + got.join(' e ') + '.', 4);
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
    if (k.by && k.by.team === 'c') txt = capture();
    $('apagaoTexto').textContent = txt;
  }
  if (k.t > 9 || (k.woke && k.t > 5.5 && (I.pressed.ok || I.pressed.interact || I.pressed.attack))) {
    $('apagao').className = '';
    P.ko = false; getUp(P); G.ko = null; P.readT = 30;
  }
}
// pego pelas Correntes: arrastado de volta para a galeria e preso numa argola nova
function capture() {
  const lost = P.wpn !== 'punho';
  if (P.wpn === 'picareta') G.flags.picareta = 0;
  P.wpn = 'punho';
  for (let i = ITEMS.length - 1; i >= 0; i--) if (ITEMS[i].k === 'porrete' || ITEMS[i].k === 'picareta') ITEMS.splice(i, 1);
  resetGuard(); resetMineGuards(); if (!G.flags.picareta) placeMineItems();
  P.x = MINE_START.x; P.y = MINE_START.y; P.dir = 'd'; cam.x = P.x; cam.y = P.y;
  P.chain = { x: CHAIN_ANCHOR.x, y: CHAIN_ANCHOR.y, prog: 0 };
  G.fuga = 'preso'; G.capt++; G.under = 1; G.wasIn = true; G.bellT = 60;
  setTimeout(() => { if (P.chain && !G.ko) prisonerSay(0, 'Te pegaram também, é? Força a argola quando a ronda estiver longe.'); }, 11000);
  return 'Horas depois, você acorda de volta na galeria do sal. Arrastaram você até aqui e prenderam a corrente numa argola nova.' + (lost ? ' Levaram o que você tinha na mão.' : '');
}
function npcTick(dt) {
  for (const n of [NPC, ...VENDORS]) {
    const d = hyp(P.x - n.x, P.y - n.y);
    if (d < 110) { const dx = P.x - n.x, dy = P.y - n.y; n.dir = Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? 'l' : 'r') : (dy < 0 ? 'u' : 'd'); }
    else if (Math.sin(G.T * .3 + n.x) > .95) n.dir = 'd';
    n.scarf += dt * (3 + WIND.s * 3);
  }
  // rótulos que mudam com a situação
  for (const it of INTER) {
    if (it.id === 'poco') it.label = P.need.sede > .05 ? 'Beber água do poço' : findItem(P.inv, 'cantil') ? 'Encher o cantil' : 'Poço';
    if (it.id === 'sucata') it.label = junkReady(it.n) ? 'Catar sucata' : 'Sucata (já revirada hoje)';
  }
}
function interact(it) {
  if (it.id === 'mirante') openMirante();
  else if (it.id === 'radio') { radioNoise(2.2); toast('O rádio chia. Entre estalos, uma voz: "...Posto 7... quem ouvir... água na Cisterna..."', 5); }
  else if (it.id === 'poco') wellUse();
  else if (it.id === 'loja') { const v = it.who; speak(v, v.hello[v.line++ % v.hello.length]); openShop(v.shop); }
  else if (it.id === 'cama') { const v = it.who; speak(v, v.hello[0]); openMenu(bedMenu); }
  else if (it.id === 'clinica') { const v = it.who; speak(v, v.hello[0]); openMenu(clinicMenu); }
  else if (it.id === 'sucata') {
    if (!junkReady(it.n)) { toast('Você já revirou esse monte hoje. Amanhã o vento descobre mais.', 3); return; }
    if (P.act) return; P.act = { k: 'cata', t: 0, dur: 3.2 - P.st.coleta / 100, n: it.n }; P.blocking = false; sfx.block(false);
    toast('Você revira a ferrugem…', 2);
  }
  else if (it.id === 'morador') { speak(NPC, NPC_LINES[NPC.line % NPC_LINES.length]); NPC.line++; }
  else if (it.id === 'item') {
    const g = it.item, k = g.k, d = ITM[k];
    if (!d) return;
    // arma: vai para a mão se ela estiver vazia; o resto vai para a mochila
    if (d.tipo === 'arma' && P.wpn === 'punho' && !P.body.p.bracoD.dis) {
      ITEMS.splice(ITEMS.indexOf(g), 1); P.wpn = k; sfx.block(false);
      if (k === 'picareta') G.flags.picareta = 1;
      toast(k === 'picareta' ? 'Você pega a picareta. Pesada e lenta, mas a ponta de ferro machuca.' : k === 'porrete' ? 'Você pega o porrete. Pesado, com pregos na ponta. Agora sua mão bate mais forte.' : 'Você pega ' + comArtigo(k) + '.', 4);
      return;
    }
    const obj = mkItem(k, g.d ? g.d.q : 1); if (g.d && d.goles) obj.agua = g.d.agua;
    if (!addItem(P.inv, obj)) { toast('Não cabe na mochila.', 2.5); return; }
    ITEMS.splice(ITEMS.indexOf(g), 1); sfx.block(false);
    if (k === 'picareta') G.flags.picareta = 1;
    toast('Você guarda ' + comArtigo(k) + ' na mochila.', 2.5);
  }
  else if (it.id === 'puxar') { sfx.chain(); RD.shake = Math.max(RD.shake, .8); toast('A argola não se mexe. Está cravada fundo na pedra.', 2.5); }
  else if (it.id === 'argola') {
    const c = P.chain; c.prog += .06 + P.st.forca / 100 * .14;
    sfx.chain(); RD.shake = Math.max(RD.shake, 1.3); if (OPT.vib) vibrate(70, .5);
    makeNoise(P.x, P.y, 250); trainP('forca', .12);
    if (c.prog >= 1) breakChain('A argola cede e sai da pedra. Você está solto. Devagar agora.');
    else if (c.prog > .6 && !c.said) { c.said = true; toast('A pedra em volta da argola começa a esfarelar.', 3); }
  }
  else if (it.id === 'morto') {
    P.radio = true; G.flags.radio = 1; syncInter(); radioNoise(1.4);
    giveItem(mkItem('radio'), true); P.sucata += 12;
    toast('Um homem não teve a mesma sorte. No bolso dele, um rádio velho que ainda chia, e um punhado de sucata.', 5);
  }
  else if (it.id === 'trapos') { G.flags.trapos = 1; syncInter(); giveItem(mkItem('trapos', 2)); sfx.rip(); toast('No fundo da caixa, trapos limpos. Dá para mais duas faixas.', 4); }
  else if (it.id === 'preso') {
    const e = PRISONERS[it.who], L = PRISON_LINES[it.who];
    if (P.chain && it.who === 0 && G.fuga === 'preso' && !e.toldChain) { e.toldChain = true; speak(e, 'Força a argola quando a ronda estiver longe. Ela escuta o barulho.'); return; }
    speak(e, L[e.line % L.length]); e.line++;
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
const NEED_EL = {};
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
    camX: cam.x, camY: cam.y, people, hour: hourOf(G.t), wind: WIND.s, under: inGame ? G.under : 0,
    chain: inGame && P.chain ? { x0: P.chain.x, y0: P.chain.y, x1: P.x + 3, y1: P.y - 5, len: 50 } : null,
    parts, dyn: tumbleDyn().concat(ITEMS.map(i => { const k = SPR[i.k] ? i.k : 'it_' + i.k, c = SPR[k]; return { spr: k, x: i.x, y: i.y, ax: c ? c.width >> 1 : 13, ay: c ? c.height - 3 : 7 }; })), player: inGame ? P : null,
  };
  render(st, T);
  // marcas em cima dos guardas: ! viu você, ? ouviu algo, z cochilando
  for (const g of GUARDS) {
    const m = g.markEl; if (!m) continue;
    const on = G.mode === 'jogo' && g.near && !!g.mark && !g.ko && (g.mark !== 'z' || hyp(g.x - P.x, g.y - P.y) < 500) && isUnder(g) === (G.under > .5);
    if (on) { const [sx, sy] = toScreen(g.x, g.y - (g.crouch ? 64 : 76)); m.style.left = Math.round(sx) + 'px'; m.style.top = Math.round(sy) + 'px'; if (m.dataset.k !== g.mark) { m.dataset.k = g.mark; m.textContent = g.mark === 'z' ? 'z z' : g.mark; m.className = 'marca on' + (g.mark === '!' ? ' alerta' : g.mark === 'z' ? ' sono' : ''); } }
    if (!on && m.dataset.k) { m.dataset.k = ''; m.className = 'marca'; m.textContent = ''; }
  }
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
  // fome, sede e sono: só aparecem quando começam a importar (sem números)
  for (const k of ['fome', 'sede', 'sono']) {
    const v = P.need[k], el = NEED_EL[k] || (NEED_EL[k] = $('n_' + k));
    const on = play && !P.ko && v >= .45;
    el.classList.toggle('on', on);
    if (on) { el.querySelector('b').style.width = Math.round(v * 100) + '%'; el.classList.toggle('ruim', v >= .7); }
  }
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
  buildSprites(); buildIcons(); SPR.junk = mkJunk();
  status('Espalhando pedras e ruínas…');
  await new Promise(r => setTimeout(r, 30));
  buildWorld();
  INTER.push({ id: 'morador', x: NPC.x, y: NPC.y, r: 40, label: 'Conversar' });
  for (const v of VENDORS) INTER.push({ id: v.shop ? 'loja' : v.bed ? 'cama' : 'clinica', who: v, x: v.x, y: v.y + 6, r: 58, label: v.shop ? 'Negociar com ' + v.who : v.bed ? 'Alugar uma cama' : 'Falar com a curandeira' });
  INTER.push({ id: 'morto', x: DEAD.x, y: DEAD.y, r: 34, label: 'Revistar o morto' });
  for (const g of GUARDS) { const m = document.createElement('div'); m.className = 'marca'; $('marcas').appendChild(m); g.markEl = m; }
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
    G, P, NPC, GUARD, RONDA, SENT, GUARDS, PRISONERS, ITEMS, CNT, RD, OPT, MENU, frameTimes, OBJ, LIGHTS, tumbles, effects, INTER,
    lit: (x, y) => litAt(x, y), noise: (x, y, r) => makeNoise(x, y, r), bell: () => { G.bellT = 0; }, under: () => isUnder(P),
    hurt: (part, frac2, cut) => { const q = P.body.p[part]; q.hp = q.max * frac2; q.dis = q.hp <= 0; if (cut) q.bleed = .004; P.body.calm = 0; },
    guardHome: () => { P.x = G_HOME.x - 120; P.y = G_HOME.y; cam.x = P.x; cam.y = P.y; },
    resetGuard,
    newGame: (n = 1, mina = false) => newGame(n, !mina),
    tp: (tx, ty) => { P.x = tx * TS; P.y = ty * TS; cam.x = P.x; cam.y = P.y; G.revealT = 0; },
    setHour: h => { G.t = Math.floor(G.t / 1440) * 1440 + h * 60; },
    zoom: i => { setZoomIdx(i); RD.zoom = RD.zoomTarget; },
    map: openMap, mirante: openMirante, mode: () => G.mode,
    key: (code, down) => _devKey(code, down),
    save: n => doSave(n), load: n => doLoad(n),
    ready: () => chunkReady(cam.x, cam.y),
    stats: () => ({ ...RD.stats, mode: G.mode, hour: hourOf(G.t), zoom: RD.zoom, x: P.x, y: P.y, parts: parts.length, menus: MENU.stack.length }),
    revealAll: () => disc.fill(1),
    BAG, VENDORS, ITM, give: (id, q) => giveItem(mkItem(id, q || 1), true), bag: openPlayerBag, shop: openShop, closeBag,
    cash: n => { P.sucata = n; }, need: (k, v) => { P.need[k] = v; }, sleep: () => sleepNow('Teste.'), treat, syncPal,
    peso: () => loadNow(), count: id => countOf(P.inv, id), inv: () => P.inv.list.map(o => o.id + ':' + o.q + (o.agua != null ? '/' + o.agua : '')),
  };
}
boot().catch(e => { console.error(e); status('Algo deu errado ao carregar: ' + e.message); });
void MW; void MH;
