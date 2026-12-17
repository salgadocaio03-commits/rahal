// Rahal: o corpo por partes (§6.3 do design) e a progressão por uso (§6.2). Só dados e contas, sem DOM.
// Cada parte tem vida própria. Ferida (abaixo de 60%) funciona pior; inutilizada (vida zerada) para de funcionar
// e só volta devagar. Atributos e habilidades vão de 1 a 100 e sobem com o uso, mais rápido contra quem é mais forte.
import { clamp } from './core.js?v=0.3.0';

export const PARTS = ['cabeca', 'tronco', 'bracoE', 'bracoD', 'pernaE', 'pernaD'];
export const PART_NAME = { cabeca: 'Cabeça', tronco: 'Tronco', bracoE: 'Braço esquerdo', bracoD: 'Braço direito', pernaE: 'Perna esquerda', pernaD: 'Perna direita' };
const BASE = { cabeca: 22, tronco: 40, bracoE: 30, bracoD: 30, pernaE: 32, pernaD: 32 };
export const ATTRS = ['forca', 'agilidade', 'resistencia'];
export const ATTR_NAME = { forca: 'Força', agilidade: 'Agilidade', resistencia: 'Resistência' };
export const SKILLS = ['desarmado', 'pesadas', 'bloqueio', 'esquiva', 'atletismo', 'socorros'];
export const SKILL_NAME = { desarmado: 'Luta sem arma', pesadas: 'Armas pesadas', bloqueio: 'Bloqueio', esquiva: 'Esquiva', atletismo: 'Atletismo', socorros: 'Primeiros-socorros' };
// aviso discreto quando sobe (um por ponto)
const UP_MSG = {
  forca: 'Você se sente mais forte.', agilidade: 'Você se sente mais ágil.', resistencia: 'Seu corpo aguenta mais.',
  desarmado: 'Seus socos estão mais certeiros.', pesadas: 'O porrete pesa menos na mão.', bloqueio: 'Você bloqueia melhor.',
  esquiva: 'Você esquiva melhor.', atletismo: 'Você corre melhor.', socorros: 'Você enfaixa melhor.',
};

// armas: dano do golpe fraco, alcance, habilidade usada, chance de abrir corte, velocidade
export const WEAPONS = {
  punho: { name: 'Mãos nuas', dmg: 5, reach: 30, skill: 'desarmado', cut: 0, spd: 1 },
  porrete: { name: 'Porrete cravejado', dmg: 6.8, reach: 40, skill: 'pesadas', cut: .35, spd: .85 },
  picareta: { name: 'Picareta', dmg: 6.2, reach: 38, skill: 'pesadas', cut: .25, spd: .78 },
};

export function newStats(a = {}) {
  const s = { forca: 10, agilidade: 10, resistencia: 10, desarmado: 8, pesadas: 5, bloqueio: 6, esquiva: 8, atletismo: 8, socorros: 5 };
  return Object.assign(s, a);
}
const partMax = (k, res) => BASE[k] * (.8 + res / 100 * .8);
export function newBody(stats) {
  const p = {};
  for (const k of PARTS) { const m = partMax(k, stats.resistencia); p[k] = { hp: m, max: m, bleed: 0, band: 0, dis: false }; }
  return { p, blood: 1, calm: 0 };
}
// quando a Resistência sobe, a vida máxima acompanha (sem curar)
export function refreshMax(body, stats) {
  for (const k of PARTS) { const q = body.p[k], m = partMax(k, stats.resistencia); q.hp += Math.max(0, m - q.max); q.max = m; }
}
export const frac = q => q.hp / q.max;
export function stateOf(q) { if (q.dis) return 'inutilizada'; const f = frac(q); return f >= .995 ? 'bem' : f >= .6 ? 'machucada' : 'ferida'; }
export const STATE_NAME = { bem: 'bem', machucada: 'machucada', ferida: 'ferida', inutilizada: 'inutilizada' };

// dano numa parte; devolve true se a pessoa apagou (cabeça ou tronco zerados)
export function hurt(body, k, dmg, cut) {
  const q = body.p[k];
  q.hp = Math.max(-q.max * .5, q.hp - dmg);
  if (q.hp <= 0) q.dis = true;
  if (cut) { q.bleed += dmg * .0006; q.band = 0; }
  body.calm = 0;
  return knockedOut(body);
}
export const knockedOut = body => body.p.cabeca.hp <= 0 || body.p.tronco.hp <= 0 || body.blood <= .25;
export const bleeding = body => PARTS.some(k => body.p[k].bleed > 0);

