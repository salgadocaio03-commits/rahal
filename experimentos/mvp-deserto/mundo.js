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
// v46: os lugares do começo se espalharam (estavam espremidos no canto de cima à esquerda). Cada lugar vai inteiro, com o que
// tem em volta (o raio dele); o que fica solto no deserto (sucata, veios, pedras, bichos) fica onde estava. As trilhas são refeitas.
const NOVO = { poco: [1800, 2300], cisterna: [1000, 700], onibus: [3300, 1300], acampamento: [5000, 2600], ferrugem: [5600, 800], pedreira: [5000, 350], salina: [900, 5200], ossada: [2900, 4300] };
function lugarDe(x, y) {
  let a = null, md = 1e9;
  for (const [k, r] of Object.entries(RAIO)) { const l = PLANTA[k], d = Math.hypot(x - l.x, y - l.y); if (d < r && d < md) { md = d; a = k; } }
  return a;
}
const naCidade = (x, y) => x > CID[0] && x < CID[2] && y > CID[1] && y < CID[3];
export function esticaVelha(x, y) {   // como era até a v45 (os saves antigos são convertidos com ela)
  const C = PLANTA.cidade;
  if (naCidade(x, y)) return [x + C.x * (K - 1), y + C.y * (K - 1)];
  const k = lugarDe(x, y), a = k && PLANTA[k];
  return a ? [x + a.x * (K - 1), y + a.y * (K - 1)] : [x * K, y * K];
}
export function estica(x, y) {
  const C = PLANTA.cidade;
  if (naCidade(x, y)) return [x + C.x * (K - 1), y + C.y * (K - 1)];
  const k = lugarDe(x, y);
  if (!k) return [x * K, y * K];
  const a = PLANTA[k], n = NOVO[k] || [a.x, a.y];
  return [x - a.x + n[0] * K, y - a.y + n[1] * K];
}
// um ponto do mapa de verdade como era na v45 para onde ele foi na v46 (para converter os saves)
export function migraV46(x, y) {
  let best = null, md = 1e9;
  for (const [k, r] of Object.entries(RAIO)) { const l = PLANTA[k], d = Math.hypot(x - l.x * K, y - l.y * K) ; if (d < r && d < md) { md = d; best = k; } }
  if (!best) return [x, y];
  const l = PLANTA[best], n = NOVO[best];
  return [x + (n[0] - l.x) * K, y + (n[1] - l.y) * K];
}
export const MUDOU = Object.entries(NOVO).map(([k, n]) => ({ de: [PLANTA[k].x * K, PLANTA[k].y * K], para: [n[0] * K, n[1] * K] }));
const est = ([x, y, ...r]) => [...estica(x, y), ...r];
export const LUGAR = Object.fromEntries(Object.entries(PLANTA).map(([k, l]) => { const [x, y] = estica(l.x, l.y); return [k, { ...l, x, y }]; }));
// ---------- o leste e o sul (v42): lugares novos, escritos já no mapa de verdade ----------
// a Vila do Trilho na linha do trem velho, o oásis ao sul dela, a Estação Velha no fim dos trilhos
// e os túneis debaixo da estação (num canto vazio do mapa: só se chega pela boca do túnel)
Object.assign(LUGAR, {
  vila: { x: 24400, y: 8600, nome: 'Vila do Trilho' },
  oasis: { x: 21800, y: 14000, nome: 'Oásis da Palmeira Torta' },
  estacao: { x: 28600, y: 12000, nome: 'Estação Velha' },
  tuneis: { x: 31600, y: 21400, nome: 'Túneis da Estação' },
});
// v49 (Carga e máquinas): o Posto da Guilda das Caravanas, ao sul do oásis, e o Cemitério de Naves, no fundo do mar seco
Object.assign(LUGAR, {
  guilda: { x: 19000, y: 18600, nome: 'Posto da Guilda' },
  naves: { x: 17000, y: 24200, nome: 'Cemitério de Naves' },
});
// as naves tombadas do cemitério: onde ficam e para que lado deitaram (o raio é para não pôr nada em cima)
export const NAVES = [[16300, 23500], [17900, 24000], [16700, 25000], [18300, 25300], [15500, 24600]];
export const MURALHA = { x0: 6760, x1: 10040, y0: 3300, y1: 5520, portal: 7900 };   // a muralha do Ponto Final (o portal fica no lado de cima)
export const TUNEL = { box: [30400, 20400, 39600, 27600], boca: { x: 28950, y: 12230 }, chega: { x: 31300, y: 21420 } };
// onde os pés podem pisar lá embaixo: salas e corredores (cada corredor entra um pouco nas salas que liga)
export const SALAS = [
  [31020, 21060, 1160, 630],    // a entrada, com a escada
  [32140, 21300, 1420, 150],    // corredor com trilho
  [33520, 20860, 1660, 1130],   // o salão das Correntes, com as jaulas
  [34220, 21950, 220, 1420],    // a descida
  [33320, 23360, 2160, 1430],   // o pátio do Capataz
  [35440, 23860, 820, 430],     // a sala do cofre
];
// v45: por dentro das lojas e do bar. Ficam no escuro da rocha dos túneis, embaixo e longe das salas de lá e uma da outra
// (mais de meia tela de distância, para não aparecer a vizinha), na camada eu.sub.
// sala = o chão onde se anda; porta = onde fica a porta lá fora (preenchida em montaMundo, no mapa de verdade)
export const CASAS = [
  { id: 'armas', nome: 'Forja do Bento', sala: [31500, 25900, 820, 480], porta: null },
  { id: 'utilidades', nome: 'casa do Seu Lauro', sala: [33600, 25900, 820, 480], porta: null },
  { id: 'roupas', nome: 'casa da Dona Íris', sala: [35700, 25900, 820, 480], porta: null },
  { id: 'bar', nome: 'A Última Gota', sala: [37700, 25900, 900, 640], porta: null },
  // v47: a sua casa (a da porta azul), por dentro: cama, baú, bancada, mesa e o buraco do telhado
  { id: 'casa', nome: 'Sua casa', sala: [37000, 24500, 720, 460], porta: null },
];
const SALAS_E_CASAS = [...SALAS, ...CASAS.map(c => c.sala)];
export const casaEm = (x, y) => CASAS.find(({ sala: [a, b, w, h] }) => x >= a - 40 && x <= a + w + 40 && y >= b - 60 && y <= b + h + 60) || null;
export const chaoSala = ([x, y, w, h]) => [x - 16, y - 60, w + 32, h + 70];
// o trilho do trem, do muro do Ponto Final até a Estação Velha (passa pela Vila do Trilho)
export const FERRO = [[18600, 8800], [21000, 8900], [23800, 8800], [24900, 8900], [26300, 9900], [27500, 11100], [28200, 11750]];
export const OASIS = { x: 21800, y: 14000, rx: 300, ry: 165 };
export const dentroTunel = (x, y, m = 0) => { const B = TUNEL.box; return x > B[0] - m && x < B[2] + m && y > B[1] - m && y < B[3] + m; };
const distSeg = (x, y, [ax, ay], [bx, by]) => { const dx = bx - ax, dy = by - ay, t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy))); return Math.hypot(x - ax - dx * t, y - ay - dy * t); };
const pertoFerro = (x, y, d) => FERRO.some((p, i) => i && distSeg(x, y, FERRO[i - 1], p) < d);
const TRILHAS_R = [
  [[16300, 7520], [17400, 7300], [18800, 7250], [20500, 7700], [22500, 8300], [23900, 8600]],   // do portal à vila
  [[24000, 8900], [23200, 10500], [22400, 12300], [21950, 13700]],                                // da vila ao oásis
  FERRO.slice(3),                                                                                  // da vila à estação, pelos trilhos
  [[21700, 14250], [21100, 15700], [20200, 17200], [19300, 18300]],                               // v49: do oásis ao Posto da Guilda
  [[18800, 18900], [18300, 20600], [17700, 22300], [17200, 23300]],                               // v49: da Guilda ao Cemitério de Naves
];
// Minério, pensado para não sobrar: poucos veios, cada um com carga pequena que volta devagar (por dia de jogo).
// O ferro fica longe das lojas ou perto de perigo; o cobre, raro, só onde o Rastejante caça ou no canto mais longe;
// o sal, na salina do sudoeste, longe de tudo. Carregar pesa: a mochila decide quanto vale cada viagem.
const SALINAS0 = [{ x: 560, y: 2720, rx: 470, ry: 250 },
  // v46: mais três salinas, longe de tudo (o sal das lajes vale a viagem)
  { x: 12000, y: 10600, rx: 560, ry: 270 }, { x: 4800, y: 11200, rx: 430, ry: 220 }, { x: 17200, y: 8200, rx: 400, ry: 210 }];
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
  // v46 (sempre no fim da lista: o save guarda a carga pela ordem): veios soltos no deserto grande e as lajes das salinas novas
  ['ferro', 9800, 8800], ['ferro', 15200, 2200], ['ferro', 6200, 7600], ['ferro', 13000, 12800], ['ferro', 1600, 9400],
  ['cobre', 18600, 9000], ['cobre', 3000, 8800], ['cobre', 13600, 13000],
  ['sal', 11850, 10550], ['sal', 12150, 10680], ['sal', 4750, 11150], ['sal', 17150, 8250],
];
export const VEIOS = VEIOS0.map(([m, x, y]) => [m, ...estica(x, y)]);
export const MINERIO = {
  ferro: { carga: 4, volta: 1, cada: 2, tempo: 2.6, img: 'veio_ferro', vazio: 'veio_vazio', verbo: 'Minerar ferro' },
  cobre: { carga: 3, volta: 1, cada: 3, tempo: 3.4, img: 'veio_cobre', vazio: 'veio_vazio', verbo: 'Minerar cobre' },
  sal: { carga: 5, volta: 1, cada: 2, tempo: 1.9, img: 'laje_sal', vazio: 'laje_sal', verbo: 'Cortar sal' },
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
// v46: as trilhas entre os lugares que se espalharam, refeitas no mapa de verdade: das mesmas pontas, com curva leve
function curva(t, k) {
  const [ax, ay] = estica(...t[0]), [bx, by] = estica(...t[t.length - 1]), L = Math.hypot(bx - ax, by - ay), n = Math.max(3, Math.round(L / 700));
  const nx = -(by - ay) / L, ny = (bx - ax) / L, amp = Math.min(900, L * 0.09) * (k % 2 ? 1 : -1);
  const pts = [];
  for (let i = 0; i <= n; i++) { const u = i / n, b = Math.sin(u * Math.PI) * amp + Math.sin(u * Math.PI * 3 + k) * Math.min(160, L * 0.02) * Math.sin(u * Math.PI); pts.push([Math.round(ax + (bx - ax) * u + nx * b), Math.round(ay + (by - ay) * u + ny * b)]); }
  return pts;
}
export const TRILHAS = [...TRILHAS0.map((t, k) => k < 6 ? curva(t, k) : t.map(est)), ...TRILHAS_R];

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
    casa: (g) => { g.fillStyle = '#e8c860'; g.fillRect(8, 22, 12, 12); g.fillStyle = '#8a6038'; g.fillRect(12, 26, 4, 4); g.fillStyle = '#e8c860'; g.fillRect(20, 26, 22, 4); g.fillRect(34, 30, 4, 8); g.fillRect(40, 30, 4, 6); g.fillStyle = '#3c6ea0'; g.fillRect(14, 42, 24, 6); },
    bar: (g) => { g.fillStyle = '#e8d8b0'; g.fillRect(12, 14, 22, 30); g.fillStyle = '#c8a046'; g.fillRect(14, 22, 18, 20); g.fillStyle = '#e8d8b0'; g.fillRect(34, 20, 6, 4); g.fillRect(38, 20, 4, 16); g.fillRect(34, 32, 6, 4); g.fillStyle = '#fff8e0'; g.fillRect(12, 10, 22, 6); },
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
// peças novas feitas aqui mesmo (v42): esqueleto, boca do túnel, escada, cofre
function pecasNovas(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  const R = (g, cor, x, y, w, h) => { g.fillStyle = cor; g.fillRect(x, y, w, h); };
  if (!cen.pecas.esqueleto) {   // ossos deitados na areia, de lado: crânio, costelas, braço estendido
    const [c, g] = tela(120, 44), osso = '#e8dcc0', som = '#a89878', esc = '#3a2a1e';
    R(g, som, 14, 24, 18, 14); R(g, osso, 12, 20, 18, 14); R(g, esc, 16, 24, 4, 4); R(g, esc, 23, 24, 4, 4); R(g, esc, 19, 30, 6, 2);   // crânio
    R(g, osso, 30, 28, 54, 3);   // espinha
    for (let i = 0; i < 6; i++) { R(g, som, 36 + i * 8, 20, 3, 18); R(g, osso, 35 + i * 8, 19, 3, 16); }   // costelas
    R(g, osso, 84, 26, 22, 3); R(g, osso, 104, 22, 3, 8); R(g, osso, 60, 34, 30, 3); R(g, osso, 88, 36, 3, 6);   // bacia, pernas
    R(g, '#4e3e2a', 44, 6, 26, 12); R(g, '#6a5434', 46, 8, 22, 8);   // um trapo de uniforme
    R(g, '#c8a040', 54, 10, 4, 4);   // o botão de latão da farda do Reino
    IMG.esqueleto = c; cen.pecas.esqueleto = { tam: [120, 44], pe: [60, 40], raio: 0 };
  }
  if (!cen.pecas.boca) {   // a boca do túnel: buraco escuro com escada de pedra descendo e uma moldura de vigas
    const [c, g] = tela(260, 200);
    R(g, '#6e5a42', 20, 70, 220, 120); R(g, '#16100c', 40, 86, 180, 104);
    for (let i = 0; i < 5; i++) R(g, ['#5a4a3a', '#4a3c2e', '#3a2e24', '#2a2018', '#1e1812'][i], 46 + i * 6, 100 + i * 18, 168 - i * 12, 12);
    R(g, '#2a1a0e', 26, 30, 22, 160); R(g, '#5a3a22', 30, 30, 14, 160); R(g, '#2a1a0e', 212, 30, 22, 160); R(g, '#5a3a22', 216, 30, 14, 160);   // vigas
    R(g, '#2a1a0e', 16, 20, 228, 22); R(g, '#6e4a2a', 18, 22, 224, 14); R(g, '#8a6038', 18, 22, 224, 4);   // lintel
    R(g, '#8a8278', 60, 4, 140, 16); R(g, '#c8bca8', 62, 6, 136, 12);   // placa
    g.fillStyle = '#2a1a0e'; g.font = 'bold 10px monospace'; g.textAlign = 'center'; g.fillText('SEFAR · LINHA 4', 130, 15);
    IMG.boca = c; cen.pecas.boca = { tam: [260, 200], pe: [130, 190], raio: 0 };
  }
  if (!cen.pecas.escada) {   // escada de ferro presa na parede do túnel, subindo para a luz
    const [c, g] = tela(80, 240);
    const gr = g.createLinearGradient(0, 0, 0, 90); gr.addColorStop(0, 'rgba(255,230,170,.55)'); gr.addColorStop(1, 'rgba(255,230,170,0)');
    g.fillStyle = gr; g.fillRect(4, 0, 72, 90);
    R(g, '#2a2420', 14, 0, 8, 236); R(g, '#6a625a', 16, 0, 4, 236); R(g, '#2a2420', 58, 0, 8, 236); R(g, '#6a625a', 60, 0, 4, 236);
    for (let y = 14; y < 236; y += 22) { R(g, '#2a2420', 18, y, 44, 6); R(g, '#8a8278', 18, y, 44, 3); }
    IMG.escada = c; cen.pecas.escada = { tam: [80, 240], pe: [40, 236], raio: 0 };
  }
  if (!cen.pecas.cofre) {   // o cofre do trem: ferro rebitado, roda de abrir e a âncora do Reino gravada
    const [c, g] = tela(130, 130);
    R(g, '#1a1410', 8, 18, 114, 108); R(g, '#4a4c50', 12, 22, 106, 100); R(g, '#5e6064', 16, 26, 98, 92); R(g, '#3a3c40', 16, 110, 98, 8);
    for (const [x, y] of [[20, 30], [104, 30], [20, 104], [104, 104]]) R(g, '#8a8c90', x, y, 5, 5);
    g.fillStyle = '#2a2c30'; g.beginPath(); g.arc(65, 66, 24, 0, 6.283); g.fill(); g.strokeStyle = '#a8a090'; g.lineWidth = 4; g.beginPath(); g.arc(65, 66, 17, 0, 6.283); g.stroke();
    for (let i = 0; i < 4; i++) { const a = i * 1.571; g.beginPath(); g.moveTo(65, 66); g.lineTo(65 + Math.cos(a) * 22, 66 + Math.sin(a) * 22); g.stroke(); }
    R(g, '#b08a3a', 60, 32, 10, 3); R(g, '#b08a3a', 63, 32, 4, 12); R(g, '#b08a3a', 56, 42, 18, 3);   // a âncora
    IMG.cofre = c; cen.pecas.cofre = { tam: [130, 130], pe: [65, 124], raio: 0 };
  }  if (!cen.pecas.porta_azul) {   // v44: a porta azul da casa que se aluga (tábuas pintadas, a tinta descascando)
    const [c, g] = tela(82, 140);
    R(g, '#1a1410', 0, 0, 82, 140); R(g, '#24405e', 2, 2, 78, 138);
    for (let x = 2; x < 78; x += 19) { R(g, '#3c6ea0', x + 1, 2, 16, 138); R(g, '#4c82b4', x + 2, 2, 3, 138); }
    R(g, '#24405e', 2, 28, 78, 6); R(g, '#24405e', 2, 104, 78, 6);   // as travessas
    for (const [x, y, w, h] of [[14, 46, 6, 10], [48, 72, 9, 6], [30, 120, 7, 8], [60, 14, 5, 8]]) R(g, '#9a7a52', x, y, w, h);   // tinta descascada
    R(g, '#c8a46a', 66, 68, 5, 5); R(g, '#6e5432', 67, 73, 3, 6);   // a maçaneta e o cadeado
    IMG.porta_azul = c; cen.pecas.porta_azul = { tam: [82, 140], pe: [41, 140], raio: 0 };
  }
}
// v45: o que vai dentro das lojas e do bar, e a porta de madeira de fora
function pecasDeDentro(cen, IMG) {
  const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  const R = (g, cor, x, y, w, h) => { g.fillStyle = cor; g.fillRect(x, y, w, h); };
  const balcao = (nome, w) => {   // tábua grossa por cima, frente de pranchas
    if (cen.pecas[nome]) return;
    const [c, g] = tela(w, 110);
    R(g, '#1a100a', 0, 20, w, 90); R(g, '#5a3a22', 4, 44, w - 8, 62);
    for (let x = 8; x < w - 8; x += 36) { R(g, '#6e4a2c', x, 46, 30, 58); R(g, '#7e5634', x, 46, 30, 4); }
    R(g, '#2a1a0e', 0, 18, w, 30); R(g, '#8a6038', 2, 20, w - 4, 22); R(g, '#a87a4a', 2, 20, w - 4, 5); R(g, '#4a2e18', 2, 40, w - 4, 4);
    IMG[nome] = c; cen.pecas[nome] = { tam: [w, 110], pe: [w / 2, 104], raio: 0 };
  };
  balcao('balcao', 420); balcao('balcao_bar', 640);
  const estante = (nome, enche) => {   // estante encostada na parede, com o que a loja vende
    if (cen.pecas[nome]) return;
    const [c, g] = tela(240, 200);
    R(g, '#1a100a', 6, 0, 228, 196); R(g, '#4a2e1a', 10, 4, 220, 188);
    for (const y of [60, 120, 180]) { R(g, '#2a1a0e', 10, y, 220, 10); R(g, '#7a5434', 10, y, 220, 6); }
    enche(g, R);
    IMG[nome] = c; cen.pecas[nome] = { tam: [240, 200], pe: [120, 196], raio: 0 };
  };
  estante('estante_armas', (g, R) => {
    for (let i = 0; i < 5; i++) { R(g, '#c8ccd0', 24 + i * 42, 8, 6, 50); R(g, '#5a3a22', 18 + i * 42, 50, 18, 5); R(g, '#8a8e92', 28 + i * 42, 8, 2, 42); }   // espadas em pé
    for (let i = 0; i < 3; i++) { R(g, '#6a6e72', 22 + i * 70, 84, 50, 30); R(g, '#9a9ea2', 24 + i * 70, 86, 46, 6); }   // placas de ferro
    for (let i = 0; i < 6; i++) { R(g, '#5a3a22', 18 + i * 34, 136, 6, 40); R(g, '#a8acb0', 14 + i * 34, 132, 14, 10); }   // machadinhas e maças
  });
  estante('estante_util', (g, R) => {
    for (let i = 0; i < 6; i++) { R(g, i % 2 ? '#c8a46a' : '#8a9a6a', 20 + i * 34, 28, 24, 32); R(g, '#3a2a1a', 24 + i * 34, 24, 16, 6); }   // potes
    for (let i = 0; i < 4; i++) { R(g, '#b89a6a', 20 + i * 52, 80, 44, 40); R(g, '#8a6e44', 20 + i * 52, 80, 44, 6); }   // sacos
    for (let i = 0; i < 5; i++) { R(g, '#4a6a8a', 24 + i * 42, 150, 26, 30); R(g, '#7a9aba', 28 + i * 42, 154, 6, 20); }   // cantis
  });
  estante('estante_roupa', (g, R) => {
    const cs = ['#a63c2c', '#3e6a6a', '#c8b894', '#5c405e', '#6a7a4e', '#2e2a36'];
    for (let i = 0; i < 6; i++) { R(g, cs[i], 18 + i * 36, 14, 28, 44); R(g, cs[(i + 2) % 6], 18 + i * 36, 14, 28, 6); }   // camisas penduradas
    for (let i = 0; i < 4; i++) { R(g, cs[(i + 3) % 6], 20 + i * 52, 78, 44, 36); R(g, '#00000033', 20 + i * 52, 104, 44, 4); }   // pilhas dobradas
    for (let i = 0; i < 5; i++) { R(g, '#5a3a22', 22 + i * 42, 150, 30, 28); R(g, '#3a2414', 22 + i * 42, 170, 34, 8); }   // botas
  });
  estante('estante_bar', (g, R) => {
    const cs = ['#3e6a3a', '#7a3a2a', '#c8a046', '#4a4a6a'];
    for (const y of [16, 76, 136]) for (let i = 0; i < 9; i++) { const k = (i + y) % 4; R(g, cs[k], 18 + i * 23, y + 14, 12, 30); R(g, cs[k], 21 + i * 23, y + 4, 6, 12); R(g, '#ffffff55', 20 + i * 23, y + 18, 2, 18); }
  });
  // v47: os móveis da sua casa
  const peca = (nome, w, h, pe, desenho, raio = 0) => { if (cen.pecas[nome]) return; const [c, g] = tela(w, h); desenho(g); IMG[nome] = c; cen.pecas[nome] = { tam: [w, h], pe, raio }; };
  peca('cama', 270, 150, [135, 146], g => {   // estrado de tábua, colchão de palha, cobertor listrado e travesseiro
    R(g, '#1a100a', 0, 30, 270, 120); R(g, '#5a3a22', 4, 34, 262, 110); R(g, '#3a2414', 4, 122, 262, 22);
    R(g, '#c8b07a', 12, 40, 246, 76); R(g, '#a8905e', 12, 108, 246, 8);
    R(g, '#e8dcc0', 18, 46, 60, 54); R(g, '#c8bca0', 18, 92, 60, 8);
    for (let i = 0; i < 8; i++) R(g, i % 2 ? '#3c6ec0' : '#a63c2c', 86 + i * 21, 42, 21, 70);
    R(g, '#00000033', 86, 104, 168, 8); R(g, '#1a100a', 0, 30, 8, 120); R(g, '#1a100a', 262, 30, 8, 120);
  });
  peca('bau_casa', 110, 84, [55, 80], g => {   // baú de madeira com cintas de ferro e cadeado
    R(g, '#1a100a', 0, 8, 110, 76); R(g, '#6e4a2c', 4, 12, 102, 68); R(g, '#86603a', 4, 12, 102, 22); R(g, '#3a2414', 4, 32, 102, 4);
    R(g, '#5e5650', 16, 12, 8, 68); R(g, '#5e5650', 86, 12, 8, 68); R(g, '#8a827a', 16, 12, 8, 3); R(g, '#8a827a', 86, 12, 8, 3);
    R(g, '#c8a46a', 48, 32, 14, 14); R(g, '#3a2414', 53, 38, 4, 6);
  });
  peca('bancada', 220, 130, [110, 126], g => {   // a bancada do falecido: tampo grosso, pedra de afiar, martelo e lima
    R(g, '#1a100a', 0, 40, 220, 90); R(g, '#3a2414', 10, 70, 16, 56); R(g, '#3a2414', 194, 70, 16, 56); R(g, '#4a2e1a', 26, 96, 168, 8);
    R(g, '#2a1a0e', 0, 40, 220, 32); R(g, '#8a6038', 2, 42, 216, 26); R(g, '#a87a4a', 2, 42, 216, 5);
    R(g, '#6a6e72', 30, 24, 56, 20); R(g, '#9a9ea2', 32, 26, 52, 5);           // a pedra de afiar
    R(g, '#5a3a22', 110, 34, 40, 6); R(g, '#8a8e92', 146, 26, 14, 18);          // o martelo
    R(g, '#a8acb0', 172, 30, 34, 4); R(g, '#5a3a22', 200, 28, 12, 8);           // a lima
    R(g, '#3a2a1a', 120, 50, 20, 14); R(g, '#c8a46a', 124, 52, 12, 4);          // a lata de pregos
  });
  peca('mesa_casa', 130, 100, [65, 96], g => {   // mesinha com caneca e lampião apagado
    R(g, '#1a100a', 0, 30, 130, 70); R(g, '#3a2414', 10, 56, 12, 40); R(g, '#3a2414', 108, 56, 12, 40);
    R(g, '#2a1a0e', 0, 30, 130, 28); R(g, '#7a5434', 2, 32, 126, 22); R(g, '#96683e', 2, 32, 126, 4);
    R(g, '#8a8e92', 30, 16, 16, 18); R(g, '#5e5650', 46, 20, 5, 10); R(g, '#5a3a22', 80, 8, 18, 26); R(g, '#e8c890', 84, 14, 10, 10);
  });
  peca('tapete', 240, 130, [120, 126], g => {   // tapete de lã gasto, com franja
    R(g, '#6a2e22', 6, 6, 228, 118); R(g, '#8a3e2c', 14, 14, 212, 102); R(g, '#c8a046', 30, 30, 180, 4); R(g, '#c8a046', 30, 96, 180, 4);
    for (let i = 0; i < 5; i++) R(g, '#5c405e', 54 + i * 30, 50, 14, 30);
    for (let x = 6; x < 234; x += 8) { R(g, '#c8b894', x, 0, 3, 6); R(g, '#c8b894', x, 124, 3, 6); }
  });
  peca('prateleira', 160, 120, [80, 116], g => {   // prateleira com potes, uma garrafa e um pano dobrado
    R(g, '#1a100a', 4, 0, 152, 116); R(g, '#4a2e1a', 8, 4, 144, 108);
    for (const y of [54, 104]) { R(g, '#2a1a0e', 8, y, 144, 8); R(g, '#7a5434', 8, y, 144, 4); }
    for (let i = 0; i < 4; i++) { R(g, i % 2 ? '#c8a46a' : '#8a9a6a', 16 + i * 34, 24, 22, 30); R(g, '#3a2a1a', 20 + i * 34, 20, 14, 6); }
    R(g, '#3e6a3a', 20, 70, 12, 34); R(g, '#3e6a3a', 23, 62, 6, 10); R(g, '#c8b894', 60, 84, 70, 20); R(g, '#a8987a', 60, 96, 70, 4);
  });
  if (!cen.pecas.porta_loja) {   // porta de tábuas de madeira com tranca
    const [c, g] = tela(82, 140);
    R(g, '#1a1410', 0, 0, 82, 140); R(g, '#3a2414', 2, 2, 78, 138);
    for (let x = 2; x < 78; x += 19) { R(g, '#6e4a2c', x + 1, 2, 16, 138); R(g, '#86603a', x + 2, 2, 3, 138); }
    R(g, '#3a2414', 2, 28, 78, 6); R(g, '#3a2414', 2, 104, 78, 6);
    R(g, '#c8a46a', 64, 66, 6, 6);
    IMG.porta_loja = c; cen.pecas.porta_loja = { tam: [82, 140], pe: [41, 140], raio: 0 };
  }
}
export function montaMundo(cen, IMG, AREIA, SAL) {
  pecasDeDentro(cen, IMG);
  pecasNovas(cen, IMG);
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
    return { t, x, y, casa, hy };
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
  const MUR = MURALHA;
  poe('portal', 7900, MUR.y0, { caixas: [[-304, -44, 88, 88], [216, -44, 88, 88]] });
  poe('mural', 8200, 3480, { usa: 'quadro', alcance: 115 });   // v42: o Quadro do Ponto Final, logo depois do portal
  for (let x = MUR.x0 + 224; x <= MUR.x1 - 224 + 1; x += 448) {
    if (Math.abs(x - 7900) > 600) poe('muro_barro', x, MUR.y0, { caixas: [[-224, -24, 448, 46]] });
    poe('muro_barro', x, MUR.y1, { caixas: [[-224, -24, 448, 46]] });
  }
  for (const x of [MUR.x0 - 26, MUR.x1 + 26]) for (let y = MUR.y0 + 230; y <= MUR.y1 + 10; y += 224) poe('muro_lado', x, y, { caixas: [[-26, -226, 52, 228]] });
  // as casas: o dobro do tamanho de antes, poucas e grandes, sempre fora das ruas (para ninguém ficar preso)
  const PEGADA2 = Object.fromEntries(Object.entries(PEGADA).map(([k, [a, b, c, d]]) => [k, [a * 2, b * 2, c * 2, d * 2]]));
  // v44: a casa da porta azul, na rua de baixo: aluga-se (ou compra-se, consertando o telhado). A placa do lado da porta é a entrada.
  const minhaCasa = poe('casa_barro', 9150, 4900, { caixas: [PEGADA2.casa_barro] });
  poe('porta_azul', 9150 - 101, 4900 + 68, { ordem: 4900 + 3 });
  const placaCasa = poe('placa_casa', 9150 - 48, 4900 + 100, { caixas: [[-8, -6, 16, 12]], usa: 'casa', alcance: 150 });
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
  const LAMP0 = [[1530, 1440], [2560, 1160], [2990, 1110], [990, 730], [640, 660], [1760, 2430], [3460, 1360]];
  LAMP0.forEach(([x, y]) => poe('lampiao', x, y, { luz: true }));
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
  // v45: o bar e as lojas viram casas de verdade, com porta para entrar (feito depois de espalhar as casas, para o resto
  // da cidade sair igual). As barracas da frente e o bar aberto saem; quem atendia vai lá para dentro.
  const sai = n => { for (let i = coisas.length - 1; i >= 0; i--) if (coisas[i].nome === n) coisas.splice(i, 1); };
  for (const t of ['armas', 'utilidades', 'roupas']) { sai('barraca_' + t + '_fundo'); sai('barraca_' + t + '_frente'); }
  sai('bar_fundo'); sai('bar_frente');
  for (const c of coisas) if ((c.nome === 'barril' || c.nome === 'caixote') && Math.abs(c.x - bar.x) < 300 && c.y < bar.y + 10 && c.y > bar.y - 80) { c.x += c.x > bar.x ? 140 : -150; c.y += 60; }
  const pzBar = [-292, -152, 528, 304], frenteBar = bar.y - 30;
  poe('casa_sobrado', bar.x, frenteBar - (pzBar[1] + pzBar[3]), { caixas: [pzBar] });
  const portas = [];
  // a porta de madeira tampa o vão de porta que o desenho da casa já tem (medido na imagem: o meio do vão e o pé da parede)
  const VAO = { galpao: -65, casa_chapa: 67, casa_sobrado: 80, casa_barro: -97 };
  const porta = (id, casa, hx, hy) => {
    const x = hx + VAO[casa], y = hy + 76;
    poe('porta_loja', x, y, { ordem: y - 2 }); portas.push(coisas[coisas.length - 1]);
    const pt = { tipo: 'ponto', x, y: hy + 170, usa: 'entrar', casa: id, alcance: 140 }; coisas.push(pt); portas.push(pt);
  };
  const hyBar = frenteBar - (pzBar[1] + pzBar[3]);
  porta('bar', 'casa_sobrado', bar.x, hyBar);
  poe('placa_bar', bar.x + 170, frenteBar + 40, { caixas: [[-8, -6, 16, 12]] });
  for (const b of barracas) porta(b.t, b.casa, b.x, b.hy);
  const muda = o => { const [x, y] = estica(o.x, o.y); if (o.ordem !== undefined) o.ordem += y - o.y; o.x = x; o.y = y; };
  coisas.forEach(muda); muda(bar); barracas.forEach(muda);
  // v46: um lampião no meio de cada trilha do começo, e nada de pedra, arbusto ou sal em cima das trilhas novas
  for (const t of TRILHAS_E().slice(0, 5)) { const [x, y] = t[t.length >> 1]; poe('lampiao', x + 70, y - 20, { luz: true }); }
  { const TR = TRILHAS_E().slice(0, 6);
    for (let i = coisas.length - 1; i >= 0; i--) { const c = coisas[i]; if (['pedra_pequena', 'arbusto', 'sal', 'pedra_grande'].includes(c.nome) && TR.some(t => t.some((p, j) => j && distSeg(c.x, c.y, t[j - 1], p) < 150))) coisas.splice(i, 1); } }
  for (const pt of portas) if (pt.usa === 'entrar') CASAS.find(c => c.id === pt.casa).porta = { x: pt.x, y: pt.y };
  CASAS.find(c => c.id === 'casa').porta = { x: placaCasa.x - 50, y: placaCasa.y + 10 };   // v47: sair da sua casa dá na placa da porta azul
  // o lado de dentro: balcão, estante, lampiões, a saída, e no bar mesas e barris
  for (const C of CASAS) {
    const [x, y, w, h] = C.sala, mx = x + w / 2, bar_ = C.id === 'bar';
    coisas.push({ tipo: 'ponto', x: mx, y: y + h + 20, usa: 'sair', casa: C.id, alcance: 120 });
    if (C.id === 'casa') {   // v47: a sua casa por dentro
      poe('tapete', mx, y + 300, { chao: true });
      poe('cama', x + 150, y + 140, { caixas: [[-135, -112, 270, 116]], usa: 'cama', alcance: 170 });
      poe('bau_casa', x + 350, y + 70, { caixas: [[-55, -40, 110, 44]], usa: 'bauCasa', alcance: 120 });
      poe('prateleira', x + 500, y + 16, { caixas: [[-76, -20, 152, 24]] });
      poe('bancada', x + w - 130, y + 120, { caixas: [[-110, -50, 220, 54]], usa: 'bancadaCasa', alcance: 150 });
      poe('mesa_casa', x + w - 110, y + h - 80, { caixas: [[-65, -40, 130, 44]] });
      poe('barril', x + 40, y + h - 40); poe('caixote', x + 90, y + h - 20);
      poe('lampiao', x + 30, y + 60, { luz: true }); poe('lampiao', x + w - 30, y + 60, { luz: true });
      continue;
    }
    poe(bar_ ? 'balcao_bar' : 'balcao', bar_ ? x + 330 : mx, y + 170, { caixas: [[bar_ ? -320 : -210, -40, bar_ ? 640 : 420, 44]] });
    const est = { armas: 'estante_armas', utilidades: 'estante_util', roupas: 'estante_roupa', bar: 'estante_bar' }[C.id];
    poe(est, bar_ ? x + 200 : mx - 180, y + 8, { caixas: [[-110, -20, 220, 26]] }); poe(est, bar_ ? x + 460 : mx + 180, y + 8, { caixas: [[-110, -20, 220, 26]] });
    poe('lampiao', x + 30, y + 60, { luz: true }); poe('lampiao', x + w - 30, y + 60, { luz: true });
    if (bar_) {
      for (const [dx, dy] of [[w - 150, 150], [w - 170, 430], [180, 420], [480, 470]]) poe('mesa_bar', x + dx, y + dy);
      poe('barril', x + w - 40, y + 200); poe('barril', x + w - 40, y + 250); poe('caixote', x + 40, y + 560);
    } else poe(C.id === 'armas' ? 'barril' : 'caixote', x + 40, y + h - 40);
  }
  // ---------- v42: a Vila do Trilho, o oásis, a Estação Velha e os túneis (já no mapa de verdade) ----------
  const fora = c => ['pedra_pequena', 'arbusto', 'sal', 'pedra_grande'].includes(c.nome) && (dentroTunel(c.x, c.y, 300) || pertoFerro(c.x, c.y, 160) ||
    ['vila', 'oasis', 'estacao', 'guilda'].some(k => Math.hypot(c.x - LUGAR[k].x, c.y - LUGAR[k].y) < 900) || Math.hypot(c.x - LUGAR.naves.x, c.y - LUGAR.naves.y) < 1900);
  for (let i = coisas.length - 1; i >= 0; i--) if (fora(coisas[i])) coisas.splice(i, 1);
  const casa = (tipo, x, y) => poe(tipo, x, y, { caixas: [PEGADA2[tipo]] });
  const V = LUGAR.vila;   // a vila: a estaçãozinha do trilho, casas de barro em volta do poço
  casa('galpao', V.x, V.y - 440); casa('casa_barro', V.x - 700, V.y - 260); casa('casa_cupula', V.x + 600, V.y - 280);
  casa('casa_chapa', V.x - 1050, V.y + 650); casa('casa_barro', V.x + 600, V.y + 650);
  poe('poco', V.x, V.y + 20, { usa: 'poco', alcance: 120 });
  for (const [x, y] of [[V.x - 250, V.y - 60], [V.x + 280, V.y - 60], [V.x + 20, V.y + 420], [V.x - 1100, V.y + 40]]) poe('lampiao', x, y, { luz: true });
  const fogoVila = poe('fogueira', V.x - 150, V.y + 480, { fogo: true });
  for (const [x, y] of [[V.x - 1450, V.y - 350], [V.x + 1100, V.y + 50], [V.x + 1000, V.y - 300]]) poe('palmeira', x, y);
  poe('barril', V.x + 360, V.y - 180); poe('caixote', V.x - 350, V.y - 200); poe('caixote', V.x - 400, V.y - 160);
  const O = OASIS;   // o oásis: água de verdade, palmeiras com tâmara e o esqueleto do chefe da estação
  coisas.push({ tipo: 'peca', nome: 'lago', x: O.x, y: O.y, oculto: true, raio: O.rx });
  coisas.push({ tipo: 'ponto', x: O.x, y: O.y + O.ry + 40, usa: 'lago', alcance: 140 });
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + 0.3; poe('palmeira', O.x + Math.cos(a) * (O.rx + 190), O.y + Math.sin(a) * (O.ry + 140), i % 2 ? {} : { usa: 'tamareira', alcance: 110, colheuDia: -1 }); }
  poe('esqueleto', O.x + 620, O.y + 330, { usa: 'esqueleto', alcance: 110, chao: true });
  poe('pedra_grande', O.x - 720, O.y - 200); poe('pedra_grande', O.x + 760, O.y - 140);
  for (const [x, y] of [[O.x - 520, O.y + 330], [O.x + 380, O.y - 380], [O.x - 300, O.y - 420]]) poe('arbusto', x, y, { usa: 'galho', alcance: 95, galhoDia: -1 });
  const E = LUGAR.estacao;   // a estação: o prédio, vagões tombados fora do trilho e a boca do túnel
  casa('galpao', E.x - 100, E.y - 420);
  const vagao = { caixas: [[-236, -38, 472, 70], [-92, 34, 160, 34]] };
  poe('onibus', E.x - 1400, E.y - 400, vagao); poe('onibus', E.x - 500, E.y + 400, vagao);
  const boca = poe('boca', TUNEL.boca.x, TUNEL.boca.y, { usa: 'tunel', alcance: 140, caixas: [[-114, -170, 30, 170], [84, -170, 30, 170]] });
  for (const [x, y] of [[E.x + 160, E.y + 60], [E.x - 400, E.y - 120]]) poe('lampiao', x, y, { luz: true });
  poe('caixote', E.x + 520, E.y - 120); poe('barril', E.x + 560, E.y - 60);
  [[E.x - 700, E.y], [E.x + 700, E.y - 100], [E.x + 100, E.y + 700]].forEach(([x, y]) => MONTES.push(poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3 })));
  // v49: o Posto da Guilda das Caravanas: armazém, estábulo com cocho, a bandeira, o poço e a tenda da guarda
  const GU = LUGAR.guilda;
  casa('galpao', GU.x - 250, GU.y - 460);
  const estabulo = poe('estabulo', GU.x + 520, GU.y - 120, { caixas: [[-282, -150, 30, 50], [252, -150, 30, 50], [-282, -10, 30, 20], [252, -10, 30, 20]] });
  poe('bandeira_guilda', GU.x - 40, GU.y - 120); poe('bandeira_guilda', GU.x + 860, GU.y + 190);
  const pocoGuilda = poe('poco', GU.x - 500, GU.y + 150, { usa: 'poco', alcance: 120 });
  poe('tenda', GU.x + 30, GU.y + 420, { caixas: [[-120, -40, 240, 50]] });
  const fogoGuilda = poe('fogueira', GU.x - 120, GU.y + 230, { fogo: true });
  for (const [x, y] of [[GU.x + 200, GU.y - 60], [GU.x - 380, GU.y - 60], [GU.x + 900, GU.y - 300]]) poe('lampiao', x, y, { luz: true });
  for (const [x, y, t] of [[GU.x + 40, GU.y - 300, 'caixote'], [GU.x + 90, GU.y - 270, 'caixote'], [GU.x - 520, GU.y - 280, 'barril'], [GU.x - 470, GU.y - 250, 'barril'], [GU.x + 280, GU.y + 300, 'caixote']]) poe(t, x, y);
  // v49: o Cemitério de Naves: cascos de navio de antes da Secagem meio enterrados, âncoras, mastros e ossada de ferro
  const NV = LUGAR.naves;
  const naves = NAVES.map(([x, y], i) => poe('nave', x, y, { usa: 'nave', n: i, alcance: 190, caixas: [[-260, -70, 520, 96]] }));
  for (const [x, y] of [[15900, 23300], [17300, 23500], [18900, 24600], [16000, 25700], [17500, 25900]]) poe('ancora', x, y);
  for (const [x, y] of [[16800, 23200], [18700, 23800], [15200, 25300], [17200, 24700]]) poe('mastro', x, y);
  for (const [x, y] of [[NV.x - 900, NV.y - 300], [NV.x + 700, NV.y + 400], [NV.x - 400, NV.y + 1300], [NV.x + 1500, NV.y - 200]]) poe('pedra_grande', x, y);
  // os túneis: escada de volta, o salão das Correntes com duas jaulas, a descida, o pátio do Capataz e o cofre
  poe('escada', 31130, 21064, { usa: 'subir', alcance: 130, ordem: 21000 });
  for (const [x, y] of [[31800, 21064], [33620, 20866], [35100, 20866], [34240, 22600], [33420, 23366], [35360, 23366], [36200, 23866]]) poe('lampiao', x, y, { luz: true });
  const fogoTunel = poe('fogueira', 34300, 21420, { fogo: true });
  poe('caixote', 33640, 21940); poe('caixote', 33700, 21900); poe('barril', 35120, 21930); poe('barril', 35060, 21960);
  const jaulasT = [[34800, 21040], [35000, 21520]].map(([x, y], i) => poe('jaula', x, y, { usa: 'jaulaT', n: i, alcance: 115, caixas: [[-54, -40, 108, 46]] }));
  poe('pedra_grande', 33900, 23900); poe('pedra_grande', 34950, 24350);
  const cofre = poe('cofre', 35980, 23960, { usa: 'cofre', alcance: 130, caixas: [[-56, -30, 112, 34]] });
  // o deserto entre os lugares ficou maior: mais pedra, arbusto e sal para ele não ficar vazio (com o mapa de verdade)
  const LUG = Object.values(LUGAR), TR = TRILHAS_E(), CC = [...estica(CID[0] + 1, CID[1] + 1), ...estica(CID[2] - 1, CID[3] - 1)];
  const longe2 = (x, y, d) => coisas.every(c => Math.abs(c.x - x) > d + 200 || Math.abs(c.y - y) > d + 200 || Math.hypot(c.x - x, c.y - y) > d + (c.raio || 40)) &&
    LUG.every(l => Math.hypot(l.x - x, l.y - y) > 900) && !(x > CC[0] - 100 && x < CC[2] + 100 && y > CC[1] - 100 && y < CC[3] + 100) && !dentroTunel(x, y, 300) && !pertoFerro(x, y, 160) &&
    TR.every(t => t.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 160));
  const espalha2 = (nome, n, d, x0 = 80, y0 = 260, x1 = MW - 80, y1 = MH - 40) => { for (let i = 0, t = 0; i < n && t < 6000; t++) { const x = entre(x0, x1), y = entre(y0, y1); if (longe2(x, y, d)) { poe(nome, x, y, { ...(EXTRA[nome] || {}), galhoDia: -1 }); i++; } } };
  espalha2('pedra_pequena', 100, 90); espalha2('arbusto', 80, 110); espalha2('sal', 50, 80); espalha2('pedra_grande', 26, 140);
  espalha2('arbusto', 50, 110, 300, 400, 9400, 6200);   // galho seco perto do começo e da estrada

  // v46: montes de ferro velho soltos no deserto grande (no fim da lista: o save guarda os montes pela ordem) e a crosta das salinas novas
  for (const [x, y] of [[9000, 13000], [17000, 19000], [26000, 15000], [5000, 21000], [21000, 25000], [36000, 6000], [12500, 3500], [30000, 9000]])
    if (longe2(x, y, 60)) MONTES.push(poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3 }));
    else MONTES.push(poe('sucata', x + 400, y + 300, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3 }));
  // v49 (no fim da lista: o save guarda os montes pela ordem): sucata boa nos porões do Cemitério de Naves
  const montesNaves = [[16650, 23620], [18250, 24120], [16350, 25120], [18650, 25420], [15800, 24750], [17200, 24250]].map(([x, y]) => {
    const m = poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: MONTES.length, vazioDia: -1, brilho: sorte() * 3, boa: true }); MONTES.push(m); return m; });
  for (const S of SALINAS.slice(1)) for (let k = 0; k < 12; k++) { const a = sorte() * 6.28, d = 80 + sorte() * S.rx * 0.6; poe('sal', S.x + Math.cos(a) * d, S.y + Math.sin(a) * d * 0.5, { chao: true }); }
  const chao = criaChao(coisas.filter(c => c.nome === 'sal'), AREIA, SAL);
  const mapa = chao.mapa, mapaSub = chao.mapaSub;
  return { coisas, MONTES, lampioes: coisas.filter(c => c.nome === 'lampiao'), fogueira, caixaF, chao, mapa, mapaSub, veios, jaula, bar, barracas, mesas, fogueiraCidade, fogoVila, fogoTunel, boca, jaulasT, cofre, minhaCasa, placaCasa, estabulo, pocoGuilda, fogoGuilda, naves, montesNaves };
}

