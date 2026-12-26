// Rahal, mini jogo: a mina de cobre da Vila na Pedra e a cidade velha em cima do paredão (26/12/2026).
// A mina: o Tonico desce você na gaiola; cavar sem parar solta pedra, corda gasta fica quieta antes de arrebentar. A cidade velha:
// casas vazias, pontes de corda, vento que empurra e um homem que mora lá. Nada avisa, nada tranca. Estado: G.cobre.
import { LUGARES_NOVOS as N } from './terras.js?v=82';
import { ITENS } from './itens.js?v=82';
import { ROLDANA, GAIOLA } from './vilapedra.js?v=82';

const M0 = [47500, 133900], V0 = [52300, 133400], L = N.vilapedra;
export const PE_DO_PAREDAO = { x: L.x + 540, y: L.y - 770 };   // onde a pedra tem degrau comido e a corda pega
const s = (dx, dy, w, h) => [V0[0] + dx, V0[1] + dy, w, h];
export const COBRE_CASA = { id: 'cobreM', nome: 'a mina de cobre', fundo: true, cor: 4, sala: [M0[0] + 100, M0[1], 1300, 320], porta: GAIOLA, entra: [M0[0] + 270, M0[1] + 150], salas: [[M0[0] + 100, M0[1], 1300, 320], [M0[0] + 1000, M0[1] + 300, 200, 520], [M0[0], M0[1] + 800, 2000, 360]] };
const PRACAS = { a: s(0, 900, 700, 420), b: s(1100, 700, 900, 700), c: s(1150, 0, 1000, 390), d: s(2400, 760, 640, 520), e: s(2510, 60, 420, 380) };
const PONTES = [s(690, 1060, 420, 86), s(1480, 380, 86, 330), s(1990, 980, 420, 86), s(2140, 180, 380, 86), s(2560, 430, 86, 340)];
export const VELHA_CASA = { id: 'velhaP', nome: 'a cidade velha', vila: true, velha: true, sala: PRACAS.a, porta: PE_DO_PAREDAO, entra: [V0[0] + 150, V0[1] + 1130], salas: [...Object.values(PRACAS), ...PONTES] };
const VELHA = [V0[0] - 700, V0[1] - 1000, 4500, 3800], v = (x, y) => [V0[0] + x, V0[1] + y];
export const naVelha = (x, y) => x > VELHA[0] && x < VELHA[0] + VELHA[2] && y > VELHA[1] && y < VELHA[1] + VELHA[3];
// os veios de cobre (a ordem não muda: o save guarda a carga por ela)
const VEIOS = [[850, 58], [320, 866], [760, 858], [1360, 858], [1780, 866]];
const ACHADOS = [[...v(1290, 330), 'bau_casa'], [...v(2060, 330), 'caixote'], [...v(2860, 400), 'caixote'], [...v(2960, 1210), 'bau_casa'], [...v(60, 960), 'barril']];
export const LUTA_VELHA = [{ arma: 'picareta', x: V0[0] + 2700, y: V0[1] + 1120, dentro: true, nome: 'Nó-Cego', grupo: 'velha', cacado: 'noCego', vida: 2.3, manha: 3, roupa: { tronco: 'jaqueta', cabeca: 'lenco', pernas: 'calca' } }];

export function mobiliaCobre(C, poe, coisas) {
  const ponto = (usa, x, y, alcance = 100, ex = {}) => coisas.push({ tipo: 'ponto', x, y, usa, alcance, ...ex }), [mx, my] = M0;
  if (C.id === 'cobreM') {
    ponto('gaiolaC', mx + 270, my + 100, 125); poe('barril', mx + 420, my + 70); poe('caixote', mx + 480, my + 82); poe('caixote', mx + 170, my + 250, { usa: 'cestoC', alcance: 100 });
    for (const [x, y] of [[640, 210], [1100, 480], [1060, 1040]]) poe('escora', mx + x, my + y, { caixas: [[-118, -14, 34, 22], [88, -14, 34, 22]] });
    poe('vagonete_sal', mx + 1230, my + 120, { caixas: [[-96, -44, 192, 62]] }); poe('caixa_ferramentas', mx + 1080, my + 1110); ponto('marcasC', mx + 1090, my + 830, 85);
    VEIOS.forEach(([x, y], i) => poe('veio_cobre', mx + x, my + y, { usa: 'veio', min: 'cobre', cobreI: i, carga: 5, alcance: 125 }));
    return;
  }
  const casa = (x, y) => poe('casa_velha', ...v(x, y), { caixas: [[-150, -120, 300, 122]] });
  casa(1420, 142); casa(1900, 142); casa(2850, 912); casa(1790, 852); poe('poco_seco', ...v(1330, 1010), {}); poe('barricada', ...v(1880, 1330), { caixas: [[-92, -26, 176, 40]] }); poe('barril', ...v(1150, 1350)); poe('caixote', ...v(1210, 1370));
  poe('tenda', ...v(2560, 1230)); poe('lampiao', ...v(2420, 1250), { luz: true }); poe('sucata', ...v(2850, 160)); poe('pedra_rubra', ...v(560, 960)); poe('pedra_rubra', ...v(1990, 760));
  ACHADOS.forEach(([x, y, nome], i) => poe(nome, x, y, { usa: 'achaV', achaI: i, alcance: 100 }));
  ponto('desceV', ...v(150, 1050), 130); ponto('argolasV', ...v(2020, 1370), 95); ponto('janelaV', ...v(2850, 930), 100);
}