// passa o tempo: sangramento, cura devagar (mais rápido enfaixado ou descansando)
export function bodyTick(body, dt, resting) {
  body.calm += dt;
  let bl = 0;
  for (const k of PARTS) {
    const q = body.p[k];
    if (q.bleed > 0) { bl += q.bleed; q.bleed = Math.max(0, q.bleed - dt * .000012); }
    if (body.calm > 8) {
      let r = q.max * .0035 * (q.band ? 2 : 1) * (resting ? 2.2 : 1) * (q.dis ? .35 : 1) * (q.bleed > 0 ? .2 : 1);
      if (body.blood < .5) r *= .4;
      q.hp = Math.min(q.max, q.hp + r * dt);
      if (q.dis && q.hp >= q.max * .3) q.dis = false;
    }
  }
  body.blood = bl > 0 ? Math.max(0, body.blood - bl * dt) : Math.min(1, body.blood + dt * .002);
}

// o que o corpo consegue fazer agora
export function effects(body) {
  const P = body.p, f = k => frac(P[k]);
  const legDis = (P.pernaE.dis ? 1 : 0) + (P.pernaD.dis ? 1 : 0);
  let spd = 1;
  for (const k of ['pernaE', 'pernaD']) spd *= P[k].dis ? .5 : f(k) < .6 ? .82 : 1;
  const torso = f('tronco'), head = f('cabeca');
  return {
    crawl: legDis >= 2,
    limp: legDis > 0 || f('pernaE') < .6 || f('pernaD') < .6,
    canRun: legDis === 0,
    spd: spd * (body.blood < .5 ? .8 : 1),
    stamMax: torso < .6 ? .65 : 1,
    stamRegen: (torso < .6 ? .55 : 1) * (body.blood < .5 ? .6 : 1),
    // braço direito segura a arma; esquerdo ajuda no bloqueio
    armR: P.bracoD.dis ? 0 : f('bracoD') < .6 ? .65 : 1,
    armL: P.bracoE.dis ? 0 : f('bracoE') < .6 ? .65 : 1,
    sling: P.bracoE.dis || f('bracoE') < .4,
    vision: head < .6 ? clamp((.6 - Math.max(0, head)) / .6, 0, 1) : 0,
    weak: body.blood < .5,
  };
}

// trata a parte que mais sangra (ou a mais ferida); devolve o nome da parte ou null
export function bandageWorst(body, skill) {
  let best = null, bv = 0;
  for (const k of PARTS) { const q = body.p[k]; const v = q.bleed * 1000 + (q.band ? 0 : (1 - frac(q)) * .5); if (v > bv) { bv = v; best = k; } }
  if (!best || bv < .05) return null;
  const q = body.p[best];
  q.bleed = 0; q.band = 1; q.hp = Math.min(q.max, q.hp + q.max * (.04 + skill / 100 * .12));
  return best;
}

// ---------- progressão ----------
// força de uma pessoa para comparar com outra (quem é mais forte ensina mais)
export function power(s) { return (s.forca + s.agilidade + s.resistencia) / 3 * .5 + (Math.max(s.desarmado, s.pesadas) + s.bloqueio + s.esquiva) / 3 * .5; }
// treina uma habilidade ou atributo; devolve o aviso se subiu um ponto inteiro
export function train(s, key, amount, ratio = 1) {
  const v = s[key]; if (v >= 100) return null;
  const r = clamp(ratio, .1, 3), gain = amount * Math.pow(r, 1.2) / (1 + v / 12);
  s[key] = Math.min(100, v + gain);
  return Math.floor(s[key]) > Math.floor(v) ? UP_MSG[key] : null;
}

// para salvar e carregar
export function packBody(b) { const p = {}; for (const k of PARTS) { const q = b.p[k]; p[k] = [+q.hp.toFixed(2), +q.bleed.toFixed(5), q.band, q.dis ? 1 : 0]; } return { p, blood: +b.blood.toFixed(3) }; }
export function unpackBody(o, stats) {
  const b = newBody(stats); if (!o || !o.p) return b;
  for (const k of PARTS) { const a = o.p[k]; if (!a) continue; const q = b.p[k]; q.hp = clamp(+a[0], -q.max * .5, q.max); q.bleed = Math.max(0, +a[1] || 0); q.band = a[2] ? 1 : 0; q.dis = !!a[3]; }
  b.blood = clamp(+o.blood || 1, 0, 1);
  return b;
}
