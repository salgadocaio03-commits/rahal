// Rahal, mini jogo: efeitos sonoros da Mina Funda, do Farol Tombado, dos itens novos e da Torre. Tudo feito na hora, sem arquivo de áudio.
// AINDA NÃO LIGADO NO JOGO. Como ligar: docs/design/2026-12-23-efeitos-sonoros.md.
//   efeitos.nome(...)       toca uma vez, do lado da tela que o som.js estiver usando (som.em(x))
//   continuo.nome(v, pan)   som que dura: chamar a cada quadro com a força de 0 a 1. Em 0 ele some e, uns segundos depois, é desmontado
let k = null;
const rnd = (a, b) => a + Math.random() * (b - a), um = l => l[Math.random() * l.length | 0], chance = p => Math.random() < p;
export function ligaEfeitos(pecas) { k = pecas; }

// ---------- peças ----------
const BUF = {};
function guarda(nome, dur, faz) {   // um som calculado uma vez só e guardado
  if (BUF[nome]) return BUF[nome];
  const sr = k.AC.sampleRate, b = k.AC.createBuffer(1, Math.floor(sr * dur), sr); faz(b.getChannelData(0), sr); return (BUF[nome] = b);
}
// uma porção de pedras caindo: muitas no começo, poucas no fim. cada uma é um estalo com corpo
const PEDRAS = { poucas: [1.3, 12, 1.6, 1300], muitas: [5.5, 170, 1.9, 750], grao: [3, 260, 1.3, 3400] };
const pedras = nome => guarda(nome, PEDRAS[nome][0], (d, sr) => {
  const [dur, n, cai, meio] = PEDRAS[nome];
  for (let i = 0; i < n; i++) {
    const t0 = Math.pow(Math.random(), cai) * (dur - 0.15) * sr | 0, f = meio * Math.pow(2, rnd(-1.1, 1.1)), f2 = f * rnd(1.5, 2.3), a = Math.pow(Math.random(), 2) * 0.8 + 0.12, len = Math.min(sr * rnd(0.02, 0.07) * Math.sqrt(900 / f + 0.3) | 0, d.length - t0);
    for (let j = 0; j < len; j++) { const e = Math.exp(-6 * j / len) * a; d[t0 + j] += e * (0.5 * Math.sin(6.283 * f * j / sr) + 0.3 * Math.sin(6.283 * f2 * j / sr) + 0.35 * (Math.random() * 2 - 1)); }
  }
  let p = 0; for (const x of d) p = Math.max(p, Math.abs(x)); for (let i = 0; i < d.length; i++) d[i] /= p;
});
// ruído grave comprido que dá a volta sem degrau (para vento e desabamento)
const grave = () => guarda('grave', 7, (d, sr) => {
  const n = d.length, m = sr | 0, x = new Float32Array(n + m); let u = 0;
  for (let i = 0; i < x.length; i++) { u = (u + 0.02 * (Math.random() * 2 - 1)) / 1.02; x[i] = u * 3.5; }
  for (let i = 0; i < n; i++) d[i] = i < m ? x[i] * Math.sqrt(i / m) + x[n + i] * Math.sqrt(1 - i / m) : x[i];
});
const saida = pan => { if (!pan) return k.busEf; const p = k.AC.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, pan)); p.connect(k.busEf); return p; };
const tom = o => k.onda({ pan: k.lado(), ...o, dest: k.busEf });
function fonte(b, volta = false) { const s = k.AC.createBufferSource(); s.buffer = b; s.loop = volta; return s; }
function filtro(tipo, f, q = 0.7) { const x = k.AC.createBiquadFilter(); x.type = tipo; x.frequency.value = f; x.Q.value = q; return x; }
function ganho(v = 0) { const g = k.AC.createGain(); g.gain.value = v; return g; }
// ar em movimento, do tamanho que precisar. f2 = para onde o filtro escorrega
function ar({ dur = 0.2, f = 1000, f2 = 0, q = 1, tipo = 'bandpass', vol = 0.1, ataque = 0.005, quando = 0, fundo = false, pan = k.lado() }) {
  const t = k.AC.currentTime + quando, s = fonte(fundo ? grave() : k.ruido, true), b = filtro(tipo, f, q), g = ganho();
  b.frequency.setValueAtTime(f, t); if (f2) b.frequency.exponentialRampToValueAtTime(f2, t + dur);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + ataque); g.gain.setTargetAtTime(0, t + ataque, Math.max(0.004, (dur - ataque) / 4.5));
  s.connect(b).connect(g).connect(saida(pan)); s.start(t, Math.random() * (s.buffer.duration - 0.1)); s.stop(t + dur + 0.05);
}
// corpo que leva pancada: cada modo é [frequência, força, segundos]
const bate = (modos, vol, quando = 0) => { const d = rnd(0.97, 1.03); for (const [f, a, s] of modos) tom({ f: f * d, f2: f * d * 0.985, dur: s, vol: vol * a, ataque: 0.0015, quando }); };
const TABUA = [[148, 1, 0.13], [310, 0.5, 0.08], [655, 0.22, 0.05]], ESCOTILHA = [[164, 1, 0.5], [271, 0.7, 0.42], [452, 0.45, 0.3], [811, 0.25, 0.2], [1490, 0.12, 0.12]], CHAPA = [[74, 1, 0.8], [131, 0.6, 0.7], [208, 0.4, 0.55], [377, 0.22, 0.35]];
// coisa que range: gruda e solta muitas vezes por segundo (de, ate) e a caixa em volta responde (res)
function range({ dur = 0.8, de = 30, ate = 45, vol = 0.05, res = [420, 900, 1700], q = 14, quando = 0, pan = k.lado() }) {
  const t = k.AC.currentTime + quando, o = k.AC.createOscillator(), g = ganho(), n = 14, c = new Float32Array(n), e = new Float32Array(n);
  o.type = 'sawtooth';
  for (let i = 0; i < n; i++) { const p = i / (n - 1); c[i] = (de + (ate - de) * p) * rnd(0.72, 1.32); e[i] = Math.sin(Math.PI * Math.pow(p, 0.8)) * rnd(0.45, 1) * vol; }
  e[0] = e[n - 1] = 0; o.frequency.setValueCurveAtTime(c, t, dur); g.gain.setValueCurveAtTime(e, t, dur);
  for (const f of res) { const b = filtro('bandpass', f * rnd(0.95, 1.05), q); o.connect(b); b.connect(g); }
  g.connect(saida(pan)); o.start(t); o.stop(t + dur + 0.03);
}
function cai(nome, vol, { quando = 0, corte = 9000, veloc = 1, dur = 0, pan = k.lado(), comeco = 0 } = {}) {
  const t = k.AC.currentTime + quando, s = fonte(pedras(nome)), b = filtro('lowpass', corte), g = ganho(vol); s.playbackRate.value = veloc * rnd(0.92, 1.08);
  if (dur) { g.gain.setValueAtTime(vol, t + dur * 0.6); g.gain.linearRampToValueAtTime(0, t + dur); }
  s.connect(b).connect(g).connect(saida(pan)); s.start(t, comeco); if (dur) s.stop(t + dur + 0.02);
}
// elos de corrente batendo uns nos outros
const elos = (n, janela, vol, quando = 0, f = 2300) => { for (let i = 0; i < n; i++) { const q = quando + janela * (i + Math.random()) / n, x = f * rnd(0.75, 1.35), v = vol * rnd(0.4, 1); tom({ f: x, dur: 0.07, vol: v, ataque: 0.001, quando: q }); tom({ f: x * 1.53, dur: 0.045, vol: v * 0.6, ataque: 0.001, quando: q }); } };
const corpo = (peso, quando = 0) => { tom({ f: 118 - peso * 38, f2: 44, dur: 0.13 + peso * 0.1, vol: 0.34 + peso * 0.2, quando }); ar({ dur: 0.11, f: 800 - peso * 300, tipo: 'lowpass', vol: 0.3, fundo: true, quando }); };
const clique = (f, vol, quando = 0) => { ar({ dur: 0.018, f, q: 2.5, vol, ataque: 0.001, quando }); tom({ f: f * 0.62, dur: 0.03, vol: vol * 0.4, ataque: 0.001, quando }); };
const gole = quando => { tom({ f: rnd(230, 280), f2: rnd(130, 160), dur: 0.1, vol: 0.11, quando }); ar({ dur: 0.08, f: 600, tipo: 'lowpass', vol: 0.05, quando: quando + 0.02 }); };
const agua = (vol, quando = 0, dur = 0.5) => { for (let i = 0; i < 6; i++) { const f = rnd(260, 620); tom({ f, f2: f * rnd(1.3, 1.8), dur: rnd(0.05, 0.12), vol: vol * rnd(0.3, 0.8), quando: quando + Math.random() * dur }); } ar({ dur, f: 500, f2: 900, q: 1.2, vol: vol * 0.45, ataque: dur * 0.35, quando }); };

