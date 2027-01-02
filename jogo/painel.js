// Rahal: o menu do personagem, com abas. Personagem (o boneco com o que está vestindo, o estado do corpo,
// a carga e a defesa), Inventário (mochila em grade no estilo Kenshi, com o equipamento ao lado e, na loja, a grade do
// vendedor para comprar e vender arrastando), Mapa (com zoom), Diário e Controles.
// Funciona no controle (cursor), no teclado e no mouse (clicar pega e solta, botão direito usa).
import { urlSimbolo } from './historia.js?v=95';
import { anotado } from './cartas.js?v=95';
import { cheioTxt } from './vazio.js?v=95';
import { TIPOS, MAX, urlDe } from './marcas.js?v=95';
import { E, AP, tecla } from './entrada.js?v=95';
import { ITENS, SLOTS, SLOT_NOME, ICONE, tam, noLugar, cabe, guarda, guardaIt, pesoTotal, cargaMax, defesa, arma, armaDe, novaGrade, trocaMochila, nomeIt, corIt, descIt, precoIt, precoVendaIt, RARIDADE, EFEITOS, sorteia, fioDe, costuraDe, rearruma, fatorDe } from './itens.js?v=95';

const $ = id => document.getElementById(id);
const ABAS = [['personagem', 'Personagem'], ['inventario', 'Inventário'], ['treino', 'Treino'], ['mapa', 'Mapa'], ['diario', 'Diário'], ['mundo', 'Mundo'], ['controles', 'Controles']];
const CEL = 40;   // tamanho de uma casa da grade, em pixels da tela

export const PN = { aberto: false, aba: 'personagem', cur: { area: 'bolsa', x: 0, y: 0 }, mao: null, loja: null, dir: 0, zoomMapa: 8, mundoSel: 0, ctx: null, espera: 0 };

export function abrePainel(ctx, aba = 'personagem', loja = null, quem = 'eu') {
  Object.assign(PN, { quem: 'eu', balcao: loja, base: ctx, aberto: true, aba, ctx, loja, mao: null, espera: 0.12, cur: { area: 'bolsa', x: 0, y: 0 } });
  if (loja) PN.aba = 'inventario';
  if (loja && loja.corpo && loja.grade.l[0]) PN.cur = { area: 'loja', x: loja.grade.l[0].x, y: loja.grade.l[0].y };   // os bolsos de quem caiu: o cursor já começa neles
  MAPA.mira = MAPA.centro = null;
  $('painel').classList.add('on');
  if (quem !== 'eu') vai(quem);
  desenha();
}
// de quem é o menu agora: o seu, o do Sarko ('joca') ou o do Joca ('joca2'). As abas são as mesmas; na mochila deles, a sua fica ao lado
const deles = () => (PN.base && PN.base.deles ? PN.base.deles() : []), dele = q => deles().find(d => d.quem === q);
const DELE = ['personagem', 'inventario', 'treino'];
// (na loja ou no baú, PN.balcao: ele continua aberto e só troca de quem é a mochila; o dinheiro é um só)
function vai(quem) {
  if (PN.mao) devolveMao();
  if (PN.quem !== 'eu' && PN.ctx.fechou) PN.ctx.fechou();
  const J = quem !== 'eu' ? dele(quem).ctx : null;
  Object.assign(PN, { quem, ctx: J || PN.base, loja: PN.balcao || (J ? J.outra : null), vidaVista: undefined, cur: { area: 'bolsa', x: 0, y: 0 } }); if (J) J.abriu();
}
// o próximo da roda: você, depois cada um que estiver por perto (se só há um e ele está longe, diz por quê)
function proximo() { const l = deles(), i = l.findIndex(d => d.quem === PN.quem), r = l.slice(i + 1); return (r.find(d => !d.porque) || (i < 0 ? l[0] : null) || { quem: 'eu' }).quem; }
export function trocaQuem(quem = proximo()) {
  const J = dele(quem); if (quem !== 'eu' && !J || quem === PN.quem || !DELE.includes(PN.aba)) return;
  if (quem !== 'eu' && J.porque) { PN.ctx.som('nao'); return aviso(J.porque); }
  vai(quem); PN.ctx.som('menu'); desenha();
}
export function fechaPainel() {
  if (PN.mao) devolveMao();
  if (PN.quem !== 'eu') vai('eu');
  const loja = PN.loja;
  PN.aberto = false; PN.loja = PN.balcao = null;
  if (loja && loja.aoFechar) loja.aoFechar();
  $('painel').classList.remove('on');
  if (PN.ctx && PN.ctx.aoFechar) PN.ctx.aoFechar();
}

