// Rahal, mini jogo: o rádio e as vozes (Entrega 1 da Torre, docs/design/2026-12-23-torre.md, seção 7).
// - O rádio do ônibus, no Posto 7, e o do Mosteiro dizem a mesma coisa na mesma hora: nomes de madrugada, números de tarde.
// - A aba Mundo guarda quem contou cada versão (G.vozes). Só entra o que a pessoa ouviu, e nada diz qual é a certa.
// - A folha de pagamento na janela do Mosteiro: a única pista do nome do jogo. Ninguém comenta e o diário não anota.
// Nada aqui é tarefa, aviso ou prêmio. Não explique, nem em comentário de fala: a verdade está só nos documentos.
import { LUGARES_NOVOS as N } from './terras.js?v=62';

// quantas rodas da Torre estão abertas: é onde a conta do rádio para. As rodas ainda não existem (entrega 4); quando
// existirem, é só trocar aqui.
export const rodasAbertas = () => 7;

// ---------- as falas novas: entram depois das duas primeiras conversas de cada um ----------
const FALAS = {
  zuleica: [
    ['Meu pai deixou o rádio ligado no dia em que parou o motor. Nunca achei o botão.', 'Também nunca procurei muito.'],
  ],
  anselmo: [
    ['Eu vi o rei, da vez que entrei na Arca. Um menino numa janela. Eu ainda tinha todos os dentes.', 'Outro dia passou um homem de lá e disse que também viu o menino. Menino comprido, esse.'],
  ],
  tobias: [
    ['Por que o trilho vai para lá? Lá não tem nada. Nunca teve.', 'Meu avô contava que o avô dele assentava dormente atrás da praia. Chegavam, e ela já tinha saído.'],
    ['O Reino acabou e ninguém avisou a linha. Meu avô trabalhou a vida toda de farda, sem saber de quem.'],
  ],
  celeste: [
    ['Meu pai marcava a água na parede da cisterna. Um prego por ano.', 'O último prego dele fica acima da minha cabeça. Eu parei de pregar.'],
  ],
  osha: [
    ['Você nunca perguntou quem mostrou ao Reino onde furar. Ninguém de cima acha água funda sozinho.', 'Agora varre essa porta para mim. Já falei demais.'],
  ],
  cobrador: [
    ['O livro sobe para a Arca quando enche. Tem gente lá que lê os nomes em voz alta, a noite inteira.', 'Para quem? Não perguntei. O meu também está escrito.'],
  ],
  vela: [
    ['Ontem o rádio disse "Vela". Fiquei de pé no escuro, com a mala na mão.', 'Depois ele disse mais quatro Velas. Desfiz a mala.'],
    ['Tem uma palavra que a Torre sempre repete: "volta". É uma promessa. Quem ela chama, ela espera.'],
  ],
  abade: [
    ['Meu mestre dizia que "volta" é promessa. O mestre dele dizia que é volta de torneira.', 'Pediram que ele cuidasse da horta. Foi uma horta muito boa.'],
  ],
  novica: [
    ['De madrugada são nomes. De tarde são números. E não é a mesma boca!', 'Escrevi isso no caderno. O Abade pediu a folha emprestada. Faz um mês.'],
  ],
  jandira: [
    ['Minha avó chegou aqui com a colher de pedreiro e um apito de latão. Da colher ela falava o dia todo.', 'Do apito, nunca. Meu irmão soprou uma vez. Ela saiu na porta e olhou para o norte.'],
  ],
  zinco: [
    ['Encosta a mão naquele muro, do lado do nascente, antes do sol. Molhado.', 'Dizem que a água é feita lá dentro. Engraçado. Pinga do lado de fora.'],
  ],
  dimas: [
    ['O Senhor usa a metade dele no pescoço. Atrás tem letra. Perguntei o que estava escrito.', 'Ele disse que era o nome dele. Eu sei ler, andarilho. Não era.'],
  ],
  odete: [
    ['Esse selo? Todo mundo acha que é roda de carroça.', 'Roda de carroça não tem friso. Mas passa logo esse fardo, que o Quirino já está gritando.'],
    ['Rota pelas dunas? Nunca houve. A Guilda abre estrada, não abre cova.', 'Quem falou em pano azul? Eu não falei em pano azul.'],
  ],
};
export function juntaFalas(PROSA) { for (const [k, l] of Object.entries(FALAS)) PROSA[k].splice(2, 0, ...l); }
// boatos em par: as duas versões saem em dias diferentes, e cada uma jura que é a boa
export const BOATOS_PAR = [
  ['A Ferrugem botou fogo numa vila inteira, lá nas Cinzas. Meu cunhado viu a bandeira.'],
  ['Para lá do sul, no oeste, tem mato mais alto que gente. A água é doente. Quem bebe cria folha no pulmão.'],
  ['Aquela vila das Cinzas? Que Ferrugem, o quê. Foi a Arca, por três Dízimos atrasados. Meu cunhado viu a farda.'],
  ['Conheço um que foi beber no Verde. Mandou dizer que está gordo. Mandou dizer também que não procurem por ele.'],
];

