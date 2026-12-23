// Rahal, mini jogo: todo o som é feito na hora (WebAudio), sem arquivo de áudio.
// Cada efeito é montado em camadas (o estalo do contato, o corpo grave, o ruído do material), com um pouco de
// variação a cada vez, para não soar repetido. A música é tocada por instrumentos sintetizados (alaúde dedilhado,
// flauta de bambu, tambor de moldura e um bordão grave) numa escala do deserto (hijaz em ré), composta na hora,
// com frases que respiram e silêncios longos entre elas. Muda com a hora do dia e com a luta.

import { TEMAS, ligaTemas } from './temas.js?v=62';

let AC = null, mestre, busEf, busMus, busAmb, envio, ruido, marrom;
const VOL = { efeitos: 1, musica: 0.8, ambiente: 1 };
const rnd = (a, b) => a + Math.random() * (b - a);
// posição do som na tela (-1 esquerda, 1 direita): vale para os efeitos tocados logo em seguida
let PAN = 0;
export function lado(p) { PAN = Math.max(-1, Math.min(1, p || 0)); }

export function ligaSom() {
  if (AC) return;
  try { AC = new AudioContext(); } catch (e) { return; }
  const comp = AC.createDynamicsCompressor();
  comp.threshold.value = -16; comp.ratio.value = 3.5; comp.attack.value = 0.003; comp.release.value = 0.25;
  mestre = AC.createGain(); mestre.gain.value = 0.85;
  abafaF = AC.createBiquadFilter(); abafaF.type = 'lowpass'; abafaF.frequency.value = 20000; abafaF.Q.value = 0.4;
  mestre.connect(abafaF).connect(comp).connect(AC.destination);
  busCor = AC.createGain(); busCor.gain.value = 0.85 * VOL.efeitos; busCor.connect(comp);   // o coração não passa pelo abafado
  // reverberação curta e seca (deserto aberto: quase nada volta), um pouco mais presente na música
  const rev = AC.createConvolver(), n = AC.sampleRate * 1.8, ir = AC.createBuffer(2, n, AC.sampleRate);
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 3.2) * (i < 600 ? 0 : 1); }
  rev.buffer = ir;
  const revF = AC.createBiquadFilter(); revF.type = 'lowpass'; revF.frequency.value = 3200;
  envio = AC.createGain();
  envio.connect(rev).connect(revF).connect(mestre);
  busEf = AC.createGain(); busMus = AC.createGain(); busAmb = AC.createGain();
  busEf.connect(mestre); busMus.connect(mestre); busAmb.connect(mestre);
  const e1 = ecoG = AC.createGain(); e1.gain.value = 0.12; busEf.connect(e1).connect(envio);
  const e2 = AC.createGain(); e2.gain.value = 0.38; busMus.connect(e2).connect(envio);
  aplicaVolumes();
  // ruído branco e ruído "marrom" (grave, para estrondos e vento)
  const len = AC.sampleRate * 2;
  ruido = AC.createBuffer(1, len, AC.sampleRate); marrom = AC.createBuffer(1, len, AC.sampleRate);
  const a = ruido.getChannelData(0), b = marrom.getChannelData(0);
  let ult = 0;
  for (let i = 0; i < len; i++) { a[i] = Math.random() * 2 - 1; ult = (ult + 0.02 * a[i]) / 1.02; b[i] = ult * 3.5; }
  novoPalco(0); ligaTemas({ AC: () => AC, ruido: () => ruido, onda, sopro, metal, ney, tambor, oud: tocaOud, hz, nota });
  montaAmbiente();
  setInterval(agenda, 90);
}
// v56: nos Cânions o som volta da parede
let abafaF = null, abafaV = 0, busCor = null;
// v58: com pouca vida o mundo fica longe: k de 0 (inteiro) a 1 (quase apagando)
export function abafa(k) { k = Math.round(k * 20) / 20; if (AC && abafaF && k !== abafaV) { abafaV = k; abafaF.frequency.setTargetAtTime(k ? 5200 * Math.pow(0.13, k) : 20000, AC.currentTime, 0.5); } }
export const estadoSom = () => ({ abafa: abafaV, eco: ecoV, lugar: lugarV, musica: MUS.alvo });   // só para os testes
let ecoG = null, ecoV = 0;
export function ecoa(v) { if (AC && ecoG && v !== ecoV) { ecoV = v; ecoG.gain.setTargetAtTime(0.12 + 0.5 * v, AC.currentTime, 0.8); } }
// as peças básicas emprestadas para efeitos.js (ligaEfeitos(pecas()), depois do ligaSom). Nada no jogo chama ainda
export const pecas = () => AC && { AC, busEf, busAmb, ruido, marrom, onda, metal, graos, lado: () => PAN };
export function volumes(v) { Object.assign(VOL, v); aplicaVolumes(); }
function aplicaVolumes() {
  if (!AC) return;
  busEf.gain.value = VOL.efeitos; busMus.gain.value = 0.55 * VOL.musica; busAmb.gain.value = VOL.ambiente; if (busCor) busCor.gain.value = 0.85 * VOL.efeitos;
}

// ---------- peças básicas ----------
function saida(dest, pan) {
  if (!pan) return dest;
  const p = AC.createStereoPanner(); p.pan.value = Math.max(-1, Math.min(1, pan)); p.connect(dest); return p;
}
// ruído filtrado com envelope; f2 faz o filtro varrer (para zunidos)
function sopro({ dur = 0.1, f = 1000, f2 = 0, q = 1, tipo = 'bandpass', vol = 0.2, ataque = 0.002, quando = 0, dest = busEf, pan = dest === busEf ? PAN : 0, grave = false }) {
  if (!AC) return;
  const t = AC.currentTime + quando, s = AC.createBufferSource();
  s.buffer = grave ? marrom : ruido;
  const fi = AC.createBiquadFilter(); fi.type = tipo; fi.Q.value = q;
  fi.frequency.setValueAtTime(f, t); if (f2) fi.frequency.exponentialRampToValueAtTime(f2, t + dur);
  const g = AC.createGain();
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  s.connect(fi).connect(g).connect(saida(dest, pan));
  s.start(t, Math.random() * 1.5); s.stop(t + dur + 0.02);
}
function onda({ f = 200, f2 = 0, dur = 0.2, vol = 0.2, tipo = 'sine', ataque = 0.004, quando = 0, dest = busEf, pan = dest === busEf ? PAN : 0, corte = 0 }) {
  if (!AC) return;
  const t = AC.currentTime + quando, o = AC.createOscillator(), g = AC.createGain();
  o.type = tipo; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  let no = o;
  if (corte) { const fi = AC.createBiquadFilter(); fi.type = 'lowpass'; fi.frequency.value = corte; o.connect(fi); no = fi; }
  no.connect(g).connect(saida(dest, pan));
  o.start(t); o.stop(t + dur + 0.02);
}
// metal: parciais fora da série harmônica (sino, lâmina, bigorna), cada uma morrendo no seu tempo
function metal({ f = 700, dur = 0.5, vol = 0.15, brilho = 1, quando = 0, dest = busEf, pan = dest === busEf ? PAN : 0 }) {
  const P = [[1, 1, 1], [2.32, 0.6, 0.7], [4.25, 0.45, 0.45], [6.63, 0.3 * brilho, 0.3], [9.38, 0.18 * brilho, 0.2], [13.1, 0.1 * brilho, 0.12]];
  for (const [r, a, d] of P) onda({ f: f * r * rnd(0.995, 1.005), dur: dur * d, vol: vol * a, tipo: 'sine', ataque: 0.001, quando, pan, dest });
  sopro({ dur: 0.03, f: 5000, tipo: 'highpass', vol: vol * 1.3, quando, pan, dest });
}
// grãos: muitos estalinhos rápidos (areia rangendo, pedra esfarelando)
function graos({ n = 6, janela = 0.05, f = 2500, var_ = 0.4, vol = 0.05, quando = 0, dest = busEf, pan = dest === busEf ? PAN : 0 }) {
  for (let i = 0; i < n; i++) sopro({ dur: rnd(0.006, 0.018), f: f * rnd(1 - var_, 1 + var_), q: rnd(1.5, 4), vol: vol * rnd(0.5, 1), quando: quando + Math.random() * janela, pan, dest });
}