// ---------- entrada do painel ----------
let stickAntes = [0, 0];
export function painelPasso(dt) {
  if (PN.espera > 0) { PN.espera -= dt; return; }
  if (PN.vidaVista === undefined || Math.abs(PN.vidaVista - PN.ctx.eu.vida) > 0.04) {   // apanhou (ou sarou) com o painel aberto: o estado na tela acompanha
    const caiu = PN.vidaVista !== undefined; PN.vidaVista = PN.ctx.eu.vida; if (caiu && (PN.aba === 'personagem' || PN.aba === 'inventario')) desenha();
  }
  if (AP.fecha()) { if (PN.mao && !E.apertou.has('Escape') && !E.pad.aperta.has(1) && false) devolveMao(); else fechaPainel(); return; }
  if (PN.quem !== 'eu') { const J = dele(PN.quem); if (!J || J.porque) { vai('eu'); desenha(); if (J) aviso(J.porque); } }   // caiu, ou ficou para trás
  if (PN.aba === 'personagem' && PN.incompleto > 0 && (PN.incompleto -= dt) <= 0 && $('retrato')) PN.incompleto = PN.ctx.desenhaRetrato($('retrato'), PN.dir) === false ? 0.15 : 0;   // o desenho estava chegando
  if (AP.quem()) { trocaQuem(); return; }
  if (AP.abaAnt() || AP.abaProx()) {
    const i = ABAS.findIndex(a => a[0] === PN.aba), n = ABAS.length;
    trocaAba(ABAS[(i + (AP.abaProx() ? 1 : n - 1)) % n][0]);
    return;
  }
  const sx = E.pad.x > 0.6 ? 1 : E.pad.x < -0.6 ? -1 : 0, sy = E.pad.y > 0.6 ? 1 : E.pad.y < -0.6 ? -1 : 0;
  const t = c => E.apertou.has(c), p = i => E.pad.aperta.has(i);
  let dx = (t('ArrowRight') || t('KeyD') || p(15) || (sx === 1 && stickAntes[0] !== 1) ? 1 : 0) - (t('ArrowLeft') || t('KeyA') || p(14) || (sx === -1 && stickAntes[0] !== -1) ? 1 : 0);
  let dy = (t('ArrowDown') || t('KeyS') || p(13) || (sy === 1 && stickAntes[1] !== 1) ? 1 : 0) - (t('ArrowUp') || t('KeyW') || p(12) || (sy === -1 && stickAntes[1] !== -1) ? 1 : 0);
  stickAntes = [sx, sy];
  if (PN.aba === 'personagem') { if (dx) { PN.dir = (PN.dir + (dx > 0 ? 7 : 1)) % 8; desenha(); } return; }
  if (PN.aba === 'mapa') {
    if (AP.zoomMais() || E.mouse.roda < 0) zoomMapa(2);
    if (AP.zoomMenos() || E.mouse.roda > 0) zoomMapa(0.5);
    passoMapa(dt);
    return;
  }
  if (PN.aba === 'mundo') { const n = PN.ctx.mundoN(); if ((dy || dx) && n) { PN.mundoSel = (PN.mundoSel + (dy || dx) + n) % n; desenha(); } return; }
  if (PN.aba === 'treino') { const v = dy || (sy && !dy ? sy * dt * 9 : 0); if (v) $('painelCorpo').scrollTop += v * 90; return; }   // v67: a lista cresceu, então o direcional desce
  if (PN.aba !== 'inventario') return;
  if (dx || dy) { moveCursor(dx, dy); desenha(); }
  if (AP.pega()) { pegaSolta(); desenha(); }
  if (AP.usa()) { usaNoCursor(); desenha(); }
  if (AP.larga()) { largaNoChao(); desenha(); }
  if (AP.gira() && PN.mao) { PN.mao.it.gira = !PN.mao.it.gira; desenha(); }
  if (AP.organiza()) { organiza(); desenha(); }
}
// ---------- o mapa: a mira que anda pelo papel e as marcas que você risca (marcas.js) ----------
// mira e centro são pontos do mundo; v é o que o último desenho disse (para ir do papel para o mundo e voltar)
const MAPA = { mira: null, centro: null, v: null, tipo: 0, vel: 0, puxa: null };
const PERTO_MARCA = 15;   // a quantos pontos do papel a mira pega uma marca
function pintaMapa() {
  const cv = $('mapaPainel'); if (!cv) return;
  MAPA.v = PN.ctx.desenhaMapa(cv, PN.zoomMapa, MAPA.centro); if (!MAPA.mira) MAPA.mira = { x: MAPA.v.EU.x + 26 / MAPA.v.k, y: MAPA.v.EU.y + 26 / MAPA.v.k };   // ao lado da seta, para não cobrir onde você está
  poeMira();
}
const naMarca = () => PN.ctx.riscos && MAPA.v && PN.ctx.riscos.sob(MAPA.mira.x, MAPA.mira.y, PERTO_MARCA / MAPA.v.k, MAPA.v.baixo);
function poeMira() {   // só a mira muda de lugar: o papel não é pintado de novo
  const cv = $('mapaPainel'), el = $('mapaMira'), v = MAPA.v; if (!el || !v) return;
  const e = cv.clientWidth / cv.width, x = (MAPA.mira.x * v.k - v.cx) * e, y = (MAPA.mira.y * v.k - v.cy) * e, m = naMarca();
  el.style.transform = `translate(${Math.round(cv.offsetLeft + cv.clientLeft + x)}px, ${Math.round(cv.offsetTop + cv.clientTop + y)}px)`;
  el.classList.toggle('sobre', !!m); const img = el.firstElementChild, u = urlDe(MAPA.tipo); if (img.src !== u) img.src = u;
}
function zoomMapa(k) { const z = Math.max(1, Math.min(16, PN.zoomMapa * k)); if (z === PN.zoomMapa) return; PN.zoomMapa = z; if (MAPA.mira) MAPA.centro = { ...MAPA.mira }; pintaMapa(); }
function levaMira(dx, dy) {   // em pontos do papel; perto da beirada, é o papel que anda
  const v = MAPA.v, cv = $('mapaPainel'), F = v.F, m = MAPA.mira;
  m.x = Math.max(F.x0, Math.min(F.x0 + F.w, m.x + dx / v.k)); m.y = Math.max(F.y0, Math.min(F.y0 + F.h, m.y + dy / v.k));
  const x = m.x * v.k - v.cx, y = m.y * v.k - v.cy, b = 70, fx = x < b ? x - b : x > cv.width - b ? x - cv.width + b : 0, fy = y < b ? y - b : y > cv.height - b ? y - cv.height + b : 0;
  if ((fx || fy) && PN.zoomMapa > 1) desliza(fx, fy); else poeMira();
}
function desliza(dx, dy) {
  const v = MAPA.v, cv = $('mapaPainel'), cx0 = v.cx, cy0 = v.cy; MAPA.centro = { x: (v.cx + cv.width / 2 + dx) / v.k, y: (v.cy + cv.height / 2 + dy) / v.k };
  if (PN.zoomMapa > 1) pintaMapa(); return [MAPA.v.cx - cx0, MAPA.v.cy - cy0];
}
function riscaMapa() {
  const m = PN.ctx.riscos; if (!m || !MAPA.v) return;
  const r = m.toca(MAPA.mira.x, MAPA.mira.y, MAPA.tipo, PERTO_MARCA / MAPA.v.k, MAPA.v.baixo);
  if (r === 'cheio') { PN.ctx.som('nao'); return aviso('O papel já tem ' + (MAX === 20 ? 'vinte' : MAX) + ' marcas. Apague uma antes.'); }
  PN.ctx.som(r === 'pos' ? 'pagina' : 'menu'); pintaMapa();
}
function trocaMarca() {   // em cima de uma marca, muda o desenho dela; no papel limpo, o que você vai riscar
  const m = naMarca(); MAPA.tipo = ((m ? m.t : MAPA.tipo) + 1) % TIPOS.length; if (m) { m.t = MAPA.tipo; pintaMapa(); } else poeMira();
  PN.ctx.som('menu'); $('painelRodape').textContent = rodape();
}
function passoMapa(dt) {
  if (!MAPA.v || !$('mapaPainel')) return;
  const seg = c => E.teclas.has(c), x = E.pad.x + (seg('ArrowRight') || seg('KeyD') ? 1 : 0) - (seg('ArrowLeft') || seg('KeyA') ? 1 : 0), y = E.pad.y + (seg('ArrowDown') || seg('KeyS') ? 1 : 0) - (seg('ArrowUp') || seg('KeyW') ? 1 : 0), f = Math.hypot(x, y);
  if (f > 0.2) { MAPA.vel = Math.min(1, MAPA.vel + dt * 2.2); const v = (130 + 430 * MAPA.vel) * dt / Math.max(1, f); levaMira(x * v, y * v); } else MAPA.vel = 0;   // começa devagar, para acertar o ponto
  if (AP.pega()) riscaMapa();
  if (AP.usa()) trocaMarca();
}
function ligaMouseMapa() {   // o mouse leva a mira; clicar risca ou apaga; arrastar puxa o papel; o botão direito troca o desenho
  const cv = $('mapaPainel'), onde = ev => { const r = cv.getBoundingClientRect(), e = cv.width / (r.width * cv.clientWidth / cv.offsetWidth), z = r.width / cv.offsetWidth; return [(ev.clientX - r.left - cv.clientLeft * z) * e, (ev.clientY - r.top - cv.clientTop * z) * e]; };
  const mira = ev => { const v = MAPA.v, F = v.F, [x, y] = onde(ev); MAPA.mira = { x: Math.max(F.x0, Math.min(F.x0 + F.w, (x + v.cx) / v.k)), y: Math.max(F.y0, Math.min(F.y0 + F.h, (y + v.cy) / v.k)) }; };
  cv.onmousedown = ev => { if (ev.button === 2) { mira(ev); return trocaMarca(); } if (!ev.button) { const [x, y] = onde(ev); MAPA.puxa = { x, y, andou: false }; } };
  cv.onmousemove = ev => {
    const p = MAPA.puxa; if (!(ev.buttons & 1)) MAPA.puxa = null;
    else if (p) { const [x, y] = onde(ev); if (p.andou || Math.hypot(x - p.x, y - p.y) > 7) { p.andou = true; desliza(p.x - x, p.y - y); p.x = x; p.y = y; } }
    mira(ev); poeMira();
  };
  cv.onmouseup = ev => { const p = MAPA.puxa; MAPA.puxa = null; if (ev.button || !p || p.andou) return; mira(ev); riscaMapa(); };
  cv.oncontextmenu = ev => ev.preventDefault();
}
// organizar: junta as pilhas e arruma a grade do maior para o menor (a mochila, ou o baú se o cursor está nele)
export function organiza() {
  if (PN.mao) devolveMao();
  const g = PN.cur.area === 'loja' && PN.loja && PN.loja.bau ? PN.loja.grade : PN.ctx.corpo.grade, antes = g.l.slice();
  for (const e of g.l) { const max = ITENS[e.it.id].max; if (!max || e.it.rar) continue;   // junta as pilhas incompletas
    for (const o of g.l) if (o !== e && o.it.id === e.it.id && !o.it.rar && o.it.q > 0 && e.it.q < max) { const n = Math.min(o.it.q, max - e.it.q); e.it.q += n; o.it.q -= n; } }
  g.l = g.l.filter(e => e.it.q > 0);
  const sobra = rearruma(g);
  if (sobra.length) { g.l = antes; return aviso('Não deu para arrumar melhor do que está.'); }
  PN.cur = { area: PN.cur.area === 'eq' ? 'bolsa' : PN.cur.area, x: 0, y: 0 };
  PN.ctx.som('menu');
}
function trocaAba(aba) { if (PN.mao) devolveMao(); PN.aba = aba; MAPA.mira = MAPA.centro = null; desenha(); }

// áreas do inventário: equipamento (lista de lugares), mochila (grade) e loja (grade)
function grade(area) { return area === 'bolsa' ? PN.ctx.corpo.grade : PN.loja ? PN.loja.grade : null; }
function moveCursor(dx, dy) {
  const c = PN.cur;
  if (c.area === 'eq') {
    if (dy) c.y = (c.y + dy + SLOTS.length) % SLOTS.length;
    if (dx > 0) { c.area = 'bolsa'; c.x = 0; c.y = Math.min(c.y, grade('bolsa').gh - 1); }
    return;
  }
  const g = grade(c.area);
  c.x += dx; c.y = Math.max(0, Math.min(g.gh - 1, c.y + dy));
  if (c.x < 0) { if (c.area === 'loja') { c.area = 'bolsa'; c.x = grade('bolsa').gw - 1; c.y = Math.min(c.y, grade('bolsa').gh - 1); } else { c.area = 'eq'; c.x = 0; c.y = Math.min(c.y, SLOTS.length - 1); } }
  else if (c.x >= g.gw) { if (c.area === 'bolsa' && PN.loja) { c.area = 'loja'; c.x = 0; c.y = Math.min(c.y, grade('loja').gh - 1); } else c.x = g.gw - 1; }
}
const dinheiro = () => PN.ctx.corpo.cunhas;
function aviso(t) { PN.ctx.aviso(t); aviso.txt = t; aviso.ate = performance.now() + Math.max(2200, 900 + t.length * 52); const el = $('painelAviso'), r = $('painelRodape'); if (el) el.textContent = t; else { r.textContent = t; r.classList.add('aviso'); }   // fora da mochila, o recado sai no rodapé
  clearTimeout(aviso.t); aviso.t = setTimeout(() => { const e2 = $('painelAviso'); if (e2) e2.textContent = ''; if (r.classList.contains('aviso')) { r.classList.remove('aviso'); r.textContent = rodape(); } }, Math.max(2200, 900 + t.length * 52)); }

