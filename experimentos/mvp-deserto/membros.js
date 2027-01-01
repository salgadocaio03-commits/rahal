// Rahal, mini jogo: perder um braço ou uma perna, e o que se põe no lugar (01/01/2027, pedido do Caio; docs/design/2027-01-01-perder-membro.md).
// Nunca do nada: a ferida grave, depois o membro por um fio (dois dias para salvar), e só então a perda. Você acorda onde caiu. Sem dinheiro
// sempre há saída: arrastar-se, ser carregado, a muleta feita ali mesmo, a peça de pau, o trabalho sentado e o fiado.
// O estado de cada um (você, o Sarko e o Joca) fica em G.memb e vai para o save. O desenho é de heroi.js (arte/heroi/membro).
import { ITENS, conta, tira, tem, guardaIt, guarda } from './itens.js?v=89';
import { OFICIO_M, FALA_M, GENTE_M } from './mecanicos.js?v=89';

const PARTES = ['braco', 'perna'], DA_FERIDA = { braco: 'braco', perna: 'pernas' }, LADO_F = { braco: 'ladoB', perna: 'lado' };
const PRAZO = 2;            // dias do mundo para salvar o que está por um fio
const CEDO = 3;             // antes disso ninguém perde nada
export const NIVEL = ['coto', 'pau', 'sucata', 'oficina', 'arca'];
export const PRECO_M = { pau: 25, sucata: 180, oficina: 650, arca: 1800 };
const DIAS_OLEO = { sucata: 4, oficina: 9, arca: 30 };   // de quanto em quanto pede óleo
export const NOME_P = {
  braco: { coto: 'sem o braço', pau: 'braço de gancho', sucata: 'braço de sucata', oficina: 'braço de oficina', arca: 'braço da Arca' },
  perna: { coto: 'sem a perna', pau: 'perna de pau', sucata: 'perna de sucata', oficina: 'perna de oficina', arca: 'perna da Arca' } };
const DESC_P = {
  braco: { pau: 'Um gancho num copo de couro. Segura arma leve e escudo; arco, não.', sucata: 'Cano, lata e mola de carro. Faz tudo o que o outro fazia. Pede óleo toda semana.', oficina: 'Aço e latão. Bate mais forte, segura melhor e carrega mais.', arca: 'Branco, com uma luz por dentro. O melhor braço que existe, de carne ou não.' },
  perna: { pau: 'Um toco torneado. Anda bem; correr a fundo, não.', sucata: 'Mola e chapa. Corre como a de antes e range a cada passo. Pede óleo.', oficina: 'Mola dura, junta macia. Corre mais e cansa menos.', arca: 'Não faz barulho nenhum. O rolamento vai mais longe.' } };
const novo = () => ({ braco: null, perna: null, fio: null, muleta: 0, jeito: 0, gr: {} });

