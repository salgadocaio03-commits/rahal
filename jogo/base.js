// Rahal: a base, um lugar seu no deserto. Plano em docs/design/2026-12-23-base.md.
// Estado em G.base = { b, catou }: b é a base (null até fincar a estaca) e catou guarda o dia em que cada pedra ou barreiro foi mexido.
// Nada aqui avisa ou tranca: o martelo está à venda, e quem quiser finca a estaca.
// Desenhos em arte/nitido/base/ (fazer_base.py), no dobro da resolução, carregados só quando fazem falta.
// PEÇA NOVA: uma linha em PECAS, o desenho em fazer_base.py e, se ela faz alguma coisa, um caso em rotulo() e em usa().
import { ITENS, ICONE, conta, tira, guarda, novaGrade, novoItem, precoIt } from './itens.js?v=95';
import { E, A, AP, tecla as tecDe, letra } from './entrada.js?v=95';
import { LUGAR, RUAS, TRILHAS, ROTAS, OASIS, MURALHA, MW, MH } from './mundo.js?v=95';
import { LAGO, PARADAS, COMBOIO, pertoDaEstrada } from './terras.js?v=95';

import { regiaoEm } from './regioes.js?v=95';
import { PECAS_NOVAS, NOMES_NOVOS, GENTE_NOVA, PLANTAS, RECEITAS_B, pronta as prontaP, criaProducao } from './producao.js?v=95';
import { onde } from './guia.js?v=95';

