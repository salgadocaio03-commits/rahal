// Rahal, mini jogo: a Vila na Pedra viva (26/12/2026). Dez pessoas com casa, trabalho e hora de tudo; o bar da Nhá Firma, o cofre do
// Seu Abílio, o curral do Rosalvo e a briga da vila com o Cascalho. Nada aqui é tarefa nem avisa: a pessoa ouve, vê e mexe se quiser.
// Estado que o save guarda: G.vp. A mina de cobre e a cidade velha ficam em cobre.js.
import { LUGARES_NOVOS as N } from './terras.js?v=83';
import { ITENS } from './itens.js?v=83';

const L = N.vilapedra, P = (dx, dy, ex) => ({ x: L.x + dx, y: L.y + dy, ...ex });
export const SALA_BAR = [56400, 131000, 900, 600], SALA_ABILIO = [58700, 131000, 700, 420];
export const ROLDANA = { x: L.x - 930, y: L.y - 300 }, MIRANTE = { x: L.x + 690, y: L.y + 300 }, CURRAL = { x: L.x - 820, y: L.y + 480 }, BAR = { x: L.x + 1080, y: L.y + 60 };
export const PORTA_BAR = { x: BAR.x - 84, y: BAR.y + 104 }, PORTA_ABILIO = P(423, -136), PORTA_CASA = P(-27, -206);
const noBar = (dx, dy, ex) => ({ x: SALA_BAR[0] + dx, y: SALA_BAR[1] + dy, sub: true, porta: PORTA_BAR, sala: SALA_BAR, ...ex }), naCasa = (dx, dy, ex) => ({ x: SALA_ABILIO[0] + dx, y: SALA_ABILIO[1] + dy, sub: true, porta: PORTA_ABILIO, sala: SALA_ABILIO, ...ex });
const dorme = p => ({ ...p, some: true }), CAMA = dorme(PORTA_CASA), QUARTO = dorme(PORTA_BAR), TORRE = { x: MIRANTE.x + 4, y: MIRANTE.y + 60, alto: 236, dir: 0 };
const naMina = (dx, dy) => ({ x: 47500 + dx, y: 133900 + dy, sub: true, porta: GAIOLA, sala: [47600, 133900, 340, 320], fixo: true, dir: 4 });   // os dois irmãos, cada um do seu lado do veio (cobre.js)
export const GAIOLA = { x: ROLDANA.x - 40, y: ROLDANA.y + 62 };

// [id, nome, dica, folha de reserva, ela, a hora de cada lugar (o último vale até o primeiro do dia seguinte)]
const GENTE = [
  ['firma', 'Nhá Firma', 'a Nhá Firma', 'celeste', 1, [[2.5, QUARTO], [9.5, noBar(330, 110)]]],
  ['tonico', 'Tonico da Corda', 'o Tonico', 'andarilho', 0, [[5.5, { ...P(0, 0), x: ROLDANA.x + 96, y: ROLDANA.y + 78, trabalha: 1 }], [19, { x: ROLDANA.x + 158, y: ROLDANA.y + 64, dir: 0, cochila: 1 }]]],
  ['damiao', 'Damião', 'o Damião', 'andarilho', 0, [[6, naMina(430, 940)], [17, noBar(108, 424, { senta: 2 })], [22, QUARTO]]],
  ['nuno', 'Nuno', 'o Nuno', 'andarilho', 0, [[6.4, naMina(1650, 940)], [17.4, noBar(802, 434, { senta: 6 })], [22.6, QUARTO]]],
  ['abilio', 'Seu Abílio', 'o Seu Abílio', 'andarilho', 0, [[7.5, P(180, 40, { ronda: 60 })], [12, naCasa(430, 230)], [14, P(330, 220, { ronda: 50 })], [18, naCasa(430, 230)], [22, dorme(naCasa(430, 230))]]],
  ['marilda', 'Marilda', 'a Marilda', 'zuleica', 1, [[6.5, P(632, -64, { dir: 2, afia: 1 })], [19, TORRE], [23.4, CAMA]]],
  ['rosalvo', 'Rosalvo', 'o Rosalvo', 'andarilho', 0, [[5.6, { x: CURRAL.x + 10, y: CURRAL.y + 6, ronda: 46 }], [12, P(-250, 10)], [14, { x: CURRAL.x + 10, y: CURRAL.y + 6, ronda: 46 }], [19.4, noBar(560, 250)], [22.2, CAMA]]],
  ['dita', 'Dita', 'a Dita', 'celeste', 1, [[6.8, P(-390, 214, { ronda: 26 })], [18.6, noBar(552, 474, { senta: 6 })], [21.8, CAMA]]],
  ['gute', 'Gute', 'o Gute', 'andarilho', 0, [[4.8, TORRE], [19, P(110, 230, { ronda: 150 })], [21.4, CAMA]]],
  ['cida', 'Cida Sete-Nós', 'a Cida', 'zuleica', 1, [[7.2, { x: ROLDANA.x + 26, y: ROLDANA.y + 118, dir: 0 }], [12.4, P(-110, 130)], [13.6, { x: ROLDANA.x + 26, y: ROLDANA.y + 118, dir: 0 }], [17.2, noBar(678, 154, { senta: 2 })], [23, QUARTO]]],
];
export const VILA_ARTE = GENTE.map(g => g[0]);
export const DICA_VILA = Object.fromEntries(GENTE.map(g => [g[0], g[2]]));
// quem o Cascalho manda quando a conversa acaba (sempre no fim da lista de quem luta: o save guarda pela ordem)
export const LUTA_VILA = [['espada', 'colete', 'lenco'], ['porrete', 'jaqueta', 'capuz'], ['lanca', 'colete', 'capacete'], ['arco', 'jaqueta', 'lenco']].map(([arma, tronco, cabeca], i) => ({ arma, x: 700, y: 2600 + i * 60, nome: 'Cobrador do Cascalho', grupo: 'cobranca', vida: 1.25, roupa: { tronco, cabeca } }));
export const CIDA = { id: 'cida', nome: 'Cida Sete-Nós', folha: 'zuleica', arma: 'faca', estilo: 'faca', preco: 45, ela: true, x: L.x, y: L.y, cab: null, roupa: {}, lar: 'a Vila na Pedra', vida: 1.05, desc: 'Eu não brigo bem. Mas onde tem parede eu subo, e onde eu amarro não solta.' };