// ---------- efeitos ----------
export const som = {
  bomba(v = 1) { onda({ f: 62, f2: 38, dur: 0.28, vol: 0.22 * v, tipo: 'triangle' }); sopro({ dur: 0.4, f: 900, f2: 300, q: 0.8, vol: 0.05 * v, quando: 0.3 }); },   // v53: a bomba das Correntes
  // passo: cada chão tem o seu. Areia range em grãos e o calcanhar bate surdo; no sal, estala seco; tábua soa oca; pedra é
  // seca e curta; no mato as folhas chiam; na cinza quase não há som
  passo: (correndo = false, chao = 'areia', perto = 1) => {
    const v = (correndo ? 1.4 : 1) * perto; if (chao === true) chao = 'sal'; else if (!chao) chao = 'areia';
    if (chao === 'sal') { graos({ n: 9, janela: 0.05, f: 4800, vol: 0.06 * v }); sopro({ dur: 0.04, f: 3000, tipo: 'highpass', vol: 0.03 * v }); return; }
    if (chao === 'tabua') { onda({ f: rnd(118, 142), f2: 78, dur: 0.11, vol: 0.16 * v, tipo: 'triangle' }); sopro({ dur: 0.03, f: rnd(700, 950), q: 3, vol: 0.09 * v }); if (Math.random() < 0.12) rangido(0.012 * v, busEf); return; }
    if (chao === 'pedra') { sopro({ dur: 0.022, f: rnd(1700, 2300), q: 1.6, vol: 0.13 * v }); onda({ f: 170, f2: 95, dur: 0.05, vol: 0.09 * v }); if (Math.random() < 0.35) graos({ n: 3, janela: 0.05, f: 1600, vol: 0.03 * v, quando: 0.02 }); return; }
    if (chao === 'mato') { sopro({ dur: 0.13, f: rnd(3200, 4200), f2: 2400, q: 0.9, vol: 0.05 * v, ataque: 0.03 }); graos({ n: 4, janela: 0.09, f: 3000, vol: 0.025 * v }); sopro({ dur: 0.06, f: 220, tipo: 'lowpass', vol: 0.11 * v, grave: true }); return; }
    if (chao === 'cinza') { sopro({ dur: 0.12, f: 420, f2: 260, tipo: 'lowpass', vol: 0.13 * v, ataque: 0.012, grave: true }); sopro({ dur: 0.1, f: 1300, q: 0.7, vol: 0.012 * v, ataque: 0.03 }); return; }
    graos({ n: correndo ? 8 : 5, janela: correndo ? 0.06 : 0.045, f: rnd(1800, 2600), vol: 0.045 * v });
    sopro({ dur: 0.07, f: 260, tipo: 'lowpass', vol: 0.14 * v, grave: true });
    if (correndo) sopro({ dur: 0.12, f: 900, f2: 500, vol: 0.03 * v, quando: 0.02 });
  },
  cata: () => { graos({ n: 4, f: 2200, vol: 0.04 }); if (Math.random() < 0.6) metal({ f: rnd(1800, 2600), dur: 0.12, vol: 0.02, brilho: 0.5, quando: rnd(0, 0.05) }); },
  // zunido do golpe: mais grave e mais longo quanto mais pesada a arma
  vento_golpe: (peso = 0.4) => {
    const d = 0.14 + peso * 0.16;
    sopro({ dur: d, f: 500 + 300 * (1 - peso), f2: 2400 - peso * 1100, q: 1.6, vol: 0.12 + peso * 0.06, ataque: d * 0.45 });
    sopro({ dur: d * 0.8, f: 260, tipo: 'lowpass', vol: 0.05 * peso, ataque: d * 0.4, grave: true });
  },
  // golpe que pega: estalo, peso no corpo, carne; lâmina corta com um chiado agudo
  acerto: (peso = 0.4, corte = true) => {
    sopro({ dur: 0.012, f: 3500, tipo: 'highpass', vol: 0.25 });
    onda({ f: 120 - peso * 40, f2: 42, dur: 0.14 + peso * 0.12, vol: 0.45 + peso * 0.2 });
    sopro({ dur: 0.1 + peso * 0.06, f: 950 - peso * 450, tipo: 'lowpass', vol: 0.35, grave: true });
    if (corte) sopro({ dur: 0.07, f: 4200, f2: 1800, q: 2, vol: 0.09, quando: 0.005 });
    else graos({ n: 5, janela: 0.03, f: 700, vol: 0.08 });   // pancada: osso e madeira
  },
  critico: () => {
    som.acerto(1, true);
    onda({ f: 70, f2: 28, dur: 0.55, vol: 0.5 });
    metal({ f: 420, dur: 0.9, vol: 0.08, brilho: 0.6, quando: 0.02 });
    sopro({ dur: 0.5, f: 300, tipo: 'lowpass', vol: 0.2, grave: true, ataque: 0.01 });
  },
  bloqueio: (peso = 0.4) => { metal({ f: rnd(560, 680) - peso * 120, dur: 0.45, vol: 0.13 }); sopro({ dur: 0.05, f: 1500, vol: 0.12 }); onda({ f: 90, f2: 50, dur: 0.1, vol: 0.2 }); },
  aparo: () => {
    metal({ f: 880, dur: 1.1, vol: 0.14, brilho: 1.3 });
    metal({ f: 1320, dur: 0.8, vol: 0.06, quando: 0.03 });
    sopro({ dur: 0.6, f: 6000, tipo: 'highpass', vol: 0.03, ataque: 0.25 });   // brilho que sobe depois
    onda({ f: 60, f2: 40, dur: 0.25, vol: 0.3 });
  },
  quebra: () => { graos({ n: 14, janela: 0.12, f: 1100, vol: 0.12 }); onda({ f: 220, f2: 55, dur: 0.35, vol: 0.25, tipo: 'sawtooth', corte: 900 }); metal({ f: 340, dur: 0.6, vol: 0.06, brilho: 0.4 }); },
  rola: () => { sopro({ dur: 0.32, f: 1300, f2: 400, q: 0.8, vol: 0.12, ataque: 0.06 }); onda({ f: 80, f2: 45, dur: 0.12, vol: 0.25, quando: 0.18 }); graos({ n: 6, janela: 0.2, f: 2200, vol: 0.03, quando: 0.05 }); },
  // grito: um "ah" curto (serra passando por dois formantes de voz)
  grito: () => {
    if (!AC) return;
    const t = AC.currentTime, o = AC.createOscillator(); o.type = 'sawtooth';
    o.frequency.setValueAtTime(rnd(190, 240), t); o.frequency.exponentialRampToValueAtTime(rnd(110, 140), t + 0.45);
    const g = AC.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.16, t + 0.03); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.5);
    for (const [ff, q] of [[700, 6], [1150, 8]]) { const b = AC.createBiquadFilter(); b.type = 'bandpass'; b.frequency.value = ff; b.Q.value = q; o.connect(b).connect(g); }
    g.connect(busEf); o.start(t); o.stop(t + 0.55);
  },
  alerta: () => { tocaOud(69, 0, 0.9, busEf); tocaOud(70, 0.09, 0.7, busEf); tambor('tek', 0, 0.8, busEf); },
  desmaio: () => { for (let i = 0; i < 3; i++) onda({ f: 60, f2: 40, dur: 0.18, vol: 0.4 - i * 0.1, quando: i * (0.9 + i * 0.4) }); sopro({ dur: 2.5, f: 400, f2: 120, tipo: 'lowpass', vol: 0.08, ataque: 0.5, grave: true }); },
  dormir: () => ney(50, 0, 2.4, 0.5, busEf),
  missao: () => { [62, 69, 74, 77].forEach((m, i) => tocaOud(m, i * 0.13, 0.9, busEf)); ney(74, 0.5, 1.6, 0.4, busEf); },
  achou: () => { tocaOud(74, 0, 0.8, busEf); tocaOud(81, 0.08, 0.7, busEf); },
  ronco: () => { sopro({ dur: 1.1, f: 140, tipo: 'lowpass', vol: 0.4, ataque: 0.25, grave: true }); onda({ f: 46, f2: 34, dur: 1.0, vol: 0.3, tipo: 'sawtooth', corte: 160, ataque: 0.2 }); },
  erupcao: () => { sopro({ dur: 0.9, f: 500, f2: 150, tipo: 'lowpass', vol: 0.6, grave: true }); graos({ n: 30, janela: 0.6, f: 1500, vol: 0.08 }); onda({ f: 60, f2: 25, dur: 0.8, vol: 0.5 }); },
  bebe: () => { for (let i = 0; i < 4; i++) { onda({ f: rnd(240, 300), f2: rnd(130, 170), dur: 0.09, vol: 0.12, quando: i * 0.22 }); sopro({ dur: 0.08, f: 600, tipo: 'lowpass', vol: 0.06, quando: i * 0.22 + 0.02 }); } },
  come: () => { for (let i = 0; i < 4; i++) graos({ n: 5, janela: 0.05, f: 1400, vol: 0.06, quando: i * 0.16 }); },
  enfaixa: () => { for (let i = 0; i < 3; i++) sopro({ dur: 0.18, f: 2600, f2: 1800, q: 1.5, vol: 0.06, ataque: 0.04, quando: i * 0.22 }); },
  // fala: um murmúrio de sílaba, não um bipe
  // v58: cada pessoa murmura no seu tom (voz = vozDe(nome)): a garganta dá a nota e a boca, a vogal
  fala: (voz = VOZ_PADRAO) => {
    const f = voz.tom * rnd(0.93, 1.09), d = voz.dur * rnd(0.85, 1.15);
    if (voz.lata) { onda({ f: f * 1.5, f2: f * 1.3, dur: d, vol: 0.028, tipo: 'square', corte: 1500 }); sopro({ dur: d, f: 2600, q: 7, vol: 0.03 }); return; }
    onda({ f, f2: f * rnd(0.86, 1.06), dur: d, vol: 0.05 * (voz.forca || 1), tipo: 'sawtooth', corte: 420 + voz.tom * 2.6, ataque: 0.012 });
    sopro({ dur: d * 0.8, f: rnd(500, 900) + voz.tom * 1.4, q: 5, vol: 0.022 + 0.05 * voz.ar, ataque: 0.01 });
  },
  porta: () => { onda({ f: 105, f2: 62, dur: 0.12, vol: 0.13, tipo: 'triangle' }); sopro({ dur: 0.04, f: 900, q: 2, vol: 0.06 }); sopro({ dur: 0.16, f: 520, f2: 760, q: 8, vol: 0.05, ataque: 0.05 }); },
  // v58: o corpo fala no lugar das caixas de texto
  coracao: (k = 1) => { onda({ f: 58, f2: 40, dur: 0.16, vol: 0.5 * k, dest: busCor }); onda({ f: 50, f2: 36, dur: 0.2, vol: 0.36 * k, quando: 0.2, dest: busCor }); },
  barriga: () => { for (let i = 0; i < 3; i++) onda({ f: rnd(70, 95), f2: rnd(110, 150), dur: rnd(0.22, 0.4), vol: 0.13, tipo: 'sawtooth', corte: 330, ataque: 0.08, quando: i * 0.27 }); },
  tosse: () => { for (let i = 0; i < 2; i++) { sopro({ dur: 0.13, f: 900, f2: 500, q: 0.9, vol: 0.17, quando: i * 0.26 }); onda({ f: 170, f2: 110, dur: 0.09, vol: 0.08, tipo: 'sawtooth', corte: 700, quando: i * 0.26 }); } },
  boceja: () => { onda({ f: 190, f2: 105, dur: 1.1, vol: 0.05, tipo: 'sawtooth', corte: 620, ataque: 0.35 }); sopro({ dur: 1.2, f: 700, f2: 380, q: 1.1, vol: 0.06, ataque: 0.4 }); },
  treme: () => { for (let i = 0; i < 6; i++) sopro({ dur: 0.05, f: rnd(1300, 1800), q: 2.5, vol: 0.045, quando: i * 0.075 }); },
  chia: () => sopro({ dur: 0.35, f: 5200, f2: 3000, q: 1.2, vol: 0.05, ataque: 0.02 }),   // pele no sol, chapa quente
  range: () => { rangido(0.03, busEf); setTimeout(() => AC && rangido(0.022, busEf), 260); },
  // v62: o Verde. O assobio dos da Folha (duas notas, a segunda sobe), a chuva (um pedaço de meio segundo que se emenda no outro) e a serra
  assobio: () => { onda({ f: 1500, f2: 1900, dur: 0.22, vol: 0.045, ataque: 0.05 }); onda({ f: 1750, f2: 2500, dur: 0.34, vol: 0.05, ataque: 0.06, quando: 0.26 }); sopro({ dur: 0.5, f: 2200, q: 6, vol: 0.012, ataque: 0.08 }); },
  chuva: (f = 1) => { sopro({ dur: 0.95, f: 3400, q: 0.5, vol: 0.05 * f, ataque: 0.4, pan: 0 }); sopro({ dur: 0.95, f: 700, tipo: 'lowpass', vol: 0.07 * f, ataque: 0.4, pan: 0, grave: true }); graos({ n: Math.round(7 * f), janela: 0.45, f: 2600, vol: 0.03 * f, pan: 0 }); },
  serrote: () => { for (let i = 0; i < 5; i++) { sopro({ dur: 0.3, f: i % 2 ? 1500 : 2100, f2: i % 2 ? 2100 : 1500, q: 2.4, vol: 0.05, ataque: 0.08, quando: i * 0.36 }); onda({ f: i % 2 ? 150 : 190, dur: 0.28, vol: 0.03, tipo: 'sawtooth', corte: 700, ataque: 0.06, quando: i * 0.36 }); } },
  sino: () => { for (let i = 0; i < 3; i++) metal({ f: 520, dur: 2.2, vol: 0.09, brilho: 0.4, quando: i * 0.9 }); },
  lapis: () => { for (let i = 0; i < 4; i++) sopro({ dur: rnd(0.07, 0.13), f: rnd(3000, 3800), f2: 2500, q: 2.2, vol: 0.05, ataque: 0.02, quando: i * 0.12 }); },
  sussurro: () => { for (let i = 0; i < 5; i++) sopro({ dur: 0.07, f: rnd(1400, 2400), q: 4, vol: 0.025, quando: i * 0.09 }); },
  menu: () => { sopro({ dur: 0.012, f: 1900, q: 3, vol: 0.06 }); onda({ f: 950, dur: 0.03, vol: 0.02 }); },
  moeda: () => { for (let i = 0; i < 3; i++) metal({ f: rnd(2400, 3600), dur: 0.18, vol: 0.025, brilho: 0.3, quando: i * rnd(0.04, 0.07) }); },
  nao: () => { tocaOud(50, 0, 0.6, busEf, 0.12); },
  picareta: (min = 'ferro') => {
    sopro({ dur: 0.01, f: 4000, tipo: 'highpass', vol: 0.3 });
    if (min === 'sal') { graos({ n: 12, janela: 0.06, f: 4200, vol: 0.08 }); return; }
    metal({ f: min === 'cobre' ? rnd(1500, 1700) : rnd(1150, 1300), dur: 0.22, vol: 0.06, brilho: 0.6 });
    graos({ n: 10, janela: 0.1, f: 900, vol: 0.08, quando: 0.01 });
    onda({ f: 110, f2: 60, dur: 0.08, vol: 0.2 });
  },
  // ofego: puxa o ar e solta, curto (quando o fôlego acaba)
  ofego: () => { sopro({ dur: 0.22, f: 1100, f2: 1400, q: 1.2, vol: 0.05, ataque: 0.1 }); sopro({ dur: 0.28, f: 800, f2: 600, q: 1.2, vol: 0.06, ataque: 0.05, quando: 0.3 }); },
  // bichos: latido curto, rosnado grave, ganido e a risada da hiena
  late: () => { for (let i = 0; i < 2; i++) { onda({ f: rnd(380, 460), f2: rnd(220, 260), dur: 0.09, vol: 0.18, tipo: 'sawtooth', corte: 1400, quando: i * 0.19 }); sopro({ dur: 0.07, f: 900, q: 1.5, vol: 0.1, quando: i * 0.19 }); } },
  rosna: (grande = false) => { onda({ f: grande ? 55 : 95, f2: grande ? 42 : 80, dur: grande ? 1.2 : 0.7, vol: grande ? 0.4 : 0.22, tipo: 'sawtooth', corte: grande ? 260 : 520, ataque: 0.12 }); sopro({ dur: grande ? 1.1 : 0.6, f: grande ? 220 : 420, tipo: 'lowpass', vol: grande ? 0.3 : 0.12, ataque: 0.1, grave: grande }); },
  ganido: () => { onda({ f: 900, f2: 520, dur: 0.35, vol: 0.12, tipo: 'triangle' }); onda({ f: 700, f2: 380, dur: 0.4, vol: 0.08, tipo: 'triangle', quando: 0.3 }); },
  risada: () => { for (let i = 0; i < 6; i++) onda({ f: rnd(620, 760) - i * 25, f2: rnd(480, 560) - i * 25, dur: 0.11, vol: 0.07 - i * 0.008, tipo: 'sawtooth', corte: 1800, quando: i * 0.13 }); },
  // uivo de hiena ao longe, de noite: dois "uuu-up" que sobem, com o eco do deserto
  uivo: (vol = 1) => { for (let i = 0; i < 2; i++) { onda({ f: 240 + i * 30, f2: 760 + i * 60, dur: 0.95, vol: 0.05 * vol, tipo: 'triangle', ataque: 0.12, quando: i * 1.1 }); onda({ f: 250 + i * 30, f2: 780 + i * 60, dur: 0.95, vol: 0.016 * vol, tipo: 'sine', ataque: 0.12, quando: i * 1.1 + 0.28 }); } },
  // pedra soltando do paredão: grãos secos e o baque
  cascalho: (v = 1) => { graos({ n: 7 + 6 * v | 0, janela: 0.3, f: 1500, vol: 0.06 * v }); if (v > 1) { sopro({ dur: 0.3, f: 180, tipo: 'lowpass', vol: 0.4, grave: true }); sopro({ dur: 0.16, f: 700, q: 0.8, vol: 0.12 }); } },
  // o rádio do Mosteiro: chiado que sobe e desce, com um apito perdido no meio
  interferencia: () => { for (let i = 0; i < 5; i++) sopro({ dur: 0.5, f: rnd(900, 1600), f2: rnd(2200, 3600), q: 3, vol: 0.06, ataque: 0.1, quando: i * 0.32 }); },
  // revoada: um bater de asas que vai embora
  revoada: () => { for (let i = 0; i < 9; i++) sopro({ dur: 0.05, f: rnd(700, 1300), q: 1.2, vol: 0.07 * (1 - i / 11), quando: i * 0.07 + rnd(0, 0.02) }); },
  mordida: () => { sopro({ dur: 0.05, f: 2400, q: 2, vol: 0.12 }); onda({ f: 180, f2: 90, dur: 0.08, vol: 0.2 }); },
  pisada: () => { onda({ f: 50, f2: 30, dur: 0.25, vol: 0.45 }); sopro({ dur: 0.2, f: 300, tipo: 'lowpass', vol: 0.25, grave: true }); },
  forja: () => { for (let i = 0; i < 3; i++) metal({ f: 1050, dur: 0.7, vol: 0.12, quando: i * 0.34 }); sopro({ dur: 0.9, f: 3500, tipo: 'highpass', vol: 0.05, ataque: 0.2, quando: 1.1 }); },
};

