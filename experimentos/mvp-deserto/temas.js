// Rahal, mini jogo: a música de cada região. Compõe na hora com os instrumentos do som.js (alaúde, flauta, tambor, bordão) mais
// uns poucos daqui. Sem arquivo de áudio. O som.js cuida da troca suave, da luta na frente e do silêncio entre as falas.
// O que prende tudo no mesmo mundo: a mesma escala (hijaz em ré), o mesmo bordão e O CHAMADO, seis notas que toda região
// diz do jeito dela (salta uma quinta, sobe um passinho e desce até em casa).
export const CHAMADO = [0, 4, 5, 2, 1, 0];
const rnd = (a, b) => a + Math.random() * (b - a), um = l => l[Math.random() * l.length | 0], chance = p => Math.random() < p;

// k = instrumentos do som.js; P = para onde esta fala toca (some sozinho na troca de tema)
let k = null;
export function ligaTemas(instrumentos) { k = instrumentos; }

// ---------- instrumentos daqui ----------
// um canto do palco: posição, e longe = abafado e baixo, como quem toca atrás das árvores
function canto(P, pan, longe = 0) {
  const p = k.AC().createStereoPanner(), f = k.AC().createBiquadFilter(), g = k.AC().createGain();
  p.pan.value = pan; f.type = 'lowpass'; f.frequency.value = 9000 * Math.pow(0.12, longe); g.gain.value = 1 - 0.5 * longe;
  p.connect(f).connect(g).connect(P); return p;
}
// tábuas de madeira afinadas: o toque seco, a nota redonda e curta
function madeira(P, m, quando, vel) {
  const f = k.hz(m);
  k.onda({ f, dur: 1.5 - (m - 50) * 0.018, vol: 0.13 * vel, ataque: 0.003, quando, dest: P });
  k.onda({ f: f * 3.93, dur: 0.13, vol: 0.035 * vel, ataque: 0.002, quando, dest: P });
  k.sopro({ dur: 0.025, f: 1300, q: 1.5, vol: 0.03 * vel, quando, dest: P });
}
// rabeca rouca: corda de arco grave, uma voz só que escorrega de uma nota para a outra. notas = [[midi, segundos]...]
function rabeca(P, notas, quando, vel) {
  const AC = k.AC(), t = AC.currentTime + quando, total = notas.reduce((s, n) => s + n[1], 0), fim = t + total + 1.2;
  const g = AC.createGain(), corta = AC.createBiquadFilter(), caixa = AC.createBiquadFilter(), nariz = AC.createBiquadFilter();
  corta.type = 'lowpass'; corta.frequency.value = 1500; corta.Q.value = 0.5;
  caixa.type = 'peaking'; caixa.frequency.value = 290; caixa.gain.value = 6; caixa.Q.value = 1.2;
  nariz.type = 'peaking'; nariz.frequency.value = 950; nariz.gain.value = 5; nariz.Q.value = 2;
  const treme = AC.createOscillator(), quanto = AC.createGain(); treme.frequency.value = 4.6; quanto.gain.value = 9; treme.connect(quanto);
  const vozes = [-5, 6].map(d => { const o = AC.createOscillator(); o.type = 'sawtooth'; o.detune.value = d; quanto.connect(o.detune); o.connect(caixa); return o; });
  caixa.connect(nariz).connect(corta).connect(g).connect(P);
  g.gain.setValueAtTime(0, t);
  let q = t;
  notas.forEach(([m, d], i) => {
    const f = k.hz(m);
    for (const o of vozes) if (i) o.frequency.setTargetAtTime(f, q, 0.07); else o.frequency.setValueAtTime(f, t);
    g.gain.setTargetAtTime(0.05 * vel, q, i ? 0.25 : 0.55);                       // o arco enche a nota...
    g.gain.setTargetAtTime(0.022 * vel, q + d * 0.62, d * 0.2);                  // ...e alivia antes da próxima
    k.sopro({ dur: d, f: k.hz(m) * 5, q: 1.4, vol: 0.011 * vel, ataque: Math.min(0.5, d * 0.4), quando: q - AC.currentTime, dest: P });   // o arco raspando
    q += d;
  });
  g.gain.setTargetAtTime(0, q, 0.3);
  for (const o of [...vozes, treme]) { o.start(t); o.stop(fim); }
}
// ferro batido longe: o tranco e a chapa que fica soando, meio desafinada
function ferro(P, quando, vel) {
  k.metal({ f: 146.8 * um([1, 1, 1.06]), dur: 2.6, vol: 0.05 * vel, brilho: 0.25, quando, dest: P });
  k.onda({ f: 73, f2: 55, dur: 0.5, vol: 0.12 * vel, quando, dest: P });
}
// cítara: cordas de metal dedilhadas, claras, com a corda dobrada que quase bate
function citara(P, m, quando, vel) {
  const f = k.hz(m);
  k.onda({ f, dur: 1.7, vol: 0.055 * vel, tipo: 'triangle', ataque: 0.002, quando, dest: P });
  k.onda({ f: f * 1.003, dur: 1.3, vol: 0.035 * vel, tipo: 'sawtooth', corte: 2600, ataque: 0.002, quando, dest: P });
  k.onda({ f: f * 3, dur: 0.35, vol: 0.012 * vel, ataque: 0.002, quando, dest: P });
}
// vidro: nota fria que nasce devagar e custa a morrer
function vidro(P, m, quando, dur, vel) {
  const f = k.hz(m);
  k.onda({ f, dur, vol: 0.05 * vel, ataque: 0.12, quando, dest: P });
  k.onda({ f: f * 2.004, dur: dur * 0.7, vol: 0.014 * vel, ataque: 0.05, quando, dest: P });
  k.onda({ f: f * 2.76, dur: dur * 0.35, vol: 0.009 * vel, ataque: 0.01, quando, dest: P });
}
// vozes sem palavra: garganta grave passando por um "ô" fechado. notas = [[midi, segundos]...]
function coro(P, notas, quando, vel) {
  const AC = k.AC(), t = AC.currentTime + quando, total = notas.reduce((s, n) => s + n[1], 0), g = AC.createGain();
  const treme = AC.createOscillator(), quanto = AC.createGain(); treme.frequency.value = 4.1; quanto.gain.value = 12; treme.connect(quanto);
  const bocas = [[380, 4, 1], [760, 6, 0.55], [2400, 7, 0.06]].map(([f, q, v]) => { const b = AC.createBiquadFilter(), a = AC.createGain(); b.type = 'bandpass'; b.frequency.value = f; b.Q.value = q; a.gain.value = v; b.connect(a).connect(g); return b; });
  const vozes = [-11, 2, 9].map(d => { const o = AC.createOscillator(); o.type = 'sawtooth'; o.detune.value = d; quanto.connect(o.detune); bocas.forEach(b => o.connect(b)); return o; });
  g.connect(P); g.gain.setValueAtTime(0, t); let q = t;
  notas.forEach(([m, d], i) => {
    for (const o of vozes) if (i) o.frequency.setTargetAtTime(k.hz(m), q, 0.12); else o.frequency.setValueAtTime(k.hz(m), t);
    g.gain.setTargetAtTime(0.085 * vel, q, i ? 0.4 : 0.8); g.gain.setTargetAtTime(0.045 * vel, q + d * 0.65, d * 0.2); q += d;
  });
  g.gain.setTargetAtTime(0, q, 0.6);
  for (const o of [...vozes, treme]) { o.start(t); o.stop(t + total + 3); }
}
// baque: a bomba embaixo do chão, e a válvula que fecha logo depois
function baque(P, quando, vel) {
  k.onda({ f: 66, f2: 38, dur: 0.75, vol: 0.3 * vel, ataque: 0.012, quando, dest: P });
  k.onda({ f: 132, f2: 84, dur: 0.3, vol: 0.07 * vel, tipo: 'triangle', quando, dest: P });
  k.sopro({ dur: 0.5, f: 240, tipo: 'lowpass', vol: 0.12 * vel, ataque: 0.02, grave: true, quando, dest: P });
  k.metal({ f: 118, dur: 0.8, vol: 0.012 * vel, brilho: 0.15, quando: quando + 0.55, dest: P });
}
// sopro comprido: enche em sobe segundos e esvazia em desce. (O sopro do som.js só tem 2 s de ruído; este dá a volta.)
function folego(P, quando, sobe, desce, f, f2, vel) {
  const AC = k.AC(), t = AC.currentTime + quando, s = AC.createBufferSource(), b = AC.createBiquadFilter(), g = AC.createGain();
  s.buffer = k.ruido(); s.loop = true; b.type = 'bandpass'; b.Q.value = 1.1;
  b.frequency.setValueAtTime(f, t); b.frequency.linearRampToValueAtTime(f2, t + sobe); b.frequency.linearRampToValueAtTime(f, t + sobe + desce);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel, t + sobe); g.gain.linearRampToValueAtTime(vel * 0.3, t + sobe + desce * 0.5); g.gain.linearRampToValueAtTime(0, t + sobe + desce);
  s.connect(b).connect(g).connect(P); s.start(t, Math.random() * 1.5); s.stop(t + sobe + desce + 0.05);
}
// a duna que canta: duas notas graves quase iguais, que batem uma na outra
function areia(P, quando, dur, vel) {
  for (const [f, v] of [[73.4, 1], [74.6, 0.8], [146.8, 0.35], [148.1, 0.25]]) k.onda({ f, dur, vol: 0.05 * v * vel, tipo: 'triangle', ataque: dur * 0.45, quando, dest: P });
  folego(P, quando, dur * 0.5, dur * 0.5, 280, 420, 0.012 * vel);
}
const canta = (P, graus, tempos, bt, quando, base, vel) => { let t = quando; graus.forEach((g, i) => { const d = tempos[i] * bt * rnd(0.94, 1.08); k.ney(k.nota(g, base), t, d * 0.97, vel, P); t += d; }); return t; };

