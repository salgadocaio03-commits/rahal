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
const canta = (P, graus, tempos, bt, quando, base, vel) => { let t = quando; graus.forEach((g, i) => { const d = tempos[i] * bt * rnd(0.94, 1.08); k.ney(k.nota(g, base), t, d * 0.97, vel, P); t += d; }); return t; };

// ---------- os temas ----------
// bpm; bordao(noite) = quanto do bordão grave; pausa = silêncio depois de cada fala; respiro = silêncio longo a cada três falas
// fala(P, noite, n) compõe uma fala no palco P e devolve quantos segundos ela dura. n conta as falas desde a chegada.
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
};
