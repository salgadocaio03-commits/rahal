// Rahal, mini jogo: o Mar de Dunas (26/12/2026). É a região mais vazia, de propósito: a feira do pano azul só existe em duas noites a
// cada volta das luas, a carroça grande só aparece quando o vento quer, e de manhã não sobra nem a marca.
// O que é o bicho de baixo e por que a Guilda nega a rota ficam sem resposta. Estado que o save guarda: G.reg.dunas.
import { criaRegiao } from './regiao.js?v=83';
import { some, dicas } from './povoado.js?v=83';
import { viva, K0 } from './salas.js?v=83';
import { FEIRA, ENTERRADA } from './fora.js?v=83';
import { ESTACAS, PARADAS_POVO, LUGARES_NOVOS as N } from './terras.js?v=83';
const L = (dx, dy, ex) => ({ x: FEIRA.x + dx, y: FEIRA.y + dy, ...ex }), DIA = 14;
const GENTE = [
  ['faisco', 'Faísco', 'o Faísco', 'andarilho', 0, [[0, L(-110, 230, { ronda: 40, fogo: 1 })]]],
  ['alvina', 'Alvina', 'a Alvina', 'celeste', 1, [[0, L(-430, 18, { dir: 0 })]]],
  ['jua', 'Cego Juá', 'o Cego Juá', 'andarilho', 0, [[0, L(120, 200, { dir: 6, toca: 1 })]]],
  ['sume', 'Sumé', 'o Sumé', 'andarilho', 0, [[0, L(330, 250, { ronda: 50 })]]],
];
export const DICA = dicas(GENTE), MERC = { id: 'sume', nome: 'Sumé', folha: 'andarilho', arma: 'lanca', estilo: 'lanca', preco: 70, x: FEIRA.x, y: FEIRA.y + 300, cab: null, roupa: {}, lar: 'a areia', vida: 1.2, desc: 'Eu não sei ler mapa. Nunca precisei. Pergunte para que lado, e eu digo.' };
const TOCA = ESTACAS[Math.floor(ESTACAS.length / 2)];
export const LUTA = [{ arma: 'sabre', x: TOCA[0] + 170, y: TOCA[1] + 60, nome: 'O Falso Guia', grupo: 'sumido', cacado: 'falso', vida: 2, manha: 3, roupa: { tronco: 'manto', cabeca: 'turbante', pernas: 'calca', pes: 'sandaliaDuna' } }];
export const QUADRO = [{ id: 'falso', nome: 'O Falso Guia', paga: 220, longe: true, onde: 'muda as estacas azuis de lugar; quem segue o pano dele não chega' }];
export const PROSA = {
  faisco: [['Fogo não gosta de areia. A gente se encontra aqui para eles fazerem as pazes.'], ['Uma vez soltei um rojão e a areia lá longe respondeu. Um estrondo por baixo. Nunca mais soltei para aquele lado.'], ['Cada rojão leva um nome escrito dentro. Não conto de quem.']],
  alvina: [['A areia guarda tudo que cai nela. Eu só separo por cor.'], ['Esta aqui canta. Esta não. Esta canta, mas só para mim.'], ['Feira boa é a que não deixa rastro. Se amanhã você achar um grão azul, não fui eu.']],
  jua: [['A corda do meio é de tripa de um bicho que não tem nome. Só toca com as duas luas.'], ['Não enxergo a lua. Escuto. Quando as duas estão cheias, a areia para de roçar.'], ['Toco para quem está em cima. Quem está embaixo escuta também. Acho que gosta.']],
  sume: [['Duna não muda de lugar. O lugar é que muda de duna.'], ['Norte é o lado em que o vento some. Você sente na nuca.'], ['Meu avô se perdeu uma vez. Achou três coisas que ninguém tinha achado. Morreu contando que não estava perdido.']],
};
const OI = {
  faisco: [['Chega perto! Mais perto! Agora longe!', 'Faísco. O barulho sou eu.'], ['Duas luas! Dois rojões! É a conta certa!'], ['Quer brincar de estátua? A Nur inventou. Eu sou o vento.']],
  alvina: [['Põe a mão aqui. Sente? É de um lugar onde você não esteve.', 'Alvina. Hoje se troca. Amanhã eu não existo.'], ['Você veio de novo. A areia te trouxe ou você trouxe a areia?'], ['Olha com a mão. Com o olho todo mundo olha.']],
  jua: [['Passo novo. Pisa com o calcanhar. Vai cansar.', 'Juá. A rabeca é minha, a música é de quem ficar.'], ['Senta. Esta aqui é comprida.'], ['Shh. Agora vem a parte que eu não sei.']],
  sume: [['Você veio do ' + 'oeste. Tem poeira de lá na bota.', 'Sumé. Se quiser chegar em algum lugar, me diz qual.']],
};
const ACHA = [['bronze', 3, 'Peças de bronze, embrulhadas em pano azul. O nó é antigo.'], ['perfume', 2, 'Dois frascos de perfume. Um deles, pela metade.'], ['cunha', 130, 'O cofre da caravana. Aberto. Ninguém levou: não deu tempo, ou não adiantava.'], ['ferroCeu', 1, 'Um pedaço de ferro do céu, embrulhado como quem embrulha pão.']];