export const PROSA_VILA = {
  firma: [
    ['Isto aqui era curral. Meu marido cavou o fundo, eu cavei o balcão. Ele foi atrás de prata. O balcão ficou.'],
    ['Cachaça de cacto. Desce quente e volta fria. Não toma três.'],
    ['Está vendo aqueles dois? Um de cada lado da sala. São irmãos. Bebem a mesma coisa, na mesma hora, e não se olham desde a corda.', 'Não me pergunta que corda.'],
    ['Eu fecho por último porque alguém tem de apagar a luz. Bar aceso, a vila sabe que ainda é vila.'],
    ['Quem mora embaixo de pedra aprende a não gritar. A gente ri baixinho. Mas ri.'],
  ],
  tonico: [
    ['Trinta braças de corda. Eu conheço cada uma. A décima oitava é nova, foi a Cida que trançou.'],
    ['Gaiola desce devagar. Quem quer descer depressa é só pular, e aí eu não cobro.'],
    ['Durmo aqui do lado. Se a roldana ranger de noite, eu quero ser o primeiro a saber.'],
    ['Lá embaixo o som não vai embora. Você bate uma vez e a pedra pensa no assunto.'],
    ['Já desci gente cantando e subi a mesma gente calada. O contrário, nunca.'],
  ],
  damiao: [
    ['Cobre é verde quando está triste. A gente bate e ele fica vermelho. Igual a mim.'],
    ['Meu irmão? Não tenho irmão. Tem um sujeito que cava do outro lado.'],
    ['A corda arrebentou com três na gaiola. Um segurou a mão de um, e o outro ele não segurou. Era nosso pai.', 'Isso faz nove anos.'],
    ['Eu paro de cavar quando a pedra para de responder. Já me salvou duas vezes.'],
  ],
  nuno: [
    ['Eu cavo do lado esquerdo. O lado direito já tem dono.'],
    ['Eu segurei a mão que alcancei. Ninguém pergunta qual das duas estava mais perto. Só perguntam qual.'],
    ['Na lamparina, o cobre parece brasa parada. É bonito. Não conta para ninguém que eu disse.'],
    ['Se você falar com ele... não. Não fala nada.'],
  ],
  abilio: [
    ['Eu conto. É o que eu faço. Sessenta e uma pessoas, um poço, uma dívida.'],
    ['O Cascalho cobra e a vila dorme. Me mostra outro lugar no cânion onde se dorme.'],
    ['Me chamam de covarde. Covarde enterra menos gente.'],
    ['Eu anoto tudo. Quem deu, quanto deu, quem fez cara feia. A cara feia também conta.'],
  ],
  marilda: [
    ['Ferro sem fio é peso de papel. E papel, aqui, só o do Abílio.'],
    ['Todo mês ele conta as cunhas e diz que é paz. Paz não tem dia de vencimento.'],
    ['Meu tio pagou. Meu pai pagou. Eu conto diferente: conto quantos eles são.'],
    ['De cima da pedra a gente vê a poeira deles meia hora antes. Meia hora é muito tempo, se a pessoa quiser usar.'],
  ],
  rosalvo: [
    ['Bode não tem medo de pedra. Pedra é que tem medo de bode. Repara: nunca caiu uma em cima.'],
    ['Este aqui come corda, pano, e uma vez comeu a conta do Abílio. Foi o melhor mês da vila.'],
    ['Cedo eu solto, tarde eu recolho. No meio ele faz o que quer e eu finjo que mandei.'],
    ['Corcunda leva mais, isso leva. Agora põe um Corcunda numa beirada desta largura.'],
  ],
  dita: [
    ['A mesma panela que cozinha ferve o pano da ferida. Lavo entre uma coisa e outra. Quase sempre.'],
    ['Tosse seca é pó. Tosse molhada é noite fria. Tosse de mentira é gente que não quer descer.'],
    ['Costurei metade desta vila. Sei quem é ponto fino e quem é ponto cruz.'],
    ['Erva-da-pedra nasce virada para o norte. Se nascer virada para você, não arranca.'],
  ],
  gute: [
    ['Eu vi você antes de você ver a vila! Meia hora antes! Eu contei!'],
    ['De noite a Marilda sobe no meu lugar. Ela diz que eu durmo. Eu não durmo, eu fecho o olho para ouvir.'],
    ['Lá de cima dá para ver as casas de cima. As velhas. Tem uma com a janela acesa, às vezes.', 'Ninguém acredita. Você acredita?'],
    ['Quando eu crescer eu vou ser a sombra da Mãe. Ela passa e todo mundo olha.'],
  ],
  cida: [
    ['Sete nós. Um para cada vez que eu caí. O sétimo eu dei antes de cair, e aí não caí.'],
    ['Corda boa canta quando estica. Corda ruim fica quieta. Escuta a quieta.'],
    ['Eu já subi até as casas de cima. A ponte do meio ainda aguenta uma pessoa. Duas, eu não sei.'],
    ['Ficar parada me dá tontura. Engraçado, não é? Altura não dá.'],
  ],
};
// a vila comenta o que aconteceu (uma vez por pessoa, antes da conversa de sempre)
const NOVAS = {
  roubo: { firma: ['Limparam o cofre do Abílio. Aqui dentro só se fala nisso, e quando você entra param de falar.'], abilio: ['Contei três vezes. Três. O cofre está vazio e o dia de pagar não.'], marilda: ['Pronto. Agora não tem com o que pagar. Quem roubou fez o que eu não tive coragem.', 'Só que fez sem avisar a gente.'], gute: ['Eu não vi quem foi! Eu juro! Eu estava olhando para fora!'] },
  venceu: { firma: ['Hoje a primeira é por conta da casa. A segunda também, se você contar como foi.'], abilio: ['Eu estava errado. Pode dizer que eu disse.', 'Só não diz alto.'], marilda: ['Eles correram. Você viu? Eles CORRERAM.'], rosalvo: ['O bode mordeu um. Isso ninguém conta, mas mordeu.'], gute: ['Eu acertei um! Lá de cima! Eu acertei!'], dita: ['Costurei quatro ontem. Todos rindo. Nunca vi.'] },
  apanhou: { firma: ['Quebraram as mesas. As mesas eu conserto.'], abilio: ['Não tinha o bastante. Eles sabem fazer a gente lembrar.'], marilda: ['Eu fiquei com a mão no ferro e não levantei. Pensa como é dormir com isso.'], dita: ['Acabou o pano limpo. Acabou a panela também.'] },
  traiu: { firma: ['Aqui a gente serve quem paga. Conversar é outra coisa.'], abilio: ['...', 'Eu pagava. Eu nunca entreguei ninguém.'], rosalvo: ['O bode não gosta de você. O bode sabe.'], gute: ['Eu contei para todo mundo que você era gente boa.'], tonico: ['A gaiola está quebrada. Para você, está.'], dita: ['Ela era minha irmã. Você sabia? Agora sabe.'] },
  livre: { firma: ['Passou o dia e ninguém veio cobrar. Fiquei olhando a estrada feito boba.'], abilio: ['Dizem que o covil está vazio. O dinheiro está aqui, contado, e eu não sei o que se faz com dinheiro.'], marilda: ['Se o Cascalho caiu, vem outro. Sempre vem outro. A diferença é o que ele encontra.'] },
};
const TAXA = 120, TODA = 8;

