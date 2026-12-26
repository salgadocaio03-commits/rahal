// Rahal, mini jogo: o que cada bioma tem de seu (26/12/2026). Uma loja por região vende duas coisas que só existem ali, o básico de
// viagem existe em toda região (mais caro longe), e três serviços que eram só do começo: cofre, cartazes e casa para alugar.
// Nada aqui avisa nem marca no mapa: a pessoa descobre andando. Estado que o save guarda: G.bio.
import { ITENS, ICONE, ICONE_P, novaGrade } from './itens.js?v=83';
import { segundos, soma } from './relogio.js?v=83';

// tipo 'preparo': passa no corpo ou na arma e dura um tempo de verdade (dura, em segundos). so: 'carne' não serve num Casco
Object.assign(ITENS, {
  queijo: { nome: 'Queijo de cabra', tipo: 'comida', bioma: 'canions', w: 1, h: 1, kg: 0.4, val: 9, max: 6, fome: 0.32, desc: 'Curado na sombra da pedra. Duro por fora, e não estraga no calor.' },
  breu: { nome: 'Breu de paredão', tipo: 'preparo', bioma: 'canions', w: 1, h: 1, kg: 0.2, val: 26, max: 4, dura: 300, diz: 'Você esfrega o breu nas mãos. O cabo não escorrega mais.', fim: 'O breu das mãos secou.', desc: 'Resina que escorre da rocha no meio-dia. Nas mãos, firma o cabo da arma: cada golpe cansa menos por uns minutos.' },
  frutaLume: { nome: 'Fruta-lume', tipo: 'comida', bioma: 'verde', w: 1, h: 1, kg: 0.3, val: 7, max: 6, fome: 0.14, sede: -0.35, desc: 'Brilha de noite no galho. Por dentro é quase só água doce.' },
  pastaFolha: { nome: 'Pasta de folha amarga', tipo: 'preparo', so: 'carne', bioma: 'verde', w: 1, h: 1, kg: 0.2, val: 24, max: 4, dura: 900, diz: 'A pasta arde e cheira forte. Os mosquitos desistem de você.', fim: 'O cheiro da pasta de folha sumiu.', desc: 'Passada na pele e nos lábios, segura a febre-verde por um bom tempo. Só antes de pegar: depois, é remédio.' },
  conserva: { nome: 'Conserva do porto', tipo: 'comida', bioma: 'baia', w: 1, h: 1, kg: 0.6, val: 13, max: 6, fome: 0.42, sede: 0.06, desc: 'Lata de antes da Secagem, sem rótulo. A Marola jura que é peixe. Não estraga nunca.' },
  graxa: { nome: 'Graxa de navio', tipo: 'preparo', bioma: 'baia', w: 1, h: 1, kg: 0.4, val: 28, max: 4, dura: 900, diz: 'A lâmina fica escura e lisa. Assim ela não perde o fio.', fim: 'A graxa da lâmina acabou.', desc: 'Raspada do eixo dos navios encalhados. Na lâmina, o fio não gasta enquanto ela durar.' },
  paoBrasa: { nome: 'Pão de brasa', tipo: 'comida', bioma: 'cinzas', w: 1, h: 1, kg: 0.3, val: 10, max: 6, fome: 0.3, dura: 300, dizC: 'O pão ainda guarda o calor da brasa. O frio passa longe por um tempo.', fim: 'O calor do pão foi embora.', desc: 'Assado dentro da cinza quente. Mata a fome e esquenta por dentro: bom para a noite.' },
  pastilha: { nome: 'Pastilha de fuligem', tipo: 'preparo', so: 'carne', bioma: 'cinzas', w: 1, h: 1, kg: 0.1, val: 22, max: 4, dura: 900, diz: 'Amarga e fria. O peito abre, mesmo com a cinza no ar.', fim: 'O peito volta a pesar.', desc: 'Os forneiros chupam uma por turno. Enquanto dura, o ar das Cinzas não rouba o fôlego.' },
  doceSal: { nome: 'Tâmara no sal', tipo: 'comida', bioma: 'dunas', w: 1, h: 1, kg: 0.2, val: 12, max: 6, fome: 0.16, dura: 480, dizC: 'O sal segura a água no corpo. A sede vai demorar mais.', fim: 'A boca começa a secar de novo.', desc: 'Receita do povo do pano azul: o sal segura a água no corpo, e a sede anda mais devagar.' },
  kohl: { nome: 'Pó preto dos olhos', tipo: 'preparo', so: 'carne', bioma: 'dunas', w: 1, h: 1, kg: 0.1, val: 25, max: 4, dura: 900, diz: 'Um risco preto embaixo de cada olho. O clarão para de doer.', fim: 'O suor levou o pó dos olhos.', desc: 'Riscado embaixo dos olhos, corta o clarão do sal e a areia no rosto quando venta.' },
  carneSol: { nome: 'Carne de sal', tipo: 'comida', bioma: 'sal', w: 1, h: 1, kg: 0.4, val: 14, max: 6, fome: 0.46, sede: 0.12, desc: 'Curada na crosta branca. Sustenta mais que carne assada e não estraga, mas pede água.' },
  barroBranco: { nome: 'Barro branco', tipo: 'preparo', so: 'carne', bioma: 'sal', w: 1, h: 1, kg: 0.4, val: 24, max: 4, dura: 900, diz: 'O barro seca na pele e racha. O sol bate e não entra.', fim: 'O barro branco caiu da pele.', desc: 'Os Filhos do Sal passam no rosto e nos braços. O sol quase não queima enquanto ele dura.' },
  caldoVigilia: { nome: 'Caldo da vigília', tipo: 'comida', bioma: 'tempestade', w: 1, h: 1, kg: 0.5, val: 12, max: 4, fome: 0.34, sede: -0.2, desc: 'Raiz, osso e erva, numa cabaça fechada com cera. Os peregrinos tomam antes de escutar a Torre.' },
  velaVigilia: { nome: 'Vela da vigília', tipo: 'preparo', so: 'carne', bioma: 'tempestade', w: 1, h: 2, kg: 0.3, val: 30, max: 3, dura: 1200, diz: 'O cheiro da cera abre os olhos. O sono espera do lado de fora.', fim: 'A vela da vigília acabou.', desc: 'Cera com erva do Mosteiro. Pendurada no peito, faz o sono chegar bem mais devagar, sem cobrar depois.' },
});
export const PREPAROS = Object.keys(ITENS).filter(id => ITENS[id].bioma && ITENS[id].dura);

