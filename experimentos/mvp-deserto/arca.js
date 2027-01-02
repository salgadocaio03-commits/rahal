// Rahal, mini MVP: v60, A Arca e a Baía Seca. A Cidade Branca abre por passe, por fama ou por disfarce, e lá dentro você é
// tratado pelo que veste. Do lado de fora: Os de Baixo, o carro da água, o Porto Seco e o Almirante encalhado.
// Nada disto é tarefa: sem aviso, marca no mapa nem lista. De onde vem a água e quem manda lá em cima, cada um conta de um jeito.
import { LUGARES_NOVOS as N } from './terras.js?v=94';
import { armasAVista } from './itens.js?v=94';

const A = N.arca, D = N.debaixo, PS = N.porto, AL = N.almirante;
export const ARCA_R = { x0: A.x - 1690, x1: A.x + 1690, y0: A.y - 2290, y1: A.y };
export const CARRO = { x: D.x + 170, y: D.y + 480 }, FONTE = { x: A.x, y: A.y - 800 };
const dourado = (arma, x, y, papel, nome = 'Guarda Dourado', vida = 1.5) => ({ arma, x, y, nome, grupo: 'arca', papel, vida, roupa: { tronco: 'couracaD', cabeca: 'elmoD', pernas: 'grevas' } });
export const LUTA_ARCA = [
  dourado('sabre', A.x + 90, A.y - 1430, 'praca', 'Capitã Áurea', 2.7),
  dourado('lanca', A.x - 250, A.y - 210, 'praca'), dourado('lanca', A.x + 250, A.y - 210, 'praca'), dourado('espada', A.x + 420, A.y - 860, 'praca'), dourado('espada', A.x - 640, A.y - 1240, 'praca'),
  dourado('lanca', CARRO.x - 250, CARRO.y - 60, 'carro'), dourado('espada', CARRO.x + 250, CARRO.y + 40, 'carro'),
];
export const PROSA_ARCA = {
  perolino: [
    ['Sal rosa! O deserto inteiro cospe pedra e uma, só uma, é cor de aurora. Diga um preço. Não, não diga, eu digo.'],
    ['Pluma comprida, sem quebra. Aqui é enfeite de chapéu. Lá fora vocês fazem flecha com isso. Que desperdício. Que gente viva.'],
    ['Um cliente perguntou o que tem do outro lado do muro. Eu disse: fornecedores.'],
  ],
  alva: [
    ['Eu atendo quem paga. Foi a condição. Eu assinei. Todo dia eu leio a minha assinatura.'],
    ['Febre de água suja. Lá embaixo morre-se disso. Aqui em cima é uma palavra num livro.'],
    ['Se um dia sobrar remédio na sua mochila, há uma rua de zinco do lado de fora. Eu não disse nada.'],
  ],
  jacinta: [
    ['Quarenta baldes por dia para as rosas. Eu contei. Contar é de graça.'],
    ['A terra daqui veio de longe, em saco. A água, cada um diz uma coisa. Eu só abro a torneira.'],
    ['Moro lá embaixo, trabalho cá em cima. No portão eu mudo de cara. Já nem dói.'],
  ],
  leocadia: [
    ['Você é de fora! Fale alguma coisa. Qualquer coisa. Ai, que sotaque.'],
    ['A fonte nunca parou, nem um dia. Meu avô dizia que é um rio de baixo. Minha avó dizia que era melhor não perguntar.'],
    ['Do alto das naves dá para ver a areia toda. Eu olhei uma vez. Prefiro o jardim.'],
  ],
  celso: [
    ['Eu saio todo dia. Dez minutos. O médico recomendou horizonte.'],
    ['Dizem que há gente morando naquelas chapas ali. Eu achei que fosse depósito.'],
    ['O Almirante encalhado! Meu bisavô desceu dele. Ou subiu. A família não combina.'],
  ],
  cota: [
    ['A água é do Império. Eu só abro e fecho.'],
    ['Vem de cano. De onde vem o cano, eu nunca segui. Um primo meu seguiu. É por isso que eu digo "um primo meu".'],
    ['Das dez às três. Depois fecha, com fila ou sem fila. A fila sempre fica.'],
  ],
  lata: [
    ['Isto aqui na saia era cortina. De seda. Caiu do muro num dia de festa e eu estava embaixo.'],
    ['Balde na cabeça, mão livre. Mão livre, faca. Aprende.'],
    ['Quando derrubaram o carro, uma vez, a gente bebeu até doer. Depois foram três dias de língua seca. Valeu? Pergunta para quem bebeu.'],
  ],
  chapa: [
    ['Essa telha é minha casa. Onde eu encosto, eu moro.'],
    ['Eu ajudei a pintar esse muro. De branco. Do lado de dentro também, mas aí me vendaram.'],
    ['A água vem do mar velho, que ficou aí embaixo. Não? Então do céu. Não? Então me diz você, que anda.'],
  ],
  tampa: [
    ['Trinta e duas tampinhas! Com quarenta dá para comprar a Arca. O Zinco que falou.'],
    ['Eu já entrei lá. No saco da roupa suja. Tem um lago com um peixe de pedra que cospe.'],
    ['Quem tem manto branco passa. Ninguém olha a cara, só o pano. Eu testei com um lençol, mas eu sou baixo.'],
  ],
  marola: [
    ['Navio não morre, desmonta. Bronze para um lado, madeira para o outro, história para o lixo.'],
    ['Aqui tinha onda. Está vendo a marca na pedra? Mais alta que você. Agora a maré é de areia, e vem todo dia.'],
    ['Aquele sino eu não vendo. Toca sozinho em noite sem vento. Que comprem o resto.'],
  ],
  quilha: [
    ['Nasci neste corredor. O teto era parede quando ele tombou. Durmo no que era janela.'],
    ['Tem uma sala que eu não abro. Não é medo. É que do lado de dentro bateram, uma vez, e eu fingi que não ouvi.'],
    ['Os da Arca dizem que são filhos do Almirante. O nome no casco está raspado. Quem raspa nome de pai?'],
  ],
};