// ---------- as versões ----------
// página da aba Mundo: [[id, trecho]]. O trecho é um pedaço exato de uma fala do jogo: quando ela é dita, a versão entra na
// página com o nome de quem falou. Mudou a fala? Mude o trecho também (teste_radio.py confere todos).
export const VERSOES = {
  reino: [['rei', 'Um menino numa janela. Eu ainda tinha todos os dentes.'], ['rei2', 'Outro dia passou um homem de lá e disse que também viu o menino. Menino comprido, esse.'], ['praia', 'Chegavam, e ela já tinha saído.']],
  secagem: [['bebido', 'O mar não morreu. Foi bebido.'], ['fundo', 'Sal branco é de onde o mar morreu por último.'], ['avo', 'Meu avô pescava aqui.'], ['furo', 'Ninguém de cima acha água funda sozinho.']],
  torre: [['melhor', 'Nós dizemos que é porque lá é melhor.'], ['devolveu', 'Os que foram de peito aberto, o vento devolveu.'], ['porta', 'A tempestade não é castigo. É porta fechada.'], ['pisca', 'Parece um risco no céu. Pisca.']],
  imperio: [['nuncaentrou', 'Quem nunca entrou lá usa o dinheiro de lá.'], ['fornecedor', 'Um cliente perguntou o que tem do outro lado do muro. Eu disse: fornecedores.']],
  ferrugem: [['quer', 'O Senhor da Ferrugem não quer as vilas. Quer o que tem embaixo delas'], ['letra', 'Ele disse que era o nome dele. Eu sei ler, andarilho. Não era.']],
  dizimo: [['anota', 'Quem não paga, a Arca anota.'], ['pobre', 'Diz que a vila é pobre demais para valer a viagem.'], ['canos', 'Alguém tem que pagar os canos.']],
  ossada: [['ceu', 'Aquela ossada no sul era de um bicho que andava no céu.'], ['antes', 'Aquela ossada era de um bicho do tempo de antes.']],
  cisterna: [['prego', 'O último prego dele fica acima da minha cabeça. Eu parei de pregar.']],
  selo: [['faz', 'Com as duas metades, o Senhor da Ferrugem diz que é rei'], ['ninguem', 'nem a Ferrugem nem o Império viram rei de ninguém']],
  estacao: [['cofre', 'Todo mundo sabe o que diz que tinha.'], ['maislonge', 'Embaixo dela tem túnel do Reino, de quando o trem ia mais longe.']],
  aguaArca: [['guarda', 'A água é feita aqui dentro.'], ['pinga', 'Engraçado. Pinga do lado de fora.'], ['rio', 'Meu avô dizia que é um rio de baixo.'], ['cano', 'Vem de cano. De onde vem o cano, eu nunca segui.'], ['velho', 'A água vem do mar velho, que ficou aí embaixo.']],
  volta: [['promessa', 'É uma promessa. Quem ela chama, ela espera.'], ['torneira', 'O mestre dele dizia que é volta de torneira.']],
  rotaSul: [['nunca', 'Rota pelas dunas? Nunca houve.'], ['nossas', 'As estacas azuis não são nossas.'], ['jura', 'A Guilda jura que nunca teve rota pelas dunas. Jura rápido demais.'], ['folha', 'A Guilda diz que esta rota não existe. Deve ser por isso que paga o dobro.'], ['estaca', 'Pano azul, desbotado de um lado só.'], ['estaca', 'um selo da Guilda raspado a faca']],
  queimada: [['ferrugem', 'Meu cunhado viu a bandeira.'], ['arca', 'Meu cunhado viu a farda.']],
  verde: [['doente', 'A água é doente. Quem bebe cria folha no pulmão.'], ['gordo', 'Mandou dizer que está gordo.']],
};
// o que aparece escrito quando o trecho sozinho fica curto demais
const ESCRITO = { 'reino.rei': 'Eu vi o rei. Um menino numa janela. Eu ainda tinha todos os dentes.', 'reino.praia': 'Assentavam o trilho atrás da praia. Chegavam, e ela já tinha saído.', 'secagem.furo': 'Quem mostrou ao Reino onde furar? Ninguém de cima acha água funda sozinho.',
  'torre.melhor': 'Ninguém que foi até a Torre voltou. Nós dizemos que é porque lá é melhor.', 'torre.devolveu': 'Os que foram de peito aberto, o vento devolveu. Alguns, dias depois.', 'torre.pisca': 'Eu vi a Torre uma vez, do alto. Parece um risco no céu. Pisca.', 'imperio.nuncaentrou': 'A Arca cunha, o deserto inteiro aceita. Quem nunca entrou lá usa o dinheiro de lá.',
  'ferrugem.quer': 'O Senhor da Ferrugem não quer as vilas. Quer o que tem embaixo delas.', 'ferrugem.letra': 'Atrás da metade dele tem letra. Ele disse que era o nome dele. Eu sei ler. Não era.', 'dizimo.pobre': 'Aqui ninguém paga Dízimo. O Cobrador diz que a vila é pobre demais para valer a viagem.', 'cisterna.prego': 'Meu pai marcava a água na parede, um prego por ano. O último fica acima da minha cabeça.',
  'selo.faz': 'Com as duas metades, o Senhor da Ferrugem diz que é rei.', 'selo.ninguem': 'Enquanto ela ficar aqui, ninguém vira rei de ninguém.', 'estacao.cofre': 'Ninguém sabe o que tinha no cofre do trem. Todo mundo sabe o que diz que tinha.', 'estacao.maislonge': 'Embaixo dela tem túnel do Reino, de quando o trem ia mais longe.',
  'aguaArca.pinga': 'Dizem que a água é feita lá dentro. Engraçado. Pinga do lado de fora.', 'volta.promessa': '"Volta" é uma promessa. Quem ela chama, ela espera.', 'volta.torneira': 'Meu mestre dizia que é promessa. O mestre dele dizia que é volta de torneira.', 'rotaSul.nunca': 'Rota pelas dunas? Nunca houve. A Guilda abre estrada, não abre cova.',
  'rotaSul.nossas': 'As estacas azuis não são nossas. O pano é bom. A ideia é que era ruim.', 'rotaSul.estaca': 'Pano azul, um nó que aponta para algum lugar, e um selo da Guilda raspado a faca.', 'queimada.ferrugem': 'Foi a Ferrugem que botou fogo na vila. Meu cunhado viu a bandeira.', 'queimada.arca': 'Foi a Arca, por três Dízimos atrasados. Meu cunhado viu a farda.', 'verde.gordo': 'Conheço um que foi beber no Verde. Mandou dizer que está gordo, e que não procurem por ele.' };