// v58: a voz de cada um sai do nome (sempre a mesma), com ajuste à mão para quem mais fala. a cada = uma sílaba a cada tantas letras
const VOZ_PADRAO = { tom: 150, dur: 0.06, ar: 0.5, cada: 3 };
const VOZES = {
  'Mestre Ruço': { tom: 84, dur: 0.1, ar: 0.35, cada: 4, forca: 1.3 }, 'Zuleica': { tom: 232, dur: 0.042, ar: 0.4, cada: 2 }, 'Zuleica, lá de dentro': { tom: 232, dur: 0.042, ar: 0.7, cada: 2 },
  'Dona Celeste': { tom: 188, dur: 0.08, ar: 0.6, cada: 4 }, 'Tonha': { tom: 158, dur: 0.07, ar: 0.3, cada: 3, forca: 1.2 }, 'Ferreiro Bento': { tom: 92, dur: 0.09, ar: 0.3, cada: 4, forca: 1.2 },
  'Velho Anselmo': { tom: 122, dur: 0.1, ar: 0.95, cada: 4 }, 'Lua, a atravessadora': { tom: 176, dur: 0.075, ar: 1, cada: 3, forca: 0.6 }, 'Joca': { tom: 168, dur: 0.05, ar: 0.4, cada: 2 },
  'Velha Joana': { tom: 196, dur: 0.09, ar: 0.9, cada: 4 }, 'Dona Íris': { tom: 214, dur: 0.06, ar: 0.5, cada: 3 }, 'Seu Lauro': { tom: 134, dur: 0.055, ar: 0.6, cada: 3 },
  'O Capataz': { tom: 70, dur: 0.11, ar: 0.4, cada: 4, forca: 1.5 }, 'O Cobrador do Dízimo': { tom: 112, dur: 0.05, ar: 0.2, cada: 3 },
};
export function vozDe(nome, folha = '') {
  const chave = nome + '|' + folha; if (VOZES[chave]) return VOZES[chave];
  if (VOZES[nome]) return VOZES[nome];
  let h = 7; for (const c of nome) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  const a = (h % 97) / 96, b = (h >> 7) % 61 / 60, ela = !/^(Guarda|Sentinela|Cobra)/.test(nome) && /^(Dona|Velha|Irmã|Filha|Moradora|Mestra)|a( |,|$)/.test(nome.split(/[ ,]/).slice(0, 2).join(' ').trim());
  return (VOZES[chave] = { tom: (ela ? 165 : 92) + a * 70, dur: 0.045 + b * 0.05, ar: folha === 'escamado' ? 1.2 : 0.3 + 0.5 * a, cada: 2 + Math.round(b * 2), lata: folha === 'casco' });
}

