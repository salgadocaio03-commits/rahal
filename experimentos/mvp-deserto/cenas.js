// Rahal, mini jogo: gente do mundo fazendo o que você também pode fazer (02/01/2027, parte 5 de "mais intuitivo").
// Três cenas, perto do começo: uma horta, alguém na pedra com a picareta, e um guarda levando um preso pela estrada.
// Nada vai no save: cada um está onde a hora manda. Ninguém aparece nem some com você olhando.
import { ROTAS, pontoDaRota, LUGAR } from './mundo.js?v=94';

export const HORTA_C = { x: LUGAR.cisterna.x - 420, y: LUGAR.cisterna.y + 250 }, PEDRA_C = { x: LUGAR.pedreira.x - 300, y: LUGAR.pedreira.y + 330 };
// [id, nome, cara, roupa, x, y, gesto, para que lado olha, das horas, até as horas]
export const QUEM = [
  ['iaia', 'Iaiá da horta', { raca: 'humano', corpo: 1, rosto: 1, nariz: 1, pele: 7, cabelo: 10, cabCor: 8, idade: 2, porte: 1, altura: 3, voz: 1 }, { tronco: 'tunica', pernas: 'calca', pes: 'sandalias', cabeca: 'chapeu' }, HORTA_C.x - 74, HORTA_C.y + 14, 'terra', 1, 6, 18.5],
  ['tito', 'Tito Pedreira', { raca: 'humano', rosto: 2, nariz: 3, pele: 5, cabelo: 4, cabCor: 1, barba: 1, porte: 3, altura: 5, voz: 2 }, { tronco: 'colete', pernas: 'calcaCarga', pes: 'botas' }, PEDRA_C.x - 52, PEDRA_C.y + 16, 'pica', 1, 7, 18],
];
const FALAS = {
  iaia: [['Barro, um pouco de lenha para a borda, e água todo dia. Não tem segredo. Tem costas doendo.', 'Quem tem um pedaço de chão faz uma dessas em uma tarde.'], ['Semente eu guardo no lenço. Se uma arranca do galho seco com você, não joga fora.'], ['Hoje a terra está boa. Amanhã a gente vê.']],
  tito: [['Ferro. Não brilha, mas o Ruço paga, e com ele na mão ainda conserta a sua arma.', 'A picareta eu comprei do Seu Lauro. Foi a minha melhor briga.'], ['Bate, respira, bate. Quem bate sem respirar cai antes da pedra.'], ['O barulho chama gente. Por isso eu olho para trás a cada três.']],
  guardaC: [['Esse aqui só apagou. Amarrei antes de ele acordar.', 'Vivo paga mais que morto, e anda com as próprias pernas.'], ['Algemas não afrouxam. Trapo, afrouxa. Aprendi do jeito ruim.']],
  presoC: [['Não me olha assim. Eu estava dormindo.'], ['Me solta? ...Não? Valeu a tentativa.']],
};

