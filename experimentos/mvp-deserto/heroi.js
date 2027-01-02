// O protagonista (Humano, Escamado ou Casco) com o dobro dos pixels, montado em camadas: o corpo e uma folha para cada peça
// vestida (sprite-detalhado/heroi.py). Só ficam na memória as peças que você está usando. Cada quadro é montado e tingido
// na hora em que aparece e guardado; os que não aparecem há mais tempo são reaproveitados.
// Três pessoas se vestem assim: você ('eu'), o Sarko ('joca') e o Joca ('joca2'). O corpo e a cabeça de cada um são dele; as roupas
// são as da raça (Escamado e Humano).
import { abreImagem, fechaImagem } from './arte.js?v=93';
const PASTA = 'arte/heroi/', V = '?v=93', MAX = 360;
const RACA = {};      // raça -> { info, col }
const CAMADA = {};    // 'andarilho_base' -> { img, quadros } (ou { falta: true } enquanto não chega)
const QUADROS = new Map();
const PEDIDA = {};    // quem -> a roupa que o corpo está usando agora (pode ainda não ter chegado)
const ULTIMO = {};    // quem -> a última roupa que apareceu inteira: fica no corpo enquanto a peça nova não chega
const FERIDO = ['_manca', '_braco', '_costela', '_tonto'];   // o corpo machucado (sprite-detalhado/ferido.py)
const SEPARADAS = ['_carga', '_cava', '_rasteja', ...FERIDO];   // poses que moram em folhas à parte e só chegam quando são precisas
const ROUPA_DE = { sarko: 'escamado', joca: 'andarilho', homem: 'andarilho', mulher: 'andarilho', lagarto: 'escamado', lagarta: 'escamado', cascoa: 'casco', cascob: 'casco' };
// '@peça' e '%marca' são da criação de personagem (aparencia.js) e moram em arte/heroi/cara; a marca só pinta onde já há corpo
const daCara = cam => cam[0] === '@' || cam[0] === '%', nomeDa = (raca, cam) => daCara(cam) ? 'cara/' + cam.slice(1) : (ROUPA_DE[raca] && !/^(base|topo)(_|$)/.test(cam) ? ROUPA_DE[raca] : raca) + '_' + cam;
// as folhas que alguém ainda está usando: a roupa de agora de cada um, com as poses separadas dela
const emUso = () => { const s = new Set(); for (const q in ULTIMO) if (ULTIMO[q]) for (const c of ULTIMO[q].camadas) { const n = nomeDa(ULTIMO[q].raca, c); s.add(n); for (const x of SEPARADAS) s.add(n + x); } for (const q in ULTIMO) if (ULTIMO[q]) for (const n of nomesDaFalta(ULTIMO[q].raca, ULTIMO[q].membros)) s.add(n); return s; };
// 01/01/2027: quem perdeu um braço ou uma perna (membros.js; desenho em sprite-detalhado/membros.py). Cada corpo tem o CORTE (o que some em
// cada pose e de onde copiar o que aparece por trás) e a PEÇA que entra no lugar. Só o braço esquerdo foi desenhado: quem perdeu o direito
// aparece espelhado, com a arma na outra mão
const daFalta = m => !!m && !!(m.braco || m.perna), espelhado = m => !!m && !!m.braco && m.braco[1] === 'd';
function folhasDaFalta(raca, m) {
  if (!daFalta(m)) return [];
  const r = [], e = espelhado(m);
  if (m.perna) { const l = (m.perna[1] === 'd') !== e ? 'd' : 'e'; r.push({ onde: 'perna', corte: `membro/${raca}_corte_perna${l}`, peca: `membro/${raca}_${m.perna[0]}_perna${l}` }); }
  if (m.braco) r.push({ onde: 'braco', corte: `membro/${raca}_corte_braco`, peca: `membro/${raca}_${m.braco[0]}_braco` });
  if (m.muleta) r.push({ onde: 'muleta', peca: `membro/${raca}_muleta_${m.braco && m.braco[0] === 'coto' ? 'd' : 'e'}` });
  return r;
}
const nomesDaFalta = (raca, m) => folhasDaFalta(raca, m).flatMap(f => [f.corte, f.peca].filter(Boolean));
// roupa larga cai por cima: o poncho esconde o braço cortado, a túnica esconde a perna
const LARGA = { braco: ['poncho', 'mantoLuas', 'mochila', 'odre', 'armacao'], perna: ['poncho', 'mantoLuas', 'sobretudo', 'tunica', 'mochila', 'odre', 'armacao'], muleta: [] };
const px = document.createElement('canvas').getContext('2d', { willReadFrequently: true });

