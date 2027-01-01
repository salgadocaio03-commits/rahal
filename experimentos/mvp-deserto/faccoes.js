// Rahal, mini jogo: pertencer a uma facção (29/12/2026). Cinco chamam gente: a Ferrugem, o Império, a Guilda, os bandidos
// do Covil e os Filhos do Sal. Quem chama é gente que já existe, e só quando a fama está boa. Uma por vez; sair é possível,
// trair sai caro. O posto (três) se lê na roupa (o emblema) e no jeito como falam com você: nunca em barra nem em número.
// Serviço não tem quadro nem lista: você pergunta, contam o que está acontecendo, você vai ou não vai.
// No topo, dá para chamar gente e tomar um lugar (donos.js) e escolher quem fica nele.
// Quem pertence é visto como amigo pelos seus e com cara feia pelo outro lado: isso entra em G.fama (jogo.js), e por ela
// abre portão, baixa preço e muda conversa sem regra nova em cada lugar.
import { LUGAR } from './mundo.js?v=90';
import { ITENS, conta } from './itens.js?v=90';

const PERTO = 'onibus cisterna vila ferrugem pontofinal guilda'.split(' ');
// quem briga nos serviços e quem vem atrás de quem traiu: sempre no fim da lista de quem luta
export const LUTA_FAC = ['espada', 'porrete', 'lanca', 'arco', 'maca'].map((arma, i) => ({ arma, x: 700, y: 3000 + i * 60, nome: 'bandido', grupo: 'servico', vida: 1.25, roupa: { tronco: i % 2 ? 'colete' : 'jaqueta', cabeca: i % 2 ? 'capacete' : 'lenco' } }));
const CARAS = { bandido: ['bandido', ['bandido1', 'bandido2', 'bandido3']], soldado: ['Soldado do Forte', ['soldado']], corrente: ['Correntes', ['corrente_a', 'corrente_b']], morador: ['Morador armado', ['catador', 'ferreiro', 'oleiro']], cacador: ['Caçador de cabeça', ['raspador', 'riscado']] };