// ---------- instrumentos da música ----------
const hz = m => 440 * Math.pow(2, (m - 69) / 12);
// alaúde (oud): corda dedilhada por Karplus-Strong, calculada uma vez por nota
const CORDAS = {};
function corda(m) {
  if (CORDAS[m]) return CORDAS[m];
  const sr = AC.sampleRate, n = Math.floor(sr * 2.2), b = AC.createBuffer(1, n, sr), d = b.getChannelData(0);
  const p = Math.round(sr / hz(m)), lin = new Float32Array(p);
  for (let i = 0; i < p; i++) lin[i] = (Math.random() * 2 - 1) * (0.7 + 0.3 * Math.sin(i / p * Math.PI));
  let k = 0;
  for (let i = 0; i < n; i++) {
    const a = lin[k], b2 = lin[(k + 1) % p];
    d[i] = a; lin[k] = (a + b2) * 0.4985; k = (k + 1) % p;
  }
  return (CORDAS[m] = b);
}
function tocaOud(m, quando, vel = 1, dest = busMus, dur = 2) {
  if (!AC) return;
  const t = AC.currentTime + quando, s = AC.createBufferSource(); s.buffer = corda(m);
  const fi = AC.createBiquadFilter(); fi.type = 'lowpass'; fi.frequency.value = 1800 + vel * 1600;
  const corpo = AC.createBiquadFilter(); corpo.type = 'peaking'; corpo.frequency.value = 220; corpo.gain.value = 5;   // caixa de madeira
  const g = AC.createGain(); g.gain.setValueAtTime(0.22 * vel, t); g.gain.setTargetAtTime(0, t + dur * 0.8, dur * 0.25);
  s.connect(fi).connect(corpo).connect(g).connect(dest); s.start(t); s.stop(t + dur + 0.6);
}
// flauta de bambu (ney): seno com sopro de ar e vibrato que chega devagar
function ney(m, quando, dur, vel = 0.5, dest = busMus) {
  if (!AC) return;
  const t = AC.currentTime + quando, f = hz(m), o = AC.createOscillator(), o2 = AC.createOscillator();
  o.type = 'sine'; o2.type = 'triangle'; o.frequency.value = f; o2.frequency.value = f * 2;
  const vib = AC.createOscillator(), vg = AC.createGain(); vib.frequency.value = 5.2; vg.gain.setValueAtTime(0, t); vg.gain.linearRampToValueAtTime(f * 0.012, t + Math.min(dur, 0.8));
  vib.connect(vg); vg.connect(o.frequency); vg.connect(o2.frequency);
  const g = AC.createGain(), g2 = AC.createGain(); g2.gain.value = 0.12;
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.1 * vel, t + 0.18); g.gain.setValueAtTime(0.1 * vel, t + Math.max(0.2, dur - 0.25)); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g); o2.connect(g2).connect(g); g.connect(dest);
  sopro({ dur, f: f * 2.1, q: 3, vol: 0.03 * vel, ataque: 0.15, quando, dest });   // o ar passando
  [o, o2, vib].forEach(x => { x.start(t); x.stop(t + dur + 0.05); });
}
// tambor de moldura: dum (grave, no meio da pele) e tek (seco, na borda)
function tambor(tipo, quando, vel = 1, dest = busMus) {
  if (tipo === 'dum') { onda({ f: 95, f2: 52, dur: 0.38, vol: 0.4 * vel, quando, dest }); sopro({ dur: 0.08, f: 220, tipo: 'lowpass', vol: 0.15 * vel, quando, dest, grave: true }); }
  else if (tipo === 'tek') { sopro({ dur: 0.05, f: 2600, q: 1.2, vol: 0.14 * vel, quando, dest }); onda({ f: 340, f2: 260, dur: 0.05, vol: 0.06 * vel, quando, dest }); }
  else if (tipo === 'ka') sopro({ dur: 0.03, f: 3400, q: 2, vol: 0.06 * vel, quando, dest });
}
// bordão: cordas graves (ré, lá e o ré de cima) que soam juntas, com um batimento lento
let bordao = null;
function ligaBordao() {
  const g = AC.createGain(); g.gain.value = 0;
  const fi = AC.createBiquadFilter(); fi.type = 'lowpass'; fi.frequency.value = 420; fi.Q.value = 0.7;
  for (const [m, d] of [[38, 0], [45, 3], [50, -2]]) { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = hz(m); o.detune.value = d; const v = AC.createGain(); v.gain.value = m === 50 ? 0.35 : 0.6; o.connect(v).connect(fi); o.start(); }
  const lfo = AC.createOscillator(), lg = AC.createGain(); lfo.frequency.value = 0.07; lg.gain.value = 140; lfo.connect(lg).connect(fi.frequency); lfo.start();
  fi.connect(g).connect(busMus);
  bordao = g;
}

