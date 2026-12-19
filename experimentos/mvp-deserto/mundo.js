// Rahal, mini teste: o mapa. Lugares, peças, chão de areia pintado pixel a pixel, colisão e o que já foi descoberto.

// o mapa é grande e quase vazio: a região do começo fica no canto noroeste, e o resto é deserto de verdade
// O mapa foi desenhado menor e depois esticado: cada lugar (com tudo o que tem em volta) fica igual por dentro, mas a
// distância entre os lugares dobra. As posições escritas aqui são da planta antiga; estica() leva para o mapa de verdade.
export const K = 2;
export const MW = 20000 * K, MH = 14000 * K;
const PLANTA = {
  poco: { x: 1400, y: 1500, nome: 'Poço' },
  onibus: { x: 2750, y: 1050, nome: 'Posto 7' },
  cisterna: { x: 820, y: 600, nome: 'Cisterna' },
  acampamento: { x: 3850, y: 1480, nome: 'Acampamento' },
  ossada: { x: 1900, y: 2620, nome: 'Ossada' },
  ferrugem: { x: 3560, y: 470, nome: 'Posto da Ferrugem' },
  pedreira: { x: 3240, y: 250, nome: 'Pedreira' },
  salina: { x: 560, y: 2720, nome: 'Salina' },
  cidade: { x: 8400, y: 4300, nome: 'Ponto Final' },
};
// cada lugar leva junto o que está a este raio dele (na planta); a cidade leva tudo o que está dentro da muralha
const RAIO = { poco: 460, onibus: 520, cisterna: 460, acampamento: 540, ossada: 380, ferrugem: 480, pedreira: 320, salina: 650 };
const CID = [6500, 3100, 10300, 5700];
export function estica(x, y) {
  const C = PLANTA.cidade;
  if (x > CID[0] && x < CID[2] && y > CID[1] && y < CID[3]) return [x + C.x * (K - 1), y + C.y * (K - 1)];
  let a = null, md = 1e9;
  for (const [k, r] of Object.entries(RAIO)) { const l = PLANTA[k], d = Math.hypot(x - l.x, y - l.y); if (d < r && d < md) { md = d; a = l; } }
  return a ? [x + a.x * (K - 1), y + a.y * (K - 1)] : [x * K, y * K];
}
const est = ([x, y, ...r]) => [...estica(x, y), ...r];
export const LUGAR = Object.fromEntries(Object.entries(PLANTA).map(([k, l]) => [k, { ...l, x: l.x * K, y: l.y * K }]));
// Minério, pensado para não sobrar: poucos veios, cada um com carga pequena que volta devagar (por dia de jogo).
// O ferro fica longe das lojas ou perto de perigo; o cobre, raro, só onde o Rastejante caça ou no canto mais longe;
// o sal, na salina do sudoeste, longe de tudo. Carregar pesa: a mochila decide quanto vale cada viagem.
const SALINAS0 = [{ x: 560, y: 2720, rx: 470, ry: 250 }];
export const SALINAS = SALINAS0.map(S => { const [x, y] = estica(S.x, S.y); return { ...S, x, y }; });
const VEIOS0 = [
  // ferro (carga 4, volta 1 por dia): a pedreira ao norte, perto da Ferrugem; o leste, perto dos bandidos; o oeste, longe
  ['ferro', 3170, 270], ['ferro', 3330, 215],
  ['ferro', 4190, 1900], ['ferro', 4290, 1580],
  ['ferro', 250, 1720], ['ferro', 380, 1960],
  ['ferro', 3620, 2620],
  // cobre (carga 3, volta 1 a cada dois dias): dentro do território do Rastejante e no canto nordeste
  ['cobre', 1640, 2790], ['cobre', 2240, 2560], ['cobre', 4270, 290],
  // sal (carga 5, volta 1 por dia): a salina
  ['sal', 420, 2650], ['sal', 640, 2610], ['sal', 500, 2840], ['sal', 760, 2800],
];
export const VEIOS = VEIOS0.map(([m, x, y]) => [m, ...estica(x, y)]);
export const MINERIO = {
  ferro: { carga: 4, volta: 1, cada: 1, tempo: 2.6, img: 'veio_ferro', vazio: 'veio_vazio', verbo: 'Minerar ferro' },
  cobre: { carga: 3, volta: 1, cada: 2, tempo: 3.4, img: 'veio_cobre', vazio: 'veio_vazio', verbo: 'Minerar cobre' },
  sal: { carga: 5, volta: 1, cada: 1, tempo: 1.9, img: 'laje_sal', vazio: 'laje_sal', verbo: 'Cortar sal' },
};
const TRILHAS0 = [
  [[1400, 1560], [1800, 1420], [2250, 1240], [2600, 1140], [2780, 1150]],
  [[1380, 1480], [1200, 1150], [1000, 860], [860, 680]],
  [[2960, 1150], [3300, 1300], [3650, 1470], [3780, 1560]],
  [[1420, 1580], [1600, 2000], [1820, 2480]],
  [[2900, 1000], [3150, 780], [3420, 560], [3540, 520]],
  // a estrada velha até o Ponto Final, a primeira cidade de verdade, bem a sudeste
  [[2960, 1150], [3500, 1260], [4500, 1800], [5400, 2350], [6200, 2900], [7000, 3150], [7900, 3220]],
];
// as ruas do Ponto Final: a rua do portal (norte-sul), a rua grande que cruza a praça e as de trás
const RUAS0 = [
  [[7900, 3220], [7900, 4380]],
  [[6850, 4380], [9950, 4380]], [[6950, 3600], [9850, 3600]], [[6950, 5150], [9850, 5150]],
  [[7000, 3600], [7000, 5150]], [[9800, 3600], [9800, 5150]], [[8400, 4560], [8400, 5150]],
];
TRILHAS0.push(...RUAS0);
export const RUAS = RUAS0.map(t => t.map(est));
export const TRILHAS = TRILHAS0.map(t => t.map(est));