export const FAC = {
  ferrugem: { nome: 'a Ferrugem', cor: ['#a8482a', '#d8784a', '#6e2c1c'], postos: ['recruta', 'cabo', 'braço do Forte'], arte: 'guarda_ferrugem', quem: 'Mestre Ruço', inimigo: 'imperio', chama: 'Cabo da Ferrugem',
    convite: ['Você bate feito gente do Forte e ainda paga a conta. Isso é raro.', 'A Ferrugem aceita quem aguenta peso. Aço, cama no Forte, e ninguém encosta em você na estrada. Em troca: nada de contrabando na mochila, e quando eu chamar, você ouve.'],
    entra: ['Estende o braço. Assim. O nó é por fora, para verem de longe.', 'Recruta. Todo mundo começa varrendo.'],
    sobe: [['Me contaram do que você anda fazendo. Tira essa faixa velha. Agora tem broche. Cabo.', 'Cabo pede soldado, se precisar de um. Traz de volta inteiro.'], ['O Senhor da Ferrugem perguntou quem é você. Eu disse: é o braço direito do Forte.', 'Se quiser fincar bandeira em algum lugar, fala comigo. Desta vez eu mando gente.']],
    chamam: [['Recruta.', 'A faixa está torta, recruta.', 'Já varreu hoje?'], ['Cabo.', 'Tudo quieto por aqui, cabo.', 'Cabo! Tem sopa.'], ['Abre passagem!', 'É uma honra.', 'O Forte está com você.']],
    feio: ['Ferrugem...', 'Limpa a bota antes de pisar aqui.'], gente: ['Um soldado seu está ali fora. Bebe pouco e não reclama.'],
    servicos: [
      { t: 'traz', item: 'ferro', n: 8, paga: 70, diz: ['A forja está com fome. Oito pedaços de ferro e ela para de roncar.'], fim: ['Oito. Contei duas vezes, por gosto.'] },
      { t: 'briga', quem: 'bandido', n: 3, paga: 85, diz: ['Tem três sujeitos parando gente {onde}. Dizem que cobram por ordem nossa.', 'Não cobram. Explica isso a eles.'], fim: ['Já soube. Um deles passou por aqui mancando, para pedir desculpa.'] },
      { t: 'leva', paga: 60, diz: ['Leva este papel para um homem nosso {onde}. Não abre. Eu sei quando abrem.'], la: ['Do Ruço? Cadê... está fechado. Bom.', 'Diz que recebi. Só isso.'], fim: ['Ele escreveu de volta: "recebi". Letra horrível.'] },
      { t: 'traz', item: 'lenha', n: 12, paga: 40, diz: ['Lenha. Doze. Ninguém quer buscar lenha, todo mundo quer dormir no quente.'], fim: ['Hoje a forja canta.'] },
      { t: 'briga', quem: 'corrente', n: 3, paga: 110, diz: ['As Correntes estão levando gente {onde}. Terra nossa.', 'Eu não gosto de Escamado, nem desgosto. Mas na minha terra ninguém leva ninguém.'], fim: ['Fizeram bem em correr. Os que correram.'] }] },
  imperio: { nome: 'o Império', cor: ['#d8a63c', '#f4d27a', '#94681e'], postos: ['nome no livro', 'escrivão de campo', 'mão da Arca'], arte: 'dourado', quem: 'O Cobrador do Dízimo', inimigo: 'ferrugem', chama: 'Guarda da Arca',
    convite: ['Seu nome aparece no livro na coluna certa há bastante tempo. Notaram.', 'A Arca abre a porta para quem anota junto. Água limpa, passe, papel com selo. Em troca, o Dízimo em dia. E quando as Correntes passarem com alguém, você não viu.'],
    entra: ['Dourado no braço. Não deixe sujar.', 'A partir de hoje, o seu nome é escrito com tinta, e não a lápis.'],
    sobe: [['Escrivão de campo. Este papel tem selo: mostre e um guarda anda com você.', 'O papel não fala. Não precisa.'], ['A Arca não diz quem manda nela. Mas perguntaram de você, lá de cima.', 'Há lugares sem dono certo. Isso incomoda o livro. Quando quiser corrigir um, fale comigo.']],
    chamam: [['Em ordem?', 'Seu nome está no livro.'], ['Escrivão.', 'Passe, por favor.', 'A água está fresca hoje, escrivão.'], ['Em nome da Arca.', 'A mão da Arca. Abram espaço.', 'Às suas ordens.']],
    feio: ['Lá vem o dourado.', 'Conta as cunhas, que ele está contando também.'], gente: ['O guarda leu o selo, dobrou o papel e já está esperando você.'],
    servicos: [
      { t: 'traz', item: 'sal', n: 14, paga: 80, diz: ['Faltam catorze medidas de sal na coluna do mês. Alguém errou a conta. Não fui eu.'], fim: ['A coluna fechou. Durmo melhor quando fecha.'] },
      { t: 'leva', paga: 75, diz: ['Uma notificação para entregar {onde}. A pessoa sabe do que se trata. Você não precisa saber.'], la: ['...Selo dourado.', 'Está bem. Diga que vou pagar. Diga assim: vou pagar.'], fim: ['"Vou pagar." Anotado.'] },
      { t: 'briga', quem: 'soldado', n: 3, paga: 110, diz: ['Soldados da Ferrugem tomaram um marco nosso {onde}. O marco é uma pedra. Não importa.', 'O livro diz que a pedra é nossa.'], fim: ['A pedra voltou para o livro.'] },
      { t: 'briga', quem: 'bandido', n: 3, paga: 90, diz: ['Alguém roubou um cobrador {onde}. Três pessoas. O dinheiro já foi gasto, eu sei.', 'Não é pelo dinheiro.'], fim: ['Registrado: "resolvido".'] },
      { t: 'traz', item: 'pano', n: 6, paga: 85, diz: ['As cortinas da Galeria. Seis peças de pano. Não ria, eu também não ri.'], fim: ['Vão tingir de branco. Tudo lá vira branco.'] }] },
  guilda: { nome: 'a Guilda', cor: ['#2f6ea8', '#6ea8d8', '#1e4870'], postos: ['ajudante', 'sócio', 'mestre de estrada'], arte: 'caravaneiro', quem: 'Odete', inimigo: 'bandidos', chama: 'Escolta da Guilda',
    convite: ['Os mestres votaram. Eu votei primeiro.', 'A Guilda é isto: bicho mais barato, escolta mais barata, cofre sem taxa. E palavra. Prometeu entregar, entrega. Bandido não gosta da nossa cor, vou logo avisando.'],
    entra: ['Azul no braço. De longe, na areia, é o que se vê primeiro.', 'Ajudante. Eu também fui. Carreguei corda dois anos.'],
    sobe: [['Sócio. Tem broche e tem voto. Voto a gente usa pouco.', 'Se quiser alguém nosso andando do seu lado, é só pedir.'], ['Mestre de estrada. Não tem mais para cima, só mais longe.', 'Se um pedaço de estrada estiver na mão errada, você decide, e a Guilda manda gente.']],
    chamam: [['Ajudante! A corda é ali.', 'Bom dia, ajudante.'], ['Sócio.', 'A carga chegou inteira, sócio.', 'Boa estrada.'], ['Mestre.', 'Conta aquela de novo, mestre.', 'Se o mestre diz que dá, dá.']],
    feio: ['Olha a corzinha da Guilda.', 'Azul vale dinheiro...'], gente: ['Tem uma escolta nossa pronta. Já comeu, já bebeu e já reclamou.'],
    servicos: [
      { t: 'leva', paga: 80, diz: ['Um embrulho pequeno que não coube em caravana nenhuma. É para entregar {onde}.', 'Se eu prometi, está prometido. Agora é você que promete.'], la: ['O embrulho da Odete! Achei que tinha se perdido.', 'Nem amassou. Diz a ela que eu disse isso.'], fim: ['Nem amassou? Ele disse isso? Então foi bem entregue.'] },
      { t: 'traz', item: 'lona', n: 3, paga: 75, diz: ['A tempestade levou três lonas. Lona sem dono é vela, e a gente não é navio.'], fim: ['Cobre a carga primeiro, a gente depois.'] },
      { t: 'briga', quem: 'bandido', n: 3, paga: 95, diz: ['Três estão esperando a próxima caravana {onde}. O mascate viu e deu a volta.', 'Se eles não estiverem lá quando ela passar, melhor para todo mundo.'], fim: ['A caravana passou e nem soube. É o melhor tipo de serviço.'] },
      { t: 'traz', item: 'forragem', n: 6, paga: 55, diz: ['Os bichos comeram a reserva. Seis de forragem, antes que comam a corda.'], fim: ['Escuta. Isso é som de bicho feliz.'] },
      { t: 'briga', quem: 'cacador', n: 3, paga: 105, diz: ['Tem gente vendendo cabeça de caravaneiro {onde}. Cabeça, sim. Alguém compra.', 'Não quero saber quem compra. Quero que parem de vender.'], fim: ['Obrigada. Hoje eu não vou querer conversar.'] }] },
  bandidos: { nome: 'o bando do Covil', cor: ['#2a2628', '#4e484c', '#141213'], postos: ['cria', 'sócio do pedágio', 'braço do Cascalho'], arte: 'bandido2', quem: 'Lua, a atravessadora', inimigo: 'guilda', chama: 'Gente do Covil',
    convite: ['O Cascalho perguntou de você. Ele não pergunta de ninguém.', 'É simples: a estrada paga, a gente divide. Tem onde se esconder e tem quem compre qualquer coisa. O outro lado é que a cidade aprende a sua cara.'],
    entra: ['Pano preto no braço. Na cidade, tira a mão do bolso devagar.', 'Cria do Covil. Pode rir, todo mundo ri.'],
    sobe: [['O Cascalho mandou o broche. Era de um que não precisa mais.', 'Sócio do pedágio. Quer alguém para andar junto? Escolho um que sabe calar.'], ['Você manda, ele assina. Braço do Cascalho. Não conta para ele que eu disse "manda".', 'Se quer um lugar, diz qual. A gente toma.']],
    chamam: [['E aí, cria.', 'Olha a cria do Covil.'], ['Sócio.', 'A parte de hoje foi boa, sócio.'], ['Chefia.', 'É só mandar.', 'Ninguém viu nada, chefia.']],
    feio: ['Segura a bolsa.', 'Pano preto. Passa longe.', 'Eu vi essa cara num cartaz.'], gente: ['Ele está ali no escuro. Não, ali. Isso.'],
    servicos: [
      { t: 'briga', quem: 'soldado', n: 3, paga: 105, diz: ['A Ferrugem pôs três na nossa beirada, {onde}. Atrapalham a contabilidade.'], fim: ['A contabilidade agradece.'] },
      { t: 'traz', item: 'polvora', n: 3, paga: 110, diz: ['Três sacos de pólvora. Não pergunto de onde. Você não pergunta para onde.'], fim: ['Não acende nada aqui perto.'] },
      { t: 'leva', paga: 80, diz: ['Uma caixa para deixar {onde}. Se fizer tique-taque, corre. Brincadeira. Não faz.'], la: ['Da Lua? Põe aí. Devagar. Devagar!', 'Você não me viu.'], fim: ['Chegou inteira? Nenhum tique-taque? Bom.'] },
      { t: 'traz', item: 'erva', n: 4, paga: 90, diz: ['O bar pede erva-de-sal e eu só tenho paciência. Quatro maços.'], fim: ['Seca, cheirosa e fora da lei.'] },
      { t: 'briga', quem: 'cacador', n: 3, paga: 110, diz: ['Uns caçadores de cartaz estão {onde}, perguntando por um dos nossos. Mostrando desenho.', 'O desenho está bom demais.'], fim: ['Trouxe o desenho? Vou pendurar no Covil. Ficou bonito.'] }] },
  fendas: { nome: 'os Filhos do Sal', cor: ['#e4dcc8', '#fbf6ea', '#a89c80'], postos: ['pé no sal', 'parente', 'guarda da água'], arte: 'oru', quem: 'Osha', inimigo: 'imperio', chama: 'Filho do Sal',
    convite: ['O sal já conhece o seu passo.', 'Quem é dos nossos bebe da nossa água, sabe onde ela se esconde, e tem onde sumir quando precisa sumir. A gente só pede uma coisa. Nunca, por preço nenhum, vender alguém às Correntes.'],
    entra: ['Pano branco. No branco, some. É para isso.', 'Pé no sal. Agora aprende a pisar.'],
    sobe: [['Parente. A palavra é essa. Não tem outra maior, mas tem outra mais pesada.', 'Se for longe, leva um dos meninos. Eles veem no escuro o que você ouve.'], ['Cento e quatro trocas de pele, e eu nunca entreguei a água a alguém de fora. Hoje entreguei.', 'Se um lugar ainda tem corrente, diz qual. A gente vai junto.']],
    chamam: [['Pisa leve.', 'Que o sal te guarde.'], ['Parente.', 'Bebeu hoje, parente?'], ['A água canta para você.', 'Senta aqui, conta para os pequenos.']],
    feio: ['Pano branco. Amigo de Escamado.', 'As Correntes pagam por esse aí.'], gente: ['O menino já está na escada. Não faz barulho nem quando ri.'],
    servicos: [
      { t: 'briga', quem: 'corrente', n: 3, paga: 60, diz: ['Três das Correntes montaram pouso {onde}. Com jaula vazia.', 'Jaula vazia não fica vazia.'], fim: ['A jaula virou panela. A Nila já fez a conta.'] },
      { t: 'traz', item: 'lenha', n: 10, paga: 45, diz: ['No sal não nasce árvore. Dez de lenha, e a vila inteira come quente.'], fim: ['Escuta as crianças. É por causa do cheiro.'] },
      { t: 'leva', paga: 55, diz: ['Tem um dos nossos escondido {onde}. Está sozinho há muito tempo. Leva um punhado de sal da porta dele.'], la: ['...Isso é da minha porta.', 'Então ainda não varreram. Obrigado. Obrigado.'], fim: ['Ele chorou? Bom. Quem chora volta.'] },
      { t: 'traz', item: 'trapos', n: 8, paga: 50, diz: ['Os que fogem chegam com o pé aberto. Oito trapos limpos.'], fim: ['Cada um desses é um pé.'] },
      { t: 'briga', quem: 'cacador', n: 3, paga: 70, diz: ['Caçadores de escama {onde}. Vendem para fazer bota.', 'Eu não vou explicar mais do que isso.'], fim: ['A Osha põe sal na sua mão e fecha os dedos.'] }] },
};
const PEDE = [3, 8];   // serviços até o segundo e o terceiro posto
const LUGARES = { acampamento: 'o acampamento do leste', encruzilhada: 'a encruzilhada do leste', tuneis: 'a boca dos túneis', raspagem: 'a Raspagem' };
const QUER = { ferrugem: { acampamento: ['ferrugem', 'moradores'], encruzilhada: ['ferrugem'] }, guilda: { acampamento: ['moradores', 'ferrugem'], encruzilhada: ['ferrugem'], tuneis: ['moradores'] }, bandidos: { acampamento: ['bando'], encruzilhada: ['bando'] }, imperio: { tuneis: ['correntes2'], raspagem: ['correntes'] }, fendas: { raspagem: ['fendas'], tuneis: ['moradores'], acampamento: ['moradores'] } };
const FICA = { ferrugem: 'Guardas da Ferrugem', moradores: 'Famílias sem casa', bando: 'O bando', correntes2: 'As Correntes', correntes: 'As Correntes', fendas: 'Os Filhos do Sal' };

