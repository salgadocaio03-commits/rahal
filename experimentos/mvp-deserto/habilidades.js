// Rahal, mini jogo: a evolução do personagem (v67). Tudo sobe fazendo, do nível 1 ao 30: nada de pontos, de escolha em
// menu ou de trava. Nos níveis 8, 16 e 25 o corpo aprende uma coisa que se sente (MARCOS). Quem anda com você também aprende.
// Aqui moram a tabela, o ritmo e as regras pequenas; o golpe, a loja e a obra perguntam por HAB.sabe(habilidade, marco).
// G.treino guarda os níveis (com fração). G.hab guarda o resto: o que os outros aprenderam, o pano pela metade, o prato quente.
import { ITENS, conta, tira, sorteia, guardaIt } from './itens.js?v=70';

export const TREINO = {
  forca: ['Força', 'atr', 'Sobe carregando peso perto do limite, minerando e batendo com clava.', 'Mais carga na mochila e golpes mais fortes.'],
  agil: ['Agilidade', 'atr', 'Sobe rolando e correndo.', 'Anda mais rápido e rolar cansa menos.'],
  resist: ['Resistência', 'atr', 'Sobe apanhando e correndo sem fôlego.', 'Mais vida e o fôlego volta mais rápido.'],
  lamina: ['Lâminas', 'hab', 'Sobe acertando com faca, facão ou espada.', 'Mais dano com lâminas.'],
  lanca: ['Lanças', 'hab', 'Sobe acertando com lança.', 'Mais dano com lanças.'],
  clava: ['Clavas', 'hab', 'Sobe acertando com porrete ou marreta.', 'Mais dano com clavas.'],
  arco: ['Arco', 'hab', 'Sobe acertando flechas.', 'Flechas mais fortes.'],
  arremesso: ['Arremesso', 'hab', 'Sobe acertando pedra de funda, dardo, boleadeiras e arpão solto.', 'O que sai da mão chega mais forte.'],
  bloqueio: ['Bloqueio', 'hab', 'Sobe segurando golpes no bloqueio e aparando.', 'Bloquear cansa menos e a janela do aparo cresce.'],
  esquiva: ['Esquiva', 'hab', 'Sobe rolando por baixo de um golpe.', 'Rolar cansa menos.'],
  furtivo: ['Furtividade', 'hab', 'Sobe andando agachado perto de quem não te viu e batendo pelas costas.', 'Agachado, demoram mais para te ver.'],
  sobrevive: ['Sobrevivência', 'hab', 'Sobe andando longe de tudo, no sol, no frio e na tempestade, e colhendo.', 'A sede e o frio pesam menos.'],
  cura: ['Cura', 'hab', 'Sobe enfaixando, pondo tala, costurando e passando remédio em ferida de verdade.', 'Enfaixar é mais rápido e fecha mais.'],
  cozinha: ['Cozinha', 'hab', 'Sobe assando e cozinhando.', 'O que sai do fogo mata mais a fome.'],
  forja: ['Forja', 'hab', 'Sobe fazendo aço e afiando as próprias armas.', 'O fio das suas armas dura mais.'],
  constroi: ['Construção', 'hab', 'Sobe trabalhando nas obras do seu pedaço de chão.', 'A obra anda mais depressa.'],
  mineracao: ['Mineração', 'hab', 'Sobe batendo nos veios com a picareta.', 'Cada batida sai mais rápido.'],
  comercio: ['Comércio', 'hab', 'Sobe comprando e vendendo.', 'Compra mais barato e vende mais caro.'],
};
export const NIVEIS = [8, 16, 25];
// [o que se lê na hora em que aprende, o que fica escrito na aba Treino]
export const MARCOS = {
  lamina: [['A mão aprendeu um corte a mais.', 'Um corte a mais na sequência.'], ['Sair do chão e cortar virou um movimento só.', 'O corte depois de rolar sai na hora.'], ['Você sabe onde o corte não fecha.', 'O golpe forte faz sangrar mais.']],
  lanca: [['O braço achou espaço para mais uma estocada.', 'Uma estocada a mais na sequência.'], ['Fura e volta. O pé já sabe o caminho.', 'Depois de estocar, você recua.'], ['Com corrida atrás, a ponta não para em nada.', 'A estocada na corrida passa pelo bloqueio.']],
  clava: [['O peso da clava agora trabalha para você.', 'Uma pancada a mais na sequência.'], ['Você bate no braço que segura, e não na arma.', 'Quebra a guarda dos outros com menos golpes.'], ['Quando a sua pancada desce, ninguém fica em pé.', 'O golpe forte tira o chão de quem é do seu tamanho.']],
  arco: [['O passo parou de mexer na mira.', 'Anda de arco puxado sem se arrastar.'], ['A corda vem sozinha até o rosto.', 'Puxa o arco mais depressa.'], ['Você aprendeu a mandar a flecha com o vento.', 'A flecha vai mais longe e chega mais forte.']],
  arremesso: [['Você já olha onde a pedra vai cair.', 'Perde menos dardo e menos pedra.'], ['O giro ficou curto.', 'Arma o arremesso mais depressa.'], ['O olho escolhe a testa sozinho.', 'Uma pedra bem dada deixa tonto, e as boleadeiras seguram mais.']],
  bloqueio: [['Flecha faz um som antes de chegar. Você ouve.', 'Segurar flecha com a arma quase não cansa.'], ['Aparou, empurrou. Abriu espaço.', 'O aparo empurra quem está em volta.'], ['Não tem golpe que o seu braço não leia.', 'Dá para aparar flecha, e quem você apara fica mais tempo aberto.']],
  esquiva: [['Você já levanta com o pé no caminho.', 'Sai do rolamento correndo.'], ['Um rolamento chama o outro.', 'Emenda dois rolamentos.'], ['Nem levando um golpe você fica parado.', 'Rola para fora no meio de uma pancada.']],
  furtivo: [['Agachado, o corpo não pesa.', 'Anda mais rápido agachado.'], ['Você pisa entre um ronco e outro.', 'Quem dorme não acorda com os seus barulhos.'], ['Um toque no lugar certo e a pessoa dorme.', 'Agachado, por trás: uma pancada na nuca põe qualquer um para dormir.']],
  sobrevive: [['O vento traz cheiro de água. Agora você repara.', 'Sente água de longe e risca no mapa.'], ['A pele avisa antes do céu.', 'Sente a tempestade horas antes.'], ['O deserto e você já se conhecem.', 'A sede e o frio pesam bem menos.']],
  cura: [['As mãos fazem o curativo sem precisar dos olhos.', 'Enfaixa andando devagar.'], ['Meio pano, bem posto, segura igual.', 'Um trapo vale por dois.'], ['Você sabe o que uma ferida funda pede.', 'A ferida grave fecha na metade do tempo.']],
  cozinha: [['Você parou de queimar o lado de fora.', 'O que sai do fogo mata bem mais a fome.'], ['Comida quente é meio cobertor.', 'Comer do fogo segura o frio e a sede por umas horas.'], ['Um osso, um legume, água e paciência.', 'Na fogueira, dá para fazer um ensopado.']],
  forja: [['O ouvido diz quando o fio está bom.', 'Afiar gasta metade, e o fio dura mais.'], ['O aço já obedece.', 'Na bancada, bate aço na arma da mão e ela melhora.'], ['Ferro tem humor. Você aprendeu a conversar com ele.', 'Na bancada, uma arma boa pode virar rara.']],
  constroi: [['Você mede no olho e acerta.', 'A obra anda bem mais depressa.'], ['Não sobra barro nem sobra tábua.', 'Cada peça pede menos material.'], ['O que você levanta, o vento respeita.', 'O que você constrói aguenta mais.']],
  mineracao: [['Você bate onde a pedra quer abrir.', 'Às vezes sai um pedaço a mais.'], ['Pancada seca, som curto.', 'A picareta faz metade do barulho.'], ['Atrás de uma pedra tem sempre outra.', 'Quando o veio acaba, às vezes tem mais atrás.']],
  comercio: [['Você lê o olho de quem compra.', 'Vê o que cada loja paga bem.'], ['Já guardam coisa para você.', 'De tempos em tempos, o vendedor guarda uma peça boa.'], ['Peça rara, preço de gente que entende.', 'Paga menos e recebe mais por peça rara.']],
};
// o que quem anda com você aprende: [nome, os três marcos]
export const DELES = {
  luta: ['Luta', ['Um golpe a mais na sequência.', 'Descansa menos entre um golpe e outro.', 'Bate bem mais forte.']],
  defesa: ['Defesa', ['Levanta a guarda mais vezes.', 'Sabe aparar.', 'Aguenta bem mais.']],
  carga: ['Carga', ['Cabe mais na mochila.', 'Cabe mais ainda.', 'Uma mochila de caravana.']],
  faro: ['Faro', ['Sente coisa enterrada de mais longe.', 'Sente gente e bicho de mais longe.', 'Nada passa por esse nariz.']],
};
const EU_CASCO = { cura: ['Conserto', 'Sobe remendando a própria chapa.', 'O remendo segura mais.'] };
// quanto custa passar do nível v para o próximo (medido em treino; um acerto comum vale 0,05)
export const custoNivel = v => 0.75 + 0.0108 * (v - 1) * (v - 1);
const ARMAS = ['lamina', 'lanca', 'clava', 'arco'];
const DO_JOCA = ['forca', 'agil', 'resist', ...ARMAS, 'bloqueio', 'esquiva', 'sobrevive', 'cura'];   // o que o corpo dele pratica andando com você
export const HAB_NOVO = () => ({ gente: {}, pano: 0, prato: 0, guardou: {}, sentiu: 0, faro: {} });

