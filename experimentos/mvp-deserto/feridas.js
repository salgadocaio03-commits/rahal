// Rahal, mini jogo: o corpo ferido, igual para todo mundo que pode se machucar: você, quem anda com você, quem briga e os bichos.
// Cada um guarda o quanto cada parte está ruim (0 a 1) em o.ferida: cabeca, tronco, braco, pernas, com o lado da perna e do braço.
// De 0,4 para cima a ferida aparece no corpo: o parado e o andar passam a ser os do lugar machucado, com um jeito para cada raça
// (sprite-detalhado/ferido.py), e o corpo perde alguma coisa: a perna, o passo; o braço, a força e a guarda; as costelas, o
// fôlego; a cabeça, a rapidez. As folhas só chegam quando alguém perto se fere naquele lugar.
export const PARTES = ['cabeca', 'tronco', 'braco', 'pernas'];
export const FUNDA = 0.4;
const GRUPO = { mancae: 'manca', mancad: 'manca', bracoe: 'braco', bracod: 'braco', costela: 'costela', tonto: 'tonto', pata: 'pata', corpo: 'corpo' };
export const novaFerida = () => ({ cabeca: 0, tronco: 0, braco: 0, pernas: 0 });
// o que cada um diz quando sente (quem anda com você; gente de carne e gente de chapa)
const DIZ = { pernas: ['Minha perna...', 'Ai, a perna. Pera.'], braco: ['Não sinto a mão.', 'O braço... ai.'], tronco: ['Quebrou alguma coisa aqui dentro.', 'Dói pra respirar.'], cabeca: ['Tá tudo girando.', 'Vi estrela.'] };

