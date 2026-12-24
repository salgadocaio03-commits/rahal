// O protagonista (Humano, Escamado ou Casco) com o dobro dos pixels, montado em camadas: o corpo e uma folha para cada peça
// vestida (sprite-detalhado/heroi.py). Só ficam na memória as peças que você está usando. Cada quadro é montado e tingido
// na hora em que aparece e guardado; os que não aparecem há mais tempo são reaproveitados.
import { abreImagem, fechaImagem } from './arte.js?v=66';
const PASTA = 'arte/heroi/', V = '?v=66', MAX = 180;
const RACA = {};      // raça -> { info, col }
const CAMADA = {};    // 'andarilho_base' -> { img, quadros } (ou { falta: true } enquanto não chega)
const QUADROS = new Map();
let PEDIDA = '';      // a roupa que o corpo está usando agora (pode ainda não ter chegado)
let ULTIMO = null;    // a última roupa que apareceu inteira: fica no corpo enquanto a peça nova não chega
const SEPARADAS = ['_carga', '_cava'];   // poses que moram em folhas à parte e só chegam quando são precisas
const px = document.createElement('canvas').getContext('2d', { willReadFrequently: true });

export const estado = () => ({ camadas: Object.keys(CAMADA).filter(k => CAMADA[k].img), quadros: QUADROS.size, chegou: !!ULTIMO && ULTIMO.chave === PEDIDA });
function pedeRaca(raca) {
  const R = RACA[raca] || (RACA[raca] = {});
  if (!R.info && !R.indo) {
    R.indo = true;
    fetch(PASTA + raca + '.json' + V).then(r => r.json()).then(info => { R.col = Object.fromEntries(info.colunas.map((c, i) => [c, i])); R.info = info; }).catch(() => { R.falhou = true; });
  }
  return R.info ? R : null;
}
function pedeCamada(raca, cam) {
  const k = raca + '_' + cam; let c = CAMADA[k];
  if (!c) {
    c = CAMADA[k] = {};
    Promise.all([fetch(PASTA + k + '.json' + V).then(r => r.json()), abreImagem(PASTA + k + '.png' + V)]).then(([i, img]) => { c.quadros = i.quadros; c.img = img; }).catch(() => { c.falhou = true; });
  }
  return c.img ? c : null;
}
// vestido: { raca, camadas: ['base', ...] na ordem de desenho, cores: { material: [cor, multiplicador] } }
// devolve a roupa pronta para desenhar: a pedida, se as folhas já chegaram; senão a última que estava no corpo (ou null)
export function veste(v) {
  const R = pedeRaca(v.raca), prontas = v.camadas.map(c => pedeCamada(v.raca, c));
  const chave = PEDIDA = v.raca + '|' + v.camadas.join() + '|' + JSON.stringify(v.cores);
  if (R && prontas.every(Boolean)) {
    if (!ULTIMO || ULTIMO.chave !== chave) {
      ULTIMO = { ...v, chave, R, mapa: null };
      for (const k of Object.keys(CAMADA)) if (CAMADA[k].img && !v.camadas.some(c => v.raca + '_' + c === k || SEPARADAS.some(s => v.raca + '_' + c + s === k))) { fechaImagem(CAMADA[k].img); delete CAMADA[k]; }   // o que você tirou sai da memória
      for (const [k, q] of QUADROS) if (!k.startsWith(chave)) { QUADROS.delete(k); q.c.width = q.c.height = 0; }
    }
    return ULTIMO;
  }
  return ULTIMO && ULTIMO.raca === v.raca ? ULTIMO : null;
}
// as poses de carregar alguém (sprite-detalhado/carga.py) ficam em folhas à parte, que só chegam quando são precisas
const folhaDe = q => /^(carrega|ergue)/.test(q) ? '_carga' : /^(cava|pica|terra)/.test(q) ? '_cava' : '';
// pede as da roupa de agora; devolve true quando estão todas aqui (sem o arquivo, fica o desenho de sempre)
export const carga = () => separada('_carga'), cava = () => separada('_cava');
function separada(s) {
  const u = ULTIMO; if (!u) return false;
  const R = u.R;
  if (!R[s] && !R[s + 'Indo']) { R[s + 'Indo'] = true; fetch(PASTA + u.raca + s + '.json' + V).then(r => r.json()).then(i => { R[s + 'Col'] = Object.fromEntries(i.colunas.map((c, n) => [c, n])); R[s] = i; }).catch(() => {}); }
  return u.camadas.map(c => pedeCamada(u.raca, c + s)).every(Boolean) && !!R[s];
}
export const soltaCarga = () => solta('_carga'), soltaCava = () => solta('_cava');
function solta(s) { for (const k of Object.keys(CAMADA)) if (k.endsWith(s) && CAMADA[k].img) { fechaImagem(CAMADA[k].img); delete CAMADA[k]; } }
export const passosDaCarga = raca => RACA[raca] && RACA[raca]._carga || null;
export const tem = (u, q) => u.R.col[q] !== undefined;
export const ancora = (u, q, linha) => { const l = (folhaDe(q) && u.R[folhaDe(q)] || u.R.info).ancoras[u.R.info.linhas[linha]]; return l[q] || l.parado; };

