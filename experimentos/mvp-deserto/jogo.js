// Rahal, mini teste no deserto. Experimento fora do jogo, com a arte feita no Blender.
// Dia e noite, fome, sede e sono, mochila e lojas, luta com faca contra bandidos, ferimentos e sangue,
// moradores com rotina, conversas com escolhas, tarefas, mapa de papel e saves com versão.
// Controle de Xbox, teclado e mouse. Nenhum número na tela durante o jogo (só nos menus e no fps, F3).
import { E, A, ligaMouse, lePad, limpa, rotulo } from './entrada.js?v=2';
import { ligaSom, som, ambiente } from './som.js?v=2';
import { MW, MH, LUGAR, montaMundo, empurra, descobre, CEL, GW, GH, entre } from './mundo.js?v=2';
import { ITENS, LOJAS, ICONE, novaMochila, tem, poe as poeItem, tira, lista } from './itens.js?v=2';
import * as SAVE from './salvar.js?v=2';

const $ = id => document.getElementById(id);
const DEV = location.hash.includes('dev');
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const R = Math.random;

// ---------- arte ----------
async function carrega(src) { const i = new Image(); i.src = src; await i.decode(); return i; }
const FOLHAS = { andarilho: '../sprite-detalhado/folha', zuleica: 'arte/zuleica', celeste: 'arte/celeste', bandido: 'arte/bandido' };
const cen = await fetch('arte/cenario.json?v=2').then(r => r.json());
const IMG = {}, FOLHA = {};
await Promise.all([
  ...Object.keys(cen.pecas).map(n => carrega('arte/' + n + '.png?v=2').then(i => (IMG[n] = i))),
  ...Object.entries(FOLHAS).map(async ([n, cam]) => {
    const [info, img] = await Promise.all([fetch(cam + '.json?v=2').then(r => r.json()), carrega(cam + '.png?v=2')]);
    FOLHA[n] = { img, fw: info.quadro[0], fh: info.quadro[1], ox: info.pes[0], oy: info.pes[1], col: Object.fromEntries(info.colunas.map((c, i) => [c, i])) };
  }),
]);
const cor = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const AREIA = cen.areia.map(cor), SAL = cen.sal.map(cor);
$('carregando').textContent = 'Pintando o deserto...';
await new Promise(r => setTimeout(r, 30));
const M = montaMundo(cen, IMG, AREIA, SAL);
$('carregando').remove();

// ---------- tela ----------
const cv = $('tela'), g = cv.getContext('2d');
const TELA = { esc: 2 };
let VW = 960, VH = 540;
const noite = document.createElement('canvas'), ng = noite.getContext('2d');
function ajusta() {
  TELA.esc = Math.max(1, Math.floor(Math.min(innerWidth / 900, innerHeight / 500)));
  VW = Math.floor(innerWidth / TELA.esc); VH = Math.floor(innerHeight / TELA.esc);
  cv.width = VW; cv.height = VH;
  cv.style.width = VW * TELA.esc + 'px'; cv.style.height = VH * TELA.esc + 'px';
  $('palco').style.width = VW * TELA.esc + 'px'; $('palco').style.height = VH * TELA.esc + 'px';
  noite.width = Math.ceil(VW / 4); noite.height = Math.ceil(VH / 4);
  g.imageSmoothingEnabled = false;
}
addEventListener('resize', ajusta); ajusta();
ligaMouse(cv, TELA);
E.aoUsar = ligaSom;

// ---------- direção: 0 = baixo, 1 = baixo-direita ... 7 = baixo-esquerda (as linhas da folha) ----------
const direcao = (dx, dy) => ((Math.round(Math.atan2(dx, dy * 1.6) / (Math.PI / 4)) % 8) + 8) % 8;
const vetor = d => [Math.sin(d * Math.PI / 4), Math.cos(d * Math.PI / 4)];
const dist = (a, b) => Math.hypot(a.x - b.x, (a.y - b.y) * 1.6);

// ---------- pessoas ----------
const pessoa = (nome, folha, x, y, extra = {}) => ({ nome, folha, x, y, dir: 0, ph: 0, anda: false, vida: 1, sangra: 0, acao: null, bloqueando: false, caido: false, oculto: false, ...extra });
const eu = pessoa('eu', 'andarilho', 0, 0, { folego: 1, cansado: false, agachado: false, need: { fome: 0, sede: 0, sono: 0 }, mochila: novaMochila(), alvo: null, quer: null, ultimoPasso: -1 });
const zuleica = pessoa('Zuleica', 'zuleica', LUGAR.onibus.x + 150, LUGAR.onibus.y + 104, { npc: true, usa: 'zuleica', alcance: 120 });
const celeste = pessoa('Dona Celeste', 'celeste', LUGAR.cisterna.x + 160, LUGAR.cisterna.y + 70, { npc: true, usa: 'celeste', alcance: 120,
  rotina: [[LUGAR.cisterna.x + 160, LUGAR.cisterna.y + 70], [LUGAR.cisterna.x - 10, LUGAR.cisterna.y + 70], [LUGAR.cisterna.x + 225, LUGAR.cisterna.y + 10]], prox: 0, espera: 20 });
const AC = LUGAR.acampamento;
const bandidos = [[AC.x - 90, AC.y + 110], [AC.x + 120, AC.y + 130]].map(([x, y], i) =>
  pessoa('bandido', 'bandido', x, y, { inimigo: true, casa: { x, y }, estado: 'ronda', alvo: null, espera: R() * 3, cd: 0, viu: 0, revistado: false, n: i, blTempo: 0 }));
const gente = [eu, zuleica, celeste, ...bandidos];
const porta = { tipo: 'ponto', x: LUGAR.onibus.x + 196, y: LUGAR.onibus.y + 40, usa: 'porta', alcance: 90 };

// ---------- estado ----------
const G = {
  modo: 'inicio', t: 0, min: 7 * 60, dia: 1, amanheceu: 1, fala: null, menu: null, evento: null,
  q: { cantil: 0, ferr: 0, eng: 0 }, tentEng: 0, esteiraGratis: false, caixaPega: false, conversa: { zuleica: 0, celeste: 0 },
  avisou: {}, poeira: [], sangue: [], brilhos: [], areiaVento: [], fps: false, visto: new Uint8Array(GW * GH), espaco: 0,
};
const cam = { x: 0, y: 0 };
// opções: um interruptor para cada efeito, guardadas no navegador
const OPC = Object.assign({ calor: true, tremor: true, vibrar: true, fps: false }, JSON.parse(localStorage.getItem('rahal-mvp-opcoes') || '{}'));
const guardaOpc = () => localStorage.setItem('rahal-mvp-opcoes', JSON.stringify(OPC));
$('fps').classList.toggle('on', OPC.fps);
for (let i = 0; i < 50; i++) G.areiaVento.push({ x: R() * 2000, y: R() * 1200, v: entre(90, 190), c: entre(6, 16) });

function novoJogo() {
  Object.assign(eu, { x: LUGAR.poco.x + 40, y: LUGAR.poco.y + 150, dir: 4, vida: 1, sangra: 0, folego: 1, acao: null, caido: false, agachado: false,
    need: { fome: 0.2, sede: 0.15, sono: 0.1 }, mochila: novaMochila() });
  Object.assign(G, { min: 7 * 60, dia: 1, amanheceu: 1, q: { cantil: 0, ferr: 0, eng: 0 }, tentEng: 0, esteiraGratis: false, caixaPega: false,
    conversa: { zuleica: 0, celeste: 0 }, avisou: {}, sangue: [], visto: new Uint8Array(GW * GH), espaco: 0 });
  for (const m of M.MONTES) m.vazioDia = -1;
  for (const b of bandidos) Object.assign(b, { x: b.casa.x, y: b.casa.y, vida: 1, sangra: 0, caido: false, revistado: false, estado: 'ronda', acao: null });
  M.caixaF.oculto = false;
  cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
}

function aviso(txt, dur = 3.2) {
  $('aviso').textContent = txt; $('aviso').classList.add('on');
  clearTimeout(aviso.t); aviso.t = setTimeout(() => $('aviso').classList.remove('on'), dur * 1000);
}
const hora = () => G.min / 60;
const ehNoite = () => hora() >= 20 || hora() < 5.5;
function escuridao() {   // 0 de dia, perto de 1 no meio da noite
  const h = hora();
  if (h >= 7 && h < 18) return 0;
  if (h >= 18 && h < 21) return (h - 18) / 3;
  if (h >= 21 || h < 4) return 1;
  return 1 - (h - 4) / 3;
}

// ---------- quadro da folha para cada pessoa ----------
function quadroDe(p) {
  if (p.caido) return 'caido';
  const a = p.acao;
  if (a) {
    if (a.t === 'dano') return 'dano';
    if (a.t === 'golpe') {
      const k = a.tempo / a.total, f = a.forte;
      return k < (f ? 0.42 : 0.3) ? 'golpe1' : k < (f ? 0.56 : 0.5) ? 'golpe2' : k < (f ? 0.72 : 0.7) ? 'golpe3' : 'golpe4';
    }
    if (a.t === 'cata' || a.t === 'enfaixa') return 'agachado';
  }
  if (p.bloqueando) return 'bloqueio';
  if (p.agachado) return 'agachado';
  if (p.anda) return 'passo' + (1 + Math.floor(p.ph) % 8);
  return 'parado';
}

// vibração do controle (quando o navegador deixa)
function vibra(forca, ms) {
  if (!OPC.vibrar) return;
  for (const p of navigator.getGamepads ? navigator.getGamepads() : []) {
    const v = p && p.vibrationActuator;
    if (v && v.playEffect) v.playEffect('dual-rumble', { duration: ms, strongMagnitude: forca, weakMagnitude: forca * 0.6 }).catch(() => {});
  }
}