// as cores das peças da cara e quais folhas existem (uma marca que não aparece numa pose não tem folha, e isso não é erro)
let CARA = null, caraIndo = false;
function indice() { if (!CARA && !caraIndo) { caraIndo = true; fetch(PASTA + 'cara/indice.json' + V).then(r => r.json()).then(i => { CARA = { paleta: i.paleta, tem: new Set(i.folhas), maos: i.maos }; }).catch(() => { CARA = { paleta: {}, tem: new Set(), maos: {} }; }); } return CARA; }
export const temCara = n => !!indice() && CARA.tem.has(n);
export const paletaDaCara = () => (indice() ? CARA.paleta : null);

export const estado = () => ({ camadas: Object.keys(CAMADA).filter(k => CAMADA[k].img), quadros: QUADROS.size, chegou: veio('eu'), chegouJoca: veio('joca'), chegouJoca2: veio('joca2') });
const veio = q => !!ULTIMO[q] && ULTIMO[q].chave === PEDIDA[q];
function pedeRaca(raca) {
  const R = RACA[raca] || (RACA[raca] = {});
  if (!R.info && !R.indo) {
    R.indo = true;
    fetch(PASTA + raca + '.json' + V).then(r => r.json()).then(info => { R.col = Object.fromEntries(info.colunas.map((c, i) => [c, i])); R.info = info; }).catch(() => { R.falhou = true; });
  }
  return R.info ? R : null;
}
const pedeCamada = (raca, cam) => pedeFolha(nomeDa(raca, cam), cam);
function pedeFolha(k, cam = '') {
  let c = CAMADA[k];
  if (daCara(cam) && !indice()) return null;
  if (!c) {
    c = CAMADA[k] = {};
    if (daCara(cam) && !CARA.tem.has(k.slice(5))) { c.nada = true; return c; }
    Promise.all([fetch(PASTA + k + '.json' + V).then(r => r.json()), abreImagem(PASTA + k + '.png' + V)]).then(([i, img]) => { c.quadros = i.quadros; c.img = img; }).catch(() => { c.falhou = true; });
  }
  return c.img || c.nada ? c : null;
}
// vestido: { raca, camadas: ['base', ...] na ordem de desenho, cores: { material: [cor, multiplicador] } }
// devolve a roupa pronta para desenhar: a pedida, se as folhas já chegaram; senão a última que estava no corpo (ou null)
export function veste(v, quem = 'eu') {
  const R = pedeRaca(v.raca), prontas = [...v.camadas.map(c => pedeCamada(v.raca, c)), ...nomesDaFalta(v.raca, v.membros).map(n => pedeFolha(n))], U = ULTIMO[quem];
  const chave = PEDIDA[quem] = v.raca + '|' + v.camadas.join() + '|' + JSON.stringify(v.cores) + (v.esc ? v.esc.join() : '') + (daFalta(v.membros) ? JSON.stringify(v.membros) : '');
  if (R && prontas.every(Boolean)) {
    if (!U || U.chave !== chave) {
      ULTIMO[quem] = { ...v, chave, quem, R, mapa: null }; const usa = emUso(), chaves = Object.values(ULTIMO).filter(Boolean).map(u => u.chave);
      for (const k of Object.keys(CAMADA)) if (CAMADA[k].img && !usa.has(k)) { fechaImagem(CAMADA[k].img); delete CAMADA[k]; }   // o que você tirou sai da memória
      for (const [k, q] of QUADROS) if (!chaves.some(c => k.startsWith(c))) { QUADROS.delete(k); q.c.width = q.c.height = 0; }
    }
    return ULTIMO[quem];
  }
  return U && U.raca === v.raca ? U : null;
}
// a roupa que ele usa agora já está pronta? (u: o que veste() devolveu)
export const vestida = (quem, u) => !!u && u.chave === PEDIDA[quem];
// só manda buscar, para já estar aqui quando precisar
export function adianta(raca, camadas) { pedeRaca(raca); for (const c of camadas) pedeCamada(raca, c); }
// quem ficou longe não precisa das folhas dele abertas
export function dispensa(quem) {
  const u = ULTIMO[quem]; if (!u) return; ULTIMO[quem] = null; const usa = emUso(), chaves = Object.values(ULTIMO).filter(Boolean).map(u => u.chave);
  for (const k of nomesDaFalta(u.raca, u.membros)) if (!usa.has(k) && CAMADA[k] && CAMADA[k].img) { fechaImagem(CAMADA[k].img); delete CAMADA[k]; }
  for (const c of u.camadas) for (const s of ['', ...SEPARADAS]) { const k = nomeDa(u.raca, c) + s; if (!usa.has(k) && CAMADA[k] && CAMADA[k].img) { fechaImagem(CAMADA[k].img); delete CAMADA[k]; } }
  for (const [k, q] of QUADROS) if (!chaves.some(c => k.startsWith(c))) { QUADROS.delete(k); q.c.width = q.c.height = 0; }
}
// as poses de carregar alguém (sprite-detalhado/carga.py) ficam em folhas à parte, que só chegam quando são precisas
const folhaDe = q => /^(carrega|ergue)/.test(q) ? '_carga' : /^(cava|pica|terra)/.test(q) ? '_cava' : /^manca/.test(q) ? '_manca' : /^braco/.test(q) ? '_braco' : /^costela/.test(q) ? '_costela' : /^tonto/.test(q) ? '_tonto' : /^(rasteja|levado)/.test(q) ? '_rasteja' : '';
// pede as da roupa de agora; devolve true quando estão todas aqui (sem o arquivo, fica o desenho de sempre)
export const carga = (quem = 'eu') => separada('_carga', quem), cava = (quem = 'eu') => separada('_cava', quem);
let RASTO = 0;
export const rasteja = (quem = 'eu') => { RASTO = performance.now() / 1000; return separada('_rasteja', quem); };
const VISTA = {};   // folha de ferido -> a última vez que alguém precisou dela
export function ferido(grupo, quem = 'eu') { const s = '_' + grupo; VISTA[s] = performance.now() / 1000; return separada(s, quem); }
function separada(s, quem) {
  const u = ULTIMO[quem]; if (!u) return false;
  const R = u.R;
  if (!R[s] && !R[s + 'Indo']) { R[s + 'Indo'] = true; fetch(PASTA + u.raca + s + '.json' + V).then(r => r.json()).then(i => { R[s + 'Col'] = Object.fromEntries(i.colunas.map((c, n) => [c, n])); R[s] = i; }).catch(() => {}); }
  return u.camadas.map(c => { const f = pedeCamada(u.raca, c + s); return f || (c.startsWith('marca_') || daCara(c)) && (CAMADA[nomeDa(u.raca, c) + s] || {}).falhou; }).every(Boolean) && !!R[s];
}
export const soltaCarga = () => solta('_carga'), soltaCava = () => solta('_cava');
export function soltaFerido() { const t = performance.now() / 1000; for (const s of FERIDO) if (t - (VISTA[s] || 0) > 20) solta(s); if (t - RASTO > 20) solta('_rasteja'); }
function solta(s) { for (const k of Object.keys(CAMADA)) if (k.endsWith(s) && CAMADA[k].img) { fechaImagem(CAMADA[k].img); delete CAMADA[k]; } }
export const passosDoFerido = (raca, grupo) => { const R = RACA[raca], i = R && R['_' + grupo]; return i ? i.passos : null; };
export const passosDaCarga = raca => RACA[raca] && RACA[raca]._carga || null;
export const tem = (u, q) => u.R.col[q] !== undefined;
// quem está espelhado usa a linha do outro lado, e quem desenha a arma vira tudo junto (A.vira)
export const ancora = (u, q, linha0) => { const linha = espelhado(u.membros) ? (8 - linha0) % 8 : linha0, l = (folhaDe(q) && u.R[folhaDe(q)] || u.R.info).ancoras[u.R.info.linhas[linha]]; return ancoraEm(u, q, linha, l[q] || l.parado); };