// ainda chegando? (se o arquivo falhou, o jogo desenha a folha comum da raça)
export const vindo = raca => !(RACA[raca] && RACA[raca].falhou || Object.keys(CAMADA).some(k => k.startsWith(raca + '_') && !SEPARADAS.some(s => k.endsWith(s)) && CAMADA[k].falhou));
// uma camada sozinha, já na cor do corpo (a mochila, por cima do escudo de quem está de costas)
export function soCamada(raca, cam, q, linha) {
  const u = ULTIMO, f = CAMADA[raca + '_' + cam]; if (!u || u.raca !== raca || !u.mapa || !f || !f.quadros) return null;
  const chave = u.chave + '|so|' + cam + q + linha, ja = QUADROS.get(chave); if (ja) return ja.a;
  const { info, col } = u.R, r = f.quadros[linha + ',' + (col[q] ?? 0)]; if (!r) return null;
  const [sx, sy, w, h, x0, y0] = r, c = document.createElement('canvas'); c.width = w; c.height = h;
  const cx = c.getContext('2d', { willReadFrequently: true }); cx.drawImage(f.img, sx, sy, w, h, 0, 0, w, h);
  const im = cx.getImageData(0, 0, w, h), d = im.data;
  if (u.mapa.size) { for (let i = 0; i < d.length; i += 4) if (d[i + 3]) { const n = u.mapa.get((d[i] << 16) | (d[i + 1] << 8) | d[i + 2]); if (n) { d[i] = n[0]; d[i + 1] = n[1]; d[i + 2] = n[2]; } } cx.putImageData(im, 0, 0); }
  const a = { img: c, d: info.dens, ox: info.pes[0], oy: info.pes[1], k: [0, 0, w, h, x0, y0], u };
  QUADROS.set(chave, { c, a }); return a;
}
// monta um quadro: { img, k } no mesmo jeito das folhas de arte.js
export function quadro(u, q, linha, mapaDeCores) {
  const sep = folhaDe(q);   // trocou de roupa bem agora e a folha do gesto ainda não veio: um instante parado, nunca pela metade
  if (sep && !(u.R[sep] && u.camadas.every(c => { const f = CAMADA[u.raca + '_' + c + sep]; return f && (f.img || f.falhou); }))) q = 'parado';
  const chave = u.chave + '|' + q + linha, ja = QUADROS.get(chave);
  if (ja) { QUADROS.delete(chave); QUADROS.set(chave, ja); return ja.a; }
  const cg = folhaDe(q), { info } = u.R, col = cg ? u.R[cg + 'Col'] : u.R.col, lc = linha + ',' + (col[q] ?? 0), ps = [];
  let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1;
  for (const c of u.camadas) {
    const f = CAMADA[u.raca + '_' + c + cg], r = f && f.quadros && f.quadros[lc]; if (!r) continue;
    ps.push([f.img, r]); x0 = Math.min(x0, r[4]); y0 = Math.min(y0, r[5]); x1 = Math.max(x1, r[4] + r[2]); y1 = Math.max(y1, r[5] + r[3]);
  }
  if (!ps.length) return null;
  const w = x1 - x0, h = y1 - y0;
  if (px.canvas.width < w || px.canvas.height < h) { px.canvas.width = Math.max(px.canvas.width, w); px.canvas.height = Math.max(px.canvas.height, h); }
  px.clearRect(0, 0, w, h);
  for (const [img, [sx, sy, sw, sh, dx, dy]] of ps) px.drawImage(img, sx, sy, sw, sh, dx - x0, dy - y0, sw, sh);
  if (!u.mapa) u.mapa = mapaDeCores(info.paleta, u.cores);
  const im = px.getImageData(0, 0, w, h), d = im.data;
  if (u.mapa.size) for (let i = 0; i < d.length; i += 4) {
    if (!d[i + 3]) continue;
    const n = u.mapa.get((d[i] << 16) | (d[i + 1] << 8) | d[i + 2]);
    if (n) { d[i] = n[0]; d[i + 1] = n[1]; d[i + 2] = n[2]; }
  }
  let c = null;
  if (QUADROS.size >= MAX) { const [velha, v] = QUADROS.entries().next().value; QUADROS.delete(velha); c = v.c; }
  if (!c) c = document.createElement('canvas');
  c.width = w; c.height = h; c.getContext('2d').putImageData(im, 0, 0);
  const a = { img: c, d: info.dens, ox: info.pes[0], oy: info.pes[1], k: [0, 0, w, h, x0, y0], u };
  QUADROS.set(chave, { c, a });
  return a;
}
