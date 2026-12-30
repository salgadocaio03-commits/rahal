// Luz que bate nas coisas (29/12/2026, `OPC.luzviva`, "Sombras do fogo" nas Opções): até onde cada fogo e lampião enxerga, com parede no meio, e o lado para onde a sombra cai.
// Só contas, sem desenho. Tudo no chão visto de cima, onde a altura do mapa aparece achatada (ACHATA).
export const ACHATA = 0.6;
const EMBAIXO = 110000;
const VAZADO = /jaula|gaiola|varal|cerca|escada|boca|bandeira|tenda|toldo|corda|trilho|ninho|ponte|arvore|palmeira|cacto|moita|lampiao|poste|fogueira|estabulo|placa|caixa_dagua|cais|jardim|estatua|fonte|mesa_serra|beliche|curral|roldana|guindaste|costela|estaca|carroca|vagoneta|fardo|barricada|bomba|ferro_velho|palafita|barco|pilha_toras/;
export function criaLuz({ M, AREAS, TUNEIS, sil }) {
  AREAS = AREAS.map(([x, y, w, h], i) => { const k = i < TUNEIS ? 24 : 60; return [x - k, y - 24, w + 2 * k, h + 24 + k, i < TUNEIS ? 60 : 230]; });   // nos túneis a parede do fundo é baixa; nas casas, alta
  const guardadas = new Map(); let quadro = 0, contas = 0, versao = 0, refez = 0;
  const alto = (c, base) => Math.max(30, Math.min(460, base - (c.y - c.oy)));
  const parede = c => c.tipo === 'peca' && !c.chao && !c.oculto && c.caixas && c.img && !VAZADO.test(c.nome || '') && (c.oy > 130 || c.base && /muro|portao/.test(c.base.t));
  // as paredes em volta de onde se olha: a lista do mapa inteiro só é varrida de vez em quando
  let muros = [], mx = 1e9, my = 1e9, mq = -99, mn = -1;
  function perto(x, y) {
    if (quadro - mq < 30 && mn === M.coisas.length && Math.abs(x - mx) < 1500 && Math.abs(y - my) < 1500) return;
    mx = x; my = y; mq = quadro; mn = M.coisas.length; muros = M.coisas.filter(c => Math.abs(c.x - x) < 4000 + (c.vao || 0) && Math.abs(c.y - y) < 4000 + (c.vao || 0) && parede(c));
  }
  function caixas(x, y, r) {   // as paredes ao alcance: [x0, y0, x1, y1, altura]
    const l = []; if (y > EMBAIXO) return l; perto(x, y);   // lá embaixo quem segura a luz é a rocha e a parede da casa; móvel só faz sombra
    for (const c of muros) { const v = r + 700 + (c.vao || 0); if (Math.abs(c.x - x) > v || Math.abs(c.y - y) > v) continue;
      for (const [a, b, w, h] of c.caixas) { const q = [c.x + a, c.y + b, c.x + a + w, c.y + b + h]; if (w < 26 && h < 26 || q[2] < x - r || q[0] > x + r || q[3] < y - r || q[1] > y + r) continue; q.push(alto(c, q[3]), c); l.push(q); } }
    return l;
  }
  const areas = (x, y, r) => AREAS.filter(([a, b, w, h]) => a < x + r && a + w > x - r && b < y + r && b + h > y - r);
  // o pé da luz: lampião de parede ilumina a partir do chão logo à frente dela
  function pe(z, sub) {
    let x = z.x, y = z.y + (z.h ?? (z.chama ? 90 : 30));
    if (sub) { let m = null, d = 1e9; for (const [a, b, w, h] of areas(x, y, 400)) { const px = Math.max(a + 6, Math.min(a + w - 6, x)), py = Math.max(b + 6, Math.min(b + h - 6, y)), e = Math.hypot(px - x, py - y); if (e < d) { d = e; m = [px, py]; } } if (m) [x, y] = m; }
    for (const q of caixas(x, y, 8)) if (x > q[0] && x < q[2] && y > q[1] && y < q[3]) y = q[3] + 5;
    return [x, y];
  }
  function bate(x, y, dx, dy, R, B) {   // onde o raio para, e em qual parede
    let t = R, q = null, sul = false;
    for (const b of B) {
      if (x > b[0] && x < b[2] && y > b[1] && y < b[3]) continue;
      const ax = (b[0] - x) / dx, bx = (b[2] - x) / dx, ay = (b[1] - y) / dy, by = (b[3] - y) / dy;
      const e = Math.max(Math.min(ax, bx), Math.min(ay, by)), s = Math.min(Math.max(ax, bx), Math.max(ay, by));
      if (e > 0 && e < s && e < t) { t = e; q = b; sul = dy < 0 && Math.min(ay, by) >= Math.min(ax, bx); }
    }
    return [t, q, sul];
  }
  function sai(x, y, dx, dy, R, A) {   // lá embaixo: até onde o chão continua
    let t = 0;
    for (let i = 0; i < 12 && t < R; i++) {
      let n = t; const px = x + dx * (t + 0.5), py = y + dy * (t + 0.5);
      for (const [a, b, w, h] of A) if (px >= a && px <= a + w && py >= b && py <= b + h) n = Math.max(n, Math.min(Math.max((a - x) / dx, (a + w - x) / dx), Math.max((b - y) / dy, (b + h - y) / dy)));
      if (n <= t + 0.01) break; t = n;
    }
    return Math.min(t, R);
  }
  // o que decide o molde: se nada disso mudou, não há por que pintar de novo
  const marca = B => B.map(q => { const s = sil(q[5]); return q[5].x + ',' + q[5].y + ',' + q[0] + ',' + q[1] + ',' + q[2] + ',' + (s ? s[0].width : 0); }).join(';');
  function calcula(x, y, r, sub, f0, B, mk) {
    contas++;
    const R = r * 1.1 + 130, A = sub ? areas(x, y, R) : null, ang = [], ret = sub ? A.map(([a, b, w, h]) => [a, b, a + w, b + h]) : [];
    for (const p of B) for (const q of B) if (p[5] !== q[5] && p[0] < q[2] + 30 && q[0] < p[2] + 30 && p[1] < q[3] && q[1] < p[3] && Math.abs(p[3] - q[3]) < 60) p[3] = Math.max(p[3], q[3]);   // parede encostada em parede: uma face só
    for (let i = 0; i < 96; i++) ang.push(i / 96 * 6.28319 - 3.14159);
    for (const q of [...B, ...ret]) for (const [a, b] of [[0, 1], [2, 1], [0, 3], [2, 3]]) { const g = Math.atan2(q[b] - y, q[a] - x); ang.push(g - 0.0008, g, g + 0.0008); }
    ang.sort((a, b) => a - b);
    const K = 0.25, faces = [], pts = []; let ant = null;
    for (const g of ang) {
      const dx = Math.cos(g) || 1e-9, dy = Math.sin(g) || 1e-9; let [t, q, sul] = bate(x, y, dx, dy, R, B), H = q && sul ? q[4] : 0;
      if (sub) { const s = sai(x, y, dx, dy, R, A); if (s < t) { t = s; q = 'rocha'; const fy = y + dy * s; const k = dy < 0 && A.find(k => Math.abs(k[1] - fy) < 1.5); sul = !!k; H = k ? k[4] : 0; } }
      const u = { x: dx * t, y: dy * t, q, sul }; pts.push(u);
      if (ant && ant.sul && u.sul && ant.q === u.q && Math.abs(ant.y - u.y) < 3) { const f = faces[faces.length - 1]; if (f && f.q === u.q && Math.abs(f.x1 - ant.x) < 0.01) f.x1 = u.x; else faces.push({ q: u.q, x0: ant.x, x1: u.x, y: u.y, H }); }
      ant = u;
    }
    // o molde: branco onde a luz chega. Tamanho de um quarto, como o quadro da noite
    const m = f0 && f0.meio === Math.ceil(R * K) ? f0.m : document.createElement('canvas'), meio = Math.ceil(R * K), cx = m.getContext('2d');
    if (m.width !== meio * 2 || m.height !== meio * 2) m.width = m.height = meio * 2; else { cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalCompositeOperation = 'source-over'; cx.clearRect(0, 0, meio * 2, meio * 2); }
    cx.setTransform(K, 0, 0, K, meio, meio); cx.fillStyle = '#fff'; cx.beginPath(); pts.forEach((u, i) => i ? cx.lineTo(u.x, u.y) : cx.moveTo(u.x, u.y)); cx.fill();
    for (const f of faces) if (f.q !== 'rocha') { const d = 60; cx.fillRect(f.x0 - 2, f.y - d, f.x1 - f.x0 + 4, d + 3); }   // o chão entre o pé do desenho e a beira da caixa
    for (const f of faces) if (f.q === 'rocha') cx.fillRect(f.x0, f.y - f.H, f.x1 - f.x0, f.H + 2);
    // cada parede tapa o chão claro atrás dela, com o contorno do desenho; a face virada para a luz fica acesa
    for (const c of [...new Set(B.map(q => q[5]))].sort((a, b) => a.y - b.y)) {
      const s = sil(c); if (!s) continue; const [im, ax, ay, w, h] = s, px = c.x - x - ax, py = c.y - y - ay;
      const pe0 = Math.max(...B.filter(q => q[5] === c).map(q => q[3]));   // abaixo do pé da parede é chão: quem passa na frente não escurece
      cx.save(); cx.beginPath(); cx.rect(px, py, w, pe0 - py); cx.clip(); cx.globalCompositeOperation = 'destination-out'; cx.drawImage(im, px, py, w, h); cx.restore();
      const F = faces.filter(f => f.q[5] === c); if (!F.length) continue;
      cx.save(); cx.beginPath(); for (const f of F) cx.rect(f.x0 - 34, f.y - f.H - 4, f.x1 - f.x0 + 68, f.H + 64); cx.clip(); cx.drawImage(im, px, py, w, h); cx.restore();
    }
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalCompositeOperation = 'copy'; cx.filter = 'blur(1.1px)'; cx.drawImage(m, 0, 0); cx.filter = 'none'; cx.globalCompositeOperation = 'source-over';   // beira macia, sem serrinha
    return { x, y, r, m, meio, n: quadro, mk, v: ++versao, t: f0 ? f0.t : {} };   // t: as pinturas prontas (jogo.js), refeitas quando v muda
  }
  function forma(z, sub) {   // guardada enquanto a luz não se mexe; refeita de tempos em tempos, porque o mundo muda
    const r = z.r0 || z.r, k = z.mao ? 'mao' : `${z.x | 0}|${z.y | 0}|${Math.round(r / 30)}|${sub ? 1 : 0}`; let f = guardadas.get(k);
    const andou = f && z.mao && (f.zx !== z.x || f.zy !== z.y || f.sub !== sub || Math.abs(f.r - r) > 6);
    if (f && !andou && (quadro - f.n < 240 + (z.x & 63) || refez === quadro)) { f.uso = quadro; return f; }
    if (andou && f.uso === quadro) return f;
    let [x, y] = pe(z, sub); x = Math.round(x / 4) * 4; y = Math.round(y / 4) * 4;
    const B = caixas(x, y, r * 1.1 + 130), mk = marca(B); if (f && !andou) refez = quadro;
    // parada e com as mesmas paredes, ou andando em campo aberto: a pintura guardada serve
    if (f && f.mk === mk && f.sub === sub && Math.abs(f.r - r) <= 6 && (f.x === x && f.y === y || !sub && !B.length)) { f.x = x; f.y = y; f.n = quadro; }
    else f = calcula(x, y, r, sub, f, B, mk);
    f.zx = z.x; f.zy = z.y; f.sub = sub; f.uso = quadro; guardadas.set(k, f);
    if (guardadas.size > 40) for (const [a, b] of guardadas) if (quadro - b.uso > 60) guardadas.delete(a);
    return f;
  }
  const ve = (f, x, y, B) => { const dx = x - f.x || 1e-6, dy = y - f.y || 1e-6; return bate(f.x, f.y, dx, dy, 1, B)[0] >= 1; };
  return { forma, ve, caixas, parede, passo: () => { quadro++; }, contas: () => contas };
}