// ---------- luta ----------
function comecaGolpe(p, forte) {
  if (p.acao || p.caido) return false;
  if (p === eu) {
    const custo = forte ? 0.24 : 0.08;
    if (eu.folego < custo) { aviso('Sem fôlego para golpear.', 1.5); return false; }
    eu.folego -= custo; eu.agachado = false;
  }
  p.acao = { t: 'golpe', forte, tempo: 0, total: forte ? 0.72 : 0.44, bateu: false };
  p.bloqueando = false;
  return true;
}
function golpeia(at, forte) {
  const alvos = at === eu ? bandidos : [eu];
  const [vx, vy] = vetor(at.dir);
  let acertou = false;
  for (const o of alvos) {
    if (o.caido || o.oculto) continue;
    const dx = o.x - at.x, dy = (o.y - at.y) * 1.6, d = Math.hypot(dx, dy);
    if (d > 92 || d < 0.01) continue;
    if ((dx * vx + dy * vy) / d < 0.3) continue;            // fora do arco do golpe (uns 70 graus para cada lado)
    if (o.acao && o.acao.t === 'esquiva' && o.acao.tempo < 0.2) continue;
    acertou = true;
    const dif = ((direcao(-dx, -dy / 1.6) - o.dir) % 8 + 8) % 8, deFrente = dif <= 1 || dif >= 7;   // o alvo olha para quem bate
    let dano = (at === eu ? (forte ? 0.3 : 0.15) : (forte ? 0.24 : 0.12)), corta = true;
    if (o.bloqueando && deFrente) {
      dano *= forte ? 0.45 : 0.1; corta = forte;
      som.bloqueio();
      if (!forte) { at.acao.total = Math.min(at.acao.total, at.acao.tempo + 0.25); continue; }
    }
    o.vida -= dano;
    if (corta) o.sangra = clamp(o.sangra + (forte ? 0.3 : 0.17), 0, 1);
    o.bloqueando = false;
    o.acao = { t: 'dano', tempo: 0, total: forte ? 0.4 : 0.26 };
    const emp = forte ? 34 : 16;
    o.x += dx / d * emp; o.y += dy / d * emp / 1.6;
    empurra(o, M.coisas, gente);
    som.acerto();
    for (let i = 0; i < (forte ? 10 : 6); i++) G.poeira.push({ x: o.x + entre(-8, 8), y: o.y - entre(60, 110), vx: dx / d * entre(20, 90), vy: entre(-60, 10), t: 0, v: entre(0.3, 0.6), tam: 2, c: [150, 30, 24], cai: true });
    if (o === eu) { G.tremor = forte ? 0.3 : 0.18; vibra(forte ? 0.8 : 0.5, 120); }
    if (o.vida <= 0) derruba(o, at);
  }
  if (!acertou) som.vento_golpe();
}
function derruba(o, por) {
  o.vida = 0; o.caido = true; o.acao = null; o.bloqueando = false;
  if (o === eu) {
    som.desmaio();
    comecaEvento('nocaute', { por: por && por.inimigo ? 'bandido' : 'corpo' });
  } else {
    som.grito(); o.estado = 'caido'; o.viu = 0;
    if (bandidos.every(b => b.caido)) aviso('O acampamento fica em silêncio.', 3.5);
    else aviso('O bandido cai e não levanta.', 2.5);
  }
}
function passoAcao(p, dt) {
  const a = p.acao;
  if (!a || a.t === 'cata' || a.t === 'enfaixa') return;   // esses dois contam o tempo em passoJogador
  a.tempo += dt;
  if (a.t === 'golpe') {
    const hit = a.total * (a.forte ? 0.46 : 0.34);
    if (!a.bateu && a.tempo >= hit) { a.bateu = true; golpeia(p, a.forte); }
    if (a.tempo >= a.total) p.acao = null;
  } else if (a.t === 'dano') {
    if (a.tempo >= a.total) p.acao = null;
  } else if (a.t === 'esquiva') {
    const k = a.tempo < 0.24 ? 1 : 0;
    p.x += a.dx * 360 * dt * k; p.y += a.dy * 360 * 0.78 * dt * k;
    empurra(p, M.coisas, gente);
    if (a.tempo >= 0.34) p.acao = null;
  }
}
function sangramento(p, dt) {
  if (p.caido || p.sangra <= 0) return;
  p.vida -= p.sangra * 0.022 * dt;
  p.sangra = Math.max(0, p.sangra - 0.006 * dt);
  if (R() < p.sangra * 3 * dt) G.sangue.push({ x: p.x + entre(-10, 10), y: p.y + entre(-3, 3), t: 0, tam: 1 + (R() * 3 | 0) });
  if (G.sangue.length > 260) G.sangue.shift();
  if (p.vida <= 0) derruba(p, null);
}

// ---------- bandidos ----------
function passoBandido(b, dt) {
  if (b.caido) return;
  passoAcao(b, dt);
  sangramento(b, dt);
  if (b.caido) return;
  b.cd -= dt; b.viu = Math.max(0, b.viu - dt);
  if (b.blTempo > 0) { b.blTempo -= dt; b.bloqueando = b.blTempo > 0 && !b.acao; }
  const d = dist(b, eu), noite = escuridao() > 0.55;
  const fogo = M.fogueira, lugarFogo = { x: fogo.x + (b.n ? 60 : -60), y: fogo.y + 30 };
  const anda = (alvo, vel) => {
    const dx = alvo.x - b.x, dy = alvo.y - b.y, dd = Math.hypot(dx, dy);
    if (dd < 6) { b.anda = false; return true; }
    b.x += dx / dd * vel * dt; b.y += dy / dd * vel * 0.78 * dt;
    empurra(b, M.coisas, gente);
    b.dir = direcao(dx, dy); b.anda = true; b.ph += dt * vel / 9;
    return false;
  };
  if (b.acao && b.acao.t !== 'golpe') { b.anda = false; return; }
  // vê o jogador? Enxerga mais longe de dia e quem está com o lampião aceso no escuro
  if (b.estado !== 'persegue' && b.estado !== 'foge' && !eu.caido && !G.evento) {
    let visao = noite ? 250 : 470;
    if (eu.agachado) visao *= 0.5;
    if (eu.mochila.lampiaoAceso && escuridao() > 0.3) visao *= 2;
    if (eu.correndo) visao *= 1.25;
    const [vx, vy] = vetor(b.dir), olha = ((eu.x - b.x) * vx + (eu.y - b.y) * 1.6 * vy) / Math.max(d, 1);
    if (d < visao && (olha > -0.2 || d < 150)) {
      b.estado = 'persegue'; b.viu = 1.4; som.alerta();
      for (const o of bandidos) if (o !== b && !o.caido && dist(o, b) < 600 && o.estado !== 'persegue') { o.estado = 'persegue'; o.viu = 1.4; }
      if (!G.avisou.bandido) { G.avisou.bandido = 1; aviso('Te viram! Golpe, bloqueio e esquiva: veja os Controles na pausa.', 4.5); }
    }
  }
  if (b.estado === 'persegue') {
    if (eu.caido || G.evento || Math.hypot(eu.x - b.casa.x, eu.y - b.casa.y) > 1400) { b.estado = 'volta'; return; }
    if (b.vida < 0.25) { b.estado = 'foge'; aviso('O bandido foge mancando.', 2); return; }
    b.dir = direcao(eu.x - b.x, eu.y - b.y);
    // tenta bloquear quando vê o golpe vindo
    if (eu.acao && eu.acao.t === 'golpe' && eu.acao.tempo < 0.06 && d < 130 && !b.acao && b.blTempo <= 0 && R() < 0.35) b.blTempo = 0.6;
    if (b.acao) { b.anda = false; return; }
    if (d > 70) { if (b.blTempo <= 0) anda(eu, d > 260 ? 100 : 86); else b.anda = false; }
    else { b.anda = false; if (b.cd <= 0 && b.blTempo <= 0) { comecaGolpe(b, R() < 0.3); b.cd = 1.0 + R() * 0.9; } }
  } else if (b.estado === 'foge' || b.estado === 'volta') {
    if (anda(b.casa, b.estado === 'foge' ? 110 : 70)) b.estado = 'ronda';
  } else {   // ronda de dia, perto da fogueira à noite; sara devagar em casa
    b.vida = Math.min(1, b.vida + 0.01 * dt);
    if (noite) { if (anda(lugarFogo, 50)) { b.dir = direcao(fogo.x - b.x, fogo.y - b.y); } return; }
    b.espera -= dt;
    if (!b.alvo || b.espera <= 0) { const a = R() * 6.28, rr = R() * 280; b.alvo = { x: b.casa.x + Math.cos(a) * rr, y: b.casa.y + Math.sin(a) * rr * 0.6 }; b.espera = 4 + R() * 4; }
    if (anda(b.alvo, 42)) b.alvo = null;
  }
}

// ---------- o Rastejante: um bicho enorme debaixo da areia, em volta da ossada ----------
// Caça pela vibração: correr chama, andar chama devagar, ficar parado ou agachado faz ele perder o rastro.
const BICHO = { x: LUGAR.ossada.x, y: LUGAR.ossada.y, estado: 'dorme', t: 0, perdido: 0, rastro: null, bote: 0, ronco: 0 };
const TERRITORIO = 1050;
function passoBicho(dt) {
  const B = BICHO, O = LUGAR.ossada;
  const dentro = Math.hypot(eu.x - O.x, (eu.y - O.y) * 1.3) < TERRITORIO && !eu.caido;
  const vib = !dentro ? 0 : eu.correndo ? 1 : eu.anda && !eu.agachado ? 0.35 : 0;
  if (dentro && !G.avisou.bicho) { G.avisou.bicho = 1; aviso('A areia aqui treme de vez em quando. Melhor não correr.', 4); }
  B.ronco -= dt;
  if (B.estado === 'dorme') {
    const dx = O.x - B.x, dy = O.y - B.y, d = Math.hypot(dx, dy);
    if (d > 5) { B.x += dx / d * 60 * dt; B.y += dy / d * 60 * dt; }
    if (vib && R() < vib * 0.9 * dt) {
      B.estado = 'caca'; B.perdido = 0; B.rastro = { x: eu.x, y: eu.y };
      if (Math.hypot(B.x - eu.x, B.y - eu.y) < 400) { const a = R() * 6.28; B.x = eu.x + Math.cos(a) * 650; B.y = eu.y + Math.sin(a) * 400; }
      som.ronco(); G.tremor = 0.35;
      if (!G.avisou.bichoViu) { G.avisou.bichoViu = 1; aviso('O chão treme. Algo grande vem por baixo da areia. Fique parado ou fuja da ossada!', 4.5); }
    }
    return;
  }
  if (B.estado === 'caca') {
    if (vib) { B.rastro = { x: eu.x, y: eu.y }; B.perdido = 0; } else B.perdido += dt;
    if (!dentro || B.perdido > 4) { B.estado = 'dorme'; if (dentro) aviso('O tremor passa. Ele perdeu o seu rastro.', 3); return; }
    const dx = B.rastro.x - B.x, dy = B.rastro.y - B.y, d = Math.hypot(dx, dy);
    if (d > 8) { const v = 118; B.x += dx / d * v * dt; B.y += dy / d * v * 0.8 * dt; }
    if (B.ronco <= 0) { B.ronco = 1.6; som.ronco(); }
    if (R() < 0.7) G.poeira.push({ x: B.x + entre(-40, 40), y: B.y + entre(-8, 8), vx: entre(-30, 30), vy: entre(-70, -30), t: 0, v: entre(0.5, 0.9), tam: 2 + (R() * 3 | 0), c: AREIA[R() < 0.5 ? 3 : 4] });
    if (Math.hypot(eu.x - B.x, (eu.y - B.y) * 1.4) < 70) { B.estado = 'bote'; B.t = 0; G.tremor = 0.5; }
  } else if (B.estado === 'bote') {
    B.t += dt;
    if (B.t > 0.65 && !B.bote) {
      B.bote = 1; som.erupcao(); G.tremor = 0.6; vibra(1, 400);
      for (let i = 0; i < 70; i++) G.poeira.push({ x: B.x + entre(-50, 50), y: B.y + entre(-10, 10), vx: entre(-160, 160), vy: entre(-320, -80), t: 0, v: entre(0.6, 1.3), tam: 2 + (R() * 4 | 0), c: AREIA[1 + (R() * 4 | 0)], cai: true });
      const dx = eu.x - B.x, dy = (eu.y - B.y) * 1.4, d = Math.hypot(dx, dy) || 1;
      if (d < 120 && !(eu.acao && eu.acao.t === 'esquiva' && eu.acao.tempo < 0.2)) {
        eu.vida -= 0.4; eu.acao = { t: 'dano', tempo: 0, total: 0.6 }; eu.sangra = clamp(eu.sangra + 0.2, 0, 1);
        eu.x += dx / d * 130; eu.y += dy / d * 90; empurra(eu, M.coisas, gente);
        if (eu.vida <= 0) derruba(eu, null);
      }
    }
    if (B.t > 1.6) { B.bote = 0; B.estado = 'caca'; B.perdido = 1.5; const a = R() * 6.28; B.x += Math.cos(a) * 300; B.y += Math.sin(a) * 200; }
  }
}
function elipse(x, y, rx, ry, c) {   // elipse em pixel, linha por linha, sem borda borrada
  g.fillStyle = typeof c === 'string' ? c : `rgb(${c.join(',')})`;
  const r2 = Math.max(1, Math.round(ry));
  for (let dy = -r2; dy <= r2; dy++) {
    const w = Math.round(rx * Math.sqrt(Math.max(0, 1 - (dy * dy) / (ry * ry))));
    if (w > 0) g.fillRect(Math.round(x) - w, Math.round(y) + dy, w * 2, 1);
  }
}
function desenhaBicho() {   // um monte de areia que anda: lado claro em cima, sombra embaixo, e a boca no bote
  const B = BICHO;
  if (B.estado === 'dorme') return;
  B.trilha = B.trilha || [];
  if (!B.trilha.length || Math.hypot(B.x - B.trilha[B.trilha.length - 1].x, B.y - B.trilha[B.trilha.length - 1].y) > 18) B.trilha.push({ x: B.x, y: B.y, t: G.t });
  B.trilha = B.trilha.filter(p => G.t - p.t < 3);
  for (const p of B.trilha) {   // areia revirada atrás dele
    const k = 1 - (G.t - p.t) / 3;
    elipse(p.x, p.y + 4, 30 * k, 7 * k, AREIA[1]);
    elipse(p.x - 3, p.y + 2, 24 * k, 4 * k, AREIA[3]);
  }
  const k = B.estado === 'bote' ? 1 + Math.min(1, B.t / 0.65) * 0.5 : 1, on = Math.round(Math.sin(G.t * 10) * 2);
  const x = B.x, y = B.y;
  elipse(x + 4, y + 6, (66 + on) * k, (20 + on / 2) * k, AREIA[0]);
  elipse(x, y, (62 + on) * k, (19 + on / 2) * k, AREIA[1]);
  elipse(x - 4, y - 4, (50 + on) * k, (14 + on / 2) * k, AREIA[2]);
  elipse(x - 12, y - 7, 30 * k, 7 * k, AREIA[3]);
  elipse(x - 18, y - 9, 14 * k, 3 * k, AREIA[4]);
  if (B.estado === 'bote' && B.t > 0.55 && B.t < 1.3) {
    elipse(x, y - 4, 42, 16, [40, 22, 16]);
    elipse(x, y - 2, 30, 10, [18, 10, 8]);
    g.fillStyle = '#e8dcc4';
    for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283; g.fillRect(Math.round(x + Math.cos(a) * 36) - 2, Math.round(y - 4 + Math.sin(a) * 13) - 4, 4, 8); }
  }
}

