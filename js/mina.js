// Rahal: gente de dentro da Mina das Correntes (Etapa 3). Os dois guardas (a ronda com lanterna e o sentinela
// que cochila no salão), os presos que cavam na galeria e o morto do desabamento. A lógica de cada guarda fica em
// luta.js (guardTick); aqui ficam quem é cada um, onde mora e por onde anda.
import { TS, hyp } from './core.js?v=0.3.0';
import { mineTile, inDoorway } from './lugares.js?v=0.3.0';
import { LIGHTS } from './mundo.js?v=0.3.0';
import { GUARDA, PRESOS, MORTO } from './pessoa.js?v=0.3.0';
import { newStats, newBody } from './corpo.js?v=0.3.0';
import { sfx } from './som.js?v=0.3.0';

const T = v => v * TS;
const tileOf = f => [Math.floor(f.x / TS), Math.floor(f.y / TS)];
// está debaixo da terra (túneis ou a passagem da boca)?
export function isUnder(f) { const [tx, ty] = tileOf(f); return mineTile(tx, ty) > 0 || inDoorway(tx, ty); }
// área que os guardas da mina defendem: os túneis e a boca, até logo na frente dela
export function inMineArea(f) { const [tx, ty] = tileOf(f); return isUnder(f) || (tx >= 31 && tx <= 36 && ty >= 58 && ty <= 63); }

// ---------- os guardas ----------
const RONDA_ROUTE = [
  [T(30), T(47.5), 0], [T(13), T(46.6), 2.5, 'l'], [T(30), T(47.5), 0], [T(31.6), T(37), 0],
  [T(30.5), T(27), 0], [T(22), T(26.7), 2.5, 'l'], [T(30.5), T(27), 0], [T(31.6), T(37), 0],
];
const DEF = {
  ronda: { x: T(30), y: T(47.5), dir: 'l', wpn: 'punho', st: { forca: 12, agilidade: 12, resistencia: 13, desarmado: 12, pesadas: 8, bloqueio: 9, esquiva: 8 } },
  sent: { x: T(28.8), y: T(47.3), dir: 'r', wpn: 'porrete', st: { forca: 17, agilidade: 12, resistencia: 18, desarmado: 12, pesadas: 16, bloqueio: 13, esquiva: 7 } },
};
const base = (id, d) => ({
  id, x: d.x, y: d.y, home: { x: d.x, y: d.y }, homeDir: d.dir, dir: d.dir, ph: 0, moving: false, pal: GUARDA, palId: 'gua', npc: 1, scarf: 2, vx: 0, vy: 0,
  team: 'c', st: newStats(d.st), body: null, wpn: d.wpn, act: null, ko: false, lieA: 0, lieDir: 1, blocking: false, stam: 1, tired: 0, koT: 0, koTime: 100,
  seed: id === 'ronda' ? 5 : 8, met: false, area: 'mina', cone: true,
});
export const RONDA = base('ronda', DEF.ronda);
export const SENT = base('sent', DEF.sent);
export const MINE_GUARDS = [RONDA, SENT];
// a lanterna da ronda: uma luz que anda com ele (e fica no chão se ele cair)
export const LANTERN = { x: RONDA.x, y: RONDA.y - 26, r: 105, c: 0xffd27a, k: 'lanterna' };
let made = false;
export function newGuardsMine() { if (!made) { LIGHTS.push(LANTERN); made = true; } resetMineGuards(); }
export function resetMineGuards() {
  for (const g of MINE_GUARDS) {
    const d = DEF[g.id];
    Object.assign(g, { x: d.x, y: d.y, dir: d.dir, st: newStats(d.st), wpn: d.wpn, act: null, ko: false, lieA: 0, blocking: false, stam: 1, tired: 0, koT: 0,
      state: g.id === 'ronda' ? 'ronda' : 'posto', met: false, hear: null, path: null, mark: '', sleep: false, sleepT: 6, lastSeen: null, lostT: 9, cd: 0 });
    g.body = newBody(g.st);
  }
  Object.assign(RONDA, { route: RONDA_ROUTE, ri: 1, waitT: 0, turnoPos: { x: T(29.9), y: T(46.2), dir: 'l' } });
  Object.assign(SENT, { sleeper: true, sleepT: 4 });
}
export function lanternTick() {
  LANTERN.x = RONDA.x + (RONDA.ko ? 10 : 0); LANTERN.y = RONDA.y - (RONDA.ko ? 4 : 26); LANTERN.r = RONDA.ko ? 70 : 105;
}

// ---------- os presos da galeria ----------
export const PRISONERS = [
  { x: T(16.2), y: T(22.7), dir: 'u', work: 1 },
  { x: T(19.4), y: T(27.6), dir: 'l', sit: 1 },
  { x: T(8.7), y: T(27.5), dir: 'l', work: 1 },
].map((o, i) => Object.assign({ ph: 0, moving: false, pal: PRESOS[i], palId: 'pre' + i, npc: 1, scarf: i, wpn: o.work ? 'picareta' : 'punho', crouch: !!o.sit, atk: -1, line: 0, seed: i * 1.7 }, o));
// o morto do desabamento (com o rádio no bolso)
export const DEAD = { x: T(11.7), y: T(29.8), dir: 'd', ph: 0, moving: false, pal: MORTO, palId: 'morto', npc: 1, scarf: 0, ko: true, lieA: 1, lieDir: -1, wpn: 'punho' };
export const PRISON_LINES = [
  ['Vai! A fresta abriu lá embaixo, perto do coitado. Agachado você passa.', 'A ronda anda com lanterna. No escuro eles quase não enxergam.', 'Correr faz barulho. Aqui embaixo o eco leva longe.'],
  ['Quando o sino toca, a ronda vai trocar de turno no salão. É a hora de passar pelo corredor.', 'Eu fico. Minha perna não aguenta o deserto.', 'Lá fora, segue a trilha para o sul. Tem um posto na estrada velha.'],
  ['O guarda do salão cochila na mesa. Mas tem sono leve.', 'No depósito, depois da encruzilhada, tem trapo e ferramenta.', 'Se te pegarem, te trazem de volta pra cá. Já vi acontecer.'],
];
// os presos cavam a parede no ritmo deles (o tinido só toca quando você está debaixo da terra, perto)
export function prisonerTick(dt, T, P, under) {
  for (const e of PRISONERS) {
    e.scarf += dt;
    if (!e.work) { e.atk = -1; continue; }
    const c = (T * .55 + e.seed) % 1.6, a = c < 1 ? c : -1;
    if (e.atk < .56 && a >= .56 && under && hyp(P.x - e.x, P.y - e.y) < 420) sfx.tink(1 - hyp(P.x - e.x, P.y - e.y) / 480);
    e.atk = a;
  }
}
