// Rahal, mini MVP: v56, quem mora nas terras novas: a Vila na Pedra, o Mosteiro dos Peregrinos e Os de Baixo.
// Ninguém aqui dá tarefa. Eles falam do lugar; o que a pessoa faz com isso é com ela.
import { LUGARES_NOVOS as N } from './terras.js?v=95';

export const PROSA_POVO = {
  jandira: [
    ['Minha avó cavou a primeira casa com uma colher de pedreiro. Uma parede por filho.', 'Ela teve nove.'],
    ['De dia a sombra do paredão é nossa água. Quem anda no meio-dia aqui é turista ou é doido.'],
    ['O bando do Cascalho não sobe até aqui. Não é bondade. É que uma pedra solta lá de cima não erra.'],
    ['Já me ofereceram um ovo da Mãe. Morno ainda. Eu disse: devolve, antes que ela conte.', 'Ele riu. A gente achou o chapéu.'],
  ],
  tibo: [
    ['Pedra fala. Se bate e ela canta, é boa. Se bate e ela cala, sai de baixo.'],
    ['Tem cobre bom na ponta sul do cânion. Verde feito mofo. Eu não vou mais lá. O joelho não deixa e a Mãe também não.'],
    ['O arco da Passagem ninguém fez. O vento fez. Levou mais tempo que eu.'],
    ['Grita uma vez no corredor estreito e conta quantas vezes volta. Menos de três, tem alguém no caminho.'],
  ],
  irani: [
    ['Cabra olha para cima antes de gente. Quando todas param de mastigar, eu já estou debaixo da pedra.'],
    ['Aquela ali subiu numa parede reta. Reta! Eu juro. Depois não sabia descer.'],
    ['Eu vi a Torre uma vez, do alto. Parece um risco no céu. Pisca.'],
  ],
  abade: [
    ['Todo dia, na mesma hora, a Torre diz a mesma coisa. Quarenta anos escutando e nós entendemos três palavras.', 'A segunda é "volta".'],
    ['A tempestade não é castigo. É porta fechada. Há uma diferença, e ela está em quem fechou.'],
    ['Os que foram de peito aberto, o vento devolveu. Alguns, dias depois. Alguns, mais velhos do que deviam.'],
  ],
  novica: [
    ['Eu escrevo tudo que o rádio diz. Até o chiado. O chiado muda na lua cheia.'],
    ['Pss. Escuta... não. Era o vento. Quase sempre é o vento.'],
    ['Onde o raio cai, a areia vira vidro. Se encostar no ouvido, dizem que dá para ouvir a Torre. Eu ouvi o mar. O que é um mar?'],
  ],
  zinco: [
    ['Está vendo o muro branco? Do lado de lá jogam comida fora. Do lado de cá a gente aprende o horário.'],
    ['Passe para a Arca? Fala baixo. Papel eu tenho. Selo eu faço. O que me falta é o nome de alguém que não exista.', 'Um dia desses.'],
    ['O portão abre para água, para sal rosa e para quem nasceu do lado certo. Você trouxe água?'],
  ],
};
// [id, nome, folha antiga (só se a nova não chegar), x, y, extra]
const L = N.vilapedra, M = N.mosteiro, D = N.debaixo;
export const POVO = [
  ['jandira', 'Jandira', 'celeste', L.x + 40, L.y - 190, { loja: 'jandira', ela: true, alcance: 140 }],
  ['tibo', 'Mestre Tibo', 'andarilho', L.x - 330, L.y - 30, { anda: 170 }],
  ['irani', 'Irani', 'zuleica', L.x + 430, L.y + 230, { ela: true, anda: 420 }],
  ['abade', 'Abade Severo', 'andarilho', M.x - 60, M.y + 130, { alcance: 130 }],
  ['novica', 'Noviça Lúmen', 'zuleica', M.x + 210, M.y + 250, { ela: true, anda: 240 }],
  ['zinco', 'Zinco', 'escamado', D.x + 40, D.y + 110, { loja: 'zinco', alcance: 130 }],
];

