// Rahal, mini teste: saves com número de versão desde o primeiro dia, 3 espaços, exportar e importar como texto.
// Quando o formato mudar, suba SAVE_V e escreva em MIGRA[v] a conversão da versão v para a v+1.
export const SAVE_V = 1;
export const MIGRA = {
  // 1: d => { ...; d.v = 2; return d; },
};
const CHAVE = n => 'rahal-mvp-espaco' + n;

export function converte(d) {
  if (!d || typeof d !== 'object' || typeof d.v !== 'number') throw new Error('não é um save do mini teste');
  if (d.v > SAVE_V) throw new Error('save de uma versão mais nova');
  while (d.v < SAVE_V) { if (!MIGRA[d.v]) throw new Error('sem conversão da versão ' + d.v); d = MIGRA[d.v](d); }
  return d;
}
export function grava(n, dados) {
  const d = { ...dados, v: SAVE_V, quando: Date.now() };
  localStorage.setItem(CHAVE(n), JSON.stringify(d));
  localStorage.setItem('rahal-mvp-ultimo', String(n));
  return d;
}
export function le(n) {
  const s = localStorage.getItem(CHAVE(n));
  if (!s) return null;
  try { return converte(JSON.parse(s)); } catch (e) { return null; }
}
export const ultimo = () => Number(localStorage.getItem('rahal-mvp-ultimo')) || 0;
export const texto = n => localStorage.getItem(CHAVE(n)) || '';
export function importa(n, txt) {
  const d = converte(JSON.parse(txt));   // joga erro se não for um save válido
  localStorage.setItem(CHAVE(n), JSON.stringify(d));
  return d;
}
// resumo do espaço para o menu (aqui pode ter número: é menu)
export function resumo(n) {
  const d = le(n);
  if (!d) return 'vazio';
  const h = Math.floor(d.min / 60), m = Math.floor(d.min % 60);
  return `dia ${d.dia}, ${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')} · ${d.eu.mochila.sucata} de sucata`;
}
