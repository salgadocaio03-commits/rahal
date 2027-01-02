// Rahal, mini jogo: carregar alguém nas costas. Abaixar, pôr nos ombros, levantar, andar curvado e pôr no chão; o peso de
// quem vai nas costas; e quem recebe um procurado (os guardas da Ferrugem e os do portal do Ponto Final).
// O desenho vem do Blender (sprite-detalhado/carga.py): as camadas de quem carrega (heroi.js) e o carregado por cima.
import { pesoTotal, cargaMax } from './itens.js?v=94';

const COSTAS = 75;                       // quanto as costas aguentam além da mochila, em quilos
const SOBE = [0.34, 0.3, 0.26], DESCE = [0.22, 0.28, 0.3];   // segundos de cada pedaço do gesto

export function criaCarrega(C) {
  const { G, eu, som, aviso, balao, ARTE, HEROI, clamp } = C;
  let gesto = null, chamou = null, mexeu = false, arfa = 0;

  // ---------- o peso ----------
  const pesoDele = b => (b.kg || 70) + (b.corpo ? pesoTotal(b.corpo) : 0);
  const extra = () => eu.carrega ? pesoDele(eu.carrega) : 0;
  const total = () => pesoTotal(eu.corpo) + extra();
  // com alguém nas costas, conta tudo junto: ele, as coisas dele e a sua mochila. A Força treinada aguenta mais
  const passada = () => clamp(0.95 - 0.42 * total() / (cargaMax(eu.corpo) + COSTAS), 0.3, 0.68);

  // ---------- os guardas ----------
  const recebe = (p = eu, ate = 260) => {
    let m = null, dm = ate;
    for (const gd of C.recebedores()) { if (gd.caido || gd.oculto || gd.alvoLuta || !!gd.sub !== !!p.sub) continue; const d = Math.hypot(gd.x - p.x, (gd.y - p.y) * 1.4); if (d < dm) { dm = d; m = gd; } }
    return m;
  };

  // ---------- o desenho ----------
  const pede = b => { const a = HEROI.carga(), c = b.arte ? ARTE.pede('carga/' + b.arte, performance.now() / 1000) : null; return a && c; };
  const pronto = () => !!eu.carrega && !!pede(eu.carrega);
  function quadro() {   // o quadro de quem carrega (null: o de sempre)
    if (gesto) {
      const k = pedaco();
      if (k === 0) return 'agachado';
      return pronto() ? 'ergue' + k : 'agachado';
    }
    if (!eu.carrega || !pronto()) return null;
    return eu.anda ? 'carrega' + (1 + Math.floor(eu.ph) % 8) : 'carrega0';
  }
  function desenho(b, linha = eu.dir) {
    if (b !== eu.carrega || !pronto()) return null;
    const A = ARTE.pede('carga/' + b.arte, performance.now() / 1000), q = quadro(), k = q && ARTE.quadro(A, q, linha);
    return k ? { A, k, anc: ARTE.ancora(A, q, linha) } : null;
  }
  const respira = () => !gesto && eu.carrega && !eu.anda && Math.sin(G.t * 2.9) > 0.1 ? 1 : 0;   // arfando com o peso

  // ---------- o gesto ----------
  // pedaço 0: abaixado, com ele no chão; 1: abaixado, com ele nos ombros; 2: meio em pé
  function pedaco() {
    const T = gesto.sobe ? SOBE : DESCE; let t = gesto.t, i = 0;
    while (i < 2 && t >= T[i]) t -= T[i++];
    return gesto.sobe ? i : 2 - i;
  }
  const dura = g => (g.sobe ? SOBE : DESCE).reduce((a, b) => a + b, 0);
  const naFrente = b => { b.x = eu.x + Math.sin(eu.ang) * 44; b.y = eu.y + Math.cos(eu.ang) * 20 + 14; };
  function pega(b) {
    if (gesto || eu.carrega) return; if (C.naoDa()) { som.nao(); return aviso(C.naoDa(), 2.5); }
    eu.ang = C.angDe(b.x - eu.x, b.y - eu.y); eu.dir = C.dirDe(eu.ang); eu.trava = null;
    eu.carrega = b; b.sub = eu.sub; arfa = 1.6; chamou = null; mexeu = false; pede(b);
    gesto = { t: 0, sobe: true }; Object.assign(eu, { estado: 'ergue', acao: null, vx: 0, vy: 0, agachado: false, bloqueando: false });
    som.em(b.x).acerto(0.4, false);
    if (total() > (cargaMax(eu.corpo) + COSTAS) * 1.25) aviso('Pesado demais, com tudo o que você já leva. Dá para andar, bem devagar.', 3.5);
    else if (b.procurado) aviso('Sem correr, sem brigar. Leve até os guardas: os do Posto da Ferrugem ou os do portal do Ponto Final.', 4);
    else if (!G.avisou.costas) { G.avisou.costas = 1; aviso('Sem correr, sem brigar. Uma hora acorda.', 3); }
  }
  function poe(depois) { if (gesto || !eu.carrega) return; gesto = { t: 0, sobe: false, depois }; Object.assign(eu, { estado: 'ergue', acao: null, vx: 0, vy: 0 }); }
  function fim() {   // o gesto acabou, ou um golpe cortou no meio
    const g = gesto, b = eu.carrega, noOmbro = b && b.carregado; gesto = null;
    if (eu.estado === 'ergue') eu.estado = 'livre';
    if (!b) return;
    if (g.sobe && noOmbro) return;
    b.carregado = false; eu.carrega = null; if (noOmbro) naFrente(b);
    if (g.depois) g.depois(b);
  }
  function passoGesto(dt) {
    const b = eu.carrega;
    if (eu.estado !== 'ergue' || !b) { gesto.depois = null; if (!gesto.sobe) { gesto = null; if (eu.estado === 'ergue') eu.estado = 'livre'; return; } fim(); return; }
    const antes = pedaco(); gesto.t += dt; eu.vx = eu.vy = 0;
    if (gesto.t >= dura(gesto)) return fim();
    const k = pedaco(); if (k === antes) return;
    if (k > 0 && !b.carregado) { b.carregado = true; som.ofego(); C.poeira(b.x, b.y, 10); }
    if (k === 0 && b.carregado) { b.carregado = false; naFrente(b); som.em(b.x).acerto(0.5, false); C.poeira(b.x, b.y, 14); }
  }

  // ---------- a cada passo ----------
  // devolve true enquanto alguém está nas costas (o botão de usar é para entregar ou largar)
  function passo(dt, A, dica) {
    if (gesto) { passoGesto(dt); if (eu.carrega) { if (eu.carrega.carregado) junto(eu.carrega); dica(null); return true; } }
    const b = eu.carrega; if (!b) return false;
    junto(b);
    if (eu.anda && (arfa -= dt) < 0) { arfa = 1.5 + 2.2 * passada(); som.ofego(3); }   // andando com o peso: quanto mais pesado, mais ele arfa
    const f = C.ficha(b), falta = f ? C.falta(b) : b.acorda ? b.acorda - G.t : 1e9;
    if (falta < 0) { chamou = null; C.acordou(b); return true; }
    if (falta < 30 && !mexeu) { mexeu = true; balao(b, 'Hmm... que... onde...', 2.6, 0); }
    const de = !f || f.rank !== 'morador' && f.gr !== 'escolta', gd = de ? recebe() : null, longe = de ? gd || recebe(eu, 640) : null, op = f || !gd ? C.doOmbro(b) : null;
    if (longe && chamou !== longe) { chamou = longe; balao(longe, longe.id === 'guardaPF' && !(f && f.generico) ? 'Esse aí não é o ' + b.nome + '? Traz pra cá!' : 'Olha quem vem nas costas! Traz pra cá!', 3, 0); }
    dica(op ? op.txt : gd ? 'Entregar o ' + b.nome + ' aos guardas' : f ? 'Pôr no chão' : 'Largar o corpo');
    if (A.usar() && eu.estado === 'livre') poe(op ? op.f : gd ? () => C.entrega(b, gd) : null);
    return true;
  }
  function junto(b) { b.x = eu.x; b.y = eu.y + 1; b.dir = eu.dir; b.sub = eu.sub; }
  // já traz o desenho de quem está no chão por perto, para não faltar na hora de levantar
  function perto(b) { if (b.arte && C.dist(b, eu) < 900) pede(b); }
  const limpa = () => { gesto = null; if (eu.carrega) eu.carrega.carregado = false; eu.carrega = null; if (eu.estado === 'ergue') eu.estado = 'livre'; };

  return { pesoDele, extra, total, passada, recebe, pronto, quadro, desenho, respira, pega, poe, passo, perto, limpa, ocupado: () => !!gesto };
}