// ---------- o chão da cidade velha: a pedra em cima, o cânion lá embaixo ----------
const hash = (a, b) => { const q = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return q - Math.floor(q); };
export function pintaVelha(g, x0, y0, CH) {
  if (x0 > VELHA[0] + VELHA[2] || x0 + CH < VELHA[0] || y0 > VELHA[1] + VELHA[3] || y0 + CH < VELHA[1]) return;
  const vx0 = Math.max(x0, VELHA[0]), vy0 = Math.max(y0, VELHA[1]), vx1 = Math.min(x0 + CH, VELHA[0] + VELHA[2]), vy1 = Math.min(y0 + CH, VELHA[1] + VELHA[3]);
  g.fillStyle = '#6b4a48'; g.fillRect(vx0, vy0, vx1 - vx0, vy1 - vy0);   // o fundo, com a névoa de poeira na frente
  for (let j = Math.floor(vy0 / 24) - 2; j * 24 < vy1; j++) for (let i = Math.floor(vx0 / 40) - 2; i * 40 < vx1; i++) {
    const r = hash(i, j); if (r < 0.3) { g.fillStyle = r < 0.12 ? '#5c3f42' : r < 0.2 ? '#775250' : '#644546'; g.fillRect(i * 40 + ((r * 900) | 0) % 20, j * 24 + ((r * 500) | 0) % 10, 18 + ((r * 700) | 0) % 40, 6); }
  }
  for (let i = Math.floor(vx0 / 6); i * 6 < vx1; i++) {   // o rio seco, bem lá embaixo, fazendo curva
    const u = i * 6 - V0[0], c = V0[1] + 720 + Math.sin(u / 760) * 470 + Math.sin(u / 210) * 60, a = 74 + Math.sin(u / 330) * 26, q = n => Math.round(n / 6) * 6, faixa = (p, h, cor) => { const y0 = Math.max(q(p), vy0), y1 = Math.min(q(p + h), vy1); if (y1 > y0) { g.fillStyle = cor; g.fillRect(i * 6, y0, 6, y1 - y0); } };
    faixa(c - a - 34, a * 2 + 68, '#5f4143'); faixa(c - a - 12, a * 2 + 24, '#7b5650'); faixa(c - a, a * 2, '#8d675a'); faixa(c - a * 0.3 + Math.sin(u / 90) * 16, a * 0.42, '#9a7563');
  }
  for (const [x, y, w, h] of PONTES) { g.fillStyle = 'rgba(48,28,34,.3)'; g.fillRect(x + 60, y + 190, w, h > w ? h : 22); }
  const l = Object.values(PRACAS).map(([x, y, w, h]) => [x - 22, y - 30, w + 44, h + 56]).sort((a, b) => a[1] - b[1]);
  for (const [x, y, w, h] of l) {   // a face da pedra que desce até sumir na névoa
    if (x > x0 + CH || x + w < x0 || y > y0 + CH || y + h + 340 < y0) continue; const b = y + h;
    for (let vx = x; vx < x + w; vx += 12) {
      const r = hash(vx / 12 | 0, y), alto = 230 + r * 90 - Math.abs((vx - x) / w - 0.5) * 60;
      for (let k = 0; k * 12 < alto; k++) { const q = hash(vx / 12 | 0, k + y), t = k * 12 / alto, base = [150 - q * 34 - (k % 5 === 0 ? 24 : 0), 76 - q * 20 - (k % 5 === 0 ? 14 : 0), 56 - q * 12], m = t * t; g.fillStyle = `rgb(${base.map((c, i) => Math.round(c * (1 - m) * (1 - t * 0.2) + [107, 74, 72][i] * m)).join()})`; g.fillRect(vx, b + k * 12, 12, 12); }
    }
  }
  for (const [x, y, w, h] of l) {   // o chão de laje vermelha, com areia nos cantos
    if (x > x0 + CH || x + w < x0 || y > y0 + CH || y + h < y0) continue;
    g.fillStyle = '#7e3f2e'; g.fillRect(x, y, w, h); g.fillStyle = '#c07a56'; g.fillRect(x + 4, y + 4, w - 8, h - 14); g.fillStyle = '#d99a70'; g.fillRect(x + 4, y + 4, w - 8, 4);
    const a = Math.floor(Math.max(x, x0 - 40) / 34), d = Math.min(x + w, x0 + CH), c = Math.floor(Math.max(y, y0 - 24) / 20), e = Math.min(y + h - 12, y0 + CH);
    for (let j = c; j * 20 < e; j++) for (let i = a; i * 34 < d; i++) {
      const r = hash(i, j), qx = i * 34 + (j % 2 ? 17 : 0), qy = j * 20; if (qx < x + 6 || qy < y + 8 || qx + 34 > x + w - 6 || qy + 20 > y + h - 14) continue;
      g.fillStyle = r < 0.22 ? '#b87250' : r < 0.42 ? '#c6805c' : r < 0.45 ? '#ad6745' : '#c07a56'; g.fillRect(qx, qy, r < 0.22 ? 50 : 33, r > 0.36 && r < 0.42 ? 39 : 19); if (r > 0.95) { g.fillStyle = '#d6a67a'; g.fillRect(qx + 4, qy + 6, 16, 4); g.fillRect(qx + 9, qy + 10, 18, 3); } if (r > 0.46 && r < 0.48) { g.fillStyle = '#7e3f2e'; g.fillRect(qx + 6, qy + 5, 12, 2); g.fillRect(qx + 16, qy + 7, 2, 7); }
    }
    for (let vx = x; vx < x + w; vx += 26) { const r = hash(vx, y + 9); if (r < 0.3) { g.fillStyle = '#6b4a48'; g.fillRect(vx, y + h - 8, 14 + r * 30, 8); } }   // a beirada comida
  }
  for (const [x, y, w, h] of PONTES) {   // tábuas soltas e a corda dos dois lados
    if (x > x0 + CH || x + w < x0 || y > y0 + CH || y + h < y0) continue; const pe = h > w;
    for (let k = 0; k < (pe ? h : w); k += 15) { const r = hash(k, x + y); if (r < 0.05) continue; g.fillStyle = r < 0.35 ? '#8a6038' : r < 0.7 ? '#7a5230' : '#966c42'; const o = Math.round((r - 0.5) * 6); if (pe) { g.fillRect(x + 4 + o, y + k, w - 8, 12); g.fillStyle = '#4e321c'; g.fillRect(x + 4 + o, y + k + 10, w - 8, 2); } else { g.fillRect(x + k, y + 6 + o, 12, h - 10); g.fillStyle = '#4e321c'; g.fillRect(x + k + 10, y + 6 + o, 2, h - 10); } }
    g.fillStyle = '#d8b67c'; if (pe) { g.fillRect(x, y - 8, 4, h + 16); g.fillRect(x + w - 4, y - 8, 4, h + 16); } else { g.fillRect(x - 8, y, w + 16, 4); g.fillRect(x - 8, y + h - 3, w + 16, 4); }
    g.fillStyle = '#5a3a20'; for (const [a, b] of pe ? [[x - 3, y - 14], [x + w - 7, y - 14], [x - 3, y + h - 6], [x + w - 7, y + h - 6]] : [[x - 12, y - 14], [x + w + 2, y - 14], [x - 12, y + h - 14], [x + w + 2, y + h - 14]]) g.fillRect(a, b, 10, 24);
  }
}