let semente = 20261217;
export const sorte = () => ((semente = (semente * 16807) % 2147483647) / 2147483647);
export const entre = (a, b) => a + sorte() * (b - a);

const TRILHAS_E = () => TRILHAS;
// As casas da cidade foram desenhadas pequenas para o tamanho das pessoas: no jogo elas valem o dobro (pixel dobrado).
const DOBRA = ['casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'galpao', 'muro_barro', 'portal'];
function preparaPecas(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  for (const n of DOBRA) {
    const im = IMG[n], p = cen.pecas[n];
    if (!im || !p || p.dobrada) continue;
    const [c, g] = tela(im.width * 2, im.height * 2); g.drawImage(im, 0, 0, c.width, c.height);
    IMG[n] = c; p.pe = [p.pe[0] * 2, p.pe[1] * 2]; p.tam = [c.width, c.height]; p.raio = (p.raio || 0) * 2; p.dobrada = true;
  }
  // o lado da muralha (de cima, só o topo comprido do muro aparece), tirado das cores do muro de barro
  if (!cen.pecas.muro_lado) {
    const [c, g] = tela(52, 236), sorte2 = (k => () => ((k = (k * 16807) % 2147483647) / 2147483647))(77);
    g.fillStyle = '#4a2e1a'; g.fillRect(2, 0, 48, 236);
    g.fillStyle = '#b07a4a'; g.fillRect(4, 2, 44, 232);
    g.fillStyle = '#c99462'; g.fillRect(8, 2, 36, 232);
    g.fillStyle = '#8a5a34'; g.fillRect(40, 2, 8, 232);
    for (let i = 0; i < 40; i++) { g.fillStyle = sorte2() < 0.5 ? '#a26c40' : '#d8a874'; g.fillRect(6 + (sorte2() * 38 | 0), 4 + (sorte2() * 226 | 0), 4, 4); }
    for (let y = 20; y < 236; y += 56) { g.fillStyle = '#8a5a34'; g.fillRect(0, y, 52, 22); g.fillStyle = '#d8a874'; g.fillRect(2, y, 48, 16); g.fillStyle = '#b07a4a'; g.fillRect(2, y + 14, 48, 4); }
    IMG.muro_lado = c; cen.pecas.muro_lado = { tam: [52, 236], pe: [26, 230], raio: 0 };
  }
  // a placa pendurada de cada loja: tábua com o desenho do que vende
  const SIMB = {
    armas: (g) => { g.fillStyle = '#d8dce0'; g.fillRect(22, 10, 6, 30); g.fillStyle = '#5a3a22'; g.fillRect(16, 38, 18, 5); g.fillRect(22, 42, 6, 8); g.fillStyle = '#8a8e92'; g.fillRect(26, 10, 2, 30); },
    utilidades: (g) => { g.fillStyle = '#3a3e42'; g.fillRect(14, 22, 24, 22); g.fillRect(10, 20, 32, 5); g.fillStyle = '#5a5e62'; g.fillRect(16, 26, 6, 14); g.fillStyle = '#c8a46a'; g.fillRect(34, 12, 4, 12); },
    roupas: (g) => { g.fillStyle = '#a63c2c'; g.fillRect(14, 16, 24, 28); g.fillRect(6, 16, 10, 12); g.fillRect(36, 16, 10, 12); g.fillStyle = '#e8d8b0'; g.fillRect(22, 16, 8, 5); g.fillStyle = '#7a2a1e'; g.fillRect(14, 40, 24, 4); },
  };
  for (const [t, f] of Object.entries(SIMB)) {
    if (cen.pecas['placa_' + t]) continue;
    const [c, g] = tela(120, 230);
    g.fillStyle = '#3a2414'; g.fillRect(4, 0, 10, 230); g.fillStyle = '#5a3a22'; g.fillRect(6, 0, 6, 230);   // o poste
    g.fillStyle = '#3a2414'; g.fillRect(4, 10, 100, 8); g.fillStyle = '#6e4e2e'; g.fillRect(4, 11, 98, 5);   // o braço
    g.fillStyle = '#2a1a0e'; g.fillRect(40, 18, 2, 14); g.fillRect(96, 18, 2, 14);   // as correntes
    g.fillStyle = '#2a1a0e'; g.fillRect(28, 30, 84, 64); g.fillStyle = '#8a6038'; g.fillRect(30, 32, 80, 60); g.fillStyle = '#a07448'; g.fillRect(30, 32, 80, 6); g.fillStyle = '#6e4a2a'; g.fillRect(30, 60, 80, 2);
    g.save(); g.translate(44, 36); f(g); g.restore();
    IMG['placa_' + t] = c; cen.pecas['placa_' + t] = { tam: [120, 230], pe: [9, 226], raio: 0 };
  }
}
export function montaMundo(cen, IMG, AREIA, SAL) {
  preparaPecas(cen, IMG);
  const coisas = [];
  function poe(nome, x, y, extra = {}) {
    const p = cen.pecas[nome];
    const c = { tipo: 'peca', nome, x, y, img: IMG[nome], ox: p.pe[0], oy: p.pe[1], raio: p.raio, ...extra };
    coisas.push(c);
    return c;
  }
  const L = PLANTA, RUAS = RUAS0, TRILHAS = TRILHAS0, VEIOS = VEIOS0;
  // Posto 7: o ônibus da Zuleica com barris e caixotes em volta
  poe('onibus', L.onibus.x, L.onibus.y, { caixas: [[-236, -38, 472, 70], [-92, 34, 160, 34]] });
  poe('barril', L.onibus.x + 290, L.onibus.y + 85); poe('barril', L.onibus.x + 335, L.onibus.y + 48);
  poe('caixote', L.onibus.x - 205, L.onibus.y + 85, { usa: 'furto', dono: 'zuleica', alcance: 90, furtadoDia: -1 }); poe('caixote', L.onibus.x - 250, L.onibus.y + 50);
  // o poço
  poe('poco', L.poco.x, L.poco.y, { usa: 'poco', alcance: 120 });
  poe('barril', L.poco.x + 135, L.poco.y + 40); poe('caixote', L.poco.x - 140, L.poco.y + 50);
  // a cisterna, a barraca e a esteira da Dona Celeste
  poe('cisterna', L.cisterna.x, L.cisterna.y, { caixas: [[-82, -30, 84, 36], [12, -20, 98, 44]] });
  coisas.push({ tipo: 'ponto', x: L.cisterna.x - 40, y: L.cisterna.y + 40, usa: 'torneira', alcance: 90 });
  poe('esteira', L.cisterna.x + 250, L.cisterna.y + 50, { usa: 'esteira', alcance: 90, chao: true });
  poe('caixote', L.cisterna.x + 175, L.cisterna.y - 10);
  // acampamento dos bandidos
  const A = L.acampamento;
  poe('tenda', A.x + 30, A.y - 110);
  const fogueira = poe('fogueira', A.x - 20, A.y + 60, { fogo: true });
  poe('barril', A.x + 220, A.y - 60); poe('caixote', A.x - 170, A.y - 80); poe('caixote', A.x - 205, A.y - 40);
  const caixaF = poe('caixa_ferramentas', A.x + 170, A.y + 10, { usa: 'ferramentas', alcance: 105, raio: 0 });
  const jaula = poe('jaula', A.x - 280, A.y + 170, { usa: 'jaula', alcance: 115, caixas: [[-54, -40, 108, 46]] });
  // Posto avançado da Ferrugem: barraca, armaria, barris, caixotes e lampiões
  const F = L.ferrugem;
  poe('tenda', F.x - 160, F.y - 70);
  poe('caixote', F.x + 90, F.y - 40); poe('caixote', F.x + 130, F.y - 10, { usa: 'furto', dono: 'ferrugem', alcance: 90, furtadoDia: -1 }); poe('caixote', F.x + 100, F.y + 20);
  poe('barril', F.x - 260, F.y + 30); poe('barril', F.x + 210, F.y - 60);
  poe('mural', F.x - 30, F.y + 60, { usa: 'mural', alcance: 110 });
  poe('lampiao', F.x - 70, F.y + 120, { luz: true }); poe('lampiao', F.x + 170, F.y + 110, { luz: true });
  // a ossada gigante
  poe('ossada', L.ossada.x, L.ossada.y);
  // ---------- o Ponto Final: praça com poço, o bar A Última Gota ao norte, três barracas ao sul e casas em volta ----------
  // as peças partidas em fundo e frente deixam quem atende ficar entre as duas (ordem = o y usado para ordenar o desenho)
  const C = L.cidade, bar = { x: C.x, y: C.y - 230 };
  poe('bar_fundo', bar.x, bar.y, { ordem: bar.y - 90, caixas: [[-190, -100, 380, 18], [-200, -90, 20, 150], [180, -90, 20, 150]] });
  poe('bar_frente', bar.x, bar.y, { ordem: bar.y - 2, caixas: [[-180, -38, 270, 32]] });
  const mesas = [[bar.x - 120, bar.y + 50], [bar.x + 60, bar.y + 70], [bar.x - 250, bar.y + 150], [bar.x + 240, bar.y + 140]]
    .map(([x, y]) => poe('mesa_bar', x, y));
  poe('poco', C.x, C.y + 90, { usa: 'poco', alcance: 120 });
  // as três lojas: cada uma numa casa de verdade, espalhadas pela cidade, com o balcão na porta (quem vende fica atrás dele)
  const LOJAS_CASA = [['armas', 'galpao', 7450, 4250], ['utilidades', 'casa_chapa', 9450, 4250], ['roupas', 'casa_sobrado', 7450, 5020]];
  const barracas = LOJAS_CASA.map(([t, casa, x, y]) => {
    const pg = cen.pecas[casa], fundoCasa = y - 64;   // a casa logo atrás do balcão
    const pz = { galpao: [-344, -164, 688, 328], casa_chapa: [-212, -144, 424, 280], casa_sobrado: [-292, -152, 528, 304] }[casa];
    const hy = fundoCasa - (pz[1] + pz[3]);
    poe(casa, x, hy, { caixas: [pz] });
    poe('barraca_' + t + '_fundo', x, y, { ordem: y - 50, caixas: [[-86, -52, 172, 8]] });
    poe('barraca_' + t + '_frente', x, y, { ordem: y + 40, caixas: [[-86, 12, 172, 30], [-92, -50, 8, 92], [84, -50, 8, 92]] });
    poe('placa_' + t, x + pz[0] + pz[2] - 40, y + 36, { caixas: [[-8, -6, 16, 12]] });
    void pg;
    return { t, x, y };
  });
  for (const [x, y] of [[C.x - 420, C.y - 40], [C.x + 420, C.y - 40], [C.x - 420, C.y + 250], [C.x + 420, C.y + 250]]) poe('bandeirola', x, y);
  for (const [x, y] of [[C.x - 300, C.y + 60], [C.x + 300, C.y + 60], [C.x - 200, bar.y + 120], [C.x + 220, bar.y + 110], [C.x + 150, C.y + 240], [7800, 4060], [6600, 3180], [5000, 2080]])
    poe('lampiao', x, y, { luz: true });
  poe('barril', bar.x + 230, bar.y - 40); poe('barril', bar.x + 270, bar.y - 10); poe('caixote', bar.x - 250, bar.y - 30);
  poe('caixote', C.x + 520, C.y + 430); poe('barril', C.x - 520, C.y + 420);
  const fogueiraCidade = poe('fogueira', C.x - 160, C.y + 120, { fogo: true });
  // ---------- o resto do Ponto Final: muralha com portal ao norte, quarteirões de casas (só por fora), palmeiras ----------
  const PEGADA = {   // o retângulo que cada casa ocupa no chão (relativo ao pé da peça)
    casa_barro: [-122, -78, 244, 150], casa_chapa: [-106, -72, 212, 140], casa_sobrado: [-146, -76, 264, 152],
    casa_cupula: [-88, -82, 176, 164], galpao: [-172, -82, 344, 164],
  };
  const retDe = c => c.caixas ? c.caixas.map(([bx, by, bw, bh]) => [c.x + bx, c.y + by, bw, bh]) : c.raio ? [[c.x - c.raio, c.y - c.raio * 0.6, c.raio * 2, c.raio * 1.2]] : [];
  const cruza = (a, b, m) => a[0] < b[0] + b[2] + m && b[0] < a[0] + a[2] + m && a[1] < b[1] + b[3] + m && b[1] < a[1] + a[3] + m;
  const naRua = (r, m) => RUAS.some(([[ax, ay], [bx, by]]) => { for (let t = 0; t <= 1; t += 0.01) { const x = ax + (bx - ax) * t, y = ay + (by - ay) * t; if (x > r[0] - m && x < r[0] + r[2] + m && y > r[1] - m && y < r[1] + r[3] + m) return true; } return false; });
  const livre = (r, m = 36) => !naRua(r, 70) && coisas.every(c => Math.abs(c.x - r[0] - r[2] / 2) > r[2] / 2 + 800 || Math.abs(c.y - r[1] - r[3] / 2) > r[3] / 2 + 600 || retDe(c).every(q => !cruza(q, r, m)));
  const praca = (x, y) => ((x - C.x) / 560) ** 2 + ((y - C.y - 100) / 420) ** 2 < 1;
  // a muralha em volta da cidade inteira: o portal ao norte é a única entrada (com dois guardas)
  const MUR = { x0: 6760, x1: 10040, y0: 3300, y1: 5520 };
  poe('portal', 7900, MUR.y0, { caixas: [[-304, -44, 88, 88], [216, -44, 88, 88]] });
  for (let x = MUR.x0 + 224; x <= MUR.x1 - 224 + 1; x += 448) {
    if (Math.abs(x - 7900) > 600) poe('muro_barro', x, MUR.y0, { caixas: [[-224, -24, 448, 46]] });
    poe('muro_barro', x, MUR.y1, { caixas: [[-224, -24, 448, 46]] });
  }
  for (const x of [MUR.x0 - 26, MUR.x1 + 26]) for (let y = MUR.y0 + 230; y <= MUR.y1 + 10; y += 224) poe('muro_lado', x, y, { caixas: [[-26, -226, 52, 228]] });
  // as casas: o dobro do tamanho de antes, poucas e grandes, sempre fora das ruas (para ninguém ficar preso)
  const PEGADA2 = Object.fromEntries(Object.entries(PEGADA).map(([k, [a, b, c, d]]) => [k, [a * 2, b * 2, c * 2, d * 2]]));
  const TIPOS = ['casa_barro', 'casa_barro', 'casa_chapa', 'casa_sobrado', 'casa_cupula', 'casa_cupula', 'galpao'];
  for (let y = 3780; y <= 5420; y += 300) for (let x = 7000; x <= 9900; x += 330) {
    const px = x + entre(-50, 50), py = y + entre(-40, 40);
    if (praca(px, py)) continue;
    for (const tipo of [TIPOS[sorte() * TIPOS.length | 0], 'casa_cupula']) {
      const pg = PEGADA2[tipo], r = [px + pg[0], py + pg[1], pg[2], pg[3]];
      if (r[0] < MUR.x0 + 70 || r[0] + r[2] > MUR.x1 - 70 || r[1] < MUR.y0 + 60 || r[1] + r[3] > MUR.y1 - 60 || !livre(r, 60)) continue;
      poe(tipo, px, py, { caixas: [pg] });
      if (sorte() < 0.45) {   // um barril ou caixote do lado da porta
        const dx = entre(-pg[2] / 2 + 30, pg[2] / 2 - 30), q = [px + dx - 30, py + pg[1] + pg[3] + 10, 60, 40];
        if (livre(q, 10)) poe(sorte() < 0.5 ? 'barril' : 'caixote', px + dx, py + pg[1] + pg[3] + 30);
      }
      break;
    }
  }
  // caixas d'água, palmeiras e lampiões nas ruas
  for (const [x, y] of [[7300, 3800], [9500, 4900], [8800, 3450], [7250, 5000]]) {
    const r = [x - 36, y - 36, 72, 72];
    if (livre(r)) poe('caixa_dagua', x, y, { raio: 0, caixas: [[-33, -33, 6, 6], [27, -33, 6, 6], [-33, 27, 6, 6], [27, 27, 6, 6]] });
  }
  for (let k = 0, t = 0; k < 22 && t < 400; t++) {
    const pr = k < 7, a = sorte() * 6.283;
    const x = pr ? C.x + Math.cos(a) * 600 : entre(6900, 9900), y = pr ? C.y + 100 + Math.sin(a) * 450 : entre(3450, 5300);
    if (!livre([x - 16, y - 10, 32, 20], 24)) continue;
    poe('palmeira', x, y); k++;
  }
  for (const [[ax, ay], [bx, by]] of RUAS) {
    const n = Math.floor(Math.hypot(bx - ax, by - ay) / 460);
    for (let i = 1; i <= n; i++) {
      const t = i / (n + 1), lado = i % 2 ? 1 : -1, hor = Math.abs(by - ay) < 10;
      const x = ax + (bx - ax) * t + (hor ? 0 : lado * 96), y = ay + (by - ay) * t + (hor ? lado * 80 : 0);
      if (!praca(x, y) && livre([x - 14, y - 10, 28, 20], 20)) poe('lampiao', x, y, { luz: true });
    }
  }
  poe('lampiao', 7900 - 175, 3350, { luz: true }); poe('lampiao', 7900 + 175, 3350, { luz: true });

  // lampiões ao longo das trilhas (acendem à noite)
  const LAMP0 = [[1530, 1440], [2560, 1160], [2990, 1110], [990, 730], [640, 660], [2050, 1310], [1150, 1080], [1760, 2430], [3460, 1360]];
  LAMP0.forEach(([x, y]) => poe('lampiao', x, y, { luz: true }));
  const lampioes = coisas.filter(c => c.nome === 'lampiao');
  // montes de ferro velho
  const MONTES = [[700, 1100], [1900, 700], [3300, 800], [2300, 1800], [1100, 2050], [2600, 2400], [3400, 2200], [500, 2500],
    [3980, 1700], [4120, 1200], [2150, 2780], [3000, 520], [420, 320], [1600, 360], [5600, 2700], [7100, 3000], [9300, 5200], [6300, 4300]]
    .map(([x, y], i) => poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: i, vazioDia: -1, brilho: sorte() * 3 }));
  // veios de minério e a salina
  const veios = VEIOS.map(([min, x, y], i) => poe(MINERIO[min].img, x, y, { usa: 'veio', min, n: i, carga: MINERIO[min].carga, alcance: 110 }));
  for (let k = 0; k < 14; k++) { const a = sorte() * 6.28, d = 60 + sorte() * 260; poe('sal', L.salina.x + Math.cos(a) * d, L.salina.y + Math.sin(a) * d * 0.5, { chao: true }); }
  // pedras, arbustos e sal, espalhados sem cair em cima dos lugares e das trilhas
  const longe = (x, y, d) => coisas.every(c => Math.hypot(c.x - x, c.y - y) > d + (c.raio || 40)) &&
    Object.values(L).every(l => Math.hypot(l.x - x, l.y - y) > 330) && !(x > 6600 && x < 10200 && y > 3150 && y < 5600) &&
    TRILHAS.every(t => t.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 130));
  for (const [x, y] of [[300, 1300], [2050, 980], [3600, 620], [1000, 2650], [4100, 2600], [2950, 1820], [620, 200], [3300, 2700], [4200, 400]])
    if (longe(x, y, 60)) poe('pedra_grande', x, y);
  const EXTRA = { sal: { chao: true }, arbusto: { usa: 'galho', alcance: 95 } };
  const espalha = (nome, n, d, x0 = 80, y0 = 220, x1 = MW - 80, y1 = MH - 40) => { for (let i = 0, t = 0; i < n && t < 3000; t++) { const x = entre(x0, x1), y = entre(y0, y1); if (longe(x, y, d)) { poe(nome, x, y, { ...(EXTRA[nome] || {}), galhoDia: -1 }); i++; } } };
  espalha('pedra_pequena', 34, 90); espalha('arbusto', 30, 110); espalha('sal', 18, 80);
  espalha('arbusto', 22, 110, 200, 300, 4600, 3000);   // mais galho seco perto do começo e da estrada
  espalha('arbusto', 12, 110, 5200, 3000, 6600, 6000);

  // da planta para o mapa de verdade: cada coisa vai junto com o seu lugar
  const muda = o => { const [x, y] = estica(o.x, o.y); if (o.ordem !== undefined) o.ordem += y - o.y; o.x = x; o.y = y; };
  coisas.forEach(muda); muda(bar); barracas.forEach(muda);
  // o deserto entre os lugares ficou maior: mais pedra, arbusto e sal para ele não ficar vazio (com o mapa de verdade)
  const LUG = Object.values(LUGAR), TR = TRILHAS_E(), CC = [...estica(CID[0] + 1, CID[1] + 1), ...estica(CID[2] - 1, CID[3] - 1)];
  const longe2 = (x, y, d) => coisas.every(c => Math.abs(c.x - x) > d + 200 || Math.abs(c.y - y) > d + 200 || Math.hypot(c.x - x, c.y - y) > d + (c.raio || 40)) &&
    LUG.every(l => Math.hypot(l.x - x, l.y - y) > 600) && !(x > CC[0] - 100 && x < CC[2] + 100 && y > CC[1] - 100 && y < CC[3] + 100) &&
    TR.every(t => t.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 160));
  const espalha2 = (nome, n, d, x0 = 80, y0 = 260, x1 = MW - 80, y1 = MH - 40) => { for (let i = 0, t = 0; i < n && t < 6000; t++) { const x = entre(x0, x1), y = entre(y0, y1); if (longe2(x, y, d)) { poe(nome, x, y, { ...(EXTRA[nome] || {}), galhoDia: -1 }); i++; } } };
  espalha2('pedra_pequena', 100, 90); espalha2('arbusto', 80, 110); espalha2('sal', 50, 80); espalha2('pedra_grande', 26, 140);
  espalha2('arbusto', 50, 110, 300, 400, 9400, 6200);   // galho seco perto do começo e da estrada

  const chao = criaChao(coisas.filter(c => c.nome === 'sal'), AREIA, SAL);
  const mapa = chao.mapa;
  return { coisas, MONTES, lampioes, fogueira, caixaF, chao, mapa, veios, jaula, bar, barracas, mesas, fogueiraCidade };
}

