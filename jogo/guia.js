// Rahal: de onde vem cada material (01/01/2027, pedido do Caio: o jogo precisa dizer como se constrói cada coisa e o que é preciso).
// Aparece no menu Como construir e nas Obras (base.js). Material novo num custo ou receita ganha uma linha em ACHA; quem vende sai sozinho de LOJAS.
import { LOJAS, LUGAR_DA_LOJA } from './itens.js?v=95';
import { PRACA } from './comercio.js?v=95';

export const ACHA = {
  lenha: 'Quebre os galhos de um arbusto seco. Tem em todo canto do deserto.',
  pedra: 'Cate as pedras pequenas soltas na areia, com o martelo na mochila.',
  barro: 'Cave as manchas de chão rachado, com o martelo na mochila. Com a picareta sai mais.',
  madeira: 'Corte as árvores do Verde, com uma lâmina ou picareta.',
  sucata: 'Revire os montes de ferro velho do deserto.',
  ferro: 'Quebre os veios de ferro com a picareta. Tem na Pedreira e ao sul do Posto 7.',
  cobre: 'Quebre os veios de cobre com a picareta. A mina da Vila na Pedra é a mais cheia.',
  sal: 'Corte as lajes de sal com a picareta, na Salina.',
  aco: 'Sai do forno de barro: 3 ferros e 2 lenhas. Na Forja dos Trilhos também fazem.',
  chapa: 'Com a base de pé, a Odete, no Posto da Guilda, manda entregar.',
  lona: 'Um tear também tece, com algodão.',
  trapos: '', lampiao: '', pederneira: '', martelo: '', tendaLevar: '', kitReparo: '', lanca: '',
  flecha: 'A oficina da base também faz.',
  oleo: 'A prensa da base também faz.',
  couro: 'De hiena. Derrube uma e tire o couro.',
  ossoLongo: 'Na areia, onde bicho grande morreu.',
  bracoCasco: '', pernaCasco: '',
  semTamara: 'Às vezes cai uma quando se sacode uma tamareira.',
  ovoMae: 'No ninho da Mãe-dos-Cânions. Ela vem atrás.',
  enxofre: 'Raspe os veios amarelos das Cinzas, com a picareta.',
  lodoAzul: 'Na água parada do Verde, perto de Beira-Funda.',
  florNoite: 'No Verde. Só abre no escuro.',
  vidroRaio: 'Na Tempestade, onde o raio cai na areia.',
  salRosa: 'No fundo do Sal Branco, com a picareta.',
  madreperola: 'Nos corais da Baía.',
  areiaCanta: 'A Alvina só enche os frascos nas noites de feira.',
  pluma: 'De ave grande. As pernaltas largam algumas quando fogem.',
  cunhas: 'O dinheiro. É o pagamento do poceiro.',
};
const FORA = { arca: 'na Arca', serraria: 'no Verde', povo: 'no Mar de Dunas' }, PERTO = ['zuleica', 'celeste', 'lauro', 'joana', 'guilda', 'ferrugem'];
const DE = { posto: 'no', pontofinal: 'no', guilda: 'no', ferrugem: 'no', porto: 'no', forte: 'no', ferrovelho: 'no', mosteiro: 'no' };
export const quemVende = id => Object.keys(LUGAR_DA_LOJA).filter(k => LOJAS[k] && LOJAS[k].vende.includes(id)).sort((a, b) => (PERTO.includes(a) ? PERTO.indexOf(a) : 9) - (PERTO.includes(b) ? PERTO.indexOf(b) : 9));
let conhece = () => false; export const poeConhece = f => { conhece = f; };
export function venda(id) {   // as duas lojas mais à mão: as da região do começo e as de onde você já esteve. Longe, só se não houver outro jeito
  const todas = quemVende(id), perto = todas.filter(k => PERTO.includes(k) || conhece(LUGAR_DA_LOJA[k]));
  const l = (perto.length || ACHA[id] ? perto : todas).slice(0, 2).map(k => { const q = LUGAR_DA_LOJA[k]; return LOJAS[k].nome + (PRACA[q] && !LOJAS[k].nome.includes(PRACA[q].nome) ? ', ' + (DE[q] || 'na') + ' ' + PRACA[q].nome : FORA[q] ? ', ' + FORA[q] : ''); });
  return l.length ? (perto.length ? 'À venda: ' : 'Só longe daqui: ') + l.join('; ') + '.' : '';
}
export const onde = id => [ACHA[id], venda(id)].filter(Boolean).join(' ');
