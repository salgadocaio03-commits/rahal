// Rahal, mini jogo: a sua caravana (29/12/2026, plano em docs/design/2026-12-29-tres-caminhos.md).
// Estado em G.com = { l: [fichas], total, forn, pontos, feito, restos, novas, rival, n }. Uma ficha é uma caravana: um bicho, quem conduz, a carga,
// para onde vai e o que traz. Longe do jogador ela é só conta; perto vira gente (condutor, bicho e escolta). Nada aqui avisa na tela: quem conta é
// o condutor, quando você fala com ele, e os boatos. Regra de preço: a mesma das lojas (fatorDe, parteDaLoja, G.mercado).
import { ITENS, PRECO_LUGAR, conta, tira, guarda, guardaIt, novaGrade, novoItem, precoIt, parteDaLoja, fatorDe, LOJAS, LUGAR_DA_LOJA } from './itens.js?v=85';
import { LUGAR } from './mundo.js?v=85';
import { CAIXA } from './dinheiro.js?v=85';
import { segundos } from './relogio.js?v=85';
import { caminhos, noCaminho } from './rotas.js?v=85';

const VEL = 88, DIA = 1440, VE = 2300, MAX = 3;
// onde uma caravana encosta: o lugar no mapa e as lojas que compram ali
export const PRACA = {
  guilda: { em: 'guilda', nome: 'Posto da Guilda', lojas: ['guilda'] }, pontofinal: { em: 'cidade', nome: 'Ponto Final', lojas: ['lauro', 'iris', 'tonha', 'bento'], canto: [-1050, -1250] }, vila: { em: 'vila', nome: 'Vila do Trilho', lojas: ['joana'] },
  posto: { em: 'onibus', nome: 'Posto 7', lojas: ['zuleica'] }, cisterna: { em: 'cisterna', nome: 'Cisterna', lojas: ['celeste'] }, ferrugem: { em: 'ferrugem', nome: 'Posto da Ferrugem', lojas: ['ferrugem'] }, fendas: { em: 'fendas', nome: 'Vila das Fendas', lojas: ['fendas'], segredo: true },
  vilapedra: { em: 'vilapedra', nome: 'Vila na Pedra', lojas: ['jandira', 'firma'] }, debaixo: { em: 'debaixo', nome: 'Rua de zinco', lojas: ['zinco'] }, porto: { em: 'porto', nome: 'Porto Seco', lojas: ['marola', 'maresia'] }, beirafunda: { em: 'lago', nome: 'Beira-Funda', lojas: ['cumbuca'], canto: [1500, 300] }, trepadeira: { em: 'trepadeira', nome: 'Trepadeira', lojas: ['seiva'] },
  forte: { em: 'forte', nome: 'Forte da Ferrugem', lojas: ['quartel'], canto: [-900, 700] }, forja: { em: 'forja', nome: 'Forja dos Trilhos', lojas: ['tenaz'] }, queimada: { em: 'queimada', nome: 'Vila Queimada', lojas: ['nilza', 'olinda'] }, ferrovelho: { em: 'ferrovelho', nome: 'Ferro-velho', lojas: ['parafuso'] }, mosteiro: { em: 'mosteiro', nome: 'Mosteiro dos Peregrinos', lojas: ['mosteiro', 'vidro'] },
};
const COND = [
  { nome: 'Juvenal Duas-Trouxas', arte: 'juvenal', oi: ['Bicho carregado, corda dupla, água no odre. Só falta você dizer para onde.', 'Estrada é igual sogra: a gente respeita e não conta vantagem.', 'Dormi com um olho só. O outro ficou na carga.'] },
  { nome: 'Mariana do Laço', arte: 'mariana', ela: true, oi: ['Nó meu não solta. Pode mandar.', 'Eu conheço essa estrada pelo cheiro. O pior trecho cheira a nada.', 'Se eu atrasar, foi o bicho. Se eu chegar cedo, fui eu.'] },
  { nome: 'Seu Bitu', arte: 'bitu', oi: ['Quarenta anos de estrada. Nenhuma me levou aonde eu queria. Mas a carga chegou.', 'Devagar. Quem corre no deserto chega primeiro na sede.', 'Eu falo com o bicho a viagem inteira. Ele discorda de quase tudo.'] },
];
const DONO = { guilda: 'A Odete', pontofinal: 'O Seu Lauro', vila: 'A Joana', posto: 'A Zuleica', cisterna: 'A Dona Celeste', ferrugem: 'O Mestre Ruço', fendas: 'O povo das Fendas', vilapedra: 'A Jandira', debaixo: 'O Zinco', porto: 'A Marola', beirafunda: 'O Cumbuca', trepadeira: 'A Seiva', forte: 'A Intendência', forja: 'O Tenaz', queimada: 'A Nilza', ferrovelho: 'O Parafuso', mosteiro: 'O Mosteiro' };
const sorte = (a, b) => { let h = Math.imul(a, 374761393) + Math.imul(b, 668265263) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; }, soma = s => [...s].reduce((n, c) => n * 31 + c.charCodeAt(0) | 0, 7);
const miudo = id => ITENS[id].nome.toLowerCase().replace(/ \(.*/, ''), lista = l => l.join(', ').replace(/, ([^,]*)$/, ' e $1');

export function criaComercio(C) {
  const { G, eu, M, dist, som, aviso, balao, abreFala, escolhas, R, entre, serGrade, desGrade, CARGA } = C;
  const Z = () => G.com, t = () => C.agoraMin(), ficha = id => Z().l.find(f => f.id === id), tchau = { txt: 'Até mais', f: () => {} };
  const gradeDe = b => novaGrade(CARGA[b].gw, CARGA[b].gh), cunhas = n => n + (n === 1 ? ' cunha' : ' cunhas');

  // ---------- as pessoas: três condutores, duas escoltas para cada um, o dono da concorrência ----------
  const P = COND.map((q, k) => ({ q, k,
    c: C.cid('cond' + k, q.nome, 'andarilho', 600, 1500 + k * 60, { arte: q.arte, ela: !!q.ela, oculto: true, daCar: k, alcance: 125 }),
    g: [0, 1].map(i => C.cid('condg' + k + i, i ? 'Escolta sua' : 'Escolta sua', 'andarilho', 600, 1700 + k * 60 + i * 20, { arte: 'escoltasua', oculto: true, daCar: k, alcance: 105, guarda: true, vidaMax: 1.8, equilMax: 1.4, equil: 1.4, corpo: C.corpoDeGuarda(i ? 'espada' : 'lanca', 'capacete') })), b: null, tipo: null, visivel: false }));
  const rival = C.cid('rival', 'Balbino Meia-Conta', 'andarilho', 600, 2000, { arte: 'balbino', oculto: true, daCar: 'rival', alcance: 125 });
  const VEND = [0, 1, 2].map(i => C.cid('vendp' + i, ['Dalva', 'Nico', 'Dona Benta'][i], 'andarilho', 600, 2100 + i * 40, { arte: ['carregadora', 'caravaneiro', 'carregadora'][i], ela: i !== 1, oculto: true, daCar: 'ponto', alcance: 120 }));
  C.cidadaos.push(...P.flatMap(p => [p.c, ...p.g]), rival, ...VEND); C.gente.push(...P.flatMap(p => [p.c, ...p.g]), rival, ...VEND);
  const guardas = () => P.flatMap(p => p.g).filter(g => !g.oculto);
  function bicho(p, tipo) {
    if (p.tipo === tipo) return p.b; if (p.b) p.b.oculto = true; const ja = (p.todos || (p.todos = {}))[tipo];
    p.b = ja || (p.todos[tipo] = C.fera(tipo, 600, 1500, { inimigo: false, oculto: true, daCar: p.k, raioP: CARGA[tipo].raio * 0.8 })); if (!ja) C.gente.push(p.b); p.tipo = tipo; return p.b;
  }

  // ---------- os cantos: onde encosta em cada praça (longe das casas e da estrada), calculado uma vez ----------
  const VAGA = {}, nunca = new Set(['pedra_pequena', 'arbusto', 'sal', 'ossos_bicho']);
  let CERCA = []; const livre = (x, y, r) => !CERCA.some(c => Math.abs(c.x - x) < 700 && Math.abs(c.y - y) < 600 && (c.caixas ? c.caixas.some(([a, b, w, h]) => c.x + a < x + r && c.x + a + w > x - r && c.y + b < y + r * 0.7 && c.y + b + h > y - r * 0.7) : Math.hypot(c.x - x, c.y - y) < (c.raio || 24) + r)) && !M.terras.barra(x, y);
  let VIZ = null;   // as peças em volta de cada praça, achadas de uma vez só
  function vizinhas() {
    if (VIZ) return VIZ; VIZ = {}; const l = Object.entries(PRACA).map(([k, q]) => { const p = LUGAR[q.em], [ox, oy] = q.canto || [0, 0]; return [p.x + ox, p.y + oy, VIZ[k] = []]; });
    const poe = c => { if (c.tipo !== 'peca' || c.chao || nunca.has(c.nome)) return; for (const [x, y, v] of l) if (c.x - x < 3200 && x - c.x < 3200 && c.y - y < 2600 && y - c.y < 2600) v.push(c); };
    for (const c of M.coisas) poe(c); for (const c of M.terras.todas) poe(c); return VIZ;
  }
  function vaga(lug, k = 0) {
    if (lug === 'base') { const p = C.patioDaBase(); return p ? { x: p.x - 170 + k * 170, y: p.y + 120 + (k % 2) * 40 } : null; }
    if (VAGA[lug]) return VAGA[lug][k]; const l = LUGAR[PRACA[lug].em], [ox, oy] = PRACA[lug].canto || [0, 0], v = [];
    CERCA = vizinhas()[lug];
    for (let r = 380; r < 2300 && v.length < 5; r += 70) for (let a = 0; a < 20 && v.length < 5; a++) { const g = a * 0.314 + r, x = Math.round(l.x + ox + Math.cos(g) * r), y = Math.round(l.y + oy + Math.sin(g) * r * 0.75); if (livre(x, y, 100) && v.every(o => Math.hypot(o.x - x, o.y - y) > 300)) v.push({ x, y }); }
    while (v.length < 5) v.push({ x: l.x + ox + 300 * v.length, y: l.y + oy + 500 }); VAGA[lug] = v; return v[k];
  }
  const ondeEsta = f => { if (f.est === 'vai' || f.est === 'volta') { const p = noCaminho(f.rota, f.est === 'vai' ? f.s : f.rota.L - f.s); return f.est === 'vai' ? p : { ...p, ux: -p.ux, uy: -p.uy }; } const v = vaga(f.em, f.k) || vaga('guilda', f.k); return { ...v, ux: 1, uy: 0 }; };

  // ---------- para onde dá para ir ----------
  const conhece = lug => { const q = PRACA[lug]; return q && (!q.segredo || G.fendas.conf > 0.2) && C.conhecido(LUGAR[q.em]); };
  function destinos(f) {
    const de = caminhos(n => n.tipo === 'casa' || C.visto(n.x, n.y) || n.mapa && C.temMapa(n.mapa))(ondeEsta(f)), l = [];
    for (const lug of Object.keys(PRACA)) if (lug !== f.em && conhece(lug)) { const v = vaga(lug, f.k), r = de(v); if (r) l.push({ lug, r }); }
    if (f.em !== 'base' && C.patioDaBase()) { const r = de(vaga('base', f.k), 12000); if (r) l.push({ lug: 'base', r }); }
    return l.sort((a, b) => a.r.L - b.r.L);
  }
  const nomeP = lug => (lug === 'base' ? 'O seu lugar' : PRACA[lug].nome), noP = lug => (lug === 'base' ? 'no seu lugar' : /^(Vila|Cisterna|Rua|Trep|Forja)/.test(PRACA[lug].nome) ? 'na ' + PRACA[lug].nome : 'no ' + PRACA[lug].nome);
  const tempo = L => { const m = L / VEL / 1860; return m < 0.12 ? 'logo ali' : m < 0.3 ? 'umas horas' : m < 0.6 ? 'meio dia' : m < 1.2 ? 'um dia' : m < 1.8 ? 'dia e meio' : m < 2.6 ? 'dois dias' : 'três dias'; };
  const chance = (f, r) => Math.min(0.7, r.risco / 90000 * 0.42 * [1, 0.5, 0.28][f.g] * (Z().rival.st === 1 ? 1.5 : Z().rival.st === 2 ? 0.8 : 1) * C.risco());
  const perigo = (f, r) => { const c = chance(f, r); return c < 0.05 ? 'estrada calma' : c < 0.13 ? 'pede atenção' : c < 0.28 ? 'perigosa' : 'muito perigosa'; };

  // ---------- vender e comprar ----------
  const pedidoDe = lug => { const s = Math.floor((G.dia + soma(lug) % 5) / 5), l = Object.entries(PRECO_LUGAR[lug] || {}).filter(([id, v]) => v >= 1.35 && ITENS[id] && !ITENS[id].ilegal && !['tintaAzul', 'muda', 'ovoMae', 'ferroCeu'].includes(id) && ITENS[id].val >= 2); if (!l.length) return null; const id = l[Math.floor(sorte(s, soma(lug)) * l.length)][0]; return { id, s, aberto: Z().feito[lug] !== s }; };
  const nivel = (lug, id) => ((G.mercado[lug] || {})[id] || 0);
  function precoAqui(lug, it) { let m = 0; for (const j of PRACA[lug].lojas) if (!ITENS[it.id].ilegal || LOJAS[j] && LOJAS[j].ilegal) m = Math.max(m, fatorDe(j, it.id)); return m && ITENS[it.id].val ? precoIt(it) * parteDaLoja(it.id) * m * 1.12 * (1 - 0.5 * (it.gasto || 0)) * (Z().rival.st === 1 ? 0.85 : 1) : 0; }
  function vende(f, lug) {   // esvazia a carga na praça: cada peça vendida baixa o preço ali, e o dinheiro das lojas tem fim
    const ped = pedidoDe(lug), feito = {}; let caixa = PRACA[lug].lojas.reduce((s, j) => s + (CAIXA[j] || 120), 0) * 1.4, ganho = 0, pedido = 0;
    const merc = G.mercado[lug] || (G.mercado[lug] = {});
    for (const e of f.grade.l.slice().sort((a, b) => precoAqui(lug, b.it) - precoAqui(lug, a.it))) {
      const I = ITENS[e.it.id]; if (I.tipo === 'dinheiro' || I.tipo === 'missao') continue; const base = precoAqui(lug, e.it); if (!base) continue;
      while (e.it.q > 0) { const quer = ped && ped.aberto && ped.id === e.it.id && pedido < 12, um = base * (quer ? 1.5 : 1) * (1 - 0.5 * (merc[e.it.id] || 0)); if (um > caixa || (merc[e.it.id] || 0) > 0.92 && !quer) break; caixa -= um; ganho += um; if (quer) pedido++; else merc[e.it.id] = Math.min(1, (merc[e.it.id] || 0) + 0.022 + I.val / 650); feito[e.it.id] = (feito[e.it.id] || 0) + 1; e.it.q--; }
      if (e.it.q <= 0) f.grade.l.splice(f.grade.l.indexOf(e), 1);
    }
    if (pedido) Z().feito[lug] = ped.s;
    ganho = Math.floor(ganho); if (ganho) { forneceu(lug, ganho); Z().total += ganho; Z().foi[lug] = (Z().foi[lug] || 0) + ganho; if (Z().rival.st === 1 && ganho >= 60 && (Z().rival.f -= 1) <= 0) { Z().rival.st = 4; Z().rival.dia = G.dia; } C.vendeu(ganho); }
    const pt = Z().pontos[lug]; if (pt) { for (const e of f.grade.l.slice()) { const q = e.it.q, s = guardaIt(pt.grade, { ...e.it }); if (!s) f.grade.l.splice(f.grade.l.indexOf(e), 1); else e.it.q = Math.min(q, s); } f.din += pt.gaveta; pt.gaveta = 0; }
    return { ganho, feito, sobrou: f.grade.l.reduce((s, e) => s + e.it.q, 0), pedido: pedido ? ped.id : null };
  }
  function compra(f, lug) {
    if (!f.traz || lug === 'base') return 0; const j = PRACA[lug].lojas.find(j => LOJAS[j] && LOJAS[j].vende.includes(f.traz)); if (!j) return 0;
    const um = Math.max(1, Math.ceil(ITENS[f.traz].val * fatorDe(j, f.traz) * 0.95)); let n = 0; while (f.din - um >= 10 && n < 60 && !guarda(f.grade, f.traz, 1)) { f.din -= um; n++; } return n;
  }
  const VISTAS = ['pano', 'oleo'];
  function forneceu(lug, v) { const a = Z().forn[lug] || 0; Z().forn[lug] = a + v; for (const k of [600, 2000]) if (a < k && a + v >= k) { Z().novas.unshift({ lug, k }); Z().novas.length = Math.min(4, Z().novas.length); enfeita(); } }

  // ---------- a viagem ----------
  const paga = (f, L) => Math.ceil(6 + L / VEL / 1860 * 9 + f.g * 14);
  function parte(f, d) {
    Object.assign(f, { para: d.lug, rota: d.r, s: 0, est: 'vai', sai: t(), ass: null }); const c = chance(f, d.r); if (R() < c) f.ass = [0.15 + R() * 0.7, R() < 0.55 ? 'vai' : 'volta'];
    const p = P[f.k]; if (p.visivel) balao(p.c, ['Vamos!', 'Puxa!', 'Até a volta!'][R() * 3 | 0], 2.4, 0);
  }
  function chegou(f) {
    const L = f.rota.L;
    if (f.est === 'vai') {
      f.em = f.para; if (f.em === 'base') return descarrega(f);
      const r = vende(f, f.em); f.din += r.ganho; f.din -= paga(f, L) * 0; const n = compra(f, f.em); f.conta = { lug: f.em, ganho: r.ganho, feito: r.feito, sobrou: r.sobrou, pedido: r.pedido, n, id: f.traz }; f.est = 'troca'; f.ate = t() + 90; return;
    }
    f.em = f.casa; const c = paga(f, L * 2); f.din -= c; if (f.din < 0) { f.deve = -f.din; f.din = 0; } if (f.em === 'base') descarrega(f); else f.est = 'parada'; f.viagens++;
  }
  function descarrega(f) {   // no pátio da base: o que veio vai para os baús, e a ordem fixa carrega de novo
    f.est = 'parada'; const l = C.bausDaBase(); for (const e of f.grade.l.slice()) { const s = guardaNos(l, e.it); if (!s) f.grade.l.splice(f.grade.l.indexOf(e), 1); else e.it.q = s; }
    if (f.din > 0) { let n = f.din; for (const g of l) { if (n <= 0) break; n = guarda(g, 'cunha', n); } f.din = n; }
    f.ate = t() + 240;
  }
  function guardaNos(l, it) { let q = it.q; for (const g of l) { if (q <= 0) return 0; const s = guardaIt(g, { ...it, q }); q = typeof s === 'number' ? s : s ? q : 0; } return q; }
  function carregaDaBase(f) { const l = C.bausDaBase(); let n = 0; for (const [id, q] of Object.entries(f.ordem.leva)) for (let i = 0; i < q; i++) { const g = l.find(g => conta(g, id)); if (!g || guarda(f.grade, id, 1)) break; tira(g, id, 1); n++; } return n; }
  function perde(f) {
    const p = ondeEsta(f); Z().restos.push({ id: ++Z().n, x: Math.round(p.x + 60), y: Math.round(p.y + 40), k: f.k, ate: G.dia + 6, grade: f.grade }); if (Z().restos.length > 4) Z().restos.shift();
    const g = Z().restos[Z().restos.length - 1].grade; for (const e of g.l.slice()) if (R() < 0.35) g.l.splice(g.l.indexOf(e), 1);
    Object.assign(f, { grade: gradeDe(f.b), din: 0, est: 'perdida', em: f.casa, volta: G.dia + 1, g: 0, conta: { perdeu: 1, x: p.x, y: p.y, r: Z().n }, ordem: f.ordem && { ...f.ordem, on: false } }); poeRestos();
  }
  function avanca(f, s, agora, perto) {
    if (f.est === 'perdida') { if (G.dia > f.volta || G.dia === f.volta && C.hora() > 8) f.est = 'parada'; return; }
    if (f.est === 'troca') { if (agora >= f.ate) { f.est = 'volta'; f.s = 0; } return; }
    if (f.est === 'parada') {
      if (f.ordem && f.ordem.on && f.em === 'base' && agora >= (f.ate || 0) && C.hora() > 5 && C.hora() < 17) { f.ate = agora + 360; if (!C.patioDaBase()) return; if (!f.grade.l.length && !carregaDaBase(f)) { f.semNada = 1; return; } f.semNada = 0; const d = destinos(f).find(d => d.lug === f.ordem.para); if (d) parte(f, d); } return;
    }
    if (f.briga) return; const L = f.rota.L; f.s += VEL * s;
    if (f.ass && f.ass[1] === f.est && f.s / L >= f.ass[0]) { f.ass = null; if (perto) { if (ataca(f)) return; } else if (R() < 0.25 + f.g * 0.2) { if (f.g && R() < 0.4) f.g--; f.susto = 1; } else return perde(f); }
    if (f.s >= L) { f.s = L; chegou(f); }
  }

  // ---------- perto: gente de verdade ----------
  function lugar(f, i) { const p = ondeEsta(f), anda = f.est === 'vai' || f.est === 'volta'; if (!anda) return [[0, 0], [118, 26], [-104, 44], [70, 104]].map(([x, y]) => ({ x: p.x + x, y: p.y + y }))[i]; const [tr, l] = [[0, 70], [170, 84], [70, 150], [230, 20]][i], q = f.est === 'vai' ? noCaminho(f.rota, Math.max(0, f.s - tr)) : noCaminho(f.rota, Math.min(f.rota.L, f.rota.L - f.s + tr)), s = f.est === 'vai' ? 1 : -1; return { x: q.x - q.uy * l * s, y: q.y + q.ux * l * s * 0.8 }; }
  const todos = (p, f) => [p.c, bicho(p, f.b), ...p.g.slice(0, f.g)];
  function some(p) { p.c.oculto = true; if (p.b) p.b.oculto = true; for (const g of p.g) g.oculto = true; p.visivel = false; }
  function passoFicha(f, dt) {
    const p = P[f.k], o = ondeEsta(f), d = Math.hypot(o.x - eu.x, o.y - eu.y), ve = !eu.sub && d < VE + (p.visivel ? 300 : 0) && f.est !== 'perdida', l = todos(p, f);
    if (ve && !p.visivel) { p.visivel = true; l.forEach((q, i) => { const a = lugar(f, i); Object.assign(q, { x: a.x, y: a.y, vx: 0, vy: 0, oculto: false, sub: false, caido: false, vida: 1, estado: 'livre', foge: 0 }); }); }
    else if (!ve && p.visivel) { some(p); if (f.briga) { f.briga = 0; for (const b of C.ladroes()) if (b.assalta === 'sua') C.sai(b); } }
    const falando = p.visivel && l.some(q => G.falando(q)), atrasado = p.visivel && Math.hypot(p.c.x - lugar(f, 0).x, p.c.y - lugar(f, 0).y) > 190;
    if (f.briga) passoBriga(f, p, dt); else if (!falando && !atrasado && !(p.visivel && G.torm > 0.5)) avanca(f, dt, t(), p.visivel); if (!p.visivel || f.est === 'perdida') return;
    l.forEach((q, i) => {
      if (q.caido) return; const a = lugar(f, i); if (f.briga || falando && q !== p.b) { if (q.guarda) q.posto = q.posto || { ...a, ang: 0 }; else { q.agachado = !!f.briga && q === p.c; C.anda(q, 0, 0, dt); C.move(q, dt); } return; } q.agachado = false;
      if (q.guarda) { q.posto = { ...a, ang: 0 }; q.ritmo = 2.2; } else { const dx = a.x - q.x, dy = a.y - q.y, k = Math.hypot(dx, dy), v = 128; if (k > 700 && !C.naTela(q)) Object.assign(q, { x: a.x, y: a.y }); else if (k > 10) C.anda(q, dx / k * Math.min(v, k * 1.8), dy / k * Math.min(v, k * 1.8), dt); else C.anda(q, 0, 0, dt); C.move(q, dt); }
      if (q.anda && f.est !== 'parada' && R() < dt * 1.4) (G.rastros = G.rastros || []).push({ x: Math.round(q.x + entre(-8, 8)), y: Math.round(q.y), t0: C.agoraDia(), ang: Math.atan2(q.vx, q.vy), bicho: q === p.b });
    });
  }
  function ataca(f) {
    const l = C.ladroes(); if (C.ocupado() || !l.every(b => b.oculto || b.caido)) return false; const p = P[f.k], a = R() * 6.28;
    l.forEach((b, i) => { C.ergue(b, p.c.x + Math.cos(a) * 720 + i * 60, p.c.y + Math.sin(a) * 520 + i * 44); Object.assign(b, { casa: { x: p.c.x, y: p.c.y }, alvo: { x: p.c.x + (i - 1) * 60, y: p.c.y + 30 }, espera: 99, assalta: 'sua', cobra: false, nome: 'bandido', inimigo: true, irritado: true }); b.corpo.eq.arma1 = C.sorteia(['espada', 'porrete', 'arco'][i], 1); });
    f.briga = 0.01; f.semG = 0; balao(p.c, 'Bandido! Na carga ninguém mexe!', 3, 0); som.alerta(); return true;
  }
  function passoBriga(f, p, dt) {
    f.briga += dt; const l = C.ladroes().filter(b => b.assalta === 'sua' && !b.caido && !b.oculto && b.ia !== 'foge'), g = p.g.some(g => !g.oculto && !g.caido);
    if (!l.length || l.every(b => dist(b, p.c) > 1700)) { f.briga = 0; f.g = p.g.filter(g => !g.oculto && !g.caido).length; balao(p.c, 'Foram embora. Conta os fardos, e vamos.', 3, 0); C.fato('ajudou'); return; }
    if (!g) for (const b of l) if (b.ia === 'ronda' && dist(b, p.c) < 190) f.semG += dt / l.length;
    if (f.semG > 9 || f.briga > 110 && !g) { balao(p.c, 'Leva! Leva tudo!', 3, 0); f.briga = 0; perde(f); for (const b of l) { b.ia = 'foge'; b.alvoLuta = null; b.casa = { x: b.x + 2400, y: b.y }; b.alvo = null; } p.visivel = false; for (const q of [p.c, p.b]) { q.foge = 20; } p.some = 8; }
  }

  // ---------- os restos: a carga que ficou na areia espera uns dias ----------
  let pecasR = [];
  function poeRestos() { for (const c of pecasR) { const i = M.coisas.indexOf(c); if (i >= 0) M.coisas.splice(i, 1); } pecasR = Z().restos.map(r => ({ tipo: 'peca', nome: 'destroco', x: r.x, y: r.y, img: C.IMG.destroco, ox: 95, oy: 80, raio: 0, usa: 'restoC', alcance: 125, resto: r })); M.coisas.push(...pecasR); }

  // ---------- os pontos de venda e o que melhora numa cidade abastecida ----------
  let pecasP = [], enf = [];
  const ENF = [['caixote', -60, 20], ['barril', 10, 34], ['lampiao', 90, 0], ['bandeirola', -150, -10]], tiraPecas = l => { for (const c of l) { const i = M.coisas.indexOf(c); if (i >= 0) M.coisas.splice(i, 1); } };
  function poePontos() {
    tiraPecas(pecasP); pecasP = []; VEND.forEach(v => { v.oculto = true; v.ponto = null; });
    Object.keys(Z().pontos).forEach((lug, i) => { const v = vaga(lug, 3), im = C.desenhoDaBase('banca'); if (!v) return; if (im) { const c = { tipo: 'peca', nome: 'base_banca', x: v.x, y: v.y, img: im, ox: im.ox, oy: im.oy, caixas: [[-112, -34, 224, 58]], raio: 29 }; pecasP.push(c); M.coisas.push(c); } const q = VEND[i]; if (q) Object.assign(q, { x: v.x - 10, y: v.y - 46, oculto: false, sub: false, ponto: lug, caido: false, ang: 0, dir: 0 }); });
  }
  function enfeita() {
    tiraPecas(enf); enf = []; for (const [lug, v] of Object.entries(Z().forn)) { const n = v >= 2000 ? 4 : v >= 600 ? 2 : 0; if (!n || lug === 'base' || !PRACA[lug]) continue; const o = vaga(lug, 4); for (const [nome, x, y] of ENF.slice(0, n)) { const p = C.pecaNova(nome, o.x + x, o.y + y); if (p) { enf.push(p); M.coisas.push(p); } } }
  }
  function diaDosPontos() {
    for (const [lug, p] of Object.entries(Z().pontos)) { let sobra = 95 + Math.min(80, (Z().forn[lug] || 0) / 30); for (const e of p.grade.l.slice()) { const um = Math.max(1, Math.floor(precoAqui(lug, e.it) * 1.35)); if (!ITENS[e.it.id].val || ITENS[e.it.id].tipo === 'dinheiro') continue; let n = 0; while (n < e.it.q && um <= sobra) { n++; sobra -= um; p.gaveta += um; } e.it.q -= n; if (e.it.q <= 0) p.grade.l.splice(p.grade.l.indexOf(e), 1); } }
  }

  // ---------- as conversas ----------
  const LIM = () => (Z().total >= 1500 ? 3 : Z().total >= 350 ? 2 : 1);
  function monta(lug, tipo, volta) {
    const n = Z().l.length, k = [0, 1, 2].find(k => !Z().l.some(f => f.k === k)), preco = Math.round(CARGA[tipo].preco * 0.55) + 60;
    return { txt: 'Montar uma caravana sua (' + C.extenso(preco) + ' cunhas)', desc: 'Um bicho de carga, corda, odre e alguém para conduzir. Você enche e diz para onde. ' + (n ? 'Já tem ' + (n > 1 ? 'duas' : 'uma') + ' na estrada.' : ''), off: n >= LIM() || n >= MAX || eu.corpo.cunhas < preco, porque: n >= MAX ? 'Três já é muita estrada para um dono só.' : n >= LIM() ? 'Primeiro mostra que a que você tem vai e volta com lucro.' : 'Faltam cunhas.', f: () => {
      eu.corpo.cunhas -= preco; som.moeda(); som.missao(); const f = { id: ++Z().n, k, b: tipo, em: lug, casa: lug, est: 'parada', para: null, rota: null, s: 0, g: 0, traz: null, din: 0, grade: gradeDe(tipo), viagens: 0, ordem: null, conta: null, pago: preco }; Z().l.push(f); C.lembra(n ? 'Tenho mais uma caravana na estrada.' : 'Montei a minha primeira caravana. Um bicho, uma corda e a palavra de alguém.');
      abreFala(COND[k].nome, ['Então é você. ' + COND[k].oi[0], 'Eu espero ali fora, com o bicho. Traz a carga e a gente combina.'], volta); } };
  }
  function tiposDe(lug) { return lug === 'guilda' ? ['garapa', 'corcunda'] : [C.bichoDe(lug)].filter(Boolean); }
  const opcoes = (lug, volta) => (PRACA[lug] ? tiposDe(lug).slice(0, 1).map(tp => (tiposDe(lug).length > 1 ? { txt: 'Montar uma caravana sua', f: () => escolhas('Uma caravana sua', [...tiposDe(lug).map(x => ({ ...monta(lug, x, volta), txt: 'Com ' + (CARGA[x].ela ? 'uma ' : 'um ') + C.nomeBicho(x) + ' (' + C.extenso(Math.round(CARGA[x].preco * 0.55) + 60) + ' cunhas)', desc: CARGA[x].desc })), { txt: 'Voltar', f: volta }]) } : monta(lug, tp, volta))) : []);
  function contaDe(f) {
    const c = f.conta; if (!c) return null; if (c.perdeu) { const r = Z().restos.find(r => r.id === c.r); return ['Pegaram a gente. Eu saí andando, e agradeço por isso.', r ? 'A carga ficou ' + C.rumo({ x: c.x, y: c.y }) + ' daqui. Nem tudo eles conseguiram levar. Risquei no seu mapa.' : 'Não sobrou nada lá. Já olhei.']; }
    const v = Object.entries(c.feito).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([id, n]) => n + ' de ' + miudo(id));
    return [(v.length ? 'Vendi ' + lista(v) + ', ' + noP(c.lug) + '. Deu ' + cunhas(c.ganho) + '.' : 'Não venderam quase nada ' + noP(c.lug) + '.') + (c.sobrou ? ' O que sobrou voltou comigo.' : ''), ...(c.pedido ? ['Eles estavam atrás de ' + miudo(c.pedido) + ' fazia dias. Pagaram bem, e sorrindo.'] : c.n ? ['Trouxe ' + c.n + ' de ' + miudo(c.id) + ', como você pediu.'] : []), ...(f.susto ? ['Tentaram nos pegar no caminho. Não conseguiram.'] : [])];
  }
  function fala(c) {
    if (c === rival) return falaRival(); if (c.daCar === 'ponto') return falaPonto(c); const f = Z().l.find(f => f.k === c.daCar); if (!f) return abreFala(c.nome, ['...']); const p = P[f.k], quem = p.c;
    if (c !== quem) return abreFala(c.nome, ['Eu olho para os lados. Quem fala é ' + (COND[f.k].ela ? 'ela' : 'ele') + '.']);
    if (f.est === 'vai') return abreFala(c.nome, ['Rumo a ' + nomeP(f.para) + '. ' + (f.g ? 'Com a escolta, eu até assobio.' : 'Sem escolta. Então eu não assobio.')]);
    if (f.est === 'volta' || f.est === 'troca') { const l = contaDe(f); return abreFala(c.nome, l || ['Voltando.'], f.din > 0 ? () => escolhas(c.nome, [{ txt: 'Receber agora (' + cunhas(f.din) + ')', f: () => recebe(f) }, { txt: 'Deixar com ' + (COND[f.k].ela ? 'ela' : 'ele') + ' até chegar', f: () => {} }]) : null); }
    const l = f.conta && !f.conta.contou ? contaDe(f) : [f.deve ? 'A viagem não pagou a comida. Fica devendo ' + cunhas(f.deve) + '.' : f.semNada ? 'Os baús não tinham nada do que você mandou levar. Fiquei esperando.' : COND[f.k].oi[G.dia % 3]]; if (f.conta) { f.conta.contou = 1; } f.susto = 0; abreFala(c.nome, l, () => menu(f));
  }
  const recebe = f => { eu.corpo.cunhas += f.din; f.din = 0; som.moeda(); };
  function menu(f) {
    const q = COND[f.k], volta = () => menu(f), tem = f.grade.l.length > 0, base = f.em === 'base';
    escolhas(q.nome, [
      f.din > 0 && { txt: 'Receber (' + cunhas(f.din) + ')', f: () => { recebe(f); menu(f); } },
      f.deve > 0 && { txt: 'Pagar o que falta (' + cunhas(f.deve) + ')', off: eu.corpo.cunhas < f.deve, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= f.deve; f.deve = 0; som.moeda(); menu(f); } },
      { txt: 'Arrumar a carga', info: tem ? 'tem coisa em cima' : 'vazia', f: () => C.abreBau('A carga ' + (q.ela ? 'da ' : 'do ') + q.nome.split(' ')[0].replace('Seu', 'Seu Bitu'), f.grade) },
      { txt: 'Mandar viajar', info: f.ordem && f.ordem.on ? 'ordem fixa' : '', off: !!f.deve || !tem && !base, porque: f.deve ? 'Primeiro acerta o que falta.' : 'Vazia? Põe alguma coisa em cima do bicho.', f: () => viagem(f) },
      { txt: 'O que andam pedindo por aí?', f: () => { const l = Object.keys(PRACA).filter(conhece).map(k => [k, pedidoDe(k)]).filter(([, p]) => p && p.aberto).sort((a, b) => dist(LUGAR[PRACA[a[0]].em], eu) - dist(LUGAR[PRACA[b[0]].em], eu)).slice(0, 4); abreFala(q.nome, l.length ? l.map(([k, p]) => DONO[k] + ', ' + noP(k) + ', anda atrás de ' + miudo(p.id) + '. Quem chegar primeiro ganha mais.') : ['Está todo mundo servido. Por enquanto.'], volta); } },
      ponto(f, volta),
      { txt: 'Desfazer a caravana', info: 'metade do que custou', f: () => escolhas('Desfazer?', [{ txt: 'Não, deixa como está', f: volta }, { txt: 'Desfazer', f: () => { for (const e of f.grade.l) C.largaIt(e.it, P[f.k].c.x, P[f.k].c.y + 40); recebe(f); eu.corpo.cunhas += Math.round((f.pago || 200) / 2); Z().l.splice(Z().l.indexOf(f), 1); some(P[f.k]); som.moeda(); aviso(q.nome.split(' ')[0] + ' tira o chapéu e leva o bicho pela corda.', 3); } }]) }, tchau].filter(Boolean));
  }
  function viagem(f) {
    const volta = () => viagem(f), G1 = C.escolta(), D = destinos(f), d = D.find(d => d.lug === f.escolheu), q = COND[f.k];
    escolhas('A viagem', [
      { txt: d ? 'Destino: ' + nomeP(d.lug) : 'Escolher o destino', info: d ? tempo(d.r.L) + ', ' + perigo(f, d.r) : D.length ? '' : 'nenhum caminho', off: !D.length, porque: 'Só vou por estrada que você conhece: andando, ou no mapa.', f: () => escolhas('Para onde?', [...D.slice(0, 12).map(d => { const p = d.lug !== 'base' && pedidoDe(d.lug); return { txt: nomeP(d.lug), info: tempo(d.r.L) + ', ' + perigo(f, d.r), desc: d.lug === 'base' ? 'Leva a carga para os seus baús, e passa a sair de lá.' : p && p.aberto ? 'Dizem que falta ' + miudo(p.id) + ' lá.' : '', f: () => { f.escolheu = d.lug; f.traz = null; viagem(f); } }; }), { txt: 'Voltar', f: volta }]) },
      d && d.lug !== 'base' && { txt: f.traz ? 'Trazer de volta: ' + miudo(f.traz) : 'Trazer de volta: só as cunhas', f: () => traz(f, d.lug, volta) },
      { txt: ['Sem escolta', 'Uma escolta', 'Duas escoltas'][f.g], info: f.g < 2 ? 'mais uma, ' + G1 + ' cunhas' : 'é o que dá', off: f.g >= 2 || eu.corpo.cunhas < G1, porque: f.g >= 2 ? 'Mais que isso e a escolta come a carga.' : 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= G1; som.moeda(); f.g++; const p = P[f.k]; if (p.visivel) { const g = p.g[f.g - 1], a = lugar(f, f.g + 1); Object.assign(g, { x: a.x, y: a.y, oculto: false, caido: false, vida: 1, sub: false, posto: { ...a, ang: 0 } }); } viagem(f); } },
      d && d.lug !== 'base' && f.em === 'base' && { txt: f.ordem && f.ordem.on ? 'Ordem fixa: ligada' : 'Fazer disso uma ordem fixa', desc: 'Repete esta viagem sempre, tirando dos baús daqui o mesmo que está em cima do bicho agora, até você mandar parar ou acabar.', off: !(f.ordem && f.ordem.on) && !f.grade.l.length, porque: 'Carrega o bicho uma vez, para saber o que levar.', f: () => { if (f.ordem && f.ordem.on) f.ordem.on = false; else { const l = {}; for (const e of f.grade.l) l[e.it.id] = (l[e.it.id] || 0) + e.it.q; f.ordem = { on: true, leva: l, para: d.lug }; } som.menu(); viagem(f); } },
      d && { txt: 'Pode ir', info: 'a viagem custa umas ' + paga(f, d.r.L * (d.lug === 'base' ? 1 : 2)) + ' cunhas', off: !f.grade.l.length && d.lug !== 'base', porque: 'O bicho está vazio.', f: () => { if (d.lug === 'base') { f.casa = 'base'; } f.conta = null; f.escolheu = null; parte(f, d); if (f.ordem && f.ordem.on) f.ordem.para = d.lug; abreFala(q.nome, [f.g ? 'Com escolta. Assim eu gosto.' : 'Então é o bicho, eu e Deus.', 'Se quiser vir junto, é só andar do lado.']); } },
      { txt: 'Voltar', f: () => menu(f) }].filter(Boolean));
  }
  function traz(f, lug, volta) {
    const l = [...new Set(PRACA[lug].lojas.flatMap(j => (LOJAS[j] ? LOJAS[j].vende.filter(id => ITENS[id].max && !ITENS[id].ilegal && fatorDe(j, id) <= 1.25).map(id => id) : [])))].slice(0, 11);
    escolhas('O que trazer?', [{ txt: 'Só as cunhas', f: () => { f.traz = null; volta(); } }, ...l.map(id => ({ txt: ITENS[id].nome, info: 'umas ' + Math.max(1, Math.ceil(ITENS[id].val * Math.min(...PRACA[lug].lojas.filter(j => LOJAS[j].vende.includes(id)).map(j => fatorDe(j, id))) * 0.95)) + ' cunhas cada', f: () => { f.traz = id; volta(); } }))]);
  }
  function ponto(f, volta) {
    const lug = f.em; if (lug === 'base' || Z().pontos[lug] || (Z().foi[lug] || 0) < 250 && (Z().forn[lug] || 0) < 250) return null; const n = Object.keys(Z().pontos).length, preco = 320 + n * 180;
    return { txt: 'Abrir uma banca sua aqui (' + preco + ' cunhas)', desc: 'O que a caravana não vender fica nela, e alguém vende aos poucos, por um preço melhor.', off: n >= 3 || eu.corpo.cunhas < preco, porque: n >= 3 ? 'Três bancas já é mais do que dá para vigiar.' : 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= preco; som.moeda(); som.missao(); Z().pontos[lug] = { grade: novaGrade(8, 6), gaveta: 0 }; C.carregaDaBase('banca').then(poePontos); C.lembra('Abri uma banca ' + noP(lug) + '. Quem diria.'); abreFala(COND[f.k].nome, ['Quatro paus, um pano e um banco. Já é comércio.'], volta); } };
  }
  function falaPonto(c) { const p = Z().pontos[c.ponto]; if (!p) return; abreFala(c.nome, [p.grade.l.length ? 'Hoje já veio gente olhar. Olhar não paga, mas volta.' : 'Estou aqui, a banca está aqui. Falta o que vender.'], () => escolhas('A sua banca', [p.gaveta > 0 && { txt: 'Receber (' + cunhas(p.gaveta) + ')', f: () => { eu.corpo.cunhas += p.gaveta; p.gaveta = 0; som.moeda(); } }, { txt: 'Arrumar o que está à venda', f: () => C.abreBau('A sua banca', p.grade) }, tchau].filter(Boolean))); }

  // ---------- o concorrente ----------
  function falaRival() {
    const r = Z().rival, volta = () => falaRival(), n = 600 + Math.round(Math.min(900, Z().total * 0.15));
    if (r.st === 2) return abreFala(rival.nome, ['Sócio! Olha como a estrada ficou calma. Coincidência, não é?']);
    if (r.st === 3) return abreFala(rival.nome, ['Agora eu durmo até tarde. Você devia tentar.']);
    abreFala(rival.nome, r.falou ? ['E aí, estrada boa? Ouvi dizer que anda perigosa. Uma pena.'] : ['Então é você que anda vendendo onde eu vendo.', 'Eu baixo o meu preço, você não aguenta, e um dia desses alguém para a sua gente na estrada. Não que eu saiba de alguma coisa.', 'Ou a gente conversa.'], () => { r.falou = 1; escolhas(rival.nome, [
      { txt: 'Dividir as estradas (' + C.extenso(180) + ' cunhas)', desc: 'Ele fica no canto dele. Os preços voltam, e a estrada acalma.', off: eu.corpo.cunhas < 180, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 180; som.moeda(); r.st = 2; r.dia = G.dia; abreFala(rival.nome, ['Está vendo? Negócio é isso. Ninguém gosta de ninguém, e todo mundo come.']); } },
      { txt: 'Comprar o negócio dele (' + n + ' cunhas)', desc: 'Ele sai, e o que ele vendia passa a ser seu.', off: eu.corpo.cunhas < n, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= n; som.moeda(); r.st = 3; r.dia = G.dia; for (const k of ['guilda', 'pontofinal', 'vila']) Z().forn[k] = (Z().forn[k] || 0) + 300; enfeita(); C.lembra('Comprei o negócio do Balbino Meia-Conta. Ele contou as cunhas duas vezes.'); abreFala(rival.nome, ['Trinta anos de estrada. Cabe tudo num saco.', 'Cuida bem. Ou não cuida. Agora é seu.']); } },
      { txt: 'Vou vender mais barato que você', desc: 'Ele tem dinheiro para umas poucas viagens ruins. Você também precisa ter.', f: () => abreFala(rival.nome, ['Então vamos ver quem cansa primeiro.']) }, { txt: 'Ir embora', f: () => {} }]); });
  }
  function poeRival() { const r = Z().rival, on = (r.st === 1 || r.st === 2 || r.st === 3 && G.dia - r.dia < 6); if (on && rival.oculto) { const v = vaga('guilda', 4); Object.assign(rival, { x: v.x + 30, y: v.y + 60, oculto: false, sub: false, caido: false, ang: 0, dir: 0 }); } else if (!on && !rival.oculto && !C.naTela(rival)) rival.oculto = true; }

  // ---------- o tempo ----------
  // os cantos das praças são achados com calma, um de cada vez, para o menu de destino abrir na hora
  let calma = 3; const falta = Object.keys(PRACA);
  function passo(dt) { if (!Z()) return; if (falta.length && (calma -= dt) < 0) { calma = 0.7; vaga(falta.pop()); } for (const f of Z().l) passoFicha(f, dt); for (const v of VEND) if (!v.oculto && dist(v, eu) < 1800) { C.anda(v, 0, 0, dt); } if (!rival.oculto && dist(rival, eu) < 1800) C.anda(rival, 0, 0, dt); }
  function pula(min) { const fim = t(); if (Z()) for (const f of Z().l) { const p = P[f.k]; if (p.visivel && f.est !== 'parada') some(p); f.briga = 0; for (let m = 0; m < min; m += 10) { const a = fim - min + m; avanca(f, segundos(Math.min(fim, a + 10)) - segundos(a), a, false); } } }
  function dia() {
    diaDosPontos(); const z = Z(); if (!z.rival.st && z.total >= 700) { z.rival = { st: 1, f: 5, dia: G.dia, falou: 0 }; } poeRival();
    if (z.restos.some(r => r.ate < G.dia)) { z.restos = z.restos.filter(r => r.ate >= G.dia || dist(r, eu) < 1500); poeRestos(); }
  }
  const interativos = () => [], rotulo = c => (c.usa === 'restoC' ? 'Revirar o que sobrou da sua carga' : null);
  function usa(c) { if (c.usa !== 'restoC') return false; const r = c.resto; if (!r.grade.l.length) { Z().restos.splice(Z().restos.indexOf(r), 1); poeRestos(); aviso('Só tábua quebrada.', 2); return true; } C.abreBau('O que sobrou da carga', r.grade); return true; }
  // ---------- o que os outros comentam ----------
  function boato() {
    const l = []; for (const f of Z().l) if (f.est === 'perdida') l.push('Passou um homem a pé, sem bicho, pela estrada. Disse que trabalhava para você.'); for (const n of Z().novas) l.push(n.k > 1000 ? DONO[n.lug] + ' mandou pendurar lampião. Diz que é por causa da sua caravana. Quem viu ' + noP(n.lug) + ' antes não acredita.' : 'Chega mercadoria toda semana ' + noP(n.lug) + '. Tem gente voltando a morar lá.');
    const r = Z().rival; if (r.st === 1) l.push('O Balbino Meia-Conta anda pagando bebida para gente que ninguém convida.', 'Tem um tal de Balbino, na Guilda, que não gosta de dividir estrada.'); if (r.st === 4) l.push('O Balbino Meia-Conta vendeu até a balança. Foi embora a pé.');
    return l.length ? l[R() * l.length | 0] : null;
  }
  // a loja comenta o que falta; e o que você mesmo vende também abastece a cidade
  function naLoja(quem) { const lug = LUGAR_DA_LOJA[quem], p = PRACA[lug] && pedidoDe(lug); if (!p || !p.aberto) return null; const k = lug + p.s; return { id: p.id, mul: 1.35, diz: Z().ouviu !== k ? (Z().ouviu = k, '"Se aparecer ' + miudo(p.id) + ', eu pago bem."') : null }; }
  const vendi = (quem, v, id) => { const lug = LUGAR_DA_LOJA[quem]; if (!PRACA[lug] || !Z()) return; forneceu(lug, v); const p = pedidoDe(lug); if (p && p.id === id && p.aberto && (Z().dei = (Z().deiK === lug + p.s ? Z().dei : 0) + 1, Z().deiK = lug + p.s, Z().dei >= 8)) Z().feito[lug] = p.s; };
  const mapa = () => (Z() ? [...Z().l.filter(f => f.conta && f.conta.perdeu && f.conta.contou && Z().restos.some(r => r.id === f.conta.r)).map(f => ({ x: f.conta.x, y: f.conta.y, nome: 'O que sobrou da carga' })), ...Z().l.filter(f => f.est === 'parada').map(f => ({ ...ondeEsta(f), nome: COND[f.k].nome }))] : []);
  function luzes(l) { if (C.escuro()) for (const p of P) if (p.visivel) l.push({ x: p.c.x + 14, y: p.c.y - 56, h: 56, r: 200, cor: [255, 200, 120] }); }

  // ---------- save ----------
  const serF = f => ({ ...f, grade: serGrade(f.grade), briga: 0, rota: f.rota && (f.est === 'vai' || f.est === 'volta' || f.est === 'troca') ? { pts: f.rota.pts, L: Math.round(f.rota.L), risco: Math.round(f.rota.risco) } : null });
  const dados = () => (Z() ? { ...Z(), l: Z().l.map(serF), restos: Z().restos.map(r => ({ ...r, grade: serGrade(r.grade) })), pontos: Object.fromEntries(Object.entries(Z().pontos).map(([k, p]) => [k, { ...p, grade: serGrade(p.grade) }])) } : null);
  function comeca(d) {
    const s = d ? JSON.parse(JSON.stringify(d)) : {}; for (const p of P) some(p);
    G.com = { total: 0, forn: {}, foi: {}, feito: {}, novas: [], n: 0, ouviu: '', ...s, l: (s.l || []).map(f => ({ ...f, grade: desGrade(f.grade) })), restos: (s.restos || []).map(r => ({ ...r, grade: desGrade(r.grade) })), pontos: Object.fromEntries(Object.entries(s.pontos || {}).map(([k, p]) => [k, { ...p, grade: desGrade(p.grade) }])), rival: s.rival || { st: 0 } };
    rival.oculto = true; poeRestos(); enfeita(); poePontos(); if (Object.keys(Z().pontos).length) C.carregaDaBase('banca').then(poePontos); poeRival();
  }
  // o pátio da base: quem está encostado ali, ou como chamar
  function patio() { const l = Z().l.filter(f => f.em === 'base' && f.est === 'parada'); if (!l.length) return aviso(Z().l.length ? 'Vazio. ' + COND[Z().l[0].k].nome.split(' ')[0] + ' ainda não encostou aqui: mande vir, no menu da viagem.' : 'Tábua nova, trave nova. Falta uma caravana: a Odete, na Guilda, arruma.', 3.4); if (l.length === 1) return fala(P[l[0].k].c); escolhas('O pátio', [...l.map(f => ({ txt: 'Falar com ' + COND[f.k].nome, f: () => fala(P[f.k].c) })), tchau]); }
  return { P, rival, VEND, COND, ficha, destinos, vaga, vende, compra, parte, avanca, perde, passo, pula, dia, fala, menu, viagem, opcoes, guardas, dados, comeca, patio, interativos, rotulo, usa, boato, naLoja, vendi, mapa, luzes, pedidoDe, enfeita, poePontos, ondeEsta, monta, ataca, chance, nomeP, pecasP: () => pecasP, enf: () => enf, pecasR: () => pecasR };
}