// ---------- o chão em pedaços: cada pedaço de 512×512 é pintado pixel a pixel só quando a câmera chega perto ----------
const CH = 512;
const hash = (x, y) => { let h = (x * 374761393 + y * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
// ---------- v42: o chão dos lugares novos, pintado por cima da areia ----------
function pintaOasis(g, x0, y0) {
  const O = OASIS;
  g.save(); g.translate(-x0, -y0);
  for (let k = 0; k < 700; k++) {   // capim em volta da água
    const a = hash(k, 7) * 6.283, r = 1.05 + hash(k, 11) * 1.1, x = Math.round(O.x + Math.cos(a) * O.rx * r), y = Math.round(O.y + Math.sin(a) * O.ry * r * 1.15);
    if (x < x0 - 6 || x > x0 + CH || y < y0 - 6 || y > y0 + CH) continue;
    g.fillStyle = ['#6e7a3e', '#8a9450', '#5a6434'][k % 3]; g.fillRect(x, y, 2, 4 + (k % 3)); g.fillRect(x + 2, y + 1, 2, 3);
  }
  const elipse = (k, cor) => { g.fillStyle = cor; g.beginPath(); g.ellipse(O.x, O.y, O.rx * k, O.ry * k, 0, 0, 6.283); g.fill(); };
  elipse(1.16, '#a88a5c'); elipse(1.06, '#8a6e48'); elipse(1, '#2f6a78'); elipse(0.78, '#3a7a88'); elipse(0.45, '#2a5e6c');
  g.fillStyle = '#8ac0c8';
  for (let k = 0; k < 14; k++) { const x = Math.round(O.x + (hash(k, 3) - 0.5) * O.rx * 1.2), y = Math.round(O.y + (hash(3, k) - 0.5) * O.ry * 1.1); g.fillRect(x, y, 10 + (k % 4) * 6, 2); }
  g.restore();
}
function pintaFerro(g, x0, y0) {   // dormentes de madeira e dois trilhos, com pedaços faltando
  g.save(); g.translate(-x0, -y0);
  for (let i = 1; i < FERRO.length; i++) {
    const [ax, ay] = FERRO[i - 1], [bx, by] = FERRO[i], L = Math.hypot(bx - ax, by - ay), ux = (bx - ax) / L, uy = (by - ay) / L, nx = -uy, ny = ux;
    if (Math.min(ax, bx) > x0 + CH + 60 || Math.max(ax, bx) < x0 - 60 || Math.min(ay, by) > y0 + CH + 60 || Math.max(ay, by) < y0 - 60) continue;
    for (let t = 0; t < L; t += 34) {
      if (hash(i * 977 + (t | 0), 5) < 0.12) continue;   // dormente que o vento levou
      const x = ax + ux * t, y = ay + uy * t;
      if (x < x0 - 40 || x > x0 + CH + 40 || y < y0 - 40 || y > y0 + CH + 40) continue;
      g.fillStyle = '#5a4430'; g.beginPath(); g.moveTo(x + nx * 22 - ux * 4, y + ny * 22 - uy * 4); g.lineTo(x + nx * 22 + ux * 4, y + ny * 22 + uy * 4); g.lineTo(x - nx * 22 + ux * 4, y - ny * 22 + uy * 4); g.lineTo(x - nx * 22 - ux * 4, y - ny * 22 - uy * 4); g.fill();
    }
    for (const lado of [-13, 13]) for (let t = 0; t < L; t += 120) {
      if (hash(i * 131 + (t | 0), lado + 50) < 0.1) continue;   // trilho arrancado
      const e = Math.min(L, t + 120);
      g.strokeStyle = '#4a4038'; g.lineWidth = 4; g.beginPath(); g.moveTo(ax + ux * t + nx * lado, ay + uy * t + ny * lado); g.lineTo(ax + ux * e + nx * lado, ay + uy * e + ny * lado); g.stroke();
      g.strokeStyle = '#8a7a68'; g.lineWidth = 1; g.beginPath(); g.moveTo(ax + ux * t + nx * lado, ay + uy * t + ny * lado - 1); g.lineTo(ax + ux * e + nx * lado, ay + uy * e + ny * lado - 1); g.stroke();
    }
  }
  g.restore();
}
function pintaCasas(g) {   // parede de reboco com viga, rodapé, chão de tábua e a porta aberta embaixo
  for (const C of CASAS) {
    const [x, y, w, h] = C.sala, bar = C.id === 'bar', X = x - 40, W = w + 80, Y = y - 170, Hh = h + 230;
    g.fillStyle = '#0c0806'; g.fillRect(X - 14, Y - 14, W + 28, Hh + 28);
    g.fillStyle = bar ? '#5a3c28' : '#8a6a4c'; g.fillRect(X, Y, W, 170);                     // a parede
    g.fillStyle = bar ? '#6a4a32' : '#a07e5c'; for (let i = 0; i < 60; i++) { const hx = hash(i, x) * (W - 20), hy = hash(y, i) * 150; g.fillRect(X + 10 + hx, Y + 6 + hy, 10 + (i % 4) * 6, 4); }
    g.fillStyle = '#3a2414'; for (let vx = X; vx < X + W; vx += 160) g.fillRect(vx, Y, 12, 170);   // vigas
    g.fillStyle = '#2a1a0e'; g.fillRect(X, Y, W, 10); g.fillRect(X, Y + 150, W, 20);            // forro e rodapé
    g.fillStyle = '#4a3020'; g.fillRect(X, Y + 152, W, 6);
    g.fillStyle = bar ? '#4a3220' : '#6a4a30'; g.fillRect(X, y, W, h + 60);                     // o chão de tábuas
    for (let ty = y; ty < y + h + 60; ty += 20) {
      g.fillStyle = bar ? '#3a2616' : '#5a3e26'; g.fillRect(X, ty, W, 2);
      for (let tx = X + ((ty / 20) % 3) * 70; tx < X + W; tx += 210) g.fillRect(tx, ty, 2, 20);
    }
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(X, y, W, 26);                                   // a sombra da parede no chão
    g.fillStyle = '#2a1a0e'; g.fillRect(X - 14, y + h + 60, W + 28, 14);                        // a parede da frente (só o topo)
    const px = x + w / 2;
    g.fillStyle = '#e8c890'; g.fillRect(px - 50, y + h + 54, 100, 22);                          // a porta aberta: luz de fora
    g.fillStyle = '#f8e4b4'; g.fillRect(px - 42, y + h + 58, 84, 14);
    g.fillStyle = '#7a4a2e'; g.fillRect(px - 60, y + h + 20, 120, 34); g.fillStyle = '#9a5e3a'; g.fillRect(px - 56, y + h + 24, 112, 26);   // o capacho
    if (C.id === 'casa') {   // o buraco do telhado: um quadrado de sol no chão, com poeira
      g.fillStyle = 'rgba(255,226,160,.16)'; g.fillRect(x + 250, y + 150, 150, 100); g.fillStyle = 'rgba(255,236,190,.14)'; g.fillRect(x + 268, y + 164, 114, 72);
    }
  }
}
function pintaTunel(g, x0, y0) {   // rocha escura, chão de laje, a parede de tijolo no alto de cada sala e trilho nos corredores
  const B = TUNEL.box;
  g.save(); g.translate(-x0, -y0);
  g.fillStyle = '#15100c'; g.fillRect(B[0], B[1], B[2] - B[0], B[3] - B[1]);
  for (let k = 0; k < 220; k++) { const x = x0 + hash(k, x0 + 3) * CH, y = y0 + hash(y0 + 5, k) * CH; g.fillStyle = k % 2 ? '#211812' : '#0e0a08'; g.fillRect(Math.round(x), Math.round(y), 3 + (k % 4), 2); }
  const salas = SALAS.map(chaoSala);
  for (const [x, y, w] of salas) {   // a parede: faixa de tijolo
    g.fillStyle = '#2e241c'; g.fillRect(x, y, w, 52);
    g.fillStyle = '#3c3026'; for (let yy = y + 2; yy < y + 50; yy += 12) for (let xx = x + ((yy / 12 | 0) % 2) * 14; xx < x + w; xx += 28) g.fillRect(xx, yy, 24, 9);
    g.fillStyle = '#1a140f'; g.fillRect(x, y + 50, w, 3);
  }
  for (const [x, y, w, h] of salas) {   // o chão de laje
    g.fillStyle = '#4a3e32'; g.fillRect(x, y + 53, w, h - 53);
    const ax = Math.max(x, x0 - 40), bx = Math.min(x + w, x0 + CH + 40), ay = Math.max(y + 53, y0 - 30), by = Math.min(y + h, y0 + CH + 30);
    for (let yy = ay - (ay - y) % 22; yy < by; yy += 22) for (let xx = ax - (ax - x) % 34; xx < bx; xx += 34) {
      const r = hash(xx, yy); g.fillStyle = r < 0.33 ? '#54463a' : r < 0.66 ? '#43372c' : '#4e4236';
      g.fillRect(xx + 1, Math.max(yy + 1, y + 53), 32, 20);
    }
  }
  g.fillStyle = '#5e5650';   // trilhos: o corredor de cima (deitado) e a descida (em pé)
  const [c1, , c3] = [SALAS[1], 0, SALAS[3]];
  for (let x = c1[0]; x < c1[0] + c1[2]; x += 30) { g.fillStyle = '#3a2a1e'; g.fillRect(x, c1[1] + 40, 8, 54); }
  g.fillStyle = '#6a625a'; g.fillRect(c1[0], c1[1] + 50, c1[2], 4); g.fillRect(c1[0], c1[1] + 82, c1[2], 4);
  for (let y = c3[1]; y < c3[1] + c3[3]; y += 30) { g.fillStyle = '#3a2a1e'; g.fillRect(c3[0] + 80, y, 60, 8); }
  g.fillStyle = '#6a625a'; g.fillRect(c3[0] + 92, c3[1], 4, c3[3]); g.fillRect(c3[0] + 124, c3[1], 4, c3[3]);
  pintaCasas(g);
  g.restore();
}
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
    const B = TUNEL.box, tun = x0 < B[2] && x0 + CH > B[0] && y0 < B[3] && y0 + CH > B[1];
    const oas = x0 < OASIS.x + 700 && x0 + CH > OASIS.x - 700 && y0 < OASIS.y + 500 && y0 + CH > OASIS.y - 500;
    const fer = FERRO.some((p, i) => i && x0 < Math.max(p[0], FERRO[i - 1][0]) + 60 && x0 + CH > Math.min(p[0], FERRO[i - 1][0]) - 60 && y0 < Math.max(p[1], FERRO[i - 1][1]) + 60 && y0 + CH > Math.min(p[1], FERRO[i - 1][1]) - 60);
    return { ci, cj, x0, y0, c, g, im, d: im.data, segs: tun ? [] : segs, TG, tw, dt, temSal, tun, oas, fer, py: 0 };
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
    if (J.oas) pintaOasis(g, x0, y0);
    if (J.fer) pintaFerro(g, x0, y0);
    if (J.tun) pintaTunel(g, x0, y0);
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
  const mapaSub = document.createElement('canvas'); mapaSub.width = PW; mapaSub.height = PH;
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
    mg.strokeStyle = '#4a3a2e'; mg.lineWidth = 2; mg.setLineDash([3, 2]);   // o trilho do trem
    mg.beginPath(); FERRO.forEach(([x, y], i) => i ? mg.lineTo(x / kx, y / ky) : mg.moveTo(x / kx, y / ky)); mg.stroke(); mg.setLineDash([]);
    mg.fillStyle = '#4a8a98'; mg.beginPath(); mg.ellipse(OASIS.x / kx, OASIS.y / ky, OASIS.rx / kx * 1.4, OASIS.ry / ky * 1.4, 0, 0, 6.283); mg.fill();
    { const U = MURALHA, P = 330, pt = (x, y) => { const [a, b] = estica(x, y); return [a / kx, b / ky]; };   // a muralha do Ponto Final, com o vão do portal
      mg.strokeStyle = '#3e2e20'; mg.lineWidth = 3; mg.lineJoin = 'miter'; mg.beginPath();
      [[U.portal - P, U.y0], [U.x0, U.y0], [U.x0, U.y1], [U.x1, U.y1], [U.x1, U.y0], [U.portal + P, U.y0]].forEach(([x, y], i) => mg[i ? 'lineTo' : 'moveTo'](...pt(x, y))); mg.stroke(); }
    // embaixo da terra: outra folha, com os túneis por cima da duna (a de cima não mostra nada deles)
    const sg = mapaSub.getContext('2d'); sg.drawImage(mapa, 0, 0);
    const B = TUNEL.box; sg.fillStyle = '#3a2e24'; sg.fillRect(B[0] / kx, B[1] / ky, (B[2] - B[0]) / kx, (B[3] - B[1]) / ky);
    sg.fillStyle = '#a08a6a'; for (const r of SALAS) { const [x, y, w, h] = chaoSala(r); sg.fillRect(x / kx, y / ky, Math.max(2, w / kx), Math.max(2, h / ky)); }
    for (const g of [mg, sg]) { g.globalCompositeOperation = 'multiply'; g.fillStyle = '#e8d8b0'; g.fillRect(0, 0, PW, PH); g.globalCompositeOperation = 'source-over'; }
  }
  return {
    mapa, mapaSub,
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
  if (p.sub) {   // lá embaixo: só onde tem chão (salas e corredores)
    const AREAS = SALAS_E_CASAS;
    if (!AREAS.some(([x, y, w, h]) => p.x >= x && p.x <= x + w && p.y >= y && p.y <= y + h)) {
      let bx = p.x, by = p.y, bd = 1e9;
      for (const [x, y, w, h] of AREAS) { const cx = Math.max(x, Math.min(x + w, p.x)), cy = Math.max(y, Math.min(y + h, p.y)), d = Math.hypot(cx - p.x, cy - p.y); if (d < bd) { bd = d; bx = cx; by = cy; } }
      p.x = bx; p.y = by;
    }
    return;
  }
  if (dentroTunel(p.x, p.y, R)) {   // aqui em cima, a rocha dos túneis é parede
    const B = TUNEL.box, m = [p.x - (B[0] - R), B[2] + R - p.x, p.y - (B[1] - R), B[3] + R - p.y], k = m.indexOf(Math.min(...m));
    if (k === 0) p.x = B[0] - R; else if (k === 1) p.x = B[2] + R; else if (k === 2) p.y = B[1] - R; else p.y = B[3] + R;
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
