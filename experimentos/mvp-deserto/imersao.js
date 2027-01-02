// Rahal, mini jogo: v58, a imersão. O que o mundo faz para você sentir o lugar sem uma caixa de texto: o chão soa diferente,
// as pessoas entram pela porta, reparam em você e se escondem da tempestade, o vento balança as folhas e o corpo dá sinais.
import { regiaoEm } from './regioes.js?v=93';
import { naLaje } from './terras.js?v=93';
import { segundos } from './relogio.js?v=93';

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

export function criaImersao(C) {
  const { G, M, IMG, eu, R, entre, dist, som, balao, naTela, casaEm, anda, move } = C;

  // ---------- 3. o chão embaixo do pé ----------
  const CHAO_REG = { cinzas: 'cinza', verde: 'mato', canions: 'pedra' };
  const CINZENTO = [120, 112, 104];
  function chaoEm(x, y, sub) {   // { tipo, cor da poeira, cor da pegada (null = não marca) }
    const casa = casaEm(x, y);
    if (casa) return casa.rocha || casa.mina ? { tipo: 'pedra', po: CINZENTO, marca: null } : { tipo: 'tabua', po: null, marca: null };
    if (sub) return { tipo: 'pedra', po: CINZENTO, marca: null };
    if (C.noSal(x, y)) return { tipo: 'sal', po: [228, 226, 214], marca: 'sal' };
    if (naLaje(x, y) || C.naFenda(x, y)) return { tipo: 'pedra', po: CINZENTO, marca: null };
    const r = regiaoEm(x, y, 0.97), tipo = r && CHAO_REG[r.id] || 'areia';
    return { tipo, po: r ? r.t[4] : null, marca: tipo === 'pedra' ? null : r ? r.t : 'areia' };
  }

  // ---------- 4. quem vai para casa entra pela porta ----------
  const VAO = { galpao: -65, casa_chapa: 67, casa_sobrado: 80, casa_barro: -97 };
  const azul = M.coisas.find(c => c.nome === 'porta_azul');
  const portas = M.coisas.filter(c => c.nome in VAO).map(c => ({ x: c.x + VAO[c.nome], y: c.y + (c.caixas ? Math.max(...c.caixas.map(b => b[1] + b[3])) + 12 : 84) })).filter(p => !azul || Math.hypot(p.x - azul.x, p.y - azul.y) > 80);
  const aPorta = (p, fora = null) => { let m = null, md = 1e9; for (const q of portas) { const d = dist(p, q); if (q !== fora && d < md) { md = d; m = q; } } return m; };
  const some = p => { p.oculto = true; p.indo = null; p.vx = p.vy = 0; p.anda = false; C.calou(p); };
  // anda na direção pedida; se bateu numa parede, contorna por um instante para um lado e, se não der, para o outro
  function ruma(p, dx, dy, vel, dt) {
    const d = Math.hypot(dx, dy) || 1, x0 = p.x, y0 = p.y; let ux = dx / d, uy = dy / d;
    if (p.contorna > 0) { p.contorna -= dt; [ux, uy] = [-uy * p.lado * 0.94 + ux * 0.2, ux * p.lado * 0.94 + uy * 0.2]; }
    anda(p, ux * vel, uy * vel * 0.78, dt); move(p, dt);
    p.presoT = Math.hypot(p.x - x0, p.y - y0) < vel * dt * 0.35 ? (p.presoT || 0) + dt : Math.max(0, (p.presoT || 0) - dt * 0.5);
    if (p.presoT > 0.35) { p.lado = p.contorna > 0 ? -(p.lado || 1) : (p.lado || (R() < 0.5 ? 1 : -1)); p.contorna = entre(1.1, 2.4); p.presoT = 0; }
  }
  // leva p para dentro (fora = é hora de estar em casa) ou de volta para a rua. Devolve true enquanto manda nele.
  // pula: o relógio saltou (dormiu, carregou um save): ninguém precisa andar, já está onde devia.
  function recolhe(p, fora, dt, { porta = null, vel = 62, posto = false, via = null } = {}) {
    if (posto && !p.posto) p.posto = { x: p.x, y: p.y };
    if (fora) {
      p.volta = false;
      if (p.oculto) return true;
      if (pula || !naTela(p) || !!p.sub !== !!eu.sub) { some(p); return true; }
      if (C.falando(p)) { anda(p, 0, 0, dt); move(p, dt); return true; }
      if (!p.indo) { p.indo = porta || aPorta(p); p.indoT = 0; p.via = via ? via.slice() : []; if (!p.indo) { some(p); return true; } }
      p.indoT += dt;
      const alvo = p.via[0] || p.indo, dx = alvo.x - p.x, dy = alvo.y - p.y;
      if (p.via[0]) { if (Math.hypot(dx, dy) < 16) p.via.shift(); }
      else if (Math.abs(dx) < 26 && Math.abs(dy) < 34) { if (!p.sub) som.em(p.x).porta(); some(p); return true; }
      if (p.indoT > 26 && !porta) { p.indo = aPorta(p, p.indo); p.indoT = 0; }   // não achou o caminho: tenta outra porta
      if (p.indoT > 20 && porta) { some(p); return true; }
      ruma(p, dx, dy, vel, dt);
      return true;
    }
    p.indo = null;
    if (p.oculto) {
      p.oculto = false; p.alvo = null; p.espera = 0;
      const q = porta || aPorta(p);
      if (posto && (pula || !naTela(p.posto) || !!p.sub !== !!eu.sub)) { p.x = p.posto.x; p.y = p.posto.y; p.volta = false; }
      else if (q && !pula) { p.x = q.x; p.y = q.y + (p.sub ? -20 : 10); p.volta = posto; if (naTela(p) && !p.sub) som.em(p.x).porta(); }
    }
    if (p.volta) {   // do lado de fora da porta até o lugar de trabalho
      if (p.volta === true) p.volta = via ? [...via].reverse() : []; const alvo = p.volta[0] || p.posto, dx = alvo.x - p.x, dy = alvo.y - p.y, d = Math.hypot(dx, dy); p.voltaT = (p.voltaT || 0) + dt;
      if (p.volta.length && d < 16) p.volta.shift();
      else if (d < 12 || p.voltaT > 20 || !naTela(p) && !naTela(p.posto)) { p.x = p.posto.x; p.y = p.posto.y; p.volta = false; p.voltaT = 0; anda(p, 0, 0, dt); p.anda = false; return false; }
      ruma(p, dx, dy, vel, dt); return true;
    }
    return false;
  }

  // ---------- 6. as pessoas reparam em você ----------
  // Nenhuma frase manda fazer nada: é o que se diz olhando alguém passar.
  const REPARO = {
    sangue: ['Isso aí está feio.', 'Tá pingando sangue...', 'Credo. Olha o estado.', 'Quem fez isso?', 'Deixou um rastro até aqui.', 'Já vi gente andar menos com menos.'],
    ferido: ['Mal para em pé.', 'Passou por poucas e boas, hein.', 'O deserto mastigou esse aí.', 'Que surra...', 'Tá mais pra lá do que pra cá.'],
    marca: ['Essa cicatriz tem história.', 'Quem te riscou assim?', 'Isso no seu rosto... foi lâmina?', 'Já vi marca parecida. O outro não contou.', 'Cara de quem voltou.'],
    trapo: ['Pé no chão, nessa areia...', 'Esse trapo é da pedreira. Eu conheço.', 'Sem camisa nesse sol?', 'Roupa de preso. Sei não.', 'Coitado de quem chega assim.'],
    armadura: ['Olha o ferro que anda por aí.', 'Isso custou caro.', 'Vai pra guerra?', 'Quanta chapa. Deve cozinhar lá dentro.'],
    rasteja: ['Eu tô te vendo, viu.', 'Perdeu alguma coisa no chão?', 'Que jeito de andar é esse?', 'Hum. Mão no bolso, pessoal.'],
    bom: ['Lá vem gente boa.', 'Ó quem é!', 'Bom te ver de pé.', 'Falaram bem de você hoje.', 'Deu sorte pra rua, passar aqui.'],
    mau: ['...', 'Baixa a voz. Olha quem vem.', 'Não olha. Não olha.', 'Esse aí. Foi esse aí.', 'Fecha a porta.'],
    forte: ['Sai da frente, deixa passar.', 'É quem limpou a estrada.', 'Eu não queria dever nada para esse aí.', 'Olha como anda. Não olha para trás.', 'Dizem que os bandidos mudam de calçada.', 'Endireita as costas, menino. Olha quem vem.'],
    bicho: ['Bicho bonito.', 'Esse come mais que a gente.', 'Ele morde?'],
    noite: ['A essa hora na rua...', 'Noite ruim pra andar.', 'Quem é que anda aí?'],
    poeira: ['Trouxe o deserto inteiro na roupa.', 'Veio de longe, hein.'],
    golpe: ['Opa! Calma!', 'Ei, ei, ei!', 'Tá doido?', 'Guarda isso!', 'Ai, que susto.'],
    ceu: ['Olha o poente!', 'Tá vindo marrom lá do oeste.', 'Pra dentro, pra dentro!', 'Recolhe a roupa!', 'É das grandes.'],
  };
  const usadas = {};
  function frase(k) {   // roda a lista inteira antes de repetir
    const l = REPARO[k]; let u = usadas[k]; if (!u || !u.length) u = usadas[k] = l.map((_, i) => i).sort(() => R() - 0.5);
    return l[u.pop()];
  }
  const grupoDe = p => p.guarda ? 'ferrugem' : p.fendas ? 'fendas' : 'moradores';
  const daPaz = p => !p.inimigo && !p.esco && !p.fera && !p.caido && !p.oculto && p !== eu && !p.preso && p.cativoN === undefined && !p.dorme && !p.contratado && !p.amigo && !p.nosso && !p.carregado && p.estado === 'livre' && !p.alvoLuta && !p.indo && !!p.sub === !!eu.sub;
  const emBriga = () => C.brigando().length > 0;
  function motivo(p) {
    const eq = eu.corpo.eq, rep = G.rep[grupoDe(p)] || 0, tr = eq.tronco && eq.tronco.id;
    if (eu.sangra > 0.2) return 'sangue';
    if (eu.vida < 0.4 || eu.ferida.pernas > 0.55) return 'ferido';
    if (eu.agachado && !p.guarda && C.escuridao() < 0.5) return 'rasteja';
    if (rep < -0.4) return 'mau';
    if (!C.maquina() && (!eq.pes || !tr) && G.dia <= 12) return 'trapo';
    if (C.forte && C.forte() && R() < 0.4) return 'forte';
    if (rep > 0.45 && R() < 0.6) return 'bom';
    if (C.marcado && C.marcado() && R() < 0.35) return 'marca';
    if (tr === 'placas' && R() < 0.5) return 'armadura';
    if (C.temBicho() && R() < 0.4) return 'bicho';
    if (C.escuridao() > 0.8 && R() < 0.5) return 'noite';
    return R() < 0.12 ? 'poeira' : null;
  }
  let repT = 1, falouT = 0;
  function repara(dt) {
    if ((repT -= dt) > 0) return; repT = 0.5;
    if (G.evento || G.fala || G.menu || G.t < falouT || eu.caido || emBriga()) return;
    const l = C.gente().filter(p => daPaz(p) && dist(p, eu) < 300 && G.t > (p.reparou || 0));
    if (!l.length) return;
    const p = l.sort((a, b) => dist(a, eu) - dist(b, eu))[0], m = motivo(p);
    p.reparou = G.t + (m ? entre(200, 380) : entre(25, 60));   // uma reação por pessoa a cada poucos minutos
    if (!m) return;
    falouT = G.t + entre(7, 16); olha(p);
    if (m === 'mau') { G.prosaBar = Math.max(G.prosaBar || 0, 9); falouT = G.t + 12; }   // a conversa em volta para
    if (m === 'sangue' || m === 'mau') som.em(p.x).sussurro();
    let t = frase(m); if (eu.sub && /areia|sol\b/.test(t)) t = frase(m); if (!eu.sub || !/areia|sol\b/.test(t)) balao(p, t, 3, 0.1);   // embaixo da terra ninguém fala do sol
  }
  const olha = p => { if (p.sentado) return; p.ang = C.angDe(eu.x - p.x, eu.y - p.y); p.dir = C.dirDe(p.ang); };
  function golpeNoAr() {   // arma na mão no meio da rua, sem briga: quem está perto recua um passo; o guarda só vira a cabeça
    if (emBriga()) return;
    let disse = G.t < falouT;
    for (const p of C.gente()) if (daPaz(p) && dist(p, eu) < (p.guarda || p.id === 'guardaPF' ? 420 : 190)) {
      olha(p); if (p.guarda || p.id === 'guardaPF' || p.sentado) continue;
      const d = Math.max(1, dist(p, eu)); p.recuo = { ux: (p.x - eu.x) / d, uy: (p.y - eu.y) / d, t: 0.45 };
      if (!disse && G.t > (p.susto || 0)) { disse = true; p.susto = G.t + 40; falouT = G.t + 4; balao(p, frase('golpe'), 2, 0.1); }
    }
  }
  function passoRecuo(dt) {
    for (const p of C.gente()) if (p.recuo) {
      const r = p.recuo, a = p.ang, d = p.dir; r.t -= dt;
      p.vx = r.ux * 105; p.vy = r.uy * 80; move(p, dt); p.ang = a; p.dir = d;
      if (r.t <= 0 || p.oculto || p.caido) { p.recuo = null; p.vx = p.vy = 0; p.anda = false; }
    }
  }

  // ---------- 7. a véspera da tempestade ----------
  let correuT = 0;
  function vespera() { const T = G.tormenta; return T && T.dia === G.dia && G.min < T.em ? clamp(1 - (segundos(T.em) - segundos(G.min)) / 25, 0, 1) : 0; }
  function passoVespera(dt) {
    G.vesp = vespera(); const alvo = Math.max(G.vesp, (G.torm || 0) * 0.6);
    G.amarelo = (G.amarelo || 0) + (alvo - (G.amarelo || 0)) * Math.min(1, dt * 0.5);
    if (alvo <= 0 && G.amarelo < 0.004) G.amarelo = 0;
    if (!(G.vesp > 0.08) || eu.sub) return;
    for (const b of G.aves || []) if (!b.voa) { b.voa = 0.001; b.ux = 1; if (naTela(b)) som.em(b.x).revoada(); }
    if ((avesT -= dt) < 0 && C.escuridao() < 0.5) {   // bandos passam fugindo para o leste
      avesT = entre(1.5, 4); const v = C.vista();
      (G.aves = G.aves || []).push({ x: v.x + entre(-0.1, 0.5) * v.w, y: v.y + entre(0.5, 1.1) * v.h, voa: 0.3, ux: 1.6, p: Array.from({ length: 4 + (R() * 5 | 0) }, () => [entre(-60, 60), entre(-26, 26), R() * 6]) });
      if (R() < 0.5) som.em(v.x + v.w * 0.4).revoada();
    }
    if (G.vesp > 0.25 && G.t > correuT) {   // o Biscoito choraminga e alguém na rua olha para o oeste
      correuT = G.t + entre(7, 11); const cao = C.cao();
      if (cao.dono && !cao.caido && !cao.sub && naTela(cao)) { som.em(cao.x).ganido(); balao(cao, 'Hmmm...', 1.8, 0); }
      const p = C.gente().filter(q => !q.inimigo && !q.fera && !q.oculto && !q.caido && !q.sub && !q.contratado && !q.amigo && q !== eu && !q.nosso && naTela(q) && dist(q, eu) < 700)[0];
      if (p) balao(p, frase('ceu'), 2.8, 0.3);
    }
  }
  let avesT = 0;

  // ---------- 5. onde estou, para o ouvido ----------
  let lugar = ['', 1], lugarT = 0;
  const forja = casaDe('armas'), bar = casaDe('bar');
  function casaDe(id) { return C.CASAS.find(c => c.id === id); }
  function achaLugar() {
    if (eu.sub) {
      const c = casaEm(eu.x, eu.y); if (!c) return ['tunel', 1];
      return c.id === 'bar' ? ['bar', 1] : c.id === 'armas' ? [C.aberto('bento') ? 'forja' : 'casa', 1] : c.id === 'gruta' ? ['gruta', 1] : c.mina ? ['tunel', 0.6] : ['casa', c.rocha ? 0.4 : 1];
    }
    const L = C.LUGAR, d = p => p ? Math.hypot(p.x - eu.x, p.y - eu.y) : 1e9;
    const dB = d(bar.porta), dF = d(forja.porta);
    if (dF < 420 && C.aberto('bento')) return ['forja', 0.55 * (1 - dF / 460)];
    if (dB < 520) return ['bar', 0.6 * (1 - dB / 640)];
    for (const [a, r] of C.aguas) if (d(a) < r) return ['oasis', clamp(1.25 - d(a) / r, 0.15, 1)];
    for (const [k, r] of [['cidade', 1900], ['vila', 1000], ['guilda', 900], ['vilapedra', 900], ['cisterna', 480], ['onibus', 420], ['fendas', 900]]) if (d(L[k]) < r) return ['cidade', clamp(1.3 - d(L[k]) / r, 0.2, 1)];
    if (C.noBranco(eu.x, eu.y)) return ['sal', 1];
    const r = regiaoEm(eu.x, eu.y, 0.97); return r ? [r.id, 1] : ['', 1];
  }
  function ouve(dt) { if ((lugarT -= dt) < 0) { lugarT = 0.4; lugar = achaLugar(); } return lugar; }
  const ecoDaqui = () => { if (!eu.sub) return 0; const c = casaEm(eu.x, eu.y); return !c ? 0.75 : c.id === 'gruta' || c.mina ? 1 : c.rocha ? 0.25 : 0; };

  // ---------- 10. o coração, no ouvido e na mão ----------
  let batT = 0;
  function passoCorpo(dt, para) {
    const k = para || eu.caido || G.evento || G.modo !== 'jogo' ? 0 : clamp((0.36 - eu.vida) / 0.32, 0, 1);
    C.abafa(k * 0.8);
    if (k <= 0) { batT = 0; return; }
    if ((batT -= dt) < 0) { batT = 1.08 - 0.42 * k; if (!C.maquina()) som.coracao(0.35 + 0.55 * k); C.vibra(0.1 + 0.22 * k, 70); }
  }

  // ---------- 8. o corpo e o mundo dão sinal em vez de caixa de texto ----------
  // Na primeira vez (por jogo) ainda vem escrito, para o sinal ter sentido. Depois, só o som e um balão curto.
  function sinal(k, txt, quem, dito, toca, dur = 3.5) {
    G.disse = G.disse || {};
    if (toca) (quem === eu ? som : som.em(quem.x))[toca]();
    if (dito && !quem.caido) balao(quem, dito, 1.9, 0);
    if (!G.disse[k]) { G.disse[k] = 1; C.aviso(txt, dur); return true; }
    return false;
  }
  function anotou() { som.lapis(); G.notaT = 2.8; }   // o diário: um risco de lápis e um caderninho no canto

  // ---------- 12. o vento ----------
  // Os quadros inclinados são feitos uma vez por desenho e guardados; por quadro do jogo é só escolher qual mostrar.
  const COPA = { palmeira: 3.2, arbusto: 0.9, capim_alto: 2.2, arvore: 1.7, arvore2: 1.7 };
  const PANO = { bandeira_bando: 7, bandeira_guilda: 3, bandeira_ferrugem: 3, bandeira_moradores: 3, bandeirola: 3 };
  const QUADROS = new Map(); let pesoV = 0;
  const NIV = [-1, 0, 1, 2, 3, 4], FASES = 6;
  const tela = im => { const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; pesoV += im.width * im.height * 4e-6; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; return [c, g]; };
  // c = { img, ox, oy, d }: a peça pequena, ou a nítida com d pontos do desenho por ponto do mundo
  function inclina(c, n, px) {   // cada linha anda para o lado, mais no alto que no pé
    const [cv, g] = tela(c.img), w = c.img.width, h = c.img.height; let i = 0;
    const desl = y => y >= c.oy ? 0 : Math.round(n * px * c.d * Math.pow((c.oy - y) / c.oy, 1.7));
    while (i < h) { const d = desl(i); let j = i + 1; while (j < h && desl(j) === d) j++; g.drawImage(c.img, 0, i, w, j - i, d, i, w, j - i); i = j; }
    return cv;
  }
  function ondula(c, f, folga) {   // o mastro fica; o pano sobe e desce em onda, mais na ponta
    const [cv, g] = tela(c.img), w = c.img.width, h = c.img.height, x0 = Math.min(w, Math.round(c.ox + (folga + 4) * c.d)), alto = Math.round(c.oy * 0.55);
    g.drawImage(c.img, 0, 0, x0, h, 0, 0, x0, h); g.drawImage(c.img, x0, alto, w - x0, h - alto, x0, alto, w - x0, h - alto);
    for (let x = x0; x < w; x++) { const d = (x - x0) / c.d; g.drawImage(c.img, x, 0, 1, alto, x, Math.round(Math.sin(d * 0.13 - f / FASES * 6.283) * Math.min(4, d * 0.09) * c.d), 1, alto); }
    return cv;
  }
  function estende(c, n) {   // varal: as roupas balançam penduradas na corda; os paus e a bacia ficam
    const [cv, g] = tela(c.img), w = c.img.width, h = c.img.height, a = Math.round(c.ox - 66 * c.d), b = Math.round(c.ox + 64 * c.d), yl = Math.round(c.oy - 70 * c.d), yb = Math.round(c.oy - 22 * c.d);
    g.drawImage(c.img, 0, 0); g.clearRect(a, yl, b - a, yb - yl);
    for (let y = yl; y < yb; y++) g.drawImage(c.img, a, y, b - a, 1, a + Math.round(n * 1.9 * c.d * Math.pow((y - yl) / 40 / c.d, 1.2)), y, b - a, 1);
    return cv;
  }
  // os quadros da peça nítida ficam guardados nela, e vão embora junto quando ela é solta
  const guardado = (c, k, N, faz) => { let q = N ? N.vento : QUADROS.get(c.nome); if (!q) { q = {}; if (N) N.vento = q; else QUADROS.set(c.nome, q); }
    if (!q[k]) { const antes = pesoV; q[k] = faz(N ? { img: N.img, ox: N.px, oy: N.py, d: N.d } : { img: c.img, ox: c.ox, oy: c.oy, d: 1 }); if (N) { N.extra = (N.extra || 0) + pesoV - antes; pesoV = antes; } }
    return q[k]; };
  function forcaVento() { return clamp(0.22 + 0.4 * (G.vesp || 0) + 0.85 * (G.torm || 0), 0, 1); }
  function vento(c, N = null) {   // N: a versão nítida desta peça (nitido.js), se já chegou
    if (eu.sub || !(c.nome in COPA || c.nome in PANO || c.nome === 'varal') || c.usa === 'mural') return (N || c).img;
    const v = forcaVento(), t = G.t;
    if (c.nome in PANO) { const f = Math.floor(t * (3.5 + 7 * v) + c.x * 0.01) % FASES; return guardado(c, 'f' + f, N, q => ondula(q, f, PANO[c.nome])); }
    const s = Math.sin(t * (0.9 + 1.7 * v) + c.x * 0.007 + c.y * 0.004) * 0.7 + Math.sin(t * (2.1 + 2 * v) + c.x * 0.02) * 0.3;
    const n = clamp(Math.round(v * 2.6 - 0.35 + s * (0.55 + 0.9 * v)), -1, 4);
    if (!n) return (N || c).img;
    return guardado(c, n, N, q => c.nome === 'varal' ? estende(q, n) : inclina(q, n, COPA[c.nome]));
  }

  let minA = -1, diaA = -1, pula = false;
  function passo(dt) {   // chamado uma vez por passo, antes de quem usa recolhe
    const salto = (G.dia - diaA) * 1440 + G.min - minA; pula = Math.abs(salto) > 3 || !!G.evento; minA = G.min; diaA = G.dia;
    passoVespera(dt); repara(dt); passoRecuo(dt);
    if (G.notaT > 0) G.notaT -= dt;
  }
  return { daPaz, chaoEm, recolhe, portas, passo, golpeNoAr, ouve, ecoDaqui, passoCorpo, sinal, anotou, vento, frase, REPARO, forcaVento, motivo,
    abriga: () => (G.vesp || 0) > 0.15 || (G.torm || 0) > 0.12, pesoVento: () => pesoV, NIV };
}
