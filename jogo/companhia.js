// Rahal: quem anda com você (o Sarko, o Joca e o contratado) segue as mesmas regras de peso e de fôlego que você. Carregado
// demais, anda devagar e fica para trás; correr cansa; brigar e rolar com peso custa mais. Ninguém aparece do nada ao seu
// lado: quem ficou longe vem andando, passa pela mesma porta e chega quando chegar. Na ordem "Andar juntos", o grupo vai no
// passo de quem está mais lento.
import { peloPier } from './fora.js?v=96';
import { pesoTotal, cargaMax, lentidao } from './itens.js?v=96';

const PERTO = 700;   // quem está a esta distância atravessa a porta junto com você
// passou do limite, o passo cai; no dobro do limite, quase se arrasta (vale para você também)
export const passoDoPeso = (kg, max) => (kg <= max ? 1 : 0.6 - 0.3 * Math.min(1, kg / max - 1));

export function criaCompanhia(C) {
  const { G, eu, nossos, dist } = C;
  const segue = j => !j.preso && !j.foi && !j.caido && !j.oculto && j.modo === 'segue';
  const equipe = () => [...nossos, C.merc()].filter(j => j && !j.preso && !j.foi);

  // ---------- o peso ----------
  // perto de você, cada um dos dois segura até 12 quilos do que passa do seu limite: entram na conta dele
  const braco = j => j.nosso && segue(j) && !!j.sub === !!eu.sub && dist(j, eu) < 600 ? Math.round(Math.max(0, Math.min(12, max(j) - pesoTotal(j.corpo)))) : 0;
  const ajuda = () => nossos.reduce((s, j) => s + braco(j), 0);
  const segura = j => { const b = eu.corpo.ajuda ? braco(j) : 0; return b && b / Math.max(b, eu.corpo.ajuda) * Math.max(0, Math.min(eu.corpo.ajuda, pesoTotal(eu.corpo) - (cargaMax(eu.corpo) - eu.corpo.ajuda))); };   // com dois, o peso se divide
  const peso = j => pesoTotal(j.corpo) + segura(j);
  const max = j => cargaMax(j.corpo);
  const pesado = j => peso(j) > max(j) * 0.8;
  // o quanto do passo normal ele consegue agora
  const passo = j => passoDoPeso(peso(j), max(j)) * (1 - lentidao(j.corpo)) * (j.vida < 0.3 ? 0.82 : 1) * C.perna(j);
  // (4: a roupa e o cantil também pesam; os dois já carregavam carga antes)
  const treinado = () => { for (const j of nossos) j.corpo.bonusKg = 4 + Math.round((C.nivel(j, 'carga') - 1) * 0.7) + C.kg(j); };

  // ---------- o fôlego de quem corre ----------
  function corre(j, dt, quer) {   // pode correr agora? (sem fôlego, anda até recuperar metade)
    if (j.fol < 0.08) j.ofega = true; else if (j.fol > 0.5) j.ofega = false;
    const vai = quer && !j.ofega && j.vida > 0.15 && C.podeCorrer(j);
    if (vai) { j.fol = Math.max(0, j.fol - 0.17 * (pesado(j) ? 1.35 : 1) * dt); j.folPausa = 0.4; }
    return vai;
  }

  // ---------- andar atrás de você ----------
  // devolve para onde ele vai: a posição dele na fila, ou a porta por onde você passou
  function destino(j, fila) { return !!j.sub !== !!eu.sub && j.rastro ? [j.rastro.x, j.rastro.y] : fila; }
  // longe da tela, o que barra não segura para sempre: depois de um instante empacado, ele acha o caminho
  function andou(j, x0, y0, quer, dt) {
    if (quer < 20 || C.naTela(j)) { j.empaca = 0; return; }
    const ok = Math.hypot(j.x - x0, j.y - y0) > quer * dt * 0.4; j.empaca = Math.max(0, (j.empaca || 0) + (ok ? -dt * 2 : dt));
    if (j.empaca > 1.2) j.fura = 1.6;
    if (j.fura > 0) { j.fura -= dt; j.x = x0 + j.vx * dt; j.y = y0 + j.vy * dt; }
  }
  // você entrou ou saiu de algum lugar: quem está perto vai junto; quem ficou longe anda até a porta primeiro
  let antes = null;
  function portas(lista) {
    if (antes && antes.sub !== !!eu.sub) for (const o of lista) if (!!o.sub === antes.sub) o.rastro = { x: antes.x, y: antes.y, longe: !o.fera && dist(o, antes) > PERTO };
    antes = { x: eu.x, y: eu.y, sub: !!eu.sub };
    for (const o of lista) {
      if (!!o.sub === !!eu.sub) { o.rastro = null; continue; }
      if (!o.rastro || !o.rastro.longe || dist(o, o.rastro) < 90) { Object.assign(o, { sub: !!eu.sub, x: eu.x - 60, y: eu.y + 24, vx: 0, vy: 0, rastro: null, empaca: 0 }); }
    }
  }
  // o tempo pulou (dormir, viajar): quem vinha atrás andou esse tempo todo
  function pula(min) {
    for (const j of equipe()) { if (!segue(j)) continue;
      const alvo = !!j.sub !== !!eu.sub && j.rastro ? j.rastro : eu, d = dist(j, alvo), anda = 98 * passo(j) * min;
      if (d < 260) continue;
      if (anda >= d) Object.assign(j, { sub: !!eu.sub, x: eu.x - 70, y: eu.y + 26, vx: 0, vy: 0, rastro: null });
      else { j.x += (alvo.x - j.x) * anda / d; j.y += (alvo.y - j.y) * anda / d; }
    }
  }

  // ---------- andar juntos ----------
  function limite() {   // o passo de quem está mais lento, com você (1: ninguém segura)
    if (!G.juntos || C.briga()) return 1;
    return equipe().filter(j => segue(j) && !!j.sub === !!eu.sub && dist(j, eu) < 900).reduce((m, j) => Math.min(m, passo(j) * (dist(j, eu) > 320 ? 0.8 : 1)), 1);
  }

  // ---------- o caminho até você ----------
  // em linha reta quando dá. Com parede no meio, quem vem atrás procura a volta (pelo portão, pela esquina da casa). Se ela for
  // comprida demais para a conta, segue os seus passos: a trilha dos lugares por onde você andou.
  const R0 = 15, VE = 1000, trilha = [];
  let passoN = 0;
  const solido = c => !c.chao && c.tipo === 'peca' && (c.caixas || c.raio) && !(c.oculto && c.vai);
  function pisou() {
    const u = trilha[trilha.length - 1], d = u ? Math.hypot(eu.x - u.x, eu.y - u.y) : 0;
    if (u && (u.sub !== !!eu.sub || d > 260)) trilha.length = 0;   // porta, carona ou save novo: a trilha antiga não leva até aqui
    if (!u || !trilha.length || d > 40) { trilha.push({ x: eu.x, y: eu.y, sub: !!eu.sub, n: ++passoN }); if (trilha.length > 600) trilha.splice(0, 100); }
  }
  // só o que é sólido, em faixas de 2048 de largura: olhar o mapa inteiro a cada pergunta custava até 6 ms num quadro
  const FX = { de: null, n: 0, t: -1, vao: 0, m: new Map() };
  function* faixas(x0, x1) {
    const l = C.coisas();
    if (FX.de !== l || FX.n !== l.length || Math.abs(G.t - FX.t) > 5) {
      FX.m.clear(); FX.vao = 0; for (const c of l) if (!c.chao && c.tipo === 'peca' && (c.caixas || c.raio)) { const k = Math.floor(c.x / 2048); let f = FX.m.get(k); if (!f) FX.m.set(k, f = []); f.push(c); FX.vao = Math.max(FX.vao, c.vao || 0); }
      FX.de = l; FX.n = l.length; FX.t = G.t;
    }
    for (let k = Math.floor((x0 - 420 - FX.vao) / 2048); k <= Math.floor((x1 + 420 + FX.vao) / 2048); k++) { const f = FX.m.get(k); if (f) yield* f; }
  }
  function paredes(x0, y0, x1, y1) {   // as caixas sólidas dentro deste retângulo, já com a folga do corpo
    const l = [];
    for (const c of faixas(x0, x1)) { const v = 420 + (c.vao || 0); if (c.x < x0 - v || c.x > x1 + v || c.y < y0 - v || c.y > y1 + v || !solido(c)) continue;
      for (const [bx, by, bw, bh] of c.caixas || [[-c.raio, -c.raio * 0.55, c.raio * 2, c.raio * 1.1]]) { const q = [c.x + bx - R0, c.y + by - R0 * 0.6, c.x + bx + bw + R0, c.y + by + bh + R0 * 0.6]; if (q[2] > x0 && q[0] < x1 && q[3] > y0 && q[1] < y1) l.push(q); } }
    return l;
  }
  function livre(ax, ay, bx, by, l, folga = 0) {   // folga: na volta, passa um pouco mais longe da quina, para não raspar nela
    const dx = bx - ax, dy = by - ay;
    for (let [x0, y0, x1, y1] of l) {
      if (folga && !(ax > x0 - folga && ax < x1 + folga && ay > y0 - folga && ay < y1 + folga)) { x0 -= folga; y0 -= folga; x1 += folga; y1 += folga; }
      let a = 0, b = 1;
      if (Math.abs(dx) < 1e-6) { if (ax <= x0 || ax >= x1) continue; } else { const p = (x0 - ax) / dx, q = (x1 - ax) / dx; a = Math.max(a, Math.min(p, q)); b = Math.min(b, Math.max(p, q)); }
      if (Math.abs(dy) < 1e-6) { if (ay <= y0 || ay >= y1) continue; } else { const p = (y0 - ay) / dy, q = (y1 - ay) / dy; a = Math.max(a, Math.min(p, q)); b = Math.min(b, Math.max(p, q)); }
      if (b - a > 1e-4) return false;
    }
    return true;
  }
  const entreOs = (o, p) => paredes(Math.min(o.x, p.x) - 1, Math.min(o.y, p.y) - 1, Math.max(o.x, p.x) + 1, Math.max(o.y, p.y) + 1);
  // tem parede entre os dois? (para não brigar com quem está do outro lado do muro)
  const tapado = (o, p) => !o.sub && !p.sub && !livre(o.x, o.y, p.x, p.y, entreOs(o, p));
  // a flecha para em casa, muro e coisa alta; por cima de barril, cerca baixa e barricada ela passa
  const alta = c => c.caixas && c.img && (c.img.height >= 130 || c.muro) && !/^(jaula|gaiola)/.test(c.nome || '');
  function parede(ax, ay, bx, by) {
    const x0 = Math.min(ax, bx) - 1, x1 = Math.max(ax, bx) + 1, y0 = Math.min(ay, by) - 1, y1 = Math.max(ay, by) + 1;
    for (const c of faixas(x0, x1)) { const v = 420 + (c.vao || 0); if (c.x < x0 - v || c.x > x1 + v || c.y < y0 - v || c.y > y1 + v || !solido(c) || !alta(c)) continue;
      for (const [x, y, w, h] of c.caixas) if (w >= 50 && h >= 24 && !livre(ax, ay, bx, by, [[c.x + x, c.y + y, c.x + x + w, c.y + y + h]])) return true; }
    return false;
  }
  // a volta por uma grade larga; não achou (porteira de curral, beco), tenta de novo com a grade fina
  const procura = (o, p) => volta(o, p, 48, 120) || volta(o, p, 24, 240) || Math.hypot(o.x - p.x, o.y - p.y) < 2400 && volta(o, p, 12, 240) || null;
  function volta(o, p, CEL, LADO) {
    const ox = (o.x + p.x) / 2 - LADO * CEL / 2, oy = (o.y + p.y) / 2 - LADO * CEL / 2, cheio = new Uint8Array(LADO * LADO), de = new Int32Array(LADO * LADO).fill(-1), F = LADO * CEL;
    const M0 = CEL > 30 ? 8 : 1; const lim = v => Math.max(0, Math.min(LADO - 1, v));
    for (const [x0, y0, x1, y1] of paredes(ox, oy, ox + F, oy + F)) for (let gy = lim(Math.floor((y0 - M0 - oy) / CEL)); gy <= lim(Math.floor((y1 + M0 - oy) / CEL)); gy++) for (let gx = lim(Math.floor((x0 - M0 - ox) / CEL)); gx <= lim(Math.floor((x1 + M0 - ox) / CEL)); gx++) cheio[gy * LADO + gx] = 1;
    const cel = q => lim(Math.floor((q.y - oy) / CEL)) * LADO + lim(Math.floor((q.x - ox) / CEL)), px = i => ({ x: ox + (i % LADO + 0.5) * CEL, y: oy + (Math.floor(i / LADO) + 0.5) * CEL });
    const fim = cel(p); let ini = cel(o);
    if (cheio[ini]) {   // encostado na cerca: começa do chão livre mais perto que dá para alcançar em linha reta
      const V = paredes(o.x - 99, o.y - 99, o.x + 99, o.y + 99), gx = ini % LADO, gy = (ini - gx) / LADO; let m = 1e9, k = ini;
      for (let b = Math.max(0, gy - 3); b <= Math.min(LADO - 1, gy + 3); b++) for (let a = Math.max(0, gx - 3); a <= Math.min(LADO - 1, gx + 3); a++) { const n = b * LADO + a, q = px(n), d = Math.hypot(q.x - o.x, q.y - o.y); if (!cheio[n] && d < m && livre(o.x, o.y, q.x, q.y, V)) { m = d; k = n; } }
      ini = k;
    }
    const fila = [ini]; de[ini] = ini; let bom = ini, bd = 1e9;
    for (let k = 0; k < fila.length; k++) {
      const i = fila[k], q = px(i), d = Math.hypot(q.x - p.x, q.y - p.y); if (d < bd) { bd = d; bom = i; } if (i === fim) break;
      const x = i % LADO, y = (i - x) / LADO;
      for (const [a, b] of [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]) { const n = b * LADO + a; if (a < 0 || b < 0 || a >= LADO || b >= LADO || de[n] >= 0 || cheio[n]) continue; de[n] = i; fila.push(n); }
    }
    const l = []; for (let i = bom; i !== ini; i = de[i]) l.push(px(i));
    return bd < 200 ? l.reverse().map(q => ({ ...q, n: ++passoN })) : null;
  }
  const reto = (o, p) => [p.x, o.y + (p.y - o.y) / 0.78];   // o passo para cima e para baixo é mais curto: sem isto ele faz curva e bate na quina
  // para onde ele anda agora: [tx, ty] em linha reta, ou o próximo ponto da volta
  function guia(o, tx, ty, dt, quem = eu) {   // quem: de quem ele está atrás (os inimigos também dão a volta)
    if (!o.sub && !o.nada) { const w = peloPier(o.x, o.y, tx, ty); if (w) return [w.x, w.y]; }   // o Porto da Beira-Funda: em volta do lago, pela passarela
    const g = o.guia || (o.guia = { t: 0, p: null, l: null, busca: 0, ate: null, preso: false, m: 0, x: 0, y: 0 });
    if (o.sub || quem.sub || dist(o, quem) > 6000) { g.p = g.l = null; return [tx, ty]; }
    g.t -= dt; g.busca -= dt;
    if ((g.m += dt) > 1) { g.preso = !!g.p && Math.hypot(o.x - g.x, o.y - g.y) < 45; g.m = 0; g.x = o.x; g.y = o.y; }   // empacou: procura de novo
    if (g.t > 0 && !(g.p && Math.hypot(g.p.x - o.x, g.p.y - o.y) < 14)) return g.p ? reto(o, g.p) : [tx, ty];
    g.t = 0.3 + Math.random() * 0.1;
    const alvo = { x: tx, y: ty }, l = entreOs(o, alvo);
    if (livre(o.x, o.y, tx, ty, l)) { g.p = g.l = null; g.fechado = false; return [tx, ty]; }
    const V = paredes(o.x - VE, o.y - VE, o.x + VE, o.y + VE);
    // o ponto mais à frente que ele enxerga, e nunca um atrás do que já escolheu (senão fica indo e voltando na quina)
    const ve = (lista, folga, n) => { for (let i = lista.length - 1; i >= 0 && lista[i].n >= n; i--) { const q = lista[i]; if (Math.abs(q.x - o.x) < VE && Math.abs(q.y - o.y) < VE && livre(o.x, o.y, q.x, q.y, V, folga)) return Math.hypot(q.x - o.x, q.y - o.y) < 14 ? lista[i + 1] || null : q; } return null; };
    const ate = lista => { const n = g.p ? g.p.n : 0; return ve(lista, 6, n) || ve(lista, 0, n) || n && (ve(lista, 6, 0) || ve(lista, 0, 0)) || null; };
    // a volta calculada primeiro (ela desvia dos apertos); se não houver, os seus passos
    if (g.busca <= 0 && (!g.l || Math.hypot(g.ate.x - quem.x, g.ate.y - quem.y) > 260 || g.preso)) { g.busca = quem === eu && !o.inimigo ? 1.6 : 2; g.preso = false; g.p = null; g.l = procura(o, quem); g.ate = { x: quem.x, y: quem.y }; }
    g.p = g.l && ate(g.l) || (quem === eu ? ate(trilha) : null); g.fechado = !g.p;
    return g.p ? reto(o, g.p) : [tx, ty];
  }

  // ---------- fugir ----------
  // você corre para longe de quem quer briga: quem anda com você larga a luta e corre junto. Golpear, bloquear ou parar perto
  // do inimigo traz o grupo de volta para a briga. Quem está com a ordem de esperar não se mexe.
  const F = { on: false, n: 0, para: 0, golpe: -99, voz: -99 };
  function fuga(dt, perigos) {
    const l = perigos.filter(b => !!b.sub === !!eu.sub && dist(b, eu) < 1300);
    if (!l.length || eu.caido) { F.on = false; F.n = F.para = 0; return; }
    if (eu.estado === 'golpe' || eu.estado === 'puxa' || eu.bloqueando) { F.golpe = G.t; F.on = false; F.n = F.para = 0; return; }
    const p = l.reduce((a, b) => dist(b, eu) < dist(a, eu) ? b : a), d = dist(p, eu) || 1, v = Math.hypot(eu.vx, eu.vy);
    const sai = v > 60 && (eu.estado === 'livre' || eu.estado === 'rola') && (eu.vx * (eu.x - p.x) + eu.vy * (eu.y - p.y)) / (v * d) > 0.25;
    if (F.on) {
      F.para = sai || eu.estado === 'rola' ? Math.max(0, F.para - dt * 3) : F.para + dt;   // (o tranco de um golpe não é fugir)
      if (F.para > 1.8 && d < 420) { F.on = false; F.n = F.para = 0; }
      return;
    }
    F.n = sai && eu.correndo ? F.n + dt : Math.max(0, F.n - dt * 2);
    if (F.n < (G.t - F.golpe > 6 ? 0.45 : 1.1)) return;   // no meio da luta, uma corrida curta para tomar distância ainda não é fuga
    F.on = true; F.para = 0;
    const j = equipe().filter(o => segue(o) && dist(o, eu) < 900).sort((a, b) => dist(a, eu) - dist(b, eu))[0];
    if (j && G.t - F.voz > 14) { F.voz = G.t; C.balao(j, C.um(j.nosso === 'joca' ? ['Larga. Corre.', 'Essa não é nossa.'] : ['Corre, corre!', 'Pernas pra que te quero!']), 1.8, 0); }
  }
  const foge = () => F.on;

  // ---------- ele avisa, de vez em quando ----------
  let fala = 0;
  function reclama(j, dt) {
    if ((fala -= dt) > 0 || !segue(j) || C.briga() || !C.naTela(j)) return;
    if (peso(j) > max(j)) { fala = 40; C.balao(j, C.um(j.nosso === 'joca' ? ['Isso pesa mais que sal.', 'Na fila pelo menos paravam.', 'Vai indo. Eu alcanço.'] : ['Pera... isso pesa.', 'Tá muita coisa aqui nas costas.', 'Vai indo. Eu alcanço.']), 2.2, 0); }
    else if (j.ofega && dist(j, eu) > 420) { fala = 40; C.balao(j, C.um(['Espera... deixa eu respirar.', 'Calma, não some.']), 2.2, 0); }
  }
  const conta = j => `${peso(j).toFixed(1).replace('.', ',')} / ${max(j)} kg`;
  return { segue, equipe, ajuda, peso, max, pesado, passo, treinado, corre, destino, andou, portas, pula, limite, pisou, procura, guia, tapado, parede, fuga, foge, reclama, conta, passoDoPeso };
}
