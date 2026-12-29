// Rahal, mini teste: os animais das terras novas (v56): a ficha de cada um, onde moram e o jeito próprio de cada espécie.
// O corpo comum (morder, levar golpe, cair, voltar) continua em jogo.js. Aqui fica só o que é diferente.
import { PLANTA, REG, naPlanta, leva } from './regioes.js?v=85';
import { NA_PLANTA as N, ESTRADAS0, ESTRADAS_NOVAS, PARADAS, PARADAS0, LAGO0 as LAGO } from './terras.js?v=85';

const m = (dano, alc, prep, bote, rec, salto, eq, cd, mais = {}) => ({ dano, alc, prep, bote, rec, salto, eq, cd, ...mais });
// voa: ave que levanta voo · enterra: some na areia · sob: nada debaixo da crosta · finge: parada, parece outra coisa · noturno: de dia mal se mexe
export const FERA_NOVA = {
  cabra: { nome: 'Cabra-do-paredão', vida: 0.9, eq: 0.9, anda: 60, corre: 290, vista: 330, vistaNoite: 220, territorio: 1600, foge: true, junto: true, raio: 22,
    morde: m(0.06, 70, 0.3, 0.2, 0.6, 300, 0.3, [1.5, 2.5]), cai: [['carneBicho', 2], ['couro', 1]] },
  quebraossos: { nome: 'Quebra-ossos', vida: 0.7, eq: 0.7, anda: 40, corre: 330, vista: 260, vistaNoite: 160, territorio: 3000, voa: true, carniceiro: true, raio: 18,
    morde: m(0.05, 64, 0.3, 0.2, 0.6, 260, 0.1, [1.5, 2.5]), cai: [['pluma', 1]] },
  orelhapreta: { nome: 'Orelha-preta', vida: 1.1, eq: 1, anda: 72, corre: 300, vista: 520, vistaNoite: 560, territorio: 1300, noturno: true, raio: 20,
    morde: m(0.14, 78, 0.42, 0.26, 0.75, 640, 0.2, [1.4, 2.4], { investe: false }), cai: [['carneBicho', 1], ['couro', 1]] },
  mae: { nome: 'Mãe-dos-Cânions', vida: 7.5, eq: 4.2, anda: 46, corre: 150, vista: 420, vistaNoite: 380, territorio: 900, grande: true, faro: true, raio: 84,
    morde: m(0.3, 140, 0.8, 0.6, 1.2, 480, 0.9, [1.6, 2.6], { investe: true, classe: 'clava', kg: 6, cauda: { dano: 0.2, alc: 210, prep: 0.55, bote: 0.25, rec: 0.9 } }),
    cai: [['carneBicho', 5], ['ovoMae', 1]], cartaz: ['A Mãe-dos-Cânions', 'Ela sente cheiro de sangue de longe.'], caiu: ['A Mãe-dos-Cânions caiu', 'Os corredores ficaram quietos.'] },
  enterradeira: { nome: 'Enterradeira', vida: 0.3, eq: 0.4, anda: 34, corre: 90, vista: 105, vistaNoite: 90, territorio: 300, enterra: true, raio: 12,
    morde: m(0.06, 82, 0.18, 0.16, 0.7, 420, 0.06, [2.2, 3.2], { veneno: 1 }), cai: [['carneBicho', 1]] },
  corticol: { nome: 'Cortiçol', vida: 0.15, eq: 0.2, anda: 34, corre: 300, vista: 200, vistaNoite: 120, territorio: 2000, voa: true, agua: true, raio: 8,
    morde: m(0.01, 30, 0.3, 0.2, 0.6, 100, 0.01, [3, 4]), cai: [['carneBicho', 1]] },
  besouro: { nome: 'Besouro-de-orvalho', vida: 0.12, eq: 0.2, anda: 22, corre: 34, vista: 60, vistaNoite: 60, territorio: 300, foge: true, orvalho: true, raio: 6,
    morde: m(0.01, 24, 0.3, 0.2, 0.6, 60, 0.01, [3, 4]), cai: [] },
  nadasal: { nome: 'Nada-sal', vida: 1.7, eq: 1.5, anda: 60, corre: 265, vista: 950, vistaNoite: 950, territorio: 1500, sob: true, raio: 28,
    morde: m(0.17, 96, 0.4, 0.3, 1.1, 460, 0.4, [1.6, 2.6]), cai: [['carneBicho', 3], ['couro', 1]] },
  pernalta: { nome: 'Pernalta-rosa', vida: 0.35, eq: 0.4, anda: 34, corre: 290, vista: 330, vistaNoite: 220, territorio: 1800, voa: true, raio: 12, larga: 'pluma',
    morde: m(0.03, 60, 0.3, 0.2, 0.6, 160, 0.05, [2, 3]), cai: [['pluma', 2]] },
  milhafre: { nome: 'Milhafre-de-fogo', vida: 0.4, eq: 0.4, anda: 40, corre: 340, vista: 240, vistaNoite: 160, territorio: 2600, voa: true, carniceiro: true, raio: 12,
    morde: m(0.05, 60, 0.3, 0.2, 0.6, 260, 0.08, [1.5, 2.5]), cai: [['pluma', 1]] },
  mastim: { nome: 'Mastim da Ferrugem', vida: 1.3, eq: 1.3, anda: 70, corre: 270, vista: 300, vistaNoite: 340, territorio: 900, neutro: true, raio: 22,
    morde: m(0.13, 82, 0.35, 0.22, 0.6, 460, 0.25, [1, 1.8]), cai: [['couro', 1]] },
  caranguejo: { nome: 'Caranguejo-de-casco', vida: 2.6, eq: 2.4, anda: 34, corre: 120, vista: 120, vistaNoite: 120, territorio: 500, finge: 'escondido', placas: true, raio: 38,
    morde: m(0.18, 100, 0.55, 0.25, 0.9, 260, 0.5, [1.4, 2.2], { classe: 'clava', kg: 3 }), cai: [['carneBicho', 2], ['sucata', 3]] },
  dorminhoco: { nome: 'Dorminhoco', vida: 0.4, eq: 0.5, anda: 20, corre: 60, vista: 0, vistaNoite: 0, territorio: 300, neutro: true, finge: 'dorme', raio: 12,
    morde: m(0.03, 50, 0.4, 0.2, 0.8, 160, 0.05, [2, 3]), cai: [['carneBicho', 2]] },
  vigia: { nome: 'Vigia', vida: 1.2, eq: 1, anda: 26, corre: 300, vista: 190, vistaNoite: 190, territorio: 2200, voa: true, estatua: true, raio: 16,
    morde: m(0.1, 90, 0.4, 0.2, 0.8, 200, 0.2, [1.6, 2.4]), cai: [['pluma', 1]] },
  casuar: { nome: 'Casuar', vida: 1.4, eq: 1.3, anda: 62, corre: 280, vista: 260, vistaNoite: 180, territorio: 700, raio: 18,
    morde: m(0.16, 86, 0.36, 0.22, 0.7, 520, 0.4, [1.1, 1.9]), cai: [['carneBicho', 2], ['pluma', 1]] },
  capivara: { nome: 'Capivara', vida: 0.9, eq: 1, anda: 40, corre: 200, vista: 170, vistaNoite: 120, territorio: 900, foge: true, junto: true, raio: 20,
    morde: m(0.05, 60, 0.3, 0.2, 0.6, 200, 0.1, [2, 3]), cai: [['carneBicho', 2], ['couro', 1]] },
  onca: { nome: 'Onça', vida: 2.1, eq: 1.7, anda: 66, corre: 290, vista: 480, vistaNoite: 560, territorio: 1300, noturno: true, raio: 26,
    morde: m(0.22, 88, 0.45, 0.28, 0.8, 620, 0.4, [1.4, 2.2]), cai: [['carneBicho', 2], ['couro', 2]] },
  // 29/12/2026: os três grandes (solo.js): um de cada, e não voltam. A fama deles está em UNICOS
  avo: { nome: 'A Avó', vida: 7, eq: 3.6, anda: 60, corre: 262, vista: 420, vistaNoite: 520, territorio: 1700, grande: true, raio: 44,
    morde: m(0.24, 118, 0.5, 0.26, 0.8, 640, 0.55, [1.1, 1.9]), cai: [['carneBicho', 4], ['couro', 2]], cartaz: ['A Avó', 'Ela viu o deserto crescer.'], caiu: ['A Avó caiu', 'Nenhuma hiena uivou esta noite.'] },
  nevoa: { nome: 'Olho-de-Névoa', vida: 5.4, eq: 2.6, anda: 62, corre: 300, vista: 460, vistaNoite: 600, territorio: 1700, grande: true, raio: 40,
    morde: m(0.27, 112, 0.42, 0.28, 0.85, 760, 0.45, [1.2, 2]), cai: [['carneBicho', 3], ['couro', 2]], cartaz: ['Olho-de-Névoa', 'Ela já estava olhando você.'], caiu: ['Olho-de-Névoa caiu', 'O mato voltou a fazer barulho.'] },
  cinzento: { nome: 'O Cinzento', vida: 8, eq: 4.4, anda: 50, corre: 236, vista: 380, vistaNoite: 380, territorio: 1500, grande: true, raio: 52,
    morde: m(0.29, 122, 0.7, 0.75, 1.15, 640, 0.9, [1.6, 2.6], { investe: true, classe: 'clava', kg: 6 }), cai: [['carneBicho', 5], ['couro', 2]], cartaz: ['O Cinzento', 'O chão esquenta antes dele chegar.'], caiu: ['O Cinzento caiu', 'A brasa demorou a noite toda para apagar.'] },
};
// tamanho do passo de cada um (andar, correr) em pixels por quadro
export const PASSOS_NOVOS = { cabra: [4.4, 15], quebraossos: [3.4, 12], orelhapreta: [4.4, 15.3], mastim: [4.6, 15.8], caranguejo: [3.4, 6], corticol: [1.6, 8], milhafre: [2.4, 10], pernalta: [4.6, 12], vigia: [4.6, 12],
  enterradeira: [3, 6], besouro: [1.4, 2.4], nadasal: [5, 12], dorminhoco: [2.2, 5], casuar: [5.4, 15], capivara: [3.6, 11], onca: [5.2, 17], mae: [8.4, 18] };