// ainda chegando? (se o arquivo falhou, o jogo desenha a folha comum da raça)
export const vindo = raca => !(RACA[raca] && RACA[raca].falhou || Object.keys(CAMADA).some(k => (k.startsWith(raca + '_') || ROUPA_DE[raca] && k.startsWith(ROUPA_DE[raca] + '_')) && !SEPARADAS.some(s => k.endsWith(s)) && CAMADA[k].falhou));
// uma camada sozinha, já na cor do corpo (a mochila, por cima do escudo de quem está de costas)
export function soCamada(raca, cam, q, linha, quem = 'eu') {
  const sep = folhaDe(q), u = ULTIMO[quem], f = CAMADA[nomeDa(raca, cam) + sep]; if (!u || u.raca !== raca || !u.mapa || !f || !f.quadros) return null;
  const chave = u.chave + '|so|' + cam + q + linha, ja = QUADROS.get(chave); if (ja) return ja.a;
  const { info } = u.R, col = sep ? u.R[sep + 'Col'] : u.R.col; if (!col) return null; const r = f.quadros[linha + ',' + (col[q] ?? 0)]; if (!r) return null;
  const [sx, sy, w, h, x0, y0] = r, c = document.createElement('canvas'); c.width = w; c.height = h;
  const cx = c.getContext('2d', { willReadFrequently: true }); cx.drawImage(f.img, sx, sy, w, h, 0, 0, w, h);
  const im = cx.getImageData(0, 0, w, h), d = im.data;
  if (u.mapa.size) { for (let i = 0; i < d.length; i += 4) if (d[i + 3]) { const n = u.mapa.get((d[i] << 16) | (d[i + 1] << 8) | d[i + 2]); if (n) { d[i] = n[0]; d[i + 1] = n[1]; d[i + 2] = n[2]; } } cx.putImageData(im, 0, 0); }
  const P = u.esc && (u.esc[0] !== 1 || u.esc[1] !== 1) ? estica(im, x0, y0, info.pes, u.esc) : { x0, y0, w, h };
  if (P.im) { c.width = P.w; c.height = P.h; cx.putImageData(P.im, 0, 0); }
  const a = { img: c, d: info.dens, ox: info.pes[0], oy: info.pes[1], k: [0, 0, P.w, P.h, P.x0, P.y0], u };
  QUADROS.set(chave, { c, a }); return a;
}
// mais alto, mais baixo, mais largo ou mais magro: o desenho cresce a partir do pé, sempre na mesma grade (os pontos não dançam de um quadro para o outro)
function estica(im, x0, y0, [ox, oy], [ex, ey]) {
  const w = im.width, h = im.height, ax = Math.floor(ox + (x0 - ox) * ex), ay = Math.floor(oy + (y0 - oy) * ey), bx = Math.ceil(ox + (x0 + w - ox) * ex), by = Math.ceil(oy + (y0 + h - oy) * ey), W = bx - ax, H = by - ay;
  const s = new Uint32Array(im.data.buffer), out = new ImageData(W, H), d = new Uint32Array(out.data.buffer), cx = new Int32Array(W);
  for (let i = 0; i < W; i++) cx[i] = Math.floor(ox + (ax + i + 0.5 - ox) / ex) - x0;
  for (let j = 0; j < H; j++) { const y = Math.floor(oy + (ay + j + 0.5 - oy) / ey) - y0; if (y < 0 || y >= h) continue; for (let i = 0; i < W; i++) { const x = cx[i]; if (x >= 0 && x < w) d[j * W + i] = s[y * w + x]; } }
  return { im: out, x0: ax, y0: ay, w: W, h: H };
}
// a mão de quem é maior (ou menor) fica em outro lugar: a arma, o chapéu e o que vai nas costas vão junto
function ancoraEm(u, q, linha, a) {
  if (!u.esc || u.esc[0] === 1 && u.esc[1] === 1) return a;
  const k = '_e' + q + linha; if (u[k]) return u[k];
  const [ex, ey] = u.esc, m = CARA && CARA.maos[ROUPA_DE[u.raca] || u.raca], P = m && (m[linha + ',' + q] || m[linha + ',parado']) || [0, 0], f = v => [v[0] * ex, v[1] * ey];
  const r = { ...a, cab: f(a.cab), cos: f(a.cos), mao: [Math.round(a.mao[0] + P[0] * (ex - 1)), Math.round(a.mao[1] + P[1] * (ey - 1))] }; if (a.pe) { r.pe = f(a.pe); r.pd = f(a.pd); }
  return (u[k] = r);
}
// montar uma pose nova custa uns 2 milésimos. Com várias pessoas trocando de pose no mesmo quadro da tela, só uma é montada por vez (fora a
// sua): a outra fica com a pose de antes por um sessenta avos de segundo
let montou = 0;
export const novoQuadro = () => { montou = 0; };
export function espera(p, u, q, linha) {
  const a = p.ultA; if (!montou || !a || a.u.chave !== u.chave || !QUADROS.has(a.nome) || QUADROS.has(u.chave + '|' + q + linha) || p.esperou === 2) { p.esperou = 0; return null; }
  p.esperou = (p.esperou || 0) + 1; return a;
}
// corta e põe a peça, no papel de montar (px), com a origem em x0, y0
function trocaMembro(f, chave, w, h, x0, y0) {
  const C = f.corte && CAMADA[f.corte], r = C && C.quadros && C.quadros[chave], P = CAMADA[f.peca], p = P && P.quadros && P.quadros[chave];
  if (r) {
    const [sx, sy, sw, sh, fx, fy] = r, k = lerCorte(C, sx, sy, sw, sh), im = px.getImageData(0, 0, w, h), d = new Uint32Array(im.data.buffer), v = d.slice(), some = [];
    for (let j = 0; j < sh; j++) { const y = j + fy - y0; if (y < 0 || y >= h) continue; for (let i = 0; i < sw; i++) { const o = (j * sw + i) * 4, x = i + fx - x0; if (!k[o + 3] || x < 0 || x >= w) continue;
      if (k[o + 2] === 255) { if (d[y * w + x]) some.push(y * w + x); d[y * w + x] = 0; }
      else { const X = Math.max(0, Math.min(w - 1, x + k[o] - 128)), Y = Math.max(0, Math.min(h - 1, y + k[o + 1] - 128)); d[y * w + x] = v[Y * w + X]; } } }
    const claro = (q, ok) => { if (!ok) return false; const c = d[q]; return c >>> 24 && (c & 255) + (c >> 8 & 255) + (c >> 16 & 255) >= 190; }, risco = [];   // a linha escura em volta, onde o corte abriu
    for (const q of some) { const x = q % w; if (!d[q] && (claro(q - 1, x > 0) || claro(q + 1, x < w - 1) || claro(q - w, q >= w) || claro(q + w, q + w < d.length))) risco.push(q); }
    for (const q of risco) d[q] = 0xff141826;
    px.putImageData(im, 0, 0);
  }
  if (p) px.drawImage(P.img, p[0], p[1], p[2], p[3], p[4] - x0, p[5] - y0, p[2], p[3]);
}
const lx = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
function lerCorte(C, sx, sy, w, h) { lx.canvas.width = w; lx.canvas.height = h; lx.drawImage(C.img, sx, sy, w, h, 0, 0, w, h); return lx.getImageData(0, 0, w, h).data; }
// vira o desenho em volta do pé
function vira(im, x0, ox) { const w = im.width, h = im.height, s = new Uint32Array(im.data.buffer), out = new ImageData(w, h), d = new Uint32Array(out.data.buffer); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) d[j * w + i] = s[j * w + w - 1 - i]; return { im: out, x0: 2 * ox - x0 - w }; }
// monta um quadro: { img, k } no mesmo jeito das folhas de arte.js
export function quadro(u, q, linha0, mapaDeCores) {
  const falta = folhasDaFalta(u.raca, u.membros), troca = espelhado(u.membros), linha = troca ? (8 - linha0) % 8 : linha0;
  const sep = folhaDe(q);   // trocou de roupa bem agora e a folha do gesto ainda não veio: um instante parado, nunca pela metade
  if (sep && !(u.R[sep] && u.camadas.every(c => { const f = CAMADA[nomeDa(u.raca, c) + sep]; return f && (f.img || f.falhou || f.nada); }))) q = 'parado';
  const chave = u.chave + '|' + q + linha0, ja = QUADROS.get(chave);
  if (ja) { QUADROS.delete(chave); QUADROS.set(chave, ja); return ja.a; }
  const cg = folhaDe(q), { info } = u.R, col = cg ? u.R[cg + 'Col'] : u.R.col, lc = linha + ',' + (col[q] ?? 0), ps = [], km = cg + '|' + lc;
  let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1;
  for (const c of u.camadas) {
    const f = CAMADA[nomeDa(u.raca, c) + cg], r = f && f.quadros && f.quadros[lc]; if (!r) continue;
    ps.push([f.img, r, c[0] === '%', c]); x0 = Math.min(x0, r[4]); y0 = Math.min(y0, r[5]); x1 = Math.max(x1, r[4] + r[2]); y1 = Math.max(y1, r[5] + r[3]);
  }
  if (!ps.length) return null;
  for (const f of falta) { const P = CAMADA[f.peca], r = P && P.quadros && P.quadros[km]; if (r) { x0 = Math.min(x0, r[4]); y0 = Math.min(y0, r[5]); x1 = Math.max(x1, r[4] + r[2]); y1 = Math.max(y1, r[5] + r[3]); } }
  const w = x1 - x0, h = y1 - y0;
  if (px.canvas.width < w || px.canvas.height < h) { px.canvas.width = Math.max(px.canvas.width, w); px.canvas.height = Math.max(px.canvas.height, h); }
  px.clearRect(0, 0, w, h);
  const resta = [...falta];
  for (const [img, [sx, sy, sw, sh, dx, dy], marca, cam] of ps) { for (let i = 0; i < resta.length; i++) if (LARGA[resta[i].onde].includes(cam)) trocaMembro(resta.splice(i--, 1)[0], km, w, h, x0, y0);
    px.globalCompositeOperation = marca ? 'source-atop' : 'source-over'; px.drawImage(img, sx, sy, sw, sh, dx - x0, dy - y0, sw, sh); }
  px.globalCompositeOperation = 'source-over';
  for (const f of resta) trocaMembro(f, km, w, h, x0, y0);
  if (!u.mapa) u.mapa = mapaDeCores(CARA && u.camadas.some(daCara) ? { ...info.paleta, ...CARA.paleta } : info.paleta, u.cores);
  let im = px.getImageData(0, 0, w, h); const d = im.data;
  if (u.mapa.size) for (let i = 0; i < d.length; i += 4) {
    if (!d[i + 3]) continue;
    const n = u.mapa.get((d[i] << 16) | (d[i + 1] << 8) | d[i + 2]);
    if (n) { d[i] = n[0]; d[i + 1] = n[1]; d[i + 2] = n[2]; }
  }
  if (troca) { const v = vira(im, x0, info.pes[0]); im = v.im; x0 = v.x0; }
  let c = null;
  if (QUADROS.size >= MAX) { const [velha, v] = QUADROS.entries().next().value; QUADROS.delete(velha); c = v.c; }
  if (!c) c = document.createElement('canvas');
  const P = u.esc && (u.esc[0] !== 1 || u.esc[1] !== 1) ? estica(im, x0, y0, info.pes, u.esc) : { im, x0, y0, w, h };
  c.width = P.w; c.height = P.h; c.getContext('2d').putImageData(P.im, 0, 0);
  c.src = 'heroi:' + chave;   // o nome do desenho: a sombra é guardada por ele, e este papel é reaproveitado por outro quadro
  montou++; const a = { nome: chave, img: c, d: info.dens, ox: info.pes[0], oy: info.pes[1], k: [0, 0, P.w, P.h, P.x0, P.y0], u, q, vira: troca };
  QUADROS.set(chave, { c, a });
  return a;
}
