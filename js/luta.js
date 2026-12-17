// Rahal: combate (§6.1). Golpe fraco e forte, mira de parte do corpo (alto, médio, baixo), bloqueio, esquiva,
// tropeço, queda e levantar. Os atributos pesam muito: habilidade decide acerto e dano; bloqueio decide quanto passa;
// diferença grande de força atravessa a guarda. Também tem a cabeça do guarda das Correntes (IA simples).
// Sem DOM: efeitos (faísca, som, tremida, avisos) saem pelos ganchos H.
import { clamp, hyp, lerp } from './core.js?v=0.4.0';
import { PARTS, WEAPONS, hurt, knockedOut, effects, train, power, refreshMax, bodyTick } from './corpo.js?v=0.4.0';
import { blocked, losClear, walkClear, findPath } from './mundo.js?v=0.4.0';

const R = Math.random;
export const DIRV = { l: [-1, 0], r: [1, 0], u: [0, -1], d: [0, 1] };
export const dirOf = (x, y) => Math.abs(x) > Math.abs(y) * .9 ? (x < 0 ? 'l' : 'r') : (y < 0 ? 'u' : 'd');
export const busy = f => !!f.act;
const W = f => WEAPONS[f.wpn] || WEAPONS.punho;

// ---------- ações ----------
// aim: -1 alto (cabeça), 0 médio (tronco), 1 baixo (pernas)
export function startAttack(f, heavy, aim, target) {
  if (f.act || f.ko || f.lieA > 0) return false;
  const fx = effects(f.body);
  if (fx.armR === 0 && fx.armL === 0) return false;
  const cost = heavy ? .2 : .09;
  if (f.tired > 0 || f.stam < cost * .5) return false;
  f.stam = Math.max(0, f.stam - cost);
  if (f.stam <= 0) f.tired = 1.6;
  // mira suave: vira para o inimigo perto
  let ax = DIRV[f.dir][0], ay = DIRV[f.dir][1];
  if (target) { const dx = target.x - f.x, dy = target.y - f.y, d = hyp(dx, dy); if (d < 80 && d > 1) { ax = dx / d; ay = dy / d; f.dir = dirOf(dx, dy); } }
  const spd = W(f).spd * (.8 + f.st.agilidade / 100 * .5) * (fx.armR ? (fx.armR < 1 ? .85 : 1) : .8) * (fx.weak ? .85 : 1);
  const dur = (heavy ? .95 : .52) / spd;
  f.act = { k: 'atk', t: 0, dur, hitAt: dur * (heavy ? .58 : .55), heavy, aim, hit: false, ax, ay, swung: false };
  f.blocking = false;
  return true;
}
export function startDodge(f, dx, dy) {
  if (f.ko || f.lieA > 0 || (f.act && f.act.k !== 'atk')) return false;
  if (f.act && f.act.k === 'atk' && f.act.t > f.act.hitAt * .6) return false; // já está no meio do golpe
  if (f.tired > 0 || f.stam < .08) return false;
  const fx = effects(f.body); if (!fx.canRun) return false;
  const d = hyp(dx, dy);
  if (d < .2) { dx = -DIRV[f.dir][0]; dy = -DIRV[f.dir][1]; } else { dx /= d; dy /= d; }
  f.stam = Math.max(0, f.stam - .16); if (f.stam <= 0) f.tired = 1.6;
  f.act = { k: 'dodge', t: 0, dur: .34, dx, dy };
  f.blocking = false;
  return true;
}
export function startBandage(f) {
  if (f.act || f.ko) return false;
  f.act = { k: 'band', t: 0, dur: 2.4 }; f.blocking = false; return true;
}
export function knockDown(f, H, by) {
  f.ko = true; f.blocking = false; f.act = { k: 'down', t: 0 }; f.koT = 0;
  if (H.ko) H.ko(f, by);
}
export function getUp(f) { f.ko = false; f.act = { k: 'getup', t: 0, dur: .9 }; }

// move com colisão; devolve se andou
export function moveBy(f, vx, vy, dt) {
  const nx = f.x + vx * dt, ny = f.y + vy * dt; let ok = false;
  if (!blocked(nx, f.y)) { f.x = nx; ok = true; }
  if (!blocked(f.x, ny)) { f.y = ny; ok = true; }
  return ok;
}