const DE = { 'A estaca': 'Uma estaca, nas dunas', 'Folha solta': 'Uma folha solta, nas dunas' };   // quem "contou", quando não foi gente
const LISTA = Object.entries(VERSOES).flatMap(([p, l]) => l.map(([id, trecho]) => ({ p, chave: p + '.' + id, trecho })));
export const escritoDe = chave => ESCRITO[chave] || LISTA.find(v => v.chave === chave).trecho;

// ---------- o que o rádio diz ----------
const GENTE = ['Amparo', 'Belmiro', 'Cenira', 'Damião', 'Eulália', 'Fausto', 'Genésio', 'Hermínia', 'Idalina', 'Jovino', 'Lázaro', 'Maristela', 'Nicanor', 'Olindina', 'Porfírio', 'Querubina', 'Romeu', 'Salustiano', 'Teodora', 'Ulisses', 'Valdete', 'Zenóbio', 'Tião', 'Bartô'];
// quem você já conheceu pode aparecer no meio dos outros
const CONHECIDOS = { zuleica: 'Zuleica', celeste: 'Celeste', tonha: 'Tonha', anselmo: 'Anselmo', vela: 'Vela', dimas: 'Dimas', mirela: 'Mirela', bento: 'Bento', lauro: 'Lauro', iris: 'Íris', kesh: 'Kesh', ishka: 'Ishka', joana: 'Joana', tobias: 'Tobias', odete: 'Odete', jandira: 'Jandira', tibo: 'Tibo', irani: 'Irani', zinco: 'Zinco', cobrador: 'Cobrador, do Dízimo', jacinta: 'Jacinta', osha: 'Osha', oru: 'Oru', joca: 'Joca', ravi: 'Ravi', brita: 'Brita' };
const CONTA = ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez'];
const PARADO = [['(Chiado.)'], ['(Chiado. Um apito, longe, que sobe e se perde.)'], ['(Chiado.)', '(Alguém respira. Depois, bem claro: "ainda não".)'], ['(Nada. Nem chiado. Por um instante, nem o vento.)']];
const maiuscula = s => s[0].toUpperCase() + s.slice(1);
export const faixa = h => (h < 5 ? 'nomes' : h >= 13 && h < 17 ? 'numeros' : 'chiado');
// um sorteio que depende só do dia e da hora: quem escuta nos dois rádios ouve igual
function sorte(a) { let x = (a * 2654435761) >>> 0; return () => { x = (x + 0x6d2b79f5) >>> 0; let t = x; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export function transmissao(dia, min, conversa = {}) {
  const f = faixa(min / 60), vez = Math.floor(min / 20), r = sorte(dia * 72 + vez + 1);
  if (f === 'nomes') {
    const l = []; while (l.length < 6) { const n = GENTE[r() * GENTE.length | 0]; if (!l.includes(n)) l.push(n); }
    const conhece = Object.keys(CONHECIDOS).filter(k => conversa[k] > 0), a = r(), qual = r(), b = r();
    if (conhece.length && a < 0.35) l[1 + (qual * 4 | 0)] = CONHECIDOS[conhece[qual * conhece.length | 0]];
    const seu = b < 0.03;   // raro, no meio dos outros, sem destaque
    return ['(Chiado. Uma voz cansada, de quem lê uma lista.)', '"' + l.slice(0, 3).join('... ') + '..."', (seu ? '(O seu nome.) ' : '') + '"' + l.slice(3).join('... ') + '..."', '(Entre um nome e outro, a voz espera um pouco. Depois segue.)'];
  }
  if (f === 'numeros') {
    const n = rodasAbertas(), l = CONTA.slice(n + 1).reverse();
    return ['(Chiado. Outra voz, muito longe, conta de trás para frente.)', ...(l.length ? ['"' + maiuscula(l.join('... ')) + '..."'] : []), '"' + maiuscula(CONTA[n]) + '."', ['(A conta para aí. Alguém respira.)', '(A conta para aí. Depois, no meio do chiado: "...volta...")', '(A conta para aí. O chiado também, por um instante.)'][dia % 3]];
  }
  return PARADO[r() * PARADO.length | 0];
}

export function criaRadio(C) {
  const { G, eu, dist, som, balao, abreFala, LUGAR } = C;
  const O = LUGAR.onibus, M = N.mosteiro;
  const pix = (w, h, k, d) => { const c = document.createElement('canvas'); c.width = w * k; c.height = h * k; const x = c.getContext('2d'); d((a, b, ww, hh, cor) => { x.fillStyle = cor; x.fillRect(a, b, ww, hh); }); return c; };
  // desenhos pequenos, com dois pontos por ponto do mundo, como as construções nítidas
  const radio = ligado => pix(24, 24, 2, r => {
    r(39, 0, 2, 20, '#2a201a'); r(39, 0, 2, 2, '#c8c0b0');                                                      // antena
    r(2, 18, 44, 28, '#1e1510'); r(4, 20, 40, 24, '#8a4a2c'); r(4, 20, 40, 3, '#b0683e'); r(4, 40, 40, 4, '#663420');   // caixa
    r(7, 25, 18, 14, '#2a1c14'); for (let i = 0; i < 4; i++) r(9, 27 + i * 3, 14, 1, '#7a5a3a');                       // alto-falante
    r(28, 25, 13, 6, '#1a120c'); r(29, 26, 11, 4, ligado ? '#ffc65a' : '#7a5a30'); r(34, 26, 1, 4, '#c0301c');         // mostrador
    r(29, 34, 4, 4, '#d8c8a0'); r(36, 34, 4, 4, '#d8c8a0'); r(30, 35, 1, 1, '#4a3420'); r(37, 35, 1, 1, '#4a3420');     // botões
  });
  const papel = pix(13, 16, 2, r => {
    r(2, 1, 22, 30, '#3a2a1c'); r(3, 2, 20, 28, '#dccba0'); r(3, 2, 20, 2, '#efe2bc'); r(17, 24, 6, 6, '#b89c6c'); r(3, 27, 3, 3, '#3a2a1c');
    for (let i = 0; i < 7; i++) r(6, 7 + i * 3, [13, 10, 14, 9, 12, 8, 6][i], 1, '#6a5438'); r(12, 0, 3, 3, '#8a8a86');
  });
  const R = { usa: 'radioO', x: O.x - 185, y: O.y + 44, alcance: 105 }, F = { usa: 'folhaM', x: M.x + 112, y: M.y + 18, alcance: 95 };
  const IMG = { on: radio(true), off: radio(false) };
  const PECAS = [{ radio: 'onibus', x: O.x - 211, y: O.y + 1, topo: O.y - 86, w: 24, h: 24 }, { radio: 'folha', x: M.x + 92, y: M.y + 11, topo: M.y - 154, w: 13, h: 16 }];
  const agora = () => faixa(C.hora()), falando = () => agora() !== 'chiado';

  const escuta = depois => { som.interferencia(); abreFala('O rádio', transmissao(G.dia, G.min, G.conversa), depois); };
  function usa(c) {
    if (c.usa === 'radioO') { escuta(); return true; }
    if (c.usa === 'folhaM') { som.cata(); abreFala('Uma folha velha', ['Uma folha de pagamento, dobrada em quatro, tapa a fresta da janela. A tinta ficou marrom.', '"Cozinheira, uma medida de sal. Sineiro, uma medida. Rahal, três medidas e um par de sandálias."', 'O resto é uma soma. Você dobra a folha de volta, e o vento para de assobiar.']); return true; }
    return false;
  }
  const rotulo = c => (c.usa === 'radioO' ? 'Encostar o ouvido no rádio' : c.usa === 'folhaM' ? 'Olhar a folha na janela' : null);

  // ---------- quem contou o quê ----------
  // chamada a cada fala aberta. Entra calado: sem aviso e sem barulho.
  function ouve(quem, linhas) {
    const t = linhas.join(' ');
    for (const v of LISTA) if (!G.vozes[v.chave] && t.includes(v.trecho)) { G.vozes[v.chave] = DE[quem] || quem; C.abrePagina(v.p); }
  }
  function comeca(d) {   // save antigo não tem vozes; de um save mexido só entra o que faz sentido
    G.vozes = {};
    if (d && typeof d === 'object') for (const v of LISTA) if (typeof d[v.chave] === 'string') G.vozes[v.chave] = d[v.chave].replace(/[<>&"]/g, '').slice(0, 60);
  }
  const versoes = p => LISTA.filter((v, i) => v.p === p && G.vozes[v.chave] && LISTA.findIndex(w => w.chave === v.chave) === i).map(v => ({ quem: G.vozes[v.chave], diz: escritoDe(v.chave) }));
  const html = p => versoes(p).map(v => `<p class="mundoVoz"><b>${v.quem}</b><span>“${v.diz}”</span></p>`).join('');

  // ---------- o chiado de perto ----------
  let chT = 0, baT = 8;
  function passo(dt) {
    if (eu.sub || (chT -= dt) > 0) return;
    chT = 0.55;
    const l = [[{ x: O.x - 172, y: O.y - 40 }, 430], [{ x: M.x, y: M.y - 60 }, 330]].map(([p, a]) => [p, 1 - dist(p, eu) / a]).filter(([, k]) => k > 0)[0];
    if (!l) return;
    som.em(l[0].x).radinho(l[1] ** 1.5, falando());
    if (l[0].x === O.x - 172 && falando() && !G.fala && (baT -= 0.55) < 0) { baT = 16 + Math.random() * 14; balao({ x: l[0].x, y: O.y + 70 }, ['krrr...', '...sshh...', 'krr... ...krrr'][Math.random() * 3 | 0], 2.6, 0); }
  }
  // na fila de desenho, cada peça fica logo à frente da parede em que está
  const pecas = visivel => (eu.sub ? [] : PECAS.filter(visivel));
  function desenha(g, c) { const im = c.radio === 'folha' ? papel : falando() && Math.sin(G.t * 2.3) + Math.sin(G.t * 7.1) * 0.4 > -0.7 ? IMG.on : IMG.off; g.drawImage(im, c.x - c.w / 2, c.topo, c.w, c.h); }
  return { interativos: () => (eu.sub ? [] : [R, F]), usa, rotulo, escuta, ouve, versoes, html, passo, pecas, desenha, comeca };
}