export function criaFaccoes(C) {
  const { G, eu, R, dist, som, aviso, balao, abreFala, escolhas, bandidos, DON } = C;
  const Z = () => G.fac, bolsa = () => eu.corpo.grade, tchau = { txt: 'Até mais', f: () => {} }, um = l => l[R() * l.length | 0];
  const grupo = bandidos.filter(b => b.grupo === 'servico');
  const cenaDe = { acampamento: b => b.n < 4 || b.acamp || b.papel === 'herdeiro', encruzilhada: b => b.papel === 'piquete', raspagem: b => b.grupo === 'raspagem', tuneis: () => false };
  // três que andam com você quando o posto deixa (ou quando vocês tomam um lugar), e quem espera um recado
  const aliados = [0, 1, 2].map(i => C.npc('Soldado', 'andarilho', 600, 2300 + i * 40, { usa: 'aliado', fac: true, n: i, alcance: 105, guarda: true, vidaMax: 1.9, equilMax: 1.4, equil: 1.4, comVoce: true, corpo: C.corpoDeGuarda(['lanca', 'espada', 'porrete'][i], i ? 'lenco' : 'capacete'), oculto: true }));
  const contato = C.cid('contato', 'Alguém à espera', 'andarilho', 600, 2440, { oculto: true, alcance: 125 });
  C.gente.push(...aliados, contato); C.cidadaos.push(contato);

  const nova = () => ({ q: null, p: 0, s: 0, serv: null, ult: 0, mau: 0, dizimo: 0, parte: 0, com: 0, comDe: 0, toma: null, tomou: [], traiu: {}, saiu: {}, caca: 0, soube: 0 });
  function comeca(d) { G.fac = { ...nova(), ...(d ? JSON.parse(JSON.stringify(d)) : {}) }; cena = null; for (const b of grupo) if (!b.oculto) C.sai(b); for (const a of aliados) a.oculto = true; contato.oculto = true; if (Z().serv && Z().serv.t === 'briga') Z().serv.feito = Z().serv.feito || 0; }
  const dados = () => Z();
  let cena = null;   // o que está de pé no mundo agora: { t: 'briga' | 'toma' | 'caca', l: [quem luta] }

  // ---------- o que o resto do jogo pergunta ----------
  const e = (g, p = 1) => !!Z() && Z().q === g && Z().p >= p;
  const escondido = () => C.mascara() || ['mantoB', 'fardaF', 'couracaD', 'roupaCriado'].includes((eu.corpo.eq.tronco || {}).id);
  // a fama que os outros enxergam em você
  function fama(g, v) {
    const z = Z(); if (!z || !z.q || escondido()) return v;
    if (z.q === g) return Math.max(v, z.p >= 2 ? 0.78 : 0.5);
    if (FAC[z.q].inimigo === g || z.q === 'fendas' && g === 'imperio' || z.q === 'bandidos' && g === 'moradores') return Math.min(v, z.p >= 3 ? -0.2 : 0.1);
    return v;
  }
  const emblema = () => (Z() && Z().q && !escondido() ? { camada: 'emblema' + Z().p, cor: FAC[Z().q].cor } : null);
  const posto = g => (e(g) ? FAC[g].postos[Z().p - 1] : null);
  const preco = (g, n) => (e(g) ? Math.round(n * [0, 0.85, 0.75, 0.65][Z().p]) : n);
  // o que você fez contra os seus (toda perda de fama com eles passa por aqui)
  function mexeu(g, d) { const z = Z(); if (!z || z.q !== g || d >= 0 || escondido()) return; z.mau -= d; if (z.mau > 0.45) expulsa(); }
  function expulsa(txt) {
    const z = Z(), g = z.q; if (!g) return; fimServico(); recolhe(); z.traiu[g] = G.dia; z.q = null; z.p = z.s = z.mau = 0; z.toma = null; z.com = 0; G.rep[g] = Math.min(G.rep[g], -0.45);
    som.nao(); aviso(txt || 'Alguém arranca o pano do seu braço. Você não é mais dos deles.', 4.5); C.lembra('Deixei de ser ' + { ferrugem: 'da Ferrugem', imperio: 'do Império', guilda: 'da Guilda', bandidos: 'do Covil', fendas: 'dos Filhos do Sal' }[g] + '. Não foi por vontade minha.');
  }
  function vendeuGente() { if (e('fendas')) expulsa('A notícia chega antes de você. Ninguém das Fendas vai olhar na sua cara de novo.'); }

  // ---------- a conversa com quem chama ----------
  const aberto = g => { const z = Z(), t = z.traiu[g]; return G.rep[g] >= 0.4 && !(t && G.dia - t < 25); };
  function opcoes(g, volta) {
    const z = Z(), f = FAC[g]; if (!z || escondido()) return [];
    if (z.q === g) return [...servico(g, volta), ...regalias(g, volta), { txt: 'Devolver o pano do braço', f: () => sai(g, volta) }];
    if (z.q) return z.p >= 2 && FAC[z.q].inimigo === g && G.rep[g] > -0.6 ? [{ txt: 'Contar o que sabe sobre ' + FAC[z.q].nome, info: 'não tem volta', f: () => trai(g, volta) }] : [];
    return aberto(g) ? [{ txt: z.saiu[g] ? 'Voltar a usar o pano' : 'Ouvir uma proposta', f: () => abreFala(f.quem, z.saiu[g] ? ['O pano ficou guardado. Eu sabia que ia ficar pouco tempo guardado.'] : f.convite, () => escolhas(f.quem, [
      { txt: 'Aceitar', f: () => entra(g, volta) }, { txt: 'Agora não', f: () => abreFala(f.quem, ['Está bem. A porta não sai do lugar.'], volta) }])) }] : [];
  }
  function entra(g, volta) {
    const z = Z(); Object.assign(z, { q: g, p: 1, s: z.saiu[g] ? Math.min(3, z.saiu[g].s || 0) : 0, mau: 0, serv: null, ult: 0, dizimo: G.dia, parte: G.dia, com: 0 }); if (z.saiu[g]) z.s = Math.min(z.s, PEDE[0] - 1); delete z.saiu[g];
    som.achou(); C.fato('entrou_' + g); C.lembra('Agora uso no braço a cor d' + FAC[g].nome + '.'); abreFala(FAC[g].quem, FAC[g].entra, volta);
  }
  function sai(g, volta) {
    escolhas(FAC[g].quem, [{ txt: 'Devolver', info: 'dá para voltar um dia', f: () => { const z = Z(); fimServico(); recolhe(); z.saiu[g] = { s: z.s, d: G.dia }; Object.assign(z, { q: null, p: 0, s: 0, mau: 0, toma: null, com: 0 }); C.mudaFama(g, -0.1); som.menu(); C.lembra('Devolvi o pano. Saí pela porta da frente.');
      abreFala(FAC[g].quem, ['Dobrado e limpo. Pouca gente devolve assim.', 'Vai com calma.']); } }, { txt: 'Ficar com ele', f: volta }]);
  }
  function trai(g, volta) {
    const z = Z(), de = z.q, f = FAC[g];
    escolhas(f.quem, [{ txt: 'Contar tudo (cento e cinquenta cunhas)', f: () => {
      fimServico(); recolhe(); z.traiu[de] = G.dia; delete z.saiu[de]; G.rep[de] = -0.8; Object.assign(z, { q: null, p: 0, s: 0, mau: 0, toma: null, com: 0, caca: G.dia + 2 }); eu.corpo.cunhas += 150; som.moeda(); C.mudaFama(g, 0.35); C.fato('traiu'); C.lembra('Contei o que sabia d' + FAC[de].nome + '. Pagaram bem. Ninguém me olhou nos olhos.');
      abreFala(f.quem, ['Nomes, horas, caminhos... Vale cada cunha.', 'Agora me escuta: quem vende um, vende dois. Eu também vou dormir de olho aberto. E eles vão mandar gente atrás de você.']); } }, { txt: 'Ficar calado', f: volta }]);
  }

  // ---------- os serviços ----------
  const S = () => { const s = Z().serv; return s && FAC[Z().q] ? FAC[Z().q].servicos[s.i] : null; };
  const rosa = (a, b) => ['a leste', 'a sudeste', 'ao sul', 'a sudoeste', 'a oeste', 'a noroeste', 'ao norte', 'a nordeste'][(Math.round(Math.atan2(b.y - a.y, b.x - a.x) / 0.7854) + 8) % 8];
  const DE = { onibus: 'do Posto 7', cisterna: 'da Cisterna', vila: 'da Vila do Trilho', ferrugem: 'do Posto da Ferrugem', pontofinal: 'do Ponto Final', guilda: 'do Posto da Guilda' };
  function lugar() {   // um canto aberto, longe o bastante para ser viagem e perto de um lugar que você sabe achar
    const op = PERTO.filter(k => LUGAR[k] && C.conhecido(LUGAR[k]) && dist(LUGAR[k], eu) > 3500), k = op.length ? um(op) : 'ferrugem', l = LUGAR[k], p = C.lugarAberto(l, 2300, 3300) || { x: l.x + 2600, y: l.y + 500 };
    return { x: Math.round(p.x), y: Math.round(p.y), txt: rosa(l, p) + ' ' + DE[k] + ', meia hora a pé' };
  }
  const troca = (l, onde) => l.map(t => t.replace('{onde}', onde));
  function servico(g, volta) {
    const z = Z(), f = FAC[g], s = z.serv, q = S();
    if (s) {
      if (q.t === 'traz') { const tem = conta(bolsa(), q.item); return [{ txt: 'Entregar: ' + ITENS[q.item].nome.toLowerCase(), off: tem < q.n, porque: 'Ainda falta.', info: tem < q.n ? 'pediram ' + C.extenso(q.n) : '', f: () => { C.tira(bolsa(), q.item, q.n); pronto(g, volta); } }, desiste(g, volta)]; }
      if (s.feito) return [{ txt: 'Contar como foi', f: () => pronto(g, volta) }];
      return [{ txt: 'Perguntar de novo onde é', f: () => abreFala(f.quem, troca(q.diz, s.o.txt), volta) }, desiste(g, volta)];
    }
    return [{ txt: 'Perguntar se falta gente', f: () => {
      if (g === 'imperio' && G.dia - z.dizimo >= 7) { const n = Math.max(10, Math.round(eu.corpo.cunhas * 0.08)); return abreFala(f.quem, ['Antes: faz uma semana. O Dízimo.'], () => escolhas(f.quem, [{ txt: 'Pagar (' + n + ' cunhas)', off: eu.corpo.cunhas < n, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= n; z.dizimo = G.dia; som.moeda(); abreFala(f.quem, ['Anotado.'], volta); } }, { txt: 'Depois', f: () => { z.mau += 0.06; volta(); } }])); }
      if (g === 'ferrugem' && C.contrabando().length) { z.mau += 0.05; return abreFala(f.quem, ['O que é isso na sua mochila? Não, não me conta.', 'Some com isso. Depois a gente conversa.'], volta); }
      if (z.ult === G.dia) return abreFala(f.quem, ['Por hoje, não. Descansa.'], volta);
      let i; do i = R() * f.servicos.length | 0; while (i === z.antes); const v = f.servicos[i], o = v.t === 'traz' ? { txt: '' } : lugar();
      abreFala(f.quem, troca(v.diz, o.txt), () => escolhas(f.quem, [{ txt: 'Eu vou', f: () => { z.serv = { i, t: v.t, o, d: G.dia, feito: 0 }; z.antes = i; abreFala(f.quem, [um(['Sem pressa. Mas sem demora.', 'Vai bebendo água.', 'Volta inteiro.'])]); } }, { txt: 'Hoje não', f: volta }]));
    } }];
  }
  const desiste = (g, volta) => ({ txt: 'Dizer que não vai dar', f: () => { fimServico(); Z().ult = G.dia; Z().mau += g === 'guilda' ? 0.12 : 0.04; C.mudaFama(g, g === 'guilda' ? -0.06 : -0.02); abreFala(FAC[g].quem, [g === 'guilda' ? 'Você prometeu. Eu também tinha prometido, em cima da sua promessa.' : 'Pelo menos veio dizer.'], volta); } });
  function fimServico() { if (cena && cena.t === 'briga') { for (const b of cena.l) if (!b.caido) C.sai(b); cena = null; } contato.oculto = true; Z().serv = null; }
  function pronto(g, volta) {
    const z = Z(), f = FAC[g], q = S(); z.ult = G.dia; z.s++; z.mau = Math.max(0, z.mau - 0.08); fimServico(); eu.corpo.cunhas += q.paga; som.moeda(); C.mudaFama(g, 0.07);
    abreFala(f.quem, q.fim, () => (z.p < 3 && z.s >= PEDE[z.p - 1] ? sobe(g, volta) : volta()));
  }
  function sobe(g, volta) { const z = Z(), f = FAC[g]; z.p++; som.missao(); C.lembra('Subi: agora me chamam de ' + f.postos[z.p - 1] + '.'); C.fato('subiu'); abreFala(f.quem, f.sobe[z.p - 2], volta); }

  // ---------- o que só ela dá ----------
  function regalias(g, volta) {
    const z = Z(), f = FAC[g], l = [];
    if (z.p >= 2) l.push(z.com > G.dia || aliados.some(a => !a.oculto) ? { txt: 'Dispensar quem anda com você', f: () => { recolhe(); z.com = 0; abreFala(f.quem, ['Já vai voltando. Conhece o caminho.'], volta); } }
      : { txt: 'Pedir alguém para andar com você', off: !!z.comDe && G.dia - z.comDe < 5, porque: 'O último ainda está descansando.', f: () => { z.com = G.dia + 3; z.comDe = G.dia; abreFala(f.quem, f.gente); } });
    if (g === 'bandidos') l.push({ txt: 'Pegar a sua parte do pedágio', off: G.dia - z.parte < 3, porque: 'Ainda não juntou.', f: () => { const n = Math.round(C.pedagios() * [0, 14, 24, 36][z.p] * Math.min(2, (G.dia - z.parte) / 3)); z.parte = G.dia; eu.corpo.cunhas += n; som.moeda(); abreFala(f.quem, [n ? 'Um para o Cascalho, um para mim, um para você. Eu conto em voz alta para não dar briga.' : 'Ninguém pagou nada. Alguém anda derrubando os nossos na estrada.'], volta); } });
    if (g === 'fendas') l.push({ txt: 'Sumir uns dias', info: 'dois dias escondido', off: z.sumiu && G.dia - z.sumiu < 8, porque: 'Quem some demais não volta.', f: () => { z.sumiu = G.dia; z.caca = 0; for (const k of Object.keys(z.traiu)) if (G.rep[k] < -0.4) G.rep[k] = -0.4; for (const k of ['imperio', 'moradores', 'ferrugem']) if (G.rep[k] < -0.15) G.rep[k] = Math.min(-0.15, G.rep[k] + 0.25); C.some(48); C.lembra('Passei dois dias onde ninguém procura. Lá em cima, esqueceram um pouco de mim.'); } });
    if (g === 'fendas') l.push({ txt: 'Perguntar da água escondida', f: () => { const a = C.aguaBoa(); C.descobre(a.x, a.y, 420); som.pagina?.(); abreFala(f.quem, ['A água anda. Hoje ela está ' + C.rumo(a) + '.', 'Põe a mão na areia antes de cavar. Se estiver fria, é ali.'], volta); } });
    if (g === 'imperio') l.push({ txt: 'Pedir um passe', off: conta(bolsa(), 'passe') > 0, porque: 'Você já tem um.', f: () => { C.da('passe'); abreFala(f.quem, ['Com selo. Se perder, eu escrevo outro. Se vender, eu escrevo o seu nome.'], volta); } });
    if (z.p >= 3) l.push(tomar(g, volta));
    return l;
  }
  function podeTomar(g) {
    return Object.entries(QUER[g]).filter(([k, novos]) => { const d = G.donos.l[k].dono; return !novos.includes(d) && !(g === 'imperio' && d === 'correntes') && !(k === 'tuneis' && d === 'correntes') && !(g === 'imperio' && d === 'correntes2'); }).map(([k]) => k);
  }
  const tomar = (g, volta) => (Z().toma ? { txt: 'Desistir do que combinaram', f: () => { recolhe(); Z().toma = null; abreFala(FAC[g].quem, ['Aviso o pessoal. Eles vão fingir que não ficaram aliviados.'], volta); } } : { txt: 'Chamar gente para tomar um lugar', f: () => {
    const l = podeTomar(g); if (!l.length) return abreFala(FAC[g].quem, ['Olha o mapa. O que a gente queria já está com quem a gente queria.', 'Aproveita. Isso dura pouco.'], volta);
    escolhas(FAC[g].quem, [...l.map(k => ({ txt: LUGARES[k][0].toUpperCase() + LUGARES[k].slice(1), f: () => { Z().toma = { k, d: G.dia }; abreFala(FAC[g].quem, ['Três dos nossos vão. Esperam na beira, do lado de onde você chegar.', 'Quando você andar, eles andam. Quando acabar, você diz quem fica.']); } })), { txt: 'Voltar', f: volta }]);
  } });

  // ---------- quem anda com você ----------
  function veste(a) {
    const f = FAC[Z().q], arte = { imperio: 'dourado', ferrugem: 'guarda_ferrugem', guilda: 'escolta', bandidos: ['bandido1', 'bandido2', 'bandido3'][a.n], fendas: 'pequi' }[Z().q]; a.arte = arte; a.nome = f.chama;
  }
  function chamaAliados(n, p) {
    const f = p || C.fora(); aliados.forEach((a, i) => { if (i >= n) { a.oculto = true; return; } veste(a); const v = C.perto(f.x + (i - 1) * 90, f.y + (i % 2) * 60) || f; Object.assign(a, { x: v.x, y: v.y, sub: false, vai: 0, comVoce: true, oculto: false, caido: false, vida: 1, estado: 'livre', acao: null, st: {}, vx: 0, vy: 0, alvoLuta: null, posto: { x: v.x, y: v.y, ang: 0 }, ia: null, guia: null }); });
  }
  function recolhe() { for (const a of aliados) a.oculto = true; if (cena && cena.t !== 'briga') { for (const b of cena.l) if (b.grupo === 'servico' && !b.caido) C.sai(b); cena = null; } }
  function anda(a, dt) {   // sem ninguém para bater: atrás de você, dando a volta em parede como os seus companheiros
    a.posto.x = a.x; a.posto.y = a.y;
    if (!a.comVoce || eu.sub || a.vai) { a.anda = false; return C.anda(a, 0, 0, dt); }   // você entrou: ele fica na porta
    const lado = [[-110, 60], [110, 70], [0, 130]][a.n], [tx, ty] = C.guia(a, eu.x + lado[0], eu.y + lado[1], dt), dx = tx - a.x, dy = ty - a.y, d = Math.hypot(dx, dy) || 1, v = d < 34 ? 0 : d > 240 || eu.correndo ? 214 : 100;
    a.agachado = eu.agachado && d < 260; a.anda = v > 0; C.anda(a, dx / d * v, dy / d * v * 0.78, dt); a.vida = Math.min(1, a.vida + 0.01 * dt);
  }
  const alcanca = a => { if (!a.comVoce || a.vai || eu.sub || a.caido || dist(a, eu) < 2300) return; const p = C.fora(), v = C.perto(p.x, p.y) || p; Object.assign(a, { x: v.x, y: v.y, guia: null }); };   // ficou longe demais: volta a aparecer pela beirada
  const guardas = () => aliados.filter(a => !a.oculto);

  // ---------- quem luta contra ----------
  function poe(quem, n, p) {
    const [nome, artes] = CARAS[quem], l = grupo.slice(0, n);
    l.forEach((b, i) => { const v = C.perto(p.x + [0, -130, 140, -50, 70][i], p.y + [0, 60, 80, -110, 150][i]) || p; C.ergue(b, v.x, v.y); b.nome = nome; b.arte = artes[i % artes.length]; b.casa = { x: v.x, y: v.y }; b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), quem === 'cacador' ? 1 : 0); b.dorme = false; b.irritado = true; b.quemE = quem; });
    return l;
  }
  function inimigosDe(k) {   // quem segura o lugar agora: os que já moram lá, ou gente posta para isso
    const o = C.onde[k], l = bandidos.filter(b => cenaDe[k](b) && !b.caido && !b.oculto && !b.sub);
    for (const n of [...DON.civis, ...DON.guardas]) if (!n.oculto && dist(n, o) < 1400) n.oculto = true;   // quem mora lá correu; se não der certo, volta (arruma, em donos.js)
    if (l.length) { for (const b of l) b.irritado = true; return l; }
    const d = G.donos.l[k].dono; return poe({ ferrugem: 'soldado', moradores: 'morador', fendas: 'morador', correntes: 'corrente', correntes2: 'corrente' }[d] || 'bandido', 4, { x: o.x, y: o.y + 140 });
  }
  function venceu() {
    const z = Z(), g = z.q, k = z.toma.k, novos = QUER[g][k], a = guardas().find(a => !a.caido) || aliados[0], poeQuem = n => {
      DON.toma(k, n, 0.9); G.donos.l[k].sabe = n; if (k === 'raspagem' && n === 'fendas' && !G.fendas.canta) C.paraBomba();
      z.tomou.push(k); z.toma = null; z.s++; C.mudaFama(g, 0.15); if (n === 'moradores') C.mudaFama('moradores', 0.12); som.missao(); C.fato('tomou'); C.lembra('Tomamos ' + LUGARES[k] + '. Quem fica: ' + FICA[n].toLowerCase() + '. A escolha foi minha.'); aviso('Quando você voltar, vai estar diferente.', 3.5); cena = null; for (const q of aliados) q.vai = G.t + 25;
    };
    abreFala(a.nome, ['Acabou. Ninguém de pé, a não ser a gente.', 'E agora? Quem fica com isto?'], () => escolhas(a.nome, novos.map(n => ({ txt: FICA[n], f: () => poeQuem(n) }))));
  }

  // ---------- por quadro ----------
  let tic = 0, saudou = 20;
  const some = (b, d) => dist(b, eu) > d && !C.naTela(b);
  function passo(dt) {
    const z = Z(); if (!z) return; if ((tic -= dt) > 0) return; tic = 0.4;
    for (const a of aliados) if (!a.oculto && a.vai && G.t > a.vai && !C.naTela(a)) { a.oculto = true; a.vai = 0; }
    if (z.com && G.dia >= z.com && guardas().length && !z.toma) { const a = guardas()[0]; if (C.naTela(a)) balao(a, 'Meus dias acabaram. Boa estrada.', 3, 0); z.com = 0; a.vai = G.t + 4; }
    if (z.com > G.dia && !z.toma && !eu.sub && !eu.caido && !G.evento && aliados[0].oculto) chamaAliados(1);
    for (const a of guardas()) alcanca(a);
    const s = z.serv, q = S(), cala = eu.caido || G.evento || G.fala || G.menu;
    if (s && !eu.sub && !s.feito) {
      const d = s.o.x ? dist(s.o, eu) : 1e9;
      if (q.t === 'leva') { const on = d < 2200; if (on && contato.oculto) { Object.assign(contato, { ...(C.perto(s.o.x, s.o.y) || s.o), oculto: false, sub: false, arte: FAC[z.q].arte, caido: false }); } else if (!on && !contato.oculto) contato.oculto = true; }
      if (q.t === 'briga') {
        if (!cena && d < 2300 && d > 1500) cena = { t: 'briga', l: poe(q.quem, q.n, s.o) };
        else if (cena && cena.t === 'briga') { if (cena.l.every(b => b.caido || b.oculto || b.cativo)) { s.feito = 1; cena = null; som.achou(); C.lembra('O serviço está feito. Falta contar.'); } else if (d > 3400 && cena.l.every(b => some(b, 1700))) { for (const b of cena.l) if (!b.caido) C.sai(b); cena = null; } }
      }
    }
    if (z.toma && !eu.sub) {
      const o = C.onde[z.toma.k], d = dist(o, eu);
      if (!cena && d < 2600 && d > 1550 && !cala) { chamaAliados(3); cena = { t: 'toma', l: inimigosDe(z.toma.k), k: z.toma.k }; const a = aliados[0]; balao(a, um(['Chegou. A gente estava esperando.', 'É ali. Você na frente.', 'Diz quando.']), 3, 0.4); }
      else if (cena && cena.t === 'toma') {
        if (cena.l.every(b => b.caido || b.oculto || b.cativo)) { if (!cala && d < 2200) venceu(); }
        else if (d > 4200 || eu.caido) { recolhe(); z.toma = null; aviso('Os seus se espalham na areia. Fica para outro dia.', 3.5); }
      }
    }
    // quem traiu, e quem é do Covil, tem gente atrás de vez em quando
    if (z.caca && G.dia >= z.caca && !cena && !cala && !eu.sub && !s && C.podeVir()) { const a = R() * 6.283, p = C.perto(eu.x + Math.cos(a) * 1500, eu.y + Math.sin(a) * 1100); if (p) { cena = { t: 'caca', l: poe('cacador', 3, p) }; for (const b of cena.l) Object.assign(b, { ia: 'luta', viu: 1.4, alvoLuta: eu, cobraVez: true }); z.vezes = (z.vezes || 0) + 1; z.caca = z.q === 'bandidos' ? G.dia + 9 : z.vezes < 3 ? G.dia + 6 : 0; if (!z.caca) z.vezes = 0; } }
    if (cena && cena.t === 'caca' && cena.l.every(b => b.caido || b.oculto || b.cativo || some(b, 2300))) { for (const b of cena.l) if (!b.caido && !b.oculto) C.sai(b); cena = null; }
    // como falam com você
    if (z.q && !cala && G.t > saudou && !escondido()) {
      const p = C.gente.find(p => !p.oculto && !p.caido && !!p.sub === !!eu.sub && dist(p, eu) < 230 && !p.fac && C.de(p)); if (!p) return; const g = C.de(p);
      if (g === z.q) { saudou = G.t + 35; balao(p, um(FAC[g].chamam[z.p - 1]), 2.4, 0); } else if (g === FAC[z.q].inimigo || z.q === 'bandidos' && g === 'moradores') { saudou = G.t + 50; if (R() < 0.7) balao(p, um(FAC[z.q].feio), 2.6, 0); }
    }
  }
  function caiu(b, por) {
    if (b.grupo !== 'servico' || !(por === eu || C.meus(por))) return;
    const m = { bandido: ['bandidos', -0.03], soldado: ['ferrugem', -0.06], corrente: ['imperio', -0.04], morador: ['moradores', -0.06] }[b.quemE]; if (m) C.mudaFama(...m); if (b.quemE === 'corrente') C.confia(0.05);
  }
  function dia() { const z = Z(); z.mau = Math.max(0, z.mau - 0.03); if (z.q === 'bandidos' && !z.caca) z.caca = G.dia + 5 + (R() * 5 | 0); }
  function pula() { const z = Z(); if (z.com && G.dia >= z.com && !z.toma) { for (const a of aliados) a.oculto = true; z.com = 0; } }
  function boato() { const z = Z(); if (!z.tomou.length || z.soube === G.dia || R() > 0.4) return null; z.soube = G.dia; const k = z.tomou[z.tomou.length - 1]; return ['Tomaram ' + LUGARES[k] + '. Não foi o vento, dessa vez: foi gente com nome.', 'Dizem que quem escolheu o dono novo estava com a roupa rasgada e nem sentou para descansar.']; }

  function fala(c) {
    if (c === contato) {
      const s = Z().serv, q = S(); if (!s || q.t !== 'leva') return abreFala(c.nome, ['...']);
      if (s.feito) return abreFala(c.nome, ['Você ainda está aqui? Então eu é que vou.']);
      s.feito = 1; som.cata(); return abreFala(c.nome, q.la);
    }
    if (c.usa === 'aliado') return escolhas(c.nome, [c.comVoce ? { txt: 'Espera aqui', f: () => { c.comVoce = false; balao(c, 'Fico.', 2, 0); } } : { txt: 'Vem comigo', f: () => { c.comVoce = true; balao(c, 'Vamos.', 2, 0); } }, { txt: 'Pode voltar para casa', f: () => { c.vai = G.t + 3; if (!Z().toma) Z().com = 0; balao(c, 'Às ordens.', 2, 0); } }, tchau]);
  }
  const rotulo = c => (c.usa === 'aliado' ? 'Falar com ' + c.nome.toLowerCase() : c === contato ? 'Falar com quem espera' : null);
  const usa = c => (c.usa === 'aliado' ? (fala(c), true) : false);
  return { comeca, dados, passo, dia, pula, boato, opcoes, fala, rotulo, usa, e, fama, emblema, posto, preco, mexeu, caiu, vendeuGente, guardas, anda, aliados, contato, grupo, entra, expulsa, cena: () => cena, podeTomar, venceu, sobe, FAC, tira: b => b.grupo === 'servico' };
}
