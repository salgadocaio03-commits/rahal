// Rahal: o motor das vilas vivas (26/12/2026). Cada pessoa tem hora para tudo, anda até lá, entra pela porta, senta, sobe na
// pedra, conversa com quem está do lado. As regiões (vilapedra.js, beirafunda.js, vilaqueimada.js, portoseco.js, feira.js, vigilia.js)
// só dizem quem é a gente e onde fica cada coisa.
//
// GENTE: [id, nome, dica, folha de reserva, ela, [[hora, lugar], ...]]  (o último lugar vale até o primeiro do dia seguinte)
// lugar: { x, y } e, se quiser: ronda (raio do passeio), dir, senta (2 ou 6), alto (sobe até ali), some (foi dormir), fixo (na mina,
// termina o que faz na sua frente), e o que a pessoa está fazendo (afia, trabalha, cochila...: vira fala solta em FALA_RUA).
// lá dentro: sub, porta (do lado de fora) e sala ([x, y, w, h]).
export const dentroDe = (sala, porta) => (dx, dy, ex) => ({ x: sala[0] + dx, y: sala[1] + dy, sub: true, porta, sala, ...ex });
export const some = p => ({ ...p, some: true });
export const dicas = l => Object.fromEntries(l.map(g => [g[0], g[2]]));