// ---------- o compositor ----------
// hijaz em ré: ré, mi bemol, fá sustenido, sol, lá, si bemol, dó
const ESCALA = [0, 1, 4, 5, 7, 8, 10];
const nota = (grau, base = 62) => base + 12 * Math.floor(grau / 7) + ESCALA[((grau % 7) + 7) % 7];
const MUS = { modo: 'silencio', alvo: 'dia', proxFrase: 0, proxBatida: 0, batida: 0, pausaAte: 0, frase: [], grau: 0, bpm: 72, ligada: true, contaFrases: 0, noite: 0, fundo: 0, falas: 0, falaAte: 0, quis: '', quisEm: 0 };
// o palco: onde a melodia do momento toca. Na troca, o velho some devagar com as notas que ainda faltavam, e entra um novo
let palco = null; const saindo = [];
function novoPalco(some) {
  const agora = AC.currentTime;
  if (palco) { palco.gain.setTargetAtTime(0, agora, some / 4); saindo.push([palco, agora + some * 2]); }
  while (saindo.length && saindo[0][1] < agora) saindo.shift()[0].disconnect();
  palco = AC.createGain(); palco.connect(busMus);
}
// ritmos (16 tempos por compasso): maqsum para a luta, baladi pesado para o chefe
const RITMO = {
  luta: ['dum', 'tek', '', 'tek', 'dum', '', 'tek', '', 'dum', 'tek', '', 'tek', 'dum', '', 'tek', 'ka'],
  chefe: ['dum', '', 'dum', 'tek', '', 'tek', 'dum', '', 'dum', '', 'dum', 'tek', '', 'tek', 'dum', 'ka'],
};
// modo: dia, noite, menu, sal, luta, chefe ou o nome de um tema de temas.js. noite (0 a 1) só vale para os temas
// fundo (0 a 1): o quanto se está dentro (a descida da Mina Funda; o olho da Torre)
export function musica(modo, ligada = true, noite = 0, fundo = 0) { MUS.alvo = modo; MUS.ligada = ligada; MUS.noite = noite; MUS.fundo = fundo; }
export const estadoMusica = () => MUS.modo;
function novaFrase(modo) {
  // uma frase: anda por graus vizinhos, às vezes salta, e termina descansando no ré ou no lá
  const lento = ['noite', 'menu', 'sal'].includes(modo), n = modo === 'noite' || modo === 'sal' ? 3 + (Math.random() * 3 | 0) : 5 + (Math.random() * 6 | 0), f = [];
  let g = MUS.grau || (Math.random() < 0.5 ? 0 : 4);
  for (let i = 0; i < n; i++) {
    const r = Math.random();
    g += r < 0.35 ? 1 : r < 0.7 ? -1 : r < 0.82 ? 2 : r < 0.9 ? -2 : 0;
    g = Math.max(-3, Math.min(9, g));
    const dur = lento ? [2, 3, 4][Math.random() * 3 | 0] : [0.5, 0.5, 1, 1, 1.5, 2][Math.random() * 6 | 0];
    f.push([g, dur]);
  }
  const fim = Math.random() < 0.6 ? 0 : 4; f.push([fim, lento ? 4 : 3]);
  MUS.grau = fim;
  return f;
}
function agenda() {
  if (!AC || !bordao) return;
  const agora = AC.currentTime, quer = MUS.ligada ? MUS.alvo : 'silencio';
  if (quer !== MUS.quis) { MUS.quis = quer; MUS.quisEm = agora; }
  if (quer !== MUS.modo) {   // troca de clima: espera a frase acabar, menos na luta, que entra logo
    // entre regiões: só depois de 4 s do lado de lá (andar em cima da divisa não fica trocando), e aí uma some enquanto a outra chega
    const briga = quer === 'luta' || quer === 'chefe', regiao = (TEMAS[quer] || TEMAS[MUS.modo]) && (agora - MUS.quisEm > 4 || MUS.modo === 'luta' || MUS.modo === 'chefe');
    if (briga || MUS.modo === 'silencio' || quer === 'silencio' || regiao || agora > MUS.proxFrase && !TEMAS[quer] && !TEMAS[MUS.modo]) {
      novoPalco(briga || quer === 'silencio' ? 1.2 : 6); MUS.falas = MUS.falaAte = MUS.proxFrase = 0;
      const veio = MUS.modo; MUS.modo = quer; MUS.frase = []; MUS.proxBatida = agora + 0.1;
      MUS.pausaAte = (veio === 'luta' || veio === 'chefe') ? agora + rnd(6, 12) : agora + rnd(1, 4);
      MUS.bpm = { dia: 76, noite: 58, luta: 112, chefe: 124, menu: 66, sal: 50, silencio: 70 }[quer] || TEMAS[quer].bpm;
      if (regiao && !briga) MUS.pausaAte += 3;
    }
  }
  const m = MUS.modo, batida = 60 / MUS.bpm, tema = TEMAS[m];
  // bordão: forte à noite e no menu, presente na luta, leve de dia
  const bv = tema ? (agora < MUS.falaAte ? tema.bordao(MUS.noite, MUS.fundo) : 0) : { dia: 0.05, noite: 0.09, luta: 0.08, chefe: 0.11, menu: 0.08, sal: 0.035, silencio: 0 }[m] || 0;
  bordao.gain.setTargetAtTime(bv, agora, tema ? 2.5 : 1.5);   // nos temas, o bordão chega e vai embora com a fala: no silêncio só sobra o vento
  if (m === 'silencio') return;
  // percussão na luta, com o alaúde batendo um ostinato
  if (m === 'luta' || m === 'chefe') {
    while (MUS.proxBatida < agora + 0.2) {
      const passo = MUS.batida % 16, golpe = RITMO[m][passo], q = Math.max(0, MUS.proxBatida - agora);
      if (golpe) tambor(golpe, q, passo % 4 === 0 ? 1 : 0.75);
      if (m === 'chefe' && passo % 8 === 0) onda({ f: hz(38), dur: batida * 3, vol: 0.12, tipo: 'sawtooth', corte: 300, quando: q, dest: busMus, ataque: 0.05 });
      if (passo % 2 === 0 && Math.random() < 0.6) tocaOud(nota([0, 1, 2, 1, 0, -1, 0, 4][(MUS.batida >> 1) % 8], 50), q, 0.55, busMus, 0.6);
      MUS.proxBatida += batida / 4; MUS.batida++;
    }
    return;
  }
  // melodia: frases com respiro; entre as músicas, silêncio de verdade
  if (agora < MUS.pausaAte || agora < MUS.proxFrase) return;
  if (tema) {   // a região compõe a fala inteira; depois dela, silêncio, e um bem comprido a cada três
    const cena = AC.createGain(); cena.gain.value = tema.volume ? tema.volume(MUS.noite, MUS.fundo) : 1; cena.connect(palco);
    const dura = tema.fala(cena, MUS.noite, MUS.falas++, MUS.fundo);
    MUS.falaAte = agora + dura - 1;
    MUS.proxFrase = agora + dura + rnd(...(MUS.falas % 3 ? tema.pausa : tema.respiro));
    return;
  }
  const frase = novaFrase(m); MUS.contaFrases++;
  if (MUS.contaFrases % 5 === 0) { MUS.pausaAte = agora + rnd(18, 40); return; }   // pausa longa: o deserto também precisa soar
  let t = 0;
  for (const [g, d] of frase) {
    const dur = d * batida;
    if (m === 'sal') { ney(nota(g, 74), t, dur * 0.95, 0.4, palco); if (Math.random() < 0.4) metal({ f: hz(74 + [0, 7, 12][Math.random() * 3 | 0]), dur: 3, vol: 0.02, brilho: 0.3, quando: t, dest: palco }); }   // v53: no branco, flauta alta e um sininho de sal
    else if (m === 'noite' || m === 'menu') ney(nota(g, 62), t, dur * 0.95, 0.55, palco);
    else { tocaOud(nota(g, 62), t, rnd(0.6, 0.95), palco); if (d >= 1.5 && Math.random() < 0.5) tocaOud(nota(g - 7, 62), t + 0.02, 0.4, palco); }   // a nota longa ganha a oitava de baixo
    t += dur;
  }
  if (m === 'dia' && Math.random() < 0.35) tambor('dum', Math.max(0, t - batida), 0.4, palco);
  MUS.proxFrase = agora + t + batida * rnd(2, 6);
}

