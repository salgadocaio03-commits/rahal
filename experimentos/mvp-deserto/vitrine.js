// Rahal, mini jogo: as prateleiras das lojas mostram o que a loja tem mesmo (G.lojas). Comprou, sai da tábua; vendeu, aparece;
// acabou, fica o vazio no lugar. Cada coisa tem o seu canto, que é sempre o mesmo. O desenho é o ícone do item (Blender).
// Quem expõe: a peça com `expoe: { loja, n, de }` (mundo.js): é a tábua n de um total de `de` móveis daquela loja.
import { ICONE, LOJAS } from './itens.js?v=83';

const LARG = 216, VAO = 52, PES = [60, 120, 180];   // o miolo da estante de 240×200 e onde fica cada tábua
const DEITA = 53;   // mais alto que isso não cabe em pé: vai deitado

export function criaVitrine({ G, extra = () => [], esconde = () => false }) {
  // o ícone sem a borda vazia, medido uma vez só
  const CORTE = {};
  function corte(id) {
    const im = ICONE[id] || ICONE.sucata; if (CORTE[id] && CORTE[id].im === im) return CORTE[id];
    const c = document.createElement('canvas'), w = c.width = im.width, h = c.height = im.height, g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0);
    const d = g.getImageData(0, 0, w, h).data; let x0 = w, y0 = h, x1 = 0, y1 = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 40) { x0 = Math.min(x0, x); x1 = Math.max(x1, x + 1); y0 = Math.min(y0, y); y1 = Math.max(y1, y + 1); }
    if (x1 <= x0) { x0 = y0 = 0; x1 = w; y1 = h; }
    const lw = x1 - x0, lh = y1 - y0, deita = lh > DEITA && lh > lw * 1.6, k = deita ? 1 : Math.min(1, VAO / lh);
    return (CORTE[id] = { im, x0, y0, lw, lh, deita, w: Math.round((deita ? lh : lw) * k), h: Math.round((deita ? lw : lh) * k) });
  }
  // o canto de cada coisa: tudo o que a loja pode ter, mais o que venderam para ela, espalhado pelas tábuas
  function arruma(loja, de, tabuas, larg) {
    const l = G.lojas[loja]; if (!l) return [];
    const tem = new Map(); for (const e of l.grade.l) if (!esconde(loja, e.it.id)) tem.set(e.it.id, (tem.get(e.it.id) || 0) + e.it.q);
    const sempre = [...new Set([...((LOJAS[loja] || {}).vende || []), ...extra(loja)])], ids = [...sempre, ...[...tem.keys()].filter(id => !sempre.includes(id))];
    const T = Array.from({ length: de * tabuas }, () => ({ uso: 0, l: [] }));
    const poe = (id, q) => { const c = corte(id), t = T.reduce((a, b) => (b.uso < a.uso ? b : a)); if (t.uso + c.w > larg) return false; t.l.push({ id, c, q }); t.uso += c.w + 6; return true; };
    // os maiores primeiro, para caber; depois a tábua volta à ordem da loja
    for (const id of [...ids].sort((a, b) => corte(b).w - corte(a).w || ids.indexOf(a) - ids.indexOf(b))) poe(id, tem.get(id) || 0);
    for (const t of T) {
      t.l.sort((a, b) => ids.indexOf(a.id) - ids.indexOf(b.id));
      const sobra = (larg - t.uso + 6) / Math.max(1, t.l.length); let x = 0;
      for (const o of t.l) { o.x = x; o.larg = o.c.w + sobra; x += o.larg + 6; }
    }
    return T;
  }
  function um(g, c, x, y) {
    g.save();
    if (c.deita) { g.translate(x, y); g.rotate(Math.PI / 2); g.drawImage(c.im, c.x0, c.y0, c.lw, c.lh, -c.h, -c.w, c.h, c.w); }
    else g.drawImage(c.im, c.x0, c.y0, c.lw, c.lh, x, y - c.h, c.w, c.h);
    g.restore();
  }
  // o que se compra em monte aparece em monte: lado a lado, e o que é baixo empilha
  function monte(g, o, X, Y) {
    if (o.q <= 0) return;
    const c = o.c, passo = Math.max(6, Math.round(c.w * 0.92)), cabem = Math.max(1, Math.floor((o.larg - c.w) / passo) + 1), andares = c.h <= 18 ? 3 : c.h <= 24 ? 2 : 1;
    const soma = n => { let s = 0; for (let a = 0; a < andares && n - a > 0; a++) s += n - a; return s; };
    let base = 1; while (base < cabem && soma(base) < o.q) base++;   // a menor fileira que segura tudo
    if (andares > 1 && o.q < 4) base = Math.min(cabem, o.q);
    const w = c.w + (base - 1) * passo;
    const x0 = X + o.x + Math.max(0, (o.larg - w) / 2); let falta = o.q;
    g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(Math.round(x0) - 1, Y - 2, w + 2, 2);
    for (let a = 0, n = base; a < andares && falta > 0 && n > 0; a++, n--) for (let i = 0; i < n && falta > 0; i++, falta--) um(g, c, Math.round(x0 + a * passo / 2 + i * passo), Math.round(Y - a * c.h * 0.8));
  }
  const TELAS = new Map();
  // o que aparece por cima do móvel vazio; refeito só quando o estoque muda
  function da(c) {
    const { loja, n, de, mesa } = c.expoe, l = G.lojas[loja]; if (!l) return null;
    const sinal = l.grade.l.map(e => e.it.id + e.it.q).join() + '|' + extra(loja).length + (esconde(loja, 'casacoMuda') ? 'e' : '');
    let V = TELAS.get(c); if (V && V.sinal === sinal) return V.tela;
    if (!V) { V = { tela: document.createElement('canvas') }; V.tela.width = c.img.width; V.tela.height = c.img.height; TELAS.set(c, V); }
    V.sinal = sinal; const g = V.tela.getContext('2d'); g.clearRect(0, 0, V.tela.width, V.tela.height); g.imageSmoothingEnabled = true;
    const pes = mesa ? [mesa] : PES, T = arruma(loja, de, pes.length, LARG); V.mostra = [];
    pes.forEach((y, i) => { const t = T[n * pes.length + i]; for (const o of t ? t.l : []) { monte(g, o, 12, y); if (o.q > 0) V.mostra.push(o.id); } });
    return V.tela;
  }
  return { da, mostra: c => { da(c); return (TELAS.get(c) || {}).mostra || []; } };
}
// a casa é loja? (a câmera olha um pouco mais para cima, para as prateleiras)
export const LOJA_POR_DENTRO = ['armas', 'utilidades', 'roupas', 'bar', 'fendas', 'galeria', 'cura', 'quartel', 'barP', 'cumbucaV', 'olindaC', 'poraoB', 'vidroT'];
