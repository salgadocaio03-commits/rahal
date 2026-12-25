// v66: os itens novos que fazem alguma coisa no mundo: o que se atira (funda, dardo, boleadeira, arpão), o que se usa
// (luneta, pá, corda, gazua, algema, agulha, chá) e o que se carrega (armação, odre, muda, tinta).
// Aqui ficam as regras; os números dos itens estão em itens.js. Estado que o save guarda: G.itn.
import { ITENS, ICONE, conta, tira, guarda, guardaIt, novaGrade, novoItem, pesoTotal, cargaMax, arma, veste, nomeIt, ehSeca } from './itens.js?v=70';
import { LUGAR } from './mundo.js?v=70';
import { regiaoEm } from './regioes.js?v=70';

const NOVO = () => ({ covas: [], arms: [], plantas: [], cha: null, alg: null, beira: 0, muda: [0, 0] });
const FORTE = LUGAR.forte, ARCA = LUGAR.arca, NINHO = LUGAR.ninho;
// onde a corda pega: uma falha no alto do muro. dentro/fora: quanto anda para cada lado
const FALHAS = [
  { id: 'forte', x: FORTE.x - 900, y: FORTE.y, fora: 110, dentro: -90, alto: 164, w: 30 },
  { id: 'arca', x: ARCA.x - 1025, y: ARCA.y, fora: 120, dentro: -110, alto: 178, w: 18, claro: true },
];
// terra mexida: um montinho sem cor própria, só luz e sombra, para servir em qualquer chão
export function monteDeTerra(pixArte, estaca) {
  return pixArte(66, 34, 1, r => { const cx = 33, cy = 22;
    for (let y = 8; y < 33; y++) for (let x = 2; x < 64; x++) { const u = (x - cx) / 30, v = (y - cy) / 10.5, bo = Math.sin(x * 0.9) * 0.07 + Math.sin(x * 0.37 + y) * 0.06, d = u * u + v * v + bo; if (d > 1) continue;
      const alto = (y - cy) / 10.5 + u * 0.35, n = (x * 7 + y * 13 + (x * y) % 5) % 11; r(x, y, 1, 1, d > 0.86 ? 'rgba(40,24,12,.42)' : n === 0 ? 'rgba(40,24,12,.4)' : alto < -0.35 ? 'rgba(255,238,205,.34)' : alto > 0.35 ? 'rgba(50,30,16,.3)' : 'rgba(90,60,34,.14)'); }
    if (estaca) { r(45, 2, 3, 19, '#2a1a10'); r(46, 3, 1, 17, '#7a5636'); r(43, 6, 7, 2, '#5a3c24'); } });
}
const BEIRA = { x: NINHO.x + 480, y: NINHO.y - 200 };   // a prateleira de pedra em cima do paredão
export function criaUtensilios(C) {
  const { G, eu, R, dist, entre, som, aviso, balao, escolhas, abreFala } = C, Z = () => G.itn;
  const corpo = () => eu.corpo, bolsa = () => eu.corpo.grade, noPe = id => veste(eu.corpo, 'pes') === id;
  const agora = () => G.dia * 1440 + G.min, reg = (x, y) => (regiaoEm(x, y, 0.97) || {}).id;
  const naMao = id => veste(eu.corpo, 'arma1') === id;
  let cabo = null, sono = [], presas = [], olho = null, ultimo = -99, algoz = null, fuga = 0, tCorrente = 0, tNervo = 0, andou = null;

  function comeca(d) {
    G.itn = { ...NOVO(), ...(d || {}) };
    const D = Z(); for (const k of ['covas', 'arms', 'plantas']) if (!Array.isArray(D[k])) D[k] = []; if (!D.cha || typeof D.cha !== 'object') D.cha = null; if (!Array.isArray(D.muda)) D.muda = [0, 0];
    D.covas = D.covas.map(c => ({ ...c, g: C.desGrade(c.g) })); D.arms = (D.arms || []).map(c => ({ ...c, g: C.desGrade(c.g) })); D.plantas = (D.plantas || []).map(p => ({ ...p }));
    for (const s of [...sono, ...presas]) { s.o.apagado = 0; s.o.amarrado = 0; }
    if (algoz) algoz.algemado = false;
    cabo = null; sono = []; presas = []; olho = null; algoz = null; andou = null; ultimo = -99;
    if (D.alg) { const b = C.bandidos.find(b => b.procurado); if (b) { C.vesteProcurado(b); algema(b, true); Object.assign(b, { x: eu.x + 50, y: eu.y + 20 }); } else D.alg = null; }
  }
  // o que está no ar ou nas pernas de alguém na hora de salvar conta como caído no chão
  const soltos = () => [...presas.map(p => ({ id: 'boleadeira', q: 1, x: p.o.x, y: p.o.y, it: p.it })), ...G.flechas.filter(f => f.it).map(f => ({ id: f.it.id, q: 1, x: f.x, y: f.y, it: f.it }))];
  const dados = () => ({ ...Z(), covas: Z().covas.map(c => ({ ...c, g: C.serGrade(c.g) })), arms: Z().arms.map(c => ({ ...c, g: C.serGrade(c.g) })), alg: algoz && algoz.procurado ? 1 : null });

  // ================= o que se atira =================
  const semPedra = () => { const t = C.chaoEm(eu.x, eu.y, eu.sub).tipo; return t === 'sal' || !eu.sub && reg(eu.x, eu.y) === 'dunas'; };   // em volta só há areia ou sal
  function podeAtirar(a) {
    const nao = txt => { som.nao(); aviso(txt, 1.8); return false; };
    if (!a.tiro) return conta(bolsa(), 'flecha') > 0 || nao('Sem flechas.');
    if (a.tiro === 'pedra' && semPedra() && !conta(bolsa(), 'pedra')) return nao('Aqui não tem uma pedra no chão. Só se você trouxe.');
    if (a.tiro === 'dardo' && C.maquina()) return nao('Um Casco não tem sopro.');
    if (a.tiro === 'dardo' && !conta(bolsa(), 'dardo')) return nao('Sem dardos.');
    if (eu.fol <= 0.02) return nao('Sem fôlego.');
    return true;
  }
  let gestoSolto = null;
  const gestoTiro = k => { const q = (arma(eu.corpo).qTiro || gestoSolto); return k ? gestoSolto && gestoSolto[1] : q && q[0]; };
  const VOO = { pedra: [520, 300], dardo: [620, 120], boleadeira: [440, 120], arpao: [600, 100] };
  function atira(a, p) {
    if (p < (a.tiro === 'arpao' ? 0.35 : 0.22)) { eu.estado = 'livre'; eu.acao = null; return; }   // não armou o bastante: não sai nada
    gestoSolto = a.qTiro;
    let an = eu.ang; const o = eu.trava, [v0, v1] = VOO[a.tiro], v = v0 + p * v1;
    if (o) { const t = dist(eu, o) / v; an = C.angDe(o.x + o.vx * t - eu.x, o.y + o.vy * t - eu.y); }
    const alc = (a.tiro === 'arpao' ? 300 : a.alc) * (0.55 + 0.45 * p), f = { tiro: a.tiro, x: eu.x + Math.sin(an) * 30, y: eu.y + Math.cos(an) * 30 / 1.6, vx: Math.sin(an) * v, vy: Math.cos(an) * v / 1.6, ang: an, dono: eu, dano: a.dano * (0.5 + p * 0.8), ef: a.ef, vida: alc / v, dur: alc / v, t0: G.t };
    eu.fol -= a.fol; eu.folPausa = 0.5; if (eu.agachado) eu.furtivo = 0.6;
    if (a.tiro === 'pedra' && semPedra()) { tira(bolsa(), 'pedra', 1); f.minha = true; }
    if (a.tiro === 'dardo') tira(bolsa(), 'dardo', 1);
    if (a.tiro === 'boleadeira') { f.it = eu.corpo.eq.arma1; eu.corpo.eq.arma1 = null; }
    if (a.tiro === 'arpao') { f.dano = a.dano * 0.8 * (0.6 + p * 0.6); eu.acao.dur = 1.1; }
    G.flechas.push(f); if (a.tiro === 'dardo') som.passo(false, 'areia'); else som.vento_golpe(a.tiro === 'arpao' ? 0.6 : 0.25);
  }
  const pequeno = o => o.fera && !C.FERA[o.fera].grande;
  const manso = o => o === C.cao || o.carga;
  function assusta(x, y, r) { for (const f of C.feras) if (pequeno(f) && !manso(f) && !f.caido && !f.oculto && !(f.alto > 30) && Math.hypot(f.x - x, f.y - y) < r) { f.ia = 'volta'; f.fugiu = true; f.raiva = 0; if (C.naTela(f)) som.em(f.x).ganido(); } }
  // o que saiu da mão acertou alguém (um só, sempre)
  function acertou(f, o, ux, uy) {
    if (o.inimigo) C.treina('arremesso', 0.06 * C.aula(o));
    if (f.tiro === 'pedra') {
      C.recebe(o, eu, f.dano * (1 + C.tk('arremesso') * 0.015), false, { classe: 'clava', eq: 0.12, kg: 0.3, tonto: C.sabe('arremesso', 3) && R() < 0.35 }, ux, uy, true);
      C.barulho(f.x, f.y, 300); assusta(f.x, f.y, 260);
    } else if (f.tiro === 'arpao') {
      C.recebe(o, eu, f.dano * (1 + C.tk('arremesso') * 0.015), false, { classe: 'lanca', eq: 0.2, kg: 1.6, ef: f.ef }, ux, uy, true);
      if (o.caido || o.ifr > 0) return;
      cabo = { o, t: 0, grande: o.fera && C.FERA[o.fera].grande || o.vidaMax > 2.2 };
      if (eu.estado !== 'solta') { cabo = null; return; }
      eu.acao.t = 0; eu.acao.dur = 1.3; if (cabo.grande) aviso('Pesado demais. É você quem vai.', 1.8);
    } else if (f.tiro === 'dardo') {
      if (C.ehMaquina(o) || o.chefe) { som.em(o.x).bloqueio(0.1); return aviso(C.ehMaquina(o) ? 'O espinho bate na chapa e cai.' : 'Ele arranca o espinho com dois dedos.', 2.2); }
      const s = sono.find(s => s.o === o); if (s) { s.n++; } else sono.push({ o, n: 1, t: 6, quer: o.fera && C.FERA[o.fera].grande ? 2 : 1 });
      if (o.ia !== 'luta') { if (o.fera) { if (!pequeno(o)) { o.ia = 'luta'; o.raiva = G.t + 8; o.raivaDe = eu; } } else if (dist(o, eu) < 260 && !eu.agachado) { o.ia = 'luta'; o.viu = 1.2; } else { o.alvo = { x: eu.x + entre(-160, 160), y: eu.y + entre(-120, 120) }; o.espera = 5; o.viu = 0.6; } }
      C.balaoDe(o, 'Ai! ...Que bicho foi esse?');
    } else if (f.tiro === 'boleadeira') {
      if (o.fera && !pequeno(o)) { som.em(o.x).bloqueio(0.3); C.largaChao('boleadeira', 1, f.it, o.x + entre(-20, 20), o.y + 16); return aviso('Nem deu a volta na perna. Bicho grande demais.', 2.4); }
      const seg = o.chefe ? 3 : C.sabe('arremesso', 3) ? 11 : 7; presas.push({ o, it: f.it, t: seg }); o.amarrado = G.t + seg; o.vx = o.vy = 0; o.estado = 'dano'; o.acao = { t: 0, dur: 0.5 }; som.em(o.x).acerto(0.3, false); C.poeira(o.x, o.y, 8);
      if (o.ia !== 'luta' && o.inimigo) { o.ia = 'luta'; o.viu = 1.2; o.raiva = G.t + 9; o.raivaDe = eu; }
    }
  }
  function caiuTiro(f) {   // não acertou ninguém: cai no chão
    if (f.acertou) return;
    if (f.tiro === 'pedra') { C.poeira(f.x, f.y, 5); som.em(f.x).bloqueio(0.12); C.barulho(f.x, f.y, 460); assusta(f.x, f.y, 260); if (f.minha && R() < (C.sabe('arremesso', 1) ? 1 : 0.7)) C.largaChao('pedra', 1, null, f.x, f.y); }
    if (f.tiro === 'dardo' && R() < (C.sabe('arremesso', 1) ? 0.85 : 0.5)) C.largaChao('dardo', 1, null, f.x, f.y);
    if (f.tiro === 'boleadeira') { C.poeira(f.x, f.y, 5); C.largaChao('boleadeira', 1, f.it, f.x, f.y); }
    if (f.tiro === 'arpao' && eu.estado === 'solta') eu.acao.dur = Math.min(eu.acao.dur, eu.acao.t + 0.35);   // puxa de volta pelo cabo
  }
  const voando = () => !!cabo || G.flechas.some(f => f.tiro === 'arpao');
  function acorda(o) { o.apagado = 0; o.dorme = false; if (!o.caido) { o.ia = o.inimigo && !o.fera ? 'ronda' : 'volta'; } }
  // quem está dormindo, amarrado ou algemado não segue a própria cabeça
  function fora(o, dt) {
    if (o.algemado) { andaPreso(o, dt); return true; }
    if (o.apagado) { if (G.t > o.apagado) { acorda(o); return false; } o.vx = o.vy = 0; o.anda = false; o.bloqueando = false; if (C.naTela(o) && R() < dt * 0.6) G.zzz.push({ x: o.x + 10, y: o.y - 50, t: 0 }); return true; }
    if (o.amarrado > G.t && o.fera) { o.vx *= 0.8; o.vy *= 0.8; o.anda = false; return true; }
    return false;
  }

  // ================= mãos, pés e costas =================
  function saque() {   // o poncho cobre a mão: a primeira arma demora um instante
    const d = G.t - ultimo; ultimo = G.t; return veste(eu.corpo, 'tronco') === 'poncho' && d > 8 && eu.corpo.eq.arma1 ? 0.35 : 0;
  }
  function golpeou() { ultimo = G.t; }
  function desarma(o, ux, uy) {
    if (!o.inimigo || o.fera || o.chefe || !o.corpo || !o.corpo.eq.arma1 || o.desarmou === G.dia) return;
    const it = o.corpo.eq.arma1; o.desarmou = G.dia; o.corpo.eq.arma1 = null; o.bloqueando = false;
    C.largaChao(it.id, 1, it, o.x + ux * 90 + entre(-20, 20), o.y + uy * 50 + entre(-10, 10)); som.aparo(); C.faisca(o.x, o.y - 95, '#ffe8a0', 10);
    if (!G.avisou.desarma) { G.avisou.desarma = 1; aviso('A corrente enrola na arma e leva junto.', 2.6); }
  }
  const naoCorre = () => { if (veste(eu.corpo, 'mochila') !== 'armacao') return false; if (!G.avisou.armacao && C.querCorrer()) { G.avisou.armacao = 1; aviso('Com a armação nas costas não dá para correr. O botão de rolar larga ela no chão.', 3.5); } return true; };
  function largaArmacao() {
    if (veste(eu.corpo, 'mochila') !== 'armacao') return false;
    if (eu.estado !== 'livre' || eu.sub || eu.caido) return true;
    const c = eu.corpo, it = c.eq.mochila; Z().arms.push({ x: Math.round(eu.x - Math.sin(eu.ang) * 26), y: Math.round(eu.y - Math.cos(eu.ang) * 12), it: it.id, g: c.grade });
    c.eq.mochila = null; c.grade = novaGrade(4, 2); som.acerto(0.5, false); C.poeira(eu.x, eu.y, 10); aviso('Você solta o cinto. A carga desce das costas e espera ali.', 2.5); C.mudouRoupa(); return true;
  }
  function pegaArmacao(a) {
    const c = eu.corpo;
    if (c.eq.mochila) return C.abreGrade('Armação de carga', a.g);
    for (const e of c.grade.l.slice()) { c.grade.l.splice(c.grade.l.indexOf(e), 1); const n = guardaIt(a.g, e.it); if (n > 0) { e.it.q = n; C.largaChao(e.it.id, n, e.it); } }
    c.eq.mochila = novoItem('armacao'); c.grade = a.g; Z().arms.splice(Z().arms.indexOf(a), 1); som.cata(); C.mudouRoupa(); aviso('Você se abaixa, passa o cinto na testa e levanta com tudo.', 2.5);
  }
  function pega(ch) {
    if (ch.id !== 'boleadeira' || eu.corpo.eq.arma1) return false;
    eu.corpo.eq.arma1 = ch.it || novoItem('boleadeira'); G.noChao.splice(G.noChao.indexOf(ch), 1); som.cata(); return true;
  }
  const areia = () => { const r = reg(eu.x, eu.y); return !eu.sub && C.chaoEm(eu.x, eu.y, false).tipo !== 'pedra' && (!r || r === 'dunas' || r === 'baia'); };
  const inteiro = s => (eu.corpo.eq[s].gasto || 0) < 0.95;
  const passada = () => (noPe('sandaliaDuna') && !areia() ? 0.88 : 1);
  const mudo = () => noPe('botasFeltro') && inteiro('pes') && !eu.correndo;
  const pisaLeve = () => noPe('botasFeltro') && inteiro('pes');   // quem ouve, ouve metade
  const patas = () => noPe('sandaliaDuna') && inteiro('pes');      // na duna, correr conta como andar
  function tranco() {   // um golpe forte ou uma queda pode quebrar o vidro da tinta
    if (conta(bolsa(), 'tintaAzul') && R() < 0.3) { tira(bolsa(), 'tintaAzul', 1); som.quebra(); aviso('Um vidro estala na mochila. Azul por todo lado.', 3); }
  }

  // ================= gestos: um tempo agachado (ou parado), e no fim acontece =================
  function faz(dur, fim, { cada = 0.5, tique = null, gesto = null } = {}) {
    if (eu.estado !== 'livre' || eu.caido || G.evento) { som.nao(); return false; }
    C.fechaPainel(); eu.estado = 'faz'; eu.vx = eu.vy = 0; eu.alvoMouse = null; eu.bloqueando = false; eu.acao = { t: 0, dur, fim, prox: gesto === 'cava' ? 0.45 : 0.3, cada: gesto === 'cava' ? 1.05 : cada, tique, gesto }; return true;
  }
  function passoGesto(dt, A, mx, my) {
    const a = eu.acao; a.t += dt;
    if (eu.estado === 'olha') return passoLuneta(dt, A, mx, my);
    if (a.t >= a.prox) { a.prox += a.cada; a.bateu = a.t; a.jogou = false; if (a.tique) a.tique(); }
    if (a.t >= a.dur) { eu.estado = 'livre'; eu.acao = null; a.fim(); }
  }
  // ---- a luneta: parado, a vista anda sozinha até bem longe e o mapa aprende
  function passoLuneta(dt, A, mx, my) {
    const L = olho; if (!L) { eu.estado = 'livre'; eu.acao = null; return; }
    if (eu.acao.t > 0.3 && (A.usar() || A.golpe() || A.rola() || A.agacha())) return guardaLuneta();
    const lim = C.escuro() ? 700 : 1400; L.dx += mx * 720 * dt; L.dy += my * 620 * dt; const d = Math.hypot(L.dx, L.dy); if (d > lim) { L.dx *= lim / d; L.dy *= lim / d; }
    if (d > 60) { eu.ang = C.angDe(L.dx, L.dy); eu.dir = C.dirDe(eu.ang); }
    if ((L.t -= dt) < 0) { L.t = 0.25; const x = eu.x + L.dx, y = eu.y + L.dy; if (reg(x, y) !== 'dunas') C.descobre(x, y, C.escuro() ? 260 : 430); }
  }
  function guardaLuneta() { olho = null; eu.estado = 'livre'; eu.acao = null; som.menu(); }
  function foco() { if (!olho) return null; if (eu.estado !== 'olha') { olho = null; return null; } return { x: eu.x + olho.dx, y: eu.y + olho.dy - 40 }; }

  // ---- a gazua: abre sem barulho, e às vezes fica dentro do cadeado
  const gazua = () => conta(bolsa(), 'gazuas') > 0;
  function gastaGazua(chance = 0.3) { if (R() < chance) { tira(bolsa(), 'gazuas', 1); aviso('A gazua parte e fica no cadeado.', 2); } }
  function abreQuieto(c, dur, fim, dificil = 0.62) {   // tenta até abrir ou quebrar
    C.quieto(c, dur, () => { C.treina('furtivo', 0.2); if (R() < dificil + C.tk('furtivo') * 0.012) { som.achou(); gastaGazua(0.2); fim(); } else { som.nao(); if (R() < 0.35) { tira(bolsa(), 'gazuas', 1); aviso('A gazua quebra dentro do cadeado.', 2.2); } else aviso('Quase. O pino escorrega de volta.', 2); } });
  }

  // ---- a pá: o que é dos outros e o que é seu
  const mole = () => { if (eu.sub) return false; const r = reg(eu.x, eu.y); return C.chaoEm(eu.x, eu.y, false).tipo !== 'pedra' && r !== 'canions' && !C.barra(eu.x, eu.y); };
  const cavando = () => { som.cata(); C.barulho(eu.x, eu.y, 380); C.poeira(eu.x + Math.sin(eu.ang) * 30, eu.y + 8, 5); eu.fol = Math.max(0.05, eu.fol - 0.07); eu.folPausa = 0.4; };
  const covaPerto = () => Z().covas.find(c => Math.hypot(c.x - eu.x, (c.y - eu.y) * 1.6) < 95);
  const arvorePerto = () => reg(eu.x, eu.y) === 'verde' && C.coisas.some(c => (c.nome === 'arvore2' || c.nome === 'arvore') && Math.hypot(c.x - eu.x, (c.y - eu.y) * 1.4) < 230);
  function cava() {
    const c = covaPerto();
    if (c) return faz(2, () => { C.abreGrade('Buraco na areia', c.g, () => { if (!c.g.l.length) Z().covas.splice(Z().covas.indexOf(c), 1); }); }, { tique: cavando, gesto: 'cava' });
    if (arvorePerto()) return faz(3, arranca, { tique: cavando, gesto: 'cava' });
    if (Z().covas.length >= 12) { som.nao(); return aviso('Você já não lembra de todos os buracos que cavou. Melhor esvaziar um antes.', 3); }
    faz(2.6, () => { const n = { x: Math.round(eu.x + Math.sin(eu.ang) * 34), y: Math.round(eu.y + 10), g: novaGrade(4, 4), dia: G.dia }; Z().covas.push(n);
      C.abreGrade('Buraco na areia', n.g, () => { const D = Z().covas, i = D.indexOf(n); if (!n.g.l.length) { if (i >= 0) D.splice(i, 1); } else aviso('Você alisa a terra por cima. Só você sabe.', 2.5); }); }, { tique: cavando, gesto: 'cava' });
  }
  function arranca() {
    if (Z().muda[0] !== G.dia) Z().muda = [G.dia, 0];
    if (Z().muda[1] >= 2) { som.nao(); return aviso('As que sobraram são miúdas demais. Não vingam.', 2.6); }
    Z().muda[1]++; if (guarda(bolsa(), 'muda', 1)) C.largaChao('muda', 1, novoItem('muda')); som.achou(); C.confiaFolha(-0.06); aviso('A raiz solta com um torrão. No alto, uma folha se mexe sem vento.', 3.2);
  }
  // ---- plantar na base
  function planta(e) {
    const b = G.base && G.base.b; if (ehSeca(e.it)) { som.nao(); return aviso('Está seca até a raiz.', 2); }
    if (!b || eu.sub || Math.hypot(b.x - eu.x, b.y - eu.y) > 800) { som.nao(); return aviso('Ela quer chão que tenha dono. Perto da sua estaca, vinga.', 3); }
    if (Z().plantas.length >= 8 || Z().plantas.some(p => Math.hypot(p.x - eu.x, p.y - eu.y) < 150) || C.barra(eu.x, eu.y)) { som.nao(); return aviso('Aqui não tem espaço para a raiz.', 2); }
    if (!(eu.corpo.agua > 0)) { som.nao(); return aviso('Falta água para a primeira rega.', 2); }
    faz(2.4, () => { const i = bolsa().l.indexOf(e); if (i < 0) return; bolsa().l.splice(i, 1); eu.corpo.agua--; Z().plantas.push({ x: Math.round(eu.x), y: Math.round(eu.y + 16), dia: G.dia }); som.achou(); aviso('Três folhas no meio do nada. Daqui a uns dias, sombra.', 3); }, { tique: () => som.cata(), gesto: 'terra' });
  }
  const idade = p => G.dia - p.dia, sombra = () => !eu.sub && Z().plantas.some(p => idade(p) >= 5 && Math.hypot(p.x - eu.x, (p.y - eu.y) * 1.3) < 120);

  // ---- a corda com gancho
  const comPeso = () => veste(eu.corpo, 'mochila') === 'armacao' || pesoTotal(eu.corpo) > cargaMax(eu.corpo) * 0.67;
  function sobe(f, vai) {
    if (comPeso()) { som.nao(); return aviso('A corda estica e range. Com esse peso nas costas, não.', 2.6); }
    faz(2.8, () => { som.cata(); vai(); }, { cada: 0.8, tique: () => som.em(f.x).bloqueio(0.15) });
  }
  function escala(c) {
    if (c.falha) { const f = c.falha, dentro = eu.y < f.y; return sobe(f, () => { C.leva(f.x, f.y + (dentro ? f.fora : f.dentro), true); C.barulho(eu.x, eu.y, 180); if (!dentro) aviso('Do outro lado. A corda fica enrolada no seu ombro.', 2.5); }); }
    sobe(BEIRA, () => {
      if (Z().beira) return aviso('Lá de cima dá para ver a poeira das estradas. Do ninho de panos, só a marca.', 3.2);
      Z().beira = 1; eu.corpo.cunhas += 34; for (const [id, q] of [['couroBom', 2], ['flecha', 6]]) if (guarda(bolsa(), id, q)) C.largaChao(id, q); som.achou();
      C.descobre(BEIRA.x, BEIRA.y, 1500); aviso('Um ninho de panos, um cantil furado e uma bolsa. Alguém subiu até aqui e não desceu.', 4.5);
    });
  }

  // ---- as algemas: o procurado anda na sua frente
  function algema(b, calado) {
    algoz = b; fuga = 0; Object.assign(b, { algemado: true, caido: false, oculto: false, vida: Math.max(0.25, b.vida || 0), sangra: 0, estado: 'livre', acao: null, ia: 'algemado', viu: 0, bloqueando: false, acorda: 0, revistado: true });
    if (!calado) { C.fato('algema'); tira(bolsa(), 'algemas', 1); som.aparo(); balao(b, 'Tá, tá. Eu ando.', 2.2, 0); aviso('O ' + b.nome + ' levanta com as mãos presas. Fique por perto.', 3); }
  }
  // o rival rendido (rivais.js): com algemas ou com trapos, que não voltam
  function prende(b, comAlgema, deNovo) { b.comTrapo = !comAlgema; algema(b, true); if (comAlgema && !deNovo && conta(bolsa(), 'algemas')) tira(bolsa(), 'algemas', 1); som.aparo(); }
  const devolveAlgema = b => { if (b.comTrapo) { b.comTrapo = false; return; } if (guarda(bolsa(), 'algemas', 1)) C.largaChao('algemas', 1); };
  function andaPreso(b, dt) {
    const d = dist(b, eu), a = eu.vx || eu.vy ? Math.atan2(eu.vx, eu.vy) : eu.ang, alvo = { x: eu.x + Math.sin(a) * 105, y: eu.y + Math.cos(a) * 65 };
    b.vida = Math.max(b.vida, 0.05);
    if (fuga >= 0 && (d > 620 || b.sub !== undefined && !!b.sub !== !!eu.sub)) fuga += dt; else if (fuga > 0) fuga = Math.max(0, fuga - dt);
    if (fuga > 5) { solta(b, true); aviso('Longe da sua vista, o ' + b.nome + ' some com algema e tudo.', 3.5); return; }
    const dx = alvo.x - b.x, dy = alvo.y - b.y, dd = Math.hypot(dx, dy), v = Math.min(92, dd * 1.6);
    if (dd < 26) C.anda(b, 0, 0, dt); else C.anda(b, dx / dd * v, dy / dd * v * 0.78, dt); C.move(b, dt);
    if ((tNervo -= dt) < 0) { tNervo = entre(16, 30); if (C.naTela(b)) balao(b, ['Aperta, isso.', 'Quanto pagam? Eu pago mais.', 'Tô andando, não tá vendo?', 'Você dorme alguma hora, né?'][R() * 4 | 0], 2.4, 0); }
  }
  function solta(b, fugiu) { b.algemado = false; if (algoz === b) algoz = null; Z().alg = null; if (fugiu) { Object.assign(b, { ia: 'ronda', vida: 0.6, revistado: false }); b.x = b.casa.x; b.y = b.casa.y; } }

  // ================= usar da mochila =================
  const passoCha = () => { const c = Z().cha; if (!c) return; if (agora() - (c.u || agora()) > 200) { Z().cha = null; return; } c.u = agora();   // dormiu: a dívida está paga
    if (agora() < c.ate) { eu.need.sono = Math.min(eu.need.sono, 0.05); return; } Z().cha = null; eu.need.sono = Math.min(0.97, (c.tinha + 0.45) * 1.25); aviso('O chá vai embora de uma vez. O sono volta, e trouxe mais.', 3.2); };
  function usaItem(e, gasta) {
    const id = e.it.id, nao = (t, d = 2.4) => { som.nao(); aviso(t, d); return true; }, maq = C.maquina();
    if (id === 'luneta') {
      if (eu.sub) return nao('Aqui dentro não existe longe.'); if (eu.estado !== 'livre' || eu.caido) return nao('Agora não.', 1.5);
      C.fechaPainel(); eu.estado = 'olha'; eu.vx = eu.vy = 0; eu.agachado = false; eu.acao = { t: 0 }; olho = { dx: Math.sin(eu.ang) * 300, dy: Math.cos(eu.ang) * 200, t: 0 }; som.menu(); aviso('Ande para mover a vista. ' + C.rotulo('usar') + ' guarda a luneta.', 3); return true;
    }
    if (id === 'agulhaLinha') {
      if (maq) return nao('Linha não segura chapa. Isso é serviço de rebite.');
      const g = Object.keys(G.dest.grave); if (!g.length) return nao('Nenhum corte que precise de ponto.');
      const p = g.sort((a, b) => eu.ferida[b] - eu.ferida[a])[0];
      faz(6, () => { if (!conta(bolsa(), 'agulhaLinha')) return; tira(bolsa(), 'agulhaLinha', 1); C.curaGrave(p); C.treina('cura', 0.7); eu.sangra = 0; eu.vida = Math.max(0.06, eu.vida - 0.07); som.enfaixa(); aviso('O último nó. Está fechado, e vai ficar a marca.', 3.2); }, { cada: 1.1, tique: () => { som.enfaixa(); C.pingo(); } });
      return true;
    }
    if (id === 'chaAcordar') {
      if (maq) return nao('Folha não acorda chapa.'); if (Z().cha) return nao('O outro ainda está no sangue. Dois não somam.');
      C.gesto('bebe', () => { if (!conta(bolsa(), 'chaAcordar')) return; tira(bolsa(), 'chaAcordar', 1); Z().cha = { ate: agora() + 600, tinha: eu.need.sono, u: agora() }; eu.need.sono = 0.05; G.avisou.sono = 0; aviso('Amargo de travar o queixo. Os olhos abrem.', 2.8); }) || som.nao(); return true;
    }
    if (id === 'muda') { planta(e); return true; }
    if (id === 'gazuas') return nao('Serve num cadeado, com calma e sem luz.');
    if (id === 'cordaGancho') return nao('Procure um muro com uma falha em cima, ou uma beirada.');
    if (id === 'algemas') return nao('Primeiro ele precisa estar no chão.');
    if (id === 'tintaAzul') return nao('A Dona Íris tinge uma peça com isso.');
    if (id === 'dardo') return nao('Vai na zarabatana.');
    if (id === 'pedra') return nao('Serve de munição para a funda, e para construir.');
    return false;
  }
  // a Dona Íris tinge uma peça que você está vestindo
  function tinge(quem, volta) {
    const l = ['tronco', 'pernas', 'pes'].map(s => eu.corpo.eq[s]).filter(it => it && it.id !== 'tanga' && !it.cor);
    if (!l.length) return abreFala(quem, ['Vestido em você não tem nada que pegue tinta.'], volta);
    escolhas(quem, [...l.map(it => ({ txt: nomeIt(it) + ' (quinze cunhas)', off: eu.corpo.cunhas < 15, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 15; som.moeda(); tira(bolsa(), 'tintaAzul', 1); it.cor = '#2f58a6'; C.passaHoras(1); C.mudouRoupa(); abreFala(quem, ['Olha só. Parece um pedaço de céu.', 'Vão te ver de longe. Você decide se isso é bom.'], volta); } })), { txt: 'Deixar para depois', f: volta }]);
  }

  // ================= o que aparece para usar por perto =================
  function interativos() {
    const l = [], D = Z(); if (!D) return l;
    for (const a of D.arms) if (!eu.sub && Math.abs(a.x - eu.x) < 300) l.push({ x: a.x, y: a.y, usa: 'armacaoC', alcance: 100, ref: a });
    if (algoz) l.push({ x: algoz.x, y: algoz.y, usa: 'algemado', alcance: 130, ref: algoz });
    if (conta(bolsa(), 'algemas') && !algoz && !eu.carrega) for (const b of C.bandidos) if (b.procurado && b.caido && !b.oculto && !b.carregado) l.push({ x: b.x - 6, y: b.y + 2, usa: 'algemar', alcance: 95, ref: b });
    if (eu.sub) return l;
    if (naMao('pa') && eu.agachado && mole()) l.push({ x: eu.x + Math.sin(eu.ang) * 40, y: eu.y + Math.cos(eu.ang) * 24, usa: 'cavar', alcance: 90 });
    if (conta(bolsa(), 'cordaGancho')) { for (const f of FALHAS) if (Math.abs(f.x - eu.x) < 130 && Math.abs(f.y - eu.y) < 190) l.push({ x: f.x, y: eu.y - 20, usa: 'escalar', alcance: 130, falha: f }); if (Math.hypot(BEIRA.x - eu.x, BEIRA.y - eu.y) < 220) l.push({ x: BEIRA.x, y: eu.y - 20, usa: 'escalar', alcance: 150 }); }
    return l;
  }
  function rotulo(c) {
    if (c.usa === 'armacaoC') return eu.corpo.eq.mochila ? 'Abrir a armação de carga' : 'Pôr a armação nas costas';
    if (c.usa === 'algemar') return 'Algemar o ' + c.ref.nome;
    if (c.usa === 'algemado') return C.guardaPerto() ? 'Entregar o ' + c.ref.nome + ' aos guardas' : 'Soltar o ' + c.ref.nome;
    if (c.usa === 'cavar') return covaPerto() ? 'Desenterrar' : arvorePerto() ? 'Arrancar uma muda com a raiz' : 'Cavar aqui';
    if (c.usa === 'escalar') return c.falha ? 'Jogar o gancho onde está o pano' : 'Jogar o gancho na beirada';
    if (c.usa === 'jaula' && gazua()) return 'Abrir o cadeado com a gazua';
    if (c.usa === 'furto' && gazua()) return 'Abrir o caixote com a gazua';
    return '';
  }
  function usa(c) {
    if (c.usa === 'armacaoC') pegaArmacao(c.ref);
    else if (c.usa === 'algemar') algema(c.ref);
    else if (c.usa === 'algemado') { const b = c.ref; if (C.guardaPerto()) { solta(b); C.entrega(b, C.guardaPerto()); devolveAlgema(b); } else { solta(b, true); devolveAlgema(b); balao(b, 'Sério? ...Sério!', 2, 0); aviso('Ele não espera você mudar de ideia.', 2.2); } }
    else if (c.usa === 'cavar') cava();
    else if (c.usa === 'escalar') escala(c);
    else if (c.usa === 'jaula' && gazua() && !C.jaulaDeles(c)) abreQuieto(c, 2.6, () => C.soltaJoca(c));
    else return false;
    return true;
  }

  // ================= o passo e o dia =================
  function passo(dt) {
    passoCha();
    if (algoz && (algoz.caido || algoz.oculto)) { const b = algoz; b.algemado = false; algoz = null; if (b.caido && !b.oculto && !b.comTrapo) C.largaChao('algemas', 1, null, b.x, b.y + 12); b.comTrapo = false; }
    if (olho && eu.estado !== 'olha') olho = null;
    for (const s of sono) { s.t -= dt; if (s.o.caido || s.o.oculto) s.fim = 1; else if (s.t <= 0) { if (s.n >= s.quer) dorme(s.o); else if (s.t > -14) continue; s.fim = 1; } }
    sono = sono.filter(s => !s.fim);
    for (const p of presas) { p.t -= dt; if (p.t <= 0 || p.o.caido || p.o.oculto) { p.fim = 1; p.o.amarrado = 0; C.largaChao('boleadeira', 1, p.it, p.o.x + entre(-16, 16), p.o.y + 14); } }
    presas = presas.filter(p => !p.fim);
    if (cabo) passoCabo(dt);
    // a corrente na mão: quem é das Correntes conhece aquele elo
    if ((tCorrente -= dt) < 0) { tCorrente = 0.8; if ((naMao('corrente') || veste(eu.corpo, 'arma2') === 'corrente') && !eu.caido) for (const b of C.bandidos) if (['correntes', 'patrulha', 'raspagem'].includes(b.grupo) && !b.caido && !b.oculto && b.ia !== 'luta' && !!b.sub === !!eu.sub && dist(b, eu) < 380 && !eu.furtivo) { Object.assign(b, { irritado: true, ia: 'luta', viu: 1.3, dorme: false }); balao(b, 'Essa corrente é nossa.', 2.2, 0); } }
    // o calçado macio gasta de andar
    const pe = eu.corpo.eq.pes; if (pe && ITENS[pe.id].gasta && !eu.caido) { if (andou) { const d = Math.hypot(eu.x - andou.x, eu.y - andou.y); if (d < 40) pe.gasto = Math.min(1, (pe.gasto || 0) + d * 0.0000025 * (pe.id === 'sandaliaDuna' && !areia() ? 2 : 1)); } andou = { x: eu.x, y: eu.y }; } else andou = null;
  }
  function dorme(o) {
    o.apagado = G.t + 100; o.estado = 'livre'; o.acao = null; o.bloqueando = false; o.ia = o.fera ? 'volta' : 'ronda'; o.dorme = !o.fera; o.viu = 0; o.vx = o.vy = 0; if (eu.trava === o) eu.trava = null;
    if (o.inimigo && !o.fera) o.revistado = o.roubadoDia === G.dia; if (C.naTela(o)) { som.em(o.x).passo(false, 'areia', 0.4); C.poeira(o.x, o.y, 8); }
  }
  function passoCabo(dt) {
    const c = cabo, o = c.o; c.t += dt; const dx = eu.x - o.x, dy = eu.y - o.y, d = Math.hypot(dx, dy) || 1;
    if (o.caido || o.oculto || d < 78 || c.t > 1.2 || eu.estado !== 'solta') { cabo = null; if (eu.estado === 'solta') { eu.estado = 'livre'; eu.acao = null; } return; }
    if (c.grande) { eu.vx = -dx / d * 380; eu.vy = -dy / d * 300; } else { o.estado = 'dano'; o.acao = { t: 0, dur: 0.3 }; o.vx = dx / d * 420; o.vy = dy / d * 330; }
  }
  function dia() {
    const D = Z(), c = eu.corpo; let murchou = false;
    for (const e of c.grade.l) if (e.it.id === 'muda' && !ehSeca(e.it)) { if (c.agua > 0) { c.agua--; e.it.sede = 0; } else { e.it.sede = (e.it.sede || 0) + 1; murchou = true; } }
    if (murchou) setTimeout(() => aviso('A muda pende para o lado. Ela não bebeu hoje.', 3), 2500);
    if (veste(c, 'tronco') === 'casacoMuda' && eu.raca !== 'escamado' && G.fendas.conf < 0.6) C.confiaFendas(-0.03);
    if (D.covas.length > 12) D.covas.length = 12;
  }
  function vento() {   // nas Dunas, o vento desenterra
    const D = Z(); for (const c of D.covas.slice()) if (reg(c.x, c.y) === 'dunas' && dist(c, eu) > 900 && R() < 0.3) { D.covas.splice(D.covas.indexOf(c), 1); for (const e of c.g.l) C.largaChao(e.it.id, e.it.q, e.it, c.x + entre(-40, 40), c.y + entre(-16, 16)); }
  }

  // ================= desenho =================
  const px = {};
  function marca(id) { return px[id] || (px[id] = {
    monte: () => monteDeTerra(C.pixArte, false),
    pano: () => trapoNoMuro(30, ['#2c3a46', '#3e5264', '#527084', '#6c8a9c'], '#8a6a44'),
    panoClaro: () => trapoNoMuro(18, ['#6a6258', '#8a8072', '#a89c88', '#c2b69e'], '#7a5a4a'),
    trapo: () => C.pixArte(9, 10, 3, r => { r(1, 0, 6, 2, '#8a5a3c'); r(2, 2, 4, 5, '#a86e48'); r(3, 7, 2, 3, '#7a4c30'); }),
  }[id]()); }
  // um cobertor velho jogado por cima do muro: alguém já passou por ali
  function trapoNoMuro(w, cor, remendo) {
    return C.pixArte(w, 46, 1, r => { for (let x = 0; x < w; x++) { const dobra = Math.sin(x * 0.75) + Math.sin(x * 0.31 + 1) * 0.8, k = dobra > 0.9 ? 3 : dobra > 0 ? 2 : dobra > -0.9 ? 1 : 0, fim = 34 + Math.round(Math.sin(x * 1.7) * 3 + Math.sin(x * 0.5) * 5), topo = x < 2 || x > w - 3 ? 2 : 0;
      r(x, topo, 1, fim - topo, x === 0 || x === w - 1 ? '#2c2018' : cor[k]); r(x, topo, 1, 1, '#2c2018'); r(x, topo + 1, 1, 3, cor[Math.min(3, k + 1)]); r(x, fim, 1, 1, '#2c2018'); if (x % 4 === 1) r(x, fim, 1, 3, cor[0]); }
      r(w * 0.55 | 0, 15, 6, 7, remendo); r(w * 0.55 | 0, 15, 6, 1, '#2c2018'); r(3, 27, w - 6, 1, 'rgba(20,12,8,.25)'); });
  }
  // o que entra na fila de desenho (fica atrás ou na frente das pessoas)
  function lista(visivel) {
    if (eu.sub || !Z()) return []; const l = [];
    for (const a of Z().arms) if (visivel(a)) l.push({ uti: 'arm', x: a.x, y: a.y });
    for (const c of Z().covas) if (visivel(c)) l.push({ uti: 'cova', x: c.x, y: c.y - 30 });
    for (const p of Z().plantas) if (visivel(p)) l.push({ uti: 'planta', x: p.x, y: p.y, p });
    for (const f of FALHAS) if (visivel(f)) l.push({ uti: 'falha', x: f.x, y: f.y + 1, f });
    if (visivel(BEIRA) && !Z().beira) l.push({ uti: 'beira', x: BEIRA.x, y: BEIRA.y + 60 });
    return l;
  }
  function peca(g, c) {
    const X = Math.round(c.x), Y = Math.round(c.y);
    if (c.uti === 'arm') { const i = ICONE.armacao; if (i) { C.sombra(X, Y, 34, 9); g.drawImage(i, X - 30, Y - 76, 60, 80); } }
    else if (c.uti === 'cova') { const i = marca('monte'); g.drawImage(i, X - i.width / 2, Y + 30 - i.height / 2); }
    else if (c.uti === 'falha') { const i = marca(c.f.claro ? 'panoClaro' : 'pano'); g.drawImage(i, X - i.width / 2, Y - c.f.alto); }
    else if (c.uti === 'beira') { const i = marca('trapo'); g.drawImage(i, X - i.width / 2, Y - 190); }
    else if (c.uti === 'planta') { const k = idade(c.p), im = C.IMG.arvore2, q = C.pecas.arvore2;
      if (k < 1 || !im || !q) { const i = ICONE.muda; if (i) { C.sombra(X, Y, 12, 4); g.drawImage(i, X - 12, Y - 46, 24, 48); } }
      else { const s = Math.min(1, 0.3 + k * 0.14); C.sombra(X, Y, 60 * s, 16 * s); g.drawImage(im, X - q.pe[0] * s, Y - q.pe[1] * s, im.width * s, im.height * s); } }
  }
  function linhaDaCorda(g, x0, y0, x1, y1) { g.strokeStyle = '#2a1c10'; g.lineWidth = 3; const m = 14; g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + m, x1, y1); g.stroke(); g.strokeStyle = '#c0a070'; g.lineWidth = 1; g.stroke(); }
  function desenha(g) {
    for (const f of G.flechas) if (f.tiro) {
      const x = Math.round(f.x), y = Math.round(f.y), k = 1 - f.vida / f.dur, d8 = C.dirDe(f.ang);
      if (f.tiro === 'pedra') { const yy = y - 96 + Math.round(k * k * 80); g.fillStyle = '#1c130b'; g.fillRect(x - 3, yy - 3, 7, 7); g.fillStyle = '#a89a88'; g.fillRect(x - 2, yy - 2, 5, 5); g.fillStyle = '#d8ccb8'; g.fillRect(x - 2, yy - 2, 3, 2); }
      else if (f.tiro === 'dardo') { const d = Math.hypot(f.vx, f.vy) || 1, ux = f.vx / d, uy = f.vy / d; g.strokeStyle = '#2a3a1c'; g.lineWidth = 2; g.beginPath(); g.moveTo(x - ux * 9, y - 112 - uy * 9); g.lineTo(x, y - 112); g.stroke(); g.fillStyle = '#efe6d0'; g.fillRect(x - Math.round(ux * 10) - 1, y - 113 - Math.round(uy * 10), 3, 3); }
      else if (f.tiro === 'boleadeira') { if (C.folha('extras2')) C.poePeca(g, 'extras2', 'voa_boleadeira', (d8 + Math.floor((G.t - f.t0) * 16)) % 8, x, y); }
      else if (f.tiro === 'arpao') { linhaDaCorda(g, eu.x, eu.y - 96, x, y - 62); if (C.folha('extras2')) C.poePeca(g, 'extras2', 'voa_arpao', d8, x, y); }
    }
    if (cabo) linhaDaCorda(g, eu.x, eu.y - 96, cabo.o.x, cabo.o.y - 80);
    if (algoz && dist(algoz, eu) < 170) linhaDaCorda(g, eu.x, eu.y - 84, algoz.x, algoz.y - 78);
    if (presas.length && C.folha('extras2')) for (const p of presas) if (C.naTela(p.o)) C.poePeca(g, 'extras2', 'presa_boleadeira', p.o.fera ? 0 : p.o.dir, Math.round(p.o.x), Math.round(p.o.y));
  }
  // o aro escuro da luneta, por cima de tudo
  function aro(g, w, h) {
    if (!olho) return; const r = Math.min(w, h) * 0.47, x = w / 2, y = h / 2;
    g.save(); g.fillStyle = '#080503'; g.beginPath(); g.rect(0, 0, w, h); g.arc(x, y, r, 0, 6.2832, true); g.fill(); g.strokeStyle = 'rgba(190,140,60,.55)'; g.lineWidth = 3; g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.stroke();
    g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = 14; g.beginPath(); g.arc(x, y, r - 7, 0, 6.2832); g.stroke(); g.restore();
  }
  // os testes armam e soltam sem segurar botão
  const testeArma = o => C.comecaArco(o), testeSolta = o => C.soltaFlecha(o);
  return { testeArma, testeSolta, comeca, dados, soltos, podeAtirar, gestoTiro, atira, acertou, caiuTiro, voando, fora, acorda, saque, golpeou, desarma, naoCorre, largaArmacao, pega, passada, mudo, pisaLeve, patas, tranco, faz, passoGesto, foco, olhando: () => !!olho,
    prende, gazua, gastaGazua, abreQuieto, usaItem, tinge, interativos, rotulo, usa, passo, dia, vento, sombra, lista, peca, desenha, aro, algemado: () => algoz, dorme, FALHAS, BEIRA, presas: () => presas, cabo: () => cabo };
}