// ---------- moradores com rotina ----------
function passoMoradores(dt) {
  const aberto = hora() >= 6 && hora() < 20;
  for (const n of [zuleica, celeste]) {
    if (n.oculto !== !aberto) { n.oculto = !aberto; if (G.fala && G.fala.quem.includes(n.nome) && !aberto) fechaFala(); }
  }
  // a Dona Celeste vai e volta entre a barraca, a torneira e os caixotes
  const c = celeste;
  if (!c.oculto && !G.fala && !(G.menu && G.menu.loja === 'celeste')) {
    const [tx, ty] = c.rotina[c.prox], dx = tx - c.x, dy = ty - c.y, d = Math.hypot(dx, dy);
    if (d > 4) { c.x += dx / d * 40 * dt; c.y += dy / d * 40 * 0.78 * dt; c.dir = direcao(dx, dy); c.anda = true; c.ph += dt * 4.6; }
    else { c.anda = false; c.espera -= dt; if (c.espera <= 0) { c.prox = (c.prox + 1) % c.rotina.length; c.espera = 25 + R() * 30; } }
  } else c.anda = false;
  for (const n of [zuleica, celeste]) if (!n.anda && !n.oculto && Math.hypot(eu.x - n.x, eu.y - n.y) < 380) n.dir = direcao(eu.x - n.x, eu.y - n.y);
}

// ---------- o que dá para fazer por perto ----------
function interativos() {
  const l = [];
  for (const c of M.coisas) if (c.usa && !c.oculto && !(c.usa === 'sucata' && c.vazioDia >= 0)) l.push(c);
  for (const n of [zuleica, celeste]) if (!n.oculto) l.push(n);
  if (zuleica.oculto) l.push(porta);
  for (const b of bandidos) if (b.caido && !b.revistado) l.push({ ...b, usa: 'revistar', alcance: 95, ref: b });
  return l;
}
function pertoDe() {
  let melhor = null, md = 1e9;
  for (const c of interativos()) {
    const d = Math.hypot(c.x - eu.x, (c.y - eu.y) * 1.6);
    if (d < c.alcance && d < md) { md = d; melhor = c; }
  }
  return melhor;
}
function textoDica(c) {
  const m = eu.mochila, encher = tem(m, 'cantil') && m.agua < 4;
  switch (c.usa) {
    case 'poco': return encher ? 'Beber e encher o cantil' : 'Beber água do poço';
    case 'torneira': return encher ? 'Beber e encher o cantil' : 'Beber água da torneira';
    case 'sucata': return 'Catar sucata';
    case 'esteira': return 'Dormir na esteira';
    case 'ferramentas': return 'Pegar a caixa de ferramentas';
    case 'zuleica': return 'Falar com a Zuleica';
    case 'celeste': return 'Falar com a Dona Celeste';
    case 'porta': return 'Bater na porta do ônibus';
    case 'revistar': return 'Revistar o bandido';
  }
  return '';
}
function usa(c) {
  const m = eu.mochila;
  if (c.usa === 'poco' || c.usa === 'torneira') {
    eu.need.sede = 0; G.avisou.sede = 0; som.bebe();
    const encheu = tem(m, 'cantil') && m.agua < 4; if (encheu) m.agua = 4;
    aviso(encheu ? 'Você bebe e enche o cantil até a boca.' : 'Você bebe até a garganta parar de arder.');
  } else if (c.usa === 'sucata') eu.acao = { t: 'cata', c, tempo: 0, total: 1.5 };
  else if (c.usa === 'esteira') dormirNaEsteira();
  else if (c.usa === 'ferramentas') {
    poeItem(m, 'ferramentas'); c.oculto = true; G.caixaPega = true; som.achou();
    aviso(G.q.ferr ? 'A caixa da Zuleica! Agora é levar de volta inteira.' : 'Uma caixa de ferramentas vermelha. Alguém deve sentir falta.');
  } else if (c.usa === 'zuleica') falaZuleica();
  else if (c.usa === 'celeste') falaCeleste();
  else if (c.usa === 'porta') abreFala('Zuleica, lá de dentro', ['Tá fechado! Volta quando o sol nascer.']);
  else if (c.usa === 'revistar') {
    const b = c.ref; b.revistado = true;
    const n = 4 + (R() * 3 | 0); m.sucata += n; poeItem(m, 'trapos'); if (b.n === 0) poeItem(m, 'carne');
    som.moeda(); aviso('Nos bolsos dele: sucata e trapos' + (b.n === 0 ? ', e um pedaço de carne seca.' : '.'));
  }
}
function catou(c) {
  const m = eu.mochila; c.vazioDia = G.dia;
  const n = R() < 0.35 ? 2 : 1; m.sucata += n;
  const extra = [];
  if (G.q.eng === 1 && !tem(m, 'engrenagem') && (R() < 0.4 || ++G.tentEng >= 3)) { poeItem(m, 'engrenagem'); extra.push('uma engrenagem inteira'); }
  else if (R() < 0.15) { poeItem(m, 'trapos'); extra.push('uns trapos'); }
  else if (R() < 0.1) { poeItem(m, 'tamaras'); extra.push('um saquinho de tâmaras'); }
  som.achou();
  aviso('No meio da ferrugem: ' + (n > 1 ? 'um bom punhado de sucata' : 'um pedaço de sucata') + (extra.length ? ' e ' + extra.join(' e ') : '') + '.');
  for (let i = 0; i < 10; i++) G.brilhos.push({ x: c.x + entre(-30, 30), y: c.y - entre(20, 60), t: 0, v: entre(0.4, 0.8) });
}