export function criaMembros(C) {
  const { G, eu, nossos, R, dist, som, aviso, balao, clamp, FER } = C;
  const quem = o => (o === eu ? 'eu' : o.nosso), gente = () => [eu, ...nossos];
  const M = o => (o === eu || o.nosso ? (G.memb || (G.memb = {}))[quem(o)] || (G.memb[quem(o)] = novo()) : o.membros || null);   // gente do mundo traz a sua peça na ficha
  const agora = () => G.dia + G.min / 1440, maq = o => C.maquina(o), q = (l, a, b) => (l === 'd' ? a : b);
  const nomeDe = (o, p, l) => (p === 'braco' ? 'braço ' + q(l, 'direito', 'esquerdo') : 'perna ' + q(l, 'direita', 'esquerda'));
  const sujeito = o => (o === eu ? 'Você' : 'O ' + o.nome);

  // ---------- perguntas que o resto do jogo faz ----------
  const nivel = (o, p) => { const m = M(o); return m && m[p] ? m[p].p : null; };
  const seca = (o, p) => { const m = M(o), x = m && m[p]; return !!x && !!DIAS_OLEO[x.p] && (x.uso || 0) >= 1; };   // sem óleo, a peça emperra
  const boa = (o, p) => { const n = nivel(o, p); return n && seca(o, p) ? 'pau' : n; };                          // emperrada vale uma de pau
  const semBraco = o => nivel(o, 'braco') === 'coto', semPerna = o => nivel(o, 'perna') === 'coto';
  const arrasta = o => semPerna(o) && !M(o).muleta && !o.levado;
  const deMuleta = o => semPerna(o) && !!M(o).muleta;
  const semMaos = o => semBraco(o) && deMuleta(o);   // a mão que sobrou está na muleta: é com ela que se bate
  const falta = o => PARTES.some(p => nivel(o, p) === 'coto');

  // o que o corpo não deixa usar (texto do motivo, ou '')
  function naoUsa(o, it) {
    const d = it && ITENS[it.id], b = nivel(o, 'braco'); if (!d || !b) return '';
    if (b !== 'coto' && boa(o, 'braco') !== 'pau') return '';
    const umaSo = ['cintoFacas', 'boleadeira'].includes(it.id);
    if (d.tipo === 'arma' && (d.classe === 'arco' && !umaSo || d.maos === 2)) return b === 'coto' ? 'Isso pede duas mãos.' : b === 'pau' ? 'O gancho não segura a corda nem o cabo. Isso pede duas mãos.' : 'O braço emperrou. Com óleo ele volta a segurar isso.';
    if (d.tipo === 'escudo' && b === 'coto') return 'Não há braço para o escudo.';
    return '';
  }
  function larga(o) {   // o que não serve mais sai da mão: vai para a mochila, ou para o chão
    const c = o.corpo; let fora = null;
    for (const s of ['arma1', 'arma2']) { const it = c.eq[s]; if (it && naoUsa(o, it)) { c.eq[s] = null; fora = it; if (guardaIt(c.grade, it) > 0) C.largaChao(it.id, 1, it, o.x + 20, o.y + 16); } }
    if (!c.eq.arma1 && c.eq.arma2 && ITENS[c.eq.arma2.id].tipo === 'arma') { c.eq.arma1 = c.eq.arma2; c.eq.arma2 = null; }
    return fora;
  }
  // a arma na mão dele, com o que o corpo aguenta: do chão só corte curto; de muleta e um braço só, é a muleta que bate
  const CURTA = a => a.alc <= 76 && a.classe !== 'arco' && !a.ferramenta, MULETADA = { nome: 'Muleta', classe: 'clava', dano: 0.1, vel: 0.8, alc: 88, arco: 0.35, fol: 0.12, eq: 0.2, semBloqueio: true };
  function arma(o, a) {
    if (!(o === eu || o.nosso) || !G.memb || !G.memb[quem(o)]) return a; const m = G.memb[quem(o)]; if (!m.braco && !m.perna) return a;
    if (semMaos(o)) return MULETADA;
    if (arrasta(o) && !CURTA(a)) return { ...a, id: undefined, nome: 'Mãos', classe: 'lamina', tiro: null, maos: 0, gesto: null, dano: 0.06, vel: 1.1, alc: 62, arco: 0.4, fol: 0.07, eq: 0.06, ef: null, arma: 0 };
    return a;
  }
  const jeito = o => { const m = M(o), x = m && m.braco; return !x || x.l !== 'd' ? 1 : 0.72 + 0.28 * Math.min(1, m.jeito || 0); };   // era a mão da arma: a outra aprende em uns dias
  const dano = o => { const m = M(o); if (!m || !m.braco && !m.perna) return 1; const b = boa(o, 'braco'); return (b === 'oficina' ? 1.15 : b === 'arca' ? 1.25 : b ? jeito(o) * (b === 'coto' ? 0.95 : 1) : 1) * (arrasta(o) ? 0.85 : 1); };
  const guardaMul = o => { const b = M(o) && boa(o, 'braco'); return b === 'coto' ? 1.45 : b === 'pau' ? 1.2 : b === 'oficina' ? 0.85 : b === 'arca' ? 0.72 : 1; };   // quanto custa segurar um golpe
  const ritmo = (o, tipo) => (M(o) && semBraco(o) ? (tipo === 'forte' ? 1.25 : 1.06) : 1);
  const kg = o => { const b = M(o) && boa(o, 'braco'); return b === 'coto' ? -6 : b === 'oficina' ? 6 : b === 'arca' ? 22 : 0; };
  const passo = o => { const m = M(o); if (!m || !m.perna || o.levado) return 1; if (deMuleta(o)) return m.muleta === 2 ? 0.62 : 0.72; const p = boa(o, 'perna'); return p === 'coto' ? 0.32 : p === 'pau' ? 0.9 : p === 'sucata' ? 1 : 1.07; };
  const corre = o => !semPerna(o), teto = o => (M(o) && boa(o, 'perna') === 'pau' ? 158 : 1e9), folego = o => { const p = M(o) && boa(o, 'perna'); return p === 'oficina' || p === 'arca' ? 0.8 : p === 'pau' ? 1.2 : 1; };
  const rola = o => { const p = M(o) && boa(o, 'perna'); return !p ? 1 : p === 'coto' ? (deMuleta(o) ? 0.6 : 0) : p === 'pau' ? 0.72 : p === 'arca' ? 1.22 : 1; };
  const range = o => { const p = nivel(o, 'perna'); return p === 'sucata' ? 1.35 : p === 'arca' ? 0.6 : 1; };   // de quão longe ouvem o seu passo
  const metal = o => { const m = M(o); return m ? PARTES.reduce((s, p) => s + (m[p] ? { sucata: 3, oficina: 3.5, arca: 0.6 }[m[p].p] || 0 : 0), 0) : 0; };   // para o ímã da Vila Queimada
  const feia = () => PARTES.some(p => ['pau', 'sucata'].includes(nivel(eu, p)));   // na Arca reparam
  const calor = () => (metal(eu) >= 3 ? 1.12 : 1);   // chapa no sol do Vazio

  // ---------- perder ----------
  // um tombo: o que já estava grave fica por um fio; nos três casos que se vê chegar, vai embora ali mesmo. Devolve o texto do que houve
  // graveAntes: as partes que já estavam graves antes deste tombo
  function queda(o, por, graveAntes) {
    if (!C.ligado() || G.dia <= CEDO && !G.membCedo || !(o === eu || o.nosso)) return '';
    const m = M(o), f = FER.F(o), cand = PARTES.filter(p => graveAntes[DA_FERIDA[p]] && (f[DA_FERIDA[p]] || 0) >= 0.5 && !m[p]).sort((a, b) => f[DA_FERIDA[b]] - f[DA_FERIDA[a]]);
    for (const p of PARTES) if (m[p] && DIAS_OLEO[m[p].p] && (f[DA_FERIDA[p]] || 0) >= 0.55) m[p].uso = Math.max(m[p].uso || 0, 1);   // a peça apanhou no lugar da carne: emperra
    if (!cand.length) return '';
    const bicho = por && por.fera && C.bichoGrande(por), chefe = por && por.chefe, naHora = maq(o) || chefe || por && por.serra;
    const p = bicho && cand.includes('perna') ? 'perna' : cand[0];
    if (naHora || bicho && p === 'perna') return ' ' + perde(o, p, bicho ? 'bicho' : chefe ? 'chefe' : por && por.serra ? 'serra' : 'fio');
    if (m.fio) return '';
    m.fio = { p, ate: agora() + PRAZO, tala: 0 }; f[DA_FERIDA[p]] = Math.max(f[DA_FERIDA[p]], 0.7);
    return (o === eu ? ' ' + FALA_M.fio[p][R() * FALA_M.fio[p].length | 0] : '') + (o === eu ? ' Tem uns dois dias para alguém que entende olhar isso: benzedeira, clínica, ou uma agulha boa.' : '');
  }
  function perde(o, p, por) {
    const m = M(o), f = FER.F(o), l = f[LADO_F[p]] || (R() < 0.5 ? 'e' : 'd');
    m[p] = { l, p: 'coto', dia: G.dia, uso: 0 }; if (m.fio && m.fio.p === p) m.fio = null; if (p === 'braco') m.jeito = 0;
    f[DA_FERIDA[p]] = 0; if (o.tala && FER.naTala(o) === DA_FERIDA[p]) o.tala = false; delete m.gr[DA_FERIDA[p]]; if (o === eu) C.curaGrave(DA_FERIDA[p]);
    o.sangra = 0; o.agachado = false; o.bloqueando = false; const caiu = larga(o); if (p === 'perna') { m.muleta = 0; material(o); }
    if (o === eu) { C.lembra(maq(o) ? 'Perdi ' + (p === 'braco' ? 'um braço' : 'uma perna') + '. Era só ferro, eu fico dizendo.' : 'Perdi ' + (p === 'braco' ? 'o ' : 'a ') + nomeDe(o, p, l) + '. Acordei no mesmo lugar, com menos.'); setTimeout(() => comenta(p), 9000); }
    const N = (p === 'braco' ? 'o ' : 'a ') + nomeDe(o, p, l);
    if (o !== eu) { balao(o, FALA_M.deles[o.nosso][p], 4, 1); return 'O ' + o.nome + ' perdeu ' + N + '.'; }
    return (maq(o) ? 'Você perdeu ' + N + ': o encaixe partiu. ' : por === 'bicho' ? 'O bicho levou ' + N + '. ' : por === 'chefe' ? 'O último golpe levou ' + N + '. ' : por === 'serra' ? 'A serra levou ' + N + '. ' : 'Não deu para salvar ' + N + '. ')
      + (p === 'perna' ? 'Dá para se arrastar. Com dois galhos e um trapo se faz uma muleta: ' + C.botaoConstruir() + '.' : 'Com uma mão só dá para segurar faca, espada, porrete.' + (caiu ? ' O que pedia duas ficou na mochila.' : ''));
  }
  // onde cair sem perna tem de haver de que fazer uma muleta: se não há galho por perto, a areia mostra uma ossada
  function material(o) {
    if (o !== eu || C.galhoPerto(620)) return;
    if (conta(eu.corpo.grade, 'lenha') >= 2 || conta(eu.corpo.grade, 'ossoLongo') || tem(eu.corpo, 'lanca')) return;
    const a = R() * 6.283; for (let k = 0; k < 16; k++) { const d = 150 + k * 16, x = eu.x + Math.cos(a + k * 0.8) * d, y = eu.y + Math.sin(a + k * 0.8) * d * 0.7; if (!eu.sub && C.barra(x, y)) continue; C.largaChao('ossoLongo', 1, null, x, y); return; }
    C.largaChao('ossoLongo', 1, null, eu.x + 40, eu.y + 30);
  }
  function comenta(p) { const j = nossos.find(o => C.segue(o) && dist(o, eu) < 700); if (j && !eu.caido && !G.evento) balao(j, FALA_M.vendo[j.nosso][p], 4, 0); }
  // salvou: quem entende cuidou, ou a tala segurou
  function salva(o) { const m = M(o), p = m.fio.p; m.fio = null; if (o === eu) aviso((p === 'braco' ? 'O braço fica.' : 'A perna fica.') + ' Foi por pouco.', 4); else balao(o, 'Ainda é ' + (p === 'braco' ? 'meu braço' : 'minha perna') + '. Obrigado.', 3, 0.5); }
  function dormiu(o) {   // descansou com a tala no lugar: metade das vezes segura (uma tentativa só)
    const m = M(o); if (!m.fio || m.fio.tala || !o.tala || FER.naTala(o) !== DA_FERIDA[m.fio.p]) return '';
    m.fio.tala = 1; if (R() >= (C.sabe('cura', 3) ? 0.8 : 0.5)) return o === eu ? ' A tala não bastou. Isso pede mão de quem sabe.' : '';
    const k = DA_FERIDA[m.fio.p]; FER.F(o)[k] = 0.3; if (o === eu) C.curaGrave(k); salva(o); return o === eu ? ' A tala segurou: dá para mexer os dedos.' : '';
  }

  // ---------- a cada passo ----------
  let rel = 0;
  function passa(dt) {
    for (const o of gente()) if (o.levado || o.leva) junto(o);
    if ((rel -= dt) > 0) return; rel = 0.5;
    for (const o of gente()) {
      const m = G.memb && G.memb[quem(o)]; if (!m) continue;
      if (o.nosso) for (const k of ['braco', 'pernas']) if (m.gr[k] && ((FER.F(o)[k] || 0) < 0.1 || agora() - m.gr[k] > 8)) delete m.gr[k];
      if (m.fio) {
        const k = DA_FERIDA[m.fio.p], f = FER.F(o);
        if (o === eu ? !C.grave(k) : (f[k] || 0) < 0.05) { salva(o); continue; }
        f[k] = Math.max(f[k], 0.62);
        if (!C.ligado()) { m.fio = null; continue; }
        if (agora() > m.fio.ate - 0.5 && !m.fio.disse) { m.fio.disse = 1; if (o === eu) aviso(FALA_M.fim[m.fio.p], 4); else balao(o, 'Não sinto mais ' + (m.fio.p === 'braco' ? 'o braço.' : 'a perna.') + ' Nada.', 3.5, 0); }
        if (agora() >= m.fio.ate && !o.caido && o.estado === 'livre' && !G.evento && !C.ocupado() && !C.briga()) { if (o === eu) C.evento(); else { aviso(perde(o, m.fio.p, 'fio'), 4.5); } }
      }
      if (arrasta(o) && !o.caido && ['livre', 'golpe'].includes(o.estado) && o === eu) o.agachado = true;
      for (const p of PARTES) { const x = m[p]; if (!x || !DIAS_OLEO[x.p] || o.sub && !o.anda) continue;
        const antes = x.uso || 0; x.uso = Math.min(1, antes + 0.5 / C.umDia() / DIAS_OLEO[x.p] * (C.chove(o) ? 4 : 1));
        if (antes < 1 && x.uso >= 1) { if (o === eu) { som.picareta('ferro'); aviso((p === 'braco' ? 'O braço emperra no meio do gesto.' : 'O joelho emperra e range.') + ' Falta óleo.', 3.5); } else balao(o, 'Travou. Tem óleo aí?', 2.6, 0); } }
      if (m.braco && m.braco.l === 'd' && o.estado === 'golpe') m.jeito = Math.min(1, m.jeito + 0.004);   // a mão que sobrou aprende brigando, e um pouco com os dias
    }
  }
  function dia() { for (const o of gente()) { const m = G.memb && G.memb[quem(o)]; if (m && m.braco && m.braco.l === 'd') m.jeito = Math.min(1, m.jeito + 0.16); } if (G.memb) { G.memb.fez = 0; G.memb.pediu = 0; } }
  function oleo(o, e) {   // pôr óleo nas peças (true: usou)
    const m = M(o), l = PARTES.filter(p => m[p] && DIAS_OLEO[m[p].p] && (m[p].uso || 0) > 0.25); if (!l.length) return false;
    for (const p of l) m[p].uso = 0; som.bebe(); aviso('O óleo entra na junta e o rangido some.', 2.4); return true;
  }

  // ---------- a muleta (menu Construir) ----------
  const TEM = id => conta(eu.corpo.grade, id);
  function pede() {   // o que a muleta pede, com o que você tem
    const pano = TEM('trapos') > 0;
    if (TEM('lenha') >= 2) return pano ? { lenha: 2, trapos: 1 } : { lenha: 2 };
    if (TEM('ossoLongo')) return pano ? { ossoLongo: 1, trapos: 1 } : { ossoLongo: 1 };
    if (tem(eu.corpo, 'lanca')) return { lanca: 1 };
    return { lenha: 2 };
  }
  const quemPrecisa = () => gente().filter(o => semPerna(o) && !M(o).muleta && (o === eu || C.segue(o) && dist(o, eu) < 500));
  function fazMuleta() {
    const o = quemPrecisa()[0]; if (!o) return; const P = pede(), m = M(o);
    C.gesto(o === eu ? 2.4 : 1.8, () => {
      for (const [id, n] of Object.entries(P)) { if (id === 'lanca' && !TEM('lanca')) { for (const s of ['arma1', 'arma2']) if (eu.corpo.eq[s] && eu.corpo.eq[s].id === 'lanca') { eu.corpo.eq[s] = null; break; } } else tira(eu.corpo.grade, id, n); }
      m.muleta = P.trapos || P.lanca ? 1 : 2; m.lanca = !!P.lanca; o.agachado = false; som.achou(); larga(o);
      if (o === eu) aviso(m.muleta === 2 ? 'Sem pano no apoio ela come a mão, mas você está de pé.' : 'O galho range e aguenta. Você está de pé.', 4); else balao(o, 'De pé. Quase de pé.', 3, 0);
    });
  }
  function pecaNaMao(p) {   // perna de pau ou gancho, feitos numa bancada
    const o = gente().find(x => nivel(x, p) === 'coto' && (x === eu || C.segue(x) && dist(x, eu) < 500)); if (!o) return;
    C.gesto(3, () => { tira(eu.corpo.grade, 'lenha', 4); tira(eu.corpo.grade, 'trapos', 1); tira(eu.corpo.grade, 'couro', 1); poe(o, p, 'pau'); aviso(p === 'perna' ? 'Torta, e faz toc a cada passo. Mas é uma perna.' : 'Copo de couro, haste e um gancho. Segura o que couber nele.', 4); });
  }
  function cascoEncaixa(p) {   // Casco: qualquer peça, com um kit de reparo
    const id = p === 'braco' ? 'bracoCasco' : 'pernaCasco', g = eu.corpo.grade, boaP = TEM(id) > 0;
    C.gesto(3, () => { tira(g, 'kitReparo', 1); if (boaP) tira(g, id, 1); else tira(g, 'sucata', 8); poe(eu, p, boaP ? 'oficina' : 'sucata'); aviso('Encaixa, gira, estala. ' + (p === 'braco' ? 'Os dedos abrem.' : 'O joelho responde.'), 3.5); });
  }
  const bancada = () => C.naBancada();
  const receitas = () => [
    { nome: 'Muleta', icone: 'lenha', se: () => quemPrecisa().length > 0, get pede() { return pede(); }, desc: 'Dois galhos, ou um osso comprido, ou uma lança. Com um trapo no apoio fica melhor. Ocupa uma mão.', pronto: 'pronto para fazer', f: fazMuleta },
    { nome: 'Perna de pau', icone: 'lenha', se: () => gente().some(o => nivel(o, 'perna') === 'coto') && !C.maquina(eu), pede: { lenha: 4, trapos: 1, couro: 1 }, trava: () => (bancada() ? '' : 'precisa de uma bancada'), desc: 'Numa bancada dá para tornear uma. Ou alguém faz por vinte e cinco cunhas.', pronto: 'pronto para fazer', f: () => pecaNaMao('perna') },
    { nome: 'Braço de gancho', icone: 'lenha', se: () => gente().some(o => nivel(o, 'braco') === 'coto') && !C.maquina(eu), pede: { lenha: 4, trapos: 1, couro: 1 }, trava: () => (bancada() ? '' : 'precisa de uma bancada'), desc: 'Copo de couro, haste e gancho. Numa bancada se faz.', pronto: 'pronto para fazer', f: () => pecaNaMao('braco') },
    ...PARTES.map(p => ({ nome: p === 'braco' ? 'Encaixar um braço' : 'Encaixar uma perna', icone: 'kitReparo', se: () => C.maquina(eu) && ['coto', 'pau'].includes(nivel(eu, p)), get pede() { return TEM(p === 'braco' ? 'bracoCasco' : 'pernaCasco') ? { kitReparo: 1, [p === 'braco' ? 'bracoCasco' : 'pernaCasco']: 1 } : { kitReparo: 1, sucata: 8 }; }, desc: 'Um Casco se encaixa sozinho: um kit de reparo e oito sucatas, ou uma peça inteira das naves.', pronto: 'pronto para encaixar', f: () => cascoEncaixa(p) })),
  ].filter(r => r.se());
  function poe(o, p, n, l) {
    const m = M(o), lado = l || m[p] && m[p].l || 'e'; m[p] = { l: lado, p: n, dia: G.dia, uso: 0 };
    if (p === 'perna') { if (m.muleta && m.lanca) { const s = guarda(eu.corpo.grade, 'lanca', 1); if (s) C.largaChao('lanca', 1, null, o.x + 20, o.y + 10); } m.muleta = 0; m.lanca = false; if (o === eu) o.agachado = false; if (o.levado) solta(); }
    larga(o); C.mudou(o); som.achou();
  }

  // ---------- pedir ajuda ----------
  function grita() {
    if (G.t < (G.memb.grito || 0)) return aviso('A garganta ainda arde do último grito.', 2);
    G.memb.grito = G.t + 40; balao(eu, ['Ei! Alguém!', 'Aqui! Aqui embaixo!', 'Socorro!'][R() * 3 | 0], 2.2, 0); C.barulho(eu.x, eu.y, 800);
    const j = nossos.find(o => C.segue(o) && dist(o, eu) < 1500 && !o.levado); if (j) return balao(j, 'Tô indo!', 1.8, 0.8);
    if (!eu.sub && C.estradaPerto(1500)) C.socorro(); else setTimeout(() => { if (arrasta(eu) && !eu.caido) aviso('Ninguém responde. Perto de uma estrada, talvez.', 3); }, 3500);
  }

  // ---------- ser levado ----------
  // o outro carrega e você guia: o passo é o dele. Chegou perigo, ele te põe no chão
  const podeLevar = o => (o.fera ? (o.caido ? 'Caído assim, não.' : '') : o.caido || o.levado ? 'Agora ele não consegue.' : semBraco(o) ? 'Com um braço só ele não te segura.' : semPerna(o) ? 'Ele também precisa de quem o leve.' : (FER.F(o).pernas || 0) > 0.6 ? 'A perna dele não aguenta vocês dois.' : '');
  function leva(o) {
    const nao = podeLevar(o); if (nao) { som.nao(); return aviso(nao, 2.5); }
    if (C.briga()) { som.nao(); return aviso('Com gente atacando, não.', 2); }
    if (o.fera && (o.oculto || o.morto)) return; if (dist(o, eu) > 260) { som.nao(); return aviso('Longe demais.', 2); }
    eu.levado = o; o.leva = eu; eu.agachado = false; eu.estado = 'livre'; eu.acao = null; eu.x = o.x; eu.y = o.y; if (!o.fera) { o.modo = 'segue'; balao(o, FALA_M.leva[o.nosso] || 'Segura firme.', 2.2, 0.2); } som.rola();
  }
  function solta(diz) { const o = eu.levado; if (!o) return; eu.levado = null; o.leva = null; eu.ordem = undefined; eu.x = o.x + 34; eu.y = o.y + 16; C.empurra(eu); if (arrasta(eu)) eu.agachado = true; if (diz && !o.fera) balao(o, diz, 1.8, 0); }
  function junto(o) {
    if (o !== eu || !eu.levado) return; const c = eu.levado;
    if (c.caido || eu.caido || G.evento || !semPerna(eu) || c.leva !== eu) return solta();
    if (!c.fera && C.briga()) return solta('Espera aí embaixo!');
    eu.ordem = eu.y + ([0, 1, 7].includes(eu.dir) ? -1 : 1);   // visto de frente, quem vai nas costas fica atrás
    Object.assign(c, { x: eu.x, y: eu.y, vx: eu.vx, vy: eu.vy, ph: eu.ph, ang: eu.ang, dir: eu.dir, anda: eu.anda, correndo: false, sub: eu.sub, bloqueando: false, agachado: false, rastro: null });
  }
  const velLevado = () => { const c = eu.levado; return c.fera ? 92 : 98 * clamp(C.passoDele(c) * 0.68, 0.34, 0.7); };

  // ---------- o desenho ----------
  // o que falta e o que há no lugar, para heroi.js: { braco: [nível, lado], perna: [...], muleta } ou null
  function desenho(o) { const m = o === eu || o.nosso ? G.memb && G.memb[quem(o)] : o.membros; return m && (m.braco || m.perna) ? { braco: m.braco ? [m.braco.p, m.braco.l] : null, perna: m.perna ? [m.perna.p, m.perna.l] : null, muleta: !!m.muleta && semPerna(o) } : null; }
  function quadro(o) {   // a pose de quem se arrasta ou anda de muleta (null: a de sempre)
    const m = o === eu || o.nosso ? G.memb && G.memb[quem(o)] : null; if (!m || !m.perna || m.perna.p !== 'coto' || o.caido) return null;
    if (o.levado) return C.folha('rasteja', quem(o)) ? 'levado0' : null;
    if (m.muleta) { if (o.estado !== 'livre' || o.agachado || o.bloqueando || !C.folha('manca', quem(o))) return null; const l = espelha(o) ? (m.perna.l === 'd' ? 'e' : 'd') : m.perna.l; o.ferTipo = 'manca' + l; return 'manca' + l + (o.anda ? 1 + Math.floor(o.ph) % 8 : 0); }
    o.ferTipo = null; if (!C.folha('rasteja', quem(o))) return 'agachado';
    if (o.estado === 'golpe' && o.acao) return o.acao.t / o.acao.dur < o.acao.g.ativo[0] ? 'rastejag1' : 'rastejag2';
    return o.anda ? 'rasteja' + (1 + Math.floor(o.ph) % 6) : 'rasteja0';
  }
  const espelha = o => { const m = M(o); return !!m && !!m.braco && m.braco.l === 'd'; };
  const PASSO_R = 15;   // quanto o corpo anda por quadro, arrastando

  // ---------- as peças: quem vende e instala ----------
  const ext = n => C.extenso(n);
  // c: quem fala; of: a chave em OFICIO_M (o que faz); volta: para a conversa
  function opcoes(c, of, volta) {
    const F = OFICIO_M[of], l = gente().filter(o => PARTES.some(p => nivel(o, p)) && (o === eu || C.segue(o) && dist(o, eu) < 700)), ops = [];
    if (l.length) ops.push({ txt: 'Ver braço e perna', f: () => escolheQuem(c, F, l, volta) });
    if (F.troca && !maq(eu) && PARTES.some(p => !nivel(eu, p))) ops.push({ txt: 'Trocar um membro bom por uma peça', f: () => troca(c, volta) });
    return ops;
  }
  function escolheQuem(c, F, l, volta) {
    const casos = l.flatMap(o => PARTES.filter(p => nivel(o, p)).map(p => [o, p])), abre = ([o, p]) => mostra(c, F, o, p, volta);
    if (casos.length === 1) return abre(casos[0]);
    C.escolhas(c.nome, [...casos.map(k => ({ txt: (k[0] === eu ? 'Você: ' : k[0].nome + ': ') + NOME_P[k[1]][nivel(...k)], f: () => abre(k) })), { txt: 'Voltar', f: volta }]);
  }
  function preco(n, F) { return Math.round(PRECO_M[n] * (F.mul || 1)); }
  function mostra(c, F, o, p, volta) {
    const tenho = NIVEL.indexOf(nivel(o, p)), id = p === 'braco' ? 'bracoCasco' : 'pernaCasco', cun = () => eu.corpo.cunhas;
    const bota = (n, diz) => { poe(o, p, n); C.passaHoras(n === 'pau' ? 1 : 2); C.abreFala(c.nome, diz || F.pronto, volta); };
    C.escolhas(c.nome, [
      ...F.faz.filter(n => NIVEL.indexOf(n) > tenho).map(n => { const v = preco(n, F); return { txt: NOME_P[p][n][0].toUpperCase() + NOME_P[p][n].slice(1) + ' (' + ext(v) + ' cunhas)', desc: DESC_P[p][n], off: cun() < v, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= v; som.moeda(); bota(n); } }; }),
      F.faz.some(n => n === 'oficina' || n === 'sucata') && tenho < 3 && TEM(id) > 0 && { txt: 'Instalar a peça de Casco que você trouxe (sessenta cunhas)', desc: 'Vale uma de oficina.', off: cun() < 60, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 60; som.moeda(); tira(eu.corpo.grade, id, 1); bota('oficina', FALA_M.trouxe); } },
      F.faz.includes('sucata') && tenho < 2 && cun() < preco('sucata', F) && C.podeDever() && { txt: 'Pôr a de sucata no fiado', desc: 'Quem empresta é a Lua. Atrasou, ela manda lembrar.', f: () => C.abreFala(c.nome, FALA_M.fiado, () => C.escolhas(c.nome, [{ txt: 'Aceitar', f: () => { C.deve(preco('sucata', F)); bota('sucata'); } }, { txt: 'Melhor não', f: volta }])) },
      M(o)[p] && DIAS_OLEO[M(o)[p].p] && (M(o)[p].uso || 0) > 0.25 && { txt: 'Pedir óleo e um aperto (oito cunhas)', off: cun() < 8, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= 8; som.moeda(); M(o)[p].uso = 0; C.abreFala(c.nome, ['Abre e fecha. De novo. Pronto.'], volta); } },
      { txt: 'Voltar', f: volta }].filter(Boolean));
  }
  function troca(c, volta) {   // só na Arca, e avisa duas vezes que não tem volta
    const l = PARTES.filter(p => !nivel(eu, p)), S = c.nome, v = PRECO_M.arca;
    C.abreFala(S, FALA_M.troca1, () => C.escolhas(S, [...l.flatMap(p => ['e', 'd'].map(k => ({ txt: nomeDe(eu, p, k)[0].toUpperCase() + nomeDe(eu, p, k).slice(1) + ' (' + ext(v) + ' cunhas)', desc: DESC_P[p].arca, off: eu.corpo.cunhas < v, porque: 'Faltam cunhas.',
      f: () => C.abreFala(S, FALA_M.troca2, () => C.escolhas(S, [{ txt: 'Não. Eu fico com o que nasceu comigo', f: volta }, { txt: 'Pode tirar. Não tem volta, eu sei', f: () => { eu.corpo.cunhas -= v; som.moeda(); poe(eu, p, 'arca', k); C.passaHoras(5); C.lembra('Paguei para tirarem ' + (p === 'braco' ? 'um braço bom' : 'uma perna boa') + '. O novo é melhor. Eu ainda procuro o outro.'); C.abreFala(S, FALA_M.troca3, volta); } }])) }))), { txt: 'Deixa para lá', f: volta }]));
  }

  // ---------- trabalhar sentado ----------
  // só aparece para quem perdeu um membro e está sem dinheiro para a peça mais barata
  function servico(qual, c, volta) {
    if (!falta(eu) && !(G.memb && G.memb.eu && G.memb.eu.perna && G.memb.eu.perna.p === 'pau' && eu.corpo.cunhas < 25)) return null; const S = FALA_M.servico[qual], h = C.hora(), feito = (G.memb.fez || 0) >= 2;
    return { txt: S.txt, desc: S.desc, off: feito || !S.noite && (h < 5 || h > 19), porque: feito ? 'Por hoje acabou o serviço.' : 'Volte de dia.', f: () => { G.memb.fez = (G.memb.fez || 0) + 1; C.passaHoras(4); eu.corpo.cunhas += 13; som.moeda(); C.abreFala(c.nome, S.fim[G.memb.fez - 1] || S.fim[0], volta); } };
  }

  // quem passa na estrada e vê alguém no chão
  function ajudaDeEstrada(c, volta) {
    const o = quemPrecisa()[0]; if (!o) return null;
    return { txt: 'Pedir ajuda para ficar de pé', f: () => { const m = M(o); m.muleta = 1; m.lanca = false; o.agachado = false; larga(o); som.achou(); C.abreFala(c.nome, ['Espera. Não levanta ainda.', '(Ele quebra o cabo do guarda-sol e amarra um pano na ponta.)', 'Era o meu melhor cabo. Paga quando puder andar até mim.'], volta); } };
  }

  // ---------- os moradores de peça mecânica ----------
  const vivido = () => { const m = G.memb && G.memb.eu; return m && (m.braco || m.perna) ? (m.braco && m.perna ? 'dois' : m.braco ? 'braco' : 'perna') : ''; };
  function fala(c) {
    const D = GENTE_M[c.id], k = G.conversa[c.id] || 0, v = vivido(), volta = () => fala(c), ja = G.memb.disse || (G.memb.disse = {}), tipo = v === 'dois' ? 'dois' : v;
    const l = v && ja[c.id] !== tipo ? (ja[c.id] = tipo, D.viu[tipo] || D.viu.braco) : k ? D.oi[1 + G.dia % (D.oi.length - 1)] : D.oi[0];
    if (!k) G.conversa[c.id] = 1;
    C.abreFala(c.nome, l, () => C.escolhas(c.nome, [
      ...D.perguntas.filter(p => !p.se || p.se(v)).map(p => ({ txt: p.txt, f: () => { C.abreFala(c.nome, typeof p.diz === 'function' ? p.diz(v) : p.diz, volta); } })),
      D.da && v && !ja[c.id + 'da'] && { txt: D.da.txt, f: () => { ja[c.id + 'da'] = 1; for (const [id, n] of D.da.itens) { const s = guarda(eu.corpo.grade, id, n); if (s) C.largaChao(id, s); } som.achou(); C.abreFala(c.nome, D.da.diz, volta); } },
      ...(D.oficio ? opcoes(c, D.oficio, volta) : []),
      { txt: 'Até mais', f: () => {} }].filter(Boolean)));
  }

  // ---------- no menu do personagem ----------
  const linhas = o => { const m = G.memb && G.memb[quem(o)]; if (!m) return []; const l = []; for (const p of PARTES) if (m[p]) l.push(NOME_P[p][m[p].p] + (m[p].p === 'coto' ? ' ' + q(m[p].l, p === 'braco' ? 'direito' : 'direita', p === 'braco' ? 'esquerdo' : 'esquerda') : '') + (seca(o, p) ? ', emperrad' + (p === 'braco' ? 'o' : 'a') : '')); if (m.fio) l.push((m.fio.p === 'braco' ? 'braço' : 'perna') + ' por um fio'); if (deMuleta(o)) l.push('de muleta'); return l; };

  // ---------- começar, guardar ----------
  const limpa = x => { const n = novo(); if (!x || typeof x !== 'object') return n; for (const p of PARTES) { const d = x[p]; if (d && NIVEL.includes(d.p)) n[p] = { l: d.l === 'd' ? 'd' : 'e', p: d.p, dia: +d.dia || 0, uso: clamp(+d.uso || 0, 0, 1) }; } if (x.fio && PARTES.includes(x.fio.p) && x.fio.ate > 0) n.fio = { ...x.fio }; n.muleta = n.perna && n.perna.p === 'coto' ? +x.muleta || 0 : 0; n.lanca = !!x.lanca; n.jeito = clamp(+x.jeito || 0, 0, 1); n.gr = { ...(x.gr || {}) }; return n; };
  function comeca(d) { d = d ? JSON.parse(JSON.stringify(d)) : {}; eu.levado = null; eu.ordem = undefined; for (const o of nossos) o.leva = null; for (const c of C.cargas()) c.leva = null; G.memb = { eu: limpa(d.eu), joca: limpa(d.joca), joca2: limpa(d.joca2), fez: +d.fez || 0, disse: d.disse && typeof d.disse === 'object' ? d.disse : {} }; }
  const dados = () => { const { eu: a, joca, joca2, fez, disse } = G.memb; return { eu: a, joca, joca2, fez, disse }; };
  // quem anda com você também tem ferida grave (a sua fica em destino.js)
  function tombouDele(o, por) { const m = M(o), f = FER.F(o), antes = { ...m.gr }, t = queda(o, por, antes); for (const k of ['braco', 'pernas']) if ((f[k] || 0) >= 0.55 && !m.gr[k] && !(m[k === 'braco' ? 'braco' : 'perna'])) m.gr[k] = agora(); if (t.trim()) setTimeout(() => aviso(t.trim(), 4.5), 2600); else if (m.fio && !m.fio.viu) { m.fio.viu = 1; setTimeout(() => { aviso((m.fio && m.fio.p === 'braco' ? 'O braço' : 'A perna') + ' do ' + o.nome + ' está por um fio. Precisa de quem entenda, em uns dois dias.', 4.5); }, 2600); } }

  return { ajudaDeEstrada, M, nivel, boa, seca, semBraco, semPerna, arrasta, deMuleta, semMaos, falta, naoUsa, larga, arma, dano, guarda: guardaMul, ritmo, kg, passo, corre, teto, folego, rola, range, metal, feia, calor, queda, perde, tombouDele, dormiu, passa, dia, oleo, receitas, poe, grita, leva, solta, podeLevar, velLevado, desenho, quadro, espelha, PASSO_R, opcoes, servico, fala, linhas, comeca, dados, vivido, GENTE: GENTE_M, pede, quemPrecisa };
}
