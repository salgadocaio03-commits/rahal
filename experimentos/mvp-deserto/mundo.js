// Rahal, mini teste: o mapa. Lugares, peças, chão de areia pintado pixel a pixel, colisão e o que já foi descoberto.

export const MW = 4400, MH = 3000;
export const LUGAR = {
  poco: { x: 1400, y: 1500, nome: 'Poço' },
  onibus: { x: 2750, y: 1050, nome: 'Posto 7' },
  cisterna: { x: 820, y: 600, nome: 'Cisterna' },
  acampamento: { x: 3850, y: 1480, nome: 'Acampamento' },
  ossada: { x: 1900, y: 2620, nome: 'Ossada' },
  ferrugem: { x: 3560, y: 470, nome: 'Posto da Ferrugem' },
  pedreira: { x: 3240, y: 250, nome: 'Pedreira' },
  salina: { x: 560, y: 2720, nome: 'Salina' },
};
// Minério, pensado para não sobrar: poucos veios, cada um com carga pequena que volta devagar (por dia de jogo).
// O ferro fica longe das lojas ou perto de perigo; o cobre, raro, só onde o Rastejante caça ou no canto mais longe;
// o sal, na salina do sudoeste, longe de tudo. Carregar pesa: a mochila decide quanto vale cada viagem.
export const VEIOS = [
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
export const MINERIO = {
  ferro: { carga: 4, volta: 1, cada: 1, tempo: 2.6, img: 'veio_ferro', vazio: 'veio_vazio', verbo: 'Minerar ferro' },
  cobre: { carga: 3, volta: 1, cada: 2, tempo: 3.4, img: 'veio_cobre', vazio: 'veio_vazio', verbo: 'Minerar cobre' },
  sal: { carga: 5, volta: 1, cada: 1, tempo: 1.9, img: 'laje_sal', vazio: 'laje_sal', verbo: 'Cortar sal' },
};
export const TRILHAS = [
  [[1400, 1560], [1800, 1420], [2250, 1240], [2600, 1140], [2780, 1150]],
  [[1380, 1480], [1200, 1150], [1000, 860], [860, 680]],
  [[2960, 1150], [3300, 1300], [3650, 1470], [3780, 1560]],
  [[1420, 1580], [1600, 2000], [1820, 2480]],
  [[2900, 1000], [3150, 780], [3420, 560], [3540, 520]],
];

let semente = 20261217;
export const sorte = () => ((semente = (semente * 16807) % 2147483647) / 2147483647);
export const entre = (a, b) => a + sorte() * (b - a);

export function montaMundo(cen, IMG, AREIA, SAL) {
  const coisas = [];
  function poe(nome, x, y, extra = {}) {
    const p = cen.pecas[nome];
    const c = { tipo: 'peca', nome, x, y, img: IMG[nome], ox: p.pe[0], oy: p.pe[1], raio: p.raio, ...extra };
    coisas.push(c);
    return c;
  }
  const L = LUGAR;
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
  // lampiões ao longo das trilhas (acendem à noite)
  const LAMP = [[1530, 1440], [2560, 1160], [2990, 1110], [990, 730], [640, 660], [2050, 1310], [1150, 1080], [1760, 2430], [3460, 1360]];
  LAMP.forEach(([x, y]) => poe('lampiao', x, y, { luz: true }));
  const lampioes = coisas.filter(c => c.nome === 'lampiao');
  // montes de ferro velho
  const MONTES = [[700, 1100], [1900, 700], [3300, 800], [2300, 1800], [1100, 2050], [2600, 2400], [3400, 2200], [500, 2500],
    [3980, 1700], [4120, 1200], [2150, 2780], [3000, 520], [420, 320], [1600, 360]]
    .map(([x, y], i) => poe('sucata', x, y, { usa: 'sucata', alcance: 105, n: i, vazioDia: -1, brilho: sorte() * 3 }));
  // veios de minério e a salina
  const veios = VEIOS.map(([min, x, y], i) => poe(MINERIO[min].img, x, y, { usa: 'veio', min, n: i, carga: MINERIO[min].carga, alcance: 110 }));
  for (let k = 0; k < 14; k++) { const a = sorte() * 6.28, d = 60 + sorte() * 260; poe('sal', L.salina.x + Math.cos(a) * d, L.salina.y + Math.sin(a) * d * 0.5, { chao: true }); }
  // pedras, arbustos e sal, espalhados sem cair em cima dos lugares e das trilhas
  const longe = (x, y, d) => coisas.every(c => Math.hypot(c.x - x, c.y - y) > d + (c.raio || 40)) &&
    Object.values(L).every(l => Math.hypot(l.x - x, l.y - y) > 330) &&
    TRILHAS.every(t => t.every(([tx, ty]) => Math.hypot(tx - x, ty - y) > 130));
  for (const [x, y] of [[300, 1300], [2050, 980], [3600, 620], [1000, 2650], [4100, 2600], [2950, 1820], [620, 200], [3300, 2700], [4200, 400]])
    if (longe(x, y, 60)) poe('pedra_grande', x, y);
  const espalha = (nome, n, d) => { for (let i = 0, t = 0; i < n && t < 3000; t++) { const x = entre(80, MW - 80), y = entre(220, MH - 40); if (longe(x, y, d)) { poe(nome, x, y, nome === 'sal' ? { chao: true } : {}); i++; } } };
  espalha('pedra_pequena', 34, 90); espalha('arbusto', 26, 110); espalha('sal', 18, 80);

  const chao = pintaChao(coisas.filter(c => c.nome === 'sal'), AREIA, SAL);
  // mapa de papel: o chão reduzido, com tom de papel
  const mapa = document.createElement('canvas'); mapa.width = 440; mapa.height = 300;
  const mg = mapa.getContext('2d'); mg.imageSmoothingEnabled = true; mg.drawImage(chao, 0, 0, 440, 300);
  mg.globalCompositeOperation = 'multiply'; mg.fillStyle = '#e8d8b0'; mg.fillRect(0, 0, 440, 300);
  return { coisas, MONTES, lampioes, fogueira, caixaF, chao, mapa, veios, jaula };
}

function pintaChao(sais, AREIA, SAL) {
  const chao = document.createElement('canvas'); chao.width = MW; chao.height = MH;
  const g = chao.getContext('2d'), im = g.createImageData(MW, MH), d = im.data;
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
  const naTrilha = (x, y) => {
    let m = 1e9;
    for (const T of TRILHAS) for (let i = 0; i < T.length - 1; i++) {
      const [ax, ay] = T[i], [bx, by] = T[i + 1], dx = bx - ax, dy = by - ay;
      const t = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)));
      m = Math.min(m, Math.hypot(x - ax - dx * t, y - ay - dy * t));
    }
    return m;
  };
  const mist = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const T = [mist(AREIA[1], AREIA[2], 0.35), mist(AREIA[1], AREIA[2], 0.72), mist(AREIA[1], AREIA[2], 0.86), AREIA[2], mist(AREIA[2], AREIA[3], 0.4), mist(AREIA[2], AREIA[3], 0.7)];
  const TG = 8, tw = Math.ceil(MW / TG) + 1, th = Math.ceil(MH / TG) + 1, dt = new Float32Array(tw * th);
  for (let y = 0; y < th; y++) for (let x = 0; x < tw; x++) dt[y * tw + x] = naTrilha(x * TG, y * TG);
  for (let y = 0; y < MH; y++) {
    for (let x = 0; x < MW; x++) {
      const duna = ruido(g1, x, y * 1.7, 340) * 0.75 + ruido(g2, x, y * 1.5, 110) * 0.25;
      let tom = duna < 0.33 ? 2 : duna < 0.6 ? 3 : 4;
      const onda = Math.sin(x * 0.035 + y * 0.1 + duna * 18);   // marcas finas de vento
      if (onda > 0.985) tom = Math.max(1, tom - 1);
      else if (onda > 0.955 && onda < 0.97) tom = Math.min(5, tom + 1);
      const r = sorte();
      if (r < 0.012) tom = Math.min(5, tom + 1); else if (r < 0.02) tom = Math.max(1, tom - 1);
      const fx = x / TG, fy = y / TG, ix = fx | 0, iy = fy | 0, kx = fx - ix, ky = fy - iy, j = iy * tw + ix;   // distância suave
      const tr = (dt[j] * (1 - kx) + dt[j + 1] * kx) * (1 - ky) + (dt[j + tw] * (1 - kx) + dt[j + tw + 1] * kx) * ky;
      const borda = 40 + ruido(g2, x, y, 30) * 18;
      if (tr < borda) tom = r < 0.06 ? 1 : 2;                   // trilha batida
      if (r > 0.9994) tom = 0;                                   // pedrinha escura
      let c = T[tom];
      // a salina: crosta branca rachada em placas, que se desfaz em areia nas bordas
      const sx = (x - LUGAR.salina.x) / 470, sy = (y - LUGAR.salina.y) / 250, ds = Math.sqrt(sx * sx + sy * sy);
      if (ds < 1.15) {
        const k = 1 - ds + (ruido(g2, x, y, 40) - 0.5) * 0.7;
        if (k > 0.12) {
          const n = ruido(g1, x * 3, y * 3, 60);
          const racha = Math.abs(Math.sin(x * 0.043 + n * 7)) < 0.035 || Math.abs(Math.sin(y * 0.071 + x * 0.018 + n * 6)) < 0.04;
          c = racha ? SAL[1] : k > 0.35 ? (r < 0.5 ? SAL[3] : SAL[2]) : mist(T[tom], SAL[2], 0.55);
        }
      }
      const i = (y * MW + x) * 4;
      d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
    }
  }
  g.putImageData(im, 0, 0);
  g.fillStyle = `rgb(${mist(AREIA[1], AREIA[2], 0.45).join(',')})`;   // pegadas velhas nas trilhas
  for (const Tr of TRILHAS) for (let i = 0; i < Tr.length - 1; i++) {
    const [ax, ay] = Tr[i], [bx, by] = Tr[i + 1], n = Math.hypot(bx - ax, by - ay) / 26;
    for (let k = 0; k < n; k++) { const t = k / n; g.fillRect(Math.round(ax + (bx - ax) * t), Math.round(ay + (by - ay) * t + (k % 2 ? 7 : -7)), 5, 3); }
  }
  g.fillStyle = `rgb(${SAL[1].join(',')})`;                       // crostas de sal
  for (const s of sais) for (let k = 0; k < 60; k++) {
    const a = sorte() * 6.28, dd = sorte() * 60;
    g.fillRect(Math.round(s.x + Math.cos(a) * dd), Math.round(s.y + Math.sin(a) * dd * 0.5), 2 + (sorte() * 3 | 0), 1 + (sorte() * 2 | 0));
  }
  return chao;
}

// empurra quem anda (p com x, y) para fora das peças e das outras pessoas
export function empurra(p, coisas, gente, R = 16) {
  for (const c of coisas) {
    if (c.chao || c.tipo !== 'peca') continue;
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
    const dx = p.x - o.x, dy = (p.y - o.y) * 1.8, d = Math.hypot(dx, dy), min = 30;
    if (d < min && d > 0.001) { p.x = o.x + dx / d * min; p.y = o.y + dy / d * min / 1.8; }
  }
  p.x = Math.max(40, Math.min(MW - 40, p.x)); p.y = Math.max(190, Math.min(MH - 12, p.y));
}

// o que já foi visto, numa grade de 200 em 200 pixels (para o mapa de papel)
export const CEL = 200, GW = Math.ceil(MW / CEL), GH = Math.ceil(MH / CEL);
export function descobre(visto, x, y, raio = 520) {
  for (let cy = 0; cy < GH; cy++) for (let cx = 0; cx < GW; cx++)
    if (Math.hypot(cx * CEL + CEL / 2 - x, (cy * CEL + CEL / 2 - y) * 1.2) < raio) visto[cy * GW + cx] = 1;
}