// ---------- conversas com escolhas e tarefas ----------
const PROSA = {
  zuleica: [
    ['Tá vendo a Ferrugem lá longe, aquela torre torta? Dizem que ainda tem gente lá dentro.', 'Eu não vou. Quem vai, volta mudado.'],
    ['Os bandidos do leste não são más pessoas. São pessoas com fome. Dá no mesmo, quando te pegam.'],
    ['Esse ônibus andava, sabia? Meu pai dirigia. Hoje anda só o vento por dentro.'],
  ],
  celeste: [
    ['A água daqui vem de fundo, de muito fundo. Tem gosto de ferro e de antigamente.'],
    ['Aquela ossada no sul era de um bicho que andava no céu. Meu avô jurava.', 'Eu acredito em metade.'],
    ['À noite, fica na luz dos lampiões. No escuro, o deserto tem dono.'],
    ['Perto da ossada o chão treme. Tem coisa grande lá embaixo, que sente o passo de quem corre.', 'Se tremer, fica quietinho. Ou corre para longe dali, e reza.'],
  ],
};
function falaZuleica() {
  const q = G.q, m = eu.mochila, lin = [];
  if (q.cantil === 0) { lin.push('Água do poço é de graça. O resto se paga.', 'Me traz cinco pedaços de sucata e eu te dou um cantil. Tem monte de ferro velho espalhado pelas dunas.'); q.cantil = 1; novaTarefa('O cantil da Zuleica'); }
  else if (q.cantil === 1) lin.push(m.sucata >= 5 ? 'Esse barulho na sua mochila é sucata?' : 'Ainda nada? Os montes brilham de longe quando o sol bate.');
  else if (q.ferr === 1 && tem(m, 'ferramentas')) lin.push('Isso na sua mão é... é a minha caixa!');
  else if (q.ferr === 1) lin.push('Minha caixa vermelha está no acampamento do leste. Vai com cuidado: agachado, eles te veem menos.');
  else lin.push('Precisando de alguma coisa?');
  abreFala('Zuleica', lin, () => escolhas('Zuleica', [
    q.cantil === 1 && { txt: 'Entregar cinco sucatas', off: m.sucata < 5, f: () => {
      m.sucata -= 5; poeItem(m, 'cantil'); m.agua = 4; q.cantil = 2; som.missao(); tarefaFeita('O cantil da Zuleica');
      abreFala('Zuleica', ['Cinco pedaços. Conta certa. Toma o cantil, já cheio.', 'E escuta: os bandidos do leste levaram minha caixa de ferramentas. Se você trouxer de volta, te dou meu lampião.'],
        () => { q.ferr = 1; novaTarefa('A caixa de ferramentas'); });
    } },
    q.ferr === 1 && tem(m, 'ferramentas') && { txt: 'Devolver a caixa de ferramentas', f: () => {
      tira(m, 'ferramentas'); poeItem(m, 'lampiao'); m.sucata += 6; q.ferr = 2; som.missao(); tarefaFeita('A caixa de ferramentas');
      abreFala('Zuleica', ['Inteira! Você é doido ou corajoso. Toma o lampião e um pouco de sucata.', 'À noite o deserto é outro. Com luz você enxerga... e é enxergado.']);
    } },
    { txt: 'Negociar', f: () => abreLoja('zuleica') },
    { txt: 'Conversar', f: () => prosa('zuleica', 'Zuleica') },
    { txt: 'Até mais', f: () => {} },
  ]));
}
function falaCeleste() {
  const q = G.q, m = eu.mochila, lin = [];
  if (q.eng === 0) { lin.push('Ah, gente nova. Eu sou a Celeste. A água da torneira é de todo mundo.', 'A bomba da cisterna emperrou. Se achar uma engrenagem boa nos montes de ferro velho, me traz? Pago bem.'); q.eng = 1; novaTarefa('A engrenagem da Dona Celeste'); }
  else if (q.eng === 1 && tem(m, 'engrenagem')) lin.push('Isso brilhando na sua mão é uma engrenagem?');
  else if (q.eng === 1) lin.push('Nada de engrenagem ainda? Elas se escondem no fundo dos montes.');
  else lin.push('Senta, descansa. A esteira é sua quando quiser.');
  abreFala('Dona Celeste', lin, () => escolhas('Dona Celeste', [
    q.eng === 1 && tem(m, 'engrenagem') && { txt: 'Entregar a engrenagem', f: () => {
      tira(m, 'engrenagem'); poeItem(m, 'carne', 2); G.esteiraGratis = true; q.eng = 2; som.missao(); tarefaFeita('A engrenagem da Dona Celeste');
      abreFala('Dona Celeste', ['Perfeita! Agora a bomba gira de novo.', 'Leva essa carne seca. E a esteira ali é sua, de graça, quando o sono bater.']);
    } },
    { txt: 'Negociar', f: () => abreLoja('celeste') },
    { txt: 'Conversar', f: () => prosa('celeste', 'Dona Celeste') },
    { txt: 'Até mais', f: () => {} },
  ]));
}
function prosa(quem, nome) {
  const l = PROSA[quem], i = G.conversa[quem] % l.length; G.conversa[quem]++;
  abreFala(nome, l[i], () => (quem === 'zuleica' ? falaZuleica : falaCeleste)());
}
function novaTarefa(nome) { aviso('Nova tarefa: ' + nome + '. Está no Diário, na pausa.', 4); }
function tarefaFeita(nome) {
  aviso('Tarefa cumprida: ' + nome + '.', 4);
  if (G.q.cantil === 2 && G.q.ferr === 2 && G.q.eng === 2) setTimeout(() => aviso('Todo mundo no Posto Sete já sabe o seu nome.', 4.5), 4200);
}

function abreFala(quem, linhas, depois) {
  G.fala = { quem, linhas, i: 0, depois, letras: 0 };
  $('falaQuem').textContent = quem; $('fala').classList.add('on'); $('dica').classList.remove('on');
  eu.alvo = null; eu.quer = null; eu.anda = false;
}
function fechaFala() { $('fala').classList.remove('on'); G.fala = null; }
function falaPasso(dt) {
  const f = G.fala, linha = f.linhas[f.i];
  const antes = Math.floor(f.letras); f.letras = Math.min(linha.length, f.letras + dt * 50);
  if (Math.floor(f.letras) !== antes && Math.floor(f.letras) % 3 === 0) som.fala();
  $('falaTexto').textContent = linha.slice(0, Math.floor(f.letras));
  botao('falaBotao', 'ok');
  if (A.ok() || E.apertou.has('Mouse')) {
    if (f.letras < linha.length) f.letras = linha.length;
    else if (++f.i >= f.linhas.length) { fechaFala(); if (f.depois) f.depois(); }
    else f.letras = 0;
  }
}
function botao(id, acao) {
  const el = $(id), letra = rotulo(acao);
  if (el.textContent !== letra || el.classList.contains('pad') !== E.usaPad) { el.textContent = letra; el.classList.toggle('pad', E.usaPad); }
}

// ---------- menus em HTML: controle, teclado e mouse ----------
function abreMenu(m) {
  G.menu = { sel: 0, espera: 0.15, ...m };
  $('dica').classList.remove('on');
  const opc = (m.opcoes || []).filter(Boolean);
  G.menu.opcoes = opc;
  $('menuTitulo').textContent = m.titulo || '';
  $('menuExtra').innerHTML = m.html || '';
  const caixa = $('menuOpcoes'); caixa.innerHTML = '';
  opc.forEach((o, i) => {
    const b = document.createElement('button');
    b.innerHTML = (o.icone ? `<img src="${ICONE[o.icone].url}">` : '') + `<span>${o.txt}</span>` + (o.info ? `<small>${o.info}</small>` : '');
    if (o.off) b.classList.add('off');
    b.onmouseenter = () => { G.menu.sel = i; marcaMenu(); };
    b.onclick = () => escolhe(i);
    caixa.appendChild(b);
  });
  $('menu').classList.add('on'); $('menu').dataset.tipo = m.tipo || '';
  G.menu.sel = Math.min(m.sel || 0, Math.max(0, opc.length - 1));
  marcaMenu();
  if (m.aoAbrir) m.aoAbrir();
}
function marcaMenu() {
  const m = G.menu;
  $('menuOpcoes').querySelectorAll('button').forEach((b, i) => b.classList.toggle('sel', i === m.sel));
  const o = m.opcoes[m.sel];
  $('menuRodape').textContent = (o && o.desc) || m.rodape || '';
}
function fechaMenu() { if (document.activeElement.blur) document.activeElement.blur(); $('menu').classList.remove('on'); G.menu = null; }
function escolhe(i) {
  const o = G.menu.opcoes[i];
  if (!o) return;
  if (o.off) { som.nao(); if (o.porque) aviso(o.porque, 2); return; }
  som.menu();
  const manter = o.manter;
  if (!manter) fechaMenu();
  o.f();
}
let stickAntes = 0;
function menuPasso(dt) {
  const m = G.menu;
  if (m.espera > 0) { m.espera -= dt; return; }
  const n = m.opcoes.length, sy = E.pad.y > 0.6 ? 1 : E.pad.y < -0.6 ? -1 : 0;
  const sobe = A.cima() || (sy === -1 && stickAntes !== -1), desce = A.baixo() || (sy === 1 && stickAntes !== 1);
  stickAntes = sy;
  if (n && sobe) { m.sel = (m.sel + n - 1) % n; marcaMenu(); som.menu(); }
  if (n && desce) { m.sel = (m.sel + 1) % n; marcaMenu(); som.menu(); }
  if (n && A.ok() && document.activeElement.tagName !== 'TEXTAREA') { escolhe(m.sel); return; }
  const naCaixa = document.activeElement.tagName === 'TEXTAREA';   // digitando: só Esc e o B do controle voltam
  if (A.volta() && (!naCaixa || E.apertou.has('Escape') || E.pad.aperta.has(1))) { som.menu(); const v = m.aoVoltar; fechaMenu(); if (v) v(); }
}
function escolhas(quem, opcoes) { abreMenu({ titulo: quem, opcoes, tipo: 'escolha', rodape: '' }); }

function abreMochila(sel = 0) {
  const m = eu.mochila;
  const ops = lista(m).map(id => {
    const it = ITENS[id], n = m.itens[id];
    const info = id === 'cantil' ? ['vazio', 'um gole', 'dois goles', 'três goles', 'cheio'][m.agua] : id === 'lampiao' ? (m.lampiaoAceso ? 'aceso' : 'apagado') : n > 1 ? 'x' + n : '';
    return { txt: it.nome, icone: id, info, desc: it.desc, off: !it.usa, manter: true, f: () => usaItem(id) };
  });
  abreMenu({ titulo: 'Mochila', tipo: 'mochila', opcoes: ops, sel,
    html: `<div class="dinheiro"><img src="${ICONE.sucata.url}"> ${m.sucata} de sucata</div>`,
    rodape: ops.length ? '' : 'A mochila está vazia.' });
}
function usaItem(id) {
  const m = eu.mochila, it = ITENS[id], sel = G.menu ? G.menu.sel : 0;
  if (it.usa === 'beber') {
    if (m.agua <= 0) { som.nao(); aviso('O cantil está vazio.', 2); return; }
    m.agua--; eu.need.sede = Math.max(0, eu.need.sede - 0.35); som.bebe();
  } else if (it.usa === 'comer') {
    eu.need.fome = Math.max(0, eu.need.fome - it.fome); eu.need.sede = clamp(eu.need.sede + (it.sede || 0), 0, 1); tira(m, id); som.come();
  } else if (it.usa === 'enfaixar') {
    if (eu.sangra < 0.03 && eu.vida > 0.97) { som.nao(); aviso('Nenhum corte para enfaixar.', 2); return; }
    fechaMenu(); eu.acao = { t: 'enfaixa', tempo: 0, total: 1.6 }; return;
  } else if (it.usa === 'acender') {
    m.lampiaoAceso = !m.lampiaoAceso; som.menu();
  }
  abreMochila(Math.min(sel, lista(m).length - 1));
}
function abreLoja(quem) {
  const loja = LOJAS[quem], m = eu.mochila;
  const ops = loja.vende.map(([id, preco]) => ({
    txt: ITENS[id].nome, icone: id, info: preco + ' de sucata', desc: ITENS[id].desc, manter: true,
    off: m.sucata < preco || (id === 'cantil' && tem(m, 'cantil')) || (id === 'lampiao' && tem(m, 'lampiao')),
    porque: m.sucata < preco ? 'Falta sucata.' : 'Você já tem um.',
    f: () => { m.sucata -= preco; poeItem(m, id); if (id === 'cantil') m.agua = 4; som.moeda(); abreLoja(quem); G.menu.sel = loja.vende.findIndex(v => v[0] === id); marcaMenu(); },
  }));
  ops.push({ txt: 'Sair', f: () => {} });
  abreMenu({ titulo: loja.nome, tipo: 'loja', loja: quem, opcoes: ops, html: `<div class="dinheiro"><img src="${ICONE.sucata.url}"> ${m.sucata} de sucata</div>` });
}
const CONTROLES = '<table id="controles"><tr><th></th><th>Teclado e mouse</th><th>Controle</th></tr>' +
  '<tr><td>Andar</td><td>WASD, setas ou clique</td><td>Analógico ou direcional</td></tr>' +
  '<tr><td>Correr</td><td>Shift</td><td>B (segurar)</td></tr>' +
  '<tr><td>Agachar</td><td>Ctrl ou C</td><td>LB</td></tr>' +
  '<tr><td>Usar, catar, falar</td><td>E ou clique</td><td>Y</td></tr>' +
  '<tr><td>Golpe</td><td>J ou clique no bandido</td><td>A</td></tr>' +
  '<tr><td>Golpe forte</td><td>K</td><td>X</td></tr>' +
  '<tr><td>Bloquear</td><td>L ou botão direito (segurar)</td><td>RB (segurar)</td></tr>' +
  '<tr><td>Esquivar</td><td>Espaço</td><td>B (um toque)</td></tr>' +
  '<tr><td>Mochila</td><td>Tab ou I</td><td>Select</td></tr>' +
  '<tr><td>Mapa</td><td>M</td><td>RT</td></tr>' +
  '<tr><td>Pausa</td><td>Esc</td><td>Start</td></tr>' +
  '<tr><td>Contador de fps</td><td>F3</td><td></td></tr></table>';
