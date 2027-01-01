// Rahal, mini jogo: as Estradas (v54). As três caravanas da Guilda, que andam mesmo quando você não vê.
// Longe de você, uma caravana é só um número: a que distância ela está na rota (ROTAS, em mundo.js). Perto, vira gente:
// o mestre, dois carregadores, a escolta e o bicho de carga. O que ela leva muda a prateleira e o preço das lojas.
// Também moram aqui os destroços, os assaltantes e as patrulhas (a da Ferrugem e a das Correntes).
// Nada disto é tarefa: não tem aviso, marca no mapa nem lista. Quem quiser, conversa com o mestre.
// O jogo passa o que este arquivo precisa por C (contexto).
import { ROTAS, VAGAS, pontoDaRota } from './mundo.js?v=89';
import { ITENS, guarda, novoItem, tem, conta, tira } from './itens.js?v=89';
import { segundos } from './relogio.js?v=89';

const VEL = 58, VE = 2300, DIA = 1440;   // passo da caravana por segundo; a que distância ela vira gente; minutos num dia
// o que cada rota entrega em cada parada: [loja, itens]
const ENTREGA = {
  oeste: { posto: [['zuleica', ['pao', 'trapos', 'flecha', 'cantil', 'jaqueta']]], ferrugem: [['ferrugem', ['picareta', 'flecha', 'colete', 'botas']]], pontofinal: [['bento', ['espada', 'lanca', 'flecha']], ['lauro', ['picareta', 'lampiao', 'trapos']]] },
  sal: { pontofinal: [['iris', ['lenco', 'turbante', 'oculos', 'tunica']], ['tonha', ['tamaras', 'moringa']]], vila: [['joana', ['pao', 'moringa', 'lenha', 'trapos']]], fendas: [['fendas', ['moringa', 'tamaras', 'lampiao', 'tala', 'erva']]] },
  sul: { guilda: [['guilda', ['pao', 'carne', 'trapos', 'lampiao', 'mochLona']]], vila: [['joana', ['tamaras', 'sopa', 'flecha', 'tala']]], pontofinal: [['lauro', ['cantil', 'mochLona', 'mochCouro', 'lenha']], ['tonha', ['carne', 'pao', 'sopa']]] },
};
const LUGARES = { ferrugem: 'o Posto da Ferrugem', posto: 'o Posto 7', pontofinal: 'o Ponto Final', vila: 'a Vila do Trilho', fendas: 'a Vila das Fendas', guilda: 'o Posto da Guilda' };
const DE = { ferrugem: 'do Posto da Ferrugem', posto: 'do Posto 7', pontofinal: 'do Ponto Final', vila: 'da Vila do Trilho', fendas: 'da Vila das Fendas', guilda: 'do Posto da Guilda' };
const QUEM = [
  { id: 'oeste', nome: 'Mestre Ubaldo', ela: false, folha: 'andarilho', bicho: 'corcunda', leva: 'ferro da pedreira e pão da cidade', roupa: { camisa: ['#2e4a6e', 1], cabelo: ['#8e8a84', 1], camo1: ['#5a4a3a', 1], camo2: ['#6a5a46', 1], camo3: ['#403428', 1], camo4: ['#4e4234', 1], mochila: ['#7a5634', 1] }, chapeu: 'chapeu' },
  { id: 'sal', nome: 'Mestra Cidália', ela: true, folha: 'zuleica', bicho: 'garapa', leva: 'sal das Fendas e pano do Ponto Final', roupa: { camisa: ['#d8ccb0', 1], cabelo: ['#2a1a12', 1], camo1: ['#2e4a6e', 1], camo2: ['#3a5a82', 1], camo3: ['#20344e', 1], camo4: ['#28405e', 1] }, chapeu: 'turbante' },
  { id: 'sul', nome: 'Mestre Quirino', ela: false, folha: 'andarilho', bicho: 'corcunda', leva: 'óleo das naves, corda e carne-seca', roupa: { camisa: ['#6a7a4e', 1], cabelo: ['#1e1612', 1], camo1: ['#2e4a6e', 1], camo2: ['#3a5a82', 1], camo3: ['#20344e', 1], camo4: ['#28405e', 1], mochila: ['#4e4234', 1] }, chapeu: 'turbante' },
];
export const ROUPA_ESCOLTA = { camisa: ['#2e4a6e', 1], camo1: ['#6a5a46', 1], camo2: ['#7a6a54', 1], camo3: ['#4e4234', 1], camo4: ['#5e5040', 1], cabelo: ['#241812', 1] };

// quem entra no fim da lista de quem luta (jogo.js põe em BANDIDOS): duas escoltas por caravana, três assaltantes e a patrulha das Correntes
export const LUTADORES = cores => [
  ...[0, 1, 2].flatMap(k => ['lanca', 'espada'].map(arma => ({ arma, x: 600, y: 700 + k * 100, nome: 'Escolta da Guilda', grupo: 'escolta', caravana: k, vida: 1.5, folha: 'andarilho', cores: ROUPA_ESCOLTA, roupa: { tronco: 'colete', cabeca: arma === 'lanca' ? 'chapeu' : 'lenco' } }))),
  ...['espada', 'porrete', 'arco'].map((arma, i) => ({ arma, x: 600, y: 1100 + i * 60, nome: 'bandido', grupo: 'estrada', vida: 1.3, roupa: { tronco: i ? 'colete' : 'jaqueta', cabeca: 'lenco' } })),
  ...['lanca', 'espada', 'besta'].map((arma, i) => ({ arma, x: 25600 + i * 70, y: 9400 + i * 30, nome: 'Correntes', grupo: 'patrulha', vida: 1.2, cores, roupa: { tronco: 'colete', cabeca: 'capuz' } })),
];