export function cria(C) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao, aviso, naTela } = C;
  const daFeira = d => C.duasCheias(d) || C.duasCheias(d - 1), aberta = () => { const h = C.hora(); return h >= 19 ? daFeira(G.dia) : h < 5 ? daFeira(G.dia - 1) : false; };
  const D = { id: 'dunas', L: FEIRA, GENTE, SALAS: [viva('enterradaD')], merc: 'sume', saida: L(0, 300), OI, NOVAS: {}, raio: 2400, foi: () => !aberta(), fora: some(L(0, 60)),
    novo: () => ({ feiras: 0, ultF: 0, estatua: 0, grande: 0, vento: -1, areia: 0, achou: [0, 0, 0, 0], levou: 0 }),
    FALA_RUA: { fogo: ['Olha o céu!', 'Um, dois...', 'Afasta, afasta!'], toca: ['...', 'Mmm-mm.', 'Esta é de quem foi.'] },
    PAPO: [['faisco', 'jua', 'Alto demais?', 'Alto. Demais, não.'], ['alvina', 'faisco', 'Queimou o meu pano.', 'Ficou bonito.', 'Ficou. Mas queimou.'], ['jua', 'alvina', 'Que cor tem hoje?', 'Azul.', 'Ontem também era.']],
    FRIO: ['Hoje a feira já acabou. Para você.'],
    SERV: { alvina: { loja: 'feira', lojaTxt: 'Trocar', bicho: 'pisaleve', bichoTxt: 'Comprar a Pisa-leve' } }, boatos: () => [['...']],
    ops(c, z, volta) {
      if (c.id === 'faisco') return [{ txt: 'Brincar de estátua', off: z.estatua === G.dia || !!jogo, porque: 'Já brincamos hoje.', f: () => { abreFala(c.nome, ['A rabeca toca, você anda. A rabeca para, você vira pedra.', 'Quatro vezes. Se eu vir um dedo mexer, perdeu. E andar tem de andar: pedra parada não ganha.'], comecaJogo); } }, { txt: 'Pedir um rojão no céu', off: z.rojao === G.dia, porque: 'Por hoje chega de barulho.', f: () => { z.rojao = G.dia; solta(c.x, c.y - 60); } }];
      if (c.id === 'jua') return [{ txt: 'Sentar e ouvir', f: () => { C.passaHoras(1); eu.need.sono = Math.max(0, eu.need.sono - 0.15); P.conf(0.05); abreFala(c.nome, ['(A música sobe, dobra uma duna e desce do outro lado.)', '(Quando acaba, a sua mão está no peito e você não lembra de ter posto.)'], volta); } }, { txt: 'Perguntar quem inventou a música', f: () => abreFala(c.nome, ['Ninguém. Eu ouvi embaixo da areia e copiei.', 'Copiei mal. O de baixo é melhor.'], volta) }];
      if (c.id === 'sume') return [{ txt: 'Perguntar para que lado', f: () => rumos(c, volta) }];
      return [];
    } };
  const P = criaRegiao(C, D), Z = P.Z, tudo = C.coisas.filter(c => c.rgi === 'dunafeira'), grande = C.coisas.filter(c => c.rgi === 'dunagrande' || c.usa === 'enterradaD'), sume = P.de('sume');
  let jogo = null, ceu = [], ultA = null, eraAberta = false;
  // ---------- para que lado fica: o Sumé sabe sem mapa ----------
  const LADO = ['leste', 'sudeste', 'sul', 'sudoeste', 'oeste', 'noroeste', 'norte', 'nordeste'], lado = p => LADO[(Math.round(Math.atan2(p.y - eu.y, p.x - eu.x) * 4 / Math.PI) + 8) % 8], longe = p => { const d = dist(p, eu); return d < 4000 ? 'Perto. Antes da sede.' : d < 12000 ? 'Meio dia de pé na areia.' : d < 30000 ? 'Longe. Leva água para ir e para se arrepender.' : 'Muito longe. Eu iria. Você, não sei.'; };
  function rumos(c, volta) {
    const povo = PARADAS_POVO[G.dunas ? G.dunas.parada : 0], l = [['O povo do pano azul', { x: povo[0], y: povo[1] }], ['A água mais perto', C.aguaPerto()], ['A cidade grande', C.cidade], ['O osso do mundo', N.osso], ['O lugar da feira', FEIRA]].filter(q => q[1]);
    escolhas(c.nome, [...l.map(([txt, p]) => ({ txt, f: () => { c.dir = 0; abreFala(c.nome, [(dist(p, eu) < 700 ? 'Aqui. Você está em cima.' : 'Para o ' + lado(p) + '. ' + longe(p))], volta); } })), P.tchau]);
  }
  // ---------- a brincadeira de estátua ----------
  function comecaJogo() { jogo = { n: 0, f: 'toca', t: 4, andou: 0 }; Z().estatua = G.dia; balao(P.de('faisco'), 'Vale!', 1.6, 0); }
  function passoJogo(dt) {
    if (!jogo) return; const f = P.de('faisco'), v = Math.hypot(eu.vx, eu.vy); if (dist(eu, f) > 900 || eu.caido) { jogo = null; return; } if (G.fala || G.menu) return; jogo.t -= dt;
    if (jogo.f === 'toca') { jogo.andou += v * dt; if (jogo.t <= 0) { if (jogo.andou < 90) { balao(f, 'Pedra parada não ganha!', 2.4, 0); jogo = null; return; } jogo.f = 'para'; jogo.t = 2.2; som.assobio(); balao(f, 'Pedra!', 1.4, 0); } }
    else if (jogo.t < 1.7 && v > 14) { balao(f, 'Eu vi! Eu vi o pé!', 2.4, 0); som.risada ? som.risada() : 0; jogo = null; }
    else if (jogo.t <= 0) { if (++jogo.n >= 4) { jogo = null; P.conf(0.15); const premio = P.tem('mascaraLua') ? 'areiaCanta' : 'mascaraLua'; P.da(premio); som.achou(); solta(f.x, f.y - 60); balao(f, 'Pedra de verdade! Leva, é sua!', 3, 0); aviso(P.ITENS[premio].nome + '.', 2.6); C.lembra('Ganhei na brincadeira de estátua, na feira das duas luas.'); } else { jogo.f = 'toca'; jogo.t = entre(2.6, 5); jogo.andou = 0; balao(f, ['Anda!', 'Vai!', 'Dança!'][jogo.n % 3], 1.4, 0); } }
  }
  function solta(x, y) { ceu.push({ x, y, t: 0, cor: ['#ffd060', '#7ab8ff', '#ff8a6a', '#c8a0ff'][R() * 4 | 0], v: Array.from({ length: 26 }, (_, i) => [Math.cos(i * 0.242) * entre(0.6, 1), Math.sin(i * 0.242) * entre(0.6, 1)]) }); som.assobio(); }
  function rojao() { if (!P.tem('rojao')) return; P.tira('rojao'); solta(eu.x, eu.y - 90); for (const f of C.feras) if (!f.caido && !f.morto && f.inimigo && !f.sub && dist(f, eu) < 1100) { f.ia = 'volta'; f.alvoLuta = null; f.fraco = true; f.medo = G.t + 14; } C.barulho(eu.x, eu.y, 1600); aviso('Sobe, estoura, e tudo que tem quatro patas lembra de outro compromisso.', 3); }
  // ---------- o que aparece e some ----------
  function poe(ja) { const on = aberta(); if (ja || on !== ultA) { const vendo = !eu.sub && dist(eu, FEIRA) < 1500; if (!ja && vendo && !on) { /* de manhã, na sua frente, o vento leva */ aviso('O vento passa uma vez. Quando a areia assenta, não tem feira nenhuma.', 4); som.vento_golpe(0.3); for (const c of P.l) if (!c.contratado) { C.faisca(c.x, c.y - 30, '#e0b878', 12); c.oculto = true; } if (!Z().viuFim) { Z().viuFim = 1; C.lembra('A feira das duas luas some de manhã. Não fica nem a marca.'); } } ultA = on; for (const c of tudo) C.liga(c, on); C.apagaRastros && !on && C.apagaRastros(1); if (on && Z().ultF !== G.dia) { Z().ultF = G.dia; } } }
  function poeGrande(ja) { const z = Z(), v = G.dunas ? G.dunas.vento : 0; if (z.vento !== v && (ja || eu.sub ? !dentro() : dist(eu, ENTERRADA) > 1800)) { z.vento = v; const s = Math.sin(v * 91.7 + 13.1) * 43758.5; z.grande = s - Math.floor(s) < 0.42 ? 1 : 0; z.areia = 0; if (z.grande && z.levou) { z.achou = z.achou.map(d => (d && G.dia - d > 12 ? 0 : d)); } } for (const c of grande) { c.oculto = !z.grande; if (c.nome) C.liga(c, !!z.grande); } }
  // ---------- dentro da carroça: a areia desce enquanto se mexe ----------
  const dentro = () => { const q = eu.sub && C.casaEm(eu.x, eu.y); return !!q && q.id === 'enterradaD'; }; let chiou = 0;
  function passoAreia(dt) {
    const z = Z(); if (!dentro()) { if (z.areia > 0) z.areia = Math.max(0, z.areia - dt * 0.02); return; }
    z.areia += dt / 95 * (Math.hypot(eu.vx, eu.vy) > 20 ? 1 : 0.45) * (eu.estado === 'abre' ? 2 : 1); if ((chiou -= dt) < 0) { chiou = 5 - z.areia * 3; som.cascalho(0.12 + z.areia * 0.3); }
    if (z.areia > 0.7 && !z.avisou) { z.avisou = 1; aviso('O teto geme. A areia já passa do joelho.', 2.6); }
    if (z.areia >= 1) { z.areia = 0; z.avisou = 0; z.grande = 0; eu.vida = Math.max(0.12, eu.vida - 0.35); eu.fol = 0; C.sai('enterradaD', { x: ENTERRADA.x + 60, y: ENTERRADA.y + 110 }); C.treme(0.6); C.vibra(1, 500); C.passaHoras(1); aviso('Tudo desce de uma vez. Você sai cavando com as mãos, e a carroça fica.', 4); for (const c of grande) { c.oculto = true; if (c.nome) C.liga(c, false); } }
  }
  // ---------- o Falso Guia: de noite, perto das estacas; some na areia quando apanha ----------
  const falso = C.bandidos.find(b => b.cacado === 'falso'); let some0 = 0;
  // escondido, ninguém pensa por ele: quem conta o tempo é o passo da região
  function passoFalso(dt) {
    if (some0 <= 0) return; some0 -= dt; const b = falso; if (b.caido || eu.sub || dist(b, eu) > 2000) { some0 = 0; b.oculto = false; return; } b.oculto = some0 > 0; if (b.oculto) return;
    b.x = eu.x - Math.cos(eu.ang) * 190; b.y = eu.y - Math.sin(eu.ang) * 130; b.ia = 'luta'; b.alvoLuta = null; som.em(b.x).cascalho(0.8); C.faisca(b.x, b.y - 20, '#e0b878', 20);
  }
  function cuida(b, dt) {
    if (b !== falso || b.caido) return false;
    if (some0 > 0) return true;
    if (b.ia === 'luta' && b.vida < 0.55 && !b.sumiuJa) { b.sumiuJa = true; some0 = 1.5; C.faisca(b.x, b.y - 30, '#e0b878', 26); som.em(b.x).cascalho(1); aviso('Um punhado de areia no rosto. Ele não está mais ali.', 2); return true; }
    if (b.ia !== 'luta') b.sumiuJa = false; return false;
  }
  const rotulo = c => (c.usa === 'estacaD' && !falso.caido && ESTACAS.indexOf(TOCA) === c.n ? 'Olhar a estaca' : null), usa = c => { if (c.usa !== 'estacaD' || ESTACAS.indexOf(TOCA) !== c.n || falso.morreuT || falso.caido) return false; abreFala('A estaca', ['O pano é azul, mas é novo. Azul demais. O nó aponta para onde não tem nada.', 'A areia em volta foi alisada com a mão.']); return true; };
  function passo(dt) {
    P.passo(dt); if (sume.contratado && sume.x === undefined) return; poe(); poeGrande(); passoFalso(dt); passoJogo(dt); passoAreia(dt); for (const r of ceu) r.t += dt; ceu = ceu.filter(r => r.t < 2.6);
    for (const r of ceu) if (r.t > 0.7 && !r.fez) { r.fez = 1; som.em(r.x).erupcao(); C.treme(0.08); }
    const on = aberta(); if (on && !eraAberta && !eu.sub && dist(eu, FEIRA) < 9000 && dist(eu, FEIRA) > 1400) C.sinal('feiraLonge', 'Uma rabeca, muito longe. No deserto, de noite, com as duas luas.'); eraAberta = on;
    if (on && !eu.sub && !G.fala && dist(eu, FEIRA) < 1300 && R() < dt * 0.02) solta(FEIRA.x + entre(-300, 300), FEIRA.y - 200); const f = C.carga('pisaleve'); if (f && !f.contratado) { if (!f.dono) f.oculto = f.daFeira = !on; else if (f.daFeira) f.oculto = f.daFeira = false; }   // comprada, ela nunca mais some com a feira
    if (on && dist(eu, FEIRA) < 1200 && Z().foi !== G.dia && !eu.sub) { if (!Z().feiras) C.lembra('Achei a feira das duas luas. Lanterna, rabeca, troca.'); Z().foi = G.dia; Z().feiras++; }
  }
  function desenhaCeu(g, ox, oy, VW, VH) {
    for (const r of ceu) { const x = r.x - ox, y = r.y - oy; if (r.t < 0.7) { g.fillStyle = '#ffe8a0'; g.fillRect(x - 2, y - r.t * 420, 4, 12); continue; } const k = (r.t - 0.7) / 1.9, a = 1 - k, R0 = 190 * Math.sqrt(k); g.globalAlpha = Math.max(0, a); g.fillStyle = r.cor; for (const [dx, dy] of r.v) { g.fillRect(x + dx * R0 - 2, y - 294 + dy * R0 + k * k * 60, 4, 4); g.fillRect(x + dx * R0 * 0.6 - 1, y - 294 + dy * R0 * 0.6 + k * k * 40, 3, 3); } g.globalAlpha = 1; }
    if (!eu.sub && aberta()) { const dx = FEIRA.x - ox - VW / 2, dy = FEIRA.y - oy - VH / 2, d = Math.hypot(dx, dy); if (d < 9000 && (Math.abs(dx) > VW / 2 || Math.abs(dy) > VH / 2)) { const k = Math.min(VW / 2 / Math.abs(dx || 1), VH / 2 / Math.abs(dy || 1)), px = VW / 2 + dx * k, py = VH / 2 + dy * k, r = 230 * (1.15 - d / 11000), q = g.createRadialGradient(px, py, 0, px, py, r); q.addColorStop(0, `rgba(120,150,255,${0.34 * (1 - d / 9800)})`); q.addColorStop(1, 'rgba(120,150,255,0)'); g.fillStyle = q; g.fillRect(px - r, py - r, r * 2, r * 2); } }
    if (dentro()) { const h = VH * 0.42 * Z().areia; g.fillStyle = 'rgba(206,160,96,.55)'; g.fillRect(0, VH - h, VW, h); for (let i = 0; i < 40 * (0.3 + Z().areia); i++) { const x = (i * 97.3) % VW, y = (G.t * 240 + i * 61) % VH; g.fillStyle = 'rgba(230,190,120,.5)'; g.fillRect(x, y, 2, 9); } }
  }
  const luzes = l => { if (!eu.sub && ultA && dist(eu, FEIRA) < 1800) l.push([FEIRA.x, FEIRA.y + 210, 560, '190,175,235', 0.7]); if (!eu.sub && ultA) for (const c of tudo) if (c.nome === 'poste_lanterna' && naTela(c)) l.push([c.x, c.y - 180, 240, '150,180,255', 0.85], [c.x, c.y, 150, '150,180,255', 0.4]); for (const r of ceu) if (r.t > 0.7) l.push([r.x, r.y - 200, 520, '255,230,170', Math.max(0, 1 - (r.t - 0.7) / 1.2)]); };
  const USA = {
    enterradaD: [() => (Z().grande ? 'Entrar na carroça enterrada' : null), () => { Z().avisou = 0; C.entraCasa('enterradaD'); if (!Z().levou) { Z().levou = 1; C.lembra('Entrei numa carroça grande, enterrada nas dunas. A areia não gosta de visita.'); } }],
    achaD: ['Procurar aqui', c => { Z().areia += 0.07; P.revira(c, 'achou', ACHA, 2); }], cartaD: ['Ler a carta na mesa', () => abreFala('Uma carta sem envelope', ['"Mestre, a rota existe. Eu estou nela. O senhor pode carimbar o que quiser."', '"Ele passou por baixo hoje de manhã. Não fez nada. Acho que estava contando."'])],
  };
  function comeca(d) { P.comeca(d); jogo = null; ceu = []; ultA = null; some0 = 0; eraAberta = false; poe(true); poeGrande(true); }
  return { ...P, comeca, passo, dia: () => {}, cuida, ceu: desenhaCeu, luzes, USA, rotulo, usa, aberta, daFeira, falso, solta, rojao, comecaJogo, jogo: () => jogo, dentro, grande, tudo, poe, poeGrande, NOVAS: {}, OI, sumeGuia: () => !!P.comigo() };
}
void K0; void DIA;