function abrePausa(sel = 0) {
  abreMenu({ titulo: 'Pausa', sel, opcoes: [
    { txt: 'Continuar', f: () => {} },
    { txt: 'Mochila', f: () => abreMochila() },
    { txt: 'Mapa', f: () => abreMapa(() => abrePausa(2)) },
    { txt: 'Diário', f: () => abreDiario() },
    { txt: 'Salvar', f: () => menuEspacos('Salvar em qual espaço?', n => { SAVE.grava(n, dadosSave()); G.espaco = n; aviso('Jogo salvo.', 2); }, false) },
    { txt: 'Carregar', f: () => menuEspacos('Carregar qual espaço?', n => carregaEspaco(n), true) },
    { txt: 'Exportar save', f: () => menuEspacos('Exportar qual espaço?', n => mostraTexto(n), true) },
    { txt: 'Importar save', f: () => importar() },
    { txt: 'Opções', f: () => abreOpcoes() },
    { txt: 'Controles', f: () => abreMenu({ titulo: 'Controles', html: CONTROLES, opcoes: [{ txt: 'Voltar', f: () => abrePausa(9) }], aoVoltar: () => abrePausa(9) }) },
    { txt: 'Voltar ao início', f: () => telaInicio() },
  ] });
}
function abreOpcoes(sel = 0) {
  const liga = (k, nome, desc) => ({ txt: nome, info: OPC[k] ? 'ligado' : 'desligado', desc, manter: true, f: () => {
    OPC[k] = !OPC[k]; guardaOpc(); $('fps').classList.toggle('on', OPC.fps); abreOpcoes(G.menu.sel);
  } });
  abreMenu({ titulo: 'Opções', sel, opcoes: [
    liga('calor', 'Ar tremendo de calor', 'Perto do meio-dia, o alto da tela ondula. Desligue se incomodar.'),
    liga('tremor', 'Tela tremendo', 'A tela treme quando você leva um golpe ou quando o chão estremece.'),
    liga('vibrar', 'Vibração do controle', 'O controle vibra nos golpes e no tremor da areia.'),
    liga('fps', 'Contador de fps', 'Mostra no canto quantos quadros por segundo o jogo está desenhando.'),
    { txt: 'Voltar', f: () => abrePausa(8) },
  ], aoVoltar: () => abrePausa(8) });
}
function abreDiario() {
  const q = G.q, l = [];
  const t = (nome, est, desc) => l.push(`<li class="${est}"><b>${nome}</b><br>${desc}</li>`);
  if (q.cantil) t('O cantil da Zuleica', q.cantil === 2 ? 'feita' : '', q.cantil === 2 ? 'Entreguei as cinco sucatas e ganhei o cantil.' : 'Juntar cinco pedaços de sucata nos montes e levar à Zuleica, no ônibus.');
  if (q.ferr) t('A caixa de ferramentas', q.ferr === 2 ? 'feita' : '', q.ferr === 2 ? 'Devolvi a caixa e ganhei o lampião.' : tem(eu.mochila, 'ferramentas') ? 'Estou com a caixa. Levar de volta à Zuleica.' : 'Buscar a caixa vermelha no acampamento dos bandidos, a leste.');
  if (q.eng) t('A engrenagem da Dona Celeste', q.eng === 2 ? 'feita' : '', q.eng === 2 ? 'A bomba da cisterna gira de novo. A esteira é minha.' : 'Achar uma engrenagem boa nos montes de ferro velho e levar à cisterna.');
  if (!l.length) l.push('<li>Nada anotado ainda. Fale com as pessoas.</li>');
  abreMenu({ titulo: 'Diário', html: `<ul class="diario">${l.join('')}</ul>`, opcoes: [{ txt: 'Voltar', f: () => abrePausa(3) }], aoVoltar: () => abrePausa(3) });
}
function menuEspacos(titulo, f, soCheios) {
  abreMenu({ titulo, opcoes: [1, 2, 3].map(n => ({ txt: 'Espaço ' + n, info: SAVE.resumo(n), off: soCheios && !SAVE.le(n), porque: 'Espaço vazio.', f: () => f(n) }))
    .concat([{ txt: 'Voltar', f: () => abrePausa() }]), aoVoltar: () => abrePausa() });
}
function mostraTexto(n) {
  abreMenu({ titulo: 'Exportar save', html: '<p>Copie este texto e guarde onde quiser:</p><textarea id="saveTexto" readonly></textarea>',
    opcoes: [{ txt: 'Voltar', f: () => abrePausa(6) }], aoVoltar: () => abrePausa(6) });
  $('saveTexto').value = SAVE.texto(n); $('saveTexto').select();
}
function importar() {
  abreMenu({ titulo: 'Importar save', html: '<p>Cole o texto do save aqui e escolha o espaço:</p><textarea id="importTexto"></textarea>',
    opcoes: [1, 2, 3].map(n => ({ txt: 'Guardar no espaço ' + n, info: SAVE.resumo(n), manter: true, f: () => {
      try { SAVE.importa(n, $('importTexto').value); aviso('Save importado.', 2); fechaMenu(); abrePausa(5); } catch (e) { som.nao(); aviso('Esse texto não é um save do mini teste.', 2.5); }
    } })).concat([{ txt: 'Voltar', f: () => abrePausa(7) }]), aoVoltar: () => abrePausa(7) });
}
function abreMapa(aoVoltar) {
  abreMenu({ titulo: 'Mapa', tipo: 'mapa', html: '<canvas id="mapaCv" width="440" height="300"></canvas>', opcoes: [{ txt: 'Voltar', f: () => aoVoltar && aoVoltar() }],
    aoVoltar, rodape: 'Só aparece o que você já viu.', aoAbrir: desenhaMapa });
}
function desenhaMapa() {
  const c = $('mapaCv'); if (!c) return;
  const mg = c.getContext('2d'), k = 440 / MW;
  mg.drawImage(M.mapa, 0, 0);
  mg.fillStyle = '#d8c49a';
  for (let y = 0; y < GH; y++) for (let x = 0; x < GW; x++) if (!G.visto[y * GW + x]) mg.fillRect(Math.floor(x * CEL * k), Math.floor(y * CEL * k), Math.ceil(CEL * k) + 1, Math.ceil(CEL * k) + 1);
  mg.font = '11px "Pixelify Sans", sans-serif'; mg.textAlign = 'center';
  for (const l of Object.values(LUGAR)) {
    if (!G.visto[Math.floor(l.y / CEL) * GW + Math.floor(l.x / CEL)]) continue;
    mg.fillStyle = '#4a2e1a'; mg.fillRect(l.x * k - 3, l.y * k - 3, 6, 6);
    mg.fillStyle = '#2a1a0e'; mg.fillText(l.nome, l.x * k, l.y * k - 7);
  }
  mg.fillStyle = '#b02a1a'; mg.beginPath(); mg.arc(eu.x * k, eu.y * k, 4, 0, 6.283); mg.fill();
}

// ---------- saves ----------
function dadosSave() {
  return {
    min: G.min, dia: G.dia, amanheceu: G.amanheceu, q: G.q, tentEng: G.tentEng, esteiraGratis: G.esteiraGratis, caixaPega: G.caixaPega,
    conversa: G.conversa, visto: Array.from(G.visto).join(''),
    eu: { x: eu.x, y: eu.y, dir: eu.dir, vida: eu.vida, sangra: eu.sangra, need: eu.need, mochila: eu.mochila },
    montes: M.MONTES.map(m => m.vazioDia),
    bandidos: bandidos.map(b => ({ x: b.x, y: b.y, vida: b.vida, caido: b.caido, revistado: b.revistado })),
  };
}
function aplicaSave(d) {
  novoJogo();
  Object.assign(G, { min: d.min, dia: d.dia, amanheceu: d.amanheceu, q: d.q, tentEng: d.tentEng, esteiraGratis: d.esteiraGratis, caixaPega: d.caixaPega, conversa: d.conversa });
  G.visto = Uint8Array.from(d.visto, ch => +ch);
  Object.assign(eu, d.eu, { caido: false, acao: null });
  d.montes.forEach((v, i) => (M.MONTES[i].vazioDia = v));
  d.bandidos.forEach((b, i) => Object.assign(bandidos[i], b, { estado: b.caido ? 'caido' : 'ronda', acao: null }));
  M.caixaF.oculto = G.caixaPega;
  cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
}
function carregaEspaco(n) {
  const d = SAVE.le(n);
  if (!d) { aviso('Esse espaço está vazio.', 2); return; }
  aplicaSave(d); G.espaco = n; G.modo = 'jogo'; G.evento = null; $('escuro').classList.remove('on');
  $('inicio').classList.remove('on'); aviso('Jogo carregado.', 2);
}
function telaInicio() {
  G.modo = 'inicio'; $('inicio').classList.add('on');
  const ult = SAVE.ultimo(), temSave = [1, 2, 3].some(n => SAVE.le(n));
  abreMenu({ titulo: '', tipo: 'inicio', opcoes: [
    ult && SAVE.le(ult) && { txt: 'Continuar', info: SAVE.resumo(ult), f: () => carregaEspaco(ult) },
    { txt: 'Novo jogo', f: () => { novoJogo(); G.modo = 'jogo'; $('inicio').classList.remove('on'); aviso('Fale com a Zuleica, no ônibus do Posto Sete, a leste do poço.', 5); } },
    temSave && { txt: 'Carregar', f: () => abreMenu({ titulo: 'Carregar', opcoes: [1, 2, 3].map(n => ({ txt: 'Espaço ' + n, info: SAVE.resumo(n), off: !SAVE.le(n), porque: 'Espaço vazio.', f: () => carregaEspaco(n) })).concat([{ txt: 'Voltar', f: telaInicio }]), aoVoltar: telaInicio }) },
  ], aoVoltar: telaInicio });
}

