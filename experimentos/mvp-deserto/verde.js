// Rahal, mini MVP: v62, O Verde. O avesso do deserto: água sobra, sombra sobra, e o que mata é o que você não vê.
// O mato alto esconde, chove, a água parada dá febre, há gente no alto da Trepadeira e um bando derrubando as árvores.
// Nada disto é tarefa: sem aviso, marca no mapa nem lista. De onde vem a água daqui, cada um conta de um jeito.
import { LUGARES_NOVOS as N, LAGO, SERRARIA, TROCA } from './terras.js?v=83';
import { naRegiao, REG } from './regioes.js?v=83';
import { soma, segundos } from './relogio.js?v=83';

const T = N.trepadeira, CID = N.engolida, S = SERRARIA;
const serrador = (nome, arma, x, y, vida = 1.25) => ({ arma, x, y, nome, grupo: 'serra', papel: 'serrador', vida, roupa: { tronco: 'colete', pernas: 'calcaAzul', pes: 'botas' } });
export const LUTA_VERDE = [
  serrador('Dona Serra', 'maca', S.x + 60, S.y + 190, 2.4),
  serrador('Machadeiro', 'maca', S.x - 330, S.y + 90), serrador('Toreiro', 'sabre', S.x + 390, S.y + 130), serrador('Machadeiro', 'espada', S.x - 120, S.y + 420), serrador('Toreiro', 'lanca', S.x + 250, S.y - 170),
];
export const PROSA_VERDE = {
  seiva: [
    ['Nós não subimos para nos esconder. Subimos para escutar melhor.'],
    ['Esta árvore cresceu em volta de uma torre. Ou a torre foi feita para ela subir. Lá no meio ainda tem um elevador. Parado, com alguém dentro.'],
    ['A água? As raízes sabem. Eu perguntei. Elas ainda estão pensando na resposta.'],
    ['Quem corta uma árvore leva uma tábua. Quem planta não leva nada. Por isso há mais tábuas que árvores no mundo.'],
  ],
  cipo: [
    ['Ouvi você chegar ontem. Você ainda não tinha decidido vir.'],
    ['Dois assobios: gente. Um: bicho. Nenhum: corre.'],
    ['Eu nasci no sal. Lá todo mundo vê todo mundo. Aqui eu durmo.'],
  ],
  tari: [
    ['A onça não ataca quem ela não vê. O problema é que ela vê.'],
    ['O espinho faz dormir. Uma hora para gente grande, duas para gente teimosa.'],
    ['Os da serra armam laço e esquecem. O bicho não esquece.'],
  ],
  broto: [
    ['Essa máscara é de assustar serrador. Funcionou uma vez. Ele riu e depois torceu o pé.'],
    ['Eu sei descer sem a escada. Mas a Seiva não sabe que eu sei.'],
    ['Lá na cidade tem um homem de lata que me chamou de "senhor". Eu voltei três vezes.'],
  ],
  remanso: [
    ['Cinquenta anos de lago. Nunca achei o fundo. Uma vez ele me achou.'],
    ['A água entra por baixo. Fria, de madrugada. Eu ponho o pé e sinto. De onde? Peixe não conta.'],
    ['Lança é melhor que anzol. O anzol engana o peixe. A lança é honesta.'],
    ['Água corrente, bebe. Água verde, parada, com mosquito em cima? Essa bebe você.'],
  ],
  zelador: [
    ['O café é das sete às dez. Não há café. Mas o horário se mantém.'],
    ['O hóspede do doze saiu para ver a chuva. Isso foi há cento e quarenta anos. Guardei o jantar.'],
    ['As plantas entraram sem fazer registro. Ocuparam o segundo andar. São silenciosas.'],
  ],
  serra: [
    ['Eu vendo cadeira, mesa, porta e caixão. Todo mundo acaba comprando de mim.'],
    ['Dizem que tem gente nas árvores. Eu digo: então que desçam e conversem. Eu pago por tora.'],
    ['Lá fora queimam esterco para cozinhar. Aqui tem lenha para mil anos. Quem é o ruim da história?'],
  ],
};
// as cartas que a farmácia nunca entregou: cada uma jura uma coisa (e nenhuma fecha com a outra)
const CARTAS = [
  ['"Mãe, aqui choveu quarenta dias. Dizem que é o fim do mundo. Achei bonito."'],
  ['"Prezado senhor: a prefeitura informa que não há mato nas ruas. O que o senhor vê da janela é um jardim."'],
  ['"Irmão, venha. O deserto avançou aí, mas a nossa rua continua molhada. Ninguém sabe por quê. Não conte a ninguém."'],
  ['"Doutor, o remédio fez efeito. A febre passou. Mas agora eu escuto a parede."'],
  ['"Filha, eles foram embora de noite, todos do prédio, sem as malas. Eu fiquei por causa do gato."'],
  ['"A quem ler: nós não fugimos. Nós subimos."'],
  ['O selo é da Arca, e está rompido.', '"Mãe, aqui tem água no chão. NO CHÃO. É a quinta carta. Alguém está lendo antes da senhora."'],
];
const PAREDE = ['Riscos na parede, de cinco em cinco. Passam de quatrocentos.', 'Embaixo, com outra letra: "A água não desceu. Fomos nós que afundamos."', 'E mais embaixo, pequeno, de criança: "a árvore mexe".'];
// o que a gente da árvore aceita na pedra e o quanto aquilo vale para eles; e o que deixam em troca
const VALE = { sal: 0.1, faca: 0.13, tala: 0.07, trapos: 0.04, pao: 0.05, oleo: 0.05, cobre: 0.06, lampiao: 0.1, moringa: 0.05, tamaras: 0.06, peixeAssado: 0.05, picareta: 0.05, salRosa: 0.16 };
const PANO = ['lenco', 'capuz', 'turbante', 'capaceteF', 'veuB', 'mascara', 'panoAzul'];