// ---------- os temas ----------
// volume = para todas as regiões soarem da mesma altura; bpm; bordao(noite) = quanto do bordão grave; pausa = silêncio depois de cada fala; respiro = silêncio longo a cada três falas
// fala(P, noite, n, fundo) compõe uma fala no palco P e devolve quantos segundos ela dura. n conta as falas desde a chegada.
// fundo (0 a 1) é o quanto se está dentro: no norte, a descida da Mina; na Torre, o olho calmo e a Torre por dentro.
export const TEMAS = {
  // O Verde: as mesmas sete notas, mas descansando no sol em vez do ré: o deserto com água dentro.
  verde: {
    bpm: 66, bordao: n => 0.012 + 0.03 * n, pausa: [6, 14], respiro: [24, 45],
    fala(P, noite, n) {
      const bt = 60 / 66;
      if (noite > 0.55) {
        // noite: duas madeiras graves que se respondem de lados opostos, flauta baixa, e às vezes um vaga-lume
        const esq = canto(P, -0.55), dir = canto(P, 0.55, 0.35), meio = canto(P, rnd(-0.15, 0.15), 0.15), total = rnd(17, 21);
        for (let t = 0.2; t < total - 2; t += rnd(2.7, 4)) { madeira(esq, k.nota(-4, 62), t, rnd(0.75, 0.95)); madeira(esq, k.nota(-3, 62), t + 0.34, 0.5); if (chance(0.65)) madeira(dir, k.nota(um([-7, -2]), 62), t + rnd(1.1, 1.6), 0.8); }
        const inteiro = n % 2 === 0;
        const [g, d] = inteiro ? [[-4, 0, 1, -2, -3, -4], [2.5, 1.5, 2, 1.5, 1.5, 4]] : um([[[0, 1, -2], [2.5, 2.5, 5]], [[-2, -3, -4], [2, 3, 5]], [[-4, -2, 0, -3], [2, 2, 3, 5]]]);
        canta(meio, g, d, bt, 2.6, 62, 0.72);
        for (let i = 0; i < 2 + Math.random() * 2; i++) k.onda({ f: k.hz(k.nota(um([10, 12, 14]), 74)), dur: rnd(2.5, 3.5), vol: 0.007, ataque: 0.9, quando: rnd(3, total - 3), dest: P, pan: rnd(-0.8, 0.8) });
        return total;
      }
      // dia: uma rodinha de cinco notas na madeira, que nasce do silêncio, falha aqui e ali e se desfaz
      const passo = bt / 2, voltas = 5 + (Math.random() * 3 | 0), roda = um([[3, 5, 7, 9, 8], [3, 7, 5, 10, 9], [5, 3, 7, 8, 7]]), so = n % 3 === 1;
      const esq = canto(P, -0.35), dir = canto(P, 0.4, 0.15), passos = voltas * 5;
      for (let i = 0; i < passos; i++) {
        const forca = Math.sin(Math.PI * (i + 1.5) / (passos + 2));                // cresce e some
        if (chance(i % 5 ? 0.24 : 0.06)) continue;                                  // nota que falta: a roda nunca fica igual
        madeira(i % 2 ? dir : esq, k.nota(roda[i % 5], 62), i * passo + rnd(0, 0.025), (0.3 + 0.6 * forca) * (i % 5 ? 0.75 : 1));
        if (i % 10 === 0) madeira(esq, k.nota(roda[0] - 7, 62), i * passo, 0.55 * forca + 0.2);
      }
      let fim = passos * passo;
      if (!so) {   // a flauta diz o chamado; alguém escondido responde o fim dele, mais longe
        const t = canta(canto(P, -0.15), ...(n % 3 ? um([[[7, 8, 5, 3], [2, 1.5, 1.5, 3]], [[5, 4, 5, 7, 4], [1, 1, 1.5, 2, 3]]]) : [[3, 7, 8, 5, 4, 3], [2, 1, 1.5, 1, 1, 3]]), bt, passo * 10, 62, 0.72);
        fim = Math.max(fim, canta(canto(P, um([-0.8, 0.8]), 0.8), chance(0.5) ? [5, 4, 3] : [7, 8, 7], [1, 1, 3], bt, t + bt * rnd(0.6, 1.4), 74, 0.7));
      }
      return fim;
    },
  },
  // As Cinzas: grave e raspado. O chamado começa e não chega em casa: para no mi bemol, um passo antes do ré.
  cinzas: {
    bpm: 48, bordao: n => 0.045 + 0.01 * n, pausa: [8, 18], respiro: [28, 50],
    fala(P, noite, n) {
      const bt = 60 / 48, inteiro = n % 2 === 0;
      if (noite > 0.55) {
        // noite: a forja parou. A rabeca sozinha, mais aguda e fraca, e um alaúde grave como sino de casa vazia
        const frase = inteiro ? [[0, 2.6], [4, 2.2], [5, 1.7], [4, 1.3], [2, 1.8], [1, 5]] : um([[[5, 2.4], [4, 2], [1, 5]], [[2, 2], [1, 1.6], [2, 1.4], [-1, 5]], [[7, 3], [5, 2], [4, 1.6], [1, 5]]]);
        rabeca(canto(P, -0.2, 0.2), frase.map(([g, d]) => [k.nota(g, 62), d * rnd(0.95, 1.1)]), 2.4, 0.8);
        const total = 3 + frase.reduce((s, f) => s + f[1], 0) * 1.05;
        for (let t = 0; t < total - 1; t += bt * um([4, 5, 6])) k.oud(k.nota(0, 38), t, 0.75, canto(P, 0.35, 0.2), 2.2);
        return total;
      }
      // dia: tambor surdo e ferro batido, num andar manco que perde passada; por cima, a rabeca
      const comp = 4 + (Math.random() * 2 | 0), longe = canto(P, 0.45, 0.45), chao = canto(P, 0, 0.1);
      for (let c = 0; c < comp; c++) {
        const t = c * 4 * bt, v = c === 0 || c === comp - 1 ? 0.6 : 0.95;
        k.tambor('dum', t, 0.62 * v, chao); if (chance(0.55)) k.tambor('dum', t + bt * 0.5, 0.32 * v, chao);
        if (chance(0.85)) ferro(longe, t + 2 * bt + rnd(0, 0.04), v); if (chance(0.4)) ferro(longe, t + 3 * bt + rnd(0, 0.05), 0.5 * v);
      }
      const frase = inteiro ? [[0, 3], [4, 2.2], [5, 1.8], [2, 1.6], [1, 5]] : um([[[-3, 2.4], [1, 2], [0, 1.4], [1, 4.5]], [[2, 2.2], [1, 2.2], [-1, 4.8]], [[4, 2], [2, 1.6], [4, 1.4], [1, 5]]]);
      rabeca(canto(P, -0.25), frase.map(([g, d]) => [k.nota(g, 50), d * rnd(0.95, 1.08)]), 3 * bt, 1.35);
      return Math.max(comp * 4 * bt, 3 * bt + frase.reduce((s, f) => s + f[1], 0) * 1.05);
    },
  },
  // Os Cânions: alguém toca sozinho e a parede devolve o fim da frase, mais fraco, do outro lado.
  canions: {
    bpm: 62, bordao: n => 0.022 + 0.02 * n, volume: (n, f) => n > 0.55 ? 0.9 : 1.55, pausa: [8, 17], respiro: [26, 48],
    fala(P, noite, n) {
      const bt = 60 / 62, lado = chance(0.5) ? 1 : -1, perto = canto(P, -0.3 * lado), parede = canto(P, 0.75 * lado, 0.55), fundo = canto(P, -0.6 * lado, 0.95), escuro = noite > 0.55;
      const [g, d] = n % 3 === 0 ? [CHAMADO, [1, 1, 2, 0.5, 1, 3]] : um([[[7, 5, 4, 5, 4], [1.5, 0.5, 1, 0.5, 3]], [[4, 7, 8, 7, 5, 4], [0.5, 1, 1.5, 0.5, 1, 3]], [[0, 1, 2, 4, 2, 1, 0], [0.5, 0.5, 1, 1.5, 0.5, 1, 3]]]);
      const toca = (C, i0, t, vel) => {   // toca a frase a partir da nota i0
        for (let i = i0; i < g.length; i++) {
          const s = d[i] * bt * (escuro ? 1.5 : 1) * rnd(0.96, 1.06);
          if (escuro) k.ney(k.nota(g[i], 50), t, s * 0.96, vel * 1.15, C);
          else { k.oud(k.nota(g[i], 62), t, vel, C, 2.4); if (d[i] >= 1.5 && i0 === 0) k.oud(k.nota(g[i] - 7, 62), t + 0.03, vel * 0.6, C, 2.4); }
          t += s;
        }
        return t;
      };
      const fim = toca(perto, 0, 0.3, 0.95), atraso = escuro ? 2.6 : 1.1;
      const volta = toca(parede, g.length - 3, fim - d[g.length - 1] * bt * (escuro ? 0.9 : 0.6) + atraso, 0.8);
      const resto = toca(fundo, g.length - 2, volta - 0.5 * bt + atraso, 0.65);
      if (!escuro && chance(0.7)) { k.tambor('dum', 0.3, 0.55, perto); k.tambor('dum', 0.3 + atraso, 0.3, parede); }
      return resto;
    },
  },
  // A Arca: tudo no compasso, sem uma nota fora do lugar. Os acordes são ré maior, sol e dó menores, e o sininho diz o chamado por cima.
  arca: {
    bpm: 84, bordao: n => 0.008, volume: (n, f) => n > 0.55 ? 2.3 : 1.7, pausa: [7, 14], respiro: [24, 42],
    fala(P, noite, n) {
      const escuro = noite > 0.55, passo = escuro ? 0.42 : 0.357, casa = escuro ? 0.5 : 0, corda = canto(P, escuro ? 0.45 : -0.2, casa), sino = canto(P, escuro ? 0.5 : 0.3, casa);
      const RE = [0, 2, 4, 7, 4, 2], SOL = [0, 3, 5, 7, 5, 3], DO = [-1, 1, 3, 6, 3, 1], VOLTA = [0, 4, 2, 4, 7, 4];
      const comp = [RE, RE, SOL, n % 3 === 1 ? VOLTA : RE, DO, RE, SOL, RE], canto_ = [0, 4, 5, 2, 1, 0], soSino = n % 3 === 2;
      comp.forEach((c, b) => {
        const t = b * 6 * passo;
        if (!soSino) c.forEach((g, i) => { if (escuro && chance(0.38)) return; if (b === 7 && i > 3) return; citara(corda, k.nota(g, 62), t + i * passo, (i === 0 ? 0.95 : i % 2 ? 0.55 : 0.7)); });
        if (!escuro && !soSino && b % 2 === 0) citara(corda, k.nota(c[0] - 7, 62), t, 0.7);
        if (b < 6 && !(escuro && chance(0.3))) {
          k.metal({ f: k.hz(k.nota(canto_[b], 74)), dur: 2.2, vol: soSino ? 0.045 : 0.035, brilho: 0.12, quando: t, dest: sino });
          if (b % 2 && !escuro) k.metal({ f: k.hz(k.nota(canto_[b] + 2, 74)), dur: 1.4, vol: 0.018, brilho: 0.1, quando: t + 3 * passo, dest: sino });
        }
      });
      return (soSino ? 6 : 8) * 6 * passo + 1;
    },
  },
  // As Dunas: quase nada. Uma nota comprida lá longe, a areia que canta, e muito vazio em volta.
  dunas: {
    bpm: 40, bordao: () => 0, volume: (n, f) => n > 0.55 ? 1.6 : 1, pausa: [16, 32], respiro: [45, 80],
    fala(P, noite, n) {
      if (noite > 0.55) {
        // noite: alguém dedilha perto de uma fogueira que não se vê; às vezes, dois baques lá embaixo
        const fogo = canto(P, um([-0.6, 0.6]), 0.4), g = n % 2 ? um([[0, 1, 0], [5, 4, 2, 1], [4, 2, 4]]) : [0, 4, 5, 4]; let t = 0.4;
        g.forEach((x, i) => { k.oud(k.nota(x, 62), t, 0.95, fogo, 2.4); if (!i) k.oud(k.nota(x - 7, 62), t + 0.04, 0.55, fogo, 2.4); t += rnd(1.3, 2.4); });
        if (n % 2 === 1 || chance(0.25)) { k.onda({ f: 58, f2: 34, dur: 1.3, vol: 0.2, ataque: 0.05, quando: t + 1, dest: P }); k.onda({ f: 54, f2: 32, dur: 1.5, vol: 0.14, ataque: 0.05, quando: t + 2.3, dest: P }); t += 3.5; }
        return t + 1.5;
      }
      const longe = canto(P, rnd(-0.7, 0.7), 0.5), a = rnd(4.5, 6.5), b = rnd(5, 7);
      if (chance(0.6) || n === 0) areia(P, 0, a + b + 3, 0.9);
      const [x, y] = n % 2 ? um([[5, 4], [1, 0], [7, 5]]) : [0, 4];   // só a primeira passada do chamado: a quinta que sobe
      k.ney(k.nota(x, 62), 1.6, a, 0.8, longe); if (n % 3 !== 2) k.ney(k.nota(y, 62), 1.6 + a, b, 0.75, longe);
      return 1.6 + a + b;
    },
  },
  // O norte do sal: a flauta e o sininho do Sal Branco, mais lentos e mais vazios, com vidro. Descendo a Mina, tudo desce junto.
  norte: {
    bpm: 44, bordao: (n, f) => 0.008 + 0.012 * n + 0.03 * f, volume: (n, f) => f > 0.15 ? 1.2 : n > 0.55 ? 2 : 1.4, pausa: [11, 22], respiro: [32, 58],
    fala(P, noite, n, fundo) {
      const bt = 60 / 44, dentro = fundo > 0.15, base = 74 - 12 * Math.round(fundo * 2), esq = canto(P, -0.5, 0.1 + 0.3 * fundo), dir = canto(P, 0.5, 0.1 + 0.3 * fundo);
      const g = n % 2 === 0 ? CHAMADO : um([[7, 5, 4], [5, 4, 1, 0], [0, 2, 1]]);
      if (noite > 0.55 || dentro) {
        // só vidro: cada nota de um lado, uma quinta por baixo de vez em quando, e o grave que cresce com a fundura
        let t = 0.3;
        g.forEach((x, i) => { vidro(i % 2 ? dir : esq, k.nota(x, base), t, 5.5, 0.85 + 0.5 * fundo); if (i % 3 === 0) vidro(i % 2 ? esq : dir, k.nota(x - 3, base), t + 0.15, 5, 0.45); t += bt * rnd(1.4, 2.1); });
        if (dentro) k.onda({ f: 73.4, dur: t, vol: 0.05 + 0.06 * fundo, tipo: 'triangle', ataque: t * 0.4, dest: P });
        return t + 3;
      }
      const flauta = canto(P, rnd(-0.2, 0.2), 0.15), d = g.map((_, i) => i === g.length - 1 ? 3.5 : um([1.5, 2, 2]));
      const fim = canta(flauta, g, d, bt, 0.3, 74, 0.45); let t = 0.3;
      g.forEach((x, i) => { if (i % 2 === 0) vidro(i % 4 ? dir : esq, k.nota(x - 3, 74), t + 0.1, 4.5, 0.4); if (chance(0.3)) k.metal({ f: k.hz(74 + um([0, 7, 12])), dur: 3, vol: 0.018, brilho: 0.3, quando: t, dest: dir }); t += d[i] * bt; });
      return fim;
    },
  },
  // A Torre: o vento respira, a máquina bate, quatro notas descem e param. No olho calmo, o chamado quase inteiro: falta a última nota.
  torre: {
    bpm: 50, bordao: (n, f) => 0.05 - 0.02 * f, volume: (n, f) => f > 0.5 ? 1 : n > 0.55 ? 1.25 : 0.9, pausa: [9, 18], respiro: [28, 50],
    fala(P, noite, n, fundo) {
      const meio = canto(P, 0), bt = 60 / 50;
      if (fundo > 0.5) {
        const g = CHAMADO.slice(0, 5), d = [3.4, 3, 3.4, 2.6, 5.5]; let t = 0.6;
        if (noite > 0.55) coro(meio, g.map((x, i) => [k.nota(x, 50), d[i]]), t, 0.9);
        else g.forEach((x, i) => { k.ney(k.nota(x, 62), t + d.slice(0, i).reduce((a, b) => a + b, 0), d[i] * 0.97, 0.7, meio); });
        g.forEach((x, i) => { vidro(canto(P, i % 2 ? 0.5 : -0.5), k.nota(x, 74), t, 4.5, 0.45); t += d[i]; });
        return t;
      }
      const ar = (t, vel) => folego(meio, t, 4, 5.5, 230, 640, 0.045 * vel);
      ar(0, 1); ar(10.5, 0.8);
      const conta = [4, 3, 2, 1], cada = bt * 2.5, t0 = 4.8;   // desce de quatro em quatro e para antes de chegar em casa
      if (noite > 0.55) {
        coro(canto(P, -0.35, 0.15), conta.map((x, i) => [k.nota(x, 50), i === 3 ? 5.5 : cada]), t0, 1);
        coro(canto(P, 0.4, 0.4), conta.map((x, i) => [k.nota(n % 2 ? x - 3 : x + 2, 50), i === 3 ? 4.5 : cada]), t0 + 1.3, 0.75);
        return t0 + 3 * cada + 6;
      }
      conta.forEach((x, i) => {
        const t = t0 + i * cada; baque(meio, t, 0.95); if (i < 3) baque(meio, t + cada / 2, 0.45);
        k.ney(k.nota(x, 50), t, i === 3 ? 5 : cada * 0.96, 0.95, meio); k.ney(k.nota(x, 62), t + 0.05, i === 3 ? 4.5 : cada * 0.94, 0.4, canto(P, 0.4, 0.5));
      });
      return t0 + 3 * cada + 5.5;
    },
  },
};