// ---------- onde moram: [bicho, x, y, quantos, à toa?] ----------
let sm = 8191;
const rnd = () => ((sm = (sm * 48271) % 2147483647) / 2147483647);
// v73: sorteado na planta de sempre e levado com a região (o save guarda os bichos pela ordem; os do mapa novo vêm depois de todos: gruposDeLonge)
export function gruposNovos() {
  const l = [], p = (b, x, y, n = 1) => l.push([b, Math.round(x), Math.round(y), n]);
  const em = (id, b, vezes, n, k = 0.85) => { const R = PLANTA.find(r => r.id === id); for (let i = 0; i < vezes; i++) { const a = (i + rnd() * 0.7) / vezes * 6.283, d = Math.sqrt(0.12 + rnd() * 0.88) * k; p(b, R.x + Math.cos(a) * R.rx * d, R.y + Math.sin(a) * R.ry * d, n); } };
  p('mae', N.ninho.x + 60, N.ninho.y + 330);
  em('canions', 'cabra', 5, 4); em('canions', 'orelhapreta', 4, 1); em('canions', 'quebraossos', 3, 1); em('canions', 'enterradeira', 4, 1);
  em('cinzas', 'milhafre', 4, 2); em('cinzas', 'hiena', 2, 3); em('cinzas', 'fucador', 2, 2);
  p('mastim', N.forte.x - 260, N.forte.y + 260, 1); p('mastim', N.forte.x + 260, N.forte.y + 280, 1); p('mastim', N.forja.x - 300, N.forja.y + 320, 2);
  em('baia', 'caranguejo', 6, 1); em('baia', 'dorminhoco', 5, 1); em('baia', 'raposa', 3, 2);
  em('tempestade', 'vigia', 6, 1); em('tempestade', 'enterradeira', 3, 1);
  em('verde', 'capivara', 4, 4, 0.7); em('verde', 'casuar', 4, 1); em('verde', 'onca', 2, 1); p('capivara', LAGO.x + LAGO.rx * 1.25, LAGO.y + 260, 4);
  em('dunas', 'enterradeira', 5, 1); em('dunas', 'besouro', 5, 3); em('dunas', 'couraca', 2, 1);
  for (const [x, y] of [[43800, 6200], [47200, 12800], [51500, 11200]]) p('nadasal', x, y);
  for (const [x, y] of [[45800, 7200], [50600, 14600]]) p('pernalta', x, y, 5);
  // o deserto aberto: o cortiçol perto das paradas com água, a enterradeira na beira do caminho, hienas nas estradas de bicho
  PARADAS0.forEach(([x, y], i) => { if (i % 2 === 0) p('corticol', x + 1500 * (i % 4 ? 1 : -1), y + 900, 5); });
  for (const e of ESTRADAS0) {
    if (e.tipo === 'bichos') for (let i = 6; i < e.pts.length - 4; i += 9) { const [x, y] = e.pts[i]; if (!naPlanta('canions', x, y, 1)) p(i % 2 ? 'hiena' : 'fucador', x + (i % 4 ? 420 : -420), y + 260, i % 2 ? 4 : 2); }
    else if (e.tipo === 'sol') for (let i = 8; i < e.pts.length - 4; i += 12) p('enterradeira', e.pts[i][0] + 70, e.pts[i][1] + 40);
    else if (e.tipo === 'calma') for (let i = 9; i < e.pts.length - 6; i += 16) p('raposa', e.pts[i][0] + 700, e.pts[i][1] - 300, 2);
  }
  return l.map(([b, x, y, n]) => [b, ...leva(x, y), n]);
}
export function gruposDeLonge() {
  const l = [], p = (b, x, y, n = 1) => l.push([b, Math.round(x), Math.round(y), n]);
  PARADAS.slice(PARADAS0.length).forEach(([x, y], i) => { if (i % 2 === 0) p('corticol', x + 1500 * (i % 4 ? 1 : -1), y + 900, 5); });
  for (const e of ESTRADAS_NOVAS.slice(ESTRADAS0.length + 1)) for (let i = 12; i < e.pts.length - 6; i += 24) if (e.tipo === 'calma') p(i % 48 ? 'raposa' : 'fucador', e.pts[i][0] + 700, e.pts[i][1] - 500, 2);
  // a beirada do Verde: capivara e casuar também saem para o capim seco
  for (const [b, a, k, n] of [['capivara', -0.4, 1.12, 3], ['casuar', -1.3, 1.25, 1], ['capivara', -2.1, 1.1, 3], ['casuar', 0.6, 1.3, 1]]) p(b, REG.verde.x + Math.cos(a) * REG.verde.rx * k, REG.verde.y + Math.sin(a) * REG.verde.ry * k, n);
  // o grande deserto do meio: pouca coisa, e longe uma da outra
  for (const [b, x, y, n] of [['hiena', 78000, 30000, 4], ['enterradeira', 92000, 60000, 1], ['besouro', 101000, 38000, 3], ['orelhapreta', 116000, 31000, 1], ['enterradeira', 124000, 52000, 1], ['hiena', 131000, 68000, 4], ['dorminhoco', 88000, 74000, 1], ['besouro', 113000, 74000, 3], ['milhafre', 107000, 56000, 2]]) p(b, x, y, n);
  return l;
}