// pegar e soltar com o cursor (ou o mouse): a mão leva {it, de, ex, ey} para devolver se precisar
function pegaSolta() {
  const c = PN.cur, corpo = PN.ctx.corpo;
  if (c.area === 'eq') {
    const slot = SLOTS[c.y];
    if (PN.mao) return poeNoSlot(slot);
    const it = corpo.eq[slot];
    if (!it) return;
    if (slot === 'mochila') return aviso('Para trocar de mochila, solte outra mochila aqui.');
    corpo.eq[slot] = null; PN.mao = { it, de: 'eq', slot };
    PN.ctx.mudouRoupa();
    return;
  }
  const g = grade(c.area), e = noLugar(g, c.x, c.y);
  if (!PN.mao) {
    if (!e) return;
    g.l.splice(g.l.indexOf(e), 1);
    PN.mao = { it: e.it, de: c.area, ex: e.x, ey: e.y };
    return;
  }
  const it = PN.mao.it;
  // juntar pilhas do mesmo item
  if (e && e.it.id === it.id && ITENS[it.id].max && (c.area === PN.mao.de)) {
    const n = Math.min(it.q, ITENS[it.id].max - e.it.q); e.it.q += n; it.q -= n;
    if (it.q <= 0) PN.mao = null;
    return;
  }
  if (!cabe(g, it, c.x, c.y)) return aviso('Não cabe aí.');
  if (!comercio(PN.mao.de, c.area, it)) return;
  g.l.push({ it, x: c.x, y: c.y }); PN.mao = null;
  PN.ctx.som('menu');
}
// o preço da loja muda com a fama: quem é conhecido paga menos e vende melhor
// v53: e com o lugar (aqui sobra, aqui falta). Quem vende muito do mesmo no mesmo lugar vê o preço de venda cair.
const fator = it => (PN.loja && !PN.loja.bau && PN.loja.chave ? fatorDe(PN.loja.chave, it.id) * (PN.loja.estrada ? PN.loja.estrada(it.id) : 1) : 1);
const raro = (it, k) => (PN.loja && PN.loja.raro && it.rar ? k : 1);   // v67: quem entende de comércio trata melhor a peça rara
// v67: quem já vendeu muito lê no olho do vendedor se aqui aquilo vale
const leOlho = it => { if (!PN.loja || !PN.loja.entende || PN.loja.bau || !(ITENS[it.id].val > 0)) return ''; const f = fator(it) * (1 - 0.5 * cheio(it)); return f >= 1.12 ? ' · aqui isto faz falta' : f <= 0.88 ? ' · aqui isto sobra' : ''; };
const cheio = it => (PN.loja && PN.loja.nivel ? PN.loja.nivel(it.id) : 0);
const compra = it => Math.max(ITENS[it.id].val > 0 ? 1 : 0, Math.ceil(precoIt(it) * fator(it) * ((PN.loja && PN.loja.mul) || 1) * raro(it, 0.85)));
const venda = it => Math.min(compra(it), Math.max(ITENS[it.id].val > 0 ? 1 : 0, Math.floor(precoVendaIt(it) * fator(it) * (1 - 0.5 * cheio(it)) * ((PN.loja && PN.loja.mulV) || 1) * raro(it, 1.35))));   // nunca mais que o preço de compra: ninguém lucra indo e voltando no mesmo balcão
// vender uma pilha: cada peça já sai um pouco mais barata que a anterior
function vende(it, q) { let v = 0; for (let i = 0; i < q; i++) { const um = venda(it); v += um; if (PN.loja.vendeu) PN.loja.vendeu(it.id); if (PN.loja.vendi) PN.loja.vendi(um, it.id); } return v; }
function quantoDa(it, q) { if (!PN.loja || !PN.loja.somaNivel) return venda(it) * q; let v = 0; const n0 = PN.loja.nivel; let n = n0(it.id); PN.loja.nivel = () => n; for (let i = 0; i < q; i++) { v += venda(it); n = PN.loja.somaNivel(it.id, n); } PN.loja.nivel = n0; return v; }
// levou o último: o vendedor só repõe depois de uns dias (avisa o jogo, que guarda o dia no save)
function acabou(id) {
  if (PN.loja && PN.loja.chave && !PN.loja.grade.l.some(e => e.it.id === id) && PN.ctx.esgotou) PN.ctx.esgotou(PN.loja.chave, id);
}
// comprar (loja -> mochila ou corpo) e vender (mochila -> loja)
function comercio(de, para, it) {
  if (!PN.loja || de === para) return true;
  if (PN.loja.corpo && para === 'loja') { aviso('Aqui só dá para tirar.'); return false; }
  if (PN.loja.minha) { if (de === 'loja' && ITENS[it.id].tipo === 'missao') { aviso('Melhor levar isso com você.'); return false; } return true; }   // da sua mochila para a do Sarko, e de volta
  if (PN.loja.bau) { const q = ITENS[it.id].tipo; if (q === 'missao' && (para === 'loja' || PN.quem !== 'eu')) { aviso('Melhor levar isso com você.'); return false; } if (q === 'dinheiro' && de === 'loja' && PN.quem !== 'eu') { aviso('As cunhas ficam na sua mochila.'); return false; } return true; }   // baú: guarda e tira de graça
  const corpo = PN.ctx.corpo;
  if (de === 'loja' && para !== 'loja') {
    const v = compra(it) * it.q;
    if (corpo.cunhas < v) { aviso('Faltam cunhas.'); PN.ctx.som('nao'); return false; }
    corpo.cunhas -= v; PN.loja.cunhas += v; PN.ctx.som('moeda'); if (it.id === 'cantil') corpo.agua = Math.max(corpo.agua || 0, 4); acabou(it.id); return true;
  }
  if (para === 'loja' && de !== 'loja') {
    if (ITENS[it.id].tipo === 'missao') { aviso('Isso não está à venda.'); return false; }
    if (ITENS[it.id].tipo === 'dinheiro') { aviso('Cunha não se vende: é o dinheiro.'); return false; }
    if (ITENS[it.id].ilegal && !PN.loja.ilegal) { aviso(CONTRABANDO); PN.ctx.som('nao'); return false; }
    const v = quantoDa(it, it.q);
    if (PN.loja.cunhas < v) { aviso('O vendedor não tem cunhas para pagar isso hoje.'); PN.ctx.som('nao'); return false; }
    vende(it, it.q);
    corpo.cunhas += v; PN.loja.cunhas -= v; PN.ctx.som('moeda'); return true;
  }
  return true;
}
function poeNoSlot(slot) {
  const corpo = PN.ctx.corpo, it = PN.mao.it, d = ITENS[it.id];
  const serve = slot.startsWith('arma') ? d.tipo === 'arma' || d.tipo === 'escudo' && slot === 'arma2' : d.slot === slot;
  if (!serve) return aviso(d.tipo === 'escudo' ? 'O escudo vai no lugar da segunda arma.' : 'Isso não vai aí.');
  if (PN.ctx.naoUsa && PN.ctx.naoUsa(it)) { PN.ctx.som('nao'); return aviso(PN.ctx.naoUsa(it)); }
  if (!comercio(PN.mao.de, 'eq', it)) return;
  if (slot === 'mochila') {
    if (!trocaMochila(corpo, it)) return aviso('As coisas da mochila não cabem na nova.');
    const velha = corpo.eq.mochila; corpo.eq.mochila = it; PN.mao = velha ? { it: velha, de: 'eq', slot } : null;
  } else {
    const velho = corpo.eq[slot]; corpo.eq[slot] = it; PN.mao = velho ? { it: velho, de: 'eq', slot } : null;
  }
  PN.ctx.mudouRoupa(); PN.ctx.som('menu');
}
function devolveMao() {
  const m = PN.mao, corpo = PN.ctx.corpo;
  if (!m) return;
  if (m.de === 'eq' && !corpo.eq[m.slot]) { corpo.eq[m.slot] = m.it; PN.ctx.mudouRoupa(); }
  else if (m.de === 'loja' && PN.loja) PN.loja.grade.l.push({ it: m.it, x: m.ex, y: m.ey });
  else if (m.de === 'bolsa' && cabe(corpo.grade, m.it, m.ex, m.ey)) corpo.grade.l.push({ it: m.it, x: m.ex, y: m.ey });
  else if (guardaIt(corpo.grade, m.it) > 0) PN.ctx.largaChao(m.it.id, m.it.q, m.it);
  PN.mao = null;
}
// usar: comer, beber, enfaixar, vestir ou tirar; na loja, comprar ou vender de uma vez
function usaNoCursor() {
  const c = PN.cur, corpo = PN.ctx.corpo;
  if (PN.mao) return;
  if (c.area === 'eq') {
    const slot = SLOTS[c.y], it = corpo.eq[slot];
    if (it && it.id === 'odre') return PN.ctx.usaItem({ it });   // beber do odre, nas costas mesmo
    if (!it || slot === 'mochila') return;
    if (guardaIt(corpo.grade, it) > 0) return aviso('Não cabe na mochila.');
    corpo.eq[slot] = null; PN.ctx.mudouRoupa(); PN.ctx.som('menu');
    return;
  }
  const g = grade(c.area), e = noLugar(g, c.x, c.y);
  if (!e) return;
  if (PN.loja && PN.loja.minha && c.area === 'bolsa' && ['comida', 'agua', 'cura', 'remedio', 'tala'].includes(ITENS[e.it.id].tipo)) return PN.ctx.usaItem(e);   // no menu do Sarko: ele come, bebe e se trata
  if (PN.loja && PN.loja.minha && ['arma', 'escudo', 'roupa', 'mochila'].includes(ITENS[e.it.id].tipo) && !ITENS[e.it.id].ferramenta && !(PN.ctx.naoUsa(e.it))) {   // e veste o que for de vestir, até direto da sua
    const d = ITENS[e.it.id], slot = d.tipo === 'escudo' ? 'arma2' : d.tipo === 'arma' ? (corpo.eq.arma1 && !corpo.eq.arma2 && d.classe === 'arco' ? 'arma2' : 'arma1') : d.slot;
    g.l.splice(g.l.indexOf(e), 1); PN.mao = { it: e.it, de: c.area, ex: e.x, ey: e.y }; poeNoSlot(slot); if (PN.mao) devolveMao(); return;
  }
  if (PN.loja && PN.loja.corpo && c.area !== 'loja') return aviso('Aqui só dá para tirar.');
  if (PN.loja && PN.loja.bau) {   // baú: um aperto passa o item inteiro para o outro lado
    const deleB = PN.quem !== 'eu' && !PN.loja.minha, para = c.area !== 'loja' ? PN.loja.grade : deleB && ITENS[e.it.id].tipo === 'dinheiro' ? PN.base.corpo.grade : corpo.grade;   // do baú, com a mochila dele aberta: as cunhas vêm para a sua
    if (((c.area === 'loja') === !!PN.loja.minha || deleB) && ITENS[e.it.id].tipo === 'missao') return aviso('Melhor levar isso com você.');
    g.l.splice(g.l.indexOf(e), 1);
    const sobra = guardaIt(para, e.it);
    if (sobra > 0) { if (sobra === e.it.q || !ITENS[e.it.id].max) { g.l.push(e); return aviso(c.area === 'loja' ? 'Não cabe na mochila.' : PN.loja.minha ? 'Não cabe na sua mochila.' : 'O baú está cheio.'); } e.it.q = sobra; g.l.push(e); }
    PN.ctx.som('menu'); return;
  }
  if (c.area === 'loja') {   // compra direto para a mochila
    const v = compra(e.it), unico = !ITENS[e.it.id].max || e.it.rar;
    if (corpo.cunhas < v) { PN.ctx.som('nao'); return aviso('Faltam cunhas.'); }
    if (unico) { g.l.splice(g.l.indexOf(e), 1); if (guardaIt(corpo.grade, e.it) > 0) { g.l.push(e); return aviso('Não cabe na mochila.'); } }
    else { if (guarda(corpo.grade, e.it.id, 1) > 0) return aviso('Não cabe na mochila.'); e.it.q--; if (e.it.q <= 0) g.l.splice(g.l.indexOf(e), 1); }
    corpo.cunhas -= v; PN.loja.cunhas += v; if (e.it.id === 'cantil') corpo.agua = Math.max(corpo.agua || 0, 4); acabou(e.it.id);
    PN.ctx.som('moeda'); return;
  }
  if (PN.loja && ITENS[e.it.id].tipo !== 'missao' && ITENS[e.it.id].tipo !== 'dinheiro' && !['agua', 'comida', 'cura'].includes(ITENS[e.it.id].tipo)) {   // vende o que não é de comer
    if (ITENS[e.it.id].ilegal && !PN.loja.ilegal) { PN.ctx.som('nao'); return aviso(CONTRABANDO); }
    const v = venda(e.it);
    if (PN.loja.cunhas < v) { PN.ctx.som('nao'); return aviso('O vendedor não tem cunhas para pagar isso hoje.'); }
    if (!ITENS[e.it.id].max || e.it.rar) { g.l.splice(g.l.indexOf(e), 1); guardaIt(PN.loja.grade, e.it); }
    else { guarda(PN.loja.grade, e.it.id, 1); e.it.q--; if (e.it.q <= 0) g.l.splice(g.l.indexOf(e), 1); }
    vende(e.it, 1);
    corpo.cunhas += v; PN.loja.cunhas -= v;   // o dinheiro entra depois que o item sai, para caber na mochila
    PN.ctx.som('moeda'); return;
  }
  const d = ITENS[e.it.id];
  if (d.tipo === 'arma' || d.tipo === 'escudo' || d.tipo === 'roupa' || d.tipo === 'mochila') {
    const slot = d.tipo === 'escudo' ? 'arma2' : d.tipo === 'arma' ? (corpo.eq.arma1 && !corpo.eq.arma2 && d.classe === 'arco' ? 'arma2' : 'arma1') : d.slot;
    g.l.splice(g.l.indexOf(e), 1); PN.mao = { it: e.it, de: 'bolsa', ex: e.x, ey: e.y };
    poeNoSlot(slot);
    if (PN.mao) devolveMao();
    return;
  }
  PN.ctx.usaItem(e);
}
function pegaTudo() {   // dos bolsos de quem caiu, o que couber
  if (PN.mao) devolveMao();
  const g = PN.loja.grade, meu = PN.base.corpo.grade; let falta = false;
  for (const e of [...g.l]) { const deles = PN.quem !== 'eu' && !['dinheiro', 'missao'].includes(ITENS[e.it.id].tipo) ? PN.ctx.corpo.grade : meu, s = guardaIt(deles, e.it); if (!s) g.l.splice(g.l.indexOf(e), 1); else { falta = true; if (ITENS[e.it.id].max && !e.it.rar) e.it.q = s; } }
  PN.ctx.som('moeda'); if (falta) return aviso('O resto não cabe na mochila.'); fechaPainel();
}
function largaNoChao() {
  const c = PN.cur, corpo = PN.ctx.corpo;
  if (PN.loja && PN.loja.corpo) return pegaTudo();
  if (PN.loja && !PN.loja.minha) return aviso(PN.loja.bau ? 'Guarde no baú ou feche antes de largar no chão.' : 'Aqui não: é a barraca de alguém.');
  let it = null;
  if (PN.mao) { it = PN.mao.it; PN.mao = null; }
  else if (c.area === 'bolsa') { const e = noLugar(corpo.grade, c.x, c.y); if (e) { corpo.grade.l.splice(corpo.grade.l.indexOf(e), 1); it = e.it; } }
  else if (c.area === 'eq') { const s = SLOTS[c.y]; if (corpo.eq[s] && s !== 'mochila') { it = corpo.eq[s]; corpo.eq[s] = null; PN.ctx.mudouRoupa(); } }
  if (!it) return;
  if (ITENS[it.id].tipo === 'missao') { guarda((PN.loja && PN.loja.minha ? PN.loja : corpo).grade, it.id, it.q); return aviso('Melhor não largar isso.'); }
  PN.ctx.largaChao(it.id, it.q, it); PN.ctx.som('menu');
}