// ---------- ambiente: vento com rajadas, assobio, fogo estalando, bichos da noite ----------
// v53: a água das Fendas. Calada, só pinga; solta, canta: notas de vidro que respondem umas às outras
let proxGota = 0;
export function agua(t, perto, canta) {
  if (!AC || perto < 0.03 || t < proxGota) return;
  proxGota = t + (canta ? rnd(0.25, 0.9) : rnd(2.5, 6));
  const pan = rnd(-0.5, 0.5), f = canta ? hz([62, 67, 69, 74, 76, 81][Math.random() * 6 | 0]) * 2 : rnd(700, 1100);
  onda({ f: f * 0.8, f2: f, dur: 0.05, vol: 0.05 * perto, dest: busAmb, pan });
  onda({ f, dur: canta ? rnd(0.8, 1.8) : 0.25, vol: (canta ? 0.035 : 0.03) * perto, quando: 0.03, dest: busAmb, pan });
}
let ventoG, assobio, assobioF, fogoG;
function montaAmbiente() {
  const src = AC.createBufferSource(); src.buffer = marrom; src.loop = true;
  const fi = AC.createBiquadFilter(); fi.type = 'lowpass'; fi.frequency.value = 420;
  ventoG = AC.createGain(); ventoG.gain.value = 0;
  src.connect(fi).connect(ventoG).connect(busAmb); src.start();
  const s2 = AC.createBufferSource(); s2.buffer = ruido; s2.loop = true;
  assobioF = AC.createBiquadFilter(); assobioF.type = 'bandpass'; assobioF.frequency.value = 900; assobioF.Q.value = 14;
  assobio = AC.createGain(); assobio.gain.value = 0;
  s2.connect(assobioF).connect(assobio).connect(busAmb); s2.start();
  const s3 = AC.createBufferSource(); s3.buffer = ruido; s3.loop = true;
  const f3 = AC.createBiquadFilter(); f3.type = 'bandpass'; f3.frequency.value = 600; f3.Q.value = 0.6;
  fogoG = AC.createGain(); fogoG.gain.value = 0;
  s3.connect(f3).connect(fogoG).connect(busAmb); s3.start();
  ligaBordao();
}
// urubu ao longe: dois grasnados roucos, de um lado só
function urubu() {
  const pan = rnd(-0.9, 0.9), base = rnd(520, 640);
  for (let i = 0; i < 2; i++) {
    const t = AC.currentTime + i * rnd(0.32, 0.45), o = AC.createOscillator(), b = AC.createBiquadFilter(), g = AC.createGain(), p = AC.createStereoPanner();
    o.type = 'sawtooth'; o.frequency.setValueAtTime(base, t); o.frequency.exponentialRampToValueAtTime(base * 0.72, t + 0.2);
    b.type = 'bandpass'; b.frequency.value = 1300; b.Q.value = 3; p.pan.value = pan;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.025, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.22);
    o.connect(b).connect(g).connect(p).connect(busAmb); o.start(t); o.stop(t + 0.25);
  }
}
// chapa solta rangendo no vento (perto da Ferrugem)
function rangido(vol, dest = busAmb) {
  const t = AC.currentTime, o = AC.createOscillator(), b = AC.createBiquadFilter(), g = AC.createGain();
  o.type = 'square'; const f = rnd(90, 140); o.frequency.setValueAtTime(f, t); o.frequency.linearRampToValueAtTime(f * rnd(1.3, 1.7), t + 0.9);
  b.type = 'bandpass'; b.frequency.value = 900; b.Q.value = 6;
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.3); g.gain.exponentialRampToValueAtTime(0.0001, t + 1.0);
  o.connect(b).connect(g).connect(dest); o.start(t); o.stop(t + 1.05);
}
let rajada = 0, proxGrilo = 0, proxUrubu = 40, proxRangido = 10;
// v58: o som de cada lugar. Poucos sons soltos, em lados variados e com pausas longas: de olhos fechados dá para saber onde está.
// [intervalo mínimo, máximo, o som (v = o quanto está perto; n = noite)]
const la = () => ({ dest: busAmb, pan: rnd(-0.8, 0.8) });
const ave = (f, n, v) => { const p = la(); for (let i = 0; i < n; i++) onda({ f: f * rnd(0.95, 1.1), f2: f * rnd(1.15, 1.4), dur: 0.07, vol: 0.016 * v, quando: i * 0.12, ...p }); };
const vozes = (n, v) => { const p = la(), tom = rnd(95, 210); for (let i = 0; i < n; i++) onda({ f: tom * rnd(0.88, 1.15), f2: tom * rnd(0.85, 1.05), dur: rnd(0.06, 0.13), vol: 0.02 * v, tipo: 'sawtooth', corte: 520, ataque: 0.02, quando: i * rnd(0.13, 0.17), ...p }); };
const LUGARES = {
  bar: [[0.7, 2.2, v => vozes(3 + Math.random() * 5 | 0, v)], [4, 11, v => metal({ f: rnd(2300, 3100), dur: 0.22, vol: 0.016 * v, brilho: 0.3, ...la() })], [14, 34, v => { const p = la(); for (let i = 0; i < 5; i++) onda({ f: rnd(180, 250), f2: rnd(140, 180), dur: 0.09, vol: 0.026 * v, tipo: 'sawtooth', corte: 800, quando: i * 0.14, ...p }); }], [9, 22, v => onda({ f: 130, f2: 85, dur: 0.09, vol: 0.05 * v, tipo: 'triangle', ...la() })]],
  forja: [[3.5, 9, v => { const n = 2 + Math.random() * 3 | 0, p = { dest: busAmb, pan: rnd(-0.2, 0.2) }; for (let i = 0; i < n; i++) metal({ f: rnd(980, 1080), dur: 0.5, vol: 0.05 * v, brilho: 0.7, quando: i * 0.42, ...p }); }], [12, 26, v => sopro({ dur: 1.4, f: 3600, tipo: 'highpass', vol: 0.02 * v, ataque: 0.05, ...la() })]],
  casa: [[14, 40, v => rangido(0.007 * v)], [20, 50, v => onda({ f: 120, f2: 80, dur: 0.07, vol: 0.03 * v, tipo: 'triangle', ...la() })]],
  cidade: [[2.5, 8, (v, n) => n < 0.6 && vozes(2 + Math.random() * 4 | 0, v * 0.6)], [16, 45, (v, n) => n < 0.6 && metal({ f: rnd(700, 1000), dur: 0.3, vol: 0.012 * v, ...la() })], [30, 80, (v, n) => { const p = la(); for (let i = 0; i < 2 + Math.random() * 2; i++) onda({ f: 400, f2: 260, dur: 0.09, vol: 0.018 * v, tipo: 'sawtooth', corte: 900, quando: i * 0.24, ...p }); }], [12, 30, (v, n) => n < 0.3 && ave(1900, 3, v)]],
  oasis: [[0.8, 2.6, v => { const f = rnd(500, 900); onda({ f, f2: f * 1.5, dur: 0.07, vol: 0.022 * v, ...la() }); }], [5, 14, (v, n) => n > 0.5 ? onda({ f: 190, f2: 150, dur: 0.22, vol: 0.03 * v, tipo: 'square', corte: 700, ...la() }) : ave(2500, 4, v)], [7, 18, v => sopro({ dur: 1.6, f: 3400, q: 0.6, vol: 0.014 * v, ataque: 0.7, ...la() })]],
  verde: [[0.35, 1.3, (v, n) => { const p = la(), f = rnd(3600, 6200); for (let i = 0; i < 5; i++) onda({ f, dur: 0.03, vol: 0.009 * v * (0.6 + 0.6 * n), quando: i * 0.045, ...p }); }], [3, 9, (v, n) => n < 0.5 ? ave(rnd(1500, 2700), 2 + Math.random() * 4 | 0, v) : onda({ f: 170, f2: 130, dur: 0.3, vol: 0.035 * v, tipo: 'square', corte: 600, ...la() })], [6, 16, v => sopro({ dur: 1.8, f: 3000, q: 0.5, vol: 0.018 * v, ataque: 0.8, ...la() })]],
  canions: [[18, 45, v => graos({ n: 5, janela: 0.5, f: 1500, vol: 0.03 * v, ...la() })], [14, 34, v => sopro({ dur: 2.6, f: 320, f2: 520, q: 9, vol: 0.05 * v, ataque: 1.2, ...la() })]],
  cinzas: [[5, 14, v => graos({ n: 2, janela: 0.1, f: 2400, vol: 0.02 * v, ...la() })], [20, 50, v => onda({ f: 48, f2: 34, dur: 2.4, vol: 0.09 * v, ataque: 0.9, ...la() })]],
  baia: [[14, 36, v => { const p = la(); onda({ f: 92, f2: 74, dur: 1.5, vol: 0.035 * v, tipo: 'sawtooth', corte: 420, ataque: 0.4, ...p }); }], [22, 55, v => metal({ f: rnd(300, 420), dur: 1.6, vol: 0.012 * v, brilho: 0.2, ...la() })]],
  tempestade: [[9, 24, v => sopro({ dur: 2.8, f: 90, tipo: 'lowpass', vol: 0.4 * v, ataque: 0.5, grave: true, ...la() })]],
  dunas: [[45, 100, v => onda({ f: 74, f2: 68, dur: 4, vol: 0.04 * v, ataque: 1.6, ...la() })]],   // quase silêncio: só a duna que canta, de muito em muito tempo
  sal: [[8, 22, v => graos({ n: 3, janela: 0.3, f: 5200, vol: 0.016 * v, ...la() })]],
  tunel: [[3, 9, v => { const f = rnd(700, 1100), p = la(); onda({ f, f2: f * 0.8, dur: 0.2, vol: 0.03 * v, ...p }); }], [16, 40, v => graos({ n: 5, janela: 0.3, f: 1300, vol: 0.03 * v, ...la() })], [24, 60, v => metal({ f: rnd(240, 330), dur: 1.4, vol: 0.02 * v, brilho: 0.2, ...la() })]],
};
export const LUGARES_COM_SOM = Object.keys(LUGARES);
const FECHADO = { bar: 1, forja: 1, casa: 1, tunel: 1, gruta: 1 }, SEM_GRILO = { ...FECHADO, dunas: 1, sal: 1, cinzas: 1, tempestade: 1 };
let lugarV = '', proxLugar = [];
function somDoLugar(t, lugar, v, noite) {
  const L = LUGARES[lugar];
  if (lugar !== lugarV) { lugarV = lugar; proxLugar = L ? L.map(([a, b]) => t + rnd(0.2, Math.min(4, b))) : []; }
  if (L && v > 0.03) L.forEach(([a, b, toca], i) => { if (t > proxLugar[i]) { proxLugar[i] = t + rnd(a, b); toca(v, noite); } });
}
export function ambiente(t, vVento, vFogo, noite = 0, ferrugem = 0, lugar = '', perto = 1) {
  if (!AC) return;
  somDoLugar(t, lugar, perto, noite);
  if (lugar === 'dunas') vVento *= 0.55; else if (FECHADO[lugar] && perto > 0.8) vVento *= 0.35;
  rajada = Math.max(0, Math.min(1, rajada * 0.995 + (Math.random() - 0.5) * 0.02 + (Math.random() < 0.002 ? 0.6 : 0)));
  const v = vVento * (0.6 + 0.4 * Math.sin(t * 0.23) + rajada);
  ventoG.gain.setTargetAtTime(v * 2.2, AC.currentTime, 0.4);
  assobio.gain.setTargetAtTime(v * 0.25 * rajada, AC.currentTime, 0.6);
  assobioF.frequency.setTargetAtTime(700 + 600 * Math.sin(t * 0.17) + rajada * 400, AC.currentTime, 0.8);
  fogoG.gain.setTargetAtTime(vFogo * 0.4, AC.currentTime, 0.3);
  if (vFogo > 0.01 && Math.random() < vFogo * 3) graos({ n: 2, janela: 0.02, f: rnd(1500, 4000), vol: vFogo * 1.6, dest: busAmb });   // estalos
  if (noite < 0.3 && !SEM_GRILO[lugar] && lugar !== 'verde' && t > proxUrubu) { proxUrubu = t + rnd(45, 110); urubu(); }
  if (ferrugem > 0.05 && t > proxRangido) { proxRangido = t + rnd(6, 16); rangido(0.02 * ferrugem * (0.5 + rajada)); }
  if (noite > 0.5 && !SEM_GRILO[lugar] && t > proxGrilo) {   // grilos do deserto: pulsos rápidos e agudos, de longe
    proxGrilo = t + rnd(0.6, 3);
    const f = rnd(4200, 5200), pan = rnd(-0.8, 0.8);
    for (let i = 0; i < 3 + (Math.random() * 4 | 0); i++) onda({ f, dur: 0.025, vol: 0.012 * noite, quando: i * 0.05, dest: busAmb, pan });
  }
}
