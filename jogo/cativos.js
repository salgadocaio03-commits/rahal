// Rahal: quem cai não morre, apaga. Enquanto está no chão dá para pôr nas costas, prender, enfaixar ou acabar com
// a pessoa; se ninguém faz nada, ela acorda e vai embora mancando. Presa, anda atrás de você numa corrente, vai para a gaiola
// da base, vira conversa, trabalho, resgate ou dinheiro sujo. Vale para bandido, chefe, rival e morador. Criança, não.
// Quem foi pego vira uma ficha em G.cat.l e aparece num dos atores daqui (A); o original fica guardado até a história acabar.
// Estado: G.cat = { l: fichas, n, fora: { morador: dia da volta }, magoa: { morador: até que dia }, novas, msg }.
import { ITENS, conta, tira, guarda } from './itens.js?v=96';

// quem tem desenho de mãos presas (desenhos/preso.py). As crianças (Pitu, Gaivota, Téo) não estão aqui, e por isso ninguém consegue pegá-las
export const COM_PRESO = new Set(('bento celeste kesh seiva cipo tari remanso zelador serra serrador_a serrador_b zaira sadi mirra uba tome preso_sal zuleica ruco tonha anselmo vela dimas mirela ishka lauro iris cobrador tesh osha rukh sira joana tobias lua odete ' +
  'sesh varo nila oru nair onofre ruk dalva jari ubaldo cidalia quirino poupado ravi brita pequi guarda_ferrugem guarda_pf escolta corrente_a corrente_b raspador bandido1 bandido2 bandido3 dente brasa capataz cao_velho mao_torta viuva ilario ze_faisca ticao riscado ' +
  'fagulha borralho cinza carvao rato mascate peregrino mestre_caravana carregador carregadora caravaneiro ferreiro tecela benzedeira aguadeiro oleiro cantora catador anciao ferido cobra_estrada cascalho jandira tibo irani abade novica zinco cravo soldado quiteria tenaz ' +
  'nilza parafuso devedor dourado aurea alva perolino jacinta nobre_a nobre_b cota marola baixo_a baixo_b quilha' + ' abilio cida craca damiao dita firma fiscal folheiro marilda no_cego nuno rebite rosalvo sangrador tonico' + ' falso' + ' alvina barreiro benedito cabo caco canico cisca corisca cumbuca dalvo dique eco estopa faisco ferrao garca jua la lastro maresia moema olinda panela piaba sarrafo surdo tainha vidro zita').split(' '));
const NOMES = ['Abílio', 'Venâncio', 'Tarcísio', 'Belmiro', 'Jurandir', 'Ozório', 'Clemente', 'Demétrio', 'Firmo', 'Hilário', 'Lindolfo', 'Messias', 'Nicanor', 'Olavo', 'Porfírio', 'Rufino', 'Silvério', 'Teodoro'];
const JEITOS = ['medroso', 'orgulhoso', 'esperto', 'leal'];
const NO = { algemas: { nome: 'as algemas', dura: 0 }, amarras: { nome: 'as amarras', dura: 14 * 60 }, trapos: { nome: 'dois trapos', dura: 6 * 60 } };
// o que se ganha: entregando aos guardas, vendendo às Correntes, e o que o pessoal dele paga
const VALE = { comum: [8, 14, 16], farda: [12, 12, 20], cacado: [30, 28, 40], chefe: [70, 85, 110], rival: [26, 28, 30], morador: [0, 22, 45] };
const FALA = {
  medroso: { oi: ['Eu falo. O que você quiser, eu falo.', 'Você não vai me vender, vai?'], bem: ['Você... trouxe água. Obrigado. De verdade.'], nao: ['Eu juro que não sei. Eu só carregava a lenha!'] },
  orgulhoso: { oi: ['Aproveita. Grade não é para sempre.', 'Já dormi em lugar pior. Na casa da minha mãe.'], bem: ['Não vou agradecer. Mas bebi.'], nao: ['Pergunta para a grade. Ela te conta mais do que eu.'] },
  esperto: { oi: ['Podemos conversar. Eu sou bom de conversa.', 'Que nó interessante. Quem te ensinou?'], bem: ['Viu? A gente já está se entendendo.'], nao: ['Informação tem preço. Abre a porta que eu faço desconto.'] },
  leal: { oi: ['Meu pessoal sabe que eu não apareci.', 'Eles vêm. Demoram, mas vêm.'], bem: ['Isso eu não esqueço. Nem o resto.'], nao: ['Eu não falo deles. Pode guardar a água.'] },
};
const ANDA = { medroso: ['Já estou indo, já estou indo.', 'Falta muito?'], orgulhoso: ['Não puxa.', 'Você anda como quem foge.'], esperto: ['Quanto pagam? Eu pago mais.', 'Você dorme alguma hora, não dorme?'], leal: ['Eles vão seguir o rastro.', 'Eu conto os passos. Para achar o caminho de volta.'] };