// ---------- desenho do painel (HTML) ----------
export function desenha() {
  if (!PN.aberto) return;
  const J = deles();
  $('painelAbas').innerHTML = (J.length ? `<span class="quem${DELE.includes(PN.aba) ? '' : ' fora'}"><button data-quem="eu" class="${PN.quem === 'eu' ? 'sel' : ''}">Você</button>${J.map(d => `<button data-quem="${d.quem}" class="${PN.quem === d.quem ? 'sel' : ''}${d.porque ? ' longe' : ''}">${d.nome}</button>`).join('')}<small>${tecla('C', 'L3')}</small></span>` : '') + ABAS.map(([k, n]) => `<button data-aba="${k}" class="${k === PN.aba ? 'sel' : ''}">${n}</button>`).join('') +
    `<span class="dicaAbas">${tecla('Q', 'LB')} / ${tecla('E', 'RB')}</span>`;
  $('painelAbas').querySelectorAll('button').forEach(b => (b.onclick = () => (b.dataset.quem ? trocaQuem(b.dataset.quem) : trocaAba(b.dataset.aba))));
  const corpo = PN.ctx.corpo, c = $('painelCorpo');
  $('painelCaixa').dataset.aba = PN.aba;
  if (PN.aba === 'personagem') c.innerHTML = abaPersonagem();
  else if (PN.aba === 'treino') c.innerHTML = abaTreino();
  else if (PN.aba === 'inventario') c.innerHTML = abaInventario();
  else if (PN.aba === 'mapa') c.innerHTML = '<canvas id="mapaPainel" width="760" height="518"></canvas><div id="mapaMira"><img alt=""></div>';
  else if (PN.aba === 'diario') c.innerHTML = PN.ctx.diarioHTML();
  else if (PN.aba === 'mundo') {
    const rol = c.querySelector('.mundoLista'), topo = rol ? rol.scrollTop : 0;
    c.innerHTML = PN.ctx.mundoHTML(PN.mundoSel);
    { const l = c.querySelector('.mundoLista'), s = l && l.querySelector('.sel'); if (l) l.scrollTop = topo; if (s) s.scrollIntoView({ block: 'nearest' }); }   // no controle, a lista acompanha a escolha
    c.querySelectorAll('.mundoLista li[data-i]').forEach(li => (li.onclick = () => { PN.mundoSel = +li.dataset.i; desenha(); }));
  }
  else c.innerHTML = PN.ctx.controlesHTML();
  $('painelRodape').textContent = rodape(); $('painelRodape').classList.remove('aviso');
  ajusta(c);
  if (PN.aba === 'personagem') PN.incompleto = PN.ctx.desenhaRetrato($('retrato'), PN.dir) === false ? 0.15 : 0;
  if (PN.aba === 'mapa') {   // o papel toma o painel inteiro: a largura do desenho acompanha a forma da tela
    const cv = $('mapaPainel'); if (cv.clientHeight > 50) { cv.height = 518; cv.width = Math.round(518 * cv.clientWidth / cv.clientHeight); }
    pintaMapa(); ligaMouseMapa();
  }
  if (PN.aba === 'inventario') ligaMouseInventario();
  void corpo;
}
// a ficha inteira na tela, sem rolar: se não couber na altura (ou na largura) desta tela, encolhe só o preciso
const ROLA = '#painelCorpo, #painelCorpo .fichas, #painelCorpo .treino, #painelCorpo .inv';
const estoura = () => [...document.querySelectorAll(ROLA)].some(e => e.scrollHeight > e.clientHeight + 2 && getComputedStyle(e).overflowY !== 'visible' || e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX !== 'visible');
const medida = { de: '', k: 1 };   // o tamanho já achado para esta aba nesta tela: girar o boneco não mede tudo de novo
function ajusta(c) {
  c.style.zoom = ''; if (!['personagem', 'treino', 'inventario', 'controles'].includes(PN.aba)) return;
  const z0 = parseFloat(getComputedStyle(c).zoom) || 1;
  const de = [PN.aba, PN.quem, innerWidth, innerHeight].join(); if (medida.de !== de) { medida.de = de; medida.k = 1; }
  if (medida.k < 1) c.style.zoom = z0 * medida.k;
  while (medida.k > 0.6 && estoura()) { medida.k -= 0.04; c.style.zoom = z0 * medida.k; }
}
function rodape() {
  const pad = E.usaPad;
  if (PN.aba === 'personagem') return pad ? 'Esquerda e direita giram o boneco · B fecha' : 'Setas giram o boneco · Tab ou Esc fecha';
  if (PN.aba === 'mundo') return pad ? 'Direcional: escolhe a página · B fecha' : 'Setas ou clique: escolhe a página · Tab ou Esc fecha';
  if (PN.aba === 'mapa') return pad ? 'Analógico: anda · A risca ou apaga · X troca o desenho (' + TIPOS[MAPA.tipo] + ') · LT e RT: zoom · B fecha' : 'Mouse ou setas: anda · clique ou Enter: risca ou apaga · botão direito ou U: troca o desenho (' + TIPOS[MAPA.tipo] + ') · + e −, ou a roda: zoom · Tab fecha';
  if (PN.aba !== 'inventario') return pad ? 'B fecha' : 'Tab ou Esc fecha';
  if (PN.loja && PN.loja.corpo) return pad ? 'X pega · Y pega tudo · A leva na mão · B fecha' : 'U ou botão direito: pega · G pega tudo · clique e arraste · Tab fecha';
  return pad ? 'A pega e solta · X usa, veste, compra ou vende · Y larga no chão · RT gira · LT organiza · B fecha'
    : 'Enter ou clique: pega e solta · U ou botão direito: usa, veste, compra ou vende · G larga no chão · R gira · O organiza · Tab fecha';
}
const qtCunhas = n => n + (n === 1 ? ' cunha' : ' cunhas');
const pct = v => Math.round(v * 100) + '%';
// atributos e habilidades: o nome, a barra até o nível 30, o nível, como sobe e o que dá
function abaTreino() {
  const l = PN.ctx.treino ? PN.ctx.treino() : [];
  const marca = t => (t.marcos ? `<em class="trM">${t.marcos.map(m => `<i class="${m ? 'sim' : ''}"></i>`).join('')}</em>` : '');
  const linha = t => `<div class="trL"><b>${t.nome}</b><i class="barra"><i style="width:${Math.round((t.v - 1) / 29 * 100)}%"></i><i class="prox" style="width:${Math.round((t.v % 1) * 100)}%"></i></i><span>nível ${Math.floor(t.v)}</span><small>${t.como ? t.como + ' ' + t.da : ''}${t.marcos && t.marcos.some(Boolean) ? `<u>${t.marcos.filter(Boolean).join(' ')}</u>` : ''}</small>${marca(t)}</div>`;
  const deles = PN.ctx.treinoDeles ? PN.ctx.treinoDeles() : [];
  const ctx = PN.ctx, r = ctx.raca ? ctx.raca() : null;
  return `<div class="treino">
    ${r ? `<div class="trRaca">${ctx.retrato ? `<img src="${ctx.retrato()}" alt="">` : ''}<p><b>${r.nome}</b>${r.desc}</p></div>` : ''}
    <p class="trIntro">Nada aqui se compra. Tudo sobe fazendo: carregar peso deixa mais forte, apanhar deixa mais resistente, e cada arma melhora com o uso. Sobe rápido no começo e devagar depois, até o nível 30. De tempos em tempos o corpo aprende uma coisa nova.</p>
    <div class="trEsq"><section><h5>Atributos</h5>${l.filter(t => t.tipo === 'atr').map(linha).join('')}</section>${deles.length ? `<section><h5>Quem anda com você</h5>${deles.map(d => `<div class="trD"><h6>${d.nome}</h6>${d.l.map(linha).join('')}</div>`).join('')}</section>` : ''}</div>
    <section class="trHab"><h5>Habilidades</h5>${l.filter(t => t.tipo === 'hab').map(linha).join('')}</section></div>`;
}
// quem vai nas costas também pesa
const levaAlguem = () => PN.ctx.nasCostas && PN.ctx.nasCostas();
const nasCostas = () => { const l = levaAlguem(); return l ? ' + ' + Math.round(l.kg) + ' kg nas costas (' + l.nome + ')' : ''; };
function abaPersonagem() {
  const ctx = PN.ctx, corpo = ctx.corpo, eu = ctx.eu, a = arma(corpo), kg = pesoTotal(corpo), max = cargaMax(corpo), r = ctx.raca ? ctx.raca() : null;
  // concorda com a parte: cabeça machucada, tronco machucado, pernas machucadas
  const fer = eu.ferida || {};
  const estado = eu.vida > 0.9 ? (Math.max(fer.cabeca || 0, fer.tronco || 0, fer.braco || 0, fer.pernas || 0) > 0.15 ? 'Machucado' : 'Inteiro') : eu.vida > 0.6 ? 'Arranhado' : eu.vida > 0.3 ? 'Ferido' : 'Muito ferido';
  const grau = (v, fim) => v > 0.75 ? 'muito machucad' + fim : v > 0.4 ? 'machucad' + fim : v > 0.15 ? 'dolorid' + fim : '';
  const partes = [['Cabeça', fer.cabeca, 'a'], ['Tronco', fer.tronco, 'o'], [fer.ladoB === 'd' ? 'Braço direito' : 'Braço esquerdo', fer.braco, 'o'], [fer.lado === 'd' ? 'Perna direita' : 'Perna esquerda', fer.pernas, 'a']].filter(([, v, f]) => grau(v || 0, f)).map(([n, v, f]) => n + ' ' + grau(v, f)).join(' · ');
  const fama = ctx.fama ? ctx.fama() : [];
  const palavra = (v, nomes) => nomes[v < 0.35 ? 0 : v < 0.75 ? 1 : 2];
  const golpes = { lamina: 'Combo de três cortes · corte forte por cima (segurar carrega)', lanca: 'Estocadas de longe · estocada carregada',
    clava: 'Pancadas lentas que quebram a guarda · a carregada derruba',
    funda: 'Segure para girar, solte para atirar · a pedra faz barulho onde cai', zarabatana: 'Segure para mirar, solte para soprar · precisa de dardos', boleadeira: 'Segure para girar, solte para jogar · prende as pernas de um',
    arpao: 'Estocadas de longe · segure o golpe forte e solte: ele voa com o cabo', arcoLongo: 'Segure até a mira ficar dourada, solte para atirar · vai mais longe que o arco curto', besta: 'Armada, atira na hora · depois segure o golpe para armar de novo, de joelho no chão', cintoFacas: 'Segure um instante e solte · facas de perto, uma atrás da outra', facasGemeas: 'Cada golpe são dois cortes, no mesmo alvo · não bloqueia', soqueira: 'Socos rápidos · quem cai só desmaia · chapa segura', corrente: 'Passa pelo bloqueio · a forte desarma · não bloqueia', arco: 'Segure para puxar a corda, solte para atirar · precisa de flechas' };
  // barra sem número: cheia = bom (ou ruim, conforme a cor)
  const barra = (v, cor) => `<i class="barra"><i style="width:${Math.round(Math.max(0, Math.min(1, v)) * 100)}%;background:${cor}"></i></i>`;
  const corDe = v => (v < 0.35 ? '#8ab45e' : v < 0.75 ? '#e2b33a' : '#d8583e');
  const parte = v => (v > 0.75 ? 'p3' : v > 0.4 ? 'p2' : v > 0.15 ? 'p1' : 'p0');
  // o equipamento em volta do boneco
  const slot = (s, nome) => {
    const it = corpo.eq[s];
    return `<div class="eqSlot${it ? '' : ' vazio'}" style="${it && it.rar ? 'border-color:' + corIt(it) : ''}"><span>${nome}</span>${it ? `<img src="${ICONE[it.id].url}"><em style="color:${it.rar ? corIt(it) : 'inherit'}">${nomeIt(it)}</em>` : '<em>nada</em>'}</div>`;
  };
  const famaBarra = v => `<i class="barra fama"><i style="left:${Math.round((v + 1) * 50)}%"></i></i>`;
  const repv = ctx.rep ? ctx.rep() : [];
  return `<div class="pers">
    <div class="eqCol">${slot('cabeca', 'Cabeça')}${slot('tronco', 'Tronco')}${slot('pernas', 'Pernas')}${slot('pes', 'Pés')}</div>
    <div class="persBoneco"><canvas id="retrato" width="300" height="260"></canvas>
      <div class="persEstado"><b class="${estado === 'Inteiro' ? '' : 'mal'}">${estado}</b>${eu.sangra > 0.03 ? '<span class="mal">sangrando</span>' : ''}${(ctx.graves ? ctx.graves() : []).map(t => `<span class="${/^(braço|perna) (de|da) /.test(t) && !t.includes('emperrad') ? '' : 'mal'}">${t}</span>`).join('')}${(partes ? partes.split(' · ') : []).map(t => `<span class="fer">${t}</span>`).join('')}</div>
      ${ctx.marcas && ctx.marcas().length ? `<div class="persMarcas">${ctx.marcas().map(([onde, de]) => `<span><b>${onde}</b> ${de}</span>`).join('')}</div>` : ''}
      <small>gire com ${E.usaPad ? 'o direcional' : 'as setas'}</small></div>
    <div class="eqCol">${slot('arma1', 'Mão')}${slot('arma2', 'Segunda')}${slot('mochila', 'Mochila')}
      <div class="eqSlot dinheiro2"><span>Cunhas</span><b class="moeda"><img src="${ICONE.cunha.url}">${corpo.cunhas}</b></div></div>
    <div class="fichas">
      <section><h5>Necessidades</h5>
        ${r && r.maquina ? `<p><span>Óleo</span>${barra(eu.need.fome, corDe(eu.need.fome))}<small>${palavra(eu.need.fome, ['Lubrificado', 'Rangendo', 'Seco de óleo'])}</small></p>
        <p><span>Calor</span>${barra(eu.need.sede, corDe(eu.need.sede))}<small>${palavra(eu.need.sede, ['Frio por dentro', 'Esquentando', 'Fervendo'])}</small></p>
        <p><span>Descanso</span>${barra(eu.need.sono, corDe(eu.need.sono))}<small>${palavra(eu.need.sono, ['Descansado', 'Lento', 'Desligando'])}</small></p>` : `<p><span>Fome</span>${barra(eu.need.fome, corDe(eu.need.fome))}<small>${palavra(eu.need.fome, ['Satisfeito', 'Com fome', 'Faminto'])}</small></p>
        <p><span>Sede</span>${barra(eu.need.sede, corDe(eu.need.sede))}<small>${palavra(eu.need.sede, ['Sem sede', 'Com sede', 'Seco'])}</small></p>
        <p><span>Sono</span>${barra(eu.need.sono, corDe(eu.need.sono))}<small>${palavra(eu.need.sono, ['Descansado', 'Cansado', 'Caindo de sono'])}</small></p>`}
        ${ctx.clima && !(r && r.maquina) ? (C => `<p><span>Sol</span>${barra(C.queima, corDe(C.queima))}<small>${C.queima > 0.5 ? 'Queimado' : C.sol > 0.45 ? 'Pele exposta' : C.sol > 0 ? 'Protegido' : 'Sem sol'}</small></p>
        <p><span>Frio</span>${barra(C.frio, corDe(C.frio))}<small>${C.frio > 0.6 ? 'Gelado' : C.frio > 0.25 ? 'Com frio' : C.fogo || C.dentro ? 'Aquecido' : 'Bem'}</small></p>
        <p><span>Pés</span><small>${C.descalco ? (C.chao ? 'Descalço, areia quente' : 'Descalço') : 'Calçado'}</small></p>`)(ctx.clima()) : ''}
        <p><span>Carga</span>${barra(levaAlguem() ? 1 : kg / max, kg > max || levaAlguem() ? '#d8583e' : kg > max * 0.75 ? '#e2b33a' : '#8ab45e')}<small>${ctx.pesoTxt ? ctx.pesoTxt() : `${kg.toFixed(1)} de ${max} kg${nasCostas()}`}</small></p></section>
      <section><h5>Luta</h5>
        <p class="armaL"><b style="color:${corpo.eq.arma1 ? corIt(corpo.eq.arma1) : 'inherit'}">${a.nome}</b>${a.rar ? ' <small>(' + RARIDADE[a.rar].nome + ')</small>' : ''}<br><small>Dano ${pontos(a.dano)} · ${golpes[a.id] || golpes[a.classe]}</small></p>
        <p class="subtit">Proteção da roupa (não é ferimento)</p>
        ${[['cabeca', 'Cabeça'], ['tronco', 'Tronco'], ['pernas', 'Pernas'], ['pes', 'Pés']].map(([k, n]) => `<p><span>${n}</span>${barra(defesa(corpo, k) / 0.35, '#8cb4d8')}<small>${defesa(corpo, k) ? pct(defesa(corpo, k)) : 'nenhuma'}</small></p>`).join('')}</section>
      <section class="famaS">${ctx.estado ? `<h5>Agora</h5><p><small>${ctx.estado()}</small></p>` : '<h5>Fama</h5>'}
        ${fama.map(([n, p], i) => `<p class="famaL">${ctx.famaSimbolos && ctx.famaSimbolos()[i] ? `<img class="famaSimbolo" src="${ctx.famaSimbolos()[i]}" alt="">` : ''}<span>${n}</span><small>${p}</small>${repv[i] !== undefined ? famaBarra(repv[i]) : ''}</p>`).join('')}
        ${ctx.companheiro && ctx.companheiro() ? `<p class="comp"><span>Companheiro</span><small>${ctx.companheiro()}</small></p>` : ''}</section>
    </div></div>`;
}
function iconeItem(it, x, y, cel, extra = '') {
  const [w, h] = tam(it), d = ITENS[it.id], ic = ICONE[it.id] || ICONE.sucata;
  const borda = it.rar ? `;border-color:${corIt(it)};box-shadow:inset 0 0 6px ${corIt(it)}` : '';
  // o ícone novo tem o tamanho do item na grade (metade da casa por pixel); deitado, gira junto
  const img = ic.novo ? `<img src="${ic.url}" style="position:absolute;left:50%;top:50%;width:${d.w * cel}px;height:${d.h * cel}px;transform:translate(-50%,-50%)${it.gira ? ' rotate(90deg)' : ''}">`
    : `<img src="${ic.url}" style="width:${Math.min(w, h) * cel * 0.9}px;height:${Math.min(w, h) * cel * 0.9}px">`;
  return `<div class="item${extra}" style="left:${x * cel}px;top:${y * cel}px;width:${w * cel - 2}px;height:${h * cel - 2}px${borda}">` +
    img + `${d.max && it.q > 1 ? `<b>${it.q}</b>` : ''}</div>`;
}
function htmlGrade(area, g) {
  let cels = '';
  for (let y = 0; y < g.gh; y++) for (let x = 0; x < g.gw; x++) {
    const cur = PN.cur.area === area && PN.cur.x === x && PN.cur.y === y;
    cels += `<div class="cel${cur ? ' cur' : ''}" data-area="${area}" data-x="${x}" data-y="${y}" style="left:${x * CEL}px;top:${y * CEL}px"></div>`;
  }
  const sob = PN.cur.area === area ? noLugar(g, PN.cur.x, PN.cur.y) : null;
  const itens = g.l.map(e => iconeItem(e.it, e.x, e.y, CEL, (area === 'bolsa' && (recusa(e.it) || naoServe(e.it)) ? ' recusa' : '') + (e === sob ? ' foco' : ''))).join('');
  let fantasma = '';
  if (PN.mao && PN.cur.area === area) {
    const ok = cabe(g, PN.mao.it, PN.cur.x, PN.cur.y);
    fantasma = iconeItem(PN.mao.it, PN.cur.x, PN.cur.y, CEL, ok ? ' mao' : ' mao nao');
  }
  return `<div class="grade" style="width:${g.gw * CEL}px;height:${g.gh * CEL}px">${cels}${itens}${fantasma}</div>`;
}
// o dano em pontos: a vida cheia vale 100
const pontos = v => Math.round(v * 100);
const sinal = (n, fmt) => n > 0 ? `<b class="melhor">▲ +${fmt(n)}</b>` : n < 0 ? `<b class="pior">▼ ${fmt(n)}</b>` : '<b>igual</b>';
// quanto a peça protege se for vestida (a gasta protege menos)
const PARTES = [['cabeca', 'Cabeça'], ['tronco', 'Tronco'], ['pernas', 'Pernas'], ['pes', 'Pés']];
const defNova = (it, parte) => defesa({ eq: { [parte]: it } }, parte);
// o quadro embaixo do Corpo: dano, proteção e carga de agora, e como ficam com o item que está no cursor
function quadroLuta(corpo, foco) {
  const d = foco && !Object.values(corpo.eq).includes(foco) ? ITENS[foco.id] : null;
  const linha = (nome, a, b, cheia, fmt, zero) => {   // a: agora; b: com o item (null: ele não mexe nisto)
    const larg = v => Math.round(Math.max(0, Math.min(1, v / cheia)) * 100), muda = b !== null && b !== a, sobe = b > a;
    const cor = sobe ? '#8ab45e' : '#d8583e', ate = muda ? Math.min(a, b) : a;
    return `<p class="ql${b !== null ? ' alvo' : ''}"><span>${nome}</span><i class="barra"><i style="width:${larg(ate)}%;background:#8cb4d8"></i>${muda ? `<i style="left:${larg(ate)}%;width:${larg(Math.max(a, b)) - larg(ate)}%;background:${cor}"></i>` : ''}</i>` +
      `<small>${b === null ? (a ? fmt(a) : zero) : `${fmt(a)} → <b class="${muda ? (sobe ? 'melhor' : 'pior') : ''}">${fmt(b)}</b>`}</small></p>`;
  };
  const cem = v => Math.round(v * 100), pc = v => v + '%';
  const arm = d && d.tipo === 'arma' && !d.ferramenta && d.dano ? pontos(armaDe(foco).dano) : null;
  const carga = d && d.slot === 'mochila' && d.carga ? cargaMax({ ...corpo, eq: { ...corpo.eq, mochila: foco } }) : null;
  return `<div class="quadroLuta"><h5>Luta${d && (arm !== null || carga !== null || PARTES.some(([k]) => k === d.slot)) ? ' <small>com este item</small>' : ''}</h5>
    ${linha('Dano', pontos(arma(corpo).dano), arm, 50, v => v, '0')}
    ${PARTES.map(([k, n]) => linha(n, cem(defesa(corpo, k)), d && d.slot === k ? cem(defNova(foco, k)) : null, 35, pc, 'nenhuma')).join('')}
    ${carga !== null ? linha('Carga', cargaMax(corpo), carga, 120, v => Math.round(v) + ' kg', '0') : ''}</div>`;
}
// um item que não está no corpo, comparado com o que você usa no lugar dele (arma com a arma da mão, roupa com a da mesma parte)
function comparaCom(corpo, foco, d) {
  if (Object.values(corpo.eq).includes(foco)) return '';
  if (d.tipo === 'arma' && !d.ferramenta) {
    const a = arma(corpo), dif = pontos(d.dano) - pontos(a.dano);
    return `Comparado com ${corpo.eq.arma1 ? (PN.quem !== 'eu' ? 'a dele, ' : 'sua ') + a.nome : 'as mãos'} (${pontos(a.dano)}): ${sinal(dif, n => n)}`;
  }
  if (d.slot && ['cabeca', 'tronco', 'pernas', 'pes'].includes(d.slot)) {
    const atual = corpo.eq[d.slot], dif = Math.round(defNova(foco, d.slot) * 100) - Math.round(defesa(corpo, d.slot) * 100);
    return `Comparado com ${atual ? nomeIt(atual) : 'nada'} (${pct(defesa(corpo, d.slot))}): ${sinal(dif, n => n + '%')}`;
  }
  return '';
}
const trocaTxt = () => (deles().some(d => !d.porque) ? ' ' + tecla('C', 'L3') + ' troca de mochila.' : '');
// no balcão de quem? O símbolo da facção e se ali compram contrabando
const recusa = it => !!(PN.loja && !PN.loja.bau && ITENS[it.id].ilegal && !PN.loja.ilegal), naoServe = it => !!(PN.ctx.naoUsa && PN.ctx.naoUsa(it));   // não serve: falta braço para usar
function balcaoDeQuem() {
  const L = PN.loja, F = L.faccao; if (L.bau || !F) return '';
  const url = F.img && urlSimbolo(F.img);
  return `<div class="faccao">${url ? `<img src="${url}" alt="">` : ''}<div><b>${F.nome}</b><span class="${L.ilegal ? 'melhor' : 'pior'}">${L.ilegal ? '✔ Compra contrabando' : '✖ Não compra contrabando'}</span></div></div>`;
}
function abaInventario() {
  const corpo = PN.ctx.corpo, kg = pesoTotal(corpo), max = cargaMax(corpo);
  const eq = SLOTS.map((s, i) => {
    const it = corpo.eq[s], cur = PN.cur.area === 'eq' && PN.cur.y === i;
    return `<div class="slot${cur ? ' cur' : ''}" data-area="eq" data-y="${i}"><span>${SLOT_NOME[s]}</span>${it ? `<img src="${ICONE[it.id].url}"><em style="color:${it.rar ? corIt(it) : 'inherit'}">${nomeIt(it)}</em>` : '<em class="vazio">vazio</em>'}</div>`;
  }).join('');
  // o item em foco: na mão, no cursor da grade ou no lugar do corpo
  let foco = PN.mao ? PN.mao.it : null;
  if (!foco && PN.cur.area === 'eq') foco = corpo.eq[SLOTS[PN.cur.y]];
  else if (!foco) { const g = grade(PN.cur.area), e = g && noLugar(g, PN.cur.x, PN.cur.y); foco = e && e.it; }
  let det = '<p class="vazio">Nada aqui.</p>';
  if (foco) {
    const d = foco.rar || foco.gasto ? { ...ITENS[foco.id], ...armaDe(foco) } : ITENS[foco.id], linhas = [], lj = PN.loja && !PN.loja.bau;
    if (foco.rar || foco.ef) linhas.push(`<b style="color:${corIt(foco)}">${RARIDADE[foco.rar || 0].nome}</b>${foco.ef ? ' · <b style="color:' + EFEITOS[foco.ef].cor + '">' + EFEITOS[foco.ef].nome + '</b>' : ''}`);
    if (d.tipo === 'arma') linhas.push(`Dano <b>${pontos(d.dano)}</b> · ${d.vel >= 1.1 ? 'rápida' : d.vel < 0.85 ? 'lenta' : 'normal'} · alcance ${d.alc > 300 ? 'longo' : d.alc > 120 ? 'grande' : d.alc > 90 ? 'médio' : 'curto'}`);
    if (d.fura < 0.9 && !d.diz) linhas.push('Fura armadura');
    if (d.tipo === 'arma' && d.classe === 'arco' && !d.tiro) linhas.push(d.diz || (d.arma ? 'Armar de novo leva dois segundos' : d.puxa > 1 ? 'Corda pesada de puxar' : 'Corda leve de puxar'));
    if (foco.id.startsWith('flecha') && corpo.eq && PN.quem === 'eu' && !PN.loja) linhas.push('Usar: põe esta na corda');
    if (d.tipo === 'arma' && d.classe !== 'arco') linhas.push('Lâmina ' + fioDe(foco));
    if (foco.enc) for (const k of foco.enc) linhas.push(({ dente: 'Dente encaixado: morde mais fundo', casco: 'Chapa encaixada: tira mais o equilíbrio', raio: 'Vidro de raio encaixado: às vezes estala', ceu: 'Ferro do céu no fio: custa a cegar' })[k]);
    if (naoServe(foco)) linhas.push('<b class="pior">✖ ' + PN.ctx.naoUsa(foco) + '</b>');
    if (d.ilegal) linhas.push((lj ? (recusa(foco) ? '<b class="pior">✖ Aqui não compram isto.</b> ' : '<b class="melhor">✔ Aqui compram isto.</b> ') : '') + 'Contrabando: só quem vive fora da lei compra, como a Lua e a Armaria da Ferrugem. O Cobrador da Arca toma.');
    if (d.def) linhas.push('Defesa ' + pct(d.def * (1 - 0.45 * (foco.gasto || 0))) + (d.defClava !== undefined ? ' contra fio e ponta, ' + pct(d.defClava) + ' contra pancada' : '') + ' · ' + costuraDe(foco) + (d.lento ? ' · pesa nos movimentos' : ''));
    if (d.sol > 0) linhas.push(d.sol >= 0.3 ? 'Protege bem do sol' : 'Protege um pouco do sol');
    if (d.sol < 0) linhas.push('Esquenta no sol');
    if (d.frio) linhas.push(d.frio >= 0.25 ? 'Esquenta bem à noite' : 'Esquenta um pouco à noite');
    if (d.slot === 'pes') linhas.push(foco.id === 'botasFeltro' ? 'A areia quente atravessa' : 'Protege os pés da areia quente');
    if (d.agua) linhas.push('Leva doze goles de água');
    if (foco.id === 'barril') linhas.push(cheioTxt(foco));
    { const n = anotado(foco); if (n) linhas.push(n); }
    if (PN.ctx.serve) for (const l of PN.ctx.serve(foco.id)) linhas.push(l);
    if (d.maos === 2) linhas.push('Ocupa as duas mãos: o escudo vai para as costas');
    if (d.gw) linhas.push(`Grade ${d.gw} × ${d.gh} · aguenta mais ${d.carga} kg`);
    const cmp = comparaCom(corpo, foco, d); if (cmp) linhas.push(cmp);
    linhas.push(`${(d.kg * foco.q).toFixed(1)} kg · ${lj && !lj.bau && (PN.mao ? PN.mao.de === 'loja' : PN.cur.area === 'loja') ? 'custa ' + qtCunhas(compra(foco)) : 'vale ' + ( qtCunhas(lj && !recusa(foco) ? venda(foco) : precoVendaIt(foco)) + (recusa(foco) ? ' para quem compra' : ' na venda'))}${leOlho(foco)}`);
    if (lj && d.tipo !== 'dinheiro' && d.tipo !== 'missao') {   // v53: o preço do lugar, em palavras
      const f = fator(foco);
      if (f < 0.85) linhas.push('<b style="color:#8fb0b8">Aqui sobra</b>: vale pouco neste lugar.'); else if (f > 1.2) linhas.push('<b style="color:#e2b33a">Aqui falta</b>: dão mais por isso.');
      if (PN.cur.area !== 'loja' && cheio(foco) > 0.25) linhas.push('Já compraram muito disso. Em uns dias o preço volta.');
    }
    const ic = ICONE[foco.id], k = ic.novo ? Math.min(3, 120 / ic.height, 96 / ic.width) : 0;
    const grande = ic.novo ? `<div class="detIc" style="${foco.rar ? 'border-color:' + corIt(foco) : ''}"><img src="${ic.url}" style="width:${Math.round(ic.width * k)}px;height:${Math.round(ic.height * k)}px"></div>` : '';
    det = grande + `<h3 style="color:${foco.rar ? corIt(foco) : 'inherit'}">${ic.novo ? '' : `<img src="${ic.url}"> `}${nomeIt(foco)}${foco.q > 1 ? ' ×' + foco.q : ''}</h3><p>${descIt(foco)}</p><p class="num">${linhas.join('<br>')}</p>`;
  }
  const loja = PN.loja ? `<div class="col"><h4>${PN.loja.nome}${PN.loja.bau ? '' : ` <small><img src="${ICONE.cunha.url}"> ${PN.loja.cunhas} em caixa</small>`}${PN.loja.peso ? ` <small${PN.loja.cheia() ? ' style="color:#e07a4a"' : ''}>${PN.loja.peso()}${PN.loja.cheia() ? ', pesado demais' : ''}</small>` : ''}</h4>${balcaoDeQuem()}${htmlGrade('loja', PN.loja.grade)}<p class="num">${PN.loja.corpo ? 'O que você não pegar continua com ele. ' + (tecla('G', 'Y')) + ' pega tudo.' : PN.loja.minha ? 'Arraste para passar de uma mochila para a outra.' : PN.loja.bau ? 'Arraste, ou aperte ' + (E.usaPad ? tecla('U', 'X') : tecla('U', 'X') + ' ou o botão direito') + ', para guardar e tirar.' + trocaTxt() : 'Arraste para a ' + (PN.quem !== 'eu' ? 'mochila do ' + PN.ctx.eu.nome : 'sua mochila') + ' para comprar.' + trocaTxt()}</p></div>` : '';
  return `<div class="inv">
    <div class="col eq"><h4>Corpo</h4>${eq}${quadroLuta(corpo, foco)}</div>
    <div class="col"><h4>${PN.quem !== 'eu' ? 'Mochila do ' + PN.ctx.eu.nome : 'Mochila'} <button class="organiza" id="btOrganiza">Organizar (${tecla('O', 'LT')})</button> <small${PN.ctx.pesado && PN.ctx.pesado() ? ' style="color:#e07a4a"' : ''}>${PN.ctx.pesoTxt ? PN.ctx.pesoTxt() + (PN.ctx.pesado() ? ', pesado demais' : '') : `${kg.toFixed(1)} / ${max} kg${nasCostas()}`} · <img src="${ICONE.cunha.url}"> ${corpo.cunhas}</small></h4>${htmlGrade('bolsa', corpo.grade)}
      <div class="det">${det}</div><div id="painelAviso">${aviso.ate > performance.now() ? aviso.txt : ''}</div></div>
    ${loja}</div>`;
}
function ligaMouseInventario() {
  const bo = document.getElementById('btOrganiza'); if (bo) bo.onclick = () => { organiza(); desenha(); };
  document.querySelectorAll('#painelCorpo .cel, #painelCorpo .slot').forEach(el => {
    const vai = () => { PN.cur = { area: el.dataset.area, x: +(el.dataset.x || 0), y: +el.dataset.y }; };
    el.onmouseenter = () => { const a = PN.cur; vai(); if (a.area !== PN.cur.area || a.x !== PN.cur.x || a.y !== PN.cur.y) desenha(); };
    el.onmousedown = ev => { vai(); if (ev.button === 2) usaNoCursor(); else { const vazia = !PN.mao; pegaSolta(); PN.puxou = vazia && PN.mao ? { ...PN.cur } : null; } desenha(); };
    el.onmouseup = ev => {   // arrastar de verdade: soltou o botão em outro lugar, solta o item ali (clicar e clicar continua valendo)
      const p = PN.puxou; PN.puxou = null; if (ev.button || !p || !PN.mao) return;
      vai(); if (p.area !== PN.cur.area || p.y !== PN.cur.y || p.x !== PN.cur.x) { pegaSolta(); desenha(); }
    };
  });
}
// uma loja: grade com o estoque do dia
const CONTRABANDO = 'Isso é contrabando. Aqui ninguém compra: procure a Lua, no Ponto Final, ou a Armaria da Ferrugem.';
export function novaLoja(nome, ids, especial = false, ilegal = false, chave = '') {
  // o maior primeiro, para caber; a loja que vende muita coisa ganha mais fileiras de prateleira
  ids = [...ids].sort((a, b) => ITENS[b].w * ITENS[b].h - ITENS[a].w * ITENS[a].h);
  const g = novaGrade(8, Math.max(8, Math.min(12, Math.ceil(ids.reduce((s, id) => s + ITENS[id].w * ITENS[id].h, 0) / 8 * 1.35) + (especial ? 2 : 0))));
  // a quantidade varia de um dia para o outro (de 3 a 10 do que se compra em monte)
  for (const id of ids) guarda(g, id, ITENS[id].max ? Math.min(ITENS[id].max, 3 + (Math.random() * 8 | 0)) : 1);
  if (especial) {   // uma ou duas peças melhores por dia, mais caras
    const armas = ids.filter(id => ITENS[id].tipo === 'arma');
    // tem dia que não chega arma nenhuma: aí não há peça melhor para sortear
    if (armas.length) for (let k = 0; k < 2; k++) { const it = sorteia(armas[Math.random() * armas.length | 0], 2); if (it.rar) guardaIt(g, it); }
  }
  for (const e of g.l) if (e.it.id.startsWith('mapaEst')) e.it.de = chave;   // v74: quem desenhou
  return { nome, grade: g, cunhas: CAIXA[nome] || 150, ilegal, chave };
}
// quanto cada vendedor tem em caixa por dia (para comprar o que você vende)
const CAIXA = { 'Ônibus do Posto 7': 90, 'Barraca da Cisterna': 60, 'Bar A Última Gota': 70, 'Forja do Bento': 260, 'Utilidades do Seu Lauro': 150, 'Panos da Dona Íris': 200, 'Mesa da Lua': 320, 'Despensa da Velha Joana': 60, 'Armaria da Ferrugem': 380, 'Armazém da Guilda': 220, 'Sal do Tesh': 160 };