export function criaArca(C) {
  const { G, eu, bandidos, gente, cidadaos, dist, R, entre, som, balao, abreFala, escolhas, aviso, conta, tira, guarda } = C;
  const nos = bandidos.filter(b => b.grupo === 'arca'), praca = nos.filter(b => b.papel === 'praca'), aurea = praca[0], escolta = nos.filter(b => b.papel === 'carro');
  const Z = () => G.arca, bolsa = () => eu.corpo.grade, veste = s => (eu.corpo.eq[s] || {}).id;
  for (const b of nos) b.casa0 = { ...b.casa };
  const sala = id => C.CASAS.find(c => c.id === id).sala, GAL = sala('galeria'), CURA = sala('cura');

  // ---------- a gente ----------
  const cid = (id, nome, folha, x, y, ex = {}) => { const c = C.cid(id, nome, folha, x, y, { arca: true, arte: id, ...ex }); c.casaP = { x, y }; return c; };
  const perolino = cid('perolino', 'Perolino', 'andarilho', GAL[0] + GAL[2] / 2, GAL[1] + 100, { sub: true, loja: 'perolino', alcance: 150 });
  const alva = cid('alva', 'Doutora Alva', 'zuleica', CURA[0] + CURA[2] / 2, CURA[1] + 170, { ela: true, sub: true, loja: 'alva', alcance: 140 });
  const jacinta = cid('jacinta', 'Jacinta', 'celeste', A.x - 1080, A.y - 900, { ela: true, alcance: 120 });
  const leocadia = cid('leocadia', 'Dona Leocádia', 'celeste', A.x - 300, A.y - 640, { ela: true, arte: 'nobre_a', alcance: 115 });
  const celso = cid('celso', 'Dom Celso', 'andarilho', A.x + 700, A.y + 330, { arte: 'nobre_b', alcance: 115, costas: true });
  const cota = cid('cota', 'Cota', 'zuleica', CARRO.x + 105, CARRO.y + 75, { ela: true, alcance: 130, oculto: true });
  const lata = cid('lata', 'Lata', 'zuleica', D.x - 420, D.y + 190, { ela: true, arte: 'baixo_a' }), chapa = cid('chapa', 'Seu Chapa', 'andarilho', D.x + 330, D.y + 290, { arte: 'baixo_b' }), tampa = cid('tampa', 'Tampa', 'andarilho', D.x - 90, D.y + 330, { arte: 'baixo_c' });
  const marola = cid('marola', 'Marola', 'zuleica', PS.x + 90, PS.y + 300, { ela: true, loja: 'marola', alcance: 130 }), quilha = cid('quilha', 'Quilha', 'andarilho', AL.x + 120, AL.y + 170, { alcance: 120 });
  const fila = [lata, tampa, chapa], povo = [perolino, alva, jacinta, leocadia, celso, cota, ...fila, marola, quilha];
  cidadaos.push(...povo); gente.push(...povo);
  const cobrador = () => cidadaos.find(c => c.id === 'cobrador'); cobrador().costas = true;
  const carro = C.pecas.find(c => c.nome === 'carro_agua');

  // ---------- estado (vai no save) ----------
  // tinta: último dia em que o selo do passe falso engana; bravo: até que dia a cidade não perdoa; carro: tomado (dia) e volta
  // (dia em que ele reaparece); banho: dia do último; sem: quem ficou sem manto e até quando não sai; fonte: dia do aviso
  const nova = () => ({ tinta: 0, bravo: 0, carro: { tomado: 0, volta: 0 }, banho: 0, sem: {}, fonte: 0, pagou: 0, viu: 0 });
  let alarme = null, assalto = false, rel = 0, segueT = 0, quer = null;
  const sai = b => Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null });
  const ergue = (b, x, y) => { C.ergue(b, x, y); b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), b === aurea ? 2 : 1); b.leva = b === aurea ? [C.novoItem('couracaD')] : R() < 0.3 ? [C.novoItem('elmoD')] : []; };
  function comeca(d) {
    const n = nova(); G.arca = d ? { ...n, ...JSON.parse(JSON.stringify(d)) } : n;
    if (!Z().carro || typeof Z().carro !== 'object') Z().carro = n.carro; if (!Z().sem || typeof Z().sem !== 'object') Z().sem = {};
    alarme = null; assalto = false; quer = null;
    for (const b of escolta) sai(b);
    for (const b of praca) if (!d || !b.caido) ergue(b, b.casa0.x, b.casa0.y);
    for (const c of povo) Object.assign(c, c.casaP, { caido: false, foge: 0, alvo: null, espera: 1 });
    cobrador().caido = false; cota.oculto = true; mostraCarro(presente());
  }
  const tiraDoDia = b => b.grupo === 'arca', deles = b => !b.irritado;

  // ---------- como você está vestido ----------
  const noite = () => C.hora() >= 22 || C.hora() < 6;
  const cheiroso = () => Z().banho > 0 && G.dia - Z().banho <= 1;
  const fino = () => ['mantoB', 'trajeSeda', 'bata', 'sobretudo'].includes(veste('tronco'));
  const sangue = () => !C.maquina() && (eu.sangra > 0.05 || eu.vida < 0.4);
  // malvestido: sangue na roupa nunca passa; sem camisa ou descalço, só se estiver de banho tomado
  const criado = () => veste('tronco') === 'roupaCriado' && !armasAVista(eu.corpo) && !sangue();   // v66: de avental e sem arma, ninguém olha duas vezes
  const malvisto = () => !criado() && (sangue() || G.membro.feia() || !cheiroso() && !fino() && (!veste('tronco') || !veste('pes') || veste('pernas') === 'tanga'));
  const manto = () => veste('tronco') === 'mantoB', ouro = () => veste('tronco') === 'couracaD' || veste('cabeca') === 'elmoD';
  const furo = () => sangue() ? 'sangue' : armasAVista(eu.corpo) > 1 ? 'armas' : eu.raca !== 'humano' && veste('cabeca') !== 'veuB' ? 'cara' : null;
  const amigo = () => G.fama('imperio') >= 0.45, passe = () => conta(bolsa(), 'passe') > 0, falso = () => conta(bolsa(), 'passeF') > 0;
  const direito = () => Z().bravo < G.dia && !ouro() && (criado() || passe() || amigo() || manto() && !furo() || falso() && G.dia <= Z().tinta && !noite());
  const casa = () => (eu.sub ? (C.casaEm(eu.x, eu.y) || {}).id : null), naCasa = () => ['galeria', 'cura', 'banhos'].includes(casa());
  const noArca = (o = eu) => !o.sub && o.x > ARCA_R.x0 - 60 && o.x < ARCA_R.x1 + 60 && o.y > ARCA_R.y0 && o.y < ARCA_R.y1;
  const dentro = () => noArca() || naCasa();
  const custa = n => Math.round(n * (malvisto() ? 1.5 : 1));
  const passa = paraDentro => { som.porta(); C.leva(A.x, A.y + (paraDentro ? -130 : 165)); if (paraDentro) Z().viu = Z().viu || G.dia; };

  // ---------- o portão ----------
  function portao() {
    if (noArca()) return passa(false);
    const S = 'Guarda do portão', h = C.hora(), dia = h >= 7 && h < 20;
    if (Z().bravo >= G.dia) { som.nao(); return abreFala(S, ['Eu lembro desse andar. Some.', 'A capitã quer falar com você. Você não quer falar com a capitã.']); }
    if (ouro()) { som.nao(); Z().bravo = G.dia; return abreFala(S, ['Esse ouro tem número gravado por dentro. Eu conheço o número.', 'Corre. Eu conto até três porque hoje estou de bom humor.']); }
    if (passe()) return abreFala(S, [malvisto() ? 'O passe é bom. Você, nem tanto. Entra pelo canto.' : 'Selo bom. Pode entrar.', 'A fonte é para olhar.'], () => passa(true));
    if (amigo()) return abreFala(S, ['Seu nome está na lista de quem não precisa de lista. Entre.'], () => passa(true));
    if (criado()) return abreFala(S, [dia ? 'A porta de serviço é esta mesma. Anda, estão esperando lá dentro.' : 'A essa hora? Coitado de quem serve. Entra.'], () => passa(true));
    if (manto()) {
      const f = furo(); if (f) { som.nao(); return abreFala(S, { sangue: ['Um momento. Esse manto... isso é sangue?', 'Melhor voltar outra hora. Limpo.'], armas: ['Passeio com duas armas? Quem passeia não carrega nem uma.', 'Vá guardar isso em algum lugar.'], cara: ['Levante o rosto. ...Ah.', 'Belo manto. Pena quem está dentro.'] }[f]); }
      return abreFala(S, [dia ? 'Já de volta? Hoje venta, não é?' : 'Tarde para passear. Entre, entre.'], () => passa(true));
    }
    if (falso()) {
      if (noite()) { som.nao(); return abreFala(S, ['De noite só passa quem mora. Volta com o sol.']); }
      if (G.dia > Z().tinta) { som.nao(); tira(bolsa(), 'passeF', conta(bolsa(), 'passeF')); Z().bravo = G.dia + 1; C.mudaFama('imperio', -0.1); return abreFala(S, ['Engraçado. O selo saiu no meu dedo.', 'Fica comigo. E você fica longe.']); }
      return abreFala(S, ['Hum. Papel novo. ...Vai. Entra.'], () => passa(true));
    }
    som.nao();
    const p = eu.raca === 'humano' ? 600 : 900;
    abreFala(S, [['Sem passe, sem Arca. A sombra do muro é de graça. Aproveite.'], ['Hoje não entra ninguém do lado de fora.'], ['Você está sujando o portão.']][G.dia % 3], G.fama('imperio') < -0.5 || !dia ? undefined : () => escolhas(S, [
      { txt: 'Perguntar quanto custa um passe', f: () => abreFala(S, eu.raca === 'humano' ? ['Seiscentas cunhas. Vale enquanto você valer.'] : ['Para gente, seiscentas. Para você, novecentas.', 'Não fui eu que fiz a tabela.'], () => escolhas(S, [
        { txt: 'Pagar ' + C.extenso(p) + ' cunhas', off: eu.corpo.cunhas < p, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= p; som.moeda(); if (guarda(bolsa(), 'passe', 1)) C.largaChao('passe', 1); C.mudaFama('imperio', 0.05); abreFala(S, ['...Contadas. Assine aqui. Um risco serve.', 'Bem-vindo à Arca. Limpe os pés.'], () => passa(true)); } }, tchau])) }, tchau]));
  }
  function escadaria() { som.nao(); abreFala('Guarda da escadaria', [['Ninguém sobe sem ser chamado. Ninguém é chamado.'], ['Lá em cima mora quem mora lá em cima.'], ['Bonita, a porta. Daqui.']][G.dia % 3]); }

  // ---------- a praça: quem não devia estar ali, e quem está malvestido ----------
  const dePe = l => l.filter(b => !b.caido && !b.oculto);
  function ve(b) { let v = C.escuro() ? 260 : 500; if (eu.agachado) v *= 0.45; if (eu.correndo) v *= 1.25; if (eu.corpo.lampiaoAceso && C.escuro()) v *= 2; return !b.dorme && dist(b, eu) < v; }
  function irrita(l) { for (const b of dePe(l)) Object.assign(b, { irritado: true, ia: 'luta', viu: 1.4, dorme: false }); som.alerta(); }
  function briga(txt) { alarme = { est: 'briga', t: 0 }; Z().bravo = Math.max(Z().bravo, G.dia + 1); C.mudaFama('imperio', -0.1); const b = perto(); if (b) balao(b, txt, 2, 0); irrita(praca); }
  const perto = () => dePe(praca).sort((p, q) => dist(p, eu) - dist(q, eu))[0];
  function bateu(b) {
    if (b.papel === 'praca') { alarme = { est: 'briga', t: 0 }; Z().bravo = G.dia + 3; irrita(praca); } else tomaCarro();
    C.mudaFama('imperio', -0.15);
  }
  function passoPraca(dt) {
    const g = dePe(praca);
    if (!dentro()) { if (alarme) { for (const b of g) Object.assign(b, { irritado: false, ia: 'volta', alvoLuta: null }); alarme = null; } return; }
    if (alarme && alarme.est === 'briga') { if (noArca() && !eu.caido) for (const b of g) if (b.ia !== 'luta' && ve(b)) irrita([b]); return; }
    if (eu.caido || G.evento || G.fala) return;
    if (direito()) {
      alarme = null; if (!noArca()) return;
      const b = perto(); segueT -= dt; if (!b || dist(b, eu) > 700) return;
      if (malvisto()) {   // um guarda anda atrás de você, sem dizer por quê
        if (dist(b, eu) > 170) { b.alvo = { x: eu.x - Math.sin(eu.ang) * 120, y: eu.y - Math.cos(eu.ang) * 80 }; b.espera = 1.5; b.dorme = false; }
        if (segueT < 0) { segueT = entre(14, 24); balao(b, ['Não encosta em nada.', 'Pode andar. Eu ando junto.', 'O chão é branco. Repara.', 'Tem uma casa de banhos ali. Só comentando.'][R() * 4 | 0], 3, 0); }
      } else if (segueT < 0 && dist(b, eu) < 220) { segueT = entre(50, 90); balao(b, manto() ? ['Belo dia, não?', 'Boa caminhada.'][R() * 2 | 0] : ['Circulando.', 'Cidadão.', 'Hm.'][R() * 3 | 0], 2.5, 0); }
      return;
    }
    if (!alarme) {
      const b = noArca() && g.find(ve); if (!b) return;
      alarme = { est: 'aviso', t: 9 }; b.dorme = false; som.alerta();
      balao(b, ouro() ? 'Esse elmo não é seu. Onde está o dono?' : manto() ? 'Um momento. Vire de frente. Devagar.' : falso() ? 'Deixa eu ver esse papel de novo.' : 'Ei. Como você entrou? Fora. Agora.', 3.5, 0);
    }
    alarme.t -= dt; const b = perto(); if (!b) { alarme = null; return; }
    if (noArca()) { b.alvo = { x: eu.x + 90, y: eu.y + 20 }; b.espera = 2; b.dorme = false; }
    if (alarme.t < -6 && !g.some(ve)) { alarme = null; return; }
    if (alarme.t <= 0 && g.some(ve)) briga('Peguem!');
  }
  function caiu(o, por) {
    if (o.grupo !== 'arca') return; if (por && !por.inimigo) C.mudaFama('imperio', -0.06);
    if (o === aurea) Z().bravo = Math.max(Z().bravo, G.dia + 5);
    if (o.papel === 'carro' && escolta.every(b => b.caido)) correAgua();
  }
  function noChao() {   // te derrubaram: jogam você para Os de Baixo, sem papel, sem manto e com a multa paga
    const estava = dentro(), q = eu.corpo.eq; let perdeu = false;
    if (estava) {
      for (const id of ['passe', 'passeF', 'mantoB', 'veuB', 'elmoD', 'couracaD']) { const n = conta(bolsa(), id); if (n) { tira(bolsa(), id, n); perdeu = true; } }
      for (const s of ['cabeca', 'tronco']) if (q[s] && ['mantoB', 'veuB', 'elmoD', 'couracaD'].includes(q[s].id)) { q[s] = null; perdeu = true; }
      const m = Math.ceil(eu.corpo.cunhas * 0.3); if (m) { eu.corpo.cunhas -= m; perdeu = true; }
      Object.assign(eu, { x: D.x - 210, y: D.y + 400, sub: false });
    }
    for (const b of dePe(nos)) Object.assign(b, { irritado: false, ia: 'volta', alvoLuta: null, vida: 1 });
    alarme = null; assalto = false;
    return estava ? 'Você acorda na rua de zinco, do lado de fora do muro.' + (perdeu ? ' No bolso, um papel com carimbo dourado: "multa paga".' : ' Alguém pôs um pano dobrado embaixo da sua cabeça.') : 'Eles limparam as botas e voltaram para o carro. Você acorda horas depois, na areia molhada.';
  }

  // ---------- a fonte ----------
  function fonte() {
    const b = dePe(praca).find(b => ve(b) && dist(b, eu) < 460);
    if (!b || G.fama('imperio') >= 0.75) return C.bebe(b ? 'O guarda olha para o outro lado. A água é fria e não tem gosto de nada.' : 'Água fria, limpa, sem gosto de nada. Ninguém viu.');
    if (Z().fonte !== G.dia) { Z().fonte = G.dia; som.nao(); return abreFala('Guarda Dourado', ['A fonte é para olhar.', 'A água de beber fica lá fora, no carro. Das dez às três.']); }
    briga('Eu avisei!');
  }

  // ---------- a pancada na nuca ----------
  const alvos = () => [celso, cobrador()];
  const porTras = c => ((eu.x - c.x) * Math.sin(c.ang) + (eu.y - c.y) * 1.6 * Math.cos(c.ang)) < 0;
  function interativos() {
    if (!eu.agachado || eu.sub || G.fala) return [];
    return alvos().filter(c => !c.oculto && !c.caido && dist(c, eu) < 115 && porTras(c)).map(c => ({ x: c.x + (eu.x - c.x) * 0.2, y: c.y + (eu.y - c.y) * 0.2, usa: 'nuca', alcance: 95, ref: c }));
  }
  function nuca(c) {
    const viu = C.olhos().find(p => p !== c && p !== eu && !p.oculto && !p.caido && !p.dorme && !p.sub && !p.fera && !p.amigo && !p.contratado && dist(p, c) < (C.escuro() ? 240 : 400));
    if (viu) { som.nao(); balao(viu, ['Que é que você está fazendo aí?', 'Eu estou vendo.'][R() * 2 | 0], 2.5, 0); return aviso('Tem gente olhando.', 2); }
    c.caido = true; c.indo = null; c.vx = c.vy = 0; som.desmaio(); C.vibra(); Z().sem[c.id] = G.dia + (c === celso ? 3 : 6);
    for (const id of ['mantoB', 'veuB']) if (id === 'mantoB' || c !== celso || R() < 0.6) { if (guarda(bolsa(), id, 1)) C.largaChao(id, 1, null, c.x + 20, c.y + 14); }
    aviso(c === celso ? 'Os joelhos dobram sem um pio. Por baixo do manto branco, Dom Celso usa pijama.' : 'O Cobrador cai sentado, abraçado no livro. O manto agora é seu.', 4);
  }
  const semCobrador = () => (Z().sem.cobrador || 0) > G.dia || cobrador().caido;
  // ao meio-dia o Cobrador se afasta do portal para comer escondido
  function almoco(dt) {
    const c = cobrador(); if (c.oculto || c.caido || c.indo || c.volta || !c.posto || C.falando(c)) return;
    const come = C.hora() >= 12 && C.hora() < 14, p = come ? { x: c.posto.x - 980, y: c.posto.y - 330 } : c.posto, d = dist(c, p);
    if (d < 14) { if (come && !(dist(c, eu) < 300 && !eu.agachado)) { c.ang = Math.PI; c.dir = C.dirDe(c.ang); } if (c.anda) { C.anda(c, 0, 0, dt); C.move(c, dt); } return; }
    vai(c, p, 62, dt);
  }

  // ---------- andar ----------
  function vai(c, p, v, dt) { const dx = p.x - c.x, dy = p.y - c.y, d = Math.hypot(dx, dy); if (d < 12) { C.anda(c, 0, 0, dt); C.move(c, dt); return true; } C.anda(c, dx / d * v, dy / d * v * 0.8, dt); C.move(c, dt); return false; }
  const ROTA = { celso: [[-520, 300], [-1250, 330], [-760, 420], [620, 330], [1300, 300], [880, 430]].map(([x, y]) => ({ x: A.x + x, y: A.y + y })), leocadia: [[-300, -560], [330, -560], [-760, -760], [-1080, -720], [420, -1240], [-330, -1240]].map(([x, y]) => ({ x: A.x + x, y: A.y + y })) };
  function passeia(c, dt) {
    if (c.oculto || c.caido || dist(c, eu) > 2200) return;
    if (C.falando(c)) { c.alvo = null; c.espera = 2; C.anda(c, 0, 0, dt); C.move(c, dt); return; }
    if (!c.alvo) { if ((c.espera -= dt) < 0) { const l = ROTA[c.id]; c.alvo = l[R() * l.length | 0]; c.alvoT = 40; } else { C.anda(c, 0, 0, dt); C.move(c, dt); } return; }
    if (vai(c, c.alvo, 46, dt) || (c.alvoT -= dt) < 0) { c.alvo = null; c.espera = entre(5, 14); }
  }

  // ---------- o carro da água ----------
  const presente = () => Z().carro.tomado === G.dia || C.hora() >= 10 && C.hora() < 15 && G.dia >= Z().carro.volta;
  const seca = () => G.dia < Z().carro.volta && Z().carro.tomado !== G.dia;
  function mostraCarro(sim) {
    if (carro) { carro.oculto = !sim; carro.usa = sim && Z().carro.tomado === G.dia ? 'carroA' : null; }
    if (sim && Z().carro.tomado !== G.dia) { Object.assign(cota, cota.casaP, { oculto: false, foge: 0 }); for (const b of escolta) ergue(b, b.casa0.x, b.casa0.y); }
    else if (!sim) { cota.oculto = true; for (const b of escolta) sai(b); assalto = false; }
  }
  function tomaCarro() { if (assalto) return; assalto = true; irrita(escolta); cota.foge = 1; balao(cota, 'Eu só abro e fecho! Eu só abro e fecho!', 2.5, 0); }
  function correAgua() {
    if (Z().carro.tomado === G.dia) return; Object.assign(Z().carro, { tomado: G.dia, volta: G.dia + 4 }); assalto = false; if (carro) carro.usa = 'carroA';
    C.mudaFama('moradores', 0.15); C.mudaFama('imperio', -0.12); som.bebe();
    fila.forEach((c, i) => balao(c, ['Abre! Abre tudo!', 'Olha! Olha! De graça!', 'Traz os baldes. Traz a banheira!'][i], 3.5, i * 0.6));
  }
  function passoCarro(dt) {
    const sim = presente(), longe = Math.hypot(CARRO.x - eu.x, CARRO.y - eu.y) > 1500 || eu.sub;
    if (carro && carro.oculto === sim && !assalto && (longe || !C.naTela(CARRO))) mostraCarro(sim);
    const aqui = carro && !carro.oculto;
    if (cota.foge && !cota.oculto) { vai(cota, { x: A.x - 100, y: A.y + 200 }, 128, dt); if (!C.naTela(cota) && dist(cota, eu) > 600) cota.oculto = true; }
    if (assalto && dePe(escolta).length && dist(eu, CARRO) > 1300) { assalto = false; cota.foge = 0; for (const b of dePe(escolta)) Object.assign(b, { irritado: false, ia: 'volta', alvoLuta: null }); }
    if (Math.hypot(CARRO.x - eu.x, CARRO.y - eu.y) > 2000) return;
    const noiteB = C.hora() < 5.5 || C.hora() > 21.5;
    fila.forEach((c, i) => {
      if (noiteB !== !!c.oculto && !C.naTela(c)) c.oculto = noiteB; if (c.oculto || C.falando(c)) return;
      const f = aqui && Z().pagou !== G.dia ? { x: CARRO.x + 60 - i * 78, y: CARRO.y + 100 + (i % 2) * 10 } : c.casaP;
      if (dist(c, f) > 14) { if (!C.naTela(c) && !C.naTela(f)) Object.assign(c, f); else vai(c, f, 58, dt); } else if (c.anda) { C.anda(c, 0, 0, dt); C.move(c, dt); }
      if (aqui && !assalto && R() < dt * 0.02 && C.naTela(c)) balao(c, Z().carro.tomado === G.dia ? ['Enche mais um!', 'Bebe devagar, menino.', 'Amanhã eles descontam. Hoje não.'][R() * 3 | 0] : ['Anda, fila.', 'Ontem fechou na minha vez.', 'Três cunhas o balde. Era duas.'][R() * 3 | 0], 2.5);
    });
  }

  // ---------- conversas ----------
  const tchau = { txt: 'Até mais', f: () => {} };
  function fala(c) {
    const corpo = eu.corpo, n = G.conversa[c.id] || 0, volta = () => fala(c), prosa = { txt: 'Conversar', f: () => C.prosa(c.id, c.nome, volta) }, loja = { txt: 'Negociar', f: () => C.abreLoja(c.loja) }, ruim = malvisto();
    if (naCasa() && !direito()) { alarme = alarme || { est: 'aviso', t: 6 }; som.alerta(); return abreFala(c.nome, c === alva ? ['Você não devia estar aqui. E eu não devia ter visto.', 'Saia pela frente. Devagar. Não corra.'] : ['Guarda. ...Guarda? GUARDA!']); }
    if (c === perolino && veste('tronco') === 'roupaCriado') { som.nao(); return abreFala(c.nome, ['A entrada de quem serve é pelos fundos.', 'E não encoste em nada.']); }
    if (c === perolino) return abreFala(c.nome, ruim ? ['Pode olhar. Com os olhos.', 'Preço para... viajantes. É outro caderno.'] : n ? ['De volta! Trouxe alguma coisa que brilha?'] : ['Entre, entre! Perolino, da Galeria. Raridades compro, elegância vendo.', 'Esse deserto todo e a senhoria chega assim, inteira. Admirável.'], () => escolhas(c.nome, [loja, prosa, tchau]));
    if (c === alva) {
      const maq = C.maquina(), mal = eu.sangra > 0.02 || eu.vida < 0.95 || Object.values(eu.ferida).some(v => v > 0.05) || C.jocaMal(), p = custa(maq ? 70 : 45);
      return abreFala(c.nome, maq ? ['Eu estudei gente. Mas parafuso também aperta. Sente.'] : mal ? ['Isso foi faca? Não responda. Sente.'] : n ? ['Inteiro. Bom. Não se acostume.'] : ['Alva. Nome de médica rica, não é? Era do prédio.', 'Aqui se cura tudo, em uma hora. Lá fora, metade disso mata.'], () => escolhas(c.nome, [
        { txt: 'Pedir para tratar tudo (' + C.extenso(p) + ' cunhas)', off: !mal || corpo.cunhas < p, porque: mal ? 'Faltam cunhas.' : 'Você não está machucado.', f: () => { corpo.cunhas -= p; som.moeda(); C.curaTudo(); C.passaHoras(1); abreFala(c.nome, maq ? ['Pronto. Sobrou uma peça. Sempre sobra.'] : ['Pronto. Nem marca fica.', 'É isso que você pagou: a marca.']); } },
        { ...loja, txt: 'Comprar remédio' },
        conta(bolsa(), 'remedio') > 0 && G.conversa.alvaDeu !== G.dia && { txt: 'Deixar um remédio para a rua de zinco', f: () => { G.conversa.alvaDeu = G.dia; tira(bolsa(), 'remedio', 1); som.achou(); C.mudaFama('moradores', 0.06); abreFala(c.nome, ['...A Jacinta desce às seis. Eu ponho no fundo do balde.', 'Obrigada. Eu não disse isso.']); } }, ...G.membro.opcoes(c, 'alva', volta), prosa, tchau].filter(Boolean)));
    }
    if (c === jacinta) { const fora = !noArca(c); return C.prosa(c.id, c.nome, fora && n && !G.conversa.jacintaF ? () => { G.conversa.jacintaF = 1; abreFala(c.nome, ['Aqui embaixo eu falo alto. Reparou?', 'Leva uma muda. Do canteiro deles. Aqui não pega, mas você anda por aí. Leva.'], () => { if (guarda(bolsa(), 'erva', 2)) C.largaChao('erva', 1); som.achou(); }); } : undefined); }
    if (c === leocadia || c === celso) { if (ruim) return abreFala(c.nome, c === celso ? ['Não tenho trocado. Nem sei o que é trocado.'] : ['Ai. Ai, não. Guarda? Tem um... tem um aqui.']); if (manto()) return abreFala(c.nome, c === celso ? ['Também veio ver o horizonte? Hoje está comprido.'] : ['Que corte bonito! É da Galeria? O meu é igual. O de todo mundo é igual.']); }
    if (c === cota) {
      const f = 25, enche = corpo.agua < 4 && C.tem(corpo, 'cantil');
      return abreFala(c.nome, G.fama('imperio') < -0.5 ? ['Você eu não atendo. Está no livro.', '...Bebe rápido, vai. Eles estão olhando para lá.'] : cheiroso() ? ['Que cheiro de sabão. Daqui a três ruas dá para sentir.', 'Três cunhas. Ou é presente da casa?'] : ['Água do Império. Três cunhas o balde. Não pinga fora.'], () => escolhas(c.nome, [
        { txt: 'Comprar água (três cunhas)', off: corpo.cunhas < 3 || eu.need.sede < 0.1 && !enche, porque: corpo.cunhas < 3 ? 'Faltam cunhas.' : 'Você não está com sede.', f: () => { corpo.cunhas -= 3; som.moeda(); C.bebe(); } },
        Z().pagou !== G.dia && { txt: 'Pagar pela fila toda (vinte e cinco cunhas)', off: corpo.cunhas < f, porque: 'Faltam cunhas.', f: () => { corpo.cunhas -= f; som.moeda(); Z().pagou = G.dia; C.mudaFama('moradores', 0.09); abreFala(c.nome, ['A fila...? Toda? ...Está pago, está pago. Encham!'], () => fila.forEach((o, i) => balao(o, ['Quem é essa pessoa?', 'Enche até a tampa!', 'Deus lhe pague. Eu não consigo.'][i], 3.5, i * 0.7))); } },
        { txt: 'Pôr a mão na torneira e não tirar mais', f: () => { tomaCarro(); balao(dePe(escolta)[0] || cota, 'Larga isso!', 2, 0); } }, prosa, tchau].filter(Boolean)));
    }
    if (fila.includes(c)) { if (Z().carro.tomado === G.dia) return abreFala(c.nome, c === tampa ? ['Eu tomei banho! De água! Em mim!'] : c === lata ? ['Hoje ninguém dorme com sede nesta rua. Amanhã é amanhã.'] : ['Faz vinte anos que eu não molho o pé.', 'Eu não vi quem foi. Ninguém viu. Estamos combinados.']); if (seca()) return abreFala(c.nome, c === tampa ? ['O carro não vem. A Lata disse que foi por sua causa. Eu disse que foi por causa deles.'] : ['Sem carro hoje. A gente racha o que guardou.']); if (cheiroso() && R() < 0.5) return abreFala(c.nome, ['Você está com cheiro de lá de dentro.'], () => C.prosa(c.id, c.nome)); }
    if (c === marola) return abreFala(c.nome, n ? ['Pesou, pagou.'] : ['Cuidado com o prego. Marola. Desmancho navio, compro bronze, não empresto ferramenta.'], () => escolhas(c.nome, [loja, prosa, tchau]));
    if (c === quilha) return abreFala(c.nome, n ? ['Entrou areia no convés de novo. Entra todo dia. Eu tiro todo dia.'] : ['Permissão para subir a bordo? ...É assim que se pede. Está dada.'], () => escolhas(c.nome, [
      { txt: 'Dormir numa rede do convés (duas cunhas)', off: corpo.cunhas < 2, porque: 'Faltam cunhas.', f: () => { if (eu.need.sono < 0.3) return aviso('Você não está com sono.', 2); corpo.cunhas -= 2; som.moeda(); C.dormir(true); } }, prosa, tchau]));
    C.prosa(c.id, c.nome);
  }
  function banho() {
    if (!direito()) { som.nao(); return aviso('A água está quente. Mas tem passo de bota lá fora.', 2.5); }
    const p = custa(20), S = 'Casa de banhos';
    abreFala(S, ['Uma plaquinha dourada ao lado do prato: "' + C.extenso(p)[0].toUpperCase() + C.extenso(p).slice(1) + ' cunhas. Confiamos em você. Há um guarda na porta."'], () => escolhas(S, [
      { txt: 'Deixar ' + C.extenso(p) + ' cunhas no prato e entrar na água', off: eu.corpo.cunhas < p, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= p; som.moeda(); Z().banho = G.dia; eu.sangra = 0; eu.vida = Math.min(1, eu.vida + 0.15); eu.need.sono = Math.max(0, eu.need.sono - 0.3); C.refresca(); C.passaHoras(1); som.bebe(); aviso(C.maquina() ? 'A água chia, sobe vapor, e a ferrugem das juntas escorre pelo ralo. Você brilha.' : 'A água fica marrom, depois cinza, depois limpa. Você tinha esquecido a cor da própria pele.', 4.5); } },
      { txt: 'Sair sem se molhar', f: () => {} }]));
  }

  // ---------- luz ----------
  const JAN = [[-520, -330], [-120, -560], [150, -640], [560, -380], [350, -230], [-300, -230], [0, -150]];
  function luzes(l) {
    if (Math.abs(A.x - eu.x) > 2600 || Math.abs(A.y - 1500 - eu.y) > 2400 || !C.escuro()) return;
    for (const [x, y] of JAN) l.push({ x: A.x + x, y: A.y - 1720 + y, r: 260, cor: [255, 206, 120] });
    l.push({ x: FONTE.x, y: FONTE.y - 60, r: 300, cor: [150, 220, 240] });
  }

  // ---------- dia e passo ----------
  function dia() {
    const longe = Math.hypot(A.x - eu.x, A.y - 1100 - eu.y) > 2600;
    if (longe) for (const b of praca) if ((b.caido || b.oculto) && (b !== aurea || Z().bravo < G.dia)) ergue(b, b.casa0.x, b.casa0.y); else if (!b.caido) b.vida = 1;
    for (const id of Object.keys(Z().sem)) if (Z().sem[id] <= G.dia) delete Z().sem[id];
  }
  function passo(dt) {
    passoPraca(dt); passoCarro(dt); passeia(celso, dt); passeia(leocadia, dt); almoco(dt);
    if (noArca() && R() < dt * 9 && C.naTela(FONTE)) G.poeira.push({ x: FONTE.x + entre(-120, 120), y: FONTE.y - entre(10, 120), vx: entre(-8, 8), vy: entre(10, 40), t: 0, v: entre(0.3, 0.7), tam: 2, c: R() < 0.5 ? [200, 240, 246] : [255, 255, 255] });
    if ((rel -= dt) > 0) return; rel = 0.4;
    for (const c of alvos()) if (c.caido && !C.naTela(c)) Object.assign(c, { caido: false, oculto: true, ...(c.casaP || c.posto) });   // acorda, e vai para casa de pijama
    const h = C.hora(), some = (c, sim) => { if (!!c.oculto !== sim && !c.caido && (!C.naTela(c) || dist(c, eu) > 1500)) { c.oculto = sim; c.alvo = null; Object.assign(c, c.casaP); } };
    some(celso, h < 8 || h >= 18 || !!Z().sem.celso); some(leocadia, h < 8 || h >= 21); some(marola, h < 6 || h >= 21); some(quilha, h < 5);
    // a Jacinta: de dia no jardim, das seis em diante na rua de zinco
    const emCasa = h >= 18 || h < 6.5, p = emCasa ? { x: D.x - 560, y: D.y + 250 } : jacinta.casaP; if (dist(jacinta, p) > 200 && !C.naTela(jacinta) && !C.naTela(p)) Object.assign(jacinta, p); jacinta.oculto = h >= 22.5 || h < 5;
  }
  function boato() {
    if (Z().carro.tomado && G.dia - Z().carro.tomado < 4) return ['Alguém tomou o carro da água da Arca. A rua de zinco bebeu um dia inteiro.', 'Agora a Arca fechou a torneira por três. É sempre assim que eles respondem.'];
    if (Z().sem.cobrador > G.dia) return ['Acharam o Cobrador do Dízimo sentado na areia, de camisola, abraçado no livro.', 'Ninguém riu. Na frente dele.'];
    return [['Na Arca ninguém olha a cara. Olha o pano.', 'Manto branco passa por portão fechado.'], ['O Cobrador come escondido, ao meio-dia, longe do portal. Vergonha de comer na frente de quem ele cobra.'], ['O Zinco faz um selo que engana. Uns dias. Depois a tinta conta a verdade.'], ['Perolino, da Galeria da Arca, paga por pluma o que aqui se paga por espada.']][R() * 4 | 0];
  }
  // o passe falso do Zinco: só para quem ele já conhece
  const passeFalso = volta => ((G.conversa.zinco || 0) >= 3 || G.rep.moradores >= 0.3) && !passe() && !(falso() && G.dia <= Z().tinta) && { txt: 'Falar baixo sobre um passe (cento e quarenta cunhas)', off: eu.corpo.cunhas < 140, porque: 'Faltam cunhas.', f: () => {
    eu.corpo.cunhas -= 140; som.moeda(); tira(bolsa(), 'passeF', conta(bolsa(), 'passeF')); Z().tinta = G.dia + 3; if (guarda(bolsa(), 'passeF', 1)) C.largaChao('passeF', 1); abreFala('Zinco', ['Achei o nome de alguém que não existe. Muito prazer.', 'A tinta segura uns quatro dias. De noite eles olham com lampião: não vai de noite.'], volta); } };
  return { comeca, passo, dia, caiu, bateu, deles, tira: tiraDoDia, portao, escadaria, fonte, banho, nuca, interativos, fala, luzes, boato, noChao, passeFalso, semCobrador, cheiroso, malvisto, direito, furo, custa, noArca, naCasa, dentro, seca, presente,
    correAgua, mostraCarro, agua: () => C.bebe('A torneira corre solta. A água respinga no chão, e ninguém briga com você por isso.'), alarme: () => alarme, nos, praca, escolta, aurea, fila, celso, leocadia, jacinta, cota, perolino, alva, marola, quilha, povo, cobrador, carro };
}