// ---------- o chão em pedaços: cada pedaço de 512×512 é pintado pixel a pixel só quando a câmera chega perto ----------
const CH = 512;
const hash = (x, y) => { let h = (x * 374761393 + y * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
function criaChao(sais, AREIA, SAL) {
  const G = 64, gw = Math.ceil(MW / G) + 2, gh = Math.ceil(MH / G) + 2;
  const grade = () => { const a = new Float32Array(gw * gh); for (let i = 0; i < a.length; i++) a[i] = sorte(); return a; };
  const g1 = grade(), g2 = grade();
  const ruido = (a, x, y, esc) => {
    const fx = x / esc, fy = y / esc, ix = Math.floor(fx), iy = Math.floor(fy), tx = fx - ix, ty = fy - iy;
    const sx = tx * tx * (3 - 2 * tx), sy = ty * ty * (3 - 2 * ty);
    const i0 = (iy % (gh - 1)) * gw + (ix % (gw - 1));
    const v00 = a[i0], v10 = a[i0 + 1], v01 = a[i0 + gw], v11 = a[i0 + gw + 1];
    return (v00 + (v10 - v00) * sx) + ((v01 + (v11 - v01) * sx) - (v00 + (v10 - v00) * sx)) * sy;
  };
  const mist = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const T = [mist(AREIA[1], AREIA[2], 0.35), mist(AREIA[1], AREIA[2], 0.72), mist(AREIA[1], AREIA[2], 0.86), AREIA[2], mist(AREIA[2], AREIA[3], 0.4), mist(AREIA[2], AREIA[3], 0.7)];
  const SEG = [];   // trechos das trilhas, com a caixa de cada um (para achar só os que passam perto de um pedaço)
  for (const Tr of TRILHAS) for (let i = 0; i < Tr.length - 1; i++) { const [ax, ay] = Tr[i], [bx, by] = Tr[i + 1]; SEG.push({ ax, ay, bx, by, x0: Math.min(ax, bx) - 140, x1: Math.max(ax, bx) + 140, y0: Math.min(ay, by) - 140, y1: Math.max(ay, by) + 140 }); }
  // o tom da duna num ponto (sem os detalhes): serve para o pedaço e para o mapa de papel
  const duna = (x, y) => ruido(g1, x, y * 1.7, 340) * 0.75 + ruido(g2, x, y * 1.5, 110) * 0.25;
  const salina = (x, y) => { let k = -1; for (const S of SALINAS) { const sx = (x - S.x) / S.rx, sy = (y - S.y) / S.ry, ds = Math.sqrt(sx * sx + sy * sy); if (ds < 1.15) k = Math.max(k, 1 - ds + (ruido(g2, x, y, 40) - 0.5) * 0.7); } return k; };
  // um trabalho de pintura: começa com as contas do pedaço; as linhas de pixel são pintadas aos poucos
  function comeca(ci, cj) {
    const x0 = ci * CH, y0 = cj * CH, c = document.createElement('canvas'); c.width = CH; c.height = CH;
    const g = c.getContext('2d'), im = g.createImageData(CH, CH);
    const segs = SEG.filter(q => q.x1 > x0 && q.x0 < x0 + CH && q.y1 > y0 && q.y0 < y0 + CH);
    const TG = 8, tw = CH / TG + 2, dt = new Float32Array(tw * tw);
    for (let j = 0; j < tw; j++) for (let i = 0; i < tw; i++) {   // distância até a trilha, numa grade grossa
      const x = x0 + i * TG, y = y0 + j * TG; let m = 1e9;
      for (const q of segs) { const dx = q.bx - q.ax, dy = q.by - q.ay, t = Math.max(0, Math.min(1, ((x - q.ax) * dx + (y - q.ay) * dy) / (dx * dx + dy * dy))); m = Math.min(m, Math.hypot(x - q.ax - dx * t, y - q.ay - dy * t)); }
      dt[j * tw + i] = m;
    }
    const temSal = SALINAS.some(S => x0 < S.x + S.rx * 1.2 && x0 + CH > S.x - S.rx * 1.2 && y0 < S.y + S.ry * 1.2 && y0 + CH > S.y - S.ry * 1.2);
    return { ci, cj, x0, y0, c, g, im, d: im.data, segs, TG, tw, dt, temSal, py: 0 };
  }
  function linha(J) {
    const { x0, y0, d, segs, TG, tw, dt, temSal } = J, py = J.py++, y = y0 + py;
    for (let px = 0; px < CH; px++) {
      const x = x0 + px, du = duna(x, y);
      let tom = du < 0.33 ? 2 : du < 0.6 ? 3 : 4;
      const onda = Math.sin(x * 0.035 + y * 0.1 + du * 18);   // marcas finas de vento
      if (onda > 0.985) tom = Math.max(1, tom - 1);
      else if (onda > 0.955 && onda < 0.97) tom = Math.min(5, tom + 1);
      const r = hash(x, y);
      if (r < 0.012) tom = Math.min(5, tom + 1); else if (r < 0.02) tom = Math.max(1, tom - 1);
      if (segs.length) {
        const fx = px / TG, fy = py / TG, ix = fx | 0, iy = fy | 0, kx = fx - ix, ky = fy - iy, k = iy * tw + ix;
        const tr = (dt[k] * (1 - kx) + dt[k + 1] * kx) * (1 - ky) + (dt[k + tw] * (1 - kx) + dt[k + tw + 1] * kx) * ky;
        if (tr < 40 + ruido(g2, x, y, 30) * 18) tom = r < 0.06 ? 1 : 2;   // trilha batida
      }
      if (r > 0.9994) tom = 0;                                         // pedrinha escura
      let cor = T[tom];
      if (temSal) {   // salina: crosta branca rachada em placas, que se desfaz em areia nas bordas
        const k = salina(x, y);
        if (k > 0.12) {
          const n = ruido(g1, x * 3, y * 3, 60);
          const racha = Math.abs(Math.sin(x * 0.043 + n * 7)) < 0.035 || Math.abs(Math.sin(y * 0.071 + x * 0.018 + n * 6)) < 0.04;
          cor = racha ? SAL[1] : k > 0.35 ? (r < 0.5 ? SAL[3] : SAL[2]) : mist(T[tom], SAL[2], 0.55);
        }
      }
      const i = (py * CH + px) * 4;
      d[i] = cor[0]; d[i + 1] = cor[1]; d[i + 2] = cor[2]; d[i + 3] = 255;
    }
  }
  function termina(J) {
    const { g, x0, y0, segs } = J;
    g.putImageData(J.im, 0, 0);
    g.fillStyle = `rgb(${mist(AREIA[1], AREIA[2], 0.45).join(',')})`;   // pegadas velhas nas trilhas
    for (const q of segs) {
      const n = Math.hypot(q.bx - q.ax, q.by - q.ay) / 26;
      for (let k = 0; k < n; k++) { const t = k / n, x = Math.round(q.ax + (q.bx - q.ax) * t), y = Math.round(q.ay + (q.by - q.ay) * t + (k % 2 ? 7 : -7)); if (x > x0 - 8 && x < x0 + CH && y > y0 - 8 && y < y0 + CH) g.fillRect(x - x0, y - y0, 5, 3); }
    }
    g.fillStyle = `rgb(${SAL[1].join(',')})`;                       // crostas de sal em volta das pedras de sal
    for (const sl of sais) {
      if (sl.x < x0 - 80 || sl.x > x0 + CH + 80 || sl.y < y0 - 50 || sl.y > y0 + CH + 50) continue;
      for (let k = 0; k < 60; k++) {
        const a = hash(sl.x + k, sl.y) * 6.28, dd = hash(sl.y + k, sl.x) * 60;
        g.fillRect(Math.round(sl.x + Math.cos(a) * dd) - x0, Math.round(sl.y + Math.sin(a) * dd * 0.5) - y0, 2 + (hash(k, sl.x) * 3 | 0), 1 + (hash(sl.y, k) * 2 | 0));
      }
    }
    J.im = J.d = null;
    return J.c;
  }
  let job = null;
  const cache = new Map(), NX = Math.ceil(MW / CH), NY = Math.ceil(MH / CH);
  function guarda(k, c) { cache.set(k, c); if (cache.size > 56) cache.delete(cache.keys().next().value); }
  function pedaco(ci, cj) {   // precisa agora: pinta de uma vez (raro, porque o chão é preparado antes)
    const k = cj * NX + ci;
    let c = cache.get(k);
    if (c) { cache.delete(k); cache.set(k, c); return c; }   // o mais usado vai para o fim (o mais antigo sai primeiro)
    const J = job && job.ci === ci && job.cj === cj ? job : comeca(ci, cj);
    pedaco.urgentes = (pedaco.urgentes || 0) + 1;
    if (J === job) job = null;
    while (J.py < CH) linha(J);
    c = termina(J); guarda(k, c);
    return c;
  }
  // mapa de papel: a duna, as trilhas e a salina numa amostra grossa do mundo inteiro
  const PW = 1000, PH = 700;   // o mapa tem resolução para o zoom de perto
  const mapa = document.createElement('canvas'); mapa.width = PW; mapa.height = PH;
  {
    const mg = mapa.getContext('2d'), im = mg.createImageData(PW, PH), d = im.data, kx = MW / PW, ky = MH / PH;
    for (let j = 0; j < PH; j++) for (let i = 0; i < PW; i++) {
      const x = (i + 0.5) * kx, y = (j + 0.5) * ky, du = duna(x, y);
      let cor = T[du < 0.33 ? 2 : du < 0.6 ? 3 : 4];
      if (salina(x, y) > 0.2) cor = SAL[2];
      const p = (j * PW + i) * 4; d[p] = cor[0]; d[p + 1] = cor[1]; d[p + 2] = cor[2]; d[p + 3] = 255;
    }
    mg.putImageData(im, 0, 0);
    mg.strokeStyle = `rgb(${T[1].join(',')})`; mg.lineWidth = 3;
    for (const q of SEG) { mg.beginPath(); mg.moveTo(q.ax / kx, q.ay / ky); mg.lineTo(q.bx / kx, q.by / ky); mg.stroke(); }
    mg.globalCompositeOperation = 'multiply'; mg.fillStyle = '#e8d8b0'; mg.fillRect(0, 0, PW, PH);
  }
  return {
    mapa,
    // desenha um retângulo do mundo no contexto, juntando os pedaços que ele cruza
    desenha(g, sx, sy, w, h, dx, dy) {
      for (let cj = Math.max(0, Math.floor(sy / CH)); cj <= Math.min(NY - 1, Math.floor((sy + h - 1) / CH)); cj++)
        for (let ci = Math.max(0, Math.floor(sx / CH)); ci <= Math.min(NX - 1, Math.floor((sx + w - 1) / CH)); ci++) {
          const ax = Math.max(sx, ci * CH), ay = Math.max(sy, cj * CH), bx = Math.min(sx + w, (ci + 1) * CH), by = Math.min(sy + h, (cj + 1) * CH);
          if (bx > ax && by > ay) g.drawImage(pedaco(ci, cj), ax - ci * CH, ay - cj * CH, bx - ax, by - ay, dx + ax - sx, dy + ay - sy, bx - ax, by - ay);
        }
    },
    // nas horas livres, pinta um pedaço que ainda falta perto de (x, y): andando, o chão já está pronto quando chega
    prepara(x, y, raio = 2, ms = 4) {
      const t0 = performance.now();
      while (performance.now() - t0 < ms) {
        if (!job) {
          const ci0 = Math.floor(x / CH), cj0 = Math.floor(y / CH);
          busca: for (let r = 0; r <= raio; r++) for (let cj = cj0 - r; cj <= cj0 + r; cj++) for (let ci = ci0 - r; ci <= ci0 + r; ci++) {
            if (ci < 0 || cj < 0 || ci >= NX || cj >= NY || cache.has(cj * NX + ci)) continue;
            job = comeca(ci, cj); break busca;
          }
          if (!job) return false;
        }
        for (let n = 0; n < 16 && job.py < CH; n++) linha(job);
        if (job.py >= CH) { guarda(job.cj * NX + job.ci, termina(job)); job = null; }
      }
      return true;
    },
    pronto: (x, y) => cache.has(Math.floor(y / CH) * NX + Math.floor(x / CH)),
    urgentes: () => pedaco.urgentes || 0,
  };
}

export function empurra(p, coisas, gente, R = 16) {
  for (const c of coisas) {
    if (c.chao || c.tipo !== 'peca' || Math.abs(c.x - p.x) > 320 || Math.abs(c.y - p.y) > 220) continue;
    if (c.caixas) {
      for (const [bx, by, bw, bh] of c.caixas) {
        const x0 = c.x + bx - R, x1 = c.x + bx + bw + R, y0 = c.y + by - R * 0.6, y1 = c.y + by + bh + R * 0.6;
        if (p.x > x0 && p.x < x1 && p.y > y0 && p.y < y1) {
          const m = [p.x - x0, x1 - p.x, p.y - y0, y1 - p.y], k = m.indexOf(Math.min(...m));
          if (k === 0) p.x = x0; else if (k === 1) p.x = x1; else if (k === 2) p.y = y0; else p.y = y1;
        }
      }
    } else if (c.raio) {
      const rx = c.raio + R, ry = (c.raio + R) * 0.55, dx = (p.x - c.x) / rx, dy = (p.y - c.y) / ry, d = Math.hypot(dx, dy);
      if (d < 1 && d > 0.0001) { p.x = c.x + dx / d * rx; p.y = c.y + dy / d * ry; }
    }
  }
  for (const o of gente) {
    if (o === p || o.caido || o.oculto) continue;
    const dx = p.x - o.x, dy = (p.y - o.y) * 1.8, d = Math.hypot(dx, dy), min = (o.raioP || 15) + (p.raioP || 15);
    if (d < min && d > 0.001) { p.x = o.x + dx / d * min; p.y = o.y + dy / d * min / 1.8; }
  }
  p.x = Math.max(40, Math.min(MW - 40, p.x)); p.y = Math.max(190, Math.min(MH - 12, p.y));
}

// o que já foi visto, numa grade de 200 em 200 pixels (para o mapa de papel)
export const CEL = 200, GW = Math.ceil(MW / CEL), GH = Math.ceil(MH / CEL);
export function descobre(visto, x, y, raio = 520) {
  const c0 = Math.max(0, Math.floor((x - raio) / CEL)), c1 = Math.min(GW - 1, Math.floor((x + raio) / CEL));
  const r0 = Math.max(0, Math.floor((y - raio) / CEL)), r1 = Math.min(GH - 1, Math.floor((y + raio) / CEL));
  for (let cy = r0; cy <= r1; cy++) for (let cx = c0; cx <= c1; cx++)
    if (Math.hypot(cx * CEL + CEL / 2 - x, (cy * CEL + CEL / 2 - y) * 1.2) < raio) visto[cy * GW + cx] = 1;
}
