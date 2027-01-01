// A cara de quem você cria: o que dá para escolher em cada raça, as cores, as vozes, de onde a pessoa veio, e como tudo isso vira a
// lista de folhas que o heroi.js monta. Sem tela e sem DOM: a tela é o criacao.js. Os desenhos: sprite-detalhado/cara.py e cara_marcas.py.
// A ordem das listas não muda (o save guarda o número da escolha): coisa nova entra sempre no fim.

// ---------- cores ----------
export const PELES = [['Clara', '#eec3a0', '#bd8868', '#f8dcc4'], ['Rosada', '#dea07c', '#ae6c50', '#f2c6a4'], ['Queimada de sol', '#d08a5c', '#9c5c3c', '#eab086'], ['Média', '#c98e64', '#a06a48', '#e4b48c'],
  ['Dourada', '#c89a58', '#98703c', '#e6c084'], ['Oliva', '#b0905c', '#82683e', '#d0b484'], ['Morena', '#a4683e', '#7a4628', '#c68a5c'], ['Canela', '#8e5634', '#663a22', '#b07650'],
  ['Escura', '#744628', '#50301c', '#965e3a'], ['Cobre escuro', '#6a3a28', '#48261a', '#8c5440'], ['Retinta', '#4c2e20', '#321c14', '#6a4432'], ['Cinza de quem viu o sal', '#b8a494', '#8a7668', '#d6c8ba']];
export const CABELOS_COR = [['Preto', '#2a221f', '#433832', '#191413'], ['Café', '#402a1e', '#5e4230', '#2a1b13'], ['Castanho', '#5e3c22', '#825634', '#43291a'], ['Mel', '#8a5c2c', '#b07e44', '#62401c'],
  ['Loiro', '#c69a4c', '#e6c47a', '#987030'], ['Palha', '#d8c490', '#f0e2ba', '#a89462'], ['Ruivo', '#a4481e', '#cc6c30', '#762e12'], ['Vinho', '#6a2430', '#8e3c48', '#48161f'],
  ['Grisalho', '#7c7872', '#a09c94', '#56524e'], ['Branco', '#bcb8b0', '#dedad2', '#8e8a84'], ['Azul', '#345a84', '#5684b2', '#223c5c'], ['Verde', '#41683e', '#648e5c', '#2a482a']];
export const IRIS = [['Castanho', '#5a3a1c'], ['Mel', '#9a6a28'], ['Âmbar', '#c8862a'], ['Verde', '#4f7a3a'], ['Azul', '#4a7aa8'], ['Cinza', '#8a9298'], ['Violeta', '#7a5aa0'], ['Preto', '#2a1e18']];
export const TINTAS = [['Azul velho', '#24384a'], ['Preto', '#221c1a'], ['Vermelho', '#8e2a22'], ['Ocre', '#b8802c'], ['Branco', '#ded6c2'], ['Verde', '#2f5a40'], ['Roxo', '#54305e'], ['Azul vivo', '#2e6aa0']];
export const MECHAS = [['Roxa', '#7a3c9c', '#a264c4'], ['Vermelha', '#b03026', '#d85a44'], ['Azul', '#2e6ab0', '#5a9ade'], ['Verde', '#3e8a4a', '#6ab872'], ['Branca', '#cfcac0', '#efece4'], ['Dourada', '#c8983c', '#ecc870']];
export const ESCAMAS = [['Musgo', '#7e8e56', '#5a6a3c'], ['Jade', '#3f8a7a', '#235a56'], ['Areia', '#b08a52', '#7c5c34'], ['Carvão', '#4a4a56', '#2e2e38'], ['Ferrugem', '#a0583a', '#6e3826'], ['Sal', '#c6bca8', '#948a78'],
  ['Azul-pedra', '#5c7a86', '#3c545f'], ['Vinho', '#7a3e48', '#522630'], ['Ocre', '#b8943a', '#846622'], ['Folha', '#5c9440', '#3a6428'], ['Noite', '#34406a', '#202844'], ['Rosa-do-sal', '#c08a80', '#90605a']];
