// O retrato de quem você criou: as mesmas peças do corpo, grandes, num papel só por raça (arte/heroi/cara/retrato_*.png, de cara_retrato.py).
// Monta na hora, com as cores escolhidas e a roupa que a pessoa estiver usando.
import { folhas, corpoDe } from './aparencia.js?v=93';
const V = '?v=93', P = {};   // raça -> { img, pecas, tam }
let PAL = null, palIndo = false, mapaDe = null;
export const ligaRetrato = f => { mapaDe = f; };
export function pede(raca) {
  if (!PAL && !palIndo) { palIndo = true; fetch('arte/heroi/cara/indice.json' + V).then(r => r.json()).then(i => { PAL = Object.fromEntries(Object.entries(i.corpo).map(([r, p]) => [r, { ...p, ...i.paleta }])); }).catch(() => {}); }
  const p = P[raca] || (P[raca] = {});
  if (!p.indo) { p.indo = true; const im = new Image(); im.src = 'arte/heroi/cara/retrato_' + raca + '.png' + V;
    Promise.all([fetch('arte/heroi/cara/retrato_' + raca + '.json' + V).then(r => r.json()), im.decode()]).then(([j]) => { p.pecas = j.pecas; p.tam = j.tam; p.img = im; }).catch(() => { p.falhou = true; }); }
  return p.img && PAL ? p : null;
}
export function solta(menos = null) { for (const k in P) if (k !== menos && P[k].img) delete P[k]; }   // quem saiu da tela não fica na memória
// o papel do Casco é mais alto (antena e pluma): inteiro, ele encolhe para caber; em recorte, desce junto com a cabeça
const encaixa = (r, W, H) => { const mais = H - 370; if (!r) return mais ? [-Math.round(mais * W / 740), 0, Math.round(W * H / 370), H] : [0, 0, W, H]; return mais ? [r[0] - 18, r[1] + mais - 36, r[2] + 36, r[3] + 36] : r; };
const papel = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
// pinta o retrato inteiro em c (do tamanho que c tiver); roupa: a lista de camadas vestidas e as cores delas. Devolve false se ainda está chegando
export function pinta(c, cara, roupa = null, recorte = null) {
  const p = pede(cara.raca); if (!p || !mapaDe) return false;
  const [W, H] = p.tam, f = folhas(cara), co = corpoDe(cara), veste = (roupa ? roupa.camadas : []).filter(n => p.pecas['r_' + n]), rosto = ['mascara', 'panoAzul'], costas = ['mochila', 'armacao', 'odre'];
  const nome = s => (s[0] === '@' ? s.slice(1).replace(/^(humano|escamado|casco)_/, '') : s.slice(1)), l = [[co, 0]];
  for (const s of f.baixo) { l.push([nome(s), s[0] === '%']); if (cara.raca === 'humano' && s.startsWith('@humano_rosto')) l.push(['nariz' + (cara.nariz + 1), 0]); }
  for (const n of veste) if (!rosto.includes(n) && !costas.includes(n)) l.push(['r_' + n, 0]);
  for (const s of [...f.cima, ...f.topo]) l.push([nome(s), 0]);
  for (const n of veste) if (rosto.includes(n) || costas.includes(n)) l.push(['r_' + n, 0]);
  if (papel.canvas.width !== W || papel.canvas.height !== H) { papel.canvas.width = W; papel.canvas.height = H; }
  papel.clearRect(0, 0, W, H);
  for (const [n, marca] of l) { const r = p.pecas[n]; if (!r) continue; papel.globalCompositeOperation = marca ? 'source-atop' : 'source-over'; papel.drawImage(p.img, r[0], r[1], r[2], r[3], r[4], r[5], r[2], r[3]); }
  papel.globalCompositeOperation = 'source-over';
  const mapa = mapaDe(PAL[cara.raca], { ...f.cores, ...(roupa ? roupa.cores : {}) }), [x0, y0, w, h] = encaixa(recorte, W, H), im = papel.getImageData(x0, y0, w, h), d = im.data;
  for (let i = 0; i < d.length; i += 4) if (d[i + 3]) { const n = mapa.get((d[i] << 16) | (d[i + 1] << 8) | d[i + 2]); if (n) { d[i] = n[0]; d[i + 1] = n[1]; d[i + 2] = n[2]; } }
  papel.putImageData(im, x0, y0);
  const g = c.getContext('2d'); g.clearRect(0, 0, c.width, c.height); g.imageSmoothingEnabled = c.width < w; g.imageSmoothingQuality = 'high'; g.drawImage(papel.canvas, x0, y0, w, h, 0, 0, c.width, c.height);
  return true;
}
// só o rosto, quadrado, sobre um fundo de fim de tarde: para o menu, as falas e os saves
export const ROSTO = [55, 20, 240, 240];
export function quadrado(cara, roupa, t = 240) {
  const c = document.createElement('canvas'), b = document.createElement('canvas'); c.width = c.height = b.width = b.height = t;
  if (!pinta(b, cara, roupa, ROSTO)) return null;
  const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, t); gr.addColorStop(0, '#5c4030'); gr.addColorStop(0.55, '#a8683c'); gr.addColorStop(1, '#3a2418'); g.fillStyle = gr; g.fillRect(0, 0, t, t); g.drawImage(b, 0, 0); return c;
}