export function criaCenas(C) {
  const { G, eu, dist } = C, R0 = ROTAS[0], FIM = R0.paradas.find(p => p.lugar === 'ferrugem').s + 380, INI = R0.paradas.find(p => p.lugar === 'posto').s - 500, DT = 1e-6;
  const [iaia, tito] = QUEM.map(q => C.pessoa(q)), guarda = C.guarda(), preso = C.preso(), trab = [iaia, tito];
  for (const p of [...trab, guarda, preso]) p.cena = true;
  Object.assign(guarda, { id: 'guardaC', oculto: true }); Object.assign(preso, { id: 'presoC', oculto: true, atado: true });
  const some = p => !C.naTela(p) || !!eu.sub, VEL = 58;
  let s = null, dia = -1, fala = 9;
  const perto = (p, d) => !eu.sub && dist(p, eu) < d;
  function trabalha(p, [, , , , x, y, gesto, lado, de, ate], dt) {
    const h = C.hora(), vem = h >= de && h < ate;
    if (p.oculto === vem && some({ x, y })) Object.assign(p, { oculto: !vem, x, y });
    if (p.oculto) return;
    const ocupa = G.falando(p); p.tG = (p.tG || 0) + dt; p.vx = p.vy = 0; p.anda = false;
    p.gesto = !ocupa && p.tG % 11 < 7.5 ? gesto : null;
    if (p.gesto) { p.ang = lado * Math.PI / 2; p.dir = C.dirDe(p.ang); const b = Math.floor(p.tG / 1.1); if (gesto === 'pica' && b !== p.b && p.tG % 1.1 > 0.02) { p.b = b; if (perto(p, 1100)) C.som.em(p.x).picareta('ferro'); if (perto(p, 700)) C.lasca(PEDRA_C.x + 6, PEDRA_C.y - 50); } }
  }
  function leva(dt) {
    const h = C.hora(), vai = h >= 9.5 && h < 16;
    if (s === null) {
      if (!vai || dia === G.dia) return;
      const p = pontoDaRota(R0, INI); if (!some(p) || C.briga()) return;
      dia = G.dia; s = INI; [guarda, preso].forEach((g, i) => { const q = pontoDaRota(R0, INI + i * 78); Object.assign(g, { x: q.x, y: q.y + 46, oculto: false, caido: false }); }); return;
    }
    const espera = G.falando(guarda) || G.falando(preso) || C.briga();
    const chegou = R0.paradas && s >= FIM !== (INI >= FIM); if (!chegou && !espera) s += Math.sign(FIM - INI) * VEL * dt;
    const d = -Math.sign(FIM - INI);
    [guarda, preso].forEach((g, i) => { const q = pontoDaRota(R0, s + d * i * 78), dx = q.x - g.x, dy = q.y + 46 - g.y, n = Math.hypot(dx, dy); if (n > 260) { g.x = q.x; g.y = q.y + 46; } const v = espera || n < 4 ? 0 : Math.min(120, n * 3); if (n > 0.01) C.anda(g, dx / n * v, dy / n * v, dt); });
    if (chegou && some(guarda) && some(preso)) { s = null; guarda.oculto = preso.oculto = true; }
    if (!espera && perto(guarda, 420) && (fala -= dt) < 0) { fala = 22; if (dist(guarda, preso) < 200) C.balao(C.R() < 0.5 ? guarda : preso, C.R() < 0.5 ? 'Anda.' : '...', 2, 0); }
  }
  function passo(dt) { trab.forEach((p, i) => trabalha(p, QUEM[i], dt)); leva(dt); }
  const ocupado = () => trab.some(p => p.gesto && !p.oculto && perto(p, 1300));
  function prepara(t, pede) { if (!preso.oculto && perto(preso, 1500)) pede('preso/' + preso.arte, t); if (ocupado()) { C.mantem(t); for (const p of trab) if (p.gesto && perto(p, 1300)) C.folhaGesto(p); } }
  // o quadro do gesto de quem trabalha (null: as folhas ainda não chegaram)
  function quadro(p) {
    if (!p.gesto || !C.folhaGesto(p)) return null;
    if (p.gesto === 'terra') return 'terra' + (1 + Math.floor(p.tG / 0.3) % 2);
    const k = p.tG % 1.1; return 'pica' + (k < 0.16 ? 3 : k < 0.34 ? 4 : k > 1 ? 2 : 1);
  }
  const elo = () => !guarda.oculto && !preso.oculto && dist(guarda, preso) < 260 ? [guarda, preso] : null;
  const falaDe = c => { const l = FALAS[c.id], k = 'cena_' + c.id, n = G.conversa[k] = (G.conversa[k] ?? -1) + 1; C.abreFala(c.nome, l[Math.min(n, l.length - 1)]); };
  const comeca = () => { s = null; dia = -1; guarda.oculto = preso.oculto = true; };
  return { passo, prepara, quadro, elo, fala: falaDe, comeca, guarda, preso, trab, onde: () => s, todos: () => [...trab, guarda, preso], vai: v => { s = v; } };
}