// ---------- eventos que escurecem a tela: dormir, desmaiar, nocaute ----------
function comecaEvento(tipo, extra = {}) {
  G.evento = { tipo, t: 0, feito: false, ...extra };
  eu.acao = null; eu.alvo = null; eu.anda = false; eu.bloqueando = false;
  $('escuro').classList.add('on'); $('dica').classList.remove('on');
}
function passaTempo(min) {
  const depois = G.dia * 1440 + G.min + min;
  G.dia = Math.floor(depois / 1440); G.min = depois % 1440;
  const ultimo = G.min >= 360 ? G.dia : G.dia - 1;   // o último amanhecer que já passou
  if (ultimo > G.amanheceu) amanhecer(ultimo);
}
function eventoPasso(dt) {
  const ev = G.evento; ev.t += dt;
  if (ev.t > 1.6 && !ev.feito) {
    ev.feito = true;
    const n = eu.need, m = eu.mochila;
    let msg = '';
    if (ev.tipo === 'sono') {
      const ate = hora() >= 18 || hora() < 5 ? (360 - G.min + 1440) % 1440 : 360;
      passaTempo(ate);
      n.sono = 0; n.fome = clamp(n.fome + 0.18, 0, 0.92); n.sede = clamp(n.sede + 0.22, 0, 0.92);
      eu.vida = Math.min(1, eu.vida + 0.45); eu.sangra *= 0.3;
      const roubo = !ev.seguro && bandidos.some(b => !b.caido) && Math.hypot(eu.x - AC.x, eu.y - AC.y) < 1800 && R() < 0.55 && m.sucata > 0;
      if (roubo) { const perde = Math.ceil(m.sucata / 2); m.sucata -= perde; msg = 'Você acorda com a mochila aberta. Levaram metade da sucata.'; }
      else msg = ev.seguro ? 'Você acorda descansado, com cheiro de café vindo da barraca.' : 'Você acorda com areia no cabelo, mas inteiro.';
      if (G.espaco) SAVE.grava(G.espaco, dadosSave());
      som.dormir();
    } else if (ev.tipo === 'desmaio') {
      passaTempo(180); n.sede = 0.1; eu.vida = Math.max(0.3, eu.vida);
      eu.x = LUGAR.poco.x + 40; eu.y = LUGAR.poco.y + 150;
      msg = 'Alguém te arrastou até o poço. Você acorda com a boca molhada.';
    } else if (ev.tipo === 'nocaute') {
      passaTempo(240);
      eu.caido = false; eu.vida = 0.3; eu.sangra = 0; eu.agachado = false;
      if (ev.por === 'bandido') {
        const levou = m.sucata; m.sucata = 0;
        for (const id of ['pao', 'carne', 'tamaras']) if (tem(m, id)) tira(m, id, 99);
        eu.x = 3300; eu.y = 1310;
        msg = levou ? 'Você acorda na trilha, sem a sucata e sem comida. Os bandidos levaram tudo o que dava.' : 'Você acorda na trilha. Não tinha nada para levarem, só o orgulho.';
        for (const b of bandidos) if (!b.caido) { b.estado = 'volta'; b.vida = 1; }
      } else {
        eu.x = LUGAR.poco.x + 40; eu.y = LUGAR.poco.y + 150; msg = 'Você acorda no poço, fraco. Alguém te achou a tempo.';
      }
    }
    cam.x = eu.x - VW / 2; cam.y = eu.y - VH / 2;
    $('escuro').classList.remove('on');
    ev.msg = msg;
  }
  if (ev.feito && ev.t > 2.4) { aviso(ev.msg, 4.5); G.evento = null; }
}
function dormir(seguro) {
  if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
  comecaEvento('sono', { seguro });
}
function dormirNaEsteira() {
  const m = eu.mochila;
  if (eu.need.sono < 0.3) { aviso('Você não está com sono.', 2); return; }
  if (!G.esteiraGratis) {
    if (m.sucata < 2) { som.nao(); aviso('A Dona Celeste cobra duas sucatas pela esteira.', 3); return; }
    m.sucata -= 2; som.moeda();
  }
  eu.x = M.coisas.find(c => c.usa === 'esteira').x; eu.y += 0;
  dormir(true);
}
function amanhecer(dia = G.dia) {
  G.amanheceu = dia;
  for (const m of M.MONTES) if (m.vazioDia >= 0 && m.vazioDia < G.dia) m.vazioDia = -1;
  for (const b of bandidos) if (b.caido) Object.assign(b, { caido: false, vida: 1, sangra: 0, revistado: false, estado: 'ronda', x: b.casa.x, y: b.casa.y });
}

// ---------- jogador ----------
function passoJogador(dt) {
  const n = eu.need, m = eu.mochila;
  passoAcao(eu, dt);
  if (eu.caido) return;
  // mouse: clique num bandido perto golpeia; clique em algo usável vai até lá; senão anda até o ponto
  if (E.mouse.clique) {
    const p = { x: E.mouse.clique.x + cam.x, y: E.mouse.clique.y + cam.y };
    const alvoB = bandidos.find(b => !b.caido && Math.hypot(b.x - p.x, (b.y - 70 - p.y) * 0.8) < 70);
    if (alvoB && dist(alvoB, eu) < 170) { eu.dir = direcao(alvoB.x - eu.x, alvoB.y - eu.y); comecaGolpe(eu, false); eu.alvo = null; }
    else {
      const it = interativos().find(c => Math.hypot(c.x - p.x, (c.y - p.y) * 1.4) < 80);
      eu.alvo = p; eu.quer = it || null;
      if (eu.acao && eu.acao.t !== 'golpe') eu.acao = null;
    }
  }
  eu.bloqueando = A.bloqueia() && (!eu.acao || eu.acao.t === 'bloqueio') && !eu.agachado;
  if (A.agacha()) { eu.agachado = !eu.agachado; aviso(eu.agachado ? 'Agachado: devagar, mas difícil de ver.' : 'De pé.', 1.6); }
  if (A.golpe()) comecaGolpe(eu, false);
  if (A.forte()) comecaGolpe(eu, true);
  let mx = A.movX(), my = A.movY();
  if (A.esquiva() && !eu.acao && eu.folego >= 0.16) {
    let dx = mx, dy = my;
    if (!dx && !dy) { const [vx, vy] = vetor(eu.dir); dx = -vx; dy = -vy; }
    const d = Math.hypot(dx, dy); eu.folego -= 0.16; eu.agachado = false;
    eu.acao = { t: 'esquiva', tempo: 0, dx: dx / d, dy: dy / d }; som.esquiva();
  }
  if (mx || my) { eu.alvo = null; eu.quer = null; }
  else if (eu.alvo) {
    const dx = eu.alvo.x - eu.x, dy = eu.alvo.y - eu.y, d = Math.hypot(dx, dy);
    if (eu.quer && Math.hypot(eu.quer.x - eu.x, (eu.quer.y - eu.y) * 1.6) < eu.quer.alcance * 0.85) { const q = eu.quer; eu.alvo = null; eu.quer = null; usa(q); }
    else if (d < 3) eu.alvo = null;
    else { mx = dx / d; my = dy / d; }
  }
  const forca = Math.min(1, Math.hypot(mx, my));
  const travado = eu.acao && (eu.acao.t !== 'cata' && eu.acao.t !== 'enfaixa');
  eu.correndo = false;
  if (forca > 0.05 && !travado) {
    if (eu.acao) eu.acao = null;   // andar cancela catar e enfaixar
    if (eu.folego < 0.05) eu.cansado = true; else if (eu.folego > 0.35) eu.cansado = false;
    const corre = A.corre() && !eu.cansado && !eu.agachado && !eu.bloqueando;
    eu.correndo = corre;
    let vel = eu.bloqueando ? 34 : eu.agachado ? 42 : corre ? 150 : 82;
    if (n.sono > 0.85) vel *= 0.82;
    if (eu.vida < 0.3) vel *= 0.8;
    vel *= forca;
    const dd = Math.hypot(mx, my), ax = eu.x, ay = eu.y;
    eu.x += mx / dd * vel * dt; eu.y += my / dd * vel * 0.78 * dt;
    empurra(eu, M.coisas, gente);
    if (Math.hypot(eu.x - ax, eu.y - ay) < vel * dt * 0.2 && eu.alvo) eu.alvo = null;
    if (!eu.bloqueando) eu.dir = direcao(mx, my);
    eu.anda = true;
    eu.ph += dt * (corre ? 15 : eu.agachado ? 5 : 9.5) * Math.max(0.5, forca);
    if (corre) eu.folego = Math.max(0, eu.folego - 0.2 * dt);
    const col = Math.floor(eu.ph) % 8;
    if (col !== eu.ultimoPasso && (col === 0 || col === 4) && !eu.agachado) {
      som.passo();
      for (let i = 0; i < (corre ? 6 : 3); i++) G.poeira.push({ x: eu.x + entre(-10, 10), y: eu.y - 2, vx: entre(-30, 30) - mx * 20, vy: entre(-26, -8), t: 0, v: entre(0.45, 0.8), tam: 2 + (R() * 3 | 0), c: AREIA[3 + (R() < 0.4 ? 1 : 0)] });
    }
    eu.ultimoPasso = col;
  } else { eu.anda = false; eu.ultimoPasso = -1; }
  if (!eu.correndo) eu.folego = Math.min(1, eu.folego + (eu.bloqueando ? 0.1 : 0.32) * dt);

  // catar e enfaixar levam um tempo, agachado
  if (eu.acao && eu.acao.t === 'cata') {
    const a = eu.acao; a.tempo += dt;
    if (Math.floor(a.tempo * 6) !== Math.floor((a.tempo - dt) * 6)) { som.cata(); G.poeira.push({ x: a.c.x + entre(-30, 30), y: a.c.y - entre(10, 40), vx: entre(-40, 40), vy: entre(-60, -20), t: 0, v: 0.6, tam: 2, c: [120, 70, 40] }); }
    eu.dir = direcao(a.c.x - eu.x, a.c.y - eu.y);
    if (a.tempo >= a.total) { eu.acao = null; catou(a.c); }
  } else if (eu.acao && eu.acao.t === 'enfaixa') {
    const a = eu.acao; a.tempo += dt;
    if (a.tempo >= a.total) { eu.acao = null; tira(m, 'trapos'); eu.sangra = 0; eu.vida = Math.min(1, eu.vida + 0.1); som.enfaixa(); aviso('Você aperta o pano no corte. O sangue para.', 2.5); }
  }

  // usar o que está perto
  const perto = pertoDe();
  if (perto && A.usar() && !eu.acao) usa(perto);
  if (perto && !eu.acao && !eu.bloqueando) {
    const txt = textoDica(perto);
    if ($('dicaTexto').textContent !== txt) $('dicaTexto').textContent = txt;
    botao('dicaBotao', 'usar'); $('dica').classList.add('on');
  } else $('dica').classList.remove('on');

  // fome, sede e sono (1 segundo = 1 minuto do mundo)
  const calor = hora() >= 10 && hora() < 16 ? 1.35 : ehNoite() ? 0.7 : 1;
  n.fome = Math.min(1, n.fome + dt / (14 * 60));
  n.sede = Math.min(1, n.sede + dt / (7 * 60) * calor * (eu.correndo ? 1.8 : 1));
  n.sono = Math.min(1, n.sono + dt / (18 * 60));
  const avisa = (k, lim, txt) => { if (n[k] > lim && !G.avisou[k]) { G.avisou[k] = 1; aviso(txt, 3.5); } else if (n[k] < lim - 0.15) G.avisou[k] = 0; };
  avisa('fome', 0.75, 'A barriga ronca alto. Hora de comer alguma coisa.');
  avisa('sede', 0.75, 'A boca seca. Melhor beber água.');
  avisa('sono', 0.8, 'Os olhos pesam. Hora de dormir.');
  if (n.fome >= 1) eu.vida -= 0.008 * dt;
  else if (n.fome < 0.7 && n.sede < 0.7 && eu.sangra < 0.03) eu.vida = Math.min(1, eu.vida + 0.006 * dt);
  sangramento(eu, dt);
  if (eu.caido || G.evento) return;
  if (n.sede >= 1) { som.desmaio(); aviso('O sol vence. Tudo escurece.', 2.5); comecaEvento('desmaio'); return; }
  if (n.sono >= 1) { aviso('Você cai no sono ali mesmo, na areia.', 2.5); comecaEvento('sono', { seguro: false }); }
}