const V = '?v=95', PASTA = 'arte/nitido/base/';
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
  casa: { nome: 'Casa de barro', aba: 1, custo: { barro: 30, pedra: 12, madeira: 4, lenha: 8 }, h: 10, cx: [-205, -86, 410, 148], obra: 'obra_g', como: 'casa_barro',
    desc: 'Parede grossa, cama e um baú que tranca. A primeira é sua; outra dá teto para mais gente trabalhar aqui.' },
  talha: { nome: 'Talha', aba: 1, custo: { barro: 8, pedra: 2 }, h: 1, cx: [-34, -22, 68, 34], obra: 'obra_p', desc: 'Guarda água fresca. Encha com o cantil, ou deixe por conta do poço.' },
  cerca: { nome: 'Cerca', aba: 1, custo: { lenha: 3 }, h: 1, linha: 180, cx: [-88, -8, 176, 14], lado: { cx: [-7, -46, 14, 88], linha: 80 }, obra: 'obra_p', desc: 'Um trecho. Não segura gente, mas atrasa bicho.' },
  bancada: { nome: 'Bancada', aba: 2, custo: { madeira: 2, chapa: 1, ferro: 2, sucata: 6 }, h: 3, cx: [-76, -36, 152, 50], lado: { cx: [-28, -62, 58, 98] }, obra: 'obra_p', desc: 'Pedra de afiar, morsa e agulha grossa. Arma cega e roupa rasgada têm conserto.' },
  forno: { nome: 'Forno de barro', aba: 2, custo: { barro: 16, pedra: 12 }, h: 4, cx: [-74, -40, 152, 74], lado: { cx: [-66, -48, 138, 88] }, obra: 'obra_p', desc: 'Ferro e lenha viram aço. Também assa tudo de uma vez.' },
  poco: { nome: 'Poço', aba: 2, custo: { pedra: 24, madeira: 2, cunhas: 150 }, h: 8, cx: [-64, -38, 128, 68], obra: 'obra_p', desc: 'Água sem fim, se tiver água embaixo. As cunhas são do poceiro. Barro rachado por perto é bom sinal.' },
  horta: { nome: 'Horta', aba: 4, custo: { barro: 10, lenha: 2 }, h: 3, cx: [-132, -44, 264, 70], lado: { cx: [-56, -72, 112, 134] }, obra: 'obra_p', desc: 'Dá legume de três em três dias, se não faltar água. Com semente, dá algodão, casca-amarga ou cacto.' },
  curtume: { nome: 'Curtume', aba: 4, custo: { madeira: 1, lenha: 6, sal: 4 }, h: 2, cx: [-108, -14, 238, 36], lado: { cx: [-44, -60, 60, 120] }, obra: 'obra_p', desc: 'Couro cru e sal, dois dias esticado: couro bom. O cheiro vai longe.' },
  salga: { nome: 'Salga', aba: 4, custo: { lenha: 4, sal: 6 }, h: 2, cx: [-78, -16, 156, 34], lado: { cx: [-38, -50, 60, 88] }, obra: 'obra_p', desc: 'Carne crua e sal, um dia no varal: carne seca, que não estraga. O cheiro vai longe.' },
  muro: { nome: 'Muro', aba: 3, custo: { barro: 6, pedra: 3 }, h: 1, linha: 240, cx: [-129, -14, 258, 28], lado: { cx: [-22, -78, 44, 138], img: 'muro_lado', linha: 120 }, obra: 'obra_p', como: 'muro_barro', desc: 'Um trecho. Segura bandido, bicho e areia.' },
  portao: { nome: 'Portão', aba: 3, custo: { madeira: 4, chapa: 2, barro: 8 }, h: 3, linha: 300, cx: [-150, -20, 300, 40], aberto: [[-150, -20, 61, 40], [14, -20, 136, 40]], obra: 'obra_g', desc: 'Abre para você, fecha para os outros.' },
  torre: { nome: 'Torre de vigia', aba: 3, custo: { madeira: 4, lenha: 10, lona: 1 }, h: 5, cx: [-72, -40, 144, 66], obra: 'obra_p', desc: 'Lá de cima se vê longe. Com um vigia, ninguém chega de surpresa.' },
  gaiola: { nome: 'Gaiola', aba: 3, custo: { madeira: 3, ferro: 3, chapa: 1 }, h: 4, max: 3, cx: [-74, -50, 148, 62], obra: 'obra_p', desc: 'Barra grossa e um cadeado. Quem fica dentro come dos seus baús e bebe da talha ou do poço.' },
  banca: { nome: 'Banca', aba: 3, custo: { madeira: 2, lona: 1, lenha: 4 }, h: 2, cx: [-112, -34, 224, 58], lado: { cx: [-50, -58, 100, 110] }, obra: 'obra_p', desc: 'Põe à venda o que sobra. Precisa de alguém atrás do balcão, e perto da estrada vende mais.' },
  lampiao: { nome: 'Lampião de poste', aba: 3, custo: { madeira: 1, lampiao: 1 }, h: 1, raio: 11, pe: [34, 22], obra: 'obra_p', como: 'lampiao', desc: 'Luz a noite toda.' },
  ...PECAS_NOVAS,
};
const ABAS = ['Acampamento', 'Casa', 'Oficina', 'Posto', 'Lavoura'];
// quem trabalha na base: a diária, a folha de desenho e o que diz
const GENTE = {
  cavador: { nome: 'Dito', ofi: 'cavador', arte: 'carregador', paga: 7, oque: 'Cava barro, junta pedra e adianta obra.', diz: ['Barro bom, esse. Quem morou aqui antes sabia.', 'Obra parada me dá coceira.', 'Cavei fundo e achei uma colher. Só a colher.'] },
  horta: { nome: 'Rosa', ofi: 'hortelã', arte: 'carregadora', paga: 7, oque: 'Cuida da horta, que rende mais, e enche a talha.', diz: ['Planta não mente. Se tem sede, deita.', 'Minha avó plantava em lata de óleo. Isto aqui é luxo.'] },
  banca: { nome: 'Amaro', ofi: 'vendedor', arte: 'caravaneiro', paga: 8, oque: 'Fica na banca e vende o que você deixar.', diz: ['Freguês com sede compra qualquer coisa.', 'Preço é conversa. Eu gosto de conversa.'] },
  vigia: { nome: 'Celso Olho-Fino', ofi: 'vigia', arte: 'escolta', paga: 14, oque: 'Vigia, avisa e briga.', diz: ['De noite o deserto respira. A gente aprende a ouvir quando prende o ar.', 'Vi poeira a oeste. Vento, dessa vez.'] },
  ...GENTE_NOVA,
};
const MEXE = 'Mudar ou desmontar';
// um item, muitos itens
const NOME = { lenha: ['lenha', 'lenhas'], trapos: ['trapo', 'trapos'], lona: ['lona', 'lonas'], pedra: ['pedra', 'pedras'], barro: ['barro', 'barros'], sucata: ['sucata', 'sucatas'], madeira: ['madeira', 'madeiras'], chapa: ['chapa de navio', 'chapas de navio'], ferro: ['ferro', 'ferros'], cunhas: ['cunha', 'cunhas'], sal: ['sal', 'sais'], lampiao: ['lampião', 'lampiões'], ...NOMES_NOVOS };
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
  const estado = p => (p.t === 'portao' ? (p.aberto ? 'portao' : 'portao_f') : p.t === 'horta' ? (prontaP(p) ? 'horta' + (p.planta ? '_' + p.planta : '') : 'horta_v') : p.t === 'tamareira' && (p.cresce || 0) < 12 ? 'tamareira_v' : ['salga', 'curtume'].includes(p.t) && !p.n ? p.t + '_v' : p.t === 'muro' && (p.x / MALHA & 7) > 3 && p.g % 2 === 0 ? 'muro_b' : p.t);
  const giros = t => (PECAS[t].lado ? 4 : 2);
  const desenhoDe = (t, g, n = t === 'portao' ? 'portao_f' : t) => { const L = PECAS[t].lado, lado = !!L && g % 2 === 1, esp = L ? g > 1 : g === 1; return [lado ? L.img || n + '_l' : n, esp]; };
  const imagem = (t, g) => { const [n0, e] = desenhoDe(t, g), n = n0 === 'gaiola' ? 'gaiola_f' : n0; return IMGS[n + (e ? '*' : '')]; };
  const deQue = p => (p.obra > 0 ? [PECAS[p.t].obra || 'obra_p', false] : desenhoDe(p.t, p.g, estado(p)));
  const caixaDe = (t, g) => { const P = PECAS[t], [, e] = desenhoDe(t, g), q = P.lado && g % 2 === 1 ? P.lado.cx : P.cx; return q && (e ? [-q[0] - q[2], q[1], q[2], q[3]] : q); };
  const caixasDe = p => { const P = PECAS[p.t]; if (p.t !== 'portao' || !p.aberto) return [caixaDe(p.t, p.g)]; return P.aberto.map(q => (p.g === 1 ? [-q[0] - q[2], q[1], q[2], q[3]] : q)); };
  function pisada(t, g, x, y) { const q = caixaDe(t, g), [w, h] = PECAS[t].pe || []; return q ? [x + q[0], y + q[1], q[2], q[3]] : [x - w / 2, y - h * 0.6, w, h]; }

  // ---------- as peças no mundo ----------
  function some(c) { const i = M.coisas.indexOf(c); if (i >= 0) M.coisas.splice(i, 1); const f = M.fogos.indexOf(c); if (f >= 0) M.fogos.splice(f, 1); }
  function monta() {   // refaz todas as peças da base a partir do estado
    const n = ++montou, limpa = () => { for (const c of coisas) some(c); coisas = []; };   // as de antes só saem quando os desenhos novos chegam: a base não pisca
    if (!B()) { limpa(); return Promise.resolve(); }
    const nomes = new Set(B().pecas.map(p => deQue(p)[0])); if (nomes.has('gaiola')) { nomes.add('gaiola_f'); nomes.add('gaiola_a'); }
    return Promise.all([...nomes].map(carrega)).then(() => { if (n !== montou || !B()) return; limpa(); for (const p of B().pecas) poe(p); limpaChao(); });
  }
  const feitas = t => (B() ? B().pecas.filter(p => p.t === t && !p.obra) : []), tem1 = t => feitas(t)[0], minhaCasa = () => tem1('casa');
  const MUDAS = ['cerca', 'muro', 'torre', 'lampiao'];   // peças em que não há o que apertar
  function poe(p) {
    const P = PECAS[p.t], [nome, e] = deQue(p), im = IMGS[nome + (e ? '*' : '')]; if (!im) return;
    const c = { tipo: 'peca', nome: p.obra > 0 ? 'obra' : P.como || 'base_' + p.t, x: p.x, y: p.y, img: im, ox: im.ox, oy: im.oy, base: p, usa: 'base', alcance: 105 }, q = caixaDe(p.t, p.g);
    if (p.obra > 0) { c.raio = 0; c.alcance = 90 + (q ? q[2] / 4 : 0); } else if (q) { c.caixas = caixasDe(p); c.raio = Math.min(q[2], q[3]) / 2; c.alcance = Math.max(q[2] / 2, q[3] / 2) + 62; } else c.raio = P.raio;
    if (!p.obra && (MUDAS.includes(p.t) || p.t === 'casa')) c.usa = null;
    if (!p.obra && p.t === 'casa') { const pt = { tipo: 'ponto', x: p.x + (e ? 80 : -80), y: p.y + 78, base: p, usa: 'base', alcance: 105 }; M.coisas.push(pt); coisas.push(pt); if (p === minhaCasa()) C.CASAS.find(k => k.id === 'base').porta = { x: pt.x, y: pt.y }; }
    if (p.t === 'gaiola' && !p.obra) { const f = IMGS[(p.aberta ? 'gaiola_a' : 'gaiola_f') + (e ? '*' : '')]; if (f) { const h = { tipo: 'peca', nome: 'gaiola_frente', x: p.x, y: p.y, ordem: p.y + 1, img: f, ox: f.ox, oy: f.oy, base: p, raio: 0, semSombra: true }; M.coisas.push(h); coisas.push(h); } }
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
    for (const p of b.pecas) { if (p === ignora) continue; const [a, c, pw, ph] = pisada(p.t, p.g, p.x, p.y), linha = PECAS[t].linha && PECAS[p.t].linha, f = linha ? -20 : 8; if (linha && Math.hypot(p.x - x, p.y - y) < 40) return 'já tem um trecho aí'; if (a < px + w + f && a + pw > px - f && c < py + h + f && c + ph > py - f) return 'encosta em outra peça'; }
    if (barrado(px, py, w, h)) return 'tem coisa no caminho';
    if (t === 'poco' && !aguaEmbaixo(x, y)) return 'aqui embaixo está seco';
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
  const tenho = id => id === 'cunhas' ? eu.corpo.cunhas : grades().reduce((s, g) => s + conta(g, id), 0);
  // v67: quem sabe de construção gasta menos (as cunhas do poceiro não mudam)
  const custoDe = P => (C.sabe('constroi', 2) ? Object.fromEntries(Object.entries(P.custo).map(([id, n]) => [id, id === 'cunhas' ? n : Math.max(1, Math.round(n * 0.8))])) : P.custo);
  const falta = custo => Object.entries(custo).filter(([id, n]) => tenho(id) < n).map(([id, n]) => [id, n - tenho(id)]);
  function gasta(custo) { for (const [id, n] of Object.entries(custo)) { let q = n; if (id === 'cunhas') { eu.corpo.cunhas -= n; som.moeda(); continue; } for (const g of grades()) { const k = Math.min(q, conta(g, id)); if (k) { tira(g, id, k); q -= k; } } } }
  const diz = (id, n) => n + ' ' + (NOME[id] ? NOME[id][n > 1 ? 1 : 0] : ITENS[id].nome.toLowerCase());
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
    const f = falta(custoDe(PECAS.marco));
    if (f.length) { som.nao(); aviso('Uma estaca pede um pouco de lenha e um trapo para a bandeira.', 3); return; }
    carrega('marco'); carrega('obra_p');
    pega('marco', { estaca: true, troca });
  }

  // ---------- encaixar ----------
  function pega(t, ex = {}) {
    for (const n of new Set([0, 1].map(g => desenhoDe(t, g)[0]))) carrega(n); if (t === 'gaiola') carrega('gaiola_f');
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
      if (falta(custoDe(P)).length) { G.monta = null; dica(false); som.nao(); return; }
      gasta(custoDe(P)); G.monta = null; dica(false); S().b = { x, y, dia: G.dia, pecas: [{ t: 'marco', g: 0, x, y, obra: 0 }] }; Object.assign(S(), { dia: G.dia, perigo: { ult: G.dia }, imposto: null, recados: [] }); limpaGente();
      monta(); som.picareta('ferro'); poeira(x, y, 14); C.vibra(); C.descobre(x, y);
      C.lembra(m.troca ? 'Larguei o lugar antigo e finquei a estaca em outro canto.' : 'Finquei uma estaca na areia. Pela primeira vez, um pedaço de chão é meu.');
      aviso('A estaca entra fundo. Este pedaço de chão é seu. ' + (E.usaPad ? 'Segure ' : '') + tecDe('B', 'Select') + ' para construir.', 5); return;
    }
    if (m.move) { Object.assign(m.move, { x, y, g: m.g }); G.monta = null; dica(false); monta(); som.cata(); poeira(x, y, 10); return; }
    if (falta(custoDe(P)).length) { larga(true); som.nao(); return; }
    gasta(custoDe(P)); G.monta = null; dica(false);
    B().pecas.push({ t: m.t, g: m.g, x, y, obra: P.h, ...({ bau: { grade: novaGrade(8, 6) }, casa: { grade: novaGrade(12, 8) }, banca: { grade: novaGrade(8, 5) } }[m.t] || {}) });
    monta(); som.cata(); poeira(x, y, 10); C.vibra();
    const L = P.lado && m.g % 2 ? P.lado.linha : P.linha;   // cerca e muro: já oferece o trecho seguinte, na mesma direção
    if (P.linha && !falta(custoDe(P)).length) { const f = m.vai || 1; pega(m.t, { g: m.g, x: x + (P.lado && m.g % 2 ? 0 : L * f), y: y + (P.lado && m.g % 2 ? L * f : 0) }); }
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
  #base .onde { margin-top: 10px; font-size: 17px; line-height: 1.3; } #base .onde p { margin: 0 0 7px; color: #dcc9a4; } #base h3 { margin: 12px 0 6px; font: 700 19px Cinzel, serif; color: #f4c65a; } #base .guia > div { display: flex; gap: 10px; align-items: flex-start; margin-bottom: 7px; } #base .guia img { width: 32px; height: 32px; object-fit: contain; image-rendering: pixelated; } #base .guia p { margin: 0; flex: 1; font-size: 17px; line-height: 1.3; }
  #base ol, #base ul { margin: 0; padding-left: 24px; font-size: 17px; line-height: 1.35; } #base li { margin-bottom: 4px; } #base.guiando .det { max-height: 60vh; overflow-y: auto; padding-right: 8px; } #base.guiando .pecas { max-height: 60vh; } #base.guiando .cx { min-height: min(700px, 86vh); } #base.guiando .meio { flex: 1; } #base.guiando .p.nao img { opacity: .8; filter: none; } #base.guiando .p.nao { color: #cdb88e; } #base .p img.ic { width: 72px; height: 72px; } #base.guiando .abas span { padding: 6px 12px; }
  #baseDica { position: absolute; left: 50%; bottom: 5%; transform: translateX(-50%); display: none; gap: 20px; font-size: 20px; white-space: nowrap; } body.montando #dica { display: none; } #baseDica.on { display: flex; }`;
  document.head.append(css);
  const tela = document.createElement('div'); tela.id = 'base'; tela.innerHTML = '<div class="cx caixa"></div>'; const faixa = document.createElement('div'); faixa.id = 'baseDica'; faixa.className = 'caixa'; $('menu').parentNode.append(faixa, tela);
  const T = { on: false, guia: null, aba: 0, sel: 0, l: [], espera: 0 };
  const bot = (tec, pad) => `<b class="botao${E.usaPad ? ' pad' : ''}">${letra(E.usaPad ? pad : tec, E.usaPad)}</b>`;
  let dicaPad = null;
  function dica(on) {
    faixa.classList.toggle('on', on); document.body.classList.toggle('montando', on); if (!on) { dicaPad = null; return; } if (dicaPad === E.usaPad) return; dicaPad = E.usaPad; const m = G.monta;
    faixa.innerHTML = `<span>${bot('WASD', 'L')} mover</span><span>${bot('R', 'X')} girar</span><span>${bot('E', 'A')} encaixar</span><span>${bot('B', 'B')} ${m && m.estaca ? 'desistir' : 'voltar'}</span>`;
    $('dica').classList.remove('on');
  }
  const SOLTO = 'Qualquer lugar', BANHO = 'Têmpera', abas = () => (T.guia ? [SOLTO, ...ABAS, ...(C.tempera.guia().length ? [BANHO] : [])] : [...ABAS, MEXE]);
  // guia: a mesma tela, aberta de qualquer lugar (menu de pausa e menu Construir): tudo o que existe, o que pede, onde se acha e como se faz
  const veMais = () => { const q = tela.querySelector('.mais'), d = tela.querySelector('.det'); if (q) q.style.display = d.scrollHeight > d.clientHeight + 4 ? '' : 'none'; };
  const comoConstruir = (pausa, volta) => abre(0, { pausa, volta });
  function abre(aba = 0, guia = null) {
    T.guia = guia; if (!B() && !guia) return; G.monta = null; dica(false); T.on = true; T.aba = typeof aba === 'string' ? abas().indexOf(aba) : aba; T.sel = 0; T.espera = 0.12; T.de = eu.vida;
    eu.vx = eu.vy = 0; $('dica').classList.remove('on'); tela.classList.add('on'); som.menu(); enche(); document.activeElement && document.activeElement.blur && document.activeElement.blur();
    Promise.all([...Object.keys(PECAS).filter(t => t !== 'marco'), 'gaiola_f'].map(carrega)).then(() => { if (T.on) mostra(); });
  }
  function fecha(sai) { if (T.on) { const g = T.guia; T.on = false; T.guia = null; tela.classList.remove('on'); if (sai && g && g.volta) g.volta(); } }
  function enche() {
    T.l = abas()[T.aba] === SOLTO ? C.soltos().map(r => ({ r, falta: falta(r.pede) })) : abas()[T.aba] === BANHO ? C.tempera.guia().map(r => ({ r, falta: falta(r.pede) })) : abas()[T.aba] === MEXE ? B().pecas.filter(p => p.t !== 'marco').sort((a, b) => dist(a, eu) - dist(b, eu)).map(p => ({ t: p.t, p }))
      : Object.keys(PECAS).filter(t => PECAS[t].aba === ABAS.indexOf(abas()[T.aba])).map(t => ({ t, falta: falta(custoDe(PECAS[t])), cheio: !!PECAS[t].max && !!B() && B().pecas.filter(p => p.t === t).length >= PECAS[t].max }));
    T.sel = Math.max(0, Math.min(T.sel, T.l.length - 1)); mostra();
  }
  const ondeFica = p => { const dx = p.x - eu.x, dy = p.y - eu.y; if (Math.hypot(dx, dy) < 150) return 'Bem do seu lado.'; const v = Math.abs(dy) > 60 ? (dy < 0 ? 'para cima' : 'para baixo') : '', h = Math.abs(dx) > 60 ? (dx < 0 ? 'para a esquerda' : 'para a direita') : ''; return 'Fica ' + [v, h].filter(Boolean).join(' e ') + ' de onde você está.'; };
  function detalhe(o) {
    if (!o) return '<p class="cinza">Nada de pé ainda, só a estaca.</p>'; if (T.guia) return explica(o); const P = PECAS[o.t];
    if (o.p) return `<h2>${P.nome}</h2><p class="cinza">${o.p.obra > 0 ? 'Ainda em obra. ' : ''}${ondeFica(o.p)}</p><p>Mudar de lugar é de graça. Desmontar devolve metade do material${o.p.grade && o.p.grade.l.length ? ', e o que está dentro vai para o chão' : ''}.</p>`;
    return `<h2>${P.nome}</h2><p>${P.desc}</p><div class="mat">${Object.entries(custoDe(P)).map(([id, n]) => { const t = tenho(id); return `<span class="${t >= n ? 'tem' : 'fal'}"><img src="${ICONE[id === 'cunhas' ? 'cunha' : id].url}">${maius(umDe(id))} ${Math.min(t, n)} de ${n}</span>`; }).join('')}</div>
      <p class="cinza" style="margin-top:14px">${P.h > 1 ? 'Umas ' + EXTENSO[P.h] : 'Coisa de uma hora'} de trabalho.</p>${o.cheio ? '<p class="fal">Aqui já não cabe mais uma dessas.</p>' : o.falta.length ? `<p class="fal">${o.falta.length > 1 || o.falta[0][1] > 1 ? 'Faltam' : 'Falta'} ${lista(o.falta.map(([id, n]) => diz(id, n)))}.</p><div class="onde">${o.falta.map(([id]) => `<p><b>${maius(umDe(id))}.</b> ${onde(id)}</p>`).join('')}</div>` : ''}`;
  }
  const maius = t => t[0].toUpperCase() + t.slice(1), umDe = id => (NOME[id] ? NOME[id][0] : ITENS[id].nome.toLowerCase());
  // ---------- o guia: o que é, o que pede (com onde achar) e o passo a passo ----------
  const pedidos = pede => `<h3>O que precisa</h3><div class="guia">${Object.entries(pede).map(([id, n]) => { const t = tenho(id); return `<div><img src="${ICONE[id === 'cunhas' ? 'cunha' : id].url}"><p><b class="${t >= n ? 'tem' : 'fal'}">${maius(umDe(id))}: ${Math.min(t, n)} de ${n}.</b> ${onde(id)}</p></div>`; }).join('')}</div>`;
  const passos = l => `<h3>Como fazer</h3><ol>${l.filter(Boolean).map(p => `<li>${p}</li>`).join('')}</ol>`, tecla = () => (E.usaPad ? 'segure ' : 'aperte ') + tecDe('B', 'Select');
  function explica(o) {
    if (o.r) { const r = o.r, estaca = r.nome === 'Estaca da base';
      return `<h2>${r.nome}</h2><p>${r.desc}</p>${pedidos(r.pede)}${r.tempera ? passos(r.passos) : passos([`Junte tudo na mochila.`, estaca ? 'Ache um canto vazio, longe de cidade, estrada, poço de viagem e lago. Onde não pode, o jogo diz por quê.' : '', `No mundo, ${tecla()} e escolha <b>${r.nome}</b>.`, estaca ? `Escolha o ponto e finque. Dali em diante, no seu terreno, ${tecla()} para abrir as obras.` : ''])}`; }
    const P = PECAS[o.t], faz = [...(RECEITAS_B[o.t] || []).map(r => [maius(r.txt.replace(/^(Tecer|Fazer|Bater|Cozinhar|Prensar) /, '')), r.de]), ...(o.t === 'forno' ? [['Barra de aço', { ferro: 3, lenha: 2 }]] : [])];
    return `<h2>${P.nome}</h2><p>${P.desc}</p>${pedidos(custoDe(P))}${passos([B() ? `Vá ao seu terreno com o material. Serve o que estiver na mochila, nos baús dali e no bicho de carga.` : 'Primeiro, um terreno seu: a <b>Estaca da base</b>, na aba Qualquer lugar.', `Dentro dele, ${tecla()}, abra <b>${ABAS[P.aba]}</b> e escolha <b>${P.nome}</b>.`,
      o.t === 'poco' ? 'Ponha onde tem água embaixo: perto de chão rachado quase sempre tem.' : 'Escolha o lugar e encaixe. Verde cabe, vermelho não.', `Chegue perto da obra e trabalhe nela: ${P.h > 1 ? 'umas ' + EXTENSO[P.h] : 'coisa de uma hora'} no relógio do mundo.`])}${faz.length ? `<h3>O que sai dali</h3><ul>${faz.map(([n, de]) => `<li><b>${n}:</b> ${lista(Object.entries(de).map(([id, k]) => diz(id, k)))}</li>`).join('')}</ul>` : ''}`;
  }
  function mostra() {
    const im = t => { const i = IMGS[t === 'gaiola' ? 'gaiola_f' : t]; return i ? `<img src="${i.url || (i.url = i.N.img.toDataURL())}">` : ''; }, mexe = abas()[T.aba] === MEXE, o = T.l[T.sel];
    tela.firstChild.innerHTML = `<div class="abas">${abas().map((a, i) => `<span data-a="${i}" class="${i === T.aba ? 'sel' : ''}">${a}</span>`).join('')}<em>${bot('Q', 'LB')}${bot('E', 'RB')}</em></div>
      <div class="meio"><div class="pecas">${T.l.map((q, i) => `<div class="p${i === T.sel ? ' sel' : ''}${q.cheio || q.falta && q.falta.length ? ' nao' : ''}" data-i="${i}">${q.r ? (q.r.nome === 'Estaca da base' && im('marco')) || `<img class="ic" src="${ICONE[q.r.icone].url}">` : im(q.t)}<span>${(q.r || PECAS[q.t]).nome}</span></div>`).join('')}</div><div class="det">${detalhe(o)}</div></div>
      <div class="pe">${abas()[T.aba] === BANHO ? '' : `<span data-f="ok">${bot('Enter', 'A')} ${T.guia ? 'construir agora' : mexe ? 'mudar de lugar' : 'pegar a peça'}</span>`}${mexe ? `<span data-f="tira">${bot('X', 'X')} desmontar</span>` : ''}<span data-f="sai">${bot('Esc', 'B')} ${T.guia && T.guia.volta ? 'voltar' : 'fechar'}</span>${T.guia ? `<span class="mais">${bot('PgDn', 'R')} ler mais</span>` : ''}<span class="cinza" style="margin-left:auto">${T.guia && !noTerreno() ? 'Conta o que está na sua mochila.' : 'Conta a mochila, os baús daqui e o bicho de carga no terreno.'}</span></div>`; tela.classList.toggle('guiando', !!T.guia);
    veMais(); const s = tela.querySelector('.p.sel'); if (s && s.scrollIntoView) s.scrollIntoView({ block: 'nearest' });
  }
  tela.addEventListener('mousemove', e => { const p = e.target.closest('.p'); if (p && +p.dataset.i !== T.sel) { T.sel = +p.dataset.i; tela.querySelectorAll('.p').forEach((q, i) => q.classList.toggle('sel', i === T.sel)); const d = tela.querySelector('.det'); d.innerHTML = detalhe(T.l[T.sel]); d.scrollTop = 0; veMais(); } });
  tela.addEventListener('click', e => { if (T.espera > 0) return; const p = e.target.closest('.p'), a = e.target.closest('[data-a]'), f = e.target.closest('[data-f]');
    if (a) { T.aba = +a.dataset.a; T.sel = 0; som.menu(); enche(); } else if (p) { T.sel = +p.dataset.i; escolhe(); } else if (f) (f.dataset.f === 'ok' ? escolhe : f.dataset.f === 'tira' ? desmonta : () => { som.menu(); fecha(true); })(); });
  const comGente = p => p.t === 'gaiola' && C.noCativeiro(p) && (som.nao(), aviso('Com gente dentro, não.', 2), true);
  function escolhe() {
    const o = T.l[T.sel]; if (!o) return som.nao();
    if (o.r && o.r.tempera) { som.nao(); aviso('Isso se faz numa forja, com a arma na mão.', 2.6); return; }
    if (o.r) { const tr = o.r.trava ? o.r.trava() : ''; if (o.falta.length || tr) { som.nao(); aviso(o.falta.length ? 'Falta ' + lista(o.falta.map(([id]) => umDe(id))) + '.' : maius(tr) + '.', 2.4); return; } if (eu.sub && o.r.icone !== 'kitReparo' && !C.noCorpo(o.r)) { som.nao(); aviso('Aqui dentro não dá para montar nada.', 2); return; } som.menu(); fecha(); return o.r.f(); }
    if (T.guia && !pode()) { som.nao(); aviso(B() ? 'Isso se constrói no seu terreno. Vá até a sua estaca.' : 'Primeiro, finque a Estaca da base.', 2.6); return; }
    if (o.p) { if (comGente(o.p)) return; som.menu(); return pega(o.t, { move: o.p }); }
    if (o.cheio) { som.nao(); aviso('Aqui já não cabe mais uma dessas.', 2.4); return; }
    if (o.falta.length) { som.nao(); aviso('Falta ' + lista(o.falta.map(([id]) => NOME[id][0])) + '.', 2.4); return; }
    som.menu(); pega(o.t);
  }
  function desmonta() {
    const o = T.l[T.sel]; if (!o || !o.p) return som.nao(); const p = o.p; if (comGente(p)) return;
    if (p.grade) for (const e of p.grade.l) C.largaIt(e.it, p.x, p.y);
    if (p.t === 'cocho') for (const f of CARGAS) if (f.cocho && dist(f, p) < 420) f.cocho = false;
    if (p.t === 'salga' && p.n) entrega('carneBicho', p.n); if (p.t === 'curtume' && p.n) entrega('couro', p.n);
    B().pecas.splice(B().pecas.indexOf(p), 1);
    for (const [id, n] of Object.entries(custoDe(PECAS[p.t]))) { if (id === 'cunhas') continue; const k = p.obra > 0 && p.obra === PECAS[p.t].h && !p.quebrou ? n : Math.floor(n / 2); if (k) entrega(id, k); }   // obra em que ninguém mexeu devolve tudo
    poeira(p.x, p.y, 16); som.cata(); monta(); enche();
  }
  let stick = 0;
  function passoLista(dt) {
    T.espera -= dt; if (T.guia ? eu.caido || G.evento || eu.vida < T.de - 0.01 : !pode() || eu.vida < T.de - 0.01) { fecha(); return; } T.de = eu.vida; if (T.espera > 0) return;
    const n = T.l.length, ax = E.pad.segura.size && [12, 13, 14, 15].some(i => E.pad.segura.has(i)) ? [0, 0] : [E.pad.x, E.pad.y], k = Math.abs(ax[0]) > Math.abs(ax[1]) ? (ax[0] > 0.55 ? 1 : ax[0] < -0.55 ? -1 : 0) : ax[1] > 0.55 ? 3 : ax[1] < -0.55 ? -3 : 0, d = k !== stick ? k : 0; stick = k;
    if (AP.abaAnt() || AP.abaProx()) { T.aba = (T.aba + (AP.abaProx() ? 1 : -1) + abas().length) % abas().length; T.sel = 0; som.menu(); enche(); return; }
    const v = (A.dir() ? 1 : 0) - (A.esq() ? 1 : 0) + (A.baixo() ? 3 : 0) - (A.cima() ? 3 : 0) + d; if (v && n) { const s = Math.max(0, Math.min(n - 1, T.sel + v)); if (s !== T.sel) { T.sel = s; som.menu(); mostra(); } }
    if (AP.pega()) escolhe(); else if (abas()[T.aba] === MEXE && (E.apertou.has('KeyX') || E.pad.aperta.has(2))) desmonta();
    else if (E.apertou.has('KeyB') || E.apertou.has('KeyP') || AP.fecha()) { som.menu(); fecha(true); }
    const dt2 = tela.querySelector('.det'), ry = E.pad.ry || 0; if (dt2 && Math.abs(ry) > 0.3) dt2.scrollTop += ry * 600 * dt; if (dt2 && E.apertou.has('PageDown')) dt2.scrollTop += 220; if (dt2 && E.apertou.has('PageUp')) dt2.scrollTop -= 220;
  }

  // ---------- trabalhar numa obra: cada volta do relógio é até uma hora do dia; andar para ---------- 
  function trabalha(c) {
    const p = c.base; if (briga()) { som.nao(); aviso('Com gente atirando em você, não.', 2); return; }
    if (eu.need.sono > 0.95) { som.nao(); aviso('O martelo pesa na mão. Primeiro, dormir.', 2.5); return; }
    C.quebra(c, 2.1, () => {
      const h = Math.min(1, p.obra), n = eu.need; C.passaHoras(h); n.sede = Math.min(0.95, n.sede + 0.05 * h); n.fome = Math.min(0.95, n.fome + 0.035 * h); n.sono = Math.min(1, n.sono + 0.035 * h); C.treina(h); C.aprende('constroi', 0.3 * h);
      poeira(p.x, p.y, 8); p.obra = Math.max(0, p.obra - h * (1 + C.tk('constroi') * 0.012) * (C.sabe('constroi', 1) ? 1.35 : 1)); if (!B() || !B().pecas.includes(p)) return;
      if (p.obra > 0.01) { const v = coisas.find(k => k.base === p); if (v && !briga() && n.sede < 0.9) trabalha(v); return; }
      p.obra = 0; p.quebrou = false; monta().then(() => C.empurra()); som.missao(); C.vibra(); pronta(p);
    });
  }
  const PRONTA = { tenda: 'A lona estica e para de bater. Hoje dá para dormir debaixo de alguma coisa.', fogo: 'O círculo fecha. Falta só a lenha.', bau: 'O fecho estala. O que é seu agora tem onde ficar.', cocho: 'A estaca não cede nem com o seu peso. Aguenta um bicho.',
    casa: 'A última viga entra. Quatro paredes, uma porta, e ela é sua.', talha: 'O barro ainda está morno. Falta a água.', poco: 'O balde bate na água lá embaixo. O som mais bonito do deserto.', horta: 'A terra está virada. Agora é água e paciência.', forno: 'A chaminé puxa bem. Dá para trabalhar.', portao: 'As folhas fecham com um baque. Do lado de cá, tudo seu.', torre: 'De lá de cima o deserto parece menor.' };
  function pronta(p) {
    aviso(PRONTA[p.t] || PECAS[p.t].nome + ' de pé.', 3.5);
    if (p.t === 'casa' && !S().morada) { S().morada = 1; C.lembra('Terminei a casa. Barro, pedra e as minhas mãos. Ninguém me deu, ninguém me tira.'); }
    if (p.t === 'poco' && !S().bebeu) { S().bebeu = 1; C.lembra('Achei água no meu próprio chão. O poceiro riu alto. Eu também.'); }
    if (p.t === 'tenda' && !S().dormida) { S().dormida = 1; C.lembra('Ergui uma tenda no meu pedaço de chão.'); }
  }

  // ---------- usar as peças ----------
  const bichoPerto = p => CARGAS.filter(f => f.dono && !f.caido && !f.sub && dist(f, p) < 420), daqui = p => CARGAS.filter(f => f.cocho && f.dono && dist(f, p) < 420);
  function rotulo(c) {
    if (c.usa === 'sair' && c.casa === 'base') return 'Sair'; if (c.usa === 'camaB') return C.maquina() ? 'Desligar na sua cama' : 'Dormir na sua cama'; if (c.usa === 'bauB') return 'Abrir o baú';
    if (c.usa === 'pedraB') return 'Catar pedra'; if (c.usa === 'barroB') return 'Cavar barro'; if (c.usa !== 'base') return null; const p = c.base;
    if (p.obra > 0) return (p.quebrou ? 'Consertar: ' : 'Trabalhar: ') + PECAS[p.t].nome.toLowerCase();
    return { marco: 'Construir', tenda: C.maquina() ? 'Desligar na tenda' : 'Dormir na tenda', fogo: c.fogo ? 'Pôr lenha no fogo' : 'Acender o fogo', bau: 'Abrir o baú', cocho: 'Mexer no cocho', casa: p === minhaCasa() ? 'Entrar em casa' : 'A casa de quem trabalha aqui', talha: 'Usar a talha', bancada: 'Usar a bancada', forno: 'Usar o forno', poco: 'Tirar água do poço',
      curtume: !p.n ? 'Esticar couro' : passou(p, 2) ? 'Tirar o couro' : 'Olhar o couro', salga: !p.n ? 'Pendurar carne' : passou(p, 1) ? 'Tirar a carne' : 'Olhar a carne', portao: p.aberto ? 'Fechar o portão' : 'Abrir o portão', gaiola: p.t === 'gaiola' && (f => (f ? 'Falar com ' + C.nomeCativo(f) + ' na gaiola' : C.naMao() ? 'Pôr ' + C.nomeCativo(C.naMao()) + ' na gaiola' : 'Olhar a gaiola'))(C.noCativeiro(p)), banca: 'Arrumar a banca' }[p.t] || PROD.rotulo(p);
  }
  const passou = (p, d) => agora() - p.t0 >= d * 1440;
  const regada = p => p.agua0 === G.dia || !!tem1('poco') || feitas('talha').some(t => t.agua > 0.12);
  function usa(c) {
    if (c.usa === 'camaB') { if (!acorda()) C.dormir('Você acorda na sua cama. A parede guardou o fresco da noite.'); return true; }
    if (c.usa === 'bauB') { const p = minhaCasa(); if (p) C.abreBau('O baú da sua casa', p.grade); return true; }
    if (c.usa === 'pedraB' || c.usa === 'barroB') { cata(c); return true; } if (c.usa !== 'base') return false; const p = c.base;
    if (p.obra > 0) trabalha(c); else if (p.t === 'gaiola') C.gaiola(p);
    else if (p.t === 'marco') { if (pode()) abre(); else { som.nao(); aviso('Agora não.', 1.5); } }
    else if (p.t === 'tenda') { if (briga()) { som.nao(); aviso('Com o perigo aí fora, não.', 2); } else if (!acorda()) C.dormir(); }
    else if (p.t === 'fogo') {
      if (!tenho('lenha')) { som.nao(); aviso('Precisa de lenha. Galho seco de arbusto serve.', 2.5); return true; }
      if (c.fogo && p.fim - agora() > 20 * 60) { aviso('O fogo já tem lenha para a noite toda.', 2); return true; }
      gasta({ lenha: 1 }); p.fim = Math.max(agora(), p.fim || 0) + 4 * 60; c.fogo = true; som.achou();
    } else if (p.t === 'bau') C.abreBau('O baú do acampamento', p.grade);
    else if (p.t === 'cocho') cocho(p);
    else if (OFICIO[p.t]) OFICIO[p.t](p, c);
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

  // ---------- a casa, a oficina e o posto: o que cada peça faz ----------
  const nada = { txt: 'Deixar para depois', f: () => {} };
  function acorda() {   // com gente rondando, ninguém dorme: o ataque vem agora, e não durante o sono
    if (ataque) { som.nao(); aviso('Tem gente lá fora. Agora não dá para dormir.', 2.5); return true; }
    const s = S().perigo; if (!s || !s.sinal || !(C.hora() >= 18 || C.hora() < 5)) return false;
    if (!ataca()) return false; som.alerta(); aviso('Você deita. Lá fora, um passo na areia. Depois outro.', 3.5); return true;
  }
  const cruas = () => Object.keys(C.COZIDO).filter(id => tenho(id) > 0);
  const OFICIO = {
    casa: p => { if (p === minhaCasa()) C.entraCasa('base'); else aviso('Duas esteiras, um cabide, uma caneca. A casa é de quem trabalha aqui.', 3); },
    talha(p) {
      p.agua = p.agua || 0;
      escolhas('A talha', [
        p.agua > 0.02 && { txt: 'Beber e encher o cantil', info: quanto(p.agua), f: () => { p.agua = Math.max(0, p.agua - 0.2); C.bebe('Água de talha, fresca do barro. Tem gosto de casa.'); } },
        eu.corpo.agua > 0 && p.agua < 0.95 && { txt: 'Despejar o cantil', info: quanto(p.agua), f: () => { p.agua = Math.min(1, p.agua + 0.15 * eu.corpo.agua); eu.corpo.agua = 0; som.bebe(); aviso('A água bate no fundo e faz eco.', 2); } },
        { txt: 'Olhar', f: () => aviso(p.agua > 0.02 ? 'A talha está ' + quanto(p.agua).replace('cheio', 'cheia').replace('no fundo', 'quase no fim') + '.' : 'Seca. Só o cheiro do barro.', 2.5) },
      ].filter(Boolean));
    },
    poco() { C.bebe('Você puxa a corda. A água vem escura, fria e sua.'); },
    bancada(p) {
      const c = eu.corpo, l = [...Object.values(c.eq), ...c.grade.l.map(q => q.it)].filter(it => it && ITENS[it.id].def && (it.gasto || 0) >= 0.1), pede = it => (it.gasto > 0.5 ? 2 : 1);
      escolhas('Bancada', [
        { txt: 'Afiar as armas', f: C.bancada },
        ...l.map(it => ({ txt: 'Remendar ' + ITENS[it.id].nome.toLowerCase() + ' (' + diz('trapos', pede(it)) + ')', off: tenho('trapos') < pede(it), porque: 'Faltam trapos.', f: () => { gasta({ trapos: pede(it) }); it.gasto = 0; C.passaHoras(0.5); C.mudouRoupa(); som.enfaixa(); aviso('Ponto torto, linha grossa. Mas fecha.', 2.5); } })), nada]);
    },
    forno(p) {
      const n = Math.min(4, Math.floor(tenho('ferro') / 3), Math.floor(tenho('lenha') / 2)), crus = cruas();
      escolhas('Forno de barro', [
        { txt: 'Fazer uma barra de aço (3 ferros, 2 lenhas)', off: n < 1, porque: 'Falta minério de ferro ou lenha.', f: () => aco(1) },
        n > 1 && { txt: 'Fazer ' + n + ' barras de uma vez', f: () => aco(n) },
        crus.length && { txt: 'Assar tudo o que está cru (1 lenha)', off: !tenho('lenha'), porque: 'Falta lenha.', f: () => { gasta({ lenha: 1 }); for (const id of crus) { const q = tenho(id); C.aprende('cozinha', 0.12 * Math.min(6, q)); gasta({ [id]: q }); entrega(C.COZIDO[id], q); } C.passaHoras(0.5); som.achou(); aviso('Sai tudo dourado, com cinza na beirada.', 2.5); } }, nada].filter(Boolean));
      function aco(k) { gasta({ ferro: 3 * k, lenha: 2 * k }); entrega('aco', k); C.passaHoras(k); C.treina(k); C.aprende('forja', 0.45 * k); som.achou(); poeira(p.x, p.y - 60, 8); aviso('O ferro amolece, apanha e vira outra coisa.', 2.8); }
    },
    curtume: p => pendura(p, ['couro'], 4, 1, 2, q => entrega('couroBom', q), 'Precisa de couro cru e de sal.', 'O couro ainda está duro. Mais sol.', 'Macio, e já não fede tanto.'),
    salga: p => pendura(p, ['carneBicho', 'carneCrua'], 6, 1 / 3, 1, q => entrega('carne', q), 'Precisa de carne crua e de sal.', 'Ainda pinga. Mais um pouco de vento.', 'Seca e dura. Dura mais que você.'),
    portao(p) { p.aberto = !p.aberto; som.porta(); monta().then(() => C.empurra()); },
    banca(p) {
      escolhas('A banca', [
        p.gaveta > 0 && { txt: 'Receber (' + diz('cunhas', p.gaveta) + ')', f: () => { eu.corpo.cunhas += p.gaveta; p.gaveta = 0; som.moeda(); } },
        { txt: 'Arrumar o que está à venda', f: () => C.abreBau('A sua banca', p.grade) },
        { txt: 'Olhar', f: () => aviso(B().gente && B().gente.banca ? 'O Amaro espanta uma mosca e ajeita a mercadoria.' : 'Ninguém atrás do balcão. Assim não vende.', 2.6) }].filter(Boolean));
    },
  };
  // quem cuida da salga e do curtume: tira o que ficou pronto e põe o que houver de cru
  function pendurado(l, p, crus, cabe, sal, dias, sai) {
    if (p.n) { if (!passou(p, dias)) return; if (poeNos(l, sai, p.n)) return; p.n = 0; }
    const tem = id => l.reduce((s, g) => s + conta(g, id), 0), n = Math.min(cabe, crus.reduce((s, id) => s + tem(id), 0), Math.floor(tem('sal') / sal + 1e-6)); if (n < 1) return;
    let q = n; for (const id of crus) { const k = Math.min(q, tem(id)); if (k) { tiraDos(l, id, k); q -= k; } } tiraDos(l, 'sal', Math.ceil(n * sal)); p.n = n; p.t0 = agora();
  }
  function pendura(p, crus, cabe, sal, dias, sai, falta, espera, fim) {
    if (p.n) { if (!passou(p, dias)) { aviso(espera, 2.5); return; } const q = p.n; p.n = 0; sai(q); som.achou(); monta(); aviso(fim, 2.8); return; }
    const n = Math.min(cabe, crus.reduce((s, id) => s + tenho(id), 0), Math.floor(tenho('sal') / sal + 1e-6)); if (n < 1) { som.nao(); aviso(falta, 2.6); return; }
    let q = n; for (const id of crus) { const k = Math.min(q, tenho(id)); if (k) { gasta({ [id]: k }); q -= k; } } gasta({ sal: Math.ceil(n * sal) });
    p.n = n; p.t0 = agora(); C.passaHoras(0.25); som.enfaixa(); monta();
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
    }); const tenho = f => conta(eu.corpo.grade, f) || Object.values(eu.corpo.eq).some(e => e && e.id === f);
    eu.acao.gesto = !barro ? 'terra' : tenho('pa') ? 'cava' : tenho('picareta') ? 'pica' : 'terra'; eu.acao.bate = 0.45;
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
    const a = eu.acao; if (a && a.bate !== undefined && a.t >= a.bate) { a.bate += { cava: 1.05, pica: 0.75 }[a.gesto] || 0.55; a.bateu = a.t; a.jogou = false; som.cata(); if (a.c.base) { poeira(a.c.x, a.c.y, 2); som.bloqueio(0.05); } }
    if (encaixando() && (briga() || eu.caido || eu.estado === 'dano' || eu.sub || !G.monta.estaca && !noTerreno(eu, 400))) { G.monta = null; dica(false); }
    if ((tCata -= dt) < 0) { tCata = 0.25; poeBarreiros(); olhaPedras(); }
    if (!B()) return;
    if ((tClaro -= dt) < 0) { tClaro = 1.5; if (noTerreno(eu, 1500)) limpaChao(); }
    passoPerigo(dt); passoGente(dt); const t = agora(), min = ultimo ? Math.max(0, Math.min(3 * 1440, t - ultimo)) : 0; ultimo = t; if (!min) return;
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
    if (s.b) for (const p of s.b.pecas) if (p.grade) p.grade = desGrade(p.grade); CARGAS.forEach((f, i) => { f.cocho = !!(s.cocho || [])[i]; }); delete G.base.cocho; limpaGente();
    return monta();
  }
  // ---------- um dia na base: pagar, comer, trabalhar, crescer, vender ----------
  const HV = () => B().gente || (B().gente = {}), temGente = k => !!(B() && B().gente && B().gente[k]);
  const valor = it => (ITENS[it.id].val ? precoIt(it) * it.q * (ITENS[it.id].tipo === 'dinheiro' ? 1 : 0.5) : 0);
  const riqueza = () => (B() ? B().pecas.reduce((s, p) => s + (p.grade && !p.obra ? p.grade.l.reduce((a, q) => a + valor(q.it), 0) : 0) + (p.gaveta || 0) + (p.obra || p.t === 'marco' ? 0 : 6), 0) : 0);
  const SALA = C.CASAS.find(k => k.id === 'base').sala, emCasa = () => eu.sub && eu.x > SALA[0] - 40 && eu.x < SALA[0] + SALA[2] + 40 && eu.y > SALA[1] - 60 && eu.y < SALA[1] + SALA[3] + 80;
  const longe = () => !emCasa() && (eu.sub || dist(B(), eu) > 2600);
  const naEstrada = p => pertoDaEstrada(p.x, p.y, 2600) || VIAS.some(v => seg(v, p.x, p.y, 2600));   // perto da estrada: mais freguês e mais bandido
  const recado = txt => { const l = S().recados = S().recados || []; if (!l.includes(txt) && l.length < 4) l.push(txt); };
  const bausDaqui = () => B().pecas.filter(p => p.grade && !p.obra && p.t !== 'banca').map(p => p.grade);
  const cabem = () => feitas('tenda').length + Math.max(0, feitas('casa').length - 1) * 2 + (minhaCasa() ? 1 : 0);
  function tiraDos(l, id, n) { for (const g of l) { const k = Math.min(n, conta(g, id)); if (k) { tira(g, id, k); n -= k; } } return n; }
  function poeNos(l, id, n) { for (const g of l) { if (n <= 0) return 0; n = guarda(g, id, n); } return n; }
  function dia() {
    if (!S() || !B() || S().dia === G.dia) return; const n = Math.max(1, Math.min(6, G.dia - (S().dia ?? G.dia - 1))); S().dia = G.dia;
    for (let i = 0; i < n; i++) umDia(); perigoDoDia(); poeGente(); monta().then(() => C.empurra());
  }
  function umDia() {
    chegaCarreto();
    const l = bausDaqui(), poco = !!tem1('poco'), T = feitas('talha');
    if (poco) for (const t of T) t.agua = 1;
    for (const k of Object.keys(HV())) {   // a diária, a comida e a água de cada um
      const q = GENTE[k], g = HV()[k], bolso = longe() ? 0 : eu.corpo.cunhas, tem = l.reduce((s, x) => s + conta(x, 'cunha'), 0); let bem = 1;
      if (tem + bolso >= q.paga) { const r = tiraDos(l, 'cunha', q.paga); if (r) eu.corpo.cunhas -= r; } else bem = 0;
      const e = l.flatMap(x => x.l.map(y => ({ x, y }))).filter(o => ITENS[o.y.it.id].tipo === 'comida' && !ITENS[o.y.it.id].cru && ITENS[o.y.it.id].fome > 0.1).sort((a, b) => ITENS[a.y.it.id].val - ITENS[b.y.it.id].val)[0];
      if (e) tira(e.x, e.y.it.id, 1); else bem = 0;
      const t = poco ? null : T.find(t => t.agua > 0.05); if (t) t.agua = Math.max(0, t.agua - 0.08); else if (!poco) bem = 0;
      g.falta = bem ? 0 : (g.falta || 0) + 1; if (!bem && g.falta === 1) recado(q.nome + ' está de cara fechada. Falta pagamento, comida ou água.');
      if (g.falta >= 2) { delete HV()[k]; recado(q.nome + ' foi embora sem se despedir. Ninguém trabalha de graça duas vezes.'); continue; }
      if (bem) TRABALHO[k](l, T, g);
    }
    const agua = n => { if (poco) return true; const t = T.find(t => t.agua > n); if (t) t.agua = Math.max(0, t.agua - n); return !!t; }; for (const p of [...feitas('horta'), ...feitas('tamareira')]) PROD.cresce(p, agua);
  }
  const TRABALHO = {
    cavador(l) { const g = HV().cavador, o = B().pecas.find(p => p.obra > 0); if (o && g.faz !== 'barro' && g.faz !== 'pedra') { o.obra = Math.max(0, o.obra - 5); if (o.obra < 0.01) { o.obra = 0; o.quebrou = false; recado('O Dito terminou uma obra: ' + PECAS[o.t].nome.toLowerCase() + '.'); } } else poeNos(l, g.faz === 'pedra' ? 'pedra' : 'barro', g.faz === 'pedra' ? 5 : 7); },
    horta(l, T) { for (const t of T) t.agua = Math.min(1, (t.agua || 0) + 0.45); },
    banca() {
      const p = tem1('banca'); if (!p) return; const perto = naEstrada(p); let sobra = perto ? 70 : 32;
      for (const e of p.grade.l.slice()) { const I = ITENS[e.it.id]; if (!I.val || I.tipo === 'dinheiro' || I.ilegal) continue; const um = Math.max(1, Math.floor(precoIt(e.it) * 0.65 * (1 - 0.5 * (e.it.gasto || 0)) * (['arma', 'roupa', 'mochila'].includes(I.tipo) ? 0.5 : 1))); let n = 0; while (n < e.it.q && um <= sobra) { n++; sobra -= um; p.gaveta = (p.gaveta || 0) + um; } e.it.q -= n; if (e.it.q <= 0) p.grade.l.splice(p.grade.l.indexOf(e), 1); }
    },
    vigia() {},
  };
  const PROD = criaProducao({ tempera: C.tempera, G, eu, som, aviso, balao: C.balao, escolhas, R: C.R, CARGAS, companhia: C.companhia, B, monta, gasta, entrega, tenho, diz, regada, temGente, feitas, tem1, tiraDos, poeNos, recado, pendurado, poeira, passaHoras: C.passaHoras, treina: C.treina, aprende: C.aprende, veios: () => M.veios, noSal: C.noSal, patio: C.patio, parede: C.parede });
  Object.assign(OFICIO, PROD.OFICIO); Object.assign(TRABALHO, PROD.TRABALHO);

  // ---------- quem trabalha aqui ----------
  const P = Object.entries(GENTE).map(([k, q], i) => C.cid('base_' + k, q.nome, 'andarilho', 14000 + i * 60, 21500, { arte: q.arte, daBase: k, oculto: true, alcance: 115, espera: i, ...(k === 'vigia' ? { guarda: true, vidaMax: 2, equilMax: 1.5, equil: 1.5, corpo: C.corpoDeGuarda('lanca', 'capacete') } : {}) }));
  C.cidadaos.push(...P); C.gente.push(...P);
  const guardas = () => P.filter(p => p.daBase === 'vigia' && !p.oculto);
  const livreEm = (x, y) => !B().pecas.some(p => { const [a, b, w, h] = pisada(p.t, p.g, p.x, p.y); return x > a - 26 && x < a + w + 26 && y > b - 20 && y < b + h + 20; }) && !barrado(x - 20, y - 12, 40, 24);
  function vao(x, y, r) { for (let i = 0; i < 30; i++) { const a = Math.random() * 6.28, d = r * (0.3 + i / 30), q = { x: x + Math.cos(a) * d, y: y + Math.sin(a) * d * 0.6 }; if (livreEm(q.x, q.y)) return q; } return { x, y: y + 60 }; }
  const posto = k => tem1({ horta: 'horta', banca: 'banca', vigia: 'torre', tear: 'tear', cozinha: 'conserva', ferreiro: 'oficina' }[k]) || B().pecas.find(p => k === 'cavador' && p.obra > 0) || B().pecas[0];
  function limpaGente() { ataque = null; bando = null; if (cobra) cobra = null; cobrador.oculto = true; poeGente(); }
  function poeGente() {
    for (const p of P) { const on = temGente(p.daBase); if (!on) { p.oculto = true; continue; } const w = posto(p.daBase); p.trabalha = { x: w.x, y: w.y + 50 };
      if (p.oculto || Math.hypot(p.x - w.x, p.y - w.y) > 1500) { Object.assign(p, vao(w.x, w.y + 50, 150), { oculto: false, caido: false, vida: 1, sub: false, alvo: null }); } p.posto = p.daBase === 'vigia' ? { ...vao(w.x, w.y + 60, 60), ang: 0 } : null; }
  }
  function passoGente(dt) {
    const h = C.hora(), noite = h < 5.5 || h > 21.5;
    for (const c of P) {
      if (!temGente(c.daBase) || c.daBase === 'vigia' || !c.trabalha) continue; if (c.oculto !== noite && (dist(c, eu) > 1500 || eu.sub || !C.naTela(c) || noite)) c.oculto = noite; if (c.oculto || dist(c, eu) > 2200) continue;
      if (G.fala && G.fala.quem === c.nome) { c.alvo = null; c.espera = 2; } else c.espera -= dt;
      if (!c.alvo) { if (c.espera < 0) c.alvo = { ...vao(c.trabalha.x, c.trabalha.y, c.daBase === 'banca' ? 80 : 170), t: 8 }; C.anda(c, 0, 0, dt); C.move(c, dt); continue; }
      const dx = c.alvo.x - c.x, dy = c.alvo.y - c.y, d = Math.hypot(dx, dy); c.alvo.t -= dt; if (d < 14 || c.alvo.t < 0) { c.alvo = null; c.espera = entre(3, 9); C.anda(c, 0, 0, dt); if (c.daBase !== 'banca' && C.naTela(c)) { poeira(c.x, c.y, 2); som.em && som.em(c.x).cata && som.em(c.x).cata(); } } else C.anda(c, dx / d * 55, dy / d * 44, dt);
      C.move(c, dt);
    }
  }
  function fala(c) {
    const k = c.daBase, q = GENTE[k], g = B() && B().gente && B().gente[k], tchau = { txt: 'Até mais', f: () => {} }; if (c === cobrador) return conversaCobranca();
    if (!g) return C.abreFala(c.nome, ['Trabalho? Pergunta para a Tonha, no Ponto Final. Ela sabe onde eu ando.']);
    const manda = (faz, txt) => ({ txt, info: g.faz === faz ? 'é o que faz' : '', f: () => { g.faz = faz; C.balao(c, 'Certo.', 2, 0); } });
    C.abreFala(c.nome, [g.falta ? 'Olha, eu gosto daqui. Mas barriga não gosta de conversa.' : q.diz[G.dia % q.diz.length]], () => escolhas(c.nome, [
      ...(k === 'cavador' ? [manda('obra', 'Adiantar as obras'), manda('barro', 'Cavar barro'), manda('pedra', 'Juntar pedra')] : []), ...PROD.ordens(k, manda),
      { txt: 'Mandar embora', f: () => { delete B().gente[k]; C.abreFala(c.nome, ['Está certo. Você sabe onde me achar.'], () => { c.oculto = true; }); } }, tchau]));
  }
  // a Guilda leva o pesado até a base, por um quarto a mais. Chega no dia seguinte e vai para os baús; o que não cabe espera lugar
  const FARDOS = [['barro', 12], ['pedra', 12], ['lenha', 10], ['madeira', 4], ['lona', 2], ['chapa', 2]];
  const opcaoOdete = volta => !!B() && { txt: 'Mandar material para o seu lugar', f: function abre() {
    C.abreFala('Odete', [(S().carreto || []).length ? 'Seu carreto sai com o sol. Quer pôr mais alguma coisa?' : 'Levo até lá. A estaca com a bandeirinha, não é? Um quarto a mais, e chega amanhã.'], () => escolhas('Odete', [
      ...FARDOS.map(([id, n]) => { const v = Math.ceil(precoIt({ id }) * n * 1.25); return { txt: diz(id, n) + ' (' + v + ' cunhas)', off: eu.corpo.cunhas < v, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= v; som.moeda(); (S().carreto = S().carreto || []).push([id, n]); abre(); } }; }), { txt: 'Voltar', f: volta }]));
  } };
  function chegaCarreto() {
    const l = S().carreto; if (!l || !l.length) return; const sobra = [], g = bausDaqui();
    for (const [id, n0] of l) { let n = n0; for (const q of g) if (n > 0) n = guarda(q, id, n); if (n > 0) sobra.push([id, n]); }
    recado(!sobra.length ? 'A Guilda passou e deixou o carreto nos seus baús.' : g.length ? 'A Guilda passou, mas não coube tudo nos baús. O resto volta amanhã.' : 'A Guilda passou com o carreto e não achou um baú para guardar. Volta amanhã.'); S().carreto = sobra;
  }
  const opcaoTonha = volta => !!B() && { txt: 'Procurar gente para trabalhar no seu lugar', f: () => {
    const ja = Object.keys(HV()).length, cheio = ja >= cabem(), livre = Object.entries(GENTE).filter(([k]) => !temGente(k));
    C.abreFala('Tonha', [!livre.length ? 'Já levou todo mundo que prestava! Deixa alguém para beber.' : cheio ? 'Conheço gente boa. Mas dormir onde? Ergue mais um teto primeiro.' : 'Conheço, sim. Pagam-se por dia, com comida e água. Deixa as cunhas no baú, que eles se acertam.'], () => escolhas('Tonha', [
      ...livre.map(([k, q]) => { const falta = k === 'horta' && !tem1('horta') ? 'Não há horta lá.' : k === 'banca' && !tem1('banca') ? 'Não há banca lá.' : q.precisa && !tem1(q.precisa) ? { tear: 'Não há tear lá.', conserva: 'Não há tacho lá.', oficina: 'Não há oficina lá.' }[q.precisa] : cheio ? 'Falta teto para mais um.' : eu.corpo.cunhas < q.paga ? 'Faltam cunhas.' : '';
        return { txt: q.nome + ', ' + q.ofi + ' (' + q.paga + ' cunhas por dia)', desc: q.oque, off: !!falta, porque: falta, f: () => { eu.corpo.cunhas -= q.paga; som.moeda(); HV()[k] = { desde: G.dia, falta: 0 }; poeGente(); C.abreFala('Tonha', [q.nome + ' já vai na frente. O primeiro dia está pago.'], volta); } }; }), { txt: 'Voltar', f: volta }]));
  } };
  function luzes(l) {
    if (!B() || eu.sub || !C.escuro() || dist(B(), eu) > 2600) return;
    for (const p of B().pecas) if (!p.obra) { if (p.t === 'lampiao') l.push({ x: p.x, y: p.y - 130, r: 260, cor: [255, 200, 120] }); else if (p.t === 'casa') l.push({ x: p.x + (p.g ? 80 : -80), y: p.y + 20, r: 170, cor: [255, 190, 104] }); }
  }

  // ---------- os perigos ----------
  let ataque = null, bando = null, cobra = null, tP = 0;
  const cobrador = C.cid('base_cobra', 'Homem da Ferrugem', 'andarilho', 14000, 21900, { arte: 'guarda_ferrugem', daBase: 'cobra', oculto: true, alcance: 115 }); C.cidadaos.push(cobrador); C.gente.push(cobrador);
  const PG = () => S().perigo || (S().perigo = { ult: G.dia });
  const defesa = () => Math.min(0.9, (temGente('vigia') ? 0.35 : 0) + (tem1('torre') ? 0.1 : 0) + Math.min(0.3, feitas('muro').length * 0.03) + (tem1('portao') ? 0.08 : 0));
  // levam até um quarto do que está nos baús do acampamento e na banca. O baú da casa tranca.
  function leva() {
    const l = B().pecas.filter(p => p.grade && !p.obra && p.t !== 'casa').flatMap(p => p.grade.l.map(e => ({ p, e, v: valor(e.it) }))), tudo = l.reduce((s, o) => s + o.v, 0); let k = tudo / 4, levou = 0;
    for (const o of l.sort((a, b) => b.v - a.v)) { const um = o.v / o.e.it.q; if (um <= 0) continue; const n = Math.min(o.e.it.q, Math.floor(k / um)); if (n < 1) continue; k -= n * um; levou += n * um; o.e.it.q -= n; if (o.e.it.q <= 0) o.p.grade.l.splice(o.p.grade.l.indexOf(o.e), 1); }
    for (const p of feitas('banca')) { const n = Math.floor((p.gaveta || 0) / 4); p.gaveta = (p.gaveta || 0) - n; levou += n; } return levou;
  }
  function quebra(p) {
    if (!p) { const l = B().pecas.filter(p => !p.obra && !['marco', 'casa', 'bau', 'gaiola'].includes(p.t)); p = l[Math.floor(Math.random() * l.length)]; } if (!p || p.t === 'marco' || p.t === 'casa') return null;
    p.obra = Math.max(1, Math.ceil(PECAS[p.t].h / 3)); p.quebrou = true; p.gasto = 0; if (p.t === 'horta') { p.cresce = 0; p.planta = null; } if (p.t === 'salga' || p.t === 'curtume') p.n = 0; monta(); return p;
  }
  const estrago = () => { const v = leva(), p = C.sabe('constroi', 3) && Math.random() < 0.5 ? null : quebra(), t = p ? PECAS[p.t].nome.toLowerCase() : ''; return [v > 0 && 'mexeram no que estava guardado', t && 'quebraram: ' + t].filter(Boolean).join(' e '); };
  const saque = a => { const id = a.presa; a.presa = 0; return id && C.levaram(id) || estrago(); };   // vieram buscar gente: levam a pessoa e deixam o resto
  function resolve() {   // com você longe, a visita se resolve por conta
    const s = PG(); s.sinal = 0; s.viu = 0; s.ult = G.dia;
    if (Math.random() < defesa()) { recado(temGente('vigia') ? 'O Celso tem um corte na testa e um sorriso. Vieram, e voltaram.' : 'Marcas de bota até o muro. Dali, voltaram.'); return true; }
    const t = saque(s); recado('Alguém esteve aqui' + (t ? ': ' + t : '') + '.'); C.lembra('Cheguei no meu lugar e alguém tinha passado antes.'); return false;
  }
  function gastaTempo() {   // a tempestade de areia
    const abriga = feitas('muro').length >= 4 ? 0.5 : 1;
    for (const p of B().pecas) if (!p.obra && ['tenda', 'horta', 'banca'].includes(p.t)) { p.gasto = (p.gasto || 0) + entre(0.35, 0.55) * abriga * (C.sabe('constroi', 3) ? 0.5 : 1); if (p.gasto >= 1) { quebra(p); recado('A tempestade derrubou: ' + PECAS[p.t].nome.toLowerCase() + '. Dá para consertar.'); } }
  }
  function perigoDoDia() {
    const s = PG(), T = G.tormenta, r = riqueza(), tam = B().pecas.filter(p => !p.obra).length - 1;
    if (T && T.dia < G.dia && S().torm !== T.dia) { S().torm = T.dia; gastaTempo(); }
    if (s.sinal && G.dia - s.sinal >= 2 && longe() && !ataque) resolve();
    else if (!s.sinal && G.dia - s.ult >= 6 && r > 90 && Math.random() < Math.min(0.5, r / 1500 * (naEstrada(B()) ? 1.6 : 1)) * (S().imposto && S().imposto.pago > G.dia ? 0.6 : 1)) { s.sinal = G.dia; s.viu = 0; }
    if (longe()) for (const p of B().pecas) if (!p.obra && ['salga', 'curtume'].includes(p.t) && p.n && Math.random() < 0.2 * (feitas('cerca').length + feitas('muro').length >= 4 ? 0.4 : 1)) { p.n = 0; recado('Pegadas miúdas em volta da carne pendurada. Hienas. Não sobrou nada.'); }
    const q = quemManda(); if (!q || tam < 6) return; const I = S().imposto || (S().imposto = { prox: G.dia + 3 }); if (I.acerto && G.rep[q.fama] < 0.2) I.acerto = 0;
    if (!I.acerto && G.dia - I.prox >= 2 && longe()) { const v = taxa(), l = bausDaqui(), tem = l.reduce((a, g) => a + conta(g, 'cunha'), 0); I.prox = G.dia + 7; if (tem >= v) { tiraDos(l, 'cunha', v); I.pago = G.dia + 7; recado('Um papel pregado na estaca: "Recebido. ' + q.nome + '."'); } else { I.deve = 1; recado('Um papel pregado na estaca: "Passamos. Não havia ninguém. Voltamos. ' + q.nome + '."'); } }
  }
  function ataca(quem) {   // chegam a pé, de fora da tela
    const l = C.ladroes(), b = B(); if (!b || ataque || C.visitaDaLua() || l.some(o => !o.oculto && !o.caido)) return false; const alto = tem1('torre') && temGente('vigia');
    let p = null; for (let i = 0; i < 8 && !p; i++) { p = C.lugarAberto(b, alto ? 1500 : 1200, 1900); if (p && !eu.sub && C.naTela(p)) p = null; } if (!p) return false;
    const n = quem || riqueza() > 500 ? 3 : 2, s = PG(); s.sinal = 0; s.viu = 0; s.ult = G.dia; ataque = { l: l.slice(0, n), t: 0, quem, perto: 0, presa: s.presa || 0 }; s.presa = 0;
    ataque.l.forEach((o, i) => { C.ergue(o, p.x + i * 60, p.y + (i % 2) * 40); Object.assign(o, { inimigo: true, irritado: true, cobra: true, nome: quem || 'bandido', casa: { x: b.x, y: b.y }, espera: 99, desvia: null }); o.corpo.eq.arma1 = C.sorteia(['espada', 'porrete', 'arco'][i], 1); });
    if (temGente('vigia') && !eu.sub) { som.alerta(); aviso('O Celso assobia duas vezes. Gente vindo ' + (p.x < b.x ? 'do oeste.' : 'do leste.'), 3.5); } return true;
  }
  const some1 = o => { C.sai(o); o.cobra = false; o.irritado = false; };
  function vaoEmbora() { ataque.vai = 1; for (const o of ataque.l) if (!o.caido) { const a = Math.atan2(o.y - B().y, o.x - B().x); o.casa = { x: o.x + Math.cos(a) * 2600, y: o.y + Math.sin(a) * 2000 }; Object.assign(o, { ia: 'ronda', alvoLuta: null, irritado: false, inimigo: false, alvo: { ...o.casa }, espera: 99 }); } }
  // caminho em volta do que está construído: uma grade larga por cima do terreno, só quando alguém empaca
  const CEL = 48, GW = 64, GH = 52;
  function rota(o, alvo) {
    const b = B(), ox = b.x - GW * CEL / 2, oy = b.y - GH * CEL / 2, cheio = new Uint8Array(GW * GH), de = new Int32Array(GW * GH).fill(-1);
    for (const c of coisas) { if (c.chao || !(c.caixas || c.raio)) continue;
      for (const [x, y, w, h] of c.caixas || [[-c.raio, -c.raio, c.raio * 2, c.raio * 2]]) for (let gy = Math.max(0, Math.floor((c.y + y - 26 - oy) / CEL)); gy <= Math.min(GH - 1, Math.floor((c.y + y + h + 26 - oy) / CEL)); gy++) for (let gx = Math.max(0, Math.floor((c.x + x - 26 - ox) / CEL)); gx <= Math.min(GW - 1, Math.floor((c.x + x + w + 26 - ox) / CEL)); gx++) cheio[gy * GW + gx] = 1; }
    const cel = p => Math.max(0, Math.min(GH - 1, Math.floor((p.y - oy) / CEL))) * GW + Math.max(0, Math.min(GW - 1, Math.floor((p.x - ox) / CEL))), px = i => ({ x: ox + (i % GW + .5) * CEL, y: oy + (Math.floor(i / GW) + .5) * CEL });
    const ini = cel(o), fila = [ini]; de[ini] = ini; let bom = ini, bd = 1e9;
    for (let k = 0; k < fila.length; k++) { const i = fila[k], p = px(i), d = Math.hypot(p.x - alvo.x, p.y - alvo.y); if (d < bd) { bd = d; bom = i; } if (d < CEL) break;
      const x = i % GW, y = Math.floor(i / GW); for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = x + dx, c = y + dy, n = c * GW + a; if (a < 0 || c < 0 || a >= GW || c >= GH || de[n] >= 0 || cheio[n]) continue; de[n] = i; fila.push(n); } }
    const l = []; for (let i = bom; i !== ini; i = de[i]) l.push(px(i)); return l.reverse();
  }
  // para onde ir agora: em linha reta, ou pelo caminho em volta quando o muro segura
  function contorna(o, alvo, dt, i = 0, chega = 75) {   // chega: menor que o alcance da mão menos o quanto o alvo fica na frente da peça
    const q = o.desvia || (o.desvia = { x: o.x, y: o.y, t: 0, l: [], ate: null }), longe = Math.hypot(alvo.x - o.x, alvo.y - o.y);
    if (q.l.length && (longe < chega || Math.hypot(alvo.x - q.ate.x, alvo.y - q.ate.y) > 220)) q.l = [];
    if ((q.t += dt) > 1) { const parado = Math.hypot(o.x - q.x, o.y - q.y) < 22; Object.assign(q, { x: o.x, y: o.y, t: 0 }); if (parado && longe > chega) { q.l = rota(o, alvo); q.ate = { ...alvo }; } }
    while (q.l.length && Math.hypot(q.l[0].x - o.x, q.l[0].y - o.y) < 34) q.l.shift();
    return q.l[0] || alvo;
  }
  function passoAtaque(dt) {
    const a = ataque, vivos = a.l.filter(o => !o.caido && !o.oculto), ficam = vivos.filter(o => o.ia !== 'foge'); a.t += dt;
    if (a.vai) { if (eu.sub || a.t > 240 || vivos.every(o => !C.naTela(o) && dist(o, eu) > 700)) { vivos.forEach(some1); for (const o of a.l) o.cobra = false; ataque = null; } return; }
    if (!ficam.length) { a.vai = 1; if (!eu.caido) { aviso('Acabou. O que é seu continua seu.', 3); som.missao(); if (!S().venceu) { S().venceu = 1; C.lembra('Vieram buscar o que é meu. Voltaram sem.'); } } return; }
    if (eu.caido || a.t > (eu.sub ? 45 : 200)) { const t = saque(a); recado('Eles passaram por aqui' + (t ? ': ' + t : '') + '.'); if (eu.sub || dist(B(), eu) > 2600) { vivos.forEach(some1); ataque = null; } else vaoEmbora(); return; }
    const bom = a.presa && feitas('gaiola').find(p => (f => f && f.id === a.presa)(C.noCativeiro(p))) || B().pecas.filter(p => p.grade && !p.obra && p.t !== 'casa' && p.grade.l.length)[0] || B().pecas[B().pecas.length - 1];
    ficam.forEach((o, i) => { if (o.ia === 'luta') return; if (o.ia === 'volta') o.ia = 'ronda'; o.espera = 99;
      o.alvo = contorna(o, { x: bom.x + (i - 1) * 70, y: bom.y + 70 }, dt, i); });
    if (!a.perto && !a.brigou && a.t > 100) { aviso('Eles rodeiam o muro, cochicham e vão embora.', 3.5); vaoEmbora(); return; } if (ficam.some(o => o.ia === 'luta')) a.brigou = 1;
    if (ficam.some(o => o.ia !== 'luta' && Math.hypot(o.x - bom.x, o.y - bom.y) < 150)) { if ((a.perto += dt) > 7) { const t = saque(a); som.alerta(); aviso('Eles ' + (t || 'reviraram tudo') + '. E já estão indo.', 4); vaoEmbora(); } } else a.perto = 0;
  }
  // as hienas vêm pelo cheiro, de noite. O fogo aceso segura.
  const cheira = () => B().pecas.find(p => !p.obra && ['salga', 'curtume'].includes(p.t) && p.n), aceso = () => coisas.some(c => c.base.t === 'fogo' && c.fogo);
  function chamaHienas() {
    const l = C.feras.filter(f => f.fera === 'hiena' && !f.mae && !f.caido && !f.oculto && !f.morto && !f.presa && f.ia !== 'luta' && dist(f, eu) > 3000).slice(0, 3), p = cheira(); if (l.length < 2 || !p) return false;
    const q = C.lugarAberto(B(), 1100, 1700); if (!q || C.naTela(q)) return false; S().hiena = G.dia; bando = { l, alvo: p, de: l.map(f => ({ ...f.casa })), t: 0, perto: 0 };
    l.forEach((f, i) => Object.assign(f, { x: q.x + i * 60, y: q.y + (i % 2) * 40, casa: { x: p.x, y: p.y + 40 }, ia: 'volta', estado: 'livre', desvia: null })); return true;
  }
  function soltaHienas() { bando.l.forEach((f, i) => { f.casa = bando.de[i]; if (!f.caido) { f.ia = 'volta'; if (!C.naTela(f)) { f.x = f.casa.x; f.y = f.casa.y; f.ia = 'ronda'; } } }); bando = null; }
  function passoHienas(dt) {
    const h = bando, vivas = h.l.filter(f => !f.caido); h.t += dt; if (!vivas.length || !C.escuro() || aceso() || h.t > 240 || eu.sub) { if (vivas.length && aceso() && !eu.sub) aviso('O fogo pega. Os olhos no escuro recuam.', 3); soltaHienas(); return; }
    vivas.forEach((f, i) => { if (f.ia !== 'luta') { f.ia = 'volta'; f.casa = { ...contorna(f, { x: h.alvo.x + (i - 1) * 60, y: h.alvo.y + 46 }, dt, i, 115) }; } });
    if (h.alvo.n && vivas.some(f => f.ia !== 'luta' && Math.hypot(f.x - h.alvo.x, f.y - h.alvo.y) < 170)) { if ((h.perto += dt) > 6) { h.alvo.n = 0; monta(); aviso('As hienas arrancam a carne e somem com ela.', 3); soltaHienas(); } }
  }
  // quem manda na região cobra por semana, conforme o tamanho do lugar
  function quemManda() {
    const b = B(), r = regiaoEm(b.x, b.y); if (r && r.id === 'cinzas') return { nome: 'O Forte', homem: 'Homem do Forte', arte: 'soldado', fama: 'imperio' }; if (r && r.id === 'tempestade') return { nome: 'A Arca', homem: 'Homem da Arca', arte: 'guarda_pf', fama: 'imperio' };
    return (!r ? Math.hypot(b.x - LUGAR.ferrugem.x, b.y - LUGAR.ferrugem.y) < 26000 : r.id === 'canions') ? { nome: 'A Ferrugem', homem: 'Homem da Ferrugem', arte: 'guarda_ferrugem', fama: 'ferrugem' } : null;
  }
  const taxa = () => Math.min(150, 40 + Math.max(0, B().pecas.filter(p => !p.obra).length - 7) * 8);
  const naBase = () => eu.corpo.cunhas + bausDaqui().reduce((a, g) => a + conta(g, 'cunha'), 0);
  function vemCobrar() { const q = quemManda(), p = q && C.lugarAberto(B(), 900, 1500); if (!p || C.naTela(p)) return false; cobra = { q, t: 0 }; Object.assign(cobrador, { desvia: null, x: p.x, y: p.y, oculto: false, nome: q.homem, arte: q.arte, sub: false, caido: false, vida: 1 }); return true; }
  function conversaCobranca() {
    if (!cobra) return; const { q } = cobra, v = taxa(), I = S().imposto || (S().imposto = {}); cobra.falou = 1; const fim = txt => { C.balao(cobrador, txt, 3, 0); if (cobra) cobra.vai = 1; };
    C.abreFala(q.homem, [I.deve ? 'Da outra vez não tinha ninguém. Hoje tem.' : 'Bonito lugar. Já perguntou de quem é a terra?', q.nome + ' cobra por semana de quem finca estaca por aqui.'], () => escolhas(q.homem, [
      { txt: 'Pagar a semana (' + v + ' cunhas)', off: naBase() < v, porque: 'Faltam cunhas, no bolso e nos baús.', f: () => { const r = tiraDos(bausDaqui(), 'cunha', v); eu.corpo.cunhas -= r; som.moeda(); Object.assign(I, { prox: G.dia + 7, pago: G.dia + 7, deve: 0 }); C.mudaFama(q.fama, 0.03); fim('Certo. Semana que vem.'); } },
      { txt: 'Lembrar o que você já fez por eles', off: G.rep[q.fama] < 0.3, porque: 'Eles não devem nada a você.', f: () => { Object.assign(I, { acerto: 1, deve: 0 }); fim('...É você. Então está certo assim.'); } },
      { txt: 'Dizer que não paga', f: () => { Object.assign(I, { prox: G.dia + 7, deve: 0 }); C.mudaFama(q.fama, -0.1); const s = PG(); Object.assign(s, { sinal: G.dia, viu: agora(), quem: q.homem }); fim('Vou contar o que você disse. Com essas palavras.'); } }]));
  }
  function passoCobranca(dt) {
    const c = cobrador; cobra.t += dt; if (eu.sub || dist(c, eu) > 3200 || cobra.t > 260 && !C.fala()) { c.oculto = true; if (!cobra.falou && S().imposto) S().imposto.prox = G.dia + 1; cobra = null; return; }
    if (cobra.vai) { const a = Math.atan2(c.y - eu.y, c.x - eu.x); C.anda(c, Math.cos(a) * 95, Math.sin(a) * 74, dt); C.move(c, dt); if (!C.naTela(c)) { c.oculto = true; cobra = null; } return; }
    const d = dist(c, eu); if (d < 120) { C.anda(c, 0, 0, dt); C.move(c, dt); if (!cobra.falou && !C.fala() && !G.evento && !encaixando() && !T.on) conversaCobranca(); else if (cobra.falou && !C.fala()) cobra.falou = 0; return; }
    if (cobra.t > 40 && !cobra.chamou && d < 1500) { cobra.chamou = 1; aviso('Alguém bate palmas do lado de fora.', 3); }
    const v = contorna(c, eu, dt), vx = v.x - c.x, vy = v.y - c.y, vd = Math.hypot(vx, vy) || 1; C.anda(c, vx / vd * 95, vy / vd * 74, dt); C.move(c, dt);
  }
  function passoPerigo(dt) {
    if (ataque) passoAtaque(dt); if (bando) passoHienas(dt); if (cobra) passoCobranca(dt);
    if ((tP -= dt) > 0) return; tP = 0.5; const s = PG(), T = G.tormenta, h = C.hora(), aqui = noTerreno(eu, 200) && !eu.caido && !G.evento;
    if (T && T.passou && T.dia === G.dia && S().torm !== T.dia) { S().torm = T.dia; gastaTempo(); }
    if (!aqui) return; const r = S().recados; if (r && r.length && !C.fala() && !briga() && G.t > (S().tRec || 0)) { S().tRec = G.t + 5; aviso(r.shift(), 4.5); }
    if (s.sinal && !s.viu) { s.viu = agora(); aviso(temGente('vigia') ? 'O Celso aponta com o queixo: tem gente olhando para cá, desde ontem.' : 'Rastro fresco em volta da estaca. Alguém ficou parado aqui, olhando.', 4.5); som.alerta(); }
    if (briga() || C.fala() || ataque) return;
    if (s.sinal && s.viu && agora() - s.viu > 150 && G.torm < 0.3 && (h >= 17 || h < 5) && Math.random() < 0.03) { const q = s.quem; s.quem = null; if (!ataca(q)) s.quem = q; return; }
    if (!bando && C.escuro() && cheira() && !aceso() && G.dia - (S().hiena ?? -9) >= 3 && Math.random() < 0.006) { if (chamaHienas()) aviso('Um riso no escuro. Elas sentiram o cheiro da carne.', 3.5); return; }
    const I = S().imposto; if (!cobra && I && !I.acerto && G.dia >= I.prox && h >= 8 && h < 17 && G.torm < 0.2 && Math.random() < 0.02) vemCobrar();
  }

  // o que quem está preso aqui precisa do lugar (cativos.js)
  const cativos = {
    perto: () => (B() && !eu.sub && feitas('gaiola').filter(p => !C.noCativeiro(p) && dist(p, eu) < 190).sort((a, b) => dist(a, eu) - dist(b, eu))[0]) || null,
    abre: f => { const p = B() && B().pecas.find(p => p.t === 'gaiola' && p.x === f.gx && p.y === f.gy); if (p) { p.aberta = 1; monta(); } }, refaz: () => monta(), estaca: () => B(), existe: (x, y) => feitas('gaiola').some(p => p.x === x && p.y === y), aqui: () => !!B() && !longe(), recado: t => B() && recado(t),
    gole: () => { if (!B()) return false; if (tem1('poco')) return true; const t = feitas('talha').find(t => t.agua > 0.05); if (t) t.agua = Math.max(0, t.agua - 0.08); return !!t; },
    prato: () => { if (!B()) return false; const e = bausDaqui().flatMap(x => x.l.map(y => ({ x, y }))).filter(o => ITENS[o.y.it.id].tipo === 'comida' && !ITENS[o.y.it.id].cru && ITENS[o.y.it.id].fome > 0.08).sort((a, b) => ITENS[a.y.it.id].val - ITENS[b.y.it.id].val)[0]; if (e) tira(e.x, e.y.it.id, 1); return !!e; },
    gente: () => temGente('cavador'), vigia: () => temGente('vigia'), leva: () => leva(), poe: (id, n) => poeNos(bausDaqui(), id, n), chama: id => { const s = PG(); if (!s.sinal && !ataque) Object.assign(s, { sinal: G.dia, viu: 0, presa: id }); },
  };
  // no mapa de papel: a estaca, para achar o caminho de volta
  function mapa(mg, k, cx, cy, rot) {
    if (!B()) return; const x = B().x * k - cx, y = B().y * k - cy; mg.fillStyle = '#2a1a0e'; mg.fillRect(x - 1.5, y - 13, 3, 15); mg.fillStyle = '#c8402e'; mg.beginPath(); mg.moveTo(x + 1, y - 13); mg.lineTo(x + 12, y - 9.5); mg.lineTo(x + 1, y - 6); mg.fill(); rot(mg, 'Meu lugar', x, y + 15, 12);
  }
  return { cativos, opcaoOdete, cobrador, chamaHienas, hienas: () => bando, quemManda, taxa, vemCobrar, cobrando: () => cobra, conversaCobranca, dia, luzes, fala, opcaoTonha, guardas, pessoas: P, riqueza, ataca, quebra, estrago, leva, resolve, visita: () => ataque, feitas, minhaCasa, GENTE, comeca, PROD, dados, passo, interativos, rotulo, usa, martelo, pode, abre, fecha, aberto: () => T.on, guiaParado: () => T.on && !!(T.guia && T.guia.pausa), comoConstruir, falta, diz, passoLista, encaixando, encaixa, larga, fantasma, foco, mapa, noTerreno,
    porqueNaoAqui, cabePeca, pega, monta, tenho, coisas: () => coisas, tela: T, solta, PECAS, barreiros: () => barreiros, aguaEmbaixo, carrega, baus: () => (B() ? bausDaqui() : []), doTipo: t => (B() ? B().pecas.filter(p => p.t === t && !p.obra) : []), desenho: n => IMGS[n] };
}