export const BARRIGAS = [['Creme', '#c8bc84'], ['Areia', '#e6d6a8'], ['Cinza', '#b8a88c'], ['Laranja', '#d09050'], ['Rosada', '#dcae9c'], ['Escura', '#6c6450']];
export const CRISTAS_COR = [['Brasa', '#a8502e', '#d07a44'], ['Sangue', '#a83a2a', '#dc6440'], ['Ameixa', '#6a3a52', '#96587a'], ['Ouro', '#c8962e', '#eaba4a'], ['Água', '#2e7a8c', '#54aabc'], ['Folha', '#4a7c34', '#76a854'], ['Osso', '#c8bc9c', '#e8dfc4'], ['Carvão', '#3a3638', '#5c565a']];
export const OLHOS_E = [['Âmbar', '#e8bc38'], ['Brasa', '#f06a2a'], ['Folha', '#7ac04a'], ['Água', '#4ac0c8'], ['Gelo', '#cfe0e4'], ['Sangue', '#d03a30'], ['Violeta', '#b07ae0'], ['Cobre', '#c07a3a']];
export const MANCHAS_COR = [['Carvão', '#2c3a2e'], ['Terra', '#5a3826'], ['Areia', '#c8a868'], ['Azul', '#2e4a6c'], ['Ferrugem', '#8a4426'], ['Osso', '#ded4b8'], ['Vinho', '#54242e'], ['Folha', '#3e6a34']];
export const CHAPAS = [['Chapa crua', '#8a8478'], ['Azul', '#5c7484'], ['Vermelha', '#8c3a2c'], ['Limpa', '#b4aa94'], ['Verde de nave', '#5e7656'], ['Amarela de obra', '#c08e30'], ['Preta', '#3c3a3c'], ['Cobre', '#a8643c'],
  ['Branca', '#d2ccbc'], ['Laranja', '#b8622c'], ['Azul-noite', '#36446a'], ['Roxa', '#64486e']];
export const CHAPAS2 = [['Latão', '#a88a5a'], ['Aço', '#8aa0a8'], ['Osso', '#d8c89c'], ['Cobre', '#a86a3c'], ['Carvão', '#4a4644'], ['Vermelha', '#8c3a2c'], ['Verde', '#5e7656'], ['Azul', '#46688a']];
export const LUZES = [['Âmbar', '#ffb43a', '#fff0b8'], ['Azul', '#6fe0ff', '#dcfaff'], ['Verde', '#9cff7a', '#e6ffd8'], ['Vermelha', '#ff5a3c', '#ffd0b8'], ['Branca', '#f4f0e0', '#ffffff'], ['Violeta', '#c88aff', '#f0dcff'], ['Rosa', '#ff8ab8', '#ffe0ec'], ['Ouro', '#ffe04a', '#fffad0']];
export const ENFEITES = [['Latão', '#d9a032'], ['Prata', '#c0c4c8'], ['Cobre', '#b86a3c'], ['Osso', '#dcd0b0'], ['Azul', '#3c78b0'], ['Vermelho', '#b03a2c']];