export function criaCativos(C) {
  const { G, eu, R, dist, entre, som, aviso, balao, abreFala, escolhas, bandidos } = C;
  const V = () => G.cat, agora = () => G.dia * 1440 + G.min, bolsa = () => eu.corpo.grade, um = l => l[R() * l.length | 0], cap = s => s[0].toUpperCase() + s.slice(1);
  const A = Array.from({ length: 9 }, (_, i) => C.npc('Cativo', 'andarilho', 14000 + i * 50, 22300, { usa: null, arte: 'bandido1', cativoN: i, atado: false, oculto: true, alcance: 115 }));
  const CARTEIRO = A[8];   // quem vem negociar o resgate
  C.gente.push(...A);
  let rastro = [], T = 0, tFala = 20, tVe = 0, antes = 0, empaca = 0, proxEmpaca = 30, tMsg = 0;

  // ---------- quem é quem ----------
  const povo = () => C.povo();
  const chave = p => p.id || (['zuleica', 'celeste', 'armeiro'].includes(p.usa) ? p.usa : p.nome + '#' + povo().filter(q => q.nome === p.nome).indexOf(p));
  const daChave = k => povo().find(p => chave(p) === k);
  const fichaDe = p => (p && p.cativoN !== undefined ? V().l.find(f => f.a === p.cativoN) : null);
  const ator = f => A[f.a], original = f => (f.o[0] === 'c' ? daChave(f.o[1]) : f.o[0] === 'b' || f.o[0] === 'p' ? bandidos[f.o[1]] : null);
  const presos = () => V().l.filter(f => f.onde === 'gaiola'), naMao = () => V() && V().l.find(f => f.onde === 'mao'), morador = f => f.rank === 'morador';
  const rankDe = b => (b.papel === 'marcado' ? 'rival' : b.chefe || b.boss ? 'chefe' : b.cacado || b.procurado ? 'cacado' : b.grupo && !['estrada', 'pedagio', 'covil'].includes(b.grupo) && !b.papel ? 'farda' : unico(b) ? 'cacado' : 'comum');
  const unico = b => !!(b.chefe || b.boss || b.cacado || b.procurado || b.papel) || !['bandido', 'vigia', 'Correntes', 'Raspador', 'Soldado do Forte', 'Patrulha do Forte', 'Escolta da Guilda', 'Guarda Dourado', 'Machadeiro', 'Toreiro'].includes(b.nome);
  const podePegar = p => !!p && COM_PRESO.has(p.arte) && !p.fera && !p.maquina && p.grupo !== 'cascos' && !p.nosso && !p.contratado && !p.daBase && !p.passante && p.caravana === undefined && !p.preso;
  const quem = f => (f.nomeado || !f.generico ? f.nome : f.generico);
  const O = p => (p.ela ? 'a ' : 'o ');
  const nomeDe = p => { const f = fichaDe(p); return f ? quem(f) : p.nome; };

  // ---------- pegar alguém: o original sai do mundo e a ficha entra ----------
  const livre = () => { for (let i = 0; i < 8; i++) if (!V().l.some(f => f.a === i)) return i; return -1; };
  function pega(p, onde, ex = {}) {
    const ja = fichaDe(p); if (ja) { Object.assign(ja, ex, { onde }); veste(ja); return ja; }
    if (!podePegar(p)) return null; const a = livre(); if (a < 0) return null;
    const n = ++V().n, ehB = bandidos.includes(p); let rank = ehB ? rankDe(p) : 'morador'; const generico = ehB && !unico(p) ? { Correntes: 'o homem das Correntes', Raspador: 'o raspador', 'Escolta da Guilda': 'o homem da Guilda', 'Guarda Dourado': 'o guarda da Arca' }[p.nome] || (p.nome === 'bandido' || p.nome === 'vigia' ? 'o bandido' : 'o ' + p.nome.toLowerCase()) : null;
    let o = ehB ? [p.procurado ? 'p' : 'b', bandidos.indexOf(p)] : ['c', chave(p)], jeito = rank === 'chefe' ? 'orgulhoso' : JEITOS[(p.nome.length * 7 + (generico ? n * 5 : 0) + (p.n || 0)) % 4];
    if (rank === 'rival') { const r = C.RIV().tiraFicha(); if (r) { o = ['r', r]; jeito = r.jeito === 'trai' ? 'esperto' : r.jeito === 'ajuda' ? 'leal' : 'orgulhoso'; } else rank = 'cacado'; }
    const f = { id: n, a, o, rank, jeito, nome: generico ? NOMES[(n * 7) % NOMES.length] : p.nome, generico, ela: !!p.ela, arte: p.arte, folha: p.folha, roupa: p.roupa || null, kg: p.kg || 0, gr: p.grupo || null, x: Math.round(p.x), y: Math.round(p.y), sub: !!p.sub, dir: p.dir || 0,
      ferida: p.ferida ? JSON.parse(JSON.stringify(p.ferida)) : null, fraco: ehB, onde, no: null, ate: 0, acorda: p.acordaEm || agora() + 180, dia: G.dia, conf: 0, fome: 0, sede: 0, rosto: !C.mascara(), ...ex };
    V().l.push(f); if (eu.trava === p) eu.trava = null;
    if (ehB) { if (rank !== 'rival') { Object.assign(p, { caido: true, oculto: true, revistado: true, carregado: false, apagado: 0, ia: 'caido', morreuT: null, acordaEm: 0, estado: 'livre', acao: null }); if (generico) p.trocou = true; else p.cativo = true; } }
    else { Object.assign(p, { cativo: true, oculto: true, caido: false, indo: null }); V().sumidos = [{ d: G.dia, nome: p.nome }, ...(V().sumidos || [])].slice(0, 3); }
    veste(f); return f;
  }
  function veste(f) {   // põe a ficha no ator
    const p = ator(f), chao = f.onde === 'chao', g = f.onde === 'gaiola';
    Object.assign(p, { nome: f.generico && !f.nomeado ? cap(f.generico.slice(2)) : f.nome, ela: f.ela, arte: f.arte, folha: f.folha, roupa: f.roupa, kg: f.kg, oculto: false, sub: !!f.sub, x: f.x, y: f.y, caido: chao, carregado: false, atado: !!f.no && !chao, engaiolado: g,
      dorme: false, agachado: false, vx: 0, vy: 0, estado: 'livre', acao: null, ordem: undefined, ferida: g || f.no ? null : f.ferida, lento: 0 });
    if (g) { p.dir = 0; p.ang = 0; p.sub = false; }
    if (f.onde === 'mao') rastro = [];
  }
  // ---------- a história acaba: solto, entregue, vendido, fugiu, morto ----------
  function fim(f, como) {
    const p = ator(f), o = original(f), i = V().l.indexOf(f); if (i >= 0) V().l.splice(i, 1);
    if (eu.carrega === p) C.CAR.limpa(); Object.assign(p, { oculto: true, carregado: false, atado: false, caido: false, ordem: undefined });
    const sumiu = ['entregue', 'vendido', 'morto'].includes(como);
    if (f.no === 'algemas' && ['solto', 'entregue', 'resgate'].includes(como) && guarda(bolsa(), 'algemas', 1)) C.largaChao('algemas', 1);
    if (f.o[0] === 'b' || f.o[0] === 'p') { if (o && o.cativo) { o.cativo = false; if (sumiu && como !== 'entregue' || sumiu && f.o[0] === 'b') C.sumiu(o); } }
    else if (f.o[0] === 'r') C.RIV().voltou(f.o[1], como);
    else if (o) {
      o.cativo = false; const k = f.o[1]; V().fora[k] = G.dia + (como === 'vendido' ? 12 : 1);
      if (f.rosto && como !== 'morto') V().magoa[k] = { ate: G.dia + (como === 'vendido' ? 26 : como === 'solto' ? 4 : 7), como };
    }
    f.fim = como; return f;
  }
  function esconde() {   // os módulos de cada lugar levantam a gente deles: quem está preso continua fora
    for (const f of V().l) { const o = original(f); if (o && o.cativo && !o.oculto) { o.oculto = true; if (f.o[0] !== 'c') o.caido = true; } }
    for (const k in V().fora) { const p = daChave(k); if (!p || V().fora[k] <= G.dia && !(C.naTela(p) && !p.sub === !eu.sub)) { if (p) p.oculto = false; delete V().fora[k]; } else p.oculto = true; }
  }

  // ---------- as mãos presas ----------
  const temNo = () => ['algemas', 'amarras', 'trapos'].filter(k => conta(bolsa(), k) >= (k === 'trapos' ? 2 : 1));
  const duraNo = f => (NO[f.no].dura || 1e9) * ({ esperto: 0.7, orgulhoso: 0.85, medroso: 1.3, leal: 1 }[f.jeito]);
  const aperta = f => { f.ate = agora() + duraNo(f); f.mexeu = 0; };
  function prende(p, no, ja) {   // ja: quem se rendeu estende os pulsos, sem demora
    if (naMao() && fichaDe(p) !== naMao()) { som.nao(); aviso('Você só consegue puxar uma pessoa por vez.', 2.4); return; }
    const fecha = () => {
      if (conta(bolsa(), no) < (no === 'trapos' ? 2 : 1)) return som.nao();
      const nova = !fichaDe(p), f = pega(p, 'mao', { no, acorda: 0 }); if (!f) return som.nao(); tira(bolsa(), no, no === 'trapos' ? 2 : 1); aperta(f); veste(f); ator(f).dir = eu.dir;
      no === 'algemas' ? som.aparo() : som.enfaixa(); C.poeira(f.x, f.y, 6); C.vibra(); if (no === 'algemas') C.fato('algema'); else if (nova) C.fato(morador(f) ? 'prendeuMorador' : 'prendeu'); if (no === 'algemas' && morador(f)) C.fato('prendeuMorador');
      balao(ator(f), um(morador(f) ? ['O que eu te fiz?', 'Por quê? Por quê?'] : ['Tá, tá. Eu ando.', 'Onde... ah. Entendi.']), 2.4, 0.3);
      if (!V().viu) { V().viu = 1; aviso((no === 'algemas' ? 'As algemas fecham, e a corrente fica na sua mão. ' : 'O nó fica firme por umas horas. ') + 'Ande, e a pessoa vem atrás.', 4.5); }
    }; if (ja) fecha(); else C.gesto(p, 1.5, fecha);
  }
  // você caiu: quem ia na corrente aproveita
  function dono() { const f = naMao(); if (!f) return; V().recado = cap(quem(f)) + ' aproveitou que você caiu, e sumiu com a corrente e tudo.'; f.no = null; fim(f, 'fugiu'); }
  function solta(f, quieto) {   // vai embora andando
    const p = ator(f); if (f.no === 'algemas' && guarda(bolsa(), 'algemas', 1)) C.largaChao('algemas', 1); f.no = null; Object.assign(f, { onde: 'foge', livre: true, x: p.x, y: p.y, sub: !!p.sub, t: 0, fraco: false }); veste(f);
    if (!quieto) balao(p, um(morador(f) ? ['Eu vou contar para todo mundo.', 'Nunca mais chega perto de mim.'] : f.conf > 0.4 ? ['Eu... não vou esquecer disso.', 'Você é um tipo estranho de gente.'] : ['Sério? ...Sério!', 'Você não vai se arrepender. Eu acho.']), 2.6, 0.2);
  }

  // ---------- quem cai apaga, e uma hora acorda ----------
  function apaga(o) { o.morreuT = null; o.acordaEm = agora() + (o.chefe || o.boss || o.cacado || o.procurado || o.papel === 'marcado' ? 600 : 180 + R() * 120); }
  const apagado = b => b.caido && !b.oculto && !b.carregado && b.morreuT == null;
  function acordou(b) {   // ninguém fez nada com ele
    b.acordaEm = 0;
    const perto = dist(b, eu) < 900 && !!b.sub === !!eu.sub && !G.evento && podePegar(b) && V().l.filter(f => f.onde === 'foge').length < 2;
    if (!perto) { if (C.naTela(b)) b.acordaEm = agora() + 20; else C.some(b); return; }
    const chefe = b.boss, f = pega(b, 'foge', { t: 0 }); if (!f) return C.some(b);
    if (f.o[0] === 'b' || f.o[0] === 'p') { const o = original(f); o.cativo = false; f.solto = 1; }   // de pé e indo embora: o lugar dele volta a valer amanhã
    if (C.naTela(ator(f))) balao(ator(f), um(['Ai... minha cabeça...', 'Onde... quem...', 'Chega. Chega por hoje.']), 2.6, 0); if (chefe) aviso(cap(O(b)) + b.nome + ' levanta devagar, não olha para ninguém e vai embora mancando.', 3.6);
  }
  function acordam(some) {   // some: o tempo pulou (sono, desmaio), ninguém ficou esperando
    const h = agora(); for (const b of bandidos) if (b.acordaEm > 0 && apagado(b) && h >= b.acordaEm && eu.carrega !== b) { if (some) C.some(b); else acordou(b); }
    if (some && V()) for (const f of [...V().l]) if (f.onde === 'chao' && !f.no && h >= f.acorda) fim(f, 'fugiu');
  }
  const mata = b => { C.RIV().morreu(); Object.assign(b, { morreuT: C.agoraDia(), acordaEm: 0, revistado: true }); };
  function acaba(b) {   // de propósito, e sem volta
    const p = b, f = fichaDe(p); if (f && (morador(f) || f.onde !== 'chao')) return;
    for (let i = 0; i < 9; i++) G.sangue.push({ x: p.x + entre(-26, 26), y: p.y + entre(-6, 8), t: 0, tam: 2 + (R() * 3 | 0) }); som.em(p.x).acerto(0.9, true); G.tremor = Math.max(G.tremor || 0, 0.08); C.vibra();
    C.fato('acabou'); aviso('O deserto não perguntou nada.', 2.6);
    if (f) { C.corpo(p); fim(f, 'morto'); return; }
    if (b.papel === 'marcado') C.RIV().morreu(); Object.assign(b, { morreuT: C.agoraDia(), acordaEm: 0, acorda: 0, apagado: 0, caido: true, vida: 0, ia: 'caido', revistado: b.revistado });
    if (b.procurado || b.cacado) C.sumiu(b, true);
  }

  // ---------- quem recebe e quem compra ----------
  const guardaPerto = f => { const g = C.CAR.recebe(); return g && f && !morador(f) && f.gr !== 'escolta' ? g : null; };
  function comprador(p = eu, ate = 280) {
    if (C.escamado()) return null;
    const l = bandidos.filter(b => ['patrulha', 'correntes'].includes(b.grupo) && !b.boss && !b.caido && !b.oculto && b.ia !== 'luta' && C.amistoso(b)), c = povo().find(q => q.id === 'cobrador'); if (c && !c.oculto && !c.caido) l.push(c);
    return l.filter(b => !!b.sub === !!p.sub && dist(b, p) < ate).sort((a, b) => dist(a, p) - dist(b, p))[0] || null;
  }
  const preco = (f, i) => Math.max(1, Math.round((f.o[0] === 'r' && i !== 1 ? 18 + 8 * Math.min(3, f.o[1].venceu) : VALE[f.rank][i]) * (i === 1 && f.folha === 'escamado' ? 1.5 : 1)));
  function entrega(f, gd) {
    const n = quem(f), q = preco(f, 0), chefe = f.rank === 'chefe', o = original(f), proc = f.o[0] === 'p';
    if (proc) { if (o) o.cativo = false; f.o = ['x']; fim(f, 'entregue'); return C.entregaProcurado(o, gd); }
    fim(f, 'entregue'); eu.corpo.cunhas += q; som.moeda(); C.mudaFama('ferrugem', chefe ? 0.2 : 0.06); C.mudaFama('moradores', chefe ? 0.1 : 0.02); C.mudaFama('bandidos', -0.04); C.lembra('Entreguei ' + n + ' aos guardas. ' + (chefe ? 'A rua inteira parou para ver.' : 'Saiu andando, de cabeça baixa.'));
    abreFala(gd ? gd.nome : 'Guarda da Ferrugem', chefe ? [f.nome + '. Na coleira. Eu pago para contar isso no bar.', 'Você faz ideia de quanta gente vai dormir hoje? Toma. Não discute o valor.'] : f.rank === 'rival' ? [f.nome + ', é? Esse aí contava no fogo que tinha derrubado você.', 'Agora conta para a parede. Toma, pelo trabalho.'] : [um(['Vivo? Que capricho. O último veio em dois pedaços.', 'Mais um para quebrar pedra. Toma, pelo trabalho.', 'Anda, bonitão. Aqui a corrente é mais curta.'])]);
  }
  function vende(f, c) {
    const n = quem(f), q = preco(f, 1), era = morador(f); f.no === 'algemas' && guarda(bolsa(), 'algemas', 1); fim(f, 'vendido'); eu.corpo.cunhas += q; som.moeda();
    C.fato('vendeu', { x: era ? 1.4 : 1 }); C.vendeuGente(); C.mudaFama('imperio', 0.05); C.mudaFama('moradores', era ? -0.3 : -0.1); if (G.fendas) G.fendas.conf = Math.max(-1, (G.fendas.conf || 0) - 0.12); C.mudaFama('peregrinos', -0.05); noticia(era ? 'vendeuMorador' : 'vendeu', n);
    C.lembra('Vendi ' + n + ' às Correntes. ' + (era ? 'Tinha uma casa, uma porta, um nome.' : 'O dinheiro é igual a qualquer outro. Contei duas vezes.'));
    abreFala(c.nome, [um(['Dentes bons. Costas boas. Serve.', 'Assina aqui. Não sabe? Então aperta o dedo.', 'O sal não pergunta de onde vem.']), 'Toma. Se aparecer mais, você sabe onde a gente passa.']);
  }

  // ---------- falar com quem está preso ----------
  const comida = () => bolsa().l.map(e => e.it).filter(it => ITENS[it.id].tipo === 'comida' && !ITENS[it.id].cru && ITENS[it.id].fome > 0.08).sort((a, b) => ITENS[a.id].val - ITENS[b.id].val)[0];
  const ganha = (f, k) => { f.conf = Math.min(1, f.conf + k * ({ medroso: 1.3, orgulhoso: 0.7, esperto: 1, leal: 0.8 }[f.jeito]) * (morador(f) ? 0.3 : 1)); };
  function cuida(f) {
    const it = comida(), agua = eu.corpo.agua > 0; if (!it && !agua) return som.nao();
    if (it) { tira(bolsa(), it.id, 1); f.fome = 0; } if (agua) { eu.corpo.agua--; f.sede = 0; } som.bebe(); if (f.cuidou !== G.dia) ganha(f, 0.14); f.cuidou = G.dia;
    balao(ator(f), um(morador(f) ? ['...', 'Eu quero ir para casa.'] : FALA[f.jeito].bem), 2.8, 0.2);
  }
  function conversa(f) {
    if (f.falou !== G.dia) ganha(f, 0.07); f.falou = G.dia; const p = ator(f), era = f.nomeado; f.nomeado = true; p.nome = f.nome;
    const l = morador(f) ? [um(['Eu te vendi pão. Eu te vendi pão, e você fez isso.', 'O que eu digo para os meus?', 'Se for por dinheiro, eu tenho umas cunhas debaixo do colchão.'])] : f.conf > 0.5 ? [um(['Engraçado. Aqui eu durmo a noite toda.', 'No bando, ninguém pergunta se você comeu.', 'Se um dia abrir essa porta, eu não sei se corro.'])] : [um(FALA[f.jeito].oi)];
    abreFala(f.nome, f.generico && !era ? [...l, f.nome + '. É o meu nome. Já que a gente vai se ver todo dia.'] : l);
  }
  function pergunta(f) {   // uma vez por dia; cada um sabe duas coisas, no máximo
    f.contou = G.dia; f.nomeado = true; ator(f).nome = f.nome;
    const abre = { medroso: 0.8, esperto: 0.6, orgulhoso: 0.15, leal: 0.12 }[f.jeito] + f.conf * 0.5; if ((f.disse || 0) >= 2) return abreFala(f.nome, ['Acabou. Não tem mais nada aqui dentro, só fome.']); if (R() > abre) return abreFala(f.nome, [um(FALA[f.jeito].nao)]);
    f.disse = (f.disse || 0) + 1;
    if (f.jeito === 'esperto' && f.conf < 0.5 && R() < 0.5) { const p = C.lugarAberto(eu, 5000, 9000); if (p) C.descobre(p.x, p.y, 260); return abreFala(f.nome, ['Tem um baú enterrado. Três palmos, areia mole. Risquei no seu mapa.', 'Vai lá ver. Eu espero aqui. Eu não tenho escolha, tenho?']); }
    if (R() < 0.45 && C.temCofre()) { C.mostraCofre(); return abreFala(f.nome, ['Um homem enterrou um cofre e não voltou. Eu vi o lugar. Os outros, não.', 'Risquei no seu mapa. Agora me deixa dormir.']); }
    const b = C.boatoBom(); if (b) { b.faz(); return abreFala(f.nome, ['Tem um lugar por onde a gente passava. Quase ninguém conhece.', 'Dá aqui o mapa... Aí. Bem aí.']); }
    abreFala(f.nome, ['De madrugada, em volta do fogo, todo mundo dorme menos um. É o que assobia.', 'Se ele não assobiar, ninguém acorda.']);
  }
  function resgate(f) {
    f.resg = G.dia + 2; f.pediu = G.dia; f.nomeado = true; ator(f).nome = f.nome; som.pagina && som.pagina();
    abreFala(f.nome, morador(f) ? ['Um bilhete? Para a minha gente?', 'Eles não têm muito. Eles vão trazer tudo.'] : [f.jeito === 'orgulhoso' ? 'Escreve que eu estou bem. Escreve que eu estou rindo.' : 'Eles pagam. Ou vêm sem pagar. Uma das duas.'], () => aviso('O bilhete sai com o primeiro que passa na estrada. A resposta leva uns dias.', 3.8));
  }
  function trabalho(f) {
    if (V().l.filter(q => q.onde === 'serve').length >= 2) { som.nao(); return aviso('Já tem gente demais para vigiar aqui.', 2.4); }
    f.nomeado = true; f.falso = R() < { esperto: 0.5, orgulhoso: 0.3, leal: 0.12, medroso: 0.22 }[f.jeito]; if (f.no === 'algemas' && guarda(bolsa(), 'algemas', 1)) C.largaChao('algemas', 1);
    abreFala(f.nome, ['Trabalhar. Aqui. Sem grade.', f.falso ? 'Pode confiar. Claro que pode.' : 'Ninguém nunca me perguntou isso. Mandavam.'], () => { const p = ator(f); Object.assign(f, { no: null, onde: 'serve', serve: G.dia, x: p.x, y: p.y + 40 }); veste(f); C.base().abre(f); C.fato('soltouCativo', { x: 0.7 }); C.lembra(f.nome + ' saiu da gaiola e pegou uma pá. Eu não mandei. Eu perguntei.'); });
  }
  const nada = txt => ({ txt, f: () => {} });
  function opcaoVida(f) { return [{ txt: 'Dar água e comida', off: !comida() && !(eu.corpo.agua > 0), porque: 'A mochila e o cantil estão vazios.', f: () => cuida(f) }, { txt: 'Conversar', f: () => conversa(f) }, !morador(f) && { txt: 'Perguntar o que sabe', off: f.contou === G.dia, porque: 'Por hoje, já perguntou.', f: () => pergunta(f) }]; }
  function menuMao(f) {
    const p = ator(f), gd = guardaPerto(f), c = comprador(), g = C.base().perto(), n = quem(f);
    escolhas(cap(n), [gd && { txt: 'Entregar aos guardas', f: () => entrega(f, gd) }, g && { txt: 'Pôr na gaiola', f: () => engaiola(f, g) }, 
      { txt: 'Pôr nas costas', off: !!eu.carrega, porque: 'Você já leva alguém nas costas.', f: () => nasCostas(p) }, ...opcaoVida(f), f.no !== 'algemas' && { txt: 'Apertar o nó', f: () => C.gesto(p, 0.9, () => { aperta(f); som.enfaixa(); balao(p, 'Ai.', 1.4, 0); }) },
      c && { txt: 'Vender para as Correntes', desc: 'Pagam bem, e não dizem para onde vai.', f: () => vende(f, c) }, { txt: 'Soltar', f: () => liberta(f) }, nada('Seguir andando')].filter(Boolean));
  }
  function menuGaiola(p) {
    const f = dentro(p); if (!f) { if (naMao()) return engaiola(naMao(), p); p.aberta = p.aberta ? 0 : 1; C.base().refaz(); som.cata(); return aviso('A gaiola está vazia. Traga alguém de mãos presas, ou nas costas.', 3); }
    if (f.sede || f.fome) balao(ator(f), f.sede ? 'Água...' : 'Faz tempo que ninguém traz comida.', 2, 0);
    escolhas(cap(quem(f)), [...opcaoVida(f), f.rank !== 'rival' && { txt: 'Mandar um bilhete pedindo resgate', off: !!f.pediu, porque: 'O bilhete já foi.', f: () => resgate(f) }, !morador(f) && f.rank !== 'chefe' && f.conf >= 0.55 && { txt: 'Oferecer trabalho', f: () => trabalho(f) },
      { txt: 'Tirar da gaiola, na corrente', off: !!naMao() || !f.no && !temNo().length, porque: naMao() ? 'Você já está puxando alguém.' : 'Precisa de algemas, de amarras ou de dois trapos.', f: () => tiraGaiola(f) }, { txt: 'Abrir a porta e deixar ir', f: () => liberta(f) }, nada('Deixar como está')].filter(Boolean));
  }
  function liberta(f) {
    const p = ator(f), g = f.onde === 'gaiola'; if (g) { f.y = p.y + 70; p.y = f.y; C.base().abre(f); som.quebra && som.cata(); }
    C.fato(g || f.conf > 0.3 ? 'soltouCativo' : 'poupou'); if (!morador(f)) C.mudaFama('bandidos', 0.05); else if (f.rosto) C.mudaFama('moradores', -0.04); C.lembra('Deixei ' + quem(f) + ' ir embora.'); const y = p.y; solta(f); p.y = y; noticia('soltou', quem(f));
  }
  function menuCaido(p) {
    const f = fichaDe(p), n = nomeDe(p), nos = temNo(), moral = f ? morador(f) : !bandidos.includes(p), g = f || p, op = [{ txt: 'Pôr nas costas', off: !!eu.carrega, porque: 'Você já leva alguém nas costas.', f: () => nasCostas(p) }];
    const cheio = !!naMao(), diz = { algemas: 'Prender com as algemas', amarras: 'Amarrar as mãos', trapos: 'Amarrar com dois trapos' };
    if (!nos.length || cheio) op.push({ txt: 'Prender as mãos', off: true, porque: cheio ? 'Você já está puxando alguém.' : 'Precisa de algemas, de amarras ou de dois trapos.', f: () => {} }); else for (const k of nos.slice(0, 2)) op.push({ txt: diz[k], desc: { algemas: 'Ferro não afrouxa. Volta para você no fim.', amarras: 'Corda boa: segura o dia.', trapos: 'Segura umas horas.' }[k], f: () => prende(p, k) });
    if (!g.enfaixado) op.push({ txt: 'Enfaixar as feridas', off: !conta(bolsa(), 'trapos'), porque: 'Você não tem trapos.', f: () => C.gesto(p, 1.4, () => { tira(bolsa(), 'trapos', 1); som.enfaixa(); g.enfaixado = true; g.ferida = null; const q = f || pega(p, 'chao', { enfaixado: true, ferida: null }); if (q) { q.fraco = false; ganha(q, 0.18); } C.fato('enfaixou'); }) });
    if (!moral) op.push({ txt: 'Acabar com a vida ' + (p.ela ? 'dela' : 'dele'), f: () => C.gesto(p, 0.8, () => acaba(p)) });
    if (C.bolsos && C.bolsos().resto(p)) op.push({ txt: 'Ver o que ficou nos bolsos', f: () => C.bolsos().mostra(p) });
    escolhas(cap(n === 'bandido' ? 'o bandido' : n), [...op, nada('Deixar aí')]);
  }
  function menuFoge(f) {
    const p = ator(f), nos = temNo();
    escolhas(cap(quem(f)), [...(naMao() ? [] : nos.slice(0, 2)).map(k => ({ txt: { algemas: 'Prender com as algemas', amarras: 'Amarrar as mãos', trapos: 'Amarrar com dois trapos' }[k], f: () => prende(p, k) })),
      { txt: 'Derrubar de novo', f: () => { som.em(p.x).acerto(0.7, false); C.vibra(); Object.assign(f, { onde: 'chao', no: null, acorda: agora() + 70, x: p.x, y: p.y }); reocupa(f); veste(f); } }, nada('Deixar ir')]);
  }
  const reocupa = f => { const o = original(f); if (f.solto && o && f.o[0] !== 'c') { if (!f.generico) o.cativo = true; f.solto = 0; } };
  function serve(f) {
    const p = ator(f); abreFala(f.nome, [um(f.falso ? ['Bom lugar, este. Onde você guarda as coisas mesmo?', 'Vai demorar para voltar, da próxima vez?'] : ['Já juntei o que dava hoje.', 'Sonhei com a gaiola. Acordei do lado de fora.', 'No bando eu não sabia o nome de ninguém.'])], () => escolhas(f.nome, [
      ...['barro', 'pedra', 'lenha'].map(k => ({ txt: { barro: 'Cavar barro', pedra: 'Juntar pedra', lenha: 'Catar lenha' }[k], info: (f.faz || 'barro') === k ? 'é o que faz' : '', f: () => { f.faz = k; balao(p, 'Certo.', 1.8, 0); } })), { txt: 'Dizer que pode ir', f: () => liberta(f) }, nada('Até mais')]));
  }

  // ---------- as costas e a gaiola ----------
  function nasCostas(p) {
    if (p.procurado && !fichaDe(p)) return C.CAR.pega(p);   // o do cartaz continua sendo ele mesmo
    const f = pega(p, fichaDe(p) ? fichaDe(p).onde : 'chao'); if (!f) return som.nao(); f.volta = f.onde; f.onde = 'costas'; ator(f).caido = false; C.CAR.pega(ator(f));
  }
  // o que dá para fazer com quem está nas costas (carrega.js pergunta a cada passo)
  function doOmbro(p) {
    const f = fichaDe(p), g = C.base().perto();
    if (!f) { return g ? { txt: 'Pôr na gaiola', f: () => { const q = pega(p, 'chao'); if (q) engaiola(q, g); } } : null; }
    const gd = guardaPerto(f), c = !gd && !g && comprador(); return gd ? { txt: 'Entregar aos guardas', f: () => entrega(f, gd) } : g ? { txt: 'Pôr na gaiola', f: () => engaiola(f, g) } : c ? { txt: 'Falar com ' + c.nome, f: () => { pousou(p); escolhas(c.nome, [{ txt: 'Vender', desc: 'Pagam bem, e não dizem para onde vai.', f: () => vende(f, c) }, nada('Agora não')]); } } : null;
  }
  function pousou(p) {   // saiu das costas
    const f = fichaDe(p); if (!f || f.onde !== 'costas') return; Object.assign(f, { x: p.x, y: p.y, sub: !!eu.sub }); f.onde = f.no && !(f.acorda > agora()) ? naMao() ? 'chao' : 'mao' : 'chao'; veste(f);
  }
  const falta = p => { const f = fichaDe(p); return !f ? null : f.no || !f.acorda ? 1e9 : (f.acorda - agora()) / Math.max(0.1, C.ritmo()); };
  function acordouNasCostas(p) { const f = fichaDe(p); if (!f) return false; C.CAR.limpa(); p.x = eu.x + 40; p.y = eu.y + 10; Object.assign(f, { onde: 'foge', x: p.x, y: p.y, t: 0, sub: !!eu.sub }); veste(f); som.grito(); G.tremor = 0.15; aviso(cap(quem(f)) + ' acorda nas suas costas, se debate e cai de pé.', 3); return true; }
  const dentro = p => V().l.find(f => f.onde === 'gaiola' && f.gx === p.x && f.gy === p.y);
  function engaiola(f, g) {
    if (eu.carrega) C.CAR.limpa(); if (f.no === 'algemas' && guarda(bolsa(), 'algemas', 1)) C.largaChao('algemas', 1);
    Object.assign(f, { onde: 'gaiola', no: null, gx: g.x, gy: g.y, x: g.x, y: g.y, sub: false, fome: 0, sede: 0, dia: f.dia, preso: G.dia, ferida: null }); g.aberta = 0; veste(f); C.base().refaz(); som.quebra(); C.vibra(); C.poeira(g.x, g.y, 10); C.fato(morador(f) ? 'prendeuMorador' : 'prendeu');
    if (!V().gaiola) { V().gaiola = 1; C.lembra('Fechei uma pessoa numa gaiola que eu mesmo fiz.'); aviso('A grade fecha. Comida sai dos baús, e água, da talha ou do poço. Sem água, ninguém dura.', 5); }
  }
  function tiraGaiola(f) { const no = temNo()[0]; if (!no) return som.nao(); tira(bolsa(), no, no === 'trapos' ? 2 : 1); Object.assign(f, { no, onde: 'mao', y: f.gy + 62, x: f.gx }); aperta(f); C.base().abre(f); delete f.gx; veste(f); som.aparo(); }

  // ---------- pelo caminho ----------
  function puxa(f, dt) {
    const p = ator(f); if (eu.caido || G.evento && G.evento.tipo === 'nocaute') { V().recado = cap(quem(f)) + ' aproveitou que você caiu, e sumiu com a corrente e tudo.'; f.no = null; fim(f, 'fugiu'); return; }
    if (!!p.sub !== !!eu.sub || dist(p, eu) > 520) { Object.assign(p, { sub: !!eu.sub, x: eu.x - Math.sin(eu.ang) * 46, y: eu.y - Math.cos(eu.ang) * 24 + 4 }); rastro = []; }
    const u = rastro[rastro.length - 1]; if (!u || Math.hypot(eu.x - u.x, eu.y - u.y) > 9) rastro.push({ x: eu.x, y: eu.y }); if (rastro.length > 90) rastro.shift();
    let falta = 0, a = p; for (const q of rastro) { falta += Math.hypot(q.x - a.x, q.y - a.y); a = q; }
    while (rastro.length > 1 && Math.hypot(rastro[0].x - p.x, rastro[0].y - p.y) < 8) rastro.shift();
    const alvo = rastro[0], dx = alvo.x - p.x, dy = alvo.y - p.y, d = Math.hypot(dx, dy) || 1, v = falta > 84 ? Math.min(190, (falta - 80) * 5) : 0;
    C.anda(p, v ? dx / d * v : 0, v ? dy / d * v : 0, dt); p.x += p.vx * dt; p.y += p.vy * dt; const vel = Math.hypot(p.vx, p.vy); p.anda = vel > 14; p.ph = (p.ph + vel * dt / 16) % 8; if (!p.anda) { const k = C.angDe(eu.x - p.x, eu.y - p.y); p.ang = k; p.dir = C.dirDe(k); }
    f.x = p.x; f.y = p.y; f.sub = !!p.sub;
    if (f.no !== 'algemas') { const r = f.ate - agora(); if (r < duraNo(f) * 0.2 && !f.mexeu) { f.mexeu = 1; aviso(cap(quem(f)) + ' anda com os punhos muito quietos. O nó está cedendo.', 3.6); } if (r <= 0) { f.no = null; Object.assign(f, { onde: 'foge', t: 0, fraco: false }); veste(f); som.alerta(); aviso('O nó cede. ' + cap(quem(f)) + ' corre!', 3); return; } }
    if ((tFala -= dt) < 0) { tFala = entre(18, 34); if (C.naTela(p) && !G.fala && !C.briga()) balao(p, um(morador(f) ? ['Me deixa voltar para casa.', 'Alguém vai notar.'] : ANDA[f.jeito]), 2.4, 0); }
    if (empaca > 0) empaca -= dt; else if ((proxEmpaca -= dt) < 0) { proxEmpaca = entre(28, 60); if (['orgulhoso', 'leal'].includes(f.jeito) && f.conf < 0.4 && Math.hypot(eu.vx, eu.vy) > 40) { empaca = 1.5; balao(p, f.jeito === 'leal' ? 'Mais devagar.' : 'Não.', 1.5, 0); } }
    if ((tVe -= dt) < 0) { tVe = 0.6; vistos(f, p); }
  }
  // quem vê você puxando um morador se mete; quem vê um bandido, comenta
  function vistos(f, p) {
    if (G.fala || G.evento || G.menu || C.briga()) return; const ve = q => !q.caido && !q.oculto && !q.dorme && !!q.sub === !!eu.sub && dist(q, eu) < (C.escuro() ? 210 : 390);
    if (morador(f)) { const g = C.guardas().find(ve); if (g) return flagra(f, g); const q = povo().find(q => ve(q) && !q.guarda && !q.cativo && q.id !== 'cobrador'); if (q && !(f.gritou || []).includes(q.nome)) { (f.gritou = f.gritou || []).push(q.nome); balao(q, um(['Ei! Larga essa pessoa!', 'Eu conheço quem está aí! Socorro!']), 2.6, 0); if (!C.mascara()) C.mudaFama('moradores', -0.06); } }
    else if (G.t > (V().comenta || 0)) { const q = povo().find(ve); if (q && q.id !== 'cobrador') { V().comenta = G.t + 40; balao(q, um(f.rank === 'chefe' ? ['Aquele ali é... não pode ser.', 'Vem ver! Vem ver quem está na corrente!'] : ['Esse não rouba mais ninguém.', 'Fez o quê, esse aí?', 'Bem feito.']), 2.6, 0); } }
  }
  function flagra(f, g) {
    const multa = Math.min(eu.corpo.cunhas, 40); if (eu.carrega === ator(f)) { C.CAR.limpa(); Object.assign(ator(f), { x: eu.x + 40, y: eu.y + 8 }); }
    if (f.no) solta(f, true); else { Object.assign(f, { onde: 'foge', livre: true, t: 0, x: ator(f).x, y: ator(f).y }); veste(f); }
    if (!C.mascara()) { C.mudaFama('moradores', -0.25); C.mudaFama('ferrugem', -0.1); } som.alerta(); C.lembra('Um guarda me viu com ' + quem(f) + ' na corda. A rua inteira ficou quieta.');
    abreFala(g.nome, ['Essa pessoa mora aqui.', 'Solta. Agora. Devagar.', multa ? 'E isto fica para ela. Da próxima vez, quem vai na corda é você.' : 'Da próxima vez, quem vai na corda é você.'], () => { eu.corpo.cunhas -= Math.min(eu.corpo.cunhas, multa); });
  }
  function foge(f, dt) {
    const p = ator(f); f.t = (f.t || 0) + dt; if (G.falando(p)) return; const dx = p.x - eu.x, dy = p.y - eu.y, d = Math.hypot(dx, dy) || 1, v = f.fraco ? 62 : 150; if (f.rumo === undefined || (f.preso2 || 0) > 1.2) { f.rumo = Math.atan2(dy, dx) + (f.preso2 ? entre(-1.6, 1.6) : 0); f.preso2 = 0; }
    const x = p.x, y = p.y; C.anda(p, Math.cos(f.rumo) * v, Math.sin(f.rumo) * v * 0.78, dt); C.move(p, dt); f.preso2 = Math.hypot(p.x - x, p.y - y) < v * dt * 0.3 ? (f.preso2 || 0) + dt : 0; f.x = p.x; f.y = p.y;
    if (!!p.sub !== !!eu.sub || f.t > 1 && !C.naTela(p) || f.t > (p.sub ? 9 : 60)) fim(f, f.livre ? 'solto' : 'fugiu');
  }
  function naGaiola(f) {   // sentado, de pé na grade, olhando você passar
    if (!C.base().existe(f.gx, f.gy)) return fim(f, 'solto');
    const p = ator(f), d = dist(p, eu), h = C.hora(), noite = h < 6 || h > 21, q = noite || f.sede > 1 ? 'senta' : d < 150 ? 'grade' : f.conf < 0.12 && !f.nomeado ? 'encolhe' : Math.floor(G.t / 9 + f.id) % 3 ? 'senta' : 'olha'; p.pose = q;
    p.x = f.gx; p.ordem = f.gy + 0.5; p.y = f.gy - (q === 'grade' || q === 'olha' ? 7 : 15); p.dir = 0; p.anda = false;
  }
  function servindo(f, dt) {
    const p = ator(f), b = C.base().estaca(), h = C.hora(), noite = h < 5.5 || h > 21.5; if (!b) return fim(f, 'solto'); if (p.oculto !== noite && (!C.naTela(p) || noite)) p.oculto = noite; if (p.oculto || dist(p, eu) > 2000) return;
    if (G.falando(p)) { C.anda(p, 0, 0, dt); C.move(p, dt); return; }
    if (!f.alvo) { if ((f.esp = (f.esp || 2) - dt) < 0) f.alvo = { x: b.x + entre(-420, 420), y: b.y + entre(-240, 260), t: 9 }; C.anda(p, 0, 0, dt); C.move(p, dt); }
    else { const dx = f.alvo.x - p.x, dy = f.alvo.y - p.y, d = Math.hypot(dx, dy) || 1; if (d < 14 || (f.alvo.t -= dt) < 0) { f.alvo = null; f.esp = entre(3, 8); if (C.naTela(p)) C.poeira(p.x, p.y, 3); } else { C.anda(p, dx / d * 55, dy / d * 44, dt); C.move(p, dt); } } f.x = p.x; f.y = p.y;
  }
  function escondido(f) { const p = ator(f); p.pose = 'encolhe'; p.engaiolado = true; p.dir = 0; if (agora() > f.ate || dist(p, eu) > 4000) { fim(f, 'fugiu'); } }

  function passo(dt) {
    if (!V()) return; const h = agora(), pulou = h - antes; if (antes && pulou > 25) for (const f of V().l) if (f.onde === 'mao' && f.no !== 'algemas') f.ate += pulou * (C.companheiros() ? 0.6 : 0.25); antes = h;   // quem dorme com alguém junto tem quem olhe
    for (const f of [...V().l]) {
      if (f.onde === 'mao') puxa(f, dt); else if (f.onde === 'foge') foge(f, dt); else if (f.onde === 'gaiola') naGaiola(f); else if (f.onde === 'serve') servindo(f, dt); else if (f.onde === 'escondido') escondido(f);
      else if (f.onde === 'costas') { const p = ator(f); if (eu.carrega !== p) { if (eu.caido || G.evento && G.evento.tipo === 'nocaute') fim(f, 'fugiu'); else pousou(p); } else { f.x = eu.x; f.y = eu.y; f.sub = !!eu.sub; if ((tVe -= dt) < 0) { tVe = 0.6; if (p.carregado) vistos(f, p); } } }
      else if (f.onde === 'chao') { const p = ator(f); if (h >= f.acorda) { if (f.no) { f.onde = naMao() ? 'chao' : 'mao'; f.acorda = f.onde === 'chao' ? h + 30 : 0; veste(f); } else if (dist(p, eu) < 900 && !!p.sub === !!eu.sub) { f.onde = 'foge'; f.t = 0; veste(f); balao(p, 'Ai... minha cabeça...', 2.4, 0); } else fim(f, 'fugiu'); } else if (dist(p, eu) > 2600) fim(f, 'fugiu'); }
    }
    mensageiro(dt); esconde(); if ((T -= dt) > 0) return; T = 0.5; acordam();
    if (!V().prontaG && C.companheiros() && !G.fala && !G.menu && C.base().perto()) { V().prontaG = G.dia; C.fato('gaiola'); }   // os dois já estiveram numa jaula
    if (V().recado && !G.evento && !eu.caido && !G.fala && !G.menu) { aviso(V().recado, 4); V().recado = null; }
  }

  // ---------- um dia de cada um ----------
  function dia() {
    const B = C.base(); if (!V()) return; if (V().dia === G.dia) return; V().dia = G.dia; const longe = !B.aqui();
    for (const f of [...V().l]) {
      if (f.onde === 'serve') { const ok = B.gole() & B.prato(); f.seco = ok ? 0 : (f.seco || 0) + 1; if (f.seco >= 3 || f.falso && G.dia - f.serve >= 2 && R() < 0.35) { const v = f.falso ? B.leva() : 0; B.recado(f.nome + (v ? ' sumiu antes do sol, e um baú está mais leve.' : ' foi embora de noite. Deixou a pá encostada.')); fim(f, 'solto'); } else if (ok) B.poe(f.faz || 'barro', f.faz === 'lenha' ? 3 : 4); continue; }
      if (f.onde !== 'gaiola') continue;
      f.sede = B.gole() ? 0 : f.sede + 1; f.fome = B.prato() ? 0 : f.fome + 1; if (!f.sede && !f.fome) ganha(f, 0.04);
      if (f.sede === 2 || f.fome === 3) { B.recado(cap(quem(f)) + ', na gaiola, já não levanta a cabeça. Falta ' + (f.sede ? 'água.' : 'comida.')); C.fato('deixouFome', { longe: true }); }
      if ((f.sede >= 2 || f.fome >= 4) && B.gente() && R() < 0.4) { B.recado('Alguém abriu a gaiola de noite. O Dito não olha nos seus olhos.'); B.abre(f); fim(f, 'solto'); continue; }
      if (f.sede >= 4 || f.fome >= 8) { B.abre(f); if (morador(f)) { B.recado('Vieram de noite e levaram ' + quem(f) + '. Deixaram a porta aberta, para você ver.'); if (f.rosto) C.mudaFama('moradores', -0.25); fim(f, 'solto'); } else { B.recado(cap(quem(f)) + ' não acordou. A caneca estava seca.'); C.lembra('Deixei ' + quem(f) + ' morrer de sede numa gaiola.'); C.fato('deixouMorrer', { longe: true }); fim(f, 'morto'); } continue; }
      const p = { esperto: 0.13, orgulhoso: 0.08, leal: 0.07, medroso: 0.03 }[f.jeito] * (1.1 - f.conf) * (B.vigia() ? 0.35 : 1) * (G.dia > f.preso ? 1 : 0);
      if (R() < p) { escapa(f, longe); continue; }
      if (f.resg && G.dia >= f.resg && !V().msg) { f.resg = 0; if (!morador(f) && R() < (f.jeito === 'leal' || f.rank === 'chefe' ? 0.5 : 0.25)) B.chama(f.id); else V().msg = { id: f.id, ate: G.dia + 3, est: 0 }; }
      else if (!morador(f) && f.gr !== 'escolta' && f.rank !== 'rival' && G.dia > f.preso + 1 && R() < (f.rank === 'chefe' ? 0.16 : f.jeito === 'leal' ? 0.07 : 0.025)) B.chama(f.id);
    }
    if (V().msg && G.dia > V().msg.ate) { V().msg = null; CARTEIRO.oculto = true; }
    for (const k in V().magoa) if (V().magoa[k].ate <= G.dia) delete V().magoa[k];
  }
  function escapa(f, longe) {   // abriu a grade de noite. Se você está ali, dá para seguir o rastro até o meio-dia
    const B = C.base(), g = { x: f.gx, y: f.gy }; B.abre(f); const p = !longe && C.lugarAberto(g, 650, 1050);
    if (!p) { B.recado('A gaiola está aberta. ' + cap(quem(f)) + ' levou o sono de alguém.'); fim(f, 'fugiu'); return; }
    Object.assign(f, { onde: 'escondido', x: p.x, y: p.y, ate: agora() + 6 * 60 }); delete f.gx; veste(f); C.pegadas(g, p); B.recado('A grade está aberta e a areia, marcada. ' + cap(quem(f)) + ' não pode ter ido longe.');
  }
  // o bando venceu a briga na base, ou passou por lá sem você: leva quem veio buscar
  function levaram(id) { const f = V().l.find(q => q.id === id && q.onde === 'gaiola') || presos().find(q => !morador(q)); if (!f) return ''; C.base().abre(f); fim(f, 'fugiu'); C.lembra('Vieram buscar ' + quem(f) + '. Conseguiram.'); return 'levaram ' + quem(f); }

  // ---------- quem vem negociar ----------
  function mensageiro(dt) {
    const m = V().msg, p = CARTEIRO, b = C.base().estaca(); if (!m) { if (!p.oculto) { if (C.naTela(p) && !eu.sub) { const dx = p.x - eu.x, dy = p.y - eu.y, d = Math.hypot(dx, dy) || 1; C.anda(p, dx / d * 80, dy / d * 62, dt); C.move(p, dt); } else p.oculto = true; } return; }
    const f = V().l.find(q => q.id === m.id && q.onde === 'gaiola'); if (!f || !b) { V().msg = null; return; }
    if (p.oculto) { if ((tMsg -= dt) > 0) return; tMsg = 1; const h = C.hora(); if (!C.base().aqui() || eu.sub || h < 8 || h > 17 || G.torm > 0.2 || G.evento || C.briga()) return; const q = C.lugarAberto(b, 1150, 1600); if (!q || C.naTela(q)) return;
      Object.assign(p, { nome: morador(f) ? 'Alguém da família' : 'Homem do bando', arte: morador(f) ? 'carregadora' : 'bandido2', folha: morador(f) ? 'zuleica' : 'andarilho', roupa: null, ela: morador(f), oculto: false, sub: false, caido: false, atado: false, engaiolado: false, x: q.x, y: q.y, vx: 0, vy: 0 }); return; }
    if (G.falando(p)) { C.anda(p, 0, 0, dt); C.move(p, dt); return; }
    const dx = b.x + 60 - p.x, dy = b.y + 110 - p.y, d = Math.hypot(dx, dy); if (d > 14 && Math.hypot(p.x - eu.x, (p.y - eu.y) * 1.6) > 105) { C.anda(p, dx / d * 78, dy / d * 60, dt); C.move(p, dt); } else { C.anda(p, 0, 0, dt); p.ang = C.angDe(eu.x - p.x, eu.y - p.y); p.dir = C.dirDe(p.ang); C.move(p, dt); if (!m.est) { m.est = 1; balao(p, 'Vim por causa de quem está na gaiola. Só conversar.', 3.4, 0); } }
  }
  function falaMsg() {
    const m = V().msg, f = V().l.find(q => q.id === m.id); if (!f) return; const q = preco(f, 2), n = quem(f), ruim = () => { V().msg = null; if (morador(f)) { if (f.rosto) C.mudaFama('moradores', -0.12); } else C.base().chama(f.id); };
    const vai = () => { V().msg = null; C.base().abre(f); C.lembra(cap(n) + ' foi embora com quem veio buscar.'); fim(f, 'solto'); som.moeda(); };
    abreFala(CARTEIRO.nome, morador(f) ? ['Juntei com os vizinhos. Tem cunha até do menino.', 'É tudo. Deixa eu levar ' + n + ' para casa.'] : ['Bonito lugar. Bem vigiado. Eu contei.', 'O pessoal quer ' + n + ' de volta, e prefere pagar. Desta vez.'], () => escolhas(CARTEIRO.nome, [
      { txt: 'Aceitar as cunhas', info: 'um saco pesado', f: () => { eu.corpo.cunhas += q; vai(); if (morador(f)) C.mudaFama('moradores', -0.1); } },
      { txt: morador(f) ? 'Deixar ir, sem cobrar' : 'Trocar por paz na estrada', f: () => { vai(); if (morador(f)) { C.mudaFama('moradores', 0.02); C.fato('soltouCativo'); } else { C.mudaFama('bandidos', 0.2); aviso('Ele cospe na mão e estende. Negócio fechado.', 3); } } },
      { txt: 'Mandar embora de mãos vazias', f: () => { ruim(); balao(CARTEIRO, morador(f) ? 'Que o deserto te devolva isso.' : 'Então a gente volta. Com mais gente.', 3, 0.2); } }, nada('Pensar mais um pouco')]));
  }

  // ---------- a pancada em quem mora por aqui ----------
  const porTras = c => ((eu.x - c.x) * Math.sin(c.ang) + (eu.y - c.y) * 1.6 * Math.cos(c.ang)) < 0;
  const alvoNuca = c => !c.oculto && !c.caido && !c.cativo && podePegar(c) && !c.guarda && !c.alvoLuta && !['cobrador', 'celso'].includes(c.id) && !!c.sub === !!eu.sub && dist(c, eu) < 100 && porTras(c);
  function nuca(c) {
    const viu = C.olhos().find(p => p !== c && p !== eu && !p.oculto && !p.caido && !p.dorme && !p.fera && !p.amigo && !p.nosso && !p.contratado && p.cativoN === undefined && !!p.sub === !!eu.sub && dist(p, c) < (C.escuro() ? 240 : 400));
    escolhas(c.nome, [{ txt: 'Uma pancada na nuca', off: !!viu, porque: 'Tem gente olhando.', f: () => { if (!alvoNuca(c)) { som.nao(); return aviso('Virou bem na hora.', 1.8); } som.desmaio(); C.vibra(); C.treina('furtivo', 0.25); const f = pega(c, 'chao', { acorda: agora() + 180, fraco: false }); if (!f) return som.nao(); C.fato('prendeuMorador', { x: 0.5 }); aviso('Os joelhos dobram sem um pio.', 2.4); } }, nada('Não fazer nada')]);
  }

  // ---------- o que aparece para usar ----------
  function interativos() {
    const l = []; if (!V() || eu.carrega || G.fala) return l;
    for (const f of V().l) { const p = ator(f); if (p.oculto || !!p.sub !== !!eu.sub || f.onde === 'gaiola' || f.onde === 'costas' || f.livre) continue; l.push({ x: p.x, y: p.y, usa: 'cativo', alcance: { mao: 128, foge: 120 }[f.onde] || 100, ref: p, f }); }
    for (const b of bandidos) if ((apagado(b) || b.apagado > G.t) && b.revistado && !b.oculto && podePegar(b)) l.push({ x: b.x + 8, y: b.y + 4, usa: 'caidoC', alcance: 95, ref: b });
    if (!CARTEIRO.oculto && V().msg) l.push({ x: CARTEIRO.x, y: CARTEIRO.y, usa: 'mensageiroC', alcance: 125 });
    if (eu.agachado) for (const c of povo()) if (Math.abs(c.x - eu.x) < 110 && alvoNuca(c)) l.push({ x: c.x + (eu.x - c.x) * 0.25, y: c.y + (eu.y - c.y) * 0.25, usa: 'nucaC', alcance: 95, ref: c });
    return l;
  }
  const de = n => (/^[oa] /i.test(n) ? 'd' + n[0].toLowerCase() + n.slice(1) : 'de ' + n);
  function rotulo(c) {
    if (c.usa === 'cativo') { const f = c.f, n = quem(f); return f.onde === 'chao' ? 'Abaixar junto ' + de(n) : f.onde === 'foge' ? 'Segurar ' + n : f.onde === 'escondido' ? 'Pegar ' + n : f.onde === 'serve' ? 'Falar com ' + n : guardaPerto(f) ? 'Entregar ' + n + ' aos guardas' : 'Falar com ' + n; }
    if (c.usa === 'caidoC') { const n = c.ref.nome; return 'Abaixar junto ' + de(n === 'bandido' || n === 'vigia' ? 'o bandido' : n); }
    if (c.usa === 'nucaC') return 'Chegar por trás de ' + c.ref.nome; if (c.usa === 'mensageiroC') return 'Falar com quem veio negociar'; return null;
  }
  function usa(c) {
    if (c.usa === 'cativo') { const f = c.f; ({ chao: () => menuCaido(c.ref), foge: () => menuFoge(f), escondido: () => menuFoge(f), serve: () => serve(f), mao: () => (guardaPerto(f) ? entregaOuNao(f) : menuMao(f)) })[f.onde](); return true; }
    if (c.usa === 'caidoC') { menuCaido(c.ref); return true; } if (c.usa === 'nucaC') { nuca(c.ref); return true; } if (c.usa === 'mensageiroC') { falaMsg(); return true; }
    return magoado(c);
  }
  const entregaOuNao = f => entrega(f, guardaPerto(f));
  // quem você levou uma vez não esquece no dia seguinte
  function magoado(c) {
    if (!V() || !c.usa || c.x === undefined || !c.nome || C.mascara()) return false; const k = Object.keys(V().magoa).length && povo().includes(c) ? chave(c) : null, m = k && V().magoa[k]; if (!m) return false;
    abreFala(c.nome, [m.como === 'vendido' ? 'Eu voltei. A pé. Descobri quanto você cobrou por mim.' : um(['Eu lembro da corda. Você, não?', 'Com você eu não falo. Sai da minha frente.']), 'Vai embora.']); return true;
  }

  // ---------- o desenho ----------
  function quadro(p) {   // o quadro de quem está preso (null: o de sempre)
    if (p.cativoN === undefined && !p.cena || p.caido || p.carregado) return null; if (p.engaiolado) return p.pose || 'senta'; if (!p.atado) return null; return p.anda ? 'atado' + (1 + Math.floor(p.ph) % 8) : 'atado0';
  }
  const folha = p => (p.engaiolado || p.atado) && !p.caido ? 'preso/' + p.arte : null;
  function linha(g, a, b, no) {   // a corrente, ou a corda, da sua mão até os punhos
    const mx = (a.x + b.x) / 2, d = Math.hypot(a.x - b.x, a.y - b.y), my = (a.y + b.y) / 2 + Math.max(4, 46 - d * 0.26), n = Math.max(4, Math.round(d / (no === 'algemas' ? 7 : 3)));
    for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t, x = Math.round(u * u * a.x + 2 * u * t * mx + t * t * b.x), y = Math.round(u * u * a.y + 2 * u * t * my + t * t * b.y);
      if (no === 'algemas') { const h = i % 2; g.fillStyle = '#1e2224'; g.fillRect(x - (h ? 2 : 3), y - (h ? 3 : 2), h ? 4 : 6, h ? 6 : 4); g.fillStyle = h ? '#7e8788' : '#aeb6b4'; g.fillRect(x - (h ? 1 : 2), y - (h ? 2 : 1), h ? 2 : 4, h ? 4 : 2); } else { g.fillStyle = '#3a2614'; g.fillRect(x - 2, y - 1, 4, 4); g.fillStyle = i % 3 ? '#b08a56' : '#d8b67e'; g.fillRect(x - 1, y - 1, 3, 2); } }
  }
  function elo() {
    const f = naMao(); if (!f) return null; const p = ator(f); if (p.oculto || eu.caido || dist(p, eu) > 260) return null;
    return { x: p.x, y: p.y, ordem: Math.max(Math.min(eu.y, p.y) + 0.5, Math.max(eu.y, p.y) - 0.5), elo: g => linha(g, { x: eu.x - Math.sin(eu.ang) * 8, y: eu.y - 66 }, { x: p.x + Math.sin(p.ang) * 9, y: p.y - 70 + Math.max(0, Math.cos(p.ang)) * 4 }, f.no) };
  }
  // as folhas de quem está perto chegam antes de precisar delas
  function prepara(t, pede) {
    if (!V()) return null; let ha = null; for (const f of V().l) { const p = ator(f); if (!p.oculto && !!p.sub === !!eu.sub && dist(p, eu) < 1400) { if (['mao', 'gaiola', 'escondido'].includes(f.onde)) pede('preso/' + f.arte, t); if (f.onde === 'chao' && dist(p, eu) < 260 || f.onde === 'mao') { pede('preso/' + f.arte, t); C.CAR.perto(p); ha = p; } } }
    const b = bandidos.filter(b => apagado(b) && !!b.sub === !!eu.sub && dist(b, eu) < 240 && podePegar(b)).sort((a, c) => dist(a, eu) - dist(c, eu))[0]; if (b) { pede('preso/' + b.arte, t); C.CAR.perto(b); } return b || ha;
  }

  // ---------- o que se fala, o save ----------
  function noticia(tipo, nome) { V().novas = [{ d: G.dia, tipo, nome: nome.replace(/^o /, 'um ') }, ...(V().novas || [])].slice(0, 4); }
  function boato() {
    const l = (V().novas || []).filter(n => G.dia - n.d < 9).map(n => ({ vendeu: ['As Correntes passaram com mais um. Alguém vendeu ' + n.nome + '.', 'Quem compra, a gente sabe. Quem vende é que ninguém diz alto.'], vendeuMorador: ['Venderam ' + n.nome + ' para as Correntes. Gente daqui. Gente nossa.', 'Eu servi essa pessoa nesta mesa.'], soltou: ['Dizem que ' + n.nome + ' foi solto na estrada, com as duas mãos e os dois sapatos.', 'Isso não acontece. Alguém está ficando mole, ou ficando gente.'] })[n.tipo]).filter(Boolean);
    const s = (V().sumidos || []).filter(n => G.dia > n.d && G.dia - n.d < 7); if (s.length) l.push([um(s).nome + ' não abriu a porta ontem.', 'Nem bilhete, nem mala. A porta estava só encostada.']);
    return l.length ? um(l) : null;
  }
  const dados = () => ({ ...V(), l: V().l.filter(f => f.onde !== 'foge').map(f => ({ ...f, onde: f.onde === 'costas' ? f.no ? 'mao' : 'chao' : f.onde, alvo: null, x: Math.round(f.x), y: Math.round(f.y) })) });
  function comeca(d) {
    for (const p of A) Object.assign(p, { oculto: true, carregado: false, atado: false, engaiolado: false, caido: false, ordem: undefined }); for (const b of bandidos) b.cativo = false; for (const p of povo()) if (p.cativo) { p.cativo = false; p.oculto = false; }
    G.cat = { l: [], n: 0, fora: {}, magoa: {}, novas: [], sumidos: [], msg: null, ...(d ? JSON.parse(JSON.stringify(d)) : {}) }; rastro = []; antes = 0; T = 0; empaca = 0;
    V().l = (Array.isArray(V().l) ? V().l : []).filter((f, i, l) => f && Array.isArray(f.o) && COM_PRESO.has(f.arte) && l.findIndex(q => q.a === f.a) === i && (f.o[0] !== 'c' || daChave(f.o[1])) && (f.onde !== 'gaiola' || C.base().existe(f.gx, f.gy)));
    for (const f of V().l) { const o = original(f); if (o && !f.generico) { o.cativo = true; o.oculto = true; if (f.o[0] !== 'c') Object.assign(o, { caido: true, revistado: true, ia: 'caido' }); } if (f.onde === 'mao') Object.assign(f, { x: eu.x - 46, y: eu.y + 10, sub: !!eu.sub }); veste(f); }
    if (V().alg) { delete V().alg; const b = bandidos.find(b => b.procurado); if (b) { C.vesteProcurado(b); b.arte = b.arte || 'dente'; Object.assign(b, { x: eu.x + 50, y: eu.y + 20, sub: eu.sub }); const f = pega(b, 'mao', { no: 'algemas', acorda: 0 }); if (f) { aperta(f); veste(f); } } }
  }
  const vel = () => { const f = naMao(); return !f ? 1e9 : empaca > 0 ? 34 : f.enfaixado || !f.ferida ? 1e9 : 82; };
  return { dono, linha, comeca, dados, passo, dia, interativos, rotulo, usa, quadro, folha, elo, prepara, apaga, acordam, acaba, mata, pega, prende, entrega, vende, fim, solta, liberta, engaiola, nasCostas, doOmbro, pousou, falta, acordouNasCostas, menuCaido, menuGaiola, menuMao, dentro, levaram, vel, naMao, fichaDe, ator, presos, boato, nuca, podePegar, comprador, guardaPerto, conversa, pergunta, resgate, trabalho, cuida, escapa, aperta, falaMsg, CARTEIRO, A, quem,
    trapo: () => conta(bolsa(), 'trapos') };
}
