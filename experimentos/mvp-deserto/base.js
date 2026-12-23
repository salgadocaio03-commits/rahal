// Rahal, mini jogo (v63): a base, um lugar seu no deserto. Plano em docs/design/2026-12-23-base.md.
// Estado em G.base = { b, catou }: b é a base (null até fincar a estaca) e catou guarda o dia em que cada pedra ou barreiro foi mexido.
// Nada aqui avisa, cobra ou tranca: o martelo está à venda, e quem quiser finca a estaca.
// Desenhos em arte/nitido/base/ (fazer_base.py), no dobro da resolução, carregados só quando fazem falta.
// PEÇA NOVA: uma linha em PECAS, o desenho em fazer_base.py e, se ela faz alguma coisa, um caso em rotulo() e em usa().
import { ITENS, ICONE, conta, tira, guarda, novaGrade } from './itens.js?v=61';
import { E, A, AP } from './entrada.js?v=61';
import { LUGAR, RUAS, TRILHAS, ROTAS, OASIS, MURALHA, MW, MH } from './mundo.js?v=61';
import { LAGO, PARADAS, COMBOIO, pertoDaEstrada } from './terras.js?v=61';

const V = '?v=61', PASTA = 'arte/nitido/base/';
export const TERRENO = { w: 1080, h: 620 };   // meia largura e meia altura do que é seu, contando da estaca
const MALHA = 20;

// custo em itens; h: horas de trabalho; cx: o que barra o passo, contando do pé [x, y, largura, altura]; lado: tem desenho virado de lado; uma: só cabe uma
export const PECAS = {
  marco: { nome: 'Estaca', custo: { lenha: 2, trapos: 1 }, h: 0, raio: 14, pe: [44, 26] },
  tenda: { nome: 'Tenda', aba: 0, custo: { lona: 2, lenha: 4 }, h: 2, cx: [-100, -76, 200, 90], lado: { cx: [-96, -70, 190, 122] }, obra: 'obra_p', como: 'tenda',
    desc: 'Pano, corda e um tapete na porta. Dá para dormir e esperar a tempestade passar.' },
  fogo: { nome: 'Fogueira de pedra', aba: 0, custo: { pedra: 4, lenha: 3 }, h: 1, raio: 34, pe: [90, 60], obra: 'obra_p', como: 'fogueira',
    desc: 'O círculo de pedra fica. Com uma lenha ela acende e assa o que você tiver, sem montar tudo de novo.' },
  bau: { nome: 'Baú', aba: 0, custo: { madeira: 1, sucata: 4 }, h: 1, cx: [-47, -26, 94, 34], obra: 'obra_p', desc: 'Tábua, dobradiça e fecho. O que está nele também serve para construir.' },
  cocho: { nome: 'Cocho e estaca do bicho', aba: 0, custo: { lenha: 4, barro: 4 }, h: 2, cx: [-86, -30, 162, 42], lado: { cx: [-30, -74, 60, 118] }, obra: 'obra_p',
    desc: 'Amarra o bicho de carga e deixa comida e água para ele, mesmo com você longe.' },
};
const ABAS = ['Acampamento'];
const MEXE = 'Mudar ou desmontar';
// um item, muitos itens
const NOME = { lenha: ['lenha', 'lenhas'], trapos: ['trapo', 'trapos'], lona: ['lona', 'lonas'], pedra: ['pedra', 'pedras'], barro: ['barro', 'barros'], sucata: ['sucata', 'sucatas'], madeira: ['madeira', 'madeiras'], chapa: ['chapa de navio', 'chapas de navio'], ferro: ['ferro', 'ferros'], sal: ['sal', 'sais'], lampiao: ['lampião', 'lampiões'] };
const EXTENSO = ['', 'uma hora', 'duas horas', 'três horas', 'quatro horas', 'cinco horas', 'seis horas', 'sete horas', 'oito horas', 'nove horas', 'dez horas'];

// ---------- a água debaixo do chão: onde ela passa o barro aparece na superfície ----------
const sorte = (i, j, k = 0) => { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) + Math.imul(k, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1103515245); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
export function aguaEmbaixo(x, y) {
  if ([OASIS, LAGO].some(o => Math.hypot(o.x - x, o.y - y) < o.rx + 2200)) return true;
  const L = 3200, i = Math.floor(x / L), j = Math.floor(y / L), u = x / L - i, v = y / L - j, s = t => t * t * (3 - 2 * t), p = (a, b) => sorte(i + a, j + b, 7);
  const a = p(0, 0) + (p(1, 0) - p(0, 0)) * s(u), b = p(0, 1) + (p(1, 1) - p(0, 1)) * s(u);
  return a + (b - a) * s(v) > 0.53;
}