// ---------- o que dá para escolher ----------
// op: nomes das escolhas (ou cores: [nome, cor, ...]); nada: o que se lê quando a escolha é "não tem"; so: só aparece se
const PASSO = { altura: ['Bem baixa', 'Baixa', 'Um pouco baixa', 'Quase média', 'Média', 'Um pouco alta', 'Alta', 'Bem alta', 'Enorme'], porte: ['Só osso', 'Magro', 'Esguio', 'Leve', 'Médio', 'Cheio', 'Largo', 'Forte', 'Parrudo'] };
export const ABAS = [['raca', 'Raça'], ['corpo', 'Corpo e rosto'], ['cabelo', 'Cabelo'], ['marcas', 'Marcas'], ['antes', 'Antes da corrente']];
export const NOME_ABA = { escamado: { cabelo: 'Crista e queixo' }, casco: { cabelo: 'Topo e grade' } };
const ALT = { id: 'altura', aba: 'corpo', nome: 'Altura', tipo: 'passo', op: PASSO.altura }, LAR = { id: 'porte', aba: 'corpo', nome: 'Porte', tipo: 'passo', op: PASSO.porte };
const COLAR = { id: 'colar', aba: 'marcas', nome: 'No pescoço', nada: 'Nada', op: ['Dente num cordão', 'Contas'] };
const ENF = { id: 'enfCor', aba: 'marcas', nome: 'Cor dos enfeites', tipo: 'cor', op: ENFEITES };
export const OPCOES = {
  humano: [
    { id: 'corpo', aba: 'corpo', nome: 'Corpo', op: ['Homem', 'Mulher'] }, ALT, LAR,
    { id: 'pele', aba: 'corpo', nome: 'Pele', tipo: 'cor', op: PELES },
    { id: 'rosto', aba: 'corpo', nome: 'Rosto', op: ['Oval', 'Quadrado', 'Redondo', 'Fino', 'Comprido', 'Largo'] },
    { id: 'nariz', aba: 'corpo', nome: 'Nariz', op: ['Pequeno', 'Reto', 'Largo', 'Comprido', 'De gancho'] },
    { id: 'boca', aba: 'corpo', nome: 'Boca', op: ['Séria', 'Meio sorriso', 'Cheia', 'Fina', 'Torta'] },
    { id: 'sobr', aba: 'corpo', nome: 'Sobrancelha', op: ['Reta', 'Arqueada', 'Grossa', 'Fina', 'Franzida'] },
    { id: 'olho', aba: 'corpo', nome: 'Olhos', tipo: 'cor', op: IRIS },
    { id: 'idade', aba: 'corpo', nome: 'Idade', op: ['Jovem', 'Já viveu um pouco', 'Já viu muita coisa'] },
    { id: 'cabelo', aba: 'cabelo', nome: 'Cabelo', nada: 'Careca', op: ['Raspado', 'Curto', 'Revolto', 'Espetado', 'Penteado para trás', 'Topete', 'Moicano', 'Black', 'Crespo curto', 'Dreads', 'Duas tranças', 'Uma trança', 'Rabo de cavalo', 'Coque', 'Comprido', 'Chanel', 'Raspado de um lado', 'Nagô'],
      arq: ['raspado', 'curto', 'revolto', 'espetado', 'penteado', 'topete', 'moicano', 'black', 'crespinho', 'dreads', 'trancas', 'tranca', 'rabo', 'coque', 'comprido', 'chanel', 'lado', 'nago'] },
    { id: 'cabCor', aba: 'cabelo', nome: 'Cor', tipo: 'cor', op: CABELOS_COR },
    { id: 'mecha', aba: 'cabelo', nome: 'Mecha', tipo: 'cor', nada: 'Sem mecha', op: MECHAS, so: c => c.cabelo > 1 },
    { id: 'barba', aba: 'cabelo', nome: 'Barba', nada: 'Sem barba', op: ['Por fazer', 'Bigode', 'Cavanhaque', 'Curta', 'Cheia', 'Longa', 'Trançada', 'Suíças'], arq: ['porfazer', 'bigode', 'cavanhaque', 'curta', 'cheia', 'longa', 'trancada', 'suicas'] },
    { id: 'cic', aba: 'marcas', nome: 'Cicatriz', nada: 'Nenhuma', op: ['No olho', 'Na bochecha', 'Na boca', 'Na testa', 'Queimadura', 'Chicote nas costas'] },
    { id: 'tat', aba: 'marcas', nome: 'Tatuagem', nada: 'Nenhuma', op: ['Riscos nos olhos', 'Linhas no queixo', 'Marca na testa', 'Ondas na face', 'Anéis no braço', 'Sol no peito', 'Espinha nas costas', 'Braços cobertos'] },
    { id: 'pin', aba: 'marcas', nome: 'Pintura', nada: 'Nenhuma', op: ['Faixa nos olhos', 'Riscos de guerra', 'Meio rosto', 'Pontos', 'Mão no rosto'] },
    { id: 'tinta', aba: 'marcas', nome: 'Cor da tinta', tipo: 'cor', op: TINTAS, so: c => c.tat > 0 || c.pin > 0 },
    { id: 'sardas', aba: 'marcas', nome: 'Sardas', nada: 'Não', op: ['Sim'] },
    { id: 'orelha', aba: 'marcas', nome: 'Orelha', nada: 'Nada', op: ['Brinco', 'Pendente'] },
    { id: 'rostoEnf', aba: 'marcas', nome: 'No rosto', nada: 'Nada', op: ['Tapa-olho', 'Argola no nariz'] },
    { ...COLAR, op: [...COLAR.op, 'Argola da corrente'] }, ENF],
  escamado: [
    { id: 'corpo', aba: 'corpo', nome: 'Corpo', op: ['Encorpado', 'Esguio'] }, ALT, LAR,
    { id: 'pele', aba: 'corpo', nome: 'Escamas', tipo: 'cor', op: ESCAMAS },
    { id: 'barriga', aba: 'corpo', nome: 'Barriga', tipo: 'cor', op: BARRIGAS },
    { id: 'mancha', aba: 'corpo', nome: 'Manchas', nada: 'Sem manchas', op: ['Listras', 'Pintas', 'Dorso escuro'] },
    { id: 'manCor', aba: 'corpo', nome: 'Cor das manchas', tipo: 'cor', op: MANCHAS_COR, so: c => c.mancha > 0 },
    { id: 'rosto', aba: 'corpo', nome: 'Focinho', op: ['Médio', 'Curto', 'Comprido', 'De bico'] },
    { id: 'olho', aba: 'corpo', nome: 'Olhos', tipo: 'cor', op: OLHOS_E },
    { id: 'cabelo', aba: 'cabelo', nome: 'Crista', nada: 'Sem crista', op: ['Espinhos', 'Barbatana', 'Chifres', 'Chifres de carneiro', 'Dos lados', 'Leque', 'Placas', 'Chifre único'], arq: ['espinhos', 'barbatana', 'chifres', 'carneiro', 'lados', 'leque', 'placas', 'unico'] },
    { id: 'cabCor', aba: 'cabelo', nome: 'Cor', tipo: 'cor', op: CRISTAS_COR },
    { id: 'barba', aba: 'cabelo', nome: 'Queixo', nada: 'Liso', op: ['Barbatana', 'Placas', 'Barbicha'], arq: ['barbatana', 'placas', 'barbicha'] },
    { id: 'cic', aba: 'marcas', nome: 'Cicatriz', nada: 'Nenhuma', op: ['No olho', 'No focinho', 'Na bochecha', 'No alto da cabeça', 'Queimadura', 'Chicote nas costas'] },
    { id: 'pin', aba: 'marcas', nome: 'Pintura', nada: 'Nenhuma', op: ['Faixa nos olhos', 'Riscos no focinho', 'Meio rosto', 'Risco no meio', 'Pontos', 'Anéis no braço', 'Setas no peito', 'Mãos pintadas'] },
    { id: 'tinta', aba: 'marcas', nome: 'Cor da tinta', tipo: 'cor', op: TINTAS, so: c => c.pin > 0 },
    { id: 'orelha', aba: 'marcas', nome: 'Na cabeça', nada: 'Nada', op: ['Argolas', 'Tapa-olho'] }, COLAR, ENF],
  casco: [
    { id: 'corpo', aba: 'corpo', nome: 'Montagem', op: ['De nave', 'De caldeira'] }, { ...ALT }, { ...LAR },
    { id: 'pele', aba: 'corpo', nome: 'Pintura', tipo: 'cor', op: CHAPAS },
    { id: 'barriga', aba: 'corpo', nome: 'Segunda cor', tipo: 'cor', op: CHAPAS2 },
    { id: 'mancha', aba: 'corpo', nome: 'Ferrugem', nada: 'Pouca', op: ['Tomando conta'] },
    { id: 'rosto', aba: 'corpo', nome: 'Visor', op: ['Dois olhos', 'Fenda', 'Um olho', 'Três olhos'] },
    { id: 'olho', aba: 'corpo', nome: 'Luz', tipo: 'cor', op: LUZES },
    { id: 'cabelo', aba: 'cabelo', nome: 'Topo', nada: 'Nada', op: ['Antena', 'Duas antenas', 'Pluma', 'Serra', 'Orelhas', 'Chaminés', 'Farol', 'Engrenagem'], arq: ['antena', 'duas', 'pluma', 'serra', 'orelhas', 'chamines', 'farol', 'engrenagem'] },
    { id: 'cabCor', aba: 'cabelo', nome: 'Cor da pluma', tipo: 'cor', op: CRISTAS_COR, so: c => c.cabelo === 3 || c.cabelo === 4 },
    { id: 'boca', aba: 'cabelo', nome: 'Grade', op: ['Barras', 'Redonda', 'Dentes', 'Máscara'] },
    { id: 'cic', aba: 'marcas', nome: 'Conserto', nada: 'Nenhum', op: ['Solda no rosto', 'Amassado', 'Solda na testa', 'Solda no peito'] },
    { id: 'num', aba: 'marcas', nome: 'Número de série', nada: 'Apagado', op: ['À mostra'] },
    { id: 'pin', aba: 'marcas', nome: 'Desenho', nada: 'Nenhum', op: ['Listra no elmo', 'Listras de perigo', 'Meio rosto', 'Chamas', 'Listras no ombro', 'Listra no peito', 'Braço pintado', 'Caveira'] },
    { id: 'tinta', aba: 'marcas', nome: 'Cor da tinta', tipo: 'cor', op: TINTAS, so: c => c.pin > 0 || c.num > 0 },
    { id: 'orelha', aba: 'marcas', nome: 'Na cabeça', nada: 'Nada', op: ['Fita', 'Corrente'] },
    { id: 'colar', aba: 'marcas', nome: 'No pescoço', nada: 'Nada', op: ['Plaquinha'] }, ENF],
};
// ---------- a voz, de onde veio e por que foi preso (iguais para as três raças) ----------
export const VOZES = [['Grossa', 92, 0.085, 0.35], ['Rouca', 112, 0.08, 1.05], ['Calma', 138, 0.08, 0.5], ['Clara', 172, 0.055, 0.4], ['Fina', 214, 0.05, 0.4], ['Baixinha', 158, 0.07, 1.2]];
// dois saberes começam dois níveis acima; conhece: quem, no mundo, lembra de alguém assim
export const PASSADOS = [
  ['carregador', 'Carregador de caravana', 'Anos levando o peso dos outros. As costas aprenderam.', ['forca', 'resist'], 'Carregar e aguentar'],
  ['cacador', 'Caçador das dunas', 'Sabe esperar, sabe seguir rastro e sabe que o vento entrega.', ['arco', 'furtivo'], 'Arco e andar sem barulho'],
  ['ferreiro', 'Aprendiz de ferreiro', 'Cresceu do lado do fogo, batendo onde mandavam bater.', ['clava', 'forja'], 'Pancada e forja'],
  ['soldado', 'Soldado fugido', 'Aprendeu a segurar a linha. Depois aprendeu a sair dela.', ['lamina', 'bloqueio'], 'Lâmina e defesa'],
  ['curandeiro', 'Ajudante de curandeira', 'Já fechou mais ferida do que abriu. Até agora.', ['cura', 'sobrevive'], 'Curar e sobreviver'],
  ['ladrao', 'Mão leve', 'Nunca levou nada de quem não tinha. Quase nunca.', ['furtivo', 'esquiva'], 'Andar sem barulho e esquivar']];
