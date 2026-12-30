// Rahal, mini MVP: v56, as estradas com dono do mapa maior. O bando que cobra pedágio, o Covil de onde ele sai e a
// patrulha da Ferrugem na estrada do Forte.
//
// O bando prefere cobrar: dá para pagar, voltar, passar escondido ou brigar. Uma equipe só, que aparece no ponto de estrada
// de que você chega perto; cada ponto tem a força dele, que muda um pouco por dia e nunca por causa do jogador.
// Nada disso é avisado: a bandeira, a barricada e a carroça queimada ficam na beira da estrada (terras.js, PEDAGIOS).
import { LUGARES_NOVOS, ESTRADAS_NOVAS, PEDAGIOS } from './terras.js?v=86';
import { segundos } from './relogio.js?v=86';

const COVIL = LUGARES_NOVOS.covil;
export const LUTA_ESTRADA = [
  ...['espada', 'porrete', 'lanca', 'besta', 'faca'].map((arma, i) => ({ arma, x: 800, y: 2000 + i * 60, nome: i ? 'bandido' : 'Cobra-Estrada', grupo: 'pedagio', vida: i ? 1.15 : 1.6, roupa: { tronco: ['placas', 'colete', 'jaqueta', 'colete', 'jaqueta'][i], cabeca: i % 2 ? 'lenco' : 'capuz' } })),
  { arma: 'maca', x: COVIL.x + 40, y: COVIL.y - 60, nome: 'Cascalho', grupo: 'covil', vida: 2.6, roupa: { tronco: 'placas', cabeca: 'capacete', pernas: 'grevas' } },
  ...[['espada', -210, 60], ['lanca', 230, 90], ['arcoLongo', -60, -210], ['porrete', 90, 210]].map(([arma, dx, dy]) => ({ arma, x: COVIL.x + dx, y: COVIL.y + dy, nome: 'bandido', grupo: 'covil', vida: 1.25, roupa: { tronco: 'colete', cabeca: 'lenco' } })),
];
const PERTO = 2300, LONGE = 3000;