// ---------- passo de cada lutador ----------
export function fightTick(f, dt, others, H) {
  const a = f.act;
  if (f.tired > 0) f.tired -= dt;
  bodyTick(f.body, dt, !f.moving && !a && !f.blocking);
  if (!f.ko && knockedOut(f.body)) knockDown(f, H, f.body.calm < 3 ? f.lastHitBy : null); // sangrou até apagar
  if (a) {
    a.t += dt;
    if (a.k === 'atk') {
      if (!a.swung && a.t >= a.hitAt * .7) { a.swung = true; if (H.swing) H.swing(f, a.heavy); }
      // pequeno avanço no golpe
      if (a.t > a.hitAt * .5 && a.t < a.hitAt) moveBy(f, a.ax * 26, a.ay * 26, dt);
      if (!a.hit && a.t >= a.hitAt) { a.hit = true; resolveSwing(f, others, H); }
      if (a.t >= a.dur) f.act = null;
    } else if (a.k === 'dodge') {
      const k = 1 - a.t / a.dur, sp = 230 * k + 40;
      moveBy(f, a.dx * sp, a.dy * sp, dt);
      if (a.t >= a.dur) f.act = null;
    } else if (a.k === 'stag') {
      moveBy(f, a.dx * 60 * (1 - a.t / a.dur), a.dy * 60 * (1 - a.t / a.dur), dt);
      if (a.t >= a.dur) f.act = null;
    } else if (a.k === 'band') {
      if (f.moving) f.act = null;
      else if (a.t >= a.dur) { f.act = null; if (H.bandaged) H.bandaged(f); }
    } else if (a.k === 'cata') {
      // catando sucata (ou outra coisa demorada com as mãos): andar interrompe
      if (f.moving) f.act = null;
      else if (a.t >= a.dur) { f.act = null; if (H.gathered) H.gathered(f, a); }
    } else if (a.k === 'getup') {
      if (a.t >= a.dur) f.act = null;
    }
  }
  // animação
  const ac = f.act;
  f.atk = ac && ac.k === 'atk' ? clamp(ac.t / ac.dur, 0, .999) : -1;
  f.hv = !!(ac && ac.k === 'atk' && ac.heavy);
  f.aim = ac && ac.k === 'atk' ? ac.aim : 0;
  f.fl = !!(ac && ac.k === 'stag');
  f.dodging = !!(ac && ac.k === 'dodge');
  const fx = effects(f.body);
  f.crawl = !f.ko && fx.crawl;
  const lieTarget = f.ko || f.crawl ? 1 : ac && ac.k === 'getup' ? 1 - ac.t / ac.dur : 0;
  f.lieA = f.ko ? Math.min(1, f.lieA + dt * 3.2) : lieTarget >= f.lieA ? Math.min(lieTarget, f.lieA + dt * 3.2) : lieTarget;
  f.leg = fx.limp && !f.crawl; f.arm = fx.sling; f.armD = fx.armR === 0;
  f.band = ac && (ac.k === 'band' || ac.k === 'cata');
  // manchas de sangue e faixas no desenho
  let wd = 0, bd = 0;
  for (let i = 0; i < 6; i++) { const q = f.body.p[PARTS[i]]; if (q.band) bd |= 1 << i; else if (q.bleed > 0 || q.hp / q.max < .6) wd |= 1 << i; }
  f.wd = wd; f.bd = bd;
}
// o fôlego volta quando não está fazendo esforço
export function stamTick(f, dt, effort) {
  const fx = effects(f.body);
  if (!effort && !f.act) f.stam = Math.min(fx.stamMax, f.stam + dt * (f.moving ? .14 : .3) * fx.stamRegen);
  else if (f.stam > fx.stamMax) f.stam = fx.stamMax;
}