// ---------- passo do jogo (1/60 s) ----------
function passo(dt) {
  G.t += dt;
  E.emMenu = !!(G.menu || G.fala || G.modo !== 'jogo');
  lePad(dt);
  if (E.apertou.has('F3')) { OPC.fps = !OPC.fps; guardaOpc(); $('fps').classList.toggle('on', OPC.fps); }
  if (G.menu) { menuPasso(dt); return; }
  if (G.modo !== 'jogo') return;
  if (G.fala) { falaPasso(dt); return; }
  if (G.evento) { eventoPasso(dt); efeitos(dt); return; }
  if (A.pausa()) { abrePausa(); return; }
  if (A.mochila()) { abreMochila(); return; }
  if (A.mapa()) { abreMapa(null); return; }

  // relógio: 1 segundo = 1 minuto
  G.min += dt;
  if (G.min >= 1440) { G.min -= 1440; G.dia++; }
  if (G.min >= 360 && G.amanheceu < G.dia) amanhecer();

  passoJogador(dt);
  for (const b of bandidos) passoBandido(b, dt);
  passoMoradores(dt);
  passoBicho(dt);
  descobre(G.visto, eu.x, eu.y);
  efeitos(dt);
}
function efeitos(dt) {
  for (const p of G.poeira) { p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.vy += (p.cai ? 260 : 30) * dt; }
  G.poeira = G.poeira.filter(p => p.t < p.v);
  for (const b of G.brilhos) b.t += dt;
  G.brilhos = G.brilhos.filter(b => b.t < b.v);
  for (const s of G.sangue) s.t += dt;
  if (G.sangue.length && G.sangue[0].t > 40) G.sangue.shift();
  const claro = escuridao() < 0.5;
  for (const m of M.MONTES) if (m.vazioDia < 0 && claro) { m.brilho -= dt; if (m.brilho < 0) { m.brilho = entre(1.5, 4); G.brilhos.push({ x: m.x + entre(-30, 30), y: m.y - entre(20, 50), t: 0, v: 0.5 }); } }
  for (const a of G.areiaVento) { a.x += a.v * dt; a.y += a.v * 0.12 * dt; if (a.x > 2000) { a.x -= 2000; a.y = R() * 1200; } if (a.y > 1200) a.y -= 1200; }
  G.tremor = Math.max(0, (G.tremor || 0) - dt);
  const df = Math.hypot(eu.x - M.fogueira.x, eu.y - M.fogueira.y);
  ambiente(G.t, 0.03 + 0.02 * (1 - escuridao()), clamp(1 - df / 500, 0, 1) * 0.05);
  const cx = eu.x - VW / 2, cy = eu.y - 40 - VH / 2;
  cam.x += (cx - cam.x) * Math.min(1, dt * 5); cam.y += (cy - cam.y) * Math.min(1, dt * 5);
  cam.x = clamp(cam.x, 0, MW - VW); cam.y = clamp(cam.y, 0, MH - VH);
}

// ---------- desenho ----------
function sombra(x, y, rx, ry, a = 0.26) {
  g.fillStyle = `rgba(96, 52, 30, ${a * (1 - escuridao() * 0.7)})`;
  g.beginPath(); g.ellipse(x + rx * 0.12, y, rx, ry, 0, 0, 6.283); g.fill();
}
function desenhaPessoa(p) {
  if (p.oculto) return;
  const F = FOLHA[p.folha], q = quadroDe(p), col = F.col[q] ?? 0;
  sombra(p.x, p.y - 1, p.caido ? 40 : 22, 7);
  const esq = p.acao && p.acao.t === 'esquiva';
  if (esq) g.globalAlpha = 0.65;
  if (p.acao && p.acao.t === 'dano' && p.acao.tempo < 0.08) g.filter = 'brightness(2.2)';
  const linha = p.caido ? 0 : p.dir;
  const bob = p.agachado && p.anda ? (Math.floor(p.ph * 2) % 2) : 0;
  g.drawImage(F.img, col * F.fw, linha * F.fh, F.fw, F.fh, Math.round(p.x) - F.ox, Math.round(p.y) - F.oy - bob, F.fw, F.fh);
  g.globalAlpha = 1; g.filter = 'none';
  if (p.viu > 0) {   // ponto de exclamação de pixel em cima de quem te viu
    const x = Math.round(p.x), y = Math.round(p.y) - 186 - Math.round(Math.sin(G.t * 20) * 2);
    g.fillStyle = '#1c130b'; g.fillRect(x - 4, y - 2, 8, 22); g.fillStyle = '#ffd860'; g.fillRect(x - 2, y, 4, 12); g.fillRect(x - 2, y + 14, 4, 4);
  }
}
function desenhaFogo(c) {   // chamas em pixel, que tremem
  const x = c.x, y = c.y - 22, t = G.t;
  const cores = ['#7a1e0c', '#c8461a', '#f08a24', '#ffd25a', '#fff2b0'];
  for (let i = 0; i < 14; i++) {
    const a = i * 1.7 + t * 9, h = 18 + Math.sin(a) * 8 + (i % 3) * 6, w = 4 + (i % 2) * 2, ox = Math.round(Math.sin(i * 2.3) * 12);
    for (let k = 0; k < 5; k++) {
      const hh = Math.round(h * (1 - k * 0.18)), ww = Math.max(1, w - k);
      g.fillStyle = cores[k]; g.fillRect(x + ox - (ww >> 1) + Math.round(Math.sin(a + k) * 2), y - hh, ww, Math.round(hh * 0.55));
    }
  }
  if (R() < 0.3) G.poeira.push({ x: x + entre(-10, 10), y: y - 20, vx: entre(-10, 10), vy: entre(-60, -30), t: 0, v: entre(0.5, 1), tam: 1, c: [255, 200, 90] });
}
function desenha() {
  const tr = G.tremor && OPC.tremor ? Math.round((R() - 0.5) * 6 * G.tremor / 0.3) : 0;
  const ox = Math.round(cam.x) + tr, oy = Math.round(cam.y);
  desenhaChao(ox, oy);
  g.save(); g.translate(-ox, -oy);
  const visivel = c => c.x > ox - 420 && c.x < ox + VW + 420 && c.y > oy - 60 && c.y < oy + VH + 340;
  // manchas de sangue na areia
  for (const s of G.sangue) { g.fillStyle = s.t < 6 ? '#7a1a12' : '#6a2a1a'; g.fillRect(Math.round(s.x), Math.round(s.y), s.tam + 1, s.tam); }
  for (const c of M.coisas) if (visivel(c) && c.tipo === 'peca') {
    if (c.chao) g.drawImage(c.img, c.x - c.ox, c.y - c.oy);
    else if (!c.oculto && !['onibus', 'cisterna', 'ossada', 'lampiao'].includes(c.nome)) sombra(c.x, c.y - 2, c.img.width * 0.34, c.img.width * 0.09);
  }
  sombra(LUGAR.onibus.x + 10, LUGAR.onibus.y + 6, 270, 46); sombra(LUGAR.cisterna.x - 10, LUGAR.cisterna.y, 150, 40);
  desenhaBicho();
  const lista = M.coisas.filter(c => c.tipo === 'peca' && !c.chao && !c.oculto && visivel(c));
  for (const p of gente) if (!p.oculto && visivel(p)) lista.push(p);
  lista.sort((a, b) => a.y - b.y);
  for (const c of lista) {
    if (c.folha) { desenhaPessoa(c); continue; }
    const apagado = c.usa === 'sucata' && c.vazioDia >= 0;
    if (apagado) { g.globalAlpha = 0.75; g.filter = 'saturate(.5) brightness(.9)'; }
    g.drawImage(c.img, c.x - c.ox, c.y - c.oy);
    g.globalAlpha = 1; g.filter = 'none';
    if (c.fogo) desenhaFogo(c);
  }
  for (const p of G.poeira) { g.globalAlpha = 1 - p.t / p.v; g.fillStyle = `rgb(${p.c.join(',')})`; g.fillRect(Math.round(p.x), Math.round(p.y), p.tam, p.tam); }
  g.globalAlpha = 1;
  for (const b of G.brilhos) {
    const k = 1 - Math.abs(b.t / b.v * 2 - 1), x = Math.round(b.x), y = Math.round(b.y), n = Math.round(1 + k * 3);
    g.fillStyle = '#fff6d8'; g.fillRect(x, y - n, 1, n * 2 + 1); g.fillRect(x - n, y, n * 2 + 1, 1);
    g.fillStyle = '#ffd860'; g.fillRect(x - 1, y - 1, 3, 3); g.fillStyle = '#ffffff'; g.fillRect(x, y, 1, 1);
  }
  if (eu.acao && (eu.acao.t === 'cata' || eu.acao.t === 'enfaixa')) {   // círculo de progresso
    const a = eu.acao, k = a.tempo / a.total, x = a.c ? a.c.x : eu.x, y = (a.c ? a.c.y : eu.y) - (a.c ? 110 : 190);
    g.lineWidth = 4; g.strokeStyle = 'rgba(30, 18, 10, .7)'; g.beginPath(); g.arc(x, y, 13, 0, 6.283); g.stroke();
    g.strokeStyle = '#e2b33a'; g.beginPath(); g.arc(x, y, 13, -1.571, -1.571 + k * 6.283); g.stroke();
  }
  if (DEV) {
    g.strokeStyle = 'rgba(255,0,0,.7)'; g.lineWidth = 1;
    for (const c of M.coisas) {
      if (c.caixas) for (const [bx, by, bw, bh] of c.caixas) g.strokeRect(c.x + bx, c.y + by, bw, bh);
      else if (c.raio && !c.chao) { g.beginPath(); g.ellipse(c.x, c.y, c.raio, c.raio * 0.55, 0, 0, 6.283); g.stroke(); }
    }
  }
  g.restore();
  luzDoDia(ox, oy);
  g.fillStyle = `rgba(${AREIA[4].join(',')}, ${0.45 * (1 - escuridao() * 0.8)})`;   // areia levada pelo vento
  for (const a of G.areiaVento) {
    const x = Math.round((a.x - ox * 0.3) % 2000 + 2000) % 2000 - 100, y = Math.round((a.y - oy * 0.3) % 1200 + 1200) % 1200 - 60;
    if (x < VW && y < VH) g.fillRect(x, y, Math.round(a.c), 1);
  }
  if (eu.vida < 0.4 && G.modo === 'jogo') {   // borda vermelha quando está mal
    const k = (0.4 - eu.vida) / 0.4 * (0.6 + 0.4 * Math.sin(G.t * 5));
    const gr = g.createRadialGradient(VW / 2, VH / 2, VH * 0.3, VW / 2, VH / 2, VH * 0.85);
    gr.addColorStop(0, 'rgba(120,0,0,0)'); gr.addColorStop(1, `rgba(120,0,0,${0.55 * k})`);
    g.fillStyle = gr; g.fillRect(0, 0, VW, VH);
  }
  if (G.modo === 'jogo') hud();
}
// chão, com o ar tremendo de calor perto do meio-dia: as faixas do alto da tela (o longe) ondulam um pouco
function desenhaChao(ox, oy) {
  const h = hora(), k = OPC.calor && h > 10.5 && h < 15.5 ? Math.min(1, (h - 10.5) / 1.2, (15.5 - h) / 1.2) : 0;
  if (k <= 0) { g.drawImage(M.chao, ox, oy, VW, VH, 0, 0, VW, VH); return; }
  const alto = Math.floor(VH * 0.45);
  g.drawImage(M.chao, ox, oy + alto, VW, VH - alto, 0, alto, VW, VH - alto);
  for (let y = 0; y < alto; y += 4) {
    const o = Math.round(Math.sin(y * 0.11 + G.t * 3.2) * 2 * (1 - y / alto) * k);
    g.drawImage(M.chao, ox + 2 - o, oy + y, VW, 4, 0, y, VW, 4);
  }
}