export const efeitos = {
  // ===== Mina Funda e Farol Tombado =====
  // tábua velha e solta: o oco do vão embaixo, e às vezes ela se queixa
  passoMadeiraVelha: (correndo = false, perto = 1) => {
    const v = (correndo ? 1.35 : 1) * perto; bate(TABUA, 0.17 * v); ar({ dur: 0.05, f: rnd(700, 950), q: 2, vol: 0.07 * v });
    if (chance(0.4)) tom({ f: rnd(205, 235), dur: 0.05, vol: 0.05 * v, quando: 0.07 });                    // a ponta que bate de volta
    if (chance(0.3)) range({ dur: rnd(0.25, 0.45), de: 34, ate: 52, vol: 0.05 * v, quando: 0.04 });
  },
  degrau: (perto = 1) => { bate([[205, 1, 0.1], [430, 0.5, 0.07], [910, 0.2, 0.04]], 0.15 * perto); if (chance(0.45)) range({ dur: 0.3, de: 50, ate: 70, vol: 0.04 * perto, res: [600, 1250, 2300], quando: 0.05 }); },
  // sal maciço de dentro da mina: duro como pedra, com um esfarelar claro por cima
  passoSalDuro: (correndo = false, perto = 1) => {
    const v = (correndo ? 1.35 : 1) * perto; ar({ dur: 0.03, f: rnd(2400, 3000), q: 1.4, vol: 0.12 * v }); tom({ f: 185, f2: 105, dur: 0.05, vol: 0.09 * v });
    cai('grao', 0.05 * v, { dur: correndo ? 0.14 : 0.2, quando: 0.012, comeco: rnd(0, 0.5) });
  },
  // gota na poça: o "plim" sobe; fundo (0 a 1) = quanto mais embaixo, mais grave e com mais volta
  gota: (v = 1, fundo = 0.5) => {
    const f = rnd(900, 1300) * (1 - 0.45 * fundo); tom({ f: f * 0.72, f2: f, dur: 0.05, vol: 0.09 * v }); tom({ f, f2: f * 1.12, dur: 0.16, vol: 0.07 * v, quando: 0.03 });
    for (let i = 1; i <= 2 + fundo * 2; i++) tom({ f: f * 1.06, dur: 0.12, vol: 0.022 * v * Math.pow(0.55, i - 1) * (0.5 + fundo), quando: 0.03 + i * (0.13 + 0.09 * fundo), pan: rnd(-0.7, 0.7) });
  },
  // aviso: um punhado de pedra escorre do teto
  pedraSolta: (v = 1) => { cai('poucas', 0.2 * v, { corte: 5000 }); cai('grao', 0.03 * v, { dur: 1.1, quando: 0.1 }); if (v > 0.8) tom({ f: 105, f2: 60, dur: 0.12, vol: 0.2 * v, quando: 0.22 }); },
  // a escora de madeira que não aguenta mais: geme e dá um estalo
  escoraEstala: (v = 1) => { range({ dur: 1.2, de: 16, ate: 40, vol: 0.13 * v, res: [240, 520, 1150], q: 9 }); ar({ dur: 0.05, f: 2100, q: 0.8, vol: 0.26 * v, ataque: 0.001, quando: 1.08 }); bate(TABUA, 0.22 * v, 1.08); ar({ dur: 0.03, f: 3000, q: 1, vol: 0.11 * v, ataque: 0.001, quando: 1.2 }); },
  // o desabamento inteiro, uns 7 s: a madeira parte, o teto vem, os blocos batem e a poeira assenta
  desabamento: (v = 1) => {
    ar({ dur: 0.06, f: 1700, q: 0.7, vol: 0.4 * v, ataque: 0.001 }); bate(TABUA, 0.35 * v); range({ dur: 0.5, de: 45, ate: 20, vol: 0.12 * v, res: [260, 560, 1200], q: 8 });
    const t = k.AC.currentTime, s = fonte(grave(), true), b = filtro('lowpass', 130), g = ganho();
    b.frequency.setValueAtTime(130, t); b.frequency.linearRampToValueAtTime(520, t + 0.9); b.frequency.exponentialRampToValueAtTime(90, t + 5);
    const c = new Float32Array(26); for (let i = 1; i < 25; i++) c[i] = (i < 5 ? i / 5 : Math.pow(1 - (i - 5) / 21, 1.6)) * rnd(0.6, 1) * 0.95 * v;   // o ronco vem em ondas
    g.gain.setValueCurveAtTime(c, t + 0.15, 5.4); s.connect(b).connect(g).connect(saida(k.lado())); s.start(t); s.stop(t + 5.7);
    cai('muitas', 0.34 * v, { quando: 0.2, corte: 4200 }); cai('muitas', 0.2 * v, { quando: 0.45, corte: 1500, veloc: 0.6, pan: rnd(-0.5, 0.5) });
    for (const [q, p] of [[0.5, 1], [0.95, 0.8], [1.25, 0.95], [1.9, 0.75], [2.7, 0.5]]) { const d = q + rnd(-0.1, 0.1); tom({ f: rnd(68, 90), f2: 32, dur: 0.34, vol: 0.32 * p * v, quando: d }); ar({ dur: 0.16, f: 420, tipo: 'lowpass', vol: 0.3 * p * v, fundo: true, quando: d }); }
    ar({ dur: 5, f: 2600, f2: 900, q: 0.5, vol: 0.045 * v, ataque: 1.6, quando: 1.2 }); cai('poucas', 0.07 * v, { quando: 5.3, corte: 3500 });
  },
  // vagonete: o andar é continuo.vagonete(velocidade); estes são o fim da linha e o freio
  vagoneteBate: (v = 1) => { bate(CHAPA, 0.22 * v); k.metal({ f: 310, dur: 0.9, vol: 0.08 * v, brilho: 0.6, pan: k.lado(), dest: k.busEf }); ar({ dur: 0.1, f: 1200, q: 0.7, vol: 0.2 * v }); cai('poucas', 0.12 * v, { quando: 0.06, corte: 3500 }); bate(CHAPA, 0.1 * v, 0.24); },
  vagoneteFreia: (v = 1) => { range({ dur: 1.1, de: 480, ate: 330, vol: 0.1 * v, res: [1450, 2300, 3400], q: 10 }); ar({ dur: 1.1, f: 2600, f2: 1500, q: 2, vol: 0.05 * v, ataque: 0.15 }); bate(CHAPA, 0.1 * v, 1.05); },
  // lamparina: risca, pega, a chama enche o vidro
  lamparinaAcende: () => { for (const q of [0, 0.24]) { ar({ dur: 0.09, f: 3600, f2: 5200, q: 1.3, vol: 0.085, ataque: 0.015, quando: q }); clique(2600, 0.05, q + 0.05); } ar({ dur: 0.55, f: 320, f2: 760, q: 0.9, vol: 0.2, ataque: 0.13, quando: 0.42 }); ar({ dur: 0.9, f: 900, q: 0.8, vol: 0.022, ataque: 0.3, quando: 0.6 }); tom({ f: 2350, dur: 0.16, vol: 0.018, quando: 1.02 }); tom({ f: 3720, dur: 0.1, vol: 0.01, quando: 1.02 }); },
  lamparinaFalha: () => { for (const q of [0, 0.26, 0.6]) { ar({ dur: 0.09, f: 3600, f2: 5200, q: 1.3, vol: 0.08, ataque: 0.015, quando: q }); clique(2600, 0.05, q + 0.05); } ar({ dur: 0.18, f: 420, f2: 260, vol: 0.06, ataque: 0.03, quando: 0.72 }); },
  lamparinaApaga: () => { ar({ dur: 0.28, f: 620, f2: 220, q: 0.8, vol: 0.2, ataque: 0.02 }); ar({ dur: 0.5, f: 3800, f2: 2400, q: 1, vol: 0.014, ataque: 0.06, quando: 0.12 }); },
  // a do farol é grande: a tampa de ferro, a labareda, e o vidro grosso que esquenta e tine
  farolAcende: () => { range({ dur: 0.7, de: 60, ate: 95, vol: 0.05, res: [700, 1500, 2600] }); bate(ESCOTILHA, 0.08, 0.66); ar({ dur: 0.1, f: 3400, f2: 5000, q: 1.2, vol: 0.09, ataque: 0.015, quando: 1 }); ar({ dur: 1.5, f: 170, f2: 520, q: 0.7, vol: 0.4, ataque: 0.32, quando: 1.15, fundo: true }); ar({ dur: 1.3, f: 500, f2: 900, q: 0.8, vol: 0.1, ataque: 0.3, quando: 1.15 }); for (const [q, f] of [[2.1, 1480], [2.55, 1990], [2.75, 1720]]) tom({ f, dur: 0.7, vol: 0.022, quando: q }); },
  // o casco do farol, de lado, cedendo: chapa grande que geme devagar e responde lá longe
  cascoRange: (v = 1) => {
    const d = rnd(1.8, 2.8), sobe = chance(0.5); range({ dur: d, de: sobe ? 13 : 30, ate: sobe ? 30 : 12, vol: 0.24 * v, res: [141, 243, 431, 780, 1340], q: 13 });
    const f = rnd(98, 122); tom({ f, f2: f * (sobe ? 1.22 : 0.82), dur: d * 0.9, vol: 0.075 * v, tipo: 'triangle', ataque: d * 0.4, quando: 0.15 }); if (chance(0.5)) bate(CHAPA, 0.09 * v, d * rnd(0.7, 0.95)); else cai('grao', 0.02 * v, { quando: d * 0.6, dur: 0.6 });
  },
  // Nada-sal passando por baixo do chão: o sal cede por cima dele, de um lado para o outro (de, para: -1 a 1)
  nadaSal: (v = 1, de = -0.7, para = 0.7) => { for (let i = 0; i < 5; i++) cai('grao', 0.06 * v * Math.sin(Math.PI * (i + 0.7) / 5.4), { quando: i * 0.3, dur: 0.5, comeco: rnd(0, 0.6), pan: de + (para - de) * i / 4 }); ar({ dur: 1.7, f: 110, f2: 190, tipo: 'lowpass', vol: 0.36 * v, ataque: 0.7, fundo: true, pan: (de + para) / 2 }); },

  // ===== Itens novos: armas =====
  // peso de 0 a 1 como no pesoDe(). chapa = o alvo tem armadura
  fundaGira: (dur = 0.7) => { const n = Math.max(2, Math.round(dur / 0.17)); for (let i = 0; i < n; i++) ar({ dur: 0.16, f: 380 + i * 60, f2: 720 + i * 90, q: 2.6, vol: 0.1 + 0.018 * i, ataque: 0.08, quando: i * dur / n }); },
  fundaSolta: () => { ar({ dur: 0.03, f: 2500, q: 1, vol: 0.18, ataque: 0.001 }); range({ dur: 0.07, de: 160, ate: 90, vol: 0.05, res: [700, 1500] }); ar({ dur: 0.3, f: 1900, f2: 800, q: 3, vol: 0.07, ataque: 0.04, quando: 0.01 }); },
  // a pedra que bate longe e faz o guarda olhar. em: areia, pedra, madeira, metal, corpo
  pedraBate: (em = 'pedra', v = 1) => {
    if (em === 'areia') { ar({ dur: 0.09, f: 300, tipo: 'lowpass', vol: 0.3 * v, fundo: true }); cai('grao', 0.05 * v, { dur: 0.25 }); return; }
    if (em === 'corpo') { corpo(0.12); ar({ dur: 0.02, f: 2400, vol: 0.12 * v, ataque: 0.001 }); return; }
    if (em === 'metal') k.metal({ f: rnd(620, 760), dur: 0.7, vol: 0.09 * v, brilho: 0.8, pan: k.lado(), dest: k.busEf }); else if (em === 'madeira') bate(TABUA, 0.26 * v);
    for (const [q, p] of [[0, 1], [0.17, 0.45], [0.28, 0.25], [0.35, 0.13]]) { ar({ dur: 0.025, f: rnd(1700, 2300), q: 1.8, vol: 0.2 * p * v, ataque: 0.001, quando: q }); tom({ f: rnd(620, 760), dur: 0.04, vol: 0.08 * p * v, quando: q }); }
  },
  correnteGolpe: (peso = 0.55) => { ar({ dur: 0.34, f: 420, f2: 1500, q: 1.5, vol: 0.13 + 0.04 * peso, ataque: 0.17 }); elos(9, 0.3, 0.035, 0.03, 2500); },
  correnteAcerta: (peso = 0.55, chapa = false) => { corpo(peso * 0.8); ar({ dur: 0.015, f: 3400, tipo: 'highpass', vol: 0.2, ataque: 0.001 }); elos(8, 0.12, chapa ? 0.09 : 0.055, 0, 1900); if (chapa) bate(ESCOTILHA, 0.1); elos(4, 0.25, 0.022, 0.16); },
  // passa por cima do bloqueio: bate na guarda, dobra e pega assim mesmo
  correnteEnrosca: () => { bate(ESCOTILHA, 0.09); elos(7, 0.1, 0.08, 0, 1800); ar({ dur: 0.12, f: 900, f2: 1900, q: 1.6, vol: 0.09, ataque: 0.05, quando: 0.05 }); corpo(0.35, 0.13); elos(6, 0.22, 0.03, 0.16); },
  // golpe forte que arranca a arma da mão: estica, solta, a arma cai longe
  correnteDesarma: () => { elos(8, 0.1, 0.08, 0, 1900); range({ dur: 0.2, de: 120, ate: 260, vol: 0.06, res: [1300, 2400, 3300], quando: 0.06 }); ar({ dur: 0.3, f: 800, f2: 2000, q: 2, vol: 0.09, ataque: 0.12, quando: 0.22 }); for (const [q, p] of [[0.62, 1], [0.76, 0.5], [0.85, 0.25]]) k.metal({ f: rnd(880, 1000), dur: 0.5 * p + 0.1, vol: 0.09 * p, brilho: 0.8, quando: q, pan: k.lado(), dest: k.busEf }); },
  correnteMexe: (v = 1) => elos(3 + Math.random() * 3 | 0, 0.16, 0.022 * v, 0, 2100),
  soqueiraAcerta: (chapa = false) => { ar({ dur: 0.014, f: 2600, vol: 0.24, ataque: 0.001 }); if (chapa) { k.metal({ f: 820, dur: 0.25, vol: 0.07, brilho: 0.4, pan: k.lado(), dest: k.busEf }); tom({ f: 140, f2: 80, dur: 0.07, vol: 0.18 }); } else { corpo(0.22); bate([[520, 1, 0.04], [980, 0.5, 0.03]], 0.09); } },
  // escudo de escotilha: ferro grosso, redondo. com = corte, pancada ou flecha
  escudoBloqueia: (peso = 0.4, com = 'corte') => {
    if (com === 'flecha') { bate(ESCOTILHA, 0.15); ar({ dur: 0.012, f: 3200, vol: 0.24, ataque: 0.001 }); range({ dur: 0.35, de: 95, ate: 60, vol: 0.045, res: [900, 1700], quando: 0.02 }); return; }
    bate(ESCOTILHA, 0.13 + 0.13 * peso); tom({ f: 92, f2: 48, dur: 0.16 + 0.08 * peso, vol: 0.18 + 0.24 * peso }); ar({ dur: 0.05, f: com === 'corte' ? 2600 : 800, q: 0.8, vol: 0.18, ataque: 0.001 });
    if (com === 'corte') { k.metal({ f: rnd(1050, 1250), dur: 0.35, vol: 0.075, brilho: 1, pan: k.lado(), dest: k.busEf }); ar({ dur: 0.18, f: 4200, f2: 2600, q: 2.2, vol: 0.05, ataque: 0.02, quando: 0.02 }); }
    if (peso > 0.6) range({ dur: 0.28, de: 60, ate: 40, vol: 0.05, res: [330, 700, 1300], quando: 0.08 });   // a tira de couro sofre
  },
  escudoSobe: () => { ar({ dur: 0.15, f: 500, f2: 900, q: 1.2, vol: 0.07, ataque: 0.06 }); range({ dur: 0.16, de: 55, ate: 80, vol: 0.045, res: [600, 1300] }); bate(ESCOTILHA, 0.035, 0.12); },
  // o braço cansou: o escudo abre de lado e bate no chão
  escudoAbre: () => { bate(ESCOTILHA, 0.27); tom({ f: 80, f2: 38, dur: 0.35, vol: 0.38 }); range({ dur: 0.35, de: 90, ate: 30, vol: 0.09, res: [380, 800, 1500], quando: 0.05 }); bate(ESCOTILHA, 0.14, 0.42); ar({ dur: 0.12, f: 350, tipo: 'lowpass', vol: 0.22, fundo: true, quando: 0.42 }); cai('grao', 0.03, { quando: 0.43, dur: 0.25 }); },
  escudoCostas: () => { range({ dur: 0.3, de: 45, ate: 75, vol: 0.05, res: [500, 1100, 1900] }); bate(ESCOTILHA, 0.07, 0.3); clique(1900, 0.06, 0.42); },
  furadorAr: () => ar({ dur: 0.13, f: 1500, f2: 3400, q: 2.6, vol: 0.085, ataque: 0.05 }),
  // entra pela junta: raspa no ferro, para, e o som some dentro
  furadorAcerta: (chapa = false) => { if (chapa) { ar({ dur: 0.1, f: 3800, f2: 5600, q: 4, vol: 0.13, ataque: 0.01 }); k.metal({ f: 1650, dur: 0.18, vol: 0.05, brilho: 0.6, pan: k.lado(), dest: k.busEf }); } const q = chapa ? 0.07 : 0; ar({ dur: 0.012, f: 4200, tipo: 'highpass', vol: 0.18, ataque: 0.001, quando: q }); tom({ f: 135, f2: 58, dur: 0.12, vol: 0.4, quando: q }); ar({ dur: 0.09, f: 1100, f2: 500, q: 1.4, vol: 0.13, quando: q + 0.01 }); },
  facasGolpe: () => { for (const [q, f, p] of [[0, 1500, -0.25], [0.13, 1850, 0.25]]) ar({ dur: 0.12, f, f2: f * 2, q: 2.2, vol: 0.09, ataque: 0.045, quando: q, pan: k.lado() + p }); },
  facasAcertam: (chapa = false) => { for (const q of [0, 0.13]) { ar({ dur: 0.012, f: 3800, tipo: 'highpass', vol: 0.2, ataque: 0.001, quando: q }); if (chapa) k.metal({ f: rnd(1500, 1800), dur: 0.22, vol: 0.06, brilho: 0.9, quando: q, pan: k.lado(), dest: k.busEf }); else { tom({ f: 150, f2: 70, dur: 0.09, vol: 0.27, quando: q }); ar({ dur: 0.08, f: 4600, f2: 2000, q: 2, vol: 0.085, quando: q }); } } },
  // arpão de cabo: sai pesado, o cabo corre atrás. Preso: continuo.cabo(força) enquanto puxa
  arpaoLanca: () => { ar({ dur: 0.38, f: 600, f2: 1500, q: 1.7, vol: 0.15, ataque: 0.1 }); for (let i = 0; i < 9; i++) ar({ dur: 0.03, f: 1400 + i * 40, q: 2, vol: 0.05 * (1 - i / 12), quando: 0.06 + i * 0.045 }); },
  arpaoPrende: () => { corpo(0.65); ar({ dur: 0.015, f: 3000, vol: 0.24, ataque: 0.001 }); range({ dur: 0.35, de: 40, ate: 130, vol: 0.09, res: [420, 950, 1800], quando: 0.09 }); tom({ f: 96, f2: 128, dur: 0.3, vol: 0.12, tipo: 'triangle', quando: 0.12 }); },
  caboSolta: () => { tom({ f: 210, f2: 80, dur: 0.22, vol: 0.16, tipo: 'triangle' }); ar({ dur: 0.02, f: 2200, vol: 0.2, ataque: 0.001 }); ar({ dur: 0.25, f: 1600, f2: 500, q: 1.6, vol: 0.08, ataque: 0.03, quando: 0.02 }); },
  // calada: só o sopro no tubo. Quase não se ouve, e é essa a graça
  zarabatana: () => { ar({ dur: 0.09, f: 620, q: 5, vol: 0.2, ataque: 0.006 }); tom({ f: 310, f2: 270, dur: 0.07, vol: 0.05 }); ar({ dur: 0.16, f: 2600, f2: 1400, q: 1.5, vol: 0.025, ataque: 0.02 }); },
  dardoAcerta: () => { ar({ dur: 0.012, f: 2800, vol: 0.09, ataque: 0.001 }); tom({ f: 240, f2: 150, dur: 0.04, vol: 0.07 }); },
  boleadeiraGira: (dur = 0.9) => { const n = Math.max(2, Math.round(dur / 0.22)); for (let i = 0; i < n; i++) for (const d of [0, 0.075]) ar({ dur: 0.19, f: 260 + i * 35, f2: 520 + i * 50, q: 2.4, vol: 0.09, ataque: 0.09, quando: i * dur / n + d }); },
  boleadeiraVoa: () => { for (let i = 0; i < 4; i++) ar({ dur: 0.16, f: 700 - i * 60, f2: 420, q: 2.4, vol: 0.11 - i * 0.018, ataque: 0.07, quando: i * 0.14 }); },
  // as pedras dão a volta nas canelas e se batem, cada vez mais depressa; a corda aperta
  boleadeiraEnrola: () => { [0, 0.13, 0.22, 0.28, 0.32].forEach((q, i) => { ar({ dur: 0.02, f: 1500 + i * 120, q: 1.8, vol: 0.18, ataque: 0.001, quando: q }); tom({ f: 420 + i * 40, dur: 0.05, vol: 0.1, quando: q }); }); range({ dur: 0.3, de: 60, ate: 120, vol: 0.07, res: [600, 1300, 2200], quando: 0.25 }); corpo(0.3, 0.62); ar({ dur: 0.18, f: 400, tipo: 'lowpass', vol: 0.2, fundo: true, quando: 0.64 }); },
  // haste dos raios: fincar e o ferro que fica cantando. O zumbido antes do raio é continuo.haste(força)
  hasteFinca: (chao = 'areia') => { tom({ f: 110, f2: 55, dur: 0.14, vol: 0.32 }); if (chao === 'areia') { ar({ dur: 0.14, f: 900, f2: 400, q: 0.8, vol: 0.16 }); cai('grao', 0.05, { dur: 0.3 }); } else ar({ dur: 0.03, f: 2400, vol: 0.24, ataque: 0.001 }); for (const [f, a, s] of [[233, 1, 2.2], [641, 0.5, 1.5], [1256, 0.25, 0.9]]) tom({ f, dur: s, vol: 0.055 * a, quando: 0.01 }); },
  hasteGolpe: () => { ar({ dur: 0.26, f: 500, f2: 1300, q: 1.8, vol: 0.13, ataque: 0.12 }); tom({ f: 466, dur: 0.5, vol: 0.012, quando: 0.1 }); },

  // ===== Itens novos: roupa e o que vai nas costas =====
  // vestir. oque: pano (poncho, criado, pano azul), muda, mascara, feltro, lastro, armacao, odre
  veste: (oque = 'pano') => {
    if (oque === 'muda') { for (let i = 0; i < 3; i++) { cai('grao', 0.09, { quando: i * 0.2, dur: 0.22, corte: 6000, comeco: rnd(0, 0.4) }); ar({ dur: 0.18, f: 3400, f2: 4600, q: 1.6, vol: 0.07, ataque: 0.06, quando: i * 0.2 }); } return; }
    if (oque === 'mascara') { range({ dur: 0.3, de: 60, ate: 95, vol: 0.055, res: [700, 1500, 2400] }); clique(2100, 0.08, 0.36); clique(1800, 0.06, 0.5); efeitos.respiraMascara(0.8, 0.75); return; }
    if (oque === 'lastro') { bate(CHAPA, 0.16); ar({ dur: 0.05, f: 700, vol: 0.1 }); bate(CHAPA, 0.18, 0.4); clique(1600, 0.08, 0.62); clique(1500, 0.08, 0.78); return; }
    if (oque === 'armacao') { bate(TABUA, 0.12); range({ dur: 0.5, de: 35, ate: 60, vol: 0.07, quando: 0.08 }); clique(1500, 0.07, 0.55); bate(TABUA, 0.08, 0.62); return; }
    if (oque === 'odre') { agua(0.09, 0, 0.6); range({ dur: 0.35, de: 40, ate: 65, vol: 0.045, res: [420, 950, 1700], quando: 0.15 }); return; }
    for (let i = 0; i < 2; i++) ar({ dur: 0.24, f: oque === 'feltro' ? 700 : 1500, f2: oque === 'feltro' ? 450 : 2300, q: 0.8, vol: 0.075, ataque: 0.09, quando: i * 0.22 });
  },
  // ar puxado pelo filtro e solto pela válvula
  respiraMascara: (v = 1, quando = 0) => { ar({ dur: 0.75, f: 900, f2: 1250, q: 3, vol: 0.11 * v, ataque: 0.4, quando }); clique(1300, 0.05 * v, quando + 0.8); ar({ dur: 0.85, f: 520, f2: 330, q: 2.2, vol: 0.16 * v, ataque: 0.2, quando: quando + 0.88 }); },
  // feltro: só o peso, sem o estalo. Quase nada, de propósito
  passoFeltro: (correndo = false, perto = 1) => { const v = (correndo ? 1.4 : 1) * perto; ar({ dur: 0.09, f: 190, tipo: 'lowpass', vol: 0.022 * v, ataque: 0.012, fundo: true }); ar({ dur: 0.07, f: 700, q: 0.7, vol: 0.009 * v, ataque: 0.02 }); },
  // sandália larga: espalha a areia em vez de afundar. Na pedra ela bate chata e escorrega
  passoDuna: (correndo = false, chao = 'areia', perto = 1) => { const v = (correndo ? 1.3 : 1) * perto; if (chao === 'areia') { ar({ dur: 0.16, f: 1500, f2: 900, q: 0.6, vol: 0.035 * v, ataque: 0.05 }); ar({ dur: 0.08, f: 210, tipo: 'lowpass', vol: 0.07 * v, ataque: 0.015, fundo: true }); return; } ar({ dur: 0.03, f: 1100, q: 1, vol: 0.15 * v, ataque: 0.001 }); tom({ f: 240, f2: 170, dur: 0.05, vol: 0.09 * v }); if (chance(0.3)) ar({ dur: 0.14, f: 1900, f2: 1300, q: 1.6, vol: 0.05 * v, ataque: 0.03, quando: 0.04 }); },
  passoLastro: (correndo = false, perto = 1) => { const v = (correndo ? 1.2 : 1) * perto; tom({ f: 84, f2: 42, dur: 0.17, vol: 0.32 * v }); bate([[196, 1, 0.16], [330, 0.6, 0.12], [610, 0.3, 0.08]], 0.075 * v, 0.012); ar({ dur: 0.1, f: 300, tipo: 'lowpass', vol: 0.2 * v, fundo: true }); cai('grao', 0.025 * v, { dur: 0.15 }); },
  // nas costas, de vez em quando ao andar
  armacaoRange: (v = 1) => { range({ dur: rnd(0.3, 0.5), de: 32, ate: 50, vol: 0.055 * v }); if (chance(0.4)) bate(TABUA, 0.05 * v, rnd(0.2, 0.4)); },
  odreBalanca: (v = 1) => agua(0.055 * v, 0, 0.35),

  // ===== Itens novos: ferramentas, remédios e mercadorias =====
  // cada pazada: entra, levanta, joga. chao: areia, terra, sal, pedra
  paCava: (chao = 'areia') => {
    if (chao === 'pedra') { k.metal({ f: rnd(900, 1050), dur: 0.4, vol: 0.09, brilho: 0.7, pan: k.lado(), dest: k.busEf }); ar({ dur: 0.03, f: 2400, vol: 0.22, ataque: 0.001 }); return; }
    const f = chao === 'sal' ? 3600 : chao === 'terra' ? 900 : 1900; ar({ dur: 0.2, f, f2: f * 0.6, q: 0.9, vol: 0.18, ataque: 0.03 }); tom({ f: 120, f2: 70, dur: 0.08, vol: 0.13 }); k.metal({ f: 1240, dur: 0.12, vol: 0.012, brilho: 0.3, pan: k.lado(), dest: k.busEf });
    ar({ dur: 0.3, f: f * 0.8, f2: f * 1.2, q: 0.7, vol: 0.035, ataque: 0.14, quando: 0.3 }); cai('grao', chao === 'terra' ? 0.05 : 0.07, { quando: 0.62, dur: 0.5, corte: chao === 'terra' ? 2200 : 8000 }); ar({ dur: 0.14, f: 260, tipo: 'lowpass', vol: 0.17, fundo: true, quando: 0.64 });
  },
  // a pá bateu em alguma coisa enterrada
  paAchou: () => { ar({ dur: 0.1, f: 1700, q: 0.9, vol: 0.12 }); bate([[132, 1, 0.24], [268, 0.6, 0.16], [540, 0.3, 0.09]], 0.36, 0.05); clique(1500, 0.12, 0.05); },
  paAlisa: () => { for (let i = 0; i < 3; i++) { ar({ dur: 0.08, f: 420, tipo: 'lowpass', vol: 0.28, fundo: true, quando: i * 0.26 }); tom({ f: 150, f2: 100, dur: 0.06, vol: 0.1, quando: i * 0.26 }); cai('grao', 0.03, { quando: i * 0.26, dur: 0.12 }); } },
  lunetaAbre: () => { [0, 0.17, 0.32].forEach((q, i) => { ar({ dur: 0.13, f: 1500 + i * 450, f2: 2300 + i * 500, q: 3, vol: 0.05, ataque: 0.05, quando: q }); clique(2000 + i * 350, 0.13, q + 0.12); }); },
  lunetaFecha: () => { [0, 0.09, 0.17].forEach((q, i) => clique(2700 - i * 420, 0.15, q)); bate([[620, 1, 0.07]], 0.05, 0.17); },
  gazuaMexe: () => { const n = 3 + Math.random() * 3 | 0; for (let i = 0; i < n; i++) clique(rnd(3000, 4600), rnd(0.035, 0.065), i * rnd(0.11, 0.17)); if (chance(0.5)) ar({ dur: 0.12, f: 5200, f2: 4300, q: 5, vol: 0.022, ataque: 0.03, quando: 0.2 }); },
  gazuaQuebra: () => { clique(3600, 0.1); tom({ f: 2900, f2: 2500, dur: 0.12, vol: 0.05 }); tom({ f: 4700, dur: 0.05, vol: 0.03, quando: 0.09 }); tom({ f: 4100, dur: 0.05, vol: 0.02, quando: 0.2 }); },
  gazuaAbre: () => { clique(3200, 0.07); clique(2500, 0.09, 0.12); bate([[340, 1, 0.09], [820, 0.5, 0.06]], 0.13, 0.3); clique(1700, 0.13, 0.3); },
  ganchoGira: (dur = 0.8) => { const n = Math.max(2, Math.round(dur / 0.24)); for (let i = 0; i < n; i++) ar({ dur: 0.23, f: 480 + i * 40, f2: 900 + i * 60, q: 2.2, vol: 0.085, ataque: 0.11, quando: i * dur / n }); },
  ganchoPrende: () => { k.metal({ f: 730, dur: 0.6, vol: 0.09, brilho: 0.7, pan: k.lado(), dest: k.busEf }); ar({ dur: 0.02, f: 2600, vol: 0.18, ataque: 0.001 }); ar({ dur: 0.16, f: 2300, f2: 1700, q: 3, vol: 0.08, quando: 0.12 }); clique(1300, 0.17, 0.27); range({ dur: 0.35, de: 45, ate: 100, vol: 0.06, res: [500, 1100, 2000], quando: 0.32 }); },
  ganchoEscapa: () => { ar({ dur: 0.35, f: 2500, f2: 1500, q: 3, vol: 0.12, ataque: 0.03 }); k.metal({ f: 690, dur: 0.3, vol: 0.05, brilho: 0.6, quando: 0.3, pan: k.lado(), dest: k.busEf }); k.metal({ f: 760, dur: 0.4, vol: 0.06, brilho: 0.5, quando: 0.95, pan: k.lado(), dest: k.busEf }); ar({ dur: 0.1, f: 300, tipo: 'lowpass', vol: 0.2, fundo: true, quando: 0.95 }); },
  // uma braçada na corda: aperta, puxa, o pé raspa na parede
  cordaSobe: () => { range({ dur: 0.38, de: 38, ate: 62, vol: 0.075, res: [380, 850, 1600] }); ar({ dur: 0.16, f: 1300, f2: 900, q: 1, vol: 0.07, ataque: 0.05, quando: 0.3 }); if (chance(0.6)) cai('grao', 0.03, { quando: 0.4, dur: 0.3 }); },
  algemaFecha: () => { for (const q of [0, 0.34]) { for (let i = 0; i < 6; i++) clique(2600 + i * 90, 0.06, q + i * 0.024); clique(1700, 0.17, q + 0.16); bate([[910, 1, 0.12], [2200, 0.5, 0.08]], 0.05, q + 0.16); } },
  algemaAbre: () => { clique(2300, 0.07); clique(1900, 0.13, 0.16); elos(4, 0.2, 0.035, 0.18, 2700); },
  algemaAnda: (v = 1) => elos(2 + Math.random() * 2 | 0, 0.12, 0.018 * v, 0, 3000),
  // um ponto: a agulha fura, a linha corre e aperta
  costura: () => { ar({ dur: 0.03, f: 2300, q: 2, vol: 0.12, ataque: 0.004 }); ar({ dur: 0.36, f: 2500, f2: 3900, q: 3.2, vol: 0.085, ataque: 0.16, quando: 0.08 }); range({ dur: 0.1, de: 90, ate: 140, vol: 0.05, res: [1300, 2300], quando: 0.42 }); },
  cha: () => { agua(0.06, 0, 0.8); ar({ dur: 0.85, f: 1100, f2: 1700, q: 1.6, vol: 0.05, ataque: 0.15 }); tom({ f: 1750, dur: 0.22, vol: 0.03, quando: 0.95 }); for (let i = 0; i < 3; i++) gole(1.25 + i * 0.3); ar({ dur: 0.6, f: 750, f2: 420, q: 1.2, vol: 0.05, ataque: 0.12, quando: 2.25 }); },
  folhagem: () => { for (let i = 0; i < 3; i++) ar({ dur: 0.18, f: rnd(3200, 4400), q: 0.9, vol: 0.05, ataque: 0.05, quando: i * 0.12 }); ar({ dur: 0.1, f: 340, tipo: 'lowpass', vol: 0.12, fundo: true, quando: 0.3 }); },
  vidroTilinta: () => { tom({ f: 2480, dur: 0.22, vol: 0.05 }); tom({ f: 4100, dur: 0.12, vol: 0.025 }); tom({ f: 2620, dur: 0.18, vol: 0.03, quando: 0.09 }); agua(0.022, 0.05, 0.3); },
  tintaQuebra: () => { ar({ dur: 0.03, f: 4200, tipo: 'highpass', vol: 0.24, ataque: 0.001 }); for (let i = 0; i < 12; i++) tom({ f: rnd(2600, 6800), dur: rnd(0.05, 0.2), vol: rnd(0.02, 0.06), ataque: 0.001, quando: Math.pow(Math.random(), 1.6) * 0.32 }); agua(0.1, 0.05, 0.4); },
  // a garrafa do olho: vidro comum e, por baixo, uma nota limpa que demora demais para acabar. O jogo não comenta
  garrafaOlho: () => { tom({ f: 2200, dur: 0.16, vol: 0.035 }); agua(0.03, 0.08, 0.4); for (const [f, v, q] of [[587.3, 0.04, 0.2], [589.5, 0.03, 0.2], [880, 0.018, 0.7]]) tom({ f, dur: 4.2 - q, vol: v, ataque: 0.7, quando: q }); },

  // ===== Torre =====
  // o ar estala antes de o raio cair: poucos estalos, depois muitos, e um instante de nada. Devolve em quantos segundos o raio deve cair
  estaloRaio: (dur = 1.5) => {
    for (let i = 0; i < 26; i++) { const p = 1 - Math.pow(1 - (i + Math.random()) / 26, 1.9); ar({ dur: rnd(0.006, 0.02), f: rnd(3500, 7500), q: 1.8, vol: 0.05 + 0.14 * p * Math.random(), ataque: 0.001, quando: (1 - Math.pow(1 - p, 0.5)) * dur * 0.88, pan: Math.max(-1, Math.min(1, k.lado() + rnd(-0.5, 0.5))) }); }
    const t = k.AC.currentTime, o = k.AC.createOscillator(), b = filtro('bandpass', 1400, 1.2), g = ganho(); o.type = 'sawtooth'; o.frequency.setValueAtTime(98, t); o.frequency.exponentialRampToValueAtTime(196, t + dur);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.07, t + dur * 0.86); g.gain.linearRampToValueAtTime(0, t + dur * 0.9); o.connect(b).connect(g).connect(saida(k.lado())); o.start(t); o.stop(t + dur);
    return dur;
  },
  // o raio. longe: 0 = em cima de você, 1 = no horizonte. O trovão já sai atrasado conforme a distância: chamar junto com o clarão
  raio: (longe = 0) => {
    const q = longe * 2.6, v = 1 - 0.72 * longe, perto = Math.max(0, 1 - longe * 1.8);
    if (perto > 0.05) { ar({ dur: 0.05, f: 2200, tipo: 'highpass', vol: 0.5 * perto, ataque: 0.001, quando: q }); for (let i = 0; i < 9; i++) ar({ dur: rnd(0.03, 0.07), f: rnd(900, 3800), q: 0.6, vol: 0.42 * perto * (1 - i / 13), ataque: 0.001, quando: q + 0.02 + i * rnd(0.018, 0.034) }); tom({ f: 90, f2: 28, dur: 0.9, vol: 0.5 * perto, quando: q + 0.02 }); }
    const t = k.AC.currentTime + q, dur = 4.5 + 2 * longe, s = fonte(grave(), true), b = filtro('lowpass', 400), g = ganho(), n = 30, c = new Float32Array(n);
    b.frequency.setValueAtTime(900 - 640 * longe, t); b.frequency.exponentialRampToValueAtTime(75, t + dur * 0.85);
    for (let i = 1; i < n - 1; i++) { const p = i / (n - 1); c[i] = Math.pow(1 - p, 1.5) * (longe > 0.4 ? Math.min(1, p * 2.6) : 1) * (0.35 + 0.65 * Math.random()) * 1.15 * v; }   // rola: volta mais forte aqui e ali
    c[0] = longe > 0.4 ? 0 : 0.6 * v; g.gain.setValueCurveAtTime(c, t, dur); s.connect(b).connect(g).connect(saida(k.lado() * 0.6)); s.start(t, Math.random() * 6); s.stop(t + dur + 0.05);
    if (perto > 0.5) cai('grao', 0.05, { quando: 0.5, dur: 1.4 });   // a areia que voou volta ao chão
  },
  // roda grande de ferro: o giro é continuo.roda(velocidade). Emperrada, no fim do curso e quando solta
  rodaPresa: () => { range({ dur: 0.9, de: 22, ate: 34, vol: 0.13, res: [210, 480, 1050], q: 12 }); tom({ f: 70, f2: 78, dur: 0.85, vol: 0.09, tipo: 'triangle', ataque: 0.35 }); bate(CHAPA, 0.17, 0.88); },
  rodaTrava: () => { bate(CHAPA, 0.32); clique(1100, 0.2); k.metal({ f: 235, dur: 1.6, vol: 0.05, brilho: 0.3, pan: k.lado(), dest: k.busEf }); ar({ dur: 1.6, f: 420, f2: 150, q: 0.8, vol: 0.09, ataque: 0.05, quando: 0.12 }); },   // e a água para no cano
  rodaSolta: () => { bate(CHAPA, 0.24); range({ dur: 0.7, de: 26, ate: 70, vol: 0.12, res: [230, 520, 1150], q: 11, quando: 0.05 }); ar({ dur: 2.4, f: 160, f2: 620, q: 0.8, vol: 0.13, ataque: 1.1, quando: 0.5 }); agua(0.04, 1.1, 1.2); },
  // uma batida da bomba, a cada 2,4 s (cansada, mais): puxa, baque, a água anda no cano e a válvula fecha
  bombaTorre: (v = 1) => { ar({ dur: 0.65, f: 170, f2: 420, q: 1.3, vol: 0.1 * v, ataque: 0.45 }); tom({ f: 64, f2: 34, dur: 0.7, vol: 0.27 * v, ataque: 0.01, quando: 0.62 }); tom({ f: 158, f2: 96, dur: 0.32, vol: 0.13 * v, tipo: 'triangle', quando: 0.62 }); ar({ dur: 0.3, f: 210, tipo: 'lowpass', vol: 0.25 * v, fundo: true, quando: 0.62 }); bate(ESCOTILHA, 0.045 * v, 0.63); ar({ dur: 0.9, f: 360, f2: 210, q: 1.6, vol: 0.065 * v, ataque: 0.12, quando: 0.78 }); clique(620, 0.09 * v, 1.42); bate([[118, 1, 0.3], [262, 0.8, 0.2], [540, 0.5, 0.12]], 0.08 * v, 1.42); },
};