// ---------- acerto ----------
function resolveSwing(att, others, H) {
  const a = att.act, w = W(att);
  let tgt = null, td = 1e9;
  for (const o of others) {
    if (o === att || !o.body || o.team === att.team || o.lieA >= 1 && o.ko) continue;
    const dx = o.x - att.x, dy = (o.y - att.y) * 1.25, d = hyp(dx, dy);
    if (d > w.reach + 8 || d < .01) continue;
    if ((dx * a.ax + (o.y - att.y) * a.ay) / hyp(dx, o.y - att.y) < .35) continue;
    if (d < td) { td = d; tgt = o; }
  }
  if (!tgt) { if (H.miss) H.miss(att, null); return; }
  resolveHit(att, tgt, H);
}
const pickPart = aim => {
  const r = R();
  if (aim < 0) return r < .75 ? 'cabeca' : 'tronco';
  if (aim > 0) return r < .5 ? 'pernaE' : 'pernaD';
  return r < .7 ? 'tronco' : r < .85 ? 'bracoE' : 'bracoD';
};
export function resolveHit(att, def, H) {
  const a = att.act, w = W(att), sa = att.st, sd = def.st, fa = effects(att.body), fd = effects(def.body);
  const ratioA = power(sd) / power(sa), ratioD = power(sa) / power(sd);
  const up = (f, k, amt, r) => { const m = train(f.st, k, amt, r); if (m && H.up) H.up(m, f); if (k === 'resistencia') refreshMax(f.body, f.st); };
  def.lastHitBy = att;
  // esquiva: escapa por inteiro, a não ser que o outro seja muito mais rápido
  let dmgMul = 1;
  if (def.act && def.act.k === 'dodge' && def.act.t > .03 && def.act.t < .26) {
    if (sa.agilidade - sd.agilidade > 25) dmgMul = .5;
    else { up(def, 'esquiva', .4, ratioD); up(def, 'agilidade', .05, ratioD); if (H.dodge) H.dodge(att, def); up(att, w.skill, .08, ratioA); return; }
  }
  // chance de acertar
  const skA = sa[w.skill], skD = sd.esquiva;
  let p = .8 + (skA - skD) * .006 - (a.heavy ? .07 : 0) - (a.aim ? .1 : 0) - fa.vision * .15 - (fa.armR < 1 ? .06 : 0);
  if (def.ko || def.lieA > .5) p += .3; if (def.act && (def.act.k === 'stag' || def.act.k === 'band')) p += .15;
  if (R() > clamp(p, .25, .97)) { up(att, w.skill, .1, ratioA); if (H.miss) H.miss(att, def); return; }
  // dano
  let part = pickPart(a.aim);
  const armMul = fa.armR > 0 ? fa.armR : fa.armL * .55;
  let dmg = w.dmg * (a.heavy ? 2 : 1) * (.6 + sa.forca / 100 * .9 + skA / 100 * .5) * armMul * (fa.weak ? .8 : 1) * (.85 + R() * .3) * dmgMul;
  let cut = w.cut && R() < w.cut;
  // bloqueio: precisa estar de frente para quem bate
  const facing = (att.x - def.x) * (DIRV[def.dir][0]) + (att.y - def.y) * (DIRV[def.dir][1]) > 0;
  let blockedHit = false, broke = false;
  if (def.blocking && facing && !def.ko && (fd.armL > 0 || fd.armR > 0)) {
    let bf = (.45 + sd.bloqueio / 100 * .45) * (fd.armL > 0 && fd.armR > 0 ? 1 : .7) * Math.min(fd.armL || .6, fd.armR || .6, 1);
    if (a.heavy) bf -= .2;
    if (skA - sd.bloqueio > 25) { bf -= .25; broke = true; }
    bf = clamp(bf, 0, .92);
    dmg *= 1 - bf; cut = cut && bf < .5;
    // o golpe bloqueado bate no braço (ou na arma, que segura boa parte); só quebra o braço se a guarda quebrar
    part = R() < .6 ? 'bracoE' : 'bracoD';
    if (def.wpn !== 'punho' && part === 'bracoD') dmg *= .4;
    if (!broke) { const q = def.body.p[part]; dmg = Math.min(dmg, Math.max(0, q.hp - q.max * .15)); }
    def.stam = Math.max(0, def.stam - (.05 + dmg * .015) * (a.heavy ? 1.6 : 1));
    if (def.stam <= 0) { broke = true; def.tired = 1.8; }
    blockedHit = true;
    up(def, 'bloqueio', .35, ratioD); up(def, 'resistencia', .02, ratioD);
  }
  // a roupa segura parte do golpe na parte certa do corpo (e diminui a chance de abrir corte)
  if (def.armor) { const ar = def.armor(part); dmg *= 1 - ar; if (cut && R() < ar * 1.5) cut = false; }
  // quem já está caído leva mais
  if (def.ko) dmg *= 1.3;
  const wasKo = def.ko;
  const out = hurt(def.body, part, dmg, cut);
  up(att, w.skill, .3, ratioA); up(att, a.heavy ? 'forca' : 'agilidade', a.heavy ? .06 : .04, ratioA);
  up(def, 'resistencia', .06 * dmg / 6, ratioD);
  const info = { part, dmg, heavy: a.heavy, blocked: blockedHit, broke, cut };
  if (blockedHit && H.block) H.block(att, def, info); else if (H.hit) H.hit(att, def, info);
  if (!wasKo && out) { knockDown(def, H, att); up(def, 'resistencia', 1.5, ratioD); return; }
  // braço inutilizado solta a arma
  if (part === 'bracoD' && def.body.p.bracoD.dis && def.wpn !== 'punho' && H.drop) H.drop(def);
  // tropeço (interrompe o golpe do outro), a não ser que tenha bloqueado bem
  if (!def.ko && (!blockedHit || broke)) {
    const dx = def.x - att.x, dy = def.y - att.y, d = hyp(dx, dy) || 1;
    def.act = { k: 'stag', t: 0, dur: broke ? .55 : a.heavy ? .42 : .24, dx: dx / d, dy: dy / d };
    def.blocking = false;
  }
}