export function criaVerde(C) {
  const { G, eu, bandidos, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda, feras } = C;
  const nos = bandidos.filter(b => b.grupo === 'serra'), dona = nos[0];
  const Z = () => G.verde, bolsa = () => eu.corpo.grade, veste = s => (eu.corpo.eq[s] || {}).id;
  for (const b of nos) b.casa0 = { ...b.casa };
  const sala = id => C.CASAS.find(c => c.id === id).sala, COPA = sala('copa'), HOTEL = sala('hotel'), FARM = sala('farmacia'), BOMBA = sala('bomba');
  const verde = (o = eu, k = 0.97) => !o.sub && naRegiao('verde', o.x, o.y, k), naT = (o = eu) => Math.hypot(o.x - T.x, o.y - T.y), casa = () => (eu.sub ? (C.casaEm(eu.x, eu.y) || {}).id : null);
  const poe = (id, n = 1) => { if (guarda(bolsa(), id, n)) C.largaChao(id, n); };

  // ---------- a gente ----------
  const cid = (id, nome, folha, x, y, ex = {}) => { const c = C.cid(id, nome, folha, x, y, { verde: true, arte: id, ...ex }); c.casaP = { x, y }; return c; };
  const seiva = cid('seiva', 'Dona Seiva', 'celeste', COPA[0] + COPA[2] / 2, COPA[1] + 130, { ela: true, sub: true, loja: 'seiva', alcance: 140 });
  const tari = cid('tari', 'Tari', 'zuleica', COPA[0] + 170, COPA[1] + 280, { ela: true, sub: true }), broto = cid('broto', 'Broto', 'andarilho', COPA[0] + COPA[2] - 190, COPA[1] + 290, { sub: true });
  const cipo = cid('cipo', 'Cipó', 'escamado', T.x + 290, T.y + 130, { oculto: true });
  const remanso = cid('remanso', 'Seu Remanso', 'andarilho', LAGO.x + 330, LAGO.y + LAGO.ry + 90, { loja: 'remanso', alcance: 125 });
  const zelador = cid('zelador', 'Porteiro', 'casco', HOTEL[0] + HOTEL[2] / 2, HOTEL[1] + 100, { sub: true, alcance: 150 });
  const povo = [seiva, tari, broto, cipo, remanso, zelador]; cidadaos.push(...povo); gente.push(...povo);
  const pecas = C.pecas, acha = n => pecas.find(c => c.nome === n), escada = acha('escada_corda'), matos = pecas.filter(c => ['mato_alto', 'capim_alto'].includes(c.nome));
  // os bichos presos nos laços da Dona Serra: capivaras de verdade, que não saem do lugar até alguém soltar
  const lacos = pecas.filter(c => c.nome === 'laco').map((c, i) => { const f = C.fera('capivara', c.x + 22, c.y - 8, { presa: true, laco: i }); f.casa0 = { x: f.x, y: f.y }; return { c, f }; });
  const oncas = feras.filter(f => f.fera === 'onca');

  // ---------- estado (vai no save) ----------
  // conf: o quanto os da Folha confiam (-1 a 1, nunca aparece); febre: até quando dura (minuto do mundo); troca: o que foi
  // deixado na pedra; serra: dia em que o bando acabou; solto: os laços abertos e o dia em que armam de novo
  const nova = () => ({ conf: 0, febre: 0, chuva: null, troca: null, serra: 0, solto: {}, pesca: { dia: 0, n: 0 }, cartas: 0, frascos: 0, quarto: 0, bomba: 0, bau: 0, manto: 0, subiu: 0, caiu: 0 });
  let forca = 0, somT = 0, tosseT = 20, assobioT = 12, alvoT = 0, escondido = false, aviT = 0;
  const gotas = Array.from({ length: 190 }, () => ({ x: R() * 2400, y: R() * 1400, v: entre(900, 1350), c: entre(16, 34) }));
  const sai = b => (C.deixaCorpo(b), Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null }));
  const ergue = b => { C.ergue(b, b.casa0.x, b.casa0.y); b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), b === dona ? 2 : 1); b.leva = b === dona ? [C.novoItem('madeira', 3)] : R() < 0.5 ? [C.novoItem('madeira', 1)] : []; b.irritado = false; };
  const perdidos = () => Z().serra > 0;
  function comeca(d) {
    const n = nova(); G.verde = d ? { ...n, ...JSON.parse(JSON.stringify(d)) } : n; const z = Z();
    for (const [k, v] of Object.entries(n)) if (v !== null && typeof z[k] !== typeof v) z[k] = v;
    if (!z.solto) z.solto = {}; if (!z.pesca) z.pesca = n.pesca; if (z.chuva && typeof z.chuva !== 'object') z.chuva = null; if (z.troca && typeof z.troca !== 'object') z.troca = null;
    forca = 0; alvoT = 0; escondido = false;
    for (const b of nos) if (perdidos()) sai(b); else if (!d || !b.caido) ergue(b);
    for (const c of povo) Object.assign(c, c.casaP, { caido: false, alvo: null, espera: 1 });
    lacos.forEach(({ f }, i) => { Object.assign(f, f.casa0, { casa: { ...f.casa0 }, caido: false, morto: false, presa: !z.solto[i], oculto: !!z.solto[i], vida: 1, ia: 'anda' }); });
    for (const f of oncas) { const m = matos.filter(c => c.nome === 'mato_alto').sort((a, b) => Math.hypot(a.x - f.casa.x, a.y - f.casa.y) - Math.hypot(b.x - f.casa.x, b.y - f.casa.y))[0]; if (m) { f.casa = { x: m.x, y: m.y - 6 }; if (!f.morto) { f.x = m.x; f.y = m.y - 6; } } }
    mostra();
  }
  const amigo = () => Z().conf >= 0.35;
  function mostra() { if (escada) escada.oculto = !amigo(); cipo.oculto = Z().conf < 0.15 || C.hora() >= 22 || C.hora() < 5; }
  function confia(v) { Z().conf = Math.max(-1, Math.min(1, Z().conf + v)); }
  const tiraDoDia = b => b.grupo === 'serra', deles = b => !b.irritado;

  // ---------- o mato alto esconde ----------
  const perto = (o, quais, x = 150, y = 46) => C.coisas().some(c => quais.includes(c.nome) && Math.abs(c.x - o.x) < (c.nome === 'mato_alto' ? x : 62) && o.y < c.y + 6 && o.y > c.y - (c.nome === 'mato_alto' ? y * 2 : 46));
  const noMato = o => verde(o) && perto(o, ['mato_alto', 'capim_alto'].concat(o === eu && veste('tronco') === 'mantoF' ? ['moita', 'arvore', 'arvore2'] : []));
  let matoT = 0, matoV = false;
  function passoMato(dt) {
    if ((matoT -= dt) < 0) { matoT = 0.2; matoV = (eu.agachado || C.guiaDoMato() && !eu.correndo) && !eu.caido && noMato(eu); }
    const brigam = matoV && [...bandidos, ...feras].some(b => !b.caido && !b.oculto && b.ia === 'luta' && b.inimigo !== false && dist(b, eu) < 520);
    const agora = matoV && !brigam && !eu.corpo.lampiaoAceso;
    if (agora) { eu.furtivo = Math.max(eu.furtivo || 0, 0.35); eu.furtivoEm = { x: eu.x, y: eu.y }; }
    if (agora && !escondido) { som.passo(false, 'mato'); C.sinal('mato', 'O capim fecha por cima. Daqui você vê, e ninguém vê você.'); }
    escondido = agora;
  }
  const some = f => f.fera === 'onca' && f.ia !== 'luta' && !f.caido && !f.morto && dist(f, eu) > 120 && noMato(f);   // da onça no capim, só o olho

  // ---------- a chuva: só aqui ----------
  const quanto = () => { const c = Z().chuva; if (!c || c.dia !== G.dia) return 0; const k = (G.min - c.em) / c.dur; return k <= 0 || k >= 1 ? 0 : Math.min(1, k / 0.15, (1 - k) / 0.15); };
  const beira = () => { const r = REG.verde, d = Math.hypot((eu.x - r.x) / r.rx, (eu.y - r.y) / r.ry); return eu.sub && !['copa', 'farmacia', 'hotel', 'bomba'].includes(casa()) ? 0 : eu.sub ? 1 : Math.max(0, Math.min(1, (1.04 - d) * 9)); };
  const chove = () => (eu.sub ? 0 : forca);
  function passoChuva(dt) {
    forca = quanto() * beira(); if (forca < 0.03) return;
    if ((somT -= dt) < 0) { somT = 0.45; som.chuva(eu.sub ? forca * 0.3 : forca); }
    if (eu.sub) return;
    for (const p of G.pegadas) p.t += dt * 7 * forca; C.apagaRastros(dt * forca * 0.03);
    for (const a of gotas) { a.y += a.v * dt; a.x -= a.v * 0.13 * dt; if (a.y > 1400) { a.y -= 1400; a.x = R() * 2400; } if (a.x < 0) a.x += 2400; }
    if (forca > 0.3 && !C.abrigado()) {
      if (C.maquina()) { C.sinal('ferrugemChuva', 'A água entra nas juntas. Amanhã isso é ferrugem. Procure um teto.'); if (eu.vida > 0.55) eu.vida -= dt * 0.0035 * forca; eu.ferida.pernas = Math.min(0.3, Math.max(eu.ferida.pernas, Math.min(0.3, eu.ferida.pernas + dt * 0.0025 * forca))); }
      else { C.sinal('chuva', 'Água. Caindo do céu. Você abre a boca e fica assim um tempo.'); eu.need.sede = Math.max(0.05, eu.need.sede - dt * 0.004 * forca); C.refresca(); }
    }
  }

  // ---------- a febre-verde ----------
  const agora = () => C.agoraMin(), febril = () => !C.maquina() && Z().febre > agora();
  const FEBRE = 300;   // cinco minutos de verdade (eram três dias do mundo: mais de uma hora e meia com a tela verde)
  const falta1 = () => segundos(Z().febre) - segundos(agora());   // quantos segundos faltam
  function pega(chance, txt) { if (C.maquina() || febril() || C.untado() || R() > chance) return false; Z().febre = soma(agora(), FEBRE); tosseT = 6; setTimeout(() => { if (febril()) aviso(txt, 4); }, 2600); C.lembra('Peguei a febre-verde. O mundo ficou da cor do mato.'); return true; }
  function cura() { if (!febril()) return false; Z().febre = 0; return true; }
  function passoFebre(dt) {
    if (!febril()) { if (Z().febre) { Z().febre = 0; aviso('Você acorda para o mundo: a febre foi embora.', 3); } return; }
    if (falta1() > FEBRE + 2) Z().febre = soma(agora(), FEBRE);   // save de antes, com a febre comprida
    eu.fol = Math.min(eu.fol, 0.62);
    if ((tosseT -= dt) < 0 && !G.fala && !G.menu && !G.evento) { tosseT = entre(22, 48); som.tosse(); balao(eu, ['Cof... cof', 'Que frio...', 'Cof.'][R() * 3 | 0], 1.8, 0); C.barulho(eu.x, eu.y, 260); }
  }
  function bebePoca() {
    if (Z().bomba) return C.bebe('A bomba puxou a água velha. Esta corre, limpa, com gosto de folha.');
    C.bebe('Água morna, verde, com gosto de folha velha.'); if (!C.maquina()) setTimeout(() => pega(0.6, 'Um frio sobe pelas costas, no meio do calor. Aquela água estava parada demais.'), 1800);
  }
  function dormiu(seguro) { if (seguro || !verde() || PANO.includes(veste('cabeca'))) return; pega(0.5, 'Você acorda tremendo, com o rosto todo picado. Um pano na cara teria ajudado.'); }

  // ---------- os da Folha reparam em tudo ----------
  function cortou(c) { if (naRegiao('verde', c.x, c.y, 1)) { const d = naT(c); confia(d < 2600 ? -0.05 : -0.015); if (d < 2600) assobia(); } }
  function matou(f, por) { if (!verde(f, 1) || !(por === eu || por && (por.amigo || por.contratado || por.dono))) return; confia({ capivara: -0.1, onca: -0.16, casuar: -0.05 }[f.fera] || 0); }
  function assobia() { som.assobio(); assobioT = entre(16, 40); }
  function caiu(o, por) {
    if (o.grupo === 'serra') { if (nos.every(b => b.caido)) fimDaSerra(); return; }
    if (o !== eu && !o.fera && naT(o) < 1300 && por === eu) confia(-0.08);
  }
  function fimDaSerra() {
    if (perdidos()) return; Z().serra = G.dia; confia(0.4); C.lembra('A serra parou. O mato ficou quieto, depois ficou barulhento de novo.');
    setTimeout(() => { som.assobio(); setTimeout(() => som.assobio(), 700); aviso('A serra roda mais um pouco, sozinha, e para. No mato, alguém assobia.', 4.5); }, 2600);
  }
  function bateu() { for (const b of nos) if (!b.caido && !b.oculto) Object.assign(b, { irritado: true, ia: 'luta', viu: 1.4, dorme: false }); som.alerta(); }
  function passoFolha(dt) {
    const d = naT(); if (eu.sub || d > 1700) { alvoT = 0; return; }
    if (C.hora() % 1 < 0.02 || R() < dt) mostra();
    if (!amigo() && (assobioT -= dt) < 0) { assobia(); if (Z().conf < 0.15) C.sinal('assobio', 'Um assobio, lá em cima. Outro responde, mais longe. Não é passarinho.'); }
    if (Z().conf < -0.4 && d < 950 && !eu.caido && !G.evento && !G.fala) {   // eles avisam antes: três assobios
      if (!alvoT) { alvoT = 7; assobia(); setTimeout(() => som.assobio(), 500); setTimeout(() => som.assobio(), 1000); balao({ x: T.x, y: T.y - 260, nome: '' }, 'Volta.', 3, 0); }
      else if ((alvoT -= dt) <= 0) { alvoT = 0; som.assobio(); C.derruba('folha'); }
    } else if (d > 1100) alvoT = 0;
  }
  function noChao(por) {   // o espinho faz dormir; a serra só quer o que você tem no bolso
    if (por === 'serra') {
      const m = Math.ceil(eu.corpo.cunhas * 0.5), t = conta(bolsa(), 'madeira'); eu.corpo.cunhas -= m; if (t) tira(bolsa(), 'madeira', t);
      for (const b of nos) if (!b.caido) Object.assign(b, { irritado: false, ia: 'volta', alvoLuta: null, vida: 1 }); Object.assign(eu, { x: S.x + 120, y: S.y - 1150 });
      return 'Você acorda em cima de uma pilha de lenha, na beira do mato.' + (m || t ? ' No bolso, menos do que tinha. E um recado, escrito em casca: "taxa de serraria".' : ' Alguém pôs uma tora embaixo da sua cabeça.');
    }
    Z().conf = -0.25; Z().caiu = G.dia; Object.assign(eu, { x: REG.verde.x + 10200, y: REG.verde.y + 4750, vida: 0.8 });
    return 'Uma picada no pescoço, e o chão vem devagar. Você acorda na beira da estrada, com folhas dobradas embaixo da cabeça e nenhuma cunha a menos.';
  }

  // ---------- a pedra de troca ----------
  function pedra() {
    const t = Z().troca, S0 = 'A pedra';
    if (t && t.dia < G.dia) {
      Z().troca = null; const it = t.volta; som.achou(); poe(it, t.n || 1);
      return aviso({ mantoF: 'No lugar do que você deixou, um manto inteiro de folhas costuradas. Cabe em você. Alguém mediu de longe.', seivaF: 'Uma cabaça pequena, tampada com cera. Dentro, seiva grossa, da cor do mel.', remedio: 'Um punhado de casca-amarga, amarrado com cipó.', erva: 'Um maço de erva, ainda com orvalho.', peixeAssado: 'Um peixe assado, enrolado em folha. Ainda morno.' }[it] || 'O que você deixou sumiu. No lugar, outra coisa.', 4);
    }
    if (t) return abreFala(S0, ['O que você deixou ainda está aqui, no mesmo lugar. Ou quase no mesmo lugar.']);
    const tem = Object.keys(VALE).filter(id => conta(bolsa(), id) > 0).slice(0, 6);
    abreFala(S0, ['Uma pedra chata, varrida, com uma cumbuca vazia e umas flores. Ninguém em volta.', 'Parece um lugar de deixar alguma coisa.'], () => escolhas(S0, [
      ...tem.map(id => ({ txt: 'Deixar: ' + C.ITENS[id].nome.toLowerCase(), f: () => { tira(bolsa(), id, 1); som.cata(); confia(VALE[id] * (G.rep.fendas > 0.5 ? 1.15 : 1)); const q = Z(), volta = q.conf >= 0.22 && !q.manto ? 'mantoF' : R() < 0.3 ? 'seivaF' : R() < 0.45 ? 'remedio' : R() < 0.5 ? 'peixeAssado' : 'erva'; if (volta === 'mantoF') q.manto = G.dia; q.troca = { dia: G.dia, id, volta, n: 1 }; aviso('Você deixa na cumbuca e se afasta. O mato inteiro parece prender a respiração.', 3.5); } })),
      { txt: 'Não mexer em nada', f: () => {} }]));
  }

  // ---------- os laços ----------
  function solta(l) {
    C.quebra(l.c, 1.6, () => { const i = l.f.laco; Z().solto[i] = G.dia; Object.assign(l.f, { presa: false, ia: 'foge', de: eu, espera: 2.5, casa: { x: l.f.x + (l.f.x < eu.x ? -1100 : 1100), y: l.f.y + 200 } }); l.f.alvoFuga = null; som.achou(); confia(0.13); aviso('A corda afrouxa. A capivara olha para você um segundo inteiro, e some.', 3.5); if (naT(l.c) < 5000) setTimeout(assobia, 1600); });
  }

  // ---------- pescar ----------
  const lanca = () => ['arma1', 'arma2'].some(k => eu.corpo.eq[k] && C.ITENS[eu.corpo.eq[k].id].classe === 'lanca') || conta(bolsa(), 'lanca') > 0;
  function pesca(c) {
    if (!lanca()) { som.nao(); return aviso('Os peixes passam rente ao pé. Com a mão, não. Com uma lança, talvez.', 3); }
    const P = Z().pesca; if (P.dia !== G.dia) Object.assign(P, { dia: G.dia, n: 0 });
    if (P.n >= 7) { som.nao(); return aviso('A água ficou turva de tanto você mexer. Amanhã eles voltam.', 3); }
    C.quebra(c, 2.6, () => { P.n++; som.bebe(); for (let i = 0; i < 12; i++) G.poeira.push({ x: c.x + entre(-26, 26), y: c.y - entre(4, 26), vx: entre(-50, 50), vy: entre(-110, -30), t: 0, v: 0.6, tam: 2, c: [190, 226, 236] });
      if (R() < (chove() > 0.2 ? 0.8 : 0.58) - P.n * 0.04) { poe('peixe'); som.achou(); aviso(chove() > 0.2 ? 'Na chuva eles sobem para respirar. Esse não desceu.' : 'A ponta desce, e volta com um peixe batendo.', 2.6); } else aviso(['Quase. Ele olhou para você antes de ir.', 'Só água. A lança entra torta: ele está mais embaixo do que parece.', 'Lama. O peixe já era sombra.'][R() * 3 | 0], 2.4); });
  }

  // ---------- por dentro da cidade engolida ----------
  function frascos() {
    if (Z().frascos && G.dia - Z().frascos < 6) { som.nao(); return aviso('Vidro vazio, vidro quebrado e um besouro muito ofendido.', 2.5); }
    C.quebra({ x: FARM[0] + 210, y: FARM[1] + 40 }, 2, () => { Z().frascos = G.dia; poe('remedio'); if (R() < 0.6) poe('trapos', 2); else poe('tala'); som.achou(); aviso('Atrás dos vidros quebrados, um pote ainda fechado. O rótulo diz "uso externo". O resto do rótulo, a traça comeu.', 4); });
  }
  function cartas() { const i = Z().cartas % CARTAS.length; Z().cartas++; som.cata(); abreFala('Carta sem selo', [...CARTAS[i], i === CARTAS.length - 1 ? 'Era a última. Você guarda todas de volta, na mesma ordem.' : 'Tem mais embaixo desta.']); }
  function parede() { abreFala('A parede', PAREDE); }
  function livro() { abreFala('Livro de hóspedes', ['Nomes e nomes, com letra caprichada. As últimas entradas são todas do mesmo dia.', 'Na coluna "motivo da partida", a mesma frase, vinte e três vezes: "a chuva parou de fazer barulho".', C.maquina() ? 'Na última linha, um número de série. É quase igual ao seu.' : 'Na última linha, a tinta ainda está fresca. É o seu nome. Você não assinou.']); }
  function cama() {
    if (Z().quarto !== G.dia) { som.nao(); return aviso('"O quarto é para hóspedes registrados", diz uma voz de lata, lá do balcão.', 3); }
    C.dormir(true);
  }
  function bomba() {
    const S0 = 'A bomba', gira = Z().bomba;
    abreFala(S0, gira ? ['A roda gira devagar, sozinha, com um ronco de bicho dormindo.'] : ['Uma roda vermelha, do seu tamanho, colada de ferrugem. O cano ao lado está morno.'], () => escolhas(S0, [
      !gira && { txt: 'Pôr óleo e forçar a roda', off: conta(bolsa(), 'oleo') < 1, porque: 'Sem óleo, isso não sai do lugar.', f: () => { tira(bolsa(), 'oleo', 1); C.quebra({ x: BOMBA[0] + 300, y: BOMBA[1] + 150 }, 3.4, () => { Z().bomba = G.dia; som.range(); setTimeout(() => som.bomba(1), 700); confia(0.08); C.vibra(); C.lembra('Fiz girar a roda da casa da bomba. A água da cidade engolida voltou a correr.'); aviso('A roda cede um palmo, dois, e dispara. Lá fora, a água parada começa a andar.', 4.5); }); } },
      { txt: 'Encostar o ouvido no cano', f: () => abreFala(S0, [['Água passando. Longe, fundo, muita.', 'E um toque. Três batidas. Uma pausa. Três batidas.'], ['Nada. Depois, bem baixo, alguma coisa como gente falando dentro de um pote.'], ['Você bate duas vezes. Demora. Do outro lado, batem duas vezes.']][(G.dia + (gira ? 1 : 0)) % 3]) },
      { txt: 'Deixar quieto', f: () => {} }].filter(Boolean)));
  }
  function bau() {
    if (Z().bau) { som.nao(); return aviso('Vazio. Só o cheiro de graxa.', 2); }
    C.quebra({ x: BOMBA[0] + 660, y: BOMBA[1] + 90 }, 2.4, () => { Z().bau = G.dia; som.achou(); poe('kitReparo'); poe('cobre', 2); poe('cunha', 45); aviso('Ferramenta embrulhada em pano, cobre, e um saco de cunhas com um bilhete: "para quem vier consertar".', 4.5); });
  }

  // ---------- o que aparece para usar ----------
  function interativos() {
    const l = []; if (G.fala) return l;
    if (!eu.sub) {
      if (!dona.caido && !dona.oculto && !dona.irritado && dist(dona, eu) < 160) l.push({ x: dona.x, y: dona.y, usa: 'serraF', alcance: 115 });
      for (const o of lacos) if (o.f.presa && !o.f.caido && !o.f.oculto && dist(o.c, eu) < 180) l.push({ x: o.c.x + 20, y: o.c.y, usa: 'laco', alcance: 110, l: o });
    }
    return l;
  }
  const ROTULO = { serraF: 'Falar com a Dona Serra', laco: 'Afrouxar o laço', trocaV: 'Olhar a pedra', pocaV: () => Z().bomba ? 'Beber' : 'Beber da água parada', pesca: 'Pescar', frascosV: 'Procurar nos frascos', cartasV: 'Ler uma carta', paredeV: 'Ler a parede', livroV: 'Abrir o livro de hóspedes', camaV: 'Deitar', bombaV: 'Olhar a roda', bauV: 'Abrir o baú de ferramentas' };
  const rotulo = c => { const r = ROTULO[c.usa]; return typeof r === 'function' ? r() : r; };
  const ACAO = { serraF: () => falaSerra(), laco: c => solta(c.l), trocaV: pedra, pocaV: bebePoca, pesca, frascosV: frascos, cartasV: cartas, paredeV: parede, livroV: livro, camaV: cama, bombaV: bomba, bauV: bau };
  const usa = c => { if (!ACAO[c.usa]) return false; ACAO[c.usa](c); return true; };

  // ---------- conversas ----------
  const tchau = { txt: 'Até mais', f: () => {} };
  function falaSerra() {
    const c = dona, volta = () => falaSerra(), n = G.conversa.serra || 0; dona.espera = 6; dona.alvo = null;
    abreFala(c.nome, n ? [['Trouxe tora ou trouxe conversa?'], ['Cuidado com o dedo. O último ficou naquela tábua ali.'], ['Fala alto. A serra comeu meu ouvido esquerdo.']][n % 3] : ['Serra. O nome veio depois do serviço.', 'Compro madeira, pago bem. Não compro história de assombração de árvore.'], () => escolhas(c.nome, [
      { txt: 'Negociar', f: () => C.abreLoja('serra') },
      { txt: 'Conversar', f: () => C.prosa('serra', c.nome, volta) },
      { txt: 'Pedir para parar de derrubar', f: () => { abreFala(c.nome, [G.rep.moradores > 0.45 ? 'Você eu respeito. Por isso respondo: não.' : 'Quem vai parar é você, de falar.', 'Meu avô serrou aqui. Não sobrava uma árvore. Voltaram todas. Essa mata não precisa de defesa, precisa de limite.']); } }, tchau]));
  }
  function fala(c) {
    const n = G.conversa[c.id] || 0, volta = () => fala(c), prosa = { txt: 'Conversar', f: () => C.prosa(c.id, c.nome, volta) }, corpo = eu.corpo;
    if (c === seiva) {
      if (!Z().subiu) { Z().subiu = G.dia; C.lembra('Subi na Trepadeira. Tem gente morando no alto, e eles já me conheciam.'); }
      const mal = febril() || eu.sangra > 0.02 || eu.vida < 0.9 || Object.values(eu.ferida).some(v => v > 0.1) || C.jocaMal(), maq = C.maquina();
      return abreFala(c.nome, n ? [febril() ? 'Você está verde. Aqui isso é elogio, menos na cara.' : 'Sente. A escada cansa mais do que parece.'] : ['Então é você. Vimos você andar por dias.', 'Você anda fazendo barulho, mas olha onde pisa. É raro. Seiva, me chamam.'], () => escolhas(c.nome, [
        { txt: maq ? 'Pedir para limpar as juntas' : 'Pedir para cuidar de você', off: !mal, porque: 'Você está bem.', f: () => { C.curaTudo(); C.passaHoras(2); abreFala(c.nome, maq ? ['Musgo no joelho, ninho no ombro. O ninho eu deixei. Estava ocupado.'] : ['Casca, seiva e paciência. A paciência é a parte cara.', 'Não me deva nada. Dever pesa, e a ponte é fina.']); } },
        { txt: 'Ver o que eles trocam', f: () => C.abreLoja('seiva') },
        { txt: 'Dormir numa rede', f: () => { if (eu.need.sono < 0.3) return aviso('Você não está com sono.', 2); C.dormir(true); } }, prosa, tchau]));
    }
    if (c === cipo) { if (!n) return abreFala(c.nome, ['Não puxa a arma. Se eu quisesse, você já estava roncando.', amigo() ? 'A escada desceu para você. Ela não desce para muita gente.' : 'Você deixa coisa na pedra. A gente viu. Continua andando devagar.'], () => { G.conversa.cipo = 1; }); return C.prosa(c.id, c.nome); }
    if (c === tari && perdidos() && !G.conversa.tariD) { G.conversa.tariD = 1; return abreFala(c.nome, ['A serra parou. Foi você.', 'Meu irmão perdeu o braço num laço deles. Toma. Era para eles.'], () => { poe('flecha', 12); poe('seivaF'); som.achou(); }); }
    if (c === remanso) return abreFala(c.nome, n ? [chove() > 0.2 ? 'Chuva! Agora é que presta. Fica, fica.' : 'Shh. ...Pronto, foi. Fala.'] : ['Pisa leve, que eles escutam com a barriga.', 'Remanso. Vendo peixe, empresto conselho.'], () => escolhas(c.nome, [
      { txt: 'Negociar', f: () => C.abreLoja('remanso') }, { txt: 'Perguntar do povo das árvores', f: () => abreFala(c.nome, ['Que povo?', '...Tem uma pedra chata, no caminho da Trepadeira. Eu deixo sal lá, às vezes. No outro dia tem erva. Deve ser o vento.']) }, prosa, tchau]));
    if (c === zelador) {
      const p = 3, tenho = Z().quarto === G.dia;
      return abreFala(c.nome, C.maquina() && !n ? ['Boa tarde. Temos entrada de serviço para... Perdão. Força do hábito.', 'Hóspede é hóspede. Seja bem-vindo ao Grande Hotel.'] : n ? ['Boa tarde. Alguma bagagem?'] : ['Boa tarde e bem-vindo ao Grande Hotel. O senhor tem reserva?', 'Não importa. Tivemos alguns cancelamentos.'], () => escolhas(c.nome, [
        { txt: tenho ? 'O quarto já é seu até amanhã' : 'Pedir um quarto (três cunhas)', off: tenho || corpo.cunhas < p, porque: tenho ? 'Já está pago.' : 'Faltam cunhas.', f: () => { corpo.cunhas -= p; som.moeda(); Z().quarto = G.dia; abreFala(c.nome, ['Quarto um. É o que tem teto.', 'O despertar é às seis. Eu mesmo desperto. Eu nunca durmo.']); } },
        { txt: 'Perguntar quem mora aqui', f: () => abreFala(c.nome, ['Ninguém saiu. Saiu apenas do quarto.', 'Pelo registro, a casa está cheia.']) }, prosa, tchau]));
    }
    C.prosa(c.id, c.nome);
  }

  // ---------- dia e passo ----------
  function dia() {
    const em = Math.round(entre(6 * 60, 20 * 60));
    Z().chuva = R() < 0.5 ? { dia: G.dia, em, dur: Math.round(soma(em, entre(120, 260)) - em) } : null;
    if (Math.hypot(S.x - eu.x, S.y - eu.y) > 2400) for (const b of nos) if (perdidos()) sai(b); else if (b.caido || b.oculto) ergue(b); else { b.vida = 1; b.irritado = false; }
    lacos.forEach(({ c, f }, i) => {   // a serra arma de novo; sem a serra, ninguém arma
      if (dist(c, eu) < 2200) return; if (Z().solto[i]) { Object.assign(f, { oculto: true, presa: false }); if (!perdidos() && G.dia - Z().solto[i] >= 4 && R() < 0.5) { delete Z().solto[i]; Object.assign(f, f.casa0, { casa: { ...f.casa0 }, presa: true, oculto: false, caido: false, morto: false, vida: 1, ia: 'anda' }); } }
      else if (perdidos()) { Z().solto[i] = G.dia; Object.assign(f, { oculto: true, presa: false }); }
    });
    if (Z().conf < 0) Z().conf = Math.min(0, Z().conf + 0.03);   // o mato esquece devagar
    mostra();
  }
  function passo(dt) {
    passoChuva(dt); passoFebre(dt); passoMato(dt); passoFolha(dt);
    if (eu.sub) return;
    if (verde() && R() < dt * 2.2 && C.escuro() && forca < 0.2 && G.poeira.length < 200) { const x = eu.x + entre(-600, 600), y = eu.y + entre(-340, 340); G.poeira.push({ x, y, vx: entre(-14, 14), vy: entre(-16, 4), t: 0, v: entre(1.2, 2.4), tam: 2, c: [206, 255, 130] }); }   // vaga-lume
    if (Math.hypot(S.x - eu.x, S.y - eu.y) < 1200 && !perdidos() && (aviT -= dt) < 0) { aviT = entre(5, 11); const h = C.hora(); if (h >= 7 && h < 18) { som.em(S.x).serrote(); if (R() < 0.4) { const b = nos.find(b => b !== dona && !b.caido && !b.irritado && C.naTela(b)); if (b) balao(b, ['Madeeeira!', 'Segura a ponta aí.', 'Essa aqui tem mais anel que a minha vó.', 'Ouviu assobio? Eu ouvi assobio.'][R() * 4 | 0], 2.4); } } }
  }
  const boato = () => { const z = Z(), l = [['Dizem que no Verde chove. Do céu. Eu também não acreditei.'], ['Quem vai ao Verde e bebe de poça volta amarelo, tossindo. Quem volta.'], ['Um caçador jurou que as árvores assobiam. Ninguém comprou bebida para ele depois disso.']];
    if (perdidos()) l.push(['Madeira subiu. Parece que a Dona Serra fechou a serraria. Ou fecharam a Dona Serra.']); else l.push(['Tem uma mulher serrando a mata, na beira norte do Verde. Paga cunha na hora por madeira.']); if (z.subiu) l.push(['Falam de uma escada de corda no meio do mato. Só aparece para uns.']); return l[R() * l.length | 0]; };
  const falta = () => perdidos();

  // ---------- desenho: os olhos no capim, os olhos no alto, a chuva e a vista de quem tem febre ----------
  function desenha(g, visivel) {   // dentro do mundo
    if (eu.sub) return;
    for (const f of oncas) if (some(f) && !f.oculto && visivel(f)) olho(g, f.x, f.y - 46, '#f4e070', 5, f.x);
    if (naT() < 1500 && !amigo()) [[-205, -396], [214, -470], [-46, -622], [366, -690]].forEach(([x, y], i) => { if ((Math.sin(G.t * 0.21 + i * 1.9) > 0.35)) olho(g, T.x + x + Math.sin(G.t * 0.1 + i) * 16, T.y - 40 + y + 26, '#fff0b0', 4, i * 7); });
  }
  function olho(g, x, y, cor, q, s) { if (Math.sin(G.t * 1.1 + s) > 0.95) return; x = Math.round(x); y = Math.round(y); g.globalAlpha = 0.9; g.fillStyle = '#1a2414'; g.fillRect(x - q - 3, y - 2, q * 2 + 8, 6); g.fillStyle = cor; g.fillRect(x - q, y, 3, 2); g.fillRect(x + q - 1, y, 3, 2); g.globalAlpha = 1; }
  function desenhaCeu(g, ox, oy, VW, VH) {   // por cima de tudo, na tela
    if (forca > 0.03 && !eu.sub) {
      g.fillStyle = `rgba(38,58,66,${0.24 * forca})`; g.fillRect(0, 0, VW, VH); g.fillStyle = '#cfe4ea';
      const n = Math.round(gotas.length * forca); g.globalAlpha = 0.42; g.beginPath();
      for (let i = 0; i < n; i++) { const a = gotas[i], x = ((a.x - ox * 0.8) % 2400 + 2400) % 2400 - 100, y = ((a.y - oy * 0.8) % 1400 + 1400) % 1400 - 60; if (x > VW || y > VH) continue; g.rect(Math.round(x), Math.round(y), 1, a.c); g.rect(Math.round(x) - 2, Math.round(y + a.c), 1, a.c * 0.6); }
      g.fill(); g.globalAlpha = 0.5; const s = Math.floor(G.t * 9);
      for (let i = 0; i < 46 * forca; i++) { const h = Math.sin((s * 57 + i * 131) * 12.9898) * 43758.5453, q = h - Math.floor(h), h2 = Math.sin((s * 31 + i * 71) * 78.233) * 12543.123, w = h2 - Math.floor(h2); g.fillRect(Math.round(q * VW), Math.round(w * VH), 5, 1); g.fillRect(Math.round(q * VW) + 1, Math.round(w * VH) - 2, 1, 1); g.fillRect(Math.round(q * VW) + 4, Math.round(w * VH) - 3, 1, 1); }
      g.globalAlpha = 1;
    }
    if (febril()) {
      const s = falta1(), de1 = q => Math.max(0, Math.min(1, q)), k = de1(s / 40) * (0.17 + 0.16 * de1((s - FEBRE + 14) / 8)), gr = g.createRadialGradient(VW / 2, VH / 2, VH * 0.5, VW / 2, VH / 2, VH * 1.05);   // parado, sem piscar: mais forte ao pegar, depois só os cantos, e some no fim
      gr.addColorStop(0, 'rgba(70,110,30,0)'); gr.addColorStop(1, `rgba(70,110,30,${k})`); g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
    }
    if (escondido) { const gr = g.createLinearGradient(0, VH, 0, VH * 0.72); gr.addColorStop(0, 'rgba(24,44,20,.5)'); gr.addColorStop(1, 'rgba(24,44,20,0)'); g.fillStyle = gr; g.fillRect(0, 0, VW, VH); }
  }
  // cada clarão sai de onde a luz está no desenho (arte/arvore_mae.png, contado do pé): as cinco portas e as nove cabaças
  const PORTAS = [[-203, -252], [209, -325], [-42, -443], [372, -541], [-393, -487]], CABACAS = [[-62, -223], [76, -250], [96, -327], [-222, -402], [413, -554], [-349, -502], [270, -338], [11, -455], [-143, -266]];
  function luzes(l) { if (naT() > 1700 || !C.escuro()) return; for (const [x, y] of PORTAS) l.push({ x: T.x + x, y: T.y - 40 + y, r: 92, cor: [255, 188, 100] }); for (const [x, y] of CABACAS) l.push({ x: T.x + x, y: T.y - 40 + y, r: 74, cor: [255, 200, 112] }); }
  return { comeca, passo, dia, caiu, bateu, deles, tira: tiraDoDia, interativos, rotulo, usa, fala, boato, desenha, desenhaCeu, luzes, some, noChao, cortou, matou, cura, febril, dormiu, chove, falta, confia, mostra, pega, amigo, verde, noMato,
    escondido: () => escondido, visao: () => 1 - 0.4 * chove(), nos, dona, povo, lacos, oncas, seiva, cipo, tari, broto, remanso, zelador, escada, falaSerra, pedra, gotas };
}