export function criaVilaPedra(C) {
  const { G, eu, dist, R, entre, abreFala, escolhas, som, balao, aviso, naTela, anda, move } = C, Z = () => G.vp;
  const NOVO = () => ({ conf: 0, pobre: 0, cofre: 96, cob: G.dia + 4 + (R() * 3 | 0), armas: 0, vit: 0, fase: '', disse: {}, gasto: '', entregue: 0, curou: 0, fiado: 0, bicho: 0 });
  const l = GENTE.map(([id, nome, , folha, ela, ag]) => { const c = id === 'cida' ? C.cidadao('cida') : C.cid(id, nome, folha, ag[0][1].x, ag[0][1].y, { ela: !!ela, alcance: 130 }); return Object.assign(c, { vp: true, sub: !!ag[0][1].sub, ag, povo: false, casa: { x: L.x, y: L.y } }); });
  const de = id => l.find(c => c.id === id), marilda = de('marilda'), abilio = de('abilio'), gute = de('gute'), cida = de('cida');
  const bando = C.bandidos.filter(b => b.grupo === 'cobranca'), covilVivo = () => !(G.emb && G.emb.covil > G.dia);
  // os dois que vêm buscar o dinheiro andam e conversam; só viram briga se alguém quiser
  const cobra = [0, 1].map(i => Object.assign(C.cid('cobrap' + i, i ? 'O calado' : 'O cobrador do Cascalho', 'bandido', L.x - 2000, L.y, { oculto: true, alcance: 130, vpCobra: true }), { arte: 'bandido' + (i + 1) }));
  const foi = c => Z().entregue && (c === marilda || c === cida) || Z().pobre >= 0.5 && c.id === 'damiao' || Z().pobre >= 0.8 && (c.id === 'dita' || c.id === 'rosalvo');
  const perto = (raio = 2200) => !eu.sub && Math.hypot(eu.x - L.x, eu.y - L.y) < raio || eu.sub && [SALA_BAR, SALA_ABILIO].some(([x, y, w, h]) => eu.x > x - 40 && eu.x < x + w + 40 && eu.y > y - 40 && eu.y < y + h + 80);
  const conf = v => { Z().conf = Math.max(-1, Math.min(1, Z().conf + v)); };
  let ultH = -1, cena = null;

  // ---------- a hora de cada um ----------
  const lugar = (c, h) => { if (foi(c)) return FORA; let q = c.ag[c.ag.length - 1][1]; for (const [de0, p] of c.ag) if (h >= de0) q = p; return c === abilio && cena ? cena.ab : q; }, FORA = { ...CAMA };
  function poe(c, q) {
    Object.assign(c, { x: q.x, y: q.y, sub: !!q.sub, oculto: !!q.some, alto: q.alto || 0, chegou: true, rota: null, vx: 0, vy: 0, anda: false, alvo: null, espera: entre(2, 6), estado: 'livre' });
    if (q.dir !== undefined || q.senta) { c.dir = q.senta || q.dir; c.ang = c.dir * Math.PI / 4; }
    if (q.senta) { c.sentado = q.senta; c.banco = { x: q.x, y: q.y }; } else { c.sentado = undefined; }
  }
  const vejo = (x, y, sub) => !!sub === !!eu.sub && naTela({ x, y });
  // anda até um ponto; com parede no meio, dá a volta. Devolve verdadeiro ao chegar
  function vai(c, x, y, vel, dt, folga = 12) {
    const d = Math.hypot(x - c.x, y - c.y); if (d < folga) { anda(c, 0, 0, dt); c.rota = null; return true; }
    c.preso = (c.preso || 0) + dt; if (c.preso > 1) { c.preso = 0; if (Math.hypot(c.x - (c.px || 0), c.y - (c.py || 0)) < vel * 0.3 && !c.sub) { c.rota = C.procura(c, { x, y }) || c.rota; } c.px = c.x; c.py = c.y; }
    let tx = x, ty = y; if (c.rota && c.rota.length) { const p = c.rota[0]; tx = p.x; ty = p.y; if (Math.hypot(tx - c.x, ty - c.y) < 18) c.rota.shift(); }
    const dx = tx - c.x, dy = ty - c.y, m = Math.hypot(dx, dy) || 1; anda(c, dx / m * vel, dy / m * vel * 0.78, dt); move(c, dt); return false;
  }
  function leva(c, q, dt) {   // do lugar onde está até q, entrando e saindo pelas portas
    c.demora = (c.demora || 0) + dt;
    if (c.demora > 75 && !vejo(c.x, c.y, c.sub) || !vejo(c.x, c.y, c.sub) && !vejo(q.x, q.y, q.sub) && !(q.porta && vejo(q.porta.x, q.porta.y, false)) && !(c.sala && !eu.sub && vejo(c.saiu.x, c.saiu.y, false))) return poe(c, q);
    if (c.alto > 0 && !(q.alto && Math.hypot(c.x - q.x, c.y - q.y) < 14)) { c.dir = 4; c.ang = Math.PI; anda(c, 0, 1, dt); c.vx = c.vy = 0; c.anda = true; c.ph = (c.ph || 0) + dt * 7; c.dir = 4; c.alto = Math.max(0, c.alto - 74 * dt); return; }
    if (c.sub && !(q.sub && q.sala === c.sala)) {
      const s = c.sala || SALA_BAR; if (!eu.sub || !vejo(c.x, c.y, true) || vai(c, s[0] + s[2] / 2, s[1] + s[3] - 14, 66, dt, 20)) { const p = c.saiu || PORTA_BAR; Object.assign(c, { sub: false, x: p.x, y: p.y + 8, rota: null, sala: null }); if (vejo(c.x, c.y, false)) som.em(c.x).porta(); }
      return;
    }
    if (q.sub && !c.sub && eu.sub) { Object.assign(c, { sub: true, x: q.sala[0] + q.sala[2] / 2, y: q.sala[1] + q.sala[3] - 16, rota: null }); c.sala = q.sala; som.em(c.x).porta(); }   // visto lá de dentro: a porta abre e ele entra
    const a = q.sub && !c.sub ? q.porta : q;
    if (!vai(c, a.x, a.y, 66, dt, q.alto ? 10 : 12)) return;
    if (a !== q) { if (vejo(c.x, c.y, false)) som.em(c.x).porta(); if (!eu.sub) return poe(c, q); Object.assign(c, { sub: true, x: q.sala[0] + q.sala[2] / 2, y: q.sala[1] + q.sala[3] - 16 }); return; }
    if (q.alto) { if (c.alto < q.alto) { c.x = q.x; c.y = q.y; c.dir = 4; c.ang = Math.PI; c.anda = true; c.ph = (c.ph || 0) + dt * 7; c.alto = Math.min(q.alto, c.alto + 66 * dt); return; } }
    if (q.some && vejo(c.x, c.y, false) && q !== CAMA) som.em(c.x).porta();
    poe(c, q);
  }
  const FALA_RUA = { afia: ['Ssshhk. Ssshhk.', 'Mais um.', 'Este aqui corta.'], trabalha: ['Desce mais um palmo!', 'Segura o balanço!', 'Rrrec... rrrec...'], cochila: ['Zzz...', 'Hm? Ah.', 'Zzz... segura... zzz'] };
  function passo(dt) {
    const h = C.hora(), pulou = ultH < 0 || Math.min(Math.abs(h - ultH), 24 - Math.abs(h - ultH)) > 0.25; ultH = h;
    const aqui = perto(2600);
    for (const c of l) {
      if (c.contratado) { c.qual = null; c.alto = 0; c.sentado = undefined; continue; }
      const q = lugar(c, h);
      if (c.qual !== q && c.qual && c.qual.fixo && eu.sub && !c.oculto && vejo(c.x, c.y, true)) continue;   // na sua frente, na mina, ele termina o que está fazendo
      if (c.qual !== q) { c.saiu = c.qual && c.qual.porta || c.saiu || PORTA_BAR; c.sala = c.qual && c.qual.sala || c.sala; const antes = c.qual; c.qual = q; c.demora = 0; c.chegou = false; c.sentado = undefined; if (pulou || !antes || !aqui || q.fixo && eu.sub) poe(c, q); else if (c.oculto && !foi(c)) { c.oculto = false; if (!c.sub && vejo(c.x, c.y, false)) som.em(c.x).porta(); } }
      if (q.sala) { if (c.chegou) { c.sala = q.sala; c.saiu = q.porta; } }
      if (!c.chegou) { if (pulou || !aqui) poe(c, q); else if (G.falando(c)) { anda(c, 0, 0, dt); } else leva(c, q, dt); continue; }
      if (c.oculto || !aqui || !!c.sub !== !!eu.sub) continue;
      if (q.ronda && !G.falando(c) && dist(c, eu) > 90) {
        c.espera -= dt; if (!c.alvo && c.espera < 0) { const a = R() * 6.28, d = entre(0.3, 1) * q.ronda; c.alvo = { x: q.x + Math.cos(a) * d, y: q.y + Math.sin(a) * d * 0.6, t: 7 }; }
        if (c.alvo) { c.alvo.t -= dt; if (vai(c, c.alvo.x, c.alvo.y, 48, dt) || c.alvo.t < 0) { c.alvo = null; c.espera = entre(3, 10); anda(c, 0, 0, dt); } } else anda(c, 0, 0, dt);
      } else if (!q.senta) { if (c.alvo) c.alvo = null; anda(c, 0, 0, dt); }
      const k = q.afia ? 'afia' : q.trabalha ? 'trabalha' : q.cochila ? 'cochila' : null;
      if (k && !G.fala && R() < dt * 0.05 && dist(c, eu) < 620) { balao(c, FALA_RUA[k][R() * 3 | 0], 2, 0); if (k === 'afia') som.em(c.x).cascalho(0.2); }
    }
    passoBriga(dt, h); passoVoz(dt);
  }
  // conversa entre eles, de longe em longe, para quem está perto ouvir
  let voz = 14;
  const PAPO = [['abilio', 'marilda', 'Guarda isso, menina. Alguém vê.', 'Que vejam.'], ['rosalvo', 'dita', 'Ele comeu a sua toalha.', 'Qual das duas?', 'Agora só tem uma.'], ['firma', 'damiao', 'Mais uma?', 'Mais uma. Longe dele.'], ['firma', 'nuno', 'O de sempre?', 'O dele. Quer dizer: o meu.'], ['gute', 'marilda', 'Eu vi primeiro!', 'Viu. Agora desce e come.'], ['cida', 'tonico', 'A vinte e dois está fina.', 'A vinte e dois sempre foi fina.', 'Então troca.'], ['dita', 'firma', 'Me empresta a panela grande?', 'Você já me emprestou a minha.']];
  function passoVoz(dt) {
    if (G.fala || G.menu || cena || (voz -= dt) > 0 || !perto(1500)) return; voz = entre(16, 30);
    const vale = PAPO.filter(([a, b]) => { const x = de(a), y = de(b); return x && y && !x.oculto && !y.oculto && !x.contratado && !y.contratado && !!x.sub === !!eu.sub && !!y.sub === !!eu.sub && dist(x, y) < 760 && naTela(x) && naTela(y); }); if (!vale.length) return;
    const p = vale[R() * vale.length | 0]; p.slice(2).forEach((t, i) => balao(de(p[i % 2]), t, 2.6, i * 2.7));
  }

  // ---------- a cobrança do Cascalho ----------
  const dia = () => {
    const z = Z(); if (z.fase === 'hoje') resolve();   // ontem ninguém estava aqui para ver
    if (z.vit < 2 && !z.entregue) z.cofre = Math.min(400, z.cofre + Math.round(12 * (1 - z.pobre * 0.5))); else z.cofre = Math.min(400, z.cofre + 4);
    z.pobre = Math.max(0, z.pobre - (covilVivo() && z.vit < 2 ? 0.012 : 0.04)); z.bicho = Math.max(0, z.bicho - 1);
    if (z.vit >= 2) return;
    if (!covilVivo()) { z.cob = Math.max(z.cob, G.dia + 4); if (!z.livre) { z.livre = G.dia; nova('livre'); } return; }
    if (G.dia >= z.cob) z.fase = 'hoje';
  };
  const nova = k => { Z().nova = k; Z().disse = {}; };
  function empobrece(v) { Z().pobre = Math.min(1, Z().pobre + v); C.esvazia(Z().pobre); }
  function resolve() {   // longe de você, a conta anda sozinha
    const z = Z(); z.fase = ''; z.cob = G.dia + TODA;
    if (z.armas >= 3 && R() < 0.55) { z.vit++; z.armas = Math.max(1, z.armas - 1); nova('venceu'); return; }
    if (z.cofre >= TAXA) z.cofre -= TAXA; else { z.cofre = 0; empobrece(0.25); nova('apanhou'); }
  }
  const vem = () => cena && cena.f !== 'briga' && cena.f !== 'fim';
  function comecaCena() {
    const ab = P(120, 150); cena = { f: 'chega', t: 0, ab };
    cobra.forEach((c, i) => Object.assign(c, { x: L.x - 1500 - i * 70, y: L.y - 110 + i * 40, oculto: false, sub: false, caido: false, rota: null, falou: false }));
    if (!gute.oculto) balao(gute, 'Poeira na estrada! São eles!', 3.4, 0); som.em(gute.x).alerta?.();
  }
  function some() { for (const c of cobra) c.oculto = true; cena = null; }
  function briga(de0) {
    const z = Z(); cena.f = 'briga'; cena.t = 0; z.fase = ''; z.cob = G.dia + 5; const n = Math.min(4, 2 + z.vit + (z.armas ? 0 : 1));
    bando.forEach((b, i) => { if (i >= n) return; const c = cobra[i] || { x: cobra[0].x - 520 - i * 60, y: cobra[0].y - 40 }; C.ergue(b, c.x, c.y, 'luta'); if (cobra[i]) b.arte = cobra[i].arte; b.corpo.eq.arma1 = C.sorteia(C.armaDe0(b), 1); b.irritado = true; b.dorme = false; });
    for (const c of cobra) c.oculto = true; som.alerta(); if (de0) balao(bando[0], de0, 2.6, 0);
    if (!marilda.oculto) balao(marilda, 'Agora! De cima!', 2.6, 0.8); C.mudaFama('bandidos', -0.12);
  }
  function passoBriga(dt, h) {
    const z = Z();
    if (!cena) { if (z.fase === 'hoje' && h >= 9.5 && h < 17 && perto(1900) && !G.evento) comecaCena(); return; }
    cena.t += dt;
    if (cena.f === 'briga') {
      const v = bando.filter(b => !b.caido && !b.oculto);
      if (!v.length) { cena = null; z.vit++; conf(0.35); C.mudaFama('moradores', 0.15); nova('venceu'); C.lembra('Os cobradores do Cascalho saíram da Vila na Pedra sem dinheiro.'); for (const c of l) if (!c.oculto && !c.sub && naTela(c)) balao(c, ['Correram!', 'Eles correram!', 'Dita, traz pano!', 'Pela minha avó...'][R() * 4 | 0], 3, R()); return; }
      // a vila atira pedra lá de cima: mais, se a Marilda tiver com que
      if ((cena.p = (cena.p ?? 2) - dt) < 0 && !eu.sub) { cena.p = 5.5 - z.armas * 0.9; const b = v[R() * v.length | 0]; if (naTela(b) && !foi(marilda) && Math.hypot(b.x - eu.x, b.y - eu.y) > 80) C.pedra(b.x + entre(-20, 20), b.y + entre(-10, 10)); }
      if (eu.caido || !perto(2600)) { for (const b of bando) C.guarda(b); cena = null; if (eu.caido) { z.cofre = Math.max(0, z.cofre - TAXA); empobrece(0.2); nova('apanhou'); } else resolve(); }
      return;
    }
    if (!perto(2700)) { some(); return resolve(); }
    const [a, b] = cobra;
    if (cena.f === 'chega') {
      const la = vai(a, abilio.x - 74, abilio.y + 6, 84, dt, 24); vai(b, a.x - 60, a.y - 34, 84, dt, 26);
      if (la || cena.t > 60) { cena.f = 'conta'; cena.t = 0; a.dir = 2; a.ang = Math.PI / 2; balao(a, 'Dia de contar, Abílio.', 2.8, 0); balao(abilio, z.cofre >= TAXA ? 'Está tudo aí. Conte.' : 'Este mês... faltou.', 2.8, 2.9); }
    } else if (cena.f === 'conta') {
      anda(a, 0, 0, dt); anda(b, 0, 0, dt); if (G.falando(a) || G.falando(b) || G.menu) return;
      if (cena.t > 20) { const paga = z.cofre >= TAXA; z.fase = ''; z.cob = G.dia + TODA; if (paga) { z.cofre -= TAXA; som.moeda(); balao(a, 'Certinho. Até a próxima.', 2.8, 0); } else { z.cofre = 0; empobrece(0.25); nova('apanhou'); som.em(a.x).pancada?.(); balao(a, 'Então vai em mesa e em panela.', 3, 0); balao(abilio, 'Por favor. A panela não.', 3, 2); } cena.f = 'sai'; cena.t = 0; }
    } else if (cena.f === 'sai') {
      const x = L.x - 1900; vai(b, x, L.y - 110, 84, dt); if (vai(a, x, L.y - 90, 84, dt, 30) || cena.t > 8 && !naTela(a) && !naTela(b)) some();
    }
  }
  function falaCobra(c) {
    if (!cena) return balao(c, '...', 1.5, 0); const vao = () => { if (cena) { cena.f = 'sai'; cena.t = 0; } };
    const z = Z(), chefe = cobra[0], nome = chefe.nome, fama = G.fama('bandidos'), volta = () => falaCobra(c);
    if (c === cobra[1]) return abreFala(c.nome, ['...', '(Ele aponta o outro com o queixo.)']);
    if (cena.f === 'sai') return abreFala(nome, ['Já contei. Sai da frente do sol.']);
    const cala = () => { if (cena) cena.t = 0; };
    abreFala(nome, fama >= 0.15 ? ['Conheço você de vista. Isto aqui é negócio da casa.', 'O Cascalho manda buscar, eu busco.'] : ['Assunto entre o Cascalho e a vila. Você é da vila?'], () => escolhas(nome, [
      { txt: 'Pagar pela vila (cento e vinte cunhas)', off: eu.corpo.cunhas < TAXA, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= TAXA; som.moeda(); z.fase = ''; z.cob = G.dia + TODA; conf(0.3); vao(); abreFala(nome, ['Cunha não tem dono. Tem mão.', 'Abílio! Hoje você tem um amigo.']); } },
      { txt: 'Mandar os dois embora', f: () => { if (fama >= 0.45) { z.fase = ''; z.cob = G.dia + 4; conf(0.2); vao(); C.mudaFama('bandidos', -0.08); return abreFala(nome, ['Você? Falando pela pedra?', 'Está bem. Hoje. O Cascalho vai querer saber por quê.']); } briga('Olha só. A pedra criou dente.'); } },
      z.armas > 0 && { txt: 'Contar das armas que a Marilda esconde', f: () => escolhas(nome, [{ txt: 'Contar tudo', info: 'não tem volta', f: () => entrega(nome) }, { txt: 'Não dizer nada', f: volta }]) },
      { txt: 'Não é da minha conta', f: cala }].filter(Boolean)));
  }
  function entrega(nome) {
    const z = Z(); z.entregue = G.dia; z.armas = 0; z.conf = -1; z.fase = ''; z.cob = G.dia + TODA; nova('traiu'); C.mudaFama('bandidos', 0.3); C.mudaFama('moradores', -0.25); eu.corpo.cunhas += 90; som.moeda(); if (cena) { cena.f = 'sai'; cena.t = 0; }
    C.fato('entregouVila'); C.lembra('Você contou ao bando do Cascalho onde a Marilda guardava as armas.');
    if (cida.contratado) { C.dispensa(cida, true); balao(cida, 'Eu ouvi. Daqui eu volto sozinha.', 3.5, 0); }
    abreFala(nome, ['No esmeril. Claro.', 'Noventa. E o Cascalho lembra de quem conta as coisas.']);
  }
  // no Covil, quem é conhecido do bando também pode contar
  const noCovil = () => Z().armas > 0 && !Z().entregue && { txt: 'Contar das armas da Vila na Pedra', info: 'não tem volta', f: () => entrega('Cascalho') };

  // ---------- as conversas ----------
  const tchau = { txt: 'Até mais', f: () => {} };
  function fala(c) {
    if (c.vpCobra) return falaCobra(c);
    const z = Z(), id = c.id, volta = () => fala(c), n = G.conversa[id] || 0, corpo = eu.corpo, frio = z.entregue || z.conf < -0.3;
    if (id === 'cida') return falaCida(c);
    const nv = z.nova && (NOVAS[z.nova] || {})[id]; if (nv && !z.disse[id]) { z.disse[id] = 1; return abreFala(c.nome, nv, id === 'firma' || id === 'dita' || id === 'rosalvo' ? volta : undefined); }
    if (c.qual && c.qual.cochila) return abreFala(c.nome, [['Hm? A gaiola só desce de dia.'], ['...segura... Ah. É você. Volta de manhã.']][G.dia % 2]);
    if (c.alto > 40) return abreFala(c.nome, id === 'gute' ? [['Oi! Daqui você parece um besouro!', 'Não estou xingando! Eu gosto de besouro!'], ['A estrada está limpa! Dos dois lados!']][G.dia % 2] : ['Fala daí mesmo. Eu escuto bem.', z.armas ? 'Hoje eu olho com ferro na mão. É outra noite.' : 'Aqui em cima é só eu e uma pilha de pedra.'], () => escolhas(c.nome, [prosa(c, volta), tchau]));
    const op = [];
    if (id === 'firma') {
      if (frio) return abreFala(c.nome, NOVAS.traiu.firma, () => escolhas(c.nome, [{ txt: 'Comer e beber', f: () => C.abreLoja('firma') }, tchau]));
      op.push({ txt: 'Comer e beber', f: () => C.abreLoja('firma') }, { txt: 'Alugar uma cama lá em cima (três cunhas)', off: corpo.cunhas < 3, porque: 'Faltam cunhas.', f: () => { if (eu.need.sono < 0.3) return aviso('Você não está com sono.', 2); corpo.cunhas -= 3; som.moeda(); C.dormir(true); } },
        { txt: 'Ouvir os boatos', f: () => abreFala(c.nome, boatoDaqui(), volta) });
      return abreFala(c.nome, n ? [['Senta onde tiver banco. Se não tiver, fica em pé que emagrece.'], ['O de sempre? Você ainda não tem um de sempre. Vamos arrumar.'], ['Pode entrar. Limpa o pé, não. Não adianta.']][G.dia % 3] : ['Cabeça baixa! ...Tarde demais. Todo mundo bate nessa trave uma vez.', 'Nhá Firma. O bar é meu, a trave também.'], () => escolhas(c.nome, [...op, prosa(c, volta), tchau]));
    }
    if (id === 'dita') {
      const mal = eu.sangra > 0.02 || eu.vida < 0.9 || Object.values(eu.ferida).some(v => v > 0.1), preco = z.gasto === 'remedio' ? 0 : 6;
      op.push({ txt: 'Um prato da panela (quatro cunhas)', off: corpo.cunhas < 4 || eu.need.fome < 0.15 || C.maquina(), porque: C.maquina() ? 'Você não come.' : corpo.cunhas < 4 ? 'Faltam cunhas.' : 'Você não está com fome.', f: () => { corpo.cunhas -= 4; som.moeda(); som.come(); eu.need.fome = Math.max(0, eu.need.fome - 0.6); abreFala(c.nome, ['Sopa de osso com erva-da-pedra. O osso é sempre o mesmo. A sopa, não.'], volta); } },
        { txt: preco ? 'Pedir que cuide das feridas (seis cunhas)' : 'Pedir que cuide das feridas', off: !mal || corpo.cunhas < preco || C.maquina(), porque: C.maquina() ? 'Ela não sabe costurar chapa.' : !mal ? 'Você não está machucado.' : 'Faltam cunhas.', f: () => { corpo.cunhas -= preco; if (preco) som.moeda(); C.cura(0.45); som.enfaixa(); C.passaHoras(1); abreFala(c.nome, ['Morde isto. ...Pode soltar. Era só um pano.', 'Amanhã coça. Não coça.']); } });
      return abreFala(c.nome, n ? [['Senta. Mostra. ...Não, a outra mão.'], ['Panela no fogo, pano fervendo. Do que você precisa?']][G.dia % 2] : ['Dita. Cozinho e costuro. A linha é a mesma.'], () => escolhas(c.nome, [...op, prosa(c, volta), tchau]));
    }
    if (id === 'rosalvo') {
      const f = C.bode(); if (!f.dono && !c.sub) op.push({ txt: 'Comprar o bode (' + C.extenso(C.precoBode()) + ' cunhas)', off: corpo.cunhas < C.precoBode() || frio, porque: frio ? 'Ele não vende para você.' : 'Faltam cunhas.', info: C.sobreBode(), f: () => { C.compraBode(); } }, { txt: 'Comprar forragem (' + C.extenso(9) + ' cunhas)', off: corpo.cunhas < 9, porque: 'Faltam cunhas.', f: () => { corpo.cunhas -= 9; som.moeda(); C.da('forragem'); } });
      return abreFala(c.nome, n ? [[f.dono ? 'E o meu menino? Come direito? Me conta tudo.' : 'Está olhando o bode ou o bode está olhando você?'], ['Hoje eles estão mansos. Vai chover ou vai cair pedra.']][G.dia % 2] : ['Não fica atrás dele. Nem na frente. Do lado também não é bom.', 'Rosalvo. Crio bode-de-fenda. Meu pai criava, o pai dele fugia deles.'], () => escolhas(c.nome, [...op, prosa(c, volta), tchau]));
    }
    if (id === 'marilda') {
      const arm = armas(); if (!frio && z.vit < 2 && z.armas < 4 && arm.length) op.push({ txt: 'Deixar uma arma com ela', f: () => escolhas(c.nome, [...arm.slice(0, 6).map(e => ({ txt: C.nomeIt(e.it), f: () => { corpo.grade.l.splice(corpo.grade.l.indexOf(e), 1); z.armas++; conf(0.12); som.achou(); abreFala(c.nome, [['Ninguém viu. Ninguém vai ver.', 'Eu escondo embaixo do esmeril. Lá faz tanto barulho que ninguém chega perto.'], ['Mais uma. Já dá para olhar a estrada de outro jeito.'], ['Três. Com três a gente para de abaixar a cabeça.'], ['Chega. Não tenho mais mão do que isto.']][z.armas - 1], volta); } })), { txt: 'Melhor não', f: volta }]) });
    }
    if (id === 'abilio' && !frio) {
      if (!z.gasto && z.livre && z.cofre >= 100 || !z.gasto && z.vit >= 2 && z.cofre >= 60) op.push({ txt: 'Dizer o que faria com o dinheiro', f: () => escolhas(c.nome, [
        { txt: 'Corda nova para a mina', f: () => gasta('corda', ['Corda. Sim. A corda é o que segura todos nós.', 'Vou falar com o Tonico. E com a Cida, que ele não vai gostar.']) }, { txt: 'Ferro para quem quiser defender a vila', f: () => gasta('ferro', ['A Marilda vai ficar insuportável.', '...Está bem. Ela merece ficar insuportável uma vez.']) }, { txt: 'Remédio e pano para a Dita', f: () => gasta('remedio', ['Ela cobra de quem não pode pagar porque o pano custa.', 'Vai deixar de custar.']) }, { txt: 'Não me meto', f: volta }]) });
      if (z.vit < 2 && covilVivo()) op.push({ txt: 'Perguntar quanto falta', f: () => abreFala(c.nome, z.cofre >= TAXA ? ['Está completo. Hoje eu durmo.'] : z.cob - G.dia <= 1 ? ['Falta. E eles vêm logo.', 'Já vendi o relógio. Era o que marcava a hora de eles chegarem.'] : ['Falta um tanto. Sempre falta um tanto.', 'Eles vêm quando a conta fecha. Ou quando não fecha.'], volta) }, z.cofre < TAXA && corpo.cunhas >= 20 && { txt: 'Pôr vinte cunhas no cofre da vila', f: () => { corpo.cunhas -= 20; z.cofre += 20; som.moeda(); conf(0.05); abreFala(c.nome, ['Vou anotar. Em que nome?', '...Vou anotar "andarilho". A letra eu capricho.'], volta); } });
    }
    if (id === 'tonico' && C.cobre()) op.push(...C.cobre().tonico(volta, frio));
    if ((id === 'damiao' || id === 'nuno') && z.conf >= 0.3 && !z.irmaos && n >= 3) op.push({ txt: id === 'nuno' ? 'Contar que o irmão ainda fala do pai' : 'Contar o que o Nuno disse da mão', f: () => { z.irmaos = G.dia; conf(0.1); abreFala(c.nome, ['...', 'Ele disse isso? Com essa boca?', 'Paga uma para ele. Não diz que fui eu.']); } });
    const oi = { tonico: n ? [['Fala baixo perto da roldana. Ela se ofende.'], ['Vento fraco. Bom para corda.']] : [['Tonico da Corda. Eu desço quem quer descer e subo quem quer subir.', 'Até hoje a conta bate.']], damiao: [['Hm.'], ['Hoje deu pouco. Ontem deu menos.']], nuno: [['Pode sentar. Não fala alto que ele escuta.'], ['Se veio falar dele, a cadeira está ocupada.']], abilio: n ? [['Bom dia. Você deve alguma coisa? Não? Então bom dia mesmo.'], ['Com licença, estou no meio de uma soma.']] : [['Um minuto. ...Cinquenta e nove, sessenta.', 'Abílio. Cuido das contas. Alguém precisa.']], marilda: n ? [['Chega aqui. Mais perto. Você sabe brigar?'], ['Fala andando? Não? Então fala enquanto eu afio.']] : [['Cuidado com a faísca.', 'Marilda. Isto aqui é enxada. Se perguntarem, é tudo enxada.']], gute: [['Eu desci! Mas só porque escureceu!'], ['Quer apostar corrida até o poço? Já comecei!']] }[id];
    if (z.irmaos && z.irmaos < G.dia && (id === 'damiao' || id === 'nuno')) { const o = [['Ontem ele me passou o sal. Não falou nada. Mas passou.'], ['A gente cavou do mesmo lado hoje. A pedra estranhou.']][G.dia % 2]; return abreFala(c.nome, o, () => escolhas(c.nome, [prosa(c, volta), tchau])); }
    abreFala(c.nome, oi[G.dia % oi.length], () => escolhas(c.nome, [...op.filter(Boolean), prosa(c, volta), tchau]));
  }
  const prosa = (c, volta) => ({ txt: 'Conversar', f: () => C.prosa(c.id, c.nome, volta) });
  const armas = () => eu.corpo.grade.l.filter(e => { const d = ITENS[e.it.id]; return d && d.tipo === 'arma' && !e.it.unica && !d.unica; });
  function gasta(k, txt) { const z = Z(); z.gasto = k; z.cofre = 0; conf(0.15); if (k === 'ferro') z.armas = Math.min(4, z.armas + 2); if (k === 'corda' && C.cobre()) C.cobre().cordaNova(); som.moeda(); abreFala('Seu Abílio', txt); }
  function boatoDaqui() {
    const z = Z(), b = [];
    if (covilVivo() && z.vit < 2 && z.cob - G.dia <= 2) b.push(['O Abílio não terminou o copo. Quando ele não termina o copo, o dia de pagar está perto.']);
    if (z.armas) b.push(['A Marilda anda comprando pouca enxada e afiando muita.', 'Eu não falei nada. Você também não ouviu.']);
    if (!z.armas && z.vit < 2) b.push(['A Marilda quer briga. O Abílio quer sono. Eu quero que alguém ganhe logo, que discussão não bebe.']);
    b.push(['Tem gente morando nas casas de cima. Casa vazia não apaga a luz quando você olha.'], ['O Damião e o Nuno cavam o mesmo veio, cada um de um lado. Um dia vão se encontrar no meio, querendo ou não.'], ['Barulho demais lá na mina e a pedra responde. O Tonico manda cavar devagar. Ninguém cava devagar.'], ['Sumiu uma picareta curta aqui da vila, faz tempo. Fura chapa feito queijo. O dono sumiu junto.']);
    if (R() < 0.35) return C.boato();
    return b[R() * b.length | 0];
  }
  function falaCida(c) {
    const z = Z(); if (c.contratado || z.entregue) return C.falaMerc(c);
    const n = G.conversa.cida || 0; if (z.nova === 'venceu' && !z.disse.cida) { z.disse.cida = 1; return abreFala(c.nome, ['Eu amarrei um deles. Nó de marinheiro. Vai levar uns dois dias.'], () => fala(c)); }
    if (!n) { G.conversa.cida = 1; return abreFala(c.nome, ['Pisa fora da corda, por favor. Ela dura mais que você.', 'Cida Sete-Nós. Trançar é o trabalho. Subir é o descanso.'], () => C.falaMerc(c)); }
    C.falaMerc(c);
  }

  // ---------- as coisas de mexer ----------
  function luzes(l) {   // a boca do bar acesa enquanto a Firma está de pé
    const h = C.hora(); if (eu.sub || h > 2.5 && h < 17.5 || Math.abs(eu.x - BAR.x) > 1800 || Math.abs(eu.y - BAR.y) > 1400) return;
    l.push({ x: BAR.x + 36, y: BAR.y + 30, r: 250, cor: [255, 184, 96], chama: true }, { x: BAR.x - 110, y: BAR.y + 90, r: 130, cor: [255, 176, 90], chama: true });
  }
  // no Covil, com o Cascalho acordado e em paz com você
  const interativos = () => { if (eu.sub || !noCovil()) return []; const c = C.bandidos.find(b => b.grupo === 'covil'); return c && !c.caido && !c.oculto && !c.dorme && !c.apagado && c.ia !== 'luta' && !c.irritado && G.fama('bandidos') >= 0.15 && dist(c, eu) < 130 ? [{ x: c.x, y: c.y, usa: 'contaCovil', alcance: 120, ref: c }] : []; };
  const rotulo = c => (c.usa === 'contaCovil' ? 'Falar com o Cascalho' : c.vpCobra ? 'Falar com ' + (c === cobra[1] ? 'o calado' : 'o cobrador') : c.usa === 'cofreP' ? 'Abrir o cofre' : c.usa === 'livroP' ? 'Ler o livro de contas' : null);
  function usa(c) {
    if (c.usa === 'contaCovil') { abreFala('Cascalho', ['Fala. E fala andando.'], () => escolhas('Cascalho', [noCovil(), { txt: 'Nada, não', f: () => {} }].filter(Boolean))); return true; }
    if (c.usa === 'cofreP') { cofre(c); return true; }
    if (c.usa === 'livroP') { const z = Z(); abreFala('O livro do Seu Abílio', ['(Letra pequena, sem uma rasura.)', z.vit >= 2 ? '(A última página está em branco. No alto, sublinhado: "O que se faz com o que sobra".)' : z.cofre >= TAXA ? '("Completo." Embaixo, o nome de cada casa da vila, com um risquinho do lado.)' : '("Falta." Embaixo, uma lista de coisas vendidas: um relógio, uma sela, dois anéis.)', z.pobre > 0.4 ? '(Alguns nomes estão riscados. Do lado de cada um: "foi embora".)' : '(No fim, a lápis: "61. Todos vivos.")']); return true; }
    return false;
  }
  function cofre(c) {
    const z = Z(), dentro = !abilio.oculto && abilio.sub && abilio.chegou;
    if (dentro) { conf(-0.1); som.nao(); balao(abilio, ['Isso aí não é seu. Nem meu.', 'Tira a mão daí. Por favor.'][R() * 2 | 0], 3, 0); return; }
    if (!z.cofre) return abreFala('O cofre da vila', ['(Vazio. No fundo, um papel dobrado: "me desculpem".)']);
    const h = C.hora(), dormindo = h >= 22 || h < 7.5;
    escolhas('O cofre da vila', [
      { txt: 'Abrir com a gazua', off: !C.temGazua(), porque: 'Você não tem gazua.', f: () => C.gazua(c, () => { if (dormindo && R() < (eu.agachado ? 0.15 : 0.45)) return pegoNoCofre(); leva2(); }) },
      { txt: 'Forçar a tampa', info: 'faz barulho', f: () => { C.barulho(eu.x, eu.y, 420); som.forja?.(); if (dormindo || R() < 0.5) return pegoNoCofre(); leva2(); } }, { txt: 'Deixar', f: () => {} }]);
  }
  function pegoNoCofre() { const z = Z(); conf(-0.5); C.mudaFama('moradores', -0.12); som.alerta(); z.viuEu = G.dia; abreFala('Seu Abílio, no escuro', ['Quem está aí?', '...', 'É o dinheiro de todo mundo. Vai embora que eu finjo que sonhei.']); }
  function leva2() { const z = Z(), n = z.cofre; z.cofre = 0; z.roubou = G.dia; som.moeda(); eu.corpo.cunhas += n; nova('roubo'); conf(-0.15); C.fato('roubouVila'); C.lembra('Você esvaziou o cofre da Vila na Pedra.'); aviso('Sacos pequenos, cada um com um nome bordado.', 3.5); }

  function comeca(d) {
    G.vp = { ...NOVO(), ...(d ? JSON.parse(JSON.stringify(d)) : {}) }; for (const k of ['conf', 'pobre', 'cofre', 'cob', 'armas', 'vit']) if (!Number.isFinite(G.vp[k])) G.vp[k] = NOVO()[k];
    ultH = -1; cena = null; for (const c of cobra) c.oculto = true; for (const c of l) { c.qual = null; c.chegou = false; c.demora = 0; c.alto = 0; } for (const b of bando) C.guarda(b);
  }
  const dados = () => ({ ...Z(), disse: { ...Z().disse } });
  return { comeca, dados, passo, dia, fala, usa, rotulo, l, de, cobra, bando, foi, conf, noCovil, luzes, interativos, lugar, resolve, comecaCena, cena: () => cena, vem, tira: b => b.grupo === 'cobranca', deles: b => b.grupo === 'cobranca' && !b.irritado, amigoAqui: () => Z().conf };
}