export function criaPovo(C) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao } = C;
  const l = POVO.map(([id, nome, folha, x, y, ex]) => { const c = C.cid(id, nome, folha, x, y, { ...ex, anda: false, povo: true }); c.roda = ex.anda || 0; c.casaP = { x, y }; return c; });
  const tchau = { txt: 'Até mais', f: () => {} };
  function fala(c) {
    const corpo = eu.corpo, volta = () => fala(c), n = G.conversa[c.id] || 0, prosa = { txt: 'Conversar', f: () => C.prosa(c.id, c.nome, volta) };
    if (c.id === 'jandira') return abreFala(c.nome, n ? [['Entra na sombra. O preço é o mesmo, mas a conversa melhora.'], ['Ainda inteiro. O cânion gostou de você.']][G.dia % 2] : ['Gente de fora! Cuidado com a cabeça, a porta é baixa. Todas são.', 'Jandira. Troco de tudo, menos ovo.'], () => escolhas(c.nome, [
      { txt: 'Negociar', f: () => C.abreLoja('jandira') }, ...C.caravana('jandira', volta),
      { txt: 'Dormir na casa fresca (quatro cunhas)', off: corpo.cunhas < 4, porque: 'Faltam cunhas.', f: () => {
        if (eu.need.sono < 0.3) return C.aviso('Você não está com sono.', 2);
        corpo.cunhas -= 4; som.moeda(); C.dormir(true);
      } }, { txt: 'Perguntar da água do deserto', f: () => abreFala(c.nome, C.daAgua([0, 1]), volta) }, prosa, tchau]));
    if (c.id === 'abade') { const mal = eu.sangra > 0.02 || eu.vida < 0.9 || Object.values(eu.ferida).some(v => v > 0.1), r = C.torre(); return abreFala(c.nome, n ? [r ? 'O vento está alto. Fique do lado de dentro do sino.' : 'O rádio falou de madrugada. Chegue. Escute.'] : ['Aqui ninguém pergunta quem você é. Só se quer ouvir.', 'O Mosteiro cura de graça. Sempre curou.'], () => escolhas(c.nome, [
      { txt: 'Pedir que cuidem dos seus ferimentos', off: !mal, porque: 'Você não está machucado.', f: () => {
        eu.sangra = 0; eu.vida = 1; for (const k in eu.ferida) if (typeof eu.ferida[k] === 'number') eu.ferida[k] = Math.max(0, eu.ferida[k] - 0.6); som.enfaixa(); C.passaHoras(2);
        abreFala(c.nome, ['Mãos frias, pano limpo, cheiro de erva. Ninguém fala. O rádio chia.', '...Pronto. Agora escute um pouco. É só o que pedimos.']);
      } },
      { txt: 'Pedir chá de acordar (doze cunhas)', off: corpo.cunhas < 12, porque: 'Faltam cunhas.', f: () => { corpo.cunhas -= 12; som.moeda(); C.da('chaAcordar'); abreFala(c.nome, ['É o que nos mantém de pé na vigília. Depois ele cobra.'], volta); } },
      { txt: 'Encostar o ouvido no rádio', f: () => { som.interferencia(); abreFala('O rádio', [['(Chiado.)', '(Uma voz, muito longe, conta números de trás para frente. Para no sete.)'], ['(Chiado.)', '(Alguém respira. Depois, bem claro: "ainda não".)'], ['(Nada. Nem chiado. Por um instante, nem o vento.)']][G.dia % 3], volta); } },
      prosa, tchau])); }
    if (c.id === 'novica') return abreFala(c.nome, n ? ['Psiu. ...Pode falar. Já passou.'] : ['Ah! Você existe. Desculpa. De costas eu confundo gente com interferência.'], () => escolhas(c.nome, [
      C.conta(corpo.grade, 'vidroRaio') > 0 && { txt: 'Dar um vidro de raio', f: () => {
        C.tira(corpo.grade, 'vidroRaio', 1); G.conversa.vidros = (G.conversa.vidros || 0) + 1; corpo.cunhas += 52; som.moeda();
        abreFala(c.nome, G.conversa.vidros === 1 ? ['Inteiro! Olha a luz lá dentro.', 'Leva o que tem na caixa das esmolas. Ninguém aqui come cunha.'] : ['Mais um para o coro. Obrigada.']);
      } }, prosa, tchau].filter(Boolean)));
    if (c.id === 'zinco') return abreFala(c.nome, C.arca().cheiroso() ? ['Sabão. Eu sinto daqui. Então você entrou.', 'Não me conta como. Me conta quanto custa a rolha do vinho.'] : n ? [['Compro, vendo, esqueço. Nessa ordem.'], ['Você de novo. Bom sinal: gente morta não volta.']][G.dia % 2] : ['Não é por aí. Ali é o portão deles. Aqui é o nosso.', 'Zinco. O que cai do muro passa pela minha mão.'], () => escolhas(c.nome, [{ txt: 'Negociar', f: () => C.abreLoja('zinco') }, C.arca().passeFalso(volta), prosa, tchau].filter(Boolean)));
    C.prosa(c.id, c.nome);
  }
  // quem trabalha fora anda um pouco em volta de casa; de noite, para dentro
  function passo(dt) {
    const h = C.hora(), dentro = h < 5.5 || h > 21.5;
    for (const c of l) {
      const longe = dist(c, eu) > 2200;
      if (c.roda) { if (c.oculto !== dentro && (longe || !C.naTela(c))) c.oculto = dentro; }
      if (!c.roda || c.oculto || longe) continue;
      if (G.falando(c)) { c.alvo = null; c.espera = 2; C.anda(c, 0, 0, dt); C.move(c, dt); continue; }
      c.espera = (c.espera || 0) - dt;
      if (!c.alvo) { if (c.espera < 0) { const a = R() * 6.28, d = entre(0.3, 1) * c.roda; c.alvo = { x: c.casaP.x + Math.cos(a) * d, y: c.casaP.y + Math.sin(a) * d * 0.6, t: 9 }; } C.anda(c, 0, 0, dt); C.move(c, dt); continue; }
      const dx = c.alvo.x - c.x, dy = c.alvo.y - c.y, d = Math.hypot(dx, dy); c.alvo.t -= dt;
      if (d < 14 || c.alvo.t < 0) { c.alvo = null; c.espera = entre(3, 9); C.anda(c, 0, 0, dt); } else C.anda(c, dx / d * 52, dy / d * 42, dt);
      C.move(c, dt);
      if (c.id === 'irani' && R() < dt * 0.02 && C.naTela(c)) balao(c, ['Ê, malhada!', 'Desce daí!', 'Ôoo, cabra!'][R() * 3 | 0], 2.5);
    }
  }
  return { l, fala, passo };
}