// ---------- os guardas das Correntes ----------
// estados: posto (parado; o sentinela cochila), ronda (anda a rota), turno (vai trocar de turno no salão),
// investigar (ouviu algo), alerta (viu você), luta, volta (desistiu). ctx traz o mundo:
// ctx.lit(x, y) = .45 no escuro até 1 na luz; ctx.inArea(f) = a pessoa ainda está na área do guarda
const SEE = { cr: 70, walk: 150, run: 190 };
export function canSee(g, pl, ctx) {
  if (pl.ko) return false;
  const dx = pl.x - g.x, dy = pl.y - g.y, d = hyp(dx, dy);
  if (g.sleep) return d < 22;
  const hunting = g.state === 'luta' || g.state === 'alerta';
  let range = (pl.crouch || pl.crawl ? SEE.cr : pl.run ? SEE.run : SEE.walk) * (ctx && ctx.lit ? ctx.lit(pl.x, pl.y - 20) : 1);
  if (hunting) range = Math.max(range * 1.6, 130);
  if (d > range) return false;
  if (g.cone && !hunting && d > 36) { const v = DIRV[g.dir]; if ((v[0] * dx + v[1] * dy) / d < .3) return false; }
  return losClear(g.x, g.y - 20, pl.x, pl.y - 20);
}
// anda até um ponto, pela grade quando não dá para ir reto; devolve false se não tem como chegar
function goTo(g, tx, ty, sp, dt, fx) {
  const d = hyp(tx - g.x, ty - g.y); if (d < 3) return true;
  let wx = tx, wy = ty;
  if (!walkClear(g.x, g.y, tx, ty)) {
    g.pathT = (g.pathT || 0) - dt;
    if (!g.path || g.pathT <= 0 || hyp(g.pathTo[0] - tx, g.pathTo[1] - ty) > 40) { g.path = findPath(g.x, g.y, tx, ty); g.pathTo = [tx, ty]; g.pathT = .9; }
    if (!g.path || !g.path.length) return false;
    while (g.path.length > 1 && hyp(g.path[0][0] - g.x, g.path[0][1] - g.y) < 10) g.path.shift();
    wx = g.path[0][0]; wy = g.path[0][1];
  } else g.path = null;
  const dx = wx - g.x, dy = wy - g.y, dd = hyp(dx, dy) || 1, s = sp * fx.spd * (fx.crawl ? .2 : 1);
  if (!g.act) g.dir = dirOf(dx, dy);
  g.moving = moveBy(g, dx / dd * Math.min(s, dd / dt), dy / dd * Math.min(s, dd / dt), dt); g.ph += dt * s * .105; g.run = sp > 90;
  if (!g.moving) g.pathT = 0;
  return true;
}
const say = (H, g, t) => { if (H.say) H.say(g, t); };
const pickLine = (arr, g) => arr[(g.lineI = ((g.lineI || 0) + 1) % arr.length)];
export function guardTick(g, pl, dt, H, T, ctx = {}) {
  const fx = effects(g.body);
  g.moving = false; g.run = false; g.crouch = false;
  const dp = hyp(pl.x - g.x, pl.y - g.y), plDown = pl.ko;
  g.cd = (g.cd || 0) - dt;
  g.mark = '';
  if (g.ko) {
    g.koT += dt;
    if (g.koT > g.koTime) {
      for (const k in g.body.p) { const q = g.body.p[k]; q.hp = Math.max(q.hp, q.max * .5); q.dis = false; q.bleed = 0; }
      g.body.blood = Math.max(g.body.blood, .7);
      getUp(g); g.sleep = false; g.state = dp < 160 && !plDown ? 'luta' : 'volta';
      say(H, g, dp < 160 ? 'Agora você vai ver…' : 'Ugh… minha cabeça.');
    }
    return;
  }
  if (g.act && g.act.k !== 'atk') { g.blocking = false; return; }
  const seen = canSee(g, pl, ctx);
  if (seen) { g.lastSeen = [pl.x, pl.y]; g.lostT = 0; } else g.lostT = (g.lostT || 0) + dt;
  const calm = g.state === 'posto' || g.state === 'ronda' || g.state === 'turno' || g.state === 'volta' || g.state === 'investigar';
  // viu: alerta
  // preso acorrentado não é fuga: o guarda dá uma bronca, confere a argola e vai embora
  if (calm && seen && !plDown && ctx.chained && ctx.chained()) {
    if (g.state === 'investigar' && hyp(pl.x - g.x, pl.y - g.y) < 120) { say(H, g, pickLine(['Quieto aí. Essa argola não sai.', 'Barulho de novo e você apanha.', 'Volta a cavar.'], g)); if (ctx.scold) ctx.scold(g); g.state = 'volta'; }
  } else if (calm && seen && !plDown) {
    g.sleep = false; g.state = 'alerta'; g.alertT = .7;
    say(H, g, g.met ? pickLine(['Você de novo!', 'Achei você!', 'Olha quem voltou.'], g) : g.area ? 'Ei! Um preso solto!' : 'Ei! Você aí! Volta pra mina!');
    g.met = true;
  }
  // ouviu: vai ver (quem dorme acorda)
  if (g.hear && (calm || g.state === 'posto')) {
    const h = g.hear; g.hear = null;
    if (g.state !== 'alerta') {
      if (g.sleep) { g.sleep = false; g.sleepT = 18 + R() * 8; say(H, g, 'Hm? Quem tá aí?'); }
      else if (g.state !== 'investigar') say(H, g, pickLine(['Ouvi alguma coisa.', 'Quem tá aí?', 'Hm?'], g));
      g.state = 'investigar'; g.inv = [h.x, h.y]; g.invT = 0; g.lookT = 0;
    }
  } else g.hear = null;
  const homeX = g.home.x, homeY = g.home.y, dHome = hyp(g.x - homeX, g.y - homeY);
  switch (g.state) {
    case 'posto': {
      // o sentinela cochila e acorda; os outros olham em volta de vez em quando
      if (g.sleeper) {
        g.sleepT = (g.sleepT ?? 20) - dt;
        if (g.sleepT <= 0) { g.sleep = !g.sleep; g.sleepT = g.sleep ? 28 + R() * 16 : 14 + R() * 8; if (!g.sleep) say(H, g, pickLine(['Hã… tô acordado.', '*boceja*', 'Que frio aqui embaixo.'], g)); }
      }
      if (dHome > 6) goTo(g, homeX, homeY, 40, dt, fx);
      else g.dir = g.sleep ? g.homeDir || 'd' : (g.cone && Math.sin(T * .35 + g.seed) > .82 ? (Math.sin(T * .9 + g.seed) > 0 ? 'u' : 'd') : g.homeDir || 'r');
      if (g.sleep) { g.mark = 'z'; g.crouch = true; }
      if (g.route) g.state = 'ronda';
      break;
    }
    case 'ronda': {
      const w = g.route[g.ri % g.route.length];
      if (g.waitT > 0) { g.waitT -= dt; g.dir = w[3] || g.dir; if (g.waitT <= 0) g.ri++; break; }
      if (hyp(w[0] - g.x, w[1] - g.y) < 8) { if (w[2]) g.waitT = w[2]; else g.ri++; break; }
      goTo(g, w[0], w[1], 46, dt, fx);
      break;
    }
    case 'turno': {
      // troca de turno: vai até o salão, conversa e volta para a ronda
      const p = g.turnoPos;
      if (hyp(p.x - g.x, p.y - g.y) > 8) goTo(g, p.x, p.y, 50, dt, fx);
      else { g.dir = p.dir || 'l'; g.turnoT -= dt; if (g.turnoT <= 0) { g.state = 'ronda'; } }
      break;
    }
    case 'investigar': {
      g.mark = '?';
      const [ix, iy] = g.inv; g.invT += dt;
      const ok = hyp(ix - g.x, iy - g.y) < 14 || g.invT > 12 || !goTo(g, ix, iy, 52, dt, fx);
      if (ok) {
        // chegou (ou não tem como chegar): olha em volta e desiste
        g.lookT += dt; g.dir = 'lurd'[Math.floor(g.lookT * 1.2) % 4];
        if (g.lookT > 3.4) { g.state = 'volta'; say(H, g, pickLine(['Deve ser rato.', 'Nada. Essa mina ainda vai cair.', 'Hmpf.'], g)); }
      }
      break;
    }
    case 'alerta':
      g.mark = '!'; g.dir = dirOf(pl.x - g.x, pl.y - g.y);
      g.alertT -= dt; if (g.alertT <= 0) { g.state = 'luta'; g.fightT = 0; }
      break;
    case 'luta': {
      g.fightT = (g.fightT || 0) + dt; if (g.fightT < 1.2) g.mark = '!';
      if (plDown) { g.state = 'volta'; g.blocking = false; say(H, g, 'Fica aí. Depois eu te levo de volta.'); break; }
      if (g.area ? !ctx.inArea(pl) : hyp(pl.x - homeX, pl.y - homeY) > (g.leash || 330)) {
        g.state = 'volta'; g.blocking = false; say(H, g, g.area ? 'Pode correr. As Correntes acham você lá fora.' : 'Vai, some daqui. Não vou correr atrás de você.'); break;
      }
      // perdeu você de vista: vai até onde viu por último
      if (g.lostT > 4) { g.state = 'investigar'; g.inv = g.lastSeen || [pl.x, pl.y]; g.invT = 0; g.lookT = 0; g.blocking = false; say(H, g, 'Onde você se meteu?'); break; }
      const reach = W(g).reach;
      const plAtk = pl.act && pl.act.k === 'atk' && !pl.act.hit;
      if (plAtk && dp < reach + 20 && !g.act && !g.reacted) {
        g.reacted = true;
        const r = R();
        if (r < .22 + g.st.bloqueio / 100 && fx.armL + fx.armR > .5 && g.stam > .1) { g.blocking = true; g.blockT = .55; }
        else if (r > .93 - g.st.esquiva / 250) startDodge(g, g.x - pl.x, g.y - pl.y);
      }
      if (!plAtk) g.reacted = false;
      if (g.blocking) { g.blockT -= dt; g.dir = dirOf(pl.x - g.x, pl.y - g.y); if (g.blockT <= 0) g.blocking = false; break; }
      if (g.act) break;
      if (g.stam < .15 || g.tired > 0) { goTo(g, g.x + (g.x - pl.x), g.y + (g.y - pl.y), 45, dt, fx); g.dir = dirOf(pl.x - g.x, pl.y - g.y); break; }
      const tx = seen ? pl.x : g.lastSeen ? g.lastSeen[0] : pl.x, ty = seen ? pl.y : g.lastSeen ? g.lastSeen[1] : pl.y;
      if (dp > reach + 2 || !seen) { if (!goTo(g, tx, ty, dp > 120 ? 105 : 62, dt, fx) && dp > reach + 30) g.lostT += dt * 2; }
      else if (dp < reach * .55) { goTo(g, g.x + (g.x - pl.x), g.y + (g.y - pl.y), 40, dt, fx); g.dir = dirOf(pl.x - g.x, pl.y - g.y); }
      else {
        g.dir = dirOf(pl.x - g.x, pl.y - g.y);
        const sx = -(pl.y - g.y) / dp, sy = (pl.x - g.x) / dp, side = Math.sin(T * .9 + g.seed) > 0 ? 1 : -1;
        if (g.cd > .3) moveBy(g, sx * side * 18 * fx.spd, sy * side * 18 * fx.spd, dt);
        if (g.cd <= 0) {
          const heavy = R() < .3, r = R(), aim = r < .62 ? 0 : r < .85 ? -1 : 1;
          if (startAttack(g, heavy, aim, pl)) g.cd = .7 + R() * .9 + (heavy ? .3 : 0);
        }
      }
      break;
    }
    case 'volta': {
      g.blocking = false;
      if (!plDown && dp < 60 && seen && (g.area ? ctx.inArea(pl) : hyp(pl.x - homeX, pl.y - homeY) < 300)) { g.state = 'luta'; g.fightT = 2; break; }
      if (g.route) { g.state = 'ronda'; break; }
      if (dHome > 8) { if (!goTo(g, homeX, homeY, 50, dt, fx)) { g.x = homeX; g.y = homeY; } } else g.state = 'posto';
      break;
    }
  }
  stamTick(g, dt, g.run || g.blocking);
}
void lerp;
