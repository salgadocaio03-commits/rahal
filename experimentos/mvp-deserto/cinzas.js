// Rahal, mini MVP: v59, As Cinzas. O ar que pesa, o Forte que abre (de quatro jeitos), o comboio de ferro, a revista na
// estrada, a Forja dos Trilhos, a Vila Queimada, o Ferro-velho e o fogo que pega na árvore seca.
// Nada disto é tarefa: sem aviso, marca no mapa nem lista. O Senhor da Ferrugem não aparece, e nada aqui explica por quê.
import { LUGARES_NOVOS as N, COMBOIO } from './terras.js?v=92';
import { naRegiao } from './regioes.js?v=92';
import { segundos } from './relogio.js?v=92';

const F = N.forte, FJ = N.forja, VQ = N.queimada, FV = N.ferrovelho;
const PATIO = { x0: F.x - 1690, x1: F.x + 1690, y0: F.y - 2090, y1: F.y };
const soldado = (arma, x, y, papel, nome = 'Soldado do Forte', vida = 1.35) => ({ arma, x, y, nome, grupo: 'quartel', papel, vida, roupa: { tronco: 'placas', cabeca: 'capacete', pernas: 'grevas' } });
export const LUTA_CINZAS = [
  soldado('maca', F.x + 40, F.y - 900, 'patio', 'Tenente Cravo', 2.4),
  soldado('lanca', F.x - 230, F.y - 250, 'patio'), soldado('espada', F.x + 760, F.y - 900, 'patio'), soldado('lanca', F.x - 900, F.y - 1000, 'patio'), soldado('espada', F.x + 260, F.y - 1500, 'patio'),
  soldado('lanca', FJ.x, FJ.y + 400, 'comboio'), soldado('espada', FJ.x + 60, FJ.y + 400, 'comboio'),
  soldado('lanca', F.x, F.y + 700, 'revista', 'Patrulha do Forte'), soldado('espada', F.x + 60, F.y + 700, 'revista', 'Patrulha do Forte'),
];
export const PROSA_CINZAS = {
  quiteria: [
    ['Eu conto tudo. Prego, barra, bota, homem. O que não está no meu livro não existe.'],
    ['Pediram mil lanças para antes do frio. Ninguém disse para quem apontar.'],
    ['Lá no fundo tem uma cadeira. Eu tiro o pó dela todo dia. Nunca tem pó.'],
  ],
  tenaz: [
    ['Cada trilho desses atravessou o Reino inteiro. Agora atravessa gente.'],
    ['Aço é ferro que apanhou na hora certa. Gente também, mas gente racha.'],
    ['Os da corrente devem. Eu também devia. Paguei com vinte anos e um ouvido.'],
  ],
  nilza: [
    ['Cinza é terra que já sofreu. Se você põe água, ela agradece.'],
    ['Queimaram porque ninguém quis dar os sinos para fazer lança. Eu voltei no outro inverno.'],
    ['O milhafre leva brasa no pé. Quando ele rodar baixo, sai de perto da árvore seca.'],
  ],
  fuligem: [
    ['Eu sei andar sem barulho. Quer ver? ...Já fui e voltei.'],
    ['Os homens de capacete têm um cachorro que não late. Ele só olha. Eu odeio ele.'],
    ['No canto direito do muro grande tem uma chapa que balança. Eu passo. Você, só se for de quatro.'],
  ],
  parafuso: [
    ['Esse braço era de um guindaste. A perna, de um fogão. Eu, eu não lembro.'],
    ['Peça não morre. Fica esperando alguém com o mesmo parafuso.'],
    ['Quando a Torre pisca, minhas juntas esquentam. As suas não? Que pena. Ou que sorte.'],
  ],
  devedor: [
    ['Eram doze cunhas. Um remédio. Já trabalhei três anos.'],
    ['De noite o mestre dorme lá dentro e o cachorro dorme de um olho só.'],
    ['Não é cadeia, eles dizem. É conta.'],
  ],
};
// o caminho do comboio, com a distância andada em cada ponto
const VIA = (() => { let s = 0; return COMBOIO.map((p, i) => { if (i) s += Math.hypot(p[0] - COMBOIO[i - 1][0], p[1] - COMBOIO[i - 1][1]); return [p[0], p[1], s]; }); })(), FIM = VIA[VIA.length - 1][2];
const naVia = s => { s = Math.max(0, Math.min(FIM, s)); let i = 1; while (i < VIA.length - 1 && VIA[i][2] < s) i++; const a = VIA[i - 1], b = VIA[i], k = (s - a[2]) / Math.max(1, b[2] - a[2]); return { x: a[0] + (b[0] - a[0]) * k, y: a[1] + (b[1] - a[1]) * k }; };
const SAI = 9 * 60, PASSO = 78, ROMBO = { x: F.x + 3 * 486 + 10, y: F.y };
const PANO = ['lenco', 'capuz', 'turbante', 'capaceteF', 'mascara', 'panoAzul'];