export function criaEstradas(C) {
  const { G, eu, bandidos, cidadaos, gente, dist, som, aviso, balao, mudaFama, abreFala, escolhas, R, entre } = C;
  const horaDe = t => (t % DIA) / 60, deDia = h => h >= 5 && h < 20.5;
  const E = () => G.estradas;

  // ---------- as pessoas ----------
  const CARA = QUEM.map((q, k) => {
    const rota = ROTAS.find(r => r.id === q.id), corpo = C.chapeu(q.chapeu);
    const mestre = C.cid('mestre_' + q.id, q.nome, q.folha, 0, 0, { oculto: true, estrada: k, ela: q.ela, alcance: 125, roupa: q.roupa, corpo });
    const carr = [0, 1].map(i => C.cid('carreg_' + q.id, i ? 'Carregadora' : 'Carregador', i ? 'zuleica' : 'andarilho', 0, 0, { oculto: true, estrada: k, ela: !!i, fardo: true, roupa: { camisa: [['#8a6a46', '#6a4a5a', '#5a6a4a'][k], 1], cabelo: ['#1e1612', 1], camo1: ['#5a4a3a', 1], camo2: ['#6a5a46', 1], camo3: ['#403428', 1], camo4: ['#4e4234', 1], mochila: ['#2e4a6e', 1] }, corpo: C.chapeu('lenco') }));
    const bicho = C.fera(q.bicho, 0, 0, { inimigo: false, oculto: true, estrada: k, raioP: q.bicho === 'corcunda' ? 44 : 30 });
    return { k, q, rota, fim: rota.L[rota.L.length - 1], mestre, carr, bicho, esc: bandidos.filter(b => b.caravana === k) };
  });
  const sobrevivente = C.cid('sobrevivente', 'Carregador ferido', 'andarilho', 0, 0, { oculto: true, estrada: 'vivo', alcance: 110, roupa: { camisa: ['#6e5a46', 1], cabelo: ['#1e1612', 1], camo1: ['#4a3e32', 1], camo2: ['#5a4c3e', 1], camo3: ['#362c22', 1], camo4: ['#443828', 1] }, corpo: C.chapeu(null) });
  const civis = CARA.flatMap(c => [c.mestre, ...c.carr]);
  cidadaos.push(...civis, sobrevivente); gente.push(...civis, sobrevivente, ...CARA.map(c => c.bicho));
  const ladroes = bandidos.filter(b => b.grupo === 'estrada'), correntes = bandidos.filter(b => b.grupo === 'patrulha');
  const todos = c => [c.mestre, ...c.carr, c.bicho];
  const vivos = c => c.esc.filter(b => !b.caido && !b.oculto);

  // ---------- o estado (vai no save) ----------
  function nova() {
    const car = CARA.map((c, k) => ({ s: [0.5, 0.3, 0.62][k] * c.fim, dir: [1, 1, -1][k], est: 'anda', ate: 0, g: 2, f: 3, acampa: null, com: null, culpa: false, volta: 0, calmo: 0 }));
    // um rastro para quem estiver andando para o Ponto Final: a caravana que não chegou, de antes de o jogo começar
    const w = pontoDaRota(ROTAS[0], ROTAS[0].paradas[1].s + 5200);
    return { car, falta: {}, barato: {}, novas: [], deixou: 0, conta: 0, destrocos: [{ id: 1, x: Math.round(w.x + 40), y: Math.round(w.y + 150), t0: 0.8, f: 1, rota: 0, vivo: true, ajudou: 0 }], n: 1 };
  }
  function comeca(d) {   // jogo novo (sem d) ou save
    const base = nova();
    G.estradas = d ? { ...base, ...JSON.parse(JSON.stringify(d)) } : base;
    if (!Array.isArray(G.estradas.car) || G.estradas.car.length !== CARA.length) G.estradas.car = base.car;
    for (const c of CARA) { some(c); const e = est(c); if (e.est === 'assalto' || e.est === 'atacada') e.est = 'anda'; }
    for (const b of ladroes) sai(b);
    sobrevivente.oculto = true;
  }
  const est = c => E().car[c.k];
  const sai = b => (C.deixaCorpo(b), Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null }));
  function some(c) { for (const p of todos(c)) { p.oculto = true; p.foge = 0; } for (const b of c.esc) sai(b); c.visivel = false; }
  // de pé e pronto: usado na escolta, nos assaltantes e na patrulha quando aparecem
  const ergue = (b, x, y, ia = 'ronda') => { Object.assign(b, { x, y, vx: 0, vy: 0, casa: { x, y }, caido: false, oculto: false, revistado: false, irritado: false, vida: 1, sangra: 0, fol: 1, equil: b.equilMax, ia, estado: 'livre', acao: null, st: {}, viu: ia === 'luta' ? 1.4 : 0, dorme: false, morreuT: null, alvoLuta: null, sub: false }); };

  // onde fica cada um na fila: o mestre na frente, o bicho no meio, a escolta dos lados
  // parada num lugar, sai da estrada: cada caravana tem o seu canto, e as que se encontram não ficam umas em cima das outras
  const RODA = [[0, 0], [104, 34], [-96, 46], [-12, -92]], GUARDA = [[176, -30], [-172, -34]];
  const canto = (c, lugar) => VAGAS[lugar][c.k];
  // na estrada, cada uma anda no seu lado: quem vai cruza com quem volta sem se atravessar
  const FAIXA = 96;
  const FILA = [[0, 0], [150, 34], [215, -30], [80, -6]], LADO = [[40, 62], [130, -66]];
  function lugarNaFila(c, i, escolta) {
    const e = est(c);
    if (e.acampa) { const n = i + (escolta ? 4 : 0), a = n * 1.05 + 0.4, r = escolta ? 190 : i === 3 ? 210 : 92; return { x: e.acampa.x + Math.cos(a) * r, y: e.acampa.y + Math.sin(a) * r * 0.6 }; }
    const onde = e.est === 'parada' && c.rota.paradas.find(q => Math.abs(q.s - e.s) < 2);
    if (onde) { const v = canto(c, onde.lugar), [x, y] = (escolta ? GUARDA : RODA)[i]; return { x: v[0] + x, y: v[1] + y }; }
    const [tras, lado] = escolta ? LADO[i] : FILA[i], p = pontoDaRota(c.rota, e.s - e.dir * tras), l = (lado + (cruza(c) ? FAIXA : 0)) * e.dir;
    return { x: p.x - p.uy * l, y: p.y + p.ux * l * 0.8 };
  }
  const emPe = c => !['perdida', 'assalto', 'atacada'].includes(est(c).est);
  const ondeVai = c => { const e = est(c), p = pontoDaRota(c.rota, e.s); return { x: p.x, y: p.y, ux: p.ux * e.dir, uy: p.uy * e.dir }; };
  // vem outra de frente? cada uma vai para a sua direita
  function cruza(c) { const a = ondeVai(c); return CARA.some(o => { if (o === c || est(o).est !== 'anda') return false; const b = ondeVai(o); return Math.hypot(a.x - b.x, a.y - b.y) < 900 && a.ux * b.ux + a.uy * b.uy < 0; }); }
  // outra logo à frente, no mesmo rumo: espera ela abrir distância
  function espera(c) {
    const a = ondeVai(c);
    return CARA.some(o => {
      if (o === c || est(o).est !== 'anda' || !emPe(o)) return false;
      const b = ondeVai(o), dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy); if (d > 560 || a.ux * b.ux + a.uy * b.uy < 0.3) return false;
      const frente = dx * a.ux + dy * a.uy; return Math.abs(frente) < 2 ? o.k < c.k : frente > 0;
    });
  }
  function lugarDoFogo(c) {   // o acampamento fica fora da estrada, e longe do fogo da outra
    const p = pontoDaRota(c.rota, est(c).s), outros = CARA.filter(o => o !== c && est(o).acampa).map(o => est(o).acampa);
    const em = (l, f) => ({ x: Math.round(p.x - p.uy * l + p.ux * f), y: Math.round(p.y + p.ux * l * 0.88 + p.uy * f) });
    const L = [em(170, 0), em(-190, 0), em(170, 480), em(170, -480), em(-190, 480), em(-190, -480), em(620, 0), em(-640, 0)];
    return L.find(l => outros.every(o => Math.hypot(o.x - l.x, o.y - l.y) > 460)) || L[0];
  }
  function aparece(c) {
    const e = est(c); c.visivel = true;
    todos(c).forEach((p, i) => { const l = lugarNaFila(c, i); Object.assign(p, { x: l.x, y: l.y, vx: 0, vy: 0, oculto: false, sub: false, estado: 'livre', foge: 0 }); });
    c.esc.forEach((b, i) => { const l = lugarNaFila(c, i, true); if (i < e.g) { ergue(b, l.x, l.y); b.inimigo = false; b.posto = { x: l.x, y: l.y, ang: 0 }; } else sai(b); });
  }

  // ---------- a viagem ----------
  // a parada seguinte no sentido em que ela vai
  const proxima = c => { const e = est(c), P = c.rota.paradas; return e.dir > 0 ? P.find(p => p.s > e.s + 1) : P.slice().reverse().find(p => p.s < e.s - 1); };
  const falta = (loja, id) => { const f = E().falta[loja + ':' + id]; return f != null && f > C.agoraMin(); };
  const barato = (loja, id) => { const f = E().barato[loja + ':' + id]; return f != null && f > C.agoraMin(); };
  const precoEstrada = (loja, id) => falta(loja, id) ? 1.4 : barato(loja, id) ? 0.8 : 1;
  function entrega(c, lugar, t) {
    const e = est(c); if (e.f <= 0) return;
    C.aoEntregar((ENTREGA[c.rota.id][lugar] || []).map(x => x[0]));
    for (const [loja, ids] of ENTREGA[c.rota.id][lugar] || []) {
      const l = G.lojas[loja];
      for (const id of ids) {
        const k = loja + ':' + id;
        delete E().falta[k]; if (G.esgotou) delete G.esgotou[k];
        E().barato[k] = t + DIA * 1.5;
        if (l && !l.grade.l.some(x => x.it.id === id)) guarda(l.grade, id, ITENS[id].max ? Math.min(ITENS[id].max, 5) : 1);
      }
    }
  }
  function perde(c, t, x, y, culpa) {   // a caravana não chega: falta nas lojas que esperavam, destroços na estrada
    const e = est(c), P = c.rota.paradas.filter(p => e.dir > 0 ? p.s > e.s : p.s < e.s); C.aoPerder(c.q.id);
    for (const p of P) for (const [loja, ids] of ENTREGA[c.rota.id][p.lugar] || []) for (const id of ids) {
      const k = loja + ':' + id; E().falta[k] = t + DIA * 3; delete E().barato[k];
      const l = G.lojas[loja]; if (l && l.grade.l.some(o => o.it.id !== id)) l.grade.l = l.grade.l.filter(o => o.it.id !== id);
    }
    E().novas.unshift({ t, k: c.k, para: P.length ? P[P.length - 1].lugar : null, culpa: !!culpa }); E().novas.length = Math.min(E().novas.length, 3);
    if (!culpa) destroco(c, t, x, y);
    Object.assign(e, { est: 'perdida', volta: t + DIA * 2, acampa: null, com: null });
  }
  function destroco(c, t, x, y) {
    const D = E().destrocos, d = { id: ++E().n, x: Math.round(x), y: Math.round(y), t0: t / DIA, f: 1 + (R() < 0.5 ? 1 : 0), rota: c.k, vivo: R() < 0.55, ajudou: 0 };
    D.push(d); if (D.length > 4) D.shift();
    const AC = C.acampamento, a = Math.atan2(AC.y - y, AC.x - x);   // o rastro de quem levou a carga
    C.trilhaAte({ x: x + 60, y: y + 30 }, { x: x + Math.cos(a) * 1500, y: y + Math.sin(a) * 1100 }, C.agoraDia());
    return d;
  }
  // um pedaço de viagem. t = a hora do mundo; s = quantos segundos de verdade; perto = você está vendo
  function avanca(c, t, s, perto) {
    const e = est(c), h = horaDe(t);
    if (e.est === 'perdida') {
      if (t >= e.volta && !c.visivel) { const P = c.rota.paradas, ini = e.dir > 0 ? P[0] : P[P.length - 1]; Object.assign(e, { s: ini.s, est: 'parada', ate: t + 60, g: 2, f: 3, culpa: false, calmo: 0 }); }
      return;
    }
    if (e.est === 'assalto' || e.est === 'atacada') return;
    if (e.est === 'parada') {
      if (t < e.ate || h < 5 || h >= 17) return;
      const P = c.rota.paradas; if (!proxima(c)) e.dir = -e.dir;
      if (espera(c)) return;   // outra acabou de sair por ali: deixa ela ir na frente   // ponta da rota: volta por onde veio
      e.est = 'anda'; if (perto && !c.mestre.oculto) balao(c.mestre, 'Vamos! Olho na carga!', 2.6, 0);
      return;
    }
    if (e.est === 'acampa') { if (deDia(h)) { e.est = 'anda'; e.acampa = null; } return; }
    if (!deDia(h)) { Object.assign(e, { est: 'acampa', acampa: lugarDoFogo(c) }); return; }
    if (espera(c)) return;
    const alvo = proxima(c); if (!alvo) { e.est = 'parada'; e.ate = t + 60; return; }
    const passo = Math.min(VEL * s, Math.abs(alvo.s - e.s));
    e.s += e.dir * passo;
    if (Math.abs(alvo.s - e.s) < 1.5) return chega(c, alvo, t);
    // bandidos na estrada: só de dia, longe das paradas
    if (t > e.calmo && h > 6.5 && h < 18.5 && c.rota.paradas.every(p => Math.abs(p.s - e.s) > 1500) && R() < s * (e.com ? 0.0028 : perto ? 0.0009 : 0.0005)) {
      e.calmo = t + 300;
      if (perto) { if (ladroes.every(b => b.oculto || b.caido)) ataca(c); }
      else if (R() < 0.35 + e.g * 0.13) { if (R() < 0.5 && e.g > 0) e.g--; else if (e.f > 1) e.f--; }
      else { const p = pontoDaRota(c.rota, e.s); perde(c, t, p.x + 30, p.y + 60); }
    }
  }
  function chega(c, parada, t) {
    const e = est(c), ponta = !proxima({ ...c }) || parada === c.rota.paradas[0] || parada === c.rota.paradas[c.rota.paradas.length - 1];
    e.s = parada.s; entrega(c, parada.lugar, t); if (ponta && e.f > 0) C.aoChegar(c.q.id);
    if (e.com) paga(c, parada);
    Object.assign(e, { est: 'parada', ate: t + (ponta ? 200 : 100), g: 2, f: 3 });
    if (c.visivel) for (const [i, b] of c.esc.entries()) if (b.oculto || b.caido) { if (!C.naTela(b)) { const l = lugarNaFila(c, i, true); ergue(b, l.x, l.y); b.inimigo = false; } }
  }
  function paga(c, parada) {   // chegou com você do lado: o pagamento é pelo que chegou inteiro
    const e = est(c), m = e.com; e.com = null;
    if (!c.visivel || dist(eu, c.mestre) > 1300 || eu.sub) return deixou();
    const longe = Math.abs(parada.s - m.s0), k = Math.max(0, Math.min(1, e.f / Math.max(1, m.f0)));
    const n = longe < 1500 ? 5 : Math.round((22 + longe / 360) * (0.35 + 0.65 * k));
    eu.corpo.cunhas += n; som.moeda();
    balao(c.mestre, k >= 1 ? 'Chegou tudo! Toma, é seu.' : k > 0.4 ? 'Chegou quase tudo. Toma a sua parte.' : 'Perdemos muita coisa. Mas estamos vivos.', 4, 0);
    aviso(c.q.nome + ' conta as cunhas na sua mão.', 3);
    if (longe >= 1500) { C.fato('ajudou', { x: 0.7 }); mudaFama('guilda', 0.06 + 0.1 * k); mudaFama('moradores', 0.03); }
  }
  function deixou() { E().deixou = C.agoraMin(); mudaFama('guilda', -0.1); }

  // ---------- briga na estrada ----------
  function ataca(c) {
    const e = est(c), p = pontoDaRota(c.rota, e.s + e.dir * 520), l = R() < 0.5 ? 1 : -1;
    e.est = 'atacada'; e.semG = 0; e.briga = 0; e.ajudou = 0;
    ladroes.forEach((b, i) => { ergue(b, p.x - p.uy * l * (260 + i * 60), p.y + p.ux * l * (200 + i * 50)); b.casa = { x: c.mestre.x, y: c.mestre.y }; b.alvo = { x: c.mestre.x + (i - 1) * 60, y: c.mestre.y + 30 }; b.espera = 99; b.assalta = c.k; b.cobra = false; b.nome = 'bandido'; b.inimigo = true; b.corpo.eq.arma1 = C.sorteia(['espada', 'porrete', 'arco'][i], 1); });
    balao(c.mestre, 'Bandidos! Fecha a roda!', 3, 0); som.alerta();
  }
  function vaza(b, c) {   // foge para longe da caravana e some fora da tela
    const a = Math.atan2(b.y - c.mestre.y, b.x - c.mestre.x) || 0;
    b.ia = 'foge'; b.alvoLuta = null; b.viu = 0; b.casa = { x: b.x + Math.cos(a) * 2600, y: b.y + Math.sin(a) * 2000 }; b.alvo = null;
  }
  function passoAtaque(c, dt) {
    const e = est(c), dePe = ladroes.filter(b => !b.caido && !b.oculto && b.ia !== 'foge'), g = vivos(c);
    for (const b of dePe) if (b.ia === 'ronda' && !g.length && dist(b, c.mestre) < 170) e.semG += dt / dePe.length;
    e.g = g.length; e.briga = (e.briga || 0) + dt;
    // o último que sobra não fica para morrer, e briga nenhuma prende a caravana na estrada
    if (dePe.length && g.length && (dePe.length === 1 && e.briga > 25 || e.briga > 90)) { for (const b of dePe) { vaza(b, c); balao(b, 'Deixa essa! Vamos embora!', 2, 0); } return; }
    if (!dePe.length || dePe.every(b => dist(b, c.mestre) > 1700)) {   // a estrada é de novo da Guilda
      e.est = 'anda'; e.calmo = C.agoraMin() + 400;
      for (const b of ladroes) if (!b.caido) vaza(b, c);
      if (e.ajudou) { balao(c.mestre, 'Essa eu não esqueço, andarilho.', 3.5, 0); mudaFama('guilda', 0.08); mudaFama('moradores', 0.02); C.fato('ajudou'); }
      else balao(c.mestre, 'Conta os fardos. Vamos sair daqui.', 3, 0);
    } else if (e.semG > 9) {   // ninguém mais defende: levam a carga
      const { x, y } = c.mestre; perde(c, C.agoraMin(), x + 40, y + 50); foge(c, dePe[0]);
      for (const b of dePe) vaza(b, c);
    }
  }
  function foge(c, de) { for (const p of todos(c)) { p.foge = 30; p.fogeDe = { x: de.x, y: de.y }; } for (const b of c.esc) if (!b.caido) sai(b); }
  // você contra a caravana
  function agrediu(b) { const c = CARA[b.caravana]; if (c) assalto(c); }
  function assalto(c) {
    const e = est(c); if (e.est === 'assalto' || e.est === 'perdida') return;
    C.fato('caravana'); const foi = e.com; e.est = 'assalto'; e.com = null; e.culpa = true; e.acampa = null;
    for (const b of vivos(c)) Object.assign(b, { irritado: true, inimigo: true, ia: 'luta', viu: 1.4, casa: { x: b.x, y: b.y } });
    balao(c.mestre, foi ? 'Traidor! Você comeu do nosso pão!' : 'É assalto! Protejam a carga!', 3, 0); som.alerta();
  }
  function passoAssalto(c) {
    const e = est(c), g = vivos(c); e.g = g.length;
    if (!g.length) return rende(c);
    if (eu.caido || G.evento || dist(eu, c.mestre) > 1900) {   // você foi embora (ou caiu): a caravana segue, e conta
      for (const b of g) Object.assign(b, { irritado: false, inimigo: false, ia: 'ronda', alvoLuta: null });
      e.est = 'anda'; e.calmo = C.agoraMin() + 300; e.culpa = false; E().conta = Math.max(E().conta || 0, C.agoraMin() + 90); E().tam = Math.max(E().tam || 0, 0.35);
    }
  }
  function rende(c) {   // larga os fardos e corre. Quem escapa conta: a fama cai quando eles chegam a algum lugar
    const e = est(c), { x, y } = c.mestre, n = e.f;
    for (let i = 0; i < n; i++) C.largaChao('fardo', 1, novoItem('fardo'), x + (i - 1) * 46 + entre(-8, 8), y + 34 + entre(0, 16));
    balao(c.mestre, 'Leva! Leva tudo! Só deixa a gente ir!', 3.5, 0);
    e.f = 0; perde(c, C.agoraMin(), x, y, true); foge(c, eu);
    E().conta = C.agoraMin() + 60; E().tam = 0.6;
  }

  // ---------- o passo de cada quadro ----------
  function andaAte(p, l, dt, vel) {
    const dx = l.x - p.x, dy = l.y - p.y, d = Math.hypot(dx, dy);
    if (d > 9) C.anda(p, dx / d * Math.min(vel, d * 1.8), dy / d * Math.min(vel, d * 1.8), dt); else C.anda(p, 0, 0, dt);
    C.move(p, dt); return d;
  }
  function passoCaravana(c, dt) {
    const e = est(c), p = e.est === 'perdida' && c.visivel ? c.mestre : pontoDaRota(c.rota, e.s), d = Math.hypot(p.x - eu.x, p.y - eu.y), t = C.agoraMin();
    const ve = !eu.sub && d < VE + (c.visivel ? 300 : 0) && !(e.est === 'perdida' && !c.visivel);
    if (ve && !c.visivel) aparece(c); else if (!ve && c.visivel) { if (e.est === 'atacada' || e.est === 'assalto') { e.est = 'anda'; for (const b of ladroes) sai(b); } if (e.com) { e.com = null; deixou(); } some(c); }
    if (!c.visivel) return avanca(c, t, dt, false);
    if (e.est === 'perdida') {   // fugindo
      let longe = true;
      for (const q of todos(c)) if (!q.oculto) {
        q.foge -= dt; const a = Math.atan2(q.y - q.fogeDe.y, q.x - q.fogeDe.x) + (q === c.bicho ? 0.4 : 0);
        C.anda(q, Math.cos(a) * 175, Math.sin(a) * 130, dt); C.move(q, dt);
        if (q.foge <= 0 && !C.naTela(q) || dist(q, eu) > 1900) q.oculto = true; else longe = false;
      }
      if (longe) c.visivel = false;
      return;
    }
    const falando = [c.mestre, ...c.carr].some(q => G.falando(q)) && dist(c.mestre, eu) < 500, pt = pontoDaRota(c.rota, e.s);
    if (e.est === 'atacada') passoAtaque(c, dt); else if (e.est === 'assalto') passoAssalto(c);
    else if (!falando && !(G.torm > 0.5) && !(e.est === 'anda' && Math.hypot(c.mestre.x - pt.x, c.mestre.y - pt.y) > (cruza(c) ? 240 : 140))) avanca(c, t, dt, true);
    const parado = falando || G.torm > 0.5 || e.est === 'atacada' || e.est === 'assalto' || e.est === 'perdida';
    todos(c).forEach((q, i) => {
      if (parado) { C.anda(q, 0, 0, dt); C.move(q, dt); if (e.est === 'atacada' || e.est === 'assalto') q.agachado = q !== c.bicho && q !== c.mestre; return; }
      q.agachado = false;
      const l = lugarNaFila(c, i), dd = andaAte(q, l, dt, q === c.mestre ? 105 : 120);
      if (dd > 700) Object.assign(q, { x: l.x, y: l.y });
      else if (dd < 12 && e.acampa) { q.ang = C.angDe(e.acampa.x - q.x, e.acampa.y - q.y); q.dir = C.dirDe(q.ang); }
      if (q.anda && e.est === 'anda' && R() < dt * 1.6) (G.rastros = G.rastros || []).push({ x: Math.round(q.x + entre(-8, 8)), y: Math.round(q.y), t0: C.agoraDia(), ang: Math.atan2(q.vx, q.vy), bicho: q === c.bicho });
    });
    if (e.est !== 'assalto' && e.est !== 'perdida') c.esc.forEach((b, i) => { if (!b.caido) { const l = lugarNaFila(c, i, true); b.posto = parado ? b.posto || l : { ...l, ang: 0 }; b.ritmo = 2.2; } });
    if (e.com && dist(eu, c.mestre) > 1500) { e.com.longe = (e.com.longe || 0) + dt; if (e.com.longe > 40) { e.com = null; balao(c.mestre, 'Foi embora. Sempre vão.', 3, 0); deixou(); } }
    else if (e.com) e.com.longe = 0;
  }
  function caiu(o, por) {   // chamado quando alguém da escolta ou um assaltante cai
    if (o.grupo === 'estrada' && (por === eu || por && (por.amigo || por.contratado))) { const c = CARA[o.assalta]; if (c) est(c).ajudou = 1; }
  }
  // as patrulhas: a da Ferrugem vai e volta na estrada do posto; a das Correntes, na estrada do leste, caçando Escamados
  const vaivem = (m, a, b, v) => { const t = segundos(m), L = b - a, k = (t * v) % (2 * L); return a + (k < L ? k : 2 * L - k); };
  function passoPatrulhas(t) {
    const F = C.patrulhaF, sF = vaivem(t, 200, 3400, 34);
    F.forEach((gd, i) => {
      const p = pontoDaRota(ROTAS[0], sF - i * 80); gd.posto = { x: p.x + 20, y: p.y + (i ? 40 : -30), ang: 0 }; gd.ritmo = 2;
      if (Math.hypot(gd.x - eu.x, gd.y - eu.y) > 2500 && Math.hypot(gd.posto.x - gd.x, gd.posto.y - gd.y) > 200) { gd.x = gd.posto.x; gd.y = gd.posto.y; }
    });
    const h = horaDe(t), tc = h < 5 ? Math.floor(t / DIA) * DIA - 180 : h > 21 ? Math.floor(t / DIA) * DIA + 21 * 60 : t, sC = vaivem(tc, 9300, 12600, 30);
    correntes.forEach((b, i) => {
      if (b.caido) return;
      const p = pontoDaRota(ROTAS[1], sC - i * 74), x = p.x + 60, y = p.y + [0, 46, -40][i];
      if (b.ia === 'ronda') { b.casa = { x, y }; b.alvo = { x, y }; b.espera = 9; if (Math.hypot(b.x - eu.x, b.y - eu.y) > 2500 && Math.hypot(b.x - x, b.y - y) > 160) { b.x = x; b.y = y; } }
    });
  }
  function passoDestrocos(t) {
    const D = E().destrocos = E().destrocos.filter(d => t / DIA - d.t0 < 5 || Math.hypot(d.x - eu.x, d.y - eu.y) < 1500);
    const d = D.find(d => d.vivo && !eu.sub && Math.hypot(d.x - eu.x, d.y - eu.y) < 1900);
    if (d && sobrevivente.oculto) Object.assign(sobrevivente, { oculto: false, sub: false, x: d.x + 96, y: d.y + 26, agachado: true, vx: 0, vy: 0, anda: false, ang: 0, dir: 0, de: d.id });
    else if (!d) sobrevivente.oculto = true;
  }
  function passo(dt) {
    const t = C.agoraMin();
    for (const c of CARA) passoCaravana(c, dt);
    passoPatrulhas(t); passoDestrocos(t);
    if (!E().car.some(e => e.est === 'atacada')) for (const b of ladroes) if (!b.cobra && b.assalta !== 'sua' && !b.oculto && !b.caido && b.ia !== 'luta' && !C.naTela(b) && dist(b, eu) > 900) sai(b);
    if (E().conta && t > E().conta) { const k = E().tam || 0.35; E().conta = 0; E().tam = 0; mudaFama('guilda', -k); mudaFama('moradores', -k * 0.35); }
  }
  // o tempo pulou (dormiu, desmaiou): todo mundo que não está com você segue viagem
  function pula(min) {
    const fim = C.agoraMin();
    for (const c of CARA) {
      const e = est(c), junto = e.com && c.visivel && dist(eu, c.mestre) < 1500;
      if (junto) { if (e.acampa && deDia(horaDe(fim))) { e.est = 'anda'; e.acampa = null; } continue; }   // quem anda com você espera
      if (e.est === 'assalto' || e.est === 'atacada') { e.est = 'anda'; }
      if (e.com) { e.com = null; deixou(); }
      if (c.visivel) some(c);
      for (let m = 0; m < min; m += 5) { const t = fim - min + m; avanca(c, t, segundos(Math.min(fim, t + 5)) - segundos(t), false); }
    }
    for (const b of ladroes) sai(b);
  }

  // ---------- conversa ----------
  const AGUA = 2;
  function fala(quem) {
    if (quem === sobrevivente) return falaVivo();
    const c = CARA[quem.estrada], e = est(c), corpo = eu.corpo, m = c.mestre;
    if (e.est === 'assalto' || e.est === 'atacada') return aviso('Agora não dá para conversar.', 2);
    const r = G.rep.guilda, alvo = proxima(c), vai = alvo ? alvo.lugar : c.rota.paradas[e.dir > 0 ? 0 : c.rota.paradas.length - 1].lugar;
    if (quem !== m) return abreFala(quem.nome, r < -0.15 ? ['Eu não falo com quem mexe em fardo alheio.'] : [['O fardo é selado. O que tem dentro, só quem manda e quem recebe.'], ['A gente dorme em roda, com o bicho no meio. Assim todo mundo acorda junto.'], ['Já andei essa estrada mais vezes do que tenho dente.'], ['Se vir estaca com pano azul, tá na estrada certa.']][(C.G.t % 4) | 0]);
    const lin = r < -0.5 ? ['Você tem coragem de chegar perto. Escolta, olho nesse aí.'] : r < -0.15 ? ['Eu sei quem você é. Fala de longe.']
      : e.com ? [['Tudo quieto, por enquanto. Olho nos morros.'], ['O bicho sente cheiro de hiena antes da gente. Se ele parar, para também.']][G.dia % 2]
        : e.est === 'acampa' ? ['Senta perto do fogo. De noite, ninguém anda sozinho por aqui.']
          : e.est === 'parada' ? ['Descansando o bicho. Daqui a pouco a gente sai para ' + LUGARES[vai] + '.'] : [(r >= 0.45 ? 'Olha quem vem lá! ' : '') + 'Caravana da Guilda, a caminho ' + DE[vai] + '. Levamos ' + c.q.leva + '.'];
    const lembra = E().deixou && C.agoraMin() - E().deixou < DIA * 4, podeIr = r > -0.15 && !lembra && !e.com;
    abreFala(m.nome, lin, () => escolhas(m.nome, [
      r > -0.5 && { txt: 'Comprar água (duas cunhas)', off: corpo.cunhas < AGUA, porque: 'Faltam cunhas.', f: () => { corpo.cunhas -= AGUA; som.moeda(); eu.need.sede = 0; if (tem(corpo, 'cantil')) corpo.agua = 4; abreFala(m.nome, [C.raca().maquina ? 'Água pra esfriar a chapa? Tá bom, a cunha é a mesma.' : 'Água de cisterna, limpa. Bebe devagar.']); } },
      r > -0.15 && { txt: 'Perguntar da estrada', f: () => abreFala(m.nome, daEstrada(c, e)) },
      r > -0.15 && { txt: 'Ouvir as notícias', f: () => abreFala(m.nome, C.boato()) },
      !e.com && r > -0.5 && { txt: 'Posso ir junto?', f: () => abreFala(m.nome, !podeIr ? [lembra ? 'Da última vez você sumiu no meio do caminho. Vai sozinho.' : 'Com você por perto eu durmo com um olho aberto. Não.'] : ['A estrada é de todo mundo. Se vier bandido, uma mão a mais ajuda.', 'Quem chega com a gente sai com umas cunhas no bolso. Se quiser parar no meio, para. Só não some.'], () => { if (podeIr) { e.com = { s0: e.s, f0: e.f }; if (e.est === 'parada') e.ate = Math.min(e.ate, C.agoraMin() + 8); } }) },
      e.com && { txt: 'Vou ficar por aqui', f: () => { e.com = null; const cedo = alvo && Math.abs(alvo.s - e.s) > 900 && e.est !== 'parada'; if (cedo) { E().deixou = C.agoraMin() - DIA * 2.5; } abreFala(m.nome, [cedo ? 'Avisou, já é mais do que muita gente faz. Vai com sombra.' : 'Então tá. Vai com sombra.']); } },
      e.est === 'acampa' && r > -0.15 && G.membro.servico('fogo', m, () => C.abreFala(m.nome, ['O fogo está bom. Senta aí.'])),
      e.est === 'acampa' && r > -0.15 && { txt: 'Dormir perto do fogo', f: () => C.dormir(true) },
      { txt: 'Mandar largar a carga', info: 'Isto é um assalto.', f: () => ameaca(c) },
      { txt: 'Até mais', f: () => {} },
    ].filter(Boolean)));
  }
  function daEstrada(c, e) {
    const n = E().novas[0], outras = CARA.filter(o => o !== c && est(o).est !== 'perdida');
    if (n && C.agoraMin() - n.t < DIA * 3) return [CARA[n.k].q.nome + (n.k === c.k ? ' era quem fazia esta rota.' : ' não chegou' + (n.para ? ' em ' + ({ ferrugem: 'Ferrugem', posto: 'Posto 7', pontofinal: 'Ponto Final', vila: 'Vila do Trilho', fendas: 'Fendas', guilda: 'casa' })[n.para] : '') + '.'), n.culpa ? 'Dizem que foi gente de estrada mesmo. Alguém que come do lado da gente.' : 'Acharam caixa quebrada e lona rasgada. O que tinha dentro, sumiu.'];
    const o = outras[(G.t | 0) % Math.max(1, outras.length)];
    return o ? [(o.q.ela ? 'A ' : 'O ') + o.q.nome + ' faz a rota ' + ({ oeste: 'do Posto da Ferrugem ao Ponto Final', sal: 'do Ponto Final às Fendas', sul: 'da Guilda ao Ponto Final' })[o.q.id] + '. Se cruzar, diz que eu mandei lembrança.', 'Segue as estacas de pano azul. Entre uma e outra, não tem amigo.'] : ['Só eu na estrada, esses dias. Não gosto disso.'];
  }
  // renda-se ou lute: pesa quantos você tem do lado, a arma na mão e o nome que você já fez
  function ameaca(c) {
    const e = est(c), g = vivos(c).length, forca = (C.armado() ? 1 : 0) + C.amigosDeBriga() + (eu.vida > 0.6 ? 0.5 : 0) + (G.rep.guilda < -0.15 ? 0.5 : 0) + (G.rep.bandidos >= 0.45 ? 0.5 : 0);
    if (forca > g + 0.9) { e.com = null; e.acampa = null; for (const b of vivos(c)) sai2(b); abreFala(c.mestre.nome, ['Baixa a arma, gente. Nenhum fardo vale um enterro.', 'Leva. Mas a Guilda sabe contar, andarilho.'], () => rende(c)); }
    else { e.com = null; abreFala(c.mestre.nome, [g ? 'Você e mais quem? Escolta!' : 'Só por cima de mim!'], () => assalto(c)); }
  }
  const sai2 = b => { b.irritado = false; };
  function falaVivo() {
    const d = E().destrocos.find(x => x.id === sobrevivente.de); if (!d) return;
    const corpo = eu.corpo, n = sobrevivente.nome, ajuda = (txt, id, linha) => ({ txt, off: id === 'agua' ? !(tem(corpo, 'cantil') && corpo.agua > 0) : !conta(corpo.grade, id), porque: id === 'agua' ? 'Seu cantil está vazio.' : 'Você não tem.', f: () => {
      if (id === 'agua') { corpo.agua--; som.bebe(); } else { tira(corpo.grade, id, 1); som.menu(); }
      d.ajudou++; C.fato('ajudou', { x: 0.6 }); mudaFama('guilda', 0.08); if (d.ajudou === 1) mudaFama('moradores', 0.03);
      abreFala(n, [linha, 'Foram para o lado do acampamento, no oeste. O rastro ainda está fresco.', 'Eu consigo andar agora. Se passar no Posto da Guilda, diz pra Odete que eu tô vivo.'], () => { d.vivo = false; d.salvo = true; });
    } });
    abreFala(n, ['Não... não atira. Eu só carregava.', 'Vieram de trás do morro. Levaram quase tudo.'], () => escolhas(n, [
      ajuda('Dar água do cantil', 'agua', 'Água... Pensei que não ia beber nunca mais.'),
      ajuda('Enfaixar com trapos', 'trapos', 'Aperta. Aperta mais. Assim.'),
      { txt: 'Deixar', f: () => {} },
    ]));
  }
  const fardos = () => conta(eu.corpo.grade, 'fardo');
  // na Odete: devolver o que é da Guilda, e contar do carregador que você ajudou
  const opcoesGuilda = volta => {
    const salvo = E().destrocos.find(d => d.salvo && !d.contou);
    return [
      fardos() > 0 && { txt: fardos() > 1 ? 'Devolver os fardos da Guilda' : 'Devolver o fardo da Guilda', f: () => { const n = fardos(); tira(eu.corpo.grade, 'fardo', n); eu.corpo.cunhas += 14 * n; som.moeda(); mudaFama('guilda', 0.07 * n); abreFala('Odete', ['O selo ainda está inteiro. Achou na estrada, foi?', 'Não vou perguntar mais do que isso. Toma, pelo trabalho.'], volta); } },
      salvo && { txt: 'Falar do carregador ferido', f: () => { salvo.contou = true; mudaFama('guilda', 0.08); eu.corpo.cunhas += 10; som.moeda(); abreFala('Odete', ['Vivo? Você viu ele vivo?', 'A mãe dele vende corda lá na vila. Hoje ela dorme. Toma, e não discute.'], volta); } },
    ];
  };
  function reviraDestroco(d) {
    if (d.f <= 0) { aviso('Só sobrou lona rasgada e tábua quebrada.', 2.5); return; }
    d.f--; som.achou();
    if (guarda(eu.corpo.grade, 'fardo', 1)) C.largaChao('fardo', 1, novoItem('fardo'), eu.x + 30, eu.y + 20);
    aviso('Debaixo da lona, um fardo com o selo da Guilda ainda inteiro.', 3.5);
  }
  // o que se comenta no bar sobre as estradas (entra junto com os boatos)
  function boatoEstrada() {
    const n = E().novas[0];
    if (n && C.agoraMin() - n.t < DIA * 3) return ['A caravana ' + (CARA[n.k].q.ela ? 'da ' : 'do ') + CARA[n.k].q.nome + ' não chegou.', n.para ? 'Já está faltando coisa ' + ({ ferrugem: 'no Posto da Ferrugem', posto: 'no Posto 7', pontofinal: 'aqui na cidade', vila: 'na Vila do Trilho', fendas: 'lá nas Fendas', guilda: 'no Posto da Guilda' })[n.para] + '. O que sobrou, subiu de preço.' : 'Ninguém sabe o que foi.'];
    const c = CARA.find(c => est(c).est !== 'perdida' && est(c).est !== 'parada');
    return c ? [c.q.nome + ' está na estrada. Quando a caravana chega, o preço baixa uns dias. Quem é esperto, espera.'] : ['Estrada quieta. A Guilda anda segurando as caravanas.'];
  }

  // ---------- para o desenho ----------
  function interativos() { return eu.sub ? [] : E().destrocos.filter(d => Math.abs(d.x - eu.x) < 400 && Math.abs(d.y - eu.y) < 300).map(d => ({ x: d.x, y: d.y, usa: 'destroco', alcance: 120, d })); }
  function fogos() { return CARA.map(c => est(c).acampa).filter(Boolean); }
  function luzes(l, esc) {
    for (const a of fogos()) l.push({ x: a.x, y: a.y - 30, r: 520 * (1 + Math.sin(G.t * 11) * 0.04), cor: [255, 140, 50] });
    if (esc > 0.3) for (const c of CARA) if (c.visivel && !est(c).acampa) for (const p of [c.mestre, c.carr[1]]) if (!p.oculto) l.push({ x: p.x + 14, y: p.y - 90, r: 240, cor: [255, 200, 110], chama: true });
    if (esc > 0.3) for (const gd of C.patrulhaF.slice(0, 1).concat(correntes.slice(0, 1))) if (!gd.caido && !gd.oculto) l.push({ x: gd.x + 14, y: gd.y - 90, r: 240, cor: [255, 190, 100], chama: true });
  }
  return { comeca, passo, pula, fala, caiu, agrediu, assalto, ataca, rende, perde, chega, avanca, precoEstrada, falta, barato, opcoesGuilda, reviraDestroco, boatoEstrada, interativos, fogos, luzes, est, proxima, CARA, ladroes, correntes, sobrevivente, vivos, aparece, destroco, ergue, ROTAS, pontoDaRota };
}