export function criaBase(C) {
  const { G, M, eu, dist, entre, som, aviso, escolhas, serGrade, desGrade, CARGAS, TELA, bandidos } = C;
  const $ = id => document.getElementById(id);
  const S = () => G.base, B = () => G.base && G.base.b;
  const agora = () => G.dia * 1440 + G.min;
  let coisas = [], barreiros = [], ondeB = '', tClaro = 0, tCata = 0, montou = 0;

  // ---------- os desenhos ----------
  let info = null; const IMGS = {}, chegando = {};
  const temInfo = fetch(PASTA + 'base.json' + V).then(r => r.json()).then(j => { info = j; }).catch(() => {});
  // cada desenho vira uma imagem do tamanho do mundo com a versão nítida pendurada em N (é o que nitido.js devolve para quem desenha)
  function pinta(nome, espelho) {
    const im = chegando[nome].im, p = info.pecas[nome], d = info.d, k = nome + (espelho ? '*' : '');
    const faz = (w, h, sombra) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); if (espelho) { g.translate(w, 0); g.scale(-1, 1); } g.drawImage(im, 0, 0, w, h);
      if (sombra) { g.globalCompositeOperation = 'source-in'; g.fillStyle = 'rgb(84, 46, 26)'; g.fillRect(0, 0, w, h); c.sombra = true; } return c; };
    const [w, h] = p.tam, ox = espelho ? w - p.pe[0] : p.pe[0], oy = p.pe[1], c = faz(w, h);
    c.ox = ox; c.oy = oy; c.N = { img: faz(im.width, im.height), sil: faz(w >> 1, h >> 1, true), ox, oy, w, h, px: ox * d, py: oy * d, d };
    return (IMGS[k] = c);
  }
  function carrega(nome) {
    if (!chegando[nome]) { const q = chegando[nome] = { im: new Image() };
      q.ok = temInfo.then(async () => { q.im.src = PASTA + nome + '.png' + V; await q.im.decode(); pinta(nome, false); if (nome !== 'barreiro') pinta(nome, true); }).catch(e => { console.error('base: faltou o desenho ' + nome, e && e.message); }); }
    return chegando[nome].ok;
  }
  // giro 0 é de frente, 1 de lado; 2 e 3 são os mesmos espelhados. Peça sem desenho de lado só espelha.
  const giros = t => (PECAS[t].lado ? 4 : 2);
  const desenhoDe = (t, g) => { const lado = !!PECAS[t].lado && g % 2 === 1, esp = PECAS[t].lado ? g > 1 : g === 1; return [t + (lado ? '_l' : ''), esp]; };
  const imagem = (t, g) => { const [n, e] = desenhoDe(t, g); return IMGS[n + (e ? '*' : '')]; };
  const deQue = p => (p.obra > 0 ? [PECAS[p.t].obra || 'obra_p', false] : desenhoDe(p.t, p.g));
  const caixaDe = (t, g) => { const P = PECAS[t], [, e] = desenhoDe(t, g), q = P.lado && g % 2 === 1 ? P.lado.cx : P.cx; return q && (e ? [-q[0] - q[2], q[1], q[2], q[3]] : q); };
  function pisada(t, g, x, y) { const q = caixaDe(t, g), [w, h] = PECAS[t].pe || []; return q ? [x + q[0], y + q[1], q[2], q[3]] : [x - w / 2, y - h * 0.6, w, h]; }

  // ---------- as peças no mundo ----------
  function some(c) { const i = M.coisas.indexOf(c); if (i >= 0) M.coisas.splice(i, 1); const f = M.fogos.indexOf(c); if (f >= 0) M.fogos.splice(f, 1); }
  function monta() {   // refaz todas as peças da base a partir do estado
    for (const c of coisas) some(c); coisas = []; const n = ++montou;
    if (!B()) return Promise.resolve();
    const nomes = new Set(B().pecas.map(p => deQue(p)[0]));
    return Promise.all([...nomes].map(carrega)).then(() => { if (n !== montou || !B()) return; for (const p of B().pecas) poe(p); limpaChao(); });
  }
  function poe(p) {
    const P = PECAS[p.t], [nome, e] = deQue(p), im = IMGS[nome + (e ? '*' : '')]; if (!im) return;
    const c = { tipo: 'peca', nome: p.obra > 0 ? 'obra' : P.como || 'base_' + p.t, x: p.x, y: p.y, img: im, ox: im.ox, oy: im.oy, base: p, usa: 'base', alcance: 105 }, q = caixaDe(p.t, p.g);
    if (p.obra > 0) { c.raio = 0; c.alcance = 90 + (q ? q[2] / 4 : 0); } else if (q) { c.caixas = [q]; c.raio = Math.min(q[2], q[3]) / 2; c.alcance = q[2] / 2 + 62; } else c.raio = P.raio;
    if (p.t === 'fogo' && !p.obra) { c.r = 260; c.fogo = agora() < (p.fim || 0); M.fogos.push(c); }
    M.coisas.push(c); coisas.push(c); return c;
  }
  // mato seco e pedrinha embaixo de uma peça saem do caminho; voltam quando ela sai
  const MIUDO = ['pedra_pequena', 'arbusto', 'sal', 'ossos_bicho'];
  let tirados = [];
  function limpaChao() {
    for (const c of tirados) c.oculto = false; tirados = []; if (!B()) return;
    const ps = B().pecas.map(p => pisada(p.t, p.g, p.x, p.y));
    for (const c of M.coisas) if (MIUDO.includes(c.nome) && !c.oculto && ps.some(([x, y, w, h]) => c.x > x - 34 && c.x < x + w + 34 && c.y > y - 26 && c.y < y + h + 26)) { c.oculto = true; tirados.push(c); }
  }

  // ---------- onde dá ----------
  const seg = (l, x, y, d) => l.some((b, i) => { if (!i) return false; const [ax, ay] = l[i - 1], dx = b[0] - ax, dy = b[1] - ay, t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(x - ax - dx * t, y - ay - dy * t) < d; });
  const pts = l => (l.pts || l).map(p => (Array.isArray(p) ? p : [p.x, p.y]));
  const VIAS = [...RUAS, ...TRILHAS, ...(Array.isArray(ROTAS) ? ROTAS : Object.values(ROTAS)), COMBOIO].map(pts).filter(l => l.length > 1);
  function porqueNaoAqui(x, y) {   // para a estaca: null quando pode
    if (eu.sub) return 'Aqui embaixo não.';
    if (x < TERRENO.w + 100 || y < TERRENO.h + 400 || x > MW - TERRENO.w - 100 || y > MH - TERRENO.h - 200) return 'O mundo acaba logo ali. Longe demais de tudo.';
    const l = Object.values(LUGAR).find(l => Math.hypot(l.x - x, (l.y - y) * 1.3) < 2100); if (l) return 'Aqui já tem dono: ' + l.nome + ' fica logo ali.';
    if (x > MURALHA.x0 - 1500 && x < MURALHA.x1 + 1500 && y > MURALHA.y0 - 1100 && y < MURALHA.y1 + 1100) return 'Perto demais da cidade. Aqui já tem dono.';
    if (PARADAS.some(([a, b]) => Math.hypot(a - x, b - y) < 1500)) return 'Perto demais do poço da estrada. Ele é de todo mundo.';
    if ([OASIS, LAGO].some(o => Math.hypot(o.x - x, o.y - y) < o.rx + 900)) return 'Perto demais da água. Muita gente e muito bicho passam aqui.';
    if (pertoDaEstrada(x, y, 760) || VIAS.some(v => seg(v, x, y, 760))) return 'Perto demais da estrada. O terreno ia ficar no meio do caminho.';
    if (barrado(x - 40, y - 30, 80, 50)) return 'Tem coisa no caminho.';
    return null;
  }
  // alguma coisa do mundo (que não seja miudeza nem peça da base) encosta neste retângulo?
  function barrado(x, y, w, h) {
    for (const c of M.coisas) {
      if (c.tipo !== 'peca' || c.base || c.barreiro || c.oculto || c.chao || MIUDO.includes(c.nome) || Math.abs(c.x - x) > 1200 || Math.abs(c.y - y) > 900) continue;
      if (c.caixas) { if (c.caixas.some(([a, b, cw, ch]) => c.x + a < x + w && c.x + a + cw > x && c.y + b < y + h && c.y + b + ch > y)) return true; }
      else { const r = c.raio || 20; if (c.x + r > x && c.x - r < x + w && c.y + r * 0.55 > y && c.y - r * 0.55 < y + h) return true; }
    }
    return false;
  }
  function cabePeca(t, g, x, y, ignora) {   // null ou o motivo
    const b = B(), [px, py, w, h] = pisada(t, g, x, y);
    if (px < b.x - TERRENO.w || px + w > b.x + TERRENO.w || py < b.y - TERRENO.h || py + h > b.y + TERRENO.h) return 'fora do seu terreno';
    for (const p of b.pecas) { if (p === ignora) continue; const [a, c, pw, ph] = pisada(p.t, p.g, p.x, p.y), f = 8; if (a < px + w + f && a + pw > px - f && c < py + h + f && c + ph > py - f) return 'encosta em outra peça'; }
    if (barrado(px, py, w, h)) return 'tem coisa no caminho';
    const gente = [eu, ...C.gente].find(p => !p.oculto && !p.sub && p.x > px - 14 && p.x < px + w + 14 && p.y > py - 8 && p.y < py + h + 8); if (gente) return gente === eu ? 'você está em cima' : 'tem alguém em cima';
    return null;
  }
  const noTerreno = (o = eu, f = 60) => !!B() && !o.sub && Math.abs(o.x - B().x) < TERRENO.w + f && Math.abs(o.y - B().y) < TERRENO.h + f;
  const briga = () => bandidos.some(b => !b.caido && b.ia === 'luta' && dist(b, eu) < 900) || C.bravas().some(f => f.ia === 'luta' && dist(f, eu) < 800);
  const pode = () => noTerreno() && !briga() && !eu.caido && !G.evento;

  // ---------- o material: vem da mochila, dos baús da base e do bicho de carga que estiver no terreno ----------
  function grades() {
    const l = [eu.corpo.grade]; if (!noTerreno()) return l;
    for (const p of B().pecas) if (p.grade && !p.obra) l.push(p.grade);
    for (const f of CARGAS) if (f.dono && !f.caido && noTerreno(f)) l.push(f.grade);
    return l;
  }
  const tenho = id => grades().reduce((s, g) => s + conta(g, id), 0);
  const falta = custo => Object.entries(custo).filter(([id, n]) => tenho(id) < n).map(([id, n]) => [id, n - tenho(id)]);
  function gasta(custo) { for (const [id, n] of Object.entries(custo)) { let q = n; for (const g of grades()) { const k = Math.min(q, conta(g, id)); if (k) { tira(g, id, k); q -= k; } } } }
  const diz = (id, n) => n + ' ' + NOME[id][n > 1 ? 1 : 0];
  const lista = l => l.join(', ').replace(/, ([^,]*)$/, ' e $1');
  function entrega(id, n) { for (const g of grades()) { if (n <= 0) return; n = guarda(g, id, n); } if (n > 0) C.larga(id, n); }   // devolve material: onde couber, ou no chão

  // ---------- o martelo ----------
  function martelo() {
    if (eu.sub) { som.nao(); aviso('Aqui dentro não. Um lugar seu precisa de céu em cima.', 2.5); return; }
    if (noTerreno()) { if (pode()) abre(); else { som.nao(); aviso('Agora não.', 1.5); } return; }
    if (B()) {
      escolhas('O seu lugar', [
        { txt: 'Deixar como está', f: () => {} },
        { txt: 'Largar aquele e fincar outra estaca aqui', desc: 'O que está de pé lá, e o que está guardado nos baús, fica para quem achar.', f: () => fincar(true) },
      ]); return;
    }
    fincar(false);
  }
  function fincar(troca) {
    const f = falta(PECAS.marco.custo);
    if (f.length) { som.nao(); aviso('Uma estaca pede um pouco de lenha e um trapo para a bandeira.', 3); return; }
    carrega('marco'); carrega('obra_p');
    pega('marco', { estaca: true, troca });
  }

  // ---------- encaixar ----------
  function pega(t, ex = {}) {
    for (const n of new Set([0, 1].map(g => desenhoDe(t, g)[0]))) carrega(n);
    const o = ex.move, s = Math.sin(eu.ang), k = Math.cos(eu.ang), prof = (caixaDe(t, 0) || [0, 0, 0, 40])[3];
    G.monta = { base: true, t, g: o ? o.g : 0, x: o ? o.x : eu.x + s * 170, y: o ? o.y : eu.y + (k < 0 ? k * 90 : k * 70 + prof + 20), ok: false, solta: 0.15, ...ex };
    eu.alvoMouse = null; eu.vx = eu.vy = 0; if (eu.estado !== 'livre' && !eu.caido) { eu.estado = 'livre'; eu.acao = null; }
    fecha(); dica(true);
  }
  const encaixando = () => !!(G.monta && G.monta.base);
  function larga(volta) { const m = G.monta; G.monta = null; dica(false); if (volta && m && !m.estaca) abre(m.move ? MEXE : PECAS[m.t].aba); else som.menu(); }
  function encaixa(dt) {
    const m = G.monta, mx = A.movX(), my = A.movY(), f = Math.hypot(mx, my), cam = C.cam(); m.solta -= dt;
    if (f > 0.1) { m.mouse = false; const v = (E.teclas.has('ShiftLeft') || E.pad.segura.has(4) ? 90 : 330) * Math.min(1, f) / f * dt; m.x += mx * v; m.y += my * v * 0.8; }
    else if (m.ux !== undefined && Math.hypot(E.mouse.x - m.ux, E.mouse.y - m.uy) > 2 && !E.usaPad) m.mouse = true;
    m.ux = E.mouse.x; m.uy = E.mouse.y;
    if (m.mouse) { m.x = E.mouse.x + cam.x; m.y = E.mouse.y + cam.y; }
    const c = m.estaca ? eu : B(), lw = m.estaca ? 420 : TERRENO.w, lh = m.estaca ? 300 : TERRENO.h; m.x = Math.max(c.x - lw, Math.min(c.x + lw, m.x)); m.y = Math.max(c.y - lh, Math.min(c.y + lh, m.y));
    m.px = m.estaca ? m.x : Math.round((m.x - c.x) / MALHA) * MALHA + c.x; m.py = m.estaca ? m.y : Math.round((m.y - c.y) / MALHA) * MALHA + c.y;
    if (E.apertou.has('KeyR') || E.pad.aperta.has(2)) { m.g = (m.g + 1) % giros(m.t); som.menu(); }
    m.nao = m.estaca ? porqueNaoAqui(m.px, m.py) : cabePeca(m.t, m.g, m.px, m.py, m.move); m.ok = !m.nao;
    if (m.solta > 0) return;
    if (E.apertou.has('KeyB') || E.pad.aperta.has(1)) { larga(true); return; }
    if (E.apertou.has('KeyE') || E.apertou.has('Enter') || E.apertou.has('Space') || E.pad.aperta.has(0) || E.pad.aperta.has(3) || E.mouse.clique) {
      if (!m.ok) { som.nao(); aviso(m.estaca ? m.nao : 'Não cabe aqui: ' + m.nao + '.', 2.4); return; }
      solta(m);
    }
  }
  function solta(m) {
    const P = PECAS[m.t], x = Math.round(m.px), y = Math.round(m.py);
    if (m.estaca) {
      if (falta(P.custo).length) { G.monta = null; dica(false); som.nao(); return; }
      gasta(P.custo); G.monta = null; dica(false); S().b = { x, y, dia: G.dia, pecas: [{ t: 'marco', g: 0, x, y, obra: 0 }] };
      monta(); som.picareta('ferro'); poeira(x, y, 14); C.vibra(); C.descobre(x, y);
      C.lembra(m.troca ? 'Larguei o lugar antigo e finquei a estaca em outro canto.' : 'Finquei uma estaca na areia. Pela primeira vez, um pedaço de chão é meu.');
      aviso('A estaca entra fundo. Este pedaço de chão é seu. ' + (E.usaPad ? 'Segure Select' : 'B') + ' para construir.', 5); return;
    }
    if (m.move) { Object.assign(m.move, { x, y, g: m.g }); G.monta = null; dica(false); monta(); som.cata(); poeira(x, y, 10); return; }
    if (falta(P.custo).length) { larga(true); som.nao(); return; }
    gasta(P.custo); G.monta = null; dica(false);
    B().pecas.push({ t: m.t, g: m.g, x, y, obra: P.h, ...(m.t === 'bau' ? { grade: novaGrade(8, 6) } : {}) });
    monta(); som.cata(); poeira(x, y, 10); C.vibra();
  }
  const poeira = (x, y, n) => { for (let i = 0; i < n; i++) G.poeira.push({ x: x + entre(-50, 50), y: y - entre(0, 20), vx: entre(-50, 50), vy: entre(-50, -10), t: 0, v: entre(0.4, 0.9), tam: 2, c: [206, 164, 110] }); };
  // a câmera: vai com a peça no controle e no teclado; no mouse, só anda quando ele encosta na beirada
  function foco() {
    if (!encaixando()) return null; const m = G.monta, v = C.vista(); if (!m.mouse) return { x: (m.px ?? m.x), y: (m.py ?? m.y) - 40 };
    const bx = v.w * 0.13, by = v.h * 0.13, ax = E.mouse.x < bx ? -1 : E.mouse.x > v.w - bx ? 1 : 0, ay = E.mouse.y < by ? -1 : E.mouse.y > v.h - by ? 1 : 0; return { x: v.x + v.w / 2 + ax * 90, y: v.y + v.h / 2 + ay * 70 };
  }
  function fantasma(g) {
    const m = G.monta, x = Math.round(m.px ?? m.x), y = Math.round(m.py ?? m.y), im = imagem(m.t, m.g), cor = m.ok ? '110, 200, 90' : '216, 70, 50', [a, b, w, h] = pisada(m.t, m.g, x, y);
    if (!m.estaca) { const q = B(); g.fillStyle = 'rgb(255, 240, 200)'; for (let i = -5; i <= 5; i++) for (let j = -4; j <= 4; j++) { const k = 0.7 - 0.12 * (Math.abs(i) + Math.abs(j)); if (k > 0) { g.globalAlpha = k; g.fillRect(x + i * MALHA * 2 - 1, y + j * MALHA * 2 - 1, 2, 2); } }
      g.globalAlpha = 0.5; g.strokeStyle = '#f0dcb0'; g.lineWidth = 2; g.setLineDash([10, 10]); g.strokeRect(q.x - TERRENO.w, q.y - TERRENO.h, TERRENO.w * 2, TERRENO.h * 2); g.setLineDash([]); }
    g.globalAlpha = 1; g.fillStyle = `rgba(${cor}, .3)`; g.fillRect(a, b, w, h); g.strokeStyle = `rgb(${cor})`; g.lineWidth = 2; g.setLineDash([7, 5]); g.strokeRect(a, b, w, h); g.setLineDash([]);
    if (im) { const N = im.N.d <= Math.max(1, TELA.dens) ? im.N : null; g.globalAlpha = 0.8 + Math.sin(G.t * 5) * 0.08; g.filter = m.ok ? 'drop-shadow(0 0 5px rgb(140, 240, 100))' : 'sepia(1) saturate(4.5) hue-rotate(-45deg)'; if (N) g.drawImage(N.img, x - N.ox, y - N.oy, N.w, N.h); else g.drawImage(im, x - im.ox, y - im.oy); g.filter = 'none'; }
    g.globalAlpha = 0.6; g.strokeStyle = `rgb(${cor})`; g.setLineDash([7, 5]); g.strokeRect(a, b, w, h); g.setLineDash([]); g.globalAlpha = 1;   // o pé por cima, para se ver atrás do desenho
  }

  // ---------- a tela: a lista de peças e a dica de baixo ----------
  const css = document.createElement('style'); css.textContent = `
  #base { position: absolute; inset: 0; display: none; align-items: center; justify-content: center; background: rgba(12, 8, 5, .55); z-index: 5; } #base.on { display: flex; }
  #base .cx { width: min(1060px, 92vw); max-height: 88vh; display: flex; flex-direction: column; gap: 14px; box-sizing: border-box; padding: 20px 24px; }
  #base .abas { display: flex; gap: 8px; align-items: center; } #base .abas span { padding: 6px 16px; font: 700 18px Cinzel, serif; border: 3px solid #5a3e24; background: #1e130b; color: #c8b490; cursor: pointer; }
  #base .abas span.sel { background: #6e4e2e; border-color: #f4c65a; color: #fff2cc; } #base .abas em { margin-left: auto; font-style: normal; color: #c8b490; display: flex; gap: 6px; align-items: center; }
  #base .meio { display: flex; gap: 22px; min-height: 0; } #base .pecas { display: grid; grid-template-columns: repeat(3, 150px); grid-auto-rows: 156px; gap: 10px; align-content: start; overflow-y: auto; min-height: 322px; max-height: 56vh; padding: 2px; }
  #base .p { border: 3px solid #5a3e24; background: #1e130b; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; padding: 6px 4px; box-sizing: border-box; cursor: pointer; text-align: center; font-size: 17px; line-height: 1.1; gap: 5px; }
  #base .p.sel { border-color: #f4c65a; background: #3a2616; } #base .p.nao img { opacity: .38; filter: grayscale(.7); } #base .p.nao { color: #a08c6c; } #base .p img { max-width: 132px; max-height: 100px; object-fit: contain; image-rendering: pixelated; margin: auto; }
  #base .det { flex: 1; font-size: 19px; line-height: 1.35; } #base h2 { margin: 0 0 6px; font: 700 27px Cinzel, serif; color: #f4d8a0; } #base .det p { margin: 0 0 12px; } #base .mat { display: flex; flex-wrap: wrap; gap: 8px 18px; }
  #base .mat span { display: flex; align-items: center; gap: 7px; } #base .mat img { width: 32px; height: 32px; object-fit: contain; image-rendering: pixelated; } #base .tem { color: #9fd07e; } #base .fal { color: #e8937c; } #base .cinza { color: #c8b490; }
  #base .pe { border-top: 2px solid #5a3e24; padding-top: 12px; display: flex; gap: 10px 22px; align-items: center; flex-wrap: wrap; font-size: 18px; } #base .pe span, #baseDica span { display: inline-flex; gap: 7px; align-items: center; }
  #baseDica { position: absolute; left: 50%; bottom: 5%; transform: translateX(-50%); display: none; gap: 20px; font-size: 20px; white-space: nowrap; } body.montando #dica { display: none; } #baseDica.on { display: flex; }`;
  document.head.append(css);
  const tela = document.createElement('div'); tela.id = 'base'; tela.innerHTML = '<div class="cx caixa"></div>'; const faixa = document.createElement('div'); faixa.id = 'baseDica'; faixa.className = 'caixa'; $('menu').parentNode.append(faixa, tela);
  const T = { on: false, aba: 0, sel: 0, l: [], espera: 0 };
  const bot = (tec, pad) => `<b class="botao${E.usaPad ? ' pad' : ''}">${E.usaPad ? pad : tec}</b>`;
  let dicaPad = null;
  function dica(on) {
    faixa.classList.toggle('on', on); document.body.classList.toggle('montando', on); if (!on) { dicaPad = null; return; } if (dicaPad === E.usaPad) return; dicaPad = E.usaPad; const m = G.monta;
    faixa.innerHTML = `<span>${bot('WASD', 'L')} mover</span><span>${bot('R', 'X')} girar</span><span>${bot('E', 'A')} encaixar</span><span>${bot('B', 'B')} ${m && m.estaca ? 'desistir' : 'voltar'}</span>`;
    $('dica').classList.remove('on');
  }
  const abas = () => [...ABAS, MEXE];
  function abre(aba = 0) {
    if (!B()) return; G.monta = null; dica(false); T.on = true; T.aba = typeof aba === 'string' ? abas().indexOf(aba) : aba; T.sel = 0; T.espera = 0.12; T.de = eu.vida;
    eu.vx = eu.vy = 0; $('dica').classList.remove('on'); tela.classList.add('on'); som.menu(); enche(); document.activeElement && document.activeElement.blur && document.activeElement.blur();
    Promise.all(Object.keys(PECAS).filter(t => t !== 'marco').map(carrega)).then(() => { if (T.on) mostra(); });
  }
  function fecha() { if (T.on) { T.on = false; tela.classList.remove('on'); } }
  function enche() {
    T.l = abas()[T.aba] === MEXE ? B().pecas.filter(p => p.t !== 'marco').sort((a, b) => dist(a, eu) - dist(b, eu)).map(p => ({ t: p.t, p }))
      : Object.keys(PECAS).filter(t => PECAS[t].aba === T.aba).map(t => ({ t, falta: falta(PECAS[t].custo) }));
    T.sel = Math.max(0, Math.min(T.sel, T.l.length - 1)); mostra();
  }
  const ondeFica = p => { const dx = p.x - eu.x, dy = p.y - eu.y; if (Math.hypot(dx, dy) < 150) return 'Bem do seu lado.'; const v = Math.abs(dy) > 60 ? (dy < 0 ? 'para cima' : 'para baixo') : '', h = Math.abs(dx) > 60 ? (dx < 0 ? 'para a esquerda' : 'para a direita') : ''; return 'Fica ' + [v, h].filter(Boolean).join(' e ') + ' de onde você está.'; };
  function detalhe(o) {
    if (!o) return '<p class="cinza">Nada de pé ainda, só a estaca.</p>'; const P = PECAS[o.t];
    if (o.p) return `<h2>${P.nome}</h2><p class="cinza">${o.p.obra > 0 ? 'Ainda em obra. ' : ''}${ondeFica(o.p)}</p><p>Mudar de lugar é de graça. Desmontar devolve metade do material${o.p.grade && o.p.grade.l.length ? ', e o que está dentro vai para o chão' : ''}.</p>`;
    return `<h2>${P.nome}</h2><p>${P.desc}</p><div class="mat">${Object.entries(P.custo).map(([id, n]) => { const t = tenho(id); return `<span class="${t >= n ? 'tem' : 'fal'}"><img src="${ICONE[id].url}">${ITENS[id].nome.split(' ')[0]} ${Math.min(t, n)} de ${n}</span>`; }).join('')}</div>
      <p class="cinza" style="margin-top:14px">${P.h > 1 ? 'Umas ' + EXTENSO[P.h] : 'Coisa de uma hora'} de trabalho.</p>${o.falta.length ? `<p class="fal">Falta ${lista(o.falta.map(([id, n]) => diz(id, n)))}.</p>` : ''}`;
  }
  function mostra() {
    const im = t => { const i = IMGS[t]; return i ? `<img src="${i.url || (i.url = i.N.img.toDataURL())}">` : ''; }, mexe = abas()[T.aba] === MEXE, o = T.l[T.sel];
    tela.firstChild.innerHTML = `<div class="abas">${abas().map((a, i) => `<span data-a="${i}" class="${i === T.aba ? 'sel' : ''}">${a}</span>`).join('')}<em>${bot('Q', 'LB')}${bot('E', 'RB')}</em></div>
      <div class="meio"><div class="pecas">${T.l.map((q, i) => `<div class="p${i === T.sel ? ' sel' : ''}${q.falta && q.falta.length ? ' nao' : ''}" data-i="${i}">${im(q.t)}<span>${PECAS[q.t].nome}</span></div>`).join('')}</div><div class="det">${detalhe(o)}</div></div>
      <div class="pe"><span data-f="ok">${bot('Enter', 'A')} ${mexe ? 'mudar de lugar' : 'pegar a peça'}</span>${mexe ? `<span data-f="tira">${bot('X', 'X')} desmontar</span>` : ''}<span data-f="sai">${bot('Esc', 'B')} fechar</span><span class="cinza" style="margin-left:auto">Conta a mochila, os baús daqui e o bicho de carga no terreno.</span></div>`;
    const s = tela.querySelector('.p.sel'); if (s && s.scrollIntoView) s.scrollIntoView({ block: 'nearest' });
  }
  tela.addEventListener('mousemove', e => { const p = e.target.closest('.p'); if (p && +p.dataset.i !== T.sel) { T.sel = +p.dataset.i; tela.querySelectorAll('.p').forEach((q, i) => q.classList.toggle('sel', i === T.sel)); tela.querySelector('.det').innerHTML = detalhe(T.l[T.sel]); } });
  tela.addEventListener('click', e => { if (T.espera > 0) return; const p = e.target.closest('.p'), a = e.target.closest('[data-a]'), f = e.target.closest('[data-f]');
    if (a) { T.aba = +a.dataset.a; T.sel = 0; som.menu(); enche(); } else if (p) { T.sel = +p.dataset.i; escolhe(); } else if (f) (f.dataset.f === 'ok' ? escolhe : f.dataset.f === 'tira' ? desmonta : () => { fecha(); som.menu(); })(); });
  function escolhe() {
    const o = T.l[T.sel]; if (!o) return som.nao();
    if (o.p) { som.menu(); return pega(o.t, { move: o.p }); }
    if (o.falta.length) { som.nao(); aviso('Falta ' + lista(o.falta.map(([id]) => NOME[id][0])) + '.', 2.4); return; }
    som.menu(); pega(o.t);
  }
  function desmonta() {
    const o = T.l[T.sel]; if (!o || !o.p) return som.nao(); const p = o.p;
    if (p.grade) for (const e of p.grade.l) C.largaIt(e.it, p.x, p.y);
    if (p.t === 'cocho') for (const f of CARGAS) if (f.cocho) f.cocho = false;
    B().pecas.splice(B().pecas.indexOf(p), 1);
    for (const [id, n] of Object.entries(PECAS[p.t].custo)) { const k = p.obra > 0 && p.obra === PECAS[p.t].h ? n : Math.floor(n / 2); if (k) entrega(id, k); }   // obra em que ninguém mexeu devolve tudo
    poeira(p.x, p.y, 16); som.cata(); monta(); enche();
  }
  let stick = 0;
  function passoLista(dt) {
    T.espera -= dt; if (!pode() || eu.vida < T.de - 0.01) { fecha(); return; } T.de = eu.vida; if (T.espera > 0) return;
    const n = T.l.length, ax = E.pad.segura.size && [12, 13, 14, 15].some(i => E.pad.segura.has(i)) ? [0, 0] : [E.pad.x, E.pad.y], k = Math.abs(ax[0]) > Math.abs(ax[1]) ? (ax[0] > 0.55 ? 1 : ax[0] < -0.55 ? -1 : 0) : ax[1] > 0.55 ? 3 : ax[1] < -0.55 ? -3 : 0, d = k !== stick ? k : 0; stick = k;
    if (AP.abaAnt() || AP.abaProx()) { T.aba = (T.aba + (AP.abaProx() ? 1 : -1) + abas().length) % abas().length; T.sel = 0; som.menu(); enche(); return; }
    const v = (A.dir() ? 1 : 0) - (A.esq() ? 1 : 0) + (A.baixo() ? 3 : 0) - (A.cima() ? 3 : 0) + d; if (v && n) { const s = Math.max(0, Math.min(n - 1, T.sel + v)); if (s !== T.sel) { T.sel = s; som.menu(); mostra(); } }
    if (AP.pega()) escolhe(); else if (abas()[T.aba] === MEXE && (E.apertou.has('KeyX') || E.pad.aperta.has(2))) desmonta();
    else if (E.apertou.has('KeyB') || E.apertou.has('KeyP') || AP.fecha()) { fecha(); som.menu(); }
  }

  // ---------- trabalhar numa obra: cada volta do relógio é até uma hora do dia; andar para ---------- 
  function trabalha(c) {
    const p = c.base; if (briga()) { som.nao(); aviso('Com gente atirando em você, não.', 2); return; }
    if (eu.need.sono > 0.95) { som.nao(); aviso('O martelo pesa na mão. Primeiro, dormir.', 2.5); return; }
    C.quebra(c, 2.1, () => {
      const h = Math.min(1, p.obra), n = eu.need; C.passaHoras(h); n.sede = Math.min(0.95, n.sede + 0.05 * h); n.fome = Math.min(0.95, n.fome + 0.035 * h); n.sono = Math.min(1, n.sono + 0.035 * h); C.treina(h);
      poeira(p.x, p.y, 8); p.obra = Math.max(0, p.obra - h); if (!B() || !B().pecas.includes(p)) return;
      if (p.obra > 0.01) { const v = coisas.find(k => k.base === p); if (v && !briga() && n.sede < 0.9) trabalha(v); return; }
      p.obra = 0; monta().then(() => C.empurra()); som.missao(); C.vibra(); pronta(p);
    });
  }
  const PRONTA = { tenda: 'A lona estica e para de bater. Hoje dá para dormir debaixo de alguma coisa.', fogo: 'O círculo fecha. Falta só a lenha.', bau: 'O fecho estala. O que é seu agora tem onde ficar.', cocho: 'A estaca não cede nem com o seu peso. Aguenta um bicho.' };
  function pronta(p) {
    aviso(PRONTA[p.t] || PECAS[p.t].nome + ' de pé.', 3.5);
    if (p.t === 'tenda' && !S().dormida) { S().dormida = 1; C.lembra('Ergui uma tenda no meu pedaço de chão.'); }
  }

  // ---------- usar as peças ----------
  const bichoPerto = p => CARGAS.filter(f => f.dono && !f.caido && !f.sub && dist(f, p) < 420), daqui = p => CARGAS.filter(f => f.cocho && f.dono && dist(f, p) < 420);
  function rotulo(c) {
    if (c.usa === 'pedraB') return 'Catar pedra'; if (c.usa === 'barroB') return 'Cavar barro'; if (c.usa !== 'base') return null; const p = c.base;
    if (p.obra > 0) return 'Trabalhar: ' + PECAS[p.t].nome.toLowerCase();
    return { marco: 'Construir', tenda: C.maquina() ? 'Desligar na tenda' : 'Dormir na tenda', fogo: c.fogo ? 'Pôr lenha no fogo' : 'Acender o fogo', bau: 'Abrir o baú', cocho: 'Mexer no cocho' }[p.t];
  }
  function usa(c) {
    if (c.usa === 'pedraB' || c.usa === 'barroB') { cata(c); return true; } if (c.usa !== 'base') return false; const p = c.base;
    if (p.obra > 0) trabalha(c);
    else if (p.t === 'marco') { if (pode()) abre(); else { som.nao(); aviso('Agora não.', 1.5); } }
    else if (p.t === 'tenda') { if (briga()) { som.nao(); aviso('Com o perigo aí fora, não.', 2); } else C.dormir(); }
    else if (p.t === 'fogo') {
      if (!tenho('lenha')) { som.nao(); aviso('Precisa de lenha. Galho seco de arbusto serve.', 2.5); return true; }
      if (c.fogo && p.fim - agora() > 20 * 60) { aviso('O fogo já tem lenha para a noite toda.', 2); return true; }
      gasta({ lenha: 1 }); p.fim = Math.max(agora(), p.fim || 0) + 4 * 60; c.fogo = true; som.achou();
    } else if (p.t === 'bau') C.abreBau('O baú do acampamento', p.grade);
    else if (p.t === 'cocho') cocho(p);
    return true;
  }
  const quanto = v => (v > 0.7 ? 'cheio' : v > 0.35 ? 'pela metade' : v > 0.02 ? 'no fundo' : 'vazio');
  function cocho(p) {
    const livre = bichoPerto(p).filter(f => !f.cocho), preso = daqui(p), a = f => 'a ' + f.nome;
    p.feno = p.feno || 0; p.agua = p.agua || 0;
    escolhas('O cocho', [
      ...livre.map(f => ({ txt: 'Amarrar ' + a(f), f: () => { Object.assign(f, { cocho: true, modo: 'fica' }); som.enfaixa(); aviso(f.nome + ' cheira o cocho e fica.', 2.5); } })),
      ...preso.map(f => ({ txt: 'Soltar ' + a(f), f: () => { Object.assign(f, { cocho: false, modo: 'segue' }); som.enfaixa(); } })),
      tenho('forragem') > 0 && p.feno < 0.95 && { txt: 'Pôr forragem', info: quanto(p.feno), f: () => { let n = 0; while (p.feno < 0.95 && tenho('forragem') > 0) { gasta({ forragem: 1 }); p.feno = Math.min(1, p.feno + 0.17); n++; } som.cata(); aviso(n > 1 ? 'O capim enche o cocho.' : 'Um punhado de capim no cocho.', 2); } },
      eu.corpo.agua > 0 && p.agua < 0.95 && { txt: 'Pôr água do cantil', info: quanto(p.agua), f: () => { p.agua = Math.min(1, p.agua + 0.15 * eu.corpo.agua); eu.corpo.agua = 0; som.bebe(); } },
      { txt: 'Olhar', f: () => aviso('O capim está ' + quanto(p.feno).replace('cheio', 'até a boca').replace('vazio', 'no fim') + (p.agua > 0.02 ? ', e tem água.' : ', e a água secou.'), 3) },
    ].filter(Boolean));
  }

  // ---------- catar pedra e barro (só para quem tem martelo ou base: senão a tela viveria cheia de "catar pedra") ----------
  const chave = c => c.barreiro ? 'b' + c.barreiro : 'p' + Math.round(c.x) + ',' + Math.round(c.y);
  const constroi = () => !!B() || conta(eu.corpo.grade, 'martelo') > 0;
  let pedras = [];
  function interativos() {
    if (eu.sub || !S() || encaixando()) return []; return pedras;
  }
  function olhaPedras() {
    pedras = []; if (!constroi()) return; const c0 = S().catou, livre = c => !(G.dia - c0[chave(c)] < 3);
    for (const c of M.coisas) if (Math.abs(c.x - eu.x) < 260 && Math.abs(c.y - eu.y) < 200 && !c.oculto) { if (c.nome === 'pedra_pequena' && !c.usa && livre(c)) pedras.push({ x: c.x, y: c.y, usa: 'pedraB', alcance: 78, c }); else if (c.barreiro && livre(c)) pedras.push({ x: c.x, y: c.y, usa: 'barroB', alcance: 110, c }); }
  }
  function cata(i) {
    const barro = i.usa === 'barroB', id = barro ? 'barro' : 'pedra';
    C.quebra(i.c, barro ? 3 : 1.8, () => {
      S().catou[chave(i.c)] = G.dia; const n = barro ? (conta(eu.corpo.grade, 'picareta') ? 8 : 6) : 3, sobra = guarda(eu.corpo.grade, id, n); if (sobra) C.larga(id, sobra); som.achou(); C.treina(0.2); if (barro) C.passaHoras(0.25); tCata = 0;
      aviso(barro ? 'Embaixo da casca seca o barro ainda está úmido. Tem água por aqui.' : 'Pedra boa de empilhar.', 2.2);
    });
  }
  // os barreiros: manchas de chão rachado onde a água passa por baixo. O lugar de cada um sai de uma conta fixa.
  const L = 1300;
  function poeBarreiros() {
    const i0 = Math.floor(eu.x / L), j0 = Math.floor(eu.y / L), k = eu.sub ? '' : i0 + ',' + j0; if (k === ondeB) return;
    if (!IMGS.barreiro) { carrega('barreiro'); return; } ondeB = k; for (const c of barreiros) some(c); barreiros = []; if (!k) return;
    for (let j = j0 - 1; j <= j0 + 1; j++) for (let i = i0 - 1; i <= i0 + 1; i++) { const q = barreiroEm(i, j); if (!q || M.terras.barra(q.x, q.y) || barrado(q.x - 110, q.y - 34, 220, 68)) continue;
      const im = IMGS.barreiro, c = { tipo: 'peca', nome: 'barreiro', barreiro: i + ',' + j, chao: true, x: q.x, y: q.y, img: im, ox: im.ox, oy: im.oy, raio: 0 }; M.coisas.push(c); barreiros.push(c); }
  }
  function barreiroEm(i, j) {
    if (sorte(i, j, 1) > 0.62) return null; const x = Math.round((i + 0.12 + sorte(i, j, 2) * 0.76) * L), y = Math.round((j + 0.12 + sorte(i, j, 3) * 0.76) * L);
    if (!aguaEmbaixo(x, y) || x < 300 || y < 400 || x > MW - 300 || y > MH - 300 || pertoDaEstrada(x, y, 170) || VIAS.some(v => seg(v, x, y, 170)) || Object.values(LUGAR).some(l => Math.hypot(l.x - x, l.y - y) < 1300) || [OASIS, LAGO].some(o => Math.abs(o.x - x) < o.rx + 160 && Math.abs(o.y - y) < o.ry + 120)) return null;
    return { x, y };
  }

  // ---------- o tempo passando ----------
  let ultimo = 0;
  function passo(dt) {
    if (!S()) return;
    if (T.on && (G.fala || G.menu || G.evento)) fecha();
    if (encaixando() && !C.semMao()) { dica(true); encaixa(dt); }
    const a = eu.acao; if (a && a.bate !== undefined && a.t >= a.bate) { a.bate += 0.55; som.cata(); if (a.c.base) { poeira(a.c.x, a.c.y, 2); som.bloqueio(0.05); } }
    if (encaixando() && (briga() || eu.caido || eu.estado === 'dano' || eu.sub || !G.monta.estaca && !noTerreno(eu, 400))) { G.monta = null; dica(false); }
    if ((tCata -= dt) < 0) { tCata = 0.25; poeBarreiros(); olhaPedras(); }
    if (!B()) return;
    if ((tClaro -= dt) < 0) { tClaro = 1.5; if (noTerreno(eu, 1500)) limpaChao(); }
    const t = agora(), min = ultimo ? Math.max(0, Math.min(3 * 1440, t - ultimo)) : 0; ultimo = t; if (!min) return;
    for (const c of coisas) if (c.base.t === 'fogo' && !c.base.obra) { const p = c.base, chuva = noTerreno() ? C.chuva() : 0; if (chuva > 0.3) p.fim -= chuva * 0.25 * min; c.fogo = t < (p.fim || 0); c.usa = c.fogo && C.temCru() ? null : 'base'; }
    for (const p of B().pecas) if (p.t === 'cocho' && !p.obra) for (const f of daqui(p)) {
      if (f.modo === 'segue') { f.cocho = false; continue; }
      if (f.fome > 0.35 && p.feno > 0) { const q = Math.min(f.fome, p.feno * 4.4); f.fome -= q; p.feno = Math.max(0, p.feno - q / 4.4); }
      if (f.sede > 0.35 && p.agua > 0) { const q = Math.min(f.sede, p.agua * 4); f.sede -= q; p.agua = Math.max(0, p.agua - q / 4); }
    }
  }
  const dados = () => { const s = S(); if (!s) return null; const lim = Object.fromEntries(Object.entries(s.catou).filter(([, d]) => G.dia - d < 3));
    return { ...s, catou: lim, b: s.b && { ...s.b, pecas: s.b.pecas.map(p => ({ ...p, ...(p.grade ? { grade: serGrade(p.grade) } : {}) })) }, cocho: CARGAS.map(f => !!f.cocho) }; };
  function comeca(d) {
    G.monta = null; dica(false); fecha(); ultimo = 0; ondeB = ''; pedras = []; for (const c of barreiros) some(c); barreiros = []; for (const c of tirados) c.oculto = false; tirados = [];
    const s = d ? JSON.parse(JSON.stringify(d)) : {}; G.base = { catou: {}, ...s, b: s.b || null };
    if (s.b) for (const p of s.b.pecas) if (p.grade) p.grade = desGrade(p.grade); CARGAS.forEach((f, i) => { f.cocho = !!(s.cocho || [])[i]; }); delete G.base.cocho;
    return monta();
  }
  // no mapa de papel: a estaca, para achar o caminho de volta
  function mapa(mg, k, cx, cy, rot) {
    if (!B()) return; const x = B().x * k - cx, y = B().y * k - cy; mg.fillStyle = '#2a1a0e'; mg.fillRect(x - 1.5, y - 13, 3, 15); mg.fillStyle = '#c8402e'; mg.beginPath(); mg.moveTo(x + 1, y - 13); mg.lineTo(x + 12, y - 9.5); mg.lineTo(x + 1, y - 6); mg.fill(); rot(mg, 'Meu lugar', x, y + 15, 12);
  }
  return { comeca, dados, passo, interativos, rotulo, usa, martelo, pode, abre, fecha, aberto: () => T.on, passoLista, encaixando, encaixa, larga, fantasma, foco, mapa, noTerreno,
    porqueNaoAqui, cabePeca, pega, monta, tenho, coisas: () => coisas, tela: T, solta, PECAS, barreiros: () => barreiros, aguaEmbaixo, carrega };
}