// o caminho do Nó-Cego pelas pontes: pontos e o que liga em quê
const NO = Object.fromEntries(Object.entries({ a: [430, 1110], ab1: [690, 1103], ab2: [1115, 1103], b: [1560, 1050], bc1: [1523, 716], bc2: [1523, 376], c: [1600, 250], ce1: [2130, 223], ce2: [2525, 223], e: [2723, 260], ed1: [2603, 425], ed2: [2603, 1000], d: [2700, 1080], db1: [2412, 1023], db2: [1985, 1023] }).map(([k, [x, y]]) => [k, v(x, y)]));
const LIGA = [['a', 'ab1'], ['ab1', 'ab2'], ['ab2', 'b'], ['b', 'bc1'], ['bc1', 'bc2'], ['bc2', 'c'], ['c', 'ce1'], ['ce1', 'ce2'], ['ce2', 'e'], ['e', 'ed1'], ['ed1', 'd'], ['d', 'db1'], ['db1', 'db2'], ['db2', 'b']];
function caminho(de, ate) { const f = [[de]], ja = new Set([de]); while (f.length) { const p = f.shift(), u = p[p.length - 1]; if (u === ate) return p; for (const [a, b] of LIGA) for (const q of a === u ? [b] : b === u ? [a] : []) if (!ja.has(q)) { ja.add(q); f.push([...p, q]); } } return [de]; }

