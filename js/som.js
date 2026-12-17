// Rahal: som feito na hora com WebAudio (sem arquivos): vento de fundo, passos por tipo de chão, cliques de menu.
// A música entra numa etapa seguinte; o volume dela já existe nas Opções.
import { K } from './terreno.js?v=0.4.0';

let AC = null, master, gSfx, gAmb, gMus, wind, windF, windG;
export const VOL = { mus: .6, sfx: .8, amb: .7 };
export function ensureAudio() {
  if (AC) { if (AC.state === 'suspended') AC.resume(); return; }
  try { AC = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { AC = null; return; }
  master = AC.createGain(); master.gain.value = .9; master.connect(AC.destination);
  gSfx = AC.createGain(); gAmb = AC.createGain(); gMus = AC.createGain();
  for (const g of [gSfx, gAmb, gMus]) g.connect(master);
  applyVolumes();
  // vento: ruído contínuo filtrado
  const len = AC.sampleRate * 4, b = AC.createBuffer(1, len, AC.sampleRate), d = b.getChannelData(0);
  let last = 0; for (let i = 0; i < len; i++) { last = last * .985 + (Math.random() * 2 - 1) * .015; d[i] = last * 6; }
  wind = AC.createBufferSource(); wind.buffer = b; wind.loop = true;
  windF = AC.createBiquadFilter(); windF.type = 'lowpass'; windF.frequency.value = 500;
  windG = AC.createGain(); windG.gain.value = 0;
  wind.connect(windF).connect(windG).connect(gAmb); wind.start();
}
export function applyVolumes() {
  if (!AC) return;
  gSfx.gain.value = VOL.sfx; gAmb.gain.value = VOL.amb; gMus.gain.value = VOL.mus;
}
export function windTick(strength, indoor) {
  if (!AC) return;
  const t = AC.currentTime;
  windG.gain.setTargetAtTime((indoor ? .05 : .16) * strength, t, .4);
  windF.frequency.setTargetAtTime(300 + strength * 380, t, .4);
}
function blip(f, d, type, v, dest) {
  if (!AC) return;
  const o = AC.createOscillator(), g = AC.createGain();
  o.type = type || 'sine'; o.frequency.value = f; g.gain.value = v || .04;
  g.gain.exponentialRampToValueAtTime(.0001, AC.currentTime + d);
  o.connect(g).connect(dest || gSfx); o.start(); o.stop(AC.currentTime + d);
}
// passo: um estalo curto de ruído, mais grave na areia e mais seco no concreto
let stepBuf = null;
export function step(kind, soft) {
  if (!AC) return;
  if (!stepBuf) { const n = AC.sampleRate * .08, b = AC.createBuffer(1, n, AC.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 3); stepBuf = b; }
  const s = AC.createBufferSource(), f = AC.createBiquadFilter(), g = AC.createGain();
  s.buffer = stepBuf; f.type = 'bandpass';
  f.frequency.value = kind === K.AREIA ? 380 : kind === K.SAL ? 1400 : kind === K.CASC ? 900 : kind === K.ROCHA ? 700 : kind === K.CONC || kind === K.ASF ? 1800 : kind === K.MINA ? 1100 : 600;
  f.Q.value = 1.2; g.gain.value = (soft ? .1 : .22) * (.8 + Math.random() * .4);
  s.connect(f).connect(g).connect(gSfx); s.start();
}
export const ui = {
  move: () => blip(660, .05, 'triangle', .025),
  ok: () => { blip(520, .08, 'triangle', .04); setTimeout(() => blip(780, .09, 'triangle', .035), 50); },
  back: () => blip(330, .09, 'triangle', .035),
  toggle: () => blip(880, .05, 'square', .015),
};
export function radioNoise(sec) {
  if (!AC) return;
  const len = AC.sampleRate * sec, b = AC.createBuffer(1, len, AC.sampleRate), d = b.getChannelData(0);
  for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * (.5 + .5 * Math.sin(i / 2200));
  const s = AC.createBufferSource(), f = AC.createBiquadFilter(), g = AC.createGain();
  s.buffer = b; f.type = 'bandpass'; f.frequency.value = 1800; f.Q.value = .8; g.gain.value = .06;
  g.gain.setValueAtTime(.06, AC.currentTime + sec - .4); g.gain.exponentialRampToValueAtTime(.0001, AC.currentTime + sec);
  s.connect(f).connect(g).connect(gSfx); s.start();
  [0, .25, .5, 1.1, 1.2, 1.3].forEach((t, i) => setTimeout(() => blip(i < 3 ? 880 : 660, .12, 'sine', .025), t * 1000 + 300));
}

// ---------- luta ----------
let noiseBuf = null;
function noise(dur, freq, q, vol, type = 'bandpass', slide) {
  if (!AC) return;
  if (!noiseBuf) { const n = AC.sampleRate * .6, b = AC.createBuffer(1, n, AC.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; noiseBuf = b; }
  const s = AC.createBufferSource(), f = AC.createBiquadFilter(), g = AC.createGain(), t = AC.currentTime;
  s.buffer = noiseBuf; f.type = type; f.frequency.value = freq; f.Q.value = q;
  if (slide) f.frequency.exponentialRampToValueAtTime(slide, t + dur);
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
  s.connect(f).connect(g).connect(gSfx); s.start(t); s.stop(t + dur + .02);
}
function thump(f0, f1, dur, vol) {
  if (!AC) return;
  const o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime;
  o.type = 'sine'; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur);
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
  o.connect(g).connect(gSfx); o.start(t); o.stop(t + dur + .02);
}
export const sfx = {
  swing: heavy => noise(heavy ? .24 : .14, heavy ? 500 : 900, .7, heavy ? .12 : .08, 'bandpass', heavy ? 1600 : 2400),
  hit: (heavy, club) => { thump(heavy ? 120 : 160, 50, heavy ? .22 : .14, heavy ? .5 : .35); noise(.08, club ? 700 : 1100, 1, heavy ? .25 : .16); },
  block: heavy => { noise(.1, 2200, 3, heavy ? .2 : .13); thump(260, 140, .08, .2); },
  miss: () => noise(.08, 1500, 1, .04),
  dodge: () => noise(.18, 400, .6, .06, 'bandpass', 900),
  fall: () => { thump(90, 40, .3, .5); noise(.3, 300, .7, .18); },
  up: () => { blip(523, .12, 'triangle', .02); setTimeout(() => blip(784, .16, 'triangle', .018), 90); },
  rip: () => noise(.35, 2500, .8, .07, 'highpass'),
  // mina
  rumble: () => { thump(55, 28, 2.2, .6); noise(2.4, 160, .5, .3, 'lowpass', 60); setTimeout(() => { thump(80, 30, 1, .5); noise(.9, 400, .6, .25); }, 700); },
  chain: () => { for (let i = 0; i < 3; i++) setTimeout(() => { blip(1900 + Math.random() * 600, .07, 'square', .02); noise(.05, 3200, 4, .06); }, i * 55); },
  bell: () => { for (const [f, v] of [[660, .05], [1324, .025], [1980, .012]]) blip(f, 2.2, 'sine', v); setTimeout(() => { for (const [f, v] of [[660, .04], [1324, .02]]) blip(f, 1.8, 'sine', v); }, 900); },
  tink: v => { blip(2400 + Math.random() * 400, .06, 'triangle', .015 * (v ?? 1)); noise(.04, 3000, 3, .03 * (v ?? 1)); },
  drip: () => blip(1200 + Math.random() * 500, .09, 'sine', .012),
};