// ---------- os ícones, no mesmo traço dos outros ----------
export function icone(id, f) {
  const c = document.createElement('canvas'); c.width = c.height = 48; const g = c.getContext('2d');
  const q = (cor, ...r) => { g.fillStyle = cor; g.fillRect(...r); }, e = (cor, x, y, a, b, r = 0) => { g.fillStyle = cor; g.beginPath(); g.ellipse(x, y, a, b, r, 0, 7); g.fill(); };
  const p = (cor, ...l) => { g.fillStyle = cor; g.beginPath(); l.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill(); };
  f(g, q, e, p); c.url = c.toDataURL(); c.novo = true; ICONE[id] = ICONE_P[id] = c;
}
const ESC = '#2a1a10';
export const pote = (q, e, corpo, luz, tampa) => { e(ESC, 24, 29, 16, 14); e(corpo, 24, 29, 14.4, 12.4); e(luz, 19, 25, 5, 5.5); q(ESC, 12, 10, 24, 9); q(tampa, 13.5, 11.5, 21, 6); q('rgba(255,255,255,.25)', 13.5, 11.5, 21, 2); };
export const lata = (q, e, corpo, luz, topo) => { e(ESC, 24, 38, 15, 6); q(ESC, 9, 13, 30, 25); e(corpo, 24, 37, 13.5, 4.8); q(corpo, 10.5, 14, 27, 23); q(luz, 13, 16, 5, 21); e(ESC, 24, 13, 15, 6); e(topo, 24, 13, 13.4, 4.6); };
icone('queijo', (g, q, e, p) => { p(ESC, [4, 30], [40, 10], [45, 20], [45, 38], [5, 42]); p('#e8c868', [6, 31], [39, 12], [43, 21], [7, 33]); p('#d8a848', [6.5, 34], [43.5, 22], [43.5, 36.5], [6.5, 40]); for (const [x, y, r] of [[16, 36, 2.6], [27, 32, 3], [37, 31, 2.2]]) { e('#a8782c', x, y, r, r); e('#c08c38', x + 0.6, y + 0.8, r * 0.7, r * 0.6); } p('#f8e4a0', [14, 27], [38, 13], [39, 15], [16, 28]); });
icone('breu', (g, q, e, p) => { p(ESC, [8, 32], [14, 15], [28, 8], [40, 20], [38, 36], [22, 42]); p('#8a3e14', [10, 31], [16, 17], [28, 10], [38, 21], [36, 34.5], [22, 40]); p('#c86a24', [14, 29], [18, 19], [27, 13], [30, 22], [22, 32]); p('#f0a850', [18, 24], [20, 19], [26, 15], [25, 21]); e('#4e1e0a', 31, 30, 3, 2); });
icone('frutaLume', (g, q, e) => { const r = g.createRadialGradient(24, 27, 4, 24, 27, 23); r.addColorStop(0, 'rgba(190,255,150,.75)'); r.addColorStop(1, 'rgba(190,255,150,0)'); g.fillStyle = r; g.fillRect(0, 0, 48, 48); e('#1e3a14', 24, 28, 13, 14); e('#6ab43c', 24, 28, 11.5, 12.4); e('#a8e060', 21, 25, 7.5, 8.5); e('#eaffb0', 19, 22, 3.4, 4); q('#3a2a14', 23, 6, 3, 10); e('#1e3a14', 32, 10, 8, 4, -0.4); e('#4e8a34', 32, 10, 6.6, 2.8, -0.4); });
icone('pastaFolha', (g, q, e) => { pote(q, e, '#7a5232', '#a47448', '#4e8a34'); q('#8cc05a', 17, 9, 14, 3); e('#3a6a28', 31, 31, 4, 6, 0.6); q('#a8d070', 30, 26, 1.5, 10); });
icone('conserva', (g, q, e) => { lata(q, e, '#8a8e92', '#c4c8cc', '#b0b4b8'); q('#a4523c', 10.5, 21, 27, 9); q('#c87a58', 13, 21, 5, 9); e('#6a6e72', 24, 13, 9, 2.8); q('#7a4a2c', 30, 32, 4, 3); q('#7a4a2c', 11, 17, 3, 2); });
icone('graxa', (g, q, e) => { lata(q, e, '#3e4a56', '#64788a', '#16181c'); e('#2c3038', 21, 12, 6, 2); q('#c8a03c', 10.5, 24, 27, 3); e('#0c0e12', 34, 20, 3, 6); });
icone('paoBrasa', (g, q, e) => { const r = g.createRadialGradient(24, 30, 3, 24, 30, 22); r.addColorStop(0, 'rgba(255,140,50,.6)'); r.addColorStop(1, 'rgba(255,140,50,0)'); g.fillStyle = r; g.fillRect(0, 0, 48, 48); e(ESC, 24, 28, 18, 12.5); e('#8a5a34', 24, 28, 16.4, 11); e('#b8804a', 22, 25, 12, 6.8); for (const x of [15, 22, 29]) { g.strokeStyle = '#3a2016'; g.lineWidth = 3.4; g.beginPath(); g.moveTo(x, 32); g.lineTo(x + 5, 21); g.stroke(); g.strokeStyle = '#ff9a3c'; g.lineWidth = 1.4; g.beginPath(); g.moveTo(x, 32); g.lineTo(x + 5, 21); g.stroke(); } });
icone('pastilha', (g, q, e) => { for (const [x, y] of [[17, 31], [31, 33], [24, 19]]) { e(ESC, x, y, 9.5, 7.5); e('#3a4248', x, y, 8, 6); e('#5e6c74', x - 1, y - 1.5, 6, 3.6); e('#9ab0b8', x - 3, y - 2.6, 2, 1.1); } });
icone('doceSal', (g, q, e) => { for (const [x, y, a] of [[17, 29, 0.5], [31, 28, -0.5], [24, 18, 0]]) { e(ESC, x, y, 10.5, 7, a); e('#6e2e14', x, y, 9, 5.6, a); e('#a4522c', x - 1, y - 1.6, 6, 2.4, a); for (let i = 0; i < 6; i++) q('#f6f0e4', x - 6 + ((i * 37) % 12), y - 3 + ((i * 23) % 6), 1.8, 1.8); } });
icone('kohl', (g, q, e, p) => { e(ESC, 21, 32, 14, 9.5); e('#2e6a8a', 21, 31.5, 12.5, 8); e('#5a9ec0', 17, 29, 4, 3); e(ESC, 21, 25, 10, 4); e('#0e0c10', 21, 25, 8.4, 2.8); p(ESC, [20, 24], [40, 5], [44, 8], [24, 27]); p('#c8a468', [22, 24], [40, 7], [42, 8.5], [24, 25.5]); });
icone('carneSol', (g, q, e, p) => { p(ESC, [7, 14], [38, 7], [43, 30], [30, 42], [9, 36]); p('#8a3a2a', [9, 15.5], [37, 9], [41, 29.5], [29, 40], [11, 34.5]); p('#b45a42', [12, 18], [34, 12.5], [36, 20], [14, 26]); g.strokeStyle = '#e8c4a8'; g.lineWidth = 2; g.beginPath(); g.moveTo(13, 29); g.lineTo(37, 23); g.stroke(); for (let i = 0; i < 16; i++) q('#f8f2e8', 12 + ((i * 53) % 25), 15 + ((i * 31) % 19), 2, 2); });
icone('barroBranco', (g, q, e) => { e(ESC, 24, 30, 19, 12.5); e('#8a5a3c', 24, 30, 17.4, 11); e('#b07a54', 17, 33, 6, 4); e(ESC, 24, 23, 17, 8); e('#f0e8da', 24, 23, 15.4, 6.6); e('#fffaf0', 20, 21, 7, 2.6); g.strokeStyle = '#c4b8a4'; g.lineWidth = 1.3; g.beginPath(); g.moveTo(14, 25); g.lineTo(22, 23); g.lineTo(27, 27); g.moveTo(22, 23); g.lineTo(30, 19); g.stroke(); });
icone('caldoVigilia', (g, q, e) => { e(ESC, 24, 31, 15, 13); e('#b87a3c', 24, 31, 13.4, 11.4); e('#e0a860', 19, 27, 4.6, 5); q(ESC, 18, 8, 12, 13); q('#a46a34', 19.5, 12, 9, 9); q('#e8dcb8', 18.5, 7, 11, 6); q('#fff6dc', 18.5, 7, 11, 2); q('#6a4a8a', 11, 30, 26, 3); });
icone('velaVigilia', (g, q, e) => { const r = g.createRadialGradient(24, 10, 2, 24, 10, 15); r.addColorStop(0, 'rgba(255,220,120,.8)'); r.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = r; g.fillRect(0, 0, 48, 34); q(ESC, 16, 17, 16, 28); q('#e8dcc0', 17.5, 18.5, 13, 25); q('#fff8e4', 19, 18.5, 3.5, 25); q('#6a4a8a', 17.5, 29, 13, 5); q('#9a78c0', 17.5, 29, 13, 1.6); q('#3a2a1a', 23.3, 13, 1.6, 6); e('#ff9a3c', 24, 9.5, 3.4, 6); e('#fff0a8', 24, 11, 1.7, 3.4); });