export function criaCobre(C) {
  const { G, eu, dist, R, entre, som, aviso, balao, abreFala, escolhas, conta, tira, guarda, tem } = C, Z = () => G.cobre, bolsa = () => eu.corpo.grade;
  const VEIO = VEIOS.map((_, i) => C.coisas.find(c => c.cobreI === i)), ACHA = ACHADOS.map((_, i) => C.coisas.find(c => c.achaI === i)), nc = C.bandidos.find(b => b.grupo === 'velha');
  const casa = () => (eu.sub ? C.casaEm(eu.x, eu.y) : null), id = () => (casa() || {}).id, naMina = () => id() === 'cobreM', emCima = () => id() === 'velhaP', tonico = () => C.cidadao('tonico');
  const nova = () => ({ v: VEIOS.map(() => 5), caiu: VEIOS.map(() => 0), corda: 0.3, nova: 0, modo: '', levava: 0, cesto: 0, quebrou: 0, por: '', pego: ACHADOS.map(() => 0), dias: 0, subiu: 0, conta: 0 });
  let abalo = 0, calma = 0, vento = null, proxV = 6, sombra = null, proxS = 14, foge = null, aviu = 0, lampada = 0;
  const agora = () => G.dia * 1440 + G.min, arruma = () => { VEIO.forEach((c, i) => { c.carga = Z().v[i]; }); ACHA.forEach((c, i) => { c.usa = Z().pego[i] ? null : 'achaV'; }); };
  function comeca(d) {
    const n = nova(); G.cobre = { ...n, ...(d ? JSON.parse(JSON.stringify(d)) : {}) };
    for (const [k, x] of Object.entries(n)) if (typeof G.cobre[k] !== typeof x || x === x && Array.isArray(x) && (!Array.isArray(G.cobre[k]) || G.cobre[k].length !== x.length) || typeof x === 'number' && !Number.isFinite(G.cobre[k])) G.cobre[k] = x;
    abalo = 0; vento = sombra = foge = null; arruma();
  }
  function dia() { const z = Z(); z.v = z.v.map((q, i) => (z.caiu[i] && G.dia - z.caiu[i] < 4 ? 0 : G.dia % 2 ? Math.min(5, q + 1) : q)); z.caiu = z.caiu.map(q => (q && G.dia - q >= 4 ? 0 : q)); if (G.dia % 12 === 0 && G.vp.pobre < 0.4) z.corda = Math.min(z.corda, 0.15); abalo = 0; arruma(); }

  // ---------- a gaiola ----------
  const firme = () => C.comCida() || z0().nova && z0().corda < 0.9, z0 = Z;
  function viaja(ate, fim) {   // devagar: a corda range, passa um tempo, e às vezes ela não aguenta
    const z = Z(), com = C.comCida(); som.range(); z.corda = Math.min(1, z.corda + (z.nova || com ? 0.03 : 0.07) + C.cheio() * 0.03); C.passaHoras(com ? 0.15 : 0.35);
    if (!firme() && z.corda > 0.82 && R() < (z.corda - 0.7)) return arrebenta(ate); ate(); fim && fim();
  }
  function arrebenta() {
    const z = Z(); z.quebrou = agora() + 170; z.corda = 0; C.vai('cobreM', [COBRE_CASA.entra[0], COBRE_CASA.entra[1] + 40]); z.levava = Math.min(z.levava, conta(bolsa(), 'cobre')); som.quebra(); som.erupcao(); G.tremor = 0.6; C.vibra(0.9, 400);
    eu.vida -= 0.3; C.machuca('pernas', 0.35); if (eu.vida <= 0) C.apaga(); C.lembra('A corda da gaiola arrebentou comigo dentro.'); aviso('A corda, que cantava, ficou quieta. E arrebentou.', 4.5);
  }
  function desce(modo) { const z = Z(); z.modo = modo; z.cesto = 0; z.levava = conta(bolsa(), 'cobre'); z.conta++; viaja(() => C.vai('cobreM', COBRE_CASA.entra), () => { if (z.corda > 0.7 && !z.nova) aviso('No meio do caminho a corda para de cantar. Só o vento.', 3.2); }); }
  function sobeDaMina() {
    const z = Z(); if (z.quebrou > agora()) return escolhas('A gaiola', [{ txt: 'Esperar', f: () => { C.passaHoras((z.quebrou - agora()) / 60 + 0.05); aviso('Uma corda nova desce batendo na parede, com sete nós na ponta.', 3.5); } }, { txt: 'Deixar', f: () => {} }]);
    viaja(() => { C.sai('cobreM', { x: GAIOLA.x + 10, y: GAIOLA.y + 30 }); acerta(); });
  }
  function acerta() {
    const z = Z(), n = conta(bolsa(), 'cobre'), saiu = Math.max(0, n - z.levava);
    if (z.modo === 'cesto') { if (z.cesto) { const p = Math.round(z.cesto * ITENS.cobre.val * 0.42); eu.corpo.cunhas += p; som.moeda(); G.vp.cofre = Math.min(400, G.vp.cofre + z.cesto); aviso(z.cesto >= 6 ? 'O Tonico pesa o cesto na mão e paga na hora. Nem confere.' : 'O Tonico paga o que veio no cesto.', 3); } }
    else if (saiu >= 3) { const q = Math.max(1, Math.round(saiu / 5)); tira(bolsa(), 'cobre', q); aviso(q === 1 ? 'O Tonico tira uma pedra da sua mochila. "A da corda."' : 'O Tonico separa a parte da corda: uma pedra em cada cinco.', 3); }
    z.cesto = 0; z.modo = '';
  }
  // o que o Tonico oferece (entra na conversa dele, em vilapedra.js)
  function tonicoDiz(volta, frio) {
    const z = Z(), h = C.hora(), dia1 = h >= 5.5 && h < 18.5; if (frio) return [];
    const op = [{ txt: 'Descer na mina', off: !dia1 || z.quebrou > agora(), porque: 'A gaiola só desce de dia.', f: () => abreFala('Tonico da Corda', z.nova ? ['Corda nova. Pode até dançar lá dentro. Não dança.'] : z.corda > 0.7 ? ['Escuta. ...Está ouvindo? Pois é. Ela devia estar cantando.', 'Eu desço você. Mas se fosse meu filho, eu trocava a corda antes.'] : ['Pé no meio, mão dentro. Se ouvir pedrinha, para de bater e conta até vinte.'], () => escolhas('Tonico da Corda', [
      { txt: 'Cavar para mim', info: 'uma pedra em cada cinco fica com ele', f: () => desce('meu') }, { txt: 'Encher cesto para a vila', info: 'paga na saída, e o cesto não pesa em você', f: () => desce('cesto') }, { txt: 'Melhor não', f: volta }])) }];
    if (!z.nova && z.corda > 0.35) op.push({ txt: 'Pagar por corda nova (dezoito cunhas)', off: eu.corpo.cunhas < 18, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 18; som.moeda(); z.corda = 0; C.conf(0.06); abreFala('Tonico da Corda', ['Agora ela canta. Ouve só.', 'Quem paga corda dos outros dorme bem. Eu acho. Nunca paguei.'], volta); } });
    if (C.confia() >= 0.4 || z.subiu) op.push({ txt: 'Perguntar pela gaiola de cima', off: !dia1, porque: 'De noite, não.', f: () => abreFala('Tonico da Corda', z.subiu ? ['De novo lá? Segura a boina. O vento de lá é ladrão.'] : ['Quem contou? ...Ninguém. Você olhou para cima e viu a roldana velha.', 'Sobe até as casas. Ninguém mora lá. Quase ninguém. Vento bateu, abaixa. Não corre na ponte.'], () => escolhas('Tonico da Corda', [{ txt: 'Subir', f: () => { z.por = 'gaiola'; viaja(subiu); } }, { txt: 'Hoje não', f: volta }])) });
    return op;
  }
  function subiu() { const z = Z(); C.vai('velhaP', VELHA_CASA.entra); proxV = 5; proxS = 9; arruma(); if (!z.subiu) { z.subiu = G.dia; C.lembra('Existe uma cidade em cima do paredão da Vila na Pedra. Vazia, com pontes de corda.'); } }
  function desceDaVelha() { const z = Z(); if (z.por === 'gaiola') viaja(() => C.sai('velhaP', { x: GAIOLA.x + 10, y: GAIOLA.y + 30 })); else { som.range(); C.passaHoras(0.2); C.sai('velhaP', PE_DO_PAREDAO); } }
  function escalaV() {
    if (C.pesado()) { som.nao(); return aviso('Com esse peso nas costas, a corda leva você para baixo, não para cima.', 3); } if (eu.fol < 0.5) { som.nao(); return aviso('Recupere o fôlego antes.', 2); }
    const cida = C.comCida(); if (cida) balao(cida, 'Pisa onde eu pisar.', 2.4, 0); eu.fol = cida ? 0.5 : 0.1; C.treina('forca', 0.2); Z().por = 'corda'; som.range(); C.passaHoras(cida ? 0.2 : 0.5); subiu();
  }

  // ---------- cavar, e a pedra que responde ----------
  function cavou(c) {
    if (c.cobreI === undefined) return; const z = Z(); z.v[c.cobreI] = c.carga; abalo++; calma = 0; if (abalo < 4) return;
    G.tremor = Math.max(G.tremor, 0.05 * abalo); som.cascalho(Math.min(1.5, abalo * 0.2)); if (abalo === 4) return void balao({ x: c.x, y: c.y, sub: true, alt: 90 }, '...tic. tic.', 2.4, 0);
    for (let i = 0; i < Math.min(5, abalo - 4); i++) C.solta(eu.x + entre(-90, 90), eu.y + entre(-40, 50));
    if (abalo >= 9) { z.v[c.cobreI] = 0; z.caiu[c.cobreI] = G.dia; c.carga = 0; abalo = 0; som.erupcao(); G.tremor = 0.6; if (eu.estado === 'minera') { eu.estado = 'livre'; eu.acao = null; } aviso('A parede vem abaixo em cima do veio. Vai levar dias.', 3.5); C.lembra('Bati demais na mina de cobre e a parede desceu.'); }
  }
  function cesto() { const z = Z(), n = conta(bolsa(), 'cobre'); if (z.modo !== 'cesto') { som.nao(); return aviso('Um cesto da vila, vazio. O seu cobre vai na sua mochila.', 2.6); } const q = Math.max(0, n - z.levava); if (!q) { som.nao(); return aviso(z.cesto ? 'O cesto já tem um tanto de cobre no fundo.' : 'O cesto está vazio.', 2.2); } tira(bolsa(), 'cobre', q); z.cesto += q; som.cata(); aviso(z.cesto > 9 ? 'O cesto está pesado. Isso é um bom dia.' : 'O cobre cai no cesto com barulho de chuva grossa.', 2.4); }

  // ---------- lá em cima ----------
  const GANHA = [['ferroCeu', 1], ['cunha', 46], ['remedio', 2], ['luneta', 1], ['cobre', 3]], TXT = ['Embrulhado num pano: um pedaço de ferro preto, frio.', 'Cunhas velhas, lisas de tanto uso.', 'Dois vidros de remédio, com a cera ainda fechada.', 'Uma luneta de latão. A lente está riscada do lado de fora, como quem olhou muito contra a areia.', 'Pedras de cobre, escolhidas a dedo.'];
  function acha(c) { C.quebra(c, 1.6, () => { const [it, q] = GANHA[c.achaI]; Z().pego[c.achaI] = G.dia; arruma(); som.achou(); if (it === 'cunha') { eu.corpo.cunhas += q; som.moeda(); } else { const sobra = guarda(bolsa(), it, q); if (sobra) C.largaChao(it, sobra); } aviso(TXT[c.achaI], 3.6); }); }
  const ponteAqui = o => PONTES.some(([x, y, w, h]) => o.x > x + (w > h ? 12 : -4) && o.x < x + w - (w > h ? 12 : -4) && o.y > y + (h > w ? 12 : -4) && o.y < y + h - (h > w ? 12 : -4));
  function passoVento(dt) {
    if (!vento) { if ((proxV -= dt) > 0) return; vento = { t: 0, dur: entre(2.4, 3.4), dx: R() < 0.5 ? -1 : 1, dy: entre(-0.5, 0.5) }; som.canions?.(); som.em(eu.x).cascalho(0.3); C.sinal('velhaVento', 'O vento vem pela ponte. Abaixar segura.'); }
    const w = vento; w.t += dt; const f = Math.sin(Math.min(1, w.t / w.dur) * 3.14);
    for (let i = 0; i < 3; i++) G.poeira.push({ x: eu.x - w.dx * entre(100, 700), y: eu.y + entre(-380, 380), vx: w.dx * entre(500, 900), vy: w.dy * 200, t: 0, v: entre(0.4, 0.8), tam: 2, c: [222, 178, 136] });
    if (!eu.caido && !G.fala && !G.menu) { const p = ponteAqui(eu), k = eu.agachado ? 0.12 : p ? 1 : 0.55; eu.x += w.dx * 95 * f * k * dt; eu.y += (p ? w.dx * 60 : w.dy * 70) * f * k * dt; C.empurra(eu); if (p && !eu.agachado) { eu.fol = Math.max(0, eu.fol - 0.42 * f * dt); eu.folPausa = 0.5; if (R() < dt * 5) som.range(); if (eu.fol <= 0.01) return queda(); } }
    if (w.t > w.dur) { vento = null; proxV = entre(7, 14); }
  }
  function queda() {
    vento = null; proxV = 9; som.grito?.(); som.quebra(); C.vibra(0.9, 400); C.sai('velhaP', PE_DO_PAREDAO); eu.vida -= 0.32; C.machuca('pernas', 0.4); C.machuca('tronco', 0.15); G.tremor = 0.5; if (eu.vida <= 0) C.apaga(); C.lembra('Caí da ponte da cidade velha. A pedra embaixo é a mesma de sempre.'); aviso('Sem fôlego, a mão abre. Você bate na encosta, na outra encosta e no chão.', 4.5);
  }
  function passoSombra(dt) {   // a Mãe passa por cima, e o vento vem atrás dela
    if (sombra) { sombra.t += dt; if (sombra.t > 4) { sombra = null; proxS = entre(24, 50); vento = vento || { t: 0, dur: 2.6, dx: 1, dy: 0.2 }; } return; }
    if (C.escuro() || !C.mae() || (proxS -= dt) > 0) return; sombra = { t: 0, y: eu.y + entre(-160, 160), d: R() < 0.5 ? -1 : 1 }; som.em(eu.x - sombra.d * 600).rosna(false); if (R() < 0.5 && C.comCida()) balao(C.comCida(), 'Abaixa. Não olha.', 2.2, 0.4);
  }

  // ---------- o Nó-Cego ----------
  const FALA = ['Aqui em cima não, amigo. Aqui em cima é meu.', 'Vem. A ponte aguenta um.', 'Eu ouço você respirar daqui!', 'Eles me mandaram embora. Eu subi.'];
  function cuida(b, dt) {   // devolve verdadeiro quando está fugindo pelas pontes (a briga comum espera)
    if (b !== nc) return false; if (b.caido || b.oculto) { foge = null; return false; }
    if (!emCima()) { foge = null; return false; }
    if (!foge && b.ia === 'luta' && b.estado === 'livre' && (b.vida < 0.68 && !(b.fugas > 0) || b.vida < 0.36 && b.fugas < 2)) {
      b.fugas = (b.fugas || 0) + 1; const no = (x, y) => Object.keys(NO).reduce((m, k) => (Math.hypot(NO[k][0] - x, NO[k][1] - y) < Math.hypot(NO[m][0] - x, NO[m][1] - y) ? k : m)), de = no(b.x, b.y), euN = no(eu.x, eu.y);
      const c = ['a', 'b', 'c', 'd', 'e'].filter(k => k !== de).map(k => caminho(de, k)).filter(p => !p.slice(1).includes(euN)).sort((p, q) => q.length - p.length)[0]; if (c) { foge = { p: c.slice(1), t: 0 }; balao(b, FALA[R() * FALA.length | 0], 2.6, 0); }
    }
    if (!foge) return false; foge.t += dt; const [x, y] = NO[foge.p[0]], dx = x - b.x, dy = y - b.y, d = Math.hypot(dx, dy);
    if (d < 16) { foge.p.shift(); if (!foge.p.length || foge.t > 25) { foge = null; b.vida = Math.min(1, b.vida + 0.1); b.fol = 1; C.anda(b, 0, 0, dt); b.ang = Math.atan2(eu.x - b.x, eu.y - b.y); return false; } return true; }
    b.correndo = true; C.anda(b, dx / d * 222, dy / d * 175, dt); C.move(b, dt); if (foge.t > 25) foge = null; return true;
  }

  function passo(dt) {
    if ((calma += dt) > 13) { calma = 0; abalo = Math.max(0, abalo - 1); }
    if (!eu.sub) return; const k = id();
    if (k === 'velhaP') { passoVento(dt); passoSombra(dt); if (nc && !nc.caido && !nc.oculto && nc.ia !== 'luta' && (aviu -= dt) < 0) { aviu = entre(9, 18); if (dist(nc, eu) < 760) balao(nc, ['Quem anda aí?', 'Essa tábua eu conheço. Esse pé, não.', 'Desce. Ainda dá tempo.'][R() * 3 | 0], 2.6, 0); } }
    else if (k === 'cobreM' && (lampada -= dt) < 0) { lampada = entre(4, 9); const l = ['damiao', 'nuno'].map(C.cidadao).filter(c => c && c.sub && !c.oculto && dist(c, eu) < 1300); if (l.length && !G.fala) { const c = l[R() * l.length | 0]; som.em(c.x).picareta?.('cobre'); if (R() < 0.12) balao(c, c.id === 'nuno' ? 'Diz para ele que esse veio é meu.' : 'Diz para ele que eu ouvi.', 2.8, 0); } else if (R() < 0.3) som.cascalho(0.3); }
  }

  // ---------- luz ----------
  const dentro = () => naMina() || emCima(), escuro = () => (naMina() ? 0.9 : C.escuridaoFora()), cor = () => (naMina() ? [176, 158, 140] : C.corDoCeu());
  function luzes(l) {
    if (naMina()) { l.push({ x: M0[0] + 270, y: M0[1] + 70, r: 300 * (1 - C.escuridaoFora()) + 60, cor: [240, 224, 200] }); for (const [x, y] of [[700, 90], [1100, 520], [520, 900], [1580, 900]]) l.push({ x: M0[0] + x, y: M0[1] + y, r: 190 + 6 * Math.sin(G.t * 5 + x), cor: [255, 196, 116] }); }
    else if (emCima() && C.escuridaoFora() > 0.3) l.push({ x: V0[0] + 2850, y: V0[1] + 880, r: 200 + 8 * Math.sin(G.t * 6), cor: [255, 190, 110] });
  }
  function desenha(g) {
    if (!sombra || !emCima()) return; const k = sombra.t / 4, x = eu.x + sombra.d * (-1500 + 3000 * k), y = sombra.y, b = Math.sin(sombra.t * 3) * 46, D = sombra.d; g.fillStyle = 'rgba(40,16,20,.34)'; g.beginPath(); g.moveTo(x + D * 210, y); g.quadraticCurveTo(x + D * 60, y - 30, x - D * 40, y - 250 + b); g.quadraticCurveTo(x - D * 60, y - 90, x - D * 230, y - 18); g.lineTo(x - D * 230, y + 18); g.quadraticCurveTo(x - D * 60, y + 80, x - D * 40, y + 230 - b); g.quadraticCurveTo(x + D * 60, y + 26, x + D * 210, y); g.fill();
  }

  // ---------- mexer ----------
  const interativos = () => (!eu.sub && Math.hypot(PE_DO_PAREDAO.x - eu.x, PE_DO_PAREDAO.y - eu.y) < 190 && (conta(bolsa(), 'cordaGancho') || C.comCida()) ? [{ x: PE_DO_PAREDAO.x, y: eu.y - 20, usa: 'escalaV', alcance: 190 }] : []);
  const ROT = { gaiolaC: () => (Z().quebrou > agora() ? 'A gaiola, sem corda' : 'Puxar a corda e subir'), cestoC: () => 'Pôr o cobre no cesto', marcasC: () => 'Olhar os riscos', achaV: c => (c.nome === 'barril' ? 'Olhar atrás do barril' : 'Abrir'), desceV: () => (Z().por === 'gaiola' ? 'Descer na gaiola' : 'Descer pela corda'), argolasV: () => 'Olhar as argolas', janelaV: () => 'Olhar pela janela', escalaV: () => (C.comCida() ? 'Subir o paredão com a Cida' : 'Jogar o gancho nos degraus velhos'), roldana: () => 'A roldana da mina' };
  const FAZ = {
    gaiolaC: sobeDaMina, cestoC: cesto, achaV: acha, desceV: desceDaVelha, escalaV,
    marcasC: () => abreFala('Riscos na parede', ['Dois montes de riscos, um de cada lado do veio. Cada um conta o seu.', 'Embaixo, juntos, bem velhos e com a mesma mão: "pai, 31 cestos".']),
    argolasV: () => abreFala('Argolas na pedra', ['Quatro argolas de bronze, da grossura de um braço, cravadas na beirada. Por dentro, gastas de corda.', 'Ninguém amarra barco no alto de um paredão.']),
    janelaV: () => abreFala('Uma janela', nc && !nc.caido && !nc.oculto ? ['Uma vela acesa, uma cama feita, e a parede inteira de nós: corda amarrada, desamarrada, amarrada.', 'O prato ainda está quente.'] : ['A vela acabou. Na parede, uma fileira de nós. O último está pela metade.']),
    roldana: () => { const t = tonico(); if (t && !t.oculto && C.hora() >= 5.5 && C.hora() < 19 && dist(t, eu) < 420) return C.falaTonico(t); som.nao(); aviso('A roldana está travada com um pau. O Tonico ronca do lado, com a mão na corda.', 3.2); },
  };
  const usa = c => { const f = FAZ[c.usa]; if (!f) return false; f(c); return true; }, rotulo = c => (ROT[c.usa] ? ROT[c.usa](c) : null);
  return { comeca, dia, passo, cavou, cuida, tonico: tonicoDiz, cordaNova: () => { Z().nova = G.dia; Z().corda = 0; }, dentro, escuro, cor, luzes, desenha, interativos, rotulo, usa, viaja, arrebenta, subiu, naMina, emCima, nc, VEIO, ACHA, vento: () => vento, sopra: (dx = 1) => { vento = { t: 0, dur: 3, dx, dy: 0 }; }, foge: () => foge, abalo: () => abalo, sombra: () => sombra, passaSombra: () => { proxS = 0; }, NO,
    outroLado: () => (naMina() || emCima() ? [[GAIOLA.x, GAIOLA.y]] : !eu.sub && dist(eu, ROLDANA) < 500 ? [COBRE_CASA.entra, VELHA_CASA.entra] : []) };
}
