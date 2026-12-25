// Rahal, mini teste: quem anda com você (o Sarko, o Joca e o contratado) segue as mesmas regras de peso e de fôlego que você. Carregado
// demais, anda devagar e fica para trás; correr cansa; brigar e rolar com peso custa mais. Ninguém aparece do nada ao seu
// lado: quem ficou longe vem andando, passa pela mesma porta e chega quando chegar. Na ordem "Andar juntos", o grupo vai no
// passo de quem está mais lento.
import { pesoTotal, cargaMax, lentidao } from './itens.js?v=75';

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
  const treinado = () => { for (const j of nossos) j.corpo.bonusKg = 4 + Math.round((C.nivel(j, 'carga') - 1) * 0.7); };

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

  // ---------- fugir ----------
  // você corre para longe de quem quer briga: quem anda com você larga a luta e corre junto. Golpear, bloquear ou parar perto
  // do inimigo traz o grupo de volta para a briga. Quem está com a ordem de esperar não se mexe.
  const F = { on: false, n: 0, para: 0, golpe: -99, voz: -99 };
  function fuga(dt, perigos) {
    const l = perigos.filter(b => !!b.sub === !!eu.sub && dist(b, eu) < 1300);
    if (!l.length || eu.caido) { F.on = false; F.n = F.para = 0; return; }
    if (eu.estado === 'golpe' || eu.estado === 'puxa' || eu.bloqueando) { F.golpe = G.t; F.on = false; F.n = F.para = 0; return; }
    const p = l.reduce((a, b) => dist(b, eu) < dist(a, eu) ? b : a), d = dist(p, eu) || 1, v = Math.hypot(eu.vx, eu.vy);
    const sai = v > 60 && (eu.vx * (eu.x - p.x) + eu.vy * (eu.y - p.y)) / (v * d) > 0.25;
    if (F.on) {
      F.para = sai || eu.estado === 'rola' ? 0 : F.para + dt;
      if (F.para > 2.5 && d < 420) { F.on = false; F.n = F.para = 0; }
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
  return { segue, equipe, ajuda, peso, max, pesado, passo, treinado, corre, destino, andou, portas, pula, limite, fuga, foge, reclama, conta, passoDoPeso };
}