// ---------- sons que duram ----------
const vivos = {};
// monta() devolve { g: ganho geral, poe(v, dt, agora), fontes }. Some em 0 e é desmontado depois de 3 s calado
function dura(nome, v, pan, monta) {
  if (!k) return; const agora = k.AC.currentTime; let c = vivos[nome];
  if (!c) { if (v <= 0.001) return; const p = k.AC.createStereoPanner(); p.connect(k.busEf); c = vivos[nome] = { ...monta(p), p, antes: agora, usado: agora }; }
  if (v > 0.001) c.usado = agora; else if (agora - c.usado > 3) { c.fontes.forEach(f => f.stop()); c.p.disconnect(); delete vivos[nome]; return; }
  c.p.pan.setTargetAtTime(Math.max(-1, Math.min(1, pan)), agora, 0.1); c.poe(Math.max(0, Math.min(1, v)), Math.min(0.3, agora - c.antes), agora); c.antes = agora;
}
const vai = (p, v, s) => p.setTargetAtTime(v, k.AC.currentTime, s);
const roda_ = (b, veloc = 1) => { const s = fonte(b, true); s.playbackRate.value = veloc; s.start(0, Math.random() * (b.duration - 0.1)); return s; };
export const continuo = {
  // o vento da Torre. v = o quanto ele sopra agora (0,2 na folga, 1 no forte). A respiração de minutos é do jogo; as lufadas são daqui
  ventoTorre: (v, pan = 0) => dura('ventoTorre', v, pan, P => {
    const s1 = roda_(grave()), s2 = roda_(grave(), 0.73), s3 = roda_(k.ruido, 0.9), corpoF = filtro('lowpass', 200), gargF = filtro('bandpass', 300, 3.5), gargF2 = filtro('bandpass', 470, 9), areiaF = filtro('highpass', 3200), a = ganho(), b = ganho(), b2 = ganho(), c = ganho(); let fase = Math.random() * 9, luf = 0, alvo = 0;
    s1.connect(corpoF).connect(a).connect(P); s2.connect(gargF).connect(b).connect(P); s3.connect(gargF2).connect(b2).connect(P); s3.connect(areiaF).connect(c).connect(P);
    return { fontes: [s1, s2, s3], poe(v, dt) {
      fase += dt; if (Math.random() < dt * 0.55) alvo = Math.random(); luf += (alvo - luf) * Math.min(1, dt * 1.4);
      const x = v * (0.62 + 0.38 * luf), sopra = 0.5 + 0.5 * Math.sin(fase * 0.9);   // enche e esvazia a cada 7 s, como peito
      vai(a.gain, 0.62 * x * (0.6 + 0.4 * sopra), 0.35); vai(corpoF.frequency, 130 + 330 * x, 0.5); vai(b.gain, 1.25 * x * x * (0.35 + 0.65 * sopra), 0.4); vai(gargF.frequency, 210 + 330 * x + 110 * sopra, 0.6);
      vai(b2.gain, 0.16 * x * x * x * sopra, 0.5); vai(gargF2.frequency, 400 + 420 * x + 90 * Math.sin(fase * 0.37), 0.7); vai(c.gain, 0.075 * Math.max(0, x - 0.4) * (0.5 + luf), 0.25);   // a areia que corta só vem no forte
    } };
  }),
  // vagonete andando. v = velocidade. As emendas do trilho batem de acordo com o quanto ele andou
  vagonete: (v, pan = 0) => dura('vagonete', v, pan, P => {
    const s = roda_(grave()), s2 = roda_(k.ruido, 0.6), f = filtro('lowpass', 190), f2 = filtro('bandpass', 1050, 1.6), a = ganho(), b = ganho(); s.connect(f).connect(a).connect(P); s2.connect(f2).connect(b).connect(P); let anda = 0.6, giro = 0;
    return { fontes: [s, s2], poe(v, dt) {
      vai(a.gain, v ? 0.12 + 0.2 * v : 0, 0.12); vai(b.gain, 0.05 * v, 0.12); vai(f.frequency, 120 + 200 * v, 0.2); anda += dt * (0.35 + 1.9 * v) * (v ? 1 : 0); giro += dt * v * 1.3;
      if (anda >= 1) { anda -= 1; const e = 0.16 / (0.4 + v), l = 0.45 + 0.55 * v; for (const q of [0, e]) { bate([[287, 1, 0.09], [610, 0.6, 0.07], [1340, 0.45, 0.06]], 0.15 * l, q); ar({ dur: 0.03, f: 1700, vol: 0.14 * l, ataque: 0.001, quando: q }); } }
      if (giro >= 1) { giro -= 1; range({ dur: 0.35, de: 210, ate: 290, vol: 0.03 + 0.025 * v, res: [1300, 2150, 3200], q: 12 }); }   // a roda sem graxa, uma vez por volta
    } };
  }),
  // roda de ferro da Torre girando. v = velocidade do giro
  roda: (v, pan = 0) => dura('roda', v, pan, P => {
    const s = roda_(grave()), f = filtro('bandpass', 170, 1.2), a = ganho(); s.connect(f).connect(a).connect(P); let dente = 0.8, geme = 0.7;
    return { fontes: [s], poe(v, dt) {
      vai(a.gain, 0.22 * v, 0.15); dente += dt * v * 2.6; geme += dt * v * 0.8;
      if (dente >= 1) { dente -= 1; bate([[196, 1, 0.16], [405, 0.6, 0.12], [930, 0.4, 0.09]], 0.13); clique(1050, 0.13); }
      if (geme >= 1) { geme -= 1; range({ dur: rnd(0.8, 1.2), de: 24, ate: 46, vol: 0.12, res: [230, 510, 1120], q: 12 }); }
    } };
  }),
  // cabo do arpão esticado. v = quanto puxa: sobe de tom e range mais vezes
  cabo: (v, pan = 0) => dura('cabo', v, pan, P => { let r = 1; return { fontes: [], poe(v, dt) { r += dt * (0.8 + 2.4 * v) * (v ? 1 : 0); if (r >= 1) { r -= 1; range({ dur: rnd(0.25, 0.45), de: 40 + 60 * v, ate: 60 + 110 * v, vol: 0.05 + 0.06 * v, res: [480, 1050, 1900] }); } } }; }),
  // o zumbido da haste (e do ferro no corpo) quando o raio está para cair
  haste: (v, pan = 0) => dura('haste', v, pan, P => {
    const o = [98, 196.6, 293].map(f => { const x = k.AC.createOscillator(); x.type = 'sawtooth'; x.frequency.value = f; x.start(); return x; }), b = filtro('bandpass', 900, 1.5), a = ganho(); o.forEach(x => x.connect(b)); b.connect(a).connect(P);
    return { fontes: o, poe(v, dt) { vai(a.gain, 0.055 * v * v, 0.1); vai(b.frequency, 600 + 1700 * v, 0.15); if (Math.random() < dt * 14 * v * v) ar({ dur: 0.012, f: rnd(4000, 7000), q: 2, vol: 0.05 + 0.08 * v, ataque: 0.001 }); } };
  }),
};
// deixa prontos os sons pesados de calcular, para a primeira vez não engasgar (chamar ao entrar na região)
export function aquece() { if (k) { pedras('poucas'); pedras('muitas'); pedras('grao'); grave(); } }
export const tocando = () => Object.keys(vivos);   // só para os testes