export function criaCinzas(C) {
  const { G, eu, bandidos, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda } = C;
  const nos = bandidos.filter(b => b.grupo === 'quartel'), patio = nos.filter(b => b.papel === 'patio'), cravo = patio[0], escolta = nos.filter(b => b.papel === 'comboio'), duros = nos.filter(b => b.papel === 'revista');
  const Z = () => G.cinz, bolsa = () => eu.corpo.grade, cinzas = () => !eu.sub && naRegiao('cinzas', eu.x, eu.y, 0.97);
  for (const b of nos) b.casa0 = { ...b.casa };

  // ---------- a gente ----------
  const cid = (id, nome, folha, x, y, ex = {}) => { const c = C.cid(id, nome, folha, x, y, { cinzas: true, arte: id, ...ex }); c.casaP = { x, y }; return c; };
  const SALA = C.CASAS.find(c => c.id === 'quartel').sala;
  const quiteria = cid('quiteria', 'Quitéria da Intendência', 'zuleica', SALA[0] + 260, SALA[1] + 100, { ela: true, sub: true, loja: 'quartel', alcance: 150 });
  const tenaz = cid('tenaz', 'Mestre Tenaz', 'andarilho', FJ.x - 480, FJ.y + 330, { loja: 'tenaz', alcance: 130 });
  const nilza = cid('nilza', 'Nilza', 'celeste', VQ.x - 60, VQ.y + 330, { ela: true, loja: 'nilza', alcance: 130 });
  const fuligem = cid('fuligem', 'Fuligem', 'andarilho', VQ.x + 130, VQ.y + 170, { alcance: 110 });
  const parafuso = cid('parafuso', 'Parafuso', 'casco', FV.x + 40, FV.y + 120, { loja: 'parafuso', alcance: 130 });
  const devedores = [[-120, 420], [190, 470], [470, 400]].map(([dx, dy], i) => cid('devedor', 'Devedor', 'andarilho', FJ.x + dx, FJ.y + dy, { n: i, corrente: true, alcance: 115 }));
  const carrega = cid('comboio', 'Carregador do comboio', 'andarilho', FJ.x, FJ.y + 400, { arte: 'carregador', fardo: true, oculto: true, alcance: 115 });
  const cao = C.fera('mastim', FJ.x, FJ.y + 400, { inimigo: false, oculto: true, guia: true }), caoP = C.fera('mastim', F.x + 60, F.y - 380, { inimigo: false, guia: true });
  const povo = [quiteria, tenaz, nilza, fuligem, parafuso, ...devedores, carrega];
  cidadaos.push(...povo); gente.push(...povo, cao, caoP);

  // ---------- estado (vai no save) ----------
  // passe: dia em que entrou trazendo ferro; bravo: até que dia o quartel não perdoa; com: o comboio; falta: até que dia a
  // intendência paga mais; soltos: quem já saiu da corrente e em que dia; revista: último dia em que te pararam
  const nova = () => ({ passe: 0, bravo: 0, com: { dia: 0, s: 0, est: 'espera' }, falta: 0, soltos: {}, revista: 0, rega: 0, agrad: 0 });
  let alarme = null, tMin = 0, rel = 0, tosse = 8, cinza = null; const fogos = [];
  const sai = b => (C.deixaCorpo(b), Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null }));
  const leva = b => { b.leva = b === cravo ? [C.novoItem('fardaF')] : R() < 0.5 ? [C.novoItem(R() < 0.5 ? 'capaceteF' : 'fardaF')] : []; };
  const ergue = (b, x, y, ia) => { C.ergue(b, x, y, ia); b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), b === cravo ? 2 : 1); leva(b); };
  function comeca(d) {
    const n = nova(); G.cinz = d ? { ...n, ...JSON.parse(JSON.stringify(d)) } : n;
    if (!Z().com || typeof Z().com !== 'object') Z().com = n.com;
    alarme = null; fogos.length = 0; tMin = segundos(C.agoraMin()); tosse = 8;
    for (const b of [...escolta, ...duros]) sai(b);
    for (const b of patio) if (!d || !b.caido) ergue(b, b.casa0.x, b.casa0.y);
    carrega.oculto = true; cao.oculto = true;
    devedores.forEach((c, i) => { c.oculto = !!Z().soltos[i]; c.foge = 0; Object.assign(c, c.casaP); });
  }
  const tiraDoDia = b => b.grupo === 'quartel', deles = b => !b.irritado;

  // ---------- quem pode entrar ----------
  const farda = () => { const q = eu.corpo.eq; return !!(q.cabeca && q.cabeca.id === 'capaceteF' && q.tronco && q.tronco.id === 'fardaF'); };
  const traz = () => conta(bolsa(), 'ferro') + conta(bolsa(), 'aco') + conta(bolsa(), 'bronze') >= 1;
  const amigo = () => G.fama('ferrugem') >= 0.45;
  const direito = () => Z().bravo < G.dia && (amigo() || farda() || Z().passe === G.dia && C.hora() < 20.5);
  const noQuartel = () => eu.sub && (C.casaEm(eu.x, eu.y) || {}).id === 'quartel';
  const noPatio = (o = eu) => !o.sub && o.x > PATIO.x0 && o.x < PATIO.x1 && o.y > PATIO.y0 && o.y < PATIO.y1;
  const dentro = () => noPatio() || noQuartel();
  const passa = paraDentro => { som.porta(); C.leva(F.x, F.y + (paraDentro ? -130 : 150)); };
  function portao() {
    if (noPatio()) return passa(false);   // para sair, a tranca é do lado de dentro
    const S = 'Sentinela da Ferrugem', h = C.hora(), dia = h >= 7 && h < 19.5;
    if (Z().bravo >= G.dia) { som.nao(); return abreFala(S, ['Você tem coragem. Ou não tem memória.', 'Some daqui antes que eu chame o tenente.']); }
    if (farda()) return abreFala(S, [dia ? 'Cansado, soldado? Entra. Limpa essa bota.' : 'Isso é hora? Entra logo, o tenente está de mau humor.'], () => passa(true));
    if (amigo()) return abreFala(S, ['É dos nossos. Abre!'], () => passa(true));
    if (G.fama('ferrugem') < -0.5) { som.nao(); return abreFala(S, ['Seu nome está riscado na parede. Vai embora enquanto é só o nome.']); }
    if (!dia) { som.nao(); return abreFala(S, ['De noite o portão não abre para ninguém de fora.']); }
    if (traz()) return abreFala(S, ['O que tem na mochila? ...Isso é ferro.', 'A Intendência fica no galpão do fundo. Vende e sai antes de escurecer.'], () => { Z().passe = G.dia; passa(true); });
    som.nao(); abreFala(S, [['O Forte está fechado. Ordem do comando.', 'Aqui entra ferro, e quem trouxe o ferro. Você trouxe o quê?', 'Mais um passo e o mastim decide por mim.'][G.dia % 3]]);
  }
  function rombo() {
    if (!eu.agachado) { som.passo(false, false); return aviso('Um buraco rente ao chão. Só dá para passar de quatro.', 2.5); }
    const fora = !noPatio(); som.cata(); C.leva(ROMBO.x + 60, ROMBO.y + (fora ? -90 : 110), true); C.barulho(eu.x, eu.y, 160);
  }
  // ---------- o alarme lá dentro ----------
  const dePe = l => l.filter(b => !b.caido && !b.oculto);
  function ve(b) { let v = C.escuro() ? 230 : 480; if (eu.agachado) v *= 0.45; if (eu.correndo) v *= 1.25; if (eu.corpo.lampiaoAceso && C.escuro()) v *= 2; return !b.dorme && dist(b, eu) < v; }
  function irrita(l) { if (l === patio && !caoP.caido && noPatio()) Object.assign(caoP, { inimigo: true, ia: 'luta', raiva: G.t + 30 }); for (const b of dePe(l)) Object.assign(b, { irritado: true, ia: 'luta', viu: 1.4, dorme: false }); som.alerta(); }
  function bateu(b) {
    if (b.papel === 'patio') { alarme = { est: 'briga', t: 0 }; Z().bravo = G.dia + 2; irrita(patio); }
    else if (b.papel === 'comboio') assalto(); else irrita(duros);
    C.mudaFama('ferrugem', -0.15); C.mudaFama('bandidos', 0.03);
  }
  function passoPatio(dt) {
    const g = dePe(patio);
    if (!dentro()) { if (alarme) { if (!caoP.morto) Object.assign(caoP, { inimigo: false, ia: 'volta' }); for (const b of g) Object.assign(b, { irritado: false, ia: 'volta', alvoLuta: null }); alarme = null; } return; }
    if (alarme && alarme.est === 'briga') { if (noPatio() && !eu.caido) for (const b of g) if (b.ia !== 'luta' && ve(b)) irrita([b]); return; }
    if (eu.caido || G.evento || G.fala) return;
    const cheira = farda() && !amigo() && !caoP.caido && !caoP.oculto && noPatio() && dist(caoP, eu) < 105;   // a farda engana o olho, não o nariz
    if (cheira && !alarme) { som.em(caoP.x).late(); balao(caoP, 'Grrrr...', 2, 0); }
    if (direito() && !cheira && !(alarme && alarme.cheiro)) { alarme = null; return; }
    if (!alarme) {
      const b = noPatio() && g.find(ve); if (!b) return;
      alarme = { est: 'aviso', t: 9, cheiro: cheira }; b.dorme = false; som.alerta();
      balao(b, cheira ? 'O cachorro não gostou de você. Qual é o seu nome, soldado?' : C.hora() >= 20.5 || C.hora() < 7 ? 'Ei! Já fechou. Fora daqui!' : 'Quem deixou você entrar? Fora. Agora.', 3.5, 0);
    }
    alarme.t -= dt;
    const b = g.slice().sort((p, q) => dist(p, eu) - dist(q, eu))[0]; if (!b) { alarme = null; return; }
    if (noPatio()) { b.alvo = { x: eu.x + 90, y: eu.y + 20 }; b.espera = 2; b.dorme = false; }
    if (alarme.t < -6 && !g.some(ve)) { alarme = null; return; }   // perderam você de vista
    if (alarme.t <= 0 && g.some(ve)) { alarme.est = 'briga'; Z().bravo = G.dia + 1; C.mudaFama('ferrugem', -0.08); balao(b, 'Peguem!', 2, 0); irrita(patio); }
  }
  function caiu(o, por) { if (o.grupo !== 'quartel') return; if (por && !por.inimigo) C.mudaFama('ferrugem', -0.06); if (o === cravo) { Z().bravo = Math.max(Z().bravo, G.dia + 4); balao(patio.find(b => !b.caido) || cravo, 'O tenente caiu!', 2.5, 0); } if (o.papel === 'comboio' && escolta.every(b => b.caido)) perdeu(); }
  function noChao() {   // te derrubaram: jogam você do lado de fora, sem o ferro e sem a farda
    const estava = noPatio(), q = eu.corpo.eq, l = eu.corpo.grade.l, antes = l.length;
    for (let i = l.length - 1; i >= 0; i--) if (['ferro', 'aco', 'enxofre', 'polvora', 'capaceteF', 'fardaF'].includes(l[i].it.id)) l.splice(i, 1);
    const f = farda(); if (f) { q.cabeca = null; q.tronco = null; }
    for (const b of dePe(nos)) Object.assign(b, { irritado: false, ia: 'volta', alvoLuta: null, vida: 1 });
    if (Z().com.est === 'assalto') Z().com.est = 'anda'; for (const b of duros) sai(b);
    alarme = null; if (estava) Object.assign(eu, { x: F.x - 620, y: F.y + 330 });
    return (estava ? 'Arrastaram você até o portão e fecharam. Você acorda na cinza, do lado de fora' : 'Eles acharam que bastava. Você acorda horas depois, no mesmo lugar') + (antes !== l.length || f ? ', mais leve do que entrou.' : '.');
  }

  // ---------- o comboio de ferro ----------
  const est = () => Z().com;
  function escondeComboio() { for (const b of escolta) if (!b.caido) sai(b); carrega.oculto = true; if (!cao.morto) cao.oculto = true; }
  function assalto() {
    if (est().est !== 'anda') return; est().est = 'assalto'; irrita(escolta); balao(carrega, 'Eu só carrego! Eu só carrego!', 2.5, 0); carrega.foge = 1;
    if (!cao.oculto && !cao.caido) Object.assign(cao, { inimigo: true, ia: 'luta', raiva: G.t + 40 });
  }
  function perdeu() {
    if (est().est === 'perdido') return; est().est = 'perdido'; Z().falta = G.dia + 2; C.mudaFama('ferrugem', -0.1); C.mudaFama('bandidos', 0.05);
    C.largaChao('ferro', 6 + (R() * 3 | 0), null, carrega.x + 14, carrega.y + 12); C.largaChao('aco', 1 + (R() * 2 | 0), null, carrega.x - 24, carrega.y + 18); som.em(carrega.x).cata();
  }
  function passoComboio(dt) {
    const c = est(), t = segundos(C.agoraMin()); let dm = Math.max(0, t - tMin); tMin = t;   // dm: segundos de verdade desde a última conta (dormir pula horas)
    if (c.dia !== G.dia && C.hora() >= SAI / 60 && c.est !== 'assalto') {
      if (c.est === 'anda') Z().falta = 0;
      Object.assign(c, { dia: G.dia, s: Math.max(0, (segundos(G.min) - segundos(SAI)) * PASSO), est: 'anda' }); dm = 0; escondeComboio(); carrega.foge = 0;
      if (cao.morto) Object.assign(cao, { morto: false, caido: false, vida: 1, estado: 'livre', st: {} });
    }
    if (c.est === 'anda') { c.s += dm * PASSO; if (c.s >= FIM) { c.est = 'chegou'; Z().falta = 0; } }
    const p = naVia(c.s), perto = !eu.sub && Math.hypot(p.x - eu.x, p.y - eu.y) < 1900, anda = c.est === 'anda' || c.est === 'assalto';
    if (carrega.oculto && !cao.oculto && !cao.morto && !anda) cao.oculto = true;
    if (!anda) { if (!carrega.oculto && (!C.naTela(carrega) || c.est === 'chegou')) escondeComboio(); if (carrega.oculto) return; }
    else if (!perto) { if (c.est === 'assalto') { c.est = 'anda'; } if (!carrega.oculto) escondeComboio(); return; }
    if (carrega.oculto && anda) {
      Object.assign(carrega, { oculto: false, x: p.x, y: p.y, foge: 0 }); Object.assign(cao, { oculto: false, caido: false, inimigo: false, ia: 'ronda', x: p.x - 60, y: p.y + 60, vida: 1 });
      escolta.forEach((b, i) => ergue(b, naVia(c.s + (i ? -150 : 140)).x, p.y + (i ? 60 : -60)));
    }
    if (c.est === 'anda') {
      escolta.forEach((b, i) => { const q = naVia(c.s + (i ? -150 : 140)); if (!b.caido && b.ia !== 'luta') { b.casa = { x: q.x, y: q.y + (i ? 50 : -50) }; b.alvo = { ...b.casa }; b.espera = 9; b.dorme = false; } });
      if (G.falando(carrega)) c.s -= dm * PASSO;   // para para conversar
      if (!cao.caido) { cao.casa = cao.passeio = { x: p.x - 70, y: p.y + 70 }; cao.espera = 4; cao.ia = dist(cao, cao.casa) > 60 ? 'volta' : 'ronda'; }
    }
    const q = carrega.foge ? { x: carrega.x + (carrega.x - eu.x), y: carrega.y + (carrega.y - eu.y) } : p, dx = q.x - carrega.x, dy = q.y - carrega.y, d = Math.hypot(dx, dy), v = carrega.foge ? (dist(carrega, eu) < 520 ? 150 : 0) : Math.min(120, d * 2);
    if (d > 6 && v > 4) C.anda(carrega, dx / d * v, dy / d * v * (carrega.foge ? 0.78 : 1), dt); else C.anda(carrega, 0, 0, dt);
    C.move(carrega, dt);
    if (c.est === 'anda' && R() < dt * 0.03 && C.naTela(carrega)) balao(carrega, ['Pesa mais que ontem.', 'Falta muito?', 'Um pé. Depois o outro.'][R() * 3 | 0], 2.5);
  }

  // ---------- a revista na estrada ----------
  const proibido = () => conta(bolsa(), 'enxofre') + conta(bolsa(), 'polvora');
  function revista(gd) {
    Z().revista = G.dia; const S = gd.nome, tem = proibido();
    abreFala(S, ['Alto. Revista do Forte.', 'Mochila no chão. Enxofre é do Comando, e pólvora também.'], () => escolhas(S, [
      { txt: 'Abrir a mochila', f: () => {
        const gz = conta(bolsa(), 'gazuas'); if (gz) { tira(bolsa(), 'gazuas', gz); som.nao(); C.mudaFama('ferrugem', -0.08); if (!tem) return abreFala(S, ['Ferrinho torto. Isso abre porta que não é sua.', 'Abria.']); }
        if (!tem) return abreFala(S, ['Nada. Pode seguir. E cobre esse rosto, o ar daqui mata devagar.']);
        for (const id of ['enxofre', 'polvora']) tira(bolsa(), id, conta(bolsa(), id)); som.nao(); C.mudaFama('ferrugem', -0.05); abreFala(S, ['Olha só. Amarelinho.', 'Fica com a gente. Da próxima, fica você também.']); } },
      { txt: 'Dar doze cunhas para não olharem', off: eu.corpo.cunhas < 12, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 12; som.moeda(); balao(gd, 'Não vi ninguém. Você viu?', 3, 0); } },
      { txt: 'Não', f: () => { C.mudaFama('ferrugem', -0.1); balao(gd, 'Então a gente abre com você dentro.', 2.5, 0); C.patrulha().forEach((p, i) => { ergue(duros[i], p.x, p.y, 'luta'); duros[i].irritado = true; p.oculto = true; }); som.alerta(); } },
    ]));
  }
  function passoRevista() {
    const P = C.patrulha();
    if (duros.some(b => !b.oculto)) { if (dePe(duros).every(b => b.ia !== 'luta') && duros.every(b => dist(b, eu) > 1000)) duros.forEach(sai); return; }
    if (Z().revista === G.dia || G.fala || G.evento || eu.caido || C.menuAberto() || amigo() || !(proibido() || C.cheio())) return;
    const gd = P.find(p => !p.oculto && !p.alvoLuta && dist(p, eu) < (eu.agachado && C.escuro() ? 60 : 150)); if (!gd) return;
    if (farda()) { Z().revista = G.dia; balao(gd, 'Firme, soldado.', 2.5, 0); return; }
    revista(gd);
  }

  // ---------- o ar pesado ----------
  const coberto = () => C.maquina() || !!(eu.corpo.eq.cabeca && PANO.includes(eu.corpo.eq.cabeca.id));
  const folego = () => (cinzas() && !C.pastilha() ? (eu.corpo.eq.cabeca && eu.corpo.eq.cabeca.id === 'mascara' ? 1 : coberto() ? 0.92 : 0.5) : 1);
  function passoAr(dt) {
    if (!cinzas() || eu.caido || G.evento) return;
    if (!coberto() && !C.pastilha() && (tosse -= dt * (eu.correndo ? 2 : 1)) < 0) { tosse = entre(16, 28); som.tosse(); balao(eu, 'Cof, cof...', 1.6, 0); eu.fol = Math.max(0, eu.fol - 0.15); C.barulho(eu.x, eu.y, eu.agachado ? 260 : 340); if (!G.avisou.cinza) { G.avisou.cinza = 1; C.sinal('cinza', 'A cinza entra no peito. Um pano no rosto ajudaria.'); } }
  }

  // ---------- o fogo ----------
  const arvores = C.pecas.filter(c => c.nome === 'arvore_queimada');
  function acende(a) { if (!a || fogos.length > 7 || fogos.some(f => f.a === a) || (a.queimouDia || 0) === G.dia) return false; a.queimouDia = G.dia; fogos.push({ a, x: a.x, y: a.y + 4, t: 0, dur: entre(38, 60) }); return true; }
  function passoFogo(dt) {
    if (cinzas() && fogos.length < 2 && R() < dt * 0.05) {   // o milhafre leva a brasa: onde ele voa baixo, a árvore pega
      const m = C.feras.find(f => f.fera === 'milhafre' && !f.caido && !f.oculto && f.ia === 'voa' && dist(f, eu) < 1300), a = m && arvores.find(c => Math.hypot(c.x - m.x, c.y - m.y) < 420);
      if (a && acende(a)) som.em(a.x).chia();
    }
    for (let i = fogos.length - 1; i >= 0; i--) {
      const f = fogos[i]; f.t += dt; if (f.t > f.dur || Math.hypot(f.x - eu.x, f.y - eu.y) > 2600) { fogos.splice(i, 1); continue; }
      const forte = Math.min(1, f.t / 4, (f.dur - f.t) / 6);
      if (R() < dt * 0.03 * forte) acende(arvores.find(c => c !== f.a && Math.hypot(c.x - f.x, c.y - f.y) < 420 && !fogos.some(o => o.a === c)));
      if (R() < dt * 14 * forte && C.naTela(f)) G.poeira.push({ x: f.x + entre(-26, 26), y: f.y - entre(10, 90), vx: entre(4, 26), vy: entre(-70, -30), t: 0, v: entre(0.6, 1.4), tam: 2 + (R() * 2 | 0), c: R() < 0.4 ? [255, 190, 80] : R() < 0.6 ? [226, 104, 40] : [70, 62, 60] });
      for (const o of C.lutadores()) if (!o.caido && !o.oculto && !o.sub && Math.hypot(o.x - f.x, (o.y - f.y) * 1.5) < 44) { o.st = o.st || {}; if (!(o.st.fogo > 0)) o.st.fogo = 1.6; }
      for (const o of C.feras) if (o.inimigo && !o.caido && !o.oculto && o.ia !== 'voa' && o.ia !== 'foge' && dist(o, f) < 300) Object.assign(o, { ia: 'volta', alvoLuta: null });   // bicho nenhum gosta de fogo
    }
  }
  const luzes = l => { for (const f of fogos) l.push({ x: f.x, y: f.y - 40, r: 330 * Math.min(1, f.t / 3, (f.dur - f.t) / 5 + 0.1) * (1 + Math.sin(G.t * 12 + f.x) * 0.05), cor: [255, 130, 50] }); };
  // o que cai do céu: flocos de cinza, e o longe um pouco apagado
  function desenha(g, ox, oy, W, H) {
    for (const f of fogos) { const n = f.t < 3 ? 1 : f.dur - f.t < 8 ? 2 : 4; for (let i = 0; i < n; i++) C.fogo({ x: f.x + [0, -13, 11, -5][i], y: f.y - [0, 26, 58, 92][i] }); }   // sobe pelo tronco
    if (!cinzas()) return;
    if (!cinza) cinza = Array.from({ length: 70 }, () => ({ x: R() * 2400, y: R() * 1400, v: entre(16, 42), f: R() * 6, t: 1 + (R() * 2 | 0) }));
    g.globalAlpha = 0.1; g.fillStyle = '#9a908a'; g.fillRect(Math.floor(ox), Math.floor(oy), W + 2, H + 2);
    for (let i = 0; i < 2; i++) { g.fillStyle = i ? '#e2dad2' : '#4e4644'; g.globalAlpha = i ? 0.6 : 0.5; for (let k = i; k < cinza.length; k += 2) { const p = cinza[k], x = (((p.x + G.t * 14 + Math.sin(G.t * 0.8 + p.f) * 22 - ox) % 2400) + 2400) % 2400, y = (((p.y + G.t * p.v - oy) % 1400) + 1400) % 1400; if (x < W && y < H) g.fillRect(Math.round(ox + x), Math.round(oy + y), p.t, p.t); } }
    g.globalAlpha = 1;
  }

  // ---------- conversas ----------
  const tchau = { txt: 'Até mais', f: () => {} };
  function soltaQuieto(c) {   // v66: com a gazua, o cachorro nem levanta a orelha
    C.gazua(c, () => { const i = devedores.indexOf(c); Z().soltos[i] = G.dia; c.foge = 1; C.fato('soltou', { x: 0.6 }); C.mudaFama('moradores', 0.05); som.em(c.x).cata(); balao(c, ['Doze cunhas...', 'Eu não vou esquecer a sua cara.', 'Para que lado fica o sul?'][i], 3, 0); });
  }
  function solta(c) {   // a picareta na corrente: demora, faz barulho, e o cachorro dorme de um olho só
    C.quebra(c, 5, () => {
      const i = devedores.indexOf(c); Z().soltos[i] = G.dia; c.foge = 1; C.fato('soltou', { x: 0.6 }); C.mudaFama('moradores', 0.05); som.em(c.x).cata(); const m = C.feras.find(f => f.fera === 'mastim' && !f.guia && !f.caido && !f.oculto && dist(f, c) < 1300);
      if (m && R() < (eu.agachado ? 0.3 : 0.7)) { som.em(m.x).late(); Object.assign(m, { ia: 'luta', raiva: G.t + 25 }); }   // o cachorro dorme de um olho só
      balao(c, ['Doze cunhas...', 'Eu não vou esquecer a sua cara.', 'Para que lado fica o sul?'][i], 3, 0);
    }); eu.acao.gesto = 'pica';
  }
  function fala(c) {
    const corpo = eu.corpo, n = G.conversa[c.id] || 0, volta = () => fala(c), prosa = { txt: 'Conversar', f: () => C.prosa(c.id, c.nome, volta) }, loja = { txt: 'Negociar', f: () => C.abreLoja(c.loja) };
    if (c === carrega) return abreFala('Carregador do comboio', [['Da Forja ao Forte. Todo dia, na mesma hora. O ferro não anda sozinho.'], ['Pode andar junto. Bandido conta cabeça antes de contar ferro.'], ['Ontem o cachorro parou e ficou olhando o nada. A gente também parou. Vai saber.']][G.dia % 3]);
    if (c === quiteria) {
      if (!direito()) { alarme = alarme || { est: 'aviso', t: 6 }; som.alerta(); return abreFala(c.nome, ['Você não está no meu livro.', 'Eu vou contar até dez, e depois vou gritar.']); }
      return abreFala(c.nome, n ? [Z().falta >= G.dia ? 'O comboio não chegou. Se você tem ferro, hoje eu pago bem.' : 'Bota na balança. Eu conto.'] : ['Quitéria. Intendência. Ferro entra por aqui, cunha sai por aqui.', 'Não encosta em nada que não seja seu.'], () => escolhas(c.nome, [loja,
        { txt: C.cama() ? 'Dormir no seu beliche' : 'Dormir num beliche (três cunhas)', off: !C.cama() && corpo.cunhas < 3, porque: 'Faltam cunhas.', f: () => { if (eu.need.sono < 0.3) return aviso('Você não está com sono.', 2); if (!C.cama()) { corpo.cunhas -= 3; som.moeda(); } C.dormir(true); } }, prosa, tchau]));
    }
    if (c === tenaz) {
      const f = conta(bolsa(), 'ferro'), a = conta(bolsa(), 'aco'), it = corpo.eq.arma1, pode = it && C.podeRefinar(it), na = it && it.rar ? 4 : 2, nc = it && it.rar ? 75 : 30, sumiu = Object.values(Z().soltos).some(d => G.dia - d < 5) && Z().agrad !== 1;
      const lin = farda() ? ['A cota sai amanhã. Diz ao Cravo que ferro não tem pressa.'] : sumiu ? ['Perdi gente esta semana. Corrente cortada, das boas.', 'Quem fez isso sabe usar uma picareta. Eu, eu não vi nada. Estava dormindo. Muito.'] : n ? ['Fala alto. Esse ouvido já era.'] : ['Tenaz. Trilho entra, espada sai.', 'Traz ferro que eu te faço aço.'];
      if (sumiu) Z().agrad = 1;
      return abreFala(c.nome, C.tempera.repara('tenaz') || lin, () => escolhas(c.nome, [loja, C.tempera.opcao('tenaz', c.nome, volta),
        { txt: 'Fazer aço (três minérios de ferro e cinco cunhas)', off: f < 3 || corpo.cunhas < 5, porque: f < 3 ? 'Falta ferro.' : 'Faltam cunhas.', f: () => { tira(bolsa(), 'ferro', 3); corpo.cunhas -= 5; som.forja(); if (guarda(bolsa(), 'aco', 1)) C.largaChao('aco', 1); abreFala(c.nome, ['Ouviu o estalo? Agora não é mais pedra.'], volta); } },
        pode && { txt: 'Bater a arma da mão com aço (' + (na === 2 ? 'dois' : 'quatro') + ' aços e ' + C.extenso(nc) + ' cunhas)', off: a < na || corpo.cunhas < nc, porque: a < na ? 'Falta aço.' : 'Faltam cunhas.', f: () => { tira(bolsa(), 'aco', na); corpo.cunhas -= nc; C.refina(it); abreFala(c.nome, ['Isso já segurou um trem inteiro.', 'Agora segura você.'], volta); } }, ...G.membro.opcoes(c, 'tenaz', volta), prosa, tchau].filter(Boolean)));
    }
    if ((c === nilza || c === fuligem) && farda()) return abreFala(c.nome, [c === nilza ? 'Não tem mais nada para levar. Vocês já levaram.' : '...']);
    if (c === nilza) return abreFala(c.nome, Object.keys(Z().soltos).length && !G.conversa.nilzaS ? (G.conversa.nilzaS = 1, ['Passou um homem por aqui de madrugada, com marca de corrente no pé. Comeu, chorou e seguiu.', 'Disse que foi você. Leva um remédio, não discute.']) : n ? [['O broto de ontem aguentou.'], ['Cuidado onde pisa. Tudo aqui é pequeno.']][G.dia % 2] : ['Você não é deles. Então senta.', 'Nilza. Isto era a rua da igreja. Agora é couve.'], () => {
      if (G.conversa.nilzaS === 1) { G.conversa.nilzaS = 2; if (guarda(bolsa(), 'remedio', 1)) C.largaChao('remedio', 1); som.achou(); }
      escolhas(c.nome, [loja,
        Z().rega !== G.dia && { txt: 'Regar o canteiro com um gole do cantil', off: !(corpo.agua > 0), porque: 'O cantil está vazio.', f: () => { corpo.agua--; Z().rega = G.dia; som.bebe(); C.mudaFama('moradores', 0.03); { const s = guarda(bolsa(), 'tamaras', 2); if (s) C.largaChao('tamaras', s); }; abreFala(c.nome, ['Água do seu cantil, aqui, no meio disso.', 'Leva estas. Não são daqui, mas foram bem guardadas.'], volta); } }, prosa, tchau].filter(Boolean));
    });
    if (c === fuligem) return C.prosa(c.id, c.nome, () => { if ((G.conversa.fuligem || 0) >= 3 && !G.conversa.rombo) { G.conversa.rombo = 1; C.descobre(ROMBO.x, ROMBO.y); } });
    if (c === parafuso) return abreFala(c.nome, n ? ['Clac. Você voltou. Clac.'] : [C.maquina() ? 'Clac. Irmão de parafuso! Que série? ...Também não lembra. Bom.' : 'Clac. Carne. Tudo bem, eu atendo carne.', 'Parafuso. Compro peça, vendo peça, uso peça.'], () => escolhas(c.nome, [loja, prosa, tchau]));
    if (c.corrente) { const noite = C.hora() >= 21 || C.hora() < 5; return abreFala(c.nome, noite ? ['Psiu. O cachorro.'] : ['Não posso parar. Fala baixo e finge que está comprando.'], () => escolhas(c.nome, [
      noite && { txt: 'Quebrar a corrente com a picareta', off: !C.tem(corpo, 'picareta'), porque: 'Precisa de uma picareta.', f: () => solta(c) }, noite && conta(bolsa(), 'gazuas') > 0 && { txt: 'Abrir a corrente com a gazua', f: () => soltaQuieto(c) }, prosa, tchau].filter(Boolean))); }
    C.prosa(c.id, c.nome, volta);
  }
  function cadeira() { som.passo(false, false); aviso(['O ferro está quente, como se alguém tivesse acabado de levantar.', 'Ninguém. No assento, a cinza nem pousa.', 'Você ouve um passo atrás. Não tem ninguém atrás.'][G.dia % 3], 3.5); }

  // ---------- dia e passo ----------
  function dia() {
    if (!noPatio() && Math.hypot(F.x - eu.x, F.y - eu.y) > 2300) for (const b of patio) if ((b.caido || b.oculto) && (b !== cravo || Z().bravo < G.dia)) ergue(b, b.casa0.x, b.casa0.y); else if (!b.caido) b.vida = 1;
    if (est().est === 'anda' && est().dia < G.dia) { est().est = 'chegou'; Z().falta = 0; } if (est().est === 'assalto') est().est = 'anda';
    for (const [i, d] of Object.entries(Z().soltos)) if (G.dia - d >= 14 && dist(eu, FJ) > 2300) { delete Z().soltos[i]; Z().agrad = 0; Object.assign(devedores[i], { ...devedores[i].casaP, oculto: false, foge: 0 }); }   // a conta de alguém sempre vence
    if (caoP.morto && dist(eu, F) > 2300) Object.assign(caoP, { morto: false, caido: false, oculto: false, vida: 1, estado: 'livre', st: {}, ...caoP.casa });
  }
  function passo(dt) {
    passoComboio(dt); passoPatio(dt); if (duros.some(b => !b.oculto)) for (const p of C.patrulha()) p.oculto = true;   // enquanto brigam, são eles
    passoAr(dt); passoFogo(dt);
    if ((rel -= dt) < 0) {
      rel = 0.4; passoRevista(); const h = C.hora(), dorme = h < 6 || h >= 21, longe = c => dist(c, eu) > 1100 || !C.naTela(c);
      if (tenaz.oculto !== dorme && longe(tenaz)) tenaz.oculto = dorme;
      for (const c of [nilza, fuligem]) { const some = farda() || c === fuligem && dorme; if (c.oculto !== some && !C.naTela(c)) c.oculto = some; }   // de farda, ninguém aparece
    }
    for (const c of devedores) if (c.foge && !c.oculto) { C.anda(c, 40, 118, dt); C.move(c, dt); if (!C.naTela(c) || dist(c, eu) > 1300) { c.oculto = true; c.foge = 0; } }
  }
  function boato() {
    if (est().est === 'perdido' && G.dia - est().dia < 3) return ['Alguém parou o comboio de ferro da Ferrugem. No meio da estrada, de dia.', 'A Intendência está pagando o dobro por qualquer prego.'];
    return R() < 0.5 ? null : [['Lá nas Cinzas, quem anda de rosto descoberto tosse até dormindo.', 'Pano no rosto. Qualquer pano.'], ['O Forte da Ferrugem não abre para gente. Abre para ferro.'], ['Tem gente acorrentada fazendo espada na Forja dos Trilhos. De noite, só o cachorro toma conta.']][R() * 3 | 0];
  }
  return { comeca, passo, dia, caiu, bateu, deles, tira: tiraDoDia, portao, rombo, cadeira, fala, folego, coberto, farda, direito, luzes, desenha, boato, noChao, acende, arvores, fogos, nos, patio, escolta, duros, devedores, carrega, cao, caoP, povo, ROMBO, naVia, FIM,
    noPatio, alarme: () => alarme, falta: () => Z().falta >= G.dia };
}
