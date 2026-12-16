// Rahal: som feito na hora com WebAudio (sem arquivos): vento de fundo, passos por tipo de chão, cliques de menu.
// A música entra numa etapa seguinte; o volume dela já existe nas Opções.
import { K } from './terreno.js?v=0.1.0';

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
  f.frequency.value = kind === K.AREIA ? 380 : kind === K.SAL ? 1400 : kind === K.CASC ? 900 : kind === K.ROCHA ? 700 : kind === K.CONC || kind === K.ASF ? 1800 : 600;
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
