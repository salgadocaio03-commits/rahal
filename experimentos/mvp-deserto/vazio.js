// Rahal, mini jogo: o Vazio (v74), o grande deserto do meio. Continua vazio: o que muda é o que ele cobra. O sol do meio-dia, três
// aguadas em que não se confia, a areia fofa, as rochas que servem de guia (o papel só guarda isso), o barril no bicho de carga,
// a tenda de levar, a comida que estraga e quem acha você caído de sede. Nada aqui é tarefa, e nada disso vira número na tela.
// Estado que o save guarda: G.vaz.
import { ITENS, ICONE, ICONE_P, conta, tira, guarda, guardaIt, novoItem, aguaMax, veste } from './itens.js?v=79';
import { VAZIO } from './regioes.js?v=79';
import { MARCOS, AGUADAS, PARADAS, pertoDaEstrada } from './terras.js?v=79';

const BARRIL = 20, GOLE = 0.35, EPOCA = 6;   // goles que o barril leva; quanto um gole mata; de quantos em quantos dias a água pode mudar
const ESTRAGA = ['carneCrua', 'carneBicho', 'carneBichoAssada', 'carneAssada', 'peixe', 'peixeAssado', 'sopa', 'espeto', 'legume', 'miolo'];
const NOVO = () => ({ ep: 0, sem: 1, on: [1, 0, 0], sabe: [-1, -1, -1], vistos: [], tendas: [], calor: 0, cheiro: 0, ult: '', cavou: [0, 0, 0] });
const hash = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
export const noVazio = (x, y, k = 1) => ((x - VAZIO.x) / (VAZIO.rx * k)) ** 2 + ((y - VAZIO.y) / (VAZIO.ry * k)) ** 2 < 1;

// ---------- os itens ----------
Object.assign(ITENS, {
  barril: { nome: 'Barril de água', tipo: 'barril', w: 3, h: 4, kg: 4, val: 95, desc: 'Aduela, aro de ferro e breu. Leva água para muita gente, e pesa por isso: é coisa de bicho de carga.' },
  tendaLevar: { nome: 'Tenda de levar', tipo: 'monta', w: 2, h: 4, kg: 4, val: 120, desc: 'Duas varas, uma lona e uma manta, enroladas. Arme onde quiser: faz sombra de dia e cama de noite. Depois, enrole e leve.' },
  miolo: { nome: 'Miolo de cacto', tipo: 'comida', w: 1, h: 1, kg: 0.3, val: 2, max: 6, fome: 0.06, sede: -0.25, desc: 'Verde, frio e cheio de água. Amarga na boca, mas ajuda até o próximo poço.' },
  estragada: { nome: 'Comida estragada', tipo: 'comida', w: 1, h: 1, kg: 0.3, val: 0, max: 6, fome: 0.08, sede: 0.2, desc: 'O cheiro chega antes. Já foi boa, antes do sol.' },
});
function icone(id, f) { const c = document.createElement('canvas'); c.width = c.height = 48; const g = c.getContext('2d'); f(g, (cor, ...r) => { g.fillStyle = cor; g.fillRect(...r); }); c.url = c.toDataURL(); c.novo = true; ICONE[id] = ICONE_P[id] = c; }
icone('barril', (g, q) => {
  for (let y = 5; y < 44; y++) { const w = 13 + Math.sin((y - 5) / 39 * Math.PI) * 5; q('#2a1a10', 24 - w - 1.5, y, w * 2 + 3, 1); for (let k = 0; k < 6; k++) q(['#6e4a2c', '#8a5e38', '#a87446', '#b8824e', '#94663c', '#6a4628'][k], 24 - w + k * w / 3, y, w / 3 + 0.6, 1); q('rgba(42,26,16,.35)', 24 - w / 3, y, 1, 1); q('rgba(42,26,16,.35)', 24 + w / 3, y, 1, 1); }
  q('#2a1a10', 10, 4, 28, 1.5); q('#2a1a10', 10, 43, 28, 1.5); for (const y of [11, 32]) { const w = 13 + Math.sin((y - 4) / 39 * Math.PI) * 5; q('#4a4a50', 24 - w - 1, y, w * 2 + 2, 4); q('#8a8a92', 24 - w * 0.3, y, w * 0.7, 1.5); }
  q('#2a1a10', 21, 22, 7, 7); q('#5ab0c4', 22.5, 23.5, 4, 4);
});
icone('tendaLevar', (g, q) => { g.save(); g.translate(24, 24); g.rotate(-0.7); q('#2a1a10', -21, -9.5, 42, 19); q('#c8b48a', -19.5, -8, 39, 16); q('#e0d0a8', -19.5, -8, 39, 4); q('#9a845c', -19.5, 4, 39, 4); q('#5e4230', -23, -2, 46, 3); for (const x of [-11, 9]) { q('#2a1a10', x - 1, -10, 5, 20); q('#a4523c', x, -9, 3, 18); } g.restore(); });
icone('miolo', g => { const e = (cor, x, y, a, b, r = 0) => { g.fillStyle = cor; g.beginPath(); g.ellipse(x, y, a, b, r, 0, 7); g.fill(); };
  for (const [x, y] of [[29, 19], [20, 31]]) { e('#16301c', x, y, 14.5, 11.5, -0.25); e('#3f7a3a', x, y, 13, 10, -0.25); e('#66a04a', x - 1, y - 1.5, 11.5, 8, -0.25); e('#cfe6a0', x - 1, y - 1.5, 9, 6, -0.25); e('#eef8cc', x - 3, y - 3, 4.5, 2.4, -0.25); g.fillStyle = '#8cba62'; for (let i = 0; i < 6; i++) g.fillRect(x - 2 + Math.cos(i * 1.05) * 6, y - 2 + Math.sin(i * 1.05) * 3.6, 1.6, 1.6); }
  g.fillStyle = '#7ad0e0'; g.fillRect(32, 35, 3, 5); g.fillRect(31, 37, 5, 3); });