export const MOTIVOS = [['divida', 'Dívida', 'Uma conta que não era tão grande. Venderam o papel, e o papel era você.'], ['briga', 'Briga', 'Você bateu em quem não podia. Faria de novo.'],
  ['contrabando', 'Contrabando', 'Acharam o fundo falso. Alguém contou onde ficava.'], ['engano', 'Engano', 'Procuravam outra pessoa. Serviu você.'], ['nada', 'Não lembra', 'Uma festa, um copo, uma carroça no escuro. Depois, a corrente.']];
OPCOES.comum = [
  { id: 'voz', aba: 'antes', nome: 'Voz', op: VOZES.map(v => v[0]) }, { id: 'passado', aba: 'antes', nome: 'O que você fazia', op: PASSADOS.map(p => p[1]) }, { id: 'motivo', aba: 'antes', nome: 'Por que te prenderam', op: MOTIVOS.map(m => m[1]) }];

const raca = c => (OPCOES[c.raca] && c.raca !== 'comum' ? c.raca : 'humano');
export const opcoes = c => [...OPCOES[raca(c)], ...OPCOES.comum];
export const visiveis = (c, aba) => opcoes(c).filter(o => o.aba === aba && (!o.so || o.so(c)));
// quantas escolhas (com o "não tem" na frente, quando há)
export const quantas = o => o.op.length + (o.nada ? 1 : 0);
export const nomeDaOp = (o, v) => { const i = o.nada ? v - 1 : v; if (i < 0) return o.nada; const x = o.op[i]; return Array.isArray(x) ? x[0] : x; };
export const corDaOp = (o, v) => { const i = o.nada ? v - 1 : v; return i < 0 ? null : o.op[i][1]; };