export function criaFeridas(C) {
  const { G, eu, joca, R, HEROI, ARTE, aviso, balao, clamp } = C;
  const F = o => o.ferida || (o.ferida = novaFerida());
  const agora = () => performance.now() / 1000;
  const lado = () => (R() < 0.5 ? 'e' : 'd');
  // um golpe pegou aqui
  function machuca(o, parte, k) {
    if (!(k > 0)) return; const f = F(o); if (o.fera && parte === 'braco') parte = 'pernas';
    const antes = f[parte] || 0;
    if (parte === 'pernas' && (antes < 0.15 || !f.lado)) f.lado = lado();
    if (parte === 'braco' && (antes < 0.15 || !f.ladoB)) f.ladoB = lado();
    f[parte] = clamp(antes + k, 0, 1);
    if (antes >= FUNDA || f[parte] < FUNDA) return;
    const q = (l, a, b) => (l === 'd' ? a : b), maq = C.maquina(o);
    if (o === eu) aviso(maq ? { pernas: 'O joelho ' + q(f.lado, 'direito', 'esquerdo') + ' travou: você arrasta a perna.', braco: 'O ombro ' + q(f.ladoB, 'direito', 'esquerdo') + ' soltou: o braço pende.', tronco: 'O peito entortou: o fôlego custa a voltar.', cabeca: 'A cabeça saiu do eixo e escurece a vista.' }[parte]
      : { pernas: 'A perna ' + q(f.lado, 'direita', 'esquerda') + ' dói: você manca.', braco: 'O braço ' + q(f.ladoB, 'direito', 'esquerdo') + ' dói: o golpe sai fraco.', tronco: 'Costelas doendo: o fôlego custa a voltar.', cabeca: 'A pancada na cabeça escurece a vista.' }[parte], 3);
    else if ((o === joca || o.contratado) && C.naTela(o)) balao(o, DIZ[parte][R() * 2 | 0], 2.2, 0.3);
  }
  // o lugar que mais dói agora (ou null)
  function tipo(o) {
    const f = o.ferida; if (!f) return null; let m = null, v = FUNDA;
    for (const p of ['pernas', 'braco', 'tronco', 'cabeca']) if ((f[p] || 0) >= v + (m ? 0.02 : 0)) { m = p; v = f[p]; }
    if (!m) return null;
    if (o.fera) return { pernas: 'pata', braco: 'pata', tronco: 'corpo', cabeca: 'tonto' }[m];
    return m === 'pernas' ? 'manca' + (f.lado || 'e') : m === 'braco' ? 'braco' + (f.ladoB || 'e') : m === 'tronco' ? 'costela' : 'tonto';
  }
  // as folhas deste ferimento já estão aqui? (quem não tem desenho de ferido manca do jeito de antes)
  const temFolha = (o, t) => (C.camadas(o) ? HEROI.ferido(GRUPO[t], o === joca ? 'joca' : 'eu') : o.arte ? ARTE.ferido(o.arte, GRUPO[t], agora()) : null) === true;
  // de quanto em quanto o corpo anda por quadro, na direção em que ele vai: o pé fica colado no chão
  const PASSO = new Map();
  function passada(o, t = o.ferTipo) {
    if (!t) return null; const dono = C.camadas(o) ? C.camadas(o) : o.arte, k = dono + t + o.dir, ja = PASSO.get(k); if (ja) return ja;
    const T = C.camadas(o) ? HEROI.passosDoFerido(dono, GRUPO[t]) : ARTE.passosDoFerido(dono); if (!T || T[t] === undefined) return null;
    const a = o.dir * Math.PI / 4, e = Math.hypot(Math.sin(a), 0.5 * Math.cos(a)), r = typeof T[t] === 'number' ? { med: T[t] * e } : { d: T[t].d.map(v => Math.max(1.5, v * e)), apoio: T[t].apoio };
    if (r.d) r.med = r.d.reduce((s, v) => s + v, 0) / 8; PASSO.set(k, r); return r;
  }
  // bicho em disparada não troca de perna mais rápido que isto: a passada estica
  const passoDoBicho = (o, W) => Math.max(W.med, Math.hypot(o.vx, o.vy) / 28);
  // o quadro do corpo ferido, parado (0) ou andando (1 a 8); null: usa o de sempre. Correndo, só a perna muda o jeito
  function quadro(o) {
    const t = tipo(o); o.ferTipo = null; if (!t) return null;
    if (o.anda && o.correndo && !['mancae', 'mancad', 'pata'].includes(t)) return null;
    if (!temFolha(o, t)) return null;
    if (o.anda) { const p = passada(o, t); if (!p || !o.fera && Math.hypot(o.vx, o.vy) / p.med > 42) return null; }
    o.ferTipo = t; return t + (o.anda ? 1 + Math.floor(o.ph) % 8 : 0);
  }
  // as armas e o escudo foram desenhados para o boneco de sempre: no corpo ferido usam o quadro parado, na mão de agora
  const doArmado = q => (ARTE.EH_FERIDO.test(q) ? 'parado' : q);

  // ---------- o que cada ferida tira ----------
  const ruim = (o, p) => (o.ferida ? clamp(((o.ferida[p] || 0) - FUNDA) / 0.5, 0, 1) : 0), funda = (o, p) => !!o.ferida && (o.ferida[p] || 0) >= FUNDA;
  const passo = o => (funda(o, 'pernas') ? (o.fera ? 0.8 : 0.84) - 0.14 * ruim(o, 'pernas') : 1);
  const golpe = o => (funda(o, 'braco') ? 0.86 - 0.1 * ruim(o, 'braco') : 1);
  const guarda = o => (funda(o, 'braco') ? 1.25 : 1);
  const folego = o => (funda(o, 'tronco') ? 0.6 : 1);
  // ---------- a cada passo ----------
  const naTala = o => (o.tala === 'braco' ? 'braco' : o.tala ? 'pernas' : null);   // true, nos saves de antes, é a perna
  // pôr a tala: na perna ou no braço, o que estiver pior (devolve onde ficou, ou '' se não há o que imobilizar)
  function tala(o) {
    const f = F(o), p = (f.braco || 0) > (f.pernas || 0) ? 'braco' : 'pernas'; if (!(f[p] >= 0.15)) return '';
    o.tala = p; f[p] = Math.max(0, f[p] - 0.35); return p;
  }
  function passa(o, dt) {
    const f = o.ferida; if (!f) return;
    if (o !== eu && (funda(o, 'cabeca') || o.fera && funda(o, 'tronco'))) o.cd = (o.cd || 0) + dt * 0.3;   // zonzo: demora mais entre um golpe e outro
    const meu = o === eu || o === joca || o.contratado, r = dt * (meu ? 0.0009 : o.vida >= 0.97 ? 0.08 : 0.003);
    for (const p of PARTES) if (f[p]) f[p] = Math.max(0, f[p] - (o.tala && p === naTala(o) ? dt * 0.004 : r));
    if (o.tala && !(f[naTala(o)] > 0.05)) o.tala = false;
    const t = tipo(o); if (!t || !C.maquina(o) || !C.naTela(o)) return;
    if (R() < dt * 0.9) {   // chapa solta: faísca na junta e pingo de óleo
      const y = t.startsWith('manca') ? 34 : t === 'tonto' ? 128 : t === 'costela' ? 88 : 100, l = t.endsWith('e') && t !== 'costela' ? -1 : t.endsWith('d') ? 1 : 0, c = Math.cos(o.ang), x = o.x + l * c * 14;
      C.faisca(x, o.y - y, '#ffd27a', 3 + (R() * 4 | 0)); G.poeira.push({ x, y: o.y - y, vx: 0, vy: 10, t: 0, v: 1.1, tam: 2, c: [40, 34, 28], cai: true, chao: o.y + 2 + R() * 6 });
    }
  }
  // chama as folhas antes de precisar delas: quem está perto e já apanhou um pouco
  function chama(l) { for (const o of l) { const f = o.ferida; if (!f) continue; let m = null, v = 0.2; for (const p of PARTES) if (f[p] > v) { v = f[p]; m = p; } if (!m) continue; const g = o.fera ? { pernas: 'pata', braco: 'pata', tronco: 'corpo', cabeca: 'tonto' }[m] : { pernas: 'manca', braco: 'braco', tronco: 'costela', cabeca: 'tonto' }[m]; if (C.camadas(o)) HEROI.ferido(g, o === joca ? 'joca' : 'eu'); else if (o.arte) ARTE.ferido(o.arte, g, agora()); } }
  // cura: quanto sai de cada parte (ou só da pior); mul: dormir multiplica o que sobra
  const alivia = (o, k, p) => { const f = F(o); for (const x of p ? [p] : PARTES) f[x] = Math.max(0, (f[x] || 0) - k); };
  const zera = o => { o.ferida = novaFerida(); o.tala = false; };
  const dorme = (o, mul) => { const f = F(o); for (const p of PARTES) f[p] = (f[p] || 0) * mul; };
  const pior = o => { const f = F(o); return PARTES.slice().sort((a, b) => (f[b] || 0) - (f[a] || 0))[0]; };
  const soma = o => { const f = F(o); return PARTES.reduce((s, p) => s + (f[p] || 0), 0); };
  const le = d => { const n = novaFerida(); if (d && typeof d === 'object') { for (const p of PARTES) if (d[p] > 0) n[p] = clamp(+d[p], 0, 1); for (const k of ['lado', 'ladoB']) if (d[k] === 'e' || d[k] === 'd') n[k] = d[k]; } return n; };
  return { F, machuca, tipo, temFolha, quadro, passada, passoDoBicho, doArmado, funda, passo, golpe, guarda, folego, tala, naTala, passa, chama, alivia, zera, dorme, pior, soma, le, PASSO };
}