// ---------- as casas para alugar ----------
export const ALUGUEIS = {
  pedraA: { dono: 'Jandira', preco: 30, onde: 'na Vila na Pedra', placa: ['ALUGA-SE. Falar com a Jandira.', '(A porta é baixa. De dentro vem um ar frio.)'], fala: ['A de baixo da pedra comprida, na ponta da vila. Era do meu irmão, que foi atrás de cobre.', 'Tem cama e baú. O fresco é de graça.'] },
  zincoA: { dono: 'Zinco', preco: 25, onde: 'na rua de zinco', placa: ['VAGO. Tratar com o Zinco.', '(Um cadeado que qualquer um abriria. Ninguém abriu.)'], fala: ['Barraco bom. Só chove dentro quando chove, e não chove.', 'O baú tem tranca. A tranca é minha, então é boa.'] },
};
// quem guarda dinheiro com o selo da Guilda, uma pessoa por região
const COFRES = ['Jandira', 'Marola', 'Quitéria da Intendência', 'Dona Serra', 'Velha Zaíra', 'Abade Severo', 'Tesh'];

export function criaBiomas(C) {
  const { G, eu, som, aviso, abreFala, escolhas } = C, Z = () => G.bio, agora = () => C.agoraMin();
  const NOVO = () => ({ efe: {}, casas: {} });
  const falta = k => (Z() && Z().efe[k] ? segundos(Z().efe[k]) - segundos(agora()) : 0), tem = k => falta(k) > 0;
  function comeca(d) {
    G.bio = { ...NOVO(), ...(d ? JSON.parse(JSON.stringify({ efe: d.efe || {}, casas: d.casas || {} })) : {}) };
    for (const k in Z().efe) if (!PREPAROS.includes(k) || !Number.isFinite(Z().efe[k])) delete Z().efe[k];
    for (const k in Z().casas) { const c = Z().casas[k]; if (!ALUGUEIS[k] || !c) { delete Z().casas[k]; continue; } c.bau = c.bau ? C.desGrade(c.bau) : novaGrade(8, 6); }
  }
  const dados = () => ({ efe: { ...Z().efe }, casas: Object.fromEntries(Object.entries(Z().casas).map(([k, c]) => [k, { ...c, bau: C.serGrade(c.bau) }])) });
  const liga = id => { Z().efe[id] = soma(agora(), ITENS[id].dura); };
  function usaItem(e, leva, gasta) {   // devolve verdadeiro quando o item é daqui
    const id = e.it.id, d = ITENS[id]; if (d.tipo !== 'preparo') return false;
    if (d.so === 'carne' && C.maquina()) { som.nao(); aviso('Chapa e parafuso não sentem isso.', 2); return true; }
    if (falta(id) > d.dura * 0.5) { som.nao(); aviso('Ainda está fazendo efeito.', 2); return true; }
    leva('come', () => { liga(id); gasta(); aviso(d.diz, 3); });
    return true;
  }
  const comeu = id => { const d = ITENS[id]; if (d.dura) { liga(id); aviso(d.dizC, 3); } };
  function passo() { for (const k in Z().efe) if (!tem(k)) { delete Z().efe[k]; if (!eu.caido && !G.evento) aviso(ITENS[k].fim, 2.4); } }

  // ---------- a casa alugada ----------
  const casa = id => Z().casas[id], minha = id => !!casa(id) && casa(id).ate > G.dia;
  function aluga(id, volta) {
    const A = ALUGUEIS[id], nova = !minha(id), c = casa(id) || (Z().casas[id] = { ate: 0, bau: novaGrade(8, 6) });
    eu.corpo.cunhas -= A.preco; som.moeda(); c.ate = Math.max(G.dia, c.ate) + 7;
    abreFala(A.dono, nova ? [...A.fala, 'Sete dias. O que ficar no baú fica guardado, mesmo se o aluguel vencer.'] : ['Mais sete dias. Vence ' + C.dias(c.ate - G.dia) + '.'], volta);
  }
  // o que entra nas conversas de quem já existe: antes do "Até mais"
  function mais(quem, op) {
    const ult = op[op.length - 1]; if (!ult || ult.txt !== 'Até mais') return op;
    const novas = [], volta = () => C.volta(quem, op);
    if (quem === 'Noviça Lúmen') novas.push({ txt: 'Negociar', f: () => C.abreLoja('mosteiro') });
    if (COFRES.includes(quem)) novas.push({ txt: 'Cofre com o selo da Guilda', f: () => C.cofre(quem, volta) });
    for (const [id, A] of Object.entries(ALUGUEIS)) if (A.dono === quem) novas.push({ txt: (minha(id) ? 'Pagar mais uma semana da casa (' : 'Alugar uma casa por uma semana (') + A.preco + ' cunhas)', off: eu.corpo.cunhas < A.preco, porque: 'Faltam cunhas.', f: () => aluga(id, volta) });
    return novas.length ? [...op.slice(0, -1), ...novas, ult] : op;
  }
  const rotulo = c => (c.usa === 'casaR' ? (minha(c.casa) ? 'Entrar na casa alugada' : 'Ler a placa') : c.usa === 'cartazes' ? 'Ler os cartazes' : c.usa === 'camaR' ? 'Dormir na cama' : c.usa === 'bauR' ? 'Abrir o baú' : null);
  function usa(c) {
    if (c.usa === 'casaR') { if (minha(c.casa)) C.entra(c.casa); else abreFala('Placa na porta', casa(c.casa) ? ['Aluguel vencido. Suas coisas estão no baú, do jeito que ficaram.', ALUGUEIS[c.casa].placa[0]] : ALUGUEIS[c.casa].placa); return true; }
    if (c.usa === 'cartazes') { C.quadro(); return true; }
    if (c.usa === 'camaR') { C.dormir(); return true; }
    if (c.usa === 'bauR') { C.abreGrade('Baú da casa alugada', casa(c.casa).bau); return true; }
    return false;
  }
  return { comeca, dados, tem, falta, usaItem, comeu, passo, mais, rotulo, usa, minha };
}