const BASE = { humano: { pele: 3, nariz: 1, olho: 0, cabelo: 3, cabCor: 2, altura: 4, porte: 4, voz: 2 }, escamado: { cabelo: 1, altura: 4, porte: 4, voz: 1 }, casco: { cabelo: 1, altura: 4, porte: 4, voz: 0 } };
export function padrao(rc = 'humano') { const c = { raca: OPCOES[rc] && rc !== 'comum' ? rc : 'humano', nome: '' }; return arruma(Object.assign(c, BASE[c.raca])); }
// tudo dentro do que existe (um texto colado por alguém, um save estranho)
export function arruma(c) {
  const d = { raca: raca(c), nome: limpaNome(c.nome) }; if (c.antiga) d.antiga = true; if (c.gratis) d.gratis = true;
  for (const o of opcoes(d)) { const v = Math.floor(+c[o.id]); d[o.id] = v >= 0 && v < quantas(o) ? v : BASE[d.raca][o.id] || 0; }
  return d;
}
export const limpaNome = n => String(n || '').replace(/[^\p{L}\p{M}' -]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 16);

// ---------- sortear ----------
const NOMES = { humano: [['Davi', 'Jonas', 'Caetano', 'Abel', 'Ramiro', 'Tomé', 'Elias', 'Nilo', 'Bastião', 'Raul', 'Zeca', 'Otávio'], ['Lia', 'Rosa', 'Jacira', 'Nara', 'Inês', 'Dalva', 'Ruth', 'Iara', 'Marta', 'Cora', 'Zefa', 'Alma']],
  escamado: [['Vesk', 'Rasha', 'Ossk', 'Tarek', 'Siro', 'Grash', 'Hessa', 'Morr'], ['Ishra', 'Sesha', 'Vasha', 'Nesk', 'Ikka', 'Lissa', 'Orsha', 'Teshi']], casco: [['Sete', 'Parafuso', 'Ferro', 'Martelo', 'Zero-Três', 'Torno', 'Bigorna', 'Ponte'], ['Caldeira', 'Biela', 'Fagulha', 'Válvula', 'Solda', 'Turbina', 'Chapa', 'Rolha']] };
export const nomeAoAcaso = (c, r = Math.random) => { const l = NOMES[raca(c)][c.corpo ? 1 : 0]; return l[Math.floor(r() * l.length)]; };
const RARO = { mecha: 0.18, cic: 0.35, tat: 0.25, pin: 0.2, sardas: 0.25, orelha: 0.3, rostoEnf: 0.15, colar: 0.35, mancha: 0.6, num: 0.5, barba: 0.6 };   // de vez em quando: gente sorteada não pode parecer uma árvore de enfeites
export function sorteia(c, aba = null, r = Math.random) {
  const d = { ...c };
  for (const o of opcoes(d)) {
    if (aba && o.aba !== aba) continue;
    if (o.tipo === 'passo') d[o.id] = Math.round((r() + r() + r()) / 3 * 8);
    else if (o.nada && r() > (RARO[o.id] ?? 0.93)) d[o.id] = 0;
    else d[o.id] = (o.nada ? 1 : 0) + Math.floor(r() * o.op.length);
  }
  if (raca(d) === 'humano') { if (d.corpo === 1 && (!aba || aba === 'cabelo' || aba === 'corpo')) d.barba = 0; if (d.idade === 2 && !aba && r() < 0.6) d.cabCor = 8 + Math.floor(r() * 2); if (!aba && d.cabCor > 9 && r() < 0.7) d.cabCor = Math.floor(r() * 8); }
  if (!aba || aba === 'antes') d.nome = nomeAoAcaso(d, r);
  return d;
}
// quem já vem pronto: quatro de cada raça
const P = (rc, nome, o) => arruma({ ...padrao(rc), nome, ...o });
export const PRONTOS = [
  P('humano', 'Davi', { rosto: 1, cabelo: 3, barba: 1, pele: 3, cabCor: 2, passado: 0 }), P('humano', 'Jacira', { corpo: 1, pele: 8, rosto: 3, boca: 2, sobr: 1, cabelo: 11, cabCor: 0, orelha: 1, olho: 1, altura: 5, voz: 3, passado: 1, motivo: 1 }),
  P('humano', 'Abel', { rosto: 5, nariz: 2, pele: 10, cabelo: 0, barba: 6, cabCor: 9, idade: 2, porte: 8, altura: 7, voz: 0, sobr: 2, passado: 2, motivo: 3 }), P('humano', 'Cora', { corpo: 1, pele: 1, rosto: 2, cabelo: 17, cabCor: 6, mecha: 2, sardas: 1, olho: 3, tat: 2, boca: 1, sobr: 4, voz: 4, altura: 3, porte: 3, passado: 5, motivo: 2 }),
  P('escamado', 'Vesk', { cabelo: 1, pele: 0, passado: 1 }), P('escamado', 'Ishra', { corpo: 1, pele: 1, barriga: 1, mancha: 1, manCor: 3, cabelo: 6, cabCor: 4, olho: 0, orelha: 1, voz: 3, passado: 4, motivo: 3 }),
  P('escamado', 'Morr', { pele: 3, rosto: 2, cabelo: 4, cabCor: 1, barba: 2, olho: 1, cic: 1, altura: 7, porte: 7, voz: 0, passado: 3, motivo: 1 }), P('escamado', 'Nesk', { corpo: 1, pele: 11, rosto: 1, cabelo: 2, cabCor: 2, pin: 5, tinta: 4, olho: 4, altura: 2, voz: 4, passado: 5 }),
  P('casco', 'Sete', { cabelo: 1, num: 1, passado: 0, motivo: 4 }), P('casco', 'Caldeira', { corpo: 1, pele: 2, barriga: 0, rosto: 1, olho: 0, cabelo: 6, boca: 1, mancha: 1, porte: 6, passado: 2, motivo: 1 }),
  P('casco', 'Fagulha', { corpo: 1, pele: 5, barriga: 4, rosto: 2, olho: 1, cabelo: 5, pin: 2, tinta: 1, altura: 2, boca: 0, voz: 4, passado: 5, motivo: 2 }), P('casco', 'Torno', { pele: 10, barriga: 2, rosto: 3, olho: 6, cabelo: 3, cabCor: 1, boca: 3, cic: 3, colar: 1, altura: 6, passado: 3, motivo: 3 })];

// ---------- em texto: curto, para mandar a um amigo ----------
const MARCA = 'RAHAL';
export function texto(c) { const d = arruma(c); return [MARCA, d.raca[0], opcoes(d).map(o => d[o.id].toString(36)).join(''), encodeURIComponent(d.nome)].join('.'); }
export function deTexto(t) {
  const p = String(t || '').trim().split('.'); if (p[0] !== MARCA || p.length < 3) throw new Error('não é um personagem');
  const rc = { h: 'humano', e: 'escamado', c: 'casco' }[p[1]]; if (!rc) throw new Error('não é um personagem');
  const d = padrao(rc), l = opcoes(d); if (p[2].length > l.length || !/^[0-9a-z]+$/.test(p[2])) throw new Error('não é um personagem');
  l.forEach((o, i) => { if (p[2][i] !== undefined) d[o.id] = parseInt(p[2][i], 36); });
  try { d.nome = decodeURIComponent(p[3] || ''); } catch (e) { d.nome = ''; }
  return arruma(d);
}

// ---------- a cara vira folhas ----------
const CORPOS = { humano: ['homem', 'mulher'], escamado: ['lagarto', 'lagarta'], casco: ['cascoa', 'cascob'] };
export const corpoDe = c => CORPOS[raca(c)][c.corpo ? 1 : 0];
export const ela = c => raca(c) !== 'casco' && !!c.corpo;
export const escala = c => [c.porte === undefined || c.porte === 4 ? 1 : 0.90 + c.porte * 0.0275, c.altura === undefined || c.altura === 4 ? 1 : 0.92 + c.altura * 0.01875];   // porte 4 e altura 4: o desenho como é
const arq = (c, id) => { const o = opcoes(c).find(o => o.id === id), v = c[id]; return o && v > 0 && o.arq ? o.arq[v - 1] : null; };
// { corpo, baixo: [o que vai por baixo da roupa], cima: [o que vai por cima], topo: [o que o chapéu esconde], cores }
// '@nome' é uma folha de arte/heroi/cara; '%nome' também, mas é marca: só pinta onde já há pele
export function folhas(c) {
  const rc = raca(c), co = corpoDe(c), b = [], ci = [], tp = [], M = (n, doCorpo) => '%' + (doCorpo ? co : rc) + '_m_' + n, pe = n => '@' + rc + '_' + n;
  const cab = arq(c, 'cabelo'), bar = arq(c, 'barba');
  if (rc === 'humano') {
    if (c.cic === 6) b.push(M('cic6', 1)); if (c.tat > 4) b.push(M('tat' + c.tat, 1)); if (c.colar) b.push(M('colar' + c.colar, 1));
    b.push(pe('rosto' + (c.rosto + 1)));
    if (c.idade) b.push(M('idade' + c.idade)); if (c.sardas) b.push(M('sardas')); if (c.cic === 5) b.push(M('cic5'));
    if (c.pin) b.push(M('pin' + c.pin)); if (c.tat && c.tat < 5) b.push(M('tat' + c.tat)); if (bar === 'porfazer') b.push(M('porfazer'));
    b.push(M('boca' + (c.boca + 1)), M('sobr' + (c.sobr + 1))); if (c.corpo) b.push(M('cilios')); if (c.cic && c.cic < 5) b.push(M('cic' + c.cic));
    if (bar && bar !== 'porfazer') ci.push(pe('barba_' + bar));
    if (cab) { ci.push(pe('cab_' + cab + '_b')); if (!['raspado', 'dreads', 'comprido', 'chanel'].includes(cab)) tp.push(pe('cab_' + cab + '_t')); }
    if (c.orelha) ci.push(pe(['', 'enf_brinco', 'enf_pendente'][c.orelha])); if (c.rostoEnf) ci.push(pe(['', 'enf_tapaolho', 'enf_argolanariz'][c.rostoEnf]));
  } else if (rc === 'escamado') {
    if (c.mancha) b.push(M('manc' + c.mancha, 1)); if (c.cic === 6) b.push(M('cic6', 1)); if (c.pin > 5) b.push(M('pin' + c.pin, 1)); if (c.colar) b.push(M('colar' + c.colar, 1));
    b.push(pe('rosto' + (c.rosto + 1))); if (c.mancha) b.push(M('manc' + c.mancha)); if (c.pin && c.pin < 6) b.push(M('pin' + c.pin)); if (c.cic && c.cic < 6) b.push(M('cic' + c.cic));
    if (bar) ci.push(pe('barba_' + bar)); if (cab) tp.push(pe('cab_' + cab + '_t')); if (c.orelha) ci.push(pe(['', 'enf_argolas', 'enf_tapaolho'][c.orelha]));
  } else {
    if (c.pin > 4) b.push(M('pin' + c.pin, 1)); if (c.mancha) b.push(M('ferr', 1)); if (c.num) b.push(M('num', 1)); if (c.cic === 4) b.push(M('cic4', 1)); if (c.colar) b.push(M('placa', 1));
    b.push(pe('rosto' + (c.rosto + 1))); if (c.pin && c.pin < 5) b.push(M('pin' + c.pin)); if (c.mancha) b.push(M('ferr')); if (c.cic && c.cic < 4) b.push(M('cic' + c.cic)); b.push(pe('boca' + (c.boca + 1)));
    if (cab) tp.push(pe('cab_' + cab + '_t')); if (c.orelha) ci.push(pe(['', 'enf_fita', 'enf_corrente'][c.orelha]));
  }
  return { corpo: co, baixo: b, cima: ci, topo: tp, cores: cores(c) };
}
const mistura = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.substr(i, 2), 16) * (1 - k) + parseInt(b.substr(i, 2), 16) * k).toString(16).padStart(2, '0')).join('');
export function cores(c) {
  const rc = raca(c), m = {}, p = (k, h) => { m[k] = [h, 1]; }, tinta = TINTAS[c.tinta || 0][1]; p('tinta', tinta); p('pintura', tinta); p('enfeite', ENFEITES[c.enfCor || 0][1]);
  if (rc === 'humano') {
    const P = PELES[c.pele], K = CABELOS_COR[c.cabCor], me = c.mecha ? MECHAS[c.mecha - 1] : [0, K[1], K[2]];
    p('pele', P[1]); p('pele_funda', P[2]); p('pele_clara', P[3]); p('iris', IRIS[c.olho][1]); p('labio', mistura(P[2], '#a83a3a', 0.45)); p('cicatriz', mistura(P[3], '#d87c70', 0.35)); p('cicatriz_ponto', mistura(P[2], '#5a2020', 0.5));
    p('cabelo', K[1]); p('cabelo_claro', K[2]); p('cabelo_escuro', K[3]); p('barba', mistura(K[1], K[3], 0.25)); p('barba_clara', K[2]); p('barba_escura', K[3]); p('sobrancelha', mistura(K[1], K[3], 0.6));
    p('mecha', me[1]); p('mecha_clara', me[2]); p('raspado', mistura(P[1], K[1], 0.55));
  } else if (rc === 'escamado') {
    const P = ESCAMAS[c.pele], K = CRISTAS_COR[c.cabCor], O = OLHOS_E[c.olho];
    p('pele', P[1]); p('escamas', P[2]); p('ventre', BARRIGAS[c.barriga][1]); p('crista', K[1]); p('crista_clara', K[2]); p('olho_reptil', O[1]); p('mancha', MANCHAS_COR[c.manCor || 0][1]); p('cicatriz', mistura(BARRIGAS[c.barriga][1], '#e0b0a0', 0.4));
  } else {
    const L = LUZES[c.olho], K = CRISTAS_COR[c.cabCor || 0];
    p('pele', CHAPAS[c.pele][1]); p('chapa', CHAPAS2[c.barriga][1]); p('olho_casco', L[1]); p('olho_casco_claro', L[2]); p('pluma', K[1]); p('pluma_clara', K[2]); p('crista', K[1]); p('crista_clara', K[2]); p('mancha', '#7a4a2c');
  }
  return m;
}