// ---------- o jeito de cada um ----------
// devolve true quando já decidiu tudo (o resto de passoFera não roda)
export function jeito(f, T, dt, C) {
  const { eu, amigos, dist, anda, entre, R, som, naTela, noite, hora, carcacaPerto, aguaPerto } = C;
  const parado = () => { f.vx *= Math.pow(0.002, dt); f.vy *= Math.pow(0.002, dt); };
  if (T.voa) {
    if (f.ia === 'voa') {
      const V = f.voo, dx = V.x - f.x, dy = V.y - f.y, d = Math.hypot(dx, dy); V.t += dt;
      const chega = d < 170; f.alto = Math.max(0, Math.min(170, (f.alto || 0) + (chega ? -130 : 190) * dt));
      if (chega && f.alto <= 0) { f.ia = 'ronda'; f.alto = 0; f.casa = { x: f.x, y: f.y }; f.voo = null; f.vx = f.vy = 0; f.espera = entre(3, 7); return true; }
      const v = chega ? Math.max(40, d) : T.corre; if (d > 6) anda(f, dx / d * v, dy / d * v * 0.78, dt); else parado();
      f.x += f.vx * dt; f.y += f.vy * dt; f.phVoa = (f.phVoa || 0) + dt * (chega ? 13 : 10); return true;
    }
    const levanta = (x, y) => { f.voo = { x, y, t: 0 }; f.ia = 'voa'; f.alto = 1; f.estado = 'livre'; f.acao = null; if (naTela(f)) som.em(f.x).revoada(); };
    f.casa0 = f.casa0 || { ...f.casa };
    const lim = T.vista * (noite ? 0.8 : 1), perto = [eu, ...amigos()].find(o => !o.caido && dist(f, o) < (o === eu && eu.agachado ? lim * 0.4 : o === eu && eu.correndo ? lim * 1.5 : lim));
    if (perto || f.vida < f.vidaV) {
      const de = perto || eu, a = Math.atan2(f.y - de.y, f.x - de.x) + entre(-0.6, 0.6), A = T.agua && aguaPerto(f);
      let x = f.x + Math.cos(a) * entre(900, 1500), y = f.y + Math.sin(a) * entre(700, 1100);
      if (A) { x = A.x + (f.lado || 1) * entre(90, 260); y = A.y + entre(120, 240); if (dist(de, A) < 700) { x = f.casa0.x + entre(-300, 300); y = f.casa0.y + entre(-200, 200); } }   // o cortiçol vai para a água: seguir o bando leva até ela
      else if (Math.hypot(x - f.casa0.x, y - f.casa0.y) > T.territorio) { x = f.casa0.x + entre(-400, 400); y = f.casa0.y + entre(-300, 300); }
      if (T.larga && perto && R() < 0.1) C.larga(T.larga, f.x, f.y);
      const bando = C.feras.filter(o => o === f || f.bando !== undefined && o.bando === f.bando && !o.caido && o.ia !== 'voa');
      bando.forEach((o, i) => { o.casa0 = o.casa0 || { ...o.casa }; o.voo = { x: x + (i % 3) * 70 - 70, y: y + (i >> 1) * 46, t: 0 }; o.ia = 'voa'; o.alto = 1; o.estado = 'livre'; o.acao = null; });
      if (naTela(f)) som.em(f.x).revoada();
      f.vidaV = f.vida; return true;
    }
    f.vidaV = f.vida;
    if (T.carniceiro && !f.come) { const c = carcacaPerto(f); if (c && Math.hypot(c.x - f.x, c.y - f.y) > 500) { levanta(c.x + 60, c.y + 20); return true; } }
    if (T.estatua) { parado(); f.anda = false; return true; }   // o Vigia não se mexe: de longe, na poeira, parece alguém esperando
    return false;
  }
  if (T.enterra || T.finge) {
    if (f.ia === 'luta' || f.ia === 'volta' || f.vida < 0.999 && T.neutro) { f.some = false; return false; }
    f.some = true; f.vx = f.vy = 0; f.anda = false;
    if (T.neutro) return true;
    const quem = [eu, ...amigos()].find(o => !o.caido && dist(f, o) < T.vista * (o === eu && eu.agachado ? 0.45 : 1));
    if (quem && !(eu.furtivo > 0)) { f.ia = 'luta'; f.some = false; f.cd = T.enterra ? 0 : 0.5; if (naTela(f)) som.em(f.x).rosna(!!T.placas); return false; }
    return true;
  }
  if (T.sob) {   // nada debaixo do sal e sente o passo: quem corre chama, quem anda devagar passa
    const ouve = o => !o.caido && o.correndo && dist(f, o) < T.vista && !(eu.furtivo > 0), alvo = [eu, ...amigos()].find(ouve);
    if (alvo) { f.ouviu = 3.5; f.alvoS = alvo; } else f.ouviu = Math.max(0, (f.ouviu || 0) - dt);
    if (f.ouviu > 0 && f.alvoS && !f.alvoS.caido || f.vida < 0.999 && G_perto(f, eu, dist)) {
      const o = f.alvoS && !f.alvoS.caido ? f.alvoS : eu, d = dist(f, o); f.ia = 'luta'; f.some = d > 150 || f.cd > 0;
      return false;
    }
    f.some = true; if (f.ia === 'luta') f.ia = 'volta'; return false;
  }
  if (T.orvalho && hora >= 5 && hora < 8) { f.bebe = true; parado(); f.anda = false; return true; }
  f.bebe = false;
  return false;
}
const G_perto = (f, eu, dist) => dist(f, eu) < 500;
export function quadroNovo(p, T) {   // o quadro quando não está nem brigando nem levando golpe
  if (p.ia === 'voa') return 'voa' + (1 + Math.floor(p.phVoa || 0) % 8);
  if (p.bebe) return 'bebe';
  if (p.some) return T.enterra ? 'enterrada' : T.sob ? 'sob' + (1 + Math.floor((p.ph || 0) / 2) % 4) : T.finge;
  return null;
}