export function criaHabilidades(C) {
  const { G, eu, R, som, aviso, dist } = C;
  const tv = k => (G.treino && G.treino[k]) || 1, tk = k => tv(k) - 1;
  const sabe = (k, n) => tv(k) >= NIVEIS[n - 1];
  const sobe = (v, q) => { while (q > 0 && v < 30) { const c = custoNivel(Math.floor(v) + 0.5), falta = (Math.floor(v) + 1 - v) * c; if (q < falta) return v + q / c; q -= falta; v = Math.floor(v) + 1; } return Math.min(30, v); };
  const nomeDe = k => (C.maquina() && EU_CASCO[k] || TREINO[k])[0];
  let dizer = [];   // o que aprendeu numa briga se conta quando a briga acaba
  function treina(k, q) {
    if (!G.treino || !TREINO[k] || !(q > 0)) return;
    const v = tv(k); if (v >= 30) return;
    const nv = G.treino[k] = sobe(v, q);
    if (Math.floor(nv) <= Math.floor(v)) return;
    const i = NIVEIS.findIndex(n => v < n && nv >= n);
    if (i >= 0 && MARCOS[k]) { dizer.push(MARCOS[k][i][0]); som.missao && som.missao(); G.brilhos.push({ x: eu.x, y: eu.y - 90, t: 0, v: 0.6 }); }
    else { som.achou && som.achou(); aviso(nomeDe(k) + ' melhorou.', 2); }
  }
  // quanto se aprende com este adversário: o duro ensina mais, quem não reage quase nada
  function aula(o) {
    if (!o) return 1; if (o.dorme || o.apagado || o.amarrado > G.t || o.algemado) return 0.2;
    return Math.max(0.7, Math.min(2.2, (o.vidaMax || 1) * (o.chefe ? 1.3 : 1))) * (o.ia === 'luta' ? 1 : 0.5);
  }
  const dano = classe => 1 + tk(classe) * 0.015 + tk('forca') * (classe === 'clava' ? 0.008 : 0.004);

  // ---------- quem anda com você ----------
  const idDe = j => (j.nosso ? j.nosso : j === C.cao() ? 'cao' : j.contratado ? j.id : null);
  // o Sarko e o Joca aprendem as mesmas habilidades que você; para a luta dele valem a arma que está na mão, o bloqueio e a força
  const classeDele = j => { const c = C.classe(j); return ARMAS.includes(c) ? c : 'clava'; };
  const real = (j, k) => (!j.nosso ? k : k === 'luta' ? classeDele(j) : k === 'defesa' ? 'bloqueio' : k === 'carga' ? 'forca' : k);
  const deles = (j, k) => { const id = idDe(j), g = id && G.hab && G.hab.gente[id]; return g ? Math.max(g[k] || 1, g[real(j, k)] || 1) : 1; };
  const sabeDele = (j, k, n) => deles(j, k) >= NIVEIS[n - 1];
  function ensina(j, k, q) {
    const id = idDe(j); if (!id || !(q > 0) || !G.hab) return;
    const g = G.hab.gente[id] || (G.hab.gente[id] = {}), v = deles(j, k); if (v >= 30) return;
    const r = real(j, k), nv = g[r] = sobe(v, q * 1.4), i = NIVEIS.findIndex(n => v < n && nv >= n); if (i < 0) return;
    if (j.nosso) k = ARMAS.includes(r) ? 'luta' : { bloqueio: 'defesa', forca: 'carga' }[r]; if (!k) return;
    dizer.push(C.oNome(j) + ({ luta: [' ganhou mais um golpe, vendo você brigar.', ' já não para para respirar entre um golpe e outro.', ' bate como quem fez isso a vida inteira.'], defesa: [' aprendeu a levantar a guarda na hora.', ' aparou um golpe e riu.', ' apanha de pé.'], carga: [' ajeitou as alças: cabe mais.', ' leva mais sem reclamar.', ' carrega como bicho de caravana.'], faro: [' anda com o nariz no chão.', ' levanta a orelha antes de todo mundo.', ' não perde mais nenhum cheiro.'] })[k][i]);
    if (k === 'carga') mochila(j);
  }
  // a mochila deles cresce uma fileira por marco (nunca encolhe com coisa dentro)
  function mochila(j) { if (!j.nosso) return; const g = j.corpo.grade, m = j.corpo.eq.mochila; if (!m || m.id === 'odre') return; const h = Math.max(m.id === 'mochCouro' ? 6 : 0, ITENS[m.id].gh || 0) + NIVEIS.filter(n => deles(j, 'carga') >= n).length; if (g.gh < h) g.gh = h; }
  const vidaDele = j => (j.vida0 || (j.vida0 = j.vidaMax || 1)) * (1 + (deles(j, 'defesa') - 1) * 0.015 + (sabeDele(j, 'defesa', 3) ? 0.2 : 0) + (j.nosso ? (deles(j, 'resist') - 1) * 0.01 : 0));
  const nivelDele = (j, k) => deles(j, k), treinaDele = (j, k, q) => ensina(j, k, q);
  const danoDele = j => 1 + (deles(j, 'luta') - 1) * 0.012 + (sabeDele(j, 'luta', 3) ? 0.15 : 0) + (j.nosso ? (deles(j, 'forca') - 1) * 0.004 : 0);

  // ---------- regras pequenas ----------
  const ref = { quente: () => !!G.hab && G.hab.prato > agora() };
  const agora = () => G.dia * 1440 + G.min;
  const frio = () => (1 - tk('sobrevive') * 0.006) * (sabe('sobrevive', 3) ? 0.7 : 1) * (ref.quente() ? 0.55 : 1);
  const sede = () => (1 - tk('sobrevive') * 0.006) * (sabe('sobrevive', 3) ? 0.75 : 1) * (ref.quente() ? 0.85 : 1);
  const doFogo = id => ['carneAssada', 'carneBichoAssada', 'peixeAssado'].includes(id);
  const mataFome = id => (doFogo(id) ? 1 + tk('cozinha') * 0.01 + (sabe('cozinha', 1) ? 0.3 : 0) : 1);
  function comeu(id) { if (doFogo(id) && sabe('cozinha', 2)) G.hab.prato = agora() + 240; }
  // o pano: com a Cura em dia, cada trapo serve duas vezes
  function gastaPano() { if (sabe('cura', 2) && !G.hab.pano) { G.hab.pano = 1; return; } G.hab.pano = 0; tira(eu.corpo.grade, 'trapos'); }
  // o ensopado: come na hora, ali na beira do fogo, com quem estiver junto
  const CRUS = ['carneCrua', 'carneBicho', 'peixe'];
  const temEnsopado = () => sabe('cozinha', 3) && !C.maquina() && eu.corpo.agua > 0 && conta(eu.corpo.grade, 'legume') > 0 && CRUS.some(id => conta(eu.corpo.grade, id) > 0);
  function ensopado() {
    if (!temEnsopado()) return; tira(eu.corpo.grade, CRUS.find(id => conta(eu.corpo.grade, id) > 0), 1); tira(eu.corpo.grade, 'legume', 1); eu.corpo.agua--;
    C.passaHoras(0.75); const n = eu.need; n.fome = 0; n.sede = Math.max(0, n.sede - 0.35); eu.vida = Math.min(1, eu.vida + 0.2); G.hab.prato = agora() + 480; treina('cozinha', 0.5); som.bebe();
    for (const j of C.amigos()) if (j !== eu && !j.caido && dist(j, eu) < 500) j.vida = Math.min(1, j.vida + 0.3);
    aviso('Você raspa o fundo da panela. Ninguém fala nada até acabar.', 3.5);
  }
  // o vendedor que guarda uma peça: arma da loja dele, melhor que as de todo dia
  function guardada(quem, l) {
    if (!sabe('comercio', 2) || G.dia - (G.hab.guardou[quem] || -9) < 3) return;
    const ids = (C.LOJAS[quem] ? C.LOJAS[quem].vende : []).filter(id => ITENS[id].tipo === 'arma' && !ITENS[id].ferramenta); if (!ids.length) return;
    const it = sorteia(ids[R() * ids.length | 0], 2); it.rar = Math.max(1, it.rar || 0); if (guardaIt(l.grade, it) > 0) return;
    G.hab.guardou[quem] = G.dia; aviso('Alguém põe uma coisa embrulhada em cima do balcão. "Guardei para você."', 3.5);
  }

  // ---------- a pancada na nuca, agora em qualquer um ----------
  const porTras = c => ((eu.x - c.x) * Math.sin(c.ang) + (eu.y - c.y) * 1.6 * Math.cos(c.ang)) < 0;
  const serve = b => !b.fera && b.inimigo && !b.chefe && !b.boss && !b.caido && !b.oculto && !b.apagado && !b.algemado && !b.carregado && b.ia !== 'luta' && !C.maquinaE(b) && !C.protegido(b) && !!b.sub === !!eu.sub;
  function interativos() {
    if (!eu.agachado || !sabe('furtivo', 3) || G.fala) return [];
    return C.bandidos.filter(b => serve(b) && dist(b, eu) < 115 && porTras(b)).map(b => ({ x: b.x + (eu.x - b.x) * 0.2, y: b.y + (eu.y - b.y) * 0.2, usa: 'nucaH', alcance: 95, ref: b }));
  }
  function nuca(b) {
    if (!serve(b) || !porTras(b)) return; Object.assign(b, { apagado: G.t + 75, dorme: false, vx: 0, vy: 0, estado: 'livre', acao: null, viu: 0, bloqueando: false });
    som.desmaio(); C.vibra(); treina('furtivo', 0.2); aviso('Os joelhos dobram sem um pio.', 2.2);
  }

  // ---------- a cada passo ----------
  let tOlha = 0, tFala = 0;
  function passo(dt) {
    if (!G.hab || eu.caido) return;
    const V = C.clima() || {}, andando = Math.hypot(eu.vx, eu.vy) > 30;
    if (!eu.sub && !C.maquina()) { if (V.sol > 0.45) treina('sobrevive', dt * 0.0012); if (V.frio > 0.45) treina('sobrevive', dt * 0.0015); }
    if (!eu.sub && andando && G.torm > 0.2) treina('sobrevive', dt * 0.004);
    if (longe && andando) treina('sobrevive', dt * 0.0025);
    for (const j of C.nossos) if (!j.preso && !j.caido && j.anda && j.corpo.grade.l.length) ensina(j, 'carga', dt * 0.0035 * Math.min(1.5, C.pesoDe(j) / 12));
    const cao = C.cao(); if (cao.dono && !cao.caido && cao.modo === 'segue' && andando && !eu.sub) ensina(cao, 'faro', dt * 0.0025);
    if (dizer.length && !C.briga() && (tFala -= dt) < 0) { aviso(dizer.shift(), 4); tFala = 4.2; }
    if ((tOlha -= dt) > 0) return; tOlha = 1.5;
    longe = !eu.sub && !Object.values(C.LUGAR).some(l => Math.hypot(l.x - eu.x, l.y - eu.y) < 1500);
    if (eu.sub) return;
    if (sabe('sobrevive', 1)) for (const a of C.aguas()) if (C.temMapa(a.x, a.y) && Math.hypot(a.x - eu.x, a.y - eu.y) < 2600 && !C.visto(a.x, a.y)) { C.descobre(a.x, a.y, 300); aviso('Cheiro de água, ' + C.rumo(a) + '.', 3); break; }
    const T = G.tormenta; if (sabe('sobrevive', 2) && T && T.dia === G.dia && !T.passou && G.hab.sentiu !== G.dia && G.min < T.em && T.em - G.min < 240) { G.hab.sentiu = G.dia; aviso(C.maquina() ? 'As juntas estalam sozinhas. Vem areia hoje.' : 'Os pelos do braço levantam sem vento. Vem areia hoje.', 4); }
    // o Biscoito fareja o que a areia esconde
    if (cao.dono && !cao.caido && cao.modo === 'segue' && !cao.sub && deles(cao, 'faro') > 1.5) {
      const raio = 420 + (deles(cao, 'faro') - 1) * 24 + (sabeDele(cao, 'faro', 1) ? 200 : 0) + (sabeDele(cao, 'faro', 3) ? 400 : 0), a = (G.achados || []).find(a => !a.pego && !a.aberto && !G.hab.faro[a.id] && Math.hypot(a.x - eu.x, a.y - eu.y) < raio);
      if (a) { G.hab.faro[a.id] = 1; ensina(cao, 'faro', 0.25); som.em(cao.x).late(); C.balao(cao, 'Snif, snif... Au!', 2, 0); cao.ang = Math.atan2(a.x - cao.x, a.y - cao.y); aviso('O Biscoito para, com o nariz ' + C.rumo(a) + '.', 3); }
    }
  }
  let longe = false;
  const ouveCao = () => 520 + (deles(C.cao(), 'faro') - 1) * 8 + (sabeDele(C.cao(), 'faro', 2) ? 220 : 0);

  // ---------- a aba Treino ----------
  const marcos = k => (MARCOS[k] ? MARCOS[k].map((m, i) => (sabe(k, i + 1) ? m[1] : null)) : null);
  const marcosDele = (j, k) => { const g = ARMAS.includes(k) ? 'luta' : { bloqueio: 'defesa', forca: 'carga' }[k]; return g ? DELES[g][1].map((t, i) => (deles(j, k) >= NIVEIS[i] ? t : null)) : null; };
  const lista = j => (j && j.nosso ? DO_JOCA.map(k => ({ k, nome: TREINO[k][0], tipo: TREINO[k][1], como: TREINO[k][2], da: TREINO[k][3], v: deles(j, k), marcos: marcosDele(j, k) })) : Object.entries(TREINO).map(([k, [nome, tipo, como, da]]) => { const c = C.maquina() && EU_CASCO[k]; return { k, nome: c ? c[0] : nome, tipo, como: c ? c[1] : como, da: c ? c[2] : da, v: tv(k), marcos: marcos(k) }; }));
  function outros() {
    const l = [], um = (j, nome, ks) => l.push({ nome, l: ks.map(k => ({ k, nome: DELES[k][0], v: deles(j, k), marcos: DELES[k][1].map((t, i) => (sabeDele(j, k, i + 1) ? t : null)) })) });
    for (const j of C.nossos) if (!j.preso && !j.foi) um(j, j.nome, ['luta', 'defesa', 'carga']);
    const m = C.merc(); if (m) um(m, m.nome, ['luta', 'defesa']);
    if (C.cao().dono) um(C.cao(), 'Biscoito', ['faro']);
    return l;
  }
  function comeca(d) {
    const n = HAB_NOVO(), o = d && typeof d === 'object' ? JSON.parse(JSON.stringify(d)) : {}; G.hab = n;
    for (const k in n) if (o[k] !== undefined && typeof o[k] === typeof n[k] && o[k] !== null) n[k] = o[k];
    for (const id in n.gente) { const g = n.gente[id]; if (!g || typeof g !== 'object') { delete n.gente[id]; continue; } for (const k in g) if (!(g[k] >= 1 && g[k] <= 30)) delete g[k]; }
    const g = n.gente.joca; if (g) { const p = (k, v) => { g[k] = Math.max(g[k] || 1, v); }; if (g.luta) for (const c of ARMAS) p(c, g.luta); if (g.defesa) { p('bloqueio', g.defesa); p('esquiva', 1 + (g.defesa - 1) / 2); p('resist', 1 + (g.defesa - 1) / 2); } if (g.carga) p('forca', g.carga); delete g.luta; delete g.defesa; delete g.carga; }   // antes de 24/12/2026 eram três
    for (const k in G.treino) if (!TREINO[k] || !(G.treino[k] >= 1)) delete G.treino[k]; else G.treino[k] = Math.min(30, G.treino[k]);
    dizer = []; tOlha = tFala = 0; longe = false; C.nossos.forEach(mochila);
  }
  return { nivelDele, treinaDele, tv, tk, sabe, treina, aula, dano, ensina, deles, sabeDele, vidaDele, danoDele, frio, sede, mataFome, comeu, gastaPano, temEnsopado, ensopado, guardada, interativos, nuca, passo, ouveCao, lista, outros, comeca, mochila, quente: ref.quente, dizer: () => dizer };
}
