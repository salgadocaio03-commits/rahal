// Rahal, mini teste: sons feitos na hora (WebAudio). Nada de arquivo de áudio.
let AC = null, ruido = null, vento = null, fogo = null;

export function ligaSom() {
  if (AC) return;
  try { AC = new AudioContext(); } catch (e) { return; }
  const n = AC.sampleRate * 2, buf = AC.createBuffer(1, n, AC.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
  ruido = buf;
  vento = laco(420, 0.6, 'bandpass', 0.04);
  fogo = laco(900, 0.4, 'highpass', 0);
}
function laco(freq, q, tipo, vol) {
  const src = AC.createBufferSource(); src.buffer = ruido; src.loop = true;
  const f = AC.createBiquadFilter(); f.type = tipo; f.frequency.value = freq; f.Q.value = q;
  const v = AC.createGain(); v.gain.value = vol;
  src.connect(f).connect(v).connect(AC.destination); src.start();
  return v;
}
function chiado(dur, freq, vol, tipo = 'lowpass', atraso = 0) {
  if (!AC) return;
  const s = AC.createBufferSource(); s.buffer = ruido;
  const f = AC.createBiquadFilter(); f.type = tipo; f.frequency.value = freq;
  const v = AC.createGain(), t = AC.currentTime + atraso;
  v.gain.setValueAtTime(vol, t); v.gain.exponentialRampToValueAtTime(0.001, t + dur);
  s.connect(f).connect(v).connect(AC.destination); s.start(t, Math.random()); s.stop(t + dur);
}
function tom(freq, dur, vol, tipo = 'triangle', atraso = 0, ate = 0) {
  if (!AC) return;
  const o = AC.createOscillator(), v = AC.createGain(), t = AC.currentTime + atraso;
  o.type = tipo; o.frequency.setValueAtTime(freq, t);
  if (ate) o.frequency.exponentialRampToValueAtTime(ate, t + dur);
  v.gain.setValueAtTime(0, t); v.gain.linearRampToValueAtTime(vol, t + 0.01); v.gain.exponentialRampToValueAtTime(0.001, t + dur);
  o.connect(v).connect(AC.destination); o.start(t); o.stop(t + dur);
}

// volume do vento (mais forte de tarde) e do fogo (perto da fogueira)
export function ambiente(t, vVento, vFogo) {
  if (!AC) return;
  vento.gain.value = vVento * (0.7 + 0.3 * Math.sin(t * 0.4));
  fogo.gain.value = vFogo * (0.6 + 0.4 * Math.random());
}

export const som = {
  passo: () => chiado(0.09, 700 + Math.random() * 300, 0.16),
  cata: () => chiado(0.07, 2400, 0.06, 'bandpass'),
  achou: () => { tom(660, 0.15, 0.12); tom(990, 0.25, 0.1, 'triangle', 0.09); },
  bebe: () => { for (let i = 0; i < 5; i++) tom(300 + Math.random() * 200, 0.08, 0.08, 'sine', i * 0.11); },
  come: () => { for (let i = 0; i < 4; i++) chiado(0.05, 1200, 0.1, 'bandpass', i * 0.13); },
  fala: () => tom(220 + Math.random() * 60, 0.05, 0.05, 'square'),
  menu: () => tom(520, 0.05, 0.05, 'square'),
  moeda: () => { tom(880, 0.08, 0.08, 'square'); tom(1320, 0.12, 0.06, 'square', 0.06); },
  nao: () => tom(160, 0.18, 0.08, 'square'),
  vento_golpe: () => chiado(0.12, 1800, 0.12, 'bandpass'),
  acerto: () => { chiado(0.08, 500, 0.3); tom(110, 0.12, 0.12, 'sine', 0, 60); },
  bloqueio: () => { tom(1400, 0.08, 0.08, 'square'); chiado(0.06, 3000, 0.1, 'highpass'); },
  esquiva: () => chiado(0.15, 900, 0.1, 'bandpass'),
  grito: () => tom(260, 0.25, 0.08, 'sawtooth', 0, 180),
  alerta: () => { tom(700, 0.08, 0.07, 'square'); tom(900, 0.1, 0.07, 'square', 0.09); },
  desmaio: () => { tom(180, 1.2, 0.1, 'sine'); tom(120, 1.6, 0.08, 'sine', 0.3); },
  dormir: () => [392, 330, 262].forEach((f, i) => tom(f, 0.6, 0.06, 'sine', i * 0.35)),
  missao: () => [523, 659, 784, 1046].forEach((f, i) => tom(f, 0.4, 0.09, 'triangle', i * 0.12)),
  ronco: () => { tom(48, 0.9, 0.16, 'sawtooth', 0, 36); chiado(0.8, 180, 0.12); },
  erupcao: () => { chiado(0.6, 400, 0.4); tom(70, 0.7, 0.2, 'sawtooth', 0, 30); },
  aparo: () => { tom(1600, 0.25, 0.1, 'square'); tom(2400, 0.3, 0.07, 'triangle', 0.03); chiado(0.1, 4000, 0.12, 'highpass'); },
  quebra: () => { chiado(0.25, 800, 0.3); tom(200, 0.3, 0.12, 'sawtooth', 0, 90); },
  critico: () => { chiado(0.15, 400, 0.4); tom(90, 0.35, 0.18, 'sine', 0, 40); },
  rola: () => chiado(0.28, 500, 0.14),
  enfaixa: () => { for (let i = 0; i < 3; i++) chiado(0.12, 2000, 0.08, 'bandpass', i * 0.2); },
};