icone('estragada', g => { for (const [cor, x, y, a, b] of [['#2a1a10', 24, 30, 16, 12], ['#6a5638', 24, 30, 14.4, 10.4], ['#7e7244', 22, 28, 10, 6.6], ['#4e4a2a', 30, 33, 4.5, 3.2], ['#4e4a2a', 17, 32, 3, 2.2]]) { g.fillStyle = cor; g.beginPath(); g.ellipse(x, y, a, b, -0.15, 0, 7); g.fill(); } g.strokeStyle = '#7e8a4a'; g.lineWidth = 2; for (const x of [15, 24, 33]) { g.beginPath(); g.moveTo(x, 13); g.quadraticCurveTo(x + 5, 9, x, 6); g.quadraticCurveTo(x - 4, 3, x, 1); g.stroke(); } });

export const cheioTxt = it => { const k = (it.agua || 0) / BARRIL; return k > 0.95 ? 'Cheio até a boca' : k > 0.6 ? 'Mais da metade' : k > 0.35 ? 'Pela metade' : k > 0 ? 'Um resto no fundo' : 'Vazio: enche em qualquer poço'; };
export const barris = gr => gr.l.filter(e => e.it.id === 'barril').map(e => e.it);

export function criaVazio(C) {
  const { G, eu, M, R, dist, entre, som, aviso, balao, escolhas, IMG, cen } = C, Z = () => G.vaz, bolsa = () => eu.corpo.grade;
  const dentro = (o = eu, k = 0.98) => !o.sub && noVazio(o.x, o.y, k);
  const maq = m => (C.maquina() ? 1 + (m - 1) * 0.5 : m);   // o Casco já ferve no sol: aqui, um pouco mais
  const PECAS = AGUADAS.map((a, i) => ({ cheia: C.pecas.find(c => c.aguada === i && c.nome === 'aguada'), seca: C.pecas.find(c => c.aguada === i && c.nome === 'aguada_seca') }));
  let armadas = [], tSombra = -1, vSombra = '', tMapa = -1, vMapa = false, tDevagar = 0;

  // ---------- estado ----------
  const epoca = () => Math.floor((G.dia + 1) / EPOCA);
  const cheia = (i, ep) => hash(i * 7.13 + Z().sem, ep * 3.37 + 1) < 0.5;
  function sorteia(sempre) {   // cada época enche umas e seca outras; sempre sobra uma com água, em algum lugar
    const z = Z(), ep = epoca(); if (!sempre && ep === z.ep) return;
    const novo = [0, 1, 2].map(i => (cheia(i, ep) ? 1 : 0)); if (!novo.some(Boolean)) novo[Math.floor(hash(ep, z.sem) * 3)] = 1;
    z.ep = ep; AGUADAS.forEach((a, i) => { if (sempre || Math.hypot(a.x - eu.x, a.y - eu.y) > 2500 || eu.sub) z.on[i] = novo[i]; });
    if (!z.on.some(Boolean)) z.on[AGUADAS.map((a, i) => [Math.hypot(a.x - eu.x, a.y - eu.y), i]).sort((a, b) => b[0] - a[0])[0][1]] = 1; mostra();
  }
  function mostra() { PECAS.forEach((p, i) => { p.cheia.oculto = !Z().on[i]; p.seca.oculto = !!Z().on[i]; }); }
  function comeca(d) {
    const n = NOVO(); G.vaz = { ...n, ...(d ? JSON.parse(JSON.stringify(d)) : {}) }; const z = Z();
    for (const k in n) if (typeof z[k] !== typeof n[k] || Array.isArray(n[k]) !== Array.isArray(z[k])) z[k] = n[k];
    if (!d) z.sem = 1 + Math.floor(R() * 997);
    if (!d || z.on.length !== 3) sorteia(true);
    for (const c of armadas) { const i = M.coisas.indexOf(c); if (i >= 0) M.coisas.splice(i, 1); }
    armadas = []; z.tendas = z.tendas.filter(t => t && Number.isFinite(t.x)); z.tendas.forEach(ergue); tSombra = tMapa = -1; mostra();
  }

  // ---------- o sol e a sombra ----------
  const FAZ = ['pedra_grande', 'pedra_vento', 'agulha', 'arco_pedra', 'barco', 'nave', 'maquina_parada', 'palmeira', 'tenda', 'tenda_levar', 'pedra_rubra'];
  function sombra() {   // '' no sol; o nome do que faz sombra
    if (eu.sub) return 'teto'; if (G.t >= tSombra && G.t - tSombra < 0.3) return vSombra; tSombra = G.t; vSombra = '';
    for (const c of M.coisas) {
      if (c.oculto || c.tipo !== 'peca' || Math.abs(c.x - eu.x) > 520 || Math.abs(c.y - eu.y) > 320) continue;
      const dx = Math.abs(c.x - eu.x), dy = eu.y - c.y;
      if (c.marco ? dx < c.larg / 2 + 60 && dy > -c.larg * 0.25 - 60 && dy < c.larg * 0.2 + 90 : FAZ.includes(c.nome) && dx < Math.max(70, (c.raio || 50) + 55) && dy > -70 && dy < 105) { vSombra = c.nome; if (c.nome.startsWith('tenda')) break; }
    }
    return vSombra;
  }
  const meioDia = () => { const h = C.hora(); return h >= 11 && h < 15; }, dia = () => { const h = C.hora(); return h >= 7 && h < 18; };
  // quantas vezes a sede anda mais depressa aqui (para você, ou para quem está com você)
  function sede(o = eu) {
    if (!Z() || !dentro(o)) return 1;
    const m = (o === eu ? maq : v => v)(meioDia() ? 3.6 : dia() ? 2.2 : 1.15); return sombra() && dist(o, eu) < 600 ? 1 + (m - 1) * 0.12 : m;
  }
  const castiga = () => dentro() && meioDia() && !sombra();
  const cansa = () => (castiga() ? 1.4 : 1);

  // ---------- a areia fofa ----------
  const fofa = () => dentro() && M.chao.fofa(eu.x, eu.y) > 0 && !pertoDaEstrada(eu.x, eu.y, 90);
  function passada(corre) { if (!fofa()) return 1; return C.pisaMacio() ? 0.95 : corre ? 0.62 : 0.72; }

  // ---------- o que o papel guarda ----------
  const papelBranco = (x, y) => noVazio(x, y, 0.97) && !pertoDaEstrada(x, y, 600);
  function semMapa() { if (eu.sub) return false; if (G.t < tMapa || G.t - tMapa > 0.5) { tMapa = G.t; vMapa = papelBranco(eu.x, eu.y); } return vMapa; }
  function olhou(x, y, r) {   // o que é marco entra no mapa, com o nome que o povo dá
    if (!noVazio(x, y, 1.1)) return; const z = Z();
    MARCOS.forEach((m, i) => { if (!z.vistos.includes(i) && Math.hypot(m.x - x, m.y - y) < r) z.vistos.push(i); });
    AGUADAS.forEach((a, i) => { if (Math.hypot(a.x - x, a.y - y) < r) z.sabe[i] = z.on[i]; });
  }
  function mapa(mg, k, cx, cy, rotula, ocupados, zoom) {
    const z = Z(), t = 9 + Math.min(zoom, 5) * 0.6, em = o => [o.x * k - cx, o.y * k - cy], cabe = ([x, y]) => x > 14 && y > 14 && x < mg.canvas.width - 14 && y < mg.canvas.height - 14;
    mg.save(); mg.lineJoin = 'round';
    for (const i of z.vistos) { const m = MARCOS[i], p = m && em(m); if (!m || !cabe(p)) continue; const [x, y] = p;
      mg.fillStyle = '#b8824e'; mg.strokeStyle = '#3a2412'; mg.lineWidth = 1.6; mg.beginPath(); mg.moveTo(x - 7, y + 4); mg.lineTo(x - 4, y - 4); mg.lineTo(x - 1, y - 2); mg.lineTo(x + 2, y - 7); mg.lineTo(x + 7, y + 4); mg.closePath(); mg.fill(); mg.stroke(); }
    z.sabe.forEach((s, i) => { const p = em(AGUADAS[i]); if (s < 0 || !cabe(p)) return; const [x, y] = p;
      mg.beginPath(); mg.moveTo(x, y - 7); mg.quadraticCurveTo(x + 6.5, y + 1, x, y + 5.5); mg.quadraticCurveTo(x - 6.5, y + 1, x, y - 7); mg.fillStyle = s ? '#2e6a86' : '#e2d0a0'; mg.strokeStyle = '#1e3a46'; mg.lineWidth = 1.6; mg.fill(); mg.stroke(); });
    for (const o of z.tendas) { const p = em(o); if (!cabe(p)) continue; const [x, y] = p; mg.fillStyle = '#c8b48a'; mg.strokeStyle = '#2a1a0e'; mg.lineWidth = 1.6; mg.beginPath(); mg.moveTo(x - 6, y + 4); mg.lineTo(x, y - 6); mg.lineTo(x + 6, y + 4); mg.closePath(); mg.fill(); mg.stroke(); }
    mg.restore(); if (zoom < 2) return;
    for (const i of z.vistos) { const m = MARCOS[i], p = m && em(m); if (m && cabe(p)) rotula(mg, m.nome, p[0], p[1], 6, t, ocupados, zoom < 4); }
    z.sabe.forEach((s, i) => { const p = em(AGUADAS[i]); if (s >= 0 && cabe(p)) rotula(mg, AGUADAS[i].nome + (s ? '' : ' (seca)'), p[0], p[1], 6, t, ocupados, zoom < 4); });
  }

  // ---------- o barril ----------
  const goles = gr => barris(gr).reduce((s, b) => s + (b.agua || 0), 0);
  const tiraGole = gr => { const b = barris(gr).find(b => b.agua > 0); if (!b) return false; b.agua--; return true; };
  function enche(gr) { let n = 0; for (const b of barris(gr)) if ((b.agua || 0) < BARRIL) { b.agua = BARRIL; n++; } return n; }
  const comBarril = (o, d = 620) => C.cargas.find(f => f.dono && !f.caido && !!f.sub === !!o.sub && dist(f, o) < d && goles(f.grade) > 0);
  const deBeber = o => { const f = comBarril(o); return !!f && tiraGole(f.grade); };   // quem anda com você bebe do barril
  // o que dá para fazer com o barril, na conversa com o bicho de carga
  function noBicho(f) {
    const g = f.grade; if (!barris(g).length) return []; const tem = goles(g) > 0, c = eu.corpo;
    return [
      { txt: C.maquina() ? 'Jogar água do barril na chapa' : 'Beber do barril', off: !tem || eu.need.sede < 0.05, porque: tem ? 'Você não está com sede.' : 'O barril está vazio.', f: () => C.gesto('bebe', () => { while (eu.need.sede > 0.15 && tiraGole(g)) eu.need.sede = Math.max(0, eu.need.sede - GOLE); }) },
      aguaMax(c) > (c.agua || 0) && { txt: 'Encher o cantil no barril', off: !tem, porque: 'O barril está vazio.', f: () => { let n = 0; while (c.agua < aguaMax(c) && tiraGole(g)) { c.agua++; n++; } if (n) som.bebe(); } },
      f.sede > 0.25 && { txt: 'Dar água do barril', off: !tem, porque: 'O barril está vazio.', f: () => { if (tiraGole(g)) { f.sede = Math.max(0, f.sede - 0.6); som.bebe(); balao(f, 'Slurp', 1.2, 0); } } },
      { txt: 'Olhar o barril', f: () => aviso(barris(g).map(cheioTxt).join('. ') + '.', 2.6) },
    ].filter(Boolean);
  }
  function usaItem(e) {
    if (e.it.id === 'barril') { if (!(e.it.agua > 0)) { som.nao(); aviso('O barril está vazio.', 2); } else C.gesto('bebe', () => { if (e.it.agua > 0) { e.it.agua--; eu.need.sede = Math.max(0, eu.need.sede - GOLE); } }); return true; }
    if (e.it.id === 'tendaLevar') { armar(e); return true; }
    return false;
  }

  // ---------- a tenda de levar ----------
  function ergue(t) {
    const q = cen.pecas.tenda_levar, c = { tipo: 'peca', nome: 'tenda_levar', x: t.x, y: t.y, img: IMG.tenda_levar, ox: q.pe[0], oy: q.pe[1], raio: 60, caixas: [[-88, -56, 176, 16]], usa: 'tendaV', alcance: 135, t };
    M.coisas.push(c); armadas.push(c); tSombra = -1;
  }
  function armar(e) {
    const nao = t => { som.nao(); aviso(t, 2.4); };
    if (eu.sub) return nao('Aqui dentro não faz sentido.');
    const x = Math.round(eu.x), y = Math.round(eu.y - 34);
    if (C.barra(x, y) || M.coisas.some(c => c.tipo === 'peca' && !c.oculto && !c.chao && Math.hypot(c.x - x, (c.y - y) * 1.5) < (c.caixas ? 190 : (c.raio || 20) + 110))) return nao('Não tem espaço aqui. A lona precisa de uns passos livres em volta.');
    if (C.briga()) return nao('Agora não!');
    C.faz(2.8, () => {
      const i = bolsa().l.findIndex(o => o === e || o.it.id === 'tendaLevar'); if (i < 0) return; bolsa().l.splice(i, 1);
      const t = { x, y }; Z().tendas.push(t); ergue(t); C.empurra(eu); som.achou(); aviso('A lona estica, e o chão fica dez passos mais fresco.', 3); C.treina('constroi', 0.2);
    }, { cada: 0.6, tique: () => som.enfaixa(), gesto: 'terra' });
  }
  function desarma(c) {
    const it = novoItem('tendaLevar'); let onde = null;
    if (guardaIt(bolsa(), it) === 0) onde = 'mochila'; else { const f = C.cargas.find(f => f.dono && !f.caido && !f.sub && dist(f, eu) < 700 && guardaIt(f.grade, it) === 0); if (f) onde = f.nome; }
    if (!onde) { som.nao(); return aviso('Enrolada, ela não cabe em lugar nenhum. Abra espaço na mochila ou na carga.', 3); }
    M.coisas.splice(M.coisas.indexOf(c), 1); armadas.splice(armadas.indexOf(c), 1); Z().tendas.splice(Z().tendas.indexOf(c.t), 1); tSombra = -1; som.enfaixa();
    aviso(onde === 'mochila' ? 'Lona, varas e manta, enroladas outra vez.' : 'A tenda vai no lombo: ' + onde + ' nem repara.', 2.4);
  }
  const quente = () => { const h = C.hora(); return h >= 9.5 && h < 15.75; };
  function espera(ate) {   // parado na sombra até a hora boa
    if (C.briga()) { som.nao(); return aviso('Com eles por perto, não dá para sentar.', 2.2); }
    const h = (ate - C.hora() + 24) % 24, n = eu.need; C.passaHoras(h);
    for (const o of [n, ...C.nossos().map(j => j.need)]) { o.sede = Math.min(0.9, o.sede + 0.03 * h); o.fome = Math.min(0.92, o.fome + 0.03 * h); o.sono = Math.max(0, o.sono - 0.05 * h); }
    if (C.maquina()) n.sede = 0; eu.fol = 1; G.queima = Math.max(0, (G.queima || 0) - 0.4); C.mundoAnda(); som.menu();
    aviso(ate === 16 ? 'A sombra gira devagar em volta de você. O sol já desceu: dá para andar.' : 'O céu fica laranja, depois azul. O chão devolve o calor aos poucos.', 3.6);
  }
  const esperas = () => [quente() && { txt: 'Esperar o sol baixar', f: () => espera(16) }, dia() && { txt: 'Esperar a noite', f: () => espera(18.5) }].filter(Boolean);
  function naTenda(c) {
    escolhas('A tenda', [
      { txt: 'Deitar e dormir', off: eu.need.sono < 0.3, porque: 'Você não está com sono.', f: () => { if (C.briga()) { som.nao(); return aviso('Com eles por perto, não.', 2); } C.comecaEvento('sono', { seguro: true, msg: 'Você acorda com a lona batendo de leve. Lá fora, areia até onde o olho vai.' }); } },
      ...esperas(), { txt: 'Desarmar e levar', f: () => desarma(c) }, { txt: 'Deixar assim', f: () => {} }]);
  }

  // ---------- a aguada seca ----------
  function cavaBarro(i) {
    if (!conta(bolsa(), 'pa') && veste(eu.corpo, 'arma1') !== 'pa' && veste(eu.corpo, 'arma2') !== 'pa') { som.nao(); return aviso('Barro rachado. Se sobrou água, está mais fundo do que a mão alcança.', 3); }
    if (Z().cavou[i] === G.dia) { som.nao(); return aviso('O buraco ainda não juntou outro gole.', 2.4); }
    C.faz(4, () => { Z().cavou[i] = G.dia; eu.need.sede = Math.max(0, eu.need.sede - GOLE); som.bebe(); C.treina('sobrevive', 0.4); aviso('No fundo do buraco junta um dedo de água escura. Tem gosto de moeda. Desce.', 3.4); }, { gesto: 'cava', tique: () => som.cata() });
  }

  // ---------- usar ----------
  function interativos() { return castigaHora() && sombra() && !sombra().startsWith('tenda') && !eu.sub && !eu.vx && !eu.vy ? [{ x: eu.x, y: eu.y - 48, usa: 'sombraV', alcance: 90 }] : []; }
  const castigaHora = () => dentro() && quente();
  function rotulo(c) {
    if (c.usa === 'tendaV') return 'A sua tenda'; if (c.usa === 'sombraV') return 'Sentar na sombra'; if (c.usa === 'aguadaS') return 'Cavar o barro seco';
    if (c.aguada !== undefined && c.usa === 'poco') return aguaMax(eu.corpo) > (eu.corpo.agua || 0) ? 'Beber e encher o cantil' : 'Beber da aguada'; return null;
  }
  function usa(c) {
    if (c.usa === 'tendaV') { naTenda(c); return true; } if (c.usa === 'aguadaS') { cavaBarro(c.aguada); return true; }
    if (c.usa === 'sombraV') { escolhas('Na sombra', [...esperas(), { txt: 'Levantar', f: () => {} }]); return true; } return false;
  }

  // ---------- a comida ----------
  function apodrece() {
    let n = 0; const l = [bolsa(), ...C.nossos().filter(j => dist(j, eu) < 900).map(j => j.corpo.grade), ...C.cargas.filter(f => f.dono && dist(f, eu) < 900).map(f => f.grade)];
    for (const gr of l) for (const e of gr.l) if (ESTRAGA.includes(e.it.id)) { e.it.id = 'estragada'; e.it.gira = false; n++; } return n;
  }
  const temFresca = () => [bolsa(), ...C.cargas.filter(f => f.dono && dist(f, eu) < 900).map(f => f.grade)].some(g => g.l.some(e => ESTRAGA.includes(e.it.id)));

  // ---------- a cada passo ----------
  function passo(dt) {
    const z = Z(); if (!z) return; const la = dentro();
    if (!la) { z.calor = Math.max(0, z.calor - dt * 0.5); if (!z.calor) z.cheiro = 0; } else {
      if (dia()) { z.calor += dt * (meioDia() ? 1.5 : 1) * (sombra() ? 0.4 : 1);   // uns sete minutos de sol: aí a carne passa
        if (z.calor > 260 && !z.cheiro && temFresca()) { z.cheiro = 1; C.sinal('cheiro', 'A carne da mochila começou a cheirar. Neste sol, ela não chega à noite.', eu, 'Hum... esse cheiro', null, 4); }
        if (z.calor > 430) { z.calor = 0; z.cheiro = 0; if (apodrece()) { som.nao(); aviso('A comida fresca passou do ponto. O que é seco e salgado continua bom.', 4); } } }
      if (castiga() && G.t > (G.avisou.meiodia || 0)) { G.avisou.meiodia = G.t + 75; C.sinal('meiodia', 'O sol está em cima da cabeça e o chão devolve tudo. Uma pedra grande ou uma lona faz sombra; daqui a umas horas ele desce.', eu, 'Que sol...', null, 5); }
      if (fofa() && (eu.vx || eu.vy) && !C.pisaMacio()) { if ((tDevagar += dt) > 1.2 && !G.avisou.fofa) { G.avisou.fofa = 1; C.sinal('fofa', 'A areia aqui afunda até a canela. O chão mais escuro é firme.', eu, null, null, 4); } } else tDevagar = 0;
      if (noVazio(eu.x, eu.y, 0.7)) C.sabeOnde();
    }
    if ((passo.t = (passo.t || 0) - dt) > 0) return; passo.t = 1;
    if (!eu.sub) { olhou(eu.x, eu.y, C.escuro() ? 700 : 1150);
      for (const f of C.cargas) if (f.dono && !f.caido && f.sede > 0.6 && barris(f.grade).length && tiraGole(f.grade)) { f.sede = Math.max(0, f.sede - 0.6); if (C.naTela(f)) balao(f, 'Slurp', 1.2, 0); }
      const cao = C.cao; if (cao && cao.dono && !cao.caido && cao.sede > 0.6 && deBeber(cao)) { cao.sede = Math.max(0, cao.sede - 0.7); if (C.naTela(cao)) balao(cao, 'Slurp', 1.2, 0); } }
  }

  // ---------- caído de sede no meio do nada: quem acha você ----------
  function leva(x, y) {
    const l = [...C.amigos().filter(a => !a.sub && (a.modo || 'segue') === 'segue'), ...C.cargas.filter(f => f.dono && !f.sub && f.modo === 'segue')].filter((a, i, t) => t.indexOf(a) === i && dist(a, eu) < 2500);
    Object.assign(eu, { x, y, vx: 0, vy: 0, sub: false }); C.empurra(eu); l.forEach((a, i) => { Object.assign(a, { x: eu.x - 90 - (i % 3) * 80, y: eu.y + 40 + Math.floor(i / 3) * 60, vx: 0, vy: 0 }); C.empurra(a); if (a.need) a.need.sede = Math.min(a.need.sede, 0.4); if (typeof a.sede === 'number') a.sede = Math.min(a.sede, 0.3); });
  }
  const perto = l => l.slice().sort((a, b) => Math.hypot(a.x - eu.x, a.y - eu.y) - Math.hypot(b.x - eu.x, b.y - eu.y))[0];
  function quemAcha() {
    const z = Z(), D = G.dunas || {}, l = [['mascate', 0.35 + Math.max(0, G.rep.moradores) * 0.2]];
    if (!D.foram && !D.roubou) l.push(['povo', 0.4]);
    if (C.cela()) l.push(['correntes', (z.ult === 'correntes' ? 0 : 0.12) + (C.comEscamado() ? 0.2 : 0)]);
    if (z.ult !== 'ninguem') l.push(['ninguem', 0.13]);
    let v = R() * l.reduce((s, q) => s + q[1], 0); for (const [k, p] of l) if ((v -= p) <= 0) return k; return 'mascate';
  }
  function resgate(forca) {
    if (!dentro(eu, 1)) return null;
    const quem = forca || quemAcha(), n = eu.need, c = eu.corpo; Z().ult = quem; C.passaHoras(quem === 'ninguem' ? 3 : 6); C.mundoAnda(); eu.vida = Math.max(0.35, eu.vida); eu.sangra = 0; eu.fol = 1; eu.furtivo = 20;
    let msg;
    if (quem === 'correntes') { n.sede = 0.45; msg = 'Três sombras compridas, uma corrente arrastando. "Esse ainda respira. Dá para vender." ' + C.prende(); }
    else if (quem === 'mascate') {
      const p = perto(PARADAS.map(([x, y]) => ({ x, y }))), paga = Math.min(60, Math.ceil(c.cunhas * 0.4)); leva(p.x + 150, p.y + 150); n.sede = 0.15; if (aguaMax(c)) c.agua = Math.max(c.agua || 0, aguaMax(c)); c.cunhas -= paga; C.lembra('Caí de sede no Vazio. Um mascate me trouxe no lombo do bicho dele até um poço.');
      msg = 'Balanço, cheiro de bicho e de pimenta. Um mascate achou você e trouxe até um poço, na beira do deserto.' + (paga ? ' A conta estava presa no seu cinto, já paga: água, sombra e frete.' : ' No bolso, um bilhete: "Fica me devendo uma história."');
    } else if (quem === 'povo') {
      const a = perto(AGUADAS.filter((_, i) => Z().on[i])), l = ['sal', 'tamaras', 'lenha', 'madeira', 'carne', 'pao', 'trapos'].find(id => conta(c.grade, id) > 1), q = l ? Math.ceil(conta(c.grade, l) / 2) : 0; if (q) tira(c.grade, l, q);
      leva(a.x + 40, a.y + 190); n.sede = 0.2; if (aguaMax(c)) c.agua = Math.max(c.agua || 0, 2); olhou(a.x, a.y, 400); C.lembra('Caí de sede no Vazio. Acordei do lado de uma aguada, com um pano azul molhado na testa.');
      msg = 'Um pano azul molhado na testa, e ninguém em volta. Trouxeram você até uma aguada.' + (q ? ' Falta na mochila metade: ' + ITENS[l].nome.toLowerCase() + '. É o preço justo deles.' : ' Não levaram nada. Acharam pouco.');
    } else { n.sede = 0.5; C.lembra('Caí de sede no Vazio. Ninguém passou.'); msg = 'O frio da sombra acorda você. Ninguém passou. O orvalho da lona e da pedra deu para um gole, e só.'; }
    if (C.maquina()) n.sede = Math.min(n.sede, 0.3); eu.furtivoEm = { x: eu.x, y: eu.y }; return msg;
  }

  // ---------- o que se conta por aí ----------
  const DA_AGUA = i => (Z().on[i] ? ['Vi passarinho descendo pros lados d' + AGUADAS[i].nome + '. Passarinho não desce à toa.', 'Tem água n' + AGUADAS[i].nome + '. Pelo menos tinha, essa semana.'] : ['A ' + AGUADAS[i].nome.slice(2) + ' virou barro rachado. Não conte com ela.', 'Quem foi beber n' + AGUADAS[i].nome + ' voltou com a boca cheia de terra.'])[G.dia % 2];
  const PROSA = [['No Vazio não se anda ao meio-dia. Quem anda, anda pouco.'], ['Areia escura é firme, areia clara engole a bota. No deserto do meio isso vale mais que mapa.'], ['Lá no meio o papel não ajuda. Guarde o nome das pedras: A Mesa, As Três Irmãs, A Janela.'], ['Quem não quer ser visto na estrada corta pelo meio. Uns chegam.']];
  function boato() { return R() < 0.65 ? [DA_AGUA(R() * 3 | 0)] : PROSA[R() * PROSA.length | 0]; }
  const daAgua = l => l.map(DA_AGUA);   // quem mora na beira sabe da aguada mais perto

  return { faltaAgua: gr => barris(gr).some(b => (b.agua || 0) < BARRIL), comeca, dados: () => Z(), fresco: () => { if (!Z() || eu.sub) return false; const s = sombra(); return s === 'tenda_levar' || !!s && dentro(); }, dia: () => sorteia(false), passo, sombra, sede, cansa, castiga, passada, fofa, semMapa, papelBranco, olhou, mapa, noBicho, usaItem, enche, deBeber, goles, interativos, rotulo, usa, resgate, quemAcha, boato, daAgua, apodrece, espera, armadas: () => armadas,
    aguas: () => AGUADAS.filter((_, i) => Z() && Z().on[i]), sorteia, mostra, dentro };
}
