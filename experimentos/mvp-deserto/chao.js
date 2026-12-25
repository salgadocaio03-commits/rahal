// Rahal, mini teste: as contas da areia, pixel a pixel, sem nada de tela. Rodam no ajudante (chao_ajudante.js), que pinta o chão
// ao lado do jogo sem fazer ele parar, e também aqui dentro, quando um pedaço é preciso na hora.
export const CH = 512;   // o tamanho de um pedaço do chão
export const hash = (x, y) => { let h = (x * 374761393 + y * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
// v53: placas de sal de seis lados, como as de verdade: cada uma com borda alta (clara em cima, com sombra embaixo)
const BR = [[214, 208, 198], [232, 227, 218], [240, 236, 228], [250, 248, 242], [186, 180, 174], [150, 140, 128], [206, 194, 174]];
const PX = 92, PY = 58, ponto = (i, j) => [(i + 0.5 + (j & 1) * 0.5 + (hash(i, j * 3 + 1) - 0.5) * 0.62) * PX, (j + 0.5 + (hash(i * 5 + 2, j) - 0.5) * 0.62) * PY];

// D: { gw, gh, g1, g2, T, SAL, SALINAS, B1, B2, REGIOES, MW, MH }, só números: vai igual para o ajudante
export function criaPintor(D) {
  const { gw, gh, g1, g2, T, SAL, SALINAS, B1, B2, REGIOES, VZ } = D;
  const ruido = (a, x, y, esc) => {
    const fx = x / esc, fy = y / esc, ix = Math.floor(fx), iy = Math.floor(fy), tx = fx - ix, ty = fy - iy;
    const sx = tx * tx * (3 - 2 * tx), sy = ty * ty * (3 - 2 * ty);
    const i0 = (iy % (gh - 1)) * gw + (ix % (gw - 1));
    const v00 = a[i0], v10 = a[i0 + 1], v01 = a[i0 + gw], v11 = a[i0 + gw + 1];
    return (v00 + (v10 - v00) * sx) + ((v01 + (v11 - v01) * sx) - (v00 + (v10 - v00) * sx)) * sy;
  };
  // o mesmo ruido() para uma linha inteira (x0, x0 + 1, x0 + 2...): só refaz a conta quando troca de quadrado da grade
  function ruidoLinha(a, x0, y, esc, r) {
    const fy = y / esc, iy = Math.floor(fy), ty = fy - iy, sy = ty * ty * (3 - 2 * ty), li = (iy % (gh - 1)) * gw;
    let era = -1, v00 = 0, d0 = 0, v01 = 0, d1 = 0;
    for (let k = 0; k < CH; k++) {
      const fx = (x0 + k) / esc, ix = Math.floor(fx), tx = fx - ix, sx = tx * tx * (3 - 2 * tx);
      if (ix !== era) { era = ix; const i0 = li + (ix % (gw - 1)); v00 = a[i0]; d0 = a[i0 + 1] - v00; v01 = a[i0 + gw]; d1 = a[i0 + gw + 1] - v01; }
      const c = v00 + d0 * sx; r[k] = c + ((v01 + d1 * sx) - c) * sy;
    }
  }
  const mist = (a, b, k) => [Math.round(a[0] + (b[0] - a[0]) * k), Math.round(a[1] + (b[1] - a[1]) * k), Math.round(a[2] + (b[2] - a[2]) * k)];
  // o tom da duna num ponto (sem os detalhes): serve para o pedaço e para o mapa de papel
  const duna = (x, y) => ruido(g1, x, y * 1.7, 340) * 0.75 + ruido(g2, x, y * 1.5, 110) * 0.25;
  const salina = (x, y) => { let k = -1; for (const S of SALINAS) { const sx = (x - S.x) / S.rx, sy = (y - S.y) / S.ry, ds = Math.sqrt(sx * sx + sy * sy); if (ds < 1.15) k = Math.max(k, 1 - ds + (ruido(g2, x, y, 40) - 0.5) * 0.7); } return k; };
  const oval = (P, x, y) => { const a = (x - P.x) / P.rx, b = (y - P.y) / P.ry; return 1 - Math.sqrt(a * a + b * b); };
  const fundoBranco = (x, y) => Math.max(oval(B1, x, y), oval(B2, x, y));
  function placas(bv, x0, y) {
    const cj = Math.floor(y / PY), pts = [];
    for (let j = cj - 1; j <= cj + 1; j++) for (let i = Math.floor(x0 / PX) - 2; i <= Math.floor((x0 + CH) / PX) + 1; i++) { const [a, b] = ponto(i, j); pts.push(a, (b - y) * 1.55, (hash(i + 9, j + 4) * 3 | 0)); }
    for (let k = 0; k < bv.length; k++) {
      const x = x0 + k * 2; let d1 = 1e9, d2 = 1e9, q = 0, qy = 0, q2y = 0;
      for (let n = 0; n < pts.length; n += 3) {
        const dx = pts[n] - x; if (dx > 130 || dx < -130) continue;
        const dd = dx * dx + pts[n + 1] * pts[n + 1];
        if (dd < d1) { d2 = d1; q2y = qy; d1 = dd; q = pts[n + 2]; qy = pts[n + 1]; } else if (dd < d2) { d2 = dd; q2y = pts[n + 1]; }
      }
      const b = Math.sqrt(d2) - Math.sqrt(d1);
      bv[k] = b < 3 ? 3 : b < 6.5 ? (q2y < qy ? 0 : 2) : b < 9 && q2y < qy ? 4 * (hash(x, y) < 0.35) || q % 2 + 1 : hash(x, y) < 0.03 ? 0 : q ? 1 : 2;
    }
  }
  // v56: o desenho do chão de cada região, em cima dos tons da duna
  function tomDaRegiao(id, x, y, tom, du, r, trilha, placa) {
    if (trilha) return r < 0.06 ? 0 : 1;
    if (id === 'canions') {   // camadas de rocha deitadas, com degraus
      const c = (y + ruido(g1, x, y, 260) * 190) % 96;
      return c < 3 ? 0 : c < 7 ? 1 : c > 90 ? 5 : r < 0.02 ? 1 : c < 44 ? tom : Math.min(5, tom + 1);
    }
    if (id === 'cinzas') return du > 0.66 && r < 0.09 ? 1 : r > 0.997 ? 0 : r < 0.05 ? Math.min(5, tom + 1) : tom;   // cinza fofa, com carvão nas partes altas
    if (id === 'baia') return placa === 3 ? 1 : placa === 0 ? 2 : r > 0.9985 ? 0 : placa === 2 ? 4 : tom === 4 ? 4 : 3;   // lama seca rachada
    if (id === 'verde') {   // capim: tufos curtos, mais fechados nas baixadas
      const h = hash(x >> 1, (y + (x >> 1) * 5) >> 3), f = ruido(g2, x, y, 90);
      return h < 0.16 ? (f < 0.45 ? 1 : 2) : h > 0.9 ? 5 : f < 0.3 ? 2 : tom;
    }
    if (id === 'dunas') {   // ondas grandes, com a crista clara e a sombra atrás dela
      const o = (y * 0.0042 + ruido(g1, x, y, 520) * 2.2 + x * 0.0006) % 1;
      return o < 0.02 ? 5 : o < 0.09 ? 1 : o < 0.2 ? 2 : o > 0.9 ? 5 : tom;
    }
    return r > 0.9988 ? 5 : r < 0.1 ? Math.max(0, tom - 1) : (y + ruido(g1, x, y, 90) * 60) % 34 < 2 ? 5 : tom;   // a tempestade: areia riscada de vento, com caco de vidro
  }
  // v74: a areia fofa do Vazio: manchas claras e macias que prendem o pé. De 0 (firme) para cima (fofa)
  const FOFO = 1100, naBeira = (x, y) => { const a = (x - VZ.x) / VZ.rx, b = (y - VZ.y) / VZ.ry, k = 1 - Math.sqrt(a * a + b * b); return k <= 0 ? -1 : Math.min(0, k * 4 - 0.4); };
  const fofa = (x, y) => { const k = naBeira(x, y); return k <= -1 ? -1 : ruido(g1, x, y * 1.5, FOFO) * 0.8 + ruido(g2, x, y * 1.3, 260) * 0.2 - 0.6 + k; };
  const BEIRA = 0.5, VD = REGIOES.find(Q => Q.id === 'verde'), SECO = [];
  for (let q = 0; q < 5; q++) for (let t = 0; t < 6; t++) SECO.push(mist(T[t], mist(VD.t[t], [178, 158, 92], 0.45 - q * 0.05), q * 0.17));
  const l1 = new Float64Array(CH), l2 = new Float64Array(CH), l3 = new Float64Array(CH), l4 = new Float64Array(CH), l5 = new Float64Array(CH), l6 = new Float64Array(CH);
  // J: { x0, y0, d (os pontos), TG, tw, dt (distância até a trilha), trilha, temSal, bra, reg (posições em REGIOES), bv, py }
  function linha(J) {
    const { x0, y0, d, trilha, TG, tw, dt, temSal, bra, bv, vaz } = J, reg = J.reg, py = J.py++, y = y0 + py;
    if (bv && !(py & 1)) placas(bv, x0, y);
    ruidoLinha(g1, x0, y * 1.7, 340, l1); ruidoLinha(g2, x0, y * 1.5, 110, l2);
    if (reg.length) ruidoLinha(g2, x0, y, 700, l3);
    if (bra) ruidoLinha(g2, x0, y, 40, l4);
    if (vaz) { ruidoLinha(g1, x0, y * 1.5, FOFO, l5); ruidoLinha(g2, x0, y * 1.3, 260, l6); }
    for (let px = 0; px < CH; px++) {
      const x = x0 + px, du = l1[px] * 0.75 + l2[px] * 0.25;
      let tom = du < 0.33 ? 2 : du < 0.6 ? 3 : 4, corTrilha = false;
      const onda = Math.sin(x * 0.035 + y * 0.1 + du * 18);   // marcas finas de vento
      if (onda > 0.985) tom = Math.max(1, tom - 1);
      else if (onda > 0.955 && onda < 0.97) tom = Math.min(5, tom + 1);
      const r = hash(x, y);
      if (r < 0.012) tom = Math.min(5, tom + 1); else if (r < 0.02) tom = Math.max(1, tom - 1);
      if (trilha) {
        const fx = px / TG, fy = py / TG, ix = fx | 0, iy = fy | 0, kx = fx - ix, ky = fy - iy, k = iy * tw + ix;
        const tr = (dt[k] * (1 - kx) + dt[k + 1] * kx) * (1 - ky) + (dt[k + tw] * (1 - kx) + dt[k + tw + 1] * kx) * ky;
        if (tr < 40 + ruido(g2, x, y, 30) * 18) { tom = r < 0.06 ? 1 : 2; corTrilha = true; }   // trilha batida
      }
      if (vaz && !corTrilha) {   // firme: areia mais escura, com pedrisco. Fofa: clara, lisa, com ondinhas largas
        const b = naBeira(x, y), f = l5[px] * 0.8 + l6[px] * 0.2 - 0.6 + b;
        if (f > 0 && (f > 0.02 || r < f * 50)) { const o = Math.sin(y * 0.16 + x * 0.018 + l2[px] * 9); tom = o > 0.86 ? 3 : r < 0.03 ? 4 : 5; if (f < 0.012) tom = 1; }
        else if (b > -1) { if (tom > 2 && r < 0.42 * (1 + b * 2.5)) tom--; else if (r > 0.9965) tom = 0; }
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
      for (const n of reg) {   // v56: cada região tem o seu chão, com a beira se desfazendo na areia
        const Q = REGIOES[n], ex = (x - Q.x) / Q.rx, ey = (y - Q.y) / Q.ry, k = 1 - Math.sqrt(ex * ex + ey * ey) + (du - 0.5) * 0.12 + (l3[px] - 0.5) * 0.1;
        if (k <= 0 || (k < 0.05 && r > k * 20)) {   // v73: em volta do Verde a areia vai pegando cor de capim seco, em manchas, antes de virar mato
          if (Q.id === 'verde' && k > -BEIRA && !corTrilha) { const q = (1 + k / BEIRA) * 4.4 + (l2[px] - 0.5) * 3 + (r - 0.5) * 0.5 | 0; if (q > 0) cor = SECO[Math.min(4, q) * 6 + tom]; }
          continue;
        }
        cor = Q.t[tomDaRegiao(Q.id, x, y, tom, du, r, corTrilha, bv && bv[px >> 1])];
      }
      if (bra) {   // v53: o sal cobre tudo, menos a trilha, que fica só encardida
        const k = fundoBranco(x, y) + (du - 0.5) * 0.16 + (l4[px] - 0.5) * 0.05;
        if (k > 0.05) { const pisado = tom <= 2 && trilha && corTrilha; cor = pisado ? BR[6] : r > 0.9994 ? BR[5] : BR[bv[px >> 1]]; }
        else if (k > 0) cor = r < k * 16 ? BR[1] : mist(T[tom], SAL[2], 0.45);
        else if (k > -0.05 && r < (k + 0.05) * 3) cor = SAL[2];
      }
      const i = (py * CH + px) * 4;
      d[i] = cor[0]; d[i + 1] = cor[1]; d[i + 2] = cor[2]; d[i + 3] = 255;
    }
  }
  // o mapa de papel: a duna, as regiões e o sal numa amostra grossa do mundo inteiro
  function papel(PW, PH) {
    const d = new Uint8ClampedArray(PW * PH * 4), kx = D.MW / PW, ky = D.MH / PH;
    for (let j = 0; j < PH; j++) for (let i = 0; i < PW; i++) {
      const x = (i + 0.5) * kx, y = (j + 0.5) * ky, du = duna(x, y);
      let cor = T[du < 0.33 ? 2 : du < 0.6 ? 3 : 4];
      if (salina(x, y) > 0.2) cor = SAL[2];
      for (const Q of REGIOES) { const ex = (x - Q.x) / Q.rx, ey = (y - Q.y) / Q.ry; if (ex * ex + ey * ey < 1.3 && 1 - Math.sqrt(ex * ex + ey * ey) + (du - 0.5) * 0.12 + (ruido(g2, x, y, 700) - 0.5) * 0.1 > 0) cor = Q.t[du < 0.33 ? 2 : du < 0.6 ? 3 : 4]; else if (Q.id === 'verde') { const k = 1 - Math.sqrt(ex * ex + ey * ey); if (k > -BEIRA) cor = SECO[Math.max(0, Math.min(4, (1 + k / BEIRA) * 4.4 | 0)) * 6 + (du < 0.33 ? 2 : du < 0.6 ? 3 : 4)]; } }
      { const k = fundoBranco(x, y) + (du - 0.5) * 0.16; if (k > 0.03) cor = BR[k < 0.07 ? 0 : hash(i, j) < 0.2 ? 0 : 1]; }
      const p = (j * PW + i) * 4; d[p] = cor[0]; d[p + 1] = cor[1]; d[p + 2] = cor[2]; d[p + 3] = 255;
    }
    return d;
  }
  return { linha, papel, ruido, fofa };
}
