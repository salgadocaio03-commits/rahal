// Rahal: salvar e carregar (localStorage), com número de versão desde o primeiro dia e conversão de versões antigas.
// Chaves: rahal-slot1..3, rahal-ultimo (espaço usado por último), rahal-opcoes (opções).

export const SAVE_V = 4;
const KEY = n => 'rahal-slot' + n;
export const NSLOTS = 3;

// conversões: MIGRA[v] recebe um save da versão v e devolve um da versão v+1
const MIGRA = {
  // 1 -> 2 (0.2.0): entram corpo, atributos, arma e panos. Quem não tem, começa com o corpo inteiro.
  1: s => { s.v = 2; return s; },
  // 2 -> 3 (0.3.0): entra a fuga da mina. Quem já tinha save estava do lado de fora, com o rádio no bolso.
  2: s => { s.v = 3; s.fuga = 'fora'; s.radio = true; s.flags = Object.assign({ radio: 1 }, s.flags || {}); return s; },
  // 3 -> 4 (0.4.0): entram a mochila em grade, a sucata, a roupa, a fome, a sede e o sono.
  // Os trapos viram itens na mochila; o rádio também. Ninguém começa com fome.
  3: s => {
    s.v = 4; const l = []; let x = 0;
    if ((s.rags ?? 3) > 0) l.push(['trapos', x++, 0, Math.min(6, s.rags ?? 3), 0]);
    if (s.radio) l.push(['radio', x++, 0, 1, 0]);
    s.inv = { gw: 5, gh: 3, l }; s.eq = {}; s.sucata = 0; s.need = { fome: 0, sede: 0, sono: 0, fed: 0 };
    return s;
  },
};
export function migrate(s) {
  if (!s || typeof s !== 'object' || typeof s.v !== 'number') throw new Error('Isso não parece um save do Rahal.');
  if (s.v > SAVE_V) throw new Error('Este save é de uma versão mais nova do jogo.');
  while (s.v < SAVE_V) { const f = MIGRA[s.v]; if (!f) throw new Error('Não sei converter saves da versão ' + s.v + '.'); s = f(s); }
  return s;
}
export function slotInfo(n) {
  try { const raw = localStorage.getItem(KEY(n)); if (!raw) return null; const s = JSON.parse(raw); return { when: s.when, place: s.place, day: s.day, v: s.v }; }
  catch (e) { return { broken: true }; }
}
export function writeSlot(n, data) {
  const s = Object.assign({ v: SAVE_V, when: Date.now() }, data);
  localStorage.setItem(KEY(n), JSON.stringify(s)); localStorage.setItem('rahal-ultimo', String(n));
  return s;
}
export function readSlot(n) { const raw = localStorage.getItem(KEY(n)); if (!raw) return null; return migrate(JSON.parse(raw)); }
export function lastSlot() { const n = +localStorage.getItem('rahal-ultimo'); return n >= 1 && n <= NSLOTS && localStorage.getItem(KEY(n)) ? n : 0; }
export function exportSlot(n) { return localStorage.getItem(KEY(n)) || ''; }
export function importText(n, text) {
  const s = migrate(JSON.parse(text.trim()));
  localStorage.setItem(KEY(n), JSON.stringify(s)); localStorage.setItem('rahal-ultimo', String(n));
  return s;
}
export function deleteSlot(n) { localStorage.removeItem(KEY(n)); }

// mapa descoberto: grade de bits compactada em base64
export function packBits(u8) { let s = ''; for (let i = 0; i < u8.length; i += 8) { let b = 0; for (let k = 0; k < 8; k++) if (u8[i + k]) b |= 1 << k; s += String.fromCharCode(b); } return btoa(s); }
export function unpackBits(str, n) { const out = new Uint8Array(n); try { const s = atob(str); for (let i = 0; i < s.length; i++) { const b = s.charCodeAt(i); for (let k = 0; k < 8; k++) if (b & (1 << k) && i * 8 + k < n) out[i * 8 + k] = 1; } } catch (e) { /* vazio */ } return out; }

// ---------- opções ----------
export const OPT = {
  mus: 6, sfx: 8, amb: 7,        // volumes 0..10
  vib: true,                      // vibração do controle
  efx: 'medio',                   // nível dos efeitos: 'medio' ou 'leve' (leve desliga as passadas de tela cheia)
  sombras: true, luz: true, corHora: true, poeira: true, gigantes: true, vinheta: true,
  fps: false,                     // contador de fps
  tranquilo: false,               // modo tranquilo (nunca morre de vez; entra a partir da etapa 2)
};
export function loadOpts() { try { Object.assign(OPT, JSON.parse(localStorage.getItem('rahal-opcoes') || '{}')); } catch (e) { /* padrão */ } return OPT; }
export function saveOpts() { localStorage.setItem('rahal-opcoes', JSON.stringify(OPT)); }