export function criaEmboscada(C) {
  const { G, eu, bandidos, gente, dist, R, entre, som, balao, abreFala, escolhas, extenso } = C;
  const bando = bandidos.filter(b => b.grupo === 'pedagio'), chefe = bando[0], covil = bandidos.filter(b => b.grupo === 'covil'), cascalho = covil[0];
  const E = () => G.emb;
  // t: um por ponto { f: força 0 a 1, livre: dia em que voltam }; pago: até que dia o nó na corda vale; covil: dia em que o covil se refaz
  const nova = () => ({ t: PEDAGIOS.map((_, i) => ({ f: [0.7, 0.45, 0.9, 0.6][i % 4], livre: 0, dono: 'bando', ate: 0 })), pago: 0, covil: 0, negou: 0 });
  let onde = -1, est = 'some', relogio = 0, saida = 0;

  const guarda = b => (C.deixaCorpo(b), Object.assign(b, { caido: true, oculto: true, revistado: true, irritado: false, morreuT: null, ia: 'caido', alvoLuta: null, chamado: false }));
  function comeca(d) {
    const n = nova(); G.emb = d ? { ...n, ...JSON.parse(JSON.stringify(d)) } : n;
    if (!Array.isArray(G.emb.t) || G.emb.t.length !== PEDAGIOS.length) G.emb.t = n.t;
    for (const t of G.emb.t) { t.dono = t.dono || 'bando'; t.ate = t.ate || 0; }
    bandeiras(true);
    onde = -1; est = 'some'; for (const b of bando) guarda(b);
    if (E().covil > G.dia) for (const b of covil) guarda(b);
    else for (const b of covil) if (!d || b.oculto) C.ergue(b, b.casa0.x, b.casa0.y);
  }
  for (const b of covil) b.casa0 = { ...b.casa };
  const conhecido = () => G.fama('bandidos') >= 0.15 || E().pago >= G.dia;
  const deles = b => b.grupo === 'pedagio' ? !b.irritado : b.grupo === 'covil' && G.fama('bandidos') >= 0.15 && !b.irritado;   // quem não ataca você agora
  const tira = b => b.grupo === 'pedagio' || b.grupo === 'covil';   // quem não levanta sozinho no dia seguinte: a conta do dia decide

  // a bandeira na beira diz de quem é o trecho (some quando ele está sem dono)
  function bandeiras(tudo = false) { for (const c of C.pecas()) if (c.trecho !== undefined && (tudo || Math.hypot(c.x - eu.x, c.y - eu.y) > 1500)) { const t = E().t[c.trecho]; c.oculto = t.dono !== c.de || t.dono === 'bando' && t.livre > G.dia; } }
  // ---------- por dia ----------
  function dia() {
    const vivo = E().covil <= G.dia;
    // o trecho muda de mão: a Ferrugem ocupa o que ficou vazio (ou toma de um bando fraco), segura uns dias e vai embora. Nunca à sua vista.
    E().t.forEach((t, i) => {
      if (Math.hypot(PEDAGIOS[i].x - eu.x, PEDAGIOS[i].y - eu.y) < 2600) return;
      if (t.dono === 'ferrugem') { if (G.dia >= t.ate) { t.dono = 'bando'; t.livre = Math.max(t.livre, G.dia + 1 + (R() * 3 | 0)); t.f = 0.35; } }
      else if (R() < (t.livre > G.dia ? 0.2 : t.f < 0.35 ? 0.06 : 0) && E().t.filter(o => o.dono === 'ferrugem').length < 2) { t.dono = 'ferrugem'; t.ate = G.dia + 7 + (R() * 7 | 0); }
    });
    bandeiras();
    for (const t of E().t) if (vivo && t.livre <= G.dia) t.f = Math.max(0.2, Math.min(1, t.f + entre(-0.16, 0.18)));
    if (!vivo) return;
    if (dist(eu, COVIL) > PERTO) for (const b of covil) if (b.caido || b.oculto) C.ergue(b, b.casa0.x, b.casa0.y);
  }
  // ---------- o ponto da estrada ----------
  function monta(i) {
    const P = PEDAGIOS[i], n = Math.max(3, Math.min(5, Math.round(2 + E().t[i].f * 3.2)));
    onde = i; est = 'espera'; relogio = 0;
    bando.forEach((b, k) => {
      if (k >= n) return guarda(b);
      const [dx, dy] = [[60, -80], [-150, 60], [170, 40], [20, -190], [-60, 150]][k];
      C.ergue(b, P.x + dx, P.y + dy); b.corpo.eq.arma1 = C.sorteia(k === 1 && R() < 0.3 ? 'facasGemeas' : C.armaDe0(b), k ? 1 : 2); b.dorme = false;
    });
  }
  function desmonta() { for (const b of bando) guarda(b); onde = -1; est = 'some'; }
  const dePe = () => bando.filter(b => !b.caido && !b.oculto);
  function irrita(so) {
    if (est === 'briga') return;
    est = 'briga'; if (G.fala && G.fala.quem === chefe.nome) C.fechaFala();
    for (const b of so || dePe()) Object.assign(b, { irritado: true, ia: 'luta', viu: 1.4, dorme: false }); som.alerta();
  }
  function irritaCovil() { for (const b of covil) if (!b.caido && !b.oculto) Object.assign(b, { irritado: true, ia: 'luta', viu: 1.4, dorme: false }); }
  // ---------- a jaula do Covil (o Joca) ----------
  // conhecido do bando entra e fala com o Cascalho: paga o resgate, ou mexe no cadeado e compra a briga. Devolve true se a conversa tomou conta.
  // Quem entrou escondido não passa por aqui: abre com a gazua, com ferro (faz barulho), ou derruba todo mundo antes.
  const RESGATE = 180;
  const acordados = () => covil.filter(b => !b.caido && !b.oculto && !b.dorme && !(b.apagado > G.t) && !(b.amarrado > G.t));
  function jaula(c) {
    if (Math.hypot(c.x - COVIL.x, c.y - COVIL.y) > 900) return false;
    const v = acordados().filter(b => b.ia !== 'luta' && deles(b) && dist(b, eu) < 700); if (!v.length || acordados().some(b => b.ia === 'luta')) return false;
    const manda = v.includes(cascalho) ? cascalho : v[0], nome = manda === cascalho ? 'Cascalho' : 'Bandido', briga = () => { irritaCovil(); C.mudaFama('bandidos', -0.2); };
    manda.ang = Math.atan2(eu.x - manda.x, eu.y - manda.y);
    abreFala(nome, ['Gostou da mercadoria? É carregador da Guilda. Fala muito e come pouco.', 'A Guilda não quis pagar. ' + extenso(RESGATE)[0].toUpperCase() + extenso(RESGATE).slice(1) + ' cunhas e ele é problema seu.'], () => escolhas(nome, [
      { txt: 'Pagar ' + extenso(RESGATE) + ' cunhas', off: eu.corpo.cunhas < RESGATE, porque: 'Faltam cunhas.', f: () => { eu.corpo.cunhas -= RESGATE; som.moeda(); C.soltaDaJaula(c, true); } },
      { txt: 'Mexer no cadeado assim mesmo', info: 'eles estão olhando', f: () => { briga(); balao(manda, 'Tira a mão daí!', 2.5, 0); C.arromba(c); } },
      { txt: 'Deixar', f: () => {} }]));
    return true;
  }
  // o preso chama quem passa perto, baixinho
  let chama = 3;
  function presoChama(dt) {
    if (!C.preso() || eu.sub || Math.hypot(eu.x - COVIL.x - 210, eu.y - COVIL.y - 90) > 520 || (chama -= dt) > 0) return; chama = 16 + R() * 8;
    const l = covil.every(b => b.caido || b.oculto) ? ['Eles foram embora. A chave também.', 'Oi! Aqui! Ainda tem gente aqui!'] : ['Psiu. Aqui.', 'Se é para me comprar, sai caro. Se é para me soltar, sai barulhento.', 'Tem um gole de água aí?'];
    balao(C.presoP(), l[R() * l.length | 0], 2.8, 0);
  }
  function bateu(b) { if (b.grupo === 'pedagio') irrita(); else irritaCovil(); C.mudaFama('bandidos', -0.12); }

  // quanto eles pedem: um tanto pela passagem e um dízimo do que se vê (o saco de cunhas, a mochila cheia, bicho de carga)
  function preco() {
    const c = eu.corpo, vol = C.valorDaCarga();
    return Math.max(4, Math.min(90, Math.round((6 + c.cunhas * 0.12 + vol * 0.02) * (c.eq.tronco && c.eq.tronco.id === 'poncho' ? 0.6 : 1))));   // v66: de poncho, não se vê o que você leva
  }
  function conversa() {
    const n = preco(), a = C.amigosDeBriga(), noite = C.escuro();
    const lin = E().negou ? ['Você de novo. Da outra vez saiu barato.', 'Agora são ' + extenso(n) + ' cunhas.'] : [noite ? 'Alto. Mostra a mão na luz.' : 'Alto lá. Devagar com a mão.', 'Essa estrada tem dono. Quem passa, paga: ' + extenso(n) + ' cunhas, e o nó na corda vale três dias.'];
    est = 'fala';
    abreFala(chefe.nome, lin, () => escolhas(chefe.nome, [
      { txt: 'Pagar ' + extenso(n) + ' cunhas', off: eu.corpo.cunhas < n, porque: 'Faltam cunhas.', f: () => {
        eu.corpo.cunhas -= n; som.moeda(); E().pago = G.dia + 3; E().negou = 0; est = 'pago';
        abreFala(chefe.nome, ['Ele amarra um cordão vermelho no seu pulso e abre caminho.', 'Mostra o nó se alguém perguntar.']);
      } },
      { txt: 'Dar meia-volta', f: () => { est = 'volta'; relogio = 14; saida = Math.hypot(PEDAGIOS[onde].x - eu.x, PEDAGIOS[onde].y - eu.y); balao(chefe, 'Isso. Pela sombra.', 2.5, 0); } },
      { txt: 'Encarar', info: a >= 2 ? 'Você não está só, e eles contam cabeças.' : null, f: () => {
        const forca = a + (C.armado() ? 1 : 0) + (eu.vida > 0.8 ? 0.5 : 0);
        if (forca >= dePe().length * 0.75) { est = 'pago'; E().pago = Math.max(E().pago, G.dia); abreFala(chefe.nome, ['...', 'Hoje não vale o sangue. Passa. E não conta por aí.']); }
        else { E().negou = 1; balao(chefe, 'Então deixa a mochila.', 2.5, 0); irrita(); }
      } },
    ]));
  }
  // enxerga você? de noite e agachado, bem menos (é por aí que se passa escondido)
  function ve(b) {
    let v = C.escuro() ? 250 : 520; if (eu.agachado) v *= 0.45; if (eu.correndo) v *= 1.2; if (eu.corpo.lampiaoAceso && C.escuro()) v *= 2;
    return !b.dorme && dist(b, eu) < v * C.poeira();
  }
  function passoBando(dt) {
    if (eu.sub) { if (onde >= 0) desmonta(); return; }
    if (onde < 0) {
      if (E().covil > G.dia) return;   // sem covil não há quem cobre
      const i = PEDAGIOS.findIndex((p, k) => E().t[k].dono === 'bando' && E().t[k].livre <= G.dia && Math.hypot(p.x - eu.x, p.y - eu.y) < PERTO);
      if (i >= 0 && Math.hypot(PEDAGIOS[i].x - eu.x, PEDAGIOS[i].y - eu.y) > 900) monta(i);   // nunca aparecem do nada na sua frente
      return;
    }
    const P = PEDAGIOS[onde], d = Math.hypot(P.x - eu.x, P.y - eu.y), g = dePe();
    if (!g.length) { E().t[onde].livre = G.dia + 4 + (R() * 3 | 0); E().t[onde].f = 0.3; est = 'caiu'; if (d > LONGE) desmonta(); return; }
    if (d > LONGE) return desmonta();
    if (est === 'briga') { if (g.every(b => b.ia !== 'luta') && d > 1100 || eu.caido) { est = 'pago'; for (const b of g) b.irritado = false; } return; }
    if (est === 'fala') { if (!G.fala && !C.menuAberto()) { est = 'espera'; relogio = 6; } return; }
    if (est === 'pago') return;
    relogio -= dt;
    if (est === 'volta') {
      if (d > saida + 260) { est = 'espera'; relogio = 0; }
      else if (relogio <= 0 || d < saida - 130) { balao(chefe, d < saida - 130 ? 'Eu falei para trás!' : 'Perdi a paciência.', 2.5, 0); irrita(); }
      return;
    }
    if (chefe.caido) { if (g.some(ve)) irrita(); return; }
    if (eu.caido || G.evento || G.fala || relogio > 0) return;
    if (est === 'espera') {
      const viu = g.find(ve); if (!viu) return;
      if (conhecido()) { est = 'pago'; balao(chefe, G.fama('bandidos') >= 0.15 ? 'É dos nossos. Deixa passar.' : 'Tem o nó no pulso. Passa.', 3, 0); return; }
      est = 'chama'; relogio = 0; saida = 0; balao(viu, viu === chefe ? 'Para aí!' : 'Chefe! Gente na estrada!', 2.5, 0); som.alerta();
    }
    if (est === 'chama') {   // cercam andando: dá tempo de voltar ou de correr
      saida += dt;
      const lados = [[95, 10], [-130, 60], [150, 80], [40, -170], [-70, -140]], a = Math.atan2(chefe.y - eu.y, chefe.x - eu.x);
      g.forEach(b => { const k = bando.indexOf(b), [x, y] = b === chefe ? [Math.cos(a) * 95, Math.sin(a) * 70] : lados[k]; b.alvo = { x: eu.x + x, y: eu.y + y }; b.espera = 9; b.dorme = false; });
      if (dist(chefe, eu) < 125) return conversa();
      if (saida > 5 && eu.correndo && dist(chefe, eu) > 260) { if (d < 700) { balao(chefe, 'Pega! Não deixa passar!', 2.5, 0); irrita(); } else est = 'espera', relogio = 8; }
      else if (dist(chefe, eu) > 1000) { est = 'espera'; relogio = 5; g.forEach(b => { b.alvo = { ...b.casa }; }); }
    }
  }
  function caiu(o, por) {
    if (o.grupo === 'pedagio' && est !== 'briga') irrita();
    if (o !== cascalho && !(o.grupo === 'covil' && covil.every(b => b.caido))) return;
    if (covil.every(b => b.caido || b.oculto)) { E().covil = G.dia + 12; for (const t of E().t) t.livre = Math.max(t.livre, G.dia + 12); }   // sem covil, as estradas ficam livres por uns dias
  }

  // ---------- a patrulha da Ferrugem na estrada do Forte ----------
  const patrulha = ['lanca', 'espada'].map((arma, i) => C.npc('Patrulha do Forte', 'andarilho', LUGARES_NOVOS.forte.x - 500 - i * 80, LUGARES_NOVOS.forte.y + 400, { usa: 'guarda', alcance: 110, roupa: C.ROUPA_FERRUGEM, n: 6 + i, guarda: true, vidaMax: 2.6, equilMax: 1.7, equil: 1.7, corpo: C.corpoDeGuarda(arma, 'capacete') }));
  gente.push(...patrulha);
  const ROTA = [ESTRADAS_NOVAS[0], ESTRADAS_NOVAS[8]].map(e => { let s = 0; return e.pts.map((p, i) => { if (i) s += Math.hypot(p[0] - e.pts[i - 1][0], p[1] - e.pts[i - 1][1]); return [p[0], p[1], s]; }); });
  const lugar = (L, s) => { let i = 1; while (i < L.length - 1 && L[i][2] < s) i++; const a = L[i - 1], b = L[i], k = Math.max(0, Math.min(1, (s - a[2]) / Math.max(1, b[2] - a[2]))); return { x: a[0] + (b[0] - a[0]) * k, y: a[1] + (b[1] - a[1]) * k }; };
  function passoPatrulha() {   // uma dupla só: anda na estrada mais perto de você, sempre no mesmo lugar para a mesma hora
    const L = ROTA[eu.y > LUGARES_NOVOS.forte.y + 2500 ? 1 : 0], fim = L[L.length - 1][2], t = segundos(C.agoraMin()), volta = 9000, base = Math.floor(fim / volta);
    let m = null, md = 1e9;
    for (let k = 0; k <= base; k++) { const f = (t * 40 + k * 3100) % (2 * volta), s = Math.min(fim, k * volta + (f < volta ? f : 2 * volta - f)), p = lugar(L, s), d = Math.hypot(p.x - eu.x, p.y - eu.y); if (d < md) { md = d; m = s; } }
    const tr = PEDAGIOS.find((q, k) => E().t[k].dono === 'ferrugem' && Math.hypot(q.x - eu.x, q.y - eu.y) < 3600);   // trecho tomado pela Ferrugem: a dupla fica ali
    patrulha.forEach((gd, i) => {
      const p = tr ? { x: tr.x + tr.nx * (i ? -90 : 90), y: tr.y + tr.ny * (i ? -90 : 90) } : lugar(L, Math.max(0, m - i * 85)); gd.oculto = !tr && md > 3600; gd.posto = { x: p.x + 20, y: p.y + (i ? 36 : -30), ang: 0 }; gd.ritmo = 2;
      if (Math.hypot(gd.x - eu.x, gd.y - eu.y) > 2200 && Math.hypot(gd.posto.x - gd.x, gd.posto.y - gd.y) > 200) { gd.x = gd.posto.x; gd.y = gd.posto.y; }
    });
  }
  function passo(dt) { passoBando(dt); passoPatrulha(); presoChama(dt); }
  function boato() {   // o que se fala da estrada, sem mandar ninguém para lá
    if (C.preso() && R() < 0.35) return ['O bando do sul levou um carregador da Guilda, com caravana e tudo. Pediram resgate.', 'A Guilda respondeu que carregador tem muito.'];
    if (E().covil > G.dia) return ['Faz dias que ninguém cobra nada na estrada do sul.', 'Alguém entrou no covil do Cascalho e saiu andando. Dizem.'];
    if (E().t.some(t => t.dono === 'ferrugem') && R() < 0.6) return ['A Ferrugem fincou bandeira num pedaço da estrada do sul.', 'Não cobram nada. Só olham a sua mochila com muita calma.'];
    const i = E().t.findIndex(t => t.dono === 'bando' && t.f > 0.8 && t.livre <= G.dia);
    return i >= 0 ? ['A estrada do sul tem dono. Quem paga leva um cordão vermelho no pulso.', 'E quem não paga volta sem mochila. Mas de noite eles enxergam pouco.'] : null;
  }
  return { comeca, passo, dia, caiu, deles, tira, bateu, boato, jaula, patrulha, bando, covil, est: () => est, onde: () => onde };
}