// cor do céu por hora e a noite com as luzes (lampiões, fogueira e o seu lampião)
const CEUS = [[0, [70, 80, 150]], [4.5, [70, 80, 150]], [6, [255, 190, 150]], [8, [255, 255, 255]], [16.5, [255, 255, 255]], [18.5, [255, 180, 120]], [20, [140, 110, 170]], [21.5, [70, 80, 150]], [24, [70, 80, 150]]];
function corDoCeu(h) {
  for (let i = 0; i < CEUS.length - 1; i++) {
    const [h0, c0] = CEUS[i], [h1, c1] = CEUS[i + 1];
    if (h >= h0 && h <= h1) { const k = (h - h0) / (h1 - h0); return c0.map((v, j) => Math.round(v + (c1[j] - v) * k)); }
  }
  return [255, 255, 255];
}
function luzes() {
  const l = [], esc = escuridao();
  if (esc > 0.15) for (const c of M.lampioes) l.push({ x: c.x + 29, y: c.y - 126, r: 230, cor: [255, 190, 90], chama: true });
  const f = M.fogueira, pisca = 1 + Math.sin(G.t * 13) * 0.04 + (R() - 0.5) * 0.05;
  l.push({ x: f.x, y: f.y - 30, r: 320 * pisca, cor: [255, 140, 50] });
  if (eu.mochila.lampiaoAceso && tem(eu.mochila, 'lampiao') && !eu.caido) l.push({ x: eu.x + 14, y: eu.y - 90, r: 260, cor: [255, 210, 120] });
  return l;
}
function luzDoDia(ox, oy) {
  const c = corDoCeu(hora()), esc = escuridao();
  if (c.some(v => v < 255)) {
    g.globalCompositeOperation = 'multiply'; g.fillStyle = `rgb(${c.join(',')})`; g.fillRect(0, 0, VW, VH);
    g.globalCompositeOperation = 'source-over';
  }
  const L = luzes();
  if (esc > 0.02) {
    const w = noite.width, h = noite.height;
    ng.globalCompositeOperation = 'source-over'; ng.clearRect(0, 0, w, h);
    ng.fillStyle = `rgba(6, 8, 24, ${0.8 * esc})`; ng.fillRect(0, 0, w, h);
    ng.globalCompositeOperation = 'destination-out';
    for (const z of L) {
      const x = (z.x - ox) / 4, y = (z.y - oy) / 4, r = z.r / 4;
      if (x < -r || y < -r || x > w + r || y > h + r) continue;
      const gr = ng.createRadialGradient(x, y, 0, x, y, r);
      gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(0.45, 'rgba(0,0,0,.75)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
      ng.fillStyle = gr; ng.beginPath(); ng.arc(x, y, r, 0, 6.283); ng.fill();
    }
    g.imageSmoothingEnabled = false; g.drawImage(noite, 0, 0, w * 4, h * 4);
  }
  // brilho quente em volta das chamas
  g.globalCompositeOperation = 'lighter';
  for (const z of L) {
    const x = z.x - ox, y = z.y - oy, r = z.r * 0.5, a = 0.1 + 0.18 * esc;
    if (x < -r || y < -r || x > VW + r || y > VH + r) continue;
    const gr = g.createRadialGradient(x, y, 0, x, y, r);
    gr.addColorStop(0, `rgba(${z.cor.join(',')},${a})`); gr.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2);
  }
  g.globalCompositeOperation = 'source-over';
  for (const z of L) if (z.chama) { const x = Math.round(z.x - ox), y = Math.round(z.y - oy); g.fillStyle = '#ffd25a'; g.fillRect(x - 2, y - 3, 4, 6); g.fillStyle = '#fff6d0'; g.fillRect(x - 1, y - 2, 2, 3); }
}

// HUD em pixel art, sem números: barras só aparecem quando importam
function barra(x, y, k, cor, icone) {
  icone(x, y);
  g.fillStyle = '#1a120b'; g.fillRect(x + 16, y + 3, 120, 9);
  g.fillStyle = cor; g.fillRect(x + 17, y + 4, Math.round(118 * clamp(k, 0, 1)), 7);
  g.fillStyle = 'rgba(255,255,255,.3)'; g.fillRect(x + 17, y + 4, Math.round(118 * clamp(k, 0, 1)), 2);
}
const px = (lin, pal) => (x, y) => lin.forEach((l, j) => [...l].forEach((ch, i) => { if (pal[ch]) { g.fillStyle = pal[ch]; g.fillRect(x + i * 2, y + j * 2, 2, 2); } }));
const IC = {
  vida: px(['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...'], { '#': '#c8402e' }),
  sede: px(['..#..', '..#..', '.###.', '#####', '##o##', '.###.'], { '#': '#3c8cb0', o: '#bfe6f0' }),
  fome: px(['.###.', '#ooo#', '#ooo#', '#ooo#', '.###.', '..#..'], { '#': '#8a5e2e', o: '#e6bc76' }),
  sono: px(['..##.', '.#...', '#....', '#....', '.#...', '..##.'], { '#': '#d8d0f0' }),
  folego: px(['.#.#.', '#.#.#', '.....', '.#.#.', '#.#.#'], { '#': '#e8d070' }),
};
function hud() {
  const n = eu.need, rows = [];
  if (eu.vida < 0.97 || eu.sangra > 0.02) rows.push([eu.vida, eu.sangra > 0.02 && Math.floor(G.t * 3) % 2 ? '#ff6a4a' : '#c8402e', IC.vida]);
  if (n.sede > 0.35) rows.push([1 - n.sede, n.sede > 0.75 && Math.floor(G.t * 4) % 2 ? '#c84a3a' : '#3c8cb0', IC.sede]);
  if (n.fome > 0.35) rows.push([1 - n.fome, n.fome > 0.75 && Math.floor(G.t * 4) % 2 ? '#c84a3a' : '#c8964e', IC.fome]);
  if (n.sono > 0.35) rows.push([1 - n.sono, '#8a80b8', IC.sono]);
  if (eu.folego < 0.97) rows.push([eu.folego, eu.cansado ? '#a86a3a' : '#e8d070', IC.folego]);
  const m = eu.mochila, nIc = Math.min(m.sucata, 12);
  const alt = rows.length * 18 + (m.sucata ? 24 : 0) + (tem(m, 'cantil') ? 22 : 0);
  if (alt) {
    g.fillStyle = 'rgba(30, 20, 12, .66)'; g.fillRect(8, 8, 160, alt + 10);
    g.fillStyle = '#6e4e2e'; g.fillRect(8, 8, 160, 2); g.fillRect(8, alt + 16, 160, 2);
  }
  let y = 14;
  for (const [k, c, ic] of rows) { barra(14, y, k, c, ic); y += 18; }
  if (m.sucata) {   // um ícone por pedaço de sucata (até doze; depois, um sinal de mais)
    for (let i = 0; i < nIc; i++) g.drawImage(ICONE.sucata, 14 + i * 12, y + 2);
    if (m.sucata > 12) { g.fillStyle = '#ffd860'; g.fillRect(14 + 12 * 12 + 2, y + 9, 8, 2); g.fillRect(14 + 12 * 12 + 5, y + 6, 2, 8); }
    y += 24;
  }
  if (tem(m, 'cantil')) {
    g.drawImage(ICONE.cantil, 14, y);
    for (let i = 0; i < 4; i++) { g.fillStyle = i < m.agua ? '#3c8cb0' : '#3a2a1c'; g.fillRect(36 + i * 10, y + 5, 7, 7); }
    if (m.lampiaoAceso && tem(m, 'lampiao')) g.drawImage(ICONE.lampiao, 82, y);
  }
  // sol ou lua andando num arco: mostra a hora sem número
  const cx = VW - 40, cy = 34, h = hora(), dia = h >= 6 && h < 18;
  const k = dia ? (h - 6) / 12 : ((h + 6) % 24) / 12, a = Math.PI * (1 - k);
  g.strokeStyle = 'rgba(255,240,200,.35)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, 24, Math.PI, 0); g.stroke();
  const sx = cx + Math.cos(a) * 24, sy = cy - Math.sin(a) * 24;
  g.fillStyle = dia ? '#ffd860' : '#e8e4d8'; g.beginPath(); g.arc(sx, sy, 6, 0, 6.283); g.fill();
  if (!dia) { g.fillStyle = 'rgba(20,24,50,.9)'; g.beginPath(); g.arc(sx + 3, sy - 2, 5, 0, 6.283); g.fill(); }
}

// ---------- laço com passo fixo de 1/60 s ----------
let antes = 0, sobra = 0, quadros = 0, tFps = 0;
function laco(agora) {
  const dt = antes ? Math.min(0.1, (agora - antes) / 1000) : 0; antes = agora;
  sobra += dt;
  while (sobra >= 1 / 60) { passo(1 / 60); limpa(); sobra -= 1 / 60; }
  desenha();
  quadros++; tFps += dt;
  if (tFps >= 0.5) { $('fps').textContent = Math.round(quadros / tFps) + ' fps'; quadros = 0; tFps = 0; }
  requestAnimationFrame(laco);
}
novoJogo();
telaInicio();
requestAnimationFrame(laco);
window.__mvp = { BICHO, passoBicho, OPC,
  eu, G, M, bandidos, zuleica, celeste, cam, LUGAR, SAVE, dadosSave, passaTempo, usaItem, abreMochila, abreLoja, abrePausa, abreMapa, pertoDe, escuridao, comecaEvento, amanhecer };
