// Rahal: vida no ar (vento, poeira em riscos, bolas de feno rolando, insetos, poeira dos passos, capim que se curva).
import { TS, PW, PH, Rng, hyp, lerp } from './core.js?v=0.3.0';
import { kindAt, K } from './terreno.js?v=0.3.0';
import { blocked, TUFTS } from './mundo.js?v=0.3.0';
import { OPT } from './salvar.js?v=0.3.0';

export const WIND = { s: 1 };
export const parts = [];
export const tumbles = [];
const R = new Rng(99);
const MAXP = 700;

export function windTickAmb(T) {
  WIND.s = .7 + .5 * Math.sin(T * .31) + .35 * Math.max(0, Math.sin(T * 1.7)) * Math.max(0, Math.sin(T * .23));
}
export function dust(x, y, vx, kind, big) {
  if (parts.length > MAXP) return;
  parts.push({ x: x + R.r(-3, 3), y: y - 1, vx: vx + R.r(-6, 6) + WIND.s * 8, vy: R.r(-12, -3), life: big ? .9 : .7, max: big ? .9 : .7, c: kind === K.SAL ? 0xefe9da : kind === K.ASF ? 0x8a8478 : kind === K.ROCHA ? 0xa08a74 : 0xd8b888, s: 2, dust: 1 });
}
// cam: centro da câmera; vw/vh: tamanho da vista em pixels do mundo
export function ambientTick(dt, T, cam, vw, vh, people, indoor) {
  windTickAmb(T);
  const on = OPT.poeira;
  // riscos de poeira atravessando a tela com o vento
  if (on && !indoor) {
    const rate = 40 * WIND.s * (vw * vh) / (576 * 324) * .5;
    let n = rate * dt; while (n > 0 && parts.length < MAXP) {
      if (R.next() < n) parts.push({ x: cam.x - vw / 2 - 10, y: cam.y + R.r(-vh / 2, vh / 2), vx: R.r(90, 150) * WIND.s, vy: R.r(4, 16), life: 5, max: 5, c: R.next() < .5 ? 0xf0e2c8 : 0xd2b48c, a: .5, s: R.next() < .2 ? 2 : 1, streak: 1 });
      n -= 1;
    }
    // insetos zanzando perto do capim
    if (R.next() < dt * 2 && TUFTS.length) {
      for (let k = 0; k < 3; k++) {
        const t = TUFTS[(R.next() * TUFTS.length) | 0];
        if (Math.abs(t.x - cam.x) < vw / 2 && Math.abs(t.y - cam.y) < vh / 2) { parts.push({ x: t.x, y: t.y - 10, vx: 0, vy: 0, life: 4, max: 4, c: 0x2a1e14, s: 1, bug: 1, ph: R.r(0, 6) }); break; }
      }
    }
  }
  for (let i = parts.length - 1; i >= 0; i--) {
    const q = parts[i]; q.life -= dt;
    if (q.bug) { q.ph += dt * 9; q.vx = Math.cos(q.ph * 1.3) * 22; q.vy = Math.sin(q.ph * 1.7) * 14; }
    else { q.vy += (q.g || 0) * dt; if (q.dust) q.vx += WIND.s * 20 * dt; }
    q.x += q.vx * dt; q.y += q.vy * dt;
    if (q.life <= 0 || q.x > cam.x + vw) parts.splice(i, 1);
  }
  // bolas de feno: sempre algumas perto da câmera, rolando com o vento
  if (on && !indoor) {
    while (tumbles.length < 4) tumbles.push({ x: cam.x - vw / 2 - R.r(20, 200), y: cam.y + R.r(-vh / 2, vh / 2), vx: 0, vy: 0, r: R.r(6, 9), rot: 0, z: 0, vz: 0 });
  }
  for (let i = tumbles.length - 1; i >= 0; i--) {
    const t = tumbles[i];
    t.vx = lerp(t.vx, WIND.s * 55, dt * .8); t.vy = lerp(t.vy, Math.sin(T * .7 + t.r) * 8, dt);
    t.vz -= dt * 260; t.z += t.vz * dt; if (t.z <= 0) { t.z = 0; t.vz = R.r(30, 70) * WIND.s; }
    const nx = t.x + t.vx * dt, ny = t.y + t.vy * dt;
    if (blocked(nx, ny, 4)) { t.vx *= -.4; t.vz = 80; } else { t.x = nx; t.y = ny; }
    t.rot += t.vx * dt / t.r;
    if (!on || indoor || t.x > cam.x + vw / 2 + 240 || Math.abs(t.y - cam.y) > vh || t.x < cam.x - vw - 400) tumbles.splice(i, 1);
  }
  // capim se curva quando alguém passa
  for (const t of TUFTS) {
    if (Math.abs(t.x - cam.x) > vw / 2 + 40 || Math.abs(t.y - cam.y) > vh / 2 + 40) continue;
    let push = 0;
    for (const o of people) { const dx = t.x - o.x, dy = t.y - o.y; if (Math.abs(dy) < 12 && Math.abs(dx) < 16) push += (dx >= 0 ? 1 : -1) * (1 - Math.abs(dx) / 16); }
    t.bend = lerp(t.bend, push * 1.2, Math.min(1, dt * 10));
  }
}
export const tumbleDyn = () => tumbles.map(t => ({ spr: 'tumble', x: t.x, y: t.y - t.z, rot: t.rot, ax: 10, ay: 10, sy: t.y }));
void TS; void PW; void PH; void hyp;