export function criaPovoado(C, { L, marca, gente, salas = [], raio = 2600, saida, contratado = null, foi = () => false, troca = (c, q) => q, FALA_RUA = {}, PAPO = [], calado = () => false, fora = null }) {
  const { G, eu, dist, R, entre, som, balao, naTela, anda, move } = C;
  const l = gente.map(([id, nome, , folha, ela, ag]) => { const c = id === contratado ? C.cidadao(id) : C.cid(id, nome, folha, ag[0][1].x, ag[0][1].y, { ela: !!ela, alcance: 130 }); return Object.assign(c, { [marca]: true, sub: !!ag[0][1].sub, ag, povo: false, casa: { x: L.x, y: L.y } }); });
  const de = id => l.find(c => c.id === id);
  const perto = (r = 2200) => !eu.sub && Math.hypot(eu.x - L.x, eu.y - L.y) < r || eu.sub && salas.some(([x, y, w, h]) => eu.x > x - 40 && eu.x < x + w + 40 && eu.y > y - 40 && eu.y < y + h + 80);
  let ultH = -1, voz = 14;
  const FORA = fora || some({ x: L.x, y: L.y });
  const lugar = (c, h) => { if (foi(c)) return FORA; let q = c.ag[c.ag.length - 1][1]; for (const [de0, p] of c.ag) if (h >= de0) q = p; return troca(c, q); };
  function poe(c, q) {
    Object.assign(c, { x: q.x, y: q.y, sub: !!q.sub, oculto: !!q.some, alto: q.alto || 0, chegou: true, rota: null, vx: 0, vy: 0, anda: false, alvo: null, espera: entre(2, 6), estado: 'livre' });
    if (q.dir !== undefined || q.senta) { c.dir = q.senta || q.dir; c.ang = c.dir * Math.PI / 4; }
    if (q.senta) { c.sentado = q.senta; c.banco = { x: q.x, y: q.y }; } else { c.sentado = undefined; }
  }
  const vejo = (x, y, sub) => !!sub === !!eu.sub && naTela({ x, y });
  // anda até um ponto; com parede no meio, dá a volta. Devolve verdadeiro ao chegar
  function vai(c, x, y, vel, dt, folga = 12) {
    const w = !c.sub && C.pier && C.pier(c.x, c.y, x, y); if (w) { x = w.x; y = w.y; }   // no lago, pela passarela
    const d = Math.hypot(x - c.x, y - c.y); if (!w && d < folga) { anda(c, 0, 0, dt); c.rota = null; return true; }
    c.preso = (c.preso || 0) + dt; if (c.preso > 1) { c.preso = 0; const naVolta = c.rota && c.rota.length, parou = Math.hypot(c.x - (c.px || 0), c.y - (c.py || 0)) < vel * 0.3, raspa = !naVolta && c.pd !== undefined && c.pa === x + y && d > c.pd - vel * 0.3; if ((parou || raspa) && !c.sub) c.rota = C.procura(c, { x, y }) || c.rota; c.px = c.x; c.py = c.y; c.pd = d; c.pa = x + y; }   // raspa: anda de lá para cá na cerca e não chega mais perto
    let tx = x, ty = y; if (c.rota && c.rota.length) { const p = c.rota[0]; tx = p.x; ty = p.y; if (Math.hypot(tx - c.x, ty - c.y) < 18) c.rota.shift(); }
    const dx = tx - c.x, dy = ty - c.y, m = Math.hypot(dx, dy) || 1; anda(c, dx / m * vel, dy / m * vel * 0.78, dt); move(c, dt); return false;
  }
  function leva(c, q, dt) {   // do lugar onde está até q, entrando e saindo pelas portas
    c.demora = (c.demora || 0) + dt;
    if (c.demora > 75 && !vejo(c.x, c.y, c.sub) || !vejo(c.x, c.y, c.sub) && !vejo(q.x, q.y, q.sub) && !(q.porta && vejo(q.porta.x, q.porta.y, false)) && !(c.sala && !eu.sub && vejo(c.saiu.x, c.saiu.y, false))) return poe(c, q);
    if (c.alto > 0 && !(q.alto && Math.hypot(c.x - q.x, c.y - q.y) < 14)) { c.dir = 4; c.ang = Math.PI; anda(c, 0, 1, dt); c.vx = c.vy = 0; c.anda = true; c.ph = (c.ph || 0) + dt * 7; c.dir = 4; c.alto = Math.max(0, c.alto - 74 * dt); return; }
    if (c.sub && !(q.sub && q.sala === c.sala)) {
      const s = c.sala || salas[0]; if (!eu.sub || !vejo(c.x, c.y, true) || vai(c, s[0] + s[2] / 2, s[1] + s[3] - 14, 66, dt, 20)) { const p = c.saiu || saida; Object.assign(c, { sub: false, x: p.x, y: p.y + 8, rota: null, sala: null }); if (vejo(c.x, c.y, false)) som.em(c.x).porta(); }
      return;
    }
    if (q.sub && !c.sub && eu.sub) { Object.assign(c, { sub: true, x: q.sala[0] + q.sala[2] / 2, y: q.sala[1] + q.sala[3] - 16, rota: null }); c.sala = q.sala; som.em(c.x).porta(); }   // visto lá de dentro: a porta abre e ele entra
    const a = q.sub && !c.sub ? q.porta : q;
    const naPorta = a !== q && Math.abs(c.x - a.x) < 24 && c.y > a.y && c.y - a.y < 90;   // a porta pode ficar para dentro da caixa da casa: parado bem na frente dela, já chegou
    if (!naPorta && !vai(c, a.x, a.y, 66, dt, q.alto ? 10 : 12)) return;
    if (a !== q) { if (vejo(c.x, c.y, false)) som.em(c.x).porta(); if (!eu.sub) return poe(c, q); Object.assign(c, { sub: true, x: q.sala[0] + q.sala[2] / 2, y: q.sala[1] + q.sala[3] - 16 }); return; }
    if (q.alto) { if (c.alto < q.alto) { c.x = q.x; c.y = q.y; c.dir = 4; c.ang = Math.PI; c.anda = true; c.ph = (c.ph || 0) + dt * 7; c.alto = Math.min(q.alto, c.alto + 66 * dt); return; } }
    if (q.some && vejo(c.x, c.y, false) && !q.quieto) som.em(c.x).porta();
    poe(c, q);
  }
  function passo(dt) {
    const h = C.hora(), pulou = ultH < 0 || Math.min(Math.abs(h - ultH), 24 - Math.abs(h - ultH)) > 0.25; ultH = h;
    const aqui = perto(raio);
    for (const c of l) {
      if (c.contratado || c.solto || c.cativo) { c.qual = null; c.alto = 0; c.sentado = undefined; continue; }   // solto: outra parte da região está mandando nele agora
      const q = lugar(c, h);
      if (c.qual !== q && c.qual && c.qual.fixo && eu.sub && !c.oculto && vejo(c.x, c.y, true)) continue;   // na sua frente, na mina, ele termina o que está fazendo
      if (c.qual !== q) { c.saiu = c.qual && c.qual.porta || c.saiu || saida; c.sala = c.qual && c.qual.sala || c.sala; const antes = c.qual; c.qual = q; c.demora = 0; c.chegou = false; c.sentado = undefined; if (pulou || !antes || !aqui || q.fixo && eu.sub) poe(c, q); else if (c.oculto && !foi(c)) { c.oculto = false; if (!c.sub && vejo(c.x, c.y, false)) som.em(c.x).porta(); } }
      if (q.sala) { if (c.chegou) { c.sala = q.sala; c.saiu = q.porta; } }
      if (!c.chegou) { if (pulou || !aqui) poe(c, q); else if (G.falando(c)) { anda(c, 0, 0, dt); } else leva(c, q, dt); continue; }
      if (c.oculto || !aqui || !!c.sub !== !!eu.sub) continue;
      if (q.ronda && !G.falando(c) && dist(c, eu) > 90) {
        c.espera -= dt; if (!c.alvo && c.espera < 0) { const a = R() * 6.28, d = entre(0.3, 1) * q.ronda; c.alvo = { x: q.x + Math.cos(a) * d, y: q.y + Math.sin(a) * d * (q.chato || 0.6), t: 7 }; }
        if (c.alvo) { c.alvo.t -= dt; if (vai(c, c.alvo.x, c.alvo.y, 48, dt) || c.alvo.t < 0) { c.alvo = null; c.espera = entre(3, 10); anda(c, 0, 0, dt); } } else anda(c, 0, 0, dt);
      } else if (!q.senta) { if (c.alvo) c.alvo = null; anda(c, 0, 0, dt); }
      for (const k in FALA_RUA) if (q[k]) { if (!G.fala && R() < dt * 0.05 && dist(c, eu) < 620) { balao(c, FALA_RUA[k][R() * FALA_RUA[k].length | 0], 2, 0); if (k === 'afia') som.em(c.x).cascalho(0.2); } break; }
    }
    passoVoz(dt);
  }
  // conversa entre eles, de longe em longe, para quem está perto ouvir
  function passoVoz(dt) {
    if (G.fala || G.menu || calado() || (voz -= dt) > 0 || !perto(1500)) return; voz = entre(16, 30);
    const vale = PAPO.filter(([a, b]) => { const x = de(a), y = de(b); return x && y && !x.oculto && !y.oculto && !x.contratado && !y.contratado && !!x.sub === !!eu.sub && !!y.sub === !!eu.sub && dist(x, y) < 760 && naTela(x) && naTela(y); }); if (!vale.length) return;
    const p = vale[R() * vale.length | 0]; p.slice(2).forEach((t, i) => balao(de(p[i % 2]), t, 2.6, i * 2.7));
  }
  const zera = () => { ultH = -1; for (const c of l) { c.qual = null; c.chegou = false; c.demora = 0; c.alto = 0; c.solto = false; } };
  return { l, de, perto, lugar, poe, vejo, vai, leva, passo, zera };
}
